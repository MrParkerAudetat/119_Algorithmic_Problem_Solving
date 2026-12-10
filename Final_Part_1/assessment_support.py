"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    # TODO: Complete or adapt the corresponding practice helper.
    tags = resource.get("tags")
    if tags is None:
        return set()
    return set(tags)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    for value in weights.values():
        if type (value) not in (int, float):
            raise ValueError(f"Invalid weight type: {value}")
        if not isfinite(value) or value < 0:
            raise ValueError(f"Invalid weight value: {value}")


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    if type(k) is not int or k < 0:
        raise ValueError(f"Invalid limit: {k}")


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    if start not in graph or goal not in graph:
        raise ValueError(f"Unknown start or goal: start={start}, goal={goal}")
    for node in blocked:
        if node not in graph:
            raise ValueError(f"Unknown blocked node: {node}")
    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(f"Unknown adjacency reference: {neighbor}")
