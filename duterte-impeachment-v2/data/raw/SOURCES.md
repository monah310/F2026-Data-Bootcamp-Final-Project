# Raw data sources

Every file in this folder is a transcription of a published table. **How they were made:** this
environment's network blocks direct downloads from pulseasia.ph and sws.org.ph, so each table was
read through a web-fetch tool that converts the PDF or page to text, then typed into CSV. Spot-check
every number you rely on against the PDF before the final submission (see "Verify" column).
Retrieved 18 Dec 2026.

| File | What it is | Official source | Verify |
|---|---|---|---|
| `pulseasia_2025-04_senate_preference.csv` | Pulse Asia *Pulso ng Bayan* pre-electoral survey, fieldwork 20-24 Apr 2025, n = 2,400 adults, ±2% (95%). Senatorial voting preference, 64 candidates, base: valid responses. Released 5 May 2025. | https://pulseasia.ph/wp-content/uploads/2025/05/MR1-PB-April-2025-MR-on-the-May-2025-Elections.pdf (general report: https://pulseasia.ph/wp-content/uploads/2025/05/PB-April-2025-General-Report.pdf) | yes |
| (not saved, available) | Pulse Asia *Ulat ng Bayan* 23-29 Mar 2025, n = 2,400. Same 64 candidates. Released 11 Apr 2025. | https://pulseasia.ph/wp-content/uploads/2025/04/UB2025-1-MR-on-the-May-2025-Elections-final.pdf | - |
| `sws_2025-04_senate_preference.csv` | SWS survey for Stratbase Consultancy, fieldwork 11-15 Apr 2025, n = 1,800 registered voters, ±2.31%. Top 36 of 64 candidates transcribed (rest are 2% or below). Released 21 Apr 2025. | https://www.sws.org.ph/downloads/media_release/pr20250421%20-%20SWS%20confirms%20Apr%202025%20survey%20item%20for%20Stratbase%20on%20voter%20preference%20for%20Senators%20(media%20release).pdf | yes |
| `comelec_2025_senate_results.csv` | 2025 Senate election, National Board of Canvassers tally of 175 certificates of canvass, all 66 candidates. | Reported by Philstar, 16 May 2025: https://www.philstar.com/headlines/2025/05/16/2443547/list-final-senatorial-ranking-2025-elections/amp/ . **Replace with COMELEC's own certificate when the team can reach comelec.gov.ph.** | yes |
| `pulseasia_2026-07_senate2028_preference.csv` | Pulse Asia *Ulat ng Bayan*, fieldwork 28 Jun-3 Jul and 6 Jul 2026, n = 2,400, ±2%. 2028 senatorial preference (top 28 of 53 names kept). Released 22 Jul 2026. Fieldwork ends on the trial's first day, so it counts as pre-trial. | https://pulseasia.ph/wp-content/uploads/2026/07/MR2-UB2026-2-MR-on-the-May-2028-Elections-Final.pdf | yes |
| `pulseasia_2026-07_president2028_longlist.csv`, `..._vicepresident2028_longlist.csv` | Same survey: names Pulse Asia printed on its 2028 presidential and vice-presidential lists (write-ins dropped). | same as above | yes |
| `national_impeachment_opinion_2026.csv` | National and regional opinion on the case. **No release reports anything by individual senator.** | SWS 2Q 2026: https://sws.org.ph/wp-content/uploads/2026/07/pr20260723-SWR2026-II-Impeachment-case-vs-VP-Sara-Duterte-media-release.pdf ; Pulse Asia Sep 2026: https://pulseasia.ph/wp-content/uploads/2026/10/MR2-UB2026-3-MR-on-the-Vice-Presidents-Impeachment-Trial-Final.pdf | yes |
| `verdict_2026-12-17.csv` | Verdict on Article II, 15 convict / 4 acquit / 1 abstain / 4 not counted; threshold 14 of 20. | PEP, 17 Dec 2026: https://pep.ph/news/local/senate-convicts-sara-duterte-in-impeachment-vote-a712-20261217-bsc . Matches the plan's sources (Inquirer, Manila Times; Manila Times could not be re-read here because of a fetch limit). | cross-check with the Senate journal |
| `rollcall_2025-08-06_archive.csv` | Vote to archive the first (2025) articles, 19-4-1. | Vera Files: https://verafiles.org/articles/19-senators-vote-to-save-sara | Senate journal |
| `rollcall_2026-05-11_senate_president.csv` | Leadership vote electing Alan Peter Cayetano, 13-9-2. The source's lists swap Sotto and Cayetano; corrected here. | Manila Bulletin: https://mb.com.ph/2026/05/11/sotto-out-cayetano-in-alan-cayetano-is-new-senate-leader | Senate journal |
| `rollcall_2026-06-17_senate_president.csv` | Leadership vote electing Win Gatchalian (13 votes) and the resulting majority/minority. **Basis of the frozen bloc coding.** | MB: https://mb.com.ph/2026/06/17/gatchalian-formally-ascends-as-senate-president-sotto-elected-as-sp-pro-tempore ; Inquirer: https://newsinfo.inquirer.net/2248388/senate-row-ends-gatchalian-takes-helm-cayetano-yields ; Philstar: https://www.philstar.com/business/motoring/2026/06/18/2535995/cayetano-bloc-accepts-new-senate-leadership ; Tribune: https://tribune.net.ph/2026/06/17/win-voted-sp-deadlock-ends-cayetano-concedes ; Inquirer 8 Oct 2026 (minority list): https://newsinfo.inquirer.net/2319833/mark-villar-joins-senate-majority-bloc | Senate journal |
| `rollcall_2026-09-23_threshold.csv` | During-trial vote to base the 2/3 on senators able to take part, 13-1, minority boycott. **Not used for bloc coding** (after the trial began). | GMA: https://www.gmanetwork.com/news/topstories/nation/1003424/list-how-senator-judges-voted-on-lowering-threshold-to-convict-sara-duterte/story/ ; Tribune: https://tribune.net.ph/2026/09/23/mark-villar-breaks-with-minority-on-sara-conviction-threshold-imee-cites-pressure | Senate journal |

Other context used: Philstar 9 Jul 2025 projected blocs ("Dutert7": Go, Padilla, Marcoleta, Imee Marcos,
Mark Villar, Camille Villar): https://www.philstar.com/headlines/2025/07/09/2456752/majority-or-minority-projected-senate-blocs-committee-alignments-and-why-they-matter/amp/ ;
Daily Tribune trial timeline, 16 Dec 2026: https://tribune.net.ph/2026/12/16/a-brief-overview-of-vp-sara-dutertes-trial-senators-set-to-vote-on-the-final-verdict

## What Pulse Asia and SWS do and do not give (task 1)

- **Candidate-level vote preference (2025 Senate race):** yes, both. Usable for model B.
- **Senator-level popularity for 2028:** yes, Pulse Asia July 2026 (2028 Senate list covers the 8 sitting
  senators eligible to run in 2028; presidential and VP lists name 7 sitting senators). Used for the
  electoral exposure index.
- **Senator-level performance or trust ratings:** no. Pulse Asia rates only the President and Vice-President
  (plus top officials); SWS net satisfaction covers the VP, Senate President, Speaker and Chief Justice.
- **Senator-level public stance on the impeachment:** no. Both releases report national, area and class
  results only. Pulse Asia's fairness item asks about senator-judges as a group.
