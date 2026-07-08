import asyncio

from automation.web import web
from automation.dom import (
    get_page_title,
    get_page_url,
    get_buttons,
    get_inputs,
)


async def main():

    await web.start()

    await web.open("https://google.com")

    print(await get_page_title())

    print(await get_page_url())

    print(await get_buttons())

    print(await get_inputs())

    input("Press ENTER...")

    await web.stop()


asyncio.run(main())