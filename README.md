# 📒 Simple Contact Book

A simple command-line contact manager built with Python. It lets you add, remove, search, and visualize your contacts — all saved locally as a JSON file.

---

## Features

- **Add a contact** — Store name, phone number, and category
- **Remove a contact** — Delete a contact by name
- **Display all contacts** — Lists contacts sorted alphabetically
- **Visualize contacts** — Bar chart of contacts grouped by category (via Matplotlib)
- **Search a contact** — Find a contact by name (case-insensitive)
- **Save & Exit** — Contacts are saved to `contact_book.json`

---

## Requirements

- Python 3.x
- [Matplotlib](https://matplotlib.org/)

Install the dependency:

```bash
pip install matplotlib
```

---

## How to Run

```bash
python app.py
```

---

## Usage

Once running, you'll see a menu:

```
-----Contact Menu-----

1. Adding a contact.
2. Removing a contact.
3. Display total contacts.
4. Visualization of contacts.
5. Search a contact
6. Save and Exit
```

Enter the number for the action you want. Contacts are automatically saved to `contact_book.json` after each add/remove operation.

---

## File Structure

```
Simple Contact Book/
├── app.py              # Main application script
├── contact_book.json   # Auto-generated file to store contacts
└── README.md           # Project documentation
```

---

## Notes

- Contact data persists between sessions via `contact_book.json`.
- If the JSON file doesn't exist yet, the app starts fresh automatically.
- The visualization (option 4) opens a bar chart showing how many contacts belong to each category.
