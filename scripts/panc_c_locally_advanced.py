"""Pancreas chapter, locally advanced module (December 2026): chemoradiotherapy vs chemotherapy, concurrent and induction
chemotherapy, dose escalation, SBRT and ablation, IORT radiosensitisers and pain palliation.

Source: /home/claude/notes/pancreas_C_locally_advanced.md (agent C, 23 December 2026; copy in neoro-notes/pancreas/).
Every number was read at the URLs in each entry's "Read at" line. Merged by gen_pancreas.py.
"""
from neoro_lib import E
from panc_common import PL

P = "Pancreas/Unresectable"
EP = "https://europepmc.org/article/MED/"


def sp(x):
    return " " + x if x else ""


def epmc(pmid):
    return ("Europe PMC abstract", EP + str(pmid))


# ============================================================== chemoradiotherapy vs chemotherapy

LAP07 = E("LAP07 (GERCOR, international) - full results", "after 4 months of gemcitabine with or without erlotinib, patients without progression randomised to 2 more months of the same chemotherapy vs chemoradiotherapy 54 Gy with capecitabine, locally advanced pancreatic cancer", [
    "Open-label randomised phase III, 449 enrolled (2008-2011), 269 in the second randomisation (136 vs 133). Primary endpoint overall survival. Stopped at interim analysis for futility. (The wikibook page gives only the conclusion.)",
    "Hammel P, Huguet F, van Laethem JL, et al. Effect of chemoradiotherapy vs chemotherapy on survival in patients with locally advanced pancreatic cancer controlled after 4 months of gemcitabine with or without erlotinib: the LAP07 randomized clinical trial. JAMA 2016;315(17):1844-1853."
    + sp(PL("Effect of Chemoradiotherapy vs Chemotherapy on Survival in Patients With Locally Advanced Pancreatic Cancer Controlled After 4 Months of Gemcitabine With or Without Erlotinib: The LAP07 Randomized Clinical Trial", "Hammel", 2016, pmid=27139057, doi="10.1001/jama.2016.4324")) + ".",
    "Median follow-up 36.7 months. Median OS chemotherapy 16.5 months (14.5-18.5) vs chemoradiotherapy 15.2 months (13.9-17.3); HR 1.03 (0.79-1.34), p=0.83.",
    "Local progression 32% with chemoradiotherapy vs 46% with chemotherapy, p=0.03.",
    "Gemcitabine vs gemcitabine + erlotinib: 13.6 vs 11.9 months; HR 1.19 (0.97-1.45), p=0.09.",
    "Toxicity: no increase in grade 3-4 toxicity with chemoradiotherapy except nausea.",
    "Conclusion: no significant difference in overall survival with chemoradiotherapy compared with chemotherapy alone.",
], read=[epmc(27139057), ("ScienceDaily", "https://www.sciencedaily.com/releases/2016/05/160503131349.htm")], tags=["Abstract only"])

FFCD = E("FFCD-SFRO 2000-01 (France) - results", "induction chemoradiotherapy (60 Gy in 2 Gy fractions with infusional 5-FU and cisplatin) vs induction gemcitabine; maintenance gemcitabine in both, locally advanced pancreatic cancer", [
    "Randomised phase III, 119 patients. (The wikibook page lacks the figures.)",
    "Chauffert B, Mornex F, Bonnetain F, et al. Phase III trial comparing intensive induction chemoradiotherapy (60 Gy, infusional 5-FU and intermittent cisplatin) followed by maintenance gemcitabine with gemcitabine alone for locally advanced unresectable pancreatic cancer. Definitive results of the 2000-01 FFCD/SFRO study. Ann Oncol 2008;19(9):1592-1599."
    + sp(PL("Phase III trial comparing intensive induction chemoradiotherapy (60 Gy, infusional 5-FU and intermittent cisplatin) followed by maintenance gemcitabine with gemcitabine alone for locally advanced unresectable pancreatic cancer. Definitive results of the 2000-01 FFCD/SFRO study", "Chauffert", 2008, pmid=18467316, doi="10.1093/annonc/mdn281")) + ".",
    "Median OS 8.6 months (99% CI 7.1-11.4) with chemoradiotherapy vs 13 months (8.7-18.1) with gemcitabine, p=0.03; 1-year OS 32% vs 53%.",
    "Grade 3-4 toxicity during induction 36% vs 22% and during maintenance 32% vs 18%.",
    "Conclusion: this intensive induction chemoradiotherapy was more toxic and less effective than gemcitabine alone.",
], read=[epmc(18467316)], tags=["Abstract only"])

CONKO007 = E("CONKO-007 (Germany)", "after 3 months of induction chemotherapy (FOLFIRINOX in most, or gemcitabine), patients without progression randomised to continued chemotherapy vs chemoradiotherapy 50.4 Gy with gemcitabine; surgery where possible after central review, unresectable pancreatic cancer", [
    "Open-label randomised phase III, 47 sites, 525 enrolled (April 2013 - February 2021), 336 randomised (167 vs 169). The primary endpoint was changed after an interim analysis from overall survival to overall R0 resection rate because of slow recruitment.",
    "Fietkau R, Ghadimi M, Grützmann R, et al. Benefit of chemoradiotherapy versus chemotherapy after induction therapy for conversion of unresectable into resectable pancreatic cancer: the randomized CONKO-007 trial. J Clin Oncol 2025;43(30):3266-3278."
    + sp(PL("Benefit of Chemoradiotherapy Versus Chemotherapy After Induction Therapy for Conversion of Unresectable Into Resectable Pancreatic Cancer: The Randomized CONKO-007 Trial", "Fietkau", 2025, pmid=40802908, doi="10.1200/JCO-24-01502")) + " First results at ASCO 2022 (abstract 4008).",
    "Median follow-up 76 months. Overall R0 resection 25% (chemoradiotherapy) vs 18% (chemotherapy), p=0.113 (primary endpoint not met). Surgery was done equally often; R0 among operated patients 69.4% vs 50.0%, p=0.04.",
    "Overall survival HR 0.937 (0.747-1.174), p=0.57. ASCO 2022: pCR 6.0% vs 0, p=0.0013; circumferential-margin-negative R0 19.6% vs 9.0%, p=0.0015.",
    "Conclusion: although not improving the overall R0 resection rate or survival, chemoradiotherapy enables an R0 resection in surgically treated patients more often than chemotherapy alone.",
], read=[epmc(40802908), ("ASCO 2022 abstract", "https://ace.asco.org/content/375268/abstract/208028"),
         ("ASCO Post", "https://ascopost.com/articles/2025/09-september/conversion-of-unresectable-into-resectable-pancreatic-cancer-chemoradiotherapy-vs-chemotherapy/")],
   tags=["Primary endpoint changed during the trial"])

SULTANA = E("Systematic review and meta-analysis of radiotherapy in locally advanced disease (Sultana 2007)", "randomised trials of RT, chemoradiotherapy, chemoradiotherapy then chemotherapy, chemotherapy and best supportive care", [
    "11 randomised trials (794 patients); 6 trials (451 patients) in the meta-analyses.",
    "Sultana A, Tudur Smith C, Cunningham D, et al. Systematic review, including meta-analyses, on the management of locally advanced pancreatic cancer using radiation/combined modality therapy. Br J Cancer 2007."
    + sp(PL("Systematic review, including meta-analyses, on the management of locally advanced pancreatic cancer using radiation/combined modality therapy", "Sultana", 2007, doi="10.1038/sj.bjc.6603719")) + ".",
    "RT alone vs chemoradiotherapy (2 trials): OS HR 0.69 (0.51-0.94), favouring chemoradiotherapy. Chemoradiotherapy then chemotherapy vs chemotherapy (2 trials): OS HR 0.79 (0.32-1.95), with marked heterogeneity (I2 83.4%). Chemoradiotherapy then chemotherapy vs best supportive care (1 trial, 31 patients): HR 0.28 (0.13-0.60).",
    "Conclusion: chemoradiotherapy improved survival over RT alone; there was insufficient evidence for chemoradiotherapy followed by chemotherapy over chemotherapy alone.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2360143")], tags=["Meta-analysis"])

WANG = E("Meta-analysis of randomised trials: chemoradiotherapy vs chemotherapy (Wang 2018)", "chemoradiotherapy vs chemotherapy, locally advanced pancreatic cancer", [
    "5 randomised trials, 593 patients (published before CONKO-007).",
    "Wang C, Liu X, Wang X, et al. Effects of chemoradiotherapy and chemotherapy on survival of patients with locally advanced pancreatic cancer: a meta-analysis of randomized controlled trials. Medicine (Baltimore) 2018;97(36):e12260."
    + sp(PL("Effects of chemoradiotherapy and chemotherapy on survival of patients with locally advanced pancreatic cancer: A meta-analysis of randomized controlled trials", "Wang", 2018, pmid=30200163, doi="10.1097/MD.0000000000012260")) + ".",
    "OS not different at 12 months (OR 1.15, 0.53-2.52) or 24 months (OR 1.07, 0.67-1.72). More grade 3-4 nausea/vomiting (OR 2.74) and diarrhoea (OR 4.28) with chemoradiotherapy.",
    "Conclusion: the data are not sufficient to change from chemotherapy to chemoradiotherapy.",
], read=[epmc(30200163)], tags=["Meta-analysis", "Abstract only"])

CHANG = E("Meta-analysis of consolidation chemoradiotherapy after induction chemotherapy (Chang 2018)", "induction chemotherapy then chemoradiotherapy vs chemotherapy alone, prospective study arms pooled", [
    "41 prospective studies (49 arms; 1018 vs 954 patients), mostly single-arm; arms pooled separately.",
    "Chang JS, Chiu YF, Yu JC, et al. The role of consolidation chemoradiotherapy in locally advanced pancreatic cancer receiving chemotherapy: an updated systematic review and meta-analysis. Cancer Res Treat 2018;50(2):562-574."
    + sp(PL("The Role of Consolidation Chemoradiotherapy in Locally Advanced Pancreatic Cancer Receiving Chemotherapy: An Updated Systematic Review and Meta-Analysis", "Chang", 2018, pmid=28602054, doi="10.4143/crt.2017.105")) + ".",
    "1-year survival 58% vs 52% (not significant); with induction chemotherapy of 3 months or more, 65% vs 52% (significant).",
    "Conclusion: a survival benefit of consolidation chemoradiotherapy was seen when induction chemotherapy lasted at least 3 months.",
], read=[epmc(28602054)], tags=["Meta-analysis", "Arm-level pooling"])

# ============================================================== concurrent chemotherapy / induction

SCALOP = E("SCALOP (UK) - primary and long-term results", "after induction gemcitabine + capecitabine, 50.4 Gy in 28 fractions with gemcitabine 300 mg/m2 weekly vs capecitabine 830 mg/m2 twice daily on RT days, locally advanced pancreatic cancer", [
    "Randomised phase II, 28 centres, 114 registered, 74 randomised (38 vs 36), 2009-2011. Primary endpoint 9-month PFS.",
    "Mukherjee S, Hurt CN, Bridgewater J, et al. Gemcitabine-based or capecitabine-based chemoradiotherapy for locally advanced pancreatic cancer (SCALOP): a multicentre, randomised, phase 2 trial. Lancet Oncol 2013;14(4):317-326."
    + sp(PL("Gemcitabine-based or capecitabine-based chemoradiotherapy for locally advanced pancreatic cancer (SCALOP): a multicentre, randomised, phase 2 trial", "Mukherjee", 2013, pmid=23474363, doi="10.1016/S1470-2045(13)70021-4")) + ".",
    "Hurt CN, Falk S, Crosby T, et al. Long-term results and recurrence patterns from SCALOP: a phase II randomised trial of gemcitabine- or capecitabine-based chemoradiation for locally advanced pancreatic cancer. Br J Cancer 2017;116:1264-1270."
    + sp(PL("Long-term results and recurrence patterns from SCALOP: a phase II randomised trial of gemcitabine- or capecitabine-based chemoradiation for locally advanced pancreatic cancer", "Hurt", 2017, doi="10.1038/bjc.2017.95")) + ".",
    "2013, capecitabine vs gemcitabine: 9-month PFS 62.9% vs 51.4%; median PFS 12.0 vs 10.4 months, HR 0.60 (0.32-1.12), p=0.11; median OS 15.2 vs 13.4 months, HR 0.39 (0.18-0.81), p=0.012.",
    "2017: median OS 17.6 vs 14.6 months, HR 0.68 (0.38-1.21), p=0.185.",
    "Grade 3-4 haematological toxicity during chemoradiotherapy 0% vs 18% (p=0.008).",
    "Conclusion: capecitabine-based chemoradiotherapy remains the better regimen.",
], read=[("PMC full text (2013)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3620899"), ("PMC full text (2017)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5482737")], tags=["Randomised phase II"])

JCOG1106 = E("JCOG1106 (Japan)", "S-1 chemoradiotherapy upfront vs 12 weeks of induction gemcitabine then the same chemoradiotherapy if controlled; maintenance gemcitabine in both, locally advanced pancreatic cancer", [
    "Randomised phase II, 100 eligible patients. Primary endpoint overall survival.",
    "Ioka T, Furuse J, Fukutomi A, et al. Randomized phase II study of chemoradiotherapy with versus without induction chemotherapy for locally advanced pancreatic cancer: Japan Clinical Oncology Group trial, JCOG1106. Jpn J Clin Oncol 2021;51(2):235-243."
    + sp(PL("Randomized phase II study of chemoradiotherapy with versus without induction chemotherapy for locally advanced pancreatic cancer: Japan Clinical Oncology Group trial, JCOG1106", "Ioka", 2021, pmid=33164066, doi="10.1093/jjco/hyaa198")) + ".",
    "1-year OS 66.7% (upfront) vs 69.3% (induction); 2-year OS 36.9% vs 18.9%; HR 1.255 (0.816-1.930) in favour of upfront chemoradiotherapy. 3 treatment-related deaths in the upfront arm.",
    "Conclusion: S-1 chemoradiotherapy alone had more promising longer-term survival than induction gemcitabine followed by chemoradiotherapy.",
], read=[epmc(33164066)], tags=["Randomised phase II", "Abstract only"])

TCOG2212 = E("TCOG T2212 (Taiwan)", "induction mFOLFIRINOX vs GOFL (gemcitabine, oxaliplatin, 5-FU/leucovorin) for 3 months, then 50.4 Gy chemoradiotherapy in both, locally advanced pancreatic cancer", [
    "Randomised phase II, 55 patients, 2013-2019. Primary endpoint 9-month PFS.",
    "Su YY, Chiu YF, Li CP, et al. A phase II randomised trial of induction chemotherapy followed by concurrent chemoradiotherapy in locally advanced pancreatic cancer: the Taiwan Cooperative Oncology Group T2212 study. Br J Cancer 2022;126(7):1018-1026."
    + sp(PL("A phase II randomised trial of induction chemotherapy followed by concurrent chemoradiotherapy in locally advanced pancreatic cancer: the Taiwan Cooperative Oncology Group T2212 study", "Su", 2022, pmid=34921230, doi="10.1038/s41416-021-01649-7")) + ".",
    "9-month PFS 30.5% vs 35.9%; median OS 19.6 vs 17.9 months. Chemoradiotherapy completed 77.8% vs 60.7%.",
    "Conclusion: both induction regimens followed by chemoradiotherapy gave similar outcomes.",
], read=[epmc(34921230)], tags=["Randomised phase II"])

NEOPAN = E("PRODIGE 29 / NEOPAN (France)", "FOLFIRINOX vs gemcitabine for 6 months, locally advanced pancreatic cancer (chemotherapy question; no radiotherapy randomisation)", [
    "Randomised phase III, 171 patients, 2015-2022. Primary endpoint PFS.",
    "Ducreux M, Desgrippes R, Rinaldi Y, et al. PRODIGE 29-UCGI 26 (NEOPAN): a phase III randomized trial comparing chemotherapy with FOLFIRINOX or gemcitabine in locally advanced pancreatic carcinoma. J Clin Oncol 2025;43(20):2255-2264."
    + sp(PL("PRODIGE 29-UCGI 26 (NEOPAN): A Phase III Randomized Trial Comparing Chemotherapy With FOLFIRINOX or Gemcitabine in Locally Advanced Pancreatic Carcinoma", "Ducreux", 2025, pmid=40378359, doi="10.1200/JCO-24-02210")) + ".",
    "Median follow-up 59.6 months. Median PFS 9.7 vs 7.7 months; HR 0.7 (0.5-1.0), p=0.04. Median OS 15.7 vs 15.4 months; HR 1.02 (0.73-1.43), p=0.95.",
    "Deaths from adverse events 1 vs 7.",
    "Conclusion: FOLFIRINOX improved PFS with no significant difference in overall survival.",
], read=[("cancer.fr summary", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-646-du-27-mai-2025/prodige-29-ucgi-26-neopan-a-phase-iii-randomized-trial-comparing-chemotherapy-with-folfirinox-or-gemcitabine-in-locally-advanced-pancreatic-carc"),
         ("ASCO Post", "https://ascopost.com/articles/2025/05-may/folfirinox-vs-gemcitabine-in-nonresectable-locally-advanced-pancreatic-carcinoma/")])

NEOLAP = E("NEOLAP (AIO-PAK, Germany)", "after 2 cycles of nab-paclitaxel + gemcitabine, 2 more cycles vs 4 cycles of FOLFIRINOX (no radiotherapy arm), locally advanced pancreatic cancer", [
    "Randomised phase II, 130 randomised, 2014-2018. Primary endpoint surgical conversion rate.",
    "Kunzmann V, Siveke JT, Algül H, et al. Nab-paclitaxel plus gemcitabine versus nab-paclitaxel plus gemcitabine followed by FOLFIRINOX induction chemotherapy in locally advanced pancreatic cancer (NEOLAP-AIO-PAK-0113): a multicentre, randomised, phase 2 trial. Lancet Gastroenterol Hepatol 2021;6(2):128-138."
    + sp(PL("Nab-paclitaxel plus gemcitabine versus nab-paclitaxel plus gemcitabine followed by FOLFIRINOX induction chemotherapy in locally advanced pancreatic cancer (NEOLAP-AIO-PAK-0113): a multicentre, randomised, phase 2 trial", "Kunzmann", 2021, pmid=33338442)) + ".",
    "Conversion (complete macroscopic resection) 35.9% vs 43.9%, p=0.38. Median OS 18.5 vs 20.7 months; HR 0.86 (0.55-1.36), p=0.53.",
    "Conclusion: both induction regimens were similarly active; about a third of patients reached resection.",
], read=[epmc(33338442)], tags=["Randomised phase II"])

GISCAD = E("GISCAD (Italy)", "gemcitabine vs nab-paclitaxel + gemcitabine, unresectable locally advanced pancreatic cancer", [
    "Randomised phase II, 124 patients. Primary endpoint progression after 3 cycles.",
    "Cascinu S, Berardi R, Bianco R, et al. Nab-paclitaxel/gemcitabine combination is more effective than gemcitabine alone in locally advanced, unresectable pancreatic cancer - a GISCAD phase II randomized trial. Eur J Cancer 2021;148:422-429."
    + sp(PL("Nab-paclitaxel/gemcitabine combination is more effective than gemcitabine alone in locally advanced, unresectable pancreatic cancer - A GISCAD phase II randomized trial", "Cascinu", 2021, pmid=33812334, doi="10.1016/j.ejca.2021.02.023")) + ".",
    "Progression at 3 months 45.6% vs 25.4%, p=0.01; median PFS 4 vs 7 months; median OS 10.6 vs 12.7 months.",
], read=[epmc(33812334)], tags=["Randomised phase II", "Abstract only"])

# ============================================================== dose

SCALOP2 = E("SCALOP-2 (UK)", "after induction chemotherapy, capecitabine chemoradiotherapy 50.4 Gy in 28 fractions vs 60 Gy in 30 fractions, each with or without nelfinavir, locally advanced pancreatic cancer", [
    "Phase 1 / randomised phase II: 159 patients in stage 2; radiotherapy comparison 45 (standard) vs 46 (high dose).",
    "Mukherjee S, Qi C, Shaw R, et al. Standard or high dose chemoradiotherapy, with or without the protease inhibitor nelfinavir, in patients with locally advanced pancreatic cancer: the phase 1/randomised phase 2 SCALOP-2 trial. Eur J Cancer 2024;209:114236."
    + sp(PL("Standard or high dose chemoradiotherapy, with or without the protease inhibitor nelfinavir, in patients with locally advanced pancreatic cancer: The phase 1/randomised phase 2 SCALOP-2 trial", "Mukherjee", 2024, doi="10.1016/j.ejca.2024.114236")) + ".",
    "Median OS 16.9 months (high dose) vs 15.6 months (standard dose); adjusted HR 1.13 (60% CI 0.91-1.40), p=0.68. Local progression at 12 months 23.9% vs 33.3%. Nelfinavir did not improve PFS (10.0 vs 11.1 months). (The paper reports 60% confidence intervals.)",
    "Neither intervention changed compliance or grade 3-4 adverse event rates.",
    "Conclusion: dose escalation may improve local control and is well tolerated but did not improve overall survival.",
], read=[("White Rose repository", "https://eprints.whiterose.ac.uk/id/eprint/216164/"), ("Cardiff repository (figures)", "https://orca.cardiff.ac.uk/id/eprint/173774/8/Figures_FinalWorkingDraft-FINAL.pdf")],
   tags=["Randomised phase II"])

# ============================================================== SBRT and ablation

MASTERPLAN = E("MASTERPLAN (AGITG, Australia and New Zealand)", "induction mFOLFIRINOX or gemcitabine + nab-paclitaxel with SBRT 40 Gy in 5 fractions vs the same chemotherapy alone; surgery considered after induction, high-risk localised PDAC (large tumour, extrapancreatic extension, node-positive, borderline resectable or locally advanced)", [
    "Open-label randomised phase II (2:1), 14 hospitals, 74 patients (49 vs 25), February 2020 - January 2025; closed early for slow accrual. Primary endpoint 12-month locoregional recurrence. Mixed population, not locally advanced only.",
    "Oar A, Kneebone A, Sjoquist KM, et al. Perioperative chemotherapy and stereotactic body radiotherapy versus perioperative chemotherapy alone in patients with high-risk, localised pancreatic cancer (MASTERPLAN): an open-label, phase 2, multicentre, randomised trial of the Australasian Gastro-Intestinal Trials Group. Lancet Oncol 2026;27(12):1506-1518."
    + sp(PL("Perioperative chemotherapy and stereotactic body radiotherapy versus perioperative chemotherapy alone in patients with high-risk, localised pancreatic cancer (MASTERPLAN): an open-label, phase 2, multicentre, randomised trial of the Australasian Gastro-Intestinal Trials Group", "Oar", 2026, pmid=42914998, doi="10.1016/S1470-2045(26)00532-2")) + ".",
    "Median follow-up 3.2 years. 12-month locoregional recurrence 20.2% (9.9-33.1) with SBRT vs 52.0% (30.3-69.9); subdistribution HR 0.44 (0.22-0.88), p=0.022.",
    "Secondary (descriptive, from ASCO Post): median PFS 11.9 vs 6.3 months (HR 0.44); median OS 22 vs 14.0 months (HR 0.45). R0 among resected 62% vs 40% (p=0.44).",
    "Grade 3 or higher adverse events 70% vs 64% (p=0.27).",
    "Conclusion: adding SBRT reduced locoregional recurrence without a significant increase in toxicity and warrants larger studies.",
], read=[epmc(42914998), ("ASCO Post", "https://ascopost.com/articles/2026/11-november/adding-sbrt-to-chemotherapy-reduces-locoregional-recurrence-in-high-risk-pancreatic-cancer/")],
   tags=["Randomised phase II"])

CROSSFIRE = E("CROSSFIRE (Amsterdam UMC, Netherlands)", "after FOLFIRINOX, MRI-guided SABR 5 x 8 Gy vs CT-guided percutaneous irreversible electroporation, locally advanced pancreatic cancer up to 5 cm", [
    "Single-centre randomised phase II, 68 patients (34 vs 34), 2016-2022; stopped early for futility. Primary endpoint overall survival.",
    "Timmer FEF, Geboers B, Ruarus AH, et al. MRI-guided stereotactic ablative body radiotherapy versus CT-guided percutaneous irreversible electroporation for locally advanced pancreatic cancer (CROSSFIRE): a single-centre, open-label, randomised phase 2 trial. Lancet Gastroenterol Hepatol 2024;9(5):448-459."
    + sp(PL("MRI-guided stereotactic ablative body radiotherapy versus CT-guided percutaneous irreversible electroporation for locally advanced pancreatic cancer (CROSSFIRE): a single-centre, open-label, randomised phase 2 trial", "Timmer", 2024, pmid=38513683, doi="10.1016/S2468-1253(24)00017-7")) + ".",
    "Median OS 16.1 months (SABR) vs 12.5 months (electroporation); HR 1.39 (0.84-2.30), p=0.21.",
    "Grade 3-5 adverse events 16% vs 25% (p=0.35); one treatment-related death in each arm.",
    "Conclusion: no difference in overall survival or adverse events; the added value of local ablative treatment over chemotherapy alone needs study.",
], read=[epmc(38513683)], tags=["Randomised phase II", "Abstract only"])

SABER = E("SABER (Korea)", "mFOLFIRINOX with SBRT 35 Gy in 5 fractions vs mFOLFIRINOX alone, locally advanced unresectable PDAC", [
    "Randomised phase II, 37 of a planned 92 patients (18 vs 19), 2021-2024; terminated early for slow accrual. Primary endpoint 1-year PFS.",
    "Yoo C, Jeong H, Park I, et al. Modified FOLFIRINOX with or without stereotactic body radiation in locally advanced unresectable pancreatic cancer (SABER): a randomized open-label phase 2 trial. Ann Surg Oncol 2026;33(8):7503-7511."
    + sp(PL("Modified FOLFIRINOX with or Without Stereotactic Body Radiation in Locally Advanced Unresectable Pancreatic Cancer (SABER): A Randomized Open-Label Phase 2 Trial", "Yoo", 2026, pmid=42098550, doi="10.1245/s10434-026-19762-3")) + ".",
    "Median follow-up 33.3 months. Median PFS 14.0 vs 11.7 months (HR 0.66; 90% CI 0.35-1.25); 1-year PFS 66.7% vs 45.1%. Median OS 28.9 vs 28.1 months. 1-year local progression 11.1% vs 39.1% (p=0.096).",
    "Conclusion: SBRT was feasible and improved local control numerically; with early closure, efficacy comparisons are hypothesis-generating.",
], read=[epmc(42098550)], tags=["Randomised phase II", "Abstract only"])

PGIMER = E("SBRT vs chemoradiation after induction chemotherapy (PGIMER, India)", "SBRT 33-42 Gy in 5-6 fractions vs 45 Gy in 25 fractions with capecitabine, after induction chemotherapy, locally advanced (15) or borderline resectable (5) pancreatic cancer", [
    "Single-centre randomised trial, 20 patients.",
    "Thakur V, Khosla D, Singh G, et al. A randomized controlled trial of stereotactic body radiation therapy versus chemoradiation following induction chemotherapy in borderline resectable and locally advanced pancreatic cancer. J Gastrointest Cancer 2025;56(1):208."
    + sp(PL("A Randomized Controlled Trial of Stereotactic Body Radiation Therapy Versus Chemoradiation Following Induction Chemotherapy in Borderline Resectable and Locally Advanced Pancreatic Cancer", "Thakur", 2025, pmid=41144077, doi="10.1007/s12029-025-01282-0")) + ".",
    "Median OS 15 vs 12 months; 1-year OS 80% vs 45%; resection only after SBRT (15% overall). No formal statistical comparison was read.",
    "Conclusion: findings are hypothesis-generating because of the small sample.",
], read=[epmc(41144077)], tags=["Small randomised trial", "Abstract only"])

CRISP = E("CRiSP meta-analysis: SBRT vs conventional chemoradiotherapy (Tchelebi 2020)", "SBRT vs conventionally fractionated chemoradiotherapy, locally advanced pancreatic cancer (cross-study comparison)", [
    "9 SBRT studies (phase I/II or retrospective) and 11 conventional studies; not randomised comparisons.",
    "Tchelebi LT, Lehrer EJ, Trifiletti DM, et al. Conventionally fractionated radiation therapy versus stereotactic body radiation therapy for locally advanced pancreatic cancer (CRiSP): an international systematic review and meta-analysis. Cancer 2020;126(10):2120-2131."
    + sp(PL("Conventionally fractionated radiation therapy versus stereotactic body radiation therapy for locally advanced pancreatic cancer (CRiSP): An international systematic review and meta-analysis", "Tchelebi", 2020, pmid=32125712, doi="10.1002/cncr.32756")) + ".",
    "2-year OS 26.9% (SBRT) vs 13.7% (significant); 1-year OS 53.7% vs 49.3% (not significant). Acute grade 3-4 toxicity 5.6% vs 37.7%; late 9.0% vs 10.1%.",
    "Conclusion: SBRT may give a modest improvement in 2-year survival with less acute toxicity; further study is needed.",
], read=[epmc(32125712)], tags=["Meta-analysis", "Non-randomised"])

MONTESI = E("Meta-analysis of comparative studies: SBRT vs conventional RT (Montesi 2026)", "SBRT vs conventionally fractionated RT, locally advanced pancreatic cancer", [
    "5 retrospective studies, 768 patients.",
    "Montesi G, Miszczyk M, Niespolo RM, et al. Conventionally fractionated radiotherapy (CFRT) versus stereotactic body radiotherapy (SBRT) for locally advanced pancreatic cancer: a systematic review and meta-analysis of comparative studies. Cancers (Basel) 2026;18(6):971."
    + sp(PL("Conventionally Fractionated Radiotherapy (CFRT) Versus Stereotactic Body Radiotherapy (SBRT) for Locally Advanced Pancreatic Cancer: A Systematic Review and Meta-Analysis of Comparative Studies", "Montesi", 2026, pmid=41899573, doi="10.3390/cancers18060971")) + ".",
    "No significant difference in overall or progression-free survival; lower severe acute toxicity with SBRT (pooled figures not read).",
    "Conclusion: randomised trials are needed.",
], read=[epmc(41899573)], tags=["Meta-analysis", "Non-randomised", "Abstract only"])

SBRT_ONGOING = ("<li><b>Ongoing randomised trials of SBRT (status not verified at the registry):</b> STEREOPAC (NCT05083247), LAP-ABLATE (NCT05585554) and "
                "NCT04331041, as listed in a 2023 review (<a href=\"https://pmc.ncbi.nlm.nih.gov/articles/PMC10378124\">PMC10378124</a>). "
                "SMART (MR-guided ablative SBRT) and LAPACT are single-arm studies and are not included here.</li>")

# ============================================================== IORT

PR350 = E("PR-350 with intraoperative RT (Japan)", "IORT with the radiosensitiser PR-350 vs IORT with placebo, locally advanced pancreatic cancer", [
    "Randomised placebo-controlled trial, 48 patients (22 vs 25 analysed), 1999-2002. No randomised trial of IORT vs no IORT was found.",
    "Sunamura M, Karasawa K, Okamoto A, et al. Phase III trial of radiosensitizer PR-350 combined with intraoperative radiotherapy for the treatment of locally advanced pancreatic cancer. Pancreas 2004;28(3):330-334."
    + sp(PL("Phase III trial of radiosensitizer PR-350 combined with intraoperative radiotherapy for the treatment of locally advanced pancreatic cancer", "Sunamura", 2004, pmid=15084982, doi="10.1097/00006676-200404000-00023")) + ".",
    "Response 47.4% vs 21.7% (p=0.11); median survival 318.5 vs 303.0 days; 1-year survival 36.4% vs 32.0%.",
], read=[epmc(15084982)], tags=["Small randomised trial", "Abstract only"])

DORA = E("Doranidazole with intraoperative RT - long-term results (Japan)", "hypoxic cell radiosensitiser doranidazole vs placebo at IORT, unresectable pancreatic cancer", [
    "Karasawa K, Sunamura M, Okamoto A, et al. Efficacy of novel hypoxic cell sensitiser doranidazole in the treatment of locally advanced pancreatic cancer: long-term results of a placebo-controlled randomised study. Radiother Oncol 2008;87(3):326-330."
    + sp(PL("Efficacy of novel hypoxic cell sensitiser doranidazole in the treatment of locally advanced pancreatic cancer: long-term results of a placebo-controlled randomised study", "Karasawa", 2008, pmid=18342968, doi="10.1016/j.radonc.2008.02.007")) + ".",
    "3-year survival 23% vs 0%, p=0.0192; short-term survival not different.",
    "Conclusion: the sensitiser might improve long-term survival.",
], read=[epmc(18342968)], tags=["Small randomised trial", "Abstract only"])

# ============================================================== pain

WONG = E("Neurolytic coeliac plexus block vs analgesics (Wong 2004, Mayo Clinic)", "neurolytic coeliac plexus block vs systemic analgesics with a sham injection, unresectable pancreatic cancer with pain", [
    "Double-blind randomised trial, 100 patients, 1997-2001. No randomised trial of RT vs coeliac plexus neurolysis for pain was found.",
    "Wong GY, Schroeder DR, Carns PE, et al. Effect of neurolytic celiac plexus block on pain relief, quality of life, and survival in patients with unresectable pancreatic cancer: a randomized controlled trial. JAMA 2004;291(9):1092-1099."
    + sp(PL("Effect of neurolytic celiac plexus block on pain relief, quality of life, and survival in patients with unresectable pancreatic cancer: a randomized controlled trial", "Wong", 2004, pmid=14996778, doi="10.1001/jama.291.9.1092")) + ".",
    "Moderate or severe pain in the first 6 weeks 14% vs 40% (p=0.005). Opioid use, quality of life and survival did not differ.",
    "Conclusion: the block improves pain relief but does not affect quality of life or survival.",
], read=[epmc(14996778)], tags=["Abstract only"])

WYSE = E("Early EUS-guided coeliac plexus neurolysis (Wyse 2011, Canada)", "early EUS-guided neurolysis at staging EUS vs conventional pain management, painful inoperable pancreatic cancer", [
    "Double-blind randomised trial, 96 patients.",
    "Wyse JM, Carone M, Paquin SC, et al. Randomized, double-blind, controlled trial of early endoscopic ultrasound-guided celiac plexus neurolysis to prevent pain progression in patients with newly diagnosed, painful, inoperable pancreatic cancer. J Clin Oncol 2011;29(26):3541-3546."
    + sp(PL("Randomized, double-blind, controlled trial of early endoscopic ultrasound-guided celiac plexus neurolysis to prevent pain progression in patients with newly diagnosed, painful, inoperable pancreatic cancer", "Wyse", 2011, pmid=21844506, doi="10.1200/JCO.2010.32.2750")) + ".",
    "Difference in mean change in pain at 3 months -60.7% (95% CI -86.6 to -25.5), p=0.01; morphine use p=0.10; no effect on quality of life or survival.",
    "Conclusion: early EUS-guided neurolysis reduces pain and may moderate morphine use.",
], read=[epmc(21844506)], tags=["Abstract only"])

KANNO = E("EUS-guided neurolysis in the oxycodone/fentanyl era (Kanno 2020, Japan)", "EUS-guided neurolysis plus opioids vs opioids alone, unresectable pancreatic cancer pain", [
    "Randomised trial, 48 registered (46 analysed).",
    "Kanno Y, Koshita S, Masu K, et al. Efficacy of EUS-guided celiac plexus neurolysis compared with medication alone for unresectable pancreatic cancer in the oxycodone/fentanyl era: a prospective randomized control study. Gastrointest Endosc 2020."
    + sp(PL("Efficacy of EUS-guided celiac plexus neurolysis compared with medication alone for unresectable pancreatic cancer in the oxycodone/fentanyl era: a prospective randomized control study", "Kanno", 2020, pmid=31953188, doi="10.1016/j.gie.2020.01.011")) + ".",
    "Pain score at 4 weeks 1.3 vs 2.3 (p=0.10); no difference in quality of life or opioid use at any time.",
    "Conclusion: neurolysis did not have a large enough effect to be done routinely for all patients with pain.",
], read=[epmc(31953188)], tags=["Small randomised trial", "Abstract only"])

BOXES = [
    (P, "after:Palliative_bypass", "Pain control: randomised trials of coeliac plexus neurolysis (December 2026)",
     "No completed randomised trial comparing RT with coeliac plexus neurolysis was found; a trial of MR-guided SBRT for pain (MASPAC) has a published protocol only.",
     [WONG, WYSE, KANNO]),
    (P, "after:Choice_of_Concurrent_Chemotherapy", "Concurrent chemotherapy: SCALOP", "", [SCALOP]),
    (P, "after:Chemo-RT_vs._Chemo_Alone", "Chemoradiotherapy vs chemotherapy: full results and newer trials (December 2026)", "", [LAP07, CONKO007, FFCD]),
    (P, "after:Chemo-RT_vs._Chemo_Alone", "Meta-analyses: radiotherapy in locally advanced disease",
     "The last entry pools prospective study arms rather than randomised comparisons.", [SULTANA, WANG, CHANG]),
    (P, "after:Induction_Chemotherapy_+_Chemo-RT", "Induction chemotherapy before chemoradiotherapy, and induction regimens",
     "JCOG1106 and TCOG T2212 test induction before chemoradiotherapy. NEOPAN, NEOLAP and GISCAD compare chemotherapy regimens without a radiotherapy question and are listed for context.",
     [JCOG1106, TCOG2212, NEOPAN, NEOLAP, GISCAD]),
    (P, "after:Dose", "Dose escalation: SCALOP-2", "", [SCALOP2]),
    (P, "after:Primary_SBRT", "SBRT and ablation: randomised trials and meta-analyses (December 2026)",
     "Randomised trials first; the two meta-analyses pool non-randomised studies.",
     [MASTERPLAN, CROSSFIRE, SABER, PGIMER, CRISP, MONTESI, SBRT_ONGOING]),
    (P, "after:Brachytherapy", "Intraoperative RT: randomised trials of radiosensitisers", "", [PR350, DORA]),
]

NAMES = {P: ["LAP07 full results", "CONKO-007", "FFCD-SFRO results", "SCALOP", "SCALOP-2", "JCOG1106", "TCOG T2212", "PRODIGE 29/NEOPAN",
             "NEOLAP", "GISCAD", "MASTERPLAN", "CROSSFIRE", "SABER", "PGIMER SBRT trial", "meta-analyses (Sultana, Wang, Chang, CRiSP, Montesi)",
             "IORT radiosensitiser trials", "coeliac plexus neurolysis trials"]}

UNREADABLE = [
    "RTOG 1201 (dose escalation after induction): not searched.",
    "PILLAR, Wilkowski 2009, FNCLCC-ACCORD/0201, Chung 2004, Shinchi 2002: titles only, abstracts not read.",
    "Seven further meta-analyses of RT/SBRT in locally advanced disease (PMIDs 29932286, 41008803, 40736109, 42103102, 28068239, 42544125 and one more): abstracts not read.",
    "No Chinese or Taiwanese phase III of gemcitabine chemoradiotherapy vs gemcitabine, no Cochrane review and no proton or carbon randomised trial was found.",
    "LAP07 and FFCD-SFRO toxicity rates by arm: not read beyond the abstract.",
]
