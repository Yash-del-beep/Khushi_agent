from playwright.async_api import async_playwright


class Web:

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

    async def click(self, selector: str):

        await self.page.locator(selector).click()

        return f"Clicked {selector}"

    async def type(self, selector: str, text: str):

        await self.page.locator(selector).fill(text)

        return f"Typed {text}"

    async def stop(self):

        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()

        self.page = None
        self.browser = None
        self.playwright = None


web = Web()