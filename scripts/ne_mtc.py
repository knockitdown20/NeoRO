"""Medullary thyroid cancer (page Thyroid/Medullary): staging, postoperative radiotherapy, stereotactic and
radionuclide treatment, phase III systemic trials and guidelines. Sources read 25 December 2026; audit notes in
/home/claude/work/notes/ne_mtc.md. Merged by gen_neuroendocrine.py."""
from neoro_lib import E, S, G, HTML, a, wiki
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Thyroid/Medullary"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
SYST = "Systematic review"


def T(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


# ------------------------------------------------------------------ staging
WANG = PL("A Proposed Modified Staging System for Medullary Thyroid Cancer: A SEER Analysis With Multicenter Validation", "Wang", 2023, doi="10.1093/oncolo/oyad165")
STAGING = HTML("after:Staging",
    "<h4>AJCC/UICC 8th edition for medullary carcinoma</h4>"
    "<p>The list below is the older, shortened one. In the 8th edition a tumour of more than 4 cm without nodes is stage II, not III, and lateral neck nodes without distant spread are stage IVA.</p>"
    + T("TNM categories", ["Category", "Definition"], [
        ["T1 / T2", "2 cm or less / more than 2 cm to 4 cm, limited to the thyroid"],
        ["T3", "More than 4 cm limited to the thyroid, or gross extension into the strap muscles only"],
        ["T4a", "Gross extension into subcutaneous soft tissue, larynx, trachea, oesophagus or recurrent laryngeal nerve"],
        ["T4b", "Invasion of the prevertebral fascia, or encasement of the carotid artery or mediastinal vessels"],
        ["N1a / N1b", "Level VI or VII nodes / lateral neck (levels I-V) or retropharyngeal nodes"],
        ["M1", "Distant metastasis"],
    ])
    + T("Stage groups", ["Stage", "TNM"], [
        ["I", "T1 N0 M0"], ["II", "T2-3 N0 M0"], ["III", "T1-3 N1a M0"], ["IVA", "T1-3 N1b M0; T4a any N M0"],
        ["IVB", "T4b any N M0"], ["IVC", "Any T, any N, M1"],
    ])
    + "@@REFINED@@"
    + '<p class="src">Read at: ' + a(PMC + "PMC10769787", "Wang 2023 (PMC), which prints the 8th edition definitions") + "@@REFSRC@@</p>")

# ------------------------------------------------------------------ postoperative RT
ROWELL = E("Rowell 2019", "external beam RT for medullary carcinoma, mostly postoperative", [
    "27 non-randomised studies; no randomised study was found.",
    "Radiother Oncol 2019;136:113-120." + sp(PL("The role of external beam radiotherapy in the management of medullary carcinoma of the thyroid: A systematic review", "Rowell", 2019, pmid=31015112)),
    "Locoregional relapse: RT lowered the risk by at least 38% in a meta-analysis of 4 studies, most clearly with positive nodes, extrathyroidal extension or residual disease.",
    "Overall survival: no consistent effect.",
    "Unresectable disease: complete response in 13 of 63 patients (21%).",
    "The review supports 60 Gy or more, with less than two months between surgery and RT.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/31015112/")], tags=[META, ABS])

OW = E("NCDB (Ow 2022)", "surgery plus RT vs surgery alone, stage III-IV M0 with positive nodes", [
    "1370 patients diagnosed 2008-2016: 258 with RT, 1112 without. RT dose not reported.",
    "Ow TJ, Mehta V, Kim S, et al. Ann Surg Oncol 2022;29(4):2582-2591." + sp(PL("Evaluation of Survival and Post-operative Radiation Among Patients with Advanced Medullary Thyroid Carcinoma: An Analysis of the National Cancer Database", "Ow", 2022, pmid=35067791, doi="10.1245/s10434-021-11158-9")),
    "Mortality was higher with RT: adjusted HR 1.784 (95% CI 1.313-2.426), p=0.0002; propensity matched (174 vs 174) HR 1.738 (1.152-2.621).",
    "The authors warn that unmeasured confounding and patient selection may explain this. Local control was not available.",
], read=[("PMC full text", PMC + "PMC8940671")], tags=[REG])

JIN = E("SEER (Jin 2021)", "RT vs no RT after total or near-total thyroidectomy, locoregional disease", [
    "2046 patients, 152 with RT; propensity score matched.",
    "Jin M, Megwalu UC, Noel JE. Otolaryngol Head Neck Surg 2021;164(1):97-103." + sp(PL("External Beam Radiotherapy for Medullary Thyroid Cancer Following Total or Near-Total Thyroidectomy", "Jin", 2021, doi="10.1177/0194599820947696")),
    "5-year OS 70.7% with RT vs 77.3% without; 10-year 52.3% vs 58.3%. OS HR 1.12 (95% CI 0.76-1.65); disease-specific survival HR 1.66 (0.93-2.95).",
    "Conclusion: RT was not associated with better survival.",
], read=[("journal abstract (Ovid)", "https://www.ovid.com/journals/othns/abstract/10.1177/0194599820947696~external-beam-radiotherapy-for-medullary-thyroid-cancer")], tags=[REG, ABS])

MART = E("SEER (Martinez 2010)", "RT vs no RT after total thyroidectomy and node removal", [
    "534 patients, 1988-2004; 66 (12.4%) had RT.",
    "Martinez SR, et al. J Surg Oncol 2010." + sp(PL("Adjuvant external beam radiation for medullary thyroid carcinoma", "Martinez", 2010)),
    "Node-positive patients: 10-year OS 87% with RT vs 70% without (log-rank p&lt;0.05), but no difference after adjustment (HR for no RT 1.31, 95% CI 0.52-3.25, p=0.57).",
    "All patients, adjusted: HR for no RT 1.39 (0.57-3.37), p=0.47.",
], read=[("PMC full text", PMC + "PMC2908956")], tags=[REG])

# ------------------------------------------------------------------ systemic
LIB = E("LIBRETTO-531 (NCT04211337)", "first-line selpercatinib vs cabozantinib or vandetanib, RET-mutant progressive advanced disease", [
    "Randomised phase III, open label; 291 patients (193 with selpercatinib). Primary endpoint PFS by blinded review.",
    "Hadoux J, Elisei R, Brose MS, et al. N Engl J Med 2023;389(20):1851-1861." + sp(PL("Phase 3 Trial of Selpercatinib in Advanced RET-Mutant Medullary Thyroid Cancer", "Hadoux", 2023, pmid=37870969, doi="10.1056/NEJMoa2309719")),
    ("First report (median follow-up 12 months):", [
        "PFS: median not reached vs 16.8 months; HR 0.28 (95% CI 0.16-0.48), p&lt;0.001; 12-month 86.8% vs 65.7%.",
        "Treatment failure-free survival HR 0.25 (0.15-0.42), p&lt;0.001. Response 69.4% vs 38.8%.",
        "Stopped for adverse events: 4.7% vs 26.8%.",
    ]),
    ("Update, ESMO 2026 (abstract 4208O; data to 12 January 2026; median OS follow-up 45.4 vs 47 months):", [
        "OS HR 0.34 (95% CI 0.19-0.59), p&lt;0.0001; 3-year 92% vs 75%, 4-year 87.1% vs 66.8%.",
        "3-year PFS 75% vs 25%; HR 0.21 (0.14-0.30), p&lt;0.0001.",
        "44% of control patients who progressed crossed over to selpercatinib.",
    ]),
], read=[("MD Anderson record (abstract)", "https://mdanderson.elsevierpure.com/en/publications/phase-3-trial-of-selpercatinib-in-advanced-ret-mutant-medullary-t"),
         ("ASCO Post, ESMO 2026", "https://ascopost.com/news/october-2026/selpercatinib-sacituzumab-govitecan-show-activity-in-thyroid-cancer-subtypes/")], tags=["Phase III", ABS])

ZETA = E("ZETA (vandetanib; NCT00410761)", "vandetanib 300 mg daily vs placebo, locally advanced or metastatic disease", [
    "Randomised phase III, double blind, 2006-2007; 331 patients (231 vs 100); median follow-up 24 months. Primary endpoint PFS.",
    "Wells SA Jr, Robinson BG, Gagel RF, et al. J Clin Oncol 2012;30(2):134-141." + sp(PL("Vandetanib in patients with locally advanced or metastatic medullary thyroid cancer: a randomized, double-blind phase III trial", "Wells", 2012, pmid=22025146, doi="10.1200/JCO.2011.35.5040")),
    "PFS HR 0.46 (95% CI 0.31-0.69), p&lt;0.001; 6-month 83% vs 63%; median 19.3 months with placebo, not reached with vandetanib (30.5 months predicted).",
    "OS HR 0.89 (0.48-1.65), immature. In a later UK appraisal (median follow-up 105 months, licensed population) there was no significant OS benefit; 80% of placebo patients had crossed over.",
    "Symptomatic and progressive disease (post hoc, 184 patients): PFS 21.4 vs 8.4 months, HR 0.43; OS HR 1.08 (p=0.71)." + sp(PL("Efficacy and Safety of Vandetanib in Progressive and Symptomatic Medullary Thyroid Cancer: Post Hoc Analysis From the ZETA Trial", "Kreissl", 2020, doi="10.1200/JCO.19.02790")),
    "Grade 3 or higher QTc prolongation 8% vs 1%.",
], read=[("PMC full text", PMC + "PMC3675689"), ("NICE TA550", "https://www.nice.org.uk/guidance/ta550/chapter/committee-discussion"),
         ("ASCO Post (post hoc analysis)", "https://ascopost.com/articles/2020/07-july/post-hoc-analysis-of-outcomes-with-vandetanib-for-progressive-and-symptomatic-medullary-thyroid-cancer/")], tags=["Phase III"])

EXAM = E("EXAM (cabozantinib; NCT00704730)", "cabozantinib 140 mg daily vs placebo, progressive metastatic disease", [
    "Randomised phase III, double blind; 330 patients (219 vs 111). Primary endpoint PFS; final OS after at least 42 months of follow-up.",
    "Schlumberger M, et al. Ann Oncol 2017;28(11):2813-2819." + sp(PL("Overall survival analysis of EXAM, a phase III trial of cabozantinib in patients with radiographically progressive medullary thyroid carcinoma", "Schlumberger", 2017, pmid=29045520, doi="10.1093/annonc/mdx479")),
    "PFS 11.2 vs 4.0 months; HR 0.28 (95% CI 0.19-0.40), p&lt;0.001.",
    "Final OS 26.6 vs 21.1 months; HR 0.85 (0.64-1.12), p=0.24, not significant.",
    "RET M918T-positive tumours (exploratory): OS 44.3 vs 18.9 months; HR 0.60 (0.38-0.94), p=0.03.",
    "Grade 3 or higher with cabozantinib: diarrhoea 21.5%, hand-foot syndrome 12.6%.",
], read=[("PMC full text", PMC + "PMC5834040")], tags=["Phase III"])

EXMR = E("EXAMINER (NCT01896479)", "cabozantinib 60 mg tablet vs 140 mg capsule, progressive metastatic disease", [
    "Randomised, double blind, non-inferiority; 247 patients (123 vs 124). Primary endpoint PFS, margin 1.58.",
    "Capdevila J, Klochikhin A, Leboulleux S, et al. Thyroid 2022;32(5):515-524." + sp(PL("A Randomized, Double-Blind Noninferiority Study to Evaluate the Efficacy of the Cabozantinib Tablet at 60 mg Per Day Compared with the Cabozantinib Capsule at 140 mg Per Day in Patients with Progressive, Metastatic Medullary Thyroid Cancer", "Capdevila", 2022, doi="10.1089/thy.2022.0027")),
    "PFS 11.0 vs 13.9 months; HR 1.24 (95% CI 0.90-1.70), p=0.19: non-inferiority not shown. Response 33% in both arms.",
    "Grade 3-4 adverse events 63% vs 72%; dose reductions 69% vs 81%.",
], read=[("Leiden repository (abstract)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3566796")], tags=["Randomised", ABS])

ANL = E("ALTER01031 (anlotinib, China; NCT02586350)", "anlotinib 12 mg (14 of every 21 days) vs placebo, advanced disease", [
    "Randomised phase IIb, double blind; 91 patients (62 vs 29).",
    "Li D, Chi Y, Chen X, et al. Clin Cancer Res 2021." + sp(PL("Anlotinib in Locally Advanced or Metastatic Medullary Thyroid Carcinoma: A Randomized, Double-Blind Phase IIB Trial", "Li", 2021)) + " Numbers from a later sub-analysis: Zhao J, et al. Front Oncol 2022." + sp(PL("Anlotinib in patients with medullary thyroid carcinoma with negative prognostic factors: A sub-analysis based on the ALTER01031 study", "Zhao", 2022, doi="10.3389/fonc.2022.852032")),
    "PFS 20.7 vs 11.1 months; HR 0.53 (95% CI 0.30-0.95), p=0.029. Response 48.4% with anlotinib.",
    "OS HR 0.92 (0.43-1.97), immature, with crossover.",
], read=[("PMC full text (Zhao 2022)", PMC + "PMC9722716")], tags=[RP2])


# ------------------------------------------------------------------ radiotherapy series
GROEN = E("MSKCC and Groningen (Groen 2019)", "surgery plus postoperative RT vs surgery alone, two centres", [
    "297 patients: 46 with postoperative RT (1990-2016), 251 with surgery alone (2000-2016). Median 65.4 Gy (range 23.4-70.0) in 33 fractions.",
    "Groen AH, Beckham TH, Links TP, et al. J Surg Oncol 2019 (online);121(2)." + sp(PL("Outcomes of surgery and postoperative radiation therapy in managing medullary thyroid carcinoma", "Groen", 2019, pmid=31733124, doi="10.1002/jso.25761")),
    "Median follow-up of survivors 59 months (27.3 months for the RT cohort).",
    "10-year locoregional failure 16.9% with RT (95% CI 7.1-30.2%) and 30.2% with surgery alone; distant failure 55.2% and 24.9%. The authors stress that the two groups cannot be compared directly.",
    "5-year OS 44.3% with RT and 89.3% with surgery alone; RT was given to higher-risk patients.",
    "Toxicity was not reported. Conclusion: effective local control was seen after RT for high-risk features.",
], read=[("PMC full text", PMC + "PMC8011335"), ("Weill Cornell record (citation and abstract)", "https://vivo.weill.cornell.edu/display/pubid31733124")], tags=[RETRO])

SCHW = E("Schwartz 2008", "postoperative RT, stage IVa-c disease", [
    "34 consecutive patients: 10 with recurrent disease, 16 with mediastinal involvement, 12 with positive margins, 10 with distant metastases. Median 60 Gy; median follow-up 46.5 months.",
    "Schwartz et al. Head Neck 2008." + sp(PL("Postoperative radiotherapy for advanced medullary thyroid cancer--local disease control in the modern era", "Schwartz", 2008)),
    "At 5 years: locoregional relapse-free 87%, disease-specific survival 62%, OS 56%.",
    "Symptomatic chronic morbidity in 2 patients (printed as 9%).",
], read=[("Scilit (abstract)", "https://www.scilit.net/publications/3403ecbf675e6357ed94ca6d4943ae3c")], tags=[RETRO, ABS])

CALL = E("Mayo Clinic (Call 2013)", "adjuvant, salvage or palliative RT", [
    "17 patients diagnosed 1970-2007; median follow-up 3.4 years. Median dose 60.8 Gy adjuvant, 59.4 Gy salvage, 30 Gy palliative.",
    "Call JA, Caudill JS, McIver B, Foote RL. Rare Tumors 2013;5(3):e37." + sp(PL("A Role for Radiotherapy in the Management of Advanced Medullary Thyroid Carcinoma: the Mayo Clinic Experience", "Call", 2013, pmid=24179649, doi="10.4081/rt.2013.e37")),
    "Adjuvant: no relapse in the treated volume in 6 patients. Salvage: lasting local control in 3 of 5. Palliative: control at 45% of sites.",
    "5-year OS 44%, 10-year 19%.",
    "The paper also quotes the Brierley series (the 1996 report below): 10-year locoregional relapse-free rate 86% with RT vs 52% without in patients at risk.",
], read=[("PMC full text", PMC + "PMC3804812")], tags=[RETRO])

ESMOA = E("ESMO Asia 2020 (abstract 437P)", "adjuvant RT for advanced disease vs no RT where not needed, one centre", [
    "41 patients treated 2000-2018; 60 Gy, with a boost to gross residual disease up to 66 Gy; median follow-up 12 years.",
    "Locoregional relapse 3 (15.7%) after RT vs 2 (9%) in patients who did not need it; OS similar (p=0.31).",
    "No late grade 3-4 effects; acute mucositis and dermatitis grade 1-2 only.",
], read=[("ESMO OncologyPRO", "https://oncologypro.esmo.org/meeting-resources/esmo-asia-virtual-congress-2020/long-term-efficacy-and-toxicity-outcome-of-adjuvant-external-beam-radiotherapy-for-medullary-thyroid-cancer-a-single-institution-cohort-study?page=32")], tags=[RETRO, CONG])

KUK = E("Kukulska 2021 (Poland)", "stereotactic RT for medullary carcinoma", [
    "11 patients, 16 lesions (10 bone, 2 nodal, 2 liver, 1 primary, 1 thyroid bed); 5-12 Gy per fraction, total 8-44 Gy, mostly in 1-3 fractions. Median follow-up 1.5 years.",
    "Kukulska A, Krajewska J, Kolosza Z, et al. 2021." + sp(PL("Stereotactic radiotherapy is a useful treatment option for patients with medullary thyroid cancer", "Kukulska", 2021, doi="10.1186/s12902-021-00832-4")),
    "14 of 16 lesions stable (8 of them had been growing) and 2 partial responses; no treated lesion progressed later. No severe toxicity.",
], read=[("PMC full text", PMC + "PMC8353818/")], tags=[RETRO])

GUI = E("Gui 2026 (USA)", "stereotactic RT for thyroid cancer, all histologies", [
    "32 patients, 66 lesions, only 7 of them medullary; 16-18 Gy in 1, 24-27 Gy in 3 or 35-45 Gy in 5 fractions. Median follow-up 15 months.",
    "Gui B, Sekar J, Locke M, et al. Front Oncol 2026;16:1898567." + sp(PL("Local control after stereotactic radiation for thyroid cancer: a histology risk-stratified analysis", "Gui", 2026, pmid=42876475, doi="10.3389/fonc.2026.1898567")),
    "Crude local control 95.1% (58 of 61 lesions) in the low-risk histology group, which included medullary; no separate medullary figure. No grade 3 or higher toxicity.",
], read=[("PMC full text", PMC + "PMC13661363/")], tags=[RETRO])

NMA = E("Network meta-analysis (Wang 2026)", "RET-targeted and multikinase inhibitors in advanced disease", [
    "5 randomised trials, 1076 patients: ZETA, EXAM, ALTER01031, LIBRETTO-531 and EORTC-1209 (nintedanib).",
    "Wang J, Cao G, Liu Y, et al. Front Endocrinol 2026;17." + sp(PL("Selpercatinib versus multi-kinase inhibitors for advanced medullary thyroid cancer: a network meta-analysis of RET-targeted therapies", "Wang", 2026, pmid=42440541, doi="10.3389/fendo.2026.1851074")),
    "PFS vs placebo: selpercatinib HR 0.10 (95% CI 0.05-0.18), cabozantinib 0.28, vandetanib 0.46.",
    "The selpercatinib figure is indirect: LIBRETTO-531 had no placebo arm and was linked through a weighted mix of EXAM and ZETA. Certainty moderate. Only LIBRETTO-531 was limited to untreated RET-mutant disease. OS was not pooled.",
], read=[("journal full text", "https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2026.1851074/full")], tags=[META])

# ------------------------------------------------------------------ guidelines
ATA = G("after:Guidelines", "ATA 2015: medullary thyroid carcinoma (revised guideline)", [
    ("Adjuvant RT:", "Postoperative RT to the neck and mediastinum should be considered in patients at high risk of local recurrence.", "Grade C"),
    ("Extensive or metastatic disease:", "With extensive disease, RT, systemic treatment and other non-surgical treatments should be considered.", "Grade C"),
    ("Brain metastases:", "Isolated metastases: candidates for resection or RT. Multiple metastases: whole brain RT is described as indicated.", "Grade C"),
    ("Spinal cord compression:", "Urgent glucocorticoids and surgical decompression; RT alone if surgery is not possible.", "Grade C"),
    ("Bone metastases:", "For fractures, options include surgery, thermoablation, cement injection and RT. Denosumab or bisphosphonates for painful metastases.", "Grade C"),
    ("Radioiodine:", "Not indicated after thyroidectomy; to be considered only when the tumour also contains papillary or follicular carcinoma.", "Grade E"),
    ("Radiolabelled molecules:", "May be considered in selected patients, ideally within a trial.", "Grade C"),
    ("Surgery:", "Total thyroidectomy and central neck dissection when there are no neck or distant metastases.", "Grade B"),
    ("Systemic treatment:", "Vandetanib or cabozantinib as single-agent first-line treatment. This predates selective RET inhibitors.", "Grade A"),
], "Read at: " + a("https://www.guidelinecentral.com/guideline/7120/", "ATA guideline summary (Guideline Central)") + ". Full text: " + a(PMC + "PMC4490627/", "PMC") + " (read in part). It replaces the 2009 guideline listed below. The search of 25 December 2026 found no newer ATA guideline for medullary carcinoma; the 2025 ATA guideline covers differentiated cancer.")

ESMO = G("after:Guidelines", "ESMO 2022: update on systemic treatment", [
    ("RET testing:", "Recommendation on RET testing in medullary carcinoma.", "[III, A]"),
    ("Selpercatinib:", "Recommendation for use in RET-mutant disease.", "[V, B]"),
    ("Pralsetinib:", "Recommendation for use in RET-mutant disease (marked as US approval).", "[V, B]"),
], "Ann Oncol 2022;33(7):674-684, " + a("https://doi.org/10.1016/j.annonc.2022.04.009", "doi:10.1016/j.annonc.2022.04.009") + ". Published before the LIBRETTO-531 results; no radiotherapy recommendation was noted when it was read.")

UK = G("after:Guidelines", "UK national multidisciplinary guidelines 2016", [
    ("Radiotherapy:", "May be useful for controlling local symptoms in inoperable disease. The text adds that it can improve relapse-free survival after central or lateral neck surgery when macroscopic or microscopic residual disease remains.", "R"),
    ("Surgery:", "Total thyroidectomy and central neck dissection for tumours over 5 mm; selective dissection (levels IIa-Vb) for lateral nodes.", "R"),
    ("Systemic treatment:", "Tyrosine kinase inhibitors may help to control local symptoms.", "R"),
], "Mitchell AL, Gandhi A, Scott-Coombes D, Perros P. J Laryngol Otol 2016;130(Suppl 2):S150-S160. Read at: " + a(PMC + "PMC4873931/", "PMC full text") + ", " + a("https://pubmed.ncbi.nlm.nih.gov/27841128/", "PubMed") + ". The sentence on residual disease is text, not a graded recommendation.")

# ------------------------------------------------------------------ assembly
STAGING = STAGING.replace("@@REFINED@@", "").replace("@@REFSRC@@", sp(WANG))
BOXES = [
    (P, STAGING),
    (P, S("after:Treatment", "Systemic treatment: phase III and randomised trials", [LIB, ZETA, EXAM, EXMR, ANL, NMA])),
    (P, S("after:Adjuvant_Radiation", "Postoperative radiotherapy: review, registries and series", [ROWELL, OW, JIN, MART, GROEN, SCHW, CALL, ESMOA],
          intro="The 2019 systematic review found no randomised trial of radiotherapy in medullary thyroid cancer, and none was found in our search. Series suggest better neck control in high-risk patients; registries show no survival gain.")),
    (P, S("after:Adjuvant_Radiation", "Stereotactic radiotherapy for metastases", [KUK, GUI])),
    (P, ATA), (P, ESMO), (P, UK),
]
NAMES = {P: ["AJCC 8th edition staging", "LIBRETTO-531", "ZETA", "EXAM", "EXAMINER", "ALTER01031", "Network meta-analysis (Wang 2026)", "Rowell 2019", "NCDB (Ow 2022)",
             "SEER (Jin 2021, Martinez 2010)", "MSKCC and Groningen (Groen 2019)", "Schwartz 2008", "Mayo Clinic (Call 2013)", "stereotactic RT (Kukulska 2021, Gui 2026)", "ATA 2015", "ESMO 2022", "UK 2016"]}
UNREADABLE = [
    "ASCO guideline on systemic treatment of thyroid cancer (Saba, J Clin Oncol, April 2026; doi 10.1200/JCO-26-00235): the medullary recommendations could not be read (publisher page gave a cookie error; news pages omit them)",
    "ESMO 2019 thyroid guideline: radiotherapy recommendations for medullary carcinoma and their grades not read (only an unofficial copy was found)",
    "ATA 2015 full text: only the first part was readable; recommendations taken from the Guideline Central summary",
    "Single-institute adjuvant RT analysis 2024 (PubMed 39207088): PubMed fetches were rate limited twice",
    "Definitive RT for oligometastatic and oligoprogressive thyroid cancer (JNCCN, vol 23 issue 1), ENDOCAN-TUTHYREF consensus on refractory medullary cancer, and the published commentary on the Wang 2026 network meta-analysis: found, not read",
    "Not searched: NCCN, the AHNS radiotherapy statement (one search, not found), PRRT series, EORTC-1209 (nintedanib) and ARROW (pralsetinib) as separate entries",
]
NO_RESULTS = []
ERRORS = ["Thyroid/Medullary: the staging list is an older, shortened version. It puts tumours over 4 cm in stage III; the AJCC 8th edition puts T2-3 N0 M0 in stage II and T1-3 N1a M0 in stage III. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC10769787"]
