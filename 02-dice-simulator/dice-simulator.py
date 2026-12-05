# Project 2
# Visualizing Dice Simulations

import numpy as np
import matplotlib.pyplot as plt

outcomes = []
n_sims = int(input("simulations: "))
rng = np.random.default_rng()
outcomes = rng.integers(low = 1, high = 7, size = n_sims)
outcomes = np.array(outcomes)

counts = np.bincount(outcomes) [1:]

for i in range (len(counts)):
    counts[i] = 100*(counts[i]/n_sims)

plt.bar([1, 2, 3, 4, 5, 6], counts)
plt.xticks(range(1, 7))
plt.ylim(0, 100)
plt.axhline(y=(100/6), xmin = 0, xmax = 6, color = "red", label = "Theoretical Probability")
plt.legend()
plt.title(str(n_sims) + " Dice Simulations")
plt.xlabel("Values")
plt.ylabel("Percentages")
plt.show()

