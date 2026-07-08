import pygetwindow as gw


def active():

    win = gw.getActiveWindow()

    if win:
        return win.title

    return "No active window"


def all_windows():

    return gw.getAllTitles()


def maximize():

    win = gw.getActiveWindow()

    if win:
        win.maximize()
        return "Window maximized"

    return "No active window"


def minimize():

    win = gw.getActiveWindow()

    if win:
        win.minimize()
        return "Window minimized"

    return "No active window"


def restore():

    win = gw.getActiveWindow()

    if win:
        win.restore()
        return "Window restored"

    return "No active window"