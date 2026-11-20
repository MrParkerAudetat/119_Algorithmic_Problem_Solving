"""Optional generic English-first scaffold for any one AL06 application."""

from scenario_data import SCENARIOS
from record_support import validate_node
from record_display import show_records, show_results

CHOICE = "fundraiser"


def recursive_total(node, included_status):
    """Return the selected amount or recursively combine a group's totals."""
    validate_node(node)
    
    if node["type"] == "entry":
        return node["amount"] if node["status"] == included_status else 0
    ### AI suggested a much longer if statement, but I decided to keep it simple and compact with a single line.
    
    subtotal = 0
    for child in node["items"]:
        subtotal += recursive_total(child, included_status)
        

    return subtotal


def iterative_total(node, included_status):
    """Total matching entries by visiting records with an explicit stack."""
    pending = [node]
    total = 0

    while pending:
        current = pending.pop()
        validate_node(current)

        if current["type"] == "entry" and current["status"] == included_status:
            total += current["amount"]
        elif current["type"] == "group":
            pending.extend(current["items"])
            
    return total

def main():
    """Display the chosen nested records and both selected totals."""
    scenario = SCENARIOS[CHOICE]

    show_records(scenario["data"], scenario["unit"])

    recursive_result = recursive_total(
        scenario["data"], scenario["included_status"]
    )
    iterative_result = iterative_total(
        scenario["data"], scenario["included_status"]
    )

    show_results(scenario, recursive_result, iterative_result)


if __name__ == "__main__":
    main()