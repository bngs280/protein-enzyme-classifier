import pandas as pd
import torch
import esm
import numpy as np


df = pd.read_csv("data/processed/proteins.csv")
df = df.sample(4000)
# print(df[df["label"] == 1].head(1))
model, alphabet = esm.pretrained.esm2_t6_8M_UR50D()

batch_converter = alphabet.get_batch_converter()

embeddings = []
labels = []

for _, row in df.iterrows():

    sequence = row["sequence"]

    data = [("protein", sequence)]

    batch_labels, batch_strs, batch_tokens = batch_converter(data)

    with torch.no_grad():
        results = model(
            batch_tokens,
            repr_layers=[6],
            return_contacts=False
        )

    embedding = results["representations"][6]
    protein_embedding = embedding.mean(1).squeeze().numpy()

    embeddings.append(protein_embedding)
    labels.append(row["label"])


X = np.array(embeddings)
y = np.array(labels)

np.save("data/embeddings/X.npy", X)
np.save("data/embeddings/y.npy", y)

print(X.shape)
print(y.shape)