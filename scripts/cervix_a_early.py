"""Cervix chapter, topic A: early-stage disease (surgery, postoperative radiotherapy, neoadjuvant chemotherapy with surgery, fertility-sparing) and CIN.

Session 25 December 2026. Notes: /mnt/project-files/neoro-notes/cervix/cervix_a_early.md. PubMed records read this session.
"""
from neoro_lib import E, G, HTML, a, wiki
from cervix_common import PL, GR, refs, sp, T, Q, M

NB = "Cervix/Early_Stage_Nonbulky"
BU = "Cervix/Early_Stage_Bulky"
IA = "Cervix/IA"
PRE = "Cervix/Preinvasive"
MA = ["Meta-analysis"]
P2 = ["Randomised phase II"]
SA = ["Single-arm trial"]


def many(name, comparison, intro, rows, concl=None, tags=()):
    """Several small studies in one entry. rows: (label, pmid, cite, doi, findings)."""
    from cervix_common import PMIDS
    items = [intro] if intro else []
    src = []
    for label, pmid, cite, doi, txt in rows:
        PMIDS.add(str(pmid))
        links = ([a(f"https://doi.org/{doi}", f"doi:{doi}")] if doi else []) + [a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "PubMed")]
        items.append((f"<b>{label}</b>. {cite}. " + ", ".join(links) + ".", [txt] if isinstance(txt, str) else txt))
        src.append((label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"))
    if concl:
        items.append("Conclusion: " + concl)
    return E(name, comparison, items, read=src, tags=list(tags) + ["Abstract only"])


# ---------------------------------------------------------------- postoperative radiotherapy
GOG263 = E("GOG-0263 / KGOG 1008 (USA, Korea, Japan)", "intermediate risk after radical hysterectomy: pelvic RT +/- weekly cisplatin", [
    "Randomised, phase III, <b>340 patients</b> randomised, 316 eligible (158 per arm), FIGO I-IIA with intermediate-risk (Sedlis-type) features after radical hysterectomy. RT 50.4 Gy in 28 fractions (28 fractions given in 92.4%), alone or with cisplatin 40 mg/m2 weekly x6. Primary endpoint: recurrence-free survival.",
    "Ryu SY, Deng W, Albuquerque K, et al. Randomized phase III trial of adjuvant radiation versus chemoradiation in intermediate-risk, early-stage cervical cancer following radical hysterectomy and lymphadenectomy. Ann Oncol 2025;36(12):1514-1524. " + PL("Randomized phase III trial of adjuvant radiation versus chemoradiation in intermediate-risk, early-stage cervical cancer following radical hysterectomy and lymphadenectomy", "Ryu", 2025, pmid=40947016, doi="10.1016/j.annonc.2025.09.003") + ".",
    ("Chemoradiation vs RT:", ["3-year RFS 88.5% (95% CI 82-93) vs 85.4% (79-90); HR 0.698 (0.408-1.192), p=0.09.", "OS HR 0.586 (0.286-1.199), p=0.07.", "Grade 3-4 adverse events 43% vs 15%, p&lt;0.01."]),
    "Quality of life (299 patients): worse with chemoradiation at weeks 3 and 7 (5-6 points on the FACT-Cx trial outcome index), back to baseline by week 36. Chase DM, Huang HQ, Deng W, et al. Gynecol Oncol 2025;202:102-109. " + PL("Patient-reported outcomes of adjuvant radiation versus chemoradiation in intermediate-risk cervical cancer: GOG-0263", "Chase", 2025, pmid=41056581, doi="10.1016/j.ygyno.2025.09.014") + ".",
    "Conclusion: adding cisplatin to postoperative RT did not improve recurrence-free or overall survival significantly in intermediate-risk disease and was more toxic.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/40947016/"), ("quality of life, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12767459/")], tags=["Main report: abstract only"])

R0724 = E("RTOG 0724 / GOG-0724 (ASCO 2024)", "high risk after radical hysterectomy: chemoradiation +/- carboplatin-paclitaxel x4", [
    "Randomised, phase III, <b>212 patients</b> (109 chemoradiation, 103 chemoradiation then carboplatin-paclitaxel x4), stage IA2, IB or IIA with positive nodes and/or parametrium after radical hysterectomy. Primary endpoint: DFS.",
    "Jhingran A, et al. ASCO Annual Meeting 2024, abstract 5504. No journal paper found by December 2026.",
    ("Median follow-up 4.5 years, chemoradiation vs plus chemotherapy:", ["4-year DFS 76% vs 77%; HR 1.05 (90% CI 0.65-1.68), p=0.56.", "4-year OS 87% vs 89%; HR 0.91 (90% CI 0.49-1.69), p=0.40."]),
    "Conclusion: four cycles of adjuvant chemotherapy after postoperative chemoradiation did not improve DFS or OS.",
], read=[("conference report (Oncology Learning Network)", "https://hmpgloballearningnetwork.com/site/onc/conference-coverage/chemoradiotherapy-plus-adjuvant-chemotherapy-high-risk-cervical-cancer")], tags=["Congress report only"])

# ---------------------------------------------------------------- hysterectomy: route and extent
LACC = E("LACC (13 countries, 2008-2017)", "minimally invasive vs open radical hysterectomy, with final overall survival", [
    "Randomised, phase III, non-inferiority, <b>631 patients</b> (319 minimally invasive, of whom 84.4% laparoscopic and 15.6% robotic; 312 open), stage IA1 with LVSI, IA2 or IB1 (91.9% IB1). Primary endpoint: DFS at 4.5 years, margin 7.2 points.",
    "Ramirez PT, Frumovitz M, Pareja R, et al. Minimally invasive versus abdominal radical hysterectomy for cervical cancer. N Engl J Med 2018;379(20):1895-1904. " + PL("Minimally Invasive versus Abdominal Radical Hysterectomy for Cervical Cancer", "Ramirez", 2018, pmid=30380365, doi="10.1056/NEJMoa1806395") + ".",
    "Final OS: Ramirez PT, Robledo KP, Frumovitz M, et al. LACC trial: final analysis on overall survival comparing open versus minimally invasive radical hysterectomy for early-stage cervical cancer. J Clin Oncol 2024;42(23):2741-2746. " + PL("LACC Trial: Final Analysis on Overall Survival Comparing Open Versus Minimally Invasive Radical Hysterectomy for Early-Stage Cervical Cancer", "Ramirez", 2024, pmid=38810208, doi="10.1200/JCO.23.02335") + ".",
    ("Minimally invasive vs open:", [
        "2018: 4.5-year DFS 86.0% vs 96.5% (difference -10.6 points, 95% CI -16.4 to -4.7); 3-year OS 93.8% vs 99.0%, HR 6.00 (1.77-20.30).",
        "2024 final: 4.5-year DFS 85.0% vs 96.0%, HR 3.91 (2.02-7.58), p&lt;0.001.",
        "2024 final: 4.5-year OS 90.6% vs 96.2%, HR 2.71 (1.32-5.59), p=0.007."]),
    "Conclusion: minimally invasive radical hysterectomy gave more recurrences and worse survival; the authors state that an open approach should be the standard of care.",
], read=[("2018 abstract", "https://pubmed.ncbi.nlm.nih.gov/30380365/"), ("2024 abstract", "https://pubmed.ncbi.nlm.nih.gov/38810208/")], tags=["Abstract only"])

SHAPE = E("SHAPE (CCTG CX.5, 12 countries)", "simple vs radical hysterectomy in low-risk disease", [
    "Randomised, phase III, non-inferiority, <b>700 patients</b> (350 per arm), lesions up to 2 cm with limited stromal invasion; 91.7% stage IB1 (FIGO 2009), 61.7% squamous. Nodal assessment in both arms. Primary endpoint: pelvic recurrence at 3 years, margin 4 points.",
    "Plante M, Kwon JS, Ferguson S, et al. Simple versus radical hysterectomy in women with low-risk cervical cancer. N Engl J Med 2024;390(9):819-829. " + PL("Simple versus Radical Hysterectomy in Women with Low-Risk Cervical Cancer", "Plante", 2024, pmid=38416430, doi="10.1056/NEJMoa2308900") + ".",
    ("Median follow-up 4.5 years, simple vs radical:", ["3-year pelvic recurrence 2.52% vs 2.17%; difference 0.35 points (90% CI -1.62 to 2.32), non-inferior.", "Urinary incontinence beyond 4 weeks 4.7% vs 11.0%, p=0.003; urinary retention beyond 4 weeks 0.6% vs 9.9%, p&lt;0.001."]),
    "Sexual health and quality of life: better sexual-vaginal functioning up to 24 months, more sexual activity up to 36 months (p=0.024) and better global health at 36 months (p=0.025) after simple hysterectomy. Ferguson SE, Brotto LA, Kwon J, et al. J Clin Oncol 2025;43(2):167-179. " + PL("Sexual Health and Quality of Life in Patients With Low-Risk Early-Stage Cervical Cancer: Results From GCIG/CCTG CX.5/SHAPE Trial Comparing Simple Versus Radical Hysterectomy", "Ferguson", 2025, pmid=39353164, doi="10.1200/JCO.24.00440") + ".",
    "Conclusion: simple hysterectomy was not inferior for pelvic control, with fewer bladder problems.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/38416430/"), ("quality of life abstract", "https://pubmed.ncbi.nlm.nih.gov/39353164/")], tags=["Abstract only"])

# ---------------------------------------------------------------- neoadjuvant chemotherapy and surgery vs chemoradiation: pooled
COCHRANE26 = T("Cochrane review (Athanasiou 2026)", "neoadjuvant chemotherapy and surgery vs chemoradiation", 43061917, "Athanasiou A, Bowden SJ, Ellis LB, et al.",
    "Neoadjuvant chemotherapy and surgery versus chemoradiotherapy for locally advanced cervical cancer", "Cochrane Database Syst Rev 2026;11(11):CD014684", "10.1002/14651858.CD014684.pub2", [
    "3 randomised trials, 1326 women.",
    ("Surgery arm vs chemoradiation:", ["5-year OS HR 1.11 (95% CI 0.90-1.36; 2 studies, 1259 women).", "DFS HR 1.28 (0.97-1.69; 1 study, 635); PFS HR 1.37 (1.07-1.75; 1 study, 626).", "Grade 3 or worse acute toxicity RR 1.82 (1.45-2.29); late toxicity RR 0.71 (0.50-1.01)."]),
    "Conclusion: the evidence does not support neoadjuvant chemotherapy and surgery as an alternative to chemoradiation where radiotherapy is available."], tags=MA)

LI26 = T("Li 2026", "neoadjuvant chemotherapy and surgery vs chemoradiation or vs primary surgery", 43181419, "Li X, Zhang N, Di W.",
    "Neoadjuvant Chemotherapy Plus Surgery in Locally Advanced Cervical Cancer: A Meta-Analysis", "J Obstet Gynaecol Res 2026;52(12):e70608", "10.1111/jog.70608", [
    "10 randomised trials, 3299 patients.",
    "Vs chemoradiation: 5-year PFS HR 1.38 (95% CI 1.14-1.67), OS HR 1.11 (0.90-1.36).",
    "Vs primary surgery: PFS HR 0.96 (0.78-1.19), OS HR 1.00 (0.78-1.28); nodal metastasis OR 0.53 (0.35-0.79).",
    "Conclusion: worse PFS than chemoradiation, and no survival gain over surgery alone despite fewer positive nodes."], tags=MA)
STARS = T("STARS (Sun Yat-sen, China)", "after radical hysterectomy: sequential chemoradiation vs concurrent chemoradiation vs RT alone", 33443541, "Huang H, Feng YL, Wan T, et al.",
    "Effectiveness of Sequential Chemoradiation vs Concurrent Chemoradiation or Radiation Alone in Adjuvant Treatment After Hysterectomy for Cervical Cancer: The STARS Phase 3 Randomized Clinical Trial", "JAMA Oncol 2021;7(3):361-369", "10.1001/jamaoncol.2020.7168", [
    "Randomised, phase III, <b>1048 patients</b> (RT 350, concurrent 345, sequential 353), FIGO IB-IIA with adverse pathology. RT 45-50 Gy; concurrent weekly cisplatin 30-40 mg/m2; sequential cisplatin 60-75 mg/m2 with paclitaxel 135-175 mg/m2, two cycles before and two after RT.",
    ("Outcomes:", ["3-year DFS sequential 90.0% vs RT 82.0%, HR 0.52 (95% CI 0.35-0.76); vs concurrent 85.0%, HR 0.65 (0.44-0.96).", "Cancer death, sequential vs RT: HR 0.58 (0.35-0.95); 5-year figures 92.0% vs 88.0%.", "Concurrent chemoradiation vs RT alone: no significant difference in either."]),
    "Conclusion: sequential chemoradiation improved DFS and lowered the risk of cancer death in this setting."])
WENG = T("China, nine centres (Weng 2023)", "adjuvant chemotherapy alone vs concurrent chemoradiation after radical surgery", 36422763, "Weng D, Xiong H, Zhu C, et al.",
    "Adjuvant chemotherapy versus adjuvant concurrent chemoradiotherapy after radical surgery for early-stage cervical cancer: a randomized, non-inferiority, multicenter trial", "Front Med 2023;17(1):93-104", "10.1007/s11684-021-0892-z", [
    "Randomised, non-inferiority, 337 patients, 329 analysed (165 vs 164), FIGO 2009 IB-IIA with risk factors.",
    "Median follow-up 72.1 months. 3-year PFS 91.9% in both arms; PFS HR 0.854 (95% CI 0.415-1.757); 5-year OS 90.6% vs 90.0%.",
    "Conclusion: chemotherapy alone was not inferior; few events and a wide interval."])
YOKOI = T("Intermediate risk (Yokoi 2026)", "systematic review and meta-analysis of adjuvant strategies", 42012622, "Yokoi A, Machida H, Okazawa-Sakai M, et al.",
    "Adjuvant strategy after radical hysterectomy in intermediate-risk early cervical cancer: systematic review and meta-analysis", "Int J Clin Oncol 2026;31(6):1084-1095", "10.1007/s10147-026-03028-9", [
    "24 studies, mostly retrospective, 9278 patients: RT 4167, no further treatment 2057, chemoradiation 2118, chemotherapy 936.",
    "RT vs no further treatment: recurrence-free survival HR 0.61, p&lt;0.01; OS HR 0.77, p=0.09. RT vs chemoradiation: HR 1.26 and 1.07, not significant, with far less grade 3 or worse toxicity (OR 0.25, p&lt;0.001). RT vs chemotherapy: HR 0.86 and 1.16, not significant.",
    "Conclusion: RT is effective and well tolerated; chemotherapy is a possible alternative."], tags=["Meta-analysis", "Mostly non-randomised studies"])
HUANGN = T("Postoperative treatment network meta-analysis (Huang 2026)", "randomised trials only", 40752650, "Huang W, Fang X, Ou X, et al.",
    "Postoperative adjuvant treatments for cervical cancer: Bayesian network meta-analysis of randomised trials", "Int J Radiat Oncol Biol Phys 2026;124(1):98-108", "10.1016/j.ijrobp.2025.07.1440", [
    "19 randomised trials, 2937 patients, early-stage disease: RT, concurrent chemoradiation, sequential chemoradiation, chemotherapy, chemoradiation plus chemotherapy.",
    "OS vs RT: concurrent chemoradiation HR 0.71 (0.50-0.95); chemoradiation plus chemotherapy HR 0.46 (0.28-0.71). DFS, chemoradiation plus chemotherapy vs RT: HR 0.48 (0.23-0.91).",
    "Conclusion: chemoradiation plus chemotherapy ranked best; RTOG 0724, which tested this directly, found no benefit."], tags=["Network meta-analysis"])

# ---------------------------------------------------------------- second reading (records read through NCBI on 25 December 2026)
PHENIX = Q(41092328, "PHENIX-I (China)", "sentinel node biopsy alone vs with pelvic lymphadenectomy", [
    "Randomised, non-inferiority, <b>838 patients</b> with negative sentinel nodes (420 biopsy only, 418 lymphadenectomy), FIGO 2009 IA1 with LVSI, IA2, IB1 or IIA1. Median follow-up 62.8 months.",
    ("Biopsy only vs lymphadenectomy:", ["3-year DFS 96.9% vs 94.6%, p&lt;0.001 for non-inferiority.", "3-year cancer-specific survival 99.2% vs 97.8%; HR 0.37 (95% CI 0.15-0.95).", "Retroperitoneal nodal recurrence 0 vs 9 patients (2.2%).", "Less paraesthesia (4.0% vs 8.4%) and pain (2.6% vs 7.9%)."]),
    "Conclusion: sentinel node biopsy alone was non-inferior with fewer complications."])
SENTICOL2 = Q(33773275, "SENTICOL-2 (France)", "sentinel node biopsy alone vs with pelvic lymphadenectomy: morbidity", [
    "Randomised, 206 patients (105 vs 101), FIGO 2009 IA2-IIA1, 87.4% IB1.",
    "Lymphatic morbidity 31.4% vs 51.5%, p=0.0046; neurological symptoms 7.8% vs 20.6%, p=0.01; significant lymphoedema not different. 3-year recurrence-free survival 92.0% vs 94.4%, not significant."])
CNP = Q(41512771, "Carbon nanoparticle sentinel node trial (Wang 2026)", "sentinel node biopsy vs lymphadenectomy", [
    "Randomised, 208 patients (104 per arm), FIGO 2018 IA2-IB1.",
    "Leg lymphoedema 3.8% vs 19.2%, lymphocele 18.3% vs 43.3%, both p&lt;0.01. DFS with a median follow-up of 18 months: 98.2% vs 95.2%, HR 0.51 (95% CI 0.10-2.55), p=0.42."])
SLN_MA = M("Sentinel node biopsy: meta-analyses", "early-stage disease", [
    ("Toth 2026, 11 studies, 3842 patients", 43173868, "3-year DFS 95% (sentinel only) vs 93% (lymphadenectomy), p=0.246."),
    ("Xiao 2026, six comparative studies", 41858361, "OS HR 0.92 (95% CI 0.65-1.31); complications RR 0.70, p=0.04; recurrence RR 0.96 (0.36-2.53)."),
    ("He 2026, 49 studies", 41837848, "False-negative rate 10.9% (95% CI 6.0-16.7), similar below and above 2 cm."),
    ("Guani 2022, low-volume nodal metastasis, 11 studies", 34949436, "Micrometastasis vs node-negative: DFS HR 4.10 (2.71-6.20), OS HR 6.94 (2.56-18.81)."),
], tags=MA)
FILM = Q(30143441, "FILM", "indocyanine green vs isosulfan blue for sentinel node mapping", [
    "Randomised, phase III, within-patient comparison, 180 patients with stage I cervical or endometrial cancer (176 evaluable).",
    "Per protocol, 97% of sentinel nodes were found with the green dye vs 47% with the blue dye, p&lt;0.0001."])
RACC = Q(42842268, "RACC (Europe), perioperative results", "robot-assisted vs open radical hysterectomy", [
    "Randomised, phase III, non-inferiority, 900 patients; the oncological primary outcome is not in this report.",
    "Intraoperative complications 5.7% vs 10.0%, mostly minor (difference -4.3 points, 95% CI -8.0 to -0.6); 30-day complications 33.4% vs 34.8%; quality of life differences small.",
    "Conclusion: no improvement in clinically consequential postoperative outcomes with the robot."], tags=["Survival not yet reported"])
SIMPLE_MA = M("Simple vs radical hysterectomy: further evidence", "low-risk early disease", [
    ("Cochrane review (Kietpeerakool 2025), two trials, 740 women", 41090469, "Stage IA2-IB1. Death HR 1.26 (95% CI 0.48-3.28), DFS HR 1.01 (0.48-2.11), low certainty; fewer adverse events."),
    ("SHAPE, by risk group (Kim 2026)", 41520567, "Very low-risk (107 patients, ConCerv-type criteria): no recurrence in either arm at 4.5 years. Others (575): 3-year pelvic recurrence-free survival 96.9% vs 97.4%, HR 1.15 (0.49-2.70); extrapelvic HR 3.64 (0.76-17.5)."),
    ("SHAPE, route of surgery (Plante 2025)", 39878257, "338 simple hysterectomies: recurrence 4.3% (minimally invasive) vs 5.3% (open), p=0.73; route not randomised."),
    ("LESSER, randomised phase II, 40 patients", 36696980, "Tumours up to 2 cm: 3-year DFS 95% (simple) vs 100% (modified radical), 5-year OS 90% vs 91%."),
    ("Taliento 2024, seven studies, 6977 patients", 38471373, "Recurrence OR 0.88 (0.50-1.57), OS OR 1.23 (0.69-2.19); less bladder injury and dysfunction."),
    ("Zeng 2024, nine studies", 38745744, "OS HR 1.04 (0.86-1.27), DFS HR 1.39 (0.59-3.29)."),
], tags=MA)
MIS_MA = M("Minimally invasive vs open radical hysterectomy: meta-analyses and other trials", "after LACC", [
    ("Nitecki 2020, 15 observational studies, 9499 patients", 32525511, "Recurrence or death HR 1.71 (95% CI 1.36-2.15), death HR 1.56 (1.16-2.11) with minimally invasive surgery."),
    ("Wu 2026, 15 studies", 42249382, "5-year DFS better with open surgery, OR 1.70 (1.27-2.27); OS not different, OR 1.08 (0.90-1.15)."),
    ("Zhang 2022, 14 randomised trials, 1700 patients", 36256872, "Laparoscopy: less blood loss; relapse OR 1.45 (0.56-3.74), survival OR 0.75 (0.52-1.08), not significant."),
    ("Li 2023, without a uterine manipulator, six studies, 2150 women", 36331008, "Relapse HR still raised, 1.55 (1.15-2.10)."),
    ("Song 2024, with protective colpotomy", 38457858, "Recurrence-free and overall survival similar to open surgery in observational studies."),
    ("Campos 2021, randomised, 30 patients", 33507684, "Single centre, stage IA2-IIA: OS HR 2.05 (0.51-8.24), DFS HR 2.13 (0.39-11.7) for laparoscopy."),
    ("Hwang 2025, urological complications, 35 studies", 39710105, "OR 3.19 (2.64-3.86) with minimally invasive surgery, mainly ureterovaginal fistula."),
    ("LACC quality of life (Frumovitz 2020)", 32502445, "496 of the 631 patients: FACT-Cx total score at 6 weeks 130.0 (minimally invasive) vs 128.7 (open), at 3 months 133.0 vs 132.0; no difference."),
], tags=MA)
MILACC = Q(37652529, "MILACC (LACC sub-study)", "were node micrometastases missed in patients who recurred?", [
    "20 LACC patients with recurrence and negative nodes, 90% from the minimally invasive arm; 412 nodes re-examined by ultrastaging.",
    "No low-volume metastasis was found, so missed nodal disease is unlikely to explain the higher local recurrence."], tags=["Exploratory analysis"])
NODE_OP = Q(39373932, "Positive node found during surgery (Chen 2024)", "complete vs abandon the radical hysterectomy, meta-analysis", [
    "Eight studies, 2105 patients.", "OS HR 1.35 (95% CI 0.93-1.97), DFS HR 0.61 (0.13-2.84), no significant difference; recurrence lower when surgery was completed, RR 0.49 (0.30-0.79)."], tags=MA)
CONE_MA = M("Conisation before radical hysterectomy", "meta-analyses of observational studies", [
    ("Han 2023, 11 studies, 4184 patients", 37207501, "DFS HR 0.23 (95% CI 0.12-0.44), OS HR 0.54 (0.33-0.86) in favour of conisation; those patients had smaller tumours."),
    ("Wang 2023, 12 studies", 37527959, "DFS HR 0.28 (0.19-0.41); OS not shown to improve."),
], tags=MA)
PREBT = Q(36459858, "Preoperative brachytherapy (Vieira-Serna 2023)", "meta-analysis, early-stage disease", [
    "13 studies: three randomised, ten not.",
    "Randomised trials: recurrence OR 0.34 (95% CI 0.13-0.91) and positive margins OR 0.28 (0.09-0.89) in favour of brachytherapy. Non-randomised studies: 5-year survival OR 1.78 (1.11-2.84).",
    "Conclusion: promising; needs modern randomised trials."], tags=MA)
NOGGO = Q(22357252, "NOGGO-AGO", "high risk after hysterectomy: paclitaxel-carboplatin then RT vs cisplatin chemoradiation", [
    "Randomised, phase III, 271 patients, 263 evaluable (132 vs 131); RT 50.4 Gy.",
    "2-year PFS 87.2% (sequential) vs 81.8%, p=0.235; 5-year survival 85.8% vs 78.9%, p=0.25. Haematological toxicity higher with chemoradiation; alopecia and neuropathy higher with paclitaxel.",
    "Conclusion: no significant survival benefit; an alternative when immediate RT is not possible."])
ZHAO = Q(27391158, "Consolidation after postoperative chemoradiation (Zhao 2016)", "high risk: chemoradiation +/- paclitaxel-cisplatin consolidation", [
    "Randomised, phase III, preliminary results, 146 patients.",
    "DFS HR 1.25 (95% CI 0.60-2.60), p=0.55; OS HR 1.43 (0.64-3.20), p=0.38, for no consolidation. Grade 3-4 marrow suppression 12.3% vs 25.4%."], tags=["Early results only"])
SUN = Q(25935645, "Intermediate risk, topotecan-cisplatin (Sun 2015)", "RT vs chemoradiation vs chemoradiation and consolidation after radical hysterectomy", [
    "Randomised, phase III, closed early for toxicity after 39 patients (14, 15 and 10).",
    "Grade 3-4 neutropenia 15.4%, 46.7% and 100%, p=0.002. Survival was not analysed."], tags=["Stopped early"])
INT_MA = M("Intermediate-risk disease: meta-analyses of adjuvant treatment", "after radical hysterectomy", [
    ("Ripepi 2025, 11 studies, 4011 patients", 40282496, "Adjuvant therapy vs none: recurrence OR 0.92 (95% CI 0.70-1.20), death OR 1.05 (0.77-1.46); pelvic recurrence lower, OR 0.48 (0.23-0.98), distant higher, OR 2.10 (1.02-4.33)."),
    ("da Silva 2025, nine studies, 1504 patients", 40507766, "RT vs observation: recurrence OR 0.75 (0.38-1.46), death OR 0.97 (0.52-1.80); tumour of 4 cm or more predicted recurrence, HR 1.83."),
    ("Guo 2022, 13 studies", 35181028, "Chemoradiation vs RT: better recurrence-free survival with several risk factors, OR 3.11 (1.04-4.99); not with one, OR 1.80 (0.96-3.36). Grade 3-4 haematological toxicity OR 7.73."),
    ("Li 2019, nine studies, 1802 patients", 31082737, "Chemoradiation vs RT: RFS OR 3.43 (2.08-5.67), OS OR 1.80 (1.30-2.50). GOG-0263, the randomised trial, has since shown no significant benefit."),
    ("Sagi-Dain 2019, five studies, 591 patients", 31344705, "RT with two or more risk factors: recurrence OR 0.46 (0.28-0.74), OS OR 1.86 (1.03-3.36); no benefit once patients with one factor were added."),
], tags=MA)
ACT_RT_MA = Q(29770631, "Adjuvant chemotherapy vs adjuvant RT or chemoradiation (Lee 2018)", "after radical surgery, meta-analysis", [
    "Two randomised trials and 11 observational studies (942 chemotherapy, 1721 RT or chemoradiation).",
    "No difference in mortality or any recurrence; distant recurrence OR 0.69 (95% CI 0.54-0.88) in favour of chemotherapy."], tags=MA)
FERT = M("Fertility-sparing treatment: meta-analyses", "observational studies", [
    ("Vincze 2026, tumours of 2 cm or more, 19 studies, 1453 women", 41687593, "Pregnancy 31% (95% CI 23-41%) after neoadjuvant chemotherapy and fertility-sparing surgery vs 8% (1-43%) with surgery first; recurrence 13% vs 10%, p=0.415."),
    ("Dantas 2026, conisation with nodal assessment, 12 studies, 548 women", 42576341, "Recurrence 4% (2-7%), positive nodes 3%."),
    ("Guo 2021, trachelectomy vs hysterectomy", 34859038, "Recurrence-free survival HR 0.99 (0.96-1.01)."),
    ("Laios 2022, ovarian transposition, 29 publications, 1160 women", 35869476, "Ovarian function kept in 91% after surgery alone; metastasis to a transposed ovary was very rare."),
], tags=MA)
OVGRAFT = Q(41759360, "Ovarian graft (Brazil, 2022-2025)", "autologous subcutaneous ovarian graft vs none before pelvic RT", [
    "Randomised, phase II, exploratory, 22 women aged up to 35 years.",
    "Hormone profile of working ovaries at 6 months in 85% with the graft, in none of the controls."], tags=P2)
NACT_SURG_MA = M("Neoadjuvant chemotherapy and surgery: further meta-analyses", "locally advanced or bulky disease", [
    ("Marchetti 2020, two randomised trials, 1259 patients", 31838220, "Vs chemoradiation: OS HR 1.08 (95% CI 0.86-1.36); relapse HR 1.32 (1.07-1.62) in favour of chemoradiation."),
    ("Gao 2024, two randomised and eight retrospective studies, 2879 patients", 38978730, "Vs chemoradiation: OS HR 0.71 (0.51-1.00), DFS HR 0.65 (0.38-1.14)."),
    ("Ronsini 2024", 39061182, "Vs chemoradiation, randomised trials only: DFS OR 1.10 (0.67-1.80), OS OR 1.09 (0.63-1.91)."),
    ("Borghi 2024, 25 studies, 1984 patients", 38011989, "Three drugs vs two: OS HR 0.63 (0.41-0.97); the authors state that this approach is not a standard of care."),
    ("Yan 2020, surgery vs chemoradiation for IB2-IIA, seven studies, 687 patients", 32000377, "OS HR 0.49 (0.36-0.67) in favour of surgery; more grade 3-4 genitourinary events, OR 2.3; mostly retrospective."),
    ("Cheng 2021, IB2-IIA2, network of 13 randomised trials", 34615494, "Chemoradiation ranked best for relapse; chemoradiation with surgery for OS."),
], tags=MA)
SNAP01 = Q(15961761, "SNAP01 (Italy)", "neoadjuvant paclitaxel-ifosfamide-cisplatin vs ifosfamide-cisplatin before radical surgery", [
    "Randomised, 219 patients with locally advanced squamous cancer, three courses. Median follow-up 43.4 months.",
    "Optimal pathological response 48% vs 23%, p=0.0003; failure HR 0.75 (95% CI 0.48-1.17); death HR 0.66 (0.39-1.10), p=0.11.",
    "Conclusion: higher response, no significant survival gain."])
NEC = M("Neuroendocrine carcinoma of the cervix", "local treatment, meta-analyses of retrospective studies", [
    ("Fan 2026, stage I-II, five studies, 650 patients", 41308227, "Surgery vs definitive RT: OS HR 0.53 (95% CI 0.31-0.91), p=0.021; selection bias likely."),
    ("Kim 2023, postoperative RT, 13 studies", 36773379, "Pelvic recurrence RR 0.60 (0.34-1.08), any recurrence RR 1.21 (0.85-1.70); deaths 34.8% vs 35.2%."),
], tags=MA)
NERVE = M("Nerve-sparing radical hysterectomy", "bladder function", [
    ("Cochrane review (Kietpeerakool 2019), four trials, 205 women", 30746689, "Less postoperative bladder dysfunction; oncological safety unclear, very low certainty."),
    ("Ma 2021, 13 randomised trials, 1002 patients", 34657619, "Laparoscopic nerve-sparing surgery: earlier catheter removal, longer operation."),
], tags=MA)

# ---------------------------------------------------------------- preinvasive disease
CIN_NMA = Q(35835138, "Treatments for CIN and stage IA1 (Athanasiou 2022)", "network meta-analysis of failure and preterm birth", [
    "71 studies with 19,240 women for treatment failure (25 randomised); 29 studies with 68,817 women for preterm birth.",
    "Failure vs large loop excision (LLETZ): laser conisation OR 0.59 (95% CI 0.44-0.79), cold knife 0.63 (0.50-0.81), laser ablation 1.69 (1.27-2.24), cryotherapy 1.84 (1.33-2.56).",
    "Conclusion: larger excisions fail less often but carry more preterm birth; ablation probably does not raise that risk."], tags=MA)
MARGIN = Q(29126708, "Positive margins after excision (Arbyn 2017)", "meta-analysis", [
    "97 studies, 44,446 women.", "Positive margins 23.1%; residual or recurrent CIN2+ 6.6%, RR 4.8 (95% CI 3.2-7.2) with positive margins. High-risk HPV testing after treatment predicted failure better: sensitivity 91.0% vs 55.8%; risk 0.8% when negative."], tags=MA)
HPVVAX = M("HPV vaccination around excision of CIN", "to prevent recurrence", [
    ("Cochrane review (Kapp 2025)", 40919695, "Two randomised trials, 420 women: CIN2+ RR 0.40 (95% CI 0.26-0.63), low certainty; seven larger non-randomised comparisons agree in direction."),
    ("Maiorano 2026, 17 studies, 33,181 women", 41821885, "CIN2+ recurrence RR 0.38 (0.29-0.51); similar with clear and positive margins."),
    ("Petras 2023, 20 studies", 37553234, "Vaccine effectiveness 69.5% (54.7-79.5%), highest with the first dose on or after the day of excision."),
], tags=MA)
IMIQ = M("Imiquimod vs excision", "high-grade lesions", [
    ("Polterauer 2022, phase III, 93 patients (Austria)", 35177279, "HPV clearance 43.1% vs 64.3% (LLETZ); complete histological remission 37% with imiquimod."),
    ("TOPIC-2, randomised, residual or recurrent CIN, 35 women (Netherlands)", 38556619, "Success 33% vs 100% (LLETZ), p&lt;0.001; stopped for futility."),
    ("Hamar 2024, eight studies, 672 patients", 38672691, "Inferior to conisation, RR 0.62 (95% CI 0.42-0.92)."),
])
PDT = M("Photodynamic therapy", "vs excision or placebo", [
    ("Wang 2026, six randomised trials, 973 patients", 41740824, "Lesion remission OR 2.27 (95% CI 1.66-3.11), HPV clearance OR 1.99 (1.32-2.99)."),
    ("Liu 2025, nine studies vs conisation", 40058445, "Response at 3-6 months OR 1.64 (0.97-2.76), 12-month recurrence OR 2.97 (0.62-14.25), neither significant; less bleeding and scarring."),
], tags=MA)
BENEDETTI = Q(11773168, "Italian multicentre trial (Benedetti-Panici 2002)", "neoadjuvant cisplatin-based chemotherapy and radical surgery vs RT alone", [
    "Randomised, phase III, 441 patients (409 eligible), squamous cancer, stage IB2-III. The control was RT without chemotherapy.",
    "5-year OS 58.9% vs 44.5%, p=0.007; PFS 55.4% vs 41.3%, p=0.02. Benefit in IB2-IIB (OS 64.7% vs 46.4%, p=0.005), not in stage III (41.6% vs 36.7%, p=0.36)."])
JCOG0102 = Q(23640393, "JCOG0102 (Japan)", "BOMP chemotherapy then radical surgery vs radical surgery", [
    "Randomised, phase III, 134 patients, IB2, IIA2 or IIB squamous cancer; stopped at the first interim analysis.",
    "5-year OS 70.0% vs 74.4%, p=0.85; fewer patients needed postoperative RT (58% vs 80%, p=0.015)."])
NACT_RCT = M("Neoadjuvant treatment before surgery: further randomised trials", "China", [
    ("Yang 2016, 219 patients", 26115978, "Chemotherapy (irinotecan-cisplatin or paclitaxel-cisplatin) then surgery vs surgery: DFS and OS not different; fewer patients received postoperative RT."),
    ("Wen 2012, four arms, 123 patients", 22274319, "Surgery alone, or after brachytherapy, intravenous or intra-arterial chemotherapy, IB2-IIA: 3-year PFS 70.7%, 66.3%, 81.5%, 79.7% (p=0.354); OS not different."),
    ("Jing 2021, IB2-IIA2, 68 patients", 34253208, "Less deep invasion and vascular emboli after chemotherapy; 3- and 5-year survival not improved."),
])
EPO_ADJ = Q(21860000, "NOGGO-AGO, epoetin alfa", "high risk after surgery: carboplatin-ifosfamide then pelvic RT, +/- epoetin alfa", [
    "Randomised, phase III, 257 patients.",
    "5-year RFS 78% with epoetin vs 70%; HR 0.66 (95% CI 0.39-1.12), p=0.06; OS HR 0.88 (0.51-1.50); thrombovascular events 2%.",
    "Conclusion: safe, but no significant gain in RFS or OS."])

from cervix_f_metastatic import CONSERV, SENTIX, VAX_LEEP  # noqa: E402

OV = "Cervix/Overview"
NBL = wiki(NB, "Early stage non-bulky")
BOXES = [
    (NB, "after:Surgery_vs._RT", "Which operation: simple or radical, open or minimally invasive", "", [SHAPE, SIMPLE_MA, CONSERV, LACC, RACC, MIS_MA, CONE_MA, NERVE, PREBT]),
    (NB, "after:Surgery_vs._RT", "Sentinel nodes and node dissection", "", [PHENIX, SENTICOL2, CNP, SENTIX, SLN_MA, FILM, MILACC, NODE_OP]),
    (NB, "after:Surgery_+/-_Post-op_RT", "Intermediate risk: observation, RT or chemoradiation", "", [GOG263, SUN, INT_MA, YOKOI]),
    (NB, "after:Surgery_+_Post-op_RT_vs._Post-op_CRT", "High risk: adding chemotherapy", "", [R0724, STARS, NOGGO, ZHAO, EPO_ADJ, HUANGN]),
    (NB, "after:Adjuvant_RT_vs_Adjuvant_Chemo", "Adjuvant chemotherapy alone: newer evidence", "", [WENG, ACT_RT_MA]),
    (BU, "after:Surgery_+/-_Neoadjuvant_chemotherapy", "Chemotherapy before surgery: further trials", "", [JCOG0102, NACT_RCT, SNAP01]),
    (BU, "after:Neoadjuvant_Chemotherapy_+_Surgery_vs_Definitive_ChemoRT", "Neoadjuvant chemotherapy and surgery: pooled evidence", "", [COCHRANE26, LI26, NACT_SURG_MA, BENEDETTI]),
    (BU, "after:Surgery_+_Post-op_RT_vs._Post-op_CRT", "Postoperative chemoradiation: newer trials", "GOG-0263, RTOG 0724, STARS and the meta-analyses of postoperative treatment are on the " + NBL + " page.", [HUANGN]),
    (IA, "after:Surgical_Series", "Conservative and fertility-sparing surgery", "SHAPE and the hysterectomy meta-analyses are on the " + NBL + " page.", [CONSERV, FERT]),
    (PRE, "after:Overview", "Which excision or ablation: network meta-analysis and margins", "", [CIN_NMA, MARGIN]),
    (PRE, "after:Overview", "Vaccine, imiquimod and photodynamic therapy", "", [VAX_LEEP, HPVVAX, IMIQ, PDT]),
    (OV, "after:Treatment_of_the_pregnant_patient_and_fertility-sparing_treatment", "Fertility and ovarian function", "", [FERT, OVGRAFT]),
    (OV, "after:Adenocarcinoma", "Neuroendocrine carcinoma of the cervix", "", [NEC]),
]
NAMES = {
    NB: ["GOG-0263", "RTOG 0724 (congress report)", "STARS", "SHAPE", "LACC final survival", "RACC perioperative results", "PHENIX-I", "SENTICOL-2", "SENTIX", "GOG-278", "ConCerv", "Weng 2023", "NOGGO-AGO trials", "meta-analyses of surgery, sentinel nodes and adjuvant treatment"],
    BU: ["Cochrane 2026 review of neoadjuvant chemotherapy and surgery", "JCOG0102", "SNAP01", "Benedetti-Panici 2002", "postoperative network meta-analysis"],
    IA: ["GOG-278", "ConCerv", "fertility-sparing meta-analyses"],
    PRE: ["CIN network meta-analysis", "margin meta-analysis", "HPV vaccination around excision", "imiquimod and photodynamic trials"],
    OV: ["fertility-sparing meta-analyses", "ovarian graft trial", "neuroendocrine carcinoma meta-analyses"],
}
UNREADABLE = ["RTOG 0724: only the ASCO 2024 abstract is out; no full paper was found"]
NO_RESULTS = ["ROCC / GOG-3043 (robotic vs open radical hysterectomy)", "RACC: cancer outcome not reported yet", "CERVANTES (intermediate risk: observation vs RT)", "PAROLA (para-aortic staging)", "G-EAC adjuvant chemotherapy trial (gastric-type adenocarcinoma)"]
ORIGINAL_ERRORS = ["Preinvasive: the Yonsei series is dated 1868-2005 in the original (a typing error)"]
