from tools.browser import browser
from tools.dom_reader import read_dom


async def browser_dom():
    return await read_dom()


async def browser_start():
    return await browser.start()


async def browser_stop():
    return await browser.stop()


async def browser_open(url: str):
    return await browser.open(url)


async def browser_search(query: str):
    return await browser.search(query)


async def browser_click(selector: str):
    return await browser.click(selector)


async def browser_type(selector: str, text: str):
    return await browser.type(selector, text)


async def browser_press(key: str):
    return await browser.press(key)


async def browser_scroll():
    return await browser.scroll()


async def browser_wait(seconds: int):
    return await browser.wait(seconds)