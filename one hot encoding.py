# one hot encoding for unique cities 
import pandas as pd

# Load CSV
df = pd.read_csv("employee_data.csv")

# Get unique cities
cities = df['City'].unique()

# Create one-hot encoded columns
for city in cities:
    df[f'City_{city}'] = [1 if x == city else 0 for x in df['City']]

# Show the result
print("After One Hot Encoding:\n", df)