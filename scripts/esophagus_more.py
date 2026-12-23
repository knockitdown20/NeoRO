"""Second pass of the Esophagus chapter (23 December 2026): entries and guideline boxes that the
first Thorax pass (gen_thorax_esophagus.py) did not cover. Imported by gen_thorax_esophagus.py.

Every number was read at the source linked in its entry's "Read at" line during the 23 December 2026
research session (notes: /mnt/project-files/neoro-notes/esophagus/esoph_A_neoadjuvant_adjuvant.md,
esoph_B_definitive_advanced.md and esoph_C_guidelines.md).
"""
from neoro_lib import E, G, pm, doi, a

# ============================================================== resectable: refinements of neoadjuvant CRT

RTOG1010 = E("NRG Oncology/RTOG 1010 (USA, 111 institutions; NCT01196390)", "trimodality therapy (carboplatin/paclitaxel with 50.4 Gy, then surgery) with vs without trastuzumab, HER2-overexpressing oesophageal adenocarcinoma", [
    "Open-label randomised phase III; 203 randomised (102 trastuzumab, 101 control), 194 eligible in the modified intention-to-treat analysis. RT 50.4 Gy in 28 fractions (3D-CRT or IMRT) with weekly paclitaxel 50 mg/m2 and carboplatin AUC 2 for 6 weeks; surgery 5-8 weeks after chemoradiotherapy. Trastuzumab weekly during chemoradiotherapy, once before surgery and then every 3 weeks for 13 doses after surgery. Primary endpoint: disease-free survival (DFS).",
    "Safran HP, Winter K, Ilson DH, et al. Trastuzumab with trimodality treatment for oesophageal adenocarcinoma with HER2 overexpression (NRG Oncology/RTOG 1010): a multicentre, randomised, phase 3 trial. Lancet Oncol 2022;23(2):259-269. "
    + doi("10.1016/S1470-2045(21)00718-X") + ", " + pm(35038433) + ".",
    ("Outcomes (trastuzumab vs control), median follow-up 2.8 years (IQR 1.4-5.7):", [
        "Median DFS 19.6 vs 14.2 months; HR 0.99 (95% CI 0.71-1.39), log-rank p=0.97; 3-year DFS 34.3% vs 33.4%.",
        "Median overall survival 38.5 vs 38.9 months; HR 1.04 (0.71-1.50), p=0.85.",
        "pCR 27% (22/82) vs 29% (23/78), p=0.71.",
    ]),
    "Toxicity: grade 3 or higher treatment-related adverse events 69% vs 79%; grade 3-4 cardiac events 5% vs 3%; treatment-related deaths 5% vs 3%.",
    "Conclusion: adding trastuzumab to neoadjuvant chemoradiotherapy for HER2-overexpressing oesophageal adenocarcinoma was not effective; it did not add toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8903071")])

NEODRATEC = E("Neo-DRATEC (single centre, China)", "neoadjuvant chemoradiotherapy 50.4 Gy in 28 fractions vs 41.4 Gy in 23 fractions (weekly paclitaxel/carboplatin) before oesophagectomy, resectable thoracic oesophageal SCC", [
    "Randomised single-centre phase II, February 2018-February 2021; 147 randomised (72 to 50.4 Gy, 75 to 41.4 Gy); 101 resected (46 vs 55). Primary endpoint: 2-year progression-free survival (PFS). The only randomised trial found on the neoadjuvant RT dose.",
    "Yang Y, Jiang Y, Wang C, et al. Randomized study on different radiation doses in neoadjuvant chemoradiation therapy for resectable thoracic esophageal squamous cell carcinoma (Neo-DRATEC trial). Int J Radiat Oncol Biol Phys 2026;125(5):1424-1433. "
    + doi("10.1016/j.ijrobp.2026.02.205") + ", " + pm(41713514) + ".",
    ("Outcomes (50.4 vs 41.4 Gy):", [
        "2-year PFS (intention to treat) 56.7% vs 49.3%; HR 0.72 (95% CI 0.46-1.11), p=0.14. Overall survival similar (figures not read).",
        "pCR 50.0% (23/46) vs 32.7% (18/55), p=0.078; major pathological response 73.9% vs 52.7%, p=0.029.",
    ]),
    "Toxicity: grade 2 or higher oesophagitis more frequent with 50.4 Gy; postoperative complications comparable.",
    "Conclusion: escalating the neoadjuvant dose from 41.4 to 50.4 Gy did not improve PFS or overall survival; it gave more major pathological responses and more oesophagitis.",
], read=[("abstract (ScienceDirect)", "https://www.sciencedirect.com/science/article/abs/pii/S0360301626003901")],
   tags=["Randomised phase II", "Abstract only"])

CALGB80803 = E("CALGB 80803 (Alliance, USA)", "PET response-adapted induction chemotherapy (FOLFOX vs carboplatin/paclitaxel) before chemoradiotherapy 50.4 Gy and surgery, oesophageal or junctional adenocarcinoma", [
    "Randomised phase II; 225 randomised to induction FOLFOX (111) or carboplatin/paclitaxel (114). PET non-responders (SUVmax fall under 35%) switched to the other regimen during chemoradiotherapy; responders continued the same regimen. RT 50.4 Gy in 28 fractions. Primary endpoint: pCR in PET non-responders after switching.",
    "Goodman KA, et al. Randomized Phase II Study of PET Response-Adapted Combined Modality Therapy for Esophageal Cancer: Mature Results of the CALGB 80803 (Alliance) Trial. J Clin Oncol 2021. " + doi("10.1200/JCO.20.03611") + ", " + pm(34077237) + " (volume and pages not read).",
    ("Outcomes, median follow-up 5.2 years:", [
        "pCR in non-responders who switched: 18.0% (FOLFOX to carboplatin/paclitaxel; 95% CI 7.5-33.5) and 20% (carboplatin/paclitaxel to FOLFOX; 10-33.7). pCR in responders: 40.3% (FOLFOX) and 14.1% (carboplatin/paclitaxel).",
        "Median overall survival 48.8 months in PET responders and 27.4 months in non-responders; 5-year overall survival 53.0% in FOLFOX responders who continued FOLFOX.",
    ]),
    "Conclusion: early PET response assessment to individualise chemotherapy improved pCR in PET non-responders.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2021/06-june/pet-response-adapted-chemoradiotherapy-for-esophageal-and-esophagogastric-junction-adenocarcinoma/"),
         ("commentary, Strahlenther Onkol (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8863770/")],
   tags=["Randomised phase II", "Figures from a secondary report"])

PROTECT = E("PROTECT (France; NCT02359968)", "neoadjuvant chemoradiotherapy 41.4 Gy with carboplatin/paclitaxel vs with FOLFOX, then surgery, stage II-III oesophageal or Siewert I-II junctional cancer", [
    "Randomised phase II; 104 recruited, 100 treated (50 per arm). RT 41.4 Gy in 23 fractions; surgery 4-8 weeks later. Co-primary endpoints included R0 resection and severe postoperative morbidity.",
    "Congress reports only: ASCO 2022, J Clin Oncol 40(16 suppl), abstract 4015; Adenis A, Piessen G, Le Sourd S, et al. ASCO GI 2023, J Clin Oncol 41(4 suppl), abstract 370.",
    ("Outcomes (carboplatin/paclitaxel vs FOLFOX), median follow-up 54 months:", [
        "R0 92.0% (46/50) vs 87.5% (42/48).",
        "Median DFS 20 vs 12.3 months, HR (FOLFOX vs carboplatin/paclitaxel) 0.84 (95% CI 0.52-1.35), p=0.48; median overall survival 45.8 vs 31.7 months, HR 0.79 (0.47-1.32), p=0.36.",
    ]),
    "Toxicity: grade 3-4 toxicity of chemoradiotherapy 28% in each arm; Clavien-Dindo grade 3 or higher complications within 30 days 43.8% vs 30.2%; oesophageal fistula 17% vs 5% (2023 abstract). The 2022 abstract reported five deaths from adverse events and the 2023 abstract none during chemoradiotherapy or after surgery; the difference is not explained in the abstracts.",
    "Conclusion: both regimens gave high R0 rates; carboplatin/paclitaxel was associated with more severe postoperative morbidity, mainly fistula; no significant survival difference (the trial was not designed for that).",
], read=[("ASCO 2022 abstract 4015", "https://ace.asco.org/content/367574/abstract/208024"), ("ASCO GI 2023 abstract 370", "https://ace.asco.org/content/392316/abstract/216159")],
   tags=["Randomised phase II", "Congress report only"])

NEORES2 = E("NeoRes II (Sweden, Norway, Germany; 10 centres)", "standard (4-6 weeks) vs prolonged (10-12 weeks) interval from neoadjuvant chemoradiotherapy to oesophagectomy", [
    "Randomised multicentre trial, February 2015-March 2019; 249 randomised (125 standard, 124 prolonged). Primary endpoint: complete histological response of the primary tumour in adenocarcinoma.",
    "Oncological outcomes of standard versus prolonged time to surgery after neoadjuvant chemoradiotherapy for oesophageal cancer in the multicentre randomised controlled NeoRes II trial. Ann Oncol 2023. " + pm(37657554) + " (authors and pages not read).",
    ("Outcomes (standard vs prolonged):", [
        "Complete histological response (adenocarcinoma) 21% vs 26%, p=0.429.",
        "Overall survival HR (prolonged vs standard) 1.35 (95% CI 0.94-1.95), p=0.107; first-quartile survival 26.5 vs 14.2 months, p=0.003.",
    ]),
    "Conclusion: prolonging the interval did not improve histological response and showed a trend towards worse survival; the authors caution against routinely delaying surgery beyond 6 weeks.",
], read=[("abstract summary (INCa Nota Bene)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-575/oncological-outcomes-of-standard-versus-prolonged-time-to-surgery-after-neoadjuvant-chemoradiotherapy-for-oesophageal-cancer-in-the-multicentre-ran")],
   tags=["Figures from a secondary report"])

# ============================================================== resectable: chemo vs CRT meta-analyses

RONELL = E("IPD network meta-analysis, junctional adenocarcinoma (Ronellenfitsch 2024)", "preoperative chemoradiotherapy vs pre- or perioperative chemotherapy vs surgery alone, adenocarcinoma of the oesophagogastric junction", [
    "Individual patient data network meta-analysis (Bayesian): 17 RCTs, 2549 patients with junctional adenocarcinoma; IPD from 14 trials. ESOPEC and Neo-AEGIS are not included.",
    "Ronellenfitsch U, Friedrichs J, Barbier E, et al. Preoperative chemoradiotherapy vs chemotherapy for adenocarcinoma of the esophagogastric junction: a network meta-analysis. JAMA Netw Open 2024;7(8):e2425581. "
    + doi("10.1001/jamanetworkopen.2024.25581") + ", " + pm(39093560) + ".",
    ("Outcomes (HR, 95% credible interval):", [
        "Overall survival: chemoradiotherapy vs surgery 0.75 (0.62-0.90); chemotherapy vs surgery 0.78 (0.64-0.91); chemoradiotherapy vs chemotherapy 1.04 (0.83-1.28).",
        "DFS: chemoradiotherapy vs chemotherapy 0.99 (0.77-1.26).",
        "R0 resection: chemotherapy vs chemoradiotherapy OR 0.41 (0.16-0.80). Postoperative mortality: chemoradiotherapy vs surgery OR 2.50 (0.66-10.56), not significant.",
    ]),
    "Conclusion: both preoperative chemoradiotherapy and chemotherapy were associated with longer survival than surgery alone, without relevant differences between them.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11297377/")], tags=["Meta-analysis"])

FLEMING = E("Histology-stratified meta-analysis (Fleming 2026)", "neoadjuvant chemoradiotherapy vs neoadjuvant chemotherapy, by histology", [
    "Meta-analysis of 9 RCTs (2009-2024), 2174 patients (1125 adenocarcinoma, 1049 SCC). Whether ESOPEC is included was not read.",
    "Fleming AM, Sheridan B, Doño A, et al. Neoadjuvant chemoradiation versus chemotherapy for esophageal cancer: a histology-stratified update meta-analysis of randomized controlled trials. Ann Surg Oncol 2026;33(5):4301-4312. "
    + doi("10.1245/s10434-026-19175-2") + ", " + pm(41665785) + ".",
    ("Outcomes (chemoradiotherapy vs chemotherapy, odds ratios):", [
        "SCC: 3-year overall survival OR 1.51 (95% CI 1.16-1.96), p=0.002; local recurrence OR 0.58 (0.40-0.86); pCR OR 8.78 (3.27-23.57).",
        "Adenocarcinoma: 3-year overall survival OR 0.81 (0.60-1.10), p=0.18; local recurrence OR 1.04 (0.70-1.53); R0 OR 2.94 (1.51-5.74).",
        "Interaction by histology: overall survival p=0.002; local recurrence p=0.04.",
    ]),
    "Conclusion: neoadjuvant radiation appears to improve long-term outcomes in SCC but not in adenocarcinoma.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/41665785/")], tags=["Meta-analysis", "Abstract only"])

LIANG = E("Meta-analysis of 7 RCTs (Liang 2024)", "neoadjuvant chemoradiotherapy vs neoadjuvant chemotherapy, locally advanced oesophageal cancer", [
    "Meta-analysis of 7 RCTs, 1372 patients (including POET, NeoRes, JCOG1109 and CMISG1701; not ESOPEC or Neo-AEGIS).",
    "Liang Z, Chen T, Li W, et al. Efficacy and safety of neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy in locally advanced esophageal cancer: an updated meta-analysis. Medicine (Baltimore) 2024;103(3):e36785. "
    + doi("10.1097/MD.0000000000036785") + ", " + pm(38241577) + ".",
    ("Outcomes (chemoradiotherapy vs chemotherapy):", [
        "Overall survival HR 0.80 (95% CI 0.68-0.94), p=0.008; SCC 0.80 (0.68-0.98); adenocarcinoma 0.80 (0.63-1.08).",
        "PFS HR 0.78 (0.66-0.93); pCR OR 13.00 (7.82-21.61).",
        "Postoperative mortality OR 2.31 (1.26-4.25) and grade 3 or higher adverse events OR 2.21 (1.36-3.58), both higher with chemoradiotherapy.",
    ]),
    "Conclusion: chemoradiotherapy gave better tumour regression and survival but more postoperative deaths and severe adverse events; SCC more likely than adenocarcinoma to benefit.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10798774/")], tags=["Meta-analysis"])

# ============================================================== resectable: neoadjuvant immunotherapy (SCC)

ESCORTNEO = E("ESCORT-NEO / NCCES01 (China, 24 centres)", "neoadjuvant chemotherapy with or without camrelizumab before oesophagectomy, resectable oesophageal SCC (no RT arm)", [
    "Open-label randomised phase III (1:1:1); 391 patients: camrelizumab with nab-paclitaxel/cisplatin (132), camrelizumab with paclitaxel/cisplatin (130), paclitaxel/cisplatin (129); 2 cycles, then adjuvant camrelizumab in the immunotherapy arms. Primary endpoints: pCR and event-free survival (EFS; not yet mature). Listed because it is the main phase III of neoadjuvant chemo-immunotherapy in SCC, the comparator for future trials against chemoradiotherapy.",
    "Qin J, Xue L, Hao A, et al. Neoadjuvant chemotherapy with or without camrelizumab in resectable esophageal squamous cell carcinoma: the randomized phase 3 ESCORT-NEO/NCCES01 trial. Nat Med 2024;30(9):2549-2557. "
    + doi("10.1038/s41591-024-03064-w") + ", " + pm(38956195) + ".",
    ("Outcomes, median follow-up 8.2 months:", [
        "pCR 28.0% vs 15.4% vs 4.7%: camrelizumab/nab-paclitaxel vs chemotherapy OR 8.11 (95% CI 3.28-20.06), p<0.0001; camrelizumab/paclitaxel vs chemotherapy OR 3.81 (1.48-9.80), p=0.0034.",
        "Major pathological response 59.1%, 36.2%, 20.9%. EFS and overall survival not mature.",
    ]),
    "Toxicity: grade 3 or higher treatment-related adverse events 34.1%, 29.2%, 28.8%; 30-day postoperative mortality 0.9%, 1.7%, 1.0%.",
    "Conclusion: camrelizumab plus chemotherapy significantly increased pCR; EFS follow-up continues.",
], read=[("article (Nature Medicine)", "https://link.springer.com/article/10.1038/s41591-024-03064-w"), ("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11405280")],
   tags=["Early results only"])

REVO = E("REVO (China, multicentre; NCT05007145)", "neoadjuvant camrelizumab with chemotherapy vs neoadjuvant chemoradiotherapy, then oesophagectomy, resectable oesophageal SCC", [
    "Open-label randomised phase II non-inferiority trial; 104 patients. Chemo-immunotherapy: camrelizumab, nab-paclitaxel and cisplatin every 3 weeks for 2-4 cycles. Chemoradiotherapy: nab-paclitaxel and cisplatin with 36-40 Gy in 20 fractions (from the 2023 interim abstract). Primary endpoint: pCR.",
    "Wang P, Chen Y, Wang F, et al. Camrelizumab plus chemotherapy versus chemoradiotherapy as neoadjuvant therapy for resectable esophageal squamous cell carcinoma: phase 2 randomized trial (REVO). Nat Commun 2025;16. " + doi("10.1038/s41467-025-64660-z") + ", " + pm(41184224) + ".",
    ("Outcomes (chemo-immunotherapy vs chemoradiotherapy):", [
        "pCR 32.7% vs 34.6%; rate ratio 0.94 (90% CI 0.6-1.49), meeting the non-inferiority criterion.",
        "Major pathological response 42.3% vs 57.7%; R0 100% in both; 1-year DFS 89.1% vs 78.2%; 1-year overall survival 100% vs 92.3%.",
    ]),
    "Toxicity: grade 3 or higher treatment-related adverse events 19.2% vs 33.3%; surgical complications 31.1% vs 35.9%.",
    "Conclusion: chemo-immunotherapy was non-inferior to chemoradiotherapy for pCR with fewer adverse events; survival not mature.",
], read=[("abstract (IDEAS/RePEc)", "https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-64660-z.html"),
         ("ESMO 2023 abstract 1522P", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2023/camrelizumab-plus-chemotherapy-versus-concurrent-chemoradiotherapy-as-neoadjuvant-therapy-for-resectable-thoracic-oesophageal-squamous-cell-cancer")],
   tags=["Randomised phase II", "Early results only"])

SCIENCE = E("SCIENCE (China, multicentre; NCT05244798)", "neoadjuvant sintilimab with chemotherapy vs sintilimab with chemoradiotherapy vs chemoradiotherapy alone, resectable locally advanced oesophageal SCC", [
    "Randomised (1:1:1) phase III; 146 patients (46, 45, 55). Chemotherapy nab-paclitaxel and carboplatin for 2 cycles; RT 41.4 Gy (fractionation not reported). Co-primary endpoints: pCR and EFS.",
    "Leng X, He W, Lyu J, et al. ASCO Gastrointestinal Cancers Symposium 2025, abstract LBA329 (J Clin Oncol 2025;43(4 suppl)).",
    ("Interim outcomes:", [
        "pCR 60% (95% CI 44.3-74.3) with sintilimab and chemoradiotherapy, 47.3% (33.7-61.2) with chemoradiotherapy alone and 13% (4.9-26.3) with sintilimab and chemotherapy; R0 100% in all arms. EFS not mature.",
    ]),
    "Toxicity: grade 3 or higher lymphopenia 0%, 30.9% and 11.1% (sintilimab-chemotherapy, chemoradiotherapy, sintilimab-chemoradiotherapy); no perioperative deaths.",
    "Conclusion (investigators): adding sintilimab to neoadjuvant chemoradiotherapy increased pCR without clearly compromising surgical safety; mature EFS is awaited.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2025/03-march/neoadjuvant-chemoradiotherapy-plus-immunotherapy-in-esophageal-squamous-cell-carcinoma/"),
         ("trial report (OncLive)", "https://www.onclive.com/view/neoadjuvant-sintilimab-plus-chemoradiotherapy-improves-pcr-rate-in-resectable-locally-advanced-escc")],
   tags=["Congress report only", "Early results only"])

# ============================================================== resectable: adjuvant RT after upfront surgery (SCC)

NI2021 = E("Ni 2021 (China)", "surgery alone vs postoperative RT (54 Gy) vs postoperative chemoradiotherapy (50.4 Gy with paclitaxel and a platinum), stage IIB-III oesophageal SCC after upfront oesophagectomy", [
    "Randomised phase III, three arms, October 2014-December 2019; 172 randomised (54, 54, 64). Primary endpoint: DFS. Closed before the planned sample size because of slow accrual.",
    "Ni W, Yu S, Xiao Z, et al. Postoperative adjuvant therapy versus surgery alone for stage IIB-III esophageal squamous cell carcinoma: a phase III randomized controlled trial. Oncologist 2021;26(12):e2151-e2160. "
    + doi("10.1002/onco.13914") + ", " + pm(34309117) + ".",
    ("Outcomes, median follow-up 56.4 months:", [
        "3-year DFS 36.7% (surgery alone), 50.0% (RT), 57.3% (chemoradiotherapy), p=0.048; 3-year overall survival 48.0%, 60.8%, 66.5%, p=0.048.",
        "Surgery alone vs adjuvant RT or chemoradiotherapy (multivariable): overall survival HR 1.855 (95% CI 1.168-2.946); DFS HR 1.749 (1.146-2.669).",
    ]),
    "Toxicity: grade 3-4 leukopenia 45.3% with chemoradiotherapy vs 3.7% with RT; one death from radiation pneumonitis with chemoradiotherapy.",
    "Conclusion: postoperative RT or chemoradiotherapy, especially chemoradiotherapy, may improve DFS and overall survival in stage IIB-III SCC.",
], read=[("full text (The Oncologist)", "https://academic.oup.com/oncolo/article/26/12/e2151/6511645")], tags=["Closed early"])

CHEN2026 = E("Chen 2026 (China, 3 centres; NCT04009265)", "surgery alone vs postoperative chemotherapy vs postoperative chemoradiotherapy (50.4 Gy with docetaxel/cisplatin), pN1-2 thoracic oesophageal SCC after upfront oesophagectomy", [
    "Open-label randomised trial (1:1:1; phase not stated); 145 randomised (50, 48, 47) of 819 planned. Primary endpoint: overall survival.",
    "Chen M, Huang Y, Chen C, Zhang S, et al. A randomized trial of postoperative chemoradiotherapy for node positive esophageal squamous cell carcinoma. iScience 2026;29(12):118299. "
    + doi("10.1016/j.isci.2026.118299") + ", " + pm(43140804) + ".",
    ("Outcomes, median follow-up 55 months:", [
        "5-year overall survival 56.2% (chemoradiotherapy), 43.4% (chemotherapy), 25.0% (surgery alone), p=0.010; chemoradiotherapy vs surgery alone HR 0.46 (95% CI 0.23-0.90), p=0.024 (multivariable).",
        "5-year DFS 55.3%, 44.1%, 27.4%; HR 0.47 (0.25-0.91). 5-year locoregional recurrence 13.3% vs 40.8% (chemoradiotherapy vs surgery alone), p=0.004.",
    ]),
    "Toxicity: grade 3 or higher adverse events 44.7% (chemoradiotherapy) vs 39.6% (chemotherapy); no treatment-related deaths.",
    "Conclusion: postoperative chemoradiotherapy may improve survival and locoregional control after upfront surgery for pN1-2 SCC; larger trials are needed (the authors note reduced power).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13834249")], tags=["Closed early: 145 of 819 patients"])

ZTOG1401 = E("ZTOG-1401 (China, 9 centres)", "postoperative chemoradiotherapy (50.4 Gy with paclitaxel/carboplatin) vs postoperative RT alone (50.4 Gy), node-positive thoracic oesophageal SCC", [
    "Randomised multicentre trial; 113 randomised with unequal arms (39 chemoradiotherapy, 74 RT). Primary endpoint: overall survival.",
    "Wang J, Shen W, Sun X, Wang D, Jiang Y, Mao W. Effectiveness of postoperative adjuvant radiochemotherapy versus radiotherapy in thoracic esophageal squamous cell carcinoma with lymph node metastasis: a multicenter randomized study. Cancer Biol Med 2025;22(12):1553-1557. "
    + doi("10.20892/j.issn.2095-3941.2025.0479") + ", " + pm(41432423) + ".",
    ("Outcomes, median follow-up 36.0 months:", [
        "3-year overall survival 57.6% vs 60.4%, p=0.93; 3-year DFS 45.5% vs 53.9%, p=0.69 (no hazard ratios reported).",
    ]),
    "Toxicity: not reported.",
    "Conclusion: no significant difference in overall survival or DFS between postoperative chemoradiotherapy and RT alone.",
], read=[("article (Cancer Biol Med)", "https://www.cancerbiomed.org/content/22/12/1553")], tags=["Small trial"])

# ============================================================== organ preservation

SANO5 = E("SANO 5-year results and cost-effectiveness (Netherlands)", "active surveillance vs standard oesophagectomy after clinical complete response to neoadjuvant CROSS chemoradiotherapy", [
    "Longer follow-up of the stepped-wedge cluster-randomised phase III trial described above (309 with clinical complete response: 198 surveillance, 111 surgery); median follow-up 76 months.",
    "Gangaram-Panday SSG, et al. ESMO Congress 2026, abstract LBA78. Cost-effectiveness: Gangaram Panday SSG, van Klaveren D, Lagarde SM, et al. JAMA Netw Open 2026;9(7):e2624615, "
    + doi("10.1001/jamanetworkopen.2026.24615") + ".",
    ("Outcomes (surveillance vs surgery):", [
        "5-year overall survival about 50% vs 54%; HR 1.17 (95% CI 0.77-1.77), p=0.46. DFS HR 1.39 (0.94-2.06), p=0.10.",
        "5-year distant dissemination 46% vs 29%; subdistribution HR 2.04 (1.25-3.34).",
        "43% (85/198) of patients under surveillance avoided oesophagectomy; 51% developed locoregional regrowth. Complications and 30- and 90-day mortality were similar after postponed and standard surgery.",
        "Over 5 years: QALYs 2.99 vs 2.88; costs EUR 36,733 vs 45,106; surveillance cost-effective in 97% of bootstrap replications.",
    ]),
    "Conclusion (investigators): active surveillance can be offered to selected patients with clinical complete response, with more distant dissemination as the trade-off; it was cost-effective over 5 years.",
], read=[("congress report (OncLive)", "https://www.onclive.com/view/long-term-sano-data-reinforce-active-surveillance-as-an-option-in-esophageal-cancer"),
         ("congress report (OncoDaily)", "https://oncodaily.com/oncolibrary/radiotherapy/sano-trial"),
         ("cost-effectiveness article (JAMA Netw Open)", "https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2852121")],
   tags=["Congress report only (5-year data)"])

# ============================================================== definitive CRT: chemotherapy partner

PRODIGE5 = E("PRODIGE 5 / ACCORD 17 (France, 24 centres; NCT00861094)", "definitive chemoradiotherapy 50 Gy in 25 fractions with FOLFOX vs with fluorouracil/cisplatin", [
    "Open-label randomised phase II/III, October 2004-August 2011; 267 randomised (134 FOLFOX, 133 fluorouracil/cisplatin). Primary endpoint: PFS.",
    "Conroy T, Galais MP, Raoul JL, et al. Definitive chemoradiotherapy with FOLFOX versus fluorouracil and cisplatin in patients with oesophageal cancer (PRODIGE5/ACCORD17): final results of a randomised, phase 2/3 trial. Lancet Oncol 2014;15(3):305-314. "
    + doi("10.1016/S1470-2045(14)70028-2") + ", " + pm(24556041) + ".",
    ("Outcomes, median follow-up 25.3 months:", [
        "Median PFS 9.7 vs 9.4 months; HR 0.93 (95% CI 0.70-1.24), p=0.64.",
    ]),
    "Toxicity: toxic deaths 1 vs 6 (p=0.066); paraesthesia 47% vs 2% and sensory neuropathy 18% vs 1% with FOLFOX; creatinine rise 12% vs 3% and mucositis 32% vs 27% with fluorouracil/cisplatin.",
    "Conclusion: FOLFOX did not improve PFS, but might be a more convenient option for patients not suitable for surgery.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/24556041"), ("abstract (EM-Consulte)", "https://www.em-consulte.com/article/874571/definitive-chemoradiotherapy-with-folfox-versus-fl")],
   tags=["Abstract only"])

ESOSH1 = E("ESO-Shanghai 1 (China, multicentre; NCT01591135)", "definitive chemoradiotherapy 61.2 Gy with paclitaxel/fluorouracil vs cisplatin/fluorouracil, locally advanced oesophageal SCC", [
    "Open-label randomised phase III; 436 randomised (217 vs 219). Involved-field IMRT 61.2 Gy in 34 fractions, with concurrent and 2 cycles of consolidation chemotherapy. Primary endpoint: 3-year overall survival.",
    "Chen Y, Ye J, Zhu Z, et al. Comparing paclitaxel plus fluorouracil versus cisplatin plus fluorouracil in chemoradiotherapy for locally advanced esophageal squamous cell cancer: a randomized, multicenter, phase III clinical trial. J Clin Oncol 2019;37(20):1695-1703. "
    + doi("10.1200/JCO.18.02122") + ", " + pm(30920880) + ".",
    ("Outcomes (paclitaxel vs cisplatin regimen), median follow-up 48.7 months:", [
        "3-year overall survival 55.4% vs 51.8%; HR 0.905 (95% CI 0.698-1.172), p=0.448; 5-year 44.3% vs 40.8%.",
        "3-year PFS 43.7% vs 45.5%; HR 0.973 (0.762-1.243), p=0.828.",
    ]),
    "Toxicity: any acute grade 3 or higher 48.8% vs 51.6%; more leukopenia (31.3% vs 18.3%) and radiation pneumonitis (8.8% vs 2.7%) with paclitaxel; more thrombocytopenia, nausea, vomiting and fatigue with cisplatin.",
    "Conclusion: paclitaxel/fluorouracil did not prolong overall survival; cisplatin/fluorouracil remains the standard regimen.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6638596")])

ESOSH2 = E("ESO-Shanghai 2 (China, multicentre; NCT02459457)", "three paclitaxel-based definitive chemoradiotherapy regimens (61.2 Gy): with fluorouracil vs cisplatin vs carboplatin, locally advanced oesophageal SCC", [
    "Open-label randomised phase III, three arms; 321 randomised (107 per arm). IMRT 61.2 Gy in 34 fractions. Primary endpoint: overall survival.",
    "Ai D, Ye J, Wei S, et al. Comparison of 3 paclitaxel-based chemoradiotherapy regimens for patients with locally advanced esophageal squamous cell cancer: a randomized clinical trial. JAMA Netw Open 2022;5(2):e220120. "
    + doi("10.1001/jamanetworkopen.2022.0120") + ", " + pm(35188552) + ".",
    ("Outcomes, median follow-up 46.0 months:", [
        "3-year overall survival 57.2% (fluorouracil), 60.1% (cisplatin), 56.5% (carboplatin); HR fluorouracil vs cisplatin 1.06 (95% CI 0.71-1.60), vs carboplatin 0.94 (0.63-1.40).",
    ]),
    "Toxicity: grade 3 or higher neutropenia 17.8% (fluorouracil), 60.8% (cisplatin), 34.6% (carboplatin).",
    "Conclusion: no regimen was superior; weekly fluorouracil or carboplatin regimens were less toxic than monthly cisplatin.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8861838")])

ZHU2024 = E("Zhu 2024 (China, single centre)", "definitive IMRT 50.4 Gy with cisplatin/fluorouracil vs cisplatin/paclitaxel, oesophageal SCC", [
    "Single-centre trial described as randomised phase III; 120 randomised, 113 in the survival analysis. Primary endpoint: PFS. Consolidation chemotherapy was not randomised.",
    "Zhu Q, Zhang C, Li Z, et al. The significance of consolidation chemotherapy after concurrent chemoradiotherapy in esophageal squamous cell carcinoma: a randomized controlled phase III clinical trial. Thorac Cancer 2024. " + doi("10.1111/1759-7714.15424") + ", " + pm(39199003) + ".",
    ("Outcomes, median follow-up 62.6 months:", [
        "Median PFS 28.6 vs 30.3 months, p=0.623; median overall survival 31.0 vs 50.3 months, p=0.263 (no hazard ratios reported).",
    ]),
    "Toxicity: grade 3 or higher leukopenia 25.5% vs 49.2%, p=0.012; no treatment-related deaths.",
    "Conclusion: the two regimens gave similar PFS and overall survival.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11444924/")], tags=["Small trial"])

JCOG0303 = E("JCOG0303 (Japan)", "definitive RT 60 Gy with standard-dose vs low-dose daily cisplatin/fluorouracil, unresectable (T4 or M1 lymph node) oesophageal SCC", [
    "Randomised phase II/III; stopped for futility after the phase II part; 142 randomised (71 per arm). RT 60 Gy in 30 fractions. Primary endpoint: overall survival.",
    "Shinoda M, Ando N, Kato K, et al. Randomized study of low-dose versus standard-dose chemoradiotherapy for unresectable esophageal squamous cell carcinoma (JCOG0303). Cancer Sci 2015;106(4):407-412. "
    + doi("10.1111/cas.12622") + ", " + pm(25640628) + ".",
    ("Outcomes (standard vs low dose):", [
        "Median overall survival 13.1 vs 14.4 months; 3-year overall survival 25.9% vs 25.7%; HR 0.94 (95% CI 0.64-1.37).",
    ]),
    "Toxicity: grade 3 or higher neutropenia 19% vs 7%; oesophagitis or dysphagia 23% vs 29%; fistula 9% vs 7%.",
    "Conclusion: low-dose cisplatin/fluorouracil had no survival or toxicity advantage; standard-dose chemoradiotherapy remains standard for unresectable locally advanced SCC.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4409884")], tags=["Randomised phase II", "Closed early"])

LIU_IND = E("Liu 2021 (Sun Yat-sen University; NCT02403531)", "induction docetaxel/cisplatin then definitive chemoradiotherapy (60 Gy) vs chemoradiotherapy alone, oesophageal SCC", [
    "Single-institution randomised phase II; 110 randomised (55 per arm). Primary endpoint: response 3 months after chemoradiotherapy.",
    "Liu S, Luo L, Zhao L, et al. Induction chemotherapy followed by definitive chemoradiotherapy versus chemoradiotherapy alone in esophageal squamous cell carcinoma: a randomized phase II trial. Nat Commun 2021;12:4014. "
    + doi("10.1038/s41467-021-24288-1") + ", " + pm(34188053) + ".",
    ("Outcomes, median follow-up 24.8 months:", [
        "Overall response 74.5% vs 61.8%, p=0.152.",
        "3-year overall survival 41.8% vs 38.1%; HR 0.88 (95% CI 0.54-1.41); 3-year PFS 30.6% vs 29.8%; HR 0.94 (0.60-1.46).",
    ]),
    "Toxicity: grade 3-5 adverse events 38.2% vs 34.5%.",
    "Conclusion: induction chemotherapy did not improve response or survival in unselected SCC.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8242031")], tags=["Randomised phase II"])

# ============================================================== definitive CRT: older patients

JECROG = E("3JECROG P-01 (China, multicentre; NCT02979691)", "simultaneous integrated boost RT (59.9 Gy / 50.4 Gy in 28 fractions) with concurrent and consolidation S-1 vs the same RT alone, patients 70 years or older with inoperable oesophageal SCC", [
    "Multicentre randomised trial (registered as phase II/III), March 2017-April 2020; 330 randomised (184 S-1, 146 RT alone). Primary endpoint: overall survival.",
    "Wang X, Han W, Zhang W, et al. Effectiveness of S-1-based chemoradiotherapy in patients 70 years and older with esophageal squamous cell carcinoma: a randomized clinical trial. JAMA Netw Open 2023;6(5):e2312625. "
    + doi("10.1001/jamanetworkopen.2023.12625") + ", " + pm(37195667) + ".",
    ("Outcomes (S-1 chemoradiotherapy vs RT alone), median follow-up 42.9 and 44.4 months in survivors:", [
        "Median overall survival 28.1 vs 20.1 months; HR 0.73 (95% CI 0.56-0.96), p=0.02; 3-year overall survival 46.2% vs 33.9%.",
        "Median PFS 19.5 vs 11.1 months; HR 0.76 (0.58-0.98), p=0.04.",
    ]),
    "Toxicity: no significant difference in grade 3 or higher treatment-related adverse events; grade 3-4 oesophagitis 11.9% vs 5.6%; 5 treatment-related deaths in each arm.",
    "Conclusion: RT with oral S-1 improved survival without additional toxicity and should be considered for patients 70 years or older with inoperable SCC.",
], read=[("article (JAMA Netw Open)", "https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2805008"),
         ("trial report (ASCO Post)", "https://ascopost.com/articles/2023/06-june/s-1-chemoradiotherapy-for-older-patients-with-inoperable-esophageal-squamous-cell-carcinoma/")])

# ============================================================== definitive CRT: dose

CONCORDE = E("CONCORDE / PRODIGE 26 (France; NCT01348217)", "definitive chemoradiotherapy (FOLFOX) 50 Gy vs 66 Gy", [
    "Randomised phase II/III; 196 enrolled. Both arms 40 Gy in 20 fractions to the elective volume, then a boost of 10 Gy in 5 fractions (50 Gy) or 26 Gy in 13 fractions (66 Gy) to the tumour and involved nodes. IMRT in about 70%. Primary endpoint: locoregional PFS.",
    "Crehange G, et al. Exclusive chemoradiotherapy with or without radiation dose escalation in esophageal cancer: multicenter phase 2/3 randomized trial CONCORDE (PRODIGE-26). Int J Radiat Oncol Biol Phys 2021 (ASTRO 2021 abstract). No full paper found.",
    ("Outcomes (as quoted in later papers; the primary abstract could not be opened):", [
        "2-year locoregional PFS 43.8% (66 Gy) vs 42.7% (50 Gy), p=0.88; median locoregional PFS 18.4 vs 16.2 months.",
        "Overall survival and hazard ratios not read.",
    ]),
    "Toxicity (preliminary, 160 patients): grade 3 or higher non-haematological 86% vs 77% and haematological 89% vs 83% (66 Gy vs 50 Gy), not significant.",
], read=[("trial registry summary", "https://ctv.veeva.com/study/radiochemotherapy-with-and-without-dose-escalation-in-patients-presenting-locally-advanced-or-inoper"),
         ("Luo 2022 meta-analysis (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9762832"),
         ("ctRO 2021 review, table 3 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8267428/table/t0015"),
         ("Liou 2024 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10854668")],
   tags=["Congress report only", "Figures from a secondary report"])

LUO2022 = E("Dose meta-analysis (Luo 2022)", "high-dose vs standard-dose definitive chemoradiotherapy", [
    "Meta-analysis of 11 studies, 1943 patients: 4 RCTs (ARTDECO, Xu 2020 and two smaller trials), 3 propensity-matched and 4 retrospective studies. CONCORDE excluded (abstract only).",
    "Luo D, Zhong Q, Zhu X. The impact of radiation dose on the efficacy of definitive chemoradiotherapy in patients with locally advanced esophageal carcinoma: a systematic review and meta-analysis. Cancer Biol Ther 2022;24(1):1-10. "
    + doi("10.1080/15384047.2022.2156246") + ", " + pm(36519807) + ".",
    ("Outcomes (high vs standard dose):", [
        "Overall survival HR 0.78 (95% CI 0.70-0.87); PFS HR 0.72 (0.55-0.94); locoregional failure OR 0.60 (0.45-0.80).",
        "Grade 3-5 pneumonitis OR 1.38 (0.71-2.68) and oesophagitis OR 1.36 (0.88-2.10), not significant.",
    ]),
    "Conclusion: high dose was associated with better survival and locoregional control; the authors note the limits of retrospective studies and small RCTs (the large RCTs were each negative).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9762832")], tags=["Meta-analysis", "Mostly non-randomised studies"])

DAI2025 = E("Bayesian dose meta-analysis (Dai 2025)", "high-dose (BED 70 Gy or more) vs standard-dose definitive RT or chemoradiotherapy", [
    "Hierarchical Bayesian meta-analysis of 42 studies (13 prospective, 29 retrospective), 8379 patients.",
    "Dai YH, Chen PH, Huang YJ, et al. Radiation dose escalation in locally advanced oesophageal cancer: a systematic review and hierarchical Bayesian meta-analysis. eClinicalMedicine 2025;87:103432. "
    + doi("10.1016/j.eclinm.2025.103432") + ", " + pm(40838203) + ".",
    ("Outcomes (high vs standard dose):", [
        "3-year overall survival difference +7.0% (95% credible interval 0.01-13.9%); prospective studies only +10.6% (1.5-19.6%).",
        "1-year locoregional PFS +18.6% (10.7-26.1%); the PFS effect faded by 3-5 years.",
        "Any-grade pneumonitis 22.7% vs 7.99%; grade 3 or higher pneumonitis not different.",
    ]),
    "Conclusion: dose escalation improves locoregional control and may improve overall survival, mainly in SCC and Asian patients; most studies were retrospective.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12362008")], tags=["Meta-analysis", "Mostly non-randomised studies"])

# ============================================================== definitive CRT: field

LYU2020 = E("Lyu 2020 (China, 9 centres; NCT01551589)", "involved-field irradiation (IFI) vs elective nodal irradiation (ENI) with definitive chemoradiotherapy (docetaxel/cisplatin), thoracic oesophageal SCC", [
    "Multicentre randomised trial (phase not stated); 228 randomised, 192 analysed (94 ENI, 98 IFI). GTV 60-66 Gy, CTV 50-54 Gy. The primary endpoint, acute toxicity, was reported in 2018 (not read); this report gives survival.",
    "Lyu J, Yisikandaer A, Li T, et al. Comparison between the effects of elective nodal irradiation and involved-field irradiation on long-term survival in thoracic esophageal squamous cell carcinoma patients: a prospective, multicenter, randomized, controlled study in China. Cancer Med 2020. "
    + doi("10.1002/cam4.3409") + ", " + pm(32841543) + ".",
    ("Outcomes (ENI vs IFI), median follow-up 40.4 months:", [
        "Median overall survival 32.5 vs 34.9 months; HR (IFI vs ENI) 0.985 (95% CI 0.652-1.488), p=0.941; 5-year overall survival 29.8% vs 30.7%.",
        "Median PFS 20.3 vs 21.4 months; HR 0.956 (0.661-1.383). Locoregional recurrence 48.9% vs 41.8%, p=0.385.",
    ]),
    "Conclusion: IFI gave survival similar to ENI and may be an acceptable alternative; the trial was not powered for survival non-inferiority.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7571810")])

XIE2020 = E("Xie 2020 (China, 14 institutions; NCT00686114)", "2x2 factorial: extended (elective) nodal irradiation vs involved field, and erlotinib vs none, with definitive chemoradiotherapy 60 Gy (paclitaxel/cisplatin), locally advanced or inoperable oesophageal SCC", [
    "Open-label randomised phase III; 352 randomised (88 per arm). Primary endpoint: overall survival. Long-term update with at least 5 years of follow-up.",
    "Xie C, Jing Z, Luo H, et al. Chemoradiotherapy with extended nodal irradiation and/or erlotinib in locally advanced oesophageal squamous cell cancer: long-term update of a randomised phase 3 trial. Br J Cancer 2020;123(11):1616-1624. "
    + doi("10.1038/s41416-020-01054-6") + ", " + pm(32958820) + ".",
    ("Outcomes:", [
        "Extended vs involved field: median overall survival 38.5 vs 22.6 months, HR 0.74 (95% CI 0.57-0.95), p=0.018; PFS HR 0.73 (0.57-0.94), p=0.015.",
        "Erlotinib vs none: overall survival HR 0.75 (0.58-0.97), p=0.025; PFS HR 0.73 (0.57-0.93), p=0.012. No interaction between the two factors.",
    ]),
    "Toxicity: more radiation oesophagitis with extended fields (p=0.027) and more rash with erlotinib; four treatment-related deaths.",
    "Conclusion: elective nodal irradiation and erlotinib each improved overall survival and PFS. This result runs opposite to the other field trials (Lyu 2020, Zhang 2024).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7686329/")])

WANG2022 = E("IFI vs ENI meta-analysis (Wang 2022)", "involved-field vs elective nodal irradiation in definitive RT or chemoradiotherapy", [
    "Meta-analysis of 23 studies (6 RCTs, 17 non-randomised), 4120 patients.",
    "Wang H, Song C, Zhao X, et al. The role of involved field irradiation versus elective nodal irradiation in definitive radiotherapy or chemoradiotherapy for esophageal cancer: a systematic review and meta-analysis. Front Oncol 2022. "
    + doi("10.3389/fonc.2022.1034656") + ", " + pm(36408184) + ".",
    ("Outcomes:", [
        "No significant difference in 1-, 2- or 3-year overall survival; the authors interpret the 5-year result as favouring IFI.",
        "Grade 3 or higher acute oesophagitis RR 0.51 (95% CI 0.38-0.69), less with IFI; acute pneumonitis RR 0.95 (0.63-1.41).",
    ]),
    "Conclusion: IFI was associated with less acute oesophagitis and no worse survival; mostly non-randomised data.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9666894/")], tags=["Meta-analysis", "Mostly non-randomised studies"])

# ============================================================== agents added to definitive CRT

SKY07 = E("SKYSCRAPER-07 (international; NCT04543617)", "consolidation tiragolumab plus atezolizumab vs atezolizumab vs placebo after definitive chemoradiotherapy, unresectable oesophageal SCC without progression", [
    "Double-blind randomised phase III (1:1:1); 760 randomised (257, 250, 253). Hierarchical endpoints: PFS tiragolumab-atezolizumab vs placebo (primary), then overall survival.",
    "Chau I, Cho BC, Chen M-H, et al. ESMO Congress 2025, abstract 2094O. No full paper found.",
    ("Outcomes, median follow-up 25.0 months:", [
        "PFS tiragolumab-atezolizumab vs placebo: median 20.8 vs 16.6 months; HR 0.82 (95% CI 0.65-1.03), p=0.0947 (primary endpoint not met). Overall survival HR 0.91 (0.70-1.18).",
        "Atezolizumab alone vs placebo (descriptive, not formally tested): PFS HR 0.74 (0.58-0.93); overall survival HR 0.69 (0.52-0.91); 24-month overall survival 69.1% vs 59.4%.",
    ]),
    "Conclusion: tiragolumab plus atezolizumab did not improve PFS or overall survival; the atezolizumab-alone comparison was descriptive.",
], read=[("ESMO 2025 abstract 2094O", "https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2025_abstracts/2094O.html.pdf"),
         ("summary (OncoDaily)", "https://oncodaily.com/oncolibrary/skyscraper-07-esmo-2025-tira-atezo-escc")],
   tags=["Congress report only"])

RAT311 = E("RATIONALE-311 (China, 32 centres; NCT03957590)", "tislelizumab vs placebo with definitive chemoradiotherapy (50.4 Gy in 28 fractions with cisplatin/paclitaxel), then maintenance, localised unresectable oesophageal SCC", [
    "Double-blind randomised phase III; 370 enrolled. Primary endpoint: PFS.",
    "No journal or congress report found; figures from the sponsor's plain-language results summary (BeOne Medicines, May 2026).",
    ("Outcomes:", [
        "Median PFS about 29 months in both arms (no hazard ratio given). Overall survival not reported.",
    ]),
    "Toxicity: serious pneumonia 10.8% vs 4.3% and serious immune-mediated lung disease 7.6% vs 1.1% (tislelizumab vs placebo).",
], read=[("sponsor plain-language summary (PDF)", "https://beonemedicines.com/wp-content/uploads/2026/05/BGB-A317-311-PLS-V2.0.pdf")],
   tags=["Sponsor summary only"])

NXCEL = E("NXCEL1311 (China, multicentre; NCT02409186)", "nimotuzumab vs placebo with definitive chemoradiotherapy (paclitaxel/cisplatin), unresectable locally advanced oesophageal SCC", [
    "Double-blind randomised phase III; about 200 randomised. Primary endpoint: overall survival (not yet reported).",
    "Meng X, Zheng A, Wang J, et al. Nimotuzumab plus concurrent chemo-radiotherapy in unresectable locally advanced oesophageal squamous cell carcinoma (ESCC): interim analysis from a phase 3 clinical trial. Br J Cancer 2023;129:1787-1792. " + doi("10.1038/s41416-023-02388-7") + ", " + pm(37864049) + ".",
    ("Interim outcomes (secondary endpoints):", [
        "Overall response 93.8% vs 72.0%, p<0.001; complete response 32.5% vs 12.2%, p=0.002.",
    ]),
    "Toxicity: grade 3-5 drug-related adverse events 11.1% vs 10.9%.",
], read=[("ASCO 2022 abstract", "https://ace.asco.org/content/379269/abstract/209232"), ("article page (Br J Cancer)", "https://www.nature.com/articles/s41416-023-02388-7")],
   tags=["Early results only"])

LIU_NMA = E("Network meta-analysis of agents added to chemoradiotherapy (Liu 2021)", "nivolumab, cetuximab, erlotinib, nimotuzumab or endostatin with chemoradiotherapy vs chemoradiotherapy alone", [
    "Network meta-analysis of 10 RCTs (about 2391 patients); predates SKYSCRAPER-07, KEYNOTE-975 and RATIONALE-311.",
    "Liu P, Wang G-F, Peng H, et al. Effectiveness and safety of targeted agents combined with chemoradiotherapy for the treatment of esophageal cancer: a network meta-analysis. Front Oncol 2021. " + doi("10.3389/fonc.2021.621917") + ", " + pm(34912696) + ".",
    ("Outcomes:", [
        "No significant overall survival difference for any agent (cetuximab vs control HR 0.97, 95% CI 0.71-1.33).",
        "Nimotuzumab improved response (objective response OR 4.71, 1.45-15.29).",
    ]),
    "Conclusion: no agent improved overall survival; evidence limited by heterogeneity and small trials.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8666421/")], tags=["Meta-analysis"])

# ============================================================== metastatic: local therapy

ESOSH13 = E("ESO-Shanghai 13 (China, multicentre; NCT03904927)", "systemic therapy with vs without local therapy (RT, surgery or thermal ablation) to all metastases, oligometastatic oesophageal SCC", [
    "Open-label randomised phase II; 104 randomised (53 local therapy, 51 systemic only). Oligometastases: up to 4 lesions in up to 3 organs, each 5 cm or less, with a controlled primary. Primary endpoint: PFS.",
    "Liu Q, Chen J, Lin Y, et al. Systemic therapy with or without local intervention for oligometastatic oesophageal squamous cell carcinoma (ESO-Shanghai 13): an open-label, randomised, phase 2 trial. Lancet Gastroenterol Hepatol 2024;9:45-55. "
    + doi("10.1016/S2468-1253(23)00316-3") + ", " + pm(37980921) + ".",
    ("Outcomes, median follow-up 30.5 months:", [
        "Median PFS 15.3 vs 6.4 months; HR 0.26 (95% CI 0.16-0.42), p<0.0001.",
        "Overall survival (from an editorial): median not reached vs 18.6 months; HR 0.42 (0.24-0.74), p=0.0020.",
    ]),
    "Toxicity: grade 3 or higher treatment-related adverse events 47% vs 41%; treatment-related deaths 2 vs 1.",
    "Conclusion: adding local treatment of metastases significantly improved PFS in oligometastatic SCC.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/37980921/"), ("editorial (CCO)", "https://cco.amegroups.org/article/view/127073/html")],
   tags=["Randomised phase II"])

CHEN_MA = E("Meta-analysis of RT added to systemic therapy (Chen 2026)", "radiotherapy plus chemotherapy or chemo-immunotherapy vs systemic therapy alone, advanced oesophageal cancer (98.9% SCC)", [
    "Meta-analysis of 12 studies (11 retrospective cohorts and one RCT, ESO-Shanghai 13), 2428 patients.",
    "Chen X, Cheng R, Liu S, et al. A meta-analysis of published data on the efficacy and safety of radiotherapy combined with systemic therapy in advanced esophageal carcinoma. Front Oncol 2026;16:1719295. " + doi("10.3389/fonc.2026.1719295") + ", " + pm(41675287) + ".",
    ("Outcomes:", [
        "Overall survival HR 0.69 (95% CI 0.62-0.76); PFS HR 0.80 (0.72-0.89); high heterogeneity.",
        "Grade 3 or higher pneumonitis or pneumonia RR 2.96 (1.44-6.07).",
    ]),
    "Conclusion: adding RT may help, weighed against more haematological toxicity and pneumonia; mostly retrospective data with selection bias.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2026.1719295/full")],
   tags=["Meta-analysis", "Mostly non-randomised studies"])

# ============================================================== guideline boxes

ESMO2026 = G("top", "ESMO 2026: gastric and oesophageal cancer", [
    ("SCC, resectable, fit:", "neoadjuvant chemoradiotherapy (CROSS regimen), restaging, then surgery.", "[I, A]"),
    ("SCC, clinical complete response:", "surgery is recommended even if a clinical complete response to preoperative treatment is achieved.", "[I, A]"),
    ("SCC, radiotherapy contraindicated:", "neoadjuvant triplet chemotherapy (5-FU, cisplatin, docetaxel) as the alternative.", "[I, B]"),
    ("Adjuvant (SCC):", "nivolumab after neoadjuvant chemoradiotherapy and R0 resection with residual disease (ypT1 or more and/or ypN1 or more).", "[I, A; ESMO-MCBS A]"),
    ("Definitive CRT (SCC):", "for unresectable disease or patients who cannot have or decline surgery; standard dose quoted as 50 Gy in 25 fractions (no grade seen).", "[III, B]"),
    ("Cervical SCC that would need laryngectomy:", "definitive RT or chemoradiotherapy.", "[III, B]"),
    ("Salvage resection after definitive CRT:", "only in selected patients at experienced centres.", "[IV, C]"),
    ("Follow-up after clinical complete response to definitive CRT:", "every 3 months for at least 2 years with endoscopy, biopsies and CT.", "[IV, B]"),
    ("Adenocarcinoma (cT2 or more, or cN+):", "perioperative FLOT and surgery is standard; durvalumab with FLOT, then durvalumab, preferred where available.", "[I, A]"),
    ("Adenocarcinoma, unsuitable for FLOT:", "preoperative chemoradiotherapy, surgery, then nivolumab for PD-L1-positive residual disease.", "[I, B]"),
    ("Adenocarcinoma, unresectable or unfit for surgery:", "definitive chemoradiotherapy.", "[III, B]"),
    ("Palliative and oligometastatic:", "radiotherapy is an option for dysphagia, bleeding, pain and oligometastatic disease.", ""),
], "Al-Batran SE, Bencivenga M, Crosby T, et al., on behalf of the ESMO Guidelines Committee. Gastric and oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol, published online 15 October 2026. "
   + doi("10.1016/j.annonc.2026.09.015") + ", " + pm(42880714) + ". The full text could not be opened here; the recommendations and grades were read in three summaries ("
   + a("https://oncodaily.com/gastrointestinal-oncology/gastric-cr-esmo-26-guide", "OncoDaily") + "; "
   + a("https://www.drozdogan.com/en/esmo-updates-guidelines-for-gastric-and-esophageal-cancer-2026/", "a clinic summary of the journal pre-proof") + "; "
   + a("https://n.ebiotrade.com/newsf/2026-10/20261016001501995.htm", "a Chinese repost of the recommendation text") + "), which paraphrase them. Check the guideline before use. It appears to replace the 2022 oesophageal guideline and the 2025 interim update below.")

STS_ASTRO = G("top", "STS/ASTRO 2023 (with ASCO)", [
    ("Scope:", "locally advanced resectable thoracic oesophageal and junctional cancer; cervical tumours excluded. Class of recommendation (I, IIa, IIb, III) and level of evidence (A, B-R, B-NR, C-LD).", ""),
    ("Induction chemotherapy:", "before preoperative CRT, with PET response assessment and a change of regimen during CRT, may be reasonable in adenocarcinoma; without response-adapted therapy, not recommended.", "[IIb; B-NR] / [III: No Benefit; B-R]"),
    ("SCC:", "neoadjuvant chemoradiotherapy is reasonable to choose over neoadjuvant chemotherapy.", "[IIa; B-R]"),
    ("Adenocarcinoma:", "either neoadjuvant chemoradiotherapy or neoadjuvant chemotherapy is reasonable.", "[IIa; B-R]"),
    ("Preoperative dose:", "41.4-50.4 Gy is reasonable.", "[IIa; B-NR]"),
    ("Surgery after CRT:", "standard of care for adenocarcinoma [I; C-LD]; recommended in SCC without clinical complete response [I; B-NR]; surgery or observation reasonable in SCC with clinical complete response and low operative risk [IIa; B-NR].", ""),
    ("Timing:", "surgery before 7-8 weeks after CRT is reasonable when possible [IIa; B-NR]; not earlier than 4 weeks [III: Harm; C-LD].", ""),
    ("Adjuvant:", "nivolumab for residual disease after neoadjuvant CRT.", "[I; B-R]"),
], "Worrell SG, Goodman KA, Altorki NK, et al. The Society of Thoracic Surgeons/American Society for Radiation Oncology updated clinical practice guidelines on multimodality therapy for locally advanced cancer of the esophagus or gastroesophageal junction. Pract Radiat Oncol 2024;14(1):28-46. "
   + doi("10.1016/j.prro.2023.10.001") + ", " + pm(37921736) + " (co-published in Ann Thorac Surg 2024;117(1):15-32). Read at: "
   + a("https://www.sciencedirect.com/science/article/abs/pii/S1879850023002783", "abstract with the graded recommendations (ScienceDirect)")
   + ". A 2022 draft also recommended 50-50.4 Gy for definitive chemoradiotherapy [I; A]; it is not in the published recommendation list read, so it is not shown above. Replaces the STS 2014 guideline.")

NCCN = G("top", "NCCN: oesophageal and junctional cancers (algorithm of Version 3.2025)", [
    ("SCC, cT1b-cT2 N+ or cT3-cT4a (resectable):", "preoperative chemoradiotherapy (preferred) or definitive chemoradiotherapy; oesophagectomy also listed.", "[2A]"),
    ("Cervical or cervicothoracic SCC within 5 cm of the cricopharyngeus:", "definitive chemoradiotherapy.", "[2A]"),
    ("Adenocarcinoma, cT1b-cT4a:", "perioperative chemotherapy (preferred) or preoperative chemoradiotherapy; definitive chemoradiotherapy if surgery is declined.", "[2A]"),
    ("Adjuvant:", "nivolumab after preoperative chemoradiotherapy with residual disease.", "[1]"),
], "National Comprehensive Cancer Network. Esophageal and Esophagogastric Junction Cancers, Version 4.2026 (16 September 2026; durvalumab with FLOT upgraded; no reported change to RT). The treatment algorithm was read in the official NCCN Guidelines Poland edition based on Version 3.2025 ("
   + a("https://kom.nio.gov.pl/uploads/attachments/00aba88adafb40b919f843172f64427249511/wytyczne-w-raku-przelykuadaptacja-nccnv32025en.pdf", "PDF") + "); the principles of radiation therapy (doses, volumes) could not be read. Version 4.2026: "
   + a("https://www.ajmc.com/view/durvalumab-plus-flot-receives-upgrade-in-new-nccn-guidelines", "AJMC report") + "; Insights article " + doi("10.6004/jnccn.2026.0043") + ".")

NICE = G("top", "NICE NG83 (UK, 2018, updated 2023)", [
    ("T1bN0 SCC:", "offer the choice of definitive chemoradiotherapy or surgical resection (1.4.3).", ""),
    ("Localised adenocarcinoma (excluding T1N0) having resection:", "offer a choice of chemotherapy before (or before and after) surgery or chemoradiotherapy before surgery (1.4.7; kept unchanged at the June 2025 surveillance review, which found no basis to prefer one).", ""),
    ("Resectable non-metastatic SCC:", "offer the choice of radical chemoradiotherapy or chemoradiotherapy before surgery (1.4.10).", ""),
    ("Not surgically resectable, non-metastatic:", "consider chemoradiotherapy if the cancer can be encompassed in a radiotherapy field (1.5.1); otherwise consider local treatment including stenting or palliative radiotherapy (1.5.2).", ""),
    ("Dysphagia:", "offer self-expanding stents or radiotherapy depending on the degree of dysphagia (1.5.10); do not routinely offer external beam RT after stenting (1.5.11, 2023), but consider it for prolonged bleeding (1.5.12).", ""),
], "National Institute for Health and Care Excellence. Oesophago-gastric cancer: assessment and management in adults. NICE guideline NG83, published 24 January 2018, last updated 4 July 2023. NICE uses offer and consider rather than grades. Read at: "
   + a("https://www.nice.org.uk/guidance/ng83/resources/oesophagogastric-cancer-assessment-and-management-in-adults-pdf-1837693014469", "NG83 (PDF)") + "; "
   + a("https://www.nice.org.uk/guidance/ng83/resources/june-2025-exceptional-surveillance-of-oesophagogastric-cancer-assessment-and-management-in-adults-nice-guideline-ng83-pdf-19922283088837", "June 2025 surveillance (PDF)") + ".")

S3 = G("top", "German S3 guideline, version 4.0 (December 2023)", [
    ("Preoperative RT alone:", "not recommended in operable patients (8.23).", "[0; LoE 2a]"),
    ("Locally advanced adenocarcinoma (cT3-4 or cN+), resectable:", "perioperative chemotherapy or preoperative chemoradiotherapy (8.25).", "[A; 1a]"),
    ("Locally advanced SCC (cT3-4 or cN+), resectable:", "preoperative chemoradiotherapy followed by complete resection (8.28); neoadjuvant chemotherapy alone not recommended (8.26).", "[A; 1a] / [B; 1a]"),
    ("Definitive chemoradiotherapy:", "for unresectable tumours or when surgery is declined, regardless of histology (8.33) [A; 1b]; alternative to surgery for resectable intrathoracic SCC cT3-4 (8.35) [B; 1a]; preferred for localised cervical SCC (8.34) [expert consensus].", ""),
    ("Salvage:", "surgery with curative intent can be attempted for persistence or local recurrence after chemoradiotherapy (8.36).", "[expert consensus]"),
    ("After R0 resection of SCC:", "no adjuvant RT or chemoradiotherapy (8.38) [B; 1a,4]; R1: chemoradiotherapy (8.19) [expert consensus].", ""),
    ("Adjuvant nivolumab:", "for 1 year after neoadjuvant chemoradiotherapy and R0 resection with residual tumour (8.40).", "[B; 2]"),
    ("Palliation:", "brachytherapy for dysphagia, possibly with external RT or stenting (9.15) [B; 1a]; avoid concurrent external RT with an indwelling metal stent (9.17) [B; 4].", ""),
], "Leitlinienprogramm Onkologie (DKG, Deutsche Krebshilfe, AWMF). S3-Leitlinie Diagnostik und Therapie der Plattenepithelkarzinome und Adenokarzinome des Ösophagus, version 4.0, December 2023 (AWMF 021-023OL). Grades: A (shall), B (should), 0 (may); Oxford levels of evidence. Read at: "
   + a("https://register.awmf.org/assets/guidelines/021-023OLk_S3_Diagnostik-Therapie-Plattenepithelkarzinome-Adenokarzinome-Oesophagus_2024-06.pdf", "short version (AWMF PDF, German)") + "; recommendations translated here.")

SEOM = G("top", "SEOM-GEMCAD-TTD (Spain), update 2025", [
    ("Resectable SCC:", "neoadjuvant chemoradiotherapy (carboplatin/paclitaxel with 41.4-50.4 Gy) followed by surgery is standard.", "[I, A]"),
    ("Adenocarcinoma:", "perioperative FLOT preferred [I, A]; CROSS remains an alternative for patients unsuitable for FLOT [I, C].", ""),
    ("Definitive chemoradiotherapy:", "with platinum/5-FU [II, B]; standard dose 45-50.4 Gy, higher doses not more effective [II, B]; definitive chemoradiotherapy with surveillance and salvage surgery an alternative for patients unwilling to have surgery [II, B].", ""),
    ("Cervical oesophagus:", "definitive chemoradiotherapy with platinum/5-FU remains standard.", "[II, A]"),
    ("Adjuvant:", "nivolumab for residual disease after neoadjuvant chemoradiotherapy and R0 resection.", "[I, A]"),
], "Fernández-Montes A, Alcaide J, Custodio AB, et al. SEOM-GEMCAD-TTD clinical guideline for the diagnosis and treatment of esophageal cancer (update 2025). Clin Transl Oncol 2026;28(5):1595-1609. "
   + doi("10.1007/s12094-026-04291-y") + ", " + pm(41784706) + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13099785/", "full text (PMC)") + ".")

JES_PART2 = G("top", "Japan Esophageal Society 2022, part 2 and junctional cancer guideline 2024", [
    ("Definitive chemoradiotherapy (JES part 2, narrative):", "indicated with curative intent for cStage 0-IVA; recommended as one of the options for cStage II-III.", ""),
    ("Dose (JES part 2):", "50.4 Gy generally used with concurrent chemotherapy for cStage II-III; 60 Gy with cisplatin/5-FU widely used for cStage I or IVA; 60-70 Gy for RT alone.", ""),
    ("Salvage (JES part 2):", "salvage surgery or endoscopic treatment may yield long-term survival.", ""),
    ("Resectable junctional cancer (Upper GI Oncology Summit 2023):", "perioperative chemotherapy or neoadjuvant chemoradiotherapy is weakly recommended.", "[weak; evidence C]"),
], "Kitagawa Y, Ishihara R, Ishikawa H, et al. Esophageal cancer practice guidelines 2022 edited by the Japan Esophageal Society: part 2. Esophagus 2023;20(3):373-389. "
   + doi("10.1007/s10388-023-00994-1") + ", " + pm(36995449) + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/10235142", "full text, PMC") + "). "
   "Kitagawa Y, Matsuda S, Gotoda T, et al. Clinical practice guidelines for esophagogastric junction cancer: Upper GI Oncology Summit 2023. Gastric Cancer 2024;27(3):401-425. "
   + doi("10.1007/s10120-023-01457-3") + ", " + pm(38386238) + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11016517/", "full text, PMC") + ").")

PTCOG = G("top", "PTCOG 2021: proton therapy for oesophageal cancer", [
    ("Indications:", "most strongly considered for curative-intent treatment, severe cardiac or pulmonary comorbidity, older patients, re-irradiation and dose escalation; caution with extensive gastric involvement (5 cm or more below the junction), variable stomach filling or pacemakers.", "Consensus"),
    ("Dose:", "preoperative 41.4-50.4 Gy(RBE) in 23-28 fractions; definitive 50-50.4 Gy(RBE) in 25-28 fractions; postoperative 50-60 Gy(RBE) in 25-30 fractions; dose escalation controversial.", "Consensus"),
    ("Volumes and technique:", "4D CT; CTV about 3-4 cm longitudinal and 1-1.5 cm radial from the primary GTV; mainly posterior beams; robust optimisation; verification CT in weeks 1-2 and 3-4 with adaptive replanning as needed.", "Consensus"),
], "Chuong MD, Hallemeier CL, Li H, et al. Executive summary of clinical and technical guidelines for esophageal cancer proton beam therapy. Front Oncol 2021;11:748331. "
   + doi("10.3389/fonc.2021.748331") + ", " + pm(34737959) + ". Read at: " + a("https://www.frontiersin.org/articles/10.3389/fonc.2021.748331/full", "full text (Frontiers)") + ".")

CN_NEO = ("Neoadjuvant target volumes, SCC (Chinese experts 2024):", "40.0-50.4 Gy in 20-28 fractions; involved-field rather than elective nodal irradiation; CTV of the primary 0.5 cm radial and 2-3 cm cranio-caudal; nodal CTV 0.5-1 cm around involved nodes; PTV 5 mm (up to 8 mm longitudinally). Not clinically validated.", "Consensus")
CN_NEO_SRC = (" Han D, Dong J, Wang Q, et al. Neoadjuvant radiation target volume definition in esophageal squamous cell cancer: a multicenter recommendations from Chinese experts. BMC Cancer 2024;24:1086. "
              + doi("10.1186/s12885-024-12825-2") + ", " + pm(39223503) + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11367793", "full text, PMC") + ").")
