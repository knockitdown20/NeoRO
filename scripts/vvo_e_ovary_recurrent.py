"""Recurrent epithelial ovarian cancer: timing of treatment, secondary surgery, HIPEC, platinum-sensitive and
platinum-resistant systemic therapy, antiangiogenic agents, ADCs, low-grade serous / clear cell, hormonal therapy.
Read at the sources in each entry, 25 Dec 2026."""
from neoro_lib import E, wiki
from vvo_common import PL, sp

# ============================================================== timing of treatment

OV05 = E("MRC OV05 / EORTC 55955 (Europe; NCT00002895)", "early chemotherapy on CA-125 rise vs delayed chemotherapy at clinical relapse, complete remission after first-line platinum", [
    "Randomised phase III; 1442 registered, 529 randomised when CA-125 exceeded twice the upper limit of normal (265 early, 264 delayed). Primary endpoint: OS.",
    "Rustin GJ, van der Burg ME, Griffin CL, et al. Lancet 2010;376(9747):1155-1163." + sp(PL("Early versus delayed treatment of relapsed ovarian cancer (MRC OV05/EORTC 55955): a randomised trial", "Rustin", 2010, pmid=20888993, doi="10.1016/S0140-6736(10)61268-8")),
    "Outcomes (early vs delayed), median follow-up 56.9 months, 370 deaths (186 vs 184): OS HR 0.98 (95% CI 0.80-1.20), p=0.85; median OS from randomisation 25.7 (23.0-27.9) vs 27.1 months (22.8-30.9). Second-line chemotherapy started a median of about 5 months earlier in the early arm.",
    "Conclusion: no survival benefit from treating relapse on a raised CA-125 alone.",
], read=[("Erasmus University repository", "https://repub.eur.nl/pub/21267/"), ("Cochrane table (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10471005/table/CD006119-tblf-0005")], tags=["Abstract only"])

# ============================================================== secondary cytoreduction

DESKTOP3 = E("DESKTOP III / ENGOT-ov20 (AGO)", "secondary cytoreductive surgery then platinum-based chemotherapy vs chemotherapy alone, first relapse, platinum-free interval 6 months or more, positive AGO score", [
    "Randomised phase III; 407 patients (206 vs 201), Sept 2010 - March 2015. AGO score: ECOG 0, ascites under 500 mL, complete resection at first surgery. Primary endpoint: OS.",
    "Harter P, et al. N Engl J Med 2021;385(23):2123-2131." + sp(PL("Randomized Trial of Cytoreductive Surgery for Relapsed Ovarian Cancer", "Harter", 2021, pmid=34874631, doi="10.1056/NEJMoa2103294")),
    ("Outcomes (surgery vs no surgery), median follow-up 69.8 months:", [
        "OS median 53.7 (95% CI 46.8-61.6) vs 46.0 months (39.5-52.6); HR 0.75 (0.59-0.96), p=0.02.",
        "PFS median 18.4 vs 14.0 months; HR 0.66 (0.54-0.82).",
        "Complete resection in 75.5% of those operated on: median OS 61.9 months vs 27.7 months after incomplete resection.",
        "OS by platinum-free interval: 6-12 months HR 0.59 (0.37-0.94); over 12 months HR 0.83 (0.62-1.11).",
    ]),
    "Toxicity: no deaths within 30 days; re-operation 3.7%; no difference in quality of life at 6 or 12 months.",
    "Conclusion: surgery followed by chemotherapy gave longer OS than chemotherapy alone in selected patients.",
], read=[("University of Luebeck record", "https://research.uni-luebeck.de/en/publications/randomized-trial-of-cytoreductive-surgery-for-relapsed-ovarian-ca/"), ("ASCO Post 2021", "https://ascopost.com/articles/2021/12-december/addition-of-cytoreductive-surgery-to-platinum-based-chemotherapy-in-relapsed-ovarian-cancer/")], tags=["Abstract only"])

SOC1 = E("SOC-1 (China; NCT01611766), final overall survival", "secondary cytoreduction then chemotherapy vs chemotherapy alone, platinum-free interval 6 months or more, predicted resectable (iMODEL plus PET-CT)", [
    "Randomised open-label phase III, 4 centres, July 2012 - June 2019; 357 patients (182 vs 175). Chemotherapy: 6 cycles of 3-weekly carboplatin AUC 5 with paclitaxel or docetaxel. Co-primary endpoints: PFS and OS.",
    "PFS report: Shi T, et al. Lancet Oncol 2021;22(4):439-449." + sp(PL("Secondary cytoreduction followed by chemotherapy versus chemotherapy alone in platinum-sensitive relapsed ovarian cancer (SOC-1): a multicentre, open-label, randomised, phase 3 trial", "Shi", 2021, pmid=33705695, doi="10.1016/S1470-2045(21)00006-1")),
    "Final OS: Jiang R, Feng Y, Chen Y, et al. Nat Med 2024;30(8):2181-2188." + sp(PL("Surgery versus no surgery in platinum-sensitive relapsed ovarian cancer: final overall survival analysis of the SOC-1 randomized phase 3 trial", "Jiang", 2024, doi="10.1038/s41591-024-02981-0")),
    ("Outcomes (surgery vs no surgery):", [
        "PFS (median follow-up 36.0 months): median 17.4 vs 11.9 months; HR 0.58 (95% CI 0.45-0.74), p&lt;0.0001.",
        "Final OS (median follow-up 82.5 months): median 58.1 vs 52.1 months; HR 0.80 (0.61-1.05), p=0.11. In the control arm 61/175 (35%) later crossed over to surgery; crossover-adjusted HR 0.76 (0.58-0.99).",
        "Complete resection: median OS 73.0 months. Alive and relapse-free beyond 60 months: 24/182 (13.2%) vs 5/175 (2.9%).",
    ]),
    "Toxicity: grade 3 surgical morbidity 5% at 30 days, no deaths within 60 days.",
    "Conclusion: surgery prolonged PFS but not OS in the intention-to-treat population; OS was longer after adjustment for crossover.",
], read=[("INCa bulletin (final OS abstract)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-607/surgery-versus-no-surgery-in-platinum-sensitive-relapsed-ovarian-cancer-final-overall-survival-analysis-of-the-soc-1-randomized-phase-3-trial"), ("PubMed (2021)", "https://pubmed.ncbi.nlm.nih.gov/33705695"), ("ASCO Post 2021", "https://ascopost.com/articles/2021/03-march/secondary-cytoreduction-plus-chemotherapy-vs-chemotherapy-alone-in-relapsed-platinum-sensitive-epithelial-ovarian-cancer/")], tags=["Abstract only"])

GOG213S = E("GOG-0213, surgical question (NRG/GOG; NCT00565851)", "secondary cytoreduction then platinum-based chemotherapy vs chemotherapy alone, platinum-sensitive recurrence judged resectable by the investigator", [
    "Randomised open-label phase III; 485 patients (240 vs 245). Bevacizumab at the investigator's discretion or by the trial's other randomisation. Primary endpoint: OS.",
    "Coleman RL, et al. N Engl J Med 2019;381(20):1929-1939." + sp(PL("Secondary Surgical Cytoreduction for Recurrent Ovarian Cancer", "Coleman", 2019, pmid=31722153, doi="10.1056/NEJMoa1902626")),
    "Outcomes (surgery vs no surgery): median OS 50.6 vs 64.7 months, HR for death 1.29 (95% CI 0.97-1.72), p=0.08; median PFS 18.9 vs 16.2 months, HR 0.82 (0.66-1.01). Complete gross resection in 67% of those operated on.",
    "Toxicity: 30-day surgical morbidity 9%, one postoperative death (0.4%); quality of life fell after surgery, no difference after recovery.",
    "Conclusion: secondary cytoreduction followed by chemotherapy did not prolong OS.",
], read=[("PubMed abstract", "https://www.pubmed.gov/31722153/"), ("MSK Synapse record", "https://synapse.mskcc.org/synapse/works/157945")], tags=["Abstract only"])

SOCCER = E("SOCceR (Netherlands; NTR3337)", "secondary cytoreduction plus chemotherapy vs chemotherapy alone", [
    "Randomised phase III, stopped in August 2015 for slow recruitment with 27 of 230 planned patients. No efficacy result: the authors could not determine the role of surgery.",
    "van de Laar R, Kruitwagen RF, Zusterzeel PL, et al. Int J Gynecol Cancer 2017;27(1):2." + sp(PL("Correspondence: Premature Stop of the SOCceR Trial, a Multicenter Randomized Controlled Trial on Secondary Cytoreductive Surgery (Netherlands Trial Register Number: NTR3337)", "van de Laar", 2017, doi="10.1097/IGC.0000000000000841")),
], read=[("Maastricht University repository", "https://cris.maastrichtuniversity.nl/files/112895026/Kruitwagen_2017_Correspondence_Premature_Stop_of_the_SOCceR.pdf")], tags=["No results yet"])

MA_SCS_W = E("Meta-analysis, 3 RCTs (Wang 2024)", "secondary cytoreduction plus chemotherapy vs chemotherapy alone", [
    "Lin Q, Liu W, Guo Y, et al. Arch Gynecol Obstet 2025;311(2):405-414." + sp(PL("Secondary cytoreductive surgery in platinum-sensitive relapsed ovarian cancer: a meta-analysis of randomized controlled trials", "Wang", 2024, doi="10.1007/s00404-024-07863-x")),
    "Results: OS HR 0.89 (95% CI 0.77-1.04), p=0.14; PFS HR 0.67 (0.54-0.76 as printed), p&lt;0.00001. Complete resection vs no surgery: OS HR 0.70 (0.58-0.85), PFS HR 0.56 (0.48-0.66). Complete vs incomplete resection: OS HR 0.51 (0.37-0.69).",
    "Conclusion: PFS benefit overall; an OS benefit only when resection was complete (a non-randomised comparison).",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/s00404-024-07863-x")], tags=["Abstract only"])

MA_SCS_K = E("Trial-level meta-analysis, 3 RCTs, 1249 patients (Kim 2025)", "secondary cytoreduction plus chemotherapy vs chemotherapy alone, by selection factor", [
    "Kim JH, Lim MC, Kim ET, et al. Int J Gynecol Cancer 2026;36(1):102756." + sp(PL("Survival impact and prognostic factors of secondary cytoreduction in platinum-sensitive recurrent ovarian cancer: a systematic review and trial-level meta-analysis", "Kim", 2025, doi="10.1016/j.ijgc.2025.102756")),
    "Results: positive selection score (AGO, or iMODEL 4.7 or less) OS HR 0.79 (95% CI 0.66-0.96); complete resection OS HR 0.53 (0.43-0.64), PFS HR 0.51 (0.42-0.61); platinum-free interval 6-12 months OS HR 0.70 (0.55-0.91).",
    "The earlier Cochrane review (Al Rawahi 2013, CD008765) found no randomised trials: nine non-randomised studies, 1194 women, with longer survival after complete cytoreduction. A new Cochrane review including the randomised trials (CD015297) is registered as a protocol; no results read.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-ijgc-2025-102756"), ("Cochrane CD008765", "https://www.cochrane.org/evidence/CD008765_surgery-remove-tumour-so-it-not-visible-naked-eye-prolongs-survival-women-recurrent-epithelial"), ("Cochrane protocol CD015297", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD015297")], tags=["Abstract only"])

# ============================================================== HIPEC

CHIPOR = E("CHIPOR (France, Belgium, Spain, Canada; NCT01376752)", "secondary cytoreduction with vs without HIPEC (cisplatin 75 mg/m2, 41 degrees C, 60 min), first relapse 6 months or more after platinum, after 6 cycles of platinum-based chemotherapy", [
    "Randomised open-label phase III, 31 sites, May 2011 - May 2021; 415 patients (207 vs 208). Primary endpoint: OS.",
    "Classe JM, et al. Lancet Oncol 2024;25(12):1551-1562." + sp(PL("Hyperthermic intraperitoneal chemotherapy for recurrent ovarian cancer (CHIPOR): a randomised, open-label, phase 3 trial", "Classe", 2024, pmid=39549720, doi="10.1016/S1470-2045(24)00531-X")),
    "Outcomes (HIPEC vs no HIPEC), median follow-up 6.2 years, 268 deaths: median OS 54.3 (95% CI 41.9-61.7) vs 45.8 months (38.9-54.2); HR 0.73 (0.56-0.96), p=0.024.",
    "Toxicity: grade 3 or higher AEs within 60 days 49% vs 27%; electrolyte disturbance 14% vs 1%, renal failure 10% vs 1%, anaemia 23% vs 14%. Three deaths within 60 days, all without HIPEC.",
    "Conclusion: adding HIPEC to complete cytoreduction after platinum response prolonged OS.",
], read=[("PubMed", "https://pubmed.ncbi.nlm.nih.gov/39549720/")], tags=["Abstract only"])

HORSE = E("HORSE / MITO-18 (Italy)", "secondary cytoreduction with vs without HIPEC (cisplatin 75 mg/m2, 41.5 degrees C, 60 min) before platinum-based chemotherapy, platinum-free interval over 6 months", [
    "Randomised multicentre phase III; 167 patients (82 HIPEC, 85 surgery alone) randomised in theatre when residual tumour was 0.25 cm or less; no preoperative chemotherapy. Primary endpoint: PFS.",
    "Fagotti A, Costantini B, Fanfani F, et al. J Clin Oncol 2025;43(7):852-860." + sp(PL("Hyperthermic Intraperitoneal Chemotherapy in Platinum-Sensitive Recurrent Ovarian Cancer: A Randomized Trial on Survival Evaluation (HORSE; MITO-18)", "Fagotti", 2025, pmid=39571127, doi="10.1200/JCO.24.00686")),
    "Outcomes (HIPEC vs surgery alone), median follow-up 83 months: median PFS 25 (95% CI 18-32) vs 23 months (17-29), HR 1.02 (0.73-1.42), p=0.91; 5-year post-recurrence survival 75.9% (66.5-85.3) vs 61.6% (50.8-72.4), median 91 vs 101 months, p=0.40.",
    "Toxicity: grade 3-4 postoperative events 12.2% vs 7.1% (p=0.26), no deaths within 90 days.",
    "Conclusion: HIPEC did not improve PFS after complete or near-complete secondary cytoreduction.",
], read=[("Catholic University repository", "https://publicatt.unicatt.it/handle/10807/340996"), ("ASCO Post 2024", "https://ascopost.com/articles/2024/12-december/hipec-in-platinum-sensitive-recurrent-ovarian-cancer/")], tags=["Abstract only"])

MSKHIPEC = E("MSK Team Ovary (USA; NCT01767675)", "secondary cytoreduction with carboplatin HIPEC (800 mg/m2, 90 min) and 5 cycles vs no HIPEC and 6 cycles of carboplatin-based chemotherapy, platinum-sensitive first recurrence", [
    "Randomised phase II, pick-the-winner design; 98 patients (49 per arm). Primary endpoint: proportion without progression at 24 months (17/49 needed).",
    "Zivanovic O, Chi DS, Zhou Q, et al. J Clin Oncol 2021;39(23):2594-2604." + sp(PL("Secondary Cytoreduction and Carboplatin Hyperthermic Intraperitoneal Chemotherapy for Platinum-Sensitive Recurrent Ovarian Cancer: An MSK Team Ovary Phase II Study", "Zivanovic", 2021, pmid=34019431, doi="10.1200/JCO.21.00605")),
    "Outcomes (HIPEC vs no HIPEC), median follow-up 39.5 months: progression-free at 24 months 16.3% vs 24.5%; median PFS 12.3 vs 15.7 months, HR 1.54 (95% CI 1.00-2.37), p=0.05; median OS 52.5 vs 59.7 months, HR 1.39 (0.73-2.67), p=0.31.",
    "Conclusion: carboplatin HIPEC was well tolerated but not superior to surgery and chemotherapy alone.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8330970")], tags=["Randomised phase II"])

MA_HIPEC = E("Meta-analyses of HIPEC in recurrence (2025)", "cytoreduction with vs without HIPEC", [
    ("Taliento C, Restaino S, Arcieri M, et al. Ann Surg Oncol 2025;32:3648-3659." + sp(PL("Cytoreductive Surgery Plus HIPEC in Recurrent or Newly Diagnosed Advanced Epithelial Ovarian Cancer: a Meta-analysis", "Taliento", 2025, doi="10.1245/s10434-025-16979-6")), [
        "RCTs only (6; 3 in recurrence). Recurrent disease: PFS HR 1.04 (95% CI 0.72-1.49), p=0.85, I2 73%. OS not pooled."]),
    ("Liu HY, Tian LH, Huang G, Li N. World J Surg Oncol 2025;23:423." + sp(PL("Efficacy and safety of secondary cytoreductive surgery with hyperthermic intraperitoneal chemotherapy in platinum-sensitive recurrent ovarian cancer: a systematic review and meta-analysis", "Liu", 2025, doi="10.1186/s12957-025-04076-7")), [
        "7 studies, 1136 patients (563 HIPEC, 573 surgery alone; randomised and non-randomised, search to Dec 2024): OS HR 0.76 (0.62-0.94), p=0.01; PFS HR 0.91 (0.72-1.15), p=0.43; grade 3 or higher complications RR 1.42 (1.00-2.01); nephrotoxicity RR 1.71 (1.20-2.43)."]),
    "Conclusion: no PFS benefit in the pooled trials; the OS signal comes largely from CHIPOR and non-randomised data, at the cost of more nephrotoxicity and anaemia.",
], read=[("Udine repository full text", "https://air.uniud.it/bitstream/11390/1304325/1/s10434-025-16979-6.pdf"), ("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/s12957-025-04076-7")], tags=["Abstract only"])

# ============================================================== platinum-sensitive chemotherapy

ICON4 = E("ICON4 / AGO-OVAR-2.2 (MRC, AGO, Italy; NCT00002894)", "paclitaxel plus platinum vs conventional platinum-based chemotherapy, treatment-free over 6 months", [
    "Parallel randomised trials, 119 hospitals in 5 countries, Jan 1996 - March 2002; 802 patients.",
    "Parmar MK, Ledermann JA, Colombo N, et al. Lancet 2003;361(9375):2099-2106." + sp(PL("Paclitaxel plus platinum-based chemotherapy versus conventional platinum-based chemotherapy in women with relapsed ovarian cancer: the ICON4/AGO-OVAR-2.2 trial", "Parmar", 2003, pmid=12826431)),
    "Outcomes (paclitaxel-platinum vs platinum), median follow-up 42 months: OS HR 0.82 (95% CI 0.69-0.97), p=0.02, median 29 vs 24 months, 2-year 57% vs 50%; PFS HR 0.76 (0.66-0.89), p=0.0004, median 13 vs 10 months.",
    "Conclusion: paclitaxel plus platinum improved survival and PFS over conventional platinum treatment.",
], read=[("QxMD abstract", "https://www.qxmd.com/r/12826431"), ("Lausanne repository", "https://serval.unil.ch/notice/serval:BIB_E9F6968DD49E")], tags=["Abstract only"])

AGO25 = E("AGO-OVAR 2.5 / NCIC CTG / EORTC (NCT00006453)", "gemcitabine plus carboplatin vs carboplatin, recurrence 6 months or more after platinum", [
    "Randomised phase III; 356 patients (178 per arm), 21-day cycles. Primary endpoint: PFS.",
    "Pfisterer J, et al. J Clin Oncol 2006;24:4699-4707." + sp(PL("Gemcitabine plus carboplatin compared with carboplatin in patients with platinum-sensitive recurrent ovarian cancer: an intergroup trial of the AGO-OVAR, the NCIC CTG, and the EORTC GCG", "Pfisterer", 2006, pmid=16966687)),
    "Outcomes (combination vs carboplatin), median follow-up 17 months: median PFS 8.6 (95% CI 7.9-9.7) vs 5.8 months (5.2-7.1), HR 0.72 (0.58-0.90), p=0.0031; response 47.2% vs 30.9%, p=0.0016; OS HR 0.96 (0.75-1.23), p=0.73.",
    "Conclusion: longer PFS and higher response without worse quality of life; no OS difference (trial not powered for OS); more myelosuppression.",
], read=[("KU Leuven repository", "https://lirias.kuleuven.be/385468")], tags=["Abstract only"])

CALYPSO = E("CALYPSO (GCIG; NCT00538603), final overall survival", "carboplatin AUC 5 plus PLD 30 mg/m2 every 4 weeks vs carboplatin AUC 5 plus paclitaxel 175 mg/m2 every 3 weeks, relapse over 6 months after first- or second-line platinum and taxane", [
    "Randomised open-label non-inferiority phase III, April 2005 - Sept 2007; 976 patients (467 vs 509), 6 cycles. Primary endpoint: PFS.",
    "Wagner U, et al. Br J Cancer 2012;107(4):588-591." + sp(PL("Final overall survival results of phase III GCIG CALYPSO trial of pegylated liposomal doxorubicin and carboplatin vs paclitaxel and carboplatin in platinum-sensitive ovarian cancer patients", "Wagner", 2012, pmid=22836511, doi="10.1038/bjc.2012.307")),
    "Outcomes (PLD vs paclitaxel arm): PFS HR 0.82 (95% CI 0.72-0.94), p=0.005, median 11.3 vs 9.4 months; OS at median follow-up 49 months HR 0.99 (0.85-1.16), p=0.94, median 30.7 vs 33.0 months. Crossover: 68% of the paclitaxel arm later had PLD, 43% of the PLD arm later had paclitaxel.",
    "Toxicity: severe non-haematological toxicity 28.4% vs 36.8%.",
    "Conclusion: longer PFS and better tolerability with carboplatin-PLD, no OS difference.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3419956")])

HECTOR = E("HECTOR (NOGGO/AGO/GEICO; NCT00437307)", "topotecan 0.75 mg/m2 d1-3 plus carboplatin AUC 5 vs a standard carboplatin doublet (paclitaxel, gemcitabine or PLD), platinum-sensitive recurrence", [
    "Randomised phase III; 550 patients. Primary endpoint: PFS rate at 12 months.",
    "Sehouli J, Chekerov R, Reinthaller A, et al. Ann Oncol 2016;27(12):2236-2241." + sp(PL("Topotecan plus carboplatin versus standard therapy with paclitaxel plus carboplatin (PC) or gemcitabine plus carboplatin (GC) or pegylated liposomal doxorubicin plus carboplatin (PLDC): a randomized phase III trial of the NOGGO-AGO-Study Group-AGO Austria and GEICO-ENGOT-GCIG intergroup study (HECTOR)", "Sehouli", 2016, pmid=27789470)),
    "Outcomes (topotecan vs standard), median follow-up 20 months: PFS at 12 months 37.0% vs 40.2%, p=0.470; median PFS 10 months overall, p=0.414; median OS 25 (95% CI 22.4-27.6) vs 31 months (26.0-36.0), p=0.163; response 73.1% vs 75.1%.",
    "Conclusion: topotecan-carboplatin did not improve PFS or OS over the standard doublets.",
], read=[("University of Luebeck record", "https://research.uni-luebeck.de/en/publications/topotecan-plus-carboplatin-versus-standard-therapy-with-paclitaxe/")], tags=["Abstract only"])

OVA301 = E("OVA-301 (international; trabectedin), final overall survival", "PLD 30 mg/m2 plus trabectedin 1.1 mg/m2 every 3 weeks vs PLD 50 mg/m2 every 4 weeks, recurrence after one platinum regimen, platinum-sensitive or -resistant", [
    "Randomised open-label phase III; 672 patients, stratified by performance status and platinum-free interval (under vs 6 months or more).",
    "Monk BJ, Herzog TJ, Kaye SB, et al. Eur J Cancer 2012;48(15):2361-2368." + sp(PL("Trabectedin plus pegylated liposomal doxorubicin (PLD) versus PLD in recurrent ovarian cancer: overall survival analysis", "Monk", 2012, pmid=22541893)),
    "Outcomes (combination vs PLD), median follow-up 47.4 months, 522 deaths: median OS 22.2 vs 18.9 months, HR 0.86 (95% CI 0.72-1.02), p=0.0835. Unplanned analyses: adjusted for an imbalance in platinum-free interval HR 0.82 (0.69-0.98), p=0.0285; platinum-free interval 6-12 months HR 0.64 (0.47-0.86), p=0.0027.",
    "Conclusion: no significant OS gain overall; the subgroup result at 6-12 months led to INOVATYON (next entry), which did not confirm an advantage of delaying platinum.",
], read=[("QxMD abstract", "https://read.qxmd.com/read/22541893/trabectedin-plus-pegylated-liposomal-doxorubicin-pld-versus-pld-in-recurrent-ovarian-cancer-overall-survival-analysis")], tags=["Abstract only"])

INOVATYON = E("INOVATYON / ENGOT-ov5 (Europe; NCT01379989)", "trabectedin 1.1 mg/m2 plus PLD 30 mg/m2 then platinum at next progression vs carboplatin AUC 5 plus PLD 30 mg/m2, progression 6-12 months after last platinum", [
    "Randomised open-label phase III, 117 centres in 11 countries, Dec 2011 - Sept 2017; 617 patients, up to two prior platinum lines (30.3% had two). Primary endpoint: OS.",
    "Colombo N, Gadducci A, Sehouli J, et al. Br J Cancer 2023;128(8):1503-1513." + sp(PL("INOVATYON/ ENGOT-ov5 study: Randomized phase III international study comparing trabectedin/pegylated liposomal doxorubicin (PLD) followed by platinum at progression vs carboplatin/PLD in patients with recurrent ovarian cancer progressing within 6-12 months after last platinum line", "Colombo", 2023, pmid=36759720, doi="10.1038/s41416-022-02108-7")),
    "Outcomes (trabectedin-PLD vs carboplatin-PLD): median OS 21.9 vs 21.4 months, HR 1.13 (95% CI 0.94-1.35), p=0.197.",
    "Toxicity: grade 3-5 adverse reactions 69.7% vs 37.1% (neutropenia 39.5% vs 22.8%, hepatic 19.1% vs 0.7%, gastrointestinal 17.4% vs 7.1%).",
    "Conclusion: extending the platinum-free interval with trabectedin-PLD did not improve OS.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10070417")])

MITO8 = E("MITO-8 / MaNGO / AGO-OVAR 2.16 / ENGOT-ov1 (GCIG)", "non-platinum single agent first then platinum at next relapse vs the reverse sequence, progression 6-12 months after last platinum", [
    "Randomised open-label superiority phase III, stopped early for slow accrual; 215 patients (107 vs 108). Primary endpoint: OS.",
    "Pignata S, Scambia G, Bologna A, et al. J Clin Oncol 2017;35(29):3347-3353." + sp(PL("Randomized Controlled Trial Testing the Efficacy of Platinum-Free Interval Prolongation in Advanced Ovarian Cancer: The MITO-8, MaNGO, BGOG-Ov1, AGO-Ovar2.16, ENGOT-Ov1, GCIG Study", "Pignata", 2017, pmid=28825853, doi="10.1200/JCO.2017.73.4293")),
    "Outcomes (non-platinum first vs platinum first): median OS 21.8 vs 24.5 months, HR 1.38 (95% CI 0.99-1.94), p=0.06; median PFS after the sequence 12.8 vs 16.4 months, HR 1.41 (1.04-1.92), p=0.025. Quality of life after 3 cycles was worse without platinum.",
    "Conclusion: artificially prolonging the platinum-free interval gave no benefit and platinum should not be delayed for that purpose.",
], read=[("Bari repository", "https://ricerca.uniba.it/handle/11586/250804")], tags=["Abstract only"])

# ============================================================== antiangiogenic agents

OCEANS = E("OCEANS (USA; NCT00434642), final overall survival", "gemcitabine-carboplatin plus bevacizumab 15 mg/kg until progression vs plus placebo, first platinum-sensitive recurrence", [
    "Randomised double-blind phase III; 484 patients. Primary endpoint: PFS.",
    "Aghajanian C, et al. Gynecol Oncol 2015;139(1):10-16." + sp(PL("Final overall survival and safety analysis of OCEANS, a phase 3 trial of chemotherapy with or without bevacizumab in patients with platinum-sensitive recurrent ovarian cancer", "Aghajanian", 2015, pmid=26271155, doi="10.1016/j.ygyno.2015.08.004")),
    "Outcomes (bevacizumab vs placebo): PFS median 12.4 vs 8.4 months, HR 0.484 (95% CI 0.388-0.605), p&lt;0.0001; response 78.5% vs 57.4%; final OS (353 deaths, median follow-up 58.2 vs 56.4 months) 33.6 vs 32.9 months, HR 0.95 (0.77-1.18), p=0.65.",
    "Toxicity: grade 3 or higher hypertension 17.4% vs under 1%, proteinuria 8.5% vs under 1%; discontinuation for AEs 22.3% vs 4.7%; two gastrointestinal perforations after stopping bevacizumab.",
    "Conclusion: longer PFS, no OS difference.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4993045")])

GOG213B = E("GOG-0213, bevacizumab question (NRG/GOG; NCT00565851)", "paclitaxel 175 mg/m2 plus carboplatin AUC 5 plus bevacizumab 15 mg/kg with maintenance vs chemotherapy alone, platinum-sensitive first recurrence", [
    "Randomised open-label phase III, Dec 2007 - Aug 2011; 674 patients (337 per arm). Primary endpoint: OS.",
    "Coleman RL, Brady MF, Herzog TJ, et al. Lancet Oncol 2017;18(6):779-791." + sp(PL("Bevacizumab and paclitaxel-carboplatin chemotherapy and secondary cytoreduction in recurrent, platinum-sensitive ovarian cancer (NRG Oncology/Gynecologic Oncology Group study GOG-0213): a multicentre, open-label, randomised, phase 3 trial", "Coleman", 2017, pmid=28438473, doi="10.1016/S1470-2045(17)30279-6")),
    "Outcomes (bevacizumab vs chemotherapy), median follow-up 49.6 months: median OS 42.2 (95% CI 37.7-46.2) vs 37.3 months (32.6-39.7), HR 0.829 (0.683-1.005), p=0.056; after correcting 45 (7%) wrongly recorded treatment-free intervals, HR 0.823 (0.680-0.996), p=0.0447.",
    "Toxicity: grade 3 or higher AEs 96% vs 86%; hypertension 12% vs 1%, proteinuria 8% vs 0; treatment-related deaths 9 (3%) vs 2 (1%).",
    "Conclusion: OS was numerically longer; the primary intention-to-treat analysis narrowly missed significance.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5715461")])

MITO16B = E("MITO16b / MANGO-OV2 / ENGOT-ov17", "carboplatin doublet plus bevacizumab (10 mg/kg every 2 weeks or 15 mg/kg every 3 weeks) vs carboplatin doublet, recurrence 6 months or more after platinum and prior first-line bevacizumab", [
    "Randomised open-label phase III, Dec 2013 - Nov 2016; 406 patients (203 per arm). Primary endpoint: investigator-assessed PFS.",
    "Pignata S, et al. Lancet Oncol 2021;22(2):267-276." + sp(PL("Carboplatin-based doublet plus bevacizumab beyond progression versus carboplatin-based doublet alone in patients with platinum-sensitive ovarian cancer: a randomised, phase 3 trial", "Pignata", 2021)),
    "Outcomes (bevacizumab vs control), median follow-up 20.1 months: median PFS 11.8 (95% CI 10.8-12.9) vs 8.8 months (8.4-9.3), HR 0.51 (0.41-0.65), p&lt;0.0001; median OS 26.7 vs 27.1 months, HR 0.99 (0.73-1.39), p=0.98.",
    "Toxicity: grade 3 or higher hypertension 29% vs 10%, platelets 30% vs 22%, proteinuria 4% vs 0; treatment-related deaths 1 vs 2.",
    "Conclusion: re-using bevacizumab with a platinum doublet after first-line bevacizumab improved PFS, not OS.",
], read=[("ASCO Post 2021", "https://ascopost.com/articles/2021/02-february/bevacizumab-beyond-disease-progression-plus-carboplatin-based-doublet-in-platinum-sensitive-ovarian-cancer/")], tags=["Figures from a secondary report"])

AGO221 = E("AGO-OVAR 2.21 / ENGOT-ov18 (NCT01837251)", "bevacizumab plus carboplatin AUC 5 and PLD 30 mg/m2 vs bevacizumab plus carboplatin AUC 4 and gemcitabine 1000 mg/m2 d1,8; both with bevacizumab maintenance; first recurrence over 6 months after platinum", [
    "Randomised open-label phase III, 159 centres, Aug 2013 - July 2015; 682 patients (345 vs 337). Primary endpoint: PFS.",
    "Pfisterer J, Shannon CM, Baumann K, et al. Lancet Oncol 2020;21(5):699-709." + sp(PL("Bevacizumab and platinum-based combinations for recurrent ovarian cancer: a randomised, open-label, phase 3 trial", "Pfisterer", 2020)),
    "Outcomes (PLD vs gemcitabine arm): median PFS 13.3 (95% CI 11.7-14.2) vs 11.6 months (11.0-12.7), HR 0.81 (0.68-0.96), p=0.012. OS not given in the abstract read.",
    "Toxicity: grade 3-4 hypertension 27% vs 20%, neutropenia 12% vs 22%; treatment-related deaths 1 vs 2.",
    "Conclusion: carboplatin-PLD-bevacizumab gave longer PFS than carboplatin-gemcitabine-bevacizumab.",
], read=[("University of Luebeck record", "https://research.uni-luebeck.de/en/publications/bevacizumab-and-platinum-based-combinations-for-recurrent-ovarian/")], tags=["Abstract only"])

ICON6 = E("ICON6 (GCIG; NCT00532194), final overall survival", "platinum-based chemotherapy with placebo (arm A), concurrent cediranib 20 mg/day (B), or concurrent plus maintenance cediranib (C), platinum-sensitive relapse", [
    "Randomised double-blind three-arm phase III, Dec 2007 - Dec 2011; 456 patients. Redesigned in Sept 2011 when the drug's development stopped; the primary endpoint became PFS, arm A vs C.",
    "Primary report: Ledermann JA, Embleton AC, Raja F, et al. Lancet 2016;387:1066-1074." + sp(PL("Cediranib in patients with relapsed platinum-sensitive ovarian cancer (ICON6): a randomised, double-blind, placebo-controlled phase 3 trial", "Ledermann", 2016, pmid=27025186, doi="10.1016/S0140-6736(15)01167-8")),
    "Final OS: Ledermann JA, Embleton-Thirsk AC, Perren TJ, et al. ESMO Open 2021;6(2):100043." + sp(PL("Cediranib in addition to chemotherapy for women with relapsed platinum-sensitive ovarian cancer (ICON6): overall survival results of a phase III randomised trial", "Ledermann", 2021, pmid=33610123, doi="10.1016/j.esmoop.2020.100043")),
    "Outcomes (C vs A): PFS HR 0.56 (95% CI 0.44-0.72), p&lt;0.0001; final OS with 90% of patients dead HR 0.86 (0.67-1.11), p=0.24, difference in median 7.4 months in favour of cediranib; restricted mean survival over 6 years +4.8 months (-0.09 to 9.74).",
    "Conclusion: longer PFS; the OS difference was not significant, with reduced power after the redesign.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7903311")])

AURELIA = E("AURELIA (GCIG/ENGOT; NCT00976911)", "bevacizumab plus single-agent chemotherapy (PLD, weekly paclitaxel or topotecan) vs chemotherapy alone, platinum-resistant recurrence", [
    "Randomised open-label phase III; 361 patients, up to two prior regimens, no history of bowel obstruction. Primary endpoint: PFS. Crossover to bevacizumab allowed at progression.",
    "Pujade-Lauraine E, et al. J Clin Oncol 2014;32(13):1302-1308." + sp(PL("Bevacizumab combined with chemotherapy for platinum-resistant recurrent ovarian cancer: The AURELIA open-label randomized phase III trial", "Pujade-Lauraine", 2014, pmid=24637997)),
    "Outcomes (bevacizumab vs chemotherapy): PFS median 6.7 vs 3.4 months, HR 0.48 (95% CI 0.38-0.60), p&lt;0.001; response 27.3% vs 11.8%, p=0.001; OS median 16.6 vs 13.3 months, HR 0.85 (0.66-1.08), p=0.174.",
    "Toxicity: gastrointestinal perforation 2.2% with bevacizumab.",
    "Conclusion: bevacizumab improved PFS and response; the OS trend was not significant.",
], read=[("PubMed abstract", "https://www.pubmed.gov/24637997/")], tags=["Abstract only"])

TRINOVA1 = E("TRINOVA-1 (international; NCT01204749), final overall survival", "weekly paclitaxel 80 mg/m2 (3 weeks on, 1 off) plus trebananib 15 mg/kg vs plus placebo, platinum-free interval under 12 months", [
    "Randomised double-blind phase III; 919 patients. Primary endpoint: PFS.",
    "Monk BJ, et al. Gynecol Oncol 2016;143(1):27-34." + sp(PL("Final results of a phase 3 study of trebananib plus weekly paclitaxel in recurrent ovarian cancer (TRINOVA-1): Long-term survival, impact of ascites, and progression-free survival-2", "Monk", 2016, pmid=27546885, doi="10.1016/j.ygyno.2016.07.112")),
    "Outcomes (trebananib vs placebo): OS median 19.3 vs 18.3 months, HR 0.95 (95% CI 0.81-1.11), p=0.52; with ascites at baseline 14.5 vs 12.3 months, HR 0.72 (0.55-0.93); PFS-2 12.5 vs 10.9 months, HR 0.85 (0.74-0.98), p=0.024.",
    "Conclusion: no OS benefit in the whole population.",
], read=[("Creighton University record", "https://researchworks.creighton.edu/esploro/outputs/journalArticle/Final-results-of-a-phase-3/991005968774002656")], tags=["Abstract only"])

TRINOVA2 = E("TRINOVA-2 / ENGOT-ov6 (NCT01281254)", "PLD 50 mg/m2 plus weekly trebananib 15 mg/kg vs plus placebo, platinum-free interval 12 months or less", [
    "Randomised double-blind phase III, truncated after a PLD shortage; 223 patients. Primary endpoint: PFS.",
    "Marth C, Vergote I, Scambia G, et al. Eur J Cancer 2017;70:111-121." + sp(PL("ENGOT-ov-6/TRINOVA-2: Randomised, double-blind, phase 3 study of pegylated liposomal doxorubicin plus trebananib or placebo in women with recurrent partially platinum-sensitive or resistant ovarian cancer", "Marth", 2017, pmid=27914241, doi="10.1016/j.ejca.2016.09.004")),
    "Outcomes (trebananib vs placebo): median PFS 7.6 vs 7.2 months, HR 0.92 (95% CI 0.68-1.24; proportional hazards not met); response 46% vs 21%. More oedema, ascites and vomiting.",
    "Conclusion: higher response, no PFS gain.",
], read=[("Catholic University record", "https://publires.unicatt.it/it/publications/engot-ov-6trinova-2-randomised-double-blind-phase-3-study-of-pegy-8/")], tags=["Abstract only"])

APPROVE = E("APPROVE (China; NCT04348032)", "apatinib 250 mg daily plus PLD 40 mg/m2 every 4 weeks vs PLD alone, platinum-resistant or -refractory", [
    "Randomised open-label phase II, 11 hospitals, March 2018 - Nov 2020; 152 patients (78 vs 74). Primary endpoint: PFS.",
    "Wang T, Tang J, Yang H, et al. JAMA Oncol 2022;8(8):1169-1176." + sp(PL("Effect of Apatinib Plus Pegylated Liposomal Doxorubicin vs Pegylated Liposomal Doxorubicin Alone on Platinum-Resistant Recurrent Ovarian Cancer: The APPROVE Randomized Clinical Trial", "Wang", 2022, pmid=35771546, doi="10.1001/jamaoncol.2022.2253")),
    "Outcomes (apatinib-PLD vs PLD), median follow-up 8.7 months: median PFS 5.8 vs 3.3 months, HR 0.44 (95% CI 0.28-0.71), p&lt;0.001; median OS 23.0 vs 14.4 months, HR 0.66 (0.40-1.09). Two grade 2 fistulas with apatinib.",
    "Conclusion: promising PFS benefit; no phase III confirmation read.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9247861")], tags=["Randomised phase II"])

PH2TKI = E("MITO-11 and TRIAS", "single-agent chemotherapy with vs without an oral multikinase inhibitor, platinum-resistant recurrence", [
    ("MITO-11 (pazopanib 800 mg plus weekly paclitaxel vs paclitaxel; 74 patients): Pignata S, Lorusso D, Scambia G, et al. Lancet Oncol 2015;16(5):561-568." + sp(PL("Pazopanib plus weekly paclitaxel versus weekly paclitaxel alone for platinum-resistant or platinum-refractory advanced ovarian cancer (MITO 11): a randomised, open-label, phase 2 trial", "Pignata", 2015, pmid=25882986, doi="10.1016/S1470-2045(15)70115-4")), [
        "Median PFS 6.35 (95% CI 5.36-11.02) vs 3.49 months (2.01-5.66), HR 0.42 (0.25-0.69), p=0.0002; grade 3-4 neutropenia 30% vs 3%; one ileal perforation."]),
    ("TRIAS (sorafenib plus topotecan, then sorafenib, vs placebo; 174 patients): Chekerov R, Hilpert F, Mahner S, et al. Lancet Oncol 2018;19(9):1247-1258." + sp(PL("Sorafenib plus topotecan versus placebo plus topotecan for platinum-resistant ovarian cancer (TRIAS): a multicentre, randomised, double-blind, placebo-controlled, phase 2 trial", "Chekerov", 2018, pmid=30100379)), [
        "Median PFS 6.7 (5.8-7.6) vs 4.4 months (3.7-5.0), HR 0.60 (0.43-0.83), p=0.0018."]),
    "Conclusion: both trials met their PFS endpoint; neither was followed by a phase III trial read here.",
], read=[("Catholic University repository (MITO-11)", "https://publicatt.unicatt.it/handle/10807/70190"), ("LMU Munich repository (TRIAS)", "https://epub.ub.uni-muenchen.de/65228")], tags=["Randomised phase II", "Abstract only"])

COCH_ANGIO = E("Cochrane review: angiogenesis inhibitors (Gaitskell; CD007930.pub3, searches to Sept 2022), recurrent disease", "chemotherapy plus antiangiogenic agent vs chemotherapy alone", [
    "Gaitskell K, et al. Cochrane Database Syst Rev 2023;(4):CD007930, update of the 2011 review." + sp(PL("Angiogenesis inhibitors for the treatment of epithelial ovarian cancer", "Gaitskell", 2023, doi="10.1002/14651858.CD007930.pub3")),
    ("Pooled results:", [
        "Platinum-sensitive, bevacizumab with chemotherapy and maintenance (3 studies, 1564 patients): OS HR 0.90 (95% CI 0.79-1.02), PFS HR 0.56 (0.50-0.63).",
        "Platinum-sensitive, tyrosine kinase inhibitor (1 study, 282 patients): OS HR 0.86 (0.67-1.11), PFS HR 0.56 (0.44-0.72).",
        "Platinum-resistant, bevacizumab (5 studies, 778 patients): OS HR 0.73 (0.61-0.88, high certainty), PFS HR 0.49 (0.42-0.58).",
        "Platinum-resistant, tyrosine kinase inhibitor (8 studies, 940 patients): OS HR 0.85 (0.68-1.08), PFS HR 0.70 (0.55-0.89).",
    ]),
    "Conclusion: bevacizumab likely improves OS and PFS in platinum-resistant relapse; in platinum-sensitive relapse it probably improves PFS, with little or no OS effect shown.",
], read=[("Cochrane Library", "https://dx.doi.org/10.1002/14651858.CD007930.pub3")])

# ============================================================== platinum-resistant: chemotherapy and targeted

CORAIL = E("CORAIL (international; NCT02421588)", "lurbinectedin 3.2 mg/m2 every 3 weeks vs PLD 50 mg/m2 or topotecan 1.5 mg/m2 d1-5, platinum-resistant recurrence", [
    "Randomised open-label phase III; 442 patients (221 per arm; control 127 PLD, 94 topotecan). Primary endpoint: PFS by independent review.",
    "Gaillard S, Oaknin A, Ray-Coquard I, et al. Gynecol Oncol 2021;163(2):237-245." + sp(PL("Lurbinectedin versus pegylated liposomal doxorubicin or topotecan in patients with platinum-resistant ovarian cancer: A multicenter, randomized, controlled, open-label phase 3 study (CORAIL)", "Gaillard", 2021, pmid=34521554, doi="10.1016/j.ygyno.2021.08.032")),
    "Outcomes (lurbinectedin vs control), median follow-up 25.6 months: median PFS 3.5 (95% CI 2.1-3.7) vs 3.6 months (2.7-3.8), HR 1.057, p=0.63. Grade 3 or higher treatment-related AEs 47.9% vs 64.8%.",
    "Conclusion: endpoint not met; similar efficacy, better tolerability.",
], read=[("Milano-Bicocca repository", "https://boa.unimib.it/handle/10281/403103")], tags=["Abstract only"])

FORWARD1 = E("FORWARD I / GOG 3011 (NCT02631876)", "mirvetuximab soravtansine 6 mg/kg every 3 weeks vs paclitaxel, PLD or topotecan, platinum-resistant, folate receptor alpha positive, 1-3 prior lines", [
    "Randomised (2:1) open-label phase III; 366 patients (243 and 109 treated). Primary endpoint: PFS by blinded review in all patients and in the FR-alpha-high group.",
    "Moore KN, et al. Ann Oncol 2021;32(6):757-765." + sp(PL("Phase III, randomized trial of mirvetuximab soravtansine versus chemotherapy in patients with platinum-resistant ovarian cancer: primary analysis of FORWARD I", "Moore", 2021, pmid=33667670, doi="10.1016/j.annonc.2021.02.017")),
    "Outcomes (mirvetuximab vs chemotherapy): PFS HR 0.98, p=0.897 (all); FR-alpha-high HR 0.69, p=0.049 (not significant under the prespecified testing procedure), response 24% vs 10%. Grade 3 or higher treatment-related AEs 25.1% vs 44.0%.",
    "Conclusion: primary endpoint not met; the signal in high expressors led to MIRASOL with a stricter FR-alpha test.",
], read=[("PubMed", "https://pubmed.ncbi.nlm.nih.gov/33667670/")], tags=["Abstract only"])

MIRASOL = E("MIRASOL / GOG 3045 / ENGOT-ov55, final overall survival", "mirvetuximab soravtansine vs investigator's choice of paclitaxel, PLD or topotecan, platinum-resistant, FR-alpha-high, 1-3 prior lines", [
    "Randomised open-label phase III; 453 patients (227 vs 226). Primary endpoint: investigator-assessed PFS.",
    "Moore KN, et al. N Engl J Med 2023;389(23):2162-2174." + sp(PL("Mirvetuximab Soravtansine in FRalpha-Positive, Platinum-Resistant Ovarian Cancer", "Moore", 2023, pmid=38055253)),
    "Final analysis: Van Gorp T, et al. SGO 2025 (abstract 939696).",
    ("Outcomes (mirvetuximab vs chemotherapy), median follow-up 30.5 months:", [
        "OS median 16.85 (95% CI 14.36-19.78) vs 13.34 months (11.37-15.15), HR 0.68 (0.54-0.84), p=0.0004 (primary analysis at 13.1 months: HR 0.67, 0.50-0.89, p=0.005).",
        "PFS median 5.59 vs 3.98 months, HR 0.63 (0.51-0.79), p&lt;0.0001; response 41.9% vs 15.9%; PFS2 HR 0.59 (0.48-0.73).",
    ]),
    "Toxicity: grade 3 or higher AEs 44% vs 55%; blurred vision 43% and keratopathy 33% (any grade) with mirvetuximab.",
    "Conclusion: OS, PFS and response advantage confirmed at final analysis.",
], read=[("OncLive, SGO 2025", "https://www.onclive.com/view/updated-mirasol-data-support-mirvetuximab-soravtansine-as-soc-for-fr-platinum-resistant-ovarian-cancer")], tags=["Figures from a secondary report"])

ROSELLA = E("ROSELLA / GOG-3073 / ENGOT-ov72 (NCT05257408), final overall survival", "relacorilant 150 mg (day before, of and after) plus nab-paclitaxel 80 mg/m2 vs nab-paclitaxel 100 mg/m2 d1,8,15 every 28 days, platinum-resistant, 1-3 prior lines, prior bevacizumab", [
    "Randomised open-label phase III, 117 sites in 14 countries, Jan 2023 - April 2024; 381 patients (188 vs 193). Dual primary endpoints: PFS by blinded review and OS.",
    "Olawaiye AB, et al. Lancet 2025;405(10496):2205-2216." + sp(PL("Relacorilant and nab-paclitaxel in patients with platinum-resistant ovarian cancer (ROSELLA): an open-label, randomised, controlled, phase 3 trial", "Olawaiye", 2025, pmid=40473448, doi="10.1016/S0140-6736(25)01040-2")),
    "Final OS: Lorusso D, et al. Lancet 2026;407(10538):1513-1524." + sp(PL("Overall survival with relacorilant and nab-paclitaxel in patients with platinum-resistant ovarian cancer (ROSELLA): a phase 3 randomised controlled trial", "Lorusso", 2026, pmid=41974149, doi="10.1016/S0140-6736(26)00462-9")),
    "Outcomes (relacorilant vs control): PFS median 6.54 (95% CI 5.55-7.43) vs 5.52 months (3.94-5.88), HR 0.70 (0.54-0.91), p=0.0076; final OS, median follow-up 24.8 months, median 16.0 vs 11.9 months, HR 0.65 (0.51-0.83), p=0.0004, alive at 18 months 46% vs 27% (interim analysis HR 0.69, 0.52-0.92).",
    "Toxicity: grade 3 or higher AEs 74.5% vs 59.5%, serious AEs 35.1% vs 23.7%; no adrenal insufficiency.",
    "Conclusion: PFS and OS improved without biomarker selection.",
], read=[("PubMed (2025)", "https://pubmed.ncbi.nlm.nih.gov/40473448/"), ("Creighton University record (final OS)", "https://researchworks.creighton.edu/esploro/outputs/journalArticle/Overall-survival-with-relacorilant-and-nab-paclitaxel/991006263712902656"), ("ASCO Post May 2026 (final OS)", "https://ascopost.com/articles/2026/05-may/relacorilant-plus-nab-paclitaxel-improves-overall-survival-in-platinum-resistant-ovarian-cancer/")], tags=["Abstract only"])

PATUPILONE = E("Patupilone trial (international)", "patupilone 10 mg/m2 every 3 weeks vs PLD 50 mg/m2 every 4 weeks, platinum-refractory or -resistant, up to three prior regimens", [
    "Randomised open-label phase III; 829 patients (412 vs 417). Primary endpoint: OS.",
    "Colombo N, Kutarska E, Dimopoulos M, et al. J Clin Oncol 2012;30(31):3841-3847." + sp(PL("Randomized, open-label, phase III study comparing patupilone (EPO906) with pegylated liposomal doxorubicin in platinum-refractory or -resistant patients with recurrent epithelial ovarian, primary fallopian tube, or primary peritoneal cancer", "Colombo", 2012, pmid=22987083, doi="10.1200/JCO.2011.38.8082")),
    "Outcomes (patupilone vs PLD): median OS 13.2 vs 12.7 months, HR 0.93 (95% CI 0.79-1.09), p=0.195; median PFS 3.7 months in both arms; response 15.5% vs 7.9%.",
    "Toxicity: diarrhoea 85.3% and neuropathy 39.3% with patupilone; mucositis 43% and hand-foot syndrome 41.8% with PLD.",
    "Conclusion: no OS improvement over PLD.",
], read=[("Milano-Bicocca repository", "https://boa.unimib.it/handle/10281/72432")], tags=["Abstract only"])

GEM_PLD = E("Two gemcitabine vs PLD trials (USA 2007; MITO, Italy 2008)", "gemcitabine vs pegylated liposomal doxorubicin (PLD), platinum-resistant disease or relapse within 12 months", [
    ("Mutch DG, Orlando M, Goss T, et al. J Clin Oncol 2007;25(19):2811-2818." + sp(PL("Randomized phase III trial of gemcitabine compared with pegylated liposomal doxorubicin in patients with platinum-resistant ovarian cancer", "Mutch", 2007, pmid=17602086, doi="10.1200/JCO.2006.09.6735")), [
        "195 patients, platinum-resistant: median PFS 3.6 (gemcitabine) vs 3.1 months (PLD); no significant difference in PFS, OS or response."]),
    ("Ferrandina G, Ludovisi M, Lorusso D, et al. J Clin Oncol 2008;26(6):890-896." + sp(PL("Phase III trial of gemcitabine compared with pegylated liposomal doxorubicin in progressive or recurrent ovarian cancer", "Ferrandina", 2008, pmid=18281662)), [
        "153 patients, relapse within 12 months: response 29% vs 16% (not significant), no difference in time to progression, borderline OS trend in favour of PLD, and better early quality of life with PLD."]),
    "Toxicity: more hand-foot syndrome and mucositis with PLD, more neutropenia with gemcitabine.",
    "Conclusion: gemcitabine had no advantage over PLD but is an acceptable alternative.",
], read=[("Duke University record (2007)", "https://scholars.duke.edu/publication/697869"), ("Catholic University repository (2008)", "https://publicatt.unicatt.it/handle/10807/32260")], tags=["Abstract only"])

RAINFOL02 = E("RAINFOL-02 (international; NCT06619236)", "rinatabart sesutecan (Rina-S, FR-alpha directed, topoisomerase I payload) 120 mg/m2 every 3 weeks vs paclitaxel, topotecan, PLD or gemcitabine, platinum-resistant, 1-4 prior lines, any FR-alpha level", [
    "Randomised (1:1) open-label phase III; 584 patients. Primary endpoint: investigator-assessed PFS. Primary analysis set: 492 patients with FR-alpha expression below 75% (those not eligible for mirvetuximab).",
    "Company announcement, 23 Oct 2026; not peer reviewed, no full publication found.",
    ("Outcomes (Rina-S vs chemotherapy; medians and follow-up not released):", [
        "All patients: PFS HR 0.29 (95% CI 0.23-0.37), p&lt;0.0001; OS HR 0.43 (0.31-0.59), p&lt;0.0001.",
        "FR-alpha below 75%: PFS HR 0.33 (0.26-0.42), p&lt;0.0001; OS HR 0.44 (0.31-0.63), p&lt;0.0001.",
    ]),
    "Toxicity: described as in line with earlier studies; no figures given.",
    "Conclusion: PFS and OS improved irrespective of FR-alpha level; medians and safety data awaited.",
], read=[("OncLive, 26 Oct 2026", "https://www.onclive.com/view/rinatabart-sesutecan-improves-survival-in-platinum-resistant-ovarian-cancer"), ("Epocrates", "https://www.epocrates.com/online/article/new-adc-improves-overall-survival-in-platinum-resistant-ovarian-cancer")], tags=["Early results only", "Figures from a secondary report"])

SORAYA = E("SORAYA and PICCOLO", "mirvetuximab soravtansine 6 mg/kg every 3 weeks, FR-alpha-high (75% or more of cells at 2+ or stronger), no control arm", [
    ("SORAYA (platinum-resistant, 1-3 prior lines including bevacizumab; 106 patients): Matulonis UA, et al. J Clin Oncol 2023;41(13):2436-2445." + sp(PL("Efficacy and Safety of Mirvetuximab Soravtansine in Patients With Platinum-Resistant Ovarian Cancer With High Folate Receptor Alpha Expression: Results From the SORAYA Study", "Matulonis", 2023, doi="10.1200/JCO.22.01900")), [
        "Response 32.4% (95% CI 23.6-42.2), median duration 6.9 months (5.6-9.7); median PFS 4.3 months (3.7-5.2). Final OS (SGO 2023): median 15.0 months, 37% alive at 24 months.",
        "Treatment-related: blurred vision 41%, keratopathy 29%; grade 3-4 events 29%; one possibly related death (respiratory failure)."]),
    ("PICCOLO (platinum-sensitive, third line or later; 79 patients): Alvarez Secord A, Lewin SN, Murphy CG, et al. Ann Oncol 2025;36(3):321-330." + sp(PL("The efficacy and safety of mirvetuximab soravtansine in FRα-positive, third-line and later, recurrent platinum-sensitive ovarian cancer: the single-arm phase II PICCOLO trial", "Barquín", 2024, doi="10.1016/j.annonc.2024.11.011")), [
        "Response 51.9% (40.4-63.3), median duration 8.25 months (5.55-10.78), median PFS 6.93 months; OS immature."]),
], read=[("ASCO Post Feb 2023 (SORAYA)", "https://ascopost.com/articles/2023/02-february/mirvetuximab-soravtansine-in-patients-with-platinum-resistant-ovarian-cancer-and-high-fra-expression/"), ("ASCO Post May 2023 (SORAYA final OS)", "https://ascopost.com/articles/2023/05-may/final-soraya-analysis-supports-mirvetuximab-soravtansine-in-ovarian-cancer/"), ("OCRA Research Exchange abstract (PICCOLO)", "https://researchexchange.ocrahope.org/papers/j-annonc-2024-11-011")], tags=["Single-arm phase II", "Abstract only"])

MIROVA = E("MIROVA / AGO-OVAR 2.34 (NCT04274426)", "carboplatin plus mirvetuximab soravtansine then mirvetuximab maintenance vs a standard platinum doublet, FR-alpha-high recurrence more than 3 months after platinum, unsuitable for bevacizumab", [
    "Randomised (1:1) phase II; 145 patients in the PFS analysis (75 vs 70). Presented at ASCO and ESMO Gynaecological Cancers 2026. Primary endpoint: investigator-assessed PFS.",
    "Outcomes (mirvetuximab arm vs standard): median PFS 9.53 (95% CI 7.20-10.61) vs 9.79 months (7.26-11.17), HR 1.0 (0.68-1.46), p=0.996; response 66.2% vs 32.8%; difference in restricted mean OS 2.15 months (-3.10 to 7.40), p=0.422.",
    "Toxicity (mirvetuximab arm vs standard): blurred vision 49% vs 2%, keratopathy 28% vs 0, neuropathy 53% vs 11%; grade 3 or higher anaemia 5.4% vs 21%.",
    "Conclusion: higher response but no PFS gain; primary endpoint not met.",
], read=[("OncLive, June 2026", "https://onclive.com/view/mirvetuximab-soravtansine-carboplatin-improves-orr-but-fails-to-extend-pfs-in-fr--high-recurrent-ovarian-cancer")], tags=["Randomised phase II", "Congress report only"])

ADC_PH2 = E("Other ADCs with phase II data: raludotatug deruxtecan, trastuzumab deruxtecan, upifitamab rilsodotin", "single agent, no chemotherapy control", [
    "REJOICE-Ovarian01, phase II part (raludotatug deruxtecan, CDH6 directed; NCT06161025): 107 patients with platinum-resistant disease randomised between 4.8, 5.6 and 6.4 mg/kg every 3 weeks. Response 50.5% (95% CI 40.6-60.3); grade 3 or higher treatment-related AEs 35.5%. The 5.6 mg/kg dose went on to the phase III part.",
    ("DESTINY-PanTumor02, ovarian cohort (trastuzumab deruxtecan 5.4 mg/kg every 3 weeks, HER2 IHC 3+ or 2+, median three prior treatments; NCT04482309): Meric-Bernstam F, et al. J Clin Oncol 2024;42(1):47-58." + sp(PL("Efficacy and Safety of Trastuzumab Deruxtecan in Patients With HER2-Expressing Solid Tumors: Primary Results From the DESTINY-PanTumor02 Phase II Trial", "Meric-Bernstam", 2024, pmid=37870536, doi="10.1200/JCO.23.02005")), [
        "Response 45.0% (95% CI 29.3-61.5); IHC 3+ 63.6% (30.8-89.1; 11 patients). Median OS 13.2 months, 20.0 months in IHC 3+.",
        "All tumour cohorts (267 patients): interstitial lung disease or pneumonitis 10.5%, three fatal (none in the ovarian cohort)."]),
    "UPLIFT (upifitamab rilsodotin, NaPi2b directed), 268 platinum-resistant patients: response 13.1% (95% CI 9.3-17.7), 15.6% (10.0-22.7) in NaPi2b-positive disease; endpoint missed, five fatal bleeding events (four judged treatment related); development stopped, and the phase III maintenance trial UP-NEXT (NCT05329545) was terminated with 20 patients listed.",
], read=[("OncLive Oct 2025 (REJOICE-Ovarian01)", "https://www.onclive.com/view/raludotatug-deruxtecan-demonstrates-promising-efficacy-safety-in-platinum-resistant-ovarian-cancer"), ("PMC full text (DESTINY-PanTumor02)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10730032"), ("OncLive (UPLIFT)", "https://onclive.com/view/journey-ends-for-upifitamab-rilsodotin-in-napi2b-platinum-resistant-ovarian-cancer"), ("Trial listing (UP-NEXT)", "https://ctv.veeva.com/study/upifitamab-rilsodotin-maintenance-in-platinum-sensitive-recurrent-ovarian-cancer-up-next")], tags=["Randomised phase II", "Single-arm phase II"])

INNOVATE3 = E("INNOVATE-3 / ENGOT-ov50 / GOG-3029", "Tumor Treating Fields (alternating electric fields to the abdomen) plus weekly paclitaxel vs weekly paclitaxel, platinum-resistant recurrence", [
    "Randomised open-label phase III; 558 patients (280 vs 278); 24.4% had four or more prior lines. Primary endpoint: OS.",
    "Vergote I, Copeland L, Van Gorp T, et al. Eur J Cancer 2025;219:115306." + sp(PL("Tumor Treating Fields therapy in platinum-resistant ovarian cancer: Results of the ENGOT-ov50/GOG-3029/INNOVATE-3 pivotal phase 3 randomized study", "Vergote", 2025, pmid=40010134, doi="10.1016/j.ejca.2025.115306")),
    "Outcomes (fields plus paclitaxel vs paclitaxel): median OS 12.2 vs 11.9 months, HR 1.01 (95% CI 0.83-1.24), p=0.89. Exploratory, no prior PLD (113 vs 88 patients): 16 vs 11.7 months, HR 0.67 (0.49-0.94), nominal p=0.03.",
    "Toxicity: grade 1-2 device-related skin reactions 83.6%; grade 3 or higher AEs similar.",
    "Conclusion: no OS benefit in the intention-to-treat population.",
], read=[("Milano-Bicocca repository", "https://boa.unimib.it/handle/10281/563702")], tags=["Abstract only"])

NEG_TARGET = E("Other negative phase III trials of new agents in platinum-resistant disease: OVAL, ARTISTRY-7, AXLerate-OC", "new agent vs standard chemotherapy", [
    ("OVAL (ofranergene obadenovec, a gene therapy, plus weekly paclitaxel vs placebo plus paclitaxel; 409 patients, Dec 2017 - March 2022; NCT03398655): Arend RC, Monk BJ, Shapira-Frommer R, et al. J Clin Oncol 2024;42(2):170-179." + sp(PL("Ofranergene Obadenovec (Ofra-Vec, VB-111) With Weekly Paclitaxel for Platinum-Resistant Ovarian Cancer", "Arend", 2024, pmid=37906726, doi="10.1200/JCO.22.02915")), [
        "Median PFS 5.29 vs 5.36 months, HR 1.03 (95% CI 0.83-1.29), p=0.78; median OS 13.37 vs 13.14 months, HR 0.97 (0.75-1.27), p=0.84; response 28.9% vs 29.6%."]),
    ("ARTISTRY-7 (nemvaleukin alfa plus pembrolizumab vs chemotherapy, with two single-agent arms; NCT05092360): company report of a planned interim analysis, March 2025.", [
        "Median OS 10.1 vs 9.8 months, HR 0.98 (CI not reported); development in this disease stopped."]),
    ("AXLerate-OC (batiraxcept plus weekly paclitaxel vs placebo plus paclitaxel; 366 patients; NCT04729608): company top-line report.", [
        "Median PFS 5.1 vs 5.5 months overall and 5.4 vs 5.4 months without prior bevacizumab; HR not reported in the source."]),
], read=[("Duke University record (OVAL)", "https://scholars.duke.edu/publication/1608582"), ("OncLive March 2025 (ARTISTRY-7)", "https://www.onclive.com/view/nemvaleukin-fails-to-show-os-benefit-over-chemotherapy-in-platinum-resistant-ovarian-cancer"), ("OncLive (AXLerate-OC)", "https://www.onclive.com/view/batiraxcept-plus-paclitaxel-misses-pfs-end-point-in-platinum-resistant-ovarian-cancer")], tags=["Abstract only", "Early results only"])

# ============================================================== low-grade serous

LOGS = E("GOG 281 / LOGS (USA and UK)", "trametinib 2 mg daily vs physician's choice (weekly paclitaxel, PLD, topotecan, letrozole or tamoxifen), recurrent low-grade serous carcinoma after platinum", [
    "Randomised open-label phase II/III, 84 hospitals, Feb 2014 - April 2018; 260 patients (130 per arm). Primary endpoint: PFS.",
    "Gershenson DM, et al. Lancet 2022;399(10324):541-553." + sp(PL("Trametinib versus standard of care in patients with recurrent low-grade serous ovarian cancer (GOG 281/LOGS): an international, randomised, open-label, multicentre, phase 2/3 trial", "Gershenson", 2022, pmid=35123694, doi="10.1016/S0140-6736(21)02175-9")),
    ("Outcomes (trametinib vs standard care), median follow-up 31 months:", [
        "PFS median 13.0 (95% CI 9.9-15.0) vs 7.2 months (5.6-9.9), HR 0.48 (0.36-0.64), p&lt;0.0001; response 26% vs 6%.",
        "OS median 37.6 vs 29.2 months, HR 0.76 (0.51-1.12), p=0.056 as printed; 88 patients (68%) of the control arm crossed over to trametinib.",
    ]),
    "Toxicity (trametinib, grade 3-4): rash 13%, anaemia 13%, hypertension 12%, diarrhoea 10%; fall in ejection fraction 8%, pneumonitis 2%; stopped for AEs 36% vs 30%.",
    "Conclusion: longer PFS and higher response with trametinib; OS difference not significant, with heavy crossover.",
], read=[("University of Edinburgh record", "https://www.research.ed.ac.uk/en/publications/trametinib-versus-standard-of-care-in-patients-with-recurrent-low/"), ("ASCO Post April 2022", "https://ascopost.com/articles/2022/04-april/trametinib-improves-progression-free-survival-vs-standard-of-care-treatment-in-recurrent-low-grade-serous-ovarian-carcinoma/")], tags=["Abstract only"])

MILO = E("MILO / ENGOT-ov11 (NCT01849874)", "binimetinib 45 mg twice daily vs PLD, paclitaxel or topotecan, recurrent or persistent low-grade serous carcinoma", [
    "Randomised (2:1) open-label phase III, stopped for futility at the interim analysis: 303 patients (201 vs 102); 341 in the updated analysis. Primary endpoint: PFS by blinded central review.",
    "Monk BJ, Grisham RN, Banerjee S, et al. J Clin Oncol 2020;38(32):3753-3762." + sp(PL("MILO/ENGOT-ov11: Binimetinib Versus Physician's Choice Chemotherapy in Recurrent or Persistent Low-Grade Serous Carcinomas of the Ovary, Fallopian Tube, or Primary Peritoneum", "Monk", 2020, pmid=32822286, doi="10.1200/JCO.20.01164")),
    ("Outcomes (binimetinib vs chemotherapy):", [
        "Interim: PFS median 9.1 vs 10.6 months, HR 1.21 (95% CI 0.79-1.86); OS 25.3 vs 20.8 months, HR 0.85 (0.49-1.48).",
        "Updated (Jan 2019): PFS 10.4 vs 11.5 months, HR 1.15 (0.76-1.74); OS 34.6 vs 34.2 months, HR 0.93 (0.65-1.33); investigator-assessed response 24% in both arms.",
        "Post hoc: KRAS mutation (33% of 215 tested) was associated with response to binimetinib (odds ratio 3.4, 1.53-7.66) and longer PFS (17.7 vs 10.8 months), not with chemotherapy outcome.",
    ]),
    "Toxicity: grade 3 or higher AEs 76% vs 44% (creatine kinase rise 26%); retinal vein occlusion 3% with binimetinib.",
    "Conclusion: primary endpoint not met; activity suggested in KRAS-mutated tumours.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7655017")])

RAMP201 = E("RAMP 201 / ENGOT-ov60 / GOG-3052", "avutometinib (RAF/MEK clamp) plus defactinib (FAK inhibitor), recurrent low-grade serous carcinoma, no control arm", [
    "Phase II; 109 evaluable patients (57 KRAS mutated, 52 wild type), 115 for safety.",
    "Banerjee SN, et al. J Clin Oncol 2025;43(25):2782-2792." + sp(PL("Efficacy and Safety of Avutometinib ± Defactinib in Recurrent Low-Grade Serous Ovarian Cancer: Primary Analysis of ENGOT-OV60/GOG-3052/RAMP 201", "Banerjee", 2025, doi="10.1200/JCO-25-00112")),
    "Outcomes with one more year of follow-up (SGO 2026): response 31% overall, 44% KRAS mutated, 17% wild type; median duration 31.1 months (95% CI 14.8-not reached); median PFS 12.9 (10.9-19.6), 19.6 (11.1-36.6) and 12.7 months (7.4-12.9).",
    "Toxicity: grade 3 or higher creatine kinase rise 24%, diarrhoea 8%, anaemia 5%; 10% stopped for AEs.",
    "The randomised phase III trial RAMP 301 (NCT06072781; avutometinib plus defactinib vs investigator's choice) has not reported.",
], read=[("ASCO Post Aug 2025", "https://ascopost.com/articles/2025/08-august/avutometinib-plus-defactinib-in-recurrent-low-grade-serous-ovarian-cancer/"), ("OncLive April 2026 (update)", "https://www.onclive.com/view/avutometinib-plus-defactinib-maintains-durable-responses-in-lgsoc"), ("ClinicalTrials.gov (RAMP 301)", "https://classic.clinicaltrials.gov/show/NCT06072781")], tags=["Single-arm phase II", "Figures from a secondary report"])

GORDON = E("Doxil 30-49 (international)", "PLD 50 mg/m2 every 4 weeks vs topotecan 1.5 mg/m2 d1-5 every 3 weeks, recurrent or refractory disease", [
    "Randomised open-label phase III, long-term follow-up; 474 treated patients (239 vs 235), 481 randomised; 87% had died at analysis.",
    "Gordon AN, et al. Gynecol Oncol 2004;95(1):1-8." + sp(PL("Long-term survival advantage for women treated with pegylated liposomal doxorubicin compared with topotecan in a phase 3 randomized study of recurrent and refractory epithelial ovarian cancer", "Gordon", 2004, pmid=15385103)),
    "Outcomes (PLD vs topotecan; HR above 1 favours PLD): all treated, median OS 62.7 vs 59.7 weeks, HR 1.216 (95% CI 1.000-1.478), p=0.050; all randomised 63.6 vs 57.0 weeks, HR 1.23 (1.01-1.50), p=0.038; platinum-sensitive 107.9 vs 70.1 weeks, HR 1.432 (1.066-1.923), p=0.017; platinum-refractory: similar.",
    "Conclusion: longer survival with PLD, confined to platinum-sensitive disease.",
], read=[("BVS record", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-15385103")], tags=["Abstract only"])

HER_FR = E("PENELOPE, farletuzumab and PROCEED: antibodies and conjugates against HER2/HER3 and the folate receptor", "targeted agent plus chemotherapy vs chemotherapy (plus placebo)", [
    ("PENELOPE (pertuzumab plus chemotherapy vs placebo plus chemotherapy; platinum-resistant, low tumour HER3 mRNA; 156 patients; NCT01684878): Lorusso D, et al. Int J Gynecol Cancer 2019;29(7):1141-1147." + sp(PL("Patient-reported outcomes and final overall survival results from the randomized phase 3 PENELOPE trial evaluating pertuzumab in low tumor human epidermal growth factor receptor 3 (HER3) mRNA-expressing platinum-resistant ovarian cancer", "Lorusso", 2019, doi="10.1136/ijgc-2019-000370")), [
        "PFS HR 0.74 (95% CI 0.50-1.11); final OS HR 0.90 (0.61-1.32), p=0.60; follow-up about 26 months. Primary endpoint not met."]),
    ("Farletuzumab (NCT00849667; 1.25 or 2.5 mg/kg weekly vs placebo, with carboplatin and a taxane, first platinum-sensitive relapse; 1100 patients): Vergote I, et al. J Clin Oncol 2016;34(19):2271-2278." + sp(PL("A Randomized, Double-Blind, Placebo-Controlled, Phase III Study to Assess Efficacy and Safety of Weekly Farletuzumab in Combination With Carboplatin and Taxane in Patients With Ovarian Cancer in First Platinum-Sensitive Relapse", "Vergote", 2016, pmid=27001568)), [
        "Median PFS 9.5 and 9.7 vs 9.0 months; HR 0.99 (0.81-1.21) and 0.86 (0.70-1.06). Primary endpoint not met; benefit at 2.5 mg/kg in the prespecified low CA-125 subgroup (PFS HR 0.49, p=0.0028)."]),
    ("PROCEED (vintafolide plus PLD vs placebo plus PLD, platinum-resistant; EudraCT 2011-000348-11): stopped early; register results only.", [
        "230 patients analysed (143 vs 87): progression-free at 6 months 44.3% (95% CI 34.3-53.8) vs 43.1% (27.2-58.0); no hazard ratio posted."]),
], read=[("Leiden repository (PENELOPE)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/122859"), ("INCa bulletin (farletuzumab)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-303/a-randomized-double-blind-placebo-controlled-phase-iii-study-to-assess-efficacy-and-safety-of-weekly-farletuzumab-in-combination-with-carboplati"), ("EU Clinical Trials Register (PROCEED)", "https://www.clinicaltrialsregister.eu/ctr-search/trial/2011-000348-11/results")], tags=["Abstract only"])

COCH_PLD = E("Cochrane review: PLD in relapse (CD006910.pub3, searches to Jan 2022)", "regimens containing pegylated liposomal doxorubicin vs other treatment, 26 RCTs, 8277 participants", [
    "Newhouse R, Nelissen E, El-Shakankery KH, et al. Cochrane Database Syst Rev 2023;(7):CD006910 (update of the 2013 review)." + sp(PL("Pegylated liposomal doxorubicin for relapsed epithelial ovarian cancer", "Newhouse", 2023, doi="10.1002/14651858.CD006910.pub3")),
    ("Pooled results:", [
        "Platinum-sensitive, PLD combination vs another combination (5 studies, 2006 participants): OS HR 0.93 (95% CI 0.83-1.04), PFS HR 0.81 (0.74-0.89), both moderate certainty.",
        "Platinum-resistant, PLD vs other single agents: OS HR 0.96 (0.77-1.19; 6 studies, 1995 participants), PFS HR 0.94 (0.85-1.04; 4 studies, 1803 participants).",
        "Platinum-resistant, PLD plus another chemotherapy drug vs PLD: OS HR 0.92 (0.70-1.21), PFS HR 0.94 (0.73-1.22), more severe adverse events (RR 2.48, 1.98-3.09).",
    ]),
    "Conclusion: PLD combinations prolong PFS, not OS, in platinum-sensitive relapse; adding a drug to PLD in platinum-resistant relapse adds toxicity without clear benefit.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10321312")])

COCH_TOPO = E("Cochrane review: topotecan (CD005589, searches to Sept 2015)", "topotecan vs other treatment, 6 RCTs", [
    "Abudou M, Zhong D, Wu T, Wu X. Cochrane Database Syst Rev." + sp(PL("Topotecan for ovarian cancer", "Abudou", 2016, doi="10.1002/14651858.CD005589.pub2")),
    "Results (single trials, not pooled): OS not significantly different from paclitaxel (p=0.44) or PLD (p=0.34), but shorter than PLD in platinum-sensitive disease (median 70 vs 108 weeks); longer than treosulfan (p=0.0023). Adding thalidomide prolonged PFS (6 vs 4 months, p=0.02), not OS. Topotecan consolidation after first-line treatment: PFS HR 1.07, p=0.31.",
    "Conclusion: similar effect on OS to paclitaxel and PLD in platinum-resistant disease; severe haematological toxicity is common.",
], read=[("Cochrane", "https://www.cochrane.org/CD005589")])

COCH_BOWEL = E("Cochrane review: malignant bowel obstruction (CD007792, searches to Feb 2009)", "palliative surgery vs medical management, ovarian cancer", [
    "Kucukmetin A, Naik R, Galaal K, Bryant A, Dickinson HO. Cochrane Database Syst Rev 2010;(7):CD007792." + sp(PL("Palliative surgery versus medical management for bowel obstruction in ovarian cancer", "Kucukmetin", 2010, doi="10.1002/14651858.CD007792.pub2")),
    "No randomised trial found; one non-randomised study of 47 women (27 surgery, 20 octreotide). Survival was longer after surgery after adjustment (p&lt;0.001), but the size of the effect was not reported.",
    "Conclusion: weak, low-quality evidence for surgery; no firm conclusion possible.",
], read=[("Cochrane", "https://www.cochrane.org/evidence/CD007792_surgery-compared-non-surgical-treatment-relieve-symptoms-bowel-obstruction-ovarian-cancer")], tags=["No randomised trials included"])

COCH_TAM = E("Cochrane review: tamoxifen for relapse (CD001034, searches to April 2009)", "tamoxifen vs any other treatment", [
    "Williams C, Simera I, Bryant A. Cochrane Database Syst Rev 2010;(3):CD001034." + sp(PL("Tamoxifen for relapse of ovarian cancer", "Williams", 2010, doi="10.1002/14651858.CD001034.pub2")),
    "No comparative study was eligible. In uncontrolled phase II studies 9.6% of 623 patients responded and 31.9% of 411 had stable disease.",
    "Conclusion: no comparative evidence, so no recommendation could be made.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4235755")], tags=["No randomised trials included"])

OVARESIST = E("Ovaresist", "tamoxifen vs chemotherapy (weekly paclitaxel or PLD), platinum-resistant recurrence", [
    "Randomised phase III; 238 patients (82 tamoxifen, 156 chemotherapy: 70 paclitaxel, 86 PLD).",
    "Lindemann K, Gibbs E, &Aring;vall-Lundqvist E, et al. Br J Cancer 2017;116(4):455-463." + sp(PL("Chemotherapy vs tamoxifen in platinum-resistant ovarian cancer: a phase III, randomised, multicentre trial (Ovaresist)", "Lindemann", 2017, pmid=28118323, doi="10.1038/bjc.2016.435")),
    "Outcomes (tamoxifen vs chemotherapy): median PFS 8.3 (95% CI 8.0-10.4) vs 12.7 weeks (9.0-16.3), HR 1.54 (1.16-2.05), p=0.003; median OS 44.9 vs 46.9 weeks, HR 1.10 (0.82-1.47), p=0.53; partial response 3 patients (4.7%) vs response in 23 (about 17%).",
    "Toxicity: more nausea, mucositis, neuropathy, hand-foot syndrome and cytopenia with chemotherapy; quality-adjusted PFS did not differ (p=0.14).",
    "Conclusion: longer PFS with chemotherapy, but more toxicity and poorer quality of life than with tamoxifen; no OS difference.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5318972")])

MA_ENDO = E("Meta-analysis of endocrine therapy (Paleari 2017)", "tamoxifen, aromatase inhibitors or progestins, 53 trials, 2490 patients, mostly single-arm", [
    "Paleari L, Gandini S, Provinciali N, Puntoni M, Colombo N, Decensi A. Gynecol Oncol 2017;146(3):504-513." + sp(PL("Clinical benefit and risk of death with endocrine therapy in ovarian cancer: A comprehensive review and meta-analysis", "Paleari", 2017, doi="10.1016/j.ygyno.2017.06.036")),
    "Clinical benefit rate 41% (95% CI 34-48): tamoxifen 43% (30-56), aromatase inhibitors 39% (29-50), progestins 37% (26-48); receptor-positive tumours 46% (34-57); platinum-resistant 40% (29-51). Risk of death in 6 of 9 randomised trials: odds ratio 0.69 (0.50-0.97).",
], read=[("Milano-Bicocca repository", "https://boa.unimib.it/handle/10281/167133")], tags=["Abstract only"])

TOPO_PAC = E("Topotecan vs paclitaxel (international), long-term survival", "topotecan 1.5 mg/m2 d1-5 vs paclitaxel 175 mg/m2 over 3 h, both every 3 weeks, after one platinum regimen", [
    "Randomised phase III; 226 evaluable patients. ten Bokkel Huinink W, Lane SR, Ross GA. Ann Oncol 2004;15(1):100-103." + sp(PL("Long-term survival in a phase III, randomised study of topotecan versus paclitaxel in advanced epithelial ovarian carcinoma", "ten Bokkel Huinink", 2004, pmid=14679127)),
    "Outcomes (topotecan vs paclitaxel), 4 years after randomisation: median time to progression 18.9 vs 14.7 weeks, p=0.076; median OS 63.0 vs 53.0 weeks, p=0.44.",
    "Conclusion: no significant difference in progression or survival.",
], read=[("PubAnnotation copy of the abstract", "https://pubannotation.org/docs/sourcedb/PubMed/sourceid/14679127")], tags=["Abstract only"])

ASSIST5 = E("ASSIST-5 (canfosfamide; NCT00350948)", "canfosfamide 1000 mg/m2 plus PLD 50 mg/m2 vs PLD 50 mg/m2 alone, platinum-resistant", [
    "Randomised phase III, stopped after a study hold with 125 of 244 planned patients (65 vs 60).",
    "Vergote I, Finkler NJ, Hall JB, et al. Int J Gynecol Cancer 2010;20(5):772-780." + sp(PL("Randomized phase III study of canfosfamide in combination with pegylated liposomal doxorubicin compared with pegylated liposomal doxorubicin alone in platinum-resistant ovarian cancer", "Vergote", 2010)),
    "Outcomes (combination vs PLD): median PFS 5.6 vs 3.7 months, HR 0.92, p=0.72 (CI not in the abstract); platinum-refractory or primary resistant subgroup (75 patients) 5.6 vs 2.9 months, HR 0.55, p=0.04.",
    "Toxicity: haematological AEs 66% vs 44%; hand-foot syndrome 23% vs 39%, stomatitis 31% vs 49%.",
    "Conclusion: no overall PFS gain. The larger ASSIST-1 trial (canfosfamide vs PLD or topotecan, third line, 2009) could not be read.",
], read=[("University of Dundee record", "https://discovery.dundee.ac.uk/en/publications/randomized-phase-iii-study-of-canfosfamide-in-combination-with-pe/")], tags=["Abstract only"])

ONGOING = E("Phase III trials without results, December 2026", "no efficacy report found", [
    ("Antibody-drug conjugates, platinum-resistant (each vs investigator's choice of chemotherapy):", [
        "REJOICE-Ovarian01, phase III part (NCT06161025): raludotatug deruxtecan (CDH6); 860 patients planned, enrolling.",
        "GOG-3132 / BEHOLD-Ovarian01 (NCT07286266): mocertatug rezetecan (B7-H4); recruitment started.",
        "PANKU-GYN01 (NCT06994195): BL-B01D1; 450 planned, enrolling.",
        "SHR-A1921 (NCT06394492): terminated, 65 patients listed; no results found.",
    ]),
    ("Antibody-drug conjugates, maintenance in platinum-sensitive relapse:", [
        "GLORIOSA / GOG-3078 / ENGOT-ov76 (NCT05445778): mirvetuximab soravtansine plus bevacizumab vs bevacizumab, FR-alpha-high; described as ongoing in June 2026.",
        "TroFuse-022 / ENGOT-ov84 / GOG-3103 (NCT06824467): sacituzumab tirumotecan with or without bevacizumab vs standard care; recruiting.",
        "REJOICE-Ovarian03 (EU CT 2025-522715-41-00): raludotatug deruxtecan with or without bevacizumab vs standard maintenance; authorised.",
    ]),
    ("Other agents:", [
        "RAMP 301 (NCT06072781): avutometinib plus defactinib vs investigator's choice, recurrent low-grade serous carcinoma; about 270 planned.",
        "ASPENOVA (NCT07546500): azenosertib (WEE1 inhibitor) vs chemotherapy, cyclin E1-positive platinum-resistant high-grade serous carcinoma; 420 planned, enrolling.",
        "OnPrime / GOG-3076 (NCT05281471): intraperitoneal olvimulogene nanivacirepvec (oncolytic vaccinia virus) then a platinum doublet and bevacizumab vs physician's choice of chemotherapy and bevacizumab, platinum-resistant or -refractory; 186 planned; the company expected top-line data in the second half of 2026, none found.",
    ]),
    "First-line maintenance trial DESTINY-Ovarian01 (trastuzumab deruxtecan plus bevacizumab vs bevacizumab, HER2 IHC 3+/2+; about 580 planned) is also under way.",
], read=[("REJOICE-Ovarian01", "https://ctv.veeva.com/study/a-study-of-raludotatug-deruxtecan-r-dxd-in-subjects-with-platinum-resistant-high-grade-ovarian-p"), ("BEHOLD-Ovarian01", "https://www.eurekalert.org/news-releases/1137719"), ("PANKU-GYN01", "https://ctv.veeva.com/study/a-study-comparing-bl-b01d1-with-the-investigators-choice-of-chemotherapy-in-patients-with-platinum"), ("SHR-A1921", "https://ctv.veeva.com/study/shr-a1921-for-injection-in-patients-with-platinum-resistant-recurrent-epithelial-ovarian-cancer"), ("GLORIOSA", "https://onclive.com/view/mirvetuximab-soravtansine-carboplatin-improves-orr-but-fails-to-extend-pfs-in-fr--high-recurrent-ovarian-cancer"), ("TroFuse-022", "https://trials.cancervic.org.au/details/vctl_nct06824467"), ("REJOICE-Ovarian03", "https://patient.info/research/trials/platinum-sensitive-high-grade-serous-or--2025-522715-41-00"), ("ASPENOVA", "https://ctv.veeva.com/study/a-study-of-azenosertib-zn-c3-versus-investigators-choice-chemotherapy-in-subjects-with-platinum-r"), ("OnPrime listing", "https://ctv.veeva.com/study/efficacy-safety-of-olvi-vec-and-platinum-doublet-bevacizumab-compared-to-platinum-doublet-beva"), ("OnPrime status", "https://www.barchart.com/story/news/3838398/genelux-corporation-reports-second-quarter-financial-results-and-provides-business-updates"), ("DESTINY-Ovarian01", "https://www.daiichisankyo.com/files/news/pressrelease/pdf/202512/20251209_E.pdf")], tags=["No results yet"])

# NEW ENTRIES ABOVE THIS LINE

P = "Ovary/Epithelial_ovarian"
A = "after:Chemotherapy"
BOXES = [
    (P, A, "Recurrent disease: when to start treatment (added December 2026)", "", [OV05]),
    (P, A, "Recurrent disease: secondary cytoreductive surgery (added December 2026)", "", [DESKTOP3, SOC1, GOG213S, SOCCER, MA_SCS_W, MA_SCS_K]),
    (P, A, "Recurrent disease: HIPEC (added December 2026)", "", [CHIPOR, HORSE, MSKHIPEC, MA_HIPEC]),
    (P, A, "Recurrent disease: platinum-sensitive chemotherapy (added December 2026)", "", [ICON4, AGO25, CALYPSO, HECTOR, OVA301, INOVATYON, MITO8]),
    (P, A, "Recurrent disease: antiangiogenic agents (added December 2026)", "", [OCEANS, GOG213B, MITO16B, AGO221, ICON6, AURELIA, TRINOVA1, TRINOVA2, APPROVE, PH2TKI, COCH_ANGIO]),
    (P, A, "Recurrent disease: platinum-resistant chemotherapy and targeted agents (added December 2026)", "", [ROSELLA, CORAIL, PATUPILONE, GEM_PLD, INNOVATE3, NEG_TARGET, GORDON, HER_FR, TOPO_PAC, ASSIST5, COCH_PLD, COCH_TOPO]),
    (P, A, "Recurrent disease: antibody-drug conjugates (added December 2026)", "", [MIRASOL, FORWARD1, RAINFOL02, SORAYA, MIROVA, ADC_PH2]),
    (P, A, "Recurrent disease: low-grade serous carcinoma (added December 2026)", "", [LOGS, MILO, RAMP201]),
    (P, A, "Recurrent disease: hormonal therapy and bowel obstruction (added December 2026)", "", [COCH_TAM, COCH_BOWEL, OVARESIST, MA_ENDO]),
    (P, A, "Recurrent disease: phase III trials awaiting results (added December 2026)", "", [ONGOING]),
]
NAMES = {P: ["MRC OV05", "DESKTOP III", "SOC-1 (final OS)", "GOG-0213", "SOCceR", "CHIPOR", "HORSE", "MSK Team Ovary HIPEC",
             "ICON4", "AGO-OVAR 2.5", "CALYPSO (final OS)", "HECTOR", "OVA-301", "INOVATYON", "MITO-8", "OCEANS (final OS)", "MITO16b",
             "AGO-OVAR 2.21", "ICON6 (final OS)", "AURELIA", "TRINOVA-1", "TRINOVA-2", "APPROVE", "MITO-11", "TRIAS",
             "ROSELLA (final OS)", "CORAIL", "MIRASOL (final OS)", "FORWARD I",
             "RAINFOL-02", "SORAYA", "PICCOLO", "MIROVA",
             "REJOICE-Ovarian01 (phase II part)", "DESTINY-PanTumor02", "UPLIFT",
             "INNOVATE-3", "OVAL", "ARTISTRY-7", "AXLerate-OC",
             "GOG 281 (LOGS)", "MILO", "RAMP 201",
             "PLD vs topotecan (Gordon)", "PENELOPE", "farletuzumab", "PROCEED",
             "Cochrane reviews (PLD, topotecan, bowel obstruction, tamoxifen)",
             "Ovaresist", "ASSIST-5", "topotecan vs paclitaxel"]}
UNREADABLE = [
    "ASSIST-1 (canfosfamide vs PLD or topotecan, third line, 2009): abstract not shown at three sources; ASSIST-3 not found as a full report",
    "Farletuzumab in platinum-resistant disease (FAR-122): no report read",
    "Randomised weekly paclitaxel trials in recurrence (weekly vs 3-weekly): no source read",
    "RAINFOL-02, ARTISTRY-7, AXLerate-OC: company figures in the trade press only; no peer-reviewed report found",
    "MIRASOL final analysis, MIROVA: congress reports only",
    "PROCEED: no hazard ratio posted; the full report was not found",
]
NO_RESULTS = [
    "REJOICE-Ovarian01 phase III part, NCT06161025: raludotatug deruxtecan vs chemotherapy, platinum-resistant; enrolling (ctv.veeva.com)",
    "BEHOLD-Ovarian01 / GOG-3132, NCT07286266: mocertatug rezetecan vs chemotherapy; recruitment started (eurekalert.org)",
    "PANKU-GYN01, NCT06994195: BL-B01D1 vs chemotherapy; enrolling (ctv.veeva.com)",
    "SHR-A1921, NCT06394492: vs chemotherapy; terminated (ctv.veeva.com)",
    "UP-NEXT, NCT05329545: upifitamab rilsodotin vs placebo maintenance; terminated (ctv.veeva.com)",
    "GLORIOSA, NCT05445778: mirvetuximab plus bevacizumab maintenance; ongoing June 2026 (onclive.com)",
    "TroFuse-022, NCT06824467: sacituzumab tirumotecan maintenance; recruiting (trials.cancervic.org.au)",
    "REJOICE-Ovarian03, EU CT 2025-522715-41-00: raludotatug deruxtecan maintenance; authorised (patient.info)",
    "RAMP 301, NCT06072781: avutometinib plus defactinib vs investigator's choice, low-grade serous; no results found (clinicaltrials.gov)",
    "ASPENOVA, NCT07546500: azenosertib vs chemotherapy, cyclin E1 positive; enrolling (ctv.veeva.com)",
    "OnPrime / GOG-3076, NCT05281471: Olvi-Vec then platinum-bevacizumab; top-line expected second half of 2026 (company release)",
    "DESTINY-Ovarian01: trastuzumab deruxtecan plus bevacizumab first-line maintenance; under way (company release)",
]
ERRORS = []
