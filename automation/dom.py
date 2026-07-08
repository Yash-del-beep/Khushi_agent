from automation.web import web


async def get_page_title():

    return await web.page.title()


async def get_page_url():

    return web.page.url


async def get_text():

    return await web.page.locator("body").inner_text()


async def get_links():

    links = await web.page.locator("a").evaluate_all(
        """
        elements => elements.map(e => ({
            text: e.innerText,
            href: e.href
        }))
        """
    )

    return links


async def get_buttons():

    buttons = await web.page.locator("button").evaluate_all(
        """
        elements => elements.map(e => ({
            text: e.innerText
        }))
        """
    )

    return buttons


async def get_inputs():

    inputs = await web.page.locator("input").evaluate_all(
        """
        elements => elements.map(e => ({
            type: e.type,
            name: e.name,
            placeholder: e.placeholder
        }))
        """
    )

    return inputs