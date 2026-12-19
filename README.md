# Personal AI Starter

Set up a working Personal AI System inside Google Antigravity in 10 minutes.

This repository is the companion giveaway for the **Personal AI 101** playbook: https://kapilpidhwani.in/playbooks/personal-ai-101/

## What this repo does

1. Interviews you about your role, life streams, and active projects.
2. Reads your existing Notion setup, or starts fresh with Google Sheets or local Markdown.
3. Categorizes tasks into three clear ownership lanes: `@ai`, `@me`, and untagged private.
4. Adds a tiny local privacy check before text leaves your machine.

## Quick start (10 minutes)

1. Install **Google Antigravity App** (recommended, white icon) from https://antigravity.google/download. Power users can also use **Antigravity CLI (`agy`)**.
2. Clone this repository and open the `personal-ai-starter` folder in Antigravity App (or run `agy` in the folder):

```bash
git clone https://github.com/kapildoesmarketing/personal-ai-starter.git
cd personal-ai-starter
```

3. Run the onboarding prompt inside Antigravity:

```text
Read .agents/skills/personal-ai/onboard.md and onboard me step by step.
```

4. Copy `.env.example` to `.env` only if you connect Notion or Google Sheets. Never commit `.env`.

```bash
cp .env.example .env
```

5. Run the local self-check:

```bash
python3 scripts/check_privacy.py --selfcheck
```

## Optional: install the skill globally

Copy the skill folder to your global Antigravity skills directory so it works from any folder:

```bash
mkdir -p ~/.agents/skills
cp -r .agents/skills/personal-ai ~/.agents/skills/
```

## Repository structure

```text
personal-ai-starter/
├── .agents/skills/personal-ai/
│   ├── SKILL.md           # Daily operating handbook (loaded automatically)
│   └── onboard.md         # Interactive onboarding interview
├── templates/
│   ├── notion-schema.md   # Single-hub Tasks + satellite table schema
│   ├── sheets/            # Ready-to-import CSV tabs (Tasks, Projects, Dismissed)
│   └── markdown/          # Zero-account local starter files
├── scripts/
│   └── check_privacy.py   # Stdlib-only regex privacy guard + self-check
├── .env.example           # Placeholder keys (no real secrets)
├── .gitignore
├── LICENSE
└── README.md
```

## Delegation lanes

| Tag | Meaning | Example |
| :--- | :--- | :--- |
| `@ai` | Delegate to AI for execution | Summarize 5 links, scout events |
| `@me` | AI prepares a draft; you decide | Reply to a mentor, pick top 3 tasks |
| No tag | Strictly private; AI ignores it | Personal notes, sensitive items |

## 3 public skills to pair with this

- **Ponytail** (minimal, non-bloated code): https://github.com/DietrichGebert/ponytail
- **Brag** (project folder to launch video): https://github.com/latent-spaces/brag
- **Taste Skill** (removes generic AI-looking UI): https://github.com/Leonxlnx/taste-skill

## Laptop reality

Local Antigravity runs on your machine. Start on-demand whenever you open Antigravity App or run `agy`. Keep your laptop awake if you enable scheduled runs with `/automation`. Move to a remote server only if you later need 24/7 execution.

## License

MIT License. Built by Kapil Pidhwani (https://kapilpidhwani.in).
