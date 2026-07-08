import asyncio

from automation.web import web
from automation.finder import type_input


async def main():

    await web.start()

    await web.open("https://www.google.com")

    print(
        await type_input(
            "Search",
            "Artificial Intelligence"
        )
    )

    await web.page.keyboard.press("Enter")

    input("Press ENTER...")

    await web.stop()


asyncio.run(main())