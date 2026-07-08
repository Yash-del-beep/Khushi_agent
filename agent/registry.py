from tools.chrome import open_chrome
from tools.vscode import open_vscode
from tools.terminal import open_terminal

from tools.browser_tool import (
    browser_start,
    browser_open,
    browser_search,
    browser_stop,
    browser_click,
    browser_type,
    browser_press,
    browser_scroll,
    browser_wait,
    browser_dom,
)

TOOLS = {

    "chrome.open": open_chrome,

    "vscode.open": open_vscode,

    "terminal.open": open_terminal,

    "browser.start": browser_start,

    "browser.open": browser_open,

    "browser.search": browser_search,

    "browser.stop": browser_stop,

    "browser.click": browser_click,
    "browser.type": browser_type,
    "browser.press": browser_press,
    "browser.scroll": browser_scroll,
    "browser.wait": browser_wait,
    "browser.dom": browser_dom,
    "browser.click": browser_click,
    "browser.click": browser_click,
"browser.type": browser_type,
"browser.press": browser_press,
"browser.scroll": browser_scroll,
"browser.wait": browser_wait,
"browser.dom": browser_dom,
}
 