from __future__ import annotations

from ulid import ULID


def new_ulid() -> str:
    return str(ULID())


def new_request_id() -> str:
    return f"req_{ULID()}"
