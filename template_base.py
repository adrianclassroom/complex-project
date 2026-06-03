import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from statsmodels.stats.power import TTestIndPower

game_data = pd.read_csv('game_data.csv')
print(game_data.head())

sns.histplot(data=game_data, x='TimeToSolve', hue='PuzzleType')


hist1 = sns.FacetGrid(game_data, col="PuzzleType", height=6, aspect=1.2)
hist1.map(sns.histplot, "TimeToSolve")
plt.show()

#--------------------

np.random.seed(123)
sample1 = game_data.sample(n=10)
sample2 = game_data.sample(n=10)
sample3 = game_data.sample(n=10)

mean1 = sample1.groupby('PuzzleType')['TimeToSolve'].mean()
mean2 = sample2.groupby('PuzzleType')['TimeToSolve'].mean()
mean3 = sample3.groupby('PuzzleType')['TimeToSolve'].mean()

print('Sample 1 Averages:\n', mean1)
print('Sample 2 Averages:\n', mean2)
print('Sample 3 Averages:\n', mean3)

analysis = TTestIndPower()
sample_size = analysis.solve_power(effect_size=0.8, power=0.8, alpha=0.05)
print(f"Required sample size per group: {sample_size:.2f}")