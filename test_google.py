import asyncio

from automation.web import web
from automation.web_actions import open_url
from automation.web_actions import type_text
from automation.web_actions import wait


async def main():

    await web.start()

    await open_url("https://www.google.com")

    await type_text('textarea[name="q"]', "Artificial Intelligence")

    await wait(2)

    await web.page.keyboard.press("Enter")

    input("Press ENTER to close...")

    await web.stop()


asyncio.run(main())