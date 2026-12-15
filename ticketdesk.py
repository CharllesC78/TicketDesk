import argparse
import sqlite3
from pathlib import Path


PRIORITIES = ("urgent", "high", "normal", "low")
STATUSES = ("open", "in_progress", "resolved")
PRIORITY_ORDER = {priority: order for order, priority in enumerate(PRIORITIES)}


class TicketDesk:
    def __init__(self, database_path):
        self.database_path = str(database_path)
        if self.database_path != ":memory:":
            Path(self.database_path).expanduser().parent.mkdir(parents=True, exist_ok=True)
            self.database_path = str(Path(self.database_path).expanduser())
        self.connection = sqlite3.connect(self.database_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                priority TEXT NOT NULL CHECK (priority IN ('urgent', 'high', 'normal', 'low')),
                status TEXT NOT NULL CHECK (status IN ('open', 'in_progress', 'resolved')),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        self.connection.commit()

    def close(self):
        self.connection.close()

    def create_ticket(self, title, description="", priority="normal"):
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        if priority not in PRIORITIES:
            raise ValueError(f"Priority must be one of: {', '.join(PRIORITIES)}.")
        cursor = self.connection.execute(
            "INSERT INTO tickets (title, description, priority, status) VALUES (?, ?, ?, 'open')",
            (title, description.strip(), priority),
        )
        self.connection.commit()
        return cursor.lastrowid

    def list_tickets(self):
        rows = self.connection.execute(
            "SELECT * FROM tickets ORDER BY created_at DESC, id DESC"
        ).fetchall()
        return sorted(
            (dict(row) for row in rows),
            key=lambda ticket: (PRIORITY_ORDER[ticket["priority"]], -ticket["id"]),
        )

    def update_status(self, ticket_id, status):
        if status not in STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(STATUSES)}.")
        cursor = self.connection.execute(
            "UPDATE tickets SET status = ? WHERE id = ?", (status, ticket_id)
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def search_tickets(self, keyword):
        keyword = keyword.strip()
        if not keyword:
            return []
        rows = self.connection.execute(
            """
            SELECT * FROM tickets
            WHERE instr(lower(title), lower(?)) > 0
               OR instr(lower(description), lower(?)) > 0
            ORDER BY created_at DESC, id DESC
            """,
            (keyword, keyword),
        ).fetchall()
        return sorted(
            (dict(row) for row in rows),
            key=lambda ticket: (PRIORITY_ORDER[ticket["priority"]], -ticket["id"]),
        )

    def delete_ticket(self, ticket_id):
        cursor = self.connection.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))
        self.connection.commit()
        return cursor.rowcount > 0

    def statistics(self):
        total = self.connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        statuses = dict.fromkeys(STATUSES, 0)
        for row in self.connection.execute(
            "SELECT status, COUNT(*) AS count FROM tickets GROUP BY status"
        ):
            statuses[row["status"]] = row["count"]
        return {"total": total, "by_status": statuses}


def _print_tickets(tickets):
    if not tickets:
        print("No tickets found.")
        return
    for ticket in tickets:
        print(
            f"#{ticket['id']} [{ticket['priority']}] [{ticket['status']}] "
            f"{ticket['title']} — {ticket['description']}"
        )


def run_desk(desk):
    actions = {
        "1": "Create ticket",
        "2": "List tickets",
        "3": "Update ticket status",
        "4": "Search tickets",
        "5": "Delete ticket",
        "6": "Show statistics",
        "0": "Exit",
    }
    while True:
        print("\nTicketDesk")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            return
        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            priority = input(f"Priority ({'/'.join(PRIORITIES)}): ").strip().lower()
            try:
                ticket_id = desk.create_ticket(title, description, priority)
                print(f"Ticket #{ticket_id} created.")
            except ValueError as error:
                print(error)
        elif choice == "2":
            _print_tickets(desk.list_tickets())
        elif choice == "3":
            try:
                ticket_id = int(input("Ticket ID: "))
            except ValueError:
                print("Invalid ticket ID.")
                continue
            status = input(f"Status ({'/'.join(STATUSES)}): ").strip().lower()
            try:
                updated = desk.update_status(ticket_id, status)
            except ValueError as error:
                print(error)
                continue
            if updated:
                print(f"Ticket #{ticket_id} updated.")
            else:
                print("Ticket not found.")
        elif choice == "4":
            _print_tickets(desk.search_tickets(input("Search keyword: ")))
        elif choice == "5":
            try:
                ticket_id = int(input("Ticket ID: "))
                if desk.delete_ticket(ticket_id):
                    print(f"Ticket #{ticket_id} deleted.")
                else:
                    print("Ticket not found.")
            except ValueError:
                print("Invalid ticket ID.")
        elif choice == "6":
            stats = desk.statistics()
            print(f"Total tickets: {stats['total']}")
            for status, count in stats["by_status"].items():
                print(f"{status}: {count}")
        else:
            print("Invalid option.")


def main():
    parser = argparse.ArgumentParser(description="Manage IT support tickets.")
    parser.add_argument(
        "--database",
        default="~/.ticketdesk/tickets.db",
        help="database file (default: ~/.ticketdesk/tickets.db)",
    )
    args = parser.parse_args()
    desk = TicketDesk(args.database)
    try:
        run_desk(desk)
    finally:
        desk.close()


if __name__ == "__main__":
    main()
