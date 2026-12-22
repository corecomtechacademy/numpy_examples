#Using distribution to find likelihood of scoring 3 goals without any data
import numpy as np
import math

average = 1.2
x = 3
print(round((average ** x) * np.exp(-average) / math.factorial(x), 2 ))