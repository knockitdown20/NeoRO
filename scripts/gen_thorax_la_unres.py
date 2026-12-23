#!/usr/bin/env python3
"""NeoRO update files for locally advanced unresectable NSCLC (December 2026): the main page
(consolidation immunotherapy and targeted therapy after chemoradiotherapy, concurrent
immunotherapy, consolidation chemotherapy, dose and technique, elderly patients, guidelines) and its
three subpages (Concurrent chemo-RT, Induction chemo-RT, RT only).

Numbers were read at the sources linked in each entry's "Read at" line during the 23 December 2026
research session (notes: /home/claude/notes/thorax_la_unres.md).
Run: cd scripts && python3 gen_thorax_la_unres.py
"""
from neoro_lib import E, S, G, HTML, write, doi, a, wiki

D = "2026-12-23"

MAIN = "NSCLC/Locally_Advanced_Unresectable"
CONC = MAIN + "/Concurrent-Chemo_RT"
IND = MAIN + "/Induction-Chemo_RT"
RTO = MAIN + "/RT_Only"

L_MAIN = wiki(MAIN, "Locally advanced unresectable NSCLC (main page)")
L_CONC = wiki(CONC, "Concurrent chemo-RT")
L_IND = wiki(IND, "Induction chemo-RT")
L_RTO = wiki(RTO, "RT only")
L_PROT = wiki("NSCLC/Protons", "NSCLC protons")
L_PALL = wiki("NSCLC/Palliation", "NSCLC palliation")

# ======================================================================= consolidation after CRT

PACIFIC = E("PACIFIC (NCT02125461)", "durvalumab vs placebo after concurrent chemoradiotherapy, unresectable stage III NSCLC", [
    "Double-blind, placebo-controlled phase III; 713 randomised 2:1 (476 durvalumab, 237 placebo). WHO PS 0-1, no progression after platinum-based concurrent chemoradiotherapy. Durvalumab 10 mg/kg IV every 2 weeks for up to 12 months. Co-primary endpoints: progression-free survival (blinded independent central review) and overall survival.",
    "Primary OS analysis: Antonia SJ, Villegas A, Daniel D, et al. Overall survival with durvalumab after chemoradiotherapy in stage III NSCLC. N Engl J Med 2018. " + doi("10.1056/NEJMoa1809697") + ".",
    "Five-year update: Spigel DR, Faivre-Finn C, Gray JE, et al. Five-year survival outcomes from the PACIFIC trial: durvalumab after chemoradiotherapy in stage III non-small-cell lung cancer. J Clin Oncol 2022;40(12):1301-1311. "
    + doi("10.1200/JCO.21.01308") + ", PMID 35108059.",
    ("Outcomes:", [
        "Primary analyses: overall survival HR 0.68 (99.73% CI 0.47-0.997), p=0.0025; 24-month overall survival 66.3% vs 55.6%. Updated median progression-free survival 17.2 vs 5.6 months, HR 0.51 (95% CI 0.41-0.63).",
        "Five-year update (data cut-off 11 January 2021; median follow-up 34.2 months for all patients, 61.6 months for censored patients): 5-year overall survival 42.9% vs 33.4%, stratified HR 0.72 (95% CI 0.59-0.89); median overall survival 47.5 vs 29.1 months.",
        "5-year progression-free survival 33.1% vs 19.0%, HR 0.55 (95% CI 0.45-0.68); median 16.9 vs 5.6 months.",
    ]),
    "Toxicity (primary OS report): grade 3-4 adverse events of any cause 30.5% vs 26.1%; discontinuation for adverse events 15.4% vs 9.8% (for pneumonitis 4.8% vs 2.6%).",
    "Conclusion: durvalumab after chemoradiotherapy gave a robust and sustained overall and progression-free survival benefit; an estimated 42.9% of patients given durvalumab were alive at 5 years.",
], read=[("5-year report, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9015199"),
         ("primary OS report, full text (KU Leuven repository)", "https://lirias.kuleuven.be/bitstream/123456789/628664/2/nejmoa1809697.pdf")])

PACIFIC5 = E("PACIFIC-5", "durvalumab vs placebo after concurrent or sequential chemoradiotherapy, unresectable stage III NSCLC", [
    "Randomised, double-blind, placebo-controlled phase III; 407 randomised 2:1 (272 durvalumab, 135 placebo); modified intention-to-treat population 381 (252 vs 129). No progression after concurrent or sequential platinum-based chemoradiotherapy. Durvalumab or placebo every 4 weeks. Primary endpoint: progression-free survival by blinded independent central review in the modified intention-to-treat population.",
    "Wu YL, Wu L, Bi N, et al. PACIFIC-5: a phase III clinical trial of consolidation durvalumab in patients with unresectable stage III NSCLC and no progression after concurrent or sequential chemoradiotherapy. J Hematol Oncol 2025;18. "
    + doi("10.1186/s13045-025-01768-1") + ".",
    ("Outcomes:", [
        "Median progression-free survival 14.0 vs 6.5 months, HR 0.75 (95% CI 0.58-0.99), p=0.038.",
        "Overall survival (interim, not significant): median 38.3 vs 32.5 months, HR 0.87 (95% CI 0.66-1.17), p=0.346; follow-up continues.",
    ]),
    "Toxicity: grade 3-4 adverse events of any cause 26.9% vs 23.9%; treatment-related deaths 1.5% vs 0.",
    "Conclusion: the trial met its primary endpoint of progression-free survival after either concurrent or sequential chemoradiotherapy.",
], read=[("abstract (DOAJ)", "https://doaj.org/article/084ae29116104f289071c47c33f95c8e")], tags=["Abstract only", "Early results only (OS interim)"])

GEMSTONE = E("GEMSTONE-301 (China, 50 centres; NCT03728556)", "sugemalimab vs placebo after concurrent or sequential chemoradiotherapy, unresectable stage III NSCLC", [
    "Randomised, double-blind, placebo-controlled phase III, August 2018-December 2020; 381 randomised 2:1 (255 sugemalimab, 126 placebo). No progression after concurrent or sequential chemoradiotherapy. Sugemalimab (anti-PD-L1) 1200 mg IV every 3 weeks for up to 24 months. Primary endpoint: progression-free survival by blinded independent central review (intention to treat).",
    "Zhou Q, Chen M, Jiang O, et al. Sugemalimab versus placebo after concurrent or sequential chemoradiotherapy (GEMSTONE-301; interim results; title abridged). Lancet Oncol 2022;23(2):209-219. "
    + doi("10.1016/S1470-2045(21)00630-6") + ".",
    ("Outcomes:", [
        "Interim analysis (median follow-up 14.3 vs 13.7 months): median progression-free survival 9.0 (95% CI 8.1-14.1) vs 5.8 months (4.2-6.6), stratified HR 0.64 (95% CI 0.48-0.85), p=0.0026.",
        "Final progression-free survival analysis (WCLC 2022, abstract 968, as reported): median 10.5 vs 6.2 months, stratified HR 0.65, p=0.0012; after concurrent chemoradiotherapy 15.7 vs 8.3 months (HR 0.71), after sequential 8.1 vs 4.1 months (HR 0.57). Overall survival median not reached vs 25.9 months, stratified HR 0.69; 24-month overall survival 68% vs 55%, 36-month 56% vs 30%. Confidence intervals were not given in the report.",
    ]),
    "Toxicity (interim): grade 3-4 treatment-related adverse events 9% vs 6%, most often pneumonitis or immune-mediated pneumonitis (3% vs under 1%); treatment-related deaths 4 (2%) vs 0. Final analysis: grade 3 or worse treatment-related adverse events 11% vs 6%; permanent discontinuation 16% vs 5%.",
    "Conclusion (interim paper): sugemalimab may be an effective consolidation therapy after concurrent or sequential chemoradiotherapy; longer follow-up was needed.",
], read=[("interim abstract (EM-Consulte)", "https://www.em-consulte.com/article/1498987/sugemalimab-versus-placebo-after-concurrent-or-seq"),
         ("final PFS analysis, congress report (MIMS)", "https://www.mims.com/india/news-updates/topic/sugemalimab-for-stage-iii-nsclc--efficacy--safety-signals-sustained-in-final-pfs-analysis")],
   tags=["Abstract only", "Final analysis: congress report only"])

SKY03 = E("SKYSCRAPER-03 (NCT04513925)", "tiragolumab plus atezolizumab vs durvalumab after concurrent chemoradiotherapy, unresectable stage III NSCLC", [
    "Open-label randomised (1:1) phase III. Tiragolumab (anti-TIGIT) 840 mg plus atezolizumab 1680 mg IV every 4 weeks vs durvalumab 10 mg/kg every 2 weeks or 1500 mg every 4 weeks, up to 13 cycles of 28 days. Primary endpoint: progression-free survival by independent review facility in PD-L1 tumour cells 1% or more and in all patients. The number of patients was not given in the reports read.",
    "Presented by Dziadziuszko R at the ESMO Congress 2025 (abstract LBA69). No full paper was read.",
    ("Outcomes (median follow-up 30.7 months):", [
        "All patients: median progression-free survival 14.2 vs 13.8 months, HR 1.00 (95% CI 0.84-1.19); 24-month progression-free survival 39.0% vs 38.5%.",
        "PD-L1 1% or more: median progression-free survival 19.4 vs 16.6 months, HR 0.96 (95% CI 0.75-1.23), p=0.7586.",
        "Overall survival, all patients: median 45.6 vs 45.8 months, HR 0.98 (95% CI 0.80-1.20); 24-month 67.0% vs 66.3%.",
    ]),
    "Toxicity: grade 3-4 treatment-related adverse events 13.8% vs 10.7%; treatment-related deaths 2 vs 7.",
    "Conclusion: the primary endpoint was not met; no new safety findings.",
], read=[("congress report (OncLive)", "https://www.onclive.com/view/consolidation-tiragolumab-atezolizumab-does-not-yield-pfs-advantage-in-stage-iii-nsclc"),
         ("congress report (Targeted Oncology)", "https://www.targetedonc.com/view/tiragolumab-plus-atezolizumab-fails-to-improve-outcomes-as-consolidation-in-nsclc")],
   tags=["Congress report only"])

LAURA = E("LAURA", "osimertinib vs placebo after chemoradiotherapy, unresectable stage III EGFR-mutated NSCLC", [
    "Double-blind, placebo-controlled phase III; 216 randomised 2:1 (143 osimertinib, 73 placebo). EGFR-mutated disease without progression after chemoradiotherapy. Primary endpoint: progression-free survival by blinded independent central review.",
    "Lu S, Kato T, Dong X, et al. Osimertinib after chemoradiotherapy in stage III EGFR-mutated NSCLC. N Engl J Med 2024 (online 2 June 2024). " + doi("10.1056/NEJMoa2402614") + ".",
    ("Outcomes:", [
        "Median progression-free survival 39.1 vs 5.6 months, HR 0.16 (95% CI 0.10-0.24), p<0.001; 12-month progression-free survival 74% vs 22%.",
        "Interim overall survival (20% maturity): 36-month 84% vs 74%, HR 0.81 (95% CI 0.42-1.56), p=0.53.",
        "Updated overall survival (ELCC 2025, LBA4; data cut-off 29 November 2024; 31% maturity): median 58.8 vs 54.0 months, HR 0.67 (95% CI 0.40-1.14); 78% of placebo patients received osimertinib later.",
    ]),
    "Toxicity: grade 3 or worse adverse events 35% vs 12%; radiation pneumonitis 48% vs 38%, mostly grade 1-2.",
    "Conclusion: osimertinib significantly prolonged progression-free survival after chemoradiotherapy, with no new safety concerns; the updated analysis showed a continued favourable trend for overall survival.",
], read=[("summary of the NEJM paper (ESMO)", "https://esmo.org/oncology-news/osimertinib-after-definitive-chemoradiotherapy-prolongs-pfs-in-patients-with-unresectable-stage-iii-egfr-mutated-nsclc"),
         ("updated OS abstract (ESMO OncologyPRO)", "https://oncologypro.esmo.org/meeting-resources/european-lung-cancer-congress-2025/osimertinib-osi-after-definitive-chemoradiotherapy-crt-in-patients-pts-with-unresectable-ur-stage-iii-egfr-mutated-egfrm-non-small-cell-l")],
   tags=["Paper read via a summary", "OS immature"])

# ------------------------------------------------------------ immunotherapy concurrent with CRT

PACIFIC2 = E("PACIFIC-2 (14 countries)", "durvalumab vs placebo started with concurrent chemoradiotherapy and continued as consolidation, unresectable stage III NSCLC", [
    "Randomised (2:1), double-blind, placebo-controlled phase III, April 2018-July 2019; 328 randomised (219 durvalumab, 109 placebo). Durvalumab 1500 mg every 4 weeks from the start of platinum-based concurrent chemoradiotherapy, then as consolidation until progression. Primary endpoint: progression-free survival by blinded independent central review.",
    "Bradley JD, Sugawara S, Lee KH, et al. Simultaneous durvalumab and platinum-based chemoradiotherapy in unresectable stage III non-small cell lung cancer: the phase III PACIFIC-2 study. J Clin Oncol 2025. " + doi("10.1200/JCO-25-00036") + ". First presented at ELCC 2024 (LBA1).",
    ("Outcomes:", [
        "Median progression-free survival 13.8 (95% CI 9.5-16.9) vs 9.4 months (7.5-16.6), HR 0.85 (95% CI 0.65-1.12), p=0.247.",
        "Median overall survival 36.4 vs 29.5 months, HR 1.03 (95% CI 0.78-1.39), p=0.823; 2-year overall survival 58.4% vs 59.5%.",
        "Confirmed objective response 60.7% vs 60.6%.",
    ]),
    "Toxicity: grade 3-4 adverse events 53.4% vs 59.3%; discontinuation for adverse events 25.6% vs 12.0%; pneumonitis or radiation pneumonitis (any grade) 28.8% vs 28.7%; grade 3 or worse immune-mediated adverse events 8.7% vs 2.8%; fatal adverse events 13.7% vs 10.2% (treatment-related 0.9% vs 1.9%).",
    "Conclusion: durvalumab from the start of concurrent chemoradiotherapy gave no benefit over chemoradiotherapy with placebo; consolidation durvalumab after concurrent chemoradiotherapy remains the standard.",
], read=[("report of the JCO paper (ASCO Post)", "https://ascopost.com/articles/2025/10-october/unresectable-stage-iii-nsclc-addition-of-simultaneous-durvalumab-to-chemoradiotherapy/"),
         ("congress report (ILCN)", "https://www.ilcn.org/no-pfs-os-benefit-seen-in-final-results-from-pacific-2/"),
         ("bibliographic record (SKKU)", "https://pure.skku.edu/en/publications/simultaneous-durvalumab-and-platinum-based-chemoradiotherapy-in-u/")],
   tags=["Figures from a secondary report"])

CM73L = E("CheckMate 73L (NCT04026412)", "nivolumab with concurrent chemoradiotherapy then nivolumab with or without ipilimumab vs chemoradiotherapy then durvalumab, unresectable stage III NSCLC", [
    "Randomised 1:1:1 phase III; 925 patients, untreated unresectable stage III, ECOG PS 0-1. Arm A (287): nivolumab 360 mg every 3 weeks with concurrent chemoradiotherapy, then up to 1 year of nivolumab 360 mg every 3 weeks plus ipilimumab 1 mg/kg every 6 weeks. Arm B (320): nivolumab with concurrent chemoradiotherapy, then nivolumab 480 mg every 4 weeks. Arm C (318): concurrent chemoradiotherapy, then up to 1 year of durvalumab 10 mg/kg every 2 weeks. Primary endpoint: progression-free survival by blinded independent central review, arm A vs C.",
    "Peters S, Tan DSW, Gerber DE, et al. ESMO Immuno-Oncology/ESMO Congress 2024, abstract 65O. No full paper was read.",
    ("Outcomes (median follow-up 30.5 months):", [
        "Arm A vs C: median progression-free survival 16.7 vs 15.6 months, HR 0.95 (96% CI 0.77-1.19), p=0.6461.",
        "Arm B vs C: progression-free survival HR 0.84 (95% CI 0.69-1.04).",
        "Overall survival (descriptive): A vs C HR 1.12 (95% CI 0.87-1.43); B vs C HR 0.97 (0.76-1.24).",
    ]),
    "Toxicity (A/B/C): grade 3-4 treatment-related adverse events 57%/54%/49%; grade 3-4 pneumonitis 4%/4%/under 1%; treatment-related deaths 4%/4%/under 1%.",
    "Conclusion: nivolumab with concurrent chemoradiotherapy followed by nivolumab plus ipilimumab did not improve outcomes over chemoradiotherapy followed by durvalumab, and concurrent immunotherapy added toxicity.",
], read=[("abstract (ESMO OncologyPRO)", "https://oncologypro.esmo.org/meeting-resources/esmo-immuno-oncology-congress-2024/checkmate-73l-phase-3-study-comparing-nivolumab-n-concurrent-chemoradiotherapy-ccrt-followed-by-n-_-ipilimumab-i-v-ccrt-followed-by-durval")],
   tags=["Abstract only"])

# ------------------------------------------------------------ consolidation chemotherapy

KCSG = E("KCSG-LU05-04 (Korea and China)", "consolidation docetaxel-cisplatin vs observation after concurrent chemoradiotherapy, inoperable stage III NSCLC", [
    "Multinational randomised phase III, October 2005-April 2011; 437 randomised, 420 analysed (211 observation, 209 consolidation). Concurrent weekly docetaxel 20 mg/m2 and cisplatin 20 mg/m2 for 6 weeks with RT 66 Gy in 33 fractions; consolidation docetaxel and cisplatin 35 mg/m2 each on days 1 and 8 every 3 weeks for 3 cycles (started by 68%; 62% of those completed all 3). Primary endpoint: progression-free survival (designed to detect a 40% improvement).",
    "Ahn JS, Ahn YC, Kim JH, et al. Multinational randomized phase III trial with or without consolidation chemotherapy using docetaxel and cisplatin after concurrent chemoradiation in inoperable stage III non-small-cell lung cancer. J Clin Oncol 2015;33(24):2660-2666. PMID 26150444.",
    ("Outcomes:", [
        "Median progression-free survival 8.1 (observation) vs 9.1 months (consolidation), HR 0.91 (95% CI 0.73-1.12), p=0.36.",
        "Median overall survival 20.6 vs 21.8 months, HR 0.91 (95% CI 0.72-1.25), p=0.44.",
    ]),
    "Conclusion: consolidation docetaxel-cisplatin did not prolong progression-free survival; concurrent chemoradiotherapy alone remained the standard.",
], read=[("summary of the abstract (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-278/multinational-randomized-phase-iii-trial-with-or-without-consolidation-chemotherapy-using-docetaxel-and-cisplatin-after-concurrent-chemoradiation-i"),
         ("bibliographic record (BVS)", "https://pesquisa.bvsalud.org/portal/resource/es/mdl-26150444")], tags=["Abstract only"])

GILT = E("GILT (German Intergroup Lung Trial)", "consolidation oral vinorelbine-cisplatin vs best supportive care after concurrent chemoradiotherapy, stage III NSCLC", [
    "Randomised phase III; 279 enrolled for chemoradiotherapy (oral vinorelbine 50 mg/m2 days 1, 8, 15 and cisplatin 20 mg/m2 days 1-4 every 4 weeks for 2 cycles, with RT to 66 Gy); 201 with at least stable disease randomised to 2 cycles of oral vinorelbine 60-80 mg/m2 days 1 and 8 plus cisplatin 80 mg/m2 every 3 weeks, or best supportive care. Primary endpoint: progression-free survival.",
    "Flentje M, Huber RM, Engel-Riedel W, et al. GILT phase III trial of oral vinorelbine and cisplatin with concurrent RT followed by consolidation or best supportive care in stage III NSCLC (title abridged). Strahlenther Onkol 2016;192(4):216-222. PMID 26809652.",
    ("Outcomes (from randomisation):", [
        "Median progression-free survival 6.4 (95% CI 5.0-8.7) vs 5.5 months (3.8-7.4), HR 0.93 (95% CI 0.69-1.26), p=0.63.",
        "Median overall survival 20.8 vs 18.5 months.",
    ]),
    "Toxicity: grade 3-4 neutropenia 11.2% during chemoradiotherapy and 22.1% during consolidation; oesophagitis-related events 12.9% during chemoradiotherapy.",
    "Conclusion: consolidation chemotherapy did not prolong progression-free or overall survival; the concurrent oral vinorelbine-cisplatin regimen had a favourable safety profile.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-26809652")], tags=["Abstract only"])

CHANG = E("Meta-analysis (Chang 2016)", "consolidation chemotherapy after concurrent chemoradiotherapy vs concurrent chemoradiotherapy alone, stage III NSCLC", [
    "Meta-analysis of 5 phase III RCTs, 958 patients (overall survival pooled from 3 trials, 768 patients; progression-free survival from 2 trials, 567 patients).",
    "Chang XJ, Wang ZT, Yang L. Consolidation chemotherapy after concurrent chemoradiotherapy vs. chemoradiotherapy alone for locally advanced unresectable stage III non-small-cell lung cancer: a meta-analysis. Mol Clin Oncol 2016;5(2):271-278. " + doi("10.3892/mco.2016.910") + ".",
    ("Outcomes:", [
        "Overall survival OR 1.24 (95% CI 0.89-1.72), p=0.21; progression-free survival OR 1.16 (0.74-1.83), p=0.53 (odds ratios, not hazard ratios).",
        "More infection (p=0.02), pneumonitis (p=0.003) and treatment-related death (p=0.04) with consolidation chemotherapy; oesophagitis not different (p=0.09).",
    ]),
    "Conclusion: the data do not support consolidation chemotherapy after concurrent chemoradiotherapy.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4950681")], tags=["Meta-analysis"])

# ======================================================================= dose and technique

R0617 = E("NRG Oncology RTOG 0617: long-term results", "60 Gy vs 74 Gy with concurrent carboplatin-paclitaxel, with or without cetuximab (update of the trial described above)", [
    "544 accrued, 496 eligible; median follow-up 5.3 years for surviving patients (5.1 years in the abstract).",
    "Bradley JD, Hu C, Komaki RR, et al. Long-term results of NRG Oncology RTOG 0617: standard- versus high-dose chemoradiotherapy with or without cetuximab for unresectable stage III non-small-cell lung cancer. J Clin Oncol 2020;38(7):706-714. "
    + doi("10.1200/JCO.19.01162") + ", PMID 31841363.",
    ("Outcomes (60 vs 74 Gy):", [
        "Median overall survival 28.7 vs 20.3 months (p=0.0072); 5-year overall survival 32.1% vs 23.0% (p=0.007); HR 1.35 (95% CI 1.08-1.69).",
        "5-year progression-free survival 18.3% vs 13.0% (p=0.055); HR 1.22 (95% CI 1.00-1.51).",
        "Cetuximab: median overall survival 2 years in both arms (p=0.977); no benefit in patients with EGFR H score 200 or more; grade 3 or worse treatment-related adverse events 87.3% vs 71.2%.",
        "Multivariable predictors of overall survival: radiation dose, tumour location, institutional accrual volume, grade 3 or worse oesophagitis/dysphagia, PTV size and heart V5 (heart V30 gave similar results).",
    ]),
    "Toxicity (60 vs 74 Gy): grade 3 or worse treatment-related adverse events 76.6% vs 79.7% (p=0.44); grade 3 or worse dysphagia or oesophagitis 7.3% vs 20.8% (p<0.0001); grade 3 or worse pulmonary 20.6% vs 19.3%; grade 5 events 3 vs 9.",
    "Conclusion: 60 Gy with concurrent chemotherapy should remain the standard; cetuximab did not improve survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7048161")])

PETBOOST = E("PET-boost", "isotoxic dose escalation to the whole primary tumour vs to its FDG-avid subvolume, inoperable stage II-III NSCLC", [
    "Open-label randomised phase II (pick-the-winner, each arm compared with a historical 1-year freedom from local failure of 70% after 66 Gy); 150 enrolled, 107 randomised (54 whole tumour, 53 PET subvolume at 50% or more of SUVmax). 24 fractions: whole tumour median 3.30 Gy per fraction (about 79 Gy), PET subvolume median 3.50 Gy per fraction (about 84 Gy); involved nodes 66 Gy in 24 fractions. Primary endpoint: freedom from local failure at 1 year (central CT review). Closed early for slow accrual (target 82 per arm).",
    "Cooke SA, de Ruysscher D, Reymen B, et al. 18F-FDG-PET guided vs whole tumour radiotherapy dose escalation in patients with locally advanced non-small cell lung cancer (PET-Boost): results from a randomised clinical trial. Radiother Oncol 2023;181:109492. "
    + doi("10.1016/j.radonc.2023.109492") + ".",
    ("Outcomes (median follow-up 73.3 months):", [
        "1-year freedom from local failure 97% (95% CI 91-100) whole tumour vs 91% (82-100) PET subvolume.",
        "Median overall survival 18 months in both arms; 1-year overall survival 76% vs 62%; 1-year progression-free survival 46% vs 43%.",
    ]),
    "Toxicity: acute grade 3 or worse 43% vs 38%; late grade 3 or worse 22% vs 32%; 19 grade 5 events in total (18%), 15 possibly treatment-related.",
    "Conclusion: both strategies improved 1-year local control over the benchmark, but grade 5 toxicity was unexpectedly high and neither was taken forward in its current form.",
], read=[("full text (Maastricht University repository)", "https://cris.maastrichtuniversity.nl/files/181097013/Elmpt-2023-18F-FDG-PET-guided-vs-whole.pdf")],
   tags=["Randomised phase II", "Closed early: 107 of 164 patients"])

R1106 = E("NRG-RTOG 1106/ECOG-ACRIN 6697", "standard chemoradiotherapy (60 Gy in 30 fractions) vs individualised dose escalation adapted to mid-treatment FDG-PET/CT, stage III NSCLC", [
    "Randomised (1:2) phase II; 138 enrolled, 127 eligible. Adaptive arm: mean 71 Gy in 30 fractions with a mean lung dose of 17.9 Gy. Primary endpoint: 2-year centrally reviewed freedom from local-regional progression.",
    "Kong FM, Hu C, Pryma DA, et al. Primary results of NRG-RTOG1106/ECOG-ACRIN 6697: a randomized phase II trial of individualized adaptive (chemo)radiotherapy using midtreatment 18F-fluorodeoxyglucose positron emission tomography/computed tomography in stage III non-small cell lung cancer. J Clin Oncol 2024;42(33):3935-3946. "
    + doi("10.1200/JCO.24.00022") + ".",
    ("Outcomes:", [
        "2-year freedom from local-regional progression 59.5% (standard) vs 54.6% (adaptive), p=0.66.",
        "Overall and progression-free survival not different (p>0.4); median SUVpeak fell 49% and metabolic tumour volume 54% by mid-treatment, without association with local-regional control.",
    ]),
    "Toxicity: protocol-specified grade 3 toxicities not different (p>0.4).",
    "Conclusion: mid-treatment PET-adapted dose escalation was safe and feasible but did not improve efficacy.",
], read=[("abstract (Washington University profile)", "https://profiles.wustl.edu/en/publications/primary-results-of-nrg-rtog1106ecog-acrin-6697-a-randomized-phase/")],
   tags=["Randomised phase II", "Abstract only"])

ZHANG = E("China multicentre (Zhang 2024)", "moderately hypofractionated RT 60 Gy in 20 fractions (helical tomotherapy) vs 60 Gy in 30 fractions, with concurrent chemotherapy, unresectable stage III NSCLC", [
    "Randomised, multicentre, open-label phase III, July 2018-November 2021; 146 patients. Two cycles of concurrent platinum-based chemotherapy and two cycles of consolidation in both arms. Primary endpoint: 3-year overall survival (intention to treat).",
    "Zhang Q, Fan S, Xu X, et al. Efficacy and toxicity of moderately hypofractionated radiation therapy with helical tomotherapy versus conventional radiation therapy in patients with unresectable stage III non-small cell lung cancer receiving concurrent chemotherapy: a multicenter, randomized phase 3 trial. Int J Radiat Oncol Biol Phys 2024;120(2):422-431. PMID 38631536.",
    ("Outcomes (median follow-up 46 months):", [
        "3-year overall survival 58.4% (hypofractionated) vs 38.4% (conventional), p=0.02; median 41 vs 30 months; HR 0.61 (95% CI 0.40-0.94).",
    ]),
    "Toxicity: grade 2 or worse treatment-related adverse events not significantly different.",
    "Conclusion: moderately hypofractionated tomotherapy may improve overall survival without more toxicity. Small trial; no immunotherapy consolidation.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-38631536")], tags=["Abstract only"])

PETPLAN = E("PET-Plan (ARO 2009-09; Germany, Austria, Switzerland; NCT00697333)", "FDG-PET-based target volumes (no elective nodal irradiation) vs conventional target volumes (PET/CT plus elective nodal irradiation), dose-escalated chemoradiotherapy, inoperable stage II-III NSCLC", [
    "Multicentre open-label randomised trial; 311 recruited, 205 randomised (99 conventional, 106 PET-based), 172 per protocol (primary analysis). RT 60-74 Gy in 2 Gy fractions (isotoxic escalation) with concurrent platinum-based chemotherapy. Primary endpoint: time to locoregional progression; non-inferiority margin HR 1.25.",
    "Nestle U, Schimek-Jasch T, Kremp S, et al. Imaging-based target volume reduction in chemoradiotherapy for locally advanced non-small-cell lung cancer (PET-Plan): a multicentre, open-label, randomised, controlled trial. Lancet Oncol 2020;21(4):581-592. "
    + doi("10.1016/S1470-2045(20)30013-9") + ".",
    ("Outcomes (median follow-up 29 months):", [
        "1-year locoregional progression, per protocol: 14% (PET-based) vs 29% (conventional), HR 0.57 (95% CI 0.30-1.06). Intention to treat: 17% vs 30%, HR 0.64 (0.37-1.10). Non-inferiority was shown in both populations.",
    ]),
    "Toxicity (conventional vs PET-based): acute grade 3 or worse oesophagitis/dysphagia 16% vs 16%; late grade 3-4 lung toxicity 12% vs 10%; potentially treatment-related deaths 7 vs 13.",
    "Conclusion: PET-based target volumes without elective nodal irradiation could improve local control and did not seem to increase toxicity; imaging-based target volume reduction is feasible.",
], read=[("report (ASCO Post)", "https://ascopost.com/articles/2020/03-march/imaging-based-radiotherapy-target-volume-reduction-in-locally-advanced-nsclc/"),
         ("trial summary (ESTRO newsletter)", "https://estro.org/ESTRO/media/ESTRO/About/Newsletters/Read%20it%20before/Imaging-based-target-volume-reduction-in-chemo-RT-for-locally-advanced-nsc-lung-cancer-(PET-Plan)-a-multicentre,-open-label,-randomised,-controlled-trial.pdf"),
         ("citation (EM-Consulte)", "https://www.em-consulte.com/article/1358095/figures/imaging-based-target-volume-reduction-in-chemoradi")],
   tags=["Figures from a secondary report"])

# ======================================================================= elderly

JCOG0301 = E("JCOG0301 (Japan Clinical Oncology Group)", "thoracic RT 60 Gy with vs without daily low-dose carboplatin, patients over 70 years with unresectable stage III NSCLC", [
    "Randomised phase III (minimisation by PS, stage and institution), September 2003-May 2010; 200 patients (100 per arm). Carboplatin 30 mg/m2 daily, 5 days a week for 20 days, with RT 60 Gy. Primary endpoint: overall survival. Stopped early at the second planned interim analysis.",
    "Initial report: Thoracic radiotherapy with or without daily low-dose carboplatin in elderly patients with non-small-cell lung cancer: a randomised, controlled, phase 3 trial by the Japan Clinical Oncology Group (JCOG0301). Lancet Oncol (published 2011-2012; authors and pages not read).",
    "Long-term follow-up: Atagi S, Mizusawa J, Ishikura S, et al. Chemoradiotherapy in elderly patients with non-small-cell lung cancer: long-term follow-up of a randomized trial (JCOG0301). Clin Lung Cancer 2018;19(5):e619-e627. PMID 29887243.",
    ("Outcomes:", [
        "Initial report (median follow-up 19.4 months for censored cases): median overall survival 22.4 (chemoradiotherapy) vs 16.9 months (RT alone), HR 0.68 (95% CI 0.47-0.98), one-sided p=0.0179.",
        "Long-term (minimum follow-up 6.4 years): HR 0.743 (95% CI 0.552-0.998), one-sided p=0.0239.",
    ]),
    "Toxicity: grade 3-4 leucopenia 63.5% vs 0, neutropenia 57.3% vs 0, thrombocytopenia 29.2% vs 2.0%; grade 3 infection 12.5% vs 4.1%; treatment-related deaths 3 vs 4. Late grade 3-4 toxicity 7.5% vs 7.4%, no new late events or treatment-related deaths at long-term follow-up.",
    "Conclusion: chemoradiotherapy with daily low-dose carboplatin gave a clinically significant survival benefit over RT alone in selected elderly patients, without more late toxicity.",
], read=[("summary of the initial abstract (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-137/tra301/thoracic-radiotherapy-with-or-without-daily-low-dose-carboplatin-in-elderly-patients-with-non-small-cell-lung-cancer-a-randomised-controlled-pha"),
         ("long-term abstract (CureHunter copy of PubMed)", "https://www.curehunter.com/public/pubmed29887243.do")], tags=["Abstract only", "Closed early at interim analysis"])

# ======================================================================= concurrent page

COCH = E("Cochrane review (O'Rourke 2010)", "concurrent chemoradiotherapy vs RT alone and vs sequential chemoradiotherapy, NSCLC", [
    "Systematic review and meta-analysis: concurrent vs RT alone 19 trials, 2728 participants; concurrent vs sequential 6 trials, 1024 participants.",
    "O'Rourke N, Roqué i Figuls M, Farré Bernadó N, Macbeth F. Concurrent chemoradiotherapy in non-small cell lung cancer. Cochrane Database Syst Rev 2010;(6):CD002140. " + doi("10.1002/14651858.CD002140.pub3") + ".",
    ("Outcomes:", [
        "Concurrent vs RT alone: death HR 0.71 (95% CI 0.64-0.80), 1607 participants; progression at any site HR 0.69 (0.58-0.81), 1145 participants. Acute oesophagitis, neutropenia and anaemia increased.",
        "Concurrent vs sequential: death HR 0.74 (0.62-0.89), 702 participants, about 10% absolute survival benefit at 2 years; treatment-related deaths 4% vs 2%, RR 2.02 (0.90-4.52); severe oesophagitis RR 4.96 (2.17-11.37).",
    ]),
    "Conclusion: concurrent chemoradiotherapy improves survival compared with RT alone or sequential treatment, at the cost of more acute toxicity, so patient selection matters.",
], read=[("abstract (Cochrane Library PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD002140.pub3/pdf/CDSR/CD002140/CD002140_abstract.pdf")], tags=["Meta-analysis", "Abstract only"])

SOCCAR = E("SOCCAR (UK)", "concurrent vs sequential cisplatin-vinorelbine with hypofractionated RT 55 Gy in 20 fractions, inoperable stage III NSCLC, PS 0-1", [
    "Randomised phase II; 130 patients. RT 55 Gy in 20 fractions over 4 weeks; cisplatin and vinorelbine, 3-4 cycles. Primary endpoint: treatment-related mortality.",
    "SOCCAR: a randomised phase II trial comparing sequential versus concurrent chemotherapy and radical hypofractionated radiotherapy in patients with inoperable stage III non-small cell lung cancer and good performance status. Eur J Cancer (2014). Authors and pages not read.",
    ("Outcomes:", [
        "Treatment-related mortality 2.9% (concurrent) vs 1.7% (sequential), RR 1.25 (95% CI 0.55-2.84); grade 3 or worse oesophagitis 8.8% vs 8.5%.",
        "Overall survival HR 0.92 (0.60-1.39), p=0.682; 2-year overall survival 50% vs 46%.",
    ]),
    "Conclusion: concurrent chemotherapy with 55 Gy in 20 fractions over 4 weeks is feasible and reasonably safe; the authors proposed a phase III comparison with conventional fractionation.",
], read=[("summary of the abstract (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-247/soccar-a-randomised-phase-ii-trial-comparing-sequential-versus-concurrent-chemotherapy-and-radical-hypofractionated-radiotherapy-in-patients-with")],
   tags=["Randomised phase II", "Abstract only"])

PROCLAIM = E("PROCLAIM (Eli Lilly, international)", "pemetrexed-cisplatin vs etoposide-cisplatin with concurrent RT 60-66 Gy then consolidation, unresectable stage IIIA/B non-squamous NSCLC", [
    "Randomised phase III superiority trial (80% power for an overall survival HR of 0.74); 598 randomised (301 vs 297), 555 treated. Arm A: pemetrexed 500 mg/m2 and cisplatin 75 mg/m2 every 3 weeks for 3 cycles with RT, then 4 cycles of pemetrexed. Arm B: etoposide 50 mg/m2 and cisplatin 50 mg/m2 every 4 weeks for 2 cycles with RT, then 2 cycles of a platinum doublet. Primary endpoint: overall survival. Enrolment stopped early for futility.",
    "Senan S, Brade A, Wang LH, et al. PROCLAIM: randomized phase III trial of pemetrexed-cisplatin or etoposide-cisplatin plus thoracic radiation therapy followed by consolidation chemotherapy in locally advanced nonsquamous non-small-cell lung cancer. J Clin Oncol 2016;34(9):953-962. PMID 26811519.",
    ("Outcomes:", [
        "Median overall survival 26.8 vs 25.0 months, HR 0.98 (95% CI 0.79-1.20), p=0.831.",
    ]),
    "Toxicity: grade 3-4 drug-related adverse events 64.0% vs 76.8% (p=0.001); grade 3-4 neutropenia 24.4% vs 44.5% (p<0.001).",
    "Conclusion: pemetrexed-cisplatin was not superior to etoposide-cisplatin, but was less toxic.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-26811519"),
         ("author list (Washington University profile)", "https://profiles.wustl.edu/en/publications/proclaim-randomized-phase-iii-trial-of-pemetrexed-cisplatin-or-et/")], tags=["Abstract only", "Closed early for futility"])

LIANG = E("China multicentre (Liang; NCT01494558)", "etoposide-cisplatin vs weekly paclitaxel-carboplatin with concurrent RT 60-66 Gy, unresectable stage III NSCLC", [
    "Multicentre randomised phase III; 200 randomised, 191 treated (95 EP, 96 PC). EP: etoposide 50 mg/m2 days 1-5 and cisplatin 50 mg/m2 days 1 and 8 every 4 weeks for 2 cycles. PC: paclitaxel 45 mg/m2 and carboplatin AUC 2 weekly. Primary endpoint: overall survival (powered for a 17% difference at 3 years).",
    "Etoposide and cisplatin versus paclitaxel and carboplatin with concurrent thoracic radiotherapy in unresectable stage III non-small cell lung cancer: a multicenter randomized phase III trial. Ann Oncol (2017). Authors and pages not read.",
    ("Outcomes (median follow-up 73 months):", [
        "3-year overall survival higher with EP, difference 15.0% (95% CI 2.0-28.0%), p=0.024.",
        "Median overall survival 23.3 vs 20.7 months, HR 0.76 (95% CI 0.55-1.05), log-rank p=0.095.",
    ]),
    "Toxicity: grade 2 or worse radiation pneumonitis 18.9% (EP) vs 33.3% (PC), p=0.036; grade 3 or worse oesophagitis 20.0% vs 6.3%, p=0.009.",
    "Conclusion: EP might be superior to weekly PC for overall survival with concurrent RT.",
], read=[("summary of the abstract (INCa)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-330/etoposide-and-cisplatin-vs-paclitaxel-and-carboplatin-with-concurrent-thoracic-radiotherapy-in-unresectable-stage-iii-non-small-cell-lung-cancer")],
   tags=["Abstract only"])

# ======================================================================= RT only page

MAR = E("Meta-analysis of radiotherapy in lung cancer (MAR; Mauguen 2012)", "modified fractionation (hyperfractionated and/or accelerated) vs conventional RT, non-metastatic lung cancer", [
    "Individual patient data meta-analysis. NSCLC: 10 trials, 2000 patients, median follow-up 6.9 years. SCLC: 2 trials, 685 patients.",
    "Mauguen A, Le Péchoux C, Saunders MI, et al. Hyperfractionated or accelerated radiotherapy in lung cancer: an individual patient data meta-analysis. J Clin Oncol 2012;30(22):2788-2797. " + doi("10.1200/JCO.2012.41.6677") + ".",
    ("Outcomes (NSCLC):", [
        "Overall survival HR 0.88 (95% CI 0.80-0.97), p=0.009; 5-year absolute benefit 2.5% (8.3% to 10.8%).",
        "Progression-free survival HR 0.94 (0.86-1.03), p=0.19; locoregional failure HR 0.92 (0.77-1.09); distant failure HR 1.07 (0.92-1.24).",
        "SCLC: overall survival HR 0.87 (0.74-1.02), p=0.08.",
    ]),
    "Toxicity: acute oesophageal toxicity in NSCLC 9% to 19%, OR 2.44 (95% CI 1.90-3.14), p<0.001; highest with very accelerated RT (OR 3.21, 2.41-4.28).",
    "Conclusion: modified fractionation improved overall survival in non-metastatic NSCLC, at the cost of more acute oesophageal toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4934452")], tags=["Meta-analysis"])

CHARTWEL = E("CHARTWEL (ARO 97-1)", "CHARTWEL 60 Gy in 40 fractions over 2.5 weeks vs conventional 66 Gy in 33 fractions over 6.5 weeks, NSCLC", [
    "Randomised phase III; 406 patients, stratified by stage, histology, neoadjuvant chemotherapy and centre; 3D-planned RT, no concurrent chemotherapy. Primary endpoint: overall survival.",
    "Baumann M, Herrmann T, Koch R, et al. Final results of the randomized phase III CHARTWEL-trial (ARO 97-1) comparing hyperfractionated-accelerated versus conventionally fractionated radiotherapy in non-small cell lung cancer (NSCLC). Radiother Oncol 2011;100(1):76-85.",
    ("Outcomes:", [
        "Overall survival at 2, 3 and 5 years 31%, 22%, 11% (CHARTWEL) vs 32%, 18%, 7% (conventional); HR 0.92 (95% CI 0.75-1.13), p=0.43.",
        "Local control and distant metastasis not significantly different. Exploratory: local control tended to be better with CHARTWEL in higher stages (p=0.006-0.025), and after neoadjuvant chemotherapy HR 0.48 (0.26-0.89), p=0.019.",
    ]),
    "Toxicity: more acute dysphagia and radiological pneumonitis with CHARTWEL; clinical pneumopathy no different.",
    "Conclusion: outcomes were similar; the lower total dose of CHARTWEL was offset by the shorter treatment time, supporting a time factor in NSCLC.",
], read=[("abstract (University of Lübeck)", "https://research.uni-luebeck.de/en/publications/final-results-of-the-randomized-phase-iii-chartwel-trial-aro-97-1/")], tags=["Abstract only"])

IYENGAR = E("UT Southwestern and Texas sites (Iyengar 2021)", "hypofractionated image-guided RT 60 Gy in 15 fractions vs conventional 60 Gy in 30 fractions, stage II-III NSCLC with poor PS or unfit for concurrent chemoradiotherapy", [
    "Open-label randomised phase III at 9 Texas sites, November 2012-August 2018; 103 randomised, 96 evaluable (50 vs 46). Zubrod PS 2 or more, and/or weight loss over 10% in 6 months, and/or ineligible for concurrent chemoradiotherapy. Primary endpoint: 1-year overall survival. Accrual stopped at a planned interim analysis for futility.",
    "Iyengar P, et al. (corresponding author Timmerman R). Accelerated hypofractionated image-guided vs conventional radiotherapy for patients with stage II/III non-small cell lung cancer and poor performance status: a randomized clinical trial. JAMA Oncol 2021. PMID 34383006.",
    ("Outcomes (median follow-up 8.7 months):", [
        "1-year overall survival 37.7% (95% CI 24.2-51.0) hypofractionated vs 44.6% (29.9-58.3) conventional, p=0.29; median 8.2 vs 10.6 months, p=0.17.",
        "Median progression-free survival 6.4 vs 7.3 months, p=0.77; time to local failure p=0.34.",
    ]),
    "Toxicity: grade 3 or worse adverse events 36% vs 41%; grade 2 adverse events 52% vs 24% (p=0.006), mostly oesophagitis (22% vs 9%); deaths attributed to adverse events 2 vs 3.",
    "Conclusion: 60 Gy in 15 fractions was not superior to 60 Gy in 30 fractions; hypofractionation may be an option for well-selected patients.",
], read=[("report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/hypofractionated-image-guided-vs-conventional-radiotherapy-in-patients-with-stage-iiiii-nsclc-ineligible-for-concurrent-chemoradiation/"),
         ("trial summary (ESTRO newsletter)", "https://www.estro.org/ESTRO/media/ESTRO/About/Newsletters/Read%20it%20before/Accelerated-Hypofractionated-Image-Guided-vs-Convntnl-RT-for-Pts-With-Stage-II-III-NSCL-Cncr-Poor-Performance-Status-A-Rndmsd-Clncl-Trl.pdf")],
   tags=["Figures from a secondary report", "Closed early for futility"])

# ======================================================================= guidelines

ESMO_SRC = ("Zer A, Ahn MJ, Barlesi F, et al. Early and locally advanced non-small-cell lung cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2025;36(11):1245-1260. "
            + doi("10.1016/j.annonc.2025.08.003") + ". Read at: " + a("https://file.solunum.org.tr/docs/akcigerkanseri-ESMO2025KHDAKKilavuz.pdf", "PDF copy of the guideline") + ".")

G_ESMO = G("after:Reviews_and_Guidelines", "ESMO 2025: unresectable stage III NSCLC", [
    ("Concurrent chemoradiotherapy:", "recommended for stage IIIA-C NSCLC deemed unresectable by a multidisciplinary team.", "I, A"),
    ("Chemotherapy:", "concurrent or sequential platinum-based doublet for 2-3 cycles (cisplatin-etoposide or carboplatin-paclitaxel for all histologies; cisplatin-pemetrexed for non-squamous).", "I, A"),
    ("Dose:", "60 Gy in once-daily fractions with concurrent chemoradiotherapy.", "I, A"),
    ("Unfit for concurrent treatment:", "sequential chemoradiotherapy or RT alone.", "I, A"),
    ("Durvalumab:", "1 year of consolidation, started within 42 days of the end of concurrent chemoradiotherapy, in EGFR wild-type disease without progression (EMA approval limited to PD-L1 1% or more).", "I, A; ESMO-MCBS 4"),
    ("Durvalumab after sequential chemoradiotherapy:", "can also be recommended.", "III, B"),
    ("Osimertinib:", "consolidation after concurrent or sequential chemoradiotherapy in EGFR-mutated disease; durvalumab is advised against in EGFR-mutated disease.", "I, A; ESMO-MCBS 4"),
], ESMO_SRC)

G_ASCO = G("after:Reviews_and_Guidelines", "ASCO 2022 and 2024 rapid update; ASTRO 2023 summary", [
    ("ASCO 2022, concurrent chemoradiotherapy:", "treatment of choice for medically or surgically inoperable patients with good PS; sequential chemoradiotherapy for those not suitable for concurrent treatment.", ""),
    ("ASCO 2022, dose:", "60 Gy with concurrent chemotherapy; doses above 60 Gy, up to 70 Gy, may be an option for some patients, with attention to heart, lung and oesophagus doses.", ""),
    ("ASCO 2022, durvalumab:", "consolidation for up to 12 months after concurrent chemoradiotherapy (PACIFIC).", ""),
    ("ASCO 2024 rapid update:", "osimertinib after definitive chemoradiotherapy for EGFR exon 19 deletion or exon 21 L858R.", "evidence moderate, recommendation strong"),
    ("ASTRO 2023 (RT summary of the ASCO guideline):", "concurrent platinum-doublet chemoradiotherapy is the ideal approach, 60 Gy standard, then durvalumab; if concurrent treatment is not tolerable, sequential chemotherapy then RT, or dose-escalated or hypofractionated RT alone.", ""),
], "Daly ME, Singh N, Ismaila N, et al. Management of stage III non-small-cell lung cancer: ASCO guideline. J Clin Oncol 2022. " + doi("10.1200/JCO.21.02528")
   + "; Daly ME, Singh N, Ismaila N. ASCO rapid guideline update. J Clin Oncol 2024;42:3058-3060; Simone CB, Bradley J, Chen AB, et al. ASTRO radiation therapy summary of the ASCO guideline on management of stage III NSCLC. Pract Radiat Oncol 2023;13(3):195-202. "
   + doi("10.1016/j.prro.2023.01.005") + ". Read at: "
   + a("https://ascopost.com/issues/february-10-2022/use-of-consolidation-durvalumab-and-adjuvant-osimertinib-among-key-recommendations-in-new-asco-guideline-on-stage-iii-nsclc-treatment", "ASCO Post summary (2022)") + "; "
   + a("https://ascopost.com/articles/2024/10-october/asco-updates-stage-iii-nsclc-guideline-to-include-osimertinib-in-wake-of-laura-trial-data/", "ASCO Post summary (2024)") + "; "
   + a("https://mdanderson.elsevierpure.com/en/publications/astro-radiation-therapy-summary-of-the-asco-guideline-on-manageme", "ASTRO summary abstract") + ". Grades for the 2022 recommendations were not read.")

G_ACROP = G("after:Elective_nodal_irradiation", "ESTRO-ACROP 2018: target volumes in locally advanced NSCLC", [
    ("Scope:", "consensus on pre-treatment imaging, GTV of primary and nodes, CTV for definitive and adjuvant RT, PTV and motion, and organs at risk.", ""),
    ("CTV:", "primary tumour GTV expanded by, for example, 5-8 mm; involved nodes either whole-station inclusion or a 5-8 mm expansion.", ""),
    ("Elective nodal irradiation:", "elective inclusion of the hilum and/or neighbouring stations can be considered (the EORTC guideline states that ENI is not indicated for patients receiving radical RT).", ""),
    ("Motion:", "assessment of respiratory motion on a 4D-CT is recommended.", ""),
], "Nestle U, De Ruysscher D, Ricardi U, et al. ESTRO ACROP guidelines for target volume definition in the treatment of locally advanced non-small cell lung cancer. Radiother Oncol 2018;127(1):1-5. "
   + doi("10.1016/j.radonc.2018.02.023") + ". Read at: " + a("https://boris.unibe.ch/114601", "abstract (BORIS)")
   + "; the specific statements are as quoted in the review by Nestle, Le Péchoux and De Ruysscher, Transl Lung Cancer Res 2021;10(4):1999-2010 ("
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8107754", "full text, PMC") + "); the guideline full text was not read.")

# ======================================================================= main page assembly

WHATSNEW = HTML("top", "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li>Consolidation durvalumab after concurrent chemoradiotherapy (PACIFIC) improved 5-year overall survival (42.9% vs 33.4%); consolidation PD-(L)1 benefit after concurrent or sequential treatment was also shown in PACIFIC-5 and GEMSTONE-301.</li>"
    "<li>Osimertinib after chemoradiotherapy for EGFR-mutated disease (LAURA) markedly prolonged progression-free survival.</li>"
    "<li>Adding immunotherapy during chemoradiotherapy (PACIFIC-2, CheckMate 73L) or a TIGIT antibody to consolidation (SKYSCRAPER-03) did not improve outcomes.</li>"
    "<li>Long-term RTOG 0617 confirmed 60 Gy as standard; PET-adapted or PET-boost escalation (randomised phase II) did not establish a better approach; PET-based target volumes without elective nodal irradiation were non-inferior (PET-Plan).</li>"
    "<li>Guidelines: ESMO 2025, ASCO 2022 with the 2024 update, ASTRO 2023 summary, ESTRO-ACROP 2018. See also " + L_CONC + ", " + L_IND + " and " + L_RTO + ".</li></ul>")

main_sections = [
    WHATSNEW,
    S("after:RT_Alone_vs._Concurrent_Chemo-RT", "Elderly patients: chemoradiotherapy vs RT alone (NeoRO, December 2026)", [JCOG0301],
      intro="For RT alone in frail or poor-PS patients see " + L_RTO + "."),
    S("after:Chemo-RT_+/-_Chemotherapy_Consolidation", "Consolidation immunotherapy and targeted therapy after chemoradiotherapy (NeoRO, December 2026)",
      [PACIFIC, PACIFIC5, GEMSTONE, SKY03, LAURA],
      intro="Phase III trials of systemic consolidation after definitive chemoradiotherapy. The single-arm phase II PACIFIC-6 (durvalumab after sequential chemoradiotherapy) is not level-1 evidence and is not listed. NRG/RTOG 3505 (nivolumab after chemoradiotherapy) closed after 8 of 550 planned patients because PACIFIC changed the standard ("
      + a("https://qartog.acr.org/Clinical-Trials/Foundation-Studies/3505", "RTOG Foundation") + ")."),
    S("after:Chemo-RT_+/-_Chemotherapy_Consolidation", "Immunotherapy given during chemoradiotherapy: negative phase III trials (NeoRO, December 2026)",
      [PACIFIC2, CM73L],
      intro="KEYVIBE-006 (vibostolimab-pembrolizumab with chemoradiotherapy vs chemoradiotherapy then durvalumab, about 580 planned) was discontinued by the sponsor in December 2024 without reported results ("
      + a("https://www.merck.com/news/merck-provides-update-on-keyvibe-and-keyform-clinical-development-programs-evaluating-investigational-vibostolimab-and-favezelimab-fixed-dose-combinations-with-pembrolizumab/", "press release") + "). No results of KEYLYNK-012 were found."),
    S("after:Chemo-RT_+/-_Chemotherapy_Consolidation", "Consolidation chemotherapy: further phase III trials and meta-analysis (NeoRO, December 2026)",
      [KCSG, GILT, CHANG]),
    HTML("after:Chemotherapy_combinations_with_RT", "<p>NeoRO, December 2026: phase III comparisons of concurrent chemotherapy partners (PROCLAIM: pemetrexed-cisplatin vs etoposide-cisplatin; a Chinese trial of etoposide-cisplatin vs weekly paclitaxel-carboplatin) are on the "
         + L_CONC + " page. For the final RTOG 0617 cetuximab results see RT Dose below.</p>"),
    S("after:RT_Dose", "Dose, fractionation and adaptive escalation with concurrent chemotherapy (NeoRO, December 2026)",
      [R0617, ZHANG, PETBOOST, R1106],
      intro="For proton vs photon trials see " + L_PROT + "."),
    S("after:Elective_nodal_irradiation", "PET-based target volumes without elective nodal irradiation (NeoRO, December 2026)", [PETPLAN]),
    G_ACROP,
    G_ESMO,
    G_ASCO,
]

write(MAIN, "Added PACIFIC 5-year, PACIFIC-5, GEMSTONE-301, SKYSCRAPER-03, LAURA, PACIFIC-2, CheckMate 73L, KCSG-LU05-04, GILT and a consolidation-chemotherapy meta-analysis, "
      "RTOG 0617 long-term results, a hypofractionated chemoradiotherapy phase III, PET-boost, RTOG 1106, PET-Plan, JCOG0301, and ESMO 2025, ASCO/ASTRO and ESTRO-ACROP guideline boxes.", D, main_sections)

# ======================================================================= concurrent page

conc_sections = [
    S("after:Chemo_Meta-analysis", "Concurrent vs RT alone and vs sequential chemoradiotherapy: further evidence (NeoRO, December 2026)", [COCH, SOCCAR],
      intro="The Aupérin 2006 and 2010 individual-patient meta-analyses are above. For JCOG0301 (elderly patients, RT with or without daily carboplatin) see " + L_MAIN + "."),
    S("after:Chemo_Meta-analysis", "Choice of concurrent chemotherapy partner (NeoRO, December 2026)", [PROCLAIM, LIANG],
      intro="The ESMO 2025 guideline lists cisplatin-etoposide, carboplatin-paclitaxel and (non-squamous) cisplatin-pemetrexed as concurrent doublets [I, A]; see the guideline box on " + L_MAIN + "."),
    HTML("after:Dose_Escalation", "<p>NeoRO, December 2026: RTOG 0617 is complete; its long-term results (5-year overall survival 32.1% with 60 Gy vs 23.0% with 74 Gy, HR 1.35) and later dose and adaptive trials (PET-boost, NRG-RTOG 1106, a 60 Gy in 20 fractions phase III) are on the "
         + L_MAIN + " page under RT Dose.</p>"),
    HTML("top", "<p>NeoRO, December 2026: concurrent chemoradiotherapy is now followed by consolidation durvalumab (PACIFIC) or, for EGFR-mutated disease, osimertinib (LAURA); trials adding immunotherapy during chemoradiotherapy (PACIFIC-2, CheckMate 73L) were negative. Details are on the "
         + L_MAIN + " page.</p>"),
]
write(CONC, "Added the 2010 Cochrane review of concurrent chemoradiotherapy, SOCCAR, PROCLAIM and the Chinese etoposide-cisplatin vs paclitaxel-carboplatin trial, with cross-links to RTOG 0617 long-term and the immunotherapy trials.", D, conc_sections)

# ======================================================================= induction page

IND_BOX = HTML("top", "<h4>Sequential (induction) chemotherapy then RT: current context (NeoRO, December 2026)</h4><ul>"
    "<li>Concurrent chemoradiotherapy improves survival over sequential treatment (Aupérin 2010 meta-analysis on " + L_MAIN + "; Cochrane 2010: HR 0.74, 95% CI 0.62-0.89, on " + L_CONC + "). Induction chemotherapy before concurrent chemoradiotherapy did not help in CALGB 39801 (see " + L_MAIN + ").</li>"
    "<li>Consolidation immunotherapy after <i>sequential</i> chemoradiotherapy: in PACIFIC-5 (concurrent or sequential, 407 patients) durvalumab improved progression-free survival (14.0 vs 6.5 months, HR 0.75, 95% CI 0.58-0.99); in GEMSTONE-301 the sequential subgroup had progression-free survival of 8.1 vs 4.1 months with sugemalimab (HR 0.57, congress report). ESMO 2025 recommends osimertinib after concurrent or sequential chemoradiotherapy for EGFR-mutated disease (LAURA). Full entries are on " + L_MAIN + ".</li>"
    "<li>In CHARTWEL (" + L_RTO + "), an exploratory subgroup given neoadjuvant chemotherapy had better results with accelerated RT (HR 0.48, 95% CI 0.26-0.89).</li>"
    "<li>No new phase III trial or meta-analysis of induction chemotherapy then RT alone vs RT alone was found.</li></ul>")

G_IND = G("top", "Guidelines: sequential chemoradiotherapy (ESMO 2025, ASCO 2022)", [
    ("ESMO 2025:", "for patients not fit for concurrent chemoradiotherapy, sequential chemoradiotherapy or RT alone is recommended as an alternative.", "I, A"),
    ("ESMO 2025:", "durvalumab consolidation for 1 year can also be recommended after sequential chemoradiotherapy.", "III, B"),
    ("ESMO 2025:", "osimertinib consolidation after concurrent or sequential chemoradiotherapy in EGFR-mutated disease.", "I, A"),
    ("ASCO 2022:", "sequential chemoradiotherapy for patients not suitable for concurrent treatment.", ""),
], ESMO_SRC + " ASCO: Daly ME, et al. J Clin Oncol 2022, " + doi("10.1200/JCO.21.02528") + " (read via the "
   + a("https://ascopost.com/issues/february-10-2022/use-of-consolidation-durvalumab-and-adjuvant-osimertinib-among-key-recommendations-in-new-asco-guideline-on-stage-iii-nsclc-treatment", "ASCO Post summary") + ").")

write(IND, "Added a context box on sequential chemoradiotherapy (concurrent vs sequential meta-analyses, consolidation immunotherapy and osimertinib after sequential treatment) and an ESMO 2025/ASCO 2022 guideline box.", D, [IND_BOX, G_IND])

# ======================================================================= RT only page

G_RTO = G("after:Hypofractionated", "Guidelines: RT alone (ESMO 2025, ASTRO 2023)", [
    ("ESMO 2025:", "patients not fit for concurrent chemoradiotherapy: sequential chemoradiotherapy or RT alone.", "I, A"),
    ("ESMO 2025:", "patients who are not candidates for radical RT with or without systemic therapy are managed under the metastatic NSCLC guidelines.", ""),
    ("ASTRO 2023:", "if concurrent chemoradiotherapy cannot be tolerated, options include sequential chemotherapy then RT, or dose-escalated or hypofractionated RT alone.", ""),
], ESMO_SRC + " Simone CB, Bradley J, Chen AB, et al. Pract Radiat Oncol 2023;13(3):195-202, " + doi("10.1016/j.prro.2023.01.005") + " (read at "
   + a("https://mdanderson.elsevierpure.com/en/publications/astro-radiation-therapy-summary-of-the-asco-guideline-on-manageme", "abstract") + ").")

rto_sections = [
    S("after:Hypofractionated", "Hypofractionated RT alone in poor-PS patients (NeoRO, December 2026)", [IYENGAR],
      intro="For elderly patients, daily low-dose carboplatin with 60 Gy improved survival over RT alone in JCOG0301 (see " + L_MAIN + "). Palliative thoracic RT is on " + L_PALL + "."),
    G_RTO,
    S("after:Hyperfractionation", "Modified fractionation: individual patient data meta-analysis (NeoRO, December 2026)", [MAR]),
    S("after:CHART", "CHARTWEL (NeoRO, December 2026)", [CHARTWEL]),
]
write(RTO, "Added the MAR individual-patient meta-analysis of modified fractionation, CHARTWEL, a phase III of 60 Gy in 15 vs 30 fractions in poor-PS patients, and an ESMO 2025/ASTRO 2023 guideline box.", D, rto_sections)
