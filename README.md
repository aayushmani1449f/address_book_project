# Address Book Project (Python)

Console-based Address Book System implementing UC 1-15:
- Contact model and CRUD
- Multiple address books
- Duplicate prevention
- Search/filter/group/count by city/state
- Sorting by name/city/state/zip
- Persistence to TXT/CSV/JSON

## Project Structure

```text
address_book_project/
├── src/
│   ├── components/
│   ├── models/
│   ├── services/
│   ├── utils/
│   └── main.py
├── data/
├── .gitignore
└── README.md
```

## Run

From the workspace root:

```bash
python address_book_project/src/main.py
```

## Testing (pytest)

Install dev dependencies:

```bash
python -m pip install -r address_book_project/requirements-dev.txt
```

Run tests:

```bash
python -m pytest address_book_project
```

## Code Hygiene / Branching Strategy

- Recommended branches:
  - `main` for stable code
  - `develop` for integration
  - `feature/<use-case-or-topic>` for use-case implementation
  - `bugfix/<issue-name>` for fixes
- Suggested hygiene:
  - Keep functions small and focused
  - Use type hints consistently
  - Add concise doc/comments only where logic is not obvious
  - Validate inputs at UI boundaries
  - Keep persistence logic separate from business logic
