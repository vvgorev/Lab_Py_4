class Task:
    def __init__(self, task_id: int, status: str, priority: int):
        self.id = task_id
        self.status = status
        self.priority = priority

    def __repr__(self):
        return f"<Task id={self.id}, status='{self.status}', priority={self.priority}>"