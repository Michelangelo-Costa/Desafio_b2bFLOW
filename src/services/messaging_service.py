from __future__ import annotations

import time

import httpx

from src.config.settings import ZAPIConfig
from src.models.contact import Contact, MessageResult
from src.utils.logger import get_logger

logger = get_logger(__name__)

MAX_RETRIES = 3
BACKOFF_BASE = 2
TIMEOUT_SECONDS = 30


class MessagingService:
    def __init__(self, config: ZAPIConfig) -> None:
        self._config = config
        self._base_url = (
            f"https://api.z-api.io/instances/{config.instance_id}/token/{config.token}"
        )

    def _send_text(self, phone: str, message: str) -> httpx.Response:
        url = f"{self._base_url}/send-text"
        headers = {
            "Content-Type": "application/json",
            "Client-Token": self._config.client_token,
        }
        payload = {"phone": phone, "message": message}

        return httpx.post(url, json=payload, headers=headers, timeout=TIMEOUT_SECONDS)

    def send_greeting(self, contact: Contact) -> MessageResult:
        phone = contact.phone_normalized
        message = contact.greeting_message
        detail = ""

        logger.info("Enviando mensagem para %s (%s)...", contact.name, phone)

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                response = self._send_text(phone, message)
                response.raise_for_status()

                logger.info("Mensagem enviada com sucesso para %s", contact.name)
                return MessageResult(contact=contact, success=True, detail="Enviado")

            except httpx.HTTPStatusError as exc:
                detail = f"HTTP {exc.response.status_code}"
                logger.warning(
                    "Tentativa %d/%d falhou para %s: %s",
                    attempt, MAX_RETRIES, contact.name, detail,
                )
            except httpx.RequestError as exc:
                detail = str(exc)
                logger.warning(
                    "Tentativa %d/%d falhou para %s: %s",
                    attempt, MAX_RETRIES, contact.name, detail,
                )

            if attempt < MAX_RETRIES:
                wait = BACKOFF_BASE ** attempt
                logger.info("Aguardando %ds antes de nova tentativa...", wait)
                time.sleep(wait)

        logger.error("Falha definitiva ao enviar mensagem para %s", contact.name)
        return MessageResult(contact=contact, success=False, detail=detail)

    def send_batch(self, contacts: list[Contact]) -> list[MessageResult]:
        results: list[MessageResult] = []

        for i, contact in enumerate(contacts, start=1):
            logger.info("--- Contato %d/%d ---", i, len(contacts))
            result = self.send_greeting(contact)
            results.append(result)

            if i < len(contacts):
                logger.info("Intervalo de 2s entre envios (rate-limit)...")
                time.sleep(2)

        return results
