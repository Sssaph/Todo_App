from datetime import datetime

from repositories.task_repository import TaskRepository
from task_factory import TaskFactory


class TaskService:

    def __init__(self):
        self.repository = TaskRepository()

    def get_tasks(self):
        return self.repository.get_all()

    def add_task(self, title, description="", due_date=datetime.now(),
                 category="Other", priority="Medium", completed=False):
        if not title.strip():
            raise ValueError("Task title cannot be empty!")

        tasks = self.repository.get_all()

        task_id = max(
            (task["id"] for task in tasks),
            default=0
        ) + 1

        task = TaskFactory.create_task(
            task_id, title, description,
            due_date, category, priority, completed
        )

        tasks.append(task.to_dict())
        self.repository.save_all(tasks)

    def delete_task(self, task_id):
        tasks = self.repository.get_all()
        updated = [
            task for task in tasks
            if task["id"] != task_id
        ]

        if len(updated) == len(tasks):
            raise ValueError("Task not found")

        self.repository.save_all(updated)
