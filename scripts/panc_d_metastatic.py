"""Pancreas chapter, advanced/metastatic module (December 2026): phase III systemic therapy trials and meta-analyses for the
"Advanced Stage" section, and the AJCC 8th edition changes for Pancreas/Staging.

Source: /home/claude/notes/pancreas_D_metastatic.md (agent D and a second pass, 23 December 2026; copy in
neoro-notes/pancreas/). Every number was read at the URLs in each entry's "Read at" line. Merged by gen_pancreas.py.
"""
from neoro_lib import E, HTML, a
from panc_common import PL

P = "Pancreas/Unresectable"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?resultType=core&query="


def sp(x):
    return " " + x if x else ""


def cite(text, title, first, year, pmid=None, doi=None):
    return text + sp(PL(title, first, year, pmid=pmid, doi=doi)) + "."


# ============================================================== first line

ACCORD11 = E("PRODIGE 4 / ACCORD 11 (France)", "FOLFIRINOX vs gemcitabine, first-line metastatic pancreatic cancer, ECOG 0-1", [
    "Randomised phase II-III, 342 patients. Primary endpoint overall survival.",
    cite("Conroy T, Desseigne F, Ychou M, et al. FOLFIRINOX versus gemcitabine for metastatic pancreatic cancer. N Engl J Med 2011;364(19):1817-1825",
         "FOLFIRINOX versus gemcitabine for metastatic pancreatic cancer", "Conroy", 2011, pmid=21561347, doi="10.1056/NEJMoa1011923"),
    "Median OS 11.1 vs 6.8 months; HR 0.57 (0.45-0.73), p&lt;0.001. Median PFS 6.4 vs 3.3 months; HR 0.47 (0.37-0.59). Response 31.6% vs 9.4%. Definitive quality-of-life deterioration at 6 months 31% vs 66%.",
    "More adverse events with FOLFIRINOX; febrile neutropenia 5.4%.",
    "Conclusion: FOLFIRINOX improved survival with more toxicity; an option for patients with good performance status.",
], read=[("Europe PMC abstract record", EPMC + "DOI:10.1056/NEJMoa1011923")], tags=["Abstract only"])

MPACT = E("MPACT (international)", "nab-paclitaxel + gemcitabine vs gemcitabine, previously untreated metastatic pancreatic adenocarcinoma", [
    "Randomised phase III, 861 patients (431 vs 430), 2009-2012. Primary endpoint overall survival.",
    cite("Von Hoff DD, Ervin T, Arena FP, et al. Increased survival in pancreatic cancer with nab-paclitaxel plus gemcitabine. N Engl J Med 2013;369(18):1691-1703",
         "Increased survival in pancreatic cancer with nab-paclitaxel plus gemcitabine", "Von Hoff", 2013, pmid=24131140, doi="10.1056/NEJMoa1304369"),
    cite("Goldstein D, El-Maraghi RH, Hammel P, et al. nab-Paclitaxel plus gemcitabine for metastatic pancreatic cancer: long-term survival from a phase III trial. J Natl Cancer Inst 2015;107(2):dju413",
         "nab-Paclitaxel plus gemcitabine for metastatic pancreatic cancer: long-term survival from a phase III trial", "Goldstein", 2015, doi="10.1093/jnci/dju413"),
    "2013: median OS 8.5 vs 6.7 months; HR 0.72 (0.62-0.83), p&lt;0.001; median PFS 5.5 vs 3.7 months; response 23% vs 7%.",
    "2015 update (90% of patients dead): median OS 8.7 vs 6.6 months; HR 0.72 (0.62-0.83); 3-year survival 4% vs 0%.",
    "Grade 3 or higher neutropenia 38% vs 27%, fatigue 17% vs 7%, neuropathy 17% vs 1%.",
    "Conclusion: nab-paclitaxel + gemcitabine improved overall and progression-free survival and response.",
], read=[("PMC full text (2013)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4631139"), ("University of Verona repository (2015 PDF)", "https://iris.univr.it/retrieve/e14ff6e4-253a-0209-e053-6605fe0ad24c/dju413.pdf")])

NAPOLI3 = E("NAPOLI 3 (international)", "NALIRIFOX (liposomal irinotecan 50 mg/m2, oxaliplatin 60 mg/m2, leucovorin, 5-FU) vs nab-paclitaxel + gemcitabine, treatment-naive metastatic PDAC", [
    "Open-label randomised phase III, 770 patients (383 vs 387), 2020-2021. Primary endpoint overall survival.",
    cite("Wainberg ZA, Melisi D, Macarulla T, et al. NALIRIFOX versus nab-paclitaxel and gemcitabine in treatment-naive patients with metastatic pancreatic ductal adenocarcinoma (NAPOLI 3): a randomised, open-label, phase 3 trial. Lancet 2023;402(10409):1272-1281",
         "NALIRIFOX versus nab-paclitaxel and gemcitabine in treatment-naive patients with metastatic pancreatic ductal adenocarcinoma (NAPOLI 3): a randomised, open-label, phase 3 trial", "Wainberg", 2023, pmid=37708904, doi="10.1016/S0140-6736(23)01366-1"),
    "Median follow-up 16.1 months. Median OS 11.1 vs 9.2 months; HR 0.83 (0.70-0.99), p=0.036. Median PFS 7.4 vs 5.6 months; HR 0.69 (0.58-0.83), p&lt;0.0001.",
    "Grade 3 or higher adverse events 87% vs 86%; diarrhoea 20% vs 5%, neutropenia 14% vs 25%.",
    "Conclusion: NALIRIFOX could be considered a reference first-line regimen.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11664154/")])

GENERATE = E("GENERATE / JCOG1611 (Japan)", "nab-paclitaxel + gemcitabine vs modified FOLFIRINOX vs S-IROX (S-1, irinotecan, oxaliplatin), metastatic or recurrent pancreatic cancer", [
    "Randomised phase II/III, 527 patients, 2019-2023; stopped early for futility. Primary endpoint overall survival.",
    cite("Ohba A, Ozaka M, Mizusawa J, et al. Modified fluorouracil, leucovorin, irinotecan, and oxaliplatin or S-1, irinotecan, and oxaliplatin versus nab-paclitaxel + gemcitabine in metastatic or recurrent pancreatic cancer (GENERATE, JCOG1611): a randomized, open-label, phase II/III trial. J Clin Oncol 2025;43(31):3345-3354",
         "Modified Fluorouracil, Leucovorin, Irinotecan, and Oxaliplatin or S-1, Irinotecan, and Oxaliplatin Versus Nab-Paclitaxel + Gemcitabine in Metastatic or Recurrent Pancreatic Cancer (GENERATE, JCOG1611): A Randomized, Open-Label, Phase II/III Trial", "Ohba", 2025, pmid=40720715, doi="10.1200/JCO.24.00936"),
    "Updated analysis: median OS 17.0 (nab-paclitaxel + gemcitabine) vs 14.0 (mFOLFIRINOX; HR 1.29, 0.98-1.70) vs 13.6 months (S-IROX; HR 1.29, 0.98-1.70).",
    "Grade 3-4 anorexia 5.2% vs 22.8% vs 27.6%; diarrhoea 1.1% vs 8.8% vs 23.0%.",
    "Conclusion: neither triplet was superior to nab-paclitaxel + gemcitabine in this Japanese population.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12573688/")], tags=["Randomised phase II/III"])

GEMCAP = E("GEM-CAP (UK) with pooled meta-analysis", "gemcitabine vs gemcitabine + capecitabine, previously untreated locally advanced or metastatic pancreatic cancer", [
    "Randomised phase III, 533 patients, 2002-2005; pooled with two other trials (935 patients).",
    cite("Cunningham D, Chau I, Stocken DD, et al. Phase III randomized comparison of gemcitabine versus gemcitabine plus capecitabine in patients with advanced pancreatic cancer. J Clin Oncol 2009;27(33):5513-5518",
         "Phase III randomized comparison of gemcitabine versus gemcitabine plus capecitabine in patients with advanced pancreatic cancer", "Cunningham", 2009, doi="10.1200/JCO.2009.24.2446"),
    "Response 19.1% vs 12.4% (p=0.034); PFS HR 0.78 (0.66-0.93), p=0.004; OS HR 0.86 (0.72-1.02), p=0.08. Pooled analysis: OS HR 0.86 (0.75-0.98), p=0.02. Median OS by arm not read.",
    "Conclusion: gemcitabine + capecitabine should be considered one of the standard first-line options.",
], read=[("University of Warwick repository", "https://wrap.warwick.ac.uk/36988")], tags=["Abstract only"])

GEST = E("GEST (Japan and Taiwan)", "gemcitabine vs S-1 vs gemcitabine + S-1, chemotherapy-naive locally advanced or metastatic pancreatic cancer", [
    "Randomised three-arm phase III, 834 patients, 2007-2009. Primary endpoint overall survival (non-inferiority of S-1; superiority of the combination).",
    "Ueno H, et al. Randomized phase III study of gemcitabine plus S-1, S-1 alone, or gemcitabine alone in patients with locally advanced and metastatic pancreatic cancer in Japan and Taiwan: GEST study. J Clin Oncol 2013;31:1640-1648.",
    cite("Update: Okusaka T, Miyakawa H, Fujii H, et al. Updated results from GEST study: a randomized, three-arm phase III study for advanced pancreatic cancer. J Cancer Res Clin Oncol 2017",
         "Updated results from GEST study: a randomized, three-arm phase III study for advanced pancreatic cancer", "Okusaka", 2017, doi="10.1007/s00432-017-2349-y"),
    "Median OS 8.8 vs 9.7 vs 10.1 months; S-1 vs gemcitabine HR 0.96 (97.5% CI 0.78-1.18), non-inferiority p&lt;0.001; combination vs gemcitabine HR 0.88 (0.71-1.08), p=0.15. The update gave similar results.",
    "Conclusion: S-1 was non-inferior to gemcitabine; the combination was not superior.",
], read=[("cancer.fr summary (2013)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-178/tra203/randomized-phase-iii-study-of-gemcitabine-plus-s-1-s-1-alone-or-gemcitabine-alone-in-patients-with-locally-advanced-and-metastatic-pancreatic-can"),
         ("PMC full text (2017 update)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5427167/")])

GEMOX = E("GERCOR/GISCAD GemOx (France, Italy)", "gemcitabine + oxaliplatin vs gemcitabine, locally advanced or metastatic pancreatic cancer", [
    "Randomised phase III, 313 eligible patients.",
    cite("Louvet C, Labianca R, Hammel P, et al. Gemcitabine in combination with oxaliplatin compared with gemcitabine alone in locally advanced or metastatic pancreatic cancer: results of a GERCOR and GISCAD phase III trial. J Clin Oncol 2005;23(15):3509-3516",
         "Gemcitabine in combination with oxaliplatin compared with gemcitabine alone in locally advanced or metastatic pancreatic cancer: results of a GERCOR and GISCAD phase III trial", "Louvet", 2005, pmid=15908661, doi="10.1200/JCO.2005.06.023"),
    "Median OS 9.0 vs 7.1 months (p=0.13); PFS 5.8 vs 3.7 months (p=0.04); response 26.8% vs 17.3%.",
], read=[("Scilit abstract", "https://scilit.com/publications/9c5239d0637dcc6b26ea8f7e888343e7")], tags=["Abstract only"])

E6201 = E("ECOG E6201 (USA)", "standard gemcitabine vs fixed-dose-rate gemcitabine vs GemOx, locally advanced or metastatic pancreatic cancer", [
    "Randomised three-arm phase III, 832 patients, 2003-2005.",
    cite("Poplin E, Feng Y, Berlin J, et al. Phase III, randomized study of gemcitabine and oxaliplatin versus gemcitabine (fixed-dose rate infusion) compared with gemcitabine (30-minute infusion) in patients with pancreatic carcinoma E6201: a trial of the Eastern Cooperative Oncology Group. J Clin Oncol 2009;27(23):3778-3785",
         "Phase III, randomized study of gemcitabine and oxaliplatin versus gemcitabine (fixed-dose rate infusion) compared with gemcitabine (30-minute infusion) in patients with pancreatic carcinoma E6201", "Poplin", 2009, pmid=19581537, doi="10.1200/JCO.2008.20.9007"),
    "Median OS 4.9 vs 6.2 vs 5.7 months; fixed-dose-rate vs standard HR 0.83 (0.69-1.00), p=0.04; GemOx vs standard HR 0.88 (0.73-1.05), p=0.22 (neither met p&lt;0.025).",
    "Conclusion: neither alternative substantially improved survival.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2727286")])

HEINEMANN = E("Gemcitabine with or without cisplatin (Heinemann 2006, Germany)", "gemcitabine + cisplatin vs gemcitabine, advanced pancreatic cancer", [
    "Randomised phase III, 195 patients.",
    cite("Heinemann V, et al. Randomized phase III trial of gemcitabine plus cisplatin compared with gemcitabine alone in advanced pancreatic cancer. J Clin Oncol 2006;24(24):3946-3952",
         "Randomized phase III trial of gemcitabine plus cisplatin compared with gemcitabine alone in advanced pancreatic cancer", "Heinemann", 2006, pmid=16921047),
    "Median OS 7.5 vs 6.0 months; HR 0.80, p=0.15. Median PFS 5.3 vs 3.1 months; HR 0.75, p=0.053.",
], read=[("LILACS/BVS abstract", "https://pesquisa.bvsalud.org/portal/resource/en/mdl-16921047")], tags=["Abstract only"])

GIP1 = E("GIP-1: gemcitabine with or without cisplatin (Colucci 2010, Italy)", "gemcitabine with vs without weekly cisplatin 25 mg/m2, advanced pancreatic cancer", [
    "Randomised phase III, 400 patients.",
    cite("Colucci G, Labianca R, Di Costanzo F, et al. Randomized phase III trial of gemcitabine plus cisplatin compared with single-agent gemcitabine as first-line treatment of patients with advanced pancreatic cancer: the GIP-1 study. J Clin Oncol 2010",
         "Randomized phase III trial of gemcitabine plus cisplatin compared with single-agent gemcitabine as first-line treatment of patients with advanced pancreatic cancer: the GIP-1 study", "Colucci", 2010, pmid=20194854, doi="10.1200/JCO.2009.25.4433"),
    "Median OS 8.3 (gemcitabine) vs 7.2 months; HR 1.10 (0.89-1.35), p=0.38.",
], read=[("QxMD abstract", "https://read.qxmd.com/read/20194854/randomized-phase-iii-trial-of-gemcitabine-plus-cisplatin-compared-with-single-agent-gemcitabine-as-first-line-treatment-of-patients-with-advanced-pancrea")], tags=["Abstract only"])

# ============================================================== maintenance and de-escalation

POLO = E("POLO (international)", "maintenance olaparib 300 mg twice daily vs placebo (3:2) after at least 16 weeks of first-line platinum chemotherapy without progression, germline BRCA1/2-mutated metastatic pancreatic cancer", [
    "Randomised double-blind phase III, 154 patients (92 vs 62), 2015-2019. Primary endpoint PFS by blinded central review.",
    cite("Golan T, Hammel P, Reni M, et al. Maintenance olaparib for germline BRCA-mutated metastatic pancreatic cancer. N Engl J Med 2019;381(4):317-327",
         "Maintenance Olaparib for Germline BRCA-Mutated Metastatic Pancreatic Cancer", "Golan", 2019, pmid=31157963, doi="10.1056/NEJMoa1903387"),
    cite("Kindler HL, Hammel P, Reni M, et al. Overall survival results from the POLO trial: a phase III study of active maintenance olaparib versus placebo for germline BRCA-mutated metastatic pancreatic cancer. J Clin Oncol 2022;40(34):3929-3939",
         "Overall Survival Results From the POLO Trial: A Phase III Study of Active Maintenance Olaparib Versus Placebo for Germline BRCA-Mutated Metastatic Pancreatic Cancer", "Kindler", 2022, pmid=35834777, doi="10.1200/JCO.21.01604"),
    "Median PFS 7.4 vs 3.8 months; HR 0.53 (0.35-0.82), p=0.004. Final OS 19.0 vs 19.2 months; HR 0.83 (0.56-1.22), p=0.35; 3-year OS 33.9% vs 17.8%.",
    "Grade 3 or higher adverse events 48.9% vs 24.6% (final report).",
    "Conclusion: maintenance olaparib prolonged PFS; overall survival did not differ significantly.",
], read=[("PMC full text (2019)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6810605"), ("PMC full text (2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10476841")])

PANOPTIMOX = E("PANOPTIMOX / PRODIGE 35 (France)", "FOLFIRINOX for 6 months vs FOLFIRINOX for 4 months then LV5FU maintenance vs FOLFIRI.3 alternating with gemcitabine, first-line metastatic pancreatic cancer", [
    "Randomised phase II (no formal comparisons), 273 patients, 2015-2016. Primary endpoint 6-month PFS. The best randomised evidence found on de-escalation to maintenance.",
    "Dahan L, et al. J Clin Oncol 2021 (title, volume and pages not read)." + sp(PL(None, "Dahan", 2021, doi="10.1200/JCO.20.03329")) + ".",
    "6-month PFS 47.1% vs 42.9% vs 34.1%; median OS 10.1 vs 11.2 vs 7.3 months. Grade 3-4 neurotoxicity 10.2% vs 19.8%.",
    "Conclusion: LV5FU maintenance after 4 months of FOLFIRINOX appears feasible and effective, with more severe neurotoxicity.",
], read=[("ASCO Post", "https://ascopost.com/articles/2021/07-july/comparison-of-first-line-chemotherapy-strategies-in-metastatic-pancreatic-cancer/")], tags=["Randomised phase II"])

# ============================================================== second line

NAPOLI1 = E("NAPOLI-1 (international)", "liposomal irinotecan + 5-FU/folinic acid vs liposomal irinotecan alone vs 5-FU/folinic acid, metastatic PDAC after gemcitabine-based therapy", [
    "Open-label randomised phase III, 417 patients, 2012-2013. Primary endpoint overall survival.",
    cite("Nanoliposomal irinotecan with fluorouracil and folinic acid in metastatic pancreatic cancer after previous gemcitabine-based therapy (NAPOLI-1): a global, randomised, open-label, phase 3 trial. Lancet 2016;387(10018):545-557",
         "Nanoliposomal irinotecan with fluorouracil and folinic acid in metastatic pancreatic cancer after previous gemcitabine-based therapy (NAPOLI-1): a global, randomised, open-label, phase 3 trial", "Wang-Gillam", 2016, pmid=26615328, doi="10.1016/S0140-6736(15)00986-1"),
    cite("Final analysis: Wang-Gillam A, Hubner RA, Siveke JT, et al. NAPOLI-1 phase 3 study of liposomal irinotecan in metastatic pancreatic cancer: final overall survival analysis and characteristics of long-term survivors. Eur J Cancer 2019;108:78-87",
         "NAPOLI-1 phase 3 study of liposomal irinotecan in metastatic pancreatic cancer: Final overall survival analysis and characteristics of long-term survivors", "Wang-Gillam", 2019, pmid=30654298, doi="10.1016/j.ejca.2018.12.007"),
    "Combination vs 5-FU/folinic acid: median OS 6.1 vs 4.2 months; HR 0.67 (0.49-0.92), p=0.012 (final: 6.2 vs 4.2 months, HR 0.75, 0.57-0.99). Liposomal irinotecan alone: no benefit (HR 0.99).",
    "Grade 3-4 neutropenia 27%, diarrhoea 13% with the combination.",
], read=[("PubMed abstract (2016)", "https://pubmed.ncbi.nlm.nih.gov/26615328/"), ("PubMed abstract (2019)", "https://www.pubmed.gov/30654298/")], tags=["Abstract only"])

CONKO003 = E("CONKO-003 (Germany)", "oxaliplatin + folinic acid + 5-FU (OFF) vs folinic acid + 5-FU, gemcitabine-refractory advanced pancreatic cancer", [
    "Open-label randomised phase III, 168 patients, 2004-2007.",
    cite("Oettle H, Riess H, Stieler JM, et al. Second-line oxaliplatin, folinic acid, and fluorouracil versus folinic acid and fluorouracil alone for gemcitabine-refractory pancreatic cancer: outcomes from the CONKO-003 trial. J Clin Oncol 2014;32(23):2423-2429",
         "Second-line oxaliplatin, folinic acid, and fluorouracil versus folinic acid and fluorouracil alone for gemcitabine-refractory pancreatic cancer: outcomes from the CONKO-003 trial", "Oettle", 2014, pmid=24982456, doi="10.1200/JCO.2013.53.6995"),
    "Median follow-up 54.1 months. Median OS 5.9 vs 3.3 months; HR 0.66 (0.48-0.91), p=0.010.",
], read=[("Max Delbrück Center record", "https://www.mdc-berlin.de/research/publications/second-line-oxaliplatin-folinic-acid-and-fluorouracil-versus-folinic-acid-and")], tags=["Abstract only"])

PANCREOX = E("PANCREOX (Canada)", "mFOLFOX6 vs infusional 5-FU/leucovorin after first-line gemcitabine-based chemotherapy", [
    "Randomised phase III, 108 patients (stopped before its target).",
    cite("Gill S, Ko YJ, Cripps C, et al. PANCREOX: a randomized phase III study of fluorouracil/leucovorin with or without oxaliplatin for second-line advanced pancreatic cancer in patients who have received gemcitabine-based chemotherapy. J Clin Oncol 2016;34(32):3914-3920",
         "PANCREOX: A Randomized Phase III Study of Fluorouracil/Leucovorin With or Without Oxaliplatin for Second-Line Advanced Pancreatic Cancer in Patients Who Have Received Gemcitabine-Based Chemotherapy", "Gill", 2016, doi="10.1200/JCO.2016.68.5776"),
    "Median PFS 3.1 vs 2.9 months (p=0.99); median OS 6.1 vs 9.9 months (p=0.02), with more post-progression therapy in the 5-FU/leucovorin arm. Grade 3-4 adverse events 63% vs 11%.",
    "Conclusion: adding oxaliplatin did not improve outcomes and was more toxic (a result that differs from CONKO-003).",
], read=[("McMaster University record", "https://experts.mcmaster.ca/scholarly-works/609916")], tags=["Abstract only"])

RASOLUTE = E("RASolute 302 (international)", "daraxonrasib (RAS(ON) multi-selective inhibitor) 300 mg daily vs investigator's choice chemotherapy, metastatic PDAC after one prior regimen", [
    "Open-label randomised phase III, 500 patients (91.8% RAS G12-mutated). Primary endpoints OS and PFS in the RAS G12-mutant population.",
    cite("O'Reilly EM, Wainberg ZA, Hendifar AE, et al. Daraxonrasib or chemotherapy in previously treated metastatic pancreatic cancer. N Engl J Med, published online 31 May 2026 (presented at ASCO 2026)",
         "Daraxonrasib or Chemotherapy in Previously Treated Metastatic Pancreatic Cancer", "O'Reilly", 2026, pmid=42223072, doi="10.1056/NEJMoa2605555"),
    "Median follow-up 8.5 months. RAS G12-mutant: median OS 13.2 vs 6.6 months; HR 0.40 (0.30-0.54); 12-month OS 53.3% vs 18.7%; median PFS 7.3 vs 3.5 months, HR 0.45 (0.34-0.59). Overall population: OS HR 0.40 (0.30-0.53).",
    "Grade 3 or higher treatment-related adverse events 43.6% vs 57.5%; rash 85.5% (grade 3 or higher 13.7%) with daraxonrasib.",
    "Conclusion: daraxonrasib significantly improved overall and progression-free survival compared with chemotherapy.",
], read=[("ASCO Post", "https://ascopost.com/articles/2026/06-june/daraxonrasib-nearly-doubles-survival-in-previously-treated-metastatic-pancreatic-cancer/"),
         ("OncLive", "https://www.onclive.com/view/daraxonrasib-meets-all-primary-key-secondary-efficacy-end-points-in-pretreated-pdac"),
         ("cancer.fr summary", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-687-du-8-juin-2026/daraxonrasib-or-chemotherapy-in-previously-treated-metastatic-pancreatic-cancer")],
   tags=["Early results only"])

# ============================================================== negative add-on trials (one line each)


def neg(name, comp, n, citation, result, read):
    return E(name, comp, [n, citation, result], read=read, tags=["Negative"])


HALO = neg("HALO-301", "PEGPH20 + nab-paclitaxel/gemcitabine vs placebo + nab-paclitaxel/gemcitabine, hyaluronan-high metastatic PDAC",
           "Randomised double-blind phase III, 494 patients.",
           cite("Van Cutsem E, Tempero MA, Sigal D, et al. J Clin Oncol 2020;38(27):3185-3194",
                "Randomized Phase III Trial of Pegvorhyaluronidase Alfa With Nab-Paclitaxel Plus Gemcitabine for Patients With Hyaluronan-High Metastatic Pancreatic Adenocarcinoma", "Van Cutsem", 2020, pmid=32706635, doi="10.1200/JCO.20.00590"),
           "Median OS 11.2 vs 11.5 months; HR 1.00 (0.80-1.27).", [("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7499614")])
AVENGER = neg("AVENGER 500", "devimistat + modified FOLFIRINOX vs FOLFIRINOX, treatment-naive metastatic pancreatic adenocarcinoma",
              "Open-label randomised phase III, 528 patients.",
              "Philip PA, et al. J Clin Oncol 2024 (title not read)" + sp(PL(None, "Philip", 2024, doi="10.1200/JCO.23.02659")) + ".",
              "Median OS 11.10 vs 11.73 months; HR 0.95 (0.77-1.18), p=0.655.",
              [("ASCO Post", "https://ascopost.com/articles/2024/08-august/metastatic-pancreatic-adenocarcinoma-addition-of-devimistat-to-mffx/")])
RESOLVE = neg("RESOLVE", "ibrutinib vs placebo with nab-paclitaxel + gemcitabine, first-line metastatic PDAC",
              "Randomised double-blind phase III, 424 patients.",
              cite("Tempero M, Oh DY, Tabernero J, et al. Ann Oncol 2021;32(5):600-608",
                   "Ibrutinib in combination with nab-paclitaxel and gemcitabine for first-line treatment of patients with metastatic pancreatic adenocarcinoma: phase III RESOLVE study", "Tempero", 2021, pmid=33539945, doi="10.1016/j.annonc.2021.01.070"),
              "Median OS 9.7 vs 10.8 months; HR 1.109 (0.903-1.363); PFS shorter with ibrutinib (HR 1.564).",
              [("San Raffaele repository (PDF)", "https://iris.unisr.it/retrieve/3a6e2281-96e6-46a0-b41d-aeb286f8666a/PIIS0923753421000983-1.pdf")])
CANSTEM = neg("CanStem111P", "napabucasin + nab-paclitaxel/gemcitabine vs nab-paclitaxel/gemcitabine, untreated metastatic PDAC",
              "Randomised phase III, 1134 patients; stopped for futility.",
              cite("Bekaii-Saab T, Okusaka T, Goldstein D, et al. eClinicalMedicine 2023;58:101897",
                   "Napabucasin plus nab-paclitaxel with gemcitabine versus nab-paclitaxel with gemcitabine in previously untreated metastatic pancreatic adenocarcinoma: an adaptive multicentre, randomised, open-label, phase 3, superiority trial", "Bekaii-Saab", 2023, pmid=36969338, doi="10.1016/j.eclinm.2023.101897"),
              "Median OS 11.4 vs 11.7 months; HR 1.07 (0.93-1.23).", [("KU Leuven repository", "https://lirias.kuleuven.be/retrieve/715336")])
AVITA = neg("AVITA", "gemcitabine + erlotinib with bevacizumab vs placebo, metastatic pancreatic cancer",
            "Randomised double-blind phase III, 607 patients.",
            cite("Van Cutsem E, Vervenne WL, Bennouna J, et al. J Clin Oncol 2009;27(13):2231-2237",
                 "Phase III trial of bevacizumab in combination with gemcitabine and erlotinib in patients with metastatic pancreatic cancer", "Van Cutsem", 2009, pmid=19307500),
            "Median OS 7.1 vs 6.0 months; HR 0.89 (0.74-1.07), p=0.21; PFS HR 0.73 (0.61-0.86).",
            [("LILACS/BVS abstract", "https://pesquisa.bvsalud.org/colombia/resource/es/mdl-19307500")])
CALGB = neg("CALGB 80303", "gemcitabine + bevacizumab vs gemcitabine + placebo, advanced pancreatic cancer",
            "Randomised double-blind phase III, 602 patients.",
            cite("Kindler HL, Niedzwiecki D, Hollis D, et al. J Clin Oncol 2010;28(22):3617-3622",
                 "Gemcitabine plus bevacizumab compared with gemcitabine plus placebo in patients with advanced pancreatic cancer: phase III trial of the Cancer and Leukemia Group B (CALGB 80303)", "Kindler", 2010, pmid=20606091, doi="10.1200/JCO.2010.28.1386"),
            "Median OS 5.8 vs 5.9 months, p=0.95.", [("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2917317")])
S0205 = neg("SWOG S0205", "gemcitabine with vs without cetuximab, advanced pancreatic adenocarcinoma",
            "Randomised phase III, 743 patients analysed.",
            cite("Philip PA, Benedetti J, Corless CL, et al. J Clin Oncol 2010;28(22):3605-3610",
                 "Phase III study comparing gemcitabine plus cetuximab versus gemcitabine in patients with advanced pancreatic adenocarcinoma: Southwest Oncology Group-directed intergroup trial S0205", "Philip", 2010, pmid=20606093, doi="10.1200/JCO.2009.25.7550"),
            "Median OS 6.3 vs 5.9 months; HR 1.06 (0.91-1.23).", [("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2917315")])
NOTABLE = E("NOTABLE (China)", "nimotuzumab + gemcitabine vs placebo + gemcitabine, KRAS wild-type locally advanced or metastatic pancreatic cancer", [
    "Randomised double-blind phase III, 82 patients.",
    cite("Qin S, et al. Nimotuzumab plus gemcitabine for K-Ras wild-type locally advanced or metastatic pancreatic cancer. J Clin Oncol 2023",
         "Nimotuzumab Plus Gemcitabine for K-Ras Wild-Type Locally Advanced or Metastatic Pancreatic Cancer", "Qin", 2023, pmid=37647576, doi="10.1200/JCO.22.02630"),
    "Median OS 10.9 vs 8.5 months; HR 0.66 (0.42-1.05), p=0.08 (primary endpoint not significant); PFS HR 0.60 (0.37-0.99), p=0.04.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/09-september/kras-wild-type-advanced-pancreatic-cancer-addition-of-monoclonal-antibody-to-chemotherapy/")], tags=["Small phase III"])
SEQUOIA = neg("SEQUOIA", "pegilodecakin + FOLFOX vs FOLFOX, second line after gemcitabine",
              "Randomised phase III, 567 patients.",
              cite("Hecht JR, Lonardi S, Bendell J, et al. J Clin Oncol 2021;39(10):1108-1118",
                   "Randomized Phase III Study of FOLFOX Alone or With Pegilodecakin as Second-Line Therapy in Patients With Metastatic Pancreatic Cancer That Progressed After Gemcitabine (SEQUOIA)", "Hecht", 2021, pmid=33555926, doi="10.1200/JCO.20.02232"),
              "Median OS 5.8 vs 6.3 months; HR 1.05 (0.86-1.27).", [("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8078437")])
TRYBECA = neg("TRYbeCA-1", "eryaspase + second-line chemotherapy vs chemotherapy alone, advanced PDAC",
              "Open-label randomised phase III, 512 patients.",
              "Hammel P, et al. J Clin Oncol 2025 (title not read)" + sp(PL(None, "Hammel", 2025, doi="10.1200/JCO-25-00872")) + ".",
              "Median OS 7.5 vs 6.7 months; HR 0.92 (0.76-1.11), p=0.374.",
              [("ASCO Post", "https://ascopost.com/articles/2025/11-november/addition-of-eryaspase-to-chemotherapy-in-advanced-pancreatic-ductal-adenocarcinoma/")])

# ============================================================== meta-analyses

NICHETTI = E("Meta-analysis: NALIRIFOX vs FOLFIRINOX vs nab-paclitaxel + gemcitabine (Nichetti 2024)", "first-line regimens for metastatic PDAC", [
    "7 phase III trials, 2581 patients; reconstructed individual patient data.",
    cite("Nichetti F, Rota S, Ambrosini P, et al. NALIRIFOX, FOLFIRINOX, and gemcitabine with nab-paclitaxel as first-line chemotherapy for metastatic pancreatic cancer: a systematic review and meta-analysis. JAMA Netw Open 2024;7(1):e2350756",
         "NALIRIFOX, FOLFIRINOX, and Gemcitabine With Nab-Paclitaxel as First-Line Chemotherapy for Metastatic Pancreatic Cancer: A Systematic Review and Meta-Analysis", "Nichetti", 2024, pmid=38190183, doi="10.1001/jamanetworkopen.2023.50756"),
    "Median OS 11.1 (NALIRIFOX) vs 11.7 (FOLFIRINOX) vs 10.4 months (nab-paclitaxel + gemcitabine); FOLFIRINOX vs NALIRIFOX HR 1.06 (0.81-1.39); nab-paclitaxel + gemcitabine vs NALIRIFOX HR 1.18 (1.00-1.39).",
    "Conclusion: NALIRIFOX and FOLFIRINOX gave similar survival with different toxicity.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10774994/")], tags=["Meta-analysis"])

MASTRANTONI = E("Bayesian network meta-analysis of first-line regimens (Mastrantoni 2024)", "all first-line regimens, gemcitabine as reference", [
    "79 randomised phase II or III trials, 22,168 patients.",
    "Mastrantoni L, et al. Lancet Oncol 2024 (title, volume and DOI not read).",
    "OS HR vs gemcitabine: NALIRIFOX 0.56 (0.45-0.70); FOLFIRINOX 0.66 (0.56-0.78); nab-paclitaxel + gemcitabine 0.67 (0.59-0.77); PAXG 0.40 (0.25-0.65, phase II data only).",
    "Conclusion: NALIRIFOX and FOLFIRINOX should be preferred for fit patients.",
], read=[("ASCO Post", "https://ascopost.com/articles/2024/11-november/performance-of-first-line-chemotherapy-regimens-in-unresectable-advanced-or-metastatic-pancreatic-cancer/")], tags=["Meta-analysis", "Secondary report only"])

GRESHAM = E("Network meta-analysis of phase III trials (Gresham 2014)", "chemotherapy regimens for advanced pancreatic cancer", [
    "23 phase III trials, 9989 patients, 19 regimens.",
    cite("Gresham GK, Wells GA, Gill S. Chemotherapy regimens for advanced pancreatic cancer: a systematic review and network meta-analysis. BMC Cancer 2014;14:471",
         "Chemotherapy regimens for advanced pancreatic cancer: a systematic review and network meta-analysis", "Gresham", 2014, pmid=24972449, doi="10.1186/1471-2407-14-471"),
    "OS HR vs gemcitabine: FOLFIRINOX 0.57 (0.45-0.72); nab-paclitaxel + gemcitabine 0.72 (0.62-0.82).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4097092")], tags=["Meta-analysis"])

# ============================================================== staging

STAGING = HTML("top",
    "<h4>AJCC 8th edition (exocrine pancreas)</h4>"
    "<p>The page above shows the 7th edition. The 8th edition changed T and N staging:</p><ul>"
    "<li><b>T:</b> Tis high-grade PanIN or high-grade dysplasia in IPMN, intraductal tubulopapillary or mucinous cystic neoplasm; T1 2 cm or less (T1a under 0.5 cm, T1b 0.5 to under 1 cm, T1c 1-2 cm); T2 over 2 cm and up to 4 cm; T3 over 4 cm; "
    "T4 involvement of the coeliac axis, superior mesenteric artery and/or common hepatic artery, regardless of size. Extension beyond the pancreas no longer defines T3.</li>"
    "<li><b>N:</b> N0 none; N1 1-3 regional nodes; N2 4 or more regional nodes.</li>"
    "<li><b>Stage groups:</b> IA T1 N0; IB T2 N0; IIA T3 N0; IIB T1-3 N1; III T4 any N, or any T N2; IV M1.</li></ul>"
    "<p>Sources read: " + a("https://ww2.facs.org/media/j1lhbefq/ajcc-carcinoma-of-the-exocrine-pancreas-update-on-staging.pdf", "AJCC/ACS slide set, Carcinoma of the Exocrine Pancreas: Update on Staging (K. Washington)")
    + "; Allen PJ, Kuk D, Fernandez-del Castillo C, et al. Multi-institutional validation study of the American Joint Commission on Cancer (8th edition) changes for T and N staging in patients with pancreatic adenocarcinoma. Ann Surg 2017;265(1):185-191"
    + sp(PL("Multi-Institutional Validation Study of the American Joint Commission on Cancer (8th Edition) Changes for T and N Staging in Patients With Pancreatic Adenocarcinoma", "Allen", 2017, pmid=27163957, doi="10.1097/SLA.0000000000001763"))
    + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5611666/", "PMC full text") + "). The slides give the T2 limit as \"under 4 cm\" and Allen as \"up to 4 cm\". "
    "In Allen's 2318 R0-resected patients (3 centres) the 8th edition spread patients more evenly across stages (IIB 40%, III 26% in the test set) without loss of prognostic accuracy (concordance 0.58 vs 0.57); median survival with N2 was 16.3 months.</p>")

BOXES = [
    (P, "after:Advanced_Stage", "Advanced and metastatic disease: phase III trials of first-line chemotherapy (December 2026)",
     "Newest first. The wikibook text above covers gemcitabine, gemcitabine + capecitabine (Swiss) and gemcitabine + erlotinib.",
     [NAPOLI3, GENERATE, MPACT, ACCORD11, GEMCAP, GEST, E6201, GEMOX, HEINEMANN, GIP1]),
    (P, "after:Advanced_Stage", "Maintenance, de-escalation and second-line therapy", "", [POLO, PANOPTIMOX, RASOLUTE, NAPOLI1, CONKO003, PANCREOX]),
    (P, "after:Advanced_Stage", "Negative phase III trials of added agents", "", [HALO, AVENGER, RESOLVE, CANSTEM, AVITA, CALGB, S0205, NOTABLE, SEQUOIA, TRYBECA]),
    (P, "after:Advanced_Stage", "Meta-analyses of first-line regimens", "", [NICHETTI, MASTRANTONI, GRESHAM]),
    ("Pancreas/Staging", None, None, None, [STAGING]),
]

NAMES = {P: ["NAPOLI 3", "GENERATE", "MPACT", "PRODIGE 4/ACCORD 11", "GEM-CAP", "GEST", "E6201", "GemOx", "gemcitabine-cisplatin trials", "POLO",
             "PANOPTIMOX", "RASolute 302", "NAPOLI-1", "CONKO-003", "PANCREOX", "negative add-on trials", "first-line meta-analyses"],
         "Pancreas/Staging": ["AJCC 8th edition changes"]}

UNREADABLE = [
    "Chan 2020 network meta-analysis of first-line regimens: not searched.",
    "GEM-CAP: median OS by arm, doses and toxicity not read (abstract only).",
    "PANOPTIMOX, AVENGER 500, TRYbeCA-1 and Mastrantoni 2024: read only in ASCO Post reports.",
]
