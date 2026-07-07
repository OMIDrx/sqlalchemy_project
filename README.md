# SQLAlchemy Examples

A collection of practical examples demonstrating how to use **SQLAlchemy** with **SQLite** in Python. The project covers database creation, CRUD operations, relationships between tables, and simple command-line database management.

## Features

- Create SQLite databases
- Define ORM models
- Insert records
- Query data
- Update existing records
- Delete records
- Search using filters
- One-to-many relationships
- Command-line CRUD application

## Technologies

- Python
- SQLAlchemy
- SQLite

## Project Structure

```
sqlalchemy-examples/
├── student.py
├── teacher.py
├── relationship.py
├── student_manager.py
└── README.md
```

## Examples Included

### Student Database

- Create student records
- Query students
- Update student information
- Delete records
- Search by ID and name

### Teacher Database

- Manage teacher information
- CRUD operations
- Query using SQLAlchemy ORM

### Database Relationships

Demonstrates a **One-to-Many** relationship between:

- Customer
- Order

using SQLAlchemy's `relationship()` and `ForeignKey`.

### Student Manager

A simple command-line application that allows users to:

- Add students
- View students
- Update records
- Delete records

using SQLite as the database backend.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/sqlalchemy-examples.git
```

Install SQLAlchemy:

```bash
pip install sqlalchemy
```

Run any example:

```bash
python student.py
```

or

```bash
python student_manager.py
```

## Learning Objectives

This project is intended for learning and practicing:

- SQLAlchemy ORM
- SQLite
- CRUD operations
- Database relationships
- Session management

## Contributing

Contributions and improvements are welcome. Feel free to open an issue or submit a pull request.

---

If you found this project helpful, consider giving it a ⭐ on GitHub.
