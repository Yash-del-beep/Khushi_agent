from playwright.async_api import async_playwright


class Browser:

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    async def start(self):
        if self.page:
            return "Browser already running"

        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=False
        )

        self.page = await self.browser.new_page()

        return "Browser Started"

    async def open(self, url: str):
        if self.page is None:
            await self.start()

        await self.page.goto(url)

        return f"Opened {url}"

    async def search(self, query: str):
        if self.page is None:
            await self.start()

        await self.page.goto("https://www.google.com")

        search_box = self.page.get_by_role(
            "combobox",
            name="Search"
        )

        await search_box.fill(query)
        await search_box.press("Enter")

        return f"Searched: {query}"

    async def stop(self):
        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()

        self.browser = None
        self.page = None
        self.playwright = None

        return "Browser Closed"
    async def click(self, selector: str):

     if self.page is None:
        await self.start()

     await self.page.locator(selector).click()

     return f"Clicked {selector}"
    
    async def type(self, selector: str, text: str):

     if self.page is None:
        await self.start()

     await self.page.locator(selector).fill(text)

     return f"Typed '{text}'"
    
    async def press(self, key: str):

     if self.page is None:
        await self.start()

     await self.page.keyboard.press(key)

     return f"Pressed {key}"
    
    async def scroll(self):

     if self.page is None:
        await self.start()

     await self.page.mouse.wheel(0, 1000)

     return "Scrolled"
    
    async def wait(self, seconds: int):

     if self.page is None:
        await self.start()

     await self.page.wait_for_timeout(seconds * 1000)

     return f"Waited {seconds}s"


browser = Browser()