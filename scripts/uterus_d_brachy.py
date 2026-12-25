"""Uterus topic D: vaginal brachytherapy, definitive RT, recurrence, serous and clear cell carcinoma, late toxicity."""
from neoro_lib import E, G, HTML, a, wiki
from uterus_common import PL, GR, refs, sp

BT = "Endometrium/Brachytherapy"
DEF = "Endometrium/Definitive_RT"
REC = "Endometrium/Recurrence"
UPSC = "Endometrium/UPSC"
CC = "Endometrium/Clear_Cell"


def mv(pmid):
    return f"https://europepmc.org/article/MED/{pmid}"


# ============================================================== Vaginal brachytherapy: dose and fractionation

SAVE = E("SAVE (USA, five centres; NCT03422198)", "vaginal cuff brachytherapy in 2 fractions vs 3-5 fractions after hysterectomy", [
    "Randomised trial, non-inferiority design; 108 patients (54 per arm). Two fractions: 11 Gy x 2 at the vaginal surface. "
      "Standard arm, chosen by the physician: 7 Gy x 3 or 5-5.5 Gy x 4 at 0.5 cm depth, or 6 Gy x 5 at the surface. "
      "Primary endpoint: global health status (QLQ-C30) at 1 month, non-inferiority margin 15 points.",
    "Suneja G, Huang YJ, Boucher KM, et al. Short-course adjuvant vaginal cuff brachytherapy in early endometrial cancer compared with standard of care (SAVE): a randomized clinical trial. JCO Oncol Adv 2024;1:e2400014. "
      + PL("Short-Course Adjuvant Vaginal Cuff Brachytherapy in Early Endometrial Cancer Compared with Standard of Care (SAVE): A Randomized Clinical Trial", "Suneja", 2024, doi="10.1200/OA.24.00014") + ".",
    ("Outcomes (2 fractions vs 3-5 fractions), median follow-up 28 months:", [
        "Global health status not inferior at 1 month (p=0.000005) and at 12 months (p=0.0005).",
        "Vaginal control 96% in both arms; no isolated vaginal recurrence in the 2-fraction arm.",
        "Any adverse event 37% vs 57% (p=0.053); fewer urinary events with 2 fractions (p=0.0004).",
    ]),
    "Conclusion: two fractions were not inferior for short-term quality of life, with similar acute toxicity. The trial was not sized to compare vaginal recurrence. "
      "Note: a news summary (Consultant360) prints other p values for the quality-of-life endpoints than the abstract.",
], read=[("Crossref abstract", "https://api.crossref.org/works/10.1200/OA.24.00014"),
         ("Consultant360 report", "https://www.consultant360.com/exclusive/short-course-vaginal-cuff-brachytherapy-noninferior-standard-regimens-endometrial-cancer"),
         ("ASCO Post report", "https://ascopost.com/news/february-2025/short-vs-standard-course-radiation-therapy-for-endometrial-cancer/")])

PORTEC4 = E("PORTEC-4 dose arms (Netherlands)", "vaginal brachytherapy 21 Gy in 3 vs 15 Gy in 3, and vs observation", [
    "Randomised phase III, planned 500 patients: brachytherapy vs observation (2:1), with the brachytherapy arm split into 7 Gy x 3 and 5 Gy x 3, both prescribed at 5 mm depth.",
    "Recruitment stopped on 20 September 2015 and the trial was redesigned as PORTEC-4a (treatment by molecular profile, see the "
      + wiki("Endometrium/Early_Stage", "Early Stage page") + ").",
    "No results of the comparison between the two dose levels were found.",
], read=[("Dutch trial register", "https://www.onderzoekmetmensen.nl/en/trial/29071")], tags=["Stopped early"])

STENOSIS25 = E("7 Gy x 3 at depth vs 6 Gy x 5 at the surface (2025)", "vaginal stenosis after vaginal brachytherapy alone", [
    "Retrospective comparison of 88 patients: 21 Gy in 3 fractions at 5 mm depth (n 33) vs 30 Gy in 5 fractions at the vaginal surface (n 55). Follow-up 23 months.",
    "Comparison of vaginal stenosis following vault brachytherapy monotherapy. Brachytherapy 2025. "
      + PL("Comparison of vaginal stenosis following vault brachytherapy monotherapy", "", 2025, pmid=41093696, doi="10.1016/j.brachy.2025.09.004") + ".",
    "Vaginal stenosis 54% vs 22%; odds ratio 4.3 (95% CI 1.7-11.0), p=0.002.",
    "Conclusion: less stenosis with the lower, surface-prescribed dose in this non-randomised comparison.",
], read=[("Europe PMC abstract", mv(41093696))], tags=["Retrospective"])

SPARC = E("SPARC (Netherlands; NCT03611517)", "nurse-led sexual rehabilitation vs care as usual after pelvic RT with brachytherapy", [
    "Randomised trial; 229 women (112 vs 117) treated with external-beam RT and brachytherapy for gynaecological cancer, 88% cervical. "
      "Primary endpoint: Female Sexual Function Index (FSFI) at 12 months.",
    "Suvaal I, Hummel SB, Mens JM, et al. Efficacy of a nurse-led sexual rehabilitation intervention for women with gynaecological cancers receiving radiotherapy: results of a randomised trial. Br J Cancer 2024;131(5):808-819. "
      + PL("Efficacy of a nurse-led sexual rehabilitation intervention for women with gynaecological cancers receiving radiotherapy: results of a randomised trial", "Suvaal", 2024, pmid=38961193, doi="10.1038/s41416-024-02775-8") + ".",
    ("Outcomes at 12 months (intervention vs usual care):", [
        "FSFI score 22.57 vs 21.76 (p=0.37 for the group comparison over time); sexual distress 45% vs 46%.",
        "Vaginal dilation at least twice a week 85% vs 75%.",
        "Grade 1 vaginal stenosis 24% vs 23%.",
    ]),
    "Conclusion: no better sexual function than with usual care, in which dilator use was also high; more women kept up regular dilation with nurse guidance.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/pmid/38961193")])

# ============================================================== Recurrence

GOG238 = E("GOG-0238, details from the full paper (NRG Oncology; NCT00492778)", "pelvic RT with or without weekly cisplatin 40 mg/m2", [
    "Update of the trial below. 165 patients randomised, 156 analysed (RT 74, chemoradiotherapy 82). Pelvis 45 Gy in 25 fractions, then boost: LDR 30 Gy at 0.5 cm, HDR 7 Gy x 3 at 5 mm, "
      "interstitial 4-6 Gy x 5 (allowed from August 2019), or external-beam 20 Gy in 10 fractions.",
    "Klopp AH, et al. Radiation therapy with or without cisplatin for local recurrences of endometrial cancer: results from an NRG Oncology/GOG prospective randomized multicenter clinical trial. J Clin Oncol 2024;42(20):2425-2435. "
      + PL("Radiation Therapy With or Without Cisplatin for Local Recurrences of Endometrial Cancer: Results From an NRG Oncology/GOG Prospective Randomized Multicenter Clinical Trial", "Klopp", 2024, pmid=38662968, doi="10.1200/JCO.23.01279") + ".",
    ("Outcomes (RT vs chemoradiotherapy):", [
        "3-year PFS 73% vs 62%; median PFS not reached vs 73.7 months; HR for chemoradiotherapy 1.25 (95% CI 0.75-2.07).",
        "Median OS 97 vs 99.6 months; HR 1.10 (95% CI 0.57-2.12).",
        "Progressions: 27 of 74 vs 35 of 82. The 63% and 57% printed in the original text below are these crude proportions without progression, not Kaplan-Meier rates.",
        "Closed after an interim futility analysis at 57 events (HR 1.40, 95% CI 0.82-2.40).",
    ]),
    "Grade 3 or higher acute toxicity 31% vs 57%: marrow 12.2% vs 36.9%, metabolic 2.7% vs 18.4%, gastrointestinal 9.5% vs 9.2%.",
    "Conclusion: weekly cisplatin did not improve PFS and added acute toxicity; RT alone gave good control of localised recurrence, mostly low-grade and vaginal.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11681946")])

RONSINI = E("Ronsini 2023 systematic review", "RT or chemotherapy for locoregional recurrence", [
    "15 studies with 3,205 patients in all, 2,691 of them from one database study (Francis 2019). Eleven studies of RT alone, three of chemotherapy alone, one of both. No statistical pooling.",
    "Ronsini C, Iavarone I, Reino A, et al. Radiotherapy and chemotherapy features in the treatment for locoregional recurrence of endometrial cancer: a systematic review. J Pers Med 2023;13(6):886. "
      + PL("Radiotherapy and Chemotherapy Features in the Treatment for Locoregional Recurrence of Endometrial Cancer: A Systematic Review", "Ronsini", 2023, pmid=37373875, doi="10.3390/jpm13060886") + ".",
    ("Ranges across the studies:", [
        "4.5-year OS 16-96% with RT; 27.7% in the chemotherapy study that reported it.",
        "4.5-year DFS 40-100% with RT; 36.3% with chemotherapy.",
        "Grade 3 or higher complications 0-68.1%.",
    ]),
    "Conclusion: RT appeared to give the best results in women without earlier RT, but the data were mixed and not randomised.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10304022")], tags=["Systematic review"])

# ============================================================== Definitive RT

STEEN = E("van der Steen-Banasik 2016 systematic review (EORTC Gynaecological Cancer Group)", "RT alone in medically inoperable endometrial cancer", [
    "25 reports, 2,694 patients: external-beam RT plus brachytherapy 1,278 (47.4%), brachytherapy alone 1,383 (51.3%), external-beam RT alone 33 (1.2%).",
    "van der Steen-Banasik E, Christiaens M, Shash E, et al. Systemic review: Radiation therapy alone in medical non-operable endometrial carcinoma. Eur J Cancer 2016;65:172-181. "
      + PL("Systemic review: Radiation therapy alone in medical non-operable endometrial carcinoma", "van der Steen-Banasik", 2016, pmid=27501506) + ".",
    ("Outcomes:", [
        "5-year disease-specific survival, known for 1,322 patients: 78.5% (95% CI 74.5-82.5; range 68.4-92%).",
        "Late toxicity of grade 3 or worse: combined treatment 3.7%, brachytherapy alone 2.8%, external-beam RT alone 1.2%.",
    ]),
    "Conclusion: RT alone is an acceptable option for women who cannot have surgery; the authors ask for prospective multicentre studies.",
], read=[("Abstract on theMednet", "https://themednet.org/publications/systemic-review-radiation-therapy-alone-in-medical-non-operable-endometrial-carcinoma")], tags=["Meta-analysis"])

MUTYALA = E("Mutyala 2021 case series and systematic review", "HDR brachytherapy after external-beam RT, inoperable endometrial cancer", [
    "31 patients, stage I-IV; 96.7% also had external-beam RT. HDR brachytherapy 7.5 Gy x 3 or 6 Gy x 5; median total EQD2 75.55 Gy (range 40-84.3). Review of 19 articles (1975-2020, 6-280 patients each).",
    "Mutyala S, Patel G, Rivera AC, et al. High dose rate brachytherapy for inoperable endometrial cancer: a case series and systematic review of the literature. Clin Oncol 2021;33(9):e393-e402. "
      + PL("High Dose Rate Brachytherapy for Inoperable Endometrial Cancer: a Case Series and Systematic Review of the Literature", "Mutyala", 2021) + ".",
    "Series: 2-year local control 83.1%, OS 77.4%, no late toxicity of grade 3 or higher. Review: local control 70-100%.",
    "Conclusion: high local control with few serious late effects.",
], read=[("Einstein repository abstract", "https://einstein.elsevierpure.com/en/publications/high-dose-rate-brachytherapy-for-inoperable-endometrial-cancer-a-")], tags=["Retrospective", "Systematic review"])

UMASS = E("UMass Memorial series, 2022 (USA)", "HDR brachytherapy with or without external-beam RT, inoperable endometrial cancer", [
    "55 patients, 2010-2021, median age 66: HDR brachytherapy plus external-beam RT in 49, HDR alone in 6. High-risk disease in 12. Median follow-up 44 months. Doses are not in the abstract.",
    "Definitive radiation therapy for medically inoperable endometrial carcinoma. Adv Radiat Oncol 2022;8(1):101003. "
      + PL("Definitive Radiation Therapy for Medically Inoperable Endometrial Carcinoma", "", 2022, pmid=36711065, doi="10.1016/j.adro.2022.101003") + ".",
    "2-year outcomes, low-risk vs high-risk disease: cancer-free survival 82% vs 80%, cancer-specific survival 100% in both, OS 92% vs 80% (p=0.0064). Three late events of grade 3 or higher.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/36711065/")], tags=["Retrospective"])

# ============================================================== Serous

LANCELLOTTA = E("Lancellotta 2020 systematic review", "vaginal brachytherapy alone as the RT part of treatment, stage I serous carcinoma", [
    "9 retrospective studies, 364 patients (stage IA 331, IB 33). Only the brachytherapy arms were extracted, so there is no comparison with other treatment.",
    "Lancellotta V, De Felice F, Vicenzi L, et al. The role of vaginal brachytherapy in stage I endometrial serous cancer: a systematic review. J Contemp Brachytherapy 2020;12(1):61-66. "
      + PL("The role of vaginal brachytherapy in stage I endometrial serous cancer: a systematic review", "Lancellotta", 2020, pmid=32190072, doi="10.5114/jcb.2020.92698") + ".",
    ("Averages across the studies (range):", [
        "Local control 97.5% (91-100%); vaginal cuff relapse 1.6%.",
        "DFS 88% (82-94%), OS 93% (72-100%), cancer-specific survival 89.4% (84.8-94%).",
        "Grade 3-4 toxicity 0-8%.",
    ]),
    "Conclusion: brachytherapy alone may be enough as RT in surgically staged stage I serous carcinoma given chemotherapy; distant relapse stays the main problem.",
], read=[("PubMed abstract", "https://www.pubmed.gov/32190072/"),
         ("Journal page", "https://www.termedia.pl/The-role-of-vaginal-brachytherapy-in-stage-I-endometrial-serous-cancer-a-systematic-review,54,39754,1,0.html")], tags=["Systematic review"])

REICHARD = E("Louisville series, 2025 (USA)", "external-beam RT plus image-guided HDR brachytherapy, with dose-volume data", [
    "19 patients, 2009-2024. Most often 45 Gy in 25 fractions plus 17 Gy in 2 fractions of HDR brachytherapy (range 14.48-34 Gy in 2-4 fractions).",
    "Reichard C, Gaskins J, Kassel M, et al. Dosimetry, toxicity, and outcomes of medically inoperable endometrial cancer treated with definitive external beam radiation therapy and brachytherapy. Cureus 2025;17(8):e89982. "
      + PL("Dosimetry, Toxicity, and Outcomes of Medically Inoperable Endometrial Cancer Treated With Definitive External Beam Radiation Therapy and Brachytherapy", "Reichard", 2025, pmid=40951021, doi="10.7759/cureus.89982") + ".",
    ("Doses in EQD2 and outcomes:", [
        "High-risk CTV D90 62.8 Gy (median). D2cc: bladder 85.9, sigmoid 69.7, small bowel 64.4, rectum 60.1 Gy.",
        "2-year recurrence-free survival 67% (95% CI 49-93%), OS 82% (65-100%).",
        "Late grade 3: gastrointestinal 14%, urinary 7%, vaginal 7%. Longer total treatment time went with lower OS (HR 1.17 per 7 days, p=0.046).",
    ]),
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12428194/")], tags=["Retrospective"])

ARIANS = E("Heidelberg series, 2020 (Germany)", "HDR brachytherapy with or without external-beam RT, long follow-up", [
    "13 patients, 2005-2018; external-beam RT in 6. Total EQD2 (alpha/beta 3) about 68.8-101.4 Gy. Median follow-up 78.8 months.",
    "Arians N, Oelmann-Avendano JT, Schmitt D, et al. Evaluation of uterine brachytherapy as primary treatment option for elderly patients with medically inoperable endometrial cancer: a single-center experience and review of the literature. Cancers 2020;12(8):2301. "
      + PL("Evaluation of Uterine Brachytherapy as Primary Treatment Option for Elderly Patients with Medically Inoperable Endometrial Cancer: A Single-Center Experience and Review of the Literature", "Arians", 2020, doi="10.3390/cancers12082301") + ".",
    "5-year local failure-free survival 56.4%, OS 69.2% (2-year 76.2% and 76.9%). Uterine perforation by the applicator in three patients; one died of bleeding after refusing transfusion.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7463748")], tags=["Retrospective"])

AIRO = E("AIRO systematic review of re-irradiation, 2023 (Italy)", "brachytherapy or SBRT for recurrence in an irradiated field, gynaecological cancer", [
    "18 articles, 820 patients; outcomes could be evaluated in 522. The abstract does not separate endometrial from cervical cancer.",
    "Outcomes and toxicity in re-irradiation of gynecologic cancer: systematic review of the Italian association of radiation and clinical oncology (AIRO). Gynecol Oncol 2023;179:33-41. "
      + PL("Outcomes and toxicity in re-irradiation of gynecologic cancer: Systematic review of the Italian association of radiation and clinical oncology (AIRO)", "", 2023, pmid=37913639) + ".",
    ("Pooled results:", [
        "Brachytherapy: locoregional control 74%, 49% (95% CI 40-58) and 48% (39-58) at 1, 2 and 3 years; OS 63% (55-71) at 2 years and 42% (35-50) at 5 years.",
        "Grade 3-4 toxicity: brachytherapy 26% (95% CI 8-49); SBRT about 20% with chemotherapy and under 10% without.",
    ]),
    "Conclusion: re-irradiation was feasible, with the best outcomes after brachytherapy; the studies varied widely.",
], read=[("BVS/MEDLINE abstract", "https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-37913639")], tags=["Meta-analysis"])

MARTINS = E("Campinas trial (Brazil)", "topical estrogen vs testosterone vs lubricant gel vs vaginal dilator, prevention of vaginal stenosis", [
    "Randomised trial in 209 women after pelvic RT for cervical cancer, stage IB1-IIIB: estrogen 69, testosterone 36, lubricant gel 73, dilator 31. 142 completed 12 months. "
      "Endpoint: vaginal stenosis by CTCAE grade and change in vaginal volume.",
    "Martins J, Vaz AF, Grion RC, et al. Topical estrogen, testosterone, and vaginal dilator in the prevention of vaginal stenosis after radiotherapy in women with cervical cancer: a randomized clinical trial. BMC Cancer 2021;21:682. "
      + PL("Topical estrogen, testosterone, and vaginal dilator in the prevention of vaginal stenosis after radiotherapy in women with cervical cancer: a randomized clinical trial", "Martins", 2021, doi="10.1186/s12885-021-08274-w") + ".",
    ("Outcomes:", [
        "Vaginal volume fell by 24-26% in all four groups by 12 months, with no difference between them (p=0.84).",
        "Stenosis grade rose significantly with estrogen, testosterone and gel (each p&lt;0.01), but not with the dilator (p=0.37).",
    ]),
    "Conclusion: the authors favour dilators, but the comparison between arms did not show a difference in vaginal volume, and a third of patients dropped out.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8191143/")])

COCHRANE_DIL = E("Cochrane review of vaginal dilators, 2014 (Miles)", "dilator use during or after pelvic RT", [
    "No study met the inclusion criteria, so there was no pooled analysis. Excluded randomised trials showed no gain in sexual scores, and no advantage of dilation over vibration during RT.",
    "Miles T, Johnson N. Vaginal dilator therapy for women receiving pelvic radiotherapy. Cochrane Database Syst Rev 2014;(9):CD007291. "
      + PL("Vaginal dilator therapy for women receiving pelvic radiotherapy", "Miles", 2014) + ".",
    "Conclusion: no reliable evidence that routine dilation during RT prevents stenosis. Observational studies link frequent dilation after RT with less self-reported stenosis, but cause and effect are unclear.",
], read=[("Cochrane summary", "https://www.cochrane.org/evidence/CD007291_vaginal-dilator-therapy-women-receiving-pelvic-radiotherapy")], tags=["Systematic review"])

EBRT_BOOST = E("Ferioli 2024 systematic review (Italy)", "modern external-beam RT in place of vaginal brachytherapy", [
    "8 studies: 4 planning studies and 4 clinical series; no randomised trial. In the largest prospective series (Macchia 2016, n 70) the pelvis received 45 Gy with a simultaneous vaginal cuff boost to 55 or 60 Gy in 25 fractions.",
    "Ferioli M, Macchia G, Cilla S, et al. Evaluating the feasibility of modern external beam radiotherapy as an alternative approach to brachytherapy in endometrial cancer treatment: a systematic review. J Contemp Brachytherapy 2024;16(5):383-389. "
      + PL("Evaluating the feasibility of modern external beam radiotherapy as an alternative approach to brachytherapy in endometrial cancer treatment: A systematic review", "Ferioli", 2024, pmid=39719953, doi="10.5114/jcb.2024.145274") + ".",
    "Local control up to 100%; acute toxicity of grade 3 or higher 0-2.8%. Evidence quality low to very low.",
    "Conclusion: feasible, but nothing shows it to be better than brachytherapy.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11664793")], tags=["Systematic review"])

# Serous and clear cell: randomised subgroup data
SEROUS_RCT = E("Serous carcinoma in the randomised trials of adjuvant treatment", "histology subgroups of PORTEC-3 and NRG/GOG-0258", [
    ("PORTEC-3, chemoradiotherapy vs pelvic RT alone, stage I-III serous (n 105, post hoc):", [
        "OS HR 0.48 (95% CI 0.24-0.96), p=0.037; failure-free survival HR 0.42 (0.22-0.80), p=0.008.",
        "At 10 years, OS 57.1% vs 41.8%, HR 0.55 (0.31-0.98). Main entry on the " + wiki("Endometrium/Early_Stage", "Early Stage page") + ".",
    ]),
    ("NRG/GOG-0258, chemoradiotherapy vs chemotherapy alone, stage III-IVA (serous 66 vs 65):", [
        "No histological subgroup gained more from chemoradiotherapy. The hazard ratio for serous carcinoma is only in a figure and was not read. Main entry on the " + wiki("Endometrium/Locally_Advanced_Stage", "Locally Advanced page") + ".",
    ]),
    "de Boer SM, Powell ME, Mileshkin L, et al. Lancet Oncol 2019;20(9):1273-1285. Matei D, Filiaci V, Randall ME, et al. N Engl J Med 2019;380(24):2317-2326.",
    "Reading: adding chemotherapy to pelvic RT improved survival in the PORTEC-3 serous subgroup. No randomised trial has tested RT or chemotherapy in stage I serous carcinoma alone.",
], read=[("PORTEC-3, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6722042"), ("GOG-0258, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6948006")], tags=["Subgroup analysis"])

RONSINI_SEIC = E("Ronsini 2023 systematic review, serous endometrial intraepithelial carcinoma", "observation vs adjuvant treatment, non-invasive serous disease", [
    "9 non-comparative studies (mostly case reports and small series), 81 patients: 66 had no adjuvant treatment, 12 chemotherapy, 2 chemotherapy plus RT, 1 RT alone.",
    "Ronsini C, Reino A, Molitierno R, et al. Critical overview of serous endometrial intraepithelial cancer treatment: systematic review of adjuvant options. Life 2023;13(7):1429. "
      + PL("Critical Overview of Serous Endometrial Intraepithelial Cancer Treatment: Systematic Review of Adjuvant Options", "Ronsini", 2023, doi="10.3390/life13071429") + ".",
    "Recurrence 28.8% with observation vs 42.7% with chemotherapy; OS 66.6% vs 57.1%. Extrauterine disease explains much of this: it worsened outcome with any treatment.",
    "Conclusion: good prognosis with follow-up alone when disease is confined to the uterus; very weak data.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10416151/")], tags=["Systematic review"])

COOK = E("Henry Ford series, 2021 (USA)", "observation, RT, chemotherapy or both, stage I-II serous carcinoma", [
    "171 patients: observation 42, RT alone 21, chemotherapy alone 33, both 75.",
    "Cook A, Khalil R, Burmeister C, et al. The impact of adjuvant management strategies on outcomes in women with early stage uterine serous carcinoma. Cureus 2021;13(2):e13505. "
      + PL("The Impact of Adjuvant Management Strategies on Outcomes in Women With Early Stage Uterine Serous Carcinoma", "Cook", 2021, doi="10.7759/cureus.13505") + ".",
    ("5-year results (observation / RT / chemotherapy / both):", [
        "Recurrence-free survival 55% / 84% / 68% / 73% (p=0.13).",
        "OS 56% / 70% / 60% / 76% (p=0.114). Multivariable OS against RT alone: observation HR 5.20 (95% CI 1.73-15.62), chemotherapy alone HR 3.00 (1.01-8.94), both HR 1.38 (0.50-3.81).",
    ]),
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7992918/")], tags=["Retrospective"])

JEANS = E("Mayo Clinic series, 2021 (USA)", "vaginal brachytherapy 7 Gy x 3, stage I serous or clear cell carcinoma", [
    "182 patients, stage IA-IB, treated 1998-2020 (mixed tumours included; numbers per histology not in the abstract). 76 also had chemotherapy. Median follow-up 5.3 years.",
    "Jeans EB, et al. Adjuvant brachytherapy for FIGO stage I serous or clear cell endometrial cancer. Int J Gynecol Cancer 2021. "
      + PL("Adjuvant brachytherapy for FIGO stage I serous or clear cell endometrial cancer", "Jeans", 2021, doi="10.1136/ijgc-2020-002217") + ".",
    "5-year cumulative recurrence: vaginal 1.4%, pelvic 2.1%, para-aortic 0.9%, peritoneal 5.3%, other distant 6.7%. 10-year OS 73.3%; lower with tumours of 3.5 cm or more (56.9% vs 86.6%).",
    "Conclusion: brachytherapy alone may be enough for small tumours with negative cytology.",
], read=[("Abstract, OCRA Research Exchange", "https://researchexchange.ocrahope.org/papers/ijgc-2020-002217")], tags=["Retrospective"])

CC_RCT = E("Clear cell carcinoma in PORTEC-3", "chemoradiotherapy vs pelvic RT alone", [
    "62 patients with clear cell carcinoma (29 vs 33). 17 had a recurrence, similar to endometrioid and less often than serous carcinoma. No treatment effect is given for clear cell carcinoma alone.",
    "de Boer SM, Powell ME, Mileshkin L, et al. Lancet Oncol 2019;20(9):1273-1285.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6722042")], tags=["Subgroup analysis"])

DELAIR = E("DeLair 2017", "genetic classes of pure clear cell carcinoma", [
    "32 pure clear cell carcinomas: POLE-mutated 2 (6%), mismatch repair deficient 4 (13%), p53-abnormal 11 (34%), p53 wild-type 15 (47%).",
    "DeLair DF, Burke KA, Selenica P, et al. The genetic landscape of endometrial clear cell carcinomas. J Pathol 2017;243(2):230-241. "
      + PL("The genetic landscape of endometrial clear cell carcinomas", "DeLair", 2017, pmid=28718916, doi="10.1002/path.4947") + ".",
    "No recurrence in the POLE-mutated and mismatch repair deficient groups; poor outcome in both p53 groups (9 of the p53 wild-type patients died of disease).",
    "Conclusion: clear cell carcinoma is a mixed group, and molecular class carries more prognostic weight than the label.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5708127")], tags=["Retrospective"])

#NEXT

PIF = E("Pelvic insufficiency fracture after pelvic RT: two meta-analyses (2019 and 2026)", "women treated with RT for pelvic cancer", [
    "Gao M, Qiu Z, Xu Z, et al. Pelvic insufficiency fractures after radiation therapy for pelvic cancer in female patients: an updated meta-analysis of 11,272 patients. Arch Orthop Trauma Surg 2026;146:120. " + PL("Pelvic insufficiency fractures after radiation therapy for pelvic cancer in female patients: an updated meta-analysis of 11,272 patients", "Gao", 2026, doi="10.1007/s00402-026-06269-5") + ".",
    ("2026: 33 cohort studies, 11,272 patients:", [
        "Fracture in 17% (95% CI 15-20); endometrial cancer 12%, cervical cancer 17%.",
        "Definitive RT 25%, adjuvant RT 6%. Maximum dose 55 Gy or more 29%, below 55 Gy 19%. Modern techniques 12%, older techniques 30%. These are pooled rates in subgroups, not adjusted comparisons.",
    ]),
    "Pelvic insufficiency fractures after external beam radiation therapy for gynecologic cancers: a meta-analysis and meta-regression of 3929 patients. " + PL("Pelvic Insufficiency Fractures After External Beam Radiation Therapy for Gynecologic Cancers: A Meta-analysis and Meta-regression of 3929 Patients", "Sapienza", 2020, pmid=31580930) + ".",
    "Earlier meta-analysis (21 studies): fracture in 14% (95% CI 10-18), with symptoms in 61% of those affected; median time to fracture 7.1-19 months; most often at the sacroiliac joint (39.7%) and sacral body (33.9%). Fewer fractures in newer series and with IMRT (p=0.03).",
    "Limits: observational studies; imaging schedules and definitions differed.",
], read=[("Springer, 2026 paper", "https://link.springer.com/10.1007/s00402-026-06269-5"), ("Read by QxMD abstract", "https://www.qxmd.com/r/31580930")], tags=["Meta-analysis", "Retrospective"])

ALBAN = E("Alban 2021 (Dana-Farber/Brigham, USA)", "pelvic EBRT plus image-guided brachytherapy for vaginal recurrence of stage I-II endometrial cancer", [
    "62 patients treated 2004-2017 at one institution.",
    "Alban G, Cheng T, Adleman J, et al. Definitive radiotherapy for vaginal recurrence of early-stage endometrial cancer: survival outcomes and effect of mismatch repair status. Int J Gynecol Cancer 2021;31(7):1007. " + PL("Definitive radiotherapy for vaginal recurrence of early-stage endometrial cancer: survival outcomes and effect of mismatch repair status", "Alban", 2021) + ".",
    ("Outcomes at 3 and 5 years:", ["Vaginal control 86% and 82%.", "Recurrence-free survival 69% and 55%; OS 80% and 61%."]),
    "Late toxicity, grade 2 and grade 3: gastrointestinal 27% and 3%, genitourinary 15% and 2%, vaginal 16% and 2%.",
    "Conclusion: more than 80% local control at 5 years. Distant recurrence was common, above all in grade 3, non-endometrioid and mismatch repair-deficient grade 1-2 tumours.",
], read=[("IJGC", "https://ijgc.bmj.com/content/31/7/1007")], tags=["Retrospective"])

BOXES = [
    (BT, "after:Dose_Evaluation", "Dose and fractionation of vaginal brachytherapy (2015-2026)", "", [SAVE, PORTEC4, STENOSIS25, EBRT_BOOST]),
    (BT, "after:Toxicity", "Sexual function and vaginal stenosis after RT", "", [SPARC, MARTINS, COCHRANE_DIL]),
    (REC, "after:Vaginal_and/or_nodal_recurrence", "GOG-0238: full results", "", [GOG238]),
    (REC, "after:Vaginal_recurrence", "Salvage RT and re-irradiation: reviews and an image-guided series", "", [RONSINI, AIRO, ALBAN]),
    (DEF, "after:Brachytherapy_alone", "Systematic reviews", "", [STEEN, MUTYALA]),
    (DEF, "after:External_Beam_RT_+_brachytherapy", "Newer series with image-guided planning", "", [UMASS, REICHARD, ARIANS]),
    (UPSC, "after:Stage_I", "Adjuvant treatment of early serous carcinoma", "", [SEROUS_RCT, LANCELLOTTA, RONSINI_SEIC, COOK, JEANS]),
    (CC, "after:Pathology", "Molecular classes and trial data in clear cell carcinoma", "", [CC_RCT, DELAIR]),
]
BOXES.append(("Endometrium/Early_Stage", "after:Toxicity", "Pelvic insufficiency fracture after pelvic RT", "", [PIF]))
NAMES = {
    BT: ["SAVE", "PORTEC-4 dose arms", "7 Gy x 3 vs 6 Gy x 5 stenosis series 2025", "Ferioli review", "SPARC", "Campinas trial", "Cochrane dilator review"],
    REC: ["GOG-0238 (full results)", "Ronsini review of locoregional recurrence", "AIRO re-irradiation review", "Alban 2021"],
    DEF: ["van der Steen-Banasik review", "Mutyala 2021", "UMass, Louisville and Heidelberg series"],
    UPSC: ["serous subgroups of PORTEC-3 and GOG-0258", "Lancellotta review", "Ronsini review of non-invasive serous disease", "Henry Ford series", "Mayo series"],
    CC: ["clear cell carcinoma in PORTEC-3", "DeLair 2017"],
    "Endometrium/Early_Stage": ["pelvic insufficiency fracture meta-analyses"],
}
UNREADABLE = [
    "Vaginal cuff brachytherapy fractionation trial NCT03785288: the ClinicalTrials.gov page showed a browser check, so it is not on the page.",
    "NRG/GOG-0258, hazard ratio for serous carcinoma: only in a figure, not read.",
    "UMass and Mayo brachytherapy series: abstracts only, doses or numbers by histology missing there.",
]
NO_RESULTS = ["PORTEC-4 dose comparison (21 Gy vs 15 Gy in 3 fractions): stopped in September 2015 and redesigned as PORTEC-4a; no results of the dose arms found."]
ORIGINAL_ERRORS = ["Recurrence and Randomized pages, GOG 238: PFS 63% vs 57% are crude proportions; the paper's 3-year PFS is 73% vs 62% (PMC11681946)."]
