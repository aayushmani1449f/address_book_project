from models.address_book import AddressBook
from models.contact import Contact


def make_contact(first: str, last: str, city: str = "City", state: str = "State") -> Contact:
    return Contact(
        first_name=first,
        last_name=last,
        address="123 Road",
        city=city,
        state=state,
        zip_code="12345",
        phone_number="9999999999",
        email=f"{first.lower()}@example.com",
    )


def test_add_contact_and_prevent_duplicates() -> None:
    book = AddressBook("Friends")
    assert book.add_contact(make_contact("John", "Doe")) is True
    assert book.add_contact(make_contact("John", "Doe")) is False
    assert len(book.contacts) == 1


def test_edit_contact() -> None:
    book = AddressBook("Family")
    book.add_contact(make_contact("Jane", "Doe", city="OldCity"))

    updated = book.edit_contact("Jane", "Doe", {"city": "NewCity"})
    assert updated is not None
    assert updated.city == "NewCity"


def test_delete_contact() -> None:
    book = AddressBook("Work")
    book.add_contact(make_contact("Alex", "Smith"))
    assert book.delete_contact("Alex", "Smith") is True
    assert book.delete_contact("Alex", "Smith") is False
