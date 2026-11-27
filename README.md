# Itinerary Planner

A deterministic Python CLI that ranks a small fictional activity catalog against a budget and interest list. It uses explicit local rules and does not book anything or call an external service.

## Run

Use Python 3.11 or newer from this directory:

```bash
python -m itinerary_planner --budget-units 8 --interest culture --interest outdoors
```

Budget values are illustrative units, not real currency or quoted prices. The catalog is embedded in the source and contains fictional examples.

## Design notes

- Uses a small immutable catalog and transparent interest-overlap scoring.
- Filters options that exceed the requested budget.
- Breaks ties deterministically by cost and title.
- Uses only Python's standard library.

## Provenance and limits

This AI-assisted portfolio demo is inspired by the travel and activity-planning theme in a folder supplied by Ghaya. It is a clean-room demonstration, not a release of the original notebook or datasets. It uses no real location, customer, or booking data and makes no claim about a deployed recommendation service. No open-source license is included.
