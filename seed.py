from app.db import init_db, engine
from sqlmodel import Session
from app.models import Template, TemplateItem

init_db()
with Session(engine) as s:
    t = Template(name="Feature Story", description="Standard user-facing feature")
    s.add(t); s.commit(); s.refresh(t)
    for text, cat in [
        ("Unit tests written and passing", "Testing"),
        ("Acceptance criteria verified", "Testing"),
        ("Docs/help text updated", "Docs"),
        ("Accessibility check (keyboard + screen reader)", "UX"),
        ("No new security warnings", "Security"),
        ("PO demoed & accepted", "Product"),
    ]:
        s.add(TemplateItem(template_id=t.id, text=text, category=cat))
    s.commit()
print("Seeded.")