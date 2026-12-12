from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select
from datetime import datetime
from .db import init_db, get_session
from .models import Template, TemplateItem, Checklist, ChecklistItem

app = FastAPI(title="DoD Manager")
templates = Jinja2Templates(directory="app/templates")

@app.on_event("startup")
def startup():
    init_db()

@app.get("/api/templates")
def list_templates(s: Session = Depends(get_session)):
    return s.exec(select(Template)).all()

@app.post("/api/templates")
def create_template(payload: dict, s: Session = Depends(get_session)):
    t = Template(name=payload["name"], description=payload.get("description", ""))
    s.add(t); s.commit(); s.refresh(t)
    for it in payload.get("items", []):
        s.add(TemplateItem(template_id=t.id, text=it["text"],
                           category=it.get("category", "General"),
                           required=it.get("required", True)))
    s.commit()
    return t

@app.get("/api/checklists")
def list_checklists(s: Session = Depends(get_session)):
    return [c.id for c in s.exec(select(Checklist)).all()]

@app.post("/api/checklists")
def create_checklist(payload: dict, s: Session = Depends(get_session)):
    tmpl = s.get(Template, payload["template_id"])
    if not tmpl:
        raise HTTPException(404, "Template not found")
    cl = Checklist(template_id=tmpl.id, story_ref=payload["story_ref"],
                   title=payload.get("title", ""))
    s.add(cl); s.commit(); s.refresh(cl)
    for item in tmpl.items:
        s.add(ChecklistItem(checklist_id=cl.id, template_item_id=item.id))
    s.commit()
    return cl

@app.get("/api/checklists/{cid}")
def get_checklist(cid: int, s: Session = Depends(get_session)):
    cl = s.get(Checklist, cid)
    if not cl: raise HTTPException(404)
    items = s.exec(select(ChecklistItem).where(ChecklistItem.checklist_id == cid)).all()
    tmpl_items = {ti.id: ti for ti in s.exec(select(TemplateItem)
                   .where(TemplateItem.template_id == cl.template_id)).all()}
    return {
        "id": cl.id, "story_ref": cl.story_ref, "title": cl.title,
        "items": [{"id": i.id, "checked": i.checked,
                   "text": tmpl_items[i.template_item_id].text,
                   "category": tmpl_items[i.template_item_id].category,
                   "required": tmpl_items[i.template_item_id].required}
                  for i in items],
    }

@app.patch("/api/checklist-items/{iid}")
def toggle_item(iid: int, payload: dict, s: Session = Depends(get_session)):
    i = s.get(ChecklistItem, iid)
    if not i: raise HTTPException(404)
    i.checked = payload.get("checked", i.checked)
    i.checked_at = datetime.utcnow() if i.checked else None
    s.add(i); s.commit(); s.refresh(i)
    return i

@app.get("/api/checklists/{cid}/jira")
def export_jira(cid: int, s: Session = Depends(get_session)):
    data = get_checklist(cid, s)
    lines = [f"*Definition of Done — {data['story_ref']}*"]
    for it in data["items"]:
        mark = "x" if it["checked"] else " "
        lines.append(f"- [{mark}] ({it['category']}) {it['text']}")
    return {"markdown": "\n".join(lines)}

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})