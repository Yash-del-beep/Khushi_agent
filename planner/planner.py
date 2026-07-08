from dataclasses import dataclass


@dataclass
class Step:

    tool: str
    arguments: dict


class Planner:

    def plan(self, task: str):

        task = task.lower()

        steps = []

        if "google" in task:

            steps.append(
                Step(
                    tool="browser.start",
                    arguments={}
                )
            )

            steps.append(
                Step(
                    tool="browser.open",
                    arguments={
                        "url": "https://google.com"
                    }
                )
            )

        if "search" in task:

            query = task.replace("search", "").strip()

            steps.append(
                Step(
                    tool="browser.search",
                    arguments={
                        "query": query
                    }
                )
            )

        return steps