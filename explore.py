
import pandas as pd
from sklearn.datasets import fetch_california_housing

# Load dataset
data = fetch_california_housing()

# Create DataFrame
df = pd.DataFrame(data.data, columns=data.feature_names)

# Add target column
df['Price'] = data.target

# Dataset shape
print(df.shape)

# First 5 rows>>>>>>>>>>>>>>
print(df.head())

# Statistical summary
print(df.describe())