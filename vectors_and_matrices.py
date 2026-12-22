import numpy as np

hendo = np.array([12, 8, 2700])
squad = np.array([[12, 8, 2700], 
                  [3, 11, 3100], 
                  [7, 2, 1850]])

print(len(hendo))

print(squad.shape)

#outputs the first column of every row
print(squad[:-1,0])
