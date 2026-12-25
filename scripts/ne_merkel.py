"""Merkel cell carcinoma (page Merkel): staging, SLNB, postoperative/nodal/definitive RT, dose and
fractionation, immunotherapy, surveillance and guidelines. Sources read 25 December 2026; audit notes in
/home/claude/work/notes/ne_merkel.md. Merged by gen_neuroendocrine.py."""
from neoro_lib import E, S, G, HTML, a, wiki
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Merkel"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
SYST = "Systematic review"


def T(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


# ------------------------------------------------------------------ staging
HARMS_CIT = ("Harms KL, et al. Ann Surg Oncol 2016;23(11):3564-3571." + sp(PL("Analysis of Prognostic Factors from 9387 Merkel Cell Carcinoma Cases Forms the Basis for the New 8th Edition AJCC Staging System", "Harms", 2016, pmid=27198511)))
STAGING = HTML("after:Staging",
    "<h4>AJCC/UICC 8th edition (still current in 2026)</h4>"
    "<p>The 8th edition separates clinical from pathological stage groups and moves clinically detected nodal disease with an unknown primary from IIIB to IIIA. "
    "The American College of Surgeons list of current staging systems for 2026 still gives the 8th edition for Merkel cell carcinoma.</p>"
    + T("TNM categories, 8th edition", ["Category", "Definition"], [
        ["T0 / Tis", "No evidence of primary tumour / in situ"],
        ["T1", "2 cm or less in greatest dimension"],
        ["T2", "More than 2 cm, not more than 5 cm"],
        ["T3", "More than 5 cm"],
        ["T4", "Invades deep extradermal structures (cartilage, skeletal muscle, fascia or bone)"],
        ["cN1 / cN2 / cN3", "Regional node metastasis / in-transit metastasis without node metastasis / in-transit metastasis with node metastasis"],
        ["pN1a(sn)", "Microscopic (clinically occult) node metastasis found by sentinel node biopsy"],
        ["pN1a", "Microscopic (clinically occult) node metastasis found at node dissection"],
        ["pN1b", "Macroscopic (clinically apparent) node metastasis"],
        ["pN2 / pN3", "In-transit metastasis without / with node metastasis"],
        ["M1a / M1b / M1c", "Skin, subcutaneous tissue or non-regional nodes / lung / other sites"],
    ])
    + T("Stage groups and 5-year overall survival in the 9387-patient National Cancer Database analysis behind the 8th edition",
        ["Stage", "Clinical", "5-year OS", "Pathological", "5-year OS"], [
        ["I", "T1 N0", "45.0%", "T1 N0", "62.8%"],
        ["IIA", "T2-3 N0", "30.9%", "T2-3 N0", "54.6%"],
        ["IIB", "T4 N0", "27.3%", "T4 N0", "34.8%"],
        ["III", "Any T, N1-3", "-", "(split into IIIA and IIIB)", "-"],
        ["IIIA", "-", "-", "T1-4 N1a(sn) or N1a; T0 N1b", "40.3%"],
        ["IIIB", "-", "-", "T1-4 N1b, N2 or N3", "26.8%"],
        ["IV", "M1", "-", "M1", "-"],
    ])
    + "<p>By extent of disease, 5-year OS was 51% for local, 35% for nodal and 14% for distant disease. " + HARMS_CIT + "</p>"
    '<p class="src">Read at: ' + a("https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets/merkel-cell-carcinoma-of-skin", "NHS England staging sheet, 8th edition") + "; "
    + a(PMC + "PMC8881989", "Harms 2016 (PMC)") + "; "
    + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging systems 2026 (PDF)") + "</p>")

# ------------------------------------------------------------------ SLNB
SLNB = S("after:Lymph_Node_Assessment", "Sentinel node biopsy: false negatives and its use to guide radiotherapy", [
    E("Sentinel node accuracy cohort (2021)", "outcome after sentinel node biopsy, clinically node-negative disease", [
        "525 patients. False-negative rate 14.3%; negative predictive value 92.2%.",
        "Ann Surg Oncol 2021;28(12):6995-7003." + sp(PL("Sentinel node biopsy in Merkel cell carcinoma, false negative", "x", 2021, pmid=33890195)),
    ], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/33890195/")], tags=[RETRO, ABS]),
    E("UCSF (Ahmad 2021)", "adjuvant RT guided by sentinel node status, cN0", [
        "57 cN0 patients; 42 had a negative sentinel node.",
        "Ahmad TR, et al. Should sentinel lymph node biopsy status guide adjuvant radiation therapy in patients with Merkel cell carcinoma? Adv Radiat Oncol 2021;6(6):100764."
        + sp(PL("Should Sentinel Lymph Node Biopsy Status Guide Adjuvant Radiation Therapy in Patients With Merkel Cell Carcinoma?", "Ahmad", 2021, pmid=34485762)),
        "Sentinel node negative and RT to the primary site only: 4-year disease-specific survival 100%.",
        "Sentinel node negative and wide excision only: 6 of 9 (67%) relapsed, half of them locally.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/34485762/"), ("DOAJ record", "https://doaj.org/article/8d746a10dbd744c08b93664ece73a88d")], tags=[RETRO, ABS]),
], intro="No randomised trial has compared sentinel node biopsy with observation or with elective nodal irradiation. The randomised trial of regional RT (Jouary 2012) is under Postoperative RT below.")

# ------------------------------------------------------------------ postoperative RT
JOUARY = E("French multicentre trial (Jouary 2012)", "regional nodal RT vs observation of the nodes in stage I; all had wide excision and tumour-bed RT", [
    "Randomised, open; planned 210 patients, stopped early for poor recruitment at 83 (39 vs 44). Endpoints: OS and probability of regional recurrence. The only randomised radiotherapy trial in Merkel cell carcinoma in a 2026 systematic review of skin cancer trials.",
    "Jouary T, Leyral C, Dreno B, et al. Adjuvant prophylactic regional radiotherapy versus observation in stage I Merkel cell carcinoma: a multicentric prospective randomized study. Ann Oncol 2012;23(4):1074-1080." + sp(PL("Adjuvant prophylactic regional radiotherapy versus observation in stage I Merkel cell carcinoma: a multicentric prospective randomized study", "Jouary", 2012, pmid=21750118)),
    "Regional recurrence 0/39 (0%) with nodal RT vs 7/44 (16.7% as reported in the abstract), p=0.007.",
    "OS 92% vs 93% (p=0.989); PFS not different (p=0.4). Nodal RT was well tolerated. Dose and follow-up not read.",
    "Conclusion: regional RT lowered regional recurrence; no survival benefit could be shown.",
], read=[("theMednet abstract", "https://www.themednet.org/publications/adjuvant-prophylactic-regional-radiotherapy-versus-observation-in-stage-i-merkel-cell-carcinoma-a-multicentric-prospective-randomized-study"),
         ("systematic review of randomised skin cancer RT trials (PMC)", PMC + "PMC13693345")], tags=["Randomised", ABS])

PETRELLI = E("Petrelli 2019", "surgery with vs without adjuvant RT", [
    "29 studies, 17,179 patients.",
    "Petrelli F, et al. Adjuvant radiotherapy for Merkel cell carcinoma: a systematic review and meta-analysis. Radiother Oncol 2019;134:211-219." + sp(PL("Adjuvant radiotherapy for Merkel cell carcinoma: A systematic review and meta-analysis", "Petrelli", 2019, pmid=31005218, doi="10.1016/j.radonc.2019.02.015")),
    "OS HR 0.81 (95% CI 0.75-0.86), p&lt;0.001. DFS HR 0.45 (0.32-0.62), p&lt;0.001.",
    "Locoregional DFS HR 0.30 (0.22-0.42); local DFS HR 0.21 (0.14-0.33); distant DFS HR 0.79 (0.49-1.14).",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/31005218/")], tags=[META, ABS])

MBOUS = E("Mbous 2025", "surgery with vs without adjuvant RT (part of a review of all treatments for early-stage disease)", [
    "49 randomised and non-randomised studies, 46,215 patients, in the whole meta-analysis.",
    "Mbous YPV, et al. Effectiveness and safety of treatments for early-stage Merkel cell carcinoma: a systematic review and meta-analysis of randomized and non-randomized studies. Cancer Med 2025." + sp(PL("Effectiveness and Safety of Treatments for Early-Stage Merkel Cell Carcinoma: A Systematic Review and Meta-Analysis of Randomized and Non-Randomized Studies", "Mbous", 2025, doi="10.1002/cam4.70553")),
    "OS HR 0.78 (95% CI 0.62-0.99), I2 94%. DFS HR 0.35 (0.13-0.93), I2 86.8%. Disease-specific survival HR 0.58 (0.24-1.40), I2 94.0%.",
    "Local recurrence HR 1.52 (0.37-6.19), I2 93.9%; regional recurrence HR 0.41 (0.09-1.78), I2 98.9%.",
    "The authors rate the certainty of evidence as low to moderate.",
], read=[("PMC full text", PMC + "PMC11696246/")], tags=[META])

HASAN = E("Hasan 2013", "observation vs postoperative RT vs postoperative chemoradiotherapy", [
    "34 studies, 4475 patients; pooled rates, not a formal meta-analysis; no heterogeneity statistic given.",
    "Hasan S, Liu L, Triplet J, et al. The role of postoperative radiation and chemoradiation in Merkel cell carcinoma: a systematic review of the literature. Front Oncol 2013;3:276." + sp(PL("The Role of Postoperative Radiation and Chemoradiation in Merkel Cell Carcinoma: A Systematic Review of the Literature", "Hasan", 2013, doi="10.3389/fonc.2013.00276")),
    "3-year local control 20% vs 65% vs 67% (p&lt;0.001); 3-year OS 56% vs 70% vs 73%. Median OS 44 months with observation vs 64 months with RT.",
    "No significant difference between RT and chemoradiotherapy on any measure.",
], read=[("PMC full text", PMC + "PMC3827544/")], tags=[SYST])

BHATIA = E("NCDB (Bhatia 2016)", "surgery plus RT vs surgery alone, by stage; adjuvant chemotherapy also analysed", [
    "National Cancer Data Base, 6908 cases: stage I 3369, stage II 1474, stage III 2065.",
    "Bhatia S, Storer BE, Iyer JG, et al. J Natl Cancer Inst 2016;108(9):djw042." + sp(PL("Adjuvant Radiation Therapy and Chemotherapy in Merkel Cell Carcinoma: Survival Analyses of 6908 Cases From the National Cancer Data Base", "Bhatia", 2016, pmid=27245173, doi="10.1093/jnci/djw042")),
    "OS with RT: stage I HR 0.71 (95% CI 0.64-0.80), p&lt;0.001; stage II HR 0.77 (0.66-0.89), p&lt;0.001; stage III HR 0.98 (0.86-1.12), p=0.80.",
    "OS with chemotherapy: stage I HR 0.79 (0.60-1.05); stage II 1.14 (0.89-1.45); stage III 0.97 (0.85-1.12).",
], read=[("PMC full text", PMC + "PMC6059142/"), ("UTMB record", "https://researchexperts.utmb.edu/en/publications/adjuvant-radiation-therapy-and-chemotherapy-in-merkel-cell-carcin/")], tags=[REG])

YAGHI = E("NCDB (Yaghi 2022)", "RT vs no RT, and wide vs narrow excision margins", [
    "Yaghi M, Benedetto P, Greskovich J, et al. JAAD Int 2022;9:128-136." + sp(PL("Merkel cell carcinoma: Epidemiology, disease presentation, and current clinical practice outcomes", "Yaghi", 2022, pmid=36262427, doi="10.1016/j.jdin.2022.06.004")),
    "OS, multivariable: RT HR 0.608 (95% CI 0.424-0.873), p=0.007; wide-margin excision HR 0.577 (0.403-0.826), p=0.003.",
], read=[("PMC full text", PMC + "PMC9574710")], tags=[REG])

TARAB = E("Seattle, margins (Tarabadkar 2021)", "excision margin 1 cm or less vs more than 1 cm, with and without adjuvant RT", [
    "188 patients without clinical nodal disease; 140 had surgery plus RT, 48 surgery alone.",
    "Tarabadkar ES, Fu T, Lachance K, et al. J Am Acad Dermatol 2021;84(2):340-347." + sp(PL("Narrow excision margins are appropriate for Merkel cell carcinoma when combined with adjuvant radiation", "Tarabadkar", 2021, pmid=32711093, doi="10.1016/j.jaad.2020.07.079")),
    "Surgery alone: local recurrence 7/35 (20%) with margins of 1 cm or less vs 0/13 with wider margins (p=0.049).",
    "With RT: 1/70 vs 1/70 (p=0.56). Overall 1% with RT vs 15% without (p=0.001).",
], read=[("PMC full text", PMC + "PMC7855019")], tags=[RETRO])

LOWRISK = E("Seattle, low-risk stage I (Bierma 2024)", "postoperative RT vs surgery alone, low-risk pathological stage I", [
    "147 patients, 79 with RT and 68 without. 5-year local recurrence 0% vs 9.5% (p=0.004).",
    "Head and neck primaries: 0% vs 21% (p=0.034). No local recurrences outside the head and neck in either group.",
    "Bierma M, et al. Adv Radiat Oncol 2024;101364." + sp(PL("Postoperative Radiation Therapy Is Indicated for Low-Risk Pathologic Stage I Merkel Cell Carcinoma of the Head and Neck Region but Not for Other Locations", "Bierma", 2024, pmid=38189056, doi="10.1016/j.adro.2023.101364")),
    "Earlier head and neck series (Takagishi 2016, 46 patients, median follow-up 3.7 years): local recurrence 0% with RT vs 26% without (p=0.02).",
], read=[("PMC full text", PMC + "pmid/38189056"), ("Takagishi 2016, UTMB record", "https://researchexperts.utmb.edu/en/publications/postoperative-radiation-therapy-is-associated-with-a-reduced-risk/")], tags=[RETRO])

ALEX = E("Seattle, time to RT (Alexander 2024)", "postoperative RT started within vs after 8 weeks", [
    "124 patients (number as given in the ESTRO guideline).",
    "Alexander NA, Schaub SK, Goff PH, et al. J Am Acad Dermatol 2024;90(2):261-268." + sp(PL("Increased risk of recurrence and disease-specific death following delayed postoperative radiation for Merkel cell carcinoma", "Alexander", 2024, pmid=37778663)),
    "5-year locoregional recurrence 28.0% if started after 8 weeks vs 9.2% within 8 weeks (p=0.006).",
    "Death from Merkel cell carcinoma: HR 1.14 for each week of delay (p=0.016).",
], read=[("UTMB record (abstract)", "https://researchexperts.utmb.edu/en/publications/increased-risk-of-recurrence-and-disease-specific-death-following/"), ("ESTRO guideline (PMC)", PMC + "PMC13855220/")], tags=[RETRO, ABS])

KANG = E("Sydney (Kang 2012)", "RT to the primary site or nodes vs none", [
    "62 patients; primary-site dose 46-50 Gy in 2 Gy fractions.",
    "Kang SH, Haydu LE, Goh RYH, Fogarty GB. Radiat Oncol 2012;7:171." + sp(PL("Radiotherapy is associated with significant improvement in local and regional control in Merkel cell carcinoma", "Kang", 2012, doi="10.1186/1748-717X-7-171")),
    "2-year local recurrence-free survival (stage I-II) 89% with primary-site RT vs 36% without (p&lt;0.001); 2-year regional recurrence-free survival 84% with nodal RT vs 43% without (p&lt;0.001).",
    "No significant improvement in disease-specific or overall survival.",
], read=[("PMC full text", PMC + "PMC3494567")], tags=[RETRO])

PORT = S("after:Postoperative_RT", "Postoperative radiotherapy: randomised trial, meta-analyses and registries", [JOUARY, PETRELLI, MBOUS, HASAN, BHATIA, YAGHI, TARAB, LOWRISK, ALEX, KANG],
    intro="No randomised trial has compared tumour-bed RT with no RT after excision. The one randomised trial tested nodal RT on top of tumour-bed RT. The survival comparisons below are non-randomised, so patients selected for RT may differ from the others.")

# ------------------------------------------------------------------ nodal RT vs dissection
WASS = E("Wasserer 2026", "node dissection vs nodal RT vs both, sentinel node-positive stage IIIA", [
    "8 observational studies, 1825 patients; network meta-analysis.",
    "Wasserer S, Foerster Y, Preis S, et al. Survival after lymph node dissection, radiotherapy, and combined treatment in sentinel node-positive stage IIIA Merkel cell carcinoma: a systematic review and meta-analysis. JAAD Int 2026." + sp(PL("Survival after lymph node dissection, radiotherapy, and combined treatment in sentinel node-positive stage IIIA Merkel cell carcinoma: A systematic review and meta-analysis", "Wasserer", 2026, pmid=42861082, doi="10.1016/j.jdin.2026.06.025")),
    "3-year overall and Merkel-specific survival, pooled: 69% (95% CI 62-77) with RT vs 61% (55-68) without. OS alone (1409 patients): RR 1.03 (0.87-1.22), not significant.",
    "1-year survival against dissection alone: dissection plus RT RR 1.02 (0.95-1.10); RT alone RR 1.03 (0.95-1.11).",
    "Network heterogeneity I2 39% at 1 year and 14% at 5 years; the 3-year value is printed as 71% in one place and 57.4% in another. Certainty rated low to very low. The effect of RT on nodal recurrence could not be pooled.",
], read=[("PMC full text", PMC + "PMC13654037"), ("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/42861082/")], tags=[META])

MA = E("NCDB (Ma 2023)", "node dissection vs nodal RT vs both, clinically node-negative, pathologically node-positive", [
    "962 patients, 2012-2019: dissection 606, RT 173, both 183.",
    "Ma KL, Sharon CE, Tortorello GN, et al. Radiation, lymph node dissection, or both: management of lymph node micrometastases from Merkel cell carcinoma. Ann Surg Oncol 2023." + sp(PL("Radiation, Lymph Node Dissection, or Both: Management of Lymph Node Micrometastases from Merkel Cell Carcinoma", "Ma", 2023, pmid=37106277, doi="10.1245/s10434-023-13437-z")),
    "OS: RT vs dissection HR 0.842 (95% CI 0.621-1.142), p=0.269; both vs dissection HR 1.029 (0.775-1.367), p=0.844.",
    "Use of RT alone rose from 10% in 2016 to 31.8% in 2019.",
], read=[("PubMed abstract", "https://www.pubmed.gov/37106277/")], tags=[REG, ABS])

LEE = E("Michigan (Lee 2019)", "completion dissection vs nodal RT for a positive sentinel node", [
    "163 patients (dissection 137, RT 26); median follow-up 1.9 years.",
    "Lee JS, Durham AB, Bichakjian CK, et al. Ann Surg Oncol 2019;26(2):386-394." + sp(PL("Completion Lymph Node Dissection or Radiation Therapy for Sentinel Node Metastasis in Merkel Cell Carcinoma", "Lee", 2019, pmid=30556118, doi="10.1245/s10434-018-7072-7")),
    "5-year, dissection vs RT: Merkel-specific survival 71% vs 64% (p=1.0); DFS 52% vs 61% (p=0.8); nodal recurrence-free 76% vs 91% (p=0.3); distant recurrence-free 65% vs 75% (p=0.3).",
    "Positive non-sentinel nodes at dissection: Merkel-specific survival 39% vs 87% without (p&lt;0.001).",
], read=[("Duke record (abstract)", "https://scholars.duke.edu/publication/1556349")], tags=[RETRO, ABS])

FANG = E("Seattle (Fang 2010)", "nodal RT alone vs dissection, node-positive disease", [
    "50 patients.",
    "Fang LC, Lemos B, Douglas J, et al. Radiation monotherapy as regional treatment for lymph node-positive Merkel cell carcinoma. Cancer 2010;116(7):1783-1790." + sp(PL("Radiation monotherapy as regional treatment for lymph node-positive Merkel cell carcinoma", "Fang", 2010, pmid=20162707)),
    "Microscopic nodes: regional control 100% with RT alone (n=19) and with dissection with or without RT (n=7), median follow-up 18 months.",
    "Palpable nodes: 2-year regional recurrence-free survival 78% with RT alone (n=9) vs 73% with dissection plus RT (n=15), p=0.8.",
], read=[("PMC full text", PMC + "PMC9439996")], tags=[RETRO])

ANDR = E("Washington University (Andruska 2021)", "nodal RT (definitive or adjuvant) vs none, locally advanced disease", [
    "72 patients.",
    "Andruska N, et al. Radiother Oncol 2021;155:246-253." + sp(PL("Regional lymph node irradiation in locally advanced Merkel cell carcinoma reduces regional and distant relapse and improves disease-specific survival", "Andruska", 2021)),
    "Nodal RT: regional recurrence-free survival HR 0.07 (95% CI 0.01-0.40), p=0.003; distant recurrence-free survival HR 0.28 (0.11-0.76), p=0.01; DFS HR 0.23 (0.09-0.58), p=0.002; disease-specific survival HR 0.23 (0.06-0.90), p=0.03.",
], read=[("Washington University record (abstract)", "https://profiles.wustl.edu/en/publications/regional-lymph-node-irradiation-in-locally-advanced-merkel-cell-c/")], tags=[RETRO, ABS])

NODAL = S("after:Postoperative_RT", "Node-positive disease: nodal radiotherapy vs node dissection", [WASS, MA, LEE, ANDR, FANG],
    intro="No randomised trial has compared nodal RT with node dissection.")

# ------------------------------------------------------------------ definitive RT
GUNA = E("Gunaratne 2017", "definitive RT to primary and nodal sites", [
    "Gunaratne DA, Howle JR, Veness MJ. Definitive radiotherapy for Merkel cell carcinoma confers clinically meaningful in-field locoregional control: a review and analysis of the literature. J Am Acad Dermatol 2017;77(1):142-148.e1." + sp(PL("Definitive radiotherapy for Merkel cell carcinoma confers clinically meaningful in-field locoregional control: A review and analysis of the literature", "Gunaratne", 2017, pmid=28495499, doi="10.1016/j.jaad.2017.02.015")),
    "In-field recurrence 11.7% by site and 14.3% by patient; regional sites 16.3% vs primary sites 7.6% (p=0.02).",
    "Mean dose 48.7 Gy (primary) and 49.4 Gy (regional); no association between dose and recurrence.",
], read=[("journal abstract (EM-Consulte)", "https://www.em-consulte.com/article/1187026/article/definitive-radiotherapy-for-merkel-cell-carcinoma-")], tags=[SYST, ABS])

PATEL = E("Patel 2018", "RT for inoperable disease, pooled individual cases", [
    "68 patients.",
    "Dermatol Pract Concept 2018." + sp(PL("Radiotherapy for inoperable Merkel cell carcinoma: a systematic review and pooled analysis", "Patel", 2018, pmid=29785334, doi="10.5826/dpc.0802a15")),
    "Stage I-II, local RT (n=24): 6 (25%) relapsed and 1 (4%) died of the disease. Stage I-II, local and regional RT (n=24): 5 (21%) and 2 (8%). Stage III (n=20): 12 (60%) and 7 (35%).",
], read=[("Weill Cornell record", "https://vivo.weill.cornell.edu/display/pubid29785334"), ("PMC full text", PMC + "PMC5955084")], tags=[SYST])

DUBOIS = E("Lille (Dubois 2021)", "RT alone vs surgery plus RT, early stage", [
    "84 patients: RT alone 53, surgery plus RT 31.",
    "Dubois M, Abi Rached H, Escande A, et al. Outcome of early stage Merkel carcinoma treated by exclusive radiation: a study of 53 patients. Radiat Oncol 2021;16:90." + sp(PL("Outcome of early stage Merkel carcinoma treated by exclusive radiation: a study of 53 patients", "Dubois", 2021, pmid=33990201, doi="10.1186/s13014-021-01815-4")),
    "Adjusted: DFS HR 1.03 (95% CI 0.50-2.13); OS HR 1.05 (0.42-2.61); local relapse subdistribution HR 1.47 (0.31-7.07); nodal relapse 0.72 (0.15-3.44). No significant difference, with wide intervals.",
], read=[("PMC full text", PMC + "PMC8120723")], tags=[RETRO])

DEF = S("after:Postoperative_RT", "Definitive radiotherapy without surgery", [GUNA, PATEL, DUBOIS],
    intro="No randomised trial has compared definitive RT with surgery.")

# ------------------------------------------------------------------ dose
HUYNH = E("Seattle, 8 Gy x1 (Huynh 2026)", "observation vs conventional RT vs a single 8 Gy fraction after excision, stage I-II", [
    "307 patients at one centre: observation 108, conventional RT 156, single fraction 43 (median follow-up 3.3 years). The groups differed in stage: pathological or clinical stage II in about 7%, 32% and 19%.",
    "Huynh ET, et al. J Am Acad Dermatol 2026;95(5):1352-1361." + sp(PL("One dose of adjuvant 8 Gray postoperative radiotherapy for Merkel cell carcinoma excised with narrow margins: low toxicity and comparable efficacy to conventional radiotherapy", "Huynh", 2026, pmid=42476365)),
    "3-year local control 91.0% (95% CI 83.8-94.9) with observation, 97.4% (93.2-99.0) with conventional RT (p&lt;0.001 vs observation), 100% (90.6-100) with 8 Gy (p=0.012 vs observation).",
    "Adverse events after 8 Gy in 21%, all grade 1.",
], read=[("PMC full text", PMC + "PMC13549954/")], tags=[RETRO])

COOK = E("Seattle, 8 Gy x1 in the head and neck (Cook 2020)", "single postoperative 8 Gy fraction", [
    "12 patients, stage I-II; median follow-up 19 months.",
    "Cook MM, Schaub SK, Goff PH, et al. Adv Radiat Oncol 2020;5(6):1248-1254." + sp(PL("Postoperative, Single-Fraction Radiation Therapy in Merkel Cell Carcinoma of the Head and Neck", "Cook", 2020, pmid=32838069, doi="10.1016/j.adro.2020.07.003")),
    "No in-field recurrence (95% CI 0-26.5%); one out-of-field nodal recurrence, salvaged. No toxicity above grade 1.",
    "A letter in reply (Barker 2021) points to an earlier abstract with in-field recurrence in 3 of 23 treated volumes (13%)." + sp(PL("letter", "Barker", 2021, pmid=34195496)),
], read=[("PMC full text", PMC + "PMC7373007"), ("letter (PMC)", PMC + "PMC8233459")], tags=[RETRO])

LIU = E("Dana-Farber (Liu 2022)", "hypofractionated vs conventional curative RT", [
    "241 patients: conventional 193 (median follow-up 65.1 months), hypofractionated 50 (25.0 months); figures as printed, a few patients seem to be counted twice. Total dose below 50 Gy (2 Gy equivalent) in 58.0% of hypofractionated and 5.2% of conventional courses.",
    "Liu KX, et al. Radiother Oncol 2022;173:32-40." + sp(PL("Characterization of clinical outcomes after shorter course hypofractionated and standard-course radiotherapy for stage I-III curatively-treated Merkel cell carcinoma", "Liu", 2022, pmid=35595174, doi="10.1016/j.radonc.2022.05.012")),
    "2-year in-field locoregional recurrence 1.1% conventional vs 4.1% hypofractionated (p=0.114); Merkel-specific survival 84.7% vs 86.6% (p=0.743).",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/35595174/")], tags=[RETRO, ABS])

KARKI = E("US Veterans (Karki 2026)", "radiation dose and local control", [
    "324 patients, 618 sites (386 microscopic, 232 gross disease).",
    "Karki S, et al. No association between radiation dose and clinical outcomes in Merkel cell carcinoma in the veteran population. Adv Radiat Oncol 2026." + sp(PL("No Association Between Radiation Dose and Clinical Outcomes in Merkel Cell Carcinoma in the Veteran Population", "Karki", 2026, doi="10.1016/j.adro.2026.102029")),
    "5-year local progression-free probability 94.0% overall, 86% for gross disease.",
    "Dose and local progression: HR 0.99 (95% CI 0.97-1.01), p=0.22; multivariable HR 1.00 (0.97-1.02), p=0.67.",
], read=[("PMC full text", PMC + "PMC13092482/")], tags=[REG])

TAI = E("Canadian and international database (Tai 2025)", "local recurrence by dose (EQD2)", [
    "949 patients, 1982-2015; 171 irradiated stage I-II patients without chemotherapy in the dose analysis.",
    "Tai P, et al. Merkel-cell carcinoma: local recurrence rate versus radiation dose study from a 949-patient database. Curr Oncol 2025;32(4):202." + sp(PL("Merkel-Cell Carcinoma: Local Recurrence Rate Versus Radiation Dose Study from a 949-Patient Database", "Tai", 2025, doi="10.3390/curroncol32040202")),
    "Adjuvant RT: 18.8% (6/32) below 50 Gy vs 12.8% (12/124) at 50 Gy or more, p=0.15.",
    "Definitive RT: 3/13 (23.1%) below 50 Gy vs 1/8 (12.5%) at 50 Gy or more. The paper prints p=0.0004, which does not fit such small numbers.",
], read=[("PMC full text", PMC + "PMC12026359")], tags=[REG])

IYER = E("Seattle, palliative 8 Gy x1 (Iyer 2015)", "single 8 Gy fraction for metastatic tumours", [
    "26 patients, 93 tumours.",
    "Iyer JG, Parvathaneni U, Gooley T, et al. Single-fraction radiation therapy in patients with metastatic Merkel cell carcinoma. Cancer Med 2015;4(8):1161-1170." + sp(PL("Single-fraction radiation therapy in patients with metastatic Merkel cell carcinoma", "Iyer", 2015, pmid=25908228, doi="10.1002/cam4.458")),
    "Objective response in 94% of measurable tumours (86/92), complete in 45%. No in-field progression in 77% (69/89), median follow-up 277 days in living patients.",
], read=[("PMC full text", PMC + "PMC4559027")], tags=[RETRO])

DOSE = S("after:Postoperative_RT", "Dose, hypofractionation and single 8 Gy", [HUYNH, COOK, LIU, KARKI, TAI, IYER],
    intro="No randomised trial has compared doses or fractionation schedules. The dose table in the guideline comparison, after the Chemotherapy + RT section, sets out the recommended doses.")

# ------------------------------------------------------------------ immunotherapy, randomised
STAMP = E("STAMP (ECOG-ACRIN EA6174, USA; NCT03712605)", "adjuvant pembrolizumab for 1 year vs observation after resection; RT allowed in both arms", [
    "Randomised phase III; 293 patients (147 vs 146), October 2018 - July 2024; about 85% stage III. Pembrolizumab 200 mg every 3 weeks x17. Co-primary endpoints RFS and OS; stratified by stage and intended RT.",
    "ESMO 2025, LBA56 (Ann Oncol 2025); update ASCO 2026, LBA9505 (J Clin Oncol 2026;44(17_suppl)). No full paper found.",
    ("First report (median follow-up 40 months):", [
        "RFS HR 0.80 (CI 0.53-1.22; the ASCO Post prints it as a 95% interval in one version and 90% in another), p=0.105; 1-year 83% vs 71%, 2-year 73% vs 66%.",
        "Distant metastasis-free survival HR 0.58 (90% CI 0.35-0.94), p=0.032.",
        "Grade 3 or higher treatment-related events 31% vs 4%; one death from pneumonitis.",
    ]),
    ("Update (median follow-up 47 months):", [
        "RFS p=0.10; distant metastasis-free survival p=0.05; Merkel-specific RFS HR 0.66 (90% CI 0.45-0.96), p=0.032 (2-year 77% vs 67%). No OS difference so far.",
    ]),
    ("By radiotherapy (treatment not randomised):", [
        "No adjuvant RT (79 vs 80): RFS HR 0.62 (90% CI 0.37-1.02), p=0.056 (first report).",
        "Any RT (131 vs 123): Merkel-specific RFS p=0.039. RT finished before randomisation (68 vs 65): RFS p=0.014, distant metastasis-free survival p=0.004. RT given concurrently: no effect of pembrolizumab.",
    ]),
    "Conclusion of the investigators: not for routine use; may be considered in patients at high risk of distant spread.",
], read=[("ASCO Post, October 2025", "https://ascopost.com/news/october-2025/adjuvant-pembrolizumab-in-merkel-cell-carcinoma/"),
         ("ASCO Post, second version", "https://ascopost.com/articles/2025/10-october/adjuvant-pembrolizumab-in-merkel-cell-carcinoma/"),
         ("JNCCN 360", "https://jnccn360.org/advanced-skin-cancers/news/esmo-2025-first-phase-iii-data-on-adjuvant-immunotherapy-in-merkel-cell-carcinoma"),
         ("ECOG-ACRIN results summary (PDF)", "https://ecog-acrin.org/wp-content/uploads/2026/01/EA6174_ClinTrialResultsSumm_EA-Web_v.12Dec2025.pdf"),
         ("touchDERMATOLOGY, ASCO 2026", "https://touchderma.com/cutaneous-oncology-and-oncodermatology/conference-hub/skin-cancer-at-asco-2026-five-late-breaking-studies/")], tags=["Phase III", CONG])

ADAM = E("ADAM (NCT03271372)", "adjuvant avelumab for up to 2 years vs placebo, stage III after surgery and/or RT", [
    "Randomised, double-blind phase III; 100 patients (48 vs 52), 93% with adjuvant RT; avelumab 800 mg per dose on a de-escalating schedule. Primary endpoint RFS; median follow-up 4.2 years.",
    "ASCO 2026, LBA9504. No full paper found.",
    "RFS (16 vs 24 events): stratified HR 0.61 (95% CI 0.32-1.16), p=0.132; adjusted HR 0.54 (0.28-1.05), p=0.069. 1-year RFS 87.2% vs 59.6%.",
    "Relapse only (not prespecified): adjusted HR 0.47 (0.23-0.94). Distant metastasis-free survival HR 0.93 (0.44-1.97).",
    "OS HR 2.37 (0.73-7.73), 9 vs 5 deaths; disease-specific survival HR 1.81 (0.43-7.55), 5 vs 3 events.",
    "Grade 3-4 treatment-related events 15% vs 0%.",
], read=[("touchDERMATOLOGY, ASCO 2026", "https://touchderma.com/cutaneous-oncology-and-oncodermatology/conference-hub/skin-cancer-at-asco-2026-five-late-breaking-studies/"),
         ("JNCCN 360", "https://jnccn360.org/advanced-skin-cancers/news/adjuvant-avelumab-reduced-relapse-risk-in-stage-iii-merkel-cell-carcinoma/"),
         ("OncLive", "https://www.onclive.com/view/adjuvant-avelumab-numerically-improves-rfs-in-high-risk-merkel-cell-carcinoma")], tags=["Phase III", CONG])

ADMECO = E("ADMEC-O (Germany and the Netherlands; NCT02196961)", "adjuvant nivolumab for 1 year vs observation after complete resection", [
    "Randomised 2:1, open phase II; 179 patients (118 vs 61), 2014-2020, 20 centres; 65% stage III-IV. Nivolumab 480 mg every 4 weeks. Median follow-up 24.3 months.",
    "Becker JC, et al. Adjuvant immunotherapy with nivolumab versus observation in completely resected Merkel cell carcinoma (ADMEC-O): disease-free survival results from a randomised, open-label, phase 2 trial. Lancet 2023;402(10404):798-808." + sp(PL("Adjuvant immunotherapy with nivolumab versus observation in completely resected Merkel cell carcinoma (ADMEC-O): disease-free survival results from a randomised, open-label, phase 2 trial", "Becker", 2023, pmid=37451295, doi="10.1016/S0140-6736(23)00769-9")),
    "DFS HR 0.58 (95% CI 0.30-1.12); 1-year 85% vs 77%, 2-year 84% vs 73%. OS immature (10 vs 6 deaths).",
    "Adjuvant RT was given to 50% in the nivolumab arm and 74% under observation; it was chosen after randomisation, so the arms are not balanced for it.",
    "Grade 3-4 adverse events 42% vs 11%.",
], read=[("TU Dresden record (abstract)", "https://fis.tu-dresden.de/portal/en/publications/adjuvant-immunotherapy-with-nivolumab-versus-observation-in-completely-resected-merkel-cell-carcinoma-admeco(f64f0f6a-78fc-40ad-a610-15eb0c1d4075).html"),
         ("ASCO Post", "https://ascopost.com/articles/2023/08-august/adjuvant-nivolumab-vs-observation-for-patients-with-completely-resected-merkel-cell-carcinoma/")], tags=[RP2, ABS])

ADMEC = E("ADMEC, ipilimumab part (Germany; NCT02196961)", "adjuvant ipilimumab 3 mg/kg every 3 weeks x4 vs observation", [
    "Randomised phase II; 40 patients enrolled, then stopped after a futility analysis. Median follow-up 22.3 months.",
    "Becker JC, et al. ASCO 2018, J Clin Oncol 2018;36(15_suppl):9527. " + a("https://doi.org/10.1200/JCO.2018.36.15_suppl.9527", "doi:10.1200/JCO.2018.36.15_suppl.9527"),
    "DFS HR 1.8 (CI 0.3-10), p=0.48. Adverse events in more than 80% with ipilimumab, about four times as many as under observation.",
    "Conclusion: adjuvant ipilimumab should not be considered.",
], read=[("ASCO abstract", "https://ascopubs.org/doi/10.1200/JCO.2018.36.15_suppl.9527")], tags=[RP2, ABS])

KIM = E("Kim 2022", "nivolumab plus ipilimumab with vs without SBRT, advanced disease", [
    "Randomised phase II; 50 patients (25 vs 25), with or without earlier checkpoint inhibitor. Nivolumab 240 mg every 2 weeks and ipilimumab 1 mg/kg every 6 weeks; SBRT 24 Gy in 3 fractions in week 2. Primary endpoint objective response. Median follow-up 14.6 months.",
    "Kim S, Wuthrick E, Blakaj D, et al. Lancet 2022;400(10357):1008-1019." + sp(PL("Combined nivolumab and ipilimumab with or without stereotactic body radiation therapy for advanced Merkel cell carcinoma: a randomised, open label, phase 2 trial", "Kim", 2022, pmid=36108657)),
    "Response 72% without vs 52% with SBRT (p=0.26). Checkpoint inhibitor-naive 100% (95% CI 82-100); pretreated 31% (15-52).",
    "Pretreated patients: median PFS 4.2 months without vs 2.7 months with SBRT; OS 14.9 vs 9.7 months.",
    "Grade 3-4 treatment-related events 40% without vs 32% with SBRT.",
], read=[("PMC full text", PMC + "PMC9533323")], tags=[RP2])

NCI = E("NCI pembrolizumab-SBRT trial (NCT03304639)", "pembrolizumab with vs without SBRT, advanced disease", [
    "Randomised phase II, closed with 9 patients (pembrolizumab 4, plus SBRT 5); 3 SBRT fractions in cycle 1, median planned total 24 Gy.",
    "Median PFS 7.5 months (95% CI 1.6 to not estimable) vs 5.5 months with SBRT (3.7 to not estimable); response 1/4 vs 2/5. Too small for any conclusion.",
], read=[("ClinicalTrials.gov results", "https://classic.clinicaltrials.gov/ct2/show/results/NCT03304639")], tags=[RP2, "Registry results only"])

IORAND = S('after:Chemotherapy_+_RT', "Immunotherapy: randomised trials", [STAMP, ADAM, ADMECO, ADMEC, KIM, NCI],
    intro="No adjuvant trial has shown an overall survival benefit up to December 2026. I-MAT (Australia and New Zealand, NCT04291885; adjuvant avelumab vs placebo, stage I-III, 120 patients planned) is closed to recruitment ("
          + a("https://www.masc.org.au/active-trials-closed-for-recruitment/", "trial group page") + "); no results were found.")

# ------------------------------------------------------------------ immunotherapy, single arm
JAV = E("JAVELIN Merkel 200 (NCT02155647)", "avelumab 10 mg/kg every 2 weeks, metastatic disease", [
    ("Part A, after chemotherapy (88 patients; median follow-up 65.1 months):", [
        "Response 33.0%, complete 11.4% (earlier analysis). Median OS 12.6 months (95% CI 7.5-17.1); 5-year OS 26% (17-36).",
        "D'Angelo SP, et al. ESMO Open 2021;6(6):100290." + sp(PL("Avelumab in patients with previously treated metastatic Merkel cell carcinoma (JAVELIN Merkel 200): updated overall survival data after >5 years of follow-up", "D'Angelo", 2021, pmid=34715570, doi="10.1016/j.esmoop.2021.100290")),
    ]),
    ("Part B, first line (116 patients; median follow-up 21.2 months):", [
        "Response 39.7% (95% CI 30.7-49.2), complete 16.4%; durable (6 months or more; primary endpoint) 30.2%. Median PFS 4.1 months (1.4-6.1); median OS 20.3 months (12.4 to not estimable). Grade 3 or higher related events 18.1%.",
        "D'Angelo SP, et al. J Immunother Cancer 2021;9(7):e002646." + sp(PL("First-line avelumab in a cohort of 116 patients with metastatic Merkel cell carcinoma (JAVELIN Merkel 200): primary and biomarker analyses of a phase II study", "D'Angelo", 2021, pmid=34301810, doi="10.1136/jitc-2021-002646")),
    ]),
], read=[("part A (PMC)", PMC + "PMC8564559"), ("part B (PMC)", PMC + "PMC8311489")], tags=[SA2])

KN017 = E("KEYNOTE-017 (NCT02267603)", "first-line pembrolizumab 2 mg/kg every 3 weeks for up to 2 years", [
    "50 patients; median follow-up 31.8 months.",
    "Nghiem P, Bhatia S, Lipson EJ, et al. J Immunother Cancer 2021;9(4):e002478." + sp(PL("Three-year survival, correlates and salvage therapies in patients receiving first-line pembrolizumab for advanced Merkel cell carcinoma", "Nghiem", 2021, pmid=33879601, doi="10.1136/jitc-2021-002478")),
    "Response 58% (95% CI 43.2-71.8), complete 30%. Median PFS 16.8 months (4.6-43.4), 3-year PFS 39.1%; 3-year OS 59.4%, median not reached.",
], read=[("Duke repository (abstract)", "https://dukespace.lib.duke.edu/items/2d78d87a-46df-4e66-bb78-4eed15151714")], tags=[SA2, ABS])

KN913 = E("KEYNOTE-913 (NCT03783078)", "first-line pembrolizumab 200 mg every 3 weeks for up to 35 cycles", [
    "55 patients; median follow-up 50.3 months.",
    "Mortier L, Villabona L, Lawrence B, et al. Am J Clin Dermatol 2024;25(6):987-996." + sp(PL("Pembrolizumab for the First-Line Treatment of Recurrent Locally Advanced or Metastatic Merkel Cell Carcinoma: Results from the Single-Arm, Open-Label, Phase III KEYNOTE-913 Study", "Mortier", 2024, pmid=39377880, doi="10.1007/s40257-024-00885-w")),
    "Response 49% (95% CI 35-63), complete 22%, median duration 39.8 months. Median PFS 9.3 months (3-26); median OS 24.3 months (12.4 to not reached).",
    "Grade 3-5 related events 24%, with one death (Guillain-Barre syndrome).",
], read=[("PMC full text", PMC + "PMC11511690")], tags=["Single-arm phase III"])

POD = E("POD1UM-201 (NCT03599713)", "retifanlimab 500 mg every 4 weeks for up to 2 years; only chemotherapy-naive patients after a 2020 protocol amendment", [
    "101 patients, 2019-2021.",
    "Phase II study of retifanlimab in patients with recurrent locally advanced or metastatic Merkel cell carcinoma (POD1UM-201). J Immunother Cancer 2025." + sp(PL("Phase II study of retifanlimab in patients with recurrent locally advanced or metastatic Merkel cell carcinoma (POD1UM-201)", "Morano", 2025)),
    "Response 54.5% (95% CI 44.2-64.4), complete 17.8%. Median PFS 16.0 months (9.0-32.2); 3-year OS 63%, median not reached.",
    "Grade 3 immune-related events 10.9%.",
], read=[("abstract, university library record", "https://library.kab.ac.ug/Record/doaj-art-d31c1df8ab704d1b8d77c76d3449f6a2/Description"), ("OncLive", "https://www.onclive.com/view/retifanlimab-adds-fda-approved-option-to-merkel-cell-carcinoma-treatment-landscape")], tags=[SA2, ABS])

CM358 = E("CheckMate 358, neoadjuvant cohort", "nivolumab 240 mg on days 1 and 15, surgery around day 29, resectable stage IIA-IV", [
    "39 patients treated, 36 operated.",
    "Topalian SL, Bhatia S, Amin A, et al. J Clin Oncol 2020;38(22):2476-2487." + sp(PL("Neoadjuvant Nivolumab for Patients With Resectable Merkel Cell Carcinoma in the CheckMate 358 Trial", "Topalian", 2020, pmid=32324435, doi="10.1200/JCO.20.00201")),
    "Pathological complete response 17/36 (47.2%). RFS after surgery 77.5% at 12 and 68.5% at 24 months; 24-month RFS 88.9% with vs 52.2% without complete response (HR 0.12, 95% CI 0.01-0.93). 24-month OS 79.4%.",
    "8 patients had planned adjuvant RT, 5 of them with a complete response. Grade 3-4 related events 7.7%.",
], read=[("PMC full text", PMC + "PMC7392746"), ("ASCO Post", "https://ascopost.com/news/may-2020/neoadjuvant-nivolumab-for-resectable-merkel-cell-carcinoma/")], tags=[SA2])

BROHL = E("Neoadjuvant lenvatinib plus pembrolizumab (Brohl 2026)", "6 weeks before surgery, then pembrolizumab to about 1 year, resectable stage II-IV", [
    "26 patients; median follow-up 20 months.",
    "Brohl AS, Sondak VK, Wuthrick EJ, et al. J Immunother Cancer 2026;14(1):e013939." + sp(PL("Neoadjuvant lenvatinib plus pembrolizumab in Merkel cell carcinoma: an investigator-initiated, open-label phase II trial", "Brohl", 2026, doi="10.1136/jitc-2025-013939")),
    "Pathological complete response 15/26 (57.7%). PFS 80.3% at 12 and 64.5% at 24 months. Grade 3 related events 53.8%.",
    "Of 22 operated patients, 8 had adjuvant RT; 13 of the 14 without RT had a complete response.",
], read=[("PMC full text", PMC + "PMC12815050")], tags=[SA2])

IOSINGLE = S('after:Chemotherapy_+_RT', "Immunotherapy: pivotal single-arm trials", [JAV, KN017, KN913, POD, CM358, BROHL],
    intro="No randomised trial has compared a PD-1 or PD-L1 antibody with chemotherapy in advanced disease.")

# ------------------------------------------------------------------ surveillance
SURV = S('after:Chemotherapy_+_RT', "Blood tests in follow-up", [
    E("Circulating tumour DNA (Akaike 2024)", "tumour-informed ctDNA assay, prospective multicentre cohort", [
        "319 patients (167 discovery, 152 validation).",
        "Akaike T, Thakuria M, Silk AW, et al. J Clin Oncol 2024." + sp(PL("Circulating Tumor DNA Assay Detects Merkel Cell Carcinoma Recurrence, Disease Progression, and Minimal Residual Disease: Surveillance and Prognostic Implications", "Akaike", 2024, pmid=39052958, doi="10.1200/JCO.23.02054")),
        "Disease at enrolment: sensitivity 95% and 94%, specificity 90% and 86%.",
        "Recurrence, positive vs negative during surveillance: HR 6.8 (95% CI 2.9-16) and 20 (8.3-50).",
        "After treatment (84 patients): 1-year recurrence 74% if positive vs 21% if negative; adjusted HR 7.4 (2.7-20).",
    ], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11379364/")]),
    E("Merkel cell polyomavirus oncoprotein antibodies (Paulson 2017)", "prospective validation", [
        "219 newly diagnosed patients, 52% seropositive; serial tests in 71 seropositive patients.",
        "Paulson KG, Lewis CW, Redman MW, et al. Cancer 2017;123(8):1464-1474." + sp(PL("Viral oncoprotein antibodies as a marker for recurrence of Merkel cell carcinoma: A prospective validation study", "Paulson", 2017, pmid=27925665, doi="10.1002/cncr.30475")),
        "Seropositive at diagnosis: lower risk of recurrence, HR 0.58 (95% CI 0.36-0.97), p=0.04.",
        "A rising titre had a positive predictive value of 66%; a falling titre a negative predictive value of 97%.",
    ], read=[("PMC full text", PMC + "PMC5384867")]),
], intro="No trial has shown that acting on either test improves survival. ESMO-EURACAN calls the role of the antibody test uncertain [V, A].")

# ------------------------------------------------------------------ guidelines
G_J = GR("Jouary 2012", "Adjuvant prophylactic regional radiotherapy versus observation in stage I Merkel cell carcinoma", "Jouary", 2012, pmid=21750118)
G_AL = GR("Alexander 2024", "Increased risk of recurrence and disease-specific death following delayed postoperative radiation for Merkel cell carcinoma", "Alexander", 2024, pmid=37778663)
G_HU = GR("Huynh 2026", "One dose of adjuvant 8 Gray postoperative radiotherapy for Merkel cell carcinoma", "Huynh", 2026, pmid=42476365)
G_TAI = GR("Tai 2025", "Merkel-Cell Carcinoma: Local Recurrence Rate Versus Radiation Dose Study from a 949-Patient Database", "Tai", 2025, doi="10.3390/curroncol32040202")
G_GU = GR("Gunaratne 2017", "Definitive radiotherapy for Merkel cell carcinoma", "Gunaratne", 2017, pmid=28495499)
G_LIU = GR("Liu 2022", "Shorter course hypofractionated and standard-course radiotherapy", "Liu", 2022, pmid=35595174)
CH = "after:Chemotherapy_+_RT"

DOSETAB = HTML(CH,
    "<h4>Guidelines: doses and margins compared</h4>"
    + T("Radiotherapy doses (conventional, 1.8-2 Gy per fraction, unless stated)",
        ["", "ESTRO 2026", "NCCN v2.2026", "ESMO-EURACAN 2024", "European 2022", "German S2k 2022"], [
        ["Tumour bed, clear margins", "50-56 Gy", "50-56 Gy", "50-60 Gy", "50-55 Gy", "50 Gy"],
        ["Positive margins", "Start within 8 weeks rather than re-resect", "Microscopic 56-60 Gy; gross 60 Gy", "Gross 60-66 Gy", "Microscopic up to 60 Gy; macroscopic up to 66 Gy", "Macroscopic at least 56 Gy"],
        ["Nodes, microscopic or after dissection", "No separate nodal dose (postoperative range 50-56 Gy)", "50-56 to 50-60 Gy", "Not read", "50-55 Gy", "50-56 Gy"],
        ["Definitive RT, gross disease", "50-60 Gy, at least 56 Gy, not above 60 Gy", "Primary 56-60 Gy; nodes 60 Gy", "60-66 Gy", "60-66 Gy", "At least 56 Gy"],
        ["Hypofractionation", "May be considered; 8 Gy x1 only in highly selected cases", "Adjuvant: 2.2-2.5 Gy x20, 3-3.5 Gy x10, 8 Gy x1 (nodes 8 Gy x2). Definitive primary: 2.5 Gy x20, 3 Gy x15-17, 4 Gy x10, 6-7 Gy x5, 8 Gy x3", "Not read", "Not read", "Not read"],
        ["Palliative", "Oligometastases 24 Gy in 3", "3 Gy x10, 4 Gy x5, 8 Gy x1-3", "8 Gy x1, 20 Gy in 5, 30 Gy in 10", "8 Gy x1 may be enough", "Not read"],
        ["Margin around tumour or bed", "3 cm, up to 5 cm if higher risk; depth at least 1.5 cm", "5 cm where feasible", "Not read", "Not read", "3 cm, with bolus"],
    ])
    + '<p class="src">Sources: the guideline boxes that follow. "Not read" means that no figure was found in the part of the guideline that could be read.</p>')

ESTRO = G(CH, "Guideline: ESTRO 2026", [
    ("Primary site, stage I-II:", "postoperative RT is recommended, to start within 8 weeks of surgery if feasible. It may be omitted in stage I disease with wide (more than 1 cm) and histologically clear margins."
     + refs(G_AL, GR("Takagishi 2016", "Postoperative radiation therapy is associated with a reduced risk of local recurrence among low risk Merkel cell carcinomas of the head and neck", "Takagishi", 2016)), "strong, moderate evidence (each)"),
    ("Positive margins:", "starting RT within 8 weeks takes priority over re-resection.", "conditional, low"),
    ("Positive sentinel node:", "RT to the node basin is favoured as an alternative to completion dissection.", "conditional, low"),
    ("After dissection:", "stage IIIA with microscopically clear nodes, nodal RT may not be needed but tumour-bed RT is recommended (conditional, moderate). Stage IIIB (pN1b), RT to the tumour bed and the nodes is recommended (conditional, low). In-transit disease, RT if feasible (conditional, expert opinion).", ""),
    ("Elective nodal RT:", "does not replace sentinel node biopsy (conditional, low). In the text it may be considered when biopsy is not feasible and the risk is high: clinical stage II, lymphovascular invasion, immunosuppression, head and neck." + refs(G_J), ""),
    ("Definitive RT:", "should be offered in stage I-II if the patient cannot have or declines surgery (conditional, moderate); can be considered in stage III (conditional, low)." + refs(G_GU), ""),
    ("Dose:", "postoperative 50-56 Gy, definitive 50-60 Gy with at least 56 Gy to gross primary disease, in 2 Gy fractions (strong, moderate). Hypofractionation may be considered; 8 Gy x1 in highly selected cases (conditional, low)." + refs(G_HU, G_TAI, G_LIU), ""),
    ("Volume:", "CTV margin at least 3 cm around tumour or bed, up to 5 cm at higher risk; depth at least 1.5 cm or to the nearest anatomical structure.", "conditional, low"),
    ("Systemic treatment:", "concurrent systemic treatment with RT is not recommended.", "strong, moderate"),
    ("Palliation:", "RT is recommended for symptoms (strong, expert opinion); 24 Gy in 3 fractions on alternate days for oligometastatic disease (conditional, moderate).", ""),
], "McCann B, Barnes EA, Cornacchione P, et al. ESTRO guideline on radiotherapy in Merkel cell carcinoma. Clin Transl Radiat Oncol 2026;62:101357. " + PL("ESTRO guideline on radiotherapy in Merkel cell carcinoma", "McCann", 2026, pmid=43170117, doi="10.1016/j.ctro.2026.101357") + ". Read at: " + a(PMC + "PMC13855220/", "PMC full text (main text; last part not read)"))

NCCN = G(CH, "Guideline: NCCN v2.2026", [
    ("Primary site:", "consider adjuvant RT with one or more risk factors for local recurrence: primary larger than 1 cm, lymphovascular invasion, immunosuppression, head and neck site, close or positive margins, positive sentinel node. Observation may be considered with none of them. Start as soon as healing permits; a delay of more than 7 to 8 weeks has been linked to worse outcomes."
     + refs(G_AL), "category 2A by default"),
    ("Sentinel node negative:", "observation of the basin preferred; nodal RT may be considered in high-risk situations, such as an unreliable biopsy, head and neck or midline trunk primary, or profound immunosuppression.", ""),
    ("Sentinel node positive:", "RT to the node basin or node dissection."
     + refs(GR("Andruska 2021", "Regional lymph node irradiation in locally advanced Merkel cell carcinoma reduces regional and distant relapse and improves disease-specific survival", "Andruska", 2021)), ""),
    ("Clinically positive nodes:", "node dissection plus RT preferred.", ""),
    ("Dose:", "see the table above; hypofractionated schedules are listed for every setting, and 8 Gy x1 for patients unsuitable for conventional treatment or with clear margins and few risk factors."
     + refs(G_LIU), ""),
    ("Systemic treatment:", "adjuvant immunotherapy only within a trial; neoadjuvant nivolumab useful in certain circumstances. Metastatic disease: trial, avelumab, nivolumab, pembrolizumab or retifanlimab preferred.", ""),
], "NCCN Clinical Practice Guidelines in Oncology: Merkel Cell Carcinoma, version 2.2026, 24 October 2025, so written before the ASCO 2026 reports of STAMP and ADAM. Read at: " + a("https://merkelcell.org/wp-content/uploads/2025/10/NCCN_MCC_v2.2026.pdf", "merkelcell.org (PDF; last part not read)"))

ESMO = G(CH, "Guideline: ESMO-EURACAN 2024", [
    ("Tumour bed:", "adjuvant RT, 50-60 Gy, is recommended for tumours of 1 cm or more.", "[IV, A]"),
    ("Tumour bed and node basin:", "adjuvant RT to both may be considered.", "[IV, B]"),
    ("Very low risk (stage IA):", "clinical observation may be an alternative.", "[V, A]"),
    ("Positive sentinel node:", "adjuvant RT alone or with completion dissection after multidisciplinary discussion. After a negative biopsy, observation is an option." + refs(G_J), "[IV, B] each"),
    ("Clinical node disease:", "dissection with postoperative RT, or definitive RT if inoperable.", "[III, B]"),
    ("Definitive RT of the primary:", "an alternative when wide excision is not feasible [V, B]; RT alone may be considered in patients unsuitable for surgery [IV, A].", ""),
    ("Surgery and staging:", "sentinel node biopsy [III, A]; wide excision with 1-2 cm margins [IV, B]; whole-body FDG PET-CT preferred to CT if available [III, A].", ""),
    ("Systemic treatment:", "avelumab, pembrolizumab, retifanlimab or nivolumab for advanced disease [III, A]; adjuvant chemotherapy not recommended [IV, D].", ""),
    ("Follow-up:", "every 3-6 months for 3 years, then every 6 months to year 5 and yearly for life.", "[IV, A]"),
], "Lugowska I, Becker JC, Ascierto PA, et al. Merkel-cell carcinoma: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up. ESMO Open 2024;9(5):102977. " + PL("Merkel-cell carcinoma: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up", "Lugowska", 2024, pmid=38796285, doi="10.1016/j.esmoop.2024.102977") + ". Read at: " + a(PMC + "PMC11145756/", "PMC full text") + ". The supporting paper is NeoRO's choice; most of the reference list was not read.")

EUR = G(CH, "Guideline: European consensus 2022", [
    ("Tumour bed:", "adjuvant RT within 8 weeks of excision.", "grade B, level 3, 93% agreement"),
    ("Positive sentinel node:", "adjuvant RT alone (50-55 Gy), or combined with dissection, preferred over dissection alone." + refs(G_J), "consensus, 81%"),
    ("After dissection for clinical nodes:", "adjuvant RT to be discussed by a multidisciplinary board.", "consensus, 93%"),
    ("Frail patients:", "palliative RT alone can be suggested for primary tumours or nodes; 8 Gy x1 may be enough.", "grade C, level 3-4, 85%"),
    ("Surgery:", "excision with 1 cm clinical margins, followed by tumour-bed RT (grade B, level 3, 92%); sentinel node biopsy should be offered in stage I-II (grade B, level 2-3, 96%); dissection for clinical nodes (consensus, 92%).", ""),
    ("Systemic treatment:", "PD-1 or PD-L1 antibody first line for inoperable disease.", "grade A, level 2, 100%"),
], "Gauci ML, Aristei C, Becker JC, et al. Diagnosis and treatment of Merkel cell carcinoma: European consensus-based interdisciplinary guideline - Update 2022. Eur J Cancer 2022;171:203-231. " + PL("Diagnosis and treatment of Merkel cell carcinoma: European consensus-based interdisciplinary guideline - Update 2022", "Gauci", 2022, pmid=35732101, doi="10.1016/j.ejca.2022.03.043") + ". Read at: " + a("https://dipot.ulb.ac.be/dspace/bitstream/2013/349591/1/doi_333235.pdf", "ULB repository (PDF)"))

S2K = G(CH, "Guideline: German S2k 2022", [
    ("Tumour bed:", "adjuvant RT should be given even after complete resection (moderate recommendation); 50 Gy in 2 Gy fractions with a 3 cm margin and bolus (strong).", "strong consensus"),
    ("Negative sentinel node with higher risk:", "RT to the node region can be given.", "moderate, strong consensus"),
    ("Positive sentinel node:", "therapeutic dissection or RT to the region should be performed.", "moderate, consensus"),
    ("Clinical node disease:", "dissection or RT alone to be considered; both together can be used at higher risk, such as extracapsular extension (weak, strong consensus).", "moderate, consensus"),
    ("Dose to nodes:", "50-56 Gy for subclinical, at least 56 Gy for macroscopic disease.", "moderate, strong consensus"),
], "Read in the radiotherapy commentary: Vordermark D, Hoeller U. The role of radiotherapy in the updated German S2k guideline for management of Merkel cell carcinoma. Strahlenther Onkol 2023;199(5):433-435. " + PL("The role of radiotherapy in the updated German S2k guideline for management of Merkel cell carcinoma", "Vordermark", 2023, pmid=36976298, doi="10.1007/s00066-023-02068-8") + ", at " + a(PMC + "PMC10133063/", "PMC") + ". Guideline: Becker JC, Beer AJ, DeTemple VK, et al. J Dtsch Dermatol Ges 2023;21:305-320. " + PL("S2k Guideline - Merkel cell carcinoma (MCC, neuroendocrine carcinoma of the skin) - Update 2022", "Becker", 2023, pmid=36929552, doi="10.1111/ddg.14930") + ". Consensus: strong above 90% of votes, consensus above 75-90%.")

# ------------------------------------------------------------------ module interface
BOXES = [(P, x) for x in (STAGING, SLNB, PORT, NODAL, DEF, DOSE, IORAND, IOSINGLE, SURV, DOSETAB, ESTRO, NCCN, ESMO, EUR, S2K)]
NAMES = {P: ["AJCC 8th edition staging", "Jouary 2012", "Petrelli 2019", "Mbous 2025", "Wasserer 2026 (nodal RT vs dissection)", "NCDB", "single 8 Gy (Huynh 2026)",
             "STAMP", "ADAM", "ADMEC-O", "ADMEC", "Kim 2022 (SBRT)", "JAVELIN Merkel 200", "KEYNOTE-017", "KEYNOTE-913", "POD1UM-201", "CheckMate 358",
             "ESTRO 2026", "NCCN v2.2026", "ESMO-EURACAN 2024", "European consensus 2022", "German S2k 2022"]}
UNREADABLE = [
    "STAMP: the ESMO 2025 (LBA56) abstract at Annals of Oncology and the ASCO 2026 (LBA9505) abstract at ascopubs.org would not open; numbers come from ASCO Post, JNCCN 360, ECOG-ACRIN and touchDERMATOLOGY",
    "Jouary 2012: full text not read (RT dose and follow-up missing)",
    "German S2k guideline: read only in the published radiotherapy commentary",
    "ESTRO 2026, NCCN v2.2026, ESMO-EURACAN 2024 and European 2022: the last part of each document (mostly references) was not read",
]
NO_RESULTS = ["I-MAT (NCT04291885): adjuvant avelumab vs placebo, stage I-III, closed to recruitment, no results found; read at masc.org.au"]
ERRORS = [
    "Merkel: Overview says that TROG 96:07 is the only prospective trial and suggests a benefit for concurrent chemoradiotherapy in N+ disease. A randomised trial of nodal RT was published in 2012 (Jouary, https://www.themednet.org/publications/adjuvant-prophylactic-regional-radiotherapy-versus-observation-in-stage-i-merkel-cell-carcinoma-a-multicentric-prospective-randomized-study), TROG 96:07 had one arm, and the group's own 2006 comparison lower on the page found no survival benefit from chemotherapy",
    "Merkel: Staging shows the AJCC 7th edition (2009); the 8th edition has replaced it (https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf)",
    "Merkel: SEER 2007 says 'adjuvant RT 40%'; the abstract says 40% of the surgical cases (https://read.qxmd.com/read/17369567/adjuvant-radiation-therapy-is-associated-with-improved-survival-in-merkel-cell-carcinoma-of-the-skin)",
]
