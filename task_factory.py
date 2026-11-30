from datetime import datetime

from models.task import Task


class TaskFactory:

    @staticmethod
    def create_task(
        task_id,
        title,
        description,
        due_date,
        category,
        priority,
        completed
    ):
        return Task(
            id=task_id,
            title=title,
            description=description,
            due_date=due_date,
            category=category,
            priority=priority,
            completed=completed
        )
