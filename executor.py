import asyncio
from contextlib import asynccontextmanager
from typing import List
from protocol import TaskHandler
from task import Task

class TaskExecutor:
    def __init__(self, handlers: List[TaskHandler]):
        self.queue = asyncio.Queue()
        self.handlers = handlers

    @asynccontextmanager
    async def session(self):
        print("[SESSION] Открытие соединения с базой данных...")
        await asyncio.sleep(0.1)
        try:
            yield
        finally:
            print("[SESSION] Закрытие соединения с базой данных...")
            await asyncio.sleep(0.1)

    async def worker(self, worker_id: int):
        print(f"[WORKER {worker_id}] Запущен и ждет задачи...")
        while True:
            task = await self.queue.get()
            if task is None:
                print(f"[WORKER {worker_id}] Получен сигнал остановки.")
                self.queue.task_done()
                break
            try:
                print(f"[WORKER {worker_id}] Взял задачу #{task.id}")
                for handler in self.handlers:
                    await handler.handle(task)
                print(f"[WORKER {worker_id}] Задача #{task.id} полностью выполнена")
            except Exception as e:
                print(f"[WORKER {worker_id}] Ошибка при обработке #{task.id}: {e}")
            finally:
                self.queue.task_done()

    async def run(self, tasks: List[Task]):
        async with self.session():
            worker_task = asyncio.create_task(self.worker(1))
            for task in tasks:
                await self.queue.put(task)
                print(f"[MAIN] Добавлена задача #{task.id} в очередь")
            await self.queue.put(None)
            await self.queue.join()
            await worker_task
        print("[MAIN] Исполнитель завершил работу.")