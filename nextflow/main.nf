workflow {

    preprocess()
    validate()
    embeddings()
    train()
    evaluate()
}

process preprocess {

    output:
    path "data/processed/proteins.csv"

    script:
    """
    python src/preprocessing/preprocess.py
    """
}

process validate {

    script:
    """
    python src/validation/validate.py
    """
}

process embeddings {

    script:
    """
    python src/embeddings/generate_embeddings.py
    """
}

process train {

    script:
    """
    python src/training/train.py
    """
}

process evaluate {

    script:
    """
    python src/evaluation/evaluate.py
    """
}