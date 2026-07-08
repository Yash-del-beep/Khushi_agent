import pyperclip


def copy(text: str):

    pyperclip.copy(text)

    return "Copied to clipboard"


def paste():

    return pyperclip.paste()


def clear():

    pyperclip.copy("")

    return "Clipboard cleared"