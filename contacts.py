from database import get_connection


def add_contact(name, phone, email, address):
    if not name.strip():
        raise ValueError("Name is required.")
    connection = get_connection()
    try:
        with connection:
            connection.execute(
                "INSERT INTO contacts (name, phone, email, address) VALUES (?, ?, ?, ?)",
                (name.strip(), phone, email, address),
            )
    finally:
        connection.close()


def get_contacts():
    connection = get_connection()
    try:
        return connection.execute(
            "SELECT id, name, phone, email, address FROM contacts ORDER BY name"
        ).fetchall()
    finally:
        connection.close()


def delete_contact(contact_id):
    connection = get_connection()
    try:
        with connection:
            connection.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    finally:
        connection.close()

