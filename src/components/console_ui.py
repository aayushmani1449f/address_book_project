from __future__ import annotations

from pathlib import Path

from models.contact import Contact
from services.address_book_manager import AddressBookManager
from utils.file_io import FileIOService


class ConsoleUI:
    def __init__(self, manager: AddressBookManager, data_dir: Path) -> None:
        self.manager = manager
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def run(self) -> None:
        while True:
            self._print_menu()
            choice = input("Choose an option: ").strip()

            actions = {
                "1": self.create_address_book,
                "2": self.add_contact,
                "3": self.edit_contact,
                "4": self.delete_contact,
                "5": self.list_books_and_contacts,
                "6": self.search_by_city_or_state,
                "7": self.view_grouped_by_city_or_state,
                "8": self.count_by_city_or_state,
                "9": self.sort_contacts,
                "10": self.save_data,
                "11": self.load_data,
            }

            if choice == "0":
                print("Goodbye.")
                break

            action = actions.get(choice)
            if action:
                action()
            else:
                print("Invalid option. Please try again.")

    def _print_menu(self) -> None:
        print("\n=== Address Book System ===")
        print("1. Create Address Book")
        print("2. Add Contact")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. View Address Books and Contacts")
        print("6. Search by City or State")
        print("7. View Persons Grouped by City or State")
        print("8. Count Contacts by City or State")
        print("9. Sort Contacts")
        print("10. Save Data (TXT/CSV/JSON)")
        print("11. Load Data (TXT/CSV/JSON)")
        print("0. Exit")

    def create_address_book(self) -> None:
        name = input("Enter address book name: ").strip()
        if self.manager.create_book(name):
            print(f"Address book '{name}' created.")
        else:
            print("Invalid name or book already exists.")

    def _choose_book(self) -> str | None:
        books = self.manager.list_books()
        if not books:
            print("No address books found. Create one first.")
            return None
        print("Available books:", ", ".join(books))
        name = input("Enter address book name: ").strip()
        if not self.manager.get_book(name):
            print("Address book not found.")
            return None
        return name

    def _collect_contact_details(self) -> Contact:
        return Contact(
            first_name=input("First name: "),
            last_name=input("Last name: "),
            address=input("Address: "),
            city=input("City: "),
            state=input("State: "),
            zip_code=input("Zip code: "),
            phone_number=input("Phone number: "),
            email=input("Email: "),
        )

    def add_contact(self) -> None:
        book_name = self._choose_book()
        if not book_name:
            return
        contact = self._collect_contact_details()
        if self.manager.add_contact_to_book(book_name, contact):
            print(f"Contact '{contact.full_name}' added to '{book_name}'.")
        else:
            print("Failed to add contact. Duplicate or invalid address book.")

    def edit_contact(self) -> None:
        book_name = self._choose_book()
        if not book_name:
            return

        book = self.manager.get_book(book_name)
        if not book:
            return

        first_name = input("Enter first name to edit: ")
        last_name = input("Enter last name to edit: ")
        contact = book.find_contact(first_name, last_name)
        if not contact:
            print("Contact not found.")
            return

        print("Press Enter to keep existing value.")
        updated_data = {
            "first_name": input(f"First name [{contact.first_name}]: ") or contact.first_name,
            "last_name": input(f"Last name [{contact.last_name}]: ") or contact.last_name,
            "address": input(f"Address [{contact.address}]: ") or contact.address,
            "city": input(f"City [{contact.city}]: ") or contact.city,
            "state": input(f"State [{contact.state}]: ") or contact.state,
            "zip_code": input(f"Zip code [{contact.zip_code}]: ") or contact.zip_code,
            "phone_number": input(f"Phone number [{contact.phone_number}]: ")
            or contact.phone_number,
            "email": input(f"Email [{contact.email}]: ") or contact.email,
        }

        edited = book.edit_contact(first_name, last_name, updated_data)
        if edited:
            print("Contact updated.")
        else:
            print("Update failed (possibly duplicate new name).")

    def delete_contact(self) -> None:
        book_name = self._choose_book()
        if not book_name:
            return

        book = self.manager.get_book(book_name)
        if not book:
            return

        first_name = input("Enter first name to delete: ")
        last_name = input("Enter last name to delete: ")
        if book.delete_contact(first_name, last_name):
            print("Contact deleted.")
        else:
            print("Contact not found.")

    def list_books_and_contacts(self) -> None:
        if not self.manager.address_books:
            print("No address books available.")
            return

        for book_name, book in self.manager.address_books.items():
            print(f"\nAddress Book: {book_name}")
            if not book.contacts:
                print("  (No contacts)")
                continue
            for contact in book.contacts:
                print(self._format_contact(contact, prefix="  "))

    def search_by_city_or_state(self) -> None:
        mode = input("Search by city or state? ").strip().lower()
        if mode not in {"city", "state"}:
            print("Invalid mode.")
            return
        location = input(f"Enter {mode}: ").strip()
        results = self.manager.search_by_city_or_state(location, mode)
        if not results:
            print("No matching contacts found.")
            return
        print(f"Found {len(results)} contact(s):")
        for book_name, contact in results:
            print(f"- [{book_name}] {self._format_contact(contact)}")

    def view_grouped_by_city_or_state(self) -> None:
        mode = input("Group by city or state? ").strip().lower()
        if mode == "city":
            grouped = self.manager.map_city_to_persons()
        elif mode == "state":
            grouped = self.manager.map_state_to_persons()
        else:
            print("Invalid mode.")
            return

        if not grouped:
            print("No contacts available.")
            return

        for key, entries in grouped.items():
            print(f"\n{mode.title()}: {key}")
            for book_name, contact in entries:
                print(f"- [{book_name}] {contact.full_name}")

    def count_by_city_or_state(self) -> None:
        mode = input("Count by city or state? ").strip().lower()
        if mode == "city":
            value = input("Enter city: ").strip()
            total = self.manager.count_by_city(value)
        elif mode == "state":
            value = input("Enter state: ").strip()
            total = self.manager.count_by_state(value)
        else:
            print("Invalid mode.")
            return
        print(f"Total contacts in {mode} '{value}': {total}")

    def sort_contacts(self) -> None:
        book_name = self._choose_book()
        if not book_name:
            return
        book = self.manager.get_book(book_name)
        if not book:
            return

        print("Sort by: name / city / state / zip")
        mode = input("Enter sort mode: ").strip().lower()
        if mode == "name":
            contacts = book.sort_by_name()
        elif mode == "city":
            contacts = book.sort_by_city()
        elif mode == "state":
            contacts = book.sort_by_state()
        elif mode == "zip":
            contacts = book.sort_by_zip()
        else:
            print("Invalid mode.")
            return

        if not contacts:
            print("No contacts to sort.")
            return
        for contact in contacts:
            print(f"- {self._format_contact(contact)}")

    def save_data(self) -> None:
        fmt = input("Save format (txt/csv/json): ").strip().lower()
        if fmt == "txt":
            FileIOService.save_to_text(self.manager, self.data_dir / "address_books.txt")
        elif fmt == "csv":
            FileIOService.save_to_csv(self.manager, self.data_dir / "address_books.csv")
        elif fmt == "json":
            FileIOService.save_to_json(self.manager, self.data_dir / "address_books.json")
        else:
            print("Invalid format.")
            return
        print(f"Data saved as {fmt.upper()}.")

    def load_data(self) -> None:
        fmt = input("Load format (txt/csv/json): ").strip().lower()
        if fmt == "txt":
            self.manager = FileIOService.load_from_text(self.data_dir / "address_books.txt")
        elif fmt == "csv":
            self.manager = FileIOService.load_from_csv(self.data_dir / "address_books.csv")
        elif fmt == "json":
            self.manager = FileIOService.load_from_json(self.data_dir / "address_books.json")
        else:
            print("Invalid format.")
            return
        print(f"Data loaded from {fmt.upper()}.")

    @staticmethod
    def _format_contact(contact: Contact, prefix: str = "") -> str:
        return (
            f"{prefix}{contact.full_name} | {contact.address}, {contact.city}, {contact.state} "
            f"{contact.zip_code} | {contact.phone_number} | {contact.email}"
        )
