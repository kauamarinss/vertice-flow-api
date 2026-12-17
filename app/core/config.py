from __future__ import annotations

import base64
import binascii
import json
from functools import lru_cache
from typing import Annotated, Any, Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    env: Literal["dev", "test", "prod"] = "dev"

    database_url_app: str = (
        "postgresql+asyncpg://vertice_app:vertice_app_dev@localhost:5433/vertice"
    )
    database_url_platform: str = (
        "postgresql+asyncpg://vertice_platform:vertice_platform_dev@localhost:5433/vertice"
    )
    database_url_migrator: str = (
        "postgresql+asyncpg://vertice_migrator:vertice_migrator_dev@localhost:5433/vertice"
    )

    frontend_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["http://localhost:5173", "http://localhost:3000"]
    )
    frontend_base_url: str = "http://localhost:5173"
    public_api_base_url: str = "http://localhost:8000"

    cookie_domain: str | None = None
    cookie_secure: bool = False

    vertice_master_key: SecretStr = SecretStr(
        "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
    )
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    # Variáveis previstas para etapas futuras (opcionais na BE-01)
    s3_endpoint: str | None = None
    s3_bucket: str | None = None
    s3_backup_bucket: str | None = None
    s3_access_key: SecretStr | None = None
    s3_secret_key: SecretStr | None = None
    s3_region: str | None = None

    mail_provider: Literal["console", "resend", "smtp"] = "console"
    resend_api_key: SecretStr | None = None
    mail_from: str | None = None

    sentry_dsn: SecretStr | None = None
    contract_source: str | None = None

    @field_validator("frontend_origins", mode="before")
    @classmethod
    def _parse_frontend_origins(cls, value: Any) -> list[str]:
        if isinstance(value, list):
            return [str(item).strip() for item in value if str(item).strip()]
        if isinstance(value, str):
            raw = value.strip()
            if not raw:
                return []
            if raw.startswith("["):
                parsed = json.loads(raw)
                if not isinstance(parsed, list):
                    raise ValueError("FRONTEND_ORIGINS JSON deve ser uma lista de strings.")
                return [str(item).strip() for item in parsed if str(item).strip()]
            return [origin.strip() for origin in raw.split(",") if origin.strip()]
        raise ValueError("FRONTEND_ORIGINS deve ser lista ou string separada por vírgulas.")

    @field_validator("cookie_domain", mode="before")
    @classmethod
    def _empty_str_to_none(cls, value: Any) -> Any:
        if isinstance(value, str) and not value.strip():
            return None
        return value

    @field_validator("log_level", mode="before")
    @classmethod
    def _normalize_log_level(cls, value: Any) -> Any:
        if isinstance(value, str):
            return value.strip().upper()
        return value

    @field_validator("vertice_master_key")
    @classmethod
    def _validate_master_key(cls, value: SecretStr) -> SecretStr:
        raw_value = value.get_secret_value().strip()
        try:
            decoded = base64.b64decode(raw_value, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise ValueError("VERTICE_MASTER_KEY deve ser base64 válido.") from exc
        if len(decoded) != 32:
            raise ValueError(
                "VERTICE_MASTER_KEY deve decodificar para exatamente 32 bytes "
                f"(recebido: {len(decoded)})."
            )
        return SecretStr(raw_value)

    @property
    def master_key_bytes(self) -> bytes:
        return base64.b64decode(self.vertice_master_key.get_secret_value(), validate=True)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
