import tempfile
import unittest
from pathlib import Path

from ticketdesk import TicketDesk


class TicketDeskTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "tickets.db"
        self.desk = TicketDesk(self.database_path)

    def tearDown(self):
        self.desk.close()
        self.temp_dir.cleanup()

    def test_create_list_and_search_tickets_in_priority_order(self):
        self.desk.create_ticket("Printer issue", "Paper jam", "low")
        urgent_id = self.desk.create_ticket("Network down", "Office outage", "urgent")
        self.desk.create_ticket("Laptop setup", "New starter", "high")

        tickets = self.desk.list_tickets()
        self.assertEqual([ticket["priority"] for ticket in tickets], ["urgent", "high", "low"])
        self.assertEqual(self.desk.search_tickets("OUTAGE")[0]["id"], urgent_id)
        self.assertEqual(self.desk.search_tickets("missing"), [])
        self.assertEqual(self.desk.search_tickets("  "), [])

    def test_status_delete_and_statistics(self):
        ticket_id = self.desk.create_ticket("Email access")
        self.assertTrue(self.desk.update_status(ticket_id, "in_progress"))
        self.assertFalse(self.desk.update_status(999, "resolved"))
        self.assertEqual(
            self.desk.statistics(),
            {"total": 1, "by_status": {"open": 0, "in_progress": 1, "resolved": 0}},
        )
        self.assertTrue(self.desk.delete_ticket(ticket_id))
        self.assertFalse(self.desk.delete_ticket(ticket_id))
        self.assertEqual(self.desk.statistics()["total"], 0)

    def test_validation_and_persistence(self):
        with self.assertRaises(ValueError):
            self.desk.create_ticket("  ")
        with self.assertRaises(ValueError):
            self.desk.create_ticket("Valid title", priority="immediate")
        ticket_id = self.desk.create_ticket("VPN access")
        self.desk.close()

        reopened = TicketDesk(self.database_path)
        try:
            self.assertEqual(reopened.list_tickets()[0]["id"], ticket_id)
        finally:
            reopened.close()


if __name__ == "__main__":
    unittest.main()
