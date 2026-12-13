# Trip Planner

Turn travel dates, preferences, and reservations into a day-by-day plan in a shared document, spreadsheet, standalone file, or directly in chat. The planner compares up to three choices for each open slot, checks travel time in both directions, and keeps confirmed bookings fixed as plans change.

[Platform setup](#install-or-use-trip-planner) · [Read the full instructions](SKILL.md) · [Try an example prompt](examples/example-prompts.md) · [See a shared plan](examples/shared-plan.md) · [Download the sample workbook](examples/sample-itinerary.xlsx)

[![Download skill ZIP](https://img.shields.io/badge/Download_skill_ZIP-334155?style=for-the-badge)](downloads/trip-planner.zip?raw=true)
[![Add to ChatGPT](https://img.shields.io/badge/Add_to_ChatGPT-147D64?style=for-the-badge)](https://chatgpt.com/skills)
[![Add to Claude](https://img.shields.io/badge/Add_to_Claude-A34823?style=for-the-badge)](https://claude.ai/plugins)
[![Create in Gemini](https://img.shields.io/badge/Create_in_Gemini-405AC7?style=for-the-badge)](https://gemini.google.com/gems/create)

For ChatGPT or Claude, download the skill ZIP and select your platform. For Gemini, [download the text guide](trip-planner.txt?raw=true) and add it to a new Gem. See [setup steps](#install-or-use-trip-planner).

## How to use the skill

![A traveler enters a Trip Planner example prompt in ChatGPT, asking for a New York City trip with four friends in the last week of July and providing a shared Google Sheet.](screenshots/how-to-use-trip-planner.png)

<details>
<summary>Copy the example prompt</summary>

> Use the trip-planner skill to plan a trip to New York City with four friends during the last week of July. Use this Google Sheet [Google Sheet link] to coordinate. Ask about our budget, interests, and pace before drafting an itinerary.

</details>

## How group planning works

Travelers share their destination, dates, and preferences. Each traveler can use `trip-planner-skill` with ChatGPT, Claude, or Gemini to compare flights and stays, find activities and restaurants, work out local transport, and summarize reviews and ratings. The assistants check prices, opening hours, availability, booking deadlines, and backup options, then add their findings and source links to one shared plan, such as a Google Sheet or Google Doc. Travelers review the suggested options, give feedback, and approve the choices they want in the itinerary.

![Travelers provide their destination, dates, and preferences. ChatGPT, Claude, and Gemini use trip-planner-skill to research options, summarize reviews and ratings, and verify hours and availability before updating a shared document. Travelers review the options, give feedback, and approve their choices.](screenshots/shared-planning-flow.png)

Each assistant needs a supported way to edit the document and permission to do so. If it can only read the document, it can return rows or text to paste into the right section.

<sub>Brand marks and website favicons. Icon sources include [Lobe Icons](https://github.com/lobehub/lobe-icons), [Simple Icons](https://simpleicons.org/), and Wikimedia Commons ([KAYAK](https://commons.wikimedia.org/wiki/File:Kayak_Logo.svg), [Skyscanner](https://commons.wikimedia.org/wiki/File:Skyscanner_Logo_LockupHorizontal_SkyBlue_RGB.svg)).</sub>

## Install or use Trip Planner

**Quickest start:** Download [trip-planner.txt](trip-planner.txt), attach it to a new chat and ask the assistant to follow it for this conversation. On GitHub, open the file and choose **Download raw file**. If attachments are unavailable, paste the main instructions and the sections you need. This works as a chat prompt without a permanent installation. The text file includes the guides and group template. Python tools require a separate runtime.

| Platform | Recommended setup |
| --- | --- |
| [ChatGPT](#chatgpt) | Upload through Skills if available, or attach the text file |
| [Claude](#claude) | Upload a ZIP containing the skill folder |
| [Gemini](#gemini) | Create a reusable Gem with the text file as knowledge |
| [Codex, Claude Code, Gemini CLI and GitHub Copilot](#developer-tools) | Copy the folder into the appropriate skills directory |

**Get the upload ZIP.** Download the [ready-to-upload skill ZIP](downloads/trip-planner.zip?raw=true). If you prefer to package the source yourself, compress the `trip-planner` folder so that `trip-planner/SKILL.md` and its companion folders are inside the archive.

### ChatGPT

1. Open [ChatGPT Skills](https://chatgpt.com/skills), or choose **Plugins → Skills** from the sidebar.
2. Choose **Add → Upload from your computer** and select the downloaded package if the picker accepts ZIP files. Wait for the scan to complete.
3. Check the installed list. In a new chat type `@` and select Trip Planner if offered. Try the test below.

Availability and upload permissions vary by account and workspace. If the menu is missing or the archive is rejected, use the text-file method above. [OpenAI’s Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. Open [Claude Plugins](https://claude.ai/plugins), select **Add → Upload plugin**, and choose the downloaded skill ZIP.
2. If your sidebar shows **Customize** instead, use **Customize → Skills → + → Create skill → Upload a skill**.
3. Check that Trip Planner is enabled under your plugins or skills. Start a new chat and explicitly ask Claude to use Trip Planner.

If uploads are restricted, check your workspace settings or use the text file in chat. [Claude’s Skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. On a computer, [open the Gem editor](https://gemini.google.com/gems/create) and sign in if prompted. You can also open **Gems → New Gem** from the Gemini sidebar.
2. Name it **Trip Planner** and paste the following into **Instructions**.

   > Follow the attached Trip Planner guide. Ask for missing essentials together. Preserve confirmed bookings and other travelers’ edits. Give up to three feasible choices per open decision. Keep the plan in chat unless I provide an editable destination. Tell me what you could verify and save.

3. Under **Knowledge → Add files → Upload files**, choose the [downloaded text guide](trip-planner.txt?raw=true). Save the Gem and open it for a new conversation.

A Gem uses the written workflow. It does not install the bundled Python tools. If Gems are unavailable, attach the text file in a regular conversation. [Google’s Gems guide](https://support.google.com/gemini/answer/15146780?hl=en)

### Developer tools

Copy the **extracted** `trip-planner` folder to one destination below. Choose personal scope for all your projects or project scope for one repository. The paths include the final folder. Create missing parent directories first. The tilde means your home directory.

| Tool and official guide | Personal path | Project path | Verify in a fresh session |
| --- | --- | --- | --- |
| [OpenAI Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/trip-planner/` | `.agents/skills/trip-planner/` | Run `/skills` or mention `$trip-planner` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/trip-planner/` | `.claude/skills/trip-planner/` | Type `/trip-planner` followed by your request |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/trip-planner/` | `.gemini/skills/trip-planner/` | Run `/skills list`, then request a trip plan |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) in [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `~/.copilot/skills/trip-planner/` | `.github/skills/trip-planner/` | In a supported agent chat type `/` and select Trip Planner |

If the skill is missing, check that `SKILL.md` sits directly inside the listed directory. Avoid extra nesting or installing twice. Restart the session and check your client’s skill settings. To update a manual installation, review the new files and replace the previous copy. For a Gem, replace its knowledge file. A downloaded copy does not automatically follow repository updates.

### Test your setup

> Use Trip Planner. Plan a fictional weekend for two without a car. Keep our Saturday 10 am–noon class fixed. Suggest two afternoon activities, one indoors, and keep the plan in chat. No live research or bookings.

Check that the class stays fixed, the options fit after noon and no external file changes. To confirm a persistent installation, also check the platform’s skills list or open the saved Gem. Each traveler needs their own authorized connection to edit a shared document. Installing instructions alone grants no file access.

## What’s new in 2.0

Start with a destination comparison, adapt a day after a delay, or settle bills after the trip. The assistant uses the parts relevant to your request. No programming is needed for chat planning.

- [Shared planning template](assets/group.md) and [coordination guide](references/groups.md) for task ownership, votes and conflicting edits.
- [Destination comparisons](references/discovery.md), [evidence and deadlines](references/readiness.md) and [day-of changes](references/replan.md).
- [Group expenses](references/money.md) and [offline exports](references/exports.md). Try the [fictional group data](examples/group.json). This separate demo uses illustrative coordinates, not real venue recommendations.

### Flight options and traveler preferences

- [Flight search and group arrivals](references/flights.md) covers live fare comparison, separate origins and booking decisions, and a Flight Options tab or section.
- [Traveler profiles and itinerary checks](references/travelers.md) covers individual requirements, reusable preferences with approval, and checks against the latest group itinerary.

## Choose where to plan

| Where | Best for | How updates work |
| --- | --- | --- |
| Shared document, page, or spreadsheet | Travelers and agents working together | Everyone uses the same editable plan. Each agent checks for changes before editing and verifies the result afterward. |
| Standalone file | A portable itinerary | Pass the latest copy along with each request. |
| Chat | Starting immediately without a file | Keep a numbered plan in the conversation. Request a complete snapshot to take into a new chat or shared document. |

A shared plan lets one traveler research meals while another agent works on transport. Give each participant access through the host app. Concurrent editing depends on the app and each agent’s tools. Agents check for other edits when asked to update the plan. They do not watch it continuously. If choices conflict, the group decides.

## Start your trip

1. Open [SKILL.md](SKILL.md). Copy the instructions from **Trip Planner** through **Verify and report** into your chat, or attach the file and ask the assistant to follow it. If you already installed Trip Planner, select it instead.
2. Add your trip details using the starter below. Provide a writable destination if you have one, or simply start in chat.
3. Review the proposed route, select your favorites, and ask for revisions in the same conversation.

> Follow the Trip Planner instructions. We are [number of travelers] visiting [destination]. We arrive at [place, local date and time] and depart from [place, local date and time]. Our budget is [amount and currency] including [expenses]. Our main interests are [interests]. We prefer [pace], can travel by [modes], and can walk [limit]. Rank hotels by [priorities]. Keep [bookings] fixed. Ask about essential gaps together, then maintain our plan in [shared document, file, or this chat]. Include sources and flag anything you cannot verify.

Opening the repository does not install anything or grant access to any document. Live research requires web access. Direct editing requires a supported connection and permission to edit that file. If a shared plan cannot be edited, the assistant can prepare a pending update in chat for you to review and paste.

## Optional local tools

From the extracted directory use Python 3.11 or later. In an activated virtual environment run the commands below. After setup the tools run locally.

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
python3 scripts/trip.py examples/group.json
python3 scripts/trip.py examples/group.json --traveler C --out private/demo
```

The fictional group paid €120. After an earlier €10 repayment, B owes A €10 and C owes A €30. The console prints amounts in cents for EUR. C’s calendar includes the café and workshop. Omit the traveler filter to include all active group events. Each export requires a fresh folder to protect earlier files.

Open plan.html locally or print it to PDF. To generate PDF directly, install ReportLab 4 with `python3 -m pip install "reportlab>=4,<5"` and add `--pdf-font /path/to/font.ttf` with a real local TrueType font. The other outputs are plan.ics, places.csv, places.geojson and places.kml.

The [JSON format](schemas/trip.schema.json) is a snapshot of timed events and payments. The utility checks overlaps, IDs, participants and expense shares. It does not edit live documents or verify real-world routes. Review names, titles, places and addresses before sharing. For setup with a compatible agent, keep the references and assets folders alongside SKILL.md.

[Release history](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## Explore the spreadsheet example

![Three days in fictional Port Lumen with hotel nights, a booked class, tram rides, rainy-day alternatives and daily costs](screenshots/itinerary-preview.png)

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
