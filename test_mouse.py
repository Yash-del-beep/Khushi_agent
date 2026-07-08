import time

from automation.mouse import move
from automation.mouse import click


print("Mouse will move in 5 seconds...")

time.sleep(5)

move(500, 500)

click()

print("Done")