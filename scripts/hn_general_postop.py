"""Head and neck, Post-op page: postoperative radiotherapy, chemoradiotherapy, immunotherapy, dose, volume and timing"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

P = "Head_&_Neck/Post-op"
W = lambda x, l: wiki("Head_&_Neck/" + x, l)
H = " (added December 2026)"

# ---------------------------------------------------------------- surgery + PORT vs CRT / RT
SURG_CRT = S("after:Surgery_+_RT_vs._Primary_Chemo-RT", "Surgery + RT vs primary (chemo)radiotherapy" + H, [
    E("Singapore trial, 10-year update", "surgery + adjuvant RT vs concurrent chemo-RT, resectable stage III/IV non-nasopharyngeal SCC", [
        "Randomised, stopped early for poor accrual: 119 patients (60 surgery + RT, 59 chemo-RT); median follow-up of survivors 13 years. HPV tested in 75 patients, positive in 3",
        CIT("25639864"),
        "5-year OS 45% (surgery) vs 35% (chemo-RT), p=0.262; 5-year disease-specific survival 56% vs 46%, p=0.637",
        "Oral cavity: 5-year disease-specific survival 68% vs 12%, p=0.038. Maxillary sinus: 71% vs 0%, p=0.05. Other subsites: similar survival with both approaches",
        "Conclusion: supports primary surgery for resectable cancers of the oral cavity and maxillary sinus; elsewhere the two strategies had similar survival. Subset results rest on small numbers",
    ], read=[ABSTRACT("25639864")], tags=[EARLY, ABS]),
    E("Tata Memorial, supraglottic larynx / pyriform sinus", "surgery + PORT vs radical RT with salvage surgery, resectable T3-T4", [
        "Randomised 1991-1995, 72 patients (64 evaluable: 35 vs 29); mean follow-up 24 months",
        CIT("14602495"),
        "5-year DFS 70% (surgery + PORT) vs 50% (RT), p=0.04; 5-year OS 73% vs 77%, p=0.79. Voice/larynx preserved in 18 of 29 patients (62%) treated with RT",
        "Conclusion: RT with surgical salvage is feasible in low-volume disease. For current larynx-preservation trials see " + W("Larynx", "Larynx"),
    ], read=[ABSTRACT("14602495")], tags=[ABS]),
    E("UK intra-oral / oropharynx trial", "surgery + postoperative RT vs radical RT alone", [
        "Randomised, multicentre; 350 patients planned, closed after 35 because of a marked survival difference",
        CIT("9704176"),
        "23 months after closure: all-cause mortality favoured surgery + PORT, relative death rate 0.24 (95% CI 0.10-0.59), p=0.001",
        "Conclusion: combined treatment was better, but a trial stopped at 35 patients is likely to overstate the effect",
    ], read=[ABSTRACT("9704176")], tags=[EARLY, ABS]),
])

# ---------------------------------------------------------------- pre-op vs post-op
PREOP = S("after:Pre-op_RT_vs_Post-op_RT", "Pre-op vs post-op RT" + H, [
    E("ARTSCAN 2 (Sweden)", "preoperative accelerated RT vs surgery + conventional postoperative RT, resectable oral cavity SCC", [
        "Randomised, 250 patients. Pre-op: 68 Gy in 43 fractions over 4.5 weeks (concomitant boost), then surgery. Post-op: 60 or 66 Gy in 6-7 weeks, with 66 Gy + cisplatin for high-risk features. Median follow-up 5 years for LRC, 9 years for OS",
        CIT("34793864"),
        CIT("42431267"),
        "5-year LRC 73% (95% CI 65-82) pre-op vs 78% (95% CI 70-85) post-op; no significant difference in LRC or OS. Toxicity was more pronounced with preoperative RT",
        "2026 report (240 patients, intention to treat): worse scores on some head and neck quality-of-life scales up to 2 years after preoperative RT, which was also less effective and more expensive in the cost-utility analysis",
        "Conclusion: preoperative accelerated RT does not improve outcome; postoperative conventional RT stays the reference",
    ], read=[ABSTRACT("34793864"), ABSTRACT("42431267")], tags=[ABS]),
    E("Vandenbrouck, France 1967-1969", "preoperative vs postoperative RT, hypopharynx", [
        "Randomised, 49 patients; 55 Gy before or after surgery. Stopped early for an unexpectedly high postoperative death rate in the preoperative arm",
        "OS 56% with postoperative vs 20% with preoperative RT, p &lt;0.01. Figures as tabulated in the American Radium Society systematic review:",
        CIT("33098180"),
    ], read=[FULL("33098180")], tags=[EARLY]),
])

# ---------------------------------------------------------------- surgery alone vs PORT
ALONE = S("after:Surgery_alone_vs_Postop_RT", "Surgery alone vs surgery + PORT" + H, [
    E("AREST (India, Head and Neck Cooperative Oncology Group; CTRI/2017/07/009114, NCT03853655)", "adjuvant RT vs observation, pT1-2 pN0 oral SCC with intermediate-risk features", [
        "Phase III, open label, multicentre: 392 patients (191 RT, 201 observation). Margins of at least 5 mm, neck dissection of at least levels I-III with 16 or more nodes, depth of invasion of 5 mm or more, and at least one risk factor (such as depth 5-10 mm, perineural or lymphovascular invasion, poor differentiation). RT 60 Gy in 30 fractions to tumour bed and neck at risk. Primary endpoint locoregional recurrence-free survival (LRFS); median follow-up 47.2 months",
        "Nair SV, et al. Adjuvant radiotherapy versus observation following curative surgery for early-stage oral squamous cell carcinoma (AREST). ASCO Annual Meeting 2026, abstract 6000. " + a("https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.6000", "J Clin Oncol 2026;44(16_suppl):6000") + ".",
        "3-year LRFS 89.2% (RT) vs 80.9% (observation), HR 0.52 (95% CI 0.30-0.91), p=0.02; per protocol 91.1% vs 80.9%, HR 0.43 (95% CI 0.23-0.80)",
        "DFS and OS: no significant difference (no figures given). Larger effect in oral tongue than buccal mucosa (exploratory). Toxicity not reported",
        "Conclusion: RT lowers locoregional recurrence after adequate surgery without a survival gain so far. Congress data read in two conference digests, because the abstract page did not open; full paper awaited",
    ], read=[("OncoDaily report of the abstract", "https://oncodaily.com/oncolibrary/radiotherapy/adjuvant-radiotherapy-2026"), ("Oncbrain ASCO 2026 digest", "https://oncbrain.oncologytoolkit.com/tags/asco-2026/"), ("Trial record", "https://ctv.veeva.com/study/adjuvant-radiotherapy-in-early-stage-oral-cancers")], tags=[CONG]),
    E("Oviedo, Spain", "surgery + PORT vs surgery alone, stage III-IV, clear margins and no extracapsular extension", [
        "Randomised 1994-1995: 51 patients, 42 evaluable (21 with PORT); minimum follow-up 3 years",
        CIT("15605806"),
        "Locoregional recurrence 15 of 21 patients in each group; 5-year disease-specific survival 35% in both",
        "Conclusion: no benefit seen, but the trial is far too small to exclude one, and recurrence was very frequent in both arms",
    ], read=[ABSTRACT("15605806")], tags=[ABS]),
    E("Early oral cancer (pT1-2 N0): meta-analyses", "PORT vs observation, retrospective comparisons only", [
        (CIT("40075709"), ["pT1-2 N0 with perineural invasion: 7 studies, 522 patients. 5-year OS 88.1% with PORT vs 77.3% without (log OR -0.97, p=0.0061); 5-year DFS 86.3% vs 55% (log OR -0.78, p=0.003). " + "The method was questioned in a later " + a("https://pubmed.ncbi.nlm.nih.gov/42192881/", "comment") + ", with an authors' " + a("https://pubmed.ncbi.nlm.nih.gov/42279361/", "reply")]),
        (CIT("37975480"), ["Oral SCC with perineural invasion, any stage: 9 studies, 690 patients. DFS HR 0.86 (95% CI 0.77-0.97); no difference in OS (HR 1.01, 95% CI 0.38-2.69) or LRC (HR 0.89, 95% CI 0.53-1.50)"]),
        (CIT("39672329"), ["Early tongue cancer: DFS OR 0.53 (95% CI 0.35-0.81) and locoregional recurrence-free survival OR 0.59 (95% CI 0.38-0.93) in favour of PORT; OS HR 1.06 (95% CI 0.42-2.64). Depth of invasion alone was not supported as an indication"]),
        "Conclusion: better local or disease-free outcomes, inconsistent survival results, and a high risk of selection bias. The randomised AREST trial above points the same way",
    ], read=[FULL("40075709"), ABSTRACT("37975480"), ABSTRACT("39672329")], tags=[META]),
    E("Locally advanced larynx", "surgery + PORT vs surgery alone", [
        "Meta-analysis of 7 published studies, 2,007 patients",
        CIT("30734627"),
        "OS HR 0.67 (95% CI 0.56-0.79); DFS HR 0.72 (95% CI 0.53-0.99); local control HR 0.29 (95% CI 0.09-0.99), all in favour of PORT",
    ], read=[ABSTRACT("30734627")], tags=[META, ABS]),
], intro="Few randomised comparisons of surgery with and without PORT exist. The trials quoted above and the Spanish trial below are small and disagree. In early node-negative oral cancer with intermediate-risk features, the phase III AREST trial (2026, congress report) found less locoregional recurrence with PORT but no significant difference in DFS or OS.")

# ---------------------------------------------------------------- PORT vs CRT
CRT = S("after:Post-op_Chemotherapy_+_Radiation", "Concurrent chemoradiotherapy vs RT alone: pooled evidence" + H, [
    E("RTOG 9501 + EORTC 22931, updated combined analysis (2025)", "postoperative RT + cisplatin 100 mg/m2 every 3 weeks vs RT alone", [
        "Individual data of 744 patients from both trials; median follow-up 6.9 years. Extranodal extension (ENE) in 55%, positive margins in 18%",
        CIT("40680992"),
        "All patients: OS HR 0.81 (95% CI 0.68-0.97), p=0.026; 7-year OS 41% vs 33%. Locoregional recurrence HR 0.64 (95% CI 0.48-0.85), 7-year 20% vs 31%; distant metastasis HR 0.83 (95% CI 0.64-1.08)",
        "Cancer-specific mortality HR 0.68 (95% CI 0.55-0.83), but more deaths from other causes: HR 1.51 (95% CI 1.07-2.12); 7-year 21% vs 14%",
        "ENE and/or positive margin: OS HR 0.71 (95% CI 0.57-0.89). Neither feature: HR 0.94 (95% CI 0.68-1.30). The test of interaction was negative (p=0.17), also for margins (p=0.25) and ENE (p=0.46) separately",
        "Conclusion: ENE and positive margins are prognostic but were not shown to predict who benefits from cisplatin, so patients without them may still benefit. This revises the 2005 joint analysis",
    ], read=[FULL("40680992")], tags=[IPD]),
    E("Meta-analyses of published trials", "postoperative chemo-RT vs RT alone", [
        (CIT("39486144"), ["8 randomised studies, 2,376 patients: OS HR 0.86 (95% CI 0.76-0.98), DFS HR 0.85 (95% CI 0.75-0.96), locoregional recurrence OR 0.66 (95% CI 0.53-0.82), distant metastasis OR 0.88 (95% CI 0.67-1.15)"]),
        (CIT("17103410"), ["4 randomised trials: locoregional recurrence RR 0.59 (95% CI 0.47-0.75), OS RR 0.80 (95% CI 0.71-0.90); more severe acute mucosal toxicity"]),
        (CIT("25356100"), ["Better LRC, DFS and OS with chemo-RT (p &lt;0.00001); mucositis or dysphagia RR 1.69"]),
        (CIT("35954368"), ["Oral cavity with minor risk factors only: 13 mostly retrospective studies. Pooled 3-year OS 72.9% (95% CI 65.5-79.2) with chemo-RT; results favoured chemo-RT for OS but not significantly for DFS or locoregional recurrence-free survival"]),
    ], read=[FULL("39486144"), ABSTRACT("17103410"), ABSTRACT("25356100"), FULL("35954368")], tags=[META]),
    E("Patients aged 70 or over", "adjuvant chemo-RT vs RT, ENE and/or positive margins, US National Cancer Database", [
        (CIT("28833217"), ["1,686 patients aged 70 or over: OS HR 0.88 (95% CI 0.73-1.06); after matching 3-year OS 48.8% vs 50.9%, p=0.839"]),
        (CIT("28602410"), ["445 patients aged over 70: OS HR 0.74 (p=0.04) on multivariable analysis, HR 0.78 (p=0.051) with propensity weighting"]),
        "Conclusion: the survival gain of the trials is not clearly reproduced in older patients; both are registry data with selection bias",
    ], read=[ABSTRACT("28833217"), ABSTRACT("28602410")], tags=[RETRO, ABS]),
], intro="Adding cisplatin to PORT improves locoregional control and, in pooled data, OS. The survival gain is partly offset by deaths from other causes. The common rule of giving chemotherapy only for ENE or positive margins comes from an unplanned subgroup analysis, and its 2025 update found no significant interaction.")

SEQ = S("after:Post-op_Sequential_Chemo_+_RT", "Adjuvant and maintenance systemic therapy after local treatment" + H, [
    E("ACTS-HNC (Japan; NCT00336947)", "S-1 vs UFT for 1 year after curative treatment, stage III-IVB", [
        "Phase III, 526 patients (505 analysed) after surgery with or without chemo-RT, or after curative (chemo)RT. S-1 80-120 mg/day vs UFT 300-400 mg/day",
        CIT("25671770"),
        "3-year DFS (primary) 64.1% (S-1) vs 60.0% (UFT), HR 0.87 (95% CI 0.66-1.16), p=0.34. 3-year OS 82.9% vs 75.8%, HR 0.64 (95% CI 0.44-0.94), p=0.022",
        "More grade 3+ leukopenia (5.2%), neutropenia (3.6%), thrombocytopenia (2.0%) and stomatitis (2.4%) with S-1",
        "Conclusion: primary endpoint not met; OS was better with S-1. There was no arm without adjuvant drug",
    ], read=[FULL("25671770")]),
    E("Afatinib maintenance", "afatinib vs placebo after chemo-RT", [
        (CIT("36434888"), ["GORTEC 2010-02 (NCT01427478), phase III, after surgery and cisplatin-RT: 134 patients randomised to 1 year of drug or placebo, stopped early. 2-year DFS 61% (afatinib) vs 64%, HR 1.12 (95% CI 0.70-1.80)"]),
        (CIT("31194247"), ["LUX-Head &amp; Neck 2 (NCT01345669), phase III after definitive chemo-RT: 617 patients, stopped for futility. DFS HR 1.13 (95% CI 0.81-1.57); more rash, stomatitis and diarrhoea"]),
        "Conclusion: not recommended outside trials",
    ], read=[ABSTRACT("36434888"), ABSTRACT("31194247")], tags=[EARLY, ABS]),
    E("Everolimus maintenance (NCT01111058)", "everolimus 10 mg/day vs placebo for up to 1 year in patients free of disease after definitive treatment", [
        "Randomised, double blind, phase II, 13 centres, 2010-2015: 52 patients (28 vs 24); primary endpoint PFS",
        CIT("36194164"),
        "PFS HR 0.44 (95% CI 0.17-1.17), p=0.093; OS p=0.29. p16-negative subgroup (31 patients): PFS HR 0.26 (95% CI 0.07-0.97)",
        "Conclusion: signal in p16-negative and TP53-mutated tumours, not confirmed in a larger trial",
    ], read=[FULL("36194164")], tags=[RP2]),
    E("TG4050 individualised neoantigen vaccine (NCT04183166)", "vaccine straight after adjuvant treatment vs only at relapse, HPV-negative resected SCC", [
        "Randomised phase I after surgery and adjuvant RT with or without cisplatin; 32 evaluable patients (16 per arm)",
        CIT("42744798"),
        "Median follow-up 30 months: no relapse in 16 immediately vaccinated patients vs 3 of 16 controls. No further relapse in either arm at a median of 41 months. Neoantigen-specific T cells in 73.3% of vaccinated patients",
        "Conclusion: well tolerated and immunogenic; too small for conclusions on efficacy",
    ], read=[FULL("42744798")], tags=["Randomised phase I"]),
    E("Older adjuvant chemotherapy trials", "small or early randomised trials not described above", [
        (CIT("11735172"), ["Hong Kong: levamisole + UFT vs none, 65 patients. 5-year DFS 57% vs 39% (p=0.207); distant metastasis 10% vs 32% (p=0.06)"]),
        ("Head and Neck Contracts Program (USA, 1978-1982): 462 patients, PORT alone vs induction cisplatin-bleomycin with or without 6 months of adjuvant cisplatin", ["No difference in OS or DFS; fewer distant relapses with adjuvant cisplatin (p &lt;0.03)"]),
        ("Rao, India (1987-1989): 135 patients with oral cancer, perioperative methotrexate vs none, no RT", ["DFS 71% vs 45%, p &lt;0.01"]),
        "The last two are quoted from the tables of the American Radium Society systematic review (" + a("https://pubmed.ncbi.nlm.nih.gov/33098180/", "Margalit 2021") + ")",
    ], read=[ABSTRACT("11735172"), FULL("33098180")]),
])

CONC = S("after:Post-op_Concurrent_Chemo-RT", "Concurrent systemic therapy with PORT" + H, [
    E("RTOG 9501 / Intergroup, 10-year results (NCT00002670)", "PORT + cisplatin 100 mg/m2 on days 1, 22, 43 vs PORT alone (60 Gy in 6 weeks), high-risk resected SCC", [
        "Phase III, 410 analysable patients; median follow-up of survivors 9.4 years",
        CIT("22749632"),
        "RT vs RT + cisplatin at 10 years: locoregional failure 28.8% vs 22.3% (p=0.10), DFS 19.1% vs 20.1% (p=0.25), OS 27.0% vs 29.1% (p=0.31)",
        "Unplanned subgroup with ENE and/or positive margin: locoregional failure 33.1% vs 21.0% (p=0.02), DFS 12.3% vs 18.4% (p=0.05), OS 19.6% vs 27.1% (p=0.07)",
        "Late grade 3-5 toxicity 20.5% (RT) vs 24.9% (RT + cisplatin), p=0.34; grade 4 late toxicity 3.9% vs 7.3%",
        "Conclusion: no significant long-term difference overall; benefit seen in the ENE/positive-margin subgroup. See the pooled 2025 update above, which found no interaction",
    ], read=[FULL("22749632")]),
    E("JCOG1008 (Japan)", "PORT + weekly cisplatin 40 mg/m2 (7 cycles) vs 3-weekly cisplatin 100 mg/m2 (3 cycles), ENE and/or positive margins", [
        "Phase II/III non-inferiority trial, 2012-2018: 261 patients (129 vs 132), RT 66 Gy in 33 fractions; primary endpoint OS, margin HR 1.32",
        CIT("35230884"),
        CIT("42361282"),
        "Final analysis (median follow-up 5.6 years): 5-year OS 71.2% (weekly) vs 58.7% (3-weekly), HR 0.76 (95% CI 0.52-1.12). 5-year relapse-free survival 64.3% vs 53.0%, HR 0.81 (95% CI 0.57-1.16)",
        "Toxicity (weekly vs 3-weekly): grade 3+ neutropenia 35% vs 49%, infection 7% vs 12%; less renal and hearing impairment. Treatment-related deaths 2 (1.6%) vs 0. No late event differed by more than 10%",
        "Conclusion: weekly 40 mg/m2 is non-inferior for OS and a reasonable alternative",
    ], read=[FULL("35230884"), FULL("42361282")]),
    E("Tata Memorial weekly vs 3-weekly trial (CTRI/2012/10/003062)", "RT + cisplatin 30 mg/m2 weekly vs 100 mg/m2 every 3 weeks; 93% treated postoperatively", [
        "Phase III non-inferiority trial, 2013-2017: 300 patients (150 per arm); primary endpoint LRC",
        CIT("29220295"),
        CIT("39074566"),
        "Update (median follow-up 6.91 years): 5-year LRC 48.09% (weekly) vs 56.76% (3-weekly), HR 1.44 (95% CI 1.03-2.03), p=0.034; 5-year OS 43.60% vs 50.55%, p=0.19",
        "Acute grade 3+ toxicity 71.6% (weekly) vs 84.6%, p=0.006; more late hearing dysfunction with 3-weekly cisplatin",
        "Conclusion: 30 mg/m2 weekly gave worse locoregional control. The weekly dose differs from the 40 mg/m2 of JCOG1008. For definitive chemo-RT see " + W("Concurrent_Chemo-RT", "Concurrent Chemo-RT"),
    ], read=[ABSTRACT("29220295"), ABSTRACT("39074566")], tags=[ABS]),
    E("OCAT (Tata Memorial; NCT00193843)", "PORT vs concurrent chemo-RT vs accelerated PORT (6 fractions/week), resected oral cavity SCC with adverse features", [
        "Phase III, three arms, 2005-2013; standard arm 60 Gy in 30 fractions; median follow-up 95.9 months; primary endpoint 5-year LRC",
        CIT("36669426"),
        "10-year LRC 60.2% (PORT) vs 61.4% (chemo-RT) vs 65.7% (accelerated), p=0.57; DFS 37.4% vs 43.9% vs 39.6%, p=0.40; OS 39.7% vs 46.6% vs 40.4%, p=0.40",
        "T3-T4 with N2-N3 and ENE together: OS HR 0.58 for chemo-RT and 0.60 for accelerated RT vs PORT (DFS HR 0.53 and 0.63)",
        "Conclusion: no benefit of intensification for all patients or for a single adverse factor; only a combination of high-risk features may justify it",
    ], read=[ABSTRACT("36669426")], tags=[ABS]),
    E("Gliwice, Poland (ISRCTN65457367)", "7-days-a-week PORT (p-CAIR) vs PORT + cisplatin, high-risk oral cavity/oropharynx", [
        "Randomised 2007-2013: 111 patients, about 40% of the planned number (slow accrual). 63 Gy in 1.8 Gy fractions, 7 days a week, vs 5 days a week with cisplatin 80-100 mg/m2 on days 1, 22, 43",
        CIT("32960662"),
        CIT("26934504"),
        "5-year LRC 62% (p-CAIR) vs 81% (chemo-RT), HR 0.56, p=0.18; OS HR 1.03, p=0.90. Mucosal and late reactions similar; more haematological toxicity with chemo-RT",
        "Conclusion: trend to better locoregional control with chemo-RT without a survival gain",
    ], read=[ABSTRACT("32960662"), ABSTRACT("26934504")], tags=[EARLY, ABS]),
    E("Docetaxel-RT vs cisplatin-RT (China; NCT02923258)", "resected stage III-IV oral SCC with high-risk features", [
        "Randomised phase II, 224 patients; RT 60-66 Gy with docetaxel 20 mg/m2 weekly for 6 cycles vs cisplatin 100 mg/m2 every 3 weeks; primary endpoint 2-year DFS; median follow-up 28.8 months",
        CIT("39075531"),
        "2-year DFS 63.7% (docetaxel) vs 56.1% (cisplatin), p=0.55; OS, locoregional and distant control comparable; fewer grade 3-4 haematological events with docetaxel",
        "Conclusion: possible alternative; the trial was powered for superiority, not for equivalence",
    ], read=[FULL("39075531")], tags=[RP2]),
    E("Lapatinib (NCT00424255)", "PORT + cisplatin with lapatinib or placebo, then 12 months of maintenance; ENE and/or margin of 5 mm or less", [
        "Phase III, double blind, 688 patients (346 vs 342); 66 Gy with cisplatin 100 mg/m2 on days 1, 22, 43; median follow-up 35.3 months; ended early when DFS events levelled off",
        CIT("26527790"),
        "Median DFS 53.6 months (lapatinib) vs not reached, HR 1.10 (95% CI 0.85-1.43); no OS difference and no effect by HPV status. Serious adverse events 48% vs 40%",
        "Conclusion: no benefit and more toxicity",
    ], read=[ABSTRACT("26527790")], tags=[EARLY, ABS]),
    E("Small trials and single-arm studies of other concurrent drugs", "postoperative setting", [
        (CIT("27733374"), ["Panitumumab + weekly cisplatin 30 mg/m2 + RT (single arm, 44 evaluable, HPV-negative): 2-year PFS 70% (95% CI 58-85), OS 72% (95% CI 60-87)"]),
        ("Bandyopadhyay, India (2006-2008): PORT with or without weekly cisplatin 35-40 mg/m2, 54 patients with oral cancer, randomised", ["LRC 51.4% vs 35.6% (p=0.39), 5-year OS 56.4% vs 51.3%, more grade 3-4 toxicity; as tabulated by " + a("https://pubmed.ncbi.nlm.nih.gov/33098180/", "Margalit 2021")]),
        "No randomised comparison of postoperative nedaplatin or S-1 with cisplatin was found",
    ], read=[ABSTRACT("27733374"), FULL("33098180")]),
], intro="Three-weekly cisplatin 100 mg/m2 is the schedule with the longest record. Weekly 40 mg/m2 was non-inferior for OS in JCOG1008, whereas weekly 30 mg/m2 gave worse locoregional control in the Tata trial. In OCAT neither chemotherapy nor acceleration improved outcome in unselected resected oral cancer. Adding lapatinib gave no benefit.")

IO = S("after:Post-op_Concurrent_Chemo-RT", "Immunotherapy with postoperative (chemo)radiotherapy" + H, [
    E("NIVOPOST-OP / GORTEC 2018-01 (NCT03576417)", "PORT + cisplatin with or without nivolumab, high-risk resected SCC", [
        "Phase III, open label, 82 sites in 6 European countries, 2018-2024: 680 patients randomised, 666 analysed. ENE, microscopically positive margins, 4 or more involved nodes without ENE, or multiple perineural invasion. RT 66 Gy with cisplatin 100 mg/m2 every 3 weeks x3; experimental arm nivolumab 240 mg, then 360 mg x3 with chemo-RT, then 480 mg every 4 weeks x6. Primary endpoint DFS (investigator); median follow-up 30.3 months",
        CIT("41448222"),
        "3-year DFS 63.1% (nivolumab) vs 52.5%, HR 0.76 (95% CI 0.60-0.98), p=0.034",
        "By PD-L1 combined positive score: HR 0.85 (95% CI 0.42-1.75) for &lt;1, 0.64 (95% CI 0.45-0.91) for 1-19, 0.88 (95% CI 0.56-1.37) for 20 or more",
        "3-year locoregional relapse 13% vs 20%, HR 0.63 (95% CI 0.42-0.94); no clear effect on distant metastasis. OS immature: 74% vs 68% alive at 3 years",
        "Treatment-related grade 3 events 73% vs 68%, grade 4 10% vs 5%, serious events 33% vs 19%; 2 treatment-related deaths in each arm",
        "Conclusion: DFS improved with a moderate increase in toxicity; the authors propose a new standard. A 2026 congress analysis found the DFS benefit maintained after extensive neck dissection (" + a("https://pubmed.ncbi.nlm.nih.gov/42955318/", "Schnellhardt 2026") + ")",
    ], read=[ABSTRACT("41448222"), ("ASCO Post, January 2026", "https://ascopost.com/articles/2026/01-january/addition-of-postoperative-nivolumab-to-cisplatin-and-radiotherapy-in-high-risk-locally-advanced-hnscc/"), ("ASCO Daily News (LBA2, 2025)", "https://dailynews.ascopubs.org/do/nivopostop-trial-demonstrates-dfs-benefit-adjuvant-nivolumab-high-risk-hnscc")]),
    E("ADRISK (Germany; EudraCT 2017-002546-74)", "PORT + cisplatin with or without pembrolizumab 200 mg every 3 weeks for up to 12 months", [
        "Randomised phase II, 2018-2023, high risk (R1, ENE) or intermediate risk (margin below 5 mm, N2 or more): 211 patients, 204 analysed (102 per arm); 66 Gy to primary and nodes with ENE; median follow-up 30 months; primary endpoint event-free survival (EFS)",
        "Dietz A, et al. ESMO Congress 2025 and EU Clinical Trials Register results (published 1 May 2026). Protocol: " + CIT("37025596"),
        "EFS HR 0.81 (95% CI 0.49-1.35), p=0.423; OS HR 0.85 (95% CI 0.46-1.57), p=0.591. HPV-unrelated with CPS 10 or more: EFS HR 0.80 (95% CI 0.43-1.48). No new safety signal",
        "Conclusion: primary endpoint not met, with fewer events than expected",
    ], read=[("EU Clinical Trials Register, results", "https://www.clinicaltrialsregister.eu/ctr-search/trial/2017-002546-74/results"), ("OncoDaily, ESMO 2025", "https://oncodaily.com/voices/adrisk-trial-394619")], tags=[RP2, CONG]),
    E("NRG-HN003", "adjuvant pembrolizumab + cisplatin-RT, HPV-negative with ENE or positive margin", [
        "Phase I with expansion cohort, 34 patients",
        CIT("34207599"),
        "Recommended schedule: pembrolizumab 200 mg every 3 weeks x8, starting 1 week before chemo-RT; 28 patients (82%) received 5 or more doses. Dose-limiting events: fever, wound infection, diverticulitis, nausea",
        "Conclusion: safe and feasible",
    ], read=[FULL("34207599")], tags=["Phase I"]),
    E("Meta-analysis of adjuvant checkpoint inhibitors (NIVOPOST-OP + KEYNOTE-689)", "two phase III trials, 1,394 patients", [
        CIT("42150812"),
        "DFS HR 0.75 (95% CI 0.65-0.87); OS HR 0.74 (95% CI 0.65-0.85) as printed; CPS 1 or more: HR 0.66 (95% CI 0.49-0.88)",
        "Caution: the trials differ (KEYNOTE-689 gave pembrolizumab before and after surgery), and OS data of NIVOPOST-OP were immature. Neoadjuvant and perioperative trials: see " + W("Neoadjuvant_Chemo", "Neoadjuvant Chemo"),
    ], read=[ABSTRACT("42150812")], tags=[META, ABS]),
    "<li>Atezolizumab after definitive local therapy (IMvoke010) and checkpoint inhibitors with definitive chemo-RT: see " + W("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + "</li>",
])

PEND = S("after:Pending", "Results and status of postoperative trials" + H, [
    E("RTOG 0920 (NCT00956007): results", "PORT with or without weekly cetuximab, intermediate-risk resected SCC of oral cavity, oropharynx or larynx", [
        "Phase III, 2009-2018: 702 enrolled, 577 randomised and eligible; IMRT 60-66 Gy; primary endpoint OS; median follow-up 7.2 years; 63.6% oral cavity, 80.2% HPV-negative",
        CIT("39841939"),
        "5-year OS 76.5% (cetuximab) vs 68.7%, HR 0.81, one-sided p=0.0747 (not significant). 5-year DFS 71.7% vs 63.6%, HR 0.75 (95% CI 0.57-0.98), one-sided p=0.0168",
        "HPV-negative: OS HR 0.80 (95% CI 0.59-1.08), DFS HR 0.75 (95% CI 0.57-0.98). HPV-positive: no benefit seen. The test of interaction with HPV was not significant",
        "Acute grade 3-4 toxicity 70.3% vs 39.7%, mostly skin and mucosa; late grade 3+ 33.2% vs 29.0% (p=0.31); no grade 5",
        "Conclusion: DFS but not OS improved; an option for selected HPV-negative patients",
    ], read=[FULL("39841939")]),
    E("RTOG 0234 (NCT00084318): results", "PORT 60 Gy + weekly cetuximab with cisplatin 30 mg/m2 or docetaxel 15 mg/m2 weekly, high-risk features", [
        "Randomised phase II, 2004-2006, 238 patients; median follow-up 4.4 years; each arm compared with the RTOG 9501 chemo-RT arm",
        CIT("25002723"),
        "2-year OS 69% (cisplatin) vs 79% (docetaxel); 2-year DFS 57% vs 66%. DFS vs historical control: HR 0.76 (p=0.05) and 0.69 (p=0.01)",
        "Grade 3-4 myelosuppression 28% vs 14%; mucositis 56% vs 54%",
        "Conclusion: docetaxel-cetuximab was taken forward to RTOG 1216",
    ], read=[ABSTRACT("25002723")], tags=[RP2]),
    E("RTOG 1216 (NCT01810913): no published results", "PORT + cisplatin vs PORT + docetaxel-cetuximab vs PORT + cisplatin-atezolizumab, high-risk features", [
        "Phase II/III, target 684 patients. Opened March 2013; the phase II part is complete and the phase III part opened in July 2020; listed as temporarily closed to accrual since 23 July 2026",
        "The NRG patient page says only that first results were better with docetaxel + cetuximab; no figures were found in PubMed or congress reports",
    ], read=[("NRG Oncology, RTOG 1216", "https://nrgoncology.org/Clinical-Trials/Protocol/rtog-1216"), ("NRG Oncology, patient information", "https://www.nrgoncology.org/?p=22831")]),
    E("Stopped trials", "postoperative setting", [
        "XRay Vision (NCT05386550): xevinapant or placebo + PORT in cisplatin-ineligible patients, phase III. Terminated with 166 patients listed, after the related TrilynX trial failed; no outcome data found",
        "ADHERE (NCT03673735): durvalumab with and after postoperative cisplatin-RT, HPV-negative, phase III. Withdrawn, 0 patients",
    ], read=[("Trial record, XRay Vision", "https://ctv.veeva.com/study/phase-iii-xevinapant-debio-1143-and-radiotherapy-in-resected-la-scchn-high-risk-cisplatin-inelig"), ("Review noting the closure", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12658960/"), ("Trial record, ADHERE", "https://ctv.veeva.com/study/maintenance-immune-check-point-inhibitor-following-post-operative-chemo-radiation-in-subjects-with-h")]),
])

N1 = S("after:Pathologic_N1_Disease", "PORT for pN1 disease" + H, [
    E("Oral cavity pN1: meta-analysis (2024)", "PORT vs surgery alone", [
        "10 retrospective studies (2005-2022), 2,888 patients",
        CIT("38751691"),
        "pN1 without ENE: OS HR 0.76 (95% CI 0.61-0.94). Without ENE or positive margins: OS HR 0.71 (95% CI 0.56-0.89), regional recurrence RR 0.35 (95% CI 0.15-0.83)",
        "No ENE, positive margin, perineural or lymphovascular invasion: no significant difference in 5-year OS (RR 0.48, 95% CI 0.07-3.41) or DFS (RR 0.37, 95% CI 0.07-2.06), with very few patients",
        "Conclusion: PORT may improve OS in pN1 disease, but the decision still depends on other risk factors",
    ], read=[FULL("38751691")], tags=[META]),
    E("Other pN1 data", "small meta-analysis and cohorts", [
        (CIT("21603991"), ["Meta-analysis, pT1-2 pN1 oral and oropharyngeal SCC without other risk factors: 1 randomised and 6 retrospective studies, too heterogeneous for a conclusion (crude mortality 44% with PORT vs 34% without)"]),
        (CIT("35953555"), ["Retrospective, 208 patients with pN1 SCC (79 with neck PORT), median follow-up 64.6 months: no difference in regional recurrence-free, distant metastasis-free or overall survival, also after matching"]),
        (CIT("42927708"), ["Retrospective, 85 patients with pT1-2 pN1 oral SCC without ENE: OS HR 0.94 (95% CI 0.46-1.92), regional recurrence-free survival HR 0.81 (95% CI 0.30-2.17). Possible benefit in pT2, age under 70 or fewer than 18 nodes removed"]),
        "A German multicentre randomised trial of PORT for pN1 was registered (" + a("https://pubmed.ncbi.nlm.nih.gov/20028566/", "protocol, 2009") + "); no results were found",
    ], read=[ABSTRACT("21603991"), ABSTRACT("35953555"), ABSTRACT("42927708")], tags=[RETRO, ABS]),
])

RISK = S("after:High-risk_groups", "Pathological risk factors: margins, ENE, perineural invasion" + H, [
    E("Margin width, oral cavity", "meta-analyses", [
        (CIT("36891759"), ["7 studies, 2,215 patients: local recurrence RR 2.09 (95% CI 1.53-2.86) for margins under 5 mm vs 5 mm or more. By width: RR 2.96 (0-0.9 mm), 2.01 (1.0-1.9), 2.17 (2.0-2.9), 1.8 (3.0-3.9), 0.98 (4.0-4.9)"]),
        (CIT("42399960"), ["41 studies, 61,863 patients: poor margin OS HR 1.56 (95% CI 1.37-1.77), DFS HR 1.72 (95% CI 1.29-2.28); low ratio of margin to depth of invasion OS HR 1.36 (95% CI 1.21-1.54)"]),
        (CIT("43111127"), ["236 studies, 563,664 patients (1980-2025): pooled positive margin rate 13% (95% CI 12-15), close margin 28% (95% CI 24-31); T3/T4 about twice the positive margin rate of T1/T2 (RR 2.02)"]),
    ], read=[FULL("36891759"), FULL("42399960"), ABSTRACT("43111127")], tags=[META]),
    E("Margins at other sites and after chemo-RT", "positive or close vs clear margins", [
        (CIT("40400380"), ["Hypopharynx, meta-analysis of 7 retrospective studies, 619 patients, 94% with adjuvant treatment: positive or close margins OS HR 1.78 (95% CI 0.79-4.04), DFS HR 1.43 (95% CI 0.82-2.49), not significant"]),
        (CIT("36821132"), ["Secondary analysis of the randomised lapatinib trial, 630 patients, all with chemo-RT: one high-risk feature (ENE or margin) vs both, OS HR 0.65 (95% CI 0.49-0.87). The effect of margin width varied with site and HPV status and was mostly not significant"]),
        "Margins after transoral surgery: see " + W("Oropharynx", "Oropharynx"),
    ], read=[ABSTRACT("40400380"), ABSTRACT("36821132")], tags=[ABS]),
    E("Extranodal extension: prognosis and extent", "meta-analyses and cohorts of minor (2 mm or less) vs major ENE", [
        (CIT("41655423"), ["Meta-analysis, 16 studies, about 3,900 patients: ENE, pathological or radiological, was associated with worse survival"]),
        (CIT("27865373"), ["Meta-analysis: ENE raised locoregional recurrence and distant metastasis, but had no adverse effect in HPV-positive oropharyngeal cancer"]),
        (CIT("32615441"), ["384 node-positive oral cancers (62 minor, 114 major ENE): adjuvant chemotherapy improved DFS with major ENE (HR 0.49, 95% CI 0.29-0.85), not clearly with minor ENE"]),
        (CIT("42603751"), ["47 oral cancers with ENE: major vs minor DFS HR 5.47 (95% CI 1.19-25.08); no OS difference (p=0.34)"]),
        (CIT("38660928"), ["113 oral cancers with ENE and adjuvant treatment: no difference between major and minor ENE in DFS (HR 1.18, 95% CI 0.72-1.92) or OS (HR 1.17, 95% CI 0.70-1.96)"]),
        (CIT("26514096"), ["245 node-positive neck dissections, oral cavity: prognostic cut-off at 1.7 mm; minor ENE did not differ from no ENE"]),
        "Conclusion: ENE is a strong prognostic factor in HPV-negative cancer; whether minor ENE needs chemotherapy is unresolved",
    ], read=[ABSTRACT(p) for p in ("41655423", "27865373", "32615441", "42603751", "38660928", "26514096")], tags=[META, RETRO, ABS]),
    E("International definitions of ENE (2024-2026)", "consensus documents", [
        (CIT("38936387"), ["Head and Neck Cancer International Group: 3-round Delphi of 19 pathologists from 15 groups; agreed terms and criteria for pathological ENE and soft tissue metastasis, endorsed by 19 organisations"]),
        (CIT("41449157"), ["HN-CLEAR: criteria and terms aligned across WHO, ICCR, AJCC, UICC and pathology societies and tested by 30 further pathologists"]),
        (CIT("39918634"), ["The same initiative's open-access recommendations on criteria and terminology"]),
        (CIT("38936388"), ["Separate criteria for ENE detected on imaging"]),
        "Relevance: reported ENE rates varied widely between centres, and ENE decides on chemotherapy in most guidelines",
    ], read=[ABSTRACT(p) for p in ("38936387", "41449157", "39918634", "38936388")], tags=["Consensus", ABS]),
    E("HPV-positive oropharynx with ENE or positive margins", "adjuvant RT vs chemo-RT, US National Cancer Database", [
        "Retrospective, 14,071 surgically treated p16+ patients, 2010-2017",
        CIT("34931386"),
        "OS, chemo-RT vs RT: positive margins HR 0.84 (95% CI 0.56-1.28), ENE HR 0.93 (95% CI 0.69-1.27), both HR 0.73 (95% CI 0.41-1.31)",
        "Postoperative de-escalation trials in HPV-positive disease (E3311, MC1273, MC1675, AVOID, PATHOS): see " + W("Oropharynx", "Oropharynx"),
    ], read=[ABSTRACT("34931386")], tags=[RETRO, ABS]),
], intro="ENE and positive margins are the strongest adverse factors after surgery. In oral cancer, local recurrence rises when the margin is below about 4-5 mm. Studies disagree on whether ENE of 2 mm or less carries the same risk as major ENE, and international groups have now agreed on common definitions.")

GL_ESMO = G("after:High-risk_groups", "EHNS-ESMO-ESTRO 2020: postoperative treatment", [
    ("Postoperative RT:", "for pT3-4, R1 or R2 margins, perineural or lymphatic invasion, more than one involved node, or extracapsular extension" + refs(GR("RTOG 73-03", "1993628"), GR("Dose trial, MD Anderson", "8482629")), "II, A"),
    ("Chemo-RT:", "for R1 resection and extracapsular extension; 66 Gy with cisplatin 100 mg/m2 every 3 weeks" + refs(GR("EORTC 22931", "15128894"), GR("RTOG 9501", "15128893"), GR("Joint analysis", "16161069")), "I, A"),
    ("Dose:", "58 Gy with one risk factor, 63-64 Gy with several", "II, A"),
    ("Timing:", "start within 6-7 weeks of surgery; finish surgery plus RT within 11 weeks" + refs(GR("Ang 2001", "11597795")), "II, A"),
    ("Single involved node:", "RT is optional if at least 15 nodes were examined", "no grade printed"),
    ("Pan-Asian adaptation 2021:", "same indications; every effort to start RT or chemo-RT within 6 weeks of surgery" + refs(GR("Pan-Asian guideline", "34844180")), "II, A"),
], CIT("33239190") + " " + CIT("34844180") + " Read at: " + a("https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf", "University of Milan repository copy") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8710460/", "PMC full text (Pan-Asian)") + ".")

GL_SEOM = G("after:High-risk_groups", "SEOM-TTCC (Spain) 2025: adjuvant treatment", [
    ("RT:", "IMRT, 60-66 Gy", "I, A"),
    ("RT alone:", "may be considered for multiple positive nodes without ENE, perineural, vascular or lymphatic invasion, pT3-pT4, or oral cavity/oropharynx cancer with positive nodes in levels IV-V", "I, A"),
    ("Chemo-RT:", "for positive margins and/or ENE, with cisplatin 100 mg/m2 on days 1, 22, 43", "I, A"),
    ("Weekly cisplatin 40 mg/m2:", "a non-inferior alternative with a better safety profile" + refs(GR("JCOG1008", "35230884")), "I, B"),
    ("Nivolumab:", "added to 3-weekly cisplatin-RT it improved DFS; approval was still pending at the time of writing" + refs(GR("NIVOPOST-OP", "41448222")), "I, A"),
    ("Unfit for platinum:", "consider RT alone", "I, A"),
], CIT("41843267") + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "PMC full text") + ".")

GL_DE = G("after:High-risk_groups", "German evidence-based guideline 2024: adjuvant RT, oropharynx", [
    ("Timing:", "start as soon as the wound has healed and within 6 weeks", "expert consensus, strong"),
    ("p16-positive, stage I-II:", "adjuvant (chemo)RT for R1 or margin below 5 mm, a single node over 3 cm, more than one node, or any node with ENE", "expert consensus, strong"),
    ("pT1-2 pN0:", "omit adjuvant RT if the margin is over 5 mm", "expert consensus, strong"),
    ("pT1-2, one node under 3 cm without ENE:", "RT can be omitted if margins are over 5 mm, there is no lymphatic, venous or perineural invasion and, in p16-negative tumours, grade is G1-G2", "expert consensus, strong"),
    ("Dose:", "54-60 Gy to involved levels without ENE, 66 Gy to levels with ENE, 45-54 Gy to uninvolved levels (p16-positive)", "expert consensus, strong"),
    ("Systemic therapy:", "cisplatin; if not possible, mitomycin C + 5-FU, carboplatin + 5-FU or docetaxel", "expert consensus, strong"),
], CIT("40655928") + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12247573/", "PMC full text") + ".")

GL_ARS = G("after:High-risk_groups", "American Radium Society 2021: appropriate use of postoperative therapy", [
    ("Timing:", "start PORT within 6 weeks of surgery when healing permits", "usually appropriate"),
    ("Chemo-RT:", "for fit patients with positive margins and/or ENE, with cisplatin 100 mg/m2; weekly cisplatin of at least 40 mg/m2 was rated 'may be appropriate' (written before JCOG1008)", "usually appropriate"),
    ("Not eligible for chemotherapy, but high risk:", "altered fractionation", "usually appropriate"),
    ("Intermediate risk (pT3-4, multiple nodes, single node over 6 cm):", "PORT", "usually appropriate"),
    ("Early oral tongue cancer, close or positive margin without re-excision:", "PORT alone; no agreement on neck volume or on added chemotherapy", "usually appropriate"),
    ("Early oral tongue cancer with greater depth of invasion:", "PORT, but no specific depth could be set; treating only the primary site was rated usually not appropriate", "usually appropriate"),
    ("p16-positive oropharynx:", "no routine de-escalation (written before E3311 was published)", "not recommended"),
], CIT("33098180") + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7756212/", "PMC full text") + ".")

GL_OTH = HTML("after:High-risk_groups", "<h4>Other guidelines and consensus papers" + H + "</h4><ul>"
    "<li><b>AIRO-GORTEC 2022, PORT in low- to intermediate-risk early oral SCC:</b> modified Delphi among radiation oncologists; all 14 statements reached agreement in the first round, but clinical cases on the two weakest statements showed large differences between experts. The statements themselves are behind a paywall and were not read. " + CIT("36336113") + "</li>"
    "<li><b>GORTEC/HNCIG 2021, PORT with flaps:</b> sparing the flap was recommended to limit osteoradionecrosis of bone flaps, not for soft tissue; the junction between flap and native tissue should be targeted. " + CIT("33984351") + "</li>"
    "<li><b>Target volumes:</b> ESTRO 2025 guideline for postoperative CTVs in oral cavity cancer, see " + W("RT_Technique", "RT Technique") + "</li>"
    "<li><b>ASTRO</b> (link only): " + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/hpv-positive-oropharyngeal-scc", "HPV-positive oropharyngeal SCC guideline, 2024") + "</li>"
    "<li><b>NCCN</b> (link only): " + a("https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1437", "Head and Neck Cancers") + ". The NCCN lists above date from 2008-2011</li></ul>")

DOSE = S("after:Radiotherapy_dose", "Volume, dose and PET before PORT" + H, [
    E("MD Anderson dose trial, final report", "57.6 vs 63 Gy (lower risk) and 63 vs 68.4 Gy (higher risk), 1.8 Gy fractions: added figures", [
        CIT("28721881"),
        "264 patients. Independent factors for worse LRC: positive margins (p=0.009), ENE (p=0.01), package time of 85 days or more (p=0.002) and non-white race (p=0.0003)",
        "No significant difference between dose levels in either risk group",
    ], read=[FULL("28721881")]),
    E("Washington University", "no RT to the pathologically node-negative neck", [
        "Prospective phase II, 72 evaluable patients (37 oropharynx, 16 larynx, 14 oral cavity); 71% of tumours involved or crossed the midline; median follow-up 53 months",
        CIT("31246526"),
        "Control in the unirradiated pN0 neck 97% (95% CI 93.4-100); 5-year local control 84%, regional control 93%, OS 64%",
        "Conclusion: omission gave excellent neck control without lasting loss of quality of life",
    ], read=[ABSTRACT("31246526")], tags=[SA2, ABS]),
    E("DIREKHT (Germany)", "risk-adapted PORT: 56 Gy instead of 64 Gy to a low-risk primary site and/or no contralateral elective neck RT", [
        "Prospective, multicentre, phase II; pT1-3 pN0-2b (TNM 7), margins of 1 mm or more; 150 patients (94 oropharynx, 82% of them HPV-positive; 53 oral cavity)",
        CIT("39224800"),
        CIT("43227617"),
        "2-year locoregional recurrence 5.6% (95% CI 1.7-9.2) overall (primary endpoint met) and 14.1% (95% CI 3.8-23.2) in oral cavity cancer",
        "5-year analysis of 140 patients without contralateral neck RT (median follow-up 62.5 months): locoregional recurrence 6.0% (95% CI 1.9-9.9), 3.0% in non-irradiated or dose-reduced regions; OS 88.4%; no grade 3 dysphagia after 53 months",
        "Conclusion: contralateral neck RT can be omitted in the selected group; the authors advise caution in oral cavity cancer, above all with dose reduction at the primary site",
    ], read=[FULL("39224800"), ABSTRACT("43227617")], tags=[SA2]),
    E("Elective neck RT in resected oral cavity cancer", "omission of the pN0 or contralateral neck", [
        (CIT("40258417"), ["Netherlands, 12 centres, retrospective: 118 patients with RT to the tumour bed only vs 146 with the pN0 neck included. 5-year regional control 96% in both, OS 80% vs 78%; neck RT increased late grade 2-3 xerostomia (OR 4.93) and dysphagia (OR 5.29)"]),
        (CIT("33476968"), ["Meta-analysis of patients without contralateral neck RT: contralateral recurrence 3.4% (95% CI 2.2-5.4); 1.5% in N0-1 vs 14.4% in N2-3"]),
        "Trials without results: PRESERVE (NCT03997643, randomised, omission of the pN0 neck; " + a("https://pubmed.ncbi.nlm.nih.gov/32795322/", "protocol") + ") and APRON (India, single arm, limited neck RT with 50 Gy in 20 fractions; " + a("https://pubmed.ncbi.nlm.nih.gov/41371164/", "protocol") + ")",
    ], read=[ABSTRACT("40258417"), ABSTRACT("33476968")], tags=[RETRO, META, ABS]),
    E("STEREOPOSTOP-GORTEC 2017-03 (NCT03401840)", "postoperative SBRT to the tumour bed, pT1-2 oral cavity/oropharynx with R1 or margin below 5 mm, no neck RT needed", [
        "Single arm, phase II, 18 French centres, 90 patients, 36 Gy in 6 fractions over 2 weeks; primary endpoint 2-year grade 3+ late toxicity; median follow-up 25 months",
        CIT("41632122"),
        "Grade 3 late toxicity present at 2 years in 2 patients (2.2%), but at least once in 13 (14.6%), mainly soft tissue necrosis and osteoradionecrosis. 2-year local control 92.0% (95% CI 84.6-96.4), OS 88.8%",
        "Conclusion: promising, needs randomised confirmation. Postoperative brachytherapy: see " + W("Brachytherapy", "Brachytherapy"),
    ], read=[FULL("41632122")], tags=[SA2]),
    E("FDG-PET/CT between surgery and PORT", "effect on management", [
        "Retrospective, single centre, 150 patients",
        CIT("40700605"),
        "Management changed in 66 (44.0%), mostly the RT plan; 15 (10.0%) switched to palliative treatment. No association with recurrence or OS",
        "Conclusion: may reveal early relapse if it does not delay RT; false positives need care",
    ], read=[ABSTRACT("40700605")], tags=[RETRO, ABS]),
], intro="Doses above 57.6-63 Gy did not improve control in the randomised dose trial. Prospective single-arm data support leaving out the pathologically negative or the contralateral neck in selected patients, with less certainty in oral cavity cancer. No randomised trial has yet reported on reduced volumes.")

ALT = S("after:Alternative_Fractionation", "Accelerated PORT" + H, [
    E("Meta-analysis (Matuschek 2018)", "accelerated vs conventionally fractionated PORT, high-risk SCC", [
        "6 randomised trials, 988 patients (published data)",
        CIT("30286777"),
        "LRC HR 0.74 (95% CI 0.48-1.13), progression-free survival HR 0.89 (95% CI 0.76-1.04), OS HR 0.88 (95% CI 0.75-1.04): none significant. More acute confluent mucositis, no significant difference in late effects",
        "Conclusion: no general benefit; an option for selected patients only",
    ], read=[FULL("30286777")], tags=[META]),
    "<li>Newer randomised data on accelerated PORT: OCAT (6 fractions a week vs standard PORT vs chemo-RT) and the Gliwice trial (7 days a week vs chemo-RT), both under " + a("#Post-op_Concurrent_Chemo-RT", "Post-op Concurrent Chemo-RT") + ". Other schedules: see " + W("Altered_Fractionation", "Altered Fractionation") + "</li>",
])

TIME = S("after:Overall_treatment_time", "Surgery-to-RT interval and treatment package time" + H, [
    E("NDURE (USA; NCT04030130)", "enhanced patient navigation vs usual navigation to start PORT within 6 weeks", [
        "Randomised, single centre, 2020-2024: 176 patients, 145 evaluable (67 vs 78)",
        CIT("39761486"),
        CIT("42563232"),
        CIT("42490118"),
        "PORT started within 6 weeks: 74% vs 39%, risk difference 35% (90% CI 23-48). Faster completion of the whole treatment package: HR 1.67 (90% CI 1.22-2.29)",
        "Effect seen in nearly all subgroups (e.g. free flap risk difference 40%, postoperative complication 39%). Early postoperative radiation oncology visit (within 21 days) mediated 24% of the effect",
        "Conclusion: delay can be reduced by organisation; the trial was not designed for survival",
    ], read=[FULL("39761486"), FULL("42563232"), ABSTRACT("42490118")]),
    E("Meta-analyses of delay", "observational studies", [
        (CIT("39744810"), ["52 studies: PORT later than 42 days, mortality HR 1.04 (95% CI 1.03-1.06; 16 studies, 254,189 patients); HR 1.10 (95% CI 1.01-1.20) without overlapping registry data"]),
        (CIT("40542897"), ["22 cohorts, 322,569 patients: prolonged package time (mean cut-off 95 days) HR 1.25, longer surgery-to-PORT interval (mean cut-off 6.9 weeks) HR 1.03"]),
        (CIT("37731255"), ["US studies: 48.6% (95% CI 41.4-55.9) of patients start later than 6 weeks; median 45.8 days"]),
        (CIT("38842034"), ["Risk factors for delay: hospital stay over 7 days (OR 2.92), Medicaid or no insurance (OR 2.01), Black race (OR 1.46), readmission within 30 days (OR 1.37)"]),
    ], read=[FULL("39744810"), ABSTRACT("40542897"), FULL("37731255"), FULL("38842034")], tags=[META]),
    E("US National Cancer Database", "surgery followed by RT", [
        (CIT("29742280"), ["15,064 patients: mortality rose with each day beyond 40 days from surgery until day 70 (HR 1.14, 95% CI 1.01-1.28), and with longer RT duration up to 55 days (HR 1.25, 95% CI 1.11-1.41)"]),
        (CIT("30616795"), ["35,167 patients, median package time 96 days: 11 weeks or less vs 12-13 weeks HR 0.90 (95% CI 0.83-0.97); over 17 weeks HR 1.22"]),
    ], read=[FULL("29742280"), ABSTRACT("30616795")], tags=[RETRO]),
    E("JCOG1008, post hoc (ASCO 2026)", "interval from surgery to postoperative chemo-RT", [
        "Reported in a congress review: no increase in locoregional recurrence when chemo-RT started later than recommended. No figures available",
        CIT("42955318"),
    ], read=[ABSTRACT("42955318")], tags=[CONG]),
], intro="Observational data link a start later than 6 weeks and a package time beyond 11-14 weeks with worse survival. The effect of the whole package is larger than that of the interval alone. One randomised trial showed that navigation makes a timely start more frequent.")

BOXES = [(P, x) for x in (SURG_CRT, PREOP, ALONE, CRT, SEQ, CONC, IO, PEND, N1, RISK, GL_ESMO, GL_SEOM, GL_DE, GL_ARS, GL_OTH, DOSE, ALT, TIME)]

NAMES = {P: ["RTOG 9501 / EORTC 22931 combined analysis 2025", "RTOG 9501 10-year", "JCOG1008 final", "Tata weekly vs 3-weekly cisplatin", "OCAT", "NIVOPOST-OP (GORTEC 2018-01)", "ADRISK", "RTOG 0920", "RTOG 0234", "RTOG 1216 status", "AREST", "ARTSCAN 2", "Singapore trial 10-year", "lapatinib", "afatinib maintenance", "ACTS-HNC", "TG4050", "docetaxel-RT (China)", "DIREKHT", "STEREOPOSTOP", "pN0 / pN1, margin and ENE meta-analyses", "NDURE and treatment-delay meta-analyses", "EHNS-ESMO-ESTRO 2020, SEOM-TTCC 2025, German 2024 and ARS 2021 guidelines"]}
UNREADABLE = [
    "NIVOPOST-OP Lancet 2026 full text (paywall): figures beyond the abstract come from ASCO Post and ASCO Daily News",
    "AREST abstract page at ascopubs.org (cookie wall): figures come from two conference digests that agree with each other; toxicity, DFS and OS figures missing",
    "JCOG1008 post hoc timing analysis and NIVOPOST-OP neck dissection analysis (ASCO 2026): only named in a review abstract",
    "AIRO-GORTEC 2022 consensus: abstract only, the 14 statements were not readable",
    "ClinicalTrials.gov records (browser check): trial status taken from other registry pages",
    "OCAT, LUX/GORTEC afatinib, lapatinib, Gliwice, ARTSCAN 2, Singapore update: abstract only",
]
NO_RESULTS = [
    "RTOG 1216 (NCT01810913): temporarily closed to accrual since 23 July 2026, no figures published; read at nrgoncology.org",
    "PRESERVE (NCT03997643): protocol only",
    "APRON (CTRI/2025/03/082341): protocol only",
    "DOSAK pN1 randomised trial: protocol 2009, no results found",
    "XRay Vision (NCT05386550): terminated, no outcome data; ADHERE (NCT03673735): withdrawn, 0 patients",
    "ARO 96-3: no full paper found in PubMed; the 2006 ASCO abstract on the page is still the only report",
    "Postoperative nedaplatin or S-1 concurrent with RT: no randomised trial found",
]
_p = lambda i: f"https://pubmed.ncbi.nlm.nih.gov/{i}/"
ERRORS = [
    "Head_&_Neck/Post-op, Singapore trial: the text says 199 patients; the 2005 abstract says 119 randomised; " + _p(16012523),
    "Head_&_Neck/Post-op, carboplatin trial (Argiris): the text gives 5-year DFS 'RT alone 53% vs carboplatin 41%' and OS '47% vs 41%'; the abstract gives DFS 53% with carboplatin vs 49% with RT and OS 47% with carboplatin vs 41% with RT (arms reversed, one figure wrong); 76 randomised, 72 analysed; " + _p(18091334),
    "Head_&_Neck/Post-op, EORTC 22931: the text calls toxicity differences 'minor' and 'without significantly more complications'; the abstract gives severe adverse effects 41% vs 21% (p=0.001), only late effects being similar; " + _p(15128894),
    "Head_&_Neck/Post-op, France (Bachaud): the text gives cisplatin 50 mg/m2 weekly and severe late toxicity 15% vs 20%; the abstract gives a flat dose of 50 mg weekly and 17% vs 22%; " + _p(8985019),
    "Head_&_Neck/Post-op, RTOG 73-03: the update is dated 1999, but the paper is from 1991. The site shares (hypopharynx 43%, supraglottic larynx 26%) do not fit the abstract, which has 118 supraglottic cancers among 277 patients (43%); " + _p(1993628),
    "Head_&_Neck/Post-op, MD Anderson dose trial 2017: '5-yr and 1-yr FDM 64% and 60%' should read 5- and 10-year; " + _p(28721881),
    "Head_&_Neck/Post-op, RTOG 95-01 (2002 abstract): 'DFS 63% vs 442%' is a typing error; the abstract itself was not read",
    "Head_&_Neck/Post-op, Pending: RTOG 02-34 and 09-20 are listed as ongoing; both are published (2014 and 2025); " + _p(25002723) + " " + _p(39841939),
    "Head_&_Neck/Post-op, EORTC/RTOG joint analysis 2005: its reading that only ENE/positive margins benefit from chemotherapy is qualified by the 2025 update (interaction p=0.17); " + _p(40680992),
    "Head_&_Neck/Post-op, High-risk groups and Radiotherapy dose: the NCCN lists are versions 2008, 2010 and 2011 (and UpToDate 2010) and are out of date",
    "Head_&_Neck/Post-op, Mt. Sinai/SEER 2008: median follow-up is 4.3 years in the abstract, not 4.7; " + _p(18076014),
]
