import pandas as pd

# Load the CSV
try:
    df = pd.read_csv("employee_data.csv")
except FileNotFoundError:
    print("Error: CSV file not found. Make sure it is in the same folder as this script.")
    exit()


print("Original Dataset:\n", df.head())

# Ordinal Mapping
education_mapping = {'12th Pass': 1, 'Graduate': 2, 'Post-Graduate': 3}


if df['Education'].isnull().any():
    print("Warning: Some Education values are missing (NaN).")


df['Education_Encoded'] = df['Education'].map(education_mapping)

print("\nAfter Ordinal Encoding:\n", df)