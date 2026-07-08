from tools.browser import browser


async def read_dom():

    if browser.page is None:
        return []

    elements = await browser.page.evaluate("""
() => {

    const items = [];

    document
        .querySelectorAll("button, a, input, textarea, select")

        .forEach((el,index)=>{

            items.push({

                id:index,

                tag:el.tagName,

                text:(el.innerText||el.value||"").trim(),

                placeholder:el.placeholder||"",

                type:el.type||"",

                href:el.href||""

            });

        });

    return items;

}
""")

    return elements