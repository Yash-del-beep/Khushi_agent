import os
import pyautogui
from datetime import datetime


def capture(folder="screenshots"):

    os.makedirs(folder, exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S.png")

    path = os.path.join(folder, filename)

    image = pyautogui.screenshot()

    image.save(path)

    return path