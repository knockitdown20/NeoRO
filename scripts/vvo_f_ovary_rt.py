"""Ovary and fallopian tube chapters, radiotherapy, screening, staging, granulosa cell tumour and guideline
module (December 2026). Read at the sources in each entry, 25 Dec 2026. Merged by scripts/gen_vvo.py.
"""
from neoro_lib import E, G, S, HTML, a, wiki, tag  # noqa: F401
from vvo_common import PL, GR, refs, sp  # noqa: F401

EOC = "Ovary/Epithelial_ovarian"
OVW = "Ovary/Overview"
GCT = "Ovary/Granulosa_Cell_Tumor"
STG = "Ovary/Staging"
GUI = "Ovary/Guidelines"
TUB = "Fallopian_tube"

SBU = ("SBU review, chapter 10 (tables)", "https://www.sbu.se/contentassets/8b90c3494eb143e883225e5669603571/chapter_10.pdf")

# ====================================================== randomised trials of adjuvant RT, early stage

HRESH = E("GOG stage I trial (Hreshchyshyn 1980)", "no further treatment vs pelvic radiotherapy vs melphalan after surgery, stage I epithelial ovarian carcinoma", [
    "Design: randomised, three arms. Number randomised, radiotherapy dose and follow-up not read.",
    "Hreshchyshyn MM, Park RC, Blessing JA, et al. The role of adjuvant therapy in Stage I ovarian cancer. Am J Obstet Gynecol 1980;138(2):139-145." + sp(PL("The role of adjuvant therapy in Stage I ovarian cancer", "Hreshchyshyn", 1980, doi="10.1016/0002-9378(80)90024-1")),
    "Outcomes: recurrence 17% with no further treatment (5 patients), 30% with radiotherapy (7) and 6% with chemotherapy (2), p less than 0.05.",
    "Conclusion: all patients, with the possible exception of stage IA(i) grade 1, appeared to benefit from adjuvant chemotherapy compared with no treatment or radiotherapy.",
], read=[("Library record with abstract", "https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c357t-fd888e0f4b01e39fa3ba7301d444f175211c017e5b80d54cac7b2db4bfa8c7632")], tags=["Abstract only"])

YOUNG90 = E("GOG and Ovarian Cancer Study Group trials (Young 1990)", "observation vs melphalan (trial 1), and melphalan vs intraperitoneal 32P (trial 2), stage I-II after comprehensive surgical staging", [
    "Design: two randomised national cooperative trials. Trial 1: 81 patients, well or moderately differentiated tumour confined to the ovaries (stages IAi and IBi). Trial 2: 141 patients, poorly differentiated stage I or stage II. Melphalan 0.2 mg/kg/day for 5 days every 4-6 weeks, up to 12 cycles; 32P 15 mCi intraperitoneally once at surgery.",
    "Young RC, Walton LA, Ellenberg SS, et al. Adjuvant therapy in stage I and stage II epithelial ovarian cancer. Results of two prospective randomized trials. N Engl J Med 1990;322(15):1021-1027." + sp(PL("Adjuvant therapy in stage I and stage II epithelial ovarian cancer. Results of two prospective randomized trials", "Young", 1990)),
    ("Outcomes, median follow-up more than 6 years in both:", [
        "Trial 1: no significant difference in 5-year disease-free or overall survival between observation and melphalan.",
        "Trial 2 (melphalan vs 32P): 5-year disease-free survival 80% in both arms; overall survival 81% vs 78%, p=0.48."]),
    "Conclusion: comprehensive staging identifies patients who can be followed without adjuvant treatment.",
], read=[("OSTI record with abstract", "https://www.osti.gov/biblio/6809181")], tags=["Abstract only"])

VERGOTE = E("Norwegian Radium Hospital trial (Vergote 1992)", "intraperitoneal 32P (or whole-abdomen irradiation) vs cisplatin x6, no residual tumour after primary laparotomy", [
    "Design: randomised, 347 patients. Patients allocated to 32P who had extensive intraperitoneal adhesions received whole-abdomen irradiation instead (n=28). Cisplatin 50 mg/m2, six courses.",
    "Vergote IB, Vergote-De Vos LN, Abeler VM, et al. Randomized trial comparing cisplatin with radioactive phosphorus or whole-abdomen irradiation as adjuvant treatment of ovarian cancer. Cancer 1992;69(3):741-749." + sp(PL("Randomized trial comparing cisplatin with radioactive phosphorus or whole-abdomen irradiation as adjuvant treatment of ovarian cancer", "Vergote", 1992, pmid=1730124)),
    "Outcomes, median follow-up 62 months: crude and disease-free survival similar in the two arms (no HR in the abstract).",
    "Toxicity: late bowel complications more frequent with 32P than with cisplatin.",
    "Conclusion: because of the late bowel complications of 32P the authors recommended cisplatin as the standard adjuvant treatment for later controlled studies.",
], read=[("Scilit record with abstract", "https://www.scilit.com/publications/2d6c5d5c13159f6a0c2ef6162924ed0c")], tags=["Abstract only"])

BOLIS = E("GICOG trial II (Italy; Bolis 1995)", "cisplatin vs intraperitoneal 32P, stage IAii, IBii and IC", [
    "Design: one of two parallel randomised trials (271 stage I patients in both, 1983-1990; the 32P trial 77 vs 75 patients per the SBU table). Trial I, without radiotherapy, compared cisplatin with observation.",
    "Bolis G, Colombo N, Pecorelli S, et al. Adjuvant treatment for early epithelial ovarian cancer: results of two randomised clinical trials comparing cisplatin to no further treatment or chromic phosphate (32P). Ann Oncol 1995;6(9):887-893." + sp(PL("Adjuvant treatment for early epithelial ovarian cancer: results of two randomised clinical trials comparing cisplatin to no further treatment or chromic phosphate (32P)", "Bolis", 1995, pmid=8624291, doi="10.1093/oxfordjournals.annonc.a059355")),
    ("Outcomes, median observation 76 months (cisplatin vs 32P):", [
        "Relapse HR 0.39 (95% CI 0.19-0.77), p=0.007.",
        "5-year overall survival 81% vs 79%; HR 0.72 (0.37-1.43), p=0.354."]),
    "Conclusion: adjuvant cisplatin significantly reduced relapse; its effect on survival remained unclear.",
], read=[("PubMed abstract copy", "https://api-pubmed-ncbi.laibokeji.com/8624291"), ("Scilit record", "https://scilit.com/publications/cf03e9da1a81081d821c781cf73ffd30"), SBU], tags=["Abstract only"])

GOG95 = E("GOG 95 (Young 2003)", "intraperitoneal 32P vs cyclophosphamide-cisplatin x3, early high-risk ovarian cancer (stage IA-IB grade 3, IC and II, no macroscopic residual)", [
    "Design: phase III, 251 randomised; 229 eligible after central pathology review (110 32P, 119 chemotherapy).",
    "Young RC, Brady MF, Nieberg RK, et al. Adjuvant treatment for early ovarian cancer: a randomized phase III trial of intraperitoneal 32P or intravenous cyclophosphamide and cisplatin, a Gynecologic Oncology Group study. J Clin Oncol 2003;21(23):4350-4355." + sp(PL("Adjuvant treatment for early ovarian cancer: a randomized phase III trial of intraperitoneal 32P or intravenous cyclophosphamide and cisplatin--a gynecologic oncology group study", "Young", 2003, pmid=14645424)),
    ("Outcomes (32P vs chemotherapy):", [
        "10-year cumulative recurrence 35% (95% CI 27-45) vs 28% (21-38); recurrence rate 29% lower with chemotherapy, p=0.15.",
        "Death rate 17% lower with chemotherapy, not significant.",
        "Both arms together, 10-year recurrence 27% (20-34) in stage I and 44% (32-56) in stage II, p=0.01."]),
    "Toxicity: with 32P, inadequate distribution in 7% and small-bowel perforation in 3%.",
    "Conclusion: platinum-based combination chemotherapy preferred, for its lower recurrence rate and the complications of 32P, although survival did not differ.",
], read=[("BVS MEDLINE record with abstract", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-14645424")], tags=["Abstract only"])

DENT = E("NCIC CTG long-term results (Dent 2000)", "whole-abdominal radiotherapy vs melphalan vs intraperitoneal 32P, all after pelvic radiotherapy; 10-year update of the NCIC trial listed below", [
    "Design: 257 eligible patients (107, 106 and 44; the 32P arm closed early for toxicity). Whole-abdominal arm: pelvis 22.5 Gy in 10 fractions, then abdomen 22.5 Gy in 20 fractions; the other two arms had pelvic radiotherapy 45 Gy in 20 fractions (1988 abstract; the wikibook text gives 45 Gy in 20 fractions for all arms).",
    "Dent SF, Klaassen D, Pater JL, et al. Second primary malignancies following the treatment of early stage ovarian cancer: update of a study by the National Cancer Institute of Canada-Clinical Trials Group (NCIC-CTG). Ann Oncol 2000;11(1):65-68." + sp(PL("Second primary malignancies following the treatment of early stage ovarian cancer: update of a study by the National Cancer Institute of Canada-Clinical Trials Group (NCIC-CTG)", "Dent", 2000)),
    ("Outcomes at 10 years (whole-abdominal RT / melphalan / 32P):", [
        "Overall survival 45% / 49% / 50%, p=0.30. Relapse-free survival 50% / 62% / 51%, p=0.147. (The 1988 report gave a marginal disease-free advantage of melphalan over whole-abdominal RT, p=0.015.)",
        "Second primary malignancies in 29 women (11%) against 18.7 expected in age-matched controls, p=0.018; no significant difference between arms, but leukaemia or myelodysplasia appeared more frequent with melphalan than with whole-abdominal RT, p=0.06."]),
    "Conclusion: no long-term survival difference between the arms; the excess of second cancers calls for lifelong surveillance.",
], read=[("Library record with abstract (2000)", "https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/68994615"), ("McMaster record with abstract (1988)", "https://experts.mcmaster.ca/scholarly-works/1384177")], tags=["Abstract only"])

# ====================================================== consolidation

PICKEL = E("Graz trial (Pickel 1999)", "chemotherapy then whole-abdominal radiotherapy vs chemotherapy alone, radically operated ovarian cancer without residual disease after chemotherapy", [
    "Design: randomised, 64 patients (32 vs 32), 1985-1992; stage IC 4, II 2, III 54, IV 4. Surgery included pelvic and para-aortic lymphadenectomy; chemotherapy carboplatin, epirubicin and prednimustine. Radiotherapy 30 Gy to the whole abdomen over 4 weeks, pelvis to 51.6 Gy, para-aortic region up to the diaphragm to 42 Gy.",
    "Pickel H, Lahousen M, Petru E, et al. Consolidation radiotherapy after carboplatin-based chemotherapy in radically operated advanced ovarian cancer. Gynecol Oncol 1999;72(2):215-219." + sp(PL("Consolidation radiotherapy after carboplatin-based chemotherapy in radically operated advanced ovarian cancer", "Pickel", 1999, pmid=10021304)),
    ("Outcomes (radiotherapy vs none):", [
        "5-year relapse-free survival 49% vs 26%, p=0.013; 5-year overall survival 59% vs 33%, p=0.029.",
        "Stage III: 5-year relapse-free survival 45% vs 19%, p=0.0061; overall survival 59% vs 26%, p=0.012."]),
    "Toxicity: described as acceptable; treatment interrupted in 15% for haematological toxicity (SBU table).",
    "Conclusion: sequential platinum chemotherapy and open-field abdominal radiotherapy is a promising adjuvant regimen. The trial is small and predates taxanes and maintenance treatment.",
], read=[("BVS MEDLINE record with abstract", "https://pesquisa.bvsalud.org/portal/resource/e/mdl-10021304"), SBU], tags=["Abstract only"])

VARIA = E("GOG consolidation 32P trial (Varia 2003)", "intraperitoneal 32P vs no further treatment, stage III, negative second-look laparotomy", [
    "Design: multicentre randomised trial, 202 eligible patients (104 32P 15 mCi, 98 no further treatment).",
    "Varia MA, Stehman FB, Bundy BN, et al. Intraperitoneal radioactive phosphorus (32P) versus observation after negative second-look laparotomy for stage III ovarian carcinoma: a randomized trial of the Gynecologic Oncology Group. J Clin Oncol 2003;21(15):2849-2855." + sp(PL("Intraperitoneal radioactive phosphorus (32P) versus observation after negative second-look laparotomy for stage III ovarian carcinoma: a randomized trial of the Gynecologic Oncology Group", "Varia", 2003, doi="10.1200/JCO.2003.11.018")),
    ("Outcomes (32P vs none), median follow-up 63 months:", [
        "Recurrence 65% vs 64%, relative risk 0.90 (90% CI 0.68-1.19); 5-year recurrence-free survival 42% vs 36%, p=0.27.",
        "Relative risk of death 0.85 (90% CI 0.62-1.16), p=0.19."]),
    "Toxicity: grade 3-4 adverse effects in 8 patients in each arm.",
    "Conclusion: intraperitoneal chromic phosphate did not reduce relapse or improve survival; 61% relapsed within 5 years of a negative second look.",
], read=[("ScienceGate record with abstract", "https://www.sciencegate.app/document/10.1200/jco.2003.11.018")], tags=["Abstract only"])

SMART = E("SMART (multinational; Verheijen 2006)", "single intraperitoneal dose of 90Y-labelled murine HMFG1 antibody plus standard treatment vs standard treatment alone, stage IC-IV with negative second-look laparoscopy", [
    "Design: open-label phase III, 844 screened, 447 randomised (224 vs 223). 25 mg 90Y-muHMFG1, target 666 MBq/m2. Powered for a 15% change in survival.",
    "Verheijen RH, Massuger LF, Benigno BB, et al. Phase III trial of intraperitoneal therapy with yttrium-90-labeled HMFG1 murine monoclonal antibody in patients with epithelial ovarian cancer after a surgically defined complete remission. J Clin Oncol 2006;24(4):571-578." + sp(PL("Phase III trial of intraperitoneal therapy with yttrium-90-labeled HMFG1 murine monoclonal antibody in patients with epithelial ovarian cancer after a surgically defined complete remission", "Verheijen", 2006, pmid=16446329, doi="10.1200/JCO.2005.02.5973")),
    "Outcomes (90Y vs control), median follow-up 3.5 years: 70 vs 61 deaths; 104 vs 98 relapses (hazard ratios not in the abstract).",
    "Toxicity: occasional grade 3-4 thrombocytopenia and neutropenia; grade 1-2 gastrointestinal symptoms.",
    "Conclusion: a single intraperitoneal dose of 90Y-muHMFG1 did not extend survival or time to relapse.",
], read=[("Scilit record with abstract", "https://scilit.com/publications/4fe7ac899a4a4dc6d9198a333fe6112f")], tags=["Abstract only"])

IMRT02 = E("OVAR-IMRT-02 (Germany; NCT01180504)", "consolidation intensity-modulated whole-abdominal radiotherapy, optimally debulked FIGO III in complete remission after chemotherapy", [
    "Design: multicentre single-arm phase II, 20 patients; 30 Gy in 20 fractions to the whole peritoneal cavity. Primary endpoint: tolerability.",
    "Arians N, Kieser M, Benner L, et al. Adjuvant intensity modulated whole-abdominal radiation therapy for high-risk patients with ovarian cancer FIGO stage III: final results of a prospective phase 2 study. Radiat Oncol 2019;14:179." + sp(PL("Adjuvant intensity modulated whole-abdominal radiation therapy for high-risk patients with ovarian cancer FIGO stage III: final results of a prospective phase 2 study", "Arians", 2019, pmid=31639066, doi="10.1186/s13014-019-1381-2")),
    "Outcomes: tolerability 95%; PFS 74%, 51% and 40% at 1, 2 and 3 years; overall survival 89%, 83% and 83%. Eleven of 20 relapsed, all in the peritoneal cavity.",
    "Toxicity: no gastrointestinal toxicity above grade 2; grade 3 leg oedema in 1 patient; one acute grade 4 thrombocytopenia; quality of life fell during treatment (global health status -18.1 points) and recovered by 6 months.",
    "Conclusion: IMRT whole-abdominal radiotherapy is feasible with low rates of severe toxicity; no randomised comparison exists.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6805440")], tags=["Single-arm phase II"])

EINHORN = E("SBU systematic overview (Einhorn 2003)", "radiotherapy in ovarian cancer, update of the 1996 Swedish overview", [
    "Design: systematic review of ten articles, 1,282 patients, six randomised trials; narrative synthesis without pooled hazard ratios.",
    "Einhorn N, Tropé C, Ridderheim M, et al. A systematic overview of radiation therapy effects in ovarian cancer. Acta Oncol 2003;42(5-6):562-566." + sp(PL("A systematic overview of radiation therapy effects in ovarian cancer", "Einhorn", 2003)),
    "Conclusions: no support for adjuvant radiotherapy in low-risk early disease; in high-risk early disease no trial compared radiotherapy with no treatment, and radiotherapy (whole abdominal or 32P) and chemotherapy did not clearly differ in efficacy; some evidence that radiotherapy after radical surgery improves disease-free survival in advanced disease; late effects, second cancers included, poorly documented.",
    "No later meta-analysis of the randomised whole-abdominal radiotherapy trials, and no Cochrane review of radiotherapy for epithelial ovarian cancer, was found in our search (December 2026).",
], read=[("Acta Oncologica PDF", "https://medicaljournalssweden.se/actaoncologica/article/download/26902/31633/79520"), SBU])

# ====================================================== modern adjuvant RT by histotype

SWEN = E("British Columbia cohort (Swenerton 2011)", "platinum chemotherapy with vs without sequential radiotherapy, by histotype, no macroscopic residual disease", [
    "Design: population-based retrospective cohort, 703 women, 351 of whom had radiotherapy.",
    "Swenerton KD, Santos JL, Gilks CB, et al. Histotype predicts the curative potential of radiotherapy: the example of ovarian cancers. Ann Oncol 2011;22(2):341-347." + sp(PL("Histotype predicts the curative potential of radiotherapy: the example of ovarian cancers", "Swenerton", 2011, pmid=20693298, doi="10.1093/annonc/mdq383")),
    "Outcomes: in stage I-II clear cell, endometrioid and mucinous carcinoma taken together, radiotherapy was associated with 40% lower disease-specific and 43% lower overall mortality. No benefit in stage III or serous tumours.",
    "Conclusion: the role of radiotherapy should be reassessed by histotype.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3030466")], tags=["Retrospective series"])

PATEL = E("SEER, clear cell, mucinous and endometrioid (Patel 2016)", "adjuvant radiotherapy vs none, stage I-III, 2004-2011", [
    "Patel SC, Frandsen J, Bhatia S, Gaffney D. Impact on survival with adjuvant radiotherapy for clear cell, mucinous, and endometriod ovarian cancer: the SEER experience from 2004 to 2011. J Gynecol Oncol 2016;27(5):e45." + sp(PL("Impact on survival with adjuvant radiotherapy for clear cell, mucinous, and endometriod ovarian cancer: the SEER experience from 2004 to 2011", "Patel", 2016, pmid=27329193, doi="10.3802/jgo.2016.27.e45")),
    "Outcomes (radiotherapy vs none): 5-year cause-specific survival 74% vs 81%, p=0.003; 5-year overall survival 73% vs 76%, p=0.039. In stage III only, 5-year overall survival 54% vs 44%, p=0.037.",
    "Conclusion: survival was lower overall with radiotherapy (unadjusted, selected patients) and higher in stage III: the opposite of the British Columbia pattern.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4944012")], tags=["Registry analysis"])

YU = E("SEER, all ovarian cancer (Yu 2021)", "radiotherapy vs none", [
    "Yu L, Gong H, Li Q, et al. Survival analysis of radiation therapy in ovarian cancer: a SEER database analysis. J Oncol 2021;2021:8849039." + sp(PL("Survival Analysis of Radiation Therapy in Ovarian Cancer: A SEER Database Analysis", "Yu", 2021, doi="10.1155/2021/8849039")),
    "Outcomes: 291 of 20,031 patients (1.45%) had radiotherapy; median overall survival 23 months with and 75 months without, p less than 0.001, also after propensity matching. Selection of patients with poor prognosis for (often palliative) radiotherapy cannot be excluded.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7892241/")], tags=["Registry analysis"])


CCC_MA = E("Radiotherapy in ovarian clear cell carcinoma (meta-analysis, 2023)", "radiotherapy or chemoradiotherapy vs no radiotherapy", [
    "Design: 14 studies, 4,259 patients.",
    "Zhuang Y, Yang H. The Significance of Radiotherapy in Ovarian Clear Cell Carcinoma: A Systematic Review and Meta-Analysis. Cancer Control 2023;30:10732748231179291." + sp(a("https://doi.org/10.1177/10732748231179291", "doi:10.1177/10732748231179291")),
    ("Outcomes (radiotherapy vs none, odds ratios as printed):", [
        "Progression: OR 0.51 (95% CI 0.42-0.88 as printed; the interval is not symmetrical around the estimate, so read with caution), p=0.009.",
        "Death, all stages: OR 0.52 (0.19-1.44), p=0.21, I2 87%; stage I-II only 0.67 (0.25-1.83), p=0.44; advanced or recurrent disease 0.13 (0.04-0.44), p=0.001.",
        "Pooled 5-year PFS 61.0% and overall survival 68.0% in the radiotherapy groups."]),
    "Conclusion: fewer progressions with radiotherapy, but no significant survival difference in early-stage disease.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/10732748231179291")], tags=["No randomised trials included", "Abstract only"])

ROY = E("British Columbia, stage IC-II clear cell carcinoma (Roy 2021)", "chemotherapy plus radiotherapy (whole abdominal or pelvic nodal) vs chemotherapy alone", [
    "Design: population-based cohort; 153 eligible patients (90 chemoradiotherapy, 63 chemotherapy alone).",
    "Roy S, Hoskins P, Tinker A, et al. Adjuvant Treatment of Early Ovarian Clear Cell Carcinoma: A Population-Based Study of Whole Abdominal Versus Pelvic Nodal Radiotherapy. J Natl Compr Canc Netw 2021;19(2):172-180." + sp(PL("Adjuvant Treatment of Early Ovarian Clear Cell Carcinoma: A Population-Based Study of Whole Abdominal Versus Pelvic Nodal Radiotherapy", "Roy", 2021, doi="10.6004/jnccn.2020.7609")),
    ("Outcomes (chemoradiotherapy vs chemotherapy):", [
        "Failure HR 0.57 (95% CI 0.34-0.94); cancer-specific mortality, subdistribution HR 0.46 (0.24-0.89); overall survival HR 0.70 (0.43-1.13).",
        "No significant difference between the whole-abdominal and the pelvic nodal technique in failure (HR 1.34, 0.40-4.44) or survival (HR 1.13, 0.37-3.46)."]),
    "Conclusion: lower risk of failure with chemoradiotherapy, without a difference in overall survival.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/jnccn-2020-7609")], tags=["Retrospective series", "Abstract only"])

LDWART = E("GCGS-01, low-dose whole-abdominal radiotherapy (Ngoi 2021; NCT02545010)", "0.6 Gy fractions to the whole abdomen, 2 days per week for 6 weeks, with weekly paclitaxel 80 mg/m2, platinum-resistant disease", [
    "Design: phase I, single arm, 10 heavily pretreated patients (median 5 earlier lines).",
    "Ngoi NYL, Heong V, Tang JI, et al. Phase 1 Study of Low-Dose Fractionated Whole Abdominal Radiation Therapy in Combination With Weekly Paclitaxel for Platinum-Resistant Ovarian Cancer (GCGS-01). Int J Radiat Oncol Biol Phys 2021;109(3):701-711." + sp(a("https://doi.org/10.1016/j.ijrobp.2020.09.059", "doi:10.1016/j.ijrobp.2020.09.059") + ", " + a("https://pubmed.ncbi.nlm.nih.gov/33045316/", "PubMed")),
    "Outcomes: median PFS 3.2 months, overall survival 13.5 months; partial response 1 of 9, disease control 6 of 9.",
    "Toxicity: grade 3 or higher neutropenia 60%, anaemia 30%.",
    "Conclusion: feasible; no randomised trial of low-dose whole-abdominal radiotherapy was found.",
], read=[("PubMed", "https://pubmed.ncbi.nlm.nih.gov/33045316/")], tags=["Phase I", "Abstract only"])

SBRT_MA = E("SBRT in oligometastatic ovarian cancer (Maiorano 2025, meta-analysis)", "pooled single-arm results", [
    "Design: 8 studies, 594 patients, most with 5 or fewer metastatic lesions.",
    "Maiorano MFP, Maiorano BA. Stereotactic body radiotherapy (SBRT) in oligometastatic ovarian cancer (OMOC): a systematic review and meta-analysis of clinical outcomes and toxicity profiles. Front Pharmacol 2025;16:1620922." + sp(PL("Stereotactic body radiotherapy (SBRT) in oligometastatic ovarian cancer (OMOC): a systematic review and meta-analysis of clinical outcomes and toxicity profiles", "Maiorano", 2025, pmid=41221047, doi="10.3389/fphar.2025.1620922")),
    "Outcomes: 1-year local control 93% (95% CI 89-95; four studies, 412 patients); median PFS 12.9 months (11.1-14.9); median overall survival 36.7 months (30.2-44.3; I2 93%). Two-year local control 60.9-88.9% in the individual studies.",
    "Toxicity: grade 3 or higher 4.6% (3.1-6.9); no treatment-related deaths.",
    "Conclusion: high local control with little severe toxicity; the authors call the estimates descriptive and hypothesis-generating.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12597992/")], tags=["No randomised trials included"])

MITORT3N = E("MITO-RT3/RAD, lymph node lesions (Italy; NCT04593381)", "stereotactic radiotherapy, oligometastatic ovarian cancer", [
    "Design: prospective multicentre phase II; 135 patients, 249 nodal lesions, 15 institutions, May 2019 to November 2023. Primary endpoint: complete response.",
    "Macchia G, Pezzulla D, et al. Stereotactic Ablative Radiation Therapy for Oligometastatic Ovarian Cancer Lymph Node Disease: The MITO-RT3/RAD Phase II Trial. Int J Radiat Oncol Biol Phys 2025;121(3):693-702." + sp(PL("Stereotactic Ablative Radiation Therapy for Oligometastatic Ovarian Cancer Lymph Node Disease: The MITO-RT3/RAD Phase II Trial", "Macchia", 2025, doi="10.1016/j.ijrobp.2024.09.036")),
    "Outcomes: complete response in 77.9% of lesions (primary endpoint met); objective response 94%. At 12 months: local control 92.7% in lesions with complete response vs 63.1% in the others, PFS 36.6%, overall survival 97.2%, treatment-free interval 52.7%.",
    "Toxicity: mild acute in 17.0%, late in 6.7%, mostly grade 1.",
    "Conclusion: high complete response rate, and a period free of systemic treatment for complete responders.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/j-ijrobp-2024-09-036"), ("Università Cattolica record", "https://publicatt.unicatt.it/handle/10807/326089")], tags=["Single-arm phase II", "Abstract only"])

MITORT3P = E("MITO-RT3/RAD, parenchymal lesions (Italy; NCT04593381)", "stereotactic radiotherapy, oligometastatic ovarian cancer", [
    "Design: same phase II programme; 88 patients, 127 parenchymal lesions. Primary endpoint: complete response.",
    "Macchia G, Pezzulla D, Campitelli M, et al. Treatment of Oligometastatic Parenchymal Lesions in Ovarian Cancer With Stereotactic Ablative Radiation Therapy: A Multicenter Prospective Phase 2 Trial (MITO RT3/RAD). Int J Radiat Oncol Biol Phys 2025;123(1):228-237." + sp(PL("Treatment of Oligometastatic Parenchymal Lesions in Ovarian Cancer With Stereotactic Ablative Radiation Therapy: A Multicenter Prospective Phase 2 Trial (MITO RT3/RAD)", "Macchia", 2025, doi="10.1016/j.ijrobp.2025.03.032")),
    "Outcomes: complete response in 55.9% of lesions, objective response 85.0%. At 12 months: local control 81.6% (96.3% with and 61.4% without complete response), PFS 34.9%, overall survival 91.5%.",
    "Toxicity: none of grade 3 or higher.",
    "Conclusion: a non-invasive alternative to resection of parenchymal metastases.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/j-ijrobp-2025-03-032"), ("Università Cattolica record", "https://publicatt.unicatt.it/handle/10807/326094")], tags=["Single-arm phase II", "Abstract only"])

MITORT1 = E("MITO-RT1 (Italy)", "SBRT for oligometastatic, persistent or recurrent ovarian cancer", [
    "Macchia G, Lazzari R, Colombo N, et al. A Large, Multicenter, Retrospective Study on Efficacy and Safety of Stereotactic Body Radiotherapy (SBRT) in Oligometastatic Ovarian Cancer (MITO RT1 Study): A Collaboration of MITO, AIRO GYN, and MaNGO Groups. Oncologist 2020;25(2):e311-e320." + sp(PL("A Large, Multicenter, Retrospective Study on Efficacy and Safety of Stereotactic Body Radiotherapy (SBRT) in Oligometastatic Ovarian Cancer (MITO RT1 Study)", "Macchia", 2020, pmid=32043791, doi="10.1634/theoncologist.2019-0309")),
    "Outcomes, median follow-up 22 months: complete response 65.2%, partial 23.8%, stable 7.4% of lesions; 24-month local control 81.9%. Age 60 or less, target volume, nodal disease and biologically effective dose were associated with complete response.",
    "Toxicity: mild in 20.7% of patients; 24-month late toxicity-free survival 95.1%.",
], read=[("PubMed", "https://www.pubmed.gov/32043791/"), ("Università Cattolica record", "https://publicatt.unicatt.it/handle/10807/147789")], tags=["Retrospective series", "Abstract only"])

DURANTE = E("Oligoprogression under PARP inhibitors (Durante 2024)", "stereotactic radiotherapy to progressing lesions while the PARP inhibitor continued, three Italian centres, 2012-2023", [
    "Durante S, Cuccia F, Rigo M, et al. Stereotactic radiotherapy for managing ovarian cancer oligoprogression under poly (ADP-ribose) polymerase inhibitors (PARPi). Int J Gynecol Cancer 2024;34(8):1232-1239." + sp(PL("Stereotactic radiotherapy for managing ovarian cancer oligoprogression under poly (ADP-ribose) polymerase inhibitors (PARPi)", "Durante", 2024, pmid=38821546, doi="10.1136/ijgc-2024-005361")),
    "Outcomes: 46 patients, 89 lesions, median follow-up 25.9 months. Median interval to the next line of systemic therapy 12.4 months (95% CI 8.3-19.5); 30.4% were still on the PARP inhibitor. At 2 years: PFS 10.7%, local failure-free survival 78.1%, overall survival 76.5%.",
    "Toxicity: acute grade 1 gastrointestinal events in 8.7%.",
], read=[("Milano-Bicocca record", "https://boa.unimib.it/handle/10281/503179"), ("Brescia record", "https://iris.unibs.it/handle/11379/598705")], tags=["Retrospective series", "Abstract only"])

IFRT = E("Involved-field radiotherapy, locoregional recurrence (MD Anderson 2013)", "definitive involved-field radiotherapy", [
    "Involved-field radiation therapy for locoregionally recurrent ovarian cancer. Gynecol Oncol 2013;130(2):300-305 (" + a("https://mdanderson.elsevierpure.com/en/publications/involved-field-radiation-therapy-for-locoregionally-recurrent-ova", "record") + ").",
    "Outcomes: 102 patients, median follow-up 37 months. 5-year overall survival 40%, PFS 24%, in-field control 71%; 35% without evidence of disease at a median of 38 months. Clear cell carcinoma (n=8) vs others: 5-year overall survival 88% vs 37%, p=0.05.",
    "Conclusion: durable control, and occasional cure, in carefully selected patients.",
], read=[("MD Anderson record with abstract", "https://mdanderson.elsevierpure.com/en/publications/involved-field-radiation-therapy-for-locoregionally-recurrent-ova")], tags=["Retrospective series", "Abstract only"])

PALL = E("Palliative radiotherapy for recurrent ovarian cancer (Harvard, Jiang 2018)", "symptom response", [
    "Jiang G, Balboni T, Taylor A, Liu J, Lee LJ. Palliative Radiation Therapy for Recurrent Ovarian Cancer: Efficacy and Predictors of Clinical Response. Int J Gynecol Cancer 2018;28(1):43." + sp(PL("Palliative Radiation Therapy for Recurrent Ovarian Cancer: Efficacy and Predictors of Clinical Response", "Jiang", 2018)),
    "Outcomes: 64 patients, 76 courses, 103 indications. Symptom response: bleeding 93%, pain 87% (non-bony 96%, bony 75%), obstruction 62%, other 60%. By histology: endometrioid 95%, serous 82%, clear cell 60%.",
], read=[("Int J Gynecol Cancer", "https://ijgc.bmj.com/content/28/1/43")], tags=["Retrospective series"])

PALLSR = E("Palliative pelvic radiotherapy in gynaecological cancers (Anghel 2024)", "systematic review without meta-analysis", [
    "Anghel B, Georgescu MT, Serboiu CS, et al. Optimizing Palliative Pelvic Radiotherapy in Gynecological Cancers: A Systematic Review and Analysis. Diagnostics 2024;14(5):547." + sp(PL("Optimizing Palliative Pelvic Radiotherapy in Gynecological Cancers: A Systematic Review and Analysis", "Anghel", 2024, doi="10.3390/diagnostics14050547")),
    "Outcomes: 31 mostly retrospective studies, 1,365 patients, six of the tabulated studies in ovarian cancer; bleeding control 45-100% and pain relief 0-83% across studies. See " + wiki("Palliation", "Palliation") + " for the general evidence.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10930860/")], tags=["No randomised trials included"])

SABRROC = E("Ongoing: SABR-ROC (KGOG 3064 / KROG 2204, Korea; NCT05444270)", "standard salvage therapy with vs without stereotactic ablative radiotherapy, recurrent ovarian cancer", [
    "Design: randomised phase III, 1:2 (standard : SABR), up to 10 lesions of 5 cm or less; 16-45 Gy in 1-10 fractions. Primary endpoint: overall survival. The protocol planned 270 patients; the target in the 2025 and 2026 congress updates is 180.",
    "Kim YB, Byun HK, Wee CW, et al. Study protocol for prospective multi-institutional phase III trial of standard of care therapy with or without stereotactic ablative radiation therapy for recurrent ovarian cancer (SABR-ROC). BMC Cancer 2023;23:1014." + sp(PL("Study protocol for prospective multi-institutional phase III trial of standard of care therapy with or without stereotactic ablative radiation therapy for recurrent ovarian cancer (SABR-ROC)", "Kim", 2023, pmid=37864152, doi="10.1186/s12885-023-11407-y")),
    "Status at ASTRO, September 2026: accrual complete (n=180), survival follow-up continuing, no efficacy results.",
    "Also open: SOPRANO (UK; ISRCTN13282459, NCT05990192), a non-randomised phase II of SBRT alone or followed by niraparib for oligometastases or oligoprogression after a PARP inhibitor; target 42, recruiting in November 2026.",
], read=[("Protocol, PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10588104/"), ("ASTRO 2026 abstract", "https://amportal.astro.org/sessions/pqa-06-22881/updates-on-prospective-phase-iii-trial-of-standard-of-care-therapy-with-without-stereotactic-113604"), ("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/701322381/483/"), ("ISRCTN", "https://www.isrctn.com/ISRCTN13282459")], tags=["No results yet"])

IFRT2 = E("Involved-field radiotherapy, comparative cohort (Yonsei, Korea; Lee 2023)", "recurrent ovarian cancer treated with vs without involved-field radiotherapy, 45 Gy or more (2 Gy equivalent)", [
    "Lee BM, Lee SJ, Kim N, Byun HK, Kim YB. Radiotherapy in recurrent ovarian cancer: updated results of involved-field radiation therapy. Int J Gynecol Cancer 2023;33(7):1106-1111." + sp(PL("Radiotherapy in recurrent ovarian cancer: updated results of involved-field radiation therapy", "Lee", 2023, doi="10.1136/ijgc-2022-004200")),
    "Outcomes: 495 patients (186 with, 309 without). 3-year overall survival 69.3% vs 44.8%, a difference that remained after propensity matching (HR not in the abstract). Radiotherapy was not randomised, so selection is likely.",
    "Patients with at least four of five features were called favourable: good performance status, no ascites, normal CA-125, platinum-sensitive tumour, nodal recurrence.",
], read=[("Int J Gynecol Cancer", "https://ijgc.bmj.com/content/early/2023/05/22/ijgc-2022-004200.full.pdf"), ("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/ijgc-2022-004200")], tags=["Retrospective series", "Abstract only"])

SORBE = E("Swedish-Norwegian trial (Sorbe 2003): note on the entry below", "which patients the progression-free survival figures refer to", [
    "The 5-year PFS of 56% (radiotherapy), 36% (chemotherapy) and 35% (no further treatment), p=0.032, applies to the patients in pathological complete remission at second look, not to all 172 randomised; their 5-year overall survival with radiotherapy was 69%. An earlier report of the same subgroup (Sorbe 1999, 32, 32 and 34 patients in the SBU table) gave overall survival of 70%, 53% and 64%.",
    "With microscopic residual disease there was no significant difference between radiotherapy and chemotherapy. Severe late bowel reactions 10%.",
], read=[("Int J Gynecol Cancer 2003, abstract", "https://ijgc.bmj.com/content/13/3/278.full.pdf"), SBU], tags=["Abstract only"])

# ====================================================== granulosa cell and sex cord-stromal tumours

ALIENOR = E("ALIENOR / ENGOT-ov7 (international; NCT01770301)", "weekly paclitaxel vs weekly paclitaxel plus bevacizumab, sex cord-stromal tumour relapsed after platinum", [
    "Design: open-label randomised phase II, 60 patients (32 vs 28). Primary endpoint: 6-month progression-free rate.",
    "Ray-Coquard I, et al. Effect of Weekly Paclitaxel With or Without Bevacizumab on Progression-Free Rate Among Patients With Relapsed Ovarian Sex Cord-Stromal Tumors: The ALIENOR/ENGOT-ov7 Randomized Clinical Trial. JAMA Oncol 2020;6(12):1923-1930." + sp(PL("Effect of Weekly Paclitaxel With or Without Bevacizumab on Progression-Free Rate Among Patients With Relapsed Ovarian Sex Cord-Stromal Tumors: The ALIENOR/ENGOT-ov7 Randomized Clinical Trial", "Ray-Coquard", 2020, pmid=33030515)),
    ("Outcomes (paclitaxel vs combination), median follow-up 38.9 months:", [
        "6-month progression-free rate 71% (95% credible interval 55-84) vs 72% (55-87); probability that the combination is superior 57%, below the preset threshold.",
        "Median PFS 14.7 vs 14.9 months; objective response 25% (12-43) vs 44% (26-65)."]),
    "Conclusion: bevacizumab raised the response rate but not clinical benefit; weekly paclitaxel is an option after platinum.",
], read=[("PubMed", "https://www.pubmed.gov/33030515/"), ("ASCO Post", "https://ascopost.com/news/october-2020/addition-of-bevacizumab-to-paclitaxel-in-relapsed-ovarian-sex-cord-stromal-tumors/")], tags=["Randomised phase II", "Abstract only"])

GOG264 = E("NRG/GOG 264 (USA; NCT01042522)", "paclitaxel-carboplatin (PC) vs bleomycin-etoposide-cisplatin (BEP), newly diagnosed or recurrent chemotherapy-naive sex cord-stromal tumour", [
    "Design: randomised phase II, non-inferiority, 63 patients (31 vs 32); closed early for futility at the interim analysis.",
    "Brown J, Miller A, Holman LL, et al. Results of a randomized phase II trial of paclitaxel and carboplatin versus bleomycin, etoposide and cisplatin for newly diagnosed and recurrent chemonaive stromal ovarian tumors: An NRG Oncology/Gynecologic Oncology Group study. Gynecol Oncol 2024;190:283-290." + sp(PL("Results of a randomized phase II trial of paclitaxel and carboplatin versus bleomycin, etoposide and cisplatin for newly diagnosed and recurrent chemonaive stromal ovarian tumors: An NRG Oncology/Gynecologic Oncology Group study", "Brown", 2024, pmid=39265466, doi="10.1016/j.ygyno.2024.09.002")),
    "Outcomes (PC vs BEP): PFS HR 1.11 (95% CI 0.57-2.13), non-inferiority not shown; median PFS 27.7 vs 19.7 months.",
    "Toxicity: grade 3 or higher 77% vs 90%.",
    "Conclusion: non-inferiority of paclitaxel-carboplatin not demonstrated; the authors consider both regimens options.",
], read=[("MSK Synapse, abstract", "https://synapse.mskcc.org/synapse/works/219119")], tags=["Randomised phase II", "Abstract only"])

GOG115 = E("GOG 115 (USA; Homesley 1999)", "BEP x4, granulosa cell and other stromal tumours", [
    "Design: single arm; 75 entered, 18 excluded.",
    "Homesley HD, Bundy BN, Hurteau JA, Roth LM. Bleomycin, etoposide, and cisplatin combination therapy of ovarian granulosa cell tumors and other stromal malignancies: A Gynecologic Oncology Group study. Gynecol Oncol 1999;72(2):131-137." + sp(PL("Bleomycin, etoposide, and cisplatin combination therapy of ovarian granulosa cell tumors and other stromal malignancies: A Gynecologic Oncology Group study", "Homesley", 1999, pmid=10021290)),
    "Outcomes: 37% (14 of 38) had a negative second-look laparotomy; 6 complete responders, median duration 24.4 months.",
    "Toxicity: two early bleomycin-related deaths, after which the bleomycin schedule was changed; grade 4 myelotoxicity 61%.",
], read=[("theMednet, abstract", "https://www.themednet.org/publications/bleomycin-etoposide-and-cisplatin-combination-therapy-of-ovarian-granulosa-cell-tumors-and-other-stromal-malignancies-a-gynecologic-oncology-group-study")], tags=["Single-arm phase II", "Abstract only"])

PARAGON = E("PARAGON / ANZGOG 0903 (Australia, New Zealand, UK)", "anastrozole 1 mg daily, recurrent or metastatic hormone receptor-positive granulosa cell or sex cord-stromal tumour", [
    "Design: phase II, 41 patients (38 evaluable at 12 weeks).",
    "Banerjee SN, Tang M, O'Connell RL, et al. A phase 2 study of anastrozole in patients with oestrogen receptor and/or progesterone receptor positive recurrent/metastatic granulosa cell tumours/sex-cord stromal tumours of the ovary: The PARAGON/ANZGOG 0903 trial. Gynecol Oncol 2021;163(1):72-78." + sp(PL("A phase 2 study of anastrozole in patients with oestrogen receptor and/or progesterone receptor positive recurrent/metastatic granulosa cell tumours/sex-cord stromal tumours of the ovary: The PARAGON/ANZGOG 0903 trial", "Banerjee", 2021, pmid=34412908)),
    "Outcomes: clinical benefit 78.9% at 12 weeks, mostly stable disease (76.3%); partial response 1 of 38 at 12 weeks and 10.5% (95% CI 4.2-24.1) overall; median PFS 8.6 months (5.5-13.5).",
    "Conclusion: response rate far below the more than 70% in retrospective reports, such as the van Meurs review below.",
], read=[("PubMed", "https://www.pubmed.gov/34412908/"), ("Library record", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2563426220")], tags=["Single-arm phase II", "Abstract only"])

VANMEURS = E("Hormone therapy (van Meurs 2014, systematic review)", "advanced or recurrent granulosa cell tumour", [
    "van Meurs HS, van Lonkhuijzen LRCW, Limpens J, et al. Hormone therapy in ovarian granulosa cell tumors: a systematic review. Gynecol Oncol 2014;134(1):196-205." + sp(PL("Hormone therapy in ovarian granulosa cell tumors: a systematic review", "van Meurs", 2014, pmid=24713548)),
    "Outcomes: 19 studies with only 31 patients; pooled objective response 71.0% (95% CI 52-85); aromatase inhibitors 9 of 9 treatments, tamoxifen 0 of 3; median PFS 18 months. Study quality poor per the authors, and publication bias is likely given the PARAGON result.",
], read=[("PubMed", "https://www.pubmed.gov/24713548/")], tags=["No randomised trials included", "Abstract only"])

ZHUANG = E("Adjuvant chemotherapy, all stages (Zhuang 2023, meta-analysis)", "chemotherapy vs none after surgery, adult granulosa cell tumour", [
    "Design: 33 studies, 5,641 patients (1,674 with chemotherapy), retrospective.",
    "Zhuang Y, Yang H. The Prognostic Significance of Adjuvant Chemotherapy in Adult Ovarian Granulosa Cell Tumors: A Systematic Review and Meta-analysis. Cancer Control 2023;30." + sp(PL("The Prognostic Significance of Adjuvant Chemotherapy in Adult Ovarian Granulosa Cell Tumors: A Systematic Review and Meta-analysis", "Zhuang", 2023, doi="10.1177/10732748231215165")),
    "Outcomes (odds ratios as printed): recurrence or progression 1.67 (95% CI 1.01-2.78), p=0.05; 5-year overall survival 0.86 (0.70-1.04), p=0.12; 5-year disease-free survival 2.90 (1.19-7.08), p=0.02 (the abstract does not define the direction of this last ratio).",
    "Conclusion: patients might not benefit from adjuvant chemotherapy; confounding by indication is likely.",
], read=[("DOAJ record with abstract", "https://doaj.org/article/e68f3887bf5e44538bbcc535bc1d3d61")], tags=["No randomised trials included", "Abstract only"])

ZHANG = E("Adjuvant chemotherapy, stage IC (Zhang 2025, meta-analysis)", "chemotherapy vs observation after surgery", [
    "Design: 12 studies, 695 patients (255 vs 440).",
    "Zhang T, Yang J, et al. Role of adjuvant chemotherapy in stage IC ovarian granulosa cell tumors: a systematic review and meta-analysis. J Gynecol Oncol 2025;36:e100." + sp(PL("Role of adjuvant chemotherapy in stage IC ovarian granulosa cell tumors: a systematic review and meta-analysis", "Zhang", 2025)),
    "Outcomes: recurrence OR 1.32 (95% CI 0.67-2.58), p=0.424; mortality OR 0.83 (0.44-1.57), p=0.560. Overall recurrence 18.7%, mortality 7.6%.",
    "Conclusion: no additional benefit from adjuvant chemotherapy.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/jgo-2025-36-e100")], tags=["No randomised trials included", "Abstract only"])

SEERGCT = E("SEER, operable granulosa cell tumour (Oseledchyk 2018)", "adjuvant chemotherapy vs none", [
    "Oseledchyk A, Gennarelli RL, Leitao MM, et al. Adjuvant chemotherapy in patients with operable granulosa cell tumors of the ovary: a surveillance, epidemiology, and end results cohort study. Cancer Med 2018;7(6):2280-2287." + sp(PL("Adjuvant chemotherapy in patients with operable granulosa cell tumors of the ovary: a surveillance, epidemiology, and end results cohort study", "Oseledchyk", 2018, doi="10.1002/cam4.1447")),
    "Outcomes: 739 patients, 176 with chemotherapy. 5-year disease-specific survival with vs without: stage IC 97% vs 94% (p=0.49), stage II 89% vs 83% (p=0.56), stage III 73% vs 93% (p=0.18). Only 13 patients had adjuvant radiotherapy and they were excluded.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6010870")], tags=["Registry analysis"])

RTGCT = E("Princess Margaret, Toronto (Hauspy 2011)", "adjuvant radiotherapy vs none, patients treated 1961-2006", [
    "Hauspy J, Beiner ME, Harley I, et al. Role of adjuvant radiotherapy in granulosa cell tumors of the ovary. Int J Radiat Oncol Biol Phys 2011;79(3):770-774." + sp(a("https://doi.org/10.1016/j.ijrobp.2009.12.005", "doi:10.1016/j.ijrobp.2009.12.005")),
    "Outcomes: 103 patients, 31 with adjuvant radiotherapy, mean follow-up 100 months. Median disease-free survival 251 months with and 112 months without radiotherapy, p=0.02; still significant on multivariate analysis, p=0.004. 44 patients were lost to follow-up.",
    "This is the largest radiotherapy series found; no randomised trial or meta-analysis of radiotherapy exists. For measurable disease, a 2021 case report (" + a("https://doi.org/10.7759/cureus.13154", "Singh, Cureus 2021") + ") describes 92-96% shrinkage of three peritoneal recurrences after 36-46 Gy.",
], read=[("OSTI record with abstract", "https://www.osti.gov/biblio/21491632-role-adjuvant-radiotherapy-granulosa-cell-tumors-ovary"), ("Case report, PMC", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7935227/")], tags=["Retrospective series", "Abstract only"])

FOXL2 = E("FOXL2 (Shah 2009)", "a single recurrent somatic mutation, 402C to G, in adult granulosa cell tumour", [
    "Shah SP, Köbel M, Senz J, et al. Mutation of FOXL2 in granulosa-cell tumors of the ovary. N Engl J Med 2009;360(26):2719-2729." + sp(PL("Mutation of FOXL2 in granulosa-cell tumors of the ovary", "Shah", 2009, doi="10.1056/NEJMoa0902542")),
    "Found in 86 of 89 adult-type tumours (97%), 1 of 10 juvenile-type (10%) and 3 of 14 thecomas (21%); absent in 49 other sex cord-stromal tumours and 329 unrelated ovarian or breast tumours.",
    "Correction: the line above on this page that there is no association with known mutations holds for inherited BRCA1/BRCA2 mutations, but not for this somatic mutation, which now supports the diagnosis.",
], read=[("Cancer Research UK Cambridge Institute record", "https://www.cruk.cam.ac.uk/publications/mutation-of-foxl2-in-granulosacell-tumors-of-the-ovary/")], tags=["Abstract only"])

# ====================================================== screening and prevention

UKCTOCS = E("UKCTOCS, long-term follow-up (UK; Menon 2021)", "annual multimodal screening (CA-125 algorithm, second-line ultrasound) vs annual transvaginal ultrasound vs no screening, postmenopausal women", [
    "Design: randomised 1:1:2, 202,638 women; analysed 50,625, 50,623 and 101,314.",
    "Menon U, Gentry-Maharaj A, Burnell M, et al. Ovarian cancer population screening and mortality after long-term follow-up in the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS): a randomised controlled trial. Lancet 2021;397(10290):2182-2193." + sp(PL("Ovarian cancer population screening and mortality after long-term follow-up in the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS): a randomised controlled trial", "Menon", 2021, pmid=33991479, doi="10.1016/S0140-6736(21)00731-5")),
    ("Outcomes, median follow-up 16.3 years:", [
        "Deaths from ovarian or tubal cancer 296, 291 and 619. Multimodal vs none HR 0.96 (95% CI 0.83-1.10), ultrasound vs none 0.94 (0.82-1.08); primary analysis p=0.58 and p=0.36.",
        "Multimodal screening: stage I incidence 47.2% higher (19.7-81.1), stage IV 24.5% lower (-41.8 to -2.0). Ultrasound: no change in stage."]),
    "Conclusion: the stage shift did not save lives; general population screening cannot be recommended.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8192829")])

PLCO = E("PLCO, extended mortality results (USA; Pinsky 2016)", "CA-125 and transvaginal ultrasound vs usual care; mortality follow-up of the trial listed below", [
    "Pinsky PF, Yu K, Kramer BS, et al. Extended mortality results for ovarian cancer screening in the PLCO trial with median 15 years follow-up. Gynecol Oncol 2016;143(2):270-275." + sp(PL("Extended mortality results for ovarian cancer screening in the PLCO trial with median 15years follow-up", "Pinsky", 2016, pmid=27615399, doi="10.1016/j.ygyno.2016.08.334")),
    "Outcomes (39,105 vs 39,111 women), median follow-up 14.7 years: 187 vs 176 ovarian cancer deaths, risk ratio 1.06 (95% CI 0.87-1.30); all-cause mortality 1.01 (0.97-1.05).",
    "Harm: 3.17% of screened women had surgery for a false-positive result, with major complications in 15.1% of these operations (USPSTF review).",
    "Conclusion: no mortality benefit.",
], read=[("NCI CDAS record", "https://cdas.cancer.gov/publications/535"), ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/27615399/"), ("USPSTF evidence summary", "https://uspstf.ahrq.gov/uspstf/index.php/document/evidence-summary/ovarian-cancer-screening")], tags=["Abstract only"])

SHIZ = E("Shizuoka trial (Japan, 2008)", "annual pelvic ultrasound and CA-125 vs no screening, asymptomatic postmenopausal women", [
    "Design: randomised 1985-1999; 41,688 vs 40,799 women (40,779 elsewhere in the abstract); mean follow-up 9.2 years.",
    "Kobayashi H, Yamada Y, Sado T, et al. A randomized study of screening for ovarian cancer: a multicenter study in Japan. Int J Gynecol Cancer 2008;18(3):414-420." + sp(PL("A randomized study of screening for ovarian cancer: a multicenter study in Japan", "Kobayashi", 2008, doi="10.1111/j.1525-1438.2007.01035.x")),
    "Outcomes: 27 cancers found by screening and 8 outside it, vs 32 in the control group; stage I 63% vs 38%, p=0.2285. Mortality not reported.",
], read=[("Epistemonikos record with abstract", "https://www.epistemonikos.org/fr/documents/cc4678246dac26d2321098e3e018bbd250ac13a0")], tags=["Abstract only"])

USPSTF = E("USPSTF evidence review (Henderson 2018)", "ovarian cancer screening in average-risk women", [
    "Design: four randomised trials, 293,587 women; not pooled. No trial showed a significant difference in ovarian cancer mortality.",
    "Henderson JT, Webber EM, Sawaya GF. Ovarian Cancer: Screening. Evidence Summary. US Preventive Services Task Force, 13 February 2018 (first published in JAMA).",
    "Recommendation (13 February 2018): against screening asymptomatic women, grade D. The page read in December 2026 shows no later version.",
], read=[("USPSTF evidence summary", "https://uspstf.ahrq.gov/uspstf/index.php/document/evidence-summary/ovarian-cancer-screening"), ("USPSTF recommendation", "https://uspstf.ahrq.gov/uspstf/index.php/recommendation/ovarian-cancer-screening")])

UKFOCSS = E("UKFOCSS phase II (UK; Rosenthal 2017)", "screening with a CA-125 algorithm (ROCA), women at high familial risk who had not had risk-reducing surgery", [
    "Design: prospective single arm, 4,348 women, 13,728 women-years, median follow-up 4.8 years.",
    "Rosenthal AN, Fraser LSM, Philpott S, et al. Evidence of Stage Shift in Women Diagnosed With Ovarian Cancer During Phase II of the United Kingdom Familial Ovarian Cancer Screening Study. J Clin Oncol 2017;35(13):1411-1420." + sp(PL("Evidence of Stage Shift in Women Diagnosed With Ovarian Cancer During Phase II of the United Kingdom Familial Ovarian Cancer Screening Study", "Rosenthal", 2017, pmid=28240969, doi="10.1200/JCO.2016.69.9330")),
    "Outcomes: stage IIIB-IV in 7 of 19 cancers (36.8%) diagnosed within a year of screening vs 17 of 18 (94.4%) diagnosed more than a year after it ended; modelled sensitivity 94.7%, positive predictive value 10.8%.",
    "Conclusion: an option for women who defer or decline surgery; effect on survival unknown.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5455461")], tags=["Prospective single-arm"])

OCS = E("Oral contraceptives (Collaborative Group 2008)", "individual-data reanalysis of 45 studies in 21 countries", [
    "Collaborative Group on Epidemiological Studies of Ovarian Cancer. Ovarian cancer and oral contraceptives: collaborative reanalysis of data from 45 epidemiological studies including 23,257 women with ovarian cancer and 87,303 controls. Lancet 2008;371(9609):303-314." + sp(a("https://doi.org/10.1016/S0140-6736(08)60167-1", "doi:10.1016/S0140-6736(08)60167-1") + ", " + a("https://pubmed.ncbi.nlm.nih.gov/18294997/", "PubMed")),
    "Outcomes: the longer the use, the lower the risk; per 5 years of use, risk fell by about 29% when use had stopped less than 10 years before, 19% at 10-19 years and 15% at 20-29 years. Ten years of use lowered incidence before age 75 from 1.2 to 0.8 per 100 women, and mortality from 0.7 to 0.5. Little effect on mucinous tumours.",
], read=[("Lund University record with abstract", "https://lup.lub.lu.se/record/1144004")], tags=["Pooled observational data", "Abstract only"])

RRSO = E("Risk-reducing salpingo-oophorectomy (Cochrane review, Eleje 2018)", "surgery vs no surgery, BRCA1 or BRCA2 mutation carriers", [
    "Design: 10 cohort studies, 8,087 women; no randomised trials.",
    "Eleje GU, Eke AC, Ezebialu IU, et al. Risk-reducing bilateral salpingo-oophorectomy in women with BRCA1 or BRCA2 mutations. Cochrane Database Syst Rev 2018;8:CD012464." + sp(PL("Risk-reducing bilateral salpingo-oophorectomy in women with BRCA1 or BRCA2 mutations", "Eleje", 2018, doi="10.1002/14651858.CD012464.pub2")),
    "Outcomes: death from any cause HR 0.32 (95% CI 0.19-0.54); death from high-grade serous cancer 0.06 (0.02-0.17); death from breast cancer 0.58 (0.39-0.88). Certainty of evidence very low for all three.",
], read=[("Cochrane summary", "https://www.cochrane.org/evidence/CD012464_risk-reducing-surgical-removal-fallopian-tubes-and-ovaries-women-mutations-brca1-or-brca2-genes")], tags=["No randomised trials included"])

TUBA = E("TUBA (Netherlands; Steenbeek 2021)", "risk-reducing salpingectomy with delayed oophorectomy vs salpingo-oophorectomy, BRCA1/2 carriers", [
    "Design: non-randomised controlled trial; 577 enrolled (394 and 154 analysed).",
    "Steenbeek, et al. Association of Salpingectomy With Delayed Oophorectomy Versus Salpingo-oophorectomy With Quality of Life in BRCA1/2 Pathogenic Variant Carriers: A Nonrandomized Controlled Trial. JAMA Oncol 2021;7(8):1203-1212." + sp(PL("Association of Salpingectomy With Delayed Oophorectomy Versus Salpingo-oophorectomy With Quality of Life in BRCA1/2 Pathogenic Variant Carriers: A Nonrandomized Controlled Trial", "Steenbeek", 2021, pmid=34081085, doi="10.1001/jamaoncol.2021.1590")),
    "Outcomes: menopausal complaints (Greene scale) rose more after salpingo-oophorectomy, by 6.7 points (95% CI 5.0-8.4) without and 3.6 points (2.3-4.8) with hormone replacement, both p less than 0.001.",
    "The US WISP trial (non-randomised, 2026) also found worse sexual function after salpingo-oophorectomy at 6 and 12 months, no longer significant at 24 months; read in an " + a("https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2851287", "invited commentary") + ".",
    "Cancer safety of delaying oophorectomy is not established. Ongoing: TUBA-WISP II, and SOROCk (NRG-CC008, NCT04251052), a non-randomised non-inferiority trial in BRCA1 carriers, target 2,262, listed as open to accrual (page updated March 2026).",
], read=[("PubMed", "https://pubmed.ncbi.nlm.nih.gov/34081085/"), ("NRG Oncology, SOROCk", "https://nrgoncology.org/Clinical-Trials/Protocol/nrg-cc008"), ("TUBA-WISP II protocol", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10314019/")], tags=["Non-randomised trial", "Abstract only"])

TANG = E("Salpingectomy in the general population (Tang 2025, meta-analysis)", "ovarian cancer after salpingectomy vs none", [
    "Design: six observational studies (one cohort, five case-control), 5,747,056 women.",
    "Tang Y, Liu R, et al. Prophylactic salpingectomy as a preventative strategy for ovarian cancer in the general population: a systematic review and meta-analysis. J Gynecol Oncol 2025;36:e8." + sp(PL("Prophylactic salpingectomy as a preventative strategy for ovarian cancer in the general population: a systematic review and meta-analysis", "Tang", 2025)),
    "Outcomes: any salpingectomy OR 0.63 (95% CI 0.45-0.89), p=0.007; bilateral 0.48 (0.33-0.69), p less than 0.001; unilateral 0.82 (0.64-1.06), p=0.12.",
], read=[("OCRA Research Exchange, abstract", "https://researchexchange.ocrahope.org/papers/jgo-2025-36-e8")], tags=["No randomised trials included", "Abstract only"])

HANLEY = E("British Columbia, opportunistic salpingectomy (Hanley 2022; update 2026)", "salpingectomy at hysterectomy or instead of tubal ligation vs hysterectomy alone or tubal ligation", [
    "Hanley GE, Pearce CL, Talhouk A, et al. Outcomes From Opportunistic Salpingectomy for Ovarian Cancer Prevention. JAMA Netw Open 2022;5(2):e2147343." + sp(PL("Outcomes From Opportunistic Salpingectomy for Ovarian Cancer Prevention", "Hanley", 2022, doi="10.1001/jamanetworkopen.2021.47343")),
    "2022: 25,889 with and 32,080 without salpingectomy; no serous ovarian cancers in the salpingectomy group against 5.27 expected (95% CI 1.78-19.29).",
    "2026: Sowamber R, Mei AJ, Kaur P, et al. Serous Ovarian Cancer Following Opportunistic Bilateral Salpingectomy, JAMA Netw Open 2026;9(2):e2557267 (" + a("https://doi.org/10.1001/jamanetworkopen.2025.57267", "doi:10.1001/jamanetworkopen.2025.57267") + "): more than 85,000 people, serous ovarian cancer 78% less likely after salpingectomy (news release; confidence interval not read there). Few events, and not randomised.",
], read=[("PMC full text (2022)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8829665/"), ("EurekAlert (2026)", "https://www.eurekalert.org/news-releases/1114874")], tags=["Retrospective cohort"])

SALSTER = E("SALSTER and HOPPSA (Sweden)", "register-based randomised trials of opportunistic salpingectomy", [
    "SALSTER (2024): laparoscopic salpingectomy (473) vs tubal occlusion (499) for sterilisation, non-inferiority. Complications within 8 weeks 8.1% vs 6.2%, judged acceptable; mean operating time 45 vs 29 minutes. Lancet Reg Health Eur 2024 (University of Gothenburg news release read).",
    "HOPPSA (NCT03045965): hysterectomy with vs without salpingectomy, 4,400 women planned; primary endpoint complications at 8 weeks. Listed as active, not recruiting; no results found (December 2026).",
], read=[("University of Gothenburg", "https://www.gu.se/index%2Ephp/en/news/fallopian-tubes-can-be-safely-removed-during-sterilization"), ("HOPPSA protocol", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6321720/"), ("HOPPSA trial listing", "https://ctv.veeva.com/study/hysterectomy-and-opportunistic-salpingectomy")])

# ====================================================== guidelines

ESMO23 = "https://doi.org/10.1016/j.annonc.2023.07.011"
GUIDE_SECTIONS = [
    G("top", "Radiotherapy in the current ovarian cancer guidelines (NeoRO summary, December 2026)", [
        ("ESGO-ESMO-ESP 2024:", "for oligometastatic recurrence, surgery, radiotherapy to the involved field and thermal ablation should be weighed by the multidisciplinary team; the only mention of radiotherapy in the pocket version. Adjuvant radiotherapy is not mentioned.", "grade not legible in the text read"),
        ("JSGO 2020:", "unresectable recurrence: radiotherapy suggested for pain relief or haemostasis, and for brain metastases. Sex cord-stromal tumour: suggested for a localised residual lesion, after surgery and at recurrence.", "Grade 2; evidence B (B and C for sex cord-stromal)"),
        ("FIGO 2021:", "recurrent ovarian cancer: radiotherapy or surgery in selected patients. Granulosa cell tumour: no evidence that adjuvant radiotherapy or chemotherapy improves on surgery alone.", ""),
        ("ASCO 2026 (recurrence):", "covers systemic treatment only; no radiotherapy recommendation in the text read.", ""),
        ("Not read:", "the radiotherapy sections of ESMO 2023, BGCS 2024 and NCCN.", ""),
    ], "Sources and links in the boxes below. The trials are on the " + wiki("Ovary/Epithelial_ovarian", "epithelial ovarian cancer page") + "."),
    G("top", "ESGO-ESMO-ESP 2024 consensus (follows the ESMO-ESGO 2019 consensus)", [
        ("Genetic testing:", "BRCA mutation testing (germline and/or tumour) at diagnosis.", ""),
        ("Early stage:", "surgical staging; fertility-sparing unilateral salpingo-oophorectomy with staging in selected patients. Chemotherapy may be omitted in adequately staged IA-IB clear cell carcinoma and could be considered in stage II low-grade serous carcinoma.", ""),
        ("Advanced stage:", "primary cytoreductive surgery preferred; neoadjuvant chemotherapy with interval surgery is a valid alternative. No consensus on HIPEC.", ""),
        ("Maintenance:", "PARP inhibitor maintenance after first-line treatment; olaparib and rucaparib for 2 years.", ""),
        ("Recurrence:", "cytoreductive surgery considered at a first relapse more than 6 months after first-line treatment; oligometastatic recurrence: surgery, radiotherapy or thermal ablation after multidisciplinary discussion.", ""),
    ], "Ledermann JA, Matias-Guiu X, Amant F, et al. ESGO-ESMO-ESP consensus conference recommendations on ovarian cancer: pathology and molecular biology and early, advanced and recurrent disease. Ann Oncol 2024;35(3):248-266. " + PL("ESGO-ESMO-ESP consensus conference recommendations on ovarian cancer: pathology and molecular biology and early, advanced and recurrent disease", "Ledermann", 2024, pmid=38307807, doi="10.1016/j.annonc.2023.11.015")
      + ". Read at: " + a("https://www.esgo.org/media/2025/08/Pocket-Guidelines_Ovarian-cancer-consensus.pdf", "ESGO pocket guideline") + "; grades are omitted because the column could not be matched to the recommendations in the text read."),
    G("top", "ESMO 2023 guideline and 2026 express update", [
        ("2023:", "the full guideline on newly diagnosed and relapsed epithelial ovarian cancer (diagnosis, treatment, follow-up) could not be opened, so its recommendations are not summarised.", ""),
        ("2026, first line:", "rucaparib added to the PARP inhibitor maintenance options (ATHENA-MONO).", "grade not read"),
        ("2026, recurrence:", "mirvetuximab soravtansine for high folate receptor alpha tumours after 1-3 lines, with a platinum-free interval under 6 months (MIRASOL).", "grade not read"),
    ], "González-Martín A, Harter P, Leary A, et al. Newly diagnosed and relapsed epithelial ovarian cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2023;34(10):833-848. " + PL("Newly diagnosed and relapsed epithelial ovarian cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up", "González-Martín", 2023, pmid=37597580, doi="10.1016/j.annonc.2023.07.011")
      + ". González-Martín A, Ledermann JA. ESMO Clinical Practice Guideline Express Update on the management of epithelial ovarian cancer. ESMO Open 2026. Read at: " + a("https://www.medthority.com/guidelines/ovarian-cancer/esmo-cpg-express-update-on-the-management-of-epithelial-ovarian-cancer/", "Medthority summary") + "; " + a("https://oncodaily.com/opinion/giuseppe-caruso-448810", "OncoDaily") + "."),
    G("top", "ASCO: neoadjuvant chemotherapy (2025) and recurrence (living guideline, 2026)", [
        ("2025, assessment:", "a gynaecological oncologist sees every patient with suspected stage III-IV disease; germline and somatic testing at diagnosis.", ""),
        ("2025, sequence:", "primary cytoreduction if the patient is fit and complete cytoreduction is likely; otherwise neoadjuvant platinum-taxane chemotherapy, interval surgery after no more than four cycles, six cycles in total. HIPEC may be offered at interval surgery in fit stage III patients.", ""),
        ("2026, platinum-sensitive recurrence:", "carboplatin with liposomal doxorubicin [Low; Strong], paclitaxel [Moderate; Strong] or gemcitabine [Moderate; Conditional]; bevacizumab may be added and continued [Moderate; Strong].", ""),
        ("2026, platinum-resistant recurrence:", "mirvetuximab soravtansine if folate receptor alpha positive [High; Strong]; liposomal doxorubicin [High; Strong]; weekly or 3-weekly paclitaxel, or bevacizumab with chemotherapy [Moderate; Strong]; relacorilant with nab-paclitaxel [Moderate; Conditional].", ""),
        ("2026, no recommendation:", "secondary cytoreduction and HIPEC at recurrence (insufficient evidence or agreement).", ""),
    ], "Gaillard S, Lacchetti C, Armstrong DK, et al. Neoadjuvant Chemotherapy for Newly Diagnosed, Advanced Ovarian Cancer: ASCO Guideline Update. J Clin Oncol 2025;43(7):868-891. " + PL("Neoadjuvant Chemotherapy for Newly Diagnosed, Advanced Ovarian Cancer: ASCO Guideline Update", "Gaillard", 2025, doi="10.1200/JCO-24-02589")
      + ". Lesnock JL, Temin S, Bouberhan S, et al. Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0. J Clin Oncol 2026;44(28):2725-2744. " + PL("Systemic Treatment of Ovarian Cancer Recurrence: ASCO Living Guideline, Version 2026.1.0", "Lesnock", 2026, doi="10.1200/JCO-26-01591")
      + ". Grades: [evidence quality; strength]. Read at: " + a("https://researchexchange.ocrahope.org/papers/jco-24-02589", "2025 abstract") + "; " + a("https://ascopubs.org/doi/10.1200/JCO-26-01591", "2026 full text") + "."),
    G("top", "UK: BGCS 2024 and NICE NG241 (2024)", [
        ("BGCS, screening:", "no role for screening women at low or population-level risk.", "Grade A"),
        ("BGCS, prevention:", "counselling on risk-reducing salpingo-oophorectomy for carriers of a high- or moderate-risk gene variant [Grade A]; early salpingectomy with delayed oophorectomy only within research [Grade C].", ""),
        ("BGCS, surgery:", "cytoreduction aims at no macroscopic residual disease [Grade C]; nodal staging of non-bulky nodes is prognostic but has not improved progression-free survival [Grade B]; PET-CT not for routine preoperative staging [Grade C].", ""),
        ("NICE, risk-reducing surgery:", "offered from a lifetime ovarian cancer risk of 5%; not before age 35 for BRCA1, 40 for BRCA2, 45 for RAD51C, RAD51D, BRIP1 or PALB2, and 35 (with hysterectomy) for MLH1, MSH2 or MSH6. Salpingectomy with delayed oophorectomy only in a clinical trial.", ""),
        ("NICE, surveillance:", "only considered for BRCA1 carriers over 35, BRCA2 over 40 and RAD51C, RAD51D, BRIP1 or PALB2 over 45: CA-125 every 4 months with a validated algorithm; it does not lower the risk of getting ovarian cancer.", ""),
    ], "Moss E, Taylor A, Andreou A, et al. British Gynaecological Cancer Society (BGCS) ovarian, tubal and primary peritoneal cancer guidelines: Recommendations for practice update 2024. Eur J Obstet Gynecol Reprod Biol 2024;300:69-123. " + PL("British Gynaecological Cancer Society (BGCS) ovarian, tubal and primary peritoneal cancer guidelines: Recommendations for practice update 2024", "Moss", 2024, pmid=39002401, doi="10.1016/j.ejogrb.2024.06.025")
      + ". NICE NG241, Ovarian cancer: identifying and managing familial and genetic risk, March 2024. Read at: " + a("https://www.sciencedirect.com/science/article/pii/S0301211524003142", "BGCS (first part only)") + "; " + a("https://nice.org.uk/guidance/ng241/chapter/Recommendations", "NICE recommendations") + "."),
    G("top", "FIGO 2021 and 2025, JSGO 2020, ACOG 2026, NCCN", [
        ("FIGO 2025:", "Cancer of the ovary, fallopian tube, and peritoneum: 2025 update (Renz M, Friedlander M, Berek JS); keeps the 2014 staging. Abstract only read.", ""),
        ("JSGO 2020, sex cord-stromal:", "surgery as for epithelial cancer [Grade 1; B]; fertility-sparing surgery suggested in stage I [Grade 2; B]; platinum-based chemotherapy for high-risk or residual disease [Grade 1; B]; follow-up of at least 10 years for granulosa cell tumour [Grade 1; B].", ""),
        ("ACOG 2026:", "bilateral salpingectomy routinely at hysterectomy, and complete bilateral salpingectomy as the preferred tubal sterilisation (trade press summary).", ""),
        ("NCCN:", "link only (free login). The latest published summary found is the Guidelines Insights for Version 3.2024, on PARP inhibitors.", ""),
        ("Old Ontario links on this page:", "the two 2004 screening guidelines (postmenopausal and high-risk women) are marked Archived by Cancer Care Ontario, with no replacement named. The status of the other Ontario links was not read.", ""),
    ], "Berek JS, Renz M, Kehoe S, et al. Cancer of the ovary, fallopian tube, and peritoneum: 2021 update. Int J Gynaecol Obstet 2021;155(Suppl 1):61-85 (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9298325", "PMC") + "; " + PL("Cancer of the ovary, fallopian tube, and peritoneum: 2021 update", "Berek", 2021, pmid=34669199, doi="10.1002/ijgo.13878") + "). FIGO 2025: " + a("https://researchexchange.ocrahope.org/papers/ijgo-70282", "abstract")
      + ". Tokunaga H, Mikami M, Nagase S, et al. J Gynecol Oncol 2021;32(2):e49 (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7930451", "PMC") + "; " + PL("The 2020 Japan Society of Gynecologic Oncology guidelines for the treatment of ovarian cancer, fallopian tube cancer, and primary peritoneal cancer", "Tokunaga", 2021, pmid=33650343, doi="10.3802/jgo.2021.32.e49")
      + "). ACOG: " + a("https://www.contemporaryobgyn.net/view/acog-clinical-update-salpingectomy-hysterectomy-ovarian-cancer-prevention", "Contemporary OB/GYN, August 2026")
      + ". NCCN: Liu J, Berchuck A, Backes FJ, et al. J Natl Compr Canc Netw 2024;22(8):512-519 (" + PL("NCCN Guidelines Insights: Ovarian Cancer/Fallopian Tube Cancer/Primary Peritoneal Cancer, Version 3.2024", "Liu", 2024, doi="10.6004/jnccn.2024.0052") + "). Ontario: " + a("https://www.cancercareontario.ca/en/guidelines-advice/types-of-cancer/2321", "postmenopausal screening") + ", " + a("https://www.cancercareontario.ca/en/guidelines-advice/types-of-cancer/2331", "high-risk screening") + ". Germ cell tumours: " + wiki("Germ_cell/Guidelines", "Germ cell guidelines page") + "."),
]

EOC_GUIDE = G("after:Treatment_Overview", "Current guidelines (the NCCN 2010 table below is out of date)", [
    ("Advanced disease:", "primary cytoreduction if complete resection is likely, otherwise neoadjuvant chemotherapy (ESGO-ESMO-ESP 2024, ASCO 2025); BRCA testing at diagnosis and PARP inhibitor maintenance in selected patients.", ""),
    ("Radiotherapy:", "no guideline read recommends adjuvant whole-abdominal radiotherapy. Involved-field radiotherapy is one option for oligometastatic recurrence (ESGO-ESMO-ESP 2024), and radiotherapy is suggested for pain, bleeding and brain metastases (JSGO 2020).", ""),
], "Details, grades and what could not be read: " + wiki("Ovary/Guidelines", "Ovarian cancer guidelines") + ".")

# ====================================================== staging, overview

FIGO_SRC = a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9298325", "FIGO Cancer Report 2021 (PMC)")
ACS_SRC = a("https://www.cancer.org/cancer/ovarian-cancer/detection-diagnosis-staging/staging.html", "American Cancer Society staging page (AJCC 8th edition, revised August 2025)")
AJCC_SRC = a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC table of current staging systems, 2026")

STAGE_BOX = HTML("after:FIGO_(2014)",
    "<h4>Status in December 2026, AJCC 8th edition and corrections</h4><ul>"
    "<li><b>Still current.</b> FIGO 2014 is kept in the FIGO 2021 and 2025 reports. The AJCC 8th edition (2017, in use since January 2018; chapter 55, ovary, fallopian tube and primary peritoneal carcinoma) follows it; the 2026 AJCC table lists no Version 9 for this site.</li>"
    "<li><b>One system for three sites.</b> It covers ovarian, fallopian tube and peritoneal cancer, not only ovarian and primary peritoneal cancer.</li>"
    "<li><b>Correction, liver and spleen capsule.</b> The text below lists extension to the capsule of the liver or spleen under both IIIB and IIIC. The FIGO table and the AJCC 8th edition summary read name it only under IIIC (T3c); parenchymal deposits are IVB.</li>"
    "<li><b>Nodes.</b> IIIA1 needs cytological or histological proof of nodal metastasis; (i) up to 10 mm, (ii) more than 10 mm.</li>"
    "<li><b>AJCC 8th edition TNM.</b> IA-IC = T1a-T1c N0; IIA-IIB = T2a-T2b N0; IIIA1 = T1 or T2 with N1; IIIB = T3b, any N; IIIC = T3c, any N; IVA = M1a (malignant pleural effusion only); IVB = M1b.</li>"
    f'</ul><p class="src">Read at: {FIGO_SRC}; {ACS_SRC}; {AJCC_SRC}; ' + a("https://researchexchange.ocrahope.org/papers/ijgo-70282", "FIGO 2025 abstract") + ". The AJCC manual itself was not read.</p>")

TUBE_STAGE = HTML("after:Staging",
    "<h4>Fallopian tube cancer no longer has its own staging</h4>"
    "<p>Since FIGO 2014 and the AJCC 8th edition, tubal, ovarian and peritoneal cancer share one staging system; the 7th edition text below is kept for history. "
    "Main differences: stage IC is split into IC1 (surgical spill), IC2 (rupture before surgery or tumour on the surface) and IC3 (malignant cells in ascites or washings); IIC is gone; positive retroperitoneal nodes alone are IIIA1, not IIIC; inguinal nodes are IVB. "
    "See the " + wiki("Ovary/Staging", "ovarian staging page") + f'.</p><p class="src">Read at: {FIGO_SRC}; {ACS_SRC}.</p>')

WHO_BOX = HTML("after:Pathology",
    "<h4>WHO 2020 classification of ovarian carcinoma</h4><p>Five main histotypes, in order of frequency.</p><ul>"
    "<li><b>High-grade serous (tubo-ovarian):</b> mostly arises in the fallopian tube, from serous tubal intraepithelial carcinoma; TP53 mutation in nearly all.</li>"
    "<li><b>Endometrioid:</b> from endometriosis; same four molecular subtypes as endometrial cancer (POLE, MMR-deficient, p53-abnormal, no specific profile).</li>"
    "<li><b>Clear cell:</b> from endometriosis; ARID1A most often altered.</li>"
    "<li><b>Low-grade serous:</b> often with a serous borderline tumour; KRAS, BRAF or NRAS mutations.</li>"
    "<li><b>Mucinous:</b> from benign or borderline mucinous tumours; CDKN2A and KRAS changes early.</li>"
    "<li><b>Changes since 2014:</b> mesonephric-like adenocarcinoma added; seromucinous carcinoma moved into endometrioid; carcinosarcoma classed as a carcinoma; mixed carcinoma reintroduced as rare.</li>"
    "</ul><p>\"Serous cystadenocarcinoma\" below is an older term.</p>"
    '<p class="src">Köbel M, Kang EY. The Evolution of Ovarian Carcinoma Subclassification. Cancers (Basel) 2022;14(2):416. ' + PL("The Evolution of Ovarian Carcinoma Subclassification", "Köbel", 2022, pmid=35053578, doi="10.3390/cancers14020416")
    + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8774015/", "PMC full text") + ".</p>")

GCT_PTR = HTML("after:Germ_cell_tumors",
    "<p><b>Updated evidence:</b> trials and pooled analyses of ovarian germ cell tumours (dysgerminoma, immature teratoma, surveillance in stage I, carboplatin vs cisplatin, salvage chemotherapy) are on the "
    + wiki("Germ_cell", "Germ cell tumours page") + "; the ESMO 2018, ESGO-SIOPE 2020 and MaGIC 2024 recommendations, including the limited role of radiotherapy in dysgerminoma, are on its "
    + wiki("Germ_cell/Guidelines", "Guidelines page") + ".</p>")

# ====================================================== BOXES (extended as entries are added)

BOXES = [
    (EOC, "after:Whole_Abdomen_Irradiation_(WAI)", "Radiotherapy in ovarian cancer: overview (added December 2026)", "", [EINHORN]),
    (EOC, "after:Adjuvant_treatment", "Adjuvant radiotherapy: further randomised trials (added December 2026)",
     "The adjuvant intraperitoneal 32P trials (GICOG, GOG 95 and the 1990 GOG and Ovarian Cancer Study Group trials) are listed with the early-stage chemotherapy trials on this page.", [HRESH, VERGOTE]),
    (EOC, "after:WAI_vs._Pelvic_RT_+_chemo", "Long-term results (added December 2026)", "", [DENT]),
    (EOC, "after:Consolidative_treatment", "Consolidation radiotherapy and radioimmunotherapy: further trials (added December 2026)", "", [SORBE, PICKEL, VARIA, SMART]),
    (EOC, "after:RT_Technique", "Modern adjuvant radiotherapy by histotype, and whole-abdominal IMRT (added December 2026)", "No randomised trial tests adjuvant radiotherapy after platinum-taxane chemotherapy in a specific histotype.", [CCC_MA, ROY, SWEN, PATEL, YU, IMRT02, LDWART]),
    (EOC, "after:RT_Technique", "Oligometastatic, oligoprogressive and recurrent disease: ablative, involved-field and palliative radiotherapy (added December 2026)", "", [SBRT_MA, MITORT3N, MITORT3P, MITORT1, DURANTE, IFRT, IFRT2, PALL, PALLSR, SABRROC]),
    (EOC, "after:BRCA_Mutations", "Risk-reducing surgery: reviews and ovary-sparing trials (added December 2026)", "", [RRSO, TUBA]),
    (EOC, None, "", "", [EOC_GUIDE]),
    (GUI, None, "", "", GUIDE_SECTIONS),
    (STG, None, "", "", [STAGE_BOX]),
    (TUB, None, "", "", [TUBE_STAGE]),
    (TUB, "after:Risk_Factors", "Opportunistic salpingectomy (added December 2026)", "See also " + wiki("Ovary/Epithelial_ovarian", "BRCA mutations and risk-reducing surgery") + ".", [TANG, HANLEY, SALSTER]),
    (OVW, "after:Risk_factors", "Oral contraceptives (added December 2026)", "", [OCS]),
    (OVW, "after:Screening", "Screening trials with mortality results (added December 2026)", "", [UKCTOCS, PLCO, SHIZ, USPSTF, UKFOCSS]),
    (OVW, None, "", "", [WHO_BOX, GCT_PTR]),
    (GCT, "after:Histology", "Molecular diagnosis (added December 2026)", "", [FOXL2]),
    (GCT, "after:Treatment_Overview", "Systemic treatment: trials and meta-analyses (added December 2026)", "No phase III trial exists for this tumour. No meta-analysis of fertility-sparing surgery was read. Guideline statements are on the " + wiki("Ovary/Guidelines", "ovarian guidelines page") + ".", [ZHUANG, ZHANG, SEERGCT, GOG264, GOG115, ALIENOR, PARAGON, VANMEURS]),
    (GCT, "after:Radiation", "Adjuvant radiotherapy (added December 2026)", "", [RTGCT]),
]

NAMES = {EOC: ["SBU overview (Einhorn 2003)", "GOG stage I trial (Hreshchyshyn 1980)", "Norwegian 32P trial (Vergote 1992)", "NCIC CTG 10-year update (Dent 2000)", "Graz trial (Pickel 1999)", "GOG 32P consolidation (Varia 2003)", "SMART", "clear cell carcinoma meta-analysis (2023)", "British Columbia series (Swenerton 2011, Roy 2021)", "SEER analyses (Patel 2016, Yu 2021)", "OVAR-IMRT-02", "GCGS-01 low-dose WART", "SBRT meta-analysis (Maiorano 2025)", "MITO-RT1 and MITO-RT3/RAD", "PARP inhibitor oligoprogression (Durante 2024)", "involved-field and palliative RT series", "SABR-ROC (ongoing)", "Cochrane review of risk-reducing surgery (2018)", "TUBA", "current guidelines summary"],
    GUI: ["ESGO-ESMO-ESP 2024", "ESMO 2023 and 2026 express update", "ASCO 2025 and 2026", "BGCS 2024", "NICE NG241", "FIGO 2021 and 2025", "JSGO 2020", "ACOG 2026", "radiotherapy summary"],
    STG: ["AJCC 8th edition and FIGO 2014 status, with corrections"],
    TUB: ["shared FIGO 2014 staging", "salpingectomy meta-analysis (Tang 2025)", "British Columbia cohort", "SALSTER and HOPPSA"],
    OVW: ["UKCTOCS", "PLCO mortality", "Shizuoka", "USPSTF 2018", "UKFOCSS", "oral contraceptives (2008 reanalysis)", "WHO 2020 types", "germ cell pointer"],
    GCT: ["ALIENOR", "NRG/GOG 264", "GOG 115", "PARAGON", "adjuvant chemotherapy meta-analyses (2023, 2025)", "hormone therapy review", "SEER 2018", "adjuvant RT series", "FOXL2"]}
UNREADABLE = [
    "ESMO 2023 ovarian guideline full text (UCL PDF refused) and ESMO 2026 express update full text (esmoopen.com refused): only summaries read",
    "ESGO-ESMO-ESP 2024: only the ESGO pocket version read; grades could not be matched to recommendations",
    "BGCS 2024: only the first part of the ScienceDirect text loaded; its systemic, recurrence and radiotherapy sections not read",
    "NCCN ovarian guideline: login only; NICE CG122 and ESMO 2018 non-epithelial guideline (sex cord-stromal part) not read",
    "clinicaltrials.gov and several PubMed records: browser check; Shu meta-analysis of salpingectomy (PMID 26773418) rate-limited twice",
    "EORTC review of SBRT in oligometastatic ovarian cancer (Huck 2025): abstract cut off, not used",
    "MITO-RT2: no publication under this name found",
    "HRs of the 2023 involved-field RT cohort and the CI of the 2026 British Columbia salpingectomy update: not in the primary text read",
]
NO_RESULTS = ["SABR-ROC (KGOG 3064/KROG 2204, NCT05444270): salvage therapy with vs without SABR in recurrent ovarian cancer; accrual complete (180), no results (ASTRO 2026 abstract)", "SOPRANO (ISRCTN13282459): non-randomised phase II, SBRT with or without niraparib, recruiting (ISRCTN)",
    "HOPPSA (NCT03045965): hysterectomy with vs without salpingectomy, active not recruiting, no results (trial listing)",
    "SOROCk (NRG-CC008, NCT04251052): non-randomised, salpingectomy with delayed oophorectomy in BRCA1 carriers, open to accrual (NRG page)"]
ERRORS = [
    "Ovary/Staging, FIGO 2014: extension to the liver or spleen capsule is listed under IIIB as well as IIIC; FIGO table and AJCC 8 summary give it only under IIIC (Berek 2021, PMC9298325; ACS)",
    "Ovary/Staging: says FIGO 2014 also includes primary peritoneal carcinoma but omits fallopian tube cancer (Berek 2021)",
    "Ovary/Epithelial_ovarian, Swedish-Norwegian trial (Sorbe 2003): PFS 56/36/35% is given as if for all 172 patients; it applies to those in pathological complete remission (abstract, ijgc.bmj.com/content/13/3/278)",
    "Ovary/Epithelial_ovarian, Treatment Overview: NCCN 2010 table out of date",
    "Ovary/Granulosa_Cell_Tumor: 'No association with known mutations' is outdated: somatic FOXL2 mutation in 97% of adult-type tumours (Shah 2009)",
    "Fallopian_tube: separate AJCC 7th edition staging superseded by the shared FIGO 2014/AJCC 8 system",
]
