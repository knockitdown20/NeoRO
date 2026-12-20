"""NeoRO breast chapter, topic G: guidelines and consensus statements on breast radiotherapy (December 2026).

Orange guideline boxes on the topic pages where each recommendation fits, and one green box at the top of
Breast/Guidelines listing every guideline read. Recommendations, grades and figures were read at the sources in each
box's "Read at" line during the December 2026 research session (notes: topic G). Nothing here comes from other sources.
Left out on purpose: the ASTRO bone metastases guideline (topic E) and the DCIS margin guideline (topic D).
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs


def ra(*links):
    """'Read at' links: ra(("label", url), ...)."""
    return "Read at: " + "; ".join(a(u, l) for l, u in links) + "."


# ------------------------------------------------------------------ sources
WBI_READ = ra(("executive summary (author-hosted copy of the journal article)",
               "https://www.melbournebreastcancersurgery.com.au/wp-content/themes/ypo-theme/pdf/radiation-therapy-for-the-whole-breast-executive-summary-of-an-american-society-for-radiation-oncology-astro-evidence-based-guideline.pdf"),
              ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/29545124/"))
WBI_SRC = ("From: Smith BD, Bellon JR, Blitzblau R, et al. Radiation therapy for the whole breast: Executive summary of an "
           "American Society for Radiation Oncology (ASTRO) evidence-based guideline. Pract Radiat Oncol 2018;8(3):145-152 ("
           + doi("10.1016/j.prro.2018.01.012") + ", " + pm(29545124) + "). It replaces the 2011 ASTRO fractionation guideline "
           "(the book cites the 2010 version, PMID 20638191). Levels: strength (strong or conditional); quality of evidence; "
           "panel consensus. * = the physicist abstained. The full evidence supplement was not read and the executive summary "
           "names no trials, so no supporting papers are given here. ASTRO's guideline list marks this guideline "
           "\"replacement in progress\"; no replacement was published at the December 2026 check. " + WBI_READ)

PMRT_CITE = ("Jimenez RB, Abdou Y, Anderson P, et al. Postmastectomy Radiation Therapy: An ASTRO-ASCO-SSO Clinical Practice "
             "Guideline. J Clin Oncol 2025;43(30):3292-3311 (" + doi("10.1200/JCO-25-01747") + ", " + pm(40955654) + "); "
             "also Pract Radiat Oncol 2025;15(6):549-571 (" + doi("10.1016/j.prro.2025.05.001") + ", " + pm(40956255) + ") and "
             "Ann Surg Oncol 2025 (" + doi("10.1245/s10434-025-18057-3") + ", " + pm(40956531) + ")")
PMRT_SRC = ("From: " + PMRT_CITE + ". Published 16 September 2025; developed with ESTRO, endorsed by ASBrS and RANZCR; "
            "literature to 15 October 2024. Modified Delphi consensus (75% agreement, 90% for expert-opinion "
            "recommendations); agreement for each recommendation was not reported. It replaces the 2016 ASCO/ASTRO/SSO "
            "focused update. Recommendations are close paraphrases of Tables 3-6 of the full text, not verbatim; "
            "levels are strength; quality of evidence. Supporting papers are the trials the guideline names for each "
            "recommendation. "
            + ra(("full text (SSO-hosted JCO version)",
                  "https://surgonc.org/wp-content/uploads/2025/10/jimenez-et-al-2025-postmastectomy-radiation-therapy-an-astro-asco-sso-clinical-practice-guideline.pdf"),
                 ("ASTRO page", "https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/postmastectomy-radiation-therapy"),
                 ("ASCO Post", "https://ascopost.com/articles/2025/10-october/new-guideline-reflects-the-latest-evidence-in-support-of-postmastectomy-radiation-therapy-for-patients-with-breast-cancer/"),
                 ("PubMed search", "https://pubmed.ncbi.nlm.nih.gov/?term=Postmastectomy+Radiation+Therapy+ASTRO-ASCO-SSO+Clinical+Practice+Guideline+Jimenez")))

PBI_CITE = ("Shaitelman SF, Anderson BM, Arthur DW, et al. Partial Breast Irradiation for Patients With Early-Stage Invasive "
            "Breast Cancer or Ductal Carcinoma In Situ: An ASTRO Clinical Practice Guideline. Pract Radiat Oncol 2024;14(2):112-132 "
            "(published 1 March 2024; online 14 November 2023) (" + doi("10.1016/j.prro.2023.11.001") + ", " + pm(37977261) + ")")
PBI_SRC = ("From: " + PBI_CITE + ". Based on an AHRQ systematic review (literature to 30 June 2022), published as Shumway DA et al. "
           "J Natl Cancer Inst 2023;115(9):1011-1019 (" + pm(37289549) + "; summarised under " + wiki("Breast/Partial_breast_irradiation#Meta-Analysis", "Meta-Analysis")
           + " on the Partial breast irradiation page); developed with ASCO and "
           "SSO; endorsed by CARO, ESTRO, RANZCR and SSO. It replaces the 2009 ASTRO APBI statement, its 2016 update (summarised "
           "in the book below) and the 2017 IORT update. <b>From a summary:</b> the full text could not be read; the "
           "recommendations were read from Guideline Central's excerpt of the guideline tables, with strength and quality as "
           "printed there (S strong, C conditional; quality H high, M moderate, L low; CC is not defined in the excerpt and is "
           "taken here to mean consensus or expert opinion). Supporting papers for each recommendation were not read. "
           + ra(("Guideline Central summary", "https://www.guidelinecentral.com/guideline/3346595/"),
                ("EurekAlert release", "https://www.eurekalert.org/news-releases/1008219"),
                ("breastcancer.org", "https://www.breastcancer.org/research-news/partial-breast-radiation-guidelines-2023-update"),
                ("FLORE record", "https://flore.unifi.it/handle/2158/1400268"),
                ("McMaster Experts record", "https://experts.mcmaster.ca/display/publication3316449"),
                ("MD Anderson record", "https://mdanderson.elsevierpure.com/en/publications/partial-breast-irradiation-for-patients-with-early-stage-invasive"),
                ("ASTRO page", "https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/pbi-guideline-replacement")))

SLNB_SRC = ("From: Park KU, Somerfield MR, Anne N, et al. Sentinel lymph node biopsy in early-stage breast cancer: ASCO "
            "guideline update. J Clin Oncol 2025 (early release 10 April 2025; volume and pages not assigned in the copy read; "
            + doi("10.1200/JCO-25-00099") + "; PMID not read). Endorsed by ASTRO (2025); it supersedes the earlier ASCO "
            "SLNB guidance (the book cites the 2014 version). Levels: evidence quality / strength of recommendation; GPS = "
            "good practice statement. The neoadjuvant setting is not covered by numbered recommendations. Supporting papers "
            "are the trials the guideline names. "
            + ra(("full text (copy of the JCO early release)",
                  "https://makadu.live/packages/uploads/2025/04/park-et-al-2025-sentinel-lymph-node-biopsy-in-early-stage-breast-cancer-asco-guideline-update.pdf"),
                 ("ASCO Post", "https://ascopost.com/articles/2025/06-june/asco-guideline-update-calls-for-omission-of-slnb-in-select-patients-with-early-stage-breast-cancer/"),
                 ("ASTRO guideline list", "https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines")))

ESMO_CITE = ("Loibl S, Andre F, Bachelot T, et al. Early breast cancer: ESMO Clinical Practice Guideline for diagnosis, "
             "treatment and follow-up. Ann Oncol 2024;35(2):159-182 (" + doi("10.1016/j.annonc.2023.11.016") + ", "
             + pm(38101773) + ")")
ESMO_SRC = ("From: " + ESMO_CITE + ". Levels: [level of evidence I-V, grade of recommendation A-E]. Read from the author "
            "accepted manuscript (pre-proof), so wording may differ slightly from the version of record; ESMO living-guideline "
            "updates after 2024 were not checked. "
            + ra(("author accepted manuscript", "https://www.research.unipd.it/retrieve/41610c30-23f0-4867-b153-f54fd9e56cdf/ESMO%2bguidelines%2bpre-proof.pdf"),
                 ("citation record", "https://air.unimi.it/handle/2434/1031777"),
                 ("ESMO pocket guideline 2023", "https://data.esmo.org/guidelines/pdf/publicassets/ESMO_2023_BreastCancer.pdf")))

NICE_SRC = ("From: National Institute for Health and Care Excellence. Early and locally advanced breast cancer: diagnosis "
            "and management. NICE guideline NG101, published 2018 (month not read); radiotherapy dose-fractionation "
            "recommendations updated 2023. NICE does not grade evidence in the recommendation text: \"offer\" signals a "
            "stronger and \"consider\" a weaker recommendation. Year tags as printed. The recommendations page lists no "
            "supporting trials (evidence reviews not read). "
            + ra(("NICE NG101 recommendations", "https://www.nice.org.uk/guidance/ng101/chapter/Recommendations")))

RCR21_SRC = ("From: The Royal College of Radiologists. Postoperative radiotherapy for breast cancer: hypofractionation RCR "
             "consensus statements. London: RCR; May 2021 (ref BFCO(21)1; the document cites itself as RCR 2020; no journal "
             "DOI). Chair Coles CE. Virtual meeting on 15 October 2020; 55 UK centres, one vote each; consensus means 70% or "
             "more. " + ra(("full text", "https://www.rcr.ac.uk/media/g2qg4yra/rcr-publications_postoperative-radiotherapy-for-breast-cancer-hypofractionation-rcr-consensus-statements_may-2021.pdf")))
RCR4_SRC = ("From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition. Chapter 03: Breast "
            "cancer. London: RCR (publication date not stated in the chapter read; latest dated item November 2023). "
            "Levels: grade of recommendation; level of evidence of the supporting trials. "
            + ra(("breast chapter", "https://www.rcr.ac.uk/media/br2aqgpd/03-breast-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf")))

# supporting papers (titles are not in the notes; the text given is a search phrase from the notes)
FF = GR("Brunt 2020, Lancet (FAST-Forward)", "FAST-Forward 26 Gy in 5 fractions whole breast radiotherapy", "Brunt", 2020)
FAST10 = GR("Brunt 2020, J Clin Oncol (FAST 10-year)", "FAST trial 10-year results once-weekly whole breast radiotherapy", "Brunt", 2020)
IMPLOW = GR("Coles 2017, Lancet (IMPORT LOW)", "IMPORT LOW partial breast radiotherapy", "Coles", 2017)
STARTB_1 = GR("Bentzen 2008 (START B)", "START B hypofractionated breast radiotherapy", "Bentzen", 2008)
STARTB_2 = GR("Haviland 2013 (START B)", "START trials hypofractionated breast radiotherapy long-term", "Haviland", 2013)
RTOG1014 = GR("Arthur 2020, JAMA Oncol (RTOG 1014)", "RTOG 1014 partial breast re-irradiation 3D-CRT", "Arthur", 2020)
TAM = GR("Hannoun-Levi 2023, Int J Radiat Oncol Biol Phys (GEC-ESTRO cohort, TAM score)",
         "GEC-ESTRO second ipsilateral breast cancer salvage brachytherapy TAM score", "Hannoun-Levi", 2023)
SU = GR("Su 2019, Oncologist (5098 matched pairs)", "repeat breast-conserving surgery versus mastectomy ipsilateral recurrence", "Su", 2019)
TOLLAN = GR("Tollan 2022, Ann Surg Oncol (meta-analysis)", "meta-analysis repeat breast conserving surgery ipsilateral recurrence", "Tollan", 2022)
SUPREMO = GR("Kunkler 2025, N Engl J Med (SUPREMO)", "SUPREMO chest wall irradiation intermediate-risk breast cancer", "Kunkler", 2025)
B51 = GR("Mamounas 2025, N Engl J Med (NSABP B-51)", "NSABP B-51 regional nodal irradiation after neoadjuvant chemotherapy", "Mamounas", 2025)


# ================================================================== Breast/Early_breast/BCT
WBI_KQ1 = G("after:Moderate_Hypofractionation_(&lt;=3_Gy/fx)", "ASTRO 2018: whole-breast irradiation, dose-fractionation (KQ1)", [
    ("1A", "For women with invasive breast cancer receiving WBI with or without inclusion of the low axilla, the preferred "
           "dose-fractionation is hypofractionated WBI (HF-WBI) to 4000 cGy in 15 fractions or 4250 cGy in 16 fractions.",
     "Strong; high quality; 100%"),
    ("1B", "The decision to offer HF-WBI should be independent of tumour grade.", "Strong; high quality; 100%"),
    ("1C", "The decision may be independent of hormone receptor status, HER2 status and margin status.",
     "Conditional; moderate quality; 100%*"),
    ("1D", "The decision should be independent of laterality.", "Strong; moderate quality; 100%"),
    ("1E", "The decision should be independent of prior chemotherapy and of trastuzumab or endocrine therapy before or during RT.",
     "Strong; moderate quality; 92%*"),
    ("1F", "There is no evidence of deleterious effects of HF-WBI compared with conventional WBI (CF-WBI) in younger or older "
           "patients; HF-WBI may be used at any age.", "Conditional; moderate quality; 93%"),
    ("1G", "\"HF-WBI may be used as an alternative to CF-WBI in patients with DCIS.\" (also on the "
           + wiki("Breast/DCIS", "DCIS page") + ")", "Conditional; moderate quality; 86%"),
    ("1H", "CF-WBI may be preferred for rare histologies that are normally treated with conventional fractionation elsewhere in the body.",
     "Conditional; low quality; 93%"),
    ("1I", "The decision should be independent of breast size (including central axis separation), provided dose homogeneity "
           "goals can be met. (The wording of the homogeneity proviso was read only in part.)", "Strong; moderate quality; 100%"),
    ("1J", "\"In patients with breast augmentation, either HF-WBI or CF-WBI may be used.\"", "Conditional; low quality; 85%*"),
    ("1K", "In collagen vascular disease, if WBI is chosen, either HF-WBI or CF-WBI may be used.", "Conditional; low quality; 85%*"),
], WBI_SRC)

WBI_BOOST = G("after:Tumor_bed_boost", "ASTRO 2018: tumour bed boost and boost dose (KQ2-3)", [
    ("2A", "A boost is recommended for invasive cancer if any of these apply: age 50 or under with any grade; age 51-70 with "
           "high grade; a positive margin.", "Strong; moderate quality; 100%"),
    ("2B", "Omitting the boost is suggested for patients over 70 with hormone receptor-positive, low or intermediate grade "
           "tumours resected with widely negative margins (2 mm or more). (The summary read gave \"70 or older\"; the exact "
           "age cut-off was not checked.)", "Conditional; moderate quality; 100%*"),
    ("2C", "For other patients, the boost is an individualised decision.", "Conditional; moderate quality; 100%"),
    ("2D-2E", "Boost for DCIS: see the " + wiki("Breast/DCIS", "DCIS page") + ".", ""),
    ("2G", "The decision to use a boost should be based on clinical indications regardless of the WBI fractionation. "
           "(The ending of this recommendation was read in a truncated form.)", "Strong; high quality; 100%"),
    ("2H", "The boost may be reduced or omitted when the risk of boost toxicity is higher (a large boost volume relative to "
           "the breast, or critical normal tissue nearby).", "Conditional; low quality; 86%"),
    ("3A", "Without strong risk factors, the standard boost is 1000 cGy in 4-5 fractions, regardless of WBI fractionation, "
           "stage or histology.", "Conditional; moderate quality; 100%"),
    ("3B", "With strong risk factors (for example a positive margin alone, or young age with close margins), 1400-1600 cGy "
           "in 7-8 fractions, or 1250 cGy in 5 fractions, may be used.", "Conditional; low quality; 85%*"),
], WBI_SRC)

RCR_BOOST = G("after:Tumor_bed_boost", "RCR 2021 consensus and RCR 4th edition: boost with 5-fraction or 15-fraction WBI", [
    ("RCR 2021, statement 7", "Boost: either 26 Gy in 5 fractions to the whole breast plus a sequential normofractionated "
     "or hypofractionated boost (5 fractions or fewer), or a 15-fraction simultaneous integrated boost (for example 48 Gy "
     "to the boost volume and 40 Gy to the rest of the breast).", "Strongly supported (70-89%)"),
    ("RCR 4th edition, SIB", "15-fraction simultaneous integrated boost: 48 Gy to the boost volume, 40 Gy to the breast."
     + refs("IMPORT HIGH"), "Grade A"),
    ("RCR 4th edition, sequential", "26 Gy in 5 fractions to the whole breast plus a sequential boost of 5 fractions or "
     "fewer, for example 13.35 Gy in 5 fractions or 12 Gy in 4 fractions.", "Grade C"),
], RCR21_SRC.replace("From:", "From (statement 7):", 1) + " " + RCR4_SRC.replace("From:", "And (4th edition):", 1))

NICE_BOOST = G("after:Tumor_bed_boost", "NICE NG101: boost", [
    ("1.13.17-1.13.18", "Offer an external beam boost to the tumour bed for patients at high risk of local recurrence, "
     "and tell them about the side effects.", "[2009, amended 2018]; \"offer\""),
], NICE_SRC)

NICE_UHF = G("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "NICE NG101 (2023 update): dose-fractionation", [
    ("1.13.13", "\"Offer 26 Gy in 5 fractions over 1 week for people with invasive breast cancer having partial-breast, "
     "whole-breast or chest-wall radiotherapy, without regional lymph node irradiation, after breast-conserving surgery or "
     "mastectomy.\"", "[2023]; \"offer\""),
    ("1.13.14", "Consider 40 Gy in 15 fractions over 3 weeks for people with a diagnosis that increases radiosensitivity, "
     "implant-based reconstruction, or other factors (for example high BMI or fibromyalgia).", "[2023]; \"consider\""),
    ("1.13.16", "Offer 40 Gy in 15 fractions over 3 weeks for regional nodal irradiation. (There is no 1.13.15 on the page.)",
     "[2023]; \"offer\""),
], NICE_SRC + " The 26 Gy in 5 fractions schedule rests on FAST-Forward (named in the ESMO guideline; the NICE evidence review was not read).")

ESMO_UHF = G("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "ESMO 2024: hypofractionation", [
    ("Moderate", "\"Hypofractionated schedules are recommended: moderate (i.e. 15-16 fractions of 3 Gy per fraction or less "
     "...)\", for all postoperative indications.", "[I, A]"),
    ("Ultra", "Ultra-hypofractionation, \"26 Gy in five daily fractions for whole breast or chest wall (without "
     "reconstruction) irradiation\"." + refs(FF + " (named in the guideline text)"), "[I, A]"),
], ESMO_SRC)

ESTRO22 = G("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "ESTRO-ACROP 2022: patient selection and dose-fractionation", [
    ("WBI, moderate hypofractionation", "40-42.56 Gy in 15-16 fractions should be offered regardless of age, stage, tumour "
     "biology, margins, boost, breast size, DCIS, oncoplastic surgery or systemic therapy.", "Round 1; 91.3-100% by factor"),
    ("WBI, 26 Gy in 5 fractions", "Can be offered as standard of care or within a trial or prospective registry.",
     "Round 2; 86.9%"),
    ("Chest wall without reconstruction, moderate hypofractionation", "Can be offered.", "95.6%"),
    ("Chest wall with reconstruction, moderate hypofractionation", "Can be offered regardless of the timing or type of "
     "reconstruction.", "86.9%"),
    ("Chest wall without reconstruction, 26 Gy in 5 fractions", "Can be offered as standard of care or within a trial or "
     "prospective registry.", "Round 2; 78.3%"),
    ("Chest wall after reconstruction, 26 Gy in 5 fractions", "Only within a randomised trial or prospective registry.",
     "Round 3; 90.5%"),
    ("Nodal RT", "Moderate hypofractionation should be offered. 26 Gy in 5 fractions should not be offered until trial "
     "results are reported.", "82.6% (moderate hypofractionation); percentage for the 5-fraction statement not read"),
    ("Partial breast RT, selection", "Low-risk features (luminal-like, 3 cm or less, grade 1-2, age 50 or over, unifocal, "
     "node-negative) reached consensus; margins, isolated tumour cells in the nodes and no primary systemic therapy reached "
     "only a majority (65-74%), not consensus. Full PBI entries: " + wiki("Breast/Partial_breast_irradiation",
                                                                         "Partial breast irradiation") + ".",
     "78.2-100%"),
    ("Partial breast RT, schedules", "External beam PBI with 40 Gy in 15 fractions or 26-30 Gy in 5 fractions is acceptable "
     "(final percentage not read); twice-daily PBI as in RAPID should not be offered.", "86.9% (twice-daily statement)"),
], "From: Meattini I, Becherini C, Boersma L, Kaidar-Person O, Marta GN, Montero A, et al. European Society for Radiotherapy "
   "and Oncology Advisory Committee in Radiation Oncology Practice consensus recommendations on patient selection and dose "
   "and fractionation for external beam radiotherapy in early breast cancer. Lancet Oncol 2022;23(1):e21-e31 ("
   + doi("10.1016/S1470-2045(21)00539-8") + ", " + pm(34973228) + "; PMID taken from a search-result address). Modified "
   "Delphi, 23 panellists, 3 rounds; consensus means 75% agreement or more (75-89% support, 90-99% strong, 100% "
   "unanimous). Statements are closely paraphrased from the full text (repository copy); levels are the voting round and "
   "agreement as described in the text, because the final panel tables (Panels 1-2) were not read. The statement was "
   "prompted by FAST-Forward and COVID-19. "
   + ra(("full text (Antwerp repository)", "https://repository.uantwerpen.be/docstore/d:irua:13667"),
        ("Keele repository", "https://eprints.keele.ac.uk/10563/"), ("LMU repository", "https://epub.ub.uni-muenchen.de/112493"),
        ("Cambridge repository", "https://www.repository.cam.ac.uk/handle/1810/331959?show=full")))

RCR21 = G("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "RCR 2021 consensus: 26 Gy in 5 fractions after surgery", [
    ("1", "\"Offer 26 Gy in five fractions over one week for whole breast radiotherapy.\"", "Very strongly supported (90-99%)"),
    ("2", "Offer 26 Gy in 5 fractions over one week for chest wall RT.", "Very strongly supported (90-99%)"),
    ("3", "\"Consider 26 Gy in five fractions over one week for chest wall radiotherapy with reconstruction.\" (Immediate "
          "reconstruction was under 1% in FAST-Forward, 10 implant cases.)", "Strongly supported (70-89%)"),
    ("4", "Offer 26 Gy in 5 fractions over one week for partial breast RT.", "Very strongly supported (90-99%)"),
    ("5", "With significant comorbidity or frailty: \"Consider 28.5 Gy in five fractions over five weeks instead of 26 Gy in "
          "five fractions over one week\".", "Very strongly supported (90-99%)"),
    ("6", "\"Consider 26 Gy in five fractions for nodal radiotherapy (excluding the internal mammary chain [IMC])\" for "
          "patients with significant comorbidities, pending the FAST-Forward nodal results; 15 fractions over three weeks "
          "remains standard.", "Strongly supported (70-89%)"),
    ("7 and DCIS", "Boost: see the box under " + wiki("Breast/Early_breast/BCT", "Tumor bed boost") + "; DCIS: see the "
     + wiki("Breast/DCIS", "DCIS page") + ".", ""),
    ("Papers cited", "Trials the document cites overall (not tied to single statements):"
     + refs(FF, "FAST-Forward nodal substudy", STARTB_1, STARTB_2, FAST10, IMPLOW, "IMPORT HIGH",
            "EBCTCG DCIS overview 2010"), ""),
], RCR21_SRC)

RCR4 = G("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "RCR dose fractionation, 4th edition: breast chapter", [
    ("Whole breast or chest wall", "Without nodal RT or immediate reconstruction: 26 Gy in 5 fractions over 1 week."
     + refs(FF + " (level 1b)", "START-A, START-B, START-P and OCOG (level 1b)"), "Grade A"),
    ("Partial breast", "External beam partial breast RT: 26 Gy in 5 fractions." + refs(IMPLOW, FF), "Grade A"),
    ("Boost", "See the box under " + wiki("Breast/Early_breast/BCT", "Tumor bed boost") + ".", ""),
    ("Regional nodes", "40 Gy in 15 fractions over 3 weeks."
     + refs("MA.20", "EORTC 22922/10925", "EBCTCG nodal meta-analysis", "DBCG Skagen-1 and HypoG-01 (abstracts)",
            "Danish IMN cohort (level 2b)"), "Grade B"),
    ("Frail patients", "Consider 28.5 Gy in 5 weekly fractions." + refs("FAST"), "Grade not read"),
    ("Palliative", "No optimal schedule.", "Grade D"),
    ("DCIS", "No separate graded recommendation (see the " + wiki("Breast/DCIS", "DCIS page") + ").", ""),
], RCR4_SRC)

NICE_OMIT = G("after:Prospective_RT_Omission", "NICE NG101: whole-breast RT and its omission after breast-conserving surgery", [
    ("1.13.3", "Offer whole-breast RT after breast-conserving surgery with clear margins.", "[2018]; \"offer\""),
    ("1.13.7", "Consider omitting RT after breast-conserving surgery with clear margins for women with a \"very low absolute "
     "risk of local recurrence (defined as women aged 65 and over with tumours that are T1N0, ER-positive, HER2-negative and "
     "grade 1 to 2)\" who are willing to take endocrine therapy for at least 5 years.", "[2018]; \"consider\""),
    ("1.13.8", "Explain that local recurrence at 5 years is about 50 per 1000 without RT vs 10 per 1000 with RT, with the "
     "same 10-year survival.", "[2018]"),
], NICE_SRC)

add("Breast/Early_breast/BCT",
    "Guidelines: ASTRO 2018 whole-breast RT (fractionation, boost), NICE NG101 2023, ESMO 2024, ESTRO-ACROP 2022, RCR 2021 and RCR 4th edition",
    WBI_KQ1, WBI_BOOST, RCR_BOOST, NICE_BOOST, NICE_UHF, ESMO_UHF, ESTRO22, RCR21, RCR4, NICE_OMIT)


# ================================================================== Breast/DCIS
DCIS_BOOST = G("after:Boost", "ASTRO 2018: boost for DCIS (KQ2)", [
    ("2D", "A boost may be used for DCIS if any of these apply: age 50 or under, high grade, close (under 2 mm) or positive margins.",
     "Conditional; moderate quality; 92%*"),
    ("2E", "The boost may be omitted for DCIS if all of these apply: age over 50 and screen-detected, total size 2.5 cm or "
           "less, low to intermediate nuclear grade, widely negative margins (3 mm or more).", "Conditional; moderate quality; 100%*"),
], WBI_SRC)

DCIS_HF = G("after:Hypofractionation", "ASTRO 2018 and RCR: hypofractionation for DCIS", [
    ("ASTRO 1G", "\"HF-WBI may be used as an alternative to CF-WBI in patients with DCIS.\"", "Conditional; moderate quality; 86%"),
    ("RCR 2021", "DCIS was not in FAST-Forward; the consensus notes say patients with DCIS only can be offered 26 Gy in 5 "
     "fractions, a pragmatic choice as after START B.", "Note, not a voted statement"),
    ("RCR 4th edition", "No separate graded recommendation for DCIS; the chapter cites BIG 3-07/TROG 07.01 (no difference "
     "between moderate hypofractionation and 50 Gy in 25 fractions).", ""),
], WBI_SRC.replace("From:", "ASTRO 1G from:", 1) + " RCR rows: " + RCR21_SRC[len("From: "):] + " " + RCR4_SRC[len("From: "):])

DCIS_PBI = G("after:APBI", "ASTRO 2023/2024: partial breast irradiation for DCIS (KQ1)", [
    ("Recommended", "PBI is recommended for DCIS if all of these apply: low to intermediate grade, age 40 or over, size 2 cm or less.",
     "S, CC"),
    ("Conditionally recommended", "High grade, or size over 2 cm up to 3 cm; PBI may not be appropriate if both are present.", "C, CC"),
    ("Not recommended", "Positive margins, germline BRCA1/2 mutation, age under 40.", "S, CC"),
], PBI_SRC)

DCIS_RT = G("after:BCS_+/-_RT", "ESMO 2024 and NICE NG101: radiotherapy after breast-conserving surgery for DCIS", [
    ("ESMO", "\"DCIS should be preferentially treated with BCS and WBRT or, in cases of extensive or multicentric DCIS, "
     "mastectomy\". The text describes omission of RT as an option for low-risk DCIS (under 10 mm, low or intermediate "
     "grade, adequate margins).", "[I, A]"),
    ("NICE 1.13.9", "Consider adjuvant RT for DCIS after breast-conserving surgery with clear margins, as a shared decision.",
     "[2009]; \"consider\""),
], ESMO_SRC + " " + NICE_SRC.replace("From:", "And:", 1))

add("Breast/DCIS", "Guidelines: ASTRO 2018 (DCIS boost, hypofractionation), ASTRO 2023/2024 PBI, ESMO 2024, NICE NG101, RCR",
    DCIS_BOOST, DCIS_HF, DCIS_PBI, DCIS_RT)


# ================================================================== Breast/RT_technique
WBI_PLAN = G("after:Whole_Breast_RT", "ASTRO 2018: whole-breast and boost planning (KQ4-5)", [
    ("4A", "Minimise the breast volume receiving more than 105% of the prescription dose.", "Strong; moderate quality; 100%"),
    ("4B", "Contour the tumour bed and aim for 95% or more of it to be covered by the prescription dose; contour or clinically "
           "define the whole breast and aim to cover 95% or more of the breast volume with 95% of the prescription.",
     "Strong; moderate quality; 100%"),
    ("4C", "Contour the heart and minimise heart dose.", "Strong; high quality; 100%"),
    ("4D", "Minimise dose to the contralateral breast, lung and other normal tissues.", "Strong; high quality; 100%"),
    ("4E", "Position the patient for reproducibility.", "Strong; high quality; 100%"),
    ("4F", "Port imaging may be used; daily imaging for significant daily variation; kV planar imaging gives the lowest dose.",
     "Conditional; low quality; 93%"),
    ("5A", "Deliver an external beam boost with a modality that minimises high dose to non-target tissue.", "Strong; moderate quality; 100%"),
    ("5B", "Resimulation for boost planning may be used.", "Conditional; low quality; 100%"),
    ("5C", "Outside trials, a sequential boost is recommended (the strongest evidence).", "Conditional; moderate quality; 100%"),
    ("5D", "Use 3D planning with tumour bed delineation.", "Strong; moderate quality"),
    ("5E", "Minimise heart dose and other normal tissue dose in boost planning.", "Strong; moderate quality"),
    ("5F", "A supine boost needs no extra immobilisation.", "Conditional; low quality"),
], WBI_SRC)

NICE_TECH = G("after:Active_Breath_Hold", "NICE NG101: technique", [
    ("1.13.1", "Use a technique that minimises lung and heart dose.", "[2018]"),
    ("1.13.2", "For left-sided treatment, use deep inspiratory breath-hold.", "[2018]"),
], NICE_SRC)

PMRT_TECH = G("after:Postmastectomy_IMRT", "ASTRO-ASCO-SSO 2025: PMRT techniques (KQ4)", [
    ("4.1", "Use CT-based 3D conformal RT.", "Strong; moderate"),
    ("4.2", "Use IMRT or VMAT when 3D-CRT cannot meet the planning goals.", "Strong; moderate"),
    ("4.3", "Use deep inspiration breath-hold when it lowers heart or lung dose.", "Strong; moderate"),
    ("4.4", "With IMRT or VMAT, use daily image guidance with 3D assessment.", "Strong; low"),
    ("4.5", "For cT1-3 disease, routine bolus is not recommended.", "Strong; moderate"),
    ("4.6", "Use bolus for skin involvement, a positive superficial margin, dermal lymphatic involvement or extensive LVI.",
     "Strong; expert opinion"),
], PMRT_SRC)

OFFERSEN = G("after:Target_Delineation", "ESTRO 2015 and version 1.1 (2016): delineation for elective breast RT (abstract only)", [
    ("2015", "CTV borders for the nodal levels include a 5 mm margin around the large veins running through them; other "
             "vessels serve as landmarks for the breast and chest wall; the paper comments on margins in advanced disease.", ""),
    ("Version 1.1, 2016", "Corrects the caudal border of CTVn_L4 and the lateral border of CTVn_IMN; clarifies the lateral "
     "border of CTVp_breast and planning of humeral head dose.", ""),
], "From: Offersen BV, Boersma LJ, Kirkove C, et al. ESTRO consensus guideline on target volume delineation for elective "
   "radiation therapy of early stage breast cancer. Radiother Oncol 2015;114(1):3-10 (" + doi("10.1016/j.radonc.2014.11.030")
   + ", " + pm(25630428) + "; PMID taken from the page address), and version 1.1, Radiother Oncol 2016 (letter, online "
   "18 January 2016; " + doi("10.1016/j.radonc.2015.12.027") + "; volume and pages not read). <b>Abstract only</b> for "
   "both. " + ra(("PubMed (2015)", "https://pubmed.ncbi.nlm.nih.gov/25630428/"), ("EUR repository (v1.1)", "https://repub.eur.nl/pub/91378/")))

KAIDAR = G("after:Irradiation_after_breast_reconstruction",
           "ESTRO-ACROP 2019: delineation for PMRT after implant-based immediate reconstruction (abstract and part of text only)", [
    ("Key points", "72-100% of local recurrences after mastectomy are in the skin and subcutis, so CTVp_chest wall lies "
     "anterior to the pectoralis major. With a pre-pectoral implant the target is split, and the posterior part is included "
     "only under specific conditions (not read). The implant or expander, acellular dermal matrix and transplanted tissues "
     "are not CTV and should be contoured as organs at risk.", ""),
], "From: Kaidar-Person O, Vrou Offersen B, Hol S, et al. ESTRO ACROP consensus guideline for target volume delineation in "
   "the setting of postmastectomy radiation therapy after implant-based immediate reconstruction for early stage breast "
   "cancer. Radiother Oncol 2019;137:159-166 (" + doi("10.1016/j.radonc.2019.04.010") + "; PMID not read). "
   "<b>Abstract and part of the text only.</b> "
   + ra(("ScienceDirect abstract", "https://www.sciencedirect.com/science/article/abs/pii/S0167814019303627")))

add("Breast/RT_technique",
    "Guidelines: ASTRO 2018 WBI planning, ASTRO-ASCO-SSO 2025 PMRT techniques, NICE NG101, ESTRO delineation 2015/2016 and ESTRO-ACROP 2019 (abstracts)",
    WBI_PLAN, NICE_TECH, PMRT_TECH, OFFERSEN, KAIDAR)


# ================================================================== Breast/Post_mastectomy
PMRT_KQ1 = G("after:Official_guidelines", "ASTRO-ASCO-SSO 2025: PMRT after upfront mastectomy (KQ1) and target volumes (KQ3)", [
    ("1.1", "PMRT is recommended for pN1. Omission may be reasonable for select pN1mic or low-burden pN1a after ALND with "
     "favourable features (pT1-2, low to intermediate grade HR-positive/HER2-negative, postmenopausal, no LVI, low 21-gene "
     "recurrence score)." + refs("EBCTCG meta-analysis", "DBCG 82b/c"), "Strong; high"),
    ("1.2", "PMRT is recommended for any pT4." + refs("EBCTCG meta-analysis", "DBCG 82b/c"), "Strong; high"),
    ("1.3", "PMRT is conditionally recommended for pT3N0; omission, or chest wall RT alone, may be considered with favourable "
     "features." + refs("DBCG 82b/c"), "Conditional; high"),
    ("1.4", "PMRT is not recommended for pT1-2N0; it may benefit patients with several unfavourable features (triple-negative, "
     "high grade, LVI, young age, central or medial tumour)." + refs("EORTC 22922", "Wang et al."), "Strong; low"),
    ("1.5", "A positive mastectomy margin with no other indication: RT to the chest wall or reconstructed breast alone.",
     "Conditional; expert opinion"),
    ("3.1", "Treat the chest wall or reconstructed breast plus the regional nodes (at-risk axilla, supraclavicular and "
     "infraclavicular nodes, IMN); chest wall alone in select cases (for example pT3N0); IMN coverage is individualised."
     + refs("EBCTCG", "EORTC 22922", "MA.20", "DBCG-IMN", "KROG 08-06", "French IMN trial (Hennequin)"), "Strong; high"),
    ("3.4", "T4 or close or positive margins: chest wall or scar boost.", "Conditional; low"),
    ("3.5", "Undissected nodal disease at risk of residual tumour: nodal boost, about 6000 cGy EQD2 for microscopic and "
     "6600 cGy EQD2 or more for gross disease.", "Strong; expert opinion"),
    ("KQ2-KQ4", "After neoadjuvant therapy: see " + wiki("Breast/Post_mastectomy", "Indications for RT following neoadjuvant "
     "chemotherapy") + "; dose-fractionation: Hypofractionation and Breast Reconstruction below; techniques: "
     + wiki("Breast/RT_technique", "RT technique") + ".", ""),
], PMRT_SRC)

RECHT16 = G("after:Official_guidelines", "ASCO/ASTRO/SSO 2016 focused update (superseded by the 2025 guideline)", [
    ("1a", "PMRT reduces locoregional failure, any recurrence and breast cancer mortality in T1-2 tumours with 1-3 positive "
     "nodes; some subsets may not benefit enough, so clinical judgment is needed. No risk model was endorsed. (EBCTCG 2014, "
     "1-3 node subgroup with ALND and systemic therapy: 10-year LRF 21.0% vs 4.3%; 20-year breast cancer mortality 49.4% vs "
     "41.5%, RR 0.78.)", "Evidence based; high quality; strong"),
    ("2", "Positive sentinel node without ALND: PMRT only if it is already justified without knowing about further nodal involvement.",
     "Informal consensus; weak; moderate"),
    ("3", "Persistent nodal disease after neoadjuvant systemic therapy should receive PMRT; evidence is insufficient for or "
          "against PMRT for cN0 disease or nodal pCR after neoadjuvant therapy.", "Informal consensus; low; weak"),
    ("4", "Generally treat the IMN and the supraclavicular-axillary apex as well as the chest wall.",
     "Informal consensus; intermediate; moderate"),
], "From: Recht A, Comen EA, Fine RE, et al. Postmastectomy Radiotherapy: An American Society of Clinical Oncology, "
   "American Society for Radiation Oncology, and Society of Surgical Oncology Focused Guideline Update. Ann Surg Oncol 2016 ("
   + doi("10.1245/s10434-016-5558-8") + "); also J Clin Oncol (" + pm(27646947) + ") and Pract Radiat Oncol (" + pm(27659727)
   + "). The book cites it without its recommendations; levels are given as printed. Trials cited: EBCTCG 2014, MA.20, "
   "EORTC 22922, French IMN trial, DBCG-IMN, Z0011, IBCSG 23-01, AMAROS. "
   + ra(("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5179596")))

ESMO_PMRT = G("after:Official_guidelines", "ESMO 2024: PMRT and nodal RT", [
    ("High risk", "\"PMRT is recommended for high-risk EBC, including involved resection margins, 4 or more involved ALNs\".", "[I, A]"),
    ("Intermediate risk", "\"PMRT should be considered in patients with intermediate-risk features\", \"including those with "
     "1-3 positive ALNs\".", "[I, A]"),
    ("Nodal RT", "\"Nodal RT is recommended for patients with involved LNs\"; its extent depends on the number of involved "
     "nodes, N stage and response to primary systemic therapy.", "[I, B]"),
    ("Reconstruction", "\"If indicated, PMRT can be administered after immediate breast reconstruction\".", "[III, A]"),
], ESMO_SRC)

NICE_PMRT = G("after:Official_guidelines", "NICE NG101: postmastectomy RT", [
    ("1.13.10", "Offer PMRT for node-positive disease (macrometastases) or involved margins.", "[2018]; \"offer\""),
    ("1.13.11", "Consider PMRT for node-negative T3 or T4 disease.", "[2018]; \"consider\""),
    ("1.13.12", "Do not offer PMRT to patients at low risk of local recurrence (for example most node-negative patients).",
     "[2018, amended 2023]"),
], NICE_SRC)

PMRT_KQ2 = G("after:Indications_for_radiotherapy_following_neoadjuvant_chemotherapy",
             "ASTRO-ASCO-SSO 2025: PMRT after neoadjuvant systemic therapy (KQ2)", [
    ("2.1", "Initial cT4 or cN2-3: PMRT is recommended regardless of response.", "Strong; moderate (mainly retrospective data)"),
    ("2.2", "ypN1: PMRT is recommended." + refs("pooled analyses, for example NeoSphere/TRYPHAENA"), "Strong; moderate"),
    ("2.3", "cT1-3N1 or cT3N0 converting to ypN0: PMRT is conditionally recommended, with greater benefit when high-risk "
     "features are present; it may be omitted after ypT0N0. (Exact wording of the ypT0N0 clause not checked against the "
     "journal text.)" + refs("NSABP B-51 (full results pending when the guideline was written)", "RAPCHEM registry"),
     "Conditional; moderate"),
    ("2.4", "cT1-2N0 with ypN0: PMRT is not recommended; it may be considered with several high-risk features.", "Strong; moderate"),
    ("2.5", "Positive margins after neoadjuvant therapy when re-excision is not feasible: PMRT is recommended.",
     "Strong; expert opinion"),
], PMRT_SRC)

NICE_NAC = G("after:Indications_for_radiotherapy_following_neoadjuvant_chemotherapy",
             "NICE NG101: PMRT after neoadjuvant chemotherapy", [
    ("1.13.26-1.13.29", "Offer PMRT if the disease is node-positive or margins are involved after treatment, or if it was "
     "node-positive before treatment; consider PMRT for node-negative T3 disease (before or after treatment).",
     "[2018]; \"offer\" / \"consider\""),
], NICE_SRC)

PMRT_HF = G("after:Hypofractionation", "ASTRO-ASCO-SSO 2025: PMRT dose-fractionation without reconstruction (KQ3)", [
    ("3.2", "Without reconstruction, moderate hypofractionation is recommended (preferred), about 266-267 cGy x 15-16 "
     "fractions, for example 4005 cGy in 15 fractions; conventional fractionation (180-200 cGy x 25-28) in rare cases."
     + refs("British Columbia trial", "START A/B", "Chinese non-inferiority trial (Wang)", "4005 cGy/15 RCT"), "Strong; high"),
    ("Ultrahypofractionation", "2600 cGy in 5 fractions is not recommended for PMRT (limited data; the FAST-Forward nodal "
     "substudy and HYPORT-Adjuvant are ongoing).", ""),
], PMRT_SRC)

PMRT_REC = G("after:Breast_Reconstruction", "ASTRO-ASCO-SSO 2025: PMRT with breast reconstruction (KQ3)", [
    ("3.3", "With reconstruction, moderate hypofractionation (preferred) or conventional fractionation."
     + refs("FABREC (Fractionation on Patient Outcomes After Breast REConstruction; 400 patients, 4256 cGy/16 vs 5000 cGy/25)",
            "RT CHARM (Alliance A221505, about 900 patients; final results pending when the guideline was written)"),
     "Strong; moderate (hypofractionation) / high (conventional)"),
], PMRT_SRC)

add("Breast/Post_mastectomy",
    "Guidelines: ASTRO-ASCO-SSO 2025 PMRT (replaces 2016 update), 2016 focused update summarised, ESMO 2024, NICE NG101",
    PMRT_KQ1, RECHT16, ESMO_PMRT, NICE_PMRT, PMRT_KQ2, NICE_NAC, PMRT_HF, PMRT_REC)


# ================================================================== Breast/Neoadjuvant_chemotherapy
NAC_YPN0 = G("after:cN+_=&gt;_ypN0", "ASTRO-ASCO-SSO 2025: PMRT when nodes convert to ypN0 (KQ2)", [
    ("2.3", "cT1-3N1 or cT3N0 converting to ypN0: PMRT is conditionally recommended, with greater benefit when high-risk "
     "features are present; it may be omitted after ypT0N0." + refs("NSABP B-51 (full results pending when the guideline "
     "was written)", "RAPCHEM registry"), "Conditional; moderate"),
    ("2.4", "cT1-2N0 with ypN0: PMRT is not recommended; it may be considered with several high-risk features.", "Strong; moderate"),
    ("More", "All PMRT recommendations after neoadjuvant therapy: " + wiki("Breast/Post_mastectomy", "Post mastectomy page") + ".", ""),
], PMRT_SRC)

add("Breast/Neoadjuvant_chemotherapy", "Guidelines: ASTRO-ASCO-SSO 2025 PMRT after neoadjuvant therapy", NAC_YPN0)


# ================================================================== Breast/Partial_breast_irradiation
PBI_MAIN = G("after:Consensus_Statements",
             "ASTRO 2023/2024: partial breast irradiation, invasive cancer, techniques and dose (replaces the 2016 update below)", [
    ("Invasive: recommended", "The summary read gives the scope as invasive tumours 3 cm or less with 0-3 positive nodes "
     "(as printed; positive nodes are \"not recommended\" below). PBI is recommended as an alternative to WBI when all of these apply: grade 1-2 (S, H); ER-positive "
     "(S, H); age 50 or over (S, H) or age 40-49 (S, M); tumour 2 cm or less (S, M).", "Strong; quality as listed"),
    ("Invasive: conditionally recommended", "Grade 3, ER-negative, or tumour over 2 cm up to 3 cm; PBI may not be "
     "appropriate if several of these are present.", "C, L"),
    ("Invasive: conditionally not recommended", "HER2-positive without anti-HER2 therapy, LVI, lobular histology.", "C, CC"),
    ("Invasive: not recommended", "Positive nodes, positive margins, known germline BRCA1/2 mutation, age under 40.", "S, CC"),
    ("DCIS", "See the " + wiki("Breast/DCIS", "DCIS page") + ".", ""),
    ("Technique", "3D-CRT recommended (S, H); IMRT recommended (S, M); multicatheter brachytherapy recommended (S, M); "
     "single-entry catheter brachytherapy conditionally recommended (C, M). IORT: see APBI-Intraoperative RT above.",
     "As listed"),
    ("Dose", "External beam: 3000 cGy in 5 once-daily fractions on non-consecutive days within 2 weeks, or 4005 cGy in 15 "
     "once-daily fractions over 3 weeks. HDR brachytherapy: 3010 cGy in 7, 3200 cGy in 8 or 3400 cGy in 10 twice-daily "
     "fractions. PDR: 5000 cGy at 160-180 cGy/h.", "S, M (all)"),
    ("Toxicity and cosmesis", "Once-daily external beam PBI is recommended (S, M); twice-daily 3850 cGy in 10 fractions is "
     "not recommended because of poorer cosmesis (S, M); multicatheter brachytherapy is recommended (S, M); with 4005 cGy in "
     "15 fractions, PBI is recommended over WBI for fewer late toxicities and better cosmesis (S, M).", "S, M"),
    ("Target volumes", "Recommendations on target volumes and planning (Table 6) were not read.", ""),
], PBI_SRC)

PBI_OTHER = G("after:Consensus_Statements", "ESMO 2024 and NICE NG101: partial breast RT", [
    ("ESMO", "\"APBI is an alternative treatment to WBRT in patients with invasive and in situ breast cancer\" at low risk "
     "(text: luminal-like, 3 cm or less, no LVI, non-lobular, grade 1-2, age 50 or over, N0, margins over 2 mm).", "[I, A]"),
    ("NICE 1.13.4", "Consider partial-breast RT (not for lobular cancer) for women with \"a low absolute risk of local "
     "recurrence (defined as women aged 50 and over with tumours that are 3 cm or less, N0, ER-positive, HER2-negative and "
     "grade 1 to 2)\" who are advised to take endocrine therapy for at least 5 years.", "[2018]; \"consider\""),
    ("NICE 1.13.5", "Make the decision as a shared decision with the patient.", "[2018, amended 2023]"),
    ("NICE 1.13.6", "Use external beam RT for partial-breast RT.", "[2018]"),
], ESMO_SRC + " " + NICE_SRC.replace("From:", "And:", 1))

PBI_IORT = G("after:APBI-Intraoperative_RT", "ASTRO 2023/2024 and NICE NG101: intraoperative RT", [
    ("ASTRO, electron IORT", "Not recommended for invasive cancer outside trials or registries.", "S, M"),
    ("ASTRO, kV IORT", "kV IORT alone (without WBI) is not recommended outside trials or registries.", "S, L"),
    ("NICE 1.13.24", "Intrabeam is not recommended for routine commissioning.", "[2018]"),
], PBI_SRC + " " + NICE_SRC.replace("From:", "And:", 1))

PREOP = G("after:APBI-Preoperative_RT", "ESTRO 2026: preoperative RT in breast cancer (abstract only)", [
    ("Content", "Perspectives rather than formal guidelines: the authors state there are too few clinical data to support "
     "formal guidelines. They reviewed 27 phase I-II studies published since 2000, in four working groups (early low-risk "
     "disease, high-risk disease, indication for mastectomy, cross-cutting issues). Preoperative RT remains investigational "
     "(news summary).", ""),
], "From: Zamagni A, Montero Luis A, Mjaaland I, et al. ESTRO recommendations on preoperative radiation therapy in breast "
   "cancer: current and future perspectives. Radiother Oncol 2026;214:111236 (online 27 October 2025; "
   + doi("10.1016/j.radonc.2025.111236") + "; PMID not read). Endorsed by ASTRO (2025). <b>Abstract only</b>, plus a news "
   "summary. "
   + ra(("FAU CRIS abstract", "https://cris.fau.de/publications/353524539"),
        ("ICR repository abstract", "https://repository.icr.ac.uk/items/9671e7d0-978f-4d3e-8a35-ae16a8a07d28"),
        ("OncoDaily summary", "https://oncodaily.com/radiotherapy/radiotherapy-of-breast-cancer_rt")))

add("Breast/Partial_breast_irradiation",
    "Guidelines: ASTRO 2023/2024 PBI (replaces 2016 update), ESMO 2024, NICE NG101, ESTRO 2026 preoperative RT (abstract)",
    PBI_MAIN, PBI_OTHER, PBI_IORT, PREOP)


# ================================================================== Breast/Regional_Lymphatics
SLNB_OMIT = G("after:Surgery_vs._Observation", "ASCO 2025 (ASTRO-endorsed): omitting sentinel node biopsy", [
    ("1.1", "\"SLNB can be omitted for select patients with a small (2 cm or less) breast cancer and a negative finding on "
     "preoperative ALN ultrasound and who fulfill all of the following criteria and for whom the detection of metastatic "
     "sentinel lymph node(s) would not change treatment recommendations\": postmenopausal and 50 years or older; unifocal "
     "IDC 2 cm or less; Nottingham grade 1-2; HR-positive/HER2-negative and intending adjuvant endocrine therapy; no "
     "suspicious nodes on ultrasound (or one, with a benign biopsy); upfront breast-conserving surgery followed by "
     "whole-breast RT in patients under 65." + refs("SOUND", "INSEMA"), "Moderate / Strong"),
    ("1.2", "For patients 65 or older meeting similar criteria, RT after breast-conserving surgery is not mandatory "
     "(extrapolated from older trials)." + refs("PRIME II", "CALGB 9343"), "GPS"),
    ("2.1-2.2", "RT decisions should not change because SLNB was omitted; genomic testing and systemic therapy decisions "
     "are also unchanged. The text notes that candidates for omission may be candidates for PBI, although no trial tested "
     "PBI with omitted SLNB.", "GPS"),
    ("5.1", "No ALND for staging in node-negative patients." + refs("NSABP B-32"), "High / Strong"),
    ("6.1-6.3", "Special situations: SLNB may be offered in multicentric disease, male breast cancer, pregnancy, cT3-4c N0, "
     "DCIS treated with mastectomy and after prior breast surgery; not routinely for DCIS treated with breast-conserving "
     "surgery; ALND for inflammatory cancer and biopsy-proven palpable nodes.", "Low / Conditional"),
], SLNB_SRC)

SLNB_POS = G("after:SLN+:_completion_ALND_vs_no_further_dissection", "ASCO 2025 (ASTRO-endorsed): positive sentinel nodes", [
    ("3.1", "ALND is not recommended for cN0 patients with 1-2 positive sentinel nodes having breast-conserving surgery and "
     "whole-breast RT (ALND may be considered if it would change eligibility for a CDK4/6 inhibitor or olaparib, as a "
     "shared decision)." + refs("ACOSOG Z0011", "SENOMAC", "IBCSG 23-01"), "High / Strong"),
    ("4.1", "After mastectomy with 1-2 positive sentinel nodes: ALND can be omitted and PMRT with RNI offered (see "
     + wiki("Breast/Regional_Lymphatics", "Surgery vs Radiotherapy") + ").", "High / Strong"),
    ("4.2", "pT1-2 pN1 after mastectomy, not receiving PMRT or RNI: completion ALND is recommended.", "High / Strong"),
    ("4.3", "Mastectomy with 3 or more positive nodes: ALND followed by PMRT.", "High / Strong"),
], SLNB_SRC)

ESMO_AX = G("after:SLN+:_completion_ALND_vs_no_further_dissection", "ESMO 2024: positive sentinel nodes", [
    ("Axilla", "cN0 with micrometastases or 1-2 involved sentinel nodes, treated with breast-conserving surgery and WBRT "
     "without prior primary systemic therapy: no further axillary surgery." + refs("AMAROS", "OTOASOR", "Z0011 (discussed in the text)"),
     "[II, A]"),
], ESMO_SRC)

SLNB_RT = G("after:Surgery_vs_Radiotherapy", "ASCO 2025 (ASTRO-endorsed): nodal RT instead of ALND after mastectomy", [
    ("4.1", "cN0, invasive tumour 5 cm or less, mastectomy, 1-2 positive sentinel nodes: ALND can be omitted and PMRT with "
     "regional nodal irradiation offered. AMAROS figures quoted in the guideline: 10-year axillary recurrence 0.93% with "
     "ALND vs 1.82% with axillary RT; lymphoedema 24.5% vs 11.9%."
     + refs("OTOASOR", "AMAROS", "SENOMAC", "SINODAR-ONE", "IBCSG 23-01"), "High / Strong"),
], SLNB_SRC)

NICE_NODAL = G("after:Supraclavicular/Internal_Mammary", "NICE NG101: regional nodal RT", [
    ("1.13.19", "No nodal RT if the nodes are histologically negative.", ""),
    ("1.13.20", "No axillary RT after axillary clearance.", "[amended 2023]"),
    ("1.13.21", "Supraclavicular RT for 4 or more involved nodes.", ""),
    ("1.13.22", "Supraclavicular RT for 1-3 involved nodes with other poor prognostic factors.", ""),
    ("1.13.23", "Consider including the internal mammary chain in nodal RT for node-positive disease (macrometastases).",
     "[2018]; \"consider\""),
    ("Dose", "40 Gy in 15 fractions over 3 weeks for regional nodal irradiation (1.13.16, see "
     + wiki("Breast/Early_breast/BCT", "BCT page") + ").", "[2023]"),
], NICE_SRC)

add("Breast/Regional_Lymphatics", "Guidelines: ASCO 2025 SLNB update (ASTRO-endorsed), ESMO 2024, NICE NG101 nodal RT",
    SLNB_OMIT, SLNB_POS, ESMO_AX, SLNB_RT, NICE_NODAL)


# ================================================================== Breast/Recurrence
DELPHI = G("after:Salvage_Breast_Conservation", "International Delphi consensus 2026: second ipsilateral breast cancer events after BCT", [
    ("Surgery", "Salvage mastectomy should no longer be the only standard (100%); a second breast-conserving treatment is a "
     "reasonable option (100%).", "Strong consensus"),
    ("Re-irradiation", "Breast re-irradiation is recommended with a second breast-conserving treatment (94%); partial-breast "
     "re-irradiation is a recommended salvage option (91%)." + refs(RTOG1014, TAM, SU, TOLLAN), "Strong consensus"),
    ("Technique", "Multicatheter interstitial brachytherapy is the most acceptable technique (91%); external beam RT is "
     "acceptable (84%). Doses were not specified in the text read.", "Strong consensus / consensus"),
    ("Toxicity", "Late grade 3 or worse toxicity of about 10% is acceptable (brachytherapy 79%, external beam 76%).", "Consensus"),
    ("Not endorsed", "50 kV IORT (88% against), protons (91% against), thermal or radiofrequency ablation.", ""),
    ("Axilla", "SLNB for an invasive second event with no prior axillary staging (100%); repeat SLNB after prior SLNB if cN0 "
     "(90%). Not endorsed: axillary RT as a substitute for staging (94% against), ALND after prior SLNB (97% against).",
     "Strong consensus"),
], "From: Hannoun-Levi JM, Margenthaler JA, Anderson B, et al. Local management of second ipsilateral breast cancer events "
   "after primary breast-conserving therapy: an international Delphi consensus. Lancet Oncol 2026 (online 29 July 2026; "
   + doi("10.1016/S1470-2045(26)00177-4") + "; volume, pages and PMID not read). Listed as ASTRO-endorsed (2026) on ASTRO's "
   "guideline list. 36 surgeons, radiation oncologists and physicists; consensus 75% or more agreement, strong consensus 90% "
   "or more; 78 of 97 items reached consensus, 35 strong. The authors state these are structured expert consensus, not "
   "evidence-based recommendations, and that no randomised data exist. Supporting papers are the key studies the paper cites. "
   + ra(("full text (Policy Review)", "https://www.essoweb.org/wp-content/uploads/2026/08/local-recurrences-breast-cancer.pdf"),
        ("ASTRO guideline list", "https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines")))

add("Breast/Recurrence", "Guidelines: international Delphi consensus 2026 on second ipsilateral breast cancer events", DELPHI)


# ================================================================== Breast/Breast_chemotherapy
CONCUR = G("after:Sequential_Chemo_-&gt;_RT_vs._Concurrent_Chemo-RT",
           "ESTRO-endorsed international consensus 2024: RT with new systemic treatments", [
    ("CDK4/6 inhibitors", "With concurrent adjuvant locoregional RT: study in trials or registries (100%). With concurrent "
     "palliative or ablative extracranial RT: could be offered (90%)." + refs("monarchE", "NATALEE"), ""),
    ("PARP inhibitors", "Concurrent RT should be investigated in trials (97.5%); not offered for advanced disease outside "
     "trials (80%)." + refs("OlympiA"), ""),
    ("T-DM1", "Concurrent adjuvant locoregional RT might be considered (92.5%); not with WBRT or intracranial SRS (90%, "
     "radionecrosis). KATHERINE: radiation pneumonitis 1.5% (11/740) with T-DM1 vs 0.7% (5/720) with trastuzumab."
     + refs("KATHERINE"), ""),
    ("T-DXd", "Concurrent RT: trials or registries (100%).", ""),
    ("Immunotherapy", "Concurrent locoregional RT could be considered (95%). KEYNOTE-522: grade 3 or worse pneumonitis 0.9% "
     "vs 0.5%, grade 3 or worse skin toxicity 4.7% vs 0.3%." + refs("KEYNOTE-522"), ""),
    ("Trastuzumab and pertuzumab", "Concurrent locoregional RT could be offered (100%).", ""),
    ("PI3K and mTOR inhibitors", "Concurrent RT not offered (90% and 95%).", ""),
    ("Follow-on, from a summary", "ESMO-ESTRO consensus statements on the safety of combining RT with targeted therapies "
     "(Radiother Oncol 2025; " + pm(41016600) + ", PMID from a search address): 18 experts, 107 publications, 74 scenarios, "
     "agreement on all 74; not breast-specific. Read only via a news summary ("
     + a("https://oncodaily.com/radiotherapy/radiotherapy-of-breast-cancer_rt", "OncoDaily") + ").", ""),
], "From: Meattini I, Becherini C, Caini S, et al. International multidisciplinary consensus on the integration of "
   "radiotherapy with new systemic treatments for breast cancer: European Society for Radiotherapy and Oncology "
   "(ESTRO)-endorsed recommendations. Lancet Oncol 2024;25(2):e73-e83 (DOI not read in the text). Modified Delphi, 40 "
   "panellists; agreement thresholds 75% (75-89% support, 90-99% strong, 100% unanimous); agreement shown in brackets. "
   "Supporting papers are trials the consensus cites. "
   + ra(("full text (FLORE repository)", "https://flore.unifi.it/retrieve/ba6c5179-1d3c-4b12-898a-8b5840d14206/2024_Meattini%20et%20al_Lancet%20Oncol_Consensus%20RT-drug%20breast.pdf")))

add("Breast/Breast_chemotherapy", "Guidelines: ESTRO-endorsed consensus 2024 on RT with new systemic treatments", CONCUR)


# ================================================================== Breast/Guidelines
ESMO_GEN = G("after:Clinical_/_treatment_topics", "ESMO 2024: early breast cancer, radiotherapy recommendations (comprehensive guideline)", [
    ("Local treatment", "\"BCS with post-operative RT is the preferred local treatment option for the majority of patients "
     "with EBC\".", "[I, A]"),
    ("WBRT", "\"WBRT is recommended after BCS\".", "[I, A]"),
    ("Elsewhere in NeoRO", "Hypofractionation: " + wiki("Breast/Early_breast/BCT", "BCT") + "; APBI: "
     + wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation") + "; PMRT and nodal RT: "
     + wiki("Breast/Post_mastectomy", "Post mastectomy") + "; axilla: " + wiki("Breast/Regional_Lymphatics", "Regional lymphatics")
     + "; DCIS: " + wiki("Breast/DCIS", "DCIS") + ".", ""),
    ("Text, not graded", "Boost for unfavourable risk factors (relative reduction in local recurrence 41% at 10 years and 35% "
     "at 20 years); omission of RT in older or comorbid women taking 5 or more years of endocrine therapy described as an "
     "option if a higher local recurrence risk is accepted; the resected axilla is not irradiated unless there is residual "
     "disease; concurrent T-DM1 with RT considered safe; weekly 5.7-6.0 Gy x 5 for frail patients.", ""),
    ("Not addressed", "DIBH, IMRT, protons; concurrent RT with capecitabine, CDK4/6 inhibitors, olaparib or pembrolizumab.", ""),
], ESMO_SRC)

STG25 = G("after:Clinical_/_treatment_topics", "St Gallen 2025 consensus: radiotherapy votes", [
    ("Low-risk ER-positive, 69 years", "Stage 1, life expectancy over 10 years: more than 95% favoured RT (moderate or "
     "ultra-hypofractionation and/or PBI); a separate vote strongly recommended both endocrine therapy and RT.", "Panel vote"),
    ("PBI", "An option for age over 50, more favoured with higher BMI or larger breasts. Case (60s, T1c ER-positive grade 1-2, "
     "negative axillary ultrasound): 41% WBI without axillary surgery, 29% PBI without axillary surgery, 29% SLNB then PBI if "
     "node-negative. The text notes WBI gives incidental RT to the sentinel nodes in 65% vs 10% with PBI.", "Panel vote"),
    ("26 Gy in 5 fractions", "Preferred for low-risk ER-positive grade 1-2 disease at age 50 or over and endorsed for all "
     "patients after BCS; acceptable for the chest wall; not preferred with RNI or with implants or reconstruction.", "Panel vote"),
    ("Boost", "Preferred for higher risk, acceptable at intermediate risk, not preferred at low risk (table, no percentages).", "Panel vote"),
    ("PMRT", "ER-positive with one positive node: the panel was split evenly. Most other node-positive disease or residual "
     "disease after neoadjuvant chemotherapy: PMRT favoured, with moderate hypofractionation preferred. Stage 1-2 with ypN0: "
     "omission of PMRT favoured. Stage 3 or inflammatory: PMRT standard.", "Panel vote"),
    ("Axilla", "Isolated tumour cells: no dissection and no nodal RT. ER-positive/HER2-negative with one micrometastatic "
     "sentinel node: nodal RT or observation over ALND. Residual macrometastasis in one sentinel node after neoadjuvant "
     "chemotherapy (ER-positive or HER2-positive): nodal RT without ALND favoured pending trials. TNBC with macrometastases: "
     "ALND standard. Lobular: 60% against omitting SLNB.", "Panel vote"),
    ("DCIS", "Fully excised, grade 2, ER-positive: RT favoured by 40% for any size, 49% if 0.3 cm or more, 77% if 1 cm or "
     "more. Size 1-2 cm: RT favoured by 97% at age 40, 98% at age 55, and 64% at age 70 (36% surveillance).", "Panel vote"),
], "From: Burstein HJ, Curigliano G, Gnant M, et al. Tailoring treatment to cancer risk and patient preference: the 2025 "
   "St Gallen International Breast Cancer Consensus Statement on individualizing therapy for patients with early breast "
   "cancer. Ann Oncol 2025;36(12):1433-1446 (" + doi("10.1016/j.annonc.2025.09.007") + "; PMID not read). Votes of the "
   "19th conference panel. " + ra(("full text", "https://air.unimi.it/retrieve/32ffcdae-f623-473b-9d38-3100a403e494/PIIS0923753425047180.pdf")))

STG23 = G("after:Clinical_/_treatment_topics", "St Gallen 2023 consensus: radiotherapy votes (as reported by a German expert commentary)", [
    ("Fractionation", "Moderate hypofractionation preferred for PMRT by 64%, for WBI in invasive cancer by 61% and for WBI in "
     "DCIS by 56%; 5 x 5.2 Gy chosen by 11%, 16% and 19%.", "Panel vote"),
    ("Low-risk DCIS", "Adjuvant RT favoured by 73% (premenopausal) and 54% (postmenopausal).", "Panel vote"),
    ("Boost after pCR", "12.6% omit; 23.8% omit only for clinical stage I-II; 25.4% do not omit.", "Panel vote"),
    ("PMRT, ER-positive pT3", "49% for vs 45.6% against.", "Panel vote"),
    ("Heterozygous ATM", "74%: not a contraindication to RT.", "Panel vote"),
    ("One positive sentinel node after neoadjuvant therapy", "ALND 47%, axillary RT 20%, both 29%.", "Panel vote"),
], "From: Krug D, Banys-Paluchowski M, Brucker SY, et al. Radiotherapy statements of the 18th St. Gallen International "
   "Breast Cancer Consensus Conference - a German expert perspective. Strahlenther Onkol 2024;200(6):461-467 ("
   + doi("10.1007/s00066-024-02209-7") + ", " + pm(38393398) + "). The St Gallen 2023 statement itself (Curigliano et al., "
   "Ann Oncol 2023) was not read; the votes are as this commentary reports them. "
   + ra(("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11111516/")))

AGO = G("after:Clinical_/_treatment_topics", "AGO Breast 2026 (with DEGRO): adjuvant radiotherapy, selected items", [
    ("Whole breast", "Moderate hypofractionation, about 40 Gy in 15-16 fractions: 1a/A/++. 26 Gy in 5 fractions (or 28.5 Gy "
     "in 5 weekly fractions): 1b/B/+ (the slide quotes FAST-Forward 10-year results from ESTRO 2025: ipsilateral breast "
     "tumour relapse 2.0% with 26 Gy/5 vs 3.6% with 40 Gy/15, HR 0.62; 27 Gy/5 3.3%, HR 0.98; congress data). Conventional "
     "fractionation: 1a/B/+/-. RT omission (life expectancy under 10 years, pT1 pN0 R0, HR-positive HER2-negative, endocrine "
     "therapy): 1a/B/+.", "Oxford LoE / GR / AGO"),
    ("Boost", "Age 50 or under: 1b/B/++; over 50 with a risk factor: 2b/B/+; SIB with hypofractionated WBI: 1b/B/++."
     + refs("RTOG 1005", "IMPORT HIGH", "HYPOSIB"), "Oxford LoE / GR / AGO"),
    ("5 fractions elsewhere", "26 Gy in 5 fractions to the nodes: 2b/B/-; after reconstruction: 5/D/-.", "Oxford LoE / GR / AGO"),
    ("PBI", "3D-CRT 15 x 2.67 Gy: 1b/A/++; IMRT 5 x 6 Gy: 1b/A/+; multicatheter brachytherapy: 1b/A/+; 10 x 3.85 Gy twice "
     "daily: 1b/A/-; balloon: 2b/B/-; IORT alone: 1b/A/+/-.", "Oxford LoE / GR / AGO"),
    ("PMRT", "4 or more nodes: 1a/A/++; 1-3 nodes, high risk: 1a/A/+; 1-3 nodes, low risk, with ALND: 1b/B/-; T3/T4: 1a/A/++. "
     "After neoadjuvant chemotherapy: cN0 ypN0, PMRT/RNI \"-\"; cN1 ypN0, PMRT \"+\" (the slide quotes NSABP B-51, HR 0.88)."
     + refs(SUPREMO, B51), "Oxford LoE / GR / AGO"),
    ("Regional nodes", "4 or more nodes: 1a/A/++; 1-3 nodes: 1a/A/+ (the slide quotes the EBCTCG 2023 meta-analysis, RR for "
     "breast cancer mortality 0.87). RNI with 26 Gy in 5 fractions: 2b/B/-.", "Oxford LoE / GR / AGO"),
    ("Axilla", "Positive sentinel node meeting SENOMAC criteria: breast or chest wall plus axilla levels I-IV, 1b/B/+; 3 or "
     "more positive sentinel nodes: axillary RT (AMAROS), 1b/B/+; no axillary RT after ALND, 1a/A/--.", "Oxford LoE / GR / AGO"),
], "From: AGO Breast Committee. Diagnosis and Treatment of Patients with Early and Advanced Breast Cancer, version 2026.1E, "
   "chapter 13: Adjuvant Radiotherapy. Grades are Oxford level of evidence / grade of recommendation / AGO grade (++, +, "
   "+/-, -). Slide-format guideline read through a tool summary of the slides: check the slides before quoting grades. "
   "Trial figures (FAST-Forward 10-year, NSABP B-51, SUPREMO, EBCTCG) are as quoted on the AGO slides, partly congress or "
   "secondary data. It supplements the DEGRO 2007/2008 entries in the book. "
   + ra(("AGO 2026 chapter 13 (PDF)", "https://www.ago-online.de/fileadmin/ago-online/Empfehlungen_2026/Englisch/AGO_2026E_13_Adjuvant_Radiotherapy.pdf")))


def _li(name, cite, read, pages):
    return f"<li><b>{name}</b>: {cite} <i>Read: {read}.</i> Boxes: {pages}.</li>"


BCT = wiki("Breast/Early_breast/BCT", "BCT")
DCIS = wiki("Breast/DCIS", "DCIS")
TECH = wiki("Breast/RT_technique", "RT technique")
PMRT = wiki("Breast/Post_mastectomy", "Post mastectomy")
NAC = wiki("Breast/Neoadjuvant_chemotherapy", "Neoadjuvant chemotherapy")
PBI = wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation")
LN = wiki("Breast/Regional_Lymphatics", "Regional lymphatics")
REC = wiki("Breast/Recurrence", "Recurrence")
CHEMO = wiki("Breast/Breast_chemotherapy", "Breast chemotherapy")
HERE = "this page, below Clinical / treatment topics"

TOP = HTML("top", "<h3>Guidelines read for the December 2026 update</h3>\n"
           "<p>The book's guideline list stops in 2016. These guidelines and consensus statements were read in December "
           "2026; their recommendations are in orange boxes on the pages named. \"Read\" says how much of each was read.</p>\n<ul>"
           + _li("ASTRO 2018, whole-breast irradiation",
                 "Smith BD et al. Pract Radiat Oncol 2018;8(3):145-152 (" + doi("10.1016/j.prro.2018.01.012") + ", "
                 + pm(29545124) + "). Replaces the 2010/2011 ASTRO fractionation guideline; ASTRO lists a replacement as in progress.",
                 "full text of the executive summary; the evidence supplement was not read", BCT + ", " + DCIS + ", " + TECH)
           + _li("ASTRO-ASCO-SSO 2025, postmastectomy RT",
                 "Jimenez RB et al. J Clin Oncol 2025;43(30):3292-3311 (" + doi("10.1200/JCO-25-01747") + ", " + pm(40955654)
                 + "); also in Pract Radiat Oncol and Ann Surg Oncol. Replaces the 2016 focused update.",
                 "full text", PMRT + ", " + NAC + ", " + TECH)
           + _li("ASCO/ASTRO/SSO 2016, PMRT focused update (superseded)",
                 "Recht A et al. Ann Surg Oncol 2016 (" + doi("10.1245/s10434-016-5558-8") + "); J Clin Oncol " + pm(27646947) + ".",
                 "full text", PMRT)
           + _li("ASTRO 2023/2024, partial breast irradiation",
                 "Shaitelman SF et al. Pract Radiat Oncol 2024;14(2):112-132 (" + doi("10.1016/j.prro.2023.11.001") + ", " + pm(37977261)
                 + "). Replaces the 2009 statement, the 2016 update and the 2017 IORT update.",
                 "summary only (Guideline Central excerpt of the tables and press releases); full text not readable",
                 PBI + ", " + DCIS)
           + _li("ASCO 2025, sentinel lymph node biopsy (ASTRO-endorsed)",
                 "Park KU et al. J Clin Oncol 2025 (" + doi("10.1200/JCO-25-00099") + ").", "full text", LN)
           + _li("International Delphi consensus 2026, second ipsilateral breast cancer events (ASTRO-endorsed)",
                 "Hannoun-Levi JM et al. Lancet Oncol 2026 (" + doi("10.1016/S1470-2045(26)00177-4") + ").", "full text", REC)
           + _li("ESMO 2024, early breast cancer",
                 "Loibl S et al. Ann Oncol 2024;35(2):159-182 (" + doi("10.1016/j.annonc.2023.11.016") + ", " + pm(38101773) + ").",
                 "full text (author accepted manuscript)", BCT + ", " + PMRT + ", " + PBI + ", " + LN + ", " + DCIS + ", " + HERE)
           + _li("NICE NG101 (2018, RT section updated 2023)",
                 a("https://www.nice.org.uk/guidance/ng101/chapter/Recommendations", "NICE NG101 recommendations") + ".",
                 "full recommendations page (evidence reviews not read)",
                 BCT + ", " + PMRT + ", " + PBI + ", " + LN + ", " + DCIS + ", " + TECH)
           + _li("ESTRO-ACROP 2022, patient selection and dose-fractionation",
                 "Meattini I et al. Lancet Oncol 2022;23(1):e21-e31 (" + doi("10.1016/S1470-2045(21)00539-8") + ").",
                 "full text (repository copy); the final panel tables were not read", BCT)
           + _li("GEC-ESTRO Breast Cancer Working Group 2026, patient selection for APBI",
                 "Polgar C et al. Clin Transl Radiat Oncol 2026;59:101170 (" + doi("10.1016/j.ctro.2026.101170") + "). "
                 "Replaces the GEC-ESTRO 2010 selection criteria; no formal evidence grades assigned.",
                 "abstract only", PBI)
           + _li("ESTRO-ACROP 2023, positioning, immobilisation and setup verification",
                 "Mast ME et al. Tech Innov Patient Support Radiat Oncol 2023;28:100219 (" + doi("10.1016/j.tipsro.2023.100219")
                 + ", " + pm(37745181) + ").", "full text (PMC); no grades listed", TECH)
           + _li("ESTRO 2015 and version 1.1 (2016), delineation for elective breast RT",
                 "Offersen BV et al. Radiother Oncol 2015;114(1):3-10 (" + doi("10.1016/j.radonc.2014.11.030") + ").",
                 "abstract only", TECH)
           + _li("ESTRO-ACROP 2019, delineation after implant-based reconstruction",
                 "Kaidar-Person O et al. Radiother Oncol 2019;137:159-166 (" + doi("10.1016/j.radonc.2019.04.010") + ").",
                 "abstract and part of the text", TECH)
           + _li("ESTRO 2026, preoperative RT (ASTRO-endorsed)",
                 "Zamagni A et al. Radiother Oncol 2026;214:111236 (" + doi("10.1016/j.radonc.2025.111236") + ").",
                 "abstract only, plus a news summary", PBI + ", " + wiki("Breast/Advanced_breast", "Advanced breast"))
           + _li("ESTRO-endorsed international consensus 2024, RT with new systemic treatments",
                 "Meattini I et al. Lancet Oncol 2024;25(2):e73-e83. The 2025 ESMO-ESTRO follow-on statements were read only "
                 "in a news summary.", "full text", CHEMO)
           + _li("ASCO/ASTRO/SSO 2020, management of hereditary breast cancer",
                 "Tung NM et al. J Clin Oncol 2020;38(18):2080-2106 (" + doi("10.1200/JCO.20.00299") + ", " + pm(32243226) + ").",
                 "ASTRO's summary table of recommendations; full text not read", BCT)
           + _li("Ontario Health (CCO)/ASCO 2021, management of the axilla",
                 "Brackstone M et al. J Clin Oncol 2021;39(27):3056-3082 (" + doi("10.1200/JCO.21.00934") + ", " + pm(34279999)
                 + "). Parts taken from the ASCO SLNB guideline are superseded by the ASCO 2025 SLNB update.",
                 "summary only (ASCO Post report); evidence and strength labels not read", LN)
           + _li("MASCC 2023, prevention and management of acute radiation dermatitis",
                 "Behroozian T et al. Lancet Oncol 2023;24(4):e172-e185 (" + doi("10.1016/S1470-2045(23)00067-0") + ", "
                 + pm(36990615) + "); systematic review (part 1): eClinicalMedicine 2023;58:101886 (" + pm(37181415) + ").",
                 "abstract only for the recommendations", wiki("Breast/Randomized", "Randomized") + ", "
                 + wiki("Breast/RT_toxicity", "RT toxicity"))
           + _li("USPSTF 2024, screening for breast cancer",
                 "Nicholson WK et al. JAMA 2024;331(22):1918-1930 (" + doi("10.1001/jama.2024.5534") + "). Replaces the "
                 "2009 statement cited in the book.", "final recommendation statement",
                 wiki("Breast/Breast_overview", "Breast overview"))
           + _li("Italian Sarcoma Group 2024, localised angiosarcoma (consensus)",
                 "Palassini E et al. Cancer Treat Rev 2024;126:102722 (" + doi("10.1016/j.ctrv.2024.102722") + ").",
                 "full text; no levels of evidence assigned", wiki("Sarcoma/Breast_sarcoma", "Breast sarcoma"))
           + _li("RCR 2021 hypofractionation consensus statements",
                 a("https://www.rcr.ac.uk/media/g2qg4yra/rcr-publications_postoperative-radiotherapy-for-breast-cancer-hypofractionation-rcr-consensus-statements_may-2021.pdf",
                   "RCR, May 2021") + ".", "full text", BCT + ", " + DCIS)
           + _li("RCR Radiotherapy dose fractionation, 4th edition, breast chapter",
                 a("https://www.rcr.ac.uk/media/br2aqgpd/03-breast-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf",
                   "RCR breast chapter") + ".", "full chapter", BCT + ", " + DCIS)
           + _li("St Gallen 2025 consensus",
                 "Burstein HJ et al. Ann Oncol 2025;36(12):1433-1446 (" + doi("10.1016/j.annonc.2025.09.007") + ").",
                 "full text", HERE)
           + _li("St Gallen 2023 consensus, RT votes",
                 "as reported by Krug D et al. Strahlenther Onkol 2024;200(6):461-467 (" + doi("10.1007/s00066-024-02209-7")
                 + ", " + pm(38393398) + ").", "full text of the commentary; the St Gallen 2023 statement itself was not read", HERE)
           + _li("AGO Breast 2026, adjuvant radiotherapy chapter (with DEGRO)",
                 a("https://www.ago-online.de/fileadmin/ago-online/Empfehlungen_2026/Englisch/AGO_2026E_13_Adjuvant_Radiotherapy.pdf",
                   "AGO 2026 chapter 13") + ".", "slides, through a tool summary; grades to be checked against the slides", HERE)
           + "</ul>\n<p>Searched for but not found as stand-alone documents (December 2026): an ESTRO-ACROP guideline on "
           "tumour bed and boost delineation for external beam RT, an ESTRO-ACROP consensus on RT after neoadjuvant "
           "systemic therapy, and an ESTRO DCIS consensus. ESMO living-guideline updates after 2024 were not checked.</p>")

add("Breast/Guidelines",
    "Guidelines read Dec 2026 (ASTRO 2018 WBI, ASTRO-ASCO-SSO 2025 PMRT, ASTRO 2023/2024 PBI, ASCO 2025 SLNB, Delphi 2026 recurrence, ESMO 2024, NICE NG101, ESTRO, GEC-ESTRO 2026, RCR, St Gallen 2023/2025, AGO 2026, Tung 2020, Brackstone 2021, MASCC 2023, USPSTF 2024)",
    TOP, ESMO_GEN, STG25, STG23, AGO)
