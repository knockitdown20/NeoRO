"""Vulva update (December 2026), evidence part: groin and pelvic node management, sentinel node, adjuvant and definitive
(chemo)radiotherapy, margins, vulvar HSIL, systemic therapy, p16/HPV and technique. Read at the sources in each entry, 25 Dec 2026.
Guidelines and staging are in the module vvo_b."""
from neoro_lib import E, G, S, HTML, a, wiki, tag
from vvo_common import PL, GR, refs, sp

P = "Vulva"

# ============================================================== nodes: groin and pelvis, randomised evidence

GOG37 = E("GOG 37 (USA; NCT00898352), figures checked", "postoperative pelvic and groin RT vs ipsilateral pelvic node resection, node-positive vulvar cancer after radical vulvectomy and inguinal lymphadenectomy", [
    "Randomised phase III; 114 eligible patients 1977-1984 (59 RT, 55 pelvic node resection; 53 in each arm received the allocated treatment). RT 45-50 Gy in 5-6.5 weeks. The trial is described below in the original text; the figures here add what that text leaves out.",
    "Homesley HD, Bundy BN, Sedlis A, Adcock L. Radiation therapy versus pelvic node resection for carcinoma of the vulva with positive groin nodes. Obstet Gynecol 1986;68(6):733-740."
    + sp(PL("Radiation therapy versus pelvic node resection for carcinoma of the vulva with positive groin nodes", "Homesley", 1986, pmid=3785783)),
    "Kunos C, Simpkins F, Gibbons H, Tian C, Homesley H. Radiation therapy compared with pelvic node resection for node-positive vulvar cancer: a randomized controlled trial. Obstet Gynecol 2009;114(3):537-546."
    + sp(PL("Radiation therapy compared with pelvic node resection for node-positive vulvar cancer: a randomized controlled trial", "Kunos", 2009, pmid=19701032)),
    ("Outcomes (RT vs pelvic node resection):", [
        "First report: 2-year OS 68% vs 54%, p=0.03.",
        "Median follow-up 74 months: relative risk of progression 0.39 (95% CI 0.17-0.88), p=0.02.",
        "6-year cancer-related death 29% vs 51%, HR 0.49 (0.28-0.87), p=0.015.",
        "6-year OS 51% vs 41%, HR 0.61 (0.30-1.3), p=0.18; the early OS gain narrowed because of intercurrent deaths, 14 after RT vs 2 after surgery.",
    ]),
    "Toxicity: late lymphoedema 16% vs 22%; cutaneous desquamation 19% vs 15%.",
    "Conclusion: RT after radical vulvectomy and inguinal lymphadenectomy significantly reduced local relapses and cancer-related deaths compared with pelvic node resection; OS at 6 years was not significantly different.",
], read=[("Bavarian library record (1986 abstract)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_77186894"),
         ("theMednet abstract (2009)", "https://themednet.org/publications/radiation-therapy-compared-with-pelvic-node-resection-for-node-positive-vulvar-cancer-a-randomized-controlled-trial")],
   tags=["Abstract only"])

COCHRANE_GROIN = E("Cochrane review 2011: primary groin irradiation vs primary groin surgery", "early vulvar cancer; one eligible randomised trial (GOG 88)", [
    "Systematic review, search 1966 to July 2010. GOG 88 randomised 58 patients (planned 300); 52 were analysed, 27 groin RT (50 Gy prescribed to 3 cm) and 25 groin dissection.",
    "van der Velden J, Fons G, Lawrie TA. Primary groin irradiation versus primary groin surgery for early vulvar cancer. Cochrane Database Syst Rev 2011;(5):CD002224."
    + sp(PL("Primary groin irradiation versus primary groin surgery for early vulvar cancer", "van der Velden", 2011, doi="10.1002/14651858.CD002224.pub2")),
    "Trial: Stehman FB, Bundy BN, Thomas G, et al. Groin dissection versus groin radiation in carcinoma of the vulva: a Gynecologic Oncology Group study. Int J Radiat Oncol Biol Phys 1992;24(2):389-396."
    + sp(PL("Groin dissection versus groin radiation in carcinoma of the vulva: a Gynecologic Oncology Group study", "Stehman", 1992, pmid=1526880, doi="10.1016/0360-3016(92)90699-i")),
    ("Outcomes (groin RT vs groin surgery):", [
        "Groin recurrence 5/27 (18.5%) vs 0/25, RR 10.21 (95% CI 0.59-175.78), not significant in the review's analysis.",
        "Survival 63% vs 88%; disease-specific survival 67% vs 92%; disease-specific mortality RR 3.70 (0.87-15.80). The review gives two different relative risks for overall mortality, 4.31 (1.03-18.15) in the text and 3.09 (0.96-9.94) in the analysis table.",
        "Lymphoedema 0 vs 7 patients, RR 0.06 (0.00-1.03); life-threatening cardiovascular complications 0 vs 5, RR 0.08 (0.00-1.45); hospital stay shorter with RT.",
    ]),
    "Conclusion: surgery should be considered first choice for the groin nodes; RT is an alternative with less morbidity for patients who are not fit for surgery. The review notes that prescription to 3 cm may have under-dosed deeper femoral nodes. No later randomised trial was found.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7154218")])

# ============================================================== sentinel node

GROINSS2 = E("GROINSS-V II (international), additional figures", "inguinofemoral RT instead of lymphadenectomy after a positive sentinel node, unifocal vulvar cancer below 4 cm", [
    "Prospective single-arm phase II with stopping rules; 1708 registered Dec 2005 - Oct 2016, 1535 eligible, 322 sentinel-node positive (160 micrometastasis 2 mm or less, 162 macrometastasis). RT 50 Gy in 25-28 fractions of 1.8-2 Gy. Median follow-up 24.3 months.",
    "Oonk MHM, Slomovitz B, Baldwin PJW, et al. Radiotherapy versus inguinofemoral lymphadenectomy as treatment for vulvar cancer patients with micrometastases in the sentinel node: results of GROINSS-V II. J Clin Oncol 2021;39(32):3623-3632."
    + sp(PL("Radiotherapy Versus Inguinofemoral Lymphadenectomy as Treatment for Vulvar Cancer Patients With Micrometastases in the Sentinel Node: Results of GROINSS-V II", "Oonk", 2021, pmid=34432481, doi="10.1200/JCO.21.00006")),
    ("Isolated groin recurrence at 2 years:", [
        "Sentinel-node negative 2.7% (95% CI 1.7-3.6).",
        "Micrometastasis: RT per protocol (n=126) 1.6% (0-3.9); no further treatment (n=18) 11.8% (0-27.2), p=0.006.",
        "Macrometastasis: RT alone (n=51) 22.0% (10.5-33.5) vs lymphadenectomy with or without RT (n=105) 6.9% (2.0-11.8), p=0.011; disease-specific death at 2 years 24.4% vs 24.2%, p=0.88.",
    ]),
    "Overall survival at 2 years: node negative 95.2%, micrometastasis 88.3%, macrometastasis 69.3%.",
    "Toxicity (sentinel node only / plus RT / plus lymphadenectomy with or without RT): lymphoedema beyond 12 months 4.1% / 10.7% / 22.9%; recurrent erysipelas 6.6% / 13.6% / 16.6%.",
    "Conclusion: inguinofemoral RT is a safe alternative to lymphadenectomy for sentinel-node micrometastases, with little morbidity; RT to 50 Gy alone is not a safe alternative for macrometastases.",
], read=[("eScholarship full text", "https://escholarship.org/content/qt05x5f6cg/qt05x5f6cg.pdf")], tags=["Single-arm phase II"])

GROINSS3 = E("GROINSS-V III / NRG-GY024 (international; NCT05076942)", "chemoradiotherapy instead of lymphadenectomy for sentinel-node macrometastasis (more than 2 mm)", [
    "Single-arm phase II with stopping rules, 157 patients planned: 48-50 Gy to inguinofemoral and external iliac nodes with a boost to the involved groin to an equivalent of 56 Gy, with weekly cisplatin 40 mg/m2. Primary endpoint: groin recurrence in the first 2 years.",
    "Gien LT, Slomovitz B, Van der Zee A, Oonk MH. Phase II activity trial of high-dose radiation and chemosensitization in patients with macrometastatic lymph node spread after sentinel node biopsy in vulvar cancer: GROINSS-V III/NRG-GY024. Int J Gynecol Cancer 2023;33(4):619-622."
    + sp(PL("Phase II activity trial of high-dose radiation and chemosensitization in patients with macrometastatic lymph node spread after sentinel node biopsy in vulvar cancer: GROINSS-V III/NRG-GY024", "Gien", 2023, pmid=36653060, doi="10.1136/ijgc-2022-004122")),
    "Status: protocol paper only; the authors expected accrual to finish and results to be presented by January 2029. No results were found up to December 2026.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10233466/")], tags=["No results yet"])

# ============================================================== adjuvant RT to the nodes

CARE1 = E("AGO-CaRE-1 (Germany; NCT01304667)", "adjuvant groin-directed RT vs no adjuvant RT, node-positive squamous vulvar cancer", [
    "Retrospective cohort, 29 centres, treated 1998-2008; 1249 patients with surgical groin staging, 447 node positive; 244 had adjuvant treatment (206 RT alone, 33 chemoradiotherapy, 5 chemotherapy). Fields: groins and pelvis in 117, groins without pelvis in 66. Median dose 50.4 Gy.",
    "Mahner S, Jueckstock J, Hilpert F, et al. Adjuvant therapy in lymph node-positive vulvar cancer: the AGO-CaRE-1 study. J Natl Cancer Inst 2015;107(3):dju426."
    + sp(PL("Adjuvant therapy in lymph node-positive vulvar cancer: the AGO-CaRE-1 study", "Mahner", 2015, pmid=25618900, doi="10.1093/jnci/dju426")),
    ("Outcomes (groin-directed RT n=183 vs none n=165), median follow-up 39.4 months:", [
        "3-year PFS 39.6% vs 25.9%, unadjusted HR 0.67 (95% CI 0.51-0.88), p=0.004; multivariable HR 0.58 (0.43-0.78), p&lt;0.001.",
        "3-year OS 57.7% vs 51.4%, unadjusted HR 0.79 (0.56-1.11), p=0.17; multivariable HR 0.63 (0.43-0.91), p=0.01; with inverse probability weighting HR 0.67 (0.44-1.00), p=0.05.",
        "PFS by number of positive nodes (multivariable): one node HR 0.88 (0.50-1.56); two nodes 0.31 (0.14-0.71); three nodes 0.40 (0.16-0.98); more than three 0.52 (0.24-1.10). Interaction not significant (p=0.16).",
        "3-year PFS node positive 35.2% vs node negative 75.2%; OS 56.2% vs 90.2%.",
    ]),
    "Recurrences in node-positive patients (n=191) involved the vulva in 134, groin in 64, pelvis in 21 and distant sites in 52.",
    "Conclusion: adjuvant RT directed at the groins was associated with better prognosis in node-positive disease; outcome remained poor compared with node-negative patients, and no significant effect was seen with a single positive node.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4356703")], tags=["Retrospective series"])

NCDB_CRT = E("NCDB 1998-2011 (USA; Gill)", "adjuvant RT with vs without chemotherapy, node-positive vulvar cancer", [
    "Registry analysis, 1797 patients who had surgery and adjuvant RT; 26.3% also had chemotherapy (10.8% in 1998, 41.0% in 2006); 76.6% had one to three involved nodes.",
    "Gill BS, et al. Impact of adjuvant chemotherapy with radiation for node-positive vulvar cancer: a National Cancer Data Base (NCDB) analysis. Gynecol Oncol 2015;137(3):365-372."
    + sp(PL("Impact of adjuvant chemotherapy with radiation for node-positive vulvar cancer: A National Cancer Data Base (NCDB) analysis", "Gill", 2015, pmid=25868965)),
    "Outcomes (with vs without chemotherapy): median OS 44.0 vs 29.7 months, p=0.001; propensity-weighted HR for death 0.62 (95% CI 0.48-0.79), p&lt;0.001.",
    "Conclusion: adding chemotherapy to adjuvant RT was associated with lower mortality. No randomised trial of adjuvant chemoradiotherapy against RT was found.",
], read=[("QxMD abstract", "https://www.qxmd.com/r/25868965")], tags=["Registry analysis", "Abstract only"])

MDACC_IVB = E("MD Anderson: grossly positive pelvic nodes (Thaker)", "definitive or adjuvant (chemo)radiotherapy, stage IVB by pelvic nodes only", [
    "Retrospective, 20 patients; 13 had definitive RT or chemoradiotherapy without node resection.",
    "Thaker NG, Klopp AH, Jhingran A, et al. Survival outcomes for patients with stage IVB vulvar cancer with grossly positive pelvic lymph nodes: time to reconsider the FIGO staging system? Gynecol Oncol 2015;136(2):269-273."
    + sp(PL("Survival outcomes for patients with stage IVB vulvar cancer with grossly positive pelvic lymph nodes: time to reconsider the FIGO staging system?", "Thaker", 2015, pmid=25524458, doi="10.1016/j.ygyno.2014.12.013")),
    "Outcomes: 5-year OS 43% (95% CI 20-64%), disease-specific survival 48%; 11 of 20 recurred, 9 of them in the vulva; no isolated nodal recurrence.",
    "Conclusion: patients with pelvic nodal disease did better than the stage IVB label suggests after RT-based locoregional treatment. In GOG 37 the 15 patients with positive pelvic nodes had a 2-year survival of 23%, as cited in the paper.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4329262")], tags=["Retrospective series"])

# ============================================================== unresectable / definitive chemoradiotherapy

COCHRANE_CRT = E("Cochrane review 2011: chemoradiation for advanced primary vulval cancer", "primary or neoadjuvant chemoradiotherapy vs primary surgery, locally advanced disease", [
    "Systematic review, search to July 2009; one randomised trial (neoadjuvant chemoradiotherapy vs surgery) and two non-randomised studies with multivariate analysis, 141 women in all; all judged at high risk of bias.",
    "Shylasree TS, Bryant A, Howells REJ. Chemoradiation for advanced primary vulval cancer. Cochrane Database Syst Rev 2011;(4):CD003752."
    + sp(PL("Chemoradiation for advanced primary vulval cancer", "Shylasree", 2011, doi="10.1002/14651858.CD003752.pub3")),
    ("Outcomes:", [
        "Randomised trial, neoadjuvant chemoradiotherapy vs surgery: death at 5 years RR 1.29 (95% CI 0.87-1.91).",
        "Non-randomised study of 63 women, primary chemoradiotherapy vs surgery: adjusted HR for death 1.09 (0.37-3.17).",
        "No significant difference in adverse events; quality of life not reported.",
    ]),
    "Conclusion: no significant difference in overall survival or treatment-related adverse events between chemoradiotherapy and primary surgery; the evidence is small, old and at high risk of bias. No later randomised comparison was found.",
], read=[("Cochrane summary", "https://www.cochrane.org/CD003752/GYNAECA_chemoradiation-locally-advanced-vulval-cancer")])

GOG279 = E("NRG/GOG 279 (USA; NCT01595061), figures checked", "weekly cisplatin and gemcitabine with IMRT, unresectable squamous vulvar cancer", [
    "Single-arm phase II, 52 evaluable patients, 2012-2015 and 2016-2020. Cisplatin 40 mg/m2 and gemcitabine 50 mg/m2 weekly, IMRT 64 Gy to the vulva and 50-64 Gy to groins and low pelvis. Primary endpoint: complete pathological response.",
    "Horowitz NS, et al. Phase II trial of cisplatin, gemcitabine, and intensity-modulated radiation therapy for locally advanced vulvar squamous cell carcinoma: NRG Oncology/GOG Study 279. J Clin Oncol 2024;42(16):1914-1921."
    + sp(PL("Phase II Trial of Cisplatin, Gemcitabine, and Intensity-Modulated Radiation Therapy for Locally Advanced Vulvar Squamous Cell Carcinoma: NRG Oncology/GOG Study 279", "Horowitz", 2024, pmid=38574312, doi="10.1200/JCO.23.02235")),
    "Outcomes, median follow-up 51 months: complete pathological response 38/52, 73% (90% CI 61-83%); 12-month PFS 74% (62-83%); 24-month OS 70% (57-79%); medians not reached. No pelvic exenteration was needed.",
    "Toxicity: grade 3 or higher in 85%: leukopenia 52%, neutropenia, thrombocytopenia and anaemia 38% each, radiation dermatitis 35%; dose modification in 65%; one sudden death, judged unlikely to be related.",
    "Conclusion: weekly cisplatin and gemcitabine with IMRT improved complete pathological response compared with earlier GOG trials.",
], read=[("ASCO Post", "https://ascopost.com/articles/2024/04-april/cisplatin-gemcitabine-and-imrt-in-locally-advanced-vulvar-cancer/"),
         ("NRG study summary", "https://www.nrgoncology.org/wp-content/uploads/2025/12/GOG-0279-Study-Summary-Results-final-12.24.25.pdf")],
   tags=["Single-arm phase II"])

PEMBRO_CRT = E("Pembrolizumab with cisplatin-IMRT (USA; NCT04430699)", "unresectable vulvar cancer", [
    "Single-arm phase II, 24 patients. Definitive IMRT (median 68.4 Gy to the primary, 45 Gy to the elective volume) with weekly cisplatin 40 mg/m2 and pembrolizumab 200 mg every 3 weeks, then maintenance to cycle 12. Primary endpoint: objective response.",
    "Yeku OO, Russo AL, Bregar A, et al. Primary results of a phase 2 study of cisplatin-sensitized radiation therapy and pembrolizumab for unresectable vulvar cancer. J Clin Oncol 2025;43(suppl 16):5511."
    + sp(PL("Primary results of a phase 2 study of cisplatin-sensitized radiation therapy and pembrolizumab for unresectable vulvar cancer", "Yeku", 2025, doi="10.1200/JCO.2025.43.16_suppl.5511")),
    "Outcomes: objective response 75%, complete response 37.5%; 6-month recurrence-free survival 70% (95% CI 48-85%).",
    "Toxicity: grade 3-4 anaemia 33%, neutropenia 17%, diarrhoea 17%, acute kidney injury 8%; immune-related grade 3-4 diarrhoea 8%.",
    "Conclusion: the trial met its response endpoint. Survival has not been reported in full.",
], read=[("OncLive, ASCO 2025", "https://www.onclive.com/view/pembrolizumab-plus-chemoradiation-hits-orr-end-point-in-unresectable-vulvar-cancer")],
   tags=["Single-arm phase II", "Congress report only"])

GEMELLI_P16 = E("Gemelli, Rome 2016-2024 (Federico)", "p16-positive vs p16-negative, stage II-IV squamous cancer treated with upfront chemoradiotherapy", [
    "Retrospective, 61 patients (22 p16 positive, 39 negative); definitive 60-70 Gy to gross disease and 45 Gy elective in 53, neoadjuvant 45-50 Gy in 8; mostly weekly cisplatin. Median follow-up 18 months.",
    "Federico A, Fragomeni SM, Lancellotta V, et al. p16(INK4a) immunohistochemical expression is a strong predictor of treatment response and survival in patients with locally advanced squamous cell vulvar cancer undergoing upfront chemoradiotherapy. J Gynecol Oncol 2026;37(6):e137."
    + sp(PL("p16(INK4a) immunohistochemical expression is a strong predictor of treatment response and survival in patients with locally advanced squamous cell vulvar cancer undergoing upfront chemoradiotherapy", "Federico", 2026, doi="10.3802/jgo.2026.37.e137")),
    ("Outcomes (p16 positive vs negative):", [
        "Complete clinical response 68.2% vs 17.9%; adjusted OR 7.0 (95% CI 2.0-24.9), p=0.003.",
        "3-year locoregional control 80.4% vs 17.3%, adjusted HR for failure 0.09 (0.02-0.40); 3-year PFS 60.4% vs 12.6%, HR 0.15 (0.06-0.40); 3-year OS 64.9% vs 19.5%, HR 0.16 (0.06-0.42); all p&lt;0.001.",
    ]),
    "Conclusion: p16 predicted response, locoregional control and survival after chemoradiotherapy; p16-negative tumours often relapsed in the vulva even after a complete clinical response (6 of 7).",
], read=[("JGO article page", "https://ejgo.org/DOIx.php?id=10.3802%2Fjgo.2026.37.e137")], tags=["Retrospective series"])

# ============================================================== systemic therapy

IO_META = E("Meta-analysis of immunotherapy in advanced vulvar cancer (Maiorano 2025)", "checkpoint inhibitors, single-arm trials", [
    "Six non-randomised trials, 181 patients, search January 2015 to May 2025.",
    "Maiorano MFP, Loizzi V, Cormio G, Maiorano BA. Immunotherapy and advanced vulvar cancer: a systematic review and meta-analysis of survival and safety outcomes. Cancers 2025;17(14):2392."
    + sp(PL("Immunotherapy and Advanced Vulvar Cancer: A Systematic Review and Meta-Analysis of Survival and Safety Outcomes", "Maiorano", 2025, doi="10.3390/cancers17142392")),
    ("Pooled results:", [
        "Objective response, single agent 11% (95% CI 6-18%, I2 0%, 3 studies, 124 patients); all studies 21% (6-53%, I2 86%), a figure raised by the trial that added pembrolizumab to chemoradiotherapy.",
        "Median PFS 2.2 months (1.72-2.74); median OS 6.4 months (0.68-10.16). Grade 3 or higher adverse events 23% (10-45%).",
        "Single trials, response: KEYNOTE-028 6% (n=18), PEVOsq pembrolizumab with vorinostat 18.8% (n=17), CheckMate 358 nivolumab 1 of 5, SWOG S1609 ipilimumab with nivolumab 3 of 16.",
    ]),
    "Conclusion: modest activity as single agents, with combinations under study. No randomised trial of systemic therapy in advanced or recurrent vulvar cancer was found.",
], read=[("MDPI full text", "https://www.mdpi.com/2072-6694/17/14/2392")], tags=["No randomised trials included"])

# ============================================================== vulvar HSIL

PITVIN = E("PITVIN (Austria; NCT01861535)", "primary topical imiquimod vs surgery, vulvar HSIL (usual-type VIN)", [
    "Randomised phase III non-inferiority, 2013-2020, 107 evaluable (54 imiquimod, 53 surgery). Imiquimod escalated to three times weekly for 4-6 months; surgery was excision or ablation. Primary endpoint: complete clinical response at 6 months, margin 20%.",
    "Trutnovsky G, et al. Topical imiquimod versus surgery for vulvar intraepithelial neoplasia: a multicentre, randomised, phase 3, non-inferiority trial. Lancet 2022;399(10337):1790-1798."
    + sp(PL("Topical imiquimod versus surgery for vulvar intraepithelial neoplasia: a multicentre, randomised, phase 3, non-inferiority trial", "Trutnovsky", 2022, pmid=35483400, doi="10.1016/S0140-6736(22)00469-X")),
    ("Outcomes (imiquimod vs surgery):", [
        "Complete response, per protocol 37/46 (80%) vs 41/52 (79%), non-inferiority p=0.0056.",
        "Intention to treat 39/54 (72%) vs 42/53 (79%), non-inferiority p=0.065 (not shown).",
        "HPV positive at 6 months 33% vs 26%, p=0.43.",
    ]),
    "Toxicity: more erosion, erythema and fatigue with imiquimod, more early pain and analgesic use after surgery; no difference in psychosexual distress.",
    "Conclusion: imiquimod was a safe and effective alternative to surgery and can be considered as first-line treatment for vulvar HSIL.",
], read=[("ASCO Post", "https://ascopost.com/issues/june-10-2022/topical-imiquimod-vs-surgery-for-vulvar-high-grade-squamous-intraepithelial-neoplasia/")],
   tags=["Figures from a secondary report"])

# ============================================================== added in the second pass: nodes

GROINSS1_LT = E("GROINSS-V I, long-term follow-up (international)", "sentinel node biopsy, unifocal squamous vulvar cancer below 4 cm; 10-year results of the study described below", [
    "Prospective observational study, 377 patients; full lymphadenectomy omitted when the sentinel node was negative. Median follow-up 105 months.",
    "te Grootenhuis NC, van der Zee AGJ, van Doorn HC, et al. Sentinel nodes in vulvar cancer: long-term follow-up of the GROningen INternational Study on Sentinel nodes in Vulvar cancer (GROINSS-V) I. Gynecol Oncol 2016;140(1):8-14."
    + sp(PL("Sentinel nodes in vulvar cancer: Long-term follow-up of the GROningen INternational Study on Sentinel nodes in Vulvar cancer (GROINSS-V) I", "te Grootenhuis", 2016, pmid=26428940)),
    ("Outcomes (sentinel node negative vs positive):", [
        "Local recurrence at 5 years 24.6% vs 33.2% and at 10 years 36.4% vs 46.4%, p=0.03; all patients 27.2% and 39.5%.",
        "Isolated groin recurrence at 5 years 2.5% vs 8.0%.",
        "10-year disease-specific survival 91% vs 65%, p&lt;0.0001; 90% without and 69% with a local recurrence, p&lt;0.0001.",
    ]),
    "Conclusion: local recurrences keep occurring for at least 10 years after treatment, including in sentinel-node negative patients, and are associated with lower disease-specific survival.",
], read=[("Erasmus University record", "https://pure.eur.nl/en/publications/sentinel-nodes-in-vulvar-cancer-long-term-follow-up-of-the-gronin/"),
         ("BVS abstract", "https://pesquisa.bvsalud.org/perinatal/resource/es/mdl-26428940")], tags=["Abstract only"])

SLN_META = E("Meta-analysis of sentinel node biopsy (Meads 2014)", "accuracy of 99mTc and/or blue dye sentinel node biopsy, mostly stage IB-II vulvar cancer", [
    "Systematic review to October 2013, 29 studies, 1779 women; no randomised comparison of sentinel node biopsy with lymphadenectomy.",
    "Meads C, Sutton AJ, Rosenthal AN, et al. Sentinel lymph node biopsy in vulval cancer: systematic review and meta-analysis. Br J Cancer 2014;110(12):2837-2846."
    + sp(PL("Sentinel lymph node biopsy in vulval cancer: systematic review and meta-analysis", "Meads", 2014, pmid=24867697, doi="10.1038/bjc.2014.205")),
    ("Pooled results:", [
        "Detection 94.0% with 99mTc, 68.7% with blue dye, 97.7% with both.",
        "Against lymphadenectomy (99mTc and blue dye, ultrastaging, immunohistochemistry): sensitivity 95% (95% CI 92-98%), negative predictive value 97.9%.",
        "Against clinical follow-up of node-negative patients: sensitivity 91% (85-95%), negative predictive value 95.6%.",
    ]),
    "Conclusion: highly accurate in selected patients within a rigorous protocol; patients choose between a slightly higher groin recurrence rate and the greater morbidity of lymphadenectomy.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4056048")], tags=["No randomised trials included"])

ADJ_SR = E("Systematic review of adjuvant groin RT (Ferrari 2024)", "adjuvant RT vs other or no treatment after surgery, groin-node positive vulvar cancer", [
    "Systematic review; only one eligible randomised trial (GOG 37, 114 patients), so nothing was pooled.",
    "Ferrari F, Ismail L, Sabbagh A, et al. Adjuvant radiotherapy for groin node metastases following surgery for vulvar cancer: a systematic review. Oncol Rev 2024;18:1389035."
    + sp(PL("Adjuvant Radiotherapy for Groin Node Metastases Following Surgery for Vulvar Cancer: A Systematic Review", "Ferrari", 2024, doi="10.3389/or.2024.1389035")),
    "Outcomes in the single trial (RT vs pelvic lymphadenectomy) at 6 years: groin recurrence 5.3% vs 24.1%; recurrence-free survival 59% vs 48%; cancer-related death 29% vs 51% (low certainty); OS 51% vs 41%, not significant (very low certainty).",
    "Conclusion: the evidence for adjuvant RT to inguinal node metastases is of very low quality, and further randomised trials are needed.",
], read=[("Frontiers full text", "https://frontiersin.org/articles/10.3389/or.2024.1389035/full")])

# ============================================================== added in the second pass: randomised surgical trials

GOG195 = E("GOG 195 (USA; NCT00028951)", "VH fibrin sealant with sutured closure vs sutured closure alone, inguinal lymphadenectomy in vulvar cancer", [
    "Randomised phase III, 150 patients enrolled, 137 evaluable for lymphoedema (67 sutured closure, 70 sealant). Primary question: lymphoedema.",
    "Carlson JW, Kauderer J, Walker JL, et al. A randomized phase III trial of VH fibrin sealant to reduce lymphedema after inguinal lymph node dissection: a Gynecologic Oncology Group study. Gynecol Oncol 2008;110(1):76-82."
    + sp(PL("A randomized phase III trial of VH fibrin sealant to reduce lymphedema after inguinal lymph node dissection: a Gynecologic Oncology Group study", "Carlson", 2008, doi="10.1016/j.ygyno.2008.03.005")),
    ("Outcomes (sealant vs sutured closure alone):", [
        "Grade 2-3 lymphoedema 60% (42/70) vs 67% (45/67), p=0.48.",
        "Any complication 59% (41/69) vs 61% (43/70); vulvar infection 23/69 vs 10/70, p=0.0098.",
    ]),
    "Conclusion: fibrin sealant did not reduce lymphoedema and was followed by more vulvar infections. Lymphoedema was associated with inguinal infection.",
], read=[("Bavarian library record (abstract)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_69274438")], tags=["Abstract only"])

# ============================================================== added in the second pass: margins and adjuvant vulvar RT

MARGIN_META = E("Meta-analysis of margin distance (Nooij 2016)", "histological margin below 8 mm vs 8 mm or more, squamous vulvar cancer", [
    "Meta-analysis of 10 studies, with a separate single-centre cohort of 148 patients treated 2000-2012.",
    "Nooij LS, et al. Tumour-free margins in vulvar squamous cell carcinoma: does distance really matter? Eur J Cancer 2016;65:139-149."
    + sp(PL("Tumour-free margins in vulvar squamous cell carcinoma: Does distance really matter?", "Nooij", 2016, pmid=27497345)),
    ("Outcomes:", [
        "Pooled risk ratio for local recurrence, below 8 mm vs 8 mm or more: 1.99 (95% CI 1.13-3.51), p=0.02.",
        "Own cohort: no clear difference in 2-year local recurrence between the two groups, but 40% of the below-8-mm group had additional treatment. Only a tumour-positive margin was an independent risk factor (HR printed as 0.21, 95% CI 0.08-0.55, direction not explained in the abstract).",
    ]),
    "Conclusion: a margin below 8 mm carried a higher pooled risk, but the cohort did not support the 8 mm cut-off itself. The 0% vs 48% figures from UCLA in the original text come from 135 patients treated 1957-1985.",
], read=[("BVS abstract", "https://pesquisa.bvsalud.org/perinatal/resource/es/mdl-27497345")], tags=["No randomised trials included", "Abstract only"])

NCDB_DOSE = E("NCDB 1998-2012 (USA; Chapman)", "adjuvant RT vs none and dose-response, margin-positive squamous vulvar cancer", [
    "Registry analysis, 3075 patients with positive margins after surgery; 35.3% had adjuvant RT, median 54.0 Gy. Median follow-up 36.4 months; 4-month landmark analysis.",
    "Chapman BV, Gill BS, Viswanathan AN, et al. Adjuvant radiation therapy for margin-positive vulvar squamous cell carcinoma: defining the ideal dose-response using the National Cancer Data Base. Int J Radiat Oncol Biol Phys 2017;97(1):107-117."
    + sp(PL("Adjuvant Radiation Therapy for Margin-Positive Vulvar Squamous Cell Carcinoma: Defining the Ideal Dose-Response Using the National Cancer Data Base", "Chapman", 2017, pmid=27843030, doi="10.1016/j.ijrobp.2016.09.023")),
    ("Outcomes:", [
        "3-year OS with vs without RT 67.4% vs 58.5%, p&lt;0.001.",
        "Unadjusted 3-year OS by dose: 30-45 Gy 54.3%, 45.1-53.9 Gy 55.7%, 54-59.9 Gy 70.1%, 60 Gy or more 65.3%.",
        "Adjusted HR for death against 30-45 Gy: 45.1-53.9 Gy 0.94 (p=0.37), 54-59.9 Gy 0.75 (p=0.024), 60 Gy or more 0.71 (p=0.015); 60 Gy or more vs 54-59.9 Gy 0.95 (p=0.78).",
    ]),
    "Conclusion: adjuvant RT was associated with better survival, with the largest association from 54 Gy and no further gain above 60 Gy.",
], read=[("Drexel University record", "https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Adjuvant-Radiation-Therapy-for-Margin-Positive-Vulvar/991021897374304721")], tags=["Registry analysis", "Abstract only"])

IGNATOV = E("German register (Ignatov 2016)", "adjuvant vulvar RT vs none by margin status", [
    "Retrospective multicentre register, 257 patients with primary squamous vulvar cancer; 192 with negative and 65 with close or positive margins.",
    "Ignatov T, Eggemann H, Burger E, et al. Adjuvant radiotherapy for vulvar cancer with close or positive surgical margins. J Cancer Res Clin Oncol 2016;142:489-495."
    + sp(PL("Adjuvant radiotherapy for vulvar cancer with close or positive surgical margins", "Ignatov", 2016, doi="10.1007/s00432-015-2060-9")),
    "Outcomes: 5-year OS 66.1% with negative and 49.2% with close or positive margins; with close or positive margins 67.6% after vulvar RT vs 29% without, adjusted HR 0.36 (95% CI 0.14-0.94), p=0.038. No association with survival when margins were negative.",
    "Conclusion: vulvar RT was associated with better survival only in patients with close or positive margins.",
], read=[("Springer abstract", "https://link.springer.com/10.1007/s00432-015-2060-9")], tags=["Retrospective series", "Abstract only"])

BEDELL = E("University of Minnesota (Bedell 2019)", "re-excision or vulvar RT vs no further treatment, stage I with positive or close margins", [
    "Retrospective, 150 stage I patients 1995-2017; 47 had positive (10) or close, below 8 mm (37) margins; 17 had re-excision, 4 vulvar RT and 26 no further treatment.",
    "Bedell SM, Hedberg C, Griffin A, et al. Role of adjuvant radiation or re-excision for early stage vulvar squamous cell carcinoma with positive or close surgical margins. Gynecol Oncol 2019;154(2):276-279."
    + sp(PL("Role of adjuvant radiation or re-excision for early stage vulvar squamous cell carcinoma with positive or close surgical margins", "Bedell", 2019, pmid=31171409, doi="10.1016/j.ygyno.2019.05.028")),
    "Outcomes (further treatment vs none): 2-year recurrence 4.8% vs 11.5%, p=0.62; adjusted HR for recurrence or death 0.29 (95% CI 0.04-1.9), p=0.20.",
    "Conclusion: no improvement in recurrence-free or overall survival was seen; the numbers are too small to exclude one.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6693939")], tags=["Retrospective series"])

# ============================================================== added in the second pass: definitive treatment

MANEO = E("Maneo 2003 (Italy)", "neoadjuvant chemoradiotherapy (5-FU, mitomycin C) then surgery vs primary surgery, operable advanced vulvar cancer; the only randomised trial", [
    "Randomised, 68 patients, 65 analysed (28 chemoradiotherapy, 37 surgery); median follow-up 40 months. Published only as a congress abstract; figures as obtained from the author by the Cochrane reviewers. RT and drug doses not given. 15 of 37 in the surgery arm had adjuvant RT.",
    "Maneo A, Landoni F, Colombo A, et al. Randomised study between neoadjuvant chemoradiotherapy and primary surgery for the treatment of advanced vulval cancer. Int J Gynecol Cancer 2003;13(suppl 1):6, abstract PL19.",
    ("Outcomes (chemoradiotherapy vs surgery):", [
        "Death at 5 years 20/28 vs 19/37; RR 1.39 (95% CI 0.94-2.06) in the full review, not significant (the plain summary of the review prints 1.29, 0.87-1.91).",
        "Surgery was feasible in 24 of 28; recurrences 13 vs 17; surgical morbidity 13/24 vs 17/37, RR 1.18 (0.71-1.96).",
    ]),
    "Conclusion: no benefit of neoadjuvant chemoradiotherapy over primary surgery was shown.",
], read=[("Cochrane review CD003752, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/pmid/21491387")], tags=["Congress report only"])

DUTCH_CRT = E("Dutch multicentre phase II (van Triest 2021)", "definitive RT with capecitabine, locally advanced squamous vulvar cancer", [
    "Prospective single-arm phase II, 52 patients at 10 centres 2007-2019. Planned tumour dose 64.8 Gy with capecitabine; 92% had full-dose RT and 69% full-dose capecitabine. Median follow-up 35 months.",
    "van Triest B, Rasing M, van der Velden J, et al. Phase II study of definitive chemoradiation for locally advanced squamous cell cancer of the vulva: an efficacy study. Gynecol Oncol 2021;163(1):117-124."
    + sp(PL("Phase II study of definitive chemoradiation for locally advanced squamous cell cancer of the vulva: An efficacy study", "van Triest", 2021, pmid=34301412, doi="10.1016/j.ygyno.2021.07.020")),
    "Outcomes: local clinical complete response at 12 weeks 62%, persisting at 2 years in 42%; regional control 75% at 12 weeks and 58% at 2 years; PFS 58%, 51% and 45% and OS 76%, 66% and 52% at 1, 2 and 5 years.",
    "Toxicity: acute grade 3 or higher skin or mucosa 54%, pain 37%; late grade 3 or higher skin or mucosa 10%, fibrosis 4%, gastrointestinal incontinence 4%, stress fracture or osteoradionecrosis 4%. Extensive surgery with a stoma in 17%.",
    "Conclusion: definitive chemoradiotherapy was feasible and active, with considerable acute skin toxicity.",
], read=[("Leiden University record", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3278818")], tags=["Single-arm phase II", "Abstract only"])

NCDB_DEF = E("NCDB: definitive RT, chemotherapy and surgery (Rao 2017; Natesan 2017)", "definitive chemoradiotherapy vs RT alone; primary vs preoperative (chemo)radiotherapy", [
    "Rao YJ, Chin RI, Hui C, et al. Improved survival with definitive chemoradiation compared to definitive radiation alone in squamous cell carcinoma of the vulva: a review of the National Cancer Database. Gynecol Oncol 2017;146(3):572-579."
    + sp(PL("Improved survival with definitive chemoradiation compared to definitive radiation alone in squamous cell carcinoma of the vulva: A review of the National Cancer Database", "Rao", 2017, pmid=28662775)),
    "1352 patients, median dose 59.4 Gy; chemoradiotherapy (999) vs RT alone (353): 5-year OS 49.9% vs 27.4%, p&lt;0.001; adjusted HR 0.76 (95% CI 0.63-0.91), p=0.003; propensity matched HR 0.78 (0.63-0.97), p=0.023.",
    "Natesan D, Hong JC, Foote J, et al. Primary versus preoperative radiation for locally advanced vulvar cancer. Int J Gynecol Cancer 2017;27(4):794-804."
    + sp(PL("Primary Versus Preoperative Radiation for Locally Advanced Vulvar Cancer", "Natesan", 2017, doi="10.1097/IGC.0000000000000938")),
    "2046 patients; primary (1407) vs preoperative (chemo)radiotherapy then surgery (639): 3-year OS 41.7% vs 57.1%, p&lt;0.001; no significant difference when the primary dose was above 55 Gy, HR 1.139 (0.969-1.338), p=0.12.",
    "Conclusion: concurrent chemotherapy was associated with longer survival; primary treatment above 55 Gy was not clearly worse than preoperative treatment and surgery. Selection bias applies to both.",
], read=[("PubMed abstract (Rao)", "https://www.pubmed.gov/28662775/"), ("Duke record (Natesan)", "https://scholars.duke.edu/publication/1243771")], tags=["Registry analysis", "Abstract only"])

JGOG = E("JGOG survey, Japan 2001-2010 (Okonogi 2024)", "definitive chemoradiotherapy vs RT alone", [
    "Retrospective multicentre survey, 172 patients (55 chemoradiotherapy, 117 RT alone); median follow-up 16.8 months.",
    "Okonogi N, Tsuchida K, Ando K, et al. Significance of definitive concurrent chemoradiotherapy for vulvar cancer: a Japanese Gynecologic Oncology Group nationwide survey study. Jpn J Radiol 2024;42(7):777-784."
    + sp(PL("Significance of definitive concurrent chemoradiotherapy for vulvar cancer: a Japanese Gynecologic Oncology Group nationwide survey study", "Okonogi", 2024, doi="10.1007/s11604-024-01557-9")),
    "Outcomes (chemoradiotherapy vs RT alone): 2-year OS 67.1% vs 50.2%, 5-year 48.2% vs 27.2%, p=0.062; adjusted HR for RT alone 1.94 (95% CI 1.19-3.16), p=0.008; stage III p=0.013. No difference by dose below vs from 60 Gy (p=0.65).",
    "Conclusion: chemoradiotherapy was associated with better survival, mainly in stage III. Local control and toxicity could not be assessed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11217082")], tags=["Retrospective series"])

HPV_META = E("Meta-analysis of HPV/p16 status and RT (Li 2024)", "HPV-associated vs HPV-independent vulvar cancer treated with RT", [
    "12 retrospective studies; the paper gives 3967 patients in all.",
    "Li W, Zhai L, Zhu Y, et al. Review effects of radiation treatment on HPV-related vulvar cancer: a meta-analysis and systematic review. Front Oncol 2024;14:1400047."
    + sp(PL("Review effects of radiation treatment on HPV-related vulvar cancer: a meta-analysis and systematic review", "Li", 2024, doi="10.3389/fonc.2024.1400047")),
    ("Pooled results (HPV-associated vs independent):", [
        "5-year OS HR 0.71 (95% CI 0.54-0.93), p=0.01, 9 studies; 5-year PFS HR 0.31 (0.22-0.45), 4 studies; 5-year disease-free survival HR 0.81 (0.64-1.03), p=0.09, 6 studies (the abstract prints 0.75, 0.58-0.97, with the same p).",
        "Complete response OR 4.02 (1.87-8.61), 2 studies; in-field relapse HR 0.21 (0.10-0.42), 3 studies.",
    ]),
    "Conclusion: HPV-associated tumours appear more sensitive to RT. The pooled studies are small and retrospective, and the paper contains internal inconsistencies (it calls the disease-free survival result significant although the interval crosses 1).",
], read=[("Frontiers full text", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2024.1400047/full")], tags=["No randomised trials included"])

# ============================================================== added in the second pass: vulvar HSIL

COCHRANE_VIN = E("Cochrane review 2016: usual-type VIN", "medical and surgical treatments of vulvar HSIL", [
    "Systematic review to September 2015: 6 randomised trials (327 women) and 5 non-randomised studies (648 women).",
    "Lawrie TA, Nordin A, Chakrabarti M, Bryant A, Kaushik S, Pepas L. Medical and surgical interventions for the treatment of usual-type vulval intraepithelial neoplasia. Cochrane Database Syst Rev 2016;(1):CD011837."
    + sp(PL("Medical and surgical interventions for the treatment of usual-type vulval intraepithelial neoplasia", "Lawrie", 2016, pmid=26728940, doi="10.1002/14651858.CD011837.pub2")),
    ("Randomised comparisons:", [
        "Imiquimod vs placebo (3 trials, 104 women): response at 5-6 months RR 11.95 (95% CI 3.21-44.51); complete response RR 14.40 (2.97-69.80); response at 12 months RR 9.10 (2.38-34.77, one trial). Progression to cancer at 12 months 1/24 vs 2/23.",
        "Cidofovir vs imiquimod (1 trial, 180 women): complete response 46% vs 45%, RR 1.00 (0.73-1.37).",
        "Laser vs ultrasonic surgical aspiration (1 trial, 30 women): recurrence RR 1.53 (0.56-4.15).",
    ]),
    "Conclusion: imiquimod and cidofovir are active; after surgery about half have a recurrence at one year, with little difference between excision and laser in non-randomised studies. The review predates PITVIN.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6457805")])

RT3VIN = E("RT3VIN (UK)", "topical cidofovir vs imiquimod, vulvar HSIL (VIN 3)", [
    "Randomised, open-label phase II, 180 patients (89 cidofovir, 91 imiquimod); each arm tested against a response threshold, not compared head to head.",
    "Tristram A, Hurt CN, Madden T, et al. Activity, safety, and feasibility of cidofovir and imiquimod for treatment of vulval intraepithelial neoplasia (RT3VIN): a multicentre, open-label, randomised, phase 2 trial. Lancet Oncol 2014;15(12):1361-1368."
    + sp(PL("Activity, safety, and feasibility of cidofovir and imiquimod for treatment of vulval intraepithelial neoplasia (RT3VIN): a multicentre, open-label, randomised, phase 2 trial", "Tristram", 2014, pmid=25304851, doi="10.1016/S1470-2045(14)70456-5")),
    "Hurt CN, Jones SEF, Madden TA, et al. Recurrence of vulval intraepithelial neoplasia following treatment with cidofovir or imiquimod: results from a multicentre, randomised, phase II trial (RT3VIN). BJOG 2018;125(9):1171-1177."
    + sp(PL("Recurrence of vulval intraepithelial neoplasia following treatment with cidofovir or imiquimod: results from a multicentre, randomised, phase II trial (RT3VIN)", "Hurt", 2018, doi="10.1111/1471-0528.15124")),
    ("Outcomes (cidofovir vs imiquimod):", [
        "Complete response 46% (41/89, 90% CI 37.0-55.3) vs 46% (42/91, 37.2-55.3).",
        "Complete responders still free of VIN at 18 months 94.0% (95% CI 78.2-98.5) vs 71.6% (52.0-84.3); HR imiquimod vs cidofovir 3.46 (0.95-12.6), p=0.059. No cancer was found.",
    ]),
    "Toxicity: grade 3 or higher 37% vs 46%.",
    "Conclusion: both were active, safe and feasible; responses may last longer after cidofovir.",
], read=[("Southampton record (2014)", "https://eprints.soton.ac.uk/370459"), ("PMC full text (2018)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6055842")], tags=["Randomised phase II"])

# ============================================================== added in the second pass: nodal imaging, bulky nodes, surgical trials

IMAGING = E("Meta-analyses of groin imaging (Triumbari 2021, PET; Verri 2022, ultrasound)", "accuracy for groin node metastasis in vulvar cancer", [
    "Triumbari EKA, de Koster EJ, Rufini V, et al. 18F-FDG PET and 18F-FDG PET/CT in vulvar cancer: a systematic review and meta-analysis. Clin Nucl Med 2021;46(2):125-132."
    + sp(PL("18F-FDG PET and 18F-FDG PET/CT in Vulvar Cancer: A Systematic Review and Meta-analysis", "Triumbari", 2021, doi="10.1097/RLU.0000000000003411")),
    "PET or PET/CT, per groin (5 studies, 245 groins): sensitivity 0.76 (95% CI 0.57-0.94), specificity 0.88 (0.82-0.94), negative predictive value 0.92 (0.86-0.97). Per patient (4 studies, 72 patients): sensitivity 0.70 (0.44-0.95), specificity 0.90.",
    "Verri D, Moro F, Fragomeni SM, et al. The role of ultrasound in the evaluation of inguinal lymph nodes in patients with vulvar cancer: a systematic review and meta-analysis. Cancers 2022;14(13):3082."
    + sp(PL("The Role of Ultrasound in the Evaluation of Inguinal Lymph Nodes in Patients with Vulvar Cancer: A Systematic Review and Meta-Analysis", "Verri", 2022, doi="10.3390/cancers14133082")),
    "Ultrasound (8 studies, 437 women, 914 groins): sensitivity 0.85 (95% CI 0.81-0.89), specificity 0.86 (0.81-0.91), positive predictive value 0.65 (0.54-0.79), negative predictive value 0.92 (0.91-0.94).",
    "Conclusion: neither method excludes groin metastasis well enough to replace surgical or sentinel node staging.",
], read=[("Leiden University record (PET)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3277482"),
         ("PMC full text (ultrasound)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9265034/")], tags=["No randomised trials included"])

DEBULK = E("Amsterdam (Fons 2023)", "removal of enlarged nodes only vs complete inguinofemoral lymphadenectomy, both followed by RT", [
    "Retrospective comparison with matched historical controls, 40 debulking and 37 lymphadenectomy; median follow-up 31.5 months.",
    "Fons G, Thuijs NB, Tjiong M, Stalpers LJA, van der Velden J. Selective removal of only clinically suspicious positive lymph nodes instead of a complete inguino-femoral lymph node dissection in squamous cell carcinoma of the vulva. Cancers 2023;15(15):3844."
    + sp(PL("Selective Removal of Only Clinically Suspicious Positive Lymph Nodes Instead of a Complete Inguino-Femoral Lymph Node Dissection in Squamous Cell Carcinoma of the Vulva", "Fons", 2023, doi="10.3390/cancers15153844")),
    "Outcomes (debulking vs lymphadenectomy): 5-year groin recurrence-free survival 80.6% vs 79.4%, p=0.42; 5-year OS 29.4% vs 23.8%, p=0.29; adjusted HR for disease-specific death 0.45 (95% CI 0.15-1.29), p=0.14.",
    "Conclusion: groin control and survival were similar after debulking and RT. No randomised comparison was found.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10417699")], tags=["Retrospective series"])

SEER_RT = E("SEER 2004-2013 (Xanthopoulos 2018) and NCDB (Rydzewski 2018)", "adjuvant RT vs none by number of positive groin nodes", [
    "Registry analyses. SEER: 694 women (488 with RT, 206 without), median follow-up 36 months. NCDB: 2779 women with positive inguinal nodes.",
    "Xanthopoulos EP, Grover S, Puri PM, et al. Survival benefit of adjuvant radiation therapy in node-positive vulvar cancer. Am J Clin Oncol 2018;41(9):845-850."
    + sp(PL("Survival Benefit of Adjuvant Radiation Therapy in Node-positive Vulvar Cancer", "Xanthopoulos", 2018, doi="10.1097/COC.0000000000000393")),
    "Rydzewski NR, Kanis MJ, Donnelly ED, et al. Role of adjuvant external beam radiotherapy and chemotherapy in one versus two or more node-positive vulvar cancer: a National Cancer Database study. Radiother Oncol 2018;129(3):534-539."
    + sp(PL("Role of adjuvant external beam radiotherapy and chemotherapy in one versus two or more node-positive vulvar cancer: A National Cancer Database study", "Rydzewski", 2018, pmid=29631932)),
    ("Outcomes (RT vs none):", [
        "SEER, median OS: all node positive 54 vs 24 months, p&lt;0.01; one node not reached vs 39 months, p&lt;0.01; two or more nodes 26 vs 16 months, p&lt;0.01.",
        "NCDB, HR for death with RT: one node 0.81 (p=0.027), two or more nodes 0.59 (p&lt;0.001). Adding chemotherapy to RT: one node 0.93 (p=0.61), two or more nodes 0.79 (p=0.022).",
    ]),
    "Conclusion: RT was associated with longer survival also with a single positive node, whereas chemotherapy was associated with a gain only with two or more. GOG 37 and AGO-CaRE-1 could not show a benefit with one node.",
], read=[("MD Anderson record (SEER)", "https://mdanderson.elsevierpure.com/en/publications/survival-benefit-of-adjuvant-radiation-therapy-in-node-positive-v"),
         ("Weill Cornell record (NCDB)", "https://vivo.weill.cornell.edu/display/pubid29631932")], tags=["Registry analysis", "Abstract only"])

LIGASURE = E("MAMBO-IC (Netherlands; ISRCTN15057626)", "vessel sealing (LigaSure) vs conventional inguinofemoral lymphadenectomy", [
    "Randomised by groin within each patient, 2 centres, 20 patients (40 groins). Primary endpoint: wound breakdown, infection or lymphocele within 8 weeks.",
    "Pouwer AW, Arts HJ, Koopmans CM, et al. Reduced morbidity by using LigaSure compared to conventional inguinofemoral lymphadenectomy in vulvar cancer patients: a randomized controlled trial. Surg Oncol 2020;35:149-155."
    + sp(PL("Reduced morbidity by using LigaSure compared to conventional inguinofemoral lymphadenectomy in vulvar cancer patients: A randomized controlled trial", "Pouwer", 2020, pmid=32877884, doi="10.1016/j.suronc.2020.08.011")),
    "Outcomes (LigaSure vs conventional): one or more complications per groin 29% (95% CI 13-52) vs 70% (47-85); risk difference 41% (19-62), p&lt;0.001.",
    "Conclusion: fewer short-term complications with LigaSure in a very small trial. Lymphoedema was not assessed.",
], read=[("CORE full text", "https://core.ac.uk/download/519038507.pdf"), ("ISRCTN record", "https://www.isrctn.com/pdf/15057626")])

STOCKINGS = E("Compression stockings after groin dissection (UK; Sawan 2009)", "graduated compression stockings for 6 months with best supportive care vs best supportive care", [
    "Randomised feasibility trial, 14 patients having inguinofemoral lymphadenectomy for vulvar cancer.",
    "Sawan S, Mugnai R, de Barros Lopes A, Hughes A, Edmondson RJ. Lower-limb lymphedema and vulval cancer: feasibility of prophylactic compression garments and validation of leg volume measurement. Int J Gynecol Cancer 2009;19(9):1649-1654."
    + sp(PL("Lower-limb lymphedema and vulval cancer: feasibility of prophylactic compression garments and validation of leg volume measurement", "Sawan", 2009, pmid=19955953)),
    "Outcomes (stockings vs control): mean leg volume increase 607 vs 953 mL, p=0.010; fewer leg symptoms at 3 months, p=0.031; no difference in clinically significant lymphoedema, wound complications or quality of life.",
    "Conclusion: feasible, with less leg swelling, but too small to show a clinical effect.",
], read=[("IJGC abstract", "https://ijgc.bmj.com/content/19/9/1649")], tags=["Abstract only"])

# ============================================================== added in the second pass: HPV vaccination after HSIL

VIVA = E("VIVA (USA; NCT03051516)", "nonavalent HPV vaccine vs placebo after treatment of anal or vulvar HSIL", [
    "Randomised, double-blind; 187 enrolled (104 anal, 83 vulvar HSIL), 185 in the final intention-to-treat analysis (91 vaccine, 94 placebo). Doses at months 0, 2 and 6. Stopped early for futility.",
    "Nonavalent HPV vaccine to prevent recurrent anal or vulvar high-grade squamous intraepithelial lesions (VIVA trial): a randomized, double-blind, placebo-controlled trial. Int J Cancer 2026 (authors and pages not shown in the source read).",
    "First report: Stankiewicz Karita HC, Magaret A, Schouten J, et al. Effect of human papillomavirus vaccine to interrupt recurrence of vulvar and anal neoplasia (VIVA): a randomized, placebo-controlled trial. Open Forum Infect Dis 2022, abstract 101."
    + sp(PL("Effect of Human Papillomavirus Vaccine to Interrupt Recurrence of Vulvar and Anal Neoplasia (VIVA): A Randomized, Placebo-Controlled Trial", "Stankiewicz Karita", 2022, doi="10.1093/ofid/ofac492.179")),
    "Outcomes (vaccine vs placebo): recurrence 16 vs 21 cases, 8.1 vs 10.1 per 100 person-years, p=0.54; HPV persistence 21% vs 31%, p=0.20. No difference by site in the first report; vulvar figures were not given separately.",
    "Conclusion: vaccination after treatment did not significantly reduce recurrence. VulVaccin (NCT06052696), a randomised placebo-controlled trial of the same vaccine in vulvar HSIL only (498 women planned, recurrence at 24 months), has no results yet.",
], read=[("Institut National du Cancer summary (2026)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-675-du-23-fevrier-2026/nonavalent-hpv-vaccine-to-prevent-recurrent-anal-or-vulvar-high-grade-squamous-intraepithelial-lesions-viva-trial-a-randomized-double-blind-pl"),
         ("PMC congress abstract (2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9752068/"), ("VulVaccin protocol", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12093810/")],
   tags=["Figures from a secondary report"])

# ============================================================== added in the second pass: dose, IMRT, brachytherapy

RICHMAN = E("Pittsburgh (Richman 2020)", "dose-escalated IMRT, 55 Gy or more, locally advanced vulvar cancer", [
    "Retrospective, treated 2012-2018; definitive IMRT (median vulvar dose 66.0 Gy) or preoperative IMRT (median 59.4 Gy).",
    "Richman AH, Vargo JA, Ling DC, et al. Dose-escalated intensity modulated radiation therapy in patients with locally-advanced vulvar cancer - does it increase response rate? Gynecol Oncol 2020;159(3):657-662."
    + sp(PL("Dose-escalated intensity modulated radiation therapy in patients with locally-advanced vulvar cancer - does it increase response rate?", "Richman", 2020, pmid=32981696, doi="10.1016/j.ygyno.2020.09.019")),
    "Outcomes: clinical complete response 76% and pathological complete response 70% (the authors compare 48% and 31% in GOG 101, 64% and 50% in GOG 205); 2-year disease-free survival 65% (95% CI 50-80%), 81% after definitive and 55% after preoperative IMRT.",
    "Toxicity: grade 3 acute 29%, late 6%.",
    "Conclusion: response rates were higher than in the earlier GOG trials with lower doses; the comparison is with historical controls. No randomised trial of dose was found.",
], read=[("Drexel University record", "https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Dose-escalated-intensity-modulated-radiation-therapy-in/991021897289204721")], tags=["Retrospective series", "Abstract only"])

RAO_IMRT = E("Washington University (Rao 2017)", "IMRT for squamous vulvar cancer", [
    "Retrospective, 39 patients 2005-2015 (21 postoperative, 13 definitive, 5 preoperative). Median dose 50.4 Gy postoperative; 70 Gy to gross tumour in definitive treatment, brachytherapy included.",
    "Rao YJ, Chundury A, Schwarz JK, et al. Intensity modulated radiation therapy for squamous cell carcinoma of the vulva: treatment technique and outcomes. Adv Radiat Oncol 2017;2(2):148-158."
    + sp(PL("Intensity modulated radiation therapy for squamous cell carcinoma of the vulva: Treatment technique and outcomes", "Rao", 2017, pmid=28740926, doi="10.1016/j.adro.2017.02.006")),
    "Outcomes at 3 years (postoperative vs definitive): locoregional control 89% vs 42%; OS 67% vs 49%.",
    "Toxicity: no grade 3-4 gastrointestinal, genitourinary or acute haematological toxicity; grade 2 or higher acute skin toxicity in 92%.",
    "Conclusion: IMRT was feasible with little severe toxicity; control of gross disease remained poor.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5514255")], tags=["Retrospective series"])

BRACHY = E("Interstitial brachytherapy series (Oleszczuk 2026; K&auml;rkk&auml;inen 2026)", "brachytherapy alone or as a boost, primary or recurrent vulvar cancer", [
    "Oleszczuk A, Strnad V, Lotter M, et al. Brachytherapy in vulvar cancer: clinical outcome and safety from a single center experience. Brachytherapy 2026;25(4):593-602."
    + sp(PL("Brachytherapy in vulvar cancer: Clinical outcome and safety from a single center experience", "Oleszczuk", 2026, doi="10.1016/j.brachy.2026.03.002")),
    "47 patients 1998-2024, pulsed dose rate; alone in 15 (median 57.2 Gy) or as a boost in 32 (total 61.4 Gy). OS 58.2% at 2 and 45.7% at 5 years; in curatively treated primary cancer 5-year OS 61.7% and local recurrence 29.3%. Grade 3 or higher toxicity 14.2%.",
    "K&auml;rkk&auml;inen H, J&auml;&auml;skel&auml;inen E, Palmgren JE, et al. Clinical outcome of high-dose-rate interstitial brachytherapy in vulvar cancer: a single institutional experience. Brachytherapy 2026;25(1):63-73."
    + sp(PL("Clinical outcome of high-dose-rate interstitial brachytherapy in vulvar cancer: A single institutional experience", "Jääskeläinen", 2025, doi="10.1016/j.brachy.2025.09.008")),
    "27 patients 2007-2022 (19 primary, 8 recurrent); external beam mean 48.5 Gy, then 16-36 Gy in 3-8 fractions, mean CTV D90 71.2 Gy (EQD2). 2-year PFS 41% and OS 56% in primary disease, 38% and 63% in recurrence. Grade 3-4 late toxicity 26%.",
    "Conclusion: feasible, with severe toxicity in 14-26%. No comparative data were found.",
], read=[("Erlangen University record", "https://cris.fau.de/publications/363876577?lang=en_GB"), ("Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-brachy-2025-09-008")], tags=["Retrospective series", "Abstract only"])

# ============================================================== added in the second pass: systemic therapy

KN158 = E("KEYNOTE-158, vulvar cohort (international)", "pembrolizumab, previously treated advanced squamous vulvar cancer", [
    "Single-arm phase II cohort, 101 patients; 200 mg every 3 weeks up to 35 cycles. Median time from first dose to data cut-off 36.0 months. Primary endpoint: objective response.",
    "Shapira-Frommer R, Mileshkin L, Manzyuk L, et al. Efficacy and safety of pembrolizumab for patients with previously treated advanced vulvar squamous cell carcinoma: results from the phase 2 KEYNOTE-158 study. Gynecol Oncol 2022;166(2):211-218."
    + sp(PL("Efficacy and safety of pembrolizumab for patients with previously treated advanced vulvar squamous cell carcinoma: Results from the phase 2 KEYNOTE-158 study", "Shapira-Frommer", 2022, pmid=35361487, doi="10.1016/j.ygyno.2022.01.029")),
    "Outcomes: response 10.9% (95% CI 5.6-18.7%); PD-L1 positive (n=84) 9.5% (4.2-17.9%), negative (n=7) 28.6% (3.7-71.0%); median duration of response 20.4 months; median PFS 2.1 months (2.0-2.1); median OS 6.2 months (4.9-9.4).",
    "Toxicity: treatment-related grade 3-5 in 11.9%; two deaths from hepatitis.",
    "Conclusion: durable responses in a small group, regardless of PD-L1. In CheckMate 358, nivolumab gave one partial response in five vaginal or vulvar cancers (20%, 95% CI 0.5-71.6%).",
], read=[("MD Anderson record", "https://mdanderson.elsevierpure.com/en/publications/efficacy-and-safety-of-pembrolizumab-for-patients-with-previously"), ("CheckMate 358, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6823884")],
   tags=["Single-arm phase II", "Abstract only"])

ERLOTINIB = E("Erlotinib (USA; Horowitz; NCT00476476)", "erlotinib 150 mg daily, squamous vulvar cancer", [
    "Single-arm phase II, 41 patients. Figures from the review by Woelber L, et al. Targeted therapeutic approaches in vulvar squamous cell cancer (VSCC): case series and review of the literature. Oncol Res 2021;28(6):645-659."
    + sp(PL("Targeted Therapeutic Approaches in Vulvar Squamous Cell Cancer (VSCC): Case Series and Review of the Literature", "Woelber", 2021, pmid=33308371)),
    "Outcomes: partial response 27.5%, stable disease 40%; median response duration 3 months.",
    "Toxicity: ten grade 3-4 events, including renal failure in two patients.",
    "Conclusion: active but with short responses.",
], read=[("PMC full text of the review", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7962928")], tags=["Single-arm phase II", "Figures from a secondary report"])

ONGOING = HTML("after:Unresectable_disease", "<h4>Trials without results (added December 2026)</h4><p>No phase III trial recruiting in vulvar cancer was found. Smaller trials:</p><ul>"
    "<li>VULCANize2 (NCT05905315), randomised phase II, 98 patients: chemoradiotherapy 64.5 Gy in 30 fractions with weekly cisplatin vs neoadjuvant carboplatin-paclitaxel then surgery; locoregional control at 24 months. Accrual expected to finish in 2028, results in 2030. "
    "Amant F, van Velzen AF, Reyners A, et al. Int J Gynecol Cancer 2024;34(10):1639-1642" + sp(PL("Primary chemoradiation versus neoadjuvant chemotherapy followed by surgery as treatment strategy for locally advanced vulvar carcinoma (VULCANize2)", "Amant", 2024, pmid=38719277, doi="10.1136/ijgc-2024-005493")) + "; read at "
    + a("https://scholarlypublications.universiteitleiden.nl/handle/1887/4283243", "Leiden University") + ".</li>"
    "<li>MITO VULVA-01 (NCT07290894), single-arm phase II, 80 patients: pembrolizumab with lenvatinib in three cohorts; read at " + a("https://ctv.veeva.com/study/pembrolizumab-plus-lenvatinib-in-vulvar-cancer-patients-mito-vulva01", "Veeva") + ".</li>"
    "<li>AGO pembrolizumab with lenvatinib (NCT05903833), single-arm phase II, 42 patients; read at " + a("https://ctv.veeva.com/study/pembrolizumab-in-combination-with-lenvatinib-in-patients-with-recurrent-persistent-metastatic-or-l", "Veeva") + ".</li></ul>"
    "<p>Note on the text below: it gives the complete pathological response of GOG 279 as 71%; the published abstract gives 73% (38 of 52).</p>")

NODE_NOTES = HTML("after:Lymph_node_management", "<h4>Notes on the text below (added December 2026)</h4><ul>"
    "<li>GOG 173 is called a phase III trial below, and PubMed indexes it so, but it had no randomised comparison: all 452 women had mapping, sentinel node biopsy and lymphadenectomy. The 2% for tumours below 4 cm is the false-negative predictive value (3.7% in all patients), not the false-negative rate, which was 8.3% (11 of 132 node-positive women); "
    + a("https://scholars.duke.edu/publication/1558533", "Duke record of the abstract") + ".</li>"
    "<li>GOG 36: 272 of 588 patients is 46.3%, not 48.7% as printed; the later GOG report gives 49.3% with thin tumours among 588 evaluable patients; "
    + a("https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_75802671", "abstract") + ".</li>"
    "<li>GROINSS-V II is listed as ongoing further down (Adjuvant RT); it closed to accrual in October 2016 and was published in 2021.</li></ul>")

BOXES = [
    (P, "after:Pathology", "HPV and p16 status (added December 2026)", "", [HPV_META, GEMELLI_P16]),
    (P, "after:Surgery", "Surgery: margins, vulvar HSIL and randomised surgical trials (added December 2026)", "", [MARGIN_META, BEDELL, GOG195, LIGASURE, STOCKINGS, PITVIN, COCHRANE_VIN, RT3VIN, VIVA]),
    (P, "after:Adjuvant_RT", "Adjuvant radiotherapy to the vulva (added December 2026)", "No randomised trial of adjuvant vulvar radiotherapy was found.", [NCDB_DOSE, IGNATOV]),
    (P, "after:Unresectable_disease", "Chemoradiotherapy and systemic therapy (added December 2026)", "", [COCHRANE_CRT, MANEO, GOG279, DUTCH_CRT, PEMBRO_CRT, NCDB_DEF, JGOG, KN158, IO_META, ERLOTINIB]),
    (P, None, "", "", [ONGOING, NODE_NOTES]),
    (P, "after:Management_of_the_lymph_nodes", "Groin nodes: surgery or radiotherapy (added December 2026)", "", [GOG37, COCHRANE_GROIN, IMAGING, DEBULK]),
    (P, "after:Lymph_node_management", "Sentinel node (added December 2026)", "", [GROINSS2, GROINSS1_LT, SLN_META, GROINSS3]),
    (P, "after:Adjuvant_RT_2", "Adjuvant radiotherapy to the nodes (added December 2026)", "", [ADJ_SR, CARE1, SEER_RT, NCDB_CRT, MDACC_IVB]),
    (P, "after:Primary_site", "Dose, IMRT and brachytherapy (added December 2026)", "No series large enough to report was found for protons or hypofractionation.", [RICHMAN, RAO_IMRT, BRACHY]),
]
NAMES = {P: ["GOG 37 (figures checked)", "Cochrane groin RT vs surgery 2011", "GROINSS-V I long-term", "GROINSS-V II", "GROINSS-V III/NRG-GY024", "Sentinel node meta-analysis 2014",
             "Systematic review of adjuvant groin RT 2024", "AGO-CaRE-1", "NCDB adjuvant chemoradiotherapy 2015", "MD Anderson pelvic node series",
             "Margin meta-analysis 2016", "Minnesota margins 2019", "NCDB adjuvant dose-response 2017", "German register, vulvar RT 2016",
             "Cochrane chemoradiation 2011", "Maneo 2003", "NRG/GOG 279", "Dutch capecitabine phase II 2021", "Pembrolizumab with chemoradiotherapy (Yeku 2025)",
             "NCDB definitive chemoradiotherapy 2017", "JGOG survey 2024", "HPV/p16 meta-analysis 2024", "Gemelli p16 series 2026",
             "Immunotherapy meta-analysis 2025", "PITVIN", "RT3VIN", "Cochrane VIN 2016", "VIVA", "GOG 195", "MAMBO-IC", "Compression stockings 2009",
             "KEYNOTE-158", "Erlotinib phase II", "Groin PET and ultrasound meta-analyses", "Amsterdam nodal debulking 2023", "SEER adjuvant RT 2018",
             "Pittsburgh dose-escalated IMRT 2020", "Washington University IMRT 2017", "Brachytherapy series 2025-2026"]}
UNREADABLE = [
    "PubMed 35608701 (a sentinel node paper found by search): the fetch service was rate-limited, then returned an empty page.",
    "Erlotinib phase II (Horowitz): original paper not reached (login page, bot check at ClinicalTrials.gov); figures from Woelber 2021.",
    "NCDB analysis of 2779 node-positive patients (Rydzewski 2018): abstract only, HRs without confidence intervals.",
    "VIVA final report (Int J Cancer 2026): only a summary was read, without authors, DOI or vulvar subgroup.",
    "NCDB analysis of pelvic-node-positive disease (PubMed 31390593): not reached.",
    "Maneo 2003: published as a congress abstract only; read through the Cochrane review, without RT dose.",
]
NO_RESULTS = [
    "No phase III trial recruiting in invasive vulvar cancer was found.",
    "VulVaccin (NCT06052696): randomised, placebo controlled, nonavalent HPV vaccine after treatment of vulvar HSIL, 498 women planned; protocol paper 2025, no results.",
    "VULCANize2 (NCT05905315): randomised phase II, chemoradiotherapy vs neoadjuvant carboplatin-paclitaxel then surgery, 98 patients, recruiting; results expected 2030.",
    "GROINSS-V III / NRG-GY024 (NCT05076942): single-arm phase II, chemoradiotherapy instead of lymphadenectomy for sentinel-node macrometastasis; results expected by January 2029.",
    "MITO VULVA-01 (NCT07290894) and AGO (NCT05903833): single-arm phase II, pembrolizumab with lenvatinib, enrolling.",
]
ERRORS = [
    "Vulva, Lymph node management: GOG 173 is called a phase III trial (PubMed also indexes it so), but there was no randomised comparison; the 2% for tumours below 4 cm is the false-negative predictive value, not the false-negative rate (8.3%). Source: Levenback 2012 abstract.",
    "Vulva, Lymph node management: GOG 36, 272 of 588 is 46.3%, printed as 48.7%. Arithmetic; the 1987 paper itself was not read.",
    "Vulva, Adjuvant RT (nodes): GROINSS-V II is listed as ongoing; it closed in 2016 and was published in 2021 (Oonk 2021).",
    "Vulva, Unresectable disease: GOG 279 biopsy complete response printed as 71%; published figure 73% (38/52). The heading reads NRT / GOG 279 for NRG / GOG 279.",
    "Vulva, Adjuvant RT (nodes): GOG 88 groin recurrence 18% vs 0% is marked statistically significant; the Cochrane re-analysis gives RR 10.21 (95% CI 0.59-175.78), not significant.",
]
