"""Cervix chapter, topic F: recurrent and metastatic disease (new NeoRO page), prevention and screening,
treatment of CIN, conservative surgery trials, and the RTOG page (session 25 December 2026).

Every number was read in the PubMed abstract linked in the entry, during the session.
"""
from neoro_lib import S, HTML, a, wiki
from cervix_common import Q, M

RM = "Cervix/Recurrent_and_Metastatic"
OV = "Cervix/Overview"
PRE = "Cervix/Preinvasive"
NB = "Cervix/Early_Stage_Nonbulky"
IA = "Cervix/IA"
RTOG = "Cervix/RTOG_Cervix"
MA = ["Meta-analysis"]
P2 = ["Randomised phase II"]

# ================================================================ first line
KN826 = Q(37910822, "KEYNOTE-826", "platinum-paclitaxel, with or without bevacizumab, +/- pembrolizumab", [
    "Phase III, double-blind, 617 patients with persistent, recurrent or metastatic disease and no prior systemic chemotherapy; pembrolizumab 200 mg every 3 weeks for up to 35 cycles.",
    "First report: PFS 10.4 vs 8.2 months, HR 0.65 (95% CI 0.53-0.79); with PD-L1 CPS of 1 or more HR 0.62 (0.50-0.77).",
    "Final OS by bevacizumab use (all patients): with bevacizumab HR 0.61 (0.47-0.80), without HR 0.67 (0.49-0.91).",
    "Five-year report (median follow-up 59.1 months): OS 26.4 vs 16.8 months, HR 0.64 (0.53-0.78); CPS of 1 or more 28.6 vs 16.5 months, HR 0.62 (0.50-0.76).",
    "Quality of life: time to deterioration HR 0.84 (0.65-1.09).",
], also=(34534429, 42720936, 36878237, 38095881))
BEAT = Q(38048793, "BEATcc (ENGOT-Cx10 / GEICO 68-C / JGOG1084 / GOG-3030)", "bevacizumab and platinum-paclitaxel +/- atezolizumab", [
    "Phase III, open label, 410 patients, metastatic, persistent or recurrent disease, not selected by PD-L1.",
    "PFS 13.7 vs 10.4 months, HR 0.62 (95% CI 0.49-0.78). Interim OS 32.1 vs 22.8 months, HR 0.68 (0.52-0.88).",
    "Grade 3 or worse events 79% vs 75%.",
])
COMP16 = Q(39426385, "COMPASSION-16 (China)", "platinum-based chemotherapy, with or without bevacizumab, +/- cadonilimab (PD-1/CTLA-4 bispecific antibody)", [
    "Phase III, double-blind, 445 women.",
    "PFS 12.7 vs 8.1 months, HR 0.62 (95% CI 0.49-0.80). OS not reached vs 22.8 months, HR 0.64 (0.48-0.86).",
])
GOG240 = Q(28756902, "GOG 240", "chemotherapy +/- bevacizumab; cisplatin-paclitaxel vs topotecan-paclitaxel", [
    "Phase III, 2 x 2 design, 452 patients.",
    "First report: OS 17.0 vs 13.3 months, HR 0.71 (98% CI 0.54-0.95); response 48% vs 36%.",
    "Final report: OS 16.8 vs 13.3 months, HR 0.77 (95% CI 0.62-0.95), P = .007.",
    "Fistula of grade 3 in 6% vs less than 1%, all in patients who had had pelvic RT. Hypertension of grade 2 or worse 25% vs 2%; thromboembolism of grade 3 or worse 8% vs 1%.",
    "Topotecan-paclitaxel was not better than cisplatin-paclitaxel. Quality of life was not significantly worse with bevacizumab.",
], also=(24552320, 25638326))
CHEMO = M("Chemotherapy doublets: phase III trials", "before the checkpoint inhibitor era", [
    ("GOG 204, cisplatin with paclitaxel, vinorelbine, gemcitabine or topotecan", 19720909, "OS vs cisplatin-paclitaxel: vinorelbine HR 1.15 (95% CI 0.79-1.67), gemcitabine 1.32 (0.91-1.92), topotecan 1.26 (0.86-1.82). Response 29.1% (paclitaxel), 25.9%, 22.3% and 23.4%."),
    ("GOG 169, cisplatin +/- paclitaxel, 264 patients", 15284262, "Response 19% (cisplatin) vs 36%; PFS 2.8 vs 4.8 months; OS 8.8 vs 9.7 months, not significant."),
    ("GOG 149, cisplatin-ifosfamide +/- bleomycin, 303 patients", 11919241, "No gain from bleomycin in response, PFS or OS."),
    ("S-1 with cisplatin vs cisplatin, Asia, 375 patients", 30072745, "OS 21.9 vs 19.5 months, HR 0.84 (0.67-1.05); PFS HR 0.62 (0.48-0.80)."),
    ("AGO-Zervix-1, topotecan with paclitaxel or with cisplatin", 38490057, "Closed early with 173 of 312 planned patients: OS 9.6 months with topotecan-paclitaxel vs 12.0 with topotecan-cisplatin, P = .33."),
])
CHEMO_P2 = M("Randomised phase II trials of first-line chemotherapy", "added drugs or schedule", [
    ("JCOG1311, dose-dense vs three-weekly paclitaxel-carboplatin, 122 patients", 36997229, "OS 18.5 (dose-dense) vs 17.7 months, P = .71; stopped for futility."),
    ("MITO CERV-2, carboplatin-paclitaxel +/- cetuximab, 108 patients", 30979589, "OS 17 (cetuximab) vs 17.7 months; PFS 7.6 vs 5.2 months, one-sided P = .20."),
    ("CIRCCa, carboplatin-paclitaxel +/- cediranib, 69 patients", 26474517, "PFS 8.1 (cediranib) vs 6.7 months, HR 0.58 (80% CI 0.40-0.85), with more toxicity."),
    ("Carboplatin-paclitaxel +/- nintedanib, 120 patients", 37167896, "PFS at 1.5 years 15.1% (nintedanib) vs 12.8%, P = .057, which met the trial's endpoint; OS 21.7 vs 16.4 months."),
], tags=P2)

# ================================================================ after platinum
EMPOWER = Q(39798514, "EMPOWER-Cervical 1 (GOG-3016 / ENGOT-cx9)", "cemiplimab vs single-agent chemotherapy after platinum", [
    "Phase III, 608 women (304 per arm), whatever the PD-L1 status.",
    "First report: OS 12.0 vs 8.5 months, HR 0.69 (95% CI 0.56-0.84).",
    "Final report (median follow-up 47.3 months): OS 11.7 vs 8.5 months, HR 0.67 (0.56-0.80).",
], also=(35139273,))
TIVDAK = Q(38959480, "innovaTV 301 (ENGOT-cx12 / GOG-3057)", "tisotumab vedotin vs single-agent chemotherapy, second or third line", [
    "Phase III, 502 patients (253 and 249).",
    "OS 11.5 vs 9.5 months, HR 0.70 (95% CI 0.54-0.89); PFS 4.2 vs 2.9 months.",
    "Response odds ratio 4.0 (2.1-7.6). Grade 3 or worse events 52.0% vs 62.3%.",
])
LATE2 = M("Later-line randomised phase II trials", "", [
    ("Camrelizumab-famitinib vs camrelizumab vs chemotherapy, 194 patients", 40561369, "PFS 8.1 vs 4.1 vs 2.9 months; OS 20.2, 14.9 and 13.9 months."),
    ("Sintilimab +/- IBI310 (anti-CTLA-4), 205 patients", 39827881, "Response 32.3% with both drugs vs 23.5%, P = .17; PFS HR 0.91 and OS HR 1.12, not significant; more toxicity."),
    ("SKYSCRAPER-04, atezolizumab +/- tiragolumab, PD-L1 positive", 38858106, "Response 19.0% with tiragolumab vs 15.6% (not a comparative design)."),
    ("CheckMate 358, nivolumab +/- ipilimumab", 38608691, "Response 26-40% across the four groups."),
], tags=P2)
SYS_MA = M("Systemic therapy: meta-analyses", "", [
    ("Cochrane 2021, antiangiogenic drugs", 33661538, "Bevacizumab with chemotherapy: OS HR 0.77; gastrointestinal perforation or fistula RR 18.00 (95% CI 2.42-133.67)."),
    ("Zhou J 2026, network meta-analysis, 15 trials, 4588 patients", 41822503, "OS vs cisplatin-paclitaxel: best for pembrolizumab with chemotherapy and bevacizumab, HR 0.45 (0.30-0.67)."),
    ("Zhou L 2026, checkpoint inhibitors, five trials, 3302 patients", 41869324, "PFS HR 0.661 (0.599-0.731); OS HR 0.664 (0.590-0.747); no significant benefit with PD-L1 CPS below 1."),
], tags=MA)

# ================================================================ local RT with distant disease
IVB_RT = M("Pelvic RT with systemic therapy in newly diagnosed stage IVB", "no randomised trial was found", [
    ("JROSG22-1 (Japan), 343 patients, retrospective", 42660354, "OS 25.0 vs 18.0 months with vs without definitive pelvic RT, HR 0.58 (95% CI 0.42-0.79)."),
    ("Viveros-Carreno 2023, systematic review, eight studies, 2424 patients", 37192760, "Longer survival with definitive pelvic RT in most studies; all were retrospective, with serious risk of bias."),
], tags=["Not randomised"])
IVB_LINK = HTML("top", "<h4>Radiotherapy for recurrent and metastatic disease: where to look</h4><ul>"
    "<li>Palliative pelvic RT, bleeding, and pelvic RT in stage IVB: " + wiki("Palliation/Pelvic", "Palliation: pelvic") + "</li>"
    "<li>Re-irradiation of central and pelvic recurrence: " + wiki("Reirradiation/Pelvis", "Reirradiation: pelvis") + "</li>"
    "<li>Isolated para-aortic recurrence, SBRT and oligometastases: " + wiki("Cervix/Para-aortic_Recurrence", "Para-aortic recurrence") + "</li>"
    "<li>Guideline recommendations: " + wiki("Cervix/Guidelines", "Cervical cancer guidelines") + "</li></ul>")

from cervix_e_guidelines import B_RM  # noqa: E402

PAGES = [(RM, "Radiation Oncology/Cervix/Recurrent and Metastatic",
    "New NeoRO page: persistent, recurrent and metastatic cervical cancer. KEYNOTE-826, BEATcc, COMPASSION-16, GOG 240, GOG 204, GOG 169, GOG 149, AGO-Zervix-1, EMPOWER-Cervical 1, innovaTV 301, randomised phase II trials, meta-analyses, and pelvic RT in stage IVB",
    ["<p>This page was written for NeoRO; it is not part of the wikibook. It lists the randomised evidence on systemic therapy for persistent, recurrent and metastatic cervical cancer. "
     "Checkpoint inhibitors given with definitive chemoradiation are on the " + wiki("Cervix/Locally_Advanced", "Locally advanced") + " page.</p>",
     IVB_LINK] + B_RM + [
     '<h2 id="First_line">First-line systemic therapy</h2>',
     S("top", "Checkpoint inhibitors and bevacizumab with chemotherapy", [KN826, BEAT, COMP16, GOG240]),
     S("top", "Chemotherapy backbone", [CHEMO, CHEMO_P2]),
     '<h2 id="After_platinum">After platinum</h2>',
     S("top", "Second line and later", [EMPOWER, TIVDAK, LATE2]),
     '<h2 id="Meta-analyses">Meta-analyses</h2>',
     S("top", "Pooled evidence", [SYS_MA]),
     '<h2 id="Stage_IVB_pelvic_RT">Pelvic RT in stage IVB</h2>',
     S("top", "Does treating the pelvis help?", [IVB_RT])])]

# ================================================================ prevention and screening (Overview)
VACC = M("HPV vaccination and invasive cancer", "population data", [
    ("Sweden (Wu 2026), 18 years of follow-up", 41740992, "Invasive cancer vs unvaccinated: vaccinated before 17 years IRR 0.21 (95% CI 0.13-0.32), at 17 or older 0.63 (0.49-0.81); no sign of waning at 13-15 years."),
    ("Sweden (Lei 2020), 1,672,983 women", 32997908, "Cumulative incidence 47 vs 94 per 100,000."),
    ("Scotland (Palmer 2024)", 38247547, "No invasive cancer in women vaccinated at 12 or 13 years, whatever the number of doses."),
    ("England, deaths (Sasieni 2026)", 42309117, "Women aged 20-24 in 2020-2024: no deaths vs 23.1 expected, a fall of 100% (84-100)."),
    ("Cochrane 2025, 225 studies, over 132 million people", 41276264, "Consistent fall in high-grade CIN and cervical cancer after vaccination in early adolescence; no higher risk of the adverse events most often reported on social media."),
])
VACC_RCT = M("HPV vaccines: randomised trials", "", [
    ("Nine-valent vs quadrivalent, final report, 14,215 women", 28886907, "High-grade disease from HPV 31, 33, 45, 52 and 58: efficacy 97.4% (95% CI 85.0-99.9)."),
    ("KEN SHE (Kenya), single dose, 2275 women", 38049621, "Persistent HPV 16/18 infection at 3 years: efficacy 98.8% (91.3-99.8) nonavalent, 97.5% (90.0-99.4) bivalent."),
    ("KEN SHE, 54 months, crossover", 42115165, "Efficacy of a single dose 99.3% (96.2-99.9) for HPV 16/18."),
])
SCREEN = M("Primary HPV testing vs cytology", "randomised trials and Cochrane review", [
    ("HPV FOCAL (Canada), 19,009 women", 29971397, "CIN3+ at 48 months 2.3 vs 5.5 per 1000 after a negative round, RR 0.42 (95% CI 0.25-0.69)."),
    ("Poland (Nowakowski 2026), 33,502 women", 42403920, "CIN2+ found in 0.82% vs 0.42%, OR 1.93 (1.34-2.77); referral to colposcopy 4.2% vs 3.0%."),
    ("Finland (Vahteristo 2024), over 236,000 women, long-term", 38091774, "Cancer incidence rate ratio 1.08 (0.85-1.37), mortality 1.01 (0.61-1.64): similar effect."),
    ("Cochrane 2017", 28796882, "HPV test vs conventional cytology for CIN3+: relative sensitivity 1.46 (1.12-1.91), relative specificity 0.95."),
])
TRIAGE = M("Triage of HPV-positive women", "meta-analyses", [
    ("Colposcopy (Dhollander 2026), 11 studies, 13,311 women", 42376201, "Sensitivity 84.4% (95% CI 79.0-88.6) for CIN2+ and 86.9% (81.7-90.8) for CIN3+."),
    ("p16/Ki-67 vs cytology (Zhou 2026)", 41995269, "CIN2+: sensitivity 85% vs 76%, specificity 63% vs 57%."),
], tags=MA)

# ================================================================ treatment of CIN
ABLATE = M("Thermal ablation, cryotherapy or loop excision", "randomised trials", [
    ("Zambia, screen and treat, 3124 women", 38918630, "Success 74.0% (thermal ablation), 71.1% (cryotherapy), 71.4% (loop excision): thermal ablation not inferior."),
    ("Kenya, women with HIV, 400 women", 31638680, "CIN2+ again within 2 years: 30% after cryotherapy vs 19% after loop excision, RR 1.71 (95% CI 1.12-2.65)."),
])
CIN_COCH = M("Treatment of CIN: reviews of outcome and harm", "meta-analyses", [
    ("Cochrane 2013, surgery for CIN, 29 trials", 24302546, "No surgical technique was clearly superior."),
    ("Preterm birth (Kyrgiou 2016)", 27469988, "Loop excision RR 1.56 (95% CI 1.36-1.79), ablation 1.46 (1.27-1.66); cones of 20 mm or deeper 4.91 (2.06-11.68)."),
    ("Later cancer (Kalliala 2020)", 31959338, "Cervical cancer 39 per 100,000 woman-years after treatment, RR 3.30 (2.57-4.24) vs the general population, for at least 20 years."),
], tags=MA)
VAX_LEEP = M("HPV vaccine around excision: further evidence", "", [
    ("Kechagias 2022, meta-analysis, women treated for CIN", 35922074, "CIN2+ again: RR 0.43 (95% CI 0.30-0.60); certainty very low to moderate."),
    ("South Africa (Firnhaber 2021), women with HIV, 180 women, double-blind", 32975556, "Vaccine before loop excision: HSIL again in 53% vs 45%, RR 1.18 (0.87-1.6). No prevention."),
])

# ================================================================ conservative surgery and nodes
CONSERV = M("Conservative surgery: prospective single-arm trials", "conisation or simple hysterectomy with node assessment", [
    ("GOG-278, IA1 with LVSI to IB1 up to 2 cm, 224 patients", 40056831, "Median follow-up 37 months: three recurrences after conisation (3-year recurrence-free survival 94.8%), none after simple hysterectomy. 16 pregnancies in 31 women who wanted one."),
    ("ConCerv, IA2-IB1, 100 patients", 34493587, "Positive nodes 5%; recurrence at 2 years 3.5% (95% CI 0.9-9.0)."),
], tags=["Single-arm trial"])
SENTIX = Q(40615729, "SENTIX (18 countries), final result", "sentinel node biopsy without pelvic lymphadenectomy", [
    "Single-arm, noninferiority, 731 patients with FIGO 2018 stage IA1 with LVSI to IB2; 594 in the main analysis.",
    "Recurrence at 2 years 6.1% (upper limit 7.9%), not inferior to the 7% reference; DFS 93.3%, OS 97.9%.",
    "Ultrastaging found 43.9% of the node metastases.",
], tags=["Single-arm trial"])

# ================================================================ RTOG page
RTOGT = M("Results of the RTOG / NRG trials listed on this page", "", [
    ("RTOG 0417, phase II, bevacizumab with chemoradiation, 49 patients", 24331655, "3-year OS 81.3%, DFS 68.7%, locoregional failure 23.2%."),
    ("RTOG 0418, phase II, postoperative IMRT, 83 patients (40 cervix)", 23582248, "90% of cervix patients received at least four cycles of cisplatin; higher marrow dose went with more haematological toxicity."),
    ("RTOG 1203 (TIME-C), phase III, postoperative IMRT vs four-field RT, 278 eligible patients", 29989857, "EPIC bowel score fell 18.6 points with IMRT vs 23.6 (P = .048); frequent diarrhoea 33.7% vs 51.9% at the end of RT."),
])
RTOG_LINK = HTML("top", "<p>RTOG 0724 (adjuvant chemotherapy after postoperative chemoradiation) is on " + wiki("Cervix/Early_Stage_Nonbulky", "Early stage non-bulky") + ". Newer NRG trials are on " + wiki("Cervix/Locally_Advanced", "Locally advanced") + ": NRG-GY006 (triapine) and NRG-GY017 (atezolizumab).</p>")

PALBOX = HTML("top", "<p>Systemic therapy for recurrent and metastatic disease is on a new NeoRO page: " + wiki(RM, "Recurrent and metastatic") + ".</p>")

BOXES = [
    (OV, "after:Prevention", "HPV vaccination", "", [VACC, VACC_RCT]),
    (OV, "after:HPV_testing_vs_Pap_smear", "HPV testing: newer trials and reviews", "", [SCREEN, TRIAGE]),
    (PRE, "after:Overview", "Ablation or excision, and what follows", "", [ABLATE, CIN_COCH]),
    (RTOG, "top", "RTOG and NRG results", "", [RTOGT]),
    (RTOG, None, None, "", [RTOG_LINK]),
]
NAMES = {
    OV: ["HPV vaccination and cancer (Sweden, Scotland, England, Cochrane 2025)", "KEN SHE single dose", "HPV FOCAL and other HPV screening trials"],
    PRE: ["Zambia thermal ablation trial", "cryotherapy vs loop excision with HIV", "CIN treatment meta-analyses"],
    RTOG: ["RTOG 0417", "RTOG 0418", "RTOG 1203"],
}
UNREADABLE = []
NO_RESULTS = ["NOTABLE-306 (nimotuzumab with chemoradiation, China): protocol only", "Thermal ablation vs loop excision, Mozambique: no results yet"]
ORIGINAL_ERRORS = []
