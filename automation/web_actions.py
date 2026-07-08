from automation.web import web


async def open_url(url: str):
    return await web.open(url)


async def click(selector: str):
    return await web.click(selector)


async def type_text(selector: str, text: str):
    return await web.type(selector, text)


async def wait(seconds: int):
    await web.page.wait_for_timeout(seconds * 1000)
    return f"Waited {seconds} seconds"