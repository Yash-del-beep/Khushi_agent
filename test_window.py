import time

from automation.window import active
from automation.window import maximize

print("Active Window:")

print(active())

time.sleep(3)

print(maximize())