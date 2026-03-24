from __future__ import annotations

from collections import defaultdict

from models.contact import Contact


class AddressBook:
    def __init__(self, name: str) -> None:
        self.name = name.strip()
        self.contacts: list[Contact] = []

    def add_contact(self, contact: Contact) -> bool:
        if self.is_duplicate(contact.first_name, contact.last_name):
            return False
        self.contacts.append(contact)
        return True

    def is_duplicate(self, first_name: str, last_name: str) -> bool:
        key = (first_name.strip().lower(), last_name.strip().lower())
        return any(contact.key == key for contact in self.contacts)

    def find_contact(self, first_name: str, last_name: str) -> Contact | None:
        key = (first_name.strip().lower(), last_name.strip().lower())
        for contact in self.contacts:
            if contact.key == key:
                return contact
        return None

    def edit_contact(
        self, first_name: str, last_name: str, updated_data: dict
    ) -> Contact | None:
        contact = self.find_contact(first_name, last_name)
        if not contact:
            return None

        new_first_name = updated_data.get("first_name", contact.first_name)
        new_last_name = updated_data.get("last_name", contact.last_name)
        if (
            (new_first_name.lower(), new_last_name.lower()) != contact.key
            and self.is_duplicate(new_first_name, new_last_name)
        ):
            return None

        for key, value in updated_data.items():
            if hasattr(contact, key):
                setattr(contact, key, value.strip() if isinstance(value, str) else value)
        return contact

    def delete_contact(self, first_name: str, last_name: str) -> bool:
        contact = self.find_contact(first_name, last_name)
        if not contact:
            return False
        self.contacts.remove(contact)
        return True

    def sort_by_name(self) -> list[Contact]:
        return sorted(self.contacts, key=lambda c: (c.first_name.lower(), c.last_name.lower()))

    def sort_by_city(self) -> list[Contact]:
        return sorted(self.contacts, key=lambda c: c.city.lower())

    def sort_by_state(self) -> list[Contact]:
        return sorted(self.contacts, key=lambda c: c.state.lower())

    def sort_by_zip(self) -> list[Contact]:
        return sorted(self.contacts, key=lambda c: c.zip_code.lower())

    def view_by_city(self) -> dict[str, list[Contact]]:
        city_map: dict[str, list[Contact]] = defaultdict(list)
        for contact in self.contacts:
            city_map[contact.city].append(contact)
        return dict(city_map)

    def view_by_state(self) -> dict[str, list[Contact]]:
        state_map: dict[str, list[Contact]] = defaultdict(list)
        for contact in self.contacts:
            state_map[contact.state].append(contact)
        return dict(state_map)

    def to_dict(self) -> dict:
        return {"name": self.name, "contacts": [contact.to_dict() for contact in self.contacts]}

    @classmethod
    def from_dict(cls, data: dict) -> "AddressBook":
        book = cls(name=data.get("name", "Unnamed"))
        for contact_data in data.get("contacts", []):
            book.add_contact(Contact.from_dict(contact_data))
        return book
