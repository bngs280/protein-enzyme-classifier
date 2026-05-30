import pandas as pd


df = pd.read_csv("data/processed/proteins.csv")

print("Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nClass Distribution:")
print(df["label"].value_counts())

print("\nDuplicate IDs:")
print(df["id"].duplicated().sum())