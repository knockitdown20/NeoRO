"""Uterine chapter, topic E: current guidelines for endometrial cancer, radiotherapy first (December 2026).

Every recommendation and grade was read at the source named in the box's source line on 25 December 2026.
Grades are as printed. Uterine sarcoma guidelines are in uterus_f_sarcoma.py.
"""
from neoro_lib import E, G, HTML, a, wiki  # noqa: F401
from uterus_common import PL, GR, refs, sp  # noqa: F401

GUIDE = "Endometrium/Guidelines"
EARLY = "Endometrium/Early_Stage"
BRACHY = "Endometrium/Brachytherapy"
DEFRT = "Endometrium/Definitive_RT"
RECUR = "Endometrium/Recurrence"
LADV = "Endometrium/Locally_Advanced_Stage"

# ------------------------------------------------------------------ supporting papers (PubMed IDs checked in this chapter)
PORTEC1 = GR("PORTEC-1 (2000)", "Surgery and postoperative radiotherapy versus surgery alone for patients with stage-1 endometrial carcinoma: multicentre randomised trial", "Creutzberg", 2000, pmid=10791524)
PORTEC2 = GR("PORTEC-2 (2010)", "Vaginal brachytherapy versus pelvic external beam radiotherapy for patients with endometrial cancer of high-intermediate risk (PORTEC-2)", "Nout", 2010, pmid=20206777)
PORTEC2L = GR("PORTEC-2, 10 years (2018)", "Ten-year results of the PORTEC-2 trial for high-intermediate risk endometrial carcinoma", "Wortman", 2018, pmid=30356126)
GOG99 = GR("GOG 99 (2004)", "A phase III trial of surgery with or without adjunctive external pelvic radiation therapy in intermediate risk endometrial adenocarcinoma", "Keys", 2004, pmid=14984936)
ASTEC = GR("ASTEC/EN.5 (2009)", "Adjuvant external beam radiotherapy in the treatment of endometrial cancer (MRC ASTEC and NCIC CTG EN.5 randomised trials)", "ASTEC/EN.5 Study Group", 2009, pmid=19070891)
SORBE = GR("Sorbe low risk (2009)", "Intravaginal brachytherapy in FIGO stage I low-risk endometrial cancer: a controlled randomized study", "Sorbe", 2009, pmid=19574776)
GOG249 = GR("GOG 249 (2019)", "Phase III trial: adjuvant pelvic radiation therapy versus vaginal brachytherapy plus paclitaxel/carboplatin", "Randall", 2019, pmid=30995174)
GOG258 = GR("GOG 258 (2019)", "Adjuvant Chemotherapy plus Radiation for Locally Advanced Endometrial Cancer", "Matei", 2019, pmid=31189035)
GOG258L = GR("GOG 258, OS (2025)", "Long-Term Follow-Up and Overall Survival in NRG258", "Matei", 2025, pmid=39700442)
P3MOL = GR("PORTEC-3 molecular (2020)", "Molecular classification of the PORTEC-3 trial for high-risk endometrial cancer", "Leon-Castillo", 2020, pmid=32749941)
HOGBERG = GR("NSGO/MaNGO pooled (2010)", "Sequential adjuvant chemotherapy and radiotherapy in endometrial cancer: results from two randomised studies", "Hogberg", 2010, pmid=20619634)
RTOG9708 = GR("RTOG 9708 (2006)", "Final analysis of RTOG 9708: adjuvant postoperative irradiation combined with cisplatin/paclitaxel chemotherapy", "Greven", 2006, pmid=16545437)
TIMEC = GR("NRG/RTOG 1203 (2018)", "Patient-reported toxicity during pelvic intensity-modulated radiation therapy: NRG Oncology-RTOG 1203", "Klopp", 2018, pmid=29989857)
POLEMA = GR("POLE meta-analysis (2021)", "Evaluation of treatment effects in patients with endometrial cancer and POLE mutations: An individual patient data meta-analysis", "McAlpine", 2021, pmid=33793971)
B21 = GR("KEYNOTE-B21 dMMR (2025)", "Pembrolizumab or placebo plus adjuvant chemotherapy with or without radiotherapy for newly diagnosed, high-risk endometrial cancer: results in mismatch repair-deficient tumors", "Slomovitz", 2025, pmid=39411812)
GOG238 = GR("GOG-0238 (2024)", "Radiation Therapy With or Without Cisplatin for Local Recurrences of Endometrial Cancer", "Klopp", 2024, pmid=38662968)
SALV1 = GR("PORTEC-1 relapse (2003)", "Survival after relapse in patients with endometrial cancer: results from a randomized trial", "Creutzberg", 2003, pmid=12713981)
TRIALREF = "The supporting papers are trials that NeoRO links to the topic, not the guideline's own reference list."

# ------------------------------------------------------------------ 1. ESGO-ESTRO-ESP 2025
ESGO_PDF = a("https://www.bgcs.org.uk/wp-content/uploads/2025/08/ESGO-guidelines-2025.pdf", "full text PDF at bgcs.org.uk")
ESGO_POCKET = a("https://www.esgo.org/media/2026/02/PocketGuidelinesA5_EndometrialCarcinoma.pdf", "ESGO pocket version")
ESGO_CIT = ("Concin N, et al. ESGO-ESTRO-ESP guidelines for the management of patients with endometrial carcinoma: update 2025. Lancet Oncol 2025;26:e423-e435 (August 2025). "
            + PL("ESGO-ESTRO-ESP guidelines for the management of patients with endometrial carcinoma: update 2025", "Concin", 2025, pmid=40744042, doi="10.1016/S1470-2045(25)00167-6"))
ESGO = G("top", "ESGO-ESTRO-ESP 2025 (Europe): endometrial carcinoma", [
    ("Molecular classification:", "for all endometrial carcinomas (POLEmut, MMRd, NSMP, p53abn) [IV, A], with oestrogen receptor immunohistochemistry in all [IV, A]. POLE analysis may be omitted in low-risk stage I disease [IV, C]. Tumours with more than one classifier are assigned by the genomic driver [IV, B]." + refs(P3MOL), ""),
    ("Low risk (estimated 5-year recurrence below 8%):", "no adjuvant therapy." + refs(SORBE, PORTEC1), "[II, A]"),
    ("Intermediate risk (8-14%):", "adjuvant vaginal brachytherapy should be considered [I, A]. No adjuvant therapy is also an option [III, C], especially under 60 years or with low-grade disease [II, A]." + refs(PORTEC2, PORTEC1, GOG99), ""),
    ("High-intermediate risk (15-24%):", "adjuvant external beam radiotherapy (EBRT) for optimal pelvic control [II, A]. Vaginal brachytherapy is an alternative, especially for pN0 [II, B]. No adjuvant therapy can be considered, especially for pN0 without substantial LVSI and with low-grade disease [IV, B]." + refs(PORTEC2L, GOG99, GOG249, ASTEC), ""),
    ("High risk (25% or higher), which includes p53abn with myometrial invasion:", "EBRT with concurrent and adjuvant chemotherapy [I, A], or sequential chemotherapy and radiotherapy [I, B]. Chemotherapy with or without brachytherapy is an alternative [I, B]." + refs(P3MOL, HOGBERG, GOG258), ""),
    ("Stage III-IVA MMRd:", "an immune checkpoint inhibitor added to adjuvant chemotherapy, with or without EBRT, should be considered." + refs(B21), "[II, B]"),
    ("POLEmut:", "stage I-II is low risk whatever the substage, so no adjuvant therapy. In stage III-IVA data are scarce: de-escalation from high-risk treatment can be considered case by case." + refs(POLEMA, P3MOL), "[IV, B] for stage III-IVA"),
    ("Uncertain risk, early stage:", "NSMP high-grade or ER-negative, or p53abn, in stage IA1 (confined to the endometrium or a polyp) and stage IC: adjuvant therapy is generally not recommended.", "[IV, C]"),
    ("Medically unfit:", "when surgery is contraindicated \"definitive curative radiotherapy is the treatment of choice\" (no level printed; grade B in the pocket version). EBRT plus intrauterine image-guided brachytherapy for high-grade tumours or deep myometrial invasion [II, B]; image-guided brachytherapy alone can be considered for low-grade tumours without deep invasion [II, B].", ""),
    ("Unresectable stage III-IV:", "molecular subtype should guide the choice between definitive radiotherapy and primary systemic therapy [IV, C]. Image-guided brachytherapy to boost uterine, parametrial or vaginal disease [IV, A].", ""),
    ("Residual nodes after surgery:", "if not resectable: systemic therapy, EBRT or both [I, A], covering pelvic with or without para-aortic nodes \"with dose escalation to involved nodes using an integrated boost\" [IV, B].", ""),
    ("Recurrence, no previous radiotherapy:", "EBRT with or without image-guided brachytherapy and chemotherapy [IV, A]. Vaginal cuff: pelvic EBRT plus image-guided brachytherapy [IV, A]; intracavitary brachytherapy alone can be considered for superficial tumours [IV, A]." + refs(GOG238, SALV1), ""),
    ("Recurrence after radiotherapy:", "after brachytherapy only: EBRT plus an image-guided brachytherapy boost [IV, C]. After EBRT: radical surgery only if complete resection with clear margins seems feasible [IV, A]; re-irradiation with curative intent can be considered in a specialised centre [IV, C].", ""),
    ("Oligometastases (1-5 lesions in up to 3 regions):", "local therapy (surgery, radical or stereotactic radiotherapy, or ablation) should be considered [IV, B], with systemic therapy considered afterwards [IV, C].", ""),
    ("Follow-up:", "personalised to prognosis, treatment and side effects; patients should be told that there is no evidence that follow-up improves overall survival.", "grade A (pocket version)"),
], ESGO_CIT + ". Grades: [level of evidence I-V, grade of recommendation A-E]. Read: " + ESGO_PDF + " and " + ESGO_POCKET
   + ". The guideline text read gives no EBRT dose, no brachytherapy dose and no statement on IMRT. " + TRIALREF)

ESGO_RISK = HTML("after:Adjuvant_RT",
    "<h4>ESGO-ESTRO-ESP 2025 risk groups (FIGO 2023 stage and molecular class) and adjuvant treatment</h4>"
    "<table><tr><th>Risk group (estimated 5-year recurrence)</th><th>FIGO 2023 stage and molecular class</th><th>Adjuvant treatment, [level, grade]</th></tr>"
    "<tr><td><b>Low</b> (&lt;8%)</td><td>IA (IA1-IA3): POLEmut, MMRd, or NSMP low-grade and ER-positive<br>IB: POLEmut<br>IC: POLEmut or MMRd<br>II (IIA-IIC): POLEmut</td>"
    "<td>None [II, A]</td></tr>"
    "<tr><td><b>Intermediate</b> (8-14%)</td><td>IB: MMRd, or NSMP low-grade and ER-positive<br>IIA: NSMP low-grade and ER-positive<br>IIC: MMRd with myoinvasion, without cervical stromal invasion or substantial LVSI</td>"
    "<td>Vaginal brachytherapy should be considered [I, A]<br>No adjuvant therapy is an option [III, C], especially under 60 years or low grade [II, A]</td></tr>"
    "<tr><td><b>High-intermediate</b> (15-24%)</td><td>IIA: MMRd<br>IIB (substantial LVSI): MMRd, or NSMP low-grade and ER-positive<br>IIC: MMRd with cervical stromal invasion or substantial LVSI</td>"
    "<td>EBRT [II, A]<br>Vaginal brachytherapy as an alternative, especially pN0 [II, B]<br>No adjuvant therapy can be considered, especially pN0, low grade, no substantial LVSI [IV, B]</td></tr>"
    "<tr><td><b>High</b> (25% or more)</td><td>IA2, IA3, IB: NSMP high-grade or ER-negative, or p53abn<br>II (IIA-IIC): NSMP high-grade or ER-negative, or p53abn<br>III and IVA: every class except POLEmut</td>"
    "<td>EBRT with concurrent and adjuvant chemotherapy [I, A], or sequential chemotherapy and radiotherapy [I, B]<br>Chemotherapy with or without brachytherapy as an alternative [I, B]<br>III-IVA MMRd: consider adding an immune checkpoint inhibitor to chemotherapy, with or without EBRT [II, B]</td></tr>"
    "<tr><td><b>Uncertain</b></td><td>IA1 and IC: NSMP high-grade or ER-negative, or p53abn<br>III and IVA: POLEmut</td>"
    "<td>IA1 and IC: generally none [IV, C]<br>III-IVA POLEmut: case-by-case de-escalation can be considered [IV, B]</td></tr></table>"
    "<p>MMRd: mismatch repair deficient; NSMP: no specific molecular profile; ER: oestrogen receptor; LVSI: lymphovascular space invasion. Compared with the older clinicopathological groups, a p53abn tumour with any myometrial invasion is high risk even at stage IA, and a POLEmut tumour of stage I-II is low risk whatever its grade or depth.</p>"
    "<p class=\"src\">" + ESGO_CIT + ". Table rebuilt by NeoRO from the text of the " + ESGO_PDF + " and the " + ESGO_POCKET
    + " (the guideline shows the groups as colour figures). All recommendations are on the " + wiki(GUIDE, "Guidelines page") + "; the trials are on this page and on the " + wiki(LADV, "Locally Advanced page") + ".</p>")

# ------------------------------------------------------------------ 2. ASTRO 2023
ASTRO_SRC = a("https://guidelinecentral.com/guideline/2231198", "guidelinecentral.com")
ASTRO_CIT = ("Harkenrider MM, et al. Radiation Therapy for Endometrial Cancer: An American Society for Radiation Oncology Clinical Practice Guideline. Pract Radiat Oncol 2023;13(1):41-66. "
             + PL("Radiation Therapy for Endometrial Cancer: An American Society for Radiation Oncology Clinical Practice Guideline", "Harkenrider", 2023, pmid=36280107, doi="10.1016/j.prro.2022.09.002"))
ASTRO = G("top", "ASTRO 2023 (USA): radiation therapy for endometrial cancer", [
    ("Stage IA grade 1-2 endometrioid, no intermediate- or high-risk factors:", "adjuvant RT is not recommended." + refs(SORBE), "Strong; quality Moderate"),
    ("Stage IB grade 1-2, or myoinvasive IA grade 3, endometrioid:", "without high-risk factors: vaginal brachytherapy is recommended [Strong; Moderate]. With high-risk factors: EBRT is conditionally recommended [Conditional; Moderate]." + refs(PORTEC2, GOG99, PORTEC1), ""),
    ("Stage IB grade 3 or stage II endometrioid:", "EBRT is recommended." + refs(GOG249, ASTEC), "Strong; quality High"),
    ("High-risk histology, stage I-II:", "myoinvasive IA: vaginal brachytherapy with or without chemotherapy [Conditional; Low]. IB or II: EBRT with chemotherapy [Conditional; Moderate]." + refs(GOG249), ""),
    ("Stage III-IVA, any histology:", "systemic therapy is recommended [Strong; High]; EBRT with chemotherapy is conditionally recommended to reduce locoregional recurrence [Conditional; Moderate]." + refs(GOG258, GOG258L, P3MOL), ""),
    ("Sequencing, stage III-IVA:", "EBRT with concurrent chemotherapy followed by adjuvant chemotherapy [Conditional; Moderate], or chemotherapy followed by RT [Conditional; Expert opinion]." + refs(RTOG9708, HOGBERG), ""),
    ("Sequencing, stage I-II high-risk histology:", "sequential or concurrent EBRT and chemotherapy [Strong; Moderate]. Vaginal brachytherapy and chemotherapy may be sequential or concurrent, preferably not on the same day [Strong; Expert opinion].", ""),
    ("Stage I-II endometrioid:", "systemic therapy is not recommended." + refs(GOG249), "Strong; quality High"),
    ("EBRT dose and technique:", "45-50.4 Gy at 1.8-2.0 Gy per fraction [Strong; Moderate]. IMRT is recommended to reduce acute and late toxicity [Strong; Moderate], with a vaginal ITV and daily IGRT [Strong; Moderate]." + refs(TIMEC), ""),
    ("Vaginal brachytherapy:", "alone: treat the proximal third to half of the vagina, typically 3-5 cm [Strong; Moderate]. Boost after EBRT with cervical stromal involvement and/or close or positive vaginal margins [Conditional; Expert opinion].", ""),
    ("Nodal assessment:", "bilateral sentinel node mapping is recommended over standard pelvic lymphadenectomy [Strong; Moderate]. No nodal assessment and any myoinvasion with LVSI, or deep myoinvasion: surgical restaging or pelvic RT [Conditional; Expert opinion]. Isolated tumour cells: uterine risk factors guide treatment [Conditional; Low]. Micro- or macrometastases (stage IIIC): adjuvant therapy [Strong; High].", ""),
    ("Molecular testing:", "recommended when adjuvant therapy is considered: immunohistochemistry for mismatch repair and p53, and POLE sequencing." + refs(P3MOL), "Strong; quality Moderate"),
    ("Treatment by molecular class:", "TP53-mutated, myoinvasive IA to IIIC2: chemotherapy and RT [Conditional; Low]. Mismatch repair deficient, IB to IIIC2: RT without chemotherapy [Conditional; Low]. POLE-mutant, IB to IIIC2: RT without chemotherapy [Conditional; Low]." + refs(P3MOL, POLEMA), ""),
], ASTRO_CIT + ". Grades: strength of recommendation (Strong or Conditional); quality of evidence (High, Moderate, Low, Expert opinion). Stages are FIGO 2009. "
   "All 27 recommendations and grades read at " + ASTRO_SRC + "; the journal full text could not be opened, so the constraint tables and figures were not read. No later ASTRO endometrial guideline was found up to December 2026. " + TRIALREF)

# ------------------------------------------------------------------ 3. ESMO 2022
ESMO_CIT = ("Oaknin A, Bosse TJ, Creutzberg CL, et al. Endometrial cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2022;33(9):860-877. "
            + PL("Endometrial cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up", "Oaknin", 2022, pmid=35690222, doi="10.1016/j.annonc.2022.05.009"))
ESMO = G("top", "ESMO 2022 (Europe): endometrial cancer", [
    ("Molecular classification:", "immunohistochemistry for p53 and the four MMR proteins plus POLE hotspot sequencing on all specimens, whatever the histology." + refs(P3MOL), "[IV, A]"),
    ("Low risk, no adjuvant treatment:", "stage IA grade 1-2 endometrioid (dMMR or NSMP) with no or focal LVSI [I, E]; stage IA non-endometrioid or p53abn without myometrial invasion [III, E]; stage I-II POLEmut [III, D]. Stage III POLEmut: trial, or no adjuvant treatment as an option [III, C]." + refs(SORBE, POLEMA), ""),
    ("Intermediate risk, vaginal brachytherapy:", "stage IA grade 3 [I, A], stage IB grade 1-2 [I, A] and stage II grade 1 [II, B] endometrioid (dMMR or NSMP) with no or focal LVSI. Omission can be considered, especially under 60 years, after counselling [III, C]." + refs(PORTEC2, PORTEC2L), ""),
    ("High-intermediate risk, pN0 after nodal staging:", "(stage I with substantial LVSI, IB grade 3, II grade 1 with substantial LVSI, II grade 2-3; dMMR or NSMP) EBRT is recommended [I, A]. Adding chemotherapy could be considered, especially for grade 3 and/or substantial LVSI [II, C]. Vaginal brachytherapy instead of EBRT could be recommended, especially without substantial LVSI [II, C]. Omission with close follow-up is an option [IV, C]." + refs(GOG99, ASTEC, GOG249), ""),
    ("High-intermediate risk, no nodal staging:", "EBRT [I, A]; adding chemotherapy could be considered, especially for substantial LVSI and grade 3 [II, C]; vaginal brachytherapy could be considered for IB grade 3 without substantial LVSI [II, C].", ""),
    ("High risk:", "(p53abn, serous, undifferentiated or carcinosarcoma with myometrial invasion; stage III-IVA without residual tumour) EBRT with concurrent and adjuvant chemotherapy [I, A]. Sequential chemotherapy and RT can be used [I, C]. Chemotherapy alone is an alternative [I, B]. RT alone may be recommended with major comorbidity or a contraindication to chemotherapy (text, ungraded)." + refs(P3MOL, HOGBERG, GOG258), ""),
    ("Locoregional recurrence:", "after surgery alone, RT with vaginal brachytherapy is the preferred primary treatment [IV, A]; adding systemic therapy to salvage RT could be considered [IV, C]. After previous RT, surgery only if complete debulking with acceptable morbidity is expected [IV, C]." + refs(GOG238, SALV1), ""),
    ("Follow-up:", "low risk: every 6 months for 2 years, then yearly to 5 years [V, C]; telephone follow-up can replace hospital visits [II, B]. High risk: every 3 months for 3 years, then every 6 months to 5 years [V, C]; CT or PET-CT could be considered, particularly with node involvement [V, D].", ""),
], ESMO_CIT + ". Grades: [level of evidence I-V, grade of recommendation A-E]; D and E mean generally not, and never, recommended. Full text read at "
   + a("https://boa.unimib.it/bitstream/10281/403097/2/10281-403097_VoR.pdf", "the Milano-Bicocca repository (publisher's PDF)")
   + ". No EBRT or brachytherapy dose is given in the text read, and there is no graded recommendation for inoperable disease. No newer ESMO endometrial guideline was found in the searches of December 2026. " + TRIALREF)

RCRDOSE = a("https://www.rcr.ac.uk/media/14pl4jj3/06-gynaecological-cancers-radiotherapy-dose-fractionation-fourth-edition.pdf", "RCR dose fractionation, 4th edition")

# ------------------------------------------------------------------ 4. NCCN
NCCN = G("top", "NCCN Uterine Neoplasms (current version not readable: summary and older public version only)", [
    ("Current version:", "the newest NCCN publication found is Version 3.2025 (Guidelines Insights). Its abstract says that the article covers the FIGO 2023 staging system and systemic therapy updates; it states no radiotherapy recommendation. The full guideline needs a log-in (eviQ already cites V2.2026), so no current NCCN category is given here.", "abstract only"),
    ("Older public version, 1.2018, EBRT:", "45-50 Gy for microscopic disease. Pelvic target: gross disease if present, lower common, external and internal iliac nodes, parametria, upper vagina and paravaginal tissue, and presacral nodes with cervical involvement. Extended field: also the whole common iliac chain and the para-aortic region, to at least 1-2 cm above the renal vessels.", "2018, may be superseded"),
    ("Older public version, 1.2018, vaginal brachytherapy:", "6 Gy x 5 to the vaginal surface, or 5.5 Gy x 4 at 5 mm; 7 Gy x 3 at 5 mm is used by many but may increase toxicity. As a boost after EBRT: 4-6 Gy x 2-3 to the mucosa. Start when the cuff has healed, preferably 6-8 weeks after surgery and generally no later than 12 weeks." + refs(PORTEC2), "2018, may be superseded"),
    ("Older public version, 1.2018, medically inoperable:", "EQD2 D90 of at least 48 Gy to the uterus, cervix and upper 1-2 cm of vagina with brachytherapy alone, and 65 Gy with EBRT plus brachytherapy; with MRI planning, GTV 80 Gy or more.", "2018, may be superseded"),
], "Abu-Rustum NR, Campos SM, Amarnath S, et al. Uterine Neoplasms, Version 3.2025, Featured Updates to the NCCN Guidelines. J Natl Compr Canc Netw 2025;23(8):284-291. "
   + PL("Uterine Neoplasms, Version 3.2025, Featured Updates to the NCCN Guidelines", "Abu-Rustum", 2025, pmid=40763788, doi="10.6004/jnccn.2025.0038")
   + ": abstract read at " + a("https://profiles.wustl.edu/en/publications/uterine-neoplasms-version-32025-featured-updates-to-the-nccn-guid-2/", "Washington University")
   + ". Version 1.2018 (13 October 2017) read at " + a("https://www2.tri-kobe.org/nccn/guideline/gynecological/english/uterine.pdf", "TRI Kobe, which hosts NCCN guidelines for Japan") + ".")

# ------------------------------------------------------------------ 5. Brachytherapy documents
ABS12_CIT = ("Small W Jr, et al. American Brachytherapy Society consensus guidelines for adjuvant vaginal cuff brachytherapy after hysterectomy. Brachytherapy 2012;11(1):58-67. "
             + PL("American Brachytherapy Society consensus guidelines for adjuvant vaginal cuff brachytherapy after hysterectomy", "Small", 2012, pmid=22265439, doi="10.1016/j.brachy.2011.08.005"))
ABS19_CIT = ("Albuquerque K, Hrycushko BA, Harkenrider MM, et al. Compendium of fractionation choices for gynecologic HDR brachytherapy: An American Brachytherapy Society Task Group Report. Brachytherapy 2019;18(4):429-436. "
             + PL("Compendium of fractionation choices for gynecologic HDR brachytherapy: An American Brachytherapy Society Task Group Report", "Albuquerque", 2019, pmid=30979631))
VBTDOSE = G("after:American_Brachytherapy_Society", "Vaginal brachytherapy after hysterectomy: ABS 2012 and 2019, ASTRO 2023, RCR, eviQ 2026", [
    ("Applicator (ABS 2012):", "chosen by patient anatomy, target geometry and physician judgement; it should fit the vaginal apex and achieve mucosal contact.", "ungraded"),
    ("Reporting (ABS 2012):", "the prescription point is individual, but dose should be reported both at the vaginal surface and at 0.5 cm depth.", "ungraded"),
    ("Fractionation (ABS 2019):", "no single schedule is optimal; higher doses per fraction in fewer fractions tend to increase toxicity. Listed schedules, with EQD2 for a 3 cm cylinder as reproduced by Arden et al.:"
     "<table><tr><th>Schedule</th><th>Prescribed to</th><th>Surface EQD2, a/b 10 (Gy)</th><th>Surface EQD2, a/b 3 (Gy)</th><th>5 mm EQD2, a/b 10 (Gy)</th><th>5 mm EQD2, a/b 3 (Gy)</th></tr>"
     "<tr><td>7 Gy x 3</td><td>5 mm</td><td>57.75</td><td>92.4</td><td>29.75</td><td>42</td></tr>"
     "<tr><td>5.5 Gy x 4</td><td>5 mm</td><td>54.23</td><td>81.43</td><td>28.42</td><td>37.4</td></tr>"
     "<tr><td>5 Gy x 5</td><td>5 mm</td><td>58.92</td><td>86.11</td><td>31.25</td><td>40</td></tr>"
     "<tr><td>7.5 Gy x 5</td><td>surface</td><td>54.69</td><td>78.75</td><td>29.6</td><td>37.44</td></tr>"
     "<tr><td>6 Gy x 5</td><td>surface</td><td>40</td><td>54</td><td>22.59</td><td>26.91</td></tr>"
     "<tr><td>2.5 Gy x 6</td><td>5 mm</td><td>28</td><td>33.6</td><td>15.62</td><td>16.5</td></tr></table>"
     + refs(PORTEC2), "ungraded"),
    ("Length (ASTRO 2023):", "for vaginal brachytherapy alone, the proximal third to half of the vagina, typically 3-5 cm.", "Strong; quality Moderate"),
    ("Boost after EBRT (ASTRO 2023):", "with cervical stromal involvement and/or close or positive vaginal margins.", "Conditional; Expert opinion"),
    ("With chemotherapy (ASTRO 2023):", "sequential or concurrent, preferably not on the same day.", "Strong; Expert opinion"),
    ("NCCN 1.2018 (older public version):", "6 Gy x 5 to the surface or 5.5 Gy x 4 at 5 mm; boost after EBRT 4-6 Gy x 2-3 to the mucosa; start preferably 6-8 weeks after surgery, generally by 12 weeks.", "may be superseded"),
    ("RCR (UK), 4th edition:", "intermediate risk: 21 Gy in 3 fractions at 5 mm over 2-3 weeks [Grade A]. Boost after EBRT with cervical involvement: 8 Gy in 2 fractions at 5 mm [Level 1b].", ""),
    ("eviQ (Australia), June 2026:", "surface: 24 Gy in 6, 30 Gy in 5 or 30-34 Gy in 4 fractions. 5 mm: 22 Gy in 4 or 21 Gy in 3 fractions. Boost: 10-11 Gy in 2 fractions at 5 mm (total 60 Gy EQD2). Length: upper half of the vagina or upper 4 cm, whichever is greater.", "ungraded"),
    ("ESGO-ESTRO-ESP 2025 and ESMO 2022:", "recommend vaginal brachytherapy by risk group but give no dose in the text read.", ""),
], ABS12_CIT + ": abstract read at " + a("https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/American-Brachytherapy-Society-consensus-guidelines-for/991021897265504721", "Drexel University")
   + ". " + ABS19_CIT + ": abstract read at " + a("https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-30979631", "BVS")
   + "; the schedule table was read in Arden JD, et al. Adv Radiat Oncol 2021;6(6):100773, Table 5, \"adapted from\" the ABS document (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8655421", "PMC full text")
   + "), not in the ABS paper itself. ASTRO at " + ASTRO_SRC + "; NCCN 1.2018 at " + a("https://www2.tri-kobe.org/nccn/guideline/gynecological/english/uterine.pdf", "TRI Kobe")
   + "; " + RCRDOSE + "; " + a("https://www.eviq.org.au/Radiation-oncology/Gynaecological/3660-Gynaecological-endometrium-adjuvant-vaginal-b", "eviQ ID 3660")
   + ". No newer ABS or GEC-ESTRO vaginal cuff guideline was found up to December 2026. Trials of dose and schedule are in the green boxes on this page. " + TRIALREF)

INOP = G("after:External_Beam_RT_+_brachytherapy", "Medically inoperable endometrial cancer: ABS 2015 consensus and other guidelines", [
    ("Planning (ABS 2015):", "move from 2D to 3D planning; MRI can define the GTV, the CTV and the organs at risk.", "ungraded"),
    ("Brachytherapy alone (ABS 2015):", "can be used for clinical stage I without nodal involvement and without deep myometrial invasion on MRI. Papers that cite the statement add grade 1-2.", "ungraded"),
    ("EBRT plus brachytherapy (ABS 2015):", "considered when MRI is not available; papers that cite the statement also give deep invasion and higher stage.", "ungraded"),
    ("Dose (ABS 2015, from a citing paper):", "17 Gy in 2 fractions after EBRT is given as an ABS schedule, and 65.6 Gy EQD2 to the high-risk CTV as acceptable (Reichard 2025).", "second-hand"),
    ("Dose (NCCN 1.2018, older public version):", "EQD2 D90 to the uterus, cervix and upper 1-2 cm of vagina of at least 48 Gy with brachytherapy alone and 65 Gy with EBRT plus brachytherapy; GTV 80 Gy or more when planned on MRI.", "may be superseded"),
    ("Dose (RCR, 4th edition):", "brachytherapy alone 36 Gy in 5 or 37.5 Gy in 6 fractions; or EBRT 45 or 50 Gy in 25 fractions plus brachytherapy 28 Gy in 4 or 25 Gy in 5 fractions. HDR, prescribed to the uterine serosa.", "Grade C"),
    ("eviQ (Australia), June 2026:", "EBRT plus brachytherapy preferred: 45-50.4 Gy in 25-28 fractions, involved nodes 55-57.5 Gy as an integrated boost, then HDR brachytherapy.", "ungraded"),
    ("ESGO-ESTRO-ESP 2025:", "definitive radiotherapy is the treatment of choice when surgery is contraindicated. EBRT plus intrauterine image-guided brachytherapy for high-grade tumours or deep myometrial invasion; image-guided brachytherapy alone can be considered for low-grade tumours without deep invasion.", "[II, B] for both approaches"),
    ("BGCS 2021 (UK):", "intracavitary brachytherapy alone may be considered for low-grade stage I without deep invasion; EBRT plus intracavitary brachytherapy for high grade, deep invasion and/or stage II.", "Grade B for both"),
], "Schwarz JK, Beriwal S, Esthappan J, et al. Consensus statement for brachytherapy for the treatment of medically inoperable endometrial cancer. Brachytherapy 2015;14(5):587-599. "
   + PL("Consensus statement for brachytherapy for the treatment of medically inoperable endometrial cancer", "Schwarz", 2015, pmid=26186975, doi="10.1016/j.brachy.2015.06.002")
   + ": abstract read at " + a("https://discover.luc.edu/works/22241", "Loyola University Chicago") + "; its dose tables were not read. Second-hand details from "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12428194/", "Reichard C, et al. Cureus 2025;17(8):e89982") + " and "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10571933", "Rovirosa A, et al. Cancers 2023;15(19):4750") + ". ESGO at " + ESGO_PDF
   + "; NCCN 1.2018 at " + a("https://www2.tri-kobe.org/nccn/guideline/gynecological/english/uterine.pdf", "TRI Kobe")
   + "; " + RCRDOSE + "; " + a("https://www.eviq.org.au/radiation-oncology/gynaecological/3746-gynaecological-endometrium-definitive-ebrt-wi", "eviQ ID 3746")
   + "; BGCS version 2.1 at " + a("https://bsw.icb.nhs.uk/wp-content/uploads/sites/6/2022/06/BGCS-endometrial-cancer-guidance.pdf", "NHS BSW ICB") + ".")

RECTARGET = G("after:Vaginal_recurrence", "GEC-ESTRO (ACROP), ABS and Canadian Brachytherapy Group 2023: brachytherapy targets for vaginal recurrence", [
    ("Before treatment:", "record the original and the residual extent on clinical drawings; marker seeds can be placed at the superior, inferior and lateral edges of palpable tumour. T2-weighted MRI is the reference imaging; CT often overestimates residual disease.", ""),
    ("GTV-T<sub>res</sub>:", "macroscopic tumour left at the time of brachytherapy, on examination and/or imaging (hyperintense to isointense on T2-weighted MRI).", ""),
    ("CTV-T<sub>HR</sub> (high risk):", "GTV-T<sub>res</sub> plus abnormal, thickened or irregular vaginal wall within the first tumour extent, hypointense fibrotic wall on MRI, and paravaginal or parametrial \"grey zones\" that regressed during EBRT.", ""),
    ("CTV-T<sub>IR</sub> (intermediate risk):", "at least the original tumour extent, and CTV-T<sub>HR</sub> plus 0.5 cm, stopping at unaffected borders (bladder, rectum, pelvic floor, urethra). Larger margins may be considered for high-risk histology, extensive LVSI or multifocal disease. Avoid the introitus and vulva when possible.", ""),
    ("Complete response after EBRT:", "contour CTV-T<sub>IR</sub> only: the original extent and the full thickness of the vaginal wall.", ""),
    ("Normal vagina:", "vagina outside CTV-T<sub>HR</sub> is an organ at risk.", ""),
    ("Dose:", "outside the scope of the document. Dose to CTV-T<sub>IR</sub> should be reported. Lower doses may be reasonable after a complete response, but the data do not support a firm recommendation. Example given: 7 Gy prescribed at 0.5 cm depth is about 10.5 Gy at the surface.", ""),
    ("Dose (RCR, 4th edition):", "salvage: more than 60 Gy EQD2 including brachytherapy, within rectal and bladder limits; no randomised data.", "Level 2c"),
    ("Agreement (kappa) before and after the consensus:", "GTV-T<sub>res</sub> 0.536 and 0.583; CTV-T<sub>HR</sub> 0.575 and 0.743; CTV-T<sub>IR</sub> 0.522 and 0.707.", ""),
    ("Treatment choice (ESGO-ESTRO-ESP 2025):", "no previous RT: pelvic EBRT plus image-guided brachytherapy [IV, A], or intracavitary brachytherapy alone for superficial tumours [IV, A]. After brachytherapy only: EBRT plus a brachytherapy boost [IV, C]. After EBRT: surgery if clear margins seem feasible [IV, A], or re-irradiation in a specialised centre [IV, C]." + refs(GOG238, SALV1), ""),
], "Kamrava M, Leung E, Bachand F, et al. GEC-ESTRO (ACROP)-ABS-CBG consensus brachytherapy target definition guidelines for recurrent endometrial and cervical tumors in the vagina. Int J Radiat Oncol Biol Phys 2023;115(3):654-663. "
   + PL("GEC-ESTRO (ACROP)-ABS-CBG Consensus Brachytherapy Target Definition Guidelines for Recurrent Endometrial and Cervical Tumors in the Vagina", "Kamrava", 2023, doi="10.1016/j.ijrobp.2022.09.072")
   + ". 17 radiation oncologists and 2 medical physicists; the recommendations are not graded. Full text read at the "
   + a("https://americanbrachytherapy.org/ABS/assets/File/public/consensus-statements/GEC-ESTRO%20(ACROP)%E2%88%92ABS%E2%88%92CBG%20Consensus.pdf", "ABS website") + ". ESGO at " + ESGO_PDF + "; " + RCRDOSE + ". " + TRIALREF)

# ------------------------------------------------------------------ 6. Contouring
CONTOUR = G("after:RT_Technique", "NRG Oncology/RTOG 2021: postoperative pelvic CTV for IMRT (endometrial and cervical cancer)", [
    ("Common iliac nodes:", "vessels plus 7 mm, up to 10 mm anteriorly at the middle of the chain; lower limit at the common iliac bifurcation.", ""),
    ("External iliac nodes:", "vessels plus 7 mm, up to 10 mm anteriorly; lower limit where the deep circumflex artery branches off or the vessels turn laterally.", ""),
    ("Internal iliac nodes:", "vessels plus 7 mm; lower limit where the vessels turn laterally before they leave the pelvis.", ""),
    ("Obturator nodes:", "a strip about 15-18 mm wide between the external and internal iliac volumes, from the iliac bifurcation to the obturator notch or foramen, without bone, muscle or bladder.", ""),
    ("Presacral nodes:", "a 1-1.5 cm strip in front of the upper sacrum, from the aortic bifurcation until the piriformis is visible. In endometrial cancer: with cervical stromal invasion.", ""),
    ("Para-aortic volume, when treated:", "upper border for endometrial cancer 1-1.5 cm above the left renal vessels.", ""),
    ("Vaginal cuff:", "proximal vagina with visible paravaginal and parametrial tissue, about 3.5-4 cm from the apex; in front the posterior bladder wall, behind about the anterior third of the mesorectum.", ""),
    ("Vaginal ITV:", "from planning scans with a full and an empty bladder; include the anterior third to half of a distended rectum.", ""),
    ("PTV:", "nodes generally 5-10 mm. Vagina 6-8 mm with an ITV and daily cone-beam CT; 1.5-2.0 cm or more without an ITV and with little image guidance.", ""),
    ("Dose and technique (ASTRO 2023):", "45-50.4 Gy at 1.8-2.0 Gy per fraction [Strong; Moderate]; IMRT to reduce acute and late toxicity [Strong; Moderate]; vaginal ITV with daily IGRT [Strong; Moderate]." + refs(TIMEC), ""),
    ("Stage IIIC2 (ARS 2026):", "fields should extend to the para-aortic nodes; IMRT is the preferred pelvic technique.", "abstract, no rating given"),
], "Small W Jr, Bosch WR, Harkenrider MM, et al. NRG Oncology/RTOG Consensus Guidelines for Delineation of Clinical Target Volume for Intensity Modulated Pelvic Radiation Therapy in Postoperative Treatment of Endometrial and Cervical Cancer: An Update. Int J Radiat Oncol Biol Phys 2021;109(2):413-424. "
   + PL("NRG Oncology/RTOG Consensus Guidelines for Delineation of Clinical Target Volume for Intensity Modulated Pelvic Radiation Therapy in Postoperative Treatment of Endometrial and Cervical Cancer: An Update", "Small", 2021, pmid=32905846, doi="10.1016/j.ijrobp.2020.08.061")
   + ". Consensus contours, not graded. Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7856050", "PMC") + ". ASTRO at " + ASTRO_SRC + "; ARS as in its box on the " + wiki(GUIDE, "Guidelines page") + ". " + TRIALREF)

# ------------------------------------------------------------------ 7. ARS / ACR
ARS = G("top", "American Radium Society appropriate use criteria: locally advanced 2026, serous and clear cell 2022 (USA)", [
    ("Locally advanced, adjuvant treatment (2026):", "guided by pathological and molecular risk factors; usually chemotherapy plus radiotherapy. No prospective data define the best sequence." + refs(GOG258L, P3MOL), "abstract, no rating given"),
    ("p53-abnormal (2026):", "PORTEC-3 molecular data suggest that adding chemotherapy to radiotherapy is especially important." + refs(P3MOL), "abstract, no rating given"),
    ("Immunotherapy (2026):", "the entry criteria of NRG-GY018 and RUBY can guide its use; it should be strongly considered for dMMR disease.", "abstract, no rating given"),
    ("Fields and technique (2026):", "stage IIIC2: extend to the para-aortic nodes. Pelvic RT: IMRT is preferred." + refs(TIMEC), "abstract, no rating given"),
    ("Serous and clear cell (2022):", "complete surgical staging; adjuvant treatment should be considered whatever the stage; combined chemotherapy and radiotherapy may be a reasonable option to discuss; long-term surveillance.", "abstract, no rating given"),
], "McGunigal M, Sherertz T, Musa F, et al. Executive Summary of the American Radium Society Appropriate Use Criteria for Management of Locally Advanced Endometrial Cancer. Pract Radiat Oncol 2026. "
   + PL("Executive Summary of the American Radium Society (ARS) Appropriate Use Criteria (AUC) for Management of Locally Advanced Endometrial Cancer", "McGunigal", 2026, pmid=41548804, doi="10.1016/j.prro.2025.12.014")
   + ": abstract read at " + a("https://digitalcommons.providence.org/publications_2/22", "Providence") + ". Sherertz T, Jhingran A, Biagioli M, et al. Executive summary of the American Radium Society appropriate use criteria for management of uterine clear cell and serous carcinomas. Int J Gynecol Cancer 2022;32(12):1549-1554"
   + ": abstract read at " + a("https://mdanderson.elsevierpure.com/en/publications/executive-summary-of-the-american-radium-society-appropriate-use--6", "MD Anderson")
   + ". The ratings (1-9) per case variant were not read. " + TRIALREF)

# ------------------------------------------------------------------ 8. UK
BGCS = G("top", "United Kingdom: BGCS 2021, RCR gynaecological consensus and NICE", [
    ("Low risk (BGCS):", "no adjuvant treatment [Grade A]. Stage I-II POLEmut: adjuvant treatment may be omitted [Grade C]." + refs(SORBE, POLEMA), ""),
    ("Intermediate risk (BGCS):", "vaginal vault brachytherapy can be recommended [Grade A]; omission can be considered, particularly under 60 years [Grade A]. p53abn with myometrial invasion is treated as high risk [Grade C]; p53abn without invasion is individualised [Grade D]." + refs(PORTEC2), ""),
    ("High-intermediate risk, nodes staged (BGCS):", "vaginal brachytherapy alone if there is no LVSI [Grade A]; EBRT for substantial LVSI, or for stage II with high grade or deep invasion [Grade A]." + refs(PORTEC2L, GOG99), ""),
    ("High-intermediate risk, nodes not staged (BGCS):", "EBRT [Grade A]; chemotherapy can be considered with substantial LVSI [Grade B]; brachytherapy alone can be considered for low-grade stage II without deep invasion [Grade B].", ""),
    ("High risk (BGCS):", "EBRT with concurrent and adjuvant chemotherapy, or sequential chemotherapy and radiotherapy [Grade A]. Chemotherapy alone or with vaginal brachytherapy is an alternative after systematic lymphadenectomy [Grade B]." + refs(P3MOL, HOGBERG, GOG258), ""),
    ("Chemotherapy by molecular class (BGCS):", "not needed for POLEmut; recommended for myoinvasive stage I-IVA p53abn and for stage III-IVA NSMP; can be discussed for stage III-IVA MMRd." + refs(P3MOL), "Grade C for each"),
    ("Inoperable (BGCS):", "see the box on the " + wiki(DEFRT, "Definitive RT page") + ".", "Grade B"),
    ("Doses (RCR, 4th edition):", "adjuvant EBRT 46 Gy in 23, 45 Gy in 25 or 48.6 Gy in 27 fractions [Grade A]. Intermediate risk: vault brachytherapy 21 Gy in 3 fractions at 5 mm over 2-3 weeks [Grade A]. With cervical involvement, a vault boost of 8 Gy in 2 fractions at 5 mm may follow [Level 1b; the text says that there is no strong evidence base]. Stage III: chemoradiation with cisplatin, then carboplatin and paclitaxel [Grade A]. Recurrence: more than 60 Gy EQD2 including brachytherapy [Level 2c]." + refs(PORTEC2, PORTEC1, P3MOL), ""),
    ("RCR consensus:", "MMR, ER and p53 testing and POLE sequencing at all centres (unanimous support); adjuvant treatment based on stage, histopathology and molecular class together (very strongly supported). For all gynaecological sites: IMRT or VMAT with simultaneous integrated boost to involved nodes (unanimous support); re-irradiation for isolated nodal or pelvic soft tissue recurrence (strongly supported); stereotactic RT for metachronous oligometastases (very strongly supported).", ""),
    ("NICE:", "the NICE endometrial cancer list shows no clinical guideline on adjuvant radiotherapy. It holds technology appraisals for advanced or recurrent disease: TA1064 (dostarlimab plus chemotherapy, dMMR, May 2025), TA1092 (pembrolizumab plus chemotherapy, August 2025) and TA1117 (dostarlimab plus chemotherapy, pMMR, December 2025).", ""),
], "Morrison J, et al. British Gynaecological Cancer Society (BGCS) Uterine Cancer Guidelines: Recommendations for Practice, version 2.1, 5 November 2021 (also Eur J Obstet Gynecol Reprod Biol, " + a("https://doi.org/10.1016/j.ejogrb.2021.11.423", "doi:10.1016/j.ejogrb.2021.11.423") + "), read at "
   + a("https://bsw.icb.nhs.uk/wp-content/uploads/sites/6/2022/06/BGCS-endometrial-cancer-guidance.pdf", "NHS BSW ICB") + " (sections 7, 8.1 and 8.2; the recurrence and follow-up sections were not in the part read). BGCS now also hosts the ESGO-ESTRO-ESP 2025 guideline on its website. "
   + "Royal College of Radiologists gynaecological consensus statement read at " + a("https://www.rcr.ac.uk/media/5snbzz40/rcr-publication-gynaecological-consensus-statement.pdf", "rcr.ac.uk")
   + " and " + RCRDOSE + ". NICE product list read at " + a("https://nice.org.uk/guidance/conditions-and-diseases/cancer/endometrial-cancers/products", "nice.org.uk") + ". " + TRIALREF)

# ------------------------------------------------------------------ 9. eviQ and other countries
EVIQ = G("top", "eviQ (Australia), protocols reviewed in 2026: doses and volumes", [
    ("Vaginal brachytherapy alone (ID 3660, version 3, June 2026):", "at the surface 24 Gy in 6, 30 Gy in 5, or 30-34 Gy in 4 fractions; at 5 mm depth 22 Gy in 4 or 21 Gy in 3 fractions. Target: upper half of the vagina or upper 4 cm, whichever is greater. Start no earlier than 4 weeks after surgery." + refs(PORTEC2, SORBE), ""),
    ("Who gets it (ID 3660):", "intermediate risk. In high-intermediate risk pelvic EBRT is recommended, but brachytherapy alone may be considered with negative nodal staging, low grade, no extensive LVSI and limited cervical stromal involvement. Low risk: no adjuvant treatment. High risk: brachytherapy alone is generally not appropriate.", ""),
    ("Vaginal boost after EBRT (ID 3660):", "10-11 Gy in 2 fractions at 5 mm, for a total of 60 Gy EQD2; for cervical stromal involvement and/or close or positive vaginal margins.", ""),
    ("Adjuvant EBRT (ID 233, version 9, December 2026):", "IMRT or VMAT, 45-50.4 Gy in 25-28 fractions of 1.8-2 Gy; to be strongly considered in high-intermediate or high risk." + refs(GOG99, P3MOL, GOG249, GOG258), ""),
    ("Volumes (ID 233):", "upper half of the vagina (at least 3 cm), paravaginal and parametrial tissue; obturator, external and internal iliac nodes; common iliac and para-aortic nodes when involved or at high risk. PTV: vaginal CTV + 1-1.5 cm, or ITV + 0.7-1 cm; nodal CTV + 0.5-1 cm.", ""),
    ("Dose limits (ID 233, based on EMBRACE II, mostly soft):", "bowel V40 below 250 cm3 and V30 below 500 cm3 (no para-aortic field); bladder V40 below 60% and V30 below 80%; rectum V40 below 75% and V30 below 95%; spinal cord maximum below 45 Gy; kidney mean ideally below 10 Gy; pelvic bone V10 ideally below 80% and V20 below 66%.", ""),
    ("Definitive EBRT (ID 3746, version 5, June 2026):", "45-50.4 Gy in 25-28 fractions; involved nodes 55-57.5 Gy as a simultaneous integrated boost, or a sequential boost of 5.4-10 Gy in 3-5 fractions; then an HDR brachytherapy boost. An EBRT boost only when brachytherapy cannot be given, and it is not equivalent. The protocol says that it is \"based on limited evidence\".", ""),
], "eviQ, Cancer Institute NSW. Read: " + a("https://www.eviq.org.au/Radiation-oncology/Gynaecological/3660-Gynaecological-endometrium-adjuvant-vaginal-b", "ID 3660") + ", "
   + a("https://www.eviq.org.au/Radiation-oncology/Gynaecological/233-Gynaecological-endometrium-adjuvant-EBRT", "ID 233") + " and "
   + a("https://www.eviq.org.au/radiation-oncology/gynaecological/3746-gynaecological-endometrium-definitive-ebrt-wi", "ID 3746")
   + ". Protocols are not graded. The definitive brachytherapy protocol (ID 3747) was not read. " + TRIALREF)

SEOM = G("top", "SEOM-GEICO 2025 (Spain)", [
    ("Low risk:", "no adjuvant treatment.", "[II, A]"),
    ("Intermediate risk:", "vaginal brachytherapy is standard." + refs(PORTEC2), "[I, A]"),
    ("High-intermediate risk:", "EBRT is standard [II, A]; brachytherapy may be considered in pN0 [II, B].", ""),
    ("High risk:", "EBRT with cisplatin, then carboplatin-paclitaxel [I, A]. Sequential chemotherapy and RT may be considered [I, B]; chemotherapy alone may be considered [I, B]. Pembrolizumab with chemotherapy, with or without RT, in dMMR [II, B]." + refs(P3MOL, GOG258, B21), ""),
    ("Isolated pelvic recurrence or single metastatic site:", "surgery, RT or ablation may be considered [IV, A], then systemic therapy of uncertain benefit [IV, B].", ""),
    ("Follow-up:", "low risk: clinical examination every 6-12 months [I, B]. High-risk non-endometrioid or stage III-IV: CT every 6 months for 3 years, then every 6-12 months for 2 years [IV, A].", ""),
], "SEOM-GEICO clinical guidelines on endometrial cancer (2025). Clin Transl Oncol 2025;27:4368-4380. "
   + a("https://doi.org/10.1007/s12094-025-04046-1", "doi:10.1007/s12094-025-04046-1") + ". Full text read at "
   + a("https://link.springer.com/article/10.1007/s12094-025-04046-1", "Springer") + ". Grades: [level I-V, grade A-E]. No RT dose is given. " + TRIALREF)

FIGO = G("top", "FIGO Cancer Report 2025 (international)", [
    ("Stage I, intermediate or high-intermediate risk:", "RT does not improve survival but significantly reduces pelvic recurrence." + refs(PORTEC1, GOG99, ASTEC), "Level A"),
    ("Vaginal brachytherapy:", "preferred over EBRT with high-intermediate-risk features; it effectively reduces vaginal relapse." + refs(PORTEC2, PORTEC2L), "Level A"),
    ("EBRT:", "should be considered to ensure pelvic control with strong adverse factors in presumed stage I-II, node-positive or advanced disease." + refs(GOG249), "Level A"),
    ("Stage III:", "adjuvant chemoradiotherapy or chemotherapy alone should be considered." + refs(P3MOL, GOG258L), "Level A"),
    ("Molecular class:", "stage I-II POLEmut needs no adjuvant treatment (no level printed); chemotherapy should be discussed and considered in early-stage serous and/or p53abn cancer [Level B]." + refs(POLEMA, P3MOL), ""),
    ("Inoperable and recurrent disease:", "uterine brachytherapy for early-stage inoperable disease, with EBRT when the nodal risk is high; localised recurrence: RT (usually EBRT plus brachytherapy), surgery or both.", "no level printed"),
    ("Follow-up:", "routine imaging and vaginal cytology are not recommended without symptoms; intensive follow-up has not improved survival.", "no level printed"),
], "Koskas M, Crosbie EJ, Fokdal L, McCluggage WG, Mileshkin L, Mutch DG, Amant F. Cancer of the corpus uteri: A 2025 update. Int J Gynaecol Obstet 2025;171(Suppl 1):60-77. "
   + PL("Cancer of the corpus uteri: A 2025 update", "Koskas", 2025, pmid=40622006, doi="10.1002/ijgo.70326") + ". Read at "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12411821/", "PMC full text") + ". No RT dose is given. " + TRIALREF)

S3DE = G("top", "German S3 guideline (AWMF 032-034OL): short version 3.0, June 2024 (version 4.1 of July 2026 not readable)", [
    ("Version note:", "version 4.1 (July 2026) is current; its adjuvant chapter now follows the ESGO-ESTRO risk groups, but that chapter could not be opened. The rows below are from version 3.0 and may be superseded.", ""),
    ("Stage I-II POLE-mutated (7.1):", "after R0 resection, adjuvant RT and/or chemotherapy may be omitted, even with risk factors." + refs(POLEMA), "Grade 0, LoE 3"),
    ("pT1a grade 1-2, p53 wild type, no extensive LVSI (7.2):", "neither vaginal brachytherapy nor EBRT." + refs(SORBE), "EK (expert consensus)"),
    ("pT1b grade 1-2 pN0, or myoinvasive pT1a grade 3 pN0, p53 wild type, no extensive LVSI (7.5):", "vaginal brachytherapy alone." + refs(PORTEC2), "Grade A, LoE 2"),
    ("pT1b, or myoinvasive pT1a, pN0, with p53abn and/or L1CAM positive and/or extensive LVSI (7.6):", "EBRT.", "Grade A, LoE 3"),
    ("p53abn when RT is given (7.7):", "combine RT with chemotherapy." + refs(P3MOL), "EK (expert consensus)"),
    ("pT1b grade 3, no LVSI, p53 wild type (7.8, 7.9):", "pN0: vaginal brachytherapy. pNX: vaginal brachytherapy or EBRT.", "Grade A, LoE 3 for both"),
], "Leitlinienprogramm Onkologie. S3-Leitlinie Endometriumkarzinom, Kurzversion 3.0, June 2024, read at "
   + a("https://register.awmf.org/assets/guidelines/032-034OLk_S3_Endometriumkarzinom_2024-07.pdf", "AWMF") + " (recommendations up to 7.9). Version 4.1: only the contents and first chapters read at "
   + a("https://register.awmf.org/assets/guidelines/032-034OLk_S3_Endometriumkarzinom_Langversion_2026-07.pdf", "AWMF") + ". Translated by NeoRO. " + TRIALREF)

ASIA = G("top", "Asia: JSGO 2023 (Japan), Pan-Asian ESMO 2023, Thai Society 2025, ICMR 2019 (India)", [
    ("Japan, postoperative treatment:", "chemotherapy for high risk: doxorubicin-cisplatin (CQ13) [strength 1, evidence A, agreement 86%] or paclitaxel-carboplatin [2, B, 82%]. Postoperative RT is suggested as an option to reduce pelvic recurrence (CQ14) [2, C, 95%].", ""),
    ("Japan, definitive and salvage RT:", "definitive RT is suggested when surgery is not possible for medical reasons (CQ12) [2, C, 94%]. Vaginal stump recurrence: RT is recommended (CQ19) [1, B, 100%]. Other recurrent or unresectable disease: RT is suggested for local control or palliation (CQ22) [2, C, 100%]. Molecular classes are not addressed in the text read.", ""),
    ("Pan-Asian ESMO, changes from ESMO 2022:", "p53abn or non-endometrioid IA without myometrial invasion: not enough data; chemotherapy and/or brachytherapy, or no treatment, case by case [IV, C]. High-intermediate risk with nodal staging: brachytherapy instead of EBRT could be considered, mainly without substantial LVSI [II, B]. IB grade 3 without nodal staging or substantial LVSI: brachytherapy then chemotherapy could be considered if EBRT is not feasible [III, C]. Locoregional recurrence after surgery alone: EBRT with or without brachytherapy [IV, A].", ""),
    ("Pan-Asian ESMO, unchanged:", "EBRT for high-intermediate risk [I, A]; EBRT with concurrent and adjuvant chemotherapy for high risk [I, A]; sequential treatment is printed as [I, B] here and as [I, C] in ESMO 2022.", ""),
    ("Thailand:", "intermediate risk: vaginal brachytherapy, with omission possible under 60 years [A]. High-intermediate risk: brachytherapy may be considered without LVSI after lymphadenectomy; EBRT with LVSI or without lymphadenectomy [A]. High risk: carboplatin-paclitaxel plus RT [A]. POLE testing, particularly in stage I-II [B].", ""),
    ("India (ICMR 2019), doses:", "EBRT 45-50 Gy. Vault brachytherapy alone 7 Gy x 3 at 0.5 cm or 6 Gy x 5 at the mucosa, to the vault and upper 3-4 cm; boost after EBRT 6-7 Gy x 2 at 0.5 cm; start 4-6 weeks after surgery, not later than 12 weeks. Extended field for stage IIIC2.", "ungraded"),
], "Morisada T, Kobayashi Y, Nagase S, et al. Japan Society of Gynecologic Oncology 2023 guidelines for treatment of uterine body neoplasm. J Gynecol Oncol 2025;36(3):e119. "
   + PL("Japan Society of Gynecologic Oncology 2023 guidelines for treatment of uterine body neoplasm", "Morisada", 2025, pmid=40395085, doi="10.3802/jgo.2025.36.e119") + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12099053", "PMC full text")
   + "; strength 1 = recommended, 2 = suggested; evidence A-C). Koppikar S, Oaknin A, Babu KG, et al. Pan-Asian adapted ESMO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with endometrial cancer. ESMO Open 2023;8(1):100774. " + PL("Pan-Asian adapted ESMO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with endometrial cancer", "Koppikar", 2023, pmid=36696825, doi="10.1016/j.esmoop.2022.100774") + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10024150/", "PMC full text")
   + "). Assavapokee N, et al. Practice guideline for management of endometrial cancer in Thailand. J Gynecol Oncol 2025;36(2):e96, " + a("https://doi.org/10.3802/jgo.2025.36.e96", "doi:10.3802/jgo.2025.36.e96") + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11964982", "PMC full text")
   + "; levels A-C). ICMR Consensus Document for Management of Uterine Cancer, 2019 (" + a("https://www.icmr.gov.in/icmrobject/custom_data/pdf/resource-guidelines/Uterine_Cancer.pdf", "icmr.gov.in") + ").")

# ------------------------------------------------------------------ synthesis
SYNTH = HTML("top",
    "<h4>Where the guidelines agree and differ on radiotherapy</h4>"
    "<p>December 2026. The stage and risk definitions differ: ESGO-ESTRO-ESP 2025 uses FIGO 2023 with molecular class, ASTRO 2023 and ESMO 2022 use FIGO 2009. Grades are as printed; details and sources are in the orange boxes below.</p><ul>"
    "<li><b>Low risk:</b> all advise no adjuvant treatment for stage IA grade 1-2 endometrioid cancer (ESGO [II, A]; ESMO [I, E]; ASTRO Strong; BGCS Grade A).</li>"
    "<li><b>Intermediate risk:</b> vaginal brachytherapy (ESGO and ESMO [I, A]; ASTRO Strong, Moderate; BGCS Grade A; SEOM [I, A]). ESGO, ESMO, BGCS and the Thai guideline add that omission is an option, especially under 60 years.</li>"
    "<li><b>High-intermediate risk:</b> EBRT is first choice (ESGO [II, A]; ESMO [I, A]; SEOM [II, A]; ASTRO Strong, High for IB grade 3 and stage II). Brachytherapy alone is an alternative, mainly in pN0 without substantial LVSI (ESGO [II, B]; ESMO [II, C]). FIGO 2025 prefers brachytherapy for high-intermediate-risk features and EBRT for grade 3 with deep invasion and/or LVSI.</li>"
    "<li><b>High risk and stage III-IVA:</b> ESGO, ESMO, SEOM and BGCS put EBRT with concurrent and adjuvant chemotherapy first ([I, A] or Grade A). ASTRO recommends systemic therapy strongly but EBRT only conditionally. Chemotherapy without EBRT is an alternative in ESGO, ESMO and SEOM [I, B]. JSGO 2023 recommends chemotherapy (strength 1) and suggests postoperative RT as an option (strength 2).</li>"
    "<li><b>Sequencing in stage III:</b> ASTRO lists both concurrent then adjuvant chemotherapy (Conditional, Moderate) and chemotherapy then RT (Conditional, Expert opinion). Sequential treatment is [I, B] in ESGO 2025 and [I, C] in ESMO 2022. ARS 2026 says that no prospective data define the best sequence.</li>"
    "<li><b>POLEmut:</b> the main disagreement. ESGO [II, A] and ESMO [III, D] give no adjuvant treatment in stage I-II, and ESGO allows de-escalation case by case in stage III-IVA. ASTRO 2023 conditionally recommends RT without chemotherapy for stage IB-IIIC2.</li>"
    "<li><b>p53abn:</b> agreement on chemotherapy plus RT once there is myometrial invasion (ESGO and ESMO high-risk group; ASTRO Conditional, Low; BGCS Grade C). Without invasion ESGO generally gives nothing [IV, C], ESMO nothing [III, E]; BGCS and the Pan-Asian panel decide case by case.</li>"
    "<li><b>MMRd:</b> ASTRO conditionally recommends RT without chemotherapy for stage IB-IIIC2. ESGO keeps stage III-IVA MMRd in the high-risk group and says that an immune checkpoint inhibitor added to chemotherapy, with or without EBRT, should be considered [II, B].</li>"
    "<li><b>EBRT dose and technique:</b> ASTRO 45-50.4 Gy at 1.8-2.0 Gy with IMRT, a vaginal ITV and daily IGRT (all Strong, Moderate); eviQ 45-50.4 Gy in 25-28 fractions with IMRT or VMAT; RCR 45 Gy in 25, 46 Gy in 23 or 48.6 Gy in 27 fractions (Grade A). ESGO and ESMO give no dose.</li>"
    "<li><b>Vaginal brachytherapy dose:</b> 21 Gy in 3 fractions at 5 mm is listed by ABS, RCR (Grade A), eviQ and ICMR; NCCN 1.2018 warned that it may increase toxicity and preferred 30 Gy in 5 fractions at the surface or 22 Gy in 4 at 5 mm. ABS favours no single schedule. Boost after EBRT: 10-11 Gy in 2 at 5 mm (eviQ), 8 Gy in 2 at 5 mm (RCR), only with cervical stromal involvement or close or positive vaginal margins (ASTRO Conditional).</li>"
    "<li><b>Inoperable disease:</b> brachytherapy alone for low-grade stage I without deep invasion on MRI, EBRT plus brachytherapy for the rest (ABS 2015; ESGO [II, B]; BGCS Grade B; eviQ prefers the combination).</li>"
    "<li><b>Vaginal recurrence without previous RT:</b> EBRT plus image-guided brachytherapy (ESGO and ESMO [IV, A]; JSGO strong for RT). RCR: more than 60 Gy EQD2 in total (Level 2c). After previous EBRT: surgery, or re-irradiation in specialised centres (ESGO [IV, C]).</li>"
    "<li><b>Follow-up:</b> adapted to risk. ESGO says that there is no evidence that follow-up improves overall survival, and FIGO 2025 says the same of intensive follow-up; SEOM and ESMO still foresee CT for selected high-risk patients.</li>"
    "</ul>")

BOXES = [
    (GUIDE, None, None, None, [SYNTH, ESGO, ASTRO, ESMO, ARS, EVIQ, BGCS, NCCN, SEOM, FIGO, S3DE, ASIA]),
    (EARLY, None, None, None, [ESGO_RISK, CONTOUR]),
    (BRACHY, None, None, None, [VBTDOSE]),
    (DEFRT, None, None, None, [INOP]),
    (RECUR, None, None, None, [RECTARGET]),
]
NAMES = {
    GUIDE: ["guideline synthesis", "ESGO-ESTRO-ESP 2025", "ASTRO 2023", "ESMO 2022", "ARS 2026 and 2022", "eviQ 2026", "BGCS 2021, RCR and NICE",
            "NCCN (summary)", "SEOM-GEICO 2025", "FIGO 2025", "German S3 2024", "JSGO 2023, Pan-Asian ESMO, Thailand and ICMR"],
    EARLY: ["ESGO-ESTRO-ESP 2025 risk-group table", "NRG/RTOG 2021 contouring"],
    BRACHY: ["ABS and ASTRO vaginal brachytherapy doses"],
    DEFRT: ["ABS 2015 inoperable consensus and doses"],
    RECUR: ["GEC-ESTRO-ABS-CBG 2023 recurrence targets"],
}
UNREADABLE = [
    "NCCN Uterine Neoplasms, current version (eviQ cites V2.2026): log-in needed. Read: abstract of the Version 3.2025 Insights (no radiotherapy recommendation in it) and the older public Version 1.2018 for doses; the JNCCN Version 1.2023 article was not opened",
    "ASTRO 2023: journal full text refused; all 27 recommendations with grades read at guidelinecentral.com, tables of brachytherapy schedules and constraints not read",
    "ESGO-ESTRO-ESP 2025: the risk groups are colour figures; the NeoRO table is rebuilt from the text and the pocket version",
    "ABS 2012 vaginal cuff, ABS 2019 compendium and ABS 2015 inoperable consensus: abstracts only; doses from papers that cite them",
    "ARS appropriate use criteria 2026 and 2022: abstracts only, ratings per variant not read",
    "SGO evidence-based review and recommendations 2026, part I (Urban R, Gynecol Oncol 2026;209:15, PMID 42048941) and part II (2026;209:120, PMID 42139816): abstracts only, which give no radiotherapy or molecular recommendation",
    "German S3 guideline version 4.1 (July 2026): PDF text cut before the radiotherapy chapter; short version 3.0 (2024) read up to recommendation 7.9; the AGO statement on the ESGO 2025 guideline was not read",
    "China Anti-Cancer Association Brachytherapy Committee radiotherapy guideline V2025.1 (Holist Integr Oncol 2025, doi 10.1007/s44178-025-00189-x): site did not answer; abstract gives scope only",
    "SFRO (France) Radiotherapy for endometrial cancer: 2025 update (Cancer Radiother 2025, article 104752): summary only, no indications or doses",
    "KSGO (Korea) consensus statement 2024 (J Gynecol Oncol 2024;35(2):e45, PMID 38216137): abstract gives the questions, not the recommendations",
    "JCO Global Oncology GO-26-00172 (2026): page refused, so its topic and status are unknown; no ASCO endometrial guideline could be read",
    "ACR Appropriateness Criteria: replaced here by the American Radium Society criteria; the older ACR early-stage document was not read",
    "BGCS 2021: recurrence and follow-up sections not in the part read; eviQ definitive brachytherapy protocol 3747 not read; NICE has no endometrial radiotherapy guideline in its product list",
]
NO_RESULTS = [
    "NICE appraisal of adjuvant pembrolizumab with chemotherapy for endometrial cancer: in development, no date (NICE product list)",
]
ORIGINAL_ERRORS = []
