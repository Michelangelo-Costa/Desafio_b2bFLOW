from src.models.contact import Contact


class TestPhoneNormalization:
    def test_adds_country_code_when_missing(self):
        contact = Contact(id=1, name="João", phone="11999999999")
        assert contact.phone_normalized == "5511999999999"

    def test_keeps_country_code_when_present(self):
        contact = Contact(id=1, name="João", phone="5511999999999")
        assert contact.phone_normalized == "5511999999999"

    def test_strips_non_digits(self):
        contact = Contact(id=1, name="João", phone="+55 (11) 99999-9999")
        assert contact.phone_normalized == "5511999999999"


class TestGreetingMessage:
    def test_formats_with_contact_name(self):
        contact = Contact(id=1, name="Marcelo Baldi", phone="5511999999999")
        assert contact.greeting_message == "Olá, Marcelo Baldi tudo bem com você?"

    def test_formats_with_single_name(self):
        contact = Contact(id=1, name="Ana", phone="5511999999999")
        assert contact.greeting_message == "Olá, Ana tudo bem com você?"


class TestContactValidation:
    def test_valid_contact(self):
        contact = Contact(id=1, name="João", phone="5511999999999")
        assert contact.is_valid() is True

    def test_invalid_empty_name(self):
        contact = Contact(id=1, name="", phone="5511999999999")
        assert contact.is_valid() is False

    def test_invalid_whitespace_name(self):
        contact = Contact(id=1, name="   ", phone="5511999999999")
        assert contact.is_valid() is False

    def test_invalid_short_phone(self):
        contact = Contact(id=1, name="João", phone="123")
        assert contact.is_valid() is False

    def test_valid_phone_without_country_code(self):
        contact = Contact(id=1, name="João", phone="11999999999")
        assert contact.is_valid() is True
