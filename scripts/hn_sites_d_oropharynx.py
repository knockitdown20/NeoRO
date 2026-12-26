"""Oropharynx update (December 2026), part D: surgery vs radiotherapy (transoral surgery), adjuvant de-escalation, neck and target volumes,
brachytherapy, protons, HPV DNA and other biomarkers, neoadjuvant approaches. Read at the sources named in each entry, 26 Dec 2026.
Definitive chemoradiotherapy de-escalation is in hn_sites_c_deesc; guidelines and staging in hn_sites_h_guidelines."""
from neoro_lib import E, S, a
from hn_sites_common import PL, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

L = "Head_&_Neck/Oropharynx"


def ab(pmid, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def pmc(i):
    return ("PMC full text", f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/")


def nct(i):
    return (f"ClinicalTrials.gov {i}", f"https://clinicaltrials.gov/study/{i}")


# ============================================================== HPV: testing, risk, prevention, screening

RTOG0129 = E("RTOG 0129 (USA; NCT00047008), figures checked", "tumour HPV status and survival, stage III-IV oropharyngeal cancer", [
    "Retrospective analysis inside a randomised trial of accelerated vs standard fractionation, both with cisplatin. The final paper differs from the figures in the original text below, which are those also printed under the 2009 congress abstract.",
    ('Ang KK, Harris J, Wheeler R, et al. Human papillomavirus and survival of patients with oropharyngeal cancer. N Engl J Med 2010;363(1):24-35.' + sp(PL('Human papillomavirus and survival of patients with oropharyngeal cancer', 'Ang', 2010, pmid=20530316, doi='10.1056/NEJMoa0912217'))),
    "Median follow-up 4.8 years. HPV-positive tumours in 206 of 323 patients (63.8%).",
    "3-year OS 82.4% (HPV positive) vs 57.1% (HPV negative), p&lt;0.001; adjusted HR for death 0.42 (95% CI 0.27-0.66). Risk of death rose with each pack-year of smoking.",
    "Low, intermediate and high risk groups were defined by HPV status, pack-years, T stage and N stage.",
], read=[ab(20530316)], tags=[ABS])

MEHANNA_DISC = E("HNCIG-EPIC-OPC (international)", "prognosis by p16 and HPV result, individual patient data", [
    "13 European and Canadian cohorts, 7654 patients analysed; surgical and non-surgical treatment, TNM 7.",
    ('Mehanna H, Taberna M, von Buchwald C, et al. Prognostic implications of p16 and HPV discordance in oropharyngeal cancer (HNCIG-EPIC-OPC): a multicentre, multinational, individual patient data analysis. Lancet Oncol 2023;24(3):239-251.' + sp(PL('Prognostic implications of p16 and HPV discordance in oropharyngeal cancer (HNCIG-EPIC-OPC): a multicentre, multinational, individual patient data analysis', 'Mehanna', 2023, pmid=36796393, doi='10.1016/S1470-2045(23)00013-X'))),
    "Of 3805 p16-positive patients 415 (10.9%) were HPV negative; the share was higher outside tonsil and base of tongue (29.7% vs 9.0%, p&lt;0.0001) and in regions with a low HPV-attributable fraction.",
    ("5-year OS:", [
        "p16+/HPV+ 81.1% (95% CI 79.5-82.7).",
        "p16+/HPV- 54.7% (49.2-60.9).",
        "p16-/HPV+ 53.2% (46.6-60.8).",
        "p16-/HPV- 40.4% (38.6-42.4).",
    ]),
    "5-year DFS in the same order: 84.3%, 67.9%, 71.1%, 60.8%.",
    "Conclusion: discordant tumours do worse than p16+/HPV+ and better than double-negative tumours. The authors ask for HPV testing in all trials (at least after a positive p16) and in practice where HPV status may influence care, above all in regions with a low HPV-attributable fraction.",
], read=[ab(36796393)], tags=["Individual patient data", ABS])

DAHANCA19 = E("DAHANCA 19 HPV sub-study (Denmark)", "HPV DNA sequencing vs p16 immunohistochemistry", [
    "271 patients with oropharyngeal cancer treated with primary (chemo)radiotherapy in the randomised DAHANCA 19 trial; 199 (73%) p16 positive.",
    ('Lilja-Fischer JK, Kristensen MH, Lassen P, et al. HPV testing versus p16 immunohistochemistry in oropharyngeal squamous cell carcinoma: results from the DAHANCA 19 study. Acta Oncol 2023;62(11):1384-1388.' + sp(PL('HPV testing versus p16 immunohistochemistry in oropharyngeal squamous cell carcinoma: results from the DAHANCA 19 study', 'Lilja-Fischer', 2023, pmid=37837201, doi='10.1080/0284186X.2023.2266127'))),
    "The two tests agreed in 265 of 271 patients (98%); 5 p16-positive tumours had no HPV DNA. HPV16 made up 169 of 194 HPV-positive cases (87%). Loco-regional failure and OS did not depend on genotype (p=0.9 and 0.7).",
    "Conclusion: in this Danish cohort HPV DNA testing or typing added nothing to p16. The contrast with the international data above fits the high HPV-attributable fraction in Denmark (our reading).",
], read=[ab(37837201)], tags=[ABS])

VACC = E("HPV vaccination: randomised data and 2026 meta-analysis", "prophylactic vaccine vs control vaccine or none; endpoint oral HPV infection, not cancer", [
    "Meta-analysis to April 2026, 41 studies. Randomised evidence (10,705 females, low certainty): oral HPV16/18 infection RR 0.14 (95% CI 0.05-0.37), absolute reduction 0.9%, up to 6 years after vaccination. Observational evidence (5738 females, very low certainty): RR 0.49 (0.28-0.84).",
    ('Staibano P, Guleria A, Au M, et al. Human papillomavirus vaccination, oral human papillomavirus infection, and oropharyngeal cancer: a systematic review, meta-analysis, and meta-regression analysis. EClinicalMedicine 2026;102:104377.' + sp(PL('Human papillomavirus vaccination, oral human papillomavirus infection, and oropharyngeal cancer: a systematic review, meta-analysis, and meta-regression analysis', 'Staibano', 2026, pmid=43214532, doi='10.1016/j.eclinm.2026.104377'))),
    ("Randomised trials:", [
        "Costa Rica Vaccine Trial (NCT00128661): 7466 women aged 18-25 randomised, 5840 with oral samples at 4 years; 1 vs 15 prevalent oral HPV16/18 infections, efficacy 93.3% (95% CI 63-100). " + ('Herrero R, Quint W, Hildesheim A, et al. Reduced prevalence of oral human papillomavirus (HPV) 4 years after bivalent HPV vaccination in a randomized clinical trial in Costa Rica. PLoS One 2013;8(7):e68329.' + sp(PL('Reduced prevalence of oral human papillomavirus (HPV) 4 years after bivalent HPV vaccination in a randomized clinical trial in Costa Rica', 'Herrero', 2013, pmid=23873171, doi='10.1371/journal.pone.0068329'))),
        "Finnish community-randomised trial (NCT00534638): oral samples from 4871 females aged 18.5 years; effectiveness against oropharyngeal HPV16/18 82.4% (47.3-94.1). " + ('Lehtinen M, Apter D, Eriksson T, et al. Effectiveness of the AS04-adjuvanted HPV-16/18 vaccine in reducing oropharyngeal HPV infections in young females-Results from a community-randomized trial. Int J Cancer 2020;147(1):170-174.' + sp(PL('Effectiveness of the AS04-adjuvanted HPV-16/18 vaccine in reducing oropharyngeal HPV infections in young females-Results from a community-randomized trial', 'Lehtinen', 2020, pmid=31736068, doi='10.1002/ijc.32791'))),
    ]),
    "Conclusion: vaccination may prevent oral HPV16/18 infection in young women; the evidence on oropharyngeal cancer itself is insufficient, and there were too few data in men and older adults.",
], read=[ab(43214532), ab(23873171, "PubMed (Costa Rica)"), ab(31736068, "PubMed (Finland)")], tags=[META, ABS])

SCREEN = E("Early detection: HPV16 E6 antibodies and circulating HPV DNA before diagnosis", "prospective cohorts and biobank studies; no screening trial with an outcome endpoint was found", [
    "HPVC3 consortium (nine cohorts, 743 oropharyngeal cancers, 5814 controls): HPV16 E6 antibodies in 26.2% of cases and 0.4% of controls, median 11.4 years before diagnosis; odds ratio 98.2 (95% CI 62.1-155.4) in white and 17.2 (1.7-170.5) in black participants. " + ('Kreimer AR, Ferreiro-Iglesias A, Nygard M, et al. Timing of HPV16-E6 antibody seroconversion before OPSCC: findings from the HPVC3 consortium. Ann Oncol 2019;30(8):1335-1343.' + sp(PL('Timing of HPV16-E6 antibody seroconversion before OPSCC: findings from the HPVC3 consortium', 'Kreimer', 2019, pmid=31185496, doi='10.1093/annonc/mdz138'))),
    "Hamburg City Health Study: 35 of 4424 people aged 45-74 (0.8%) were E6 seropositive, 11 were rated high risk, and 3 of these had a stage I HPV-driven oropharyngeal cancer found at follow-up examinations. " + ('Busch CJ, Hoffmann AS, Viarisio D, et al. Detection of stage I HPV-driven oropharyngeal cancer in asymptomatic individuals in the Hamburg City Health Study using HPV16 E6 serology - A proof-of-concept study. EClinicalMedicine 2022;53:101659.' + sp(PL('Detection of stage I HPV-driven oropharyngeal cancer in asymptomatic individuals in the Hamburg City Health Study using HPV16 E6 serology - A proof-of-concept study', 'Busch', 2022, pmid=36147627, doi='10.1016/j.eclinm.2022.101659'))),
    "Mass General Brigham biobank: HPV whole-genome sequencing of plasma taken 1.3-10.8 years before diagnosis was positive in 22 of 28 cases (79%) and 0 of 28 controls; longest lead time 7.8 years. " + ('Das D, Hirayama S, Aye L, et al. Circulating tumor human papillomavirus DNA whole genome sequencing enables human papillomavirus-associated oropharynx cancer early detection. J Natl Cancer Inst 2026;118(1):58-67.' + sp(PL('Circulating tumor human papillomavirus DNA whole genome sequencing enables human papillomavirus-associated oropharynx cancer early detection', 'Das', 2026, pmid=40925715, doi='10.1093/jnci/djaf249'))),
    "Dahlstrom, men aged 50-64 from the general population (954 with all tests): oral HPV16 DNA in 4.9%, HPV16 early-protein antibodies in 0.7%, circulating HPV DNA in 0.5%. " + ('Dahlstrom KR, Day AT, Alvarez VM, et al. Circulating tumor HPV DNA, antibodies to HPV16 early proteins, and oral HPV16 DNA as biomarkers for HPV-related oropharyngeal cancer screening. Cancer Biomark 2025;42(1):18758592241313323.' + sp(PL('Circulating tumor HPV DNA, antibodies to HPV16 early proteins, and oral HPV16 DNA as biomarkers for HPV-related oropharyngeal cancer screening', 'Dahlstrom', 2025, pmid=40116780, doi='10.1177/18758592241313323'))),
], read=[ab(31185496, "PubMed (HPVC3)"), ab(36147627, "PubMed (Hamburg)"), ab(40925715, "PubMed (Boston)"), ab(40116780, "PubMed (Dahlstrom)")], tags=["Observational", ABS])

# ============================================================== circulating tumour HPV DNA

CT_DIAG = E("Circulating HPV DNA for diagnosis", "accuracy against tissue diagnosis", [
    "Meta-analysis of 13 studies, 998 patients (729 p16 positive, 269 p16-negative controls), droplet digital PCR in plasma: sensitivity 0.90 (95% CI 0.82-0.94), specificity 0.94 (0.85-0.98). " + ('Paolini F, Campo F, Iocca O, et al. It is time to improve the diagnostic workup of oropharyngeal cancer with circulating tumor HPV DNA: Systematic review and meta-analysis. Head Neck 2023;45(11):2945-2954.' + sp(PL('It is time to improve the diagnostic workup of oropharyngeal cancer with circulating tumor HPV DNA: Systematic review and meta-analysis', 'Paolini', 2023, pmid=37715656, doi='10.1002/hed.27515'))),
    "Prospective study in 138 adults with a lateral neck mass, 47 of whom had HPV-related oropharyngeal cancer (TTMV-HPV DNA): sensitivity 95.7% (85.5-99.5), specificity 97.8% (92.3-99.7). " + ('Ferrandino RM, Barlow J, Gold B, et al. Diagnostic Accuracy of Circulating Tumor HPV DNA Testing in Patients With a Lateral Neck Mass. JAMA Otolaryngol Head Neck Surg 2024;150(12):1089-96.' + sp(PL('Diagnostic Accuracy of Circulating Tumor HPV DNA Testing in Patients With a Lateral Neck Mass', 'Ferrandino', 2024, pmid=39298177, doi='10.1001/jamaoto.2024.2702'))),
    "Saliva, meta-analysis of 6 studies, 263 patients: sensitivity 64% (36-85), specificity 89% (46-99). " + ('Lakshmipathy D, Prasad A, Fritz CG, et al. Accuracy of Salivary Circulating Tumor Human Papillomavirus DNA in Detecting Oropharyngeal Cancer: A Systematic Review and Meta-Analysis. JAMA Otolaryngol Head Neck Surg 2024;150(7):580-586.' + sp(PL('Accuracy of Salivary Circulating Tumor Human Papillomavirus DNA in Detecting Oropharyngeal Cancer: A Systematic Review and Meta-Analysis', 'Lakshmipathy', 2024, pmid=38780957, doi='10.1001/jamaoto.2024.1067'))),
], read=[ab(37715656, "PubMed (plasma)"), ab(39298177, "PubMed (neck mass)"), ab(38780957, "PubMed (saliva)")], tags=[META, ABS])

CT_SURV = E("Circulating HPV DNA for surveillance: meta-analyses", "detection of recurrence after curative treatment", [
    "2026, 20 studies, 3505 tests: sensitivity 80.3% (95% CI 70.9-87.2), specificity 95.5% (90.9-97.8). At a recurrence rate of 9.7%, NPV 97.7% (96.7-98.5) and PPV 66.0% (49.5-80.3). " + ('Sturek C, Carr S, Thornton A, et al. Recurrence and Circulating Tumor DNA in Human Papillomavirus-Positive Oropharyngeal Cancer: A Meta-Analysis. Otolaryngol Head Neck Surg 2026 (online first).' + sp(PL('Recurrence and Circulating Tumor DNA in Human Papillomavirus-Positive Oropharyngeal Cancer: A Meta-Analysis', 'Sturek', 2026, pmid=42726930, doi='10.1002/ohn.70426'))),
    "2026, 10 studies, 596 patients, compared with PET-CT: circulating DNA sensitivity 0.86 (0.68-0.95), specificity 0.96 (0.88-0.99); PET-CT sensitivity 0.89 (0.81-0.94), specificity 0.83 (0.30-0.98). " + ('Aouf MM, Tamás L, A El-Shirbeny H, et al. Circulating tumor HPV DNA versus PET-CT for surveillance in oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis. Eur Arch Otorhinolaryngol 2026;283(13):9235-9249.' + sp(PL('Circulating tumor HPV DNA versus PET-CT for surveillance in oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis', 'Aouf', 2026, pmid=42050131, doi='10.1007/s00405-026-10227-7'))),
    "2024, 12 studies, 1311 patients: sensitivity 86% (78-91), specificity 96% (91-99). " + ('Campo F, Iocca O, Paolini F, et al. The landscape of circulating tumor HPV DNA and TTMV-HPVDNA for surveillance of HPV-oropharyngeal carcinoma: systematic review and meta-analysis. J Exp Clin Cancer Res 2024;43(1):215.' + sp(PL('The landscape of circulating tumor HPV DNA and TTMV-HPVDNA for surveillance of HPV-oropharyngeal carcinoma: systematic review and meta-analysis', 'Campo', 2024, pmid=39095868, doi='10.1186/s13046-024-03137-1'))),
    "Pre-treatment level, meta-analysis 2026: higher levels were associated with worse PFS in oropharyngeal cancer, HR 2.47 (1.59-3.84). " + ('Jabłońska IA, Goławski M, Ścieglińska D, et al. Prognostic Value of Pretreatment Circulating Tumor HPV DNA Load in HPV-Associated Cancers: A Systematic Review and Meta-Analysis. Int J Mol Sci 2026;27(10):4263.' + sp(PL('Prognostic Value of Pretreatment Circulating Tumor HPV DNA Load in HPV-Associated Cancers: A Systematic Review and Meta-Analysis', 'Jabłońska', 2026, pmid=42196246, doi='10.3390/ijms27104263'))),
    "Meaning: a negative test is reassuring; about one in three positive tests at usual recurrence rates is not a recurrence, so confirmation is needed. No randomised trial has shown that marker-led follow-up improves survival.",
], read=[ab(42726930, "PubMed (Sturek)"), ab(42050131, "PubMed (Aouf)"), ab(39095868, "PubMed (Campo)"), ab(42196246, "PubMed (Jablonska)")], tags=[META, ABS])

CT_PROSP = E("Prospective surveillance studies", "patients treated with curative intent", [
    ("Chera (USA), 115 patients after chemoradiotherapy, 1006 samples, median follow-up 23 months:", [
        "15 recurrences (13%). None in the 87 patients who stayed negative: NPV 100% (95% CI 96-100).",
        "Two consecutive positive tests: PPV 94% (70-99). Median lead time 3.9 months.",
        ('Chera BS, Kumar S, Shen C, et al. Plasma Circulating Tumor HPV DNA for the Surveillance of Cancer Recurrence in HPV-Associated Oropharyngeal Cancer. J Clin Oncol 2020;38(10):1050-1058.' + sp(PL('Plasma Circulating Tumor HPV DNA for the Surveillance of Cancer Recurrence in HPV-Associated Oropharyngeal Cancer', 'Chera', 2020, pmid=32017652, doi='10.1200/JCO.19.02444'))),
    ]),
    ("Rettig (USA), 155 patients, median follow-up 23 months, a positive or indeterminate TTMV test triggered imaging:", [
        "15 recurrences; 6 (40%, 95% CI 16-68) first found by the test, median lead time 132 days; 4 (27%) had an undetectable test at recurrence.",
        "Sensitivity 73% (45-92) overall, 91% (59-100) with HPV16 and a detectable test before treatment.",
        ('Rettig EM, Schoenfeld JD, Miller J, et al. A Prospective Trial of Biomarker-Guided Surveillance for HPV-Positive Oropharynx Cancer Using Plasma Tumor Tissue-Modified Viral HPV DNA. Clin Cancer Res 2025;31(9):1605-1614.' + sp(PL('A Prospective Trial of Biomarker-Guided Surveillance for HPV-Positive Oropharynx Cancer Using Plasma Tumor Tissue-Modified Viral HPV DNA', 'Rettig', 2025, pmid=39715483, doi='10.1158/1078-0432.CCR-24-3053'))),
    ]),
    "Conclusion: works best with HPV16 tumours and a positive baseline test; a negative baseline or a non-16 genotype makes the test unreliable.",
], read=[ab(32017652, "PubMed (Chera)"), ab(39715483, "PubMed (Rettig)")], tags=["Prospective cohort", ABS])

PATH = E("PATH study (Chen)", "omitting postoperative RT when postoperative HPV DNA is undetectable", [
    "Prospective single-arm study: preoperative TTMV-HPV DNA score of 50 or more, at least one pathological indication for RT, two negative postoperative tests; positive margins, extranodal extension and non-HPV16 excluded. 55 screened, 12 enrolled.",
    ('Chen L, Cohen M, Hatzglou V, et al. Postoperative Human Papilloma Virus Circulating Tumor DNA Guided Adjuvant Therapy for Human Papilloma Virus-Related Oropharyngeal Carcinoma (PATH Study). Int J Radiat Oncol Biol Phys 2026;124(3):676-685.' + sp(PL('Postoperative Human Papilloma Virus Circulating Tumor DNA Guided Adjuvant Therapy for Human Papilloma Virus-Related Oropharyngeal Carcinoma (PATH Study)', 'Chen', 2026, pmid=41043558, doi='10.1016/j.ijrobp.2025.09.044'))),
    "Median follow-up 26.6 months. One patient (8%) became DNA positive at 6 months and had delayed RT; 3 more (25%) had radiographic recurrence at 6 months, not preceded by a positive test. The cohort was closed by the stopping rule.",
    "Conclusion: deferring adjuvant RT on the strength of this test led to a high recurrence rate.",
], read=[ab(41043558)], tags=["Single-arm trial, closed early", ABS])

REACT = E("ReACT 1.0 (USA; NCT04900623)", "definitive RT de-escalated by HPV DNA clearance during treatment", [
    "Exploratory phase II, one centre and its regional network, 102 patients 2021-2025: 60 clinically low risk, 29 intermediate risk (T4 or more than 10 pack-years) reclassified as low risk because HPV DNA fell by more than 95% at mid-treatment, 13 kept on standard treatment.",
    ('Hanna GJ, Gupta TR, Trippa L, et al. Risk-adapted therapy guided by human papillomavirus (HPV) circulating tumor DNA in HPV-positive oropharyngeal cancer (ReACT 1.0): an exploratory phase II trial. Nat Commun 2026;17(1):6142.' + sp(PL('Risk-adapted therapy guided by human papillomavirus (HPV) circulating tumor DNA in HPV-positive oropharyngeal cancer (ReACT 1.0): an exploratory phase II trial', 'Hanna', 2026, pmid=42098120, doi='10.1038/s41467-026-72984-7'))),
    "Median follow-up 24.7 months. 2-year PFS 93% (95% CI 87-99) in the 89 de-escalated patients; all 5 who progressed had cleared more than 95% of their HPV DNA by mid-treatment.",
    "Grade 3-4 dysphagia 17%, mucositis 13%; feeding tube at 3 months 8% (de-escalated group).",
    "Conclusion: the marker had a limited role in clinically low-risk patients but may help to select intermediate-risk patients for de-escalation; not randomised. For the randomised result of definitive de-escalation see the box on NRG-HN005 on this page.",
], read=[pmc("PMC13365393")], tags=[SA2])

CT_MRD = E("Postoperative HPV DNA in the MC1675 (DART) trial", "minimal residual disease and progression, secondary analysis", [
    "140 patients of the randomised trial with blood samples (96 DART, 44 standard).",
    ('Routman DM, Van Abel KM, Price KA, et al. ctDNA and Recurrence Risk for Adjuvant De-Escalation in HPV-Positive Oropharyngeal Carcinoma: A Secondary Analysis of the DART Phase 3 Randomized Clinical Trial. JAMA Otolaryngol Head Neck Surg 2025;151(7):665-672.' + sp(PL('ctDNA and Recurrence Risk for Adjuvant De-Escalation in HPV-Positive Oropharyngeal Carcinoma: A Secondary Analysis of the DART Phase 3 Randomized Clinical Trial', 'Routman', 2025, pmid=40402484, doi='10.1001/jamaoto.2025.0903'))),
    "17 patients (12.1%) had detectable HPV DNA after surgery: 24-month PFS 69.5% vs 95.9% without, HR 0.19 (95% CI 0.06-0.59; negative vs positive). Within the DART arm 68.4% vs 92.6%, HR 0.28 (0.08-0.93).",
    "Three months after treatment 8 of 117 patients (6.8%) were positive, HR 20.48 (6.91-60.67).",
    "Under study: DART 2.0 (NCT05541016, non-randomised phase II, 455 planned, recruiting) assigns observation, DART or standard treatment by postoperative HPV DNA and pathology.",
], read=[ab(40402484), nct("NCT05541016")], tags=["Secondary analysis", ABS])

EMORY = E("ctDNA-guided adjuvant RT (Emory, Vanderbilt, UNC; USA)", "36 Gy in 15 fractions if postoperative HPV DNA is undetectable, 50-60 Gy if detectable", [
    "Multicentre phase II after transoral robotic surgery and neck dissection, no extranodal extension or positive margin; interim report on the first 30 patients at the 2026 Multidisciplinary Head and Neck Cancers Symposium (abstract 11). The bed of the primary was left out when the margin was above 2 mm (40%).",
    "Median follow-up 13 months: 1-year loco-regional control 95.5%, PFS 89.0% (two deaths unrelated to head and neck cancer).",
    "The authors call these interim findings that need longer follow-up and randomised studies.",
], read=[("ASTRO symposium news", "https://www.astro.org/meetings-and-education/micro-sites/2026/head-and-neck-symposium/daily-news/abstract_11")], tags=[CONG])

# ============================================================== nodal risk

LEVELS = E("Nodal levels: retropharyngeal, IB and the opposite neck", "surgical and imaging series, largest pooled data", [
    "Retropharyngeal nodes, meta-analysis 2026 of 14 studies, 8887 patients: pooled involvement 95% CI 11-16% (about one in eight); HPV negative 21% vs positive 11%; T1 2% to T4 18%; node positive 16% vs node negative 1%; tonsil 14% vs base of tongue 8%. " + ('Ali S, Mohammed MES, Yousif M, et al. Incidence of retropharyngeal lymph node involvement in oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis. Oral Oncol 2026;181:108090.' + sp(PL('Incidence of retropharyngeal lymph node involvement in oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis', 'Ali', 2026, pmid=42531843, doi='10.1016/j.oraloncology.2026.108090'))),
    "Level IB, 92 ipsilateral dissections with negative imaging: pathologically involved in 4.3% (HPV positive 5.3%), mostly with 4 or more positive nodes elsewhere. " + ('Lee NCJ, Kelly JR, Park HS, et al. The risk of level IB nodal involvement in oropharynx cancer: Guidance for submandibular gland sparing irradiation. Pract Radiat Oncol 2017;7(5):e317-e321.' + sp(PL('The risk of level IB nodal involvement in oropharynx cancer: Guidance for submandibular gland sparing irradiation', 'Lee', 2017, pmid=28356201, doi='10.1016/j.prro.2017.02.004'))),
    "Opposite neck in tonsil cancer, systematic review of bilateral dissections: occult nodes in 10% overall, 8% in cT1-2, 19% in cT3-4, 1% with ipsilateral N0, 12% with N+; levels II (81%) and III (19%). " + ('Punjabi N, Sharma A, Park J, et al. A Systematic Review of Occult Contralateral Neck Metastasis in Tonsillar Squamous Cell Carcinoma. Laryngoscope 2025;135(1):27-33.' + sp(PL('A Systematic Review of Occult Contralateral Neck Metastasis in Tonsillar Squamous Cell Carcinoma', 'Punjabi', 2025, pmid=39109805, doi='10.1002/lary.31677'))),
    "Opposite neck in lateralised HPV-positive base-of-tongue cancer pT1-2 pN0-1 (106 patients): no occult metastasis in 31 elective dissections; OS and DFS did not differ between treated and untreated contralateral necks (OS HR 0.95, 95% CI 0.23-4.00). " + ('Halle TR, Cao AC, Naik AG, et al. Risk of Occult Contralateral Neck Metastasis in Early-Stage HPV-Related Lateralized Cancer of the Base of the Tongue. Head Neck 2026;48(4):986-993.' + sp(PL('Risk of Occult Contralateral Neck Metastasis in Early-Stage HPV-Related Lateralized Cancer of the Base of the Tongue', 'Halle', 2026, pmid=41367328, doi='10.1002/hed.70117'))),
], read=[ab(42531843, "PubMed (retropharyngeal)"), ab(28356201, "PubMed (level IB)"), ab(39109805, "PubMed (tonsil)"), ab(41367328, "PubMed (base of tongue)")], tags=[META, RETRO, ABS])

ENE_META = E("Extranodal extension (ENE) in HPV-positive disease: meta-analyses", "outcome with vs without ENE, observational studies", [
    "18 studies, 3603 patients: pathological ENE, OS HR 1.89 (95% CI 1.15-3.13), distant recurrence HR 3.23 (1.25-8.33), loco-regional recurrence HR 0.75 (0.20-2.84); radiological ENE, OS HR 2.64 (1.46-4.78), distant recurrence HR 3.83 (1.88-7.80). " + ('Benchetrit L, Torabi SJ, Givi B, et al. Prognostic Significance of Extranodal Extension in HPV-Mediated Oropharyngeal Carcinoma: A Systematic Review and Meta-analysis. Otolaryngol Head Neck Surg 2021;164(4):720-732.' + sp(PL('Prognostic Significance of Extranodal Extension in HPV-Mediated Oropharyngeal Carcinoma: A Systematic Review and Meta-analysis', 'Benchetrit', 2021, pmid=32838649, doi='10.1177/0194599820951176'))),
    "32 surgical studies, 31,535 patients: OS HR for ENE 1.80 (1.59-2.03), advanced pT stage 3.28 (2.20-4.87), positive margins 1.50 (1.19-1.90), lymphovascular invasion 1.46 (1.22-1.75). " + ('Chua BQY, Chong VWS, Kadir HBA, et al. Histopathological Prognostic Factors of Surgically Treated HPV-Associated Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-analysis. Ann Surg Oncol 2025;32(2):1280-1300.' + sp(PL('Histopathological Prognostic Factors of Surgically Treated HPV-Associated Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-analysis', 'Chua', 2025, pmid=39487900, doi='10.1245/s10434-024-16362-x'))),
    "Conclusion: ENE worsens survival and distant control in HPV-positive disease; no significant effect on loco-regional recurrence was shown.",
], read=[ab(32838649, "PubMed (Benchetrit)"), ab(39487900, "PubMed (Chua)")], tags=[META, ABS])

IENE = E("Imaging-detected ENE: prognosis and accuracy", "p16-positive oropharyngeal cancer", [
    "RTOG 1016, secondary analysis, 586 node-positive patients, 350 (60%) with imaging ENE, median follow-up 4.2 years: 5-year OS 79.2% vs 87.0%, multivariable HR 1.63 (95% CI 1.04-2.56); PFS 68.8% vs 80.4%, HR 1.78 (1.24-2.57). " + ('Fleming CW, Reddy CA, Stock S, et al. Imaging-Detected Extranodal Extension in p16-Positive Oropharyngeal Cancer: Secondary Analysis of RTOG 1016. JAMA Otolaryngol Head Neck Surg 2026;152(10):981-988.' + sp(PL('Imaging-Detected Extranodal Extension in p16-Positive Oropharyngeal Cancer: Secondary Analysis of RTOG 1016', 'Fleming', 2026, pmid=42658511, doi='10.1001/jamaoto.2026.0932'))),
    "HNCIG real-world study, 13 hospitals, 638 patients: sensitivity 44.5% (37.8-51.4) and specificity 87.6% (84.1-90.6) for pathological ENE; not an independent predictor of OS (HR 1.50, 0.97-2.32). With both CT and MRI sensitivity 84.6%, specificity 94.5%. " + ('Mehanna H, Abou-Foul AK, Henson C, et al. Accuracy and Prognosis of Extranodal Extension on Radiologic Imaging in Human Papillomavirus-Mediated Oropharyngeal Cancer: A Head and Neck Cancer International Group (HNCIG) Real-world Study. Int J Radiat Oncol Biol Phys 2025;123(2):432-441.' + sp(PL('Accuracy and Prognosis of Extranodal Extension on Radiologic Imaging in Human Papillomavirus-Mediated Oropharyngeal Cancer: A Head and Neck Cancer International Group (HNCIG) Real-world Study', 'Mehanna', 2025, pmid=40286939, doi='10.1016/j.ijrobp.2025.04.003'))),
    "PATHOS trial, 291 surgical patients: sensitivity at best 56.4%, specificity at worst 70.9%; agreement between two expert radiologists was only fair at first reading and very good after a second review. " + ('Evans M, Hurt C, Rhys R, et al. Correlation between imaging-detected and pathological extranodal extension in a randomised trial in Human Papillomavirus-positive oropharyngeal cancer. Br J Cancer 2026;134(3):428-438.' + sp(PL('Correlation between imaging-detected and pathological extranodal extension in a randomised trial in Human Papillomavirus-positive oropharyngeal cancer', 'Evans', 2026, pmid=41310164, doi='10.1038/s41416-025-03291-z'))),
    "Conclusion: prognostic when read by experts, but imaging misses about half of pathological ENE; the PATHOS authors advise against excluding surgery on imaging ENE alone.",
], read=[ab(42658511, "PubMed (RTOG 1016)"), ab(40286939, "PubMed (HNCIG)"), ab(41310164, "PubMed (PATHOS)")], tags=["Secondary analysis", ABS])

MATTED = E("Matted nodes (Vainshtein)", "HPV-positive stage III-IV, definitive chemoradiotherapy", [
    "Retrospective, 178 patients, median follow-up 52 months.",
    ('Vainshtein JM, Spector ME, Ibrahim M, et al. Matted nodes: High distant-metastasis risk and a potential indication for intensification of systemic therapy in human papillomavirus-related oropharyngeal cancer. Head Neck 2016;38 Suppl 1(Suppl 1):E805-14.' + sp(PL('Matted nodes: High distant-metastasis risk and a potential indication for intensification of systemic therapy in human papillomavirus-related oropharyngeal cancer', 'Vainshtein', 2016, pmid=25914344, doi='10.1002/hed.24105'))),
    "With vs without matted nodes: distant failure 50.0% vs 1.4% (p&lt;0.01), loco-regional failure 23.3% vs 12.8% (p=0.16), death 56.7% vs 13.5% (p&lt;0.01).",
    "Conclusion: matted nodes mark a group at high risk of distant failure. E3311 excluded them.",
], read=[ab(25914344)], tags=[RETRO, ABS])

# ============================================================== early stage

SENTI = E("Sentinel node biopsy vs neck dissection (Garrel; Senti-MERORL, France)", "operable cT1-2 N0 oral cavity and oropharynx", [
    "Randomised phase III equivalence trial, 307 patients, 279 analysed (139 neck dissection, 140 sentinel node biopsy with dissection only if positive). Primary endpoint: 2-year neck node recurrence-free survival.",
    ('Garrel R, Poissonnet G, Moyà Plana A, et al. Equivalence Randomized Trial to Compare Treatment on the Basis of Sentinel Node Biopsy Versus Neck Node Dissection in Operable T1-T2N0 Oral and Oropharyngeal Cancer. J Clin Oncol 2020;38(34):4010-4018.' + sp(PL('Equivalence Randomized Trial to Compare Treatment on the Basis of Sentinel Node Biopsy Versus Neck Node Dissection in Operable T1-T2N0 Oral and Oropharyngeal Cancer', 'Garrel', 2020, pmid=33052754, doi='10.1200/JCO.20.01661'))),
    "2-year neck recurrence-free survival 89.6% (dissection) vs 90.7% (sentinel node), equivalence p&lt;0.01; 5-year results, DSS and OS did not differ significantly. Neck and shoulder function was worse after dissection up to 6 months.",
    "Conclusion: sentinel node biopsy was oncologically equivalent with less early morbidity. The abstract gives no separate result for the oropharynx.",
], read=[ab(33052754)], tags=[ABS])

STEREO = E("STEREOPOSTOP-GORTEC 2017-03 (France; NCT03401840)", "postoperative SBRT to the tumour bed for close or positive margins, pT1-2 oral cavity and oropharynx", [
    "Single-arm phase II, 18 centres, 90 patients 2018-2021, margin R1 or below 5 mm, pN0-1 without ENE and no indication for neck RT. SBRT 36 Gy in 6 fractions over 2 weeks. Primary endpoint: grade 3 or worse late toxicity at 2 years.",
    ('Biau J, Sun X, Liem X, et al. Postoperative SBRT and Severe Late Toxic Effects in Early-Stage Oropharyngeal and Oral Cavity Cancers: The STEREOPOSTOP-GORTEC 2017-03 Nonrandomized Clinical Trial. JAMA Netw Open 2025;8(12):e2549975.' + sp(PL('Postoperative SBRT and Severe Late Toxic Effects in Early-Stage Oropharyngeal and Oral Cavity Cancers: The STEREOPOSTOP-GORTEC 2017-03 Nonrandomized Clinical Trial', 'Biau', 2025, pmid=41632122, doi='10.1001/jamanetworkopen.2025.49975'))),
    "Median follow-up 25 months. Grade 3 late toxicity present at 2 years in 2.2%, at any time in 14.6% (mostly soft-tissue necrosis and osteoradionecrosis). 2-year local control 92.0% (95% CI 84.6-96.4), DFS 73.3%, OS 88.8%.",
    "Conclusion: promising in selected patients; confirmatory randomised trials are needed.",
], read=[ab(41632122)], tags=[SA2, ABS])

SBRTB = E("Erasmus MC: SBRT or brachytherapy boost after 46 Gy IMRT (Netherlands)", "T1-small T3 oropharynx", [
    "Boost comparison 2000-2012, 250 consecutive T1-2 N0-3 patients: 3-year local control 97% (SBRT) vs 94% (brachytherapy), p=0.33; OS 81% vs 83%; late grade 2 or worse dysphagia 11% vs 8%, xerostomia 16% vs 12%, none significant. " + ('Al-Mamgani A, Van Rooij P, Sewnaik A, et al. Brachytherapy or stereotactic body radiotherapy boost for early-stage oropharyngeal cancer: comparable outcomes of two different approaches. Oral Oncol 2013;49(10):1018-24.' + sp(PL('Brachytherapy or stereotactic body radiotherapy boost for early-stage oropharyngeal cancer: comparable outcomes of two different approaches', 'Al-Mamgani', 2013, pmid=23932144, doi='10.1016/j.oraloncology.2013.07.007'))),
    "Later SBRT series 2009-2016, 195 patients, 3 x 5.5 Gy, median follow-up 4.3 years: 5-year DSS 85%, OS 67%, late grade 3 or worse toxicity 28% (mucosal ulcer or soft-tissue necrosis 18%, osteoradionecrosis 9%). " + ('Baker S, Verduijn GM, Petit S, et al. Long-term outcomes following stereotactic body radiotherapy boost for oropharyngeal squamous cell carcinoma. Acta Oncol 2019;58(6):926-933.' + sp(PL('Long-term outcomes following stereotactic body radiotherapy boost for oropharyngeal squamous cell carcinoma', 'Baker', 2019, pmid=30810483, doi='10.1080/0284186X.2019.1581375'))),
    "Conclusion: good tumour control, but the longer follow-up showed high rates of soft-tissue necrosis and osteoradionecrosis after the stereotactic boost.",
], read=[ab(23932144, "PubMed (comparison)"), ab(30810483, "PubMed (long term)")], tags=[RETRO, ABS])

# ============================================================== surgery vs radiotherapy

ORATOR = E("ORATOR (Canada, Australia; NCT01590355): primary and final results", "RT (with chemotherapy if node positive) vs transoral robotic surgery with neck dissection", [
    "Randomised phase II, 68 patients (34 per arm) Aug 2012 - June 2017, T1-2 N0-2 up to 4 cm, any p16 status. RT 70 Gy vs TORS and neck dissection with adjuvant (chemo)radiotherapy by pathology. Primary endpoint: MDADI swallowing score at 1 year, powered for a 10-point gain with surgery. The 2022 report is described in the original text below.",
    ('Nichols AC, Theurer J, Prisman E, et al. Radiotherapy versus transoral robotic surgery and neck dissection for oropharyngeal squamous cell carcinoma (ORATOR): an open-label, phase 2, randomised trial. Lancet Oncol 2019;20(10):1349-1359.' + sp(PL('Radiotherapy versus transoral robotic surgery and neck dissection for oropharyngeal squamous cell carcinoma (ORATOR): an open-label, phase 2, randomised trial', 'Nichols', 2019, pmid=31416685, doi='10.1016/S1470-2045(19)30410-3'))),
    ('Nichols AC, Theurer J, Prisman E, et al. Radiotherapy Versus Transoral Robotic Surgery for Oropharyngeal Squamous Cell Carcinoma: Final Results of the ORATOR Randomized Trial. J Clin Oncol 2024;42(34):4023-4028.' + sp(PL('Radiotherapy Versus Transoral Robotic Surgery for Oropharyngeal Squamous Cell Carcinoma: Final Results of the ORATOR Randomized Trial', 'Nichols', 2024, pmid=39303189, doi='10.1200/JCO.24.00119'))),
    ("Outcomes (RT vs surgery):", [
        "Primary endpoint, 1-year MDADI 86.9 (SD 11.4) vs 80.1 (13.0), p=0.042: better with RT, but below the 10 points regarded as clinically meaningful.",
        "Final report, median follow-up 5.1 years: MDADI scores converged by 5 years, no significant difference over the whole period (p=0.11).",
        "OS and PFS did not differ.",
    ]),
    "Toxicity (RT vs surgery): grade 2-5 91% vs 97% (p=0.61). At 1 year neutropenia 18% vs 0, hearing loss 38% vs 15%, tinnitus 35% vs 6%, trismus 3% vs 26%; one death from bleeding after TORS. Long term: more dry mouth with RT (p=0.032), more pain with surgery (p=0.002).",
    "Conclusion: excellent cancer control in both arms with different toxicity profiles; the choice should be shared with the patient. A videofluoroscopy sub-study (21 patients) found no significant difference in swallowing profiles. " + ('Theurer JA, Martino R, Jovanovic N, et al. Impact of Transoral Robotic Surgery Versus Radiation on Swallowing Function in Oropharyngeal Cancer Patients: A Sub-Study From a Randomized Trial. Head Neck 2025;47(3):906-916.' + sp(PL('Impact of Transoral Robotic Surgery Versus Radiation on Swallowing Function in Oropharyngeal Cancer Patients: A Sub-Study From a Randomized Trial', 'Theurer', 2025, pmid=39492633, doi='10.1002/hed.27986'))),
], read=[ab(31416685, "PubMed (2019)"), ab(39303189, "PubMed (2024)"), ab(39492633, "PubMed (videofluoroscopy)")], tags=[RP2, ABS])

ORATOR2 = E("ORATOR2 (Canada, Australia; NCT03210103)", "de-escalated primary RT vs transoral surgery with reduced adjuvant RT, HPV-positive T1-2 N0-2", [
    "Randomised phase II, 61 patients Feb 2018 - Nov 2020 (30 RT, 31 surgery). RT 60 Gy with weekly cisplatin if node positive vs transoral surgery and neck dissection with reduced-dose adjuvant RT by pathology. Primary endpoint: 2-year OS in each arm against a historical 84%. Closed early because of two treatment-related deaths after surgery.",
    ('Palma DA, Prisman E, Berthelet E, et al. Assessment of Toxic Effects and Survival in Treatment Deescalation With Radiotherapy vs Transoral Surgery for HPV-Associated Oropharyngeal Squamous Cell Carcinoma: The ORATOR2 Phase 2 Randomized Clinical Trial. JAMA Oncol 2022;8(6):1-7.' + sp(PL('Assessment of Toxic Effects and Survival in Treatment Deescalation With Radiotherapy vs Transoral Surgery for HPV-Associated Oropharyngeal Squamous Cell Carcinoma: The ORATOR2 Phase 2 Randomized Clinical Trial', 'Palma', 2022, pmid=35482348, doi='10.1001/jamaoncol.2022.0615'))),
    ('Palma DA, Prisman E, Berthelet E, et al. Radiation vs. trans-oral surgery for treatment de-escalation in HPV-related oropharyngeal cancers: Primary analysis of the ORATOR2 randomized trial. Eur J Cancer 2025;220:115343.' + sp(PL('Radiation vs. trans-oral surgery for treatment de-escalation in HPV-related oropharyngeal cancers: Primary analysis of the ORATOR2 randomized trial', 'Palma', 2025, pmid=40121836, doi='10.1016/j.ejca.2025.115343'))),
    ("Primary analysis, median follow-up 3.7 years (RT vs surgery):", [
        "2-year OS 100% vs 90% (95% CI 71-97), p=0.041; the target was met with RT (p=0.008) and not with surgery (p=0.296).",
        "2-year PFS 100% vs 86% (67-95), p=0.012.",
        "2-year MDADI 89 (SD 13) vs 83 (11), p=0.11; grade 2-5 toxicity in 21 vs 24 patients, p=0.51.",
    ]),
    "Conclusion: the primary RT approach gave excellent oncological and functional results and should go to phase III. Numbers are small, and the OS difference rests on the early surgical deaths.",
], read=[ab(35482348, "PubMed (2022)"), ab(40121836, "PubMed (2025)")], tags=[RP2, ABS])

ORATOR_PRO = E("ORATOR and ORATOR2 RT arms compared (60 vs 70 Gy)", "p16-positive T1-2, patient-reported outcomes; not a randomised comparison", [
    "Post hoc, 59 patients: 29 with 60 Gy (mostly weekly cisplatin) and 30 with 70 Gy (mostly 3-weekly cisplatin).",
    ('Dang A, Palma DA, Nichols AC, et al. What Is the Impact of Treatment De-Escalation on Patient-Reported Outcomes in Patients With T1-T2 Oropharyngeal Cancers? A Secondary Analysis of the ORATOR Studies. Int J Radiat Oncol Biol Phys 2027;127(1):135-144.' + sp(PL('What Is the Impact of Treatment De-Escalation on Patient-Reported Outcomes in Patients With T1-T2 Oropharyngeal Cancers? A Secondary Analysis of the ORATOR Studies', 'Dang', 2027, pmid=42349663, doi='10.1016/j.ijrobp.2026.06.3054'))),
    "Change in MDADI at 1 year +1.9 (60 Gy) vs -5.8 (70 Gy), p=0.035; better scores with 60 Gy for fatigue, pain, dry mouth, sticky saliva and others (all p&lt;0.05); less grade 2-3 dysphagia and mucositis.",
    "Conclusion: 60 Gy may bring better patient-reported outcomes; the authors await direct randomised comparisons.",
], read=[ab(42349663)], tags=["Post hoc", ABS])

SVR_META = E("Meta-analyses: transoral surgery vs (chemo)radiotherapy", "mostly non-randomised comparisons", [
    ("Survival:", [
        "Early HPV positive, 2026, 7 studies (2 randomised): OS HR 1.24 (95% CI 0.56-2.77), DFS HR 3.11 (0.85-11.29) for surgery vs RT, neither significant; after surgery 33.4% had RT and 34.4% chemoradiotherapy. " + ('Carvalho WA, Carvalho AA, Silveira AA. Transoral robotic surgery versus definitive (Chemo)radiotherapy in early HPV-positive oropharyngeal cancer: A systematic review and meta-analysis of oncologic outcomes. Oral Oncol 2026;176:107930.' + sp(PL('Transoral robotic surgery versus definitive (Chemo)radiotherapy in early HPV-positive oropharyngeal cancer: A systematic review and meta-analysis of oncologic outcomes', 'Carvalho', 2026, pmid=41806530, doi='10.1016/j.oraloncology.2026.107930'))),
        "All stages, 2026, 15 studies, 6767 patients: OS better with TORS, HR 0.51 (0.42-0.62), but not in HPV-positive disease; PFS HR 0.81 (0.50-1.29). Mostly non-randomised, selection bias likely. " + ('Zamani R, Ohadi MAD, Pouremamali R, et al. Transoral Robotic Surgery-Based Treatment Versus Definitive Chemoradiation for Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis. Head Neck 2026;48(8):2250-2260.' + sp(PL('Transoral Robotic Surgery-Based Treatment Versus Definitive Chemoradiation for Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis', 'Zamani', 2026, pmid=42087273, doi='10.1002/hed.70308'))),
        "Early stage, 2016: 5-year DSS 90.4% (RT) vs 89.6% (transoral surgery). " + ('Morisod B, Simon C. Meta-analysis on survival of patients treated with transoral surgery versus radiotherapy for early-stage squamous cell carcinoma of the oropharynx. Head Neck 2016;38 Suppl 1:E2143-50.' + sp(PL('Meta-analysis on survival of patients treated with transoral surgery versus radiotherapy for early-stage squamous cell carcinoma of the oropharynx', 'Morisod', 2016, pmid=25546375, doi='10.1002/hed.23995'))),
    ]),
    ("Function:", [
        "MDADI at last follow-up, 479 patients: mean difference -0.52 (-4.53 to 3.48), p=0.80. " + ('Campo F, Iocca O, De Virgilio A, et al. Treatment of oropharyngeal squamous cell carcinoma: Is swallowing quality better after TORS or RT?. Radiother Oncol 2023;183:109547.' + sp(PL('Treatment of oropharyngeal squamous cell carcinoma: Is swallowing quality better after TORS or RT?', 'Campo', 2023, pmid=36813176, doi='10.1016/j.radonc.2023.109547'))),
        "Quality of life, 6 studies, 555 patients: swallowing difference -0.24 (p=0.89), global score 4.55 (p=0.14). " + ('Gupta KK, De M, Athanasiou T, et al. Quality of life outcomes comparing primary Transoral Robotic Surgery (TORS) with primary radiotherapy for early-stage oropharyngeal squamous cell carcinoma: A systematic review and meta-analysis. Eur J Surg Oncol 2024;50(7):108434.' + sp(PL('Quality of life outcomes comparing primary Transoral Robotic Surgery (TORS) with primary radiotherapy for early-stage oropharyngeal squamous cell carcinoma: A systematic review and meta-analysis', 'Gupta', 2024, pmid=38795678, doi='10.1016/j.ejso.2024.108434'))),
        "16 studies, 2185 patients: fewer gastrostomy tubes at 6 and 12 months after TORS, but worse MDADI at 12 months. " + ('Tam SSC, Sogandji N, Din Abdul Jabbar MA, et al. A Meta-analysis of Functional Outcomes and Recovery Metrics Comparing Transoral Robotic Surgery and (Chemo)Radiotherapy. Otolaryngol Head Neck Surg 2026;174(1):57-76.' + sp(PL('A Meta-analysis of Functional Outcomes and Recovery Metrics Comparing Transoral Robotic Surgery and (Chemo)Radiotherapy', 'Tam', 2026, pmid=41353736, doi='10.1002/ohn.70069'))),
        "HPV positive, 23 studies, 3127 patients: surgery with adjuvant therapy vs cisplatin chemoradiotherapy, gastrostomy at 12 months 8.3% vs 4.2% (p=0.37); worse UW-QOL swallowing (84 vs 89, p=0.03) and overall scores (76 vs 84, p=0.001). " + ('Quan DL, Sukari A, Nagasaka M, et al. Gastrostomy tube dependence and patient-reported quality of life outcomes based on type of treatment for human papillomavirus-associated oropharyngeal cancer: Systematic review and meta-analysis. Head Neck 2021;43(11):3681-3696.' + sp(PL('Gastrostomy tube dependence and patient-reported quality of life outcomes based on type of treatment for human papillomavirus-associated oropharyngeal cancer: Systematic review and meta-analysis', 'Quan', 2021, pmid=34323332, doi='10.1002/hed.26829'))),
    ]),
    "Pooled complications of TORS in HPV-positive disease: haemorrhage 7% (95% CI 4-11), tracheostomy 9% (3-14), long-term gastrostomy 2% (0-3). " + ('Hajihosseni H, Hajitaghizadeh R, Sharifi HR, et al. Oncologic, functional, and economic outcomes of transoral robotic surgery for HPV-associated oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis of pathology and treatment strategies. J Robot Surg 2026;20(1):515.' + sp(PL('Oncologic, functional, and economic outcomes of transoral robotic surgery for HPV-associated oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis of pathology and treatment strategies', 'Hajihosseni', 2026, pmid=42162526, doi='10.1007/s11701-026-03480-9'))),
    "Conclusion: no proven oncological difference in early HPV-positive disease; functional differences are small. The Cochrane review of 2016 found no completed randomised trial; ORATOR and ORATOR2 came later. " + ('Howard J, Masterson L, Dwivedi RC, et al. Minimally invasive surgery versus radiotherapy/chemoradiotherapy for small-volume primary oropharyngeal carcinoma. Cochrane Database Syst Rev 2016;12(12):CD010963.' + sp(PL('Minimally invasive surgery versus radiotherapy/chemoradiotherapy for small-volume primary oropharyngeal carcinoma', 'Howard', 2016, pmid=27943254, doi='10.1002/14651858.CD010963.pub2'))),
], read=[ab(41806530, "PubMed (Carvalho)"), ab(42087273, "PubMed (Zamani)"), ab(25546375, "PubMed (Morisod)"), ab(36813176, "PubMed (Campo)"), ab(38795678, "PubMed (Gupta)"),
         ab(41353736, "PubMed (Tam)"), ab(34323332, "PubMed (Quan)"), ab(42162526, "PubMed (Hajihosseni)"), ab(27943254, "PubMed (Cochrane)")], tags=[META, ABS])

BESTOF = E("EORTC-1420 Best-Of (Europe; NCT02984410)", "IMRT vs transoral surgery, early-stage oropharynx, supraglottis and hypopharynx", [
    "Randomised trial, primary endpoint change in MDADI; 112 patients enrolled.",
    "Status: active, not recruiting; primary completion listed as June 2025. No results were found up to December 2026.",
], read=[nct("NCT02984410")], tags=["No results yet"])

TONSIL_TOS = E("Second tonsil: unilateral vs bilateral transoral surgery", "tonsillar cancer, clinically normal opposite tonsil", [
    "Meta-analysis, 11 studies, 1486 patients (634 bilateral, 852 unilateral).",
    ('Peterson AM, Cruz L, Wu MP, et al. Unilateral vs Bilateral Transoral Surgery for Tonsillar Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis. JAMA Otolaryngol Head Neck Surg 2025;151(12):1148-1156.' + sp(PL('Unilateral vs Bilateral Transoral Surgery for Tonsillar Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis', 'Peterson', 2025, pmid=40810933, doi='10.1001/jamaoto.2025.2235'))),
    "Second primary in the opposite tonsil: synchronous 4.0% (95% CI 2.0-5.0) when it was removed, metachronous 0.1% (0-1) when it was left. No difference in bleeding, gastrostomy, 2-year or 5-year OS, or 2-year DFS; 5-year DFS was 11.1 percentage points higher with bilateral surgery (1.6-20.5).",
    "Conclusion: the authors regard omission of the contralateral tonsillectomy as safe.",
], read=[ab(40810933)], tags=[META, ABS])

# ============================================================== adjuvant treatment after transoral surgery

E3311 = E("ECOG-ACRIN E3311 (USA; NCT01898494)", "50 vs 60 Gy after transoral surgery, intermediate-risk p16-positive cancer", [
    "Phase II with a randomised comparison; cT1-2, stage III-IV (AJCC 7), no matted nodes; 495 operated, 359 evaluable. Arm A (clear margins, 0-1 node, no ENE; n=38) observed; clear margins with 2-4 nodes or ENE up to 1 mm randomised to 50 Gy (B, n=100) or 60 Gy (C, n=108); arm D (positive margin, more than 4 nodes or ENE over 1 mm; n=113) 60-66 Gy with weekly cisplatin 40 mg/m2. Primary endpoint: 2-year PFS; 50 Gy promising if the lower 90% limit exceeded 85%.",
    ('Ferris RL, Flamand Y, Weinstein GS, et al. Phase II Randomized Trial of Transoral Surgery and Low-Dose Intensity Modulated Radiation Therapy in Resectable p16+ Locally Advanced Oropharynx Cancer: An ECOG-ACRIN Cancer Research Group Trial (E3311). J Clin Oncol 2022;40(2):138-149.' + sp(PL('Phase II Randomized Trial of Transoral Surgery and Low-Dose Intensity Modulated Radiation Therapy in Resectable p16+ Locally Advanced Oropharynx Cancer: An ECOG-ACRIN Cancer Research Group Trial (E3311)', 'Ferris', 2022, pmid=34699271, doi='10.1200/JCO.21.01752'))),
    ('Burtness B, Flamand Y, Quon H, et al. Long-Term Follow-Up of E3311, an ECOG-ACRIN Cancer Research Group Phase II Trial of Transoral Surgery and Risk-Based Adjuvant Treatment in Human Papillomavirus-Initiated Oropharynx Cancer. J Clin Oncol 2025;43(23):2559-2565.' + sp(PL('Long-Term Follow-Up of E3311, an ECOG-ACRIN Cancer Research Group Phase II Trial of Transoral Surgery and Risk-Based Adjuvant Treatment in Human Papillomavirus-Initiated Oropharynx Cancer', 'Burtness', 2025, pmid=40493877, doi='10.1200/JCO-24-02550'))),
    ("Outcomes (90% CI):", [
        "2-year PFS: A 96.9%, B 94.9% (91.3-98.6), C 96.0% (92.8-99.3), D 90.7% (86.2-95.4); median follow-up 35.2 months.",
        "54-month PFS: A 93.2%, B 94.9% (89.7-97.5), C 90.2% (82.7-94.6), D 85.5% (77.5-90.8). 54-month OS: 97.1%, 97.9%, 95.1%, 92.5%.",
        "Observed arm A: 0 of 11 pN0 but 4 of 27 pN1 patients recurred, 3 of them after more than 40 months.",
    ]),
    "Swallowing study (314 patients): aspiration rose from 2.5% to 12.7% after surgery; at 6 months it was 3.7% (50 Gy) vs 18.0% (60 Gy), p=0.02, but at 24 months 7.3% vs 11.1%, p=0.72. " + ('Hutcheson KA, Flamand Y, Manduchi B, et al. Functional impact of transoral surgery and risk-based adjuvant therapy in human papillomavirus-associated oropharyngeal cancer: swallowing outcomes from ECOG-ACRIN E3311. JCO Oncol Adv 2025;2(1):e2500092.' + sp(PL('Functional impact of transoral surgery and risk-based adjuvant therapy in human papillomavirus-associated oropharyngeal cancer: swallowing outcomes from ECOG-ACRIN E3311', 'Hutcheson', 2025, pmid=41924493, doi='10.1200/oa-25-00092'))),
    "Pooled with the MINT trial, the change in MDADI at 1 year did not differ between 42-49, 50-59 and 60 Gy (p=0.46). " + ('Tharakan T, Puram SV, Paniello RC, et al. Patient-Reported Swallowing Outcomes in HPV+ Oropharyngeal Cancer by Postoperative Chemoradiation Dose in MINT and E3311. Otolaryngol Head Neck Surg 2025;173(2):410-419.' + sp(PL('Patient-Reported Swallowing Outcomes in HPV+ Oropharyngeal Cancer by Postoperative Chemoradiation Dose in MINT and E3311', 'Tharakan', 2025, pmid=40432516, doi='10.1002/ohn.1261'))),
    "Conclusion: 50 Gy gave excellent PFS and OS in intermediate-risk disease, regardless of smoking; pN1 patients are at risk of late recurrence without RT. The trial was not powered to compare 50 with 60 Gy.",
], read=[ab(34699271, "PubMed (2022)"), pmc("PMC12331204"), ("PMC full text (swallowing)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13038040/"), ab(40432516, "PubMed (MINT and E3311)")], tags=[RP2])

MC1675 = E("MC1675 / DART-HPV (Mayo Clinic, USA; NCT02908477)", "30-36 Gy with docetaxel vs 60 Gy with cisplatin after surgery", [
    "Randomised phase III (2:1), two centres, Oct 2016 - Aug 2020; pathological stage III-IV (AJCC 7) p16 positive with at least one intermediate risk factor. 228 enrolled, 194 treated and analysed (130 vs 64). DART 30-36 Gy in 1.5-1.8 Gy twice daily over 2 weeks with docetaxel 15 mg/m2 on days 1 and 8, vs 60 Gy in 30 fractions with weekly cisplatin 40 mg/m2. Primary endpoint: chronic grade 3 or worse toxicity 3-24 months after RT.",
    ('Ma D, Price K, Moore E, et al. De-escalated adjuvant radiotherapy versus standard adjuvant treatment for human papillomavirus-associated oropharyngeal squamous cell carcinoma (MC1675): a phase 3, open-label, randomised controlled trial. Lancet Oncol 2025;26(9):1227-1239.' + sp(PL('De-escalated adjuvant radiotherapy versus standard adjuvant treatment for human papillomavirus-associated oropharyngeal squamous cell carcinoma (MC1675): a phase 3, open-label, randomised controlled trial', 'Ma', 2025, pmid=40907518, doi='10.1016/S1470-2045(25)00324-9'))) + " An erratum was published in January 2026 (Lancet Oncol 2026;27(1):e9).",
    "Median follow-up 37.3 months.",
    ("Outcomes (DART vs standard):", [
        "Chronic grade 3 or worse toxicity 3% vs 11%, p=0.042; chronic feeding tube 2% vs 8%, p=0.039.",
        "Registry figures at 2 years: loco-regional control 95.9% vs 98.3%, DFS 88.2% vs 96.6%, OS 96.9% vs 98.3%; distant failure in 8 of 125 vs 1 of 61 patients (no test reported).",
        "Interim report at ASTRO 2021: with ENE 2-year PFS 78.9% vs 96.2%; with ENE and pN2 disease 42.9% after DART.",
    ]),
    "Conclusion: less severe late toxicity with DART. The trial was not designed to show equal disease control, and the investigators urge caution for pN2 disease with ENE.",
], read=[ab(40907518), nct("NCT02908477"), ("CancerNetwork (ASTRO 2021)", "https://www.cancernetwork.com/view/dart-yields-robust-survival-benefit-vs-standard-of-care-in-hpv-associated-oropharyngeal-squamous-cell-carcinoma"), ("ASCO Post (ASTRO 2021)", "https://ascopost.com/articles/2021/11-november/de-escalation-of-radiation-therapy-for-hpv-positive-intermediate-risk-oropharyngeal-cancer/")], tags=[ABS])

MC1273 = E("MC1273 and pooled DART results (Mayo Clinic, USA)", "30 Gy, or 36 Gy to nodal levels with ENE, twice daily over 2 weeks with docetaxel", [
    "MC1273: single-arm phase II, 80 patients 2013-2016, 10 pack-years or less, negative margins; median follow-up 36 months. 2-year loco-regional control 96.2%, PFS 91.1%, OS 98.7%. " + ('Ma DJ, Price KA, Moore EJ, et al. Phase II Evaluation of Aggressive Dose De-Escalation for Adjuvant Chemoradiotherapy in Human Papillomavirus-Associated Oropharynx Squamous Cell Carcinoma. J Clin Oncol 2019;37(22):1909-1918.' + sp(PL('Phase II Evaluation of Aggressive Dose De-Escalation for Adjuvant Chemoradiotherapy in Human Papillomavirus-Associated Oropharynx Squamous Cell Carcinoma', 'Ma', 2019, pmid=31163012, doi='10.1200/JCO.19.00463'))),
    "Long-term function (79 patients): two grade 3 late events, no feeding-tube dependence. " + ('Price K, Van Abel KM, Moore EJ, et al. Long-Term Toxic Effects, Swallow Function, and Quality of Life on MC1273: A Phase 2 Study of Dose De-escalation for Adjuvant Chemoradiation in Human Papillomavirus-Positive Oropharyngeal Cancer. Int J Radiat Oncol Biol Phys 2022;114(2):256-265.' + sp(PL('Long-Term Toxic Effects, Swallow Function, and Quality of Life on MC1273: A Phase 2 Study of Dose De-escalation for Adjuvant Chemoradiation in Human Papillomavirus-Positive Oropharyngeal Cancer', 'Price', 2022, pmid=35675850, doi='10.1016/j.ijrobp.2022.05.047'))),
    "On-trial and routine use, 282 patients: 2-year PFS 93% in both groups. pN1 without ENE: 5-year PFS 96% (95% CI 92-100); pN1 with ENE 87% (81-94). " + ('Hidalgo CM, Bogan AW, Rourk KS, et al. De-Escalated Adjuvant Radiation Therapy in Patients With HPV-Positive Oropharyngeal Cancer. JAMA Netw Open 2026;9(5):e2612837.' + sp(PL('De-Escalated Adjuvant Radiation Therapy in Patients With HPV-Positive Oropharyngeal Cancer', 'Hidalgo', 2026, pmid=42149594, doi='10.1001/jamanetworkopen.2026.12837'))),
    "Pooled MC1273 and MC1675 (202 patients, 2022 symposium report): 2-year PFS 97.7% without ENE, 92.5% with ENE and pN1, 54.5% (36.4-81.7) with ENE and pN2.",
    "Conclusion: excellent results in pN1 without ENE; the regimen looks inadequate for pN2 with ENE.",
], read=[ab(31163012, "PubMed (MC1273)"), ab(35675850, "PubMed (late toxicity)"), ab(42149594, "PubMed (2026 cohort)"),
         ("CancerNetwork (2022 symposium)", "https://www.cancernetwork.com/view/dart-meets-noninferiority-pfs-benchmark-in-hpv-related-opscc")], tags=[SA2, ABS])

PENN = E("University of Pennsylvania phase II trials (USA): smaller volumes and doses after TORS", "HPV-positive, transoral robotic surgery and neck dissection", [
    ("AVOID (NCT02159703), 60 patients 2014-2017, pT1-2 N1-3, margins 2 mm or more, no perineural or lymphovascular invasion:", [
        "RT 60-66 Gy to the involved neck and 54 Gy to the uninvolved neck; the resected primary site was spared (mean dose 36.9 Gy). Chemotherapy for ENE.",
        "Median follow-up 2.4 years: one recurrence at the primary site, 2-year local recurrence-free survival 97.9% (95% CI 86.1-99.7); one regional and two distant failures.",
        ('Swisher-McClure S, Lukens JN, Aggarwal C, et al. A Phase 2 Trial of Alternative Volumes of Oropharyngeal Irradiation for De-intensification (AVOID): Omission of the Resected Primary Tumor Bed After Transoral Robotic Surgery for Human Papilloma Virus-Related Squamous Cell Carcinoma of the Oropharynx. Int J Radiat Oncol Biol Phys 2020;106(4):725-732.' + sp(PL('A Phase 2 Trial of Alternative Volumes of Oropharyngeal Irradiation for De-intensification (AVOID): Omission of the Resected Primary Tumor Bed After Transoral Robotic Surgery for Human Papilloma Virus-Related Squamous Cell Carcinoma of the Oropharynx', 'Swisher-McClure', 2020, pmid=31785337, doi='10.1016/j.ijrobp.2019.11.021'))),
    ]),
    ("Successor trial, 149 patients 2018-2022, pT0-3 pN0-1 (AJCC 8):", [
        "50 Gy in 25 fractions to involved areas, 45 Gy to other areas at risk; primary bed left out in selected pT1-2 tumours; contralateral neck limited to the levels involved on the other side.",
        "Median follow-up 48 months: no local and 2 regional recurrences, 5-year loco-regional control 98.0% (95.3-100); distant metastases in 6.7%.",
        "Detectable postoperative HPV DNA (79 patients tested) was associated with metastasis, not with loco-regional control.",
        ('Lukens JN, Riina MD, Weinstein G, et al. Long-Term Results of a Phase 2 Clinical Trial of Radiation Volume and Dose Deintensification Following Transoral Robotic Surgery and Neck Dissection for Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma. Int J Radiat Oncol Biol Phys 2026;126(2):318-329.' + sp(PL('Long-Term Results of a Phase 2 Clinical Trial of Radiation Volume and Dose Deintensification Following Transoral Robotic Surgery and Neck Dissection for Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma', 'Lukens', 2026, pmid=41999781, doi='10.1016/j.ijrobp.2026.04.015'))),
    ]),
    "Conclusion: reduced dose and volume kept high loco-regional control in selected patients; not randomised.",
], read=[ab(31785337, "PubMed (AVOID)"), ab(41999781, "PubMed (2026)")], tags=[SA2, ABS])

SIRS = E("SIRS (Mount Sinai, USA; NCT02072148)", "observation, 50 Gy or 56 Gy chemoradiotherapy by pathology after TORS", [
    "Non-randomised phase II, p16 positive, under 20 pack-years, 54 evaluable: no poor-risk feature, surveillance (25); perineural or lymphovascular invasion, 50 Gy (15); ENE, more than 3 nodes or positive margin, 56 Gy with weekly cisplatin (14).",
    ('Miles BA, Posner MR, Gupta V, et al. De-Escalated Adjuvant Therapy After Transoral Robotic Surgery for Human Papillomavirus-Related Oropharyngeal Carcinoma: The Sinai Robotic Surgery (SIRS) Trial. Oncologist 2021;26(6):504-513.' + sp(PL('De-Escalated Adjuvant Therapy After Transoral Robotic Surgery for Human Papillomavirus-Related Oropharyngeal Carcinoma: The Sinai Robotic Surgery (SIRS) Trial', 'Miles', 2021, pmid=33675133, doi='10.1002/onco.13742'))),
    "Median follow-up 43.9 months: PFS 91.3%, 86.7% and 93.3% by group; DSS 98.1%. Five loco-regional failures, four of them salvaged.",
    "SIRS 2.0 (NCT05419089): surgery alone with HPV DNA follow-up, 83 planned, recruiting; no results.",
], read=[ab(33675133), nct("NCT05419089")], tags=[SA2, ABS])

ENECHEMO = E("Is chemotherapy needed with adjuvant RT for ENE or positive margins? ADEPT and retrospective data", "p16-positive, resected", [
    "ADEPT (USA; NCT01687413), phase III, RT 60 Gy with vs without cisplatin for ENE: closed early for slow accrual and funding with 42 patients. Posted results, RT vs RT with cisplatin: loco-regional control 26 of 27 vs 9 of 11, distant metastasis 2 of 27 vs 0 of 11; no conclusion possible.",
    "National Cancer Database, 14,071 patients: OS with chemoradiotherapy vs RT not different for positive margins (HR 0.84, 95% CI 0.56-1.28), ENE (0.93, 0.69-1.27) or both (0.73, 0.41-1.31). " + ('Fenlon JB, Hutten RJ, Weil CR, et al. Comparing adjuvant radiation to adjuvant chemoradiation in postsurgical p16+ oropharyngeal carcinoma patients with extranodal extension or positive margins. Head Neck 2022;44(3):606-614.' + sp(PL('Comparing adjuvant radiation to adjuvant chemoradiation in postsurgical p16+ oropharyngeal carcinoma patients with extranodal extension or positive margins', 'Fenlon', 2022, pmid=34931386, doi='10.1002/hed.26951'))),
    "Systematic review 2026, 13 retrospective cohorts (9 from the same database): nearly all found no survival gain with chemotherapy for ENE; more acute toxicity. " + ('Zarrella D, Caraway JJ, Oroho M, et al. Does Adjuvant Chemotherapy Improve Outcomes in HPV+ Oropharyngeal Cancer with Extranodal Extension? A Systematic Review. Otolaryngol Head Neck Surg 2026 (online first).' + sp(PL('Does Adjuvant Chemotherapy Improve Outcomes in HPV+ Oropharyngeal Cancer with Extranodal Extension? A Systematic Review', 'Zarrella', 2026, pmid=43164437, doi='10.1002/ohn.70543'))),
    "PATHOS group C (60 Gy with vs without cisplatin) is the randomised test and has not reported. The trials that set the standard (EORTC 22931, RTOG 9501) predate p16 testing: see " + hn("Post-op", "postoperative treatment") + ".",
], read=[nct("NCT01687413"), ab(34931386, "PubMed (NCDB)"), ab(43164437, "PubMed (review)")], tags=[REG, ABS])

PATHOS = E("PATHOS (UK-led, international; NCT02215265)", "risk-adapted adjuvant treatment after transoral surgery, HPV positive T1-3 N0-2b", [
    "Randomised phase III, 1269 patients listed. Group B (intermediate risk): 60 Gy in 30 vs 50 Gy in 25 fractions. Group C (high risk): 60 Gy with vs without cisplatin. Co-primary endpoints: MDADI and OS.",
    "Status: active, not recruiting; primary completion listed as October 2027. No comparison of the randomised arms had been published up to December 2026.",
    "Surgical sub-study, 508 patients (195 laser, 313 robotic): nasogastric tube 7.9% (laser) vs 45.0% (robotic), adjusted OR 4.41 (95% CI 1.01-19.32); MDADI 4 weeks after surgery 4.89 points lower after robotic surgery (1.50-8.27). Not randomised. " + ("O'Hara JT, Hurt CN, Ingarfield K, et al. Transoral Laser or Robotic Surgery Outcomes for Oropharyngeal Carcinoma: Secondary Analysis of the PATHOS Randomized Clinical Trial. JAMA Otolaryngol Head Neck Surg 2024;150(11):1002-11." + sp(PL('Transoral Laser or Robotic Surgery Outcomes for Oropharyngeal Carcinoma: Secondary Analysis of the PATHOS Randomized Clinical Trial', "O'Hara", 2024, pmid=39388196, doi='10.1001/jamaoto.2024.3371'))),
    "The Cochrane review of 2018 found no completed randomised trial of adjuvant de-escalation. " + ('Howard J, Dwivedi RC, Masterson L, et al. De-intensified adjuvant (chemo)radiotherapy versus standard adjuvant chemoradiotherapy post transoral minimally invasive surgery for resectable HPV-positive oropharyngeal carcinoma. Cochrane Database Syst Rev 2018;12(12):CD012939.' + sp(PL('De-intensified adjuvant (chemo)radiotherapy versus standard adjuvant chemoradiotherapy post transoral minimally invasive surgery for resectable HPV-positive oropharyngeal carcinoma', 'Howard', 2018, pmid=30550641, doi='10.1002/14651858.CD012939.pub2'))),
], read=[nct("NCT02215265"), ab(39388196, "PubMed (surgical sub-study)"), ab(30550641, "PubMed (Cochrane)")], tags=["No randomised results yet", ABS])

DEESC_META = E("De-escalation meta-analysis (Petrelli)", "reduced vs standard treatment, HPV-positive oropharyngeal cancer, all settings", [
    "55 prospective and retrospective studies, 38,929 patients.",
    ('Petrelli F, Luciani A, Ghidini A, et al. Treatment de-escalation for HPV+ oropharyngeal cancer: A systematic review and meta-analysis. Head Neck 2022;44(5):1255-1266.' + sp(PL('Treatment de-escalation for HPV+ oropharyngeal cancer: A systematic review and meta-analysis', 'Petrelli', 2022, pmid=35238114, doi='10.1002/hed.27019'))),
    "De-escalated treatment overall: OS HR 1.33 (95% CI 1.17-1.52), PFS HR 2.11 (1.65-2.69). In the adjuvant setting standard and de-escalated treatment gave similar OS.",
    "Conclusion: de-escalation should not be adopted widely outside trials.",
], read=[ab(35238114)], tags=[META, ABS])

# ============================================================== surgery + RT vs chemoradiotherapy

SING = E("Singapore trial (Soo), figures checked", "surgery and adjuvant RT vs concurrent chemoradiotherapy, resectable stage III-IV", [
    "119 patients were randomised (60 surgery, 59 chemoradiotherapy) between August 1996 and February 2002, not 199 as printed in the original text below.",
    ('Soo KC, Tan EH, Wee J, et al. Surgery and adjuvant radiotherapy vs concurrent chemoradiotherapy in stage III/IV nonmetastatic squamous cell head and neck cancer: a randomised comparison. Br J Cancer 2005;93(3):279-86.' + sp(PL('Surgery and adjuvant radiotherapy vs concurrent chemoradiotherapy in stage III/IV nonmetastatic squamous cell head and neck cancer: a randomised comparison', 'Soo', 2005, pmid=16012523, doi='10.1038/sj.bjc.6602696'))),
    "3-year DFS 50% vs 40%, not significant; median OS 2.7 vs 2.2 years. Organ preservation 45% overall, 68% in larynx and hypopharynx, 55% in the oropharynx.",
], read=[pmc("PMC2361563")])

SCRT_META = E("Meta-analyses: primary surgery vs primary (chemo)radiotherapy in HPV-negative or advanced disease", "non-randomised comparisons with a high risk of selection bias", [
    "HPV negative, 22 studies, 1903 patients: pooled 5-year OS 54.1% (95% CI 44.4-65.9) with surgery vs 45.7% (41.8-49.9) with (chemo)radiotherapy. " + ('Festa BM, Schaefer N, Reschly W, et al. P16/HPV-negative oropharyngeal squamous cell carcinoma survival: Comparing primary surgery to primary chemoradiotherapy. A systematic review and meta-analysis. Eur J Surg Oncol 2025;51(7):109739.' + sp(PL('P16/HPV-negative oropharyngeal squamous cell carcinoma survival: Comparing primary surgery to primary chemoradiotherapy. A systematic review and meta-analysis', 'Festa', 2025, pmid=40101682, doi='10.1016/j.ejso.2025.109739'))),
    "HPV negative, 47 studies: upfront surgery vs non-surgical treatment (24 cohort studies), OS HR 0.63 (0.56-0.71), DFS HR 0.48 (0.30-0.76); risk of bias high or serious. " + ('Panda S, Gurusamy KS, Thakar A, et al. Treatment outcomes for human papillomavirus negative oropharyngeal cancer: A meta-analysis. Eur J Surg Oncol 2025;51(8):110005.' + sp(PL('Treatment outcomes for human papillomavirus negative oropharyngeal cancer: A meta-analysis', 'Panda', 2025, pmid=40250267, doi='10.1016/j.ejso.2025.110005'))),
    "Advanced stage, 44 studies, 35,681 patients: best 5-year OS, 67.1% (55.6-77.6), with surgery and chemoradiotherapy. " + ('Scharner MK, Owen JM, Nguyen SA, et al. Surgical Versus Non-Surgical Treatment of Advanced Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis. Head Neck 2025;47(9):2486-2498.' + sp(PL('Surgical Versus Non-Surgical Treatment of Advanced Oropharyngeal Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis', 'Scharner', 2025, pmid=40251951, doi='10.1002/hed.28167'))),
    "Conclusion: the authors warn that confounding may explain the differences. No modern randomised trial compares primary surgery with chemoradiotherapy in HPV-negative oropharyngeal cancer.",
], read=[ab(40101682, "PubMed (Festa)"), ab(40250267, "PubMed (Panda)"), ab(40251951, "PubMed (Scharner)")], tags=[META, ABS])

# ============================================================== brachytherapy

TMH = E("Tata Memorial trial (India; Budrukkar)", "IMRT alone vs IMRT with brachytherapy boost, T1-2 N0 oropharynx", [
    "Randomised, 90 patients Nov 2010 - Feb 2020 (46 vs 44). All had IMRT 50 Gy in 25 fractions, then IMRT 20 Gy in 10 fractions or HDR brachytherapy 21 Gy in 7 fractions, two a day. Primary endpoint: xerostomia at 6 months on salivary scintigraphy (67 patients evaluable).",
    ('Budrukkar A, Murthy V, Kashid S, et al. Intensity-Modulated Radiation Therapy Alone Versus Intensity-Modulated Radiation Therapy and Brachytherapy for Early-Stage Oropharyngeal Cancers: Results From a Randomized Controlled Trial. Int J Radiat Oncol Biol Phys 2024;118(5):1541-1551.' + sp(PL('Intensity-Modulated Radiation Therapy Alone Versus Intensity-Modulated Radiation Therapy and Brachytherapy for Early-Stage Oropharyngeal Cancers: Results From a Randomized Controlled Trial', 'Budrukkar', 2024, pmid=37660737, doi='10.1016/j.ijrobp.2023.08.056'))),
    ("Outcomes (IMRT vs IMRT with brachytherapy):", [
        "Xerostomia at 6 months 44% (14/32) vs 14% (5/35), p=0.008.",
        "RTOG grade 2 or worse xerostomia at any time 30% vs 6.7%, p=0.02.",
        "3-year local control 56.4% (95% CI 43-73) vs 66.2% (53-82), p=0.24; median follow-up 42.5 months.",
    ]),
    "Conclusion: the brachytherapy boost significantly reduced xerostomia; local control was not significantly different. It is the only randomised brachytherapy trial found in the oropharynx.",
], read=[ab(37660737)], tags=[ABS])

BT_SERIES = E("Brachytherapy boost series", "external beam RT followed by interstitial implant", [
    "Al-Mamgani, 167 patients 2000-2011, T1-3 N0-3, 46 Gy IMRT and 22 Gy brachytherapy, neck dissection if node positive: 5-year local control 94%, regional control 97%, OS 72%; late grade 2 or worse xerostomia 11%, dysphagia 8%. " + ('Al-Mamgani A, Levendag PC, van Rooij P, et al. Intensity-modulated radiotherapy followed by a brachytherapy boost for oropharyngeal cancer. Head Neck 2013;35(12):1689-97.' + sp(PL('Intensity-modulated radiotherapy followed by a brachytherapy boost for oropharyngeal cancer', 'Al-Mamgani', 2013, pmid=23483648, doi='10.1002/hed.23244'))),
    "Chen, University of Utah, 90 patients 1984-2001: 5-year local control 76% (T1 83%, T2 79%, T3 79%, T4 64%), OS 55%; severe complications in 13, two treatment-related deaths. " + ('Chen J, Pappas L, Moeller JH, et al. Treatment of oropharyngeal squamous cell carcinoma with external beam radiation combined with interstitial brachytherapy. Head Neck 2007;29(4):362-9.' + sp(PL('Treatment of oropharyngeal squamous cell carcinoma with external beam radiation combined with interstitial brachytherapy', 'Chen', 2007, pmid=17163468, doi='10.1002/hed.20528'))),
    "Nose, 82 patients 1993-2003, HDR: 5-year local control 82% (T1-2 89%, T3-4 66%); transient soft-tissue necrosis 29%. " + ('Nose T, Koizumi M, Nishiyama K. High-dose-rate interstitial brachytherapy for oropharyngeal carcinoma: results of 83 lesions in 82 patients. Int J Radiat Oncol Biol Phys 2004;59(4):983-91.' + sp(PL('High-dose-rate interstitial brachytherapy for oropharyngeal carcinoma: results of 83 lesions in 82 patients', 'Nose', 2004, pmid=15234031, doi='10.1016/j.ijrobp.2003.12.015'))),
    "Embring, dose above 72 Gy: brachytherapy boost (134 patients) vs simultaneous integrated boost (111), no significant difference in OS, PFS or grade 3 or worse toxicity. " + ('Embring A, Onjukka E, Mercke C, et al. Dose escalation in oropharyngeal cancer: a comparison of simultaneous integrated boost and brachytherapy boost. Radiat Oncol 2023;18(1):65.' + sp(PL('Dose escalation in oropharyngeal cancer: a comparison of simultaneous integrated boost and brachytherapy boost', 'Embring', 2023, pmid=37029424, doi='10.1186/s13014-023-02256-x'))),
    "Embring, 215 dose-escalated vs 215 matched patients at 68 Gy: 5-year OS 77.8% vs 73.7% (p=0.24), but more grade 3 or worse osteoradionecrosis (8.8% vs 1.9%) and dysphagia (18.1% vs 9.8%). " + ('Embring A, Onjukka E, Mercke C, et al. Dose Escalation of Oropharyngeal Cancer: Long-Time Follow-Up and Side Effects. Cancers (Basel) 2023;15(9):2580.' + sp(PL('Dose Escalation of Oropharyngeal Cancer: Long-Time Follow-Up and Side Effects', 'Embring', 2023, pmid=37174046, doi='10.3390/cancers15092580'))),
    "The GEC-ESTRO ACROP recommendations (2017 update) cover technique, dose and selection for the oropharynx; only the abstract was read, so no dose is given here. " + ('Kovács G, Martinez-Monge R, Budrukkar A, et al. GEC-ESTRO ACROP recommendations for head &amp; neck brachytherapy in squamous cell carcinomas: 1st update - Improvement by cross sectional imaging based treatment planning and stepping source technology. Radiother Oncol 2017;122(2):248-254.' + sp(PL('GEC-ESTRO ACROP recommendations for head & neck brachytherapy in squamous cell carcinomas: 1st update - Improvement by cross sectional imaging based treatment planning and stepping source technology', 'Kovács', 2017, pmid=27889184, doi='10.1016/j.radonc.2016.10.008'))),
], read=[ab(23483648, "PubMed (Al-Mamgani)"), ab(17163468, "PubMed (Utah)"), ab(15234031, "PubMed (Nose)"), ab(37029424, "PubMed (Embring, boost)"), ab(37174046, "PubMed (Embring, escalation)"), ab(27889184, "PubMed (GEC-ESTRO)")], tags=[RETRO, ABS])

# ============================================================== neck: elective volume and dose

INFIELD = E("INFIELD (USA; NCT03067610)", "smaller elective volume and dose, oropharynx and larynx", [
    "Single-arm phase II, two centres, 72 patients (51 oropharynx) Jan 2017 - Nov 2018. In the oropharynx only the involved and immediately adjacent levels had 40 Gy in 20 fractions; involved nodes were boosted by 30 Gy and suspicious nodes by 24 Gy in 15 fractions. 90% had chemoradiotherapy. Primary endpoint: solitary recurrence in the elective volume.",
    ('Sher DJ, Pham NL, Shah JL, et al. Prospective Phase 2 Study of Radiation Therapy Dose and Volume De-escalation for Elective Neck Treatment of Oropharyngeal and Laryngeal Cancer. Int J Radiat Oncol Biol Phys 2021;109(4):932-940.' + sp(PL('Prospective Phase 2 Study of Radiation Therapy Dose and Volume De-escalation for Elective Neck Treatment of Oropharyngeal and Laryngeal Cancer', 'Sher', 2021, pmid=33127491, doi='10.1016/j.ijrobp.2020.09.063'))),
    "Median follow-up 24.7 months: no solitary elective recurrence; 7 nodal recurrences, 5 in field and 2 elective together with an in-field recurrence.",
    "Conclusion: reducing the elective dose and volume appears oncologically sound. The wider evidence on elective dose is on the page " + hn("RT_Technique", "RT technique") + ".",
], read=[ab(33127491)], tags=[SA2, ABS])

MSK30 = E("30 Gy to elective regions (Tsai, USA)", "HPV positive, definitive chemoradiotherapy", [
    "Retrospective, 276 consecutive patients 2017-2019: 30 Gy in 15 fractions to elective regions, then 40 Gy in 20 fractions to gross disease (70 Gy in total); levels IB and V on both sides and the high retropharyngeal nodes of the uninvolved neck were left out.",
    ('Tsai CJ, McBride SM, Riaz N, et al. Evaluation of Substantial Reduction in Elective Radiotherapy Dose and Field in Patients With Human Papillomavirus-Associated Oropharyngeal Carcinoma Treated With Definitive Chemoradiotherapy. JAMA Oncol 2022;8(3):364-372.' + sp(PL('Evaluation of Substantial Reduction in Elective Radiotherapy Dose and Field in Patients With Human Papillomavirus-Associated Oropharyngeal Carcinoma Treated With Definitive Chemoradiotherapy', 'Tsai', 2022, pmid=35050342, doi='10.1001/jamaoncol.2021.6416'))),
    "Median follow-up 26 months: 24-month loco-regional control 97.0%, PFS 88.0%, OS 95.1%. Of 8 loco-regional recurrences 7 were at sites that had 70 Gy; one arose in a node not recognised as gross disease that had 30 Gy. Feeding tube in 6.2%.",
    "Conclusion: favourable outcome; long-term data are needed.",
], read=[ab(35050342)], tags=[RETRO, ABS])

SPARE = E("Leaving out the contralateral retropharyngeal and high level II nodes, and level IB", "uninvolved contralateral neck", [
    "Iyizoba-Ebozue, 238 oropharyngeal patients, bilateral neck RT, median follow-up 30.6 months: contralateral high level II left out in 159 and retropharyngeal nodes in 175; no recurrence in either region. " + ('Iyizoba-Ebozue Z, Murray LJ, Ramasamy S, et al. Radiotherapy for Oropharyngeal Carcinoma With an Uninvolved Contralateral Neck: The Safety of Omission of Contralateral High Level II and Retropharyngeal Lymph Nodes From Elective Target Volumes. Clin Oncol (R Coll Radiol) 2021;33(5):331-339.' + sp(PL('Radiotherapy for Oropharyngeal Carcinoma With an Uninvolved Contralateral Neck: The Safety of Omission of Contralateral High Level II and Retropharyngeal Lymph Nodes From Elective Target Volumes', 'Iyizoba-Ebozue', 2021, pmid=33358282, doi='10.1016/j.clon.2020.12.007'))),
    "Spencer, several head and neck sites, 406 patients with an uninvolved contralateral neck: no failure in the spared retropharyngeal nodes (95% CI 0-1.3%) or high neck (0-0.7%), better MDADI scores. " + ('Spencer CR, Gay HA, Haughey BH, et al. Eliminating radiotherapy to the contralateral retropharyngeal and high level II lymph nodes in head and neck squamous cell carcinoma is safe and improves quality of life. Cancer 2014;120(24):3994-4002.' + sp(PL('Eliminating radiotherapy to the contralateral retropharyngeal and high level II lymph nodes in head and neck squamous cell carcinoma is safe and improves quality of life', 'Spencer', 2014, pmid=25143048, doi='10.1002/cncr.28938'))),
    "Level IB (Ross), T1-2 N+ HPV positive: no level IB failure after 79 necks were spared, median follow-up 59.3 months; late grade 2 or worse xerostomia 0% with bilateral sparing vs 53% with bilateral treatment (small groups, 9 and 16 patients). " + ('Ross RB, Juloori A, Varra V, et al. Five-year outcomes of sparing level IB in node-positive, human papillomavirus-associated oropharyngeal carcinoma: A safety and efficacy analysis. Oral Oncol 2019;89:66-71.' + sp(PL('Five-year outcomes of sparing level IB in node-positive, human papillomavirus-associated oropharyngeal carcinoma: A safety and efficacy analysis', 'Ross', 2019, pmid=30732961, doi='10.1016/j.oraloncology.2018.12.020'))),
    "Bahig, phase II in lateralised p16-positive disease, 29 patients: elective dose 43.2 Gy in 24 fractions, contralateral retropharyngeal nodes and level IV left out; 5-year loco-regional control and OS 100%. " + ('Bahig H, Lambert L, Filion E, et al. Phase II study of de-intensified intensity-modulated radiotherapy and concurrent carboplatin/5-fluorouracil in lateralized p16-associated oropharyngeal carcinoma. Head Neck 2020;42(12):3479-3489.' + sp(PL('Phase II study of de-intensified intensity-modulated radiotherapy and concurrent carboplatin/5-fluorouracil in lateralized p16-associated oropharyngeal carcinoma', 'Bahig', 2020, pmid=32866313, doi='10.1002/hed.26401'))),
], read=[ab(33358282, "PubMed (Iyizoba-Ebozue)"), ab(25143048, "PubMed (Spencer)"), ab(30732961, "PubMed (level IB)"), ab(32866313, "PubMed (Bahig)")], tags=[RETRO, ABS])

SPECT = E("SPECT-CT guided elective nodal RT", "lateralised or cN0 tumours; elective RT only where lymph drains", [
    "Netherlands Cancer Institute (NCT02572661), prospective, 50 patients with lateralised T1-3 N0-2b tumours (oropharynx, oral cavity, larynx, hypopharynx): one contralateral failure at a median of 33 months (2%, 95% CI 0-6). Against a matched bilateral group: grade 2 or worse dysphagia 54% vs 82%, tube feeding 10% vs 50%, late xerostomia 9% vs 54% (all p&lt;0.001). " + ('de Veij Mestdagh PD, Walraven I, Vogel WV, et al. SPECT/CT-guided elective nodal irradiation for head and neck cancer is oncologically safe and less toxic: A potentially practice-changing approach. Radiother Oncol 2020;147:56-63.' + sp(PL('SPECT/CT-guided elective nodal irradiation for head and neck cancer is oncologically safe and less toxic: A potentially practice-changing approach', 'de Veij Mestdagh', 2020, pmid=32240908, doi='10.1016/j.radonc.2020.03.012'))),
    "Longton, phase I-II, 44 cN0 patients: volume limited to levels with the hottest sentinel nodes; one regional relapse in a non-irradiated area at a median of 46 months. " + ('Longton E, Lawson G, Bihin B, et al. Individualized Prophylactic Neck Irradiation in Patients with cN0 Head and Neck Cancer Based on Sentinel Lymph Node(s) Identification: Definitive Results of a Prospective Phase 1-2 Study. Int J Radiat Oncol Biol Phys 2020;107(4):652-661.' + sp(PL('Individualized Prophylactic Neck Irradiation in Patients with cN0 Head and Neck Cancer Based on Sentinel Lymph Node(s) Identification: Definitive Results of a Prospective Phase 1-2 Study', 'Longton', 2020, pmid=32294522, doi='10.1016/j.ijrobp.2020.03.021'))),
    ("Randomised trials without results:", [
        "SELECT (Canadian Cancer Trials Group; NCT05451004), phase III, SPECT-CT guided vs bilateral neck RT in lateralised oropharyngeal cancer, endpoint DFS, 510 planned, recruiting.",
        "PRIMO (Netherlands), sentinel node biopsy guided vs bilateral elective neck RT in cN0 oropharynx, larynx and hypopharynx, 242 planned. " + ('van den Bosch S, Takes RP, de Ridder M, et al. Personalized neck irradiation guided by sentinel lymph node biopsy in patients with squamous cell carcinoma of the oropharynx, larynx or hypopharynx with a clinically negative neck: (Chemo)radiotherapy to the PRIMary tumor only. Protocol of the PRIMO study. Clin Transl Radiat Oncol 2024;44:100696.' + sp(PL('Personalized neck irradiation guided by sentinel lymph node biopsy in patients with squamous cell carcinoma of the oropharynx, larynx or hypopharynx with a clinically negative neck: (Chemo)radiotherapy to the PRIMary tumor only. Protocol of the PRIMO study', 'van den Bosch', 2024, pmid=37965060, doi='10.1016/j.ctro.2023.100696'))),
    ]),
], read=[ab(32240908, "PubMed (NKI)"), ab(32294522, "PubMed (Longton)"), nct("NCT05451004"), ab(37965060, "PubMed (PRIMO protocol)")], tags=["Prospective, non-randomised", ABS])

PETNECK = E("PET-NECK (UK; ISRCTN13735240), relevance to the oropharynx", "PET-CT surveillance vs planned neck dissection after chemoradiotherapy, N2-3", [
    "Randomised phase III, 564 patients, 84% oropharynx, 75% p16 positive. 2-year OS 84.9% (surveillance) vs 81.5%, non-inferior; 54 vs 221 neck dissections. The result did not differ by p16 status.",
    ('Mehanna H, Wong WL, McConkey CC, et al. PET-CT Surveillance versus Neck Dissection in Advanced Head and Neck Cancer. N Engl J Med 2016;374(15):1444-54.' + sp(PL('PET-CT Surveillance versus Neck Dissection in Advanced Head and Neck Cancer', 'Mehanna', 2016, pmid=27007578, doi='10.1056/NEJMoa1514493'))),
    "The full entry is on the general page: see " + hn("General", "head and neck, general") + ".",
], read=[ab(27007578)], tags=[ABS])

# ============================================================== contralateral neck

UNI_META = E("Unilateral neck RT in tonsil cancer: meta-analysis (Razavian)", "contralateral neck failure after ipsilateral RT", [
    "17 studies (16 retrospective, 1 prospective), 1487 patients, publications 1980-2021, staging AJCC 7.",
    ("Razavian NB, D'Agostino RB, Steber CR, et al. Association of Unilateral Radiotherapy With Contralateral Lymph Node Failure Among Patients With Squamous Cell Carcinoma of the Tonsil: A Systematic Review and Meta-analysis. JAMA Netw Open 2023;6(2):e2255209." + sp(PL('Association of Unilateral Radiotherapy With Contralateral Lymph Node Failure Among Patients With Squamous Cell Carcinoma of the Tonsil: A Systematic Review and Meta-analysis', 'Razavian', 2023, pmid=36753275, doi='10.1001/jamanetworkopen.2022.55209'))),
    ("Contralateral neck failure:", [
        "Overall 1.9% (95% CI 1.2-2.6).",
        "T1 1.3%, T2 3.0%, T3 11.3%, T4 16.0%; T3-4 vs T1-2 11.5% vs 1.8%, p&lt;0.001.",
        "N0 1.2%, N1 4.8%, N2a 3.1%, N2b 3.1%, N3 0; N2b-3 vs N0-2a 3.0% vs 1.7%, p=0.07.",
        "Ipsilateral vs bilateral RT: log odds ratio 1.29 (0.09-2.48), p=0.04, an absolute difference of about 2%.",
    ]),
    "Grade 3 or worse xerostomia 0.9%, feeding tube 13.3%.",
    "Conclusion: low contralateral failure in small lateralised tumours whatever the N stage; T3-4 tumours have a higher risk. No randomised trial of unilateral vs bilateral neck RT has reported.",
    "An earlier pooled review of 11 studies (1116 patients) found 2.42% (1.6-3.5), with midline involvement as the main risk factor (p=0.001). " + ('Al-Mamgani A, van Werkhoven E, Navran A, et al. Contralateral regional recurrence after elective unilateral neck irradiation in oropharyngeal carcinoma: A literature-based critical review. Cancer Treat Rev 2017;59:102-108.' + sp(PL('Contralateral regional recurrence after elective unilateral neck irradiation in oropharyngeal carcinoma: A literature-based critical review', 'Al-Mamgani', 2017, pmid=28779635, doi='10.1016/j.ctrv.2017.07.004'))),
], read=[pmc("PMC9909500"), ab(28779635, "PubMed (Al-Mamgani)")], tags=[META])

GAU = E("Two-centre matched cohort (Gau)", "unilateral vs bilateral neck RT, lateralised cT1-3 N0-2b, tonsil and other subsites", [
    "Propensity-matched, 346 patients (173 per group) 2008-2019, 46 with non-tonsil tumours (within 1 cm of the lateral border of base of tongue, soft palate or vallecula); median follow-up 5.1 years.",
    ('Gau M, Alfaraj FA, Huang SH, et al. Unilateral vs bilateral neck irradiation: The importance of careful patient selection in tailoring radiation therapy for lateralized palatine-tonsil and non-palatine-tonsil oropharyngeal carcinoma. Radiother Oncol 2025;210:111049.' + sp(PL('Unilateral vs bilateral neck irradiation: The importance of careful patient selection in tailoring radiation therapy for lateralized palatine-tonsil and non-palatine-tonsil oropharyngeal carcinoma', 'Gau', 2025, pmid=40692081, doi='10.1016/j.radonc.2025.111049'))),
    "5-year contralateral-only nodal failure 1% (95% CI 0-3) vs 0%; regional failure 4% vs 4%; OS 85% vs 83% (all p&gt;0.05).",
    "Princess Margaret update by HPV status (T1-2 N0-2b tonsil, 96 ipsilateral RT): 5-year contralateral failure 2% (HPV positive) and 3% (HPV negative). " + ('Huang SH, Waldron J, Bratman SV, et al. Re-evaluation of Ipsilateral Radiation for T1-T2N0-N2b Tonsil Carcinoma at the Princess Margaret Hospital in the Human Papillomavirus Era, 25 Years Later. Int J Radiat Oncol Biol Phys 2017;98(1):159-169.' + sp(PL('Re-evaluation of Ipsilateral Radiation for T1-T2N0-N2b Tonsil Carcinoma at the Princess Margaret Hospital in the Human Papillomavirus Era, 25 Years Later', 'Huang', 2017, pmid=28258895, doi='10.1016/j.ijrobp.2017.01.018'))),
    "Conclusion: careful selection gives good results with unilateral RT, whatever the HPV status. A published letter questions the matching (" + a("https://pubmed.ncbi.nlm.nih.gov/41062027/", "PubMed") + ").",
], read=[ab(40692081, "PubMed (2025)"), ab(28258895, "PubMed (2017)")], tags=[RETRO, ABS])

UNI_PROSP = E("Prospective and recent series of unilateral neck RT", "well-lateralised oropharyngeal cancer", [
    "Hu, prospective lateralisation criteria (primary more than 1 cm from the midline, any N), 37 patients, median 32 months: contralateral failure 0%, loco-regional control 96% at 3 years. " + ('Hu KS, Mourad WF, Gamez M, et al. Low rates of contralateral neck failure in unilaterally treated oropharyngeal squamous cell carcinoma with prospectively defined criteria of lateralization. Head Neck 2017;39(8):1647-1654.' + sp(PL('Low rates of contralateral neck failure in unilaterally treated oropharyngeal squamous cell carcinoma with prospectively defined criteria of lateralization', 'Hu', 2017, pmid=28474380, doi='10.1002/hed.24806'))),
    "Update of the Rusthoven series described below, 61 node-positive tonsil patients, median 37.2 months: one contralateral failure, 5-year freedom from contralateral failure 98%. " + ('Dan TD, Raben D, Schneider CJ, et al. Freedom from local and regional failure of contralateral neck with ipsilateral neck radiotherapy for node-positive tonsil cancer: updated results of an institutional clinical management approach. Oral Oncol 2015;51(6):616-21.' + sp(PL('Freedom from local and regional failure of contralateral neck with ipsilateral neck radiotherapy for node-positive tonsil cancer: updated results of an institutional clinical management approach', 'Dan', 2015, pmid=25868716, doi='10.1016/j.oraloncology.2015.03.013'))),
    "MD Anderson, 102 patients, TX-T2 N0-2b: contralateral recurrence in 2 (2%), 5-year freedom from it 96%. " + ('Chronowski GM, Garden AS, Morrison WH, et al. Unilateral radiotherapy for the treatment of tonsil cancer. Int J Radiat Oncol Biol Phys 2012;83(1):204-9.' + sp(PL('Unilateral radiotherapy for the treatment of tonsil cancer', 'Chronowski', 2012, pmid=22019242, doi='10.1016/j.ijrobp.2011.06.1975'))),
    "South-west England 2015-2021, 58 patients, 74% N2b, median 72 months: contralateral neck-only recurrence in 2 (3.4%), none in N2b. " + ('Roberts C, Growcott S, Artingstall J, et al. Contralateral Neck Recurrence Rate Following Definitive Unilateral Radiotherapy for Well-lateralised Oropharyngeal Squamous Cell Carcinoma. Clin Oncol (R Coll Radiol) 2026;60:104354.' + sp(PL('Contralateral Neck Recurrence Rate Following Definitive Unilateral Radiotherapy for Well-lateralised Oropharyngeal Squamous Cell Carcinoma', 'Roberts', 2026, pmid=42962357, doi='10.1016/j.clon.2026.104354'))),
    "Proton Collaborative Group, 41 patients with ipsilateral proton therapy (15 for recurrence), mean follow-up 14.7 months: one contralateral failure (2.4%). " + ('Mumaw DA, Hazy AJ, Vayntraub A, et al. Low contralateral failure rate with unilateral proton beam radiotherapy for oropharyngeal squamous cell carcinoma: A multi-institutional prospective study from the proton collaborative group. Radiother Oncol 2024;190:109977.' + sp(PL('Low contralateral failure rate with unilateral proton beam radiotherapy for oropharyngeal squamous cell carcinoma: A multi-institutional prospective study from the proton collaborative group', 'Mumaw', 2024, pmid=37922991, doi='10.1016/j.radonc.2023.109977'))),
], read=[ab(28474380, "PubMed (Hu)"), ab(25868716, "PubMed (2015 update)"), ab(22019242, "PubMed (MD Anderson)"), ab(42962357, "PubMed (England)"), ab(37922991, "PubMed (protons)")], tags=["Prospective and retrospective series", ABS])

DIREKHT = E("DIREKHT", "postoperative RT without the contralateral neck", [
    "Prospective multicentre phase II, 140 patients after surgery (89 oropharynx, 51 oral cavity), pT1-3 pN0-2b (TNM 7), up to three ipsilateral nodes.",
    ('Frei C, Balermpas P, von der Grün J, et al. De-intensification of postoperative radiotherapy in HNSCC by omitting contralateral elective neck irradiation - final results of the prospective, multicentric DIREKHT trial. Oral Oncol 2026;185:108289.' + sp(PL('De-intensification of postoperative radiotherapy in HNSCC by omitting contralateral elective neck irradiation - final results of the prospective, multicentric DIREKHT trial', 'Frei', 2026, pmid=43227617, doi='10.1016/j.oraloncology.2026.108289'))),
    "Median follow-up 62.5 months. 5-year loco-regional recurrence 6.0% (95% CI 1.9-9.9), in non-irradiated or dose-reduced regions 3.0% (0.1-5.8); DFS 84.1%, OS 88.4%. Late grade 2 dysphagia 15.2%, no grade 3.",
    "Conclusion: leaving out the contralateral neck was safe in this predefined group.",
], read=[ab(43227617)], tags=[SA2, ABS])

# ============================================================== protons

MDACC = E("MD Anderson-led phase III trial (USA; NCT01893307)", "IMPT vs IMRT with concurrent systemic therapy, stage III-IV oropharyngeal cancer", [
    "Randomised, non-inferiority, 21 centres, Oct 2013 - May 2022, 440 patients (221 IMPT, 219 IMRT). 70 Gy in 33 fractions with bilateral neck RT. Primary endpoint: PFS, margin 9 percentage points at 3 years. Accrual stopped at a planned interim analysis; the final report is due after 144 events.",
    ('Frank SJ, Busse PM, Lee JJ, et al. Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial. Lancet 2026;407(10524):174-184.' + sp(PL('Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial', 'Frank', 2026, pmid=41391462, doi='10.1016/S0140-6736(25)01962-2'))),
    "101 patients (23%) crossed over before treatment, mostly because insurance refused or approved protons; 160 and 136 were treated as assigned. Not blinded.",
    ("Outcomes, median follow-up 3.2 years (IMPT vs IMRT):", [
        "PFS at 3 years 82.5% vs 83.0%, at 5 years 81.3% vs 76.2%; HR 0.88 (95% CI 0.57-1.35), non-inferior (p=0.005).",
        "OS at 5 years 90.9% vs 81.0%, HR 0.58 (0.34-0.99), p=0.045 (secondary endpoint). In patients treated as assigned HR 0.55 (0.30-1.03), p=0.057.",
        "Local, regional and distant failure did not differ (5-year distant 9.1% vs 8.9%).",
    ]),
    "Toxicity (IMPT vs IMRT, as treated): grade 3-4 lymphopenia 76% vs 89%; grade 3 dysphagia 34% vs 49% in the results section and table (the abstract prints 31%); xerostomia 33% vs 45%; dermatitis 24% vs 18%; gastrostomy 60 days after the start of RT 26.8% vs 40.2%, p=0.018. At 1 year 0 vs 4 patients still had a tube.",
    "Conclusion of the authors: IMPT is non-inferior for PFS, with better OS and less severe toxicity, and is a new standard option. The OS gain came without better disease control; TORPEdO did not reproduce it.",
], read=[pmc("PMC12812248")])

TORPEDO = E("TORPEdO (UK; ISRCTN16424014)", "IMPT vs IMRT with cisplatin, locally advanced oropharyngeal cancer", [
    "Randomised phase III (2:1), 20 hospitals, Feb 2020 - June 2023, 205 patients (136 IMPT, 69 IMRT); 70 Gy in 33 fractions with two cycles of cisplatin 100 mg/m2; 48% T3-4, 22% bilateral nodes, 96% p16 positive. Co-primary endpoints at 12 months: gastrostomy dependence or weight loss of 20% or more, and the UW-QoL physical composite score.",
    ('Thomson DJ, Price JM, Tyler M, et al. Proton beam therapy for oropharyngeal cancer (TORPEdO): a phase 3, randomised controlled trial. Lancet 2026;407(10535):1259-1275.' + sp(PL('Proton beam therapy for oropharyngeal cancer (TORPEdO): a phase 3, randomised controlled trial', 'Thomson', 2026, pmid=41875914, doi='10.1016/S0140-6736(26)00314-4'))),
    ("Outcomes (IMPT vs IMRT):", [
        "Gastrostomy dependence 2% vs 2%; severe weight loss 18% (97.5% CI 11-28) vs 6% (1-17); combined OR 2.80 (97.5% CI 0.75-10.4), p=0.079.",
        "UW-QoL physical score 78.3 vs 77.1, difference 1.3 (97.5% CI -3.7 to 6.2), p=0.56.",
        "2-year freedom from loco-regional recurrence 94% vs 97%, HR 2.6 (95% CI 0.5-12.4), p=0.24; OS 95% vs 95%, HR 1.6 (0.4-5.9), p=0.47; median follow-up 28.3 months.",
    ]),
    "Acute grade 3 toxicity (secondary source): 50% vs 72%, p=0.0035; mucositis 37% vs 54%, dysphagia 12% vs 24%. Late grade 3: 25% vs 14%, p=0.081. No treatment-related death.",
    "Conclusion: similar late quality of life, gastrostomy dependence, control and survival; where protons are not in routine use, IMRT remains the standard of care.",
], read=[ab(41875914), ("OncLive, April 2026", "https://www.onclive.com/view/impt-and-imrt-yield-similar-qol-and-disease-control-in-oropharyngeal-cancer")], tags=[ABS])

PROT_POOL = E("Pooled analyses of protons vs IMRT in the oropharynx", "two phase III trials and one matched cohort; earlier non-randomised data", [
    ("ESMO Open 2026 (both phase III trials and a 2016 matched cohort), IMPT vs IMRT:", [
        "OS HR 0.79 (95% CI 0.32-1.98), PFS HR 0.90 (0.61-1.33), loco-regional recurrence HR 1.37 (0.56-3.36).",
        "Acute grade 3 dysphagia 24% vs 40.9%, RR 0.65 (0.51-0.84); grade 3 dry mouth 19.9% vs 32.5%, RR 0.72 (0.54-0.95).",
        "12-month gastrostomy dependence RR 0.32 (0.08-1.28).",
        ('You J, You J, Xu B, et al. Comparison of intensity-modulated proton therapy (IMPT) and intensity-modulated radiotherapy (IMRT) for oropharyngeal cancer: efficacy and toxicity differ by outcome measure. ESMO Open 2026;11(11):108602.' + sp(PL('Comparison of intensity-modulated proton therapy (IMPT) and intensity-modulated radiotherapy (IMRT) for oropharyngeal cancer: efficacy and toxicity differ by outcome measure', 'You', 2026, pmid=42901049, doi='10.1016/j.esmoop.2026.108602'))),
    ]),
    ("Earlier meta-analysis, 18 studies (16 retrospective), 956 patients:", [
        "Acute feeding tube 21% (protons) vs 31% (IMRT), p=0.0012; long-term feeding tube 1.4% vs 2.7%, p=0.24.",
        ('Razavian NB, Shenker RF, Smith S, et al. Toxicity and Oncologic Outcomes of Proton Radiotherapy for Oropharyngeal Cancer: A Systematic Review and Meta-Analysis. Cureus 2025;17(2):e78849.' + sp(PL('Toxicity and Oncologic Outcomes of Proton Radiotherapy for Oropharyngeal Cancer: A Systematic Review and Meta-Analysis', 'Razavian', 2025, pmid=40084320, doi='10.7759/cureus.78849'))),
    ]),
    "Conclusion: the consistent gain is less acute toxicity; neither trial proves better efficacy. The German society DEGRO published a statement on the conflicting trials in 2026 (text not read).",
], read=[pmc("PMC13717858"), ab(40084320, "PubMed (Razavian)"), ab(42706355, "PubMed (DEGRO, no abstract)")], tags=[META])

PROT_ORN = E("Osteoradionecrosis and toxicity after protons: cohort studies", "protons vs IMRT, non-randomised", [
    "Large single-centre cohort (USA), 1564 patients 2013-2023 (175 with protons): 3-year osteoradionecrosis 6.36% vs 2.69%, HR 2.62 (95% CI 1.39-4.93); after definitive RT 7.47% vs 2.38%, HR 3.62 (1.85-7.09). Grade 3 or worse was rare (0.67%) and similar. Uniform scanning was included. " + ('Yang F, Dee EC, Singh A, et al. Osteoradionecrosis After Intensity-Modulated Radiation Therapy or Proton Therapy in Oropharyngeal Carcinoma. JAMA Otolaryngol Head Neck Surg 2026;152(2):135-143.' + sp(PL('Osteoradionecrosis After Intensity-Modulated Radiation Therapy or Proton Therapy in Oropharyngeal Carcinoma', 'Yang', 2026, pmid=41296362, doi='10.1001/jamaoto.2025.4179'))),
    "Single-centre cohort (USA), 292 patients 2018-2021 (58 IMPT): less acute pain, dysgeusia, nausea and weight loss with IMPT; 3-year OS 97% vs 91% (p=0.18), PFS 82% vs 85% (p=0.62); no difference in chronic grade 3 toxicity. " + ('Youssef I, Yoon J, Mohamed N, et al. Toxicity Profiles and Survival Outcomes Among Patients With Nonmetastatic Oropharyngeal Carcinoma Treated With Intensity-Modulated Proton Therapy vs Intensity-Modulated Radiation Therapy. JAMA Netw Open 2022;5(11):e2241538.' + sp(PL('Toxicity Profiles and Survival Outcomes Among Patients With Nonmetastatic Oropharyngeal Carcinoma Treated With Intensity-Modulated Proton Therapy vs Intensity-Modulated Radiation Therapy', 'Youssef', 2022, pmid=36367724, doi='10.1001/jamanetworkopen.2022.41538'))),
    "Conclusion: exploratory data that ask for attention to mandible dose in proton planning.",
], read=[ab(41296362, "PubMed (osteoradionecrosis)"), ab(36367724, "PubMed (Youssef)")], tags=[RETRO, ABS])

PROT_UNI = E("Protons for unilateral postoperative RT (USA; NCT02923570)", "protons vs IMRT, resected lateralised head and neck cancer, several sites", [
    "Randomised phase II, 98 analysable patients (54 vs 44), 60 Gy in 30 fractions: acute grade 2 or worse mucositis 7.4% vs 22.7%, p=0.03; dysgeusia 9.3% vs 31.8%, p=0.005; tumour control and survival not different.",
    ('Dee EC, Kalman NS, Ma DJ, et al. A phase II randomized study of proton therapy vs intensity-modulated radiation therapy in patients with unilateral head and neck cancer. J Natl Cancer Inst 2026 (online first).' + sp(PL('A phase II randomized study of proton therapy vs intensity-modulated radiation therapy in patients with unilateral head and neck cancer', 'Dee', 2026, pmid=42690689, doi='10.1093/jnci/djag257'))),
    "Not specific to the oropharynx; see " + hn("Protons", "head and neck, protons") + ".",
], read=[ab(42690689)], tags=[RP2, ABS])

DAH35 = E("DAHANCA 35 (Denmark; NCT04607694)", "protons vs photons, head and neck cancer, patients selected by predicted benefit", [
    "Randomised trial, 600 planned; primary endpoints dysphagia (grade 2 or worse) and xerostomia (grade 4) as listed in the registry. The registry status is unknown and no results were found up to December 2026.",
    "Feasibility study, matched analysis of acute toxicity: " + ('Nowicka-Matus K, Friborg J, Hansen CR, et al. Acute toxicities in proton therapy for head and neck cancer - A matched analysis of the DAHANCA 35 feasibility study. Clin Transl Radiat Oncol 2024;48:100835.' + sp(PL('Acute toxicities in proton therapy for head and neck cancer - A matched analysis of the DAHANCA 35 feasibility study', 'Nowicka-Matus', 2024, pmid=39189000, doi='10.1016/j.ctro.2024.100835'))),
], read=[nct("NCT04607694"), ab(39189000, "PubMed (feasibility study)"), ab(37871751, "PubMed (design)")], tags=["No results yet"])

# ============================================================== neoadjuvant

IMMUNEBOOST = E("IMMUNEBOOST-HPV (France; NCT03838263)", "two doses of nivolumab before chemoradiotherapy, high-risk HPV-positive cancer", [
    "Randomised phase II (1:2), 61 analysed (20 control, 41 nivolumab) July 2019 - Sept 2021; T4, N2-3 or more than 10 pack-years. RT 70 Gy with cisplatin in both arms. Primary endpoint: full treatment in due time (feasible if 2 patients or fewer failed).",
    ('Mirghani H, Aupérin A, Even C, et al. Induction Nivolumab Before Chemoradiation in High-Risk Human Papillomavirus-Driven Oropharynx Cancers: IMMUNEBOOST-HPV, a Multicenter Randomized Phase II Trial. J Clin Oncol 2026;44(9):787-800.' + sp(PL('Induction Nivolumab Before Chemoradiation in High-Risk Human Papillomavirus-Driven Oropharynx Cancers: IMMUNEBOOST-HPV, a Multicenter Randomized Phase II Trial', 'Mirghani', 2026, pmid=41570275, doi='10.1200/JCO-25-00835'))),
    "Median follow-up 37.5 months. Endpoint not met: 4 of 41 had less than 200 mg/m2 of cisplatin. Grade 4-5 acute events in 7 patients, all in the nivolumab arm.",
    "2-year relapse 7.3% (95% CI 1.9-18.0) with nivolumab vs 15.0% (3.6-34.0), exploratory.",
    "Conclusion: induction nivolumab did not reach the feasibility threshold; the lower relapse rate needs confirmation.",
], read=[ab(41570275)], tags=[RP2, ABS])

NECTORS = E("NECTORS (Sadeghi)", "docetaxel and cisplatin x3, then TORS and neck dissection without planned RT, vs chemoradiotherapy", [
    "Prospectively treated NECTORS patients (110) against a historical chemoradiotherapy cohort (232), stage III-IVA (AJCC 7) HPV positive, 2010-2021; 104 and 105 after matching for T and N. Not randomised.",
    ('Sadeghi N, Subramaniam T, Richardson K, et al. Neoadjuvant Chemotherapy and Transoral Robotic Surgery for Human Papillomavirus-Related Oropharyngeal Cancer. JAMA Otolaryngol Head Neck Surg 2025;151(2):128-134.' + sp(PL('Neoadjuvant Chemotherapy and Transoral Robotic Surgery for Human Papillomavirus-Related Oropharyngeal Cancer', 'Sadeghi', 2025, pmid=39636629, doi='10.1001/jamaoto.2024.3303'))),
    "Median follow-up 5.1 (NECTORS) and 5.8 years. Distant-only metastasis 0 vs 12.1%; adjusted HR for distant recurrence with chemoradiotherapy 9.98 (95% CI 1.29-77.29), for any failure 3.21 (1.18-8.72).",
    "Quality of life (67 patients, none had adjuvant RT): global score at 24 months better than at baseline, +9.49 (2.45-16.53). " + ('Silver JA, Bouganim N, Richardson K, et al. Quality of Life After Neoadjuvant Chemotherapy and Transoral Robotic Surgery for Oropharynx Cancer. JAMA Otolaryngol Head Neck Surg 2024;150(1):65-74.' + sp(PL('Quality of Life After Neoadjuvant Chemotherapy and Transoral Robotic Surgery for Oropharynx Cancer', 'Silver', 2024, pmid=38060238, doi='10.1001/jamaoto.2023.3781'))),
    "Conclusion: fewer distant metastases than in historical controls; the authors call for randomised trials.",
], read=[ab(39636629, "PubMed (outcome)"), ab(38060238, "PubMed (quality of life)")], tags=["Prospective cohort vs historical control", ABS])

NAC_S = E("Neoadjuvant chemotherapy and transoral surgery: other studies", "resectable HPV-positive cancer, RT kept for risk factors", [
    "Japan, multicentre phase II (jRCT1041220029), docetaxel, cisplatin and 5-FU x3, 32 eligible patients: pathological complete response 65.6%, which did not meet the primary endpoint; 91% had no postoperative (chemo)radiotherapy. " + ('Yokota T, Tsuzuki T, Onitsuka T, et al. Neoadjuvant triplet chemotherapy enables radiotherapy avoidance in human papillomavirus-associated oropharyngeal cancer: a multicentre Phase II trial. Br J Cancer 2026;135(11):1800-1807.' + sp(PL('Neoadjuvant triplet chemotherapy enables radiotherapy avoidance in human papillomavirus-associated oropharyngeal cancer: a multicentre Phase II trial', 'Yokota', 2026, pmid=42701122, doi='10.1038/s41416-026-03610-y'))),
    "USA, retrospective, 76 patients, cisplatin and docetaxel: complete response 49%, 89% without adjuvant treatment; 2-year recurrence-free survival 75.4%, OS 93.7%. " + ('Pershad AR, Ferraro T, Shaver TB, et al. Pathologic responses and clinical outcomes with neoadjuvant doublet chemotherapy for newly diagnosed, surgically-resectable p16-positive oropharyngeal cancer. Oral Oncol 2025;161:107139.' + sp(PL('Pathologic responses and clinical outcomes with neoadjuvant doublet chemotherapy for newly diagnosed, surgically-resectable p16-positive oropharyngeal cancer', 'Pershad', 2025, pmid=39787983, doi='10.1016/j.oraloncology.2024.107139'))),
    "Conclusion: most patients avoid RT, but the evidence is small and non-randomised, and recurrence-free survival in the US series was lower than in trials of standard treatment (our comparison).",
], read=[ab(42701122, "PubMed (Japan)"), ab(39787983, "PubMed (USA)")], tags=[SA2, RETRO, ABS])

OPTIMA2 = E("OPTIMA II (USA; NCT03107182)", "nivolumab, nab-paclitaxel and carboplatin, then response-adapted treatment", [
    "Single-centre phase II, 73 eligible patients 2017-2020, locally advanced HPV positive. Then RT alone or TORS (28), 45-50 Gy chemoradiotherapy (34) or 70-75 Gy chemoradiotherapy (10) by risk and response. Primary endpoint: shrinkage of 50% or more.",
    ('Rosenberg AJ, Agrawal N, Juloori A, et al. Neoadjuvant Nivolumab Plus Chemotherapy Followed By Response-Adaptive Therapy for HPV+ Oropharyngeal Cancer: OPTIMA II Phase 2 Open-Label Nonrandomized Controlled Trial. JAMA Oncol 2024;10(7):923-931.' + sp(PL('Neoadjuvant Nivolumab Plus Chemotherapy Followed By Response-Adaptive Therapy for HPV+ Oropharyngeal Cancer: OPTIMA II Phase 2 Open-Label Nonrandomized Controlled Trial', 'Rosenberg', 2024, pmid=38842838, doi='10.1001/jamaoncol.2024.1530'))),
    "Deep response 70.8%. 2-year PFS 90.0% (95% CI 80-95), OS 91.4% (82-96); PFS 96.4% with single-modality treatment and 88.0% after 45-50 Gy.",
    "In a later biomarker trial of the same group, with neoadjuvant chemotherapy (46 patients, 30 months of follow-up) a fall in HPV DNA of 95% or more after one cycle predicted deep response (p=0.04); detectable HPV DNA 3 months or more after treatment was linked to worse PFS and OS. " + ('Rosenberg AJ, Izumchenko E, Juloori A, et al. Early Dynamics of Circulating Tumor HPV-DNA with Neoadjuvant Chemotherapy and Response-Adapted De-escalation in Human Papillomavirus-Associated Oropharyngeal Cancer. Clin Cancer Res 2025;31(15):3150-3159.' + sp(PL('Early Dynamics of Circulating Tumor HPV-DNA with Neoadjuvant Chemotherapy and Response-Adapted De-escalation in Human Papillomavirus-Associated Oropharyngeal Cancer', 'Rosenberg', 2025, pmid=40423530, doi='10.1158/1078-0432.CCR-25-0152'))),
    "Conclusion: feasible, with good functional results; not randomised.",
], read=[ab(38842838, "PubMed (OPTIMA II)"), ab(40423530, "PubMed (HPV DNA)")], tags=[SA2, ABS])

NEOIO = E("Neoadjuvant immunotherapy before surgery", "resectable oropharyngeal cancer", [
    "Sintilimab, cisplatin and nab-paclitaxel x2, then transoral surgery (China; ChiCTR2200058650), phase II, 27 patients cT2-4 HPV positive: major pathological response in 24 of 25 operated (96%), complete 68%; 2-year DFS and OS 96.0%; one grade 3 event. " + ('Yan S, Zhang X, Li F, et al. Neoadjuvant sintilimab and chemotherapy followed by transoral surgery for HPV-positive resectable oropharyngeal cancer: a single-arm, two-centre, phase 2 trial. EClinicalMedicine 2025;86:103393.' + sp(PL('Neoadjuvant sintilimab and chemotherapy followed by transoral surgery for HPV-positive resectable oropharyngeal cancer: a single-arm, two-centre, phase 2 trial', 'Yan', 2025, pmid=40777862, doi='10.1016/j.eclinm.2025.103393'))),
    "CIAO (MD Anderson, USA), randomised, 28 patients (24 p16 positive): durvalumab with vs without tremelimumab for two cycles; no difference in the change of CD8 cell density (p=0.97), response 43% in each arm, major pathological response 29% overall. " + ('Ferrarotto R, Bell D, Rubin ML, et al. Impact of Neoadjuvant Durvalumab with or without Tremelimumab on CD8+ Tumor Lymphocyte Density, Safety, and Efficacy in Patients with Oropharynx Cancer: CIAO Trial Results. Clin Cancer Res 2020;26(13):3211-3219.' + sp(PL('Impact of Neoadjuvant Durvalumab with or without Tremelimumab on CD8+ Tumor Lymphocyte Density, Safety, and Efficacy in Patients with Oropharynx Cancer: CIAO Trial Results', 'Ferrarotto', 2020, pmid=32269052, doi='10.1158/1078-0432.CCR-19-3977'))),
    "Perioperative pembrolizumab (KEYNOTE-689) and other trials across head and neck sites: see " + hn("Neoadjuvant_Chemo", "neoadjuvant treatment") + ".",
    "No randomised trial has compared neoadjuvant immunotherapy with standard treatment in oropharyngeal cancer alone.",
], read=[ab(40777862, "PubMed (sintilimab)"), ab(32269052, "PubMed (CIAO)")], tags=[SA2, ABS])

VACCT = E("Therapeutic HPV16 vaccine: peltopepimut-S (international; NCT03669718)", "with cemiplimab vs cemiplimab and placebo, recurrent or metastatic HPV16-positive oropharyngeal cancer", [
    "Randomised phase II, 198 patients without earlier anti-PD-1 treatment. Primary endpoint: objective response.",
    ('Even C, Harrington KJ, Massarelli E, et al. Randomized clinical efficacy and safety study of peltopepimut-S plus cemiplimab compared to cemiplimab alone in patients with recurrent/metastatic HPV16-positive head and neck cancer. J Immunother Cancer 2025;13(9):e012555.' + sp(PL('Randomized clinical efficacy and safety study of peltopepimut-S plus cemiplimab compared to cemiplimab alone in patients with recurrent/metastatic HPV16-positive head and neck cancer', 'Even', 2025, pmid=40921630, doi='10.1136/jitc-2025-012555'))),
    "Response 25.3% (vaccine) vs 22.9% (placebo), p=0.735; median OS 15.8 vs 26.9 months, that is worse with the vaccine. With PD-L1 CPS 20 or more the response was 51.7% vs 25.8% and OS 34.8 vs 28.8 months (exploratory).",
    "Conclusion: negative trial; the authors see a case for further study only with CPS 20 or more.",
], read=[ab(40921630)], tags=[RP2, ABS])

BOXES = [
    (L, S("after:HPV_infection_as_a_risk_factor", "HPV status: testing, prevention and early detection", [RTOG0129, MEHANNA_DISC, DAHANCA19, VACC, SCREEN])),
    (L, S("after:HPV_infection_as_a_risk_factor", "Circulating tumour HPV DNA", [CT_DIAG, CT_SURV, CT_PROSP, CT_MRD, PATH, REACT, EMORY],
          intro="Assays differ (droplet digital PCR, TTMV-HPV DNA, sequencing). Accuracy is high, but no randomised trial has shown that treatment or follow-up guided by the test improves outcome, and one trial of omitting postoperative RT after negative tests was stopped for recurrences.")),
    (L, S("after:Risk_of_LN_Involvement", "Nodal levels, extranodal extension and matted nodes", [LEVELS, ENE_META, IENE, MATTED])),
    (L, S("after:Early_Stage", "Early stage: sentinel node, postoperative and boost SBRT", [SENTI, STEREO, SBRTB])),
    (L, S("after:Surgery_vs_RT", "Primary RT vs transoral surgery", [ORATOR, ORATOR2, ORATOR_PRO, SVR_META, BESTOF, TONSIL_TOS])),
    (L, S("after:Pre-op_RT_vs._Post-op_RT", "Adjuvant treatment after transoral surgery, HPV positive", [E3311, MC1675, MC1273, PENN, SIRS, PATHOS, ENECHEMO, DEESC_META],
          intro="One phase III trial (MC1675, endpoint toxicity) and one randomised phase II trial (E3311) have reported. The larger PATHOS trial has not.")),
    (L, S("after:Surgery_+_RT_vs._Chemo-RT", "Primary surgery vs chemoradiotherapy, advanced or HPV-negative disease", [SING, SCRT_META])),
    (L, S("after:Interstitial_Brachytherapy", "Brachytherapy", [TMH, BT_SERIES])),
    (L, S("after:Management_of_Neck", "Elective neck: volume and dose", [INFIELD, MSK30, SPARE, SPECT, PETNECK])),
    (L, S("after:Contralateral_Neck", "Unilateral neck radiotherapy", [UNI_META, GAU, UNI_PROSP, DIREKHT],
          intro="No randomised comparison of unilateral and bilateral neck RT has reported; the evidence below is a meta-analysis, prospective single-arm studies and matched cohorts.")),
    (L, S("after:Proton_Therapy", "Protons vs IMRT", [MDACC, TORPEDO, PROT_POOL, PROT_ORN, PROT_UNI, DAH35],
          intro="Two phase III trials were published in 2026 with different messages. Both show less acute grade 3 toxicity with protons; only the US trial, with 23% crossover, reports better overall survival.")),
    (L, S("after:Neoadjuvant_Chemo", "Neoadjuvant and immunotherapy approaches, HPV positive", [IMMUNEBOOST, NECTORS, NAC_S, OPTIMA2, NEOIO, VACCT])),
]

NAMES = {L: ["MD Anderson phase III protons vs IMRT 2026", "TORPEdO 2026", "MC1675 (DART-HPV) 2025", "ORATOR final 2024", "ORATOR2 2025", "E3311 54-month 2025", "PATH and ReACT (HPV DNA) 2026",
             "Tata brachytherapy boost trial 2024", "unilateral neck RT meta-analysis 2023", "DIREKHT 2026", "IMMUNEBOOST-HPV 2026", "p16/HPV discordance 2023"]}

UNREADABLE = [
    "MC1675 (Lancet Oncol 2025) full text and its erratum (Lancet Oncol 2026;27(1):e9): abstract, registry results and congress reports only; it was not possible to see which figure the erratum corrects.",
    "TORPEdO (Lancet 2026) full text: abstract and OncLive/ASCO Post reports only.",
    "ORATOR (2019, 2024), ORATOR2 (2025): abstracts only.",
    "GEC-ESTRO ACROP brachytherapy recommendations 2017: abstract only.",
    "DEGRO statement 2026 on protons in oropharyngeal cancer (PMID 42706355) and the Lancet letters on the US proton trial (PMID 42134353, 42134350): no abstract, not read.",
    "UCLA trial of neoadjuvant SBRT with immunotherapy, high recurrence (Ma TM, IJROBP 2023, PMID 37141981): no abstract, so left out.",
]

NO_RESULTS = [
    "PATHOS (NCT02215265): active, not recruiting, 1269 patients, primary completion Oct 2027 (ClinicalTrials.gov, 26 Dec 2026).",
    "EORTC-1420 Best-Of (NCT02984410): active, not recruiting, 112 patients, primary completion June 2025, no results found.",
    "SELECT (NCT05451004): recruiting, 510 planned. PRIMO (Netherlands): protocol only.",
    "PRESERVE (NCT03997643): 90 patients, volume reduction in resected oral cavity cancer, no results; it is not an oropharynx trial.",
    "DAHANCA 35 (NCT04607694): registry status unknown, 600 planned; a new Danish trial of protons vs photons (NCT07580300) is recruiting.",
    "SIRS 2.0 (NCT05419089), DART 2.0 (NCT05541016): recruiting.",
    "ADEPT (NCT01687413): terminated with 42 patients, results posted on the registry only.",
]

ERRORS = [
    "Head_&_Neck/Oropharynx, Surgery + RT vs. Chemo-RT, Singapore trial: the page says 199 patients, 1996-2000; the paper says 119 (59 vs 60) randomised 19 Aug 1996 - 21 Feb 2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC2361563/",
    "Head_&_Neck/Oropharynx, HPV as a risk factor, RTOG 0129 2010: the page gives 317 of 433 patients, HPV positive 83%, median follow-up 4.4 years under the NEJM paper; the paper says 323 patients, 206 (63.8%) HPV positive, median follow-up 4.8 years; https://pubmed.ncbi.nlm.nih.gov/20530316/",
    "Head_&_Neck/Oropharynx, Base of tongue, Management of neck, MSKCC 1997: the page says 5-year neck control 95% and 10-year 86%; the abstract says 5- and 10-year neck control 96% overall, 86% after RT alone, 100% after RT and neck dissection; https://pubmed.ncbi.nlm.nih.gov/9276364/",
    "Head_&_Neck/Oropharynx, RTOG 73-03: the report is dated 1999 on the page; the paper (PMID 1993628) is from 1991; https://pubmed.ncbi.nlm.nih.gov/1993628/",
    "Head_&_Neck/Oropharynx, De-ESCALaTE: the page heads the report '5 years' and gives 'LR 16% vs 6%'; the paper reports 2-year results, and 16.1% vs 6.0% is any recurrence; https://pubmed.ncbi.nlm.nih.gov/30449623/",
    "Head_&_Neck/Oropharynx, Contralateral neck, Colorado 2009: called retrospective on the page; the abstract says the 20 patients were 'prospectively treated'; https://pubmed.ncbi.nlm.nih.gov/19168295/",
    "Head_&_Neck/Oropharynx, Tonsil, University of Florida 2000: the page says 'radiation therapy alone'; the abstract says 141 of 400 had a planned neck dissection and 18 chemotherapy; https://pubmed.ncbi.nlm.nih.gov/10829041/",
    "Head_&_Neck/Oropharynx, Base of tongue brachytherapy, Mass General 2005: the page says 40 patients with primary or recurrent cancer; the abstract says the 40 had primary, unresected disease (the 122 in the whole series were primary or recurrent); https://pubmed.ncbi.nlm.nih.gov/15726587/",
    "Head_&_Neck/Oropharynx, Contralateral neck, British Columbia 1999 (doubt): the page gives contralateral failure N0 0% and a crude rate of 2.6%; the abstract mentions two contralateral failures in N0 and two in N1 among 178 patients (full text not read); https://pubmed.ncbi.nlm.nih.gov/10435802/",
    "Head_&_Neck/Oropharynx, ORATOR: the page gives the trial dates as 2012-2019; patients were randomised Aug 2012 - June 2017; https://pubmed.ncbi.nlm.nih.gov/31416685/",
]
