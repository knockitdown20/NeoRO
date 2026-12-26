"""Altered fractionation and hypoxia in head and neck cancer (pages Head_&_Neck/Altered_Fractionation and Head_&_Neck/Hypoxia).
Read 26 December 2026 in PubMed, PMC, ClinicalTrials.gov, the EU trials register, ASTRO, RCR, DAHANCA and ESMO documents.
Verbatim quotes for figures that are not in a PubMed abstract: /home/claude/work/notes/hn_tech_fraction.md. Merged by gen_hn_tech.py."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF

AF = "Head_&_Neck/Altered_Fractionation"
HX = "Head_&_Neck/Hypoxia"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
P3 = "Phase III"
RND = "Randomised"
IPD = "Individual patient data"
NMA = "Network meta-analysis"
SEC = "Secondary analysis"
PH1 = "Phase I"
PROSP = "Prospective cohort"


def ab(*ids):
    return [("PubMed abstract" + ("" if len(ids) == 1 else f" {k + 1}"), f"https://pubmed.ncbi.nlm.nih.gov/{i}/") for k, i in enumerate(ids)]


def T(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


RCR = "https://www.rcr.ac.uk/media/2ahl12m4/07-head-neck-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf"
RCRN = "https://www.rcr.ac.uk/news-policy/latest-updates/fourth-edition-of-radiotherapy-dose-fractionation-guidance-launched/"
ESMO = "https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf"
DHRT = "https://dahanca.dk/uploads/TilFagfolk/Guideline/GUID_DAHANCA_Radiotherapy_guidelines_2025.pdf"
DHNI = "https://www.sundhed.dk/assets-cms/media/n5ybmwa4/dahanca_nimorazole_v30_admgodk100335.pdf"

# =========================================================== ALTERED FRACTIONATION
# ---------------------------------------------------------------- guidelines (top)
G_RCR = G("top", "Dose and fractionation: Royal College of Radiologists (UK) 2024", [
    ("Radiotherapy alone, oropharynx, hypopharynx and larynx (not T1-2 glottic):",
     "70 Gy in 35 fractions over 7 weeks; the same dose given 6 fractions a week over 6 weeks; or 65-66 Gy in 30 fractions over 6 weeks."
     + refs(GR("Lacas 2017 (MARCH)", "Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis", "Lacas", 2017, pmid=28757375),
            GR("Price 2022 (65-66 Gy in 30)", "Similar long-term swallowing outcomes for accelerated, mildly-hypofractionated radiotherapy compared to conventional fractionation in oropharyngeal cancer: A multi-centre study", "Price", 2022, pmid=35595173)),
     "Grade A; Grade B; Grade C"),
    ("With concurrent chemotherapy:",
     "70 Gy in 35 fractions over 7 weeks; 70 Gy in 33 fractions over 6.5 weeks (oropharynx); or 65-66 Gy in 30 fractions over 6 weeks."
     + refs(GR("Nguyen-Tan 2014 (RTOG 0129)", "Randomized phase III trial to test accelerated versus standard fractionation in combination with concurrent cisplatin for head and neck carcinomas in the Radiation Therapy Oncology Group 0129 trial: long-term report of efficacy and toxicity", "Nguyen-Tan", 2014, pmid=25366680),
            GR("Bourhis 2012 (GORTEC 99-02)", "Concomitant chemoradiotherapy versus acceleration of radiotherapy with or without concomitant chemotherapy in locally advanced head and neck carcinoma (GORTEC 99-02)", "Bourhis", 2012, pmid=22261362)),
     "Grade B; Grade C; Grade C"),
    ("Primary site only, no elective nodes (early larynx):",
     "63 Gy in 28 fractions over 5.5 weeks; 55 Gy in 20 fractions over 4 weeks; 50 Gy in 16 fractions over 3 weeks for T1 only."
     + refs(GR("Sapienza 2019 (meta-analysis, early glottis)", "Altered-fractionation radiotherapy improves local control in early-stage glottic carcinoma: A systematic review and meta-analysis of 1762 patients", "Sapienza", 2019, pmid=31109700)),
     "Grade B; Grade C; Grade C"),
    ("Postoperative:",
     "60 Gy in 30 fractions over 6 weeks to the operated areas, with up to 66 Gy in 33 fractions to high-risk subvolumes; no accelerated schedule is listed."
     + refs(GR("Matuschek 2018 (postoperative meta-analysis)", "Accelerated vs. conventionally fractionated adjuvant radiotherapy in high-risk head and neck cancer: a meta-analysis", "Matuschek", 2018, pmid=30286777)),
     "Grade B"),
    ("Hyperfractionation:", "The text notes the 8.1% survival gain at 5 years in MARCH, but calls the technique difficult to implement and not widely used. The HYPNO trial was not yet published and is not discussed.", ""),
], "Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition, section 7 (head and neck cancer); launched 5 January 2024. Read at: "
   + a(RCR, "chapter (PDF)") + "; " + a(RCRN, "launch notice"))

G_ESMO = G("top", "Altered fractionation: EHNS-ESMO-ESTRO 2020", [
    ("Stage II disease, radiotherapy alone:",
     "A slightly more intense schedule is recommended: hyperfractionation (for example 80.5 Gy in 70 fractions of 1.15 Gy twice daily over 7 weeks) or moderate acceleration (66-70 Gy in 33-35 fractions over 5.5-6 weeks)."
     + refs(GR("Horiot 1992 (EORTC 22791)", "Hyperfractionation versus conventional fractionation in oropharyngeal carcinoma: final analysis of a randomized trial of the EORTC cooperative group of radiotherapy", "Horiot", 1992, pmid=1480768),
            GR("Overgaard 2003 (DAHANCA 6 and 7)", "Five compared with six fractions per week of conventional radiotherapy of squamous-cell carcinoma of head and neck: DAHANCA 6 and 7 randomised controlled trial", "Overgaard", 2003, pmid=14511925)), "[I, A]"),
    ("Not fit for cisplatin:",
     "Hyperfractionated or accelerated radiotherapy without chemotherapy is one of the alternatives, next to concurrent carboplatin-5-FU or cetuximab."
     + refs(GR("Lacas 2017 (MARCH)", "Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis", "Lacas", 2017, pmid=28757375)), "[II, A]"),
    ("With cisplatin:",
     "With accelerated radiotherapy (70 Gy in 6 weeks) two cycles of cisplatin 100 mg/m2 are regarded as equivalent to three cycles with 7-week radiotherapy, with better compliance."
     + refs(GR("Nguyen-Tan 2014 (RTOG 0129)", "Randomized phase III trial to test accelerated versus standard fractionation in combination with concurrent cisplatin for head and neck carcinomas in the Radiation Therapy Oncology Group 0129 trial: long-term report of efficacy and toxicity", "Nguyen-Tan", 2014, pmid=25366680)), "[I, A]"),
    ("Treatment time:", "Delays should be avoided or compensated.", ""),
], "Machiels JP, et al. Ann Oncol 2020;31(11):1462-1475. " + PL("Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Machiels", 2020, pmid=33239190, doi="10.1016/j.annonc.2020.07.011")
   + ". Supporting papers chosen by the NeoRO editors from this page. Read at: " + a(ESMO, "full text (University of Milan repository)")
   + ". Also relevant (names only): ASTRO guideline on oropharyngeal carcinoma 2017 (" + PL("Radiation therapy for oropharyngeal squamous cell carcinoma: Executive summary of an ASTRO Evidence-Based Clinical Practice Guideline", "Sher", 2017, pmid=28428019)
   + "); ASTRO guideline on HPV-positive oropharyngeal carcinoma 2024 (" + PL("Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline", "Margalit", 2024, pmid=39078350)
   + "); ASTRO-ESTRO consensus on fractionation during the COVID-19 pandemic 2020 (" + PL("Practice Recommendations for Risk-Adapted Head and Neck Cancer Radiation Therapy During the COVID-19 Pandemic: An ASTRO-ESTRO Consensus Statement", "Thomson", 2020, pmid=32302681) + ").")

# ---------------------------------------------------------------- hypofractionation (top)
HYPO = S("top", "Moderate hypofractionation: 55 Gy in 20 fractions and other short schedules", [
    E("HYPNO, IAEA (12 centres in 10 low- and middle-income countries)", "55 Gy in 20 fractions over 4 weeks vs 66 Gy in 33 fractions, 6 a week, over 5.5 weeks, with or without cisplatin", [
        "Randomised, open-label, phase III, non-inferiority; 2014-2020; 792 patients (395 vs 397) of 836 planned. Weekly cisplatin 35 mg/m2 was allowed. Two primary endpoints, each with a 10% margin: locoregional control and grade 3 or higher late adverse events.",
        "Bentzen SM, Gupta T, Jacinto AA, Rosenblatt E, et al. Int J Radiat Oncol Biol Phys 2026;125(2):387-398." + sp(PL("Hypofractionated Versus Normofractionated Accelerated Radiation Therapy With or Without Cisplatin for Locally Advanced Head and Neck Squamous Cell Carcinoma (HYPNO): A Randomized, Open-Label, Phase 3, Noninferiority Trial", "Bentzen", 2026, pmid=41711624, doi="10.1016/j.ijrobp.2025.12.056")) + ".",
        "Non-inferior for locoregional control (p=0.04) and for grade 3+ late adverse events (p=0.004). At 3 years the arms differed by no more than 1.4 percentage points in OS, PFS, locoregional control and grade 3+ late events.",
        "3-year OS 54.1% (20 fractions) vs 55.5% (33 fractions), p=0.62; PFS 44.0% vs 45.3%, p=0.42 (2023 congress report, in which 73% had stage III-IV disease and 76% received chemotherapy).",
        "No significant heterogeneity of effect on locoregional control in the planned subgroups.",
        "Note: the control arm was itself accelerated (6 fractions a week), not 70 Gy in 7 weeks.",
    ], read=ab(41711624) + [("ASTRO news release, October 2023", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2023/accelerated-radiation-treatment-could-reduce-head-and-neck-cancer-patient-burden-in-low-and-middle")], tags=[P3, NONINF, ABS]),
    E("ELAN-RT, GORTEC (France, Monaco)", "split course 55 Gy in 20 fractions (two 2-week courses, 2-week gap) vs 70 Gy in 35 fractions; frail patients aged 70 or older, stage II-IV, curative intent", [
        "Randomised, open-label, phase III, non-inferiority (margin 16%); 2013-2018; 101 vs 100 patients analysed. Frailty by geriatric assessment; median age 82. Primary endpoint: alive with complete locoregional response at 6 months.",
        "Ortholan C, Auperin A, Tao Y, Renard S, et al. Lancet Healthy Longev 2026;7(1):100812." + sp(PL("Hypofractionated split-course versus standard radiotherapy in frail older patients with head and neck squamous-cell carcinoma (ELAN-RT trial): a non-inferiority, multicentre, open-label, randomised controlled trial", "Ortholan", 2026, pmid=41713468, doi="10.1016/j.lanhl.2025.100812")) + ". Median follow-up 56.6 months.",
        "Primary endpoint reached by 35% (split course) vs 33% (standard); difference +2% (95% CI -11 to 15).",
        "Median OS 13.0 months (95% CI 10.3-17.0) with the split course vs 18.9 months (14.3-30.9) with standard fractionation; HR 1.32 (0.97-1.81).",
        "Grade 3-5 acute adverse events 36% vs 47% (p=0.13).",
        "Conclusion: an option for frail older patients, but because of the survival result only for those judged unsuitable for standard fractionation after geriatric assessment.",
    ], read=ab(41713468), tags=[P3, NONINF, ABS]),
    E("HYPCON 2, AIIMS New Delhi (India)", "postoperative chemoradiotherapy 50 Gy in 20 fractions vs 60 Gy in 30 fractions, both with cisplatin 40 mg/m2; positive margin and/or extracapsular extension", [
        "Randomised phase II (1:2), 2023-2025; 63 patients, 61 analysed (42 in 20 fractions, 19 in 30 fractions); 89.4% oral cavity. Primary endpoint: 1-year locoregional control.",
        "Ramadas A, et al. ASTRO Annual Meeting, September 2026, abstract 255.",
        "1-year locoregional control 87.8% (20 fractions) vs 84.2% (30 fractions), p=0.761; 1-year DFS 80.9% vs 57.9%, p=0.037.",
        "Grade 3 skin reactions 4.9% vs 26.3% (p=0.01). Compliance 95.2% vs 73.7% (p=0.04).",
        "Small, single-centre, short follow-up; no peer-reviewed report found by December 2026.",
    ], read=[("ASTRO 2026 programme", "https://amportal.astro.org/sessions/sh-07-22966/the-hypcon-trial-2-a-phase-ii-randomized-study-evaluating-hypofractionated-vs-conventional-ad-114218")], tags=[RP2, CONG]),
    E("Tandon 2018 (India)", "accelerated simultaneous boost IMRT (60 Gy to the high-dose volume, 50 Gy elective) vs 70/63/56 Gy in 35 fractions", [
        "Randomised, 60 patients. The abstract does not give the number of fractions in the study arm; it states a shorter overall time.",
        "Tandon S, Gairola M, Ahlawat P, Rawat S, et al. J Egypt Natl Canc Inst 2018;30(3):107-115." + sp(PL("Randomized controlled study comparing simultaneous modulated accelerated radiotherapy versus simultaneous integrated boost intensity modulated radiotherapy in the treatment of locally advanced head and neck cancer", "Tandon", 2018, pmid=29960876, doi="10.1016/j.jnci.2018.06.001")) + ". Median follow-up 25.5 months.",
        "2-year PFS 80.0% (accelerated) vs 53.3% (35 fractions), p=0.028; OS 86.7% vs 60.0%, p=0.020. Acute and 2-year late toxicity similar.",
        "Arms were not balanced for primary site; far too small to change practice.",
    ], read=ab(29960876), tags=[RND, ABS]),
    E("Dwivedi 2023 (India)", "64 Gy in 25 fractions vs 70 Gy in 35 fractions, both with cisplatin; stage III-IV oropharynx", [
        "Alternate allocation (not randomised); 44 vs 49 patients recruited, 34 in each arm completed full-dose radiotherapy; follow-up 6-18 months.",
        "Dwivedi A, Raza MW, Prasad SN, Singh A. Asian Pac J Cancer Prev 2023;24(12):4077-4083." + sp(PL("Prospective Study to Compare Efficacy of Conventional Chemoradiotherapy with Hypofractionated Chemoradiotherapy in Locally Advanced Carcinoma of Oropharynx", "Dwivedi", 2023, pmid=38156840, doi="10.31557/APJCP.2023.24.12.4077")) + ".",
        "Complete response at 3 months 100% vs 96.7%; DFS and OS up to 12 months comparable; grade II mucositis 67.6% vs 79.4%.",
    ], read=ab(38156840), tags=[PROSP, ABS]),
    E("Roy 2025", "hypofractionated vs conventional radiotherapy, pooled", [
        "Meta-analysis of six controlled clinical trials with 310 patients (without HYPNO, which is larger than all of them together).",
        "Roy A, Chatterjee S, Biswas P. Hypofractionated versus conventional radiotherapy for head-and-neck cancer: a systematic review and meta-analysis. Ann Oncol Res Ther 2025." + sp(PL("Hypofractionated versus conventional radiotherapy for head-and-neck cancer: A systematic review and meta-analysis", "Roy", 2025, doi="10.4103/aort.aort_37_24")) + ".",
        "No significant difference in any reported endpoint (response, survival, recurrence, skin reaction, mucositis).",
    ], read=[("library record of the abstract", "https://library.kab.ac.ug/Record/doaj-art-2cc777d61b5e48588a32dc3c614f8a77/Description")], tags=[META, ABS]),
    E("PET-NECK, radiotherapy schedules (UK)", "three permitted chemoradiotherapy schedules: 68-70 Gy in 34-35, 60-66 Gy in 30 or 55 Gy in 20 fractions", [
        "Non-randomised comparison within a randomised trial of neck dissection vs PET-CT surveillance; 525 patients: 181 (34%), 288 (55%) and 56 (11%).",
        "Vreugdenhil M, Fong C, Sanghera P, Hartley A, et al. Oral Oncol 2021;113:105112." + sp(PL("Hypofractionated chemoradiation for head and cancer: Data from the PET NECK trial", "Vreugdenhil", 2021, pmid=33321287, doi="10.1016/j.oraloncology.2020.105112")) + ". Minimum follow-up 2 years.",
        "No significant difference in local control, OS or quality of life between the schedules.",
    ], read=ab(33321287), tags=[SEC, ABS]),
    E("Birmingham, UK (Chan 2011)", "55 Gy in 20 fractions over 25 days with carboplatin", [
        "150 consecutive patients, stage II-IV, larynx, oropharynx, oral cavity and hypopharynx.",
        "Chan AK, Sanghera P, Choo BA, McConkey C, et al. Clin Oncol (R Coll Radiol) 2011;23(1):34-39." + sp(PL("Hypofractionated accelerated radiotherapy with concurrent carboplatin for locally advanced squamous cell carcinoma of the head and neck", "Chan", 2011, pmid=20863676, doi="10.1016/j.clon.2010.07.015")) + ". Median follow-up 25 months.",
        "2-year OS 74.9%, local control 78.3%, DFS 67.2%. Tube-dependent at 1 year 13% of survivors.",
    ], read=ab(20863676), tags=[RETRO, ABS]),
    E("Two UK centres (Miller 2026)", "55 Gy in 20 fractions with VMAT, early glottic cancer excluded", [
        "119 patients referred 2018-2025 (113 completed); 37% had performance status 2 or worse; 76% had the primary and both sides of the neck treated.",
        "Miller D, Clarke K, Abdeltawab K, Zeniou A, et al. Clin Oncol (R Coll Radiol) 2026;59:104332." + sp(PL("A Multicentre Retrospective Cohort Study of Hypofractionated Radiotherapy in Head and Neck Cancer", "Miller", 2026, pmid=42759386, doi="10.1016/j.clon.2026.104332")) + ".",
        "Grade 3 mucositis at the end of treatment 64%; gastrostomy 45%. Early p16-positive oropharynx: complete response 90%, 3-year OS 85%.",
    ], read=ab(42759386), tags=[RETRO, ABS]),
    E("Egypt (Abdelhafiz 2023)", "62.5 Gy in 25 fractions with weekly cisplatin 40 mg/m2, IMRT", [
        "Single arm, 62 patients, high-risk stage II to IVA.",
        "Abdelhafiz N, Mahmoud D, Gad M, Essa H, et al. J Med Life 2023;16(5):743-750." + sp(PL("Effect of definitive hypo-fractionated radiotherapy concurrent with weekly cisplatin in locally advanced squamous cell carcinoma of the head and neck", "Abdelhafiz", 2023, pmid=37520484, doi="10.25122/jml-2023-0003")) + ". Median follow-up 24 months.",
        "2-year locoregional control 87.1%, OS 83.9%. Grade 3 mucositis 72.6%, dysphagia 41.9%.",
    ], read=ab(37520484), tags=[PROSP, ABS]),
    E("UK multicentre comparison (Price 2022)", "65-66 Gy in 30 fractions over 6 weeks vs 70 Gy in 35 fractions over 7 weeks, no chemotherapy; oropharynx", [
        "Observational, 2015-2018; 136 vs 97 patients.",
        "Price JM, West CM, Dixon LM, Iyizoba-Ebozue Z, et al. Radiother Oncol 2022;172:111-117 (corrigendum 2022;177:163)." + sp(PL("Similar long-term swallowing outcomes for accelerated, mildly-hypofractionated radiotherapy compared to conventional fractionation in oropharyngeal cancer: A multi-centre study", "Price", 2022, pmid=35595173, doi="10.1016/j.radonc.2022.05.013")) + ".",
        "Locoregional control and OS similar (p=0.78 and 0.95). Tube feeding at 1 year 6% (6 weeks) vs 10% (7 weeks), p=0.27. No difference in MDADI swallowing scores.",
    ], read=ab(35595173), tags=[RETRO, ABS]),
    E("Three-week schedules (USA, phase I)", "46.5 Gy in 15 fractions, postoperative (HYPORT) or as de-intensified treatment of HPV-positive oropharynx (HYHOPE)", [
        "HYPORT: 12 patients with intermediate-risk resected disease; no dose-limiting toxicity; 46.5 Gy in 15 fractions chosen for a randomised phase II trial. Moon DH, Avkshtol V, Vo D, Ahn C, et al. Int J Radiat Oncol Biol Phys 2024;118(1):157-164." + sp(PL("HYPORT: Phase 1 Study of 3-Week Hypofractionated Postoperative Radiation Therapy for Head and Neck Squamous Cell Carcinoma", "Moon", 2024, pmid=37380084, doi="10.1016/j.ijrobp.2023.06.010")) + ".",
        "HYHOPE: 24 patients, T1-3 N0-2, p16-positive, 10 pack-years or fewer, three weekly doses of cisplatin; no late grade 3+ toxicity, but a 2-year locoregional recurrence of 13.8% (95% CI 3.2-32%). Moon DH, Avkshtol V, Hughes RS, Ahn C, et al. Int J Radiat Oncol Biol Phys 2025;123(3):694-702." + sp(PL("HYHOPE: A Phase 1 Study of Deintensified Hypofractionated Radiation Therapy for Human Papillomavirus-Associated Oropharynx Cancer", "Moon", 2025, pmid=40383163, doi="10.1016/j.ijrobp.2025.05.009")) + ".",
    ], read=ab(37380084, 40383163), tags=[PH1, ABS]),
], intro="One large phase III trial (HYPNO) supports 55 Gy in 20 fractions for definitive treatment, with or without weekly cisplatin; its control arm was 66 Gy at 6 fractions a week. No phase III result exists for postoperative hypofractionation. "
         "Early glottic cancer has its own randomised trials of 2.25-2.4 Gy per fraction: see " + wiki("Head_&_Neck/Larynx/Glottis", "Larynx, glottis") + ". Palliative short schedules: see " + wiki("Head_&_Neck/Palliation", "Palliation") + ".")

# ---------------------------------------------------------------- treatment time (top)
TIME = S("top", "Overall treatment time and missed fractions", [
    E("National Cancer Database (Xiang 2021)", "prolongation of definitive radiotherapy (66-70 Gy in 30-35 fractions)", [
        "36,367 patients, nasopharynx, oropharynx, larynx or hypopharynx, 2004-2015; adjusted Cox models and propensity matching.",
        "Xiang M, Gensheimer MF, Pollom EL, Holsinger FC, et al. Radiother Oncol 2021;156:201-208." + sp(PL("Prolongation of definitive head and neck cancer radiotherapy: Survival impact and predisposing factors", "Xiang", 2021, pmid=33383061, doi="10.1016/j.radonc.2020.12.025")) + ".",
        "The hazard of death rose by 2% per day of prolongation (p&lt;0.0001). 4-year OS was 4% lower with 4-8 extra days and 12% lower with more than 8; 1-3 extra days made no significant difference.",
        "Centres treating more than 11.5 patients a year had a 55% lower risk of long prolongation.",
    ], read=ab(33383061), tags=[REG, ABS]),
    E("National Cancer Database (Shaikh 2016)", "treatment time in the chemoradiotherapy era, definitive and postoperative", [
        "19,531 patients. Definitive radiotherapy: accelerated less than 47 days, standard 47-56, prolonged more than 56.",
        "Shaikh T, Handorf EA, Murphy CT, Mehra R, et al. Int J Radiat Oncol Biol Phys 2016;96(5):967-975." + sp(PL("The Impact of Radiation Treatment Time on Survival in Patients With Head and Neck Cancer", "Shaikh", 2016, pmid=27869097, doi="10.1016/j.ijrobp.2016.08.046")) + ".",
        "OS against standard time: prolonged HR 1.25 (95% CI 1.14-1.37), accelerated HR 0.84 (0.73-0.97).",
        "With definitive chemoradiotherapy (9200 patients): prolonged HR 1.29 (1.11-1.50); accelerated HR 0.76 (0.57-1.01), not significant.",
    ], read=ab(27869097), tags=[REG, ABS]),
    E("National Cancer Database (Ho 2018)", "surgery plus postoperative radiotherapy: which delay matters", [
        "15,064 patients, 2004-2013.",
        "Ho AS, Kim S, Tighiouart M, Mita A, et al. Cancer 2018;124(15):3154-3162." + sp(PL("Quantitative survival impact of composite treatment delays in head and neck cancer", "Ho", 2018, pmid=29742280, doi="10.1002/cncr.31533")) + ".",
        "Mortality rose with each day beyond 40 days between surgery and radiotherapy, up to 70 days (HR 1.14, 95% CI 1.01-1.28), and with each extra day of radiotherapy, up to 55 days (HR 1.25, 1.11-1.41).",
    ], read=ab(29742280), tags=[REG, ABS]),
    E("Dose lost per day (Withers 1988; Slevin 1992)", "estimates of accelerated repopulation", [
        "Withers: nearly 500 oropharyngeal cancers plus published series. Repopulation accelerates about 4 weeks (+/- 1) after the start; about 0.6 Gy per day is needed to compensate. Withers HR, Taylor JM, Maciejewski B. Acta Oncol 1988;27(2):131-146." + sp(PL("The hazard of accelerated tumor clonogen repopulation during radiotherapy", "Withers", 1988, pmid=3390344, doi="10.3109/02841868809090333")) + ".",
        "Slevin (Christie, Manchester): 496 T2-3 larynx cancers treated in 9-41 days; time factor 0.5-0.6 Gy per day, starting no later than 3 weeks. Slevin NJ, Hendry JH, Roberts SA, Agren-Cronqvist A. Radiother Oncol 1992;24(4):215-220." + sp(PL("The effect of increasing the treatment time beyond three weeks on the control of T2 and T3 laryngeal cancer using radiotherapy", "Slevin", 1992, pmid=1410576, doi="10.1016/0167-8140(92)90226-k")) + ".",
    ], read=ab(3390344, 1410576), tags=[RETRO, ABS]),
    E("IMPACT database (Khalil 2003)", "compliance in five randomised fractionation trials (EORTC 22791, 22811 and 22851, Princess Margaret, CHART)", [
        "2566 patients. Treatment lasted on average 3.9 days longer than the minimum; 25% had delays of 6 days or more, even within trials.",
        "Khalil AA, Bentzen SM, Bernier J, Saunders MI, et al. Int J Radiat Oncol Biol Phys 2003;55(3):568-575." + sp(PL("Compliance to the prescribed dose and overall treatment time in five randomized clinical trials of altered fractionation in radiotherapy for head-and-neck carcinomas", "Khalil", 2003, pmid=12573743, doi="10.1016/s0360-3016(02)03790-2")) + ".",
    ], read=ab(12573743), tags=[SEC, ABS]),
    E("UK national audit (James 2008)", "effect of the national guideline on interruptions", [
        "48 centres, 631 patients, 2005. 63% had one or more interruptions; 88% of these finished within 1 day of the target, against 62% in the 2002 audit.",
        "James ND, Williams MV, Summers ET, Jones K, et al. Clin Oncol (R Coll Radiol) 2008;20(8):599-605." + sp(PL("The management of interruptions to radiotherapy in head and neck cancer: an audit of the effectiveness of national guidelines", "James", 2008, pmid=18555671, doi="10.1016/j.clon.2008.05.003")) + ". Worked examples of compensation: Dale RG, et al. Clin Oncol (R Coll Radiol) 2002;14(5):382-393" + sp(PL("Practical methods for compensating for missed treatment days in radiotherapy, with particular reference to head and neck schedules", "Dale", 2002, pmid=12555877, doi="10.1053/clon.2002.0111")) + ".",
    ], read=ab(18555671, 12555877), tags=["Audit", ABS]),
], intro="No randomised trial has tested how to compensate for missed days. The figures below are observational, and part of the association may come from frailer patients having more interruptions.")

G_DHT = G("top", "Missed fractions: DAHANCA radiotherapy guideline 2025", [
    ("Overall time:", "Keep the planned overall time if possible when treatment is prolonged; give the missing fraction as soon as possible, ideally within a week.", "no grade"),
    ("Limits to compensation:", "No more than one extra fraction a week, no more than 13 consecutive treatment days, no more than 3 days with two fractions within 2 weeks at conventional fraction size, and at least 6 hours between fractions. For longer breaks hyperfractionation and dose escalation may be considered."
     + refs(GR("Overgaard 2003 (DAHANCA 6 and 7)", "Five compared with six fractions per week of conventional radiotherapy of squamous-cell carcinoma of head and neck: DAHANCA 6 and 7 randomised controlled trial", "Overgaard", 2003, pmid=14511925),
            GR("Fu 1995 (RTOG 83-13, interval between fractions)", "Late effects of hyperfractionated radiotherapy for advanced head and neck cancer: long-term follow-up results of RTOG 83-13", "Fu", 1995, pmid=7790242)), "no grade"),
    ("Quality target:", "First to last fraction within 41 days with 6 or 10 fractions a week, within 48 days with 5 fractions a week.", "no grade"),
], "Danish Head and Neck Cancer Group. Radiotherapy guidelines 2025, content approved 3 May 2025. Supporting papers chosen by the NeoRO editors. Read at: " + a(DHRT, "guideline (PDF)"))

# ---------------------------------------------------------------- RT alone
HFX = S("after:RT_Alone", "Hyperfractionation vs conventional fractionation: long-term results and trials missing above", [
    E("RTOG 90-03, final report (2014)", "four arms, 70 Gy in 35 fractions as control (see the entry below for the schedules)", [
        "1076 patients analysed; median follow-up of survivors 14.1 years.",
        "Beitler JJ, Zhang Q, Fu KK, Trotti A, et al. Int J Radiat Oncol Biol Phys 2014;89(1):13-20." + sp(PL("Final results of local-regional control and late toxicity of RTOG 9003: a randomized trial of altered fractionation radiation for locally advanced head and neck cancer", "Beitler", 2014, pmid=24613816, doi="10.1016/j.ijrobp.2013.12.027")) + ".",
        "Censored at 5 years, only hyperfractionation (81.6 Gy) improved locoregional control: HR 0.79 (95% CI 0.62-1.00), p=0.05; concomitant boost HR 0.82 (0.65-1.05), p=0.11. Hyperfractionation also improved OS at 5 years (HR 0.81, p=0.05), but not with all follow-up included.",
        "97% of locoregional failures came within 5 years.",
        "Grade 3-5 toxicity at 5 years: 16.7% after the 6-week vs 9.0% after the 7-week schedules (ad hoc, p=0.06). Among disease-free patients 13.0% had a feeding tube at 5 years after concomitant boost vs 4.8% after hyperfractionation.",
        "Conclusion: only hyperfractionation improved control and OS at 5 years without more late toxicity.",
    ], read=ab(24613816) + [("full text (PMC)", PMC + "PMC4664465/")], tags=[P3]),
    E("Princess Margaret Hospital (Canada)", "58 Gy in 40 fractions twice daily vs 51 Gy in 20 fractions once daily, both over 4 weeks", [
        "Randomised, 1988-1995, 331 patients, T3-4 N0 or any N-positive oropharynx, hypopharynx or larynx.",
        "Cummings B, Keane T, Pintilie M, Warde P, et al. Radiother Oncol 2007;85(1):7-16" + sp(PL("Five year results of a randomized trial comparing hyperfractionated to conventional radiotherapy over four weeks in locally advanced head and neck cancer", "Cummings", 2007, pmid=17920715, doi="10.1016/j.radonc.2007.09.010")) + ". O'Sullivan B, Hui Huang S, Keane T, Xu W, et al. Clin Transl Radiat Oncol 2020;21:69-76" + sp(PL("Durable therapeutic gain despite competing mortality in long-term follow-up of a randomized hyperfractionated radiotherapy trial for locally advanced head and neck cancer", "O'Sullivan", 2020, pmid=32055717, doi="10.1016/j.ctro.2020.01.003")) + ". Median follow-up 13.6 years.",
        "OS at 5 years 40% (hyperfractionated) vs 30%, p=0.04; at 10 years 21% vs 18%. Locoregional control at 10 years 49% vs 39%, p=0.05.",
        "Adjusted for prognostic factors: death HR 0.69 (95% CI 0.55-0.88), locoregional failure HR 0.65 (0.48-0.89).",
        "Grade 3 or higher late toxicity at 10 years 11% vs 14% (p=0.27).",
        "The survival gain fades after 5 years because of competing, mostly smoking-related deaths.",
    ], read=ab(17920715, 32055717), tags=[RND, ABS]),
    E("Rio de Janeiro (Pinto 1991, Brazil)", "70.4 Gy in 64 fractions twice daily vs 66 Gy in 33 fractions, both in 6.5 weeks; stage III-IV oropharynx", [
        "Randomised, 1986-1989, 112 patients, 98 analysed.",
        "Pinto LH, Canary PC, Araujo CM, Bacelar SC, et al. Int J Radiat Oncol Biol Phys 1991;21(3):557-562." + sp(PL("Prospective randomized trial comparing hyperfractionated versus conventional radiotherapy in stages III and IV oropharyngeal carcinoma", "Pinto", 1991, pmid=1869454, doi="10.1016/0360-3016(91)90670-y")) + ". Median follow-up 25 months.",
        "Control in the oropharynx 84% vs 64% (p=0.02), no difference in the nodes. OS at 42 months 27% vs 8% (p=0.03).",
    ], read=ab(1869454), tags=[RND, ABS]),
    E("RTOG 95-12 (USA)", "79.2 Gy in 66 fractions twice daily vs 70 Gy in 35 fractions; T2N0 glottic", [
        "Randomised, 1996-2003, 250 patients: 5-year local control 78% vs 70% (p=0.14). Trotti A, et al. Int J Radiat Oncol Biol Phys 2014;89(5):958-963" + sp(PL("Randomized trial of hyperfractionation versus conventional fractionation in T2 squamous cell carcinoma of the vocal cord (RTOG 9512)", "Trotti", 2014, pmid=25035199, doi="10.1016/j.ijrobp.2014.04.041")) + ". Details: " + wiki("Head_&_Neck/Larynx/Glottis", "Larynx, glottis") + ".",
    ], read=ab(25035199), tags=[P3, ABS]),
    E("DAHANCA hyperfractionated accelerated radiotherapy (Denmark)", "76 Gy in 56 fractions, 10 a week, with nimorazole and no chemotherapy", [
        "Prospective multicentre cohort, 2007-2018, 295 patients, T1-4 N0-3, 59% stage III-IV; IMRT in more than 90%.",
        "Sakso M, Andersen E, Bentzen J, Andersen M, et al. Acta Oncol 2019;58(10):1495-1501." + sp(PL("A prospective, multicenter DAHANCA study of hyperfractionated, accelerated radiotherapy for head and neck squamous cell carcinoma", "Sakso", 2019, pmid=31519130, doi="10.1080/0284186X.2019.1658897")) + ". Median follow-up 66 months.",
        "3-year locoregional failure 19%, OS 66%; failure 7% in p16-positive and 15% in other oropharyngeal cancers, 22% larynx, 30% hypopharynx, 35% oral cavity. 60% needed a feeding tube.",
        "The randomised comparison with 66 Gy at 6 fractions a week, DAHANCA 9, stopped after 77 patients (2000-2006). Evensen JF, Sand Hansen H, Overgaard M, Johansen J, et al. Acta Oncol 2019;58(10):1502-1505" + sp(PL("DAHANCA 9 - a randomized multicenter study to compare accelerated normo-fractionated radiotherapy with accelerated hyperfractionated radiotherapy in patients with primary squamous cell carcinoma of the head and neck (HNSCC)", "Evensen", 2019, pmid=31282236, doi="10.1080/0284186X.2019.1629012")) + "; its results could not be read (letter without abstract).",
    ], read=ab(31519130) + [("DAHANCA 9 in the trial table of MARCH 2017 (PMC)", PMC + "PMC5737765/")], tags=[PROSP, ABS]),
], intro="Hyperfractionation means more, smaller fractions to a higher total dose in the same overall time. EORTC 22791 and the first RTOG 90-03 reports are described in the original text below.")

ACC = S("after:RT_Alone", "Acceleration vs conventional fractionation: updates and trials missing above", [
    E("DAHANCA 6, final report (Denmark)", "6 vs 5 fractions a week, same total dose; glottic cancer", [
        "Randomised phase III, 694 patients; median treatment time 38 vs 46 days. Primary endpoint: locoregional failure.",
        "Lyhne NM, Primdahl H, Kristensen CA, Andersen E, et al. Radiother Oncol 2015;117(1):91-98." + sp(PL("The DAHANCA 6 randomized trial: Effect of 6 vs 5 weekly fractions of radiotherapy in patients with glottic squamous cell carcinoma", "Lyhne", 2015, pmid=26255764, doi="10.1016/j.radonc.2015.07.004")) + ". Median follow-up 14.5 years.",
        "Locoregional failure 21.6% (6 a week) vs 29.3% (5 a week); HR 0.72 (95% CI 0.53-0.97), p=0.04. T1-2: HR 0.60 (0.41-0.89).",
        "Laryngectomy HR 0.72 (0.50-1.04). Disease-specific, event-free and overall survival similar. More severe acute mucositis, late morbidity comparable.",
    ], read=ab(26255764), tags=[P3, ABS]),
    E("DAHANCA 6 and 7, p16 analysis", "effect of 6 fractions a week by p16 status", [
        "794 of the randomised patients had tumour tissue.",
        "Lassen P, Eriksen JG, Krogdahl A, Therkildsen MH, et al. Radiother Oncol 2011;100(1):49-55." + sp(PL("The influence of HPV-associated p16-expression on accelerated fractionated radiotherapy in head and neck cancer: evaluation of the randomised DAHANCA 6&7 trial", "Lassen", 2011, pmid=21429609, doi="10.1016/j.radonc.2011.02.010")) + ".",
        "Locoregional failure was lower with 6 fractions a week in p16-positive (HR 0.56, 95% CI 0.33-0.96) and p16-negative tumours (HR 0.77, 0.60-0.99).",
        "Swallowing in the whole trial: severe acute dysphagia 47% (6 a week) vs 38% (5 a week), p=0.001; no difference in chronic dysphagia up to 5 years. Mortensen HR, Overgaard J, Jensen K, Specht L, et al. Acta Oncol 2013;52(7):1535-1542" + sp(PL("Factors associated with acute and late dysphagia in the DAHANCA 6 & 7 randomized trial with accelerated radiotherapy for head and neck cancer", "Mortensen", 2013, pmid=24047339, doi="10.3109/0284186X.2013.824609")) + ".",
    ], read=ab(21429609, 24047339), tags=[SEC, ABS]),
    E("ARTSCAN (Sweden)", "68 Gy in 4.5 weeks (1.1 + 2 Gy a day) vs 68 Gy in 7 weeks (2 Gy a day)", [
        "Randomised phase III, 1998-2006, 750 patients, 83% stage III-IV. Primary endpoint: locoregional control at 2 years.",
        "Zackrisson B, Nilsson P, Kjellen E, Johansson KA, et al. Radiother Oncol 2011;100(1):41-48" + sp(PL("Two-year results from a Swedish study on conventional versus accelerated radiotherapy in head and neck squamous cell carcinoma--the ARTSCAN study", "Zackrisson", 2011, pmid=21295880, doi="10.1016/j.radonc.2010.12.010")) + ". Mature results: Zackrisson B, Kjellen E, Soderstrom K, Brun E, et al. Radiother Oncol 2015;117(1):99-105" + sp(PL("Mature results from a Swedish comparison study of conventional versus accelerated radiotherapy in head and neck squamous cell carcinoma - The ARTSCAN trial", "Zackrisson", 2015, pmid=26427805, doi="10.1016/j.radonc.2015.09.024")) + ".",
        "2-year locoregional control 71% (accelerated) vs 67%. At 5 years 65.5% vs 64.9% (p=0.75); cancer-specific survival 62.2% vs 63.3% (p=0.99); OS similar (p=0.99). p16 status did not select patients who gained.",
        "Worse acute reactions, and worse quality of life at the end of treatment and at 3 months, with acceleration; few differences later. Nyqvist J, et al. Radiother Oncol 2016;118(2):335-341" + sp(PL("Differences in health related quality of life in the randomised ARTSCAN study; accelerated vs. conventional radiotherapy for head and neck cancer. A five year follow up", "Nyqvist", 2016, pmid=26777124, doi="10.1016/j.radonc.2015.12.024")) + ".",
    ], read=ab(21295880, 26427805, 26777124), tags=[P3, ABS]),
    E("EORTC 22851", "72 Gy in 45 fractions over 5 weeks vs 70 Gy in 35 fractions over 7 weeks; T2-4, hypopharynx excluded", [
        "Randomised phase III, 1985-1995, 512 patients.",
        "Horiot JC, Bontemps P, van den Bogaert W, Le Fur R, et al. Radiother Oncol 1997;44(2):111-121." + sp(PL("Accelerated fractionation (AF) compared to conventional fractionation (CF) improves loco-regional control in the radiotherapy of advanced head and neck cancers: results of the EORTC 22851 randomized trial", "Horiot", 1997, pmid=9288839, doi="10.1016/s0167-8140(97)00079-0")) + ".",
        "Locoregional control better by 13% at 5 years (95% CI 3-23%), p=0.02; trend for disease-specific survival (p=0.06).",
        "Late severe functional damage 14% vs 4%; two cases of myelitis after 42 and 48 Gy to the cord.",
        "Conclusion: works, but a less toxic schedule is needed.",
    ], read=ab(9288839), tags=[P3, ABS]),
    E("EORTC 22811, long-term report", "three fractions a day in a split course, with or without misonidazole, vs conventional fractionation", [
        "Randomised, 1981-1984, 523 patients, advanced disease.",
        "Van den Bogaert W, van der Schueren E, Horiot JC, De Vilhena M, et al. Radiother Oncol 1995;35(2):91-99." + sp(PL("The EORTC randomized trial on three fractions per day and misonidazole (trial no. 22811) in advanced head and neck cancer: long-term results and side effects", "Van den Bogaert", 1995, pmid=7569030, doi="10.1016/0167-8140(95)01538-r")) + ".",
        "5-year OS 18%, locoregional control 27% overall; no difference between the three arms.",
    ], read=ab(7569030), tags=[RND, ABS]),
    E("CAIR, Gliwice (Poland)", "7 fractions a week vs 5 a week, same dose; T2-4 N0-1", [
        "Randomised phase III, 1993-1996, 100 patients, 66-72 Gy in 1.8-2 Gy fractions; 5 vs 7 weeks.",
        "Skladowski K, Maciejewski B, Golen M, Tarnawski R, et al. Int J Radiat Oncol Biol Phys 2006;66(3):706-713." + sp(PL("Continuous accelerated 7-days-a-week radiotherapy for head-and-neck cancer: long-term results of phase III clinical trial", "Skladowski", 2006, pmid=17011446, doi="10.1016/j.ijrobp.2006.05.026")) + ".",
        "5-year local control 75% vs 33% (p&lt;0.00004), with better DFS and OS. The control arm did unusually badly, and MARCH treats this trial as an outlier.",
        "Confluent mucositis 94% vs 53%. With 2 Gy fractions 22% had late necrosis; none after the change to 1.8 Gy.",
    ], read=ab(17011446) + [("inclusion dates: 3-year report", "https://pubmed.ncbi.nlm.nih.gov/10799721/")], tags=[P3, ABS]),
    E("CAIR vs concomitant boost, Gliwice (Poland)", "7 fractions a week with treatment at weekends vs 7 fractions in 5 weekdays; T2-4 N0-1", [
        "Randomised phase III, 345 patients, 66.6-72 Gy in 1.8 Gy fractions over 37-40 days.",
        "Skladowski K, Hutnik M, Wygoda A, Golen M, et al. Int J Radiat Oncol Biol Phys 2013;85(3):741-746." + sp(PL("Radiation-free weekend rescued! Continuous accelerated irradiation of 7-days per week is equal to accelerated fractionation with concomitant boost of 7 fractions in 5-days per week: report on phase 3 clinical trial in head-and-neck cancer patients", "Skladowski", 2013, pmid=22836063, doi="10.1016/j.ijrobp.2012.06.037")) + ".",
        "Locoregional control at 5 years 63% (weekend) vs 65% (weekdays), at 10 years 60% vs 60%; OS 40% vs 44% and 25% vs 25%. Grade 3-4 late morbidity 6% in both.",
        "Conclusion: the weekend can stay free if the extra fractions are given as a second fraction on weekdays.",
    ], read=ab(22836063), tags=[P3, ABS]),
    E("TROG 91.01 (Australia, New Zealand)", "59.4 Gy in 33 fractions twice daily over 24 days vs 70 Gy in 35 fractions over 49 days; stage III-IV", [
        "Randomised, 1991-1998, 350 patients.",
        "Poulsen MG, Denham JW, Peters LJ, Lamb DS, et al. Radiother Oncol 2001;60(2):113-122." + sp(PL("A randomised trial of accelerated and conventional radiotherapy for stage III and IV squamous carcinoma of the head and neck: a Trans-Tasman Radiation Oncology Group Study", "Poulsen", 2001, pmid=11439206, doi="10.1016/s0167-8140(01)00347-4")) + ". Median potential follow-up 53 months.",
        "5-year DFS 41% (accelerated) vs 35%, HR 0.87 (95% CI 0.66-1.15); locoregional control 52% vs 47%, HR 0.85 (0.62-1.16).",
        "Confluent mucositis 94% vs 71%. Fewer grade 2+ late soft-tissue effects with acceleration, except in the mucosa.",
    ], read=ab(11439206), tags=[RND, ABS]),
    E("GORTEC 94-02 (France)", "62-64 Gy in 31-32 fractions twice daily over 22-23 days vs 70 Gy in 35 fractions over 49 days; T3-4", [
        "Randomised phase III, 1994-1998, 268 patients, 70% T4.",
        "Bourhis J, Lapeyre M, Tortochaux J, Rives M, et al. J Clin Oncol 2006;24(18):2873-2878." + sp(PL("Phase III randomized trial of very accelerated radiation therapy compared with conventional radiation therapy in squamous cell head and neck cancer: a GORTEC trial", "Bourhis", 2006, pmid=16782926, doi="10.1200/JCO.2006.08.057")) + ".",
        "Locoregional control 24% better at 6 years; DFS and OS not significantly different. Much more acute mucositis (p&lt;0.001), late effects similar.",
    ], read=ab(16782926), tags=[P3, ABS]),
    E("Vienna CHART (Dobrowsky 2000, Austria)", "55.3 Gy in 33 fractions over 17 days, with or without mitomycin C, vs 70 Gy in 35 fractions over 7 weeks", [
        "Randomised, three arms, 1990-1997, 239 patients.",
        "Dobrowsky W, Naude J. Radiother Oncol 2000;57(2):119-124." + sp(PL("Continuous hyperfractionated accelerated radiotherapy with/without mitomycin C in head and neck cancers", "Dobrowsky", 2000, pmid=11054514, doi="10.1016/s0167-8140(00)00233-4")) + ". Median follow-up 48 months.",
        "Locoregional control 31% (conventional), 32% (accelerated) and 48% (accelerated plus mitomycin C), p&lt;0.05; OS 24%, 31% and 41%, p&lt;0.05.",
    ], read=ab(11054514), tags=[RND, ABS]),
    E("Jackson 1997 (Canada)", "66 Gy in 33 fractions twice daily over 22-25 days vs once daily over 45-48 days; stage III-IV", [
        "Randomised; stopped after 82 of 226 planned patients because of excess grade 4 toxicity in the twice-daily arm.",
        "Jackson SM, Weir LM, Hay JH, Tsang VH, et al. Radiother Oncol 1997;43(1):39-46." + sp(PL("A randomised trial of accelerated versus conventional radiotherapy in head and neck cancer", "Jackson", 1997, pmid=9165135, doi="10.1016/s0167-8140(97)01944-0")) + ".",
        "3-year recurrence-free survival 49.1% (twice daily) vs 44.3%, not significant. Shows that 2 Gy twice daily to full dose is not tolerable.",
    ], read=ab(9165135), tags=[RND, ABS]),
    E("CHA-CHA, Gliwice (Poland)", "split course 64 Gy at 1.6 Gy twice daily, 7 days a week, with an 8-day gap, vs 72-74 Gy at 2 Gy", [
        "Randomised phase III, 101 patients enrolled, 76 completed. No difference in OS; more acute injury and worse quality of life with the split course.",
        "Miszczyk L, Maciejewski B, Tukiendorf A, Wozniak G, et al. Br J Radiol 2014;87(1041):20140212." + sp(PL("Split-course accelerated hyperfractionated irradiation (CHA-CHA) as a sole treatment for advanced head and neck cancer patients-final results of a randomized clinical trial", "Miszczyk", 2014, pmid=25027170, doi="10.1259/bjr.20140212")) + ".",
    ], read=ab(25027170), tags=[P3, ABS]),
], intro="Moderate acceleration gives the full dose about a week faster; very accelerated schedules halve the time and lower the dose. In MARCH moderate acceleration improved local control but not OS (see the Meta-analysis section).")

POST = S("after:RT_Alone", "Postoperative (and preoperative) radiotherapy: acceleration does not help on average", [
    E("Matuschek 2018", "accelerated vs conventional postoperative radiotherapy", [
        "Meta-analysis of six randomised trials, 988 patients, published hazard ratios.",
        "Matuschek C, Haussmann J, Bolke E, Gripp S, et al. Radiat Oncol 2018;13(1):195." + sp(PL("Accelerated vs. conventionally fractionated adjuvant radiotherapy in high-risk head and neck cancer: a meta-analysis", "Matuschek", 2018, pmid=30286777, doi="10.1186/s13014-018-1133-8")) + ".",
        "Locoregional control HR 0.74 (95% CI 0.48-1.13), p=0.162; PFS HR 0.89 (0.76-1.04); OS HR 0.88 (0.75-1.04).",
        "More confluent mucositis, no significant difference in late effects.",
    ], read=ab(30286777), tags=[META, ABS]),
    E("OCAT, Tata Memorial (India)", "60 Gy in 30 fractions at 5 a week vs the same with concurrent chemotherapy vs 6 fractions a week; resected advanced oral cavity cancer", [
        "Randomised phase III, three arms, 2005-2013, planned for 900 patients. Primary endpoint: locoregional control at 5 years (10% difference).",
        "Laskar SG, Chaukar D, Deshpande M, Chatterjee A, et al. Eur J Cancer 2023;181:179-187." + sp(PL("Oral cavity adjuvant therapy (OCAT) -a phase III, randomized controlled trial of surgery followed by conventional RT (5 fr/wk) versus concurrent CT-RT versus accelerated RT (6fr/wk) in locally advanced, resectable, squamous cell carcinoma of oral cavity", "Laskar", 2023, pmid=36669426, doi="10.1016/j.ejca.2022.12.016")) + ". Median follow-up 95.9 months.",
        "10-year locoregional control 60.2% (conventional) vs 61.4% (chemoradiotherapy) vs 65.7% (accelerated), p=0.57; OS 39.7% vs 46.6% vs 40.4%, p=0.40.",
        "Subgroup with T3-4, N2-3 and extracapsular extension together: OS HR 0.60 for acceleration and 0.58 for chemoradiotherapy.",
        "Conclusion: no benefit for all high-risk patients; perhaps for those with the combination of risk factors.",
    ], read=ab(36669426) + [("planned number: ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT00193843")], tags=[P3, ABS]),
    E("p-CAIR, Gliwice (Poland)", "63 Gy in 1.8 Gy fractions, 7 vs 5 days a week; high-risk larynx, oral cavity and oropharynx", [
        "Randomised phase III, 2001-2004, 279 patients.",
        "Suwinski R, Bankowska-Wozniak M, Majewski W, Idasiak A, et al. Radiother Oncol 2008;87(2):155-163." + sp(PL("Randomized clinical trial on 7-days-a-week postoperative radiotherapy for high-risk squamous cell head and neck cancer", "Suwinski", 2008, pmid=18342964, doi="10.1016/j.radonc.2008.02.009")) + ".",
        "3-year locoregional control 70% (7 days) vs 64% (5 days), p=0.32. Oral cavity and oropharynx 74% vs 53% (p=0.02); larynx no difference.",
        "Confluent mucositis 60.0% vs 33.3%.",
    ], read=ab(18342964), tags=[P3, ABS]),
    E("Sanguineti 2005 (Italy)", "64 Gy in 5 weeks with a biphasic concomitant boost vs 60 Gy in 6 weeks; high-risk features", [
        "Randomised phase III, 1994-2000, 226 patients. Primary endpoint: locoregional control.",
        "Sanguineti G, Richetti A, Bignardi M, Corvo R, et al. Int J Radiat Oncol Biol Phys 2005;61(3):762-771." + sp(PL("Accelerated versus conventional fractionated postoperative radiotherapy for advanced head and neck cancer: results of a multicenter Phase III study", "Sanguineti", 2005, pmid=15708255, doi="10.1016/j.ijrobp.2004.07.682")) + ". Median follow-up 30.6 months.",
        "2-year locoregional control 78% (accelerated) vs 80%, p=0.52; OS 64% vs 67%, p=0.84. In patients who started late there was a trend for acceleration (HR 0.5, 95% CI 0.2-1.1).",
        "Grade 3+ late toxicity 27% vs 18% (p=0.10).",
    ], read=ab(15708255), tags=[P3, ABS]),
    E("Ang 2001 (USA)", "63 Gy in 5 weeks (concomitant boost) vs 7 weeks in high-risk disease, within a risk-adapted protocol", [
        "213 patients, of whom 151 high-risk patients were randomised (76 vs 75).",
        "Ang KK, Trotti A, Brown BW, Garden AS, et al. Int J Radiat Oncol Biol Phys 2001;51(3):571-578." + sp(PL("Randomized trial addressing risk features and time factors of surgery plus radiotherapy in advanced head-and-neck cancer", "Ang", 2001, pmid=11597795, doi="10.1016/s0360-3016(01)01690-x")) + ".",
        "Trend for better locoregional control and OS in 5 weeks. In the 7-week arm a long interval between surgery and radiotherapy lowered control (p=0.03) and OS (p=0.01); the total time from surgery to the end of radiotherapy also mattered (p=0.005 and 0.03).",
        "No more late toxicity with 5 weeks.",
    ], read=ab(11597795), tags=[P3, ABS]),
    E("Cairo (Awwad 2002, Egypt)", "46.2 Gy in 12 days, three 1.4 Gy fractions a day, vs 60 Gy in 6 weeks", [
        "Randomised, 70 patients after radical surgery.",
        "Awwad HK, Lotayef M, Shouman T, Begg AC, et al. Br J Cancer 2002;86(4):517-523." + sp(PL("Accelerated hyperfractionation (AHF) compared to conventional fractionation (CF) in the postoperative radiotherapy of locally advanced head and neck cancer: influence of proliferation", "Awwad", 2002, pmid=11870530, doi="10.1038/sj.bjc.6600119")) + ".",
        "3-year locoregional control 88% vs 57% (p=0.01); OS 60% vs 46% (p=0.29). More severe early mucositis; fibrosis and oedema tended to be more frequent.",
        "An earlier trial by the same group (56 patients, 42 Gy in 11 days vs 50 Gy in 5 weeks) showed no effect on survival" + sp(PL("Accelerated versus conventional fractionation in the postoperative irradiation of locally advanced head and neck cancer: influence of tumour proliferation", "Awwad", 1992, pmid=1480771, doi="10.1016/0167-8140(92)90245-p")) + ".",
    ], read=ab(11870530, 1480771), tags=[RND, ABS]),
    E("ARTSCAN 2 (Sweden)", "preoperative accelerated radiotherapy, 68 Gy in 4.5 weeks, vs postoperative 60-66 Gy in 6-7 weeks; resectable oral cavity", [
        "Randomised, 250 patients.",
        "Wennerberg J, Gebre-Medhin M, Nilsson P, Brun E, et al. Radiother Oncol 2022;166:26-32." + sp(PL("Results from a prospective, randomised study on (accelerated) preoperative versus (conventional) postoperative radiotherapy in treatment of patients with resectable squamous cell carcinoma of the oral cavity - The ARTSCAN 2 study", "Wennerberg", 2022, pmid=34793864, doi="10.1016/j.radonc.2021.11.008")) + ". Median follow-up 5 years for control, 9 years for OS.",
        "5-year locoregional control 73% (95% CI 65-82) preoperative vs 78% (70-85) postoperative; OS not different. More toxicity preoperatively.",
        "Quality of life was worse in some scales up to 2 years, and the preoperative strategy was less effective and more expensive. Carlwig K, Jarl J, Nilsson P, Rasmusson E, et al. Radiother Oncol 2026;222:111688" + sp(PL("Quality of life and cost-effectiveness of preoperative accelerated versus postoperative conventional radiotherapy for oral cavity cancer: Results from the randomised ARTSCAN 2 trial", "Carlwig", 2026, pmid=42431267, doi="10.1016/j.radonc.2026.111688")) + ".",
    ], read=ab(34793864, 42431267), tags=[RND, ABS]),
], intro="Two more randomised trials are known only through MARCH 2017: POPART (148 patients, 66 Gy in 5 vs 7 weeks) and the postoperative CHARTWEL trial (114 patients, 51-54 Gy in 2.4 weeks vs 60-64 Gy in 6-6.5 weeks; unpublished). "
         "Postoperative chemoradiotherapy: see " + wiki("Head_&_Neck/Post-op", "Post-op") + ".")

# ---------------------------------------------------------------- with chemotherapy
CRTAFX = S("after:AFX_RT_Alone_vs_Concurrent_Chemo-AFX_RT", "Fractionation and dose with concurrent chemotherapy: updates and trials missing below", [
    E("RTOG 01-29, final report (2014)", "72 Gy in 42 fractions over 6 weeks (concomitant boost) + 2 cycles of cisplatin vs 70 Gy in 35 fractions over 7 weeks + 3 cycles", [
        "Randomised phase III, 721 patients analysed (360 vs 361), stage III-IV; cisplatin 100 mg/m2 every 3 weeks.",
        "Nguyen-Tan PF, Zhang Q, Ang KK, Weber RS, et al. J Clin Oncol 2014;32(34):3858-3866." + sp(PL("Randomized phase III trial to test accelerated versus standard fractionation in combination with concurrent cisplatin for head and neck carcinomas in the Radiation Therapy Oncology Group 0129 trial: long-term report of efficacy and toxicity", "Nguyen-Tan", 2014, pmid=25366680, doi="10.1200/JCO.2014.55.3925")) + ". Median follow-up of survivors 7.9 years.",
        "8-year OS 48% in both arms, HR 0.96 (95% CI 0.79-1.18); PFS HR 1.02 (0.84-1.24); locoregional failure HR 1.08 (0.84-1.38); distant metastases HR 0.83 (0.56-1.24).",
        "Oropharynx: 8-year OS 70.9% if p16-positive vs 30.2% if p16-negative. No difference in grade 3-5 acute or late toxicity between the arms.",
        "Conclusion: acceleration adds nothing when cisplatin is given (with one cycle fewer).",
    ], read=ab(25366680), tags=[P3, ABS]),
    E("GORTEC 2004-01 (France)", "75 Gy in 35 fractions with IMRT vs 70 Gy in 35 fractions with 3D radiotherapy, both with 3 cycles of cisplatin", [
        "Randomised phase III, 188 patients, 85% oropharynx. Primary endpoint: locoregional progression.",
        "Tao Y, Auperin A, Blanchard P, Alfonsi M, et al. Radiother Oncol 2020;150:18-25." + sp(PL("Concurrent cisplatin and dose escalation with intensity-modulated radiotherapy (IMRT) versus conventional radiotherapy for locally advanced head and neck squamous cell carcinomas (HNSCC): GORTEC 2004-01 randomized phase III trial", "Tao", 2020, pmid=32417348, doi="10.1016/j.radonc.2020.05.021")) + ". Median follow-up 60.5 months.",
        "Locoregional progression adjusted HR 1.13 (95% CI 0.64-1.98); OS HR 1.19 (0.78-1.81). Grade 2+ xerostomia at 3 years 11% with IMRT vs 45%.",
    ], read=ab(32417348), tags=[P3, ABS]),
    E("ART DECO (UK)", "67.2 Gy in 28 fractions vs 65 Gy in 30 fractions, IMRT, with two cycles of cisplatin in suitable patients; larynx and hypopharynx", [
        "Randomised phase III, 2011-2015, 276 patients (138 vs 138); closed at a planned futility analysis.",
        "Nutting CM, Griffin CL, Sanghera P, Foran B, et al. Eur J Cancer 2021;153:242-256." + sp(PL("Dose-escalated intensity-modulated radiotherapy in patients with locally advanced laryngeal and hypopharyngeal cancers: ART DECO, a phase III randomised controlled trial", "Nutting", 2021, pmid=34256319, doi="10.1016/j.ejca.2021.05.021")) + ". Median follow-up 47.9 months.",
        "Locoregional failure 30.4% (escalated) vs 27.5%; adjusted subhazard ratio 1.16 (95% CI 0.74-1.83). More grade 2 pharyngeal mucositis (42% vs 32%).",
    ], read=ab(34256319), tags=[P3, ABS]),
    E("ARTSCAN III, dose question (Sweden)", "73.1 vs 68.0 Gy to the primary tumour, second randomisation in T3-4, with cisplatin or cetuximab", [
        "Randomised phase III, closed early; 291 patients in the whole trial.",
        "Gebre-Medhin M, Adrian G, Engstrom P, Cange HH, et al. Int J Radiat Oncol Biol Phys 2025;123(3):681-690." + sp(PL("Chemoradiation therapy With Cisplatin Versus Cetuximab in Patients With Locoregionally Advanced Head and Neck Squamous Cell Cancer-Mature Results of the ARTSCAN III Trial", "Gebre-Medhin", 2025, pmid=40543675, doi="10.1016/j.ijrobp.2025.05.086")) + ".",
        "No significant gain in local control: adjusted HR 0.63 (95% CI 0.30-1.34), p=0.23. The drug comparison (cisplatin better) is on " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent chemo-RT") + ".",
    ], read=ab(40543675), tags=[P3, ABS]),
    E("Haussmann 2019", "hyperfractionated radiotherapy with vs without concurrent chemotherapy", [
        "Meta-analysis of six randomised trials, 1280 patients.",
        "Haussmann J, Tamaskovics B, Bolke E, Djiepmo-Njanang FJ, et al. Strahlenther Onkol 2019;195(12):1041-1049." + sp(PL("Addition of chemotherapy to hyperfractionated radiotherapy in advanced head and neck cancer-a meta-analysis", "Haussmann", 2019, pmid=31586229, doi="10.1007/s00066-019-01511-z")) + ".",
        "OS HR 0.77 (95% CI 0.66-0.89), PFS HR 0.74 (0.63-0.87), cancer-specific survival HR 0.72 (0.60-0.88), all in favour of chemotherapy; no significant increase in grade 3+ mucositis, dysphagia or late effects.",
    ], read=ab(31586229), tags=[META, ABS]),
    E("ARO 95-06, long-term report (Germany)", "70.6 Gy hyperfractionated accelerated + 5-FU/mitomycin C vs 77.6 Gy hyperfractionated accelerated alone", [
        "Randomised phase III, 384 patients, 94% stage IV; oropharynx 59.4%.",
        "Budach V, Stromberger C, Poettgen C, Baumann M, et al. Int J Radiat Oncol Biol Phys 2015;91(5):916-924" + sp(PL("Hyperfractionated accelerated radiation therapy (HART) of 70.6 Gy with concurrent 5-FU/Mitomycin C is superior to HART of 77.6 Gy alone in locally advanced head and neck cancer: long-term results of the ARO 95-06 randomized phase III trial", "Budach", 2015, pmid=25670541, doi="10.1016/j.ijrobp.2014.12.034")) + "; first report: J Clin Oncol 2005;23(6):1125-1135" + sp(PL("Hyperfractionated accelerated chemoradiation with concurrent fluorouracil-mitomycin is more effective than dose-escalated hyperfractionated accelerated radiation therapy alone in locally advanced head and neck cancer: final results of the radiotherapy cooperative clinical trials group of the German Cancer Society 95-06 Prospective Randomized Trial", "Budach", 2005, pmid=15718308, doi="10.1200/JCO.2005.07.010")) + ". Median follow-up 8.7 years.",
        "Locoregional control at 5 years 49.9% (with chemotherapy) vs 37.4%, at 10 years 38.0% vs 26.0% (p=0.002). OS at 5 years 28.6% vs 23.7% (p=0.023), at 10 years 10% vs 9% (p=0.049).",
        "Late reactions similar. 7 Gy more did not replace chemotherapy.",
    ], read=ab(25670541, 15718308), tags=[P3, ABS]),
    E("SAKK 10/94, 10-year report (Switzerland)", "74.4 Gy at 1.2 Gy twice daily with vs without two cycles of cisplatin (update of the Swiss trial below)", [
        "Randomised phase III, 224 patients. Hazard ratios are for radiotherapy alone against the combination.",
        "Ghadjar P, Simcock M, Studer G, Allal AS, et al. Int J Radiat Oncol Biol Phys 2012;82(2):524-531." + sp(PL("Concomitant cisplatin and hyperfractionated radiotherapy in locally advanced head and neck cancer: 10-year follow-up of a randomized phase III trial (SAKK 10/94)", "Ghadjar", 2012, pmid=21300466, doi="10.1016/j.ijrobp.2010.11.067")) + ". Median follow-up 9.5 years.",
        "Better with cisplatin: locoregional failure-free survival HR 1.5 (95% CI 1.1-2.1), distant metastasis-free survival HR 1.6 (1.1-2.5), cancer-specific survival HR 1.6 (1.0-2.5). OS not significant: HR 1.3 (0.9-1.8). No more major late toxicity.",
    ], read=ab(21300466), tags=[P3, ABS]),
    E("German multicentre trial, update (Semrau 2006)", "69.9 Gy in 38 days with concomitant boost, with vs without carboplatin-5-FU (update of the 2001 report below)", [
        "Randomised; stage III-IV oropharynx and hypopharynx; median follow-up 57 months.",
        "Semrau R, Mueller RP, Stuetzer H, Staar S, et al. Int J Radiat Oncol Biol Phys 2006;64(5):1308-1316." + sp(PL("Efficacy of intensified hyperfractionated and accelerated radiotherapy and concurrent chemotherapy with carboplatin and 5-fluorouracil: updated results of a randomized multicentric trial in advanced head-and-neck cancer", "Semrau", 2006, pmid=16464538, doi="10.1016/j.ijrobp.2005.10.039")) + ".",
        "Median OS 23 months (with chemotherapy) vs 16 months, p=0.016, so the difference that was not significant in 2001 became so. No benefit in hypopharyngeal cancer.",
    ], read=ab(16464538), tags=[RND, ABS]),
    E("DAHANCA 28 (Denmark)", "76 Gy in 56 fractions, 10 a week, with weekly cisplatin 40 mg/m2 and nimorazole; p16-negative locally advanced", [
        "Phase I-II, 2013-2017, 50 patients.",
        "Sakso M, Jensen K, Andersen M, Hansen CR, et al. Radiother Oncol 2020;148:65-72." + sp(PL("DAHANCA 28: A phase I/II feasibility study of hyperfractionated, accelerated radiotherapy with concomitant cisplatin and nimorazole (HART-CN) for patients with locally advanced, HPV/p16-negative squamous cell carcinoma of the oropharynx, hypopharynx, larynx and oral cavity", "Sakso", 2020, pmid=32335364, doi="10.1016/j.radonc.2020.03.025")) + ". Median observation 44 months.",
        "3-year locoregional failure 21%, OS 74%. Feeding tube 78%; late severe morbidity in 7 of 29 disease-free patients with 3 years of follow-up.",
    ], read=ab(32335364), tags=["Phase I-II", ABS]),
    E("Szturz 2018", "cisplatin every 3-4 weeks (2 x 100 mg/m2) vs weekly low dose, both with altered fractionation", [
        "Meta-analysis across 12 prospective studies, 1373 patients (indirect comparison between studies).",
        "Szturz P, Wouters K, Kiyota N, Tahara M, et al. Oral Oncol 2018;76:52-60." + sp(PL("Altered fractionation radiotherapy combined with concurrent low-dose or high-dose cisplatin in head and neck cancer: A systematic review of literature and meta-analysis", "Szturz", 2018, pmid=29290286, doi="10.1016/j.oraloncology.2017.11.025")) + ".",
        "OS better with the high-dose schedule (p=0.0185); severe mucositis 40% vs 75%, toxic deaths 1% vs 4%, severe late fibrosis 2% vs 21%.",
    ], read=ab(29290286), tags=[META, ABS]),
], intro="RTOG 05-22 (cetuximab added to accelerated chemoradiotherapy) and other drug questions: see " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent chemo-RT") + ".")

# ---------------------------------------------------------------- AFX alone vs CRT
AFXvCRT = S("after:Accelerated_ChemoRT_vs._Conventional_ChemoRT_vs._Very_Accelerated_RT", "Altered fractionation alone vs chemoradiotherapy: other randomised trials", [
    E("Gupta 2016", "conventional chemoradiotherapy vs altered fractionation alone", [
        "Meta-analysis of five randomised trials, 1117 patients, 627 deaths, published data.",
        "Gupta T, Kannan S, Ghosh-Laskar S, Agarwal JP. Clin Oncol (R Coll Radiol) 2016;28(1):50-61." + sp(PL("Systematic Review and Meta-analysis of Conventionally Fractionated Concurrent Chemoradiotherapy versus Altered Fractionation Radiotherapy Alone in the Definitive Management of Locoregionally Advanced Head and Neck Squamous Cell Carcinoma", "Gupta", 2016, pmid=26454839, doi="10.1016/j.clon.2015.09.002")) + ".",
        "Death HR 0.73 (95% CI 0.62-0.86), DFS HR 0.79 (0.68-0.92), locoregional control HR 0.71 (0.59-0.84), all for chemoradiotherapy. More late xerostomia with chemoradiotherapy; severe mucositis and dermatitis similar.",
        "An earlier indirect comparison by the same group suggested that hyperfractionation, unlike acceleration, may equal chemoradiotherapy: death HR 1.01 (0.89-1.15). Head Neck 2015;37(5):670-676" + sp(PL("Concomitant chemoradiotherapy versus altered fractionation radiotherapy in the radiotherapeutic management of locoregionally advanced head and neck squamous cell carcinoma: An adjusted indirect comparison meta-analysis", "Gupta", 2015, pmid=24596112, doi="10.1002/hed.23661")) + ".",
    ], read=ab(26454839, 24596112), tags=[META, ABS]),
    E("TMH 1114 (Ghosh-Laskar 2016, India)", "5 fractions a week alone vs the same with weekly cisplatin 30 mg/m2 vs 6 fractions a week alone; 66-70 Gy", [
        "Randomised phase III, three arms; 186 of 750 planned patients.",
        "Ghosh-Laskar S, Kalyani N, Gupta T, Budrukkar A, et al. Head Neck 2016;38(2):202-207." + sp(PL("Conventional radiotherapy versus concurrent chemoradiotherapy versus accelerated radiotherapy in locoregionally advanced carcinoma of head and neck: Results of a prospective randomized trial", "Ghosh-Laskar", 2016, pmid=25224814, doi="10.1002/hed.23865")) + ". Mean follow-up 54 months.",
        "Locoregional control best with chemoradiotherapy (49%; p=0.049); least severe mucositis and late toxicity with conventional radiotherapy alone.",
    ], read=ab(25224814), tags=[P3, ABS]),
    E("ORO 93-01 (Italy)", "66-70 Gy conventional vs split-course accelerated hyperfractionation (64-67.2 Gy) vs conventional + carboplatin-5-FU; stage III-IV oropharynx", [
        "Randomised phase III, 1993-1998, 192 patients.",
        "Fallai C, Bolner A, Signor M, Gava A, et al. Tumori 2006;92(1):41-54" + sp(PL("Long-term results of conventional radiotherapy versus accelerated hyperfractionated radiotherapy versus concomitant radiotherapy and chemotherapy in locoregionally advanced carcinoma of the oropharynx", "Fallai", 2006, pmid=16683383, doi="10.1177/030089160609200108")) + "; first report: Olmi P, et al. Int J Radiat Oncol Biol Phys 2003;55(1):78-92" + sp(PL("Locoregionally advanced carcinoma of the oropharynx: conventional radiotherapy vs. accelerated hyperfractionated radiotherapy vs. concomitant radiotherapy and chemotherapy--a multicenter randomized trial", "Olmi", 2003, pmid=12504039, doi="10.1016/s0360-3016(02)03792-6")) + ".",
        "5-year locoregional control 21%, 18% and 48%; chemoradiotherapy against the other two together p=0.02. 5-year OS 21%, 21% and 40% (p=0.39).",
        "The split course gained nothing over conventional radiotherapy.",
    ], read=ab(16683383, 12504039), tags=[P3, ABS]),
    E("Chitapanarux 2013 (Thailand)", "66 Gy in 6.5 weeks + three cycles of carboplatin-5-FU vs 70 Gy in 6 weeks with concomitant boost", [
        "Randomised phase III, 2003-2007, 85 patients (48 vs 37).",
        "Chitapanarux I, Tharavichitkul E, Kamnerdsupaphon P, Pukanhapan N, et al. J Radiat Res 2013;54(6):1110-1117." + sp(PL("Randomized phase III trial of concurrent chemoradiotherapy vs accelerated hyperfractionation radiotherapy in locally advanced head and neck cancer", "Chitapanarux", 2013, pmid=23740894, doi="10.1093/jrr/rrt054")) + ". Median follow-up 43 months.",
        "5-year locoregional control 69.6% (chemoradiotherapy) vs 55.0% (p=0.184); OS 76.1% vs 63.5% (p=0.05). Grade 3-4 mucositis 41.7% vs 67.6%.",
    ], read=ab(23740894), tags=[P3, ABS]),
    E("GORTEC 96-01 (France)", "64 Gy in 5 weeks + cisplatin-5-FU vs very accelerated 64 Gy in 3 weeks alone; unresectable, massive nodes", [
        "Randomised, 109 patients (53 vs 56), T4 in 70%, mean nodal size over 7 cm.",
        "Bourhis J, Lapeyre M, Tortochaux J, Lusinchi A, et al. Radiother Oncol 2011;100(1):56-61." + sp(PL("Accelerated radiotherapy and concomitant high dose chemotherapy in non resectable stage IV locally advanced HNSCC: results of a GORTEC randomized trial", "Bourhis", 2011, pmid=21831465, doi="10.1016/j.radonc.2011.07.006")) + ".",
        "Fewer locoregional or distant failures with chemotherapy (p=0.005), but no OS difference (p=0.70), partly because of early treatment-related deaths.",
        "Pooled N3 patients of GORTEC 96-01 and 99-02 (179 patients): 5-year OS only 13.8%; chemoradiotherapy vs very accelerated radiotherapy HR 0.93 (p=0.68). Tao Y, et al. Oral Oncol 2017;71:61-66" + sp(PL("Very accelerated radiotherapy or concurrent chemoradiotherapy for N3 head and neck squamous cell carcinoma: Pooled analysis of two GORTEC randomized trials", "Tao", 2017, pmid=28688693, doi="10.1016/j.oraloncology.2017.06.002")) + ".",
    ], read=ab(21831465, 28688693), tags=[RND, ABS]),
    E("Genoa (Corvo 2001, Italy)", "alternating chemoradiotherapy (4 x cisplatin-5-FU, 60 Gy) vs 75 Gy in 40 fractions over 6 weeks", [
        "Randomised phase III, 136 patients.",
        "Corvo R, Benasso M, Sanguineti G, Lionetto R, et al. Cancer 2001;92(11):2856-2867." + sp(PL("Alternating chemoradiotherapy versus partly accelerated radiotherapy in locally advanced squamous cell carcinoma of the head and neck: results from a phase III randomized trial", "Corvo", 2001, pmid=11753959)) + ". Median follow-up 60 months.",
        "3-year OS 37% (alternating) vs 29%, locoregional control 32% vs 27%; not significant. More severe acute and late mucosal and skin reactions with 75 Gy.",
    ], read=ab(11753959), tags=[P3, ABS]),
    E("Small Indian trials", "acceleration alone or combined, vs chemoradiotherapy", [
        "Gupta 2015: 133 patients, 66 Gy at 6 fractions a week vs 66 Gy at 5 a week + cisplatin 30 mg/m2 weekly; disease-free at a median of 12 months 62.1% vs 70.1% (p=0.402), less acute toxicity without cisplatin. J Cancer Res Ther 2015;11(4):723-729" + sp(PL("Prospective randomized trial to compare accelerated (six fractions a week) radiotherapy against concurrent chemoradiotherapy (using conventional fractionation) in locally advanced head and neck cancers", "Gupta", 2015, pmid=26881508, doi="10.4103/0973-1482.147729")) + ".",
        "Gupta 2020: 90 patients, concomitant boost alone, boost + cisplatin, or conventional + cisplatin; locoregional control 36%, 57% and 40% at a median of 8.2 months. J Cancer Res Ther 2020;16(3):478-484" + sp(PL("A comparative study of concomitant boost radiation versus concomitant boost with concurrent chemoradiation versus standard fractionation chemoradiation in locally advanced head-and-neck cancer", "Gupta", 2020, pmid=32719254, doi="10.4103/jcrt.JCRT_475_18")) + ".",
        "Tallari 2017: 100 patients, after induction chemotherapy, 70.4 Gy in 64 fractions vs 66-70 Gy in 33-35 fractions, both with cisplatin; complete response 76.6% vs 64.6%. J Cancer Res Ther 2017;13(2):224-229" + sp(PL("Five versus ten fractions per week radiotherapy in locally advanced head and neck cancer", "Tallari", 2017, pmid=28643738, doi="10.4103/0973-1482.199785")) + ".",
    ], read=ab(26881508, 32719254, 28643738), tags=[RND, ABS]),
])

# ---------------------------------------------------------------- meta-analyses
MARCH_T = HTML("after:Meta-analysis",
    "<h4>MARCH 2017 in figures: altered vs conventional fractionation, 33 trials, 11,423 patients</h4>"
    + T("Hazard ratio (95% CI) and absolute difference at 5 years, by type of altered fractionation (individual patient data; patients of a shared control arm are counted more than once). For failure and mortality a minus sign means fewer events with altered fractionation",
        ["Endpoint", "Hyperfractionated (1733 patients)", "Moderately accelerated (8159)", "Very accelerated (2089)", "All"], [
        ["Overall survival", "0.83 (0.74-0.92); +8.1%", "0.96 (0.91-1.01); +2.2%", "0.95 (0.86-1.06); +1.8%", "0.94 (0.90-0.98); +3.1%"],
        ["Progression-free survival", "0.82 (0.74-0.91); +6.8%", "0.91 (0.87-0.96); +3.3%", "0.91 (0.83-1.01); +1.6%", "0.90 (0.86-0.94); +3.7%"],
        ["Local failure", "0.80 (0.66-0.98); -6.2%", "0.76 (0.69-0.84); -6.0%", "0.88 (0.70-1.10); -2.3%", "0.79 (0.72-0.85); -5.7%"],
        ["Regional failure", "0.76 (0.61-0.96); -4.1%", "0.92 (0.82-1.04); -0.8%", "0.89 (0.72-1.11); not available", "0.89 (0.81-0.98); -1.4%"],
        ["Distant failure", "0.96 (0.72-1.29); +0.4%", "0.96 (0.84-1.10); -0.7%", "0.95 (0.76-1.19); -1.5%", "0.96 (0.86-1.07); -0.8%"],
        ["Cancer mortality", "0.81 (0.72-0.92); -7.7%", "0.92 (0.86-0.98); -2.9%", "0.94 (0.84-1.06); -2.0%", "0.91 (0.86-0.96); -3.5%"],
    ])
    + "<ul><li>Median follow-up 7.9 years. The type of fractionation changed the effect on OS (interaction p=0.051), not on PFS (p=0.17).</li>"
      "<li>The gain is early: death HR 0.92 (0.87-0.96) in the first 5 years, 1.04 (0.93-1.15) afterwards (interaction p=0.034).</li>"
      "<li>Node-positive patients (5592, unplanned): regional control HR 0.88 (0.79-0.98), significant for hyperfractionation.</li>"
      "<li>The effect on PFS became smaller with age (p=0.016 for trend). No interaction with performance status, sex, site or stage. No significant difference between postoperative and definitive trials (p=0.45), nor between trials with and without concurrent chemotherapy in both arms (p=0.39).</li>"
      "<li>Acute grade 3-4 mucositis OR 2.02 (1.81-2.26), 38.9% vs 27.3%; feeding tube during treatment OR 1.75 (1.49-2.05). Late xerostomia, bone, mucosal and neck toxicity: no significant difference.</li>"
      "<li>Second comparison (5 trials, 986 patients), altered fractionation alone vs conventional chemoradiotherapy: OS HR 1.22 (1.05-1.42), worse without chemotherapy. More than half of these patients came from one trial of very accelerated radiotherapy; only one small trial used hyperfractionation.</li>"
      "<li>Trials of hypofractionation were excluded, apart from two early laryngeal trials at 2.25 Gy per fraction (Osaka, KROG 0201).</li></ul>"
      '<p class="src">Lacas B, Bourhis J, Overgaard J, Zhang Q, et al. Lancet Oncol 2017;18(9):1221-1237 (erratum 2018;19(4):e184, text not read). ' + PL("Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis", "Lacas", 2017, pmid=28757375, doi="10.1016/S1470-2045(17)30458-8")
    + ". Read at: " + a(PMC + "PMC5737765/", "full text (PMC)") + "</p>")

METAS = S("after:Meta-analysis", "Network meta-analysis and related analyses", [
    E("Petit 2021 (MACH-NC and MARCH network)", "16 treatment modalities ranked, with locoregional treatment alone as reference", [
        "Individual patient data network meta-analysis: 115 randomised trials, 28,978 patients enrolled 1980-2012; median follow-up 6.6 years. Primary endpoint: OS.",
        "Petit C, Lacas B, Pignon JP, Le QT, et al. Lancet Oncol 2021;22(5):727-736." + sp(PL("Chemotherapy and radiotherapy in locally advanced head and neck cancer: an individual patient data network meta-analysis", "Petit", 2021, pmid=33862002, doi="10.1016/S1470-2045(21)00076-0")) + ".",
        "Hyperfractionated radiotherapy with concurrent chemotherapy ranked first for OS (P score 97%); HR 0.63 (95% CI 0.51-0.77) against locoregional treatment alone.",
        "Against platinum-based chemoradiotherapy: HR 0.82 (0.66-1.01), so the advantage is not proven.",
        "Accelerated radiotherapy with chemotherapy: P score 82%; platinum-based chemoradiotherapy: 78%.",
        "Conclusion: intensifying chemoradiotherapy by hyperfractionation, or by TPF induction, could improve outcome.",
    ], read=ab(33862002), tags=[NMA, IPD, ABS]),
    E("Zakeri 2020 (MARCH and MACH-NC)", "who gains from intensification: cancer risk relative to competing risks (omega score)", [
        "22,339 patients in 81 randomised trials.",
        "Zakeri K, Rotolo F, Lacas B, Vitzthum LK, et al. Cancer 2020;126(24):5263-5273." + sp(PL("Predictive classifier for intensive treatment of head and neck cancer", "Zakeri", 2020, pmid=33017867, doi="10.1002/cncr.33212")) + ".",
        "Effect of altered fractionation on OS: HR 0.92 (95% CI 0.85-0.99) with a high score, 0.91 (0.84-0.98) medium, 0.97 (0.90-1.05) low; interaction p=0.086. For chemotherapy the interaction was significant (p=0.011).",
        "High score: younger, fitter, oral cavity, high T and N category, p16-negative or unknown.",
    ], read=ab(33017867), tags=[IPD, ABS]),
    E("MARCH, first version (2006) and Cochrane review (2010)", "15 trials, 6515 patients", [
        "Bourhis J, Overgaard J, Audry H, Ang KK, et al. Lancet 2006;368(9538):843-854" + sp(PL("Hyperfractionated or accelerated radiotherapy in head and neck cancer: a meta-analysis", "Bourhis", 2006, pmid=16950362, doi="10.1016/S0140-6736(06)69121-6")) + ". Baujat B, Bourhis J, Blanchard P, Overgaard J, et al. Cochrane Database Syst Rev 2010;2010(12):CD002026" + sp(PL("Hyperfractionated or accelerated radiotherapy for head and neck cancer", "Baujat", 2010, pmid=21154350, doi="10.1002/14651858.CD002026.pub2")) + ".",
        "OS HR 0.92 (95% CI 0.86-0.97), 3.4% at 5 years; 8% with hyperfractionation, 2% with acceleration at full dose. Locoregional control +6.4%.",
        "Death by age: HR 0.78 (0.65-0.94) under 50, 0.95 (0.83-1.09) at 51-60, 0.92 (0.81-1.06) at 61-70 and 1.08 (0.89-1.30) over 70 (trend p=0.007).",
    ], read=ab(16950362, 21154350), tags=[META, IPD, ABS]),
    E("Yamoah 2015", "radiotherapy intensification in solid tumours", [
        "Systematic review of randomised trials. In head and neck cancer, dose escalation or altered fractionation may improve local control and OS, but mostly in trials without concurrent chemotherapy.",
        "Yamoah K, Showalter TN, Ohri N. Int J Radiat Oncol Biol Phys 2015;93(4):737-745." + sp(PL("Radiation Therapy Intensification for Solid Tumors: A Systematic Review of Randomized Trials", "Yamoah", 2015, pmid=26530740, doi="10.1016/j.ijrobp.2015.07.2284")) + ".",
    ], read=ab(26530740), tags=[META, ABS]),
], intro="Early glottic cancer: a separate meta-analysis (1762 patients) found better local control with altered fractionation (" + PL("Altered-fractionation radiotherapy improves local control in early-stage glottic carcinoma: A systematic review and meta-analysis of 1762 patients", "Sapienza", 2019, pmid=31109700) + "); see " + wiki("Head_&_Neck/Larynx/Glottis", "Larynx, glottis") + ".")

# =========================================================== HYPOXIA
G_HX = G("top", "Hypoxic modification and anaemia: guidelines", [
    ("Hypoxic radiosensitiser with radiotherapy alone (EHNS-ESMO-ESTRO 2020):",
     "Improves locoregional control and disease-free survival compared with radiotherapy alone. It could in principle also be added to chemoradiotherapy, but the meta-analysis covers only patients treated with radiotherapy alone."
     + refs(GR("Overgaard 2011 (meta-analysis)", "Hypoxic modification of radiotherapy in squamous cell carcinoma of the head and neck--a systematic review and meta-analysis", "Overgaard", 2011, pmid=21511351)), "[I, A]"),
    ("Nimorazole (DAHANCA 2025, Denmark):",
     "Recommended with curative primary radiotherapy of squamous cell carcinoma of the larynx (not stage I glottic), pharynx, oral cavity and sinonasal region: about 1.2 g/m2 by mouth 90 minutes before each fraction, 1 g before a second daily fraction."
     + refs(GR("Overgaard 1998 (DAHANCA 5)", "A randomized double-blind phase III study of nimorazole as a hypoxic radiosensitizer of primary radiotherapy in supraglottic larynx and pharynx carcinoma. Results of the Danish Head and Neck Cancer Study (DAHANCA) Protocol 5-85", "Overgaard", 1998, pmid=9510041),
            GR("Gregoire 2026 (EORTC 1219/DAHANCA 29)", "An international placebo-controlled randomized multicenter trial of nimorazole with accelerated chemo-radiotherapy for locally advanced HPV-negative squamous cell carcinoma of the head and neck (HNSCC)", "Gregoire", 2026, pmid=41138857)), "Grade A"),
    ("When nimorazole can be left out (DAHANCA 2025):",
     "When the biopsy is 'less hypoxic' on the 15-gene profile."
     + refs(GR("Toustrup 2012 (15-gene classifier in DAHANCA 5)", "Gene expression classifier predicts for hypoxic modification of radiotherapy with nimorazole in squamous cell carcinomas of the head and neck", "Toustrup", 2012, pmid=21996521)), "Grade A, preliminary data"),
    ("Erythropoiesis-stimulating agents (ASCO/ASH 2019):",
     "May be offered for chemotherapy-associated anaemia (haemoglobin below 10 g/dL) only when treatment is not curative in intent; not for most patients whose anaemia is not caused by chemotherapy."
     + refs(GR("Bohlius 2009 (Lancet meta-analysis)", "Recombinant human erythropoiesis-stimulating agents and mortality in patients with cancer: a meta-analysis of randomised trials", "Bohlius", 2009, pmid=19410717),
            GR("Overgaard 2018 (DAHANCA 10)", "DAHANCA 10 - Effect of darbepoetin alfa and radiotherapy in the treatment of squamous cell carcinoma of the head and neck. A multicenter, open-label, randomized, phase 3 trial by the Danish head and neck cancer group", "Overgaard", 2018, pmid=29523409)), "grade not in the abstract"),
], "Machiels JP, et al. Ann Oncol 2020;31(11):1462-1475 (" + PL("Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Machiels", 2020, pmid=33239190, doi="10.1016/j.annonc.2020.07.011")
   + "). DAHANCA. Nimorazole guideline, version 3.0, content approved 22 January 2025. Bohlius J, et al. J Clin Oncol 2019;37(15):1336-1351 (" + PL("Management of Cancer-Associated Anemia With Erythropoiesis-Stimulating Agents: ASCO/ASH Clinical Practice Guideline Update", "Bohlius", 2019, pmid=30969847, doi="10.1200/JCO.18.02142")
   + "). Supporting papers chosen by the NeoRO editors. Read at: " + a(ESMO, "EHNS-ESMO-ESTRO full text") + "; " + a(DHNI, "DAHANCA guideline (PDF)") + "; " + a("https://pubmed.ncbi.nlm.nih.gov/30969847/", "ASCO/ASH abstract"))

HX_META = S("after:Overview", "Hypoxic modification overall: meta-analysis", [
    E("Overgaard 2011", "any hypoxic modification vs radiotherapy alone, curative primary radiotherapy", [
        "Meta-analysis of 32 randomised trials, 4805 patients: normobaric oxygen or carbogen (5 trials), hyperbaric oxygen (9), radiosensitisers (17), hyperbaric oxygen plus sensitiser (1). Published and unpublished data.",
        "Overgaard J. Radiother Oncol 2011;100(1):22-32." + sp(PL("Hypoxic modification of radiotherapy in squamous cell carcinoma of the head and neck--a systematic review and meta-analysis", "Overgaard", 2011, pmid=21511351, doi="10.1016/j.radonc.2011.03.004")) + ".",
        "Locoregional failure OR 0.71 (95% CI 0.63-0.80), disease-specific death OR 0.73 (0.64-0.82), death OR 0.87 (0.77-0.98), p=0.03.",
        "Distant metastases OR 0.87 (0.69-1.09); late radiation complications OR 1.00 (0.82-1.23). The effect did not depend on the type of modification and held in trials with conventional fractionation.",
        "All patients had radiotherapy without chemotherapy. The randomised trials published since (NIMRAD, EORTC 1219, IAEA-HypoX, ARCON) are below; no updated pooled analysis was found.",
    ], read=ab(21511351), tags=[META, ABS]),
], intro="The overview below says that sensitisers and carbogen gave no benefit. That holds for the single trials of misonidazole, etanidazole and carbogen, but not for nimorazole or for the trials taken together.")

HX_IMG = S("after:Overview", "Hypoxia imaging, gene signatures, smoking: selecting patients", [
    E("Zschaeck 2020", "FMISO or FAZA PET before (chemo)radiotherapy and outcome", [
        "Individual patient data meta-analysis of four prospective imaging trials, 153 patients (102 FMISO, 51 FAZA).",
        "Zschaeck S, Lock S, Hofheinz F, Zips D, et al. Radiother Oncol 2020;149:189-196." + sp(PL("Individual patient data meta-analysis of FMISO and FAZA hypoxia PET scans from head and neck cancer patients undergoing definitive radio-chemotherapy", "Zschaeck", 2020, pmid=32417350, doi="10.1016/j.radonc.2020.05.022")) + ".",
        "Maximum tumour-to-muscle ratio over 2.0, or a hypoxic volume over 1.5 mL at a ratio of 1.6, predicted worse locoregional control (p=0.001) and OS (p&lt;0.001), whichever tracer and p16 status.",
    ], read=ab(32417350), tags=[META, IPD, ABS]),
    E("Tubingen (Welz 2022, Germany)", "77 vs 70 Gy in 35 fractions to the hypoxic volume on dynamic FMISO PET, with chemotherapy", [
        "Randomised phase II, 2009-2017, closed early for slow accrual; 53 patients, of whom 39 (74%) had hypoxic tumours and were randomised.",
        "Welz S, Paulsen F, Pfannenberg C, Reimold M, et al. Radiother Oncol 2022;171:30-36." + sp(PL("Dose escalation to hypoxic subvolumes in head and neck cancer: A randomized phase II study using dynamic [18F]FMISO PET/CT", "Welz", 2022, pmid=35395276, doi="10.1016/j.radonc.2022.03.021")) + ".",
        "5-year local control 100% in non-hypoxic and 74% in hypoxic tumours (p=0.039). Escalated vs standard: controlled in 16 of 19 vs 10 of 17, a difference of 25% (p=0.150). No relevant difference in toxicity.",
    ], read=ab(35395276), tags=[RP2, ABS]),
    E("ESCALOX pre-study (Germany)", "dose escalation of the gross tumour (planned up to 80.5 Gy) with cisplatin, FMISO PET substudy", [
        "Planned as a phase III trial of 270 patients. Only a toxicity pre-study with escalation to 77.0 Gy opened: 6 patients, 2016-2017.",
        "Stopped on the advice of the data monitoring committee: 4 of 6 patients developed extended local mucositis with ulceration in the tumour bed. Protocol: Pigorsch SU, et al. Radiat Oncol 2017;12:45" + sp(PL("Do selective radiation dose escalation and tumour hypoxia status impact the loco-regional tumour control after radio-chemotherapy of head & neck tumours? The ESCALOX protocol", "Pigorsch", 2017, pmid=28249612, doi="10.1186/s13014-017-0776-1")) + ".",
    ], read=[("EU Clinical Trials Register, results", "https://www.clinicaltrialsregister.eu/ctr-search/trial/2010-021139-15/results"), ("ClinicalTrials.gov NCT01212354", "https://clinicaltrials.gov/study/NCT01212354")], tags=["Trial register", PH1]),
    E("DAHANCA 24 (Denmark)", "FAZA PET before primary radiotherapy", [
        "Prospective, 2009-2011, 38 patients, 16 (42%) with more hypoxic tumours (tumour-to-muscle ratio 1.6 or higher).",
        "Sakso M, Mortensen LS, Primdahl H, Johansen J, et al. Radiother Oncol 2020;151:126-133." + sp(PL("Influence of FAZA PET hypoxia and HPV-status for the outcome of head and neck squamous cell carcinoma (HNSCC) treated with radiotherapy: Long-term results from the DAHANCA 24 trial (NCT01017224)", "Sakso", 2020, pmid=32805273, doi="10.1016/j.radonc.2020.08.006")) + ". Median follow-up 7.8 years.",
        "Locoregional recurrence 44% (more hypoxic) vs 9%, HR 5.8 (95% CI 1.2-28.2). The recurrence overlapped the hypoxic subvolume in only 2 of 6 cases that could be matched.",
        "The follow-on trial of dose escalation for hypoxic tumours, DAHANCA 33, has no published result.",
    ], read=ab(32805273), tags=[PROSP, ABS]),
    E("Memorial Sloan Kettering (USA)", "less dose for HPV-positive oropharynx when hypoxia is absent or resolves on FMISO PET", [
        "Pilot: 33 patients; hypoxia before treatment in all, resolved within a week in 48%; 30% had 10 Gy less to the nodes. 2-year locoregional control 100%. Lee N, Schoder H, Beattie B, Lanning R, et al. Int J Radiat Oncol Biol Phys 2016;96(1):9-17" + sp(PL("Strategy of Using Intratreatment Hypoxia Imaging to Selectively and Safely Guide Radiation Dose De-escalation Concurrent With Chemotherapy for Locoregionally Advanced Human Papillomavirus-Related Oropharyngeal Carcinoma", "Lee", 2016, pmid=27511842, doi="10.1016/j.ijrobp.2016.04.027")) + ".",
        "Later work of this group gives 30 Gy with chemotherapy after resection of the primary when hypoxia is absent or resolves (158 patients in the trial behind a 2026 MRI report, in which all nodal recurrences were in the 30 Gy arm" + sp(PL("Apparent Diffusion Coefficient Magnetic Resonance Imaging as a Predictive Biomarker for Hypoxia, Treatment De-escalation, and Recurrence in Human Papillomavirus-Associated Oropharyngeal Cancer", "Han", 2026, pmid=41138786, doi="10.1016/j.ijrobp.2025.10.017")) + "). De-escalation: see " + wiki("Head_&_Neck/Oropharynx", "Oropharynx") + ".",
    ], read=ab(27511842, 41138786), tags=[PROSP, ABS]),
    E("15-gene and 26-gene signatures", "prognostic and predictive value", [
        "DAHANCA 5 (323 patients): 35% were 'more hypoxic' on the 15-gene classifier. They gained from nimorazole (5-year locoregional control 49% vs 18%, p=0.001); 'less hypoxic' tumours did not (50% vs 44%, p=0.39). Limited to HPV-negative tumours. Toustrup K, Sorensen BS, Lassen P, Wiuf C, et al. Radiother Oncol 2012;102(1):122-129" + sp(PL("Gene expression classifier predicts for hypoxic modification of radiotherapy with nimorazole in squamous cell carcinomas of the head and neck", "Toustrup", 2012, pmid=21996521, doi="10.1016/j.radonc.2011.09.010")) + ".",
        "Postoperative chemoradiotherapy (195 patients, DKTK, retrospective), HPV16-negative: locoregional failure HR 4.54 (15 genes) and 10.27 (26 genes) for hypoxic tumours. Linge A, et al. Clin Cancer Res 2016;22(11):2639-2649" + sp(PL("Low Cancer Stem Cell Marker Expression and Low Hypoxia Identify Good Prognosis Subgroups in HPV(-) HNSCC after Postoperative Radiochemotherapy: A Multicenter Study of the DKTK-ROG", "Linge", 2016, pmid=26755529, doi="10.1158/1078-0432.CCR-15-1990")) + ".",
        "But no prognostic value of the 15-gene classifier in 136 oropharyngeal cancers after accelerated chemoradiotherapy (5-year locoregional recurrence 27.3% vs 25.1%). Deschuymer S, et al. Strahlenther Onkol 2020;196(6):552-560" + sp(PL("Prognostic value of a 15-gene hypoxia classifier in oropharyngeal cancer treated with accelerated chemoradiotherapy", "Deschuymer", 2020, pmid=32080773, doi="10.1007/s00066-020-01595-y")) + ".",
        "The two prospective tests are NIMRAD (26 genes, below: the signature did not pick out patients who gained) and DAHANCA 30 (15 genes, below).",
    ], read=ab(21996521, 26755529, 32080773), tags=[SEC, RETRO, ABS]),
    E("Smoking during radiotherapy (Hoff 2012, Denmark)", "smoking status, carboxyhaemoglobin and outcome", [
        "Prospective cohort, 232 patients, 62-68 Gy.",
        "Hoff CM, Grau C, Overgaard J. Radiother Oncol 2012;103(1):38-44." + sp(PL("Effect of smoking on oxygen delivery and outcome in patients treated with radiotherapy for head and neck squamous cell carcinoma--a prospective study", "Hoff", 2012, pmid=22385797, doi="10.1016/j.radonc.2012.01.011")) + ".",
        "Heavy smokers vs non-smokers at 5 years: locoregional control 44% vs 65% (p=0.001), OS 39% vs 66% (p=0.0004). Higher carboxyhaemoglobin lowered locoregional control.",
    ], read=ab(22385797), tags=[PROSP, ABS]),
])

EPO = S("after:Erythropoietin", "Erythropoiesis-stimulating agents: harm confirmed", [
    E("DAHANCA 10 (Denmark)", "accelerated radiotherapy + nimorazole with vs without darbepoetin alfa; haemoglobin below 14.0 g/dL", [
        "Randomised phase III, open-label; stopped at a planned interim analysis after 522 of 600 patients because the darbepoetin arm did worse; 513 analysed (254 vs 259).",
        "Overgaard J, Hoff CM, Hansen HS, Specht L, et al. Radiother Oncol 2018;127(1):12-19." + sp(PL("DAHANCA 10 - Effect of darbepoetin alfa and radiotherapy in the treatment of squamous cell carcinoma of the head and neck. A multicenter, open-label, randomized, phase 3 trial by the Danish head and neck cancer group", "Overgaard", 2018, pmid=29523409, doi="10.1016/j.radonc.2018.02.018")) + ".",
        "Haemoglobin reached the target in 81%, but 5-year locoregional failure was 47% with darbepoetin vs 34%: HR 1.53 (95% CI 1.16-2.02).",
        "Event-free survival HR 1.36 (1.09-1.69), disease-specific death HR 1.43 (1.08-1.90), death HR 1.30 (1.02-1.64). No excess of cardiovascular events.",
    ], read=ab(29523409), tags=[P3, ABS]),
    E("Lambin 2009 (Cochrane)", "radiotherapy with vs without erythropoietin, head and neck", [
        "Meta-analysis of five randomised trials, 1397 patients.",
        "Lambin P, Ramaekers BL, van Mastrigt GA, Van den Ende P, et al. Cochrane Database Syst Rev 2009;2009(3):CD006158." + sp(PL("Erythropoietin as an adjuvant treatment with (chemo) radiation therapy for head and neck cancer", "Lambin", 2009, pmid=19588382, doi="10.1002/14651858.CD006158.pub2")) + ".",
        "OS worse with erythropoietin: Peto OR 0.73 (95% CI 0.58-0.91), p=0.005, and locoregional progression-free survival worse: Peto OR 0.63 (0.49-0.80); in this review an OR below 1 favours radiotherapy alone.",
        "Conclusion: not to be given with radiotherapy outside a trial.",
    ], read=ab(19588382), tags=[META, ABS]),
    E("RTOG 99-03, long-term report (2015)", "weekly erythropoietin 40,000 U with radiotherapy vs radiotherapy alone; haemoglobin 9.0-13.5 g/dL (12.5 for women)", [
        "Randomised phase III, 141 of 148 patients evaluable.",
        "Shenouda G, Zhang Q, Ang KK, Machtay M, et al. Int J Radiat Oncol Biol Phys 2015;91(5):907-915." + sp(PL("Long-term results of radiation therapy oncology group 9903: a randomized phase 3 trial to assess the effect of erythropoietin on local-regional control in anemic patients treated with radiation therapy for squamous cell carcinoma of the head and neck", "Shenouda", 2015, pmid=25670542, doi="10.1016/j.ijrobp.2014.12.018")) + ". Median follow-up of survivors 7.95 years.",
        "At 5 years, erythropoietin vs control: locoregional failure 46.2% vs 39.4% (p=0.42), locoregional progression-free survival 31.5% vs 37.6% (p=0.20), OS 36.9% vs 38.2% (p=0.54).",
        "Conclusion: no benefit; harm cannot be ruled out.",
    ], read=ab(25670542), tags=[P3, ABS]),
    E("Hoskin 2009", "radiotherapy with vs without epoetin alfa; haemoglobin below 15 g/dL", [
        "Randomised phase III, 301 patients. Primary endpoint: local disease-free survival.",
        "Hoskin PJ, Robinson M, Slevin N, Morgan D, et al. J Clin Oncol 2009;27(34):5751-5756." + sp(PL("Effect of epoetin alfa on survival and cancer treatment-related anemia and fatigue in patients receiving radical radiotherapy with curative intent for head and neck cancer", "Hoskin", 2009, pmid=19884550, doi="10.1200/JCO.2009.22.3693")) + ".",
        "Median local DFS 31.47 months (epoetin) vs 35.42 months: HR 1.04 (95% CI 0.77-1.41). No difference in OS, anaemia or fatigue scores.",
    ], read=ab(19884550), tags=[P3, ABS]),
    E("Bohlius 2009", "erythropoiesis-stimulating agents in all cancers", [
        "Individual patient data meta-analysis, 53 trials, 13,933 patients.",
        "Bohlius J, Schmidlin K, Brillant C, Schwarzer G, et al. Lancet 2009;373(9674):1532-1542 (erratum 2009;374(9683):28)." + sp(PL("Recombinant human erythropoiesis-stimulating agents and mortality in patients with cancer: a meta-analysis of randomised trials", "Bohlius", 2009, pmid=19410717, doi="10.1016/S0140-6736(09)60502-X")) + ". Also as Cochrane review CD007303.",
        "Mortality during the active study period HR 1.17 (95% CI 1.06-1.30); OS HR 1.06 (1.00-1.12). No significant difference between types of cancer treatment (interaction p=0.42).",
    ], read=ab(19410717), tags=[META, IPD, ABS]),
], intro="The European trial described below (Henke 2003): locoregional progression-free survival relative risk 1.62 (95% CI 1.22-2.14) and death 1.39 (1.05-1.84) with epoetin beta.")

TRANSF = S("after:Transfusion", "Transfusion: final analyses of DAHANCA 5 and 7", [
    E("DAHANCA 5 and 7 pooled (Denmark)", "transfusion before and during radiotherapy vs none when haemoglobin was below 13 g/dL (women) or 14.5 g/dL (men)", [
        "Subrandomisation within two randomised trials: 1166 patients, 465 with low haemoglobin, 235 of them randomised to transfusion.",
        "Hoff CM, Lassen P, Eriksen JG, Hansen HS, et al. Acta Oncol 2011;50(7):1006-1014." + sp(PL("Does transfusion improve the outcome for HNSCC patients treated with radiotherapy? - results from the randomized DAHANCA 5 and 7 trials", "Hoff", 2011, pmid=21790306, doi="10.3109/0284186X.2011.592650")) + ".",
        "Low haemoglobin meant worse locoregional control, disease-specific survival and OS, but transfusion did not improve any of them, and may have a negative effect on survival. In multivariate analysis neither haemoglobin nor transfusion mattered; p16, T and N category did.",
        "DAHANCA 5 alone (171 patients with low haemoglobin, 82 transfused and 89 not): same result. Radiother Oncol 2011;98(1):28-33" + sp(PL("The importance of haemoglobin level and effect of transfusion in HNSCC patients treated with radiotherapy--results from the randomized DAHANCA 5 study", "Hoff", 2011, pmid=20970213, doi="10.1016/j.radonc.2010.09.024")) + ".",
    ], read=ab(21790306, 20970213), tags=[RND, ABS]),
], intro="This answers the question left open in the text below.")

ETA = S("after:Etanidazole", "Etanidazole: the European randomised trial", [
    E("European etanidazole trial (Eschwege 1997)", "66-74 Gy with vs without etanidazole 2 g/m2 three times a week, 17 doses", [
        "Randomised, 27 centres, 1987-1990, 374 patients.",
        "Eschwege F, Sancho-Garnier H, Chassagne D, Brisgand D, et al. Int J Radiat Oncol Biol Phys 1997;39(2):275-281." + sp(PL("Results of a European randomized trial of Etanidazole combined with radiotherapy in head and neck carcinomas", "Eschwege", 1997, pmid=9308928, doi="10.1016/s0360-3016(97)00327-1")) + ".",
        "2-year locoregional control 53% in both arms (p=0.93), OS 54% in both (p=0.99). Peripheral neuropathy in 52 vs 5 patients.",
        "The N0-1 benefit suggested by RTOG 85-27 was not confirmed.",
    ], read=ab(9308928), tags=[RND, ABS]),
])

MISO = S("after:Misonidazole", "Other randomised trials of misonidazole", [
    E("DAHANCA 2 (Denmark)", "misonidazole 11 g/m2 vs placebo during the first 4 weeks of split-course radiotherapy; larynx and pharynx", [
        "Randomised, placebo-controlled, 1979-1985, 626 patients.",
        "Overgaard J, Hansen HS, Andersen AP, Hjelm-Hansen M, et al. Int J Radiat Oncol Biol Phys 1989;16(4):1065-1068." + sp(PL("Misonidazole combined with split-course radiotherapy in the treatment of invasive carcinoma of larynx and pharynx: report from the DAHANCA 2 study", "Overgaard", 1989, pmid=2649462, doi="10.1016/0360-3016(89)90917-6")) + ".",
        "5-year locoregional control 37% vs 34%, not significant; pharynx 38% vs 27% (p&lt;0.05). Peripheral neuropathy 26%.",
    ], read=ab(2649462), tags=[RND, ABS]),
    E("Medical Research Council (UK, 1984)", "misonidazole vs placebo before each fraction, 40-45 Gy in 10 or 50-57.5 Gy in 20 fractions", [
        "Randomised, double-blind, 1979-1981, 267 patients treated; stopped for toxicity and lack of benefit.",
        "MRC working party. Br J Radiol 1984;57(679):585-595." + sp(PL("A study of the effect of misonidazole in conjunction with radiotherapy for the treatment of head and neck cancer. MRC working party on misonidazole in head and neck cancer", "MRC", 1984, pmid=6329395, doi="10.1259/0007-1285-57-679-585")) + ".",
        "Local control HR 0.89 (p=0.5). Peripheral neuropathy in 56 patients.",
    ], read=ab(6329395), tags=[RND, ABS]),
    E("EORTC 22811", "misonidazole with three fractions a day (523 patients, three arms)", [
        "No difference in OS or locoregional control: see " + wiki("Head_&_Neck/Altered_Fractionation", "Altered fractionation") + ". Radiother Oncol 1995;35(2):91-99" + sp(PL("The EORTC randomized trial on three fractions per day and misonidazole (trial no. 22811) in advanced head and neck cancer: long-term results and side effects", "Van den Bogaert", 1995, pmid=7569030, doi="10.1016/0167-8140(95)01538-r")) + ".",
    ], read=ab(7569030), tags=[RND, ABS]),
    E("Small trials", "Sealy 1982, Sealy 1986, Panis 1984", [
        "Sealy 1982: 97 patients, 36 Gy in 6 fractions with or without misonidazole; no gain in local control at 1 year" + sp(PL("A report on misonidazole in randomized trial in locally advanced head and neck cancer", "Sealy", 1982, pmid=7050035, doi="10.1016/0360-3016(82)90635-6")) + ".",
        "Sealy 1986: 130 patients, 6 x 6 Gy with misonidazole in hyperbaric oxygen vs 63 Gy in 30 fractions in air; result at 1 year favoured the combination at the 10% level" + sp(PL("Irradiation with misonidazole and hyperbaric oxygen: final report on a randomized trial in advanced head and neck cancer", "Sealy", 1986, pmid=3531113, doi="10.1016/0360-3016(86)90168-9")) + ".",
        "Panis 1984: 52 patients, split-course radiotherapy with six fractions a day, with or without misonidazole; no difference" + sp(PL("Hyperfractionated radiotherapy with or without misonidazole: results of a prospective randomized study in stage III-IV squamous cell carcinoma of the head and neck", "Panis", 1984, pmid=6386760, doi="10.1016/0360-3016(84)90260-8")) + ".",
    ], read=ab(7050035, 3531113, 6386760), tags=[RND, ABS]),
])

NIM = S("after:Nimorazole", "Nimorazole: randomised trials since DAHANCA 5", [
    E("EORTC 1219/DAHANCA 29 (international)", "nimorazole vs placebo with 70 Gy in 6 weeks IMRT and cisplatin; stage III-IV larynx, hypopharynx or HPV-negative oropharynx", [
        "Randomised, placebo-controlled, 2014-2018; closed early with 194 of 640 planned patients (97 vs 97). Cisplatin 200 mg/m2 in total, weekly or 3-weekly.",
        "Gregoire V, Tao Y, Kaanders J, Machiels JP, et al. Radiother Oncol 2026;214:111227." + sp(PL("An international placebo-controlled randomized multicenter trial of nimorazole with accelerated chemo-radiotherapy for locally advanced HPV-negative squamous cell carcinoma of the head and neck (HNSCC)", "Gregoire", 2026, pmid=41138857, doi="10.1016/j.radonc.2025.111227")) + ".",
        "3-year locoregional failure 20.7% (95% CI 12.8-29.8) with nimorazole vs 33.8% (24.1-43.8) with placebo; adjusted HR 0.51 (0.27-0.95).",
        "Disease-specific survival 76.7% vs 74.3%, OS 62.4% vs 61.5%. Treatment-related morbidity did not differ.",
        "Conclusion: better locoregional control with chemoradiotherapy, no significant survival gain; the trial was too small for more.",
    ], read=ab(41138857), tags=[RND, ABS]),
    E("NIMRAD (UK)", "nimorazole vs placebo with IMRT 65 Gy in 30 fractions; not fit for cisplatin or cetuximab", [
        "Randomised, placebo-controlled, phase III, 2014-2019; 338 patients, 19 centres, median age 73. Primary endpoint: freedom from locoregional progression in hypoxic tumours (26-gene signature).",
        "Thomson DJ, Slevin NJ, Baines H, Betts G, et al. Int J Radiat Oncol Biol Phys 2024;119(3):771-782." + sp(PL("Randomized Phase 3 Trial of the Hypoxia Modifier Nimorazole Added to Radiation Therapy With Benefit Assessed in Hypoxic Head and Neck Cancers Determined Using a Gene Signature (NIMRAD)", "Thomson", 2024, pmid=38072326, doi="10.1016/j.ijrobp.2023.11.055")) + ". Median follow-up 3.1 years.",
        "Hypoxic tumours: locoregional progression adjusted HR 0.72 (95% CI 0.36-1.44), p=0.35; OS HR 0.96 (0.53-1.72). There were only 36 locoregional failures in this group; 66 were needed.",
        "All patients: 3-year freedom from locoregional progression 77% (nimorazole) vs 72%, adjusted HR 0.76 (0.48-1.21); 3-year OS 60% in both arms.",
        "73% took the drug for at least half of the fractions. Grade 3 nausea 10.1% vs 5.3%.",
        "Conclusion: no benefit in older, less fit patients.",
    ], read=ab(38072326) + [("full text (Cardiff University repository)", "https://orca.cardiff.ac.uk/164751/3/PIIS0360301623081841.pdf")], tags=[P3]),
    E("DAHANCA 30 (Denmark), preliminary", "leaving out nimorazole in tumours that are 'less hypoxic' on the 15-gene profile; radiotherapy or chemoradiotherapy", [
        "Randomised, non-inferiority (NCT02661152), 2016-2024, 1252 patients registered. Final data are awaited.",
        "Preliminary analysis of patients with less hypoxic tumours and more than 1 year of follow-up, quoted in the Danish national guideline: 556 vs 564 patients, median follow-up 32 and 34 months.",
        "3-year locoregional failure 14.6% (95% CI 11.5-17.7) vs 16.8% (13.6-19.9), HR 0.91 (0.67-1.24). The guideline does not say which figure belongs to which arm, but sees no indication that the groups differ.",
        "The guideline now allows nimorazole to be omitted in these patients.",
    ], read=[("DAHANCA nimorazole guideline 2025 (PDF)", DHNI), ("ClinicalTrials.gov NCT02661152", "https://clinicaltrials.gov/study/NCT02661152")], tags=[P3, NONINF, "Preliminary, guideline report only"]),
    E("IAEA-HypoX (international)", "nimorazole vs none with 66-70 Gy, 6 fractions a week, no chemotherapy", [
        "Randomised phase III, 2012-2014; closed early with 104 of 600 planned patients; 82 evaluable (39 vs 43).",
        "Hassan Metwally MA, Ali R, Kuddu M, Shouman T, et al. Radiother Oncol 2015;116(1):15-20." + sp(PL("IAEA-HypoX. A randomized multicenter study of the hypoxic radiosensitizer nimorazole concomitant with accelerated radiotherapy in head and neck squamous cell carcinoma", "Hassan Metwally", 2015, pmid=25913070, doi="10.1016/j.radonc.2015.04.005")) + ".",
        "18-month locoregional failure 33% vs 51%, difference 18% (95% CI -3 to 39); death 43% vs 62%, difference 19% (-3 to 42); both p=0.10.",
    ], read=ab(25913070), tags=[P3, ABS]),
    E("DAHANCA 18 (Denmark)", "66-68 Gy at 6 fractions a week, weekly cisplatin 40 mg/m2 and nimorazole", [
        "Phase II, 2007-2010, 227 patients, stage III-IV.",
        "Bentzen J, Toustrup K, Eriksen JG, Primdahl H, et al. Acta Oncol 2015;54(7):1001-1007." + sp(PL("Locally advanced head and neck cancer treated with accelerated radiotherapy, the hypoxic modifier nimorazole and weekly cisplatin. Results from the DAHANCA 18 phase II study", "Bentzen", 2015, pmid=25629651, doi="10.3109/0284186X.2014.992547")) + ".",
        "5-year locoregional control 80%, OS 72%; 66% took the full dose of nimorazole. Tube feeding 64% during treatment, 6% at 12 months.",
    ], read=ab(25629651), tags=[SA2, ABS]),
    E("Toxicity", "beyond nausea", [
        "With CHART and three doses a day (61 patients) grade 3 nausea or vomiting occurred in 22%, and one patient died of encephalopathy, probably an idiosyncratic reaction to the drug. Henk JM, Bishop K, Shepherd SF. Radiother Oncol 2003;66(1):65-70" + sp(PL("Treatment of head and neck cancer with CHART and nimorazole: phase II study", "Henk", 2003, pmid=12559522, doi="10.1016/s0167-8140(02)00284-0")) + ".",
    ], read=ab(12559522), tags=[SA2, ABS]),
], intro="In short: locoregional control was numerically better with nimorazole in every trial, significantly so in DAHANCA 5 and (adjusted, incomplete trial) with chemoradiotherapy in EORTC 1219; no significant survival gain in any; no significant effect in the only full-size modern trial without chemotherapy (NIMRAD).")

OTHER = S("after:Nimorazole", "Tirapazamine, sanazole and newer radioenhancers", [
    E("TROG 02.02, HeadSTART (international)", "70 Gy + cisplatin 100 mg/m2 x 3 vs 70 Gy + cisplatin 75 mg/m2 x 3 and tirapazamine; stage III-IV", [
        "Randomised phase III, 861 patients, 89 sites in 16 countries. Primary endpoint: OS. Not selected for hypoxia.",
        "Rischin D, Peters LJ, O'Sullivan B, Giralt J, et al. J Clin Oncol 2010;28(18):2989-2995 (erratum 2014;32(13):1386)." + sp(PL("Tirapazamine, cisplatin, and radiation versus cisplatin and radiation for advanced squamous cell carcinoma of the head and neck (TROG 02.02, HeadSTART): a phase III trial of the Trans-Tasman Radiation Oncology Group", "Rischin", 2010, pmid=20479425, doi="10.1200/JCO.2009.27.4449")) + ".",
        "2-year OS 66.2% (tirapazamine) vs 65.7%; difference 95% CI -5.9% to 6.9%. No difference in failure-free survival, locoregional failure or quality of life.",
    ], read=ab(20479425), tags=[P3, ABS]),
    E("TROG 02.02, radiotherapy quality", "outcome by plan quality", [
        "12% of all patients had plans with deficiencies predicted to harm tumour control: 29.8% at centres with fewer than 5 patients, 5.4% at centres with 20 or more.",
        "Peters LJ, O'Sullivan B, Giralt J, Fitzgerald TJ, et al. J Clin Oncol 2010;28(18):2996-3001." + sp(PL("Critical impact of radiotherapy protocol compliance and quality in the treatment of advanced head and neck cancer: results from TROG 02.02", "Peters", 2010, pmid=20479390, doi="10.1200/JCO.2009.27.4498")) + ".",
        "Major deficiency vs compliant: 2-year OS 50% vs 70%, HR 1.99; freedom from locoregional failure 54% vs 78%, HR 2.37 (both p&lt;0.001).",
    ], read=ab(20479390), tags=[SEC, ABS]),
    E("TROG 02.02, biomarkers", "was there a subgroup that gained from tirapazamine?", [
        "p16-negative oropharynx: trend for better locoregional control with tirapazamine, HR 0.33 (95% CI 0.09-1.24), p=0.13. Rischin D, Young RJ, Fisher R, Fox SB, et al. J Clin Oncol 2010;28(27):4142-4148" + sp(PL("Prognostic significance of p16INK4A and human papillomavirus in patients with oropharyngeal cancer treated on TROG 02.02 phase III trial", "Rischin", 2010, pmid=20697079, doi="10.1200/JCO.2010.29.2904")) + ".",
        "Plasma HGF (498 patients): high levels meant worse OS without but not with tirapazamine (interaction p=0.053). Le QT, Fisher R, Oliner KS, Young RJ, et al. Clin Cancer Res 2012;18(6):1798-1807" + sp(PL("Prognostic and predictive significance of plasma HGF and IL-8 in a phase III trial of chemoradiation with or without tirapazamine in locoregionally advanced head and neck cancer", "Le", 2012, pmid=22383739, doi="10.1158/1078-0432.CCR-11-2094")) + ".",
    ], read=ab(20697079, 22383739), tags=[SEC, ABS]),
    E("Earlier tirapazamine trials", "TROG 98.02 and Le 2006", [
        "TROG 98.02, randomised phase II, 122 patients, tirapazamine-cisplatin vs cisplatin-5-FU with 70 Gy: 3-year failure-free survival 55% vs 44% (p=0.16), free of locoregional failure 84% vs 66% (p=0.069). Rischin D, Peters L, Fisher R, Macann A, et al. J Clin Oncol 2005;23(1):79-87" + sp(PL("Tirapazamine, Cisplatin, and Radiation versus Fluorouracil, Cisplatin, and Radiation in patients with locally advanced head and neck cancer: a randomized phase II trial of the Trans-Tasman Radiation Oncology Group (TROG 98.02)", "Rischin", 2005, pmid=15625362, doi="10.1200/JCO.2005.01.072")) + ".",
        "Le 2006, randomised phase II, 62 patients, tirapazamine added to induction and concurrent cisplatin-5-FU: more haematological toxicity, no better outcome. Le QT, Taira A, Budenz S, Jo Dorie M, et al. Cancer 2006;106(9):1940-1949" + sp(PL("Mature results from a randomized Phase II trial of cisplatin plus 5-fluorouracil and radiotherapy with or without tirapazamine in patients with resectable Stage IV head and neck squamous cell carcinomas", "Le", 2006, pmid=16532436, doi="10.1002/cncr.21785")) + ".",
    ], read=ab(15625362, 16532436), tags=[RP2, ABS]),
    E("Sanazole (AK-2123), India", "with radiotherapy vs radiotherapy alone", [
        "Randomised, double-blind phase II, 46 patients, oropharynx T2-4: complete response in 15 of 23 vs 5 of 23 (short-term response p=0.0048); more vomiting, one grade 3 neurological deficit. No long-term results. Ullal SD, Shenoy KK, Pai MR, Chowta MN, et al. Indian J Cancer 2006;43(4):151-155" + sp(PL("Safety and radiosensitizing efficacy of sanazole (AK 2123) in oropharyngeal cancers: randomized controlled double blind clinical trial", "Ullal", 2006, pmid=17192685, doi="10.4103/0019-509x.29419")) + ".",
        "An earlier small randomised study: complete response in all patients with the drug vs 44.4% without. Huilgol NG, Chatterjee N, Mehta AR. Int J Radiat Oncol Biol Phys 1996;34(5):1121-1124" + sp(PL("An overview of the initial experience with AK-2123 as a hypoxic cell sensitizer with radiation in the treatment of advanced head and neck cancers", "Huilgol", 1996, pmid=8600096, doi="10.1016/0360-3016(95)02181-7")) + ".",
    ], read=ab(17192685, 8600096), tags=[RP2, ABS]),
    E("NBTXR3 (hafnium oxide nanoparticles; not a hypoxia drug)", "one injection into the tumour before 70 Gy in 35 fractions; not eligible for cisplatin or cetuximab", [
        "Phase I expansion, 20 centres, 2019-2022, 56 patients, median age 72.",
        "Le Tourneau C, Liem X, Nguyen F, Deraedt S, et al. JAMA Otolaryngol Head Neck Surg 2026;152(3):284-293." + sp(PL("Intratumoral Radioenhancer Nanoparticle NBTXR3 Followed by Radiotherapy in Head and Neck Cancer: A Phase 1 Dose-Expansion Nonrandomized Clinical Trial", "Le Tourneau", 2026, pmid=41609775, doi="10.1001/jamaoto.2025.4939")) + ".",
        "Response of the injected tumour 82% of 44 evaluable patients; median PFS 11.4 months, OS 18.1 months. Grade 3+ related events 11%.",
        "The phase III trial NANORAY-312 (radiotherapy with or without cetuximab, 500 patients) is recruiting; a protocol amendment in May 2026 removed the interim analysis.",
    ], read=ab(41609775) + [("ClinicalTrials.gov NCT04892173", "https://clinicaltrials.gov/study/NCT04892173"), ("CancerNetwork, May 2026", "https://www.cancernetwork.com/view/fda-accepts-protocol-amendment-to-phase-3-nanoray-312-trial-in-hnscc")], tags=[PH1, ABS]),
], intro="Tirapazamine is toxic to hypoxic cells. The phase III trial did not select patients for hypoxia.")

CARB = S("after:Carbogen_(95%_oxygen_+_5%_CO2)", "ARCON and carbogen: later randomised trials", [
    E("ARCON, larynx (Netherlands)", "accelerated radiotherapy 68 Gy in 36-38 days vs the same with carbogen and nicotinamide (64 Gy to the laryngeal cartilage); cT2-4", [
        "Randomised phase III, 2001-2008, 345 patients (174 vs 171). Primary endpoint: local control.",
        "Janssens GO, Rademakers SE, Terhaard CH, Doornaert PA, et al. J Clin Oncol 2012;30(15):1777-1783." + sp(PL("Accelerated radiotherapy with carbogen and nicotinamide for laryngeal cancer: results of a phase III randomized trial", "Janssens", 2012, pmid=22508814, doi="10.1200/JCO.2011.35.9315")) + ". Median follow-up 44 months.",
        "5-year local control 79% (ARCON) vs 78% (p=0.80); larynx preservation 87% vs 84% (p=0.48).",
        "Regional control 93% vs 86% (p=0.04); in tumours hypoxic on pimonidazole staining 100% vs 55% (p=0.01). Equal toxicity.",
        "Conclusion: no gain at the primary site, a gain in the nodes in hypoxic tumours.",
    ], read=ab(22508814), tags=[P3, ABS]),
    E("ARCON, later analyses", "which patients gained?", [
        "Anaemia (16% of patients): with low haemoglobin 5-year locoregional control was 79% with ARCON vs 53% (p=0.03) and DFS 68% vs 45% (p=0.04); with normal haemoglobin 79% vs 75% (p=0.44). Janssens GO, et al. Clin Cancer Res 2014;20(5):1345-1354" + sp(PL("Improved recurrence-free survival with ARCON for anemic patients with laryngeal cancer", "Janssens", 2014, pmid=24452791, doi="10.1158/1078-0432.CCR-13-1730")) + ".",
        "EGFR (272 patients): ARCON improved locoregional control only with low EGFR expression (HR 0.34, p=0.009). Nijkamp MM, et al. Eur J Cancer 2013;49(15):3202-3209" + sp(PL("Epidermal growth factor receptor expression in laryngeal cancer predicts the effect of hypoxia modification as an additive to accelerated radiotherapy in a randomised controlled trial", "Nijkamp", 2013, pmid=23867129, doi="10.1016/j.ejca.2013.06.024")) + ".",
        "Quality of life: no difference between the arms; dry mouth in 30% at 2 years. Janssens GO, et al. Radiother Oncol 2016;119(2):213-220" + sp(PL("Quality-of-life after radiotherapy for advanced laryngeal cancer: Results of a phase III trial of the Dutch Head and Neck Society", "Janssens", 2016, pmid=27165613, doi="10.1016/j.radonc.2016.02.023")) + ".",
        "Small unplanned subgroups; no confirmatory trial.",
    ], read=ab(24452791, 23867129, 27165613), tags=[SEC, ABS]),
    E("University of Florida (Mendenhall 2005, USA)", "hyperfractionated radiotherapy with vs without carbogen breathing; T2-4 oropharynx, larynx, hypopharynx", [
        "Randomised, 1996-2002, 101 patients.",
        "Mendenhall WM, Morris CG, Amdur RJ, Mendenhall NP, et al. Cancer 2005;104(2):332-337." + sp(PL("Radiotherapy alone or combined with carbogen breathing for squamous cell carcinoma of the head and neck: a prospective, randomized trial", "Mendenhall", 2005, pmid=15937906, doi="10.1002/cncr.21146")) + ". Median follow-up 38 months.",
        "5-year local control 88% (carbogen) vs 83% (p=0.52); OS 58% vs 53% (p=0.49). Too small to exclude a benefit.",
    ], read=ab(15937906), tags=[RND, ABS]),
    E("Normobaric oxygen (Zajusz 1995, Poland)", "15-20 minutes of oxygen before each fraction vs radiotherapy alone; stage III-IV", [
        "Controlled trial, 93 patients (47 vs 46); the abstract does not say how patients were allocated.",
        "Zajusz A, Maciejewski B, Hliniak A. Neoplasma 1995;42(3):137-140." + sp(PL("Normobaric oxygen as a sensitizer in radiotherapy for advanced head and neck cancer", "Zajusz", 1995, pmid=7637824)) + ".",
        "Locoregional control 36% vs 15% (p&lt;0.05); 3-year OS 19% vs 2% (p&lt;0.05).",
    ], read=ab(7637824), tags=["Controlled trial", ABS]),
])

HBO = S("after:Hyperbaric_Oxygen", "Hyperbaric oxygen as a radiosensitiser: Cochrane review and the British trials", [
    E("Bennett 2018 (Cochrane)", "radiotherapy in hyperbaric oxygen vs air; results for head and neck cancer", [
        "19 randomised or quasi-randomised trials, 2286 patients, all cancers together (search to September 2017). Update of the 2005 and 2012 versions.",
        "Bennett MH, Feldmeier J, Smee R, Milross C. Cochrane Database Syst Rev 2018;4(4):CD005007." + sp(PL("Hyperbaric oxygenation for tumour sensitisation to radiotherapy", "Bennett", 2018, pmid=29637538, doi="10.1002/14651858.CD005007.pub4")) + ".",
        "Head and neck: death at 1 year RR 0.83 (95% CI 0.70-0.98) and at 5 years RR 0.82 (0.69-0.98); local recurrence at 1 year RR 0.66 (0.56-0.78) and at 5 years RR 0.77 (0.62-0.95).",
        "Severe radiation reactions RR 2.64 (1.65-4.23), across cancers. No quality-of-life data.",
        "Several of the trials below used few, large fractions, a setting in which hypoxia may matter more.",
    ], read=ab(29637538), tags=[META, ABS]),
    E("Henk 1977 (UK), two trials", "hyperbaric oxygen vs air", [
        "First trial: 35 Gy in 10 fractions over 3 weeks in both arms. Better local control in oxygen, no difference in OS, more effect on normal tissue, especially laryngeal cartilage. Henk JM, Kunkler PB, Smith CW. Lancet 1977;2(8029):101-103" + sp(PL("Radiotherapy and hyperbaric oxygen in head and neck cancer. Final report of first controlled clinical trial", "Henk", 1977, pmid=69191, doi="10.1016/s0140-6736(77)90116-7")) + ".",
        "Second trial (interim): an established schedule in oxygen vs a conventional schedule in air. OS and local control significantly better in oxygen, similar normal tissue effects. Henk JM, Smith CW. Lancet 1977;2(8029):104-105" + sp(PL("Radiotherapy and hyperbaric oxygen in head and neck cancer. Interim report of second clinical trial", "Henk", 1977, pmid=69192, doi="10.1016/s0140-6736(77)90117-9")) + ".",
    ], read=ab(69191, 69192), tags=[RND, ABS]),
    E("Leeds (Berry 1979, UK)", "10 fractions in hyperbaric oxygen vs 15-20 fractions in air (part of an MRC study)", [
        "24 patients with 5-year follow-up: better local control (p&lt;0.001) and OS (p&lt;0.05) in oxygen.",
        "Berry GH, Dixon B, Ward AJ. Clin Radiol 1979;30(5):591-592." + sp(PL("The Leeds results for radiotherapy in HBO for carcinoma of the head and neck", "Berry", 1979, pmid=466964, doi="10.1016/s0009-9260(79)80207-x")) + ".",
    ], read=ab(466964), tags=[RND, ABS]),
], intro="Hyperbaric oxygen for late radiation injury (osteoradionecrosis) is a different question: see " + wiki("Toxicity", "Toxicity") + ".")

BOXES = [
    (AF, G_RCR), (AF, G_ESMO), (AF, HYPO), (AF, TIME), (AF, G_DHT),
    (AF, HFX), (AF, ACC), (AF, POST), (AF, CRTAFX), (AF, AFXvCRT), (AF, MARCH_T), (AF, METAS),
    (HX, G_HX), (HX, HX_META), (HX, HX_IMG), (HX, EPO), (HX, TRANSF), (HX, ETA), (HX, MISO), (HX, NIM), (HX, OTHER), (HX, CARB), (HX, HBO),
]
NAMES = {
    AF: ["HYPNO", "ELAN-RT", "HYPCON 2", "RTOG 90-03 final", "RTOG 01-29 final", "DAHANCA 6 final", "ARTSCAN", "ARTSCAN 2", "OCAT", "p-CAIR", "GORTEC 94-02", "GORTEC 96-01", "GORTEC 2004-01", "ART DECO",
         "TROG 91.01", "EORTC 22851", "CAIR", "Princess Margaret hyperfractionation", "ARO 95-06", "SAKK 10/94", "MARCH 2017 (full figures)", "MACH-NC/MARCH network 2021", "RCR 2024", "EHNS-ESMO-ESTRO 2020", "DAHANCA 2025"],
    HX: ["EORTC 1219/DAHANCA 29", "NIMRAD", "DAHANCA 30 (preliminary)", "IAEA-HypoX", "DAHANCA 10", "DAHANCA 5 and 7 transfusion", "HeadSTART (TROG 02.02)", "ARCON", "Overgaard 2011", "Cochrane erythropoietin 2009", "Cochrane hyperbaric oxygen 2018",
         "FMISO/FAZA PET meta-analysis", "Hypoxia dose escalation (Tubingen)", "ESCALOX", "DAHANCA nimorazole guideline 2025", "ASCO/ASH 2019"],
}
UNREADABLE = [
    "HYPNO (IJROBP 2026) full text: subscription; the rates of locoregional control and late toxicity per arm are not in the abstract. The ASTRO 2023 press slides could not be fetched.",
    "DAHANCA 9 (Acta Oncol 2019): letter without abstract; only design and number (from the MARCH 2017 table) are used.",
    "MARCH 2017 erratum (Lancet Oncol 2018;19(4):e184): notice seen in PubMed, text not read.",
    "EORTC 22962, postoperative CHARTWEL, POPART: known only from the MARCH 2017 table; CHARTWEL and EORTC 22962 are unpublished, no PubMed record found for POPART.",
    "RTOG 70-02 carbogen (1979), Sause 1979, Tobin 1971 and Kunkler 1968 (hyperbaric oxygen): PubMed records have no abstract.",
    "ASCO/ASH 2019 guideline: only the abstract was read, so the evidence grade is missing.",
    "Roy 2025 (hypofractionation meta-analysis): only a library record of the abstract; not in PubMed. Frontiers in Oncology 2025;1552337 could not be read and was not used.",
    "RCR 2024 chapter: a verbatim read through WebFetch, not checked against the PDF itself.",
]
NO_RESULTS = [
    "DAHANCA 30 (NCT02661152): completed, 1252 patients, primary completion December 2024; only a preliminary analysis in the Danish guideline (ClinicalTrials.gov, 26 December 2026).",
    "NANORAY-312 (NCT04892173), NBTXR3 with radiotherapy with or without cetuximab, 500 patients: recruiting, primary completion June 2028.",
    "DAHANCA 33 (NCT02976051), dose escalation in hypoxic tumours, 60 patients: completed 2021, no publication found.",
    "HYPORT phase II (NCT04403620), postoperative 46.5 Gy in 15 fractions vs conventional: active, not recruiting, primary completion August 2027.",
    "NCT07573956 (India), postoperative hypofractionated accelerated vs conventional radiotherapy, 369 patients: recruiting since February 2026.",
    "NCT06536699 (India), hypofractionated vs conventional, 600 patients, quality of life: listed as not yet recruiting.",
    "HYPOCON (Sri Lanka), biphasic 40 Gy in 20 + 15 Gy in 3 fractions vs 55 Gy in 20 fractions, pilot of 46 patients: recruiting (protocol, PMID 42784848).",
    "HYDRA (NCT05364411), 20-fraction dose-redistributed radiotherapy, phase I: interim report only (PMID 41685200).",
    "DEHyART (India), FMISO PET-guided dose escalation, randomised phase II: protocol only (PMID 40949474).",
    "CompARE (NCT04116047): only the durvalumab arm and the control arm are listed as current; no result for the dose-escalation arm found.",
]
ERRORS = [
    "Head_&_Neck/Hypoxia, RTOG 99-03: the page gives 'No difference in OS (52% vs. 47%)'. In the abstract 52% vs 47% is the 3-year locoregional progression-free survival; OS was 57% vs 56%. https://pubmed.ncbi.nlm.nih.gov/17716826/",
    "Head_&_Neck/Hypoxia, RTOG 79-15: the page says 206 patients; the abstract says 306. https://pubmed.ncbi.nlm.nih.gov/3301758/",
    "Head_&_Neck/Hypoxia, RTOG 85-27 anaemia analysis: the page says 46% had a normal haemoglobin and 64% were anaemic; the abstract says 35.9% (162 of 451) and 64.1%. https://pubmed.ncbi.nlm.nih.gov/9869231/",
    "Head_&_Neck/Hypoxia, overview: 'both a European randomized trial and randomized RTOG 99-03 showed worse outcomes' with erythropoietin; in RTOG 99-03 no difference was significant (3-year locoregional failure 36% vs 44%, p=0.56). https://pubmed.ncbi.nlm.nih.gov/17716826/",
    "Head_&_Neck/Altered_Fractionation, GORTEC 99-02 editorial: 'RTOG 0129 ... combined with concurrent carboplatin'; RTOG 0129 used cisplatin. https://pubmed.ncbi.nlm.nih.gov/25366680/",
    "Head_&_Neck/Altered_Fractionation, CHART: conventional arm written once as '66/22'; it was 66 Gy in 33 fractions. https://pubmed.ncbi.nlm.nih.gov/9288840/",
    "Head_&_Neck/Altered_Fractionation, RTOG 90-03, sites of failure: local failure '375' in the concomitant boost arm is a typing error (probably 37%); the abstract does not give the figure. https://pubmed.ncbi.nlm.nih.gov/10924966/",
    "Head_&_Neck/Altered_Fractionation, Brizel 1998: 'Improved LRC 26% and OS 21%'; the OS difference (55% vs 34% at 3 years) was not significant, p=0.07. https://pubmed.ncbi.nlm.nih.gov/9632446/",
]
CONSTRAINTS = []
