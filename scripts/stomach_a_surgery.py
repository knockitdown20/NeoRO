"""Stomach update (December 2026), part A: surgery for resectable gastric cancer (minimally invasive vs open
gastrectomy, extent of resection and lymph node dissection, splenectomy, bursectomy, function-preserving
surgery, surgical approach) and adjuvant systemic therapy after gastrectomy (chemotherapy, immunotherapy,
prophylactic HIPEC).

Every number comes from the research notes
/mnt/project-files/neoro-notes/stomach/stomach_A_surgery_adjuvant_chemo.md (23 Dec 2026), read at the
sources listed in each entry's "Read at" line. Merged by gen_stomach.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from stomach_common import PL, GR, refs, sp

P = "Stomach/Resectable"

# ============================================================== laparoscopic / minimally invasive vs open

KLASS01 = E("KLASS-01 long-term (Korea, KLASS Group; NCT00452751)", "laparoscopic distal gastrectomy (LDG) vs open distal gastrectomy (ODG), clinical stage I (T1N0, T1N1, T2aN0) gastric adenocarcinoma, age 20-80", [
    "Randomised phase III non-inferiority trial, 13 Korean institutions (15 surgeons); 1416 randomised (LDG 705, ODG 711); intention-to-treat population 1359 (673 vs 686), per-protocol 1255; accrual January 2006 - August 2010. Primary endpoint 5-year OS; non-inferiority margin -5% (HR 1.54).",
    "Kim HH, Han SU, Kim MC, et al. Effect of laparoscopic distal gastrectomy vs open distal gastrectomy on long-term survival among patients with stage I gastric cancer: the KLASS-01 randomized clinical trial. JAMA Oncol 2019;5(4):506-513."
    + sp(PL("Effect of Laparoscopic Distal Gastrectomy vs Open Distal Gastrectomy on Long-term Survival Among Patients With Stage I Gastric Cancer: The KLASS-01 Randomized Clinical Trial", "Kim", 2019, pmid=30730546, doi="10.1001/jamaoncol.2018.6727")),
    ("Outcomes (LDG vs ODG), median follow-up 99.8 months:", [
        "5-year OS 94.2% (95% CI 92.4-96.0) vs 93.3% (91.4-95.2), log-rank p=0.64; difference 0.9 percentage points (lower bound of the 1-sided 97.5% CI -1.6); HR 0.93 (upper bound of the 1-sided 97.5% CI 1.26); non-inferiority met.",
        "5-year cancer-specific survival 97.1% (95.9-98.4) vs 97.2% (95.9-98.4), p=0.91; HR 0.97.",
        "Recurrence 38 (5.6%) vs 33 (4.8%), p=0.49; locoregional 1.9% vs 1.0%. Deaths 79 (11.7%) vs 85 (12.4%).",
        "Per-protocol results consistent. Crossover: 63 ODG to LDG, 22 LDG to ODG.",
    ]),
    "Toxicity: not part of this report (short-term morbidity published separately in the 2010 interim report).",
    "Conclusion: LDG gave non-inferior survival and is an oncologically safe alternative to open surgery for clinical stage I distal gastric cancer when done by experienced surgeons.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6459124")])

KLASS02 = E("KLASS-02 (Korea, KLASS Group; NCT01456598)", "laparoscopic vs open D2 distal gastrectomy, locally advanced gastric cancer (preoperative cT2-4a), age 20-80", [
    "Randomised phase III non-inferiority trial; 1050 randomised, 974 analysed (492 laparoscopic, 482 open; R0 resections); accrual November 2011 - April 2015. Primary endpoint 3-year relapse-free survival (RFS); margin HR 1.43 (8% difference in 3-year RFS).",
    "3-year report: Long-term outcomes of laparoscopic distal gastrectomy for locally advanced gastric cancer: the KLASS-02-RCT randomized clinical trial. J Clin Oncol 2020 (listed as JCO 2019 online in the INCa bulletin; authors, volume, pages, DOI and PMID not read)."
    + sp(PL("Long-Term Outcomes of Laparoscopic Distal Gastrectomy for Locally Advanced Gastric Cancer: The KLASS-02-RCT Randomized Clinical Trial", "", 2020)),
    "5-year report: Son SY, Hur H, Hyung WJ, et al. Laparoscopic vs open distal gastrectomy for locally advanced gastric cancer: 5-year outcomes of the KLASS-02 randomized clinical trial. JAMA Surg 2022;157(10):879-886."
    + sp(PL("Laparoscopic vs Open Distal Gastrectomy for Locally Advanced Gastric Cancer: 5-Year Outcomes of the KLASS-02 Randomized Clinical Trial", "Son", 2022, pmid=35857305, doi="10.1001/jamasurg.2022.2749")),
    ("3-year outcomes (laparoscopic vs open; follow-up not read; from the abstract as reproduced by INCa):", [
        "3-year RFS 80.3% (95% CI 76.0-85.0) vs 81.3% (77.0-85.0), log-rank p=0.726.",
        "HR stratified by surgeon 1.035 (0.762-1.406; log-rank p=0.827; non-inferiority p=0.039); stratified by pathological stage HR 1.020 (non-inferiority p=0.030). OS not read.",
    ]),
    ("5-year outcomes (full analysis set 492 vs 482), median follow-up 69.4 months (68.0 vs 70.1):", [
        "5-year RFS 79.5% (75.9-83.2) vs 81.1% (77.7-84.8), not significantly different (no HR or p value printed in the text).",
        "5-year OS 88.9% (86.0-91.8) vs 88.7% (85.8-91.6).",
        "Recurrences 93 (18.9%) vs 80 (16.6%); of all recurrences, peritoneal 42.1%, haematogenous 20.8%, locoregional 13.2%, distant nodal 9.8%; no difference in location.",
    ]),
    "Toxicity: late complications (more than 21 days after surgery) 6.5% vs 11.0%, p=0.01; intestinal obstruction 2.6% vs 5.0%, p=0.06. Toxicity not read in the 3-year report.",
    "Conclusion: laparoscopic D2 distal gastrectomy was comparable to open surgery for RFS, and the 5-year results support non-inferiority, with fewer late complications; far-advanced disease was not assessed.",
], read=[("INCa bulletin 458 (3-year abstract)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-458/long-term-outcomes-of-laparoscopic-distal-gastrectomy-for-locally-advanced-gastric-cancer-the-klass-02-rct-randomized-clinical-trial"),
         ("full text (PMC, 5-year report)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9301593")],
   tags=["3-year report: Abstract only, figures from a secondary report"])

CLASS01 = E("CLASS-01 (China, CLASS Group, 14 centres; NCT01609309)", "laparoscopic vs open D2 distal gastrectomy, clinical T2-4a N0-3 M0 gastric cancer", [
    "Randomised non-inferiority trial; 1056 randomised (528 per arm), 1039 operated (519 vs 520); accrual September 2012 - December 2014. Primary endpoint 3-year DFS; margin -10%. For 5-year OS, non-inferiority was defined as the 1-sided 95% CI excluding a 10-percentage-point difference.",
    "Yu J, Huang C, Sun Y, et al. Effect of laparoscopic vs open distal gastrectomy on 3-year disease-free survival in patients with locally advanced gastric cancer: the CLASS-01 randomized clinical trial. JAMA 2019;321(20):1983-1992."
    + sp(PL("Effect of Laparoscopic vs Open Distal Gastrectomy on 3-Year Disease-Free Survival in Patients With Locally Advanced Gastric Cancer: The CLASS-01 Randomized Clinical Trial", "Yu", 2019, pmid=31135850, doi="10.1001/jama.2019.5359")),
    "5-year report: Huang C, Liu H, Hu Y, et al. Laparoscopic vs open distal gastrectomy for locally advanced gastric cancer: five-year outcomes from the CLASS-01 randomized clinical trial. JAMA Surg 2022;157(1):1-9."
    + sp(PL("Laparoscopic vs Open Distal Gastrectomy for Locally Advanced Gastric Cancer: Five-Year Outcomes From the CLASS-01 Randomized Clinical Trial", "Huang", 2022, pmid=34668963, doi="10.1001/jamasurg.2021.5104")),
    ("3-year outcomes (laparoscopic vs open), median follow-up 37.9 months:", [
        "3-year DFS 76.5% vs 77.8%; difference -1.3% (1-sided 97.5% CI -6.5% upwards), non-inferiority met; adjusted HR 1.07 (95% CI 0.83-1.39), p=0.59.",
        "3-year OS 83.1% vs 85.2%; adjusted HR 1.19 (0.87-1.64), p=0.28.",
        "Cumulative recurrence 18.8% vs 16.5%; subdistribution HR 1.15 (0.86-1.54), p=0.35.",
        "About 24% were pathological T1; a post hoc analysis excluding pathological stage I gave a lower bound of -10.6%.",
    ]),
    ("5-year outcomes, median follow-up 71 months:", [
        "5-year OS 72.6% vs 76.3%; HR 1.17 (0.93-1.48), p=0.19; adjusted HR 1.14 (0.89-1.46), p=0.25.",
        "5-year OS by stage: I 90.0% vs 88.5%; II 79.1% vs 84.5%; III 58.6% vs 59.5%.",
        "Gastric cancer death HR 1.14 (0.87-1.49), p=0.34. Restricted mean survival time at 60 months 51.5 vs 52.5 months, p=0.27.",
    ]),
    "Conclusion: laparoscopic distal gastrectomy did not give inferior 3-year DFS, and 5-year OS did not differ significantly; it is an option for locally advanced gastric cancer when done by experienced surgeons at high-volume centres.",
], read=[("full text (PMC, 3-year report)", "https://pmc.ncbi.nlm.nih.gov/articles/6547120"),
         ("full text (PMC, 5-year report)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8529527")])

JCOG0912 = E("JCOG0912 (Japan, JCOG, 33 institutions; UMIN000003319)", "laparoscopy-assisted distal gastrectomy (LADG) vs open distal gastrectomy (ODG) with nodal dissection, clinical stage IA or IB gastric cancer", [
    "Randomised phase III non-inferiority trial; 921 patients (ODG 459, LADG 462), 912 (99%) received the assigned surgery; accrual March 2010 - November 2013. Primary endpoint RFS; margin HR 1.54.",
    "Katai H, Mizusawa J, Katayama H, et al. Survival outcomes after laparoscopy-assisted distal gastrectomy versus open distal gastrectomy with nodal dissection for clinical stage IA or IB gastric cancer (JCOG0912): a multicentre, non-inferiority, phase 3 randomised controlled trial. Lancet Gastroenterol Hepatol 2020;5(2):142-151."
    + sp(PL("Survival outcomes after laparoscopy-assisted distal gastrectomy versus open distal gastrectomy with nodal dissection for clinical stage IA or IB gastric cancer (JCOG0912): a multicentre, non-inferiority, phase 3 randomised controlled trial", "Katai", 2020, pmid=31757656, doi="10.1016/S2468-1253(19)30332-2")),
    ("Outcomes (ODG vs LADG; follow-up not read):", [
        "5-year RFS 94.0% (95% CI 91.4-95.9) vs 95.1% (92.7-96.8); HR 0.84 (90% CI 0.56-1.27); p=0.0075 for non-inferiority. OS not read.",
    ]),
    "Toxicity: most common grade 3-4 event bowel obstruction, 2% vs 1%; no treatment-related deaths.",
    "Conclusion: LADG was non-inferior to ODG for RFS in clinical stage I gastric cancer and should be considered a standard option when done by experienced surgeons.",
], read=[("INCa bulletin 431", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-431/tra301/survival-outcomes-after-laparoscopy-assisted-distal-gastrectomy-versus-open-distal-gastrectomy-with-nodal-dissection-for-clinical-stage-ia-or-ib-ga"),
         ("PMC commentary", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8110337/")],
   tags=["Abstract only", "Figures from a secondary report"])

JLSSG0901 = E("JLSSG0901 5-year (Japan, Japanese Laparoscopic Surgery Study Group, 37 institutions)", "laparoscopy-assisted distal gastrectomy (LADG) vs open distal gastrectomy (ODG) with D2 dissection, locally advanced gastric cancer", [
    "Randomised phase II/III non-inferiority trial; 507 patients (ODG 255, LADG 252), full analysis set 502 (254 vs 248); accrual November 2009 - July 2016. Primary endpoint 5-year RFS; margin HR 1.31.",
    "Etoh T, Ohyama T, Sakuramoto S, et al. Five-year survival outcomes of laparoscopy-assisted vs open distal gastrectomy for advanced gastric cancer: the JLSSG0901 randomized clinical trial. JAMA Surg 2023;158(5):445-454."
    + sp(PL("Five-Year Survival Outcomes of Laparoscopy-Assisted vs Open Distal Gastrectomy for Advanced Gastric Cancer: The JLSSG0901 Randomized Clinical Trial", "Etoh", 2023, pmid=36920382, doi="10.1001/jamasurg.2023.0096")),
    ("Outcomes (ODG vs LADG), median follow-up 67.9 months:", [
        "5-year RFS 73.9% (95% CI 68.7-79.5) vs 75.7% (70.5-81.2); HR 0.96 (90% CI 0.72-1.26); one-sided non-inferiority p=0.03.",
        "5-year OS 79.8% (75.0-84.9) vs 81.7% (77.0-86.7); HR 0.83 (95% CI 0.57-1.21), p=0.34.",
        "Recurrence patterns similar.",
    ]),
    "Toxicity: grade 3 or higher postoperative complications 4.7% vs 3.5%, p=0.64.",
    "Conclusion: LADG with D2 dissection was non-inferior to ODG for 5-year RFS when done by qualified surgeons and could become a standard treatment for locally advanced gastric cancer.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/10018406")],
   tags=["Randomised phase II/III"])

LOGICA = E("LOGICA (Netherlands, 10 centres; NCT02248519)", "laparoscopic vs open gastrectomy (total or distal), resectable cT1-4aN0-3bM0 gastric adenocarcinoma in a Western population (preoperative chemotherapy 67% vs 78%)", [
    "Randomised multicentre trial; 227 patients (laparoscopic 115, open 112); accrual 2015-2018. Primary endpoint hospital stay.",
    "Laparoscopic versus open gastrectomy for gastric cancer (LOGICA): a multicenter randomized clinical trial. J Clin Oncol 2021;39(9):978-989 (authors not read)."
    + sp(PL("Laparoscopic Versus Open Gastrectomy for Gastric Cancer (LOGICA): A Multicenter Randomized Clinical Trial", "", 2021, pmid=34581617, doi="10.1200/JCO.20.01540")),
    ("Outcomes (laparoscopic vs open), follow-up 1 year for OS:", [
        "Median hospital stay 7 days in both arms, p=0.34.",
        "Blood loss 150 vs 300 mL (p less than 0.001); operating time 216 vs 182 min (p less than 0.001).",
        "R0 95% vs 95%; median node yield 29 vs 29 (p=0.49).",
        "1-year OS 76% vs 78% (p=0.74). Global quality-of-life differences +1.5 to +3.6 (confidence intervals include zero).",
    ]),
    "Toxicity: postoperative complications 44% vs 42% (p=0.91); in-hospital mortality 4% vs 7% (p=0.40); 30-day readmission 9.6% vs 9.1%.",
    "Conclusion: laparoscopic gastrectomy did not shorten hospital stay; complications and oncological efficacy did not differ.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/34581617/")],
   tags=["Abstract only", "Early results only"])

STOMACH = E("STOMACH trial 3-year survival (Europe, 13 hospitals)", "open total gastrectomy (OTG) vs minimally invasive total gastrectomy (MITG) with modified D2 dissection, advanced gastric cancer after neoadjuvant chemotherapy", [
    "Small randomised trial (phase not stated); 96 patients (OTG 49, MITG 47). This report is a (retrospective) analysis of the trial with 3-year survival as its primary endpoint.",
    "van der Wielen N, Daams F, Rosati R, et al. Three-year survival and distribution of lymph node metastases in gastric cancer following neoadjuvant chemotherapy: results from a European randomized clinical trial. Published 19 July 2023 (journal not read; the DOI prefix is that of Surg Endosc; volume, pages and PMID not read)."
    + sp(PL("Three-year survival and distribution of lymph node metastases in gastric cancer following neoadjuvant chemotherapy: results from a European randomized clinical trial", "van der Wielen", 2023, doi="10.1007/s00464-023-10278-5")),
    ("Outcomes (OTG vs MITG):", [
        "3-year survival 57.1% vs 46.8%, p=0.186 (adjusted p=0.357).",
        "Mean node yield 44.3 vs 40.7 (p=0.209). Pathologist-confirmed D2 dissection only 30% vs 36%.",
        "Tier 2 nodal metastases 19.6% vs 43.5% (p=0.024), driven by station 7 (attributed to chance); tier 2 involvement predicted worse OS (p=0.016).",
    ]),
    "Conclusion: no difference in 3-year survival or node yield; MITG appears safe and may be an alternative; the small groups limit the conclusions.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10462494")],
   tags=["Secondary analysis of a small randomised trial"])

ROBOTIC = E("Robotic vs laparoscopic distal gastrectomy (China, Fujian; NCT03313700)", "robotic distal gastrectomy (RDG) vs laparoscopic distal gastrectomy (LDG), resectable gastric cancer", [
    "Open-label randomised phase II non-inferiority trial; 300 randomised, modified intention-to-treat 283 (RDG 141, LDG 142); accrual September 2017 - January 2020. Primary endpoint 3-year DFS.",
    "Lu J, Xu BB, Zheng HL, et al. Robotic versus laparoscopic distal gastrectomy for resectable gastric cancer: a randomized phase 2 trial. Nat Commun 2024;15:4668."
    + sp(PL("Robotic versus laparoscopic distal gastrectomy for resectable gastric cancer: a randomized phase 2 trial", "Lu", 2024, pmid=38821945, doi="10.1038/s41467-024-49013-6")),
    ("Outcomes (RDG vs LDG), median follow-up 48.0 months:", [
        "3-year DFS 85.8% vs 73.2%; difference 12.6% (95% CI 3.3-21.9), p=0.011; multivariable HR 0.541 (0.314-0.932), p=0.027.",
        "3-year OS 88.7% vs 78.0%; difference 10.7% (2.0-19.3); HR 0.542 (0.296-0.994).",
        "3-year cumulative recurrence 12.1% vs 21.1%; HR 0.546 (0.302-0.990), p=0.046.",
    ]),
    "Toxicity: overall postoperative complications 9.2% vs 17.6% (from the earlier short-term report, as quoted).",
    "Conclusion: RDG was non-inferior to LDG for 3-year DFS; possible superiority needs a dedicated trial.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11143299")],
   tags=["Randomised phase II"])

JIANG = E("Jiang meta-analysis (randomised trials only)", "laparoscopic (LG) vs open gastrectomy (OG), advanced gastric cancer", [
    "Meta-analysis of 12 randomised trials, 4101 patients (2059 LG, 2042 OG). Whether the JLSSG0901 and CLASS-01 5-year reports were included was not checked.",
    "Jiang J, Ye G, Wang J, et al. The comparison of short- and long-term outcomes for laparoscopic versus open gastrectomy for patients with advanced gastric cancer: a meta-analysis of randomized controlled trials. Front Oncol 2022;12:844803."
    + sp(PL("The Comparison of Short- and Long-Term Outcomes for Laparoscopic Versus Open Gastrectomy for Patients With Advanced Gastric Cancer: A Meta-Analysis of Randomized Controlled Trials", "Jiang", 2022, pmid=35449576, doi="10.3389/fonc.2022.844803")),
    ("Outcomes (LG vs OG):", [
        "OS: 3-year HR 1.02 (95% CI 0.87-1.20), p=0.78; 5-year HR 1.10 (0.90-1.36), p=0.35.",
        "DFS: 3-year HR 1.05 (0.91-1.21), p=0.51; 5-year HR 1.05 (0.84-1.22), p=0.86.",
        "Overall complications OR 0.84 (0.67-1.05), p=0.12; anastomotic leak OR 1.26 (0.82-1.95).",
        "Nodes retrieved: mean difference -1.02 (-1.77 to -0.27), p=0.008.",
    ]),
    "Conclusion: LG gave better short-term outcomes (shorter stay, less blood loss) with comparable complications, mortality and 1-, 3- and 5-year survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/9016843")],
   tags=["Meta-analysis"])

# ============================================================== extent of gastrectomy, function preservation, approach

KLASS05 = E("KLASS-05 (Korea, 10 institutions; NCT02892643)", "laparoscopic proximal gastrectomy with double-tract reconstruction (LPG-DTR) vs laparoscopic total gastrectomy (LTG), upper-third cT1N0M0 gastric cancer", [
    "Open-label randomised phase III superiority trial; 138 enrolled, intention-to-treat 137 (68 LPG-DTR, 69 LTG); accrual October 2016 - September 2018. Co-primary endpoints: haemoglobin change and cumulative vitamin B12 supplementation at 2 years.",
    "Park DJ, Han SU, Hyung WJ, et al. Effect of laparoscopic proximal gastrectomy with double-tract reconstruction vs total gastrectomy on hemoglobin level and vitamin B12 supplementation in upper-third early gastric cancer: a randomized clinical trial. JAMA Netw Open 2023;6(2):e2256004."
    + sp(PL("Effect of Laparoscopic Proximal Gastrectomy With Double-Tract Reconstruction vs Total Gastrectomy on Hemoglobin Level and Vitamin B12 Supplementation in Upper-Third Early Gastric Cancer: A Randomized Clinical Trial", "Park", 2023, doi="10.1001/jamanetworkopen.2022.56004")),
    ("Outcomes (LPG-DTR vs LTG), follow-up 2 years (ended December 2020):", [
        "Haemoglobin change -5.6% vs -6.9%; difference -1.3% (95% CI -4.0 to 1.4), p=0.35. Anaemia 20.6% vs 30.4% (p=0.22).",
        "Mean cumulative vitamin B12 0.4 vs 2.5 mg; difference 2.1 mg (1.3-2.9), p less than 0.001. B12 given 14.7% vs 58.0% (p less than 0.001).",
        "2-year OS 98.5% vs 100% (p=0.33); DFS 98.5% vs 97.1% (p=0.54).",
        "Exploratory QLQ-C30: physical functioning 85.2 vs 79.9 (p=0.03); social functioning 89.5 vs 82.4 (p=0.03).",
    ]),
    "Toxicity: early morbidity 23.5% vs 17.4% (p=0.37); late complications 17.6% vs 10.1% (p=0.31); reflux oesophagitis 2.9% vs 2.9%; anastomotic stricture 2.9% vs 0%.",
    "Conclusion: LPG-DTR needed much less vitamin B12 supplementation with no difference in haemoglobin, complications or survival and may be as safe as LTG; 2-year follow-up is a limitation.",
], read=[("JAMA Network Open article page", "https://jamanetwork.com/journals/jamanetworkopen/article-abstract/2801460")],
   tags=["Early results only"])

KLASS04 = E("KLASS-04 (Korea, multicentre; NCT02595086)", "laparoscopic pylorus-preserving gastrectomy (LPPG) vs laparoscopic distal gastrectomy (LDG), cT1N0M0 mid-stomach gastric cancer", [
    "Randomised multicentre trial; 256 patients. Primary endpoint dumping syndrome at 1 year.",
    "Lee HJ, Kim YW, Park DJ, et al. Laparoscopic pylorus preserving gastrectomy vs distal gastrectomy for early gastric cancer; a multicenter randomized controlled trial (KLASS-04). Ann Surg 2024 (epub 2 September 2024; volume, pages and DOI not read)."
    + sp(PL("Laparoscopic Pylorus Preserving Gastrectomy vs Distal Gastrectomy for Early Gastric Cancer; A Multicenter Randomized Controlled Trial (KLASS-04)", "Lee", 2024, pmid=39219553)),
    ("Outcomes (LPPG vs LDG):", [
        "Dumping at 1 year 13.2% vs 15.8% (p=0.622).",
        "Gallstones 2.33% vs 8.66% (p=0.026); haemoglobin change +0.01 vs -0.76 g/dL (p less than 0.001); serum protein change -0.15 vs -0.35 (p=0.002).",
        "Reflux oesophagitis 17.8% vs 6.3% (p=0.005); grade IV delayed gastric emptying 16.3% vs 3.9% (p=0.001).",
        "3-year OS and DFS no different (one recurrence in each arm).",
    ]),
    "Conclusion: LPPG is an alternative for cT1N0M0 mid-stomach gastric cancer.",
], read=[("BVS/LILACS MEDLINE record", "https://pesquisa.bvsalud.org/bvseps/resource/pt/mdl-39219553")],
   tags=["Abstract only"])

JCOG9502 = E("JCOG9502 10-year (Japan, JCOG, 27 hospitals; NCT00149266)", "left thoracoabdominal (LTA) vs abdominal-transhiatal (TH) total gastrectomy, adenocarcinoma of the oesophagogastric junction or gastric cardia with oesophageal invasion of 3 cm or less", [
    "Randomised phase III; 167 patients (TH 82, LTA 85); accrual July 1995 - December 2003; stopped at the first interim analysis (predictive probability of LTA superiority 3.7%). Primary endpoint OS.",
    "Kurokawa Y, Sasako M, Sano T, et al. 10-year follow-up of the JCOG9502 randomised trial of left thoracoabdominal vs abdominal-transhiatal total gastrectomy (exact title not read). Br J Surg 2015;102(4):341-348."
    + sp(PL("JCOG9502 10-year follow-up: left thoracoabdominal vs abdominal-transhiatal total gastrectomy", "Kurokawa", 2015, pmid=25605628, doi="10.1002/bjs.9764")),
    ("Outcomes (TH vs LTA), median follow-up 10.6 years:", [
        "10-year OS 37% (95% CI 26-47) vs 24% (15-34), p=0.060; HR (LTA vs TH) 1.42 (0.98-2.05). 5-year OS 51% vs 37%.",
        "10-year DFS 36% vs 26%; HR 1.28 (0.87-1.89), p=0.215.",
        "Siewert II (n=95): 10-year OS 35% vs 29%, HR 1.19 (0.72-1.95), p=0.496. Siewert III (n=63, post hoc): 44% vs 22%, HR 1.67 (0.90-3.11), p=0.102.",
    ]),
    "Toxicity: major complications 41% with LTA vs 22% with TH (p=0.008); 2 treatment-related deaths, both after LTA.",
    "Conclusion: the left thoracoabdominal approach did not improve OS or DFS, increased morbidity, and should be avoided for oesophagogastric junction or cardia tumours with oesophageal invasion of 3 cm or less.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5024022")])

# ============================================================== extent of lymph node dissection, splenectomy, bursectomy

IGCSG = E("Italian Gastric Cancer Study Group D1 vs D2, final survival (Italy; ISRCTN11154654)", "D1 vs D2 gastrectomy (D2 without pancreaticosplenectomy), gastric adenocarcinoma, specialised Western centres", [
    "Randomised multicentre trial with intraoperative randomisation; 267 eligible (D1 133, D2 134); accrual June 1998 - December 2006. Primary endpoint OS.",
    "Degiuli M, Sasako M, Ponti A, et al. (Italian Gastric Cancer Study Group). Randomized clinical trial comparing survival after D1 or D2 gastrectomy for gastric cancer. Br J Surg 2014;101(2):23-31."
    + sp(PL("Randomized clinical trial comparing survival after D1 or D2 gastrectomy for gastric cancer", "Degiuli", 2014, doi="10.1002/bjs.9345")),
    ("Outcomes (D1 vs D2), median follow-up 8.8 years in survivors:", [
        "5-year OS 66.5% vs 64.2%, p=0.695.",
        "Disease-specific survival, pT1: 98% vs 83% (p=0.015). pT2-4 node-positive: 38% vs 59% (p=0.055).",
    ]),
    "Toxicity: morbidity 12.0% vs 17.9% (p=0.183); operative mortality 3.0% vs 2.2% (p=0.725).",
    "Conclusion: no 5-year OS difference between D1 and D2; D2 may be preferable for advanced node-positive disease (hypothesis-generating).",
], read=[("BJS (OUP) abstract page", "https://academic.oup.com/bjs/article/101/2/23/6054648")],
   tags=["Abstract only"])

TAIWAN = E("Taiwan D1 vs D3 (single institution)", "D1 vs D3 nodal dissection, gastric cancer", [
    "Randomised single-institution trial (phase not stated); 335 registered, 221 eligible (D1 110, D3 111); accrual October 1993 - August 1999. Primary endpoints 5-year OS and DFS.",
    "Wu CW, Hsiung CA, Lo SS, et al. Nodal dissection for patients with gastric cancer: a randomised controlled trial. Lancet Oncol 2006;7(4):309-315."
    + sp(PL("Nodal dissection for patients with gastric cancer: a randomised controlled trial", "Wu", 2006, pmid=16574546, doi="10.1016/S1470-2045(06)70623-4")),
    ("Outcomes (D3 vs D1), median follow-up 94.5 months in survivors:", [
        "5-year OS 59.5% (95% CI 50.3-68.7) vs 53.6% (44.2-63.0); difference 5.9% (-7.3 to 19.1), log-rank p=0.041.",
        "5-year recurrence (R0, n=215) 40.3% vs 50.6%; difference 10.3% (-3.2 to 23.7), p=0.197.",
    ]),
    "Conclusion: D3 dissection by well-trained, experienced surgeons offered a survival benefit over D1.",
], read=[("NYCU scholar abstract page", "https://scholar.nycu.edu.tw/en/publications/nodal-dissection-for-patients-with-gastric-cancer-a-randomised-co/")],
   tags=["Abstract only"])

COCHRANE = E("Cochrane review (Mocellin et al.), 2015 update", "D2 vs D1 and D3 vs D2 lymphadenectomy, resectable gastric adenocarcinoma", [
    "Systematic review and meta-analysis of 8 randomised trials, 2515 patients.",
    "Extent of lymph node dissection for adenocarcinoma of the stomach. Cochrane Database Syst Rev 2015;2015(8):CD001964 (authors not shown on the page read)."
    + sp(PL("Extent of lymph node dissection for adenocarcinoma of the stomach", "Mocellin", 2015, pmid=26267122, doi="10.1002/14651858.CD001964.pub4")),
    ("Outcomes:", [
        "D2 vs D1 (5 trials): OS HR 0.91 (95% CI 0.71-1.17); DFS (3 trials) HR 0.95 (0.84-1.07); disease-specific survival HR 0.81 (0.71-0.92) (moderate quality); postoperative mortality RR 2.02 (1.34-3.04).",
        "D3 vs D2 (3 Asian trials): OS HR 0.99 (0.81-1.21); postoperative mortality RR 1.67 (0.41-6.73).",
    ]),
    "Conclusion: D2 lymphadenectomy can improve disease-specific survival, but higher postoperative mortality reduces the net benefit.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/26267122/")],
   tags=["Meta-analysis", "Abstract only"])

JCOG0110 = E("JCOG0110 (Japan, JCOG, 36 institutions; NCT00112099)", "total gastrectomy with splenectomy vs spleen preservation, proximal gastric adenocarcinoma not invading the greater curvature", [
    "Randomised multicentre non-inferiority trial; 505 patients (splenectomy 254, preservation 251); accrual June 2002 - March 2009. Primary endpoint OS.",
    "Sano T, Sasako M, Mizusawa J, et al. Randomized controlled trial to evaluate splenectomy in total gastrectomy for proximal gastric carcinoma. Ann Surg 2017;265(2):277-283."
    + sp(PL("Randomized Controlled Trial to Evaluate Splenectomy in Total Gastrectomy for Proximal Gastric Carcinoma", "Sano", 2017, pmid=27280511, doi="10.1097/SLA.0000000000001814")),
    ("Outcomes (splenectomy vs preservation; follow-up not read):", [
        "5-year OS 75.1% vs 76.4%; non-inferiority of spleen preservation confirmed (p=0.025). Hazard ratio not read.",
    ]),
    "Toxicity: splenectomy was associated with higher morbidity and greater blood loss; operating time similar (exact figures not read).",
    "Conclusion: splenectomy should be avoided in total gastrectomy for proximal gastric cancer not invading the greater curvature: it adds morbidity without improving survival.",
], read=[("Europe PMC abstract record", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1097/SLA.0000000000001814&resultType=core&format=json")],
   tags=["Abstract only"])

JCOG1001 = E("JCOG1001 (Japan, JCOG, 57 hospitals; UMIN000003688)", "D2 gastrectomy (total or distal) with omentectomy plus bursectomy vs omentectomy alone, cT3 (SS) to cT4a (SE) resectable gastric adenocarcinoma, age 20-80, BMI less than 30", [
    "Open-label randomised phase III; 1503 enrolled preoperatively, 1204 randomised intraoperatively (602 per arm); accrual June 2010 - March 2015. Primary endpoint OS. Stopped early for futility at the second interim analysis (September 2016; predictive probability of a significant benefit 12.7%).",
    "Kurokawa Y, Doki Y, Mizusawa J, et al. Bursectomy versus omentectomy alone for resectable gastric cancer (JCOG1001): a phase 3, open-label, randomised controlled trial. Lancet Gastroenterol Hepatol 2018 (July issue; volume, pages and DOI not read)."
    + sp(PL("Bursectomy versus omentectomy alone for resectable gastric cancer (JCOG1001): a phase 3, open-label, randomised controlled trial", "Kurokawa", 2018, pmid=29709558)),
    ("Outcomes (no bursectomy vs bursectomy; follow-up not read):", [
        "OS 76.7% (95% CI 72.0-80.6) vs 76.9% (72.6-80.7); HR 1.05 (0.81-1.37), one-sided p=0.65. Both secondary sources read label these as 5-year OS; the time point was not checked against the journal abstract.",
    ]),
    "Toxicity: grade 3-4 operative morbidity 11% (64/601) vs 13% (77/600); pancreatic fistula 2% vs 5% (p=0.032); early deaths 5 vs 1.",
    "Conclusion: bursectomy did not improve survival; D2 gastrectomy with omentectomy alone is the standard for resectable cT3-T4a gastric cancer.",
], read=[("INCa bulletin 372", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-372/tra301/bursectomy-versus-omentectomy-alone-for-resectable-gastric-cancer-jcog1001-a-phase-3-open-label-randomised-controlled-trial"),
         ("QxMD abstract record", "https://read.qxmd.com/read/29709558/bursectomy-versus-omentectomy-alone-for-resectable-gastric-cancer-jcog1001-a-phase-3-open-label-randomised-controlled-trial")],
   tags=["Abstract only", "Figures from a secondary report"])

# ============================================================== adjuvant chemotherapy

ACTSGC = E("ACTS-GC 5-year (Japan, 109 centres)", "adjuvant S-1 for 1 year vs surgery alone after R0 D2 gastrectomy, stage II (excluding T1), IIIA or IIIB gastric cancer (Japanese 13th edition)", [
    "Randomised phase III; 1059 patients (S-1 529, surgery alone 530); accrual October 2001 - December 2004. Primary endpoint OS. S-1 80-120 mg/day by body surface area, 4 weeks on and 2 weeks off, for 1 year.",
    "Sasako M, Sakuramoto S, Katai H, et al. Five-year outcomes of a randomized phase III trial comparing adjuvant chemotherapy with S-1 versus surgery alone in stage II or III gastric cancer. J Clin Oncol 2011;29(33):4387-4393."
    + sp(PL("Five-year outcomes of a randomized phase III trial comparing adjuvant chemotherapy with S-1 versus surgery alone in stage II or III gastric cancer", "Sasako", 2011, pmid=22010012, doi="10.1200/JCO.2011.36.5908")),
    ("Outcomes (S-1 vs surgery alone), follow-up 5 years from randomisation:", [
        "5-year OS 71.7% vs 61.1%; HR 0.669 (95% CI 0.540-0.828).",
        "5-year RFS 65.4% vs 53.1%; HR 0.653 (0.537-0.793).",
        "5-year OS by stage: II 84.2% vs 71.3% (HR 0.509, 0.338-0.765); IIIA 67.1% vs 57.3% (HR 0.708, 0.510-0.983); IIIB 50.2% vs 44.1% (HR 0.791, 0.520-1.205).",
        "5-year RFS by stage: II 79.2% vs 64.4% (HR 0.521); IIIA 61.4% vs 50.0% (HR 0.696); IIIB 37.6% vs 34.4% (HR 0.788, 0.539-1.151). No treatment-by-subgroup interaction.",
    ]),
    "Toxicity: not read in this report.",
    "Conclusion: 1 year of adjuvant S-1 after D2 gastrectomy improved OS and RFS at 5 years in stage II-III gastric cancer, at least in Asian patients; stage IIIB still needs better treatment.",
], read=[("full-text PDF (Rutgers Cancer Institute)", "https://cinj.org/sites/cinj/files/documents/5YearOutcomesGastricCancer.pdf")])

CLASSIC = E("CLASSIC (South Korea, China, Taiwan; 37 centres)", "adjuvant capecitabine plus oxaliplatin (XELOX/CAPOX) for 6 months vs surgery alone after R0 D2 gastrectomy, stage II-IIIB gastric cancer", [
    "Open-label randomised phase III; 1035 patients (520 vs 515); accrual June 2006 - June 2009. Primary endpoint 3-year DFS. Capecitabine 1000 mg/m2 orally twice daily days 1-14 plus oxaliplatin 130 mg/m2 day 1, every 3 weeks for 8 cycles.",
    "Bang YJ, Kim YW, Yang HK, et al. Adjuvant capecitabine and oxaliplatin for gastric cancer after D2 gastrectomy (CLASSIC): a phase 3 open-label, randomised controlled trial. Lancet 2012;379:315-321."
    + sp(PL("Adjuvant capecitabine and oxaliplatin for gastric cancer after D2 gastrectomy (CLASSIC): a phase 3 open-label, randomised controlled trial", "Bang", 2012, doi="10.1016/S0140-6736(11)61873-4")),
    "5-year report: Noh SH, et al. Lancet Oncol 2014 (title, volume and pages not read)."
    + sp(PL("CLASSIC 5-year follow-up: adjuvant capecitabine plus oxaliplatin after D2 gastrectomy", "Noh", 2014, pmid=25439693, doi="10.1016/S1470-2045(14)70473-5")),
    ("Primary outcomes (XELOX vs surgery alone), median follow-up 34.2 vs 34.3 months:", [
        "3-year DFS 74% (95% CI 69-79) vs 59% (53-64); HR 0.56 (0.44-0.72), p less than 0.0001.",
        "3-year OS 83% (79-87) vs 78% (74-83); HR 0.72 (0.52-1.00), p=0.0493 (preliminary).",
    ]),
    ("5-year outcomes, median follow-up 62.4 months (intention to treat; from a news summary, p values not read):", [
        "5-year DFS 68% vs 53%; HR 0.58 (0.47-0.72).",
        "5-year OS 78% vs 69%; HR 0.66 (0.51-0.85). Deaths 103 vs 141.",
    ]),
    "Toxicity: grade 3-4 adverse events 56% (279/496) vs 6% (30/478); with XELOX neutropenia 22%, thrombocytopenia 8%, nausea 8%, vomiting 7%. Toxicity not read in the 5-year report.",
    "Conclusion: adjuvant capecitabine plus oxaliplatin should be considered a treatment option for operable gastric cancer; DFS and OS benefits were maintained at 5 years.",
], read=[("full-text PDF of the Lancet article (Rutgers Cancer Institute)", "https://cinj.org/sites/cinj/files/documents/CLASSIC.pdf"),
         ("Healio news summary (5-year)", "https://www.healio.com/news/hematology-oncology/20141119/adjuvant-regimen-improved-outcomes-in-gastric-cancer-after-d2-gastrectomy")],
   tags=["5-year figures from a secondary report"])

JACCRO = E("JACCRO GC-07 final report (Japan, JACCRO)", "S-1 plus docetaxel vs S-1 alone after R0 gastrectomy with D2 or more extensive dissection, pathological stage III gastric cancer, age 20-80", [
    "Randomised phase III; target 1100, stopped early at interim analysis with 915 enrolled; 912 analysed (S-1 459, S-1 plus docetaxel 453). Primary endpoint 3-year RFS. S-1 120/100/80 mg/day by body surface area, 4 weeks on and 2 off, for 12 months; docetaxel 40 mg/m2 IV day 1 every 3 weeks for 6 cycles (after one S-1 cycle), then S-1 to 12 months.",
    "Kodera Y, Yoshida K, Kochi M, et al. Addition of docetaxel to S-1 results in significantly superior 5-year survival outcomes in Stage III gastric cancer: a final report of the JACCRO GC-07 study. Gastric Cancer 2023;26(6):1063-1068 (correction Gastric Cancer 2024;27(5):1157)."
    + sp(PL("Addition of docetaxel to S-1 results in significantly superior 5-year survival outcomes in Stage III gastric cancer: a final report of the JACCRO GC-07 study", "Kodera", 2023, pmid=37548812, doi="10.1007/s10120-023-01419-9")),
    "Interim primary report (not read directly): Yoshida K, Kodera Y, Kochi M, et al. J Clin Oncol 2019;37:1296-1304."
    + sp(PL("JACCRO GC-07 interim primary report: docetaxel plus S-1 vs S-1 adjuvant for stage III gastric cancer", "Yoshida", 2019, pmid=30925125, doi="10.1200/JCO.18.01138")),
    ("Outcomes (S-1 plus docetaxel vs S-1), median follow-up 63.7 months:", [
        "3-year RFS (primary endpoint, as quoted in the final report) 67.7% vs 57.4%; HR 0.715 (95% CI 0.587-0.871), p=0.0008.",
        "5-year OS 67.91% vs 60.27%; HR 0.752 (0.613-0.922), p=0.0059.",
        "5-year RFS 59.78% vs 50.63%; HR 0.726 (0.599-0.879), p=0.0010.",
        "Benefit significant for stage IIIA and IIIC, not IIIB. Late recurrence (after 3 years) 7.3% vs 7.2%.",
    ]),
    "Toxicity: no new data in the final report.",
    "Conclusion: the 5-year OS benefit of S-1 plus docetaxel was confirmed for pathological stage III regardless of histology; late recurrences were not prevented.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10640480/")])

SAMIT = E("SAMIT (Japan, 230 hospitals; UMIN C000000082)", "2x2 factorial: sequential paclitaxel then UFT or S-1 vs UFT or S-1 monotherapy, T4a/T4b gastric cancer after D2 dissection, age 20-80", [
    "Randomised phase III factorial trial; 1495 patients (UFT 374, S-1 374, paclitaxel then UFT 374, paclitaxel then S-1 373), primary analysis 1433; accrual August 2004 - September 2009. Primary endpoint DFS; non-inferiority margin for UFT vs S-1 1.33. UFT 267 mg/m2/day; S-1 80 mg/m2/day 14 days on, 7 off; paclitaxel 80 mg/m2 weekly, 3 courses; total 48-49 weeks.",
    "Sequential paclitaxel followed by tegafur and uracil (UFT) or S-1 versus UFT or S-1 monotherapy as adjuvant chemotherapy for T4a/b gastric cancer (SAMIT): a phase 3 factorial randomised controlled trial. Lancet Oncol 2014 (July; INCa lists the online year as 2013; authors, volume and pages not read)."
    + sp(PL("Sequential paclitaxel followed by tegafur and uracil (UFT) or S-1 versus UFT or S-1 monotherapy as adjuvant chemotherapy for T4a/b gastric cancer (SAMIT): a phase 3 factorial randomised controlled trial", "", 2014, pmid=24954805)),
    ("Outcomes, follow-up at least 3 years:", [
        "3-year DFS sequential vs monotherapy 57.2% vs 54.0%; HR 0.92 (95% CI 0.80-1.07), p=0.273.",
        "3-year DFS S-1 vs UFT 58.2% vs 53.0%; HR 0.81 (0.70-0.93), p=0.0048 (S-1 superior; non-inferiority of UFT not shown, p=0.151).",
        "OS not read.",
    ]),
    "Toxicity: grade 3-4 neutropenia UFT 11%, S-1 13%, paclitaxel then UFT 13%, paclitaxel then S-1 23%; anorexia 6%, 7%, 2%, 5%.",
    "Conclusion: adding paclitaxel did not improve DFS; S-1 was superior to UFT; S-1 monotherapy should remain standard for locally advanced gastric cancer in Japan.",
], read=[("INCa bulletin 234", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-234/tra201/sequential-paclitaxel-followed-by-tegafur-and-uracil-uft-or-s-1-versus-uft-or-s-1-monotherapy-as-adjuvant-chemotherapy-for-t4a-b-gastric-cancer")],
   tags=["Abstract only", "Figures from a secondary report"])

JCOG1104 = E("JCOG1104 / OPAS-1 (Japan, JCOG, 59 hospitals; UMIN000007306)", "4 courses vs 8 courses (1 year) of adjuvant S-1, pathological stage II gastric cancer, age 20-80", [
    "Open-label randomised phase III non-inferiority trial; 590 patients (295 per arm); accrual February 2012 - March 2017. Primary endpoint RFS; margin HR 1.37. One course: S-1 80 mg/m2/day for 4 weeks, then 2 weeks rest.",
    "Yoshikawa T, Terashima M, Mizusawa J, et al. Four courses versus eight courses of adjuvant S-1 for patients with stage II gastric cancer (JCOG1104 [OPAS-1]): an open-label, phase 3, non-inferiority, randomised trial. Lancet Gastroenterol Hepatol 2018 (volume and pages not read)."
    + sp(PL("Four courses versus eight courses of adjuvant S-1 for patients with stage II gastric cancer (JCOG1104 [OPAS-1]): an open-label, phase 3, non-inferiority, randomised trial", "Yoshikawa", 2018)),
    "5-year report: Yoshikawa T, Terashima M, Mizusawa J, et al. 5-year follow-up results of a JCOG1104 (OPAS-1) phase III non-inferiority trial to compare 4 courses and 8 courses of S-1 adjuvant chemotherapy for pathological stage II gastric cancer. Gastric Cancer 2024;27(1) (online 21 November 2023; pages not read)."
    + sp(PL("5-year follow-up results of a JCOG1104 (OPAS-1) phase III non-inferiority trial to compare 4 courses and 8 courses of S-1 adjuvant chemotherapy for pathological stage II gastric cancer", "Yoshikawa", 2024, pmid=37989806, doi="10.1007/s10120-023-01447-5")),
    ("Primary report (interim):", [
        "First interim analysis (528 patients): HR 2.52 (95% CI 1.11-5.77), exceeding the margin; predictive probability of non-inferiority 2.9%; stopped for futility.",
        "Updated 3-year RFS 93.1% (87.8-96.1) with 8 courses vs 89.8% (84.2-93.5) with 4 courses; HR 1.84 (0.93-3.63).",
    ]),
    ("5-year follow-up (8 vs 4 courses):", [
        "3-year RFS 92.2% vs 90.1%; 5-year RFS 87.7% vs 85.6%, HR (4 vs 8 courses) 1.265 (0.846-1.892).",
        "3-year OS 94.9% vs 93.2%; 5-year OS 89.7% vs 88.6%, HR 1.121 (0.719-1.749).",
    ]),
    "Toxicity: grade 3-4 neutropenia 16% (8 courses) vs 17% (4 courses).",
    "Conclusion: survival with 4 courses was slightly but consistently inferior; 1 year (8 courses) of S-1 should remain standard for pathological stage II gastric cancer.",
], read=[("INCa bulletin 397", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-397/tra107/four-courses-versus-eight-courses-of-adjuvant-s-1-for-patients-with-stage-ii-gastric-cancer-jcog1104-opas-1-an-open-label-phase-3-non-inferi"),
         ("SpringerMedicine abstract (5-year)", "https://www.springermedicine.com/gastric-cancer/gastric-cancer/5-year-follow-up-results-of-a-jcog1104-opas-1-phase-iii-non-infe/26340116")],
   tags=["Abstract only", "Figures from a secondary report"])

CAPITAL = E("CAPITAL (China, 13 centres; Sun Yat-sen University Cancer Centre)", "adjuvant SOX (S-1 plus oxaliplatin, 6 cycles) then S-1 (10 cycles) vs S-1 alone (16 cycles), stage II-III gastric or gastro-oesophageal junction adenocarcinoma after D2 gastrectomy", [
    "Open-label randomised phase III; 724 patients. Primary endpoint not read.",
    "Nie RC, et al. ASCO Gastrointestinal Cancers Symposium 2026, abstract 289. Journal publication not found.",
    ("Outcomes (SOX then S-1 vs S-1), median follow-up 74 months:", [
        "5-year OS 70.9% vs 62.9%; HR 0.74, p=0.018 (confidence interval not read).",
        "3-year DFS 71.2% vs 65.1%; 5-year DFS 66.2% vs 55.6%; HR 0.76, p=0.021.",
        "First relapse 24% vs 31%; locoregional recurrence 2% vs 7%.",
    ]),
    "Toxicity: grade 3-4 treatment-related AEs 25% vs 13%; with SOX neutropenia 13%, anaemia 4%, nausea 4%; no treatment-related deaths.",
    "Conclusion: the investigators propose SOX as a standard adjuvant treatment after D2 gastrectomy for stage II-III disease.",
], read=[("MIMS news report", "https://www.mims.com/india/news-updates/topic/adjuvant-s-1---oxaliplatin-yields-survival-benefit-in-g-gej-cancer"),
         ("KIMS conference report", "https://www-web05.kimsonline.co.kr/ResCenter/conference/view/3815")],
   tags=["Congress report only", "Figures from a secondary report"])

RESOLVE = E("RESOLVE: adjuvant SOX vs adjuvant CapOx comparison (China)", "adjuvant S-1 plus oxaliplatin (SOX) vs adjuvant capecitabine plus oxaliplatin (CapOx) after gastrectomy, the adjuvant-only randomised comparison within RESOLVE", [
    "Randomised trial; only this adjuvant-only comparison is shown here (the perioperative arm is described with the perioperative evidence). Patient numbers and design details not recorded in the notes for this comparison.",
    "Zhang et al. Lancet Oncol 2025;26(3):312-319 (title and co-authors not recorded)."
    + sp(PL("RESOLVE 5-year results: perioperative or adjuvant SOX vs adjuvant CapOx in locally advanced gastric cancer", "Zhang", 2025, pmid=39952264)),
    ("Outcomes (adjuvant SOX vs adjuvant CapOx):", [
        "5-year OS 61.0% vs 52.1%; HR 0.77 (95% CI 0.61-0.98), p=0.033.",
    ]),
    "Conclusion: no author conclusion recorded for this comparison; 5-year OS was significantly higher with adjuvant SOX than with adjuvant CapOx.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/39952264/")],
   tags=["Abstract only"])

GASTRIC = E("GASTRIC Group individual patient data meta-analysis", "adjuvant chemotherapy (mostly fluorouracil-based) vs surgery alone after resection of gastric cancer", [
    "Individual patient data meta-analysis; 31 eligible trials (6390 patients) identified, individual data from 17 trials (3838 patients).",
    "The GASTRIC (Global Advanced/Adjuvant Stomach Tumor Research International Collaboration) Group. Benefit of adjuvant chemotherapy for resectable gastric cancer: a meta-analysis of individual patient data from 17 randomized trials. JAMA 2010 (volume, pages and DOI not read; figures from the authors' revised manuscript, published version not read)."
    + sp(PL("Benefit of adjuvant chemotherapy for resectable gastric cancer: a meta-analysis of individual patient data from 17 randomized trials", "GASTRIC", 2010)),
    ("Outcomes (chemotherapy vs surgery alone):", [
        "OS HR 0.82 (95% CI 0.76-0.90), p less than 0.0001; 5-year OS 55.3% vs 49.6%; 10-year OS 44.9% vs 37.5%.",
        "DFS (14 trials, 3297 patients) HR 0.82 (0.75-0.90), p less than 0.0001; 5-year DFS 54.0% vs 48.7%.",
        "No heterogeneity across trials (OS p=0.52; I2=0%) or regimen groups (p=0.13).",
    ]),
    "Conclusion: adjuvant fluorouracil-based chemotherapy, including monotherapy, improved overall survival after R0 resection in patients without perioperative treatment.",
], read=[("authors' revised manuscript (Hasselt University)", "https://documentserver.uhasselt.be/bitstream/1942/11061/1/Benefit%20of%20adjuvant%20chemotherapy.pdf"),
         ("Oba et al. JNCI 2013 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4202244")],
   tags=["Meta-analysis", "Figures from the authors' manuscript"])

OBA = E("GASTRIC Group surrogacy analysis (Oba et al.)", "disease-free survival as a surrogate for overall survival in adjuvant gastric cancer trials", [
    "Meta-analysis of 14 randomised trials, 3288 patients with both endpoints.",
    "Oba K, Paoletti X, Alberts S, et al. Disease-free survival as a surrogate for overall survival in adjuvant trials of gastric cancer: a meta-analysis. J Natl Cancer Inst 2013;105(21):1600-1607."
    + sp(PL("Disease-Free Survival as a Surrogate for Overall Survival in Adjuvant Trials of Gastric Cancer: A Meta-Analysis", "Oba", 2013, pmid=24108812, doi="10.1093/jnci/djt270")),
    ("Outcomes:", [
        "Overall DFS HR 0.82 and OS HR 0.86 (confidence intervals not read).",
        "Individual-level correlation 0.974; trial-level R2 0.964; surrogate threshold effect 0.92 (a DFS HR below 0.92 predicts an OS HR below 1).",
    ]),
    "Conclusion: DFS is an acceptable surrogate for OS in adjuvant cytotoxic trials in gastric cancer (not validated for targeted agents).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4202244")],
   tags=["Meta-analysis"])

# ============================================================== adjuvant immunotherapy and prophylactic HIPEC

ATTRACTION5 = E("ATTRACTION-5 (Japan/Korea/Taiwan/China, 96 hospitals; NCT03006705)", "adjuvant nivolumab plus chemotherapy vs placebo plus chemotherapy, pathological stage IIIA-C gastric or gastro-oesophageal junction adenocarcinoma after gastrectomy with D2 or more extensive dissection, age 20-80", [
    "Double-blind randomised phase III; 755 patients (377 vs 378); accrual February 2017 - August 2019. Primary endpoint centrally assessed RFS. Chemotherapy S-1 40 mg/m2 twice daily 28 days on and 14 off, or CAPOX (oxaliplatin 130 mg/m2 every 21 days plus capecitabine 1000 mg/m2 twice daily days 1-14); nivolumab 360 mg IV every 3 weeks.",
    "Kang YK, Terashima M, Kim YW, et al. Adjuvant nivolumab plus chemotherapy versus placebo plus chemotherapy for stage III gastric or gastro-oesophageal junction cancer after gastrectomy with D2 or more extensive lymph-node dissection (ATTRACTION-5): a randomised, multicentre, double-blind, placebo-controlled, phase 3 trial. Lancet Gastroenterol Hepatol 2024;9(8):705-717."
    + sp(PL("Adjuvant nivolumab plus chemotherapy versus placebo plus chemotherapy for stage III gastric or gastro-oesophageal junction cancer after gastrectomy with D2 or more extensive lymph-node dissection (ATTRACTION-5): a randomised, multicentre, double-blind, placebo-controlled, phase 3 trial", "Kang", 2024, pmid=38906161)),
    ("Outcomes (nivolumab vs placebo), median follow-up 49.1 months:", [
        "3-year RFS 68.4% (95% CI 63.0-73.2) vs 65.3% (59.9-70.2); HR 0.90 (95.72% CI 0.69-1.18), p=0.44.",
        "OS not read.",
    ]),
    "Toxicity: treatment-related AEs 99% vs 98%; discontinuation for AEs 9% vs 4%.",
    "Conclusion: the results do not support adding nivolumab to adjuvant chemotherapy after D2 gastrectomy for stage III disease.",
], read=[("INCa bulletin 609", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-609/tra103/adjuvant-nivolumab-plus-chemotherapy-versus-placebo-plus-chemotherapy-for-stage-iii-gastric-or-gastro-oesophageal-junction-cancer-after-gastrectomy"),
         ("BVS MEDLINE record (citation)", "https://pesquisa.bvsalud.org/enfermeria/resource/en/mdl-38906161")],
   tags=["Abstract only", "Figures from a secondary report"])

VESTIGE = E("VESTIGE (EORTC 1707; NCT03443856)", "adjuvant nivolumab 3 mg/kg every 2 weeks plus ipilimumab 1 mg/kg every 6 weeks for 1 year vs adjuvant chemotherapy (same regimen as neoadjuvant), resected gastric or oesophagogastric junction adenocarcinoma at high risk (ypN+ and/or R1) after neoadjuvant chemotherapy", [
    "Open-label randomised phase II; planned 240; stopped for futility at the data monitoring committee review of 189 patients (June 2022); 195 analysed (98 vs 97). Primary endpoint DFS.",
    "Adjuvant immunotherapy in patients with resected gastric and oesophagogastric junction cancer following preoperative chemotherapy with high risk for recurrence (ypN+ and/or R1): European Organisation for Research and Treatment of Cancer (EORTC) 1707 VESTIGE study. Ann Oncol (year, authors and DOI not read).",
    ("Outcomes (nivolumab/ipilimumab vs chemotherapy), median follow-up 25.3 months:", [
        "Median DFS 11.4 months (95% CI 8.4-16.8) vs 20.8 months (15.0-29.9); 12-month DFS 47.1% vs 64.0%; HR 1.55 (1.07-2.25), one-sided p=0.99.",
        "OS not read.",
    ]),
    "Toxicity: no toxicity concerns reported (details not read).",
    "Conclusion: adjuvant nivolumab/ipilimumab did not improve DFS compared with chemotherapy, which did better; the trial was stopped for futility.",
], read=[("INCa bulletin 625", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-625/adjuvant-immunotherapy-in-patients-with-resected-gastric-and-oesophagogastric-junction-cancer-following-preoperative-chemotherapy-with-high-risk-fo")],
   tags=["Randomised phase II", "Abstract only", "Figures from a secondary report"])

HIPEC = E("Zhejiang prophylactic HIPEC trial (China, single centre; ChiCTR2200055966)", "prophylactic HIPEC (cisplatin 40 mg/m2, 43 C, 60 min, within 72 h, usually 2 sessions) plus adjuvant SOX vs SOX alone, locally advanced T3-T4b M0 gastric cancer after D2 resection", [
    "Randomised single-centre trial (phase not stated); 134 patients (67 vs 67); accrual January 2017 - January 2021. Primary endpoint 3-year OS. The best available randomised evidence found for prophylactic HIPEC after D2 resection.",
    "Yu P, Huang X, Huang L, et al. Hyperthermic intraperitoneal chemotherapy (HIPEC) plus systemic chemotherapy versus systemic chemotherapy alone in locally advanced gastric cancer after D2 radical resection: a randomized-controlled study. J Cancer Res Clin Oncol 2023;149(13):11491-11498."
    + sp(PL("Hyperthermic intraperitoneal chemotherapy (HIPEC) plus systemic chemotherapy versus systemic chemotherapy alone in locally advanced gastric cancer after D2 radical resection: a randomized-controlled study", "Yu", 2023, pmid=37392201, doi="10.1007/s00432-023-05019-z")),
    ("Outcomes (HIPEC plus SOX vs SOX), median follow-up 44.0 months (no hazard ratios given):", [
        "3-year OS 73.9% vs 77.6%, p=0.737 (primary endpoint not met).",
        "3-year DFS 73.8% vs 61.2%, p=0.031.",
        "Peritoneal metastasis 20.9% vs 40.3% (p=0.015); any distant metastasis 26.9% vs 52.2% (p=0.003).",
    ]),
    "Toxicity: no HIPEC-related AEs recorded; grade 3-4 chemotherapy AEs 16.4% vs 11.9% (not significant).",
    "Conclusion: HIPEC plus systemic chemotherapy was safe and feasible, improved DFS and reduced peritoneal metastasis, without an overall survival difference; larger trials are needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10465671/")],
   tags=["Small single-centre randomised trial"])

BOXES = [
    (P, "after:Laparoscopic_gastrectomy",
     "Minimally invasive vs open gastrectomy: newer randomised trials and meta-analysis", "",
     [KLASS01, KLASS02, CLASS01, JCOG0912, JLSSG0901, LOGICA, STOMACH, ROBOTIC, JIANG]),
    (P, "after:Extent_of_gastrectomy_(Distal_Cancer)",
     "Extent of gastrectomy, function-preserving surgery and surgical approach", "",
     [KLASS05, KLASS04, JCOG9502]),
    (P, "after:Extent_of_lymph_node_dissection",
     "Extent of lymph node dissection, splenectomy and bursectomy: randomised trials and meta-analysis", "",
     [IGCSG, TAIWAN, COCHRANE, JCOG0110, JCOG1001]),
    (P, "after:Adjuvant_chemotherapy",
     "Adjuvant chemotherapy after gastrectomy: newer randomised trials and meta-analyses", "",
     [ACTSGC, CLASSIC, JACCRO, SAMIT, JCOG1104, CAPITAL, RESOLVE, GASTRIC, OBA]),
    (P, "after:Adjuvant_chemotherapy",
     "Adjuvant immunotherapy and prophylactic HIPEC after gastrectomy", "",
     [ATTRACTION5, VESTIGE, HIPEC]),
]

NAMES = {P: [
    "KLASS-01 long-term", "KLASS-02 (3- and 5-year)", "CLASS-01 (3- and 5-year)", "JCOG0912", "JLSSG0901 5-year",
    "LOGICA", "STOMACH trial 3-year", "Robotic vs laparoscopic distal gastrectomy (Lu)", "Jiang MA",
    "KLASS-05", "KLASS-04", "JCOG9502 10-year",
    "Italian D1 vs D2 final", "Taiwan D1 vs D3", "Cochrane lymphadenectomy review 2015", "JCOG0110", "JCOG1001",
    "ACTS-GC 5-year", "CLASSIC (incl. 5-year)", "JACCRO GC-07 final", "SAMIT", "JCOG1104/OPAS-1 (incl. 5-year)",
    "CAPITAL", "RESOLVE adjuvant SOX vs CapOx", "GASTRIC IPD MA", "Oba surrogacy MA",
    "ATTRACTION-5", "VESTIGE", "Zhejiang HIPEC trial",
]}

UNREADABLE = [
    "KLASS-02 3-year report (J Clin Oncol 2020): journal page not reached; figures from the INCa reproduction of the abstract; authors, volume, pages, DOI, PMID and OS not read.",
    "CLASSIC 5-year report (Noh, Lancet Oncol 2014): PubMed and Europe PMC pages did not load; figures from a Healio news summary only; p values, toxicity and full citation not read.",
    "JCOG1001: journal abstract not reached (rate limit); figures from the INCa bulletin and QxMD record; volume, pages, DOI and the exact OS time point (sources say 5-year) not checked.",
    "JCOG0912: OS and median follow-up not read.",
    "JCOG0110: hazard ratio and morbidity figures not read.",
    "KLASS-04: volume, pages and DOI not read (PubMed returned a CAPTCHA page; BVS record used).",
    "JACCRO GC-07 interim report (Yoshida, JCO 2019): not read directly; 3-year RFS as quoted in the 2023 final report.",
    "GASTRIC JAMA 2010: published journal version not read; figures from the authors' revised manuscript.",
    "ATTRACTION-5 and VESTIGE overall survival: not found in the sources read.",
    "VESTIGE (Ann Oncol): year, authors and DOI not read.",
    "CAPITAL: ASCO GI 2026 abstract itself not read; figures from news and conference reports; confidence intervals and primary endpoint not read.",
]
