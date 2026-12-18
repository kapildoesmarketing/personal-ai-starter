# Lean Notion Schema (One-Hub Model)

Keep one `Tasks` database for every actionable item. Start with **Tasks** and **Projects** only. Add the optional tables after week one.

## Core tables (start here)

### 1. Tasks (single hub)

| Property | Type | Options / notes |
| :--- | :--- | :--- |
| Title | Title | Start with a verb, 10 words or fewer |
| Stream | Select | Your 3 to 5 streams (keep tags gray) |
| Lane | Select | `@ai`, `@me`, blank (private, ignored) |
| Status | Status | `Inbox`, `Next`, `Waiting`, `Done` |
| Priority | Select | `High` (red), `Medium` (gray), `Low` (gray) |
| Due | Date | Leave blank if unscheduled |
| Project | Relation | Links to `Projects` |

### 2. Projects (control plane)

| Property | Type | Options / notes |
| :--- | :--- | :--- |
| Name | Title | Project, course, or recurring workflow |
| Stream | Select | Matches `Tasks` |
| Stage | Select | `Active`, `Paused`, `Done` |
| Cadence | Select | `On-demand`, `Daily`, `Weekly` |
| Sunset | Date | Optional auto-review date for finite work |

## Optional satellite tables (add later)

- **People:** `Name`, `Role`, `Context`, `Last spoke` (Date).
- **Events:** `Name`, `Date`, `Recurring` (Checkbox). Keep 1 row per recurring series, not 30 copies.
- **Chats:** `Topic`, `Date`, `Person` (Relation), `Summary`, `Next task` (Relation to `Tasks`).
- **Ideas:** `Title`, `Stage` (`Spark`, `Exploring`, `Promoted`, `Parked`), `Notes`.
- **Learnings:** `Title`, `Topic`, `Date`, and 5 short sections inside the page body: one-line summary, how it works, example, when to use, common mistakes.
- **Dismissed (Memory of No):** `Item`, `Date`, `Reason`.

## Honest Notion API note

The Notion API and MCP cannot create saved Board, Calendar, or Table views or database templates. Click into Notion once and create your favorite views (for example `Today`, `By Lane`, and `Active Projects`) by hand.
