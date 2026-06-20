"""
Desafio b2bFLOW — Disparo de mensagens personalizadas via WhatsApp.

Lê contatos cadastrados no Supabase e envia, via Z-API,
a mensagem: "Olá, <nome_contato> tudo bem com você?"
"""

from __future__ import annotations

import sys

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

from src.config.settings import load_settings
from src.models.contact import MessageResult
from src.repositories.contact_repository import ContactRepository
from src.services.contact_service import ContactService
from src.services.messaging_service import MessagingService
from src.utils.logger import get_logger

logger = get_logger("main")


def print_report(results: list[MessageResult]) -> None:
    total = len(results)
    sent = sum(1 for r in results if r.success)
    failed = total - sent

    print("\n" + "=" * 50)
    print("  RELATÓRIO DE ENVIO")
    print("=" * 50)

    for r in results:
        status = "\033[32mOK\033[0m" if r.success else "\033[31mFALHA\033[0m"
        print(f"  {r.contact.name:<20} | {r.contact.phone_normalized} | {status} | {r.detail}")

    print("-" * 50)
    print(f"  Total: {total}  |  Enviados: {sent}  |  Falhas: {failed}")
    print("=" * 50 + "\n")


def main() -> None:
    logger.info("Iniciando disparo de mensagens — Desafio b2bFLOW")

    try:
        settings = load_settings()
    except EnvironmentError as exc:
        logger.critical("Erro de configuração: %s", exc)
        sys.exit(1)

    repository = ContactRepository(settings.supabase, settings.table_name)
    contact_service = ContactService(repository)
    messaging_service = MessagingService(settings.zapi)

    contacts = contact_service.get_contacts(limit=settings.max_contacts)

    if not contacts:
        logger.warning("Nenhum contato válido encontrado. Encerrando.")
        sys.exit(0)

    results = messaging_service.send_batch(contacts)
    print_report(results)

    if all(r.success for r in results):
        logger.info("Todos os envios concluídos com sucesso!")
    else:
        logger.warning("Alguns envios falharam. Verifique o relatório acima.")
        sys.exit(1)


if __name__ == "__main__":
    main()
