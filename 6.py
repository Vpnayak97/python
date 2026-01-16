import matplotlib.pyplot as plt

overs = list(range(21))
runs_scored = [0,7,12,20,39,49,61,83,86,97,113,116,123,137,145,163,172,192,198,198,203]

plt.plot(overs, runs_scored)
plt.xlabel('Overs')
plt.ylabel('Runs scored')
plt.title('Run scoring in a T20 Cricket Match')
plt.grid(True)
plt.show()

# Program 2: Linear Plot with Markers & Colors
plt.plot(overs, runs_scored, marker='X', linestyle='dashed', color='red', linewidth=2, markerfacecolor='blue', markersize=8)
plt.xlabel('Overs', color='green')
plt.ylabel('Runs scored')
plt.title('Run scoring in a T20 Cricket Match')
plt.grid(True)
plt.show()