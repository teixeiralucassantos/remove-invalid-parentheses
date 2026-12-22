"""Removing the minimum number of parentheses from a string to
make it valid, built from scratch via breadth-first search over
the space of strings reachable by deleting one character at a
time: BFS explores shortest edits first, so the first level at
which any valid string is found is guaranteed to use the minimum
number of removals, and every valid string found at that same
level is a distinct minimal-removal answer."""

from __future__ import annotations

__all__ = ["is_valid", "remove_invalid_parentheses"]


def is_valid(s: str) -> bool:
    """Returns whether the parentheses in `s` are balanced,
    ignoring every non-parenthesis character entirely. A running
    balance counter goes up for `(`, down for `)`, and must never
    go negative (a `)` with no matching `(` before it) and must
    end at exactly zero (every `(` matched by a later `)`).
    """
    balance = 0
    for ch in s:
        if ch == "(":
            balance += 1
        elif ch == ")":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0


def remove_invalid_parentheses(s: str) -> list[str]:
    """Returns every distinct string obtainable from `s` by
    removing the minimum possible number of parentheses to make
    the result valid (non-parenthesis characters are never
    removed).

    BFS over "one character removed at a time" explores every
    string reachable with exactly `k` removals before any string
    reachable with `k + 1` - so the moment any valid string
    appears at the current BFS level, that level's removal count
    is guaranteed minimal, and the search can stop expanding
    further (checking every other string still at that same level
    first, since there may be several equally-minimal answers, but
    never descending to one more removal than necessary).
    """
    if is_valid(s):
        return [s]

    visited = {s}
    current_level = [s]

    while current_level:
        next_level = []
        found_valid = []

        for candidate in current_level:
            for i in range(len(candidate)):
                if candidate[i] not in "()":
                    continue
                trimmed = candidate[:i] + candidate[i + 1 :]
                if trimmed in visited:
                    continue
                visited.add(trimmed)
                if is_valid(trimmed):
                    found_valid.append(trimmed)
                else:
                    next_level.append(trimmed)

        if found_valid:
            return found_valid

        current_level = next_level

    return [""]
