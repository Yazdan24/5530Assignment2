import pandas as pd

# 1) Load the dataset
df = pd.read_csv(r'C:\Users\Yazda\myworkspace\Assignment2\train.csv')

print("Missing BEFORE:")
print(df.isna().sum())


# 2) Clean units: keep only numbers in these columns
df['Mileage']   = df['Mileage'].str.extract(r'(\d+\.?\d*)')
df['Engine']    = df['Engine'].str.extract(r'(\d+\.?\d*)')
df['Power']     = df['Power'].str.extract(r'(\d+\.?\d*)')
df['New_Price'] = df['New_Price'].str.extract(r'(\d+\.?\d*)')

# Change them to numeric (float). If error, set as NaN.
df['Mileage']   = pd.to_numeric(df['Mileage'], errors='coerce')
df['Engine']    = pd.to_numeric(df['Engine'], errors='coerce')
df['Power']     = pd.to_numeric(df['Power'], errors='coerce')
df['New_Price'] = pd.to_numeric(df['New_Price'], errors='coerce')


# 3) Fill missing values after cleaning
df['Mileage']   = df['Mileage'].fillna(df['Mileage'].median())
df['Engine']    = df['Engine'].fillna(df['Engine'].median())
df['Power']     = df['Power'].fillna(df['Power'].median())
df['Seats']     = df['Seats'].fillna(df['Seats'].median())
df['New_Price'] = df['New_Price'].fillna(df['New_Price'].median())

print("\nMissing AFTER:")
print(df.isna().sum())


# 4) One-hot encoding for Fuel_Type and Transmission
df = pd.get_dummies(df, columns=['Fuel_Type', 'Transmission'], drop_first=True)

print("\nDataset columns AFTER one-hot encoding:")
print(df.columns)


# 5) Create new feature: Age of the car
df['Age'] = 2025 - df['Year']

print("\nPreview AFTER adding Age column:")
print(df[['Year', 'Age']].head())


# 6a) SELECT: choose some columns
selected = df[['Name', 'Location', 'Year', 'Age', 'Price']]
print("\nSTEP 6a - Selected columns preview:")
print(selected.head())


# 6b) FILTER: keep cars with Price > 10 lakh
expensive_cars = df[df['Price'] > 10]
print("\nSTEP 6b - Filtered cars with Price > 10 lakh (first 5):")
print(expensive_cars[['Name', 'Location', 'Price']].head())


# 6c) RENAME: change Kilometers_Driven to KM_Driven
df_renamed = df.rename(columns={'Kilometers_Driven': 'KM_Driven'})
print("\nSTEP 6c - Columns after renaming one column:")
print(df_renamed.columns)


# 6d) MUTATE: new column KM_per_Year
df['KM_per_Year'] = df['Kilometers_Driven'] / df['Age']
print("\nSTEP 6d - Preview KM_per_Year:")
print(df[['Kilometers_Driven', 'Age', 'KM_per_Year']].head())


# 6e) ARRANGE: sort by Price (high to low)
sorted_by_price = df.sort_values(by='Price', ascending=False)
print("\nSTEP 6e - Top 5 most expensive cars:")
print(sorted_by_price[['Name', 'Location', 'Price']].head())


# 6f) SUMMARIZE with GROUP BY: mean price by Owner_Type
owner_summary = df.groupby('Owner_Type')['Price'].agg(['count', 'mean'])
print("\nSTEP 6f - Summary of Price by Owner_Type:")
print(owner_summary)
