# Finding standard deviation
import numpy as np

a = np.array([1, 1, 1, 1, 1, 1])
b = np.array([0, 3, 0, 0, 3, 0])

print("Striker a:", np.mean(a), "std", np.std(a))
print("Striker b:", np.mean(b), "std", round(np.std(b), 2))


