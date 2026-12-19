# Bloc or Ballot Box? Predicting the Senate Vote in the Sara Duterte Impeachment

**Isla Laxa, Mona Hong, and Salvador Lacuna**
F2026 Data Bootcamp, Final Project · December 2026

---

## Abstract

A senator's political bloc predicts how they voted on Sara Duterte's impeachment; their electoral exposure does not. On 17 December 2026 the Senate convicted the Vice President on Article II, 15 to 4 with 1 abstention, against a threshold of 14 of 20 counted senators. We ask whether each senator's vote can be predicted from bloc membership alone (majority or minority after the 17 June 2026 leadership vote), or whether dependence on voters in 2028, measured by a 0 to 3 exposure index, adds information. Using L2-penalised logistic regression and leave-one-out cross-validation over the 20 counted senators, the bloc-only model cuts log loss from 0.619 (everyone-convicts baseline) to 0.400. Adding exposure raises log loss to 0.443, and its estimated effect runs opposite to the hypothesis (odds ratio 0.78 per point). Two minority senators who voted to convict, Pia Cayetano and Mark Villar, remain unexplained. Because the verdict was known before the design was fixed, this is a retrospective test, not a forecast.

## 1. Introduction

In an impeachment trial, senators are formally judges but remain politicians who face voters. On 17 December 2026 the Philippine Senate, sitting as an impeachment court, convicted Vice President Sara Duterte on Article II (unexplained wealth and SALN disclosures), 15 votes to 4 with 1 abstention (PEP, 2026; Daily Tribune, 2026a). Under the Senate's September 2026 ruling, upheld by the Supreme Court on 9 December 2026, the two-thirds requirement was computed over senator-judges present and able to vote. With four senators outside the voting base, conviction needed 14 of 20 (GMA News, 2026a; Inquirer, 2026a).

The trial opened on four articles of impeachment; three were withdrawn in November, leaving Article II as the only article put to a vote (Davao Today, 2026). This paper asks one question: can a senator's vote be predicted from political bloc alone, or does electoral exposure, meaning dependence on voters in 2028, add predictive power?

- **Data.** 24 senators, of whom 20 were counted in the vote.
- **Task.** Binary classification of each counted senator's vote: convict (1) versus acquit or abstain (0). Abstention is grouped with acquittal because, against a fixed vote threshold, it has the same effect on the outcome.
- **Finding.** Bloc explains the votes. All 13 senators in the June 2026 majority voted to convict, and 5 of the 7 counted minority senators did not. Electoral exposure adds nothing, and its estimated effect points the wrong way. The two minority senators who convicted, Pia Cayetano and Mark Villar, stay unexplained.

The verdict was known before the project began, so this is a retrospective test, not a forecast. To limit hindsight bias, every senator-level feature was coded from evidence dated before the trial opened on 6 July 2026 and was fixed before any model was fit.

## 2. Data

All tables were transcribed by hand from published sources, listed in [`data/raw/SOURCES.md`](../data/raw/SOURCES.md). Every senator-level feature uses evidence dated before 6 July 2026.

| Dataset | Source | Date | Role in the paper |
|---|---|---|---|
| Verdict roll call | News coverage of the roll call | 17 Dec 2026 | Target variable |
| Bloc (majority/minority) | Leadership vote electing Win Gatchalian Senate President; 13 majority, 11 minority | 17 Jun 2026 | Model feature |
| Electoral exposure index E (0 to 3) | Term records; Pulse Asia 2028 surveys | Jul 2026 | Model feature |
| Earlier roll calls | Archiving vote (19-4-1), leadership vote, threshold vote | Aug 2025, May 2026, Sep 2026 | EDA only |
| 2025 Senate surveys vs. results | Pulse Asia (64 candidates), SWS (top 36), official count | Apr to May 2025 | Model B check |
| Public opinion on the case | SWS; Pulse Asia | Jun 2026; Sep 2026 | Context only |

**Exposure index.** E adds one point for each of:

1. eligible to run for the Senate in 2028, meaning the term ends in 2028 and the senator is not term-limited;
2. appearing on Pulse Asia's July 2026 list of 2028 presidential or vice-presidential choices;
3. ranking in the top 12 of Pulse Asia's July 2026 survey of 2028 Senate preferences.

**Who is counted.** The 13 majority senators plus 7 minority senators make up the 20 counted votes. All four senators outside the voting base were minority members. Jinggoy Estrada and Rodante Marcoleta were detained on plunder charges, Ronald "Bato" dela Rosa had not appeared while facing an International Criminal Court arrest warrant, and Loren Legarda was on extended medical leave abroad (Gulf News, 2026; Asia News Network, 2026). The counted minority is therefore 7 of its 11 members.

| Bloc (17 Jun 2026) | Guilty | Not guilty | Abstained | Excluded from vote |
|---|---|---|---|---|
| Majority (13) | 13 | 0 | 0 | 0 |
| Minority (11) | 2 (Pia Cayetano, Mark Villar) | 4 (Bong Go, Imee Marcos, Robin Padilla, Camille Villar) | 1 (Alan Peter Cayetano) | 4 (Estrada, Marcoleta, dela Rosa, Legarda) |

*Source: roll call as reported by GMA News (2026b) and Cebu Daily News (2026); bloc membership from Manila Bulletin (2026).*

**Why surveys replace social-media posts.** Our first design measured electoral success with social-media sentiment. Facebook is the most-used social media platform among Filipino users (DataReportal, 2026), so we looked first at Meta's Content Library. Access to it requires approval from an academic or research institution, which the team could not obtain before the deadline. Pollster releases measure the same electoral question from probability samples, so they replace post sentiment for model B and the exposure index. The cost is that neither pollster reports opinion on individual senators, so the post-level measure of public pressure is missing from the models (section 6).

**Why opinion is context only.** Neither pollster reports opinion on the impeachment by senator or constituency, so opinion cannot be matched to individual votes. Regional splits still matter: in Mindanao about 70% said the allegations were not true.

![Figure 1](figures/eda_bloc_vote.png)

*Figure 1. Verdict by June 2026 bloc, 20 counted senators. All 13 majority senators convicted; 2 of 7 counted minority senators did.*

![Figure 2](figures/eda_exposure.png)

*Figure 2. Votes by electoral exposure index E within each bloc.*

![Figure 3](figures/eda_opinion_by_area.png)

*Figure 3. Public opinion on the allegations by area. Mindanao stands out, with about 70% saying the allegations are not true.*

## 3. Models and Methods

All models are fit in scikit-learn ([`notebooks/02_modeling.ipynb`](../notebooks/02_modeling.ipynb)); the pipeline uses only pandas, numpy, matplotlib and scikit-learn.

**Vote models (model C).** Logistic regression with an L2 penalty and C = 1.0, fixed in advance as the primary specification. C1 uses bloc only; C2 uses bloc plus exposure E. The penalty is not optional here: all 13 majority senators convicted, so bloc perfectly separates part of the data and an unpenalised fit would push the bloc coefficient toward infinity.

**Validation.** With 20 observations a train/test split is not viable, so we use leave-one-out cross-validation (LOO): each senator is predicted by a model fit on the other 19. The primary metric is log loss, which rewards well-calibrated probabilities; accuracy and a confusion matrix are secondary.

**Baseline.** Predict convict for everyone. This is 75% accurate (15 of 20); its LOO log loss is 0.619.

**Overall verdict.** Each senator's LOO probability $p_i$ is treated as an independent vote. The chance of 14 or more convict votes is computed with a normal approximation and continuity correction:

$$
\mu = \sum_i p_i, \qquad \sigma^2 = \sum_i p_i(1 - p_i), \qquad P(X \ge 14) \approx 1 - \Phi\left(\frac{13.5 - \mu}{\sigma}\right)
$$

**Robustness checks.**

1. The penalty C is varied from 0.1 to 100. These are sensitivity checks, not tuning: C = 1.0 remains the reported specification.
2. The bloc coding is changed for Chiz Escudero, the one ambiguous senator, and for Mark Villar, using information from after the trial began. This breaks the pre-trial rule on purpose, only to show how much the result depends on coding.

**Model B, survey check.** The exposure index relies on polls, so we test whether Pulse Asia and SWS polls predicted the 2025 Senate election: a linear regression of 2025 votes on final pre-election survey share, and a logistic regression of a top-12 finish, both with LOO.

## 4. Results

Bloc alone gives the best-calibrated predictions; adding exposure makes them worse.

| Model | LOO log loss (lower is better) | LOO accuracy |
|---|---|---|
| Everyone convicts (baseline) | 0.619 | 0.75 |
| C1: bloc only | **0.400** | 0.65 |
| C2: bloc + exposure | 0.443 | 0.70 |

### 4.1 Bloc predicts the vote

C1 cuts log loss by about a third relative to the baseline (0.619 to 0.400). Being in the minority multiplies the odds of voting to convict by about 0.18 under the C = 1.0 penalty. The true gap is larger: in the raw data, 13 of 13 majority senators convicted against 2 of 7 counted minority senators, and the penalty shrinks the estimate.

### 4.2 Why C1's accuracy is below the baseline

C1's 0.65 accuracy is an artefact of leave-one-out on a tiny group, not a sign that bloc is uninformative. With one binary feature, the model's prediction for a held-out minority senator depends on how the other six minority senators voted:

- Holding out a minority senator who acquitted or abstained leaves the remaining minority looking more pro-conviction, and the penalised model gives the held-out senator about 0.60. That is above 0.5, so they are misclassified as convict.
- Holding out one of the two who convicted leaves the remaining minority looking less pro-conviction, and the model gives about 0.48. That is below 0.5, so they are misclassified as acquit.

All seven minority votes land on the wrong side of 0.5, while all 13 majority votes are right: 13 of 20, or 0.65. Log loss is not fooled in the same way, because 0.60 and 0.48 are only mildly wrong probabilities. With a weaker penalty (C ≥ 10) the bloc model reaches 90% accuracy and log loss of about 0.29, missing only Cayetano and Villar.

![Figure 4](figures/model_confusion.png)

*Figure 4. Leave-one-out confusion matrices at a 0.5 threshold. C1 misclassifies all seven minority votes; C2 recovers one (Pia Cayetano).*

### 4.3 Exposure does not help

Adding E raises log loss at every penalty tried. Its odds ratio is 0.78 per point, meaning more exposed senators were slightly less likely to convict, the opposite of the hypothesis. Within the minority, the most exposed senator, Robin Padilla (E = 3), voted to acquit, while the two who convicted had E = 0 and E = 2.

C2's higher accuracy (0.70 versus 0.65) comes from a single senator: Pia Cayetano, whose LOO probability rises from 0.48 to 0.52. That gain rests on the wrong-sign coefficient: she has E = 0, and the model has learned that low exposure means more conviction. The same logic pushes Imee Marcos and Camille Villar (both E = 0, both acquitted) from 0.60 to 0.71, and pulls Raffy Tulfo (E = 3, majority, convicted) from 0.86 to 0.72. Those losses outweigh the one gain, which is why log loss gets worse.

### 4.4 Overall verdict

Every model expects about 15 convict votes (15.0 to 15.2), with 15 inside the 90% interval and a probability of at least 14 votes between 0.78 and 0.84. The everyone-convicts baseline does just as well on this measure. Matching the tally therefore shows the models are internally consistent; it is not evidence that bloc or exposure adds anything at the aggregate level.

![Figure 5](figures/model_verdict_distribution.png)

*Figure 5. Normal approximation to the convict-vote count under C1, with the 14-vote threshold and the actual 15.*

### 4.5 Robustness

| Change | C1 log loss | Does exposure then beat bloc alone? |
|---|---|---|
| Primary coding | 0.40 | No |
| Escudero coded as minority | 0.44 | No |
| Villar coded as majority (post-trial information) | 0.35 | No |

The penalty sweep (C from 0.1 to 100) does not reverse the ranking of C1 over C2 at any value.

### 4.6 Model B: do polls predict elections?

Pulse Asia's final 2025 survey explains most of the 2025 Senate result: $R^2 = 0.86$, LOO error of 1.9 million votes, top-12 accuracy 0.84. SWS does less well: $R^2 = 0.67$, LOO error of 2.7 million votes, top-12 accuracy 0.78. Each survey's top 12 contained 8 of the 12 winners. Both surveys missed the same four winners, Bam Aquino, Kiko Pangilinan, Rodante Marcoleta and Imee Marcos, and both put Ben Tulfo, Bong Revilla and Abby Binay in a top 12 they did not reach (Philstar, 2025). Aquino and Pangilinan were the largest surprises, finishing 2nd and 5th.

The top-12 accuracies need a baseline. Predicting "loses" for every candidate scores 52 of 64 (0.81) on the Pulse Asia list and 24 of 36 (0.67) on the SWS list. Pulse Asia's 0.84 is only slightly above its no-skill rate; vote share ($R^2$) is the stronger evidence that polls track results.

![Figure 6](figures/eda_survey_vs_result.png)

*Figure 6. Final Pulse Asia survey share (20 to 24 April 2025) against official 2025 votes; each dot is one candidate, winners labelled.*

## 5. Discussion

The evidence favours alliance over electoral incentive: senators voted with the coalition they had joined in June, not in line with how much they would need voters in 2028.

**The majority acted as a bloc.** All 13 majority senators convicted. The June 2026 leadership vote, held before the trial opened, sorted the chamber almost exactly as the verdict later did. One reading is that the leadership contest was itself partly a contest over the trial, so bloc membership already recorded each senator's position. If so, bloc is less a cause of the vote than an earlier measurement of the same alignment. Our design cannot separate these readings, but either way the vote was predictable months in advance from public information.

**Exposure points the wrong way.** If senators facing 2028 voters were swayed by public opinion, the direction should depend on which voters matter. National opinion on the case was split, and Mindanao, a Duterte stronghold, leaned heavily toward the Vice President. A senator with national ambitions might gain from either side, so a single exposure score that assumes one direction may be the wrong measure. The negative odds ratio fits a story where the most exposed minority senators, such as Robin Padilla, were also closest to the Duterte base. With 7 counted minority senators, this is a hypothesis, not a finding.

**The two exceptions.** Pia Cayetano and Mark Villar are the only votes that bloc misses, and exposure does not explain them (E = 0 and E = 2). Villar's break with the minority came during the trial: reporting dates it to September 2026, and he formally joined the majority in October (Daily Tribune, 2026b; Inquirer, 2026b). That is why the bloc coding uses the June vote and nothing later. Recoding him as majority improves C1 (log loss 0.40 to 0.35), but doing so uses information that a forecaster in July would not have had. Villar's case suggests bloc membership is fluid during a long trial, and that a fixed pre-trial snapshot will miss realignments.

The two exceptions differ in how visible they were. Villar's break showed up in a recorded vote: on 23 September 2026 he was the only minority senator to back the lower conviction threshold, which passed 13 to 1 while six minority senators did not take part (Inquirer, 2026c; Philstar Life, 2026). Pia Cayetano was one of those six, so her conviction vote had no such recorded signal. The clearest earlier hint is from 17 June: although she was absent from the special session that elected Gatchalian, Daily Tribune reported that she embraced him that day in a show of reconciliation (Manila Bulletin, 2026; Daily Tribune, 2026c). That gesture predates the trial, so a richer pre-trial coding could have flagged her as uncertain.

**The Escudero coding.** Escudero is ambiguous because he changed sides. He was a member of the Cayetano-led majority, but on 3 June 2026 he broke a three-day deadlock in a way that let the Sotto group retake the Senate (Inquirer, 2026d). As presiding officer of the impeachment court, he ruled on 6 July that conviction needed 16 votes, and on 23 September he was the only vote against lowering it (Daily Tribune, 2026d). He then voted to convict. His record therefore mixes procedural caution with a final vote in line with the majority, which is why recoding him as minority worsens C1.

**What the aggregate prediction does and does not show.** All models, including the naive baseline, expect about 15 convict votes. This is because the baseline already contains the right overall rate. The value of the bloc model lies in identifying which senators convict, not in predicting the total.

**Polls as an input.** Model B supports using Pulse Asia's surveys for the exposure index: they track 2025 vote shares closely ($R^2 = 0.86$). The 2025 surges by Aquino and Pangilinan show that polls can miss late movement, so the survey components of E carry real measurement error.

## 6. Limitations

The central limit is sample size: 20 votes, and two of them carry most of the variation the models try to explain.

- **Small sample:** With 20 observations, one changed vote moves accuracy by 5 points. Coefficient estimates, especially for exposure, are dominated by the penalty and by two or three senators.
- **Hindsight in the design:** Features were coded from pre-trial evidence and frozen before fitting, but the research question and the choice of features were made after the verdict was known. This is a retrospective test, and the results could look better than a true forecast would.
- **Selection into the counted vote:** All four senators outside the voting base were minority members. They were excluded because of detention, an ICC warrant and medical leave, none of which was decided by the trial evidence. But at least Marcoleta and dela Rosa were Duterte-aligned, so the counted minority is likely less pro-acquittal than the full bloc. Their exclusion also lowered the threshold from 16 to 14, so who counted mattered as much as how they voted.
- **Independence assumption:** The verdict calculation treats votes as independent given each senator's probability. Bloc discipline makes votes correlated, so the true spread of possible tallies is likely wider than the 90% interval suggests.
- **Exposure is a crude measure:** E gives equal weight to three binary components and assumes that exposure pushes in one direction. It does not capture which voters a senator depends on (for example, Mindanao versus Metro Manila) or party ties to the Duterte family.
- **No senator-level opinion:** National surveys give no stance for individual senators or their bases, so public pressure enters only as context.
- **Static bloc coding:** Bloc is fixed at 17 June 2026. Villar's mid-trial realignment shows that blocs can shift during a five-month trial.
- **Hand-transcribed data:** All tables were typed in from published sources and still need to be checked against the original Pulse Asia and SWS PDFs.
- **One vote, one article:** The result covers a single roll call on Article II and may not generalise to other articles or other impeachments.

## 7. Conclusion and Next Steps

A senator's June 2026 bloc predicts their impeachment vote; electoral exposure adds nothing and points the wrong way. The majority voted as one, and the minority's two defections are not explained by exposure. Bloc membership, observable before the trial began, was enough to identify most of how the Senate would vote.

**Next steps:**

1. **Measure pressure directly:** Code each senator's coverage in pre-vote news (statements, endorsements, constituency events) and test whether it explains Cayetano and Villar.
2. **Add more labelled votes:** Use the Senate journal's recorded procedural votes during the trial as extra observations per senator, which would ease the small-sample problem.
3. **Track bloc over time:** Replace the single June snapshot with a bloc measure updated at each recorded vote, to capture realignments like Villar's.
4. **Test out of sample:** Run the same frozen pipeline on the next roll call, so that the next test is a true forecast.

## References

- Asia News Network. (2026, September 24). *'2/3' rule revisited: Fewer votes needed to convict Philippine VP Sara Duterte.* https://asianews.network/?p=303388
- Cebu Daily News. (2026, December 17). *Senate convicts VP Sara Duterte over unexplained wealth allegations.* https://cebudailynews.inquirer.net/795064/breaking-senate-convicts-vp-sara-duterte-over-unexplained-wealth-allegations
- Daily Tribune. (2026a, December 16). *A brief overview of VP Sara Duterte's trial: Senators set to vote on the final verdict.* https://tribune.net.ph/2026/12/16/a-brief-overview-of-vp-sara-dutertes-trial-senators-set-to-vote-on-the-final-verdict
- Daily Tribune. (2026b, September 23). *Mark Villar breaks with minority on Sara conviction threshold; Imee cites pressure.* https://tribune.net.ph/2026/09/23/mark-villar-breaks-with-minority-on-sara-conviction-threshold-imee-cites-pressure
- Daily Tribune. (2026c, June 17). *'They have 13': Cayetano allies accept defeat after weeks of leadership showdown vs Gatchalian.* https://tribune.net.ph/2026/06/17/they-have-13-cayetano-allies-accept-defeat-after-weeks-of-leadership-showdown-vs-gatchalian
- Daily Tribune. (2026d, September 23). *Chiz explains 'no' vote on lower conviction for VP.* https://tribune.net.ph/2026/09/23/chiz-explains-no-vote-on-lower-conviction-for-vp
- Davao Today. (2026, December 17). *Senate convicts Sara Duterte, bars her from public office for life.* https://davaotoday.com/headline/senate-convicts-sara-duterte-bars-her-from-public-office-for-life/
- GMA News. (2026a, September 23). *LIST: How senator-judges voted on lowering threshold to convict Sara Duterte.* https://www.gmanetwork.com/news/topstories/nation/1003424/list-how-senator-judges-voted-on-lowering-threshold-to-convict-sara-duterte/story/
- GMA News. (2026b, December 17). *Marcos respects Senate's conviction of Sara Duterte.* https://www.gmanetwork.com/news/topstories/nation/1012995/marcos-respects-senate-s-conviction-of-sara-duterte/story/
- Gulf News. (2026, September). *Sara Duterte impeachment: Why the Senate is fighting over the 16-vote threshold.* https://gulfnews.com/world/asia/philippines/sara-duterte-impeachment-why-the-senate-is-fighting-over-the-16-vote-threshold-1.500684698
- Inquirer. (2026a, December 9). *SC junks Sara Duterte petition on impeachment voting threshold.* https://newsinfo.inquirer.net/2354949/sc-junks-sara-duterte-petition-on-impeachment-voting-threshold
- Inquirer. (2026b, October 8). *Mark Villar joins Senate majority bloc.* https://newsinfo.inquirer.net/2319833/mark-villar-joins-senate-majority-bloc
- Inquirer. (2026c, September 23). *Impeachment court amends threshold ruling to convict Sara Duterte.* https://newsinfo.inquirer.net/2310048/senate-impeachment-court-reduces-conviction-threshold
- Inquirer. (2026d, June 4). *Gatchalian acting Senate prez as Escudero ends deadlock.* https://newsinfo.inquirer.net/?p=2239872
- Manila Bulletin. (2026, June 17). *Gatchalian formally ascends as Senate President; Sotto elected as SP pro tempore.* https://mb.com.ph/2026/06/17/gatchalian-formally-ascends-as-senate-president-sotto-elected-as-sp-pro-tempore
- PEP. (2026, December 17). *Senate convicts Sara Duterte in impeachment vote.* https://pep.ph/news/local/senate-convicts-sara-duterte-in-impeachment-vote-a712-20261217-bsc
- Philstar. (2025, May 16). *List: Final senatorial ranking, 2025 elections.* https://www.philstar.com/headlines/2025/05/16/2443547/list-final-senatorial-ranking-2025-elections/amp/
- Philstar Life. (2026, September 23). *Senate impeachment court lowers voting threshold to convict Sara Duterte.* https://philstarlife.com/news-and-views/605745-senate-impeachment-court-lowers-conviction-threshold-sara-duterte
- Pulse Asia Research. (2025). *Pulso ng Bayan, April 2025: Media release on the May 2025 elections.* https://pulseasia.ph/wp-content/uploads/2025/05/MR1-PB-April-2025-MR-on-the-May-2025-Elections.pdf
- Pulse Asia Research. (2026a). *Ulat ng Bayan, July 2026: Media release on the May 2028 elections.* https://pulseasia.ph/wp-content/uploads/2026/07/MR2-UB2026-2-MR-on-the-May-2028-Elections-Final.pdf
- Pulse Asia Research. (2026b). *Ulat ng Bayan, September 2026: Media release on the Vice President's impeachment trial.* https://pulseasia.ph/wp-content/uploads/2026/10/MR2-UB2026-3-MR-on-the-Vice-Presidents-Impeachment-Trial-Final.pdf
- Social Weather Stations. (2025, April 21). *SWS confirms April 2025 survey item for Stratbase on voter preference for senators.* https://www.sws.org.ph/downloads/media_release/pr20250421%20-%20SWS%20confirms%20Apr%202025%20survey%20item%20for%20Stratbase%20on%20voter%20preference%20for%20Senators%20(media%20release).pdf
- Social Weather Stations. (2026, July 23). *Second Quarter 2026 Social Weather Survey: Impeachment case vs VP Sara Duterte.* https://sws.org.ph/wp-content/uploads/2026/07/pr20260723-SWR2026-II-Impeachment-case-vs-VP-Sara-Duterte-media-release.pdf
- Vera Files. (2025, August 8). *19 senators vote to save Sara.* https://verafiles.org/articles/19-senators-vote-to-save-sara

