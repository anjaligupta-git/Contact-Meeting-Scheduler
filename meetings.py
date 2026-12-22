from datetime import datetime, timedelta
from database import get_connection
from notifications import show_popup


def add_meeting(title, contact_id, date, time):
    if not title.strip():
        raise ValueError("Meeting title is required.")
    datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    connection = get_connection()
    try:
        with connection:
            connection.execute(
                "INSERT INTO meetings (title, contact_id, date, time) VALUES (?, ?, ?, ?)",
                (title.strip(), contact_id, date, time),
            )
    finally:
        connection.close()


def get_meetings():
    connection = get_connection()
    try:
        return connection.execute("""SELECT m.id, m.title, c.name, m.date, m.time
            FROM meetings m JOIN contacts c ON c.id = m.contact_id
            ORDER BY m.date, m.time""").fetchall()
    finally:
        connection.close()


def delete_meeting(meeting_id):
    connection = get_connection()
    try:
        with connection:
            connection.execute("DELETE FROM meetings WHERE id = ?", (meeting_id,))
    finally:
        connection.close()


def check_reminders():
    connection = get_connection()
    try:
        now = datetime.now()
        with connection:
            rows = connection.execute(
                "SELECT id, title, date, time FROM meetings WHERE reminded = 0"
            ).fetchall()
            for meeting_id, title, date, time in rows:
                try:
                    start = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
                except ValueError:
                    continue
                if now <= start <= now + timedelta(minutes=15):
                    show_popup("Meeting reminder", f"{title} at {time}")
                    connection.execute("UPDATE meetings SET reminded = 1 WHERE id = ?", (meeting_id,))
    finally:
        connection.close()

