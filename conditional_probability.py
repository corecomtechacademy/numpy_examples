# Calculating conditional probability
import numpy as np

online_sales = np.array([15, 15, 30])
in_store_sales = np.array([5, 15, 20])

print("Online tshirt sales:", online_sales[0]/ np.sum(online_sales))
print("In-store tshirt sales:", in_store_sales[0]/ np.sum(in_store_sales))
