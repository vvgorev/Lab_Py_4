import asyncio
from task import Task
from handlers import LogHandler, PriorityHandler
from executor import TaskExecutor

async def main():
    print("Запуск асинхронной системы обработки задач\n")
    handlers = [LogHandler(), PriorityHandler()]
    executor = TaskExecutor(handlers)
    tasks = [
        Task(task_id=1, status="new", priority=8),
        Task(task_id=2, status="new", priority=3),
        Task(task_id=3, status="new", priority=9)
    ]
    await executor.run(tasks)

if __name__ == "__main__":
    asyncio.run(main())