import pandas as pd

data = {
    'Dept': ['IT', 'HR', 'IT', 'HR', 'IT'],
    'Salary': [50000, 40000, 60000, 45000, 55000]
}
df = pd.DataFrame(data)

# Filtering
high_salary = df[df['Salary'] > 45000]
print("Filtered Data (Salary > 45000):\n", high_salary)

# Grouping
avg_salary = df.groupby('Dept')['Salary'].mean()
print("\nAverage Salary by Dept:\n", avg_salary)
