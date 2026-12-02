from collections import Counter

WAYPOINTS = "roygbv"

def get_step_size(current_index: int, last_index: int):
    step = current_index - last_index
    if step <= 0:
        step = 6 + step
    return step


def puzzle1(program: str) -> int:
    distance = 0
    last_index = 0
    for waypoint in program.strip():
        current_index = WAYPOINTS.index(waypoint)
        distance += get_step_size(current_index, last_index)
        last_index = current_index
    return distance


def puzzle2(program: str) -> int:
    counts = Counter(program.strip())

    # account for all the r hops up front
    current_waypoint = "r"
    distance = counts.pop(current_waypoint) * 6
    while counts:
        # figure out what the biggest step we could take to a new waypoint is
        current_index = WAYPOINTS.index(current_waypoint)
        step_sizes = {i: get_step_size(WAYPOINTS.index(i), current_index) for i in counts}
        current_waypoint = max(step_sizes, key=lambda x: step_sizes[x])

        # take the step to the first instance of the new waypoint
        distance += step_sizes[current_waypoint]
        # take six steps for all the remaining instances of the waypoint
        distance += (counts.pop(current_waypoint) - 1) * 6
    return distance
