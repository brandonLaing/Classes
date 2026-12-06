"""Fitness function (Appendix A), vectorized over a whole population.

A population is three int arrays of shape (N, A) with A = 11 activities:
    rooms[n, a]  index into data.ROOMS
    times[n, a]  index into data.TIMES   (0 = 10 AM ... 5 = 3 PM)
    facs[n, a]   index into data.FACILITATORS

The core trick: build (N, A, A) boolean "pair" matrices, e.g.
    same_time[n, i, j] = times[n, i] == times[n, j]
Every rule that compares two activities ("same room at the same time",
"facilitator has two things in this slot", ...) becomes an AND of these
matrices followed by a sum or any() over the last axis. No Python loops over
schedules, so 500 schedules are scored in well under a millisecond.
"""
import numpy as np

from . import data
from .data import Rules


def activity_scores(rooms, times, facs, rules: Rules):
    """Fitness of every activity in every schedule. Returns an (N, A) array."""
    N, A = rooms.shape
    act = np.arange(A)[None, :]
    eye = np.eye(A, dtype=bool)                                 # activity i vs itself
    same_time = times[:, :, None] == times[:, None, :]
    same_room = rooms[:, :, None] == rooms[:, None, :]
    same_fac = facs[:, :, None] == facs[:, None, :]
    gap = np.abs(times[:, :, None] - times[:, None, :])        # hours apart
    rb = data.ROMAN_OR_BEACH[rooms]                             # (N, A)
    rb_split = rb[:, :, None] != rb[:, None, :]                 # one in Roman/Beach, other not

    score = np.zeros((N, A))

    # Same room, same time as another activity: -0.5
    score += np.where((same_time & same_room & ~eye).any(axis=2), -0.5, 0.0)

    # Room size: -0.5 too small / -0.4 >3x / -0.2 >1.5x / +0.3 otherwise (table lookup)
    score += rules.size_tbl[act, rooms]

    # Facilitator: +0.5 preferred / +0.2 other listed / -0.1 anyone else
    score += rules.pref_tbl[act, facs]

    # Facilitator load in this time slot (count includes the activity itself)
    in_slot = (same_fac & same_time).sum(axis=2)
    score += np.where(in_slot == 1, 0.2, -0.2)

    # Facilitator total load: >4 -> -0.5, <3 -> -0.4 (Tyler: no penalty if <2)
    load = same_fac.sum(axis=2)
    is_tyler = facs == data.TYLER
    under = (load < 3) & ~(is_tyler & (load < 2))
    score += np.where(load > 4, -0.5, 0.0) + np.where(under, -0.4, 0.0)

    # Facilitator in consecutive slots, one in Roman/Beach and the other not: -0.4
    score += np.where((same_fac & (gap == 1) & rb_split).any(axis=2), -0.4, 0.0)
    return score


def special_scores(rooms, times):
    """Activity-specific adjustments for SLA 101 / SLA 191. Returns (N,) array.

    These rules are about *pairs* of activities, so each pair is counted once
    and added to the schedule total (not to either activity on its own).
    """
    total = np.zeros(rooms.shape[0])
    t = times
    rb = data.ROMAN_OR_BEACH[rooms]

    # Two sections of the same course: >4 hours apart +0.5, same slot -0.5
    for a, b in (data.SLA101, data.SLA191):
        gap = np.abs(t[:, a] - t[:, b])
        total += np.where(gap > 4, 0.5, 0.0) + np.where(gap == 0, -0.5, 0.0)

    # Every (SLA101 section, SLA191 section) pair
    for a in data.SLA101:
        for b in data.SLA191:
            gap = np.abs(t[:, a] - t[:, b])
            split = rb[:, a] != rb[:, b]
            total += np.where(gap == 1, 0.5, 0.0)                 # consecutive
            total += np.where((gap == 1) & split, -0.4, 0.0)      # ...but far apart
            total += np.where(gap == 2, 0.25, 0.0)                # 1 hour between
            total += np.where(gap == 0, -0.25, 0.0)               # same slot
    return total


def evaluate(rooms, times, facs, rules: Rules):
    """Fitness of every schedule: sum of activity fitness + SLA101/191 adjustments."""
    return activity_scores(rooms, times, facs, rules).sum(axis=1) + special_scores(rooms, times)
