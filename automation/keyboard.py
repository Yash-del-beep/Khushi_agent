import pyautogui


def write(text: str):

    pyautogui.write(text, interval=0.03)

    return f"Typed: {text}"


def press(key: str):

    pyautogui.press(key)

    return f"Pressed: {key}"


def hotkey(*keys):

    pyautogui.hotkey(*keys)

    return f"Hotkey: {' + '.join(keys)}"