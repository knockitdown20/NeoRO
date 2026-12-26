"""Targeted therapy (cetuximab, other anti-EGFR agents), immunotherapy and novel agents with definitive radiotherapy (head and neck, general pages)"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

P = "Head_&_Neck/Concurrent_Chemo-RT"
OPX = wiki("Head_&_Neck/Oropharynx", "Oropharynx")
POST = wiki("Head_&_Neck/Post-op", "Post-op")
LARYNX = wiki("Head_&_Neck/Larynx", "Larynx")
HYPOXIA = wiki("Head_&_Neck/Hypoxia", "Hypoxia")
IND = wiki("Head_&_Neck/Concurrent_Chemo-RT#Induction_Chemotherapy_with_Concurrent_Chemo-RT", "Induction chemotherapy with concurrent chemo-RT")

# ---------------------------------------------------------------- Bonner trial: later analyses
BONNER = [
 E("IMCL-9815 (Bonner trial; NCT00004227), p16 analysis", "RT + cetuximab vs RT alone, oropharynx, by p16 status", [
  "Retrospective analysis of a randomised phase III trial: p16 evaluable in 182 oropharyngeal cancers, 41% positive",
  CIT("26712222"),
  "OS, p16-positive vs p16-negative: HR 0.40 (95% CI 0.21-0.74) after RT alone and 0.16 (0.07-0.36) after RT + cetuximab",
  "Cetuximab improved locoregional control, OS and PFS in both p16 groups; no significant interaction between p16 and treatment (p = 0.087, 0.085 and 0.253)",
  "Mucositis, dysphagia and feeding tubes (p16-positive n = 75, p16-negative n = 106): cetuximab did not change onset, severity or duration of mucositis or dysphagia, or feeding tube use, whatever the p16 status",
  CIT("27323346"),
  "Conclusion: p16 is strongly prognostic; the data suggest benefit of cetuximab over RT alone regardless of p16. These are small post hoc groups; the HPV-specific trials against cisplatin are on the " + OPX + " page",
 ], read=[ABSTRACT("26712222"), ABSTRACT("27323346")], tags=["Post hoc analysis", ABS]),
 E("IMCL-9815, larynx and hypopharynx (NCT00004227)", "RT + cetuximab (n = 90) vs RT alone (n = 78)", [
  "Secondary subgroup analysis of 168 patients; not powered for organ preservation. This is the full report of the 2005 abstract quoted above",
  CIT("27389475"),
  "2-year larynx preservation 87.9% vs 85.7%, HR 0.57 (95% CI 0.23-1.42), p = 0.22; laryngectomy-free survival HR 0.78 (0.54-1.11), p = 0.17",
  "Median OS 27 vs 21 months, HR 0.87 (95% CI 0.60-1.27); no difference in overall quality of life, feeding tube need or speech",
  "Conclusion: a possible larynx-preservation effect, to be read with caution given the retrospective subset and small sample",
 ], read=[ABSTRACT("27389475"), FULL("27389475")], tags=["Post hoc analysis"]),
 E("RTOG skin rash analysis", "grade 2-4 vs grade 0-1 cetuximab rash", [
  "602 patients from RTOG trials given cetuximab with definitive chemo-RT (70 Gy + cisplatin) or postoperative chemo-RT (60-66 Gy + docetaxel or cisplatin); 383 (63.6%) had grade 2-4 rash",
  CIT("27212198"),
  "Multivariable HR for grade 2-4 rash: OS 0.68 (p = 0.008), PFS 0.85 (p = 0.21), distant metastasis 0.64 (p = 0.06), locoregional failure 0.89 (p = 0.48)",
  "Association with survival seen in p16-negative (HR 0.28, 95% CI 0.11-0.74) but not p16-positive patients (HR 1.10, 0.42-2.89); interaction p = 0.05",
  "Conclusion: rash is associated with better survival, as in the Bonner trial above; a non-randomised comparison",
 ], read=[ABSTRACT("27212198")], tags=["Post hoc analysis", ABS]),
]

# ---------------------------------------------------------------- cetuximab-RT vs cisplatin-RT
VS_CIS = [
 E("ARTSCAN III, mature results (Sweden; NCT01969877)", "RT + weekly cetuximab vs RT + weekly cisplatin, stage III-IV (UICC 7th edition)", [
  "Randomised phase III, open label, 298 randomised 2013-2018 (291 analysed), closed early after an unplanned interim analysis; 76% p16-positive oropharynx. Cetuximab 400 then 250 mg/m2 weekly vs cisplatin 40 mg/m2 weekly; T3-T4 tumours also randomised to 68.0 vs 73.1 Gy to the primary. Primary endpoint OS; median follow-up 7.5 years for OS",
  CIT("40543675"),
  "5-year OS 71% (95% CI 64-79) with cetuximab vs 82% (76-89) with cisplatin; adjusted HR 1.66 (1.08-2.56), p = 0.021",
  "Locoregional failure HR 2.24 (95% CI 1.25-4.02), p = 0.007; distant failure HR 1.44 (0.67-3.09), p = 0.34",
  "Dose escalation in T3-T4: local control HR 0.63 (95% CI 0.30-1.34), p = 0.23. Late morbidity and quality of life similar between the drugs",
  ("First report, median follow-up 38 months:", [
    CIT("33052757"),
    "3-year OS 78% vs 88%, adjusted HR 1.63 (95% CI 0.93-2.86), p = 0.086; 3-year locoregional failure 23% vs 9%, p = 0.0036",
  ]),
  ("Nutrition substudy, n = 80:", [
    CIT("38192119"),
    "No difference in weight loss at 3 months; less weight loss and fewer feeding tubes with cetuximab at the end of RT, no difference at 6 and 12 months",
  ]),
  "Conclusion: outcomes are inferior with cetuximab; cisplatin remains the standard concurrent drug",
 ], read=[ABSTRACT("40543675"), ABSTRACT("33052757"), FULL("33052757"), ABSTRACT("38192119")], tags=[EARLY]),
 E("CTXMAB+RT (Italy; Magrini, Maddalo; NCT01216020)", "RT + cetuximab vs RT + weekly cisplatin", [
  "Randomised phase II, 70 patients 2011-2014, stopped early for slow accrual; cetuximab 400 then 250 mg/m2 weekly vs cisplatin 40 mg/m2 weekly; primary endpoints compliance and acute toxicity",
  CIT("26644536"),
  "RT interrupted for more than 10 days 13% with cetuximab vs 0% with cisplatin (p = 0.05); treatment-related serious adverse events 19% vs 3% (p = 0.044), with 4 vs 1 toxic deaths",
  ("Long-term report:", [
    CIT("32184121"),
    "5-year rates, cetuximab vs cisplatin: local control 48% vs 67%, OS 52% vs 61%, cancer-specific survival 59% vs 70%, metastasis-free survival 97% vs 83%; none significant. Late effects not different",
  ]),
  ("By HPV status and site:", [
    CIT("27986347"),
    "p16-positive oropharynx, cetuximab vs cisplatin: 2-year locoregional control 72.9% vs 100%, HR 4.7 (95% CI 0.5-40.3); OS 77.8% vs 100%, HR 3.4 (0.4-30.5). No such trend in the other groups; serious or fatal infections only with cetuximab",
  ]),
  "Conclusion: cetuximab lowered compliance and increased acute toxicity; efficacy similar in a small trial",
 ], read=[ABSTRACT("26644536"), ABSTRACT("32184121"), ABSTRACT("27986347")], tags=[RP2, EARLY, ABS]),
 E("Kuwait (Al-Saleh)", "hyperfractionated RT + cetuximab vs hyperfractionated RT + cisplatin", [
  "Randomised, single centre, 40 patients 2012-2017 (cisplatin 22, cetuximab 18); cisplatin 100 mg/m2 3-weekly or 40 mg/m2 weekly",
  CIT("31242976"),
  "2-year OS 57.3% with cetuximab vs 80.7% with cisplatin (p = 0.04); complete response 50% vs 59%; locoregional failure 38.9% vs 27.3% (not significant)",
  "Conclusion: the authors do not support cetuximab in place of cisplatin. Very small trial",
 ], read=[ABSTRACT("31242976")], tags=[ABS]),
 E("On other pages", "randomised trials of cetuximab-RT vs platinum-RT reported elsewhere", [
  "HPV-positive oropharynx (RTOG 1016, De-ESCALaTE HPV, TROG 12.01): see " + OPX,
  "After induction TPF, unresectable disease (TTCC non-inferiority trial, Hitt 2022), and TPF then cetuximab-RT vs chemo-RT (GORTEC 2007-02, INTERCEPTOR-GONO): see " + IND + " below",
  "Larynx preservation (TREMPLIN, DeLOS-II): see " + LARYNX,
 ]),
 E("Meta-analysis of 10 randomised trials (Kumar)", "cetuximab-RT vs platinum-based chemo-RT", [
  "Randomised trials only: 10 trials, 2,557 patients; random effects",
  CIT("40884618"),
  "Recurrence (DFS) HR 1.50 (95% CI 1.07-2.10); all-cause mortality OR 1.27 (1.05-1.55); OS HR 1.33 (0.79-2.22)",
  "Grade 3 or higher toxicity, cetuximab vs platinum: mucositis OR 1.17 (95% CI 1.04-1.32), skin rash OR 3.46 (1.28-9.36), anaemia OR 0.15 (0.05-0.52), nausea/vomiting OR 0.31 (0.19-0.53)",
  "Conclusion: cetuximab-RT is inferior to platinum chemo-RT and may be an option when cisplatin cannot be given",
 ], read=[ABSTRACT("40884618")], tags=[META, ABS]),
 E("Other meta-analyses", "cetuximab-RT vs platinum-RT", [
  (CIT("35986743"), ["7 randomised trials: OS and locoregional control inferior with cetuximab; total severe adverse events not different"]),
  (CIT("41419646"), ["10 randomised trials, 4,329 patients: more oral mucositis with cetuximab, RR 1.15 (95% CI 1.03-1.29)"]),
  (CIT("33343720"), ["32 mostly non-randomised studies, 4,556 patients, cetuximab vs chemotherapy: OS HR 1.86, locoregional control HR 1.94, PFS HR 2.04, all favouring chemotherapy"]),
  (CIT("32899005"), ["23 studies, 8,701 patients, cisplatin vs cetuximab: OS HR 0.51 (95% CI 0.41-0.64), locoregional control HR 0.46 (0.37-0.57)"]),
  (CIT("27565887"), ["31 studies, 4,212 patients: pooled OS HR 0.32 (95% CI 0.09-0.55) and PFS HR 0.51 (0.22-0.80) favoured cisplatin; no difference in the 3-year subgroup analyses"]),
  (CIT("25176576"), ["15 trials (12 retrospective), 1,808 patients: 2-year OS RR 0.66 (95% CI 0.46-0.94) and locoregional relapse RR 0.63 (0.45-0.87), favouring platinum"]),
 ], read=[ABSTRACT(x) for x in ("35986743", "41419646", "33343720", "32899005", "27565887", "25176576")], tags=[META, ABS]),
 E("Cisplatin-ineligible: cetuximab vs other chemotherapy", "no randomised head-to-head trial; two US registry cohorts", [
  (CIT("36136306"), ["8,290 US veterans treated with chemo-RT, of whom carboplatin 1,231 and cetuximab 1,493. After propensity weighting, carboplatin vs cetuximab: cause-specific HR for death 0.85 (95% CI 0.78-0.93), p = 0.001; more marked in the oropharynx"]),
  (CIT("42621787"), ["US National Cancer Database, 6,045 patients meeting NRG-HN004 age and comorbidity criteria: chemotherapy vs cetuximab HR 1.08 (95% CI 0.94-1.23), p = 0.281"]),
  "The two cohorts disagree; both are open to selection bias",
 ], read=[ABSTRACT("36136306"), ABSTRACT("42621787")], tags=[RETRO, ABS]),
]
VS_CIS_INTRO = ("In trials not restricted to HPV-positive disease, RT with cetuximab gave worse locoregional control than RT with weekly cisplatin (ARTSCAN III), "
 "and with longer follow-up worse OS (5-year 71% vs 82%). A meta-analysis of randomised trials found more recurrences with cetuximab, although its pooled OS difference was not significant. "
 "Cetuximab trades renal, haematological and gastrointestinal toxicity for skin reactions and slightly more mucositis. "
 "For patients who cannot have cisplatin there is no randomised comparison of cetuximab with other chemotherapy, and the registry data conflict.")

GL = [
 (P, G("after:Cetuximab_+_RT", "EHNS-ESMO-ESTRO 2020 and Pan-Asian adaptation 2021: cetuximab with RT", [
  ("Standard concurrent drug:", "cisplatin 100 mg/m2 on days 1, 22 and 43 of RT for locally advanced disease treated with chemo-RT", "II, A"),
  ("Unfit for cisplatin:", "alternatives are RT with cetuximab, RT with carboplatin + 5-FU, or hyperfractionated or accelerated RT without chemotherapy. The Asian panel kept this unchanged with 100% consensus, noting its patients' greater susceptibility to RT mucositis"
   + refs(GR("Bonner 2010", "19897418"), GR("ARTSCAN III 2025", "40543675"), GR("NRG-HN004 2024", "39551064")), "II, A"),
 ], "Text read in the Pan-Asian adaptation, which reprints the 2020 recommendations: " + CIT("34844180") + " Original guideline: " + CIT("33239190")
  + " The supporting papers were added by NeoRO; two of them are later than the guideline.")),
]

# ---------------------------------------------------------------- cetuximab + chemo-RT
CETCRT = [
 E("RTOG 0522, 10-year update (NRG Oncology; NCT00265941)", "accelerated RT + cisplatin with vs without cetuximab, stage III-IV", [
  "Randomised phase III, 891 analysed, 2005-2009; 70 Gy/35 fractions (IMRT) or 72 Gy/42 fractions (3D) over 6 weeks; cisplatin 100 mg/m2 x2; cetuximab 400 then 250 mg/m2 weekly. Primary endpoint PFS; median follow-up of survivors 10.1 years",
  CIT("36549347") + " An erratum was published: " + a("https://pubmed.ncbi.nlm.nih.gov/37578414/", "Int J Radiat Oncol Biol Phys 2023;117(3):774-776") + ".",
  "PFS HR 1.06 (95% CI 0.89-1.26), p = 0.74; 10-year PFS 40.2% with vs 43.6% without cetuximab",
  "10-year OS 50.0% vs 49.9%, HR 0.97 (95% CI 0.80-1.16); locoregional failure HR 1.21 (0.95-1.53); distant metastasis HR 0.79 (0.54-1.14)",
  "No benefit by p16: PFS HR 1.30 (95% CI 0.87-1.93) in p16-positive oropharynx, 0.94 (0.73-1.21) in the others. Grade 3-4 late toxicity 61.3% vs 57.4% (p = 0.26)",
  ("Primary report, median follow-up 3.8 years:", [
    CIT("25154822"),
    "3-year PFS 58.9% vs 61.2%, OS 75.8% vs 72.9%; more grade 3-4 mucositis (43.2% vs 33.3%) and RT interruptions (26.9% vs 15.1%) with cetuximab",
  ]),
  ("Quality of life and KRAS-variant substudies:", [
    CIT("27727066"),
    "818 analysable patients: no clinically meaningful difference in quality of life or performance status between arms",
    CIT("28006059"),
    "Germline KRAS variant (70 of 413 tested): with cetuximab PFS HR 0.31 (95% CI 0.10-0.94) in the first year and OS HR 0.19 (0.04-0.86) in years 1-2; exploratory",
  ]),
  "Conclusion: adding cetuximab to cisplatin and RT improved no outcome",
 ], read=[ABSTRACT("36549347"), FULL("36549347"), ABSTRACT("25154822"), ABSTRACT("27727066"), ABSTRACT("28006059")]),
 E("GORTEC 2007-01 (France)", "RT + cetuximab + carboplatin/5-FU vs RT + cetuximab, stage III-IV, N0-2b, non-operated", [
  "Randomised phase III, n = 406; RT 70 Gy once daily with weekly cetuximab, with or without 3 cycles of carboplatin and 5-FU; primary endpoint PFS; median follow-up 4.4 years",
  CIT("29878867"),
  "PFS HR 0.73 (95% CI 0.57-0.94), p = 0.015; 3-year PFS 52.3% vs 40.5%; locoregional control HR 0.54 (0.38-0.76), p &lt; 0.001, regardless of p16 in the oropharynx",
  "OS HR 0.80, p = 0.11; distant metastases HR 1.19, p = 0.50",
  "Grade 3-4 mucositis 73% vs 61% (p = 0.014); hospitalisation for toxicity 42% vs 22% (p &lt; 0.001)",
  "Conclusion: chemotherapy added to cetuximab-RT improves PFS and locoregional control, with a non-significant gain in OS",
 ], read=[ABSTRACT("29878867")], tags=[ABS]),
 E("Maintenance cetuximab after cetuximab-based RT", "two randomised phase II trials, maintenance vs none", [
  (CIT("32540337"), ["63 patients, RT 70 Gy + weekly cisplatin + cetuximab, then cetuximab 500 mg/m2 every 2 weeks x6 or nothing: 2-year locoregional control 67.9% vs 67.7%; median follow-up 24 months"]),
  (CIT("23041591"), ["91 oropharyngeal cancers, concomitant boost RT 69.9 Gy + cetuximab, then 12 weeks of cetuximab or nothing: 1-year locoregional control 59% vs 47%, but no difference after 2 years"]),
  "Conclusion: no lasting benefit of maintenance cetuximab",
 ], read=[ABSTRACT("32540337"), ABSTRACT("23041591")], tags=[RP2, ABS]),
 E("Other cetuximab + chemo-RT regimens", "randomised phase II trials without a cetuximab-free arm", [
  (CIT("27511844"), ["110 patients, weekly cetuximab, paclitaxel and carboplatin induction, then cetuximab with 5-FU, hydroxyurea and RT 75 Gy (1.5 Gy twice daily, alternate weeks) or with cisplatin and RT 72 Gy/42 fractions: 2-year PFS 82.5% vs 84.9%; 5-year PFS 74.1% and OS 80.3% overall, no difference between arms at a median of 72 months"]),
  (CIT("27177865"), ["78 patients, RT 70 Gy + cetuximab + pemetrexed with or without bevacizumab: 2-year PFS 79% without vs 75% with bevacizumab, which increased haemorrhage"]),
  (CIT("28911062"), ["EORTC, 47 patients, TPF + cetuximab induction then RT 70 Gy + cetuximab with weekly cisplatin or carboplatin: closed early for unacceptable complications, including 3 bowel perforations; only 30 started chemo-RT"]),
 ], read=[ABSTRACT("27511844"), ABSTRACT("27177865"), ABSTRACT("28911062")], tags=[RP2, ABS]),
 E("ARTSCAN pooled analysis, HPV-positive oropharynx (Sweden)", "RT + cetuximab (ARTSCAN III) vs RT alone (first ARTSCAN trial)", [
  "Cross-trial comparison, not randomised: 89 vs 74 patients, all 68.0 Gy/34 fractions over 6.5 weeks; median follow-up 5.3 years",
  CIT("42291799"),
  "5-year locoregional control 82% (95% CI 75-91) vs 84% (76-93); adjusted HR 1.18 (0.54-2.6), p = 0.70",
  "Conclusion: no support for a radiosensitising effect of cetuximab in HPV-positive disease",
 ], read=[ABSTRACT("42291799")], tags=["Cross-trial comparison"]),
]

# ---------------------------------------------------------------- other anti-EGFR antibodies
MAB_INTRO = ("The antibodies panitumumab and zalutumumab did not improve results when added to chemo-RT (CONCERT-1, DAHANCA 19), and panitumumab could not replace cisplatin (CONCERT-2, HN.6). "
 "Nimotuzumab stands apart: one Indian phase III trial with weekly cisplatin 30 mg/m2, below the usual dose, showed better PFS and locoregional control but no significant OS gain, "
 "and the pooled results rest on small trials, with publication bias detected for response rates. Meta-analyses across the class find no benefit when an anti-EGFR agent is added to, or replaces chemotherapy in, chemo-RT.")
MAB = [
 E("CONCERT-1 (international; NCT00500760)", "chemo-RT with vs without panitumumab, unresected stage III-IVB", [
  "Randomised phase II, open label, 2:3 allocation, 150 treated 2007-2009 (63 vs 87); RT 70 Gy; cisplatin 100 mg/m2 x3 vs panitumumab 9 mg/kg x3 + cisplatin 75 mg/m2 x3; primary endpoint 2-year locoregional control",
  CIT("25596660"),
  "2-year locoregional control 61% (95% CI 50-71) with panitumumab vs 68% (54-78) without",
  "Grade 3-4 mucosal inflammation 55% vs 24%, dysphagia 40% vs 27%, radiation skin injury 31% vs 13%",
  "Conclusion: panitumumab added no benefit",
 ], read=[ABSTRACT("25596660")], tags=[RP2, ABS]),
 E("CONCERT-2 (international; NCT00547157)", "accelerated RT + panitumumab vs accelerated RT + cisplatin, unresected stage III-IVB", [
  "Randomised phase II, open label, 2:3 allocation, 151 treated 2007-2009 (90 vs 61); RT 70-72 Gy accelerated; panitumumab 9 mg/kg x3 vs cisplatin 100 mg/m2 x2; primary endpoint 2-year locoregional control",
  CIT("25596659"),
  "2-year locoregional control 51% (95% CI 40-62) with panitumumab vs 61% (47-72) with cisplatin",
  "Grade 3-4 mucosal inflammation 42% vs 40%, dysphagia 40% vs 32%, radiation skin injury 24% vs 11%",
  "Conclusion: panitumumab cannot replace cisplatin",
 ], read=[ABSTRACT("25596659")], tags=[RP2, ABS]),
 E("HN.6 (Canadian Cancer Trials Group; NCT00820248)", "accelerated RT + panitumumab vs standard RT + cisplatin, node-positive or T3-T4N0", [
  "Randomised phase III, n = 320, 2008-2011; 70 Gy/35 in 6 weeks + panitumumab 9 mg/kg x3 vs 70 Gy/35 in 7 weeks + cisplatin 100 mg/m2 x3; 81% oropharynx; primary endpoint PFS; median follow-up 46 months",
  CIT("27930762"),
  "2-year PFS 76% (95% CI 68-82) with panitumumab vs 73% (65-79), HR 0.95 (0.60-1.50), p = 0.83; the confidence limit crossed the non-inferiority margin",
  "2-year OS 88% vs 85%, HR 0.89 (95% CI 0.54-1.48); grade 3-5 non-haematological events 92% vs 88% (p = 0.25)",
  ("Quality of life and swallowing:", [
    CIT("28040660"),
    "Change in FACT-H&amp;N at 1 year -4.81 with panitumumab vs -1.70 with cisplatin, p = 0.194; no lasting advantage in swallowing",
  ]),
  "Conclusion: not superior, and non-inferiority not proven",
 ], read=[ABSTRACT("27930762"), ABSTRACT("28040660")], tags=[ABS]),
 E("DAHANCA 19 (Denmark; NCT00496652)", "accelerated (chemo-)RT + nimorazole with vs without zalutumumab", [
  "Randomised phase III, n = 608, 2007-2012; oral cavity, pharynx, larynx; RT 66-68 Gy, 6 fractions a week, with daily nimorazole and, in stage III-IV, weekly cisplatin 40 mg/m2; zalutumumab 8 mg/kg weekly from the week before RT; primary endpoint locoregional failure; median follow-up 59 months",
  CIT("40258418"),
  "5-year locoregional failure 24% with zalutumumab vs 18%, HR 1.16 (95% CI 0.84-1.59)",
  "Disease-specific survival HR 1.04 (95% CI 0.73-1.50); OS HR 1.21 (0.91-1.61); no influence of p16",
  "Conclusion: zalutumumab improved neither locoregional control nor survival",
 ], read=[ABSTRACT("40258418")], tags=[ABS]),
 E("Tata Memorial nimotuzumab trial (India)", "weekly cisplatin-RT with vs without nimotuzumab", [
  "Randomised phase III, open label, single centre, n = 536, 2012-2018; RT 66-70 Gy with cisplatin 30 mg/m2 weekly, with or without nimotuzumab 200 mg weekly; primary endpoint PFS; median follow-up 39.13 months",
  CIT("31150120"),
  "PFS HR 0.69 (95% CI 0.53-0.89), p = 0.004; locoregional control HR 0.67 (0.50-0.89), p = 0.006; DFS HR 0.71 (0.55-0.92)",
  "OS HR 0.84 (95% CI 0.65-1.08), p = 0.163; grade 3-5 mucositis 66.7% vs 55.8% (p = 0.01)",
  ("Subgroup and secondary reports:", [
    CIT("32064043"),
    "HPV-negative oropharynx, n = 187: 2-year OS 57.6% vs 39.0%, HR 0.63 (95% CI 0.43-0.92), p = 0.018; subgroup analysis",
    CIT("34560383"),
    "Quality of life: global health status not different between arms (p = 0.396)",
    CIT("34021843"),
    "Nimotuzumab was the only significant risk factor for grade 3 or higher oral mucositis, OR 1.64 (95% CI 1.15-2.32)",
  ]),
  "Conclusion: nimotuzumab improves PFS, locoregional control and DFS with this weekly schedule. The control arm used 30 mg/m2, less than the 40 mg/m2 of other weekly regimens",
 ], read=[ABSTRACT("31150120"), ABSTRACT("32064043"), ABSTRACT("34560383"), ABSTRACT("34021843")], tags=[ABS]),
 E("Earlier randomised nimotuzumab trials", "RT or chemo-RT with vs without nimotuzumab", [
  (CIT("24613543"), ["India, phase IIb, 92 randomised: 5-year OS 57% with chemo-RT + nimotuzumab vs 26% with chemo-RT (p = 0.03), and 39% with RT + nimotuzumab vs 26% with RT (not significant). About 20 patients an arm"]),
  (CIT("20448462"), ["Double-blind, placebo-controlled, 106 patients mostly unfit for chemo-RT, RT with or without nimotuzumab: higher complete response rate; OS difference significant only with a weighted (Harrington-Fleming) test"]),
 ], read=[ABSTRACT("24613543"), ABSTRACT("20448462")], tags=[RP2, ABS]),
 E("Nimotuzumab: meta-analyses and real-world data", "RT or chemo-RT with vs without nimotuzumab", [
  (CIT("42745624"), ["9 randomised trials, 1,142 patients without nasopharynx: OS HR 0.55 (95% CI 0.40-0.76), PFS HR 0.63 (0.53-0.76); the response benefit lost significance after correction for publication bias"]),
  (CIT("38939342"), ["7 randomised trials, 1,012 patients: OS HR 0.75 (95% CI 0.62-0.90), PFS HR 0.69 (0.54-0.87)"]),
  (CIT("38549541"), ["6 randomised trials: OS HR 0.79 (95% CI 0.64-0.98), PFS HR 0.69 (0.55-0.86)"]),
  (CIT("38962426"), ["China, 612 propensity-matched patients, IMRT-based chemo-RT: OS HR 0.75 (95% CI 0.57-0.99), PFS HR 0.74 (0.58-0.96); retrospective, and restricted to patients who had at least 5 doses, which favours nimotuzumab"]),
 ], read=[ABSTRACT("42745624"), ABSTRACT("38939342"), FULL("38939342"), ABSTRACT("38549541"), ABSTRACT("38962426")], tags=[META]),
 E("Anti-EGFR agents as a class: meta-analyses", "standard treatment with vs without an anti-EGFR agent", [
  (CIT("29254252"), ["8 randomised trials, 2,263 patients, locally advanced: RT or chemo-RT with an anti-EGFR agent vs chemo-RT: locoregional control HR 1.19 (95% CI 0.99-1.42), PFS HR 1.07 (0.92-1.24), OS HR 1.04 (0.88-1.23)"]),
  (CIT("29143328"), ["16 trials, 4,031 patients, locally advanced or recurrent/metastatic: cetuximab + RT vs RT OS HR 0.76 (95% CI 0.61-0.94); no gain when an antibody replaced chemotherapy or was added to chemo-RT"]),
  (CIT("26625332"), ["Cochrane, 12 trials, 2,488 participants, mostly oropharynx: antibody + standard therapy, mortality HR 0.82 (95% CI 0.69-0.97; 3 trials); PFS HR 0.70 (0.54-0.91) with RT alone but 1.08 (0.89-1.32) with chemo-RT"]),
  (CIT("29548481"), ["10 studies, 1,929 patients: no PFS or OS benefit from an EGFR inhibitor added to RT or chemo-RT vs chemo-RT, regardless of p16"]),
  (CIT("33587969"), ["7 phase III trials, 3,391 patients, all stages: OS HR 0.77 (95% CI 0.67-0.87) in oral cavity and oropharynx vs 0.94 (0.82-1.08) in hypopharynx and larynx; interaction p = 0.029"]),
  (CIT("30819445"), ["5 phase III trials, 2,653 patients, all stages: OS HR 0.70 in younger vs 1.05 in older patients, p &lt; 0.001"]),
 ], read=[ABSTRACT(x) for x in ("29254252", "29143328", "26625332", "29548481", "33587969", "30819445")], tags=[META, ABS]),
]

# ---------------------------------------------------------------- tyrosine kinase inhibitors and anti-angiogenic drugs
TKI = [
 E("Erlotinib + chemo-RT (USA; Martins; NCT00410826)", "cisplatin-RT with vs without erlotinib", [
  "Randomised phase II, n = 204, 2006-2011; RT 70 Gy + cisplatin 100 mg/m2 x3, with or without erlotinib 150 mg/day from 1 week before RT; primary endpoint complete response; median follow-up 26 months",
  CIT("23460709"),
  "Complete response 52% vs 40% (p = 0.08); PFS HR 0.9, p = 0.71",
  "Conclusion: no significant gain",
 ], read=[ABSTRACT("23460709")], tags=[RP2, ABS]),
 E("Gefitinib + chemo-RT (Gregoire)", "cisplatin-RT with gefitinib 250 or 500 mg/day vs placebo, concurrent and/or maintenance", [
  "Randomised double-blind phase II, n = 226; primary endpoint 2-year local disease control",
  CIT("21821303"),
  "Concurrent: 32.7% vs 33.6%, OR 0.921 (95% CI 0.508-1.670); maintenance: 28.8% vs 37.4%, OR 0.684 (0.377-1.241)",
  "Conclusion: well tolerated, no improvement",
 ], read=[ABSTRACT("21821303")], tags=[RP2, ABS]),
 E("Lapatinib + chemo-RT (USA; Wong; NCT01711658)", "cisplatin-RT with vs without lapatinib, HPV-negative oropharynx, larynx, hypopharynx", [
  "Randomised double-blind phase II, 142 enrolled, 127 randomised, 2012-2017; RT 70 Gy in 6 weeks + cisplatin x2, lapatinib 1500 mg/day or placebo; primary endpoint PFS; median follow-up 4.1 years",
  CIT("37768670"),
  "PFS HR 0.91 (95% CI 0.56-1.46), p = 0.34; OS HR 1.06 (0.61-1.86), p = 0.58; grade 3-4 acute events 83.3% vs 79.7%, late events 44.4% vs 40.8%",
  ("Earlier randomised phase II, lapatinib with chemo-RT and as maintenance, n = 67 (NCT00387127):", [
    CIT("23265705"),
    "Complete response at 6 months 53% vs 36%; 18-month PFS 55% vs 41%; the difference, largest in p16-negative disease, was not confirmed by the later trial",
  ]),
  "Conclusion: lapatinib does not enhance chemo-RT",
 ], read=[ABSTRACT("37768670"), ABSTRACT("23265705")], tags=[RP2, ABS]),
 E("LUX-Head &amp; Neck 2 (international; NCT01345669)", "maintenance afatinib vs placebo after definitive chemo-RT, complete response, high or intermediate risk", [
  "Randomised 2:1, double-blind phase III, n = 617, 2011-2016; afatinib 40 mg/day for 18 months; stopped at a planned futility analysis; primary endpoint DFS",
  CIT("31194247"),
  "Median DFS 43.4 months vs not estimable, HR 1.13 (95% CI 0.81-1.57), p = 0.48",
  "Drug-related grade 3-4 rash 14.8% vs 0.5%, stomatitis 13.4% vs 0.5%, diarrhoea 7.8% vs 0.5%",
  ("After surgery and chemo-RT, GORTEC 2010-02 (France; NCT01427478), phase III, 134 randomised, stopped early:", [
    CIT("36434888"),
    "2-year DFS 61% with afatinib vs 64% with placebo, HR 1.12 (95% CI 0.70-1.80)",
  ]),
  "Conclusion: afatinib after chemo-RT is not recommended",
 ], read=[ABSTRACT("31194247"), ABSTRACT("36434888")], tags=[EARLY, ABS]),
 E("Bevacizumab + chemo-RT (Chicago; Salama)", "5-FU, hydroxyurea and twice-daily RT with vs without bevacizumab, intermediate stage and T4N0-1", [
  "Randomised phase II, 2:1, 26 patients (19 vs 7); halted for unexpected locoregional progression",
  CIT("21330337"),
  "2-year OS 58% with bevacizumab vs 89% without; every locoregional progression was in T4 tumours given bevacizumab",
  "Conclusion: bevacizumab with chemo-RT only within trials. See also the trial with cetuximab and pemetrexed above, where bevacizumab added haemorrhage",
 ], read=[ABSTRACT("21330337")], tags=[RP2, EARLY, ABS]),
]

# ---------------------------------------------------------------- immunotherapy
ESMO24 = "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/avelumab-cetuximab-radiotherapy-rt-versus-standards-of-care-in-patients-with-locally-advanced-squamous-cell-carcinoma-of-head-and-neck-la-scchn"
ESMO21 = "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2021/avelumab-cetuximab-radiotherapy-versus-standards-of-care-in-patients-with-locally-advanced-squamous-cell-carcinoma-of-head-and-neck-la-scchn-ran"
KN_LT = "https://www.ciplamed.com/quick-reads/conferencehighlights/asco-2025-head-and-neck-cancer-highlights"
KN_CT = "https://www.cancernetwork.com/view/ctdna-clearance-tracks-with-survival-on-pembrolizumab-in-hpv-negative-hnscc"
KEYCH = "https://www.sagelyhealth.com/cancer-trials/pembrolizumab-pd-1-definitive-rt-improves-2-year-pfs"
EUCTR = "https://www.clinicaltrialsregister.eu/ctr-search/trial/2017-002676-87/results"
XRV = "https://trial.medpath.com/clinical-trial/d61271df05dd439c/nct05386550-randomized-double-blind-placebo-controlled-study-xevinapant-radiotherapy"
JADE = "https://www.gsk-studyregister.com/trials/221530"
NANO = "https://www.cancernetwork.com/view/fda-accepts-protocol-amendment-to-phase-3-nanoray-312-trial-in-hnscc"

ICI_INTRO = ("Unlike the postoperative setting (NIVOPOSTOP, see " + POST + "), no phase III trial of an immune checkpoint inhibitor with or after definitive RT has met its primary endpoint. "
 "Avelumab with cisplatin-RT was numerically worse than placebo (JAVELIN Head and Neck 100). Pembrolizumab with cisplatin-RT missed its boundary (KEYNOTE-412); the 6-year follow-up shows a modest EFS advantage and no significant OS gain. "
 "In place of cisplatin, avelumab + cetuximab gave worse OS (REACH, cisplatin-fit). In place of cetuximab, durvalumab was no better (NRG-HN004) and pembrolizumab gave similar control with less toxicity (PembroRad). "
 "Atezolizumab maintenance added nothing (IMvoke010). Subgroup and pooled data suggest benefit limited to PD-L1-positive tumours and possible harm in PD-L1-negative ones; giving the drug after rather than during chemo-RT is being tested in phase III (JADE).")
ICI_CIS = [
 E("KEYNOTE-412 (international; NCT03040999)", "cisplatin-RT + pembrolizumab vs cisplatin-RT + placebo, unresected high-risk disease", [
  "Randomised double-blind phase III, n = 804, 2017-2019; RT 70 Gy/35 (standard or accelerated) + cisplatin 100 mg/m2 x2-3; pembrolizumab 200 mg every 3 weeks, 1 dose before, 2 during and 14 after chemo-RT; primary endpoint event-free survival (EFS); median follow-up 47.7 months",
  CIT("38561010"),
  "Median EFS not reached vs 46.6 months, HR 0.83 (95% CI 0.68-1.03), p = 0.043 against a threshold of 0.024: negative",
  "Grade 3 or higher adverse events 92% vs 88%; serious 62% vs 49%",
  ("Long-term results, ASCO 2025 (J Clin Oncol 2025;43(16 suppl):6013), median follow-up 74.4 months:", [
    "EFS HR 0.79 (95% CI 0.65-0.96), 5-year 54.7% vs 47.2%; OS HR 0.86 (0.70-1.07), 5-year 64.4% vs 59.8%",
    "PD-L1 CPS 20 or higher: EFS HR 0.70 (95% CI 0.49-1.00), OS HR 0.73 (0.49-1.07). Exploratory. Figures read in a conference summary, not in the abstract itself",
  ]),
  ("Quality of life:", [
    CIT("41122636"),
    "Change to week 45 similar in the two arms",
  ]),
  "Circulating tumour DNA (ESMO 2026, abstract 1536RO; exploratory): in HPV-negative disease, clearance by cycle 3 went with better survival; 5-year OS 72.9% with vs 38.9% without clearance in the pembrolizumab arm",
  "Conclusion: no significant EFS improvement in an unselected population",
 ], read=[ABSTRACT("38561010"), ABSTRACT("41122636"), ("ASCO 2025 summary (Cipla Med)", KN_LT), ("Report of ESMO 2026 (OncLive)", "https://www.onclive.com/view/early-ctdna-clearance-is-linked-to-improved-survival-with-pembrolizumab-plus-crt-in-hpv-negative"), ("Report of ESMO 2026 (CancerNetwork)", KN_CT)]),
 E("JAVELIN Head and Neck 100 (international; NCT02952586)", "cisplatin-RT + avelumab vs cisplatin-RT + placebo", [
  "Randomised double-blind phase III, n = 697, 2016-2019, any PD-L1 status; IMRT 70 Gy/35 + cisplatin 100 mg/m2 every 3 weeks; avelumab 10 mg/kg as 1 lead-in dose, every 2 weeks during RT and for up to 12 months after; primary endpoint PFS; median follow-up 14.6 months. Trial discontinued",
  CIT("33794205"),
  "PFS HR 1.21 (95% CI 0.93-1.57), favouring placebo; one-sided p = 0.92; median not reached in either arm",
  "Serious treatment-related adverse events 36% vs 32%; treatment-related deaths 2 vs 1",
  "Conclusion: avelumab did not prolong PFS",
 ], read=[ABSTRACT("33794205")], tags=[ABS]),
 E("GORTEC 2017-01 REACH, cisplatin-fit cohort (NCT02999087)", "RT + cetuximab + avelumab vs RT + cisplatin", [
  "Randomised phase III, 430 cisplatin-fit patients (707 in the whole trial, 2017-2020); IMRT 70 Gy; cetuximab weekly + avelumab 10 mg/kg every 2 weeks, then avelumab for 1 year, vs cisplatin 100 mg/m2 every 3 weeks; primary endpoint PFS; median follow-up 50.8 months, 224 events",
  "Tao Y, et al. Avelumab-cetuximab-radiotherapy versus standards of care: final analysis. ESMO Congress 2024, abstract 854MO",
  "PFS HR 1.40 (95% CI 1.12-1.75), p = 0.012; 4-year PFS 42.3% vs 54.7%",
  "OS HR 1.45 (95% CI 1.12-1.87), p = 0.017",
  "Conclusion: cisplatin-RT is superior to cetuximab + avelumab + RT. The cisplatin-unfit cohort is in the next box",
 ], read=[("ESMO 2024 abstract 854MO", ESMO24), ("ESMO 2021 abstract LBA35", ESMO21)], tags=[CONG]),
 E("Concurrent vs sequential pembrolizumab (Pittsburgh; Zandberg; NCT02777385)", "pembrolizumab from 1 week before vs from 2 weeks after chemo-RT", [
  "Randomised phase II, pick-the-winner design, 80 treated (41 vs 39); HPV-positive with more than 10 pack-years, T4 or N3, or HPV-negative; RT 70 Gy + cisplatin 40 mg/m2 weekly; pembrolizumab 200 mg every 3 weeks x8; median follow-up 43 months",
  CIT("40424564"),
  "1-year PFS 84% sequential vs 71% concurrent: the sequential arm was selected",
  "4-year, sequential vs concurrent: locoregional control 96% vs 64%, HR 0.11 (95% CI 0.01-0.89); PFS 69% vs 49%, HR 0.55 (0.25-1.22); OS 83% vs 71%, HR 0.51 (0.19-1.37)",
  "Conclusion: sequential pembrolizumab deserves further study; no arm without pembrolizumab",
 ], read=[ABSTRACT("40424564"), FULL("40424564")], tags=[RP2]),
 E("IMvoke010 (international; NCT03452137)", "maintenance atezolizumab vs placebo after multimodal definitive treatment without progression", [
  "Randomised double-blind phase III, n = 406, 2018-2020; stage IVA-IVB oral cavity, larynx, hypopharynx or HPV-negative oropharynx, or stage III HPV-positive oropharynx (AJCC 8), treated with any combination of surgery, RT and chemotherapy; atezolizumab 1200 mg every 3 weeks for 1 year; primary endpoint EFS; median follow-up 46.5 months",
  CIT("40079944"),
  "Median EFS 59.5 vs 52.7 months, HR 0.94 (95% CI 0.70-1.26), p = 0.68; 2-year OS 82.0% vs 79.2%",
  "Conclusion: no improvement in outcome",
 ], read=[ABSTRACT("40079944")], tags=[ABS]),
]
ICI_UNFIT = [
 E("NRG-HN004 (North America; NCT03258554)", "RT + durvalumab vs RT + cetuximab, cisplatin contraindicated", [
  "Randomised 2:1, open-label phase II/III, 186 randomised 2019-2021 (123 vs 63), median age 72 years; IMRT 70 Gy/35; durvalumab 1500 mg every 4 weeks x7 from 2 weeks before RT vs cetuximab 400 then 250 mg/m2 weekly x8. Stopped at the interim futility analysis, phase III not run; primary endpoint PFS; median follow-up 2.3 years",
  CIT("39551064"),
  "2-year PFS 50.6% (95% CI 41.5-59.8) with durvalumab vs 63.7% (51.3-76.1), HR 1.33 (0.84-2.12)",
  "OS HR 1.30 (95% CI 0.74-2.28); 2-year locoregional failure 31.3% vs 18.9%, cause-specific HR 1.71, p = 0.10",
  "Grade 3-4 dysphagia 22% vs 30%, oral mucositis 11% vs 18%, lymphopenia 28% vs 33%; treatment-related deaths 4 vs 1",
  "Conclusion: durvalumab did not improve outcomes over cetuximab",
 ], read=[ABSTRACT("39551064"), FULL("39551064")], tags=[EARLY]),
 E("GORTEC 2015-01 PembroRad (France)", "RT + pembrolizumab vs RT + cetuximab, unfit for high-dose cisplatin", [
  "Randomised phase II, n = 133, 2016-2017; RT 69.96 Gy/33; pembrolizumab 200 mg every 3 weeks during RT vs weekly cetuximab; primary endpoint 15-month locoregional control; median follow-up 25 months",
  CIT("36522816"),
  "15-month locoregional control 60% vs 59%, OR 1.05 (95% CI 0.43-2.59)",
  "PFS HR 0.85 (95% CI 0.55-1.32); OS HR 0.83 (0.49-1.40)",
  "Grade 3 or higher adverse events 74% vs 92% (p = 0.006), from less mucositis, dermatitis and rash",
  "Conclusion: no better tumour control, but less toxicity",
 ], read=[ABSTRACT("36522816")], tags=[RP2, ABS]),
 E("GORTEC 2017-01 REACH, cisplatin-unfit cohort (NCT02999087)", "RT + cetuximab with vs without avelumab", [
  "Randomised phase III, 277 cisplatin-unfit patients; IMRT 70 Gy + weekly cetuximab, with or without avelumab during RT and for 1 year; primary endpoint PFS; median follow-up 47.7 months, 200 events",
  "Tao Y, et al. Avelumab-cetuximab-radiotherapy versus standards of care: final analysis. ESMO Congress 2024, abstract 854MO",
  "PFS HR 0.80 (95% CI 0.60-1.06); 4-year PFS 33.7% vs 18.4%",
  "Distant metastasis: subdistribution HR 0.24 (95% CI 0.11-0.49); OS HR 1.05 (0.76-1.44)",
  ("Safety phase, both cohorts:", [
    CIT("33125944"),
    "Grade 4 or higher adverse events in 5 of 41 patients (12%) given avelumab + cetuximab + RT",
  ]),
  "Grade 3 or higher adverse events 80% in both arms (ESMO 2021)",
  "Conclusion: fewer distant metastases, but PFS gain not significant and no OS benefit",
 ], read=[("ESMO 2024 abstract 854MO", ESMO24), ("ESMO 2021 abstract LBA35", ESMO21), ABSTRACT("33125944")], tags=[CONG]),
 E("Nivolumab + RT, closed early (international; NCT03349710)", "RT + nivolumab vs RT + cetuximab, and cisplatin-RT with vs without nivolumab", [
  "Randomised phase III, two cohorts (cisplatin-ineligible and eligible), ended early in 2019 after 74 patients (12, 10, 27 and 25 per arm)",
  "After the protocol was revised only safety was assessed; no efficacy comparison was made",
 ], read=[("EU Clinical Trials Register, posted results", EUCTR)], tags=[EARLY, "Registry results only"]),
 E("REWRITe, GORTEC 2018-02 (France; NCT03726775)", "RT + durvalumab without elective neck RT in frail patients", [
  "Single-arm phase II, 57 patients unfit for chemo-RT, T1-T4 N0-N2b; 69.96 Gy to primary and involved nodes, 52.8 Gy to the adjacent nodal level only; durvalumab during RT and for 6 months; primary endpoint 1-year control in the unirradiated neck",
  CIT("43233889"),
  "1-year control in the unirradiated neck 96.5% (95% CI 89.0-99.4); OS 70% at 1 year and 61% at 2 years; 17 failures at the primary; 3 grade 5 immune-related events",
  "Conclusion: omitting elective neck RT looks feasible, but immune toxicity and local failure limit the use of durvalumab in frail patients",
 ], read=[ABSTRACT("43233889")], tags=[SA2, ABS]),
 E("Meta-analysis, cisplatin-ineligible patients (Chan)", "RT + checkpoint inhibitor vs cetuximab-RT", [
  "3 randomised trials, 594 patients",
  CIT("39641447"),
  "OS HR 1.02 (95% CI 0.76-1.37); PFS HR 0.92 (0.68-1.23); fewer grade 3 or higher adverse events with immunotherapy",
  "Conclusion: checkpoint inhibitors are not superior to cetuximab with definitive RT",
 ], read=[ABSTRACT("39641447")], tags=[META, ABS]),
]
ICI_HPV = [
 E("KEYCHAIN (USA; NCT03383094)", "RT + pembrolizumab vs RT + cisplatin, unfavourable-risk p16-positive disease", [
  "Randomised phase II, modified intention to treat n = 102 (50 vs 52); median follow-up 26.5 months; one-sided alpha 0.15",
  "Phase II randomized trial of radiotherapy with pembrolizumab vs cisplatin for unfavorable-risk p16+ head and neck squamous cell carcinoma (KEYCHAIN). J Clin Oncol 2026;44(16 suppl):6016 (ASCO 2026)",
  "2-year PFS 84% vs 70%, HR 0.57 (95% CI 0.25-1.31), one-sided p = 0.09: significant only at the trial's lenient threshold",
  "2-year OS 98% vs 85%, HR 0.33 (95% CI 0.09-1.28); grade 3 or higher treatment-related events 36% vs 46%",
  "Small trial, wide intervals. The figures come from two summaries that agree, because the abstract page could not be opened; a published ASCO review confirms the positive PFS result",
  CIT("42955318"),
 ], read=[("Summary of ASCO 2026 abstract 6016 (Sagely Health)", KEYCH), ("OncoDaily, ASCO 2026", "https://oncodaily.com/voices/pablo-jimenez-508376"), ABSTRACT("42955318")], tags=[RP2, CONG]),
 E("Other HPV-positive trials", "RT + checkpoint inhibitor in place of cisplatin", [
  "NRG-HN005 (nivolumab with reduced-dose RT) and CCTG HN.9 (durvalumab with RT; negative for its primary endpoint at ASCO 2026): see " + OPX,
 ], read=[ABSTRACT("42955318")]),
]
ICI_MA = [
 E("Biomarker-stratified meta-analysis (Srinivasmurthy)", "checkpoint inhibitor-based vs standard curative treatment, by PD-L1, p16 and cisplatin eligibility", [
  "7 randomised phase II-III trials, 3,605 patients, definitive, perioperative, postoperative and maintenance settings pooled; search to January 2026",
  CIT("42279263"),
  "EFS/PFS/DFS, all patients: HR 0.90 (95% CI 0.77-1.06), p = 0.20",
  "PD-L1-positive HR 0.78 (95% CI 0.67-0.91); PD-L1-negative HR 1.31 (1.02-1.68). HPV/p16-positive HR 0.97 (0.72-1.31)",
  "Cisplatin-ineligible, vs cetuximab-RT (NRG-HN004, PembroRad): HR 1.05 (95% CI 0.77-1.44)",
  "Conclusion: benefit confined to PD-L1-positive tumours. Surgical trials contribute much of it",
 ], read=[ABSTRACT("42279263"), FULL("42279263")], tags=[META]),
 E("PD-L1 CPS below 1 (Jin)", "checkpoint inhibitor-based vs other treatment, subgroup with CPS below 1", [
  "Bayesian meta-analysis of subgroups of 7 phase III trials, 630 patients",
  CIT("42752536"),
  "Locally advanced (4 trials), DFS/PFS/EFS: HR 1.19 (95% credible interval 0.72-2.06), 76.8% probability of harm",
  "Recurrent/metastatic (3 trials), OS: HR 1.42 (95% credible interval 0.93-2.06), 95.6% probability of harm",
  "Conclusion: probably reduced OS overall with CPS below 1; to be validated",
 ], read=[ABSTRACT("42752536")], tags=[META, ABS]),
 E("Other meta-analyses", "standard treatment with vs without a checkpoint inhibitor, locally advanced disease", [
  (CIT("39978426"), ["4 randomised trials, 1,818 patients: no significant gain in 1- or 2-year PFS, OS, locoregional or distant control, with chemo-RT or with cetuximab-RT; grade 3 or higher events not different (p = 0.69)"]),
  (CIT("40373754"), ["15 studies, 3,055 patients, unresectable disease, not all randomised: no significant improvement in PFS or OS"]),
  (CIT("40669610"), ["Network meta-analysis, 29 randomised trials, 18 treatments with definitive RT: cisplatin regimens ranked best for OS; cetuximab and checkpoint inhibitors with RT ranked lowest for all outcomes"]),
 ], read=[ABSTRACT("39978426"), ABSTRACT("40373754"), ABSTRACT("40669610")], tags=[META, ABS]),
 E("JADE (international; NCT06256588), recruiting", "dostarlimab vs placebo after cisplatin-RT, unresected, PD-L1 CPS 1 or higher", [
  "Randomised double-blind phase III, planned n = 864, from March 2024; dostarlimab 500 mg every 3 weeks x4 then 1000 mg every 6 weeks x7, started after the end of chemo-RT; primary endpoint EFS; primary completion planned for February 2028",
  CIT("41612885"),
  "No results yet",
 ], read=[ABSTRACT("41612885"), FULL("41612885"), ("GSK Study Register", JADE)], tags=["Ongoing"]),
]

# ---------------------------------------------------------------- novel agents
NOVEL = [
 E("TrilynX (international; NCT04459715)", "cisplatin-RT + xevinapant (inhibitor of apoptosis proteins) vs placebo, unresected p16-negative oropharynx, hypopharynx, larynx", [
  "Randomised double-blind phase III, n = 730, 2020-2023; IMRT 70 Gy/35 + cisplatin 100 mg/m2 x3; xevinapant 200 mg/day on days 1-14 of 6 three-week cycles; primary endpoint EFS; median follow-up 18 months",
  CIT("40902136"),
  "Median EFS 19.4 vs 33.1 months, HR 1.33 (95% CI 1.05-1.67): worse with xevinapant; OS HR 1.39 (1.04-1.86)",
  "Locoregional control HR 1.05 (95% CI 0.74-1.50); more distant failures with xevinapant",
  "Serious adverse events 53.3% vs 36.2%; fatal adverse events 6.0% vs 3.7%",
  "Conclusion: xevinapant did not improve EFS and had an unfavourable safety profile",
 ], read=[ABSTRACT("40902136"), FULL("40902136")]),
 E("Xevinapant phase II (GORTEC; Debio 1143-201; NCT02022098)", "cisplatin-RT + xevinapant vs placebo, more than 10 pack-years", [
  "Randomised double-blind phase II, n = 96, 2016-2017; RT 70 Gy/35 + cisplatin 100 mg/m2 x3; xevinapant 200 mg/day on days 1-14 of 3 cycles; primary endpoint locoregional control 18 months after chemo-RT",
  CIT("32758455"),
  "18-month locoregional control 54% vs 33%, OR 2.69 (95% CI 1.13-6.42), p = 0.026",
  ("Extended follow-up:", [
    CIT("36796234"),
    "Adjusted HR: 3-year PFS 0.33 (95% CI 0.17-0.67), 5-year OS 0.47 (0.27-0.84), locoregional failure 0.46 (0.19-1.13)",
  ]),
  "A strongly positive small trial that the phase III trial above contradicted",
 ], read=[ABSTRACT("32758455"), ABSTRACT("36796234")], tags=[RP2, ABS]),
 E("Other xevinapant trials, stopped", "patients unable to have cisplatin", [
  (CIT("41903611"), ["GORTEC 2022-01 (XXL), phase III, RT + cetuximab with or without xevinapant: stopped after 19 patients following TrilynX; more treatment-related deaths with xevinapant"]),
  ("XRay Vision (NCT05386550), phase III, postoperative RT with or without xevinapant:", ["terminated in 2024 with 166 randomised (81 vs 85); posted DFS 11.10 vs 7.29 months and few events, no conclusion possible. See also " + POST]),
 ], read=[ABSTRACT("41903611"), ("XRay Vision registry results (MedPath)", XRV)], tags=[EARLY]),
 E("NBTXR3 (hafnium oxide nanoparticles; NCT01946867)", "single intratumoral injection then RT, unfit for cisplatin and cetuximab", [
  "Single-arm phase I dose expansion, 56 patients, median age 72 years, oral cavity or oropharynx, 2019-2022; injected volume 22% of the tumour volume, RT 70 Gy/35; median follow-up 33.0 months",
  CIT("41609775"),
  "Response of the injected tumour 82% (95% CI 67-92) in 44 evaluable patients; median PFS 11.4 months, OS 18.1 months in all 56; related grade 3 or higher events 11%",
  ("NANORAY-312 (NCT04892173), phase III, ongoing:", [
    CIT("40323213"),
    "RT, with or without cetuximab, with vs without NBTXR3 in elderly platinum-ineligible patients; primary endpoint PFS. In May 2026 the interim analysis was dropped in favour of an earlier final analysis with fewer events; no results yet",
  ]),
  "Conclusion: feasible, with an efficacy signal to be tested in phase III",
 ], read=[ABSTRACT("41609775"), ABSTRACT("40323213"), FULL("40323213"), ("Protocol amendment, May 2026 (CancerNetwork)", NANO)], tags=["Phase I"]),
 E("TROG 02.02 HeadSTART (tirapazamine)", "cisplatin-RT with vs without the hypoxic cytotoxin tirapazamine", [
  "Randomised phase III, 861 patients: 2-year OS 66.2% with vs 65.7% without tirapazamine. For hypoxia modification see " + HYPOXIA,
  CIT("20479425"),
 ], read=[ABSTRACT("20479425")], tags=[ABS]),
]

GL_IO = (P, G("after:Cetuximab_+_Chemo/RT", "Immunotherapy guidelines (ASCO 2023, SITC 2019) and definitive RT", [
  ("Scope:", "neither gives a recommendation for adding a checkpoint inhibitor to definitive RT or chemo-RT. The ASCO guideline covers recurrent and metastatic disease, including RT combined with immunotherapy for local recurrence; the SITC statement treats its place in definitive treatment as still under study", ""),
 ], CIT("36521102") + " (PubMed abstract read) " + CIT("31307547") + " (PMC full text read)"))

AFT = "after:Cetuximab_+_Chemo/RT"
BOXES = [
 (P, S("after:Cetuximab_+_RT", "Cetuximab + RT vs RT alone: later analyses of the Bonner trial (added December 2026)", BONNER)),
 (P, S("after:Cetuximab_+_RT", "Cetuximab + RT vs cisplatin + RT (added December 2026)", VS_CIS, intro=VS_CIS_INTRO)),
] + GL + [
 (P, S(AFT, "Cetuximab added to chemo-RT, or chemotherapy added to cetuximab-RT (added December 2026)", CETCRT)),
 (P, S(AFT, "Other anti-EGFR antibodies: panitumumab, zalutumumab, nimotuzumab (added December 2026)", MAB, intro=MAB_INTRO)),
 (P, S(AFT, "Tyrosine kinase inhibitors and bevacizumab with or after chemo-RT (added December 2026)", TKI)),
 (P, S(AFT, "Immunotherapy with or after cisplatin-RT (added December 2026)", ICI_CIS, intro=ICI_INTRO)),
 (P, S(AFT, "Immunotherapy with RT when cisplatin cannot be given (added December 2026)", ICI_UNFIT)),
 (P, S(AFT, "Immunotherapy in place of cisplatin, p16-positive disease (added December 2026)", ICI_HPV)),
 (P, S(AFT, "Immunotherapy with definitive treatment: meta-analyses and ongoing trial (added December 2026)", ICI_MA)),
 GL_IO,
 (P, S(AFT, "Novel radiosensitisers: xevinapant, NBTXR3 (added December 2026)", NOVEL)),
]
NAMES = {P: ["Bonner trial p16 and larynx analyses", "ARTSCAN III 2025", "Magrini/Maddalo", "cetuximab vs cisplatin meta-analyses", "EHNS-ESMO-ESTRO on cetuximab-RT",
 "RTOG 0522 10-year", "GORTEC 2007-01", "CONCERT-1 and CONCERT-2", "HN.6", "DAHANCA 19", "nimotuzumab trials", "erlotinib, gefitinib, lapatinib", "LUX-Head &amp; Neck 2",
 "KEYNOTE-412", "JAVELIN Head and Neck 100", "REACH", "Zandberg concurrent vs sequential pembrolizumab", "IMvoke010", "NRG-HN004", "PembroRad", "KEYCHAIN",
 "checkpoint inhibitor meta-analyses", "TrilynX and xevinapant phase II", "NBTXR3"]}
UNREADABLE = [
 "KEYNOTE-412 long-term results (ASCO 2025, abstract 6013): ascopubs.org and asco.org pages would not open; figures taken from a conference summary (Cipla Med). CPS 10 or higher subgroup (ASCO 2026, abstract 6063) not readable, so left out",
 "KEYCHAIN (ASCO 2026, abstract 6016): ascopubs.org page would not open; figures from a third-party summary (Sagely Health), direction confirmed by the HNO 2026 review abstract",
 "CCTG HN.9 (ASCO 2026, abstract 6017): no figures readable; pointer to the Oropharynx page only",
 "RTOG 0522 long-term update: a published erratum exists (PMID 37578414) but its text could not be read",
 "EHNS-ESMO-ESTRO 2020: original full text not on disk; recommendations read in the Pan-Asian adaptation 2021",
 "XRay Vision: ClinicalTrials.gov record not readable; status and figures from MedPath's copy of the registry results",
]
NO_RESULTS = [
 "JADE (NCT06256588): recruiting, planned n = 864, primary completion February 2028 (GSK Study Register, read 26 December 2026)",
 "NANORAY-312 (NCT04892173): ongoing, interim analysis removed May 2026 (CancerNetwork)",
 "ADHERE (NCT03673735), durvalumab maintenance after postoperative chemo-RT: withdrawn, 0 participants (ctv.veeva.com)",
 "HN.6: no long-term report found in PubMed or by web search; REACH: no full paper of the final analysis found in PubMed",
]
ERRORS = ["Head_&_Neck/Concurrent_Chemo-RT, Bonner trial 2006, toxicity: the text says 'Comparable, except 9 patients rash'; the abstract gives acneiform rash and infusion reactions as the exceptions, with no figure of 9 patients; https://pubmed.ncbi.nlm.nih.gov/16467544/"]
