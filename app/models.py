from typing import Optional, List
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class Template(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str = ""
    items: List["TemplateItem"] = Relationship(back_populates="template")

class TemplateItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    template_id: int = Field(foreign_key="template.id")
    text: str
    category: str = "General"
    required: bool = True
    template: Optional[Template] = Relationship(back_populates="items")

class Checklist(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    template_id: int = Field(foreign_key="template.id")
    story_ref: str
    title: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChecklistItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    checklist_id: int = Field(foreign_key="checklist.id")
    template_item_id: int = Field(foreign_key="templateitem.id")
    checked: bool = False
    checked_at: Optional[datetime] = None