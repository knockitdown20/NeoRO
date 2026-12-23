#!/usr/bin/env python3
"""NeoRO update file for NSCLC/Early_Stage_Inoperable (December 2026 Thorax update).

Covers SBRT/SABR for early-stage (T1-2N0) NSCLC in medically inoperable or high-risk patients:
randomised trials of SABR vs conventional RT (CHISEL, SPACE, LUSTRE), randomised fractionation
trials (RTOG 0915 with its long-term update, Roswell Park 1 vs 3 fractions), long-term or final
results of the prospective trials the page lists as ongoing (RTOG 0236, RTOG 0813, JCOG0403) and
SUNSET for ultracentral tumours, SABR vs surgery (SABRTooth, revised STARS 5- and 10-year results),
SABR with immunotherapy (I-SABR, KEYNOTE-867, SWOG/NRG S1914, ASTEROID), and guideline boxes
(ASTRO 2017 with the ASCO 2018 endorsement, ESTRO-ACROP 2017, ESMO 2017).

Numbers were read at the sources in each entry's "Read at" line on 2026-12-23
(notes: /home/claude/notes/thorax_early_inop.md).
Run: cd scripts && python3 gen_thorax_early_inop.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-23"
PATH = "NSCLC/Early_Stage_Inoperable"

OPERABLE = wiki("NSCLC/Early_Stage_Operable", "NSCLC: early stage operable")
GUIDE = wiki("NSCLC/Guidelines", "NSCLC guidelines")
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")

# ================================================================ SABR vs conventional RT

CHISEL = E("CHISEL (TROG 09.02; Australia and New Zealand)", "SABR vs standard (conventionally fractionated) RT, inoperable or surgery-declining peripheral stage I NSCLC", [
    "Multicentre phase III, open-label, randomised 2:1 (minimisation by T stage and operability), 11 Australian and 3 New Zealand hospitals, December 2009-June 2015; 101 patients (66 SABR, 35 standard RT). Biopsy-confirmed peripheral T1-T2aN0M0, medically inoperable or declined surgery, ECOG 0-1. SABR 54 Gy in 3 fractions (48 Gy in 4 if the tumour was under 2 cm from the chest wall); standard RT 66 Gy in 33 or 50 Gy in 20 fractions. Primary endpoint: time to local treatment failure (RECIST 1.0).",
    "Ball D, Mai GT, Vinod S, et al. Stereotactic ablative radiotherapy versus standard radiotherapy in stage 1 non-small-cell lung cancer (TROG 09.02 CHISEL): a phase 3, open-label, randomised controlled trial. Lancet Oncol 2019;20(4):494-503. "
    + doi("10.1016/S1470-2045(18)30896-9") + ", " + pm(30770291) + ".",
    ("Outcomes:", [
        "Local progression 9/66 (14%) with SABR vs 11/35 (31%) with standard RT; freedom from local failure HR 0.32 (95% CI 0.13-0.77), p=0.0077; median time to local failure not reached in either arm. Median follow-up for local failure 2.6 years (SABR) and 2.1 years (standard RT).",
        "Overall survival (trial summary): 1 year 90% (83-98%) vs 82% (70-96%); 2 years 79% (69-90%) vs 59% (44-78%); 3 years 66% (55-79%) vs 45% (31-66%). A news report of the paper gave median overall survival as 5 vs 3 years; the overall survival hazard ratio was not read.",
    ]),
    "Toxicity: SABR one grade 4 event (dyspnoea) and seven grade 3 events; standard RT two grade 3 events (chest pain).",
    "Conclusion: in inoperable peripheral stage I NSCLC, SABR gave superior local control without more major toxicity; the authors suggest it should be the treatment of choice in this group.",
], read=[("abstract (EM Consulte)", "https://www.em-consulte.com/article/1285847/stereotactic-ablative-radiotherapy-versus-standard"),
         ("abstract and identifiers (Monash)", "https://research.monash.edu/en/publications/stereotactic-ablative-radiotherapy-versus-standard-radiotherapy-i/"),
         ("trial summary with survival figures (Victorian clinical trials, PDF)", "https://www.clinicaltrialsandresearch.vic.gov.au/__data/assets/pdf_file/0017/171521/The-Clinical-View-of-Research-CHISEL-TROG-0902.pdf"),
         ("news report (Radiology Business)", "https://radiologybusiness.com/topics/medical-imaging/diagnostic-imaging/sabr-improves-survival-early-inoperable-lung-cancer")],
   tags=["Abstract only"])

SPACE = E("SPACE (Nordic; Sweden and Norway)", "SBRT 66 Gy in 3 fractions vs 3D-CRT 70 Gy in 35 fractions, medically inoperable stage I NSCLC", [
    "Randomised phase II, 2007-2011; 102 patients (mean age 74, 60% women, 92% with COPD or cardiovascular disease). SBRT 66 Gy in 3 fractions over 1 week vs 3D-CRT 70 Gy over 7 weeks. Endpoints: efficacy, toxicity and health-related quality of life (HRQL). The SBRT arm had more T2 tumours (p=0.02).",
    "Nyman J, Hallqvist A, Lund JÅ, Brustugun OT, Bergman B, Bergström P, Friesland S, Lewensohn R, Holmberg E, Lax I. SPACE - A randomized study of SBRT vs conventional fractionated radiotherapy in medically inoperable stage I NSCLC. Radiother Oncol 2016;(1):1-8. "
    + doi("10.1016/j.radonc.2016.08.015") + ", " + pm(27600155) + ".",
    ("Outcomes (median follow-up 37 months):", [
        "Progression-free survival at 1, 2 and 3 years 76%, 53% and 42% (SBRT) vs 87%, 54% and 42% (3D-CRT); HR 0.85 (95% CI 0.52-1.36).",
        "Overall survival HR 0.75 (95% CI 0.43-1.30), not significant.",
        "Without progression at study end: 70% (SBRT) vs 59% (3D-CRT), p=0.26.",
    ]),
    "Toxicity: no grade 5 events; pneumonitis (any grade) 19% vs 34% (p=0.26); oesophagitis 8% vs 30% (p=0.006). HRQL: more dyspnoea (p=0.01), chest pain (p=0.02) and cough after 3D-CRT.",
    "Conclusion: no difference in PFS or OS despite prognostic imbalance; SBRT showed a trend to better disease control, better HRQL and less toxicity, and the authors consider it standard treatment for inoperable stage I NSCLC.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/27600155/space-a-randomized-study-of-sbrt-vs-conventional-fractionated-radiotherapy-in-medically-inoperable-stage-i-nsclc"),
         ("DOI record (OUCI)", "https://ouci.dntb.gov.ua/works/4LeN5zVl")], tags=["Randomised phase II", "Abstract only"])

LUSTRE = E("LUSTRE (OCOG; Canada)", "SBRT vs hypofractionated conventional RT 60 Gy in 15 fractions, medically inoperable stage I NSCLC (5 cm or less), peripheral and central", [
    "Multicentre open-label phase III, randomised 2:1, May 2014-January 2020; 233 patients (154 SBRT, 79 CRT); closed early for slow accrual. SBRT 48 Gy in 4 fractions (peripheral) or 60 Gy in 8 fractions (central); CRT 60 Gy in 15 fractions. Primary endpoint: 3-year local control (central adjudication of local failure).",
    "Swaminath A, Parpia S, Wierzbicki M, Kundapur V, Faria S, Okawara GS, et al. Stereotactic vs hypofractionated radiotherapy for inoperable stage I non-small cell lung cancer: the LUSTRE phase 3 randomized clinical trial. JAMA Oncol 2024;10(11):1571-1575. "
    + doi("10.1001/jamaoncol.2024.3089") + ", " + pm(39298144) + ".",
    ("Outcomes (median follow-up 36.1 months):", [
        "3-year local control 87.6% (95% CI 81.9-93.4%) with SBRT vs 81.2% (71.9-90.5%) with CRT; HR 0.61 (0.31-1.20), p=0.15.",
        "3-year event-free survival 49.1% vs 47.5%, HR 1.02 (0.72-1.45), p=0.87; 3-year overall survival 63.5% vs 68.4%, HR 1.18 (0.80-1.76), p=0.40.",
    ]),
    "Toxicity: minimal acute toxicity. Late grade 3-4: SBRT 5/45 (11%) central and 2/109 (1.8%) peripheral; CRT 1/19 (5%) central and 1/60 (2%) peripheral. One SBRT patient with an ultracentral tumour died of haemoptysis, possibly treatment related.",
    "Conclusion: no significant difference in local control, with limited severe toxicity including central tumours; further research is needed to show whether SBRT is more effective than CRT.",
], read=[("journal page (JAMA Oncology)", "https://jamanetwork.com/journals/jamaoncology/fullarticle/2823972"),
         ("summary of the paper (ASCO Post)", "https://ascopost.com/articles/2024/10-october/stereotactic-vs-hypofractionated-radiotherapy-for-inoperable-stage-i-nsclc/")],
   tags=["Closed early: 233 patients", "Figures from a journal news summary"])

# ================================================================ fractionation RCTs

RTOG0915 = E("RTOG 0915 / NCCTG N0927 (NRG Oncology)", "SBRT 34 Gy in 1 fraction vs 48 Gy in 4 fractions, medically inoperable peripheral stage I NSCLC", [
    "Randomised phase II; 94 accrued, 84 analysable (34 Gy x1: 39; 48 Gy in 4: 45). Primary endpoint: protocol-specified grade 3 or higher adverse events at 1 year.",
    "Primary report: Videtic GM, Hu C, Singh AK, et al. NRG Oncology RTOG 0915 (NCCTG N0927): a randomized phase II study comparing 2 stereotactic body radiation therapy (SBRT) schedules for medically inoperable patients with stage I peripheral non-small cell lung cancer. Int J Radiat Oncol Biol Phys 2015;93(4):757-764. "
    + doi("10.1016/j.ijrobp.2015.07.2260") + ", " + pm(26530743) + ".",
    ("Primary report (median follow-up 30.2 months):", [
        "Grade 3 or higher adverse events at 1 year 4/39 (10.3%; 95% CI 2.9-24.2%) vs 6/45 (13.3%; 5.1-26.8%).",
        "1-year primary tumour control 97.0% vs 92.7%; 2-year overall survival 61.3% vs 77.7%; 2-year disease-free survival 56.4% vs 71.1% (overlapping CIs; not powered for survival).",
    ]),
    "Long-term report: Videtic GM, Paulus R, Singh AK, Chang JY, Parker W, Olivier KR, et al. Long-term follow-up on NRG Oncology RTOG 0915 (NCCTG N0927). Int J Radiat Oncol Biol Phys 2019;103(5):1077-1084. "
    + doi("10.1016/j.ijrobp.2018.11.051") + ", " + pm(30513377) + ".",
    ("Long-term report (median follow-up 4.0 years; 6.0 years in survivors; exploratory, no formal comparisons):", [
        "5-year overall survival 29.6% (34 Gy x1) vs 41.1% (48 Gy in 4); 5-year PFS 19.1% vs 33.3%; median survival about 4 years in both arms.",
        "5-year primary tumour failure 10.6% vs 6.8%.",
        "Grade 3 or higher treatment-related toxicity 2.6% (1/39) vs 11.1% (5/45); no new late grade 4-5 events.",
    ]),
    "Conclusion: 34 Gy in 1 fraction met the prespecified criteria; the authors consider single-fraction SBRT a reasonable option, with a larger trial needed for survival.",
], read=[("primary report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4744654"),
         ("long-term report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6454873")], tags=["Randomised phase II"])

ROSWELL = E("Roswell Park / Cleveland Clinic / SUNY Upstate (Singh 2019)", "SBRT 30 Gy in 1 fraction vs 60 Gy in 3 fractions, medically inoperable peripheral T1-2N0 NSCLC", [
    "Randomised multi-institution phase II, stratified by performance status, September 2008-April 2015; 98 patients. Primary endpoint: CTCAE thoracic grade 3 or higher adverse events; secondary: local control, PFS, OS and quality of life.",
    "Singh AK, Gomez-Suescun JA, Stephans KL, Bogart JA, Hermann GM, Tian L, Groman A, Videtic GM. One versus three fractions of stereotactic body radiation therapy for peripheral stage I to II non-small cell lung cancer: a randomized, multi-institution, phase 2 trial. Int J Radiat Oncol Biol Phys 2019;105(4):752-759.",
    ("Outcomes (median follow-up 53.8 months; 10 lost to follow-up, 1 vs 9):", [
        "Thoracic grade 3 adverse events 8 (16%) with 1 fraction vs 6 (12%) with 3 fractions; no grade 4-5 events.",
        "Local control, PFS and OS did not differ (p=0.68, 0.86 and 0.94).",
        "At 6 months, better social functioning (p=0.006) and less dyspnoea (p=0.016) with 1 fraction.",
    ]),
    "A long-term report was published in 2026 (Int J Radiat Oncol Biol Phys); a news summary states no meaningful differences in survival, recurrence or side effects, but its figures were not read.",
    "Conclusion: 30 Gy in 1 fraction was equivalent to 60 Gy in 3 fractions for toxicity, local control, PFS and OS, with quality-of-life measures favouring 1 fraction.",
], read=[("abstract (University at Buffalo)", "https://researchconnect.buffalo.edu/en/publications/one-versus-three-fractions-of-stereotactic-body-radiation-therapy/"),
         ("2026 long-term report, news summary (ASCO Post)", "https://ascopost.com/articles/2026/04-april/patients-with-lung-cancer-may-safely-receive-adequate-sbrt-dosage-in-one-treatment/")],
   tags=["Randomised phase II", "Abstract only"])

# ================================================================ prospective single-arm trials (results of trials listed as ongoing)

RTOG0236 = E("RTOG 0236 long-term results (NRG Oncology)", "SBRT 54 Gy in 3 fractions, medically inoperable peripheral T1-2N0 NSCLC", [
    "Single-arm multicentre phase II; 59 enrolled, 55 evaluable (the 3-year report is described in the wikibook text below).",
    "Timmerman RD, Hu C, Michalski JM, Bradley JC, Galvin J, Johnstone DW, Choy H. Long-term results of stereotactic body radiation therapy in medically inoperable stage I non-small cell lung cancer. JAMA Oncol 2018;4(9):1287-1288. "
    + doi("10.1001/jamaoncol.2018.1258") + ", " + pm(29852036) + ".",
    ("5-year outcomes (median follow-up 48 months; 86.4 months in the 7 living patients):", [
        "Primary tumour failure 7.3% (95% CI 2.3-16.3%); local failure (primary tumour and involved lobe) 20.0% (10.6-31.6%); regional 10.9% (4.3-20.9%); locoregional 25.5% (14.7-37.6%); disseminated 23.6% (13.3-35.6%).",
        "Disease-free survival 25.5% (14.9-37.4%), median 3.0 years; overall survival 40.0% (27.1-52.5%), median 4.0 years (2.5-5.3).",
    ]),
    "Toxicity: grade 3 27.3% (15 patients), grade 4 3.6% (2), no treatment-related grade 5.",
    "Conclusion: with longer follow-up more recurrences appeared, mainly in untreated parts of the chest, and distant spread became the main failure pattern; few new high-grade toxicities.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6117101")], tags=["Single-arm phase II"])

RTOG0813 = E("RTOG 0813 (NRG Oncology)", "5-fraction SBRT dose escalation (10 to 12 Gy per fraction), medically inoperable centrally located T1-2N0 NSCLC (5 cm or less)", [
    "Seamless phase I/II; 120 patients, 2009-2013; biopsy-proven, PET-staged. Dose-limiting toxicity (DLT): treatment-related grade 3 or worse within the first year.",
    "Bezjak A, Paulus R, Gaspar LE, Timmerman RD, Straube WL, Ryan WF, et al. Safety and efficacy of a five-fraction stereotactic body radiotherapy schedule for centrally located non-small-cell lung cancer: NRG Oncology/RTOG 0813 trial. J Clin Oncol 2019;37(15):1316-1325. "
    + doi("10.1200/JCO.18.00622") + ", " + pm(30943123) + ".",
    ("Outcomes (median follow-up 37.9 months):", [
        "Five DLTs; maximum tolerated dose 12.0 Gy per fraction (60 Gy in 5), probability of DLT 7.2% (95% CI 2.8-14.5%).",
        "2-year rates in the 71 evaluable patients of the 11.5 and 12.0 Gy cohorts: local control 89.4% (90% CI 81.6-97.4%) and 87.9% (78.8-97.0%); overall survival 67.9% (95% CI 50.4-80.3%) and 72.7% (54.1-84.8%); PFS 52.2% (35.3-66.6%) and 54.5% (36.3-69.6%).",
    ]),
    "Conclusion: high tumour control and outcomes comparable to peripheral early-stage tumours in an elderly, comorbid population.",
], read=[("abstract (Duke Scholars)", "https://scholars.duke.edu/publication/1529411")], tags=["Phase I/II", "Abstract only"])

JCOG0403 = E("JCOG0403 (Japan Clinical Oncology Group)", "SBRT 48 Gy in 4 fractions (at isocentre) for operable and inoperable T1N0M0 NSCLC", [
    "Single-arm phase II, 15 institutions, July 2004-November 2008; 169 registered, 164 eligible (100 inoperable, 64 operable); median age 78. Primary endpoint: 3-year overall survival.",
    "Prospective trial of stereotactic body radiation therapy for both operable and inoperable T1N0M0 non-small cell lung cancer: Japan Clinical Oncology Group study JCOG0403. Int J Radiat Oncol Biol Phys 2015;93(5) (authors and pages not read).",
    ("Outcomes:", [
        "Inoperable: 3-year overall survival 59.9% (95% CI 49.6-68.8%); grade 3 toxicity in 10, grade 4 in 2, no grade 5.",
        "Operable: 3-year overall survival 76.5% (64.0-85.1%); grade 3 toxicity in 5, no grade 4-5.",
    ]),
    "Conclusion: SBRT is effective with low rates of severe toxicity; a standard treatment for inoperable and a promising alternative to surgery for operable T1N0 NSCLC.",
], read=[("abstract record (OSTI)", "https://www.osti.gov/biblio/22645026")], tags=["Single-arm phase II", "Abstract only"])

SUNSET = E("SUNSET (Canada, 5 institutions; NCT03306680)", "SBRT 60 Gy in 8 fractions for ultracentral NSCLC", [
    "Prospective dose-finding trial (time-to-event continual reassessment), March 2018-April 2021; 30 patients, all treated with the starting dose 60 Gy in 8 daily fractions. Maximum tolerated dose defined as 30% or less grade 3-5 treatment-related toxicity within 2 years. Non-randomised; listed because no randomised trial addresses ultracentral tumours.",
    "Giuliani ME, Filion E, Faria S, et al. (last author Palma DA). Stereotactic radiation for ultra-central non-small cell lung cancer: a safety and efficacy trial (SUNSET). Int J Radiat Oncol Biol Phys 2024 (online 12 April). " + pm(38614279) + ".",
    "Outcomes: grade 3-5 toxicity 2/30 (6.7%): one grade 3 dyspnoea and one grade 5 pneumonia (background interstitial lung disease on CT). 3-year local control 89.6% (95% CI 71.2-96.5%); 3-year overall survival 72.5% (52.3-85.3%).",
    "Conclusion: 60 Gy in 8 fractions with a moderate hotspot gave excellent control of ultracentral tumours with a favourable adverse event rate.",
], read=[("abstract (theMednet)", "https://themednet.org/publications/stereotactic-radiation-for-ultra-central-non-small-cell-lung-cancer-a-safety-and-efficacy-trial-sunset")],
   tags=["Non-randomised", "Abstract only"])

# ================================================================ SABR vs surgery

SABRTOOTH = E("SABRTooth (UK)", "SABR vs surgery, peripheral stage I NSCLC at higher risk of surgical complications (feasibility RCT)", [
    "Multicentre open-label randomised feasibility study, 1:1; planned 54 patients. Of 318 considered and 106 eligible, 24 were randomised (14 SABR, 10 surgery), 1.7 per month against a target of 3. 15/24 received the allocated treatment: 12/14 SABR, 3/10 surgery (most declined surgery and chose SABR).",
    "Franks KN, McParland L, Webster J, Baldwin DR, Sebag-Montefiore D, Evison M, et al. SABRTOOTH: a randomised controlled feasibility study of stereotactic ablative radiotherapy (SABR) with surgery in patients with peripheral stage I non-small cell lung cancer considered to be at higher risk of complications from surgical resection. Eur Respir J 2020;56(5):2000118.",
    "Conclusion: a phase III RCT randomising higher-risk patients between SABR and surgery is not feasible in the NHS; patients' prior treatment preferences (41% preferred non-surgical treatment, 18% surgery) were the main barrier.",
], read=[("accepted manuscript (White Rose)", "https://eprints.whiterose.ac.uk/162912/13/SABRTOOTH_ARTICLE_ERJ_Resubmission_FINAL_clean2.pdf")], tags=["Feasibility RCT"])

STARS = E("Revised STARS (MD Anderson; NCT02357992)", "SABR (single arm) vs a propensity-matched prospective cohort treated with VATS lobectomy and mediastinal node dissection, operable stage I NSCLC", [
    "Single-arm prospective non-inferiority trial after the randomised STARS was closed for poor accrual (the pooled STARS/ROSEL analysis is described in the wikibook text below); 80 SABR patients (tumours 3 cm or less, N0) vs 80 propensity-matched patients from an institutional prospective surgical registry. SABR 54 Gy in 3 fractions (peripheral) or 50 Gy in 4 fractions with a simultaneous boost to 60 Gy (central). Primary endpoint: 3-year overall survival. Not randomised.",
    "Chang JY, Mehran RJ, Feng L, Verma V, Liao Z, Welsh JW, et al. Stereotactic ablative radiotherapy for operable stage I non-small-cell lung cancer (revised STARS): long-term results of a single-arm, prospective trial with prespecified comparison to surgery. Lancet Oncol 2021;22(10):1448-1457. "
    + doi("10.1016/S1470-2045(21)00401-0") + ", " + pm(34529930) + ".",
    ("5-year report (follow-up 5.1 years):", [
        "Overall survival 91% (95% CI 85-98%) at 3 years in both groups; 5 years 87% (79-95%) SABR vs 84% (76-93%) surgery; HR 0.858 (0.446-1.651), p=0.65; non-inferiority met.",
        "5-year PFS 77% vs 80% (p=0.57); 5-year regional recurrence 12.5% vs 2.7% (p=0.017); local 6.3% vs 1.3% (p=0.1); distant 8.8% vs 4.0% (p=0.19).",
        "SABR toxicity: no grade 4-5; one grade 3 dyspnoea.",
    ]),
    ("10-year report (ASTRO 2025, abstract 268; median follow-up 8.3 years):", [
        "Median overall survival not reached (SABR) vs 11.4 years (surgery), HR 0.77 (95% CI 0.42-1.44), p=0.417; overall survival 81% vs 69% at 7 years and 69% (59-82%) vs 66% (55-78%) at 10 years.",
        "10-year lung cancer-specific survival 92% vs 89%, HR 0.95 (0.31-2.94); recurrence-free survival 57% vs 65%, HR 1.17 (0.67-2.04).",
        "SABR: no treatment-related hospitalisations or deaths.",
    ]),
    "Conclusion: SABR was non-inferior to lobectomy for overall survival in operable stage IA NSCLC; up to a third of patients still developed recurrences. Surgical trials are on " + OPERABLE + ".",
], read=[("5-year report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8521627"),
         ("review with recurrence figures (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8789709/"),
         ("10-year results (ASCO Post)", "https://ascopost.com/articles/2025/10-october/sabr-may-be-comparable-to-surgery-for-early-stage-nsclc/"),
         ("10-year results (ASTRO news release)", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/ten-year-clinical-trial-report-finds-radiation-comparable-to-surgery-for-early-stage-nsclc")],
   tags=["Non-randomised (propensity-matched comparison)", "10-year results: congress report only"])

# ================================================================ SABR with immunotherapy

ISABR = E("I-SABR (MD Anderson; NCT03110978)", "SABR alone vs SABR with nivolumab, early-stage (T1-3N0M0, 7 cm or less) or isolated lung parenchymal recurrent NSCLC", [
    "Open-label randomised phase II at three MD Anderson hospitals; 156 randomised, 141 received the assigned treatment. SABR 50 Gy in 4 fractions (boost to 60 Gy) or, for some central tumours, 70 Gy in 10 fractions (boost to 80 Gy). Nivolumab 480 mg every 4 weeks for 4 cycles from the day of (or within 36 hours of) the first SABR fraction (early patients: 240 mg every 2 weeks for up to 7 cycles). Primary endpoint: 4-year event-free survival (EFS).",
    "Chang JY, Lin SH, Dong W, Liao Z, Gandhi SJ, Gay CM, et al. Stereotactic ablative radiotherapy with or without immunotherapy for early-stage or isolated lung parenchymal recurrent node-negative non-small-cell lung cancer: an open-label, randomised, phase 2 trial. Lancet 2023;402(10405):871-881. "
    + doi("10.1016/S0140-6736(23)01384-3") + ", " + pm(37478883) + ".",
    ("Outcomes (median follow-up 33 months):", [
        "4-year EFS 77% (95% CI 66-91%) with SABR and nivolumab vs 53% (42-67%) with SABR alone; per-protocol HR 0.38 (0.19-0.75), p=0.0056; intention-to-treat HR 0.42 (0.22-0.80), p=0.0080.",
        "Overall survival not yet reported.",
    ]),
    "Toxicity: no grade 3 events attributed to SABR; grade 3 immune-related events in 10 patients (15%) with nivolumab; no grade 3 pneumonitis and no grade 4-5 events.",
    "Conclusion: adding nivolumab improved EFS; the authors called for phase III confirmation. The phase III trials below did not confirm a benefit.",
], read=[("author manuscript (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10529504"),
         ("summary (ESMO)", "https://www.esmo.org/oncology-news/sabr-with-immunotherapy-significantly-improves-event-free-survival-in-patients-with-newly-diagnosed-early-stage-or-isolated-parenchymal-recurrent-node-negative-nsclc")],
   tags=["Randomised phase II"])

KN867 = E("KEYNOTE-867 (MSD; NCT03924869)", "SBRT with pembrolizumab vs SBRT with placebo, unresected (inoperable or surgery-declining) stage I-II NSCLC", [
    "Randomised 1:1, double-blind, placebo-controlled phase III; 448 patients (227 pembrolizumab, 221 placebo). SBRT to the primary tumour over 2 weeks or less from day 1 of cycle 1 (most common regimen 50 Gy in 5 fractions); pembrolizumab 200 mg or placebo every 3 weeks for up to 17 cycles. Primary endpoint: EFS by blinded independent central review; OS secondary.",
    "Jabbour SK, et al. J Clin Oncol, published online 28 October 2026. " + doi("10.1200/JCO-26-00404") + ".",
    ("Outcomes (first interim analysis, data cutoff 11 June 2024, median follow-up 20.6 months):", [
        "Median EFS 31.2 vs 28.3 months, HR 0.92 (95% CI 0.69-1.24), p=0.29.",
        "Median OS 54.7 months (33.5-not reached) vs not reached, HR 1.33 (0.93-1.90); not formally tested.",
    ]),
    "Toxicity: grade 3-5 treatment-related adverse events 20.4% vs 3.7%; discontinuation for toxicity 15.9% vs 2.3%; all 5 treatment-related deaths (2.2%) in the pembrolizumab arm.",
    "The trial was stopped in August 2024 on the benefit-risk profile and all study treatment discontinued. Conclusion: adding pembrolizumab to SBRT did not improve EFS or OS and increased toxicity.",
], read=[("report of the publication (ASCO Post)", "https://www.ascopost.com/articles/2026/11-november/keynote-867-immunotherapy-should-not-be-combined-with-sbrt-in-unresected-early-stage-nsclc/"),
         ("report of the publication (Targeted Oncology)", "https://www.targetedonc.com/view/pembrolizumab-sbrt-early-stage-nsclc-keynote-867-phase-3")],
   tags=["Stopped early after the first interim analysis", "Figures from a secondary report"])

S1914 = E("SWOG/NRG S1914 (NCT04214262)", "SBRT with induction and consolidation atezolizumab vs SBRT alone, high-risk early-stage NSCLC, inoperable or surgery-declining", [
    "Multicentre open-label superiority phase III, 146 US institutions; 417 randomised (210 vs 207), 402 in the modified intention-to-treat population (planned 480). Atezolizumab 1200 mg every 21 days for up to 8 cycles, before, during and after SBRT. Accrual closed early when the first interim analysis met futility criteria for both PFS and OS.",
    "Daly ME, Simone CB II, Redman MW, et al. Induction and consolidation atezolizumab with stereotactic body radiation therapy versus radiation alone in high-risk, early-stage non-small-cell lung cancer (SWOG/NRG S1914): a multicentre, open-label, superiority, phase 3, randomised controlled trial. Lancet 2026;408(10562):1313-1325.",
    ("Outcomes (updated analysis, data cutoff 6 March 2026, median follow-up 24.8 months, 92 deaths):", [
        "OS HR 1.04 (95% CI 0.69-1.58), one-sided p=0.58; 2-year OS 82% in both arms.",
        "PFS HR 0.93 (0.66-1.31), one-sided p=0.34; 2-year PFS 66% (atezolizumab) vs 67% (SBRT alone).",
    ]),
    "Toxicity: grade 3 or higher treatment-related adverse events 12% (24/193) vs 3% (5/194), difference 9.9% (95% CI 4.7-15.0%), p<0.001; two fatal respiratory events with atezolizumab.",
    "Conclusion: together with other recent trials, the data do not support routine immunotherapy with SBRT in early-stage NSCLC; SBRT alone remains the standard. The enrolled population was relatively low risk.",
], read=[("report of the publication (Oncology News Central)", "https://www.oncologynewscentral.com/lung-cancer/atezolizumab-sbrt-early-stage-nsclc-research-recap"),
         ("report of the publication (OncoDaily)", "https://oncodaily.com/immune-oncology/s1914-trial")],
   tags=["Closed early for futility", "Figures from a secondary report"])

ASTEROID = E("ASTEROID (Nordic; NCT03446547)", "SBRT alone vs SBRT followed by durvalumab, peripheral stage I-IIA (T1-2N0, 5 cm or less) NSCLC", [
    "Open-label randomised phase II; 106 enrolled (efficacy: 55 vs 49). SBRT about 66 Gy in 3-4 fractions; durvalumab 1500 mg every 4 weeks for up to 12 months starting within 1 week of SBRT. Primary endpoint: time to progression.",
    "Hallqvist A, et al. European Lung Cancer Congress 2026, abstract 221MO.",
    "Outcomes: progression in 10/55 (SBRT alone) vs 3/49 (with durvalumab), p=0.045 (competing-risk p=0.033); DFS p=0.41; OS p=0.84 (not powered for survival). No hazard ratios reported.",
    "Toxicity: any-grade treatment-related adverse events 42.6% vs 40.1%; with durvalumab, skin reactions 55.1%, pruritus 26.5%, raised liver enzymes 24.4%.",
], read=[("congress report (Targeted Oncology)", "https://www.targetedonc.com/view/asteroid-durvalumab-plus-sbrt-cuts-progression-in-early-stage-nsclc")],
   tags=["Randomised phase II", "Congress report only"])

# ================================================================ boxes

WHATSNEW = HTML("top", "<h4>What's new since the wikibook text (NeoRO, December 2026)</h4><ul>"
    "<li>Three randomised trials have compared SABR with conventionally fractionated or hypofractionated RT: CHISEL (phase III) showed better local control with SABR; SPACE (randomised phase II) and LUSTRE (phase III, closed early) showed no significant difference in their primary endpoints, with less oesophagitis and better quality of life with SBRT in SPACE.</li>"
    "<li>Single-fraction SBRT (34 Gy or 30 Gy) gave outcomes similar to multi-fraction schedules in two randomised phase II trials (RTOG 0915, Roswell Park).</li>"
    "<li>Results are now available for the trials the page lists as ongoing (TROG 09.02, SPACE, RTOG 0915, RTOG 0813, JCOG0403, and the pooled STARS/ROSEL analysis), plus 5-year RTOG 0236 data.</li>"
    "<li>Adding immunotherapy to SBRT improved EFS in the randomised phase II I-SABR trial, but two phase III trials (KEYNOTE-867, SWOG/NRG S1914) showed no EFS, PFS or OS benefit and more toxicity.</li>"
    "<li>See the evidence boxes under Published Evidence and the guideline box under Stereotactic Body Radiation Therapy; surgical trials are on " + OPERABLE + ".</li></ul>")

ONGOING = HTML("after:Ongoing_Trials", "<p><b>Status, December 2026 (NeoRO):</b> ROSEL and STARS closed for poor accrual (pooled analysis below; a revised single-arm STARS trial is in the box under Published Evidence); "
    "TROG 09.02 (CHISEL), SPACE, RTOG 0915, RTOG 0813 and JCOG0403 have reported (see the boxes under Published Evidence). "
    "The Veterans Affairs VALOR trial (SBRT vs surgery, target 670 patients) had no published results at the time of this update; the UK SABRTooth feasibility study showed that randomising higher-risk patients between SABR and surgery was not feasible.</p>")

SEC_RCT = S("after:Published_Evidence", "Randomised trials: SABR vs conventional or hypofractionated RT (NeoRO, December 2026)",
            [CHISEL, SPACE, LUSTRE],
            intro="Randomised evidence in medically inoperable (or surgery-declining) stage I NSCLC.")
SEC_FX = S("after:Published_Evidence", "Randomised trials of SBRT fractionation (NeoRO, December 2026)", [RTOG0915, ROSWELL])
SEC_PROSP = S("after:Published_Evidence", "Final and long-term results of prospective SBRT trials (NeoRO, December 2026)",
              [RTOG0236, RTOG0813, JCOG0403, SUNSET],
              intro="Non-randomised trials, listed because the page cites them as ongoing (RTOG 0813, JCOG0403) or describes earlier results (RTOG 0236), and because no randomised trial addresses ultracentral tumours (SUNSET).")
SEC_SURG = S("after:Published_Evidence", "SABR vs surgery (NeoRO, December 2026)", [STARS, SABRTOOTH],
             intro="No completed, fully accrued randomised trial has compared SABR with surgery; the pooled STARS/ROSEL analysis is described in the wikibook text below.")
SEC_IO = S("after:Published_Evidence", "SBRT with immunotherapy (NeoRO, December 2026)", [KN867, S1914, ISABR, ASTEROID])

GUIDE_BOX = G("after:Stereotactic_Body_Radiation_Therapy_(SBRT)", "Guidelines: SBRT for early-stage NSCLC", [
    ("ASTRO 2017, operable patients:", "evaluation by a thoracic surgeon, preferably in a multidisciplinary setting (strong, moderate). Standard operative risk (anticipated operative mortality under 1.5%): SBRT not recommended as an alternative to surgery outside trials; lobectomy with systematic mediastinal node evaluation remains recommended (strong, high). High operative risk (sublobar resection candidates): discussing SBRT as an alternative is encouraged (conditional, moderate).", ""),
    ("ASTRO 2017, central tumours:", "avoid 3-fraction regimens (strong, high); 4-5 fractions with volumetric and maximum dose constraints; if SBRT is too risky, 6-15 fraction hypofractionated RT may be considered (conditional, moderate). Tumours near the proximal bronchial tree, heart or pericardium: 4-5 fractions within prospective constraints (strong, low).", ""),
    ("ASTRO 2017, other situations:", "tumours over 5 cm: SBRT appropriate (conditional, low). Biopsy before SBRT when possible (strong, high); SBRT without biopsy after multidisciplinary consensus when biopsy is refused, non-diagnostic or too risky (strong, moderate). Synchronous multiple primaries: SBRT may be curative (conditional, low); metachronous: recommended (strong, moderate); after pneumonectomy (conditional, low). T1-2 tumours abutting the chest wall: offer SBRT with counselling about chest wall toxicity (strong, high); cT3 chest wall invasion (conditional, low). Salvage after prior RT, SBRT or sublobar resection: individualised selection (strong or conditional, low).", ""),
    ("ASCO 2018 endorsement of ASTRO:", "endorsed with qualifications: no universally accepted definition of high operative risk (ASTRO's mortality threshold was not adopted); PET-CT and invasive mediastinal/hilar staging for central tumours and multiple primaries; SBRT without tissue diagnosis after multidisciplinary consensus; decision on cT3 chest wall tumours deferred pending data.", ""),
    ("ESTRO-ACROP 2017 (peripheral tumours):", "3 x 15 Gy for peripheral lesions; 4 x 12 Gy for lesions with broad chest wall contact, with PTV D95-D99 and Dmax constraints of about 125-150%; 3 x 18 Gy may be considered for patients without severe comorbidity and with favourable expected survival. Agreement by more than 50% of institutions on 72% of 114 items.", ""),
    ("ESMO 2017:", "SABR/SBRT is the treatment of choice in stage I at a biologically equivalent tumour dose of 100 Gy or more to the encompassing isodose (III, A); low toxicity in peripheral tumours in elderly and COPD patients (III, A); for medically inoperable patients with tumours over 5 cm and/or moderately central location, radical RT with more conventional or accelerated schedules (III, A); FDG-PET when recurrence after SABR is suspected on CT (III, B); salvage surgery may be offered for complications after SABR (V, B). An updated ESMO guideline was published in 2025 (Ann Oncol 2025;36(11):1245-1262) but its text could not be read for this update.", ""),
],
    "Sources: Videtic GMM, Donington J, Giuliani M, et al. Stereotactic body radiation therapy for early-stage non-small cell lung cancer: executive summary of an ASTRO evidence-based guideline. Pract Radiat Oncol 2017;7(5):295-301. "
    + doi("10.1016/j.prro.2017.04.014") + ", " + pm(28596092) + " (recommendations and grades read at "
    + a("https://guidelinecentral.com/guideline/8682", "Guideline Central") + "). "
    "Schneider BJ, Daly ME, Kennedy EB, et al. ASCO endorsement of the ASTRO evidence-based guideline. J Clin Oncol 2018;36:710-719. " + doi("10.1200/JCO.2017.74.9671")
    + " (qualifications read in " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5906265", "Cornwell 2018 editorial") + "). "
    "Guckenberger M, Andratschke N, Dieckmann K, et al. ESTRO ACROP consensus guideline on implementation and practice of SBRT for peripherally located early stage NSCLC. Radiother Oncol 2017;124(1):11-17. "
    + doi("10.1016/j.radonc.2017.05.012") + " (" + a("https://repub.eur.nl/pub/108712", "abstract") + "). "
    "Postmus PE, Kerr KM, Oudkerk M, et al. Early and locally advanced NSCLC: ESMO Clinical Practice Guidelines. Ann Oncol 2017;28(suppl 4):iv1-iv21 ("
    + a("https://www.esmo.org/content/download/129682/2437285/1/Clinical-Practice-Guidelines-Slideset-Early-and-Locally-Advanced-Non-Small-Cell-Lung-Cancer-NSCLC.pdf", "ESMO slide set") + "). See also " + GUIDE + ".")

write(PATH,
      "Added the SABR vs conventional RT trials (CHISEL, SPACE, LUSTRE), SBRT fractionation RCTs (RTOG 0915 with long-term data, Roswell Park), long-term or final results of RTOG 0236, RTOG 0813, JCOG0403 and SUNSET, SABR vs surgery (revised STARS 5- and 10-year, SABRTooth), SBRT with immunotherapy (KEYNOTE-867, SWOG/NRG S1914, I-SABR, ASTEROID), and ASTRO/ASCO, ESTRO-ACROP and ESMO guideline recommendations.",
      D, [WHATSNEW, ONGOING, GUIDE_BOX] + [SEC_IO, SEC_SURG, SEC_PROSP, SEC_FX, SEC_RCT])  # boxes at one heading are inserted in reverse order
