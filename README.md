diff --git a/README.md b/README.md
index ae8cbb1..2abf35a 100644
--- a/README.md
+++ b/README.md
@@ -1,36 +1,36 @@
 # Predicting Senate votes in the Sara Duterte impeachment trial
 
-On 17 December 2026 the Philippine Senate convicted Vice President Sara Duterte, 15 votes to 4 with one abstention. We want to know whether a senator's vote can be predicted from their political bloc alone, or whether their electoral exposure adds anything. 
+On 17 December 2026 the Philippine Senate convicted Vice President Sara Duterte, 15 votes to 4 with one abstention. We ask whether a senator's vote can be predicted from political bloc alone, or whether electoral exposure adds anything. The answer, in short: bloc predicts the vote, and exposure does not.
 
-The paper is in `reports/paper.md`.
+**Paper:** [`duterte-impeachment-v2/reports/paper.md`](duterte-impeachment-v2/reports/paper.md)
 
 ## Repository layout
 
+The analysis lives in `duterte-impeachment-v2/`. Everything below is relative to that folder.
+
 ```
-data/
-  raw/          tables I transcribed (verdict, roll calls, surveys, 2025 results), with
-                sources in SOURCES.md
-  processed/    files notebook 01 writes: senator_table.csv and model_b.csv
-notebooks/
-  01_eda.ipynb        builds the datasets and explores them
-  02_modeling.ipynb   scikit-learn models: logistic regression of the votes with leave-one-out
-                      cross-validation, verdict probability, robustness checks, survey model
-src/
-  data.py       senator roster and the code that builds the senator and survey tables
-reports/
-  paper_draft.md, figures/
+duterte-impeachment-v2/
+  data/raw/        hand-transcribed tables (verdict, roll calls, surveys, 2025 results), sourced in SOURCES.md
+  data/processed/  senator_table.csv and model_b.csv, written by notebook 01
+  notebooks/
+    01_eda.ipynb        builds the datasets and explores them
+    02_modeling.ipynb   logistic regression with leave-one-out CV, verdict probability, robustness checks, model B
+  src/data.py      senator roster and code that builds the senator and survey tables
+  reports/         paper.md and figures/
+  requirements.txt
 ```
 
 ## How to run it
 
 ```bash
+cd duterte-impeachment-v2
 pip install -r requirements.txt
 jupyter nbconvert --to notebook --execute --inplace notebooks/01_eda.ipynb
 jupyter nbconvert --to notebook --execute --inplace notebooks/02_modeling.ipynb
 ```
 
-Both notebooks run from the files in `data/raw/` and need no internet connection.
+Both notebooks read from `data/raw/` and need no internet connection. Run `01_eda` first, because `02_modeling` reads the processed files it writes.
 
 ## Data
 
-All sources are listed in `data/raw/SOURCES.md`. The survey and election tables were typed in from the published PDFs and should be checked against them.
+All sources are listed in `duterte-impeachment-v2/data/raw/SOURCES.md`. The survey and election tables were transcribed from published PDFs and still need to be checked against the originals before submission.
diff --git a/duterte-impeachment-v2/README.md b/duterte-impeachment-v2/README.md
new file mode 100644
index 0000000..ee5307a
--- /dev/null
+++ b/duterte-impeachment-v2/README.md
@@ -0,0 +1,20 @@
+# Analysis: Senate votes in the Sara Duterte impeachment
+
+Run from this folder. See the root README for the repository overview.
+
+## Run order
+
+1. `notebooks/01_eda.ipynb`: builds `data/processed/senator_table.csv` and `model_b.csv`.
+2. `notebooks/02_modeling.ipynb`: fits the vote models (C1 bloc only, C2 bloc + exposure), the verdict probability, robustness checks, and model B.
+
+## Decisions fixed before modeling
+
+- **Bloc:** majority or minority after the 17 June 2026 leadership vote. Later information is used only in the robustness check.
+- **Electoral exposure E (0 to 3):** one point each for eligibility to run in 2028, appearing on Pulse Asia's July 2026 presidential or VP list, and a top-12 finish in its July 2026 Senate preference survey.
+- **Counted votes:** the 20 senators who voted under the 14-vote threshold. Abstention counts as not convict.
+- **Model:** logistic regression, L2 penalty, C = 1.0, leave-one-out CV, log loss as the main metric.
+- **Data source change:** the original plan used social-media sentiment. Surveys replaced it because post data could not be collected before the deadline (platform API access was not granted in time). See paper section 2.
+
+## Limitations
+
+See paper section 6. The most important: 20 observations, the design is retrospective, and the survey data are hand-transcribed and not yet checked against the PDFs.
