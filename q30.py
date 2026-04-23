import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

# Line Graph
plt.subplot(1, 2, 1) # 1 row, 2 columns, 1st plot
plt.plot(x, y, marker='o', color='blue')
plt.title("Line Graph")

# Bar Graph
plt.subplot(1, 2, 2) # 2nd plot
plt.bar(x, y, color='green')
plt.title("Bar Graph")

plt.tight_layout()
plt.show()
