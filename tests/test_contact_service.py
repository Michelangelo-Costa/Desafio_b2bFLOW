from unittest.mock import MagicMock

from src.models.contact import Contact
from src.services.contact_service import ContactService


class TestContactService:
    def _make_service(self, contacts: list[Contact]) -> ContactService:
        repo = MagicMock()
        repo.fetch_limited.return_value = contacts
        return ContactService(repo)

    def test_returns_valid_contacts(self):
        contacts = [
            Contact(id=1, name="João", phone="5511999999999"),
            Contact(id=2, name="Ana", phone="5521988888888"),
        ]
        service = self._make_service(contacts)
        result = service.get_contacts(limit=3)
        assert len(result) == 2

    def test_filters_out_invalid_contacts(self):
        contacts = [
            Contact(id=1, name="João", phone="5511999999999"),
            Contact(id=2, name="", phone="5521988888888"),
            Contact(id=3, name="Ana", phone="123"),
        ]
        service = self._make_service(contacts)
        result = service.get_contacts(limit=3)
        assert len(result) == 1
        assert result[0].name == "João"

    def test_returns_empty_when_no_valid_contacts(self):
        contacts = [
            Contact(id=1, name="", phone="5511999999999"),
        ]
        service = self._make_service(contacts)
        result = service.get_contacts(limit=3)
        assert len(result) == 0
