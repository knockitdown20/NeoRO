"""Rectum chapter, guideline module (December 2026): orange guideline boxes for Rectum/Guidelines and
one green AJCC Version 9 box for Rectum/Staging.

Source: /home/claude/notes/rectum_E_guidelines.md (agent E, 23 December 2026). Every statement and
grade is as given in those notes; grades are shown exactly as printed. Merged by scripts/gen_rectum.py.
"""
from neoro_lib import E, G, HTML, a, wiki  # noqa: F401  (E kept for the shared module interface)
from rectum_common import PL, GR, refs

NEO = wiki("Rectum/Neoadjuvant_RT", "Neoadjuvant RT page")
STAGING = wiki("Rectum/Staging", "Staging page")


def sp(x):
    """A space before a link list, or nothing when PL() found no link."""
    return " " + x if x else ""

# ------------------------------------------------------------------ supporting papers (labels only where linked)
RAPIDO = GR("Bahadoer 2021, Lancet Oncol (RAPIDO)",
            "Short-course radiotherapy followed by chemotherapy before total mesorectal excision (TME) versus preoperative chemoradiotherapy, TME, and optional adjuvant chemotherapy in locally advanced rectal cancer (RAPIDO): a randomised, open-label, phase 3 trial",
            "Bahadoer", 2021)
RAPIDO5 = GR("Dijkstra 2023, Ann Surg (RAPIDO 5-year)",
             "Locoregional Failure During and After Short-course Radiotherapy Followed by Chemotherapy and Surgery Compared With Long-course Chemoradiotherapy and Surgery: A 5-Year Follow-up of the RAPIDO Trial",
             "Dijkstra", 2023)
PRODIGE23 = GR("Conroy 2021, Lancet Oncol (PRODIGE 23)",
               "Neoadjuvant chemotherapy with FOLFIRINOX and preoperative chemoradiotherapy for patients with locally advanced rectal cancer (UNICANCER-PRODIGE 23): a multicentre, randomised, open-label, phase 3 trial",
               "Conroy", 2021)
OPRA = GR("Garcia-Aguilar 2022, J Clin Oncol (OPRA)",
          "Organ Preservation in Patients With Rectal Adenocarcinoma Treated With Total Neoadjuvant Therapy",
          "Garcia-Aguilar", 2022)
OPRA24 = GR("Verheij 2024, J Clin Oncol (OPRA long-term)",
            "Long-Term Results of Organ Preservation in Patients With Rectal Adenocarcinoma Treated With Total Neoadjuvant Therapy: The Randomized Phase II OPRA Trial",
            "Verheij", 2024)
STELLAR = GR("Jin 2022, J Clin Oncol (STELLAR)",
             "Multicenter, Randomized, Phase III Trial of Short-Term Radiotherapy Plus Chemotherapy Versus Long-Term Chemoradiotherapy in Locally Advanced Rectal Cancer (STELLAR)",
             "Jin", 2022)
POLISH2 = GR("Cisel 2019, Ann Oncol (Polish II)",
             "Long-course preoperative chemoradiation versus 5 x 5 Gy and consolidation chemotherapy for clinical T4 and fixed clinical T3 rectal cancer: long-term results of the randomized Polish II study",
             "Cisel", 2019)
BUJKO = GR("Bujko 2006, Br J Surg",
           "Long-term results of a randomized trial comparing preoperative short-course radiotherapy with preoperative conventionally fractionated chemoradiation for rectal cancer",
           "Bujko", 2006)
TROG = GR("Ngan 2012, J Clin Oncol (TROG 01.04)",
          "Randomized trial of short-course radiotherapy versus long-course chemoradiation comparing rates of local recurrence in patients with T3 rectal cancer: Trans-Tasman Radiation Oncology Group trial 01.04",
          "Ngan", 2012)
STOCKHOLM3 = GR("Erlandsson 2017, Lancet Oncol (Stockholm III)",
                "Preoperative short-course radiotherapy with or without delay to surgery versus long-course radiotherapy for rectal cancer (Stockholm III)",
                "Erlandsson", 2017)
IWWD = GR("van der Valk 2018, Lancet (IWWD)",
          "Long-term outcomes of clinical complete responders after neoadjuvant treatment for rectal cancer in the International Watch & Wait Database (IWWD): an international multicentre registry study",
          "van der Valk", 2018)
ONCORE = GR("Renehan 2016, Lancet Oncol (OnCoRe)",
            "Watch-and-wait approach versus surgical resection after chemoradiotherapy for patients with rectal cancer (the OnCoRe project): a propensity-score matched cohort analysis",
            "Renehan", 2016)
OPERA = GR("Gerard 2023, Lancet Gastroenterol Hepatol (OPERA)",
           "Neoadjuvant chemoradiotherapy with radiation dose escalation with contact x-ray brachytherapy boost or external beam radiotherapy boost for organ preservation in early cT2-cT3 rectal adenocarcinoma (OPERA): a phase 3, randomised controlled trial",
           "Gerard", 2023)
CERCEK = GR("Cercek 2022, N Engl J Med (dostarlimab)",
            "PD-1 Blockade in Mismatch Repair-Deficient, Locally Advanced Rectal Cancer",
            "Cercek", 2022)
PROSPECT = GR("Schrag 2023, N Engl J Med (PROSPECT)",
              "Preoperative Treatment of Locally Advanced Rectal Cancer",
              "Schrag", 2023)
CAO12 = GR("Fokas 2022, JAMA Oncol (CAO/ARO/AIO-12)",
           "Chemoradiotherapy Plus Induction or Consolidation Chemotherapy as Total Neoadjuvant Therapy for Patients With Locally Advanced Rectal Cancer: Long-term Results of the CAO/ARO/AIO-12 Randomized Clinical Trial",
           "Fokas", 2022)
SAUER = GR("Sauer 2004, N Engl J Med (CAO/ARO/AIO-94)",
           "Preoperative versus postoperative chemoradiotherapy for rectal cancer",
           "Sauer", 2004)

# ------------------------------------------------------------------ intro box (top of Rectum/Guidelines)
INTRO = HTML("top",
    "<h4>Rectal cancer guidelines: December 2026 update</h4>"
    "<p>The orange boxes below give the current guidelines, newest and most important first, with grades exactly as printed. "
    "Trial details are on the " + NEO + "; the AJCC Version 9 changes are on the " + STAGING + ".</p>"
    "<p><b>Where the guidelines differ (as printed):</b></p><ul>"
    "<li>Short- vs long-course RT: ESMO 2025 lists 50-50.4 Gy in 25-28 fractions with a fluoropyrimidine and 25 Gy in 5 fractions [I, A]; ASCO 2024 prefers long-course CRT (conditional); the ASTRO 2025 abstract recommends long-course-based TNT strongly and short-course RT followed by chemotherapy conditionally for higher-risk disease; the NCCN Insights paper notes that short-course RT may carry a higher local recurrence risk.</li>"
    "<li>Watch and wait after cCR: recommended by ESMO 2025 [I, A] when organ preservation is intended; an option in ASCO 2024 (conditional), ASTRO 2025 (conditional) and NCCN; NICE NG151 asks that people be told of the risk and encouraged into trials or a registry; JSCCR 2024 does not currently recommend it.</li>"
    "<li>TNT: ESMO, ASTRO, ASCO and NCCN recommend it for higher-risk disease; JSCCR 2024 calls it an alternative whose optimal regimen has not been established.</li></ul>"
    "<p>ASCRS 2023 supplement (Langenfeld SJ, et al. Dis Colon Rectum 2024;67(1):18-31, "
    + PL("The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Rectal Cancer 2023 Supplement", "Langenfeld", 2024,
         pmid=37647138, doi="10.1097/DCR.0000000000003057")
    + "): could not be read here (publisher site refused, no open copy and no abstract), so its recommendations are not shown.</p>")

# ------------------------------------------------------------------ ESMO 2025
ESMO2025 = G("top", "ESMO 2025: localised rectal cancer", [
    ("Staging and risk groups:", "MRI is mandatory as part of the staging work-up to stratify for risk-adapted treatment. High-risk criteria: cT4a or cT4b, involved or threatened MRF, cN2 (4 or more suspicious nodes), EMVI-positive, lateral lymph node enlargement of 7 mm or more.", "[I, A]"),
    ("Lower/middle third, surgery intended:", "neoadjuvant SCRT or CRT (not TNT) for cT2 N+, cT3 N0 or cT3 N1; TNT should be offered for tumours with high-risk criteria.", "[I, A]"),
    ("Upper third:", "TNT for cT4 or involved/threatened MRF [I, A]; CRT or SCRT to be considered if TNT is not feasible [I, A]; for cT2 N+ or cT3 N any, neoadjuvant chemotherapy (grade not read), which should comprise 3 months of CAPOX or FOLFOX [I, A]; salvage RT is recommended in case of intolerance to, or progression on, neoadjuvant chemotherapy [I, A].", ""),
    ("RT dose and TNT chemotherapy:", "long-course CRT 50-50.4 Gy in 25-28 fractions with concomitant capecitabine or infusional 5-FU, or SCRT 25 Gy in 5 fractions; consolidation or induction CAPOX or FOLFOX for 3-4.5 months within TNT (if irinotecan is used, follow the PRODIGE 23 protocol)."
     + refs(BUJKO, TROG, STOCKHOLM3, RAPIDO, PRODIGE23, STELLAR), "[I, A]"),
    ("Lower/middle third, organ preservation intended:", "TNT recommended for high-risk criteria and for cT2 N+ or cT3 N any [I, A]; upfront CRT followed by consolidation chemotherapy can be recommended to increase the likelihood of cCR [I, B]; SCRT or CRT can be recommended for cT1-cT2 N0 [II, B]; local excision can be considered for baseline cT2 or cT3a N0 with a near cCR [II, B]."
     + refs(OPRA, OPRA24, POLISH2), ""),
    ("Response assessment and watch and wait:", "surgery for patients without cCR after CRT or TNT and watch and wait for patients with cCR [I, A]; restaging by MRI, endoscopy and DRE [I, A], at 4-8 weeks after consolidation chemotherapy in TNT [I, A] or 12 weeks after the start of RT for SCRT or CRT [I, B]; biopsies cannot be recommended to decide on watch and wait [V, D]; follow-up MRI, endoscopy and DRE every 3 months for 2 years then every 6 months [I, A]; salvage resection for regrowth [IV, A]."
     + refs(IWWD, ONCORE), ""),
    ("Contact X-ray / brachytherapy boost:", "standard external CRT followed by dose escalation with endorectal brachytherapy is recommended for cT1-cT2 N+ or cT3 N0-1 tumours less than 5 cm when organ preservation is the aim, in centres with relevant expertise (OPERA: 45 Gy then an external boost of 9 Gy in 5 fractions vs a contact X-ray boost of 90 Gy in 3 fractions)."
     + refs(OPERA), "[I, A]"),
    ("dMMR / MSI-H:", "locally advanced tumours should receive dostarlimab for a planned 6 months (not EMA/FDA approved in this setting), with restaging at 12 and 24 weeks; RT combined with immunotherapy is regarded as experimental."
     + refs(CERCEK), "[II, A; ESCAT I-B]"),
], "Hofheinz RD, Fokas E, Benhaim L, Price TJ, Arnold D, Beets-Tan R, Guren MG, Hospers GAP, Lonardi S, Nagtegaal ID, Perez RO, Cervantes A, Martinelli E, on behalf of the ESMO Guidelines Committee. "
   "Localised rectal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2025;36(9):1007-1024. "
   + PL("Localised rectal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up", "Hofheinz", 2025, pmid=40412553, doi="10.1016/j.annonc.2025.05.528")
   + ". Grades: [level of evidence I-V, grade of recommendation A-E]. Full text read at " + a("https://pure.rug.nl/ws/files/1426553526/1-s2.0-S0923753425007318-main.pdf", "University of Groningen repository (PDF)")
   + " and " + a("https://www.guidelinecentral.com/guideline/4663692/", "Guideline Central")
   + "; some wording is closely paraphrased. One bullet in the neoadjuvant-chemotherapy section whose scope is unclear in the text is not shown. "
   "Target volumes and re-irradiation are not covered. Replaces Glynne-Jones R, et al. Rectal cancer: ESMO Clinical Practice Guidelines. Ann Oncol 2017;28(suppl 4):iv22-iv40 ("
   + a("https://esmo.org/guidelines/gastrointestinal-cancers/rectal-cancer", "ESMO page") + ").")

# ------------------------------------------------------------------ ASCO 2024
ASCO2024 = G("top", "ASCO 2024: locally advanced rectal cancer", [
    ("Work-up:", "test for MSI or MMR status before treatment; high-resolution pelvic MRI with dedicated rectal sequences; a standardised synoptic MRI report (relation to anal verge, sphincter complex, pelvic nodes, MRF, EMVI, tumour deposits).", "Good practice statements"),
    ("TNT (2.1):", "TNT should be offered as initial treatment for low rectal locally advanced cancer and/or higher-risk patients (risk factors: T4, EMVI and/or tumour deposits on MRI, threatened MRF, or threatened intersphincteric plane; the number of risk factors required differs between the recommendation text and Figure 1 of the guideline). The panel recommends against treatment decisions based solely on radiographic nodal assessment."
     + refs(RAPIDO, POLISH2, PRODIGE23, STELLAR), "Evidence quality: moderate to high; Strength: strong"),
    ("Selective omission of RT (2.2):", "middle or upper rectal cancer with extramural invasion of more than 5 mm meeting PROSPECT criteria (T3 N0-N1, sphincter-sparing candidate, MRF not threatened): neoadjuvant fluoropyrimidine/oxaliplatin chemotherapy may be offered, with CRT added selectively if the tumour shrinks by less than 20%."
     + refs(PROSPECT), "Evidence quality: moderate to high; Strength: conditional"),
    ("TNT sequence (3.1):", "chemotherapy after radiation (consolidation) preferred; triplet chemotherapy before CRT may be discussed for patients at greater risk of distant metastases."
     + refs(CAO12, OPRA), "Evidence quality: moderate; Strength: conditional"),
    ("Short- vs long-course RT (4.1):", "if radiation is included in the treatment plan, neoadjuvant long-course CRT is preferred over short-course RT; short-course RT may also be a viable treatment option."
     + refs(RAPIDO5), "Evidence quality: moderate; Strength: conditional"),
    ("Non-operative management (5.1):", "NOM may be discussed as an alternative to TME for patients with a cCR after neoadjuvant therapy, with discussion of functional outcomes, surgical risk, surveillance and ostomy risk."
     + refs(OPRA), "Evidence quality: moderate; Strength: conditional"),
    ("MSI-H / dMMR (6.1):", "immunotherapy is recommended; if contraindicated, the MSS/pMMR options apply (the text notes that dMMR tumours have been shown to be sensitive to CRT)."
     + refs(CERCEK), "Evidence quality: low; Strength: strong"),
], "Scott AJ, Kennedy EB, Berlin J, et al. Management of locally advanced rectal cancer: ASCO guideline. J Clin Oncol 2024;42(28):3355-3375. "
   + PL("Management of Locally Advanced Rectal Cancer: ASCO Guideline", "Scott", 2024, pmid=39116386, doi="10.1200/JCO.24.01160")
   + ". Full text (early-release version) read at " + a("https://sbcp.org.br/wp-content/uploads/2024/08/guideline-asco-2024-reto-1.pdf", "PDF copy (Sociedade Brasileira de Coloproctologia)")
   + "; also " + a("https://synapse.mskcc.org/synapse/works/219572", "MSK Synapse") + " and " + a("https://www.guidelinecentral.com/guideline/3912277", "Guideline Central") + ".")

# ------------------------------------------------------------------ ASTRO 2025 focused update
ASTRO2025 = G("top", "ASTRO 2025 focused update: radiation therapy for rectal cancer", [
    ("Stage II-III:", "neoadjuvant RT is strongly recommended.", ""),
    ("Lower risk of locoregional recurrence:", "omission of RT is conditionally recommended, in favour of neoadjuvant chemotherapy with a favourable response, or upfront surgery.", ""),
    ("T3-T4 or node-positive, receiving neoadjuvant RT:", "TNT is strongly recommended.", ""),
    ("Higher risk of locoregional recurrence:", "TNT with chemotherapy before or after long-course CRT is strongly recommended; TNT with short-course RT followed by chemotherapy is conditionally recommended."
     + refs(RAPIDO, PRODIGE23, STELLAR), ""),
    ("Non-operative management a priority:", "concurrent CRT followed by consolidation chemotherapy is strongly recommended." + refs(OPRA), ""),
    ("Shared decisions:", "dose-fractionation, sequencing and NOM to be decided by multidisciplinary consensus, considering disease extent and location, patient preferences and quality of life.", ""),
    ("Target volumes (2020/2021 guideline, not changed by the update):", "for cT3-4 and/or cN+, the CTV includes the rectum, mesorectum and presacral, internal iliac and obturator nodes [Strong; High]; add the external iliac nodes when the tumour invades an anterior organ or structure [Conditional; Low]; add the inguinal and external iliac nodes when it involves the anal canal [Conditional; Expert opinion].", ""),
    ("Technique (2020/2021 guideline):", "IMRT/VMAT [Conditional; Low], for example when external iliac and/or inguinal nodes are treated or 3D-CRT carries a higher toxicity risk; daily image guidance with IMRT/VMAT [Conditional; Expert opinion]; prone position with a belly board if the CTV excludes the inguinal nodes [Conditional; Low].", ""),
], "Wo JY, Ashman JB, Bhadkamkar NA, et al. Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update. Pract Radiat Oncol 2025;15(2):124-143. "
   + PL("Radiation Therapy for Rectal Cancer: An ASTRO Clinical Practice Guideline Focused Update", "Wo", 2025, pmid=39603501, doi="10.1016/j.prro.2024.11.003")
   + ". Only the abstract of the final paper was read (" + a("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.prro.2024.11.003&resultType=core&format=json", "Europe PMC record")
   + "; " + a("https://mdanderson.elsevierpure.com/en/publications/radiation-therapy-for-rectal-cancer-an-astro-clinical-practice-gu/", "MD Anderson page")
   + "), so the grades of the focused update are not shown; the wording above follows that abstract. The two last lines come from the 2020/2021 guideline (Wo JY, et al. Pract Radiat Oncol 2021), whose treatment-volume question the update did not revise, as summarised by "
   + a("https://guidelinecentral.com/guideline/309890", "Guideline Central") + ", with the strength and quality printed there; OAR dose constraints were not read. See also the "
   + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/rectal-cancer-guideline", "ASTRO guideline page") + ".")

# ------------------------------------------------------------------ NCCN Insights 2024
NCCN = G("top", "NCCN Guidelines Insights: rectal cancer, version 3.2024", [
    ("TNT:", "\"the NCCN panel recommends TNT as the preferred approach for stage II-III rectal cancer\"; induction and consolidation chemotherapy are regarded as equivalent options.", ""),
    ("Selective omission of RT:", "patients meeting PROSPECT criteria who wish to avoid RT may be considered; restage after 12-16 weeks of chemotherapy; regression of more than 20%: surgery without CRT; 20% or less: SCRT or CRT before surgery." + refs(PROSPECT), ""),
    ("Short- vs long-course RT:", "a footnote cautions that SCRT may carry a higher local recurrence risk (RAPIDO 5-year locoregional recurrence 10% vs 6%, P=.027); STELLAR is quoted with 3-year DFS 64.5% vs 62.3%, overall survival 86.5% vs 75.1% (P=.033) and acute grade 3 or higher toxicity 26.5% vs 12.6%."
     + refs(RAPIDO5, STELLAR), ""),
    ("Watch and wait:", "an option for patients with cCR at centres with experienced multidisciplinary teams, after discussion of risk tolerance and surveillance; a new principles section defines cCR criteria, timing, near-cCR and indications for surgery (cited IWWD local regrowth 25.2% at 2 years)." + refs(IWWD), ""),
    ("Surveillance during watch and wait (OPRA-based):", "DRE, flexible sigmoidoscopy and CEA every 4 months for 2 years, then every 6 months in years 3-5; MRI every 6 months for 2 years, then every 12 months in years 3-5; CT chest/abdomen/pelvis annually for 5 years; colonoscopy at years 1 and 5." + refs(OPRA), ""),
    ("dMMR / MSI-H:", "non-operative management after checkpoint inhibitors is in the main algorithm." + refs(CERCEK), ""),
], "Benson AB, Venook AP, Adam M, et al. NCCN Guidelines Insights: Rectal Cancer, Version 3.2024. J Natl Compr Canc Netw 2024;22(6):366-375. "
   + PL("NCCN Guidelines Insights: Rectal Cancer, Version 3.2024", "Benson", 2024, pmid=39151454, doi="10.6004/jnccn.2024.0041")
   + ". Full text read at " + a("https://jnccn.org/view/journals/jnccn/22/6/article-p366.xml", "JNCCN") + " (also " + a("https://synapse.mskcc.org/synapse/works/218125", "MSK Synapse") + "). "
   "The full NCCN guideline needs an NCCN log-in and was not read; only what the Insights paper says is shown. NCCN recommendations are category 2A unless otherwise indicated; categories of individual recommendations were not shown in the Insights text. "
   "The " + a("https://www.nccn.org/guidelines/guidelines-detail?id=1461", "NCCN page") + " listed version 2.2025; the current version could not be checked.")

# ------------------------------------------------------------------ NICE NG151
NICE151 = G("top", "NICE NG151 (England): colorectal cancer, rectal recommendations", [
    ("Early rectal cancer (cT1-T2, cN0, M0):", "offer transanal excision (including TAMIS/TEMS), endoscopic submucosal dissection or TME after discussing the implications of each and reaching a shared decision.", ""),
    ("Early rectal cancer:", "do not offer preoperative radiotherapy to people with cT1-T2 cN0 M0 rectal cancer unless as part of a clinical trial.", ""),
    ("cT1-T2 cN1-N2 M0, or cT3-T4 any cN M0:", "offer preoperative radiotherapy or chemoradiotherapy; offer surgery to people who have a resectable tumour.", ""),
    ("Complete clinical and radiological response:", "inform people who wish to defer surgery that there is a risk of recurrence and that there are no prognostic factors to guide selection for deferral; for those who choose to defer, encourage participation in a clinical trial and ensure data are collected via a national registry.", ""),
    ("Beyond-TME disease:", "consider referring people with locally advanced primary or recurrent rectal cancer that might need multi-visceral or beyond-TME surgery to a specialist centre to discuss exenterative surgery.", ""),
    ("Adjuvant chemotherapy:", "options for stage III rectal cancer treated with short-course RT or no preoperative treatment; people treated with long-course chemoradiotherapy are not covered by this recommendation.", ""),
    ("Follow-up:", "for the first 3 years, to detect local recurrence and distant metastases, including serum CEA and CT chest/abdomen/pelvis; give information on low anterior resection syndrome before sphincter-preserving surgery.", ""),
], "National Institute for Health and Care Excellence. Colorectal cancer. NICE guideline NG151, published 29 January 2020, last updated 15 December 2021. Read at "
   + a("https://www.nice.org.uk/guidance/ng151/resources/colorectal-cancer-pdf-66141835244485", "NICE PDF") + " and " + a("https://nice.org.uk/guidance/ng151/chapter/recommendations", "NICE web chapter")
   + ". NICE does not grade its recommendations; the wording (offer, consider, do not offer) gives their strength. Recommendation numbers are not shown because they differ between the PDF and the web version. "
   "No recommendations were seen on MRI risk groups, short- vs long-course RT, TNT or lateral nodes.")

# ------------------------------------------------------------------ NICE HTG763
NICE763 = G("top", "NICE HTG763 (2025): low-energy contact X-ray brachytherapy", [
    ("Early-stage and locally advanced rectal cancer:", "low-energy contact X-ray brachytherapy can be used as an option when the tumour is 3 cm or less and has not spread beyond stage T3b N1 M0, and the person chooses not to have surgery or the risks of surgery are unacceptably high; people with larger tumours (with limited nodal involvement) may become eligible if neoadjuvant treatment (EBRT with or without chemotherapy) reduces the tumour to 3 cm or less.", ""),
    ("Metastatic rectal cancer:", "more research is needed; use only as part of formal research with ethics approval.", ""),
    ("In practice:", "patient selection by a colorectal multidisciplinary team; only in centres specialising in rectal cancer; outcomes entered into the ColoRectal database (CR-DB).", ""),
], "National Institute for Health and Care Excellence. Low-energy contact X-ray brachytherapy for rectal cancer. Guidance HTG763, published 13 November 2025; replaces IPG809, IPG659 and IPG532. Full text read at "
   + a("https://www.nice.org.uk/guidance/htg763/resources/lowenergy-contact-xray-brachytherapy-for-rectal-cancer-pdf-1809600882571717", "NICE PDF") + ".")

# ------------------------------------------------------------------ JSCCR 2024
JSCCR = G("top", "JSCCR 2024 (Japan): colorectal cancer", [
    ("Indications for RT:", "preoperative RT for cT3 or deeper or cN-positive; postoperative RT for pT3 or deeper, pN-positive, RM1 or RMX; intraoperative RT for RM1 or RMX.", ""),
    ("Purpose:", "adjuvant RT improves local control and preoperative RT may enhance sphincter preservation and resection rates; evidence of a survival benefit is insufficient.", ""),
    ("Timing:", "when sphincter preservation is the goal, surgery 6-8 weeks after completing radiotherapy.", ""),
    ("TNT (CQ12):", "an alternative to preoperative CRT; the optimal regimen has not been established and safety and efficacy need further evaluation.", ""),
    ("Watch and wait after cCR (CQ13):", "not currently recommended.", ""),
    ("Lateral lymph node dissection (CQ10):", "indicated when the lower border of the tumour is distal to the peritoneal reflection and the tumour is cT3 or cT4.", ""),
    ("Local recurrence (CQ14-15):", "resection only when complete resection is expected; for unresectable recurrence, CRT is an option if shrinkage may allow R0 resection.", ""),
    ("Palliative RT:", "pelvic 45-50 Gy at 1.8-2.0 Gy per fraction (fraction size may be increased for a shorter course); bone 30 Gy in 10, 20 Gy in 5 or 8 Gy in 1 fraction (single fraction: higher re-irradiation rate).", ""),
], "Kinugasa Y, Uehara K, Yamaguchi K, et al. Japanese Society for Cancer of the Colon and Rectum (JSCCR) guidelines 2024 for the treatment of colorectal cancer. Int J Clin Oncol 2025;30(12):2410-2463. "
   + PL("Japanese Society for Cancer of the Colon and Rectum (JSCCR) guidelines 2024 for the treatment of colorectal cancer", "Kinugasa", 2025, pmid=41186794, doi="10.1007/s10147-025-02899-8")
   + ". Full text read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12644182", "PMC")
   + ", but the formal graded CQ statements (strength 1-2, evidence A-D, agreement rate) were not in that text; the lines above come from the narrative comments and carry no grade.")

# ------------------------------------------------------------------ ACR / ARS
ACR_ARS = G("top", "ACR Appropriateness Criteria / American Radium Society Appropriate Use Criteria", [
    ("ACR 2015, uT1N0 after local excision:", "pT1N0 with negative margins: observation 9, RT alone 2, CRT 1; positive margins: LAR/APR 9, CRT 2, RT alone 2, observation 1.", "Ratings 1-9"),
    ("ACR 2015, uT2N0 (3 cm, 4 cm from the anal verge):", "LAR/APR 9; local excision then adjuvant CRT 7; neoadjuvant CRT then local excision 7; local excision alone 2; local excision plus RT alone 2.", "Ratings 1-9"),
    ("ACR 2015, dose and technique:", "preoperative 50.4 Gy at 1.8 Gy 9, 45 Gy 7; postoperative 54 Gy 7, 59.4 Gy 3; 3- or 4-field photons 9, IMRT 6, AP/PA 1.", "Ratings 1-9"),
    ("ARS 2024, non-operative management:", "usually appropriate (strongly recommended) when TME would cause a permanent colostomy or poor bowel continence; restaging 8-12 weeks after CRT considered essential, with active surveillance for near-complete or complete response.", ""),
    ("ARS 2024, dose for NOM:", "54-56 Gy in 27-31 fractions with concurrent chemotherapy, followed by consolidation chemotherapy (as suggested by the panel).", ""),
    ("ARS 2024, selected high T3N0 tumours where LAR is feasible:", "primary surgery strongly recommended, with adjuvant chemotherapy considered if node-positive.", ""),
    ("ARS 2026, locoregionally recurrent rectal cancer:", "prior therapy and the site and extent of recurrence shape treatment and prognosis; margin-negative resection is \"the ultimate determinant of survival and local control\"; preoperative systemic therapy, RT or both can shrink tumours and improve the chance of R0 resection; an individualised multidisciplinary approach is recommended (116 studies reviewed).", ""),
], "Rating scale: 1-3 usually not appropriate, 4-6 may be appropriate, 7-9 usually appropriate (modified Delphi / RAND-UCLA). "
   "Russo S, Blackstock AW, Herman JM, et al. ACR Appropriateness Criteria: Local Excision in Early-Stage Rectal Cancer. Am J Clin Oncol 2015;38(5):520-525. "
   + PL("ACR Appropriateness Criteria: Local Excision in Early-Stage Rectal Cancer", "Russo", 2015, pmid=26371522, doi="10.1097/COC.0000000000000197")
   + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10862362", "full text, PMC") + "). "
   "Anker CJ, Tchelebi LT, Selfridge JE, et al. Executive summary of the American Radium Society on appropriate use criteria for nonoperative management of rectal adenocarcinoma: systematic review and guidelines. Int J Radiat Oncol Biol Phys 2024;120(4):946-977. "
   + PL("Executive summary of the American Radium Society on appropriate use criteria for nonoperative management of rectal adenocarcinoma: systematic review and guidelines", "Anker", 2024, pmid=38797496, doi="10.1016/j.ijrobp.2024.05.019")
   + " (abstract read at " + a("https://synapse.mskcc.org/synapse/works/220021", "MSK Synapse") + "; scenario ratings not read). "
   "Executive summary of American Radium Society appropriate use criteria for the treatment of locoregionally recurrent rectal cancer. Cancer 2026 (citation details not seen; summary read at "
   + a("https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-688-du-15-juin-2026/executive-summary-of-american-radium-society-appropriate-use-criteria-for-the-treatment-of-locoregionally-recurrent-rectal-cancer", "Institut national du cancer")
   + "; ratings not read). ARS Local Excision in Rectal Cancer, Int J Radiat Oncol Biol Phys 2019;105(5):977-993: abstract only ("
   + a("https://pure.psu.edu/en/publications/executive-summary-of-the-american-radium-society-appropriate-use-/", "Penn State page") + "), ratings not read. "
   "The ACR radiation-oncology rectal criteria were last published around 2012-2015; the later versions are the ARS criteria.")

# ------------------------------------------------------------------ delineation / technique consensus
CONTOUR = G("top", "Target volume, technique and dose-escalation consensus (ESTRO and others)", [
    ("CTV delineation (Valentini 2016, international consensus):", "7 radiation oncologists in a 7-step process defined a new ontology of structure sets and a table of anatomical boundaries; the main changes concerned the lateral lymph nodes and the ischio-rectal fossa; 7 cases published online as consultation atlases. No graded recommendations.", "Consensus"),
    ("ESTRO technical guideline on IMRT and IGRT (2026):", "supine position preferred; comfortably full bladder; mandatory OARs are the bladder, bowel cavity and femoral heads (others optional); auto-delineation supported for OARs and can be considered for targets; dose metrics defined to minimise GI and GU toxicity; auto-planning and MR-only workflows feasible with proper QA; margins to cover set-up and target-shape variation; daily volumetric image guidance recommended (14 key questions, low-to-moderate evidence and/or consensus).", "Consensus"),
    ("ESTRO consensus on GTV delineation and dose escalation (2026):", "dose escalation defined as RT doses above 54 Gy; MRI-based GTV definition central to dose-escalated RT; dose escalation supports organ preservation in selected patients (Delphi). Individual statements not read.", "Consensus"),
    ("Locally recurrent rectal cancer (PelvEx II group, 2022):", "GTV includes all tumour, including extension into OARs; if tumour lies within fibrosis, the GTV covers the whole fibrotic area; CTV = GTV + 1 cm covering all regions at risk of irradical resection or re-recurrence, not adjusted to spare other organs; multifocal recurrences in one CTV; elective nodal delineation only in RT-naive patients. Large inter-observer variation.", "Consensus"),
], "Valentini V, Gambacorta MA, Barbaro B, et al. International consensus guidelines on Clinical Target Volume delineation in rectal cancer. Radiother Oncol 2016;120(2):195-201. "
   + PL("International consensus guidelines on Clinical Target Volume delineation in rectal cancer", "Valentini", 2016, pmid=27528121, doi="10.1016/j.radonc.2016.07.017")
   + " (abstract read at " + a("https://publicatt.unicatt.it/handle/10807/92538", "Universita Cattolica") + " and " + a("https://lirias.kuleuven.be/handle/123456789/553613", "KU Leuven") + "; boundary table not read). "
   "de Jong R, De Roover R, Devlin L, Gani C, Mantello G, Portik D, Appelt A. ESTRO technical guideline: intensity-modulated radiotherapy and image-guided radiotherapy for rectal cancer. Radiother Oncol 2026;218:111409. "
   + PL("ESTRO technical guideline: intensity modulated radiotherapy and image guided radiotherapy for rectal cancer", "de Jong", 2026, doi="10.1016/j.radonc.2026.111409")
   + " (abstract summary read at " + a("https://research.regionh.dk/da/publications/estro-technical-guideline-intensity-modulated-radiotherapy-and-im/", "Rigshospitalet") + ", "
   + a("https://bibliographie.uni-tuebingen.de/xmlui/handle/10900/181097?show=full", "Tuebingen bibliography") + " and " + a("https://oncodaily.com/voices/estro-466383", "OncoDaily") + "; dose and margin values not read). "
   "Chiloiro G, Romano A, Beets-Tan R, et al. ESTRO consensus guidelines on GTV delineation and dose-escalation in rectal cancer. Clin Transl Radiat Oncol 2026;58:101131"
   + sp(PL("ESTRO consensus guidelines on GTV delineation and dose-escalation in rectal cancer", "Chiloiro", 2026))
   + " (highlights read at " + a("https://researchinformation.umcutrecht.nl/en/publications/estro-consensus-guidelines-on-gtv-delineation-and-dose-escalation/", "UMC Utrecht") + " and " + a("https://oncodaily.com/voices/estro-464888", "OncoDaily") + "). "
   "Piqeur F, Hupkens BJP, Nordkamp S, et al. Development of a consensus-based delineation guideline for locally recurrent rectal cancer. Radiother Oncol 2022;177:214-221. "
   + PL("Development of a consensus-based delineation guideline for locally recurrent rectal cancer", "Piqeur", 2022, pmid=36410547, doi="10.1016/j.radonc.2022.11.008")
   + " (abstract read at " + a("https://scholarlypublications.universiteitleiden.nl/handle/1887/3644090", "Leiden repository") + ").")

# ------------------------------------------------------------------ Fokas 2021 organ-preservation outcomes
FOKAS = G("top", "International consensus 2021: outcome measures for organ preservation", [
    ("cCR and near-cCR:", "Amsterdam/Maastricht criteria recommended; biopsy is not mandatory to define cCR (it adds no diagnostic value, may give false negatives and is not recommended); if a biopsy is negative in near-cCR, longer waiting and reassessment after 6-12 weeks may be considered.", "Consensus"),
    ("Terms:", "\"local regrowth\" (not \"local recurrence\") after an initial cCR; organ-preservation-adapted DFS defined; no consensus on TME-free DFS.", "Consensus"),
    ("Primary endpoints:", "phase 1/2 trials: cCR rate; randomised phase 2/3 with NOM or local excision: organ preservation at 30-36 months; late phase 3 where organ preservation is permitted but not the main aim: organ-preservation-adapted DFS at 3 years.", "Consensus"),
    ("Timing of response assessment (from start of treatment):", "standard SCRT or CRT 12 weeks, then 16-20 weeks if near-cCR; CRT plus brachytherapy 14 weeks, then 20-24 weeks if near-cCR; TNT 24 weeks; prolonged TNT 34-38 weeks.", "Consensus"),
    ("Follow-up:", "CEA 3 times a year in years 1-3 and twice a year in years 4-5; DRE, endoscopy and pelvic MRI 3-4 times a year in years 1-2 and twice a year in years 3-5; chest/abdominal CT 1-2 times in year 1, then yearly in years 2-5.", "Consensus"),
    ("Function and quality of life:", "LARS score preferred; EORTC QLQ-C30 always; assessments at baseline and 3, 12, 24, 36 and 60 months after the NOM or local excision decision; QLQ-CR29 did not reach consensus.", "Consensus"),
], "Fokas E, Appelt A, Glynne-Jones R, et al. International consensus recommendations on key outcome measures for organ preservation after (chemo)radiotherapy in patients with rectal cancer. Nat Rev Clin Oncol 2021;18:805-816"
   + sp(PL("International consensus recommendations on key outcome measures for organ preservation after (chemo)radiotherapy in patients with rectal cancer", "Fokas", 2021))
   + " (DOI/PMID not seen). Delphi; agreement threshold 70% or more per item; final recommendations agreed by the whole panel in round 3. Full text (accepted manuscript) read at "
   + a("https://eprints.whiterose.ac.uk/174957/23/NRCO-21-052_Fokas_V2_rec_clean_1621524828_2.pdf", "White Rose repository") + ".")

# ------------------------------------------------------------------ AJCC Version 9 (Rectum/Staging, green box)
AJCC9 = HTML("after:Current_Staging",
    "<h4>AJCC Version 9 (colon and rectum): what changes</h4>"
    "<p>Effective for cases diagnosed on or after 1 January 2027. Changes as printed in the AJCC summary of updates; the specific T, N and M definitions and the stage-group tables were not read.</p><ul>"
    "<li>Separate protocols for colon and rectum; the rectal stage groups were validated from groups first identified for colon.</li>"
    "<li>Version 9 \"reweights T and N categories and incorporates tumor deposits into revised stage groups\"; T is described as more prognostically important than N in most settings. The 8th-edition hierarchy produced paradoxes (some stage III subgroups did better than some stage II subgroups).</li>"
    "<li>Pathological characterisation of tumour deposits updated.</li>"
    "<li>Posttherapy clinical (yc) stage groups defined in the stage-group table.</li>"
    "<li>Rectal tumour location defined relative to the peritoneal reflection (above, straddling, below).</li>"
    "<li>Internal iliac and obturator nodes are regional nodes for rectal cancer; external iliac nodes remain M1.</li>"
    "<li>Non-operative management after cCR: without resection, a pathological stage cannot be assigned.</li></ul>"
    "<p class=\"src\">American Joint Committee on Cancer. AJCC Cancer Staging System Version 9: Colon and Rectum. Read at: "
    + a("https://www.facs.org/media/zpndtxpa/ajcc-v9-colon-and-rectum-cancer-staging-updates-summary-2027.pdf", "AJCC summary of updates (facs.org PDF)")
    + " only; the protocol itself is sold and was not read.</p>")

# ------------------------------------------------------------------ module interface
GUIDE = "Rectum/Guidelines"
BOXES = [
    (GUIDE, None, None, None, [INTRO, ESMO2025, ASCO2024, ASTRO2025, NCCN, NICE151, NICE763, JSCCR, ACR_ARS, CONTOUR, FOKAS]),
    ("Rectum/Staging", None, None, None, [AJCC9]),
]

NAMES = {
    GUIDE: ["ESMO 2025", "ASCO 2024", "ASTRO 2025 focused update", "NCCN Insights v3.2024", "NICE NG151",
            "NICE HTG763 contact X-ray brachytherapy", "JSCCR 2024", "ACR / American Radium Society criteria",
            "Delineation and technique consensus (Valentini 2016, ESTRO 2026, PelvEx 2022)",
            "Organ-preservation outcome consensus (Fokas 2021)"],
    "Rectum/Staging": ["AJCC Version 9 colon and rectum changes"],
}

UNREADABLE = [
    "ESMO 2025: publisher pages refused; read via the Groningen repository PDF, where one watch-and-wait bullet's scope could not be confirmed (not shown)",
    "ASTRO 2025 focused update: final full text refused; only the abstract (and a public-comment draft, not used for grades) read",
    "ASTRO 2020/2021 guideline: full text not fetched; target volumes read via Guideline Central only; OAR dose constraints not read",
    "NCCN Rectal Cancer: full guideline needs an NCCN log-in (not attempted); only the JNCCN Insights v3.2024 paper read",
    "ASCRS 2023 supplement (Dis Colon Rectum 2024;67:18-31): publisher refused, no open copy, no abstract",
    "JSCCR 2024: graded CQ statements not in the PMC text; narrative comments only",
    "ESTRO IMRT/IGRT technical guideline 2026 and ESTRO GTV/dose-escalation consensus 2026: publisher full texts refused; abstract/highlights only",
    "Valentini 2016 CTV consensus: abstract only (boundary table not read)",
    "ARS appropriate use criteria for local excision (2019) and locoregionally recurrent rectal cancer (2026): ratings not read",
    "AJCC Version 9 colon and rectum protocol: sold; only the AJCC summary of changes read",
]
