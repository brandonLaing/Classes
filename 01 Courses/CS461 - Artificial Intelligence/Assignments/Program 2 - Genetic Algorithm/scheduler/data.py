"""All of the problem data from Appendix A, plus the lookup tables the fitness
function uses.

Everything is stored by *index* so a schedule can be three small integer arrays:
    rooms[a], times[a], facs[a]   for activity a = 0..10
That makes the whole population a set of NumPy arrays of shape (N, 11), which
lets the fitness function score every schedule at once (vectorized).
"""
from dataclasses import dataclass, field

import numpy as np

# ---------------------------------------------------------------- raw data --

FACILITATORS = ["Lock", "Glen", "Banks", "Richards", "Shaw",
                "Singer", "Uther", "Tyler", "Numen", "Zeldin"]

TIMES = ["10 AM", "11 AM", "12 PM", "1 PM", "2 PM", "3 PM"]
# Slot i is i hours after 10 AM, so |slot_a - slot_b| is the gap in hours.

# (name, capacity)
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
    preferred: tuple
    other: tuple


_P101 = ("Glen", "Lock", "Banks")
_O101 = ("Numen", "Richards", "Shaw", "Singer")
_P201 = ("Glen", "Banks", "Zeldin", "Lock", "Singer")
_O201 = ("Richards", "Uther", "Shaw")

ACTIVITIES = [
    Activity("SLA101A", 40, _P101, _O101),
    Activity("SLA101B", 35, _P101, _O101),
    Activity("SLA191A", 45, _P101, _O101),
    Activity("SLA191B", 40, _P101, _O101),
    Activity("SLA201", 60, _P201, _O201),
    Activity("SLA291", 50, _P201, _O201),
    Activity("SLA303", 25, ("Glen", "Zeldin"), ("Banks",)),
    Activity("SLA304", 20, ("Singer", "Uther"), ("Richards",)),
    Activity("SLA394", 15, ("Tyler", "Singer"), ("Richards", "Zeldin")),
    # The PDF lists Zeldin as both preferred and "other" for SLA449; preferred wins.
    Activity("SLA449", 30, ("Tyler", "Zeldin", "Uther"), ("Zeldin", "Shaw")),
    Activity("SLA451", 90, ("Lock", "Banks", "Zeldin"), ("Tyler", "Singer", "Shaw", "Glen")),
]

N_ACT, N_ROOM, N_TIME, N_FAC = len(ACTIVITIES), len(ROOMS), len(TIMES), len(FACILITATORS)

ACT_INDEX = {a.name: i for i, a in enumerate(ACTIVITIES)}
FAC_INDEX = {f: i for i, f in enumerate(FACILITATORS)}
TYLER = FAC_INDEX["Tyler"]

SLA101 = (ACT_INDEX["SLA101A"], ACT_INDEX["SLA101B"])
SLA191 = (ACT_INDEX["SLA191A"], ACT_INDEX["SLA191B"])


# True for rooms in Roman or Beach (used by the "consecutive slots" rules).
ROMAN_OR_BEACH = np.array([name.split()[0] in ("Roman", "Beach") for name, _ in ROOMS])


# ----------------------------------------------------------- lookup tables --

def room_size_score(enrollment: int, capacity: int) -> float:
    """Base rubric (Appendix A)."""
    if capacity < enrollment:
        return -0.5
    if capacity > 3 * enrollment:
        return -0.4
    if capacity > 1.5 * enrollment:
        return -0.2
    return 0.3


def facilitator_score(act: Activity, fac: str) -> float:
    if fac in act.preferred:
        return 0.5
    if fac in act.other:
        return 0.2
    return -0.1


@dataclass
class Rules:
    """Lookup tables built once from the rubric."""
    size_tbl: np.ndarray = field(init=False)
    pref_tbl: np.ndarray = field(init=False)

    def __post_init__(self):
        # size_tbl[a, r] = room-size score for activity a in room r
        self.size_tbl = np.array([[room_size_score(a.enrollment, cap) for (_, cap) in ROOMS]
                                  for a in ACTIVITIES])
        # pref_tbl[a, f] = +0.5 / +0.2 / -0.1
        self.pref_tbl = np.array([[facilitator_score(a, f) for f in FACILITATORS]
                                  for a in ACTIVITIES])
