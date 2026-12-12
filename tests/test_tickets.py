import os
import sys
import tempfile
import unittest

# Use a throwaway database so the tests never touch tickets.db
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient

import main


class TicketTests(unittest.TestCase):
    def setUp(self):
        main.Base.metadata.drop_all(bind=main.engine)
        main.Base.metadata.create_all(bind=main.engine)
        self.client = TestClient(main.app)

    def create(self, priority="Medium"):
        params = {"title": "Printer", "description": "Not printing", "priority": priority}
        return self.client.post("/tickets/", params=params).json()

    def move(self, ticket_id, status):
        return self.client.put(f"/tickets/{ticket_id}/status", params={"new_status": status})

    def test_new_ticket_is_open(self):
        self.assertEqual(self.create()["status"], "Open")

    def test_filter_by_priority(self):
        self.create("High")
        self.create("Low")
        result = self.client.get("/tickets/", params={"priority": "High"}).json()
        self.assertEqual([t["priority"] for t in result], ["High"])

    def test_open_to_in_progress_to_closed(self):
        ticket_id = self.create()["id"]
        self.assertEqual(self.move(ticket_id, "In-Progress").status_code, 200)
        self.assertEqual(self.move(ticket_id, "Closed").json()["status"], "Closed")

    def test_cannot_skip_in_progress(self):
        self.assertEqual(self.move(self.create()["id"], "Closed").status_code, 400)

    def test_unknown_ticket(self):
        self.assertEqual(self.move(999, "In-Progress").status_code, 404)


if __name__ == "__main__":
    unittest.main()
