# mean_imputation.py
import pandas as pd
import numpy as np

# Load CSV
df = pd.read_csv("employee_data.csv")

# Calculate mean for numerical columns (ignoring NaN)
exp_mean = df['Experience'].mean()
salary_mean = df['Salary'].mean()

df['Experience_Filled'] = [x if not pd.isna(x) else exp_mean for x in df['Experience']]
df['Salary_Filled'] = [x if not pd.isna(x) else salary_mean for x in df['Salary']]

print("After Mean Imputation:\n", df)