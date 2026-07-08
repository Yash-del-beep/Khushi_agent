import asyncio

from automation.web import web


async def main():

    print(await web.start())

    print(await web.open("https://google.com"))

    input("Press ENTER to close...")

    await web.stop()


asyncio.run(main())