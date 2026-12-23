"""Anal canal B: RT dose, treatment time, elective volumes, brachytherapy boost, contouring and planning guidance.
Boxes go on Anal_canal/RT_Technique.

Source notes: /mnt/project-files/neoro-notes/anal/anal_B_rt_technique.md and, for the UK dose-fractionation book,
anal_D_guidelines.md (research session 23 December 2026). ACCORD 03 is described in full on Anal_canal/Randomized.
REDEL (single-arm phase II, ASTRO 2026) is left out under the evidence rules. Defines BOXES, NAMES and UNREADABLE.
"""
from neoro_lib import E, G, a, wiki
from anal_common import PL

RT = "Anal_canal/RT_Technique"
RND_LINK = wiki("Anal_canal/Randomized", "Randomized Evidence page")
PLATO_PROTO = ("Protocol: Frood R, Gilbert A, Gilbert D, et al. Personalising anal cancer radiotherapy dose (PLATO): protocol for a multicentre integrated platform trial. BMJ Open 2025;15(11):e109655. "
               + PL("Personalising anal cancer radiotherapy dose (PLATO): protocol for a multicentre integrated platform trial", "Frood", 2025, pmid=41213708, doi="10.1136/bmjopen-2025-109655") + ".")

# ============================================================== dose: PLATO

ACT4 = E("PLATO-ACT4 (UK; ISRCTN88455282)", "standard-dose IMRT (50.4 Gy in 28 fractions to the tumour, 40 Gy to elective nodes) vs reduced-dose IMRT (41.4 Gy in 23 fractions, 34.5 Gy to elective nodes), both with mitomycin and capecitabine, early anal cancer", [
    "Randomised, open-label, non-comparative phase II, 1:2 (standard:reduced; the standard arm is a calibration group). 163 randomised April 2017 - December 2020 at 28 UK centres (160 analysed: 55 standard, 105 reduced). T1-2 (4 cm or less) N0/Nx; previously excised anal-margin tumours eligible. Mitomycin 12 mg/m2 day 1 (max 20 mg) and capecitabine 825 mg/m2 twice daily on RT days. Primary endpoint: 3-year locoregional failure, designed to exclude a 3-year locoregional-failure-free rate of 80% or less (target 90%); no formal between-arm comparison.",
    "Gilbert A, Adams R, Webster J, et al.; PLATO trial study group. Standard versus reduced-dose chemoradiotherapy in anal cancer (PLATO-ACT4): short-term results of a phase 2 randomised controlled trial. Lancet Oncol 2025;26(6):707-718. "
    + PL("Standard versus reduced-dose chemoradiotherapy in anal cancer (PLATO-ACT4): short-term results of a phase 2 randomised controlled trial", "Gilbert", 2025, pmid=40334666, doi="10.1016/S1470-2045(25)00213-X") + ".",
    ("Short-term results (Lancet Oncol), standard vs reduced dose:", [
        "Complete clinical response at 6 months 84% (95% CI 71.2-92.2) vs 85% (76.4-91.0), missing data counted as non-response.",
        "Grade 3 or higher toxicity 46% (25/55) vs 35% (37/105); serious adverse reactions 15% vs 10%; no treatment-related deaths. RT interruptions of 3 days or more 26% vs 15%.",
        "Sexual function was poorer at 6 months after standard dose; other patient-reported domains returned to baseline by 6 weeks.",
    ]),
    ("3-year results (ESTRO 2025, Radiother Oncol 2025;206:S1246; congress and press reports only):", [
        "3-year locoregional-failure-free rate 87.6% with reduced dose vs 83.6% with standard dose; the lower bound of the 90% CI for the reduced-dose arm stayed above 80%, so the primary endpoint was met (CI values not read).",
        "3-year disease-free survival 84.5% vs 83.4%; overall survival 98.1% vs 92.6%. No isolated nodal failures in either arm.",
    ]),
    "Conclusion: \"Early results suggest rd-IMRT is well tolerated with oncological outcomes maintained\" (Lancet Oncol); at 3 years a \"shorter, lower-dose course of radiotherapy is safe and effective for early-stage anal cancer\" (presenter, ESTRO 2025).",
], read=[("ORCA open-access PDF (Lancet Oncol)", "https://orca.cardiff.ac.uk/178135/1/PIIS147020452500213X.pdf"),
         ("OncoDaily (ESTRO 2025)", "https://oncodaily.com/science/plato-act-4-trial-estr-2025"),
         ("EurekAlert release", "https://www.eurekalert.org/news-releases/1084005")],
   tags=["Randomised phase II", "3-year results: congress report only"])

ACT5 = E("PLATO-ACT5 (UK; ISRCTN88455282)", "53.2 Gy vs 58.8 Gy vs 61.6 Gy in 28 fractions to the tumour (simultaneous integrated boost; elective nodes 40 Gy), with mitomycin and capecitabine or 5-FU, locally advanced anal cancer", [
    "Seamless pilot/phase II/phase III, randomised 1:1:1, 34 UK sites, February 2017 - August 2023; 463 patients (154/155/154) in the ORCA abstract, 459 (154/154/153) in a congress report. T3-4 N0 or any T N+. Primary endpoint: 3-year locoregional-failure-free survival, each escalated arm vs standard.",
    "Hawkins MA, Gilbert A, Adams R, et al. Early outcomes of the PLATO ACT5 randomised trial: personalizing anal cancer radiotherapy dose. J Clin Oncol 2026;44(2 suppl):1 (ASCO GI 2026). doi:10.1200/JCO.2026.44.2_suppl.1. " + PLATO_PROTO,
    ("Early results (6 months), 53.2 vs 58.8 vs 61.6 Gy:", [
        "Clinical or radiological complete response 65%, 67%, 66%.",
        "Acute grade 3 or higher toxicity 57%, 56%, 58%; grade 3 or higher at 6 months in 5, 5 and 9 patients. RT interruptions 26.1%, 21.4%, 25.7%.",
        "The 3-year primary endpoint had not been reported by December 2026.",
    ]),
    "Conclusion: \"Dose escalation has similar toxicity, but does not improve early outcomes.\"",
], read=[("ORCA abstract record", "https://orca.cardiff.ac.uk/id/eprint/184020/"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/radiotherapy-dose-escalation-did-not-improve-efficacy-qol-in-anal-cancer"),
         ("PMC protocol paper", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12658545/")],
   tags=["Randomised phase II/III", "Early results only", "Congress report only"])

PRO = E("PLATO: 6-month patient-reported outcomes across ACT3, ACT4 and ACT5", "EORTC QLQ-C30 and QLQ-ANL27 by trial and dose", [
    "Secondary-endpoint analysis of 706 patients (ACT3 83, ACT4 160, ACT5 463), 36 UK sites, 2017-2023; a change of more than 10 points was taken as clinically relevant; no formal comparisons.",
    "Gilbert A, Gaul C, Webster J, et al. Personalising radiotherapy dose in anal cancer (PLATO) Platform: 6-month patient reported outcomes across ACT3, ACT4 and ACT5 trials. Radiother Oncol 2026;223:111706. "
    + PL("Personalising radiotherapy dose in anal cancer (PLATO) Platform: 6-month patient reported outcomes across ACT3, ACT4 and ACT5 trials", "Gilbert", 2026, doi="10.1016/j.radonc.2026.111706") + ".",
    "Most domains recovered by 6 months. At 6 months ACT5 patients were more than 10 points worse than ACT3/ACT4 for bowel function and toilet dependency; sexual function stayed more than 10 points below baseline after ACT4 standard dose and in all ACT5 arms, but returned to baseline after ACT4 reduced dose.",
    "Conclusion: \"Most quality-of-life deficits improved by 6-months, although persistent impairments remained in ACT5 patients.\"",
], read=[("ScienceDirect", "https://www.sciencedirect.com/science/article/pii/S0167814026005451"),
         ("ORCA record", "https://orca.cardiff.ac.uk/id/eprint/188621/")], tags=["Secondary analysis", "Abstract only"])

DOSE_INTRO = ("ACCORD 03 randomised a high-dose boost (20-25 Gy) against a standard 15 Gy boost: 5-year colostomy-free survival 77.8% vs 73.7%, P=.067 (details on the "
              + RND_LINK + "). PLATO-ACT3 (local excision with or without adjuvant 41.4 Gy in 23 fractions for small anal-margin tumours) is non-randomised and its primary results were not found. "
              "ECOG-ACRIN EA2182 DECREASE (de-intensified vs standard chemoradiation for T1-2N0 disease up to 4 cm, randomised phase II, NCT04166318) is closed to accrual, with no results ("
              + a("https://classic.clinicaltrials.gov/ct2/show/NCT04166318", "registry") + ").")

# ============================================================== treatment time and dose: pooled analyses

BENJOSEF = E("RTOG 87-04 and 98-11 pooled: overall treatment time (Ben-Josef 2010)", "total treatment time over vs up to 53 days (the median), and RT duration", [
    "Retrospective pooled analysis of 937 patients from the two randomised trials (472 RT/5-FU/mitomycin, 320 RT/5-FU/cisplatin, 145 RT/5-FU); Cox models.",
    "Ben-Josef E, Moughan J, Ajani JA, et al. Impact of overall treatment time on survival and local control in patients with anal cancer: a pooled data analysis of Radiation Therapy Oncology Group trials 87-04 and 98-11. J Clin Oncol 2010;28(34):5061-5066. "
    + PL("Impact of overall treatment time on survival and local control in patients with anal cancer: a pooled data analysis of Radiation Therapy Oncology Group trials 87-04 and 98-11", "Ben-Josef", 2010, pmid=20956625, doi="10.1200/JCO.2010.29.1351") + ".",
    "Treatment time over 53 days (multivariable): local failure HR 1.96 (95% CI 1.34-2.87), p=.0006; locoregional failure HR 1.63 (1.14-2.33), p=.008; colostomy failure HR 1.57 (0.98-2.50), p=.06; overall survival HR 1.09 (0.84-1.40), p=.52. RT duration and RT intensity were not significant.",
    "Conclusion: \"Total treatment time, but not duration of radiation therapy, seems to have a detrimental effect on local failure\"; induction chemotherapy may add to local failure by lengthening total treatment time (paraphrased).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3018356")], tags=["Pooled analysis of randomised trials"])

PARADAC = E("PARADAC: individual-patient-data analysis of RT parameters", "overall treatment time, total dose and gap vs outcome after doublet chemoradiation", [
    "Data from 10 of 13 phase II/III trials (3031 patients, 1987-2008); 1343 patients from 7 trials from 1994 on, all with doublet chemotherapy, analysed with a 3-month landmark. Primary endpoint: locoregional failure.",
    "Rivin del Campo E, Matzinger O, Haustermans K, et al. Pooled Analysis of external-beam RADiotherapy parameters in phase II and phase III trials in radiochemotherapy in Anal Cancer (PARADAC). Eur J Cancer 2019;121:130-143. "
    + PL("Pooled Analysis of external-beam RADiotherapy parameters in phase II and phase III trials in radiochemotherapy in Anal Cancer (PARADAC)", "Rivin del Campo", 2019, pmid=31574418, doi="10.1016/j.ejca.2019.08.022") + ".",
    "Median follow-up 4.1 years. 5-year locoregional failure 22.8%; longer overall treatment time (p=0.03) and larger tumours (p&lt;0.001) predicted more locoregional failure; women had less (HR 0.78, 0.61-0.99). Total dose had no significant association (p=0.937). 5-year progression-free survival 65.7%, overall survival 76.7%; overall treatment time was associated with overall survival (p=0.026).",
    "Conclusion: \"For patients receiving concurrent external-beam doublet chemoradiation a longer OTT seems detrimental to outcome\"; the authors call the analysis exploratory.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6924923")], tags=["Pooled analysis (IPD)"])

# ============================================================== volumes: inguinal

INGUINAL = E("Inguinal relapse when groin irradiation is omitted: meta-analysis (Harrison 2026)", "inguinal relapse after chemoradiation without prophylactic inguinal irradiation, clinically node-negative groins", [
    "Systematic review and meta-analysis of 9 observational studies, 727 patients, 1980-2025 (median follow-up at least 24 months); random-effects model; 2 studies at high risk of bias.",
    "Harrison J, Oke J, Goh V, Muirhead R. A systematic review and meta-analysis of inguinal node relapse risk in anal squamous cell carcinoma following chemoradiotherapy omitting prophylactic inguinal node irradiation. Br J Radiol 2026;99(1188):2520-2528. "
    + PL("A systematic review and meta-analysis of inguinal node relapse risk in anal squamous cell carcinoma following chemoradiotherapy omitting prophylactic inguinal node irradiation", "Harrison", 2026, pmid=42865020, doi="10.1093/bjr/tqag248") + ".",
    "Pooled inguinal relapse: T1 2.2% (95% CI 0.5-8.3); T2 8.7% (5.4-13.7); T1-2 8.0% (6.0-10.6); T3-4 17.3% (12.4-23.7).",
    "Conclusion: \"in selected patients, with T1 tumors or the frail and co-morbid population, it may be appropriate to omit PINI.\"",
], read=[("Oxford Academic full text", "https://academic.oup.com/bjr/article/99/1188/2520/8911839")], tags=["Meta-analysis", "Non-randomised studies"])

INGUINAL_ATLAS = E("Inguinal elective CTV: Mayo atlas (Garda 2020) and its validation (De Luca 2026)", "where involved inguinal nodes lie relative to the femoral vessels", [
    "Garda AE, Navin PJ, Merrell KW, et al. Patterns of inguinal lymph node metastases in anal canal cancer and recommendations for elective clinical target volume (CTV) delineation. Radiother Oncol 2020. "
    + PL("Patterns of inguinal lymph node metastases in anal canal cancer and recommendations for elective clinical target volume (CTV) delineation", "Garda", 2020, pmid=32417349)
    + ": 79 involved nodes in 40 patients; none lay lateral or posterior to the femoral vessels; the AGITG volume covered 68% of nodes anteriorly and 85% medially; 95% coverage needed 30 mm anterior and 26 mm medial margins and a caudal border 14 mm below the inferior pubic symphysis (abstract).",
    "De Luca V, Manfrida S, Barogi N, et al. Inguinal CTV contouring in anal cancer: comparative validation of inguinal lymph nodes contouring guidelines and implications for consensus. Clin Transl Radiat Oncol 2026;58:101130. "
    + PL("Inguinal CTV contouring in anal cancer: comparative validation of inguinal lymph nodes contouring guidelines and implications for consensus", "De Luca", 2026, pmid=41756143, doi="10.1016/j.ctro.2026.101130")
    + ": in 46 node-positive patients (203 inguinal nodes) the Garda volume covered 90% of nodes; 11% lay outside, mainly superolateral and inferior; all borders except the lateral (92.6%) met a 95% threshold.",
    "Conclusion (De Luca, paraphrased): no existing guideline ensures complete inguinal coverage; a future consensus should combine vascular and fascial landmarks and use PET/CT.",
], read=[("QxMD abstract (Garda)", "https://read.qxmd.com/read/32417349/patterns-of-inguinal-lymph-node-metastases-in-anal-canal-cancer-and-recommendations-for-elective-clinical-target-volume-ctv-delineation"),
         ("PMC full text (De Luca)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12933745/")], tags=["Contouring study", "Non-randomised"])

# ============================================================== brachytherapy boost

GEC = E("GEC-ESTRO PDR task force: brachytherapy boost meta-analysis (Annede 2023)", "HDR vs PDR brachytherapy boost", [
    "Meta-analysis of 9 retrospective studies, 481 patients (HDR 219, PDR 262).",
    "Annede P, Ferre M, Kirisits C, et al. Brachytherapy boost in anal canal cancer: a GEC ESTRO PDR task force meta-analysis. Clin Transl Radiat Oncol 2023;39:100589. "
    + PL("Brachytherapy boost in anal canal cancer: a GEC ESTRO PDR task force meta-analysis", "Annede", 2023) + ".",
    "5-year local control HDR 0.86 (95% CI 0.81-0.91) vs PDR 0.83 (0.77-0.89), p=0.62; toxicity-related colostomy 0.04 vs 0.03, p=0.85.",
    "Conclusion (paraphrased): both are well tolerated, effective organ-preserving boosts; optimal HDR dose and fractionation, especially for large tumours, is still being defined.",
], read=[("DOAJ abstract", "https://doaj.org/article/98221b50407b4ee480142c4ef355c311")], tags=["Meta-analysis", "Non-randomised studies", "Abstract only"])

FRAKULLI = E("Brachytherapy boost after chemoradiation: systematic review (Frakulli 2018)", "brachytherapy boost, single-arm outcomes", [
    "10 retrospective studies, 1130 patients; no randomised trials. Boost doses: LDR about 10-40 Gy, PDR 8-25 Gy, HDR 8-12 Gy in 2 fractions.",
    "Frakulli R, Buwenge M, Cammelli S, et al. Brachytherapy boost after chemoradiation in anal cancer: a systematic review. J Contemp Brachytherapy 2018;10(3):246-253. "
    + PL("Brachytherapy boost after chemoradiation in anal cancer: a systematic review", "Frakulli", 2018, doi="10.5114/jcb.2018.76884") + ".",
    "Median 5-year values: local or locoregional control 78.6% (range 70.7-92.0), colostomy-free survival 76.1%, disease-free survival 75.8%, overall survival 69.4%; toxicity-related permanent colostomy 3.7% (2.7-5.3).",
    "Conclusion (paraphrased): outcomes compare well with historical chemoradiation series, but high-level evidence is lacking; trials against no boost and against an external-beam boost are needed.",
], read=[("University of Bologna PDF", "https://cris.unibo.it/retrieve/e1dcb331-35ac-7715-e053-1705fe0a6cc9/2018frakulli.pdf")], tags=["Systematic review", "Non-randomised studies"])

IMRT_NOTE = ("No randomised trial or meta-analysis comparing IMRT with 3D conformal RT was found. The long-term RTOG 0529 report (2022, below) is still the newest prospective IMRT report found. "
             "The ASTRO 2025, ESMO 2021 and UK guidance on technique are on the " + wiki("Anal_canal/Guidelines", "Guidelines page") + " and in the contouring box below.")

# ============================================================== planning guidance (orange boxes after Contouring)

RCR = G("after:Contouring", "UK RCR 2024: VMAT/IMRT guidance and dose fractionation", [
    ("Dose (28 fractions, simultaneous integrated boost):", "T1-2 N0: 50.4 Gy to the anal tumour and 40 Gy to elective nodes. T3-4 or N+: 53.2 Gy to the tumour, involved nodes under 3 cm 50.4 Gy and over 3 cm 53.2 Gy, elective nodes 40 Gy (dose-fractionation book: each \"Grade A\"). Palliation 30 Gy in 10 or 20 Gy in 5 fractions (Grade D).", ""),
    ("Elective volume:", "inguinal, external and internal iliac, obturator and presacral nodes; the lower 50 mm of the mesorectum (the whole mesorectum if involved); ischiorectal fossa only with infiltration more than 5 mm beyond the levators or sphincter. Good-prognosis T1N0 tumours may be treated to the tumour with a margin, without elective nodes, by 3D conformal RT.", ""),
    ("Margins and imaging:", "tumour GTV to CTV 10 mm (early) or 15 mm (locally advanced), covering the whole anal canal; involved nodes 5 mm; CTV to PTV 10 mm (anal) and 5 mm (nodal); daily online imaging suggested, at least CBCT on days 1-5 then weekly.", ""),
    ("Organ-at-risk limits (optimal / mandatory):", "small bowel D200cc under 30 / 35 Gy; femoral heads D50% under 30 / 45 Gy; genitalia D50% under 20 / 35 Gy; bladder D50% under 35 / 45 Gy.", ""),
    ("Chemotherapy:", "mitomycin 12 mg/m2 day 1 with 5-FU 1000 mg/m2/day days 1-4 and 29-32, or capecitabine 825 mg/m2 twice daily on RT days.", ""),
], "The Royal College of Radiologists. National guidance for volumetric-modulated arc therapy (VMAT) or intensity-modulated radiotherapy (IMRT) in anal cancer. May 2024 ("
   + a("https://www.rcr.ac.uk/media/tahena34/rcr-vmat-imrt-anal-guidance-2024-v3.pdf", "PDF") + "); and Radiotherapy dose fractionation, fourth edition, chapter 1: anal cancer ("
   + a("https://www.rcr.ac.uk/media/0sgfjuj4/01-anal-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "PDF") + "). Both read in full; wording paraphrased. The basis of the PLATO trials; reduced-dose schedules are not addressed.")

NOAC = G("after:Contouring", "Nordic (NOAC) 2023: risk-adapted elective CTV", [
    ("Standard elective CTV:", "internal iliac, presacral, mesorectal, superior rectal and inguinal regions plus the whole anal canal; the inguinal region is left out for rectal squamous cancer without anal canal extension; elective nodes may be omitted for perianal T1N0 tumours under 1 cm, pending ACT3.", ""),
    ("Risk-adapted option (only with imaging follow-up):", "external iliac region left out for T1-2N0 and for T1-2N1a with nodes only in mesorectal, superior rectal or presacral regions; posterolateral inguinal area excluded; whole ischiorectal fossa only if tumour extends beyond the levator or external sphincter; cranial border adapted to stage, from the inferior sacroiliac joint (T1-2N0) upwards, default the common iliac bifurcation.", ""),
    ("Margins:", "5-7 mm around pelvic vessels; no dose levels given (deferred to PLATO).", ""),
], "Nilsson MP, Undseth C, Albertsson P, et al. Nordic anal cancer (NOAC) group consensus guidelines for risk-adapted delineation of the elective clinical target volume in anal cancer. Acta Oncol 2023;62(8):897-906. "
   + PL("Nordic anal cancer (NOAC) group consensus guidelines for risk-adapted delineation of the elective clinical target volume in anal cancer", "Nilsson", 2023, doi="10.1080/0284186X.2023.2240490")
   + ". Read in full at " + a("https://www.diva-portal.org/smash/get/diva2:1804469/FULLTEXT01.pdf", "DiVA") + "; paraphrased; ungraded consensus.")

ECOG = G("after:Contouring", "ECOG-ACRIN 2022: early-stage anal cancer, IMRT/IGRT", [
    ("Dose:", "simultaneous integrated boost of 50.4 Gy to the primary PTV and 42 Gy to the nodal PTV in 28 fractions with chemotherapy (T1-2N0).", ""),
    ("Volumes:", "primary CTV = GTV + 10 mm plus the adjacent anal complex; nodal CTV starts from 7 mm around the vessels, then refined by anatomy; PTV margin 5-10 mm.", ""),
    ("Set-up:", "supine frog-leg position with immobilisation, daily image guidance, optional vaginal dilator to spare the genitalia.", ""),
], "Damico N, Meyer J, Das P, et al. ECOG-ACRIN guideline for contouring and treatment of early stage anal cancer using IMRT/IGRT. Pract Radiat Oncol 2022;12(4):335-347. "
   + PL("ECOG-ACRIN guideline for contouring and treatment of early stage anal cancer using IMRT/IGRT", "Damico", 2022, pmid=35717050, doi="10.1016/j.prro.2022.01.015")
   + ". Abstract only (" + a("https://www.sciencedirect.com/science/article/abs/pii/S1879850022000704", "ScienceDirect") + "); written for the EA2182 DECREASE trial setting; ungraded consensus.")

BOXES = [
    (RT, "after:RT_dose_escalation", "Dose de-escalation and escalation: the UK PLATO trials", DOSE_INTRO, [ACT4, ACT5, PRO]),
    (RT, "after:RT_dose_escalation", "Overall treatment time and dose: pooled analyses of trial patients", "", [BENJOSEF, PARADAC]),
    (RT, "after:RT_dose_escalation", "Brachytherapy boost: reviews (no randomised trials found)", "", [GEC, FRAKULLI]),
    (RT, "after:Inguinal_node_photon_boost", "Elective inguinal irradiation: relapse risk and target volume", "", [INGUINAL, INGUINAL_ATLAS]),
    (RT, "after:IMRT", "IMRT: newer evidence", IMRT_NOTE, []),
    (RT, None, None, None, [RCR, NOAC, ECOG]),
]

NAMES = {
    RT: ["PLATO-ACT4 (2025, 3-year)", "PLATO-ACT5 (early results)", "PLATO patient-reported outcomes (2026)",
         "Ben-Josef 2010 treatment time", "PARADAC", "GEC-ESTRO brachytherapy meta-analysis", "Frakulli 2018 review",
         "Harrison 2026 inguinal meta-analysis", "Garda 2020 and De Luca 2026 inguinal CTV",
         "RCR 2024 VMAT/IMRT guidance", "NOAC 2023 elective CTV", "ECOG-ACRIN 2022 contouring"],
}

UNREADABLE = [
    "PLATO-ACT4 3-year primary endpoint: congress and press reports only; the 90% CI, median follow-up and graded late toxicity not read; no full paper found.",
    "PLATO-ACT5: 3-year primary endpoint not reported by December 2026; early results from an abstract and a congress report (patient numbers differ, 463 vs 459).",
    "PLATO-ACT3: primary results not found. EA2182 DECREASE: no results; de-intensified dose in Gy not read.",
    "IMRT vs 3D-CRT and proton therapy: no randomised trial or meta-analysis found; proton trial registry pages could not be read.",
    "REDEL (reduced elective nodal dose, ASTRO 2026): single-arm phase II, left out under the evidence rules.",
]
