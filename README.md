# CaseFile: A Python Investigation & Case Management System

A Python command-line application built with Object-Oriented Programming (OOP) that simulates a structured investigation and case management system.

CaseFile allows you to create and manage investigation cases, record clues, witnesses, and notes, track case statistics, securely authenticate users, and save or load cases using JSON files.

---

## Features

- Case Management: Create, view, list, search, close, and reopen investigation cases.
- Clue Management: Add clues with different types, locations, and sources, then verify or unverify them.
- Witness Management: Add witnesses, store their information, update statements, and connect witnesses to clues.
- Note Management: Create, view, update, and delete investigation notes.
- Case Statistics: View statistics such as total clues, verified clues, witnesses, notes, and clue-witness relationships.
- Password Authentication: Protect the application with a password system using secure password hashing and randomly generated salts.
- Password Management: Set, change, verify, and remove the application password.
- JSON Persistence: Save and load complete case files using JSON.
- Custom Exception Handling: Uses dedicated exception classes to handle invalid operations and corrupted data.
- Modular Architecture: Separates models, authentication, storage, exceptions, and the main CLI into different modules.

---

## Project Structure

```text
casefile/
├── main.py
│
├── auth/
│   └── authentication.py
│
├── exceptions/
│   └── exceptions.py
│
├── models/
│   ├── cases.py
│   ├── clues.py
│   ├── notes.py
│   └── witnesses.py
│
├── storage/
│   ├── json_storage.py
│   ├── auth.json
│   └── cases/
│
├── tests/
│
└── README.md
```

### Main Components

| Component | Purpose |
|---|---|
| `main.py` | CLI, authentication flow, and application control |
| `authentication.py` | Password creation, verification, changing, and removal |
| `cases.py` | Case model and case-related operations |
| `clues.py` | Clue model and clue-related operations |
| `witnesses.py` | Witness model and witness-related operations |
| `notes.py` | Note model and note-related operations |
| `exceptions.py` | Custom exception classes |
| `json_storage.py` | Saving and loading cases as JSON |
| `tests/` | Automated tests |

---

## Requirements

CaseFile requires:

- Python 3.10 or newer
- No third-party packages are required for the core application

### Verify Python Installation

```bash
python --version
```

Make sure the installed version is Python 3.10 or newer.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate into the project directory:

```bash
cd casefile
```

CaseFile does not require a separate dependency installation for the core CLI.

---

## Running CaseFile

Start the application with:

```bash
python main.py
```

Before logging in for the first time, create a password:

```bash
python main.py --set-password
```

After setting a password, log in with:

```bash
python main.py --login
```

A successful login will open the CaseFile command-line interface.

---

## Authentication

CaseFile provides several authentication commands.

### Set Password

```bash
python main.py --set-password
```

Creates the initial application password.

### Login

```bash
python main.py --login
```

Verifies the password and starts the CaseFile CLI.

### Change Password

```bash
python main.py --change-password
```

Requires the current password before allowing a new password to be created.

### Remove Password

```bash
python main.py --remove-password
```

Removes the existing password after authentication.

---

## Security

CaseFile does not store passwords as plain text.

Passwords are processed using:

```text
PBKDF2-HMAC-SHA256
```

with a randomly generated salt and a high iteration count.

The authentication system uses Python's:

```python
hashlib
hmac
secrets
```

modules.

Because only derived password information is stored, the original password cannot be recovered from `auth.json` if it is forgotten.

---

## Main Menu

After authentication, CaseFile provides the following menu:

```text
========== CASEFILE ==========

1.  Create Case
2.  View Case
3.  List Cases
4.  Search Cases
5.  Close Case
6.  Reopen Case
7.  Add Clue
8.  View Clue
9.  Verify Clue
10. Unverify Clue
11. Add Witness
12. View Witness
13. Update Witness Statement
14. Link Clue to Witness
15. Unlink Clue from Witness
16. Add Note
17. View Note
18. Update Note
19. Delete Note
20. View Case Statistics
21. Save Case
22. Load Case
23. Exit
```

---

## Case Management

### Create Case

Creates a new investigation case using:

- Case ID
- Case title
- Case description

Every case starts with an `OPEN` status.

### Search Cases

Cases can be searched using keywords from their titles and descriptions.

Searches are case-insensitive.

### Close and Reopen Cases

Cases can be closed when an investigation is finished and reopened if further investigation is required.

---

## Clue Management

Each clue contains information such as:

- Clue ID
- Clue type
- Description
- Location
- Source
- Verification status
- Creation time

Supported clue types:

```text
PHYSICAL
DOCUMENT
TESTIMONY
DIGITAL
OTHER
```

Clues can also be verified or unverified during an investigation.

---

## Witness Management

Witness records can contain:

- Witness ID
- Name
- Statement
- Age
- Contact information
- Linked clues

Witness statements can be updated after the witness provides additional information.

Clues can also be linked to or unlinked from witnesses.

---

## Note Management

Investigation notes can be used to store additional information about a case.

CaseFile supports:

- Creating notes
- Viewing notes
- Updating notes
- Deleting notes

Each note also records its creation time.

---

## Case Statistics

CaseFile can display statistics for an investigation, including:

- Total clues
- Verified clues
- Unverified clues
- Total witnesses
- Total notes
- Linked clues

This provides a quick overview of the current state of a case.

---

## Data Storage

CaseFile uses JSON for persistent case storage.

Saved cases are stored inside:

```text
storage/cases/
```

Authentication data is stored separately in:

```text
storage/auth.json
```

JSON was chosen because it is:

- Human-readable
- Lightweight
- Easy to serialize and deserialize
- Portable
- Built directly into Python

Case creation times, clue creation times, note creation times, and other datetime values are serialized using ISO 8601 formatting.

---

## Error Handling

CaseFile uses custom exception classes instead of relying entirely on generic Python exceptions.

The project includes exceptions for situations such as:

- Invalid case data
- Duplicate cases
- Missing cases
- Invalid clues
- Duplicate clues
- Missing witnesses
- Duplicate witnesses
- Duplicate notes
- Missing notes
- Invalid or corrupted save files
- Invalid passwords
- Missing passwords
- Passwords that are too short
- Attempting to create an already existing password

This allows expected user errors to be handled without crashing the application.

---

## Saving and Loading Cases

Cases can be saved from the main menu using:

```text
21. Save Case
```

Saved cases can later be restored using:

```text
22. Load Case
```

Case data is reconstructed into the appropriate Python objects when loaded.

This means a saved case does not just contain raw information. Its clues, witnesses, notes, relationships, and other data are restored into the application's object structure.

---

## Testing

Automated tests are stored in:

```text
tests/
```

The test suite is intended to verify:

- Model behavior
- Validation
- Exception handling
- Authentication
- Password operations
- JSON saving and loading
- Case relationships
- Other core functionality

Run the tests with:

```bash
python -m pytest
```

---

## Development

CaseFile was created as a larger Python project for practicing real-world software development concepts.

The project focuses on:

- Object-Oriented Programming
- Modular architecture
- Exception handling
- Authentication
- Password security
- JSON serialization
- File handling
- Command-line interfaces
- Automated testing
- Data validation
- Project organization

The architecture is also designed so that the existing backend can later be connected to a graphical user interface.

---

## Current Status

**CLI Feature Complete**

The core CaseFile command-line application has been implemented with:

- Case management
- Clue management
- Witness management
- Note management
- Case statistics
- Authentication
- Password management
- JSON persistence
- Custom exceptions
- CLI interaction

The next development stage is focused on testing, refinement, and eventually building a graphical interface using CustomTkinter.

---

## Future Plans

Potential future improvements include:

- CustomTkinter graphical interface
- Improved case dashboard
- More advanced search and filtering
- Additional investigation statistics
- Expanded case relationships
- More comprehensive automated testing
- Improved data export
- Better UI organization
- Standalone executable builds

---

## Troubleshooting

### `ModuleNotFoundError`

Make sure you are running the program from the root CaseFile directory containing `main.py`.

For example:

```bash
cd casefile
python main.py
```

Do not run the application from inside one of its subdirectories.

### Password Forgotten

The original password cannot be recovered because CaseFile stores derived password information rather than the original password.

The authentication data can be reset by removing the existing authentication data from:

```text
storage/auth.json
```

A new password can then be created with:

```bash
python main.py --set-password
```

### Save File Errors

If a case file is invalid or corrupted, CaseFile reports the problem using its file-related exceptions instead of silently loading invalid data.

---

## Versions

### v1.0 -> The first version of CaseMaster.
### v1.1 -> Coming Soon.

---

## License

This project is currently intended as a personal learning and development project.

If an open-source license is added to the repository, this section should be updated accordingly.

---

## Author

**Arihaan Yadav**

CaseFile is a personal Python project created to explore software development, object-oriented programming, application architecture, authentication, data persistence, and building a larger application from the ground up.