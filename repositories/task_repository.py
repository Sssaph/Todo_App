import json
from pathlib import Path


class TaskRepository:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.file_path = (
                Path(__file__).resolve().parent.parent
                / "data" / "tasks.json"
            )
            cls._instance.file_path.parent.mkdir(
                parents=True, exist_ok=True
            )
            if not cls._instance.file_path.exists():
                cls._instance.file_path.write_text(
                    "[]", encoding="utf-8"
                )
        return cls._instance

    def get_all(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    def save_all(self, tasks):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                tasks, file, ensure_ascii=False, indent=4
            )