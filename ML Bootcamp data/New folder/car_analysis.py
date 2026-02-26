import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read the CSV file
df = pd.read_csv('cardekho.csv')

# Display basic information about the dataset
print("\nDataset Info:")
print(df.info())

print("\nFirst few rows of the dataset:")
print(df.head())

print("\nBasic statistics:")
print(df.describe())

# Check for missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Segregate columns with missing values into numerical and categorical
missing_cols = df.columns[df.isnull().any()]
numerical_missing = [col for col in missing_cols if df[col].dtype in [np.float64, np.int64]]
categorical_missing = [col for col in missing_cols if df[col].dtype == 'object']

print("\nColumns with missing values:")
print(list(missing_cols))
print("\nNumerical columns with missing values:")
print(numerical_missing)
print("\nCategorical columns with missing values:")
print(categorical_missing)

# Treat missing values
cleaned_df = df.copy()

# Fill numerical columns with mean
for col in numerical_missing:
    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())

# Fill categorical columns with mode
for col in categorical_missing:
    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])

print("\nMissing values treated. Cleaned DataFrame created.")
print(cleaned_df.head())
print("\nAny missing values left in cleaned DataFrame?")
print(cleaned_df.isnull().sum()) 