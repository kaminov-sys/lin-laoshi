# -*- coding: utf-8 -*-
"""FSRS-4.5 spaced repetition scheduler (default published parameters).

Grades: 1 = Again (forgot), 2 = Hard, 3 = Good, 4 = Easy.
"""
import math

W = [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474,
     0.1367, 1.0461, 2.1072, 0.0793, 0.3246, 1.587, 0.2272, 2.8755]
DECAY = -0.5
FACTOR = 19.0 / 81.0
RETENTION = 0.90
MAX_INTERVAL = 365


def retrievability(elapsed_days, stability):
    if not stability or stability <= 0:
        return 0.0
    return (1 + FACTOR * max(0.0, elapsed_days) / stability) ** DECAY


def interval_for(stability, retention=RETENTION):
    days = stability / FACTOR * (retention ** (1 / DECAY) - 1)
    return int(min(MAX_INTERVAL, max(1, round(days))))


def _clamp_d(d):
    return min(10.0, max(1.0, d))


def init_state(grade):
    s = W[grade - 1]
    d = _clamp_d(W[4] - (grade - 3) * W[5])
    return s, d


def next_state(stability, difficulty, elapsed_days, grade):
    """Return (stability, difficulty) after a review."""
    if stability is None or difficulty is None:
        return init_state(grade)
    r = retrievability(elapsed_days, stability)
    d0_good = W[4]
    d = _clamp_d(W[7] * d0_good + (1 - W[7]) * (difficulty - W[6] * (grade - 3)))
    if grade == 1:
        s = W[11] * (difficulty ** -W[12]) * ((stability + 1) ** W[13] - 1) * math.exp(W[14] * (1 - r))
        s = min(s, stability)
    else:
        hard = W[15] if grade == 2 else 1.0
        easy = W[16] if grade == 4 else 1.0
        s = stability * (1 + math.exp(W[8]) * (11 - difficulty) * (stability ** -W[9]) *
                         (math.exp(W[10] * (1 - r)) - 1) * hard * easy)
    return max(0.1, s), d


def schedule(stability, difficulty, elapsed_days, grade):
    """Return (stability, difficulty, interval_days)."""
    s, d = next_state(stability, difficulty, elapsed_days, grade)
    if grade == 1:
        return s, d, 1          # forgotten words always come back tomorrow
    return s, d, interval_for(s)
