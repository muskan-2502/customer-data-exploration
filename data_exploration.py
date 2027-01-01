import pandas as pd

df = pd.read_csv("customer_data.csv")
print(df)

print("\nData types:")
print(df.dtypes)

print("\nMissing values")
print(df.isnull().sum())

print("\nDuplicate Ids:")
print(df["customer_id"].duplicated().sum())