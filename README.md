# Contact Meeting Scheduler

A Python desktop application for organizing contacts and scheduling meetings with Tkinter and SQLite.

## Features

- Add, view and delete contacts
- Schedule and delete meetings linked to contacts
- Browse meetings in a monthly calendar
- Receive in-app reminders for meetings starting within 15 minutes while the dashboard is open

## Run locally

Install Python 3 with Tkinter support, then open a terminal in the project folder.

```powershell
python main.py
```

Use the sign-up option on the login screen to create a local account. The application creates `app.db` in the project folder on first launch.

## Tests

```powershell
python -m unittest test_scheduler
```

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Desktop dashboard and calendar |
| `login.py` | Login and sign-up screen |
| `database.py` | SQLite initialization |
| `contacts.py` | Contact operations |
| `meetings.py` | Meeting operations and reminders |
| `notifications.py` | In-app reminder popup |
| `test_scheduler.py` | Database operation tests |

## Data

Database files are created locally and are excluded from Git. Deleting a contact also deletes its scheduled meetings.

