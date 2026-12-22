#!/usr/bin/env python3
"""NeoRO additions for emerging benign indications (December 2026, Benign diseases sweep):
- update for the wikibook page Arrythmia (cardiac stereotactic arrhythmia radioablation, STAR)
- new NeoRO pages Benign/COVID-19_pneumonia, Benign/Neurodegenerative_disease and
  Benign/Functional_radiosurgery.

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes B4). Run: cd scripts && python3 gen_benign_cardiac_lowdose.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-22"

# ---------------------------------------------------------------- links
HEART_TOX = wiki("Toxicity/Heart", "Heart toxicity")
TG101 = wiki("Toxicity/AAPM_TG101", "AAPM TG-101")
LUNG_TOX = wiki("Toxicity/Lung", "Lung toxicity")
EPILEPSY = wiki("Epilepsy", "Epilepsy")
TN = wiki("CNS/Trigeminal_neuralgia", "Trigeminal neuralgia")
CLUSTER = wiki("CNS/Cluster_Headaches", "Chronic cluster headaches")
SPHENO = wiki("CNS/Sphenopalatine_neuralgia", "Sphenopalatine neuralgia")
AVM = wiki("CNS/Arteriovenous_malformation", "Arteriovenous malformation")
MS = wiki("Benign/Multiple_sclerosis", "Multiple sclerosis")
BENIGN = wiki("Benign", "Benign diseases")
ARR = wiki("Arrythmia", "Arrhythmia")

COVID = "Benign/COVID-19_pneumonia"
NEURO = "Benign/Neurodegenerative_disease"
FUNC = "Benign/Functional_radiosurgery"


# ================================================================ 1. Arrhythmia (existing page)

def arrhythmia():
    overview = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Consensus, not guidelines:</b> the EHRA/HRS clinical consensus statement (Europace 2024/2025) advises considering STAR for ventricular tachycardia (VT) refractory to antiarrhythmic drugs within an approved investigational trial, and says STAR "may be appropriate" with institutional approval after failed drugs and catheter ablation, or when mechanical valves or left ventricular thrombus rule out catheter ablation. It states that it is not a guideline. NeoRO found no STAR recommendation in the 2022 ESC guideline on ventricular arrhythmias, so no ESC class or level is given here.</li>
<li><b>Dose:</b> the consensus statement notes that a single fraction of 25 Gy has been used in all reports; the STOPSTORM.eu planning consensus did not endorse doses above 30 Gy.</li>
<li><b>Randomised evidence:</b> one small Czech randomised trial (STAR-VT, 22 patients, conference abstract only) compared STAR with repeat radiofrequency catheter ablation: VT recurrence was not significantly different (p=0.08), but repeat ablation for VT was more frequent after STAR (p=0.02), and the authors concluded that these patients still benefit more from repeat catheter ablation. Larger randomised trials (RADIATE-VT, CARA-VT) are ongoing.</li>
<li><b>Meta-analyses:</b> pooled prospective and observational data show large falls in VT burden (rate ratio for VT episodes after vs before 0.10) with treatment-related grade 3 or worse events within 90 days in about 10% and 1-year survival of about 72-73%, in very sick patients with heart failure. These are before-and-after comparisons, not comparisons with another treatment.</li>
<li><b>Atrial fibrillation:</b> only one prospective phase II trial (18 treated patients) was found; there are no randomised trials.</li>
</ul>""")

    ehra = G("top", "EHRA/HRS clinical consensus statement 2024/2025: stereotactic arrhythmia radioablation for VT", [
        ("Status and grading", "A clinical consensus statement, explicitly \"not intended as a guideline\". Statements are graded \"Advice TO DO\", \"May be appropriate TO DO\", \"Advice NOT TO DO\" or \"Areas of uncertainty\", with strength given as \"Strong consensus\" (more than 90% of the working group) or \"Consensus\" (more than 70%). The strength for each statement below was not recorded.", ""),
        ("Patient selection", "\"It is advised to consider STAR in the context of an approved investigational trial for patients with VT refractory to AAD\".", "Advice TO DO"),
        ("Outside a trial", "\"STAR may be appropriate with appropriate institutional approval after failure of AAD treatment\" (in the full text: after catheter ablation by experienced operators has been attempted).", "May be appropriate TO DO"),
        ("When catheter ablation is not possible", "\"STAR may be appropriate if mechanical valves or LV thrombi preclude conventional catheter ablation\".", "May be appropriate TO DO"),
        ("End-stage heart failure", "\"It is unknown whether STAR is appropriate in patients with terminal end-stage heart failure\".", "Area of uncertainty"),
        ("Target definition", "\"It is advised to incorporate invasive mapping data relevant to the arrhythmia for the determination of CardTV-EP\". \"It is not advised to deliver STAR only based on LGE-CMR in patients with non-ischaemic fibrosis.\" \"It may be appropriate to deliver STAR to limited scar areas based on LGE-CMR in patients with prior MI.\" \"The reliability of ECGI only for defining the CardTV-EP is not known.\"", "Advice TO DO; Advice NOT TO DO; May be appropriate TO DO; Area of uncertainty (in that order)"),
        ("Margins", "\"For the radiation oncologist, it is advised to avoid unnecessary safety margins that include viable, functioning myocardium\".", "Advice TO DO"),
        ("Team", "A multidisciplinary team is advised: electrophysiologist, radiation oncologist, heart failure specialist, cardiac imaging specialist and cardiac surgeon.", ""),
        ("Dose and constraints", "\"In all reports, a single fraction of 25 Gy has been applied.\" The safety section quotes conventional single-fraction SBRT limits from TG-101: heart V16Gy &lt;15 cc and maximum heart dose &lt;22 Gy (see " + TG101 + ").", ""),
        ("ESC 2022", "NeoRO did not find any STAR recommendation in the 2022 ESC guideline for ventricular arrhythmias and the prevention of sudden cardiac death (Zeppenfeld K et al. Eur Heart J 2022;43:3997-4126, " + doi("10.1093/eurheartj/ehac262") + "); its full text was not read, so no ESC class or level is given.", ""),
    ], "From: Zeppenfeld K, Rademaker R, Al-Ahmad A, Carbucicchio C, De Chillou C, Cvek J, Ebert M, Ho G, Kautzner J, Lambiase P, Merino JL, Lloyd M, Misra S, Pruvot E, Sapp J, Schiappacasse L, Sramko M, Stevenson WG, Zei PC, Wichterle D, Chrispin J, Herrera Siklody C, Neuwirth R, Pelargonio G, Reichlin T, Robinson C, Tondo C. Patient selection, ventricular tachycardia substrate delineation, and data transfer for stereotactic arrhythmia radioablation: a clinical consensus statement of the European Heart Rhythm Association of the European Society of Cardiology and the Heart Rhythm Society. Europace 2024 (online 23 Aug); 27(4):euae214 ("
       + doi("10.1093/europace/euae214") + ", " + pm(39177652) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12041921/", "full text (PMC)")
       + ". Quoted statements are verbatim; the rest is summarised in NeoRO's words. No stand-alone HRS position statement on STAR was found.")

    plan = G("top", "STOPSTORM.eu 2024: treatment planning benchmark and consensus statement for STAR", [
        ("Method", "Two-round vote on a 5-point Likert scale: strong agreement 80% or more, moderate agreement 66% or more, no agreement below 66%.", ""),
        ("Prescription", "25 Gy in a single fraction, prescribed, recorded and reported according to ICRU 91 (listed as strong agreement; the discussion calls it moderate).", "Strong agreement"),
        ("Treatment time", "As short as possible (95% agreement).", "Strong agreement"),
        ("Target coverage vs organs at risk", "The PTV coverage trade-off should favour sparing of organs at risk according to established single-fraction limits (100% agreement). Coronary artery and valve limits should be individualised (100%), but there was no agreement on specific values. Density override for artefacts was agreed.", "Strong agreement"),
        ("No agreement", "Dose inhomogeneity (doses above 30 Gy not endorsed; if present, they should be confined to the target, away from the PTV margin and organs at risk); beam energy of 6 MV or less (65%); an ICD lead limit of 15 Gy (60%); plan complexity.", "No agreement"),
        ("Benchmark set-up", "The benchmark used an isotropic 5 mm PTV margin. Motion management approaches described: 4D-CT internal target volume, robotic tracking and MR gating.", ""),
    ], "From: Trojani V, Grehn M, Botti A, et al. Refining treatment planning in STereotactic Arrhythmia Radioablation (STAR): benchmark results and consensus statement from the STOPSTORM.eu consortium. Int J Radiat Oncol Biol Phys 2024 (pre-proof; volume and pages not shown) ("
       + doi("10.1016/j.ijrobp.2024.07.2331") + "). Read at: " + a("https://boris.unibe.ch/199630/1/1-s2.0-S0360301624031717-main.pdf", "full text (University of Bern)")
       + ". Summarised in NeoRO's words.")

    starvt = E("STAR-VT (Czech Republic: IKEM Prague, FN Ostrava, Trinec; NCT04612140)",
               "STAR vs repeat radiofrequency catheter ablation for recurrent VT in structural heart disease", [
        "Randomised 1:1. Drug-refractory VT related to structural heart disease after at least one failed radiofrequency catheter ablation at an expert centre. Recruitment June 2020 - July 2025; 22 patients (11 vs 11), \"much lower than expected\". Baseline: 77% male, age 67 +/- 11 years, 27% ischaemic cardiomyopathy, LVEF 29 +/- 6%, 3.1 +/- 1.3 previous ablations.",
        "STAR: 25 Gy in 1 fraction with CyberKnife, target taken from the CARTO 3 substrate map co-registered to the planning CT. Comparator: repeat catheter ablation.",
        "Haskova J, Wichterle D, Peichl P, Knybel L, Neuwirth R, Jiravsky O, Sramko M, Cvek J, Kautzner J. STAR VT randomized trial comparing stereotactic ablative radiosurgery for recurrent VT with repeated radiofrequency ablation in patients with structural heart disease. 22nd Czech-Slovak Arrhythmia Symposium (presentation 150); also an abstract in Heart Rhythm 2025 (CE-499648-002), which could not be read. Follow-up 18 +/- 12 months.",
        ("Outcomes (STAR vs repeat ablation):", [
            "VT recurrence higher after STAR, not significant (p=0.08).",
            "Repeat ablation for VT more frequent after STAR (p=0.02).",
            "Crossovers: 8 from STAR to catheter ablation vs 2 the other way.",
            "Whole cohort: 3 heart transplants, 3 left ventricular assist devices and 11 deaths from progressive heart failure.",
        ]),
        "Toxicity: not reported in the abstract.",
        "Conclusion: patients with VT related to structural heart disease that recurs after several catheter ablations \"still benefit more from repeated RFCA compared to STAR\".",
    ], read=[("abstract (Czech Society of Cardiology)", "https://www.kardio-cz.cz/22-arytmologicke-sympozium/sjezd.php?p=read_abstrakt_program&idabstrakta=18&lang=en")],
       tags=["Randomised", "Congress report only", "Abstract only"])

    ongoing = E("Ongoing randomised trials", "STAR vs catheter ablation, and STAR dose de-escalation", [
        "RADIATE-VT (NCT05765175): STAR (Varian cardiac radioablation platform) vs repeat catheter ablation, international and multicentre, enrolling.",
        "CARA-VT (NCT05047198): STAR vs catheter ablation, ongoing.",
        "NCT06743789 (Weill Cornell): randomised phase I/II dose de-escalation, single fractions of 20, 15 or 10 Gy vs a 3-fraction arm, ongoing. Non-randomised dose studies: STAR-VT (NCT05258422), phase II at 20 Gy; DEFT-STAR (NCT05594368), dose escalation.",
        "Sources: ASTRO 2025 news release (below) and Gregucci F, Ng J, Cheung JW, et al. Stereotactic arrhythmia radioablation: radiobiology, clinical evidence, and emerging applications. Front Oncol 2026;16:1953364 (" + doi("10.3389/fonc.2026.1953364") + ", " + pm(43005838) + ").",
    ], read=[("Gregucci 2026 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13746432"),
             ("ASTRO news release", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/radiation-therapy-shows-promise-for-patients-with-severe-heart-rhythm-disorder")],
       tags=["Ongoing", "Secondary source only"])

    miszczyk = E("Miszczyk 2025 meta-analysis (STOPSTORM.eu)", "STAR for VT, prospective trials only", [
        "Systematic review and meta-analysis of 10 prospective trials, 82 patients, 2016-2022.",
        "Miszczyk M, Hoeksema WF, Kuna K, Blamek S, Cuculich PS, Grehn M, Molon G, Nowicka Z, van der Ree MH, Robinson CG, Sajdok M, Verhoeff JJC, Postema PG, Blanck O. Stereotactic arrhythmia radioablation (STAR) - a systematic review and meta-analysis of prospective trials on behalf of the STOPSTORM.eu consortium. Heart Rhythm 2025;22(1):80-89. " + doi("10.1016/j.hrthm.2024.07.029") + ".",
        ("Findings (pooled proportions, 95% CI):", [
            "Treatment-related grade 3 or worse adverse events within 90 days: 0.10 (0.04-0.2).",
            "VT burden reduction (63 evaluable): 95% or more in 0.61 (0.45-0.74); 75% or more in 0.80 (0.62-0.91); 50% or more in 0.9 (0.77-0.96).",
            "1-year overall survival 0.73 (0.61-0.83) (n=81), that is about 27% mortality at 1 year.",
            "1-year freedom from VT recurrence 0.30 (0.16-0.49) (n=61); 1-year recurrence-free survival 0.21 (0.08-0.46) (n=60).",
        ]),
    ], read=[("abstract (Washington University)", "https://profiles.wustl.edu/en/publications/stereotactic-arrhythmia-radioablation-stara-systematic-review-and/")],
       tags=["Meta-analysis of non-randomised prospective trials", "Abstract only"])

    gupta = E("Gupta 2024 systematic review and meta-analysis (Europace)", "STAR for refractory VT in structural heart disease, patients as their own controls", [
        "Systematic review with random-effects meta-analysis of pooled rate ratios (after vs before STAR): 23 studies, 2017-2024, 225 patients; median follow-up 5.8-28 months across studies.",
        "Gupta A, Sattar Z, Chaaban N, Ranka S, Carlson C, Sami F, Robinson CG, Cuculich PS, Sheldon SH, Reddy M, Akhavan D, Noheria A. Stereotactic cardiac radiotherapy for refractory ventricular tachycardia in structural heart disease patients: a systematic review. Europace 2024;27(1):euae305. " + doi("10.1093/europace/euae305") + ", " + pm(39716963) + ".",
        ("Findings (rate ratio after vs before, 95% CI):", [
            "VT episodes 0.10 (0.06-0.16); antitachycardia pacing 0.09 (0.05-0.15); ICD shocks 0.09 (0.05-0.17).",
            "Overall survival at 3, 12 and 24 months: 0.86 (0.80-0.90), 0.72 (0.65-0.78) and 0.57 (0.47-0.67).",
        ]),
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11780863")],
       tags=["Meta-analysis of non-randomised studies"])

    shah = E("Shah 2025 narrative review and exploratory pooled analysis", "STAR for refractory VT: outcomes and toxicity", [
        "86 studies (49 case reports, 18 series, 7 trials, 12 preclinical studies); 349 patients, 89% male.",
        "Shah KD, Chang C-W, Tian S, Patel P, Qiu R, Roper J, Zhou J, Tian Z, Yang X. Stereotactic arrhythmia radioablation for refractory ventricular tachycardia: a narrative review and exploratory pooled analysis of clinical outcomes and toxicity. 2025 (arXiv 2501.18872; PMC11838787; journal details not shown).",
        "Mortality 16% (95% CI 11-20%) at 6 months and 33% (27-38%) at 12 months. VT burden reduction at 6 months 75% (73-77%), with very high heterogeneity (I<sup>2</sup> 98.8%). Grade 3 or worse acute toxicity 7% (4-10%), heart failure being the commonest. Outcomes were better in younger patients, non-ischaemic cardiomyopathy and higher LVEF.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11838787/")],
       tags=["Exploratory pooled analysis, mostly case reports (not level 1)", "Preprint; journal not shown"])

    volpato = E("Volpato 2022 systematic review", "STAR for VT: safety and efficacy", [
        "10 studies, 80 patients; meta-analysis not possible because of heterogeneity, so the synthesis is qualitative only.",
        "Volpato G, Compagnucci P, Cipolletta L, et al. Safety and efficacy of stereotactic arrhythmia radioablation for the treatment of ventricular tachycardia: a systematic review. Front Cardiovasc Med 2022;9:870001. " + doi("10.3389/fcvm.2022.870001") + ", " + pm(36072869) + ".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9441659")],
       tags=["Systematic review without meta-analysis"])

    stopstorm = E("STOPSTORM.eu registry (28 European centres)", "STAR for refractory VT, planned interim analysis", [
        "Prospective international multicentre registry, 193 patients. Mean age 68 +/- 9 years, 88% male, 53% non-ischaemic cardiomyopathy. Median dose 25 Gy (IQR 25-25) in a single fraction. Median follow-up 19 months.",
        "van der Pol LHG, Tomasik B, Hoeksema WF, Mandija S, Miszczyk M, Grehn M, ... Blanck O, Fast MF. Stereotactic arrhythmia radioablation for refractory ventricular tachycardia: the STOPSTORM.eu study. Eur Heart J 2026; ehag338 (advance article). " + doi("10.1093/eurheartj/ehag338") + ".",
        ("Outcomes:", [
            "Primary efficacy endpoint, change in sustained VT burden in the 6 months before vs after STAR: median reduction 80% (107 patients evaluable with at least 6 months of follow-up).",
            "72% of patients alive at 6 months were free from ICD shocks. Overall survival at 12 months 77%.",
        ]),
        "Safety: 12 serious adverse events possibly or probably related to treatment in the full cohort (pericardial effusion, coronary events, early post-treatment ventricular arrhythmia). The press release reports no treatment-related deaths.",
    ], read=[("abstract (Eur Heart J)", "https://academic.oup.com/eurheartj/advance-article/doi/10.1093/eurheartj/ehag338/8659376"),
             ("press release (idw)", "https://idw-online.de/en/news869813")],
       tags=["Prospective registry, non-randomised (not level 1)"])

    encore = E("ENCORE-VT (Washington University, St Louis)", "electrophysiology-guided noninvasive cardiac radioablation for VT", [
        "Prospective phase I/II, 19 patients (17 VT, 2 PVC-related cardiomyopathy); 25 Gy in 1 fraction; median beam-on time 15.3 minutes; median follow-up 13 months.",
        "Robinson CG, Samson PP, Moore KMS, et al., Cuculich PS. Phase I/II trial of electrophysiology-guided noninvasive cardiac radioablation for ventricular tachycardia. Circulation 2019;139(3):313-321. " + doi("10.1161/CIRCULATIONAHA.118.038261") + ", " + pm(30586734) + ".",
        ("Outcomes:", [
            "VT episodes: median 119 (range 4-292) before vs 3 (0-31) after, p&lt;0.001; reduction in 17/18 evaluable patients (94%), 75% or greater reduction in 89%.",
            "Overall survival 89% at 6 months and 72% at 12 months. Use of two antiarrhythmic drugs fell from 59% to 12% (p=0.008).",
        ]),
        "Toxicity: treatment-related grade 3 serious adverse events within 90 days in 2/19 (10.5%); no grade 4; pericardial effusion in 5 (28%); grade 2 pneumonitis in 2 (11.1%).",
        "Longer-term results (ASTRO 2019 abstract, read only in a news release): effect persisted beyond 2 years in 78%; overall survival 74% at 1 year and 52% at 2 years; 9 deaths (6 cardiac); late serious events after 2 years: 2 pericardial effusions and 1 gastro-pericardial fistula needing surgery.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/6331281"),
             ("long-term results, news release (EurekAlert)", "https://www.eurekalert.org/news-releases/743053")],
       tags=["Prospective phase I/II (not level 1)", "Long-term data: news report only"])

    raventa = E("RAVENTA (Germany, multicentre, multiplatform; NCT03867747)", "STAR feasibility trial for refractory VT", [
        "Interim analysis: 5 patients at 3 centres, 25 Gy; primary endpoint a treatment-related grade 3 or worse complication rate of 5% or less within 30 days. 3/5 had fewer VT episodes; 1 death at 6 weeks (cardiogenic shock). Krug D, Zaman A, Eidinger L, et al., Blanck O. Radiosurgery for ventricular tachycardia (RAVENTA): interim analysis of a multicenter multiplatform feasibility trial. Strahlenther Onkol 2023. " + doi("10.1007/s00066-023-02091-9") + ".",
        "Final results (abstract only): 20 patients at 6 centres, November 2019 - October 2023; 11 non-ischaemic cardiomyopathy; median LVEF 31.5%; 25 Gy in all; median CTV 16.5 ml, PTV 74.8 ml. Of 15 reaching 1 year, 14 were VT-free and 10 needed no further intervention. Local efficacy (freedom from the index VT) 73.7% (14/19). 3 deaths, 2 heart transplants; 6 further ablations or sympathectomies. 37 serious adverse events, all but one not possibly treatment-related; pneumonitis in 5/18 and pericardial effusion in 2/18 at 3 months. Blanck O, Zaman A, Krug D, et al., Tilz RR. EP Europace 2025 (supplement abstract). " + doi("10.1093/europace/euaf085.771") + ".",
    ], read=[("interim, full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10245341/"),
             ("final, abstract (ESC 365)", "https://esc365.escardio.org/journal/85926")],
       tags=["Prospective feasibility trial (not level 1)", "Final results: abstract only"])

    washu = E("Washington University (Jiang; ASTRO 2025 abstract 247)", "STAR vs repeat catheter ablation for high-risk refractory VT, 3-year outcomes", [
        "Retrospective single-centre comparison, 2015-2018: 43 patients (STAR 22, repeat catheter ablation 21). STAR given in a single fraction (dose not stated in the release).",
        "Jiang S et al. Int J Radiat Oncol Biol Phys 2025 (ASTRO abstract 247; journal page not readable).",
        "Median time to persistent VT or ICD shock 8.2 vs 9.7 months (p=0.95). Median overall survival 28.2 vs 12.2 months (not significant); 1-year 73% vs 58%, 3-year 45% vs 45%.",
        "Serious adverse events needing hospital admission within 1 year: 2 (9%) after STAR vs 8 (38%) after catheter ablation, median onset 10 months vs 6 days; 4 catheter ablation patients died within 1 month after a treatment-related adverse event.",
    ], read=[("ASTRO news release", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/radiation-therapy-shows-promise-for-patients-with-severe-heart-rhythm-disorder")],
       tags=["Retrospective comparison (not level 1)", "News report only"])

    af = E("Di Monaco 2023 (Italy)", "linear accelerator STAR for paroxysmal atrial fibrillation in elderly patients", [
        "Prospective phase II: 20 enrolled, 18 treated; 25 Gy in 1 fraction to the pulmonary vein antra, delivered in 3 minutes; median follow-up 16 months (12-23).",
        "Di Monaco A, Gregucci F, Bonaparte I, et al., Grimaldi M. Linear accelerator-based stereotactic arrhythmia radioablation for paroxysmal atrial fibrillation in elderly: a prospective phase II trial. Europace 2023;25(12):euad344. " + doi("10.1093/europace/euad344") + ", " + pm(37988294) + ".",
        "AF episodes on 15-day Holter: median 8 before treatment; incidence rate ratio vs baseline 0.18 at 1 month, 0.18 at 3 months, 0.13 at 6 months and 0.07 at 12 months (all P&lt;0.001); 7 patients arrhythmia-free. EQ-VAS score 48 +/- 15 before vs 75 +/- 15 after (P&lt;0.001).",
        "Toxicity: no acute toxicity above grade 3; grade 1 oesophagitis in 5; asymptomatic grade 1 pericardial effusion in 8; 1 torsade de pointes treated with cardioversion and an ICD.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10700012/")],
       tags=["Prospective phase II, single arm (not level 1)"])

    write("Arrythmia",
          "Arrhythmia: EHRA/HRS 2024/25 STAR consensus and STOPSTORM.eu planning consensus; Czech STAR-VT randomised trial (abstract); meta-analyses (Miszczyk 2025, Gupta 2024) and reviews; STOPSTORM.eu registry, ENCORE-VT, RAVENTA; AF phase II; ongoing RCTs",
          D, [
              overview, ehra, plan,
              S("top", "Randomised evidence: STAR vs catheter ablation", [starvt, ongoing],
                intro="A 2026 review (Samala SK et al. Heart Rhythm O2 2026;7(9):1809-1829, " + doi("10.1016/j.hroo.2026.06.011") + ") states that no randomised trial comparing STAR with other treatments has been completed; the Czech trial below has been presented only as an abstract."),
              S("top", "Meta-analyses and systematic reviews", [miszczyk, gupta, shah, volpato],
                intro="All pool single-arm or before-and-after data; none compares STAR with another treatment."),
              S("top", "Prospective cohorts and phase I/II trials (best evidence before randomised data)", [stopstorm, encore, raventa, washu],
                intro="Other small prospective series (SMART-VT, STARNL-1, STRA-MI-VT) are listed in the Samala 2026 review table and were not read directly. For cardiac dose tolerance see " + HEART_TOX + "."),
              S("top", "Atrial fibrillation", [af],
                intro="The Gregucci 2026 review states that there are no randomised trials of radioablation for atrial fibrillation."),
          ])


# ================================================================ 2. COVID-19 pneumonia (new page)

def covid():
    papa = E("Basel (Papachristofilou 2021; NCT04598581)", "whole-lung low-dose RT vs sham in ventilated patients with severe COVID-19 pneumonia", [
        "Randomised, double-blind phase II, University Hospital Basel. 22 mechanically ventilated ICU patients, 1:1: whole-lung LDRT (n=11) vs sham irradiation (n=11). 1 Gy in a single fraction (10 MV, prescribed at Dmax; estimated mean lung dose 0.8 Gy), about 60 seconds beam-on.",
        "Papachristofilou A, Finazzi T, Blum A, Zehnder T, Zellweger N, Lustenberger J, Bauer T, Dott C, Avcu Y, Kohler G, Zimmermann F, Pargger H, Siegemund M. Low dose radiation therapy for severe COVID-19 pneumonia: a randomized double-blind study. Int J Radiat Oncol Biol Phys 2021 (volume and pages not shown in the pre-proof). " + doi("10.1016/j.ijrobp.2021.02.054") + ", " + pm(33677049) + ". Median follow-up 45 days.",
        ("Outcomes (LDRT vs sham):", [
            "Primary, ventilator-free days at day 15: median 0 (0-9) vs 0 (0-13); difference 0 days (95% CI -4.0 to +2.0), p=1.00.",
            "28-day survival 63.6% in both arms (p=0.69); 15-day survival 72.7% vs 63.6%. 11 deaths (6 LDRT, 5 sham).",
            "Lymphocyte nadir fell by 66% vs 10% (p&lt;0.01). No difference in CRP (p=0.85), ferritin (p=0.59) or 24-hour change in PaO2/FiO2 (+5 vs +9, p=0.49).",
        ]),
        "Toxicity: no notable acute adverse events.",
        "Conclusion: \"whole-lung LDRT failed to improve clinical outcomes\"; the authors see no role for routine LDRT in ventilated patients.",
    ], read=[("pre-proof full text (DEGRO)", "https://www.degro.org/wp-content/uploads/2021/03/20210311-Studie-Baseler-AG-zu-Bestrahlung-von-Corona-Patienten-PIIS036030162100239X.pdf")],
       tags=["Randomised phase II, double-blind, sham-controlled"])

    dinakar = E("SVIMS Tirupati, India (Dinakar 2023; CTRI/2021/06/034001)", "low-dose lung RT plus standard care vs standard care alone in mild to moderate COVID-19 ARDS", [
        "Single-centre, randomised 1:1, open-label (phase not stated), June - September 2021. 65 patients (33 LDRT plus standard care, 32 standard care), age 40 or over, mild to moderate ARDS (PaO2/FiO2 100-300). LDRT 0.5 Gy in a single fraction to both lungs (6 MV, 3 fields).",
        "Dinakar K, Jakka MK, Vemannagari PKR, Mohan A, Subramanian BV, Bodagala VD, Bhuma V, Das P, Bonala SR, Vutukuru VR. Efficacy of low-dose lung radiotherapy in the management of COVID-19 patients: a randomised, open-label study. Br J Radiol 2023;96(1152):20230022. " + doi("10.1259/bjr.20230022") + ", " + pm(37751170) + ".",
        ("Outcomes (LDRT vs standard care):", [
            "Primary composite (progression to PaO2/FiO2 below 100, or death, within 28 days): 5/33 (15.2%) vs 12/32 (37.5%); OR 0.29 (95% CI 0.09-0.97), p=0.04.",
            "Deaths 4 vs 5; mechanical ventilation 3 vs 5 (p=0.42).",
            "Mean FiO2 at day 3 0.46 vs 0.62 (p=0.007), not different at days 7 and 14. Respiratory support after enrolment median 4 vs 5 days (p=0.028).",
        ]),
        "Toxicity: no acute radiation toxicity.",
        "Conclusion: \"LDRT reduced the number of patients with unfavourable outcome at 28 days\". The trial was small and open-label, the confidence interval is wide, and 11 patients left hospital against advice (analysed by intention to treat).",
    ], read=[("full text (BJR)", "https://academic.oup.com/bjr/article/96/1152/20230022/7498995")],
       tags=["Randomised, open-label, single centre"])

    impact = E("IMpaCt-RT (AIIMS Patna, India; Singh 2022), interim analysis", "low-dose pulmonary RT plus standard care vs standard care in moderate COVID-19 pneumonia", [
        "Randomised 1:1, open (CT scored blind), May - August 2021. 13 patients at interim analysis (7 RT, 6 standard care) out of 68 screened, because few consented. 0.7 Gy in a single fraction to both lungs.",
        "Singh P, Mandal A, Singh D, et al., Ranjan A. Interim analysis of impact of adding low dose pulmonary radiotherapy to moderate COVID-19 pneumonia patients: IMpaCt-RT study. Front Oncol 2022;12:822902. " + doi("10.3389/fonc.2022.822902") + ".",
        "Primary endpoint (progression from moderate to severe disease on NEWS-2): no significant difference at day 3 (p=0.360), day 7 (p=0.617) or day 14 (p=0.506). SpO2/FiO2 (p=0.028) and FiO2 (p=0.042) better at day 3 only. CT score not different.",
        "Toxicity: no acute radiation toxicity. 1 death in the RT arm (mucormycosis) and 1 in the control arm (sudden cardiac death).",
    ], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2022.822902/pdf")],
       tags=["Randomised, interim analysis, underpowered"])

    kolah = E("Kolahdouzan 2022 systematic review and meta-analysis (IJROBP)", "low-dose whole-lung irradiation for COVID-19 pneumonia", [
        "10 studies in the systematic review; 6 had control groups (115 irradiated vs 98 controls); 2 were counted as randomised (Papachristofilou; Ganesan, whose interim report has no analysed control group).",
        "Kolahdouzan K, Chavoshi M, Bayani R, Mousavi Darzikolaee N. Low-dose whole lung irradiation for treatment of COVID-19 pneumonia: a systematic review and meta-analysis. Int J Radiat Oncol Biol Phys 2022;113(5):946-959. " + doi("10.1016/j.ijrobp.2022.04.043") + ", " + pm(35537577) + ".",
        ("Findings:", [
            "Day-28 overall survival with whole-lung irradiation 74% (95% CI 61-87%; I<sup>2</sup> 76.11%).",
            "Overall survival vs control: HR 0.85 (95% CI 0.46-1.57; I<sup>2</sup> 0%; 5 studies).",
            "Intubation-free days at day 15: mean difference +1.87 days (95% CI -0.02 to 3.76; I<sup>2</sup> 0%; 4 studies).",
        ]),
        "Conclusion: \"Currently, we cannot recommend routine use of WLI for the treatment of patients with moderate-to-severe COVID-19.\"",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9077801/")],
       tags=["Meta-analysis, mostly non-randomised studies"])

    yadav = E("Yadav and Sapra 2025 systematic review and meta-analysis (Clin Transl Sci)", "LDRT (0.5-1.5 Gy) plus standard treatment vs standard treatment alone", [
        "Yadav U, Sapra BK. A systematic review and meta-analysis of low dose radiation therapy for COVID-19 pneumonia: learnings of 4 years since pandemic. Clin Transl Sci 2025 (issue 2). " + doi("10.1111/cts.70137") + " (PMC11815568).",
        "As summarised in the abstract (no pooled figures were read): adding LDRT \"resulted in significantly higher odds of survival than control cohort\", but \"among critical and/or mechanically ventilated patients, LDRT did not show any promising outcomes over the control group\". The analysis pools mostly non-randomised studies.",
    ], read=[("abstract summary (CiteDrive)", "https://www.citedrive.com/en/discovery/a-systematic-review-and-metaanalysis-of-low-dose-radiation-therapy-for-scpcovidscp19-pneumonia-learnings-of-4-years-since-pandemic")],
       tags=["Meta-analysis, mostly non-randomised studies", "Abstract only"])

    pandey = E("Pandey 2022 systematic review (F1000Research)", "effectiveness of LDRT in COVID-19", [
        "4 studies, 61 patients (1 randomised trial).",
        "Pandey SR, Adhikari Yadav S, Gautam S, et al. Effectiveness of low-dose radiation therapy in COVID-19 patients globally: a systematic review. F1000Research 2022;11:62. " + doi("10.12688/f1000research.74558.1") + ", " + pm(35186275) + ".",
        "Conclusion: \"This systematic review does not support mortality benefit, clinical course improvement, or imaging changes with LDRT.\"",
    ], read=[("full text (F1000Research)", "https://f1000research.com/articles/11-62/v1")],
       tags=["Systematic review without meta-analysis"])

    ganesan = E("Ganesan 2021 (India)", "whole-lung irradiation, interim report of a planned randomised phase II trial", [
        "Planned 1:2 randomisation of 51 patients, but only the 25 irradiated patients were reported (8 controls not analysed), so the report is uncontrolled. 0.5 Gy in a single fraction to both lungs.",
        "Ganesan G, Ponniah S, Sundaram V, et al. Whole lung irradiation as a novel treatment for COVID-19: interim results of an ongoing phase 2 trial in India. Radiother Oncol 2021;163:83-90. " + doi("10.1016/j.radonc.2021.08.001") + ", " + pm(34391759) + ".",
        "SpO2/FiO2 ratio median 200 before vs 314 at day 2, 376 at day 3 and 488 at day 7 (p&lt;0.001); oxygen need 6 L/min falling to 0 by day 7; 22/25 (88%) discharged within 10 days; 3 (12%) died. No significant acute toxicity.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8359565")],
       tags=["Single-arm interim report (not level 1)"])

    tehran = E("Tehran (Mousavi Darzikolaee 2021)", "1 Gy whole-lung irradiation vs no irradiation in severe COVID-19 pneumonia", [
        "Non-randomised controlled trial, 11 vs 11 ICU patients, 1 Gy (18 MV, AP-PA).",
        "Mousavi Darzikolaee N, Kolahdouzan K, et al., Aghili M. Low-dose whole-lung irradiation in severe COVID-19 pneumonia: a controlled clinical trial. J Med Radiat Sci 2021;68(4):396-406. " + doi("10.1002/jmrs.542") + ", " + pm(34416084) + ".",
        "Final chest X-ray score 8.7 vs 12.3 (P=0.016), but the change from baseline was not significant (P=0.085). 28-day survival 32% vs 11%, log-rank P=0.48.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8427095")],
       tags=["Non-randomised controlled (not level 1)"])

    ipacovid = E("SEOR-GICOR IPACOVID (Spain; Arenas 2023)", "0.5 Gy lung LDRT in frail elderly patients vs matched controls", [
        "Comparative cohort trial in frail patients (mean age 85): 50 treated with LDRT (0.5 Gy in a single fraction) vs 50 matched retrospective controls.",
        "Arenas M, Pique B, Torres-Royo L, et al. Strahlenther Onkol 2023. " + doi("10.1007/s00066-023-02067-9") + ", " + pm(37000224) + ".",
        "Primary endpoint (PaO2/FiO2 at 48 hours) not met. COVID-19 death at 1 month 30% vs 48% (p=0.10); adjusted OR for COVID-19 mortality 0.302 (95% CI 0.106-0.859), p=0.025; overall survival log-rank p=0.027. No acute radiation adverse events.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10064634")],
       tags=["Non-randomised, matched historical controls (not level 1)"])

    rtmx = E("RTMX-20 (Mexico; Ortiz 2022; NCT04534790)", "1 Gy lung LDRT vs matched controls", [
        "Matched prospective comparative cohort; the authors state \"we could not conduct a randomized study\". 31 irradiated (1 Gy in a single fraction) vs 29 controls.",
        "Ortiz CS, Hernandez D, et al., Olmos A. Radiother Oncol 2022;166:133-136. " + doi("10.1016/j.radonc.2021.11.013") + ".",
        "Mortality 27.5% vs 58.6% (the p value is reported inconsistently as 0.05 and 0.024). The groups were imbalanced at baseline (obesity 13.8% vs 51.7%).",
    ], read=[("ScienceDirect", "https://www.sciencedirect.com/science/article/pii/S016781402109006X")],
       tags=["Non-randomised (not level 1)"])

    lowrad = E("LOWRAD-Cov19 (Spain; Sanmamed 2022), final results", "1 Gy whole-lung LDRT, single arm", [
        "Prospective phase I-II, single arm, 41 patients, 1 Gy in a single fraction. Median follow-up 60 days.",
        "Sanmamed N, et al. Radiother Oncol 2022;171:25-29. " + doi("10.1016/j.radonc.2022.03.015") + ", " + pm(35367528) + ".",
        "SpO2/FiO2 ratio 147 before vs 230 at day 3 and 293 at day 7 (p&lt;0.01). 27% died of COVID-19 respiratory failure and 10% of other causes.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8968128")],
       tags=["Prospective single arm (not level 1)"])

    overview = HTML("top", """<h3>About this page</h3>
<p>This is a NeoRO page, written in December 2026; the wikibook has no page on low-dose radiotherapy (LDRT) for COVID-19. Whole-lung doses of 0.5-1.5 Gy were tried during the pandemic for their possible anti-inflammatory effect.</p>
<ul>
<li><b>No society guideline</b> endorsing LDRT for COVID-19 was found.</li>
<li><b>Randomised trials are small and conflicting.</b> The only double-blind, sham-controlled trial (Basel, 22 ventilated ICU patients, 1 Gy) found no benefit: ventilator-free days and 28-day survival (63.6% in both arms) were the same. An Indian open-label trial in 65 patients with mild to moderate disease (0.5 Gy) found fewer patients progressing or dying by day 28 (15.2% vs 37.5%, OR 0.29), with a wide confidence interval. A second Indian trial stopped at an interim analysis of 13 patients with no significant difference.</li>
<li><b>Meta-analyses</b> pool mostly non-randomised studies. Kolahdouzan 2022 found no significant survival benefit (HR 0.85, 95% CI 0.46-1.57) and could not recommend routine use; Yadav 2025 (read only as an abstract) reported higher odds of survival overall but no benefit in critically ill or ventilated patients.</li>
<li><b>Safety:</b> trials report no notable acute radiation toxicity.</li>
<li>Results of the Varian-sponsored PREVENT/VENTED trial (NCT04427566), COVID-RT-01 and ULTRA-COVID (NCT04394182) were not found in print.</li>
</ul>
<p>Related NeoRO page: """ + wiki(NEURO, "Neurodegenerative disease") + " (low-dose RT for Alzheimer's disease). For lung dose tolerance, see " + LUNG_TOX + ". Other benign indications are listed on " + BENIGN + ".</p>")

    parts = [
        overview,
        '<h2 id="Guidelines">Guidelines</h2>',
        "<p>No society guideline endorsing LDRT for COVID-19 pneumonia was found in December 2026.</p>",
        '<h2 id="Randomised_trials">Randomised trials</h2>',
        S("top", "Randomised trials of LDRT for COVID-19 pneumonia", [papa, dinakar, impact],
          intro="The Basel trial enrolled ventilated (critical) patients; the two Indian trials enrolled patients with mild to moderate disease."),
        '<h2 id="Meta-analyses">Meta-analyses and systematic reviews</h2>',
        S("top", "", [kolah, yadav, pandey]),
        '<h2 id="Non-randomised">Non-randomised studies (context only)</h2>',
        S("top", "", [ganesan, tehran, ipacovid, rtmx, lowrad],
          intro="Controlled but not randomised, or single-arm studies. Several report better survival than controls, but baseline imbalance and selection limit what they show."),
    ]
    write_page(COVID, "Radiation Oncology/Benign/COVID-19 pneumonia",
               "New NeoRO page: low-dose lung RT for COVID-19 pneumonia. RCTs Papachristofilou 2021 (sham-controlled, negative), Dinakar 2023 (open-label, positive composite), IMpaCt-RT 2022 (interim); meta-analyses Kolahdouzan 2022 and Yadav 2025 (abstract); Pandey 2022 review; non-randomised studies as context",
               D, parts)


# ================================================================ 3. Neurodegenerative disease (new page)

def neuro():
    kim_int = E("Korea, multicentre (Kim 2024; NCT05635968), interim analysis", "whole-brain LDRT vs sham in Alzheimer's disease", [
        "Phase II, multicentre, single-blind, sham-controlled randomised trial (Kyung Hee University Gangdong, Boramae, Chungbuk). Probable Alzheimer's disease (MMSE 13-24, CDR 0.5-1), amyloid PET positive. Whole-brain RT in 6 fractions: arm A 0 cGy (sham), arm B 24 cGy, arm C 300 cGy. Interim analysis of 15 patients (5 per arm) at 6 months.",
        "Kim BH, Kim KY, Park WY, Kim A, Hong EH, Kim JY, Cho SJ, Rhee HY, Chung WK. Low-dose radiation therapy in Alzheimer's disease: an interim neurocognitive analysis from a multicenter phase II clinical trial. Alzheimers Dement 2024/2025;20(Suppl 6):e084076. " + doi("10.1002/alz.084076") + " (PMC11714015).",
        ("Change at 6 months (A vs B vs C):", [
            "ADAS-K-cog +3.4 vs +0.2 vs +0.4 (p=0.369).",
            "CDR +0.6 vs 0.0 vs 0.0 (p=0.089).",
            "K-MMSE -1.8 vs +0.8 vs +1.2 (p=0.081).",
        ]),
        "Toxicity: no adverse events.",
    ], read=[("conference abstract (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11714015/")],
       tags=["Randomised phase II", "Congress report only"])

    kim_final = E("Same trial, final results (reported in Radiotherapy and Oncology, November 2026)", "0.24 Gy or 3 Gy whole-brain RT vs control in mild Alzheimer's disease", [
        "As reported in the news: 41 patients randomised (0.24 Gy, n=14, as 0.04 Gy x 6 twice weekly over 3 weeks; 3 Gy, n=14, fractionation not stated; control, n=13); 36 analysed and 31 completed 12 months. Age 60-85, mild Alzheimer's disease, amyloid PET positive, on dementia medication for at least 3 months. The news describes the control arm as non-irradiated; the interim abstract calls it sham.",
        "Primary endpoint (ADAS-Cog at 6 months): not significant for either RT arm vs control.",
        "Secondary: CDR-SB at 6 months 2.08 points less worsening with 0.24 Gy (no p value given); K-MMSE-2 at 12 months 2.42 points less decline with 0.24 Gy (no p value); ADAS-Cog at 12 months 5.36 points less worsening with 3 Gy, p=0.044.",
        "Toxicity: no RT-related adverse events or MRI abnormalities.",
        "The journal article itself was not located or read.",
    ], read=[("news report (Medigate News, Korean)", "https://medigatenews.com/news/523215834"),
             ("news report (Asia Daily)", "https://asiadaily.org/news/21430/")],
       tags=["Randomised phase II", "News report only"])

    kaul = E("Kaul 2024 systematic review (IJROBP)", "radiotherapy in Alzheimer's disease", [
        "16 studies: 12 animal and 4 human (about 16 patients in all: a case report with about 40 mGy CT scans x 5; 4 patients given 3 x 0.04-0.089 Gy; 5 x 0.5 Gy; and 5 x 2 Gy).",
        "Kaul D, Ehret F, Roohani S, Jendrach M, Buthut M, Acker G, Anwar M, Zips D, Heppner F, Pruss H. Radiation therapy in Alzheimer's disease: a systematic review. Int J Radiat Oncol Biol Phys 2024;119(1):23-41. " + doi("10.1016/j.ijrobp.2023.11.044") + ".",
        "Animal studies: amyloid plaque reduction (for example P=.00048 and P=.028 in two studies), with no toxicity above grade 2. Human studies: qualitative or small changes only.",
        "Conclusion: promising but preliminary; \"Phase I/II/III trials are needed to assess the long-term safety, efficacy, and optimal treatment parameters\".",
    ], read=[("full text copy (BINASSS)", "https://www.binasss.sa.cr/bibliotecas/bhm/may24/32.pdf")],
       tags=["Systematic review, mostly animal studies"])

    rogers = E("Rogers 2023 pilot trial (USA)", "low-dose whole-brain RT for Alzheimer's dementia", [
        "5 patients, 2 Gy x 5 (10 Gy).",
        "Rogers CL, Lageman SK, Fontanesi J, Wilson GD, Boling PA, Karis JP, Sabbagh M, Mehta MP, Harris TJ. Low-dose whole brain radiation therapy for Alzheimer's dementia: results from a pilot trial in human subjects. Int J Radiat Oncol Biol Phys 2023. " + doi("10.1016/j.ijrobp.2023.03.044") + ", " + pm(36935024) + ".",
        "At 1 year the MMSE-2 T-score improved in 3 and was stable in 1 (one declined, per the Kaul review). The only toxicity was temporary hair loss.",
    ], read=[("abstract summary (Corewell Health)", "https://scholarlyworks.corewellhealth.org/radiation_oncology_articles/324/")],
       tags=["Pilot, non-randomised (not level 1)", "Abstract only"])

    overview = HTML("top", """<h3>About this page</h3>
<p>This is a NeoRO page, written in December 2026; the wikibook has no page on low-dose radiotherapy for neurodegenerative disease. Whole-brain doses far below those used for cancer (0.24 Gy to 10 Gy in total in the trials below) have been tested in Alzheimer's disease, based on animal studies showing less amyloid plaque.</p>
<ul>
<li><b>No guideline</b> addresses this use.</li>
<li><b>One randomised trial</b> was found: a Korean phase II trial of 0.24 Gy or 3 Gy vs control. Its primary endpoint (memory and thinking score at 6 months) was not met. Some secondary scores favoured RT, and no RT-related harm was seen. The final results were read only in news reports.</li>
<li><b>A 2024 systematic review</b> found mostly animal studies and about 16 treated patients, and called the evidence promising but preliminary.</li>
<li>No randomised trial or systematic review was found for Parkinson's disease, ALS or other neurodegenerative diseases.</li>
</ul>
<p>An older randomised trial of total lymphoid irradiation in progressive multiple sclerosis is on the wikibook's """ + MS + " page. Related NeoRO pages: " + wiki(COVID, "COVID-19 pneumonia") + " (low-dose lung RT) and " + wiki(FUNC, "Functional radiosurgery") + ".</p>")

    parts = [
        overview,
        '<h2 id="Alzheimers_disease">Alzheimer\'s disease</h2>',
        S("top", "Randomised trial", [kim_int, kim_final],
          intro="The trial protocol was published as Kim DY, Kim JS, Seo YS, et al., Chung WK. J Alzheimers Dis 2023 (" + doi("10.3233/JAD-230241") + "; not read in full)."),
        S("top", "Systematic review", [kaul]),
        S("top", "Non-randomised pilot data (context)", [rogers]),
        '<h2 id="Other">Other neurodegenerative diseases</h2>',
        "<p>No randomised trial or systematic review of low-dose RT for Parkinson's disease, ALS or other neurodegenerative diseases was found in December 2026.</p>",
    ]
    write_page(NEURO, "Radiation Oncology/Benign/Neurodegenerative disease",
               "New NeoRO page: low-dose whole-brain RT for Alzheimer's disease. Korean randomised phase II (interim abstract; final results from news reports, primary endpoint not met); Kaul 2024 systematic review; Rogers 2023 pilot",
               D, parts)


# ================================================================ 4. Functional radiosurgery (new page)

def functional():
    isrs_tremor = G("top", "ISRS: stereotactic radiosurgery for tremor (systematic review, 2019)", [
        ("Dose and target", "Unilateral ventral intermediate nucleus (Vim) thalamotomy with 130-150 Gy is \"recommended by the International Stereotactic Radiosurgery Society\". The level of evidence was not stated on the page read.", "Level not stated"),
        ("Evidence base", "34 articles up to December 2016 (3 prospective, 1 retrospective comparative, 30 retrospective). Mean tremor reduction 88%; complication rates 0-100% (mean 17%, median 2%).", ""),
    ], "From: Martinez-Moreno NE, Sahgal A, De Salles A, Hayashi M, Levivier M, Ma L, Paddick I, Regis J, Ryu S, Slotman BJ, Martinez-Alvarez R. Stereotactic radiosurgery for tremor: systematic review. J Neurosurg 2019;130(2):589-600 ("
       + pm(29473775) + "). Read at: " + a("https://researchconnect.stonybrook.edu/en/publications/stereotactic-radiosurgery-for-tremor-systematic-review/", "abstract (Stony Brook)")
       + ". Abstract only; summarised in NeoRO's words.")

    nhse = E("NHS England evidence review (URN 2342, February 2024; published 2026)", "unilateral thalamic Gamma Knife radiosurgery for medication-refractory essential tremor in patients unsuitable for, or after failure of, deep brain stimulation", [
        "8 papers: 1 network meta-analysis of non-comparative studies, 5 case series and 2 cost studies.",
        "Network meta-analysis: Gamma Knife 1.31 points less effective than MR-guided focused ultrasound on the Fahn-Tolosa-Marin tremor rating scale parts A+B (95% CI -2.96 to 5.99); 72.8% probability that focused ultrasound is more effective.",
        "Tremor improvement about 57-68% at 12 months; recurrence about 10% (7/73) at 28 months; adverse events 22% (6/27) at 28 months, including hemiparesis in 7%. Pooled 11-study data (n=449): motor weakness 2.7%, dysarthria 2.4%.",
        "Conclusion: \"very low certainty evidence that GK SRS may improve quality of life, tremor scores and ADL\".",
    ], read=[("evidence review (NHS England)", "https://www.england.nhs.uk/wp-content/uploads/2026/08/2342-srs-evidence-review.pdf")],
       tags=["Evidence review (health technology assessment)", "No randomised trials"])

    bilski = E("Bilski 2024 systematic review (Front Neurol)", "stereotactic radiosurgery for essential tremor", [
        "22 studies (15 prospective), 814 patients; no meta-analysis.",
        "Bilski M, Szklener K, et al., Mandziuk S. Stereotactic radiosurgery in the treatment of essential tremor - a systematic review. Front Neurol 2024;15:1370091. " + doi("10.3389/fneur.2024.1370091") + ".",
        "Median response about 81%; median tremor improvement 49% at 6 months; onset of effect at about 3 months. Adverse events 0-23% across studies (median 7.85%); 58/814 (7.12%) had any adverse event, 15 of them permanent.",
    ], read=[("full text (Frontiers)", "https://frontiersin.org/journals/neurology/articles/10.3389/fneur.2024.1370091/pdf")],
       tags=["Systematic review without meta-analysis"])

    lopes = E("Sao Paulo (Lopes 2014; NCT01004302)", "gamma ventral capsulotomy vs sham radiosurgery for intractable OCD", [
        "Double-blind, sham-controlled randomised trial: 16 patients with intractable OCD (8 active, 8 sham). Two isocentres on each side at the ventral anterior limb of the internal capsule (dose not given in the abstract). Blinding maintained for 12 months.",
        "Lopes AC, Greenberg BD, Canteras MM, Batistuzzo MC, Hoexter MQ, Gentil AF, Pereira CAB, Joaquim MA, de Mathis ME, D'Alcante CC, Taub A, de Castro DG, Tokeshi L, Sampaio LANPC, Leite CC, Shavitt RG, Diniz JB, Busatto G, Noren G, Rasmussen SA, Miguel EC. Gamma ventral capsulotomy for obsessive-compulsive disorder: a randomized clinical trial. JAMA Psychiatry 2014;71(9):1066-1076. " + doi("10.1001/jamapsychiatry.2014.1193") + ".",
        ("Outcomes:", [
            "Response (Y-BOCS reduction of 35% or more and CGI-I improved or much improved) at 12 months: 3/8 active vs 0/8 sham; absolute risk reduction 0.375 (95% CI 0.04-0.71).",
            "Y-BOCS improvement favoured active treatment (P=.046); DY-BOCS (P=.01).",
            "At 54 months, 2 more active-arm patients had responded. After crossover to active treatment, 2 of 4 sham patients responded by 12 months.",
        ]),
        "Adverse events: the most serious was an asymptomatic radiation-induced cyst (1 patient).",
    ], read=[("abstract (FAPESP)", "https://bv.fapesp.br/en/publicacao/100786/gamma-ventral-capsulotomy-for-obsessive-compulsive-disorder")],
       tags=["Randomised, double-blind, sham-controlled", "Abstract only"])

    isrs_ocd = E("ISRS 2025 systematic review, meta-analysis and practice guideline (Neurosurgery)", "stereotactic radiosurgery capsulotomy for intractable severe OCD", [
        "17 studies, 254 patients (mean age 37); mean baseline Y-BOCS 32.78.",
        "Stereotactic radiosurgery capsulotomy for intractable severe obsessive-compulsive disorder: a systematic review, meta-analysis, and International Stereotactic Radiosurgery Society practice guidelines. Neurosurgery 2025 (online 11 November 2025). " + doi("10.1227/neu.0000000000003842") + ", " + pm(41217390) + ". Authors not shown on the page read.",
        "Y-BOCS reduction at last follow-up 46.52% (95% CI 36.72-56.32). Complete response 56.48%; remission 49.30%.",
        "Adverse events: weight change 36.13%, transient mood disturbance (incidence rate 0.15), headache 6.67%; necrosis 0.92%; radiation-induced changes 2.96%.",
        "The guideline's recommendation wording and levels were not read.",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/41217390/")],
       tags=["Meta-analysis, mostly non-randomised studies", "Abstract only"])

    gupta_ocd = E("Gupta 2024 meta-analysis (J Neurosurg)", "stereotactic radiosurgical anterior capsulotomy for OCD", [
        "11 studies (1 randomised, 10 observational), 13 cohorts, 180 patients.",
        "Gupta R, Chen JW, Hughes NC, Hamo M, Jean-Baptiste S, Paulo DL, Chanbour H, Fan R, Ye F, Vadali A, Cmelak A, Bick SK. Benefits of stereotactic radiosurgical anterior capsulotomy for obsessive-compulsive disorder: a meta-analysis. J Neurosurg 2024;141:394-405. " + doi("10.3171/2024.1.JNS231537") + ", " + pm(38552242) + ".",
        ("Findings:", [
            "Y-BOCS 33.28 before vs 17.45 (95% CI 15.79-19.11) at a mean of 54.8 months; ratio of means 0.54 (0.48-0.61); standardised mean difference -1.93 (-2.35 to -1.50).",
            "Responders 0.60 (95% prediction interval 0.30-0.83); partial responders 0.10; remission 0.18 (0.04-0.55); worsened 0.04.",
        ]),
        "Adverse events: 235 events in 149 patients; headache 15.4%, weight change 14.1%, mood change 9.4%, worsened depression or anxiety 8.1%, apathy 8.1%, cognitive change 8.7%.",
        "Conclusion: \"Stereotactic radiosurgical AC is an effective technique for treating OCD.\"",
    ], read=[("full text copy (BINASSS)", "https://www.binasss.sa.cr/ago24/30.pdf")],
       tags=["Meta-analysis, mostly non-randomised studies"])

    miguel = E("Miguel 2019 narrative review (Mol Psychiatry)", "evolution of Gamma Knife capsulotomy for intractable OCD", [
        "Miguel EC, Lopes AC, McLaughlin NCR, et al. Evolution of gamma knife capsulotomy for intractable obsessive-compulsive disorder. Mol Psychiatry 2019;24:218-240. " + doi("10.1038/s41380-018-0054-0") + ".",
        "Response in about one half to two thirds of patients at experienced centres; adverse events fell as doses were reduced.",
    ], read=[("Springer", "https://link.springer.com/article/10.1038/s41380-018-0054-0")],
       tags=["Narrative review (context)"])

    overview = HTML("top", """<h3>About this page</h3>
<p>This is a NeoRO page, written in December 2026; the wikibook has no page on functional radiosurgery for movement and psychiatric disorders. It covers Gamma Knife thalamotomy for essential tremor and gamma capsulotomy for obsessive-compulsive disorder (OCD). Both make a small, deliberate lesion with a single very high dose.</p>
<ul>
<li><b>Essential tremor:</b> no randomised trial was found. The International Stereotactic Radiosurgery Society (ISRS) recommends unilateral Vim thalamotomy with 130-150 Gy. Systematic reviews report tremor improvement in most patients, appearing over months, with adverse events in about 7%. An NHS England evidence review (2024) judged the evidence to be of very low certainty, and an indirect comparison favoured MR-guided focused ultrasound (72.8% probability of being more effective).</li>
<li><b>OCD:</b> one small double-blind sham-controlled trial (16 patients) found response in 3 of 8 treated vs 0 of 8 sham patients at 12 months. Meta-analyses, mostly of observational studies, report a mean Y-BOCS reduction of 46.52% (ISRS 2025) and response in 0.60 of patients (Gupta 2024); weight change, headache and mood change are the commonest side effects. An ISRS practice guideline (2025) exists, but its recommendation wording was not read.</li>
<li>Searches for SBRT renal denervation (hypertension) and gastric irradiation for obesity found no randomised trials or meta-analyses.</li>
</ul>
<p>Other functional uses are on the wikibook's """ + TN + ", " + EPILEPSY + ", " + CLUSTER + " and " + SPHENO + " pages; radiosurgery for vascular lesions is on " + AVM + ". Related NeoRO page: " + wiki(NEURO, "Neurodegenerative disease") + ".</p>")

    parts = [
        overview,
        '<h2 id="Essential_tremor">Essential tremor: Gamma Knife thalamotomy</h2>',
        isrs_tremor,
        S("top", "Systematic and evidence reviews", [bilski, nhse],
          intro="No randomised trial of radiosurgery for tremor was found."),
        '<h2 id="OCD">Obsessive-compulsive disorder: gamma ventral capsulotomy</h2>',
        S("top", "Randomised trial", [lopes]),
        S("top", "Meta-analyses and practice guideline", [isrs_ocd, gupta_ocd]),
        S("top", "Context", [miguel]),
    ]
    write_page(FUNC, "Radiation Oncology/Benign/Functional radiosurgery",
               "New NeoRO page: functional radiosurgery. Essential tremor: ISRS 2019 tremor guideline/review, Bilski 2024 review, NHS England 2024 evidence review; OCD: Lopes 2014 sham-controlled RCT, ISRS 2025 meta-analysis/guideline (abstract), Gupta 2024 meta-analysis",
               D, parts)


if __name__ == "__main__":
    arrhythmia()
    covid()
    neuro()
    functional()
