from __future__ import annotations

import base64
import json
import logging
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from app.core.clock import FrozenClock, SystemClock
from app.core.config import Settings
from app.core.ids import new_request_id, new_ulid
from app.core.logging import (
    JsonLogFormatter,
    reset_org_id,
    reset_request_id,
    reset_user_id,
    set_org_id,
    set_request_id,
    set_user_id,
)


def test_settings_parses_comma_and_json_frontend_origins() -> None:
    s1 = Settings(frontend_origins="https://app.vertice.io, https://admin.vertice.io")
    assert s1.frontend_origins == ["https://app.vertice.io", "https://admin.vertice.io"]

    s2 = Settings(frontend_origins='["https://one.vertice.io", "https://two.vertice.io"]')
    assert s2.frontend_origins == ["https://one.vertice.io", "https://two.vertice.io"]


def test_settings_validates_32_byte_base64_master_key() -> None:
    valid_key = base64.b64encode(b"0" * 32).decode("ascii")
    settings = Settings(vertice_master_key=valid_key)
    assert len(settings.master_key_bytes) == 32

    short_key = base64.b64encode(b"short").decode("ascii")
    with pytest.raises(ValidationError):
        Settings(vertice_master_key=short_key)

    with pytest.raises(ValidationError):
        Settings(vertice_master_key="not-valid-base64!!!")


def test_settings_normalizes_empty_cookie_domain_to_none() -> None:
    settings = Settings(cookie_domain="   ")
    assert settings.cookie_domain is None


def test_clock_frozen_and_system() -> None:
    frozen = FrozenClock(datetime(2026, 6, 1, 10, 0, 0, tzinfo=UTC))
    assert frozen.now() == datetime(2026, 6, 1, 10, 0, 0, tzinfo=UTC)

    advanced = frozen.advance(minutes=15, seconds=30)
    assert advanced == datetime(2026, 6, 1, 10, 15, 30, tzinfo=UTC)
    assert frozen.now() == advanced

    system_now = SystemClock().now()
    assert system_now.tzinfo is UTC


def test_ids_generation() -> None:
    uid_1 = new_ulid()
    uid_2 = new_ulid()
    assert len(uid_1) == 26
    assert uid_1 != uid_2

    req_id = new_request_id()
    assert req_id.startswith("req_")


def test_json_log_formatter_includes_contextvars() -> None:
    formatter = JsonLogFormatter()
    t_req = set_request_id("req_unit_1")
    t_org = set_org_id("org_unit_2")
    t_usr = set_user_id("usr_unit_3")
    try:
        record = logging.LogRecord(
            name="app.test",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg="hello %s",
            args=("world",),
            exc_info=None,
        )
        payload = json.loads(formatter.format(record))
    finally:
        reset_user_id(t_usr)
        reset_org_id(t_org)
        reset_request_id(t_req)

    assert payload["message"] == "hello world"
    assert payload["level"] == "INFO"
    assert payload["request_id"] == "req_unit_1"
    assert payload["org_id"] == "org_unit_2"
    assert payload["user_id"] == "usr_unit_3"
    assert payload["timestamp"].endswith("+00:00")
