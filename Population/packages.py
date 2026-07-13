import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

Years = [2015, 2016, 2017, 2018, 2019, 2020, 2021]
population = [1000, 10000, 100000, 1000000, 10000000, 20000000, 30000000]


plt.plot(Years, population, marker='o')
plt.title("Population Growth")
plt.xlabel("Year")
plt.ylabel("Population")
plt.grid(True)
plt.xticks([1000, 10000, 100000, 1000000, 10000000, 20000000, 30000000],["1k", "2k",  "3k", "4k", "5k", "6k", "7k"])

plt.show()