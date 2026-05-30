import pandas as pd


df = pd.read_csv("data/processed/proteins.csv")

report = {
    "total_proteins": len(df),
    "enzyme_count": int(df["label"].sum()),
    "non_enzyme_count": int((df["label"] == 0).sum())
}

print(report)