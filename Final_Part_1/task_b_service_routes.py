"""Part 1 Task B: complete route logic; data and presentation are supplied; complete the validation helper."""

from collections import deque
from Final_Part_1.assessment_data import GRAPH, START, GOAL
from Final_Part_1.assessment_support import validate_route_request
from Final_Part_1.show_results import show_route


def reconstruct_path(parents, goal):
    """Return the forward route described by a valid first-parent chain."""
    # TODO: Implement reconstruction without changing parents.
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parents[current]
    path.reverse()
    return path


def find_route(graph, start, goal, blocked=()):
    """Return a permitted fewest-hop path, or None when none is available."""
    blocked_nodes = set(blocked)
    validate_route_request(graph, start, goal, blocked_nodes)
    # TODO: Implement the permitted fewest-hop route contract.
    queue = deque([start])
    parents = {start: None}

    while queue:
        if start in blocked_nodes or goal in blocked_nodes:
            return None
        current = queue.popleft()
        if current == goal:
            return reconstruct_path(parents, goal)
        for neighbor in graph.get(current, []):
            if neighbor not in blocked_nodes and neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)
    return None


def main():
    """Show a baseline route, a changed route, and a meaningful no-route case."""
    show_route("SERVICE DESK ROUTE - ALL AREAS OPEN", find_route(GRAPH, START, GOAL))
    show_route("Shortcut closed", find_route(GRAPH, START, GOAL, ["Shortcut"]))
    show_route("Both pickup access areas closed", find_route(GRAPH, START, GOAL, ["Shortcut", "Storage"]))
    print("Fewest connections under this model; travel time is not represented.")


if __name__ == "__main__":
    main()
