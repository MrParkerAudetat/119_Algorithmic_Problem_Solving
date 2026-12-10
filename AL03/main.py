"""Match ticket representations to lookup, update, and membership tasks."""
from ticket_data import TICKETS, SUPPORTED_CATEGORIES
from collections import deque
from ticket_display import display_state, display_tickets

def build_registry(records):
    """Build an ID-keyed registry of independent ticket copies."""
    registry = {}

    for ticket in records:
        ticket_id = ticket["id"]

        if ticket_id in registry:
            raise ValueError(f"Duplicate ticket ID: {ticket_id}")

        registry[ticket_id] = ticket.copy()

    return registry
    
def scan_lookup(records, ticket_id):
    """Find one ticket record in a list"""
    for record in records:
        if record["id"] == ticket_id:
            return record
    return None

def indexed_lookup(registry, ticket_id):
    """Find one ticket record in the registry using an indexed approach."""
    return registry.get(ticket_id)

def update_priority(registry, ticket_id, new_priority):
    """Update the priority of a ticket in the registry."""
    if ticket_id not in registry:
        return False
    registry[ticket_id]["priority"] = new_priority;
    return True

def filter_by_category(registry, category):
    "Return a list of tickets in the registry that match the given category."
    if category not in SUPPORTED_CATEGORIES:
        return []
    matching_tickets = []
    for ticket in registry.values():
        if ticket.get("category") == category:
            matching_tickets.append(ticket.copy())
    return matching_tickets

def enqueue_ticket(state, ticket_id):
    """Add a ticket to the queue if it is open and not pending."""
    ticket = state["registry"].get(ticket_id)
    if ticket is None or ticket ["status"] != "open" or ticket_id in state["pending"]:
        return False

    state["pending"].append(ticket_id)
    return True


def process_next(state):
    """Complete oldest ticket and record how to undo it."""
    if not state["pending"]:
        return None

    ticket_id = state["pending"].popleft()
    ticket = state["registry"][ticket_id]
    state["undo"].append({
        "ticket_id": ticket_id,
        "previous_status": ticket["status"]
    })
    ticket["status"] = "completed"
    return ticket_id


def undo_process(state):
    """Revert most recent ticket change"""
    if not state["undo"]:
        return None


    action = state["undo"].pop()
    ticket_id = action["ticket_id"]
    state["registry"][ticket_id]["status"] = action["previous_status"]
    state["pending"].appendleft(ticket_id)
    return ticket_id


def repair_queue(registry, pending):
    """Return repaired queue and missing IDs that were removed."""
    repaired = deque()
    removed = []

    for ticket_id in pending:
        if ticket_id in registry:
            repaired.append(ticket_id)
        else:
            removed.append(ticket_id)
    return repaired, removed


def cancel_ticket(state, ticket_id):
    """Cancel ticket and remove it from pending queue if present."""
    ticket = state["registry"].get(ticket_id)
    if ticket is None or ticket["status"] != "open":
        return False

    del state["registry"][ticket_id]
    while ticket_id in state["pending"]:
        state["pending"].remove(ticket_id)
    return True


from console_style import print_color


# def build_index(records):
#     """Index independent flat record copies, rejecting duplicate ticket IDs."""
#     index = {}
#     for record in records:
#         ticket_id = record["id"]
#         if ticket_id in index:
#             raise ValueError(f"duplicate ID: {ticket_id}")
#         copied_record = record.copy()
#         index[ticket_id] = copied_record
#     return index


# def fixture():
#     """Provide a small ticket inventory with a repeated ticket type."""
#     return [
#         {"id": "E01", "type": "laptop", "available": True},
#         {"id": "E02", "type": "tablet", "available": True},
#         {"id": "E03", "type": "laptop", "available": False},
#     ]


# def available_ids(index):
#     """Collect the IDs of ticket currently available in the index."""
#     # Original compact selection, kept as an optional reading comparison:
#     # [key for key, row in index.items() if row["available"]]
#     # items() supplies an ID and its record together. The loop below retrieves
#     # that same record explicitly, checks availability, and collects the same ID.
#     available = []
#     for ticket_id in index:
#         record = index[ticket_id]
#         if record["available"]:
#             available.append(ticket_id)
#     return available


# def display_record(record):
#     """Present an ticket result without exposing dictionary notation."""
#     if record is None:
#         print_color("  No ticket found for that ID.", "caution")
#         return
#     if record["available"]:
#         status = "Ready to borrow"
#     el
#         status = "On loan"
#     print(f"  {record['id']} - {record['type'].title()} - {status}")


def main():
    """Compare finding ticket, tracking unique types, and filtering availability."""
    print("CAMPUS HELP DESK")

    registry = build_registry(TICKETS)
   
    print("\nTicket lookup")
    scanned = scan_lookup(TICKETS, "T301")
    display_tickets("List scan results", [scanned])
    indexed = indexed_lookup(registry, "T301")
    display_tickets("Registry lookup results", [indexed])
    update_priority(registry, "T301", "high")
    display_tickets("Updated T301", [registry["T301"]])
    display_tickets("Original T301", [TICKETS[0]])
    account_tickets = filter_by_category(registry, "account")
    display_tickets("Account tickets", account_tickets)
    classroom_tickets = filter_by_category(registry, "classroom")
    display_tickets("Classroom tickets", classroom_tickets)

    missing = indexed_lookup(registry, "T999")
    if missing is None:
        print("\nNo ticket found for T999.")

    category = "parking"
    if category not in SUPPORTED_CATEGORIES:
        print(f"\nUnsupported category: {category}")

    state = {
        "registry": registry,
        "pending": deque(),
        "undo": [],
    }

    enqueue_ticket(state, "T301")
    enqueue_ticket(state, "T302")
    pending_records = [state["registry"][ticket_id] for ticket_id in state["pending"]]
    display_tickets("Tickets waiting", pending_records)

    print("\nDuplicate T301 accepted:", enqueue_ticket(state, "T301"))
    print("Unknown T999 accepted:", enqueue_ticket(state, "T999"))
    print("Completed T306 accepted:", enqueue_ticket(state, "T306"))

    print("\nProcessed:", process_next(state))
    print("Processed:", process_next(state))
    display_state("After processing", state)

    print("\nUndid:", undo_process(state))
    display_state("After undo", state)

    repair_state = {
        "registry": build_registry(TICKETS),
        "pending": deque(["T301", "T999", "T302", "T998"]),
        "undo": [],
    }

    display_state("Before queue repair", repair_state)
    repaired, removed = repair_queue(
        repair_state["registry"], repair_state["pending"]
    )

    repair_state["pending"] = repaired
    print("Unavailable requests removed:", removed)
    display_state("After queue repair", repair_state)

    print("\nCancel pending T301:", cancel_ticket(repair_state, "T301"))
    print("Cancel non-pending T304:", cancel_ticket(repair_state, "T304"))
    print("Cancel completed T306:", cancel_ticket(repair_state, "T306"))
    display_state("Post-cancellation", repair_state)

    report_state = {
        "registry": build_registry(TICKETS),
        "pending": deque(),
        "undo": [],
    }

    saved_report = filter_by_category(report_state["registry"], "account")
    update_priority(report_state["registry"], "T301", "high")
    cancel_ticket(report_state, "T304")

    display_tickets("Saved account report", saved_report)
    display_tickets(
        "Current account tickets",
        filter_by_category(report_state["registry"], "account")
    )

if __name__ == "__main__":
    main()