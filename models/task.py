from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Task:
    id: int
    title: str
    description: str
    due_date: datetime
    category: str
    priority: str
    completed: bool

    def to_dict(self):
        data = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date.isoformat()
            if self.due_date else None,
            "category": self.category,
            "priority": self.priority,
            "completed": self.completed
        }
        return data

    @staticmethod
    def from_dict(data):
        data = data.copy()

        if data.get("due_date"):
            data["due_date"] = datetime.fromisoformat(
                data["due_date"]
            )

        return Task(**data)
