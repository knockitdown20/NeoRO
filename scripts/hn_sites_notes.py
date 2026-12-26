"""What is new, and notes on the original text, for the pages written by gen_hn_sites.py.

NEW[page]: main findings; every figure here is also in a sourced box further down the same page.
NOTES[page]: points where the wikibook text differs from the paper it cites; P(pmid) links the abstract that was read.
"""
from hn_sites_common import hn


def P(pmid, label=None):
    return f'(<a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" class="external">{label or "PubMed " + str(pmid)}</a>)'


def U(url, label):
    return f'(<a href="{url}" class="external">{label}</a>)'


CAP_L = U("https://documents.cap.org/protocols/HN.Larynx_4.3.0.0.REL_CAPCP.docx", "CAP larynx protocol 4.3")
CAP_H = U("https://documents.cap.org/protocols/HN.HPV-Ind_Oropharynx_Hypopharynx_1.0.0.0.REL_CAPCP.pdf", "CAP hypopharynx protocol 1.0")
AJCC = U("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC staging systems in use, 2026")

R73 = "RTOG 73-03 is labelled “10-years; 1999”. The paper cited is from 1991 " + P(1993628) + "."
R73H = ("RTOG 73-03 is labelled “10-years; 1999”; the paper cited is from 1991. The site figures (hypopharynx 43%, supraglottic larynx 26%) "
        "look swapped: the abstract has 118 supraglottic cancers among 277 patients, which is 43% " + P(1993628) + ".")
E24954 = ("EORTC 24954: the alternating arm is described with three chemotherapy cycles and 40 Gy. The paper has four cycles and three courses of 20 Gy, 60 Gy in all. "
          "“5-year larynx preservation 30% vs 36%” is survival with a functional larynx (30.5% vs 36.2%) " + P(19176454) + ".")
SG = "The Singapore trial is given as 199 patients. Both reports say 119 were randomised, from August 1996 to February 2002 " + P(16012523) + "."
NORCT = ("“No randomized trials comparing surgery to RT to laser resection” is out of date: small trials exist, the latest being a comparison of laser surgery and RT "
         "in 60 men with T1a cancer, with voice as the endpoint " + P(25304787) + ".")
OLDSTAGE = "Only the seventh-edition node and stage tables are given. They have been out of date since 2018 " + AJCC + "."

NEW = {
    "Larynx/Overview": [
        "GORTEC 2000-01, 10 years: larynx preservation 70.3% with docetaxel-cisplatin-fluorouracil induction vs 46.5% with cisplatin-fluorouracil; no difference in overall survival.",
        "RTOG 91-11, 10 years: concurrent chemoradiotherapy preserved the most larynges (81.7%), while overall survival was 27.5% vs 38.8% with induction (HR 1.25, p=0.08).",
        "T4a disease: large registries favour laryngectomy over chemoradiotherapy (HR for death with chemoradiotherapy about 1.3). There is still no modern randomised comparison.",
        "SALTORL, the phase III trial of induction against concurrent chemoradiotherapy, has no results yet.",
    ],
    "Hypopharynx": [
        "EORTC 24891, 10 years: induction chemotherapy with RT for responders was non-inferior to immediate surgery for survival (HR 0.88).",
        "GORTEC 2000-01, 10 years: adding docetaxel to induction improved larynx preservation (70.3% vs 46.5%), not overall survival.",
        "Induction chemotherapy with a PD-1 inhibitor: single-arm phase II trials report larynx preservation from 70.0% to 93.3%, with different definitions and short follow-up. No randomised trial has reported on this endpoint.",
    ],
    "Larynx/Staging": [
        "The eighth edition of AJCC stays in force for the larynx in 2026.",
        "UICC ninth edition (2026) also accepts unequivocal extranodal extension on imaging as cN3; the eighth edition required clinical signs.",
    ],
    "Larynx/Glottis": [
        "Fractionation: a meta-analysis of randomised trials found fewer local failures with altered fractionation (HR 0.62). RTOG 95-12 alone was not significant (5-year local control 78% vs 70%, p=0.14).",
        "JCOG0701: 60 Gy in 25 fractions for T1 or 64.8 Gy in 27 for T2 narrowly missed non-inferiority to conventional fractionation at 3 years (79.9% vs 81.7% free of progression), and was similar at 7 years.",
        "Laser surgery or RT for T1a cancer: the one modern randomised trial has 60 patients and compared voice, too small to settle control or survival.",
        "Single vocal cord RT and SABR: good voice results in small studies. In one SABR series late necrosis occurred in 33% of patients who went on smoking and 6.9% of the others.",
    ],
    "Larynx/Supraglottis": [
        "Supraglottic cancer has very few randomised trials of its own; the larynx preservation trials that included it are on the " + hn("Larynx/Overview", "Overview") + " page.",
        "For early disease the comparisons of surgery with RT are registry studies, open to selection bias.",
        "Staging: only the seventh-edition tables stand in the original text; the current ones are linked in the staging box.",
    ],
    "Larynx/Subglottis": [
        "No randomised trial exists for subglottic cancer. The boxes below give the largest registry studies and series up to 2026.",
    ],
    "Oropharynx": [
        "De-escalation: in NRG-HN005 both 60 Gy arms did worse than 70 Gy with cisplatin (2-year progression-free survival 88.6% and 90.3% vs 98.1%), and the trial stopped for futility.",
        "Cetuximab in place of cisplatin gave worse results in four randomised trials of HPV-positive disease.",
        "Protons: two phase III trials published in 2026 disagree. The US trial reported better 5-year overall survival with protons (90.9% vs 81.0%, HR 0.58); TORPEdO found no late benefit.",
        "After transoral surgery: 50 Gy gave 94.9% and 60 Gy 90.2% progression-free survival at 54 months in E3311, a randomised phase II trial not designed to compare them. "
        "MC1675 had less chronic toxicity with 30-36 Gy (3% vs 11%), with a caution for pN2 with extranodal extension.",
        "Staging: a ninth version for HPV-associated oropharynx cancer applies from 1 January 2026; imaging-detected extranodal extension now raises the clinical N category.",
    ],
    "Oral_cavity": [
        "AREST (ASCO 2026): after adequate surgery for pT1-2 pN0 cancer with intermediate risk factors, RT improved 3-year locoregional recurrence-free survival (89.2% vs 80.9%, HR 0.52), not overall survival.",
        "OCAT, 10 years: adding chemotherapy or accelerating post-operative RT gave no overall gain; a possible benefit was limited to T3-T4 with N2-N3 and extranodal extension.",
        "Neck: elective dissection improves survival (Cochrane 2023, HR 0.64), and sentinel node biopsy was equivalent in two randomised trials.",
        "Resectable stage III-IV: long-term results of the Singapore trial favour surgery over chemoradiotherapy in the oral cavity (disease-specific survival 68% vs 12%, small numbers).",
        "Perioperative immunotherapy: oral cavity cancer made up about 60% of the patients in KEYNOTE-689.",
    ],
    "Unknown_primary": [
        "No randomised trial of treatment for unknown primary has been completed, so all comparisons below are retrospective.",
        "UK cohort 2026 (195 patients): involved-neck RT and mucosal RT had similar 5-year overall survival (80% vs 82%) and primary emergence (2.7% vs 0.8%), but more deaths from this cancer with neck-only RT (17.8% vs 5.7%).",
        "Guidelines differ on volumes: DAHANCA 2025 prefers unilateral RT that spares the mucosa unless there are bilateral nodes or N3 disease; the French 2025 reference generally treats both sides of the neck and the mucosa.",
        "Tongue-base mucosectomy finds the primary far more often in HPV-positive than in HPV-negative disease.",
    ],
}

NOTES = {
    "Larynx/Overview": [
        E24954,
        "The Singapore trial is dated 1996-2000. The paper gives August 1996 to February 2002 " + P(16012523) + ".",
        NORCT,
    ],
    "Hypopharynx": [
        R73H,
        "Prades trial: “2-year EFS 36% vs. 41%” is in the wrong order for “concurrent vs induction”. The abstract gives 36% for induction and 41% for concurrent chemoradiotherapy, and 71 patients, not 75 " + P(19449227) + ".",
        E24954,
        "“T4a and T4b are the same as for larynx” does not hold for T4a, which has its own list: thyroid or cricoid cartilage, hyoid bone, thyroid gland, oesophageal muscle, central compartment soft tissue. "
        "Oesophageal mucosa is T3, oesophageal muscle T4a " + CAP_H + ".",
        OLDSTAGE,
    ],
    "Larynx/Staging": [
        "Eighth edition pN2a is a single <i>ipsilateral</i> node of 3 cm or less with extranodal extension. A single contralateral node of any size with extension belongs to pN3b, where the list leaves it out " + CAP_L + ".",
        "“T-Stage unchanged from 7th edition” is not exact: subglottic T3 now includes the paraglottic space or inner cortex of the thyroid cartilage, and T4a is worded as the outer cortex " + CAP_L + ".",
    ],
    "Larynx/Glottis": [
        NORCT,
        "The trial headed “RTOG 95-12 / EORTC 22992” is registered and published as an RTOG trial only; no EORTC number was found " + P(25035199) + ".",
        "RTOG 95-12 is quoted from the 2006 abstract. The final figures are local control 78% vs 70%, disease-free survival 49% vs 40% and overall survival 72% vs 63% " + P(25035199) + ".",
        "MD Anderson 2003: the patients were treated in 1970-1998, not 1997-1998 " + P(12527044) + ".",
        "Amsterdam 1998: 383 patients were treated and 352 analysed " + P(9788401) + ".",
    ],
    "Larynx/Supraglottis": [R73, OLDSTAGE],
    "Larynx/Subglottis": [
        "“2006 Ocshner Clinic” (Garas) is a series from Wake Forest University " + P(16360814) + ".",
        "Florence 2000: 47%, 0% and 83% are disease-free survival at 5 years, not overall survival, which was 56.1% for all patients " + P(11195034) + ".",
        "MSKCC 1982: “5-year OS 70%” is a determinate cure rate (10 of 14 patients). The abstract has 3 of 16 patients in stage I-II and 13 of 16 in stage III-IV " + P(7125077) + ".",
        "Toronto 2002: local control with salvage was 81.4% (35 of 43), not 82% " + P(11955735) + ".",
    ],
    "Oropharynx": [
        "RTOG 0129 (2010): the text has 317 patients with HPV status, 83% HPV positive and 4.4 years of follow-up. The paper reports 323 patients, 63.8% HPV positive (206) and 4.8 years; "
        "82.4% is the 3-year overall survival of HPV-positive patients " + P(20530316) + ".",
        "De-ESCALaTE: headed “5 years” with “LR 16% vs 6%”. The paper gives 2-year results, and these figures are recurrence of any type " + P(30449623) + ".",
        SG,
        "MSKCC 1997, base of tongue: neck control at 5 and 10 years was 96% overall, 86% after RT alone and 100% after RT and neck dissection " + P(9276364) + ".",
        R73,
        "ORATOR: patients were randomised from August 2012 to June 2017, not 2012-2019 " + P(31416685) + ".",
        "University of Florida 2000, tonsil: called RT alone, but 141 of 400 patients had a planned neck dissection and 18 had chemotherapy " + P(10829041) + ".",
        "Colorado 2009, contralateral neck: called retrospective; the abstract says the 20 patients were prospectively treated " + P(19168295) + ".",
        "Mass General 2005, brachytherapy: the 40 patients had primary, unresected cancer; “primary or recurrent” describes the whole series of 122 " + P(15726587) + ".",
        "British Columbia 1999 (a doubt, the full text was not read): the text has no contralateral failure in N0; the abstract mentions two in N0 and two in N1 " + P(10435802) + ".",
        "Only the seventh-edition tables are given; the eighth edition replaced them in 2018, and version 9 applies to HPV-associated disease from January 2026 " + AJCC + ".",
    ],
    "Oral_cavity": [
        "DOSAK trial: “OS 72% vs 81%” is in the wrong order for “induction vs surgery alone”. Deaths were 18.6% after pre-operative chemoradiotherapy and 28% after surgery alone, so 81% belongs to the chemoradiotherapy arm " + P(7930766) + ".",
        SG,
        "Osaka HDR vs LDR brachytherapy: 77% and 76% are nodal control rates. Local control was 84% (LDR) and 87% (HDR) " + P(11516867) + ".",
        "Staging, eighth edition: T4a should also list tumours above 4 cm with depth of invasion above 10 mm, and T3 has the matching limit. cN3b needs clinically overt extranodal extension; imaging alone was not enough. Sources are in the staging box.",
        "Colorado, SEER: 5-year overall survival for other oral cavity sites is 64.7%, not 64.9% " + P(18041071) + ".",
        "Nancy (Centre Alexis Vautrin), buccal mucosa: 36 of the 42 patients had T1, T2 or T3 tumours, not T1 " + P(7673032) + ".",
        "Floor of mouth: Gustave-Roussy 5-year survival is 76%, not 75% " + P(11955737) + "; in the Roswell Park series 43 is the percentage with stage I or II, not the number of patients " + P(9243267) + ".",
    ],
    "Unknown_primary": [
        "Danish survey: the abstract gives 5-year overall survival 36% and mucosal emergence 19% (66 patients), about half in the head and neck and 24 in the lung or oesophagus. "
        "Comprehensive RT reduced locoregional failure; the difference in disease-specific survival was a trend (45% vs 28%, p=0.10), and distant metastases are not mentioned " + P(10799723) + ".",
        "Gainesville: persistent nodal disease was 13% and recurrent 10%, not 10% and 12% " + P(11316546) + ".",
        "Princess Margaret: the trend to better survival with treatment of mucosa and nodes disappeared after adjustment for nodal extent (p=0.18) " + P(7480823) + ".",
        "Memorial Sloan Kettering, IMRT: “2-year PFS 90%” is regional progression-free survival, and the “acute grade 1 57%, grade 2 43%” is xerostomia " + P(17980501) + ".",
        "Staging: the eighth-edition text is correct but out of date for EBV-positive disease (version 9, 2025) and HPV-positive disease (version 9, from 1 January 2026).",
    ],
}
