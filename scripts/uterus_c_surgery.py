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
    "PLACEHOLDER_DUTCH",
])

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

BOXES = [
    (OV, "after:Lymphadenectomy", "Lymph nodes: does removing them help? (2017-2026)", "", [COCHRANE_LND, NODE_PROGRESS]),
    (OV, "after:Lymphadenectomy", "Sentinel lymph nodes", "", [ALICE, SLN_MA, FIRES, SENTOR, SHREC, NAGAR, TRSGO, SENTIENDO, HELGERS, LOWVOL]),
    (OV, "after:Types_of_Surgery", "Minimally invasive surgery: survival results (2017-2026)", "", [LACE, COCHRANE_MIS, DUTCH_LT, ROMANHY]),
]
NAMES = {OV: []}
UNREADABLE = []
NO_RESULTS = []
ORIGINAL_ERRORS = []
