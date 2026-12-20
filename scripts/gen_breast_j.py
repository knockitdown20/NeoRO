"""NeoRO breast chapter, topic J (second pass): remaining breast pages and guidelines missing from the first pass.

Pages: Breast/Staging (AJCC 8th edition and AJCC Version 9), Breast/Breast_overview (epidemiology, screening),
Breast/NSABP_trials (pointer list of newer reports), Breast/DCIS/Van_Nuys (USC/VNPI update and validation),
Sarcoma/Breast_sarcoma (Italian Sarcoma Group consensus), Breast/Advanced_breast (preoperative RT), plus guideline boxes for
hereditary breast cancer (Tung 2020), management of the axilla (Brackstone 2021), the ESTRO-ACROP setup guideline (2023)
and a validation of the ESTRO delineation guideline (DBCG Skagen Trial 1). Numbers were read at the sources in each
"Read at" line during the December 2026 research session (notes: topic J). Nothing here comes from other sources.
Pagets and Benign: nothing added (no level-1 evidence or RT guideline found).
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401


def ra(*links):
    """'Read at' links: ra(("label", url), ...)."""
    return "Read at: " + "; ".join(a(u, l) for l, u in links) + "."


def li(text):
    return f"<li>{text}</li>"


# ================================================================== Breast/Staging
U_GIUL17 = "https://pubmed.ncbi.nlm.nih.gov/28294295/"
U_GIUL18 = "https://doi.org/10.1245/s10434-018-6486-6"
U_WEISS = "https://pmc.ncbi.nlm.nih.gov/articles/PMC5838705"
U_V9 = "https://www.facs.org/media/2y3pblbr/ajcc-v9-breast-cancer-staging-updates-summary-2027.pdf"
U_V9PAGE = "https://www.facs.org/quality-programs/cancer-programs/american-joint-committee-on-cancer/version-9/"
U_V9TABLE = "https://www.facs.org/media/4rkpk021/ajcc-current-staging-system.pdf"

STAGING_TOP = HTML("top", (
    "<h3>Where staging stands now (December 2026)</h3><ul>"
    "<li>The <b>AJCC 8th edition</b> (cancers diagnosed from 1 January 2018; corrected tables posted online November 2017) "
    "kept the anatomic TNM categories but added clinical and pathological <b>prognostic stage groups</b> built from grade, "
    "ER, PR and HER2, and lets a low Oncotype DX recurrence score assign stage IA. The book's \"Prognostic Stage Grouping\" "
    "heading below is empty; the box under \"8th Edition\" describes it.</li>"
    "<li>In a retrospective validation (MD Anderson, n=3,327; California Cancer Registry, n=54,727), prognostic stage "
    "re-assigned 52-58% of patients and separated disease-specific survival better than anatomic stage.</li>"
    "<li><b>AJCC Version 9</b> for breast applies to cancers diagnosed on or after 1 January 2027, so the 8th edition "
    "covers diagnoses through 2026. Version 9 changes pN3 and cN3 (level III nodes), needle-biopsy nodal staging, adds "
    "stages IVA to IVD for de novo metastatic disease and adds post-therapy pathological stage groups by response to "
    "neoadjuvant therapy.</li>"
    "<li>The section headed AJCC 7th edition (2009) below is no longer current.</li></ul>"
    "<p>Details are in the boxes under \"Current staging\" and \"8th Edition\" below. Molecular subtypes and genomic assays "
    "in treatment decisions: " + wiki("Breast/Breast_chemotherapy", "Breast chemotherapy") + ".</p>"))

AJCC8 = E("AJCC 8th edition, breast (American Joint Committee on Cancer)",
          "main changes from the 7th edition", [
    "2017 -- Giuliano AE, Connolly JL, Edge SB, et al. \"Breast Cancer - Major changes in the American Joint Committee on "
    "Cancer eighth edition cancer staging manual.\" CA Cancer J Clin 2017;67(4):290-303, " + doi("10.3322/caac.21393")
    + ", " + pm(28294295) + ". Abstract only: the panel added biologic factors while keeping the anatomic TNM framework, "
    "and meant the system as a platform to be updated online.",
    "2018 -- Giuliano AE, Edge SB, Hortobagyi GN. \"Eighth Edition of the AJCC Cancer Staging Manual: Breast Cancer.\" "
    "Ann Surg Oncol 2018;25:1783-1785, " + doi("10.1245/s10434-018-6486-6") + ". Corrected tables were posted online in "
    "November 2017; the edition applies to cancers diagnosed on or after 1 January 2018. No separate 2018 breast revision "
    "is described in this paper.",
    ("Changes, as read in the 2018 paper:", [
        "TNM anatomic categories kept, but ER, PR, HER2 and histologic grade (Nottingham) added to make prognostic stage "
        "groups; the authors call this \"conceptually a radical departure\". Markers are tested per ASCO/CAP guidelines. "
        "Ki-67 was excluded because of poor interobserver reproducibility.",
        "Two prognostic stage groups: <b>Clinical Prognostic Stage</b> (examination and imaging plus the four biomarkers, "
        "before any systemic therapy) and <b>Pathological Prognostic Stage</b> (adds surgical pT and pN; described as the "
        "most accurate predictor of outcome).",
        "Anatomic stage groups are kept for use where biomarkers cannot be obtained.",
        "After neoadjuvant therapy there is no separate prognostic group: ypT and ypN are recorded with the response, and "
        "biomarkers do not modify the y-stage.",
        "Multigene assays: only Oncotype DX (21-gene) was judged sufficiently validated (TAILORx). T1-T2 N0, ER-positive, "
        "HER2-negative cancer with a recurrence score of 10 or less (under 11) is stage IA. MammaPrint and other assays "
        "were not included, to be re-evaluated.",
        "LCIS removed from Tis (already noted in the book).",
    ]),
    "The full prognostic stage tables (T, N, grade, ER, PR and HER2 combinations) were not read in this update and are "
    "not reproduced here; see the CA Cancer J Clin paper.",
], read=[("PubMed abstract (Giuliano 2017)", U_GIUL17), ("Ann Surg Oncol 2018", U_GIUL18)])

WEISS = E("Weiss et al. (MD Anderson and California Cancer Registry)",
          "validation of AJCC 8th edition prognostic stage vs anatomic stage", [
    "Retrospective. MD Anderson, surgery first, 2007-2013 (n=3,327; median follow-up 5 years) and California Cancer "
    "Registry, 2005-2009 (n=54,727; median follow-up 7 years); no neoadjuvant therapy. Oncotype DX scores were not used "
    "(not available for all patients).",
    "2018 -- Weiss A, Chavez-MacGregor M, Lichtensztajn DY, et al. JAMA Oncol 2018;4(2):203-209 (online December 2017), "
    + doi("10.1001/jamaoncol.2017.4298") + ", " + pm(29222540) + ".",
    "Re-staged by prognostic vs anatomic stage: MD Anderson upstaged 29.5%, downstaged 28.1%, not assignable 13.6%; "
    "California registry upstaged 31.0%, downstaged 20.6%, not assignable 6.8%.",
    "Disease-specific survival, C index prognostic vs anatomic stage: MD Anderson 0.8357 vs 0.737; California registry "
    "0.8426 vs 0.8097 (both P &lt; .001); Akaike information criterion lower for prognostic stage.",
    "Conclusion: prognostic stage gave more accurate prognostic information than anatomic stage alone.",
], read=[("full text (PMC)", U_WEISS)], tags=["Not randomised"])

AJCC9 = HTML("after:Current_staging", (
    "<h4>AJCC Version 9, breast: applies to cancers diagnosed on or after 1 January 2027</h4>"
    "<p>From the official AJCC summary only: Edge SB, Hortobagyi GN, on behalf of the AJCC Version 9 Breast Cancer Expert "
    "Panel. AJCC Version 9 Breast Cancer Staging Updates, summary (American College of Surgeons; no date shown). The "
    "American College of Surgeons states that the new protocols apply to cases diagnosed on or after 1 January 2027, and "
    "AJCC Staging Online was due to be updated on 4 January 2027. The full Version 9 protocol and any journal paper were "
    "not read. Changes, as read in the summary:</p><ul>"
    + li("No new prognostic factors in clinical or pathological prognostic staging. Ki-67 and TILs were not added "
         "(\"limited large-scale data, concerns about assay reproducibility, and variability in reporting\").")
    + li("<b>T:</b> clarified rules for multiple synchronous cancers in one breast and for the (m) suffix.")
    + li("<b>N:</b> pN3 is now based on the number of positive axillary nodes, not on involvement of level III; level III "
         "(infraclavicular) nodes are removed from cN3.")
    + li("A positive needle biopsy of a clinically suspicious node without excision can assign pN1 and a pathological stage; "
         "a negative needle biopsy without excision cannot assign pN0 (coded pNX, no pathological stage).")
    + li("<b>M:</b> new stages IVA, IVB, IVC and IVD for de novo metastatic disease, built from National Cancer Database "
         "(NCDB) data by biologic subtype (grade, HER2, ER, PR) and extent of metastases.")
    + li("New <b>post-therapy pathological stage groups</b>: three parallel schemas by response to neoadjuvant chemotherapy "
         "and/or immunotherapy (complete, partial, no response or progression), from NCDB data; not for neoadjuvant "
         "endocrine therapy alone or for patients without surgery.")
    + li("Not covered in the summary (not read): changes to the prognostic stage tables, grade, biomarker cut-offs, "
         "multigene assays and DCIS.")
    + "</ul><p>" + ra(("AJCC Version 9 breast summary (PDF)", U_V9), ("ACS Version 9 page", U_V9PAGE),
                      ("AJCC current staging table", U_V9TABLE)) + "</p>"))

NEWCLASS = HTML("after:New_Classifications", (
    "<p><b>Note (December 2026):</b> since the AJCC 8th edition, ER, PR, HER2 and grade (and, for T1-T2 N0 ER-positive "
    "HER2-negative disease, an Oncotype DX recurrence score of 10 or less) are part of the official prognostic stage; see "
    "the box under \"8th Edition\" above. AJCC Version 9 (2027) did not add Ki-67 or TILs. Read at: "
    + a(U_GIUL18, "Ann Surg Oncol 2018") + "; " + a(U_V9, "AJCC Version 9 breast summary") + ".</p>"))

add("Breast/Staging",
    "Staging: AJCC 8th edition prognostic stage (Giuliano 2017/2018, Weiss 2018 validation); AJCC Version 9 for diagnoses from 2027",
    STAGING_TOP,
    AJCC9,
    S("after:8th_Edition", "AJCC 8th edition: what changed, and a validation", [AJCC8, WEISS],
      intro="The book's \"Prognostic Stage Grouping\" heading below is empty. The prognostic stage groups combine the "
            "anatomic T and N categories with grade, ER, PR and HER2, as described here."),
    NEWCLASS,
)


# ================================================================== Breast/Breast_overview
U_ACS26_PM = "https://pubmed.ncbi.nlm.nih.gov/41528114/"
U_ACS26_PR = "https://pressroom.cancer.org/cancer-statistics-report-2026?asPDF=1"
U_ACS_PAGE = "https://www.cancer.org/cancer/types/breast-cancer/about/how-common-is-breast-cancer.html"
U_GLOB_IARC = ("https://www.iarc.who.int/news-events/global-cancer-statistics-2024-globocan-estimates-of-incidence-and-"
               "mortality-worldwide-for-34-cancers-in-186-countries/")
U_GLOB_ACS = "https://pressroom.cancer.org/global-cancer-statistics-2026?asPDF=1"
U_USPSTF = "https://uspreventiveservicestaskforce.org/uspstf/document/RecommendationStatementFinal/breast-cancer-screening"
U_DENSE = "https://dspace.library.uu.nl/handle/1874/390189"
U_WISDOM = "https://vivo.weill.cornell.edu/display/pubid41385349"
U_WISDOM_NIH = "https://www.nih.gov/news-events/nih-research-matters/testing-risk-based-breast-cancer-screening"
U_WISDOM_SABCS = "https://www.cancernetwork.com/view/risk-based-screening-cuts-stage-iib-or-higher-breast-cancers-in-wisdom-update"
U_MYPEBS = "https://cordis.europa.eu/project/id/755394/reporting"

OV_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3><ul>"
    "<li><b>United States, 2026 (ACS estimates):</b> about 321,910 new invasive breast cancers and 42,140 breast cancer "
    "deaths in women; incidence rising about 1% a year, death rate down 44% from 1989 through 2023.</li>"
    "<li><b>Worldwide, 2024 (GLOBOCAN):</b> about 2.4 million new cases and 694,000 deaths; the leading cancer in women "
    "for both incidence and mortality.</li>"
    "<li><b>USPSTF 2024</b> replaced the 2009 statement in the book: biennial mammography for average-risk women aged 40 "
    "to 74 (grade B); evidence insufficient at 75 or older and for supplemental ultrasound or MRI in dense breasts "
    "(grade I).</li>"
    "<li><b>DENSE</b> (randomised): supplemental MRI for extremely dense breasts halved interval cancers over one 2-year "
    "screening round (2.5 vs 5.0 per 1,000); no mortality data.</li>"
    "<li><b>WISDOM</b> (randomised): risk-based screening was non-inferior to annual screening for stage IIB or higher "
    "cancers but did not lower the biopsy rate. MyPeBS has not yet reported.</li></ul>"
    "<p>Details are in the boxes under \"Epidemiology\", \"Screening\" and \"MRI\" below. The newer EBCTCG overview of "
    "regional nodal RT (2023) is on " + wiki("Breast/Regional_Lymphatics", "Regional lymphatics") + "; EBCTCG overviews of "
    "systemic therapy are on " + wiki("Breast/Breast_chemotherapy", "Breast chemotherapy") + " and "
    + wiki("Breast/Breast_hormonal_therapy", "Breast hormonal therapy") + ".</p>"))

EPI = HTML("after:Epidemiology", (
    "<h4>Newer figures (the book's 2007 ACS and 2002 IARC figures below are out of date)</h4><ul>"
    + li("<b>United States, ACS 2026:</b> Siegel RL, et al. \"Cancer statistics, 2026.\" CA Cancer J Clin 2026;76(1):e70043, "
         + doi("10.3322/caac.70043") + ", " + pm(41528114) + " (released 13 January 2026; the abstract gives no breast "
         "figures). ACS breast cancer page (revised 24 June 2026), 2026 estimates: about 321,910 new invasive breast cancers "
         "in women, about 60,730 new cases of DCIS and about 42,140 breast cancer deaths in women. Lifetime risk about 13% "
         "(1 in 8). Incidence rising about 1% a year (about 1.4% a year in women under 50). Death rate fell 44% from 1989 "
         "through 2023. " + ra(("PubMed", U_ACS26_PM), ("ACS press release", U_ACS26_PR), ("ACS breast cancer page", U_ACS_PAGE)))
    + li("<b>Worldwide, GLOBOCAN 2024:</b> Sung H, Filho AM, Laversanne M, et al. \"Global cancer statistics 2024: GLOBOCAN "
         "estimates of incidence and mortality worldwide for 34 cancers in 186 countries.\" CA Cancer J Clin 2026 (online "
         "8 July 2026; volume and pages not read), " + doi("10.3322/caac.70090") + ". Female breast cancer: about 2.4 "
         "million new cases (11.8% of all new cancers, second after lung at 12.8%) and about 694,000 deaths (7.1% of cancer "
         "deaths, fourth after lung, colorectal and liver); the leading cancer in women for both incidence and mortality. "
         "Counts from the ACS press release, percentages from the IARC news page. "
         + ra(("IARC news page", U_GLOB_IARC), ("ACS press release", U_GLOB_ACS)))
    + "</ul>"))

USPSTF = G("after:Screening", "USPSTF 2024: screening for breast cancer (replaces the 2009 statement below)", [
    ("Women 40-74", "Biennial screening mammography for women aged 40 to 74 years at average risk (moderate certainty of "
     "moderate net benefit).", "Grade B"),
    ("Women 75 or older", "Current evidence is insufficient to assess the balance of benefits and harms of screening "
     "mammography.", "Grade I"),
    ("Dense breasts", "Current evidence is insufficient to assess supplemental screening with breast ultrasound or MRI in "
     "women with dense breasts on an otherwise negative mammogram.", "Grade I"),
    ("Modelling", "Biennial screening from 40 to 74 rather than 50 to 74 averts about 1.3 additional breast cancer deaths "
     "per 1,000 women screened over a lifetime (median of 6 models); about 1.8 per 1,000 for Black women.", ""),
], "From: Nicholson WK, Silverstein M, Wong JB, et al. Screening for breast cancer: US Preventive Services Task Force "
   "recommendation statement. JAMA 2024;331(22):1918-1930 (" + doi("10.1001/jama.2024.5534") + "; PMID not read). "
   "Final statement 30 April 2024. Recommendations are closely paraphrased from the final statement; the supporting "
   "evidence review was not read, so no supporting papers are given. " + ra(("USPSTF final recommendation", U_USPSTF)))

WISDOM = E("WISDOM (USA)", "risk-based vs annual screening mammography", [
    "Pragmatic, parallel-group, multicentre randomised trial (NCT02620852). 28,372 women aged 40-74 without prior breast "
    "cancer or DCIS (2016-2023, all 50 states): risk-based screening (n=14,212; 9-gene sequencing, polygenic risk score and "
    "BCSC v2 model) vs annual screening (n=14,160). Co-primary endpoints: non-inferiority for stage IIB or higher cancers; "
    "superiority for a lower biopsy rate. In a separate observational cohort, 89% (15,980 of 18,031) chose risk-based "
    "screening.",
    ("2026 -- Esserman LJ, Fiscalini AS, Naeim A, et al. \"Risk-Based vs Annual Breast Cancer Screening: The WISDOM Randomized "
     "Clinical Trial.\" JAMA 2026;335(9) (online 12 December 2025; pages not read), " + doi("10.1001/jama.2025.24784") + ", "
     + pm(41385349) + ". Median follow-up 5.1 years.", [
        "Stage IIB or higher: 30.0 vs 48.0 per 100,000 person-years; difference -18.0 (95% CI -40.2 to 4.1): non-inferior.",
        "Biopsy rate not lower: difference +98.7 per 100,000 person-years (95% CI -17.9 to 215.3), despite fewer mammograms "
        "(difference -3835.9; 95% CI -4516.8 to -3154.9).",
        "Conclusion: risk-based screening including population genetic testing safely stratified risk and screening "
        "intensity but did not reduce biopsies.",
    ]),
    "2026 -- SABCS 2026 update (congress report only): stage IIB or higher 30 vs 44 cancers; non-inferiority P &lt; .0001 "
    "and superiority P = .049; stage I 232 vs 231. Other figures in the report (the relative and absolute differences) "
    "were internally inconsistent and are left out here.",
], read=[("Weill Cornell record of the JAMA paper", U_WISDOM), ("NIH Research Matters", U_WISDOM_NIH),
         ("CancerNetwork (SABCS 2026)", U_WISDOM_SABCS)])

MYPEBS = ("<li><b>MyPeBS (Europe)</b> -- risk-based vs standard screening (no results yet)<ul>"
          "<li>Randomised; 53,143 women (last randomised 4 August 2023) in Belgium, France, Israel, Italy, the UK and Spain. "
          "Primary endpoint: incidence of stage 2 or higher cancer at 4 years (non-inferiority, possibly superiority). The "
          "project ends 31 December 2027; no primary results were reported up to December 2026.</li>"
          '<li class="src">Read at: ' + a(U_MYPEBS, "CORDIS project page") + "</li></ul></li>")

DENSE = E("DENSE (Netherlands)", "supplemental MRI vs mammography alone, extremely dense breasts", [
    "Multicentre randomised trial. Women aged 50-75 with extremely dense breasts and a normal screening mammogram; 40,373 "
    "randomised 1:4 (8,061 invited to MRI; 32,312 mammography only); 59% of those invited had MRI.",
    "2019 -- Bakker MF, et al. (DENSE Trial Study Group). \"Supplemental MRI Screening for Women with Extremely Dense Breast "
    "Tissue.\" N Engl J Med 2019;381(22):2091-2102, " + doi("10.1056/NEJMoa1903986") + ", " + pm(31774954) + ". First "
    "screening round (2-year interval).",
    "Interval cancers: 2.5 vs 5.0 per 1,000 screenings; difference 2.5 per 1,000 (95% CI 1.0-3.7; P &lt; 0.001). In the "
    "MRI-invited arm, 4 of 20 interval cancers were in women who had MRI (0.8 per 1,000) and 16 in those who declined "
    "(4.9 per 1,000).",
    "MRI cancer-detection rate 16.5 per 1,000 (95% CI 13.3-20.5); positive predictive value 17.4% for recall and 26.3% for "
    "biopsy; false-positive rate 79.8 per 1,000 screenings.",
    "Conclusion: supplemental MRI gave significantly fewer interval cancers than mammography alone over 2 years. Interval "
    "cancer is a surrogate endpoint; no mortality data.",
], read=[("Utrecht University repository", U_DENSE)])

add("Breast/Breast_overview",
    "Overview: ACS 2026 and GLOBOCAN 2024 figures; USPSTF 2024 screening; DENSE, WISDOM; MyPeBS ongoing",
    OV_TOP,
    EPI,
    USPSTF,
    S("after:Screening", "Randomised trials of risk-based screening", [WISDOM, MYPEBS]),
    S("after:MRI", "Supplemental MRI for dense breasts: randomised trial", [DENSE]),
)


# ================================================================== Breast/NSABP_trials
U_NSABP_SEARCH = "https://pubmed.ncbi.nlm.nih.gov/?term=NSABP%5Bti%5D+AND+breast+AND+2015%3A2026%5Bdp%5D&format=summary&size=200"
U_B41_SEARCH = "https://pubmed.ncbi.nlm.nih.gov/?term=Robidoux+lapatinib+NSABP&format=summary"
U_B52 = "https://www.onclive.com/view/neoadjuvant-estrogen-attack-falters-in-highrisk-breast-cancer-patients"

P_DCIS = wiki("Breast/DCIS", "DCIS")
P_REC = wiki("Breast/Recurrence", "Recurrence")
P_PBI = wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation")
P_HORM = wiki("Breast/Breast_hormonal_therapy", "Breast hormonal therapy")
P_CHEMO = wiki("Breast/Breast_chemotherapy", "Breast chemotherapy")
P_NAC = wiki("Breast/Neoadjuvant_chemotherapy", "Neoadjuvant chemotherapy")

NSABP_TOP = HTML("top", (
    "<h3>Where the NSABP trials stand now (December 2026)</h3><ul>"
    "<li>Trials B-35 to B-40, listed below as \"open trial\", have all reported, and later trials (B-41 onward) have reported since.</li>"
    "<li>Trials with an RT question: B-39/RTOG 0413 (partial vs whole breast RT, Lancet 2019, and quality of life 2025) "
    "and B-51/RTOG 1304 (regional nodal RT after neoadjuvant chemotherapy, NEJM 2025 and an 8-year update at SABCS "
    "2026).</li>"
    "<li>Several others changed systemic therapy (B-42, B-47, B-50-I/KATHERINE, B-55/OlympiA).</li></ul>"
    "<p>The box under the \"B\" trials heading lists the newer reports with citations and points to the NeoRO pages that hold full "
    "entries. Results are summarised only where they were read.</p>"))

NSABP_LIST = [
    li("<b>B-35</b> (DCIS, anastrozole vs tamoxifen after lumpectomy and RT): Margolese RG, Lancet 2016;387(10021):849-856, "
       + doi("10.1016/S0140-6736(15)01168-X") + ", " + pm(26686957) + "; patient-reported outcomes: Ganz PA, Lancet "
       "2016;387(10021):857-865, " + pm(26686960) + ". Full entry: " + P_DCIS + ". Newer secondary analysis: Wapnir IL, "
       "\"Lumpectomy Margins and Local Recurrence in DCIS: Results From the NRG Oncology/NSABP B-35 Randomized Clinical "
       "Trial.\" JAMA Surg 2026;161(9):861-869, " + doi("10.1001/jamasurg.2026.2340") + ", " + pm(42384406) + " (results not "
       "read)."),
    li("<b>B-36</b> (FEC-100 x 6 vs AC x 4, node-negative): Geyer CE Jr, Breast Cancer Res Treat 2022;193(3):555-564, "
       + doi("10.1007/s10549-021-06417-y") + ", " + pm(35230585) + " (correction " + pm(35507135, "PubMed") + ")."),
    li("<b>B-37 / CALOR</b> (chemotherapy after resection of an isolated locoregional recurrence): Aebi, Lancet Oncol 2014; "
       "Wapnir, J Clin Oncol 2018. Full entry: " + P_REC + "."),
    li("<b>B-39 / RTOG 0413</b> (partial vs whole breast RT): Vicini FA, Lancet 2019;394(10215):2155-2164; quality of life: "
       "Ganz PA, J Natl Cancer Inst 2025;117(1):103-111, " + doi("10.1093/jnci/djae219") + ", " + pm(39254630)
       + ". Full entry: " + P_PBI + "."),
    li("<b>B-40</b> (neoadjuvant chemotherapy with or without bevacizumab): secondary outcomes and survival: Bear HD, Lancet "
       "Oncol 2015;16(9):1037-1048, " + doi("10.1016/S1470-2045(15)00041-8") + ", " + pm(26272770) + "; surgical "
       "complications: Bear HD, Ann Surg Oncol 2017;24(7):1853-1860, " + pm(27864694) + "."),
    li("<b>B-41</b> (neoadjuvant trastuzumab vs lapatinib vs both): Robidoux A, Lancet Oncol 2013;14(12):1183-1192, "
       + doi("10.1016/S1470-2045(13)70411-X") + ", " + pm(24095300) + "; long-term: Rastogi P, Breast Cancer Res Treat "
       "2023;199(2):243-252, " + doi("10.1007/s10549-023-06881-8") + ", " + pm(36944848) + "."),
    li("<b>B-42</b> (extended letrozole after AI-based therapy): Mamounas EP, Lancet Oncol 2019;20(1):88-99, "
       + doi("10.1016/S1470-2045(18)30621-1") + ", " + pm(30509771) + ". Full entry: " + P_HORM + "."),
    li("<b>B-43</b> (DCIS, RT with or without trastuzumab): Cobleigh, J Clin Oncol 2021, already in the book on the "
       + P_DCIS + " page; no later report found."),
    li("<b>B-46-I/USOR 07132 and B-49</b> (ABC trials, TC vs anthracycline regimens): Blum JL, J Clin Oncol "
       "2017;35(23):2647-2655, " + doi("10.1200/JCO.2016.71.4147") + ", " + pm(28398846) + "; long-term: Geyer CE Jr, "
       "J Clin Oncol 2024;42(12):1344-1349, " + doi("10.1200/JCO.23.01428") + ", " + pm(38335467) + "."),
    li("<b>B-47</b> (adjuvant chemotherapy with or without trastuzumab, HER2-low IHC 1+ or 2+ FISH-negative): "
       "Fehrenbacher L, J Clin Oncol 2020;38(5):444-453, " + doi("10.1200/JCO.19.01455") + ", " + pm(31821109) + "."),
    li("<b>B-50-I / KATHERINE</b> (T-DM1 vs trastuzumab for residual disease): von Minckwitz, N Engl J Med 2019. Full "
       "entry: " + P_CHEMO + "."),
    li("<b>B-51 / RTOG 1304</b> (regional nodal RT vs none for cN1 converted to ypN0): Mamounas, N Engl J Med 2025, and "
       "8-year update at SABCS 2026. Full entries: " + P_NAC + "."),
    li("<b>B-52</b> (neoadjuvant TCHP with or without estrogen deprivation, HR-positive HER2-positive) "
       + tag("Congress report only") + ": Rimawi MF, SABCS 2016 abstract S3-06. 315 randomised; pCR (ypT0/is ypN0) 46% vs "
       "41%, P = .39; grade 3-4 events in more than 60% in both arms. No journal paper found. Read at: "
       + a(U_B52, "OncLive") + "."),
    li("<b>B-55 / OlympiA</b> (adjuvant olaparib, germline BRCA1/2): Tutt, N Engl J Med 2021. Full entry: " + P_CHEMO + "."),
    li("<b>B-59 / GeparDouze</b> (neoadjuvant and adjuvant atezolizumab, triple-negative): Loibl S, \"Atezolizumab in early "
       "triple-negative breast cancer: the randomized phase 3 NSABP B-59/GeparDouze trial.\" Nat Med 2026;32(10):3801-3811, "
       + doi("10.1038/s41591-026-04565-6") + ", " + pm(42680950) + " (results not read)."),
    li("<b>Pooled and long-term analyses:</b> regional nodal RT in B-18, B-27, B-40 and B-41: Mailhot Vega RB, Int J Radiat "
       "Oncol Biol Phys 2022;113(3):542-551, " + doi("10.1016/j.ijrobp.2022.03.007") + ", " + pm(35418342) + " (results "
       "not read). B-31/N9831 late relapses: Chumsri S, J Clin Oncol 2019;37(35):3425-3435, " + pm(31622131) + ". B-31 "
       "long-term cardiac function and quality of life: Ganz PA, J Clin Oncol 2017;35(35):3942-3948, " + pm(29072977) + "."),
    li("<b>Review:</b> Rastogi P, \"Milestone clinical trials of the NSABP.\" Chin Clin Oncol 2017;6(1):7, "
       + doi("10.21037/cco.2017.02.02") + ", " + pm(28285537) + "."),
    li("Not searched separately: B-38, B-44/BEATRICE, B-45 and other later protocols."),
    '<li class="src">Read at: ' + a(U_NSABP_SEARCH, "PubMed search, NSABP breast 2015-2026") + "; "
    + a(U_B41_SEARCH, "PubMed search, B-41") + ". Citations are as displayed on PubMed result pages.</li>",
]

add("Breast/NSABP_trials",
    "NSABP: pointer list of newer reports (B-35 to B-59, B-39 and B-51 RT trials)",
    NSABP_TOP,
    S("after:&quot;B&quot;_trials", "Newer reports of NSABP \"B\" trials (since about 2013)", NSABP_LIST,
      intro="Trials B-35 to B-40, listed below as \"open trial\", have reported. One line per trial; full entries are on the "
            "NeoRO pages named."),
)


# ================================================================== Breast/DCIS/Van_Nuys
U_SILV10 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC5161065"
U_GILL08 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2459183/"

VN_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3><ul>"
    "<li>The index's authors updated the USC/VNPI in 2010 with 12-year local recurrence in 949 patients treated with "
    "breast-conserving surgery, and refined the margin widths at which they suggest excision alone, excision plus RT or "
    "mastectomy.</li>"
    "<li>External validation is retrospective (for example a UK series of 215 patients treated by excision alone). No "
    "randomised validation of the VNPI exists.</li>"
    "<li>The question of omitting RT for DCIS has been tested in randomised trials (RTOG 9804, and others), which are on "
    "the " + wiki("Breast/DCIS", "DCIS") + " page.</li></ul>"
    "<p>Details are in the box below.</p>"))

SILV10 = E("USC/Van Nuys Prognostic Index: 2010 update (Silverstein and Lagios, USA)",
           "excision alone vs excision plus RT vs mastectomy by USC/VNPI score", [
    "Prospective single-institution database, pure DCIS treated to April 2009 (n=1,437); 949 had breast-conserving surgery "
    "(345 excision plus RT, 604 excision alone; choice mainly by patient preference). Endpoint 12-year local recurrence, "
    "with a target of under 20%.",
    "2010 -- Silverstein MJ, Lagios MD. \"Choosing Treatment for Patients With Ductal Carcinoma In Situ: Fine Tuning the "
    "University of Southern California/Van Nuys Prognostic Index.\" J Natl Cancer Inst Monogr 2010;2010(41):193-196, "
    + doi("10.1093/jncimonographs/lgq040") + ", " + pm(20956828) + ". Median follow-up 109 months (RT) vs 75 months "
    "(excision alone).",
    ("12-year local recurrence:", [
        "Score 4-6 (n=320): RT 2.5% vs excision alone 5.4% (not significant).",
        "Score 7 (n=219): RT 13% vs excision alone 30%; score 7 with margins 3 mm or more, excision alone (n=86): 16%.",
        "Score 8 with margins 3 mm or more, RT: 15%; score 9 with margins 5 mm or more, RT: 19%.",
        "Scores 10-12 (n=98): no RT group under 40%; mastectomy 1-4%.",
    ]),
    "Authors' proposed rules: excision alone for scores 4-6 and for 7 with margins 3 mm or more; excision plus RT for 7 "
    "with margins under 3 mm, 8 with margins 3 mm or more, and 9 with margins 5 mm or more; mastectomy for 8 with margins "
    "under 3 mm, 9 with margins under 5 mm, and 10-12.",
    "Limitations stated by the authors: not randomised; the 20% threshold is arbitrary; follow-up longer in the RT group; "
    "no endocrine therapy.",
], read=[("full text (PMC)", U_SILV10)], tags=["Not randomised"])

GILL08 = E("Gilleard et al. (UK)", "external validation of the VNPI in patients treated by excision alone", [
    "Retrospective; 215 patients with DCIS treated by breast-conserving surgery alone (1997-2006); mean follow-up 53 months.",
    "2008 -- Gilleard O, Goodman A, Cooper M, Davies M, Dunn J. \"The significance of the Van Nuys prognostic index in the "
    "management of ductal carcinoma in situ.\" World J Surg Oncol 2008;6:61, " + doi("10.1186/1477-7819-6-61") + ", "
    + pm(18564426) + ".",
    "8-year recurrence-free rate: VNPI 3-4 (n=61) 100%; 5-7 (n=104) 78.5%; 8-9 (n=20) 67.9%; P = 0.002.",
    "Age was not significant (P = 0.68), so the age-modified index did not add to the original index in this series.",
], read=[("full text (PMC)", U_GILL08)], tags=["Not randomised"])

add("Breast/DCIS/Van_Nuys",
    "Van Nuys: USC/VNPI 2010 update (Silverstein and Lagios) and a UK validation (Gilleard 2008)",
    VN_TOP,
    S("top", "Later USC/VNPI publications and validation", [SILV10, GILL08],
      intro="Both are non-randomised. Another 2020 study compared predicted risks from the VNPI, the MSKCC nomogram and the "
            "DCIS Score in 91 patients without outcome data and found the methods \"not interchangeable\" (Lei RY et al. "
            "Adv Radiat Oncol 2020;6(2):100607)."),
)


# ================================================================== Sarcoma/Breast_sarcoma
U_ISG = "https://air.unimi.it/retrieve/bb5d456d-030d-408c-88e7-02e2e726ff52/1-s2.0-S0305737224000495-main.pdf"

SARC_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3><ul>"
    "<li>No randomised trial of RT for breast sarcoma was found in the December 2026 search; the evidence remains "
    "retrospective.</li>"
    "<li>The Italian Sarcoma Group published consensus recommendations on localised angiosarcoma in 2024, including "
    "primary and radiation-associated breast angiosarcoma, without levels of evidence (orange box below).</li></ul>"
    "<p>Phyllodes tumour, including observational meta-analyses: " + wiki("Breast/Phyllodes", "Phyllodes") + ".</p>"))

ISG = G("top", "Italian Sarcoma Group 2024: localised angiosarcoma of the breast (consensus)", [
    ("Primary breast angiosarcoma", "Perioperative RT is often considered; it may be omitted if the tumour is unifocal and "
     "small relative to the breast.", "Not graded"),
    ("Radiation-associated breast angiosarcoma: RT", "Neoadjuvant or adjuvant RT should always be discussed (perioperative "
     "RT favoured); the feasibility of re-irradiation should be assessed at a sarcoma reference centre. Suggested doses "
     "45-50.4 Gy preoperatively or 50.4-60 Gy postoperatively, with cardiac constraints.", "Not graded"),
    ("Radiation-associated breast angiosarcoma: surgery", "Total mastectomy is preferred; conservative surgery is generally "
     "not recommended. Reconstruction is usually delayed 2-3 years.", "Not graded"),
], "From: Palassini E, Baldi GG, Stacchiotti S, et al. (Italian Sarcoma Group, about 80 authors). Clinical recommendations "
   "for treatment of localized angiosarcoma: A consensus paper by the Italian Sarcoma Group. Cancer Treat Rev "
   "2024;126:102722 (online 30 March 2024; " + doi("10.1016/j.ctrv.2024.102722") + "; PMID not read). Expert consensus, "
   "not level 1: levels of evidence and grades were deliberately not assigned because there are no prospective data. The "
   "main support for RT in radiation-associated angiosarcoma is a retrospective two-centre analysis of 84 patients (cited "
   "as in press) showing better relapse-free survival with RT added to surgery; no randomised trial is cited. "
   + ra(("full text (University of Milan repository)", U_ISG)))

add("Sarcoma/Breast_sarcoma",
    "Breast sarcoma: no randomised trial; Italian Sarcoma Group 2024 angiosarcoma consensus",
    SARC_TOP, ISG)


# ================================================================== Breast/Advanced_breast
U_MONTERO = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9777182/"
U_NEOSR = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11295558"

ADV_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3><ul>"
    "<li><b>Preoperative RT for locally advanced breast cancer:</b> no completed phase III trial was found in the December "
    "2026 search. A 2022 review lists one completed randomised study (POP-ART, a 20-patient pilot in stage I-II disease) "
    "and several ongoing randomised trials, including the phase III NEORAD trial.</li>"
    "<li>A 2024 systematic review of neoadjuvant RT or SBRT found only single-arm phase I/II studies (largest n=36).</li>"
    "<li>ESTRO recommendations on preoperative RT (Radiother Oncol 2026) present perspectives rather than guidelines, citing too few "
    "clinical data; see " + wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation") + ".</li>"
    "<li>PMRT after neoadjuvant chemotherapy: " + wiki("Breast/Neoadjuvant_chemotherapy", "Neoadjuvant chemotherapy")
    + " and " + wiki("Breast/Post_mastectomy", "Post mastectomy") + ".</li></ul>"
    "<p>Details are in the box below.</p>"))

ADV_PREOP = HTML("top", (
    "<h4>Preoperative RT: trials found (no level-1 evidence)</h4><ul>"
    + li("<b>Review:</b> Montero A, Ciervide R. \"Preoperative Radio(Chemo)Therapy in Breast Cancer: Time to Switch the "
         "Perspective?\" Curr Oncol 2022 (" + doi("10.3390/curroncol29120768") + "; journal volume inferred from the DOI). "
         "Completed randomised study: POP-ART (Vincent et al., Breast 2022), a randomised pilot of 20 patients (19 analysed) "
         "with stage I-II disease, 28.5 Gy in 5 fractions with a simultaneous boost to 31 Gy, before vs after surgery: no "
         "difference in complications and a shorter overall treatment time. Ongoing randomised trials: NEORAD "
         "(NCT04261244, Germany, phase III, preoperative vs postoperative RT after neoadjuvant chemotherapy, target 1,826 "
         "patients, primary endpoint disease-free survival; current status not verified), CAPPELLA (NCT05512286, China, RT "
         "before vs after mastectomy and DIEP reconstruction, n=80), NEO-CHECK-RAY (NCT03875573, Belgium, randomised phase "
         "II, 3 x 8 Gy with chemotherapy, with or without durvalumab and oleclumab) and NCT03804944 (USA). "
         + ra(("full text (PMC)", U_MONTERO)))
    + li("<b>Systematic review, 2024</b> (Radiat Oncol 2024, " + doi("10.1186/s13014-024-02497-4") + " as given in a search "
         "listing): neoadjuvant RT or SBRT studies were all single-arm phase I/II (largest n=36). "
         + ra(("full text (PMC)", U_NEOSR)))
    + "</ul>"))

add("Breast/Advanced_breast",
    "Advanced breast: preoperative RT, no phase III results (POP-ART pilot; NEORAD and others ongoing)",
    ADV_TOP, ADV_PREOP)


# ================================================================== Guidelines placed on topic pages
U_TUNG_ASTRO = ("https://www.astro.org/getattachment/fbf514c2-b9d4-428a-a123-654a18945609/"
                "Hereditary-Breast-Cancer-Summary-Rec-Table-2020.pdf")
U_TUNG_PM = "https://pubmed.ncbi.nlm.nih.gov/?term=32243226&format=pubmed"

TUNG = G("after:BRCA1/BRCA2", "ASCO/ASTRO/SSO 2020: management of hereditary breast cancer (local therapy and RT)", [
    ("6.1 BRCA1/2 and moderate-penetrance genes", "RT should not be withheld because of mutation status, after "
     "breast-conserving therapy or mastectomy, except for TP53; there is no evidence of a significant increase in toxicity "
     "or contralateral cancer.", "Formal consensus; evidence intermediate; strength strong"),
    ("6.2 ATM", "Offer RT when clinically indicated. Toxicity data are limited and inconsistent and absolute risks appear "
     "small; discussion is encouraged for ATM carriers considering breast-conserving therapy.",
     "Formal consensus; evidence low; strength moderate"),
    ("6.3 TP53", "RT to the intact breast is contraindicated and mastectomy is recommended; PMRT only if the risk of "
     "locoregional recurrence is significant.", "Formal consensus; evidence low; strength moderate"),
    ("1.1 BRCA1/2 and breast conservation", "BRCA1/2 mutation status should not preclude breast-conserving therapy.",
     "Evidence intermediate; strength moderate"),
    ("2.1-2.2 Moderate-penetrance genes", "Mutation status alone should not determine local therapy; offer "
     "breast-conserving therapy where appropriate.", "Evidence low; strength moderate"),
    ("3.1-3.2 Nipple-sparing mastectomy", "Reasonable in selected patients.", "Evidence intermediate or low; strength moderate"),
], "From: Tung NM, Boughey JC, Pierce LJ, et al. Management of hereditary breast cancer: American Society of Clinical "
   "Oncology, American Society for Radiation Oncology, and Society of Surgical Oncology guideline. J Clin Oncol "
   "2020;38(18):2080-2106 (online 3 April 2020; " + doi("10.1200/JCO.20.00299") + ", " + pm(32243226) + "). Read from "
   "ASTRO's summary table of recommendations, closely paraphrased; the full text and its supporting papers were not read. "
   "The book's 2010 BRCA series below is one of the observational studies in this field. "
   + ra(("ASTRO summary of recommendations", U_TUNG_ASTRO), ("PubMed record", U_TUNG_PM)))

add("Breast/Early_breast/BCT",
    "Guidelines: ASCO/ASTRO/SSO 2020 hereditary breast cancer (BRCA1/2, ATM, TP53)",
    TUNG)

U_BRACK_POST = ("https://ascopost.com/issues/august-25-2021/new-guideline-provides-clarity-on-timing-treatment-of-axilla-"
                "in-early-stage-breast-cancer/")
U_BRACK_CCO = "https://www.cancercareontario.ca/guidelines-advice/types-of-cancer/69736"
U_BRACK_PM = "https://pubmed.ncbi.nlm.nih.gov/?term=34279999&format=pubmed"

BRACK = G("after:Overview", "Ontario Health (CCO)/ASCO 2021: management of the axilla in early-stage breast cancer", [
    ("Surgery, cN0", "SLNB for clinically node-negative patients under 70 without major comorbidity; at 70 or over with "
     "cN0, HR-positive, HER2-negative disease, SLNB may be omitted. (Partly superseded by the ASCO 2025 SLNB update; see the "
     "orange box elsewhere on this page.)", "Grade not read"),
    ("SLN-negative, no neoadjuvant chemotherapy", "No axillary dissection; regional nodal RT may be offered in selected "
     "patients (for example medial or central tumours).", "Grade not read"),
    ("1-2 positive SLNs, breast-conserving surgery and whole-breast RT, no neoadjuvant chemotherapy", "No axillary "
     "dissection. It is reasonable to offer axillary or regional nodal RT in addition to breast or chest wall RT, "
     "especially for medial or central tumours or high-risk features (triple-negative, high grade); nodal RT may be "
     "omitted for small unilateral cancers with favourable features, clear margins and 1-3 positive nodes.",
     "Grade not read"),
    ("Neoadjuvant chemotherapy, cN0 or node-negative after chemotherapy", "SLNB at surgery.", "Grade not read"),
    ("Neoadjuvant chemotherapy, initially node-positive", "Responders: SLNB as restaging; non-responders: axillary "
     "dissection; both groups: locoregional nodal RT, pending the ongoing trials (NSABP B-51, Alliance A011202). B-51 has "
     "since reported no benefit from nodal RT for ypN0 disease; see " + wiki("Breast/Neoadjuvant_chemotherapy",
                                                                             "Neoadjuvant chemotherapy") + ".",
     "Grade not read"),
    ("Technique", "Do not sample the nodes twice (before and after neoadjuvant chemotherapy); single tracer upfront, dual "
     "tracer and a clip after neoadjuvant chemotherapy.", "Grade not read"),
], "From: Brackstone M, Baldassarre FG, Perera FE, et al. Management of the Axilla in Early-Stage Breast Cancer: Ontario "
   "Health (Cancer Care Ontario) and ASCO Guideline. J Clin Oncol 2021;39(27):3056-3082 (" + doi("10.1200/JCO.21.00934")
   + ", " + pm(34279999) + "). CCO guideline GL 1-23-A, July 2021, listed as current. Scope: stage I-IIB, tumour 5 cm or "
   "less. Based on a systematic review (54 studies and 65 corollary trials). <b>From a summary:</b> the recommendations "
   "were read in an ASCO Post report; the full text did not load, so the wording was not checked at source and the "
   "evidence quality and strength labels were not read. The ASCO SLNB 2025 update supersedes the parts taken from the "
   "ASCO SLNB guideline. " + ra(("ASCO Post", U_BRACK_POST), ("Cancer Care Ontario page", U_BRACK_CCO),
                                ("PubMed record", U_BRACK_PM)))

add("Breast/Regional_Lymphatics",
    "Guidelines: Ontario Health/ASCO 2021 axilla guideline (from a summary)",
    BRACK)

U_MAST = "https://pmc.ncbi.nlm.nih.gov/articles/pmid/37745181"
U_SKAGEN_DEL = "https://research.dial.uclouvain.be/bitstreams/75646565-1a38-4533-aebf-79c82990210d/download"

SETUP = G("after:Target_Delineation", "ESTRO-ACROP 2023: positioning, immobilisation and setup verification for photon breast RT", [
    ("Position", "Supine is the standard; prone is optional for large breasts or lung sparing. Both arms up is preferred.",
     ""),
    ("Immobilisation", "No specific immobilisation device is supported by evidence.", ""),
    ("Marks and verification", "Skin marks unless surface-guided RT (SGRT) is used. Daily online 2D-2D or 3D verification "
     "is preferred.", ""),
    ("SGRT", "SGRT should not replace image guidance without local validation (caution for partial breast RT and "
     "simultaneous integrated boost).", ""),
], "From: Mast ME, Leong A, Korreman SS, Lee G, Probst H, Scherer P, Tsang Y. ESTRO-ACROP guideline for positioning, "
   "immobilisation and setup verification for local and loco-regional photon breast irradiation. Tech Innov Patient "
   "Support Radiat Oncol 2023;28:100219 (" + doi("10.1016/j.tipsro.2023.100219") + ", " + pm(37745181) + "). No grades "
   "were listed in the summary read. " + ra(("full text (PMC)", U_MAST)))

SKAGEN_DEL = E("DBCG Skagen Trial 1 (Denmark): delineation analysis",
               "location of locoregional recurrences relative to ESTRO 2015 target volumes", [
    "Analysis of locoregional recurrences in the DBCG Skagen Trial 1 (trial results on "
    + wiki("Breast/Post_mastectomy", "Post mastectomy") + "). Median follow-up 5.2 years.",
    "2026 -- Hogsbjerg KW, ..., Offersen BV. Radiother Oncol 2026;221:111594 (online 13 May 2026), "
    + doi("10.1016/j.radonc.2026.111594") + ".",
    "74 of 78 locoregional recurrences (95%) arose inside the ESTRO clinical target volumes and in full dose (the paper's "
    "Discussion gives 75 of 78, 96%); 3 were marginal misses.",
    "Presented as a validation of the ESTRO 2015 delineation guideline (orange box above).",
], read=[("full text (UCLouvain repository)", U_SKAGEN_DEL)], tags=["Not randomised"])

add("Breast/RT_technique",
    "Guidelines: ESTRO-ACROP 2023 setup guideline; ESTRO 2015 delineation validated in DBCG Skagen Trial 1",
    SETUP,
    S("after:Target_Delineation", "Validation of the ESTRO delineation guideline", [SKAGEN_DEL]),
)
