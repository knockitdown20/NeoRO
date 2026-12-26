"""Induction / neoadjuvant chemotherapy and neoadjuvant / perioperative immunotherapy (head and neck, general pages)"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

N = "Head_&_Neck/Neoadjuvant_Chemo"
C = "Head_&_Neck/Concurrent_Chemo-RT"
O = "Head_&_Neck/Post-op"

# ---------------------------------------------------------------- Concurrent page: induction then chemo-RT vs chemo-RT
SEQ = [
 E("TTCC, final results (Spain; NCT00261703)", "TPF or PF induction then chemo-RT vs chemo-RT alone, unresectable disease", [
  "Randomised phase III, 3 arms, n = 439: 3 cycles of TPF or of PF, then 7 weeks of RT with cisplatin 100 mg/m2 on days 1, 22 and 43, vs the same chemo-RT alone; co-primary endpoints PFS and time to treatment failure (TTF)",
  CIT("24256848"),
  "Intention to treat, median PFS TPF 14.6 vs PF 14.3 vs chemo-RT alone 13.8 months (p = 0.56); median TTF 7.9 vs 7.9 vs 8.2 months (p = 0.90); OS not significantly different",
  "Conclusion: no advantage of induction over chemo-RT alone. This full paper supersedes the 2009 congress abstract quoted above, which reported a longer time to progression with induction",
 ], read=[ABSTRACT("24256848")], tags=[ABS]),
 E("DeCIDE (USA)", "TPF x2 then chemo-RT vs chemo-RT alone, N2-N3 disease", [
  "Randomised phase III, n = 285 (planned accrual not reached): two 21-day cycles of docetaxel 75 mg/m2, cisplatin 75 mg/m2 and 5-FU 750 mg/m2 on days 1-5, then docetaxel, 5-FU and hydroxyurea with RT 1.5 Gy twice daily every other week, vs the same chemo-RT; primary endpoint OS; minimum follow-up 30 months",
  CIT("25049329"),
  "OS HR 0.91 (95% CI 0.59-1.41); no significant difference in recurrence-free or distant failure-free survival",
  "Serious adverse events 47% with induction vs 28% (p = 0.002); febrile neutropenia 11% during induction",
  "Conclusion: induction did not improve OS and is not recommended routinely for N2-N3 disease; the trial was underpowered and OS was higher than expected in both arms",
 ], read=[ABSTRACT("25049329")], tags=[ABS]),
 E("PARADIGM (USA; NCT00095875)", "TPF x3 then chemo-RT vs chemo-RT alone", [
  "Randomised phase III, n = 145 at 16 sites (2004-2008), closed early for slow accrual: TPF x3 then RT with docetaxel or carboplatin, vs RT with 2 cycles of bolus cisplatin; primary endpoint OS; median follow-up 49 months",
  CIT("23414589"),
  "3-year OS 73% (95% CI 60-82) with induction vs 78% (95% CI 66-86); HR 1.09 (95% CI 0.59-2.03), p = 0.77",
  "Febrile neutropenia in 16 patients with induction vs 1",
  "Conclusion: no difference seen; a difference may have gone undetected because of early closure",
 ], read=[ABSTRACT("23414589")], tags=[EARLY, ABS]),
 E("GSTTC H&amp;N07 (Italy; NCT01086826)", "TPF x3 then concurrent treatment vs concurrent treatment alone (2x2 with cisplatin/5-FU-RT or cetuximab-RT)", [
  "Randomised phase II-III, 414 of 421 patients analysed (206 induction, 208 no induction); each arm then received either chemo-RT or cetuximab-RT; primary endpoint for this comparison OS; median follow-up 44.8 months",
  CIT("28911070"),
  "OS better with induction, HR 0.74 (95% CI 0.56-0.97), p = 0.031; also better complete response (p = 0.0028), PFS (p = 0.013) and locoregional control (p = 0.036)",
  "Induction did not reduce compliance with the concurrent treatment",
  "Conclusion: induction improved outcome; the size of the benefit could depend on the concurrent treatment that follows",
  ("The preceding phase II:", [CIT("20032123"),
   "101 patients, TPF x3 then cisplatin/5-FU chemo-RT vs chemo-RT alone: radiological complete response 50% vs 21.2%; median PFS 30.4 vs 19.7 months; median OS 39.6 vs 33.3 months"]),
 ], read=[ABSTRACT("28911070"), ABSTRACT("20032123")], tags=[ABS]),
 E("GORTEC 2007-02 (France)", "TPF x3 then cetuximab-RT vs carboplatin/5-FU chemo-RT, N2b-N3 disease", [
  "Randomised phase III, n = 370 (2009-2013); powered for a PFS HR of 0.66; median follow-up 2.8 years",
  CIT("30016178"),
  "2-year PFS 36% with TPF + cetuximab-RT vs 38% with chemo-RT; HR 0.93 (95% CI 0.73-1.20), p = 0.58; locoregional control HR 0.98 (95% CI 0.74-1.3); OS HR 1.12 (95% CI 0.86-1.46), p = 0.39; same findings whatever the p16 status",
  "Fewer distant metastases with TPF, HR 0.54 (95% CI 0.30-0.99), p = 0.05",
  "6.6% treatment-related deaths with TPF",
  "Conclusion: TPF then cetuximab-RT is not superior to chemo-RT in advanced nodal disease",
 ], read=[ABSTRACT("30016178")], tags=[ABS]),
 E("INTERCEPTOR-GONO (Italy; NCT00999700)", "TPF x3 then cetuximab-RT vs cisplatin-RT, stage III-IVA", [
  "Randomised phase III; slow accrual and incomplete data, so only a futility analysis: 236 of 282 patients evaluable; RT equivalent to 70 Gy in 2 Gy fractions in both arms",
  CIT("32629446"),
  "Median OS 45.2 months with TPF + cetuximab-RT vs 53.6 months with cisplatin-RT; complete response 64% in both arms; no formal comparison possible",
  "Neutropenia and skin toxicity worse with TPF + cetuximab-RT, weight loss worse with cisplatin-RT",
  "Conclusion: the two strategies appear similar in efficacy and toxicity",
 ], read=[ABSTRACT("32629446")], tags=[EARLY, ABS]),
 E("TTCC, cetuximab-RT vs cisplatin-RT after TPF (Spain)", "non-inferiority of cetuximab-RT, unresectable disease responding to induction", [
  "Randomised phase III (2008-2013): 519 patients started TPF x3, 407 then received RT + cisplatin (n = 205) or RT + cetuximab (n = 202); primary endpoint OS, non-inferiority margin HR 1.3; median follow-up 43.9 and 41.1 months",
  CIT("36126605"),
  "Median OS 63.6 months with cisplatin vs 42.9 with cetuximab; HR 1.106 (90% CI 0.888-1.378); no difference in PFS or response",
  "More late neurotoxicity with cisplatin (p = 0.0058); several quality-of-life scores better with cetuximab",
  "Conclusion: non-inferiority of cetuximab-RT not demonstrated",
 ], read=[ABSTRACT("36126605")], tags=[ABS]),
 E("Hypopharynx trial (China; NCT03558035)", "paclitaxel-based TPF x2 then chemo-RT vs chemo-RT alone, locally advanced hypopharynx cancer", [
  "Randomised phase II, 142 randomised and 113 analysed per protocol: paclitaxel 175 mg/m2, cisplatin 75 mg/m2, 5-FU 750 mg/m2 days 1-4, x2, then RT 70 Gy with cisplatin 80 mg/m2 x3, vs RT with cisplatin 100 mg/m2 x3; surgery for poor responders; median follow-up 45.6 months",
  CIT("36447152"),
  "3-year OS 53.1% vs 54.8%, HR 1.004 (95% CI 0.573-1.761), p = 0.988; PFS 40.4% vs 49.5%; larynx preservation 86.7% vs 86.0%",
  "Grade 3-4 haematological toxicity 54.7% vs 10% (p &lt; 0.001)",
  "Conclusion: induction added toxicity without improving survival or larynx preservation",
 ], read=[ABSTRACT("36447152"), FULL("36447152")], tags=[RP2]),
 E("Other small randomised trials", "induction then chemo-RT vs chemo-RT alone", [
  ("Taiwan, pharynx and larynx, n = 151, cisplatin/tegafur-uracil/leucovorin for up to 6 biweekly cycles, median follow-up 54.5 months:", [CIT("29866601"),
   "5-year OS 48.1% with induction vs 53.2% (p = 0.45), but PFS worse (31.8% vs 55.6%, p = 0.015) and locoregional control worse (37.7% vs 56.2%, p = 0.026); a total concurrent cisplatin dose below 150 mg/m2 was more common after induction (46.8% vs 16.2%)"]),
  ("Tak&aacute;csi-Nagy 2015 (Hungary), unresectable, n = 66 randomised, 63 evaluated, TPF x2, median follow-up 63 months:", [CIT("25782685"),
   "3-year OS 43% with induction vs 55%, locoregional control 42% vs 50% (not significant); three deaths from febrile neutropenia after TPF"]),
  ("Korea, hypopharynx and base of tongue, closed early after 36 patients, TPF x2, RT 68.4 Gy in 30 fractions, median follow-up 47.2 months:", [CIT("32241084"),
   "3-year PFS 68% with induction vs 45% (median, p = 0.13); 3-year OS 86% vs 56%; too small to conclude"]),
  ("Dhaka 2022 (India), n = 100, paclitaxel-based TPF x2, RT 66 Gy with cisplatin:", [CIT("36510955"),
   "18-month PFS 55% with induction vs 57% alone (p = 0.8414); more acute toxicity with induction"]),
  ("Gupta 2009 (India), oropharynx, 105 randomised, cisplatin/5-FU x2-3 then weekly cisplatin-RT 66-70 Gy:", [CIT("19276670"),
   "similar response and acute toxicity; DFS and OS reported as better with induction (p &lt; 0.05), without rates in the abstract"]),
  ("Sweden, p16-positive oropharynx, n = 152, TPF x2 then cetuximab-RT vs cetuximab-RT (74.8 Gy for large primaries):", [CIT("37174008"),
   "2-year PFS 84.2% with induction vs 78.4%, p = 0.40; distant metastasis as first relapse in 4 vs 9 patients. De-escalation in HPV-related disease: " + wiki("Head_&_Neck/Oropharynx", "Oropharynx")]),
 ], read=[ABSTRACT("29866601"), FULL("29866601"), ABSTRACT("25782685"), ABSTRACT("32241084"), FULL("32241084"), ABSTRACT("36510955"), ABSTRACT("19276670"), ABSTRACT("37174008")], tags=[RP2]),
 E("CONDOR (Netherlands, DHNS 08-01; NCT00774319)", "TPF x4, then cisplatin 100 mg/m2 3-weekly + conventional RT vs cisplatin 40 mg/m2 weekly + accelerated RT", [
  "Randomised phase II, 65 patients enrolled, stopped early on the advice of the data safety board; primary endpoint feasibility",
  CIT("26655558"),
  "The planned cisplatin dose during RT could be given in only 22% (3-weekly) and 41% (weekly); all but 2 patients received more than 90% of the planned RT",
  "2-year PFS 70% vs 72%, OS 78% vs 79%",
  "Conclusion: cisplatin-based chemo-RT was not feasible after four cycles of TPF",
  ("Quality of life:", [CIT("29230548"), "falls after TPF and further during chemo-RT, back to baseline within 12 months in both arms"]),
 ], read=[ABSTRACT("26655558"), ABSTRACT("29230548")], tags=[RP2, EARLY, ABS]),
 E("Meta-analyses of induction then chemo-RT vs chemo-RT", "published data", [
  ("Budach 2016, 5 trials of TPF, 1,022 patients:", [CIT("26589131"), "OS HR 1.010 (95% CI 0.84-1.21), p = 0.92; PFS HR 0.91 (95% CI 0.75-1.1), p = 0.32"]),
  ("Kim 2016, 6 trials of TPF, 1,280 patients:", [CIT("26582394"), "OS HR 0.92 (95% CI 0.79-1.09); PFS HR 0.82 (95% CI 0.70-0.95), p = 0.009; more complete responses, RR 1.34 (95% CI 1.14-1.56); in non-oropharyngeal cancer OS HR 0.68 (95% CI 0.47-0.99)"]),
  ("Vidal 2017, 1,314 patients:", [CIT("28410291"), "OS HR 0.88 (95% CI 0.75-1.04); disease control HR 0.69 (95% CI 0.57-0.83)"]),
  ("Zhang 2015, 5 trials, 922 patients:", [CIT("26041604"), "no significant difference in OS or PFS; fewer distant metastases (p = 0.006) and more grade 3-4 febrile neutropenia (p = 0.0009) with induction"]),
 ], read=[ABSTRACT(p) for p in ("26589131", "26582394", "28410291", "26041604")], tags=[META, ABS]),
]
SEQ_INTRO = ("Most randomised trials and the pooled analyses show no overall survival gain from induction chemotherapy before chemo-RT, at the cost of more "
 "neutropenia, some toxic deaths and lower concurrent cisplatin doses. GSTTC H&amp;N07 is the main positive trial (OS HR 0.74); its concurrent treatment was chemo-RT or cetuximab-RT. "
 "Distant metastases tend to be fewer with induction. TPF followed by cetuximab-RT did not beat chemo-RT.")

# ---------------------------------------------------------------- Neoadjuvant page
IND_RT = [
 E("MACH-NC 2021, induction part", "locoregional treatment with vs without induction chemotherapy; induction vs concurrent chemotherapy", [
  "Individual patient data meta-analysis of trials randomising 1965-2016: 45 induction comparisons, 7,054 patients, 4,692 deaths, median follow-up 5.7 years",
  CIT("33515668"),
  "OS with vs without induction: HR 0.96 (95% CI 0.90-1.01), p = 0.14, 2.2% at 5 years; EFS HR 0.96 (95% CI 0.90-1.02)",
  "By regimen, OS HR: PF 0.90 (95% CI 0.82-0.99), taxane-PF 0.97 (95% CI 0.82-1.15), others 1.00 (95% CI 0.92-1.09); interaction p = 0.22. Most PF trials had RT alone as comparator, most taxane trials had chemo-RT",
  "Distant failure reduced, HR 0.76 (95% CI 0.66-0.88); locoregional failure not reduced, HR 1.07 (95% CI 0.99-1.15). Less effect on OS with poorer performance status (trend p = 0.03)",
  "Same drugs given during vs before RT (8 trials, 1,214 patients): OS better with concurrent chemotherapy, HR 0.84 (95% CI 0.74-0.95), p = 0.005",
  "Conclusion: the survival benefit of chemotherapy is limited to concurrent use. Whole meta-analysis and network: " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent chemo-RT"),
 ], read=[ABSTRACT("33515668"), FULL("33515668")], tags=[META, IPD]),
 E("GSTTC 1986 trial (Italy)", "cisplatin/5-FU x4 then locoregional treatment vs locoregional treatment alone, stage III-IV", [
  "Randomised phase III, n = 237; operable: surgery + postoperative RT; inoperable: RT 65-70 Gy",
  CIT("15547184"), CIT("8158680"),
  "All patients, OS at 5 and 10 years 23% and 19% with chemotherapy vs 16% and 9% (p = 0.13)",
  "Inoperable: 21% and 16% vs 8% and 6% (p = 0.04). Operable: 31% and 22.7% vs 43.3% and 14.2% (p = 0.73)",
  "Fewer distant metastases with chemotherapy in both groups in the first report",
  "Conclusion: promising for inoperable disease, not for operable disease",
 ], read=[ABSTRACT("15547184"), ABSTRACT("8158680")], tags=[ABS]),
 E("GETTEC oropharynx (France)", "cisplatin/5-FU x3 then locoregional treatment vs locoregional treatment alone", [
  "Randomised, n = 318 (1986-1992); cisplatin 100 mg/m2 and 5-FU 1,000 mg/m2/day x5 days every 21 days; then surgery + RT, or RT alone",
  CIT("11189100"),
  "Median OS 5.1 years with chemotherapy vs 3.3 years (p = 0.03); EFS p = 0.11; same effect whether the local treatment was surgery + RT or RT",
 ], read=[ABSTRACT("11189100")], tags=[ABS]),
 E("Depondt 1993 / Gehanno 1992", "carboplatin 400 mg/m2 + 5-FU x3 then locoregional treatment vs locoregional treatment alone", [
  "Randomised, 324 patients (1988-1991), 300 analysed; complete responders had RT alone instead of the planned surgery; median follow-up 25 months",
  CIT("8233298"), CIT("1390316"),
  "4-year OS 56% with chemotherapy vs 46% and DFS 33% vs 30% (not significant); more locoregional recurrence with chemotherapy, 35% vs 25% (p = 0.04)",
  "Conservative treatment in 57% vs 24% (p = 0.001); 3 toxic deaths (2%)",
 ], read=[ABSTRACT("8233298"), ABSTRACT("1390316")], tags=[ABS]),
 E("Smaller early randomised trials", "induction then RT and/or surgery vs the same without chemotherapy", [
  ("Jaulerry 1992 (two successive trials, 208 patients, cisplatin-based, primary RT):", [CIT("1612948"), "OS and disease-free interval very similar; fewer distant metastases with chemotherapy (p &lt; 0.03)"]),
  ("Mazeron 1992, oropharynx and oral cavity, n = 131, bleomycin, methotrexate, 5-FU, cisplatin:", [CIT("1376306"), "no difference in survival or relapse pattern; median survival 22 vs 29 months"]),
  ("Martin 1990, n = 75, cisplatin/5-FU x3:", [CIT("2211266"), "1-year DFS 73% vs 61% (p = 0.25)"]),
  ("Salvajoli 1992, unresectable stage IV, n = 90, three arms (RT 70 Gy alone, induction, or concurrent chemotherapy):", [CIT("1642879"), "complete response 33% in the chemotherapy arms vs 10%; no OS difference (p = 0.706)"]),
  ("Siodlak 1989, n = 85, VBM regimen then RT vs RT:", [CIT("2465852"), "median survival 46 vs 75 weeks, arms unbalanced; no effect of chemotherapy after adjustment"]),
  ("Toohill 1987, n = 60, cisplatin/5-FU x3:", [CIT("3580158"), "response 85%, but actuarial survival 56% vs 70% without chemotherapy"]),
 ], read=[ABSTRACT(p) for p in ("1612948", "1376306", "2211266", "1642879", "2465852", "3580158")], tags=[ABS]),
 E("Taylor 1994, sequential vs concurrent", "cisplatin/5-FU x3 then RT 70 Gy vs the same drugs given with RT every other week, unresectable disease", [
  "Randomised, 215 patients, 214 analysed",
  CIT("8113846"),
  "PFS better with concurrent treatment (p = 0.003); regional failure 39% vs 55% with the sequence, distant failure 7% vs 10%; no clear survival gain, with more deaths from other causes in the concurrent arm",
 ], read=[ABSTRACT("8113846")], tags=[ABS]),
]
IND_RT_INTRO = ("Pooled individual data show no significant survival gain from induction chemotherapy added to locoregional treatment, although PF regimens and inoperable patients did better in some trials. "
 "Induction reduces distant failure but not locoregional failure, and the same drugs work better during RT. Larynx preservation trials are on the " + wiki("Head_&_Neck/Larynx", "Larynx") + " page, induction before chemo-RT on the "
 + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent chemo-RT") + " page, preoperative chemotherapy on the " + wiki("Head_&_Neck/Post-op", "Post-op") + " page.")

COMBO = [
 E("MACH-NC taxane meta-analysis", "taxane + cisplatin/5-FU (Tax-PF) vs PF induction", [
  "Individual patient data, 5 randomised trials, 1,772 patients, median follow-up 4.9 years",
  CIT("23835714"),
  "OS HR 0.79 (95% CI 0.70-0.89), p &lt; 0.001, absolute benefit 7.4% at 5 years; HR 0.72 (95% CI 0.63-0.83) after excluding the one trial that caused heterogeneity",
  "Progression HR 0.78 (95% CI 0.69-0.87), locoregional failure HR 0.79 (95% CI 0.66-0.94), distant failure HR 0.63 (95% CI 0.45-0.89); no interaction with age, sex, performance status, stage or site",
  "Conclusion: Tax-PF is superior to PF for induction; its precise role in treatment remains to be defined",
  ("Published-data meta-analysis of 7 trials (2015):", [CIT("25977896"), "same direction for 5-year OS and PFS; more febrile neutropenia with Tax-PF, odds ratio 2.36 (95% CI 1.62-3.46)"]),
 ], read=[ABSTRACT("23835714"), ABSTRACT("25977896")], tags=[META, IPD, ABS]),
 E("TAX 323 / EORTC 24971, long-term results", "TPF vs PF x4 then RT, unresectable disease", [
  "Phase III, n = 358 (1999-2002), median follow-up 8.6 years",
  CIT("34425403"),
  "PFS adjusted HR 0.70 (95% CI 0.56-0.88), p = 0.002; OS adjusted HR 0.75 (95% CI 0.60-0.95), p = 0.015",
  "Late effects TPF vs PF: tracheostomy 7% vs 5%, feeding tube dependency 3% vs 6%, gastrostomy 11% vs 11%; second cancers 8% vs 3%",
  "Poorer OS with baseline dysphagia or pain of grade 2 or more, and with higher N stage",
  "Conclusion: lasting benefit of TPF over PF",
 ], read=[ABSTRACT("34425403")], tags=[ABS]),
 E("TAX 324, long-term results (NCT00273546)", "TPF vs PF x3 then carboplatin-RT", [
  "Phase III, n = 501, median follow-up 72.2 months",
  CIT("21233014"),
  "5-year OS 52% with TPF vs 42% with PF, HR 0.74 (95% CI 0.58-0.94); median OS 70.6 vs 34.8 months (p = 0.014)",
  "Median PFS 38.1 vs 13.2 months, HR 0.75 (95% CI 0.60-0.94)",
  "Feeding tube dependence 3% vs 11%, tracheostomy 7% vs 11% (not significant)",
  "Conclusion: patients who are candidates for induction should receive TPF",
 ], read=[ABSTRACT("21233014"), FULL("21233014")]),
 E("China, dose-modified TPF vs PF (NCT00995293)", "docetaxel 60 mg/m2, cisplatin 60 mg/m2, 5-FU vs cisplatin 75 mg/m2, 5-FU, x3-4", [
  "Randomised phase III, 219 patients (108 TPF, 111 PF); primary endpoint PFS",
  CIT("31830347"),
  "Median PFS 400 vs 342 days, HR 0.75 (95% CI 0.53-1.06), p = 0.227; response 76.3% vs 52.9% (p = 0.001), equal after RT (75.0% vs 73.9%)",
  "Conclusion: no significant PFS gain with the lower-dose triplet",
 ], read=[ABSTRACT("31830347")], tags=[ABS]),
 E("Tata Memorial, TPF vs docetaxel-platinum (India)", "2 cycles before a decision on surgery, borderline resectable oral cancer", [
  "Randomised phase III, n = 495 (247 TPF, 248 docetaxel-platinum); primary endpoint OS",
  CIT("38306841"),
  "5-year OS 23.9% (95% CI 18.1-30.1) with TPF vs 18.5% (95% CI 13.8-23.7), HR 0.778 (95% CI 0.637-0.952), p = 0.015",
  "43.8% became resectable and 34.5% had surgery; 5-year OS 50.7% with surgery vs 5% without",
  "Grade 3 or worse toxicity 72.5% with TPF vs 39.1% (p &lt; 0.0001)",
  "Conclusion: TPF improves survival over the doublet, with more but manageable toxicity",
 ], read=[ABSTRACT("38306841")], tags=[ABS]),
 E("Cetuximab in the induction regimen", "randomised phase II trials", [
  ("AGMT (Austria), n = 100, docetaxel/cisplatin/cetuximab vs TPF, both then cetuximab-RT:", [CIT("34022697"), "response 3 months after RT 74.5% vs 63.3% (p = 0.109); OS at 400 days 86.1% vs 78.5%; less haematological and more skin toxicity"]),
  ("Korea (NCT00623558), n = 92, docetaxel/cisplatin with vs without cetuximab, then chemo-RT with vs without cetuximab:", [CIT("26304911"), "response to induction 81% vs 82%; 3-year PFS 70% vs 56% (p = 0.359), OS 88% vs 74% (p = 0.313); lower completion rate with cetuximab"]),
  ("Haddad 2019, n = 136, paclitaxel/carboplatin/cetuximab vs cetuximab-TPF, stratified by HPV and T stage, median follow-up 3.2 years:", [CIT("30596812"), "2-year PFS 89% vs 88%; both better than a historical control in the risk group chosen"]),
  "Trials that added cetuximab to induction and to the concurrent phase together: " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent chemo-RT"),
 ], read=[ABSTRACT(p) for p in ("34022697", "26304911", "30596812")], tags=[RP2, ABS]),
 E("Schedules and other drug combinations", "small randomised trials", [
  ("India, n = 82, weekly vs 3-weekly TPF:", [CIT("32850394"), "response 75.6% vs 73.1%; severe neutropenia mainly in the 3-weekly arm, better creatinine clearance with weekly treatment"]),
  ("China (NCT03117257), n = 128, docetaxel/lobaplatin then lobaplatin-RT vs TPF then cisplatin-RT, median follow-up 42 months:", [CIT("37985501"), "5-year OS 52.5% vs 52.9% (p = 0.841); grade 3-4 neutropenia 14% vs 53%, more thrombocytopenia with lobaplatin during RT (15% vs 3%)"]),
  ("Rivera 2008, n = 206, cisplatin/UFT/vinorelbine vs PF:", [CIT("17901953"), "complete response 31% vs 36%; 5-year OS 49% vs 34%, HR 0.67 (95% CI 0.47-0.95); febrile neutropenia 20% vs 3%"]),
  ("Fonseca 2005, n = 83, docetaxel/cisplatin vs PF:", [CIT("15908196"), "response 70% vs 69%; similar efficacy"]),
  ("De Andr&eacute;s 1995, stage IV, 95 patients at the interim analysis that stopped the trial, carboplatin/5-FU vs cisplatin/5-FU:", [CIT("7751897"), "better response (p = 0.04), DFS and OS with cisplatin"]),
  ("Pr&eacute;vost 2005, n = 197, cisplatin/etoposide vs cisplatin/5-FU:", [CIT("16077990"), "response about 15% higher with cisplatin/5-FU; no survival difference; 8 septic deaths"]),
 ], read=[ABSTRACT(p) for p in ("32850394", "37985501", "17901953", "15908196", "7751897", "16077990")], tags=[ABS]),
]
COMBO_INTRO = ("Adding a taxane to cisplatin/5-FU improves survival over cisplatin/5-FU alone (individual patient data HR 0.79), and the benefit in TAX 323 and TAX 324 lasted beyond 5 years. "
 "A lower-dose triplet did not reach significance in China, while the full triplet beat a doublet in borderline resectable oral cancer in India. "
 "These trials compare induction regimens with each other: they do not show that induction is better than chemo-RT alone. Cetuximab in the induction regimen has no proven survival benefit.")

KN = [
 E("KEYNOTE-689 (international; NCT03765918)", "perioperative pembrolizumab + standard treatment vs standard treatment alone, resectable stage III-IVA", [
  "Open-label randomised phase III, n = 714 (363 vs 351), randomised December 2018 to October 2023; oral cavity 61%, larynx 22%, oropharynx 10%, hypopharynx 8%; HPV-positive oropharynx 4%, CPS below 1 in 3.8%; stage IVA about 74% of those operated on",
  ("Treatment:", ["pembrolizumab 200 mg every 3 weeks: 2 cycles before surgery, 3 with postoperative RT, then 12 alone",
   "both arms: surgery, then RT 60 Gy in 30 fractions (low risk), 66 Gy in 33 fractions with cisplatin 100 mg/m2 every 3 weeks x3 (high risk), or 70 Gy in 35 fractions with cisplatin (gross residual disease)"]),
  "Primary endpoint event-free survival (EFS), tested in turn in CPS 10 or more, CPS 1 or more, then all patients; first interim analysis, median follow-up 38.3 months",
  CIT("40532178"),
  ("EFS at 36 months, pembrolizumab vs control:", [
   "CPS 10 or more: 59.8% vs 45.9%, HR 0.66 (95% CI 0.49-0.88), p = 0.004",
   "CPS 1 or more: 58.2% vs 44.9%, HR 0.70 (95% CI 0.55-0.89), p = 0.003; median 59.7 vs 29.6 months",
   "All: 57.6% vs 46.4%, HR 0.73 (95% CI 0.58-0.92), p = 0.008",
   "CPS below 1: too few patients to judge"]),
  "Pattern of failure: distant metastases-free survival at 36 months 59.1% vs 49.9%, HR 0.71 (95% CI 0.56-0.90); locoregional recurrence at 36 months 13.4% vs 14.3%, HR 0.92 (95% CI 0.61-1.41)",
  "OS immature: 3-year OS 68.2% vs 59.2% with CPS 10 or more, HR 0.72 (95% CI 0.52-0.98), boundary not crossed; 69.0% vs 60.2% with CPS 1 or more. No later OS report found up to 26 December 2026; the FDA has asked for the final OS analysis (report due May 2027)",
  ("Surgery and pathology:", [
   "operated on: about 88% in each arm; major pathological response 9.4% vs 0, complete response 3.0%",
   "clear (R0) margins 89.1% vs 84.7%; high-risk pathology 32.5% vs 44.4%; cisplatin with postoperative RT 38.9% vs 50.5%"]),
  "Toxicity: grade 3 or worse treatment-related 44.6% vs 42.9%, deaths 1.1% vs 0.3%; grade 3 or worse immune-mediated 10.0% with pembrolizumab",
  "Conclusion: perioperative pembrolizumab improved EFS and did not reduce the chance of having surgery",
 ], read=[ABSTRACT("40532178"),
   ("ASCO Post, May 2025 (AACR 2025, CT001)", "https://ascopost.com/articles/2025/05-may/addition-of-perioperative-pembrolizumab-to-standard-of-care-in-newly-diagnosed-locally-advanced-head-and-neck-cancer/"),
   ("ASCO Post, June 2025", "https://ascopost.com/articles/2025/06-june/perioperative-pembrolizumab-in-locally-advanced-head-and-neck-cancer/"),
   ("ASCO Post, September 2025 (ASCO 2025)", "https://ascopost.com/articles/2025/09-september/perioperative-pembrolizumab-plus-surgery-and-risk-adapted-standard-adjuvant-therapy-shows-benefit-in-locally-advanced-head-and-neck-cancer/"),
   ("ASTRO 2026 Head and Neck Symposium news", "https://www.astro.org/meetings-and-education/micro-sites/2026/head-and-neck-symposium/daily-news/abstract_7"),
   ("DEGRO statement", "https://scidok.sulb.uni-saarland.de/bitstream/20.500.11880/41819/1/s00066-026-02511-6.pdf"),
   ("Cancer Network, October 2025", "https://www.cancernetwork.com/view/neoadjuvant-pembrolizumab-radiotherapy-earns-eu-approval-in-hnscc-group"),
   ("FDA approval letter", "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/125514Orig1s180.pdf")]),
 E("KEYNOTE-689, results by surgical findings (ASCO 2026)", "exploratory analysis of the 630 patients who had surgery (322 vs 308)", [
  "Adkins D, Haddad RI, Tao Y, et al. J Clin Oncol 2026;44(suppl 16):abstract 6057",
  "Extranodal extension 25.5% vs 36.4%, positive margins 19.9% vs 29.9%, downstaging 45.7% vs 36.4%",
  ("EFS HR, pembrolizumab vs control:", ["R0 resection 0.67 (95% CI 0.50-0.88)", "positive margins 0.58 (95% CI 0.36-0.93), negative 0.78 (95% CI 0.57-1.07)", "extranodal extension 0.77 (95% CI 0.52-1.15), none 0.74 (95% CI 0.53-1.05)"]),
  "These groups are defined after neoadjuvant treatment, so the arms are no longer strictly comparable",
 ], read=[("OncLive, July 2026", "https://www.onclive.com/view/neoadjuvant-adjuvant-pembrolizumab-yields-efs-benefits-regardless-of-surgical-outcomes-in-hnscc")], tags=[CONG]),
 E("CAMORAL (China; ChiCTR2000037980)", "perioperative camrelizumab + chemotherapy vs upfront surgery, resectable stage III-IVB", [
  "Randomised phase II, 4 hospitals, n = 125 (63 vs 62; 82.4% oral cavity), 2020-2024: camrelizumab 200 mg, nab-paclitaxel and carboplatin or cisplatin x2, surgery, risk-adapted RT (none required after a pathological complete response), then camrelizumab up to 15 cycles; control surgery then risk-adapted RT or chemo-RT; primary endpoint 2-year EFS; median follow-up 24.6 months",
  CIT("43018983"),
  "2-year EFS 77.8% (95% CI 63.6-87.0) vs 46.1% (95% CI 31.3-59.6), HR 0.34 (95% CI 0.17-0.68), p = 0.001; 2-year OS 92.0% vs 69.1%, HR 0.25 (95% CI 0.10-0.64)",
  "Distant metastasis-free survival HR 0.15 (95% CI 0.03-0.68); locoregional recurrence-free survival HR 0.61 (95% CI 0.28-1.30)",
  "Major pathological response 47.6%, complete 25.4%; surgery in 92.1% vs 91.9%; postoperative RT in 61.9% vs 72.6%",
  "Grade 3 or worse adverse events 79.4% vs 56.5%; one fatal event, in the control arm",
  "Conclusion: better EFS with manageable toxicity; a phase III trial is needed",
 ], read=[ABSTRACT("43018983"), FULL("43018983")], tags=[RP2]),
 E("IT-MATTERS, leukocyte interleukin injection (Multikine; NCT01265849)", "3 weeks of peritumoral and perilymphatic injection before standard treatment vs standard treatment, resectable stage III-IVA oral cavity and soft palate", [
  "Open-label randomised phase III, n = 923, 3:1:3 to injection + CIZ (cyclophosphamide, indomethacin, zinc), injection alone, or control; then surgery and RT 60-70 Gy, with chemotherapy if high risk; primary endpoint OS; median follow-up 56 months",
  CIT("40191245"),
  "Negative in the whole population: OS log-rank p = 0.41",
  "Low-risk pathology (n = 380, defined after surgery): 5-year OS 62.7% with injection + CIZ vs 48.6%, HR 0.68 (95% CI 0.48-0.95). High-risk pathology (n = 467): OS significantly better in the control arm (p = 0.046), which the authors link to the 3-week delay",
  "Objective response before surgery in 8.5% of injected patients (45 of 529)",
  ("PD-L1 analysis:", [CIT("42537452"), "N0 and PD-L1 tumour score below 10%: OS HR 0.34 (p = 0.0012); a subgroup finding"]),
  "Authors' conclusion: OS benefit in low-risk and in N0, PD-L1-low disease. Comment: the primary comparison was negative, and risk groups are known only after surgery",
 ], read=[ABSTRACT("40191245"), FULL("40191245"), ABSTRACT("42537452")]),
 E("Neoadjuvant immunotherapy: randomised phase II trials", "two immunotherapy regimens compared; none has a standard-treatment arm", [
  ("Liu 2025 (NCT04649476), oral cavity, n = 68, camrelizumab x3 with vs without TPF x2, median follow-up 32 months:", [CIT("39889711"), "major pathological response 76.4% vs 14.7%; 2-year EFS 91.2% vs 52.9%, OS 94.1% vs 91.2%; non-comparative design"]),
  ("Schoenfeld 2020 (NCT02919683), oral cavity, n = 29, nivolumab with or without ipilimumab:", [CIT("32852531"), "pathological response 73% with the combination vs 54%; response above 90% in 4 patients; grade 3-4 events in 5 vs 2; 1-year PFS 85%"]),
  ("Kim 2024, n = 48, one dose of durvalumab with or without tremelimumab, then (chemo-)RT and durvalumab:", [CIT("38457288"), "surgery in 45; distant recurrence-free survival better with the combination"]),
  ("CIAO (NCT03144778), oropharynx (86% p16-positive), n = 28, durvalumab with or without tremelimumab:", [CIT("32269052"), "no difference in CD8 infiltration (p = 0.97); response 43% in each arm; major pathological response 29% overall"]),
  ("Luginbuhl 2022 (NCT03238365), nivolumab with or without tadalafil, 46 evaluable:", [CIT("34911681"), "pathological response of 20% or more in 54%, complete in 7%"]),
  ("Mastrolonardo 2025 (NCT03854032), n = 42, nivolumab with or without the IDO1 inhibitor BMS-986205:", [CIT("39585339"), "no gain in radiological response (p = 0.909); responders had 4 more weeks of treatment before surgery"]),
  ("INSPIRE (NCT02609386), oral cavity, n = 96, IRX-2 cytokine regimen vs the same without IRX-2:", [CIT("32738599"), "more CD8 infiltration (p = 0.01); no survival data in this interim report"]),
 ], read=[ABSTRACT(p) for p in ("39889711", "32852531", "38457288", "32269052", "34911681", "39585339", "32738599")] + [FULL("39889711")], tags=[RP2]),
 E("Neoadjuvant immunotherapy: single-arm trials that led to phase III", "pembrolizumab, nivolumab, nivolumab + ipilimumab, nivolumab + chemotherapy", [
  ("Pembrolizumab x1 (NCT02296684), HPV-unrelated, n = 36:", [CIT("32665297"), "pathological response of 50% or more in 22%, no complete response; 1-year relapse 16.7% (95% CI 3.6-41.4) with high-risk pathology"]),
  ("Pembrolizumab before surgery and with RT 60-66 Gy (weekly cisplatin if high risk), n = 92, median follow-up 28 months:", [CIT("35338369"), "1-year DFS 80% (95% CI 71-90): 96% with intermediate-risk and 66% with high-risk pathology; 93% with vs 72% without pathological response"]),
  ("CheckMate 358 (NCT02488759), nivolumab x2, 26 HPV-positive and 26 HPV-negative:", [CIT("34083421"), "radiological response 12.0% and 8.3%; pathological regression in 23.5% and 5.9%, no complete response"]),
  ("IMCISION (NCT03003637), n = 32, nivolumab x2, with ipilimumab x1 in 26:", [CIT("34937871"), "major pathological response in 35% of evaluable patients with the combination; grade 3-4 immune events 38%; no recurrence in these responders at a median 24.0 months"]),
  ("Nivolumab + carboplatin/paclitaxel, n = 34:", [CIT("41385730"), "complete response at the primary site in 45%, major response in 73%; 3-year OS 83%"]),
 ], read=[ABSTRACT(p) for p in ("32665297", "35338369", "34083421", "34937871", "41385730")] + [FULL("35338369")], tags=[SA2]),
 E("Neoadjuvant SBRT + immunotherapy", "stereotactic RT to the gross tumour before surgery", [
  ("NIRT (NCT03247712), phase Ib, n = 21, 40 Gy in 5 or 24 Gy in 3 fractions in one week, with or without nivolumab:", [CIT("33963014"), "major pathological response 86%, complete 67%; clinical to pathological downstaging 90%; no surgical delay"]),
  ("Darragh 2022 (NCT03635164), phase I/Ib, HPV-unrelated, n = 21, SBRT + one dose of durvalumab:", [CIT("36434392"), "major or complete pathological response 75% (95% CI 51.6-100), 89% at 24 Gy; OS 80.1% and locoregional control 75.8% at a median follow-up of 16 months"]),
  "Very small series without a control arm: the high response rates are not evidence of better survival",
 ], read=[ABSTRACT("33963014"), ABSTRACT("36434392")], tags=["Phase I"]),
 E("Response-adapted treatment after neoadjuvant chemo-immunotherapy", "less surgery or less RT for good responders", [
  ("REMATCH (China), single-arm phase II, n = 50, penpulimab + nab-paclitaxel/cisplatin x3, smaller resection if the primary shrank by 50% or more:", [CIT("42717678"), "2-year DFS 90% (95% CI 77-96) after reduced-volume surgery (n = 42) vs 20% after standard-volume surgery in poor responders (n = 5); larynx kept in all larynx and hypopharynx cancers of the first group"]),
  ("NCT05476965 (China), phase II, n = 30, sintilimab + chemotherapy, postoperative RT 0-54 Gy after a major pathological response:", [CIT("42946703"), "major response 59.1%; 2-year DFS 100% with reduced RT vs 55.6% in non-responders with standard RT"]),
  ("DEPEND (USA; NCT03944915), HPV-negative stage IVA-B without surgery, n = 36, nivolumab + carboplatin/paclitaxel then 66 Gy without elective volumes if response of 50% or more, otherwise 70-75 Gy:", [CIT("40048190"), "deep response 53% (95% CI 35-70); 2-year PFS 66%, OS 73%; mucositis 74% vs 94%"]),
  ("Meta-analysis 2026, 4 studies of response-adapted surgery (202 patients) vs 11 of planned surgery (403):", [CIT("42585750"), "pooled EFS 83.3% vs 82% (p = 0.751) and OS 92.3% vs 91.4%; indirect comparison"]),
  "Responders do better whatever the later treatment, so these data do not prove that less treatment is safe. HPV-related disease: " + wiki("Head_&_Neck/Oropharynx", "Oropharynx"),
 ], read=[ABSTRACT(p) for p in ("42717678", "42946703", "40048190", "42585750")], tags=[SA2, ABS]),
 E("Meta-analyses of neoadjuvant immunotherapy", "mostly single-arm studies", [
  ("Baratz 2026, 23 prospective studies, 751 patients:", [CIT("41817516"), "major or complete pathological response 66% (95% CI 58-73) with chemo-immunotherapy, 18% (95% CI 6-29) with two immunotherapy drugs, 6% (95% CI 3-9) with one"]),
  ("Mastrolonardo 2026, 368 patients:", [CIT("41410931"), "major pathological response associated with better DFS, HR 0.34 (95% CI 0.12-0.93), not with OS"]),
  ("Ye 2026, 44 studies including 7 randomised, 1,688 patients:", [CIT("41504501"), "chemo-immunotherapy: complete pathological response 40% (95% CI 35-44), 2-year OS 91%; ranked first in the network for response"]),
  ("Widjaja 2025, 15 studies, 459 patients:", [CIT("39645552"), "complete pathological response 30.1% with chemo-immunotherapy vs 1.4% with immunotherapy alone; grade 3 or worse events 22.9% vs 8.5%"]),
  ("Masarwy 2021, 10 studies, 344 patients:", [CIT("34473219"), "immunotherapy alone: major pathological response 9.7% (95% CI 3.1-18.9) in the primary; surgical delay 0%"]),
  ("Liu 2026, 9 studies, 2,507 patients, chemo-immunotherapy vs chemotherapy before local treatment:", [CIT("41671415"), "more complete pathological responses, odds ratio 6.07 (95% CI 2.39-15.43); no difference in OS or PFS; more grade 3 or worse events, odds ratio 1.32 (95% CI 1.09-1.61)"]),
 ], read=[ABSTRACT(p) for p in ("41817516", "41410931", "41504501", "39645552", "34473219", "41671415")], tags=[META, ABS]),
]
KN_INTRO = ("KEYNOTE-689 is the first positive phase III trial of perioperative immunotherapy: pembrolizumab before surgery, with postoperative RT and after it improves event-free survival, mainly through fewer distant metastases; "
 "locoregional control is unchanged and overall survival is not mature. Chemotherapy given with immunotherapy before surgery is followed by far more pathological responses (about 66% vs 6% in pooled series), but only one randomised phase II trial (CAMORAL) comparing it with upfront surgery "
 "has reported, and no comparison with perioperative pembrolizumab was found. The older cytokine approach (IT-MATTERS) was negative overall. Nivolumab added only after surgery (NIVOPOSTOP) is on the " + wiki("Head_&_Neck/Post-op", "Post-op") + " page.")

# ---------------------------------------------------------------- Post-op page: resectable disease, chemotherapy or chemo-RT before surgery
SURG = [
 E("MACH-NC, trials with surgery", "chemotherapy added to a surgical locoregional treatment", [
  "Individual patient data, 24 trials (1965-2000), 5,000 patients",
  CIT("31345376"),
  "OS HR 0.92 (95% CI 0.85-0.99), p = 0.02, for all timings; greatest effect with concurrent chemotherapy, HR 0.79 (95% CI 0.69-0.92); induction did not improve OS",
 ], read=[ABSTRACT("31345376")], tags=[META, IPD, ABS]),
 E("Chinese TPF trial (Zhong), long-term results (NCT01542931)", "TPF x2 then surgery + postoperative RT vs upfront surgery + postoperative RT, stage III-IVA oral cavity", [
  "Phase III, n = 256; later reports of the 2013 trial quoted above, at median follow-up of 70 and then 131 months",
  CIT("26124084"), CIT("33471949"),
  "10-year OS 56.3% with TPF vs 51.6%, DFS 50.8% vs 43.0%, distant metastases 7.8% vs 12.5%: no significant difference",
  "Clinical N2 subgroup: OS better with TPF at 70 months, HR 0.466 (95% CI 0.221-0.98)",
  "Favourable pathological response (10% or less viable tumour) in 27.7%, complete in 13.4%; these patients did better than the control arm (OS HR 0.347, 95% CI 0.149-0.806, at 70 months)",
  "Conclusion: no survival gain from TPF; pathological response is a candidate surrogate endpoint",
 ], read=[ABSTRACT("26124084"), FULL("26124084"), FULL("33471949")]),
 E("Italian oral cavity trial (Licitra, Bossi)", "cisplatin/5-FU x3 then surgery vs surgery, resectable T2-T4 N0-N2", [
  "Randomised phase III (1989-1999): 195 patients in the first report, 198 in the long-term one; postoperative RT for risk factors in both arms; median follow-up 11.5 years",
  CIT("12525526"), CIT("24401930"),
  "5-year OS 55% in both arms; long-term OS (p = 0.3402), locoregional relapse (p = 0.6337) and distant metastasis (p = 0.1527) not different",
  "Less mandibular resection (31% vs 52%) and less postoperative RT (33% vs 46%) with chemotherapy; three toxic deaths",
  "10-year OS 76.2% after a pathological complete response vs 41.3% without",
  "Conclusion: no survival benefit; fewer mutilating operations and less RT",
 ], read=[ABSTRACT("12525526"), ABSTRACT("24401930")], tags=[ABS]),
 E("Tata Memorial mandible preservation trial (CTRI/2015/11/006396)", "TPF x2 then surgery according to the residual tumour + chemo-RT vs segmental resection + adjuvant treatment", [
  "Randomised phase II, n = 68; cT2-T4 oral cavity cancer close to the mandible without bone erosion; median follow-up 3.6 years",
  CIT("34871101"),
  "Mandible preserved in 47% (95% CI 31.49-63.24) with chemotherapy; DFS HR 0.911 (95% CI 0.516-1.607), OS HR 0.899 (95% CI 0.510-1.587)",
  "Grade 3 toxicity 41.2% and grade 4 32.4% with chemotherapy",
  "Conclusion: possible role in mandible preservation; needs a phase III trial",
 ], read=[ABSTRACT("34871101")], tags=[RP2, ABS]),
 E("DOSAK (Germany)", "RT 36 Gy in 18 fractions + low-dose cisplatin then radical surgery vs surgery alone, oral cavity and oropharynx", [
  "Randomised, 268 patients (127 vs 141), T2-4 N0-3; cisplatin 12.5 mg/m2 x5 in the first week; surgery after 10-14 days",
  CIT("7930766"),
  "Locoregional recurrence 15.6% vs 31% and deaths 18.6% vs 28%, in favour of preoperative chemo-RT (p &lt; 0.05 for survival)",
  "The control arm had no postoperative RT",
 ], read=[ABSTRACT("7930766")], tags=[ABS]),
 E("Preoperative chemo-RT vs preoperative RT (China, Yi 2017)", "weekly cisplatin 30 mg/m2 + RT vs RT alone, resectable stage III-IVB", [
  "Randomised phase III, n = 222 (104 vs 118); 50 Gy in 25 fractions, then surgery if the primary shrank by less than 80%, otherwise a boost to 70 Gy; median follow-up 59 months",
  CIT("28179586"),
  "5-year OS 53.8% vs 39.0%, HR 0.74 (95% CI 0.50-1.10), p = 0.13; PFS 53.2% vs 38.7%, HR 0.69 (95% CI 0.47-1.01); distant metastasis-free survival 80.4% vs 68.1%, HR 0.53 (95% CI 0.28-0.98)",
  "Larynx and hypopharynx: PFS HR 0.52 (95% CI 0.30-0.89), OS HR 0.59 (95% CI 0.35-1.02)",
  "Grade 3 or worse haematological toxicity 16.3% vs 0.8%; similar surgical complications",
  "Conclusion: cisplatin did not improve OS but reduced distant metastases",
 ], read=[ABSTRACT("28179586"), FULL("28179586")]),
 E("Other randomised trials before surgery", "small or older", [
  ("EORTC, n = 222 (1978-1984), intra-arterial vincristine/bleomycin then surgery vs surgery:", [CIT("1718348"), "floor of mouth: median survival 7 vs 3 years; oropharynx and posterior oral cavity: 3 years in both arms"]),
  ("Volling 1999, oral cavity and tonsil T2-3 N0-2, n = 144, carboplatin/5-FU x3 then surgery + RT vs surgery + RT:", [CIT("10550374"), "OS 58% vs 45% (not significant), DFS 61% vs 43% (p = 0.03)"]),
  ("Maipang 1995, n = 54, cisplatin/bleomycin/methotrexate x2:", [CIT("7539873"), "3-year survival 60% vs 57%"]),
  ("Kohno 2000, n = 32, cisplatin/etoposide/mitomycin:", [CIT("10939428"), "5-year OS 83% vs 62% (p = 0.33) in 24 analysed patients"]),
  ("Ren 2021 (ChiCTR1800014391), oral cavity, n = 120, TPF x2 with vs without hyperthermia then surgery + RT:", [CIT("34134574"), "clinical response 65.45% vs 40.00% (p = 0.0088); better DFS, same OS"]),
  ("Aishna 2025 (India), borderline resectable oral cavity, n = 57, preoperative chemo-RT vs surgery + adjuvant treatment:", [CIT("40616538"), "clear margins in 84.6% after chemo-RT; complete response at the primary in 11.53%; no survival data"]),
 ], read=[ABSTRACT(p) for p in ("1718348", "10550374", "7539873", "10939428", "34134574", "40616538")], tags=[ABS]),
 E("Borderline resectable oral cancer, Tata Memorial cohort", "neoadjuvant chemotherapy to make surgery possible", [
  "Retrospective, 3,266 patients, mostly buccal mucosa; surgery if the tumour became resectable",
  CIT("37988838"),
  "32.5% responded; 929 patients had surgery; 10-year OS 21.8% with vs 4.1% without surgery (p &lt; 0.001), and 21% with more than two drugs vs 5.1% with two (p &lt; 0.001); selection explains part of this",
  "Randomised comparison of the two regimens: " + wiki("Head_&_Neck/Neoadjuvant_Chemo", "Neoadjuvant chemotherapy"),
 ], read=[ABSTRACT("37988838")], tags=[RETRO, ABS]),
 E("Meta-analyses of chemotherapy before surgery", "published data", [
  ("Quan 2026, 9 randomised trials, 1,601 patients:", [CIT("41946198"), "OS HR 0.95 (95% CI 0.82-1.11), DFS HR 0.87 (95% CI 0.70-1.08); with PF or TPF only, DFS HR 0.76 (95% CI 0.61-0.94), OS HR 0.86 (95% CI 0.70-1.06)"]),
  ("Lau 2016, oral cavity, 27 trials, 2,872 patients:", [CIT("27688112"), "OS HR 0.947 (95% CI 0.85-1.05); locoregional recurrence RR 0.778 (95% CI 0.622-0.972)"]),
  ("Marta 2015, oral cavity, two phase III trials (451 patients):", [CIT("26318725"), "no overall benefit; OS benefit in cN2 with individual data"]),
  ("Kende 2024, oral cavity, 3 randomised and 5 retrospective studies, 1,373 patients:", [CIT("37088590"), "no difference in OS (p = 0.41); fewer positive margins (p = 0.007)"]),
  ("Ma 2013, 14 trials, 2,099 patients:", [CIT("23497185"), "no difference in OS or locoregional recurrence; distant metastasis 8% lower (95% CI 1-16)"]),
 ], read=[ABSTRACT(p) for p in ("41946198", "27688112", "26318725", "37088590", "23497185")], tags=[META, ABS]),
]
SURG_INTRO = ("Chemotherapy before surgery has not improved overall survival in any large trial or meta-analysis of resectable disease. It lowers the number of mandibular resections and positive margins, and patients with a major pathological response do well. "
 "A benefit in clinical N2 disease is a subgroup finding, now being tested in India (SurVIC). Preoperative immunotherapy is on the " + wiki("Head_&_Neck/Neoadjuvant_Chemo", "Neoadjuvant") + " page.")

EHNS_READ = "Source: " + CIT("33239190") + " Read at " + a("https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf", "University of Milan repository copy") + "."
SEOM = a("https://link.springer.com/article/10.1007/s12094-026-04240-9", "SEOM-TTCC clinical guidelines for the treatment of head and neck cancer (2025), Clin Transl Oncol 2026;28:2056-2067")
G_IND = G("after:Induction_Chemotherapy:_Combinations", "Induction chemotherapy: EHNS-ESMO-ESTRO 2020, SEOM-TTCC 2025, Cancer Care Ontario 2017", [
 ("EHNS-ESMO-ESTRO, larynx preservation:", "three cycles of TPF then RT alone is a validated option.", "[I, A]"),
 ("EHNS-ESMO-ESTRO, other situations:", "induction is not recommended routinely; induction then chemo-RT has not proved better than chemo-RT alone." + refs(GR("DeCIDE", "25049329"), GR("PARADIGM", "23414589"), GR("Hitt 2014", "24256848")), "[I, A]; [I, E] for induction then chemo-RT"),
 ("SEOM-TTCC, resectable disease:", "no evidence supports induction chemotherapy before surgery.", "I, A"),
 ("SEOM-TTCC, regimen:", "TPF when induction is chosen, for fit patients; then cisplatin-RT rather than cetuximab-RT whenever possible." + refs(GR("TTCC phase III", "36126605")), "I, A"),
 ("Cancer Care Ontario:", "induction is not recommended routinely to improve survival; its use should be limited to patients who need rapid tumour shrinkage, and to larynx preservation.", ""),
], EHNS_READ + " " + SEOM + ". " + CIT("28490940") + " (abstract).")
G_IO = G("after:Induction_Chemotherapy:_Combinations", "Perioperative pembrolizumab: approvals and statements 2025-2026", [
 ("FDA (June 2025) and European Commission (October 2025):", "approved for resectable locally advanced disease with PD-L1 CPS 1 or more: alone before surgery, then with postoperative RT with or without cisplatin, then alone.", ""),
 ("NICE TA1145 (April 2026):", "an option within the marketing authorisation, under a commercial arrangement.", ""),
 ("SEOM-TTCC 2025:", "perioperative pembrolizumab (2 cycles before, 15 after surgery) improves EFS; CPS 1 or more for the approved use.", "I, A"),
 ("DEGRO 2026, testing and decision:", "PD-L1 CPS for all resectable locally advanced cancers; multidisciplinary decision, taken on the primary modality first; immunotherapy is not a means of making borderline tumours operable.", ""),
 ("DEGRO 2026, by site:", "recommended for resectable locally advanced oral cavity cancer and for T4a N0-2 larynx or hypopharynx cancer with planned laryngectomy; not for HPV-positive oropharynx, nor when larynx-preserving treatment is feasible; can be considered in HPV-negative oropharynx and hypopharynx cancer; no recommendation for T4b or N3.", ""),
 ("China 2025:", "a national expert consensus on neoadjuvant therapy with 28 recommendations exists (abstract only, recommendations not readable).", ""),
], "Sources: " + "; ".join([
  a("https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-neoadjuvant-and-adjuvant-pembrolizumab-resectable-locally-advanced-head-and-neck", "FDA"),
  a("https://www.merck.com/news/european-commission-approves-keytruda-pembrolizumab-as-part-of-a-treatment-regimen-for-adults-with-resectable-locally-advanced-head-and-neck-squamous-cell-carcinoma-la-hnscc-expressing-pd-l1/", "European Commission approval (company release)"),
  a("https://www.nice.org.uk/guidance/ta1145/chapter/1-Recommendation", "NICE TA1145"), SEOM]) + ". " + CIT("41701314") + " Read at "
  + a("https://scidok.sulb.uni-saarland.de/bitstream/20.500.11880/41819/1/s00066-026-02511-6.pdf", "Saarland University repository copy") + ". " + CIT("40399123"))

BOXES = [
 (N, S("after:Induction_Chemotherapy_vs_RT_Alone", "Induction chemotherapy vs none (added December 2026)", IND_RT, intro=IND_RT_INTRO)),
 (N, S("after:Induction_Chemotherapy:_Combinations", "Induction regimens (added December 2026)", COMBO, intro=COMBO_INTRO)),
 (N, G_IND),
 (N, S("after:Induction_Chemotherapy:_Combinations", "Neoadjuvant and perioperative immunotherapy (added December 2026)", KN, intro=KN_INTRO)),
 (N, G_IO),
 (C, S("after:Induction_Chemotherapy_with_Concurrent_Chemo-RT", "Induction chemotherapy then chemo-RT (added December 2026)", SEQ, intro=SEQ_INTRO)),
 (O, S("after:Resectable_Cancers_of_Head_and_Neck", "Chemotherapy or chemo-RT before surgery (added December 2026)", SURG, intro=SURG_INTRO)),
]
NAMES = {
 N: ["KEYNOTE-689", "CAMORAL (camrelizumab)", "IT-MATTERS (Multikine)", "neoadjuvant immunotherapy phase II trials and meta-analyses", "neoadjuvant SBRT + immunotherapy", "MACH-NC (induction; taxanes)", "TAX 323 and TAX 324 long-term", "GSTTC 10-year", "GETTEC", "TPF vs doublet (Tata)", "TPF vs PF (China)",
     "guidelines: EHNS-ESMO-ESTRO, SEOM-TTCC, DEGRO, NICE"],
 C: ["TTCC 2014", "DeCIDE", "PARADIGM", "GSTTC H&N07", "GORTEC 2007-02", "INTERCEPTOR-GONO", "TTCC cetuximab-RT vs cisplatin-RT after TPF", "hypopharynx TPF trial (China)", "CONDOR", "induction meta-analyses"],
 O: ["Chinese TPF trial (Zhong) 10-year", "Italian oral cavity trial", "Tata mandible preservation", "DOSAK", "preoperative chemo-RT (Yi)", "MACH-NC surgical trials", "meta-analyses of preoperative chemotherapy"],
}
UNREADABLE = [
 "KEYNOTE-689 NEJM full text: not open access; figures beyond the abstract come from the congress reports, FDA and DEGRO",
 "ascopubs.org pages (JCO Oncology Advances OA-26-00047 and JCO 2026;44(19 suppl):226, apparently on perioperative immunotherapy): refused (cookie page), content unknown",
 "Thieme review 10.1055/s-0045-1812482 and ClinicalTrials.gov records NCT03700905 and NCT06737822: bot check, not read",
 "Chinese expert consensus on neoadjuvant therapy 2025 (PMID 40399123): recommendations not in the abstract",
 "NICE TA1145 committee papers: trial figures not in the guidance pages",
]
NO_RESULTS = [
 "IMSTAR-HN (NCT03700905), perioperative nivolumab with or without ipilimumab, phase III, 276 planned, Germany: only the design found (ASCO 2019 abstract TPS6095; Future Oncol 2020); no results in PubMed or on the web on 26 December 2026",
 "SurVIC (India), TPF then surgery vs surgery in N2-N3 oral cancer, phase III, 346 planned: protocol only (BMJ Open 2025, PMID 41057182)",
 "Tophill (NCT06258811), tislelizumab + chemotherapy then surgery vs surgery, oral cavity, 134 planned, recruiting since April 2024 (ESMO 2024 abstract 942TiP)",
 "Neo-ICT (NCT06647563), toripalimab + chemotherapy with or without cetuximab: registered, record seen only in a search list",
 "KEYNOTE-689 final overall survival: report to the FDA due May 2027",
 "SURI trial: nothing found under this name in PubMed or on the web",
]
ERRORS = [
 "Head_&_Neck/Neoadjuvant_Chemo, TAX 323: the text gives 'median PFS TPF 11 months vs. PF 8.2 months; median OS 14 months vs. 19 months', which read in the same order gives the longer survival to PF; the abstract gives median OS 18.8 months with TPF vs 14.5 months with PF. It also gives deaths PF 7% vs TPF 3% under protocol compliance, where the abstract reports toxic deaths 5.5% vs 2.3%; https://pubmed.ncbi.nlm.nih.gov/17960012/",
 "Head_&_Neck/Concurrent_Chemo-RT, Spain 2002-2007 (ASCO 2009 abstract): the text concludes that induction prolongs time to progression and improves locoregional control; the final paper (intention to treat) found no advantage in PFS, time to treatment failure or OS; https://pubmed.ncbi.nlm.nih.gov/24256848/",
]
