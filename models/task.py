from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    due_date: datetime = datetime.now()
    category: str = "Inne"
    priority: str = "Średni"
    completed: bool = False

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(data):
        return Task(**data)
