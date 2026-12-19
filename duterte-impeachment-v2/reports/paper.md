# Bloc, ballots and the bench: explaining Senate votes in the Sara Duterte impeachment

*Draft, 18 Dec 2026.*

## 1. Introduction

On 17 December 2026 the Philippine Senate, sitting as an impeachment court, convicted Vice President Sara Duterte on Article II (unexplained wealth and SALN disclosures) by 15 votes to 4, with one abstention. Four of the 24 senators were excluded from the voting base, so conviction needed 14 of 20. Senators in an impeachment trial are judges, but they are also politicians who face voters. This project asks whether electoral incentives shaped their votes once bloc loyalty is accounted for: can a senator's vote be predicted from their bloc alone, or does their electoral exposure add anything?

Because the verdict was known when the project began, this is a retrospective test, not a forecast. To keep it honest, every senator-level feature was coded from evidence dated before the trial opened on 6 July 2026 and fixed before any model was fit.

**Summary of findings.** The pre-trial bloc explains the votes: all 13 senators in the June 2026 majority voted to convict, and 5 of the 7 minority senators who voted did not. A survey-based electoral exposure index does not improve on bloc alone. The two minority senators who convicted, Pia Cayetano and Mark Villar, are not explained by electoral exposure.

## 2. Data

**Senator table (n = 24, 20 counted).** Verdict votes from news coverage of the roll call (PEP, Inquirer, Manila Times). Bloc: membership in the majority or minority after the 17 June 2026 leadership vote that made Win Gatchalian Senate President (Manila Bulletin, Inquirer, Philstar, Daily Tribune). Earlier roll calls: the August 2025 vote to archive the first articles (19-4-1) and the May 2026 leadership vote.

**Electoral exposure.** Eligibility to run in 2028 (term ends 2028 and not term-limited); whether Pulse Asia named the senator on its July 2026 list of 2028 presidential or vice-presidential choices; and whether the senator ranked in the top 12 of Pulse Asia's July 2026 survey of 2028 Senate preferences. The index E adds the three (0 to 3).

**Surveys.** Pulse Asia (20-24 April 2025, n = 2,400, 64 candidates) and SWS (11-15 April 2025, n = 1,800, top 36 candidates) pre-election Senate preferences, and the official 2025 tally, for model B. National and regional opinion on the case from SWS (June 2026) and Pulse Asia (September 2026) as context. Neither pollster reports trust, approval or stance on the impeachment by individual senator.

All tables were transcribed from published sources listed in `data/raw/SOURCES.md`.

## 3. Methods

**Model C (senator votes).** Logistic regression (scikit-learn, L2, C = 1.0) with the target convict = 1 and acquit or abstain = 0. Two nested specifications: C1 bloc only; C2 bloc + E. Each model is evaluated by leave-one-out cross-validation over the 20 counted senators, using log loss as the primary metric and accuracy and a confusion matrix as secondary ones, against a baseline that predicts conviction for everyone (75% accuracy).

**Overall verdict.** Treating each senator's leave-one-out probability $p_i$ as an independent vote, $\mu = \sum p_i$ and $\sigma^2 = \sum p_i(1 - p_i)$, and $P(X \ge 14) \approx 1 - \Phi((13.5 - \mu)/\sigma)$ with a continuity correction.

**Robustness.** The penalty strength C is varied from 0.1 to 100, and the bloc coding is changed for the one ambiguous senator (Chiz Escudero) and, to size the effect only, for Mark Villar using post-trial information.

**Model B.** Linear regression of 2025 votes on final pre-election survey share, and logistic regression of a top-12 finish, both with leave-one-out CV.

## 4. Results

**Bloc.** Table 1 (notebook 02) compares the models.

| Model | LOO accuracy | LOO log loss |
|---|---|---|
| Everyone convicts | 0.75 | 0.619 |
| C1 bloc only | 0.65 | 0.400 |
| C2 bloc + exposure | 0.70 | 0.443 |

Bloc alone cuts log loss by about a third relative to the baseline. Being in the minority multiplies the odds of convicting by about 0.18. Accuracy at the 0.5 cut-off falls below the baseline at C = 1 because of how leave-one-out works with one binary feature: when a minority senator who acquitted is held out, the remaining minority looks more pro-conviction and the model gives them about 0.60; when a minority senator who convicted is held out, it gives them about 0.48. Every minority vote is therefore called wrong. With a weaker penalty (C ≥ 10) the bloc model reaches 90% accuracy (log loss 0.29), missing only Pia Cayetano and Mark Villar.

**Electoral exposure.** Adding E raises log loss at every penalty tried, and its coefficient is negative (odds ratio 0.78 per point), the opposite of the hypothesis. Within the minority, the most exposed senator (Robin Padilla, E = 3) voted to acquit, while the two defectors had E = 0 and E = 2.

**Overall verdict.** Every model puts the expected number of convict votes near the actual 15 (μ between 15.0 and 15.2), with 15 inside the 90% range and P(at least 14) between 0.78 and 0.84. The everyone-convicts baseline does as well on this measure, so matching the tally is necessary but not informative.

**Robustness.** Coding Escudero as minority worsens bloc-only log loss (0.40 to 0.44); recoding Mark Villar as majority with post-trial information improves it (0.40 to 0.35). Neither change lets E beat bloc alone.

**Model B.** The final Pulse Asia survey explains most of the variation in 2025 votes (in-sample $R^2$ = 0.86; leave-one-out mean absolute error 1.9 million votes; top-12 accuracy 0.84). SWS does less well ($R^2$ = 0.67; error 2.7 million votes; top-12 accuracy 0.78). Each survey's top 12 contains 8 of the 12 winners. Bam Aquino and Kiko Pangilinan finished far above their survey share.

## 5. Conclusion and next steps

The evidence favours alliance over electoral incentive: the June 2026 majority voted as one, and the minority's two defections are not explained by electoral exposure.

Limits: 20 votes, two of which drive most of the variation; a hindsight design; national surveys with no senator-level stance; transcribed tables that should be checked against the original PDFs.

Next steps: measure the pressure each senator faced in news coverage before the vote and test whether it explains the two defections; add the recorded procedural votes from the Senate journal as extra labeled votes per senator, and apply the same frozen pipeline to the next roll call.

## Sources

See `data/raw/SOURCES.md` for every table and URL.
