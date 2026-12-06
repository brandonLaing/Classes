"""Fitness function (Appendix A), vectorized over a whole population.

A population is three integer arrays of shape (population_size, 11):
    rooms[schedule, activity]          index into data.ROOMS
    times[schedule, activity]          index into data.TIMES  (0 = 10 AM ... 5 = 3 PM)
    facilitators[schedule, activity]   index into data.FACILITATORS

The core trick: build (population_size, 11, 11) true/false "pair" matrices, e.g.
    same_time_slot[schedule, i, j] = times[schedule, i] == times[schedule, j]
Every rule that compares two activities ("same room at the same time",
"facilitator has two things in this slot", ...) becomes an AND of these
matrices followed by a sum or any() over the last axis. No Python loops over
schedules, so 500 schedules are scored in well under a millisecond.
"""
import numpy as np

from . import data
from .data import ScoringTables


def activity_scores(rooms, times, facilitators, scoring_tables: ScoringTables):
    """Fitness of every activity in every schedule. Returns a (population_size, 11) array."""
    population_size, activity_count = rooms.shape
    activity_indices = np.arange(activity_count)[None, :]
    same_activity = np.eye(activity_count, dtype=bool)          # activity i compared with itself
    same_time_slot = times[:, :, None] == times[:, None, :]
    same_room = rooms[:, :, None] == rooms[:, None, :]
    same_facilitator = facilitators[:, :, None] == facilitators[:, None, :]
    hours_apart = np.abs(times[:, :, None] - times[:, None, :])
    in_roman_or_beach = data.ROOM_IS_IN_ROMAN_OR_BEACH[rooms]
    only_one_in_roman_or_beach = in_roman_or_beach[:, :, None] != in_roman_or_beach[:, None, :]

    score = np.zeros((population_size, activity_count))

    # Same room, same time as another activity: -0.5
    room_conflict = (same_time_slot & same_room & ~same_activity).any(axis=2)
    score += np.where(room_conflict, -0.5, 0.0)

    # Room size: -0.5 too small / -0.4 over 3x / -0.2 over 1.5x / +0.3 otherwise (table lookup)
    score += scoring_tables.room_size_score_table[activity_indices, rooms]

    # Facilitator: +0.5 preferred / +0.2 other listed / -0.1 anyone else
    score += scoring_tables.facilitator_score_table[activity_indices, facilitators]

    # Facilitator load in this time slot (the count includes the activity itself)
    activities_for_facilitator_in_slot = (same_facilitator & same_time_slot).sum(axis=2)
    score += np.where(activities_for_facilitator_in_slot == 1, 0.2, -0.2)

    # Facilitator total load: more than 4 -> -0.5, fewer than 3 -> -0.4 (Tyler: no penalty if fewer than 2)
    total_activities_for_facilitator = same_facilitator.sum(axis=2)
    facilitator_is_tyler = facilitators == data.TYLER_INDEX
    too_few_activities = (total_activities_for_facilitator < 3) & ~(
        facilitator_is_tyler & (total_activities_for_facilitator < 2))
    score += np.where(total_activities_for_facilitator > 4, -0.5, 0.0)
    score += np.where(too_few_activities, -0.4, 0.0)

    # Facilitator in consecutive slots, one room in Roman/Beach and the other not: -0.4
    consecutive_and_far_apart = same_facilitator & (hours_apart == 1) & only_one_in_roman_or_beach
    score += np.where(consecutive_and_far_apart.any(axis=2), -0.4, 0.0)
    return score


def section_adjustments(rooms, times):
    """Activity-specific adjustments for SLA 101 / SLA 191. Returns a (population_size,) array.

    These rules are about *pairs* of activities, so each pair is counted once
    and added to the schedule total (not to either activity on its own).
    """
    total = np.zeros(rooms.shape[0])
    in_roman_or_beach = data.ROOM_IS_IN_ROMAN_OR_BEACH[rooms]

    # Two sections of the same course: more than 4 hours apart +0.5, same slot -0.5
    for first_section, second_section in (data.SLA101_SECTIONS, data.SLA191_SECTIONS):
        hours_apart = np.abs(times[:, first_section] - times[:, second_section])
        total += np.where(hours_apart > 4, 0.5, 0.0)
        total += np.where(hours_apart == 0, -0.5, 0.0)

    # Every (SLA101 section, SLA191 section) pair
    for sla101_section in data.SLA101_SECTIONS:
        for sla191_section in data.SLA191_SECTIONS:
            hours_apart = np.abs(times[:, sla101_section] - times[:, sla191_section])
            only_one_in_roman_or_beach = (in_roman_or_beach[:, sla101_section]
                                          != in_roman_or_beach[:, sla191_section])
            total += np.where(hours_apart == 1, 0.5, 0.0)                                 # consecutive
            total += np.where((hours_apart == 1) & only_one_in_roman_or_beach, -0.4, 0.0)  # ...but far apart
            total += np.where(hours_apart == 2, 0.25, 0.0)                                # 1 hour between
            total += np.where(hours_apart == 0, -0.25, 0.0)                               # same slot
    return total


def evaluate_fitness(rooms, times, facilitators, scoring_tables: ScoringTables):
    """Fitness of every schedule: sum of activity scores + SLA101/191 adjustments."""
    return (activity_scores(rooms, times, facilitators, scoring_tables).sum(axis=1)
            + section_adjustments(rooms, times))
