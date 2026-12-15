# TicketDesk

TicketDesk is an interactive, text-based IT support ticket manager that runs in
the terminal. It lets you create tickets, list them by urgency, update their
status, search by keyword, delete tickets, and view summary statistics. Tickets
are stored in a local SQLite database.

Run it with Python 3:

```sh
python ticketdesk.py
```

By default, the database is stored at `~/.ticketdesk/tickets.db`. Choose a
different database file with `--database`:

```sh
python ticketdesk.py --database ./tickets.db
```

Priorities are `urgent`, `high`, `normal`, and `low`. Ticket statuses are
`open`, `in_progress`, and `resolved`. Run the tests with:

```sh
python -m unittest
```
