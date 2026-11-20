from copy import deepcopy

from main import CHOICE, recursive_total, iterative_total
from scenario_data import SCENARIOS, make_entry, make_group


EXPECTED_TOTALS = {
    "fundraiser": 80,
    "project": 13,
    "inventory": 25,
}

EXCLUDED_STATUSES = {
    "fundraiser": "pledged",
    "project": "finished",
    "inventory": "damaged",
}


def assert_value_error(total_function, node, included_status):
    """Require a malformed record to raise ValueError."""
    try:
        total_function(node, included_status)
    except ValueError:
        return

    raise AssertionError("Expected ValueError for malformed input")


def assignment_checks():
    """Check totals, selection, edge cases, errors, and data preservation."""
    scenario = SCENARIOS[CHOICE]
    included_status = scenario["included_status"]
    excluded_status = EXCLUDED_STATUSES[CHOICE]
    functions = (recursive_total, iterative_total)

    original_data = deepcopy(scenario["data"])
    for total_function in functions:
        assert (
            total_function(scenario["data"], included_status)
            == EXPECTED_TOTALS[CHOICE]
        )
        assert scenario["data"] == original_data

    cases = (
        (make_group("empty", []), 0),
        (make_entry("included", 5, included_status), 5),
        (make_entry("excluded", 5, excluded_status), 0),
        (make_entry("different capitalization", 5, included_status.upper()), 0),
        (
            make_group(
                "flat",
                [
                    make_entry("included", 3, included_status),
                    make_entry("same amount excluded", 3, excluded_status),
                    make_entry("zero included", 0, included_status),
                ],
            ),
            3,
        ),
        (
            make_group(
                "mixed nesting",
                [
                    make_entry("top-level included", 6, included_status),
                    make_group(
                        "team",
                        [
                            make_entry("nested included", 3, included_status),
                            make_group(
                                "subteam",
                                [
                                    make_entry(
                                        "nested excluded", 12, excluded_status
                                    )
                                ],
                            ),
                        ],
                    ),
                    make_entry("top-level excluded", 6, excluded_status),
                ],
            ),
            9,
        ),
        (
            make_group(
                "all excluded",
                [make_entry("excluded", 10, excluded_status)],
            ),
            0,
        ),
    )

    for total_function in functions:
        for node, expected in cases:
            original_node = deepcopy(node)
            assert total_function(node, included_status) == expected
            assert node == original_node

    invalid_records = (
        make_entry("negative excluded", -1, excluded_status),
        make_entry("boolean amount", True, included_status),
        make_entry("fractional amount", 1.5, excluded_status),
        {"type": "entry", "name": "missing amount", "status": included_status},
        {"type": "entry", "name": "missing status", "amount": 2},
        {"type": "group", "name": "invalid items", "items": "not a list"},
    )

    for total_function in functions:
        for node in invalid_records:
            assert_value_error(total_function, node, included_status)


if __name__ == "__main__":
    assignment_checks()
    print("AL06 checks passed.")
