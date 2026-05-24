from typing import Protocol, Any
from task import Task

class TaskHandler(Protocol):
    async def handle(self, task: Task) -> Any: ...