# Protein AI Pipeline

## Objective

Train an AI model to classify proteins as:
- Enzyme
- Non-enzyme

Using:
- Protein FASTA sequences
- ESM protein embeddings
- Machine learning

---

## Dataset

Input FASTA files:

```text
data/raw/
├── enzyme.fasta
└── non_enzyme.fasta
````

---

## Pipeline

```text
FASTA
  ↓
Preprocessing
  ↓
Validation
  ↓
Protein Embeddings
  ↓
Model Training
  ↓
Evaluation
  ↓
Inference
```

---

## Setup

```bash
conda env create -f environment.yml
conda activate protein-ai
```

---

## Run Pipeline

### Step 1

```bash
python src/preprocessing/preprocess.py
```

### Step 2

```bash
python src/validation/validate.py
```

### Step 3

```bash
python src/embeddings/generate_embeddings.py
```

### Step 4

```bash
python src/training/train.py
```

### Step 5

```bash
python src/evaluation/evaluate.py
```

---

## Output

* Trained model
* Embeddings
* Evaluation metrics
* Prediction API