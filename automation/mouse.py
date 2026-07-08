import pyautogui


pyautogui.FAILSAFE = True


def move(x: int, y: int):

    pyautogui.moveTo(x, y, duration=0.3)

    return f"Moved mouse to ({x}, {y})"


def click():

    pyautogui.click()

    return "Clicked"


def double_click():

    pyautogui.doubleClick()

    return "Double Clicked"


def right_click():

    pyautogui.rightClick()

    return "Right Clicked"


def scroll(amount: int):

    pyautogui.scroll(amount)

    return f"Scrolled {amount}"