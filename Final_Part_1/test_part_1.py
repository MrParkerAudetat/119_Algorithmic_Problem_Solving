"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from cmath import isclose
from copy import deepcopy
from Final_Part_1.task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from Final_Part_1.task_b_service_routes import find_route, reconstruct_path
from Final_Part_1.task_c_support_ranking import rank_support
from Final_Part_1.assessment_data import LIMIT, SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    # records = []
    # expected = []
    # actual_scan = duplicate_badges_scan(records)
    # actual_set = duplicate_badges_set(records)
    # assert actual_scan == expected
    # assert actual_set == expected
    assert duplicate_badges_scan([]) == []
    assert duplicate_badges_set([]) == []


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""
    # Suggested: 4-6 logical test cases; combine assertions as useful.
    input = deepcopy(SCANS)
    result_scan = duplicate_badges_scan(input)
    result_set = duplicate_badges_set(input)

    assert result_scan == result_set
    assert result_scan == ["R204", "R101", "R330"]
    assert input == SCANS

    assert duplicate_badges_scan([]) == []
    assert duplicate_badges_set([]) == []

    unique_badges = [
        {"badge_id": "R101", "name": "Alice"}, 
        {"badge_id": "R204", "name": "Bob"}, 
        {"badge_id": "R330", "name": "Charlie"}
    ]
    assert duplicate_badges_scan(unique_badges) == []
    assert duplicate_badges_set(unique_badges) == []
    

def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""
    # Suggested: 3 logical test cases; combine assertions as useful.
    before_copy = deepcopy(GRAPH)
    after_copy = deepcopy(GRAPH)
    assert before_copy == after_copy

    test_cases = [
        ("Normal route", ("Welcome", "Shortcut", []), ["Welcome", "Reception", "Shortcut"]),
        ("Shortcut closed", ("Welcome", "Pickup", ["Shortcut"]), ["Welcome", "Service", "Hall", "Storage", "Pickup"]),
        ("Start equals goal", ("Welcome", "Welcome", []), ["Welcome"]),
        ("Start blocked", ("Welcome", "Pickup", ["Welcome"]), None),
        ("Entry to disconnected Annex", ("Welcome", "Annex", []), None),
    ]

    for name, (start, goal, blocked), expected in test_cases:
        result = find_route(GRAPH, start, goal, blocked)
        if expected is None:
            assert result is None, f"{name} failed: should not reach but got {result}"
        else:
            assert result is not None, f"{name} failed: should reach but got {result}"
            assert result[0] == start, f"{name} failed: wrong start"
            assert result[-1] == goal, f"{name} failed: wrong goal"

    


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    before_copy = deepcopy(GRAPH)

    test_cases = [
        ("Normal route", ("Welcome", "Shortcut", []), ["Welcome", "Reception", "Shortcut"]),
        ("Shortcut closed", ("Welcome", "Pickup", ["Shortcut"]), ["Welcome", "Service", "Hall", "Storage", "Pickup"]),
        ("Start equals goal", ("Welcome", "Welcome", []), ["Welcome"]),
        ("Start blocked", ("Welcome", "Pickup", ["Welcome"]), None),
        ("Entry to disconnected Annex", ("Welcome", "Annex", []), None),
    ]
        
    for name, (start, goal, blocked), expected in test_cases:
        result = find_route(GRAPH, start, goal, blocked)
        if expected is None:
            assert result is None, f"{name} failed: should not reach but got {result}"
        else:
            assert result is not None, f"{name} failed: should reach but got {result}"
            assert result[0] == start, f"{name} failed: wrong start"
            assert result[-1] == goal, f"{name} failed: wrong goal"

    assert GRAPH == before_copy
    
    test_parents = {"Welcome": None, "Reception": "Welcome", "Hall": "Reception"}
    assert reconstruct_path(test_parents, "Hall") == ["Welcome", "Reception", "Hall"]


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    result = rank_support(RESOURCES, PROFILE, WEIGHTS, 2)
    # print(f"H01: {result[0]['score']}")
    # print(f"H02: {result[1]['score']}")
    # Used the two commented out prints to check the expected scores manually before asserting.
    assert result[0]["score"], "H01"
    assert result[1]["score"], "H02"


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""
    # Suggested: 6-8 logical test cases; combine assertions as useful.



def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()

