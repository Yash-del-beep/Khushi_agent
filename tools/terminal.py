import subprocess
import platform


def open_terminal():

    if platform.system() == "Windows":
        subprocess.Popen("cmd")
        return "Terminal Opened"

    raise NotImplementedError("OS not supported.")