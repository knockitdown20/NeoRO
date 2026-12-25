"""Uterus topic C: surgery, lymph-node staging, molecular classification and staging systems for endometrial cancer."""
from neoro_lib import E, G, HTML, a, wiki
from uterus_common import PL, GR, refs, sp

OV = "Endometrium/Overview"
STAGE = "Endometrium/Staging"
UPSC = "Endometrium/UPSC"
EARLY_L = wiki("Endometrium/Early_Stage", "Early Stage page")


def mv(pmid):
    return f"https://europepmc.org/article/MED/{pmid}"


# ============================================================== lymph nodes: does removing them help?

COCHRANE_LND = E("Cochrane review 2017 (update of the 2010 review below)", "lymphadenectomy vs no lymphadenectomy, presumed stage I", [
    "Three randomised trials met the criteria. Two (ASTEC and the Italian trial below; 1,945 randomised, 1,851 in the survival analyses) could be pooled; the third had 38 women. Search updated to March 2017.",
    "Frost JA, Webster KE, Bryant A, Morrison J. Lymphadenectomy for the management of endometrial cancer. Cochrane Database Syst Rev 2017;(10):CD007585. "
      + PL("Lymphadenectomy for the management of endometrial cancer", "Frost", 2017, doi="10.1002/14651858.CD007585.pub4") + ".",
    ("Lymphadenectomy vs no lymphadenectomy:", [
        "Overall survival HR 1.07 (95% CI 0.81-1.43); recurrence-free survival HR 1.23 (95% CI 0.96-1.58). Moderate certainty.",
        "Lymphoedema or lymphocyst RR 8.39 (95% CI 4.06-17.33). High certainty.",
        "Surgery-related systemic morbidity RR 3.72 (95% CI 1.04-13.27); direct surgical morbidity RR 1.93 (95% CI 0.79-4.71).",
    ]),
    "Conclusion: no evidence that lymphadenectomy lowers the risk of death or recurrence in presumed stage I disease, and more morbidity. The review found no randomised evidence for higher stages or for women at high risk of recurrence.",
], read=[("Cochrane Library", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD007585.pub4")], tags=["Meta-analysis"])

# ============================================================== sentinel nodes

FIRES = E("FIRES (USA; NCT01673022)", "sentinel nodes (indocyanine green) checked against full pelvic lymphadenectomy", [
    "Prospective multicentre cohort; 385 women with clinical stage I disease of all histologies enrolled 2012-2015. 340 had mapping plus complete pelvic lymphadenectomy, 58% of them also para-aortic dissection.",
    "Rossi EC, Kowalski LD, Scalici J, et al. A comparison of sentinel lymph node biopsy to lymphadenectomy for endometrial cancer staging (FIRES trial): a multicentre, prospective, cohort study. Lancet Oncol 2017;18(3):384-392. "
      + PL("A comparison of sentinel lymph node biopsy to lymphadenectomy for endometrial cancer staging (FIRES trial): a multicentre, prospective, cohort study", "Rossi", 2017, pmid=28159465) + ".",
    ("Results:", [
        "At least one sentinel node mapped in 86%. Positive nodes in 41 (12%).",
        "Sensitivity 97.2% (95% CI 85.0-100): the metastasis was in the sentinel node in 35 of 36 node-positive women who mapped. Negative predictive value 99.6% (95% CI 97.9-100).",
        "One serious adverse event due to the mapping (ureteral injury).",
    ]),
    "Conclusion: sentinel nodes can replace lymphadenectomy for staging; about 3% of node-positive cases would be missed among women who map.",
], read=[("PubMed abstract", "https://www.pubmed.gov/28159465/")], tags=["Prospective cohort"])

SENTOR = E("SENTOR (Canada)", "sentinel nodes checked against lymphadenectomy, intermediate- and high-grade disease", [
    "Prospective multicentre cohort of 156 women: 126 high grade (serous 52, grade 3 endometrioid 35, carcinosarcoma 17, mixed 13, others) and 30 grade 2 endometrioid.",
    "Cusimano MC, Vicus D, Pulman K, et al. Assessment of sentinel lymph node biopsy vs lymphadenectomy for intermediate- and high-grade endometrial cancer staging. JAMA Surg 2021;156(2):157-164. "
      + PL("Assessment of sentinel lymph node biopsy vs lymphadenectomy for intermediate- and high-grade endometrial cancer staging", "Cusimano", 2021, pmid=33175109, doi="10.1001/jamasurg.2020.5060") + ".",
    ("Results:", [
        "Detection 97.4% per patient, 77.6% on both sides. Positive nodes in 27 (17%).",
        "Sensitivity 96% (95% CI 81-100); negative predictive value 99% (95% CI 96-100).",
        "No intraoperative event was linked to the sentinel procedure.",
    ]),
    "Conclusion: acceptable accuracy in high-grade disease; sentinel biopsy is a viable staging option for low- and high-grade tumours.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7658802")], tags=["Prospective cohort"])

SHREC = E("SHREC (Sweden)", "pelvic sentinel node algorithm checked against pelvic and para-aortic dissection, high-risk disease", [
    "Prospective; 257 women with presumed stage I-II high-risk endometrial cancer, operated on with robotic assistance and indocyanine green, by a small group of experienced surgeons.",
    "Persson J, Salehi S, Bollino M, et al. Pelvic sentinel lymph node detection in high-risk endometrial cancer (SHREC-trial): the final step towards a paradigm shift in surgical staging. Eur J Cancer 2019;116:77-85. "
      + PL("Pelvic sentinel lymph node detection in high-risk endometrial cancer (SHREC-trial)-the final step towards a paradigm shift in surgical staging", "Persson", 2019, pmid=31181536) + ".",
    ("Results:", [
        "Bilateral mapping 95%. Pelvic node metastases in 54 women (21%).",
        "Dye algorithm: sensitivity 98% (95% CI 89-100), negative predictive value 99.5% (95% CI 97-100). With all sentinel node definitions together, sensitivity 100% (95% CI 92-100).",
        "Isolated para-aortic metastases in 2 women (1%). No adverse event during the procedure.",
    ]),
    "Conclusion: in experienced hands the pelvic algorithm rules out nodal disease in 99% and could replace full lymphadenectomy in high-risk disease.",
], read=[("PubMed abstract", "https://www.pubmed.gov/31181536/")], tags=["Prospective cohort"])

NAGAR = E("Cochrane diagnostic review 2021", "accuracy of sentinel node biopsy, all tracers", [
    "33 studies, 2,237 women; 409 with nodal metastases.",
    "Nagar H, Wietek N, Goodall RJ, et al. Sentinel node biopsy for diagnosis of lymph node involvement in endometrial cancer. Cochrane Database Syst Rev 2021;(6):CD013021. "
      + PL("Sentinel node biopsy for diagnosis of lymph node involvement in endometrial cancer", "Nagar", 2021, pmid=34106467, doi="10.1002/14651858.CD013021.pub2") + ".",
    ("Results:", [
        "Pooled sensitivity 91.8% (95% CI 86.5-95.1), with no significant difference between tracers.",
        "Mean detection rate 86.9% (95% CI 82.9-90.8): blue dye alone 77.8%, indocyanine green alone 92.4%, indocyanine green plus blue dye 96.7%.",
    ]),
    "Conclusion: good accuracy when a sentinel node is found (moderate certainty). Whether it leads to better treatment decisions than uterine and molecular factors still needs an intervention trial.",
], read=[("Cochrane summary", "https://www.cochrane.org/evidence/CD013021_can-tests-identify-main-draining-lymph-nodes-women-endometrial-cancer-accurately-diagnose-if-cancer")], tags=["Meta-analysis"])

ALICE = E("ALICE (Brazil; NCT03366051)", "sentinel node mapping alone vs mapping + systematic pelvic and para-aortic lymphadenectomy, high-risk disease", [
    "Randomised, open-label, non-inferiority; 178 women planned; recruitment from December 2017. Grade 3 endometrioid, serous, clear cell or carcinosarcoma, or grade 1-2 with deep myometrial or cervical invasion. Primary endpoint 3-year disease-free survival.",
    "Goncalves BT, Dos Reis R, Ribeiro R, et al. Does sentinel node mapping impact morbidity and quality of life in endometrial cancer? Int J Gynecol Cancer 2023;33(10):1548-1556. "
      + PL("Does sentinel node mapping impact morbidity and quality of life in endometrial cancer?", "Goncalves", 2023) + ".",
    ("Morbidity report, 152 women (only 69 of them randomised, 33 vs 36; the rest were low-risk women who had mapping alone), mapping + lymphadenectomy vs mapping alone:", [
        "Early complications 33.3% vs 14.2% (p=0.011); adjusted OR 3.45 (95% CI 1.40-8.47).",
        "Lymphocele 20.5% vs 0%. Two obturator nerve injuries, both with lymphadenectomy.",
        "Lymphoedema at 12 months on examination 33.3% vs 21.2% (p=0.14); symptom score 23.5 vs 12.4 (p=0.022). Overall quality of life at 12 months not different.",
    ]),
    "Presented again at IGCS 2026 with secondary endpoints only: the disease-free survival analysis that will test non-inferiority has not been reported.",
], read=[("Paper (IJGC)", "https://ijgc.bmj.com/content/33/10/1548.full.pdf"), ("IGCS 2026 report (OncoDaily)", "https://oncodaily.com/opinion/alice-trial-endometrial-cancer")],
   tags=["Early results only"])

SLN_MA = E("Survival after sentinel node biopsy vs lymphadenectomy: two meta-analyses of 2025", "no randomised survival data exist yet", [
    "Zhang S, Zheng J, Zhu D, et al. Long-term outcomes in patients with endometrial cancer after sentinel lymph node biopsy versus lymphadenectomy alone: a meta-analysis. Front Oncol 2025;15:1584447. "
      + PL("Long-term outcomes in patients with endometrial cancer after sentinel lymph node biopsy versus lymphadenectomy alone: a meta-analysis", "Zhang", 2025, doi="10.3389/fonc.2025.1584447") + ".",
    ("Zhang: 13 retrospective studies, 36,621 patients (sentinel 10,976, lymphadenectomy 25,645):", [
        "Overall survival HR 1.04 (95% CI 0.80-1.33), with high heterogeneity (I&sup2; 77.5%); progression-free survival HR 0.99 (95% CI 0.76-1.28).",
        "High-risk disease (3 studies): overall survival HR 1.34 (95% CI 0.97-1.83, p=0.072).",
    ]),
    "de Menezes JN, Mataruco DM, Souza REA, et al. Oncologic outcomes of sentinel lymph node mapping in patients with high-intermediate- and high-risk endometrial cancer: a systematic review and meta-analysis. Int J Gynecol Cancer 2025;35(7):101901. "
      + PL("Oncologic outcomes of sentinel lymph node mapping in patients with high-intermediate- and high-risk endometrial cancer: a systematic review and meta-analysis", "de Menezes", 2025, doi="10.1016/j.ijgc.2025.101901") + ".",
    ("de Menezes: 10 observational studies, 6,127 patients with high-intermediate or high-risk disease:", [
        "Overall survival HR 0.82 (95% CI 0.60-1.11); disease-free survival HR 0.85 (95% CI 0.67-1.08); recurrence OR 0.79 (95% CI 0.58-1.06).",
    ]),
    "Conclusion: neither found worse survival with sentinel biopsy. All studies were observational, and the two point in different directions for high-risk disease.",
], read=[("PMC full text (Zhang)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12130034/"),
         ("Houston Methodist abstract (de Menezes)", "https://scholars.houstonmethodist.org/en/publications/oncologic-outcomes-of-sentinel-lymph-node-mapping-in-patients-wit/")],
   tags=["Meta-analysis", "Retrospective"])

TRSGO = E("TRSGO-SLN-009 (Turkey)", "bilateral sentinel nodes alone (n 216) vs sentinel nodes + pelvic lymphadenectomy (n 251), presumed low risk", [
    "Not randomised. Comparison of oncologic outcome of preoperatively presumed low-risk endometrial cancer patients who underwent only bilateral pelvic sentinel lymph node removal and those who underwent pelvic lymphadenectomy in addition. J Gynecol Oncol 2026;37(2):e23. "
      + PL("Comparison of oncologic outcome of preoperatively presumed low-risk endometrial cancer patients who underwent only bilateral pelvic sentinel lymph node (SLN) removal", "TRSGO", 2026, pmid=41131800, doi="10.3802/jgo.2026.37.e23") + ".",
    ("Sentinel alone vs with lymphadenectomy:", [
        "Recurrence 1.8% vs 5% (p=0.083); the groups differed, with sentinel node metastases in 5.5% vs 10.3%.",
        "No significant difference in disease-free survival (HR 2.11, 95% CI 0.681-6.588) or overall survival (HR 1.531, 95% CI 0.392-5.975); the abstract does not say which group is the reference.",
        "No false-negative sentinel node in the lymphadenectomy group. Of those with a macrometastasis in the sentinel node, 28.6% had macrometastases in other nodes.",
    ]),
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/41131800/")], tags=["Retrospective"])

SENTIENDO = E("SENTI-ENDO, long-term results (France)", "outcome after sentinel nodes + pelvic dissection", [
    "Prospective multicentre cohort; 125 women with stage I-II disease, sentinel node found in 111. Median follow-up 50 months (range 3-77).",
    "Darai E, Dubernard G, Bats AS, et al. Sentinel node biopsy for the management of early stage endometrial cancer: long-term results of the SENTI-ENDO study. Gynecol Oncol 2015;136(1):54-59. "
      + PL("Sentinel node biopsy for the management of early stage endometrial cancer: long-term results of the SENTI-ENDO study", "Darai", 2015, pmid=25450151) + ".",
    "Outcomes: recurrence 14.4%; 50-month recurrence-free survival 84.7%, not different with positive or negative sentinel nodes (p=0.5). Women with positive nodes had EBRT more often (11 of 14 vs 27 of 89, p=0.001).",
    "Conclusion: sentinel node results changed adjuvant treatment; the effect on outcome is unproven.",
], read=[("University of Lausanne abstract", "https://serval.unil.ch/notice/serval:BIB_00B62AE73384")], tags=["Prospective cohort"])

HELGERS = E("Lymphoedema after sentinel nodes vs lymphadenectomy", "systematic review", [
    "7 non-randomised studies, 3,046 patients.",
    "Helgers RJA, Winkens B, Slangen BFM, et al. Lymphedema and post-operative complications after sentinel lymph node biopsy versus lymphadenectomy in endometrial carcinomas: a systematic review and meta-analysis. J Clin Med 2020;10(1):120. "
      + PL("Lymphedema and post-operative complications after sentinel lymph node biopsy versus lymphadenectomy in endometrial carcinomas", "Helgers", 2020, pmid=33396373, doi="10.3390/jcm10010120") + ".",
    ("Sentinel vs lymphadenectomy:", [
        "Leg lymphoedema in the three studies that reported it: 0% vs 10.1%, 1.3% vs 18.1% and 27.2% vs 40.9% (methods differed too much to pool).",
        "Severe complications OR 0.52 (95% CI 0.28-0.96); any complication OR 0.52 (95% CI 0.36-0.73).",
    ]),
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7795280")], tags=["Meta-analysis", "Retrospective"])

LOWVOL = E("Low-volume disease in sentinel nodes (multicentre cohorts, 2021-2025)", "isolated tumour cells (ITC, up to 0.2 mm) and micrometastases (up to 2 mm)", [
    "FIGO 2023 separates micrometastases (IIIC1i, IIIC2i) from macrometastases; ITC do not change the stage. No randomised trial guides adjuvant treatment here.",
    ("Any low-volume disease, 22 centres, 247 patients (132 ITC, 115 micrometastases): " + PL("Oncologic outcomes of endometrial cancer in patients with low-volume metastasis in the sentinel lymph nodes: An international multi-institutional study", "Ghoniem", 2021, pmid=34274133, doi="10.1016/j.ygyno.2021.06.031"), [
        "4-year recurrence-free survival 77.6% (95% CI 70.2-85.9).",
        "Recurrence was predicted by non-endometrioid histology (HR 5.00), LVSI (HR 3.26) and serosal invasion (HR 3.70).",
        "Grade 1 tumours with ITC, no LVSI or serosal invasion and no adjuvant treatment: 1 of 18 recurred.",
    ]),
    ("Low-risk disease with no adjuvant treatment, 42 with ITC vs 452 node-negative: " + PL("Prognostic value of isolated tumor cells in sentinel lymph nodes in low risk endometrial cancer: results from an international multi-institutional study", "Cucinella", 2024, pmid=38088182, doi="10.1136/ijgc-2023-005032"), [
        "Recurrence in 5 of 42 vs 16 of 452; recurrence-free survival worse with ITC (p&lt;0.01), overall survival not.",
    ]),
    ("Intermediate-risk disease, 166 patients: " + PL("Prognostic value of isolated tumor cells in sentinel lymph nodes in intermediate-risk endometrial cancer: results from an international, multi-institutional study", "Cucinella", 2025, pmid=40382975, doi="10.1016/j.ijgc.2025.101906"), [
        "ITC together with LVSI: non-vaginal recurrence HR 3.73 (95% CI 1.17-11.84, p=0.01) compared with neither.",
        "With observation or vaginal brachytherapy alone, non-vaginal recurrence-free survival 87.3% with ITC vs 82.2% node-negative (p=0.46).",
    ]),
    ("Meta-analysis (Gomez-Hidalgo), as cited in a 2024 review: " + PL("Low-volume metastases in apparent early-stage endometrial cancer: prevalence, clinical significance, and future perspectives", "Fumagalli", 2024, doi="10.3390/cancers16071338"), [
        "Relative risk of recurrence with low-volume disease 1.34 (95% CI 1.07-1.67).",
    ]),
], read=[("PubMed abstract (247 patients)", "https://pubmed.ncbi.nlm.nih.gov/34274133/"), ("PubMed abstract (low risk)", "https://pubmed.ncbi.nlm.nih.gov/38088182/"),
         ("PubMed abstract (intermediate risk)", "https://pubmed.ncbi.nlm.nih.gov/40382975/"), ("PMC full text (2024 review)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11011093")],
   tags=["Retrospective"])

NODE_PROGRESS = E("Randomised trials of nodal staging without survival results (status read December 2026)", "lymphadenectomy or sentinel nodes", [
    ("Lymphadenectomy vs none, or more vs less:", [
        "ECLAT (AGO-OP.6, NCT03438474): pelvic + para-aortic lymphadenectomy up to the renal vessels vs no lymphadenectomy, stage I-II with high recurrence risk; 640 planned, primary endpoint overall survival; listed as enrolling.",
        "JCOG1412 (Japan, jRCTs031180269): para-aortic lymphadenectomy added to pelvic lymphadenectomy; recruitment ended, completion planned June 2029.",
        "STATEC (UK, NCT02566811): lymphadenectomy to direct adjuvant treatment vs none; stopped in 2019 after 49 of a planned 1,720 patients because funding was withdrawn for slow recruitment.",
    ]),
    ("Sentinel nodes vs lymphadenectomy:", [
        "SELYE (KGOG 2029, Korea, NCT04845828): 810 planned, primary endpoint 3-year disease-free survival.",
        "SNEC (China, NCT04276532): 780 planned, intermediate- and high-risk disease, primary endpoint 2-year progression-free survival.",
        "INSEC (China, ChiCTR1900023161): sentinel nodes with or without pelvic lymphadenectomy; 722 planned, primary endpoint 3-year disease-free survival, due 2028.",
        "ALICE (Brazil): see the sentinel node box.",
    ]),
    ("Sentinel nodes vs no node surgery:", [
        "ENDO-3 (Australia/New Zealand, NCT04073706): 760 planned; first stage (444) return to usual activities at 3 months, second stage disease-free survival at 4.5 years; recruiting in October 2025.",
    ]),
], read=[("ECLAT listing", "https://ctv.veeva.com/study/endometrial-cancer-lymphadenectomy-trial"), ("JCOG1412 registry", "https://jrct.mhlw.go.jp/latest-detail/jRCTs031180269"),
         ("STATEC registry copy", "https://api.ai-analytics.org/clinical/NCT02566811.md"), ("SELYE protocol", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9634095"),
         ("SNEC protocol", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8192227"), ("INSEC protocol", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10693105/"),
         ("ENDO-3 protocol", "https://www.pubmed.gov/34728527/"), ("ENDO-3 listing", "https://trials.cancervic.org.au/details/vctl_nct04073706")])

# ============================================================== minimally invasive surgery

LACE = E("LACE (Australia, New Zealand, Hong Kong)", "total laparoscopic (TLH) vs total abdominal hysterectomy (TAH), stage I endometrioid cancer", [
    "Randomised equivalence trial; 760 women (TLH 407, TAH 353). Primary endpoint disease-free survival at 4.5 years, margin 7%. Median follow-up 4.5 years.",
    "Janda M, Gebski V, Davies LC, et al. Effect of total laparoscopic hysterectomy vs total abdominal hysterectomy on disease-free survival among women with stage I endometrial cancer: a randomized clinical trial. JAMA 2017;317(12):1224-1233. "
      + PL("Effect of total laparoscopic hysterectomy vs total abdominal hysterectomy on disease-free survival among women with stage I endometrial cancer: a randomized clinical trial", "Janda", 2017, pmid=28350928, doi="10.1001/jama.2017.2068") + ".",
    ("TLH vs TAH:", [
        "4.5-year disease-free survival 81.6% vs 81.3%; difference 0.3% (95% CI -5.5 to 6.1), within the equivalence margin.",
        "Recurrence 8.1% vs 7.9%; deaths 7.4% vs 6.8% (p=0.76).",
    ]),
    "Conclusion: equivalent disease-free survival and no difference in overall survival.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/28350928/")])

COCHRANE_MIS = E("Cochrane review 2018", "laparoscopy vs laparotomy, presumed early-stage endometrial cancer", [
    "9 randomised trials, 3,944 women; includes LAP2, LACE and the Dutch trial.",
    "Galaal K, Donkers H, Bryant A, Lopes AD. Laparoscopy versus laparotomy for the management of early stage endometrial cancer. Cochrane Database Syst Rev 2018;(10):CD006655. "
      + PL("Laparoscopy versus laparotomy for the management of early stage endometrial cancer", "Galaal", 2018, pmid=30379327, doi="10.1002/14651858.CD006655.pub3") + ".",
    ("Laparoscopy vs laparotomy:", [
        "Overall survival HR 1.04 (95% CI 0.86-1.25); recurrence-free survival HR 1.14 (95% CI 0.90-1.43). Moderate certainty.",
        "Perioperative death RR 0.76 (95% CI 0.32-1.79); severe postoperative events RR 0.78 (95% CI 0.44-1.38). No difference in bladder, ureter, bowel or vessel injury.",
        "Less blood loss (mean difference about 107 mL) and a shorter hospital stay in all nine trials.",
    ]),
    "Conclusion: similar survival, less operative morbidity and shorter stay.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6517108/")], tags=["Meta-analysis"])

DUTCH_LT = E("Dutch TLH vs TAH trial, long-term results (Netherlands)", "update of the trial below (Mourits 2010)", [
    "Women operated on 2007-2009, randomised 2:1, no routine lymphadenectomy in either arm. 263 of 279 (94%) had follow-up data: laparoscopic 175, abdominal 88. Follow-up to 5 years.",
    "Reijntjes B, van Suijlichem M, Woolderink JM, et al. Recurrence and survival after laparoscopy versus laparotomy without lymphadenectomy in early-stage endometrial cancer: long-term outcomes of a randomised trial. Gynecol Oncol 2022;(2):265-270. "
      + PL("Recurrence and survival after laparoscopy versus laparotomy without lymphadenectomy in early-stage endometrial cancer: long-term outcomes of a randomised trial", "Reijntjes", 2022, pmid=34955237) + ".",
    ("Laparoscopic vs abdominal, 5 years:", [
        "Disease-free survival 90.3% vs 84.1%; recurrence adjusted HR 0.69 (95% CI 0.31-1.52).",
        "Overall survival 89.2% vs 82.8%; adjusted HR 0.60 (95% CI 0.30-1.19).",
        "Disease-specific survival 95.0% vs 89.8%; adjusted HR 0.62 (95% CI 0.23-1.70).",
    ]),
    "Conclusion: recurrence and survival comparable; the authors support laparoscopic hysterectomy without lymphadenectomy for early-stage, low-grade disease.",
], read=[("Maastricht University abstract", "https://cris.maastrichtuniversity.nl/en/publications/recurrence-and-survival-after-laparoscopy-versus-laparotomy-witho")])

ROMANHY = E("ROMANHY (Italy; NCT02762214)", "minimally invasive hysterectomy with vs without a uterine manipulator, early-stage disease", [
    "Randomised, multicentre; 154 women (manipulator 78, none 76). Aim: effect on lymph-vascular space invasion (LVSI).",
    "Gueli Alletti S, Perrone E, Fedele C, et al. A multicentric randomized trial to evaluate the role of uterine manipulator on laparoscopic/robotic hysterectomy for the treatment of early-stage endometrial cancer: the ROMANHY trial. Front Oncol 2021;11:720894. "
      + PL("A multicentric randomized trial to evaluate the role of uterine manipulator on laparoscopic/robotic hysterectomy for the treatment of early-stage endometrial cancer: the ROMANHY trial", "Gueli Alletti", 2021, pmid=34568050, doi="10.3389/fonc.2021.720894") + ".",
    ("Manipulator vs none:", [
        "LVSI not different (p=0.501). Recurrences 4 (5.2%) vs 6 (7.9%), p=0.486; no difference in disease-free (p=0.480) or overall survival (p=0.996). Too small to exclude a difference in recurrence.",
    ]),
    "The largest non-randomised series (Padilla-Iserte, 2,661 women), as cited in a 2026 review, found more recurrences with a manipulator (11.69% vs 7.4%; HR 2.31, 95% CI 1.27-4.20). The review concludes that harm is not shown in early-stage disease and advises caution in high-risk histology. "
      + PL("Use of uterine manipulators in endometrial cancer surgery: balancing benefits and uncertainties", "D'Indinosante", 2026, doi="10.1016/j.ejso.2026.111810") + ".",
], read=[("University of Verona record", "https://iris.univr.it/handle/11562/1079411"),
         ("Review 2026 (University of Udine copy)", "https://air.uniud.it/retrieve/779fb057-2099-4dd4-9f96-03f5d5c76674/1-s2.0-S0748798326004294-main.pdf")])

# ============================================================== staging

FIGO_MOL = E("FIGO 2023: how the molecular class changes the stage", "explanation of the staging system above", [
    "Berek JS, Matias-Guiu X, Creutzberg C, et al. FIGO staging of endometrial cancer: 2023. J Gynecol Oncol 2023;34(5):e85 (reprinted from Int J Gynecol Obstet 2023;162:383-394). "
      + PL("FIGO staging of endometrial cancer: 2023", "Berek", 2023, pmid=37593813, doi="10.3802/jgo.2023.34.e85") + ".",
    ("Only two molecular results change the stage, and only in stage I-II:", [
        "<b>IAm<sub>POLEmut</sub></b>: POLE-mutated carcinoma confined to the corpus or with cervical extension, whatever the LVSI or histological type. It is stage IA, a downstaging for many.",
        "<b>IICm<sub>p53abn</sub></b>: p53-abnormal carcinoma confined to the corpus with any myometrial invasion, with or without cervical invasion and whatever the LVSI or histological type. It is stage IIC, an upstaging for many.",
    ]),
    ("The letter m:", [
        "m with the class in subscript is added when the molecular class is known. MMRd and NSMP are recorded in stage I-II (for example Im<sub>MMRd</sub>, Im<sub>NSMP</sub>) but do not change the stage.",
        "In stage III and IV the class is recorded (for example IIIm<sub>p53abn</sub>, IVm<sub>MMRd</sub>) and never changes the stage.",
        "No molecular result: stage by surgery, anatomy and histology. High-grade endometrioid carcinoma then counts as an aggressive type.",
        "More than one marker (about 5% of tumours): POLE-mutated plus p53-abnormal counts as POLE-mutated.",
    ]),
    "FIGO encourages complete molecular classification in all endometrial carcinomas, but it is not required for staging.",
    ("Main changes from FIGO 2009:", [
        "Histology now counts: aggressive types with any myometrial invasion are stage IIC; without myometrial invasion, IC.",
        "Substantial LVSI (5 or more vessels) puts a non-aggressive tumour confined to the uterus in stage IIB.",
        "New IA3: low-grade endometrioid tumour in the endometrium and one ovary, under strict criteria.",
        "Pelvic peritoneal spread moves from stage IV to IIIB2. Peritoneal spread beyond the pelvis (IVB) is separated from distant metastasis (IVC).",
        "Nodal stages separate micrometastasis (i) from macrometastasis (ii).",
    ]),
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10482588/")])

ZHAO23M = E("FIGO 2023 with molecular class (China, 2025)", "one centre, staged with and without the molecular annotation", [
    "Retrospective; 720 patients treated 2013-2021.",
    "Zhao W, Xu Q, et al. 2023 FIGO staging of endometrial cancer with molecular classification: dawn and challenges. J Cancer 2025. "
      + PL("2023 FIGO Staging of Endometrial Cancer with Molecular Classification: Dawn and Challenges", "Zhao", 2025) + ".",
    ("Results:", [
        "197 of 720 (27.4%) changed stage compared with FIGO 2009: 182 (25.3%) from stage I to II, mainly for abnormal p53; 13 (1.8%) were downstaged.",
        "IAm<sub>POLEmut</sub>: 5-year PFS 95.6%, OS 100%.",
        "IICm<sub>p53abn</sub>: 5-year PFS 86.0%, OS 87.7%.",
    ]),
    "Limits named by the authors: small subgroups, and poor reproducibility of LVSI counts and of the border between endometrium and myometrium.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12664729/")], tags=["Retrospective"])

VALID = E("FIGO 2023 compared with FIGO 2009: validation cohorts", "does the new stage predict outcome better?", [
    ("Samsung Medical Center, Korea: 2,969 patients, FIGO 2009 stage I-III, median follow-up 42.9 months. Seo JH, et al. Cancers 2025;17(17):2871. " + PL("Improved Prognostic Stratification with the FIGO 2023 Staging System in Endometrial Cancer: Real-World Validation in 2969 Patients", "Seo", 2025, pmid=40940968, doi="10.3390/cancers17172871"), [
        "20.2% changed stage; 590 of the 600 moved up, all from stage I. Stage I fell from 81.5% to 65.2%, stage II rose from 5.2% to 21.9%.",
        "5-year PFS, FIGO 2009 vs 2023: stage I 91.9% vs 95.3%; II 82.6% vs 79.9%; III 63.5% vs 62.7%. Stage IIC 76.5%.",
        "5-year OS: stage I 95.7% vs 98.5%; II 87.5% vs 86.0%; III 72.2% vs 71.6%. Stage IIC 83.1%.",
        "C-index 0.811 vs 0.812 for PFS and 0.823 vs 0.846 for OS; 5-year AUC 0.710 vs 0.764 for PFS and 0.728 vs 0.785 for OS. No POLE testing; p53 or MMR known in 18.6%.",
    ]),
    ("Three ESGO-accredited centres, Austria and Italy: 519 patients. Schwameis R, et al. Eur J Cancer 2023;193. " + PL("Verification of the prognostic precision of the new 2023 FIGO staging system in endometrial cancer patients", "Schwameis", 2023, doi="10.1016/j.ejca.2023.113317"), [
        "27.6% changed stage: 23.7% up, 3.9% down.",
        "5-year PFS, FIGO 2009 vs 2023: stage I 87.4% vs 93.0%; II 71.2% vs 70.2%; III 54.1% vs 44.4%.",
        "The molecular substages separated a favourable (IAm<sub>POLEmut</sub>) and an adverse (IICm<sub>p53abn</sub>) group in early disease; the abstract gives no figures.",
    ]),
    ("US National Cancer Database: 134,677 patients diagnosed 2004-2015. Gravbrot N, et al. Eur J Cancer 2024. " + PL("Differentiation of survival outcomes by anatomic involvement and histology with the revised 2023 International Federation of Gynecology and Obstetrics staging system for endometrial cancer", "Gravbrot", 2024, pmid=38377777, doi="10.1016/j.ejca.2024.113913"), [
        "Stage I fell from 96,161 to 70,101 patients (-27.1%); stage II rose from 9,295 to 36,294.",
        "10-year OS: IA3 73.4%, against 52.6% for all FIGO 2009 stage IIIA. IIIB2 (pelvic peritoneum) 49.4%, against 18.7% for FIGO 2009 stage IVB.",
        "The 2023 system fitted survival better (likelihood ratio test p=0.020).",
    ]),
    ("Korea, stage I-II only: 472 patients. Lee SL, et al. Cancers 2025;17(18):3017. " + PL("Comparative Prognostic Evaluation of the Revised International Federation of Gynecology and Obstetrics 2023 and 2009 Staging Systems in Early Endometrial Cancer", "Lee", 2025, pmid=41008861, doi="10.3390/cancers17183017"), [
        "Non-aggressive histology: FIGO 2023 separated both OS (p&lt;0.001) and recurrence-free survival (p=0.039); FIGO 2009 separated OS only.",
        "Aggressive histology: FIGO 2023 separated neither (OS p=0.490, recurrence-free survival p=0.176).",
    ]),
    "Reading the figures: better stage I survival with FIGO 2023 comes largely from moving higher-risk tumours into stage II. Survival by stage is not comparable between papers that use different editions.",
], read=[("PMC full text (Seo)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12427876/"),
         ("Universita Cattolica abstract (Schwameis)", "https://publires.unicatt.it/en/publications/verification-of-the-prognostic-precision-of-the-new-2023-figo-sta/"),
         ("Read by QxMD abstract (Gravbrot)", "https://read.qxmd.com/read/38377777/differentiation-of-survival-outcomes-by-anatomic-involvement-and-histology-with-the-revised-2023-international-federation-of-gynecology-and-obstetrics-staging-system-for-endometrial-cancer"),
         ("PMC full text (Lee)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12468407")],
   tags=["Retrospective"])

STATUS = E("Which staging edition is in use? (read December 2026)", "FIGO, AJCC, UICC, UK, NCCN", [
    "FIGO: the 2023 system, with optional molecular annotation.",
    "AJCC: the 2026 list of current staging systems still gives the 8th edition for corpus uteri carcinoma and for corpus uteri sarcoma, with no Version 9 year. The 8th edition predates FIGO 2023.",
    "UICC: the TNM 9th edition applies from 1 January 2026. The UICC announcement lists the sites with updated criteria (cervix and vulva among them) and does not name corpus uteri. The book itself was not read.",
    "UK: the British Gynaecological Cancer Society and the British Association of Gynaecological Pathologists recommend continued use of FIGO 2009.",
    "LVSI cut-off: FIGO 2023 calls 5 or more vessels substantial; NCCN uses 4 or more in at least one slide.",
    "UK and NCCN positions are as reported in: Koskas M, Crosbie EJ, Fokdal L, et al. Cancer of the corpus uteri: a 2025 update. Int J Gynaecol Obstet 2025;171(Suppl 1):60-77. "
      + PL("Cancer of the corpus uteri: A 2025 update", "Koskas", 2025, pmid=40622006, doi="10.1002/ijgo.70326") + ".",
    "Which edition each guideline uses for adjuvant treatment is on the " + wiki("Endometrium/Guidelines", "Guidelines page") + ".",
], read=[("AJCC list 2026 (facs.org)", "https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf"),
         ("UICC announcement", "https://www.uicc.org/news-and-updates/25-7-announcements/9th-edition-uicc-tnm-classification-malignant-tumours-now-available"),
         ("PMC full text (FIGO Cancer Report 2025)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12411821/")])

# ============================================================== molecular classification

TCGA = E("TCGA 2013", "the four genomic groups listed under Epidemiology above", [
    "373 carcinomas (307 endometrioid, 53 serous, 13 mixed).",
    "Cancer Genome Atlas Research Network. Integrated genomic characterization of endometrial carcinoma. Nature 2013;497(7447):67-73. "
      + PL("Integrated genomic characterization of endometrial carcinoma", "Cancer Genome Atlas Research Network", 2013, pmid=23636398, doi="10.1038/nature12113") + ".",
    ("Results:", [
        "Groups: POLE ultramutated (17 tumours, 7%), microsatellite-unstable hypermutated, copy-number low, copy-number high (serous-like).",
        "Progression-free survival was best in the POLE group and worst in the copy-number high group.",
        "50 of 53 serous tumours and about a quarter of grade 3 endometrioid tumours fell in the copy-number high group.",
    ]),
    "The authors suggested testing chemotherapy rather than adjuvant radiotherapy in copy-number high endometrioid tumours in prospective trials.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3704730")])

PROMISE = E("ProMisE and the current four classes", "the same groups with tests used in routine pathology", [
    "Test: POLE sequencing plus immunohistochemistry for mismatch repair proteins and p53. Classes: POLE-mutated (POLEmut), mismatch repair-deficient (MMRd), p53-abnormal (p53abn), and no specific molecular profile (NSMP).",
    "Talhouk A, McConechy MK, Leung S, et al. Confirmation of ProMisE: a simple, genomics-based clinical classifier for endometrial cancer. Cancer 2017;123(5):802-813. "
      + PL("Confirmation of ProMisE: A simple, genomics-based clinical classifier for endometrial cancer", "Talhouk", 2017, pmid=28061006, doi="10.1002/cncr.30496") + ".",
    ("Confirmation cohort, 319 new tumours:", [
        "All were classified, into four groups with different overall, disease-specific and progression-free survival (p&lt;0.001): best with POLEmut, worst with p53abn.",
        "The classifier separated outcomes better than the ESMO clinical risk groups.",
    ]),
    "WHO 2020 keeps a histological classification and recognises the four molecular groups. FIGO 2023 rates prognosis as good (POLEmut), intermediate (MMRd, NSMP) and poor (p53abn).",
    "For treatment effect by class in randomised trials (PORTEC-1, -2 and -3 and others) see the " + EARLY_L + ".",
], read=[("British Library abstract record", "https://eld.bl.uk/catalog/100102088380_0x000001"), ("FIGO 2023 (PMC full text)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10482588/"),
         ("FIGO Cancer Report 2025 (PMC full text)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12411821/")])

RAFFONE = E("Prognosis by class, pooled data", "each class compared with p53 wild-type (NSMP / copy-number low)", [
    "6 studies, 2,818 patients.",
    "Raffone A, Travaglino A, Mascolo M, et al. TCGA molecular groups of endometrial cancer: pooled data about prognosis. Gynecol Oncol 2019;155:374-383. "
      + PL("TCGA molecular groups of endometrial cancer: Pooled data about prognosis", "Raffone", 2019, doi="10.1016/j.ygyno.2019.08.019") + ".",
    ("Overall survival, adjusted for clinical and pathological factors (unadjusted in brackets):", [
        "p53-mutated HR 1.99 (95% CI 1.52-2.60) [3.18].",
        "MMR-deficient HR 1.19 (95% CI 0.94-1.51) [1.52].",
        "POLE-mutated HR 0.80 (95% CI 0.51-1.23) [0.59].",
    ]),
    ("Progression-free survival, adjusted:", [
        "p53-mutated HR 1.83 (95% CI 1.38-2.44); MMR-deficient 0.82 (95% CI 0.53-1.26); POLE-mutated 0.22 (95% CI 0.10-0.45).",
    ]),
    "A 2026 meta-analysis of POLE alone (Hurmuz, 20 studies, 7,708 patients, only 159 with a pathogenic mutation) found HR 0.35 (95% CI 0.21-0.58) for overall survival and 0.22 (95% CI 0.12-0.41) for disease- or progression-free survival; comparison groups differed between studies. "
      + PL("Prognostic Impact of POLE Exonuclease-Domain Mutations in Endometrial Cancer: A Systematic Review and Meta-Analysis", "Hurmuz", 2026, doi="10.3390/cancers18040597") + ".",
    "Conclusion: p53-abnormal tumours do worst and POLE-mutated tumours best. The excess risk with MMR deficiency is mostly explained by other factors.",
], read=[("Full paper (University of Naples)", "https://iris.unina.it/retrieve/e268a731-cab4-4c8f-e053-1705fe0a812c/29.%20EC%20TCGA%20HR%20Gynecol%20Oncol.pdf"),
         ("Hurmuz 2026 (Cancers)", "https://www.mdpi.com/2072-6694/18/4/597")], tags=["Meta-analysis", "Retrospective"])

# ============================================================== short entries

TOTEM = E("TOTEM (Italy/France)", "intensive vs minimalist follow-up after surgery", [
    "Randomised; 1,847 evaluable patients, stage I-IV in complete remission, 2008-2018 (intensive 932, minimalist 915). 60% low risk. Primary endpoint overall survival; median follow-up 69 months.",
    "Schedules: low risk, clinical visits only vs visits plus yearly vaginal cytology and yearly CT for 2 years. High risk, visits plus yearly CT for 2 years vs the same with CA-125, ultrasound and cytology added and CT continued.",
    "Zola P, Ciccone G, Piovano E, et al. Effectiveness of intensive versus minimalist follow-up regimen on survival in patients with endometrial cancer (TOTEM study): a randomized, pragmatic, parallel group, multicenter trial. J Clin Oncol 2022;40(33):3817-3827. "
      + PL("Effectiveness of intensive versus minimalist follow-up regimen on survival in patients with endometrial cancer (TOTEM study): a randomized, pragmatic, parallel group, multicenter trial", "Zola", 2022, pmid=35858170, doi="10.1200/JCO.22.00471") + ".",
    ("Intensive vs minimalist:", [
        "5-year overall survival 90.6% vs 91.9%; HR 1.13 (95% CI 0.86-1.50, p=0.38).",
        "Low risk 94.1% vs 96.8%, HR 1.45 (95% CI 0.91-2.33); high risk 85.3% vs 84.7%, HR 0.99 (95% CI 0.69-1.40).",
        "Relapse-free survival HR 1.17 (95% CI 0.92-1.48). About half of the relapses (53%) were found without symptoms.",
    ]),
    "Conclusion: intensive follow-up does not improve survival, even in high-risk patients.",
], read=[("ASCO Post report of the paper", "https://ascopost.com/articles/2022/07-july/intensive-vs-minimalist-follow-up-strategies-for-patients-in-remission-after-surgery-for-endometrial-cancer/"),
         ("University of Milano-Bicocca abstract", "https://boa.unimib.it/handle/10281/390852")])

FERTILITY = E("Progestin instead of surgery: randomised trials", "atypical hyperplasia (AEH) and grade 1 early endometrial cancer (EC)", [
    ("feMMe (NCT01686126), phase II: levonorgestrel intrauterine device in all, alone or with metformin or a weight-loss programme. 165 women, mean age 53, mean BMI 48; 96 EC, 69 AEH. Janda M, et al. Gynecol Oncol 2021;161(1):143-151. " + PL("Complete pathological response following levonorgestrel intrauterine device in clinically stage 1 endometrial adenocarcinoma: Results of a randomized clinical trial", "Janda", 2021, pmid=33762086, doi="10.1016/j.ygyno.2021.01.029"), [
        "Pathological complete response at 6 months: device alone 61% (95% CI 42-77), with weight loss 67% (48-82), with metformin 57% (41-72).",
        "All arms together: 82% in AEH, 43% in EC.",
    ]),
    ("Megestrol 160 mg/day with or without metformin (China): 150 women aged 18-45, 102 with AEH, the others well-differentiated EC. Yang BY, et al. BJOG 2020. " + PL("Metformin plus megestrol acetate compared with megestrol acetate alone as fertility-sparing treatment in patients with atypical endometrial hyperplasia and well-differentiated endometrial cancer: a randomised controlled trial", "Yang", 2020, pmid=31961463, doi="10.1111/1471-0528.16108"), [
        "Complete response by 16 weeks (primary endpoint) 34.3% with metformin vs 20.7%; OR 2.0 (95% CI 0.89-4.51, p=0.09).",
        "AEH only: 39.6% vs 20.4%, OR 2.56 (95% CI 1.06-6.21, p=0.04).",
    ]),
    ("Megestrol vs levonorgestrel device (Singapore, NCT05492487): AEH only, 40 of 60 planned randomised, 36 completed. Goh CSY, et al. J Assist Reprod Genet 2024;41(9):2485-2494. " + PL("A multi-centre randomised controlled trial comparing megestrol acetate to levonorgestrel-intrauterine system in fertility sparing treatment of atypical endometrial hyperplasia", "Goh", 2024, pmid=39215793, doi="10.1007/s10815-024-03172-z"), [
        "Complete regression by 9 months 16 of 18 in both arms. Too small to prove non-inferiority.",
    ]),
    "None of these trials compared progestin with hysterectomy or was built to show long-term cancer control.",
], read=[("PubMed abstract (feMMe)", "https://www.pubmed.gov/33762086/"), ("University of Otago record (feMMe)", "https://ourarchive.otago.ac.nz/esploro/outputs/journalArticle/Complete-pathological-response-following-levonorgestrel-intrauterine/9926495524501891"),
         ("PubMed abstract (megestrol/metformin)", "https://pubmed.ncbi.nlm.nih.gov/31961463"), ("PMC full text (Singapore)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11405348/")],
   tags=["Randomised phase II"])

GOG137 = E("GOG-137 (USA; NCT00002976)", "oestrogen replacement vs placebo after surgery, stage I-II", [
    "Randomised, double-blind, 3 years of treatment. 1,236 eligible women (618 per arm) of 2,108 planned; closed early when accrual fell after the Women's Health Initiative results. Median follow-up 35.7 months.",
    "Barakat RR, Bundy BN, Spirtos NM, Bell J, Mannel RS. Randomized double-blind trial of estrogen replacement therapy versus placebo in stage I or II endometrial cancer: a Gynecologic Oncology Group study. J Clin Oncol 2006;24(4):587-592. "
      + PL("Randomized double-blind trial of estrogen replacement therapy versus placebo in stage I or II endometrial cancer: a Gynecologic Oncology Group Study", "Barakat", 2006, pmid=16446331, doi="10.1200/JCO.2005.02.8464") + ".",
    ("Oestrogen vs placebo:", [
        "Recurrence 14 (2.3%) vs 12 (1.9%); deaths from endometrial cancer 5 (0.8%) vs 4 (0.6%); new cancers 8 (1.3%) vs 10 (1.6%).",
        "41.1% of the oestrogen group took it for the whole treatment period.",
    ]),
    "Conclusion: because it was incomplete, the trial can neither prove nor exclude that oestrogen is safe. Recurrence was low overall (2.1%).",
], read=[("MSK abstract", "https://synapse.mskcc.org/synapse/works/29307"), ("theMednet abstract", "https://themednet.org/publications/randomized-double-blind-trial-of-estrogen-replacement-therapy-versus-placebo-in-stage-i-or-ii-endometrial-cancer-a-gynecologic-oncology-group-study"),
         ("Report on accrual (Relias Media)", "https://www.reliasmedia.com/articles/127230-randomized-double-blind-trial-of-estrogen-replacement-therapy-vs-placebo-in-stage-i-or-ii-endometrial-cancer")],
   tags=["Stopped early"])

ACS26 = E("United States, 2026 estimates (American Cancer Society)", "newer figures than the 44,000 cases and 7,500 deaths above", [
    "About 68,270 new cancers of the uterine body and 14,450 deaths. These include uterine sarcomas (up to 10% of cases).",
    "Mortality rose 1.6% a year from 2014 to 2023. Incidence has levelled off overall, but rose 1.8-2.6% a year from 2013 to 2022 in groups other than White women.",
    "Death rate 9.0 per 100,000 in Black women vs 4.6 in White women.",
    "Average age at diagnosis 60; about 68% are found at an early stage.",
], read=[("American Cancer Society, January 2026", "https://www.cancer.org/cancer/types/endometrial-cancer/about/key-statistics.html")])

BOXES = [
    (OV, "after:Epidemiology", "Epidemiology: 2026 figures", "", [ACS26]),
    (OV, "after:Work-Up", "Follow-up after treatment", "", [TOTEM]),
    (OV, "after:Pathology", "Molecular classification", "", [PROMISE, RAFFONE, TCGA]),
    (OV, "after:Treatment_Overview", "Hormones: progestin instead of surgery, and oestrogen after surgery", "", [FERTILITY, GOG137]),
    (OV, "after:Lymphadenectomy", "Lymph nodes: does removing them help? (2017-2026)", "", [COCHRANE_LND, NODE_PROGRESS]),
    (OV, "after:Lymphadenectomy", "Sentinel lymph nodes", "", [ALICE, SLN_MA, FIRES, SENTOR, SHREC, NAGAR, TRSGO, SENTIENDO, HELGERS, LOWVOL]),
    (OV, "after:Types_of_Surgery", "Minimally invasive surgery: survival results (2017-2026)", "", [LACE, COCHRANE_MIS, DUTCH_LT, ROMANHY]),
    (STAGE, "after:Current_staging", "FIGO 2023 and the molecular class", "", [FIGO_MOL]),
    (STAGE, "after:Current_staging", "FIGO 2023 compared with FIGO 2009", "", [VALID, ZHAO23M]),
    (STAGE, "after:Current_staging", "Which staging edition is in use?", "", [STATUS]),
]
NAMES = {
    OV: ["Epidemiology 2026", "TOTEM", "ProMisE", "TCGA", "prognosis by molecular class", "feMMe and progestin trials", "GOG-137", "Cochrane lymphadenectomy 2017",
         "sentinel nodes (ALICE, FIRES, SENTOR, SHREC, SENTI-ENDO, TRSGO-SLN-009, Cochrane 2021, survival meta-analyses 2025)", "low-volume nodal disease",
         "nodal trials in progress", "LACE", "Cochrane laparoscopy 2018", "Dutch TLH vs TAH long-term", "ROMANHY"],
    STAGE: ["FIGO 2023 molecular annotation", "FIGO 2023 validation cohorts", "AJCC, UICC, UK and NCCN status"],
}
UNREADABLE = [
    "UICC TNM 9th edition: only the UICC announcement was read, not the book, so its corpus uteri chapter is not confirmed.",
    "TOTEM: read in the abstract and the ASCO Post report of the paper, not in the paper itself; quality of life not reported there.",
    "Schwameis 2023 and Gravbrot 2024: abstracts only.",
    "GOG-137: abstract only. It prints 9 deaths (3.1%) in the placebo arm, which does not fit 618 women, so total deaths per arm are left out of the entry.",
    "feMMe: abstract only. The arm sizes printed there (35, 36, 47) add up to 118, not 165, so they are left out of the entry.",
    "Randomised trial of robotic surgery (PMID 39181495): not read, no entry.",
    "Dutch TLH vs TAH long-term results: abstract only.",
]
NO_RESULTS = [
    "ALICE (NCT03366051), sentinel nodes vs lymphadenectomy, high risk: morbidity reported, 3-year disease-free survival not (IGCS 2026).",
    "ECLAT (AGO-OP.6, NCT03438474), lymphadenectomy vs none, 640 planned: enrolling.",
    "JCOG1412 (jRCTs031180269), para-aortic lymphadenectomy: recruitment ended, completion planned June 2029.",
    "SELYE (KGOG 2029, NCT04845828), SNEC (NCT04276532) and INSEC (ChiCTR1900023161), sentinel nodes vs lymphadenectomy: no results.",
    "ENDO-3 (NCT04073706), sentinel nodes vs no node surgery, 760 planned: recruiting in October 2025.",
    "STATEC (NCT02566811): stopped after 49 patients, no results.",
]
_A = "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD007585.pub4"
_W = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2773219/"
CORRECTIONS = {
    OV: [
        "Lymph node dissection: the Treatment Overview says that complete dissection &quot;is both diagnostic and improves survival&quot;, and the Lymphadenectomy section calls it &quot;therapeutic (for improved survival)&quot;, citing SEER data and other series. "
        "The two randomised trials described lower on the same page (ASTEC and the Italian trial) found no survival benefit; pooled overall survival HR 1.07 (95% CI 0.81-1.43). Those trials tested pelvic lymphadenectomy against none in presumed stage I disease. They did not test sampling against full dissection, so that sentence still stands. Source: "
        + a(_A, "Cochrane review 2017") + ".",
        "GOG LAP2: the text says 1682 patients were randomised. The paper gives 2,616 randomised (laparoscopy 1,696, laparotomy 920). 1,682 is the number who had surgery in the laparoscopy arm (909 in the laparotomy arm). Source: "
        + a(_W, "PMC full text") + ".",
    ],
}
ORIGINAL_ERRORS = [
    "Endometrium/Overview, Treatment Overview and Lymphadenectomy: complete lymph node dissection 'improves survival'. ASTEC and the Italian trial on the same page found no benefit; Cochrane 2017 pooled OS HR 1.07 (95% CI 0.81-1.43) (" + a(_A, "Cochrane") + "). 'There are no randomized trials to compare LN sampling vs. full LND' is literally still right: the trials compared dissection with none.",
    "Endometrium/Overview, GOG LAP2: 1682 randomised. The paper gives 2,616 (1,696 vs 920); 1,682 is the laparoscopy arm that had surgery (" + a(_W, "PMC full text") + ").",
    "Endometrium/Overview, Epidemiology: 44K cases and 7.5K deaths are old; 2026 estimates are 68,270 and 14,450 (American Cancer Society). Outdated, not an error.",
]
