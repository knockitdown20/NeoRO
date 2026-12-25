#!/usr/bin/env python3
"""NeoRO update files for the smaller NSCLC pages (December 2026): the NSCLC parent page,
Overview, Staging (IASLC 9th edition), Screening, Guidelines (index), PCI, Protons, Lung
brachytherapy, Miscellaneous (EGFR), Special situations (oligometastatic and oligoprogressive
NSCLC), LCNEC, and the two index pages Randomized and RTOG_Lung.

Numbers were read at the sources linked in each entry's "Read at" line on 2026-12-23
(notes: /home/claude/notes/thorax_nsclc_misc.md). NSCLC/Recurrent is left unchanged.
Run: cd scripts && python3 gen_thorax_nsclc_misc.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-23"

# ------------------------------------------------------------------ cross-links
L_OVER = wiki("NSCLC/Overview", "Overview")
L_STAGE = wiki("NSCLC/Staging", "Staging")
L_SCREEN = wiki("NSCLC/Screening", "Screening")
L_GUIDE = wiki("NSCLC/Guidelines", "Guidelines")
L_ESO = wiki("NSCLC/Early_Stage_Operable", "Early stage operable")
L_ESI = wiki("NSCLC/Early_Stage_Inoperable", "Early stage inoperable")
L_LAR = wiki("NSCLC/Locally_Advanced_Resectable", "Locally advanced resectable")
L_LAU = wiki("NSCLC/Locally_Advanced_Unresectable", "Locally advanced unresectable")
L_SPEC = wiki("NSCLC/Special_Situations", "Special situations")
L_PALL = wiki("NSCLC/Palliation", "NSCLC palliation")
L_PCI = wiki("NSCLC/PCI", "PCI")
L_PROT = wiki("NSCLC/Protons", "Protons")
L_LCNEC = wiki("NSCLC/LCNEC", "LCNEC")
L_MISC = wiki("NSCLC/Miscellaneous", "Miscellaneous drugs")
L_BRACHY = wiki("NSCLC/Lung_Brachytherapy", "Lung brachytherapy")
L_RTOG = wiki("NSCLC/RTOG_Lung", "RTOG lung protocols")
L_RAND = wiki("NSCLC/Randomized", "Randomized evidence")
L_OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")
L_REIRR = wiki("Reirradiation/Lung", "Lung re-irradiation")
L_PALLG = wiki("Palliation/Lung_tumor/Guidelines", "Palliative lung guidelines")

# ================================================================== PCI

RTOG0214 = E("RTOG 0214, long-term update (NRG Oncology)", "PCI 30 Gy in 15 fractions vs observation, stage III NSCLC without progression after definitive treatment", [
    "Randomised phase III; 356 entered, 340 evaluable (163 PCI, 177 observation). Closed early for poor accrual: 277 deaths against 527 targeted, about 45% power for overall survival (primary endpoint).",
    "Sun A, Hu C, Wong SJ, Gore E, Videtic G, Dutta S, Suntharalingam M, Chen Y, Gaspar LE, Choy H. Prophylactic cranial irradiation vs observation in patients with locally advanced non-small cell lung cancer: a long-term update of the NRG Oncology/RTOG 0214 phase 3 randomized clinical trial. JAMA Oncol 2019;5(6):847-855. "
    + doi("10.1001/jamaoncol.2018.7220") + ", " + pm(30869743) + ".",
    ("Outcomes (PCI vs observation; median follow-up 2.1 years, 9.2 years in the 63 living patients):", [
        "Overall survival: 5-year 24.7% vs 26.0%, 10-year 17.6% vs 13.3%; HR 0.82 (95% CI 0.63-1.06), p=0.12.",
        "Disease-free survival: 5-year 19.0% vs 16.1%, 10-year 12.6% vs 7.5%; HR 0.76 (0.59-0.97), p=0.03.",
        "Brain metastases at 5 and 10 years: 16.7% vs 28.3%; HR 0.43 (0.24-0.77), p=0.003.",
        "Post hoc, non-surgical patients (225): multivariable OS HR 0.73 (0.54-0.98), p=0.04; brain metastases 13.0% vs 31.0%. No difference in surgical patients.",
    ]),
    "Toxicity (PCI arm): acute grade 3 in 4%, grade 4 in 1% (depression); late grade 3 in 3%.",
    "Conclusion: PCI lowered the 5- and 10-year rates of brain metastases and improved disease-free survival but not overall survival; the trial was underpowered for survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6459052")], tags=["Closed early for poor accrual"])

LI_PCI = E("Sun Yat-sen University Cancer Center (Li 2015)", "PCI 30 Gy in 10 fractions vs observation after complete resection and adjuvant chemotherapy, stage IIIA-N2 NSCLC at high risk of brain metastases", [
    "Open-label randomised phase III, terminated early; 156 patients (81 PCI, 75 observation). Primary endpoint: disease-free survival.",
    "Li N, Zeng ZF, Wang SY, et al. Randomized phase III trial of prophylactic cranial irradiation versus observation in patients with fully resected stage IIIA-N2 non-small-cell lung cancer and high risk of cerebral metastases after adjuvant chemotherapy. Ann Oncol 2015;26(3):504-509. "
    + doi("10.1093/annonc/mdu567") + ".",
    ("Outcomes (PCI vs observation):", [
        "Disease-free survival: median 28.5 vs 21.2 months; HR 0.67 (95% CI 0.46-0.98), p=0.037.",
        "5-year actuarial brain metastasis rate 20.3% vs 49.9%; HR 0.28 (0.14-0.57), p<0.001.",
        "Overall survival: median 31.2 vs 27.4 months; HR 0.81 (0.56-1.16), p=0.310.",
    ]),
    "Toxicity: mainly headache, nausea and vomiting, and fatigue, mostly mild.",
    "Conclusion: PCI prolonged disease-free survival and reduced brain metastases in this population.",
], read=[("abstract (cancer.fr)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-256/randomized-phase-iii-trial-of-prophylactic-cranial-irradiation-versus-observation-in-patients-with-fully-resected-stage-iiia-n2-non-small-cell-lung"),
         ("report (Healio)", "https://www.healio.com/news/hematology-oncology/20150106/prophylactic-cranial-irradiation-effective-for-iiian2-nonsmallcell-lung-cancer-patients")],
   tags=["Abstract only", "Closed early"])

WITLOX = E("Individual patient data meta-analysis (Witlox 2021)", "PCI vs no PCI in stage III NSCLC", [
    "Seven randomised trials were eligible; individual patient data were obtained from the four most recent, 924 patients (the abstract does not name them). Median follow-up 97 months (range 74-108).",
    "Witlox WJA, Ramaekers BLT, Lacas B, Le Pechoux C, Pignon JP, Sun A, Wang SY, Hu C, Redman M, van der Noort V, Li N, Guckenberger M, van Tinteren H, Groen HJM, Joore MA, De Ruysscher DKM. Individual patient data meta-analysis of prophylactic cranial irradiation in locally advanced non-small cell lung cancer. Radiother Oncol 2021;158:40-47. "
    + doi("10.1016/j.radonc.2021.02.002") + ", " + pm(33587968) + ".",
    ("Outcomes (PCI vs none):", [
        "Overall survival HR 0.90 (95% CI 0.76-1.07), p=0.23; 5-year absolute difference 1.8% (-5.2 to 8.8).",
        "Progression-free survival HR 0.77 (0.66-0.91), p=0.002.",
        "Brain metastasis-free survival HR 0.82 (0.69-0.97), p=0.02.",
    ]),
    "Toxicity: grade 3 or worse in 6.4% (21 of 330) given PCI; higher risk of late memory impairment and fatigue.",
    "Conclusion: no overall survival benefit from PCI in stage III NSCLC; PCI prolonged progression-free and brain metastasis-free survival.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/33587968"),
         ("author list (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/individual-patient-data-meta-analysis-of-prophylactic-cranial-irr")],
   tags=["Meta-analysis", "Abstract only"])

LIU_MA = E("Meta-analysis (Liu 2020)", "PCI vs no PCI in NSCLC", [
    "Systematic review and meta-analysis of 7 RCTs, 1462 patients (717 PCI, 745 no PCI).",
    "Liu L, Zhao T, Zhong Q, Cui J, Xiu X, Li G. The role of prophylactic cranial irradiation in patients with non-small cell lung cancer: an updated systematic review and meta-analysis. Front Oncol 2020;10:11. "
    + doi("10.3389/fonc.2020.00011") + ", " + pm(32038987) + ".",
    ("Outcomes:", [
        "Brain metastases RR 0.37 (95% CI 0.26-0.52), p<0.001 (I2 20%). WHO PS 0-1 RR 0.21 (0.10-0.47); PS 2-3 RR 0.51 (0.10-2.65), not significant.",
        "Overall survival HR 1.01 (0.87-1.22), p=0.74 (I2 57%, driven by one trial).",
    ]),
    "Conclusion: PCI reduces brain metastases (except in poor performance status) without improving overall survival, and may impair some neurocognitive functions without affecting quality of life.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6989473/")], tags=["Meta-analysis"])

write("NSCLC/PCI",
      "Added the RTOG 0214 long-term update, a Chinese phase III of PCI after resection of stage IIIA-N2 disease, and two meta-analyses (individual patient data 2021; trial-level 2020).",
      D, [S("after:Prophylactic_cranial_irradiation_(PCI)", "Newer randomised evidence and meta-analyses (NeoRO, December 2026)",
            [RTOG0214, LI_PCI, WITLOX, LIU_MA],
            intro="For PCI in small cell lung cancer see " + wiki("SCLC", "SCLC") + ".")])

# ================================================================== Protons

LIAO = E("MD Anderson / Massachusetts General Hospital (Liao 2018)", "passive scattering proton therapy (PSPT) vs IMRT, both with concurrent chemotherapy, locally advanced NSCLC", [
    "Randomised trial with Bayesian adaptive randomisation; 149 randomised and treated as assigned (IMRT 92, PSPT 57); stage IIB-IIIB, stage IV with a single brain metastasis, or post-surgical recurrence. 74 or 66 Gy(RBE), whichever met the dose-volume constraints; platinum-taxane chemotherapy. Primary endpoint: first grade 3 or worse radiation pneumonitis (RP) or local failure within 12 months.",
    "Liao Z, Lee JJ, Komaki R, et al. Bayesian adaptive randomization trial of passive scattering proton therapy and intensity-modulated photon radiotherapy for locally advanced non-small-cell lung cancer. J Clin Oncol 2018;36(18):1813-1822. "
    + doi("10.1200/JCO.2017.74.0720") + ", " + pm(29293386) + ".",
    ("Outcomes at 12 months (IMRT vs PSPT; median follow-up 24.1 and 25.7 months):", [
        "Grade 3 or worse RP 6.5% vs 10.5% (p=0.537); local failure 10.9% vs 10.5% (p=1.0); combined 17.4% vs 21.1% (p=0.175). Posterior probability that IMRT was better: 0.54.",
        "Median overall survival 29.5 vs 26.1 months (p=0.297; not powered for survival).",
        "Dosimetry: PSPT lowered mean heart dose (p=0.002) and lung V5-V10 but raised lung V20-V80; mean lung dose did not differ.",
        "Exploratory: in the PSPT arm the combined endpoint fell from 31.0% in patients enrolled before to 13.1% after the trial midpoint (p=0.027); all PSPT grade 3 RP events were in the early group.",
    ]),
    "Toxicity: two grade 5 RP events, both after IMRT.",
    "Conclusion: no benefit of PSPT for grade 3 or worse RP or local failure, attributed to the lack of improvement in lung dose-volume indices; PSPT reduced heart exposure.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6008104")])

NANTA = E("MD Anderson (Nantavithya 2018)", "stereotactic body proton therapy (SBPT) vs photon SBRT, 50 Gy(RBE) in 4 fractions, high-risk medically inoperable early-stage NSCLC", [
    "Randomised phase II; 21 enrolled, 19 analysed (9 SBRT, 10 SBPT). Closed early for poor accrual, mainly because of insurance coverage and the lack of volumetric imaging in the proton arm.",
    "Nantavithya C, Gomez DR, Wei X, et al. Phase 2 study of stereotactic body radiation therapy and stereotactic body proton therapy for high-risk, medically inoperable, early-stage non-small cell lung cancer. Int J Radiat Oncol Biol Phys 2018;101(3):558-563. " + pm(29680255) + ".",
    "Median follow-up 32 months. 3-year overall survival 27.8% (SBRT) vs 90% (SBPT); local control 87.5% vs 90%; regional control 47.6% vs 90%. One grade 3 skin fibrosis after SBPT; no grade 4-5 toxicity.",
    "Conclusion: early closure prevented an accurate comparison of efficacy and toxicity.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-29680255")],
   tags=["Randomised phase II", "Abstract only", "Closed early: 21 patients"])

RTOG1308_STATUS = ("<li><b>NRG Oncology RTOG 1308</b> (photon vs proton chemoradiotherapy, inoperable stage II-IIIB NSCLC; primary endpoint overall survival; target 560 patients): opened February 2014, closed to accrual September 2023, closed to accrual and treatment January 2025. No efficacy results were found in December 2026 (NRG lists none; its ASTRO 2025 abstract was a sociodemographic analysis). "
                   "Read at: " + a("https://www.nrgoncology.org/?p=18875", "NRG Oncology trial page") + "; "
                   + a("https://www.nrgoncology.org/wp-content/uploads/2025/09/2025-ASTRO-NRG-Abstracts-Schedule-FLYER.pdf", "NRG ASTRO 2025 abstract list") + ".</li>")

write("NSCLC/Protons",
      "Added the randomised MD Anderson/MGH trial of passive scattering protons vs IMRT with chemotherapy, a randomised phase II of proton vs photon SBRT, and the status of NRG RTOG 1308.",
      D, [S("after:Clinical_Literature", "Randomised evidence (NeoRO, December 2026)", [LIAO, NANTA, RTOG1308_STATUS],
            intro="Randomised data remain limited. A 2026 meta-analysis of proton vs photon RT in NSCLC (Fang, Cancers 2026) pooled one small RCT with six observational studies and is not listed here as level 1 evidence.")])

# ================================================================== Screening

NLST_LT = E("NLST, extended follow-up (US)", "low-dose CT vs chest radiography, 3 annual screens", [
    "Extended follow-up of the 53,454-participant trial described above: median 11.3 years for incidence and 12.3 years for mortality.",
    "National Lung Screening Trial Research Team. Lung cancer incidence and mortality with extended follow-up in the National Lung Screening Trial. J Thorac Oncol 2019. "
    + doi("10.1016/j.jtho.2019.05.044") + ", " + pm(31260833) + ".",
    "Lung cancer mortality rate ratio 0.92 (95% CI 0.85-1.00); number needed to screen 303 to prevent one lung cancer death. Lung cancer incidence rate ratio 1.01 (0.95-1.09). Estimated overdiagnosis 3.1% overall (20 of 649), 79% for bronchioloalveolar carcinoma (75 of 95).",
    "Conclusion: the reduction in lung cancer deaths was sustained, and the earlier excess incidence was no longer seen.",
], read=[("article PDF", "https://jhanley.biostat.mcgill.ca/bios601/Intensity-Rate/PinskyJTO2019.pdf")])

NELSON = E("NELSON (Netherlands and Belgium)", "volume CT screening at baseline, 1, 3 and 5.5 years vs no screening", [
    "Randomised; 13,195 men (primary analysis: 6583 screening, 6612 control) and 2594 women (subgroup), aged 50-74, current or former smokers. Minimum follow-up 10 years. Adherence 90.0% (men).",
    "de Koning HJ, van der Aalst CM, de Jong PA, Scholten ET, Nackaerts K, Heuvelmans MA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382(6):503-513. "
    + doi("10.1056/NEJMoa1911793") + ", " + pm(31995683) + ".",
    ("Outcomes at 10 years:", [
        "Lung cancer mortality, men: rate ratio 0.76 (95% CI 0.61-0.94), p=0.01 (2.50 vs 3.30 deaths per 1000 person-years). Women: 0.67 (0.38-1.14).",
        "Incidence (men) 5.58 vs 4.91 per 1000 person-years (rate ratio 1.14, 0.97-1.33). Screen-detected cancers: 58.6% stage IA-IB, 9.4% stage IV.",
        "2.1% of scans positive, 9.2% indeterminate; positive predictive value 43.5%. Overdiagnosis estimate 8.9% at 11 years (95% CI -18.2 to 32.4).",
    ]),
    "Conclusion: volume CT screening lowered lung cancer mortality with low rates of follow-up procedures.",
], read=[("full text (Leiden University repository)", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3511845/view")])

MILD = E("MILD (Milan, Italy)", "annual or biennial LDCT for a median of 6.2 years vs no screening", [
    "Randomised; 4099 participants (annual 1190, biennial 1186, control 1723); 39,293 person-years of follow-up, 71% reaching 10 years.",
    "Pastorino U, Silva M, Sestini S, Sabia F, Boeri M, Cantarutti A, Sverzellati N, Sozzi G, Corrao G, Marchianò A. Prolonged lung cancer screening reduced 10-year mortality in the MILD trial: new confirmation of lung cancer screening efficacy. Ann Oncol 2019;30(7):1162-1169. "
    + doi("10.1093/annonc/mdz117") + ", " + pm(30937431) + ".",
    "10-year lung cancer mortality HR 0.61 (95% CI 0.39-0.95); overall mortality HR 0.80 (0.62-1.03). Beyond year 5 (landmark): lung cancer mortality HR 0.42 (0.22-0.79), overall mortality HR 0.68 (0.49-0.94).",
    "Biennial vs annual (Pastorino, Eur J Cancer 2019;118:142-148, " + doi("10.1016/j.ejca.2019.06.009") + "): lung cancer mortality HR 1.10 (0.59-2.05), overall mortality HR 0.80 (0.57-1.12), with about 38% fewer scans; not powered for formal non-inferiority.",
    "Conclusion: screening beyond 5 years enhanced the benefit, even with biennial rounds.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6637372"),
         ("biennial vs annual (repository PDF)", "https://www.boa.unimib.it/retrieve/e39773b8-5176-35a3-e053-3a05fe0aac26/330052.pdf")])

UKLS = E("UKLS (UK)", "single LDCT screen vs usual care, with an international meta-analysis", [
    "Randomised; 4055 participants aged 50-75 with a 5-year LLPv2 risk of 4.5% or more (1987 screening and 1981 control analysed). Median follow-up 7.3 years.",
    "Field JK, Vulkan D, Davies MPA, Baldwin DR, Brain KE, Devaraj A, et al. Lung cancer mortality reduction by LDCT screening: UKLS randomised trial results and international meta-analysis. Lancet Reg Health Eur 2021;10:100179. "
    + doi("10.1016/j.lanepe.2021.100179") + ".",
    "Lung cancer deaths 30 vs 46: relative rate 0.65 (95% CI 0.41-1.02), p=0.062. Meta-analysis of 9 randomised trials: relative rate 0.84 (0.76-0.92).",
], read=[("abstract (University of Liverpool repository)", "https://livrepository.liverpool.ac.uk/3137057/")], tags=["Abstract only"])

COCHRANE_SCREEN = E("Cochrane review (Bonney 2022)", "LDCT screening vs no screening or chest radiography", [
    "Systematic review of 11 trials, 94,445 participants; 8 trials (91,122) in the mortality meta-analysis.",
    "Bonney A, Malouf R, Marchal C, Manners D, Fong KM, Marshall HM, Irving LB, Manser R. Impact of low-dose computed tomography (LDCT) screening on lung cancer-related mortality. Cochrane Database Syst Rev 2022;(8):CD013829. "
    + doi("10.1002/14651858.CD013829.pub2") + ".",
    ("Outcomes:", [
        "Lung cancer mortality RR 0.79 (95% CI 0.72-0.87), moderate certainty; all-cause mortality RR 0.95 (0.91-0.99), moderate certainty.",
        "Overdiagnosis 18% (risk difference 0.18, -0.00 to 0.36), low certainty. Invasive tests RR 2.60 (2.41-2.80). 60-day postoperative mortality RR 0.68 (0.24-1.94).",
    ]),
    "Conclusion: LDCT screening reduces lung cancer mortality in high-risk adults with significant smoking exposure; harms data are limited and overdiagnosis is a concern.",
], read=[("abstract (Cochrane Library PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013829.pub2/pdf/CDSR/CD013829/CD013829_abstract.pdf")],
   tags=["Meta-analysis", "Abstract only"])

G_USPSTF = G("after:Screening", "USPSTF 2021", [
    ("Who:", "annual LDCT for adults aged 50 to 80 years with a 20 pack-year smoking history who currently smoke or quit within the past 15 years (replaces the 2013 criteria of age 55-80 and 30 pack-years).", "Grade B"),
    ("When to stop:", "once a person has not smoked for 15 years, or develops a health problem that substantially limits life expectancy or the ability or willingness to have curative lung surgery.", ""),
], "US Preventive Services Task Force; Krist AH, et al. Screening for lung cancer: US Preventive Services Task Force recommendation statement. JAMA 2021;325(10):962-970. "
   + doi("10.1001/jama.2021.1117") + ", " + pm(33687470) + ". Read at: "
   + a("https://uspstf.ahrq.gov/uspstf/recommendation/lung-cancer-screening?ds=1", "USPSTF final recommendation (9 March 2021)") + ".")

write("NSCLC/Screening",
      "Added NELSON, MILD, UKLS (with its meta-analysis), the NLST extended follow-up, the 2022 Cochrane meta-analysis, and the USPSTF 2021 recommendation.",
      D, [S("after:Screening", "Randomised trials and meta-analyses since NLST (NeoRO, December 2026)",
            [NLST_LT, NELSON, MILD, UKLS, COCHRANE_SCREEN],
            intro="NELSON, listed above as ongoing, has reported."), G_USPSTF])

# ================================================================== Staging (IASLC / UICC / AJCC 9th edition)

STAGE9_SUMMARY = HTML("top", (
    "<h4>9th edition TNM (IASLC; UICC and AJCC), in use from January 2025 (NeoRO, December 2026)</h4>"
    "<ul>"
    "<li><b>T:</b> descriptors unchanged from the 8th edition.</li>"
    "<li><b>N:</b> N0, N1 and N3 unchanged. N2 split into <b>N2a</b> (single ipsilateral mediastinal or subcarinal station) and <b>N2b</b> (multiple N2 stations).</li>"
    "<li><b>M:</b> M1a and M1b unchanged. M1c split into <b>M1c1</b> (multiple extrathoracic metastases in one organ system) and <b>M1c2</b> (in multiple organ systems); both stay stage IVB. No number of lesions was adopted.</li>"
    "<li><b>Stage moves:</b> T1N1 from IIB to IIA; T1N2a to IIB; T3N2a to IIIA; T2aN2b and T2bN2b to IIIB. The IASLC proposal lists only these moves.</li>"
    "<li><b>Resulting N1-N2 groups:</b> IIA T1N1; IIB T1N2a, T2N1, T3N0; IIIA T1N2b, T2-3N2a, T3N1, T4N0-1; IIIB T2-3N2b, T4N2a-b.</li>"
    "<li class=\"src\">Read at: " + a("https://pesquisa.bvsalud.org/portal/resource/es/mdl-38447919", "IASLC stage-group proposal (abstract)") + "; "
    + a("https://link.springer.com/article/10.1007/s00330-024-11345-8", "Argentieri, Eur Radiol 2025 (T unchanged; January 2025)") + "; "
    + a("https://www.mdpi.com/2072-6694/18/4/702", "Sassorossi, Cancers 2026 (N1-N2 groups, Methods)") + ".</li>"
    "</ul>"))

RAMI = E("IASLC stage groups (Rami-Porta 2024)", "proposals for the 9th edition stage groups", [
    "IASLC database of 124,581 patients diagnosed 2011-2019; 76,518 analysed after exclusions (58,193 clinical, 39,192 pathological, 62,611 best stage). Stage groupings tested by recursive partitioning, homogeneity and discrimination, survival differences, multivariable regression and generalisability.",
    "Rami-Porta R, Nishimura KK, Giroux DJ, Detterbeck F, Cardillo G, Edwards JG, et al. The International Association for the Study of Lung Cancer Lung Cancer Staging Project: proposals for revision of the TNM stage groups in the forthcoming (ninth) edition of the TNM classification for lung cancer. J Thorac Oncol 2024;19(7):1007-1027. "
    + doi("10.1016/j.jtho.2024.02.011") + ", " + pm(38447919) + ".",
    "Proposed moves: T1N1 to IIA, T1N2a to IIB, T3N2a to IIIA, T2aN2b and T2bN2b to IIIB; M1c1 and M1c2 remain IVB. The abstract gives no survival figures; the authors report consistent ordering, discrimination and generalisability.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/portal/resource/es/mdl-38447919"),
         ("citation (MSKCC)", "https://synapse.mskcc.org/synapse/works/217034")], tags=["Abstract only"])

HUANG = E("IASLC N descriptors (Huang 2024)", "proposals for the 9th edition N category", [
    "Clinical N data in 45,032 and pathological N data in 35,009 patients.",
    "Huang J, Osarogiagbon RU, Giroux DJ, Nishimura KK, Bille A, Cardillo G, Detterbeck F, Kernstine K, et al. The IASLC Lung Cancer Staging Project: proposals for the revision of the N descriptors in the forthcoming 9th edition of the TNM classification for lung cancer. J Thorac Oncol 2024;19(5):766-785. "
    + doi("10.1016/j.jtho.2023.10.012") + ", " + pm(37866624) + ".",
    "5-year overall survival by 8th-edition N category: clinical N0 76%, N1 52%, N2 38%, N3 25%; pathological N0 83%, N1 58%, N2 47%, N3 28%.",
    "N2b vs N2a: HR 1.27 (95% CI 1.13-1.43) clinical and 1.46 (1.32-1.62) pathological, both p<0.0001.",
    "Recommendation: carry N0-N3 forward and add N2a (single station) and N2b (multiple stations).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12323887")])

MDESC = E("IASLC M descriptors (2024)", "proposals for the 9th edition M category", [
    "14,937 patients with stage IVA-IVB NSCLC from the IASLC database.",
    "The International Association for the Study of Lung Cancer Staging Project for Lung Cancer: proposals for the revision of the M descriptors in the forthcoming ninth edition of the TNM classification for lung cancer. J Thorac Oncol 2024;19(5):786-802. " + pm(38320664) + ". Authors not read.",
    "Prognosis worsened with more metastatic lesions and with more organ systems involved; after adjustment, M1c with a single extrathoracic organ system differed from M1c with several. Recommendation: keep M1a and M1b; split M1c into M1c1 and M1c2; no lesion number adopted.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-38320664")], tags=["Abstract only"])

write("NSCLC/Staging",
      "Added a summary of the 9th edition TNM (IASLC/UICC/AJCC, 2025: N2a/N2b, M1c1/M1c2, stage moves) and the three IASLC proposal papers with the N-category survival figures.",
      D, [STAGE9_SUMMARY, S("top", "IASLC 9th edition proposal papers (NeoRO, December 2026)", [RAMI, HUANG, MDESC])])

# ================================================================== Overview

OVERVIEW_BOX = HTML("after:Survival_by_stage", (
    "<h4>Newer survival figures (NeoRO, December 2026)</h4>"
    "<ul><li>IASLC database for the 9th edition (patients diagnosed 2011-2019): 5-year overall survival by N category, clinical N0 76%, N1 52%, N2 38%, N3 25%; pathological N0 83%, N1 58%, N2 47%, N3 28% (Huang J et al. J Thorac Oncol 2024;19(5):766-785, "
    + doi("10.1016/j.jtho.2023.10.012") + "; read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12323887", "PMC full text") + "). "
    "The 9th edition stage groups are summarised on " + L_STAGE + ".</li>"
    "<li>Screening trials (NELSON, MILD, UKLS, Cochrane 2022, USPSTF 2021) are on " + L_SCREEN + "; oligometastatic disease is on " + L_SPEC + ".</li></ul>"))

write("NSCLC/Overview",
      "Added a short box with IASLC 9th-edition survival by N category and links to the updated staging, screening and oligometastatic pages.",
      D, [OVERVIEW_BOX])

# ================================================================== Guidelines (index)

G_INDEX = G("top", "Current NSCLC guidelines (index, December 2026)", [
    ("ESMO 2025, early and locally advanced NSCLC:", "diagnosis, staging, treatment algorithms for resectable and unresectable disease, follow-up. Ann Oncol 2025;36(11):1245-1262 (" + a("https://pure.skku.edu/en/publications/early-and-locally-advanced-non-small-cell-lung-cancer-esmo-clinic/", "record") + "). Replaces ESMO 2017 and its 2021 eUpdate (" + a("https://esmo.org/guidelines/lung-and-chest-tumours/early-stage-and-locally-advanced-non-metastatic-non-small-cell-lung-cancer/eupdate-early-and-locally-advanced-non-small-cell-lung-cancer-nsclc-treatment-recommendations2", "eUpdate") + ").", ""),
    ("ESMO 2023, metastatic NSCLC:", "oncogene-addicted (Hendriks LE, Kerr K, Menis J, et al. Ann Oncol 2023;34(4):339-357; " + a("https://esmo.org/guidelines/lung-and-chest-tumours/clinical-practice-living-guidelines-metastatic-non-small-cell-lung-cancer", "ESMO page") + ") and non-oncogene-addicted (Hendriks LE, Kerr KM, Menis J, Mok TS, Nestle U, Passaro A, et al. Ann Oncol 2023;34(4):358-376; " + a("https://cris.maastrichtuniversity.nl/en/publications/non-oncogene-addicted-metastatic-non-small-cell-lung-cancer-esmo-/", "record") + ").", ""),
    ("ASCO 2022, stage III NSCLC:", "work-up, surgery, neoadjuvant and adjuvant therapy, unresectable disease. Daly ME, Singh N, Ismaila N, et al. J Clin Oncol 2022;40(12):1356-1384, " + doi("10.1200/JCO.21.02528") + " (" + a("https://synapse.mskcc.org/synapse/works/194153", "record") + "); rapid recommendation update J Clin Oncol 2024;42(25):3058-3060 (" + a("https://profiles.wustl.edu/en/publications/management-of-stage-iii-non-small-cell-lung-cancer-asco-guideline-3/", "record") + ").", ""),
    ("ASTRO 2023, stage III NSCLC:", "radiotherapy summary of the ASCO guideline (concurrent platinum-doublet chemoradiotherapy, 60 Gy, then durvalumab; PORT not routine after complete resection of N2 disease). Simone CB, Bradley J, Chen AB, et al. Pract Radiat Oncol 2023;13(3):195-202, " + doi("10.1016/j.prro.2023.01.005") + " (" + a("https://mdanderson.elsevierpure.com/en/publications/astro-radiation-therapy-summary-of-the-asco-guideline-on-manageme", "abstract") + ").", ""),
    ("ASTRO/ESTRO 2023, oligometastatic NSCLC:", "local therapy for up to 5 extracranial metastases. Iyengar P, All S, Berry MF, et al. Pract Radiat Oncol 2023;13(5):393-412, " + doi("10.1016/j.prro.2023.04.004") + ". Details on " + L_SPEC + ".", ""),
    ("ASTRO 2017, SBRT for early-stage NSCLC:", "operable patients, central, large and multiple tumours, salvage. Videtic GMM, Donington J, Giuliani M, et al. Pract Radiat Oncol 2017;7(5):295-301, " + doi("10.1016/j.prro.2017.04.014") + ", " + pm(28596092) + " (" + a("https://synapse.mskcc.org/synapse/works/115726", "abstract") + "). Details on " + L_ESI + ".", ""),
    ("ESTRO-ACROP 2017, SBRT for peripheral early-stage NSCLC:", "implementation and practice; 3 x 15 Gy (peripheral) or 4 x 12 Gy (broad chest wall contact). Guckenberger M, Andratschke N, Dieckmann K, et al. Radiother Oncol 2017;124(1):11-17, " + doi("10.1016/j.radonc.2017.05.012") + " (" + a("https://repub.eur.nl/pub/108712", "abstract") + ").", ""),
    ("ESTRO-ACROP 2018, target volumes in locally advanced NSCLC:", "imaging, GTV, CTV (definitive and adjuvant) and PTV. Nestle U, De Ruysscher D, Ricardi U, et al. Radiother Oncol 2018;127(1):1-5, " + doi("10.1016/j.radonc.2018.02.023") + " (" + a("https://boris.unibe.ch/114601", "abstract") + ").", ""),
    ("IASLC 2024, 9th edition TNM:", "Rami-Porta R, et al. J Thorac Oncol 2024;19(7):1007-1027, " + doi("10.1016/j.jtho.2024.02.011") + ". Summary on " + L_STAGE + ".", ""),
    ("USPSTF 2021, screening:", "annual LDCT, age 50-80, 20 pack-years, quit within 15 years (grade B). JAMA 2021;325(10):962-970, " + doi("10.1001/jama.2021.1117") + ". Details on " + L_SCREEN + ".", ""),
    ("NCCN, NSCLC:", "updated several times a year (Version 4.2026 dated 1 April 2026 on a guideline listing, " + a("https://www.medthority.com/guidelines/lung-cancer/nonsmall-cell-lung-cancer-version-4.2026-nccn-clinical-practice-guidelines-in-oncology", "Medthority") + "); full text at " + a("https://www.nccn.org/", "nccn.org") + " after free registration.", ""),
    ("Palliative thoracic RT:", "ASTRO 2018 and others are on " + L_PALLG + ".", ""),
], "Each line was checked against its journal record, abstract or society page on 2026-12-23 (links in each line). The links in the wikibook list below are mostly historical.")

write("NSCLC/Guidelines",
      "Added an index of current NSCLC guidelines (ESMO 2025 and 2023, ASCO 2022/2024, ASTRO 2023 and 2017, ASTRO/ESTRO 2023, ESTRO-ACROP 2017 and 2018, IASLC 9th edition, USPSTF 2021, NCCN).",
      D, [G_INDEX])

# ================================================================== Lung brachytherapy

G_ABS = G("after:Guidelines", "ABS 2016", [
    ("Endobronchial brachytherapy:", "recommended for palliation of central obstructing lesions, particularly after prior external beam RT.", ""),
    ("Interstitial implants:", "after incomplete resection may improve outcomes and palliation.", ""),
    ("CT-guided intratumoral implants:", "early reports support use within clinical studies.", ""),
    ("After sublobar resection:", "routine brachytherapy is not recommended unless within a clinical trial or registry (consistent with ACOSOG Z4032 above).", ""),
], "American Brachytherapy Society consensus guidelines for thoracic brachytherapy for lung cancer. Brachytherapy 2016;15(1):1-11. " + pm(26561277)
   + ". Read at: " + a("https://pesquisa.bvsalud.org/portal/resource/pt/mdl-26561277", "abstract (BVS/MEDLINE)") + ". Authors not read.")

EBB_NOTE = HTML("after:Palliative_Endobronchial_Brachytherapy", (
    "<p>The 2012 update of the Cochrane review (Reveiz 2012, 14 RCTs, 953 patients) and the Munich randomised trial of two HDR fractionations (Niemoeller 2013) are summarised with figures on "
    + L_PALL + "; re-irradiation with endobronchial brachytherapy is on " + L_REIRR + " (NeoRO, December 2026).</p>"))

write("NSCLC/Lung_Brachytherapy",
      "Added the ABS 2016 thoracic brachytherapy guideline and a pointer to the palliative endobronchial brachytherapy evidence on the NSCLC palliation page.",
      D, [G_ABS, EBB_NOTE])

# ================================================================== Miscellaneous (EGFR)

FLAURA = E("FLAURA (international), final overall survival", "osimertinib 80 mg daily vs gefitinib 250 mg or erlotinib 150 mg daily, untreated EGFR-mutated (exon 19 deletion or L858R) advanced NSCLC", [
    "Randomised, double-blind phase III; 556 patients (279 osimertinib, 277 comparator).",
    "Ramalingam SS, Vansteenkiste J, Planchard D, et al. Overall survival with osimertinib in untreated, EGFR-mutated advanced NSCLC. N Engl J Med 2020;382(1):41-50. " + doi("10.1056/NEJMoa1913662") + ".",
    "Median overall survival 38.6 months (95% CI 34.5-41.8) vs 31.8 months (26.6-36.0); HR 0.799 (95.05% CI 0.641-0.997), p=0.046; 3-year survival 54% vs 44%. Median exposure 20.7 vs 11.5 months. Grade 3 or worse adverse events 42% vs 47%.",
    "Conclusion: first-line osimertinib improved overall survival over gefitinib or erlotinib.",
], read=[("full text (University of Parma repository)", "https://air.unipr.it/bitstream/11381/2872427/3/Flaura.pdf")])

write("NSCLC/Miscellaneous",
      "Added the FLAURA overall survival analysis (osimertinib vs gefitinib or erlotinib) with links to the pages carrying adjuvant and post-chemoradiotherapy EGFR inhibitor trials.",
      D, [S("after:Erlotinib_(Tarceva)", "Third-generation EGFR inhibitor (NeoRO, December 2026)", [FLAURA],
            intro="Osimertinib after resection (ADAURA) is on " + L_ESO + "; after definitive chemoradiotherapy (LAURA) on " + L_LAU + ".")])

# ================================================================== Special situations: oligometastatic NSCLC

GOMEZ = E("MD Anderson and partners (Gomez; NCT01725165), long-term results", "local consolidative therapy (LCT: RT or surgery to all active sites) plus maintenance or observation vs maintenance or observation, oligometastatic NSCLC", [
    "Multicentre randomised phase II (3 institutions); 49 randomised (74 enrolled) before the data monitoring committee closed it early for a PFS benefit. Stage IV, 3 or fewer metastases, ECOG 0-2, no progression after front-line systemic therapy (4 or more cycles of platinum doublet, or 3 or more months of EGFR or ALK inhibitor). Primary endpoint: PFS.",
    "Gomez DR, Tang C, Zhang J, et al. Local consolidative therapy vs. maintenance therapy or observation for patients with oligometastatic non-small-cell lung cancer: long-term results of a multi-institutional, phase II, randomized study. J Clin Oncol 2019;37(18):1558-1565. "
    + doi("10.1200/JCO.19.00201") + ", " + pm(31067138) + ".",
    ("Outcomes (median follow-up 38.8 months):", [
        "PFS median 14.2 vs 4.4 months, p=0.022.",
        "Overall survival median 41.2 vs 17.0 months, p=0.017; multivariable HR 0.46 (95% CI 0.21-0.99), p=0.048.",
        "9 of 20 patients progressing on maintenance or observation received LCT at progression.",
    ]),
    "Toxicity: no new grade 3 or worse events beyond those reported earlier.",
    "Conclusion: LCT improved PFS and overall survival; small, before immunotherapy, phase III trials needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/6599408")], tags=["Randomised phase II", "Closed early: 49 patients"])

IYENGAR = E("UT Southwestern (Iyengar; NCT02045446)", "consolidative SAbR to all sites plus maintenance chemotherapy vs maintenance chemotherapy, limited metastatic NSCLC", [
    "Single-institution randomised phase II; 29 patients (14 vs 15); primary plus up to 5 metastatic sites, no EGFR or ALK alteration, stable disease or partial response after 4-6 cycles of platinum chemotherapy. SAbR 21-27 Gy x1, 26.5-33 Gy in 3, or 30-37.5 Gy in 5 fractions (45 Gy in 15 allowed). Closed early after an unplanned interim analysis (29 of 36 planned).",
    "Iyengar P, Wardak Z, Gerber DE, et al. Consolidative radiotherapy for limited metastatic non-small-cell lung cancer: a phase 2 randomized clinical trial. JAMA Oncol 2018;4(1):e173501 (online 2017). "
    + doi("10.1001/jamaoncol.2017.3501") + ", " + pm(28973074) + ".",
    "Median follow-up 9.6 months. PFS 9.7 vs 3.5 months, HR 0.304 (95% CI 0.113-0.815), p=0.01. No in-field failures after SAbR. Toxicity similar (4 grade 3 events with SAbR; 2 grade 3 and 1 grade 4 with maintenance alone; no grade 5).",
    "Conclusion: SAbR nearly tripled PFS with similar toxicity; not powered for overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5833648")], tags=["Randomised phase II", "Closed early: 29 patients"])

SINDAS = E("SINDAS (China; NCT02893332)", "first-generation EGFR inhibitor with or without upfront RT to all sites, synchronous oligometastatic EGFR-mutated NSCLC", [
    "Open-label randomised phase III, stopped at a prespecified interim analysis at 68% accrual; 133 patients (65 TKI alone, 68 TKI plus RT). Treatment-naive EGFR exon 19 deletion or exon 21 mutation, 5 or fewer metastases (2 or fewer per organ), no brain metastases. Gefitinib, erlotinib or icotinib; RT 25-40 Gy in 5 fractions to all metastases and the primary tumour or involved nodes. Primary endpoint: PFS.",
    "Wang XS, Bai YF, Verma V, et al. Randomized trial of first-line tyrosine kinase inhibitor with or without radiotherapy for synchronous oligometastatic EGFR-mutated non-small cell lung cancer. J Natl Cancer Inst 2023;115(6):742-748 (online 2022). "
    + doi("10.1093/jnci/djac015") + ", " + pm(35094066) + ".",
    "Median follow-up 23.6 months. PFS 12.5 vs 20.2 months (HR 0.22, 95% CI 0.17-0.46, p<0.001); overall survival 17.4 vs 25.5 months (HR 0.44, 0.28-0.68, p<0.001). Symptomatic grade 3-4 pneumonitis 6% with RT vs 1.5%; no grade 5.",
    "Conclusion: upfront RT added to first-line TKI improved PFS and overall survival; osimertinib was not used. The PMC record links an expression of concern and a correction for this article.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10248839")], tags=["Closed early at interim: 133 patients", "Expression of concern"])

LU002 = E("NRG-LU002 (68 sites)", "maintenance systemic therapy (MST) with or without local consolidative therapy (SBRT, hypofractionated RT and/or surgery) to all residual sites, limited metastatic NSCLC", [
    "Randomised phase II (1:2); 215 patients (81 MST, 134 LCT plus MST); up to 3 residual extracranial metastatic sites with stable disease or partial response after 4 courses of first-line therapy; 90% received immunotherapy-based treatment. Primary endpoint: PFS.",
    "Iyengar P, Hu C, Gomez D, et al. Multicenter randomized phase II trial of maintenance systemic therapy versus local consolidative therapy plus maintenance systemic therapy for limited metastatic non-small cell lung cancer (NRG-LU002). J Clin Oncol 2026 (online 23 November 2026). "
    + doi("10.1200/JCO-25-02395") + ", " + pm(43071915) + ".",
    "Median follow-up 21.9 months. PFS at 1 year 48.0% (MST) vs 51.5% (LCT), at 2 years 35.9% vs 40.1%; HR 0.93, p=0.66 (immunotherapy subgroup 0.90). Overall survival HR 1.05.",
    "Toxicity: grade 2 or worse adverse events 84% (LCT) vs 73% (p=0.05); grade 3 or worse pneumonitis 10% vs 1% (p=0.02); early pneumonitis was linked to worse PFS and overall survival.",
    "Conclusion: adding LCT to immunotherapy-based first-line treatment did not improve PFS or overall survival; toxicity reduced maintenance delivery.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/43071915/")], tags=["Randomised phase II", "Abstract only"])

SARON = E("SARON (UK, 19 centres; Cancer Research UK, UCL)", "first-line systemic therapy with or without radical RT to the primary and nodes plus SABR to all metastases, synchronous oligometastatic NSCLC", [
    "Randomised phase II; 140 patients with 1-5 metastases in 3 or fewer organs and no actionable genomic alteration; the control arm included immunotherapy from January 2020. Primary endpoint: overall survival. Chief investigator F. McDonald.",
    "ESMO Congress 2026, abstract 2613O (25 October 2026). No journal publication found.",
    "Median follow-up 37.4 months. Overall survival 31 vs 28 months (RT vs systemic therapy alone), HR 0.99 (95% CI 0.63-1.55), p=0.95. PFS 13.9 vs 8.9 months, HR 0.64 (0.43-0.95), p=0.03. 12-month local failure 13% vs 39.5% (p<0.01).",
    "Toxicity: grade 3 or worse adverse events 28.6% in each arm; six grade 3 events possibly related to RT; quality of life similar.",
    "Conclusion: consolidation RT improved local control and PFS but not overall survival.",
], read=[("congress report (ASCO Post)", "https://ascopost.com/articles/2026/10-october/radiation-added-to-systemic-therapy-improves-pfs-but-not-os-for-oligometastatic-nsclc/"),
         ("UCL news", "https://www.ucl.ac.uk/news/2026/oct/advanced-lung-cancer-patients-lived-56-longer-progression-free-added-radiotherapy")],
   tags=["Randomised phase II", "Congress report only"])

CURB = E("CURB (Memorial Sloan Kettering)", "standard-of-care systemic therapy with or without SBRT to all progressive sites, oligoprogressive NSCLC or breast cancer", [
    "Open-label randomised phase II; 106 patients (NSCLC 59: 28 standard of care, 31 SBRT; breast 47) with 5 or fewer progressive lesions on PET-CT or CT. Primary endpoint: PFS.",
    "Tsai CJ, Yang JT, Shaverdian N, et al. Standard-of-care systemic therapy with or without stereotactic body radiotherapy in patients with oligoprogressive breast cancer or non-small-cell lung cancer (Consolidative Use of Radiotherapy to Block [CURB] oligoprogression): an open-label, randomised, controlled, phase 2 study. Lancet 2024;403(10422):171-182. "
    + pm(38104577) + ".",
    "Median follow-up 11.6-12.1 months. PFS overall 3.2 vs 7.2 months, HR 0.53 (95% CI 0.35-0.81), p=0.0035. NSCLC: 10.0 months with SBRT vs 2.2 months, HR 0.41 (0.22-0.75), p=0.0039. Breast: HR 0.78 (0.43-1.43), p=0.43.",
    "Toxicity: grade 2 or worse adverse events 41% (standard of care) vs 62% (SBRT); SBRT-related grade 2 or worse in 16%.",
    "Conclusion: SBRT added to standard of care prolonged PFS in oligoprogressive NSCLC but not in breast cancer.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/brasil/resource/en/mdl-38104577")], tags=["Randomised phase II", "Abstract only"])

G_OLIGO = G("after:Practice_Guidelines", "ASTRO/ESTRO 2023, oligometastatic NSCLC", [
    ("Selection:", "definitive local therapy only for 5 or fewer extracranial metastases, when technically feasible and clinically safe for all sites; adding it to standard systemic therapy is conditionally recommended in selected synchronous, metachronous, oligopersistent or oligoprogressive disease.", "conditional"),
    ("Modalities:", "RT and surgery are the recommended definitive modalities; RT may be preferred with several organ systems or to limit interruption of systemic therapy, surgery when large tissue samples are needed; highly conformal RT and minimally invasive surgery to limit toxicity.", "strong (technique)"),
    ("Timing:", "upfront local therapy for symptomatic metastases; for asymptomatic synchronous disease, at least 3 months of standard systemic therapy first.", ""),
    ("Dose:", "hypofractionated RT or SBRT preferred when appropriate.", ""),
    ("Approach:", "patient-centred multidisciplinary decision.", "strong"),
], "Iyengar P, All S, Berry MF, Boike TP, Bradfield L, et al. (24 authors; last author Guckenberger M). Treatment of oligometastatic non-small cell lung cancer: an ASTRO/ESTRO clinical practice guideline. Pract Radiat Oncol 2023;13(5):393-412. "
   + doi("10.1016/j.prro.2023.04.004") + ". Read at: " + a("https://cris.maastrichtuniversity.nl/en/publications/treatment-of-oligometastatic-non-small-cell-lung-cancer-an-astroe/", "abstract (Maastricht University)") + "; "
   + a("https://ascopost.com/articles/2023/04-april/astro-and-estro-issue-new-clinical-guidelines-on-local-therapy-for-patients-with-oligometastatic-nsclc/", "ASCO Post summary") + ". The NRG-LU002 and SARON results above postdate this guideline.")

write("NSCLC/Special_Situations",
      "Added randomised trials of local consolidative therapy in oligometastatic NSCLC (MD Anderson LCT, UT Southwestern, SINDAS, NRG-LU002, SARON), the CURB oligoprogression trial, and the ASTRO/ESTRO 2023 guideline.",
      D, [S("after:Practice_Guidelines", "Oligometastatic NSCLC: local consolidative therapy, randomised trials (NeoRO, December 2026)",
            [GOMEZ, IYENGAR, SINDAS, LU002, SARON],
            intro="Synchronous or residual oligometastatic NSCLC after first-line systemic therapy. Trials across histologies (SABR-COMET and others) are on " + L_OLIGO
                  + ". The two earlier trials, without immunotherapy, showed PFS and (Gomez) overall survival gains; the larger immunotherapy-era trials NRG-LU002 and SARON showed no overall survival benefit."),
          S("after:Practice_Guidelines", "Oligoprogressive NSCLC (NeoRO, December 2026)", [CURB],
            intro="For re-irradiation of an isolated local recurrence see " + L_REIRR + "."),
          G_OLIGO])

# ================================================================== LCNEC

JCOG1205 = E("JCOG1205/1206 (Japan)", "adjuvant irinotecan-cisplatin (IP) vs etoposide-cisplatin (EP), completely resected high-grade neuroendocrine carcinoma (LCNEC or SCLC) of the lung", [
    "Randomised phase III, April 2013-October 2018; 221 patients (EP 111, IP 110); 104 LCNEC or combined LCNEC, 117 SCLC or combined SCLC. Primary endpoint: relapse-free survival (RFS). Stopped for futility at the second interim analysis.",
    "Kenmotsu H, et al. Randomized phase III study of irinotecan plus cisplatin versus etoposide plus cisplatin for completely resected high-grade neuroendocrine carcinoma of the lung: JCOG1205/1206. J Clin Oncol 2020. " + doi("10.1200/JCO.20.01806")
    + ". Final overall survival: Niho S, Kenmotsu H, Tsuboi M, et al. ESMO Congress 2024, abstract 1788P.",
    ("Outcomes (EP vs IP):", [
        "Primary analysis (median follow-up 24.1 months): 3-year RFS 65.4% vs 69.0%, HR 1.076 (95% CI 0.666-1.738), p=0.619; LCNEC 66.5% vs 72.0%, HR 1.072 (0.517-2.222). 3-year overall survival 84.1% vs 79.0%.",
        "Final analysis (median follow-up 71.0 months): 5-year overall survival 73.5% vs 72.4%, HR 1.175 (0.742-1.861); 5-year RFS 65.7% vs 65.2%, HR 1.026 (0.670-1.569). LCNEC: 5-year overall survival 78.0% vs 74.5%, HR 1.352 (0.672-2.720).",
    ]),
    "Toxicity (grade 3-4, EP vs IP): neutropenia 97% vs 36%, febrile neutropenia 20% vs 4%, diarrhoea 1% vs 8%, anorexia 6% vs 11%.",
    "Conclusion: IP was not superior; EP remains the standard adjuvant regimen. 5-year overall survival exceeded 70% in both arms.",
], read=[("primary report (ASCO Post)", "https://ascopost.com/articles/2020/11-november/adjuvant-irinotecancisplatin-vs-etoposidecisplatin-for-resected-high-grade-neuroendocrine-carcinoma-of-the-lung/"),
         ("final OS abstract (ESMO OncologyPRO)", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/final-overall-survival-analysis-of-jcog1205-1206-phase-iii-study-of-irinotecan-cisplatin-ip-versus-etoposide-cisplatin-ep-for-completely-resec")],
   tags=["Abstract only", "Stopped for futility"])

from ne_merge import extra  # noqa: E402  (boxes added on 25 December 2026 with the neuroendocrine section)

write("NSCLC/LCNEC",
      "Added JCOG1205/1206, the phase III of adjuvant irinotecan-cisplatin vs etoposide-cisplatin in resected high-grade neuroendocrine carcinoma including LCNEC, with its final overall survival; 25 December 2026: SBRT, chemoradiotherapy, PCI and chemotherapy evidence (registries, series and one meta-analysis).",
      "2026-12-25", extra("NSCLC/LCNEC", [S("after:Treatment_Overview", "Randomised evidence: adjuvant chemotherapy (NeoRO, December 2026)", [JCOG1205],
            intro="No randomised trial of radiotherapy specific to LCNEC was found. The ENETS 2025 guidance covers lung carcinoids, not LCNEC.")]))

# ================================================================== Randomized (index)

RAND_BOX = HTML("top", (
    "<h4>Newer randomised (level 1) evidence on other NSCLC pages (NeoRO, December 2026)</h4>"
    "<p>This list predates most current trials. NeoRO adds newer randomised trials and meta-analyses on the topic pages:</p><ul>"
    "<li>" + L_ESO + " and " + L_LAR + ": PORT (Lung ART, PORT-C), sublobar resection (JCOG0802, CALGB 140503), adjuvant targeted and immunotherapy (ADAURA, ALINA, IMpower010, PEARLS), perioperative immunotherapy (CheckMate 816, KEYNOTE-671, AEGEAN, CheckMate 77T), induction chemoradiotherapy (ESPATUE, SAKK 16/00).</li>"
    "<li>" + L_ESI + ": SBRT vs surgery and fractionation (RTOG 0915, RTOG 0813, CHISEL, SPACE, LUSTRE, SUNSET), SBRT with immunotherapy (I-SABR, KEYNOTE-867).</li>"
    "<li>" + L_LAU + ": consolidation and concurrent immunotherapy (PACIFIC, PACIFIC-2, GEMSTONE-301, SKYSCRAPER-03), osimertinib after chemoradiotherapy (LAURA), dose and adaptive RT (RTOG 0617 long-term, PET-boost, RTOG 1106).</li>"
    "<li>" + L_SPEC + ": oligometastatic and oligoprogressive disease (MD Anderson LCT, SINDAS, NRG-LU002, SARON, CURB).</li>"
    "<li>" + L_PCI + " (RTOG 0214 long-term, IPD meta-analysis), " + L_PROT + " (MD Anderson/MGH proton trial), " + L_SCREEN + " (NELSON, MILD), " + L_LCNEC + " (JCOG1205/1206), " + L_MISC + " (FLAURA), " + L_PALL + ".</li>"
    "</ul>"))

write("NSCLC/Randomized",
      "Added a short index box pointing to the newer randomised trials and meta-analyses that NeoRO added on the NSCLC topic pages.",
      D, [RAND_BOX])

# ================================================================== RTOG_Lung (index)

R0617 = E("RTOG 0617, long-term results", "60 vs 74 Gy with concurrent chemotherapy, with or without cetuximab, unresectable stage III NSCLC", [
    "Bradley JD, Hu C, Komaki RR, et al. J Clin Oncol 2020;38(7):706-714. " + doi("10.1200/JCO.19.01162") + ", " + pm(31841363) + ". 496 eligible; median follow-up 5.1 years.",
    "Median overall survival 28.7 (60 Gy) vs 20.3 months (74 Gy), p=0.0072; 5-year 32.1% vs 23.0%; HR 1.35 (95% CI 1.08-1.69). 5-year PFS 18.3% vs 13.0% (p=0.055). Cetuximab: no survival benefit (p=0.977), grade 3 or worse toxicity 87.3% vs 71.2%. 60 Gy remains standard.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7048161")])

R0915 = E("RTOG 0915 / NCCTG N0927, long-term", "34 Gy in 1 vs 48 Gy in 4 fractions, peripheral stage I NSCLC, medically inoperable", [
    "Videtic GM, Paulus R, Singh AK, et al. Int J Radiat Oncol Biol Phys 2018;103(5):1077-1084. " + doi("10.1016/j.ijrobp.2018.11.051") + ", " + pm(30513377) + ". Randomised phase II, 84 analysed (39 vs 45); median follow-up 4.0 years.",
    "Grade 3 or worse toxicity 2.6% vs 11.1%; 5-year overall survival 29.6% vs 41.1%; 5-year PFS 19.1% vs 33.3%; 5-year primary tumour failure 10.6% vs 6.8% (not powered for survival).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6454873")], tags=["Randomised phase II"])

R0813 = E("RTOG 0813", "five-fraction SBRT dose escalation (10-12 Gy per fraction), centrally located NSCLC", [
    "Bezjak A, Paulus R, Gaspar LE, et al. J Clin Oncol 2019;37(15):1316-1325. " + doi("10.1200/JCO.18.00622") + ". Phase I/II, 120 accrued, 100 analysable.",
    "Maximum tolerated dose 12 Gy x5, dose-limiting toxicity 7.2% (95% CI 2.8-14.5%); at 12 Gy x5, 2-year local control 87.9%, overall survival 72.7%, PFS 54.5%.",
], read=[("article PDF (eScholarship)", "https://escholarship.org/content/qt1r05b09c/qt1r05b09c.pdf?t=rvb88n")], tags=["Phase I/II, not randomised"])

R0214 = E("RTOG 0214, long-term", "PCI vs observation, stage III NSCLC", [
    "Sun A, et al. JAMA Oncol 2019;5(6):847-855. " + doi("10.1001/jamaoncol.2018.7220") + ". 340 evaluable.",
    "Brain metastases at 10 years 16.7% vs 28.3% (HR 0.43); DFS HR 0.76 (p=0.03); overall survival HR 0.82 (p=0.12). Details on " + L_PCI + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6459052")])

LU001 = E("NRG-LU001", "metformin added to concurrent chemoradiotherapy, unresectable stage III NSCLC", [
    "Skinner HD, et al. JAMA Oncol 2021. " + pm(34323922) + ". Randomised phase II, 167 patients (86 metformin, 81 control); median follow-up 27.7 months.",
    "1-year PFS 51.3% vs 60.4%, HR 1.15 (95% CI 0.77-1.73), p=0.24; 1-year overall survival 80.8% vs 80.2%, HR 1.03 (0.64-1.68). Grade 3 or worse toxicity 65.8% vs 68.0%. No benefit from metformin.",
], read=[("report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/addition-of-metformin-to-chemoradiation-in-locally-advanced-nsclc/")],
   tags=["Randomised phase II", "News report only"])

LU002_SHORT = E("NRG-LU002", "maintenance systemic therapy with or without local consolidative therapy, limited metastatic NSCLC", [
    "Iyengar P, Hu C, Gomez D, et al. J Clin Oncol 2026 (online). " + doi("10.1200/JCO-25-02395") + ". Randomised phase II, 215 patients.",
    "PFS HR 0.93 (p=0.66), overall survival HR 1.05; grade 3 or worse pneumonitis 10% vs 1%. Details on " + L_SPEC + ".",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/43071915/")], tags=["Randomised phase II", "Abstract only"])

R1308 = ("<li><b>RTOG 1308</b> -- photon vs proton chemoradiotherapy, stage II-IIIB NSCLC: closed to accrual September 2023; no efficacy results found in December 2026 (" + a("https://www.nrgoncology.org/?p=18875", "NRG trial page") + "). See " + L_PROT + ".</li>")

write("NSCLC/RTOG_Lung",
      "Added a short box with results of NRG/RTOG lung trials reported since the table was written (RTOG 0617 long-term, 0915, 0813, 0214 long-term, NRG-LU001, NRG-LU002) and the status of RTOG 1308.",
      D, [S("top", "Results reported since this table was written (NeoRO, December 2026)", [R0617, R0915, R0813, R0214, LU001, LU002_SHORT, R1308],
            intro="The trials listed as open above have closed. Fuller entries are on " + L_ESI + ", " + L_LAU + ", " + L_PCI + " and " + L_SPEC + ".")])

# ================================================================== NSCLC parent page

PARENT_BOX = HTML("after:Non-small_cell_lung_cancer", (
    "<h4>What's new across the NSCLC pages (NeoRO, December 2026)</h4><ul>"
    "<li>" + L_STAGE + ": 9th edition TNM (2025), with N2a/N2b and M1c1/M1c2. " + L_SCREEN + ": NELSON, MILD, UKLS, Cochrane 2022, USPSTF 2021. " + L_GUIDE + ": index of current guidelines.</li>"
    "<li>" + L_ESO + ", " + L_LAR + ", " + L_ESI + ", " + L_LAU + ": newer phase III trials of surgery, PORT, SBRT, chemoradiotherapy and perioperative or consolidation immunotherapy.</li>"
    "<li>" + L_SPEC + ": oligometastatic and oligoprogressive NSCLC (local consolidative therapy trials, ASTRO/ESTRO 2023). " + L_PALL + ": palliative thoracic RT.</li>"
    "<li>" + L_PCI + ", " + L_PROT + ", " + L_LCNEC + ", " + L_MISC + ", " + L_BRACHY + ", and the index pages " + L_RAND + " and " + L_RTOG + ".</li>"
    "</ul>"))

write("NSCLC",
      "Added a short box listing what NeoRO updated across the NSCLC pages, with links.",
      D, [PARENT_BOX])
