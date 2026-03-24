from __future__ import annotations

from models.address_book import AddressBook
from models.contact import Contact


class AddressBookManager:
    def __init__(self) -> None:
        self.address_books: dict[str, AddressBook] = {}

    def create_book(self, name: str) -> bool:
        key = name.strip()
        if not key or key in self.address_books:
            return False
        self.address_books[key] = AddressBook(name=key)
        return True

    def get_book(self, name: str) -> AddressBook | None:
        return self.address_books.get(name.strip())

    def list_books(self) -> list[str]:
        return sorted(self.address_books.keys(), key=str.lower)

    def add_contact_to_book(self, book_name: str, contact: Contact) -> bool:
        book = self.get_book(book_name)
        if not book:
            return False
        return book.add_contact(contact)

    def search_by_city_or_state(self, location: str, mode: str) -> list[tuple[str, Contact]]:
        location = location.strip().lower()
        mode = mode.strip().lower()
        results: list[tuple[str, Contact]] = []
        for book_name, book in self.address_books.items():
            for contact in book.contacts:
                target = contact.city if mode == "city" else contact.state
                if target.lower() == location:
                    results.append((book_name, contact))
        return results

    def map_city_to_persons(self) -> dict[str, list[tuple[str, Contact]]]:
        city_map: dict[str, list[tuple[str, Contact]]] = {}
        for book_name, book in self.address_books.items():
            for contact in book.contacts:
                city_map.setdefault(contact.city, []).append((book_name, contact))
        return city_map

    def map_state_to_persons(self) -> dict[str, list[tuple[str, Contact]]]:
        state_map: dict[str, list[tuple[str, Contact]]] = {}
        for book_name, book in self.address_books.items():
            for contact in book.contacts:
                state_map.setdefault(contact.state, []).append((book_name, contact))
        return state_map

    def count_by_city(self, city: str) -> int:
        return len(self.search_by_city_or_state(city, "city"))

    def count_by_state(self, state: str) -> int:
        return len(self.search_by_city_or_state(state, "state"))

    def to_dict(self) -> dict:
        return {"address_books": [book.to_dict() for book in self.address_books.values()]}

    def load_from_dict(self, data: dict) -> None:
        self.address_books.clear()
        for book_data in data.get("address_books", []):
            book = AddressBook.from_dict(book_data)
            self.address_books[book.name] = book
