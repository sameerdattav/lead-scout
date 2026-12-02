"""The run log: one JSON object per line, written as events happen, through a single writer."""
from __future__ import annotations

import hashlib
import json
import threading
import time
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from scout.redact import redact, redact_obj

# The tool call currently running in this asyncio task. Events written while it runs carry its id as `call`,
# so a reader can tie a classifier call or a verdict to the tool call that caused it.
CURRENT_CALL: ContextVar[str | None] = ContextVar("current_call", default=None)


class RunLog:
    def __init__(self, run_dir: Path):
        self.dir = Path(run_dir)
        (self.dir / "pages").mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "run.jsonl"
        self._f = open(self.path, "a", encoding="utf-8")
        self._lock = threading.Lock()
        self._seq = 0
        self._t0 = time.monotonic()

    def event(self, type: str, **fields: Any) -> dict[str, Any]:
        """Write one event. Every string in it is redacted first."""
        with self._lock:
            self._seq += 1
            rec = {"seq": self._seq, "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                   "t": round(time.monotonic() - self._t0, 3), "type": type}
            if (call := CURRENT_CALL.get()) and "call" not in fields:
                rec["call"] = call
            rec.update(redact_obj(fields))
            self._f.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
            self._f.flush()
        return rec

    def save_json(self, rel: str, obj: Any) -> str:
        """Store a JSON document (every string redacted) under the run folder; return its relative path."""
        path = self.dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(redact_obj(obj), indent=2, ensure_ascii=False, default=str), encoding="utf-8")
        return rel

    def save_page(self, url: str, text: str) -> str:
        """Store a page's text (redacted) and return its path relative to the run folder."""
        name = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12] + ".txt"
        rel = f"pages/{name}"
        with open(self.dir / rel, "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n\n{redact(text)}")
        return rel

    def close(self) -> None:
        with self._lock:
            if not self._f.closed:
                self._f.close()


def read_events(run_dir: Path) -> list[dict[str, Any]]:
    with open(Path(run_dir) / "run.jsonl", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
