# DoD Manager

Lightweight Definition-of-Done checklist tool for Product Owners.
DoD Manager is a lightweight Definition-of-Done checklist tool for Product Owners and agile teams. Instead of quality criteria scattered across wikis and forgotten in tickets, it gives you reusable checklist templates, per-story progress tracking, and a one-click "Copy to Jira" export. A single dashboard shows completion across all open items, so you always know which stories are truly done — not just coded.

## Run
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload

Open http://localhost:8000

## Flow
1. Pick a template (seeded: "Feature Story")
2. Enter story ref (e.g. PROJ-123)
3. Tick items as work completes
4. "Copy to Jira" -> paste markdown into ticket

## Data
SQLite file `dod.db` in repo root.
