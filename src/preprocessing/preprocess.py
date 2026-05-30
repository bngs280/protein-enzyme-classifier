from Bio import SeqIO
import pandas as pd
import random
enzyme_file = "data/raw/uniprotkb_enzyme_protein.fasta"
non_file = "data/raw/uniprotkb_non_enzyme_protein.fasta"


enzyme_records = list(
    SeqIO.parse(enzyme_file, "fasta")
)

non_records = list(
    SeqIO.parse(non_file, "fasta")
)

print("Original Counts")
print(len(enzyme_records))
print(len(non_records))


# =========================
# BALANCE DATASET HERE
# =========================

enzyme_records = random.sample(
    enzyme_records,
    4000
)

non_records = random.sample(
    non_records,
    4000
)

print("Balanced Counts")
print(len(enzyme_records))
print(len(non_records))


# =========================
# CLEANING
# =========================

valid_aa = set("ACDEFGHIKLMNPQRSTVWY")

rows = []

for record in enzyme_records:

    seq = str(record.seq)

    if len(seq) < 50:
        continue

    if not set(seq).issubset(valid_aa):
        continue

    rows.append({
        "id": record.id,
        "sequence": seq,
        "label": 1
    })

for record in non_records:

    seq = str(record.seq)

    if len(seq) < 50:
        continue

    if not set(seq).issubset(valid_aa):
        continue

    rows.append({
        "id": record.id,
        "sequence": seq,
        "label": 0
    })


df = pd.DataFrame(rows)

# Shuffle dataset

df = df.sample(
    frac=1,
    random_state=42
)

print(df["label"].value_counts())

df.to_csv(
    "data/processed/proteins.csv",
    index=False
)

# from Bio import SeqIO
# import pandas as pd

# enzyme_file = "data/raw/uniprotkb_enzyme_protein.fasta"
# non_file = "data/raw/uniprotkb_non_enzyme_protein.fasta"

# enzyme_records = list(SeqIO.parse(enzyme_file, "fasta"))
# non_records = list(SeqIO.parse(non_file, "fasta"))

# valid_aa = set("ACDEFGHIKLMNPQRSTVWY")

# rows = []

# def extract_name(description):
#     return description.split(" OS=")[0]

# # for enzyme 1
# for record in enzyme_records:
#     seq = str(record.seq)

#     if len(seq) < 50:
#         continue

#     if not set(seq).issubset(valid_aa):
#         continue

#     rows.append({
#         "id": extract_name(record.description),
#         "sequence": seq,
#         "label": 1
#     })
# # for non-enzyme 0
# for record in non_records:
#     seq = str(record.seq)

#     if len(seq) < 50:
#         continue

#     if not set(seq).issubset(valid_aa):
#         continue

#     rows.append({
#         "id": extract_name(record.description),
#         "sequence": seq,
#         "label": 0
#     })


# df = pd.DataFrame(rows)

# print(df.head())
# print(df.shape)


# df.to_csv(
#     "data/processed/proteins.csv",
#     index=False
# )