"""Adrenocortical page: TNM staging, postoperative and palliative RT, randomised systemic trials, guidelines.
Sources read 25 December 2026; audit notes in /home/claude/work/notes/ne_acc.md. Merged by gen_neuroendocrine.py."""
from neoro_lib import E, S, G, HTML, a, wiki
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Adrenocortical"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
SEC = "Read in a review only"
CAN = "https://www.mdpi.com/2072-6694/18/20/3276"
CANR = ("Cancers review 2026", CAN)
RCP = "https://www.rcpath.org/asset/E1AB6201%2D2171%2D4BA1%2DA057F0B1B8C9008C"
ESE = "https://academic.oup.com/ejendo/article/179/4/G1/6655445"
ESMO = "https://iris.unibs.it/bitstream/11379/534098/2/Adrenocortical%20carcinomas%20and%20malignant%20phaeochromocytomas-ESMO%20EURACAN.pdf"

STAGING = HTML("after:Staging",
    "<h4>Current stage groups</h4>"
    "<p>The T, N and M categories are as in the original table below, but the groups have changed: stage IV now means distant metastasis only, and T4 or node-positive disease without distant metastasis is stage III.</p>"
    '<table class="wikitable"><caption>UICC stage groups (labelled TNM8/UICC in the Royal College of Pathologists appendix, which cites the 2025 9th edition)</caption>'
    "<tr><th>Stage</th><th>Definition</th><th>5-year OS (ranges in a 2026 review, by ENSAT stage)</th></tr>"
    "<tr><td>I</td><td>T1 N0 M0</td><td>65-82%</td></tr>"
    "<tr><td>II</td><td>T2 N0 M0</td><td>58-68%</td></tr>"
    "<tr><td>III</td><td>T1-2 N1 M0, or T3-4 with any N, M0</td><td>35-45%</td></tr>"
    "<tr><td>IV</td><td>Any T, any N, M1</td><td>10-15%</td></tr></table>"
    '<p class="src">Read at: ' + a(RCP, "Royal College of Pathologists staging appendix") + "; " + a(CAN, "Pedraza Sanchez 2026, Cancers") + "</p>")

GL_ESE = G("after:Treatment", "Adrenocortical carcinoma: ESE-ENSAT 2018", [
    ("Adjuvant RT, whom:", "The panel reached no definitive consensus. It suggests against routine RT for stage I-II after R0 resection, and suggests considering RT with mitotane case by case after R1 or Rx resection or in stage III.", "R.7.5: +OOO (very low)"),
    ("Adjuvant RT, how:", "Start as soon as clinically possible after surgery; 50-60 Gy to the former tumour bed in fractions of about 2 Gy.", "R.7.6: +OOO (very low)"),
    ("Advanced disease:", "Local treatments, including RT, are of value.", "R.8.2: +OOO (very low)"),
    ("Palliative RT:", "Recommended for symptom relief in advanced or metastatic disease.", "R.10.3: no grade printed"),
    ("Adjuvant mitotane:", "Suggested when the risk of recurrence is judged high and no macroscopic tumour remains; for at least 2 but not more than 5 years. No suggestion for or against in stage I-II, R0, Ki67 of 10% or less.", "R.7.2, R.7.4: +OOO (very low)"),
], "From: Fassnacht M, et al. Eur J Endocrinol 2018;179(4):G1-G46" + sp("(" + PL("European Society of Endocrinology Clinical Practice Guidelines on the management of adrenocortical carcinoma in adults, in collaboration with the European Network for the Study of Adrenal Tumors", "Fassnacht", 2018, pmid=30299884) + ").") + " Read at " + a(ESE, "Oxford Academic") + ". No later edition turned up in one search on 25 December 2026. It predates ADIUVO, Gharzai 2019 and the later RT series. Summarised in NeoRO's words.")

GL_ESMO = G("after:Treatment", "Adrenocortical carcinoma: ESMO-EURACAN 2020", [
    ("Adjuvant RT:", "Only case by case, added to mitotane, after R1 or RX resection or in stage III. The combination is more toxic.", "[IV, B]"),
    ("Advanced disease:", "Local therapies such as RT, radiofrequency ablation, cryoablation or chemoembolisation are of value; choose individually.", "[V, B]"),
    ("Adjuvant mitotane:", "Recommended at high risk (stage III, R1-RX, or Ki-67 above 10%); discuss individually at low risk. At least 2 years, not beyond 5.", "High risk [IV, B]; low risk and duration [V, B]"),
    ("Metastatic disease:", "Etoposide, doxorubicin, cisplatin and mitotane is the first-line treatment of choice.", "[I, A]"),
], "From: Adrenocortical carcinomas and malignant phaeochromocytomas: ESMO-EURACAN Clinical Practice Guidelines. Ann Oncol 2020" + sp("(" + PL("Adrenocortical carcinomas and malignant phaeochromocytomas: ESMO-EURACAN Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Fassnacht", 2020, pmid=32861807) + ").") + " Read in " + a(ESMO, "the University of Brescia repository") + ". Summarised in NeoRO's words.")

GL_US = G("after:Treatment", "Adrenocortical carcinoma: NCCN 2026 and AAES 2022", [
    ("NCCN, postoperative RT:", "Consider RT to the surgical bed when there are high-risk features for local recurrence.", "Version 1.2026, as reported in a 2026 review; category not given there"),
    ("AAES, surgery:", "Treat at high-volume multidisciplinary centres; en bloc resection with an intact capsule to R0 margins.", "Strong, low-quality evidence"),
    ("AAES, advanced disease:", "Neoadjuvant systemic therapy when R0 resection is not feasible at first.", "Strong, low-quality evidence"),
    ("AAES, systemic disease:", "Resection of the primary tumour may be offered.", "Weak, low-quality evidence"),
], "From: NCCN Neuroendocrine and Adrenal Tumors, not read directly, reported by " + a(CAN, "Pedraza Sanchez 2026") + "; Yip L, et al. JAMA Surg 2022;157(10):870-877" + sp("(" + PL("American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary", "Yip", 2022, pmid=35976622, doi="10.1001/jamasurg.2022.3544") + ",") + " " + a(PMC + "PMC9386598", "PMC") + "). The AAES executive summary has no radiotherapy recommendation. Summarised in NeoRO's words.")

RT_META = S("after:Treatment", "Postoperative radiotherapy: meta-analyses", [
    E("Pfeffer 2025", "RT vs no RT (and systemic therapy), all stages", [
        "86 studies in the review, 62 in the meta-analysis.",
        "Pfeffer A, Beke N, Bako D, et al. J Clin Endocrinol Metab 2025;110(12):3599-3608." + sp(PL("Efficacy and Safety of Radiotherapy and Systemic Treatments in Adrenocortical Carcinoma: Systematic Review and Meta-Analysis", "Pfeffer", 2025, pmid=40796146, doi="10.1210/clinem/dgaf457")),
        ("Radiotherapy, adjusted HR:", [
            "OS: all stages 0.66 (95% CI 0.38-1.15); stage I-III 0.68 (0.50-0.93).",
            "RFS: all stages 0.65 (0.35-1.23); stage I-III 0.71 (0.63-0.81).",
            "Local recurrence-free survival: 0.55 (0.16-1.90), 5 studies.",
        ]),
        "Mitotane: OS HR 0.54 (0.41-0.70), RFS HR 0.60 (0.43-0.84).",
        "RT toxicity could not be pooled; described as mild (nausea, fatigue, skin reactions).",
    ], read=[("PMC full text", PMC + "PMC12623036/")], tags=[META]),
    E("Zhu 2020 (Peking Union Medical College, China)", "surgery with vs without RT", [
        "Six retrospective studies, 238 patients (111 RT, 127 surgery only). Median dose 50 Gy or more in every study, at 1.8-2.0 Gy per fraction.",
        "Zhu J, Zheng Z, Shen J, et al. Radiat Oncol 2020." + sp(PL("Efficacy of adjuvant radiotherapy for treatment of adrenocortical carcinoma: a retrospective study and an updated meta-analysis", "Zhu", 2020, doi="10.1186/s13014-020-01533-3")),
        "Odds ratios in favour of RT: OS 2.41 (95% CI 1.33-4.38), p=0.004; DFS 2.27 (1.23-4.18), p=0.009.",
        "Locoregional recurrence-free survival: OR 6.25 (3.24-12.05) in the sensitivity analysis. The main estimate was 4.08, but its printed CI (1.29-2.14) does not contain it and must be a misprint.",
        "In the centre's own 75 patients (12 given RT), OS did not differ (log-rank p=0.149).",
    ], read=[("PMC full text", PMC + "PMC7245885")], tags=[META]),
], intro="No randomised trial of radiotherapy in adrenocortical carcinoma was found. Everything below is retrospective.")

RT_SER = S("after:Treatment", "Postoperative radiotherapy: matched series and registries", [
    E("Michigan (Gharzai 2019)", "adjuvant RT vs surgery alone, propensity matched", [
        "39 vs 39 patients treated 2003-2017. Median 55 Gy (range 45-60) to the tumour bed and adjacent para-aortic nodes; IMRT in 92.3%. Median follow-up 4.21 years.",
        "Gharzai LA, Green MD, Griffith KA, et al. J Clin Endocrinol Metab 2019;104(9):3743-3750." + sp(PL("Adjuvant Radiation Improves Recurrence-Free Survival and Overall Survival in Adrenocortical Carcinoma", "Gharzai", 2019, pmid=31220287, doi="10.1210/jc.2019-00029")),
        "3-year OS 77.7% vs 48.6%; HR for death without RT 3.59 (95% CI 1.60-8.09), p=0.002.",
        "3-year local RFS 59.5% vs 34.2%; HR without RT 2.67 (1.38-5.19), p=0.0035.",
        "3-year RFS 46.7% vs 18.3%; HR without RT 2.59 (1.40-4.79), p=0.0024.",
        "Toxicity was not formally recorded.",
    ], read=[("PMC full text", PMC + "PMC8926022")], tags=[RETRO]),
    E("Michigan (Sabolch 2015)", "adjuvant RT vs surgery alone, matched", [
        "20 vs 20 patients. Median 55 Gy (range 45-60). Median follow-up 34 months.",
        "Sabolch A, et al. Int J Radiat Oncol Biol Phys 2015;92(2)." + sp(PL("Adjuvant Radiation Therapy Improves Local Control After Surgical Resection in Patients With Localized Adrenocortical Carcinoma", "Sabolch", 2015)),
        "Local recurrence 1 vs 12 patients; HR without RT 12.59 (95% CI 1.62-97.88), p=0.0005.",
        "No significant difference in RFS (HR 1.52, 0.67-3.45) or OS (HR 1.97, 0.57-6.77).",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22458716")], tags=[RETRO, ABS]),
    E("Ruijin Hospital, China (Wu 2024)", "adjuvant RT vs surgery alone, localised disease", [
        "105 patients, 46 given RT; 2015-2021. Median 45 Gy (range 30.0-50.4), IMRT. Median follow-up 36.5 months.",
        "Wu L, et al. Front Endocrinol 2024;14:1308231." + sp(PL("Efficacy and safety of adjuvant radiation therapy in localized adrenocortical carcinoma", "Wu", 2024, pmid=38260140, doi="10.3389/fendo.2023.1308231")),
        "3-year OS 87.9% vs 79.5%; adjusted HR 0.293 (95% CI 0.107-0.798), p=0.016.",
        "Median DFS 34.6 vs 16.5 months (p=0.033), not significant after adjustment (HR 0.666, 0.376-1.180).",
        "Six grade 3 events (five leukopenia, one intestinal).",
    ], read=[("PMC full text", PMC + "PMC10801189")], tags=[RETRO]),
    E("National Cancer Database, USA (Ginsburg 2021 and Greenspun 2025)", "RT vs no RT after resection", [
        "Ginsburg: 259 vs 1,174 patients. OS favoured RT with positive margins (HR 0.47), tumours of 6 cm or more (HR 0.69) and high grade (HR 0.61).",
        "Greenspun, R0 resections only: 51 vs 337 patients. No OS benefit (5-year OS 56% vs 58%, p=0.54).",
    ], read=[CANR], tags=[REG, SEC]),
    E("SEER, USA (Zhan 2025)", "RT vs no RT", [
        "426 patients, 84 given RT.",
        "Zhan K, et al. Medicine 2025." + sp(PL("Adjuvant radiation improves survival outcomes in adrenocortical carcinoma: A population-based study", "Zhan", 2025, doi="10.1097/MD.0000000000041313")),
        "Adjusted HR for death without RT 1.451 (95% CI 1.048-2.009), p=0.025. Selection bias and missing treatment details are acknowledged.",
    ], read=[("PMC full text", PMC + "PMC11771738/")], tags=[REG]),
])

RT_PALL = S("after:Treatment", "Radiotherapy for advanced disease", [
    E("Five European centres (Kimpel, published online 2022)", "conventional RT, SBRT or brachytherapy for advanced disease", [
        "80 patients, 132 lesions treated since 2000: conventional 50-60 Gy (20 lesions), conventional 20-49 Gy (69), SBRT 35-50 Gy (36), brachytherapy 12-25 Gy (7).",
        "Efficacy and safety of radiation therapy in advanced adrenocortical carcinoma. Br J Cancer." + sp(PL("Efficacy and safety of radiation therapy in advanced adrenocortical carcinoma", "Kimpel", 2023, pmid=36482186)),
        "Best response per lesion: complete 6, partial 52, stable 60, progression 14. Median time to progression of the treated lesion 7.6 months (range 1.0-148.6).",
        "Progression of the treated lesion vs conventional 20-49 Gy, adjusted: 50-60 Gy HR 0.10 (95% CI 0.03-0.33), p&lt;0.001; SBRT HR 0.31 (0.12-0.80), p=0.016; brachytherapy HR 0.66 (0.22-1.99), p=0.46.",
        "Toxicity mostly mild to moderate; three grade 3 events.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/36482186/")], tags=[RETRO, ABS]),
])

SYST = S("after:Treatment", "Randomised trials of systemic therapy", [
    E("ADIUVO (NCT00777244)", "adjuvant mitotane for 2 years vs surveillance; stage I-III, R0, Ki67 of 10% or less", [
        "Randomised, open-label, phase III, 2008-2018, 23 centres in seven countries. 91 patients (45 vs 46); stopped early for slow recruitment.",
        "Terzolo M, Fassnacht M, et al. Lancet Diabetes Endocrinol 2023;11(10):720-730." + sp(PL("Adjuvant mitotane versus surveillance in low-grade, localised adrenocortical carcinoma (ADIUVO)", "Terzolo", 2023, pmid=37619579, doi="10.1016/S2213-8587(23)00193-6")),
        "5-year RFS 79% (95% CI 67-94) vs 75% (63-90); HR 0.74 (0.30-1.85).",
        "5-year OS 95% (89-100) vs 86% (74-100), not significantly different; 2 vs 5 deaths.",
        "All 42 patients who took mitotane had side effects and 8 (19%) stopped. No grade 4 events or treatment-related deaths.",
        "Conclusion: mitotane may not be indicated in this low-risk group, though early closure means a benefit cannot be excluded.",
    ], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/37619579/")], tags=["Randomised phase III", ABS]),
    E("FIRM-ACT (NCT00094497)", "etoposide, doxorubicin, cisplatin plus mitotane vs streptozocin plus mitotane; advanced disease", [
        "Randomised, phase III, 304 patients. 185 patients crossed to the other regimen as second line.",
        "N Engl J Med 2012." + sp(PL("Combination chemotherapy in advanced adrenocortical carcinoma", "Fassnacht", 2012, pmid=22551107)),
        "Response 23.2% vs 9.2% (p&lt;0.001). Median PFS 5.0 vs 2.1 months; HR 0.55 (95% CI 0.43-0.69), p&lt;0.001.",
        "Median OS 14.8 vs 12.0 months; HR 0.79 (0.61-1.02), p=0.07.",
        "Serious adverse events did not differ significantly.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/22551107/")], tags=["Randomised phase III", ABS]),
    E("Linsitinib trial (NCT00924989)", "linsitinib 150 mg twice daily vs placebo; locally advanced or metastatic disease", [
        "Randomised 2:1, double-blind, phase III, 2009-2011, nine countries; 139 patients (90 vs 49).",
        "Lancet Oncol 2015." + sp(PL("Linsitinib (OSI-906) versus placebo for patients with locally advanced or metastatic adrenocortical carcinoma: a double-blind, randomised, phase 3 study", "Fassnacht", 2015, pmid=25795408)),
        "Median OS 323 days (95% CI 256-507) vs 356 days (249-556); HR 0.94 (0.61-1.44), p=0.77.",
        "One treatment-related death, in the placebo group.",
    ], read=[("PubMed abstract", "https://www.ncbi.nlm.nih.gov/pubmed/25795408")], tags=["Randomised phase III", ABS]),
], intro="ADIUVO-2 (NCT03583710), a phase III trial of adjuvant mitotane with or without four cycles of cisplatin and etoposide in high-risk disease, was still running with no results in a review published in October 2026 (" + a(CAN, "Cancers 2026") + ").")

BOXES = [(P, STAGING), (P, GL_ESE), (P, GL_ESMO), (P, GL_US), (P, RT_META), (P, RT_SER), (P, RT_PALL), (P, SYST)]
NAMES = {P: ["Pfeffer 2025", "Zhu 2020", "Gharzai 2019", "Sabolch 2015", "Wu 2024", "Ginsburg 2021", "Greenspun 2025", "Zhan 2025", "Kimpel (palliative RT)", "ADIUVO", "FIRM-ACT",
             "linsitinib", "ESE-ENSAT 2018", "ESMO-EURACAN 2020", "NCCN 2026", "AAES 2022", "current TNM stage groups"]}
UNREADABLE = [
    "NCCN Neuroendocrine and Adrenal Tumors v1.2026: not opened; position taken from a 2026 review",
    "Ginsburg 2021 and Greenspun 2025 (NCDB): originals not opened; figures from a 2026 review, no CIs given",
    "ENSAT staging table and AJCC 8 chapter: not read; the UICC stage groups come from the Royal College of Pathologists appendix",
    "Lancet Diabetes Endocrinol 2025 expert paper (Fassnacht): seen cited, not searched",
]
NO_RESULTS = [
    "ADIUVO-2 (NCT03583710): ongoing, no results, per Cancers 2026 review (11 October 2026)",
    "PESETA (NCT05913427), randomised phase II, EDP-mitotane with megestrol: ongoing, per Endocr Connect 2026 review",
    "NCT06900595, cabozantinib with or without cemiplimab, randomised: ongoing, per the same review",
    "NCT06066333, ablative RT then pembrolizumab in metastatic disease: listed as a study, no results given, per the same review",
]
ERRORS = ["Adrenocortical, Staging: the original puts T3-4 N1 M0 in stage IV and gives no group for T4 N0 M0; current UICC groups put T3-4 with any N, M0 in stage III and keep stage IV for M1 (outdated rather than wrong when written); " + RCP]
