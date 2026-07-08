from agent.schemas import AgentResponse
from planner.planner import Planner
from agent.executor import Executor


class TaskRunner:

    def __init__(self):

        self.planner = Planner()
        self.executor = Executor()

    async def run(self, task: str):

        steps = self.planner.plan(task)

        for step in steps:

            response = AgentResponse.model_validate(
                {
                    "thought": "Planner Step",
                    "done": False,
                    "action": {
                        "tool": step.tool,
                        "arguments": step.arguments
                    }
                }
            )

            print("\nExecuting")
            print(response.model_dump_json(indent=4))

            result = await self.executor.execute(response)

            print(result)

        return "Task Finished"