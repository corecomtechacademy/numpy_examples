import numpy as np

shots = np.array([4, 6, 8, 9, 11, 12, 14, 15, 17, 19])
goals = np.array([0, 1, 1, 2, 1, 2, 3, 2, 3, 4])


m, c = np.polyfit(shots, goals, 1)

print("m: ", round(m,2))
print("c: ", round(c,2))
x = 15
print(round(m * x + c, 1))
print(np.corrcoef(shots, goals))