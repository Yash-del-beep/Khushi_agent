from agent.registry import TOOLS
from agent.schemas import AgentResponse
import inspect


class Executor:

    async def execute(self, response: AgentResponse):

        tool = response.action.tool
        arguments = response.action.arguments

        if tool == "none":
            return "No action."

        if tool not in TOOLS:
            raise Exception(f"{tool} not registered.")

        function = TOOLS[tool]

        if inspect.iscoroutinefunction(function):
            return await function(**arguments)

        return function(**arguments)