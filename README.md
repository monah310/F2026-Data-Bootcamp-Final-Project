# Predicting Senate votes in the Sara Duterte impeachment trial

On 17 December 2026 the Philippine Senate convicted Vice President Sara Duterte, 15 votes to 4 with one abstention. We ask whether a senator's vote can be predicted from political bloc alone, or whether electoral exposure adds anything. The answer, in short: bloc predicts the vote, and exposure does not.

**Paper:** [`duterte-impeachment-v2/reports/paper.md`](duterte-impeachment-v2/reports/paper.md)

## Repository layout

The analysis lives in `duterte-impeachment-v2/`. Everything below is relative to that folder.

```
duterte-impeachment-v2/
  data/raw/        hand-transcribed tables (verdict, roll calls, surveys, 2025 results), sourced in SOURCES.md
  data/processed/  senator_table.csv and model_b.csv, written by notebook 01
  notebooks/
    01_eda.ipynb        builds the datasets and explores them
    02_modeling.ipynb   logistic regression with leave-one-out CV, verdict probability, robustness checks, model B
  src/data.py      senator roster and code that builds the senator and survey tables
  reports/         paper.md and figures/
  requirements.txt
```

## How to run it

```bash
cd duterte-impeachment-v2
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/01_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_modeling.ipynb
```

Both notebooks read from `data/raw/` and need no internet connection. Run `01_eda` first, because `02_modeling` reads the processed files it writes.

## Data

All sources are listed in `duterte-impeachment-v2/data/raw/SOURCES.md`. The survey and election tables were transcribed from published PDFs and still need to be checked against the originals before submission.
