"""Rectum A: neoadjuvant RT schedules, preop vs postop, interval to surgery, dose escalation, late effects.

Source notes: /home/claude/notes/rectum_A_rt_schedules.md (research session 23 December 2026).
OPERA, RECTAL-BOOST and the Danish endorectal brachytherapy boost trial are covered by another module.
Defines BOXES, NAMES and UNREADABLE for scripts/gen_rectum.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from rectum_common import PL, GR, refs

NEO = "Rectum/Neoadjuvant_RT"

# ============================================================== preop vs postop

KOREA = E("Korean randomised trial, preop vs postop chemoradiotherapy (Park 2011)", "preoperative vs postoperative chemoradiotherapy (50 Gy in 25 fractions with capecitabine 1650 mg/m2/day), locally advanced rectal cancer", [
    "Randomised trial, 240 patients (March 2004 - April 2006). Imbalance between arms in low-lying tumours (below 5 cm from the anal verge): 60% vs 46%, p=0.041.",
    "Park JH, et al. Cancer 2011 (other authors, title, volume and pages not seen). "
    + PL("Korean randomised trial of preoperative vs postoperative capecitabine chemoradiotherapy for locally advanced rectal cancer", "Park", 2011, pmid=21328328) + ".",
    ("Outcomes (preop vs postop), median follow-up 52 months:", [
        "3- and 5-year disease-free survival, overall survival and local recurrence similar between arms (figures not given in the abstract).",
        "Sphincter preservation in low-lying tumours 68% vs 42%, p=0.008.",
    ]),
    "Toxicity: acute and late complications similar (no figures in the abstract).",
    "Conclusion (paraphrased): preoperative chemoradiotherapy increased sphincter preservation in low tumours, with similar survival and local control.",
], read=[("PubMed abstract", "https://www.pubmed.gov/21328328/")], tags=["Abstract only"])

SONG = E("Meta-analysis: preop vs postop chemoradiotherapy (Song 2017)", "preoperative vs postoperative chemoradiotherapy, stage II-III resectable rectal cancer", [
    "Meta-analysis of 3 randomised phase III trials (Korean trial of Park 2011, NSABP R-03 2009, CAO/ARO/AIO-94 2004), about 1272 patients (635 preop, 637 postop).",
    "Song JH, Jeong JU, Lee JH. Preoperative chemoradiotherapy versus postoperative chemoradiotherapy for stage II-III resectable rectal cancer: a meta-analysis of randomized controlled trials. Radiat Oncol J 2017;35(3):198-207. "
    + PL("Preoperative chemoradiotherapy versus postoperative chemoradiotherapy for stage II-III resectable rectal cancer: a meta-analysis of randomized controlled trials", "Song", 2017, pmid=29037017, doi="10.3857/roj.2017.00059") + ".",
    ("Outcomes (preop vs postop):", [
        "5-year locoregional recurrence HR 0.59 (95% CI 0.41-0.84), p=0.004.",
        "Distant recurrence HR 0.95 (0.80-1.13), p=0.55; recurrence-free survival HR 0.89 (0.76-1.04), p=0.14; overall survival HR 0.89 (0.73-1.08), p=0.22.",
        "Sphincter preservation 1.13 (0.92-1.40), p=0.24; conversion from planned APR to LAR in low tumours 1.78 (1.31-2.41), p&lt;0.001.",
        "Pooled pCR in the preoperative arms 10.7%.",
    ]),
    "Toxicity: grade 3 or higher acute toxicity 0.73 (0.63-0.86), p&lt;0.001, favouring preop; grade 3 or higher perioperative/chronic toxicity 0.86 (0.53-1.38), p=0.53.",
    "Conclusion: preoperative chemoradiotherapy improves locoregional control only, not distant control or survival, with less acute toxicity and more sphincter-saving conversion for low tumours.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/5647750")], tags=["Meta-analysis"])

# ============================================================== short-course vs long-course

POLISH1 = E("Polish I (Polish Colorectal Study Group) - long-term results", "preoperative short-course RT (5x5 Gy, surgery within 7 days) vs chemoradiotherapy (50.4 Gy in 28 fractions with bolus 5-FU and leucovorin, surgery 4-6 weeks later), cT3 or cT4 resectable rectal cancer", [
    "Randomised trial, 312 patients.",
    "Bujko K, Nowacki MP, Nasierowska-Guttmejer A, et al. Long-term results of a randomized trial comparing preoperative short-course radiotherapy with preoperative conventionally fractionated chemoradiation for rectal cancer. Br J Surg 2006;93(10):1215-1223. "
    + PL("Long-term results of a randomized trial comparing preoperative short-course radiotherapy with preoperative conventionally fractionated chemoradiation for rectal cancer", "Bujko", 2006, pmid=16983741, doi="10.1002/bjs.5506") + ".",
    ("Outcomes (short-course vs chemoradiotherapy), median follow-up 48 months (range 31-69) in living patients:", [
        "4-year actuarial overall survival 67.2% vs 66.2%, p=0.960.",
        "4-year disease-free survival 58.4% vs 55.6%, p=0.820.",
        "Crude local recurrence 9.0% vs 14.2%, p=0.170.",
    ]),
    "Toxicity: early radiation toxicity 3.2% vs 18.2%, p&lt;0.001; severe late toxicity 10.1% vs 7.1%, p=0.360.",
    "Conclusion (from the abstract figures; the authors' wording not read): no significant difference in survival, local control or late toxicity; more early toxicity with chemoradiotherapy.",
], read=[("authors/PMID", "https://www.scilit.com/publications/9734355368279a07028300e7000080a9")], tags=["Abstract only"])

LITHUANIA = E("Lithuanian randomised trial (Kaunas; NCT00597311)", "short-course RT (5x5 Gy, no chemo) with delayed surgery vs chemoradiotherapy (50 Gy in 25 fractions with 2 cycles of 5-FU/leucovorin); surgery 6-8 weeks after neoadjuvant treatment in both arms; resectable stage II-III rectal cancer", [
    "Randomised controlled trial, 150 randomised 2007-2013, 140 analysed (68 short-course, 72 chemoradiotherapy; 10 excluded for protocol violation). Primary endpoints: downstaging and pCR; secondary: local recurrence and overall survival.",
    "Latkauskas T, Pauzas H, Kairevice L, et al. Preoperative conventional chemoradiotherapy versus short-course radiotherapy with delayed surgery for rectal cancer: results of a randomized controlled trial. BMC Cancer 2016;16:927. "
    + PL("Preoperative conventional chemoradiotherapy versus short-course radiotherapy with delayed surgery for rectal cancer: results of a randomized controlled trial", "Latkauskas", 2016, pmid=27903247, doi="10.1186/s12885-016-2959-9") + ".",
    ("Outcomes (short-course vs chemoradiotherapy), median follow-up 39.7 months (range 4.9-79.7):", [
        "pCR 4.4% (3) vs 11.1% (8), p=0.112; downstaging to stage 0/I 30.9% vs 37.5%, p=0.409.",
        "Radical surgery 83.8% vs 88.9%, p=0.382; sphincter preservation 69.1% vs 72.2%, p=0.687.",
        "Local recurrence 3.1% (2) vs 5.6% (4), not significant; distant metastases 21.9% vs 12.7%, HR 2.2 (95% CI 0.95-5.10), not significant.",
        "3-year overall survival 78% vs 82.4%, p=0.145 (HR for death 1.64, 0.8-3.43).",
        "3-year disease-free survival 59% vs 75.1%, p=0.022; HR for progression 1.93 (1.08-3.43).",
    ]),
    "Toxicity: neoadjuvant toxicity to be reported separately; postoperative complications 35.3% vs 26.8%, p=0.277; reoperations 1.5% vs 5.6%, p=0.235.",
    "Conclusion: 3-year disease-free survival was better with chemoradiotherapy than with short-course RT and delayed surgery, with no difference in overall survival and similar perioperative morbidity.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5131536")])

CHEN = E("Meta-analysis: short-course RT vs other strategies (Chen 2015)", "short-course RT (5x5 Gy) vs surgery alone, vs selective postoperative RT with or without chemo, and vs long-course chemoradiotherapy", [
    "Meta-analysis of 8 randomised trials, 6894 patients: vs surgery alone (Stockholm I, Stockholm II, Swedish Rectal Cancer Trial; 2574 patients); vs selective postoperative treatment (Uppsala, Dutch TME, MRC CR07; 3682 patients); vs chemoradiotherapy (Polish I, TROG 01.04; 638 patients).",
    "Chen C, Sun P, Rong J, et al. Short Course Radiation in the Treatment of Localized Rectal Cancer: A Systematic Review and Meta-Analysis. Sci Rep 2015;5:10953. "
    + PL("Short Course Radiation in the Treatment of Localized Rectal Cancer: A Systematic Review and Meta-Analysis", "Chen", 2015, doi="10.1038/srep10953") + ".",
    ("Outcomes:", [
        "vs surgery alone: local recurrence HR 0.48 (95% CI 0.40-0.58), p&lt;0.00001; overall survival HR 0.90 (0.81-1.00), p=0.05 (I2 77%).",
        "vs selective postoperative treatment: local recurrence HR 0.44 (0.35-0.56), p&lt;0.00001; overall survival HR 0.98 (0.87-1.11), p=0.77.",
        "vs chemoradiotherapy: local recurrence HR 0.86 (0.50-1.48), p=0.58; overall survival HR 0.94 (0.71-1.25), p=0.68.",
    ]),
    "Toxicity: vs chemoradiotherapy, grade 3-4 acute toxicity RR 0.11 (0.05-0.22), 2.5% vs 23.4%, p&lt;0.00001; grade 3-4 late toxicity RR 1.13 (0.67-1.89), p=0.65. vs surgery alone, postoperative 'no toxicity' RR 0.84 (0.78-0.90), p&lt;0.00001, favouring surgery alone.",
    "Conclusion: short-course RT improves local control, comparably to long-course chemoradiotherapy, but does not improve overall survival relative to the other approaches.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4460726")], tags=["Meta-analysis"])

WANG = E("Meta-analysis: short-course RT vs long-course chemoradiotherapy (Wang 2018, with trial sequential analysis)", "preoperative short-course RT vs long-course chemoradiotherapy, locally advanced rectal cancer", [
    "Meta-analysis of 11 studies, 1984 patients: 4 randomised (Bujko 2006, Kairevice 2017, Ngan 2012, Eitta 2010) and 7 non-randomised; trial sequential analysis on 3 randomised trials.",
    "Wang X, Zheng B, Lu X, et al. Preoperative short-course radiotherapy and long-course radiochemotherapy for locally advanced rectal cancer: Meta-analysis with trial sequential analysis of long-term survival data. PLoS One 2018 (volume and pages not seen). "
    + PL("Preoperative short-course radiotherapy and long-course radiochemotherapy for locally advanced rectal cancer: Meta-analysis with trial sequential analysis of long-term survival data", "Wang", 2018, doi="10.1371/journal.pone.0200142") + ".",
    ("Outcomes (short-course vs long-course):", [
        "Overall survival HR 0.92 (95% CI 0.75-1.13), p=0.44 (randomised subgroup HR 0.84, 0.62-1.15).",
        "Disease-free survival HR 0.94 (0.79-1.12), p=0.50 (randomised subgroup HR 1.10, 0.86-1.40).",
        "3-year local recurrence OR 0.73 (0.49-1.08), p=0.11 (randomised subgroup OR 0.80, 0.48-1.33).",
        "Trial sequential analysis for 4-year overall survival crossed the futility boundary (required information size 1571).",
    ]),
    "Toxicity: not pooled.",
    "Conclusion: short-course RT was as effective as long-course chemoradiotherapy for long-term overall survival, disease-free survival and local recurrence.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6042715")], tags=["Meta-analysis", "Includes non-randomised studies"])

# ============================================================== preop RT vs surgery alone

COCHRANE = E("Cochrane review 2018 (Abraha; update of Wong 2007)", "preoperative RT (short-course in all included trials, no chemo) and surgery vs surgery alone, operable rectal cancer", [
    "Cochrane systematic review and meta-analysis of 4 randomised trials, 4663 participants; follow-up 4-12 years.",
    "Abraha I, Aristei C, Palumbo I, et al. Preoperative radiotherapy and curative surgery for the management of localised rectal carcinoma. Cochrane Database Syst Rev 2018, Issue 10, Art. No. CD002102. "
    + PL("Preoperative radiotherapy and curative surgery for the management of localised rectal carcinoma", "Abraha", 2018, doi="10.1002/14651858.CD002102.pub3") + ".",
    ("Outcomes (preop RT and surgery vs surgery alone):", [
        "Overall mortality Peto OR 0.90 (95% CI 0.83-0.98), 454 vs 45 fewer per 1000, moderate-quality evidence; little or no effect in the TME trials (subgroup difference p=0.03).",
        "Cancer-specific mortality Peto OR 0.89 (0.77-1.03), 2 trials, 2145 patients.",
        "Local recurrence Peto OR 0.48 (0.40-0.57), 4 trials (161 vs 83 fewer per 1000), consistent in TME and non-TME trials.",
        "Curative resection RR 1.00 (0.97-1.02); sphincter-sparing surgery RR 0.99 (0.94-1.04).",
    ]),
    "Toxicity: sepsis 13% vs 16%, RR 1.25 (1.04-1.52); surgical complications 25% vs 30%, RR 1.20 (1.01-1.42) (2 trials, 2698 patients, low-quality evidence); sexual dysfunction higher with RT; mixed results for faecal incontinence; return to work delayed at 6-12 months.",
    "Conclusion: moderate-quality evidence that preoperative RT reduces overall mortality (not confirmed in the TME subgroup) and consistently reduces local recurrence; sepsis and postoperative complications may be more frequent. Applicability is limited because all trials used short-course RT without chemotherapy.",
], read=[("Cochrane plain-language/abstract page", "https://www.cochrane.org/evidence/CD002102_preoperative-radiotherapy-and-curative-surgery-management-localised-rectal-carcinoma")],
   tags=["Meta-analysis", "Abstract only"])

# ============================================================== preop RT vs preop chemoRT

EORTC10 = E("EORTC 22921 - 10-year results", "preoperative RT (45 Gy) vs preoperative chemoradiotherapy (5-FU/leucovorin), then adjuvant 5-FU chemotherapy vs surveillance (2x2 design), cT3-T4 resectable rectal cancer", [
    "Long-term (10-year) report of the randomised phase III trial described above; 1011 patients (1993-2003). Primary endpoint: overall survival, intention to treat. This report covers both the preoperative comparison and the adjuvant chemotherapy comparison.",
    "Bosset JF, et al. Fluorouracil-based adjuvant chemotherapy after preoperative chemoradiotherapy in rectal cancer: long-term results of the EORTC 22921 randomised study. Lancet Oncol 2014 (volume and pages not seen). "
    + PL("Fluorouracil-based adjuvant chemotherapy after preoperative chemoradiotherapy in rectal cancer: long-term results of the EORTC 22921 randomised study", "Bosset", 2014, pmid=24440473) + ".",
    ("Outcomes, median follow-up 10.4 years:", [
        "Preoperative RT vs chemoradiotherapy: 10-year overall survival 49.4% vs 50.7%, HR 0.99, not significant; 10-year disease-free survival 44.2% vs 46.4%, not significant.",
        "Adjuvant chemotherapy vs surveillance: 10-year overall survival 51.8% vs 48.4%, HR 0.91, not significant; 10-year disease-free survival 47.0% vs 43.7%, not significant.",
        "10-year cumulative local relapse 22.4% (preop RT, no chemo) vs 11.8% (preop chemoradiotherapy) vs 14.5% (preop RT and adjuvant chemo) vs 11.7% (preop chemoradiotherapy and adjuvant chemo), p=0.0017.",
        "Distant metastases: no difference (p=0.52).",
    ]),
    "Toxicity: no difference in long-term side effects between groups (p=0.22).",
    "Conclusion: adjuvant 5-FU after preoperative RT or chemoradiotherapy did not improve disease-free or overall survival; the authors call for new strategies incorporating neoadjuvant chemotherapy.",
], read=[("PubMed abstract", "https://www.pubmed.gov/24440473/")], tags=["Abstract only"])

# ============================================================== dose escalation

INTERACT = E("INTERACT (Italy)", "chemoradiotherapy with a concomitant RT boost (Xelac) vs oxaliplatin intensification (Xelox), low cT2N0-2 or cT3N0-2 rectal cancer (12 cm or less from the anal verge; cT4 excluded)", [
    "Randomised parallel-group trial, June 2005 - September 2013; 534 analysed (280 Xelac, 254 Xelox). Xelac: 45 Gy in 1.8 Gy fractions to the pelvis with a concomitant boost of 10 Gy (1 Gy twice weekly) to the bulky tumour and capecitabine 1650 mg/m2/day. Xelox: 45 Gy to the pelvis and a 5.4 Gy boost in 1.8 Gy fractions with capecitabine 1300 mg/m2/day and oxaliplatin 130 mg/m2 on days 1, 19 and 38. Surgery 7-9 weeks after chemoradiotherapy. Primary endpoint: TRG 1-2. The arms differ in both RT dose and chemotherapy.",
    "Valentini V, Gambacorta MA, Cellini F, et al. The INTERACT Trial: Long-term results of a randomised trial on preoperative capecitabine-based radiochemotherapy intensified by concomitant boost or oxaliplatin, for cT2 (distal)-cT3 rectal cancer. Radiother Oncol 2019;134:110-118. "
    + PL("The INTERACT Trial: Long-term results of a randomised trial on preoperative capecitabine-based radiochemotherapy intensified by concomitant boost or oxaliplatin, for cT2 (distal)-cT3 rectal cancer", "Valentini", 2019, pmid=31005204) + ".",
    ("Outcomes (Xelac vs Xelox), median follow-up 5.62 years:", [
        "TRG 1-2 61.7% vs 52.3%, p=0.039; pCR (ypT0N0) 24.4% vs 23.8%, not significant.",
        "5-year disease-free survival 74.7% vs 73.8%, p=0.444; 5-year overall survival 80.4% vs 85.5%, p=0.155.",
        "Curative surgery 98.5% overall.",
    ]),
    "Toxicity: more grade 3 or higher haematological (p=0.01) and neurological (p&lt;0.001) toxicity with Xelox.",
    "Conclusion: Xelac gave a higher rate of TRG 1-2 with no difference in clinical outcomes; the authors suggest dose-intensified RT schemes such as Xelac could be a reference treatment for cT3 tumours on grounds of efficacy, lower toxicity and compliance.",
], read=[("BVS/MEDLINE abstract", "https://busqueda.bvsalud.org/portal/resource/es/mdl-31005204")], tags=["Abstract only"])

# ============================================================== interval to surgery

STO3_REG = E("Stockholm III - tumour regression (Pettersson 2015)", "short-course RT (5x5 Gy) with surgery within 1 week vs short-course RT with surgery after 4-8 weeks (long-course arm not analysed)", [
    "Preplanned second interim analysis of the randomised trial described above (NCT00904813); blinded central pathology review of 462 of 545 randomised patients (234 immediate, 228 delayed surgery).",
    "Pettersson D, Lorinc E, Holm T, et al. Tumour regression in the randomized Stockholm III Trial of radiotherapy regimens for rectal cancer. Br J Surg 2015;102(8):972-978. "
    + PL("Tumour regression in the randomized Stockholm III Trial of radiotherapy regimens for rectal cancer", "Pettersson", 2015, pmid=26095256, doi="10.1002/bjs.9811") + ".",
    ("Outcomes (immediate vs delayed surgery):", [
        "pCR (yp0) 1.7% (4) vs 11.8% (27), p=0.001; ypT0 2.1% vs 11.8%, p&lt;0.001.",
        "Dworak grade 4 1.7% vs 10.1%, p&lt;0.001; Dworak grade 3-4 2.6% vs 14.9%.",
        "Lower ypT and ypTNM stage with delayed surgery (p&lt;0.001 and p=0.001); ypN not significantly different (p=0.059).",
        "Circumferential margin involvement (1 mm or less) 6.5% vs 6.0%, p=1.000.",
    ]),
    "Conclusion: short-course RT induces tumour downstaging when surgery is performed after 4-8 weeks.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4744683")], tags=["Figures from a secondary report", "Early results only"])

STO3_FINAL = E("Stockholm III (Sweden; NCT00904813) - final results", "short-course RT (5x5 Gy) with surgery within 1 week vs short-course RT with surgery after 4-8 weeks vs long-course RT (25x2 Gy, no chemo) with surgery after 4-8 weeks, resectable rectal adenocarcinoma", [
    "Final report of the trial described above (interim analysis 2010): multicentre (18 Swedish hospitals) randomised non-blinded phase III non-inferiority trial; 840 randomised October 1998 - January 2013 (385 in the three-arm randomisation, 455 in the two-arm randomisation between the short-course arms). Primary endpoint: time to local recurrence.",
    "Erlandsson J, et al. (Stockholm III). Lancet Oncol 2017 (title, other authors, volume and pages not seen). "
    + PL("Preoperative short-course radiotherapy with or without delay to surgery versus long-course radiotherapy for rectal cancer (Stockholm III)", "Erlandsson", 2017, pmid=28190762) + ".",
    ("Outcomes (short-course immediate vs short-course delay vs long-course delay):", [
        "Local recurrence 8/357 vs 10/355 vs 7/128.",
        "Both comparisons met the non-inferiority criterion (HR 1.44 and HR 2.24; 95% CIs not read).",
    ]),
    "Toxicity: acute RT toxicity in 1 patient (less than 1%) vs 23 (7%) vs 6 (5%). Postoperative complications in the pooled short-course comparison 53% (immediate) vs 41% (delay), OR 0.61, p=0.001.",
    "Conclusion: delaying surgery after short-course RT gives oncological results similar to immediate surgery with fewer postoperative complications.",
], read=[("PubMed abstract (summary by fetch tool)", "https://www.pubmed.gov/28190762/")], tags=["Abstract only"])

STO3_LT = E("Stockholm III - long-term outcomes and quality of life (Erlandsson 2022)", "short-course RT (5x5 Gy) with surgery within 1 week vs short-course RT with surgery after 4-8 weeks vs long-course RT (25x2 Gy) with surgery after 4-8 weeks", [
    "Long-term report of the trial described above (1998-2013): 357 immediate short-course, 355 delayed short-course, 128 delayed long-course; three-arm randomisation 129/128/128. Health-related quality of life by EORTC QLQ-C30 in recurrence-free patients with at least 3 years of follow-up (51/57/61 respondents; response 72%).",
    "Erlandsson J, Fuentes S, Radu C, et al. Radiotherapy regimens for rectal cancer: long-term outcomes and health-related quality of life in the Stockholm III trial. BJS Open 2022 (volume and article number not seen). "
    + PL("Radiotherapy regimens for rectal cancer: long-term outcomes and health-related quality of life in the Stockholm III trial", "Erlandsson", 2022, doi="10.1093/bjsopen/zrab137") + ".",
    ("Outcomes, three-arm randomisation (immediate short-course vs delayed short-course vs delayed long-course), median follow-up 5.7 years (overall survival follow-up median 9.8 years, IQR 7.7-12.6):", [
        "Local recurrence 2.3% (3/129) vs 3.1% (4/128) vs 5.5% (7/128); HR (90% CI) vs immediate short-course 1.18 (0.33-4.15), p=0.830, and 2.23 (0.70-7.14), p=0.236.",
        "Distant metastases 24.0% vs 29.7% vs 29.7%; HR 1.47 (0.90-2.42), p=0.123, and 1.23 (0.76-1.99), p=0.390.",
        "Overall survival HR 0.75 (0.51-1.09), p=0.137, and 0.88 (0.61-1.29), p=0.512; median overall survival 8.1 vs 10.3 vs 10.5 years.",
        "Recurrence-free survival HR 0.90 (0.61-1.21), p=0.589, and 0.99 (0.63-1.30), p=0.956.",
        "Pooled short-course comparison (immediate vs delay): local recurrence 11/357 vs 13/355; distant metastases 88/357 vs 82/355; median overall survival 8.1 vs 10.2 years; no significant differences.",
        "Quality of life: global health status 75 vs 71 vs 71, p=0.494; no significant difference in any scale. Compared with a Swedish reference population, social functioning and diarrhoea were moderately worse and insomnia slightly worse.",
    ]),
    "Toxicity: about 6% in the delayed arms needed in-hospital care for RT toxicity.",
    "Conclusion: delaying surgery 4-8 weeks after 5x5 Gy is oncologically safe, and long-term quality of life is similar across the arms (in a setting where postoperative chemotherapy use was limited).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8765334")])

GRECCAR6 = E("GRECCAR-6 (France; NCT01648894)", "surgery 7 weeks vs 11 weeks after chemoradiotherapy (45-50 Gy with 5-FU or capecitabine), cT3/T4 or node-positive mid or low rectal cancer", [
    "Randomised, multicentre (24 centres), open-label phase III; 265 patients, October 2012 - February 2015. Primary endpoint: ypT0N0. Oncological endpoints were secondary and the trial was not powered for them.",
    "Lefevre JH, et al. Effect of Interval (7 or 11 weeks) Between Neoadjuvant Radiochemotherapy and Surgery on Complete Pathologic Response in Rectal Cancer: A Multicenter, Randomized, Controlled Trial (GRECCAR-6). J Clin Oncol 2016;34(31):3773-3780. "
    + PL("Effect of Interval (7 or 11 weeks) Between Neoadjuvant Radiochemotherapy and Surgery on Complete Pathologic Response in Rectal Cancer: A Multicenter, Randomized, Controlled Trial (GRECCAR-6)", "Lefevre", 2016, pmid=27432930) + ".",
    "3-year report (authors not seen): Does A Longer Waiting Period After Neoadjuvant Radio-chemotherapy Improve the Oncological Prognosis of Rectal Cancer?: Three Years' Follow-up Results of the Greccar-6 Randomized Multicenter Trial. Ann Surg 2019;270(5):747-754. "
    + PL("Does A Longer Waiting Period After Neoadjuvant Radio-chemotherapy Improve the Oncological Prognosis of Rectal Cancer?: Three Years' Follow-up Results of the Greccar-6 Randomized Multicenter Trial", "Lefevre", 2019, pmid=31634178) + ".",
    "5-year report: Collard MK, Mineur L, Nekrouf C, et al. Final Results of the GRECCAR-6 Trial on Waiting Period Following Neoadjuvant Radiochemotherapy for Locally Advanced Rectal Cancer: 5 Years of Follow-up. Dis Colon Rectum 2024 (volume and pages not seen). "
    + PL("Final Results of the GRECCAR-6 Trial on Waiting Period Following Neoadjuvant Radiochemotherapy for Locally Advanced Rectal Cancer: 5 Years of Follow-up", "Collard", 2024, doi="10.1097/DCR.0000000000003477") + ".",
    ("Outcomes (7 vs 11 weeks):", [
        "Primary (2016): ypT0N0 15.0% (20/133) vs 17.4% (23/132), p=0.5983. Surgery not done in 9 patients (3.4%).",
        "3-year report (2019; mean follow-up 32 months, SD 8): whole cohort 3-year overall survival 89%, disease-free survival 68.7%, local recurrence 7.9%, distant recurrence 23.8%; no difference between arms (overall survival p=0.8868, disease-free survival p=0.9409, local recurrence p=0.3944, distant recurrence p=0.7432).",
        "5-year final report (modified intention to treat, 125 vs 128; median follow-up 59.5 months): overall survival 81.6% (95% CI 74.8-89.1) vs 82.6% (75.9-89.9), p=0.827; disease-free survival 70.4% (62.5-79.3) vs 69.5% (61.8-78.3), p=0.856; local recurrence 8.4% (3.0-13.5) vs 10.2% (4.5-15.5), p=0.543; distant recurrence 27.4% vs 25.7%, p=0.777.",
        "Major low anterior resection syndrome at 2 years 37% (18/49) vs 35% (19/54) (52% response rate).",
    ]),
    "Toxicity: morbidity 32% vs 44.5%, p=0.0404, driven by medical complications 19.2% vs 32.8%, p=0.0137; complete mesorectum 90% vs 78.7%, p=0.0156.",
    "Conclusion: waiting 11 weeks did not increase pCR, increased morbidity and made surgery more difficult; there was no effect on long-term oncological or functional outcome.",
], read=[("BVS/MEDLINE abstract 2016", "https://pesquisa.bvsalud.org/pensamentosocial/resource/pt/mdl-27432930"),
         ("BVS abstract 2019", "https://pesquisa.bvsalud.org/bvsintegralidade/resource/pt/mdl-31634178"),
         ("accepted manuscript 2024 (ICM Montpellier)", "https://www.icm.unicancer.fr/sites/default/files/resources/Docs%20%C3%A0%20t%C3%A9l%C3%A9charger/Publication%202024%20GRECCAR-6.pdf")],
   tags=["2016 and 2019 reports: abstract only"])

INTERVAL_MA = E("Meta-analysis 2024: prolonged interval after chemoradiotherapy", "short vs long interval (over 8 weeks) between neoadjuvant chemoradiotherapy and surgery, locally advanced rectal cancer", [
    "Meta-analysis of 4 randomised trials, 867 patients (search to 31 August 2022).",
    "(Authors not seen.) Prolonged interval to surgery following neoadjuvant chemoradiotherapy in locally advanced rectal cancer: A meta-analysis of randomized controlled trials. Surgeon 2024 (online 22 March 2024). "
    + PL("Prolonged interval to surgery following neoadjuvant chemoradiotherapy in locally advanced rectal cancer: A meta-analysis of randomized controlled trials", "", 2024, pmid=38521683, doi="10.1016/j.surge.2024.03.001") + ".",
    ("Outcomes (short vs long interval; odds ratios below 1 mean lower rates with the short interval):", [
        "pCR OR 0.61 (95% CI 0.39-0.95), p=0.03; tumour downstaging OR 0.60 (0.37-0.97), p=0.04.",
        "No significant differences in R0 resection (p=0.87), circumferential margin involvement (p=0.66), sphincter preservation (p=0.26), incomplete TME (p=0.49), lymph node yield (p=0.55), surgical site infection (p=0.33), anastomotic leak (p=0.20), operative duration (p=0.07), mortality (p=0.89) or any surgical complication (p=0.91).",
    ]),
    "Conclusion (paraphrased from the figures; the authors' wording not read): an interval over 8 weeks was associated with higher pCR and downstaging without more surgical morbidity.",
], read=[("PubMed abstract", "https://www.pubmed.gov/38521683/")], tags=["Meta-analysis", "Abstract only"])

# ============================================================== side effects / quality of life

TME_MARIJNEN = E("Dutch TME trial - quality of life and sexual function (Marijnen 2005)", "short-course RT (5x5 Gy) and TME vs TME alone", [
    "Health-related quality-of-life study within the randomised trial described on this page; 990 patients without recurrence in the first 2 years; questionnaires before treatment and at 3, 6, 12, 18 and 24 months.",
    "Marijnen CAM, van de Velde CJH, Putter H, et al. Impact of Short-Term Preoperative Radiotherapy on Health-Related Quality of Life and Sexual Functioning in Primary Rectal Cancer: Report of a Multicenter Randomized Trial. J Clin Oncol 2005;23(9):1847-1858. "
    + PL("Impact of Short-Term Preoperative Radiotherapy on Health-Related Quality of Life and Sexual Functioning in Primary Rectal Cancer: Report of a Multicenter Randomized Trial", "Marijnen", 2005, pmid=15774778, doi="10.1200/JCO.2005.05.256") + ".",
    ("Outcomes (2-year follow-up):", [
        "Daily activities lower with RT at 3 months; slower recovery of defaecation with RT (p=0.006).",
        "Sexual functioning worse with RT in men (p=0.004) and women (p&lt;0.001); ejaculation disorders more frequent with RT (p=0.002); erectile function deteriorated over time (p&lt;0.001).",
        "APR vs LAR: better physical (p=0.004) and psychological (p=0.007) scores but worse voiding (p=0.0007) after APR.",
    ]),
    "Conclusion (from the abstract figures; exact wording not read): short-course RT slows bowel recovery and worsens sexual functioning in both sexes.",
], read=[("Scilit abstract", "https://scilit.com/publications/10d8560cdcd859fcefc2bfd89dbb7468")], tags=["Abstract only", "Figures from a secondary report"])

TME_PEETERS = E("Dutch TME trial - late bowel function (Peeters 2005)", "short-course RT (5x5 Gy) and TME vs TME alone", [
    "Questionnaire study within the randomised trial described on this page; 597 patients analysed; median follow-up 5.1 years.",
    "Peeters KCMJ, van de Velde CJH, Leer JWH, et al. Late side effects of short-course preoperative radiotherapy combined with total mesorectal excision for rectal cancer: increased bowel dysfunction in irradiated patients--a Dutch colorectal cancer group study. J Clin Oncol 2005 (volume and pages not seen). "
    + PL("Late side effects of short-course preoperative radiotherapy combined with total mesorectal excision for rectal cancer: increased bowel dysfunction in irradiated patients--a Dutch colorectal cancer group study", "Peeters", 2005, pmid=16135487) + ".",
    ("Outcomes (RT vs no RT):", [
        "Faecal incontinence 62% vs 38%, p&lt;0.001; pad wearing for incontinence 56% vs 33%, p&lt;0.001.",
        "Anal blood loss 11% vs 3%, p=0.004; mucus loss 27% vs 15%, p=0.005.",
    ]),
    "Conclusion: more long-term bowel dysfunction in irradiated patients than after TME alone.",
], read=[("QxMD abstract", "https://read.qxmd.com/read/16135487/late-side-effects-of-short-course-preoperative-radiotherapy-combined-with-total-mesorectal-excision-for-rectal-cancer-increased-bowel-dysfunction-in-irradiated-patients-a-dutch-colorectal-cancer-group-study")],
   tags=["Abstract only", "Figures from a secondary report"])

CR07_QOL = E("MRC CR07 / NCIC-CTG C016 - quality of life", "preoperative short-course RT (25 Gy in 5 fractions) vs selective postoperative chemoradiotherapy", [
    "Quality-of-life analysis within the randomised trial of 1350 patients described on this page; 2-year follow-up.",
    "Stephens RJ, Thompson LC, Quirke P, et al. Impact of short-course preoperative radiotherapy for rectal cancer on patients' quality of life: data from the Medical Research Council CR07/National Cancer Institute of Canada Clinical Trials Group C016 randomized clinical trial. J Clin Oncol 2010;28(27):4233-4239. "
    + PL("Impact of short-course preoperative radiotherapy for rectal cancer on patients' quality of life: data from the Medical Research Council CR07/National Cancer Institute of Canada Clinical Trials Group C016 randomized clinical trial", "Stephens", 2010, pmid=20585099) + ".",
    ("Outcomes:", [
        "Male sexual dysfunction increased after surgery (p&lt;0.001); a difference between arms (worse with preoperative RT) emerged at 6 months (p=0.004) and persisted at 2 years.",
        "Physical function decreased at 3 months in both arms.",
        "Exploratory: more faecal incontinence with preoperative RT at 2 years (p=0.006).",
    ]),
    "Conclusion (from the abstract figures; the authors' wording not read): short-course RT was associated with worse male sexual function and, in an exploratory analysis, more faecal incontinence.",
], read=[("BVS/MEDLINE abstract", "https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-20585099")], tags=["Abstract only", "Figures from a secondary report"])

TROG_QOL = E("TROG 01.04 - long-term quality of life", "short-course RT (5x5 Gy), early surgery and 6 courses of adjuvant chemotherapy vs long-course chemoradiotherapy (50.4 Gy in 1.8 Gy fractions with continuous infusion 5-FU 225 mg/m2/day), surgery at 4-6 weeks and 4 courses of chemotherapy, T3 rectal cancer", [
    "Secondary quality-of-life analysis of the randomised trial (326 patients) described on this page; 295 eligible; questionnaires at baseline and 1-60 months, 9 scales, area-under-curve analysis over 1-5 years; pointwise significance level 1%. Questionnaire completion 80% at 5 years.",
    "(McLachlan SA, et al.; authors not seen.) Long-term Quality of Life in Patients Treated in TROG 01.04: A Randomized Trial Comparing Short Course and Long Course Preoperative Radiation Therapy for Rectal Cancer. Int J Radiat Oncol Biol Phys 2012 (possibly a congress abstract; volume and pages not seen). "
    + PL("Long-term Quality of Life in Patients Treated in TROG 01.04: A Randomized Trial Comparing Short Course and Long Course Preoperative Radiation Therapy for Rectal Cancer", "McLachlan", 2012) + ".",
    ("Outcomes (short-course vs long-course):", [
        "Area under curve: global health status/quality of life p=0.50; gastrointestinal symptoms nominal p=0.044, adjusted p=0.31.",
        "At 5 years (n=156): global health status p=0.64; gastrointestinal symptoms p=0.040.",
        "Female sexual problems not analysed (n=11).",
    ]),
    "Conclusion (inferred from the p values; the authors' wording not read): no significant difference in long-term quality of life between short-course and long-course treatment.",
], read=[("AMiner abstract", "https://aminer.org/pub/56d903f1dabfae2eeeea1b12/long-term-quality-of-life-in-patients-treated-in-trog-a-randomized")],
   tags=["Abstract only", "Figures from a secondary report"])

TME_WILTINK = E("Dutch TME trial - quality of life to 14 years (Wiltink 2016)", "short-course RT (5x5 Gy) and TME vs TME alone", [
    "Health-related quality-of-life study within the randomised trial (1530 patients) described on this page; assessments at baseline, 3, 6, 12, 18 and 24 months, 5 and 14 years; 606 patients alive at 14 years.",
    "Wiltink LM, Marijnen CAM, Meershoek-Klein Kranenbarg E, et al. A comprehensive longitudinal overview of health-related quality of life and symptoms after treatment for rectal cancer in the TME trial. Acta Oncol 2016;55(4):502-508. "
    + PL("A comprehensive longitudinal overview of health-related quality of life and symptoms after treatment for rectal cancer in the TME trial", "Wiltink", 2016, doi="10.3109/0284186X.2015.1088171") + ".",
    ("Outcomes (RT and TME vs TME alone):", [
        "Pad use for faecal incontinence at 5 years 51.5% vs 30.5%; at 14 years 56.4% vs 37.1% (p values not read).",
    ]),
    "Conclusion: not read in full; by the figures, faecal incontinence persists to 14 years in irradiated patients.",
], read=[("Acta Oncologica abstract page", "https://medicaljournalssweden.se/actaoncologica/article/view/25266")],
   tags=["Abstract only", "Figures from a secondary report"])

# ============================================================== boxes

BOXES = [
    (NEO, "after:Preop_vs_Postop_RT", "Preoperative vs postoperative chemoradiotherapy: further randomised data", "",
     [KOREA, SONG]),
    (NEO, "after:Chemo-RT", "Short-course RT vs long-course chemoradiotherapy: further randomised data and meta-analyses", "",
     [POLISH1, LITHUANIA, CHEN, WANG]),
    (NEO, "after:Preop_RT_vs._surgery_alone", "Preoperative RT vs surgery alone: Cochrane review 2018", "",
     [COCHRANE]),
    (NEO, "after:Preop_RT_vs_Preop_Chemo-RT", "EORTC 22921: 10-year results", "",
     [EORTC10]),
    (NEO, "after:RT_Dose_Escalation", "Dose escalation: concomitant boost vs oxaliplatin", "",
     [INTERACT]),
    (NEO, "after:Interval_between_neoadjuvant_RT_and_surgery", "Interval to surgery: Stockholm III reports, GRECCAR-6 and a 2024 meta-analysis", "",
     [STO3_REG, STO3_FINAL, STO3_LT, GRECCAR6, INTERVAL_MA]),
    (NEO, "after:Side_Effects", "Quality of life and late bowel and sexual function after preoperative RT", "",
     [TME_MARIJNEN, TME_PEETERS, CR07_QOL, TROG_QOL, TME_WILTINK]),
]

NAMES = {
    NEO: [
        "Korean preop vs postop CRT trial (Park 2011)", "Song 2017 meta-analysis (preop vs postop CRT)",
        "Polish I long-term", "Lithuanian SCRT-delay vs CRT trial", "Chen 2015 meta-analysis (SCRT)",
        "Wang 2018 meta-analysis (SCRT vs LCRT)",
        "Cochrane 2018 (preop RT vs surgery alone)",
        "EORTC 22921 10-year",
        "INTERACT",
        "Stockholm III tumour regression (2015)", "Stockholm III final (2017)", "Stockholm III long-term and QoL (2022)",
        "GRECCAR-6 (2016, 3-year, 5-year)", "Interval meta-analysis 2024",
        "Dutch TME QoL and sexual function (2005)", "Dutch TME late bowel function (2005)", "MRC CR07 QoL",
        "TROG 01.04 long-term QoL", "Dutch TME QoL to 14 years (2016)",
    ],
}

UNREADABLE = [
    "Stockholm III primary report (Lancet Oncol 2017): only an abstract summary was read; the 95% CIs for the local-recurrence HRs and the median follow-up were not read.",
    "Stockholm III tumour regression, all three arms (Radiother Oncol 2019): PubMed mirror failed and PubMed showed a browser check.",
    "Korean preop vs postop RCT (Park 2011): abstract gives no DFS/OS/LR figures; full author list and title not seen.",
    "PMC12480224 (search hit on SIB boost, content unknown): fetch rate limit hit twice.",
    "MRC CR07/NCIC C016 long-term (beyond 2009), FFCD 9203 long-term, TROG 01.04 later recurrence-pattern analysis: no report found.",
    "Polish I: the authors' own conclusion sentence was not read (figures only).",
]
