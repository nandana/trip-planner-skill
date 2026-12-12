# Snapshots and validation

Use the current agreed revision. Confirm the audience. Remove private references, home addresses, payment details, ticket URLs and sensitive pickup locations from shared copies. Review titles, aliases and free text manually. Each file is a snapshot. A repeat import can duplicate events. Never write to another service without authorization.

## Optional local utility

For a portable subset use [the JSON schema](../schemas/trip.schema.json) and [local tool](../scripts/trip.py) with Python 3.11+ and jsonschema 4.18 or newer. If unavailable, keep the human plan and check manually. Run from the folder containing SKILL.md.

- Validate and suggest settlements with `python3 scripts/trip.py path/to/trip.json`.
- Add `--out private/revision-3` to generate all five files in a new directory. For split activities use --traveler with an alias to filter exported events. The console settlement summary still covers the whole group. Only share requested, reviewed outputs.
- Use alias IDs, unique record IDs and an increasing revision. Include every attendee in people. Use full timestamps with seconds and explicit UTC offsets valid on that date. Use actual dates for overnight arrivals. Model occupied time blocks only. Represent a stay with separate check-in and checkout appointments if needed. Leave alternatives proposed. Verify travel buffers and local offset changes manually.
- Expenses and transfers are integer minor units. Use ISO currency codes. An empty array means no entries supplied. Never infer that the trip is free. The script checks structure, references, overlaps per participant, splits and balances. It does not verify prices, access, hours, local geography or transfer feasibility.
- HTML is self-contained. Print locally, or add `--pdf-font /path/to/font.ttf` with ReportLab 4 installed to create plan.pdf directly. Use a trusted TrueType font covering the itinerary language. Review rendering for complex scripts. The calendar uses UTC, stable IDs and tentative status for selected items. Review missing and canceled events separately. No invitations or cancellation messages are sent.
- Map output includes selected and booked events with coordinates. Verify locality, add addresses where available, and review skipped or repeated pins. Add category, priority and descriptions to a richer export when requested. To import the CSV into My Maps create a layer, choose Import, select latitude and longitude for location and name for the title. Inspect pins before sharing.

JSON covers timed activities and reconciled money only. Keep decisions, source records, reservations and preferences in the working plan. Compare exports to the working revision before delivery.
