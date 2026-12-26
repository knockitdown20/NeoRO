"""Oral cavity cancer update (December 2026), surgical part: management of the clinically negative neck (elective vs therapeutic
dissection, sentinel node, extent of dissection, ultrasound follow-up), margins, tumour thickness and depth, mandible, induction
chemotherapy and neoadjuvant or perioperative immunotherapy before surgery, surgery vs chemoradiotherapy.
Read at PubMed, PMC and ClinicalTrials.gov on 26 December 2026. Radiotherapy, systemic therapy with RT, guidelines and staging are
in hn_sites_f_oral_rt."""
from neoro_lib import E, S
from hn_sites_common import PL, sp, hn, META, ABS, RP2, SA2, RETRO

L = "Head_&_Neck/Oral_cavity"
RPH3 = "Randomised phase III"
RCT = "Small randomised trial"
PROS = "Prospective cohort"


def cite(authors, title, ref, year, pmid, doi=None):
    """Authors. Title. Journal reference + links."""
    end = "" if title.endswith("?") else "."
    return f"{authors} {title}{end} {ref}." + sp(PL(title, authors.split()[0].rstrip(","), year, pmid=pmid, doi=doi))


def pub(pmid):
    return ("PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def pmc(i):
    return ("PMC full text", f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/")


def nct(i):
    return (f"ClinicalTrials.gov {i}", f"https://clinicaltrials.gov/study/{i}")


# =============================================================== elective vs therapeutic neck dissection

DCRUZ = E("Tata Memorial (India; NCT00193765; D'Cruz)", "elective vs therapeutic neck dissection, lateralised T1-T2 N0 oral cancer", [
    "Randomised, 596 patients enrolled 2004-2014; this report covers the first 500 (245 elective ipsilateral dissection with the primary surgery, 255 watchful waiting and dissection at nodal relapse). Primary endpoint: overall survival (OS).",
    cite("D'Cruz AK, Vaish R, Kapre N, et al.", "Elective versus Therapeutic Neck Dissection in Node-Negative Oral Cancer", "N Engl J Med 2015;373(6):521-529", 2015, 26027881, "10.1056/NEJMoa1506007"),
    ("Outcomes, median follow-up 39 months (elective vs therapeutic):", [
        "3-year OS 80.0% (95% CI 74.1-85.8) vs 67.5% (61.0-73.9); HR for death 0.64 (0.45-0.92), p=0.01.",
        "3-year disease-free survival (DFS) 69.5% vs 45.9%, p&lt;0.001; recurrences 81 vs 146, deaths 50 vs 79.",
    ]),
    "Adverse events 6.6% vs 3.6%.",
    "Depth of invasion, later analysis of 570 patients restaged by the 8th edition (D'Cruz, Eur J Surg Oncol 2021;47(8):1940-1946" + sp(PL("Depth of invasion in early oral cancers- is it an independent prognostic factor?", "D'Cruz", 2021, pmid=33814237, doi="10.1016/j.ejso.2021.03.243")) + "): 5-year OS for T1 vs T2 was 81.1% vs 65% in the therapeutic arm (p=0.004) and 76.9% vs 73.7% in the elective arm (p=0.73); interaction between T stage and neck treatment p=0.03.",
    "Conclusion: elective neck dissection gave higher overall and disease-free survival than therapeutic dissection.",
], read=[pub(26027881), ("PubMed abstract (depth analysis)", "https://pubmed.ncbi.nlm.nih.gov/33814237/")], tags=[ABS])

SEND = E("SEND (UK; NCT00571883; Hutchison)", "resection with vs without elective neck dissection, T1-T2 N0 oral cancer", [
    "Randomised, 250 eligible patients, 2007-2015, 25 hospitals; recruitment stopped early (620 planned). Dissection of levels I-IV, or I-III when judged appropriate. Primary endpoint: OS. A concurrent cohort of 346 patients had the surgery they preferred.",
    cite("Hutchison IL, Ridout F, Cheung SMY, et al.", "Nationwide randomised trial evaluating elective neck dissection for early stage oral cancer (SEND study) with meta-analysis and concurrent real-world cohort", "Br J Cancer 2019;121(10):827-836", 2019, 31611612, "10.1038/s41416-019-0587-2"),
    ("Outcomes by intention to treat, median follow-up 57 months (elective dissection vs resection only):", [
        "5-year OS 75.8% vs 67.6%; HR up to 5 years 0.71 (95% CI 0.43-1.17), p=0.18.",
        "5-year DFS 64.4% vs 50.9%; HR 0.66 (0.44-0.98), p=0.04.",
        "Locoregional recurrence HR 0.61 (0.36-1.02), p=0.058.",
        "Per protocol (230 patients): OS HR 0.59 (0.35-1.01), p=0.054; DFS HR 0.56 (0.37-0.86), p=0.007; for clinical T1 the DFS HR was 0.38 (0.21-0.70).",
    ]),
    "Occult nodal disease in patients who had the dissection: 19.1% in cT1 and 34.8% in cT2.",
    "Any adverse event 77.8% vs 60.5% (p=0.003); grade 3-4 19.8% vs 14.5% (p=0.26); more face or neck nerve damage with dissection (p&lt;0.001).",
    "Pooled with the earlier randomised trials, leaving out the one with RT to the primary: OS HR 0.64 (0.49-0.82), DFS HR 0.54 (0.43-0.68). A 2022 correction of one trial's data changed the pooled OS estimate of all trials only from 0.69 to 0.70 (0.55-0.88).",
    "Conclusion: patients who have an upfront dissection have a lower risk of death or recurrence, even with small tumours.",
], read=[pmc("PMC6888839"), ("Correction 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8888570/")])

EARLY = E("Earlier randomised trials of elective neck dissection", "five small trials, 1966 to 2000s", [
    ("Gustave Roussy (France): 75 patients, oral cavity T1-T3 N0, 1966-1973; elective radical dissection (39) vs dissection at relapse (36).", [
        "The primary was treated with radiotherapy in both arms, as described in the SEND meta-analysis. No difference in survival; nodes involved in 49% at elective dissection.",
        cite("Vandenbrouck C, Sancho-Garnier H, Chassagne D, et al.", "Elective versus therapeutic radical neck dissection in epidermoid carcinoma of the oral cavity: results of a randomized clinical trial", "Cancer 1980;46(2):386-390", 1980, 6992980),
    ]),
    ("Tata Memorial (India): early oral tongue cancer, hemiglossectomy with vs without elective radical dissection.", [
        "DFS at a median of 20 months 63% vs 52%, not significant; tumours less than 4 mm deep did significantly better.",
        cite("Fakih AR, Rao RS, Borges AM, Patel AR.", "Elective versus therapeutic neck dissection in early carcinoma of the oral tongue", "Am J Surg 1989;158(4):309-313", 1989, 2802032, "10.1016/0002-9610(89)90122-0"),
    ]),
    ("Kligerman: 67 patients, T1-T2 N0 tongue or floor of mouth, resection with vs without supraomohyoid dissection.", [
        "Recurrences 24% vs 42%; 3.5-year DFS 72% vs 49%; the benefit was significant with tumours more than 4 mm thick. Occult metastases in 21%.",
        cite("Kligerman J, Lima RA, Soares JR, et al.", "Supraomohyoid neck dissection in the treatment of T1/T2 squamous cell carcinoma of oral cavity", "Am J Surg 1994;168(5):391-394", 1994, 7977957, "10.1016/s0002-9610(05)80082-0"),
    ]),
    ("Yuen: 71 patients, stage I-II oral tongue, dissection of levels I-III (36) vs observation (35).", [
        "Isolated nodal recurrence in 2 vs 11 patients, all salvaged; 5-year disease-specific survival 89% vs 87%, not significant.",
        cite("Yuen AP, Ho CM, Chow TL, et al.", "Prospective randomized study of selective neck dissection versus observation for N0 neck of early tongue carcinoma", "Head Neck 2009;31(6):765-772", 2009, 19408291, "10.1002/hed.21033"),
    ]),
    ("Yang: 221 patients, cT1-T2 N0 tongue, elective dissection (111) vs observation (110); report centred on perineural invasion.", [
        "Perineural invasion (34 patients) independently predicted nodal metastasis, local and neck relapse and disease-specific survival; elective dissection did not improve outcome, including in patients with perineural invasion. The abstract gives no survival rates by arm.",
        cite("Yang X, Tian X, Wu K, et al.", "Prognostic impact of perineural invasion in early stage oral tongue squamous cell carcinoma: Results from a prospective randomized trial", "Surg Oncol 2018;27(2):123-128", 2018, 29937161, "10.1016/j.suronc.2018.02.005"),
    ]),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (6992980, 2802032, 7977957, 19408291, 29937161)] + [("SEND meta-analysis (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6888839/")], tags=[RCT, ABS])

COCHRANE = E("Cochrane review 2023 (Worthington)", "surgical treatment of oral cavity and oropharyngeal cancer, 15 randomised trials", [
    "Search to February 2022; 2820 patients randomised, 2583 analysed. No trial compared different surgical approaches for removing the primary tumour.",
    cite("Worthington HV, Bulsara VM, Glenny AM, et al.", "Interventions for the treatment of oral cavity and oropharyngeal cancers: surgical treatment", "Cochrane Database Syst Rev 2023;8(8):CD006205", 2023, 37650478, "10.1002/14651858.CD006205.pub5"),
    ("Elective vs therapeutic neck dissection (moderate certainty):", [
        "OS HR 0.64 (95% CI 0.50-0.83), 4 trials, 883 patients; DFS HR 0.56 (0.45-0.70), 5 trials, 954 patients.",
        "Locoregional recurrence HR 0.58 (0.43-0.78), 4 trials, 458 patients.",
        "Adverse events RR 1.31 (1.11-1.54), 2 trials, 746 patients.",
    ]),
    "Sentinel node biopsy vs elective dissection (one trial, 279 patients, low certainty): OS HR 1.00 (0.90-1.11), DFS HR 0.98 (0.90-1.07), locoregional recurrence HR 1.04 (0.91-1.19).",
    "Surgery plus RT vs RT alone (one trial, 35 patients, very low certainty): OS HR 0.24 (0.10-0.59).",
    "Conclusion: elective dissection of the clinically negative neck at the time of removal of an oral cavity tumour is superior to delayed dissection for survival, disease-free survival and locoregional recurrence. The 2018 version had found the evidence insufficient.",
], read=[pub(37650478)], tags=[META, ABS])

NMA = E("Network meta-analysis 2024 (Al-Moraissi)", "elective dissection vs sentinel node biopsy vs therapeutic dissection", [
    "Ten randomised trials, 1858 patients with early cN0 oral cancer.",
    cite("Al-Moraissi EA, Alkhutari AS, de Bree R, et al.", "Management of clinically node-negative early-stage oral cancer: network meta-analysis of randomized clinical trials", "Int J Oral Maxillofac Surg 2024;53(3):179-190", 2024, 37661515, "10.1016/j.ijom.2023.08.004"),
    "Elective dissection improved OS and DFS and reduced nodal recurrence compared with therapeutic dissection (moderate quality). Elective dissection and sentinel node biopsy did not differ in OS, disease-specific survival, DFS or nodal recurrence (very low quality). The abstract gives no pooled ratios.",
    "Conclusion: elective dissection ranked first, followed by sentinel node biopsy, then therapeutic dissection.",
], read=[pub(37661515)], tags=[META, ABS])

METAS = E("Other meta-analyses of elective dissection vs observation", "cT1-T2 N0 oral cancer", [
    "Fasunla 2011, four randomised trials, 283 patients: disease-specific death RR 0.57 (95% CI 0.36-0.89), p=0.014. Oral Oncol 2011;47(5):320-324." + sp(PL("A meta-analysis of the randomized controlled trials on elective neck dissection versus therapeutic neck dissection in oral cavity cancers with clinically node-negative neck", "Fasunla", 2011, pmid=21459661, doi="10.1016/j.oraloncology.2011.03.009")),
    "Ren 2015, five randomised trials, 779 patients: DFS RR 1.33 (1.06-1.66), p=0.01; OS RR 1.18 (1.07-1.29), p=0.0009, both in favour of elective dissection. Oral Oncol 2015;51(11):976-981." + sp(PL("Elective versus therapeutic neck dissection in node-negative oral cancer: Evidence from five randomized controlled trials", "Ren", 2015, pmid=26321080, doi="10.1016/j.oraloncology.2015.08.009")),
    "Abu-Ghanem 2016, oral tongue, 3 randomised and 20 retrospective studies, 3244 patients: regional recurrence OR 0.32 (0.22-0.46); disease-specific survival HR 0.49 (0.33-0.72); OS HR 0.71 (0.41-1.22), p=0.21. JAMA Otolaryngol Head Neck Surg 2016;142(9):857-865." + sp(PL("Elective Neck Dissection vs Observation in Early-Stage Squamous Cell Carcinoma of the Oral Tongue With No Clinically Apparent Lymph Node Metastasis in the Neck: A Systematic Review and Meta-analysis", "Abu-Ghanem", 2016, pmid=27442962, doi="10.1001/jamaoto.2016.1281")),
    "Ding 2019, six prospective studies, 865 patients: regional recurrence RR 0.27 (0.21-0.36); mean occult metastasis rate 30.27%. J Oral Maxillofac Surg 2019;77(1):184-194." + sp(PL("Elective Neck Dissection Versus Observation in Squamous Cell Carcinoma of Oral Cavity With Clinically N0 Neck: A Systematic Review and Meta-Analysis of Prospective Studies", "Ding", 2019, pmid=30218654, doi="10.1016/j.joms.2018.08.007")),
    "Oh 2020, eight studies: recurrence 15.1% vs 41.5%, OR 0.25 (0.16-0.39); OS OR 1.95 (1.40-2.73) in favour of elective dissection. Oral Oncol 2020;105:104661." + sp(PL("Elective neck dissection versus observation for early-stage oral squamous cell carcinoma: Systematic review and meta-analysis", "Oh", 2020, pmid=32244173, doi="10.1016/j.oraloncology.2020.104661")),
    "Binda 2026, 17 studies, 2263 patients, search to March 2025: regional nodal recurrence RR 0.47 (0.28-0.77); OS better with dissection, RR 0.75 (0.60-0.95), p=0.015. Crit Rev Oncol Hematol 2026;217:104982." + sp(PL("Impact of elective cervical dissection on the prognosis of patients with oral squamous cell carcinoma cT1/T2N0: A systematic review and meta-analysis", "Binda", 2026, pmid=41115617, doi="10.1016/j.critrevonc.2025.104982")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (21459661, 26321080, 27442962, 30218654, 32244173, 41115617)], tags=[META, ABS])

ULTRA = E("Tata Memorial N0 neck trial, second question (Vaish)", "follow-up with neck ultrasound plus examination vs examination alone", [
    "Second randomisation of the D'Cruz trial, 592 analysable patients (295 with ultrasound, 297 without), 2004-2014. Primary endpoint: OS.",
    cite("Vaish R, Hawaldar R, Gupta S, et al.", "N0 neck trial: Does intensification of follow-up (Ultrasound + Physical Examination) influence outcomes in early-stage oral cancer?", "Eur J Cancer 2024;204:114064", 2024, 38705028, "10.1016/j.ejca.2024.114064"),
    "Median follow-up 77.47 months. 5-year OS 70.8% (95% CI 65.51-76.09) vs 67.3% (61.81-72.79); HR 0.92 (0.71-1.20), p=0.54.",
    "Median time to detection of nodal relapse 4.85 vs 7.62 months; N1 at relapse 33.8% vs 28.6%.",
    "Conclusion: ultrasound finds nodal relapse earlier but does not improve survival.",
], read=[pub(38705028)], tags=[ABS])

# =============================================================== sentinel node

SENTI = E("Senti-MERORL (France; NCT02855723; Garrel)", "sentinel node biopsy vs neck dissection, operable T1-T2 N0 oral and oropharyngeal cancer", [
    "Randomised phase III equivalence trial; 307 randomised, 279 analysed (140 sentinel node, 139 dissection). Dissection after a positive sentinel node. Primary endpoint: neck node recurrence-free survival at 2 years.",
    cite("Garrel R, Poissonnet G, Moya Plana A, et al.", "Equivalence Randomized Trial to Compare Treatment on the Basis of Sentinel Node Biopsy Versus Neck Node Dissection in Operable T1-T2N0 Oral and Oropharyngeal Cancer", "J Clin Oncol 2020;38(34):4010-4018", 2020, 33052754, "10.1200/JCO.20.01661"),
    "Neck node recurrence-free survival at 2 years 90.7% with sentinel node biopsy vs 89.6% with dissection; equivalence p&lt;0.01. Five-year neck control and 2- and 5-year disease-specific and overall survival did not differ significantly.",
    "Median hospital stay 7 vs 8 days (p&lt;0.01); function was significantly worse after dissection until 6 months.",
    "Conclusion: the two approaches are oncologically equivalent, with less morbidity in the first 6 months after sentinel node biopsy.",
], read=[pub(33052754)], tags=[ABS])

HASE = E("Japanese SLNB trial (UMIN000006510; Hasegawa)", "sentinel node-navigated vs elective neck dissection, T1-T2 N0 oral cancer", [
    "Randomised phase III non-inferiority trial, 16 centres; 134 sentinel node, 137 elective dissection; T1 tumours needed a depth of 4 mm or more. Sentinel nodes were read on intraoperative multislice frozen sections. Primary endpoint: 3-year OS, margin 12%.",
    cite("Hasegawa Y, Tsukahara K, Yoshimoto S, et al.", "Neck Dissections Based on Sentinel Lymph Node Navigation Versus Elective Neck Dissections in Early Oral Cancers: A Randomized, Multicenter, and Noninferiority Trial", "J Clin Oncol 2021;39(18):2025-2036", 2021, 33877855, "10.1200/JCO.20.03637"),
    ("Outcomes (sentinel node vs elective dissection):", [
        "3-year OS 87.9% vs 86.6%, non-inferiority p&lt;0.001.",
        "3-year DFS 78.7% vs 81.3%, non-inferiority p&lt;0.001.",
        "Node positive 33.6% vs 24.8% (p=0.190). Neck function significantly better in the sentinel node group.",
    ]),
    "In a later analysis of the sentinel node arm, 7 of 134 patients had a false-negative biopsy, more often when few sentinel nodes were found (Miura, Sci Rep 2022;12:6917" + sp(PL("Predictive factors for false negatives following sentinel lymph node biopsy in early oral cavity cancer", "Miura", 2022, pmid=35484369, doi="10.1038/s41598-022-10594-1")) + ").",
    "Conclusion: sentinel node-navigated dissection may replace elective dissection without loss of survival and with less neck disability.",
], read=[pub(33877855), ("PubMed abstract (false negatives)", "https://pubmed.ncbi.nlm.nih.gov/35484369/")], tags=[ABS])

SLNMETA = E("Meta-analyses of sentinel node biopsy vs elective dissection", "early cN0 oral (and oropharyngeal) cancer", [
    "Gupta 2022, three randomised trials, 608 patients: death HR 1.18 (95% CI 0.79-1.78), p=0.41; isolated neck recurrence RR 1.11 (0.69-1.80); locoregional recurrence RR 1.18 (0.81-1.72); neck and shoulder function better with sentinel node biopsy, RR 1.21 (1.12-1.32). Certainty low. Oral Oncol 2022;124:105642." + sp(PL("Systematic review and meta-analysis of randomized controlled trials comparing elective neck dissection versus sentinel lymph node biopsy in early-stage clinically node-negative oral and/or oropharyngeal squamous cell carcinoma: Evidence-base for practice and implications for research", "Gupta", 2022, pmid=34861565, doi="10.1016/j.oraloncology.2021.105642")),
    "Ding 2021, six prospective studies: regional recurrence RR 0.99 (0.58-1.70); 5-year OS RR 1.01 (0.90-1.13); adverse events RR 0.12 (0.02-0.70). Head Neck 2021;43(10):3185-3198." + sp(PL("Sentinel lymph node biopsy versus elective neck dissection in squamous cell carcinoma of the oral cavity with a clinically N0 neck: Systematic review and meta-analysis of prospective studies", "Ding", 2021, pmid=34245070, doi="10.1002/hed.26803")),
    "Saleem 2022, ten studies (two randomised), 10 498 patients: OS HR 0.92 (0.65-1.31); DFS HR 0.70 (0.41-1.20). Laryngoscope 2022;132(5):989-998." + sp(PL("Sentinel Lymph Node Biopsy Versus Elective Node Dissection in Stage cT1-2N0 Oral Cavity Cancer", "Saleem", 2022, pmid=34637145, doi="10.1002/lary.29895")),
    "Al-Moraissi 2024, 12 studies: OS HR 0.993 (0.814-1.211), p=0.947, low-quality evidence. J Craniomaxillofac Surg 2024;52(2):141-150." + sp(PL("Sentinel lymph node biopsy versus elective neck dissection in management of the clinically negative (cN0) neck in patients with oral squamous cell carcinoma: A systematic review and meta-analysis", "Al-Moraissi", 2024, pmid=38195297, doi="10.1016/j.jcms.2023.12.012")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (34861565, 34245070, 34637145, 38195297)], tags=[META, ABS])

SENT = E("SENT (Europe; EORTC protocol 24021; Schilling) and accuracy data", "sentinel node biopsy as the staging procedure, T1-T2 N0 oral cancer", [
    "Prospective observational study from 2005, 14 centres, 415 patients; neck dissection within 3 weeks if positive.",
    cite("Schilling C, Stoeckli SJ, Haerle SK, et al.", "Sentinel European Node Trial (SENT): 3-year results of sentinel node biopsy in oral cancer", "Eur J Cancer 2015;51(18):2777-2784", 2015, 26597442, "10.1016/j.ejca.2015.08.023"),
    "Sentinel node found in 99.5%, positive in 23%; sensitivity 86%, negative predictive value 95%; false negative in 15 of 109 (14%), eight of them salvaged. Disease-specific survival at 3 years 94%; minor complications 3%.",
    "Meta-analysis of 66 studies, 3566 patients: identification 96.3% (95% CI 95.3-97.0), sensitivity 0.87 (0.85-0.89), negative predictive value 0.94 (0.93-0.95) (Liu, PLoS One 2017;12(1):e0170322" + sp(PL("Diagnostic Efficacy of Sentinel Lymph Node Biopsy in Early Oral Squamous Cell Carcinoma: A Meta-Analysis of 66 Studies", "Liu", 2017, pmid=28107500, doi="10.1371/journal.pone.0170322")) + ").",
    "Frozen section of the sentinel node, meta-analysis of 17 studies, 878 patients: pooled sensitivity 0.71 (0.60-0.80), false-negative rate 34.2%; serial sectioning is still needed (Abukhder, JAMA Otolaryngol Head Neck Surg 2024;150(11):1021-1028" + sp(PL("Frozen Section Analysis of Sentinel Nodes in Patients With Oral Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis", "Abukhder", 2024, pmid=39388171, doi="10.1001/jamaoto.2024.3094")) + ").",
    "Conclusion: a reliable and safe staging procedure for the clinically N0 neck.",
], read=[pub(26597442), ("PubMed 28107500", "https://pubmed.ncbi.nlm.nih.gov/28107500/"), ("PubMed 39388171", "https://pubmed.ncbi.nlm.nih.gov/39388171/")], tags=[PROS, ABS])

NODEONGO = E("Randomised neck trials without results", "status read on 26 December 2026", [
    "NRG-HN006 (NCT04333537; NRG Oncology): sentinel node biopsy vs elective dissection, early oral cavity cancer; phase II/III, 686 planned. Endpoints: patient-reported neck and shoulder function, then DFS. Recruiting since September 2020; primary completion expected April 2031.",
    "JCOG1601 RESPOND (Japan; UMIN000030098): glossectomy with vs without prophylactic neck dissection, stage I-II tongue cancer 3-10 mm deep; phase III, 440 planned from November 2017, primary endpoint OS. Only the protocol was found (Jpn J Clin Oncol 2018;48(12):1105-1108" + sp(PL("Randomized phase III study to evaluate the value of omission of prophylactic neck dissection for stage I/II tongue cancer: Japan Clinical Oncology Group study (JCOG1601, RESPOND)", "Tanaka", 2018, pmid=30346569, doi="10.1093/jjco/hyy125")) + ").",
    "Shanghai level IIb trial (ChiCTR1800019128): dissection with vs without level IIb, T1-T2 N0; non-inferiority, 522 planned. Only the protocol was found (Trials 2019;20(1):600" + sp(PL("The necessity of IIb dissection in T1-T2N0M0 oral squamous cell carcinoma: protocol for a randomized controlled trial", "Wang", 2019, pmid=31640763, doi="10.1186/s13063-019-3683-y")) + ").",
    "NCT01334320 (China): elective dissection vs wait and see, T1-T2 N0, 448 planned from 2011; status unknown, no results posted.",
], read=[nct("NCT04333537"), nct("NCT01334320"), ("PubMed 30346569", "https://pubmed.ncbi.nlm.nih.gov/30346569/"), ("PubMed 31640763", "https://pubmed.ncbi.nlm.nih.gov/31640763/")], tags=["No results yet"])

# =============================================================== extent of dissection

BRAZIL = E("Brazilian Head and Neck Cancer Study Group", "elective modified radical vs supraomohyoid neck dissection, T2-T4 N0 oral cancer", [
    "Multicentre prospective trial, 148 patients: tongue 62, floor of mouth 49, retromolar trigone 25, inferior gingiva 12.",
    cite("Brazilian Head and Neck Cancer Study Group.", "Results of a prospective trial on elective modified radical classical versus supraomohyoid neck dissection in the management of oral squamous carcinoma", "Am J Surg 1998;176(5):422-427", 1998, 9874426, "10.1016/s0002-9610(98)00230-x"),
    "5-year actuarial survival 63% (modified radical) vs 67% (supraomohyoid), p=0.7150; complications 41% vs 25%, p=0.043. Occult metastases in 28%, mostly levels II and III.",
    "Conclusion: supraomohyoid dissection can be recommended as standard elective treatment for T2-T4 oral cancer.",
], read=[pub(9874426)], tags=[ABS])

GUO = E("Guo (China)", "supraomohyoid vs modified radical neck dissection, cN0 oral cancer", [
    "Randomised, 322 patients, June 1999 to May 2010.",
    cite("Guo CB, Feng Z, Zhang JG, et al.", "Supraomohyoid neck dissection and modified radical neck dissection for clinically node-negative oral squamous cell carcinoma: a prospective study of prognosis, complications and quality of life", "J Craniomaxillofac Surg 2014;42(8):1885-1890", 2014, 25175079, "10.1016/j.jcms.2014.07.007"),
    "Supraomohyoid vs modified radical: 3-year neck control 92.6% vs 87.5% (p=0.108); 3-year disease-specific survival 79.0% vs 76.9% (p=0.659); complications 13.0% vs 21.9% (p=0.040); better pain and shoulder scores at 1 year.",
    "Conclusion: supraomohyoid dissection is preferred for the clinically negative neck.",
], read=[pub(25175079)], tags=[ABS])

BIER = E("DOSAK IV (Germany, Austria, Switzerland; Bier)", "radical vs conservative neck dissection, untreated oral cavity cancer", [
    "Randomised, stratified by prognostic index; 104 patients evaluated (48 radical, 56 conservative). Interim report, mean follow-up 460 days.",
    cite("Bier J, Schlums D, Metelmann H, et al.", "A comparison of radical and conservative neck dissection", "Int J Oral Maxillofac Surg 1993;22(2):102-107", 1993, 8320445, "10.1016/s0901-5027(05)80812-4"),
    "Mortality 23% in both arms; no difference in survival or recurrence at that stage. A 1994 report has no abstract in PubMed and was not read.",
], read=[pub(8320445)], tags=[ABS])

IIB = E("Level IIb-sparing dissection: three small randomised trials", "cN0 oral cancer", [
    "NCT00847717 (India), 32 patients (12 IIb-sparing, 20 conventional): DFS at a median of 36 months 83% vs 91% (p=0.694); denervation on electromyography at 1 month 45% vs 95%, with recovery by 6 months. Pandey, World J Surg Oncol 2018;16(1):219." + sp(PL("Results of a randomized controlled trial of level IIb preserving neck dissection in clinically node-negative squamous carcinoma of the oral cavity", "Pandey", 2018, pmid=30409212, doi="10.1186/s12957-018-1518-z")),
    "Double-blind feasibility trial, 38 patients randomised: greater mean fall in trapezius response when IIb was dissected, not significant. Parikh, Br J Oral Maxillofac Surg 2012;50(5):394-403." + sp(PL("A double blind randomised trial of IIb or not IIb neck dissections on electromyography, clinical examination, and questionnaire-based outcomes: a feasibility study", "Parikh", 2012, pmid=21996573, doi="10.1016/j.bjoms.2011.09.007")),
    "Selective vs superselective dissection, 20 patients: better arm abduction and quality of life with the smaller dissection. J Oral Maxillofac Surg 2018;76(3):647-655." + sp(PL("Is Superselective Neck Dissection Safer Than Supraomohyoid Neck Dissection for Oral Carcinoma Patients With N0 Neck in Terms of Shoulder Morbidity and Recurrence Rate?", "Rastogi", 2018, pmid=28863886, doi="10.1016/j.joms.2017.08.002")),
    "Meta-analysis, 13 studies, 937 patients with a cN0 neck: occult level IIb metastases 0.8% (95% CI 0.1-2.2), none isolated. Ferreli, Oral Oncol 2021;122:105540." + sp(PL("Prevalence of occult level 2b nodal metastases in cN0 squamous cell carcinoma of the oral cavity: A systematic review and meta-analysis", "Ferreli", 2021, pmid=34598036, doi="10.1016/j.oraloncology.2021.105540")),
], read=[pmc("PMC6225726")] + [(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (21996573, 28863886, 34598036)], tags=[RCT])

LEVELS = E("Meta-analyses of the nodal levels at risk", "relevant to the extent of dissection and to the elective volume", [
    "Level IV, cN0: 13 studies, 1359 patients; level IV involved in 2.53% (95% CI 1.64-3.55), skip metastasis to IV in 0.50% (0.09-1.11). Warshavsky, JAMA Otolaryngol Head Neck Surg 2019;145(6):542-548." + sp(PL("Assessment of the Rate of Skip Metastasis to Neck Level IV in Patients With Clinically Node-Negative Neck Oral Cavity Squamous Cell Carcinoma: A Systematic Review and Meta-analysis", "Warshavsky", 2019, pmid=31070693, doi="10.1001/jamaoto.2019.0784")),
    "All oral cancers, 17 studies: level I 12%, II 20%, III 10%, IV 2%, V 1% of patients. Yu, Int J Surg 2025;111(1):1285-1300." + sp(PL("Frequency of lymph node metastases at different neck levels in patients with oral squamous cell carcinoma: a systematic review and meta-analysis", "Yu", 2025, pmid=39037727, doi="10.1097/JS9.0000000000001953")),
    "Maxillary alveolus and hard palate, 27 papers: occult metastases 19% overall; T1 11%, T2 16%, T3 20%, T4 32%. de la Fuente, Head Neck 2023;45(3):733-744." + sp(PL("Occult metastases of oral maxillary squamous cell carcinoma: Systematic review and meta-analysis", "de la Fuente", 2023, pmid=36515647, doi="10.1002/hed.27276")),
    "Lip, 13 sentinel node studies: occult metastasis in 21 of 189 biopsies, 11.1% (7.36-16.44). Kansara, Head Neck 2024;46(10):2517-2523." + sp(PL("Rate of occult metastasis in lip squamous cell carcinoma: A systematic review and meta-analysis", "Kansara", 2024, pmid=38497534, doi="10.1002/hed.27747")),
    "Clinically node-positive neck, selective vs comprehensive dissection with adjuvant treatment: five non-randomised comparisons, 443 patients, no significant difference in regional recurrence or death. Liang, Oral Oncol 2015;51(12):1076-1081." + sp(PL("A meta-analysis on selective versus comprehensive neck dissection in oral squamous cell carcinoma patients with clinically node-positive neck", "Liang", 2015, pmid=26500065, doi="10.1016/j.oraloncology.2015.10.005")) + " No randomised trial in the node-positive neck was found.",
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (31070693, 39037727, 36515647, 38497534, 26500065)], tags=[META, ABS])

SMG = E("Submandibular gland preservation", "gland-sparing vs en bloc level IB dissection", [
    "Randomised trial, AIIMS Rishikesh (India; CTRI/2022/05/042344), 38 patients, 46 dissections, cN0: nodal yield in level IB non-inferior (mean difference 0.217, 95% CI -0.597 to 1.032); longer operating time; no gland involved by tumour.",
    cite("Vetrivel G, Moideen A, Jat B, et al.", "Submandibular Gland-Sparing Technique Versus En-Bloc Level IB Dissection in Oral Cavity Cancers with N0 Neck Status: A Randomized Controlled Trial", "J Otolaryngol Head Neck Surg 2024;53:19160216241300069", 2024, 39540299, "10.1177/19160216241300069"),
    "Meta-analysis, 41 studies, 7667 patients: gland involved in 1.55%, mostly by direct extension from advanced tumours; recurrence with vs without preservation RR 1.11 (0.69-1.79). Dou, Oral Oncol 2026;176:107913." + sp(PL("Can the submandibular gland be preserved during neck dissection in patients with oral squamous cell carcinoma? A systematic review and meta-analysis", "Dou", 2026, pmid=41806529, doi="10.1016/j.oraloncology.2026.107913")),
], read=[pub(39540299), ("PubMed 41806529", "https://pubmed.ncbi.nlm.nih.gov/41806529/")], tags=[RCT, ABS])

# =============================================================== margins, thickness, mandible

MARGMETA = E("Meta-analyses of margin width and local recurrence", "resected oral cavity cancer", [
    "Anderson 2015, five studies without adjuvant therapy: margins of more than 5 mm gave an absolute reduction in local recurrence of 21% (95% CI 12-30). Oral Oncol 2015;51(5):464-469." + sp(PL("A meta-analysis of margin size and local recurrence in oral squamous cell carcinoma", "Anderson", 2015, pmid=25716108, doi="10.1016/j.oraloncology.2015.01.015")),
    "Young 2023, seven studies, 2215 patients: local recurrence RR 2.09 (1.53-2.86) for margins below 5 mm; by width 0-0.9 mm 2.96, 1.0-1.9 mm 2.01, 2.0-2.9 mm 2.17, 3.0-3.9 mm 1.8, 4.0-4.9 mm 0.98. Head Neck 2023;45(5):1305-1314." + sp(PL("Stratification of surgical margin distances by the millimeter on local recurrence in oral cavity cancer: A systematic review and meta-analysis", "Young", 2023, pmid=36891759, doi="10.1002/hed.27339")),
    "Xu 2026, 41 studies, 61 863 patients: poor margin and OS HR 1.56 (1.37-1.77), DFS HR 1.72 (1.29-2.28); low ratio of margin to depth of invasion and OS HR 1.36 (1.21-1.54). BMC Oral Health 2026;26(1):1839." + sp(PL("Prognostic value of surgical margin and margin to depth of invasion ratio in oral squamous cell carcinoma: a meta-analysis", "Xu", 2026, pmid=42399960, doi="10.1186/s12903-026-09103-x")),
    "Borkhetaria 2027, 236 studies, 563 664 patients: positive margins 13% (12-15), close margins 28% (24-31); positive margins twice as likely in T3-T4 as in T1-T2 (RR 2.02). Oral Oncol 2027;184:108221." + sp(PL("Positive resection margins in oral cavity squamous cell carcinomas: a systematic review and meta-analysis of margin status over 4 and a half decades (1980 to 2025)", "Borkhetaria", 2027, pmid=43111127, doi="10.1016/j.oraloncology.2026.108221")),
    "Bulbul 2019, individual data from eight studies: a positive frozen section cleared by further resection still had worse local recurrence-free survival than a margin negative from the start, HR 2.897, p&lt;0.001. Otolaryngol Head Neck Surg 2019;161(2):235-244." + sp(PL("Does Clearance of Positive Margins Improve Local Control in Oral Cavity Cancer? A Meta-analysis", "Bulbul", 2019, pmid=30912991, doi="10.1177/0194599819839006")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (25716108, 36891759, 42399960, 43111127, 30912991)], tags=[META, ABS])

MARGRCT = E("Randomised trials of margin control", "techniques to obtain clear margins, oral cavity cancer", [
    ("Specimen-driven vs patient-driven frozen sections, 71 patients analysed (51 vs 20).", [
        "Wide negative final margins 84% vs 55%, p=0.02; further resection prompted in 43% vs 10%, p=0.01.",
        cite("Amit M, Na'ara S, Leider-Trejo L, et al.", "Improving the rate of negative margins after surgery for oral cavity squamous cell carcinoma: A prospective randomized controlled study", "Head Neck 2016;38 Suppl 1:E1803-E1809", 2016, 26685937, "10.1002/hed.24320"),
    ]),
    ("Ultrasound-guided vs conventional resection of tongue cancer (Netherlands), eight centres, 148 patients.", [
        "Free margins (5 mm or more) 59.5% vs 52.7%, risk difference 6.8 points (95% CI -9.0 to 22.1); any local adjuvant treatment 23.0% vs 35.1%, risk difference -12.2 points (-26.1 to 2.5). The authors call the result inconclusive: underpowered, with poor protocol adherence.",
        cite("Adriaansens CMEM, de Koning KJ, van Es RJJ, et al.", "Ultrasound-guided resection of tongue cancer: a randomized controlled multicenter trial", "Oral Oncol 2027;184:108235", 2027, 43186576, "10.1016/j.oraloncology.2026.108235"),
    ]),
    ("Narrow-band imaging vs white light, 104 patients.", [
        "Clear superficial margin 96.2% vs 80.8%, p=0.014; reconstruction and function similar. Recurrence is not reported in the abstract.",
        cite("Sittitrai P, Bohwongprasert T, Ruenmarkkaew D, et al.", "The Use of Narrow-Band Imaging to Improve Pathological Margin in Oral Squamous Cell Carcinoma: A Prospective Randomized Controlled Trial", "J Otolaryngol Head Neck Surg 2025;54:19160216251387620", 2025, 41139331, "10.1177/19160216251387620"),
    ]),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (26685937, 43186576, 41139331)], tags=[RCT, ABS])

DEPTH = E("Meta-analyses of tumour thickness and depth of invasion", "prediction of nodal disease and outcome", [
    "Huang 2009, 16 studies, 1136 patients: thickness predicted nodal involvement, OR 7.3 (95% CI 5.3-10.1). Patients wrongly predicted node negative: 4.5% below 4 mm and 16.6% below 5 mm (p=0.007); the optimal cut-off was 4 mm. Cancer 2009;115(7):1489-1497." + sp(PL("Predictive value of tumor thickness for cervical lymph-node involvement in squamous cell carcinoma of the oral cavity: a meta-analysis of reported studies", "Huang", 2009, pmid=19197973, doi="10.1002/cncr.24161")),
    "Alqutub 2024, 142 studies pooled, risk ratio for nodal metastasis: depth over 4 mm 2.18 (1.91-2.48), lymphovascular invasion 2.43 (2.12-2.78), perineural invasion 2.04 (1.77-2.34), high tumour budding 2.65 (1.99-3.52). Front Oncol 2024;14:1401211." + sp(PL("Histopathological predictors of lymph node metastasis in oral cavity squamous cell carcinoma: a systematic review and meta-analysis", "Alqutub", 2024, pmid=38835393, doi="10.3389/fonc.2024.1401211")),
    "Caldeira 2020, 27 studies, 2404 patients with early-stage disease: greater depth meant more nodal metastasis and recurrence whatever the cut-off; certainty low to very low. Oral Dis 2020;26(7):1357-1365." + sp(PL("Tumor depth of invasion and prognosis of early-stage oral squamous cell carcinoma: A meta-analysis", "Caldeira", 2020, pmid=31520552, doi="10.1111/odi.13194")),
    "Gonzalez-Ruiz 2025, 255 studies, 63 114 patients: depth over 5 mm and OS HR 3.19 (1.74-5.84); extracapsular spread and OS HR 2.12 (1.81-2.47). Oral Dis 2025;31(11):3008-3022." + sp(PL("Prognostic Factors in Oral Squamous Cell Carcinoma: Systematic Review and Meta-Analysis", "Gonzalez-Ruiz", 2025, pmid=40275710, doi="10.1111/odi.15356")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (19197973, 38835393, 31520552, 40275710)], tags=[META, ABS])

EXTENT = E("Extent of resection: mandible, access and tongue compartment", "no randomised trial of the extent of primary resection was found", [
    "Marginal vs segmental mandibulectomy, 15 cohort studies, 1672 patients: no significant difference in OS; DFS better with segmental resection when the marrow was invaded (p=0.04). Gou, Int J Oral Maxillofac Surg 2018;47(1):1-10." + sp(PL("Marginal or segmental mandibulectomy: treatment modality selection for oral cancer: a systematic review and meta-analysis", "Gou", 2018, pmid=28823905, doi="10.1016/j.ijom.2017.07.019")),
    "Lip-splitting mandibulotomy vs lip-mandible preservation, 29 studies (four randomised), 2622 patients: no significant difference in survival (OR 1.07, 95% CI 0.83-1.38) or local recurrence (OR 1.39, 0.88-2.19); more osteomyelitis or osteoradionecrosis (OR 4.57, 1.20-17.39) and fistula (OR 1.5, 1.05-2.15) after mandibulotomy. Sun, Int J Surg 2025;111(2):2195-2207." + sp(PL("Lip-split mandibulectomy versus lip-mandible preservation technique for oral and oropharyngeal cancer: a systematic review and meta-analysis of comparative studies", "Sun", 2025, pmid=39715146, doi="10.1097/JS9.0000000000002176")),
    "Compartmental tongue surgery vs wide excision, two multicentre series with propensity scores, disagree. Missale (933 patients): comparable. Oral Oncol 2022;135:106210" + sp(PL("Oncological outcomes of compartmental surgery and wide local excision in oral tongue and floor of the mouth cancer", "Missale", 2022, pmid=36306673, doi="10.1016/j.oraloncology.2022.106210")) + ". Calabrese (551 compartmental, 50 wide excision): locoregional recurrence-free survival worse with wide excision, HR 2.54 (1.47-4.40), but OS the other way, HR 0.11 (0.01-0.77). Head Neck 2023;45(11):2862-2873" + sp(PL("Compartmental tongue surgery for intermediate-advanced squamous cell carcinoma: A multicentric study", "Calabrese", 2023, pmid=37727894, doi="10.1002/hed.27517")) + ".",
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (28823905, 39715146, 36306673, 37727894)], tags=[META, RETRO, ABS])

# =============================================================== preoperative chemoradiotherapy (DOSAK)

DOSAK = E("DOSAK preoperative chemoradiotherapy trial (Mohr), figures checked", "36 Gy with cisplatin then radical surgery (127) vs radical surgery alone (141), T2-T4 N0-N3 oral cavity and oropharynx", [
    "The original text below gives the survival figures the wrong way round. The abstract reports deaths in 18.6% after chemoradiotherapy and surgery and in 28% after surgery alone.",
    "Locoregional recurrence 15.6% vs 31%, both in favour of combined treatment. Life-table survival was better by 4.5% at 1 year and 8.3% at 2 years with combined treatment, p below 0.05 by log-rank and Gehan-Wilcoxon tests.",
    cite("Mohr C, Bohndorf W, Carstens J, et al.", "Preoperative radiochemotherapy and radical surgery in comparison with radical surgery alone. A prospective, multicentric, randomized DOSAK study of advanced squamous cell carcinoma of the oral cavity and the oropharynx (a 3-year follow-up)", "Int J Oral Maxillofac Surg 1994;23(3):140-148", 1994, 7930766, "10.1016/s0901-5027(05)80288-7"),
    "Surgery was the only treatment in the control arm: the trial does not compare preoperative with postoperative (chemo)radiotherapy.",
], read=[pub(7930766)], tags=[ABS])

# =============================================================== induction chemotherapy

LICITRA = E("Milan (Italy; Licitra, Bossi)", "three cycles of cisplatin and fluorouracil then surgery vs surgery, resectable T2-T4 N0-N2 oral cavity cancer", [
    "Randomised phase III, 1989-1999; 195 patients in the first report, 198 in the second. Cisplatin 100 mg/m2 and fluorouracil 1000 mg/m2 by 120-hour infusion every 21 days. Postoperative RT for high-risk features in both arms.",
    cite("Licitra L, Grandi C, Guzzo M, et al.", "Primary chemotherapy in resectable oral cavity squamous cell cancer: a randomized controlled trial", "J Clin Oncol 2003;21(2):327-333", 2003, 12525526, "10.1200/JCO.2003.06.146"),
    cite("Bossi P, Lo Vullo S, Guzzo M, et al.", "Preoperative chemotherapy in advanced resectable OCSCC: long-term results of a randomized phase III trial", "Ann Oncol 2014;25(2):462-466", 2014, 24401930, "10.1093/annonc/mdt555"),
    ("Outcomes (chemotherapy vs control):", [
        "5-year OS 55% in both arms. Mandible resection 31% vs 52%; postoperative RT 33% vs 46%.",
        "Median follow-up 11.5 years: no difference in OS (p=0.3402), locoregional relapse (p=0.6337) or distant metastasis (p=0.1527).",
        "10-year OS 76.2% with a pathological complete response vs 41.3% without (p=0.0004).",
    ]),
    "Three toxic deaths with chemotherapy. Late fibrosis and grade 2 dysphagia were less frequent in the chemotherapy arm.",
    "Conclusion: no survival benefit; preoperative chemotherapy may reduce mandibulectomy and postoperative RT.",
], read=[pub(12525526), ("PubMed abstract (long-term)", "https://pubmed.ncbi.nlm.nih.gov/24401930/")], tags=[ABS])

ZHONG = E("Shanghai TPF trial (China; Zhong)", "two cycles of docetaxel, cisplatin and fluorouracil then surgery and RT vs surgery and RT, resectable stage III-IVA", [
    "Randomised phase III, 256 patients (128 per arm). Docetaxel 75 mg/m2, cisplatin 75 mg/m2, fluorouracil 750 mg/m2 on days 1-5. Postoperative RT 54-66 Gy. Primary endpoint: OS.",
    cite("Zhong LP, Zhang CP, Ren GX, et al.", "Randomized phase III trial of induction chemotherapy with docetaxel, cisplatin, and fluorouracil followed by surgery versus up-front surgery in locally advanced resectable oral squamous cell carcinoma", "J Clin Oncol 2013;31(6):744-751", 2013, 23129742, "10.1200/JCO.2012.43.8820"),
    cite("Zhong LP, Zhang CP, Ren GX, et al.", "Long-term results of a randomized phase III trial of TPF induction chemotherapy followed by surgery and radiation in locally advanced oral squamous cell carcinoma", "Oncotarget 2015;6(21):18707-18714", 2015, 26124084, "10.18632/oncotarget.4531"),
    ("Outcomes:", [
        "Median follow-up 30 months: OS HR 0.977 (95% CI 0.634-1.507), p=0.918; DFS HR 0.974 (0.654-1.45), p=0.897. Clinical response 80.6%.",
        "Median follow-up 70 months: 5-year OS 61.1% and DFS 52.7% for all patients, no significant difference between arms.",
        "Favourable pathological response (10% viable cells or fewer) in 27.7%, with better OS than the control group, HR 0.347 (0.149-0.806).",
        "Exploratory cN2 subgroup: OS HR 0.466 (0.221-0.98), p=0.044.",
    ]),
    "Conclusion: TPF induction did not improve survival. A follow-up trial in cN2 disease (NCT02290145) is still listed as recruiting.",
], read=[pub(23129742), ("PMC full text (long-term)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4621922/"), nct("NCT02290145")])

CHAUKAR = E("Tata Memorial mandibular preservation trial (India; Chaukar)", "two cycles of TPF then response-guided surgery vs upfront segmental mandibulectomy", [
    "Randomised phase II, single centre, 68 patients (34 per arm), cT2-T4 with paramandibular disease and no bone erosion. All patients in the chemotherapy arm then had adjuvant chemoradiotherapy. Primary endpoint: mandible preservation.",
    cite("Chaukar D, Prabash K, Rane P, et al.", "Prospective Phase II Open-Label Randomized Controlled Trial to Compare Mandibular Preservation in Upfront Surgery With Neoadjuvant Chemotherapy Followed by Surgery in Operable Oral Cavity Cancer", "J Clin Oncol 2022;40(3):272-281", 2022, 34871101, "10.1200/JCO.21.00179"),
    "Median follow-up 3.6 years. Mandible preserved in 16 of 34 (47%, 95% CI 31.49-63.24) in the chemotherapy arm. DFS HR 0.911 (0.516-1.607), p=0.715; OS HR 0.899 (0.510-1.587), p=0.747.",
    "Chemotherapy toxicity grade 3 in 41.2% and grade 4 in 32.4%.",
    "Conclusion: neoadjuvant chemotherapy may allow mandibular preservation without loss of survival; a phase III trial is needed.",
], read=[pub(34871101)], tags=[RP2, ABS])

NORONHA = E("Tata Memorial borderline resectable trial (India; Noronha)", "docetaxel-cisplatin (TP) vs docetaxel-cisplatin-fluorouracil (TPF), two cycles", [
    "Randomised phase III superiority trial, 495 patients (248 TP, 247 TPF). Primary endpoint: OS.",
    cite("Noronha V, Patil V, Chaturvedi P, et al.", "Phase 3 RCT comparing docetaxel-platinum with docetaxel-platinum-5FU as neoadjuvant chemotherapy in borderline resectable oral cancer", "Eur J Cancer 2024;200:113560", 2024, 38306841, "10.1016/j.ejca.2024.113560"),
    "5-year OS 18.5% (95% CI 13.8-23.7) with TP vs 23.9% (18.1-30.1) with TPF; HR 0.778 (0.637-0.952), p=0.015. Grade 3 or higher adverse events 39.1% vs 72.5% (p&lt;0.0001).",
    "34.5% had surgery; 5-year OS 50.7% in operated vs 5% in unoperated patients.",
    "Conclusion: TPF improves survival over TP at the cost of more toxicity. The trial has no arm without chemotherapy.",
], read=[pub(38306841)], tags=[ABS])

ICTMETA = E("Meta-analyses of induction chemotherapy", "oral cavity cancer", [
    "Marta 2015, the Milan and Shanghai trials, 451 patients: no significant benefit for locoregional recurrence, DFS or OS; an OS benefit in cN2 patients in a subgroup analysis of individual data. Eur J Cancer 2015;51(17):2596-2603." + sp(PL("Induction chemotherapy prior to surgery with or without postoperative radiotherapy for oral cavity cancer patients: Systematic review and meta-analysis", "Marta", 2015, pmid=26318725, doi="10.1016/j.ejca.2015.08.007")),
    "Lau 2016, 27 randomised trials, 2872 patients: OS HR 0.947 (95% CI 0.85-1.05), p=0.318; distant metastasis RR 0.626 (0.361-1.086); locoregional recurrence RR 0.778 (0.622-0.972), p=0.027. Oral Oncol 2016;61:104-114." + sp(PL("Induction chemotherapy for squamous cell carcinomas of the oral cavity: A cumulative meta-analysis", "Lau", 2016, pmid=27688112, doi="10.1016/j.oraloncology.2016.08.022")),
    "Kende 2024, three randomised and five retrospective studies, 1373 patients: no significant difference in OS (p=0.41), DFS (p=0.91), locoregional recurrence (p=0.12) or distant metastasis (p=0.23); fewer positive margins after chemotherapy (p=0.007). Int J Oral Maxillofac Surg 2024;53(1):1-10." + sp(PL("The efficacy of neoadjuvant chemotherapy as compared to upfront surgery for the management of oral squamous cell carcinoma: a systematic review and meta-analysis", "Kende", 2024, pmid=37088590, doi="10.1016/j.ijom.2023.03.007")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (26318725, 27688112, 37088590)], tags=[META, ABS])

SURVIC = E("SurVIC (India; NCT06737822)", "two cycles of induction chemotherapy then surgery vs upfront surgery, operable cN2-N3 oral cavity cancer", [
    "Phase III, seven centres, 346 planned; cisplatin and docetaxel with fluorouracil or capecitabine; risk-adapted adjuvant (chemo)radiotherapy in both arms. Primary endpoint: 2-year DFS.",
    cite("Poonia DR, Sehrawat A, Vishnoi JR, et al.", "Upfront surgery versus induction chemotherapy followed by surgery in oral cavity squamous cell cancers with advanced nodal disease (SurVIC Trial): a phase 3 multicentre randomised controlled trial", "BMJ Open 2025;15(10):e106644", 2025, 41057182, "10.1136/bmjopen-2025-106644"),
    "Recruiting; primary completion expected October 2027.",
], read=[pub(41057182), nct("NCT06737822")], tags=["No results yet"])

# =============================================================== neoadjuvant and perioperative immunotherapy

KN689 = E("KEYNOTE-689, oral cavity (NCT03765918)", "perioperative pembrolizumab with standard care vs standard care, resectable stage III-IVA", [
    "The largest site in this phase III trial: 219 of 363 patients (60.3%) in the pembrolizumab group and 213 of 351 (60.7%) in the control group had oral cavity cancer.",
    "All patients: 3-year event-free survival 57.6% vs 46.4%, HR 0.73 (95% CI 0.58-0.92), p=0.008. The oral cavity hazard ratio appears only in a figure of the supplement that could not be read here.",
    cite("Uppaluri R, Haddad RI, Tao Y, et al.", "Neoadjuvant and Adjuvant Pembrolizumab in Locally Advanced Head and Neck Cancer", "N Engl J Med 2025;393(1):37-50", 2025, 40532178, "10.1056/NEJMoa2415434"),
    "Full entry: " + hn("Neoadjuvant_Chemo", "Neoadjuvant chemotherapy and perioperative immunotherapy") + ".",
], read=[pub(40532178), ("EMA assessment report (site numbers)", "https://www.ema.europa.eu/en/documents/variation-report/keytruda-vr-0000245108-epar-assessment-report-variation_en.pdf")])

CAMORAL = E("CAMORAL (China; ChiCTR2000037980)", "perioperative camrelizumab plus chemotherapy vs upfront surgery, resectable stage III-IVB; 82.4% oral cavity", [
    "Randomised phase II, four centres, October 2020 to March 2024, 125 patients (63 vs 62; oral cavity 50 and 53). Two cycles of camrelizumab, nab-paclitaxel and carboplatin, surgery, risk-adapted adjuvant treatment, then camrelizumab for up to 15 cycles. Primary endpoint: 2-year event-free survival (EFS).",
    cite("Liu F, Zhang Y, Ma H, et al.", "Perioperative Camrelizumab Plus Chemotherapy in Locally Advanced Head and Neck Squamous Cell Carcinoma: A Randomized Clinical Trial", "JAMA Oncol 2026:e264642", 2026, 43018983, "10.1001/jamaoncol.2026.4642"),
    ("Outcomes, median follow-up 24.6 months (camrelizumab vs control):", [
        "2-year EFS 77.8% (95% CI 63.6-87.0) vs 46.1% (31.3-59.6); HR 0.34 (0.17-0.68), p=0.001.",
        "2-year OS 92.0% vs 69.1%; HR 0.25 (0.10-0.64).",
        "Distant metastasis-free survival HR 0.15 (0.03-0.68); locoregional recurrence-free survival HR 0.61 (0.28-1.30), p=0.20.",
        "Major pathological response 47.6%, complete 25.4%.",
    ]),
    "Grade 3 or higher adverse events 79.4% vs 56.5%; one fatal event, in the control group. PD-L1 score of 20 or more was commoner in the camrelizumab group (38.1% vs 27.4%).",
    "Conclusion: event-free survival improved with manageable toxicity; a phase III trial is needed.",
], read=[pmc("PMC13760541")], tags=[RP2])

LIU = E("Wuhan (China; NCT04649476; Liu)", "neoadjuvant camrelizumab with vs without TPF, resectable stage III-IVA oral cancer", [
    "Randomised, non-comparative phase II, 68 patients (34 per arm): three doses of camrelizumab with or without two cycles of TPF, then surgery and adjuvant treatment. Primary endpoint: major pathological response.",
    cite("Liu HM, Xiong XP, Yu ZL, et al.", "Neoadjuvant immunotherapy with or without chemotherapy in locally advanced oral squamous cell carcinoma: Randomized, two-arm, phase 2 trial", "Cell Rep Med 2025;6(2):101930", 2025, 39889711, "10.1016/j.xcrm.2025.101930"),
    "Camrelizumab alone vs with TPF, median follow-up 32 months: major pathological response 14.7% vs 76.4%; 2-year EFS 52.9% vs 91.2%; 2-year OS 91.2% vs 94.1%.",
    "Grade 3-4 treatment-related events 6% vs 23%; one patient in the TPF arm died of multiple organ failure before surgery.",
    "Conclusion: neoadjuvant immunochemotherapy is feasible; the arms were not designed to be compared.",
], read=[pmc("PMC11866509")], tags=[RP2])

TIANJIN = E("Tianjin (China; Wang)", "neoadjuvant toripalimab, nab-paclitaxel and cisplatin vs the same chemotherapy, resectable oral cancer", [
    "Randomised phase II, 41 patients (23 vs 18), July 2021 to February 2023, three cycles; 23 completed treatment and surgery per protocol.",
    cite("Wang HL, Yue K, Wu YS, et al.", "Phase II clinical trial of PD-1 inhibitor combined with chemotherapy for locally advanced resectable oral squamous cell carcinoma", "Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2024;59(4):335-342", 2024, 38599641, "10.3760/cma.j.cn115330-20231114-00207"),
    "Major pathological response 13 of 14 vs 2 of 9 operated patients; pathological complete response 8 of 14 vs 2 of 9 (not significant).",
    "Median follow-up 15 months: 1-year DFS 92.86% vs 77.78% (p=0.42). The abstract also gives an 87% lower risk of progression or death, p=0.029; the numbers are very small.",
], read=[pub(38599641)], tags=[RP2, ABS])

SCHOEN = E("Schoenfeld (USA; NCT02919683)", "neoadjuvant nivolumab vs nivolumab plus ipilimumab, oral cavity T2 or larger or node positive", [
    "Randomised phase II, one centre, 29 patients (14 vs 15), 2016-2019; surgery 3-7 days after the second cycle. Endpoints: safety and volumetric response.",
    cite("Schoenfeld JD, Hanna GJ, Jo VY, et al.", "Neoadjuvant Nivolumab or Nivolumab Plus Ipilimumab in Untreated Oral Cavity Squamous Cell Carcinoma: A Phase 2 Open-Label Randomized Clinical Trial", "JAMA Oncol 2020;6(10):1563-1570", 2020, 32852531, "10.1001/jamaoncol.2020.2955"),
    "Volumetric response 50% vs 53%; pathological response 54% vs 73%; more than 90% response in 1 vs 3 patients. No surgical delay. Grade 3-4 events in 2 vs 5 patients.",
    "Median follow-up 14.2 months, both arms together: 1-year progression-free survival 85%, OS 89%.",
], read=[pub(32852531)], tags=[RP2, ABS])

SINGLE = E("Single-arm trials before surgery", "locally advanced oral cavity cancer; pathological response as the main endpoint", [
    "Nivolumab alone (USA; NCT03021993), 12 evaluable patients: response rate 33% (95% CI 12-53). Knochelmann, Cell Rep Med 2021;2(10):100426." + sp(PL("Neoadjuvant presurgical PD-1 inhibition in oral cavity squamous cell carcinoma", "Knochelmann", 2021, pmid=34755137, doi="10.1016/j.xcrm.2021.100426")),
    "IMCISION (Netherlands; NCT03003637), 32 patients, several head and neck sites: major pathological response 35% (8/23) with nivolumab plus ipilimumab and 1/6 with nivolumab; grade 3-4 immune-related events in 38% and 2/6. Vos, Nat Commun 2021;12(1):7348." + sp(PL("Neoadjuvant immunotherapy with nivolumab and ipilimumab induces major pathological responses in patients with head and neck squamous cell carcinoma", "Vos", 2021, pmid=34937871, doi="10.1038/s41467-021-26472-9")),
    "Camrelizumab plus apatinib (China; NCT04393506; phase I), 20 patients: major response 40%; 18-month survival 95% and locoregional recurrence 10.5%. Ju, Nat Commun 2022;13(1):5378." + sp(PL("A pilot study of neoadjuvant combination of anti-PD-1 camrelizumab and VEGFR2 inhibitor apatinib for locally advanced resectable oral squamous cell carcinoma", "Ju", 2022, pmid=36104359, doi="10.1038/s41467-022-33080-8")),
    "Toripalimab, nab-paclitaxel and cisplatin (Illuminate, China), 20 patients: major response 60%, complete 30%. Huang, Int J Surg 2023;109(8):2220-2227." + sp(PL("Neoadjuvant immunochemotherapy for locally advanced resectable oral squamous cell carcinoma: a prospective single-arm trial (Illuminate Trial)", "Huang", 2023, pmid=37288582, doi="10.1097/JS9.0000000000000489")),
    "Camrelizumab, nab-paclitaxel and cisplatin (China; ChiCTR2200066119): major response 69.0% (49.2-84.7), complete 41.4%. Xiang, Nat Commun 2025;16(1):3968." + sp(PL("Efficacy, safety and single-cell analysis of neoadjuvant immunochemotherapy in locally advanced oral squamous cell carcinoma: a phase II trial", "Xiang", 2025, pmid=40295492, doi="10.1038/s41467-025-59004-w")),
    "Tislelizumab, nab-paclitaxel and cisplatin (China), 82 patients, oral and oropharyngeal: major response 60.3% and complete 34.2% of 73 operated; 2-year EFS 76.7%, OS 84.4%. Wu, Oral Oncol 2026;172:107809." + sp(PL("Neoadjuvant tislelizumab plus chemotherapy in locally advanced oral and oropharyngeal squamous cell carcinoma: A single-arm phase II clinical trial", "Wu", 2026, pmid=41352160, doi="10.1016/j.oraloncology.2025.107809")),
    "NeoLOCUS (India; CTRI/2023/04/051617), 34 patients with borderline resectable disease, low-dose nivolumab with chemotherapy and oral metronomic therapy: 28 of 31 converted to R0 resection; major response 41.4%. Marimuthu, Lancet Reg Health Southeast Asia 2026;47:100743." + sp(PL("Low-dose nivolumab with neoadjuvant chemotherapy and oral metronomic therapy in borderline resectable oral cavity squamous cell carcinoma: a phase II trial", "Marimuthu", 2026, pmid=41810147, doi="10.1016/j.lansea.2026.100743")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (34755137, 34937871, 36104359, 37288582, 40295492, 41352160, 41810147)], tags=[SA2, ABS])

ICIMETA = E("Meta-analysis 2026 (Lu)", "immune checkpoint inhibitor-based treatment before surgery, oral cancer only", [
    "35 studies, 40 arms, up to 1777 patients (possible overlap); search June 2026; proportions pooled, mostly from single-arm or retrospective studies.",
    cite("Lu K, Wan J, Hou T.", "Pathological response and surgical delivery following neoadjuvant immune checkpoint inhibitor-based therapy for oral squamous cell carcinoma: a systematic review and proportional meta-analysis", "Front Med (Lausanne) 2026;13:2026558", 2026, 43189284, "10.3389/fmed.2026.2026558"),
    "Major pathological response 14.6% (95% CI 7.8-25.9) with checkpoint inhibitor alone, 62.3% (57.7-66.7) with chemotherapy, 62.9% (51.8-72.8) with RT or chemoradiotherapy (three arms), 38.2% (28.0-49.6) with targeted therapy.",
    "Planned surgery completed in 91.7%; R0 resection 93.9%; major postoperative complications 9.1% (6.8-12.0).",
    "Conclusion: certainty very low for all outcomes; all arms with chemotherapy that reported this response came from China; comparative trials are needed.",
], read=[pmc("PMC13864489")], tags=[META])

RAS = E("Smaller resection after neoadjuvant immunochemotherapy", "response-adapted vs standard-extent surgery, oral cancer", [
    "Fang 2025, 152 patients, retrospective: response-adapted (66) vs resection of the original extent (86), 3-year EFS 78.8% vs 79.1% (p=0.944), OS 90.9% vs 91.9%; mandibulectomy 16.7% vs 41.9%, free flap 15.2% vs 48.8%. Oral Oncol 2025;171:107769." + sp(PL("Response-adapted surgery after neoadjuvant immunochemotherapy in oral squamous cell carcinoma", "Fang", 2025, pmid=41187613, doi="10.1016/j.oraloncology.2025.107769")),
    "Cao 2025, 111 patients with reduced surgery: 3-year EFS 80.9%, OS 91.3%; mandibulectomy avoided in 68 of 96. Oral Oncol 2025;165:107348." + sp(PL("De-escalated surgery following neoadjuvant chemoimmunotherapy for locally advanced oral squamous cell carcinoma: A retrospective cohort study", "Cao", 2025, pmid=40334311, doi="10.1016/j.oraloncology.2025.107348")),
    "No randomised comparison was found. A review of the ASCO 2026 surgical reports, including secondary analyses of KEYNOTE-689, concludes that a smaller resection or neck dissection is not yet justified. Goncalves, HNO 2026;74(12):807-813." + sp(PL("[Surgical trials in head and neck cancer at the 2026 ASCO Annual Meeting]", "Goncalves", 2026, pmid=42776192, doi="10.1007/s00106-026-01807-4")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (41187613, 40334311, 42776192)], tags=[RETRO, ABS])

MATTERS = E("IT-MATTERS (international; NCT01265849)", "peritumoral leukocyte interleukin injection (Multikine) before standard care vs standard care, stage III-IVA oral cavity and soft palate", [
    "Randomised phase III (3:1:3), 2010-2016, 923 patients: injection with low-dose cyclophosphamide, indomethacin and zinc (395), injection alone (134), control (394). Three weeks of injections before surgery. Primary endpoint: OS in all patients.",
    cite("Talor E, Timar J, Lavin P, et al.", "Neoadjuvant leukocyte interleukin injection immunotherapy improves overall survival in low-risk locally advanced head and neck squamous cell carcinoma -the IT-MATTERS study", "Pathol Oncol Res 2025;31:1612084", 2025, 40191245, "10.3389/pore.2025.1612084"),
    ("Outcomes (injection with the three drugs vs control), median follow-up 56 months:", [
        "All patients: OS not improved, median 46.3 vs 52.9 months, p=0.41. The primary endpoint was not met.",
        "Pathologically low-risk patients (380, a group defined only after surgery): OS HR 0.68 (95% CI 0.48-0.95), p=0.024.",
        "High-risk patients (467): OS was significantly worse with the injection, p=0.046.",
    ]),
    "A 2026 report describes the greatest effect in cN0 tumours with PD-L1 below 10% (Oral Oncol 2026;181:108092" + sp(PL("A novel neoadjuvant immunotherapy confers improved overall survival in oral cancer patients with low tumor PD-L1 expression The IT-MATTERS Clinical trial - Prognostic role of tumor PD-L1 expression", "Talor", 2026, pmid=42537452, doi="10.1016/j.oraloncology.2026.108092")) + "); this is a subgroup of a negative trial.",
], read=[pmc("PMC11968324"), nct("NCT01265849"), ("PubMed 42537452", "https://pubmed.ncbi.nlm.nih.gov/42537452/")])

ICIONGO = E("Randomised trials without results", "neoadjuvant immunochemotherapy in resectable oral cancer; status read on 26 December 2026", [
    "NCT05798793 (China), phase III as described in two reviews, 309 patients: surgery then RT vs neoadjuvant chemotherapy vs neoadjuvant camrelizumab plus chemotherapy. Primary endpoint EFS. Status unknown; primary completion was planned for July 2026.",
    "NCT05125055 (China), 80 patients: toripalimab with chemotherapy vs TPF. Primary endpoint major pathological response. Listed as recruiting.",
], read=[nct("NCT05798793"), nct("NCT05125055"), ("Review, J Clin Med 2025 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12525146/")], tags=["No results yet"])

# =============================================================== surgery vs chemoradiotherapy

IYER = E("Singapore trial, 10-year update (Iyer)", "surgery and adjuvant RT vs concurrent chemoradiotherapy, resectable stage III-IV", [
    "Update of the trial described below. It randomised 119 patients (60 surgery, 59 chemoradiotherapy), not 199 as written there; stopped early for slow accrual.",
    cite("Iyer NG, Tan DS, Tan VK, et al.", "Randomized trial comparing surgery and adjuvant radiotherapy versus concurrent chemoradiotherapy in patients with advanced, nonmetastatic squamous cell carcinoma of the head and neck: 10-year update and subset analysis", "Cancer 2015;121(10):1599-1607", 2015, 25639864, "10.1002/cncr.29251"),
    ("Outcomes, median follow-up of survivors 13 years (surgery vs chemoradiotherapy):", [
        "Oral cavity: 5-year disease-specific survival 68% vs 12%, p=0.038.",
        "All sites: 5-year OS 45% vs 35%, p=0.262; disease-specific survival 56% vs 46%, p=0.637.",
    ]),
    "Conclusion: a significant advantage for primary surgery in oral cavity and maxillary sinus cancer. The site analysis is a small subset of a small trial.",
], read=[pub(25639864), ("First report, 119 patients (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/16012523/")], tags=[ABS])

# =============================================================== subsites, failure

RMT = E("Systematic review 2021 (Kim)", "retromolar trigone cancer, outcome after treatment", [
    "15 studies, 4838 cases, mostly treated with surgery; no randomised trial.",
    cite("Kim HW, Kim MY, Kim CH.", "A systematic review of therapeutic outcomes following treatment of squamous cell carcinoma of the retromolar trigone", "J Korean Assoc Oral Maxillofac Surg 2021;47(4):291-314", 2021, 34462387, "10.5125/jkaoms.2021.47.4.291"),
    "At diagnosis T3-T4 61.4%, node positive 38.8%, mandibular invasion 24%. Mean recurrence rates: local 23.40%, regional 8.40%, systemic 8.50%; mean 5-year OS 38.90%. Osteonecrosis in 11.6% of 328 patients who had RT.",
], read=[pub(34462387)], tags=["Systematic review", ABS])

FOM = E("Floor of mouth and sentinel node biopsy", "lower accuracy than at other oral sites in two of the main series", [
    "European multicentre trial, 134 patients cT1-T2 N0, minimum follow-up 5 years: sensitivity 80% in the floor of mouth vs 97% elsewhere, negative predictive value 88% vs 98% (p=0.034). Alkureishi, Ann Surg Oncol 2010;17(9):2459-2464." + sp(PL("Sentinel node biopsy in head and neck squamous cell cancer: 5-year follow-up of a European multicenter trial", "Alkureishi", 2010, pmid=20552410, doi="10.1245/s10434-010-1111-3")),
    "Dutch retrospective cohort, 488 sentinel node biopsies and 390 elective dissections: in the floor of mouth, sensitivity 63% vs 92% (p=0.006); overall 81% vs 84% (p=0.612). den Toom, Cancers (Basel) 2020;12(7):1783." + sp(PL("Elective Neck Dissection or Sentinel Lymph Node Biopsy in Early Stage Oral Cavity Cancer Patients: The Dutch Experience", "den Toom", 2020, pmid=32635357, doi="10.3390/cancers12071783")),
], read=[(f"PubMed {p}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in (20552410, 32635357)], tags=[PROS, RETRO, ABS])

PN0 = E("Meta-analysis 2021 (Chegini)", "neck failure after a pathologically negative (pN0) elective neck dissection", [
    "21 datasets, 4824 patients, median follow-up 34 months.",
    cite("Chegini S, Schilling C, Walgama ES, et al.", "Neck failure following pathologically node-negative neck dissection (pN0) in oral squamous cell carcinoma: a systematic review and meta-analysis", "Br J Oral Maxillofac Surg 2021;59(10):1157-1165", 2021, 34281738, "10.1016/j.bjoms.2021.04.002"),
    "Isolated regional recurrence 13.0% (627/4824) overall; 7.5% in series of T1-T2 and 17.3% in series of T1-T4.",
    "Conclusion: a pathologically negative neck does not guarantee against later neck recurrence.",
], read=[pub(34281738)], tags=[META, ABS])

NECK = "after:Postop_Recurrence_Nomogram"
IND = "after:Induction_chemo-RT_+_Surgery_vs_Surgery_Alone"

BOXES = [
    (L, S(NECK, "Clinically negative neck: elective vs therapeutic dissection", [DCRUZ, SEND, COCHRANE, NMA, METAS, EARLY, ULTRA],
          intro="Two larger randomised trials and the pooled data favour elective neck dissection over waiting for a nodal relapse in cT1-T2 N0 oral cancer.")),
    (L, S(NECK, "Sentinel node biopsy vs elective neck dissection", [SENTI, HASE, SLNMETA, SENT, NODEONGO],
          intro="Two phase III trials found sentinel node biopsy equivalent or non-inferior to elective dissection, with better neck and shoulder function.")),
    (L, S(NECK, "Extent of neck dissection", [BRAZIL, GUO, BIER, IIB, SMG, LEVELS])),
    (L, S(NECK, "Margins, tumour thickness and extent of resection", [MARGMETA, MARGRCT, DEPTH, EXTENT])),
    (L, S(IND, "Preoperative chemoradiotherapy: correction", [DOSAK])),
    (L, S(IND, "Induction chemotherapy before surgery", [LICITRA, ZHONG, CHAUKAR, NORONHA, ICTMETA, SURVIC],
          intro="Two phase III trials against upfront surgery showed no survival benefit; a pathological complete or major response identified patients with a better outcome.")),
    (L, S(IND, "Neoadjuvant and perioperative immunotherapy", [KN689, CAMORAL, LIU, TIANJIN, SCHOEN, MATTERS, ICIMETA, SINGLE, RAS, ICIONGO])),
    (L, S("after:Surgery_+_RT_vs._Chemo-RT", "Surgery vs chemoradiotherapy: long-term result", [IYER])),
    (L, S("after:Floor_of_mouth", "Sentinel node biopsy in the floor of mouth", [FOM])),
    (L, S("after:Retromolar_Trigone", "Systematic review", [RMT])),
    (L, S("after:Patterns_of_failure", "Neck recurrence after a negative dissection", [PN0])),
]

NAMES = {L: ["D'Cruz neck dissection trial", "SEND", "Cochrane 2023 (surgery)", "Senti-MERORL", "Hasegawa SLNB trial", "SENT", "neck ultrasound follow-up trial",
             "Brazilian supraomohyoid trial", "Guo supraomohyoid trial", "level IIb trials", "margin and depth meta-analyses", "ultrasound-guided tongue resection trial",
             "DOSAK (corrected)", "Licitra/Bossi", "Zhong TPF", "Chaukar mandibular preservation", "Noronha TP vs TPF", "KEYNOTE-689 (oral cavity)", "CAMORAL",
             "camrelizumab with or without TPF", "IT-MATTERS", "Singapore 10-year update"]}

UNREADABLE = [
    "KEYNOTE-689: hazard ratio for the oral cavity subgroup. It is only in Figure S2 of the NEJM supplement and in forest-plot images of the EMA report; the EMA report, the Australian PBAC summary, the NEJM text and two reviews give no figure in text.",
    "Bier 1994 and 1992 reports of the DOSAK neck dissection trial (PMID 8153442, 1639292): no abstract; only the 1993 interim report was read.",
    "Li 2026, meta-analysis of supraomohyoid dissection in N1 oral cancer (PMID 41540954): no abstract.",
    "Indian J Surg Oncol 2026 meta-analysis of sentinel node biopsy vs elective dissection (doi 10.1007/s13193-026-02748-8): the publisher page could not be fetched.",
    "Cochrane 2023 and Zhong 2013: full text not available through the PMC interface; abstracts used.",
    "A randomised trial of selective vs modified radical dissection in the node-positive neck (Tata Memorial lead): no protocol or result was found in PubMed or by web search.",
]

NO_RESULTS = [
    "NRG-HN006 (NCT04333537): recruiting, 686 planned, primary completion April 2031 (ClinicalTrials.gov).",
    "JCOG1601 RESPOND (UMIN000030098): protocol only, no results found.",
    "ChiCTR1800019128 (level IIb, Shanghai, 522 planned): protocol only.",
    "NCT01334320 (elective dissection vs wait and see, China): status unknown, no results posted.",
    "SurVIC (NCT06737822): recruiting, 346 planned, primary completion October 2027.",
    "NCT02290145 (TPF in cN2, Shanghai): recruiting, n=48; NCT02285530: status unknown; NCT02285543: terminated, n=10.",
    "NCT05798793 (phase III, neoadjuvant camrelizumab plus chemotherapy, 309 patients): status unknown, no results.",
    "NCT05125055 (toripalimab plus chemotherapy vs TPF, 80 patients): listed as recruiting, no results.",
]

ERRORS = [
    "Oral_cavity, Induction chemo-RT + Surgery vs Surgery Alone (DOSAK): the original says OS 72% vs 81% (induction vs surgery alone, SS). The abstract gives deaths of 18.6% after preoperative chemoradiotherapy and 28% after surgery alone, so survival was about 81% vs 72%: the arms are reversed. https://pubmed.ncbi.nlm.nih.gov/7930766/",
    "Oral_cavity, Surgery + RT vs Chemo-RT (Singapore): the original says 199 patients; both reports say 119 patients were randomised. https://pubmed.ncbi.nlm.nih.gov/16012523/ and https://pubmed.ncbi.nlm.nih.gov/25639864/",
    "Oral_cavity, Oral Tongue (Osaka HDR vs LDR, update PMID 11516867): the original gives 5-year local control 77% (LDR) and 76% (HDR). Those are the nodal control rates; local control was 84% (LDR) and 87% (HDR). https://pubmed.ncbi.nlm.nih.gov/11516867/",
    "Oral_cavity, Oral Tongue (Colorado-SEER): the original gives 5-year OS 64.9% for other oral cavity sites; the abstract says 64.7%. https://pubmed.ncbi.nlm.nih.gov/18041071/",
    "Oral_cavity, Buccal Mucosa (Centre Alexis Vautrin): the original says 42 patients (36 T1, 35 N0); the abstract says 36 were T1, T2 or T3. https://pubmed.ncbi.nlm.nih.gov/7673032/",
    "Oral_cavity, Floor of mouth (Gustave-Roussy): the original gives 5-year survival 75%; the abstract says 76%. https://pubmed.ncbi.nlm.nih.gov/11955737/",
]
