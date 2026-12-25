"""First-line treatment of epithelial ovarian, fallopian tube and primary peritoneal cancer: early-stage adjuvant
chemotherapy, surgery (primary and interval debulking, lymphadenectomy), HIPEC, first-line and maintenance chemotherapy,
intraperitoneal chemotherapy, antiangiogenic drugs, hormonal treatment of low-grade serous carcinoma.
Not here (other modules): PARP inhibitors, immunotherapy, recurrent disease, targeted low-grade therapy, radiotherapy.
Read at the sources in each entry, 25 Dec 2026."""
from neoro_lib import E, G, S, HTML, a, wiki, tag  # noqa: F401
from vvo_common import PL, GR, refs, sp  # noqa: F401

P = "Ovary/Epithelial_ovarian"


def C(authors, title, where, first, year, pmid=None, doi=None):
    """Citation line: authors, title, journal reference and links."""
    return f"{authors}. {title}. {where}." + sp(PL(title, first, year, pmid=pmid, doi=doi))


def pmc(n):
    return f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{n}/"


# ================================================================== early stage: surgery
MAGGIONI = E("Systematic lymphadenectomy in early stage (Italy)", "systematic pelvic and aortic lymphadenectomy vs lymph node sampling, epithelial ovarian cancer macroscopically confined to the pelvis", [
    "Randomised multicentre trial; 268 patients (138 lymphadenectomy, 130 sampling).",
    C("Maggioni A, Benedetti Panici P, Dell'Anna T, et al", "Randomised study of systematic lymphadenectomy in patients with epithelial ovarian cancer macroscopically confined to the pelvis", "Br J Cancer 2006;95(6):699-704", "Maggioni", 2006, pmid=16940979, doi="10.1038/sj.bjc.6603323"),
    ("Outcomes (lymphadenectomy vs sampling):", [
        "Positive nodes found in 22% vs 9%.",
        "PFS adjusted HR 0.72 (95% CI 0.46-1.14 in the results table; the abstract prints 0.46-1.21), p=0.16; OS adjusted HR 0.85 (0.49-1.47), p=0.56.",
    ]),
    "Toxicity: longer operating time and more transfusions with lymphadenectomy.",
    "Conclusion: systematic lymphadenectomy found more nodal metastases; no significant gain in PFS or OS, but the trial lacked the power to exclude a clinically important effect.",
], read=[("PMC full text", pmc(2360519))])

# ================================================================== early stage: adjuvant chemotherapy
ICON1_ACTION = E("ICON1 and ACTION, combined analysis (MRC/Italy and EORTC)", "platinum-based adjuvant chemotherapy vs observation until indicated, early-stage ovarian cancer after surgery", [
    "Two parallel randomised phase III trials analysed together; 925 patients (ICON1 477, ACTION 448): 465 chemotherapy, 460 observation.",
    C("Trimbos JB, Parmar M, Vergote I, et al (International Collaborative Ovarian Neoplasm 1 and European Organisation for Research and Treatment of Cancer Collaborators)", "International Collaborative Ovarian Neoplasm trial 1 and Adjuvant ChemoTherapy In Ovarian Neoplasm trial: two parallel randomized phase III trials of adjuvant chemotherapy in patients with early-stage ovarian carcinoma", "J Natl Cancer Inst 2003;95(2):105-112", "Trimbos", 2003),
    ("Outcomes (chemotherapy vs observation), median follow-up over 4 years:", [
        "OS HR 0.67 (95% CI 0.50-0.90), p=0.008; 5-year OS 82% vs 74%.",
        "Recurrence-free survival HR 0.64 (0.50-0.82), p=0.001; 5-year 76% vs 65% (difference 11%, 5-16).",
    ]),
    "Conclusion: platinum-based adjuvant chemotherapy improved overall and recurrence-free survival at 5 years.",
], read=[("University of East Anglia record", "https://research-portal.uea.ac.uk/en/publications/international-collaborative-ovarian-neoplasm-trial-1-and-adjuvant/")], tags=["Abstract only"])

ICON1_LONG = E("ICON1, 10-year results (ISRCTN and EudraCT numbers not read)", "immediate adjuvant chemotherapy (mostly single-agent carboplatin) vs no immediate chemotherapy", [
    "Randomised phase III; 477 women (241 vs 236), 84 centres in five countries, August 1991 - January 2000.",
    C("Collinson F, Qian W, Fossati R, et al", "Optimal treatment of early-stage ovarian cancer", "Ann Oncol 2014;25(6):1165-1171", "Collinson", 2014, pmid=24631948, doi="10.1093/annonc/mdu116"),
    ("Outcomes (chemotherapy vs none), median follow-up 10 years:", [
        "OS HR 0.71 (95% CI 0.52-0.98), p=0.04. 10-year OS 73% vs 64%.",
        "Recurrence-free survival HR 0.69 (0.51-0.94), p=0.02; 10-year 70% vs 60%.",
        "High-risk stage I: OS HR 0.52 (0.33-0.81), p=0.004, 10-year 74% vs 56%; RFS HR 0.48 (0.31-0.73), p&lt;0.001. Low or intermediate risk: OS HR 0.91 (0.49-1.69), 10-year 80% vs 78%; RFS HR 0.92 (0.52-1.64). Interaction p=0.15 for OS and 0.075 for RFS.",
    ]),
    "Conclusion: the benefit of adjuvant chemotherapy persisted at 10 years and was larger in high-risk disease; the authors recommend single-agent carboplatin.",
], read=[("PMC full text", pmc(4037858))])

ACTION_LONG = E("EORTC-ACTION, long-term results (EORTC)", "at least four cycles of platinum-based adjuvant chemotherapy vs observation, early-stage ovarian cancer; analysis by completeness of surgical staging", [
    "Randomised phase III; 448 patients. First analysis at median 5.5 years: better recurrence-free but not overall survival.",
    C("Trimbos B, Timmers P, Pecorelli S, et al", "Surgical staging and treatment of early ovarian cancer: long-term analysis from a randomized trial", "J Natl Cancer Inst 2010;102(13):982-987", "Trimbos", 2010, pmid=20445161, doi="10.1093/jnci/djq149"),
    ("Outcomes, median follow-up 10.1 years:", [
        "OS with optimal (complete) vs non-optimal surgical staging, within the chemotherapy arm: HR of death 1.89 (95% CI 0.99-3.60) for non-optimal staging, p=0.05. In the observation arm, 40 of 147 non-optimally staged patients died of ovarian cancer (27%) vs 7 of 75 optimally staged (9%).",
    ]),
    "Conclusion: complete surgical staging was linked to better outcome, and the benefit of adjuvant chemotherapy appeared limited to patients with non-optimal staging.",
], read=[("Erasmus University repository", "https://repub.eur.nl/pub/20678")], tags=["Abstract only"])

COCHRANE_EARLY = E("Cochrane review, adjuvant chemotherapy in early stage (2015)", "platinum-based adjuvant chemotherapy vs observation, FIGO stage I-IIa epithelial ovarian cancer", [
    "Meta-analysis; five randomised trials, 1277 women (four trials in the meta-analyses).",
    C("Lawrie TA, Winter-Roach BA, Heus P, Kitchener HC", "Adjuvant (post-surgery) chemotherapy for early stage epithelial ovarian cancer", "Cochrane Database Syst Rev 2015;(12):CD004706", "Lawrie", 2015, doi="10.1002/14651858.CD004706.pub5"),
    ("Outcomes (chemotherapy vs observation):", [
        "5-year OS HR 0.71 (95% CI 0.53-0.93; 1008 women, 3 trials); 10-year OS HR 0.72 (0.57-0.92; 925 women, 2 trials).",
        "5-year PFS HR 0.67 (0.53-0.84; 1170 women, 4 trials); 10-year PFS HR 0.67 (0.53-0.83).",
    ]),
    "Conclusion: high-certainty evidence that adjuvant platinum-based chemotherapy prolongs survival; whether low- and intermediate-risk disease gains as much as high-risk disease is uncertain, and treatment of lower-risk disease should be individualised.",
], read=[("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004706.pub5/pdf/CDSR/CD004706/CD004706_abstract.pdf"),
         ("Cochrane summary", "https://www.cochrane.org/evidence/CD004706_post-surgery-adjuvant-chemotherapy-early-stage-epithelial-ovarian-cancer")])

GOG157 = E("GOG 157 (USA)", "carboplatin-paclitaxel x3 vs x6 cycles, surgically staged high-risk early-stage ovarian cancer", [
    "Randomised phase III; 457 patients, 427 eligible; 69% stage I. Carboplatin AUC 7.5 and paclitaxel 175 mg/m2 over 3 h every 21 days.",
    C("Bell J, Brady MF, Young RC, et al", "Randomized phase III trial of three versus six cycles of adjuvant carboplatin and paclitaxel in early stage epithelial ovarian carcinoma: a Gynecologic Oncology Group study", "Gynecol Oncol 2006;102(3):432-439", "Bell", 2006, pmid=16860852),
    ("Outcomes (6 vs 3 cycles), median follow-up 6.8 years:", [
        "Recurrence HR 0.761 (95% CI 0.51-1.13), p=0.18; 5-year recurrence 20.1% vs 25.4%.",
        "OS HR 1.02 (0.662-1.57).",
    ]),
    "Toxicity: grade 3-4 neurotoxicity 11% vs 2% (6 vs 3 cycles; p&lt;0.01), more severe anaemia and granulocytopenia with 6 cycles. Staging was incomplete or poorly documented in 29%.",
    "Conclusion: three further cycles added toxicity without significantly reducing recurrence.",
], read=[("PubMed abstract", "https://www.pubmed.gov/16860852/"), ("LILACS/MEDLINE record", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-16860852")], tags=["Abstract only"])

GOG175 = E("GOG 175 (USA; NCT00003644)", "carboplatin-paclitaxel x3, then weekly low-dose paclitaxel for 24 weeks vs observation, completely resected high-risk early stage (IA/B grade 3 or clear cell, IC, II)", [
    "Randomised phase III; 571 enrolled, 542 analysed.",
    C("Mannel RS, Brady MF, Kohn EC, et al", "A randomized phase III trial of IV carboplatin and paclitaxel x 3 courses followed by observation versus weekly maintenance low-dose paclitaxel in patients with early-stage ovarian carcinoma: a Gynecologic Oncology Group study", "Gynecol Oncol 2011;122(1):89-94", "Mannel", 2011, pmid=21529904, doi="10.1016/j.ygyno.2011.03.013"),
    ("Outcomes (maintenance vs observation), median follow-up 6.7 years:", [
        "5-year recurrence 20% vs 23%; HR 0.807 (95% CI 0.565-1.15).",
        "5-year OS 85.4% vs 86.2%; HR 0.781 (95% CI 0.522-1.17), p=0.23.",
    ]),
    "Toxicity: more grade 2 or worse neuropathy, infection or fever and skin events with maintenance (p&lt;0.001).",
    "Conclusion: maintenance low-dose paclitaxel did not significantly prolong the recurrence-free interval.",
], read=[("PMC full text", pmc(3110746))])

YOUNG1990 = E("GOG and Ovarian Cancer Study Group trials (USA)", "trial 1: melphalan vs observation (well or moderately differentiated stage I); trial 2: melphalan vs a single dose of intraperitoneal 32P (poorly differentiated stage I or limited stage II)", [
    "Two randomised trials with comprehensive staging; 81 and 141 patients.",
    C("Young RC, Walton LA, Ellenberg SS, et al", "Adjuvant therapy in stage I and stage II epithelial ovarian cancer. Results of two prospective randomized trials", "N Engl J Med 1990;322(15):1021-1027", "Young", 1990),
    ("Outcomes at 5 years:", [
        "Trial 1: no significant difference in disease-free or overall survival.",
        "Trial 2: disease-free survival 80% in both arms; OS 81% (melphalan) vs 78% (32P), p=0.48.",
    ]),
    "Conclusion: comprehensive staging identifies patients who can be followed without adjuvant chemotherapy.",
], read=[("OSTI abstract", "https://www.osti.gov/biblio/6809181")], tags=["Abstract only"])

BOLIS = E("GICOG trials (Italy)", "trial I: cisplatin vs no further treatment; trial II: cisplatin vs intraperitoneal 32P, stage I", [
    "Trial I: stage IA-IB; trial II: stage IA-IB and IC. Two randomised trials; 271 patients, 1983-1990.",
    C("Bolis G, Colombo N, Pecorelli S, et al", "Adjuvant treatment for early epithelial ovarian cancer: results of two randomised clinical trials comparing cisplatin to no further treatment or chromic phosphate (32P)", "Ann Oncol 1995;6(9):887-893", "Bolis", 1995, pmid=8624291, doi="10.1093/oxfordjournals.annonc.a059355"),
    ("Outcomes:", [
        "Trial I: relapse HR 0.35 (95% CI 0.14-0.89), p=0.028, in favour of cisplatin. Trial II: relapse HR 0.39 (0.19-0.77), p=0.007, in favour of cisplatin over 32P.",
        "5-year OS: trial I 88% (cisplatin) vs 82%; trial II 81% (cisplatin) vs 79% (32P); neither significant.",
    ]),
    "Conclusion: cisplatin significantly reduced relapse; its effect on survival remained unclear.",
], read=[("PubMed abstract", "https://www.pubmed.gov/8624291/"), ("University of Milano-Bicocca repository", "https://boa.unimib.it/handle/10281/27502")], tags=["Abstract only"])

GOG95 = E("GOG 95 (USA)", "intraperitoneal 32P vs intravenous cyclophosphamide-cisplatin, high-risk early stage without visible residual tumour", [
    "Randomised phase III; 251 randomised, 229 analysed (110 vs 119).",
    C("Young RC, Brady MF, Nieberg RK, et al", "Adjuvant treatment for early ovarian cancer: a randomized phase III trial of intraperitoneal 32P or intravenous cyclophosphamide and cisplatin--a gynecologic oncology group study", "J Clin Oncol 2003;21(23):4350-4355", "Young", 2003, pmid=14645424),
    ("Outcomes (32P vs chemotherapy):", ["10-year cumulative recurrence 35% (95% CI 27-45) vs 28% (21-38); recurrence rate 29% lower with chemotherapy, p=0.15.", "Death rate 17% lower with chemotherapy, not significant."]),
    "Toxicity: with 32P, inadequate distribution in 7% and small-bowel perforation in 3%.",
    "Conclusion: the authors preferred platinum combinations as adjuvant treatment.",
], read=[("LILACS/MEDLINE record", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-14645424")], tags=["Abstract only"])

# ================================================================== advanced: primary vs interval debulking
EORTC55971 = E("EORTC 55971 / NCIC OV13 (NCT00003636)", "neoadjuvant chemotherapy (NACT) and interval debulking (IDS) vs primary debulking (PDS) then chemotherapy, stage IIIC-IV", [
    "Randomised phase III, non-inferiority; 670 randomised, 632 eligible and treated.",
    C("Vergote I, Trope C, Amant F, et al", "Neoadjuvant chemotherapy or primary surgery in stage IIIC or IV ovarian cancer", "N Engl J Med 2010;363(10):943-953", "Vergote", 2010, pmid=20818904, doi="10.1056/NEJMoa0908806"),
    ("Outcomes (NACT-IDS vs PDS):", [
        "OS HR 0.98 (90% CI 0.84-1.13), p=0.01 for non-inferiority; progression HR 1.01 (90% CI 0.89-1.15).",
        "Residual tumour 1 cm or less after IDS 80.6% vs 41.6% after PDS. Complete resection was the strongest predictor of survival in both arms.",
    ]),
    "Toxicity: postoperative adverse events and deaths tended to be more frequent after primary debulking.",
    "Conclusion: neoadjuvant chemotherapy with interval debulking was not inferior to primary debulking in bulky stage IIIC-IV disease.",
], read=[("Erasmus University repository", "https://repub.eur.nl/pub/33048")], tags=["Abstract only"])

CHORUS = E("CHORUS (UK and New Zealand; ISRCTN74802813)", "primary chemotherapy x3, surgery, chemotherapy x3 vs primary surgery then chemotherapy x6, stage III-IV", [
    "Randomised phase III, open-label, non-inferiority (margin 1.18); 552 randomised at 87 hospitals, March 2004 - August 2010; 274 vs 276 analysed.",
    C("Kehoe S, Hook J, Nankivell M, et al", "Primary chemotherapy versus primary surgery for newly diagnosed advanced ovarian cancer (CHORUS): an open-label, randomised, controlled, non-inferiority trial", "Lancet 2015;386(9990):249-257", "Kehoe", 2015, pmid=26002111, doi="10.1016/S0140-6736(14)62223-6"),
    ("Outcomes (primary chemotherapy vs primary surgery), 451 deaths by May 2014:", [
        "OS HR 0.87 (95% CI 0.72-1.05; upper bound of the one-sided 90% CI 0.98): non-inferior; median OS 24.1 vs 22.6 months.",
    ]),
    "Toxicity (primary chemotherapy vs primary surgery): grade 3-4 postoperative events 14% vs 24% (p=0.0007); death within 28 days of surgery &lt;1% (1) vs 6% (14) (p=0.001).",
    "Conclusion: survival with primary chemotherapy was non-inferior to primary surgery.",
], read=[("PubMed abstract", "https://www.pubmed.gov/26002111/")], tags=["Abstract only"])

POOLED = E("Pooled analysis of EORTC 55971 and CHORUS", "NACT-IDS vs PDS, individual patient data", [
    "Per-protocol pooled analysis of two randomised trials; 1220 women (608 vs 612).",
    C("Vergote I, Coens C, Nankivell M, et al", "Neoadjuvant chemotherapy versus debulking surgery in advanced tubo-ovarian cancers: pooled analysis of individual patient data from the EORTC 55971 and CHORUS trials", "Lancet Oncol 2018;19(12):1680-1687", "Vergote", 2018),
    ("Outcomes (NACT vs PDS), median follow-up 7.6 years:", [
        "Median OS 27.6 vs 26.9 months; HR 0.97 (95% CI 0.86-1.09), p=0.586.",
        "Stage IV: median OS 24.3 vs 21.2 months, HR 0.76 (0.58-1.00), p=0.048; median PFS 10.6 vs 9.7 months, HR 0.77 (0.59-1.00), p=0.049.",
    ]),
    "Conclusion: long-term survival was similar overall; stage IV disease did better with neoadjuvant chemotherapy.",
], read=[("University of Birmingham record", "https://research.birmingham.ac.uk/en/publications/neoadjuvant-chemotherapy-versus-debulking-surgery-in-advanced-tub")], tags=["Abstract only"])

SCORPION = E("SCORPION (Italy; NCT01461850)", "primary debulking vs neoadjuvant chemotherapy and interval debulking, stage IIIC-IV with high tumour load at laparoscopy", [
    "Randomised phase III, superiority of NACT for PFS and postoperative complications; 171 patients (84 vs 87).",
    C("Fagotti A, Ferrandina MG, Vizzielli G, et al", "Randomized trial of primary debulking surgery versus neoadjuvant chemotherapy for advanced epithelial ovarian cancer (SCORPION-NCT01461850)", "Int J Gynecol Cancer 2020;30(11):1657-1664", "Fagotti", 2020, doi="10.1136/ijgc-2020-001640"),
    ("Outcomes (PDS vs NACT-IDS), median follow-up 59 months:", [
        "Median PFS 15 vs 14 months; HR (NACT vs PDS) 1.05 (95% CI 0.77-1.44), p=0.73.",
        "Median OS 41 vs 43 months; HR 1.12 (0.76-1.65), p=0.56.",
        "No residual disease 47.6% vs 77.0% in the abstract (the results section prints 67.0%).",
    ]),
    "Toxicity: major postoperative complications 25.9% vs 7.6% (p=0.0001); postoperative deaths 8.3% vs 0% (p=0.006).",
    "Conclusion: same PFS and OS, with fewer major complications after neoadjuvant chemotherapy.",
], read=[("Int J Gynecol Cancer full text", "https://ijgc.bmj.com/content/30/11/1657.full")])

JCOG0602 = E("JCOG0602 (Japan; UMIN000000523)", "neoadjuvant chemotherapy (NACT) arm vs primary debulking (PDS) arm, stage III-IV ovarian, tubal and peritoneal cancer", [
    "Randomised phase III, non-inferiority (HR margin 1.161); 301 randomised (152 vs 149), 2006-2011.",
    C("Onda T, Satoh T, Ogawa G, et al", "Comparison of survival between primary debulking surgery and neoadjuvant chemotherapy for stage III/IV ovarian, tubal and peritoneal cancers in phase III randomised trial", "Eur J Cancer 2020;130:114-125", "Onda", 2020, doi="10.1016/j.ejca.2020.02.020"),
    ("Outcomes (NACT vs PDS):", [
        "Median OS 44.3 vs 49.0 months; HR 1.052 (90.8% CI 0.835-1.326), one-sided non-inferiority p=0.24: non-inferiority not shown.",
        "Median PFS 16.4 vs 15.1 months; HR 0.96 (95% CI 0.75-1.23).",
        "Complete resection at primary surgery only 12% (17/147); residual tumour below 1 cm in 37% (55/147), rising to 63% (92/147) when interval surgery in that arm is counted, vs 82% (107/130) at interval surgery in the NACT arm.",
    ]),
    "Conclusion: non-inferiority of neoadjuvant chemotherapy was not confirmed, so it may not always replace primary surgery.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-ejca-2020-02-020")], tags=["Abstract only"])

TRUST = E("TRUST / AGO-OVAR OP.7 / ENGOT-ov33 (international; NCT02828618)", "primary cytoreductive surgery (PCS) then chemotherapy x6 vs neoadjuvant chemotherapy x3, interval surgery (ICS), chemotherapy x3, stage IIIB-IVB judged resectable, at quality-assured centres", [
    "Randomised phase III; 796 enrolled August 2016 - June 2019, intention-to-treat analysis 688 (345 vs 343); centres did at least 36 primary cytoreductions a year with at least 50% complete resection. Primary endpoint OS. About 31% stage IV; bevacizumab at any time 65% vs 59%, PARP inhibitor 25% vs 30%.",
    "Mahner S, et al. ASCO Annual Meeting 2025, abstract LBA5500. No journal publication was found by 25 December 2026.",
    ("Outcomes (PCS vs ICS), median follow-up 75 months for OS and 47 months for PFS:", [
        "Median OS 54.3 vs 48.3 months; HR 0.89 (95% CI 0.74-1.08), p=0.24 (primary endpoint not met).",
        "Median PFS 22.1 vs 19.7 months; HR 0.80 (0.66-0.96), p=0.018.",
        "Stage III: OS HR 0.84 (0.66-1.06), PFS HR 0.73 (0.58-0.91). Completely resected: median OS 67.0 vs 55.0 months, HR 0.80 (0.63-1.00), p=0.0521; PFS HR 0.69 (0.56-0.86).",
        "Complete resection of operated patients 70% vs 85%.",
    ]),
    "Toxicity: surgical morbidity 18% vs 12%; 30-day mortality 0.9% vs 0.7%.",
    "Conclusion: primary surgery did not significantly prolong overall survival; progression-free survival was longer, with low postoperative mortality in both arms.",
], read=[("ASCO 2025 slides, LMU Munich", "https://cdn.lmu-klinikum.de/24f75a6b0ab7efdc/12ce1f5da8f1/LBA5500_Mahner_TRUST_ASCO_2025.pdf"),
         ("ASCO Post, July 2025", "https://ascopost.com/news/july-2025/upfront-radical-cytoreductive-surgery-extends-progression-free-survival-in-advanced-ovarian-cancer")], tags=["Congress report only"])

COCHRANE_NACT = E("Cochrane review, neoadjuvant chemotherapy (July 2026 update)", "NACT before surgery vs surgery then chemotherapy, advanced epithelial ovarian cancer", [
    "Meta-analysis; seven randomised trials, 2650 women, five trials (2380 participants) pooled; search to 9 October 2025.",
    C("Elderfield C, Shawky M, Beazley R, Choudhary C, Coleridge SL, Bryant A, Morrison J", "Neoadjuvant chemotherapy before surgery versus surgery followed by chemotherapy for initial treatment in advanced epithelial ovarian cancer", "Cochrane Database Syst Rev 2026;(7):CD005343", "Elderfield", 2026, pmid=42522792, doi="10.1002/14651858.CD005343.pub8"),
    ("Outcomes (NACT vs primary surgery):", [
        "OS HR 1.00 (95% CI 0.91-1.10), I2 2%; PFS HR 1.03 (0.92-1.15), I2 34%.",
        "Postoperative death RR 0.25 (0.10-0.63; 2201 participants); grade 3 or worse surgical adverse events RR 0.34 (0.14-0.82; 3 trials, 1094 participants, I2 82%).",
    ]),
    "The February 2025 version (before the later trial data; Shawky, pub7) gave OS HR 0.96 (0.86-1.08; 4 trials, 1692 participants).",
    "Conclusion: little or no difference in survival; neoadjuvant chemotherapy reduces postoperative deaths and serious surgical complications.",
], read=[("Newcastle University record", "https://eprints.ncl.ac.uk/313404"),
         ("Cochrane summary", "https://www.cochrane.org/evidence/CD005343_does-giving-chemotherapy-surgery-improve-survival-or-quality-life-women-advanced-epithelial-ovarian"),
         ("2025 version, OCRA Research Exchange", "https://researchexchange.ocrahope.org/papers/14651858-cd005343-pub7")], tags=["Abstract only"])

MA_NACT = E("Other meta-analyses of randomised trials including TRUST", "NACT-IDS vs PDS", [
    C("Tius V, Vizzielli G, et al", "Surgical timing in advanced ovarian cancer during the TRUST trial era: A systematic review, meta-analysis and study-level meta-regression of randomized controlled trials", "Eur J Surg Oncol 2026;52(2):111355", "Tius", 2025, doi="10.1016/j.ejso.2025.111355")
    + " 2303 patients: OS HR 0.95 (95% CI 0.87-1.04), p=0.26; PFS HR 0.94 (0.85-1.03), p=0.16; with NACT more complete cytoreduction (OR 3.84, 2.14-6.91), fewer postoperative complications (OR 0.37, 0.18-0.79) and deaths (OR 0.23, 0.09-0.57). The abstract read does not state which arm is the reference for the survival HRs.",
    C("Ronsini C, Cucinella G, Solazzo MC, et al", "Primary Debulking Surgery Versus Neoadjuvant Chemotherapy in Advanced Ovarian Cancer: A Meta-Analysis of All Randomized Clinical Trials with Subgroup Analysis by Patient Profile", "Oncol Res 2026;34(5):3", "Ronsini", 2026, doi="10.32604/or.2026.074934")
    + " Five phase III trials, 2296 patients: OS RR 0.99 (0.94-1.03), p=0.55; disease-free survival RR 0.98 (0.95-1.02).",
    "Conclusion: no significant survival difference between the two strategies in either analysis.",
], read=[("OCRA Research Exchange abstract (Tius)", "https://researchexchange.ocrahope.org/papers/j-ejso-2025-111355"),
         ("Oncology Research (Ronsini)", "https://www.sciopen.com/article/10.32604/or.2026.074934?issn=0965-0407")], tags=["Abstract only"])

# ================================================================== number of NACT cycles
CHRONO = E("CHRONO (GINECO, France; NCT03579394)", "delayed interval surgery after 6 neoadjuvant cycles vs interval surgery after 3 cycles, stage IIIB-IVA high-grade ovarian cancer", [
    "Randomised; 209 patients (106 vs 103), primary endpoint disease-free survival. Phase not stated in the reports read.",
    "Classe JM, Ferron G, et al. ASCO Annual Meeting 2026. J Clin Oncol 2026;44(suppl 16):abstract 5505.",
    ("Outcomes (6 vs 3 cycles), median follow-up 40.4 months:", [
        "Median DFS 23.4 vs 20.2 months; HR 0.88 (95% CI 0.63-1.24), p=0.48.",
        "Median OS 60.0 (95% CI 44.4-not evaluable) vs 50.5 months (45.5-64.2); HR 0.83 (0.54-1.28), p=0.39.",
        "Complete resection 90.0% vs 83.2%.",
    ]),
    "Toxicity: major postoperative complications within 30 days 11% vs 5% (p=0.11); no postoperative deaths.",
    "Conclusion: delaying surgery to after six cycles did not improve disease-free survival.",
], read=[("CancerNetwork, May 2026", "https://www.cancernetwork.com/view/six-nact-cycles-before-surgery-fail-to-improve-dfs-in-advanced-ovarian-cancer"),
         ("HMP Global Learning Network", "https://www.hmpgloballearningnetwork.com/site/onc/news/delayed-interval-surgery-after-extended-neoadjuvant-chemotherapy-does-not-improve")], tags=["Congress report only"])

COADA = E("Meta-analysis: number of neoadjuvant cycles", "3 or fewer vs more than 3 cycles before interval debulking", [
    "22 studies, 7005 patients. "
    + C("Coada CA, Perrone AM, et al", "Optimal number of neoadjuvant chemotherapy cycles prior to interval debulking surgery in advanced epithelial ovarian cancer: a systematic review and meta-analysis of progression-free survival and overall survival", "J Gynecol Oncol 2023;34:e82", "Coada", 2023, doi="10.3802/jgo.2023.34.e82"),
    "Outcomes: more than 3 cycles was associated with significantly shorter OS and a trend to shorter PFS (HRs not in the abstract read).",
    "Conclusion: the evidence does not settle the optimal number of cycles.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/jgo-2023-34-e82")], tags=["Abstract only", "No randomised trials included"])

# ================================================================== interval debulking after suboptimal primary surgery
EORTC55865 = E("EORTC 55865", "interval debulking after 3 cycles of cisplatin-cyclophosphamide vs no interval surgery, residual disease over 1 cm after primary surgery", [
    "Randomised phase III; 319 randomised, 278 evaluable (140 vs 138).",
    C("van der Burg ME, van Lent M, Buyse M, et al", "The effect of debulking surgery after induction chemotherapy on the prognosis in advanced epithelial ovarian cancer", "N Engl J Med 1995;332(10):629-634", "van der Burg", 1995, pmid=7845426),
    ("Outcomes (interval surgery vs none):", [
        "2-year survival 56% vs 46%; median survival 6 months longer; risk of death reduced by 33% (95% CI 10-50), p=0.008. PFS also longer (p=0.01).",
    ]),
    "Conclusion: interval debulking prolonged progression-free and overall survival.",
], read=[("Erasmus University repository", "https://repub.eur.nl/pub/8565")], tags=["Abstract only"])

GOG152 = E("GOG 152 (USA)", "secondary (interval) cytoreduction after 3 of 6 cycles of cisplatin-paclitaxel vs chemotherapy alone, residual disease over 1 cm after maximal primary surgery", [
    "Randomised phase III; 550 enrolled, 424 eligible randomised (216 vs 208).",
    C("Rose PG, Nerenstone S, Brady MF, et al", "Secondary surgical cytoreduction for advanced ovarian carcinoma", "N Engl J Med 2004;351(24):2489-2497", "Rose", 2004, doi="10.1056/NEJMoa041125"),
    ("Outcomes (surgery vs none):", [
        "Progression or death RR 1.07 (95% CI 0.87-1.31), p=0.54; death RR 0.99 (0.79-1.24), p=0.92.",
    ]),
    "Conclusion: no benefit from secondary cytoreduction when primary surgery had been maximal.",
], read=[("Ovid record, N Engl J Med", "https://www.ovid.com/journals/nejm/pdf/10.1056/nejmoa041125~secondary-surgical-cytoreduction-for-advanced-ovarian")], tags=["Abstract only"])

COCHRANE_IDS = E("Cochrane review, interval debulking (CD006014)", "interval debulking plus chemotherapy vs chemotherapy alone after primary surgery", [
    "Meta-analysis; three randomised trials, 781 women (EORTC 55865, GOG 152, and the West Midlands trial of Redman 1994: 86 randomised, 79 evaluated).",
    C("Tangjitgamol S, Manusirivithaya S, Laopaiboon M, Lumbiganon P, Bryant A", "Interval debulking surgery for advanced epithelial ovarian cancer", "Cochrane Database Syst Rev 2013;(4):CD006014", "Tangjitgamol", 2013),
    ("Outcomes (interval surgery vs none):", [
        "OS HR 0.80 (95% CI 0.61-1.06), I2 58%; PFS HR 0.88 (0.57-1.33; 2 trials).",
        "OS where primary surgery was by general surgeons or less extensive: HR 0.68 (0.53-0.87; 2 trials, 357 women); by gynaecological oncologists: HR 0.99 (0.79-1.24; GOG 152).",
    ]),
    "Conclusion: benefit seen only where the first operation had not been maximal or not done by gynaecological oncologists.",
], read=[("PMC full text", pmc(4161115))])

# ================================================================== lymphadenectomy, laparoscopy, minimally invasive surgery
LION = E("LION / AGO-OVAR OP.3 (international)", "systematic pelvic and para-aortic lymphadenectomy vs none, stage IIB-IV, complete macroscopic resection, clinically negative nodes", [
    "Randomised phase III (randomisation during surgery); 647 patients (323 vs 324), December 2008 - January 2012; median 57 nodes removed.",
    C("Harter P, Sehouli J, Lorusso D, et al", "A Randomized Trial of Lymphadenectomy in Patients with Advanced Ovarian Neoplasms", "N Engl J Med 2019;380(9):822-832", "Harter", 2019, pmid=30811909),
    ("Outcomes (lymphadenectomy vs none):", [
        "Median OS 65.5 vs 69.2 months; HR 1.06 (95% CI 0.83-1.34), p=0.65.",
        "Median PFS 25.5 months in both arms; HR 1.11 (0.92-1.34), p=0.29.",
    ]),
    "Toxicity: repeat laparotomy 12.4% vs 6.5% (p=0.01); 60-day mortality 3.1% vs 0.9% (p=0.049).",
    "Conclusion: lymphadenectomy after complete resection with normal nodes gave no survival gain and more postoperative complications.",
], read=[("LMU Munich repository", "https://epub.ub.uni-muenchen.de/80456")], tags=["Abstract only"])

PANICI = E("Italian-led lymphadenectomy trial", "systematic aortic and pelvic lymphadenectomy vs resection of bulky nodes only, optimally debulked stage IIIB-C and IV", [
    "Randomised; 427 eligible patients (216 vs 211).",
    C("Benedetti Panici P, Maggioni A, Hacker N, et al", "Systematic aortic and pelvic lymphadenectomy versus resection of bulky nodes only in optimally debulked advanced ovarian cancer: a randomized clinical trial", "J Natl Cancer Inst 2005;97(8):560-566", "Benedetti Panici", 2005, pmid=15840878, doi="10.1093/jnci/dji102"),
    ("Outcomes (systematic vs bulky nodes only), median follow-up 68.4 months:", [
        "PFS HR 0.75 (95% CI 0.59-0.94), p=0.01; median 29.4 vs 22.4 months; 5-year 31.2% vs 21.6%.",
        "OS HR 0.97 (0.74-1.29), p=0.85; median 58.7 vs 56.3 months; 5-year 48.5% vs 47%.",
    ]),
    "Toxicity: longer operation (300 vs 210 min) and more transfusions (72% vs 59%).",
    "Conclusion: longer progression-free but not overall survival; LION, with complete resection required, did not reproduce the PFS gain.",
], read=[("Sapienza University repository", "https://iris.uniroma1.it/handle/11573/78084")], tags=["Abstract only"])

RUTTEN = E("LapOvCa (Netherlands)", "diagnostic laparoscopy before planned primary cytoreduction vs immediate laparotomy, suspected advanced ovarian cancer", [
    "Randomised; 201 patients (102 vs 99).",
    C("Rutten MJ, et al", "Laparoscopy to Predict the Result of Primary Cytoreductive Surgery in Patients With Advanced Ovarian Cancer: A Randomized Controlled Trial", "J Clin Oncol 2017;35(6):613-621", "Rutten", 2017),
    ("Outcomes (laparoscopy vs primary laparotomy):", [
        "Futile laparotomy (residual disease over 1 cm) 10% vs 39%; RR 0.25 (95% CI 0.13-0.47), p&lt;0.001. Primary cytoreduction done in 62% vs 94%.",
    ]),
    "Conclusion: laparoscopy reasonably reduced the number of futile laparotomies.",
], read=[("Utrecht University repository", "https://dspace.library.uu.nl/handle/1874/349481")], tags=["Abstract only"])

LANCE = E("LANCE (GOG 3043 and international; NCT04575935)", "minimally invasive (MIS) vs open interval debulking after neoadjuvant chemotherapy, stage IIIC-IV", [
    "Randomised phase III non-inferiority trial; the lead-in feasibility phase is reported: 100 patients (49 vs 51), September 2020 - February 2023.",
    C("Rauh-Hain JA, Melamed A, Pareja R, et al", "Laparoscopic Cytoreduction After Neoadjuvant Chemotherapy in High-Grade Epithelial Ovarian Cancer: A LANCE Randomized Clinical Trial", "JAMA Netw Open 2024;7(11):e2446325", "Rauh-Hain", 2024, pmid=39570589, doi="10.1001/jamanetworkopen.2024.46325"),
    ("Outcomes of the pilot (MIS vs laparotomy):", [
        "Complete gross resection 88% (42/48) vs 83% (39/47). Conversion from MIS to laparotomy 12.5% (6/48; 95% CI 4.7-25.2).",
    ]),
    "Conclusion: the full trial is feasible; survival results are awaited, with accrual to the phase III part ongoing at the 2024 report.",
], read=[("PMC full text", pmc(11582931))], tags=["Early results only"])


# ================================================================== HIPEC
OVHIPEC1 = E("OVHIPEC-1, 10-year final survival (Netherlands and Belgium; M06OVH)", "interval cytoreductive surgery with vs without HIPEC (cisplatin 100 mg/m2), stage III, no progression after at least three cycles of neoadjuvant carboplatin-paclitaxel", [
    "Randomised open-label phase III; 245 patients (122 vs 123), April 2007 - April 2016. Median follow-up 10.4 vs 10.1 years.",
    C("Aronson SL, et al", "Cytoreductive surgery with or without hyperthermic intraperitoneal chemotherapy in patients with advanced ovarian cancer (OVHIPEC-1): final survival analysis of a randomised, controlled, phase 3 trial", "Lancet Oncol 2023;24(10):1109-1118", "Aronson", 2023, pmid=37708912),
    ("Outcomes (HIPEC vs surgery alone):", [
        "OS: median 44.9 vs 33.3 months; HR 0.70 (95% CI 0.53-0.92), p=0.011; 5-year 36.9% vs 19.7%, 10-year 16.1% vs 10.9%.",
        "PFS: median 14.3 vs 10.7 months; HR 0.63 (0.48-0.83), p=0.0008; 5-year 12.3% vs 6.6%, 10-year 10.1% vs 6.6%.",
        "First report (NEJM 2018;378:230-240): OS 45.7 vs 33.9 months, HR 0.67 (0.48-0.94).",
    ]),
    "Conclusion: the survival benefit of HIPEC at interval surgery for stage III disease was maintained at ten years.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/09-september/addition-of-hyperthermic-intraperitoneal-chemotherapy-to-interval-cytoreductive-surgery-in-advanced-ovarian-cancer/"), ("Utrecht University repository", "https://dspace.library.uu.nl/handle/1874/451389"), ("Review citing the 2018 report", "https://www.frontiersin.org/articles/10.3389/fonc.2025.1714997/full")], tags=["Abstract only"])

KOVHIPEC01 = E("KOV-HIPEC-01 (Korea)", "HIPEC (cisplatin 75 mg/m2, 90 min, 41.5 C) vs none after primary or interval cytoreduction, stage III-IV, residual tumour under 1 cm", [
    "Randomised trial; 184 patients (92 vs 92). Median follow-up 69.4 months.",
    C("Lim MC, Chang SJ, Park B, et al", "Survival After Hyperthermic Intraperitoneal Chemotherapy and Primary or Interval Cytoreductive Surgery in Ovarian Cancer: A Randomized Clinical Trial", "JAMA Surg 2022;157(5):374-383", "Lim", 2022, pmid=35262624, doi="10.1001/jamasurg.2022.0143"),
    ("Outcomes (HIPEC vs control):", [
        "All patients: median PFS 19.8 vs 18.8 months (p=0.43); OS 69.5 vs 61.3 months (p=0.52).",
        "Interval surgery after neoadjuvant chemotherapy (subgroup): PFS 17.4 vs 15.4 months, HR 0.60 (95% CI 0.37-0.99), p=0.04; OS 61.8 vs 48.2 months, HR 0.53 (0.29-0.96), p=0.04.",
        "Primary surgery (subgroup): PFS 23.9 vs 29.7 months; OS 71.3 months vs not reached.",
    ]),
    "Toxicity: grade 3-4 events 93.5% vs 87.0%, with more electrolyte disturbance and acute kidney injury; sodium thiosulfate was omitted in most HIPEC patients.",
    "Conclusion: no benefit in the whole trial; the gain after neoadjuvant chemotherapy is a subgroup finding that the authors call preliminary.",
], read=[("PMC full text", pmc(8908225))])

SMALL_HIPEC = E("Smaller HIPEC trials (Spain)", "cytoreduction with vs without HIPEC", [
    "Murcia: single-centre randomised phase III, 71 patients after neoadjuvant chemotherapy, cisplatin 75 mg/m2 for 60 min at 42 C, median follow-up 32 months. " + C("Antonio CCP, Alida GG, Elena GG, et al", "Cytoreductive Surgery With or Without HIPEC After Neoadjuvant Chemotherapy in Ovarian Cancer: A Phase 3 Clinical Trial", "Ann Surg Oncol 2022;29:2617-2625", "Antonio", 2022, pmid=34812982, doi="10.1245/s10434-021-11087-7"),
    "Median DFS 18 vs 12 months (HIPEC vs none); adjusted HR 0.12 (95% CI 0.02-0.89), p=0.038. Median OS 52 vs 45 months (no p-value in the abstract). Morbidity 45.7% vs 58.3%, mortality 2.9% vs 2.8%.",
    "HIPECOVA: paclitaxel 175 mg/m2 for 60 min at primary surgery; 26 patients analysed (12 vs 14). " + C("Villarejo Campos P, Sanchez Garcia S, Amo-Salas M, et al", "Paclitaxel as HIPEC-Drug after Surgical Cytoreduction for Ovarian Peritoneal Metastases: A Randomized Phase III Clinical Trial (HIPECOVA)", "Curr Oncol 2024;31:660-671", "Villarejo Campos", 2024, pmid=38392042, doi="10.3390/curroncol31020048"),
    "Median PFS 23 vs 19 months, OS 48 vs 46 months; not significant.",
], read=[("Ann Surg Oncol abstract", "https://link.springer.com/10.1245/s10434-021-11087-7"), ("Review citing HIPECOVA", "https://www.frontiersin.org/articles/10.3389/fonc.2025.1714997/full")], tags=["Abstract only"])

MA_HIPEC = E("Meta-analysis, HIPEC in primary ovarian cancer (2025)", "cytoreduction plus HIPEC vs cytoreduction alone, first-line setting", [
    C("Sun Q, Hu K, Chen J, et al", "Hyperthermic intraperitoneal chemotherapy enhances survival outcomes in primary ovarian cancer following cytoreductive surgery: a systematic review and meta-analysis", "Front Oncol 2025;15:1708318", "Sun", 2025, pmid=41415552, doi="10.3389/fonc.2025.1708318"),
    ("Outcomes:", [
        "Randomised trials only (OVHIPEC-1, KOV-HIPEC-01, Murcia trial): OS HR 0.75 (95% CI 0.60-0.94), p=0.013; PFS HR 0.67 (0.43-1.05), p=0.084.",
        "Randomised and non-randomised studies together, interval surgery: OS HR 0.59 (0.45-0.78), PFS HR 0.33 (0.15-0.72); primary surgery: OS HR 0.58 (0.34-1.00), p=0.052, PFS HR 0.62 (0.37-1.03), p=0.063.",
    ]),
    "Conclusion: HIPEC appears beneficial, mainly at interval surgery; the size of the benefit fell with longer follow-up. Pooled results that include cohort studies are open to selection bias.",
], read=[("PMC full text", pmc(12709118))])

HIPEC_ONGOING = E("Phase III HIPEC trials without published results", "found no efficacy report up to December 2026", [
    "OVHIPEC-2 / ENGOT-ov52 (NCT03772028): primary cytoreductive surgery with vs without cisplatin HIPEC, stage III, 538 patients planned; active, not recruiting.",
    "CHIPPI (France and Belgium; NCT03842982): primary or interval surgery with vs without HIPEC, 362 patients, primary endpoint disease-free survival; active, not recruiting.",
    "KOV-HIPEC-04 / FOCUS (Korea): interval surgery with vs without HIPEC, stage III-IV; design presented at ESMO Asia 2023 and ESMO 2024.",
], read=[("OVHIPEC-2 registry copy", "https://ctv.veeva.com/study/primary-cytoreductive-surgery-with-or-without-hyperthermic-intraperitoneal-chemotherapy-hipec"), ("CHIPPI registry copy", "https://ctv.veeva.com/study/hyperthermic-intraperitoneal-chemotherapy-hipec-in-ovarian-cancer-chippi")], tags=["No results yet"])


# ================================================================== antiangiogenic drugs, first line
GOG218 = E("GOG 218, final overall survival (international)", "carboplatin-paclitaxel x6 plus placebo vs plus bevacizumab 15 mg/kg cycles 2-6 vs plus bevacizumab cycles 2-22, stage III-IV after surgery", [
    "Randomised phase III, 1:1:1; 1873 patients (625, 625, 623). Median follow-up 102.9 months.",
    C("Tewari KS, Burger RA, Enserro D, et al", "Final Overall Survival of a Randomized Trial of Bevacizumab for Primary Treatment of Ovarian Cancer", "J Clin Oncol 2019;37(26):2317-2328", "Tewari", 2019, pmid=31216226, doi="10.1200/JCO.19.01009"),
    ("Outcomes vs control:", [
        "OS: concurrent plus maintenance 43.4 vs 41.1 months, HR 0.96 (95% CI 0.85-1.09), p=0.53; concurrent only 40.8 months, HR 1.06 (0.94-1.20), p=0.34.",
        "PFS (2010 primary analysis), concurrent plus maintenance: 14.1 vs 10.3 months, HR 0.717 (0.625-0.824), p&lt;0.001.",
        "Stage IV (exploratory), concurrent plus maintenance: OS 42.8 vs 32.6 months, HR 0.75 (0.59-0.95). Stage III: HR 1.05.",
    ]),
    "Conclusion: bevacizumab prolonged PFS but not survival.",
], read=[("PMC full text", pmc(6879307))])

ICON7 = E("ICON7, final overall survival (GCIG)", "carboplatin-paclitaxel x6 with vs without bevacizumab 7.5 mg/kg, concurrent then up to 12 further cycles", [
    "Randomised phase III; 1528 patients (764 per arm). Median follow-up 48.9 months.",
    C("Oza AM, Cook AD, Pfisterer J, et al", "Standard chemotherapy with or without bevacizumab for women with newly diagnosed ovarian cancer (ICON7): overall survival results of a phase 3 randomised trial", "Lancet Oncol 2015;16(8):928-936", "Oza", 2015, pmid=26115797, doi="10.1016/S1470-2045(15)00086-8"),
    ("Outcomes (bevacizumab vs standard):", [
        "OS: median 58.0 vs 58.6 months; HR 0.99 (95% CI 0.85-1.14), p=0.85; hazards not proportional.",
        "Updated PFS: 19.9 vs 17.5 months; HR 0.93 (0.83-1.05), p=0.25.",
        "High-risk subgroup (502 patients): OS 39.7 vs 30.2 months, HR 0.78 (0.63-0.97), p=0.03; restricted mean 39.3 vs 34.5 months; PFS 16.0 vs 10.5 months, HR 0.73 (0.61-0.88).",
    ]),
    "Toxicity (bevacizumab vs standard): grade 2 or worse hypertension 18% vs 2%; grade 3 or worse thromboembolism 7% vs 3%; perforation 1% vs under 1%.",
    "Conclusion: no survival gain overall; a gain in patients at high risk of progression.",
], read=[("PMC full text", pmc(4648090))])

BOOST = E("AGO-OVAR 17 BOOST / GINECO OV118 / ENGOT-Ov15 (Europe)", "bevacizumab 15 mg/kg for 15 vs 30 months, with carboplatin-paclitaxel x6 after primary surgery, stage IIB-IV", [
    "Randomised open-label phase III; 927 patients (464 vs 463), November 2011 - August 2013. Median follow-up 85 months.",
    C("Pfisterer J, et al", "Optimal Treatment Duration of Bevacizumab as Front-Line Therapy for Advanced Ovarian Cancer: AGO-OVAR 17 BOOST/GINECO OV118/ENGOT Ov-15 Open-Label Randomized Phase III Trial", "J Clin Oncol 2023;41(4):893-902", "Pfisterer", 2023, pmid=36332161, doi="10.1200/JCO.22.01010"),
    ("Outcomes (15 vs 30 months):", [
        "PFS: median 24.2 vs 26.0 months; HR 0.99 (95% CI 0.85-1.15), p=0.90.",
        "OS: median 54.3 vs 60.0 months; HR 1.04 (0.87-1.23), p=0.68.",
        "Grade 3 or worse adverse events 63% vs 68%; hypertension 20% vs 25%.",
    ]),
    "Conclusion: treatment beyond 15 months gave no further benefit.",
], read=[("ASCO Post", "https://ascopost.com/articles/2022/11-november/comparison-of-bevacizumab-durations-in-front-line-therapy-for-advanced-ovarian-cancer/")], tags=["Abstract only"])

OTHER_AA = E("Other antiangiogenic drugs: AGO-OVAR 12, AGO-OVAR 16, TRINOVA-3", "nintedanib, pazopanib or trebananib vs placebo, randomised double-blind phase III trials", [
    "AGO-OVAR 12, nintedanib with chemotherapy and as maintenance, 1366 patients (2:1): OS 62.0 vs 62.8 months, HR 0.99 (95% CI 0.83-1.17), p=0.86; updated PFS HR 0.86 (0.75-0.98), p=0.029. " + C("Ray-Coquard I, Cibula D, Mirza MR, et al", "Final results from GCIG/ENGOT/AGO-OVAR 12, a randomised placebo-controlled phase III trial of nintedanib combined with chemotherapy for newly diagnosed advanced ovarian cancer", "Int J Cancer 2020;146(2):439-448", "Ray-Coquard", 2020, pmid=31381147, doi="10.1002/ijc.32606"),
    "AGO-OVAR 16, maintenance pazopanib after first-line chemotherapy, 940 patients: PFS endpoint met; final OS 59.1 vs 64.0 months, HR 0.960 (0.805-1.145); East Asian patients HR 1.332 (0.863-2.054). " + C("Vergote I, du Bois A, Floquet A, et al", "Overall survival results of AGO-OVAR16: A phase 3 study of maintenance pazopanib versus placebo in women who have not progressed after first-line chemotherapy for advanced ovarian cancer", "Gynecol Oncol 2019;155(2):186-191", "Vergote", 2019),
    "TRINOVA-3, trebananib with chemotherapy and as maintenance, 1015 patients (2:1): PFS 15.9 vs 15.0 months, HR 0.93 (0.79-1.09), p=0.36; serious adverse events 40% vs 31%. " + C("Vergote I, Scambia G, O'Malley DM, et al", "Trebananib or placebo plus carboplatin and paclitaxel as first-line treatment for advanced ovarian cancer (TRINOVA-3/ENGOT-ov2/GOG-3001): a randomised, double-blind, phase 3 trial", "Lancet Oncol 2019;20(6):862-876", "Vergote", 2019, doi="10.1016/S1470-2045(19)30178-0"),
    "Conclusion: none of the three improved survival; nintedanib and pazopanib gave a PFS gain only.",
], read=[("AGO-OVAR 12, Liege repository", "https://orbi.uliege.be/handle/2268/309155"), ("AGO-OVAR 16, Danish research portal", "https://research.regionh.dk/en/publications/overall-survival-results-of-ago-ovar16-a-phase-3-study-of-mainten/"), ("TRINOVA-3, Leiden repository", "https://scholarlypublications.universiteitleiden.nl/handle/1887/122861")], tags=["Abstract only"])

COCHRANE_AA = E("Cochrane review, angiogenesis inhibitors (CD007930, 2023)", "chemotherapy with vs without an angiogenesis inhibitor; newly diagnosed part", [
    C("Gaitskell K, et al", "Angiogenesis inhibitors for the treatment of epithelial ovarian cancer", "Cochrane Database Syst Rev 2023;4:CD007930", "Gaitskell", 2023, doi="10.1002/14651858.CD007930.pub3"),
    ("Outcomes, newly diagnosed:", [
        "Bevacizumab with chemotherapy and maintenance: OS HR 0.97 (95% CI 0.88-1.07), 2 trials, 2776 patients, moderate certainty; PFS HR 0.82 (0.64-1.05), very low certainty; grade 2 or worse hypertension RR 4.27 (3.25-5.60).",
        "Tyrosine kinase inhibitors: OS HR 0.99 (0.84-1.17), PFS HR 0.88 (0.77-1.00), both moderate certainty.",
    ]),
    "Conclusion: little or no effect on survival in unselected first-line patients, with more severe adverse events and slightly worse quality of life.",
], read=[("Cochrane Library", "https://dx.doi.org/10.1002/14651858.CD007930.pub3")])


# ================================================================== platinum and taxane trials
GOG111_OV10 = E("GOG 111 and OV10 (USA; Europe-Canada)", "cisplatin-paclitaxel vs cisplatin-cyclophosphamide", [
    "Two randomised phase III trials: GOG 111, 386 patients with suboptimally debulked stage III or stage IV disease; OV10, 675 patients with stage IIB-IV disease.",
    "McGuire WP, et al. N Engl J Med 1996;334:1-6. Piccart MJ, et al. J Natl Cancer Inst 2000;92:699-708.",
    ("Outcomes (paclitaxel vs cyclophosphamide arm):", [
        "GOG 111: median PFS 18 vs 13 months, OS 38 vs 24 months, both p&lt;0.05.",
        "OV10: median PFS 15.5 vs 11.5 months, OS 35.6 vs 25.8 months, both p&lt;0.05.",
    ]),
    "Conclusion: replacing cyclophosphamide with paclitaxel improved PFS and OS in both trials.",
], read=[("Figures read in a review by the GOG 111 author, PMC", pmc(2750616))])

GOG132 = E("GOG 132 (USA)", "high-dose cisplatin vs high-dose paclitaxel vs cisplatin-paclitaxel, advanced disease", [
    "Randomised phase III; 614 patients. Muggia FM, et al. J Clin Oncol 2000;18:106-115.",
    ("Outcomes (cisplatin, paclitaxel, combination):", [
        "Median PFS 16.4, 10.8 and 14.1 months (paclitaxel alone inferior, p&lt;0.05); response 67%, 42%, 67%.",
        "Median OS 30.2, 25.9 and 26.3 months (not significant).",
    ]),
    "Conclusion: single-agent paclitaxel gave lower response and shorter PFS; survival did not differ.",
], read=[("Figures read in a review, PMC", pmc(2750616))])

ICON3 = E("ICON3 (international)", "carboplatin-paclitaxel vs control (single-agent carboplatin or CAP: cyclophosphamide, doxorubicin, cisplatin)", [
    "Randomised phase III, 2:1; 2074 patients, February 1995 - October 1998. Median follow-up 51 months.",
    C("International Collaborative Ovarian Neoplasm (ICON) Group", "Paclitaxel plus carboplatin versus standard chemotherapy with either single-agent carboplatin or cyclophosphamide, doxorubicin, and cisplatin in women with ovarian cancer: the ICON3 randomised trial", "Lancet 2002;360(9332):505-515", "ICON Group", 2002, doi="10.1016/S0140-6736(02)09738-6"),
    ("Outcomes (paclitaxel-carboplatin vs control):", [
        "OS: median 36.1 vs 35.4 months; HR 0.98 (95% CI 0.87-1.10), p=0.74.",
        "PFS: median 17.3 vs 16.1 months; HR 0.93 (0.84-1.03), p=0.16.",
    ]),
    "Toxicity: more alopecia, fever and sensory neuropathy than with carboplatin alone.",
    "Conclusion: single-agent carboplatin and CAP were as effective as carboplatin-paclitaxel.",
], read=[("Newcastle University repository", "https://eprints.ncl.ac.uk/30602")], tags=["Abstract only"])


GOG158 = E("GOG 158 (USA)", "carboplatin AUC 7.5 plus 3-hour paclitaxel vs cisplatin plus 24-hour paclitaxel, optimally resected stage III", [
    "Randomised phase III, non-inferiority; 792 eligible patients.",
    C("Ozols RF, et al", "Phase III trial of carboplatin and paclitaxel compared with cisplatin and paclitaxel in patients with optimally resected stage III ovarian cancer: a Gynecologic Oncology Group study", "J Clin Oncol 2003;21:3194-3200", "Ozols", 2003, pmid=12860964),
    ("Outcomes (carboplatin vs cisplatin):", [
        "PFS: median 20.7 vs 19.4 months; RR 0.88 (95% CI 0.75-1.03). OS: 57.4 vs 48.7 months; RR 0.84 (0.70-1.02).",
        "Less gastrointestinal, renal and metabolic toxicity; more thrombocytopenia; similar neurotoxicity.",
    ]),
    "Conclusion: carboplatin-paclitaxel is less toxic and not inferior. The German AGO-OVAR 3 trial (du Bois 2003, J Natl Cancer Inst 95:1320-1329) gave the same result: median PFS 17.2 vs 19.1 months and OS 43.3 vs 44.1 months for carboplatin vs cisplatin with paclitaxel.",
], read=[("Abstract, Read by QxMD", "https://read.qxmd.com/read/12860964/phase-iii-trial-of-carboplatin-and-paclitaxel-compared-with-cisplatin-and-paclitaxel-in-patients-with-optimally-resected-stage-iii-ovarian-cancer-a-gynecologic-oncology-group-study"), ("AGO-OVAR 3 figures in a review, PMC", pmc(2750616))], tags=["Abstract only"])

SCOTROC = E("SCOTROC (Scotland and international)", "docetaxel-carboplatin vs paclitaxel-carboplatin, stage IC-IV", [
    "Randomised phase III; 1077 patients; median follow-up 23 months.",
    C("Vasey PA, Jayson GC, Gordon A, et al", "Phase III randomized trial of docetaxel-carboplatin versus paclitaxel-carboplatin as first-line chemotherapy for ovarian carcinoma", "J Natl Cancer Inst 2004;96(22):1682-1691", "Vasey", 2004, doi="10.1093/jnci/djh323"),
    ("Outcomes (docetaxel vs paclitaxel):", [
        "PFS: median 15.0 vs 14.8 months; HR 0.97 (95% CI 0.83-1.13), p=0.707. 2-year OS 64.2% vs 68.9%; HR 1.13 (0.92-1.39), p=0.238.",
        "Grade 2 or worse sensory neuropathy 11% vs 30%; grade 3-4 neutropenia 94% vs 84%.",
    ]),
    "Conclusion: similar efficacy, less neurotoxicity and more myelosuppression with docetaxel.",
], read=[("Glasgow University repository", "https://eprints.gla.ac.uk/17206")], tags=["Abstract only"])

GOG182 = E("GOG 182 / ICON5 (international)", "carboplatin-paclitaxel (CP) vs four regimens adding gemcitabine, liposomal doxorubicin or topotecan", [
    "Randomised phase III, five arms; 4312 patients.",
    C("Bookman MA, Brady MF, McGuire WP, et al", "Evaluation of new platinum-based treatment regimens in advanced-stage ovarian cancer: a Phase III Trial of the Gynecologic Cancer Intergroup", "J Clin Oncol 2009;27(9):1419-1425", "Bookman", 2009, pmid=19224846, doi="10.1200/JCO.2008.19.1684"),
    ("Outcomes vs CP (median PFS 16.0 months, OS 44.1 months):", [
        "CP + gemcitabine: PFS 16.3 months, HR 1.028 (95% CI 0.924-1.143); OS 44.1, HR 1.006 (0.885-1.144).",
        "CP + liposomal doxorubicin: 16.4 months, HR 0.984 (0.884-1.095); OS 44.2, HR 0.952 (0.836-1.085).",
        "Carboplatin-topotecan then CP: 15.4 months, HR 1.066 (0.958-1.186); OS 40.2, HR 1.051 (0.925-1.194).",
        "Carboplatin-gemcitabine then CP: 15.4 months, HR 1.037 (0.932-1.153); OS 39.6, HR 1.114 (0.982-1.264).",
    ]),
    "Conclusion: a third cytotoxic drug did not improve PFS or OS, after optimal or suboptimal surgery.",
], read=[("PMC full text", pmc(2668552))])

# ================================================================== weekly / dose-dense
JGOG3016 = E("JGOG 3016, long-term results (Japan; NCT00226915)", "weekly dose-dense paclitaxel vs conventional 3-weekly paclitaxel, both with carboplatin, stage II-IV", [
    "Randomised phase III at 85 centres; 631 patients analysed (312 vs 319). Median follow-up 76.8 months.",
    C("Katsumata N, et al", "Long-term results of dose-dense paclitaxel and carboplatin versus conventional paclitaxel and carboplatin for treatment of advanced epithelial ovarian, fallopian tube, or primary peritoneal cancer (JGOG 3016): a randomised, controlled, open-label trial", "Lancet Oncol 2013;14:1020-1026", "Katsumata", 2013, pmid=23948349),
    ("Outcomes (dose-dense vs conventional):", [
        "OS: median 100.5 vs 62.2 months; HR 0.79 (95% CI 0.63-0.99), p=0.039.",
        "PFS: median 28.2 vs 17.5 months; HR 0.76 (0.62-0.91), p=0.0037.",
    ]),
    "Conclusion: dose-dense weekly paclitaxel improved PFS and OS in Japanese patients; later trials in other populations did not repeat this (below).",
], read=[("French National Cancer Institute abstract", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-195/long-term-results-of-dose-dense-paclitaxel-and-carboplatin-versus-conventional-paclitaxel-and-carboplatin-for-treatment-of-advanced-epithelial-ovar"), ("Healio", "https://www.healio.com/news/hematology-oncology/20130828/hot0813katsumata_10_3928_1081_597x_20130801_08_1307794")], tags=["Abstract only"])

MITO7 = E("MITO-7 (Italy and France; NCT00660842)", "weekly carboplatin AUC 2 plus paclitaxel 60 mg/m2 for 18 weeks vs 3-weekly carboplatin AUC 6 plus paclitaxel 175 mg/m2 x6", [
    "Randomised phase III; 822 patients, 810 analysed (406 vs 404). Median follow-up 22.3 months.",
    C("Pignata S, et al", "Carboplatin plus paclitaxel once a week versus every 3 weeks in patients with advanced ovarian cancer (MITO-7): a randomised, multicentre, open-label, phase 3 trial", "Lancet Oncol 2014;15(4):396-405", "Pignata", 2014, pmid=24582486, doi="10.1016/S1470-2045(14)70049-X"),
    ("Outcomes (weekly vs 3-weekly):", [
        "PFS: median 18.3 vs 17.3 months; HR 0.96 (95% CI 0.80-1.16), p=0.66.",
        "Grade 3-4 neutropenia 42% vs 50%, thrombocytopenia 1% vs 7%, febrile neutropenia 0.5% vs 3%; grade 2 or worse neuropathy 6% vs 17%.",
    ]),
    "Conclusion: no PFS gain with the weekly schedule, but less toxicity.",
], read=[("Catholic University repository", "https://publicatt.unicatt.it/handle/10807/72293")], tags=["Abstract only"])

GOG262 = E("GOG 262 (USA)", "weekly paclitaxel 80 mg/m2 vs 3-weekly paclitaxel 175 mg/m2, both with carboplatin AUC 6; bevacizumab optional", [
    "Randomised phase III; 692 patients (346 per arm); 84% chose bevacizumab.",
    C("Chan JK, Brady MF, Penson RT, et al", "Weekly vs. Every-3-Week Paclitaxel and Carboplatin for Ovarian Cancer", "N Engl J Med 2016;374(8):738-748", "Chan", 2016, pmid=26933849, doi="10.1056/NEJMoa1505067"),
    ("Outcomes (weekly vs 3-weekly):", [
        "PFS: median 14.7 vs 14.0 months; HR 0.89 (95% CI 0.74-1.06), p=0.18. OS (immature): HR 0.94 (0.72-1.23).",
        "Without bevacizumab (112 patients): PFS 14.2 vs 10.3 months, HR 0.62 (0.40-0.95), p=0.03; with bevacizumab: 14.9 vs 14.7 months, HR 0.99 (0.83-1.20). Interaction p=0.047.",
        "Grade 3 or worse anaemia 36% vs 16%, neutropenia 72% vs 83%; grade 2 or worse sensory neuropathy 26% vs 18%.",
    ]),
    "Conclusion: no PFS gain overall; the gain without bevacizumab comes from a subgroup.",
], read=[("PMC full text", pmc(5081077))])

ICON8 = E("ICON8, final overall survival (GCIG; NCT01654146)", "group 1: 3-weekly carboplatin-paclitaxel; group 2: 3-weekly carboplatin plus weekly paclitaxel 80 mg/m2; group 3: weekly carboplatin AUC 2 plus weekly paclitaxel 80 mg/m2", [
    "Randomised open-label phase III; 1566 patients (522, 523, 521). Median follow-up 69 months.",
    C("Clamp AR, James EC, McNeish IA, et al", "Weekly dose-dense chemotherapy in first-line epithelial ovarian, fallopian tube, or primary peritoneal cancer treatment (ICON8): overall survival results from an open-label, randomised, controlled, phase 3 trial", "Lancet Oncol 2022;23(7):919-930", "Clamp", 2022, pmid=35690073, doi="10.1016/S1470-2045(22)00283-2"),
    ("Outcomes (groups 1, 2, 3):", [
        "Median OS 47.4, 54.8 and 53.4 months; group 2 vs 1 HR 0.87 (97.5% CI 0.73-1.05), group 3 vs 1 HR 0.91 (0.76-1.09).",
        "Median PFS 17.5, 20.1 and 20.1 months; HR 0.92 (97.5% CI 0.78-1.09) and 0.94 (0.80-1.10).",
        "Any grade 3 or worse adverse event 42%, 62% and 53%.",
    ]),
    "Conclusion: weekly dose-dense chemotherapy improved neither OS nor PFS in a mainly European population.",
], read=[("PMC full text", pmc(9630160))])

ICON8B = E("ICON8B, final overall survival (GCIG)", "weekly vs 3-weekly paclitaxel, both with 3-weekly carboplatin and bevacizumab then bevacizumab maintenance, high-risk stage III-IV", [
    "Randomised phase III; 579 patients in the two reported arms. Median follow-up 72.0 months.",
    "Clamp AR, et al. ESMO Congress 2025, abstract 1064O; presented again at ESGO 2026.",
    ("Outcomes (weekly vs 3-weekly):", [
        "OS: median 49.8 vs 39.6 months; HR 0.79 (95% CI 0.65-0.95), p=0.010.",
        "PFS (2023 report): median 22.2 vs 16.7 months; HR 0.75 (0.62-0.90), p=0.002.",
        "Neuropathy lasted longer with weekly paclitaxel; global quality of life was similar.",
    ]),
    "Conclusion: weekly paclitaxel with carboplatin and bevacizumab improved OS in high-risk disease, unlike ICON8 without bevacizumab and unlike the GOG 262 subgroup with bevacizumab.",
], read=[("ESMO Daily Reporter", "https://dailyreporter.esmo.org/esmo-congress-2025/gynaecological-tumours/dose-dense-paclitaxel-and-novel-combination-maintenance-therapies-offer-survival-benefits-in-advanced-ovarian-cancer"), ("touchONCOLOGY, ESGO 2026", "https://touchoncology.com/insight/ovarian-cancer-round-up-esgo26/"), ("UCL Clinical Trials Unit", "https://www.innovative-ctu.ucl.ac.uk/news/news-stories/2025/october/weekly-chemotherapy-with-bevacizumab-improves-ovarian-cancer-survival-compared-to-having-it-once-every-three-weeks")], tags=["Congress report only"])

COCHRANE_WEEKLY = E("Cochrane review, weekly paclitaxel (CD012007)", "weekly vs 3-weekly paclitaxel with carboplatin, first line", [
    "Four randomised trials (GOG 262, ICON8, JGOG 3016, MITO-7), 3699 patients; search to 15 November 2021. " + a("https://doi.org/10.1002/14651858.CD012007.pub2", "doi:10.1002/14651858.CD012007.pub2"),
    ("Outcomes:", [
        "PFS HR 0.89 (95% CI 0.81-0.98), moderate certainty; OS HR 0.92 (0.79-1.06), high certainty.",
        "Grade 3-4 anaemia RR 1.57 (1.12-2.20); neutropenia RR 1.11 (0.86-1.43); neuropathy RR 1.12 (0.64-1.94).",
    ]),
    "Conclusion: weekly paclitaxel probably improves PFS slightly, with little or no effect on OS. ICON8B is not included.",
], read=[("Cochrane Library", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD012007.pub2")])


# ================================================================== intraperitoneal chemotherapy
GOG252 = E("GOG 252 (USA)", "weekly paclitaxel with IV carboplatin vs weekly paclitaxel with intraperitoneal (IP) carboplatin vs IV/IP paclitaxel with IP cisplatin 75 mg/m2; bevacizumab in all arms, stage II-IV", [
    "Randomised phase III; 1560 patients, July 2009 - November 2011. Median follow-up 84.8 months.",
    C("Walker JL, Brady MF, Wenzel L, et al", "Randomized Trial of Intravenous Versus Intraperitoneal Chemotherapy Plus Bevacizumab in Advanced Ovarian Carcinoma: An NRG Oncology/Gynecologic Oncology Group Study", "J Clin Oncol 2019;37(16):1380-1390", "Walker", 2019, pmid=31002578, doi="10.1200/JCO.18.01568"),
    ("Outcomes (IV carboplatin, IP carboplatin, IP cisplatin):", [
        "Median PFS 24.9, 27.4 and 26.2 months; HR vs IV 0.925 (95% CI 0.802-1.07) and 0.977 (0.847-1.13).",
        "Median OS 75.5, 78.9 and 72.9 months; HR 0.949 (0.799-1.128) and 1.05 (0.884-1.24).",
        "Stage II-III without gross residual disease: PFS HR 0.92 (0.75-1.13) and 0.97 (0.79-1.19).",
    ]),
    "Toxicity: grade 3 or worse infection 11.5%, 17.2%, 17.7%; nausea or vomiting 5.1%, 4.7%, 11.0%; hypertension 11.9%, 14.3%, 20.5%.",
    "Conclusion: with bevacizumab in all arms, IP chemotherapy did not prolong PFS, and IP cisplatin was less well tolerated.",
], read=[("PMC full text", pmc(6544459))])

IPOCC = E("iPocc / GOTIC-001 / JGOG 3019 (Japan and international; NCT01506856)", "dose-dense weekly IV paclitaxel 80 mg/m2 with IP vs IV carboplatin AUC 6, stage II-IV, no bevacizumab or maintenance", [
    "Randomised phase II/III; 655 patients (327 IP, 328 IV in the modified intention-to-treat analysis); 55% had residual disease over 2 cm.",
    C("Nagao S, et al", "Intraperitoneal Carboplatin for Ovarian Cancer - A Phase 2/3 Trial", "NEJM Evid 2023;2(5):EVIDoa2200225", "Nagao", 2023, pmid=38320049, doi="10.1056/EVIDoa2200225"),
    ("Outcomes (IP vs IV):", [
        "PFS: median 23.5 (95% CI 20.5-26.9) vs 20.7 months (18.1-22.8); HR 0.83 (0.69-0.99), p=0.04.",
        "OS: no significant difference (figures not read).",
        "Treatment completed 59.9% vs 68.3%; catheter-related events 10.1% with IP.",
    ]),
    "Conclusion: IP carboplatin with dose-dense paclitaxel prolonged PFS, also with larger residual disease; no OS gain shown.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/evidoa2200225"), ("ASCO Post", "https://ascopost.com/articles/2022/05-may/intraperitoneal-carboplatin-plus-paclitaxel-vs-intravenous-chemotherapy-in-ovarian-cancer/")], tags=["Abstract only"])

IP_POOLED = E("GOG 114 and GOG 172, pooled long-term analysis (USA)", "IP vs IV chemotherapy, stage III, residual disease 1 cm or less", [
    "Post hoc pooled analysis of two randomised phase III trials; 876 patients. Median follow-up 10.7 years.",
    C("Tewari D, et al", "Long-term survival advantage and prognostic factors associated with intraperitoneal chemotherapy treatment in advanced ovarian cancer: a Gynecologic Oncology Group study", "J Clin Oncol 2015;33(13):1460-1466", "Tewari", 2015),
    ("Outcomes (IP vs IV):", [
        "OS: median 61.8 vs 51.4 months; adjusted HR 0.77 (95% CI 0.65-0.90), p=0.002. PFS: 25 vs 20 months; adjusted HR 0.79 (0.67-0.92), p=0.003.",
        "Each completed IP cycle lowered the risk of death by 12% (HR 0.88, 0.83-0.94).",
        "GOG 114 alone (Markman 2001; 462 evaluable; two cycles of high-dose carboplatin before the IP phase): OS 63 vs 52 months, p=0.05; PFS 28 vs 22 months, p=0.02.",
        "GOG 172 alone (Armstrong 2006; 415 evaluable; IP cisplatin 100 mg/m2 and IP paclitaxel): OS 65.6 vs 49.7 months, RR of death 0.75, p=0.03; PFS 23.8 vs 18.3 months, RR 0.79, p=0.05; more grade 3-4 toxicity, and only 42% completed six IP cycles.",
    ]),
    "Conclusion: the survival advantage of IP cisplatin-based treatment lasted beyond ten years; toxicity limited its delivery.",
], read=[("PMC full text", pmc(4404424)), ("GOG 172 abstract", "https://vivo.weill.cornell.edu/display/pubid16394300"), ("Trial data in the Cochrane review, PMC", pmc(8602974))])

PETROC = E("OV21 / PETROC (GCIG)", "three further cycles of IV carboplatin-paclitaxel vs IP carboplatin with IV/IP paclitaxel, after neoadjuvant chemotherapy and optimal interval surgery", [
    "Randomised phase II; 275 patients, 203 in the final comparison (101 vs 102); a third arm with IP cisplatin closed after stage I.",
    C("Provencher DM, Gallagher CJ, Parulekar WR, et al", "OV21/PETROC: a randomized Gynecologic Cancer Intergroup phase II study of intraperitoneal versus intravenous chemotherapy following neoadjuvant chemotherapy and optimal debulking surgery in epithelial ovarian cancer", "Ann Oncol 2018;29(2):431-438", "Provencher", 2018, pmid=29186319, doi="10.1093/annonc/mdx754"),
    ("Outcomes (IP vs IV):", [
        "Progression at 9 months, intention to treat: 24.5% vs 38.6%, p=0.065; per protocol 23.3% vs 42.2%, p=0.03.",
        "PFS: median 12.5 vs 11.3 months; HR 0.82 (95% CI 0.57-1.17). 2-year OS 80.6% vs 74.4%; HR 0.80 (0.47-1.35).",
    ]),
    "Conclusion: IP carboplatin was well tolerated; the trial was underpowered for PFS and OS.",
], read=[("PMC full text", pmc(6658709))], tags=["Randomised phase II"])

COCHRANE_IP = E("Cochrane review, intraperitoneal chemotherapy (CD005340, 2016)", "chemotherapy with an IP component vs IV only, first line", [
    "Nine randomised trials, 2119 patients, including GOG 104 (Alberts 1996), GOG 114 and GOG 172; GOG 252 and iPocc came later. " + C("Jaaback K, Johnson N, Lawrie TA", "Intraperitoneal chemotherapy for the initial management of primary epithelial ovarian cancer", "Cochrane Database Syst Rev 2016;(1):CD005340", "Jaaback", 2016, doi="10.1002/14651858.CD005340.pub4"),
    ("Outcomes (IP vs IV):", [
        "OS HR 0.81 (95% CI 0.72-0.90), 8 trials; PFS HR 0.78 (0.70-0.86), 5 trials.",
        "More grade 3-4 pain (RR 7.47), metabolic toxicity (4.45), infection (3.34), gastrointestinal toxicity (1.71) and fatigue (2.32); less hearing loss (0.67).",
    ]),
    "Conclusion: IP chemotherapy improved OS and PFS, at the cost of catheter complications and toxicity. The pooled trials predate bevacizumab and PARP inhibitors.",
], read=[("PMC full text", pmc(8602974))])


# ================================================================== special histologies, older patients, maintenance chemotherapy
JGOG3017 = E("JGOG 3017 (Japan-led GCIG trial)", "irinotecan-cisplatin vs paclitaxel-carboplatin, stage I-IV clear cell carcinoma", [
    "Randomised phase III; 667 patients, 619 evaluable. Median follow-up 44.3 months.",
    C("Sugiyama T, Okamoto A, Enomoto T, et al", "Randomized Phase III Trial of Irinotecan Plus Cisplatin Compared With Paclitaxel Plus Carboplatin As First-Line Chemotherapy for Ovarian Clear Cell Carcinoma: JGOG3017/GCIG Trial", "J Clin Oncol 2016;34(24):2881-2887", "Sugiyama", 2016, doi="10.1200/JCO.2016.66.9010"),
    ("Outcomes (irinotecan-cisplatin vs paclitaxel-carboplatin):", [
        "2-year PFS 73.0% vs 77.6%; HR 1.17 (95% CI 0.87-1.58). 2-year OS 85.5% vs 87.4%; HR 1.13 (0.80-1.61).",
    ]),
    "Conclusion: no benefit of irinotecan-cisplatin in clear cell carcinoma.",
], read=[("Sungkyunkwan University repository", "https://pure.skku.edu/en/publications/randomized-phase-iii-trial-of-irinotecan-plus-cisplatin-compared-/")], tags=["Abstract only"])

MEOC = E("mEOC / GOG 241 (UK and USA)", "2x2 factorial: oxaliplatin-capecitabine vs paclitaxel-carboplatin, each with or without bevacizumab, mucinous carcinoma", [
    "Randomised phase III, closed early for slow accrual: 50 of 330 planned patients. Median follow-up 59 months.",
    C("Gore M, Hackshaw A, Brady WE, et al", "An international, phase III randomized trial in patients with mucinous epithelial ovarian cancer (mEOC/GOG 0241) with long-term follow-up: and experience of conducting a clinical trial in a rare gynecological tumor", "Gynecol Oncol 2019;153(3):541-548", "Gore", 2019, pmid=31005287, doi="10.1016/j.ygyno.2019.03.256"),
    ("Outcomes:", [
        "Oxaliplatin-capecitabine vs paclitaxel-carboplatin: PFS HR 0.84, OS HR 0.78 (p=0.48). Bevacizumab vs none: OS HR 1.04 (p=0.92).",
        "On central pathology review only 18 of 40 cases (45%) were primary mucinous ovarian carcinoma.",
    ]),
    "Conclusion: too few patients for any conclusion on treatment; central pathology review is needed in this disease.",
], read=[("PMC full text", pmc(6559214))])

EWOC1 = E("EWOC-1 (GINECO/GCIG; NCT02001272)", "3-weekly carboplatin-paclitaxel vs single-agent carboplatin vs weekly carboplatin-paclitaxel, age 70 or over, stage III-IV, geriatric vulnerability score 3 or more", [
    "Randomised trial; 120 patients (40 per arm), December 2013 - April 2017; stopped early because survival was worse with carboplatin alone.",
    C("Falandry C, Rousseau F, Mouret-Reynier MA, et al", "Efficacy and Safety of First-line Single-Agent Carboplatin vs Carboplatin Plus Paclitaxel for Vulnerable Older Adult Women With Ovarian Cancer: A GINECO/GCIG Randomized Clinical Trial", "JAMA Oncol 2021;7(6):853-861", "Falandry", 2021, pmid=33885718, doi="10.1001/jamaoncol.2021.0696"),
    ("Outcomes (3-weekly doublet, carboplatin alone, weekly doublet):", [
        "Six cycles completed: 65%, 48%, 60%.",
        "Median PFS 12.5, 4.8 and 8.3 months; median OS not reached, 7.4 and 17.3 months.",
        "Carboplatin alone vs 3-weekly doublet: PFS HR 2.51 (95% CI 1.56-4.04), OS HR 2.79 (1.57-4.96), both p&lt;0.001.",
    ]),
    "Conclusion: single-agent carboplatin gave worse survival; the authors advise a doublet regardless of vulnerability.",
], read=[("PMC full text", pmc(8063137))])

GOG212 = E("GOG 212 (USA)", "maintenance paclitaxel or paclitaxel poliglumex (135 mg/m2 every 28 days x12) vs surveillance, clinical complete response after first-line treatment", [
    "Randomised phase III, 1:1:1; 1157 patients, March 2005 - January 2014. Median follow-up 8.1 years.",
    C("Copeland LJ, Brady MF, Burger RA, et al", "Phase III Randomized Trial of Maintenance Taxanes Versus Surveillance in Women With Advanced Ovarian/Tubal/Peritoneal Cancer: A Gynecologic Oncology Group 0212:NRG Oncology Study", "J Clin Oncol 2022;40(35):4119-4128", "Copeland", 2022, pmid=35759733, doi="10.1200/JCO.22.00146"),
    ("Outcomes (paclitaxel, poliglumex, surveillance):", [
        "Median OS 56.8, 60.0 and 58.3 months; HR vs surveillance 1.091 (95% CI 0.911-1.31 in the abstract; 0.991-1.307 in the results text) and 1.033 (0.862-1.24).",
        "Median PFS 18.9, 16.3 and 13.4 months; HR 0.801 (0.684-0.938), p=0.006, and 0.854 (0.729-1.00), p=0.055.",
        "Grade 2 or worse neurological events 36%, 46%, 14%.",
    ]),
    "The earlier GOG 178 trial (12 vs 3 monthly paclitaxel cycles, 277 patients, closed early) had shown longer PFS (28 vs 21 months) without a significant OS difference.",
    "Conclusion: maintenance taxane did not improve OS and added neuropathy.",
], read=[("PMC full text", pmc(9746779)), ("GOG 178 in a review", "https://www.nature.com/articles/6601494")])

COCHRANE_MAINT = E("Cochrane review, maintenance chemotherapy (CD007414, 2013)", "maintenance chemotherapy vs observation after first-line treatment", [
    "Eight randomised trials, 1644 patients, including After-6 (Pecorelli 2009; six courses of paclitaxel 175 mg/m2 vs observation, 200 patients, no survival benefit). " + a("https://doi.org/10.1002/14651858.CD007414.pub3", "doi:10.1002/14651858.CD007414.pub3"),
    ("Outcomes, risk ratios for being alive, or alive without progression:", [
        "5-year OS RR 1.03 (95% CI 0.96-1.10); 5-year PFS RR 1.06 (0.97-1.17); 10-year OS RR 1.08 (0.78-1.49).",
    ]),
    "Conclusion: no evidence that maintenance chemotherapy is better than observation.",
], read=[("PMC full text", pmc(6457821))])


ICON2 = E("ICON2 (international; ISRCTN48215558)", "single-agent carboplatin vs cyclophosphamide, doxorubicin, cisplatin (CAP)", [
    "Randomised phase III; 1526 patients (760 vs 766), 132 centres in nine countries.",
    C("ICON Collaborators", "ICON2: randomised trial of single-agent carboplatin against three-drug combination of CAP (cyclophosphamide, doxorubicin, and cisplatin) in women with ovarian cancer", "Lancet 1998;352(9140):1571-1576", "ICON Collaborators", 1998, doi="10.1016/S0140-6736(98)04119-1"),
    "OS: HR 1.00 (95% CI 0.86-1.16), p=0.98; median 33 months and 2-year 60% in both arms. CAP gave more alopecia, leucopenia and nausea; carboplatin more thrombocytopenia.",
    "Conclusion: no difference in survival; carboplatin was less toxic.",
], read=[("Abstract", "https://manuscript.isc.ac/Inventory/10/578807.htm"), ("ISRCTN", "https://www.isrctn.com/ISRCTN48215558")], tags=["Abstract only"])

THIRD_DRUG = E("Third-drug trials: AGO-OVAR 7, AGO-OVAR 9, NCIC OV16", "carboplatin-paclitaxel with vs without topotecan or gemcitabine", [
    "AGO-OVAR 7, topotecan after six cycles vs surveillance, 1308 patients: PFS 18.2 vs 18.5 months, HR 0.97 (95% CI 0.85-1.10); OS 43.1 vs 44.5 months, HR 1.01 (0.86-1.18). " + C("Pfisterer J, Weber B, Reuss A, et al", "Randomized phase III trial of topotecan following carboplatin and paclitaxel in first-line treatment of advanced ovarian cancer: a gynecologic cancer intergroup trial of the AGO-OVAR and GINECO", "J Natl Cancer Inst 2006;98(15):1036-1045", "Pfisterer", 2006, pmid=16882940),
    "AGO-OVAR 9, added gemcitabine, 1742 patients: PFS 17.8 vs 19.3 months, HR 1.18 (1.06-1.32), p=0.0044, worse with gemcitabine; OS 49.5 vs 51.5 months, HR 1.05 (0.91-1.20). " + C("du Bois A, Jelic S, Pujade-Lauraine E, et al", "Phase III trial of carboplatin plus paclitaxel with or without gemcitabine in first-line treatment of epithelial ovarian cancer", "J Clin Oncol 2010;28(27):4162-4169", "du Bois", 2010, pmid=20733132, doi="10.1200/JCO.2009.27.4696"),
    "NCIC CTG OV16, cisplatin-topotecan then carboplatin-paclitaxel vs carboplatin-paclitaxel, 819 patients: PFS 14.6 vs 16.2 months, HR 1.10 (0.94-1.28), p=0.25; more toxicity. " + C("Hoskins P, et al", "Advanced ovarian cancer: phase III randomized study of sequential cisplatin-topotecan and carboplatin-paclitaxel vs carboplatin-paclitaxel", "J Natl Cancer Inst 2010;102(20):1547-1556", "Hoskins", 2010, pmid=20937992),
    "Conclusion: no third drug or sequential doublet improved outcome, as in GOG 182; gemcitabine shortened PFS.",
], read=[("AGO-OVAR 7 abstract", "https://read.qxmd.com/read/16882940/randomized-phase-iii-trial-of-topotecan-following-carboplatin-and-paclitaxel-in-first-line-treatment-of-advanced-ovarian-cancer-a-gynecologic-cancer-intergroup-trial-of-the-ago-ovar-and-gineco"), ("AGO-OVAR 9 abstract", "https://pesquisa.bvsalud.org/portal/resource/en/mdl-20733132"), ("OV16 abstract", "https://pesquisa.bvsalud.org/portal/resource/PT/mdl-20937992")], tags=["Abstract only"])

HIGHDOSE = E("AGO-Ovar/AIO and EBMT high-dose trial, fuller figures", "high-dose sequential chemotherapy with stem cell support vs standard chemotherapy (trial already listed on this page)", [
    "Randomised phase III; 149 patients; median follow-up 38 months.",
    C("Mobus V, et al", "Phase III trial of high-dose sequential chemotherapy with peripheral blood stem cell support compared with standard dose chemotherapy for first-line treatment of advanced ovarian cancer: intergroup trial of the AGO-Ovar/AIO and EBMT", "J Clin Oncol 2007;25(27):4187-4193", "Mobus", 2007, pmid=17698804, doi="10.1200/JCO.2006.09.7527"),
    "High-dose vs standard: PFS 29.6 vs 20.5 months, HR 0.84 (95% CI 0.56-1.26), p=0.40; OS 54.4 vs 62.8 months, HR 1.17 (0.71-1.94), p=0.54.",
    "Conclusion: high-dose chemotherapy was not superior.",
], read=[("Lausanne University repository", "https://serval.unil.ch/en/notice/serval:BIB_A1C3CA0985F0")], tags=["Abstract only"])

GY019 = E("NRG GY019 (NCT04095364)", "letrozole alone vs carboplatin-paclitaxel x6 then letrozole, stage II-IV low-grade serous carcinoma", [
    "Randomised phase III non-inferiority trial, 1:1; 450 patients (224 vs 226), September 2019 - May 2025. Median follow-up 27.3 months at the second interim analysis (data cut 5 January 2026).",
    "Fader AN, Miller A, Gien L, et al. SGO Annual Meeting, 10-13 April 2026.",
    ("Outcomes (letrozole alone vs chemotherapy then letrozole):", [
        "PFS: HR 1.30 (95% CI 0.90-1.89); alive and progression-free at data cut 71.9% vs 77.9%. Non-inferiority not shown (one-sided p=0.698; the two reports read give the margin as HR 1.18 and 1.213).",
        "No gross residual disease (exploratory, 286 patients): HR 1.15 (0.68-1.94); any residual disease: HR 1.48 (0.87-2.53).",
        "OS immature: HR 1.52 (0.73-3.13).",
        "Grade 3-5 adverse events in cycles 1-6: 17.6% vs 46.9%.",
    ]),
    "Conclusion: letrozole alone could not be shown to be non-inferior; the investigators regard chemotherapy followed by letrozole as the standard.",
], read=[("OncLive", "https://www.onclive.com/view/letrozole-alone-fails-to-demonstrate-noninferiority-vs-letrozole-chemo-in-frontline-advanced-lgsoc"), ("NRG Oncology", "https://www.nrgoncology.org/Home/News/Post/practice-defining-nrg-oncology-trial-finds-chemotherapy-followed-by-letrozole-is-the-standard-for-advanced-low-grade-serous-gynecologic-carcinoma/")], tags=["Congress report only"])

OTHER_MAINT = E("Vaccine and EGFR maintenance: MIMOSA, FLORA-5, EORTC 55041", "abagovomab, oregovomab or erlotinib vs placebo or observation, randomised phase III trials", [
    "MIMOSA, abagovomab vs placebo after complete response, 888 patients (2:1): recurrence-free survival HR 1.099 (95% CI 0.919-1.315), p=0.301; OS HR 1.150 (0.872-1.518), p=0.322. " + C("Sabbatini P, et al", "Abagovomab as maintenance therapy in patients with epithelial ovarian cancer: a phase III trial of the AGO OVAR, COGI, GINECO, and GEICO--the MIMOSA study", "J Clin Oncol 2013;31(12):1554-1561", "Sabbatini", 2013, pmid=23478059),
    "EORTC 55041, erlotinib for two years vs observation, 835 patients, median follow-up 51 months: PFS 12.7 vs 12.4 months, HR 1.05 (0.90-1.23); OS 50.8 vs 59.1 months, HR 0.99 (0.81-1.20). " + C("Vergote IB, et al", "Randomized phase III study of erlotinib versus observation in patients with no evidence of disease progression after first-line platin-based chemotherapy for ovarian carcinoma: a European Organisation for Research and Treatment of Cancer-Gynaecological Cancer Group, and Gynecologic Cancer Intergroup study", "J Clin Oncol 2014;32(4):320-326", "Vergote", 2014),
    "FLORA-5, oregovomab vs placebo with first-line carboplatin-paclitaxel: the safety board recommended stopping for futility in January 2024; no full report found.",
    "Conclusion: none improved PFS or OS.",
], read=[("MIMOSA, TUM repository", "https://portal.fis.tum.de/en/publications/abagovomab-as-maintenance-therapy-in-patients-with-epithelial-ova/"), ("EORTC 55041 abstract, French National Cancer Institute", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-211/randomized-phase-iii-study-of-erlotinib-versus-observation-in-patients-with-no-evidence-of-disease-progression-after-first-line-platin-based-chemot"), ("The Pharma Letter, January 2024", "https://thepharmaletter.com/biotechnology/canariabio-knocked-off-its-perch-by-oregovomab-failure")], tags=["Abstract only"])


# ==== TAIL: boxes and lists
_TO = "after:Treatment_Overview"
_CT = "after:Chemotherapy"
BOXES = [  # (page, place, box heading, intro sentence, [entries])
    (P, _TO, "Early stage: surgical staging (added December 2026)", "", [MAGGIONI]),
    (P, _CT, "Early stage: adjuvant chemotherapy (added December 2026)", "", [ICON1_ACTION, ICON1_LONG, ACTION_LONG, COCHRANE_EARLY, GOG157, GOG175, BOLIS, YOUNG1990, GOG95]),
    (P, _TO, "Advanced disease: primary surgery or neoadjuvant chemotherapy with interval surgery (added December 2026)", "", [TRUST, EORTC55971, CHORUS, POOLED, SCORPION, JCOG0602, COCHRANE_NACT, MA_NACT, CHRONO, COADA]),
    (P, _TO, "Advanced disease: interval debulking after incomplete primary surgery (added December 2026)", "", [EORTC55865, GOG152, COCHRANE_IDS]),
    (P, _TO, "Advanced disease: lymphadenectomy, laparoscopy and minimally invasive surgery (added December 2026)", "", [LION, PANICI, RUTTEN, LANCE]),
    (P, _CT, "HIPEC at primary or interval surgery (added December 2026)", "", [OVHIPEC1, KOVHIPEC01, SMALL_HIPEC, MA_HIPEC, HIPEC_ONGOING]),
    (P, _CT, "Bevacizumab and other antiangiogenic drugs in first line (added December 2026)", "", [GOG218, ICON7, BOOST, OTHER_AA, COCHRANE_AA]),
    (P, _CT, "First-line platinum and taxane trials (added December 2026)", "", [GOG111_OV10, GOG132, GOG158, SCOTROC, ICON2, ICON3, GOG182, THIRD_DRUG, HIGHDOSE]),
    (P, _CT, "Weekly and dose-dense paclitaxel (added December 2026)", "", [JGOG3016, MITO7, GOG262, ICON8, ICON8B, COCHRANE_WEEKLY]),
    (P, _CT, "Intraperitoneal chemotherapy (added December 2026)", "", [GOG252, IPOCC, IP_POOLED, PETROC, COCHRANE_IP]),
    (P, _CT, "Special situations: clear cell and mucinous carcinoma, vulnerable older patients (added December 2026)", "", [JGOG3017, MEOC, EWOC1]),
    (P, _CT, "Maintenance after first-line chemotherapy: chemotherapy, vaccines and erlotinib (added December 2026)", "PARP inhibitors and immunotherapy have their own boxes.", [GOG212, COCHRANE_MAINT, OTHER_MAINT]),
    (P, _CT, "Low-grade serous carcinoma: first-line letrozole (added December 2026)", "", [GY019]),
]
NAMES = {P: ["ICON1/ACTION", "GOG 157", "GOG 175", "TRUST", "EORTC 55971", "CHORUS", "SCORPION", "JCOG0602", "CHRONO", "EORTC 55865", "GOG 152", "LION", "LANCE", "OVHIPEC-1", "KOV-HIPEC-01", "GOG 218", "ICON7", "AGO-OVAR 17 BOOST", "AGO-OVAR 12", "AGO-OVAR 16", "TRINOVA-3", "GOG 111/OV10", "GOG 132", "GOG 158", "SCOTROC", "ICON2", "ICON3", "GOG 182/ICON5", "AGO-OVAR 7", "AGO-OVAR 9", "NCIC OV16", "JGOG 3016", "MITO-7", "GOG 262", "ICON8", "ICON8B", "GOG 252", "iPocc", "GOG 114/172", "OV21/PETROC", "JGOG 3017", "mEOC/GOG 241", "EWOC-1", "GOG 212", "NRG GY019", "MIMOSA", "EORTC 55041"]}
UNREADABLE = [
    "AGO-OVAR 5 (epirubicin added to carboplatin-paclitaxel): abstract not readable, trial left out",
    "GOG 111, OV10, GOG 132 and AGO-OVAR 3: original abstracts not read, figures from a 2003 review by the GOG 111 author (no hazard ratios there)",
    "GOG 104 and After-6: no trial-level figures read, covered through the Cochrane reviews",
    "iPocc: overall survival figures not read; AGO-OVAR 16: PFS figures not read",
    "FLORA-5: only the January 2024 futility news, no trial report found",
]
NO_RESULTS = ["LANCE phase III part (NCT04575935): minimally invasive vs open interval debulking, accrual ongoing at the 2024 pilot report",
    "OVHIPEC-2 / ENGOT-ov52 (NCT03772028): HIPEC at primary surgery, 538 patients, active, not recruiting (registry copy at ctv.veeva.com)",
    "CHIPPI (NCT03842982): HIPEC at primary or interval surgery, 362 patients, active, not recruiting (registry copy at ctv.veeva.com)",
    "KOV-HIPEC-04 / FOCUS: HIPEC at interval surgery, design abstracts only (ESMO Asia 2023, ESMO 2024)",
]
ERRORS = []
