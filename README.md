# DoD Manager

Lightweight Definition-of-Done checklist tool for Product Owners.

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