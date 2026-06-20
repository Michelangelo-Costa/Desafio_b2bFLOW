from __future__ import annotations

from typing import Any

from supabase import Client, create_client

from src.config.settings import SupabaseConfig
from src.models.contact import Contact
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ContactRepository:
    def __init__(self, config: SupabaseConfig, table_name: str) -> None:
        self._client: Client = create_client(config.url, config.key)
        self._table = table_name

    @staticmethod
    def _parse_contact(row: dict[str, Any]) -> Contact:
        return Contact(id=row["id"], name=row["name"], phone=row["phone"])

    def fetch_limited(self, limit: int) -> list[Contact]:
        logger.info("Buscando até %d contatos na tabela '%s'...", limit, self._table)
        response = (
            self._client.table(self._table)
            .select("*")
            .limit(limit)
            .execute()
        )

        contacts = [self._parse_contact(row) for row in response.data]
        logger.info("Contatos retornados: %d", len(contacts))
        return contacts
