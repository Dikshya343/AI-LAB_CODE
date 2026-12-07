import math
import random

roll1 = random.randint(1, 6)
roll2 = random.randint(1, 6)
print(f"roll1: {roll1}, roll2: {roll2}")

total_sum = roll1 + roll2
print(f"Total sum of two rolls: {total_sum}")
root_value = math.sqrt(total_sum)
print(f"Square root of total sum: {root_value}")

