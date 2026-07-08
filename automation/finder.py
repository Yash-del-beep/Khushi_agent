from automation.web import web


async def find_button(text: str):

    button = web.page.get_by_role(
        "button",
        name=text,
        exact=False
    )

    if await button.count() > 0:
        return button.first

    return None


async def find_input(placeholder: str):

    field = web.page.get_by_placeholder(
        placeholder,
        exact=False
    )

    if await field.count() > 0:
        return field.first

    return None


async def click_button(text: str):

    button = await find_button(text)

    if button is None:
        return f"Button '{text}' not found"

    await button.click()

    return f"Clicked '{text}'"


async def type_input(placeholder: str, value: str):

    field = await find_input(placeholder)

    if field is None:
        return f"Input '{placeholder}' not found"

    await field.fill(value)

    return f"Typed '{value}'"