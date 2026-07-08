import asyncio

from agent.loop import AgentLoop


agent = AgentLoop()


async def main():

    while True:

        command = input("\nYou : ")

        if command.lower() == "exit":
            break

        try:

            await agent.run(command)

        except Exception as e:

            print("\nError")
            print(e)


if __name__ == "__main__":
    asyncio.run(main())