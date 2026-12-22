#!/usr/bin/env python3
"""NeoRO update files for metastatic spinal cord compression and spine radiosurgery (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (second CNS sweep, 2026-12-21), with the palliative second pass
(notes research2_R2_bone_cns.md and research2_R1_retry.md, 2026-12-22).
gen_pall_bone.py imports VERTICAL, ROBOMET, SPRAVE and BONE from here; keep those names.
Run: python3 scripts/gen_cns_spine.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki

D = "2026-12-22"

SRS = wiki("Spinal_radiosurgery", "Spinal radiosurgery")
MSCC = wiki("Palliation/Spinal_Cord_Compression", "Spinal cord compression")
BONE = wiki("Palliation/Bone_metastases", "Bone metastases")

# ---------------------------------------------------------------- MSCC dose-fractionation trials

SCORAD = E("SCORAD III (UK and Australia; ISRCTN97108008)", "single 8 Gy vs 20 Gy in 5 fractions", [
    "Randomized, multicentre, non-inferiority phase III in 42 UK and 5 Australian centres, 2008-2016. 694 patients randomised, 686 eligible (345 single 8 Gy, 341 20 Gy in 5 fractions). Metastatic cancer with spinal cord or cauda equina compression, life expectancy more than 8 weeks, no previous RT to the area. Primary endpoint: ambulatory status grade 1-2 at week 8; non-inferiority margin -11%.",
    "Hoskin PJ, Hopkins K, Misra V, et al. Effect of single-fraction vs multifraction radiotherapy on ambulatory status among patients with spinal canal compression from metastatic cancer: the SCORAD randomized clinical trial. JAMA 2019;322(21):2084-2094. "
    + doi("10.1001/jama.2019.17913") + ", " + pm(31794625) + ". Median follow-up 13.3 weeks (IQR 12-50).",
    ("Outcomes:", [
        "Ambulatory at week 8: 69.3% (115/166) single fraction vs 72.7% (128/176); difference -3.5%, lower bound of the 1-sided 95% CI -11.5%, so non-inferiority was not met (p=0.06).",
        "Ambulatory at week 1: 63.9% vs 64.3%; week 4: 66.8% vs 67.6%; week 12: 71.8% vs 67.7%.",
        "Overall survival at 12 weeks 50% vs 55%, HR 1.02 (0.74-1.41), p=0.91; median 12.4 vs 13.6 weeks.",
        "No significant interaction with performance status or spinal level. Post hoc: bladder symptoms after treatment of the cauda equina 34% vs 10% (OR 4.53, 1.4-15.1; interaction p=0.15). In the 77 patients alive beyond 48 weeks, response at 8 weeks 94.9% vs 89.5% (not powered).",
    ]),
    "Toxicity: grade 3-4 adverse events 20.6% vs 20.5%.",
    "Conclusion: single 8 Gy did not meet the non-inferiority criterion for ambulation at 8 weeks, but the lower confidence bound only just crossed the margin, and the authors asked readers to weigh the clinical importance of that.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6902166")])

ICORG = E("ICORG 05-03 (Ireland, 5 centres; NCT00968643)", "single 10 Gy vs 20 Gy in 5 fractions, patients not having surgery", [
    "Randomized 1:1 non-inferiority phase III. 117 randomised, 112 eligible, only 73 evaluable for the primary endpoint. Adults with MRI-confirmed symptomatic spinal cord compression or cauda equina syndrome, KPS 30% or more, no planned decompressive surgery, up to 2 levels. Primary endpoint: change in modified Tomita mobility score (1 walks unaided, 2 walking aid, 3 bed-bound) from baseline to 5 weeks; non-inferiority margin -0.4.",
    "Thirion PG, Dunne MT, Kelly PJ, et al. Non-inferiority randomised phase 3 trial comparing two radiation schedules (single vs. five fractions) in malignant spinal cord compression. Br J Cancer 2020;122:1315-1323. "
    + doi("10.1038/s41416-020-0768-z") + ". Median follow-up 5.6 months (range 1-100) in evaluable patients.",
    ("Outcomes:", [
        "Mean change in mobility score -0.06 (single) vs -0.3 (5 fractions); difference 0.24 in favour of the single fraction (95% CI -0.12 to 0.6), adjusted 0.28 (-0.03 to 0.6): non-inferiority met.",
        "Ambulatory at 5 weeks 78% vs 65%, p=0.337. Bladder function no different.",
        "Median overall survival 3 months for all eligible patients (1-year 18%, 2-year 8%); 6.6 vs 6.0 months in evaluable patients, p=0.392.",
        "Re-treatment at the same site 25% (9/36) after a single fraction vs 5.4% (2/37), p=0.024.",
    ]),
    "Toxicity: one grade 3 event (5-fraction arm). Grade 2-3 events 11% vs 26% (p=0.069 in the text, 0.093 in the abstract).",
    "Quality of life (Lee KA, Dunne M, Small C, et al. Acta Oncol 2018;57(7):965-972, " + doi("10.1080/0284186X.2018.1433320") + "): 57 patients evaluated; no significant difference in summary scores or pain at 5 weeks and 3 months after adjustment.",
    "Conclusion: single 10 Gy was non-inferior to 20 Gy in 5 fractions for mobility in patients not having surgery, and the authors suggest it for those with a short expected survival. The trial was smaller than planned for its primary analysis.",
], read=[("full text (BJC)", "https://www.nature.com/articles/s41416-020-0768-z.pdf"), ("QoL analysis (Acta Oncologica)", "https://medicaljournalssweden.se/actaoncologica/article/view/25305")],
   tags=["Under-accrued: 73 evaluable"])

MARANZANO09 = E("Italy, multicentre (Maranzano 2009)", "single 8 Gy vs 8 Gy x2 (8 Gy, 6 days rest, 8 Gy), short life expectancy", [
    "Randomized multicentre equivalence phase III. 327 randomised, 303 assessable (153 single 8 Gy, 150 two fractions). Spinal cord compression, expected survival of about 6 months or less, no indication for primary surgery.",
    "Maranzano E, Trippa F, Casale M, et al. 8Gy single-dose radiotherapy is effective in metastatic spinal cord compression: results of a phase III randomized multicentre Italian trial. Radiother Oncol 2009;93:174-179. "
    + doi("10.1016/j.radonc.2009.05.012") + ", " + pm(19520448) + ". Median follow-up 31 months (range 4-58).",
    ("Outcomes:", [
        "No difference in response. Median duration of response 4.5 months (single) vs 5 months (two fractions), p=0.4. Median overall survival 4 months for all patients.",
        "As extracted in the Cochrane review (single vs two fractions): ambulation overall 65% vs 69%, RR 0.93 (0.82-1.04); kept walking 88% vs 90%; regained walking 16% vs 26%; less analgesic use 34% vs 40%; urinary continence 90% vs 87%; in-field recurrence 6% vs 3%, RR 2.21 (0.69-7.01).",
    ]),
    "Toxicity: mild acute effects in a minority, no late toxicity, no myelopathy; grade 3 gastrointestinal effects only with two fractions (Cochrane).",
    "Conclusion: both schedules work; a single 8 Gy gives palliation with little toxicity and less inconvenience.",
], read=[("abstract (University of Messina)", "https://iris.unime.it/handle/11570/1895746"), ("Cochrane review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6513178/")])

COCHRANE = E("Cochrane review (George 2015)", "interventions for metastatic extradural spinal cord compression", [
    "George R, Sundararaj JJ, Govindaraj R, Chacko AG, Tharyan P. Interventions for the treatment of metastatic extradural spinal cord compression in adults. Cochrane Database Syst Rev 2015;(9):CD006716. "
    + doi("10.1002/14651858.CD006716.pub3") + ", " + pm(26337716) + ". Searches to March 2015, so SCORAD III and ICORG 05-03 are not included.",
    "7 RCTs, 876 patients randomised (723 evaluable), all in high-income countries.",
    "Fractionation: Maranzano 2005 (30 Gy in 8 fractions split course vs 16 Gy in 2) ambulation 68% vs 70%, RR 1.02 (0.90-1.15); Maranzano 2009 as above.",
    "Surgery: Patchell 2005 ambulation 84% vs 57%, RR 1.48 (1.16-1.90), low-quality evidence, with the benefit apparently confined to patients under 65; laminectomy (Young 1980) gave no clear benefit.",
    "Steroids: high-dose dexamethasone (96-100 mg) vs moderate dose or none: ambulation 60% vs 55% (not significant); serious adverse events 17% vs 0%, RR 8.02 (1.03-62.37).",
    "Conclusion: in ambulant adults with stable spines and expected survival under 6 months, a single 8 Gy appears about as effective as 16 Gy or 30 Gy for walking and continence; the effect on local recurrence is uncertain, and there were no trials in patients with a good prognosis.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6513178/")], tags=["Meta-analysis"])

PREMODE = E("PRE-MODE (Germany, Spain, Slovenia, Georgia; NCT03070431)", "precision RT (mostly VMAT) 5 Gy x5 vs historical controls (4 Gy x5; long-term analysis vs 10 x 3 Gy)", [
    "40 patients, compared with 664 historical controls given 4 Gy x5. Rades D, Cacicedo J, Conde-Moreno AJ, et al. Int J Radiat Oncol Biol Phys 2020;106(4):780-789.",
    "6-month local progression-free survival 95.0%, 6-month overall survival 42.6%; motor function improved in 60%, 82.5% ambulatory after RT. Local progression-free survival was better than in controls (p=0.026); motor function (p=0.51) and survival (p=0.82) were not different. One grade 3 and three grade 2 events.",
    ("Long-term propensity score analysis (Rades D, Lomidze D, Ferrer-Albiach C, Conde-Moreno AJ, Segedin B, Groselj B, Ciérvide Jurio R, López Campos F, Kristiansen C, Dennis K, Cacicedo J. Long-term results of a propensity score analysis comparing 5 x 5 Gy and 10 x 3 Gy of radiotherapy alone for malignant spinal cord compression. J Clin Med 2025;14(24):8741. " + doi("10.3390/jcm14248741") + "):", [
        "The 40 PRE-MODE patients (5 x 5 Gy) compared with 722 historical controls given 10 x 3 Gy (1992-2022), in propensity score strata.",
        "No significant difference in local progression-free survival at 12, 18 or 24 months (p=0.198, 0.139 and 0.117), motor function (p=0.393), walking ability (p=0.079), 24-month local control (p=0.655) or 24-month overall survival (p=0.403). No radiation myelopathy.",
        "Conclusion (authors): 5 x 5 Gy appears preferable in selected patients having RT alone. This remains a comparison with historical controls, not a randomised trial.",
    ]),
], read=[("abstract (University of Lübeck)", "https://research.uni-luebeck.de/en/publications/precision-radiation-therapy-for-metastatic-spinal-cord-compressio/"),
         ("long-term analysis, full text (J Clin Med)", "https://www.mdpi.com/2077-0383/14/24/8741")], tags=["Not randomised"])

RAMSES = E("RAMSES-01 (multinational; NCT04043156)", "higher dose, 15 x 2.633 Gy or 18 x 2.333 Gy, vs historical 10 x 3 Gy", [
    "50 evaluable patients, compared with 266 historical controls. Rades D, Lomidze D, Jankarashvili N, et al. Cancers 2024;16(6):1149.",
    "12-month local progression-free survival 96.8%, 12-month overall survival 69.9%; motor function improved in 56%, 94.0% ambulatory. Local progression-free survival was better than in controls (p=0.039); motor function showed a trend (p=0.057); ambulatory status and survival were not different. Grade 2 events in 10 patients, grade 3 in 2.",
], read=[("abstract (DOAJ)", "https://doaj.org/article/0b42d19a584b4eb59a1d627eb4877bb3")], tags=["Not randomised"])

BOOST = E("SBRT boost after urgent 3D-CRT (Int J Radiat Oncol Biol Phys 2025)", "20 Gy in 5 fractions or 8 Gy x1, then SBRT boost 18-24 Gy in 2 fractions within 6 weeks", [
    "Phase 1 feasibility study. Metastatic epidural spinal cord compression with Bilsky grade 1b or higher and Rades motor score 3 or more; urgent 3D-CRT 20 Gy in 5 fractions or 8 Gy x1, then an SBRT boost of 18-24 Gy in 2 fractions within 6 weeks.",
    "Stereotactic body radiation therapy boost following urgent 3D conformal radiation therapy for metastatic epidural spinal cord compression: a phase 1 feasibility study. Int J Radiat Oncol Biol Phys 2025, published online 23 December 2025. " + doi("10.1016/j.ijrobp.2025.12.020") + ", " + pm(41448499) + ". Authors and centre were not shown on the page read.",
    ("Outcomes:", [
        "16 patients accrued 2018-2022, 13 treated: feasibility 0.81 (95% CI 0.57-0.93).",
        "Motor function maintained in 76.9% at 1 month; ambulation improved in 15.4%, 18.2% and 12.5% at 1, 3 and 6 months.",
    ]),
    "Toxicity: one grade 3 event (chest wall pain).",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/41448499/")], tags=["Not randomised", "Phase 1"])

JNS24 = E("Meta-analysis (J Neurosurg Spine 2024)", "treatment of ambulatory patients with metastatic epidural spinal cord compression", [
    "Systematic review and meta-analysis of 54 papers, 4,101 patients, mostly non-randomised studies.",
    "Treatment of ambulatory patients with metastatic epidural spinal cord compression: a systematic review and meta-analysis. J Neurosurg Spine 2024;40(2):175-184. " + pm(37890190) + ". Authors and DOI were not shown on the page read.",
    ("Outcomes:", [
        "1-year local control SBRT 86% (95% CI 84-88) vs conventional RT 81% (74-86) by random effects (p>0.05); by common effects 85% (82-87) vs 76% (74-78) (p<0.05).",
        "Surgery plus adjuvant RT vs RT alone: local control OR 0.88 (0.65-1.19) and ambulatory function OR 1.51 (0.83-2.74), neither significant; surgery improved quality of life compared with conventional RT.",
        "Treatment type did not predict overall survival; full ambulatory status was associated with better survival (HR 0.46-0.52).",
    ]),
    "Toxicity: radiation myelopathy after SBRT in 2 patients (0.1%); after surgery, wound complications 10% and hardware failure 1.6%.",
    "Conclusion: in ambulatory patients, surgery did not improve local control, survival or ambulation but improved quality of life, and SBRT gave durable local control; randomised trials are needed.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/bvsiec/resource/pt/mdl-37890190")],
   tags=["Meta-analysis", "Mostly non-randomised studies", "Abstract only"])

COPENHAGEN = E("Copenhagen (Suppli 2020)", "SBRT 16 Gy x1 vs decompressive surgery plus 30 Gy in 10 fractions for spinal cord compression", [
    "Single-institution randomised non-inferiority trial; 130 patients planned; primary endpoint ability to walk (EQ-5D-5L).",
    "Suppli MH, Munck af Rosenschold P, Dahl B, Berthelsen AK, Engelholm SA, Pappot H. Premature termination of a randomized controlled trial on image-guided stereotactic body radiotherapy of metastatic spinal cord compression. Oncologist 2020;25(3). " + doi("10.1634/theoncologist.2019-0672") + ".",
    "Only 10 patients were accrued in 23 months (6 surgery, 4 SBRT) and the trial was closed for poor accrual. 3 of 4 SBRT patients kept walking; at 6 weeks one patient in each arm was not ambulatory.",
    "Conclusion: SBRT seemed feasible, but the trial was futile because of accrual, which shows how hard it is to randomise SBRT against surgery.",
], read=[("abstract (Lund University)", "https://lup.lub.lu.se/record/be7cce25-2d63-42df-92d7-73be8e5ab83d")],
   tags=["Stopped early: 10 of 130 patients", "Abstract only"])

MSCC_CONSENSUS = E("International Multidisciplinary Consensus Group for MSCC (Lancet Oncol 2026)", "definitions, reporting items and endpoints for trials and audits of metastatic spinal cord compression", [
    "Delphi consensus after a systematic review of prospective MSCC trials (2003 to February 2024); experts from 20 countries (74 in round 1, 71 in round 2); consensus threshold over 75%; 49 statements agreed.",
    "Wong HCY, Choi JI, Marta GN, Lee SF, Chan AW, D'Alma Costa Santos M, Leung S, Wong E, Chan S, Hircock C, Raman S, Oldenburger E, Simone CB, Dearnaley D, Maranzano E, Chow E, Rades D, Hoskin P. Lancet Oncol 2026;27(2):e111-e122. " + doi("10.1016/S1470-2045(25)00602-3") + ".",
    "Content: definitions of clinical, radiological and impending MSCC (the Bilsky scale for radiological and impending compression); baseline and follow-up assessment of pain, motor and sensory function, ambulation and sphincter function; standard functional scales, response criteria, endpoint definitions and timing; core mandatory and secondary endpoints for each clinical scenario; minimum reporting for surgery and for RT toxicity. The wording of the statements and their agreement percentages were not read.",
    "This is a consensus on definitions and endpoints for research, not a treatment guideline.",
], read=[("abstract (EM Consulte)", "https://www.em-consulte.com/article/1790829/international-multidisciplinary-consensus-group-fo")],
   tags=["Consensus, not a treatment guideline", "Abstract only"])

# ---------------------------------------------------------------- spine SBRT trials

SC24 = E("CCTG SC.24 / TROG 17.06 (Canada 13, Australia 5 hospitals)", "SBRT 24 Gy in 2 fractions vs conventional 20 Gy in 5 fractions for painful spinal metastases", [
    "Open-label randomised phase 2/3. 229 patients (114 SBRT, 115 conventional). Painful spinal metastasis (worst pain 2 or more), up to 3 consecutive segments, ECOG 0-2, SINS 12 or less (unstable spines excluded), no neurologically symptomatic cord or cauda equina compression. Primary endpoint: complete pain response at 3 months (international consensus criteria).",
    "Sahgal A, Myrehaug SD, Siva S, et al. Stereotactic body radiotherapy versus conventional external beam radiotherapy in patients with painful spinal metastases: an open-label, multicentre, randomised, controlled, phase 2/3 trial. Lancet Oncol 2021;22(7):1023-1033. "
    + doi("10.1016/S1470-2045(21)00196-0") + ". Median follow-up 6.7 months (IQR 6.3-6.9).",
    ("Outcomes:", [
        "Complete pain response at 3 months 35% (40/114) SBRT vs 14% (16/115), adjusted OR 3.47 (1.77-6.80), p=0.0003. At 6 months 32% (37/114) vs 16% (18/115), adjusted OR 2.45 (1.28-4.71). The risk ratios printed in the paper do not match these proportions, so they are left out here.",
        "Local progression at 6 months 3% (3/114) vs 10% (12/115). Radiation site-specific PFS at 6 months 75% vs 69% (p=0.34, exploratory). 6-month overall survival 77% vs 73% (p=0.42).",
    ]),
    "Toxicity: grade 3 pain 5% vs 4%; vertebral compression fracture (any grade) 11% (12/110) vs 17% (20/115); one grade 3 fracture after SBRT and one grade 4 after conventional RT; no grade 5 events and no radiation myelopathy.",
    "Conclusion: 24 Gy in 2 fractions gave more complete pain responses than conventional RT and is appropriate for selected patients; conventional RT remains reasonable when expected survival is under 3 months.",
    "Economic analysis (Kerba M, De Abreu Lourenco R, Sahgal A, et al. An economic analysis of SC24 in Canada: a randomized study of SBRT compared with conventional palliative RT for spinal metastases. Int J Radiat Oncol Biol Phys 2024;119(4):1061-1068. " + doi("10.1016/j.ijrobp.2023.12.052") + "; abstract only): base-case incremental cost-effectiveness ratio CAD 9,040 per QALY gained for SBRT; in sensitivity analyses CAD 5,457-241,051 when the utility of no local failure was varied and CAD 7,345-123,361 when the SBRT cost was varied.",
], read=[("full text (University of Toronto)", "https://surgery.utoronto.ca/sites/default/files/assets/news/documents/ATT_1623469388688_1-s2.0-S1470204521001960-main%281%29.pdf"),
         ("citation (McMaster)", "https://experts.mcmaster.ca/scholarly-works/1983445"),
         ("economic analysis, abstract (BVB)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2924999470")], tags=["Randomised phase 2/3"])

RTOG0631 = E("NRG Oncology/RTOG 0631 (USA, Canada; NCT00922974)", "single-fraction SRS 16 or 18 Gy vs conventional 8 Gy x1 for 1-3 localised vertebral metastases", [
    "Phase 3 part of a phase 2/3 trial, randomised 2:1, not blinded. 353 enrolled, 339 analysed (209 SRS, 130 conventional). Solitary metastasis, 2 contiguous levels, or up to 3 separate sites. SRS treated only the involved level(s); conventional RT treated the involved vertebra plus one above and one below. Primary endpoint: pain response at 3 months (improvement of 3 or more points on a 0-10 scale without worsening elsewhere or more analgesics).",
    "Ryu S, Deshmukh S, Timmerman RD, et al. Stereotactic radiosurgery vs conventional radiotherapy for localized vertebral metastases of the spine: phase 3 results of NRG Oncology/RTOG 0631 randomized clinical trial. JAMA Oncol 2023;9(6):800-807. "
    + doi("10.1001/jamaoncol.2023.0356") + ", " + pm(37079324) + ".",
    "Pain response at 3 months 41.3% (57/138) SRS vs 60.5% (46/76); difference -19 percentage points (95% CI -32.9 to -5.5), so SRS was not superior (one-sided p=0.99; two-sided p=0.01 in favour of conventional RT). Performance status influenced pain response.",
    "Toxicity: acute and late adverse events no different; vertebral compression fracture at 24 months 19.5% vs 21.6% (p=0.59); no spinal cord complications at 24 months.",
    "Conclusion: SRS 16-18 Gy was not better than 8 Gy for pain at 3 months; the absence of cord complications may support spine SRS where durable control matters, as in oligometastatic disease.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10119775/")])

DOSIS = E("DOSIS (15 centres in Switzerland, Belgium, Germany, Italy, Poland; NCT02800551)", "dose-intensified SBRT vs conventional RT for painful vertebral metastases", [
    "Randomized 1:1 phase 3, 2016-2023, stopped early for slow accrual (63 of 160 planned patients). Adults with 1-2 painful, stable or potentially unstable vertebral metastases and expected survival of a year or more. SBRT 48.5 Gy in 10 fractions with epidural involvement or 40 Gy in 5 fractions without, vs 30 Gy in 10 fractions or 20 Gy in 5 fractions respectively. 33 patients (36 metastases) SBRT, 30 patients (31 metastases) conventional. Primary endpoint: pain improvement of 2 or more points at the treated site at 6 months.",
    "Guckenberger M, Billiet C, Schnell D, et al. Dose-intensified stereotactic body radiotherapy for painful vertebral metastases: a randomized phase 3 trial. Cancer 2024;130(15):2713-2722. "
    + doi("10.1002/cncr.35310") + ", " + pm(38581694) + ". Median follow-up 10 months (IQR 5-15).",
    "Pain response at 6 months 69.4% vs 41.9% (intention to treat, p=0.02); per protocol 78.1% (25/32) vs 43.3% (13/30), p=0.005. Change in opioid use not different (p=0.76). Progression at the treated site 3.1% vs 8.0% (p=0.42). 12-month overall survival 62.1% vs 60.0%, HR 1.1 (0.52-2.31).",
    "Toxicity: vertebral compression fracture 19.4% vs 13.3% (p=0.47); no grade 4-5 treatment-related events; no myelopathy or plexopathy.",
    "Conclusion: dose-intensified SBRT relieved pain better than conventional RT at 6 months without more toxicity; patient selection, dose and fractionation need further study.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/38581694/"), ("full text (University of Modena)", "https://iris.unimo.it/retrieve/e691064b-b9df-413d-ac1e-8345ad896ee0/DOSISTrial_Madani_CAncer_2024.pdf")],
   tags=["Stopped early: 63 of 160 patients"])

SPRAVE = E("Heidelberg (Sprave 2018; NCT02358720)", "single 24 Gy SBRT vs 30 Gy in 10 fractions 3D-CRT for painful spinal metastases", [
    "Single-institution, exploratory randomised phase II, 55 patients with previously untreated painful spinal metastases. Primary endpoint: pain reduction of more than 2 points at 3 months.",
    "Sprave T, Verma V, Forster R, et al. Randomized phase II trial evaluating pain response in patients with spinal metastases following stereotactic body radiotherapy versus three-dimensional conformal radiotherapy. Radiother Oncol 2018. " + pm(29843899) + ".",
    "Pain response at 3 months: a trend in favour of SBRT (p=0.057); at 6 months significant (p=0.003). Pain scores lower at 6 months (p=0.002) and pain fell faster with SBRT (p=0.01). Opioid use no different. No grade 3 or worse toxicity with SBRT.",
    "Conclusion: SBRT was associated with faster and better pain relief; larger trials are needed.",
], read=[("abstract (theMednet)", "https://themednet.org/publications/randomized-phase-ii-trial-evaluating-pain-response-in-patients-with-spinal-metastases-following-stereotactic-body-radiotherapy-versus-three-dimensional-conformal-radiotherapy")],
   tags=["Randomised phase II"])

ZELEFSKY = E("MSKCC-led multicentre (Zelefsky 2021)", "SBRT 24 Gy x1 vs 9 Gy x3 for oligometastases (most patients had spine lesions)", [
    "Randomized 1:1 phase 3, 2010-2015. 117 patients with 154 bone or nodal oligometastatic lesions (5 or fewer per patient): 59 patients (77 lesions) 24 Gy x1, 58 patients (77 lesions) 9 Gy x3. 66 patients (56.4%) had spine lesions only and 7 (6.1%) spine and other lesions. Primary endpoint: in-field local control.",
    "Zelefsky MJ, Yamada Y, Greco C, et al. Phase 3 multi-center, prospective, randomized trial comparing single-dose 24 Gy radiation therapy to a 3-fraction SBRT regimen in the treatment of oligometastatic cancer. Int J Radiat Oncol Biol Phys 2021;110(3):672-679. "
    + doi("10.1016/j.ijrobp.2021.01.004") + ", " + pm(33422612) + ". Median follow-up 52 months.",
    "Cumulative local recurrence 2.7% at 2 years and 5.8% at 3 years after 24 Gy x1 vs 9.1% and 22% after 9 Gy x3 (p=0.0048). Distant progression at 2 years 5.3% vs 10.7% (p=0.010). Local control for spine lesions alone was not reported.",
    "Toxicity: no differences; fractures in 4 of 154 lesions (2 in each arm), graded inconsistently in the paper (grade 2 or more in one place, grade 3 in another).",
    "Conclusion: single-dose 24 Gy was the better ablative treatment, and effective ablation was linked to less distant progression.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9472455"), ("MSKCC record", "https://synapse.mskcc.org/synapse/works/182518")])

VERTICAL = E("VERTICAL (UMC Utrecht; NCT02364115)", "SBRT vs conventional RT for painful bone metastases, including spine", [
    "Randomized phase II within a prospective cohort; 110 randomised. Pielkenrood BJ, van der Velden JM, van der Linden YM, et al. Int J Radiat Oncol Biol Phys 2021;110(2):358-367. " + doi("10.1016/j.ijrobp.2020.11.060") + ".",
    "Pain response at 3 months 40% SBRT vs 32% conventional (intention to treat, 45 vs 44 patients, p=0.42); per protocol 46% vs 32% (p=0.55). 27% of patients offered SBRT declined it and 16% could not complete it. No grade 3-4 toxicity. The authors considered the trial underpowered because of this selective dropout. Doses were not read. See also " + BONE + ".",
], read=[("abstract (Leiden University)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3281905")], tags=["Randomised phase II"])

ROBOMET = E("ROBOMET (Belgium, Iridium Network; Mercier 2025)", "SBRT 20 Gy x1 vs 3D-CRT 8 Gy x1 for painful bone metastases (up to 3)", [
    "Single-blind phase 3, 126 patients (63 per arm), 2019-2022. J Clin Oncol 2025. The share of spine lesions was not read.",
    "Complete pain response at 1 month (primary endpoint) 37% (23/63) vs 25% (16/63), p=0.25: negative. At 3 months 33% vs 24% (intention to treat, p=0.32); 54% (21/39) vs 31% (15/48) in evaluable patients per protocol (p=0.048). Grade 2-3 toxicity 15% vs 14%; no grade 4 or worse. See also " + BONE + ".",
], read=[("ASCO Post report", "https://ascopost.com/news/may-2025/dose-escalated-stereotactic-body-radiotherapy-vs-conventional-radiotherapy-for-painful-bone-metastases")],
   tags=["Read in a news report; paper not opened"])

WONG = E("Meta-analysis (Wong 2023)", "SBRT vs conventional RT for spinal metastases, randomised trials only", [
    "Wong HCY, Lee SF, Chan AW, et al. Stereotactic body radiation therapy versus conventional external beam radiotherapy for spinal metastases: a systematic review and meta-analysis of randomized controlled trials. Radiother Oncol 2023;189. 3 RCTs, 642 patients (searches to May 2023).",
    "Overall pain response no different: 3 months RR 1.12 (0.74-1.70), p=0.59; 6 months RR 1.29 (0.97-1.72), p=0.08. Complete pain response (2 trials) favoured SBRT: 3 months RR 2.52 (1.58-4.01), p<0.0001; 6 months RR 2.48 (1.23-4.99), p=0.01. No difference in local progression or overall survival. Less dermatitis with SBRT, RR 0.17 (0.03-0.96).",
    "Conclusion: SBRT is safe and may give more complete pain responses; more trials are needed to find which patients benefit.",
    "Update: when the same group added the RTOG 0631 complete-response data and DOSIS (Wong 2025, Ann Palliat Med 2025;14(2):155-159, listed on the " + BONE + " page), the pooled complete pain response at 3 and 6 months was no longer significant; an editorial (Simone CB, Ann Palliat Med 2025;14(3):317-319, " + doi("10.21037/apm-25-49") + ") restates this.",
], read=[("record (Utrecht University)", "https://dspace.library.uu.nl/handle/1874/450642"), ("Simone 2025 editorial (AME)", "https://apm.amegroups.org/article/view/138687/html")], tags=["Meta-analysis"])

PRO24 = E("Pooled analysis of 4 randomised trials (Pract Radiat Oncol 2024)", "spine SBRT vs conventional RT for painful spinal metastases", [
    "Pooled comparative analysis of 4 randomised trials published 2018-2024 (Sprave 2018, CCTG SC.24, DOSIS and NRG/RTOG 0631, as listed by the 2026 preprint below), 686 patients (383 SBRT, 303 conventional RT).",
    "Stereotactic body radiation therapy versus conventional radiation therapy for painful spinal metastases: a comparative analysis of randomized trials and practical considerations. Pract Radiat Oncol 2024, epub 6 July 2024. " + pm(38977158) + ". Authors and volume were not shown on the page read.",
    ("Outcomes (SBRT vs conventional RT):", [
        "Overall pain response at 1, 3 and 6 months 53.6%, 52.4% and 58.8% vs 48.4%, 47.9% and 43.8% (p>0.05).",
        "Complete pain response at 3 months 31.9% vs 14.8%, RR 2.26 (95% CI 1.48-3.45), p<0.001; at 6 months 34.4% vs 16.3%, RR 1.83 (0.74-4.53), p=0.194.",
        "Median BED10 50 Gy vs 28 Gy; no dose-response with increasing BED.",
    ]),
    "Toxicity: vertebral compression fracture 17.3% vs 18.4%.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-38977158")], tags=["Meta-analysis", "Abstract only"])

FAROOQ = E("Farooq 2026 meta-analysis (Research Square preprint)", "spine SBRT vs conventional RT, 4 randomised trials", [
    "Systematic review and meta-analysis (PROSPERO CRD420261364448), searches to 15 April 2026: Sprave (27 vs 28 patients), SC.24 (114 vs 115), DOSIS (33 vs 30) and RTOG 0631 (209 vs 130).",
    "Farooq O, Mubarika M, Naveed T, Rafique R, Majeed AG, et al. Stereotactic body radiation therapy versus conventional external beam radiotherapy for spinal metastases: a systematic review and meta-analysis. Research Square, posted December 2026. " + doi("10.21203/rs.3.rs-11839884/v1") + ".",
    ("Outcomes (SBRT vs conventional RT):", [
        "Overall pain response at 3 months RR 1.11 (95% CI 0.73-1.68), I2 79%; without RTOG 0631, RR 1.34 (1.07-1.69), I2 0%. At 6 months RR 1.34 (1.05-1.70), p=0.02 (50.2% vs 36.0%).",
        "Complete pain response at 3 months RR 2.23 (1.46-3.41), p=0.0002; at 6 months RR 1.77 (0.73-4.28).",
        "Local progression RR 0.53 (0.22-1.24); overall survival HR 0.93 (0.75-1.16); vertebral compression fracture RR 0.95 (0.56-1.62).",
    ]),
], read=[("full text (Research Square)", "https://www.researchsquare.com/article/rs-11839884/v1")], tags=["Meta-analysis", "Preprint, not peer reviewed"])

ALLSTAR = E("ALL-STAR (Stanford; NCT06173401)", "spine SRS 22 Gy x1 vs 28 Gy in 2 fractions", [
    "Randomised phase III, single centre; 1-3 spinal metastases (no more than 2 contiguous levels); primary endpoint 1-year local control (SPINO criteria); 274 patients planned, assuming 1-year local failure of 12.5% vs 5.4%.",
    "Protocol: Pratapneni A, ..., Pollom EL. Single- versus multi-fraction spine stereotactic radiosurgery (ALL-STAR) for patients with spinal metastases: a randomized phase III trial protocol. BMC Cancer 2025 (21 February 2025). " + doi("10.1186/s12885-025-13655-6") + ".",
], read=[("protocol (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11846292")], tags=["Protocol only / ongoing"])

GUNINSKI = E("Meta-analysis for the ESTRO guideline (Guninski 2023)", "efficacy and safety of spine SBRT", [
    "Guninski RS, Cuccia F, Alongi F, et al. Efficacy and safety of SBRT for spine metastases: a systematic review and meta-analysis for preparation of an ESTRO practice guideline. Radiother Oncol 2023. " + doi("10.1016/j.radonc.2023.109969") + ".",
    "69 studies (14 prospective, 55 retrospective), 5,736 patients, 7,236 spinal metastases. Pooled: overall pain response 83%; complete pain response 36% (20-53%); 1-year local control 94% (86-99%); vertebral compression fracture 9% (4-16%), with 1.7% needing stabilisation; radiation myelopathy 0% (0-2%); pain flare 6%.",
    "Conclusion: good efficacy and safety with durable pain and disease control, relevant particularly in oligometastatic disease; the evidence is heterogeneous, and centres should build expertise first.",
], read=[("full text (University of Turin)", "https://iris.unito.it/retrieve/9c1a011f-1feb-4659-bffd-379e8f498a6b/Efficacy%20and%20safety%20of%20SBRT%20for%20spine%20metastases.pdf")],
   tags=["Meta-analysis", "Mostly non-randomised studies"])

# ---------------------------------------------------------------- guidelines

NICE_SRC = ("From: National Institute for Health and Care Excellence. Spinal metastases and metastatic spinal cord compression. NICE guideline NG234, 6 September 2023 ("
            + a("https://www.nice.org.uk/guidance/NG234/chapter/recommendations", "recommendations") + "; "
            + a("https://ncbi.nlm.nih.gov/books/NBK595812/bin/niceng234er13-appd-et1.pdf", "radiotherapy evidence tables") + "). It replaces NICE CG75 (2008). Summarised in NeoRO's words.")

NICE = G("after:Guidelines_and_Standards", "NICE NG234 (2023): spinal metastases and spinal cord compression", [
    ("Imaging (1.5.2-1.5.3)", "MRI as soon as possible, and always within 24 hours, when spinal cord compression is suspected; within 1 week for suspected spinal metastases without compression.", ""),
    ("Steroids (1.8.1, 1.8.7)", "For neurological symptoms or signs, 16 mg oral dexamethasone (or the parenteral equivalent) as soon as possible, continued daily until surgery or RT, then tapered and stopped after surgery or at the start of RT. Do not give steroids routinely without neurological signs, except as part of an RT regimen.", ""),
    ("Urgent RT (1.10.4)", "Urgent RT, as soon as possible and within 24 hours, for compression not suitable for surgery, unless the patient has had complete paraplegia or tetraplegia for 2 weeks or more with controlled pain, or the overall prognosis is poor.", ""),
    ("Dose (1.10.2, 1.10.5-1.10.6)", "Use a single 8 Gy fraction, also for non-mechanical spinal pain even in paralysed patients. Consider more fractions for people at high risk of side effects, for example large fields or previous RT. SABR may be considered for people with a good prognosis or up to 3 oligometastases involving the spine.", ""),
    ("Other settings (1.10.7-1.10.10)", "Asymptomatic spinal metastases: consider RT only in a trial, as part of an oligometastases strategy, or with radiological signs of impending compression. Offer postoperative RT once recovered from surgery. Consider re-irradiation if the first course worked and symptoms return 3 months or more later, weighing the total biologically equivalent dose, interval and volume.", ""),
    ("Surgery (1.11.3, 1.11.5, 1.11.8)", "Offer surgery as soon as possible to stop or reverse neurological decline; time since complete paralysis is not by itself a reason to withhold surgery; offer stabilisation for instability with uncontrolled mechanical pain even with severe irreversible deficit.", ""),
    ("Evidence used for RT", "The radiotherapy evidence review included SCORAD III, ICORG 05-03, the Maranzano 2005 and 2009 trials, SCORE-2, SC.24 and Sprave 2018, among others.", ""),
], NICE_SRC)

ASTRO_SRC = ("From: Alcorn S, Artal Cortes A, Bradfield L, et al. External beam radiation therapy for palliation of symptomatic bone metastases: an ASTRO clinical practice guideline. Pract Radiat Oncol 2024;14(5):377-397 ("
             + doi("10.1016/j.prro.2024.04.018") + ", " + pm(38788923) + "; read in the abstract and an "
             + a("https://ascopost.com/articles/2024/05-may/astro-releases-updated-clinical-guidelines-on-radiation-therapy-for-patients-with-bone-metastases/", "ASCO Post report")
             + ", full text not opened, so evidence grades are not given). Guckenberger M, Andratschke N, Belka C, et al. ESTRO clinical practice guideline: stereotactic body radiotherapy for spine metastases. Radiother Oncol 2024;190:109966 ("
             + doi("10.1016/j.radonc.2023.109966") + ", " + a("https://pure.amsterdamumc.nl/ws/files/150102522/Estro-clinical-practice-guideline.pdf", "full text") + "). Summarised in NeoRO's words.")

ASTRO_SCC = G("after:Guidelines_and_Standards", "ASTRO 2024 (bone metastases) and ESTRO 2024 (spine SBRT): spinal cord compression", [
    ("ASTRO: role of RT", "RT is strongly recommended for pain and other symptoms of bone and spine metastases, including spinal cord or cauda equina compression. Dexamethasone is recommended for compression.", ""),
    ("ASTRO: surgery", "For compression, surgery followed by postoperative RT is conditionally recommended over RT alone.", ""),
    ("ASTRO: dose", "For patients not having surgery and treated with conventional RT for compression: 8 Gy in 1, 16 Gy in 2, 20 Gy in 5 or 30 Gy in 10 fractions.", ""),
    ("ASTRO: SBRT", "Conditionally recommended over conventional palliative RT only for selected patients with good performance status, not having surgery and without neurological symptoms or signs.", ""),
    ("ESTRO: SBRT", "SBRT is not recommended for symptomatic spinal cord or cauda equina compression. See " + SRS + " for the full ESTRO guideline.", "Strong, high-level evidence"),
], ASTRO_SRC)

ESTRO = G("after:Doses", "ESTRO 2024 clinical practice guideline: SBRT for spine metastases", [
    ("Painful metastases", "Consider SBRT in carefully selected patients, judged by SINS, Bilsky grade, no more than 3 contiguous segments and a long expected survival.", "Conditional / moderate"),
    ("Oligometastases", "Spine SBRT is recommended for most eligible patients when local therapy is supported by guidelines or a tumour board.", "Strong / expert opinion to moderate"),
    ("Spinal cord compression", "SBRT is not recommended for symptomatic spinal cord or cauda equina compression. Assess Bilsky epidural grade (strong / moderate) and SINS (strong / high) before SBRT; assess the need for surgical stabilisation for SINS 7-12 and 13-18 (strong / expert opinion). Separation surgery then SBRT may be needed in selected patients (strong / expert opinion to moderate).", "Strong / high"),
    ("Dose", "Prescribe above the equivalent of 18 Gy in 1 fraction (BED10 50 Gy), for example 24 Gy x1, 12 Gy x2, 10 Gy x3 or 7 Gy x5, with expected 1-2 year local control of about 80-90% (strong / moderate to expert opinion). For painful metastases 12 Gy x2 is conditionally preferred (conditional / moderate). Single 16 or 18 Gy is not recommended as an alternative to 8 Gy x1 when pain relief and quality of life are the main goals (strong / moderate). Very high single doses such as 24 Gy raise fracture risk (expert statement).", ""),
    ("Planning", "CT with slices of 1.5 mm or less fused with T1 and T2 MRI (strong / high); CTV by the international consensus (Cox) contours; PTV margin no more than 3 mm and at least 1 mm (strong / moderate); put sparing of the cord, cauda equina and oesophagus ahead of target coverage, using a cord PRV with accepted constraints (strong / high). The guideline quotes HyTEC thecal sac point-maximum doses for under 5% myelopathy risk of about 12.4-14.0 Gy in 1 fraction, 17.0-19.3 Gy in 2, 20.3-23.1 Gy in 3, 23.0-26.2 Gy in 4 and 25.3-28.8 Gy in 5.", ""),
    ("Follow-up", "MRI is preferred for judging local control; consider pseudo-progression (expert statement). Re-irradiation is outside the guideline's scope.", ""),
], "From: Guckenberger M, Andratschke N, Belka C, et al. ESTRO clinical practice guideline: stereotactic body radiotherapy for spine metastases. Radiother Oncol 2024;190:109966, online 2 November 2023 ("
   + doi("10.1016/j.radonc.2023.109966") + ", " + a("https://pure.amsterdamumc.nl/ws/files/150102522/Estro-clinical-practice-guideline.pdf", "full text")
   + "). All recommendations reached at least 75% consensus. Summarised in NeoRO's words.")

OTHER_SBRT_G = G("after:Doses", "ASTRO 2024 and NICE 2023 on spine SBRT", [
    ("ASTRO", "SBRT is conditionally recommended over conventional palliative RT for selected patients with good performance status who are not having surgery and have no neurological symptoms or signs.", ""),
    ("NICE NG234", "SABR may be considered for spinal metastases in people with a good prognosis or with up to 3 oligometastases involving the spine; otherwise a single 8 Gy fraction (1.10.2).", ""),
], "From: Alcorn S, Artal Cortes A, Bradfield L, et al. Pract Radiat Oncol 2024;14(5):377-397 (" + doi("10.1016/j.prro.2024.04.018") + ", " + pm(38788923)
   + "; abstract and news report only); NICE guideline NG234, 2023 (" + a("https://www.nice.org.uk/guidance/NG234/chapter/recommendations", "recommendations") + "). Summarised in NeoRO's words.")


# ---------------------------------------------------------------- pages

def scc_main():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Single fraction vs 5 fractions:</b> in SCORAD III (686 eligible patients) a single 8 Gy narrowly missed non-inferiority to 20 Gy in 5 fractions for walking at 8 weeks (69.3% vs 72.7%), with no survival difference. In the smaller ICORG 05-03 trial a single 10 Gy was non-inferior for mobility, but re-treatment was more common (25% vs 5.4%).</li>
<li><b>Short life expectancy:</b> in Maranzano 2009 a single 8 Gy and 8 Gy x2 worked about equally; the 2015 Cochrane review drew the same conclusion for ambulant patients with expected survival under 6 months.</li>
<li><b>SBRT and dose escalation:</b> the spine SBRT trials (SC.24, RTOG 0631, DOSIS) excluded symptomatic cord compression, and the ESTRO 2024 guideline recommends against SBRT for it (see """ + SRS + """). Higher-dose or boosted schedules (PRE-MODE, RAMSES-01, an SBRT boost phase 1) have only been compared with historical or no controls; in the long-term PRE-MODE analysis 5 x 5 Gy did not differ significantly from 10 x 3 Gy.</li>
<li><b>Surgery and SBRT in ambulatory patients:</b> a 2024 meta-analysis (54 mostly non-randomised studies, 4,101 patients) found that surgery did not improve local control, walking or survival in patients who could still walk, but improved quality of life; SBRT gave 1-year local control of about 86%. A Copenhagen trial of SBRT vs surgery closed after 10 of 130 patients (see Surgery + RT vs. RT alone).</li>
<li><b>Guidelines and definitions:</b> NICE NG234 (2023) recommends a single 8 Gy fraction for most patients; ASTRO 2024 lists 8 Gy x1, 16 Gy in 2, 20 Gy in 5 and 30 Gy in 10 fractions. A 2026 international consensus (Lancet Oncol) sets definitions and trial endpoints for spinal cord compression (boxes under Guidelines and Standards).</li>
</ul>""")
    steroids = HTML("after:Steroids", "<p><b>Cochrane review 2015</b> (George R et al., " + doi("10.1002/14651858.CD006716.pub3") + "): high-dose dexamethasone (96-100 mg) vs moderate dose or none did not clearly improve walking (60% vs 55%) and increased serious adverse events (17% vs 0%, RR 8.02, 1.03-62.37). "
                    "<b>NICE NG234 (2023)</b> recommends 16 mg oral dexamethasone daily for neurological symptoms or signs (see the guideline box under Guidelines and Standards).</p>")
    surgery = HTML("after:Surgery_+_RT_vs._RT_alone", "<p><b>Cochrane review 2015</b>: for Patchell 2005, ambulation 84% vs 57%, RR 1.48 (1.16-1.90), rated low-quality evidence, with the benefit apparently confined to patients under 65; laminectomy (Young 1980) gave no clear benefit. "
                   "<b>ASTRO 2024</b> conditionally recommends surgery followed by postoperative RT over RT alone, and <b>NICE NG234</b> recommends surgery as soon as possible to stop or reverse neurological decline (guideline boxes under Guidelines and Standards).</p>")
    xref = HTML("after:RT_Dose", "<p><b>SBRT for spine metastases:</b> the randomised SBRT trials (CCTG SC.24, NRG/RTOG 0631, DOSIS) excluded patients with neurologically symptomatic cord or cauda equina compression, and the ESTRO 2024 guideline recommends against SBRT for symptomatic compression. These trials are summarised on the "
                + SRS + " page.</p>")
    retreat = HTML("after:Re-treatment", "<p><b>NICE NG234 (2023)</b>: consider re-irradiation when the first course worked and symptoms come back 3 months or more later, weighing the total biologically equivalent dose, the interval and the volume. In ICORG 05-03, re-treatment at the same site was needed in 25% after a single 10 Gy vs 5.4% after 20 Gy in 5 fractions (see RT Dose).</p>")
    surgery_new = S("after:Surgery_+_RT_vs._RT_alone", "Newer evidence: ambulatory patients and SBRT vs surgery", [JNS24, COPENHAGEN])
    consensus = S("after:Guidelines_and_Standards", "Definitions and endpoints for trials (international consensus 2026)", [MSCC_CONSENSUS])
    # Boxes with the same anchor appear in reverse order of listing.
    write("Palliation/Spinal_Cord_Compression",
          "Spinal cord compression: SCORAD III, ICORG 05-03, Maranzano 2009 (single vs 2 fractions), Cochrane 2015, PRE-MODE (with 2025 long-term analysis), RAMSES-01, SBRT boost phase 1 (2025 publication); J Neurosurg Spine 2024 meta-analysis (ambulatory patients), Copenhagen SBRT vs surgery trial (stopped early); NICE NG234 2023, ASTRO 2024 and ESTRO 2024 guidelines; 2026 international consensus on definitions and endpoints",
          D, [top, steroids, surgery_new, surgery,
              xref,
              S("after:RT_Dose", "Dose and fractionation: newer trials", [SCORAD, ICORG, MARANZANO09, COCHRANE, PREMODE, RAMSES, BOOST],
                intro="Placed above SCORE-2. The non-randomised phase II and phase 1 studies at the end compare with historical or no controls."),
              retreat,
              consensus, ASTRO_SCC, NICE])


def scc_randomized():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>Three more randomised dose trials are now listed under RT Dose: SCORAD III (8 Gy x1 vs 20 Gy in 5), ICORG 05-03 (10 Gy x1 vs 20 Gy in 5) and Maranzano 2009 (8 Gy x1 vs 8 Gy x2), with the 2015 Cochrane review.</li>
<li>SCORE-2 (4 Gy x5 vs 3 Gy x10, Rades 2016) is summarised on the main """ + MSCC + """ page.</li>
<li>Steroids and surgery: NeoRO checked in December 2026 and found no new completed randomised trials; the 2015 Cochrane review pools only the trials already listed here. A Copenhagen trial of SBRT 16 Gy x1 vs decompressive surgery plus 30 Gy in 10 fractions closed after 10 of 130 planned patients (under Surgery).</li>
</ul>""")
    write("Palliation/Spinal_Cord_Compression/Randomized",
          "Spinal cord compression, randomised evidence: SCORAD III, ICORG 05-03, Maranzano 2009, Cochrane 2015; Copenhagen SBRT vs surgery trial (stopped early)",
          D, [top, S("after:Surgery", "SBRT vs surgery: a trial stopped early", [COPENHAGEN]),
              S("after:RT_Dose", "Dose and fractionation: newer randomised trials", [SCORAD, ICORG, MARANZANO09, COCHRANE])])


def spinal_radiosurgery():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Painful spinal metastases:</b> in CCTG SC.24, SBRT 24 Gy in 2 fractions gave more complete pain responses at 3 months than 20 Gy in 5 fractions (35% vs 14%), and the dose-intensified SBRT in DOSIS improved pain at 6 months; but in NRG/RTOG 0631 a single 16-18 Gy was not better than 8 Gy x1 for pain at 3 months.</li>
<li><b>Pooled trials:</b> a 2024 pooled analysis of the 4 spine trials (686 patients) found no significant gain in overall pain response but more complete responses at 3 months (31.9% vs 14.8%, RR 2.26). The 2023 meta-analysis reached the same conclusion, but its 2025 update with RTOG 0631 and DOSIS added found the complete-response gain no longer significant; a December 2026 preprint meta-analysis (not peer reviewed) again found more complete responses at 3 months (RR 2.23).</li>
<li><b>Cost and ongoing trials:</b> in Canada, SBRT 24 Gy in 2 fractions in SC.24 cost CAD 9,040 per QALY gained (base case). ALL-STAR (Stanford, phase III) compares 22 Gy x1 with 28 Gy in 2 fractions for local control.</li>
<li><b>Dose:</b> in a phase 3 trial of oligometastases (most patients with spine lesions), 24 Gy x1 gave better local control than 9 Gy x3.</li>
<li>The <b>ESTRO 2024</b> guideline recommends SBRT for selected patients and most eligible oligometastatic patients, prefers 12 Gy x2 for painful metastases, and recommends against SBRT for symptomatic cord compression (see """ + MSCC + """).</li>
</ul>""")
    doses = HTML("after:Doses", "<p><b>Doses used in recent trials and guidelines</b>: 24 Gy in 2 fractions (CCTG SC.24; ESTRO 2024 preferred for painful metastases); 16 or 18 Gy x1 (NRG/RTOG 0631, not better than 8 Gy x1 for pain); 24 Gy x1 (Heidelberg, MSKCC); 9 Gy x3 (MSKCC); 40 Gy in 5 or 48.5 Gy in 10 fractions (DOSIS). "
                 "ESTRO lists 24 Gy x1, 12 Gy x2, 10 Gy x3 and 7 Gy x5 as examples above its minimum of the equivalent of 18 Gy in 1 fraction.</p>")
    trials = S("after:Doses", "Randomized trials", [SC24, RTOG0631, DOSIS, SPRAVE, ZELEFSKY, VERTICAL, ROBOMET],
               intro="The last two included bone metastases at all sites and are covered more fully under " + BONE + ".")
    meta = S("after:Doses", "Meta-analyses", [PRO24, FAROOQ, WONG, GUNINSKI],
             intro="Wong 2025, which updates Wong 2023 with RTOG 0631 and DOSIS, is listed on the " + BONE + " page with the meta-analyses of all bone sites.")
    ongoing = S("after:Doses", "Ongoing randomised trials", [ALLSTAR])
    # Boxes with the same anchor appear in reverse order of listing, so the list is written bottom-up.
    write("Spinal_radiosurgery",
          "Spinal radiosurgery: SC.24 (with 2024 economic analysis), RTOG 0631, DOSIS, Heidelberg phase II, MSKCC 24 Gy x1 vs 9 Gy x3, VERTICAL, ROBOMET; meta-analyses (Pract Radiat Oncol 2024 pooled analysis of 4 RCTs, Farooq 2026 preprint, Wong 2023, Guninski 2023); ALL-STAR (ongoing); ESTRO 2024, ASTRO 2024 and NICE 2023 guidance; doses",
          D, [top, OTHER_SBRT_G, ESTRO, meta, ongoing, trials, doses])


def main():
    scc_main()
    scc_randomized()
    spinal_radiosurgery()


if __name__ == "__main__":
    main()
