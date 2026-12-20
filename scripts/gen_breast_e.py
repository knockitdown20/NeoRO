"""Breast topic E: metastatic, oligometastatic and recurrent breast cancer (December 2026).

Covers locoregional treatment of the primary in de novo stage IV disease, metastasis-directed therapy for
oligometastatic and oligoprogressive disease, bone and brain metastases (brief), and isolated locoregional
recurrence. Numbers were read at the sources in each "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/E_metastatic.md).
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401

# ---------------------------------------------------------------------------------------------------------------
# A. Locoregional treatment of the primary tumour in de novo stage IV disease
# ---------------------------------------------------------------------------------------------------------------

TATA = E("Tata Memorial (India)", "locoregional treatment (surgery then RT) vs none after response to front-line chemotherapy", [
    "Randomized, open-label, single centre (NCT00193778). Previously untreated women aged 65 or younger with de novo metastatic breast cancer and an objective response to front-line chemotherapy; 350 randomised 1:1 (173 locoregional treatment, 177 none), February 2005 to January 2013. Primary endpoint overall survival. RT doses not reported here.",
    ("2015 -- full report: Badwe R, Hawaldar R, Nair N, et al. Lancet Oncol 2015;16(13):1380-1388. " + doi("10.1016/S1470-2045(15)00135-7") + ", " + pm(26363985) + ". Median follow-up 23 months (IQR 12.2-38.7); 235 deaths.", [
        "Outcome: median overall survival 19.2 months (95% CI 15.98-22.46) with locoregional treatment vs 20.5 months (16.96-23.98) without; HR 1.04 (95% CI 0.81-1.34; p=0.79). 2-year overall survival 41.9% vs 43.0%.",
        "Secondary endpoints (from later reviews, not the primary paper): locoregional PFS HR 0.16 favouring locoregional treatment; distant PFS HR 1.42 (95% CI 1.08-1.86), worse with locoregional treatment.",
        "Toxicity: the only adverse event reported was a surgical wound infection in one patient.",
        "Conclusion: no evidence that locoregional treatment of the primary affects overall survival in women who respond to front-line chemotherapy; it should not be part of routine practice.",
    ]),
], read=[("PubMed abstract", "https://www.pubmed.gov/26363985/"),
         ("EM-consulte abstract", "https://em-consulte.com/article/1006622/locoregional-treatment-versus-no-treatment-of-the-"),
         ("secondary endpoints (Tsukioki 2020 review, PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8798833")],
   tags=["Abstract only"])

MF0701 = E("MF07-01 (Turkey)", "upfront locoregional treatment then systemic therapy vs systemic therapy alone", [
    "Randomized, multicentre phase III (NCT00557986), randomised at diagnosis before any systemic therapy, treatment-naive stage IV. In the locoregional arm 74% had mastectomy with axillary dissection and 38% had post-mastectomy RT. Primary endpoint 36-month survival.",
    ("2021 -- 10-year follow-up: Soran A, Ozmen V, Ozbas S, et al. J Am Coll Surg 2021;233(6):742-752. " + doi("10.1016/j.jamcollsurg.2021.08.686") + ", " + pm(34530124) + ". 278 randomised, 265 in the final analysis; median follow-up not reported here.", [
        "Outcome: 10-year overall survival 19% (95% CI 13-28%) with locoregional treatment vs 5% (2-12%) with systemic therapy alone; median survival 46 vs 35 months; HR 0.71 (95% CI 0.59-0.86); p=0.0003.",
        "Conclusion: locoregional treatment followed by systemic therapy gave a 14% higher chance of 10-year survival and should be presented when discussing treatment options.",
    ]),
    ("2018 -- Soran A, et al. Ann Surg Oncol 2018;25(11):3141-3149. " + doi("10.1245/s10434-018-6494-6") + ", " + pm(29777404) + ". 274 patients (138 vs 136). Median follow-up 40 months in the abstract; the accompanying editorial gives 54.5 months.", [
        "Outcome: no improvement in 36-month survival (primary endpoint). With longer follow-up, HR for death 0.66 (95% CI 0.49-0.88; p=0.005); 5-year overall survival 41.6% vs 24.4% (from the editorial). Locoregional progression 1% vs 11% (p=0.001).",
        "Unplanned subgroups favouring locoregional treatment: ER/PR-positive HR 0.64 (0.46-0.91; the editorial gives 0.63), HER2-negative 0.64 (0.45-0.91), age under 55 0.57 (0.38-0.86), solitary bone-only metastasis 0.47 (0.23-0.98). Patients with multiple lung or liver metastases did worse with locoregional treatment.",
        "Toxicity: 30-day mortality 1.4% vs 1.5%.",
        "Limitations named in the editorial (Barbie TU, Golshan M. Ann Surg Oncol 2018;25:3109-3111, " + doi("10.1245/s10434-018-6664-6") + "): more triple-negative patients in the systemic therapy arm, unplanned analyses and lead-time bias.",
    ]),
    "The book cites only the 2013 congress abstract, which reported no significant difference.",
], read=[("2021 abstract (PubMed)", "https://www.pubmed.gov/34530124/"),
         ("2021 abstract (Istanbul University)", "https://avesis.istanbul.edu.tr/yayin/74604afc-af33-420b-a7f0-f691b69236fe/primary-surgery-with-systemic-therapy-in-patients-with-de-novo-stage-iv-breast-cancer-10-year-follow-up-protocol-mf07-01-randomized-clinical-trial"),
         ("2018 abstract (BVS)", "https://pesquisa.bvsalud.org/bvsecuador/resource/es/mdl-29777404"),
         ("2018 editorial (Springer PDF)", "https://link.springer.com/content/pdf/10.1245/s10434-018-6664-6.pdf"),
         ("Tsukioki 2020 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8798833")],
   tags=["Abstract only", "2018 figures partly from the editorial"])

ABCSG28 = E("ABCSG-28 POSYTIVE (Austria)", "surgery of the primary then systemic therapy vs systemic therapy alone", [
    "Randomized phase III, 2011-2015, previously untreated de novo stage IV. Stopped early for poor recruitment: 90 patients (45 per arm). Primary endpoint overall survival.",
    ("2019 -- Fitzal F, et al. Ann Surg 2019 (volume and pages not reported here). " + pm(31082916) + ". Median follow-up 37.5 months.", [
        "Outcome: median overall survival 34.6 months with surgery vs 54.8 months without; HR 0.691 (95% CI 0.358-1.333); p=0.267. Time to distant progression 13.9 vs 29.0 months; HR 0.598 (0.343-1.043); p=0.0668.",
        "Conclusion: no overall survival benefit from resecting the primary could be shown.",
    ]),
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/31082916")], tags=["Abstract only", "Closed early"])

JCOG1017 = E("JCOG1017 / PRIM-BC (Japan)", "primary tumour resection + systemic therapy vs systemic therapy alone", [
    "Randomized, open-label phase III superiority trial, 44 institutions (jRCTs031180151). Age 20-80, ECOG 0-1, measurable metastasis outside breast and axilla, no brain metastases. 570 enrolled 2011-2018; after 3 months of primary systemic therapy, the 407 without progression were randomised (205 systemic therapy alone, 202 resection). Partial or total mastectomy within 42 days; axillary dissection and adjuvant RT were not allowed. 20.2% of the systemic therapy arm later had surgery for local disease.",
    ("2025 -- Shien T, Hara F, Aogi K, et al. Br J Cancer 2025;133(5):625-632. " + doi("10.1038/s41416-025-03097-z") + ", " + pm(40615712) + ". Median follow-up 60 months (IQR 37-80).", [
        "Outcome: median overall survival 68.7 months (95% CI 55.7-81.1) with systemic therapy alone vs 74.9 months (65.7-95.4) with resection; HR 0.86 (90% CI 0.69-1.07 in the abstract, 0.68-1.07 in the text); one-sided p=0.13.",
        "Locoregional relapse-free survival median 20 vs 63 months; HR 0.42 (95% CI 0.33-0.53); p&lt;0.0001. 4-year cumulative ulceration 24.9% vs 10.4% (p=0.0001), bleeding 26.8% vs 14.4% (p=0.0021).",
        "Free of metastatic progression 3 months after randomisation 81.5% (systemic alone) vs 67.3% (resection), p=0.0014. Positive margins after resection: median overall survival 60.7 vs 94.5 months with negative margins (HR 1.97, 95% CI 1.161-3.347).",
        "Toxicity: early postoperative grade 2 or worse complications 6.4%, grade 3 or worse 1.2%; no grade 4 events or treatment-related deaths.",
        "Conclusion: primary tumour resection to improve survival is not recommended for de novo stage IV breast cancer; it is acceptable for local control.",
    ]),
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12405516/")])

LTMBC = E("LTMBC (Iran)", "locoregional treatment vs continued systemic therapy after non-progression on systemic therapy", [
    "Randomized, single institution (Tehran University of Medical Sciences); phase and allocation ratio not stated in what was read. 250 patients: 158 locoregional treatment (free-margin lumpectomy or mastectomy with axillary surgery, with or without adjuvant RT) vs 92 systemic therapy; maintenance systemic therapy in both arms.",
    ("2026 -- Omranipour R, Eslami B, Alipour S, et al. Ann Surg Oncol 2026;33(11):9710-9718. " + doi("10.1245/s10434-026-20187-1") + ". Median follow-up not reported here.", [
        "Outcome: median time to death 53 months (95% CI 45-61) with locoregional treatment vs 55 months (44-66); log-rank p=0.6. Whole cohort 2-year overall survival 81%, 5-year 43%. HER2-positive disease and lung metastasis were adverse. (The adjusted HR is misprinted in the paper and is not given here.)",
        "Conclusion: locoregional treatment was not associated with better overall survival.",
    ]),
], read=[("full text (Springer PDF)", "https://link.springer.com/content/pdf/10.1245/s10434-026-20187-1.pdf")],
   tags=["Phase and allocation not stated"])

COCHRANE25 = E("Cochrane review (Tosello 2025 update)", "breast surgery + systemic therapy vs systemic therapy alone, de novo metastatic disease", [
    "5 RCTs (Tata, MF07-01, ABCSG-28, E2108, JCOG1017), 1,368 women (679 vs 689); median follow-up 3.5-10 years. Replaces the 2018 version (2 RCTs).",
    "Tosello G, Riera R, Torloni MR, et al. Breast surgery for metastatic breast cancer. Cochrane Database Syst Rev 2025;(11):CD011276. " + doi("10.1002/14651858.CD011276.pub3") + ". Published 20 November 2025.",
    "Overall survival HR 0.89 (95% CI 0.75-1.05; moderate certainty). Exploratory luminal subgroup HR 0.82 (0.69-0.96; 4 studies, 841 women); no such signal in HER2-positive or triple-negative disease.",
    "Local progression HR 0.43 (0.32-0.58; 4 studies, 1,093 women; high certainty). Distant PFS HR 1.19 (0.86-1.66; moderate certainty). 30-day mortality RR 0.99 (0.14-6.90; 1 study; low certainty). Quality of life (low certainty): mean difference 1.91 (-2.52 to 6.34) at 6 months, 6.09 (1.90 to 10.28) at 18 months, 2.74 (-2.22 to 7.70) at 24 months.",
    "Conclusion: surgery improves local control but does not appear to improve overall survival; subgroup findings are exploratory; little or no effect on quality of life, distant PFS or toxicity.",
], read=[("Cochrane summary", "https://www.cochrane.org/CD011276/BREASTCA_breast-surgery-metastatic-breast-cancer"),
         ("congress abstract (Mastology 2025)", "https://mastology.org/journal/article/view/1174")],
   tags=["Meta-analysis", "Figures from the Cochrane summary page; full review not read"])

VILLACAMPA = E("Villacampa 2024 meta-analysis", "primary breast surgery vs none, de novo metastatic disease", [
    "5 RCTs, 1,381 patients (JCOG1017 from its ASCO 2023 poster).",
    "Villacampa G, Papakonstantinou A, Fredriksson I, Matikas A. Oncologist 2024;29(1):1-7. " + doi("10.1093/oncolo/oyad266") + ", " + pm(37700450) + ".",
    "Overall survival HR 0.93 (95% CI 0.76-1.14), I2 64%. No difference by hormone receptor status (HR-positive 0.89, 0.71-1.12), HER2 status, bone-only vs visceral disease or number of sites. Younger or premenopausal patients HR 0.74 (0.58-0.94), exploratory.",
    "Local PFS HR 0.37 (0.19-0.74); PFS or distant PFS HR 1.14 (0.65-1.99).",
    "Conclusion: surgery does not prolong survival (possible exception: younger or premenopausal patients) and, apart from palliation, should not be offered routinely.",
], read=[("full text (Oncologist)", "https://academic.oup.com/oncolo/article/29/1/1/7272381")], tags=["Meta-analysis"])

E2108_NOTE = HTML("after:Local_Control", (
    "<p><b>Correction to the E2108 entry below:</b> the abstract of the JCO 2022 paper gives median overall survival of "
    "<b>53.1 months</b> with continued systemic therapy vs <b>54.9 months</b> with early locoregional therapy "
    "(HR 1.11, 90% CI 0.82-1.52, p=0.57), not 4.4 vs 4.0 years as in the book text. The other abstract figures: "
    "256 of 390 enrolled were randomised (131 vs 125); 3-year overall survival 67.9% vs 68.4%; 3-year locoregional "
    "progression 39.8% vs 16.3% (p&lt;0.001). Read at: "
    + a("https://pesquisa.bvsalud.org/portal/resource/es/mdl-34995128", "abstract (BVS)") + ".</p>"))

# ---------------------------------------------------------------------------------------------------------------
# B. Metastasis-directed therapy for oligometastatic and oligoprogressive disease
# ---------------------------------------------------------------------------------------------------------------

BR002 = E("NRG-BR002 (US and Canada)", "first-line systemic therapy with vs without ablation (SBRT or surgery) of all metastases, newly oligometastatic disease", [
    "Randomized phase IIR/III; only the phase II part was done (NCT02364557). 47 institutions, 2014-2019. Up to 4 extracranial metastases each 5 cm or less, controlled primary, metastatic diagnosis within 365 days, no progression on up to 12 months of first-line systemic therapy. 125 analysed: systemic therapy alone 65 vs systemic therapy + ablation 60 (93% SBRT). 79% HR-positive/HER2-negative, 60% a single metastasis. SBRT doses not reported here.",
    ("2026 -- full report: Chmura SJ, Winter KA, Woodward WA, et al. J Clin Oncol, online 7 October 2026. " + doi("10.1200/JCO-26-00201") + " (volume and pages not yet assigned).", [
        "Primary analysis (median follow-up 29.9 months): median PFS 23.0 months (systemic alone) vs 19.5 months (ablation); HR 0.92 (95% CI 0.57-1.47); one-sided p=0.36. 2-year PFS 45.7% vs 46.8%; 2-year overall survival 88.4% vs 78.0% (not significant).",
        "Extended follow-up (median 57.5 months): median PFS 23.0 vs 29.5 months; HR 0.93 (0.60-1.44); 4-year PFS 26.8% vs 33.8%. 4-year overall survival 63.4% vs 59.7%; HR 0.94 (0.56-1.60).",
        "Exploratory: PFS benefit from ablation in patients with no circulating tumour cells (interaction p=0.03); small subgroups.",
        "Toxicity: no grade 5 events; grade 3 in 3 patients (5%) with ablation and no grade 4; with systemic therapy alone grade 3 in 7 and grade 4 in 1.",
        "Conclusion: ablation should not be added routinely to first-line systemic therapy outside trials; mostly HR-positive/HER2-negative patients, so applicability to triple-negative and HER2-positive disease is limited.",
    ]),
    ("2022 -- ASCO 2022 abstract 1007; figures read in the authors' letter: Chmura SJ, Woodward WA, White JR. J Clin Oncol 2023;41(4):939-940. " + doi("10.1200/JCO.22.01764") + ", " + pm(36288507) + ". Median follow-up 30 months.", [
        "New metastases outside treated areas about 40% in both arms; new lesions within the treated area 29.2% (systemic alone) vs 6.7% (ablation). 36-month overall survival 71.8% vs 68.9%.",
    ]),
], read=[("Targeted Oncology", "https://www.targetedonc.com/view/sbrt-ablation-fails-extend-pfs-oligometastatic-breast-cancer"),
         ("ASCO Post", "https://ascopost.com/news/october-2026/metastasis-directed-ablation-does-not-improve-survival-outcomes-in-oligometastatic-breast-cancer/"),
         ("MD Anderson news", "https://www.mdanderson.org/newsroom/research-newsroom/randomized-trial-finds-targeting-individual-metastases-in-oligometastatic-breast-cancer-does-not-improve-survival.h00-159858501.html"),
         ("authors' letter, 2023 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9901980"),
         ("design abstract (ASCO 2019)", "https://ace.asco.org/content/268463/abstract/177760")],
   tags=["Randomised phase II", "Numbers from a news report of the paper"])

EXTEND = E("EXTEND breast basket (MD Anderson and others)", "metastasis-directed therapy to all sites + standard systemic therapy vs systemic therapy alone", [
    "Randomized phase II basket trial (NCT03599765), 5 or fewer metastases; 43 randomised (22 vs 21), 2018-2022.",
    ("2025 -- Reddy JP, Sherry AD, Fellman B, et al. Int J Radiat Oncol Biol Phys 2025;121(4):885-893. " + doi("10.1016/j.ijrobp.2024.10.030") + ", " + pm(39486645) + ". Median follow-up 24.8 months.", [
        "Outcome: median PFS 15.6 months with metastasis-directed therapy vs 24.9 months without; HR 0.91 (95% CI 0.34-2.48); p=0.86. No improvement in overall survival, time to next systemic therapy or time to new metastases; no difference in quality of life. Toxicity not reported here.",
        "Conclusion: metastasis-directed therapy did not improve PFS in unselected oligometastatic breast cancer; small, heterogeneous sample.",
    ]),
], read=[("abstract (TMC Digital Commons)", "https://digitalcommons.library.tmc.edu/uthgsbs_docs/3276"),
         ("abstract (Institut national du cancer)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-623/adding-metastasis-directed-therapy-to-standard-of-care-systemic-therapy-for-oligometastatic-breast-cancer-extend-a-multicenter-randomized-phase")],
   tags=["Randomised phase II", "Abstract only"])

OLIGOMA = E("OLIGOMA / ARO-2021-09 (Germany and Austria)", "local therapy of all metastases (preferably RT) + systemic therapy vs systemic therapy alone", [
    "Randomized 1:1, 31 centres (NCT04495309); phase not stated. Up to 5 histologically confirmed metastases, all amenable to local treatment. Co-primary endpoints: PFS (superiority) and quality of life at 12 weeks (non-inferiority, 10-point margin). Closed early in June 2025 for slow recruitment: 87 randomised 2021-2024; about 70% had 1-2 metastases. RT doses not reported here.",
    ("2026 -- ESTRO 2026 late-breaking abstract 5611 (Krug D, ..., Dunst J), Stockholm, May 2026.", [
        "Outcome: 39 PFS events. Median PFS 20.6 months (95% CI 12.5-28.6) with systemic therapy alone vs 36.2 months (24.3-not reached) with local therapy; HR 0.48 (95% CI 0.25-0.92); p=0.022. Quality of life at 12 weeks: adjusted mean difference -2.1 points (-9.2 to 5.1), within the non-inferiority margin. Follow-up, overall survival and toxicity not reported here.",
        "Conclusion (press release): local RT may help control disease without a major effect on quality of life; a small trial stopped early.",
    ]),
], read=[("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/700996046/1435/"),
         ("ASCO Post", "https://ascopost.com/articles/2026/05-may/local-radiotherapy-may-help-control-oligometastatic-breast-cancer/"),
         ("EurekAlert press release", "https://www.eurekalert.org/news-releases/1127634"),
         ("OncoDaily", "https://oncodaily.com/breast-oncology/oligoma-trial")],
   tags=["Congress report only", "Early results only", "Closed early"])

CURB = E("CURB (MSKCC)", "standard systemic therapy with vs without SBRT to all progressive sites, oligoprogressive breast cancer or NSCLC", [
    "Randomized, open-label phase II (NCT03808662), 2019-2021. Up to 5 progressive lesions after at least first-line systemic therapy. 106 patients: 47 breast (23 standard care, 24 SBRT; 34% triple-negative) and 59 NSCLC. Primary endpoint PFS. SBRT doses not reported here.",
    ("2024 -- Tsai CJ, Yang JT, Shaverdian N, et al. Lancet 2024;403(10422):171-182. " + doi("10.1016/S0140-6736(23)01857-3") + ", " + pm(38104577) + ". Median follow-up about 12 months.", [
        "Outcome, all patients: median PFS 3.2 vs 7.2 months; HR 0.53 (95% CI 0.35-0.81); p=0.0035, driven by NSCLC (2.2 vs 10.0 months; HR 0.41).",
        "<b>Breast cancer: median PFS 4.2 months (standard care) vs 4.4 months (SBRT); HR 0.78 (95% CI 0.43-1.43); p=0.43.</b>",
        "Toxicity (all patients): grade 2 or worse adverse events 41% vs 62%; SBRT-related grade 2 or worse in 9 (16%), including reflux, pain flare, pneumonitis and brachial plexopathy.",
        "Conclusion: no PFS benefit from SBRT in oligoprogressive breast cancer; further study needed.",
    ]),
], read=[("abstract (BVS)", "https://busqueda.bvsalud.org/portal/resource/es/mdl-38104577"),
         ("ASCO Post", "https://ascopost.com/articles/2024/01-january/addition-of-sbrt-to-standard-of-care-systemic-therapy-in-oligoprogressive-disease/")],
   tags=["Randomised phase II", "Abstract only"])

SABRINA = E("SABRINA meta-analysis (Viani 2026)", "SABR for oligometastatic breast cancer", [
    "25 cohorts, 1,577 patients, 2,211 lesions (search to March 2026); the 4 RCTs (NRG-BR002, EXTEND, CURB breast cohort, OLIGOMA; 302 patients) analysed separately.",
    "Viani GA, Hamamura AC, Arruda CV, et al. Radiother Oncol 2026 (online 20 September 2026); article 111789. " + doi("10.1016/j.radonc.2026.111789") + ".",
    "Pooled RCTs: PFS HR 0.73 (95% CI 0.53-1.00); p=0.053.",
    "All cohorts: local control 92.5% at 1 year and 84.6% at 2 years, not associated with BED10; 2-year PFS 43.1%; 2-year overall survival 85.8%; grade 3 or worse adverse events 1.50%. De novo oligometastatic vs oligoprogressive disease: 2-year PFS 50.9% vs 30.9% (p=0.003), overall survival 91.0% vs 65.8% (p=0.002).",
    "Conclusion: durable local control with few adverse events; randomised evidence neither establishes nor excludes a survival benefit.",
], read=[("abstract (ScienceDirect)", "https://www.sciencedirect.com/science/article/abs/pii/S0167814026006298"),
         ("OncoDaily", "https://oncodaily.com/radiotherapy/sabrina-meta-analysis")],
   tags=["Meta-analysis", "Abstract only"])

OLIGO_INTRO = ("The book has no section on oligometastatic disease. SABR-COMET (Palma DA et al. J Clin Oncol 2020;38(25):2830-2838, "
               + doi("10.1200/JCO.20.00818") + ", " + pm(32484754) + "; randomised phase II, 99 patients of all histologies, 18 with breast cancer) "
               "found better 5-year overall survival with SABR (42.3% vs 17.7%; HR 0.47, 0.27-0.81) but gave no breast-specific analysis. "
               "Ongoing breast trials without results: STEREO-SEIN (France, phase III), OLIGAMI (Japan, phase III), AVATAR II (randomised phase II).")

# ---------------------------------------------------------------------------------------------------------------
# C. Bone metastases (not breast-specific)
# ---------------------------------------------------------------------------------------------------------------

RICH = E("Rich 2018 meta-analysis", "single vs multiple fractions for painful bone metastases", [
    "29 RCTs.",
    "Rich SE, Chow R, Raman S, et al. Radiother Oncol 2018;126(3):547-557. " + doi("10.1016/j.radonc.2018.01.003") + ".",
    "Intention-to-treat overall pain response 61% (single fraction) vs 62% (multiple fractions); complete response 23% vs 24%; retreatment to the same site 20% vs 8% (significant).",
], read=[("abstract (BVB)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1994367468")],
   tags=["Meta-analysis", "Abstract only"])

SC24 = E("CCTG SC.24 / TROG 17.06 (Canada and Australia)", "SBRT 24 Gy in 2 fractions vs conventional RT 20 Gy in 5, painful spinal metastases", [
    "Randomized phase II/III, 229 patients (114 SBRT, 115 conventional); 50 (22%) had breast cancer.",
    "Sahgal A, Myrehaug SD, Siva S, et al. Lancet Oncol 2021 (online 11 June 2021). " + doi("10.1016/S1470-2045(21)00196-0") + ".",
    "Complete pain response at 3 months 35% vs 14% (p=0.0002), at 6 months 32% vs 16% (p=0.0036). Vertebral compression fracture 11% vs 17%; no myelopathy or treatment-related deaths.",
    "Conclusion: 24 Gy in 2 fractions was superior to 20 Gy in 5 for complete pain response in selected patients; conventional RT is reasonable if life expectancy is under 3 months.",
], read=[("full text (University of Toronto PDF)", "https://surgery.utoronto.ca/sites/default/files/assets/news/documents/ATT_1623469388688_1-s2.0-S1470204521001960-main%281%29.pdf")])

RTOG0631 = E("NRG/RTOG 0631", "spine radiosurgery 16 or 18 Gy in 1 fraction vs 8 Gy in 1", [
    "Randomized phase II/III, 2:1, 339 analysed (209 vs 130). Proportion with breast cancer not reported.",
    "Ryu S, Deshmukh S, Timmerman RD, et al. JAMA Oncol 2023;9(6):800-807. " + doi("10.1001/jamaoncol.2023.0356") + ", " + pm(37079324) + ".",
    "3-month pain response 41.3% (radiosurgery) vs 60.5% (8 Gy); difference -19 points (95% CI -32.9 to -5.5): radiosurgery was not superior. Vertebral compression fracture at 24 months 19.5% vs 21.6%.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10119775/")])

BINDELS = E("Bindels 2024 meta-analysis", "SBRT vs conventional RT for painful bone metastases", [
    "8 RCTs, 1,090 patients.",
    "Bindels BJJ, Mercier C, Gal R, et al. JAMA Netw Open 2024 (12 February 2024). " + doi("10.1001/jamanetworkopen.2023.55409") + ".",
    "Overall pain response not significantly different (RR 1.14, 1.19 and 1.22 at 1, 3 and 6 months). Complete pain response more likely with SBRT: RR 1.43 (1.02-2.01) at 1 month, 1.80 (1.16-2.78) at 3 months, 2.47 (1.24-4.91) at 6 months. No significant difference in toxicity or fractures.",
    "Conclusion: similar overall response, more complete responses with SBRT; does not support routine SBRT for all patients.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10862159/")], tags=["Meta-analysis"])

ASTRO_SRC = ("From: Alcorn S, Cort&eacute;s &Aacute;A, Bradfield L, et al. External beam radiation therapy for palliation of symptomatic bone metastases: "
             "an ASTRO clinical practice guideline. Pract Radiat Oncol 2024;14(5):377-397 (" + doi("10.1016/j.prro.2024.04.018") + ", " + pm(38788923) + "). "
             "Developed with ASCO and MSTS, endorsed by CARO, ESTRO, MSTS and RANZCR, based on an AHRQ systematic review; replaces the 2017 guideline. "
             "Not specific to breast cancer. Summarised in NeoRO's words from the abstract and news reports; the guideline's full text was not read. "
             "<b>The strength and quality-of-evidence ratings shown were read in the CancerNetwork report, not in the guideline itself</b>, and the supporting "
             "papers for each recommendation were not read, so none are listed. Read at: "
             + a("https://pesquisa.bvsalud.org/colombia/resource/es/mdl-38788923", "abstract (BVS)") + "; "
             + a("https://cancernetwork.com/view/astro-guideline-recommends-ebrt-for-symptomatic-bone-metastases", "CancerNetwork (ratings)") + "; "
             + a("https://ascopost.com/articles/2024/05-may/astro-releases-updated-clinical-guidelines-on-radiation-therapy-for-patients-with-bone-metastases/", "ASCO Post") + "; "
             + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/bone-metastases-guideline", "ASTRO guideline page") + ".")

ASTRO_BONE = G("after:Zoledronic_Acid_(Zometa)_+_RT", "ASTRO 2024: palliative RT for symptomatic bone metastases", [
    ("Pain", "RT is recommended to reduce pain from bone metastases. For symptomatic spine metastases, RT to improve ambulation and sphincter function and reduce pain.",
     "Strong; high (moderate for neuropathic pain)"),
    ("Conventional dose", "8 Gy in 1 fraction, 20 Gy in 5, 24 Gy in 6 or 30 Gy in 10. A single fraction is followed more often by retreatment.", "Strong; high"),
    ("SBRT", "Conditionally recommended over conventional palliative RT for selected patients with good performance status who are not having surgery and have no neurological symptoms or signs.",
     "Conditional (quality of evidence not reported here)"),
    ("Cord or cauda equina compression", "Surgery and postoperative RT over RT alone (conditional; low). Dexamethasone with RT (strong; low). Palliative RT for patients not having surgical decompression (strong; high); for patients who cannot have surgery, conventional options are 8 Gy in 1, 16 Gy in 2, 20 Gy in 5 or 30 Gy in 10.",
     ""),
    ("After surgery", "Postoperative RT for non-spine bone metastases that need surgery.", "Strong; low"),
    ("Reirradiation", "Conventional RT: spine 8 Gy in 1, 20 Gy in 5, 24 Gy in 6 or 20 Gy in 8; non-spine 8 Gy in 1, 20 Gy in 5 or 24 Gy in 6 (strong; moderate). SBRT for reirradiation (conditional; expert opinion).",
     ""),
    ("Shared decisions", "Shared decision-making and whole-person assessment: prognosis, prior dose, normal tissue risk, quality of life, cost and goals of care.", "Strong; expert opinion"),
], ASTRO_SRC)

# ---------------------------------------------------------------------------------------------------------------
# E. Brain metastases (HER2-positive)
# ---------------------------------------------------------------------------------------------------------------

RTOG1119 = E("NRG Oncology-KROG/RTOG 1119", "brain RT (WBRT 37.5 Gy in 15 fractions or SRS) with vs without concurrent lapatinib, HER2-positive breast cancer", [
    "Randomized phase II, 143 randomised (US, Canada, Korea, 2012-2019); 116 analysable for the primary endpoint. Lapatinib 1000 mg daily for 6 weeks.",
    "Kim IA, Winter KA, Sperduto PW, et al. Int J Radiat Oncol Biol Phys 2024;118(5):1391-1401. " + doi("10.1016/j.ijrobp.2023.07.019") + ".",
    "Intracranial complete response at 12 weeks 0% (RT + lapatinib) vs 6% (RT alone); one-sided p=0.97. 4-week response rate 55% vs 42%. Grade 3 adverse events 28% vs 8%, grade 4 6% vs 0%.",
    "Conclusion: lapatinib did not improve 12-week complete response or response rate.",
], read=[("abstract (Ohio State)", "https://cancer.osu.edu/find-a-scientific-publication/concurrent-lapatinib-with-brain-radiotherapy-in-her2-breast-cancer-patients-with-brain-metastases-n"),
         ("NRG study summary (PDF)", "https://nrgoncology.org/wp-content/uploads/2025/10/NRG-RTOG-1119-Study-Summary-Results_final.pdf")],
   tags=["Randomised phase II", "Abstract only"])

# ---------------------------------------------------------------------------------------------------------------
# D. Isolated locoregional recurrence
# ---------------------------------------------------------------------------------------------------------------

CALOR = E("CALOR (IBCSG 27-02 / BIG 1-02 / NSABP B-37)", "chemotherapy vs no chemotherapy after complete resection of isolated locoregional recurrence", [
    "Randomized, open-label, pragmatic (NCT00074152). First isolated locoregional recurrence, completely resected, no metastases; investigator-chosen multi-agent chemotherapy vs none. 162 patients 2003-2010 (85 vs 77; 58 ER-negative, 104 ER-positive recurrences); closed early for poor accrual. RT was mandatory for microscopically involved margins and recommended otherwise; given to 36% vs 38%. Endocrine therapy for receptor-positive disease.",
    ("2018 -- final analysis: Wapnir IL, Price KN, Anderson SJ, et al. J Clin Oncol 2018;36(11):1073-1079. " + doi("10.1200/JCO.2017.76.5719") + ", " + pm(29443653) + ". Median follow-up 9 years.", [
        "10-year DFS: ER-negative 70% vs 34%, HR 0.29 (95% CI 0.13-0.67); ER-positive 50% vs 59%, HR 1.07 (0.57-2.00).",
        "10-year overall survival: ER-negative 73% vs 53%, HR 0.48 (0.19-1.20); ER-positive 76% vs 66%, HR 0.70 (0.32-1.55).",
        "Conclusion: chemotherapy benefits resected ER-negative recurrence; the data do not support it for ER-positive recurrence, where endocrine therapy is the mainstay.",
    ]),
    ("2014 -- primary report: Aebi S, Gelber S, Anderson SJ, et al. Lancet Oncol 2014;15(2):156-163. " + doi("10.1016/S1470-2045(13)70589-8") + ", " + pm(24439313) + ". Median follow-up 4.9 years.", [
        "5-year DFS 69% vs 57%; HR 0.59 (95% CI 0.35-0.99); p=0.046. 5-year overall survival 88% vs 76%; HR 0.41 (0.19-0.89); p=0.02.",
        "ER-negative 5-year DFS 67% vs 35%, HR 0.32 (0.14-0.73); ER-positive 70% vs 69%, HR 0.94 (0.47-1.89); interaction p=0.04. Serious adverse events in 12 of 85 chemotherapy patients.",
    ]),
], read=[("2018 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5891132"),
         ("2014 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3982874")])

DATTA = E("Datta 2016 meta-analysis", "RT + hyperthermia vs RT alone for locoregional recurrent breast cancer", [
    "34 studies, 2,110 patients: 8 two-arm studies (5 randomised, 3 non-randomised; 627 patients) and 26 single-arm studies. Median 7 hyperthermia sessions, mean 42.5 C; mean RT dose 38.2 Gy (26-60). The randomised part overlaps the ICHG and Duke trials already on this page.",
    "Datta NR, Puric E, Klingbiel D, Gomez S, Bodis S. Int J Radiat Oncol Biol Phys 2016;94(5):1073- (end page not read). " + doi("10.1016/j.ijrobp.2015.12.361") + ".",
    "Two-arm studies: complete response 60.2% with RT + hyperthermia vs 38.1% with RT alone; OR 2.64 (95% CI 1.66-4.18); risk difference 0.22; p&lt;0.0001. Re-irradiated patients (779): complete response 66.6% with a mean 36.7 Gy.",
    "Toxicity: grade 3-4 acute 14.4%, late 5.2%.",
    "Conclusion: adding hyperthermia raises complete response by about 22% with low morbidity; an effective palliative option, including with re-irradiation.",
], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22645149"),
         ("abstract (Institut national du cancer)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-295/hyperthermia-and-radiotherapy-in-loco-regional-recurrent-breast-cancers-a-systematic-review-and-meta-analysis"),
         ("authors and DOI (CVTI SR)", "https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c877t-e93824384325dcdd5bf58a58e2f13fbbcc9121f85a09fd3eb21d34176e3c7d772")],
   tags=["Meta-analysis", "Abstract only", "Mixes randomised and non-randomised studies"])

# ---------------------------------------------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------------------------------------------

MET_TOP = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Surgery of the primary in de novo stage IV disease:</b> five randomised trials (Tata Memorial, MF07-01, ABCSG-28, E2108, JCOG1017) are now published. The 2025 Cochrane review of all five (1,368 women) found better local control (local progression HR 0.43, high certainty) but no clear overall survival gain (HR 0.89, 95% CI 0.75-1.05, moderate certainty). Only MF07-01, which operated before any systemic therapy, reported a survival gain (10-year overall survival 19% vs 5%). LTMBC (Iran, 2026) also found none.</li>
<li><b>Oligometastatic disease:</b> NRG-BR002 (randomised phase II, 125 patients, mostly HR-positive/HER2-negative) found no PFS or overall survival gain from ablating all metastases at a median 57.5 months, and EXTEND (43 patients) found no PFS gain. OLIGOMA (87 patients, closed early, congress report only) reported longer PFS with local therapy (HR 0.48). The SABRINA meta-analysis of the four trials gave a pooled PFS HR of 0.73 (0.53-1.00, p=0.053).</li>
<li><b>Oligoprogression:</b> in CURB, SBRT to progressing sites did not lengthen PFS in the breast cohort (HR 0.78, 0.43-1.43), unlike NSCLC.</li>
<li><b>Bone metastases:</b> the ASTRO 2024 guideline (not breast-specific) recommends 8 Gy in 1 to 30 Gy in 10 and conditionally SBRT for selected patients; SC.24 found more complete pain responses with 24 Gy in 2 fractions than 20 Gy in 5.</li>
<li><b>Brain metastases, HER2-positive:</b> concurrent lapatinib with brain RT did not improve response at 12 weeks (RTOG 1119, randomised phase II).</li>
</ul>
<p>Details are in the boxes under "Local Control" and "Zoledronic Acid (Zometa) + RT" below, with a short correction to the book's E2108 figures. Isolated locoregional recurrence is on """
                 + wiki("Breast/Recurrence", "Recurrence") + "; general palliative RT is on "
                 + wiki("Palliation/Bone_metastases", "Bone metastases") + " and "
                 + wiki("Palliation/Brain_Metastases", "Brain metastases") + ". A grey tag marks results that so far exist only as abstracts or congress reports.</p>")

add("Breast/Metastatic",
    "Metastatic: primary tumour surgery trials (Tata 2015, MF07-01 2018/2021, ABCSG-28, JCOG1017, LTMBC), Cochrane 2025 and Villacampa 2024 meta-analyses, "
    "E2108 correction; oligometastatic and oligoprogressive disease (NRG-BR002, EXTEND, OLIGOMA, CURB, SABRINA); bone metastases (SC.24, RTOG 0631, "
    "meta-analyses, ASTRO 2024 guideline in an orange box); RTOG 1119",
    MET_TOP,
    S("top", "Brain metastases from HER2-positive breast cancer: randomised trial with RT", [RTOG1119]),
    E2108_NOTE,
    S("after:Local_Control", "Surgery of the primary in de novo stage IV disease: randomised trials since 2013", [JCOG1017, MF0701, TATA, ABCSG28, LTMBC],
      intro="The book's entries for Tata Memorial and MF07-01 are 2013 congress abstracts; their full reports are below."),
    S("after:Local_Control", "Surgery of the primary: meta-analyses of the randomised trials", [COCHRANE25, VILLACAMPA]),
    S("after:Local_Control", "Oligometastatic disease", [BR002, EXTEND, OLIGOMA, CURB, SABRINA], intro=OLIGO_INTRO),
    S("after:Zoledronic_Acid_(Zometa)_+_RT", "Bone metastases: fractionation and SBRT (not breast-specific)", [SC24, RTOG0631, BINDELS, RICH],
      intro="More on palliative RT for bone metastases is on " + wiki("Palliation/Bone_metastases", "Bone metastases") + "."),
    ASTRO_BONE,
)

REC_TOP = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Chemotherapy after resection of an isolated locoregional recurrence:</b> the full CALOR reports (2014, and the final analysis in 2018 at 9 years) show the benefit is confined to ER-negative recurrence (10-year DFS 70% vs 34%, HR 0.29); in ER-positive recurrence there was none (HR 1.07). The book cites only the 2012 congress abstract.</li>
<li><b>Hyperthermia with RT:</b> a 2016 meta-analysis (34 studies, 2,110 patients) found complete response 60.2% vs 38.1% with RT alone in two-arm studies (OR 2.64), and 66.6% after re-irradiation with hyperthermia.</li>
<li><b>Re-irradiation without hyperthermia:</b> no randomised trial, and no trial of RT vs no RT for isolated locoregional recurrence, was found in the December 2026 search; the evidence remains retrospective.</li>
</ul>
<p>Details are in the boxes under "Hyperthermia" and "Systemic therapy" below. Metastatic disease is on """
                 + wiki("Breast/Metastatic", "Metastatic") + ".</p>")

add("Breast/Recurrence",
    "Recurrence: CALOR full reports (Lancet Oncol 2014, JCO 2018 final analysis); hyperthermia meta-analysis (Datta 2016)",
    REC_TOP,
    S("after:Systemic_therapy", "CALOR: full reports", [CALOR],
      intro="The entry below this box is the 2012 congress abstract; the published primary and final analyses follow."),
    S("after:Hyperthermia", "Meta-analysis", [DATTA]),
)

add("Breast/Randomized",
    "Randomized: pointers to newer trials on the Metastatic and Recurrence pages",
    HTML("after:Metastatic_breast_cancer",
         "<p>Newer randomised trials in metastatic breast cancer are summarised on " + wiki("Breast/Metastatic", "Metastatic")
         + ": surgery of the primary in de novo stage IV disease (Tata Memorial, MF07-01, ABCSG-28, E2108, JCOG1017, LTMBC) and "
         "metastasis-directed therapy for oligometastatic or oligoprogressive disease (NRG-BR002, EXTEND, OLIGOMA, CURB).</p>"),
    HTML("after:Recurrent_disease",
         "<p>The full CALOR reports (chemotherapy after resected locoregional recurrence; Lancet Oncol 2014, JCO 2018) and a 2016 "
         "meta-analysis of RT with hyperthermia are on " + wiki("Breast/Recurrence", "Recurrence") + ".</p>"),
)
