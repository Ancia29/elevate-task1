import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Initial dataset info
print("Initial Dataset Info:")
print(df.info())
print("\nFirst 5 Rows:")
print(df.head())

# Check for missing values
print("\nMissing Values Count:")
print(df.isnull().sum())

# Fill missing values if any
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Annual Income (k$)'] = df['Annual Income (k$)'].fillna(df['Annual Income (k$)'].mean())
df['Spending Score (1-100)'] = df['Spending Score (1-100)'].fillna(df['Spending Score (1-100)'].median())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Standardize Gender column
df['Gender'] = df['Gender'].str.strip().str.lower()
df['Gender'] = df['Gender'].replace({'female': 'Female', 'male': 'Male'})

# Rename columns
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('(', '').str.replace(')', '')

# Fix data types
df['age'] = df['age'].astype(int)
df['annual_income_k$'] = df['annual_income_k$'].astype(float)
df['spending_score_1-100'] = df['spending_score_1-100'].astype(int)

# Save cleaned dataset
df.to_csv("mall_customers_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned dataset saved as mall_customers_cleaned.csv")
