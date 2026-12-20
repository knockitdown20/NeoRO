"""NeoRO breast topic I (second pass, 20 December 2026): axillary trials not yet covered (POSNOC, BOOG 2013-08, the second
INSEMA randomisation, TAXIS substudies, ongoing ATNEC, ADARNAT and SERC), meta-analyses of axillary RT vs dissection, and the
GEC-ESTRO 2026 update on patient selection for partial breast irradiation (abstract only).

Numbers were read at the sources in each entry's "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/I_axilla_pbi_meta.md). Nothing here was added from memory. The fuller SINODAR-ONE and
OTOASOR entries and the AMAROS 10-year note from the same notes are in gen_breast_c.py; the PBI vs WBI meta-analyses are in
gen_breast_b.py.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401

L_RL = "Breast/Regional_Lymphatics"
L_NAC = "Breast/Neoadjuvant_chemotherapy"
L_PBI = "Breast/Partial_breast_irradiation"
P_SLN = wiki(L_RL + "#SLN+:_completion_ALND_vs_no_further_dissection", "Regional Lymphatics: SLN+ completion ALND vs no further dissection")
P_OBS = wiki(L_RL + "#Surgery_vs._Observation", "Regional Lymphatics: Surgery vs. Observation")
P_SVR = wiki(L_RL + "#Surgery_vs_Radiotherapy", "Regional Lymphatics: Surgery vs Radiotherapy")

CONG = "Congress report only"

# ===================================================================== omitting completion ALND or all axillary treatment
POSNOC = E("POSNOC (UK, Australia, New Zealand; NCT02401685)",
           "systemic therapy alone vs systemic therapy plus axillary treatment (ALND or axillary RT) for 1-2 sentinel node macrometastases", [
    "Randomised, multicentre, non-inferiority (115 sites per one report, 125 centres per another). Women 18 or older with unifocal or multifocal "
    "invasive cancer 5 cm or less (T1-T2) and 1 or 2 sentinel node macrometastases (over 2 mm), with or without extranodal extension; "
    "ultrasound-detected nodal disease allowed. Breast-conserving surgery 73%, mastectomy 27%; breast or chest wall RT in both arms. "
    "1,900 randomised: omission (systemic therapy as indicated, no ALND and no axillary or supraclavicular RT) n=962 vs axillary treatment n=938 "
    "(clinician or patient choice: axillary RT 547 [59%], ALND 335 [36%]). Adherence 95%. Primary endpoint 5-year axillary recurrence; "
    "non-inferiority margin 2.0% absolute (80% power, one-sided alpha 2.5%).",
    ("2026 -- first results: Goyal A, SABCS 2026 (8-11 December 2026), General Session 2, abstract GS2-5. No journal paper found. "
     "Median follow-up 6.2 years (maximum 11.4).", [
        "5-year axillary recurrence, per protocol (primary analysis): 1.7% (14/831) without vs 0.6% (5/820) with axillary treatment; "
        "risk difference 1.07 percentage points (95% CI 0.05-2.27), adjusted 1.08 (0.05-2.10), so non-inferiority was not met. "
        "Intention to treat (sensitivity analysis): 1.6% (14/876) vs 0.8% (7/860); risk difference 0.78 (-0.27 to 1.94), within the margin.",
        "HR for axillary recurrence 2.73 (95% CI 0.98-7.58) at 5 years and 2.84 (1.20-6.73) over the whole follow-up.",
        "Subgroups: mastectomy risk difference 3.26 (0.38-6.94; 9 vs 2 events); breast-conserving surgery 0.31 (-0.74 to 1.45); interaction not "
        "significant. Post hoc, isolated axillary recurrence 0.3% vs 0.2% (3 vs 2); 6 of the 9 excess axillary recurrences without axillary "
        "treatment occurred together with distant metastases.",
        "5-year secondary endpoints: distant metastases 5.9% vs 5.5%, HR 1.07 (0.72-1.59); DFS HR 1.16 (0.85-1.59); OS HR 1.26 (0.88-1.82) "
        "(another report prints HR 1.30, 0.90-1.80); local recurrence 2.0% vs 1.0%.",
        "Arm morbidity (UK patients, intention to treat, n=1,692): lymphoedema within 3 years (LBCQ) 13.5% vs 22.9%, risk difference -9.37 "
        "(-13.52 to -5.21), p&lt;0.001; arm symptoms (FACT-B+4) 38.4% vs 48.8%, risk difference -10.43 (-15.55 to -5.30), p&lt;0.001. "
        "At 36 months the adjusted differences favoured omission: FACT-B+4 arm score 1.51 (1.13-1.88), QuickDASH -2.90 (-4.51 to -1.29), "
        "global quality of life 3.02 (1.00-5.04), trial outcome index 3.02 (1.51-4.54); no difference in anxiety. One report gives different "
        "lymphoedema figures (4% vs 10%); the figures shown here agree in two other reports.",
        "Conclusion (presenter): non-inferiority was not met in the per-protocol analysis but was met in the intention-to-treat analysis; omitting "
        "axillary treatment reduced lymphoedema and arm morbidity, with no significant difference in distant disease or survival; about 1 extra "
        "axillary recurrence per 100 women at 5 years against about 10 fewer with lymphoedema.",
    ]),
], read=[("CancerNetwork", "https://www.cancernetwork.com/view/omitting-axillary-treatment-reduces-lymphedema-but-misses-non-inferiority-margin-in-breast-cancer"),
         ("Healio", "https://www.healio.com/news/hematology-oncology/20261216/skipping-axillary-care-in-early-breast-cancer-curbs-lymphedema-yet-survival-unchanged"),
         ("HMP Global", "https://www.hmpgloballearningnetwork.com/site/onc/news/posnoc-misses-noninferiority-endpoint-omission-axillary-treatment")],
   tags=[CONG, "Early results only"])

INSEMA2 = E("INSEMA, second randomisation (Germany, Austria)",
            "completion ALND vs sentinel node biopsy alone for 1-3 sentinel node macrometastases after breast-conserving surgery", [
    "Randomised 1:1, non-inferiority; part of INSEMA (the first randomisation, no axillary surgery vs SLNB, is under " + P_OBS + " below). "
    "cT1-2 (5 cm or less), cN0 on examination and imaging, upfront breast-conserving surgery, 1-3 sentinel node macrometastases (maximum raised "
    "from 2 to 3 by an amendment in September 2016). September 2015 to April 2019, 114 German and 6 Austrian sites. 485 randomised (intention "
    "to treat 243 ALND, 242 SLNB alone); per protocol 386 (169 vs 217). The planned per-protocol size was 1,968, so the comparison is "
    "underpowered; invasive DFS was changed from a co-primary to a key secondary endpoint during the trial. Non-inferiority margin HR 1.271.",
    "Patients (per protocol): median age 59; HR-positive/HER2-negative 93.8%; grade 3 5.2%; lobular 12.2%; 1, 2 or 3 positive sentinel nodes "
    "in 77.2%, 19.4% and 3.4%. In the ALND arm 11.2% (19) were pN2a.",
    "Treatment (per protocol, ALND vs SLNB alone): whole-breast RT in all (conventional 87.0% vs 75.1%, moderate hypofractionation 13.0% vs "
    "24.9%, p=0.004); boost 88.8% vs 80.6%; regional nodal RT 36.0% vs 20.6% (p=0.019; supraclavicular 34.8% vs 20.0%, infraclavicular "
    "25.8% vs 14.3%, internal mammary 5.7% vs 0.8%; documented from March 2017). Adjuvant chemotherapy 39.8% vs 33.6%; endocrine therapy "
    "94.5% vs 95.9%.",
    ("2026 -- secondary results: Reimer T, Stachs A, Veselinovic K, et al. npj Breast Cancer 2026;12:19 (published 27 January 2026). "
     + doi("10.1038/s41523-026-00902-7") + ", " + pm(41593108) + ". Median follow-up 74.2 months.", [
        "5-year invasive DFS, per protocol: 93.8% (ALND) vs 86.6% (SLNB alone); HR for SLNB alone 1.69 (95% CI 0.98-2.94), p=0.058, so "
        "non-inferiority was not shown. Intention to treat: 89.3% vs 86.0%; HR 1.26 (0.80-1.99), p=0.314.",
        "5-year OS 96.2% vs 94.9% (p=0.663). 5-year locoregional recurrence 0.0% vs 1.1% (p=0.405); axillary recurrence 0 vs 1 (0.5%); invasive "
        "ipsilateral breast recurrence 1.2% vs 1.4%; distant relapse as first event 4.1% vs 6.9%; second malignancy 2.4% vs 4.1%.",
        "Exploratory: with Ki-67 over 20%, HR 4.36 (1.20-15.86) favouring ALND.",
        "Morbidity, ALND vs SLNB alone: long-term lymphoedema 14.9% vs 6.6%; restricted arm or shoulder mobility 8.0% vs 2.5%; arm or shoulder "
        "pain 5.8% vs 3.1% (definitions and p values not read).",
        "Conclusion: no significant differences in invasive DFS, OS or locoregional recurrence, the invasive DFS difference being statistically "
        "inconclusive; the authors write that their results \"do not support the indication for cALND in patients with one to three sentinel "
        "node macrometastases.\"",
    ]),
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12855813")],
   tags=["Underpowered (386 of 1,968 planned per protocol)"])

SERC_NOTE = ("Awaited: SERC (France, 53 centres; NCT01717131), completion ALND vs none for any sentinel node involvement (isolated tumour "
             "cells, micro- or macrometastases), 1,855 randomised 2012-2018, no axillary RT per protocol. Only treatment and pathology results "
             "are published (Houvenaeghel G, Cohen M, Raro P, et al. NPJ Breast Cancer 2021;7:133, " + doi("10.1038/s41523-021-00336-3") + ", "
             + pm(34625562) + ": further positive non-sentinel nodes at ALND in 21.1%); no survival results were found up to December 2026. "
             "Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8501060/", "SERC paper (PMC)") + ".")

# ===================================================================== omitting sentinel node biopsy
BOOG = E("BOOG 2013-08 (Netherlands, 25 centres; NCT02271828)",
         "sentinel node biopsy vs no axillary surgery, cT1-2 cN0 treated with breast-conserving surgery and whole-breast RT", [
    "Randomised 1:1, phase III, non-inferiority: non-inferior if 5-year regional recurrence without SLNB is no more than 5% (absolute) worse. "
    "Unilateral cT1-2 (5 cm or less), cN0 on examination and ultrasound (cytology or histology if indicated); breast-conserving surgery with "
    "whole-breast RT (partial breast RT not used). Stratified by size, grade, HR/HER2 status, age, primary systemic therapy and centre. "
    "1,733 randomised 2015-2022; per-protocol population 1,574 (749 SLNB, 825 no SLNB) because of RT protocol violations. HR-positive 86.6%. "
    "Patients in the SLNB arm could have further axillary treatment.",
    ("2025 -- first results: Smidt M, SABCS 2025 (9-12 December 2025), abstract GS2-11. No journal paper found. Median follow-up 5 years.", [
        "5-year regional recurrence 0.5% (95% CI 0.0-1.1) with SLNB vs 1.2% (0.4-2.0) without; absolute difference 0.7% (-0.3 to 1.7), within "
        "the margin. Regional recurrence-free survival 96.6% (95.2-98.0) vs 94.2% (92.4-96.0), log-rank p=0.063.",
        "Local recurrences 8 vs 9. Distant DFS 96% vs 92.9%; distant metastases 14 vs 26; deaths 20 vs 35 (breast cancer deaths 6 vs 13). "
        "These differences were not formally tested in the reports read.",
        "Systemic therapy similar: primary systemic therapy 12.3% vs 10.3% (p=0.214); any systemic therapy 51.2% vs 49% (p=0.202); in "
        "ER-positive patients endocrine therapy 48.6% vs 46.6% and chemotherapy 9.8% vs 8.2%.",
        "Toxicity and quality of life: not reported in the sources read.",
        "Conclusion (presenter): omitting SLNB \"may safely be considered\" for patients over 50 with grade 1-2 HR-positive T1 tumours; in that "
        "subset endocrine therapy did not appear to be required for this. Limitations listed in the AACR release: incomplete 5-year follow-up "
        "for some patients, per-protocol analysis, whole-breast RT only, and mainly HR-positive/HER2-negative tumours of 2 cm or less.",
    ]),
], read=[("ASCO Post", "https://ascopost.com/articles/2025/12-december/regional-control-unchanged-by-avoiding-sentinel-lymph-node-biopsy-in-early-node-negative-breast-cancer/"),
         ("AACR release", "https://www.aacr.org/about-the-aacr/newsroom/news-releases/sentinel-lymph-node-biopsy-may-be-safely-omitted-in-some-patients-with-early-stage-breast-cancer/")],
   tags=[CONG])

# ===================================================================== axillary RT vs ALND: meta-analyses and TAXIS
ZHANG_2016 = E("Zhang 2016 (China)", "ALND vs axillary RT: meta-analysis of randomised trials", [
    "Zhang J, Wang C. Axillary radiotherapy: an alternative treatment option for adjuvant axillary management of breast cancer. Sci Rep "
    "2016;6:26304. " + doi("10.1038/srep26304") + ". 4 randomised trials (NSABP B-04, Paris/Institut Curie, OTOASOR, AMAROS), 3,857 patients "
    "(1,968 ALND, 1,889 axillary RT). Published before the AMAROS 10-year report.",
    "ALND vs axillary RT: axillary recurrence short-term RR 0.49 (95% CI 0.24-1.02), p=0.06, long-term RR 0.70 (0.48-1.02), p=0.07; OS "
    "short-term HR 0.97 (0.81-1.16), long-term 1.06 (0.94-1.19); DFS 1.02 (0.89-1.16) and 1.07 (0.96-1.19). Lymphoedema 28.0% vs 13.5%, "
    "RR 2.08 (1.71-2.54), p&lt;0.00001 (AMAROS and B-04 only).",
    "Conclusion: axillary RT is an alternative for selected patients, with similar survival and less arm oedema.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4876332")])

LI_2024 = E("Li 2024 (China)", "axillary management for cN0 disease with a positive sentinel node: meta-analysis of randomised and retrospective studies", [
    "Li C, Zhang P, Lv J, et al. Axillary management in patients with clinical node-negative early breast cancer and positive sentinel lymph "
    "node: a systematic review and meta-analysis. Front Oncol 2024;13:1320867 (published 8 January 2024). " + doi("10.3389/fonc.2023.1320867")
    + ". 26 studies (8 randomised, 18 retrospective), 145,548 women.",
    "ALND vs SLNB alone: OS HR 0.99 (95% CI 0.91-1.08), DFS 1.04 (0.90-1.19), locoregional recurrence 0.76 (upper limit printed as both 1.20 "
    "and 1.29), axillary recurrence 1.01 (0.99-1.03). ALND vs axillary RT: OS 0.88 (0.67-1.15; the abstract misprints 0.08), DFS 0.85 "
    "(0.68-1.05), axillary recurrence 0.94 (0.68-1.31). Axillary RT vs SLNB alone: OS 0.57 (0.32-1.02), DFS 0.52 (0.26-1.05).",
    "Conclusion: SLNB alone was not inferior to ALND or axillary RT; prospective confirmation is needed. The paper mixes randomised and cohort "
    "data and has internal inconsistencies.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2023.1320867/full")],
   tags=["Includes non-randomised studies"])

TAXIS = E("TAXIS (OPBC-03 / SAKK 23/16 / IBCSG 57-18 / ABCSG-53 / GBG-101; NCT03513614)",
          "tailored axillary surgery plus ALND vs tailored axillary surgery plus axillary RT, clinically node-positive disease", [
    "Phase III randomised non-inferiority trial in cN+ stage II-III disease treated with upfront surgery or with residual nodal disease after "
    "neoadjuvant chemotherapy. 1,500 randomised August 2018 to August 2025 (accrual complete). No efficacy results yet.",
    "2023 -- observational substudy of the first 500 patients: Weber WP, Matrai Z, Hayoz S, et al. JAMA Surg 2023;158(10):1013-1021. "
    + doi("10.1001/jamasurg.2023.2840") + ", " + pm(37466971) + ". Omitting ALND led to understaging (4 or more positive nodes after upfront "
    "surgery in HR-positive/HER2-negative disease: 33.8% with axillary RT vs 58.9% with ALND) but did not meaningfully change systemic therapy "
    "(adjuvant chemotherapy, HR-positive/HER2-negative upfront surgery 55.9% vs 60.3%, adjusted OR 0.72, 0.19-2.67; after neoadjuvant therapy "
    "77.0% vs 71.4%, OR 0.86, 0.43-1.70).",
    "2025 -- Weber WP et al. SABCS 2025, abstract RF2-07 (Clin Cancer Res 2026;32(4 Suppl), " + doi("10.1158/1557-3265.sabcs25-rf2-07")
    + "): of 1,418 patients with data, 712 had ALND, which removed a median of 11 further nodes; 60.4% had further positive nodes missed by "
    "tailored surgery; pN upstaging 31.7%; (y)pN2/3 in 47.2%. The interim analysis raised no safety concerns.",
], read=[("JAMA Surg substudy (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10357358"),
         ("SABCS 2025 abstract record", "https://synapsesocial.com/papers/W7129598314")],
   tags=["No efficacy results yet"])

add(L_RL, "Axilla (second pass): POSNOC (SABCS 2026), BOOG 2013-08 (SABCS 2025), INSEMA second randomisation, TAXIS substudies; "
          "Zhang 2016 and Li 2024 meta-analyses; SERC awaited",
    S("after:SLN+:_completion_ALND_vs_no_further_dissection",
      "Newer randomised evidence: completion ALND vs none (INSEMA) and no axillary treatment (POSNOC)", [POSNOC, INSEMA2],
      intro="SENOMAC, SINODAR-ONE and the 10-year Z0011 and IBCSG 23-01 reports are in the other box under this heading. POSNOC compared no "
            "axillary treatment with axillary treatment that was mostly axillary RT. " + SERC_NOTE),
    S("after:Surgery_vs_Radiotherapy", "Axillary RT vs dissection: meta-analyses and the TAXIS trial", [ZHANG_2016, LI_2024, TAXIS],
      intro="AMAROS (10-year figures) and OTOASOR are in the other box under this heading. In POSNOC (under " + P_SLN + " above) 59% of the "
            "axillary treatment arm had axillary RT and 36% ALND; omitting both gave 5-year axillary recurrence 1.7% vs 0.6% (per protocol; "
            "congress report). No meta-analysis of randomised trials of axillary RT vs ALND published in 2025-2026 was found."),
    S("after:Surgery_vs._Observation", "Newer randomised evidence: BOOG 2013-08", [BOOG],
      intro="SOUND and the first INSEMA randomisation are in the other box under this heading."),
)

# ===================================================================== Breast/Neoadjuvant_chemotherapy (ongoing trials only)
NAC_YPN0 = HTML("after:cN+_=&gt;_ypN0",
    "<p><b>Ongoing:</b> ATNEC (UK; ISRCTN36585784) randomises patients with biopsy-proven cN1 disease converted to ypN0 on sentinel node "
    "biopsy after neoadjuvant chemotherapy to no further axillary treatment or axillary treatment (ALND or axillary RT). The registry lists "
    "first enrolment 21 December 2020, final enrolment 1 March 2026 and completion 1 March 2030; no results yet. Read at: "
    + a("https://www.isrctn.com/pdf/36585784", "ISRCTN record") + ".</p>")

NAC_RESID = HTML("after:Residual_nodal_burden",
    "<h4>Ongoing randomised trials for residual nodal disease</h4><ul>"
    "<li><b>TAXIS</b> (tailored axillary surgery plus ALND vs plus axillary RT; includes residual nodal disease after neoadjuvant "
    "chemotherapy): 1,500 randomised, accrual complete August 2025, no efficacy results yet. Substudies are on " + P_SVR + ".</li>"
    "<li><b>ADARNAT</b> (Spain; ALND vs axillary RT for 1-2 positive sentinel nodes after neoadjuvant therapy; randomised phase III) "
    + tag(CONG) + tag("Early results only") + ": a pilot-phase interim report at EBCC15 (March 2026) on 46 axillary RT and 56 ALND patients "
    "(of 272 recruited June 2021 to April 2023), median follow-up 2 years, gave lymphoedema 18.9% vs 26.7% (not significant), axillary "
    "recurrence 0 vs 1 (1.8%), distant metastasis 4.4% vs 5.5%, and grade 2 or worse acute skin toxicity 27.8% vs 13.3%. Too few patients for "
    "conclusions; the main phase III part has enrolled over 500. Read at: "
    + a("https://ascopost.com/articles/2026/03-march/radiotherapy-may-reduce-risk-of-lymphedema-in-patients-with-breast-cancer-more-effectively-than-surgery/",
        "ASCO Post") + ".</li>"
    "<li>Alliance A011202: see the note under ypN+ above.</li></ul>")

add(L_NAC, "Ongoing axillary trials after neoadjuvant chemotherapy: ATNEC, TAXIS, ADARNAT pilot (EBCC 2026)", NAC_YPN0, NAC_RESID)

# ===================================================================== Breast/Partial_breast_irradiation: GEC-ESTRO 2026 (abstract only)
GEC26 = G("after:Consensus_Statements", "GEC-ESTRO 2026: patient selection for APBI (abstract only)", [
    ("Low-risk group", "Good candidates for APBI: women over 40 years with small, limited-extent invasive or in-situ cancers, clear margins, "
     "no extensive intraductal component and no extensive lymphovascular invasion (exact cut-offs not read).", ""),
    ("High-risk group", "APBI contraindicated: younger patients, BRCA1/2 carriers, positive margins, large or multicentric tumours, "
     "triple-negative subtype, extensive intraductal component, extensive lymphovascular invasion, or significant nodal involvement.", ""),
    ("Overall", "Patients are sorted into these two groups, apparently replacing the three groups (with an intermediate group) of the 2010 "
     "recommendations; the authors conclude that the 2010 GEC-ESTRO criteria can be substantially broadened.", ""),
], "From: Polgar C, Gutierrez-Miguelez C, Ivanov O, et al. Patient selection for accelerated partial breast irradiation (APBI) after "
   "breast-conserving surgery: updated evidence-based recommendations of the Groupe Europeen de Curietherapie-European Society for "
   "Therapeutic Radiology and Oncology (GEC-ESTRO) Breast Cancer Working Group. Clin Transl Radiat Oncol 2026;59:101170 ("
   + doi("10.1016/j.ctro.2026.101170") + "; PMID not read). Based on a search of PubMed, Medline, Scopus and Cochrane 2010-2024 (618 articles): "
   "10 prospective randomised trials and 7 retrospective comparative studies with a median follow-up of 5 years or more. It updates the 2010 "
   "GEC-ESTRO recommendations (see " + wiki("Breast/Guidelines", "Guidelines") + "). <b>Abstract only:</b> exact cut-offs, evidence levels "
   "and supporting papers were not read. Read at: " + a("https://cris.fau.de/publications/362336015/", "FAU research record (abstract)") + ".")

add(L_PBI, "Guideline: GEC-ESTRO 2026 APBI patient selection update (abstract only)", GEC26)
