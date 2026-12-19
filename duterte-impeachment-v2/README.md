# Analysis: Senate votes in the Sara Duterte impeachment

Run from this folder. See the root README for the repository overview.

## Run order

1. `notebooks/01_eda.ipynb`: builds `data/processed/senator_table.csv` and `model_b.csv`.
2. `notebooks/02_modeling.ipynb`: fits the vote models (C1 bloc only, C2 bloc + exposure), the verdict probability, robustness checks, and model B.

## Decisions fixed before modeling

- **Bloc:** majority or minority after the 17 June 2026 leadership vote. Later information is used only in the robustness check.
- **Electoral exposure E (0 to 3):** one point each for eligibility to run in 2028, appearing on Pulse Asia's July 2026 presidential or VP list, and a top-12 finish in its July 2026 Senate preference survey.
- **Counted votes:** the 20 senators who voted under the 14-vote threshold. Abstention counts as not convict.
- **Model:** logistic regression, L2 penalty, C = 1.0, leave-one-out CV, log loss as the main metric.
- **Data source change:** the original plan used social-media sentiment. Surveys replaced it because post data could not be collected before the deadline (platform API access was not granted in time). See paper section 2.

## Limitations

See paper section 6. The most important: 20 observations, the design is retrospective, and the survey data are hand-transcribed and not yet checked against the PDFs.
