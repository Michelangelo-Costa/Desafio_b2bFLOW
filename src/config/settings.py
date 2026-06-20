from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise EnvironmentError(f"Variável de ambiente obrigatória não definida: {name}")
    return value


@dataclass(frozen=True)
class SupabaseConfig:
    url: str
    key: str


@dataclass(frozen=True)
class ZAPIConfig:
    instance_id: str
    token: str
    client_token: str


@dataclass(frozen=True)
class Settings:
    supabase: SupabaseConfig
    zapi: ZAPIConfig
    max_contacts: int
    table_name: str


def load_settings() -> Settings:
    env_path = Path(__file__).resolve().parents[2] / ".env"
    load_dotenv(env_path)

    max_contacts = int(os.getenv("MAX_CONTACTS", "3"))

    return Settings(
        supabase=SupabaseConfig(
            url=_require("SUPABASE_URL"),
            key=_require("SUPABASE_KEY"),
        ),
        zapi=ZAPIConfig(
            instance_id=_require("ZAPI_INSTANCE_ID"),
            token=_require("ZAPI_TOKEN"),
            client_token=_require("ZAPI_CLIENT_TOKEN"),
        ),
        max_contacts=max_contacts,
        table_name=os.getenv("SUPABASE_TABLE", "contacts"),
    )
