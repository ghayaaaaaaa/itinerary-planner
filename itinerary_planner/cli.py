"""Rank fictional activities by budget and requested interests."""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Activity:
    title: str
    category: str
    budget_units: int
    duration_hours: float


CATALOG = (
    Activity("Old Town Walk", "culture", 2, 1.5),
    Activity("Community Food Market", "food", 4, 2.0),
    Activity("Botanical Garden Visit", "outdoors", 3, 2.0),
    Activity("Local History Gallery", "culture", 5, 2.5),
    Activity("Beginner Pottery Session", "creative", 8, 3.0),
    Activity("Waterfront Cycle", "outdoors", 6, 2.0),
)


def recommend(budget_units: int, interests: set[str]) -> list[tuple[Activity, bool]]:
    """Return options within budget, preferring matching categories."""
    if budget_units < 0:
        raise ValueError("Budget units must be zero or greater.")
    normalized = {interest.strip().casefold() for interest in interests if interest.strip()}
    options = [item for item in CATALOG if item.budget_units <= budget_units]
    ranked = sorted(
        options,
        key=lambda item: (
            0 if item.category.casefold() in normalized else 1,
            item.budget_units,
            item.title.casefold(),
        ),
    )
    return [(item, item.category.casefold() in normalized) for item in ranked]


def main() -> None:
    parser = argparse.ArgumentParser(description="Rank fictional activities locally.")
    parser.add_argument("--budget-units", type=int, required=True)
    parser.add_argument("--interest", action="append", default=[], help="Repeat for multiple categories")
    args = parser.parse_args()
    try:
        results = recommend(args.budget_units, set(args.interest))
    except ValueError as exc:
        parser.error(str(exc))
    if not results:
        print("No catalog options fit this budget.")
        return
    for item, matched in results:
        match_note = "matches an interest" if matched else "other option"
        print(
            f"{item.title} | {item.category} | {item.budget_units} budget units | "
            f"{item.duration_hours:g} hours | {match_note}"
        )


if __name__ == "__main__":
    main()
