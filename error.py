import numpy as np
import math

predicted = np.array([2, 1, 3, 1, 2])
actual = np.array([1, 1, 0, 3, 2])

errors = actual - predicted

print(errors, np.sum(errors))
print(np.mean(np.abs(errors)))