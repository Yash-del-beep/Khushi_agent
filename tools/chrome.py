import subprocess
import platform


def open_chrome():

    system = platform.system()

    if system == "Windows":

        paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            rf"C:\Users\{__import__('getpass').getuser()}\AppData\Local\Google\Chrome\Application\chrome.exe",
        ]

        for path in paths:
            try:
                subprocess.Popen(path)
                return "Chrome Opened"
            except Exception:
                pass

        raise FileNotFoundError("Chrome not found.")

    raise NotImplementedError("OS not supported.")