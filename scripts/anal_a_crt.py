"""Anal canal A: definitive chemoradiation - RT vs CRT, chemotherapy comparisons, secondary analyses of the
randomised trials, and reviews. Boxes go on Anal_canal/Randomized.

Source notes: /mnt/project-files/neoro-notes/anal/anal_A_chemoradiation.md (research session 23 December 2026).
Treatment time (Ben-Josef 2010, PARADAC) is on Anal_canal/RT_Technique (module anal_b_rt).
Defines BOXES, NAMES and UNREADABLE for scripts/gen_anal.py.
"""
from neoro_lib import E, a
from anal_common import PL

RND = "Anal_canal/Randomized"
AHRQ_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11807441/"
EVIQ_URL = "https://www.eviq.org.au/Medical-oncology/Colorectal/Anal/82-Anal-definitive-mitomycin-and-fluorouracil-chem"

# ============================================================== RT alone vs chemoradiation

ACT1 = E("UKCCCR ACT I (UK) - original report and 13-year follow-up", "RT alone vs RT with 5-FU and mitomycin", [
    "Randomised phase III, 585 patients randomised December 1987 - March 1994 at 56 centres (577 eligible: 285 RT, 292 chemoradiation). RT 45 Gy in 20 or 25 fractions over 4-5 weeks; good responders at 6 weeks had a boost (iridium implant 25 Gy or external beam 15 Gy in 6 fractions). Chemoradiation arm: 5-FU 1000 mg/m2 x 4 days or 750 mg/m2 x 5 days by continuous infusion in the first and last weeks of RT, and mitomycin 12 mg/m2 on day 1.",
    "UKCCCR Anal Cancer Trial Working Party. Epidermoid anal cancer: results from the UKCCCR randomised trial of radiotherapy alone versus radiotherapy, 5-fluorouracil, and mitomycin. Lancet 1996;348(9034):1049-1054. "
    + PL("Epidermoid anal cancer: results from the UKCCCR randomised trial of radiotherapy alone versus radiotherapy, 5-fluorouracil, and mitomycin", "UKCCCR", 1996, pmid=8874455, doi="10.1016/S0140-6736(96)03409-5") + ".",
    "Northover J, Glynne-Jones R, Sebag-Montefiore D, et al. Chemoradiation for the treatment of epidermoid anal cancer: 13-year follow-up of the first randomised UKCCCR Anal Cancer Trial (ACT I). Br J Cancer 2010;102(7):1123-1128. "
    + PL("Chemoradiation for the treatment of epidermoid anal cancer: 13-year follow-up of the first randomised UKCCCR Anal Cancer Trial (ACT I)", "Northover", 2010, pmid=20354531, doi="10.1038/sj.bjc.6605605") + ".",
    ("1996 report (abstract), median follow-up 42 months:", [
        "Local failure 59% (164/279) with RT vs 36% (101/283) with chemoradiation, RR 0.54 (95% CI 0.42-0.69), p&lt;0.0001.",
        "Anal cancer death RR 0.71 (0.53-0.95), p=0.02; overall survival RR 0.86 (0.67-1.11), p=0.25.",
    ]),
    ("2010 report, median follow-up 13.1 years (chemoradiation vs RT):", [
        "Locoregional relapse HR 0.46 (95% CI 0.35-0.60), p&lt;0.001: 33.8% vs 59.1%, 25.3 fewer per 100 treated at 12 years (17.5-32.0).",
        "Relapse-free survival HR 0.70 (0.58-0.84), p&lt;0.001; colostomy-free survival HR 0.76 (0.63-0.91), p=0.004.",
        "Anal cancer death HR 0.67 (0.51-0.88), p=0.004: 36.2% vs 48.7%, 12.5 fewer per 100 at 12 years.",
        "Overall survival HR 0.86 (0.70-1.04), p=0.12; median 7.6 vs 5.4 years; 12-year 33.1% vs 27.5%.",
        "Excess of non-anal-cancer deaths with chemoradiation in the first 5 years, 9.1% (95% CI 3.6-14.6), almost gone by 10 years. Second cancers 34 vs 18 (p=0.03). 84% of recurrences were within 2 years.",
    ]),
    "Toxicity: early morbidity more frequent with chemoradiation, late morbidity similar (1996). Late effects in 2010 (chemoradiation vs RT): ulcers or necrosis 8% vs 6%, anorectal 29% vs 27%, genitourinary 4% vs 4%, skin 21% vs 18% (all not significant).",
    "Conclusion (2010): \"The clear benefit of chemoradiation outweighs an early excess risk of non-anal cancer deaths\", and the benefit is still seen 12 years after treatment.",
], read=[("PMC full text (2010)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2853094"),
         ("CTSU abstract page (1996)", "https://www.ctsu.ox.ac.uk/publications/326948")])

EORTC = E("EORTC 22861", "RT alone vs RT with 5-FU and mitomycin, locally advanced anal cancer", [
    "Randomised phase III, 110 patients (1987-1994), T3-4 N0-3 or T1-2 N1-3. RT 45 Gy in 1.8 Gy fractions, a 6-week rest, then a boost of 20 Gy (partial response) or 15 Gy (complete response). Chemotherapy: 5-FU 750 mg/m2/day by continuous infusion on days 1-5 and 29-33, and mitomycin 15 mg/m2 on day 1.",
    "Bartelink H, Roelofsen F, Eschwege F, et al. Concomitant radiotherapy and chemotherapy is superior to radiotherapy alone in the treatment of locally advanced anal cancer: results of a phase III randomized trial of the European Organization for Research and Treatment of Cancer Radiotherapy and Gastrointestinal Cooperative Groups. J Clin Oncol 1997;15(5):2040-2049. "
    + PL("Concomitant radiotherapy and chemotherapy is superior to radiotherapy alone in the treatment of locally advanced anal cancer", "Bartelink", 1997, pmid=9164216, doi="10.1200/JCO.1997.15.5.2040") + ".",
    ("Outcomes (RT vs chemoradiation, abstract; median follow-up not read):", [
        "Complete remission 54% vs 80%; 85% vs 96% after surgical resection.",
        "Locoregional control better with chemoradiation (p=.02), an 18% gain at 5 years; colostomy-free interval better (p=.002), with a 32% higher colostomy-free rate at 5 years; event-free survival better (p=.03).",
        "Survival similar; 5-year overall survival 56% for the whole group.",
    ]),
    "Toxicity: no significant difference in severe side effects; anal ulcers more frequent with chemoradiation.",
    "Conclusion (paraphrased): adding chemotherapy improved locoregional control and reduced the need for colostomy, without a significant increase in late side effects.",
], read=[("Scilit abstract", "https://scilit.com/publications/bfdfd757921e6942ca0000782af49f41")], tags=["Abstract only"])

# ============================================================== chemotherapy comparisons

RTOG8704 = E("RTOG 87-04 / ECOG 1289 (US Intergroup)", "RT with 5-FU vs RT with 5-FU and mitomycin", [
    "Randomised phase III, 310 randomised August 1988 - December 1991, 291 assessable. Pelvic RT 45-50.4 Gy; 5-FU 1000 mg/m2/day x 4 days; mitomycin arm added 10 mg/m2 x 2 doses. A positive post-treatment biopsy was salvaged with 9 Gy, 5-FU and cisplatin 100 mg/m2.",
    "Flam M, et al. Role of mitomycin in combination with fluorouracil and radiotherapy, and of salvage chemoradiation in the definitive nonsurgical treatment of epidermoid carcinoma of the anal canal: results of a phase III randomized intergroup study. J Clin Oncol 1996;14(9):2527-2539. "
    + PL("Role of mitomycin in combination with fluorouracil and radiotherapy, and of salvage chemoradiation", "Flam", 1996, pmid=8823332, doi="10.1200/JCO.1996.14.9.2527") + ".",
    ("Outcomes at 4 years (mitomycin vs 5-FU alone, abstract):", [
        "Positive post-treatment biopsy 7.7% vs 15% (p=.135).",
        "Colostomy 9% vs 22% (p=.002); colostomy-free survival 71% vs 59% (p=.014); disease-free survival 73% vs 51% (p=.0003).",
        "Overall survival not significantly different (78.1% vs 71%, P=.31, as given in the 2024 AHRQ review).",
        "Salvage chemoradiation left 12 of 24 patients (50%) disease-free.",
    ]),
    "Toxicity: grade 4-5 toxicity 23% vs 7% (p&lt;=.001).",
    "Conclusion (paraphrased): mitomycin is justified despite greater toxicity, particularly for large tumours; salvage chemoradiation should be tried before radical surgery for residual disease.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/8823332"),
         ("AHRQ review (OS figure)", AHRQ_URL)], tags=["Abstract only"])

RTOG9811 = E("RTOG 98-11 (US GI Intergroup) - long-term update", "concurrent RT with 5-FU and mitomycin vs induction 5-FU/cisplatin x 2 then RT with 5-FU/cisplatin", [
    "Randomised phase III, 682 randomised October 1998 - June 2005 (649 analysable in 2012). RT at least 45 Gy in 25 fractions, boost to 55-59 Gy in selected patients; IMRT not allowed. Mitomycin arm: 5-FU 1000 mg/m2/day days 1-4 and 29-32 with mitomycin 10 mg/m2 days 1 and 29. Cisplatin arm: 5-FU days 1-4, 29-32, 57-60 and 85-88 with cisplatin 75 mg/m2 days 1, 29, 57 and 85; RT started on day 57. Primary endpoint: disease-free survival. The comparison mixes two variables (drug, and induction with a later RT start).",
    "Ajani JA, Winter KA, Gunderson LL, et al. Fluorouracil, mitomycin, and radiotherapy vs fluorouracil, cisplatin, and radiotherapy for carcinoma of the anal canal: a randomized controlled trial. JAMA 2008;299(16):1914-1921. "
    + PL("Fluorouracil, mitomycin, and radiotherapy vs fluorouracil, cisplatin, and radiotherapy for carcinoma of the anal canal", "Ajani", 2008, pmid=18430910, doi="10.1001/jama.299.16.1914")
    + ". Gunderson LL, Winter KA, Ajani JA, et al. Long-term update. J Clin Oncol 2012;30(35):4344-4351 (exact title not read). "
    + PL("RTOG 98-11 long-term update anal carcinoma", "Gunderson", 2012, pmid=23150707, doi="10.1200/JCO.2012.43.8085") + ".",
    "2008 report (abstract, median follow-up 2.5 years, mitomycin vs cisplatin): 5-year disease-free survival 60% vs 54%, p=.17; 5-year overall survival 75% vs 70%, p=.10; cumulative colostomy 10% vs 19%, p=.02.",
    ("2012 update, 5-year figures (mitomycin vs cisplatin; HR for cisplatin vs mitomycin):", [
        "Disease-free survival 67.8% vs 57.8%, HR 1.39 (95% CI 1.10-1.76), p=.006.",
        "Overall survival 78.3% vs 70.7%, HR 1.37 (1.04-1.81), p=.026 (the HR is printed as 1.39 in the Results text).",
        "Colostomy-free survival 71.9% vs 65.0%, HR 1.29 (0.99-1.67), p=.05; colostomy failure 11.9% vs 17.3%, HR 1.48 (0.98-2.23), p=.074.",
        "Locoregional failure 20.0% vs 26.4%, HR 1.33 (0.97-1.83), p=.087; distant metastasis 13.1% vs 18.1%, HR 1.37 (0.94-2.02), p=.12.",
        "Tumour over 5 cm (DFS HR 1.51) and clinically involved nodes (DFS HR 1.82, OS HR 1.88) were independent adverse factors.",
    ]),
    "Toxicity: acute grade 3-4 haematological toxicity 61.8% vs 42.0% (P&lt;.001); late grade 3-4 toxicity 13.1% vs 10.7% (P=.35).",
    "Conclusion (2012): chemoradiation with 5-FU and mitomycin \"has a statistically significant, clinically meaningful impact on DFS and OS\", and \"RT + FU/MMC remains the preferred standard of care.\"",
], read=[("PMC full text (2012)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3515768/"),
         ("PubMed abstract (2008)", "https://www.pubmed.gov/18430910/")])

ACCORD03 = E("ACCORD 03 (UNICANCER, France)", "2x2 factorial: induction 5-FU/cisplatin vs none, and a high-dose boost (20-25 Gy) vs a standard boost (15 Gy), locally advanced anal cancer", [
    "Randomised phase III, 307 patients (283 completed treatment), tumours 4 cm or more, or under 4 cm with N1-3. Induction: 5-FU 800 mg/m2/day days 1-4 and 29-32 with cisplatin 80 mg/m2 days 1 and 29. Chemoradiation: 45 Gy in 25 fractions with 5-FU and cisplatin in weeks 1 and 5, then the randomised boost. Primary endpoint: colostomy-free survival.",
    "Peiffert D, et al. Induction chemotherapy and dose intensification of the radiation boost in locally advanced anal canal carcinoma: final analysis of the randomized UNICANCER ACCORD 03 trial. J Clin Oncol 2012;30(16):1941-1948. "
    + PL("Induction chemotherapy and dose intensification of the radiation boost in locally advanced anal canal carcinoma: final analysis of the randomized UNICANCER ACCORD 03 trial", "Peiffert", 2012, pmid=22529257, doi="10.1200/JCO.2011.35.4837") + ".",
    ("Outcomes, median follow-up 50 months:", [
        "5-year colostomy-free survival by arm: induction and standard boost 69.6%; induction and high boost 82.4%; no induction and standard boost (reference) 77.1%; no induction and high boost 72.7%.",
        "Induction vs none 76.5% vs 75.0% (P=.37); high vs standard boost 77.8% vs 73.7% (P=.067).",
        "Local control, tumour-free survival, overall survival and toxicity by arm were not read.",
    ]),
    "Conclusion: the authors \"did not find an advantage for either ICT or HD radiation boost\" for colostomy-free survival.",
], read=[("QxMD abstract", "https://www.qxmd.com/r/22529257"),
         ("press report", "https://medicalxpress.com/news/2012-04-benefit-induction-chemo-high-dose-boost.pdf")], tags=["Abstract only"])

ACT2 = E("UK ACT II", "2x2 factorial: mitomycin vs cisplatin with 5-FU and RT, then 2 courses of maintenance 5-FU/cisplatin vs none", [
    "Randomised, open-label phase III, 940 patients at 59 UK centres. RT 50.4 Gy in 28 daily fractions with no planned gap. Mitomycin 12 mg/m2 day 1, or cisplatin 60 mg/m2 days 1 and 29; 5-FU 1000 mg/m2/day days 1-4 and 29-32. Maintenance at weeks 11 and 14. Primary endpoints: complete response at 26 weeks and acute toxicity (chemoradiation question); progression-free survival (maintenance question).",
    "James R, Glynne-Jones R, Meadows H, et al. Mitomycin or cisplatin chemoradiation with or without maintenance chemotherapy for treatment of squamous-cell carcinoma of the anus (ACT II): a randomised, phase 3, open-label, 2x2 factorial trial. Lancet Oncol 2013;14(6):516-524. "
    + PL("Mitomycin or cisplatin chemoradiation with or without maintenance chemotherapy for treatment of squamous-cell carcinoma of the anus (ACT II)", "James", 2013, pmid=23578724, doi="10.1016/S1470-2045(13)70086-X") + ".",
    ("Outcomes, median follow-up 5.1 years:", [
        "Complete response at 26 weeks 90.5% (mitomycin) vs 89.6% (cisplatin), difference -0.9% (95% CI -4.9 to 3.1), p=0.64.",
        "3-year progression-free survival 74% with maintenance vs 73% without, HR 0.95 (0.75-1.21), p=0.70.",
        "Mitomycin vs cisplatin progression-free survival HR 0.95 (0.75-1.19), p=0.63; 3-year overall survival 82-86% across the four arms, with no significant difference for either comparison (eviQ summary of the paper).",
    ]),
    "Toxicity: grade 3-4 haematological 26% (mitomycin) vs 16% (cisplatin); skin 48% vs 47%; GI 16% vs 18%. Chemoradiation completed without delay or dose reduction in 77% vs 72%.",
    "Conclusion: 5-FU and mitomycin with 50.4 Gy in 28 fractions \"should remain standard practice\"; maintenance chemotherapy did not improve progression-free survival.",
], read=[("BVS abstract", "https://pesquisa.bvsalud.org/bvsdip/resource/pt/mdl-23578724"),
         ("eviQ summary (secondary)", EVIQ_URL)], tags=["Abstract only"])

GORDEEV = E("Russian paclitaxel trial (N.N. Blokhin centre; NCT02526953)", "capecitabine and mitomycin chemoradiation with or without weekly paclitaxel", [
    "Randomised phase III (as titled), single centre, 144 patients (72 per arm), 2013-2019. RT 52-54 Gy (T1-2) or 56-58 Gy (T3-4) in 2 Gy fractions. Study arm: mitomycin 10 mg/m2, capecitabine 625 mg/m2 twice daily on RT days and paclitaxel 45 mg/m2 weekly x 5; control: mitomycin 12 mg/m2 and capecitabine 825 mg/m2 twice daily. Primary endpoint: 3-year disease-free survival.",
    "Gordeev SS, Naguslaeva AA, Chernykh MV, et al. The addition of paclitaxel in chemoradiotherapy of anal squamous cell carcinoma: a prospective randomized phase 3 trial. Koloproktologia 2022;21(4):30-38. "
    + PL("The addition of paclitaxel in chemoradiotherapy of anal squamous cell carcinoma: a prospective randomized phase 3 trial", "Gordeev", 2022, doi="10.33878/2073-7556-2022-21-4-30-38") + ".",
    "Outcomes (paclitaxel vs control), median follow-up 39.5 months: complete clinical response at 26 weeks 88.9% vs 75%, p=0.049; 3-year progression-free survival (abstract wording) 87.1% vs 64.4%, p=0.001; 3-year overall survival 95.5% vs 80.0%, p&lt;0.001. No HRs read.",
    "Toxicity: grade 3-4 complications 54.2% vs 48.6%, p=0.617 (abstract). The 2024 AHRQ review gives different toxicity figures (acute harms 56.9% vs 26.4%), so the toxicity data are uncertain.",
    "Conclusion (paraphrased): adding paclitaxel has acceptable toxicity and may improve long-term outcomes. Single centre, not replicated.",
], read=[("abstract (OUCI)", "https://ouci.dntb.gov.ua/works/4E6p3k0l"), ("AHRQ review", AHRQ_URL)], tags=["Abstract only"])

# ============================================================== secondary analyses of the randomised trials

TN9811 = E("RTOG 98-11: outcome by T and N category (Gunderson 2013)", "secondary analysis of 620 of 682 patients, both arms", [
    "Gunderson LL, Moughan J, Ajani JA, et al. Anal carcinoma: impact of TN category of disease on survival, disease relapse, and colostomy failure in US Gastrointestinal Intergroup RTOG 98-11 phase 3 trial. Int J Radiat Oncol Biol Phys 2013;87(4):638-645. "
    + PL("Anal carcinoma: impact of TN category of disease on survival, disease relapse, and colostomy failure in US Gastrointestinal Intergroup RTOG 98-11 phase 3 trial", "Gunderson", 2013, pmid=24035327, doi="10.1016/j.ijrobp.2013.07.035") + ".",
    ("5-year overall survival / disease-free survival / locoregional failure / distant metastasis, and 3-year colostomy failure:", [
        "T2N0 (323 patients): 82% / 72% / 17% / 10% / 11%; T3N0 (96): 74% / 61% / 18% / 14% / 13%; T4N0 (31): 57% / 50% / 37% / 21% / 26%.",
        "T2N+ (99): 70% / 57% / 26% / 27% / 11%; T3N+ (46): 57% / 38% / 44% / 24% / 27%; T4N+ (25): 42% / 31% / 60% / 24% / 24%.",
        "TN category was significant for every endpoint (overall survival P&lt;.0001, colostomy failure P=.01).",
    ]),
    "Conclusion: \"TN category of disease has a statistically significant impact on OS, DFS, LRF, DM, and CF\"; T4N0 and T3-4N+ disease remain the main challenge (paraphrased).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3938865")], tags=["Secondary analysis"])

AJANI = E("RTOG 98-11: tumour diameter and prognostic factors (Ajani 2009, 2010)", "secondary analyses of 644 assessable patients, both arms", [
    "Ajani JA, Winter KA, Gunderson LL, et al. US intergroup anal carcinoma trial: tumor diameter predicts for colostomy. J Clin Oncol 2009;27(7):1116-1121. "
    + PL("US intergroup anal carcinoma trial: tumor diameter predicts for colostomy", "Ajani", 2009, pmid=19139424, doi="10.1200/JCO.2008.19.6857")
    + ". Ajani JA, et al. Prognostic factors derived from a prospective database dictate clinical biology of anal cancer: the intergroup trial (RTOG 98-11). Cancer 2010;116(17):4007-4013. "
    + PL("Prognostic factors derived from a prospective database dictate clinical biology of anal cancer: the intergroup trial (RTOG 98-11)", "Ajani", 2010, pmid=20564111, doi="10.1002/cncr.25188") + ".",
    "Tumour diameter was the only independent pretreatment predictor of time to colostomy (P=.008); cisplatin-based treatment gave more colostomies (P=.03) (2009 abstract).",
    "Tumour over 5 cm, involved nodes and male sex predicted worse disease-free and overall survival. Worst group (over 5 cm and node-positive): 3-year disease-free survival 30%, 4-year overall survival 48%; best group (5 cm or less, node-negative): 74% and 81% (2010 full text).",
], read=[("PMC full text (2010)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3831519"),
         ("Duke Scholars abstract (2009)", "https://scholars.duke.edu/publication/806025")], tags=["Secondary analysis"])

ACT2_TIMING = E("ACT II: best time to assess complete response (Glynne-Jones 2017)", "complete clinical response at 11, 18 and 26 weeks from the start of chemoradiation", [
    "Post-hoc analysis of all 940 ACT II patients, plus 691 assessed at all three time points.",
    "Glynne-Jones R, Sebag-Montefiore D, Meadows HM, et al. Best time to assess complete clinical response after chemoradiotherapy in squamous cell carcinoma of the anus (ACT II): a post-hoc analysis of randomised controlled phase 3 trial. Lancet Oncol 2017;18(3):347-356. "
    + PL("Best time to assess complete clinical response after chemoradiotherapy in squamous cell carcinoma of the anus (ACT II)", "Glynne-Jones", 2017, pmid=28209296, doi="10.1016/S1470-2045(17)30071-2") + ".",
    ("Outcomes, median follow-up 5.1 years:", [
        "Complete clinical response in all 940: 52% at 11 weeks, 71% at 18 weeks, 78% at 26 weeks (64%, 80% and 85% in the 691 assessed at all three).",
        "5-year overall survival with vs without complete response: 83% vs 72% (11 weeks), 84% vs 59% (18 weeks), 87% vs 46% (26 weeks).",
        "Adjusted HR for overall survival: 0.77 (95% CI 0.50-1.18), p=0.22 at 11 weeks; 0.40 (0.26-0.61) at 18 weeks; 0.22 (0.14-0.35) at 26 weeks (both p&lt;0.0001).",
    ]),
    "Conclusion: 26 weeks from the start of treatment is the \"optimum time for assessment of complete clinical response\"; many patients not in complete response at 11 weeks respond by 26 weeks, so early assessment may lead to unnecessary surgery (paraphrased).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5337624")], tags=["Secondary analysis"])

ACT2_CFS = E("ACT II: colostomy-free survival (Glynne-Jones, ASCO 2013)", "tumour- and treatment-related colostomy-free survival by arm and by baseline factors, 884 evaluable patients", [
    "Glynne-Jones R, Kadalayil L, Meadows H, et al. J Clin Oncol 31, 2013 (suppl; abstr 3532). doi:10.1200/jco.2013.31.15_suppl.3532.",
    "5-year colostomy-free survival by arm 65-70%; by T stage T1 86%, T2 77%, T3 57%, T4 47%; N0 72% vs N+ 60%. Men vs women adjusted HR 1.64 (95% CI 1.26-2.14). T stage, sex and baseline haemoglobin were the significant predictors (all p&lt;0.001).",
    "112 colostomies after treatment: 98 for persistent or recurrent disease, 14 for morbidity.",
], read=[("ASCO meeting abstract", "https://ace.asco.org/content/112400/abstract/85267")], tags=["Congress report only", "Secondary analysis"])

# ============================================================== reviews

AHRQ = E("AHRQ comparative-effectiveness review (Troester, JNCI 2024)", "all initial treatments for stage I-III anal squamous cell carcinoma", [
    "Systematic review commissioned to inform the ASCO and ASTRO guidelines: 33 studies (8 randomised); no pooling (\"data pooling was not feasible\"), strength-of-evidence grading.",
    "Troester A, Parikh R, Southwell B, et al. Treatment of stage I-III squamous cell anal cancer: a comparative effectiveness systematic review. J Natl Cancer Inst 2025;117(2):240-252 (online August 2024). "
    + PL("Treatment of stage I-III squamous cell anal cancer: a comparative effectiveness systematic review", "Troester", 2025, pmid=39163501, doi="10.1093/jnci/djae195") + ".",
    ("Findings (strength of evidence):", [
        "Chemoradiation vs RT: no overall survival difference (moderate); fewer disease-specific deaths, RR 0.71 (95% CI 0.53-0.95), and less locoregional failure, RR 0.54 (0.42-0.69) (moderate); more acute harms, 47.9% vs 38.5% (moderate).",
        "Mitomycin vs cisplatin: no significant overall survival difference in either trial, HRs 1.28 (0.90-1.84) and 1.05 (0.80-1.38) (moderate); more acute grade 3 or higher haematological toxicity with mitomycin (moderate).",
        "Induction chemotherapy, maintenance chemotherapy and capecitabine vs infused 5-FU: insufficient evidence.",
    ]),
    "Conclusion (paraphrased): concurrent chemoradiation with 5-FU plus mitomycin or cisplatin is likely more effective than RT alone or single-agent chemoradiation but causes more acute haematological toxicity; most evidence is of low or moderate strength.",
], read=[("PMC full text", AHRQ_URL)], tags=["Systematic review"])

SOUZA = E("Capecitabine in place of 5-FU: meta-analysis (Souza 2016)", "capecitabine-based chemoradiation, pooled single-arm outcomes (no randomised comparison with 5-FU)", [
    "Meta-analysis of 5 studies, 218 patients (2 single-arm phase II, 3 retrospective); capecitabine 500-825 mg/m2 twice daily with RT 50.4-59.4 Gy.",
    "Souza KT, Pereira AAL, Araujo RL, et al. Replacing 5-fluorouracil by capecitabine in localised squamous cell carcinoma of the anal canal: systematic review and meta-analysis. Ecancermedicalscience 2016;10:699. "
    + PL("Replacing 5-fluorouracil by capecitabine in localised squamous cell carcinoma of the anal canal: systematic review and meta-analysis", "Souza", 2016, pmid=28105070, doi="10.3332/ecancer.2016.699") + ".",
    "Complete response at 6 months 88% (95% CI 83-94%; 3 studies, 132 patients); overall complete response 91% (87-95%). Grade 3-4 dermatitis 23-63%, haematological 5-16% (ranges, not pooled).",
    "Conclusion (paraphrased): capecitabine is an acceptable, more convenient alternative to infused 5-FU, limited by the absence of randomised data.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5221636")], tags=["Meta-analysis", "Non-randomised studies"])

ONGOING = ("Randomised trials of immunotherapy after chemoradiation have no results yet: ECOG-ACRIN EA2165 (nivolumab vs observation after chemoradiation for stage IIB-IIIC disease; NCT03233711; "
           + a("https://www.mycancergenome.org/content/clinical_trials/NCT03233711/", "listing") + ") and the German RADIANCE trial (chemoradiation with or without durvalumab, randomised phase II; NCT04230759). "
           "No meta-analysis of randomised trials on chemoradiation vs RT, mitomycin vs cisplatin or induction chemotherapy was found; the 2024 AHRQ review did not pool.")

BOXES = [
    (RND, "after:Primary_RT_vs._Chemo-RT", "RT alone vs chemoradiation: original reports read again, with ACT I 13-year results", "",
     [ACT1, EORTC]),
    (RND, "after:Primary_Chemo-RT:_Chemo_comparisons", "Chemotherapy with RT: randomised trials and long-term results", "",
     [RTOG8704, RTOG9811, ACCORD03, ACT2, GORDEEV]),
    (RND, "after:Primary_Chemo-RT:_Chemo_comparisons", "What the randomised trials show about prognosis and response timing", "",
     [TN9811, AJANI, ACT2_TIMING, ACT2_CFS]),
    (RND, "after:Primary_Chemo-RT:_Chemo_comparisons", "Systematic reviews and ongoing trials", ONGOING,
     [AHRQ, SOUZA]),
]

NAMES = {
    RND: ["UKCCCR ACT I (1996, 13-year)", "EORTC 22861", "RTOG 87-04", "RTOG 98-11 (2008, 2012 long-term)", "ACCORD 03",
          "ACT II", "Russian paclitaxel trial (Gordeev 2022)", "RTOG 98-11 TN analysis (2013)",
          "RTOG 98-11 prognostic factors (2009, 2010)", "ACT II response timing (2017)", "ACT II colostomy-free survival (2013)",
          "AHRQ review (JNCI 2024)", "Souza 2016 capecitabine meta-analysis"],
}

UNREADABLE = [
    "ACT II main paper (Lancet Oncol 2013): full text not reached; abstract and an eviQ summary only.",
    "ACCORD 03 (J Clin Oncol 2012): abstract only; local control, overall survival and toxicity by arm not read (ascopubs.org blocked).",
    "EORTC 22861 (J Clin Oncol 1997): abstract only; follow-up and per-arm 5-year rates not read; no long-term report found.",
    "RTOG 87-04 and RTOG 98-11 primary reports: abstracts only (the RTOG 98-11 2012 update was read in full).",
    "EA2165 (nivolumab after chemoradiation) and RADIANCE (durvalumab): no results.",
]
