"""Minimal local stage-audit context manager.

This starter emits JSON lines through an injected callback. It deliberately does
not connect to AWS; production CloudWatch, Redshift, and S3 writers are separate
adapters to implement and test before deployment."""

from __future__ import annotations

import json
import time
import uuid
from datetime import datetime, timezone
from typing import Any, Callable, Optional, Type


class StageAudit:
    """Emit paired START/END events around one ETL stage.

    The default sink prints one JSON event per line. Pass another callable in
    tests or when integrating a real, explicitly configured writer.
    """

    def __init__(
        self,
        run_id: str,
        table_name: str,
        stage_name: str,
        emit: Callable[[str], None] = print,
    ) -> None:
        self.run_id = run_id
        self.table_name = table_name
        self.stage_name = stage_name
        self.emit = emit
        self.span_id = str(uuid.uuid4())
        self.started = time.monotonic()
        self.metrics: dict[str, Any] = {}

    def set_counts(self, **counts: int) -> None:
        self.metrics.update(counts)

    def _write(self, status: str, **extra: Any) -> None:
        event = {
            "event_id": str(uuid.uuid4()),
            "event_ts": datetime.now(timezone.utc).isoformat(),
            "event_type": "STAGE_START" if status == "RUNNING" else "STAGE_END",
            "status": status,
            "run_id": self.run_id,
            "table_name": self.table_name,
            "stage_name": self.stage_name,
            "span_id": self.span_id,
            "duration_ms": int((time.monotonic() - self.started) * 1000),
            "details": self.metrics,
            **extra,
        }
        self.emit(json.dumps(event, separators=(",", ":"), default=str))

    def __enter__(self) -> "StageAudit":
        self._write("RUNNING")
        return self

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        traceback: Any,
    ) -> bool:
        if exc is None:
            self._write("SUCCEEDED")
            return False

        # Do not log exception text here: it can contain row values or secrets.
        self._write(
            "FAILED",
            error_category="UNKNOWN",
            exception_type=exc_type.__name__ if exc_type else "Exception",
        )
        return False  # preserve the original ETL exception
