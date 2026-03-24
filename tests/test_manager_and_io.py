from services.address_book_manager import AddressBookManager
from models.contact import Contact
from utils.file_io import FileIOService


def make_contact(first: str, last: str, city: str, state: str) -> Contact:
    return Contact(
        first_name=first,
        last_name=last,
        address="Somewhere",
        city=city,
        state=state,
        zip_code="00000",
        phone_number="1111111111",
        email=f"{first.lower()}.{last.lower()}@example.com",
    )


def test_manager_search_and_count() -> None:
    manager = AddressBookManager()
    manager.create_book("BookA")
    manager.create_book("BookB")

    manager.add_contact_to_book("BookA", make_contact("A", "One", "Pune", "MH"))
    manager.add_contact_to_book("BookB", make_contact("B", "Two", "Pune", "MH"))
    manager.add_contact_to_book("BookB", make_contact("C", "Three", "Mumbai", "MH"))

    assert len(manager.search_by_city_or_state("Pune", "city")) == 2
    assert manager.count_by_city("Pune") == 2
    assert manager.count_by_state("MH") == 3


def test_json_round_trip(tmp_path) -> None:
    manager = AddressBookManager()
    manager.create_book("BookA")
    manager.add_contact_to_book("BookA", make_contact("John", "Doe", "CityX", "StateY"))

    file_path = tmp_path / "address_books.json"
    FileIOService.save_to_json(manager, file_path)
    loaded = FileIOService.load_from_json(file_path)

    book = loaded.get_book("BookA")
    assert book is not None
    assert len(book.contacts) == 1
    assert book.contacts[0].full_name == "John Doe"
