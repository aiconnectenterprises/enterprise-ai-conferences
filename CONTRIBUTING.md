# Contributing

Thanks for helping keep this directory accurate. It is updated weekly.

## What gets listed

- Conferences, summits, executive events and free webinars for enterprise data, AI, AI security and AI governance leaders, taking place in 2027.
- Events from any organizer. Vendor, analyst, media, community and independent events are all welcome.
- Each event needs an official event page with published dates. Rumored or projected dates are not listed.

## Suggest an event or a correction

**Open an issue** with the title `Add: <event name>` or `Fix: <event name>` and include:

- Event name
- Start and end dates
- City and country, or "Online"
- Format: in-person, hybrid or virtual
- Organizer
- Primary audience (for example: CDOs/CAIOs, CISOs, data engineers)
- Official event URL (organizer's own site, not a ticket reseller or listing site)

**Or open a pull request** that:

1. Adds a row to `data/events-2027.csv` (keep rows sorted by `start_date`) with `last_verified` set to the date you checked the official page.
2. Adds the same entry to the matching month table in `README.md`, and to the city and audience sections where it fits.
3. Runs `python3 scripts/build_json.py` to regenerate `data/events-2027.json`.

## Style

- Neutral, factual descriptions. No superlatives and no comparisons between events.
- Dates in the README use the format `Mar 8–10`; dates in data files use ISO 8601 (`2027-03-08`).
- One link per event, to the official site.

Maintainers verify every submission against the official event site before merging.
