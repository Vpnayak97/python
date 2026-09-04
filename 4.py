<<<<<<< HEAD
import matplotlib.pyplot as plt

categories = ['0-10', '10-20', '20-30', '30-40', '40-50']
values = [55, 48, 25, 68, 90]

plt.bar(categories, values, color='skyblue')
plt.xlabel('Overs')
plt.ylabel('Runs')
plt.title('Bar Plot Showing Runs scored in an ODI Match')
plt.show()

# Program 2: Scatter Plot using Matplotlib
day = [1, 2, 3, 4, 5, 6]
num = [48, 12, 28, 38, 20, 36]

plt.xlabel('Days', fontsize=15)
plt.ylabel('Number of cases', fontsize=15)
plt.title('Number of cases reported', fontsize=15)
plt.scatter(day, num, s=250, color=['g', 'b', 'r', 'm', 'b', 'g'])
=======
import matplotlib.pyplot as plt

categories = ['0-10', '10-20', '20-30', '30-40', '40-50']
values = [55, 48, 25, 68, 90]

plt.bar(categories, values, color='skyblue')
plt.xlabel('Overs')
plt.ylabel('Runs')
plt.title('Bar Plot Showing Runs scored in an ODI Match')
plt.show()

# Program 2: Scatter Plot using Matplotlib
day = [1, 2, 3, 4, 5, 6]
num = [48, 12, 28, 38, 20, 36]

plt.xlabel('Days', fontsize=15)
plt.ylabel('Number of cases', fontsize=15)
plt.title('Number of cases reported', fontsize=15)
plt.scatter(day, num, s=250, color=['g', 'b', 'r', 'm', 'b', 'g'])
>>>>>>> d1f03595d9ef259d5fa5c201d76a15df9068a701
plt.show()