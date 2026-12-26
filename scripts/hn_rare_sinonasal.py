"""Sinonasal cancer (December 2026): overview, staging, maxillary sinus, ethmoid sinuses, nasal cavity and nasal vestibule.
Trials, meta-analyses, registry analyses, radiotherapy series and guidelines, read 26 Dec 2026 (PubMed abstracts unless an entry says otherwise).
Esthesioneuroblastoma and mucosal melanoma are in other modules."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_rare_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

OV = "Head_&_Neck/Sinonasal/Overview"
ST = "Head_&_Neck/Sinonasal/Staging"
MX = "Head_&_Neck/Sinonasal/Maxillary_sinus"
ET = "Head_&_Neck/Sinonasal/Ethmoid_sinuses"
NC = "Head_&_Neck/Sinonasal/Nasal_cavity"


def P(pmid):
    return ("PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def C(authors, title, journal, first, year, pmid, doi=None):
    """Citation line: authors, title, journal reference and links."""
    end = "" if title.endswith("?") else "."
    return f"{authors} {title}{end} {journal}." + sp(PL(title, first, year, pmid=pmid, doi=doi))


# ============================================================== induction chemotherapy (Overview)

EA3163 = E("ECOG-ACRIN EA3163 (USA)", "docetaxel and cisplatin x3 before surgery vs surgery first, T3/T4a and selected T4b nasal and paranasal sinus SCC needing orbital or skull base resection", [
    "Randomised phase II, the only randomised trial of induction chemotherapy found for this disease. 82 patients planned; open March 2018 - November 2023, closed for slow accrual after 29 patients, 25 eligible and treated, 23 evaluable for structure preservation. Docetaxel and cisplatin 75 mg/m2 each every 3 weeks. Postoperative RT in both arms: 60 Gy in 30 fractions, elective nodes 54 Gy, and 66 Gy with weekly cisplatin 40 mg/m2 for positive margins or extracapsular spread; protons allowed. Co-primary endpoints: structure preservation (orbit or base of skull) and OS.",
    C("Saba NF, Flamand Y, Lin DT, et al.", "Neoadjuvant Chemotherapy and Surgery versus Surgery for Organ Preservation of T3 and T4a Nasal and Paranasal Sinus Squamous Cell Carcinoma: ECOG-ACRIN EA3163", "Clin Cancer Res 2025;31(12):2339-2346", "Saba", 2025, 40227186, "10.1158/1078-0432.CCR-24-4085"),
    ("Structure preservation (chemotherapy then surgery vs surgery):", [
        "All evaluable: 5/10, 50% (95% CI 18.7-81.3) vs 2/13, 15% (1.9-45.4), p=0.17.",
        "Pathological T3/T4a only (18 patients): 5/7, 71% (29.0-96.3) vs 2/11, 18% (2.3-51.8), p=0.049.",
        "Orbit 83% vs 38%; base of skull 67% vs 33%.",
    ]),
    "Survival (25 patients, median follow-up 32.8 months, not mature): 2-year OS 90.0% (95% CI 47.3-98.5) with chemotherapy vs 90.9% (50.8-98.7), p=0.77; 2-year PFS 90.0% (47.3-98.5) vs 79.6% (39.3-94.5), p=0.73.",
    "Imaging after chemotherapy: tumour regressed from the orbit in 5 of 7 and from the skull base in 5 of 11.",
    "Toxicity: the commonest grade 3 or higher events were mucositis, anaemia, nausea and lymphopenia (each above 10%); no grade 5 event.",
    "Conclusion: the authors see support for neoadjuvant chemotherapy to preserve structures. They call the study under-powered: the main comparison was not significant, and survival did not differ between the arms.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12165817/"), P(40227186)], tags=[RP2])

MDA_IC = E("MD Anderson phase II (USA; NCT00707473)", "docetaxel, cisplatin and fluorouracil, then response-directed local treatment, stage II-IV sinonasal SCC", [
    "Single-arm phase II, 31 enrolled 2008-2020, 28 evaluable; T4a 57%, T4b 21%, node positive 36%. Responders had chemoradiotherapy; non-responders had surgery with adjuvant RT or chemoradiotherapy. Primary endpoints: response rate and locoregional control.",
    C("Contrera KJ, Ferrarotto R, Gunn B, et al.", "Phase II Trial of Induction Chemotherapy for Advanced Sinonasal Squamous Cell Carcinoma", "Clin Cancer Res 2025;31(2):258-265", "Contrera", 2025, 39531535, "10.1158/1078-0432.CCR-24-1416"),
    "Outcomes: response 82.1%, no progression during chemotherapy; 2-year locoregional control 64.3% (95% CI 40.4-77.6), PFS 52.4% (32.3-69.0), OS 69.4% (44.9-80.4); median OS 47.4 months. No survival difference between surgery and chemoradiotherapy (HR 1.07, 0.9-3.84 as printed).",
    "Organ preservation in 63% of patients alive at 2 years.",
    "Toxicity: grade 3 in 54%, grade 4 in 18%, no grade 5.",
], read=[P(39531535)], tags=[SA2, ABS])

SINTART1 = E("SINTART 1 (Italy)", "histology-driven induction chemotherapy, then surgery or (chemo)radiotherapy, resectable locally advanced disease", [
    "Single-arm multicentre phase II, 35 evaluable patients with SCC, intestinal-type adenocarcinoma, undifferentiated or neuroendocrine carcinoma or olfactory neuroblastoma. Up to 5 cycles; chemoradiotherapy if the tumour diameter shrank by 80% or more, otherwise surgery and adjuvant (chemo)radiotherapy. Photons, protons or carbon ions by site and stage. Primary endpoint: 5-year PFS.",
    C("Resteghini C, Castelnuovo P, Nicolai P, et al.", "The SINTART 1 study. A phase II non-randomised controlled trial of induction chemotherapy, surgery, photon-, proton- and carbon ion-based radiotherapy integration in patients with locally advanced resectable sinonasal tumours", "Eur J Cancer 2023;187:185-194", "Resteghini", 2023, 37164774, "10.1016/j.ejca.2023.03.033"),
    "Outcomes: 5-year PFS 38% (95% CI 21-69), median 26 months; 5-year OS 46% (28-75), median 36 months. Response to induction 54% (60% in undifferentiated carcinoma).",
    "Volume reduction of 80% or more vs less: 3-year PFS 82% vs 28% (p=0.010), 3-year OS 92% vs 36% (p=0.029).",
    "Local treatment: 14 definitive (chemo)radiotherapy, 20 surgery.",
], read=[P(37164774)], tags=[SA2, ABS])

SINTART2 = E("SINTART 2 (Italy)", "induction chemotherapy, then photon, proton or carbon-ion RT, unresectable locally advanced disease", [
    "Single-arm multicentre phase II, 25 evaluable patients, same histologies, up to 5 cycles. Primary endpoint: 5-year PFS.",
    C("Bossi P, Orlandi E, Resteghini C, et al.", "The SINTART 2 Study. A phase II non-randomised controlled trial of induction chemotherapy, photon-, proton- and carbon-ion-based radiotherapy integration in patients with locally advanced unresectable sinonasal tumours", "Eur J Cancer 2023;187:134-143", "Bossi", 2023, 37163806, "10.1016/j.ejca.2023.03.034"),
    "Outcomes: 5-year PFS 26.8% (95% CI 12.6-57.1), median 18 months; 5-year OS 23.8% (9.5-59.3), median 27 months; response to induction 40%.",
    "Conclusion: no significant improvement in survival over earlier experience; overall safety acceptable.",
], read=[P(37163806)], tags=[SA2, ABS])

KCSG = E("KCSG HN18-07 (Korea; KCT0003377)", "docetaxel, cisplatin and fluorouracil x3 with pegteograstim, unresectable T3/4 sinonasal SCC", [
    "Single-arm phase II, 25 patients evaluable. Primary endpoint: response rate. Local treatment afterwards was chemoradiotherapy in 15 and surgery in 10.",
    C("Keam B, An HJ, Shin SH, et al.", "Phase II Trial of Neoadjuvant Docetaxel/Cisplatin/5-Fluorouracil Combined with Pegteograstim for Unresectable, Locally Advanced Sinonasal Squamous Cell Carcinoma: KCSG HN18-07", "Cancer Res Treat 2025;57(3):701-708", "Keam", 2025, 39701091, "10.4143/crt.2024.1025"),
    "Outcomes, median follow-up 25.5 months: response 72.0%; 2-year PFS 60.4%; no eye was removed.",
    "Toxicity grade 3 or higher: neutropenia 48.1%, febrile neutropenia 14.8%, acute kidney injury 22.2%.",
], read=[P(39701091)], tags=[SA2, ABS])

MDA_RETRO = E("MD Anderson 1988-2017 (Abdelmeguid)", "induction chemotherapy then definitive local treatment, stage III-IV sinonasal SCC", [
    "Retrospective, 123 patients, 89% T4, 29.3% node positive; mostly platinum and taxane. Median follow-up 32.6 months.",
    C("Abdelmeguid AS, Teeramatwanich W, Roberts DB, et al.", "Neoadjuvant chemotherapy for locoregionally advanced squamous cell carcinoma of the paranasal sinuses", "Cancer 2021;127(11):1788-1795", "Abdelmeguid", 2021, 33567468, "10.1002/cncr.33452"),
    "Outcomes: at least a partial response in 57.8%; 2-year OS 61.4%; orbital preservation 81.5%; recurrence 26.8%. Patients with a response or stable disease did better than those with progression.",
], read=[P(33567468)], tags=[RETRO, ABS])

IC_ONGOING = E("Induction chemo-immunotherapy: no trial results yet", "ongoing prospective trials, status read December 2026", [
    "NCT07281417 (NCI, USA): randomised phase II, cemiplimab with carboplatin and paclitaxel vs carboplatin and paclitaxel x2 cycles before local treatment, sinonasal SCC; 108 patients planned; primary endpoint EFS. Responders have chemoradiotherapy instead of surgery; the others surgery and RT in 30 fractions with weekly platinum. Open since September 2026, completion estimated December 2030.",
    "NCT05027633, I-NAPA (MD Anderson): single-arm phase II, pembrolizumab, docetaxel and platinum before RT, 35 patients planned; primary endpoint response rate; enrolling.",
    "NCT05925491 (ICS Maugeri, Italy): single-arm phase II, pembrolizumab, docetaxel and platinum x3 in locally advanced sinonasal undifferentiated carcinoma, 28 patients planned; recruiting.",
    "A review by the SINTART investigators comes to the same view: prospective evidence is still needed. "
    + C("Gili R, Bossi P, Resteghini C.", "What have we learned about clinical trials on sinonasal cancer?", "Curr Opin Otolaryngol Head Neck Surg 2027;35(1):25-30", "Gili", 2027, 43186027, "10.1097/MOO.0000000000001172"),
], read=[("UC Irvine trial page (NCT07281417)", "https://clinicaltrials.icts.uci.edu/trial/NCT07281417"),
         ("Veeva CTV (NCT05027633)", "https://ctv.veeva.com/study/immunotherapy-with-chemotherapy-and-chemoradiation-for-advanced-squamous-cancer-of-nasal-cavity-pa"),
         ("MedPath (NCT05925491)", "https://trial.medpath.com/clinical-trial/fe399029f0ddbeb8/nct05925491-neoadjuvant-pembrolizumab-chemotherapy-sinonasal-carcinoma"), P(43186027)], tags=["No results yet"])

RM_PEMBRO = E("Pembrolizumab with nab-paclitaxel and platinum (China)", "first-line, recurrent or metastatic sinonasal SCC", [
    "Single-arm prospective phase II, 20 patients; pembrolizumab maintenance up to 35 cycles. Primary endpoint: response rate.",
    C("Qian Y, Tang L, Yao J, et al.", "Pembrolizumab with Chemotherapy for Patients with Recurrent or Metastatic Nasal Cavity and Paranasal Sinus Squamous Cell Carcinoma: A Prospective Phase ll Study", "Clin Cancer Res 2025;31(9):1636-1643", "Qian", 2025, 39992644, "10.1158/1078-0432.CCR-24-4148"),
    "Outcomes, median follow-up 18.1 months: response 60.0% (95% CI 36.1-80.9); median PFS 12.2 months (9.0 to not estimated); median OS not reached. Grade 3/4 treatment-related events 30.0%, all haematological.",
], read=[P(39992644)], tags=[SA2, ABS])

# ============================================================== combined modality, surgery, orbit, neck (Overview)

NCDB_ROBIN = E("NCDB 2004-2012 (USA; Robin)", "treatment modalities compared with surgery alone, sinonasal SCC", [
    "Registry analysis; 11,160 patients with sinonasal malignancy, modalities compared in SCC, multivariable and propensity-matched.",
    C("Robin TP, Jones BL, Gordon OM, et al.", "A comprehensive comparative analysis of treatment modalities for sinonasal malignancies", "Cancer 2017;123(16):3040-3049", "Robin", 2017, 28369832, "10.1002/cncr.30686"),
    ("HR for death vs surgery alone:", [
        "Adjuvant RT 0.658 (p&lt;0.001); adjuvant chemoradiotherapy 0.696 (p=0.002); neoadjuvant treatment 0.656 (p=0.007).",
        "RT alone 1.294 (p=0.001); chemotherapy alone 1.834 (p&lt;0.001).",
    ]),
    "Neoadjuvant chemoradiotherapy was associated with negative margins (OR 2.641, p=0.045).",
    "Conclusion: surgery is the mainstay, and multimodality treatment is associated with better OS.",
], read=[P(28369832)], tags=[REG, ABS])

DAHANCA = E("DAHANCA nationwide cohort 2008-2015 (Denmark)", "all sinonasal carcinoma after national guidelines were introduced", [
    "Population-based, 331 patients, 264 (80%) treated with curative intent; followed to May 2020.",
    C("Filtenborg MV, Lilja-Fischer JK, Sharma MB, et al.", "Sinonasal cancer in Denmark 2008-2015: a population-based phase-4 cohort study from DAHANCA", "Acta Oncol 2021;60(3):333-342", "Filtenborg", 2021, 33544640, "10.1080/0284186X.2021.1874618"),
    "Outcomes: 5-year OS 56% after curative treatment; failure in 41%, of which 81% at the primary site. Combined treatment lowered locoregional failure (HR 0.53, 95% CI 0.30-0.92); not following the guideline raised it (HR 2.0, 1.1-3.5).",
], read=[P(33544640)], tags=[REG, ABS])

UK_SLEVIN = E("Four UK centres 2012-2017 (Slevin)", "adjuvant or definitive IMRT, stage IVa/b sinonasal SCC", [
    "Retrospective, 56 patients, 70% maxillary sinus; 41 had surgery and adjuvant (chemo)radiotherapy, 15 definitive (chemo)radiotherapy. Median follow-up 3.8 years.",
    C("Slevin F, Pan S, Mistry H, et al.", "A Multicentre UK Study of Outcomes for Locally Advanced Sinonasal Squamous Cell Carcinoma Treated with Adjuvant or Definitive Intensity-modulated Radiotherapy", "Clin Oncol (R Coll Radiol) 2021;33(10):e450-e461", "Slevin", 2021, 34147323, "10.1016/j.clon.2021.05.012"),
    "Outcomes: 5-year OS 30.2%, PFS 24.2%; local failure 33%, regional 33%, distant 16%.",
], read=[P(34147323)], tags=[RETRO, ABS])

PMH_PREOP = E("Princess Margaret 2005-2021 (Canada; Chelvarajah)", "preoperative vs postoperative RT, resectable sinonasal SCC", [
    "Retrospective, 71 patients: 25 preoperative, 46 postoperative. The preoperative group had more T3-4 disease (96% vs 65%).",
    C("Chelvarajah RC, Huang SH, Su J, et al.", "Outcomes and characteristics of patients receiving pre-operative versus post-operative radiotherapy for sinonasal squamous cell carcinoma", "Oral Oncol 2025;171:107794", "Chelvarajah", 2025, 41275659, "10.1016/j.oraloncology.2025.107794"),
    "Outcomes (preoperative vs postoperative): positive margins 8% vs 50% (p&lt;0.001); 5-year locoregional control 78% vs 64% (p=0.107); OS 76% vs 65% (p=0.912); grade 3-4 late toxicity 18% vs 12% (p=0.394). Pathological complete response in 32% after preoperative RT.",
    "Conclusion: similar oncological outcomes despite higher T categories; a reasonable option for selected patients.",
], read=[P(41275659)], tags=[RETRO, ABS])

MARGIN_META = E("Surgical margins: meta-analysis (Arosio 2025) and NCDB (Torabi 2020)", "margin status and survival", [
    "Arosio: 64 studies, 34,120 patients; margins positive in 33.2% (61.5% in adenoid cystic carcinoma). Positive margins: OS OR 2.61, disease-specific survival OR 5.89, disease-free survival OR 4.40; not significant for adenoid cystic carcinoma and adenocarcinoma. "
    + C("Arosio AD, Coden E, Lambertoni A, et al.", "Surgical margin assessment and prognostic impact in sinonasal cancers: a systematic review and meta-analysis", "Acta Otorhinolaryngol Ital 2025;45(Suppl. 1):S25-S55", "Arosio", 2025, 40400376, "10.14639/0392-100X-suppl.1-45-2025-N1127"),
    "Torabi: NCDB, 2,968 cT1-4a SCC, 27.2% positive margins; HR for death 1.672 (95% CI 1.464-1.908); an endoscopic approach was not linked to positive margins (OR 1.151, 0.903-1.651). "
    + C("Torabi SJ, Spock T, Cardoso B, et al.", "Margins in Sinonasal Squamous Cell Carcinoma: Predictors, Outcomes, and the Endoscopic Approach", "Laryngoscope 2020;130(6):E388-E396", "Torabi", 2020, 31755988, "10.1002/lary.28315"),
], read=[("PubMed abstract (Arosio)", "https://pubmed.ncbi.nlm.nih.gov/40400376/"), ("PubMed abstract (Torabi)", "https://pubmed.ncbi.nlm.nih.gov/31755988/")], tags=[META, ABS])

TIMING = E("Time to postoperative RT (NCDB 2010-2015; Xiao)", "SCC of the nasal cavity and sinuses, open vs endoscopic surgery", [
    "Registry analysis, 168 propensity-matched pairs.",
    C("Xiao R, Joshi RR, Husain Q, et al.", "Timing of surgery and adjuvant radiation therapy for sinonasal malignancies: Effect of surgical approach", "Head Neck 2019;41(10):3551-3563", "Xiao", 2019, 31294897, "10.1002/hed.25873"),
    "Outcomes: RT started after 51.2 days with endoscopic vs 58.4 days with open surgery (p=0.02). Shortest vs longest quartile of time to RT: 3-year OS 76.5% vs 53.3%, adjusted HR 0.50 (p=0.008).",
], read=[P(31294897)], tags=[REG, ABS])

ENDO = E("Endoscopic vs open resection: meta-analyses and NCDB", "sinonasal malignancy; no randomised trial found", [
    "Jiang 2022: 23 studies, 1,373 patients. OS HR 0.84 (95% CI 0.65-1.07, p=0.16) for endoscopic vs open; pooled individual data OS HR 0.568 (0.380-0.849), DFS HR 0.628 (0.424-0.929). "
    + C("Jiang S, Fan R, Zhang H, et al.", "Outcomes of endoscopic and open resection of sinonasal malignancies: a systematic review and meta-analysis", "Braz J Otorhinolaryngol 2022;88(Suppl 5):S19-S31", "Jiang", 2022, 34348855, "10.1016/j.bjorl.2021.06.004"),
    "Rawal 2016: 35 case series, 952 patients treated endoscopically; 5-year survival 72.3% (aggregate modelling) and 83.5% (direct pooling); grade mattered, stage did not. "
    + C("Rawal RB, Farzal Z, Federspiel JJ, et al.", "Endoscopic Resection of Sinonasal Malignancy: A Systematic Review and Meta-analysis", "Otolaryngol Head Neck Surg 2016;155(3):376-386", "Rawal", 2016, 27165676, "10.1177/0194599816646968"),
    "Kilic 2018, NCDB, SCC without metastases, 1,483 patients: 5-year OS 46.0% endoscopic vs 56.5% open (p=0.953); no difference in the matched cohort of 652 (p=0.850). "
    + C("K&#305;l&#305;&ccedil; S, K&#305;l&#305;&ccedil; SS, Baredes S, et al.", "Comparison of endoscopic and open resection of sinonasal squamous cell carcinoma: a propensity score-matched analysis of 652 patients", "Int Forum Allergy Rhinol 2018;8(3):421-434", "Kilic", 2018, 29210531, "10.1002/alr.22040"),
    "Nguyen 2022, de novo SCC, 41 studies: 5-year OS 54.5%; patients with open surgery had more advanced disease and more RT than those with endoscopic surgery, so the comparisons above are open to selection. "
    + C("Nguyen ES, Risbud A, Birkenbeuel JL, et al.", "Prognostic Factors and Outcomes of De Novo Sinonasal Squamous Cell Carcinoma: A Systematic Review and Meta-analysis", "Otolaryngol Head Neck Surg 2022;166(3):434-443", "Nguyen", 2022, 34253092, "10.1177/01945998211021023"),
], read=[("PubMed (Nguyen)", "https://pubmed.ncbi.nlm.nih.gov/34253092/"), ("PubMed (Jiang)", "https://pubmed.ncbi.nlm.nih.gov/34348855/"), ("PubMed (Rawal)", "https://pubmed.ncbi.nlm.nih.gov/27165676/"), ("PubMed (Kilic)", "https://pubmed.ncbi.nlm.nih.gov/29210531/")], tags=[META, ABS])

ORBIT_META = E("Orbital preservation vs removal: meta-analysis (Reyes 2015)", "surgery for paranasal sinus neoplasms", [
    "Four retrospective articles, 443 patients, 5-year survival.",
    C("Reyes C, Mason E, Solares CA, et al.", "To preserve or not to preserve the orbit in paranasal sinus neoplasms: a meta-analysis", "J Neurol Surg B Skull Base 2015;76(2):122-128", "Reyes", 2015, 25844298, "10.1055/s-0034-1390403"),
    "Outcome: total effect size 0.964 (95% CI 0.785-1.142); the interval includes 1, and the authors call the result not robust.",
], read=[P(25844298)], tags=[META, ABS])

ORBIT_SERIES = E("Orbital invasion: largest modern series", "orbit-sparing treatment", [
    "Single centre 2000-2022 (Wang), 1,006 patients treated with RT-based eye-sparing treatment, 430 (42.7%) with orbital invasion: 5-year OS 61.1% with vs 77.9% without invasion; surgery improved OS in grade I/II but not grade III invasion (p=0.14); blindness 6.7% vs 1.9%. "
    + C("Wang J, Wang L, Wang T, et al.", "Eye-sparing treatment for sinonasal tumors invading the orbit in the era of personalized therapy", "Int J Cancer 2025;157(1):151-160", "Wang", 2025, 40077803, "10.1002/ijc.35395"),
    "Varese and Brescia, 163 patients: orbit preserved in 76.6%; 96% of those kept a functional eye; orbital apex invasion had a 5-year OS of 14.6% whatever the treatment. "
    + C("Turri-Zanoni M, Lambertoni A, Margherini S, et al.", "Multidisciplinary treatment algorithm for the management of sinonasal cancers with orbital invasion: A retrospective study", "Head Neck 2019;41(8):2777-2788", "Turri-Zanoni", 2019, 30932253, "10.1002/hed.25759"),
    "Brescia, 123 patients with MRI: orbit-sparing surgery in 61.8%; 5-year orbital dysfunction-free survival 92.8%; MRI accuracy 80% or more for the orbital wall, extraconal fat and muscles, lower for the periorbit and intraconal space. "
    + C("Ferrari M, Migliorati S, Tomasoni M, et al.", "Sinonasal cancer encroaching the orbit: Ablation or preservation?", "Oral Oncol 2021;114:105185", "Ferrari", 2021, 33517131, "10.1016/j.oraloncology.2021.105185"),
], read=[("PubMed (Wang)", "https://pubmed.ncbi.nlm.nih.gov/40077803/"), ("PubMed (Turri-Zanoni)", "https://pubmed.ncbi.nlm.nih.gov/30932253/"), ("PubMed (Ferrari)", "https://pubmed.ncbi.nlm.nih.gov/33517131/")], tags=[RETRO, ABS])

ENT_GALLONI = E("Elective neck treatment: meta-analysis (Galloni 2021)", "irradiation or dissection vs observation, cN0 sinonasal carcinoma", [
    "26 articles, 1,178 clinically N0 patients, 34.6% with elective neck treatment.",
    C("Galloni C, Locatello LG, Bruno C, et al.", "The Role of Elective Neck Treatment in the Management of Sinonasal Carcinomas: A Systematic Review of the Literature and a Meta-Analysis", "Cancers (Basel) 2021;13(8):1842", "Galloni", 2021, 33924359, "10.3390/cancers13081842"),
    "Outcomes: regional recurrence 5.9% vs 15% with observation, OR 0.38 (95% CI 0.25-0.58); 5-year OS overall 52%, effect on survival uncertain.",
    "Meta-analyses for the maxillary sinus and for the nasal cavity are on their own pages: " + wiki(MX, "maxillary sinus") + ", " + wiki(NC, "nasal cavity") + ".",
], read=[P(33924359)], tags=[META, ABS])

NODE_VARESE = E("Nodal recurrence by histology (Varese 1998-2023; Dalfino)", "endoscopic-assisted surgery, all sinonasal malignancies", [
    "Retrospective, 574 patients, 3.1% node positive at diagnosis; median follow-up 62.9 months.",
    C("Dalfino G, Sileo G, Lambertoni A, et al.", "Patterns of lymph node recurrence in sinonasal cancers: risk factors and oncological outcomes", "Eur Arch Otorhinolaryngol 2025;282(12):6297-6306", "Dalfino", 2025, 41136574, "10.1007/s00405-025-09752-8"),
    "Outcomes: nodal recurrence 6.8% overall; neuroendocrine carcinoma 23.5%, undifferentiated carcinoma 18.8%, olfactory neuroblastoma 12.8%. High grade was independently associated (HR 3.109, p=0.003).",
], read=[P(41136574)], tags=[RETRO, ABS])

SNB = E("Sentinel node biopsy in cN0 sinonasal SCC (Doescher)", "multicentre pilot", [
    "Prospective single-arm phase II pilot, 22 patients.",
    C("Doescher J, von Witzleben A, Eberhardt N, et al.", "Sentinel Node Biopsy in the Neck Management of cN0 Sinonasal Squamous Cell Carcinoma: A Multicenter Pilot Trial on Safety and Feasibility", "Ann Surg Oncol 2026;33(12):9981-9988", "Doescher", 2026, 42228262, "10.1245/s10434-026-19896-4"),
    "Outcomes: a sentinel node was found in every patient, mostly level Ib and IIa; occult metastasis in 2 patients (9.1%). The authors ask for confirmatory randomised trials.",
], read=[P(42228262)], tags=[SA2, ABS])

# ============================================================== guidelines (Overview)

ESMO = G("after:Treatment_Overview", "Sinonasal malignancy: ESMO-EURACAN 2025", [
    ("Postoperative RT:", "Recommended for resected pT3-T4 tumours, positive margins, perineural involvement, positive nodes, or high-grade or poorly differentiated tumours."
     + refs(GR("NCDB 2017", "A comprehensive comparative analysis of treatment modalities for sinonasal malignancies", "Robin", 2017, pmid=28369832)), "[IV, A]"),
    ("pT1 and pT2:", "RT is not recommended for low-grade pT1 tumours limited to the infrastructure with clear margins and no other risk factor [IV, E]. It may be indicated in pT2, and leaving it out may be discussed.", "[V, C]"),
    ("Definitive RT:", "With or without systemic therapy, can be recommended for unresectable tumours.", "[IV, B]"),
    ("IMRT:", "Standard of care, definitive and postoperative."
     + refs(GR("Ghent 2012", "IMRT for sinonasal tumors minimizes severe late ocular toxicity and preserves disease control and survival", "Duprez", 2012, pmid=22027259), GR("Leuven 2010", "Intensity-modulated radiotherapy for sinonasal cancer: improved outcome compared to conventional radiotherapy", "Dirix", 2010, pmid=20338694)), "[IV, A]"),
    ("Protons:", "Intensity-modulated proton therapy can be proposed, definitive or postoperative, when dose distribution and expected toxicity are better than with IMRT."
     + refs(GR("Patel 2014", "Charged particle therapy versus photon therapy for paranasal sinus and nasal cavity malignant diseases: a systematic review and meta-analysis", "Patel", 2014, pmid=24980873)), "[II, B]"),
    ("Carbon ions:", "Can be proposed for unresected radioresistant histologies.", "[II, B]"),
    ("Planning:", "Adapt the plan to anatomical change during treatment. After endoscopic surgery, set volumes and organs at risk in a multidisciplinary review.", "[IV, B]"),
    ("Reirradiation:", "May be considered for recurrence that cannot be operated.", "[IV, B]"),
    ("Neck:", "The text calls elective treatment of the cN0 neck controversial and gives no recommendation for elective irradiation. Neck surgery is not widely recommended in cN0 disease.", "[IV, D]"),
    ("Neoadjuvant chemotherapy:", "Should be considered in high-grade or poorly differentiated tumours (SCC, undifferentiated, neuroendocrine, NUT, SWI/SNF-deficient carcinoma, Hyams III-IV olfactory neuroblastoma) [III, A]. Local treatment then follows the response: definitive chemoradiotherapy after a partial or complete response, surgery or chemoradiotherapy after stable or progressive disease.", "[III, B]"),
    ("Postoperative chemoradiotherapy:", "Platinum-based, may be considered in high-grade or poorly differentiated tumours.", "[IV, C]"),
    ("Surgery:", "Only when complete resection seems feasible: early stage [III, A], later stage [III, B]. Partial or subtotal resection should be avoided [IV, D]. Orbital apex, cavernous sinus, optic chiasm, carotid encasement or massive brain invasion count as unresectable.", "[IV, A]"),
    ("Setting and follow-up:", "Multidisciplinary care in high-volume centres [IV, A]. MRI every 6 months may be considered for the first 3 years in T2-T4 tumours.", "[V, B]"),
], "Resteghini C, Baujat B, Bossi P, et al. Sinonasal malignancy: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up. ESMO Open 2025;10(2):104121."
   + sp(PL("Sinonasal malignancy: ESMO-EURACAN Clinical Practice Guideline for diagnosis, treatment and follow-up", "Resteghini", 2025, pmid=39986703, doi="10.1016/j.esmoop.2024.104121"))
   + '. Read at: ' + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11889493/", "PMC full text") + ". The guideline page gives no RT doses. Mucosal melanoma and sarcoma are outside its scope.")

REFCOR = G("after:Treatment_Overview", "Sinonasal cancer: REFCOR (France) 2026", [
    ("Technique:", "Postoperative RT by IMRT or VMAT is the standard; protons may be considered to spare organs at risk.", "Strong agreement (IMRT)"),
    ("Squamous cell carcinoma:", "Resection with clear margins, then adjuvant RT. For T1 with clear margins, discuss surgery alone. RT or chemotherapy alone is not recommended for operable disease.", "Relative agreement"),
    ("SCC, cN0 neck:", "Prophylactic RT to at least levels Ib and II and the retropharyngeal nodes."
     + refs(GR("Galloni 2021", "The Role of Elective Neck Treatment in the Management of Sinonasal Carcinomas: A Systematic Review of the Literature and a Meta-Analysis", "Galloni", 2021, pmid=33924359)), "Relative agreement"),
    ("SCC, induction chemotherapy:", "Not recommended routinely before surgery; with orbital extension, discuss induction chemotherapy followed by chemoradiotherapy.", "Disagreement within the panel"),
    ("Undifferentiated carcinoma:", "T1-T2: surgery then chemoradiotherapy (strong agreement). T3-T4: propose induction chemotherapy, then chemoradiotherapy if the response is good, or surgery and chemoradiotherapy if not. Prophylactic RT to the cN0 neck.", "Relative agreement"),
    ("Adenoid cystic carcinoma:", "Adjuvant RT above 60 Gy; RT alone, possibly with particles, if inoperable; no routine treatment of the cN0 neck; no concurrent adjuvant chemotherapy.", "Relative agreement"),
    ("Adenocarcinoma:", "See the " + wiki(ET, "ethmoid page") + ".", ""),
], "Hassan CH, et al. (general part)" + sp(PL("REFCOR guidelines for sinus and nasal cavity cancer", "Hassan", 2026, pmid=41720745, doi="10.1016/j.anorl.2026.02.002"))
   + "; V&eacute;rillaud B, et al. (SCC)" + sp(PL("Sinonasal squamous cell carcinoma: REFCOR guidelines for diagnosis, treatment and follow-up", "Verillaud", 2026, pmid=42409684, doi="10.1016/j.anorl.2026.06.001"))
   + "; Thariat J, et al. (radiotherapy)" + sp(PL("REFCOR good practice guidelines for radiotherapy in sinonasal carcinomas and mucosal melanomas", "Thariat", 2026, pmid=41735111, doi="10.1016/j.anorl.2026.02.003"))
   + ". All Eur Ann Otorhinolaryngol Head Neck Dis 2026;143. Read at: PubMed abstracts and the " + a("https://www.sforl.org/wp-content/uploads/2022/01/Recommandations-REFCOR-Kc-sinus-2022-texte-definitif.pdf", "French full text of 2022 (SFORL)") + ", from which the undifferentiated and adenoid cystic lines come.")

OTHERS = G("after:Treatment_Overview", "Sinonasal cancer: other guidance 2020-2025", [
    ("American Radium Society 2025:", "Systematic review (39 studies) with a modified Delphi. Strong consensus for primary surgery in early disease, for the approaches to locally advanced disease with minimal periorbital fat invasion, and for induction chemotherapy with response-directed local treatment. Weaker consensus on nodal treatment and on adjuvant protons.", "Abstract only"),
    ("DAHANCA (Denmark) 2020, doses:", "Definitive RT 66-68 Gy in 33-34 fractions, 6 fractions a week for SCC, 5 for other histologies; 76 Gy in 56 fractions can be considered for bulky disease. Postoperative 66 Gy in 33 fractions after incomplete and 60 Gy in 30 fractions after complete resection.", "D for dose, B for fractionation"),
    ("International consensus (ICSNT) 2024:", "Evidence reviews on 48 topics, benign and malignant.", "Not read in full"),
], "ARS: Witek ME, Ward MC, Bakst R, et al. Head Neck 2025;47(8):2073-2091." + sp(PL("Paranasal Sinus and Nasal Cavity Cancers: Systematic Review and Executive Summary of the American Radium Society Appropriate Use Criteria", "Witek", 2025, pmid=40344605, doi="10.1002/hed.28177"))
   + ". DAHANCA: " + a("https://www.sundhed.dk/assets-cms/media/z1ipvfgb/dahanca_sinonasal-v11_admgodk141020.pdf", "sinonasal guideline v1.1, October 2020 (Danish)")
   + ". ICSNT: Kuan EC, Wang EW, Adappa ND, et al. Int Forum Allergy Rhinol 2024;14(2):149-608." + sp(PL("International Consensus Statement on Allergy and Rhinology: Sinonasal Tumors", "Kuan", 2024, pmid=37658764, doi="10.1002/alr.23262"))
   + ".")

UK24 = G("after:Treatment_Overview", "Sinonasal cancer: UK National Multidisciplinary Guidelines 2024 (6th edition, chapter 23)", [
    ("Approach:", "Most operable tumours have primary surgery with postoperative RT or chemoradiotherapy, in high-volume centres.", "(G)"),
    ("Postoperative dose:", "60-66 Gy in 30-33 fractions of 2 Gy, or equivalent. High-dose volume: tumour before surgery (and before chemotherapy) plus 1 cm; lower-dose volume: surgical bed and the ipsilateral compartment of the involved sinuses.", "text, no grade"),
    ("Definitive RT:", "Can be considered, with or without chemotherapy, for inoperable disease or when surgery is declined: 70 Gy in 35 fractions of 2 Gy, or equivalent. High-dose volume: gross tumour plus 0.5 cm; lower-dose volume: plus 1 cm and the ipsilateral compartment.", "text, no grade"),
    ("Technique:", "IMRT is the standard of care; the text notes that non-comparative data suggest better survival and late toxicity with protons.", "text, no grade"),
    ("Concurrent chemotherapy:", "Indications are extrapolated from head and neck squamous cancer in general. The text names cisplatin after surgery with margins below 1 mm or extracapsular extension.", "(G)"),
    ("Undifferentiated carcinoma:", "Induction chemotherapy should be considered; after a good response RT without surgery is described.", "(G)"),
    ("cN0 neck:", "Elective treatment, generally bilateral, by irradiation or dissection for T3-T4 squamous cancer and undifferentiated carcinoma (R); to be considered in other high-grade tumours (G)."
     + refs(GR("Galloni 2021", "The Role of Elective Neck Treatment in the Management of Sinonasal Carcinomas: A Systematic Review of the Literature and a Meta-Analysis", "Galloni", 2021, pmid=33924359)), "(R), (G)"),
    ("Nasal vestibule, T1 (Wang):", "Single-modality treatment, RT or surgery.", "(R)"),
], "Homer JJ, Winter SC, Abbey EC, et al. J Laryngol Otol 2024;138(S1):S1-S224." + sp(PL("Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition", "Homer", 2024, pmid=38482835, doi="10.1017/S0022215123001615")) + " Read at: " + a("https://www.cambridge.org/core/journals/journal-of-laryngology-and-otology/article/head-and-neck-cancer-united-kingdom-national-multidisciplinary-guidelines-sixth-edition/81BBBF470F5F55A75935F78A88B15422", "Cambridge Core full text") + ". (R) is an evidence-based recommendation, equivalent to offer; (G) a good practice point, equivalent to consider. The supporting paper was chosen by NeoRO.")

# ============================================================== photon series, technique, toxicity (Overview)

DIRIX = E("Leuven (Belgium; Dirix)", "postoperative IMRT vs earlier 3D conformal RT", [
    "Retrospective comparison: 40 patients with IMRT 2003-2008 (60 or 66 Gy), 41 with 3D conformal RT 1992-2002 to the same doses. Median follow-up 30 months.",
    C("Dirix P, Vanstraelen B, Jorissen M, et al.", "Intensity-modulated radiotherapy for sinonasal cancer: improved outcome compared to conventional radiotherapy", "Int J Radiat Oncol Biol Phys 2010;78(4):998-1004", "Dirix", 2010, 20338694, "10.1016/j.ijrobp.2009.09.067"),
    "Outcomes: DFS 72% with IMRT vs 60% (p=0.02); 2-year local control 76% and OS 89% with IMRT. No grade 3-4 toxicity with IMRT; less skin toxicity, mucositis, xerostomia and dry eye.",
], read=[P(20338694)], tags=[RETRO, ABS])

GHENT12 = E("Ghent 1998-2009 (Belgium; Duprez)", "third report of the Ghent IMRT series, late ocular toxicity", [
    "Retrospective, 130 patients (82 adenocarcinoma, 23 SCC), 70 Gy in 117 and 60-66 Gy in 13, at 2 Gy; 101 postoperative. Median follow-up 52 months. Follows the 2005 and 2009 reports listed above.",
    C("Duprez F, Madani I, Morb&eacute;e L, et al.", "IMRT for sinonasal tumors minimizes severe late ocular toxicity and preserves disease control and survival", "Int J Radiat Oncol Biol Phys 2012;83(1):252-259", "Duprez", 2012, 22027259, "10.1016/j.ijrobp.2011.06.1977"),
    "Outcomes: 5-year local control 59%, OS 52%; worse with cribriform plate invasion and without surgery.",
    "Toxicity in 86 patients assessed: no radiation-induced blindness, 1 grade 3 visual impairment, 10 grade 3 tearing, no severe dry eye; brain necrosis in 6, osteoradionecrosis in 1.",
], read=[P(22027259)], tags=[RETRO, ABS])

TATA = E("Tata Memorial 2007-2019 (India; Laskar)", "IMRT, definitive or adjuvant, all histologies", [
    "Retrospective, 214 patients, about three quarters adjuvant. Median follow-up 43.5 months.",
    C("Laskar SG, Pai P, Sinha S, et al.", "Intensity-modulated radiation therapy for nasal cavity and paranasal sinus tumors: Experience from a single institute", "Head Neck 2021;43(7):2045-2057", "Laskar", 2021, 33687114, "10.1002/hed.26669"),
    "Outcomes: 5-year local control 66.9%, event-free survival 59%, OS 73.9%; worse without surgery. Late grade 3-4 ocular toxicity in 4 patients.",
], read=[P(33687114)], tags=[RETRO, ABS])

HDB_IMRT = E("Heidelberg 1999-2009 (Germany; Askoxylakis)", "IMRT, primary or recurrent disease", [
    "Retrospective, 122 patients (47 adenoid cystic, 26 SCC), 99 postoperative, median 64 Gy at 1.8-2 Gy. Median follow-up 36 months.",
    C("Askoxylakis V, Hegenbarth P, Timke C, et al.", "Intensity modulated radiation therapy (IMRT) for sinonasal tumors: a single center long-term clinical analysis", "Radiat Oncol 2016;11:17", "Askoxylakis", 2016, 26847089, "10.1186/s13014-016-0595-9"),
    "Outcomes: 5-year OS 54%, PFS 47%, local recurrence-free survival 51%.",
], read=[P(26847089)], tags=[RETRO, ABS])

DAHANCA_CTV = G("after:Treatment_Technique", "Target volumes: DAHANCA radiotherapy guideline, December 2025", [
    ("Definitive RT, primary:", "CTV1 = GTV plus 5 mm. CTV2 = GTV plus 10 mm and the whole involved sinus or sinuses or the ipsilateral nasal cavity.", ""),
    ("Postoperative RT, when:", "pT3-pT4 even after R0 resection, R1 or R2 resection, and whenever margins are uncertain; can be considered in pT2.", ""),
    ("Postoperative volumes:", "R1/R2 areas plus 5 mm (CTV1), plus a further 5 mm and the whole involved region (CTV2). After R0: preoperative GTV plus at least 10 mm and the whole involved sinus or nasal cavity.", ""),
    ("cN0 neck:", "Elective RT only if skin, oral cavity or pharynx is involved: levels Ib and II, III optional; with nasopharyngeal invasion add IV, V, VIIa and VIIb. It can be considered in T3-T4, above all SCC of the maxillary sinus."
     + refs(GR("Abu-Ghanem 2015", "Elective neck irradiation versus observation in squamous cell carcinoma of the maxillary sinus with N0 neck: A meta-analysis and review of the literature", "Abu-Ghanem", 2015, pmid=24913744)), ""),
    ("Node-positive neck:", "Extend elective levels at least 2 cm above and below the involved node. pN1 without extranodal extension: no elective RT after neck dissection. pN2-pN3: postoperative RT.", ""),
    ("Optic structures (general table):", "Chiasm and optic nerves Dmax 54 Gy or less, planning risk volume 60 Gy or less.", ""),
], "Read at: " + a("https://www.sundhed.dk/assets-cms/media/e2pkmgwm/dahanca-radiotherapy-guidline-v20_admgodk_121225.pdf", "DAHANCA radiotherapy guidelines, approved 12 December 2025") + ", pages 21 and 49-50. No sinonasal dose is given there; the 2020 sinonasal guideline has them (see Treatment overview).")

ATLAS = E("Other delineation guidance", "postoperative CTV and atlas", [
    "European Delphi atlas 2025: 25 experts agreed on 53 of 63 sinonasal structures for planning CT after endoscopic surgery, so that the tumour attachment can be mapped. "
    + C("Carsuzaa F, Favier V, Seguin L, et al.", "Consensus for a postoperative atlas of sinonasal substructures from a modified Delphi study to guide radiotherapy in sinonasal malignancies", "Radiother Oncol 2025;206:110784", "Carsuzaa", 2025, 39986542, "10.1016/j.radonc.2025.110784"),
    "French proposal 2024 for the postoperative primary CTV in maxillary sinus and nasal cavity cancer, by fusion with preoperative imaging and combined geometric and anatomical rules (text in French, not read). "
    + C("Guillemin F, Blanchard P, Boisselier P, et al.", "Proposal for the delineation of postoperative primary clinical target volumes in maxillary sinus and nasal cavity cancers", "Cancer Radiother 2024;28(2):218-227", "Guillemin", 2024, 38599940, "10.1016/j.canrad.2023.12.001"),
    "French Society of Radiation Oncology update 2025 on indications, doses and volumes (subscription, not read). "
    + C("Larnaudie A, Carsuzaa F, Delaby N, et al.", "Radiotherapy of sinonasal cancers: 2025 update", "Cancer Radiother 2025;29(7-8):104728", "Larnaudie", 2025, 41273884, "10.1016/j.canrad.2025.104728"),
], read=[("PubMed (Carsuzaa)", "https://pubmed.ncbi.nlm.nih.gov/39986542/"), ("PubMed (Guillemin)", "https://pubmed.ncbi.nlm.nih.gov/38599940/"), ("PubMed (Larnaudie)", "https://pubmed.ncbi.nlm.nih.gov/41273884/")], tags=["Consensus", ABS])

SINOCART = E("SinocaRT (France; NCT05943119)", "dose painting guided by the surgical map vs standard IMRT delineation, after multi-block endoscopic surgery", [
    "Randomised multicentre phase II, 52 patients planned, stratified by photons or protons; RT starts 4-8 weeks after surgery. Primary endpoint: freedom from severe radiation toxicity (nasal mucosa, eyes, hearing, endocrine, brain) within 3 months.",
    C("Thariat J, Clarisse B, Carsuzaa F, et al.", "Dose-painting after multi-block endoscopic endonasal surgery in sinonasal tumours: protocol for the SinocaRT randomised phase II trial", "BMJ Open 2026;16(8):e113543", "Thariat", 2026, 42637259, "10.1136/bmjopen-2025-113543"),
    "Status: protocol only, no results. The only randomised radiotherapy trial in sinonasal carcinoma after surgery that was found.",
], read=[P(42637259)], tags=[RP2, "No results yet"])

LATE_TOX = E("Late toxicity after IMRT (Denmark; Sharma)", "cross-sectional examination of vision, brain, pituitary and nose", [
    "27 patients treated 2008-2016.",
    C("Sharma MB, Jensen K, Urbak SF, et al.", "A multidimensional cohort study of late toxicity after intensity modulated radiotherapy for sinonasal cancer", "Radiother Oncol 2020;151:58-65", "Sharma", 2020, 32697945, "10.1016/j.radonc.2020.07.029"),
    "Outcomes: radiation-related ocular toxicity 19%, hypopituitarism 22%, impaired smell 63%, impaired cognition 63%, structural brain change 11%. Loss of visual acuity rose with optic nerve dose (grade 2 OR 1.12, grade 3 OR 1.14) and with constraint violations (OR 21 and 41).",
    "The findings changed follow-up examinations in Denmark.",
], read=[P(32697945)], tags=["Cohort study", ABS])

TOX_OTHER = E("Brain necrosis, lacrimal gland and treatment morbidity", "retrospective series", [
    "Cerebral necrosis on MRI in 8 of 46 irradiated patients (17.4%); 50% after reirradiation vs 10.5%, and only with skull base involvement. "
    + C("Wu EL, Patel A, McGunigal MC, et al.", "Characterization of cerebral radiation necrosis following the treatment of sinonasal malignancies", "Laryngoscope Investig Otolaryngol 2024;9(2):e1200", "Wu", 2024, 38525116, "10.1002/lio2.1200"),
    "Ocular toxicity and lacrimal dose, 40 patients, median 66.0 Gy: late grade 3 or higher 19%; maximum dose and V20 of the ipsilateral lacrimal gland were the best predictors. "
    + C("Batth SS, Sreeraman R, Dienes E, et al.", "Clinical-dosimetric relationship between lacrimal gland dose and ocular toxicity after intensity-modulated radiotherapy for sinonasal tumours", "Br J Radiol 2013;86(1032):20130459", "Batth", 2013, 24167183, "10.1259/bjr.20130459"),
    "MUSES, 940 patients with endoscopic surgery and (chemo)radiotherapy as needed: complications in 19.9%, cerebrospinal fluid leak 3.5%, radionecrosis 2.0%, treatment-related death 0.4%. "
    + C("Bertazzoni G, Vinciguerra A, Camous D, et al.", "Morbidity of multimodal treatments including endoscopic surgery for sinonasal malignancies: Results of an international collaborative study on 940 patients (MUSES)", "Head Neck 2025;47(1):371-385", "Bertazzoni", 2025, 39166378, "10.1002/hed.27916"),
], read=[("PubMed (Wu)", "https://pubmed.ncbi.nlm.nih.gov/38525116/"), ("PubMed (Batth)", "https://pubmed.ncbi.nlm.nih.gov/24167183/"), ("PubMed (Bertazzoni)", "https://pubmed.ncbi.nlm.nih.gov/39166378/")], tags=[RETRO, ABS])

RERT = E("Reirradiation (Japan; Yamazaki)", "nasal cavity or paranasal sinus tumours, multicentre", [
    "Retrospective, 78 patients; median follow-up 10.7 months.",
    C("Yamazaki H, Suzuki G, Aibe N, et al.", "Reirradiation for Nasal Cavity or Paranasal Sinus Tumor-A Multi-Institutional Study", "Cancers (Basel) 2021;13(24):6315", "Yamazaki", 2021, 34944935, "10.3390/cancers13246315"),
    "Outcomes: 2-year local control 43%, OS 44%, median survival 20 months. Grade 3 or higher toxicity 22%, one grade 5; tumours next to the optic pathway carried the risk of severe visual toxicity.",
], read=[P(34944935)], tags=[RETRO, ABS])

# ============================================================== protons and carbon ions (Overview)

PATEL = E("Meta-analysis: charged particles vs photons (Patel 2014)", "nasal cavity and paranasal sinus malignancies", [
    "43 cohorts from 41 non-comparative observational studies; median follow-up 38 months (particles) and 40 months (photons). Indirect comparison of pooled event rates.",
    C("Patel SH, Wang Z, Wong WW, et al.", "Charged particle therapy versus photon therapy for paranasal sinus and nasal cavity malignant diseases: a systematic review and meta-analysis", "Lancet Oncol 2014;15(9):1027-1038", "Patel", 2014, 24980873, "10.1016/S1470-2045(14)70268-2"),
    ("Relative risk for particles vs photons (above 1 favours particles):", [
        "5-year OS 1.51 (95% CI 1.14-1.99, p=0.0038); 5-year DFS 1.93 (1.36-2.75, p=0.0003); 5-year locoregional control 1.06 (0.68-1.67, p=0.79).",
        "Longest follow-up: OS 1.27 (1.01-1.59), DFS 1.51 (1.00-2.30), locoregional control 1.18 (1.01-1.37).",
        "Protons vs IMRT: 5-year DFS 1.44 (1.01-2.05, p=0.045); locoregional control at longest follow-up 1.26 (1.05-1.51, p=0.011).",
    ]),
    "Conclusion: particles could be associated with better outcomes; no randomised or directly comparative data were available.",
], read=[P(24980873)], tags=[META, ABS])

ZHANG = E("Meta-analysis: carbon ions, protons and IMRT (Zhang 2020)", "sinonasal malignancies", [
    "44 observational studies, 2,282 patients (911 carbon ions, 599 protons, 772 IMRT); indirect comparison.",
    C("Zhang W, Hu W, Hu J, et al.", "Carbon ion radiation therapy for sinonasal malignancies: Promising results from 2282 cases from the real world", "Cancer Sci 2020;111(12):4465-4479", "Zhang", 2020, 32936975, "10.1111/cas.14650"),
    "Pooled 3-year OS: carbon ions 75.1%, protons 66.2%, IMRT 63.8%; local control 80.2%, 72.9%, 67.8%. Carbon ions differed significantly from both others; protons and IMRT did not differ from each other.",
    "Conclusion: the authors ask for a randomised trial.",
], read=[P(32936975)], tags=[META, ABS])

HITSNT = E("HIT-SNT (Germany; Heidelberg)", "IMRT with a carbon-ion boost, incompletely resected or inoperable adenocarcinoma or SCC", [
    "Prospective single-arm phase II, 35 patients 2011-2019; IMRT 50 Gy plus carbon ions 24 Gy (RBE), 74 Gy in all.",
    C("Weusthof K, Held T, Lang K, et al.", "Combined Photon and Carbon Ion Radiation Therapy for Sinonasal Malignancies: Results of the HIT-SNT Prospective Phase 2 Trial", "Int J Radiat Oncol Biol Phys 2024;118(5):1563-1574", "Weusthof", 2024, 37866761, "10.1016/j.ijrobp.2023.09.037"),
    "Outcomes at 2 years: OS 79.4%, local progression-free survival 61.8%, PFS 61.8%.",
    "Toxicity: acute grade 3 mucositis 12%; among 15 patients followed for 2 years no late grade 3 toxicity and no loss of vision or hearing.",
], read=[P(37866761)], tags=[SA2, ABS])

HDB_SCC = E("Heidelberg SCC series 2011-2019 (Bauer)", "IMRT with a carbon-ion boost, and management of the cN0 neck", [
    "Retrospective, 43 patients with sinonasal SCC, 83.7% T3-4, 93.0% cN0; mostly 24 Gy (RBE) in 8 fractions of carbon ions, then 50 Gy IMRT in 25 fractions.",
    C("Bauer L, Weusthof K, Regnery S, et al.", "Intensity-modulated radiotherapy with carbon ion boost for high-risk sinonasal squamous cell carcinoma: clinical outcomes and the management of the node-negative neck", "Clin Transl Radiat Oncol 2026;56:101064", "Bauer", 2026, 41281630, "10.1016/j.ctro.2025.101064"),
    "Outcomes: 24-month OS 89.3%, local progression-free survival 79.0%; 7 of 11 recurrences were local; late grade 3 toxicity 4.7%. 22 different neck strategies had been used.",
], read=[P(41281630)], tags=[RETRO, ABS])

JCROS = E("J-CROS 1402 HN (Japan; Koto)", "definitive carbon-ion RT, sinonasal malignancies", [
    "Multicentre retrospective, 458 patients 2003-2014 (48% mucosal melanoma, 27% adenoid cystic, 7% SCC); 66% T4. Median follow-up 25.2 months.",
    C("Koto M, Demizu Y, Saitoh JI, et al.", "Definitive Carbon-Ion Radiation Therapy for Locally Advanced Sinonasal Malignant Tumors: Subgroup Analysis of a Multicenter Study by the Japan Carbon-Ion Radiation Oncology Study Group (J-CROS)", "Int J Radiat Oncol Biol Phys 2018;102(2):353-361", "Koto", 2018, 30191869, "10.1016/j.ijrobp.2018.05.074"),
    "Outcomes at 2 years: OS 79.6%, local control 84.1%. OS by histology: adenoid cystic carcinoma 96.8%, adenocarcinoma 89.7%, SCC 70.0%, melanoma 68.0%.",
    "Toxicity: late grade 3-4 in 17%, mostly visual impairment.",
], read=[P(30191869)], tags=[RETRO, ABS])

MDA_PROTON = E("MD Anderson 2011-2019 (Pasalic)", "proton therapy, patient-reported outcomes", [
    "Prospective cohort, 64 patients, primary endpoint toxicity; median follow-up 33 months.",
    C("Pasalic D, Ludmir EB, Allen PK, et al.", "Patient-reported outcomes, physician-reported toxicities, and treatment outcomes in a modern cohort of patients with sinonasal cancer treated using proton beam therapy", "Radiother Oncol 2020;148:258-266", "Pasalic", 2020, 32417351, "10.1016/j.radonc.2020.05.007"),
    "Outcomes at 3 years: local control 88%, DFS 76%, OS 82%. No late grade 3-4 neurological toxicity. Patient-reported scores worsened during and shortly after RT and showed no lasting change.",
], read=[P(32417351)], tags=["Prospective cohort", ABS])

UF_PROTON = E("University of Florida (Dagan)", "proton therapy, primary or adjuvant", [
    "Retrospective, 143 patients, 90% T3-4; median 73.6 Gy (RBE), mostly 1.2 Gy (RBE) twice daily, with concurrent chemotherapy in 70%. Median follow-up 3.4 years.",
    C("Dagan R, Uezono H, Bryant C, et al.", "Long-term Outcomes from Proton Therapy for Sinonasal Cancers", "Int J Part Ther 2021;8(1):200-212", "Dagan", 2021, 34285947, "10.14338/IJPT-20-00068.1"),
    "Outcomes at 5 years: local control 80%, neck control 96%, DFS 62%, OS 59%. Local control 87% after gross total resection, 62.9% after subtotal resection, 55% after biopsy only (p&lt;0.001).",
    "Toxicity: late grade 3 or higher 22%, with brain necrosis 6% and vision loss 3.5%.",
], read=[P(34285947)], tags=[RETRO, ABS])

MGH_SCC = E("Massachusetts General 1991-2008 (Russo)", "proton therapy, stage III-IV sinonasal SCC", [
    "Retrospective, 54 patients, median 72.8 Gy (RBE); 69% resected, 74% elective nodal RT. Median follow-up of survivors 82 months.",
    C("Russo AL, Adams JA, Weyman EA, et al.", "Long-Term Outcomes After Proton Beam Therapy for Sinonasal Squamous Cell Carcinoma", "Int J Radiat Oncol Biol Phys 2016;95(1):368-376", "Russo", 2016, 27084654, "10.1016/j.ijrobp.2016.02.042"),
    "Outcomes: 5-year local control 80%, OS 47%. Current smokers had 5-year locoregional control of 23% vs 83%. Nine grade 3 and six grade 4 toxicities.",
], read=[P(27084654)], tags=[RETRO, ABS])

MSK_PROTON = E("Memorial Sloan Kettering 2013-2022 (Cao)", "proton therapy, newly diagnosed paranasal sinus cancer", [
    "Retrospective, 88 patients, 73 with intensity-modulated protons; median follow-up 57.3 months.",
    C("Cao C, Treechairusame T, Riaz N, et al.", "Proton Therapy for Paranasal Sinus Cancer: Clinical Outcomes and Patterns of Failure", "Head Neck 2026;48(3):774-781", "Cao", 2026, 41116339, "10.1002/hed.70078"),
    "Outcomes at 5 years: locoregional failure 25% (95% CI 16-35), OS 79.4% (70.2-89.8). Of 21 local failures 14 were in field, 4 marginal and 3 outside.",
    "Toxicity: less acute grade 3 dermatitis (4.1% vs 20.0%) and late nasal congestion (5.6% vs 33.3%) with intensity-modulated than with 3D conformal protons.",
], read=[P(41116339)], tags=[RETRO, ABS])

PCG = E("Proton Collaborative Group registry 2010-2016 (USA; Yu) and Hyogo 2001-2012 (Japan; Toyomasu)", "multicentre protons; particles alone in SCC", [
    "Yu: 42 patients without earlier RT, median 58.5 Gy (RBE), 3-year freedom from locoregional recurrence 92.9%; 27 reirradiated, 33.8%. No vision loss or symptomatic brain necrosis. "
    + C("Yu NY, Gamez ME, Hartsell WF, et al.", "A Multi-Institutional Experience of Proton Beam Therapy for Sinonasal Tumors", "Adv Radiat Oncol 2019;4(4):689-698", "Yu", 2019, 31673662, "10.1016/j.adro.2019.07.008"),
    "Toyomasu: 59 patients with SCC, protons or carbon ions without surgery or chemotherapy, often 65.0 Gy (RBE) in 26 fractions: 5-year local control 50.4%, OS 41.6%; late grade 3 or higher toxicity 22%. "
    + C("Toyomasu Y, Demizu Y, Matsuo Y, et al.", "Outcomes of Patients With Sinonasal Squamous Cell Carcinoma Treated With Particle Therapy Using Protons or Carbon Ions", "Int J Radiat Oncol Biol Phys 2018;101(5):1096-1103", "Toyomasu", 2018, 29859787, "10.1016/j.ijrobp.2018.04.041"),
], read=[("PubMed (Yu)", "https://pubmed.ncbi.nlm.nih.gov/31673662/"), ("PubMed (Toyomasu)", "https://pubmed.ncbi.nlm.nih.gov/29859787/")], tags=[RETRO, ABS])

# ============================================================== histology (Overview)

SNUC_AMIT = E("Undifferentiated carcinoma: response to induction chemotherapy (MD Anderson; Amit)", "chemoradiotherapy vs surgery after induction", [
    "Retrospective, 95 previously untreated patients 2001-2018, all given induction chemotherapy.",
    C("Amit M, Abdelmeguid AS, Watcherporn T, et al.", "Induction Chemotherapy Response as a Guide for Treatment Optimization in Sinonasal Undifferentiated Carcinoma", "J Clin Oncol 2019;37(6):504-512", "Amit", 2019, 30615549, "10.1200/JCO.18.00353"),
    ("5-year disease-specific survival (all 59%):", [
        "Partial or complete response: chemoradiotherapy 81% (95% CI 69-88) vs surgery then RT or chemoradiotherapy 54% (44-61), p=0.001.",
        "No response: chemoradiotherapy 0% (0-4) vs surgery then RT or chemoradiotherapy 39% (30-46).",
    ]),
    "Conclusion: responders did better with chemoradiotherapy, non-responders with surgery when feasible. Not randomised.",
], read=[P(30615549)], tags=[RETRO, ABS])

SNUC_META = E("Undifferentiated and neuroendocrine carcinoma: meta-analyses", "treatment modality and the neck", [
    "Morand 2017, 390 patients with undifferentiated carcinoma: one modality worse than two (adjusted HR 2.97, 95% CI 1.41-6.27); three not better than two (1.06, 0.59-1.92). "
    + C("Morand GB, Anderegg N, Vital D, et al.", "Outcome by treatment modality in sinonasal undifferentiated carcinoma (SNUC): A case-series, systematic review and meta-analysis", "Oral Oncol 2017;75:28-34", "Morand", 2017, 29224819, "10.1016/j.oraloncology.2017.10.008"),
    "See 2024, 208 patients, 17 studies: no regimen superior and no gain from three modalities; cumulative survival 30% at 95 months. "
    + C("See ASY, Chu C, Lim ICZY, et al.", "Meta-analysis of multi-modality therapies in sinonasal undifferentiated carcinoma-A timely update", "Clin Otolaryngol 2024;49(1):29-40", "See", 2024, 37859617, "10.1111/coa.14100"),
    "van der Laan 2016, 701 cases: 5-year disease-specific survival 70.2% for well or moderately differentiated neuroendocrine, 35.9% undifferentiated, 46.1% small cell carcinoma; in undifferentiated carcinoma surgery with RT 54.7% vs surgery alone 15.7% (p=0.027), RT alone 17.9%. "
    + C("van der Laan TP, Iepsma R, Witjes MJ, et al.", "Meta-analysis of 701 published cases of sinonasal neuroendocrine carcinoma: The importance of differentiation grade in determining treatment strategy", "Oral Oncol 2016;63:1-9", "van der Laan", 2016, 27938993, "10.1016/j.oraloncology.2016.10.002"),
    "Faisal 2020, 12 studies, 255 patients with undifferentiated carcinoma: regional relapse 3.7% with elective neck treatment vs 26.4% without, OR 0.20 (0.08-0.49, p=0.0004). "
    + C("Faisal M, Seemann R, Lill C, et al.", "Elective neck treatment in sinonasal undifferentiated carcinoma: Systematic review and meta-analysis", "Head Neck 2020;42(5):1057-1066", "Faisal", 2020, 31922316, "10.1002/hed.26077"),
], read=[("PubMed (Morand)", "https://pubmed.ncbi.nlm.nih.gov/29224819/"), ("PubMed (See)", "https://pubmed.ncbi.nlm.nih.gov/37859617/"), ("PubMed (van der Laan)", "https://pubmed.ncbi.nlm.nih.gov/27938993/"), ("PubMed (Faisal)", "https://pubmed.ncbi.nlm.nih.gov/31922316/")], tags=[META, ABS])

ACC = E("Adenoid cystic carcinoma: meta-analysis (Mauthe 2023) and elective neck RT (Wang 2022)", "survival; the cN0 neck", [
    "Mauthe: 17 studies, 2,259 patients: OS 68% at 5 and 40% at 10 years, 5-year DFS 47.2%; 3.4% node positive. "
    + C("Mauthe T, Holzmann D, Soyka MB, et al.", "Overall and disease-specific survival of sinonasal adenoid cystic carcinoma: a systematic review and meta-analysis", "Rhinology 2023;61(6):508-518", "Mauthe", 2023, 37703531, "10.4193/Rhin23.204"),
    "Wang: 60 cN0 patients after surgery and RT, 4 nodal relapses (6.7%); after matching, 7-year regional relapse-free survival 85.4% with and 73.3% without elective neck RT (p=0.845). "
    + C("Wang Z, Wu R, Zhang J, et al.", "Omitting elective neck irradiation in clinically N0 sinonasal adenoid cystic carcinoma: A propensity score-matched analysis", "Oral Oncol 2022;124:105653", "Wang", 2022, 34871873, "10.1016/j.oraloncology.2021.105653"),
    "More on this histology: " + wiki("Head_&_Neck/Salivary_gland", "salivary gland page") + ".",
], read=[("PubMed (Mauthe)", "https://pubmed.ncbi.nlm.nih.gov/37703531/"), ("PubMed (Wang)", "https://pubmed.ncbi.nlm.nih.gov/34871873/")], tags=[META, ABS])

HPV = E("HPV in sinonasal SCC: meta-analysis (Sharma 2021) and NCDB (Oliver 2020)", "prognosis", [
    "Sharma: ten studies, OS HR 0.51 (95% CI 0.38-0.70) for HPV-positive disease. "
    + C("Sharma A, Tang AL, Takiar V, et al.", "Human Papillomavirus and Survival of Sinonasal Squamous Cell Carcinoma Patients: A Systematic Review and Meta-Analysis", "Cancers (Basel) 2021;13(15):3677", "Sharma", 2021, 34359578, "10.3390/cancers13153677"),
    "Oliver: 6,458 cases, 23.6% tested, 31.5% of those studied positive; OS HR 0.45 (0.28-0.72) adjusted, 0.61 (0.38-0.96) matched. "
    + C("Oliver JR, Lieberman SM, Tam MM, et al.", "Human papillomavirus and survival of patients with sinonasal squamous cell carcinoma", "Cancer 2020;126(7):1413-1423", "Oliver", 2020, 31886908, "10.1002/cncr.32679"),
    "No trial of RT de-escalation by HPV status was found for this site.",
], read=[("PubMed (Sharma)", "https://pubmed.ncbi.nlm.nih.gov/34359578/"), ("PubMed (Oliver)", "https://pubmed.ncbi.nlm.nih.gov/31886908/")], tags=[META, ABS])

RARE = E("SMARCB1-deficient and NUT carcinoma", "small series", [
    "SMARCB1-deficient (MD Anderson, 19 patients, median follow-up 22.3 months): median OS 31.8 and DFS 9.9 months; induction chemotherapy was associated with fewer cancer deaths (HR 0.241, 95% CI 0.058-1.00, p=0.047). "
    + C("Contrera KJ, Shakibai N, Su SY, et al.", "Impact of Clinical Factors and Treatments on SMARCB1 (INI-1)-Deficient Sinonasal Carcinoma", "Otolaryngol Head Neck Surg 2023;169(2):435-440", "Contrera", 2023, 36856048, "10.1002/ohn.310"),
    "NUT carcinoma of the head and neck treated with RT (31 patients, 51.6% sinonasal): median OS 18.73 months, 16.7 for sinonasal primaries; 66 Gy or more was associated with better OS. "
    + C("Ye Z, Yan H, Li X, et al.", "Radiotherapy Outcomes and Prognostic Factors in Head and Neck NUT Carcinoma: A Single-Center Cohort Analysis", "Head Neck 2026;48(4):975-985", "Ye", 2026, 41328494, "10.1002/hed.70119"),
], read=[("PubMed (Contrera)", "https://pubmed.ncbi.nlm.nih.gov/36856048/"), ("PubMed (Ye)", "https://pubmed.ncbi.nlm.nih.gov/41328494/")], tags=[RETRO, ABS])

IP = E("Inverted papilloma: radiotherapy and carcinoma", "small series and one meta-analysis; no trial", [
    "Florida (Rutenberg), 13 patients 1969-2008, advanced or recurrent, median 65 Gy, median follow-up 16.2 years: 15-year locoregional control 80% for papilloma alone and 16% with associated SCC; one grade 3 brain necrosis. The authors would consider RT with SCC, multiple recurrences or incomplete resection. "
    + C("Rutenberg M, Kirwan J, Morris CG, et al.", "Radiation therapy for sinonasal inverted papilloma", "Pract Radiat Oncol 2013;3(4):275-281", "Rutenberg", 2013, 24674398, "10.1016/j.prro.2012.07.007"),
    "Review of benign papilloma (Strojan): 12 of 14 with gross or subtotal resection and RT were controlled; median dose 56.5 Gy, median follow-up 7.8 years. "
    + C("Strojan P, Jereb S, Borsos I, et al.", "Radiotherapy for inverted papilloma: a case report and review of the literature", "Radiol Oncol 2013;47(1):71-76", "Strojan", 2013, 23450506, "10.2478/v10019-012-0045-8"),
    "SCC arising de novo vs from papilloma (Lee, 26 studies, 1,194 patients): 5-year OS 56% vs 65%; HR for death 1.87 (95% CI 1.24-2.84) for de novo SCC. "
    + C("Lee JJ, Peterson AM, Embry TW, et al.", "Survival Outcomes of De Novo vs Inverted Papilloma-Associated Sinonasal Squamous Cell Carcinoma: A Systematic Review and Meta-analysis", "JAMA Otolaryngol Head Neck Surg 2021;147(4):350-359", "Lee", 2021, 33507208, "10.1001/jamaoto.2020.5261"),
], read=[("PubMed (Rutenberg)", "https://pubmed.ncbi.nlm.nih.gov/24674398/"), ("PubMed (Strojan)", "https://pubmed.ncbi.nlm.nih.gov/23450506/"), ("PubMed (Lee)", "https://pubmed.ncbi.nlm.nih.gov/33507208/")], tags=[RETRO, META, ABS])

# ============================================================== maxillary sinus

T4A = E("JCOG1212, T4a cohort (Japan)", "weekly superselective intra-arterial cisplatin with 70 Gy (RADPLAT), maxillary sinus SCC, T4aN0M0", [
    "Single-arm multicentre trial with a dose-finding phase; 64 patients analysed, April 2014 - August 2018. Cisplatin 100 mg/m2 intra-arterially weekly x7 with 70 Gy in 2 Gy fractions, no elective neck RT. Primary endpoint: 3-year OS against 80% expected with surgery. 3D conformal RT in 31, IMRT in 33.",
    C("Homma A, Mikami M, Matsuura K, et al.", "Dose-Finding and Efficacy Confirmation Trial of the Superselective Intra-arterial Infusion of Cisplatin and Concomitant Radiation Therapy for Locally Advanced Maxillary Sinus Cancer (JCOG1212): Results of the Efficacy Confirmation Phase in Patients with T4aN0M0", "Int J Radiat Oncol Biol Phys 2024;118(5):1271-1281", "Homma", 2024, 38008195, "10.1016/j.ijrobp.2023.11.031"),
    "Final analysis: " + C("Shinomiya H, Matsuura K, Onimaru R, et al.", "Dose-finding and efficacy confirmation trial of the superselective intra-arterial infusion of cisplatin and concomitant radiation therapy for locally advanced maxillary sinus cancer (JCOG1212): final analysis", "Int J Clin Oncol 2025;30(3):489-496", "Shinomiya", 2025, 39913014, "10.1007/s10147-025-02702-8"),
    ("Outcomes:", [
        "3-year OS 82.8% (90% CI 73.4-89.2), median follow-up 4.5 years.",
        "5-year OS 71.9% (95% CI 59.1-81.3), event-free survival 54.7% (41.8-65.9), local event-free survival 57.5% (44.4-68.6).",
        "Regional nodal recurrence in 6 patients.",
    ]),
    ("Toxicity:", [
        "Acute: grade 3 or higher mucositis 20.3%, neutropenia 14.1%; stroke 1.6%; one treatment-related death (thromboembolic).",
        "Late grade 3 or higher in 42.9% of 63 patients: retinopathy 12, cataract 10, mandibular osteonecrosis 4. Cataract 22.6% with 3D conformal RT vs 3.1% with IMRT; retinopathy 25.8% vs 12.5%.",
    ]),
    "Conclusion: the authors regard RADPLAT as a possible option beside surgery. The comparison is with historical controls.",
], read=[P(38008195), ("PMC full text (final analysis)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11842468/")], tags=["Single-arm trial"])

T4B = E("JCOG1212, T4b cohort (Japan)", "the same regimen in T4bN0M0 maxillary sinus SCC", [
    "Single-arm, 64 patients from 20 institutions, April 2014 - November 2021; cisplatin 100 mg/m2 x7 intra-arterially with 70 Gy in 35 fractions, no elective neck RT; IMRT in 50, 3D conformal RT in 11. Median follow-up 4.6 years. Primary endpoint: 3-year OS against a threshold of 35%.",
    C("Tachibana H, Matsuura K, Onimaru R, et al.", "Superselective intra-arterial chemoradiotherapy for maxillary sinus squamous-cell carcinoma: results from the T4bN0M0 cohort of JCOG1212", "ESMO Open 2026;11(8):108336", "Tachibana", 2026, 42497481, "10.1016/j.esmoop.2026.108336")
    + " The corrigendum of November 2026 changes only acknowledgements and disclosures (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13839071/", "PMC") + ").",
    "Outcomes: 3-year OS 68.8% (90% CI 58.1-77.2), above the threshold; clinical complete response 54.7%; 3-year event-free survival 51.6% (95% CI 38.8-63.0), local event-free survival 57.8% (44.8-68.8 in the abstract; the text prints 66.8 as the upper limit).",
    "Neck: regional nodal recurrence in 16 of 64 (6 of 64 in the T4a cohort); all four isolated neck recurrences were salvaged by surgery.",
    "Toxicity: grade 3 or higher mucositis 23.0%, neutropenia 18.0%; grade 2 or higher hearing loss 3.3%, stroke 1.6%; no treatment-related death. Late grade 3 or higher in 59 patients: retinopathy 13.6%, cataract 13.6%, glaucoma 5.1%, mandibular osteonecrosis 3.4%, brain necrosis 1.7%.",
    "Conclusion: feasible, effective organ-preserving treatment for unresectable disease, in the authors' view.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13449376/"), P(42497481)], tags=["Single-arm trial"])

JP_REG = E("Head and Neck Cancer Registry of Japan 2011-2017 (Hemmi)", "intra-arterial vs intravenous chemoradiotherapy, T3-4N0M0 maxillary sinus carcinoma", [
    "Registry analysis, 373 intra-arterial and 134 intravenous; inverse probability weighting. Primary endpoint: 5-year local control.",
    C("Hemmi M, Sano D, Kawakita D, et al.", "Clinical effectiveness of intra-arterial chemoradiotherapy for advanced maxillary sinus carcinoma: based on the reports of the head and neck cancer registry of Japan", "Int J Clin Oncol 2026;31(8):1619-1627", "Hemmi", 2026, 42192044, "10.1007/s10147-026-03070-7"),
    "Outcomes: 5-year local control 67.0% vs 46.0%, HR 0.61 (95% CI 0.44-0.84, p=0.0023); no significant difference in OS or PFS.",
], read=[P(42192044)], tags=[REG, ABS])

EYE_RADPLAT = E("Late eye damage after RADPLAT (Japan; Koyama)", "anterior segment neovascularisation after IMRT 2019-2022", [
    "Retrospective, 113 patients with sinonasal or nasopharyngeal cancer; median follow-up 1,666 days.",
    C("Koyama M, Den S, Baba A, et al.", "Anterior Segment Complications After Radiotherapy for Sinonasal and Nasopharyngeal Cancer: High Frequency in Maxillary Sinus Cancer Treated with RADPLAT", "J Clin Med 2026;15(17):6862", "Koyama", 2026, 42739865, "10.3390/jcm15176862"),
    "Outcomes: 5-year cumulative incidence 31.4% with RADPLAT vs 1.4% without (p&lt;0.001), median onset 975 days; four affected patients ended with visual acuity below 0.05. Causality is not proven, because tumour site and orbital invasion differed.",
], read=[P(42739865)], tags=[RETRO, ABS])

WANG_RCT = E("Wang 2019 (China): read with caution", "maxillectomy and postoperative RT vs definitive RT, both with intra-arterial cisplatin, maxillary sinus cancer invading the upper jaw", [
    "Described as a randomised trial: 998 patients (499 vs 499), intra-arterial cisplatin 150 mg/m2 weekly for 4 weeks, follow-up 5 years.",
    C("Wang F, Ren M, Wu J, Zhang C.", "Definitive Radiation Therapy Versus Postoperative Radiation Therapy for Patients With Maxillary Sinus Cancer Invading the Upper Jaw", "J Craniofac Surg 2019;30(4):1234-1238", "Wang", 2019, 30882578, "10.1097/SCS.0000000000005462"),
    "Outcomes: OS not different (p=0.066); PFS better with surgery and postoperative RT (p=0.018), with less local recurrence (p=0.027). The abstract gives no survival figures or hazard ratios, and still recommends definitive RT.",
    "Caution: 998 randomised patients is far more than any other trial in this rare disease (EA3163 closed with 29), and a UK study published in 2021 still stated that no randomised trial data exist (" + a("https://pubmed.ncbi.nlm.nih.gov/34147323/", "Slevin 2021") + "). PubMed shows no retraction notice. The full text was not read.",
], read=[P(30882578)], tags=["Randomised, reliability uncertain", ABS])

KANG = E("Chemoradiotherapy vs surgery-based treatment (Korea; Kang)", "stage III-IV maxillary sinus cancer", [
    "Multicentre retrospective, 41 treated patients 1989-2010: 26 surgery with RT and/or chemotherapy, 15 concurrent chemoradiotherapy. Median follow-up 75.6 months.",
    C("Kang JH, Cho SH, Kim JP, et al.", "Treatment outcomes between concurrent chemoradiotherapy and combination of surgery, radiotherapy, and/or chemotherapy in stage III and IV maxillary sinus cancer: multi-institutional retrospective analysis", "J Oral Maxillofac Surg 2012;70(7):1717-1723", "Kang", 2012, 21945430, "10.1016/j.joms.2011.06.221"),
    "Outcomes: PFS (p=0.043) and OS (p=0.029) were better with surgery-based treatment; 5-year OS of all 64.8%.",
], read=[P(21945430)], tags=[RETRO, ABS])

KUO = E("Induction vs adjuvant chemotherapy (NCDB 2004-2012; Kuo)", "maxillary sinus SCC treated with surgery, RT and chemotherapy", [
    "Registry analysis, 218 patients, only 23 with induction chemotherapy.",
    C("Kuo P, Torabi SJ, Kraus D, et al.", "Survival Outcomes for Induction vs Adjuvant Chemotherapy in Squamous Cell Carcinoma of the Maxillary Sinus", "Otolaryngol Head Neck Surg 2019;160(4):658-663", "Kuo", 2019, 30296902, "10.1177/0194599818804777"),
    "Outcomes: mortality HR 2.305 (95% CI 1.076-4.937, p=0.032) for adjuvant relative to induction; unadjusted p=0.076. The randomised EA3163 is on the " + wiki(OV, "overview page") + ".",
], read=[P(30296902)], tags=[REG, ABS])

ENI_META = E("Elective neck irradiation: meta-analysis (Abu-Ghanem 2015)", "elective RT vs observation, cN0 SCC of the maxillary sinus", [
    "Four retrospective studies, 129 patients; endpoint regional recurrence.",
    C("Abu-Ghanem S, Horowitz G, Abergel A, et al.", "Elective neck irradiation versus observation in squamous cell carcinoma of the maxillary sinus with N0 neck: A meta-analysis and review of the literature", "Head Neck 2015;37(12):1823-1828", "Abu-Ghanem", 2015, 24913744, "10.1002/hed.23791"),
    "Outcome: OR 0.16 (95% CI 0.04-0.67, p=0.01) in favour of elective RT; random effects 0.17 (0.04-0.76).",
], read=[P(24913744)], tags=[META, ABS])

NODES_MAX = E("Nodal patterns in maxillary sinus SCC", "largest series and registry", [
    "SEER 2004-2010, 1,283 SCC of the nasal cavity or maxillary sinus: 14.2% node positive at presentation (4-27% by site and extension); levels 1-3 most at risk in T2 or higher maxillary sinus SCC. "
    + C("Ahn PH, Mitra N, Alonso-Basanta M, et al.", "Risk of lymph node metastasis and recommendations for elective nodal treatment in squamous cell carcinoma of the nasal cavity and maxillary sinus: a SEER analysis", "Acta Oncol 2016;55(9-10):1107-1114", "Ahn", 2016, 27685421, "10.1080/0284186X.2016.1216656"),
    "Korea 2005-2023, 119 patients: 23.5% node positive, mostly ipsilateral levels I-II; regional failure 19.8% in cN0 and 32.1% in cN+, most often ipsilateral level II; contralateral failure frequent in cN+. "
    + C("Kim J, Wee CW, Lee CG, et al.", "Patterns of Initial Lymph Node Involvement and Recurrence in Patients With Maxillary Sinus Squamous Cell Carcinoma", "Head Neck 2025;47(9):2522-2530", "Kim", 2025, 40260583, "10.1002/hed.28170"),
    "China 2004-2011, 59 patients with sinonasal SCC staged by MRI: 30.5% node positive (retropharyngeal, Ib, IIa); no neck failure in 11 given elective RT. "
    + C("Guan X, Wang X, Liu Y, et al.", "Lymph node metastasis in sinonasal squamous cell carcinoma treated with IMRT/3D-CRT", "Oral Oncol 2013;49(1):60-65", "Guan", 2013, 22884302, "10.1016/j.oraloncology.2012.07.009"),
    "After RADPLAT without elective neck RT, late neck recurrence in 4 of 48 (8.3%), 3 salvaged. "
    + C("Sakashita T, Homma A, Hatakeyama H, et al.", "The incidence of late neck recurrence in N0 maxillary sinus squamous cell carcinomas after superselective intra-arterial chemoradiotherapy without prophylactic neck irradiation", "Eur Arch Otorhinolaryngol 2014;271(10):2767-2770", "Sakashita", 2014, 24213278, "10.1007/s00405-013-2806-4"),
], read=[("PubMed (Ahn)", "https://pubmed.ncbi.nlm.nih.gov/27685421/"), ("PubMed (Kim)", "https://pubmed.ncbi.nlm.nih.gov/40260583/"), ("PubMed (Guan)", "https://pubmed.ncbi.nlm.nih.gov/22884302/"), ("PubMed (Sakashita)", "https://pubmed.ncbi.nlm.nih.gov/24213278/")], tags=[REG, RETRO, ABS])

END_MAX = E("Elective neck dissection (SEER 2004-2013; Sangal)", "N0M0 maxillary sinus SCC", [
    "Registry analysis, 927 patients.",
    C("Sangal NR, Lee YJ, Brady JS, et al.", "The role of elective neck dissection in the treatment of maxillary sinus squamous cell carcinoma", "Laryngoscope 2018;128(8):1835-1841", "Sangal", 2018, 29193120, "10.1002/lary.27009"),
    "Outcomes: 5-year hazard of death 0.646 (95% CI 0.419-0.873, p=0.047) with elective dissection; benefit in T3 (0.471, 0.261-0.680), none shown in T1/T2 or T4.",
], read=[P(29193120)], tags=[REG, ABS])

# ============================================================== ethmoid sinuses

ITAC_NL = E("Netherlands Cancer Registry 2008-2022 (van de Velde)", "intestinal-type adenocarcinoma", [
    "Nationwide, 171 patients, 92.5% men, 55% cT3 or higher; 4.7% node positive.",
    C("van de Velde LJ, Breimer GE, Scheurleer WFJ, et al.", "Sinonasal Intestinal-Type Adenocarcinoma in the Netherlands: A Nationwide Study (2008-2022)", "Head Neck 2025;47(9):2531-2540", "van de Velde", 2025, 40259801, "10.1002/hed.28171"),
    "Outcomes: 5-year OS 47.8% (95% CI 39.4-55.6), relative survival 55.5% (45.8-64.6). Surgery with RT gave better OS than surgery alone (figures not in the abstract).",
], read=[P(40259801)], tags=[REG, ABS])

ITAC_NCDB = E("NCDB 2004-2016 (USA; Vedula)", "adjuvant RT vs none after resection, node-negative sinonasal adenocarcinoma", [
    "Registry analysis, 349 patients, 154 (44.1%) with adjuvant RT; the RT group had more advanced disease and more positive margins.",
    C("Vedula S, Kheir L, Hu P, et al.", "Adjuvant Radiation and Survival Following Surgical Resection of Sinonasal Adenocarcinoma", "Laryngoscope 2023;133(10):2603-2612", "Vedula", 2023, 36744881, "10.1002/lary.30567"),
    "Outcomes (RT vs none): 5-year OS 65.7% vs 72.6% (p=0.378); positive margins 73.8% vs 61.6% (p=0.101); T4 56.9% vs 29.9% (p=0.009).",
    "Conclusion: a survival gain was seen only in T4 disease.",
], read=[P(36744881)], tags=[REG, ABS])

ITAC_META = E("Meta-analysis of ethmoid and sphenoid intestinal-type adenocarcinoma (Huang 2021)", "all treatments", [
    "1,126 cases.",
    C("Huang EI, Lu A, Tsai YT, et al.", "Decreasing recurrence and increasing survival rates in patients of ethmoid or sphenoid intestinal-type adenocarcinomas: Systematic review and meta-analysis with 1126 cases", "Medicine (Baltimore) 2021;100(40):e27341", "Huang", 2021, 34622832, "10.1097/MD.0000000000027341"),
    "Outcomes: recurrence local 32.2%, regional 2.2%, distant 10.3%; 5-year OS 66.2%, better in more recent cohorts.",
], read=[P(34622832)], tags=[META, ABS])

ITAC_SERIES = E("Endoscopic resection with postoperative RT: largest series", "intestinal-type adenocarcinoma", [
    "Leuven 1992-2010, 123 patients, endoscopic resection and postoperative RT in all: OS 68% at 5 and 51% at 10 years; disease-specific survival 82% and 74%. "
    + C("Camp S, Van Gerven L, Poorten VV, et al.", "Long-term follow-up of 123 patients with adenocarcinoma of the sinonasal tract treated with endoscopic resection and postoperative radiation therapy", "Head Neck 2016;38(2):294-300", "Camp", 2016, 25332183, "10.1002/hed.23900"),
    "Two Italian centres, 169 patients, RT in 58.6%: 5-year OS 68.9%, event-free survival 63.6%; high pT, high grade and positive margins were adverse; major complications 9.5%. "
    + C("Nicolai P, Schreiber A, Bolzoni Villaret A, et al.", "Intestinal type adenocarcinoma of the ethmoid: Outcomes of a treatment regimen based on endoscopic surgery with or without radiotherapy", "Head Neck 2016;38(Suppl 1):E996-E1003", "Nicolai", 2016, 26040823, "10.1002/hed.24144"),
    "Lille, 43 patients, all with RT: disease-free survival did not differ between lateral rhinotomy (23) and endoscopic surgery (20); hospital stay 7.6 vs 5.6 days. "
    + C("Mortuaire G, Leroy X, Vandenhende-Szymanski C, et al.", "Comparison of endoscopic and external resections for sinonasal instestinal-type adenocarcinoma", "Eur Arch Otorhinolaryngol 2016;273(12):4343-4350", "Mortuaire", 2016, 27363404, "10.1007/s00405-016-4181-4"),
], read=[("PubMed (Camp)", "https://pubmed.ncbi.nlm.nih.gov/25332183/"), ("PubMed (Nicolai)", "https://pubmed.ncbi.nlm.nih.gov/26040823/"), ("PubMed (Mortuaire)", "https://pubmed.ncbi.nlm.nih.gov/27363404/")], tags=[RETRO, ABS])

REFCOR_ADK = G("after:Management", "Sinonasal adenocarcinoma: REFCOR (France) 2026", [
    ("T1-T2 N0 intestinal type, low-grade non-intestinal type:", "Surgery alone with negative margins.", "Relative agreement"),
    ("pT2-pT3 N0 intestinal type, clear margins:", "Discuss adjuvant RT in the tumour board."
     + refs(GR("NCDB 2023", "Adjuvant Radiation and Survival Following Surgical Resection of Sinonasal Adenocarcinoma", "Vedula", 2023, pmid=36744881)), "Relative agreement"),
    ("T4 N0 intestinal type:", "Complete resection, then RT to the tumour bed.", "Strong agreement"),
    ("High-grade non-intestinal type, any stage, N0:", "Complete resection, then RT to the tumour bed.", "Relative agreement"),
    ("cN0 neck:", "Prophylactic nodal treatment is not recommended.", "Relative agreement"),
    ("RT alone:", "Not recommended for resectable adenocarcinoma. Neoadjuvant chemotherapy is not standard.", "Strong agreement (2022 full text)"),
], "de Gabory L, Monnot C, Baglin AC, et al. REFCOR guidelines for sinonasal adenocarcinoma. Eur Ann Otorhinolaryngol Head Neck Dis 2026;143(3):212-218."
   + sp(PL("REFCOR guidelines for sinonasal adenocarcinoma", "de Gabory", 2026, pmid=42106207, doi="10.1016/j.anorl.2026.04.007"))
   + ". Read at: PubMed abstract; the last line at the " + a("https://www.sforl.org/wp-content/uploads/2022/01/Recommandations-REFCOR-Kc-sinus-2022-texte-definitif.pdf", "French full text of 2022 (SFORL)") + ".")

OCCUP = E("Occupational exposure: meta-analysis (Binazzi 2015)", "sinonasal cancer", [
    "28 studies (11 cohort, 17 case-control).",
    C("Binazzi A, Ferrante P, Marinaccio A.", "Occupational exposure and sinonasal cancer: a systematic review and meta-analysis", "BMC Cancer 2015;15:49", "Binazzi", 2015, 25885319, "10.1186/s12885-015-1042-2"),
    ("Pooled relative risk (95% CI):", [
        "Wood dust 5.91 (4.31-8.11) in case-control and 1.61 (1.10-2.37) in cohort studies; leather dust 11.89 (7.69-18.36).",
        "Adenocarcinoma: wood dust 29.43 (16.46-52.61), leather dust 35.26 (20.62-60.28).",
        "Nickel and chromium 18.0 (14.55-22.27); textile 2.03 (1.47-2.8); construction 1.62 (1.11-2.36); formaldehyde 1.68 (1.37-2.06) in case-control, 1.09 (0.66-1.79) in cohort studies.",
    ]),
], read=[P(25885319)], tags=[META, ABS])

# ============================================================== nasal vestibule and cavity

DUTCH_NV = E("Dutch multicentre comparison 2010-2016 (Czerwinski)", "brachytherapy vs external beam RT, T1-T2 SCC of the nasal vestibule", [
    "Retrospective, 225 patients in 6 centres: 153 brachytherapy, 65 external beam, 7 other. Median follow-up 46 months. No randomised trial was found.",
    C("Czerwinski MD, Jansen PP, Zwijnenburg EM, et al.", "Radiotherapy as nose preservation treatment strategy for cancer of the nasal vestibule: The Dutch experience", "Radiother Oncol 2021;164:20-26", "Czerwinski", 2021, 34487765, "10.1016/j.radonc.2021.08.018"),
    ("Outcomes:", [
        "3-year local control 95% with brachytherapy vs 71% with external beam (p&lt;0.01); survival with a preserved nose 82% vs 61% (p&lt;0.01). Confirmed in multivariable and matched analyses.",
        "All patients: 3-year regional control 89%; 5-year disease-specific survival 94%, OS 82%; no difference in survival by technique.",
    ]),
    "Toxicity: 5-year grade 2 or higher 20% vs 3% (p=0.03), mostly ulcers; half of all late toxicity recovered.",
    "Conclusion: the authors recommend brachytherapy as first-line treatment for T1-T2 disease.",
], read=[P(34487765)], tags=[RETRO, ABS])

RADBOUD = E("Nijmegen, brachytherapy alone (Czerwinski 2019; Lipman 2015)", "Wang T1-T2", [
    "2019 report, 102 patients, median follow-up 42 months: 5-year local control 95%, regional 91%, disease-specific survival 94%, OS 74%. Tumours of 2.3 cm3 or more: 3-year regional control 62% vs 96% (p=0.01); after salvage no significant difference. "
    + C("Czerwinski MD, van Leeuwen RGH, Kaanders JHAM, et al.", "Image Guided Brachytherapy for Cancer of the Nasal Vestibule: Local Control and Cosmesis", "Int J Radiat Oncol Biol Phys 2019;103(4):913-921", "Czerwinski", 2019, 30458233, "10.1016/j.ijrobp.2018.11.018"),
    "2015 report, 60 patients: chondritis or chondronecrosis 19%; 3-year local control 91%, better below 1.5 cm. "
    + C("Lipman D, Verhoef LC, Takes RP, et al.", "Outcome and toxicity profile after brachytherapy for squamous cell carcinoma of the nasal vestibule", "Head Neck 2015;37(9):1297-1303", "Lipman", 2015, 24838690, "10.1002/hed.23758"),
], read=[("PubMed (2019)", "https://pubmed.ncbi.nlm.nih.gov/30458233/"), ("PubMed (2015)", "https://pubmed.ncbi.nlm.nih.gov/24838690/")], tags=[RETRO, ABS])

ITALY_NV = E("Italian centres 2012-2024 (Bussu 2026)", "brachytherapy to the primary, neck dissection if cN+", [
    "Retrospective, 81 patients in three centres.",
    C("Bussu F, Tagliaferri L, Fionda B, et al.", "Oncological outcomes involving interventional radiotherapy (brachytherapy) on the primary lesion and surgery on the neck for squamous cell carcinomas of the nasal vestibule", "Clin Transl Radiat Oncol 2026;58:101136", "Bussu", 2026, 41783372, "10.1016/j.ctro.2026.101136"),
    "Outcomes at 2 years: OS 87%, disease-specific survival 91%, local relapse-free 86%, regional relapse-free 90%.",
], read=[P(41783372)], tags=[RETRO, ABS])

FLORIDA_NV = E("University of Florida, 40 years (Wray)", "RT, or surgery with RT", [
    "Retrospective, 86 patients with RT and 13 with surgery and RT; mean follow-up 9.7 years. Updates the 1999 Gainesville report on this page.",
    C("Wray J, Morris CG, Kirwan JM, et al.", "Radiation therapy for nasal vestibule squamous cell carcinoma: a 40-year experience", "Eur Arch Otorhinolaryngol 2016;273(3):661-669", "Wray", 2016, 25773487, "10.1007/s00405-015-3603-z"),
    "Outcomes at 5 and 10 years: local control 88% and 82%, cause-specific survival 91% and 86%, OS 75% and 51%. RT with surgery improved the chance of cure in advanced T4 tumours.",
], read=[P(25773487)], tags=[RETRO, ABS])

DAHANCA_NV = E("DAHANCA 2008-2018 (Denmark; Filtenborg)", "nationwide cohort, SCC of the nasal vestibule", [
    "162 patients, 70% stage I; 146 treated with curative intent by RT, surgery or both.",
    C("Filtenborg MV, Lilja-Fischer JK, Sharma MB, et al.", "Nasal vestibule squamous cell carcinoma: a population-based cohort study from DAHANCA", "Acta Oncol 2022;61(2):127-133", "Filtenborg", 2022, 34709956, "10.1080/0284186X.2021.1994646"),
    "Outcomes: failure in 29%, mostly at the primary site; 5-year OS 65%, disease-specific mortality 11%. No difference between treatments.",
], read=[P(34709956)], tags=[REG, ABS])

SURG_NV = E("Upfront surgery and adjuvant RT", "multicentre series and meta-analysis", [
    "Six hospitals (Pirola), 71 patients, median follow-up 38 months: rhinectomy partial in 49.3% and total in 25.4%; adjuvant RT 45.1%; 3-year OS 86.5%, disease-specific survival 90.3%, DFS 74.2%. "
    + C("Pirola F, Di Santo D, Turri-Zanoni M, et al.", "Squamous Cell Carcinoma of the Nasal Vestibule: A Multi-Centric Observational Cohort Study", "Laryngoscope 2024;134(6):2634-2645", "Pirola", 2024, 38158584, "10.1002/lary.31251"),
    "Adjuvant RT, meta-analysis (Moukarzel): 18 studies, 1,052 patients, 170 with adjuvant RT, 50-80 Gy (mean 60): locoregional recurrence 24.9%, 5-year disease-specific survival 88.1%; no dose effect shown; evidence judged low quality. "
    + C("Moukarzel JM, Makhoul M, El Khoury P, et al.", "Adjuvant radiation therapy in the management of nasal vestibule squamous cell carcinoma: a systematic review and meta-analysis", "Eur Arch Otorhinolaryngol 2026;283(1):47-57", "Moukarzel", 2026, 40775393, "10.1007/s00405-025-09601-8"),
    "Brachytherapy vs surgery (Bussu 2016), 12 patients: similar control, better patient-rated appearance and function after brachytherapy (p=0.014). "
    + C("Bussu F, Tagliaferri L, Mattiucci G, et al.", "Comparison of interstitial brachytherapy and surgery as primary treatments for nasal vestibule carcinomas", "Laryngoscope 2016;126(2):367-371", "Bussu", 2016, 26372494, "10.1002/lary.25498"),
], read=[("PubMed (Pirola)", "https://pubmed.ncbi.nlm.nih.gov/38158584/"), ("PubMed (Moukarzel)", "https://pubmed.ncbi.nlm.nih.gov/40775393/"), ("PubMed (Bussu)", "https://pubmed.ncbi.nlm.nih.gov/26372494/")], tags=[RETRO, META, ABS])

NECK_NV = E("The cN0 neck: meta-analysis (Canali 2025) and sentinel node study", "SCC of the nasal vestibule", [
    "Canali: 37 studies, 1,861 patients: regional recurrence 10.7% (95% CI 8.4-13.5); cN0 without neck treatment 13.7% (9.7-19.0); T1-T2 10.4%, T3-T4 25.5%. The authors see no case for elective treatment in early disease and would strongly consider it in advanced disease. "
    + C("Canali L, Russo E, Pangallo S, et al.", "Regional disease control in nasal vestibule squamous cell carcinoma: Systematic review and meta-analysis", "Oral Oncol 2025;164:107270", "Canali", 2025, 40147284, "10.1016/j.oraloncology.2025.107270"),
    "Sentinel NOSE, prospective feasibility study, 10 patients with cT1-T2N0 tumours of 1.5 cm or more treated with brachytherapy: sentinel nodes found in all, occult metastasis in 50%. "
    + C("Czerwinski MD, Zwijnenburg EM, Arens AIJ, et al.", "Sentinel NOSE: Prospective feasibility study on sentinel lymph node biopsy in bulky nasal vestibule cancer", "PLoS One 2025;20(6):e0325764", "Czerwinski", 2025, 40512715, "10.1371/journal.pone.0325764"),
], read=[("PubMed (Canali)", "https://pubmed.ncbi.nlm.nih.gov/40147284/"), ("PubMed (Czerwinski)", "https://pubmed.ncbi.nlm.nih.gov/40512715/")], tags=[META, ABS])

NV_GUIDE = G("after:Treatment_of_Carcinoma_of_Nasal_Vestibule", "Nasal vestibule: Italian ENT society 2024, EUSICA/INSICA 2026, DAHANCA 2020", [
    ("Primary without bone invasion:", "The Italian society strongly recommends considering brachytherapy and calls it the standard of care, with anatomical implantation; no dose is given."
     + refs(GR("Dutch series 2021", "Radiotherapy as nose preservation treatment strategy for cancer of the nasal vestibule: The Dutch experience", "Czerwinski", 2021, pmid=34487765), GR("Nijmegen 2019", "Image Guided Brachytherapy for Cancer of the Nasal Vestibule: Local Control and Cosmesis", "Czerwinski", 2019, pmid=30458233)), "Evidence IIA for oncological outcome"),
    ("Neck (Italian):", "A properly staged cN0 neck can be observed; neck dissection for cN+."
     + refs(GR("Canali 2025", "Regional disease control in nasal vestibule squamous cell carcinoma: Systematic review and meta-analysis", "Canali", 2025, pmid=40147284)), "Strongly recommended (cN+)"),
    ("EUSICA/INSICA position paper 2026:", "Asks for the vestibule to be recognised as its own site, for the New Rome T classification to enter TNM, and for organ-preserving treatment, brachytherapy in particular.", "Expert consensus"),
    ("DAHANCA 2020, external beam:", "T1 (Wang): surgery or RT [B-C]. T2-T4: RT alone, or surgery with RT [D]. Very small tumours can have 54 Gy in 18 fractions [B]. No routine elective nodal RT.", "[B-C]"),
], "Bussu F, Tagliaferri L, Corbisiero MF, et al. Management of nasal vestibule carcinomas: recommendations by the Oncological Committee of the Italian Society of Otorhinolaryngology - Head and Neck Surgery. Acta Otorhinolaryngol Ital 2024;44(1):13-20 ("
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10914357", "PMC full text") + "). de Ridder M, Breimer G, Bossi P, et al. Head Neck 2026, online"
   + sp(PL("EUSICA/INSICA Position Paper on Squamous Cell Carcinoma of the Nasal Vestibule: A Distinct Clinical Entity Requiring Dedicated Classification, Treatment Strategies and Outcome Measures", "de Ridder", 2026, pmid=43039669, doi="10.1002/hed.70552"))
   + " (abstract). DAHANCA: " + a("https://www.sundhed.dk/assets-cms/media/z1ipvfgb/dahanca_sinonasal-v11_admgodk141020.pdf", "sinonasal guideline v1.1, October 2020 (Danish)") + ". No GEC-ESTRO ACROP guideline for the nasal vestibule was found.")

NCSCC = E("NCDB 2004-2014 (USA; Issa)", "surgery vs RT, SCC of the nasal cavity", [
    "Registry analysis, 1,883 patients.",
    C("Issa K, Teitelbaum J, Smith BD, et al.", "Nasal Cavity Squamous Cell Carcinoma: Factors Associated With Treatment Outcomes and Potential Organ Preservation", "Am J Rhinol Allergy 2023;37(1):35-42", "Issa", 2023, 36189818, "10.1177/19458924221130133"),
    "Outcomes: surgery with adjuvant RT vs definitive RT, HR 0.58 (p&lt;0.001). In T1/T2N0, OS did not differ between definitive RT, surgery alone and surgery with RT. In advanced disease surgery with RT was better than definitive chemoradiotherapy. Positive margins predicted worse OS despite adjuvant treatment.",
    "Conclusion: surgery did not improve OS over definitive RT in early disease; surgery with adjuvant RT appears best in advanced disease. Not randomised.",
], read=[P(36189818)], tags=[REG, ABS])

SCURRY = E("Regional recurrence: meta-analysis (Scurry 2007)", "SCC of the nasal cavity", [
    "23 studies.",
    C("Scurry WC, Goldenberg D, Chee MY, et al.", "Regional recurrence of squamous cell carcinoma of the nasal cavity: a systematic review and meta-analysis", "Arch Otolaryngol Head Neck Surg 2007;133(8):796-800", "Scurry", 2007, 17709619, "10.1001/archotol.133.8.796"),
    "Outcome: weighted regional recurrence 18.1% (95% CI 13.4-22.8). The authors suggest that high-risk tumours approach the 20% at which elective treatment is usually considered (facial and upper neck nodes).",
    "In SEER, T stage and size above 2 cm predicted nodal involvement in nasal cavity SCC (Ahn 2016, on the " + wiki(MX, "maxillary sinus page") + ").",
], read=[P(17709619)], tags=[META, ABS])

# ============================================================== staging

UICC9 = "https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets-v9/nasal-cavity-and-paranasal-sinuses"
AJCC26 = "https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf"

STAGE_TOP = HTML("top", "<h4>Which edition applies (December 2026)</h4><ul>"
    "<li><b>AJCC:</b> 8th edition. The AJCC list for 2026 shows no Version 9 chapter for the nasal cavity and paranasal sinuses (only salivary glands, nasopharynx and HPV-associated oropharynx have moved in the head and neck).</li>"
    "<li><b>UICC:</b> TNM 9th edition has a chapter for this site; its T categories are the ones below and its N categories include extranodal extension.</li>"
    "<li><b>Change from the 7th edition shown on this page:</b> the T categories and stage groups are the same in substance. The N categories are new: extranodal extension (ENE) counts, and clinical and pathological N are separate.</li></ul>"
    "<table><tr><th>N</th><th>Clinical</th><th>Pathological</th></tr>"
    "<tr><td>N1</td><td>One ipsilateral node, 3 cm or less, no ENE</td><td>The same</td></tr>"
    "<tr><td>N2a</td><td>One ipsilateral node, above 3 to 6 cm, no ENE</td><td>The same, or one ipsilateral node of 3 cm or less with ENE</td></tr>"
    "<tr><td>N2b</td><td>Several ipsilateral nodes, 6 cm or less, no ENE</td><td>The same</td></tr>"
    "<tr><td>N2c</td><td>Bilateral or contralateral, 6 cm or less, no ENE</td><td>The same</td></tr>"
    "<tr><td>N3a</td><td>Above 6 cm, no ENE</td><td>The same</td></tr>"
    "<tr><td>N3b</td><td>Any node with clinical ENE</td><td>One node above 3 cm with ENE, or several, contralateral or bilateral nodes any with ENE</td></tr></table>"
    "<p>Stage groups: I T1N0; II T2N0; III T3N0 or T1-3N1; IVA T4a N0-2 or T1-3 N2; IVB T4b or N3; IVC M1.</p>"
    '<p class="src">Read at: ' + a(AJCC26, "AJCC current staging system 2026") + "; " + a(UICC9, "NHS England staging sheet, TNM 9") + ". This is a summary in our own words; use the manual for staging.</p>")

NV_STAGE = HTML("after:Nasal_Cavity_and_Ethmoid_Sinus", "<h4>Nasal vestibule: the New Rome T classification</h4>"
    "<p>TNM has no category set for the nasal vestibule. Four systems are in use: TNM sinonasal, TNM skin, Wang (below) and Rome. The New Rome version of 2026:</p><ul>"
    "<li><b>T1:</b> inner surface of the vestibule only.</li>"
    "<li><b>T2:</b> superficial structures outside the nasal cavity (skin, subcutis), or cartilage invasion, without bone invasion or spread beyond the piriform aperture. The Rome version of 2024 split this into T2a (skin) and T2b (cartilage); prognosis did not differ.</li>"
    "<li><b>T3:</b> extension behind the plane of the piriform aperture, with or without cartilage invasion.</li>"
    "<li><b>T4a:</b> bone invasion (hard palate, nasal bones, maxilla, ethmoid, orbit). <b>T4b:</b> orbital apex, dura, brain or middle cranial fossa.</li></ul>"
    "<p><b>Validation:</b></p><ul>"
    "<li>609 patients, 21 centres (GEC-ESTRO working group): only Wang and New Rome separated disease-specific and recurrence-free survival by T category; New Rome performed best and could be joined to the N category. Disease-specific death, multivariable HR vs T1: T2 2.88 (95% CI 0.76-10.9), T3 5.36 (1.22-23.5), T4a 10.6 (2.51-44.9), T4b 37.5 (5.39-260). In 574 patients treated with curative intent, 5-year OS was 77.0%, disease-specific survival 89.9% and recurrence-free survival 72.1%; 40.0% had brachytherapy, 24.0% surgery alone and 5.1% external beam RT alone. "
    + C("van de Velde LJ, Scheurleer WFJ, Czerwinski MD, et al.", "International multicentric validation of a novel T classification system for cancer of the nasal vestibule", "Eur J Cancer 2026;235:116245", "van de Velde", 2026, 41579518, "10.1016/j.ejca.2026.116245")
    + " A corrigendum was published (Eur J Cancer 2026;240:116713), not read.</li>"
    "<li>149 patients, 3 centres: 5-year locoregional control 81.6%, disease-specific survival 90.1%; Rome was associated with all outcomes and did better than TNM sinonasal. "
    + C("Scheurleer WFJ, de Ridder M, Tagliaferri L, et al.", "Validation of the \"Rome\" Classification for Squamous Cell Carcinoma of the Nasal Vestibule", "Cancers (Basel) 2023;16(1):37", "Scheurleer", 2023, 38201465, "10.3390/cancers16010037") + "</li>"
    "<li>78 patients, one centre: large disagreement between the four systems and limited separation of adjacent stages, Rome included; bone invasion was the most consistent adverse factor. "
    + C("De Berardinis R, Durante S, Riccio S, et al.", "Toward vestibule-specific staging in nasal vestibule squamous cell carcinoma: a single-centre cohort study", "Oral Oncol 2026;182:108191", "De Berardinis", 2026, 42906279, "10.1016/j.oraloncology.2026.108191") + "</li></ul>"
    '<p class="src">Read at: ' + a("https://irinsubria.uninsubria.it/retrieve/ded06183-a100-41ee-91bc-3fca903d2284/2025_International%20multicentric%20validation%20of%20a%20novel%20T%20classification%20system%20for%20cancer%20of%20the%20nasal%20vestibule.pdf", "van de Velde 2026, university repository") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10914357", "Bussu 2024, PMC") + " (earlier version); PubMed abstracts for the two smaller studies.</p>")

# ============================================================== checks of the original text

CHK_WOOD = HTML("after:Risk_Factors", "<h4>Check: risk in woodworkers</h4><p>The text gives woodworkers a 500 times greater risk of maxillary sinus carcinoma. A meta-analysis of 28 studies found a much smaller risk of sinonasal cancer with wood dust: relative risk 5.91 (95% CI 4.31-8.11) in case-control and 1.61 (1.10-2.37) in cohort studies. The strong link is with adenocarcinoma, 29.43 (16.46-52.61), a mainly ethmoid tumour. "
    + a("https://pubmed.ncbi.nlm.nih.gov/25885319/", "Binazzi 2015, PubMed") + "; details on the " + wiki(ET, "ethmoid page") + ".</p>")

CHK_SAMANT = HTML("after:Combined_Modality_Approach", "<h4>Check: Tennessee series 2004</h4><p>The abstract reports 19 patients, not 18; 16 of them (84%) had T4 disease. The survival figures agree. " + a("https://pubmed.ncbi.nlm.nih.gov/15313865/", "Samant 2004, PubMed") + "</p>")

CHK_ETH = HTML("after:Management", "<h4>Check: definitive RT and technique</h4><p>The text calls definitive RT the most appropriate treatment and describes an anterior field with wedged laterals. The ESMO-EURACAN guideline of 2025 recommends surgery when complete resection seems feasible, postoperative RT for pT3-T4 or other risk factors, definitive RT for unresectable tumours, and IMRT as the standard technique. "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11889493/", "ESMO-EURACAN 2025, PMC") + "; see the " + wiki(OV, "overview page") + ".</p>")

CHK_NC = HTML("after:Treatment_of_Carcinoma_of_Nasal_Cavity", "<h4>Check: RT preferred over surgery?</h4><p>The statement that definitive RT is preferred for the nasal cavity does not hold for all stages. In the NCDB (1,883 patients) survival did not differ significantly in T1/T2N0 disease, but surgery with adjuvant RT was better than definitive chemoradiotherapy in advanced disease. ESMO-EURACAN 2025 recommends surgery when complete resection seems feasible. "
    + a("https://pubmed.ncbi.nlm.nih.gov/36189818/", "Issa 2023, PubMed") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11889493/", "ESMO-EURACAN 2025, PMC") + "</p>")

CHK_NV = HTML("after:Definitive_Radiation_for_Nasal_Vestibule", "<h4>Check: Gainesville 1999</h4><p>The 94% local control and 94% cause-specific survival at 5 years are for T1-T2 tumours; for all 56 patients treated with RT alone they were 85% and 91%. " + a("https://pubmed.ncbi.nlm.nih.gov/10402517/", "Mendenhall 1999, PubMed") + "</p>")

BOXES = [
    # ---- Overview
    (OV, S("after:Pathology", "Histologies that change radiotherapy", [SNUC_AMIT, SNUC_META, ACC, HPV, RARE, IP],
           intro="Esthesioneuroblastoma and mucosal melanoma have their own pages: " + wiki("Esthesioneuroblastoma", "esthesioneuroblastoma") + ", " + wiki("Melanoma/Mucosal", "mucosal melanoma") + ".")),
    (OV, ESMO), (OV, REFCOR), (OV, UK24), (OV, OTHERS),
    (OV, S("after:Treatment_Overview", "Induction chemotherapy", [EA3163, MDA_IC, KCSG, SINTART1, SINTART2, MDA_RETRO, IC_ONGOING, RM_PEMBRO],
           intro="One small randomised phase II trial and single-arm trials; no phase III trial was found.")),
    (OV, S("after:Treatment_Overview", "Surgery with radiotherapy", [NCDB_ROBIN, DAHANCA, UK_SLEVIN, PMH_PREOP, TIMING, MARGIN_META],
           intro="No randomised trial of adjuvant RT, RT dose or postoperative chemoradiotherapy was found for sinonasal cancer.")),
    (OV, S("after:Treatment_Overview", "Endoscopic surgery and the orbit", [ENDO, ORBIT_META, ORBIT_SERIES])),
    (OV, S("after:Treatment_Overview", "The clinically negative neck", [ENT_GALLONI, NODE_VARESE, SNB])),
    (OV, S("after:Outcomes", "IMRT series since 2010", [DIRIX, GHENT12, TATA, HDB_IMRT], intro="No randomised comparison of IMRT with older techniques was found.")),
    (OV, DAHANCA_CTV),
    (OV, S("after:Treatment_Technique", "Delineation, toxicity and reirradiation", [SINOCART, ATLAS, LATE_TOX, TOX_OTHER, RERT])),
    (OV, S("after:Clinical_Outcomes", "Protons and carbon ions: meta-analyses and prospective studies", [PATEL, ZHANG, HITSNT, MDA_PROTON],
           intro="No randomised trial of particles against photons was found for this site.")),
    (OV, S("after:Clinical_Outcomes", "Protons and carbon ions: larger series", [JCROS, UF_PROTON, MSK_PROTON, MGH_SCC, HDB_SCC, PCG])),
    # ---- Staging
    (ST, STAGE_TOP), (ST, NV_STAGE),
    # ---- Maxillary sinus
    (MX, CHK_WOOD),
    (MX, S("after:Elective_Nodal_Irradiation", "Elective neck treatment: later evidence", [ENI_META, NODES_MAX, END_MAX])),
    (MX, S("after:Combined_Modality_Approach", "Intra-arterial cisplatin with radiotherapy", [T4A, T4B, JP_REG, EYE_RADPLAT])),
    (MX, S("after:Combined_Modality_Approach", "Chemoradiotherapy, surgery and chemotherapy timing", [WANG_RCT, KANG, KUO])),
    (MX, CHK_SAMANT),
    # ---- Ethmoid
    (ET, S("after:Risk_factors", "Occupational risk", [OCCUP])),
    (ET, S("after:Outcomes", "Intestinal-type adenocarcinoma: outcomes and postoperative RT", [ITAC_META, ITAC_NL, ITAC_NCDB, ITAC_SERIES])),
    (ET, REFCOR_ADK), (ET, CHK_ETH),
    # ---- Nasal cavity
    (NC, NV_GUIDE),
    (NC, S("after:Definitive_Radiation_for_Nasal_Vestibule", "Nasal vestibule: brachytherapy, external beam RT and surgery", [DUTCH_NV, RADBOUD, ITALY_NV, FLORIDA_NV, DAHANCA_NV, SURG_NV, NECK_NV])),
    (NC, CHK_NV),
    (NC, HTML("after:Prognostic_Factors_for_Nasal_Vestibule", "<p>The Rome T classification and its validation in 609 patients are on the " + wiki(ST, "staging page") + ".</p>")),
    (NC, S("after:Treatment_of_Carcinoma_of_Nasal_Cavity", "Nasal cavity: later evidence", [NCSCC, SCURRY])),
    (NC, CHK_NC),
]

NAMES = {
    OV: ["EA3163", "MD Anderson phase II (induction)", "KCSG HN18-07", "SINTART 1", "SINTART 2", "HIT-SNT", "Patel 2014", "J-CROS 1402 HN", "SinocaRT (protocol)", "NCDB (Robin)", "DAHANCA sinonasal", "ESMO-EURACAN 2025", "REFCOR 2026", "UK 2024", "ARS 2025", "DAHANCA target volumes 2025"],
    ST: ["AJCC 8 and UICC TNM 9", "Rome classification (nasal vestibule)"],
    MX: ["JCOG1212 T4a", "JCOG1212 T4b", "Japanese registry (intra-arterial)", "Abu-Ghanem 2015 (elective neck RT)"],
    ET: ["REFCOR adenocarcinoma 2026", "NCDB (Vedula)", "Netherlands registry (ITAC)", "Binazzi 2015"],
    NC: ["Dutch nasal vestibule series", "Canali 2025 (neck)", "Italian ENT society 2024", "EUSICA/INSICA 2026", "NCDB nasal cavity (Issa)"],
}

NEWS = {
    OV: [
        "<b>Induction chemotherapy:</b> EA3163, the only randomised trial, closed early with 25 treated patients; orbit or skull base was preserved in 50% vs 15% (p=0.17), 2-year OS 90.0% vs 90.9%.",
        "<b>Response-directed treatment:</b> in undifferentiated carcinoma, 5-year disease-specific survival after a response was 81% with chemoradiotherapy vs 54% with surgery (retrospective).",
        "<b>Guidelines:</b> ESMO-EURACAN 2025 recommends postoperative RT for pT3-T4 or risk factors, IMRT as standard, and protons when the plan is better [II, B].",
        "<b>Protons and carbon ions:</b> the 2014 meta-analysis found better 5-year OS with particles than with photons (RR 1.51), from non-comparative studies; no randomised trial was found.",
        "<b>cN0 neck:</b> elective treatment lowered regional recurrence (5.9% vs 15%, OR 0.38); effect on survival uncertain.",
        "<b>Target volumes:</b> DAHANCA 2025 margins and elective levels are summarised under Treatment technique.",
    ],
    ST: [
        "<b>Edition:</b> AJCC 8th edition still applies in 2026; UICC TNM 9 has a chapter with the same T categories.",
        "<b>Change from the 7th edition:</b> N categories now include extranodal extension.",
        "<b>Nasal vestibule:</b> the New Rome T classification performed best in 609 patients; it is not part of TNM.",
    ],
    MX: [
        "<b>JCOG1212, T4a:</b> intra-arterial cisplatin with 70 Gy gave a 5-year OS of 71.9%; late grade 3 or higher toxicity 42.9%.",
        "<b>JCOG1212, T4b (2026):</b> 3-year OS 68.8%; without elective neck RT, 16 of 64 had a nodal recurrence.",
        "<b>Eyes:</b> in one series late anterior segment neovascularisation reached 31.4% at 5 years after this treatment.",
        "<b>cN0 neck in SCC:</b> elective RT lowered nodal recurrence (OR 0.16, 129 patients).",
    ],
    ET: [
        "<b>Adenocarcinoma, REFCOR 2026:</b> surgery alone for T1-T2N0 intestinal type with clear margins; RT to the tumour bed for T4; no elective neck treatment.",
        "<b>Adjuvant RT:</b> in the NCDB, survival was better only in T4 disease (56.9% vs 29.9%).",
        "<b>Netherlands 2008-2022:</b> 5-year OS 47.8% for intestinal-type adenocarcinoma.",
    ],
    NC: [
        "<b>Nasal vestibule, T1-T2:</b> brachytherapy gave better 3-year local control than external beam RT (95% vs 71%), with more ulcers; not randomised.",
        "<b>cN0 neck in vestibule cancer:</b> regional recurrence 10.4% in T1-T2 and 25.5% in T3-T4.",
        "<b>Nasal cavity SCC:</b> in the NCDB, survival did not differ between RT and surgery in early disease; surgery with RT was better in advanced disease.",
    ],
}

UNREADABLE = [
    "NCCN Head and Neck Cancers: needs a login; the NCCN doses printed in the original Maxillary sinus page could not be checked against the current version.",
    "Corrigendum (Eur J Cancer 2026;240:116713) to the New Rome validation: no text on PubMed, not open.",
    "SFRO 2025 radiotherapy recommendations (Cancer Radiother) and the French CTV proposal 2024: subscription; abstracts only.",
    "ICSNT 2024 and the European position paper on endoscopic management (Rhinology 2010): full text not read.",
    "ARS Appropriate Use Criteria 2025: abstract only.",
]

NO_RESULTS = [
    "SinocaRT (NCT05943119): randomised phase II dose painting after endoscopic surgery, 52 planned; protocol published 2026 (PubMed 42637259)",
    "NCT07281417: randomised phase II, cemiplimab with carboplatin and paclitaxel, 108 planned; open since September 2026 (UC Irvine trial page)",
    "NCT05027633 (I-NAPA): single-arm phase II, pembrolizumab, docetaxel and platinum, 35 planned; enrolling (Veeva CTV)",
    "NCT05925491: single-arm phase II, pembrolizumab, docetaxel and platinum in undifferentiated carcinoma, 28 planned; recruiting (MedPath, verified April 2026)",
    "EA3163: 2-year OS published as not mature; the authors announce a later survival report (PMC12165817)",
]

ERRORS = [
    "Maxillary_sinus, Risk Factors: woodworkers '500 times greater risk' of maxillary sinus carcinoma; meta-analysis RR 5.91 (case-control) and 1.61 (cohort) for sinonasal cancer, 29.43 for adenocarcinoma; https://pubmed.ncbi.nlm.nih.gov/25885319/ (box added)",
    "Maxillary_sinus, Combined Modality (Tennessee 2004): '18 pts'; abstract: 19 patients; https://pubmed.ncbi.nlm.nih.gov/15313865/ (box added)",
    "Maxillary_sinus, Adjuvant RT (Netherlands 2000): 5-year local control 65% vs 47% is given without the p value, which was not significant (p=0.58); the significant difference was OS, 60% vs 9%; https://pubmed.ncbi.nlm.nih.gov/10924968/",
    "Nasal_cavity (Gainesville 1999): 5-year local control 94% and CSS 94% are for T1-T2 only; overall 85% and 91%; https://pubmed.ncbi.nlm.nih.gov/10402517/ (box added)",
    "Nasal_cavity: 'definitive radiation therapy is preferred over surgery' is outdated; https://pubmed.ncbi.nlm.nih.gov/36189818/ and ESMO-EURACAN 2025 (box added)",
    "Ethmoid_sinuses, Management: definitive RT 'most appropriate' and wedged-field technique are outdated; ESMO-EURACAN 2025, https://pmc.ncbi.nlm.nih.gov/articles/PMC11889493/ (box added)",
    "Staging: the page stops at the AJCC 7th edition (box added)",
]
