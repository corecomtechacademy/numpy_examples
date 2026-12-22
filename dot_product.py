import numpy as np

quantities = np.array([5, 10, 20])
prices = np.array([60, 20, 15])

print(quantities*prices)

print(np.dot(quantities, prices))