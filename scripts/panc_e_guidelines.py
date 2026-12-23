"""Pancreas chapter, guideline module (December 2026): orange guideline boxes for Pancreas/Guidelines and a pointer on
Pancreas/Resectable.

Source: /home/claude/notes/pancreas_E_guidelines.md (agent E and a second pass, 23 December 2026; copy in
neoro-notes/pancreas/). Grades are shown exactly as printed at the source read. The ASTRO 2026 grades and doses printed
only in secondary reports are NOT shown. Merged by gen_pancreas.py.
"""
from neoro_lib import G, HTML, a, wiki
from panc_common import PL, GR, refs

P = "Pancreas/Guidelines"
RES = wiki("Pancreas/Resectable", "Resectable disease page")
UNRES = wiki("Pancreas/Unresectable", "Unresectable disease page")


def sp(x):
    return " " + x if x else ""


# ------------------------------------------------------------------ supporting papers
PREOPANC = GR("Versteijne 2022, J Clin Oncol (PREOPANC long-term)", "Neoadjuvant Chemoradiotherapy Versus Upfront Surgery for Resectable and Borderline Resectable Pancreatic Cancer: Long-Term Results of the Dutch Randomized PREOPANC Trial", "Versteijne", 2022, pmid=35084987)
PREOPANC20 = GR("Versteijne 2020, J Clin Oncol (PREOPANC)", "Preoperative Chemoradiotherapy Versus Immediate Surgery for Resectable and Borderline Resectable Pancreatic Cancer: Results of the Dutch Randomized Phase III PREOPANC Trial", "Versteijne", 2020, pmid=32105518)
ESPAC5 = GR("Ghaneh 2023, Lancet Gastroenterol Hepatol (ESPAC-5)", "Immediate surgery compared with short-course neoadjuvant gemcitabine plus capecitabine, FOLFIRINOX, or chemoradiotherapy in patients with borderline resectable pancreatic cancer (ESPAC5): a four-arm, multicentre, randomised, phase 2 trial", "Ghaneh", 2023, doi="10.1016/S2468-1253(22)00348-X")
A021501 = GR("Katz 2022, JAMA Oncol (A021501)", "Efficacy of Preoperative mFOLFIRINOX vs mFOLFIRINOX Plus Hypofractionated Radiotherapy for Borderline Resectable Adenocarcinoma of the Pancreas: The A021501 Phase 2 Randomized Clinical Trial", "Katz", 2022, pmid=35834226)
LAP07 = GR("Hammel 2016, JAMA (LAP07)", "Effect of Chemoradiotherapy vs Chemotherapy on Survival in Patients With Locally Advanced Pancreatic Cancer Controlled After 4 Months of Gemcitabine With or Without Erlotinib: The LAP07 Randomized Clinical Trial", "Hammel", 2016, pmid=27139057)
CONKO007 = GR("Fietkau 2025, J Clin Oncol (CONKO-007)", "Benefit of Chemoradiotherapy Versus Chemotherapy After Induction Therapy for Conversion of Unresectable Into Resectable Pancreatic Cancer: The Randomized CONKO-007 Trial", "Fietkau", 2025, pmid=40802908)
RTOG0848 = GR("Abrams 2026, J Clin Oncol (RTOG 0848)", "Adjuvant Chemotherapy ± Chemoradiotherapy for Adenocarcinoma of the Pancreatic Head: Results of the Radiotherapy Random Assignment of NRG Oncology/RTOG 0848", "Abrams", 2026, pmid=42456089)
PRODIGE24 = GR("Conroy 2018, N Engl J Med (PRODIGE 24)", "FOLFIRINOX or Gemcitabine as Adjuvant Therapy for Pancreatic Cancer", "Conroy", 2018)
ESPAC4 = GR("Neoptolemos 2017, Lancet (ESPAC-4)", "Comparison of adjuvant gemcitabine and capecitabine with gemcitabine monotherapy in patients with resected pancreatic cancer (ESPAC-4): a multicentre, open-label, randomised, phase 3 trial", "Neoptolemos", 2017, doi="10.1016/S0140-6736(16)32409-6")
EORTC = GR("Smeenk 2007, Ann Surg (EORTC 40891 long-term)", "Long-term survival and metastatic pattern of pancreatic and periampullary cancer after adjuvant chemoradiation or observation: long-term results of EORTC trial 40891", "Smeenk", 2007, pmid=17968163)
ESPAC1 = GR("Neoptolemos 2004, N Engl J Med (ESPAC-1)", "A randomized trial of chemoradiotherapy and chemotherapy after resection of pancreatic cancer", "Neoptolemos", 2004)
SCALOP = GR("Mukherjee 2013, Lancet Oncol (SCALOP)", "Gemcitabine-based or capecitabine-based chemoradiotherapy for locally advanced pancreatic cancer (SCALOP): a multicentre, randomised, phase 2 trial", "Mukherjee", 2013, pmid=23474363)
JASPAC = GR("Uesaka 2016, Lancet (JASPAC 01)", "Adjuvant chemotherapy of S-1 versus gemcitabine for resected pancreatic cancer: a phase 3, open-label, randomised, non-inferiority trial (JASPAC 01)", "Uesaka", 2016, pmid=27265347)
PREP02 = GR("Unno 2025, Ann Surg (Prep-02/JSAP-05)", "Neoadjuvant Chemotherapy With Gemcitabine and S-1 Versus Upfront Surgery for Resectable Pancreatic Cancer: Results of the Randomized Phase II/III Prep-02/JSAP05 Trial", "Unno", 2025, pmid=40235447)
GOODMAN = GR("Goodman 2012, Int J Radiat Oncol Biol Phys (RTOG CTV consensus)", "Radiation therapy oncology group consensus panel guidelines for the delineation of the clinical target volume in the postoperative treatment of pancreatic head cancer", "Goodman", 2012, pmid=22483737)

# ------------------------------------------------------------------ intro
INTRO = HTML("top",
    "<h4>Pancreatic cancer guidelines: December 2026 update</h4>"
    "<p>The orange boxes below give current guidelines relevant to radiotherapy, newest first, with grades exactly as printed at the source read. "
    "Trial details are on the " + RES + " and the " + UNRES + ".</p>"
    "<p><b>Where the guidelines differ (as read):</b></p><ul>"
    "<li>Adjuvant chemoradiotherapy: ESMO 2023 recommends against it outside trials [I, E]; ASCO (2016-2019) says it may be offered for R1 and/or node-positive disease after 4-6 months of chemotherapy; "
    "the ASTRO 2026 abstract conditionally recommends RT after resection; NICE NG85 makes no adjuvant CRT recommendation. RTOG 0848 (2026) did not improve overall survival overall, with benefit limited to node-negative patients in an interaction analysis.</li>"
    "<li>Neoadjuvant therapy for resectable disease: ESMO 2023 and NICE NG85 only within trials; ASCO says it may be offered; JPS 2022 suggests gemcitabine + S-1 (weak); ASTRO 2026 conditionally recommends preoperative RT.</li>"
    "<li>Borderline resectable: ASTRO 2026 recommends preoperative RT; ESMO 2023 suggests induction chemotherapy followed by chemoradiotherapy case by case [III, B]; NICE NG85 only within trials.</li>"
    "<li>Locally advanced: ASTRO 2026 recommends definitive RT after multiagent chemotherapy; ESMO 2023 lists chemotherapy with or without chemoradiotherapy [III, B]; JPS 2022 gives chemoradiotherapy and chemotherapy alone equal weak recommendations.</li>"
    "<li>Elective nodal irradiation: ASTRO 2026 recommends elective coverage of at-risk regions; ESTRO ACROP 2021 does not recommend elective nodal irradiation for CRT or SBRT in locally advanced disease; ASTRO 2019 recommended GTV plus a small margin for SBRT.</li></ul>"
    "<p><b>Not shown:</b> NCCN Pancreatic Adenocarcinoma Version 4.2026 (Ko AH, et al. J Natl Compr Canc Netw 2026;24(10)"
    + sp(PL(None, "Ko", 2026, pmid=42869082, doi="10.6004/jnccn.2026.0046"))
    + ") could not be read here; consult " + a("https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1455", "NCCN") + " directly. "
    "The Japan Pancreas Society 2025 synopsis could not be read; the 2022 version is shown.</p>")

# ------------------------------------------------------------------ ASTRO 2026 (abstract wording only)
ASTRO2026 = G("top", "ASTRO 2026: radiation therapy for pancreatic cancer", [
    ("All patients:", "multidisciplinary evaluation and decision-making.", "Recommended"),
    ("Resectable, non-metastatic:", "RT in the preoperative and in the postoperative setting.", "Conditionally recommended"),
    ("Borderline resectable:", "preoperative RT." + refs(PREOPANC, ESPAC5, A021501), "Recommended"),
    ("Locally advanced:", "definitive RT." + refs(LAP07, CONKO007), "Recommended"),
    ("Fractionation:", "preoperative RT with conventional fractionation or moderate hypofractionation; postoperative RT with conventional fractionation; definitive RT with conventional fractionation, with emerging evidence for dose escalation with SBRT or moderate hypofractionation.", ""),
    ("Adaptive RT:", "for dose-escalated SBRT.", "Recommended"),
    ("Target volumes:", "elective coverage of at-risk anatomic regions for preoperative, postoperative and definitive RT.", "Recommended"),
    ("Local recurrence:", "RT if not previously irradiated (recommended); reirradiation in previously irradiated patients (conditionally recommended).", ""),
    ("Palliation:", "palliative RT for bleeding, pain and obstruction.", "Recommended"),
    ("Oligometastatic or oligoprogressive disease:", "RT to metastases, and to the primary if not previously treated with definitive local therapy.", "Conditionally recommended"),
], "Chuong MD, Jethwa KR, Ludmir E, Narang A, Reyngold M, et al. (chair Chang DT). Radiation therapy for pancreatic cancer: an ASTRO clinical practice guideline. Pract Radiat Oncol 2026;16(6):598-625"
   + sp(PL(None, "Chuong", 2026, pmid=42580553, doi="10.1016/j.prro.2026.07.002"))
   + ". Developed in collaboration with ASCO, ESTRO, RANZCR and SSO; web-posted August 2026; replaces ASTRO 2019. "
   "Recommendations as worded in the abstract, read at " + a("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016/j.prro.2026.07.002%22&format=json&resultType=core", "Europe PMC")
   + " and the " + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2026/astro-updates-guideline-on-radiation-therapy-for-pancreatic-cancer", "ASTRO news release")
   + ". The full text, with strength, quality of evidence, consensus and dose tables, could not be read here, so those are not shown. "
   "Supporting papers are trials the guideline is reported to cite. Guideline page: " + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/pancreatic-cancer-gl", "ASTRO") + ".")

# ------------------------------------------------------------------ ESMO 2023
ESMO2023 = G("top", "ESMO 2023: pancreatic cancer", [
    ("Resectable, neoadjuvant therapy:", "not recommended outside clinical trials.", "[II, E]"),
    ("Adjuvant chemotherapy:", "6 months strongly recommended [I, A]; mFOLFIRINOX for ECOG 0-1 [I, A; ESMO-MCBS v1.1: A]; gemcitabine + capecitabine if not eligible [I, B; ESMO-MCBS v1.1: A]; gemcitabine or 5-FU/folinic acid for frail patients [I, B]." + refs(PRODIGE24, ESPAC4), ""),
    ("Adjuvant chemoradiotherapy:", "not recommended and should not be given after surgery outside a clinical trial." + refs(EORTC, ESPAC1), "[I, E]"),
    ("Borderline resectable:", "induction therapy recommended over upfront surgery if no trial [II, A]; induction FOLFIRINOX or gemcitabine + nab-paclitaxel, followed by chemoradiotherapy on a case-by-case basis and surgery, is suggested [III, B]; chemoradiotherapy with capecitabine may be considered after induction chemotherapy [III, C]; surgical exploration after induction if fit, not progressing and CA 19-9 falling [III, A]." + refs(PREOPANC20, ESPAC5, A021501), ""),
    ("Locally advanced:", "re-evaluate resectability every 2-3 months [III, A]; conversion strategy with up to 6 months of FOLFIRINOX or gemcitabine + nab-paclitaxel [I, B]; algorithm: induction chemotherapy with or without chemoradiotherapy [III, B]; arterial resection not recommended outside expert centres [IV, D]." + refs(LAP07, CONKO007), ""),
    ("Not covered:", "no SBRT, oligometastatic or palliative RT recommendation.", ""),
], "Conroy T, Pfeiffer P, Vilgrain V, Lamarca A, Seufferlein T, O'Reilly EM, Hackert T, Golan T, Prager G, Haustermans K, Vogel A, Ducreux M, on behalf of the ESMO Guidelines Committee. "
   "Pancreatic cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2023;34(11):987-1002"
   + sp(PL("Pancreatic cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up", "Conroy", 2023, pmid=37678671, doi="10.1016/j.annonc.2023.08.009"))
   + ". Grades: [level of evidence I-V, grade of recommendation A-E]. Read as the accepted pre-proof; wording closely paraphrased. "
   "The ESMO Express Updates of 2025 (NALIRIFOX) and 2026 (daraxonrasib) concern systemic therapy only. " + a("https://esmo.org/guidelines/gastrointestinal-cancers/pancreatic-cancer", "ESMO page") + ".")

# ------------------------------------------------------------------ ASTRO 2019 (superseded, kept for its grades)
ASTRO2019 = G("top", "ASTRO 2019: radiation therapy for pancreatic cancer (replaced by ASTRO 2026)", [
    ("Adjuvant:", "conventionally fractionated RT with chemotherapy for select high-risk patients (positive nodes and margins) [Conditional; Low; 92%]; adjuvant SBRT only within a trial or registry [Strong; Very low; 100%]; CRT after 4-6 months of systemic chemotherapy [Strong; Moderate; 92%]; 4500-5400 cGy in 180-200 cGy fractions with 5-FU-based chemotherapy [Strong; Moderate; 85%].", ""),
    ("Resectable:", "neoadjuvant therapy.", "Conditional; Low; 92%"),
    ("Borderline resectable or locally advanced suitable for downstaging:", "neoadjuvant chemotherapy then conventionally fractionated CRT [Conditional; Moderate; 85%] or multifraction SBRT [Conditional; Low; 77%]; RT after 2-6 months of chemotherapy [Strong; Moderate; 92%]; CRT 4500-5040 cGy [Conditional; Low; 92%]; SBRT 3000-3300 cGy in 600-660 cGy fractions, with a simultaneous boost up to 4000 cGy to the tumour-vessel interface considered [Conditional; Moderate; 100%].", ""),
    ("Locally advanced not suitable for downstaging:", "chemotherapy followed by CRT, dose-escalated CRT or multifraction SBRT [Conditional; Low; 85%]; definitive RT if no progression after 4-6 months or more of chemotherapy [Strong; Moderate; 85%]; CRT 5040-5600 cGy in 175-220 cGy fractions [Conditional; Low; 100%]; SBRT 3300-4000 cGy in 660-800 cGy fractions [Strong; Moderate; 100%].", ""),
    ("Target volumes:", "resected head cancer: NRG (RTOG) consensus CTV [Strong; Moderate; 100%]; SBRT: GTV plus a small margin, no routine elective nodes [Strong; High]; definitive conventionally fractionated CRT: elective nodal irradiation [Conditional; Moderate; 83%]." + refs(GOODMAN), ""),
    ("Technique:", "4DCT or other motion assessment, motion management for SBRT, daily IGRT (fiducials and volumetric imaging for SBRT), multiphase contrast CT, IMRT/VMAT.", "Strong"),
    ("Palliation:", "RT to the primary or selected metastases for symptom control.", "Strong; Moderate; 100%"),
], "Palta M, Godfrey D, Goodman KA, et al. Radiation therapy for pancreatic cancer: executive summary of an ASTRO clinical practice guideline. Pract Radiat Oncol 2019;9(5):322-332"
   + sp(PL("Radiation Therapy for Pancreatic Cancer: Executive Summary of an ASTRO Clinical Practice Guideline", "Palta", 2019, pmid=31474330, doi="10.1016/j.prro.2019.06.016"))
   + ". Grades: [Strength; Quality of evidence; Consensus]. Read at a " + a("http://sbradioterapia.com.br/wp-content/uploads/2019/09/radiation_therapy_astro.pdf", "full-text PDF copy") + ".")

# ------------------------------------------------------------------ ASCO
ASCO = G("top", "ASCO: potentially curable (2016, updated 2017 and 2019) and locally advanced (2016) pancreatic cancer", [
    ("Preoperative therapy (potentially curable):", "recommended for suspicious extrapancreatic findings, reversible unfitness for surgery, a tumour-vessel interface not meeting criteria for primary resection, or CA 19-9 suggesting disseminated disease [Strong; Low]; may be offered as an alternative to upfront resection when all criteria for primary resection are met [Strong; Low]; complete restaging before surgery [Strong; Intermediate].", ""),
    ("Adjuvant:", "6 months of chemotherapy, mFOLFIRINOX preferred (2019 update), alternatives gemcitabine + capecitabine, gemcitabine or 5-FU/folinic acid; adjuvant CRT may be offered after 4-6 months of chemotherapy to patients without preoperative therapy who have R1 margins and/or node-positive disease (clinical equipoise noted).", "Moderate; Intermediate (CRT)"),
    ("Locally advanced (2016):", "initial combination chemotherapy for most patients with ECOG 0-1; radiation may be offered up front to some patients; RT or SBRT may be offered for local progression after induction chemotherapy without metastasis (ECOG 2 or better); RT may be offered as an alternative for stable disease after 6 months of induction with unacceptable toxicity.", "Grades not read"),
], "Khorana AA, Shapiro M, Mangu PB, et al. Potentially curable pancreatic cancer: ASCO clinical practice guideline update. J Clin Oncol 2017;35(20):2324-2328"
   + sp(PL("Potentially Curable Pancreatic Cancer: American Society of Clinical Oncology Clinical Practice Guideline Update", "Khorana", 2017, pmid=28398845, doi="10.1200/JCO.2017.72.4948"))
   + "; Khorana AA, McKernin SE, Berlin J, et al. J Clin Oncol 2019;37(23):2082-2088" + sp(PL(None, "Khorana", 2019, doi="10.1200/JCO.19.00946"))
   + "; Balaban EP, Mangu PB, Khorana AA, et al. Locally advanced, unresectable pancreatic cancer: ASCO clinical practice guideline. J Clin Oncol 2016;34(22):2654-2667"
   + sp(PL("Locally Advanced, Unresectable Pancreatic Cancer: American Society of Clinical Oncology Clinical Practice Guideline", "Balaban", 2016, pmid=27247216, doi="10.1200/JCO.2016.67.5561"))
   + ". The full texts could not be read; potentially-curable grades [Strength; Evidence quality] as given by " + a("https://www.mdcalc.com/guidelines/10224/other/potentially-curable-pancreatic-adenocarcinoma", "MDCalc")
   + " and " + a("https://guidelinecentral.com/guideline/7277", "Guideline Central") + "; locally advanced wording from the abstract and the " + a("https://ace.asco.org/guidelines/12151", "ASCO guideline page")
   + ". ASCO lists both as current. The ASCO metastatic guideline (Sohal 2020) has no RT recommendation.")

# ------------------------------------------------------------------ JPS 2022
JPS = G("top", "Japan Pancreas Society 2022", [
    ("Resectable:", "gemcitabine + S-1 as neoadjuvant therapy [weak; C]; adjuvant chemotherapy [strong; A] with S-1 [strong; A] (gemcitabine if S-1 is not tolerated [strong; A]); gemcitabine + capecitabine and mFOLFIRINOX [weak; A]." + refs(PREP02, JASPAC), ""),
    ("Borderline resectable:", "neoadjuvant chemoradiotherapy [weak; C] or neoadjuvant chemotherapy alone [weak; C].", ""),
    ("Locally advanced:", "chemoradiotherapy [weak; B] or chemotherapy alone [weak; B] first line; concurrent fluoropyrimidine or gemcitabine [weak; C]; elective para-aortic nodal irradiation advised against [weak; D]; gemcitabine monotherapy as induction before CRT advised against [weak; C]; RT or CRT for a painful primary [weak; C]; higher dose with high-precision RT (IMRT, SBRT, particle therapy) [weak; C]; hyperthermia with CRT [no recommendation; D].", ""),
    ("Metastatic and recurrent:", "RT for painful bone metastases [strong; B]; RT for local or regional nodal recurrence after surgery [weak; D] and for lung metastases [weak; D]; RT for liver metastases not recommended [weak; D].", ""),
], "Okusaka T, Nakamura M, Yoshida M, et al. Clinical Practice Guidelines for Pancreatic Cancer 2022 from the Japan Pancreas Society: a synopsis. Int J Clin Oncol 2023;28(4):493-511"
   + sp(PL("Clinical Practice Guidelines for Pancreatic Cancer 2022 from the Japan Pancreas Society: a synopsis", "Okusaka", 2023, pmid=36920680, doi="10.1007/s10147-023-02317-x"))
   + ". Grades: [strength of recommendation; evidence level A-D]. Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10066137/", "PMC") + ". The synopsis names no supporting trials; the supporting papers shown are trials behind those statements. A 2025 synopsis exists but could not be read.")

# ------------------------------------------------------------------ NICE
NICE = G("top", "NICE NG85 (England): pancreatic cancer in adults", [
    ("Neoadjuvant therapy:", "only consider for borderline resectable or resectable disease as part of a clinical trial.", "Consider"),
    ("Adjuvant:", "gemcitabine plus capecitabine; no adjuvant chemoradiotherapy recommendation.", "Offer"),
    ("Locally advanced:", "systemic combination chemotherapy if well enough; when using chemoradiotherapy, consider capecitabine as the radiosensitiser." + refs(SCALOP), "Offer / Consider"),
    ("Pain:", "EUS-guided or image-guided percutaneous neurolytic coeliac plexus block.", "Consider"),
    ("Staging:", "PET-CT for localised disease on CT before surgery, radiotherapy or systemic therapy.", "Offer"),
], "National Institute for Health and Care Excellence. Pancreatic cancer in adults: diagnosis and management. NICE guideline NG85, February 2018. "
   "NICE wording: offer (strong), consider (weaker). Read at " + a("https://www.nice.org.uk/guidance/NG85/chapter/Recommendations", "NICE recommendations page")
   + ". No recommendation on SBRT. NICE also asks for randomised trials of preoperative therapy (chemotherapy, radiotherapy or both) in resectable disease.")

# ------------------------------------------------------------------ technical guidelines
ACROP = G("top", "ESTRO ACROP 2021: target volume definition", [
    ("Simulation:", "contrast-enhanced planning CT in treatment position, triple-phase, GTV on the pancreatic phase, fasting for more than 2 hours; 4DCT preferred for motion.", ""),
    ("GTV and CTV:", "GTV = primary + nodes 1 cm or more short axis or PET-positive; for SBRT the ITV usually defines the CTV; for tumours under 3 cm at least consider a GTV-to-CTV expansion.", ""),
    ("Elective nodal irradiation:", "not recommended for CRT or SBRT in locally advanced disease; for neoadjuvant RT a weak recommendation in borderline resectable and a moderate recommendation in resectable disease.", ""),
    ("Adjuvant CTV:", "follows the RTOG 2012 consensus." + refs(GOODMAN), ""),
    ("Dose and constraints:", "long-course CRT 30-55 Gy at 1.8-3.0 Gy per day with capecitabine preferred; duodenum Dmax 55 Gy or less; liver Dmean 25 Gy or less; kidneys combined Dmean 18 Gy or less; daily CBCT mandatory; IMRT/VMAT strongly recommended.", ""),
], "Brunner TB, Haustermans K, Huguet F, et al. ESTRO ACROP guidelines for target volume definition in pancreatic cancer. Radiother Oncol 2021;154:60-69"
   + sp(PL("ESTRO ACROP guidelines for target volume definition in pancreatic cancer", "Brunner", 2021, pmid=32861703, doi="10.1016/j.radonc.2020.07.052"))
   + ". Consensus of European GI radiation oncologists; no formal evidence grades. Read at " + a("https://lirias.kuleuven.be/bitstream/123456789/661026/2/Brunner%20ESTRO%20ACROP%20guidelines.pdf", "KU Leuven repository (author manuscript)") + ".")

SBRT = G("top", "SBRT and MR-guided SBRT consensus documents", [
    ("MR-Linac global consensus 2024:", "50 Gy in 5 fractions; GTV V100% over 95%; PTV = GTV + 2 mm with active motion management; duodenum, stomach and large bowel D0.5cc under 35 Gy; small bowel D0.5cc under 40 Gy; daily online adaptation. (Grimbergen G, Eijkelenkamp H, Snoeren LMW, et al. Clin Transl Radiat Oncol 2024;47:100797"
     + sp(PL("Treatment planning for MR-guided SBRT of pancreatic tumors on a 1.5 T MR-Linac: A global consensus protocol", "Grimbergen", 2024, pmid=38831754, doi="10.1016/j.ctro.2024.100797")) + "; read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11145226/", "PMC") + ".)", ""),
    ("NRG Oncology contouring atlas 2024 (dose-escalated RT):", "high-risk CTV = gross tumour plus abutting vessels; low-risk CTV from the coeliac takeoff (or 1 cm above for head, neck and proximal body) to the SMA at the first jejunal branch, including a peri-vascular triangle. (Sanford NN, Narang AK, Aguilera TA, et al. Int J Radiat Oncol Biol Phys 2024"
     + sp(PL(None, "Sanford", 2024, pmid=39510320)) + "; abstract only.)", ""),
    ("AGITG/TROG 2020:", "40 Gy in 5 fractions in end-expiratory breath hold with triple-phase contrast CT simulation. (Oar A, Lee M, Le H, et al. Pract Radiat Oncol 2020;10(3):136-146"
     + sp(PL(None, "Oar", 2020, pmid=31761541, doi="10.1016/j.prro.2019.07.018")) + "; abstract only.)", ""),
], "Consensus documents without formal evidence grades.")

ISAJI = G("top", "International consensus 2017: borderline resectable PDAC (IAP)", [
    ("Anatomical (BR-A):", "SMA or coeliac contact under 180 degrees without stenosis; common hepatic artery contact without proper hepatic or coeliac involvement; SMV/portal vein contact or narrowing not extending beyond the inferior border of the duodenum.", ""),
    ("Biological (BR-B):", "anatomically resectable but suspected distant or nodal metastasis, or CA 19-9 over 500 U/ml.", ""),
    ("Conditional (BR-C):", "ECOG performance status 2 or more.", ""),
    ("Treatment statements:", "neoadjuvant chemotherapy and/or radiotherapy considered for anatomical BR to increase R0 resection; preoperative treatment highly recommended for biological BR.", "No grading"),
], "Isaji S, Mizuno S, Windsor JA, et al. International consensus on definition and criteria of borderline resectable pancreatic ductal adenocarcinoma 2017. Pancreatology 2018;18(1):2-11"
   + sp(PL("International consensus on definition and criteria of borderline resectable pancreatic ductal adenocarcinoma 2017", "Isaji", 2018, pmid=29191513, doi="10.1016/j.pan.2017.11.011"))
   + ". Abstract read at the " + a("https://mdanderson.elsevierpure.com/en/publications/international-consensus-on-definition-and-criteria-of-borderline-", "MD Anderson repository")
   + "; criteria and treatment statements as reproduced in " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5876640", "Hayasaki 2018 (PMC)") + ".")

POINTER = HTML("after:Official_Guidelines",
    "<p>Current guidelines (ASTRO 2026, ESMO 2023, ASCO, Japan Pancreas Society 2022, NICE NG85, ESTRO ACROP 2021 and others) are summarised on the "
    + wiki("Pancreas/Guidelines", "Guidelines page") + " (December 2026).</p>")

BOXES = [
    (P, None, None, None, [INTRO, ASTRO2026, ESMO2023, ASCO, JPS, NICE, ASTRO2019, ACROP, SBRT, ISAJI]),
    ("Pancreas/Resectable", None, None, None, [POINTER]),
]

NAMES = {P: ["ASTRO 2026 (abstract wording)", "ESMO 2023", "ASCO potentially curable and locally advanced", "Japan Pancreas Society 2022", "NICE NG85",
             "ASTRO 2019", "ESTRO ACROP 2021", "MR-Linac, NRG and AGITG/TROG SBRT consensus", "IAP 2017 borderline resectable consensus"]}

UNREADABLE = [
    "ASTRO 2026 full text: strength, quality, consensus and dose tables not read (publisher page behind a bot check; ScienceDirect notice restricts text and data mining).",
    "NCCN Pancreatic Adenocarcinoma Version 4.2026: not readable here.",
    "ASCO full texts: grades only from secondary summaries; locally advanced grades not read.",
    "Japan Pancreas Society 2025 synopsis: not readable.",
]
