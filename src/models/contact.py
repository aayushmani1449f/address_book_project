from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass
class Contact:
    first_name: str
    last_name: str
    address: str
    city: str
    state: str
    zip_code: str
    phone_number: str
    email: str

    def __post_init__(self) -> None:
        self.first_name = self.first_name.strip()
        self.last_name = self.last_name.strip()
        self.address = self.address.strip()
        self.city = self.city.strip()
        self.state = self.state.strip()
        self.zip_code = self.zip_code.strip()
        self.phone_number = self.phone_number.strip()
        self.email = self.email.strip()

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()

    @property
    def key(self) -> tuple[str, str]:
        return (self.first_name.lower(), self.last_name.lower())

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Contact":
        return cls(
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name", ""),
            address=data.get("address", ""),
            city=data.get("city", ""),
            state=data.get("state", ""),
            zip_code=data.get("zip_code", ""),
            phone_number=data.get("phone_number", ""),
            email=data.get("email", ""),
        )
