#!/usr/bin/env python3
"""Rectum chapter update, part D: lateral node dissection, surgical technique, IORT, reirradiation,
adjuvant chemoradiotherapy schedules, radiation technique and late effects (December 2026).

Every figure comes from /home/claude/notes/rectum_D_surgery_recurrence.md (research session of
23 December 2026). Merged by scripts/gen_rectum.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from rectum_common import PL, GR, refs

OVERVIEW = wiki("Rectum/Overview", "Overview page")

# ============================================================== lateral lymph node dissection

JCOG0212 = E("JCOG0212 (Japan Clinical Oncology Group; NCT00190541)",
    "mesorectal excision (ME) with vs without lateral lymph node dissection (LLND), clinical stage II-III lower rectal cancer without enlarged lateral pelvic nodes, no neoadjuvant therapy", [
    "Randomised phase III non-inferiority trial in 33 institutions (June 2003 - August 2010); 701 patients (351 ME + LLND, 350 ME alone), randomised during surgery once R0 ME was confirmed. Primary endpoint: relapse-free survival (RFS); non-inferiority margin HR 1.34.",
    "Fujita S, Mizusawa J, Kanemitsu Y, et al. Mesorectal Excision With or Without Lateral Lymph Node Dissection for Clinical Stage II/III Lower Rectal Cancer (JCOG0212): A Multicenter, Randomized Controlled, Noninferiority Trial. Ann Surg 2017 (volume and pages not seen). "
    + PL("Mesorectal Excision With or Without Lateral Lymph Node Dissection for Clinical Stage II/III Lower Rectal Cancer (JCOG0212): A Multicenter, Randomized Controlled, Noninferiority Trial", "Fujita", 2017, pmid=28288057) + ".",
    "Long-term report: Tsukamoto S, Fujita S, Ota M, et al. Long-term follow-up of the randomized trial of mesorectal excision with or without lateral lymph node dissection in rectal cancer (JCOG0212). Br J Surg 2020;107(5):586-594. "
    + PL("Long-term follow-up of the randomized trial of mesorectal excision with or without lateral lymph node dissection in rectal cancer (JCOG0212)", "Tsukamoto", 2020, pmid=32162301) + ".",
    "Short-term report: Postoperative morbidity and mortality after mesorectal excision with and without lateral lymph node dissection for clinical stage II or stage III lower rectal cancer (JCOG0212): results from a multicentre, randomised controlled, non-inferiority trial. Lancet Oncol 2012 (authors, volume and pages not seen). "
    + PL("Postoperative morbidity and mortality after mesorectal excision with and without lateral lymph node dissection for clinical stage II or stage III lower rectal cancer (JCOG0212): results from a multicentre, randomised controlled, non-inferiority trial", "Fujita", 2012, pmid=22591948) + ".",
    ("Outcomes (ME + LLND vs ME alone):", [
        "5-year RFS 73.4% vs 73.3%; HR 1.07 (90.9% CI 0.84-1.36); one-sided p for non-inferiority 0.0547. 5-year OS 92.6% vs 90.2%; 5-year local-recurrence-free survival 87.7% vs 82.4%.",
        "Local recurrence 26 (7.4%) vs 44 (12.6%), p=0.024, lower with LLND especially in the lateral pelvis.",
        "7-year RFS 71.1% vs 70.7%; HR (ME alone vs ME + LLND) 1.09 (95% CI 0.84-1.42), p for non-inferiority 0.064. Clinical stage III subgroup: RFS HR 1.49 (95% CI 1.02-2.17) favouring ME + LLND.",
        "Lateral pelvic node metastases were found in 26 (7%) of the LLND group.",
    ]),
    "Toxicity (short-term report): median operation time 360 vs 254 min and median blood loss 576 vs 337 mL (both p less than 0.0001); grade 3-4 postoperative complications 22% vs 16%; anastomotic leakage 6% vs 5% (p=0.46); one hospital death (LLND arm).",
    "Conclusion: non-inferiority of ME alone was not confirmed at 5 or 7 years; LLND reduced local recurrence, mainly in the lateral pelvis, at the cost of longer surgery and more blood loss.",
], read=[("QxMD abstract (5-year report)", "https://read.qxmd.com/read/28288057/mesorectal-excision-with-or-without-lateral-lymph-node-dissection-for-clinical-stage-ii-iii-lower-rectal-cancer-jcog0212-a-multicenter-randomized-controlled-noninferiority-trial"),
         ("INCa Nota Bene Cancer summary (7-year report)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-443/long-term-follow-up-of-the-randomized-trial-of-mesorectal-excision-with-or-without-lateral-lymph-node-dissection-in-rectal-cancer-jcog0212"),
         ("BVS/LILACS record (citation, PMID)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-32162301"),
         ("Sciencegate (authors, vol/pages)", "https://www.sciencegate.app/document/10.1002/bjs.11513"),
         ("QxMD abstract (short-term report)", "https://www.qxmd.com/r/22591948")],
   tags=["Abstract only"])

# ============================================================== minimally invasive surgery

COLOR2 = E("COLOR II (international, 30 hospitals; NCT00297791)",
    "laparoscopic vs open resection, solitary rectal adenocarcinoma within 15 cm of the anal verge without invasion of adjacent tissue or distant metastases", [
    "Randomised (2:1) non-inferiority trial; 1044 patients (699 laparoscopic, 345 open). Primary endpoint: 3-year locoregional recurrence.",
    "Bonjer HJ, Deijen CL, Abis GA, et al.; COLOR II Study Group. A randomized trial of laparoscopic versus open surgery for rectal cancer. N Engl J Med 2015;372:1324-1332. "
    + PL("A randomized trial of laparoscopic versus open surgery for rectal cancer", "Bonjer", 2015, doi="10.1056/NEJMoa1414882") + ".",
    ("Outcomes (laparoscopic vs open), 3 years:", [
        "Locoregional recurrence 5.0% in both arms (difference 0 percentage points; 90% CI -2.6 to 2.6).",
        "DFS 74.8% vs 70.8% (difference 4.0 points; 95% CI -1.9 to 9.9); OS 86.7% vs 83.6% (difference 3.1 points; 95% CI -1.6 to 7.8).",
    ]),
    "Conclusion: laparoscopic surgery gave locoregional recurrence, DFS and OS similar to open surgery.",
], read=[("Universitat de Barcelona repository record (abstract, citation)", "https://diposit.ub.edu/dspace/handle/2445/112376?mode=full")],
   tags=["Abstract only"])

Z6051 = E("ACOSOG Z6051 (Alliance; USA/Canada, 35 institutions; NCT00726622)",
    "laparoscopic-assisted vs open resection, clinical stage II-III rectal adenocarcinoma within 12 cm of the anal verge after fluorouracil-based chemoradiotherapy (or RT alone)", [
    "Randomised phase III non-inferiority trial; 486 randomised (October 2008 - September 2013), 240 laparoscopic and 222 open evaluable; surgery 4-12 weeks after RT. Primary endpoint: successful resection (distal margin and CRM more than 1 mm, complete or nearly complete TME); non-inferiority margin 6%.",
    "Fleshman J, Branda M, Sargent DJ, et al. Effect of Laparoscopic-Assisted Resection vs Open Resection of Stage II or III Rectal Cancer on Pathologic Outcomes: The ACOSOG Z6051 Randomized Clinical Trial. JAMA 2015;314(13):1346-1355. "
    + PL("Effect of Laparoscopic-Assisted Resection vs Open Resection of Stage II or III Rectal Cancer on Pathologic Outcomes: The ACOSOG Z6051 Randomized Clinical Trial", "Fleshman", 2015, pmid=26441179, doi="10.1001/jama.2015.10529") + ".",
    "Follow-up report: Fleshman J, Branda ME, Sargent DJ, et al. Disease-free Survival and Local Recurrence for Laparoscopic Resection Compared With Open Resection of Stage II to III Rectal Cancer: Follow-up Results of the ACOSOG Z6051 Randomized Controlled Trial. Ann Surg 2019;269(4):589-595. "
    + PL("Disease-free Survival and Local Recurrence for Laparoscopic Resection Compared With Open Resection of Stage II to III Rectal Cancer: Follow-up Results of the ACOSOG Z6051 Randomized Controlled Trial", "Fleshman", 2019, pmid=30080730, doi="10.1097/SLA.0000000000003002") + ".",
    ("Outcomes (laparoscopic vs open), median follow-up 47.9 months in the follow-up report:", [
        "Successful resection 81.7% vs 86.9%; difference -5.3% (one-sided 95% CI -10.8% to infinity), p=0.41 for non-inferiority. Negative CRM 87.9% vs 92.3%; conversion 11.3%.",
        "2-year DFS 79.5% vs 83.2%; HR 0.95 (95% CI 0.65-1.37). Local and regional recurrence 4.6% vs 4.5%; distant recurrence 14.6% vs 16.7% (trial not powered for these endpoints).",
    ]),
    "Toxicity: operative time 266.2 vs 220.6 min (p less than 0.001); Clavien-Dindo grade 3-5 complications 22.5% vs 22.1%.",
    "Conclusion: laparoscopic resection did not meet the non-inferiority criterion for pathological outcomes; DFS and recurrence did not differ significantly.",
], read=[("PMC full text (pathologic report)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5140087"),
         ("PMC full text (follow-up report)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6360134")])

ALACART = E("ALaCaRT (Australasian Gastro-Intestinal Trials Group; ACTRN12609000663257)",
    "laparoscopic-assisted vs open resection, T1-T3 rectal adenocarcinoma less than 15 cm from the anal verge", [
    "Randomised phase III non-inferiority trial, 24 sites, 26 accredited surgeons; 475 patients (238 laparoscopic, 237 open), March 2010 - November 2014. Primary endpoint: successful resection (CRM clear, distal margin clear, complete TME); non-inferiority boundary -8%.",
    "Stevenson ARL, et al. The Effect of Laparoscopic-Assisted Resection vs Open Resection on Pathological Outcomes in Rectal Cancer: The ALaCaRT Randomized Clinical Trial. JAMA 2015;314(13):1356-63 (full author list not seen). "
    + PL("The Effect of Laparoscopic-Assisted Resection vs Open Resection on Pathological Outcomes in Rectal Cancer: The ALaCaRT Randomized Clinical Trial", "Stevenson", 2015, pmid=26441180, doi="10.1001/jama.2015.12009") + ". "
    "2-year DFS and local recurrence report (results not read): Stevenson ARL, Solomon MJ, Brown CSB, et al. Ann Surg 2019;269(4):596-602. "
    + PL("Disease-free Survival and Local Recurrence After Laparoscopic-assisted Resection or Open Resection for Rectal Cancer: The Australasian Laparoscopic Cancer of the Rectum Randomized Clinical Trial", "Stevenson", 2019, doi="10.1097/SLA.0000000000003021") + ".",
    ("Outcomes (laparoscopic vs open):", [
        "Successful resection 82% vs 89%; risk difference -7.0% (95% CI -12.4% to infinity), p=0.38 for non-inferiority. CRM clear 93% vs 97% (p=0.06); complete TME 87% vs 92% (p=0.06); conversion 9%.",
    ]),
    "Conclusion: non-inferiority of laparoscopic resection for successful resection was not established.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/26441180/")],
   tags=["Abstract only"])

LASRE = E("LASRE (China, 22 tertiary hospitals; NCT01899547)",
    "laparoscopy-assisted vs open surgery, low rectal cancer", [
    "Randomised (2:1) non-inferiority trial; 1070 randomised (November 2013 - June 2018), 1039 in the modified intention-to-treat analysis (685 laparoscopic, 354 open). Primary endpoint: 3-year DFS; non-inferiority if the lower limit of the one-sided 97.5% CI of the difference was above -10%.",
    "Laparoscopy-assisted versus open surgery for low rectal cancer (LASRE): 3-year survival outcomes of a multicentre, randomised, controlled, non-inferiority trial. Lancet Gastroenterol Hepatol 2023 (authors, volume and pages not seen). "
    + PL("Laparoscopy-assisted versus open surgery for low rectal cancer (LASRE): 3-year survival outcomes of a multicentre, randomised, controlled, non-inferiority trial", "", 2023) + ". "
    "Congress reports: Chi P, Su X, Xu J, et al. J Clin Oncol 2024;42(suppl 3):8, " + a("https://doi.org/10.1200/JCO.2024.42.3_suppl.8", "doi:10.1200/JCO.2024.42.3_suppl.8")
    + "; 5-year: Chi P, Jiang W, Su X, et al. J Clin Oncol 2024;42(suppl 16):e15630.",
    ("Outcomes (laparoscopic vs open):", [
        "3-year DFS 81.4% vs 79.8%; HR 0.92 (95% CI 0.69-1.23); difference 1.60%, one-sided 97.5% CI lower limit -3.34, p less than 0.0001 for non-inferiority.",
        "3-year OS 91.7% vs 93.7% (HR 1.34, 0.82-2.19); 3-year locoregional recurrence 3.7% vs 2.3% (HR 1.64, 0.74-3.63, p=0.22).",
        "5-year (congress report): OS 84.6% vs 86.6% (HR 1.16, 0.82-1.64); DFS 76.4% vs 75.6% (p=0.766); locoregional recurrence 5.5% vs 3.1% (p=0.079).",
    ]),
    "Conclusion: laparoscopic surgery was non-inferior to open surgery for 3-year DFS in low rectal cancer.",
], read=[("INCa Nota Bene summary", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-625/tra201/laparoscopy-assisted-versus-open-surgery-for-low-rectal-cancer-lasre-3-year-survival-outcomes-of-a-multicentre-randomised-controlled-non-infe"),
         ("ASCO abstract", "https://ace.asco.org/content/462442/abstract/237594"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/laparoscopic-surgery-shows-noninferior-dfs-vs-open-surgery-in-rectal-cancer")],
   tags=["Abstract only", "Congress report only (5-year)"])

COREAN = E("COREAN 10-year (Korea; NCT00470951)",
    "open vs laparoscopic surgery after preoperative chemoradiotherapy (50.5 Gy over 5.5 weeks), cT3N0-2M0 mid or low rectal cancer within 9 cm of the anal verge", [
    "Open-label randomised (1:1) non-inferiority trial; 340 patients (170 per arm), April 2006 - August 2009; surgery 6-8 weeks after chemoradiotherapy, then 4 months of adjuvant chemotherapy. Primary endpoint: 3-year DFS. This is the 10-year report.",
    "Park JW, Kang SB, Hao J, et al. Open versus laparoscopic surgery for mid or low rectal cancer after neoadjuvant chemoradiotherapy (COREAN trial): 10-year follow-up of an open-label, non-inferiority, randomised controlled trial. Lancet Gastroenterol Hepatol 2021;6:569-77. "
    + PL("Open versus laparoscopic surgery for mid or low rectal cancer after neoadjuvant chemoradiotherapy (COREAN trial): 10-year follow-up of an open-label, non-inferiority, randomised controlled trial", "Park", 2021, pmid=33894918, doi="10.1016/S2468-1253(21)00094-7") + ". "
    "Earlier 3-year report (not read): Jeong SY, Park JW, Nam BH, et al. Lancet Oncol 2014;15:767-74, " + a("https://doi.org/10.1016/S1470-2045(14)70205-0", "doi:10.1016/S1470-2045(14)70205-0") + ".",
    ("Outcomes (open vs laparoscopic), median follow-up 143 months:", [
        "10-year OS 74.1% vs 76.8% (p=0.44); 10-year DFS 59.3% vs 64.3% (p=0.20).",
        "10-year local recurrence 8.9% vs 3.4% (p=0.050); stratified HR (open vs laparoscopic) 2.22 (95% CI 0.78-6.34).",
    ]),
    "Conclusion: long-term survival was similar after laparoscopic and open surgery following chemoradiotherapy.",
], read=[("PubMed abstract", "https://www.pubmed.gov/33894918/"),
         ("commentary (citations)", "https://dmr.amegroups.org/article/view/8170/html")],
   tags=["Abstract only"])

REAL = E("REAL (China, 11 centres; NCT02817126)",
    "robotic vs conventional laparoscopic surgery, middle or low rectal adenocarcinoma without distant metastasis", [
    "Randomised (1:1) superiority trial; 1240 enrolled (July 2016 - December 2020), 1171 in the modified intention-to-treat analysis (586 robotic, 585 laparoscopic). Primary endpoints: CRM positivity (short term) and 3-year locoregional recurrence (long term).",
    "Short-term report: Robotic versus laparoscopic surgery for middle and low rectal cancer (REAL): short-term outcomes of a multicentre randomised controlled trial. Lancet Gastroenterol Hepatol (authors, year, volume and pages not seen). "
    + PL("Robotic versus laparoscopic surgery for middle and low rectal cancer (REAL): short-term outcomes of a multicentre randomised controlled trial", "", 2022) + ". "
    "Long-term report: Feng Q, Yuan W, Li T, et al. Robotic vs laparoscopic surgery for middle and low rectal cancer: the REAL randomized clinical trial. JAMA 2025 (volume and pages not seen). "
    + PL("Robotic vs laparoscopic surgery for middle and low rectal cancer: the REAL randomized clinical trial", "Feng", 2025, doi="10.1001/jama.2025.8123") + ".",
    ("Outcomes (robotic vs laparoscopic), follow-up to 31 December 2023:", [
        "CRM positive 4.0% vs 7.2%; difference -3.2 points (95% CI -6.0 to -0.4), p=0.023. Conversion 1.7% vs 3.9% (p=0.021).",
        "3-year locoregional recurrence 1.6% vs 4.0%; adjusted HR 0.39, p=0.03. 3-year DFS 87.2% vs 83.4%; adjusted HR 0.67, p=0.04. 3-year OS 94.7% vs 93.0% (no significant difference).",
    ]),
    "Toxicity: Clavien-Dindo grade II or higher complications within 30 days 16.2% vs 23.1% (p=0.003).",
    "Conclusion: robotic surgery gave fewer CRM-positive resections and complications, and lower 3-year locoregional recurrence with better DFS, than laparoscopic surgery.",
], read=[("INCa Nota Bene (short-term abstract)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-536/tra201/robotic-versus-laparoscopic-surgery-for-middle-and-low-rectal-cancer-real-short-term-outcomes-of-a-multicentre-randomised-controlled-trial"),
         ("Consultant360 summary of JAMA 2025", "https://www.consultant360.com/exclusive/robotic-surgery-lowers-locoregional-recurrence-and-improves-functional-outcomes-middle")],
   tags=["Abstract only (short-term)", "Figures from a secondary report (long-term)"])

ROLARR = E("ROLARR (UK-led, 29 sites in 10 countries; ISRCTN80500123)",
    "robotic-assisted vs conventional laparoscopic resection, rectal adenocarcinoma suitable for curative resection", [
    "Unblinded randomised (1:1) superiority trial; 471 randomised (237 robotic, 234 laparoscopic), 466 analysed; January 2011 - September 2014. Primary endpoint: conversion to open laparotomy.",
    "Jayne D, Pigazzi A, Marshall H, et al. Effect of Robotic-Assisted vs Conventional Laparoscopic Surgery on Risk of Conversion to Open Laparotomy Among Patients Undergoing Resection for Rectal Cancer: The ROLARR Randomized Clinical Trial. JAMA 2017;318(16):1569-1580. "
    + PL("Effect of Robotic-Assisted vs Conventional Laparoscopic Surgery on Risk of Conversion to Open Laparotomy Among Patients Undergoing Resection for Rectal Cancer: The ROLARR Randomized Clinical Trial", "Jayne", 2017, pmid=29067426, doi="10.1001/jama.2017.7219") + ".",
    ("Outcomes (laparoscopic vs robotic), follow-up 6 months:", [
        "Conversion 12.2% vs 8.1%; adjusted OR 0.61 (95% CI 0.31-1.21), p=0.16.",
        "CRM positive 6.3% vs 5.1%; adjusted OR 0.78 (0.35-1.76), p=0.56.",
    ]),
    "Toxicity: 30-day complications 31.7% vs 33.1% (p=0.84); no significant difference in 6-month bladder or sexual function.",
    "Conclusion: robotic-assisted surgery did not significantly reduce conversion to open laparotomy.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/5818805"),
         ("White Rose eprints (citation)", "https://eprints.whiterose.ac.uk/id/eprint/123390/")])

TALAR = E("TaLaR (China, 16 centres; NCT02966483)",
    "transanal TME (taTME) vs laparoscopic TME (laTME), clinical stage I-III mid-low rectal cancer, all sphincter-sparing", [
    "Open-label randomised (1:1) non-inferiority phase III; 1115 patients (558 taTME, 557 laTME), April 2016 - June 2021. Primary endpoint: 3-year DFS; margin -10 percentage points.",
    "Zeng Z, Luo S, Zhang H, et al. Transanal vs Laparoscopic Total Mesorectal Excision and 3-Year Disease-Free Survival in Rectal Cancer: The TaLaR Randomized Clinical Trial. JAMA 2025;333(9):774-783. "
    + PL("Transanal vs Laparoscopic Total Mesorectal Excision and 3-Year Disease-Free Survival in Rectal Cancer: The TaLaR Randomized Clinical Trial", "Zeng", 2025, pmid=39847361, doi="10.1001/jama.2024.24276") + ".",
    ("Outcomes (taTME vs laTME), follow-up to June 2024:", [
        "3-year DFS 82.1% vs 79.4%; difference 2.7% (97.5% CI -3.0 to 8.1); HR 0.86 (97.5% CI 0.63-1.18).",
        "3-year local recurrence 3.6% vs 4.4% (HR 0.81, 95% CI 0.44-1.49); 3-year OS 92.6% vs 90.7% (HR 0.78, 0.52-1.19).",
    ]),
    "Conclusion: 3-year DFS with taTME was non-inferior to laTME when performed by experienced surgeons.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/11880948"),
         ("INCa Nota Bene", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-631/transanal-vs-laparoscopic-total-mesorectal-excision-and-3-year-disease-free-survival-in-rectal-cancer-the-talar-randomized-clinical-trial")])

COLOR3 = E("COLOR III (international, 28 hospitals)",
    "transanal TME (taTME) vs laparoscopic TME, (y)cT1-3N0-2M0 rectal adenocarcinoma within 10 cm of the anal verge", [
    "International open-label randomised (2:1) non-inferiority phase III; 1103 randomised (January 2017 - January 2024); modified intention-to-treat 711 taTME, 350 laparoscopic. Primary endpoint: 3-year local recurrence (not yet reported); this report gives short-term secondary outcomes.",
    "COLOR III short-term outcomes. Lancet Gastroenterol Hepatol 2026 (authors, title, DOI and PMID not seen).",
    ("Outcomes (taTME vs laparoscopic), 90 days:", [
        "Conversion 1% vs 17%; adjusted OR 0.03 (95% CI 0.01-0.08).",
        "Macroscopically complete resection 84% vs 86%; adjusted OR 0.94 (0.58-1.51).",
    ]),
    "Toxicity: any 90-day complication 20% vs 18% (adjusted OR 1.22, 0.90-1.64); anastomotic leak 10% vs 8% (adjusted OR 1.32, 0.83-2.08).",
    "Conclusion: taTME had fewer conversions, with similar 90-day morbidity, leakage and complete resection; 3-year local recurrence is awaited.",
], read=[("ReachMD news", "https://reachmd.com/news/color-iii-tatme-laparoscopic-tme/2487343/"),
         ("ReachMD", "https://reachmd.com/news/color-iii-short-term-outcomes-for-tatme-versus-laptme/2487893/")],
   tags=["Congress report only", "Early results only"])

# ============================================================== IORT

DUBOIS = E("French multi-institutional IORT trial (Dubois et al.)",
    "preoperative RT (40 Gy) and surgery with vs without electron IORT, resectable rectal cancer", [
    "Randomised trial. The sample size differs between sources and was not read from the primary paper: 140 patients (72 IORT, 68 no IORT) in the Liu 2021 meta-analysis table; 73 in the NICE consultation evidence table; 72 patients in the ESTRO/ACROP review table.",
    "Dubois JB, Bussieres E, Richaud P, et al. Intra-operative radiotherapy of rectal cancer: results of the French multi-institutional randomized study. Radiother Oncol 2011;98(3):298-303. "
    + PL("Intra-operative radiotherapy of rectal cancer: results of the French multi-institutional randomized study", "Dubois", 2011) + ".",
    ("Outcomes (IORT vs no IORT, as tabulated in the Liu 2021 meta-analysis), follow-up 61.2 months (NICE table):", [
        "5-year local control 92% vs 93%; 5-year OS 77% vs 75%; 5-year DFS 62% vs 66%.",
    ]),
    "Toxicity (Liu 2021 table): anastomotic leakage 8.5% vs 4.4%; re-operation 11.3% vs 8.8%; infectious complications 9.9% vs 11.8%.",
    "Conclusion: IORT did not significantly improve local control or DFS.",
], read=[("Liu 2021 meta-analysis", "https://www.wjgnet.com/1948-5204/full/v13/i1/69.htm"),
         ("NICE consultation evidence table", "https://www.nice.org.uk/consultations/1770/2/other-relevant-studies"),
         ("ESTRO/ACROP IORT recommendations", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7519207"),
         ("Erasmus thesis chapter (citation)", "https://repub.eur.nl/pub/110569/110569_Chapter_5-Intraoperative_radiotherapy.pdf")],
   tags=["Figures from a secondary report"])

KYORIN = E("Kyorin University IORT trial, final report (Masaki et al.; UMIN000021353)",
    "TME, bilateral lateral node dissection and complete pelvic autonomic nerve preservation (PANP) with IORT to the preserved nerve plexuses vs TME, lateral node dissection and limited PANP without IORT, resectable advanced lower rectal cancer", [
    "Long-term (final) report of the Kyorin randomised trial whose interim report is described above; stopped early in July 2017; 79 randomised, 76 analysed (38 per arm); IORT 18-20 Gy (range per the Liu 2021 meta-analysis). Primary endpoint: pelvic sidewall recurrence.",
    "Masaki T, Matsuoka H, Kishiki T, et al. Intraoperative radiotherapy for resectable advanced lower rectal cancer: final results of a randomized controlled trial (UMIN000021353). Langenbecks Arch Surg 2020;405:247-254. "
    + PL("Intraoperative radiotherapy for resectable advanced lower rectal cancer: final results of a randomized controlled trial (UMIN000021353)", "Masaki", 2020, pmid=32347365, doi="10.1007/s00423-020-01875-2") + ".",
    ("Outcomes (IORT vs no IORT), follow-up 69 months (NICE table):", [
        "Pelvic sidewall recurrence OR 1.350 (95% CI 0.302-6.034), p=0.694.",
        "Distant metastasis-free survival worse with IORT: OR 2.554 (95% CI 1.041-6.269), p=0.041. OS OR 1.264 (0.523-3.051), p=0.603.",
        "Liu 2021 meta-analysis table: 5-year local control 87.6% vs 91.7%; 5-year OS 71.5% vs 81.8%.",
    ]),
    "Toxicity: no difference in postoperative complications; urinary function significantly better in the IORT and complete-PANP arm, short and long term.",
    "Conclusion: complete nerve preservation with IORT did not increase pelvic sidewall recurrence, but distant metastasis-free survival was worse in the IORT arm.",
], read=[("Springer abstract", "https://link.springer.com/article/10.1007/s00423-020-01875-2"),
         ("Liu 2021 meta-analysis", "https://www.wjgnet.com/1948-5204/full/v13/i1/69.htm"),
         ("NICE", "https://www.nice.org.uk/consultations/1770/2/other-relevant-studies")],
   tags=["Abstract only", "Closed early"])

LIU = E("Liu 2021 meta-analysis",
    "IORT vs no IORT, rectal cancer (mainly primary locally advanced; mixed)", [
    "Systematic review and meta-analysis of 15 studies (3 randomised, 12 observational), 1460 patients (687 IORT, 773 no IORT).",
    "Liu B, Ge L, Wang J, et al. Efficacy and safety of intraoperative radiotherapy in rectal cancer: A systematic review and meta-analysis. World J Gastrointest Oncol 2021;13(1):69-86. "
    + PL("Efficacy and safety of intraoperative radiotherapy in rectal cancer: A systematic review and meta-analysis", "Liu", 2021, pmid=33510850, doi="10.4251/wjgo.v13.i1.69") + ".",
    ("Outcomes (5-year):", [
        "All studies: local control OR 3.07 (95% CI 1.66-5.66), p less than 0.001; OS HR 0.80 (0.60-1.06), p=0.126; DFS HR 0.94 (0.73-1.22), p=0.650.",
        "Randomised trials only: local control OR 1.37 (0.35-5.35), p=0.655; OS HR 0.68 (0.29-1.63), p=0.390; DFS HR 1.61 (0.74-3.53), p=0.231.",
    ]),
    "Toxicity: no significant difference in abscess, fistula, wound complications, anastomotic leak or neurogenic bladder; randomised trials only, anastomotic leak OR 2.18 (0.89-5.33), p=0.087.",
    "Conclusion: the local control advantage of IORT came from observational studies; the randomised trials showed no significant benefit in local control, OS or DFS.",
], read=[("full text", "https://www.wjgnet.com/1948-5204/full/v13/i1/69.htm")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

FAHY = E("Fahy 2021 meta-analysis",
    "IORT within multimodal therapy vs treatment without IORT, locally advanced or locally recurrent rectal cancer (2000-2020)", [
    "Systematic review and meta-analysis of 7 studies, mostly non-randomised. Primary endpoint: local recurrence.",
    "Fahy MR, Kelly ME, Power Foley M, et al. The role of intraoperative radiotherapy in advanced rectal cancer: a meta-analysis. Colorectal Dis 2021;23(8):1998-2006. "
    + PL("The role of intraoperative radiotherapy in advanced rectal cancer: a meta-analysis", "Fahy", 2021, doi="10.1111/codi.15698") + ".",
    ("Outcomes (IORT vs no IORT):", [
        "Local recurrence 14.7% vs 21.4%; OR 0.55 (95% CI 0.27-1.14), p=0.11. Survival not different.",
    ]),
    "Toxicity: no increase in genitourinary morbidity, wound problems, pelvic collections or anastomotic leak.",
    "Conclusion: IORT was associated with lower but not significantly lower locoregional recurrence, without added morbidity, in a highly selected population; the studies were heterogeneous.",
], read=[("Jio Institute library record (abstract)", "https://searchworks.jioinstitute.edu.in/articles/asx__151932446")],
   tags=["Meta-analysis", "Abstract only", "Includes non-randomised studies"])

# ============================================================== radiation technique

RAPIDO_IMRT = E("RAPIDO secondary analysis: IMRT vs 3D-CRT (NCT01558921)",
    "IMRT (including VMAT) vs 3D-CRT within both arms of the RAPIDO trial (short-course RT then CAPOX/FOLFOX4, or chemoradiotherapy); the RT technique was not randomised", [
    "Secondary, non-randomised analysis of the randomised phase III RAPIDO trial: technique was chosen by centre, not by randomisation. IMRT was used in 29%. Acute toxicity evaluable in 460 (short-course arm) and 441 (chemoradiotherapy arm), late toxicity in 352 and 321; logistic regression stratified by arm.",
    "Tanaka MD, Glimelius B, Hospers GAP, et al. Acute and late radiation-related toxicity after treatment of locally advanced rectal cancer with intensity modulated radiation therapy compared with 3-dimensional conformal radiation therapy in the RAPIDO Trial. Int J Radiat Oncol Biol Phys 2025;123(2):470-482. "
    + PL("Acute and late radiation-related toxicity after treatment of locally advanced rectal cancer with intensity modulated radiation therapy compared with 3-dimensional conformal radiation therapy in the RAPIDO Trial", "Tanaka", 2025, doi="10.1016/j.ijrobp.2025.04.035") + ".",
    ("Outcomes (IMRT vs 3D-CRT):", [
        "Short-course arm, acute: fatigue grade 1 or more 83% vs 63%, OR 2.71 (95% CI 1.60-4.60), p less than 0.001; nausea or vomiting 68% vs 53%, OR 1.79 (1.15-2.79), p=0.010; grade 3 or more 28% vs 31%.",
        "Chemoradiotherapy arm: acute grade 3 or more 15% vs 18%; late, any radiation-related toxicity OR 2.14 (1.28-3.57), p=0.004; late sexual toxicity OR 2.31 (1.24-4.29), p=0.008.",
        "No difference in grade 3 or more toxicity or in treatment compliance.",
    ]),
    "Conclusion: in this non-randomised comparison, IMRT was not associated with less toxicity than 3D-CRT, and some low-grade toxicities were more frequent with IMRT.",
], read=[("Leiden repository (abstract)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/4297841"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/imrt-does-not-improve-tolerability-vs-3d-crt-in-advanced-rectal-cancer")],
   tags=["Abstract only", "Non-randomised comparison within a randomised trial"])

PRONE = E("Norwegian positioning trial (Froseth et al.)",
    "prone vs supine position for pre- or postoperative rectal cancer RT", [
    "Prospective randomised study at two hospitals in mid-Norway, November 2005 - December 2008 (block randomisation, stratified by pre- or postoperative RT); 91 randomised, 83 evaluable (43 supine, 40 prone). Endpoints: setup reproducibility and dose to organs at risk.",
    "Froseth TC, Strickert T, Solli KS, et al. A randomized study of the effect of patient positioning on setup reproducibility and dose distribution to organs at risk in radiotherapy of rectal cancer patients. Radiat Oncol 2015. "
    + PL("A randomized study of the effect of patient positioning on setup reproducibility and dose distribution to organs at risk in radiotherapy of rectal cancer patients", "Froseth", 2015, doi="10.1186/s13014-015-0524-3") + ".",
    ("Outcomes (supine vs prone):", [
        "Mean setup deviation vector 5.8 vs 7.1 mm (p=0.024).",
        "No significant difference in small bowel mean dose (p=0.85), total bowel (p=0.29) or bladder (p=0.74).",
    ]),
    "Conclusion: supine positioning gave slightly smaller setup deviations, of borderline clinical relevance; bowel and bladder doses did not differ significantly.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4624657")],
   tags=["Randomised technical study"])

# ============================================================== reirradiation

GUREN = E("Guren 2014 systematic review",
    "reirradiation of locally recurrent rectal cancer (no randomised comparison)", [
    "Systematic review of 10 publications describing 7 prospective or retrospective studies; 375 reirradiated patients; no randomised trials available.",
    "Guren MG, Undseth C, Rekstad BL, et al. Reirradiation of locally recurrent rectal cancer: a systematic review. Radiother Oncol 2014 (volume and pages not seen). "
    + PL("Reirradiation of locally recurrent rectal cancer: a systematic review", "Guren", 2014, pmid=25613395) + ".",
    ("Findings:", [
        "Median initial RT dose 50.4 Gy; median interval to reirradiation 8-30 months.",
        "Reirradiation hyperfractionated (1.2-1.5 Gy twice daily) or 1.8 Gy once daily with chemotherapy; median 30-40 Gy to the GTV with 2-4 cm margins.",
        "Median survival 39-60 months in resected patients and 12-16 months in palliative patients; good symptom relief in 82-100%.",
    ]),
    "Toxicity: acute diarrhoea 9-20%; late toxicity insufficiently reported.",
    "Conclusion: limited-volume reirradiation was feasible and gave good symptom relief in palliative patients; the reviewers favoured hyperfractionated chemoradiotherapy where curative resection is possible, to limit late toxicity.",
], read=[("theMednet record (abstract)", "https://www.themednet.org/publications/reirradiation-of-locally-recurrent-rectal-cancer-a-systematic-review"),
         ("pubmed.gov (numbers)", "https://www.pubmed.gov/25613395/")],
   tags=["Abstract only", "Systematic review of non-randomised studies"])

MANTELLO = E("Mantello 2023 systematic review",
    "modern-technique reirradiation (carbon ions, IMRT, SBRT) for locally recurrent rectal cancer (no randomised comparison)", [
    "Systematic review of 7 publications (8 cohorts), 230 patients; 6 retrospective, 1 phase II; carbon ions in 3, IMRT, SBRT or CyberKnife in 3, both in 1; no randomised trials.",
    "Mantello G, Galofaro E, Bisello S, et al. Modern Techniques in Re-Irradiation for Locally Recurrent Rectal Cancer: A Systematic Review. Cancers 2023;15(19):4838. "
    + PL("Modern Techniques in Re-Irradiation for Locally Recurrent Rectal Cancer: A Systematic Review", "Mantello", 2023, doi="10.3390/cancers15194838") + ".",
    ("Findings (medians of study values):", [
        "OS 90.0% at 1 year (range 76.8-100%) and 73.0% at 2 years (27.2-93.0%).",
        "Local control 89.0% at 1 year (78-100%) and 71.6% at 2 years (52-93.7%).",
    ]),
    "Toxicity: acute grade 3 or more 0-22.7%; late grade 3 or more 0-37.7% (GI 0-19.3%, GU 0-13.0%).",
    "Conclusion: modern techniques looked promising compared with 3D techniques, but the evidence was limited and heterogeneous; comparative studies are needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10571716")],
   tags=["Systematic review of non-randomised studies"])

GRECCAR15_INTRO = ("The only randomised reirradiation trial found, GRECCAR 15 (France; NCT03879109), compares neoadjuvant chemotherapy followed by pelvic reirradiation "
    "(IMRT 30.6 Gy with capecitabine) with chemotherapy alone before surgery for previously irradiated resectable recurrence (planned 186 patients; primary endpoint R0 resection); "
    "only the protocol is published (Colorectal Dis 2021;23(7):1909-1918, "
    + a("https://pubmed.ncbi.nlm.nih.gov/33843133/", "PubMed") + ").")

# ============================================================== adjuvant chemoradiotherapy schedules

ASAN = E("Asan Medical Center trial (Korea)",
    "early RT (from day 1 of chemotherapy cycle 1) vs late RT (from day 1 of cycle 3) with postoperative 5-FU/leucovorin, stage II-III rectal cancer", [
    "Randomised phase III; 308 patients (155 early, 153 late); 8 cycles of 5-FU 375 mg/m2/day and leucovorin 20 mg/m2/day every 4 weeks; pelvic RT 45 Gy in 25 fractions. Primary endpoint: DFS.",
    "Randomized Trial of Postoperative Adjuvant Therapy in Stage II and III Rectal Cancer to Define the Optimal Sequence of Chemotherapy and Radiotherapy: A Preliminary Report. J Clin Oncol 2002 (authors not seen). "
    + PL("Randomized Trial of Postoperative Adjuvant Therapy in Stage II and III Rectal Cancer to Define the Optimal Sequence of Chemotherapy and Radiotherapy: A Preliminary Report", "", 2002, doi="10.1200/JCO.2002.07.037") + ". "
    "10-year report: same title, 10-Year Follow-Up. Int J Radiat Oncol Biol Phys 2011;81(4) (authors and pages not seen). "
    + PL("Randomized Trial of Postoperative Adjuvant Therapy in Stage II and III Rectal Cancer to Define the Optimal Sequence of Chemotherapy and Radiotherapy: 10-Year Follow-Up", "", 2011) + ".",
    ("Outcomes (early vs late RT):", [
        "Preliminary report (274 analysable, follow-up 37 months): 4-year DFS 81% vs 70% (p=0.043); 4-year OS 84% vs 82% (p=0.387).",
        "10-year report (median follow-up of survivors 121 months): DFS 71% vs 63% (p=0.162); recurrence 26.7% vs 35.3% (p=0.151); OS not significantly different. Abdominoperineal resection subgroup: 10-year DFS 63% vs 40% (p=0.043).",
    ]),
    "Conclusion: the early DFS advantage of early RT was no longer statistically significant at 10 years, except in the abdominoperineal resection subgroup.",
], read=[("OSTI record (10-year abstract)", "https://www.osti.gov/biblio/22054401-randomized-trial-postoperative-adjuvant-therapy-stage-ii-iii-rectal-cancer-define-optimal-sequence-chemotherapy-radiotherapy-year-follow-up"),
         ("Sciencegate (2002 abstract)", "https://www.sciencegate.app/document/10.1200/jco.2002.07.037")],
   tags=["Abstract only"])

CAPEOX = E("Chinese postoperative CapeOx-RT vs Cape-RT trial (NCT00714077)",
    "postoperative RT with capecitabine and oxaliplatin vs RT with capecitabine alone, pathological stage II-III rectal cancer after R0 TME without neoadjuvant therapy", [
    "Randomised phase III, 7 centres in China, stratified by stage; 602 enrolled (April 2008 - December 2015), 589 analysed (294 Cape-RT, 295 CapeOx-RT). RT 45-50 Gy in 25 fractions; capecitabine 1600 mg/m2 (Cape-RT) or 1300 mg/m2 with oxaliplatin 60 mg/m2 weekly in weeks 1, 2, 4 and 5 (CapeOx-RT), capecitabine on days 1-14 and 22-35; adjuvant chemotherapy 4 weeks after chemoradiotherapy. Primary endpoint: DFS.",
    "Li N, Zhu Y, Liu LY, et al. Postoperative Chemoradiotherapy With Capecitabine and Oxaliplatin vs Capecitabine for Stage II to III Rectal Cancer: A Randomized Clinical Trial. JAMA Netw Open 2021;4(11):e2136116. "
    + PL("Postoperative Chemoradiotherapy With Capecitabine and Oxaliplatin vs Capecitabine for Stage II to III Rectal Cancer: A Randomized Clinical Trial", "Li", 2021, pmid=34846525, doi="10.1001/jamanetworkopen.2021.36116") + ". "
    "Interim report: Feng YR, Zhu Y, Liu LY, et al. Oncotarget 2016, " + a("https://doi.org/10.18632/oncotarget.8226", "doi:10.18632/oncotarget.8226") + ".",
    ("Outcomes (Cape-RT vs CapeOx-RT), median follow-up 68 months:", [
        "5-year DFS 74.1% vs 71.1%; HR 1.07 (95% CI 0.79-1.44), p=0.68.",
        "5-year OS 82.9% vs 82.4%; HR 0.93 (0.64-1.34), p=0.70.",
        "5-year local recurrence-free survival 92.9% vs 95.3%; HR 0.61 (0.31-1.22), p=0.16.",
    ]),
    "Toxicity: grade 3-4 acute toxicity 28.6% (Cape-RT) vs 38.6% (CapeOx-RT), p=0.01.",
    "Conclusion: adding oxaliplatin to capecitabine-based postoperative chemoradiotherapy did not improve DFS or OS and increased severe acute toxicity.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8634060/"),
         ("BVS record (citation, PMID)", "https://pesquisa.bvsalud.org/portal/resource/en/mdl-34846525"),
         ("PMC interim report", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5041927")])

# ============================================================== late effects of preoperative RT

SRCT_LATE = E("Swedish Rectal Cancer Trial, long-term adverse effects",
    "preoperative 25 Gy in 5 fractions and surgery vs surgery alone", [
    "Long-term analysis of the randomised trial (1987-1990, 1147 patients) using hospital admission registry data (6496 admissions, 3442 analysed); median follow-up 14 years.",
    "Birgisson H, Pahlman L, Gunnarsson U, Glimelius B. Adverse effects of preoperative radiation therapy for rectal cancer: long-term follow-up of the Swedish Rectal Cancer Trial. J Clin Oncol 2005;23:8697-8705. "
    + PL("Adverse effects of preoperative radiation therapy for rectal cancer: long-term follow-up of the Swedish Rectal Cancer Trial", "Birgisson", 2005, pmid=16314629) + ".",
    ("Outcomes (RT vs surgery alone):", [
        "Admissions within 6 months: RR 1.64 (95% CI 1.21-2.22).",
        "Late admissions overall not significantly increased; late bowel obstruction RR 1.88 (1.10-3.20); late abdominal pain RR 1.92 (1.14-3.23).",
    ]),
    "Conclusion: preoperative RT increased early admissions and late admissions for bowel obstruction and abdominal pain.",
], read=[("OncoLink journal scan", "https://www.oncolink.org/oncolink-library/journal-scans/colorectal-cancer/adverse-effects-of-preoperative-radiation-therapy-for-rectal-cancer-long-term-follow-up-of-the-swedish-rectal-cancer-trial")],
   tags=["Figures from a secondary report"])

SECOND_CA = E("Second cancers: pooled TME, PORTEC-1 and PORTEC-2 trials",
    "pelvic RT vs no RT (in the TME trial, preoperative 25 Gy in 5 fractions vs none)", [
    "Pooled analysis of 3 randomised trials, 2554 patients (TME 1530, PORTEC-1 714, PORTEC-2 427); median follow-up 13.0 years (range 1.8-21.2).",
    "Wiltink LM, Nout RA, Fiocco M, et al. No increased risk of second cancer after radiotherapy in patients treated for rectal or endometrial cancer in the randomized TME, PORTEC-1, and PORTEC-2 trials. J Clin Oncol 2015;33(15):1640 (start page). "
    + PL("No increased risk of second cancer after radiotherapy in patients treated for rectal or endometrial cancer in the randomized TME, PORTEC-1, and PORTEC-2 trials", "Wiltink", 2015, pmid=25534376) + ".",
    ("Outcomes (no RT vs RT):", [
        "Probability of a second cancer 15.8% vs 15.4% at 10 years and 26.5% vs 25.6% at 15 years; no difference within any individual trial.",
        "Compared with the general population, standardised incidence ratio for any second cancer 2.98 (95% CI 2.82-3.14).",
    ]),
    "Conclusion: pelvic RT did not increase the risk of second cancer compared with surgery alone; survivors as a whole had a higher risk than the general population.",
], read=[("Maastricht University record (abstract)", "https://cris.maastrichtuniversity.nl/en/publications/no-increased-risk-of-second-cancer-after-radiotherapy-in-patients/")],
   tags=["Abstract only", "Pooled analysis of randomised trials"])

# ============================================================== boxes

BOXES = [
    ("Rectum/Overview", "after:Surgical_principles", "Lateral lymph node dissection: randomised data", "", [JCOG0212]),
    ("Rectum/Overview", "after:Laparoscopic", "Minimally invasive and transanal surgery: randomised trials",
     "", [COLOR2, Z6051, ALACART, LASRE, COREAN, REAL, ROLARR, TALAR, COLOR3]),
    ("Rectum/Overview", "after:Intraoperative_RT_(IORT)", "IORT: newer randomised data and meta-analyses", "", [DUBOIS, KYORIN, LIU, FAHY]),
    ("Rectum/Overview", "after:Radiation_technique", "Radiation technique: newer data",
     "No randomised phase III trial of IMRT vs 3D-CRT for rectal cancer was found.", [RAPIDO_IMRT, PRONE]),
    ("Rectum/RT_Salvage", "after:Reirradiation", "Reirradiation: systematic reviews", GRECCAR15_INTRO, [GUREN, MANTELLO]),
    ("Rectum/Adjuvant_RT", "after:Adjuvant_chemo-RT_schedules", "Postoperative chemoradiotherapy schedules: newer randomised data", "", [ASAN, CAPEOX]),
    ("Rectum/Neoadjuvant_RT", "after:Side_Effects", "Late effects of preoperative RT: long-term randomised data", "", [SRCT_LATE, SECOND_CA]),
]

NAMES = {
    "Rectum/Overview": ["JCOG0212", "COLOR II", "ACOSOG Z6051", "ALaCaRT", "LASRE", "COREAN 10-year", "REAL", "ROLARR",
                        "TaLaR", "COLOR III", "French IORT trial (Dubois)", "Kyorin IORT final report", "Liu 2021 IORT meta-analysis",
                        "Fahy 2021 IORT meta-analysis", "RAPIDO IMRT vs 3D-CRT", "Norwegian prone vs supine"],
    "Rectum/RT_Salvage": ["GRECCAR 15 (protocol)", "Guren 2014 review", "Mantello 2023 review"],
    "Rectum/Adjuvant_RT": ["Asan early vs late RT", "Chinese CapeOx-RT vs Cape-RT"],
    "Rectum/Neoadjuvant_RT": ["Swedish Rectal Cancer Trial late effects", "Second cancers: pooled TME/PORTEC"],
}

UNREADABLE = [
    "JCOG0212 7-year report: local recurrence and OS figures not read (PubMed and Europe PMC fetches rate-limited or empty).",
    "ALaCaRT 2-year DFS and local recurrence (Ann Surg 2019): citation read, results not found on any fetchable page.",
    "COREAN 3-year primary report (Lancet Oncol 2014): PubMed page blocked by a browser check; 10-year report used instead.",
    "COLOR II short-term (Lancet Oncol 2013) and LASRE short-term (JAMA Oncol): not fetched (time).",
    "ETAP-GRECCAR 11 (taTME vs laparoscopic TME, France): possible publication could not be fetched (site error).",
    "GRECCAR 15 (reirradiation RCT): protocol only; no results published.",
    "Dubois 2011 French IORT trial: primary paper not read; arm-level figures from the Liu 2021 meta-analysis; sample size differs between sources.",
    "IMRT vs 3D-CRT, protons, bladder filling: no randomised trial found (only the non-randomised RAPIDO secondary analysis).",
    "NCCTG 794751, GITSG 7175, NSABP R-01/R-02, INT 0144: no new long-term reports found; no newer postoperative RT meta-analysis than the 2001 overview.",
    "Randomised trials of lateral node dissection after chemoradiotherapy (China): registry pages not readable; no published results found.",
    "Supportive care phase III trials specific to rectal cancer RT: not searched in depth (time).",
]
