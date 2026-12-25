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
        "@@ACTIONNUM@@",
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
        "5-year recurrence 20% vs 23%.",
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
    C("Onda T, Satoh T, Ogawa G, et al", "Comparison of survival between primary debulking surgery and neoadjuvant chemotherapy for stage III/IV ovarian, tubal and peritoneal cancers in phase III randomised trial", "Eur J Cancer 2020 (volume and pages not read)", "Onda", 2020, doi="10.1016/j.ejca.2020.02.020"),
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
    C("Tius V, Vizzielli G, et al", "Surgical timing in advanced ovarian cancer during the TRUST trial era: A systematic review, meta-analysis and study-level meta-regression of randomized controlled trials", "Eur J Surg Oncol 2025 (published online December 2025; volume not read)", "Tius", 2025, doi="10.1016/j.ejso.2025.111355")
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
    C("van der Burg ME, van Lent M, Buyse M, et al", "The effect of debulking surgery after induction chemotherapy on the prognosis in advanced epithelial ovarian cancer", "N Engl J Med 1995 (volume and pages not read)", "van der Burg", 1995, pmid=7845426),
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
    C("Tangjitgamol S, Manusirivithaya S, Laopaiboon M, Lumbiganon P, Bryant A", "Interval debulking surgery for advanced epithelial ovarian cancer", "Cochrane Database Syst Rev CD006014 (version not read)", "Tangjitgamol", 2013),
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


# ==== TAIL: boxes and lists
_TO = "after:Treatment_Overview"
_CT = "after:Chemotherapy"
BOXES = [  # (page, place, box heading, intro sentence, [entries])
    (P, _TO, "Early stage: surgical staging (added December 2026)", "", [MAGGIONI]),
    (P, _CT, "Early stage: adjuvant chemotherapy (added December 2026)", "", [ICON1_ACTION, ICON1_LONG, ACTION_LONG, COCHRANE_EARLY, GOG157, GOG175, BOLIS, YOUNG1990, GOG95]),
    (P, _TO, "Advanced disease: primary surgery or neoadjuvant chemotherapy with interval surgery (added December 2026)", "", [TRUST, EORTC55971, CHORUS, POOLED, SCORPION, JCOG0602, COCHRANE_NACT, MA_NACT, CHRONO, COADA]),
    (P, _TO, "Advanced disease: interval debulking after incomplete primary surgery (added December 2026)", "", [EORTC55865, GOG152, COCHRANE_IDS]),
    (P, _TO, "Advanced disease: lymphadenectomy, laparoscopy and minimally invasive surgery (added December 2026)", "", [LION, PANICI, RUTTEN, LANCE]),
]
NAMES = {P: ["ICON1/ACTION", "GOG 157", "GOG 175", "TRUST", "EORTC 55971", "CHORUS", "SCORPION", "JCOG0602", "CHRONO", "EORTC 55865", "GOG 152", "LION", "LANCE"]}
UNREADABLE = []
NO_RESULTS = ["LANCE phase III part (NCT04575935): minimally invasive vs open interval debulking, accrual ongoing at the 2024 pilot report"]
ERRORS = []
