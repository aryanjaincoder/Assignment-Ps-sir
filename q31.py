import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Generate random data using NumPy
np.random.seed(0)
scores = np.random.randint(50, 100, 10)
students = [f"Student {i+1}" for i in range(10)]

# Create DataFrame with Pandas
df = pd.DataFrame({'Student': students, 'Score': scores})

# Basic Analysis
print(f"Mean Score: {df['Score'].mean()}")

# Visualize with Matplotlib
plt.figure(figsize=(10,5))
plt.plot(df['Student'], df['Score'], color='red', marker='s')
plt.xticks(rotation=45)
plt.title("Student Scores Analysis")
plt.ylabel("Scores")
plt.show()
