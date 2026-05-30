FROM continuumio/miniconda3

WORKDIR /app

COPY environment.yml .

RUN conda env create -f environment.yml

SHELL ["conda", "run", "-n", "protein-ai", "/bin/bash", "-c"]

COPY . .

CMD ["conda", "run", "-n", "protein-ai", "python", "src/training/train.py"]