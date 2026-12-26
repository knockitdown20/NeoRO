"""Definitive concurrent chemoradiotherapy with cytotoxic drugs: meta-analyses, cisplatin schedule, alternatives to cisplatin,
older patients, altered fractionation + chemotherapy, intra-arterial cisplatin, hyperthermia, guidelines"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY
P = "Head_&_Neck/Concurrent_Chemo-RT"
STD = "after:Standard_Fractionation_+/-_Concurrent_Chemotherapy"
ALT = "after:Altered_Fractionation_+/-_Chemotherapy"
IA = "after:Intraarterial_Chemotherapy"

ESMO = "https://esmo.org/guidelines/head-and-neck-cancers/squamous-cell-carcinoma-of-the-head-and-neck"
ESMO_PDF = "https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf"
SEOM = "https://link.springer.com/article/10.1007/s12094-026-04240-9"
HN9NEG = "https://amportal.astro.org/sessions/lba-01-22916/nrg-hn009-randomized-phase-ii-iii-trial-of-rt-cisplatin-q3-weeks-vs-rt-cisplatin-weekly-for-p-113301"
HN9REL = "https://www.eurekalert.org/news-releases/1145204"
HN9POS = "https://www.astro.org/meetings-and-education/micro-sites/2026/head-and-neck-symposium/daily-news/lba_03"

# ---------------------------------------------------------------- 1. meta-analyses
B_META = S(STD, "Chemotherapy added to radiotherapy: meta-analyses (added December 2026)", [
 E("MACH-NC, 2021 update", "locoregional treatment +/- chemotherapy, by timing", [
   "Individual patient data; 107 randomised trials, 19,805 patients randomised 1965-2016; about 90% stage III-IV; median follow-up 6.6 years (9.2 years for the concomitant comparisons).",
   CIT("33515668"),
   ("Concomitant chemotherapy (71 comparisons, 10,680 patients):", [
     "Overall survival HR 0.83 (95% CI 0.79-0.86); absolute gain 6.5% at 5 years and 3.6% at 10 years.",
     "Event-free survival HR 0.80 (0.77-0.84); locoregional failure sub-HR 0.71 (0.67-0.75); distant failure 1.04 (0.92-1.18), not reduced.",
     "Deaths within 120 days not increased: HR 1.07 (0.92-1.24).",
     "Event-free survival gain largest with platinum-based combinations (HR 0.74, 0.67-0.82), smallest with a single non-platinum drug (0.86, 0.80-0.93); interaction p = 0.01.",
     "Smaller survival effect with increasing age (trend p = 0.03). Deaths not due to head and neck cancer rose from 18% under 50 years to 37% at 70 and over."]),
   "Other timings: induction HR 0.96 (0.90-1.01); adjuvant HR 1.02 (0.92-1.13), with more early deaths (120-day HR 1.89, 1.33-2.68).",
   "Same drugs given with RT vs before it (8 comparisons, 1,214 patients): survival HR 0.84 (0.74-0.95) in favour of concomitant.",
   "Conclusion: the benefit of chemotherapy is confined to concomitant use; the authors advise careful weighing after age 70. Weekly vs 3-weekly cisplatin was outside its scope."],
   read=[ABSTRACT("33515668"), FULL("33515668")], tags=[META, IPD]),
 E("MACH-NC by tumour site, and earlier rounds", "chemotherapy benefit in oral cavity, oropharynx, larynx and hypopharynx", [
   "By site: 87 trials (1965-2000), 16,192 patients, median follow-up 5.6 years.",
   CIT("21684027"),
   "HR 0.87-0.88 at every site (interaction p = 0.99). Absolute 5-year gain with concomitant chemotherapy: oral cavity 8.9%, oropharynx 8.1%, larynx 5.4%, hypopharynx 4%.",
   "Superiority of concomitant over other timings was significant for oropharynx (p &lt; 0.0001) and larynx (p = 0.05), not for oral cavity (p = 0.15) or hypopharynx (p = 0.30).",
   CIT("19446902"),
   "2009 round: 50 concomitant trials, HR 0.81, 6.5% at 5 years.",
   CIT("10768432"),
   "2000 round: 63 trials, 10,741 patients, all timings HR 0.90 (95% CI 0.85-0.94), 4% at 2 and 5 years."],
   read=[ABSTRACT("21684027"), ABSTRACT("19446902"), ABSTRACT("10768432")], tags=[META, IPD, ABS]),
 E("MACH-NC + MARCH network meta-analysis, 2021", "16 treatment modalities ranked against each other", [
   "Individual patient data; 115 randomised trials (1980-2012), 28,978 patients, median follow-up 6.6 years.",
   CIT("33862002"),
   "Hyperfractionated RT with concomitant chemotherapy ranked first for overall survival (P score 97%): HR 0.63 (95% CI 0.51-0.77) vs locoregional treatment alone, 0.82 (0.66-1.01) vs platinum-based chemoradiotherapy.",
   "TPF induction then locoregional treatment (89%), accelerated RT with chemotherapy (82%) and TPF induction then chemoradiotherapy (80%) also ranked above platinum-based chemoradiotherapy (78%), without a significantly better HR.",
   "Conclusion: further intensification may improve outcome over standard chemoradiotherapy; the ranking rests largely on indirect comparisons."],
   read=[ABSTRACT("33862002")], tags=[META, IPD, ABS]),
 E("Other pooled analyses", "published data", [
   CIT("29706187"),
   "2018 network, 57 trials (2000-2017), 15,723 patients. Survival vs conventional RT: cisplatin chemoradiotherapy HR 0.70 (95% credible interval 0.62-0.78); altered fractionation alone 0.95 (0.85-1.06). Cisplatin chemoradiotherapy vs altered fractionation alone 0.74 (0.64-0.84).",
   CIT("26454839"),
   "2016, 5 trials, 1,117 patients: conventionally fractionated chemoradiotherapy vs altered fractionation alone, death HR 0.73 (0.62-0.86), disease-free survival 0.79 (0.68-0.92), locoregional control 0.71 (0.59-0.84); more late xerostomia with chemoradiotherapy.",
   CIT("24596112"),
   "2015, indirect comparison: altered fractionation vs chemoradiotherapy, death HR 1.13 (0.97-1.29) overall; hyperfractionation 1.01 (0.89-1.15); acceleration with a reduced total dose 1.22 (1.07-1.39).",
   CIT("41781832"),
   "2026 network, 14 trials, over 5,900 patients: no combination (including immunotherapy) significantly better than another for survival; credible intervals very wide."],
   read=[ABSTRACT("29706187"), ABSTRACT("26454839"), ABSTRACT("24596112"), ABSTRACT("41781832")], tags=[META, ABS]),
 ], intro="Individual data from over 10,000 patients show that chemotherapy given during radiotherapy adds about 6.5% to 5-year survival, by reducing locoregional rather than distant failure. "
          "The gain is similar at all four main tumour sites and shrinks with age. Chemotherapy added to altered fractionation helps as well, and altered fractionation alone does not fully replace it, except that hyperfractionation looked equivalent in an indirect comparison.")

# ---------------------------------------------------------------- 2. RT vs CRT trials
B_RTCRT = S(STD, "RT alone vs concurrent chemoradiotherapy: final and additional trials (added December 2026)", [
 E("GORTEC 94-01, final 5-year results (France)", "RT +/- carboplatin/5-FU, stage III-IV oropharynx", [
   "Phase III, 226 patients. 70 Gy/35 fractions alone or with 3 cycles of 4-day carboplatin and 5-FU (design above).",
   CIT("14657228"), CIT("12504040"),
   "5-year overall survival 22% with chemotherapy vs 16% (p = 0.05); disease-specific disease-free survival 27% vs 15% (p = 0.01); locoregional control 48% vs 25% (p = 0.002).",
   "Late toxicity (44 evaluable survivors): at least one grade 3-4 complication 82% vs 47% (p = 0.02), the difference being confined to the teeth.",
   "Conclusion: survival and locoregional control improved without a significant rise in other severe late morbidity."],
   read=[ABSTRACT("14657228"), ABSTRACT("12504040")], tags=[ABS]),
 E("E2382, Head and Neck Intergroup, full publication (USA)", "RT +/- weekly low-dose cisplatin, unresectable", [
   "Phase III, 371 patients (308 analysed), 1982-1987. 70 Gy at 1.8-2 Gy/day +/- cisplatin 20 mg/m<sup>2</sup> weekly; median follow-up 62 months. This appears to be the full report of the ECOG/RTOG 84-06 trial listed above (same arms, dose and years).",
   CIT("20888709"),
   "Median failure-free survival 6.5 months (RT) vs 7.2 months (p = 0.30); median overall survival 13.3 vs 11.8 months (p = 0.81).",
   "More late toxicity with cisplatin: oesophageal 9% vs 3% (p = 0.03), laryngeal 11% vs 4% (p = 0.05).",
   "Conclusion: 20 mg/m<sup>2</sup> weekly does not improve survival."],
   read=[ABSTRACT("20888709"), FULL("20888709")]),
 E("Adelstein et al (USA)", "RT +/- cisplatin/5-FU, resectable stage III-IV", [
   "Phase III, 100 patients. 66-72 Gy at 1.8-2 Gy +/- 4-day infusions of 5-FU 1,000 mg/m<sup>2</sup>/day and cisplatin 20 mg/m<sup>2</sup>/day from days 1 and 22; surgery for residual disease; median follow-up 5 years.",
   CIT("10679658"),
   "5-year overall survival 48% (RT) vs 50% (p = 0.55); recurrence-free 51% vs 62% (p = 0.04); survival with primary site preserved 34% vs 42% (p = 0.004); local control without surgery 45% vs 77% (p &lt; 0.001).",
   "Conclusion: better organ preservation without a survival gain, because of effective salvage surgery and competing deaths."],
   read=[ABSTRACT("10679658")], tags=[ABS]),
 E("German multicentre trial (Wendt)", "split-course twice-daily RT +/- cisplatin/5-FU/leucovorin, unresectable", [
   "Phase III, 298 patients (270 assessable), 1989-1993. 70.2 Gy in three courses of 13 x 1.8 Gy twice daily with planned breaks.",
   CIT("9552032"),
   "3-year overall survival 24% (RT) vs 48% (p &lt; 0.0003); locoregional control 17% vs 36% (p &lt; 0.004); distant failures similar.",
   "Grade 3-4 mucositis 16% vs 38% (p &lt; 0.001); serious late effects 6.4% vs 10% (not significant).",
   "Conclusion: concomitant chemotherapy improved control and survival at the price of more acute toxicity."],
   read=[ABSTRACT("9552032")], tags=[ABS]),
 E("Jeremic et al", "RT vs RT + daily low-dose cisplatin vs RT + daily low-dose carboplatin", [
   "Randomised, 159 patients with stage III-IV unresectable disease, 1988-1991. 70 Gy +/- cisplatin 6 mg/m<sup>2</sup> or carboplatin 25 mg/m<sup>2</sup> daily.",
   CIT("9165134"),
   "Median survival 16 months (RT) vs 32 (cisplatin, p = 0.011) and 30 (carboplatin, p = 0.019); 5-year survival 15%, 32% and 29%. 5-year local recurrence-free survival 27%, 51% and 48%.",
   "No difference between the two drugs. More grade 3 or worse blood toxicity with either.",
   "Conclusion: daily low-dose platinum improved survival. The same group's trial with hyperfractionated RT is on the " + wiki("Head_&_Neck/Altered_Fractionation", "Altered Fractionation") + " page."],
   read=[ABSTRACT("9165134")], tags=[ABS]),
 E("ORO 93-01 (Italy)", "conventional RT vs split-course accelerated hyperfractionation vs RT + carboplatin/5-FU, oropharynx", [
   "Phase III, 192 patients, 1993-1998. 66-70 Gy; 64-67.2 Gy in 1.6 Gy twice daily with a 2-week split; or 66-70 Gy with 3 cycles of carboplatin 75 mg/m<sup>2</sup> and 5-FU 1,000 mg/m<sup>2</sup> on days 1-4.",
   CIT("16683383"),
   "5-year overall survival 21%, 21% and 40% (p = 0.39); relapse-free survival 15%, 17% and 36%; locoregional control 21%, 18% and 48% (p = 0.07; chemotherapy arm vs the other two combined p = 0.02).",
   "Conclusion: outcome almost doubled numerically with chemotherapy, without statistical significance in this small trial."],
   read=[ABSTRACT("16683383")], tags=[ABS]),
 E("Italian multicentre trial (Ruo Redda)", "RT +/- daily low-dose carboplatin, unresectable", [
   "Phase III, 164 patients, 1992-1995, follow-up up to 10 years.",
   CIT("20572581"),
   "Overall survival at 3, 5 and 10 years 28.9%, 9% and 5.5% with carboplatin vs 11.1%, 6.9% and 6.9% (p = 0.02); locoregional recurrence-free survival 21.7%, 15.1% and 15.1% vs 15%, 10.7% and 10.7% (p = 0.11).",
   "Conclusion: any gain in local control is smaller than the 15% the trial was designed to find."],
   read=[ABSTRACT("20572581")], tags=[ABS]),
 E("Sharma et al (India)", "RT +/- weekly cisplatin 40 mg/m<sup>2</sup>, oropharynx and nasopharynx", [
   "Randomised phase II, 153 patients, stage II-IV, 2003-2005. 70 Gy/35 fractions +/- 7 weekly doses.",
   CIT("20427350"),
   "Complete response 67.1% (RT) vs 80.5% (p = 0.04); 3-year overall survival 42% vs 62% (p = 0.02).",
   "Grade 3-4 toxicity 16% vs 40% (p = 0.01); treatment interruptions 9.3% vs 28.9% (p = 0.003).",
   "Conclusion: weekly cisplatin 40 mg/m<sup>2</sup> improved survival over RT alone."],
   read=[ABSTRACT("20427350")], tags=[RP2, ABS]),
 E("Tata Memorial three-arm trial (India)", "RT vs RT + weekly cisplatin vs six fractions a week", [
   "Phase III, 186 of 750 planned patients. 66-70 Gy with 5 or 6 fractions a week, or with cisplatin 30 mg/m<sup>2</sup> weekly; mean follow-up 54 months.",
   CIT("25224814"),
   "5-year locoregional control best with chemoradiotherapy (49%; p = 0.049). RT alone had the least grade 3 or worse mucositis and late toxicity.",
   "Conclusion: chemoradiotherapy controlled disease better than either RT schedule, with more but acceptable toxicity."],
   read=[ABSTRACT("25224814")], tags=[EARLY, ABS]),
 E("Older trials with non-platinum drugs", "methotrexate; mitomycin C with 5-FU; porfiromycin", [
   CIT("11716226"),
   "Gupta and Swindell, methotrexate + RT, 15-year follow-up: primary control higher with methotrexate but overall survival not; in oropharyngeal cancer both were improved.",
   CIT("8454478"),
   "Keane et al, 212 patients, larynx/hypopharynx: 50 Gy/20 fractions vs split-course 50 Gy with mitomycin C and 5-FU. No difference in local relapse (p = 0.91) or survival (p = 0.86).",
   CIT("15629602"),
   "Haffty et al, 128 patients, RT + mitomycin C vs porfiromycin, median follow-up 6.3 years: 5-year local relapse-free survival 91.6% vs 72.7% (p = 0.01), disease-free survival 72.8% vs 52.9% (p = 0.026), overall survival 49.2% vs 54.4% (not significant)."],
   read=[ABSTRACT("11716226"), ABSTRACT("8454478"), ABSTRACT("15629602")], tags=[ABS]),
 ], intro="These trials complete the list above. Platinum-based chemotherapy during conventionally fractionated RT improved locoregional control in almost all of them and survival in most; "
          "the exceptions were very low-dose weekly cisplatin (20 mg/m<sup>2</sup>), split-course RT, and a trial with effective salvage surgery.")

# ---------------------------------------------------------------- 3. weekly vs 3-weekly
B_SCHED = S(STD, "Cisplatin weekly vs every 3 weeks, and other cisplatin schedules (added December 2026)", [
 E("ConCERT (India)", "cisplatin 40 mg/m<sup>2</sup> weekly vs 100 mg/m<sup>2</sup> every 3 weeks", [
   "Phase III non-inferiority (margin 10%), 278 patients (272 analysed), 2018-2021, non-nasopharyngeal, definitive RT 70 Gy; primary endpoint 2-year locoregional control; median follow-up 43.9 months.",
   CIT("42636269"),
   "2-year locoregional control 61.3% (weekly) vs 51.1%, difference 10.2% (one-sided 95% CI lower bound 0.30); HR 0.72 (95% CI 0.50-1.05, p = 0.09).",
   "Median progression-free survival 20.3 vs 17.9 months (p = 0.20); median overall survival 24.9 vs 22.2 months (p = 0.50).",
   "Grade 3 or worse adverse events 44.7% (weekly) vs 60.7% (p = 0.01); hospital admissions 20.3% vs 36.8% (p = 0.004).",
   "Conclusion: weekly 40 mg/m<sup>2</sup> is non-inferior and less toxic in definitive treatment."],
   read=[ABSTRACT("42636269")], tags=[ABS]),
 E("NRG-HN009 (NCT05050162)", "cisplatin 40 mg/m<sup>2</sup> weekly vs 100 mg/m<sup>2</sup> every 3 weeks, by p16 status", [
   "Phase II/III, definitive RT 70 Gy, 2021-2025. Phase II endpoint: T-score (number of treatment-related grade 3-4 events per patient up to 6 months). A lower score with weekly cisplatin was needed to open phase III.",
   "Harari PM, Attwood K, Siddiqui F, et al. LBA 06, ASTRO Annual Meeting 2026 (p16-negative); p16-positive cohort: LBA 03, Multidisciplinary Head and Neck Cancers Symposium 2026.",
   "p16-negative (234 patients: larynx 57%, oropharynx 28%, hypopharynx 15%): mean T-score 2.48 (weekly) vs 2.23, ratio 1.11 (90% upper bound 1.33, p = 0.77). 6-month locoregional failure 9.6% (weekly) vs 4.6%, difference 5.0% (95% CI 1.0-8.9).",
   "Grade 3-4, weekly vs 3-weekly: nausea 4% vs 12%, dehydration 1% vs 9%, acute kidney injury 3% vs 11%, low white cells 28% vs 14%, hypomagnesaemia 8% vs 2%.",
   "p16-positive (241 patients): mean T-score 2.48 (weekly) vs 2.38, not significant; 6-month locoregional failure 2.7% vs 3.5%. Kidney injury 1% vs 10%, hearing impairment 1% vs 5%, leukopenia 24% vs 14%.",
   "Conclusion: weekly cisplatin changed the kind of toxicity, not its total amount; neither cohort goes on to phase III. No survival data yet."],
   read=[("ASTRO 2026 abstract, p16-negative", HN9NEG), ("ASTRO news release", HN9REL), ("ASTRO symposium report, p16-positive", HN9POS)], tags=[RP2, CONG]),
 E("Tata Memorial (India; CTRI/2012/10/003062), 2018 and 7-year update", "cisplatin 30 mg/m<sup>2</sup> weekly vs 100 mg/m<sup>2</sup> every 3 weeks", [
   "Phase III non-inferiority, 300 patients, 2013-2017; 93% were treated after surgery, so the result applies only indirectly to definitive treatment. Median follow-up of the update 6.91 years.",
   CIT("39074566"), CIT("29220295"),
   "Locoregional control at 2 years 58.75% (weekly) vs 73.95%, at 5 years 48.09% vs 56.76%; HR 1.44 (95% CI 1.03-2.03, p = 0.034).",
   "5-year overall survival 43.60% vs 50.55% (p = 0.19).",
   "Acute grade 3 or worse toxicity 71.6% vs 84.6% (p = 0.006). Late toxicity similar except for more hearing loss with 3-weekly cisplatin.",
   "Conclusion: 30 mg/m<sup>2</sup> weekly is inferior to 100 mg/m<sup>2</sup> every 3 weeks for locoregional control. The postoperative JCOG1008 trial (40 mg/m<sup>2</sup> weekly) is on the " + wiki("Head_&_Neck/Post-op", "Post-op") + " page."],
   read=[ABSTRACT("39074566"), ABSTRACT("29220295")], tags=[ABS]),
 E("CisFRad, GORTEC 2015-02 (France)", "cisplatin 25 mg/m<sup>2</sup>/day on days 1-4 vs 100 mg/m<sup>2</sup> on day 1, both every 3 weeks", [
   "Randomised phase II, 124 patients, 2015-2018, definitive or postoperative; primary endpoint delivered cumulative dose; median follow-up 48 months.",
   CIT("38768714"),
   "Median cumulative dose 291 mg/m<sup>2</sup> (fractionated) vs 274 mg/m<sup>2</sup> (p = 0.054, endpoint not met). Third cycle given in 81% vs 64% (p = 0.04). Acute grade 3-4 events 10% vs 17% (p = 0.002).",
   "Locoregional failure, progression-free and overall survival similar.",
   "Conclusion: splitting the dose lets more cycles be given with less toxicity; worth further study."],
   read=[ABSTRACT("38768714")], tags=[RP2, ABS]),
 E("Small randomised comparisons of weekly and 3-weekly cisplatin", "single centres; none powered for survival; 3-weekly dose 100 mg/m<sup>2</sup> throughout", [
   CIT("32212810"),
   "Mashhour, 60 patients, 70 Gy/33 fractions IMRT, 30 mg/m<sup>2</sup> weekly: 2-year locoregional control 57.6% (weekly) vs 72.8% (p = 0.015); grade 3 or worse non-haematological toxicity 56.6% vs 76.6% (p = 0.007).",
   CIT("31489293"),
   "India, 60 patients, oropharynx, 40 mg/m<sup>2</sup> weekly: complete response 80.9% vs 75%; 5-year overall survival 41.6% vs 32.3%; toxicity not different; median follow-up 28 months.",
   CIT("36452529"),
   "India, 85 patients, 40 mg/m<sup>2</sup> weekly: complete response 55% vs 61% (p = 0.756); less leukopenia, thrombocytopenia and renal toxicity with weekly.",
   CIT("27250881"),
   "India, 60 patients, 35 mg/m<sup>2</sup> weekly: complete response at 3 months 66.7% vs 62.1%; grade 3 neutropenia 26.7% vs 55.2% (p = 0.01).",
   CIT("34101389"),
   "Iran, 77 patients (71.4% definitive), 40 mg/m<sup>2</sup> weekly: severe blood toxicity similar; mean eGFR lower with weekly (58.57 vs 67.85 mL/min/1.73 m<sup>2</sup>, p = 0.02), with a higher cumulative dose.",
   CIT("28274031"),
   "India, 30 patients, 66 Gy, 30 mg/m<sup>2</sup> weekly: complete response 73.33% vs 85.71%, not significant; median follow-up 7 months.",
   CIT("40070996"),
   "India, pilot, 51 patients, 35 mg/m<sup>2</sup> weekly: 2-year locoregional control in complete responders 86.15% vs 92.86%; more acute toxicity with 3-weekly."],
   read=[ABSTRACT(p) for p in ("32212810", "31489293", "36452529", "27250881", "34101389", "28274031", "40070996")], tags=[ABS]),
 E("Other cisplatin schedules", "cisplatin/5-FU vs cisplatin; daily low-dose cisplatin", [
   CIT("24909549"),
   "Phase III, 69 patients (83% oropharynx, of whom 86% HPV/p16+), closed early: 100 mg/m<sup>2</sup> x 3 vs cisplatin/5-FU infusions x 2. 3-year relapse-free survival 87% vs 80% (p = 0.24), overall survival 97% vs 85% (p = 0.013). Adding 5-FU was not better.",
   CIT("30486630"),
   "Kanpur (India), 64 patients, larynx, 70 Gy: 100 mg/m<sup>2</sup> every 3 weeks vs 6 mg/m<sup>2</sup> daily with the last 15 fractions. Similar response, more toxicity and breaks with the daily boost.",
   CIT("11916549"),
   "EORTC, randomised phase II, 53 patients, 70 Gy in 7 weeks: daily cisplatin 6 mg/m<sup>2</sup> with once-daily RT vs 10 mg/m<sup>2</sup> with three fractions a day in weeks 1, 4 and 7. Full cisplatin was possible in only a quarter of the once-daily arm; toxicity similar."],
   read=[ABSTRACT("24909549"), ABSTRACT("30486630"), ABSTRACT("11916549")], tags=[ABS]),
 E("Meta-analyses of weekly vs 3-weekly cisplatin", "definitive and postoperative trials; all before ConCERT and NRG-HN009 were reported", [
   CIT("40361371"),
   "2025, 15 prospective trials, 1,572 patients: 2-year survival 51.24% (weekly) vs 49.47% (p = 0.45); complete response 63.18% vs 67.13% (p = 0.32); completion 74.76% vs 72.29%; toxicity not different.",
   CIT("38888539"),
   "2024, indirect comparison through 5 cisplatin vs cetuximab trials of definitive RT, 1,678 patients: overall survival HR 0.90 (95% CI 0.53-1.52) weekly vs bolus.",
   CIT("33933569"),
   "2021 (AIRO), 6 randomised trials, 554 patients: overall survival HR 1.13 (0.84-1.51), progression-free survival HR 1.23 (0.91-1.65) for weekly; authors keep 3-weekly as standard.",
   CIT("28533474"),
   "2017, 52 studies, 4,209 patients, conventional fractionation: no survival difference; in definitive treatment weekly caused less severe myelosuppression, vomiting and nephrotoxicity.",
   CIT("29290286"),
   "2018, 12 studies, 1,373 patients, altered fractionation: two doses of 100 mg/m<sup>2</sup> gave better survival than weekly low-dose (p = 0.0185), with less severe mucositis (40% vs 75%) and fewer toxic deaths (1% vs 4%).",
   CIT("30835900"),
   "2019, 39 prospective studies, 3,668 patients: locoregional control 58% (weekly) vs 61% (p = 0.7).",
   CIT("27602493"),
   "2016, 10 studies, 779 patients: 5-year survival HR 1.79 (0.97-3.31, p = 0.06), a trend against weekly.",
   CIT("29053029"),
   "2017, one randomised and six retrospective studies: 5-year survival RR 0.88 (0.73-1.07)."],
   read=[ABSTRACT(p) for p in ("40361371", "38888539", "33933569", "28533474", "29290286", "30835900", "27602493", "29053029")], tags=[META, ABS]),
 ], intro="In definitive chemoradiotherapy, weekly cisplatin at 40 mg/m<sup>2</sup> was non-inferior to 100 mg/m<sup>2</sup> every 3 weeks for locoregional control in ConCERT, with fewer severe events and admissions. "
          "At 30 mg/m<sup>2</sup> weekly, control was worse in the Tata trial (mostly postoperative) and in a small single-centre trial (Mashhour). "
          "In NRG-HN009 weekly 40 mg/m<sup>2</sup> did not lower the total burden of severe toxicity, and early locoregional failure was higher in p16-negative disease; survival is awaited.")

# ---------------------------------------------------------------- 4. drugs other than cisplatin alone
B_ALT = S(STD, "Alternatives to cisplatin and other drug combinations (added December 2026)", [
 E("Docetaxel as radiosensitiser, cisplatin-ineligible patients (India; CTRI/2017/05/008700)", "RT +/- docetaxel 15 mg/m<sup>2</sup> weekly, up to 7 cycles", [
   "Phase II/III, 356 patients, 2017-2021, ECOG 0-2; primary endpoint 2-year disease-free survival.",
   CIT("36706347"),
   "2-year disease-free survival 42% vs 30.3% (RT alone), HR 0.673 (95% CI 0.521-0.868, p = 0.002).",
   "2-year overall survival 50.8% vs 41.7%, HR 0.747 (0.569-0.980, p = 0.035); median 25.5 vs 15.3 months.",
   "Grade 3 or worse mucositis 49.7% vs 22.2%, odynophagia 52.5% vs 33.5%, dysphagia 49.7% vs 33%.",
   "Conclusion: docetaxel improved disease-free and overall survival in cisplatin-ineligible patients. Not compared with carboplatin/5-FU or cetuximab."],
   read=[ABSTRACT("36706347")], tags=[ABS]),
 E("ARO 04-01/AHMO (Germany; DRKS00040575)", "mitomycin C/5-FU vs weekly cisplatin/5-FU, both with hyperfractionated accelerated RT", [
   "Phase III, 364 patients, stage IVA/IVB oropharynx or hypopharynx. 72 Gy in 6 weeks; mitomycin C 10 mg/m<sup>2</sup> on days 5 and 36, or cisplatin 30 mg/m<sup>2</sup> weekly; 5-FU 600 mg/m<sup>2</sup>/day on days 1-5 in both. Median follow-up 87 months.",
   CIT("43044775"),
   "10-year overall survival 23% (cisplatin) vs 18%, HR 0.89 (95% CI 0.69-1.15, p = 0.418). Local, regional and locoregional control not different.",
   "5-year distant metastasis 25.9% (cisplatin) vs 36.1%, subdistribution HR 0.66 (0.45-0.96, p = 0.031, post hoc competing-risk analysis).",
   "Adverse events 24.2% vs 15.4% (p = 0.048) and more creatinine rise with cisplatin.",
   "Conclusion: cisplatin/5-FU was not superior for survival; mitomycin C/5-FU is an alternative when cisplatin is contraindicated."],
   read=[ABSTRACT("43044775")], tags=[ABS]),
 E("PacCis (Germany; NCT01126216)", "paclitaxel/cisplatin with reduced-dose RT vs 5-FU/cisplatin with standard-dose RT", [
   "Phase III, 221 patients, stage III-IVB, 2010-2015. 63.6 Gy with paclitaxel 20 mg/m<sup>2</sup> x 8 and cisplatin 20 mg/m<sup>2</sup> x 8, vs 70.6 Gy with 5-FU 600 mg/m<sup>2</sup> and cisplatin 20 mg/m<sup>2</sup>, each x 10; median follow-up 3.7 years.",
   CIT("32044419"),
   "3-year disease-free survival 48.4% (paclitaxel) vs 58.2%, HR 0.82 (95% CI 0.56-1.21, p = 0.52); 3-year overall survival 59.2% vs 64.6%, HR 0.82 (0.54-1.24, p = 0.43).",
   "Less grade 3-4 anaemia and leukopenia with paclitaxel; fewer grade 3 infections with 5-FU.",
   "Conclusion: not superior. The authors suggest that the lower RT dose may suffice in p16-positive oropharyngeal cancer or non-smokers (subgroup finding)."],
   read=[ABSTRACT("32044419")], tags=[ABS]),
 E("Oxaliplatin (India; CTRI/2019/01/017198)", "oxaliplatin 50 mg/m<sup>2</sup> weekly vs cisplatin 40 mg/m<sup>2</sup> weekly", [
   "Randomised phase II, 70 patients, 2019-2020, definitive; primary endpoint toxicity; median follow-up 18 months.",
   CIT("41529317"),
   "Acute grade 3 or worse toxicity 31% vs 77% (p = 0.007). 5-year locoregional control 32.3% vs 32.4%, overall survival 31.2% vs 30.5%.",
   "Conclusion: less toxic with similar control in a small trial; a larger one is warranted."],
   read=[ABSTRACT("41529317")], tags=[RP2, ABS]),
 E("CARCAP-HN (India; CTRI/2020/11/029290)", "weekly carboplatin AUC 1.5 + capecitabine 850 mg/m<sup>2</sup>/day vs cisplatin 100 mg/m<sup>2</sup> every 3 weeks", [
   "Randomised phase II, 81 patients, larynx or pharynx, 66-70 Gy; median follow-up 12.5 months.",
   CIT("41004292"),
   "Median progression-free survival 14 vs 12.5 months (p = 0.715); complete response 57.5% vs 42.1% (p = 0.449).",
   "Less grade 3 or worse mucositis, vomiting, nephropathy and electrolyte disturbance, and fewer interruptions, with carboplatin/capecitabine.",
   "Conclusion: similar early efficacy with less toxicity; follow-up is short."],
   read=[ABSTRACT("41004292")], tags=[RP2, ABS]),
 E("Gemcitabine vs paclitaxel", "gemcitabine 100 mg/m<sup>2</sup> weekly vs paclitaxel 20 mg/m<sup>2</sup> weekly", [
   "Phase III, 216 patients, 65 Gy in 6.5 weeks.",
   CIT("21279703"),
   "Response 78% (gemcitabine) vs 89% (p = 0.038); 3-year progression-free survival 39% vs 48%; 3-year overall survival 45% vs 49% (p = 0.05).",
   "Grade 3 mucositis 36% vs 24% (p = 0.04); tube or parenteral feeding beyond 6 months 8% vs 2% (p = 0.035).",
   "Conclusion: paclitaxel was better tolerated and somewhat more effective."],
   read=[ABSTRACT("21279703")], tags=[ABS]),
 E("Small randomised trials of other drugs", "mostly single-centre, short follow-up", [
   CIT("15530262"),
   "Carboplatin 100 mg/m<sup>2</sup> weekly vs cisplatin 4 mg/m<sup>2</sup> daily (phase II, 119 patients, 65 Gy/26 fractions): 5-year local control 56.2% vs 35.5%, overall survival 71.4% vs 66.0% (not significant).",
   CIT("19282567"),
   "Paclitaxel 20 mg/m<sup>2</sup> vs cisplatin 30 mg/m<sup>2</sup> weekly (100 patients): complete response 73% vs 64% (not significant); more local toxicity with paclitaxel.",
   CIT("21863067"),
   "Paclitaxel 30 mg/m<sup>2</sup> vs cisplatin 30 mg/m<sup>2</sup> weekly (41 patients): 2-year overall survival 58.4% vs 46% (p = 0.41).",
   CIT("17445333"), CIT("20931013"),
   "Vinorelbine 6 mg/m<sup>2</sup> vs cisplatin 40 mg/m<sup>2</sup> weekly (72 and 40 patients): similar response with less vomiting in the first; complete response 90% vs 70% in the second.",
   CIT("23524942"),
   "Cisplatin with capecitabine vs with 5-FU after taxane/cisplatin induction (153 patients): better response with capecitabine; 3-year survival similar.",
   CIT("20033810"),
   "Docetaxel/cisplatin/5-FU vs cisplatin/5-FU/methotrexate/leucovorin (phase II, 100 patients): complete pathological response 90% vs 77%."],
   read=[ABSTRACT(x) for x in ("15530262", "19282567", "21863067", "17445333", "20931013", "23524942", "20033810")], tags=[ABS]),
 E("Network meta-analyses of non-cisplatin drugs", "randomised trials of definitive RT with drugs other than cisplatin", [
   CIT("42192958"),
   "2026, 28 trials, about 7,000 patients: nothing better than cisplatin + RT. Worse survival than with cisplatin: carboplatin/5-FU HR 1.73 (95% CI 1.04-2.88), carboplatin 1.88 (1.04-3.37), cetuximab 1.71 (1.27-2.31), conventional RT alone 2.31 (1.47-3.63); paclitaxel 0.74 (0.35-1.57), not significant. Mostly indirect comparisons.",
   "Same analysis, vs hyperfractionated accelerated RT alone: locoregional control better with carboplatin/5-FU (0.66, 0.44-0.98) and mitomycin C/5-FU (0.74, 0.56-0.97).",
   CIT("40669610"),
   "2025, 29 trials, 18 treatments, ranking only: cisplatin regimens led for survival, followed by weekly docetaxel; mitomycin C regimens and docetaxel led for locoregional control; cetuximab and checkpoint inhibitors ranked lowest."],
   read=[ABSTRACT("42192958"), FULL("42192958"), ABSTRACT("40669610")], tags=[META]),
 E("Carboplatin vs cisplatin, pooled", "randomised and observational studies", [
   CIT("42834346"),
   "2026, 8 studies, 1,044 patients: no significant difference in overall, progression-free or distant metastasis-free survival; 5-year locoregional recurrence-free survival favoured cisplatin (2 studies).",
   CIT("26755647"),
   "2016, 12 studies, 1,165 patients: 5-year survival better with cisplatin, HR 0.67 (95% CI 0.49-0.91); locoregional control not different; more vomiting and nephrotoxicity, less blood toxicity.",
   CIT("27549331"),
   "2016, 5 studies, 491 patients: 5-year survival 30% (cisplatin) vs 27% (p = 0.33).",
   "Randomised head-to-head data in definitive treatment are limited to small trials, such as the Hellenic trial above."],
   read=[ABSTRACT("42834346"), ABSTRACT("26755647"), ABSTRACT("27549331")], tags=[META, ABS]),
 E("Carboplatin in cisplatin-ineligible or older patients: prospective and large cohort data", "no phase III trial of weekly carboplatin or carboplatin/paclitaxel vs cisplatin or RT alone was found", [
   CIT("37843751"),
   "Single-arm phase II (Japan), 30 patients aged 75 or over or with renal dysfunction, 70 Gy + weekly carboplatin AUC 2: 90% completed treatment; grade 3 mucositis 47%; no treatment-related death.",
   CIT("31487677"),
   "SEER-Medicare, 1,149 patients: 3-year cancer-specific mortality 29% (carboplatin-based, mostly with paclitaxel) vs 26% (cisplatin), adjusted HR 1.01 (95% CI 0.79-1.28).",
   CIT("40569627"),
   "Single centre, 308 patients: 3-year overall survival 92.9% (carboplatin/paclitaxel) vs 90.8%; more grade 3-4 leukopenia, anaemia and dermatitis with carboplatin/paclitaxel."],
   read=[ABSTRACT("37843751"), ABSTRACT("31487677"), ABSTRACT("40569627")], tags=[SA2, RETRO, ABS]),
 E("Taxanes and gemcitabine, pooled phase II data", "mostly single-arm studies", [
   CIT("25060589"),
   "Taxane vs non-taxane regimens, 42 studies, 3,120 patients: progression-free survival not different; weighted median survival 36.7 vs 25 months, probably reflecting study selection.",
   CIT("26712958"),
   "Gemcitabine, 13 papers: below 50 mg/m<sup>2</sup> a week, complete response 86% with 38% grade 3-4 mucositis; at 50 mg/m<sup>2</sup> or more, 71% and 74%."],
   read=[ABSTRACT("25060589"), ABSTRACT("26712958")], tags=[META, ABS]),
 ], intro="For patients who cannot have cisplatin, a randomised survival gain over RT alone exists for carboplatin/5-FU (GORTEC 94-01), weekly docetaxel and, in small trials, daily low-dose carboplatin. "
          "Mitomycin C/5-FU gave survival similar to cisplatin/5-FU in a phase III trial, with more distant metastases in a post hoc analysis. "
          "Network meta-analyses find no drug better than cisplatin. Cetuximab trials are in the Cetuximab section below.")

# ---------------------------------------------------------------- 5. older patients
B_OLD = S(STD, "Older patients (added December 2026)", [
 E("Effect of age on the benefit of chemotherapy", "individual patient data and the SENIOR cohort", [
   CIT("33515668"),
   "MACH-NC: the survival effect of concomitant chemotherapy falls with age (trend p = 0.03); deaths from other causes reach 37% at 70 and over.",
   CIT("36808242"),
   "SENIOR (12 centres, 1,044 patients aged 65 or over, weighted comparison): chemoradiotherapy vs RT alone, death HR 0.61 (95% CI 0.48-0.77). By age: 65-69 years 0.52 (0.33-0.82), 70-79 years 0.60 (0.43-0.85), 80 or over 0.89 (0.56-1.41). RT + cetuximab 0.94 (0.70-1.27).",
   CIT("37914144"),
   "SENIOR, 697 patients given chemotherapy: cumulative cisplatin of 200 mg/m<sup>2</sup> or more was associated with better survival (HR 0.71, 0.53-0.95); carboplatin-based regimens with worse progression-free (1.39, 1.03-1.89) but not overall survival (1.15, 0.80-1.65) than single-agent cisplatin.",
   "The SENIOR results are observational, so selection bias cannot be excluded."],
   read=[ABSTRACT("33515668"), FULL("33515668"), ABSTRACT("36808242"), ABSTRACT("37914144")], tags=[RETRO, IPD]),
 E("JCOG2405, ELDER-WEEKLY (Japan; jRCTs031250688)", "RT +/- cisplatin 40 mg/m<sup>2</sup> weekly, age 70 or over and unfit for high-dose cisplatin", [
   "Phase III, 250 patients planned in 59 centres over 5 years; 70 Gy IMRT; primary endpoint overall survival. Protocol only, no results.",
   CIT("42341154")],
   read=[ABSTRACT("42341154"), FULL("42341154")], tags=["Ongoing"]),
 E("ELAN-RT, GORTEC (France/Monaco; NCT01864850)", "split-course 55 Gy vs standard 70 Gy without chemotherapy, frail patients aged 70 or over", [
   "Phase III non-inferiority (margin 16%), 202 patients, 2013-2018, median age 82. 55 Gy/20 fractions in two 2-week courses with a 2-week gap vs 70 Gy/35 fractions; median follow-up 56.6 months.",
   CIT("41713468"),
   "Alive with complete locoregional response at 6 months 35% vs 33% (difference 2%, 95% CI -11 to 15).",
   "Median overall survival 13.0 vs 18.9 months, HR 1.32 (95% CI 0.97-1.81). Acute grade 3-5 events 36% vs 47% (p = 0.13).",
   "Conclusion: because of the survival figures, split-course RT is for patients judged unsuitable for standard RT after geriatric assessment."],
   read=[ABSTRACT("41713468")], tags=[ABS]),
 ])

# ---------------------------------------------------------------- 6. hyperthermia
B_HT = S(STD, "Hyperthermia added to radiotherapy (added December 2026)", [
 E("Randomised trials of RT +/- hyperthermia", "all without chemotherapy, mostly fixed neck nodes; small numbers", [
   CIT("39665330"),
   "ESHO 2-85 (1987-1993, stopped for poor accrual, published 2024): 64 nodes in 54 patients, 60-70 Gy +/- weekly heating (aim 43 degrees C, 60 minutes). Complete response 80% vs 53%; 3-year nodal control 53% vs 32%, HR 0.48 (95% CI 0.23-0.98). Pain or discomfort in 38% of sessions.",
   CIT("8270437"), CIT("3292487"),
   "Valdagni, 44 N3 nodes in 41 patients, 64-70 Gy +/- heating twice a week, closed early for benefit: early complete response 82.3% vs 36.8%; 5-year nodal control (p = 0.015) and survival (p = 0.02) better with heat.",
   CIT("21358087"),
   "Huilgol (India), 56 patients, 66-70 Gy +/- weekly heating: complete response 78.6% vs 42.4%; survival also better.",
   CIT("2198311"),
   "Datta, 65 patients: better tumour control with heat in stage III-IV, no difference in stage I-II.",
   CIT("1903023"),
   "RTOG, 307 patients with superficial tumours of several sites: complete response 32% vs 30% overall, with no gain in the head and neck group; the authors note inadequate heating of tumours of 3 cm or more.",
   CIT("15860867"),
   "Jones (USA), superficial tumours of several sites, 109 randomised after a heatability test: complete response 66.1% vs 42.3%; odds ratio 2.7 (1.2-5.8); no survival gain."],
   read=[ABSTRACT("39665330"), FULL("39665330")] + [ABSTRACT(x) for x in ("8270437", "3292487", "21358087", "2198311", "1903023", "15860867")]),
 E("Meta-analysis, 2016", "RT +/- hyperthermia in head and neck cancer", [
   "6 controlled trials (5 randomised), 451 cases; no chemotherapy.",
   CIT("26928474"),
   "Complete response 62.5% vs 39.6%; odds ratio 2.92 (95% CI 1.58-5.42), risk difference 0.25 (0.12-0.39). Grade III-IV toxicity similar.",
   "Conclusion: heat raises complete response by about 25%. No randomised trial of hyperthermia added to definitive chemoradiotherapy (non-nasopharyngeal) was found."],
   read=[ABSTRACT("26928474")], tags=[META, ABS]),
 ])

# ---------------------------------------------------------------- 7. altered fractionation + chemotherapy
B_AF = S(ALT, "Chemotherapy with altered fractionation: long-term results (added December 2026)", [
 E("RTOG 0129, final report (USA; NCT00047008)", "accelerated RT + 2 cycles vs standard RT + 3 cycles of cisplatin 100 mg/m<sup>2</sup>", [
   "Phase III, 743 patients (721 analysed). 72 Gy/42 fractions in 6 weeks vs 70 Gy/35 fractions in 7 weeks; median follow-up of survivors 7.9 years.",
   CIT("25366680"),
   "8-year overall survival 48% vs 48%, HR 0.96 (95% CI 0.79-1.18, p = 0.37); locoregional failure 37% (standard) vs 39%, HR 1.08 (0.84-1.38); distant metastasis 15% vs 13%.",
   "p16-positive vs p16-negative oropharynx: 8-year survival 70.9% vs 30.2%. No difference in late grade 3-5 toxicity.",
   "Conclusion: with cisplatin, accelerated RT neither improved outcome nor increased late toxicity."],
   read=[ABSTRACT("25366680")], tags=[ABS]),
 E("ARO 95-06, 10-year results (Germany)", "70.6 Gy with mitomycin C/5-FU vs 77.6 Gy alone, both hyperfractionated accelerated", [
   "Phase III, 384 patients, stage III (6%) and IV (94%); primary endpoint locoregional control; median follow-up 8.7 years.",
   CIT("25670541"), CIT("15718308"),
   "10-year locoregional control 38.0% vs 26.0% (p = 0.002); cancer-specific survival 39% vs 30.0% (p = 0.042); overall survival 10% vs 9% (p = 0.049). At 5 years overall survival was 28.6% vs 23.7%.",
   "Less severe acute mucositis and skin reaction in the chemotherapy arm; late reactions equal.",
   "Conclusion: chemotherapy with a lower RT dose is superior to dose-escalated RT alone, possibly only in oropharyngeal cancer."],
   read=[ABSTRACT("25670541"), ABSTRACT("15718308")], tags=[ABS]),
 E("SAKK 10/94, 10-year results (Switzerland; NCT00002654)", "hyperfractionated RT +/- cisplatin 20 mg/m<sup>2</sup> x 5 in weeks 1 and 5", [
   "Phase III, 224 patients, 74.4 Gy at 1.2 Gy twice daily; primary endpoint time to any failure; median follow-up 9.5 years.",
   CIT("21300466"),
   "HRs are RT alone vs combined: any failure 1.2 (95% CI 0.9-1.7, p = 0.17); locoregional failure 1.5 (1.1-2.1, p = 0.02); distant metastasis 1.6 (1.1-2.5, p = 0.02); cancer-specific survival 1.6 (1.0-2.5, p = 0.03); overall survival 1.3 (0.9-1.8, p = 0.11).",
   "Conclusion: lasting gain in control and cancer-specific survival, not in overall survival, without more late toxicity."],
   read=[ABSTRACT("21300466")], tags=[ABS]),
 E("German carboplatin/5-FU trial, updated results", "accelerated concomitant boost RT 69.9 Gy in 38 days +/- carboplatin/5-FU, oropharynx and hypopharynx", [
   "Randomised multicentre trial, stage III-IV; median follow-up 57 months. First report on the " + wiki("Head_&_Neck/Altered_Fractionation", "Altered Fractionation") + " page.",
   CIT("16464538"),
   "Median overall survival 23 vs 16 months (p = 0.016); median survival with locoregional control 17 vs 11 months (p = 0.01). No benefit in hypopharyngeal cancer.",
   "Conclusion: chemotherapy adds to accelerated RT in oropharyngeal cancer."],
   read=[ABSTRACT("16464538")], tags=[ABS]),
 E("BiRCF, FNCLCC-GORTEC (France)", "hyperfractionated RT +/- cisplatin 100 mg/m<sup>2</sup> x 3 + 5-FU, unresectable pharynx", [
   "Phase III, 163 evaluable patients, 1997-2002. 80.4 Gy (oropharynx) or 75.6 Gy (hypopharynx) at 1.2 Gy twice daily.",
   CIT("16376489"),
   "2-year overall survival 37.8% vs 20.1% (p = 0.038); disease-free survival 48.2% vs 25.2% (p = 0.002).",
   "Grade 3-4 mucositis 82.6% vs 69.5%; neutropenia 33.3% vs 2.4%; more tube feeding at 6 months.",
   "Conclusion: chemotherapy adds to dose-intense RT."],
   read=[ABSTRACT("16376489")], tags=[ABS]),
 E("GORTEC 96-01 and N3 disease (France)", "intensified chemoradiotherapy vs very accelerated RT alone, unresectable or N3", [
   "GORTEC 96-01, 109 patients: 64 Gy in 5 weeks with cisplatin 100 mg/m<sup>2</sup> x 3 and 5-FU, then 2 adjuvant cycles in responders, vs 64 Gy in 3 weeks.",
   CIT("21831465"),
   "Fewer locoregional or distant failures with chemoradiotherapy (p = 0.005), but overall survival not different (p = 0.70), partly because of early treatment-related deaths.",
   CIT("28688693"),
   "N3 patients of GORTEC 96-01 and 99-02 pooled (179): 5-year overall survival 13.8%; chemoradiotherapy vs very accelerated RT HR 0.93 (p = 0.68). GORTEC 99-02 itself is on the " + wiki("Head_&_Neck/Altered_Fractionation", "Altered Fractionation") + " page."],
   read=[ABSTRACT("21831465"), ABSTRACT("28688693")], tags=[ABS]),
 E("Conventional RT with chemotherapy vs altered fractionation alone: smaller randomised trials", "the 2016 meta-analysis of this question is in the first box of the page", [
   CIT("23746674"),
   "India, 216 patients, oropharynx: 66 Gy + cisplatin 100 mg/m<sup>2</sup> x 3 vs concomitant boost 67.5 Gy/40 fractions in 5 weeks. 2-year disease-free survival 56% vs 61% (p = 0.2); worse quality of life and grade 3 xerostomia (33% vs 18%) with chemoradiotherapy, more grade 3-4 mucositis with boost (55% vs 39%).",
   CIT("23740894"),
   "Thailand, 85 patients: 66 Gy + carboplatin/5-FU vs concomitant boost 70 Gy in 6 weeks. 5-year locoregional control 69.6% vs 55.0% (p = 0.184); overall survival 76.1% vs 63.5% (p = 0.05).",
   CIT("26881508"),
   "India, 133 patients: 66 Gy + weekly cisplatin 30 mg/m<sup>2</sup> vs 66 Gy with six fractions a week. Disease-free at a median of 12 months 70.1% vs 62.1% (p = 0.402); more acute toxicity with cisplatin.",
   CIT("11753959"),
   "Italy, 136 patients: chemotherapy alternating with 60 Gy vs partly accelerated 75 Gy. 3-year overall survival 37% vs 29%, not significant; less skin and late mucosal toxicity with the alternating schedule."],
   read=[ABSTRACT(x) for x in ("23746674", "23740894", "26881508", "11753959")], tags=[ABS]),
 E("Meta-analyses of chemotherapy with altered fractionation", "published data", [
   CIT("31586229"),
   "2019, 6 trials, 1,280 patients, hyperfractionated RT +/- chemotherapy: overall survival HR 0.77 (95% CI 0.66-0.89), progression-free survival 0.74 (0.63-0.87); grade 3 or worse acute and late toxicity not significantly different.",
   CIT("30233208"),
   "2018 network, 72 trials, 21,868 patients: adding chemotherapy to accelerated hyperfractionated RT, death HR 0.78 (95% credible interval 0.64-0.95); to hyperfractionated RT 0.78 (0.61-0.99).",
   CIT("16448551"),
   "2006, 32 trials, 10,225 patients: chemotherapy lengthened survival by 12.0 months whatever the RT schedule."],
   read=[ABSTRACT("31586229"), ABSTRACT("30233208"), ABSTRACT("16448551")], tags=[META, ABS]),
 ], intro="Concurrent chemotherapy improves locoregional control whether RT is conventional, hyperfractionated or accelerated. "
          "Once full-dose cisplatin is given, accelerating RT brought no gain in RTOG 0129. Chemotherapy with a lower RT dose beat a higher dose alone in ARO 95-06.")

# ---------------------------------------------------------------- 8. intra-arterial
B_IA = S(IA, "Intra-arterial cisplatin: late results (added December 2026)", [
 E("RADPLAT phase III, 7.5-year follow-up (Netherlands)", "intra-arterial 150 mg/m<sup>2</sup> x 4 with sodium thiosulfate vs intravenous cisplatin 100 mg/m<sup>2</sup> x 3", [
   "237 patients, 70 Gy; the trial is described above.",
   CIT("25728984"),
   "Locoregional control and overall survival still not different; 154 deaths, 65 distant metastases. Late dysphagia worse after intravenous treatment (p = 0.014).",
   CIT("17704425"),
   "Hearing (158 patients): about 10% less loss at speech frequencies with the intra-arterial route (p &lt; 0.001); ears qualifying for a hearing aid 36% vs 49% (p = 0.03).",
   CIT("21818820"),
   "5-year quality of life (71 patients): stable from 1 to 5 years apart from a slow improvement in dry mouth (p = 0.004).",
   "Conclusion: a higher dose given intra-arterially does not improve tumour control."],
   read=[ABSTRACT("25728984"), ABSTRACT("17704425"), ABSTRACT("21818820")], tags=[ABS]),
 E("Meta-analysis of intra-arterial chemotherapy + RT, 2019", "single-arm data", [
   CIT("31772656"),
   "34 studies, 1,890 patients: complete response 81% (95% CI 76-86%), 5-year overall survival 68% (61-75%). No control group, so the pooled figures do not alter the negative randomised result."],
   read=[ABSTRACT("31772656")], tags=[META, ABS]),
 ])

# ---------------------------------------------------------------- guidelines
SRC_ESMO = CIT("33239190") + " " + a(ESMO_PDF, "Full text (University of Milan repository)") + ". " + a(ESMO, "ESMO guideline page") + " (still the current version when read in December 2026)."
G_ESMO = G(STD, "EHNS-ESMO-ESTRO 2020: concurrent chemoradiotherapy", [
 ("Standard:", "cisplatin 100 mg/m<sup>2</sup> on days 1, 22 and 43 with 70 Gy.", "[I, A] in the text, [II, A] in the summary list"),
 ("Cumulative dose:", "a total of 200 mg/m<sup>2</sup> is recommended.", "[II, A]"),
 ("With accelerated RT:", "two cycles of 100 mg/m<sup>2</sup> are equivalent to three with 7-week RT." + refs(GR("RTOG 0129", "25366680")), "[I, A]"),
 ("Weekly 30 mg/m<sup>2</sup>:", "inferior to 3-weekly." + refs(GR("Noronha 2018", "29220295")), "[II, E]"),
 ("Weekly 40 mg/m<sup>2</sup>, definitive:", "at that time not directly compared; indirect evidence favoured 3-weekly for fit patients. ConCERT has since made the direct comparison." + refs(GR("ConCERT", "42636269")), "[II, A]"),
 ("Cisplatin not possible:", "carboplatin/5-FU or cetuximab with RT, or hyperfractionated or accelerated RT without chemotherapy.", "[II, A]"),
 ], SRC_ESMO)
G_SEOM = G(STD, "SEOM-TTCC (Spain) 2025: concurrent chemoradiotherapy", [
 ("Chemoradiotherapy:", "gives better locoregional control and survival than RT alone.", "(I, A)"),
 ("Drug and dose:", "cisplatin 100 mg/m<sup>2</sup> on days 1, 22 and 43; total above 200 mg/m<sup>2</sup>.", "(I, A)"),
 ("Weekly cisplatin:", "no benefit shown over the standard schedule in definitive treatment.", "(II, B)"),
 ("Cisplatin not possible:", "RT with cetuximab.", "(I, A)"),
 ("Over 70 years:", "efficacy falls; careful selection and continuous support.", ""),
 ], CIT("41843267") + " " + a(SEOM, "Full text") + ".")
G_ELIG = G(STD, "Who is unfit for cisplatin: expert consensus (Asia-Pacific 2016, modified Europe 2019; Ibero-American 2021)", [
 ("Absolute contraindications (2019):", "ECOG 3 or worse; creatinine clearance below 50 mL/min; hearing loss or tinnitus grade 3 or worse; neuropathy grade 2 or worse; marrow, liver, lung or heart dysfunction grade 3 or worse; CD4 below 200/&micro;L; platinum allergy; pregnancy (first trimester).", "expert opinion"),
 ("Relative (2019):", "ECOG 2; creatinine clearance 50-60 mL/min; hearing loss or tinnitus grade 1-2; neuropathy grade 1; organ dysfunction grade 2; CD4 200-350/&micro;L; weight loss of 20% or more; earlier platinum above 200 mg/m<sup>2</sup>; nephrotoxic co-medication; poor social support. Age is judged by geriatric assessment, not by a limit of 70 years.", "expert opinion"),
 ("When cisplatin is absolutely contraindicated (2019):", "options named are carboplatin/5-FU, cetuximab or docetaxel with RT, or RT alone, preferably hyperfractionated when nodal disease is limited.", ""),
 ("Ibero-American panel (2021):", "uses creatinine clearance below 40 mL/min and weight loss above 30% as absolute limits, and states that more than 200 mg/m<sup>2</sup> of cisplatin gives a survival benefit with curative RT.", "expert opinion"),
 ], CIT("31245288") + "<br>" + CIT("26712252") + "<br>" + CIT("34471383") + "<br>Similar regional panels (abstract only read): " + CIT("30293703") + " " + CIT("33559505"))
G_LINK = G(STD, "NCCN Head and Neck Cancers", [
 ("Systemic therapy with RT:", a("https://pubmed.ncbi.nlm.nih.gov/39938471/", "NCCN Guidelines Insights: Head and Neck Cancers, Version 2.2025") + " (link only; NCCN does not allow its recommendations to be copied).", ""),
 ], "NCCN")

BOXES = [(P, G_ESMO), (P, G_SEOM), (P, G_ELIG), (P, G_LINK), (P, B_META), (P, B_RTCRT), (P, B_SCHED), (P, B_ALT), (P, B_OLD), (P, B_HT), (P, B_AF), (P, B_IA)]
NAMES = {P: ["MACH-NC 2021 and by site", "MACH-NC/MARCH network 2021", "GORTEC 94-01 final", "E2382", "ConCERT", "NRG-HN009", "Tata weekly vs 3-weekly cisplatin (7 years)", "CisFRad",
             "docetaxel + RT phase III", "ARO 04-01/AHMO", "PacCis", "ELAN-RT", "JCOG2405 (ongoing)", "ESHO 2-85 and other hyperthermia trials", "RTOG 0129 final", "ARO 95-06 10 years",
             "SAKK 10/94 10 years", "BiRCF", "GORTEC 96-01", "RADPLAT 7.5 years", "EHNS-ESMO-ESTRO 2020", "SEOM-TTCC 2025", "cisplatin eligibility consensus"]}
UNREADABLE = [
 "Petrelli 2022, network meta-analysis of platinum regimens (PMID 35447568): PubMed has no abstract and no free full text; not entered",
 "NRG-HN009: only congress abstract and society reports; no survival data; the pooled result of all 475 patients was not found",
 "ConCERT: abstract only, no free full text found",
 "Japanese guideline 2025 (PMID 41124841): abstract only, without the recommendations; not entered"]
NO_RESULTS = [
 "JCOG2405 / ELDER-WEEKLY (jRCTs031250688), RT +/- weekly cisplatin at age 70 or over: protocol paper 2026, recruiting",
 "CISLOW (Netherlands, NL76533.041.21), weekly vs 3-weekly cisplatin in patients with low muscle mass: protocol paper 2023 only"]
ERRORS = [
 "Head_&_Neck/Concurrent_Chemo-RT: Head and Neck Intergroup trial is given as '295/462 patients'; the abstract states an accrual goal of 362; https://pubmed.ncbi.nlm.nih.gov/12506176/",
 "Head_&_Neck/Concurrent_Chemo-RT: GORTEC trial is given as 222 patients; the abstract states 226 patients entered; https://pubmed.ncbi.nlm.nih.gov/10601378/",
 "Head_&_Neck/Concurrent_Chemo-RT: Head & Neck Intergroup / RTOG 84-06 is given with 319 patients and 68-78 Gy (1990 book chapter); the full 2011 report of the ECOG E2382 intergroup trial has 371 patients accrued, 308 analysed and 70 Gy; https://pubmed.ncbi.nlm.nih.gov/20888709/"]
