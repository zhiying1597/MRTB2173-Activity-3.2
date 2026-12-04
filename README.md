# CI/CD Pipeline with GitHub Actions for Duplicate Removal

MRTB 2173 – 51 (ODL) Agile Data Science, Practical Activity 3.2.
Prepared by Cheang Zhi Ying (MRT244046) and Soh Run Yu (MRT244062).

## About

This project removes duplicate rows from `data/dataset.csv` (heart disease
dataset, 1,190 rows) and saves the clean file as `data/processed_dataset.csv`
(918 rows, 272 duplicates removed). A pytest test checks the duplicate
removal logic. GitHub Actions runs the tests and the script on every push
to `main`.

## Project structure

```
data/dataset.csv                  raw dataset
data/processed_dataset.csv        output without duplicates (made by CI)
src/remove_duplicates.py          duplicate removal script
tests/test_remove_duplicates.py   pytest tests
notebooks/ci_cd_duplicate.ipynb   Google Colab notebook
requirements.txt                  Python packages
.github/workflows/ci.yml          GitHub Actions pipeline
```

## How to run

```
pip install -r requirements.txt
python src/remove_duplicates.py
pytest -v
```

## CI/CD

The workflow in `.github/workflows/ci.yml` runs on every push and pull
request to `main`. It installs the requirements, runs `pytest`, runs the
script, checks that the processed file has no duplicates, and then commits
the updated `data/processed_dataset.csv` back to the repository.

## Google Colab

Open the notebook in Colab:
https://colab.research.google.com/github/zhiying1597/MRTB2173-Activity-3.2/blob/main/notebooks/ci_cd_duplicate.ipynb
