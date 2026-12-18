# Interactive Onboarding Flow

Run this flow when a user starts fresh or asks to onboard. Keep each step short, practical, and free of jargon.

## Step 1: Interview the user

Ask these 4 questions in one compact message (wait for the user's reply):

1. **Role:** Are you a student, a working professional, or both?
2. **Streams (pick 3 to 5):** Which buckets cover your week? Suggested defaults: `Inbox`, `Projects`, `Growth`, `People`, `Opportunities`.
3. **Active projects (1 to 3):** What are the top 1 to 3 projects, courses, or deadlines on your plate right now?
4. **Memory tool:** Where should your tasks live?
   - `A` Existing Notion workspace (I will inspect and map your current tables)
   - `B` New Notion setup (using `templates/notion-schema.md`)
   - `C` Google Sheets (using `templates/sheets/*.csv`)
   - `D` Local Markdown files (zero-account fastest start)

Remind the user: if they pick more than 6 streams, the system gets harder to maintain.

## Step 2: Connect or scaffold memory

Follow only the option the user chose:

### Option A: Existing Notion workspace

1. Check if Notion MCP is connected. If not, explain how to connect it and wait.
2. Search for the user's existing task and project databases (read-only).
3. Map their existing property names to the minimum starter fields (`Title`, `Stream`, `Lane`, `Status`, `Priority`, `Due`, `Project`).
4. Show the proposed mapping table before creating or editing anything.
5. Never delete, rename, or overwrite existing Notion rows without explicit approval.
6. Note that the Notion API cannot create saved Board or Calendar views or templates. The user creates those once by hand.

### Option B: New Notion setup

1. Open `templates/notion-schema.md`.
2. Start lean with just two databases: `Tasks` and `Projects`. Offer to add `People`, `Events`, `Chats`, `Ideas`, and `Learnings` later.
3. Ask for the target parent page, preview the schema, and create it only after confirmation.

### Option C: Google Sheets

1. Tell the user to create a new Google Sheet and import:
   - `templates/sheets/tasks.csv` as tab `Tasks`
   - `templates/sheets/projects.csv` as tab `Projects`
   - `templates/sheets/dismissed.csv` as tab `Dismissed`
2. Tell the user to paste the Sheet ID into `.env` under `GOOGLE_SHEET_ID` (never in a committed file).

### Option D: Local Markdown

1. Create the gitignored `local/` folder.
2. Copy `templates/markdown/tasks.md`, `templates/markdown/projects.md`, and `templates/markdown/dismissed.md` into `local/`.

## Step 3: Save local profile

Write `local/profile.md` (gitignored) containing:

- Selected role
- Selected 3 to 5 streams
- Selected memory backend (plus exact Notion database names/IDs or `local/` paths; never store secrets or tokens here)
- Morning briefing preference (on-demand vs. scheduled time)

Preview `local/profile.md` and ask for approval before writing.

## Step 4: Sort the first 3 tasks

1. Ask the user to paste 3 messy tasks or reminders they have right now.
2. Assign each task a `Stream`, an action-verb title (10 words or fewer), a `Lane` (`@ai`, `@me`, or `No tag` for private), and a `Due` date (ask if missing).
3. Show the preview table.
4. Wait for the user to reply `yes` (or edit a row).
5. Run `python3 scripts/check_privacy.py` on the text before writing to any external tool.
6. Write the approved rows and seed the user's 1 to 3 active projects in `Projects` with `Stage = Active`.

## Step 5: Verify and run 1 task

1. Run `python3 scripts/check_privacy.py --selfcheck` and confirm it prints `OK`.
2. Offer to run one `@ai` task right now so the user sees the system work end to end.
