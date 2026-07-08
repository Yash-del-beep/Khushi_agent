from agent.brain import Brain
from agent.executor import Executor
from agent.memory import Memory


class AgentLoop:

    def __init__(self):
        self.brain = Brain()
        self.executor = Executor()
        self.memory = Memory()

    async def run(self, task: str):

        observation = ""

        self.memory.add("user", task)

        while True:

            history = "\n".join(
                f"{m['role']}: {m['content']}"
                for m in self.memory.get()
            )

            prompt = history

            if observation:
                prompt += f"\n\nTool Result:\n{observation}"

            decision = self.brain.think(prompt)

            print("\nDecision")
            print(decision.model_dump_json(indent=4))

            if decision.done:
                print("\nTask Completed")
                break

            observation = await self.executor.execute(decision)

            self.memory.add("tool", str(observation))

            print("\nExecution")
            print(observation)