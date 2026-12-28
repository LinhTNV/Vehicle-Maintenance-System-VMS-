# Vehicle Maintenance System

A desktop database application built with Python, Tkinter, and SQLite for CS2300 (Databases) at Missouri S&T.

The application manages vehicles, owners, authorized drivers, insurance policies, service centers, and maintenance records. It supports adding, viewing, updating, deleting, and searching records across the database.

## Run the application

Requires Python 3 with Tkinter and SQLite (included with most Python installations).

```bash
python main.py
```

The application creates a local SQLite database with fictional sample records on the first run. Existing databases are not reset. To build a Windows executable, install PyInstaller and run `package_app.bat`.

## Tests

```bash
python -m unittest -v
```

The tests use a temporary database and do not modify your saved records.
