import json

import pytest

from ih_audit import StageAudit


def decoded(events):
    return [json.loads(event) for event in events]


def test_stage_emits_start_and_success_with_counts():
    events = []
    with StageAudit("run-1", "CUSTOMER", "READ_BRONZE", emit=events.append) as stage:
        stage.set_counts(records_in=10, records_out=10)

    start, end = decoded(events)
    assert start["status"] == "RUNNING"
    assert start["event_type"] == "STAGE_START"
    assert end["status"] == "SUCCEEDED"
    assert end["event_type"] == "STAGE_END"
    assert start["span_id"] == end["span_id"]
    assert end["details"]["records_out"] == 10


def test_stage_emits_failure_and_reraises_without_error_text():
    events = []
    with pytest.raises(ValueError, match="synthetic private value"):
        with StageAudit("run-2", "ORDERS", "COPY_STAGING", emit=events.append):
            raise ValueError("synthetic private value")

    start, end = decoded(events)
    assert start["status"] == "RUNNING"
    assert end["status"] == "FAILED"
    assert end["exception_type"] == "ValueError"
    assert "synthetic private value" not in events[1]
