"""Stomach update (December 2026), part B: perioperative and neoadjuvant systemic therapy for resectable
gastric and oesophagogastric junction adenocarcinoma (chemotherapy, targeted agents, immunotherapy),
perioperative chemotherapy vs preoperative chemoradiotherapy for junctional adenocarcinoma, and meta-analyses.

Every number comes from the research notes
/mnt/project-files/neoro-notes/stomach/stomach_B_periop_systemic.md (23 Dec 2026), read at the sources
listed in each entry's "Read at" line. Merged by gen_stomach.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from stomach_common import PL, GR, refs, sp

P = "Stomach/Resectable"

# ============================================================== perioperative / neoadjuvant chemotherapy

FLOT4 = E("FLOT4-AIO (German AIO; NCT01216644)", "perioperative FLOT (fluorouracil, leucovorin, oxaliplatin, docetaxel) vs perioperative ECF/ECX (epirubicin, cisplatin, fluorouracil or capecitabine), locally advanced resectable gastric or GOJ adenocarcinoma", [
    "Randomised open-label phase 2/3; 716 patients (ECF/ECX 360, FLOT 356) randomised 8 Aug 2010 - 10 Feb 2015 at 38 German hospitals and practices. Primary endpoint (phase 3): overall survival. The phase 2 part (300 patients at 28 German centres, 18 Aug 2010 - 10 Aug 2012) had pathological complete regression (TRG1a) as endpoint. Phase 2 regimens: ECF/ECX 3 pre- and 3 postoperative 3-week cycles of epirubicin 50 mg/m2 and cisplatin 60 mg/m2 d1 with fluorouracil 200 mg/m2 or capecitabine 1250 mg/m2 (625 mg/m2 twice daily) d1-21; FLOT 4 pre- and 4 postoperative 2-week cycles of docetaxel 50 mg/m2, oxaliplatin 85 mg/m2, leucovorin 200 mg/m2 and fluorouracil 2600 mg/m2 (24 h) d1.",
    "Al-Batran SE, Homann N, Pauligk C, et al. Perioperative chemotherapy with fluorouracil plus leucovorin, oxaliplatin, and docetaxel versus fluorouracil or capecitabine plus cisplatin and epirubicin for locally advanced, resectable gastric or gastro-oesophageal junction adenocarcinoma (FLOT4): a randomised, phase 2/3 trial. Lancet 2019;393(10184):1948-1957."
    + sp(PL("Perioperative chemotherapy with fluorouracil plus leucovorin, oxaliplatin, and docetaxel versus fluorouracil or capecitabine plus cisplatin and epirubicin for locally advanced, resectable gastric or gastro-oesophageal junction adenocarcinoma (FLOT4): a randomised, phase 2/3 trial", "Al-Batran", 2019, pmid=30982686, doi="10.1016/S0140-6736(18)32557-1")),
    "Phase 2 report: Al-Batran SE, Hofheinz RD, Pauligk C, et al. Histopathological regression after neoadjuvant docetaxel, oxaliplatin, fluorouracil, and leucovorin versus epirubicin, cisplatin, and fluorouracil or capecitabine in patients with resectable gastric or gastro-oesophageal junction adenocarcinoma (FLOT4-AIO): results from the phase 2 part of a multicentre, open-label, randomised phase 2/3 trial. Lancet Oncol 2016;17(12):1697-1708."
    + sp(PL("Histopathological regression after neoadjuvant docetaxel, oxaliplatin, fluorouracil, and leucovorin versus epirubicin, cisplatin, and fluorouracil or capecitabine in patients with resectable gastric or gastro-oesophageal junction adenocarcinoma (FLOT4-AIO): results from the phase 2 part of a multicentre, open-label, randomised phase 2/3 trial", "Al-Batran", 2016, pmid=27776843)),
    ("Outcomes, phase 3 (FLOT vs ECF/ECX; median follow-up and OS p value not read):", [
        "OS HR 0.77 (95% CI 0.63-0.94); median OS 50 months (38.33-not reached) vs 35 months (27.35-46.26). DFS and 3- or 5-year rates not read.",
    ]),
    ("Outcomes, phase 2 part (FLOT vs ECF/ECX; 265 assessable, 128 vs 137):", [
        "pCR (TRG1a) 20/128 (16%; 95% CI 10-23) vs 8/137 (6%; 3-11), p=0.02.",
        "All planned preoperative cycles received 119/128 (93%) vs 126/137 (92%).",
    ]),
    "Toxicity: phase 3, related serious AEs 27% in each arm (97 FLOT, 96 ECF/ECX patients); toxic deaths 2 in each arm (less than 1%); hospitalisation for toxicity 25% (89) vs 26% (94). Phase 2 part, perioperative serious AEs 30/119 (25%) FLOT vs 44/111 (40%) ECF/ECX; grade 3-4 non-surgical toxicity FLOT vs ECF/ECX: neutropenia 52% vs 38%, leucopenia 28% vs 20%, nausea 9% vs 17%, infection 12% vs 12%, fatigue 9% vs 14%, vomiting 3% vs 10%.",
    "Conclusion: perioperative FLOT improved overall survival compared with perioperative ECF/ECX in locally advanced, resectable gastric or GOJ adenocarcinoma; in the phase 2 part FLOT gave a higher pathological complete regression rate.",
], read=[("PubMed abstract (2019)", "https://www.pubmed.gov/30982686/"),
         ("LMU Munich repository record", "https://epub.ub.uni-muenchen.de/79958"),
         ("Geneva repository record", "https://archive-ouverte.unige.ch/unige:134616"),
         ("PubMed abstract (2016)", "https://www.pubmed.gov/27776843/"),
         ("TUM research portal", "https://portal.fis.tum.de/en/publications/histopathological-regression-after-neoadjuvant-docetaxel-oxalipla/")],
   tags=["Abstract only"])

PRODIGY = E("PRODIGY (Korea; NCT01515748)", "neoadjuvant DOS (docetaxel, oxaliplatin, S-1) x3, D2 surgery and adjuvant S-1 (CSC) vs upfront surgery and adjuvant S-1 (SC), resectable locally advanced gastric or GOJ adenocarcinoma, cT2-3N+ or cT4Nany", [
    "Randomised open-label phase III, 18 Korean hospitals, 1:1; ITT 530 (266 CSC, 264 SC), full analysis set 484 (238 vs 246); accrual 18 Jan 2012 - 2 Jan 2017; age 20-75, ECOG 0-1. Primary endpoint: PFS. DOS: docetaxel 50 mg/m2 and oxaliplatin 100 mg/m2 IV d1 with S-1 40 mg/m2 orally twice daily d1-14, every 3 weeks x3. Adjuvant S-1 40-60 mg twice daily d1-28 every 6 weeks x8 in both arms.",
    "Kang YK, Yook JH, Park YK, et al. PRODIGY: a phase III study of neoadjuvant docetaxel, oxaliplatin, and S-1 plus surgery and adjuvant S-1 versus surgery and adjuvant S-1 for resectable advanced gastric cancer. J Clin Oncol 2021;39(26):2903-2913."
    + sp(PL("PRODIGY: A Phase III Study of Neoadjuvant Docetaxel, Oxaliplatin, and S-1 Plus Surgery and Adjuvant S-1 Versus Surgery and Adjuvant S-1 for Resectable Advanced Gastric Cancer", "Kang", 2021, pmid=34133211, doi="10.1200/JCO.20.02914")),
    "Updated OS report: Kang YK, Kim HD, Yook JH, et al. Neoadjuvant docetaxel, oxaliplatin, and S-1 plus surgery and adjuvant S-1 for resectable advanced gastric cancer: updated overall survival outcomes from phase III PRODIGY. J Clin Oncol 2024 (epub 12 July 2024; volume and pages not read)."
    + sp(PL("Neoadjuvant Docetaxel, Oxaliplatin, and S-1 Plus Surgery and Adjuvant S-1 for Resectable Advanced Gastric Cancer: Updated Overall Survival Outcomes From Phase III PRODIGY", "Kang", 2024, pmid=38996201, doi="10.1200/JCO.23.02167")),
    ("Outcomes (CSC vs SC), median follow-up 38.6 months (IQR 23.5-62.1), 183 PFS events:", [
        "PFS adjusted HR 0.70 (95% CI 0.52-0.95), stratified log-rank p=0.023; 3-year PFS 66.3% vs 60.2%.",
        "OS HR 0.84 (0.60-1.19), p=0.338; 3-year OS 74.2% vs 73.4%.",
        "R0 (full analysis set) 89% vs 84% (operated patients 95% vs 84%). pCR with CSC 10.4% (23/222). Greater downstaging with CSC (p less than 0.0001).",
    ]),
    ("Updated outcomes (abstract read), median follow-up of survivors 99.5 months, data cut-off September 2022 (95% CIs not read):", [
        "OS adjusted HR 0.72, stratified log-rank p=0.027; 8-year OS 63.0% vs 55.1%.",
        "PFS HR 0.70, stratified log-rank p=0.016.",
        "OS benefit more pronounced in cT4 (no figures read).",
    ]),
    "Toxicity: grade 3 or higher during neoadjuvant DOS (n=238): neutropenia 12.6%, febrile neutropenia 9.2%, diarrhoea 5.0%; two grade 5 events (febrile neutropenia, dyspnoea). Not reported in the updated report read.",
    "Conclusion: neoadjuvant DOS within perioperative treatment improved PFS and, at the updated analysis, OS compared with surgery and adjuvant S-1 in Korean (Asian) patients with locally advanced gastric cancer; the authors consider it one of the standard treatment options.",
], read=[("PMC full text (2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8425847"),
         ("BVS/LILACS MEDLINE record (2024)", "https://pesquisa.bvsalud.org/portal/resource/es/mdl-38996201"),
         ("ESMO Oncology News", "https://esmo.org/oncology-news/neoadjuvant-docetaxel-oxaliplatin-and-s-1-as-part-of-perioperative-chemotherapy-prolongs-survival-in-asian-patients-with-locally-advanced-gastric-cancer")])

RESOLVE = E("RESOLVE (China; Ji J, Shen L)", "adjuvant CapOx x8 vs adjuvant SOX x8 vs perioperative SOX (3 preoperative and 5 postoperative SOX cycles, then 3 cycles S-1 alone), cT4a N+ M0 or cT4b Nany M0 gastric or GOJ adenocarcinoma, D2 gastrectomy", [
    "Randomised open-label phase 3, superiority and non-inferiority, 1:1:1; 1094 randomised, modified ITT 1022 (adjuvant CapOx 345, adjuvant SOX 340, perioperative SOX 337); accrual Aug 2012 - Feb 2017. Primary endpoint: 3-year DFS. Oxaliplatin 130 mg/m2 IV d1 every 21 days in all arms; capecitabine 1000 mg/m2 twice daily d1-14; S-1 40-60 mg twice daily d1-14 (doses as read in the final-report abstract).",
    "Zhang X, Liang H, et al (RESOLVE study group). Perioperative or postoperative adjuvant oxaliplatin with S-1 versus adjuvant oxaliplatin with capecitabine in patients with locally advanced gastric or gastro-oesophageal junction adenocarcinoma undergoing D2 gastrectomy (RESOLVE): an open-label, superiority and non-inferiority, phase 3 randomised controlled trial. Lancet Oncol 2021;22(8):1081-1092."
    + sp(PL("Perioperative or postoperative adjuvant oxaliplatin with S-1 versus adjuvant oxaliplatin with capecitabine in patients with locally advanced gastric or gastro-oesophageal junction adenocarcinoma undergoing D2 gastrectomy (RESOLVE): an open-label, superiority and non-inferiority, phase 3 randomised controlled trial", "Zhang", 2021, doi="10.1016/S1470-2045(21)00297-7")),
    "Final report: Zhang X, et al. Perioperative or postoperative adjuvant oxaliplatin with S-1 versus adjuvant oxaliplatin with capecitabine in patients with locally advanced gastric or gastro-oesophageal junction adenocarcinoma undergoing D2 gastrectomy (RESOLVE): final report of a randomised, open-label, phase 3 trial. Lancet Oncol (reported by ASCO Post in February 2025; the INCa bulletin labels it 2024; volume and pages not read)."
    + sp(PL("Perioperative or postoperative adjuvant oxaliplatin with S-1 versus adjuvant oxaliplatin with capecitabine in patients with locally advanced gastric or gastro-oesophageal junction adenocarcinoma undergoing D2 gastrectomy (RESOLVE): final report of a randomised, open-label, phase 3 trial", "Zhang", 2025)),
    ("Outcomes (adjuvant CapOx / adjuvant SOX / perioperative SOX), median follow-up 40.6 months (IQR 18.2-53.1):", [
        "3-year DFS 51.1% (95% CI 45.5-56.3) / 56.5% (51.0-61.7) / 59.4% (53.8-64.6).",
        "Adjuvant SOX vs adjuvant CapOx HR 0.86 (0.68-1.07), p=0.17 (non-inferior, margin HR 1.33); perioperative SOX vs adjuvant CapOx HR 0.77 (0.61-0.97), p=0.028.",
        "R0 87% / 88% / 93%. Objective response to preoperative SOX 41.0% (117 evaluable).",
    ]),
    ("Final report, median follow-up 62.8 months (IQR 52.0-75.1), data cut-off 7 April 2022:", [
        "5-year OS 52.1% (46.3-57.5) / 61.0% (55.3-66.2) / 60.0% (54.2-65.3); adjuvant SOX vs CapOx HR 0.77 (0.61-0.98), p=0.033; perioperative SOX vs CapOx HR 0.79 (0.62-1.00), p=0.049.",
        "5-year DFS 45.8% (40.2-51.2) / 50.8% (45.2-56.2) / 53.2% (47.4-58.6); adjuvant SOX vs CapOx HR 0.86 (0.69-1.06); perioperative SOX vs CapOx HR 0.79 (0.63-0.98).",
    ]),
    "Toxicity: grade 3 or higher AEs 17% / 19% / 21%; neutropenia most common (12% / 8% / 10%); grade 3-4 thrombocytopenia (p=0.013) and anaemia (p=0.0048) more frequent with perioperative SOX than adjuvant CapOx; serious AEs 3% / 3% / 2%; no treatment-related deaths. Safety not updated in the final report.",
    "Conclusion: perioperative SOX improved DFS over adjuvant CapOx and adjuvant SOX was non-inferior; at the final analysis both SOX strategies improved OS over adjuvant CapOx, and the authors consider SOX, perioperative or adjuvant, a potential standard for Asian patients with locally advanced gastric or GOJ cancer.",
], read=[("ASCO Post 2021", "https://ascopost.com/articles/2021/07-july/perioperative-or-postoperative-oxaliplatins-1-vs-postoperative-oxaliplatincapecitabine-for-locally-advanced-gastric-cancer/"),
         ("Xi'an Jiaotong University scholar record", "https://scholar.xjtu.edu.cn/zh/publications/perioperative-or-postoperative-adjuvant-oxaliplatin-with-s-1-vers-2/"),
         ("INCa Nota Bene bulletin (final report)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-91/tra203/perioperative-or-postoperative-adjuvant-oxaliplatin-with-s-1-versus-adjuvant-oxaliplatin-with-capecitabine-in-patients-with-locally-advanced-gastri"),
         ("ASCO Post 2025", "https://ascopost.com/articles/2025/02-february/locally-advanced-gastric-cancer-adjuvant-or-perioperative-therapy-with-d2-resection/")],
   tags=["Figures from a secondary report", "Abstract only"])

JCOG0501 = E("JCOG0501 (Japan Clinical Oncology Group; NCT00252161)", "neoadjuvant S-1 plus cisplatin x2, gastrectomy and adjuvant S-1 (arm B) vs upfront gastrectomy and adjuvant S-1 (arm A), type 4 (linitis plastica) or large (8 cm or more) type 3 gastric cancer resectable on staging laparoscopy", [
    "Randomised open-label phase III, 44 Japanese hospitals, 1:1 minimisation; 316 randomised (158 per arm), primary analysis 300 (151 vs 149) after excluding 16 enrolled before a protocol revision; accrual 17 Oct 2005 - 19 Jul 2013; age 20-75. Primary endpoint: OS. Neoadjuvant: S-1 80 mg/m2/day orally twice daily for 3 weeks of a 4-week course with cisplatin 60 mg/m2 IV d8, 2 courses. Adjuvant S-1 days 1-28 every 6 weeks x8 in both arms.",
    "Iwasaki Y, Terashima M, Mizusawa J, et al. Gastrectomy with or without neoadjuvant S-1 plus cisplatin for type 4 or large type 3 gastric cancer (JCOG0501): an open-label, phase 3, randomized controlled trial. Gastric Cancer 2021;24:492-502."
    + sp(PL("Gastrectomy with or without neoadjuvant S-1 plus cisplatin for type 4 or large type 3 gastric cancer (JCOG0501): an open-label, phase 3, randomized controlled trial", "Iwasaki", 2021, doi="10.1007/s10120-020-01136-7")),
    ("Outcomes (upfront surgery vs neoadjuvant chemotherapy), median follow-up 4.5 years:", [
        "3-year OS 62.4% (95% CI 54.1-69.6) vs 60.9% (52.7-68.2); HR 0.916 (0.679-1.236), one-sided p=0.28.",
        "3-year PFS 47.7% in both arms; HR 0.976 (0.738-1.292), p=0.87.",
        "Neoadjuvant protocol completion 68.2%. Pathological response (one third or more) 51%; pCR 2.0% (3 patients). Neoadjuvant chemotherapy downstaged T, N and CY status.",
    ]),
    "Toxicity: grade 3-4 during neoadjuvant chemotherapy (n=147): neutropenia 29.3%, anorexia 11.6%, leukopenia 7.5%, hyponatraemia 6.8%, nausea 5.4%, diarrhoea 4.8%, anaemia 4.1%, vomiting 2.7%.",
    "Conclusion: neoadjuvant S-1 plus cisplatin gave no survival benefit for type 4 or large type 3 gastric cancer; the authors did not recommend it and kept D2 gastrectomy followed by adjuvant chemotherapy as standard.",
], read=[("Springer article page", "https://link.springer.com/doi/10.1007/s10120-020-01136-7")],
   tags=["Abstract only"])

ST03 = E("UK MRC ST03 (UK; NCT00450203)", "perioperative ECX (epirubicin, cisplatin, capecitabine) with vs without bevacizumab, resectable adenocarcinoma of the stomach, OGJ or lower oesophagus (lower oesophageal and type I junctional tumours added March 2011)", [
    "Randomised open-label phase 2-3, 87 UK centres, 1:1; 1063 patients (533 chemotherapy alone, 530 with bevacizumab); accrual 31 Oct 2007 - 25 Mar 2014. Phase 3 primary endpoint: OS. ECX: epirubicin 50 mg/m2 IV and cisplatin 60 mg/m2 IV d1 with capecitabine 1250 mg/m2 orally d1-21, 3 pre- and 3 postoperative 21-day cycles. Bevacizumab 7.5 mg/kg IV d1 each cycle plus 6 further maintenance doses every 21 days.",
    "Cunningham D, Stenning SP, Smyth EC, et al. Peri-operative chemotherapy with or without bevacizumab in operable oesophagogastric adenocarcinoma (UK Medical Research Council ST03): primary analysis results of a multicentre, open-label, randomised phase 2-3 trial. Lancet Oncol 2017 (volume and pages not read)."
    + sp(PL("Peri-operative chemotherapy with or without bevacizumab in operable oesophagogastric adenocarcinoma (UK Medical Research Council ST03): primary analysis results of a multicentre, open-label, randomised phase 2-3 trial", "Cunningham", 2017, doi="10.1016/S1470-2045(17)30043-8")),
    ("Outcomes (chemotherapy alone vs with bevacizumab), median follow-up 38.4 months (IQR 27.5-50.8), 508 deaths:", [
        "3-year OS 50.3% (95% CI 45.5-54.9) vs 48.1% (43.2-52.7); HR 1.08 (0.91-1.29), p=0.36 (the results section gives 1.09).",
    ]),
    "Toxicity: wound-healing complications 12% (53) with bevacizumab vs 7% (33); anastomotic leak after oesophagogastrectomy 24% (52/220) vs 10% (23/233), which led to closure of recruitment for tumours needing oesophagogastric resection. Grade 3 or higher neutropenia 26-27% preoperatively and 32-33% postoperatively; otherwise no grade 3 or higher toxicity above 10%; one fatal neutropenic infection per arm.",
    "Conclusion: no evidence to support adding bevacizumab to perioperative ECX in resectable gastric, junctional or lower oesophageal adenocarcinoma; bevacizumab may impair wound healing.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5337626")])

DRAGON4 = E("DRAGON IV / CAP 05 (China; NCT04208347)", "perioperative camrelizumab, low-dose rivoceranib (apatinib) and SOX (SOXRC) vs SOX alone, T3-4aN+M0 gastric or GOJ adenocarcinoma (a third arm, high-dose rivoceranib with SOX, was stopped by the IDMC after the first 103 patients)", [
    "Randomised multicentre phase III; this analysis covers 360 of a planned 512 patients randomised 1:1 (180 SOXRC, 180 SOX). Primary endpoints: pCR and EFS. Drug doses and follow-up not read; EFS not yet reported.",
    "Pathologic response of phase III study: perioperative camrelizumab plus rivoceranib and chemotherapy versus chemotherapy for locally advanced gastric cancer (DRAGON IV/CAP 05). J Clin Oncol (the INCa bulletin gives 2023; the DOI seen in a search-result address implies 2024; authors not read). Also ESMO mini-oral 1512MO."
    + sp(PL("Pathologic Response of Phase III Study: Perioperative Camrelizumab Plus Rivoceranib and Chemotherapy Versus Chemotherapy for Locally Advanced Gastric Cancer (DRAGON IV/CAP 05)", "", 2024, doi="10.1200/JCO.24.00795")),
    ("Outcomes (SOXRC vs SOX):", [
        "pCR (blinded central review, ITT) 18.3% (95% CI 13.0-24.8) vs 5.0% (2.3-9.3); difference 13.7% (7.2-20.1); OR 4.5 (2.1-9.9); one-sided p less than 0.0001 (threshold p=0.005).",
        "Major pathological response 51.1% vs 37.8%; tpCR 16.7% vs 4.4%; R0 (surgery set) 98.7% vs 94.2%.",
    ]),
    "Toxicity: grade 3 or higher neoadjuvant treatment-related AEs 34% vs 17% (ESMO abstract: grade 3 or higher preoperative TEAEs 36.3% vs 16.3%); surgical complications 27% vs 33% (ESMO abstract 27.7% vs 30.1%).",
    "Conclusion: SOXRC significantly improved pCR compared with SOX alone with a tolerable safety profile; EFS awaited.",
], read=[("INCa Nota Bene bulletin 620", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-620/pathologic-response-of-phase-iii-study-perioperative-camrelizumab-plus-rivoceranib-and-chemotherapy-versus-chemotherapy-for-locally-advanced-gastr"),
         ("ESMO abstract 1512MO", "https://oncologypro.esmo.org/meeting-resources/esmo-congress/perioperative-camrelizumab-c-combined-with-rivoceranib-r-and-chemotherapy-chemo-versus-chemo-for-locally-advanced-resectable-gastric-or-gastr")],
   tags=["Abstract only", "Early results only"])

RESONANCE = E("RESONANCE (China, 19 centres; NCT01583361)", "perioperative SOX (2-4 cycles, surgery, then 4-6 cycles) vs upfront surgery and adjuvant SOX x8, stage II-III resectable gastric cancer", [
    "Randomised open-label phase 3; 772 enrolled (386 per arm), modified ITT 756 (382 perioperative, 374 adjuvant); accrual 1 Sep 2012 - 1 Jul 2019. SOX doses and the formally stated primary endpoint not read (3-year DFS reported as the main result). Published as a short letter.",
    "Wang X, Lu C, Wei B; RESONANCE study group. Perioperative versus adjuvant S-1 plus oxaliplatin chemotherapy for stage II/III resectable gastric cancer (RESONANCE): a randomized, open-label, phase 3 trial. J Hematol Oncol 2024;17:17."
    + sp(PL("Perioperative versus adjuvant S-1 plus oxaliplatin chemotherapy for stage II/III resectable gastric cancer (RESONANCE): a randomized, open-label, phase 3 trial", "Wang", 2024, pmid=38589926, doi="10.1186/s13045-024-01536-7")),
    ("Outcomes (perioperative vs adjuvant; follow-up not read):", [
        "3-year DFS 61.7% (95% CI 56.8-66.6) vs 53.8% (48.8-58.9); HR 0.76 (0.61-0.96), log-rank p=0.019 (per protocol 63.0% vs 55.5%, HR 0.77, 0.61-0.96, p=0.026). DFS benefit significant in stage III, not in stage II.",
        "R0 94.9% vs 83.7%, p less than 0.0001. pCR (perioperative arm) 23.6% (22.3% on third-party review). Completion of 8 cycles 41.1% vs 19.2%, p less than 0.001. OS not reported.",
    ]),
    "Toxicity: serious AEs 2.1% preoperative and 3.3% postoperative (perioperative arm) vs 5.1% (adjuvant arm); grade 3-4 neutropenia 19.6% preoperatively in the perioperative arm; deaths 2 vs 1; postoperative complications 18.1% vs 19.5% (not significantly different).",
    "Conclusion: a trend towards higher 3-year DFS with perioperative SOX, with well tolerated toxicity; limitations include uneven centre enrolment, deviations in staging and response evaluation, and missing Lauren and MSI data.",
], read=[("PMC full text (letter)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11003079")])

PETRARCA = E("PETRARCA (German AIO EGA)", "perioperative FLOT with trastuzumab and pertuzumab vs FLOT alone, HER2-positive resectable oesophagogastric adenocarcinoma", [
    "Randomised phase II (planned phase II/III; transition to phase III dropped and enrolment terminated because negative JACOB results slowed recruitment); 81 patients (40 vs 41), randomised Jun 2016 - Aug 2018. Primary endpoint: pCR. FLOT 4 pre- and 4 postoperative 2-week cycles (docetaxel 50 mg/m2, oxaliplatin 85 mg/m2, leucovorin 200 mg/m2, 24-h fluorouracil 2600 mg/m2). Trastuzumab 8 mg/kg loading then 6 mg/kg with pertuzumab 840 mg every 3 weeks for 3 pre- and 3 postoperative cycles, then 9 cycles of both without chemotherapy.",
    "Hofheinz RD, et al. J Clin Oncol 2022 (title, volume, pages and PMID not read)."
    + sp(PL("PETRARCA perioperative FLOT with trastuzumab and pertuzumab in HER2-positive resectable esophagogastric adenocarcinoma", "Hofheinz", 2022, doi="10.1200/JCO.22.00380")),
    ("Outcomes (FLOT with trastuzumab and pertuzumab vs FLOT), median follow-up 22 months:", [
        "pCR 35% (14/40; 95% CI 20-50) vs 12% (5/41; 2-22), p=0.019. ypN0 68% vs 39%.",
        "DFS: median not reached vs 26 months; HR 0.58 (0.28-1.19), p=0.130; 24-month DFS 70% vs 54%.",
        "OS: 7 vs 11 deaths; HR 0.56 (0.21-1.47), p=0.228; 24-month OS 84% vs 77%.",
    ]),
    "Toxicity: grade 3-4 diarrhoea 41% vs 5%, neutropenia 28% vs 30%, leukopenia 23% vs 13%; grade 1-2 weight loss 38% vs 10%; no difference in cardiotoxicity; no deaths from study drug toxicity; surgical morbidity 44% vs 43%.",
    "Conclusion: adding trastuzumab and pertuzumab to perioperative FLOT significantly improved pCR and nodal negativity at the cost of more diarrhoea and leukopenia; survival differences were not significant.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2022/06-june/addition-of-trastuzumabpertuzumab-to-perioperative-flot-chemotherapy-in-her2-positive-esophagogastric-adenocarcinoma/")],
   tags=["Randomised phase II", "Figures from a secondary report"])

INNOVATION = E("INNOVATION (EORTC 1203 GITCG / KCSG / Dutch Upper GI; NCT02205047)", "perioperative chemotherapy alone (A) vs chemotherapy with trastuzumab (B) vs chemotherapy with trastuzumab and pertuzumab (C), centrally confirmed HER2-positive resectable stage IB-III gastric or GOJ adenocarcinoma", [
    "Randomised open-label phase II, 1:2:2; 33 / 64 / 64 patients. Chemotherapy backbone CAPOX, mFOLFOX6, FLOT, cisplatin-capecitabine or 5-FU (FLOT adopted at European sites by amendment after FLOT4). Primary endpoint: major pathological response (less than 10% viable tumour, central review). Follow-up not read.",
    "Wagner AD, et al. J Clin Oncol 2025;43(suppl 4): abstract LBA331 (ASCO Gastrointestinal Cancers Symposium 2025). No full journal publication found.",
    ("Outcomes (A / B / C):", [
        "Major pathological response 23.3% / 37.0% / 26.4%; surgery rates 84.8% / 98.4% / 92.2%.",
        "PFS: B vs A HR 0.84 (95% CI 0.43-1.63); C vs A HR 1.32 (0.70-2.49).",
        "3-year OS 75.6% / 76.9% / 65.2%; B vs A HR 0.89 (0.42-1.88); C vs A HR 1.29 (0.62-2.66).",
        "Exploratory: major pathological response associated with better RFS (HR 0.26, 0.13-0.53) and OS (HR 0.25, 0.10-0.59).",
    ]),
    "Toxicity: grade 3 diarrhoea 5.9% / 3.0% / 26.1%; neutrophil decrease 32.4% / 21.2% / 21.7%; 2 deaths in arm B and 2 in arm C; lower FLOT dose intensity in arm C.",
    "Conclusion: the primary endpoint was not met; pertuzumab added toxicity without clear benefit; trastuzumab gave a numerically higher major pathological response rate.",
], read=[("CancerNetwork report of ASCO GI 2025", "https://www.cancernetwork.com/view/trastuzumab-combo-shows-nonsignificant-advantages-in-gastric-gej-cancer")],
   tags=["Randomised phase II", "Congress report only", "Figures from a secondary report"])

RAMSES = E("RAMSES / FLOT7 (German AIO / Italian GOIM; NCT02661971)", "perioperative FLOT with ramucirumab vs FLOT alone, resectable HER2-negative gastric or GOJ type II-III adenocarcinoma (cT2 or higher or cN+), with a high proportion of signet-ring component", [
    "Randomised phase II/III, stopped as phase II; ITT analysis set 152. GOJ type I and patients needing transthoracic oesophagectomy excluded after an amendment. FLOT 4 pre- and 4 postoperative 2-weekly cycles (docetaxel 50 mg/m2, oxaliplatin 85 mg/m2, leucovorin 200 mg/m2, 5-FU 2600 mg/m2); ramucirumab 8 mg/kg every 2 weeks with FLOT, then 16 cycles of ramucirumab alone. Baseline: GOJ 45%, signet-ring 45%, cT3-T4 82%, cN+ 77%. Follow-up not read.",
    "Goetze TO, Hofheinz RD, Schmalenberg H, et al. Perioperative ramucirumab in combination with FLOT versus FLOT alone for resectable esophagogastric adenocarcinoma (RAMSES/FLOT7) with high rate of signet cell component: final results of the multicenter, randomized phase II/III trial of the German AIO and Italian GOIM. J Clin Oncol 2022;40(16 suppl): abstract 4042.",
    ("Outcomes (FLOT vs FLOT with ramucirumab; HRs, CIs and p values for survival not given in the abstract read):", [
        "R0 82% vs 96%, p=0.0093.",
        "Major pathological response (Becker complete or near-complete) 29% vs 26%.",
        "Median DFS 21 vs 32 months; median OS 45 vs 46 months.",
    ]),
    "Toxicity: surgical morbidity 32% vs 41%; 60-day postoperative mortality 4.1% vs 2.8%; grade 3 or higher AEs 76% vs 92%.",
    "Conclusion: ramucirumab added to perioperative FLOT improved the R0 rate and slightly prolonged DFS, with no effect on pathological response or OS; the authors found it feasible and safe when GOJ type I tumours are excluded.",
], read=[("ASCO abstract page", "https://ace.asco.org/content/370968/abstract/209208")],
   tags=["Randomised phase II", "Congress report only"])

# ============================================================== perioperative immunotherapy

MATTERHORN = E("MATTERHORN (global, AstraZeneca; NCT04592913)", "perioperative durvalumab with FLOT vs placebo with FLOT, then durvalumab vs placebo maintenance, resectable stage II-IVA gastric or GOJ adenocarcinoma, ECOG 0-1, no prior therapy", [
    "Randomised double-blind phase 3, 1:1; 948 patients (474 per arm); stratified by region (Asia vs other), nodal status and PD-L1 (tumour area positivity less than 1% vs 1% or more). Primary endpoint: EFS; key secondary OS and pCR. Schedule: 4 preoperative FLOT cycles with 2 doses of durvalumab or placebo; postoperative FLOT with durvalumab or placebo; then 10 maintenance doses of durvalumab or placebo (durvalumab dose not read).",
    "Janjigian YY, et al. Perioperative durvalumab in gastric and gastroesophageal junction cancer. N Engl J Med 2025;393:217-230 (volume and pages as given in the ASCO Post reference list)."
    + sp(PL("Perioperative Durvalumab in Gastric and Gastroesophageal Junction Cancer", "Janjigian", 2025, doi="10.1056/NEJMoa2503701")),
    "Final report: Janjigian YY, Al-Batran SE, Wainberg ZA, et al. Perioperative durvalumab plus fluorouracil, leucovorin, oxaliplatin, and docetaxel for resectable gastric and gastro-oesophageal junction adenocarcinoma (MATTERHORN): final results of overall survival and event-free survival by pathological response. Lancet 2026 (online 9 September 2026; volume and pages not read). Presented as ESMO 2025 LBA81 (Tabernero J, Al-Batran SE, Wainberg ZA, et al; 17 October 2025)."
    + sp(PL("Perioperative durvalumab plus fluorouracil, leucovorin, oxaliplatin, and docetaxel for resectable gastric and gastro-oesophageal junction adenocarcinoma (MATTERHORN): final results of overall survival and event-free survival by pathological response", "Janjigian", 2026, doi="10.1016/S0140-6736(26)01254-7")),
    ("Outcomes, primary EFS analysis (durvalumab vs placebo), median follow-up 31.5 months (IQR 26.7-36.6):", [
        "2-year EFS 67.4% vs 58.5%; HR 0.71 (95% CI 0.58-0.86), p less than 0.001.",
        "Interim 2-year OS 75.7% vs 70.4%; piecewise HR months 0-12 0.99 (0.70-1.39), from month 12 0.67 (0.50-0.90); p=0.03 (stratified log-rank), not meeting the interim significance threshold (p less than 0.0001).",
        "pCR 19.2% vs 7.2%; relative risk 2.69 (1.86-3.90).",
    ]),
    ("Final OS analysis, median follow-up about 43 months, data cut-off 1 September 2025 (OS maturity 37%; significance threshold p less than 0.0499):", [
        "OS HR 0.78 (0.63-0.96), stratified log-rank p=0.021; deaths 160/474 (34%) vs 192/474 (41%); 3-year OS 69% (64-73) vs 62% (57-66) (ASCO Post: 68.6% vs 61.9%); medians not reached; curves separated after about 13 months.",
        "OS for PD-L1 less than 1%: HR 0.79 (0.41-1.50); the figure for PD-L1 1% or more was not reliably read.",
        "EFS by pathological response: pCR HR 0.29 (0.08-0.96); major pathological response HR 0.32 (0.15-0.68); any pathological response HR 0.60 (0.46-0.79); node-negative HR 0.74 (0.46-1.18); node-positive HR 0.77 (0.58-1.02). ypN0 rate 58.2% vs 44.8%.",
    ]),
    "Toxicity: primary report, grade 3-4 AEs 71.6% (340) vs 71.2% (334); delayed surgery 10.1% vs 10.8%; delayed start of adjuvant treatment 2.3% vs 4.6%. Final report (cut-off 20 Dec 2024): grade 3-4 AEs 72% vs 71%; serious AEs 48% vs 44%; discontinuation of any trial treatment for AEs 30% vs 23%; possibly treatment-related deaths 6 (1%) vs 2 (less than 1%); immune-mediated AEs of any grade 23% vs 7%.",
    "Conclusion: adding perioperative durvalumab to FLOT significantly improved EFS and, at the final analysis, overall survival compared with FLOT alone; the presenters proposed it as a new global standard of care.",
], read=[("INCa Nota Bene bulletin 647", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-647-du-3-juin-2025/perioperative-durvalumab-in-gastric-and-gastroesophageal-junction-cancer"),
         ("ASCO Post Dec 2025", "https://ascopost.com/articles/2025/12-december/final-overall-survival-confirms-benefit-of-durvalumab-plus-flot-in-resectable-gastric-and-gastroesophageal-junction-adenocarcinomas-1/"),
         ("CancerNetwork report of the Lancet paper", "https://www.cancernetwork.com/view/perioperative-durvalumab-combo-boosts-survival-in-resectable-gastric-cancer")],
   tags=["Figures from a secondary report"])

KN585 = E("KEYNOTE-585 (MSD, global; NCT03221426)", "perioperative pembrolizumab with chemotherapy vs placebo with chemotherapy, previously untreated locally advanced resectable gastric or GOJ adenocarcinoma, ECOG 0-1", [
    "Randomised placebo-controlled double-blind phase 3, 143 centres in 24 countries, 1:1; enrolment 9 Oct 2017 - 25 Jan 2021. Main cohort 804 (402 vs 402): cisplatin-based chemotherapy every 3 weeks, 3 neoadjuvant cycles, surgery, 3 adjuvant cycles, then 11 cycles of pembrolizumab or placebo. Separate FLOT cohort 203 (100 vs 103): FLOT every 2 weeks, 4 plus 4 cycles, then 11 cycles of pembrolizumab or placebo. Pembrolizumab 200 mg IV. Primary endpoints: pCR, EFS, OS.",
    "Shitara K, et al. KEYNOTE-585. Lancet Oncol 2024 (title, volume, pages and DOI not read)."
    + sp(PL("KEYNOTE-585 perioperative pembrolizumab plus chemotherapy in locally advanced resectable gastric or gastro-oesophageal junction adenocarcinoma", "Shitara", 2024, pmid=38134948)),
    "Final analysis: Shitara K, et al. J Clin Oncol 2025 (title, volume and pages not read; earlier presented as ESMO GI 2024 LBA3)."
    + sp(PL("KEYNOTE-585 final analysis perioperative pembrolizumab plus chemotherapy gastric cancer", "Shitara", 2025, doi="10.1200/JCO-25-00486")),
    ("Outcomes, primary analysis (main cohort, pembrolizumab vs placebo), median follow-up 47.7 months (IQR 38.0-54.8):", [
        "pCR 52/402 (12.9%; 95% CI 9.8-16.6) vs 8/402 (2.0%; 0.9-3.9); difference 10.9% (7.5-14.8), p less than 0.00001.",
        "Median EFS 44.4 months (33.0-not reached) vs 25.3 months (20.6-33.9); HR 0.81 (0.67-0.99), p=0.0198 (did not meet the significance threshold p=0.0178).",
        "Median OS 60.7 months (51.5-not reached) vs 58.0 months (41.5-not reached); HR 0.90 (0.73-1.12), p=0.174.",
    ]),
    ("Final analysis (main cohort), median follow-up 59.9 months (range 39.0-75.8); main plus FLOT cohort results not read:", [
        "Median OS 71.8 months (52.5-not reached) vs 55.7 months (41.7-not reached); HR 0.86 (0.71-1.06); 5-year OS 54% vs 48%.",
        "Median EFS 44.4 months (33.0-69.8) vs 25.7 months (20.8-36.5); HR 0.81 (0.67-0.98); 5-year EFS 47% vs 37%.",
        "pCR 13.4% vs 2.0% (difference 11.4%, 8.0-15.3).",
    ]),
    "Toxicity: primary analysis, grade 3 or higher AEs 312/399 (78%) vs 297/400 (74%); treatment-related serious AEs 26% vs 24%; treatment-related deaths 4 (1%) vs 2 (less than 1%). Final analysis, grade 3 or higher drug-related AEs 65% vs 63%; no new safety signals; no worsening of health-related quality of life.",
    "Conclusion: perioperative pembrolizumab improved pCR but did not significantly improve EFS; at the final analysis there was a trend toward longer EFS and a numerical but not statistically significant OS benefit.",
], read=[("PubMed abstract (2024)", "https://www.pubmed.gov/38134948/"),
         ("ASCO Post summary (final analysis)", "https://ascopost.com/articles/2025/08-august/pembrolizumab-plus-chemotherapy-vs-chemotherapy-in-advanced-gastric-cancers-final-survival-analysis-from-keynote-585/")],
   tags=["Abstract only", "Figures from a secondary report"])

DANTE = E("DANTE / IKF-s633 (German-Swiss)", "perioperative FLOT with atezolizumab vs FLOT alone, resectable gastric or GOJ adenocarcinoma (cT2 or higher or cN1)", [
    "Randomised open-label phase II/III; this report covers the phase II part (pathological endpoints, exploratory); 295 patients (146 atezolizumab, 149 control), enrolled Sep 2018 - Oct 2020. FLOT 4 pre- and 4 postoperative biweekly cycles (docetaxel 50 mg/m2, oxaliplatin 85 mg/m2, leucovorin 200 mg/m2, 5-FU 2600 mg/m2 24-h, d1); atezolizumab 840 mg every 2 weeks with FLOT, then 8 cycles of 1200 mg every 3 weeks. Biomarkers: MSI 8%, PD-L1 CPS 1 or more 58%, CPS 10 or more 18%. Phase III (survival) results not found.",
    "Lorenzen S, et al. Perioperative atezolizumab plus fluorouracil, leucovorin, oxaliplatin, and docetaxel for resectable esophagogastric cancer: interim results from the randomized, multicenter, phase II/III DANTE/IKF-s633 trial. J Clin Oncol 2023 (title as given in university repository search results; volume, pages and PMID not read)."
    + sp(PL("Perioperative atezolizumab plus fluorouracil, leucovorin, oxaliplatin, and docetaxel for resectable esophagogastric cancer: interim results from the randomized, multicenter, phase II/III DANTE/IKF-s633 trial", "Lorenzen", 2023, doi="10.1200/JCO.23.00975")),
    ("Outcomes (atezolizumab vs control):", [
        "pCR (TRG1a) 24% vs 15% (p=0.032); ypT0 23% vs 15% (p=0.044); ypT0-T2 61% vs 48% (p=0.015); ypN0 68% vs 54% (p=0.012); R0 96% vs 95%.",
        "Complete regression in CPS 10 or more 33% vs 12%; in MSI tumours 63% vs 27%.",
    ]),
    "Toxicity: serious AEs 69% vs 66%; grade 3-4 neutropenia 45% vs 42%, leukopenia 13% vs 11%, diarrhoea 13% vs 8%; treatment-related deaths 1 vs 2; surgical morbidity 45% vs 42%; 60-day mortality 3% vs 2%.",
    "Conclusion: adding atezolizumab to perioperative FLOT was safe and improved postoperative stage and histopathological regression (exploratory).",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2023/11-november/adding-atezolizumab-to-perioperative-chemotherapy-in-resectable-esophagogastric-cancer/")],
   tags=["Randomised phase II", "Early results only", "Figures from a secondary report"])

# ============================================================== meta-analyses

ANJUM = E("Anjum network meta-analysis (randomised trials only)", "perioperative FLOT, ECF/ECX, CF/CX, neoadjuvant CROSS, other neoadjuvant CRT, neoadjuvant chemotherapy, pembrolizumab with CF/CX, durvalumab with FLOT, CROSS with nivolumab and surgery alone, gastric and GOJ adenocarcinoma", [
    "Frequentist network meta-analysis of 15 phase 3 randomised trials, 8072 patients.",
    "Anjum MU, Naqvi SAA, Jajja SA, et al. Efficacy of perioperative and neoadjuvant therapies in gastric and gastroesophageal junction adenocarcinoma: a network meta-analysis. Oncologist 2025 (published 4 Aug 2025; journal inferred from the DOI)."
    + sp(PL("Efficacy of perioperative and neoadjuvant therapies in gastric and gastroesophageal junction adenocarcinoma: a network meta-analysis", "Anjum", 2025, doi="10.1093/oncolo/oyaf157")),
    ("Outcomes:", [
        "OS HR, perioperative FLOT vs surgery alone 0.57 (95% CI 0.45-0.72); vs CROSS 0.73 (0.60-0.89); vs ECF/ECX 0.75 (0.63-0.89); vs neoadjuvant CRT (CF) 0.55 (0.36-0.83). Pembrolizumab with CF/CX vs surgery alone 0.62 (0.42-0.91), vs FLOT 1.09 (0.69-1.72). FLOT with neoadjuvant CRT vs FLOT 1.14 (0.76-1.72). GOJ cohort, FLOT vs surgery 0.54 (0.40-0.75).",
        "DFS HR, FLOT vs surgery 0.48 (0.38-0.60); vs CROSS 0.67 (0.56-0.81); vs ECF/ECX 0.74 (0.63-0.88); GOJ, FLOT vs CROSS 0.66 (0.51-0.85). (For FLOT with neoadjuvant CRT vs FLOT the paper gives different DFS values in the abstract, 1.22 (0.83-1.82), and in the results, 1.32 (1.00-1.73).)",
        "pCR, durvalumab with FLOT vs FLOT RR 2.68 (1.84-3.89).",
        "P-score rankings: DFS, FLOT 91%; OS, neoadjuvant PLF with CRT (EP) 90% and FLOT 87% (the top OS rank rests on one small trial).",
    ]),
    "Toxicity: not read.",
    "Conclusion: perioperative FLOT gave the most consistent survival benefit, outperforming surgery alone, CROSS and ECF/ECX; adding neoadjuvant chemoradiation to perioperative chemotherapy gave no added benefit; immunotherapy had not yet shown a clear survival benefit (analysis before the final MATTERHORN OS report), though durvalumab improved pCR.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12320486/")], tags=["Meta-analysis"])

LIN = E("Lin meta-analysis of perioperative immunotherapy", "perioperative immune checkpoint inhibitor with chemotherapy vs chemotherapy, resectable gastric or GOJ cancer", [
    "Meta-analysis of 4 trials (NEOSUMMIT-01 phase 2, n=108; DANTE phase 2/3, n=295; KEYNOTE-585, n=1007 including the FLOT cohort; MATTERHORN, n=948); 2358 patients (1176 vs 1182).",
    "Lin Y, Liao Y, Shen J. Addition of immunotherapy to perioperative chemotherapy for resectable gastric and gastroesophageal junction cancer: a meta-analysis of phase 2/3 trials. Front Immunol 2025;16:1692336."
    + sp(PL("Addition of immunotherapy to perioperative chemotherapy for resectable gastric and gastroesophageal junction cancer: a meta-analysis of phase 2/3 trials", "Lin", 2025, pmid=41346601, doi="10.3389/fimmu.2025.1692336")),
    ("Outcomes (immunotherapy with chemotherapy vs chemotherapy):", [
        "pCR RR 2.80 (95% CI 1.68-4.67), I2 68.5%; R0 RR 1.02 (0.99-1.05).",
        "EFS HR 0.76 (0.67-0.87), I2 0% (2 phase 3 trials, 1955 patients).",
        "OS HR 0.78 (0.61-0.99), I2 49.5% (OS data from before the final MATTERHORN analysis).",
        "PD-L1-positive: pCR RR 2.51 (1.69-3.72), EFS HR 0.74 (0.63-0.87); no benefit in PD-L1-negative. dMMR/MSI-H pCR RR 2.65 (1.20-5.85); pMMR/MSS pCR RR 2.27 (1.45-3.56), EFS not significant.",
    ]),
    "Toxicity: grade 3-5 treatment-related AEs RR 1.04 (0.98-1.10) (67.5% vs 65.0%); grade 3-5 immune-related AEs RR 2.88 (1.95-4.24) (9.1% vs 3.1%); serious AEs RR 1.14 (1.01-1.28).",
    "Conclusion: adding immune checkpoint inhibitors to perioperative chemotherapy improved pCR, EFS and OS with a generally manageable safety profile; the evidence base is small, OS immature and confirmation needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12672549/")], tags=["Meta-analysis"])

COCHRANE = E("Cochrane review with individual patient data (GE Adenocarcinoma Meta-analysis Group)", "perioperative chemotherapy (or chemoradiotherapy) vs primary surgery alone, resectable adenocarcinoma of the stomach, GOJ and lower oesophagus", [
    "Systematic review and meta-analysis of 14 randomised trials, 2422 eligible patients; individual patient data for 8 trials (1049 patients, 43.3%) and aggregate data for the other 6. Literature search to May 2011, so trials after 2011 (FLOT4 and others) are not included.",
    "Ronellenfitsch U, Schwarzbach M, Hofheinz R, et al; GE Adenocarcinoma Meta-analysis Group. Perioperative chemo(radio)therapy versus primary surgery for resectable adenocarcinoma of the stomach, gastroesophageal junction, and lower esophagus. Cochrane Database Syst Rev 2022, Issue 3: CD008107 (published 1 April 2022)."
    + sp(PL("Perioperative chemo(radio)therapy versus primary surgery for resectable adenocarcinoma of the stomach, gastroesophageal junction, and lower esophagus", "Ronellenfitsch", 2022, doi="10.1002/14651858.CD008107.pub2")),
    ("Outcomes:", [
        "OS HR 0.81 (95% CI 0.73-0.89) for perioperative chemotherapy vs surgery alone, i.e. a 19% relative and 9% absolute increase in 5-year survival.",
        "Higher R0 rates with perioperative chemotherapy (figure not read).",
        "Trend to larger benefit for GOJ tumours (and for chemoradiotherapy in oesophageal or GOJ tumours); significant age interaction, with larger benefit in younger patients and no survival advantage in the elderly. Subgroup HRs not read.",
    ]),
    "Toxicity: not read.",
    "Conclusion: perioperative chemotherapy improved survival compared with surgery alone in resectable gastroesophageal adenocarcinoma; the authors state it should be offered to all eligible patients.",
], read=[("Cochrane summary page", "https://www.cochrane.org/CD008107")], tags=["Meta-analysis", "Abstract only"])

# ============================================================== junctional: chemo vs chemo-RT

ESOPEC = E("ESOPEC (Germany; NCT02509286)", "perioperative FLOT vs preoperative chemoradiotherapy (CROSS) then surgery, resectable locally advanced oesophageal adenocarcinoma including junctional tumours (proportion of GOJ tumours not read)", [
    "Randomised open-label multicentre phase III; 438 patients (FLOT 221, CROSS 217); accrual Feb 2016 - Apr 2020. Primary endpoint: OS. FLOT 4 pre- and 4 postoperative 2-week cycles of fluorouracil 2600 mg/m2, leucovorin 200 mg/m2, oxaliplatin 85 mg/m2 and docetaxel 50 mg/m2 d1. CROSS: carboplatin AUC 2 and paclitaxel 50 mg/m2 weekly d1, 8, 15, 22, 29 with RT 41.4 Gy in 23 fractions of 1.8 Gy.",
    "Hoeppner J, Brunner T, Schmoor C, et al. Perioperative chemotherapy or preoperative chemoradiotherapy in esophageal cancer. N Engl J Med 2025;392(4):323-335."
    + sp(PL("Perioperative Chemotherapy or Preoperative Chemoradiotherapy in Esophageal Cancer", "Hoeppner", 2025, doi="10.1056/NEJMoa2409408")),
    ("Outcomes (FLOT vs CROSS), median follow-up 55 months:", [
        "3-year OS 57.4% (95% CI 50.1-64.0) vs 50.7% (43.5-57.5); HR for death 0.70 (0.53-0.92), p=0.01. Median OS 66 months (36-not estimable) vs 37 months (28-43). 5-year OS 50.6% vs 38.7% (as reported by ASCO Post).",
        "3-year PFS 51.6% (44.3-58.4) vs 35.0% (28.4-41.7); HR 0.66 (0.51-0.85).",
        "Pathological complete response 35/191 (about 18%) vs 24/180 (about 13%) (NCI Cancer Currents report of the ASCO 2024 presentation).",
    ]),
    "Toxicity: grade 3 or higher AEs 58.0% vs 50.0%; serious AEs 47.3% vs 41.8%. FLOT grade 3 or higher neutropenia 19.8%, diarrhoea 6.8%, leukopenia 6.3%, pneumonia 5.8%; CROSS leukopenia 9.7%, pneumonia 9.2%, pleural effusion 3.1%. 90-day postoperative mortality 3.1% vs 5.6%.",
    "Conclusion: perioperative FLOT improved survival compared with preoperative chemoradiotherapy followed by surgery in resectable oesophageal adenocarcinoma.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2025/01-january/perioperative-chemotherapy-vs-preoperative-chemoradiotherapy-in-resectable-locally-advanced-esophageal-carcinoma/"),
         ("FAU research database", "https://cris.fau.de/publications/336400821"),
         ("NCI Cancer Currents", "https://www.cancer.gov/news-events/cancer-currents-blog/2024/esophageal-cancer-flot-perioperative-chemotherapy")],
   tags=["Figures from a secondary report"])

ESOPEC_REC = E("ESOPEC recurrence patterns (secondary analysis)", "same comparison, resected patients only: 192/221 FLOT (86.9%) and 179/217 CROSS (82.5%)", [
    "Secondary analysis of recurrence patterns in resected patients of ESOPEC.",
    "Hoeppner J, et al. J Clin Oncol 2025 (title and volume not read)."
    + sp(PL("ESOPEC recurrence patterns perioperative chemotherapy versus preoperative chemoradiotherapy esophageal adenocarcinoma", "Hoeppner", 2025, doi="10.1200/JCO-25-00948")),
    ("Outcomes (FLOT vs CROSS), median follow-up 56 months:", [
        "Recurrence 81 vs 97 patients.",
        "Locoregional recurrence, 3-year cumulative incidence 20.2% vs 17.4%; HR 1.00 (95% CI 0.62-1.61), p=0.99 (local HR 1.03, 0.51-2.06; regional HR 0.89, 0.52-1.52).",
        "Distant recurrence, 3-year cumulative incidence 31.5% vs 47.2%; HR 0.59 (0.43-0.82), p=0.002.",
        "3-year RFS 54.5% vs 39.0%; HR 0.67 (0.51-0.89), p=0.005. 3-year OS (resected) 61.1% vs 55.9%; HR 0.71 (0.53-0.97), p=0.030.",
        "Death without recurrence at 3 years 6.6% vs 9.2%; HR 0.79 (0.38-1.65), p=0.53.",
    ]),
    "Conclusion: FLOT improved survival over CROSS through better systemic control (fewer distant recurrences), with similar locoregional control.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2025/07-july/esophageal-adenocarcinoma-recurrence-patterns-with-perioperative-chemotherapy-vs-preoperative-chemoradiotherapy/")],
   tags=["Figures from a secondary report"])

NEOAEGIS = E("Neo-AEGIS (Ireland/UK/Denmark/France/Sweden)", "perioperative chemotherapy (modified MAGIC, or FLOT from 2018) vs trimodality therapy (CROSS chemoradiotherapy then surgery), locally advanced adenocarcinoma of the oesophagus and OGJ", [
    "Randomised open-label phase 3, 24 centres in 5 countries; 377 randomised 24 Jan 2013 - 23 Dec 2020; ITT 362 (184 perioperative chemotherapy, 178 CROSS); target enrolment revised to 540 (70% reached). Primary endpoint: OS; non-inferiority margin 5% (HR 1.16). CROSS: 41.4 Gy in 23 fractions with weekly carboplatin AUC 2 and paclitaxel 50 mg/m2. Modified MAGIC: epirubicin 50 mg/m2 with cisplatin 60 mg/m2 or oxaliplatin 130 mg/m2, and 5-FU 200 mg/m2/day or capecitabine 625 mg/m2 twice daily, 3 pre- and 3 postoperative 3-week cycles. FLOT: 4 plus 4 two-week cycles (5-FU 2600 mg/m2, oxaliplatin 85, leucovorin 200, docetaxel 50 mg/m2); only 27/184 (15%) received FLOT. Tumour site: 249 (69%) oesophageal or AEG type I; AEG II 25% (perioperative) and 21% (CROSS); AEG III 8% and 8%.",
    "Reynolds JV, Preston SR, O'Neill B, et al. Trimodality therapy versus perioperative chemotherapy in the management of locally advanced adenocarcinoma of the oesophagus and oesophagogastric junction (Neo-AEGIS): an open-label, randomised, phase 3 trial. Lancet Gastroenterol Hepatol 2023;8(11):1015-1027."
    + sp(PL("Trimodality therapy versus perioperative chemotherapy in the management of locally advanced adenocarcinoma of the oesophagus and oesophagogastric junction (Neo-AEGIS): an open-label, randomised, phase 3 trial", "Reynolds", 2023, pmid=37734399, doi="10.1016/S2468-1253(23)00243-1")),
    ("Outcomes (perioperative chemotherapy vs CROSS), median follow-up 38.8 months (IQR 16.3-55.1):", [
        "Median OS 48.0 vs 49.2 months; 3-year OS 55% (95% CI 47-62) vs 57% (49-64); HR 1.03 (0.77-1.38), log-rank p=0.82 (upper bound at closure 1.38, above the margin).",
        "Median DFS 32.4 vs 24.0 months; HR 0.89 (0.68-1.17), p=0.41.",
        "pCR (ypT0N0) 4% vs 12%, OR 0.33 (0.14-0.81), p=0.012; major pathological response OR 0.21 (0.12-0.38), p less than 0.0001; R0 82% vs 96%, OR 0.21 (0.08-0.53), p=0.0003; ypN0 44% vs 60%, OR 0.52 (0.34-0.81), p=0.0035.",
    ]),
    "Toxicity: grade 3-4 neutropenia 27% vs 6%; diarrhoea 11% vs 0; pulmonary embolism 5% vs 5%. Clavien-Dindo III-V complications 11% vs 13%, p=0.56. Operative or 90-day mortality 3% (5/162) vs 2% (4/167). Treatment-related deaths 1 (1%) vs 3 (2%).",
    "Conclusion: survival was similar despite lower pathological response and R0 rates with perioperative chemotherapy; the trial was underpowered and incomplete, so non-inferiority was not established; the authors consider the data support continued clinical equipoise.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10567579")])

# ============================================================== adjuvant arm comparison within RESOLVE

RESOLVE_ADJ = E("RESOLVE: adjuvant SOX vs adjuvant CapOx", "8 cycles of adjuvant SOX vs 8 cycles of adjuvant CapOx after D2 gastrectomy, cT4a N+ M0 or cT4b Nany M0 gastric or GOJ adenocarcinoma (two of the three arms of RESOLVE, described in full in the perioperative chemotherapy box above)", [
    "Modified ITT: adjuvant SOX 340, adjuvant CapOx 345. Citations as in the RESOLVE entry above (Zhang, Lancet Oncol 2021; final report, Lancet Oncol).",
    ("Outcomes (adjuvant SOX vs adjuvant CapOx):", [
        "3-year DFS 56.5% (95% CI 51.0-61.7) vs 51.1% (45.5-56.3); HR 0.86 (0.68-1.07), p=0.17; non-inferior (margin HR 1.33). Median follow-up 40.6 months.",
        "Final report, median follow-up 62.8 months: 5-year OS 61.0% (55.3-66.2) vs 52.1% (46.3-57.5), HR 0.77 (0.61-0.98), p=0.033; 5-year DFS 50.8% (45.2-56.2) vs 45.8% (40.2-51.2), HR 0.86 (0.69-1.06).",
    ]),
    "Toxicity: grade 3 or higher AEs 19% vs 17%; neutropenia 8% vs 12%; serious AEs 3% vs 3%.",
    "Conclusion: adjuvant SOX was non-inferior to adjuvant CapOx for DFS and improved 5-year OS in this trial.",
], read=[("ASCO Post 2021", "https://ascopost.com/articles/2021/07-july/perioperative-or-postoperative-oxaliplatins-1-vs-postoperative-oxaliplatincapecitabine-for-locally-advanced-gastric-cancer/"),
         ("INCa Nota Bene bulletin (final report)", "https://cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-91/tra203/perioperative-or-postoperative-adjuvant-oxaliplatin-with-s-1-versus-adjuvant-oxaliplatin-with-capecitabine-in-patients-with-locally-advanced-gastri")],
   tags=["Figures from a secondary report", "Abstract only"])

BOXES = [
    (P, "after:Neoadjuvant_chemotherapy",
     "Perioperative and neoadjuvant chemotherapy: newer randomised trials", "",
     [FLOT4, PRODIGY, RESOLVE, JCOG0501, ST03, DRAGON4, RESONANCE, PETRARCA, INNOVATION, RAMSES]),
    (P, "after:Neoadjuvant_chemotherapy",
     "Perioperative immunotherapy", "",
     [MATTERHORN, KN585, DANTE]),
    (P, "after:Neoadjuvant_chemotherapy",
     "Perioperative chemotherapy and immunotherapy: meta-analyses", "",
     [ANJUM, LIN, COCHRANE]),
    (P, "after:Neoadjuvant_Chemo_versus_neoadjuvant_Chemo-RT",
     "Junctional adenocarcinoma: perioperative chemotherapy vs preoperative chemoradiotherapy",
     "These trials enrolled adenocarcinoma of the oesophagus and the oesophagogastric junction (in Neo-AEGIS 69% were oesophageal or AEG type I; the junctional share in ESOPEC was not read).",
     [ESOPEC, ESOPEC_REC, NEOAEGIS]),
    (P, "after:Adjuvant_chemotherapy",
     "Adjuvant chemotherapy arm comparison within RESOLVE", "",
     [RESOLVE_ADJ]),
]

NAMES = {P: [
    "FLOT4-AIO (phase 2 and 3)", "PRODIGY (incl. updated OS)", "RESOLVE (incl. final report)", "JCOG0501",
    "UK MRC ST03", "DRAGON IV", "RESONANCE", "PETRARCA", "INNOVATION", "RAMSES/FLOT7",
    "MATTERHORN (incl. final OS)", "KEYNOTE-585 (incl. final)", "DANTE",
    "Anjum NMA", "Lin MA", "Cochrane IPD review (Ronellenfitsch)",
    "ESOPEC", "ESOPEC recurrence patterns", "Neo-AEGIS",
    "RESOLVE adjuvant SOX vs CapOx",
]}

UNREADABLE = [
    "KEYNOTE-585 final analysis (J Clin Oncol 2025): journal abstract not reachable; figures from the ASCO Post summary; main plus FLOT cohort results not read.",
    "MATTERHORN final paper (Lancet 2026): journal abstract not opened; figures from CancerNetwork and ASCO Post. NEJM 2025 abstract figures read only via the INCa literature watch.",
    "PubMed and Europe PMC were not reachable for record pages; PMIDs for the RESOLVE final report, ESOPEC recurrence analysis, DRAGON IV and JCOG0501 were seen only in search results and are left for lookup.",
    "DRAGON IV full paper (J Clin Oncol 2024): only abstract-level figures read; drug doses and author list not read.",
    "FLOT4 2019: OS p value and median follow-up not read (Lancet page not reachable).",
    "DANTE phase III part: recruitment completed, but no EFS or OS results found as of December 2026.",
]
