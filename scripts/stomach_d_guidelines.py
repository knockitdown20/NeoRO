"""Stomach chapter, guideline module (December 2026): the NeoRO page Stomach/Guidelines (orange guideline
boxes and a green synthesis box), an ASTRO 2025 doses-and-volumes box for Stomach/Resectable, a green
AJCC 8th edition box for Stomach/Staging and a pointer on Stomach/Overview.

Source: /mnt/project-files/neoro-notes/stomach/stomach_D_guidelines.md (23 December 2026). Every statement
and grade is as given in those notes; grades are shown exactly as printed. Merged by scripts/gen_stomach.py.
"""
from neoro_lib import E, G, HTML, a, wiki  # noqa: F401  (E kept for the shared module interface)
from stomach_common import PL, GR, refs, sp  # noqa: F401

GUIDE_LINK = wiki("Stomach/Guidelines", "Gastric cancer guidelines")
RESECT = wiki("Stomach/Resectable", "Resectable page")
STAGING = wiki("Stomach/Staging", "Staging page")

# ------------------------------------------------------------------ citations used more than once
ASTRO_CIT = ("Anker CJ, Arshad J, Cellini F, Dehal A, Dolan J, Gillett SR, Haddock MG, Haustermans K, Hong TS, Howell KJ, Jabbour SK, Kitano M, Lin C, Lloyd S, Peterson J, Roeder F, Smith GL, Stewart J, Tchelebi LT, Bradfield L, Willett CG. "
             "Radiation Therapy for Gastric Cancer: An ASTRO Clinical Practice Guideline. Pract Radiat Oncol 2026;16(2):119-141 (published online 17 November 2025). "
             + PL("Radiation Therapy for Gastric Cancer: An ASTRO Clinical Practice Guideline", "Anker", 2026,
                  pmid=41317985, doi="10.1016/j.prro.2025.10.010"))
ASTRO_PMC = a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13080797/", "PMC full text (PMC13080797)")
GC_SIDE = a("https://www.guidelinecentral.com/insights/mar-2026-radiationtherapygastriccancer-sidebyside/", "Guideline Central side-by-side ASTRO vs NCCN v2.2026 (March 2026)")

# ------------------------------------------------------------------ opening paragraph
OPENING = ("<p>NeoRO wrote this page in December 2026 because the wikibook has no gastric cancer guidelines page. "
           "The recommendations below are summarised in NeoRO's words, with grades exactly as printed in the source read; "
           "where only a news summary or a secondary report could be read, the box says so. "
           "The orange boxes are ordered by importance for radiotherapy. Trial details are on the " + RESECT
           + " and the AJCC 8th edition staging is on the " + STAGING + ".</p>")

# ------------------------------------------------------------------ synthesis (notes section J)
SYNTH = HTML("top",
    "<h4>Where the guidelines agree and differ on radiotherapy</h4><ul>"
    "<li><b>Resectable gastric cancer, Western standard:</b> perioperative FLOT (ESMO 2026 [I, A], as summarised; NCCN; ASTRO strong, high quality; NICE \"offer\" chemotherapy before and after surgery). "
    "Perioperative durvalumab plus FLOT: preferred in ESMO 2026 [I, A] (as summarised); preferred in NCCN v2.2026, category 1 for high and 2B for low PD-L1 expression; "
    "ASTRO conditional (moderate) for perioperative immunotherapy in MSS cT3-4 and/or N+ disease; ARS \"usually appropriate\" (8); recommended by NICE TA1160 (June 2026). "
    "East Asia differs: JGCA 2025 makes no clear recommendation on neoadjuvant chemotherapy; KGCA is conditional for DOS or SOX, not FLOT; CSCO 2023 gives SOX Grade I for clinical stage III.</li>"
    "<li><b>Preoperative chemoradiotherapy (non-junctional gastric):</b> ESMO 2026 only if unsuitable for FLOT (TOPGEAR negative); ASTRO strong (moderate) for patients who are not candidates for FLOT, ECF or ECX (GEJ or upper/middle-third tumours) and conditional for borderline resectable disease; "
    "NCCN category 2B (per the Eom 2025 review); KGCA investigational; JGCA does not address it; CSCO Grade I (45-50.4 Gy) only for tumours invading the EGJ (clinical stage III).</li>"
    "<li><b>Junction (Siewert II/III):</b> ESMO 2025 interim update and ESMO 2026 prefer perioperative chemotherapy (FLOT) over CROSS-type chemoradiotherapy after ESOPEC; NICE (2018) offers chemotherapy or chemoradiotherapy; "
    "the Japanese EGJ summit 2023 gives a weak recommendation for perioperative chemotherapy or neoadjuvant chemoradiotherapy.</li>"
    "<li><b>Adjuvant chemoradiotherapy:</b> ESMO (2022 recommendations, carried into the Pan-Asian adaptation): after adequate D2 R0 resection it \"should not be given\" [I, D], nor after peri- or postoperative chemotherapy [I, E]; can be considered after less than D2 [I, C]; individual decision after R1 [IV, C]. "
    "NCCN category 2A after less than D2 or R1/R2 resection (fluoropyrimidine, then chemoradiotherapy, then fluoropyrimidine). "
    "ASTRO conditional for patients unfit for multiagent chemotherapy (moderate), after less than D2 dissection (low) and after R1-2 resection (expert opinion). "
    "ARS \"usually appropriate\" after adjuvant chemotherapy for pT2N1 (7) and with a focal positive margin (8), \"usually not appropriate\" after FLOT in non-responders (3). "
    "CSCO Grade I (45-50.4 Gy) after less than D2 (1A) and R1/R2 (2A). KGCA conditional against; JGCA omits it; NICE: \"consider chemotherapy or chemoradiotherapy after surgery\" if no chemotherapy was given before surgery.</li>"
    "<li><b>Definitive chemoradiotherapy for inoperable non-metastatic disease:</b> ASTRO strong (low quality), 45-50.4 Gy; NCCN \"may be considered\"; ARS definitive CRT M (5) vs induction chemotherapy then CRT A (7); ESMO 2026 [III, B] for OGJ adenocarcinoma (as summarised).</li>"
    "<li><b>Palliative radiotherapy:</b> ASTRO strong for bleeding (moderate) and pain (low), conditional for obstruction, 1-10 fractions with BED10 14.4-39 Gy; JGCA 2025 haemostatic RT weakly recommended (C); "
    "ESMO 2026 for dysphagia, bleeding or painful metastases (ungraded in the summary); NCCN EBRT \"may be used\"; NICE has no specific gastric palliative RT recommendation (stents or surgery for gastric outlet obstruction).</li>"
    "<li><b>Dose:</b> 45 Gy in 25 fractions is the standard pre- or postoperative dose (ASTRO strong, high quality); NCCN 45-50.4 Gy in 25-28 fractions; ARS 45 Gy in 25 fractions with an optional 9-10 Gy in 5 fractions boost for close or positive margins; CSCO 45-50.4 Gy.</li>"
    "</ul>")

# ------------------------------------------------------------------ ASTRO 2025/2026
ASTRO = G("top", "ASTRO 2025 (2026 issue): radiation therapy for gastric cancer", [
    ("Perioperative chemotherapy (KQ1):", "recommended for resectable cT2-4 and/or N+ gastric cancer; FLOT is recommended over ECF or ECX.", "Strong; quality High (both)"),
    ("Preoperative chemoradiotherapy (KQ1):", "\"For patients with cT2-4 and/or N+ resectable gastric cancer who are not candidates for perioperative chemotherapy with FLOT, ECF, or ECX, preoperative chemoradiation with concurrent 5-FU or capecitabine is recommended.\" The remark limits this to GEJ or upper/middle-third tumours.", "Strong; quality Moderate"),
    ("Borderline resectable (KQ1):", "for patients at risk of R1 or R2 resection, adding preoperative chemoradiation with concurrent 5-FU or capecitabine is conditionally recommended (sequence chemotherapy, then chemoradiation, then surgery; same location limit).", "Conditional; quality Low"),
    ("Perioperative immunotherapy (KQ1):", "immunotherapy plus chemotherapy (FLOT preferred) for MSS/pMMR cT3-4 and/or N+ disease [Conditional; Moderate]; immunotherapy with or without chemotherapy for MSI-H/dMMR cT2-4 and/or N+ disease [Conditional; Low].", ""),
    ("After R0 resection and D2 lymphadenectomy (KQ1):", "for pT1N2-3, pT2N+ and/or pT3-4 any N, \"postoperative chemotherapy alone is recommended\" (fluoropyrimidine plus platinum preferred).", "Strong; quality Moderate"),
    ("Postoperative chemoradiotherapy (KQ1):", "conditionally recommended (concurrent 5-FU or capecitabine) for patients who are not candidates for perioperative or postoperative multiagent chemotherapy [Conditional; Moderate]; after less than D2 dissection, with or without chemotherapy [Conditional; Low]; after R1-2 resection, regardless of preoperative therapy [Conditional; Expert opinion].", ""),
    ("Definitive chemoradiotherapy (KQ2):", "for non-metastatic disease in patients who are not surgical candidates or decline surgery, with or without induction and/or consolidation systemic therapy [Strong; Low]; for RT-naive inoperable locoregional recurrence after gastrectomy [Conditional; Low].", ""),
    ("Palliative RT (KQ2):", "for bleeding and/or pain from the primary [Strong; Moderate for bleeding, Low for pain]; for obstruction [Conditional; Low]; re-irradiation for bleeding after prior RT [Conditional; Low].", ""),
    ("Metastatic disease (KQ2):", "\"For patients with de novo oligometastatic gastric cancer, metastasis-directed therapy to all metastatic lesions with systemic therapy is conditionally recommended\" (PET-CT and/or laparoscopy to exclude peritoneal disease) [Conditional; Low]; RT to the primary when the systemic burden is controlled [Conditional; Low].", ""),
    ("Dose (KQ3):", "pre- or postoperative chemoradiotherapy 45 Gy in 25 fractions [Strong; High]; definitive or locoregional-recurrence chemoradiotherapy 45-50.4 Gy in 25-28 fractions [Conditional; Low]; palliative 1-10 fractions with BED10 14.4-39 Gy [Strong; Moderate]. Volumes and full details are in the box on the " + RESECT + ".", ""),
    ("Volumes and technique (KQ3):", "preoperative chemoradiotherapy to the entire stomach, perigastric extension and regional nodes [Strong; High]; IMRT (including VMAT) or 3D-CRT [Strong; High], with 4D-CT and/or respiratory motion management and daily IGRT when IMRT/VMAT is used.", ""),
    ("All patients:", "\"Multidisciplinary evaluation and decision-making are recommended for all patients\" (abstract).", ""),
], ASTRO_CIT + ". The first ASTRO gastric guideline, developed with ASCO, ESTRO and SSO and endorsed by the American Radium Society, ESTRO, RANZCR and SSO; systematic review 2001 to mid-2025. "
   "Grades: strength Strong or Conditional; quality of evidence High, Moderate, Low or Expert opinion (modified Delphi, at least 75% agreement, at least 90% for expert opinion). "
   "Full text read at " + ASTRO_PMC + "; also the " + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/gastric-cancer-gl", "ASTRO guideline page")
   + " and " + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer", "ASTRO press release (18 November 2025)")
   + ". Per-recommendation consensus percentages, the grade of the postoperative-volume recommendation and the OAR constraint table were not read.")

# ------------------------------------------------------------------ ESMO 2026
ESMO2026 = G("top", "ESMO 2026: gastric and oesophageal cancer (grades from a news summary, unverified)", [
    ("Role of RT:", "if unsuitable for FLOT, preoperative chemoradiotherapy then surgery (grade not given in the summary); ESOPEC (FLOT favoured over CROSS-type CRT) and TOPGEAR (no survival benefit from adding preoperative CRT to perioperative chemotherapy) are cited as evidence. Adjuvant CRT for gastric cancer is not mentioned in the summary read.", ""),
    ("Definitive chemoradiotherapy:", "for locally advanced unresectable OGJ adenocarcinoma or patients unfit for or unwilling to have surgery.", "[III, B]"),
    ("Palliative RT:", "for dysphagia, bleeding or painful metastases.", "no grade given"),
    ("Adjuvant nivolumab:", "for selected PD-L1-positive patients with residual disease after R0 resection following CRT.", "[I, B]"),
    ("Perioperative chemotherapy:", "perioperative FLOT plus radical surgery for resectable locally advanced GOAC (cT2 or higher, or cN+, M0). Benefit for cT2N0 is debated (no recommendation); a published correspondence on D-FLOT for cT2N0 could not be read. For localised MSI-H/dMMR disease, non-operative management is not established as routine.", "[I, A]"),
    ("Perioperative immunotherapy:", "durvalumab added to perioperative FLOT, then durvalumab maintenance, preferred where available; without durvalumab, FLOT remains recommended. The summary phrased this for oesophageal/OGJ adenocarcinoma; the wording for gastric cancer was not verified.", "[I, A]"),
    ("Surgery:", "D2 gastrectomy in high-volume centres [II, A]; laparoscopic surgery in expert hands [II, B].", ""),
    ("Early cancer:", "in carefully selected stage I, endoscopic or surgical resection alone may be curative; ESD preferred for appropriate early gastric tumours.", "[III, B]"),
    ("Staging:", "clinical examination, endoscopy and CT of thorax, abdomen and pelvis [V, A]; diagnostic laparoscopy with or without peritoneal washings for resectable candidates for perioperative chemotherapy [III, B]; FDG-PET for oesophagectomy candidates but not routinely for gastric cancer [III, D]; 6-10 biopsies for advanced and 1-2 for early lesions [IV, B]; MDT for all decisions [IV, A].", ""),
    ("Biomarkers:", "HER2, PD-L1 and CLDN18.2 [I, A]; MSI-H/dMMR for immunotherapy selection [II, A].", ""),
    ("Advanced disease (brief):", "platinum-fluoropyrimidine doublet, oxaliplatin preferred [I, A]; HER2-positive: zanidatamab plus tislelizumab plus chemotherapy where available, otherwise trastuzumab-chemotherapy plus pembrolizumab if CPS 1 or more [I, A]; HER2-negative PD-L1-positive: nivolumab (CPS 5 or more), pembrolizumab (CPS 1 or more) or tislelizumab (TAP 5% or more), each [I, A]; CLDN18.2-positive (at least 75% moderate/strong membranous staining) HER2-negative: zolbetuximab plus platinum-fluoropyrimidine [I, A]; MSI-H: immunotherapy plus chemotherapy [II, A]. Routine gastrectomy gives no survival advantage in metastatic disease (REGATTA; RENAISSANCE showed no OS benefit).", ""),
    ("Follow-up:", "at least 5 years; clinical review, endoscopy and imaging about every 3 months for 2 years, then every 6 months; survival benefit of routine follow-up not established.", "[IV, B]"),
], "Al-Batran SE, Bencivenga M, Crosby T, Dinis-Ribeiro M, Huguet F, Lordick F, Lorenzen S, Martinez-Ciarpaglini C, Obermannova RL, Piessen G, Shitara K, Smyth E, van Grieken NCT, Zaanan A, Ducreux M; ESMO Guidelines Committee. "
   "Gastric and oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2026;37(12):1585-1602 (epub 15 October 2026). "
   + PL("Gastric and oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up", "Al-Batran", 2026, pmid=42880714, doi="10.1016/j.annonc.2026.09.015")
   + ". Replaces the ESMO gastric (2022) and oesophageal (2022) guidelines. Grades: [level of evidence I-V, grade of recommendation A-E]. "
   "The full text was refused, so every recommendation and grade above is from a news summary (" + a("https://oncodaily.com/gastrointestinal-oncology/gastric-cr-esmo-26-guide", "OncoDaily")
   + ") and has not been verified at the full text. Also read: " + a("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42880714&resultType=core&format=json", "Europe PMC record") + " (citation only) and "
   + a("https://www.medthority.com/guidelines/gastric-cancer/gastric-and-oesophageal-cancer-esmo-clinical-practice-guideline-for-diagnosis-treatment-and-follow-up/", "Medthority summary page") + " (scope).")

# ------------------------------------------------------------------ Pan-Asian ESMO 2024
PANASIA = G("top", "Pan-Asian adapted ESMO guideline 2024 (carries the ESMO 2022 gastric recommendations)", [
    ("Postoperative RT after R0 resection (6b):", "\"post-operative RT has no added benefit and should not be given\".", "[I, D]"),
    ("After peri- or postoperative chemotherapy (6c):", "\"the addition of post-operative RT has no added benefit and should not be given\".", "[I, E]"),
    ("No appropriate D2 lymphadenectomy (6d):", "\"adjuvant CRT can be considered\".", "[I, C]"),
    ("R1 resection (6e):", "\"adjuvant RT or CRT might be considered as an individual recommendation, but is not standard\".", "[IV, C]"),
    ("Palliative RT:", "\"Radiotherapy can be considered for patients with metastatic disease for symptom control\" (text, ungraded). Preoperative CRT and junctional RT were not in the portion read.", ""),
    ("Perioperative chemotherapy (5a):", "\"should be considered for selected patients\" (softened from ESMO 2022 after 5 of 10 societies rejected the original); the ESMO 2022 recommendation of perioperative therapy for stage IB-III was deleted because upfront D2 surgery with adjuvant chemotherapy remains standard in East Asia. Triplet candidates: FLOT or DOS [II, A].", "[I, A]"),
    ("Adjuvant chemotherapy (6a):", "for stage II or higher after surgery without preoperative chemotherapy (narrowed from stage IB or higher in ESMO 2022); doublet fluoropyrimidine plus oxaliplatin or docetaxel for 6 months; S-1 for 1 year accepted in East Asia after D2; CAPOX, SOX or S-1 plus docetaxel for stage III.", "[I, A]"),
    ("Surgery (4b, 4c):", "D2 resection in a high-volume surgical centre [II, B]; endoscopic or surgical resection alone for selected very early (stage IA) tumours [III, B].", ""),
    ("Staging (3c, 3d):", "CT thorax/abdomen/pelvis and upper GI endoscopy [V, A]; FDG-PET-CT not routinely recommended [III, C]; diagnostic laparoscopy and peritoneal washings recommended for resectable candidates for perioperative chemotherapy [III, B]; TNM recorded according to the AJCC/UICC 8th edition [IV, A].", ""),
    ("Biomarkers (2c):", "HER2 [I, A; ESCAT I-A]; PD-L1 CPS [I, A]; MSI-H/dMMR [II, A; ESCAT I-B]; CLDN18.2 \"may be examined, if available\" [I, A; ESCAT I-A].", ""),
    ("Advanced disease (brief):", "platinum plus fluoropyrimidine, oxaliplatin preferred [I, A]; nivolumab plus chemotherapy for CPS 5 or more [I, A]; pembrolizumab plus chemotherapy considered [II, A]; trastuzumab plus chemotherapy for HER2-positive [I, A]; second line ramucirumab plus paclitaxel [I, A].", ""),
], "Shitara K, Fleitas T, Kawakami H, et al. Pan-Asian adapted ESMO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with gastric cancer. ESMO Open 2024;9(2):102226. "
   + PL("Pan-Asian adapted ESMO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with gastric cancer", "Shitara", 2024, pmid=38458658, doi="10.1016/j.esmoop.2023.102226")
   + ". ESMO and the Japanese Society of Medical Oncology with Asian societies; recommendations numbered as in ESMO 2022. Grades: [level of evidence I-V, grade of recommendation A-E]; ESCAT for biomarkers. "
   "Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10937212", "PMC") + " (the last about 20,000 characters not read). "
   "The ESMO 2022 gastric guideline itself (Lordick F, Carneiro F, Cascinu S, et al. Ann Oncol 2022) could not be read (publisher refused; listed on the "
   + a("https://esmo.org/guidelines/gastrointestinal-cancers/gastric-cancer", "ESMO guideline page") + "); it is superseded by ESMO 2026.")

# ------------------------------------------------------------------ ESMO 2025 interim update
ESMO2025 = G("top", "ESMO 2025 interim update: locally advanced oesophageal and OGJ adenocarcinoma", [
    ("Junctional adenocarcinoma:", "\"Recent phase III data have demonstrated that perioperative ChT should be the preferred approach for most patients\" (perioperative FLOT preferred over CROSS-type neoadjuvant CRT, following ESOPEC).", "graded recommendations not read"),
    ("Historical (ESMO 2019 gastric eUpdate, superseded):", "perioperative FLOT for resectable gastric and GEJ cancer of stage IB or higher.", "[I, A]; ESMO-MCBS A"),
], "Obermannova RL, Leong T; ESMO Guidelines Committee. ESMO Clinical Practice Guideline interim update on the treatment of locally advanced oesophageal and oesophagogastric junction adenocarcinoma and metastatic squamous-cell carcinoma. ESMO Open 2025;10(2):104134."
   + sp(PL("ESMO Clinical Practice Guideline interim update on the treatment of locally advanced oesophageal and oesophagogastric junction adenocarcinoma and metastatic squamous-cell carcinoma", "Obermannova", 2025, doi="10.1016/j.esmoop.2025.104134"))
   + ". Superseded by ESMO 2026. Summary only read, at the " + a("https://esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers/clinical-practice-guideline-oesophageal-cancer/eupdate-oesophageal-cancer", "ESMO eUpdate page")
   + " and " + a("https://publications.petermac.org/Publications/4029", "Peter Mac publications record") + " (citation); the 2019 eUpdate at the "
   + a("https://esmo.org/guidelines/gastrointestinal-cancers/gastric-cancer/eupdate-gastric-cancer-treatment-recommendations", "ESMO gastric eUpdate page") + ".")

# ------------------------------------------------------------------ NCCN
NCCN = G("top", "NCCN Gastric Cancer, version 2.2026 (as summarised in secondary sources)", [
    ("Localised disease:", "perioperative systemic therapy is preferred for gastric adenocarcinoma (preoperative CRT is preferred only for oesophageal squamous-cell carcinoma) (NCCN 2026 conference summary).", ""),
    ("Perioperative durvalumab plus FLOT:", "\"a preferred perioperative systemic therapy\" for patients with high PD-L1 expression (category 1) and low PD-L1 expression (category 2B) (PD-L1 cut-off not stated in the source read); NCCN recommends considering the regimen for T2 disease. For comparison, NCCN Oesophageal/EGJ v4.2026 (16 September 2026) lists it as category 1 for EGJ adenocarcinoma with PD-L1 CPS 1 or more or TAP 1% or more.", ""),
    ("Neoadjuvant chemotherapy (v4.2024, per the Eom 2025 review):", "FLOT for cT2 or higher, any N; FOLFOX as an alternative.", "Category 1"),
    ("Preoperative CRT (v4.2024, per the Eom 2025 review):", "listed.", "Category 2B"),
    ("Postoperative treatment after upfront surgery:", "R0 pT2 N0 (and deep pT1b, per the page read): fluoropyrimidine, then fluoropyrimidine-based CRT, then fluoropyrimidine for selected patients; R0 pT3-4 any N, or any pT N+ with less than D2 dissection: fluoropyrimidine, then CRT, then fluoropyrimidine; R1: fluoropyrimidine-based CRT; R2: fluoropyrimidine-based CRT or palliative management. The Eom 2025 review gives adjuvant CRT as category 2A for less than D2 and/or R1/R2 resection.", ""),
    ("Adjuvant chemotherapy (v4.2024, per the Eom 2025 review):", "stage II/III after primary D2 surgery.", "Category 1"),
    ("Unresectable and palliative:", "CRT \"may be considered\" for locoregional surgically unresectable disease; palliative CRT \"may be considered\" for non-surgical candidates and metastatic disease; EBRT \"may be used\" for pain, obstruction or GI bleeding.", ""),
    ("RT planning:", "3D-CRT or IMRT; 4D-CT and/or motion management \"may be used when needed\"; cover the tumour bed, anastomoses, stumps and at-risk nodes by location and margin; gastric remnant by risk/benefit; 45-50.4 Gy (1.8 Gy/day) in 25-28 fractions; a higher boost dose may be considered for positive margins.", ""),
    ("Differences from ASTRO (per Guideline Central):", "ASTRO gives explicit dose and volume per setting, including palliative; ASTRO treats unresectable recurrence with curative-intent CRT whereas NCCN frames it as palliative; ASTRO covers the gastric remnant only for positive margins, NCCN by risk-benefit.", ""),
    ("Biomarkers:", "HER2, PD-L1, MMR/MSI and CLDN18.2, with broader molecular profiling when appropriate; HER2 can differ between primary and metastasis, so repeat biopsy or retesting may be considered.", ""),
], "National Comprehensive Cancer Network. NCCN Clinical Practice Guidelines in Oncology: Gastric Cancer, Version 2.2026 (January 2026). The NCCN PDF needs a log-in and was not read. Latest JNCCN summary: Ajani JA, D'Amico TA, Bentrem DJ, et al. Gastric Cancer, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology. J Natl Compr Canc Netw 2025;23(5):169-191. "
   + PL("Gastric Cancer, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology", "Ajani", 2025, pmid=40341199, doi="10.6004/jnccn.2025.0022")
   + " (citation and abstract only). Categories 1, 2A, 2B, 3. Read at: " + GC_SIDE + "; "
   + a("https://www.cancernetwork.com/view/experts-discuss-perioperative-durvalumab-plus-flot-in-gastric-gej-adenocarcinoma", "CancerNetwork (6 December 2026)") + "; "
   + a("https://oncodaily.com/new-paper-alert/nccn-2026-updates-gastric-esophageal", "OncoDaily NCCN 2026 conference summary") + "; "
   + a("https://www.ajmc.com/view/durvalumab-plus-flot-receives-upgrade-in-new-nccn-guidelines", "AJMC (Oesophageal/EGJ v4.2026)") + "; "
   + a("https://pubmed.ncbi.nlm.nih.gov/40341199/", "PubMed record") + ". All secondary reports.")

# ------------------------------------------------------------------ ARS AUC 2025
ARS = G("top", "American Radium Society appropriate use criteria 2025: locoregional gastric adenocarcinoma", [
    ("Variant 1 (neoadjuvant FLOT, surgery, no significant response, ypT3N2, TRG 4):", "adjuvant FLOT A (8; S; strong); adjuvant CRT with or without chemotherapy, or sandwich, U (3; S); switch chemotherapy U (3; L); adjuvant immunotherapy U (3; S).", ""),
    ("Variant 2 (cN0, uT3N0, Siewert III cardia):", "perioperative chemotherapy A (8; S); perioperative chemoimmunotherapy A (8; S); upfront surgery M (4); neoadjuvant CRT after induction chemotherapy M (4; S).", ""),
    ("Variant 3 (upfront surgery, pT2N1, R0):", "adjuvant chemotherapy A (8; S); adjuvant CRT after adjuvant chemotherapy, or sandwich, A (7; S); adjuvant chemoimmunotherapy M (4); observation U (3).", ""),
    ("Variant 4 (upfront surgery, pT2N1, extensive LVI/PNI, focal positive margin):", "adjuvant CRT after chemotherapy, or sandwich, A (8; S); adjuvant chemotherapy A (7); adjuvant chemoimmunotherapy U (3): \"adjuvant chemoradiation (slightly favored) and adjuvant chemotherapy are usually appropriate\".", ""),
    ("Variant 5 (cN+, medically inoperable):", "induction chemotherapy then CRT if no progression A (7); systemic therapy alone A (7); definitive CRT M (5); best supportive care U (3).", ""),
    ("RT details in the text (not rated):", "adjuvant 45 Gy in 25 fractions standard, optional 9-10 Gy in 5 fractions boost for close or positive margins; definitive 45-50.4 Gy with concurrent 5-FU; adjuvant CTV = tumour bed, duodenal stump, regional nodes, anastomosis, remnant stomach and 2 cm beyond the resection margins; PTV 0.5-1 cm; \"Paraesophageal nodes are included in the CTV for tumors of the GEJ\"; \"it is reasonable to favor IMRT when noting challenges with meeting dose constraints\". Neoadjuvant CRT is generally considered for patients unable to tolerate multiagent systemic therapy or at high risk of a margin-positive resection.", ""),
], "Tchelebi L (principal author), Jin Z, Attallah J, Abood G, Akselrod D, Anker CJ, Codipilly DC, Dozois E, Hallemeier CL, Jethwa KR, Kennedy T, Lee P, Ling DC, Miller ED, Newman NB, Sharma N, Small W Jr, Russo S. "
   "ARS Appropriate Use Criteria for Locoregional Gastric Adenocarcinoma, 2025 update (literature to 1 August 2025); website document, journal publication not stated. "
   "Ratings: RAND-UCLA modified Delphi, median 1-9 (U usually not appropriate 1-3; M may be appropriate 4-6; A usually appropriate 7-9); strength of evidence S strong, M moderate, L limited, EC expert consensus, EO expert opinion; no panel-disagreement flags printed. "
   "Full text read at " + a("https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/auc/WEBSITE_DOCUMENTLOCALIZED_GA.pdf", "ARS PDF")
   + ". Replaces the original ARS criteria (Kumar R, et al. Am J Clin Oncol 2022;45(9):391-402, not read) and the older ACR \"Resectable Stomach Cancer\" criteria (not read).")

# ------------------------------------------------------------------ NICE NG83
NICE = G("top", "NICE NG83 (England): oesophago-gastric cancer", [
    ("Radical treatment of gastric cancer:", "offer chemotherapy before and after surgery to people having radical surgical resection; consider a D2 lymph node dissection at curative gastrectomy.", "Offer / Consider [2018]"),
    ("After surgery:", "consider chemotherapy or chemoradiotherapy after surgery for people with gastric cancer who did not have chemotherapy before surgery with curative intent.", "Consider [2018]"),
    ("Junction:", "for localised oesophageal and gastro-oesophageal junction adenocarcinoma (excluding T1N0), offer chemotherapy before, or before and after, surgery, or chemoradiotherapy before surgery (pre-dates ESOPEC).", "Offer [2018]"),
    ("Staging:", "offer staging laparoscopy to all people with potentially curable gastric cancer; consider endoscopic ultrasound for gastric cancer only if it will help guide management; consider FDG PET-CT for gastric cancer only if metastatic disease is suspected and it will help guide management; offer FDG PET-CT for oesophageal and GEJ tumours (if suitable for radical treatment).", "[2018]"),
    ("HER2:", "offer HER2 testing for advanced (locally advanced unresectable, advanced or metastatic) oesophago-gastric adenocarcinoma.", "Offer [2018]"),
    ("Palliation:", "for gastric cancer, offer uncovered self-expanding metal stents or palliative surgery depending on fitness, prognosis and extent of disease [2018]; for oesophageal or GEJ cancer, offer stents or radiotherapy depending on dysphagia, nutrition, quality of life, performance status and prognosis [2018]; do not routinely offer EBRT after stenting, but consider it for prolonged post-interventional bleeding or a known bleeding disorder [2023]. No specific gastric palliative RT recommendation was read.", ""),
    ("Follow-up:", "do not offer routine clinical follow-up or routine radiological surveillance solely to detect recurrent disease.", "[2018]"),
    ("Durvalumab (TA1160, 3 June 2026):", "durvalumab \"can be used, within its marketing authorisation, as an option for\" neoadjuvant and adjuvant treatment with FLOT, then durvalumab alone adjuvant, for resectable gastric or GEJ adenocarcinoma (with a commercial arrangement).", ""),
], "National Institute for Health and Care Excellence. Oesophago-gastric cancer: assessment and management in adults. NICE guideline NG83. Published 2018; radiotherapy-after-stenting recommendations dated 2023; last reviewed 13 May 2026 (links to technology appraisals added, \"not a change in practice\"). "
   "NICE wording: \"offer\" for a strong and \"consider\" for a weaker recommendation; no letter grades. Read at the "
   + a("https://www.nice.org.uk/guidance/NG83/chapter/recommendations", "NICE recommendations page") + " and " + a("https://nice.org.uk/guidance/NG83", "NICE overview")
   + "; TA1160 read as " + a("https://www.nice.org.uk/guidance/ta1160/resources/durvalumab-with-chemotherapy-for-neoadjuvant-and-adjuvant-treatment-then-alone-for-adjuvant-treatment-of-resectable-gastric-or-gastrooesophageal-junction-adenocarcinoma-pdf-2973530746156741", "PDF") + ".")

# ------------------------------------------------------------------ JGCA 2025 (and 2021)
JGCA = G("top", "JGCA 2025 (7th edition, Japan): gastric cancer treatment guidelines", [
    ("Haemostatic RT (CQ15-2):", "for bleeding incurable advanced gastric cancer, \"radiation for the purpose of hemostasis is weakly recommended\", depending on condition and prognosis. No adjuvant or preoperative CRT recommendation was found in the text read.", "Weak; evidence C; consensus 100% (7/7)"),
    ("Neoadjuvant chemotherapy (CQ16-1):", "\"No clear recommendations can be made regarding neoadjuvant chemotherapy\"; S-1 plus cisplatin is a tentative standard for bulky nodal disease (phase II). Durvalumab/MATTERHORN was not mentioned in the text read.", "Evidence C; consensus 89.5% (17/19)"),
    ("Adjuvant chemotherapy:", "pStage II: 1 year of S-1; pStage III: S-1 conditionally recommended, combinations preferred (CapeOX, S-1 plus docetaxel, SOX; not compared head-to-head); ATTRACTION-5 showed no added effect of an immune checkpoint inhibitor with adjuvant chemotherapy. Stage IV after R0 resection (CQ16-2): adjuvant chemotherapy weakly recommended [evidence C; consensus 94.7%].", ""),
    ("Lymph node dissection:", "D2 generally for cN+ or cT2 or deeper; D1/D1+ for selected cT1N0; splenectomy/No.10 dissection strongly recommended against for tumours not invading the greater curvature [A]; omentectomy weakly recommended for cT3-T4 [C].", ""),
    ("EGJ cancer (CQ6):", "lower mediastinal dissection weakly recommended if oesophageal invasion is more than 2 cm, and upper/middle/lower mediastinal dissection if more than 4 cm [C]; No.16a2 para-aortic dissection weakly not recommended [C]; proximal gastrectomy weakly recommended [C].", ""),
    ("Minimally invasive surgery (CQ1):", "laparoscopic distal gastrectomy strongly recommended as a standard option [A]; laparoscopic total gastrectomy for advanced disease weakly recommended [C]; robotic surgery weakly recommended with surgeon and facility criteria [C].", ""),
    ("Endoscopic resection (CQ17):", "absolute indication: differentiated, non-ulcerated cT1a 2 cm or less (EMR or ESD); ESD extends to larger or ulcerated differentiated and some undifferentiated lesions (nodal risk less than 1%).", ""),
    ("Biomarkers (CQ13-1):", "HER2, CLDN18, PD-L1 (CPS) and MSI/dMMR should be measured before first-line therapy (new in the 7th edition, which also adds immune checkpoint inhibitors and zolbetuximab as first-line options).", ""),
    ("Conversion surgery (CQ5-2):", "not clearly recommended; JCOG2301 ongoing.", "Evidence C"),
    ("Previous edition (2021, 6th):", "radiotherapy is not mentioned in the guideline text; neoadjuvant chemotherapy: \"no consensus about introducing it into clinical practice in Japan\" (evidence B; vote 5/7).", ""),
], "Japanese Gastric Cancer Association. Japanese gastric cancer treatment guidelines 2025 (7th edition). Gastric Cancer 2026;29(2):271-299 (epub 22 January 2026; Japanese edition March 2025). "
   + PL("Japanese gastric cancer treatment guidelines 2025 (7th edition)", "Japanese Gastric Cancer Association", 2026, pmid=41569370, doi="10.1007/s10120-025-01698-4")
   + ". Recommendation strength with evidence strength A-D and consensus %. Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12956939/", "PMC")
   + " and the " + a("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1007/s10120-025-01698-4&resultType=core&format=json", "Europe PMC record") + ". "
   "Previous edition: Japanese Gastric Cancer Association. Japanese Gastric Cancer Treatment Guidelines 2021 (6th edition). Gastric Cancer 2023;26(1):1-25. "
   + PL("Japanese Gastric Cancer Treatment Guidelines 2021 (6th edition)", "Japanese Gastric Cancer Association", 2023, pmid=36342574, doi="10.1007/s10120-022-01331-8")
   + "; full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9813208", "PMC") + ".")

# ------------------------------------------------------------------ KGCA 2024
KGCA = G("top", "Korean Practice Guidelines for Gastric Cancer 2024 (KGCA and Korean societies)", [
    ("Adjuvant CRT (from secondary reviews):", "after less than D2 lymph node dissection and/or R1 resection; changed to conditional against after 2022.", "Conditional against"),
    ("Neoadjuvant CRT (from secondary reviews):", "investigational.", "Investigational"),
    ("Neoadjuvant chemotherapy (from secondary reviews):", "conditional for DOS and SOX; FLOT \"should not be adopted without further evidence\".", "Conditional for"),
    ("Adjuvant chemotherapy (from secondary reviews):", "stage II/III (S-1, XELOX).", "Strong for"),
    ("Laparoscopic surgery (from secondary reviews):", "for all early and advanced gastric cancer except T4b and bulky nodes.", ""),
    ("D1+ dissection (statement 17):", "\"D1+ dissection can be performed during surgery for EGC (cT1N0) patients in terms of survival outcomes\".", "Low / Strong for"),
    ("Sentinel node navigation surgery (statement 18):", "\"could be considered\" for cT1N0 tumours 3 cm or less.", "Moderate / Conditional for"),
    ("Endoscopic resection:", "recommended for well or moderately differentiated tubular or papillary EGC within the classical criteria [Moderate / Strong for]; ESD or gastrectomy for expanded criteria [Moderate / Strong for]; \"could be cautiously considered\" for poorly differentiated or poorly cohesive lesions [Low / Conditional for].", ""),
    ("Staging imaging:", "MPR images in addition to axial images for MDCT staging [Low / Strong for]; FDG PET/CT as an additional supplementary tool during staging [Low / Conditional for].", ""),
    ("Biomarkers (descriptive):", "HER2 IHC 3+ positive, 2+ needs ISH; PD-L1 assay-dependent (22C3 CPS 1 or more; 28-8 CPS 5 or more); \"CLDN18.2 positivity is defined as\" at least 75% of tumour cells with moderate-to-strong membranous staining.", ""),
], "Kim IH, Kang SJ, Choi W, et al.; Development Working Group for the Korean Practice Guideline for Gastric Cancer 2024 Task Force Team. Korean Practice Guidelines for Gastric Cancer 2024: An Evidence-based, Multidisciplinary Approach (Update of 2022 Guideline). J Gastric Cancer 2025;25(1):5-114. "
   + PL("Korean Practice Guidelines for Gastric Cancer 2024: An Evidence-based, Multidisciplinary Approach (Update of 2022 Guideline)", "Kim", 2025, pmid=39822170, doi="10.5230/jgc.2025.25.e11")
   + ". GRADE: evidence High/Moderate/Low/Very low; recommendation Strong for, Conditional for, Conditional against, Strong against, Investigational. "
   "Full text partly read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11739648/", "PMC") + " and " + a("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11739648/fullTextXML", "Europe PMC full text")
   + " (first 120,000 characters only). The first five lines were beyond that limit and are taken from the Eom 2025 review (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11739642", "PMC")
   + ") and Yun JH, Choi YY, Cheong JH. Cancer Res Treat 2025;57(3):621-634" + sp(PL("", "Yun", 2025, pmid=39901705, doi="10.4143/crt.2024.1222"))
   + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12263232", "PMC") + "; its table gives the KGCA 2022 values).")

# ------------------------------------------------------------------ CSCO 2023
CSCO = G("top", "CSCO 2023 (China): gastric cancer", [
    ("Neoadjuvant CRT, tumours invading the EGJ (cT3-4aN+M0, clinical stage III):", "\"Neoadjuvant chemoradiotherapy: DT 45-50.4 Gy (concurrent 5-fluorouracil, platinum or taxanes)\"; neoadjuvant RT alone if unsuitable for chemotherapy [Grade III, 2B].", "Grade I, evidence 1B"),
    ("Adjuvant CRT, pT2-4 N any M0, R0 without D2:", "\"Adjuvant chemoradiotherapy: DT 45-50.4 Gy (concurrent fluoropyrimidine)\".", "Grade I, evidence 1A"),
    ("Adjuvant CRT, R1/R2:", "45-50.4 Gy with concurrent fluoropyrimidine; MDT discussion [Grade II].", "Grade I, evidence 2A"),
    ("Resectable but unsuitable for surgery:", "\"chemoradiotherapy can be considered as an alternative choice\" (ungraded). Palliative RT, RT for unresectable disease and RT volumes were not in the text read.", ""),
    ("EGJ, stage II and III:", "neoadjuvant chemotherapy (stage II: I, 1B; stage III: I, 1A) or neoadjuvant CRT (I, 1B), then D2 and adjuvant chemotherapy; upfront D2 with adjuvant chemotherapy (II, 1B).", ""),
    ("Non-EGJ, stage II and III:", "D2 with adjuvant chemotherapy (I, 1A); stage III also neoadjuvant chemotherapy, D2 and adjuvant chemotherapy (I, 1A; raised from level III to I). Neoadjuvant regimens for non-EGJ stage III: SOX (I, 1A); DOS, FLOT4 (II, 1B).", ""),
    ("cIVA (cT4bN any M0) resectable:", "neoadjuvant chemotherapy, multivisceral resection and adjuvant chemotherapy (II, 2A) or neoadjuvant CRT (II, 2B).", ""),
    ("Adjuvant chemotherapy regimens:", "stage II XELOX or S-1 (I, 1A); stage III XELOX or SOX (I, 1A).", ""),
    ("Surgery and early cancer:", "D2 gastrectomy (I, 1A); EMR/ESD for suitable cT1aN0M0 (I, 1B); non-radical EMR/ESD must be re-operated (I, 1A).", ""),
    ("Diagnosis:", "diagnostic laparoscopy with peritoneal washings (II, 1B); HER2 for all gastric adenocarcinoma (I, 1A); MSI/dMMR for all new cases (I, 1B); PD-L1 for patients scheduled for PD-1/PD-L1 inhibitors (II, 2A); Claudin18.2 (III, 2B).", ""),
], "Wang FH, Zhang XT, Tang L, et al. The Chinese Society of Clinical Oncology (CSCO): Clinical guidelines for the diagnosis and treatment of gastric cancer, 2023. Cancer Commun (Lond) 2024;44(1):127-172. "
   + PL("The Chinese Society of Clinical Oncology (CSCO): Clinical guidelines for the diagnosis and treatment of gastric cancer, 2023", "Wang", 2024, pmid=38160327, doi="10.1002/cac2.12516")
   + ". Grades I (robust evidence, high accessibility), II (relatively strong evidence but lower consensus or accessibility), III (clinically practical, limited evidence); evidence categories 1A, 1B, 2A, 2B, 3. "
   "Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10794017", "PMC") + ". Predates perioperative immunotherapy; no English version of the 2024 or 2025 CSCO guideline was found.")

# ------------------------------------------------------------------ Japanese EGJ summit 2023
EGJ = G("top", "Japanese EGJ cancer guidelines: Upper GI Oncology Summit 2023", [
    ("Definition:", "GEJ adenocarcinoma generally regarded as Siewert type II, \"between 1 cm above and 2 cm below the esophagogastric junction\".", ""),
    ("Resectable advanced EGJ cancer (Medical Oncology CQ2):", "\"it is weakly recommended to provide perioperative chemotherapy or neoadjuvant chemoradiotherapy\"; upfront surgery with adjuvant chemotherapy is \"acceptable\", as for advanced gastric cancer.", "Weak (vote 33% strong, 65% weak); evidence C"),
    ("Adjuvant CRT:", "CRITICS and CALGB 80101 discussed without a recommendation (few EGJ patients, poor completion of adjuvant CRT).", ""),
    ("Lymph node dissection (Surgery CQ1, CQ2):", "dissect the lower mediastinal and suprapancreatic stations for tumours with 2-4 cm oesophageal invasion [weak; D; 90% agreement]; similar extent for cT2 or deeper regardless of histology [weak; D; 92%].", ""),
    ("Approach (Surgery CQ3):", "thoracoscopic or robotic preferred over open oesophagectomy when a transthoracic approach is indicated.", "Weak; C; 77%"),
], "Kitagawa Y, Matsuda S, Gotoda T, et al. Clinical practice guidelines for esophagogastric junction cancer: Upper GI Oncology Summit 2023. Gastric Cancer 2024;27(3):401-425. "
   + PL("Clinical practice guidelines for esophagogastric junction cancer: Upper GI Oncology Summit 2023", "Kitagawa", 2024, pmid=38386238, doi="10.1007/s10120-023-01457-3")
   + ". Japan Esophageal Society and JGCA. Strong/weak recommendation, evidence A-D, panel agreement %. Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11016517/", "PMC") + ". Predates ESOPEC.")

# ------------------------------------------------------------------ ASCO 2026 (advanced only)
ASCO = G("top", "ASCO 2026: immunotherapy and targeted therapy for advanced gastroesophageal cancer", [
    ("Biomarkers:", "test PD-L1, dMMR/MSI-H, HER2 and CLDN18.2 promptly, without delaying treatment while awaiting results; TAP and CPS both acceptable.", ""),
    ("First line, pMMR/MSS HER2-negative:", "PD-L1 1 or more: immunotherapy plus doublet chemotherapy; PD-L1 less than 1 and CLDN18.2-positive: zolbetuximab; both positive: shared decision-making; doublet chemotherapy alone if no actionable biomarker.", ""),
    ("HER2-positive (living version 2026.1.2):", "PD-L1 1 or more: a HER2-targeting antibody plus immunotherapy with fluoropyrimidine-platinum chemotherapy (Rec 3.1); PD-L1 less than 1: HER2-targeting antibody plus chemotherapy (Rec 3.2); trastuzumab where zanidatamab is contraindicated or unavailable.", "Evidence moderate; strength strong (both)"),
    ("dMMR/MSI-H and later lines:", "immunotherapy alone or with doublet chemotherapy; second line ramucirumab plus paclitaxel, T-DXd for HER2-positive.", ""),
], "Shah MA, Kennedy EB, Deighton D, et al. Immunotherapy and Targeted Therapy for Advanced Gastroesophageal Cancer: ASCO Guideline Update. J Clin Oncol 2026;44(12) (published 26 February 2026). "
   + PL("Immunotherapy and Targeted Therapy for Advanced Gastroesophageal Cancer: ASCO Guideline Update", "Shah", 2026, pmid=41747202, doi="10.1200/JCO-25-02958")
   + "; living version 2026.1.2: Shah MA, Marzalik JS, Kennedy EB, et al. J Clin Oncol, published online 17 August 2026"
   + sp(PL("Immunotherapy and targeted therapy for advanced gastroesophageal cancer: ASCO Living Guideline, version 2026.1.2", "Shah", 2026, doi="10.1200/JCO-26-01944"))
   + ". Abstract read at " + a("https://vivo.weill.cornell.edu/display/pubid41747202", "Weill Cornell VIVO") + "; summaries at "
   + a("https://ascopost.com/articles/2026/03-march/new-first-line-targeted-therapy-recommendations-among-updated-asco-guidance-on-gastroesophageal-cancer-management/", "ASCO Post (March 2026)") + " and "
   + a("https://www.onclive.com/view/asco-guideline-update-broadens-first-line-treatment-options-for-her2-gastroesophageal-cancer", "OncLive (August 2026)")
   + ". ASCO has no guideline on localised gastric cancer or gastric radiotherapy; it co-developed the ASTRO 2025 guideline.")

# ------------------------------------------------------------------ Eom 2025 comparative review
EOM = G("top", "Comparative review of five guidelines (Eom 2025): KGCA 2024, JGCA 2021, CSCO 2023, NCCN v4.2024, ESMO 2024", [
    ("Neoadjuvant CRT:", "CSCO Grade I for EGJ cancer (cT3-4aN+M0); NCCN category 2B; KGCA investigational; ESMO no recommendation (\"remains undefined\"); JGCA not addressed.", ""),
    ("Adjuvant CRT:", "CSCO Grade I (inadequate D2 or R1/R2); NCCN category 2A (less than D2 and/or R1/R2); ESMO Grade D (less than D2 or R1); KGCA conditional against (less than D2 and/or R1); JGCA omitted.", ""),
    ("Neoadjuvant chemotherapy:", "NCCN category 1 FLOT (cT2 or higher, any N; FOLFOX alternative); ESMO Grade A FLOT (cT2 or higher, any N); CSCO Grade I SOX for clinical stage III (DOS, FLOT Grade II); KGCA conditional for DOS and SOX, FLOT \"should not be adopted without further evidence\"; JGCA no clear recommendation.", ""),
    ("Adjuvant chemotherapy, stage II/III:", "CSCO Grade I; NCCN category 1 (after primary D2); ESMO Grade A (stage IB or higher); KGCA strong for; JGCA recommended.", ""),
    ("D2 dissection for T2-T4 or T1N+:", "KGCA strong for; CSCO Grade I; NCCN 2A (experienced surgeon); ESMO Grade B (experienced surgeon only).", ""),
    ("Laparoscopic gastrectomy:", "KGCA and CSCO: all early and advanced cancers except T4b and bulky nodes; JGCA: early cancer, no clear recommendation for advanced; NCCN: early and advanced by experienced surgeons, not T4b or bulky N2; ESMO: minimally invasive surgery only by experienced surgeons.", ""),
    ("Endoscopic resection and splenectomy:", "endoscopic resection (absolute indications) recommended by all five; prophylactic splenectomy: KGCA strong against, NCCN and CSCO not recommended, JGCA weak recommendation only for greater-curvature invasion.", ""),
    ("Biomarkers and advanced disease:", "HER2 IHC 3+ or IHC 2+/ISH+ for trastuzumab; PD-L1 CPS 5 or more (nivolumab) and CPS 1 or more (pembrolizumab); MSI-H/dMMR anti-PD-1 regardless of PD-L1; CLDN18.2 at least 75% moderate-strong membranous staining for zolbetuximab (KGCA, ESMO); platinum-fluoropyrimidine plus nivolumab for CPS 5 or more first line and ramucirumab plus paclitaxel second line in all five.", ""),
], "Eom SS, Ryu KW, Han HS, Kong SH. A Comprehensive and Comparative Review of Global Gastric Cancer Treatment Guidelines: 2024 Update. J Gastric Cancer 2025;25(1):153-176. "
   + PL("A Comprehensive and Comparative Review of Global Gastric Cancer Treatment Guidelines: 2024 Update", "Eom", 2025, pmid=39822173, doi="10.5230/jgc.2025.25.e10")
   + ". A secondary comparison: grades as reported by the review. \"ESMO 2024\" is the living version 1.4 (September 2024) of the ESMO 2022 guideline; NCCN version 4.2024 was accessed 1 December 2024. "
   "Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11739642", "PMC") + " (first 100,000 of 120,000 characters).")

# ------------------------------------------------------------------ Stomach/Resectable: ASTRO doses and volumes
ASTRO_DOSE = G("after:Guidelines", "ASTRO 2025 gastric RT guideline: doses and volumes", [
    ("Pre- or postoperative CRT dose:", "45 Gy in 25 fractions with concurrent 5-FU or capecitabine.", "Strong; quality High"),
    ("Preoperative CRT volume:", "the entire stomach, perigastric extension and regional lymph nodes.", "Strong; quality High"),
    ("Postoperative CRT volume:", "tumour bed, anastomoses and regional lymph nodes.", "recommended (grade not read)"),
    ("Gastric remnant:", "\"inclusion of the gastric remnant is conditionally recommended for positive margins only\".", "Conditional; quality Low"),
    ("Technique:", "\"IMRT (including VMAT) or 3-D CRT is recommended\"; with IMRT/VMAT, 4D-CT and/or respiratory motion management with daily IGRT is appropriate. Planning goal in Table 7, for example 95% of the PTV receiving at least 95% of the prescription (OAR constraint table not read).", "Strong; quality High"),
    ("Definitive CRT (unresectable, inoperable or declines surgery):", "45-50.4 Gy in 25-28 fractions.", "Conditional; quality Low"),
    ("RT-naive locoregional recurrence:", "45-50.4 Gy in 25-28 fractions.", "Conditional; quality Low"),
    ("Palliative dose:", "\"regimens of 1-10 fractions with a BED range of 1440-3900 cGy10\" (BED10 14.4-39 Gy; examples listed by Guideline Central: 8 Gy in 1, 20 Gy in 5, 30 Gy in 10 fractions).", "Strong; quality Moderate"),
    ("Palliative volume:", "GTV plus a PTV margin; whole-stomach CTV plus margin if the GTV is not discernible; 3D-CRT or IMRT/VMAT preferred over 2D.", "Conditional; quality Moderate"),
    ("Re-irradiation for bleeding:", "1-10 fractions with BED10 14.4-28 Gy (examples listed by Guideline Central: 8 Gy in 1, 15 Gy in 5, 20 Gy in 10 fractions).", "Conditional; quality Low"),
    ("Other guidelines, for comparison:", "NCCN 45-50.4 Gy (1.8 Gy/day) in 25-28 fractions, higher boost dose may be considered for positive margins, gastric remnant by risk/benefit; ARS 2025 45 Gy in 25 fractions with an optional 9-10 Gy in 5 fractions boost for close or positive margins, adjuvant CTV including the duodenal stump, remnant stomach and 2 cm beyond the resection margins, PTV 0.5-1 cm, para-oesophageal nodes for GEJ tumours; CSCO 2023 45-50.4 Gy.", ""),
], ASTRO_CIT + ". Grades: strength Strong or Conditional; quality of evidence High, Moderate, Low or Expert opinion. Full text read at " + ASTRO_PMC
   + "; palliative examples from " + GC_SIDE + " (secondary). All gastric guidelines are on the NeoRO page " + GUIDE_LINK + ".")

# ------------------------------------------------------------------ Stomach/Staging: AJCC 8th edition
AJCC8 = HTML("after:Current_Staging",
    "<h4>AJCC 8th edition (2017): the current AJCC staging for gastric cancer</h4>"
    "<p>The section below shows the AJCC 7th edition (2009). The AJCC 8th edition (chapter 17, Stomach) is still the current AJCC staging for gastric cancer: the ACS/AJCC \"Current staging system 2026\" lists Stomach as 8th edition, and there is no Version 9 stomach chapter (Version 9 exists only for neuroendocrine tumours of the stomach, 2024). "
    "UICC TNM 8th edition (2016) uses the same categories, and the JGCA describes the Japanese Classification of Gastric Carcinoma 15th edition as identical to UICC TNM 8th.</p>"
    "<p><b>What changed from the 7th edition (as read):</b></p><ul>"
    "<li>T, N and M categories are unchanged from the 7th edition (per Lin et al., J Cancer 2020).</li>"
    "<li>Separate stage groupings: new clinical (cTNM) and post-neoadjuvant (ypTNM) groupings alongside the pathological (pTNM) one. They were developed from National Cancer Database (NCDB) 2004-2009 data: 5-year survival cStage I 56.77%, IIA 47.39%, IIB 33.1%, III 25.9%, IV 5.0%; ypStage I 74.2%, II 46.3%, III 19.2%, IV 11.6%; c-index 0.81 (95% CI 0.79-0.83) for cStage and 0.80 (95% CI 0.73-0.87) for ypStage (In H, et al. Gastric Cancer 2018;21(1):1-9"
    + sp(PL("The newly proposed clinical and post-neoadjuvant treatment staging classifications for gastric adenocarcinoma for the AJCC staging", "In", 2018, doi="10.1007/s10120-017-0765-y")) + ").</li>"
    "<li>Pathological stage groups: some T1-T3 N3b tumours were upstaged; T4a N3a moved from IIIC to IIIB, and T4b N0 and T4a N2 from IIIB to IIIA, so stage IIIA and IIIB counts rose and IIIC fell (In H et al., NCDB validation).</li>"
    "<li>Junction rule: tumours involving the oesophagogastric junction (OGJ) with the epicentre more than 2 cm into the proximal stomach are staged as stomach; cardia cancers not involving the OGJ are staged as stomach; tumours involving the OGJ with the epicentre within 2 cm of the proximal stomach (2 cm or less in the AJCC oesophagus slides; less than 2 cm in the ICCR figure) are staged as oesophageal cancer. "
    "The AJCC slides flag this as a change that \"awaits genomic confirmation\". ICCR: \"Pretreatment tumour epicentre/tumour location information should be used as the tumour site if available\". "
    "(The 7th edition is recorded as having staged tumours within 5 cm of the junction that extended into the oesophagus as oesophageal; NeoRO did not re-read that rule.)</li></ul>"
    "<p><b>T and N categories (pTNM, 8th edition):</b> T1 invades lamina propria, muscularis mucosae or submucosa (T1a lamina propria or muscularis mucosae; T1b submucosa); T2 muscularis propria; T3 subserosal connective tissue without invasion of the visceral peritoneum or adjacent structures; T4a serosa (visceral peritoneum); T4b adjacent structures or organs. N0 no regional nodes; N1 1-2; N2 3-6; N3a 7-15; N3b 16 or more. M1 distant metastasis.</p>"
    "<p><b>Pathological stage groups (pTNM; M0 unless stated):</b></p><ul>"
    "<li>0: Tis N0</li><li>IA: T1 N0</li><li>IB: T1 N1; T2 N0</li><li>IIA: T1 N2; T2 N1; T3 N0</li>"
    "<li>IIB: T1 N3a; T2 N2; T3 N1; T4a N0</li><li>IIIA: T2 N3a; T3 N2; T4a N1; T4a N2; T4b N0</li>"
    "<li>IIIB: T1 N3b; T2 N3b; T3 N3a; T4a N3a; T4b N1; T4b N2</li><li>IIIC: T3 N3b; T4a N3b; T4b N3a; T4b N3b</li><li>IV: any T, any N, M1</li></ul>"
    "<p><b>Clinical stage groups (cTNM, new in the 8th edition):</b> 0 Tis N0 M0; I cT1-2 N0; IIA cT1-2 N1-3; IIB cT3-4a N0; III cT3-4a N1-3; IVA cT4b M0; IVB any T, any N, M1. "
    "The N category of stage IVA is not given here because the sources read disagree (one lists cT4b N1-3, while the JGCA table leaves it unclear); the AJCC manual itself was not read.</p>"
    "<p><b>Post-neoadjuvant stage groups (ypTNM, new in the 8th edition; M0 unless stated):</b> I ypT1-2 N0, ypT1 N1; II ypT3-4a N0, ypT2-3 N1, ypT1-2 N2, ypT1 N3; III ypT4b N0, ypT4a-4b N1, ypT3-4b N2, ypT2-4b N3; IV any T, any N, M1.</p>"
    "<p><b>Validation:</b> on 12,041 NCDB patients (2004-2008) the c-index was 0.719 for the 8th and 0.720 for the 7th edition; the authors concluded that \"The 8th edition is valid for U.S. populations, showing clear separation of data with preservation of group order\" (In H, et al. Ann Surg Oncol 2017;24(12):3683-3691"
    + sp(PL("Validation of the 8th Edition of the AJCC TNM Staging System for Gastric Cancer using the National Cancer Database", "In", 2017, pmid=28895113))
    + "). In 7,191 patients from two Chinese centres the c-index was 0.730 (7th) vs 0.736 (8th), with 5-year OS by 8th edition IIIA 56.2%, IIIB 38.7%, IIIC 25.1% (7th edition 61.6%, 47.5%, 30.3%); c-index 0.752 for the 8th edition in a Western external cohort (IMIGASTRIC, n=465) (Lin JX, et al. J Cancer 2020, "
    + a("https://doi.org/10.7150/jca.36891", "doi:10.7150/jca.36891") + ").</p>"
    "<p><b>UICC TNM 9th edition (2025):</b> launched 3 July 2025, with implementation recommended from 1 January 2026. Stomach and oesophagus are not among the sites announced as changed, and the Royal College of Pathologists dataset appendix shows the gastric T and N categories unchanged as far as read (pN3b more than 15 nodes; ypT0 N0 if no residual tumour).</p>"
    "<p class=\"src\">Read at: " + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging system 2026 (facs.org PDF)") + "; "
    + a("https://www.cancer.gov/types/stomach/hp/stomach-treatment-pdq", "NCI PDQ Stomach Cancer Treatment") + " (pTNM tables); "
    + a("https://www.pathologyoutlines.com/topic/stomachstagingcarcinomas.html", "PathologyOutlines") + " (cTNM, pTNM, ypTNM); "
    + a("https://www.iccr-cancer.org/datasets/docs/iccr-stomach-tumsite", "ICCR stomach dataset") + "; "
    + a("https://ww2.facs.org/media/wjuhip30/esophagus-8th-ed.pdf", "AJCC oesophagus 8th edition slides") + "; "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7794192/table/onco13501-tbl-0002", "ypTNM table (The Oncologist 2020, doi:10.1634/theoncologist.2020-0022)") + "; "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9813208", "JGCA 6th edition Table 1") + "; "
    + a("https://mdanderson.elsevierpure.com/en/publications/the-newly-proposed-clinical-and-post-neoadjuvant-treatment-stagin", "In 2018 abstract") + "; "
    + a("https://pesquisa.bvsalud.org/ses/resource/pt/mdl-28895113", "In 2017 abstract") + "; "
    + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7150461/", "Lin 2020 full text") + "; "
    + a("https://www.uicc.org/news-and-updates/25-7-announcements/9th-edition-uicc-tnm-classification-malignant-tumours-now-available", "UICC announcement") + "; "
    + a("https://www.iccr-cancer.org/2025/09/15/9th-edition-of-the-uicc-tnm-cancer-staging-system/", "ICCR note") + "; "
    + a("https://www.rcpath.org/asset/87E3D976%2D1A65%2D4C5D%2D916B72C5664A36DA", "RCPath dataset Appendix A")
    + ". These are secondary reproductions of the AJCC tables; the AJCC manual and the TNM 9th edition book were not read.</p>")

# ------------------------------------------------------------------ Stomach/Overview pointer
OVERVIEW = HTML("after:Treatment_Overview",
    "<h4>Current guidelines (December 2026)</h4>"
    "<p>For resectable cT2 or higher and/or node-positive gastric cancer, the Western guidelines (ESMO 2026, NCCN v2.2026, ASTRO 2025, NICE NG83) recommend perioperative chemotherapy, with FLOT recommended by ESMO 2026 [I, A] and preferred by ASTRO, and durvalumab added to FLOT is listed as preferred by ESMO 2026 (as summarised) and NCCN v2.2026; "
    "in East Asia, upfront D2 gastrectomy with adjuvant chemotherapy remains standard (Pan-Asian ESMO adaptation 2024), and JGCA 2025 makes no clear recommendation on neoadjuvant chemotherapy. "
    "ASTRO 2025 recommends radiotherapy in selected settings: preoperative chemoradiation (45 Gy in 25 fractions) for patients who cannot receive perioperative chemotherapy, postoperative chemoradiation (conditional) after less than D2 dissection, R1-2 resection or when multiagent chemotherapy is not possible, definitive chemoradiation for patients who are not surgical candidates, and palliative RT for bleeding, pain or obstruction.</p>"
    "<p>All guidelines, with grades as printed, are on the NeoRO page " + GUIDE_LINK + "; ASTRO doses and volumes and the trials are on the " + RESECT + ".</p>")

# ------------------------------------------------------------------ module interface
PAGES = [(
    "Stomach/Guidelines", "Radiation Oncology/Stomach/Guidelines",
    "New NeoRO page: current gastric cancer guidelines. ASTRO 2025 (2026 issue) gastric RT guideline; ESMO 2026 gastric and oesophageal (grades from a news summary); Pan-Asian ESMO 2024; ESMO 2025 interim OGJ update; NCCN v2.2026 (secondary sources); American Radium Society appropriate use criteria 2025; NICE NG83 and TA1160; JGCA 2025 (7th edition) and 2021; KGCA 2024; CSCO 2023; Japanese EGJ summit 2023; ASCO 2026 advanced disease; Eom 2025 comparative review; with a synthesis of where they agree and differ on radiotherapy",
    [OPENING, SYNTH,
     '<h2 id="ASTRO">ASTRO: radiation therapy for gastric cancer</h2>', ASTRO,
     '<h2 id="ESMO_2026">ESMO 2026</h2>', ESMO2026,
     '<h2 id="Pan-Asian_ESMO">Pan-Asian adapted ESMO guideline 2024</h2>', PANASIA,
     '<h2 id="ESMO_2025_OGJ">ESMO 2025 interim update (junction)</h2>', ESMO2025,
     '<h2 id="NCCN">NCCN</h2>', NCCN,
     '<h2 id="ARS">American Radium Society appropriate use criteria</h2>', ARS,
     '<h2 id="NICE">NICE (England)</h2>', NICE,
     '<h2 id="JGCA">JGCA (Japan)</h2>', JGCA,
     '<h2 id="KGCA">KGCA (Korea)</h2>', KGCA,
     '<h2 id="CSCO">CSCO (China)</h2>', CSCO,
     '<h2 id="EGJ_summit">Japanese EGJ cancer guidelines</h2>', EGJ,
     '<h2 id="ASCO">ASCO (advanced disease)</h2>', ASCO,
     '<h2 id="Comparative_review">Comparative review of guidelines</h2>', EOM],
)]

BOXES = [
    ("Stomach/Resectable", None, None, None, [ASTRO_DOSE]),
    ("Stomach/Staging", None, None, None, [AJCC8]),
    ("Stomach/Overview", None, None, None, [OVERVIEW]),
]

NAMES = {
    "Stomach/Resectable": ["ASTRO 2025 doses and volumes"],
    "Stomach/Staging": ["AJCC 8th edition"],
    "Stomach/Overview": ["pointer to guidelines"],
}

UNREADABLE = [
    "ESMO 2026 gastric and oesophageal CPG (Ann Oncol 2026;37(12):1585-1602): full text refused (publisher, PubMed, Guideline Central, TUM portal); recommendations and grades from the OncoDaily news summary only, unverified; the D-FLOT cT2N0 correspondence also refused",
    "ESMO 2022 gastric CPG (Lordick et al.): full text refused; recommendations taken from the Pan-Asian adaptation",
    "ESMO 2025 interim OGJ update (ESMO Open 2025;10(2):104134): only the ESMO eUpdate summary read; graded recommendations not read",
    "NCCN Gastric Cancer v2.2026: PDF needs a log-in; JNCCN v2.2025 abstract only; preoperative CRT category 2B taken from the Eom 2025 review of NCCN v4.2024",
    "KGCA 2024: PMC text capped at 120,000 characters; neoadjuvant, adjuvant and RT statements taken from secondary reviews",
    "ASTRO 2025 gastric guideline: grade of the postoperative-volume recommendation, per-recommendation consensus and the OAR constraint table not read",
    "NICE: NG83 main page and TA1160 main page refused (recommendations page and TA1160 PDF read)",
    "ASCO 2026 advanced gastroesophageal guideline: PubMed and JCO pages refused; abstract via Weill Cornell record only",
    "AJCC 8th edition clinical stage IVA: N category differs between the sources read; AJCC manual not accessible",
    "ESTRO ACROP 2021 upper GI nodal delineation guideline (Valentini et al.): citation only, abstract not read",
]
