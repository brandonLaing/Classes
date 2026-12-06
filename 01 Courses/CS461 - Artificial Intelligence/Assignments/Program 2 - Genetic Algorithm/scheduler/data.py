"""All of the problem data from Appendix A, plus the lookup tables the fitness
function uses.

Everything is stored by *index*, so a schedule is three small integer arrays:
    rooms[activity_index], times[activity_index], facilitators[activity_index]
for activity_index = 0..10. That makes the whole population a set of NumPy
arrays of shape (population_size, 11), which lets the fitness function score
every schedule at once (vectorized).
"""
from dataclasses import dataclass, field

import numpy as np

# ---------------------------------------------------------------- raw data --

FACILITATORS = ["Lock", "Glen", "Banks", "Richards", "Shaw",
                "Singer", "Uther", "Tyler", "Numen", "Zeldin"]

TIMES = ["10 AM", "11 AM", "12 PM", "1 PM", "2 PM", "3 PM"]
# Time slot i is i hours after 10 AM, so the difference between two slot
# numbers is the number of hours between them.

# (room name, capacity)
ROOMS = [
    ("Beach 201", 18),
    ("Beach 301", 25),
    ("Frank 119", 95),
    ("Loft 206", 55),
    ("Loft 310", 48),
    ("James 325", 110),
    ("Roman 201", 40),
    ("Roman 216", 80),
    ("Slater 003", 32),
]


@dataclass(frozen=True)
class Activity:
    name: str
    enrollment: int
    preferred_facilitators: tuple
    other_facilitators: tuple


SLA101_PREFERRED_FACILITATORS = ("Glen", "Lock", "Banks")
SLA101_OTHER_FACILITATORS = ("Numen", "Richards", "Shaw", "Singer")
SLA201_PREFERRED_FACILITATORS = ("Glen", "Banks", "Zeldin", "Lock", "Singer")
SLA201_OTHER_FACILITATORS = ("Richards", "Uther", "Shaw")

ACTIVITIES = [
    Activity("SLA101A", 40, SLA101_PREFERRED_FACILITATORS, SLA101_OTHER_FACILITATORS),
    Activity("SLA101B", 35, SLA101_PREFERRED_FACILITATORS, SLA101_OTHER_FACILITATORS),
    Activity("SLA191A", 45, SLA101_PREFERRED_FACILITATORS, SLA101_OTHER_FACILITATORS),
    Activity("SLA191B", 40, SLA101_PREFERRED_FACILITATORS, SLA101_OTHER_FACILITATORS),
    Activity("SLA201", 60, SLA201_PREFERRED_FACILITATORS, SLA201_OTHER_FACILITATORS),
    Activity("SLA291", 50, SLA201_PREFERRED_FACILITATORS, SLA201_OTHER_FACILITATORS),
    Activity("SLA303", 25, ("Glen", "Zeldin"), ("Banks",)),
    Activity("SLA304", 20, ("Singer", "Uther"), ("Richards",)),
    Activity("SLA394", 15, ("Tyler", "Singer"), ("Richards", "Zeldin")),
    # The PDF lists Zeldin as both preferred and "other" for SLA449; preferred wins.
    Activity("SLA449", 30, ("Tyler", "Zeldin", "Uther"), ("Zeldin", "Shaw")),
    Activity("SLA451", 90, ("Lock", "Banks", "Zeldin"), ("Tyler", "Singer", "Shaw", "Glen")),
]

NUMBER_OF_ACTIVITIES = len(ACTIVITIES)
NUMBER_OF_ROOMS = len(ROOMS)
NUMBER_OF_TIMES = len(TIMES)
NUMBER_OF_FACILITATORS = len(FACILITATORS)

ACTIVITY_INDEX_BY_NAME = {activity.name: index for index, activity in enumerate(ACTIVITIES)}
FACILITATOR_INDEX_BY_NAME = {name: index for index, name in enumerate(FACILITATORS)}
TYLER_INDEX = FACILITATOR_INDEX_BY_NAME["Tyler"]

SLA101_SECTIONS = (ACTIVITY_INDEX_BY_NAME["SLA101A"], ACTIVITY_INDEX_BY_NAME["SLA101B"])
SLA191_SECTIONS = (ACTIVITY_INDEX_BY_NAME["SLA191A"], ACTIVITY_INDEX_BY_NAME["SLA191B"])

# True for rooms in the Roman or Beach buildings (used by the "consecutive slots" rules).
ROOM_IS_IN_ROMAN_OR_BEACH = np.array([room_name.split()[0] in ("Roman", "Beach")
                                      for room_name, _ in ROOMS])


# ----------------------------------------------------------- lookup tables --

def room_size_score(enrollment: int, capacity: int) -> float:
    """Room-size part of the rubric (Appendix A)."""
    if capacity < enrollment:
        return -0.5
    if capacity > 3 * enrollment:
        return -0.4
    if capacity > 1.5 * enrollment:
        return -0.2
    return 0.3


def facilitator_score(activity: Activity, facilitator: str) -> float:
    """Facilitator part of the rubric: preferred / other listed / anyone else."""
    if facilitator in activity.preferred_facilitators:
        return 0.5
    if facilitator in activity.other_facilitators:
        return 0.2
    return -0.1


@dataclass
class ScoringTables:
    """Lookup tables built once from the rubric, so scoring is just indexing."""
    room_size_score_table: np.ndarray = field(init=False)
    facilitator_score_table: np.ndarray = field(init=False)

    def __post_init__(self):
        # room_size_score_table[activity_index, room_index]
        self.room_size_score_table = np.array(
            [[room_size_score(activity.enrollment, capacity) for (_, capacity) in ROOMS]
             for activity in ACTIVITIES])
        # facilitator_score_table[activity_index, facilitator_index] = +0.5 / +0.2 / -0.1
        self.facilitator_score_table = np.array(
            [[facilitator_score(activity, facilitator) for facilitator in FACILITATORS]
             for activity in ACTIVITIES])
