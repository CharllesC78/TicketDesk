
"""TicketDesk - a small text-based IT helpdesk ticket manager.

The program lets the user create, list, search, update and delete support
tickets from a menu. Tickets are stored in a JSON file so they are kept
between runs.
"""

import json
import os
from datetime import datetime

# File where all tickets are saved
DATA_FILE = "tickets.json"

# Allowed values (kept in lists so they are easy to extend)
PRIORITIES = ["low", "medium", "high"]
STATUSES = ["open", "in progress", "closed"]


def load_tickets():
    """Load tickets from the JSON file.

    Returns:
        list: A list of ticket dictionaries (empty if no file exists yet).
    """
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read the data file, starting empty.")
        return []


def save_tickets(tickets):
    """Save the ticket list to the JSON file.

    Args:
        tickets (list): List of ticket dictionaries.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tickets, f, indent=2, ensure_ascii=False)


def next_id(tickets):
    """Return the next free ticket ID (highest existing ID + 1)."""
    if not tickets:
        return 1
    return max(t["id"] for t in tickets) + 1


def ask_choice(prompt, options):
    """Ask the user to pick one value from a list, repeating until valid.

    Args:
        prompt (str): Text shown to the user.
        options (list): Allowed values.

    Returns:
        str: The chosen value.
    """
    while True:
        answer = input(f"{prompt} ({'/'.join(options)}): ").strip().lower()
        if answer in options:
            return answer
        print("Invalid choice, try again.")


def ask_id(tickets):
    """Ask for a ticket ID and return the matching ticket (or None)."""
    raw = input("Ticket ID: ").strip()
    if not raw.isdigit():
        print("ID must be a number.")
        return None
    for ticket in tickets:
        if ticket["id"] == int(raw):
            return ticket
    print("No ticket with that ID.")
    return None


def print_ticket(ticket):
    """Print a single ticket on one line."""
    print(f"#{ticket['id']:<3} [{ticket['priority']:<6}] "
          f"{ticket['status']:<11} {ticket['title']} "
          f"(by {ticket['customer']}, {ticket['created']})")


def add_ticket(tickets):
    """Create a new ticket from user input and save it."""
    title = input("Problem title: ").strip()
    customer = input("Customer name: ").strip()
    if not title or not customer:
        print("Title and customer cannot be empty.")
        return
    ticket = {
        "id": next_id(tickets),
        "title": title,
        "customer": customer,
        "priority": ask_choice("Priority", PRIORITIES),
        "status": "open",
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tickets.append(ticket)
    save_tickets(tickets)
    print(f"Ticket #{ticket['id']} created.")


def list_tickets(tickets):
    """List all tickets, with high priority first."""
    if not tickets:
        print("No tickets yet.")
        return
    # Sort so that "high" comes first (higher index in PRIORITIES = more urgent)
    ordered = sorted(tickets, key=lambda t: PRIORITIES.index(t["priority"]),
                     reverse=True)
    for ticket in ordered:
        print_ticket(ticket)


def update_status(tickets):
    """Change the status of an existing ticket."""
    ticket = ask_id(tickets)
    if ticket is None:
        return
    ticket["status"] = ask_choice("New status", STATUSES)
    save_tickets(tickets)
    print("Status updated.")


def search_tickets(tickets):
    """Search tickets by a keyword in the title or customer name."""
    keyword = input("Search keyword: ").strip().lower()
    found = [t for t in tickets
             if keyword in t["title"].lower() or keyword in t["customer"].lower()]
    if not found:
        print("No matches.")
    for ticket in found:
        print_ticket(ticket)


def delete_ticket(tickets):
    """Delete a ticket after confirmation."""
    ticket = ask_id(tickets)
    if ticket is None:
        return
    if input("Really delete? (y/n): ").strip().lower() == "y":
        tickets.remove(ticket)
        save_tickets(tickets)
        print("Ticket deleted.")


def show_stats(tickets):
    """Show how many tickets there are per status and per priority."""
    print(f"Total tickets: {len(tickets)}")
    for status in STATUSES:
        count = sum(1 for t in tickets if t["status"] == status)
        print(f"  {status}: {count}")
    for priority in PRIORITIES:
        count = sum(1 for t in tickets if t["priority"] == priority)
        print(f"  priority {priority}: {count}")


def print_menu():
    """Print the main menu."""
    print("\n=== TicketDesk ===")
    print("1. Add ticket")
    print("2. List tickets")
    print("3. Update ticket status")
    print("4. Search tickets")
    print("5. Delete ticket")
    print("6. Statistics")
    print("0. Exit")


def main():
    """Run the main menu loop until the user chooses to exit."""
    tickets = load_tickets()
    # Map menu choices to functions so the loop stays short
    actions = {
        "1": add_ticket,
        "2": list_tickets,
        "3": update_status,
        "4": search_tickets,
        "5": delete_ticket,
        "6": show_stats,
    }
    while True:
        print_menu()
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](tickets)
        else:
            print("Unknown option.")


if __name__ == "__main__":
    main()
