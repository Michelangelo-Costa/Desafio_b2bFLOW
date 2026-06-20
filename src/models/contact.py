from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class Contact:
    id: int
    name: str
    phone: str

    @property
    def phone_normalized(self) -> str:
        digits = re.sub(r"\D", "", self.phone)
        if not digits.startswith("55"):
            digits = f"55{digits}"
        return digits

    @property
    def greeting_message(self) -> str:
        return f"Olá, {self.name} tudo bem com você?"

    def is_valid(self) -> bool:
        digits = re.sub(r"\D", "", self.phone)
        return bool(self.name and self.name.strip() and 10 <= len(digits) <= 15)


@dataclass
class MessageResult:
    contact: Contact
    success: bool
    detail: str
