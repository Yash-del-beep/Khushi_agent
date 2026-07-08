import asyncio

from agent.task_runner import TaskRunner


async def main():

    runner = TaskRunner()

    await runner.run(
        "Open Google and search AI internships"
    )


asyncio.run(main())