import torch
import esm
import joblib
import numpy as np


model = joblib.load("models/enzyme_classifier.pkl")

esm_model, alphabet = esm.pretrained.esm2_t6_8M_UR50D()

batch_converter = alphabet.get_batch_converter()


def predict(sequence):

    data = [("protein", sequence)]

    batch_labels, batch_strs, batch_tokens = batch_converter(data)

    with torch.no_grad():
        results = esm_model(batch_tokens)

    embedding = results["representations"][6]

    protein_embedding = embedding.mean(1).squeeze().numpy()

    pred = model.predict([protein_embedding])[0]

    probability = model.predict_proba([protein_embedding]).max()

    label = "enzyme" if pred == 1 else "non-enzyme"

    return {
        "prediction": label,
        "confidence": float(probability)
    }


sequence = "MKWVTFISLLFLFSSAYS"

result = predict(sequence)

print(result)