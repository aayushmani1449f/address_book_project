from __future__ import annotations

from pathlib import Path

from components.console_ui import ConsoleUI
from services.address_book_manager import AddressBookManager


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"
    manager = AddressBookManager()
    ui = ConsoleUI(manager=manager, data_dir=data_dir)
    ui.run()


if __name__ == "__main__":
    main()
