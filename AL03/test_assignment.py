"""Regression checks for the ticket application."""

from main import (
    build_registry,
    scan_lookup,
    indexed_lookup,
    update_priority,
    filter_by_category,
    repair_queue,
    cancel_ticket,
    enqueue_ticket,
    process_next,
    undo_process,
)
from ticket_data import TICKETS

from collections import deque

def self_check():
    registry = build_registry(TICKETS)

    # Lookup tests
    assert scan_lookup(TICKETS, "T301") == TICKETS[0]
    assert indexed_lookup(registry, "T301") == registry["T301"]

    assert scan_lookup(TICKETS, "T999") is None
    assert indexed_lookup(registry, "T999") is None

    # Empty registry
    assert build_registry([]) == {}

    # Independent copies
    registry["T301"]["priority"] = "high"
    assert TICKETS[0]["priority"] == "normal"

    # Priority update
    updated = update_priority(registry, "T304", "high")
    assert updated is True
    assert registry["T304"]["priority"] == "high"

    # Missing update
    assert update_priority(registry, "T999", "high") is False

    # Category filtering
    account = filter_by_category(registry, "account")
    assert len(account) == 2

    classroom = filter_by_category(registry, "classroom")
    assert classroom == []

    assert filter_by_category(registry, "parking") == []

    # Queue repair
    pending = deque(["T301", "T999", "T302", "T998"])
    original_registry = {key: ticket.copy() for key, ticket in registry.items()}

    repaired, removed = repair_queue(registry, pending)

    assert repaired == deque(["T301", "T302"])
    assert removed == ["T999", "T998"]
    assert pending == deque(["T301", "T999", "T302", "T998"])
    assert registry == original_registry
    assert repaired is not pending

    assert repair_queue(registry, deque()) == (deque(), [])
    assert repair_queue(registry, deque(["T301", "T302"])) == (
        deque(["T301", "T302"]), []
    )
    assert repair_queue(registry, deque(["T999", "T998"])) == (
        deque(), ["T999", "T998"]
    )

    # Cancel ticket
    pending = deque(["T301", "T302"])
    history = []

    assert cancel_ticket(
        {"registry": registry, "pending": pending, "undo": history},
        "T301"
    )

    assert pending == deque(["T302"])

    # Reject completed ticket
    assert not cancel_ticket(
        {"registry": registry, "pending": pending, "undo": history},
        "T306"
    )

    # Duplicate IDs rejected
    duplicate_tickets = TICKETS.copy()
    duplicate_tickets.append(TICKETS[0].copy())

    try:
        build_registry(duplicate_tickets)
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate IDs must be rejected")


def test_processing_and_undo():
    state = {
        "registry": build_registry(TICKETS),
        "pending": deque(),
        "undo": []
    }
    # Enqueue tickets
    assert enqueue_ticket(state, "T301") 
    assert enqueue_ticket(state, "T302") 
    assert not enqueue_ticket(state, "T301")
    assert not enqueue_ticket(state, "T999") 
    assert not enqueue_ticket(state, "T306")

    # Process next ticket
    assert process_next(state) == "T301"
    assert process_next(state) == "T302"
    assert state["registry"]["T301"]["status"] == "completed"
    assert state["registry"]["T302"]["status"] == "completed"

    # Undo processing
    update_priority(state["registry"], "T302", "low")
    assert undo_process(state) == "T302"
    assert state["registry"]["T302"]["status"] == "open"
    assert state["registry"]["T302"]["priority"] == "low"
    assert state["pending"] == deque(["T302"])
    assert state["registry"]["T301"]["status"] == "completed"

    # Undo earlier ticket, then check empty history.
    assert undo_process(state) == "T301"
    assert state["pending"] == deque(["T301", "T302"])
    assert undo_process(state) is None


    # Process restored tickets, then check the empty queue.
    assert process_next(state) == "T301"
    assert process_next(state) == "T302"
    assert process_next(state) is None

def test_saved_report():
        state = {
            "registry": build_registry(TICKETS),
            "pending": deque(),
            "undo": [],
        }

        report = filter_by_category(state["registry"], "account")
        assert [ticket["id"] for ticket in report] == ["T301", "T304"]

        update_priority(state["registry"], "T301", "high")
        assert cancel_ticket(state, "T304")

        assert report[0]["priority"] == "normal"
        assert report[1]["id"] == "T304"
        assert "T304" not in state["registry"]

        report[0]["priority"] = "low"
        assert state["registry"]["T301"]["priority"] == "high"
        assert TICKETS[0]["priority"] == "normal"

def test_rejected_actions():
    from copy import deepcopy

    state = {
        "registry": build_registry(TICKETS),
        "pending": deque(),
        "undo": [],
    }
    assert enqueue_ticket(state, "T302")
    assert process_next(state) == "T302"
    assert enqueue_ticket(state, "T301")

    for action, ticket_id in [
        (enqueue_ticket, "T301"),
        (enqueue_ticket, "T999"),
        (enqueue_ticket, "T302"),
        (cancel_ticket, "T999"),
        (cancel_ticket, "T302"),
    ]:
        before = deepcopy(state)
        assert action(state, ticket_id) is False
        assert state == before

if __name__ == "__main__":
    self_check()
    test_processing_and_undo()
    test_saved_report()
    test_rejected_actions()
    print("Checks passed.")
