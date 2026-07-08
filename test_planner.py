from planner.planner import Planner

planner = Planner()

steps = planner.plan(
    "Open Google and search AI internships"
)

for step in steps:

    print(step)