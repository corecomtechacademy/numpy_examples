#Using distribution to find likelihood of scoring 3 goals without any data
import numpy as np
import math

avg = 1.2
print(round(avg ** 3 * np.exp(-avg) / math.factorial(3), 2))