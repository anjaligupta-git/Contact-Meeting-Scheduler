import tempfile
import unittest
from pathlib import Path
import database
import contacts
import meetings


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.original_path = database.DB_PATH
        database.DB_PATH = Path(self.temp.name) / "test.db"
        database.init_db()

    def tearDown(self):
        database.DB_PATH = self.original_path
        self.temp.cleanup()

    def test_contact_and_meeting(self):
        contacts.add_contact("Alex", "123", "alex@example.com", "Example")
        contact_id = contacts.get_contacts()[0][0]
        meetings.add_meeting("Planning", contact_id, "2030-06-12", "10:30")
        self.assertEqual(meetings.get_meetings()[0][1:],
                         ("Planning", "Alex", "2030-06-12", "10:30"))
        contacts.delete_contact(contact_id)
        self.assertEqual(meetings.get_meetings(), [])

    def test_invalid_date(self):
        contacts.add_contact("Alex", "", "", "")
        with self.assertRaises(ValueError):
            meetings.add_meeting("Planning", contacts.get_contacts()[0][0], "invalid", "10:30")


if __name__ == "__main__":
    unittest.main()

