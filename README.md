# Trip Planner

Turn travel dates, preferences, and reservations into a day-by-day plan in a shared document, spreadsheet, standalone file, or directly in chat. The planner compares up to three choices for each open slot, checks travel time in both directions, and keeps confirmed bookings fixed as plans change.

[Read the full instructions](SKILL.md) · [Try an example prompt](examples/example-prompts.md) · [See a shared plan](examples/shared-plan.md) · [Download the sample workbook](examples/sample-itinerary.xlsx)

![Three days in fictional Port Lumen with hotel nights, a booked class, tram rides, rainy-day alternatives and daily costs](screenshots/itinerary-preview.png)

## Choose where to plan

| Where | Best for | How updates work |
| --- | --- | --- |
| Shared document, page, or spreadsheet | Travelers and agents working together | Everyone uses the same editable plan. Each agent checks for changes before editing and verifies the result afterward. |
| Standalone file | A portable itinerary | Pass the latest copy along with each request. |
| Chat | Starting immediately without a file | Keep a numbered plan in the conversation. Request a complete snapshot to take into a new chat or shared document. |

A shared plan lets one traveler research meals while another agent works on transport. Give each participant access through the host app. Concurrent editing depends on the app and each agent’s tools. Agents check for other edits when asked to update the plan. They do not watch it continuously. If choices conflict, the group decides.

## Get started

1. Open [SKILL.md](SKILL.md). Copy the instructions from **Trip Planner** through **Verify and report** into your chat, or attach the file and ask the assistant to follow it.
2. Add your trip details using the starter below. Provide a writable destination if you have one, or simply start in chat.
3. Review the proposed route, select your favorites, and ask for revisions in the same conversation.

> Follow the Trip Planner instructions. We are [number of travelers] visiting [destination]. We arrive at [place, local date and time] and depart from [place, local date and time]. Our budget is [amount and currency] including [expenses]. Our main interests are [interests]. We prefer [pace], can travel by [modes], and can walk [limit]. Rank hotels by [priorities]. Keep [bookings] fixed. Ask about essential gaps together, then maintain our plan in [shared document, file, or this chat]. Include sources and flag anything you cannot verify.

For an assistant that supports local skills, download the repository using **Code → Download ZIP**. Extract it and name the folder containing `SKILL.md` **trip-planner**. Follow your assistant’s instructions for adding a local skill. The [optional interface metadata](agents/openai.yaml) is provided for compatible clients.

Opening the repository does not install anything or grant access to any document. Live research requires web access. Direct editing requires a supported connection and permission to edit that file. If a shared plan cannot be edited, the assistant can prepare a pending update in chat for you to review and paste.

## Explore the spreadsheet example

The [sample](examples/sample-itinerary.xlsx) uses a fictional town, businesses, timetables, bookings, and prices. It illustrates the layout and calculations. For real trips, ask the assistant to verify current details.

| Worksheet | What to look for |
| --- | --- |
| Daily Itinerary | Each date has its own column. Check booked times, transfers, free time, and rain backups. |
| Accommodation Comparison | Compare two-night totals, locations, and room trade-offs. |
| Attractions and Experiences | See which afternoon options fit around a booked class. |
| Restaurants and Cafés | Match meal costs and local dishes to nearby stops. |
| Transportation | Compare round-trip costs for two travelers. |
| Budget and Reservations | Separate planned spending, commitments, payments, and the balance due. |

**Try a change.** In a copy, open **Budget and Reservations** and switch Quay Gallery in C13 from **Alternative** to **Selected**. Projected spending in B17 rises from $416 to $436, and Saturday’s cost rises from $228 to $248. The booked total stays at $260. Switch C13 back to reset. The sample links costs only. Ask the assistant to revise the route text when you change plans.

## Share safely

Keep real workbooks, ticket links, booking references, and payment details outside this repository. Share a private copy with your travel companions. Review cancellation deadlines and verify critical times with the operator before traveling.

## License

[MIT](LICENSE)
