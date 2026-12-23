"""Rectum update (December 2026), part B: total neoadjuvant therapy (TNT), neoadjuvant chemotherapy
without RT, oxaliplatin added to preoperative chemoradiotherapy, and adjuvant chemotherapy after
preoperative (chemo)RT.

Every number comes from the research notes /home/claude/notes/rectum_B_tnt_chemo.md (23 Dec 2026),
read at the sources listed in each entry's "Read at" line. Merged by gen_rectum.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from rectum_common import PL, GR, refs

P = "Rectum/Neoadjuvant_RT"

# ============================================================== TNT vs CRT and adjuvant chemo

PRODIGE23 = E("PRODIGE 23 (UNICANCER; France)", "neoadjuvant mFOLFIRINOX x6 then chemoradiotherapy, TME and 6 cycles adjuvant chemotherapy vs chemoradiotherapy, TME and 12 cycles adjuvant chemotherapy, cT3-T4 M0 rectal adenocarcinoma", [
    "Randomised phase III; 461 patients (231 vs 230), randomised June 2012 - June 2017. Primary endpoint: disease-free survival.",
    "Conroy T, Bosset JF, Etienne PL, et al. Neoadjuvant chemotherapy with FOLFIRINOX and preoperative chemoradiotherapy for patients with locally advanced rectal cancer (UNICANCER-PRODIGE 23): a multicentre, randomised, open-label, phase 3 trial. Lancet Oncol 2021;22(5):702-715. "
    + PL("Neoadjuvant chemotherapy with FOLFIRINOX and preoperative chemoradiotherapy for patients with locally advanced rectal cancer (UNICANCER-PRODIGE 23): a multicentre, randomised, open-label, phase 3 trial", "Conroy", 2021, pmid=33862000, doi="10.1016/S1470-2045(21)00079-6") + ".",
    "Long-term report: Conroy T, Castan F, Etienne PL, et al. Total neoadjuvant therapy with mFOLFIRINOX versus preoperative chemoradiotherapy in patients with locally advanced rectal cancer: long-term results of the UNICANCER-PRODIGE 23 trial. Ann Oncol 2024;35(10):873-881. "
    + PL("Total neoadjuvant therapy with mFOLFIRINOX versus preoperative chemoradiotherapy in patients with locally advanced rectal cancer: long-term results of the UNICANCER-PRODIGE 23 trial", "Conroy", 2024, pmid=38986769, doi="10.1016/j.annonc.2024.06.019") + ".",
    ("Outcomes (FOLFIRINOX TNT vs standard), median follow-up 46.5 months (IQR 35.4-61.6):", [
        "3-year DFS 76% (95% CI 69-81) vs 69% (62-74); stratified HR 0.69 (0.49-0.97), p=0.034.",
        "3-year metastasis-free survival 79% (73-84) vs 72% (65-77); HR 0.64 (0.44-0.93), p=0.017. Distant metastasis 17% vs 25%.",
        "Locoregional relapse 4% vs 6%; HR 0.78 (0.34-1.79), p=0.56.",
        "3-year OS 91% (86-94) vs 88% (83-91); HR 0.65 (0.40-1.05), p=0.0773.",
        "Surgery done 92% vs 95% (p=0.26). Adjuvant chemotherapy given 160/207 (77%) vs 158/201 (79%).",
    ]),
    ("Long-term outcomes, median follow-up 82.2 months (hazard ratios not given in the abstract):", [
        "7-year DFS 67.6% (95% CI 60.7-73.9) vs 62.5% (55.6-68.6); restricted mean survival time (RMST) difference 5.73 months (0.05-11.41), p=0.048.",
        "7-year metastasis-free survival 79.2% (73.0-84.4) vs 72.3% (65.8-77.8); RMST difference 6.1 months (0.93-11.37), p=0.021.",
        "7-year OS 81.9% (75.8-86.6) vs 76.1% (69.7-81.2); RMST difference 4.37 months (0.35-8.38), p=0.033.",
    ]),
    "Toxicity: neoadjuvant FOLFIRINOX grade 3 or higher AEs 47% (neutropenia 17%, diarrhoea 11%), serious AEs 20%. During CRT grade 3 or higher lymphopenia 28% vs 30%. Adjuvant phase grade 3 or higher AEs 45% vs 76% (lymphopenia 11% vs 27%, neutropenia 6% vs 18%, peripheral sensory neuropathy 12% vs 21%); serious AEs during adjuvant therapy 11% vs 23% (p=0.0049); serious AEs over the whole treatment period 27% vs 22% (p=0.167). Treatment-related deaths 1/226 vs 2/227. Safety profile unchanged at the long-term analysis.",
    "Conclusion: intensification with FOLFIRINOX before preoperative CRT improved DFS and metastasis-free survival, and at 7 years overall survival, compared with standard CRT.",
], read=[("Europe PMC record (2021)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33862000&resultType=core&format=json"),
         ("ASCO Post 25 May 2021", "https://ascopost.com/issues/may-25-2021/addition-of-neoadjuvant-folfirinox-to-preoperative-chemoradiotherapy-in-locally-advanced-rectal-cancer/"),
         ("Europe PMC record (2024)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38986769&resultType=core&format=json")],
   tags=["Abstract only"])

RAPIDO5 = E("RAPIDO 5-year (Netherlands/Sweden/international; NCT01558921)", "short-course RT 5x5 Gy then 6 cycles CAPOX (or 9 FOLFOX4) then TME (EXP) vs long-course capecitabine CRT then TME with or without adjuvant chemotherapy (STD), high-risk locally advanced rectal cancer", [
    "Fuller figures from the 5-year report already cited above (Dijkstra 2023); 920 randomised; 460 EXP and 446 STD eligible for the locoregional failure analysis, 857 with R0/R1 resection in the locoregional recurrence analysis.",
    "Dijkstra EA, Nilsson PJ, Hospers GAP, et al. Locoregional failure during and after short-course radiotherapy followed by chemotherapy and surgery compared with long-course chemoradiotherapy and surgery: a 5-year follow-up of the RAPIDO trial. Ann Surg 2023;278(4):e766-e772. "
    + PL("Locoregional failure during and after short-course radiotherapy followed by chemotherapy and surgery compared with long-course chemoradiotherapy and surgery: a 5-year follow-up of the RAPIDO trial", "Dijkstra", 2023, pmid=36661037, doi="10.1097/SLA.0000000000005799") + ".",
    ("Outcomes (EXP vs STD), median follow-up 5.6 years (IQR 5.4-7.5):", [
        "Locoregional failure 54/460 (11.7%) vs 36/446 (8.1%), p=0.07.",
        "Locoregional recurrence 44/431 (10.2%) vs 26/428 (6.1%), p=0.027; after R0 resection 7.2% vs 3.9%, p=0.049.",
        "5-year disease-related treatment failure 27.8% (95% CI 23.7-31.8) vs 34.0% (29.6-38.4); HR 0.79 (0.63-1.00), p=0.0480.",
        "5-year distant metastases 23.0% vs 30.4%; HR 0.73 (0.57-0.93), p=0.011.",
        "5-year OS 81.7% vs 80.2%; HR 0.91 (0.70-1.19), p=0.50.",
    ]),
    "Conclusion: the experimental arm was associated with a higher risk of locoregional recurrence; the reductions in disease-related treatment failure and distant metastases persisted at 5 years; further refinement of TNT is needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10481913")])

RAPIDOQOL = E("RAPIDO quality of life and late toxicity", "same comparison as above", [
    "Secondary analysis: EORTC quality-of-life and LARS questionnaires 3 years after surgery in patients free of disease-related treatment failure; of 574 eligible, 495 questionnaires returned (86%), 453 analysed; toxicity assessed at 6, 12, 24 or 36 months.",
    "Dijkstra EA, Hospers GAP, Kranenbarg EMK, et al. Quality of life and late toxicity after short-course radiotherapy followed by chemotherapy or chemoradiotherapy for locally advanced rectal cancer - the RAPIDO trial. Radiother Oncol 2022;171:69-76. "
    + PL("Quality of life and late toxicity after short-course radiotherapy followed by chemotherapy or chemoradiotherapy for locally advanced rectal cancer - the RAPIDO trial", "Dijkstra", 2022, pmid=35447283, doi="10.1016/j.radonc.2022.04.013") + ".",
    "Outcomes: score values not read. Grade 3 or higher late toxicity not more frequent than with standard CRT (figures not read).",
    "Conclusion: the TNT arm did not compromise health-related quality of life or bowel function and did not cause more grade 3 or higher toxicity than standard CRT 3 years after surgery.",
], read=[("Leiden repository", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3566691")],
   tags=["Abstract only"])

STELLAR5 = E("STELLAR 5-year (China; NCT02533271)", "short-course RT 5x5 Gy followed by 4 cycles CAPOX then TME vs long-course capecitabine CRT then TME, adjuvant chemotherapy in both, locally advanced rectal cancer", [
    "Long-term report of the randomised phase III trial described above (Jin 2022); 599 patients (591 in the ESTRO 2025 press release).",
    "Five-year outcomes of short-term radiotherapy plus chemotherapy versus long-term chemoradiotherapy for locally advanced rectal cancer: updated results of the STELLAR trial. J Clin Oncol 2026 (authors, volume, DOI and PMID not seen). "
    + PL("Five-year outcomes of short-term radiotherapy plus chemotherapy versus long-term chemoradiotherapy for locally advanced rectal cancer: updated results of the STELLAR trial", "", 2026) + "",
    ("Outcomes (TNT vs CRT), median follow-up 68.7 months (p values not read):", [
        "5-year DFS 62.0% vs 58.7%; HR 0.849 (95% CI 0.662-1.089), not significant.",
        "5-year OS 78.1% vs 69.7%; HR 0.739 (0.550-0.993).",
        "Distant metastasis and locoregional recurrence rates similar (figures not given).",
        "ESMO high-risk subgroup: OS HR 0.663 (0.469-0.937); DFS HR 0.765 (0.568-1.032).",
        "Patients with distant metastasis or locoregional recurrence: post-recurrence PFS HR 0.691 (0.497-0.961); post-recurrence survival HR 0.698 (0.490-0.994).",
    ]),
    "Conclusion: short-course RT followed by chemotherapy gave a lasting overall survival benefit and is a reasonable alternative to standard CRT, particularly in high-risk patients; the DFS difference was not significant.",
], read=[("INCa Nota Bene Cancer bulletin 693 (3 Aug 2026)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-693-du-3-aout-2026/five-year-outcomes-of-short-term-radiotherapy-plus-chemotherapy-versus-long-term-chemoradiotherapy-for-locally-advanced-rectal-cancer-updated-resu"),
         ("ESTRO 2025 press release", "https://www.eurekalert.org/news-releases/1081962")],
   tags=["Figures from a secondary report"])

DOUBLET = E("Doublet long-course TNT (West China Hospital-led, 9 Chinese centres; Wang et al.)", "long-course RT with induction, concurrent and consolidation capecitabine plus oxaliplatin (n=232) vs capecitabine CRT, surgery and adjuvant chemotherapy (n=226), stage II-III rectal adenocarcinoma with at least one MRI high-risk feature", [
    "Open-label randomised phase III (1:1); 458 patients, June 2017 - December 2023. Primary endpoint: disease-free survival. RT and chemotherapy doses not read.",
    "Wang Z (corresponding author), et al. J Clin Oncol 2026 (title, volume, pages and PMID not seen). "
    + PL("Doublet long-course total neoadjuvant therapy versus neoadjuvant chemoradiotherapy in high-risk locally advanced rectal cancer", "Wang", 2026, doi="10.1200/JCO-25-03110") + ".",
    ("Outcomes (doublet TNT vs CRT), median follow-up 51 months:", [
        "3-year DFS 74.8% vs 66.0%; HR 0.674 (95% CI 0.489-0.929), p=0.016.",
        "3-year metastasis-free survival 77.7% vs 67.6%; HR 0.655 (0.469-0.915), p=0.013.",
        "3-year OS 90.2% vs 87.5%; HR 0.727, p=0.167.",
        "Locoregional failure 6.03% vs 6.19%.",
        "pCR (operated patients) 26.37% vs 9.80%, p less than 0.001; TRG 0-1 49.25% vs 28.92%; ypN0 81.09% vs 69.12%.",
    ]),
    "Toxicity: grade 3 or higher AEs during neoadjuvant therapy 27.59% vs 8.56% (most often thrombocytopenia); severe AEs over the whole course 28.02% vs 24.32%; major postoperative complications comparable.",
    "Conclusion: doublet long-course TNT improved DFS, metastasis-free survival and pCR with manageable toxicity; the control arm reflects an earlier treatment paradigm and longer follow-up is needed.",
], read=[("ASCO Post Aug 2026", "https://ascopost.com/articles/2026/08-august/phase-iii-trial-supports-intensified-total-neoadjuvant-therapy-in-high-risk-rectal-cancer/")],
   tags=["Figures from a secondary report"])

UNION = E("UNION (China, multicentre; NCT04928807)", "short-course RT then 2 cycles camrelizumab plus CAPOX, TME, then 6 cycles camrelizumab plus CAPOX and up to 17 further camrelizumab doses vs long-course CRT then 2 cycles CAPOX, TME, then 6 cycles CAPOX, T3-4 or N+ rectal adenocarcinoma", [
    "Randomised phase III; 231 patients (intention-to-treat 113 vs 118), enrolled July 2021 - March 2023; data cutoff 11 July 2023. Primary endpoint of this report: pCR; 3-year event-free and overall survival immature.",
    "Neoadjuvant short-course radiotherapy followed by camrelizumab and chemotherapy in locally advanced rectal cancer (UNION): early outcomes of a multicenter randomized phase III trial. Ann Oncol 2024 (authors, volume, pages and DOI not seen). "
    + PL("Neoadjuvant short-course radiotherapy followed by camrelizumab and chemotherapy in locally advanced rectal cancer (UNION): early outcomes of a multicenter randomized phase III trial", "", 2024) + "",
    ("Outcomes (SCRT-camrelizumab vs long-course CRT):", [
        "Surgery performed 92% vs 83.9%.",
        "pCR (ypT0N0) 39.8% (95% CI 30.7-49.5) vs 15.3% (9.3-23.0); difference 24.6%, OR 3.7 (2.0-6.9), p less than 0.001.",
    ]),
    "Toxicity: grade 3 or higher treatment-related AEs 29.2% vs 27.2%; surgical complications 40.0% vs 40.8%.",
    "Conclusion: short-course RT followed by camrelizumab plus CAPOX significantly improved pCR over long-course CRT followed by CAPOX, with a tolerable safety profile.",
], read=[("INCa Nota Bene Cancer bulletin 611", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-611/neoadjuvant-short-course-radiotherapy-followed-by-camrelizumab-and-chemotherapy-in-locally-advanced-rectal-cancer-union-early-outcomes-of-a-mult")],
   tags=["Early results only", "Figures from a secondary report"])

RIESCO = E("Riesco-Martinez meta-analysis (randomised trials only)", "TNT (induction or consolidation chemotherapy with long-course CRT or short-course RT) vs standard neoadjuvant CRT", [
    "Meta-analysis of 8 randomised trials (GCR-3, Marechal 2012, INOVA, Polish II, WAIT, KCSG CO 14-03, PRODIGE 23, RAPIDO); 2301 patients (1170 TNT, 1131 standard).",
    "Riesco-Martinez MC, Fernandez-Martos C, Gravalos-Castro C, et al. Impact of total neoadjuvant therapy vs. standard chemoradiotherapy in locally advanced rectal cancer: a systematic review and meta-analysis of randomized trials. Cancers (Basel) 2020;12(12):3655. "
    + PL("Impact of total neoadjuvant therapy vs. standard chemoradiotherapy in locally advanced rectal cancer: a systematic review and meta-analysis of randomized trials", "Riesco-Martinez", 2020, doi="10.3390/cancers12123655") + ".",
    ("Outcomes (TNT vs standard CRT):", [
        "pCR 23.5% vs 13.3%; OR 1.99 (95% CI 1.59-2.49), p less than 0.001 (I2 36%). Induction OR 2.13 (1.44-3.17); consolidation OR 1.92 (1.46-2.53); long-course CRT OR 1.97 (1.37-2.84); short-course RT OR 1.88 (1.13-3.13).",
        "3-year DFS (4 trials, 1996 patients) HR 0.82 (0.71-0.95), p=0.01.",
        "3-year OS (4 trials) HR 0.81 (0.67-0.99), p=0.04.",
        "R0 86.2% vs 84.3%; OR 1.18 (0.89-1.55), p=0.25.",
    ]),
    "Toxicity: grade 3-4 AEs (7 trials) not significantly different (full text and abstract give different odds ratios); postoperative complications within 30 days OR 1.01 (0.82-1.25).",
    "Conclusion: TNT was associated with higher pCR, DFS and OS than standard CRT without a significant increase in severe AEs; longer follow-up needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7762140")], tags=["Meta-analysis"])

TURRI = E("Turri network meta-analysis (randomised trials only)", "9 neoadjuvant strategies vs long-course CRT with single-agent fluoropyrimidine (L-CRT1)", [
    "Systematic review and frequentist random-effects network meta-analysis of 27 randomised trials, 13,413 patients. Strategies: induction chemotherapy plus L-CRT, L-CRT plus consolidation, short-course RT (SCRT) plus consolidation, chemotherapy alone, SCRT with early or delayed surgery, long-course RT alone, L-CRT with fluoropyrimidine plus oxaliplatin (L-CRT2). Primary outcome pCR; effect measure relative risk (RR).",
    "Turri G, Ostuzzi G, Vita G, et al. Treatment of locally advanced rectal cancer in the era of total neoadjuvant therapy: a systematic review and network meta-analysis. JAMA Netw Open 2024;7(6):e2414702. "
    + PL("Treatment of locally advanced rectal cancer in the era of total neoadjuvant therapy: a systematic review and network meta-analysis", "Turri", 2024, pmid=38833249, doi="10.1001/jamanetworkopen.2024.14702") + ".",
    ("Outcomes (RR vs L-CRT1):", [
        "pCR: L-CRT plus consolidation 1.96 (95% CI 1.25-3.06); SCRT plus consolidation 1.76 (1.34-2.30); induction plus L-CRT 1.57 (1.09-2.25); L-CRT2 1.27 (1.09-1.47); chemotherapy alone 0.75 (0.57-0.98); long-course RT alone 0.36 (0.24-0.54); SCRT with early surgery 0.07 (0.02-0.22); SCRT with delayed surgery 0.37 (0.10-1.40).",
        "5-year locoregional recurrence: SCRT plus consolidation 1.65 (1.03-2.63); long-course RT alone 2.08 (1.34-3.22).",
        "3-year distant recurrence: SCRT plus consolidation 0.83 (0.71-0.98); L-CRT2 0.80 (0.69-0.93).",
        "No strategy outperformed the others for overall survival at 5 years. (3-year DFS and OS estimates are not shown here because the abstract and the paper's table give different values.)",
    ]),
    "Conclusion: TNT regimens gave the highest pCR rates, but the pCR gains did not fully translate into survival benefit; longer follow-up needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11151159")], tags=["Meta-analysis"])

WU = E("Wu Bayesian network meta-analysis", "short-course RT-based TNT (S-TNT) vs long-course CRT-based TNT with induction or consolidation chemotherapy (L-TNT) vs CRT", [
    "Bayesian network meta-analysis of 38 studies (30 cohorts), randomised and non-randomised. Primary endpoint: pCR.",
    "Wu Q, Zhou J, Huang J, et al. Total neoadjuvant therapy versus chemoradiotherapy for locally advanced rectal cancer: Bayesian network meta-analysis. Br J Surg 2023;110(7):784-796 (correction BJS 2024). "
    + PL("Total neoadjuvant therapy versus chemoradiotherapy for locally advanced rectal cancer: Bayesian network meta-analysis", "Wu", 2023, pmid=37191308, doi="10.1093/bjs/znad120") + ".",
    ("Outcomes:", [
        "pCR OR: L-TNT vs CRT 1.78 (95% CI 1.43-2.26); S-TNT vs CRT 1.75 (1.23-2.50); S-TNT vs L-TNT 0.99 (0.65-1.48).",
        "OS HR: S-TNT vs CRT 0.83 (0.60-1.14); L-TNT vs CRT 0.89 (0.65-1.13).",
        "DFS HR: S-TNT vs CRT 0.80 (0.49-1.25); L-TNT vs CRT 0.71 (0.49-1.01); L-TNT with consolidation chemotherapy vs CRT 0.44 (0.20-0.99).",
        "Distant metastasis-free survival: no significant differences (S-TNT vs CRT 0.73, 0.32-1.51).",
        "Clinicopathological complete response OR: S-TNT 2.17 (1.18-3.93); L-TNT 2.43 (1.66-3.70).",
    ]),
    "Conclusion: both S-TNT (3 or more cycles of chemotherapy) and L-TNT improved pCR over CRT, with similar pCR and survival between them; L-TNT with consolidation chemotherapy showed a possible marginal DFS benefit.",
], read=[("BJS article page", "https://academic.oup.com/bjs/article/110/7/784/7164171")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

ZHANG = E("Zhang meta-analysis (15 trials)", "TNT vs standard neoadjuvant CRT", [
    "Meta-analysis of 15 trials: 7 randomised (2077 patients) and 8 non-randomised (1502); 3579 patients in total.",
    "Zhang X, Ma S, Guo Y, et al. Total neoadjuvant therapy versus standard therapy in locally advanced rectal cancer: a systematic review and meta-analysis of 15 trials. PLoS One 2022;17(11):e0276599. "
    + PL("Total neoadjuvant therapy versus standard therapy in locally advanced rectal cancer: a systematic review and meta-analysis of 15 trials", "Zhang", 2022, pmid=36331947, doi="10.1371/journal.pone.0276599") + ".",
    ("Outcomes (TNT vs standard):", [
        "pCR 22.7% (412/1812) vs 13.6% (240/1767); OR 1.85 (95% CI 1.39-2.46), p less than 0.0001.",
        "DFS HR 0.80 (0.69-0.92), p=0.001. OS HR 0.75 (0.62-0.89), p=0.002.",
        "R0 86.5% vs 82.6%; OR 1.34 (1.05-1.71), p=0.02.",
        "Local recurrence (2 studies) 12.2% vs 7.3%; OR 1.82 (0.95-3.49), p=0.07. Distant metastasis 20.0% vs 24.2%; OR 0.77 (0.58-1.03), p=0.08.",
    ]),
    "Toxicity: grade 3-4 complications during CRT 28.9% vs 27.6%; surgical complications 21.0% vs 21.2%, OR 1.02 (0.83-1.26).",
    "Conclusion: TNT appeared advantageous for pCR, R0, DFS and OS with comparable complications; limited by few randomised trials and short follow-up.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9635708/")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

KASI = E("Kasi meta-analysis", "TNT vs CRT followed by surgery and adjuvant chemotherapy", [
    "Systematic review and meta-analysis of 7 studies (randomised and non-randomised); 2416 patients (1206 TNT).",
    "Kasi A, Abbasi S, Handa S, et al. Total neoadjuvant therapy vs standard therapy in locally advanced rectal cancer: a systematic review and meta-analysis. JAMA Netw Open 2020 (volume and pages not seen). "
    + PL("Total neoadjuvant therapy vs standard therapy in locally advanced rectal cancer: a systematic review and meta-analysis", "Kasi", 2020, doi="10.1001/jamanetworkopen.2020.30097") + ".",
    ("Outcomes (TNT vs standard):", [
        "Pooled pCR 29.9% vs 14.9%; OR 2.44 (95% CI 1.99-2.98).",
        "Sphincter-preserving surgery (4 studies) OR 1.06 (0.73-1.54); ileostomy (2 studies) OR 1.05 (0.76-1.46).",
        "DFS (3 studies) OR 2.07 (1.20-3.56), I2=49%, favouring TNT. OS not pooled.",
    ]),
    "Toxicity: grade 3-4 toxic effects (neutropenia, lymphopenia) more common with TNT in 2 of 7 studies, without more discontinuation or dose reduction.",
    "Conclusion: TNT improved pCR and suggested better DFS; the true effect on DFS and OS was unclear.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7745099")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

# ============================================================== induction vs consolidation

CAO12 = E("CAO/ARO/AIO-12 long-term (German Rectal Cancer Study Group; 18 German centres)", "induction chemotherapy (3 cycles fluorouracil/leucovorin/oxaliplatin) then CRT then TME (group A) vs CRT then consolidation chemotherapy (3 cycles) then TME (group B), locally advanced rectal cancer", [
    "Randomised phase II; 311 enrolled, 306 evaluable (156 A, 150 B). RT 50.4 Gy in 28 fractions with fluorouracil and oxaliplatin; TME around day 123. Primary endpoint pCR (earlier report: 17% A vs 25% B).",
    "Fokas E, Schlenska-Lange A, Polat B, et al. Chemoradiotherapy plus induction or consolidation chemotherapy as total neoadjuvant therapy for patients with locally advanced rectal cancer: long-term results of the CAO/ARO/AIO-12 randomized clinical trial. JAMA Oncol 2022;8(1):e215445. "
    + PL("Chemoradiotherapy plus induction or consolidation chemotherapy as total neoadjuvant therapy for patients with locally advanced rectal cancer: long-term results of the CAO/ARO/AIO-12 randomized clinical trial", "Fokas", 2022, pmid=34792531, doi="10.1001/jamaoncol.2021.5445") + ".",
    ("Outcomes (A vs B), median follow-up 43 months (range 35-60):", [
        "3-year DFS 73% in both groups; HR 0.95 (95% CI 0.63-1.45), p=0.82.",
        "3-year locoregional recurrence 6% vs 5%; HR 0.81, p=0.67.",
        "3-year distant metastases 18% vs 16%; HR 0.84, p=0.52.",
        "OS 92% in both; HR 1.10 (0.53-2.27), p=0.81.",
    ]),
    "Toxicity: chronic grade 3-4 toxicity 15.4% vs 17.4% at 12 months and 11.8% (10/85) vs 9.9% (8/66) at 36 months. Global health status/QoL back to pretreatment level by 12 months (65.9 points in both); stool incontinence worse at 12 months and never returned to baseline; no between-group differences.",
    "Conclusion: upfront CRT followed by consolidation chemotherapy gave higher pCR without compromising DFS, toxicity or quality of life; the trial was not powered for long-term endpoints.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8603234")], tags=["Randomised phase II"])

# ============================================================== neoadjuvant chemotherapy without RT

PROSPECT = E("PROSPECT (Alliance N1048; USA/Canada/Switzerland; NCT01515787)", "neoadjuvant mFOLFOX6 x6 with selective CRT (only if the primary shrank less than 20% or fewer than 5 cycles were given) vs CRT 50.4 Gy in 28 fractions with fluoropyrimidine, cT2N+, cT3N0 or cT3N+ rectal cancer suitable for sphincter-sparing surgery", [
    "Fuller figures from the primary report of the trial described above. Randomised non-inferiority trial (seamless phase 2-3); 1194 randomised, 1128 started treatment (585 FOLFOX, 543 CRT). Primary endpoint DFS; non-inferiority margin HR 1.29 (about 5 percentage points at 5 years).",
    "Schrag D, Shi Q, Weiser MR, et al. Preoperative treatment of locally advanced rectal cancer. N Engl J Med 2023;389(4):322-334. "
    + PL("Preoperative treatment of locally advanced rectal cancer", "Schrag", 2023, pmid=37272534, doi="10.1056/NEJMoa2303269") + ".",
    ("Outcomes (FOLFOX vs CRT), median follow-up 58 months:", [
        "5-year DFS 80.8% (95% CI 77.9-83.7) vs 78.6% (75.4-81.8); HR 0.92 (90.2% CI 0.74-1.14), p=0.005 for non-inferiority.",
        "5-year OS 89.5% vs 90.2%; HR 1.04 (95% CI 0.74-1.44).",
        "Local recurrence 9 vs 7 patients; 5-year incidence 1.8% vs 1.6%, HR 1.18 (0.44-3.16).",
        "R0 90.4% vs 91.2% (per protocol), 98.9% vs 97.1% among operated patients. pCR 21.9% vs 24.3%.",
        "FOLFOX arm: 53/585 (9.1%) had preoperative CRT and 8 (1.4%) postoperative CRT; 89.6% avoided CRT. Adjuvant chemotherapy 74.9% vs 77.9%.",
    ]),
    "Toxicity: grade 3 or higher AEs during the neoadjuvant period 41.0% vs 22.8%; postoperative grade 3 or higher AEs 25.6% vs 32.6%. Patient-reported outcomes (Basch E, Dueck AC, Mitchell SA, et al. J Clin Oncol 2023): during neoadjuvant treatment diarrhoea was more frequent with CRT (20% vs 6%); with FOLFOX vs CRT appetite loss 22% vs 9%, constipation 27% vs 11%, fatigue 42% vs 20%, nausea 21% vs 7%, neuropathy 19% vs 5%; bowel and sexual function favoured FOLFOX; overall quality of life did not differ.",
    "Conclusion: preoperative FOLFOX with selective CRT was non-inferior to preoperative CRT for DFS.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10775881/"),
         ("ASCO Post July 2023 (PROs)", "https://ascopost.com/articles/2023/07-july/pelvic-radiation-therapy-avoided-for-most-patients-with-intermediate-risk-locally-advanced-rectal-cancer/")],
   tags=["PRO figures from a secondary report"])

CONVERT = E("CONVERT (China, 21 hospitals; NCT02288195)", "neoadjuvant CAPOX x4 (oxaliplatin 130 mg/m2 day 1, capecitabine 1000 mg/m2 twice daily days 1-14, every 3 weeks) vs CRT 50 Gy in 25 fractions to the GTV (45 Gy to the CTV) with capecitabine 825 mg/m2 twice daily, locally advanced rectal cancer within 12 cm of the anal verge with uninvolved mesorectal fascia", [
    "Open-label randomised phase III non-inferiority trial, June 2014 - October 2020; 663 randomised (331 vs 332), modified ITT 589 (300 chemotherapy vs 289 CRT). Primary endpoint 3-year locoregional recurrence-free survival (LRRFS), non-inferiority margin HR 1.6.",
    "Mei WJ, Wang XZ, Li YF, et al. Phase III CONVERT trial comparing CAPOX chemotherapy with chemoradiation in locally advanced rectal cancer with uninvolved mesorectal fascia. Ann Surg 2023;277(4):557-564. "
    + PL("Phase III CONVERT trial comparing CAPOX chemotherapy with chemoradiation in locally advanced rectal cancer with uninvolved mesorectal fascia", "Mei", 2023, pmid=36538627, doi="10.1097/SLA.0000000000005780") + ".",
    "Final results: Mei WJ, Wang XZ, Zhang X, et al. Neoadjuvant chemotherapy with CAPOX versus chemoradiation for locally advanced rectal cancer with uninvolved mesorectal fascia (CONVERT): final results of a phase III trial. J Clin Oncol 2026 (volume, pages and PMID not seen). "
    + PL("Neoadjuvant chemotherapy with CAPOX versus chemoradiation for locally advanced rectal cancer with uninvolved mesorectal fascia (CONVERT): final results of a phase III trial", "Mei", 2026, doi="10.1200/JCO-25-00731") + ".",
    ("Short-term outcomes (chemotherapy vs CRT):", [
        "pCR 11.0% (95% CI 7.8-15.3) vs 13.8% (10.1-18.5), p=0.33; ypStage 0-1 40.8% vs 45.6%, p=0.27; TRG 0-1 23.2% vs 36.8%, p less than 0.001.",
        "R0 99.6% in both; sphincter preservation 94.9% vs 94.3%, p=0.76; perioperative distant metastases 0.7% vs 3.1%, p=0.03; preventive ileostomy 52.2% vs 63.6%, p=0.008.",
    ]),
    ("Final outcomes, median follow-up 48 months:", [
        "3-year LRRFS 96.3% (94.0-98.6) vs 97.4% (95.5-99.3); HR 1.40 (0.53-3.68). The upper confidence bound exceeded the 1.6 margin, so non-inferiority was not confirmed. Locoregional progression or relapse within 3 years: 10 vs 7 patients.",
        "3-year DFS 89.2% vs 87.9%; HR 0.88 (0.54-1.44). 3-year OS 95.0% vs 94.1%; HR 0.86 (0.42-1.76).",
        "Exploratory: tumours less than 5 cm from the anal verge HR 3.60, p=0.063.",
    ]),
    "Toxicity: neoadjuvant grade 3-4 AEs 12.3% vs 8.3%, p=0.11 (Ann Surg; final report 15.3% vs 13.1%, p=0.449); postoperative morbidity within 30 days 18.8% vs 25.7%, p=0.054; anastomotic leak 5.9% vs 6.1%. Long-term AEs persisting at 1 year: grade 2-4 16.0% vs 26.3% (p=0.002), grade 3 or higher 3.0% vs 4.5% (not significant); proctitis 33.6% vs 41.7% (p=0.049).",
    "Conclusion: non-inferiority of neoadjuvant chemotherapy was not confirmed, but local recurrence was very low in both arms, and chemotherapy gave similar DFS and OS with less long-term toxicity.",
], read=[("full text (PMC, Ann Surg)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9994847"),
         ("INCa bulletin 675", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-675-du-23-fevrier-2026/neoadjuvant-chemotherapy-with-capox-versus-chemoradiation-for-locally-advanced-rectal-cancer-with-uninvolved-mesorectal-fascia-convert-final-res"),
         ("OncoDaily", "https://oncodaily.com/oncolibrary/convert-results")],
   tags=["Final results: figures from a secondary report"])

FOWARC = E("FOWARC (China, 15 hospitals; NCT01211210)", "(1) FU+RT: 5 cycles infusional fluorouracil/leucovorin with RT during cycles 2-4, surgery, then 7 cycles fluorouracil vs (2) mFOLFOX6+RT: same schedule with oxaliplatin 85 mg/m2 vs (3) mFOLFOX6 alone, 4-6 cycles before and 6-8 after surgery, RT at physician discretion; stage II-III rectal cancer", [
    "Randomised phase III (1:1:1); 495 patients (165 per arm); RT 46.0-50.4 Gy in 23-25 fractions. Primary endpoint 3-year DFS.",
    "Deng Y, Chi P, Lan P, et al. Neoadjuvant modified FOLFOX6 with or without radiation versus fluorouracil plus radiation for locally advanced rectal cancer: final results of the Chinese FOWARC trial. J Clin Oncol 2019;37(34):3223-3233. "
    + PL("Neoadjuvant modified FOLFOX6 with or without radiation versus fluorouracil plus radiation for locally advanced rectal cancer: final results of the Chinese FOWARC trial", "Deng", 2019, pmid=31557064, doi="10.1200/JCO.18.02309") + ".",
    "Long-term: Zhang J, et al. Long-term outcome of neoadjuvant mFOLFOX6 with or without radiation versus fluorouracil plus radiation for locally advanced rectal cancer: a multicenter, randomized phase III trial. J Clin Oncol 41, 2023 (suppl 16; abstr 3505), ASCO 2023 oral presentation.",
    ("Outcomes (FU+RT vs mFOLFOX6+RT vs mFOLFOX6), median follow-up 45.2 months:", [
        "pCR (earlier report) 14.0% vs 27.5% vs 6.5%.",
        "3-year DFS 72.9% vs 77.2% vs 73.5%, log-rank p=0.709; HR vs FU+RT 0.838 (95% CI 0.547-1.284, p=0.415) for mFOLFOX6+RT and 0.942 (0.626-1.418, p=0.774) for mFOLFOX6.",
        "3-year local recurrence (R0/R1) 8.0% vs 7.0% vs 8.3%, p=0.873. 3-year OS 91.3% vs 89.1% vs 90.7%, p=0.971.",
    ]),
    ("Long-term outcomes (ASCO 2023), median follow-up 9.5 years:", [
        "10-year DFS 55.5% vs 63.0% vs 62.8% (p=0.934); 10-year OS 66.2% vs 73.2% vs 73.0% (p=0.919).",
    ]),
    "Toxicity: not quantified in the text read; anal function worse in irradiated patients (non-representative subgroup).",
    "Conclusion: mFOLFOX6 with or without RT did not significantly improve 3-year DFS over FU+RT, and there was no long-term survival difference between the three arms.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/6881102"),
         ("ASCO abstract", "https://ace.asco.org/content/415130/abstract/227041")],
   tags=["10-year data: Abstract only (congress)"])

# ============================================================== concurrent oxaliplatin

CAO04 = E("CAO/ARO/AIO-04 (German Rectal Cancer Study Group)", "preoperative 5-FU CRT plus adjuvant 5-FU (control) vs preoperative 5-FU plus oxaliplatin CRT plus adjuvant 5-FU/leucovorin/oxaliplatin, locally advanced rectal cancer", [
    "Multicentre open-label randomised phase III; 1265 enrolled, 1236 assessable (613 investigational, 623 control). Primary endpoint 3-year DFS. Doses not re-read.",
    "Rodel C, Graeven U, Fietkau R, et al. Oxaliplatin added to fluorouracil-based preoperative chemoradiotherapy and postoperative chemotherapy of locally advanced rectal cancer (the German CAO/ARO/AIO-04 study): final results of the multicentre, open-label, randomised, phase 3 trial. Lancet Oncol 2015;16(8):979-989. "
    + PL("Oxaliplatin added to fluorouracil-based preoperative chemoradiotherapy and postoperative chemotherapy of locally advanced rectal cancer (the German CAO/ARO/AIO-04 study): final results of the multicentre, open-label, randomised, phase 3 trial", "Rodel", 2015, pmid=26189067, doi="10.1016/S1470-2045(15)00159-X") + ".",
    ("Outcomes (oxaliplatin vs control), median follow-up 50 months (IQR 38-61):", [
        "3-year DFS 75.9% (95% CI 72.4-79.5) vs 71.2% (67.6-74.9); HR 0.79 (0.64-0.98), p=0.03. (Congress report: DFS events 159 vs 198.)",
    ]),
    "Toxicity: preoperative grade 3-4 toxic effects 24% (144/607) vs 20% (128/625); adjuvant grade 3-4 toxic effects 36% in both (158/445 vs 170/470). Congress report: late grade 3-4 toxicity 23% vs 26% (p=0.14); grade 3-4 sensory neuropathy in the oxaliplatin arm 7% during treatment and 3% at 1 year.",
    "Conclusion: adding oxaliplatin to 5-FU-based preoperative CRT and adjuvant chemotherapy, at the doses used, significantly improved DFS compared with the group's earlier 5-FU regimen.",
], read=[("Europe PMC record", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26189067&resultType=core&format=json"),
         ("Ann Oncol 2014 congress abstract", "https://doc.rero.ch/record/295699/files/mdu193.28.pdf")],
   tags=["Abstract only"])

PETACC6 = E("PETACC-6 (EORTC/AIO/international)", "preoperative capecitabine CRT (45-50.4 Gy over 5 weeks) plus 6 cycles adjuvant capecitabine vs the same plus preoperative oxaliplatin and 6 cycles adjuvant CAPOX, rectal adenocarcinoma within 12 cm of the anal verge, T3-4 or N+", [
    "Open-label randomised phase III, November 2008 - September 2011; 1068 eligible (543 control, 525 oxaliplatin). Primary endpoint 3-year DFS (powered for 65% to 72%, HR 0.763).",
    "Schmoll HJ, et al. Preoperative chemoradiotherapy and postoperative chemotherapy with capecitabine +/- oxaliplatin in locally advanced rectal cancer: final results of PETACC-6. J Clin Oncol 2020 (volume and pages not seen). "
    + PL("Preoperative chemoradiotherapy and postoperative chemotherapy with capecitabine +/- oxaliplatin in locally advanced rectal cancer: final results of PETACC-6", "Schmoll", 2020, pmid=33001764, doi="10.1200/JCO.20.01740") + ".",
    ("Outcomes (control vs oxaliplatin), median follow-up 68 months:", [
        "Protocol treatment completed 68% vs 54%.",
        "DFS events 157 vs 156; adjusted HR 1.02 (95% CI 0.82-1.28), p=0.835. 3-year DFS 76.5% vs 75.8%; 7-year DFS 66.1% vs 65.5% (HR 1.02, p=0.861).",
        "5-year OS 83.1% vs 80.1%; 7-year OS 73.5% vs 73.7% (HR 1.19, p=0.205).",
        "Subgroups: German sites (n=737) 5-year DFS 73.4% vs 67.8% (HR 1.27, p=0.092); non-German sites 67.0% vs 75.7% (HR 0.70, p=0.061).",
    ]),
    "Toxicity: grade 3-4 AEs neoadjuvant 14.4% vs 37.3%, adjuvant 23.4% vs 46.6%; GI grade 3-4 neoadjuvant 7.9% vs 21.7%, adjuvant 7.6% vs 22.6%; neuropathy grade 2-4 neoadjuvant 0.2% vs 9.1%, adjuvant 2.9% vs 33.7%.",
    "Conclusion: adding oxaliplatin impaired tolerability and feasibility and did not improve efficacy.",
], read=[("ASCO Post Oct 2020", "https://ascopost.com/articles/2020/10-october/addition-of-oxaliplatin-to-preoperative-capecitabine-based-chemoradiation-and-adjuvant-capecitabine-in-locally-advanced-rectal-cancer/")],
   tags=["Figures from a secondary report"])

R04 = E("NSABP R-04 (NCT00058474)", "2x2 factorial: continuous-infusion 5-FU (225 mg/m2/day) vs capecitabine (825 mg/m2 twice daily), each with or without oxaliplatin (50 mg/m2 weekly x5; added by amendment October 2005), concurrent with preoperative RT 45 Gy plus boost to 50.4 or 55.8 Gy, stage II-III rectal cancer", [
    "Randomised phase III; 1608 randomised, 1595 analysable. Primary endpoint 3-year locoregional control.",
    "Allegra CJ, Yothers G, O'Connell MJ, et al. Neoadjuvant 5-FU or capecitabine plus radiation with or without oxaliplatin in rectal cancer patients: a phase III randomized clinical trial. J Natl Cancer Inst 2015;107(11):djv248. "
    + PL("Neoadjuvant 5-FU or capecitabine plus radiation with or without oxaliplatin in rectal cancer patients: a phase III randomized clinical trial", "Allegra", 2015, pmid=26374429, doi="10.1093/jnci/djv248") + ".",
    ("Outcomes (follow-up not read):", [
        "3-year locoregional events 5-FU vs capecitabine 11.2% vs 11.8%, HR 1.0, p=0.98; oxaliplatin vs none HR 0.94, p=0.70; interaction p=0.46. 3-year local recurrence after R0 resection, oxaliplatin vs none 3.1% vs 5.1%, HR 0.71, p=0.21.",
        "5-year DFS 5-FU 66.4% vs capecitabine 67.7% (HR 0.97, p=0.70); oxaliplatin 69.2% vs none 64.2% (HR 0.91, p=0.34).",
        "5-year OS 5-FU 79.9% vs capecitabine 80.8% (HR 0.94, p=0.61); oxaliplatin 81.3% vs none 79.0% (HR 0.89, p=0.38).",
        "pCR (earlier report) 17.8-20.7% across arms.",
    ]),
    "Toxicity: grade 3-5 diarrhoea (after the amendment) 6.9% without vs 16.5% with oxaliplatin, p less than 0.0001. Deaths on treatment or within 45 days 0.3% (5-FU) vs 1.3-1.6% (capecitabine), not significant.",
    "Conclusion: capecitabine gave outcomes similar to continuous-infusion 5-FU with preoperative RT; oxaliplatin did not improve locoregional events, DFS or OS but added substantial toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4849360")])

ACCORD5 = E("ACCORD 12/0405-PRODIGE 2 5-year (France)", "CAP45 (45 Gy with capecitabine) vs CAPOX50 (50 Gy with capecitabine and oxaliplatin), intermediate-risk (T3-4) rectal cancer", [
    "Long-term report of the randomised phase III trial described above; 598 patients.",
    "Azria D, et al. Late toxicities and clinical outcome at 5 years of the ACCORD 12/0405-PRODIGE 02 trial comparing two neoadjuvant chemoradiotherapy regimens for intermediate-risk rectal cancer. Ann Oncol 2017 (volume, pages and DOI not seen). "
    + PL("Late toxicities and clinical outcome at 5 years of the ACCORD 12/0405-PRODIGE 02 trial comparing two neoadjuvant chemoradiotherapy regimens for intermediate-risk rectal cancer", "Azria", 2017, pmid=28961836) + ".",
    ("Outcomes (CAPOX50 vs CAP45), median follow-up 60.2 months (5-year rates not read):", [
        "DFS HR 1.02 (95% CI 0.76-1.36), p=0.9. OS HR 0.87 (0.66-1.15), p=0.3. Local control HR 0.92 (0.51-1.66), p=0.7.",
    ]),
    "Toxicity: late grade 3 anal incontinence 1.6%; under 1% grade 3 diarrhoea, rectal bleeding, stenosis, grade 3-4 pain, grade 3 urinary incontinence or retention, and skeletal toxicity; erectile dysfunction 63% at 5 years.",
    "Conclusion: CAPOX50 did not improve local control, DFS or OS.",
], read=[("Epistemonikos abstract record", "https://www.epistemonikos.org/en/documents/6dadfc6b37298afabcda97ce2e4e577a61d6092a")],
   tags=["Abstract only"])

DESGUETZ = E("Des Guetz meta-analysis (phase III trials only)", "preoperative CRT with oxaliplatin plus 5-FU or capecitabine vs fluoropyrimidine alone, stage II-III rectal cancer", [
    "Meta-analysis of 7 randomised phase III trials (STAR-01, ACCORD 12/0405, NSABP R-04, CAO/ARO/AIO-04, Jiao/Liaoning, FOWARC, PETACC-6); 5782 patients (2727 oxaliplatin, 3055 control).",
    "Des Guetz G, Landre T, Bollet MA, et al. Is there a benefit of oxaliplatin in combination with neoadjuvant chemoradiotherapy for locally advanced rectal cancer? An updated meta-analysis. Cancers (Basel) 2021;13(23):6035. "
    + PL("Is there a benefit of oxaliplatin in combination with neoadjuvant chemoradiotherapy for locally advanced rectal cancer? An updated meta-analysis", "Des Guetz", 2021, doi="10.3390/cancers13236035") + ".",
    ("Outcomes (oxaliplatin vs control):", [
        "DFS HR 0.90 (95% CI 0.81-0.99), p=0.03, I2=0%.",
        "Overall survival not improved (the OS hazard ratio is partly garbled in the source and is not shown).",
        "pCR 17.9% vs 14.7%; RR 1.21 (1.07-1.37), p=0.002.",
        "Local recurrence (4 trials, 3635 patients) 7.0% vs 8.1%; RR 0.86 (0.68-1.08), p=0.19. Metastatic progression (3 trials, 2040 patients) 18.7% vs 23.6%; RR 0.79 (0.67-0.94), p=0.007.",
        "R0 92.5% vs 91.9%, RR 1.05 (0.66-1.67); permanent stoma RR 1.01 (0.92-1.12); death within 60 days RR 0.83 (0.35-2.00).",
    ]),
    "Toxicity: grade 3-4 overall 30.7% vs 17.7%, RR 1.92 (1.40-2.64), p less than 0.0001 (I2 87%); grade 3-4 diarrhoea 15.1% vs 6.4%, RR 2.41 (1.74-3.32), p less than 0.00001; grade 3-4 haematological 7.3% vs 6.3%, RR 1.16 (0.87-1.57).",
    "Conclusion: adding oxaliplatin improved DFS, metastatic progression and pCR, but not overall survival, and increased toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8657124")], tags=["Meta-analysis"])

# ============================================================== adjuvant chemotherapy after preop (C)RT

ADORE = E("ADORE long-term (Korea; NCT00807911)", "adjuvant FOLFOX vs adjuvant fluorouracil/leucovorin (FL) after fluoropyrimidine-based preoperative CRT and TME, ypStage II (ypT3-4N0) or III (ypTanyN1-2) rectal cancer", [
    "Open-label multicentre randomised phase II; 321 patients (161 FL, 160 FOLFOX), November 2008 - June 2012. Primary endpoint DFS. Primary report: Hong YS, et al. Lancet Oncol 2014 (not read).",
    "Hong YS, Kim SY, Lee JS, et al. Oxaliplatin-based adjuvant chemotherapy for rectal cancer after preoperative chemoradiotherapy (ADORE): long-term results of a randomized controlled trial. J Clin Oncol 2019 (volume and pages not seen). "
    + PL("Oxaliplatin-based adjuvant chemotherapy for rectal cancer after preoperative chemoradiotherapy (ADORE): long-term results of a randomized controlled trial", "Hong", 2019, doi="10.1200/JCO.19.00016") + ".",
    ("Outcomes (FOLFOX vs FL), median follow-up 74.1 months (IQR 56.2-88.0):", [
        "6-year DFS 68.2% vs 56.8%; adjusted HR 0.63 (95% CI 0.43-0.93), p=0.018.",
        "6-year OS 78.1% vs 76.4%; HR 0.73 (0.45-1.19), p=0.21.",
        "DFS subgroups favouring FOLFOX: ypStage III HR 0.59 (0.38-0.92), p=0.019; ypN1b HR 0.35 (0.14-0.83); ypN2 HR 0.47 (0.22-0.99); minimally regressed tumour HR 0.40 (0.19-0.85).",
        "OS subgroups favouring FOLFOX: ypN2 HR 0.42 (0.18-0.96), p=0.04; minimally regressed tumour HR 0.42 (0.19-0.97), p=0.043.",
    ]),
    "Toxicity (any grade, FOLFOX vs FL): neutropenia 69.9% vs 45.6%, thrombocytopenia 26.0% vs 2.0%, fatigue 28.3% vs 17.4%, nausea 53.4% vs 37.6%, sensory neuropathy 70.5% vs 5.4%; grade 3-4 AEs not significantly different.",
    "Conclusion: adjuvant FOLFOX improved DFS in ypStage II-III rectal cancer after preoperative CRT; the OS difference was not significant.",
], read=[("ASCO abstract", "https://ace.asco.org/content/221135/abstract/158736"),
         ("2 Minute Medicine summary", "https://www.2minutemedicine.com/oxaliplatin-based-adjuvant-chemotherapy-for-rectal-cancer-after-preoperative-chemoradiotherapy-adore-long-term-results-of-a-randomized-controlled-trial/")],
   tags=["Randomised phase II", "Figures from a secondary report"])

PROCTOR = E("PROCTOR-SCRIPT (Dutch Colorectal Cancer Group / Sweden; 52 hospitals)", "adjuvant fluoropyrimidine monotherapy vs observation after preoperative 5x5 Gy or CRT (25 x 1.8-2 Gy with 5-FU-based chemotherapy) and TME, stage II-III rectal cancer", [
    "Randomised phase III; 470 enrolled, 437 eligible (221 observation, 216 chemotherapy); closed before the planned accrual.",
    "Breugom AJ, van Gijn W, Muller EW, et al. Adjuvant chemotherapy for rectal cancer patients treated with preoperative (chemo)radiotherapy and total mesorectal excision: a Dutch Colorectal Cancer Group (DCCG) randomized phase III trial. Ann Oncol 2015;26(4):696-701. "
    + PL("Adjuvant chemotherapy for rectal cancer patients treated with preoperative (chemo)radiotherapy and total mesorectal excision: a Dutch Colorectal Cancer Group (DCCG) randomized phase III trial", "Breugom", 2015, doi="10.1093/annonc/mdu560") + ".",
    ("Outcomes (observation vs chemotherapy), median follow-up 5.0 years:", [
        "5-year OS 79.2% vs 80.4%; HR 0.93 (95% CI 0.62-1.39), p=0.73.",
        "DFS HR 0.80 (0.60-1.07), p=0.13.",
        "5-year locoregional recurrence 7.8% in both arms; 5-year distant recurrence 38.5% vs 34.7%, p=0.39.",
    ]),
    "Conclusion: no significant benefit of adjuvant fluoropyrimidine monotherapy for OS, DFS or recurrence; early closure limits the conclusions.",
], read=[("Maastricht University repository", "https://cris.maastrichtuniversity.nl/en/publications/adjuvant-chemotherapy-for-rectal-cancer-patients-treated-with-pre/")],
   tags=["Abstract only", "Closed early"])

CHRONICLE = E("CHRONICLE (UK; ISRCTN59865116)", "adjuvant XELOX (capecitabine plus oxaliplatin, 6 cycles) vs observation after neoadjuvant CRT and resection, locally advanced rectal cancer", [
    "Randomised phase III; planned 390 per arm (3-year DFS 40% to 50.5%, 85% power); only 113 randomised (59 observation, 54 XELOX); closed in 2008 for poor accrual.",
    "Glynne-Jones R, Counsell N, Quirke P, et al. Chronicle: results of a randomised phase III trial in locally advanced rectal cancer after neoadjuvant chemoradiation randomising postoperative adjuvant capecitabine plus oxaliplatin (XELOX) versus control. Ann Oncol 2014;25(7):1356-1362. "
    + PL("Chronicle: results of a randomised phase III trial in locally advanced rectal cancer after neoadjuvant chemoradiation randomising postoperative adjuvant capecitabine plus oxaliplatin (XELOX) versus control", "Glynne-Jones", 2014, doi="10.1093/annonc/mdu147") + ".",
    ("Outcomes (XELOX vs observation), median follow-up 44.8 months:", [
        "Relapse or death 12 (22%) vs 16 (27%).",
        "3-year DFS 78% vs 71%; HR 0.80 (95% CI 0.38-1.69), p=0.56.",
        "3-year OS 89% vs 88%; HR 1.18 (0.43-3.26), p=0.75.",
    ]),
    "Toxicity: 93% started allocated chemotherapy, 48% completed 6 cycles; protocol dose reductions 39%; grade 3-4 toxicity 40%.",
    "Conclusion: the DFS improvement and similar OS were not significant because of small numbers and low power.",
], read=[("Hull repository", "https://hull-repository.worktribe.com/output/1646785")],
   tags=["Abstract only", "Closed early"])

BREUGOM_MA = E("Breugom individual patient data meta-analysis", "adjuvant fluorouracil-based chemotherapy vs observation after preoperative (chemo)RT and TME, stage II-III rectal cancer", [
    "Meta-analysis of individual patient data from 4 randomised phase III trials; 1196 patients.",
    "Breugom AJ, et al. Adjuvant chemotherapy after preoperative (chemo)radiotherapy and surgery for patients with rectal cancer: a systematic review and meta-analysis of individual patient data. Lancet Oncol 2015;16(2) (pages not seen). "
    + PL("Adjuvant chemotherapy after preoperative (chemo)radiotherapy and surgery for patients with rectal cancer: a systematic review and meta-analysis of individual patient data", "Breugom", 2015, pmid=25589192) + ".",
    ("Outcomes (adjuvant chemotherapy vs observation; follow-up not read):", [
        "OS HR 0.97 (95% CI 0.81-1.17), p=0.775. DFS HR 0.91 (0.77-1.07), p=0.230. Distant recurrence HR 0.94 (0.78-1.14), p=0.523.",
        "Tumours 10-15 cm from the anal verge: DFS HR 0.59 (0.40-0.85), p=0.005 (interaction p=0.107); distant recurrence HR 0.61 (0.40-0.94), p=0.025 (interaction p=0.126).",
    ]),
    "Conclusion: fluorouracil-based adjuvant chemotherapy did not improve OS, DFS or distant recurrence overall; the possible benefit for tumours 10-15 cm from the anal verge needs further study.",
], read=[("INCa Nota Bene bulletin 258", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-258/adjuvant-chemotherapy-after-preoperative-chemo-radiotherapy-and-surgery-for-patients-with-rectal-cancer-a-systematic-review-and-meta-analysis-of")],
   tags=["Meta-analysis", "Figures from a secondary report"])

# ============================================================== boxes

BOXES = [
    (P, "after:Preop_Chemo-RT/adjuvant_chemo_vs._Total_Neoadjuvant_Therapy",
     "Total neoadjuvant therapy: newer randomised trials and meta-analyses", "",
     [PRODIGE23, RAPIDO5, RAPIDOQOL, STELLAR5, DOUBLET, UNION, RIESCO, TURRI, WU, ZHANG, KASI]),
    (P, "after:Induction_Chemo_vs_Adjuvant_Chemo",
     "Induction vs consolidation chemotherapy within TNT", "",
     [CAO12]),
    (P, "after:Preop_Chemo-RT_vs_Preop_Chemo_Only",
     "Neoadjuvant chemotherapy without routine RT", "",
     [PROSPECT, CONVERT, FOWARC]),
    (P, "after:Preop_Chemo-RT:_Chemotherapy_Regimen",
     "Oxaliplatin added to preoperative chemoradiotherapy", "",
     [CAO04, PETACC6, R04, ACCORD5, DESGUETZ]),
    (P, "after:Adjuvant_Chemotherapy",
     "Adjuvant chemotherapy after preoperative (chemo)RT", "",
     [ADORE, PROCTOR, CHRONICLE, BREUGOM_MA]),
]

NAMES = {P: [
    "PRODIGE 23 (incl. 7-year)", "RAPIDO 5-year", "RAPIDO QoL/late toxicity", "STELLAR 5-year",
    "Doublet long-course TNT (Wang)", "UNION", "Riesco-Martinez MA", "Turri NMA", "Wu NMA", "Zhang MA", "Kasi MA",
    "CAO/ARO/AIO-12 long-term",
    "PROSPECT", "CONVERT (incl. final)", "FOWARC (incl. 10-year)",
    "CAO/ARO/AIO-04", "PETACC-6", "NSABP R-04", "ACCORD 12 5-year", "Des Guetz MA",
    "ADORE long-term", "PROCTOR-SCRIPT", "CHRONICLE", "Breugom IPD MA",
]}

UNREADABLE = [
    "STAR-01 final DFS/OS report: no full paper or congress report with long-term figures found; only the 2011 pCR report (already cited).",
    "I-CNR-RT (Sainato, Radiother Oncol 2014): repository page held only the aim; no figures read.",
    "ADORE primary report (Hong, Lancet Oncol 2014): page refused; primary 3-year DFS not read (long-term JCO 2019 figures used).",
    "PRODIGE 23 pCR rates: not in the abstract or secondary report read.",
    "RAPIDO quality-of-life scores: only the abstract-level conclusion read.",
    "CAO/ARO/AIO-12 primary report (Fokas, JCO 2019): not fetched; pCR figures taken from the long-term JAMA Oncol paper.",
    "Petrelli TNT meta-analysis (Ann Surg 2020): not fetched.",
    "UNION full paper (Ann Oncol 2024): authors, volume and DOI not seen; figures from a secondary summary only.",
    "STELLAR 5-year JCO 2026 paper: publisher page did not load; figures from a secondary summary; authors and DOI not confirmed.",
]
