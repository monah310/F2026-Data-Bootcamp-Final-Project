# Predicting Senate votes in the Sara Duterte impeachment trial

This is my final project for the NYU data science bootcamp. On 17 December 2026 the Philippine Senate convicted Vice President Sara Duterte, 15 votes to 4 with one abstention. I want to know whether a senator's vote can be predicted from their political bloc alone, or whether their electoral exposure adds anything. The short answer so far: the bloc explains the votes, and electoral exposure adds nothing.

The paper is in `reports/paper_draft.md`.

## Repository layout

```
data/
  raw/          tables I transcribed (verdict, roll calls, surveys, 2025 results), with
                sources in SOURCES.md
  processed/    files notebook 01 writes: senator_table.csv and model_b.csv
notebooks/
  01_eda.ipynb        builds the datasets and explores them
  02_modeling.ipynb   scikit-learn models: logistic regression of the votes with leave-one-out
                      cross-validation, verdict probability, robustness checks, survey model
src/
  data.py       senator roster and the code that builds the senator and survey tables
reports/
  paper_draft.md, figures/
```

## How to run it

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/01_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_modeling.ipynb
```

Both notebooks run from the files in `data/raw/` and need no internet connection.

## Data

All sources are listed in `data/raw/SOURCES.md`. The survey and election tables were typed in from the published PDFs and should be checked against them.
