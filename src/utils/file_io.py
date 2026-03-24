from __future__ import annotations

import csv
import json
from pathlib import Path

from models.address_book import AddressBook
from models.contact import Contact
from services.address_book_manager import AddressBookManager


class FileIOService:
    @staticmethod
    def save_to_text(manager: AddressBookManager, file_path: Path) -> None:
        lines: list[str] = []
        for book_name, book in manager.address_books.items():
            lines.append(f"[AddressBook] {book_name}")
            for contact in book.contacts:
                lines.append(
                    "|".join(
                        [
                            contact.first_name,
                            contact.last_name,
                            contact.address,
                            contact.city,
                            contact.state,
                            contact.zip_code,
                            contact.phone_number,
                            contact.email,
                        ]
                    )
                )
            lines.append("")
        file_path.write_text("\n".join(lines), encoding="utf-8")

    @staticmethod
    def load_from_text(file_path: Path) -> AddressBookManager:
        manager = AddressBookManager()
        if not file_path.exists():
            return manager

        current_book: AddressBook | None = None
        for raw_line in file_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line:
                continue

            if line.startswith("[AddressBook] "):
                book_name = line.replace("[AddressBook] ", "", 1).strip()
                manager.create_book(book_name)
                current_book = manager.get_book(book_name)
                continue

            if current_book:
                parts = line.split("|")
                if len(parts) == 8:
                    current_book.add_contact(
                        Contact(
                            first_name=parts[0],
                            last_name=parts[1],
                            address=parts[2],
                            city=parts[3],
                            state=parts[4],
                            zip_code=parts[5],
                            phone_number=parts[6],
                            email=parts[7],
                        )
                    )
        return manager

    @staticmethod
    def save_to_csv(manager: AddressBookManager, file_path: Path) -> None:
        with file_path.open(mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(
                [
                    "book_name",
                    "first_name",
                    "last_name",
                    "address",
                    "city",
                    "state",
                    "zip_code",
                    "phone_number",
                    "email",
                ]
            )
            for book_name, book in manager.address_books.items():
                for contact in book.contacts:
                    writer.writerow(
                        [
                            book_name,
                            contact.first_name,
                            contact.last_name,
                            contact.address,
                            contact.city,
                            contact.state,
                            contact.zip_code,
                            contact.phone_number,
                            contact.email,
                        ]
                    )

    @staticmethod
    def load_from_csv(file_path: Path) -> AddressBookManager:
        manager = AddressBookManager()
        if not file_path.exists():
            return manager

        with file_path.open(mode="r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                book_name = row.get("book_name", "").strip()
                if not book_name:
                    continue
                if not manager.get_book(book_name):
                    manager.create_book(book_name)
                manager.add_contact_to_book(
                    book_name,
                    Contact(
                        first_name=row.get("first_name", ""),
                        last_name=row.get("last_name", ""),
                        address=row.get("address", ""),
                        city=row.get("city", ""),
                        state=row.get("state", ""),
                        zip_code=row.get("zip_code", ""),
                        phone_number=row.get("phone_number", ""),
                        email=row.get("email", ""),
                    ),
                )
        return manager

    @staticmethod
    def save_to_json(manager: AddressBookManager, file_path: Path) -> None:
        file_path.write_text(json.dumps(manager.to_dict(), indent=2), encoding="utf-8")

    @staticmethod
    def load_from_json(file_path: Path) -> AddressBookManager:
        manager = AddressBookManager()
        if not file_path.exists():
            return manager

        data = json.loads(file_path.read_text(encoding="utf-8"))
        manager.load_from_dict(data)
        return manager
