from __future__ import annotations

from src.models.contact import Contact
from src.repositories.contact_repository import ContactRepository
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ContactService:
    def __init__(self, repository: ContactRepository) -> None:
        self._repository = repository

    def get_contacts(self, limit: int) -> list[Contact]:
        contacts = self._repository.fetch_limited(limit)

        valid: list[Contact] = []
        for contact in contacts:
            if contact.is_valid():
                valid.append(contact)
            else:
                logger.warning(
                    "Contato ignorado (dados inválidos): id=%d, name='%s', phone='%s'",
                    contact.id,
                    contact.name,
                    contact.phone,
                )

        logger.info("Contatos válidos para envio: %d", len(valid))
        return valid
