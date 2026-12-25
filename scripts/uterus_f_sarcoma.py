"""Uterine sarcomas and uterine carcinosarcoma (December 2026): leiomyosarcoma, other sarcomas, staging,
carcinosarcoma trials and guidelines. Research notes: /mnt/project-files/neoro-notes/uterus/uterus_f_sarcoma.md.
Merged by gen_uterus.py.
"""
from neoro_lib import E, G, HTML, a, wiki  # noqa: F401
from uterus_common import PL, GR, refs, sp  # noqa: F401

LMS = "Uterine_Sarcoma/Leiomyosarcoma"
OV = "Uterine_Sarcoma/Overview"
ST = "Uterine_Sarcoma/Staging"
EARLY = "Endometrium/Early_Stage"


def MED(pmid):
    return ("PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def PMC(n):
    return ("PMC full text", f"https://pmc.ncbi.nlm.nih.gov/articles/{n}/")


# ============================================================== leiomyosarcoma: adjuvant chemotherapy

GOG0277 = E("GOG-0277 (NRG Oncology/GOG, IRCI 001; NCT01533207)", "adjuvant gemcitabine-docetaxel then doxorubicin vs observation, completely resected uterus-confined high-grade leiomyosarcoma (FIGO 2009 stage I)", [
    "Randomised phase III; 38 of 216 planned patients (chemotherapy 20, observation 18), June 2012 - September 2016, closed for slow accrual. Primary endpoint: OS. Chemotherapy: gemcitabine 900 mg/m2 days 1 and 8 plus docetaxel 75 mg/m2 day 8, 4 cycles, then doxorubicin 60 mg/m2, 4 cycles. Prior pelvic RT was not allowed.",
    "Hensley ML, Enserro D, Hatcher H, et al. Adjuvant gemcitabine plus docetaxel followed by doxorubicin versus observation for high-grade uterine leiomyosarcoma: a phase III NRG Oncology/Gynecologic Oncology Group study. J Clin Oncol 2018;36(33):3324-3330. "
    + PL("Adjuvant Gemcitabine Plus Docetaxel Followed by Doxorubicin Versus Observation for High-Grade Uterine Leiomyosarcoma: A Phase III NRG Oncology/Gynecologic Oncology Group Study", "Hensley", 2018, pmid=30289732, doi="10.1200/JCO.18.00454") + ".",
    ("Outcomes (chemotherapy vs observation), median follow-up 19.1 months:", [
        "OS: 5 vs 1 deaths; restricted mean survival at 48 months 34.3 vs 46.4 months, difference -12.1 months (95% CI -21.5 to -2.7); HR 6.63 (95% CI 0.71-61.6).",
        "Recurrence: 8 events in each arm; restricted mean recurrence-free survival at 24 months 18.1 vs 14.6 months, difference 3.4 (95% CI -2.4 to 9.3); HR 0.71 (95% CI 0.27-1.91).",
    ]),
    "Toxicity: of 17 treated patients, grade 3 in 47% and grade 4 in 18%; no treatment-related deaths.",
    "Conclusion: too small for a robust comparison, but the data did not suggest better outcomes with adjuvant chemotherapy; the authors kept observation as the standard after complete resection of uterus-confined disease.",
], read=[PMC("PMC6241678")], tags=["Stopped early"])

GOG20 = E("GOG-20 (USA)", "adjuvant doxorubicin (six months) vs no further treatment, stage I or II uterine sarcoma after hysterectomy (leiomyosarcoma, carcinosarcoma and other types)", [
    "Randomised phase III; 156 evaluable patients (doxorubicin 75, no further treatment 81). Some patients also had radiotherapy (not randomised).",
    "Omura GA, Blessing JA, Major F, et al. A randomized clinical trial of adjuvant Adriamycin in uterine sarcomas: a Gynecologic Oncology Group study. J Clin Oncol 1985;3(9):1240-1245. "
    + PL("A randomized clinical trial of adjuvant adriamycin in uterine sarcomas: a Gynecologic Oncology Group Study", "Omura", 1985, pmid=3897471, doi="10.1200/JCO.1985.3.9.1240") + ".",
    "Outcomes (doxorubicin vs none): recurrence in 31 of 75 (41%) vs 43 of 81 (53%), not significant; no difference in progression-free interval or survival.",
    "Conclusion: no proven benefit. The NCI PDQ summary adds that the mixed histologies and the non-randomised radiotherapy make the trial hard to interpret.",
], read=[("Scilit abstract", "https://scilit.com/publications/c6defcc6f1fca170dadf1dd78e97d74c"), ("NCI PDQ", "https://www.cancer.gov/types/uterine/hp/uterine-sarcoma-treatment-pdq")], tags=["Abstract only"])

BOGANI = E("Bogani meta-analysis", "adjuvant chemotherapy (with or without RT) vs observation or RT, early-stage uterine leiomyosarcoma", [
    "Systematic review to July 2016 of comparative, mostly non-randomised studies; 360 patients: chemotherapy with or without RT 145, RT 53, observation 155.",
    "Bogani G, Fuca G, Maltese G, et al. Efficacy of adjuvant chemotherapy in early stage uterine leiomyosarcoma: a systematic review and meta-analysis. Gynecol Oncol 2016;143(2):443-447. "
    + PL("Efficacy of adjuvant chemotherapy in early stage uterine leiomyosarcoma: A systematic review and meta-analysis", "Bogani", 2016, pmid=27481579, doi="10.1016/j.ygyno.2016.07.110") + ".",
    ("Outcomes:", [
        "Recurrence: chemotherapy vs observation OR 0.79 (95% CI 0.48-1.29); chemotherapy vs RT OR 0.90 (95% CI 0.42-1.94).",
        "Loco-regional recurrence: chemotherapy vs observation OR 0.84 (95% CI 0.44-1.60); chemotherapy vs RT OR 3.45 (95% CI 1.02-11.73), so fewer local failures with RT.",
        "Distant recurrence: chemotherapy vs observation OR 0.99 (95% CI 0.60-1.64); chemotherapy vs RT OR 0.49 (95% CI 0.24-1.03).",
    ]),
    "Conclusion: the role of adjuvant chemotherapy remains unclear.",
], read=[("Sapienza repository abstract", "https://iris.uniroma1.it/handle/11573/1584347")], tags=["Meta-analysis", "Abstract only"])

RIZZO = E("Rizzo meta-analysis", "adjuvant chemotherapy vs observation, early-stage uterine leiomyosarcoma", [
    "Update of the meta-analysis above: 9 studies (2 randomised trials, 7 non-randomised), 545 patients (chemotherapy 252, observation 293).",
    "Rizzo A, Nannini M, Astolfi A, et al. Impact of chemotherapy in the adjuvant setting of early stage uterine leiomyosarcoma: a systematic review and updated meta-analysis. Cancers (Basel) 2020;12(7):1899. "
    + PL("Impact of Chemotherapy in the Adjuvant Setting of Early Stage Uterine Leiomyosarcoma: A Systematic Review and Updated Meta-Analysis", "Rizzo", 2020, pmid=32674439, doi="10.3390/cancers12071899") + ".",
    ("Outcomes (chemotherapy vs observation):", [
        "Any recurrence OR 0.72 (95% CI 0.33-1.52; I2 60%); with chemotherapy plus RT included OR 0.78 (95% CI 0.43-1.43).",
        "Loco-regional recurrence OR 1.36 (95% CI 0.61-3.05); distant recurrence OR 0.63 (95% CI 0.33-1.20). OS could not be pooled.",
    ]),
    "Conclusion: adjuvant chemotherapy did not reduce loco-regional, distant or overall recurrence.",
], read=[PMC("PMC7409135")], tags=["Meta-analysis"])

LETRO = E("Letrozole vs observation (MD Anderson/Miami; NCT00414076)", "adjuvant letrozole vs observation, uterus-limited oestrogen-receptor-positive leiomyosarcoma", [
    "Randomised phase II; 9 patients only (letrozole 4, observation 5; up to 80 planned), closed for low accrual. Oestrogen receptor above 10%.",
    "Slomovitz BM, Taub MC, Huang M, Levenback C, Coleman RL. A randomized phase II study of letrozole vs. observation in patients with newly diagnosed uterine leiomyosarcoma (uLMS). Gynecol Oncol Rep 2018;27:1-4. "
    + PL("A randomized phase II study of letrozole vs. observation in patients with newly diagnosed uterine leiomyosarcoma (uLMS)", "Slomovitz", 2018, pmid=30519622, doi="10.1016/j.gore.2018.11.001") + ".",
    "Outcomes (letrozole vs observation): 24-month PFS 100% vs 40%; 1 vs 3 progressions; median follow-up 37.8 vs 48.9 months.",
    "Conclusion: no definite conclusion possible; hypothesis-generating.",
], read=[PMC("PMC6260388")], tags=["Randomised phase II", "Stopped early"])

# ============================================================== leiomyosarcoma: advanced disease

LMS04 = E("LMS-04 (French Sarcoma Group; NCT02997358)", "doxorubicin plus trabectedin then trabectedin maintenance vs doxorubicin alone, first line, metastatic or unresectable uterine or soft tissue leiomyosarcoma", [
    "Randomised phase III; 150 patients (combination 74, doxorubicin 76), 67 with uterine leiomyosarcoma. Primary endpoint: PFS. Combination: doxorubicin 60 mg/m2 plus trabectedin 1.1 mg/m2 every 3 weeks for up to 6 cycles, then trabectedin for up to 17 cycles; control: doxorubicin 75 mg/m2 for up to 6 cycles. Surgery of residual disease was allowed after 6 cycles.",
    "Pautier P, Italiano A, Piperno-Neumann S, et al. Doxorubicin alone versus doxorubicin with trabectedin followed by trabectedin alone as first-line therapy for metastatic or unresectable leiomyosarcoma (LMS-04): a randomised, multicentre, open-label phase 3 trial. Lancet Oncol 2022;23(8):1044-1054. "
    + PL("Doxorubicin alone versus doxorubicin with trabectedin followed by trabectedin alone as first-line therapy for metastatic or unresectable leiomyosarcoma (LMS-04): a randomised, multicentre, open-label phase 3 trial", "Pautier", 2022, doi="10.1016/S1470-2045(22)00380-1") + ".",
    "Final results: Pautier P, Italiano A, Piperno-Neumann S, et al. Doxorubicin-trabectedin with trabectedin maintenance in leiomyosarcoma. N Engl J Med 2024;391(9):789-799. "
    + PL("Doxorubicin-Trabectedin with Trabectedin Maintenance in Leiomyosarcoma", "Pautier", 2024, doi="10.1056/NEJMoa2403394") + ".",
    ("Outcomes (combination vs doxorubicin), median follow-up 55 months:", [
        "Median OS 33 vs 24 months; HR 0.65 (95% CI 0.44-0.95); 2-year OS 68% vs 49%.",
        "Median PFS 12 vs 6 months; HR 0.37 (95% CI 0.26-0.53); 2-year PFS 30% vs 3%.",
        "2022 report: objective response 36% vs 13%.",
    ]),
    "Toxicity: grade 3 or 4 events 97% vs 56%; in the 2022 report febrile neutropenia 28% vs 9% and one treatment-related death (control arm). Surgery of residual disease 20% vs 8%.",
    "Conclusion: the combination with maintenance improved PFS and OS, at the cost of more toxicity.",
], read=[("NEJM paper (Unicancer copy)", "https://www.icm.unicancer.fr/sites/default/files/resources/Docs%20%C3%A0%20t%C3%A9l%C3%A9charger/Publication%202024%20LMS04.pdf"), ("ASCO Post, 2022 report", "https://ascopost.com/articles/2022/07-july/addition-of-trabectedin-to-doxorubicin-in-the-first-line-treatment-of-advanced-leiomyosarcoma/")])

GEDDIS = E("GeDDiS (UK/Switzerland)", "gemcitabine plus docetaxel vs doxorubicin, first line, advanced soft tissue sarcoma including uterine leiomyosarcoma", [
    "Randomised phase III; 257 patients (doxorubicin 129, gemcitabine-docetaxel 128), 71 with uterine leiomyosarcoma. Primary endpoint: progression-free at 24 weeks. Doxorubicin 75 mg/m2; gemcitabine 675 mg/m2 days 1 and 8 plus docetaxel 75 mg/m2 day 8.",
    "Seddon B, Strauss SJ, Whelan J, et al. Gemcitabine and docetaxel versus doxorubicin as first-line treatment in previously untreated advanced unresectable or metastatic soft-tissue sarcomas (GeDDiS): a randomised controlled phase 3 trial. Lancet Oncol 2017;18(10):1397-1410. "
    + PL("Gemcitabine and docetaxel versus doxorubicin as first-line treatment in previously untreated advanced unresectable or metastatic soft-tissue sarcomas (GeDDiS): a randomised controlled phase 3 trial", "Seddon", 2017, pmid=28882536, doi="10.1016/S1470-2045(17)30622-8") + ".",
    ("Outcomes (gemcitabine-docetaxel vs doxorubicin), median follow-up 22 months:", [
        "Progression-free at 24 weeks 46.4% vs 46.3%; median PFS 23.7 vs 23.3 weeks, HR 1.28 (95% CI 0.99-1.65), p=0.06.",
        "Median OS 67.3 vs 76.3 weeks, HR 1.14 (95% CI 0.83-1.57), p=0.41. No interaction with uterine leiomyosarcoma (p=0.38).",
    ]),
    "Toxicity: febrile neutropenia 12% vs 20%, fatigue 14% vs 6%, mucositis 2% vs 14%; stopped for toxicity 10% vs 1%.",
    "Conclusion: doxorubicin remained the standard single-agent first line.",
], read=[PMC("PMC5622179")])

GOG250 = E("GOG-250 (NRG/GOG; NCT01012297)", "gemcitabine-docetaxel plus bevacizumab vs plus placebo, chemotherapy-naive metastatic uterine leiomyosarcoma", [
    "Randomised, double-blind phase III; 107 of 130 planned patients (bevacizumab 53, placebo 54), 2009-2013, stopped for futility. Primary endpoint: PFS. Lower doses after previous pelvic RT (gemcitabine 675 instead of 900 mg/m2, docetaxel 60 instead of 75 mg/m2).",
    "Hensley ML, Miller A, O'Malley DM, et al. Randomized phase III trial of gemcitabine plus docetaxel plus bevacizumab or placebo as first-line treatment for metastatic uterine leiomyosarcoma: an NRG Oncology/Gynecologic Oncology Group study. J Clin Oncol 2015;33(10):1180-1185. "
    + PL("Randomized phase III trial of gemcitabine plus docetaxel plus bevacizumab or placebo as first-line treatment for metastatic uterine leiomyosarcoma: an NRG Oncology/Gynecologic Oncology Group study", "Hensley", 2015, pmid=25713428, doi="10.1200/JCO.2014.58.3781") + ".",
    "Outcomes (bevacizumab vs placebo): median PFS 4.2 vs 6.2 months, HR 1.12 (95% CI 0.74-1.70), p=0.58; median OS 23.3 vs 26.9 months, HR 1.07 (95% CI 0.63-1.81), p=0.81; response 35.8% vs 31.5%.",
    "Conclusion: bevacizumab added nothing to gemcitabine-docetaxel.",
], read=[PMC("PMC4372854")], tags=["Stopped early"])

TAXOGEM = E("TAXOGEM (France; NCT00227669)", "gemcitabine plus docetaxel vs gemcitabine alone, second line after anthracycline, uterine or non-uterine leiomyosarcoma", [
    "Randomised phase II, stratified by site; 90 patients (46 uterine). Primary endpoint: objective response.",
    "Pautier P, Floquet A, Penel N, et al. Randomized multicenter and stratified phase II study of gemcitabine alone versus gemcitabine and docetaxel in patients with metastatic or relapsed leiomyosarcomas: a Federation Nationale des Centres de Lutte Contre le Cancer (FNCLCC) French Sarcoma Group study (TAXOGEM study). Oncologist 2012;17(9):1213-1220. "
    + PL("Randomized multicenter and stratified phase II study of gemcitabine alone versus gemcitabine and docetaxel in patients with metastatic or relapsed leiomyosarcomas: a Federation Nationale des Centres de Lutte Contre le Cancer (FNCLCC) French Sarcoma Group Study (TAXOGEM study)", "Pautier", 2012, pmid=22907974, doi="10.1634/theoncologist.2011-0467") + ".",
    "Outcomes in uterine leiomyosarcoma (combination vs gemcitabine): response 24% vs 19%; median PFS 4.7 vs 5.5 months; median OS 23 vs 20 months.",
    "Toxicity: more with the combination, including one toxic death.",
    "Conclusion: both options had similar activity; gemcitabine alone was less toxic.",
], read=[PMC("PMC3448415")], tags=["Randomised phase II"])

TRABU = E("ET743-SAR-3007, uterine subgroup (NCT01343277)", "trabectedin vs dacarbazine after anthracycline, uterine leiomyosarcoma", [
    "Post hoc subgroup of the phase III trial: 232 women (trabectedin 144, dacarbazine 88); previous RT in 49% and 36%.",
    "Hensley ML, Patel SR, von Mehren M, et al. Efficacy and safety of trabectedin or dacarbazine in patients with advanced uterine leiomyosarcoma after failure of anthracycline-based chemotherapy: subgroup analysis of a phase 3, randomized clinical trial. Gynecol Oncol 2017;146(3):531-537. "
    + PL("Efficacy and safety of trabectedin or dacarbazine in patients with advanced uterine leiomyosarcoma after failure of anthracycline-based chemotherapy: Subgroup analysis of a phase 3, randomized clinical trial", "Hensley", 2017, pmid=28651804, doi="10.1016/j.ygyno.2017.06.018") + ".",
    "Outcomes (trabectedin vs dacarbazine): median PFS 4.0 vs 1.5 months, HR 0.57, p=0.0012; median OS 13.4 vs 12.9 months, HR 0.89, p=0.51; response 11% vs 9%.",
    "Toxicity: grade 3 or 4 treatment-related events 69% vs 42%; two treatment-related deaths with trabectedin.",
    "Conclusion: longer PFS without an OS gain; exploratory.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/pmid/28651804/")])

ERIB = E("Eribulin vs dacarbazine, leiomyosarcoma subgroup (study 309; NCT01327885)", "eribulin vs dacarbazine, pretreated advanced leiomyosarcoma", [
    "Subgroup of a randomised phase III trial: 309 patients with leiomyosarcoma (eribulin 157, dacarbazine 152), 131 uterine (68 vs 63).",
    "Blay JY, Schoffski P, Bauer S, et al. Eribulin versus dacarbazine in patients with leiomyosarcoma: subgroup analysis from a phase 3, open-label, randomised study. Br J Cancer 2019;120(11):1026-1032. "
    + PL("Eribulin versus dacarbazine in patients with leiomyosarcoma: subgroup analysis from a phase 3, open-label, randomised study", "Blay", 2019, pmid=31065111, doi="10.1038/s41416-019-0462-1") + ".",
    "Outcomes (eribulin vs dacarbazine): all leiomyosarcoma OS 12.7 vs 13.0 months, HR 0.93 (95% CI 0.71-1.20); uterine OS 9.4 vs 12.3 months, HR 1.25 (95% CI 0.83-1.87); uterine PFS 1.4 vs 2.6 months, HR 1.57 (95% CI 1.05-2.35).",
    "Conclusion: eribulin was comparable to dacarbazine in leiomyosarcoma overall; the uterine subgroup showed no sign of benefit.",
], read=[PMC("PMC6738064")])

PAZO = E("Pazopanib, uterine sarcoma analysis (EORTC 62043 and 62072/PALETTE)", "44 pazopanib-treated patients with uterine sarcoma, compared with non-uterine sarcoma", [
    "Retrospective analysis of patients from a phase II trial (10) and the phase III PALETTE trial (34); 39 of 44 had leiomyosarcoma.",
    "Benson C, Ray-Coquard I, Sleijfer S, et al. Outcome of uterine sarcoma patients treated with pazopanib: a retrospective analysis based on two EORTC Soft Tissue and Bone Sarcoma Group clinical trials 62043 and 62072. Gynecol Oncol 2016;142(1):89-94. "
    + PL("Outcome of uterine sarcoma patients treated with pazopanib: A retrospective analysis based on two European Organisation for Research and Treatment of Cancer (EORTC) Soft Tissue and Bone Sarcoma Group (STBSG) clinical trials 62043 and 62072", "Benson", 2016, pmid=27012429) + ".",
    "Outcomes: response 11% (all leiomyosarcoma); median PFS 3.0 months (uterine) vs 4.5 months (non-uterine); median OS 17.5 vs 11.1 months, p=0.35.",
], read=[("BVS abstract", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-27012429")], tags=["Retrospective", "Abstract only"])

ANNOUNCE = E("ANNOUNCE (NCT02451943)", "doxorubicin plus olaratumab vs plus placebo, advanced soft tissue sarcoma", [
    "Randomised, double-blind phase III; 509 patients, 234 with leiomyosarcoma, 94 of them with a uterine primary.",
    "Tap WD, Wagner AJ, Schoffski P, et al. Effect of doxorubicin plus olaratumab vs doxorubicin plus placebo on survival in patients with advanced soft tissue sarcomas: the ANNOUNCE randomized clinical trial. JAMA 2020;323(13):1266-1276. "
    + PL("Effect of Doxorubicin Plus Olaratumab vs Doxorubicin Plus Placebo on Survival in Patients With Advanced Soft Tissue Sarcomas: The ANNOUNCE Randomized Clinical Trial", "Tap", 2020, pmid=32259228, doi="10.1001/jama.2020.1707") + ".",
    "Outcomes (olaratumab vs placebo): leiomyosarcoma OS 21.6 vs 21.9 months, HR 0.95 (95% CI 0.69-1.31), and median PFS 4.3 vs 6.9 months; all patients OS 20.4 vs 19.7 months, HR 1.05 (95% CI 0.84-1.30). Uterine results are not given separately in the text.",
    "Conclusion: no survival benefit; the earlier phase II result was not confirmed.",
], read=[PMC("PMC7139275")])

A092104 = E("Alliance A092104 (NCT05432791)", "olaparib plus temozolomide vs investigator's choice (trabectedin or pazopanib), pretreated advanced uterine leiomyosarcoma", [
    "Randomised phase II/III; 74 patients in the phase II part (37 per arm; 6 controls never started treatment). Primary endpoint of phase II: PFS. Olaparib 200 mg twice daily plus temozolomide 75 mg/m2, days 1-7 of 21.",
    "Van Tine BA, Allred JB, Hensley ML, et al. Alliance A092104: a randomized phase 2/3 study of olaparib plus temozolomide versus investigator's choice for the treatment of patients with advanced uterine leiomyosarcoma after progression on prior chemotherapy. J Clin Oncol 2025;43(16 suppl):11507. "
    + PL("Alliance A092104: A randomized phase 2/3 study of olaparib plus temozolomide versus investigator's choice for the treatment of patients with advanced uterine leiomyosarcoma after progression on prior chemotherapy", "Van Tine", 2025, doi="10.1200/JCO.2025.43.16_suppl.11507") + ".",
    ("Outcomes (olaparib-temozolomide vs control):", [
        "Median PFS 3.2 vs 5.6 months, HR 1.00 (abstract); the figures reported from the ASCO 2025 presentation are 3.2 vs 5.5 months, stratified HR 1.16 (95% CI 0.67-1.99), p=0.70.",
        "Median OS 19.3 vs 12.9 months, HR 0.70 (95% CI 0.33-1.47), immature.",
    ]),
    "Conclusion: PFS endpoint not met; closed for futility, so the phase III part did not open. It did not confirm the single-arm phase II (NCI 10250, 22 patients: response 27%, median PFS 6.9 months).",
], read=[("University of Miami record of the abstract", "https://scholarship.miami.edu/esploro/outputs/journalArticle/Alliance-A092104-A-randomized-phase-23/991032725127302976"), ("OncLive, ASCO 2025", "https://www.onclive.com/view/olaparib-temozolomide-fails-to-meet-pfs-end-point-in-previously-treated-advanced-uterine-leiomyosarcoma"), ("ASCO 2023 trial-in-progress abstract", "https://ace.asco.org/content/407770/abstract/226105")], tags=["Randomised phase II", "Congress report only"])

CABO = E("EORTC 62113-55115 (IRCI 006; NCT01979393)", "maintenance cabozantinib vs placebo after doxorubicin with or without ifosfamide, high-grade uterine sarcoma without progression", [
    "Randomised, double-blind phase II; 115 enrolled, 59 randomised (cabozantinib 30, placebo 29), 2015-2021. Undifferentiated sarcoma 46%, high-grade leiomyosarcoma 39%, high-grade endometrial stromal sarcoma 10%, high-grade adenosarcoma 5%. Primary endpoint: PFS at 4 months. Crossover to cabozantinib at progression in 72% of the placebo arm.",
    "Ray-Coquard I, Hatcher H, Casado Herraez A, et al. Cabozantinib as maintenance therapy in high grade uterine sarcoma after stabilization or response to doxorubicin +/- ifosfamide regimen: results from EORTC 62113-55115-STBSG-GCG (85MO). ESMO Rare Cancers 2026;5(suppl):100291 (ESMO Sarcoma and Rare Cancers Congress, March 2026). "
    + PL("Cabozantinib as maintenance therapy in high grade uterine sarcoma after stabilization or response to doxorubicin +/- ifosfamide regimen: Results from EORTC 62113-55115-STBSG-GCG", "Ray-Coquard", 2026, doi="10.1016/j.esmorc.2026.100291") + ".",
    ("Outcomes (cabozantinib vs placebo), median follow-up 29 months:", [
        "4-month PFS 43.3% vs 41.4%; median PFS 3.7 vs 3.7 months, HR 0.84 (95% CI 0.43-1.64).",
        "Median OS 27.7 vs 28.4 months, HR 1.54 (95% CI 0.59-4.00).",
    ]),
    "Toxicity: grade 3 or higher 65.5% vs 14.8%; one fatal pulmonary embolism with cabozantinib.",
    "Conclusion: maintenance cabozantinib did not improve PFS or OS.",
], read=[("OncLive, March 2026", "https://www.onclive.com/view/cabozantinib-maintenance-fails-to-produce-survival-or-toxicity-benefit-in-high-grade-uterine-sarcoma"), ("White Rose repository record", "https://eprints.whiterose.ac.uk/id/eprint/241730/")], tags=["Randomised phase II", "Congress report only"])


# ============================================================== radiotherapy

EORTC = E("EORTC 55874, further figures (Europe; NCT00002459)", "pelvic RT vs observation, completely resected stage I-II uterine sarcoma", [
    "Update of the trial above. 224 patients, 112 per arm, accrued over 13 years in 36 institutions; the abstract gives the pelvic dose as 51 Gy in 28 fractions. The 99 leiomyosarcomas were staged by the older FIGO system.",
    "Reed NS, Mangioni C, Malmstrom H, et al. Phase III randomised study to evaluate the role of adjuvant pelvic radiotherapy in the treatment of uterine sarcomas stages I and II: an European Organisation for Research and Treatment of Cancer Gynaecological Cancer Group Study (protocol 55874). Eur J Cancer 2008;44(6):808-818. "
    + PL("Phase III randomised study to evaluate the role of adjuvant pelvic radiotherapy in the treatment of uterine sarcomas stages I and II: an European Organisation for Research and Treatment of Cancer Gynaecological Cancer Group Study (protocol 55874)", "Reed", 2008, pmid=18378136, doi="10.1016/j.ejca.2008.01.019") + ".",
    ("Outcomes (RT vs observation):", [
        "Local relapses 14 vs 24, p=0.004; no effect on PFS or OS.",
        "Leiomyosarcoma, any local recurrence: 20% vs 32%; not significant, and no survival gain (figures as quoted by Wong 2013). The German S2k guideline quotes local recurrence of 20% vs 24% from this trial, so secondary sources disagree.",
        "Carcinosarcoma, any local recurrence: 24% vs 47%, without a PFS or OS gain (figures as quoted in the GOG-261 paper). OS HR 1.58 (95% CI 0.83-3.01) in 92 patients with carcinosarcoma, as quoted in a 2020 review, which counts the median follow-up as 6.8 years.",
    ]),
    "Toxicity: no unexpected toxicity of RT.",
    "Conclusion: pelvic RT improved local control in carcinosarcoma but not in leiomyosarcoma, and did not change survival.",
], read=[("Europe PMC abstract", "https://europepmc.org/article/MED/18378136"), ("Wong 2013, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3679953/"), ("GOG-261, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8937015/"), ("Vordermark 2020, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7760981/"), ("German S2k guideline, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9715351/")], tags=["Abstract only"])

SARCGYN = E("SARCGYN, further figures (French Sarcoma Group)", "doxorubicin-ifosfamide-cisplatin then pelvic RT vs pelvic RT alone, stage I-III uterine sarcoma", [
    "Details of the trial above, listed there under \"All stages\". Randomised phase III; 81 patients (chemotherapy then RT 39, RT alone 42), stopped for poor recruitment; powered for a 20-point gain in 3-year progression-free survival. Stage I 52, II 16, III 13; leiomyosarcoma 53, carcinosarcoma 19, undifferentiated 9. Chemotherapy: doxorubicin 50 mg/m2, ifosfamide 3 g/m2 days 1-2, cisplatin 75 mg/m2, 4 cycles. The abstract does not give the RT dose.",
    "Pautier P, Floquet A, Gladieff L, et al. A randomized clinical trial of adjuvant chemotherapy with doxorubicin, ifosfamide, and cisplatin followed by radiotherapy versus radiotherapy alone in patients with localized uterine sarcomas (SARCGYN study). A study of the French Sarcoma Group. Ann Oncol 2013;24(4):1099-1104. "
    + PL("A randomized clinical trial of adjuvant chemotherapy with doxorubicin, ifosfamide, and cisplatin followed by radiotherapy versus radiotherapy alone in patients with localized uterine sarcomas (SARCGYN study)", "Pautier", 2013, pmid=23139262, doi="10.1093/annonc/mds545") + ".",
    "Outcomes (chemotherapy then RT vs RT), median follow-up 4.3 years: 3-year DFS 55% vs 41%, p=0.048; 3-year OS 81% vs 69%, p=0.41; recurrences 15 vs 26.",
    "Toxicity of chemotherapy (37 patients): grade 3-4 thrombocytopenia 76%, febrile neutropenia 22%, two toxic deaths.",
    "Conclusion: chemotherapy before RT improved DFS at the limit of significance, in a small mixed-histology trial, without a significant OS gain. Both arms had RT, so it does not test RT.",
], read=[("Europe PMC abstract", "https://europepmc.org/article/MED/23139262")], tags=["Stopped early", "Abstract only"])

SAMPATH = E("Sampath registry analysis (USA)", "adjuvant RT vs surgery alone, uterine sarcoma of all types", [
    "National Oncology Database; 3,650 patients, of whom 2,206 without metastases had definitive surgery. Median follow-up 59 months.",
    "Sampath S, Schultheiss TE, Ryu JK, Wong JYC. The role of adjuvant radiation in uterine sarcomas. Int J Radiat Oncol Biol Phys 2010;76(3):728-734. "
    + PL("The role of adjuvant radiation in uterine sarcomas", "Sampath", 2010, doi="10.1016/j.ijrobp.2009.02.077") + ".",
    "Outcomes: 5-year OS 37% in all patients. Among operated patients 5-year freedom from loco-regional failure was 87%; adjuvant RT vs surgery alone HR 0.4, p&lt;0.001, a 53% lower 5-year risk of loco-regional failure.",
    "Limits: not randomised; reasons for giving RT are unknown.",
], read=[("Library record of the abstract", "https://opact.sdu.edu.tr/vufind/SummonRecord/FETCH-LOGICAL-c444t-d37e0d88af3668d3e94f436ef05bf8b5cfe610a547970c07665c55cf52229c483")], tags=["Retrospective", "Abstract only"])

DIGGS = E("Diggs, stage II-III leiomyosarcoma (USA)", "adjuvant RT or chemotherapy vs none, stage II or III uterine leiomyosarcoma", [
    "National Cancer Database 2004-2016; 890 patients; weighted by inverse probability of treatment. Use of RT fell from 26.7% (2010) to 10.4% (2016) while chemotherapy rose from 62.2% to 70.4%.",
    "Diggs A, Sia TY, Huang Y, et al. Utilization and outcomes of adjuvant therapy for stage II and III uterine leiomyosarcoma. Gynecol Oncol 2022;166(2):308-316. "
    + PL("Utilization and outcomes of adjuvant therapy for stage II and III uterine leiomyosarcoma", "Diggs", 2022, pmid=35660331, doi="10.1016/j.ygyno.2022.05.018") + ".",
    ("Outcomes (all-cause mortality):", [
        "RT vs no RT: stage II HR 0.74 (95% CI 0.53-0.99); stage III HR 0.43 (95% CI 0.18-0.99).",
        "Chemotherapy vs none: stage II HR 0.93 (95% CI 0.70-1.20); stage III HR 0.70 (95% CI 0.45-0.98).",
    ]),
    "Limits: registry data; local control is not recorded.",
], read=[("MSK Synapse abstract", "https://synapse.mskcc.org/synapse/works/196424")], tags=["Retrospective", "Abstract only"])

SEER = E("SEER analyses of adjuvant RT", "leiomyosarcoma, carcinosarcoma and other uterine sarcomas after hysterectomy", [
    "Li Y, et al. Outcome of adjuvant radiotherapy after total hysterectomy in patients with uterine leiomyosarcoma or carcinosarcoma: a SEER-based study. BMC Cancer 2019. "
    + PL("Outcome of adjuvant radiotherapy after total hysterectomy in patients with uterine leiomyosarcoma or carcinosarcoma: a SEER-based study", "Li", 2019, pmid=31307426) + ". 1,635 patients, stage I-III (566 leiomyosarcoma, 1,069 carcinosarcoma). Leiomyosarcoma: no significant association of any RT with mortality. Carcinosarcoma, overall mortality vs no RT: EBRT HR 0.72 (95% CI 0.53-0.99), brachytherapy HR 0.55 (95% CI 0.37-0.80), both HR 0.47 (95% CI 0.29-0.77).",
    "Hao Z, Yang S. The role of postoperative radiotherapy in patients with uterine sarcomas: a PSM-IPTW analysis based on SEER database. Front Surg 2022;9:985654. "
    + PL("The role of postoperative radiotherapy in patients with uterine sarcomas: A PSM-IPTW analysis based on SEER database", "Hao", 2022, doi="10.3389/fsurg.2022.985654") + ". 2,897 patients, 413 with RT: weighted OS HR 0.81 (95% CI 0.69-0.95), but cancer-specific survival HR 1.13 (95% CI 0.97-1.33). RT looked detrimental in stage I.",
    "Huang YX, Lin YZ, Li YM, et al. Adjuvant radiotherapy shows benefit in selected stage I uterine sarcoma: a risk scoring system based on a population analysis. Cancer Med 2022. "
    + PL("Adjuvant radiotherapy shows benefit in selected stage I uterine sarcoma: A risk scoring system based on a population analysis", "Huang", 2022, pmid=35277934, doi="10.1002/cam4.4643") + ". 947 stage I patients, 118 with RT: 5-year disease-specific survival with vs without RT 100% vs 98% in the low-risk group (p=0.77) and 78% vs 47% in the high-risk group (p=0.02).",
    "Limits: SEER lacks chemotherapy detail, RT dose, margins and local control, and patients were selected for RT.",
], read=[("Li 2019, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6631553/"), ("Hao 2022, Frontiers", "https://www.frontiersin.org/journals/surgery/articles/10.3389/fsurg.2022.985654/full"), ("Huang 2022, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9302311/")], tags=["Retrospective"])

ESSNCDB = E("Seagle, endometrial stromal sarcoma (USA)", "outcome by grade and by adjuvant treatment", [
    "National Cancer Database 1998-2013; 2,414 low-grade and 1,383 high-grade endometrial stromal sarcomas.",
    "Seagle BL, Shilpi A, Buchanan S, Goodman C, Shahabi S. Low-grade and high-grade endometrial stromal sarcoma: a National Cancer Database study. Gynecol Oncol 2017;146(2):254-262. "
    + PL("Low-grade and high-grade endometrial stromal sarcoma: A National Cancer Database study", "Seagle", 2017, pmid=28596015, doi="10.1016/j.ygyno.2017.05.036") + ".",
    ("Outcomes:", [
        "5-year survival 90.5% (low grade) vs 32.6% (high grade); median 19.9 months in high grade.",
        "High grade: longer survival with adjuvant RT (time ratio 1.57, 95% CI 1.32-1.87) and with adjuvant chemotherapy (time ratio 1.36, 95% CI 1.17-1.58). A time ratio above 1 means longer survival.",
    ]),
    "Limits: observational; selection for treatment cannot be excluded.",
], read=[("MD Anderson publication record", "https://mdanderson.elsevierpure.com/en/publications/low-grade-and-high-grade-endometrial-stromal-sarcoma-a-national-c")], tags=["Retrospective", "Abstract only"])

# ============================================================== carcinosarcoma

GOG150 = E("GOG-150 (USA)", "whole abdominal RT vs cisplatin-ifosfamide-mesna, optimally resected stage I-IV uterine carcinosarcoma", [
    "Hazard ratios and failure sites of the trial described on the " + wiki("Uterine_Sarcoma/Overview", "Uterine Sarcoma Overview page") + ". Randomised phase III; 232 enrolled, 206 eligible (RT 105, chemotherapy 101), December 1993 - March 2005. Stage I 31%, II 13%, III 45%, IV 12%.",
    "Wolfson AH, Brady MF, Rocereto T, et al. A Gynecologic Oncology Group randomized phase III trial of whole abdominal irradiation (WAI) vs. cisplatin-ifosfamide and mesna (CIM) as post-surgical therapy in stage I-IV carcinosarcoma (CS) of the uterus. Gynecol Oncol 2007;107(2):177-185. "
    + PL("A gynecologic oncology group randomized phase III trial of whole abdominal irradiation (WAI) vs. cisplatin-ifosfamide and mesna (CIM) as post-surgical therapy in stage I-IV carcinosarcoma (CS) of the uterus", "Wolfson", 2007, pmid=17822748, doi="10.1016/j.ygyno.2007.07.070") + ".",
    "RT: whole abdomen 30 Gy in 1 Gy twice daily, from August 1996 in 1.5 Gy once daily; pelvic boost to about 50 Gy in total. Chemotherapy: 3 cycles; 85% completed them. No vaginal brachytherapy in the protocol.",
    ("Outcomes, median follow-up 5.3 years, chemotherapy relative to RT (adjusted for stage and age):", [
        "Recurrence HR 0.79 (95% CI 0.53-1.18), p=0.25; 5-year recurrence 58% (RT) vs 52% (chemotherapy).",
        "Death HR 0.71 (95% CI 0.48-1.05), p=0.085; 5-year survival about 35% (RT) vs 45% (chemotherapy).",
        "First recurrence, RT vs chemotherapy: vagina 4 vs 10, pelvis 14 vs 14, abdomen 29 vs 19, lung 14 vs 14.",
    ]),
    "Toxicity: late grade 3-4 gastrointestinal 6 (RT) vs 0; anaemia 1 vs 11 and neuropathy 0 vs 9 (chemotherapy worse). Treatment deaths: 2 with RT (hepatitis), 1 with chemotherapy.",
    "Conclusion: no significant difference, but the results favoured combination chemotherapy for later trials.",
], read=[PMC("PMC2752331")])

GOG261 = E("GOG-261 (NRG Oncology; NCT00954174)", "paclitaxel-carboplatin vs paclitaxel-ifosfamide, uterine or ovarian carcinosarcoma, chemotherapy-naive", [
    "Randomised phase III, non-inferiority; uterine cohort 449 eligible patients (paclitaxel-carboplatin 228, paclitaxel-ifosfamide 221), August 2009 - March 2014. Stage I 40%, II 6%, III 31%, IV 15%, recurrent 8%; 13% had previous RT. Primary endpoint: OS. Paclitaxel 175 mg/m2 plus carboplatin AUC 6, or ifosfamide 1.6 g/m2 days 1-3 plus paclitaxel 135 mg/m2, 6-10 cycles.",
    "Powell MA, Filiaci VL, Hensley ML, et al. Randomized phase III trial of paclitaxel and carboplatin versus paclitaxel and ifosfamide in patients with carcinosarcoma of the uterus or ovary: an NRG Oncology trial. J Clin Oncol 2022;40(9):968-977. "
    + PL("Randomized Phase III Trial of Paclitaxel and Carboplatin Versus Paclitaxel and Ifosfamide in Patients With Carcinosarcoma of the Uterus or Ovary: An NRG Oncology Trial", "Powell", 2022, pmid=35007153, doi="10.1200/JCO.21.02050") + ".",
    ("Outcomes in the uterine cohort (carboplatin vs ifosfamide arm), median follow-up 61 months:", [
        "Median OS 37 vs 29 months; HR 0.87 (90% CI 0.70-1.075), p&lt;0.01 for non-inferiority, p=0.14 for superiority.",
        "Median PFS 16 vs 12 months; HR 0.73 (95% CI 0.58-0.93).",
        "Stage III-IV: OS HR 0.74 (95% CI 0.54-1.01), PFS HR 0.65 (95% CI 0.48-0.88).",
        "PFS and OS were similar with or without previous RT (post hoc).",
    ]),
    "Toxicity: grade 3 or higher haematological 82% vs 50%; confusion and genitourinary bleeding more frequent with ifosfamide. Quality of life did not differ.",
    "Conclusion: paclitaxel-carboplatin was not inferior and should be the standard for uterine carcinosarcoma. The authors call the role of RT, above all in early stage, unclear.",
], read=[PMC("PMC8937015")])

GOG108 = E("GOG-108 (USA)", "ifosfamide plus cisplatin vs ifosfamide alone, advanced, persistent or recurrent uterine carcinosarcoma, no previous chemotherapy", [
    "Randomised phase III; 224 patients entered, 194 evaluable. Ifosfamide 1.5 g/m2 days 1-5 with mesna every 3 weeks for up to 8 courses, with or without cisplatin 20 mg/m2 days 1-5.",
    "Sutton G, Brunetto VL, Kilgore L, et al. A phase III trial of ifosfamide with or without cisplatin in carcinosarcoma of the uterus: a Gynecologic Oncology Group study. Gynecol Oncol 2000;79(2):147-153. "
    + PL("A phase III trial of ifosfamide with or without cisplatin in carcinosarcoma of the uterus: A Gynecologic Oncology Group study", "Sutton", 2000, pmid=11063636, doi="10.1006/gyno.2000.6001") + ".",
    "Outcomes (combination vs ifosfamide): response 54% vs 36%; pelvic response 61% vs 47%; PFS relative risk 0.73 (upper 95% confidence limit 0.94), one-sided p=0.02; OS relative risk 0.80 (upper 95% confidence limit 1.03), one-sided p=0.071.",
    "Toxicity (combination vs ifosfamide): grade 3-4 granulocytopenia 60% vs 36%, neuropathy 12% vs 1%. Treatment may have contributed to 6 deaths with the full-dose combination.",
    "Conclusion: a small PFS gain that, in the authors' view, may not justify the added toxicity.",
], read=[("Penn State publication record", "https://pure.psu.edu/en/publications/a-phase-iii-trial-of-ifosfamide-with-or-without-cisplatin-in-carc/")], tags=["Abstract only"])

GOG161 = E("GOG-161 (USA; NCT00003128)", "ifosfamide plus paclitaxel vs ifosfamide alone, advanced uterine carcinosarcoma", [
    "Randomised phase III; 214 patients, 179 eligible (combination 88, ifosfamide 91). Ifosfamide 2.0 g/m2 days 1-3, or ifosfamide 1.6 g/m2 days 1-3 plus paclitaxel 135 mg/m2 with filgrastim, every 3 weeks for up to 8 cycles.",
    "Homesley HD, Filiaci V, Markman M, et al. Phase III trial of ifosfamide with or without paclitaxel in advanced uterine carcinosarcoma: a Gynecologic Oncology Group study. J Clin Oncol 2007;25(5):526-531. "
    + PL("Phase III trial of ifosfamide with or without paclitaxel in advanced uterine carcinosarcoma: a Gynecologic Oncology Group Study", "Homesley", 2007, pmid=17290061) + ".",
    "Outcomes (combination vs ifosfamide): median OS 13.5 vs 8.4 months, HR 0.69 (95% CI 0.49-0.97), p=0.03; median PFS 5.8 vs 3.6 months, HR 0.71 (95% CI 0.51-0.97), p=0.03; response 45% vs 29%.",
    "Toxicity: sensory neuropathy (any grade) 30% vs 8%.",
    "Conclusion: paclitaxel improved OS; the combination became the control arm of GOG-261.",
], read=[("University of Kentucky publication record", "https://scholars.uky.edu/en/publications/phase-iii-trial-of-ifosfamide-with-or-without-paclitaxel-in-advan/")], tags=["Abstract only"])

COCHRANE = E("Cochrane review 2013 (Galaal)", "adjuvant RT and/or chemotherapy after surgery, uterine carcinosarcoma", [
    "3 randomised trials, 579 women, searched to November 2012: whole abdominal RT vs chemotherapy (GOG-150), and combination chemotherapy vs ifosfamide alone (2 trials, 373 women, stage III-IV, persistent or recurrent).",
    "Galaal K, et al. Adjuvant radiotherapy and/or chemotherapy after surgery for uterine carcinosarcoma. Cochrane Database Syst Rev 2013;(2):CD006812. "
    + PL("Adjuvant radiotherapy and/or chemotherapy after surgery for uterine carcinosarcoma", "Galaal", 2013, doi="10.1002/14651858.CD006812.pub3") + ".",
    ("Outcomes:", [
        "Combination vs ifosfamide alone: OS HR 0.75 (95% CI 0.60-0.94), PFS HR 0.72 (95% CI 0.58-0.90).",
        "Abdominal RT vs chemotherapy (one trial): OS HR 0.71 (95% CI 0.48-1.05), PFS HR 0.79 (95% CI 0.53-1.18). These are the GOG-150 figures, in which a value below 1 favours chemotherapy.",
    ]),
    "Conclusion: abdominal RT was not associated with better survival; combination chemotherapy was better than ifosfamide alone in advanced disease.",
], read=[("Cochrane summary", "https://www.cochrane.org/CD006812")], tags=["Meta-analysis"])

POLIO = E("Polio, stage I (USA)", "no treatment, chemotherapy, RT or both, stage I uterine carcinosarcoma", [
    "National Cancer Database; 8,394 patients.",
    "Polio A, Goodheart M, Gonzalez-Bosquet J, Wagner V. Improved overall survival with combined chemotherapy and radiation in stage I uterine carcinosarcoma: a National Cancer Database study. Gynecol Oncol 2025;200(suppl 1):100 (SGO 2025). "
    + PL("Improved overall survival with combined chemotherapy and radiation in stage I uterine carcinosarcoma: A National Cancer Database study", "Polio", 2025, doi="10.1016/j.ygyno.2025.04.098") + ".",
    ("Outcomes:", [
        "5-year OS 69.9% (both), 59.7% (chemotherapy), 54.8% (RT), 51.1% (none).",
        "Both vs chemotherapy alone: adjusted HR 0.57; stage IA 76.1% vs 66.9%, stage IB 66.1% vs 54.0%.",
        "With combined treatment, vaginal brachytherapy was associated with better OS than EBRT (adjusted HR 0.76).",
    ]),
    "Limits: registry data; confounding by fitness and stage is likely.",
], read=[("University of Iowa record", "https://iro.uiowa.edu/esploro/outputs/abstract/Improved-overall-survival-with-combined-chemotherapy/9984969239202771")], tags=["Retrospective", "Congress report only"])

# ============================================================== guidelines

SAMP = GR("Sampath registry (2010)", "The role of adjuvant radiation in uterine sarcomas", "Sampath", 2010, doi="10.1016/j.ijrobp.2009.02.077")
G55874 = GR("EORTC 55874 (2008)", "Phase III randomised study to evaluate the role of adjuvant pelvic radiotherapy in the treatment of uterine sarcomas stages I and II (protocol 55874)", "Reed", 2008, pmid=18378136)
GSARC = GR("SARCGYN (2013)", "A randomized clinical trial of adjuvant chemotherapy with doxorubicin, ifosfamide, and cisplatin followed by radiotherapy versus radiotherapy alone in patients with localized uterine sarcomas (SARCGYN study)", "Pautier", 2013, pmid=23139262)
G277 = GR("GOG-0277 (2018)", "Adjuvant Gemcitabine Plus Docetaxel Followed by Doxorubicin Versus Observation for High-Grade Uterine Leiomyosarcoma", "Hensley", 2018, pmid=30289732)
GDIGGS = GR("Diggs, stage II-III (2022)", "Utilization and outcomes of adjuvant therapy for stage II and III uterine leiomyosarcoma", "Diggs", 2022, pmid=35660331)
GLMS04 = GR("LMS-04 (2024)", "Doxorubicin-Trabectedin with Trabectedin Maintenance in Leiomyosarcoma", "Pautier", 2024, doi="10.1056/NEJMoa2403394")
GPMH = GR("Princess Margaret (2013)", "Postoperative radiotherapy improves local control and survival in patients with uterine leiomyosarcoma", "Wong", 2013, pmid=23705661)
GSEAG = GR("Seagle ESS (2017)", "Low-grade and high-grade endometrial stromal sarcoma: A National Cancer Database study", "Seagle", 2017, pmid=28596015)
TRIALREF = "The supporting papers are studies that NeoRO links to the topic, not the guideline's own reference list."

ESGO = G("top", "ESGO/EURACAN/GCIG 2024 (Europe, international): uterine sarcomas", [
    ("Leiomyosarcoma, stage I, adjuvant RT:", "\"Post-operative radiotherapy is not the standard of care after hysterectomy.\"" + refs(G55874, SAMP, GPMH), "[I, D]"),
    ("Leiomyosarcoma, stage II-III, RT:", "pelvic RT may be an option when surgery is not feasible or after R1/R2 resection. Postoperative RT may be considered for high-grade disease with cervical or parametrial involvement or positive margins." + refs(GDIGGS, GPMH), "[IV, C]"),
    ("Leiomyosarcoma, relapse or metastases, RT:", "RT could be considered as an alternative to surgery, and for symptomatic local disease. The text names stereotactic ablative RT as an option in oligometastatic disease, without a graded recommendation.", "[III, C]"),
    ("High-grade endometrial stromal and undifferentiated sarcoma, RT:", "adjuvant RT is not standard after hysterectomy for localised disease [IV, D], but could be considered according to the risk of local recurrence [IV, C]. In relapse, RT can replace or accompany surgery and can palliate symptoms [IV, C]." + refs(GSEAG, G55874), ""),
    ("Low-grade endometrial stromal sarcoma, RT:", "adjuvant RT is not recommended for localised disease [I, D]. Palliative RT for symptomatic recurrent or metastatic disease [IV, B]." + refs(G55874), ""),
    ("Adenosarcoma, RT:", "not recommended in stage I [IV, D]. In stage II-IV postoperative RT could be considered for local control, without evidence of a survival benefit [IV, C].", ""),
    ("Adjuvant chemotherapy, leiomyosarcoma:", "not standard in stage I [IV, C]; can be considered in stage II-III [V, B]. Preoperative doxorubicin plus trabectedin in stage III to improve resectability [I, B]." + refs(G277, GSARC, GLMS04), ""),
    ("Adjuvant systemic treatment, other types:", "chemotherapy is not standard in stage I high-grade endometrial stromal or undifferentiated sarcoma [IV, D]. In low-grade endometrial stromal sarcoma endocrine therapy is not recommended in stage I [IV, D], can be considered in completely resected stage II-IV [IV, C], and tamoxifen is contraindicated [V, D].", ""),
    ("Surgery:", "no morcellation when sarcoma is suspected [II, A]. No routine systematic lymphadenectomy in early stage [III, D]; suspicious nodes should be removed [IV, B].", ""),
    ("Follow-up:", "every 3-4 months for 3 years, then every 6-12 months [V, B]. The guideline asks for long-term follow-up after pelvic RT because of late bowel, bladder and bone effects and second cancers after more than 10 years.", ""),
    ("Dose and volume:", "the guideline gives no RT dose, volume or technique.", ""),
], "Ray-Coquard I, Casali PG, Croce S, et al. ESGO/EURACAN/GCIG guidelines for the management of patients with uterine sarcomas. Int J Gynecol Cancer 2024;34:1499-1521. "
 + PL("ESGO/EURACAN/GCIG guidelines for the management of patients with uterine sarcomas", "Ray-Coquard", 2024, doi="10.1136/ijgc-2024-005823") + ". Read at " + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A4176290/view", "Leiden University repository") + ". " + TRIALREF)

ESMO = G("top", "ESMO-EURACAN-GENTURIS 2021 (Europe): soft tissue and visceral sarcomas, uterine part", [
    ("Adjuvant RT:", "\"Adjuvant RT is not recommended\" after standard surgery, because the only randomised trial showed no gain in relapse-free or overall survival." + refs(G55874), "[I, D]"),
    ("Postoperative RT in selected cases:", "\"can be an option in selected cases\" after multidisciplinary discussion. Factors named: local relapse, cervical or parametrial involvement, serosal involvement, undifferentiated histology." + refs(SAMP, GDIGGS, GPMH), "[IV, C]"),
    ("Surgery:", "en bloc total hysterectomy for localised leiomyosarcoma, endometrial stromal sarcoma and undifferentiated sarcoma.", "[IV, A]"),
    ("Morcellation, nodes and ovaries (no grades printed):", "morcellation outside endoscopic bags is discouraged; systematic lymphadenectomy has not been shown to be useful; the value of removing the ovaries is not established.", ""),
    ("Adjuvant chemotherapy:", "not standard in leiomyosarcoma, since its value is undetermined [IV, C]. In high-grade endometrial stromal sarcoma, adenosarcoma with sarcomatous overgrowth and undifferentiated sarcoma an individual decision may be justified [V, C]." + refs(G277, GSARC), ""),
    ("Adjuvant hormonal treatment, low-grade endometrial stromal sarcoma:", "not standard, but may be an option [IV, C]. Tamoxifen is contraindicated and oestrogen replacement should be avoided.", ""),
    ("Dose and volume:", "the uterine part gives no RT dose, volume or technique.", ""),
], "Gronchi A, Miah AB, Dei Tos AP, et al. Soft tissue and visceral sarcomas: ESMO-EURACAN-GENTURIS Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2021;32(11):1348-1365. "
 + PL("Soft tissue and visceral sarcomas: ESMO-EURACAN-GENTURIS Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Gronchi", 2021, pmid=34303806) + ". Read at " + a("https://iris.unito.it/bitstream/2318/1795615/1/Annals%20of%20Oncology.pdf", "University of Turin repository") + ". " + TRIALREF)

UK = G("top", "United Kingdom 2024: soft tissue sarcoma guidelines, gynaecological part", [
    ("Adjuvant pelvic RT:", "has not been shown to improve survival and is not routinely indicated for FIGO stage I and II disease. It could be considered for selected high-risk cases." + refs(G55874, SAMP, GPMH), "(IV,C)"),
    ("RT by histology (no grades printed):", "leiomyosarcoma: may be considered for serosal breach or parametrial involvement. High-grade endometrial stromal and undifferentiated sarcoma: an option. Low-grade endometrial stromal sarcoma: role uncertain." + refs(GSEAG, GDIGGS), ""),
    ("Surgery:", "total abdominal hysterectomy; lymphadenectomy is not routinely indicated [III,B]. Removal of both ovaries in endometrial stromal sarcoma, without hormone replacement afterwards [III,B]. \"Laparoscopic morcellation is contraindicated for uterine sarcoma\" (no grade printed).", ""),
    ("Adjuvant systemic treatment:", "chemotherapy is not routinely recommended in leiomyosarcoma, and there is no proven role for adjuvant therapy in adenosarcoma (no grades printed). Adjuvant oestrogen deprivation is not indicated [III,B]." + refs(G277, GSARC), ""),
], "Hayes AJ, Nixon IF, Strauss DC, et al. UK guidelines for the management of soft tissue sarcomas. Br J Cancer 2024;132:11-31. "
 + PL("UK guidelines for the management of soft tissue sarcomas", "Hayes", 2024, pmid=38734790, doi="10.1038/s41416-024-02674-y") + ". Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11724041/", "PMC full text") + ". " + TRIALREF)

GERMAN = G("top", "German-Austrian-Swiss S2k guideline (AWMF 015/074), April 2021 version: sarcoma of the uterus", [
    ("Leiomyosarcoma, adjuvant RT (2.E13):", "\"Radiotherapy should not be carried out after complete resection of a stage I/II leiomyosarcoma.\" The text allows RT after R1 or R2 resection or for locally advanced disease limited to the pelvis." + refs(G55874, GPMH), "consensus strength +++"),
    ("Low-grade endometrial stromal sarcoma (3.E11):", "\"Adjuvant radiotherapy must not be carried out.\"" + refs(GSEAG), "consensus strength +++"),
    ("High-grade endometrial stromal and undifferentiated sarcoma (4.E26):", "RT should not be carried out after complete resection. Chemotherapy is generally not given, but may be used in individual cases." + refs(GSEAG), "consensus strength +++"),
    ("Adenosarcoma and recurrence (text, no recommendation number):", "adjuvant RT is not currently indicated after complete resection of adenosarcoma. RT may be used palliatively for recurrence or metastases that cannot be completely resected.", ""),
    ("Adjuvant chemotherapy, leiomyosarcoma (2.E12):", "generally not given; may be used in individual cases with further risk factors." + refs(G277, GSARC), "consensus strength ++"),
    ("Surgery:", "complete removal of the uterus without morcellation or injury (2.E10, ++). No systematic lymphadenectomy if the nodes are unremarkable (2.E11, +++).", ""),
], "Denschlag D, Ackermann S, Battista MJ, et al. Sarcoma of the Uterus. Guideline of the DGGG, OEGGG and SGGG (S2k-Level, AWMF Registry No. 015/074, April 2021). Geburtshilfe Frauenheilkd 2022;82(12):1337-1367. "
 + PL("Sarcoma of the Uterus. Guideline of the DGGG, OEGGG and SGGG (S2k-Level, AWMF Registry No. 015/074, April 2021)", "Denschlag", 2022, pmid=36467974, doi="10.1055/a-1897-5124") + ". Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9715351/", "PMC full text")
 + ". <b>A newer version of June 2024 exists</b> (" + a("https://pubmed.ncbi.nlm.nih.gov/40195954/", "PubMed") + ") but could not be read, so check it before relying on this box. " + TRIALREF)

# ============================================================== short entries: morcellation, adenosarcoma, carcinosarcoma registries

MORC = E("Bogani, morcellation", "uterine leiomyosarcoma found unexpectedly: morcellated vs not morcellated", [
    "Systematic review and meta-analysis of 4 non-randomised studies; 202 patients (morcellated 75, not morcellated 127).",
    "Bogani G, Cliby WA, Aletti GD. Impact of morcellation on survival outcomes of patients with unexpected uterine leiomyosarcoma: a systematic review and meta-analysis. Gynecol Oncol 2015;137(1):167-172. "
    + PL("Impact of morcellation on survival outcomes of patients with unexpected uterine leiomyosarcoma: a systematic review and meta-analysis", "Bogani", 2015, pmid=25462199, doi="10.1016/j.ygyno.2014.11.011") + ".",
    "Outcomes (morcellated vs not): recurrence 62% vs 39%, OR 3.16 (95% CI 1.38-7.26); intra-abdominal recurrence 39% vs 9%, OR 4.11 (95% CI 1.92-8.81); death 48% vs 29%, OR 2.42 (95% CI 1.19-4.92). Extra-abdominal recurrence did not differ significantly.",
    "Conclusion: morcellation was associated with more intra-abdominal recurrence and death; the evidence is low-level.",
], read=[("University of Milan repository abstract", "https://air.unimi.it/handle/2434/586441")], tags=["Meta-analysis", "Retrospective"])

ADENO = E("Uterine adenosarcoma, MD Anderson series", "outcome by sarcomatous overgrowth and adjuvant treatment", [
    "Carroll A, Ramirez PT, Westin SN, et al. Uterine adenosarcoma: an analysis on management, outcomes, and risk factors for recurrence. Gynecol Oncol 2014;135(3):455-461. "
    + PL("Uterine adenosarcoma: An analysis on management, outcomes, and risk factors for recurrence", "Carroll", 2014) + ". 74 patients. Stage I recurrence 77% (17 of 22) with vs 22% (8 of 37) without sarcomatous overgrowth, p&lt;0.001; OS HR for overgrowth 2.45 (95% CI 1.26-4.76). Stage I with overgrowth, median OS with vs without adjuvant treatment of any kind 97.3 vs 55.4 months, p=0.18.",
    "The importance of lymphovascular invasion in uterine adenosarcomas: analysis of clinical, prognostic, and treatment outcomes. Int J Gynecol Cancer 2018;28(7):1297-1310. " + a("https://ijgc.bmj.com/content/28/7/1297.full.pdf", "Journal PDF")
    + ". Tumour registry 1982-2014, 165 patients. Adjuvant RT vs none: no significant difference in OS (p=0.17) or local recurrence-free survival (p=0.076).",
    "Conclusion: sarcomatous overgrowth, lymphovascular invasion and myometrial invasion carry the risk; no proven benefit of adjuvant RT. The two series probably share patients.",
], read=[("Houston Methodist publication record", "https://scholars.houstonmethodist.org/en/publications/uterine-adenosarcoma-an-analysis-on-management-outcomes-and-risk-/"), ("IJGC PDF", "https://ijgc.bmj.com/content/28/7/1297.full.pdf")], tags=["Retrospective"])

VORD = E("Vordermark review of registry data", "postoperative RT vs none, uterine carcinosarcoma", [
    "Structured review 2010 to October 2020 of prospective trials, meta-analyses and registry analyses.",
    "Vordermark D, Medenwald D, Izaguirre V, Sieker F, Marnitz S. The role of postoperative radiotherapy for carcinosarcoma of the uterus. Cancers (Basel) 2020;12(12):3573. "
    + PL("The Role of Postoperative Radiotherapy for Carcinosarcoma of the Uterus", "Vordermark", 2020, doi="10.3390/cancers12123573") + ".",
    ("Survival in the registries, as quoted in the review (HR below 1 favours RT):", [
        "SEER (Odei 2018), 3,538 patients, stage I-IV: RT HR 0.68 (95% CI 0.61-0.77). The Netherlands (Versluis 2018), 1,140 patients: RT HR 0.65 (95% CI 0.55-0.77).",
        "NCDB (Seagle 2017), 5,614 patients, stage I: vaginal brachytherapy HR 0.83 (95% CI 0.70-0.97). NCDB (Shinde 2018), 2,701 patients, stage IA: brachytherapy HR 0.80 (p=0.047), EBRT HR 0.89 (not significant).",
        "NCDB (Stokes 2018), 2,303 patients, stage I-III: EBRT plus brachytherapy HR 0.74 (95% CI 0.58-0.96); either alone not significant. NCDB (Wong 2017), 4,906 patients: chemotherapy plus RT HR 0.50 (95% CI 0.44-0.57).",
        "Sweden (Sorbe 2013), 322 patients, stage I-II: loco-regional recurrence 8% with EBRT vs 19% without, p=0.01.",
    ]),
    "Conclusion: registry data suggest a survival benefit of RT in stage I-III; no randomised trial has shown one, and selection bias is likely.",
], read=[PMC("PMC7760981")], tags=["Retrospective"])

# ============================================================== pointers and staging

OV_POINTER = HTML("top",
    "<h4>Where to find the updates on uterine sarcoma and carcinosarcoma</h4><ul>"
    "<li><b>Carcinosarcoma:</b> now classified and staged as an aggressive endometrial carcinoma, not as a sarcoma. Trials (GOG-150, GOG-261, GOG-161, GOG-108, Cochrane review) and registry data on RT are under Carcinosarcoma on the "
    + wiki(EARLY, "Endometrium Early Stage page") + "; stage table on the " + wiki("Endometrium/Staging", "Endometrium Staging page") + ".</li>"
    "<li><b>Leiomyosarcoma:</b> trials on the " + wiki(LMS, "Leiomyosarcoma page") + "; stages of all sarcomas on the " + wiki(ST, "Uterine Sarcoma Staging page") + ".</li>"
    "<li><b>Guidelines:</b> the orange boxes on this page.</li></ul>")

LMS_POINTER = HTML("top",
    "<p>Current guidelines (ESGO/EURACAN/GCIG 2024, ESMO-EURACAN-GENTURIS 2021, UK 2024, German-Austrian-Swiss 2021) are in the orange boxes on the "
    + wiki(OV, "Uterine Sarcoma Overview page") + ". All four advise against routine adjuvant RT after complete resection of stage I leiomyosarcoma, and leave room for RT in selected higher-risk cases. The situations named differ between them: positive margins, or cervical, parametrial or serosal involvement.</p>")

STAGING = HTML("after:Current_Staging",
    "<h4>Staging status in December 2026</h4><ul>"
    "<li><b>Sarcomas:</b> the FIGO 2009 system described here is still the current one. The AJCC table of staging systems in use for 2026 lists the 8th edition for corpus uteri sarcoma, with no Version 9. The 8th edition (2017) replaced the 7th edition named above; the stage definitions agree with the text on this page.</li>"
    "<li><b>Leiomyosarcoma and endometrial stromal sarcoma, stage I:</b> size only (5 cm or less IA, larger IB). <b>Adenosarcoma, stage I:</b> depth only (endometrium or endocervix IA, half the myometrium or less IB, more than half IC). Pelvic or para-aortic nodes are IIIC, bladder or rectum IVA, distant metastases IVB in both.</li>"
    "<li><b>Carcinosarcoma:</b> staged as endometrial carcinoma. FIGO 2023 lists it among the aggressive histological types: limited to a polyp or the endometrium IC, any myometrial invasion IIC. AJCC still lists the 8th edition for corpus uteri carcinoma, so FIGO 2023 and AJCC stages can differ for the same tumour. See the "
    + wiki("Endometrium/Staging", "Endometrium Staging page") + ".</li></ul>"
    "<p class=\"src\">Read at: " + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging systems 2026") + "; "
    + a("https://www.msdmanuals.com/professional/multimedia/table/figo-surgical-staging-of-uterine-sarcoma-adenosarcoma", "MSD Manual, adenosarcoma stages after AJCC 8th edition") + "; "
    + a("https://www.cancer.org/cancer/types/uterine-sarcoma/detection-diagnosis-staging/staging.html", "American Cancer Society, leiomyosarcoma and stromal sarcoma stages") + "; Berek JS, et al. FIGO staging of endometrial cancer: 2023. J Gynecol Oncol 2023;34(5):e85, "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10482588/", "PMC full text") + ".</p>")

# ============================================================== output

BOXES = [
    (OV, None, None, None, [OV_POINTER, ESGO, ESMO, UK, GERMAN]),
    (OV, "top", "Endometrial stromal sarcoma and adenosarcoma: registry and single-centre data", "No randomised trial has been done in these types alone.", [ESSNCDB, ADENO]),
    (ST, None, None, None, [STAGING]),
    (LMS, None, None, None, [LMS_POINTER]),
    (LMS, "after:Overview", "Surgery: morcellation", "", [MORC]),
    (LMS, "after:Localized_LMS", "Radiotherapy after surgery: trial updates and registry data", "", [EORTC, SARCGYN, SAMPATH, DIGGS, SEER]),
    (LMS, "after:Localized_LMS", "Adjuvant systemic treatment of early-stage leiomyosarcoma", "", [GOG0277, GOG20, BOGANI, RIZZO, LETRO]),
    (LMS, "after:Advanced_LMS", "Advanced or metastatic leiomyosarcoma: phase III and randomised phase II trials",
     "No results yet from SaLuDo (NCT06088290), first-line lurbinectedin plus doxorubicin vs doxorubicin in metastatic leiomyosarcoma: 450 patients recruited by May 2026, results expected in the first half of 2027.",
     [LMS04, GEDDIS, GOG250, TAXOGEM, TRABU, ERIB, PAZO, ANNOUNCE, A092104, CABO]),
    (EARLY, "after:Carcinosarcoma", "Uterine carcinosarcoma: randomised trials and Cochrane review", "", [GOG150, GOG261, GOG161, GOG108, COCHRANE]),
    (EARLY, "after:Carcinosarcoma", "Uterine carcinosarcoma: registry data on adjuvant RT and chemotherapy", "", [VORD, POLIO]),
]
NAMES = {
    OV: ["ESGO/EURACAN/GCIG 2024", "ESMO-EURACAN-GENTURIS 2021", "UK 2024 sarcoma guidelines", "German-Austrian-Swiss S2k 2021", "Seagle endometrial stromal sarcoma", "adenosarcoma series"],
    ST: ["staging status 2026 (FIGO 2009, AJCC 8th edition)"],
    LMS: ["morcellation meta-analysis", "EORTC 55874 (further figures)", "SARCGYN (further figures)", "Sampath", "Diggs", "SEER analyses", "GOG-0277", "GOG-20", "Bogani meta-analysis", "Rizzo meta-analysis", "letrozole vs observation",
          "LMS-04", "GeDDiS", "GOG-250", "TAXOGEM", "ET743-SAR-3007", "eribulin vs dacarbazine", "pazopanib", "ANNOUNCE", "Alliance A092104", "EORTC 62113-55115"],
    EARLY: ["GOG-150", "GOG-261", "GOG-161", "GOG-108", "Cochrane review of carcinosarcoma", "registry review of RT in carcinosarcoma", "Polio"],
}
UNREADABLE = [
    "EORTC 55874 (Reed 2008): abstract only; subgroup figures come from papers that quote the trial, and they disagree on local recurrence in leiomyosarcoma (20% vs 32% in Wong 2013; 20% vs 24% in the German guideline)",
    "SARCGYN, GOG-20, GOG-108, GOG-161, Sampath 2010, Diggs 2022, Seagle 2017, Carroll 2014, Bogani 2015 and 2016: abstracts or publication records only",
    "German-Austrian-Swiss S2k guideline on uterine sarcoma, June 2024 version (PMID 40195954): not read; the April 2021 version was read, without its morcellation and follow-up chapters",
    "NCCN Uterine Neoplasms, uterine sarcoma part: log-in needed, not read, and no secondary summary of its radiotherapy advice was read",
    "ESGO-developed review of uterine leiomyosarcoma (Bogani G, Int J Gynecol Cancer 2025;35(9):101992): record only",
    "SaLuDo registry page at ClinicalTrials.gov: no study details in the page returned; status from the company announcement",
]
NO_RESULTS = [
    "SaLuDo (NCT06088290): randomised phase III, lurbinectedin plus doxorubicin (two dose combinations) vs doxorubicin, first line, metastatic leiomyosarcoma; 450 patients, recruitment completed (announced 11 May 2026), primary endpoint PFS, results expected in the first half of 2027 (1stoncology.com, company release)",
    "No randomised trial of adjuvant pelvic RT in uterine sarcoma or carcinosarcoma after EORTC 55874 and GOG-150 was found",
]
WONG_SRC = a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3679953/", "Wong 2013, PMC full text")
SARC_SRC = a("https://europepmc.org/article/MED/23139262", "Pautier 2013, abstract")
CORRECTIONS = {
    LMS: [
        "<b>Princess Margaret 2013:</b> the text gives \"LR observation 39% vs RT 19%\" and then \"3-year OS 69% vs 35%\" without naming the arms. The order changes between the two: 3-year OS was 69% <b>with</b> pelvic RT and 35% without (p=0.025). On multivariate analysis RT had HR 0.44 (95% CI 0.23-0.85) for OS and HR 0.28 (95% CI 0.11-0.69) for local recurrence. Source: " + WONG_SRC + ".",
        "<b>SARCGYN 2013:</b> the text gives leiomyosarcoma as 48% of the patients. The abstract reports 53 of 81, which is 65% (carcinosarcoma 19, undifferentiated 9). The difference in DFS (55% vs 41%) had p=0.048. Source: " + SARC_SRC + ".",
        "<b>Staging line in the Overview:</b> the text says that staging is based on endometrial cancer and that cervical leiomyosarcoma is stage II. Since FIGO 2009 leiomyosarcoma has its own system: tumours limited to the uterus are stage I by size, and stage II means spread beyond the uterus within the pelvis. Source: "
        + a("https://www.cancer.org/cancer/types/uterine-sarcoma/detection-diagnosis-staging/staging.html", "American Cancer Society staging page") + "; see the " + wiki(ST, "Uterine Sarcoma Staging page") + ".",
    ],
    ST: [
        "The heading names the AJCC 7th edition (2009). The 8th edition is in force for uterine sarcoma in 2026; the stage definitions agree. Source: " + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging systems 2026") + ".",
    ],
}
ORIGINAL_ERRORS = [
    "Uterine_Sarcoma/Leiomyosarcoma, Princess Margaret 2013: arms of the 3-year OS figures not named; 69% is with RT, 35% without (PMC3679953)",
    "Uterine_Sarcoma/Leiomyosarcoma, SARCGYN: leiomyosarcoma 48% on the page, 53 of 81 (65%) in the abstract (PMID 23139262)",
    "Uterine_Sarcoma/Leiomyosarcoma, Overview: staging by the endometrial system with cervical disease as stage II is out of date since FIGO 2009, and contradicts the book's own staging page",
    "Uterine_Sarcoma/Staging: AJCC 7th edition named as current; the 8th edition is in force (same definitions)",
    "Checked, no correction needed: GOG-150 figures on Uterine_Sarcoma/Overview agree with the paper (206 patients, 5-year recurrence 58% vs 52%, survival 35% vs 45%)",
    "Not resolved: EORTC 55874 on the Leiomyosarcoma page gives local recurrence at any time 40% vs 21%, while the abstract gives 24 vs 14 local relapses among 112 per arm (21% vs 13%); the full text was not readable, so this is not listed as an error (the definitions may differ)",
]
