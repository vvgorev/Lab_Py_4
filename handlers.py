import asyncio
from protocol import TaskHandler
from task import Task

class LogHandler(TaskHandler):
    async def handle(self, task: Task) -> bool:
        print(f"[LOG] Начало обработки задачи #{task.id}")
        await asyncio.sleep(0.5)
        print(f"[LOG] Задача #{task.id} успешно залогирована")
        return True

class PriorityHandler(TaskHandler):
    async def handle(self, task: Task) -> bool:
        print(f"[CHECK] Проверка приоритета задачи #{task.id}...")
        await asyncio.sleep(0.2)
        if task.priority < 5:
            raise ValueError(f"Задача #{task.id} имеет слишком низкий приоритет ({task.priority})")
        print(f"[CHECK] Приоритет задачи #{task.id} в норме")
        return True