"""Uterus topic A: adjuvant treatment of early-stage / high-risk endometrial cancer, and external-beam technique."""
from neoro_lib import E, G, HTML, a, wiki
from uterus_common import PL, GR, refs, sp

EARLY = "Endometrium/Early_Stage"
LA = "Endometrium/Locally_Advanced_Stage"


def mv(pmid):
    return f"https://europepmc.org/article/MED/{pmid}"


# ============================================================== EBRT / VBT trials and analyses

PORTEC12_MOL = E("PORTEC-1 and PORTEC-2, molecular classes (Netherlands)",
    "pelvic EBRT vs vaginal brachytherapy (VBT) vs no adjuvant treatment, by molecular class", [
    "Combined post hoc analysis of the two randomised trials on this page: 880 molecularly classified tumours (484 from PORTEC-1, 396 from PORTEC-2); 97% FIGO 2009 stage I endometrioid. Median follow-up 11.3 years. "
      "Classes: POLE-mutated 66, mismatch repair deficient (MMRd) 247, p53-abnormal 70, no specific molecular profile (NSMP) 497.",
    "Horeweg N, Nout RA, Jurgenliemk-Schulz IM, et al. Molecular classification predicts response to radiotherapy in the randomized PORTEC-1 and PORTEC-2 trials for early-stage endometrioid endometrial cancer. J Clin Oncol 2023. "
      + PL("Molecular classification predicts response to radiotherapy in the randomized PORTEC-1 and PORTEC-2 trials for early-stage endometrioid endometrial cancer",
           "Horeweg", 2023, pmid=37487144, doi="10.1200/JCO.23.00062") + ".",
    ("5-year locoregional recurrence-free survival (EBRT vs VBT vs no adjuvant treatment):", [
        "POLE-mutated: no locoregional recurrences.",
        "MMRd: 94.2% vs 94.2% vs 90.3% (p=0.74).",
        "p53-abnormal: 96.9% vs 64.3% vs 72.2% (p=0.048).",
        "NSMP: 98.3% vs 96.2% vs 87.7% (p&lt;0.0001).",
    ]),
    "Conclusion: response to RT differed by molecular class. RT could be left out in POLE-mutated tumours, had limited effect in MMRd, "
      "EBRT was better than VBT or no treatment in p53-abnormal tumours, and VBT was as effective as EBRT in NSMP tumours.",
], read=[("PubMed abstract", "https://www.pubmed.gov/37487144/"),
         ("ASCO Post report", "https://ascopost.com/articles/2023/08-august/molecular-classification-and-response-to-radiotherapy-in-early-stage-endometrioid-endometrial-cancer/")])

PORTEC12_LVSI = E("PORTEC-1 and PORTEC-2, lymph-vascular space invasion (Netherlands)",
    "prognostic weight of substantial LVSI and effect of EBRT", [
    "Pooled analysis of 926 patients with endometrioid tumours (81% of the two trials). Any LVSI in 129 (13.9%); substantial LVSI (3-tier scale) in 44 (4.8%).",
    "Bosse T, Peters EE, Creutzberg CL, et al. Substantial lymph-vascular space invasion (LVSI) is a significant risk factor for recurrence in endometrial cancer: a pooled analysis of PORTEC 1 and 2 trials. Eur J Cancer 2015;51(13):1742-1750. "
      + PL("Substantial lymph-vascular space invasion (LVSI) is a significant risk factor for recurrence in endometrial cancer - A pooled analysis of PORTEC 1 and 2 trials",
           "Bosse", 2015, pmid=26049688) + ".",
    ("Substantial LVSI, multivariable analysis:", [
        "Pelvic regional recurrence HR 6.2 (95% CI 2.4-16).",
        "Distant metastasis HR 3.6 (95% CI 1.9-6.8).",
        "Overall survival HR 2.0 (95% CI 1.3-3.1).",
        "EBRT was the only treatment that reduced pelvic regional recurrence (HR 0.3, 95% CI 0.1-0.8).",
    ]),
    "Conclusion: decisions should rest on substantial LVSI, not on any LVSI; the authors suggest considering EBRT and/or chemotherapy for stage I disease with substantial LVSI.",
], read=[("Maastricht University abstract", "https://cris.maastrichtuniversity.nl/en/publications/substantial-lymph-vascular-space-invasion-lvsi-is-a-significant-r/")])

SECOND = E("PORTEC-1, PORTEC-2 and TME trials, second cancers (Netherlands)",
    "second cancer risk after EBRT, VBT or no RT", [
    "Pooled analysis of 2,554 patients randomised in the TME rectal trial (n 1,530), PORTEC-1 (n 714) and PORTEC-2 (n 427). Median follow-up 13.0 years (range 1.8-21.2).",
    "Wiltink LM, Nout RA, Fiocco M, et al. No increased risk of second cancer after radiotherapy in patients treated for rectal or endometrial cancer in the randomized TME, PORTEC-1, and PORTEC-2 trials. J Clin Oncol 2015;33(15):1640-1646. "
      + PL("No increased risk of second cancer after radiotherapy in patients treated for rectal or endometrial cancer in the randomized TME, PORTEC-1, and PORTEC-2 trials",
           "Wiltink", 2015, pmid=25534376, doi="10.1200/JCO.2014.58.6693") + ".",
    ("Second cancer rates:", [
        "10 years: no RT 15.8%, EBRT 15.4%, VBT 14.9%.",
        "15 years: no RT 26.5%, EBRT 25.6%.",
        "Compared with the general population, all survivors had a higher risk (standardised incidence ratio 2.98, 95% CI 2.82-3.14).",
    ]),
    "Conclusion: no higher second cancer risk after RT than after surgery alone. Compare the Norwegian trial on this page (Onsrud 2013), where 20-year follow-up did show more second cancers after EBRT in women under 60.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/25534376/")])

SORBE2012 = E("Swedish medium-risk trial (Sorbe; five Swedish centres)",
    "VBT vs VBT + pelvic EBRT, medium-risk stage I endometrioid carcinoma", [
    "Randomised; 562 women recruited 1997-2008, 527 evaluable (VBT + EBRT 264, VBT 263). Medium risk: stage I endometrioid with at least one of grade 3, deep myometrial invasion or DNA aneuploidy. Nodes sampled if enlarged, no routine lymphadenectomy. "
      "EBRT 46 Gy, five fractions a week; VBT total EQD2 19.5-23.5 Gy at 5 mm. Median follow-up 62 months. Primary endpoints: locoregional recurrence and OS.",
    "Sorbe B, Horvath G, Andersson H, et al. External pelvic and vaginal irradiation versus vaginal irradiation alone as postoperative therapy in medium-risk endometrial carcinoma: a prospective randomized study. Int J Radiat Oncol Biol Phys 2012;82(3). "
      + PL("External pelvic and vaginal irradiation versus vaginal irradiation alone as postoperative therapy in medium-risk endometrial carcinoma--a prospective randomized study",
           "Sorbe", 2012, pmid=21676554) + ".",
    ("Outcomes (VBT + EBRT vs VBT), 5 years:", [
        "Locoregional relapse 1.5% vs 5% (p=0.013).",
        "OS 89% vs 90% (p=0.548).",
        "Endometrial cancer death 3.8% vs 6.8% (p=0.118).",
    ]),
    "Toxicity: late grade 3 below 2%; more late intestinal, bladder and vaginal toxicity after combined RT.",
    "Quality-of-life report (Sorbe BG, et al. Int J Gynecol Cancer 2012;22(7):1281): global health and physical, role and social functioning fell during and after EBRT and returned to normal within months; 6 of 11 symptom items favoured VBT alone.",
    "Conclusion: EBRT added to VBT improved locoregional control but not survival, at the cost of more late toxicity. The authors reserve combined RT for women with two or more risk factors and suggest VBT alone for purely medium-risk disease.",
], read=[("OSTI abstract", "https://www.osti.gov/biblio/22056131"),
         ("Cochrane review table (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4164955/table/CD003916-tblf-0010"),
         ("IJGC quality-of-life report", "https://ijgc.bmj.com/content/22/7/1281")])

SORBE2009 = E("Sorbe low-risk trial (six European centres)",
    "surgery + VBT vs surgery alone, stage IA-IB grade 1-2 endometrioid carcinoma", [
    "Randomised; 645 evaluable (VBT 319, observation 326). VBT at 5 mm depth, 3-6 fractions of 3.0-8.0 Gy, HDR in five centres and LDR in one.",
    "Sorbe B, Nordstrom B, Maenpaa J, et al. Intravaginal brachytherapy in FIGO stage I low-risk endometrial cancer: a controlled randomized study. Int J Gynecol Cancer 2009;19(5):873-878. "
      + PL("Intravaginal brachytherapy in FIGO stage I low-risk endometrial cancer: a controlled randomized study", "Sorbe", 2009, pmid=19574776, doi="10.1111/IGC.0b013e3181a6c9df") + ".",
    ("Outcomes (VBT vs observation):", [
        "Vaginal recurrence 1.2% vs 3.1% (p=0.114).",
        "26 recurrences in all (4.0%); locoregional 2.6% and distant 1.4% in the whole series.",
        "Overall recurrence rate and survival similar in the two groups.",
    ]),
    "Toxicity: mild (grade 1-2); dysuria, frequency or incontinence 2.8% vs 0.6%.",
    "Conclusion: in low-risk disease VBT had a limited effect even on locoregional recurrence.",
], read=[("IJGC full text", "https://ijgc.bmj.com/content/ijgc/19/5/873-878.full.pdf")])

PORTEC4A = E("PORTEC-4a (Europe, eight countries; NCT03469674)",
    "adjuvant treatment chosen by a molecular-integrated risk profile vs standard VBT, high-intermediate risk endometrial cancer", [
    "Randomised (2:1) open-label phase III, non-inferiority; 569 enrolled June 2016 to December 2021, 564 evaluable (molecular profile 367, standard 197). Median age 69. "
      "Profile arm: favourable, no adjuvant treatment; intermediate, VBT 21 Gy in 3 fractions; unfavourable, pelvic EBRT 45.0-48.6 Gy in 1.8-2.0 Gy fractions. Standard arm: VBT for all. "
      "Primary endpoint: 5-year vaginal recurrence, non-inferiority margin 7%.",
    "van den Heerik ASVM, Horeweg N, Haverkort MAD, et al. Molecular profile-based adjuvant treatment for women with high-intermediate risk endometrial cancer (PORTEC-4a): results of a randomised, open-label, phase 3, multicentre, non-inferiority trial. Lancet Oncol 2026;27(1):23-35. "
      + PL("Molecular profile-based adjuvant treatment for women with high-intermediate risk endometrial cancer (PORTEC-4a): results of a randomised, open-label, phase 3, multicentre, non-inferiority trial",
           "van den Heerik", 2026, doi="10.1016/S1470-2045(25)00612-6") + ".",
    "Allocation in the profile arm: favourable 46%, intermediate 40%, unfavourable 14%.",
    ("Outcomes (profile arm vs standard VBT), median follow-up 58.1 months:", [
        "5-year vaginal recurrence 4.5% (95% CI 2.2-6.8) vs 1.6% (0.0-3.3); HR 2.71 (95% CI 0.79-9.34). Upper bound of the one-sided CI for the difference 5.3%, below the 7% margin: non-inferior (p=0.005).",
        "Favourable profile, observation vs VBT: 5-year vaginal recurrence 4.1% (0.8-7.4) vs 0.9% (0.0-2.8); HR 3.97 (95% CI 0.48-32.95).",
        "Unfavourable profile, EBRT vs VBT: recurrence 8.4% vs 30.5% (figure from the ESTRO 2025 press release).",
        "Recurrence at any site 9.8% (36/367) vs 6.6% (13/197), p=0.20 (cost analysis).",
    ]),
    "Toxicity: grade 3 or higher genitourinary toxicity 1% vs 2%; no treatment-related deaths.",
    "Cost-utility analysis (van den Heerik, et al. Radiother Oncol 2026;217:111406, "
      + PL("Cost-utility-analysis of molecular-integrated-profile for women with (high) intermediate risk endometrial cancer: PORTEC-4a, an international, randomised, phase 3 trial",
           "van den Heerik", 2026, doi="10.1016/j.radonc.2026.111406")
      + "): 3-year QALYs 2.34 vs 2.31; costs 11,898 vs 13,047 euros (p=0.11); 89% probability of being cost-effective at 20,000 euros per QALY.",
    "Conclusion: treatment by molecular-integrated profile was safe and effective, and spared 46% of patients adjuvant treatment.",
], read=[("Leiden University abstract", "https://scholarlypublications.universiteitleiden.nl/handle/1887/4297867"),
         ("EM-consulte abstract", "https://www.em-consulte.com/article/1783930/molecular-profile-based-adjuvant-treatment-for-wom"),
         ("ASCO Post report", "https://ascopost.com/articles/2026/01-january/molecular-profile-based-adjuvant-treatment-in-high-intermediate-risk-endometrial-cancer/"),
         ("ESTRO 2025 press release", "https://www.eurekalert.org/news-releases/1081953"),
         ("cost analysis, full text", "https://pure.eur.nl/ws/files/226850803/1-s2.0-S0167814026000447-main.pdf")])

KONG = E("Cochrane review of adjuvant RT, 2012 update (Kong)",
    "pelvic EBRT vs no EBRT (or VBT alone), and VBT vs nothing, stage I", [
    "Eight randomised trials. EBRT vs no EBRT or VBT alone: seven trials, 3,628 women. VBT vs no treatment: one trial, 645 women (Sorbe 2009). Update of the 2007 Cochrane review on this page.",
    "Kong A, Johnson N, Kitchener HC, Lawrie TA. Adjuvant radiotherapy for stage I endometrial cancer: an updated Cochrane systematic review and meta-analysis. J Natl Cancer Inst 2012;104(21):1625-1634. "
      + PL("Adjuvant radiotherapy for stage I endometrial cancer: an updated Cochrane systematic review and meta-analysis", "Kong", 2012, doi="10.1093/jnci/djs374")
      + ". Cochrane version: " + a("https://doi.org/10.1002/14651858.CD003916.pub4", "CD003916.pub4") + ".",
    ("EBRT vs no EBRT or VBT alone:", [
        "Locoregional recurrence HR 0.36 (95% CI 0.25-0.52; p&lt;0.001).",
        "OS HR 0.99 (95% CI 0.82-1.20); endometrial cancer-specific survival HR 0.96 (0.72-1.28); distant recurrence RR 1.04 (0.80-1.35).",
        "Low risk (stage IA-IB, grade 1-2): more endometrial cancer deaths with EBRT, RR 2.64 (1.05-6.66), two trials, 517 women, low-quality evidence.",
        "Intermediate risk OS HR 1.05 (0.85-1.31); high risk OS HR 0.91 (0.60-1.39), few data.",
        "Severe acute toxicity RR 4.68 (1.35-16.16); severe late toxicity RR 2.58 (1.61-4.11).",
    ]),
    "VBT vs no treatment, low risk: OS RR 1.09 (0.56-2.11); locoregional recurrence RR 0.39 (0.14-1.09).",
    "Conclusion: EBRT lowers locoregional recurrence but does not improve survival and causes morbidity. The 10% survival gain in high-risk disease given in the 2007 version is not confirmed, although a small benefit cannot be excluded. No later Cochrane update was found.",
], read=[("PMC full text (Cochrane)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4164955"),
         ("JNCI full text", "https://academic.oup.com/jnci/article/104/21/1625/952113")], tags=["Meta-analysis"])

SIBARANI = E("Sibarani 2025 meta-analysis", "EBRT + VBT vs VBT alone, intermediate to high-risk disease", [
    "8 studies, 2,672 patients (EBRT + VBT 1,347; VBT 1,325); searches to February 2025. Randomised and non-randomised studies were not separated in the abstract read.",
    "Sibarani CNR, Salima S, Adrianto N. Comparative efficacy and safety of vaginal brachytherapy versus combined pelvic external beam radiotherapy and vaginal brachytherapy in managing intermediate to high-risk endometrial cancer: a systematic review and meta-analysis. J Egypt Natl Canc Inst 2025. "
      + PL("Comparative efficacy and safety of vaginal brachytherapy versus combined pelvic external beam radiotherapy and vaginal brachytherapy in managing intermediate to high-risk endometrial cancer: a systematic review and meta-analysis",
           "Sibarani", 2025, doi="10.1186/s43046-025-00302-1") + ".",
    ("Outcomes (EBRT + VBT vs VBT):", [
        "Pelvic recurrence OR 0.14 (p=0.001); vaginal recurrence OR 0.25 (p=0.14).",
        "Distant metastasis OR 0.78 (p=0.45); OS HR 0.82 (p=0.29; heterogeneity I2 72%).",
    ]),
    "Conclusion: adding EBRT improved pelvic control, not survival, and increased gastrointestinal, genitourinary and haematological toxicity.",
], read=[("Abstract (OCRA Research Exchange)", "https://researchexchange.ocrahope.org/papers/s43046-025-00302-1")], tags=["Meta-analysis"])

# ============================================================== chemoradiotherapy vs RT

PORTEC3 = E("PORTEC-3 (international, six trial groups in seven countries; NCT00411138)",
    "pelvic RT + concurrent and adjuvant chemotherapy (CRT) vs pelvic RT alone, high-risk endometrial cancer", [
    "Randomised phase III; 686 enrolled November 2006 to December 2013, 660 evaluable (330 per arm). High risk (FIGO 2009): stage I grade 3 with deep invasion and/or LVSI, stage II-III endometrioid, stage I-III serous or clear cell. "
      "RT 48.6 Gy in 27 fractions of 1.8 Gy to the pelvis, with VBT boost in 46-48%. CRT: cisplatin 50 mg/m2 in weeks 1 and 4 of RT, then carboplatin AUC 5 + paclitaxel 175 mg/m2 every 3 weeks x4. Co-primary endpoints OS and failure-free survival (FFS).",
    ("<b>First report, 2018</b> (median follow-up 60.2 months). de Boer SM, Powell ME, Mileshkin L, et al. Lancet Oncol 2018;19(3):295-309. "
      + PL("Adjuvant chemoradiotherapy versus radiotherapy alone for women with high-risk endometrial cancer (PORTEC-3): final results of an international, open-label, multicentre, randomised, phase 3 trial",
           "de Boer", 2018, pmid=29449189, doi="10.1016/S1470-2045(18)30079-2") + ":", [
        "5-year OS 81.8% (CRT) vs 76.7%; adjusted HR 0.76 (95% CI 0.54-1.06), p=0.11.",
        "5-year FFS 75.5% vs 68.6%; HR 0.71 (0.53-0.95), p=0.022. Stage III: FFS 69.3% vs 58.0%, HR 0.66 (0.45-0.97).",
        "Pelvic recurrence at any time 4.9% vs 9.2% (p=0.026); isolated vaginal recurrence in 1 patient per arm.",
        "Grade 3 or higher adverse events during treatment 60% vs 12% (p&lt;0.0001); grade 2 or higher neuropathy at 3 years 8% vs 1%.",
    ]),
    ("<b>Updated post hoc survival analysis, 2019</b> (median 72.6 months). de Boer SM, Powell ME, Mileshkin L, et al. Lancet Oncol 2019;20(9):1273-1285. "
      + PL("Adjuvant chemoradiotherapy versus radiotherapy alone in women with high-risk endometrial cancer (PORTEC-3): patterns of recurrence and post-hoc survival analysis of a randomised phase 3 trial",
           "de Boer", 2019, pmid=31345626, doi="10.1016/S1470-2045(19)30395-X") + ":", [
        "5-year OS 81.4% vs 76.1%; adjusted HR 0.70 (0.51-0.97), p=0.034. 5-year FFS 76.5% vs 69.1%; HR 0.70 (0.52-0.94), p=0.016.",
        "Stage III OS 78.5% vs 68.5%, HR 0.63 (0.41-0.99); serous OS 71.4% vs 52.8%, HR 0.48 (0.24-0.96); no significant benefit in stage I-II.",
        "Most first recurrences were distant: 21.4% vs 29.1% at 5 years, HR 0.74 (0.55-0.99). Pelvic first recurrence 0.9% in each arm.",
    ]),
    ("<b>10-year results, 2025</b> (median 10.1 years). Post CCB, de Boer SM, Powell ME, et al. Lancet Oncol 2025;26(10):1370-1381. "
      + PL("Adjuvant chemoradiotherapy versus radiotherapy alone in women with high-risk endometrial cancer (PORTEC-3): 10-year clinical outcomes and post-hoc analysis by molecular classification from a randomised phase 3 trial",
           "Post", 2025, pmid=40921169, doi="10.1016/S1470-2045(25)00379-1") + ":", [
        "10-year OS 74.4% vs 67.3%; adjusted HR 0.73 (0.54-0.97), p=0.032.",
        "10-year recurrence-free survival (RFS) 72.8% vs 67.4%; adjusted HR 0.74 (0.56-0.98), p=0.034.",
        "Stage III: OS 69.5% vs 56.1%, HR 0.66 (0.45-0.97). Serous, stage I-III: OS 57.1% vs 41.8%, HR 0.55 (0.31-0.98).",
        "Pelvic recurrence at any time HR 0.61 (0.36-1.02); distant recurrence at any time HR 0.81 (0.61-1.08).",
    ]),
    "Conclusion (10-year report): adding chemotherapy to pelvic RT improved OS and RFS in high-risk disease, with the clearest benefit in p53-abnormal tumours.",
], read=[("PMC full text 2018", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5840256/"),
         ("PMC full text 2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6722042"),
         ("PMC full text 2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12479390/"),
         ("ASCO Post report", "https://ascopost.com/articles/2025/09-september/adjuvant-chemoradiotherapy-vs-radiotherapy-for-high-risk-endometrial-cancer-10-year-portec-3-outcomes/")])

PORTEC3_MOL = E("PORTEC-3, results by molecular class",
    "CRT vs RT alone in p53-abnormal, POLE-mutated, MMRd and NSMP tumours", [
    "2020: 410 tumours classified (p53-abnormal 22.7%, POLE-mutated 12.4%, MMRd 33.4%, NSMP 31.5%). Leon-Castillo A, de Boer SM, Powell ME, et al. Molecular classification of the PORTEC-3 trial for high-risk endometrial cancer: impact on prognosis and benefit from adjuvant therapy. J Clin Oncol 2020;38(29):3388-3397. "
      + PL("Molecular classification of the PORTEC-3 trial for high-risk endometrial cancer: impact on prognosis and benefit from adjuvant therapy", "Leon-Castillo", 2020, pmid=32749941, doi="10.1200/JCO.20.00549")
      + ". 5-year RFS by class: 48%, 98%, 72% and 74%. The later analysis below used the 10-year data (411 patients).",
    ("10-year results (CRT vs RT; Post 2025, reference above):", [
        "p53-abnormal: OS 52.7% vs 36.6%, HR 0.52 (95% CI 0.30-0.91), p=0.021; RFS 52.6% vs 37.0%, HR 0.42 (0.24-0.74), p=0.0027.",
        "POLE-mutated: OS and RFS 100% vs 96.4% (p=0.40).",
        "MMRd: OS 68.7% vs 74.4%, HR 1.34 (0.71-2.55); RFS 72.9% vs 76.4%, HR 1.13 (0.59-2.15).",
        "NSMP: OS 81.2% vs 74.1%, HR 0.60 (0.27-1.32); RFS 72.8% vs 61.7%, HR 0.61 (0.33-1.15). In ER-positive NSMP, OS was 81.8% vs 82.3%; ER-negative NSMP had only 13 patients.",
    ]),
    "Caution: post hoc, not powered by class; the test for interaction between class and treatment in 2020 was not significant (RFS p=0.072).",
    "Conclusion: the authors advise CRT for stage I-III p53-abnormal cancers, see little benefit of chemotherapy in MMRd and ER-positive NSMP, and suggest de-escalation for POLE-mutated tumours, preferably within a study.",
], read=[("PMC full text 2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7527156"),
         ("PMC full text 2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12479390/")])

PORTEC3_LA = E("PORTEC-3, stage III results",
    "pelvic RT + concurrent and adjuvant chemotherapy vs pelvic RT alone", [
    "Randomised phase III, 660 evaluable patients, of whom 295 had stage III disease. Full entry, treatment details and molecular results: "
      + wiki("Endometrium/Early_Stage", "Early Stage page") + ".",
    "Post CCB, de Boer SM, Powell ME, et al. Lancet Oncol 2025;26(10):1370-1381. "
      + PL("Adjuvant chemoradiotherapy versus radiotherapy alone in women with high-risk endometrial cancer (PORTEC-3): 10-year clinical outcomes and post-hoc analysis by molecular classification from a randomised phase 3 trial",
           "Post", 2025, pmid=40921169, doi="10.1016/S1470-2045(25)00379-1") + ".",
    ("Stage III, chemoradiotherapy vs RT alone:", [
        "10-year OS 69.5% vs 56.1%; HR 0.66 (95% CI 0.45-0.97), p=0.033.",
        "10-year RFS 67.0% vs 55.5%; HR 0.65 (0.45-0.93), p=0.020.",
        "Earlier report (2019), 5 years: OS 78.5% vs 68.5%, HR 0.63 (0.41-0.99); FFS 70.9% vs 58.4%, HR 0.61 (0.42-0.89).",
    ]),
    "Caution: stage was a subgroup and the analysis was not powered for it.",
], read=[("PMC full text 2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12479390/"),
         ("PMC full text 2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6722042")])

# ============================================================== EBRT vs VBT + chemotherapy

GOG249 = E("GOG-249, full results (USA; NCT00807768)",
    "pelvic EBRT vs VBT + paclitaxel/carboplatin, high-intermediate and high-risk stage I-II", [
    "Update of the trial on this page (listed there as \"to be continued\"). Randomised phase III; 601 patients (EBRT 301, VBT + chemotherapy 300), accrual 2009-2013. "
      "EBRT 45-50.4 Gy in 1.8 Gy fractions (median delivered 45 Gy; 32% also had VBT). VBT + chemotherapy: HDR 6-7 Gy x3 at 0.5 cm, 10-10.5 Gy x3 at the surface or 6 Gy x5 (or LDR), then paclitaxel 175 mg/m2 + carboplatin AUC 6 every 3 weeks x3. Median follow-up 53 months.",
    "Randall ME, Filiaci V, McMeekin DS, et al. Phase III trial: adjuvant pelvic radiation therapy versus vaginal brachytherapy plus paclitaxel/carboplatin in high-intermediate and high-risk early stage endometrial cancer. J Clin Oncol 2019;37(21):1810-1818. "
      + PL("Phase III trial: adjuvant pelvic radiation therapy versus vaginal brachytherapy plus paclitaxel/carboplatin in high-intermediate and high-risk early stage endometrial cancer", "Randall", 2019, pmid=30995174, doi="10.1200/JCO.18.01575") + ".",
    ("Outcomes (EBRT vs VBT + chemotherapy), 5 years:", [
        "RFS 76% vs 76%; HR 0.92 (90% CI 0.69-1.23), p=0.31.",
        "OS 87% vs 85%; HR 1.04 (90% CI 0.71-1.52), p=0.57.",
        "Pelvic or para-aortic nodal recurrence 4% vs 9%; HR 0.47 (95% CI 0.24-0.94).",
        "Vaginal recurrence about 2.5% (HR 1.0) and distant recurrence about 18% (HR 1.0), similar in the two arms.",
        "No significant difference in treatment effect by stage, age or histology.",
    ]),
    "Toxicity: acute grade 2 or higher events 44% vs 94%; late toxicity similar overall, but grade 2 or higher sensory neuropathy at 24 months under 1% vs 10%.",
    "Conclusion: superiority of VBT + chemotherapy was not shown. Pelvic RT remains an appropriate adjuvant treatment for high-risk early-stage disease of all histologies.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6804858")])

GOG249_MOL = E("GOG-249, results by molecular class", "p53-abnormal vs dMMR vs p53 wild-type; EBRT vs VBT + chemotherapy within each class", [
    "Ancillary analysis of 315 of the 601 patients: p53-abnormal 23.5%, mismatch repair deficient (dMMR) 32.1%, p53 wild-type 44.4%. POLE status is not mentioned in the abstract.",
    "Kuroki LM, Enserro DM, Lankes HA, et al. Molecular classification and association with survival outcomes in high-intermediate and high-risk early-stage endometrial cancers: ancillary analysis of GOG-0249. Gynecol Oncol 2026;210:63-71. "
      + PL("Molecular classification and association with survival outcomes in high-intermediate and high-risk early-stage endometrial cancers: Ancillary analysis of GOG-0249", "Kuroki", 2026, doi="10.1016/j.ygyno.2026.05.013") + ".",
    ("5-year outcomes, both arms together:", [
        "RFS: p53-abnormal 58.7% (HR 4.0, 95% CI 2.1-7.5), dMMR 74.4% (HR 1.8, 0.9-3.3), p53 wild-type 83.4% (reference).",
        "OS: p53-abnormal 70.7% (HR 9.4, 3.8-23.6), dMMR 84.3% (HR 3.0, 1.2-7.8), p53 wild-type 95.3%.",
        "Within molecular classes, RFS (p=0.7) and OS (p=0.8) did not differ between EBRT and VBT + chemotherapy.",
    ]),
    "Conclusion: molecular class was strongly prognostic, but it did not pick out patients who did better with one of the two treatments.",
], read=[("Duke University abstract", "https://scholars.duke.edu/publication/1824068")])

# ============================================================== chemotherapy regimens, immunotherapy

JGOG2043 = E("JGOG 2043 (Japan)", "doxorubicin-cisplatin vs docetaxel-cisplatin vs paclitaxel-carboplatin, adjuvant", [
    "Randomised phase III; 788 eligible patients (AP 263, DP 263, TC 262). Stage I-II with invasion of more than half the myometrium and grade 2-3 or poor-prognosis histology, or stage III-IV confined to the abdomen with residual tumour of 2 cm or less. "
      "Six cycles every 3 weeks: AP doxorubicin 60 + cisplatin 50 mg/m2; DP docetaxel 70 + cisplatin 60 mg/m2; TC paclitaxel 180 mg/m2 + carboplatin AUC 6. The paper does not describe adjuvant RT. Median follow-up 7 years.",
    "Nomura H, Aoki D, Michimae H, et al. Effect of taxane plus platinum regimens vs doxorubicin plus cisplatin as adjuvant chemotherapy for endometrial cancer at a high risk of progression: a randomized clinical trial. JAMA Oncol 2019;5(6):833-840. "
      + PL("Effect of taxane plus platinum regimens vs doxorubicin plus cisplatin as adjuvant chemotherapy for endometrial cancer at a high risk of progression: a randomized clinical trial", "Nomura", 2019, pmid=30896757, doi="10.1001/jamaoncol.2019.0001") + ".",
    ("Outcomes (AP vs DP vs TC), 5 years:", [
        "PFS 73.3% vs 79.0% vs 73.9% (p=0.12).",
        "OS 82.7% vs 88.1% vs 86.1% (p=0.67).",
        "Did not complete six cycles: 20% vs 17% vs 24%.",
    ]),
    "Toxicity: one treatment-related death (AP arm). More thrombocytopenia, myalgia and neurotoxicity with TC; more gastrointestinal symptoms with the cisplatin regimens.",
    "Conclusion: no survival difference between the three regimens; the taxane-platinum regimens are a reasonable alternative.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6567838")])

KNB21 = E("KEYNOTE-B21 / ENGOT-en11 / GOG-3053 (international; NCT04634877)",
    "pembrolizumab vs placebo, added to adjuvant carboplatin-paclitaxel with or without RT, high-risk endometrial cancer", [
    "Randomised double-blind phase III; 1,095 patients (pembrolizumab 545, placebo 550) with no macroscopic disease after surgery. Pembrolizumab 200 mg every 3 weeks x6 with chemotherapy, then 400 mg every 6 weeks x6. "
      "RT at the investigator's choice (EBRT with or without cisplatin, VBT, or none); about 56% had EBRT. Median follow-up about 24 months (interim analysis). Primary endpoints include DFS.",
    "Van Gorp T, Cibula D, Lv W, et al. ENGOT-en11/GOG-3053/KEYNOTE-B21: a randomised, double-blind, phase III study of pembrolizumab or placebo plus adjuvant chemotherapy with or without radiotherapy in patients with newly diagnosed, high-risk endometrial cancer. Ann Oncol 2024. "
      + PL("ENGOT-en11/GOG-3053/KEYNOTE-B21: a randomised, double-blind, phase III study of pembrolizumab or placebo plus adjuvant chemotherapy with or without radiotherapy in patients with newly diagnosed, high-risk endometrial cancer",
           "Van Gorp", 2024, pmid=39284383, doi="10.1016/j.annonc.2024.08.2242") + ".",
    ("Outcomes (pembrolizumab vs placebo):", [
        "All patients: 2-year DFS 75% vs 76%; HR 1.02 (95% CI 0.79-1.32), p=0.570.",
        "dMMR (n 281, prespecified subgroup): 2-year DFS 92.4% vs 80.2%; HR 0.31 (0.14-0.69). By blinded central review HR 0.60 (0.31-1.16).",
        "Mismatch repair proficient (n 814): HR 1.20 (0.91-1.57).",
        "OS immature: 10% of patients had died.",
        "<b>ESMO 2026 update, dMMR</b> (Backes F, et al., abstract LBA36, congress report): DFS HR 0.34 (0.17-0.65), below the prespecified boundary of 0.416; disease-specific-free survival (DSFS) HR 0.25 (0.11-0.54). Still no DFS gain in the whole population. Baseline circulating tumour DNA was positive in about 20% and had little predictive value.",
    ]),
    "dMMR report: Slomovitz BM, Cibula D, Lv W, et al. J Clin Oncol 2025;43(3):251-259. "
      + PL("Pembrolizumab or placebo plus adjuvant chemotherapy with or without radiotherapy for newly diagnosed, high-risk endometrial cancer: results in mismatch repair-deficient tumors", "Slomovitz", 2025, pmid=39411812, doi="10.1200/JCO-24-01887")
      + ". The benefit was seen with and without planned EBRT; median EBRT dose 45 Gy in 25 fractions.",
    "Toxicity: grade 3 or higher adverse events 71% vs 63%.",
    "RT and mismatch repair proficient tumours (ASTRO 2025, exploratory): pembrolizumab did not improve DSFS with or without RT, across EBRT, VBT and combined RT.",
    "Conclusion: no DFS gain in unselected patients. The gain was confined to dMMR tumours, in a subgroup without formal testing in 2024 and again at the later analysis reported in 2026 (congress report only).",
], read=[("ESMO report", "https://esmo.org/oncology-news/adjuvant-pembrolizumab-plus-chemotherapy-improves-dfs-in-patients-with-newly-diagnosed-high-risk-dmmr-endometrial-cancer-but-not-in-all-comer-population"),
         ("dMMR paper, full text (Turku University)", "https://www.utupub.fi/bitstreams/bcb81fdb-bbc2-4984-8c53-f6221e85d07c/download"),
         ("ASTRO 2025 report on RT use", "https://www.astro.org/meetings-and-education/micro-sites/2025/annual-meeting/daily-news/thursday/article-abstract-343"),
         ("ESMO 2026 abstract LBA36 summary (Trialsgram)", "https://trialsgram.com/trial/esmo-2026-lba36"),
         ("ESMO 2026 report (OncoDaily)", "https://oncodaily.com/oncolibrary/keynote-b21")],
   tags=["Early results only"])

GY020 = E("NRG-GY020 (USA; NCT04214067)", "RT + 1 year of pembrolizumab vs RT alone, stage I-II dMMR high-intermediate risk endometrioid cancer", [
    "Randomised (2:1) open-label phase III; 168 patients (RT + pembrolizumab 112, RT alone 56), February 2020 to August 2022, 75 sites. GOG-249 risk criteria; stage IB 63%, stage II 17%. "
      "VBT was the default (70% had VBT alone); pelvic EBRT was allowed only for stage II or stage IB grade 3. Primary endpoint: 3-year RFS, counting loss of follow-up as failure.",
    "Backes FJ, et al. ESMO Congress 2026 (Madrid, October 2026), abstract 1239O. No full paper was found.",
    ("Outcomes (RT + pembrolizumab vs RT alone); the congress reports read give different figures for the primary endpoint:", [
        "3-year RFS 77% vs 73%, p=0.31 (OncLive); 70% vs 73%, p=0.68 (OncoDaily and touchONCOLOGY). Not significant in any report.",
        "Recurrence 12/112 (11%) vs 10/56 (18%) in both reports.",
        "Time-to-event RFS: 88% vs 81%; HR 0.63 (95% CI 0.30-1.34) with median follow-up 53.8 months (OncLive), HR 0.72 (0.33-1.61) with 45.5 months (OncoDaily, touchONCOLOGY).",
        "OS: 9 deaths in all (OncLive); 3-year OS 96% in both arms (OncoDaily).",
    ]),
    "Toxicity: grade 3-4 adverse events 43% vs 15%; 23 patients stopped pembrolizumab for toxicity; grade 3-4 adrenal insufficiency 3.6%.",
    "Conclusion: pembrolizumab did not improve 3-year RFS and added toxicity; RT alone remains the standard for this group. The trial was small and had few recurrences.",
], read=[("OncLive report", "https://www.onclive.com/view/nrg-gy020-pembrolizumab-plus-radiation-fails-to-improve-rfs-in-dmmr-endometrial-cancer"),
         ("OncoDaily report", "https://oncodaily.com/radiotherapy/nrg-gy020-trial-2"),
         ("touchONCOLOGY report", "https://touchoncology.com/insight/esmo-2026-gynecological-cancer-round-up-the-key-clinical-trials-in-cervical-endometrial-and-ovarian-cancer/"),
         ("NRG Oncology trial page", "https://www.nrgoncology.org/?p=18934")],
   tags=["Congress report only"])

# ============================================================== meta-analyses chemo

JOHNSON = E("Cochrane review of adjuvant chemotherapy, 2011 (Johnson)", "platinum-based chemotherapy after hysterectomy, vs no further treatment (after RT) or vs RT", [
    "Nine randomised trials, 2,197 women: chemotherapy added to RT vs RT alone (five trials) and chemotherapy vs RT (four trials).",
    "Johnson N, Bryant A, Miles T, Hogberg T, Cornes P. Adjuvant chemotherapy for endometrial cancer after hysterectomy. Cochrane Database Syst Rev 2011;(10):CD003175. "
      + PL("Adjuvant chemotherapy for endometrial cancer after hysterectomy", "Johnson", 2011, pmid=21975736, doi="10.1002/14651858.CD003175.pub2") + ".",
    ("Outcomes:", [
        "All trials: OS HR 0.74 (95% CI 0.62-0.89 in the results, 0.64-0.89 in the abstract); PFS HR 0.75; extrapelvic recurrence RR 0.79 (0.68-0.92).",
        "Chemotherapy added to RT: OS HR 0.68 (0.45-1.02); PFS HR 0.63 (0.44-0.89); pelvic recurrence RR 0.48 (0.20-1.18).",
        "Chemotherapy vs RT: OS HR 0.76 (0.62-0.92); PFS HR 0.80 (0.66-0.97); pelvic recurrence RR 1.28 (0.97-1.68).",
    ]),
    "Conclusion: a small survival benefit from platinum-based chemotherapy, whether or not RT is given. The review predates PORTEC-3, GOG-249 and GOG-258, and includes stage III-IV trials (GOG-122).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4164379")], tags=["Meta-analysis"])

AO = E("Ao 2020 network meta-analysis", "RT, chemotherapy, their combination or no treatment, high-risk stage I-III", [
    "14 randomised trials, 5,872 patients (12 trials for PFS).",
    "Ao M, Ding T, Tang D, Xi M. Efficacy and toxicity of adjuvant therapies for high-risk endometrial cancer in stage I-III: a systematic review and network meta-analysis. Med Sci Monit 2020;26:e925595. "
      + PL("Efficacy and toxicity of adjuvant therapies for high-risk endometrial cancer in stage I-III: a systematic review and network meta-analysis", "Ao", 2020, pmid=32950998, doi="10.12659/MSM.925595") + ".",
    ("Outcomes:", [
        "OS and distant metastasis: no significant difference between treatments.",
        "PFS: pelvic RT + chemotherapy vs pelvic RT, RR 0.77 (95% CI 0.63-0.95); vs no treatment, RR 0.61 (0.39-0.96).",
        "Local recurrence vs no treatment: pelvic RT + chemotherapy RR 0.17 (0.06-0.46), pelvic RT + VBT 0.15 (0.03-0.74), pelvic RT 0.33 (0.21-0.50), chemotherapy 0.39 (0.21-0.73).",
    ]),
    "Conclusion: pelvic RT + chemotherapy ranked best for PFS and local recurrence with tolerable toxicity. Most comparisons were indirect.",
], read=[("Med Sci Monit full text", "https://medscimonit.com/abstract/full/idArt/925595")], tags=["Meta-analysis"])

JINGJING = E("Jingjing 2019 meta-analysis", "chemoradiotherapy vs RT alone, high-risk stage I-II only", [
    "Three randomised trials, 1,120 patients (published 1990-2018; searches to May 2018).",
    "Jingjing H, Rui J, Hui P. Adjuvant chemoradiotherapy vs. radiotherapy alone in early-stage high-risk endometrial cancer: a systematic review and meta-analysis. Eur Rev Med Pharmacol Sci 2019;23(2):833-840. "
      + PL("Adjuvant chemoradiotherapy vs. radiotherapy alone in early-stage high-risk endometrial cancer: a systematic review and meta-analysis", "Jingjing", 2019, doi="10.26355/eurrev_201901_16898") + ".",
    ("Outcomes as given (the abstract does not say which arm is the reference):", [
        "OS OR 0.98 (95% CI 0.93-1.02), p=0.35; FFS OR 1.02 (0.95-1.08), p=0.62 (two trials).",
        "Local recurrence OR 2.29 (1.31-3.98), p=0.004; distant metastasis OR 0.74 (0.43-1.27).",
    ]),
    "Conclusion: no survival advantage from adding chemotherapy to RT in stage I-II disease; the authors report more local recurrence with chemoradiotherapy, a finding that PORTEC-3 did not show.",
], read=[("Journal page", "https://dx.doi.org/10.26355/eurrev_201901_16898")], tags=["Meta-analysis"])

MCALPINE = E("POLE-mutated tumours: individual patient data meta-analysis, 2021", "outcome and effect of adjuvant treatment in POLE-mutated endometrial cancer", [
    "359 women with POLE-mutated tumours from studies published 2012-2018; 294 (82%) had a pathogenic mutation. Not randomised data.",
    "Evaluation of treatment effects in patients with endometrial cancer and POLE mutations: an individual patient data meta-analysis. Cancer 2021;127(14):2409-2422. "
      + PL("Evaluation of treatment effects in patients with endometrial cancer and POLE mutations: An individual patient data meta-analysis", "McAlpine", 2021, pmid=33793971, doi="10.1002/cncr.33516") + ".",
    ("Outcomes:", [
        "11 progressions or recurrences and 3 disease-specific deaths; 8 of the 11 patients with recurrence were alive without disease after salvage.",
        "Non-pathogenic mutations did worse: HR 3.42 (95% CI 1.47-7.58).",
        "Adjuvant treatment was not associated with outcome.",
    ]),
    "Conclusion: supports de-escalation studies in tumours with a pathogenic POLE mutation.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/33793971/")], tags=["Meta-analysis", "Retrospective"])


# ============================================================== Hogberg figures

HOGBERG = E("NSGO-EC-9501/EORTC-55991 and MaNGO ILIADE-III, 5-year figures (Europe)",
    "RT + sequential chemotherapy vs RT alone, stage I-III without residual tumour", [
    "Figures from Table 3 of the full paper for the trials on this page: 540 randomised, 534 evaluable (267 per arm; NSGO/EORTC 378, MaNGO 156). The two summaries of this paper in the original text (this page and the Locally Advanced page) disagree; the table supports the Locally Advanced page.",
    "Hogberg T, Signorelli M, de Oliveira CF, et al. Sequential adjuvant chemotherapy and radiotherapy in endometrial cancer - results from two randomised studies. Eur J Cancer 2010;46(13):2422-2431. "
      + PL("Sequential adjuvant chemotherapy and radiotherapy in endometrial cancer--results from two randomised studies", "Hogberg", 2010, pmid=20619634) + ".",
    ("Outcomes at 5 years (RT + chemotherapy vs RT):", [
        "Pooled: PFS 78% vs 69%, HR 0.63 (95% CI 0.44-0.89), p=0.009; OS 82% vs 75%, HR 0.69 (0.46-1.03), p=0.07; cancer-specific survival 87% vs 78%, HR 0.55 (0.35-0.88), p=0.01.",
        "NSGO/EORTC alone: PFS 79% vs 72%, HR 0.64 (0.41-0.99); OS 83% vs 76%, HR 0.66 (0.40-1.08).",
        "MaNGO alone: PFS 74% vs 61%, HR 0.61 (0.33-1.12); OS 78% vs 73%, HR 0.74 (0.36-1.52).",
        "Endometrioid, pooled (n 384): PFS 80% vs 69%, HR 0.53 (0.34-0.83); OS 84% vs 74%, HR 0.60 (0.36-1.00).",
        "Serous and clear cell, NSGO/EORTC (n 140): PFS 72% vs 71%, HR 0.83 (0.42-1.64); OS 77% vs 78%, HR 0.94 (0.42-2.08).",
    ]),
    "Conclusion: sequential chemotherapy improved PFS, with a trend for OS. The histology analysis was unplanned.",
], read=[("full text (core.ac.uk)", "https://core.ac.uk/download/83752702.pdf"),
         ("full text (University of Turin)", "https://iris.unito.it/retrieve/e27ce426-c9f1-2581-e053-d805fe0acbaa/hogberg_sequential_2010pdf.pdf"),
         ("Lund University abstract", "https://lup.lub.lu.se/search/publication/1645100")])

# ============================================================== RT technique

RTOG1203 = E("NRG/RTOG 1203 (TIME-C), 1-year and 3-year results (USA; NCT01672892)",
    "pelvic IMRT vs four-field pelvic RT after hysterectomy, cervical or endometrial cancer", [
    "Fills the 2019 and 2020 reports marked \"to be continued\" on this page and adds detail to the 2022 update under RT Technique. Randomised phase III; 289 randomised 2012-2015, 279 eligible; 236 took part in the quality-of-life component. 45 or 50.4 Gy; about 25% had concurrent chemotherapy. Median follow-up 37.8 months.",
    ("<b>2020 report.</b> Yeung AR, Pugh SL, Klopp AH, et al. J Clin Oncol 2020;38(15):1685-1692. "
      + PL("Improvement in patient-reported outcomes with intensity-modulated radiotherapy (RT) compared with standard RT: a report from the NRG Oncology RTOG 1203 study", "Yeung", 2020, pmid=32073955, doi="10.1200/JCO.19.02381") + " (IMRT vs four-field, patient-reported PRO-CTCAE):", [
        "End of RT (week 5): frequent or almost constant diarrhoea 33.7% vs 51.9% (p=0.01); faecal incontinence 1.1% vs 9.3% (p=0.01), interfering with daily life in 4.4% vs 12.9% (p=0.04). Abdominal pain similar.",
        "1 year: frequent or almost constant diarrhoea 5.8% vs 15.1% (p=0.04).",
        "Clinician-reported toxicity showed no difference; clinicians under-reported bowel symptoms.",
    ]),
    ("<b>2022 update.</b> Yeung AR, et al. J Clin Oncol 2022;40(27):3115-3119. "
      + PL("Intensity-modulated radiation therapy reduces patient-reported chronic toxicity compared with conventional pelvic radiation therapy: updated results of a phase III trial", "Yeung", 2022, pmid=35960897, doi="10.1200/JCO.21.02831") + " (IMRT vs four-field):", [
        "Antidiarrhoeal drugs at least twice a day at 1 year 1.2% vs 8.6% (p=0.04). The diarrhoea difference was gone at 3 years.",
        "Change in urinary score from baseline to 3 years +0.5 vs -6.0 points (p=0.005).",
        "3-year OS 92.4% vs 97.0% (p=0.53); DFS 85.5% vs 80.8% (p=0.21); locoregional failure 3.5% vs 2.2% (p=0.81).",
        "Physician-scored late grade 2 or higher GI toxicity 11.2% vs 11.8%; no difference in overall quality of life (FACT-G).",
    ]),
    "Sexual function (Corrigan KL, et al. JCO Oncol Adv 2025;2(1):e2400088, "
      + PL("Patient-reported outcomes during pelvic radiation therapy: a secondary analysis on sexual function from NRG-RTOG 1203", "Corrigan", 2025, pmid=40370492, doi="10.1200/OA-24-00088")
      + "; 236 patients, 111 IMRT and 125 four-field): no difference between the arms.",
    "Conclusion: IMRT reduced patient-reported acute and chronic bowel and urinary symptoms, with no difference in tumour control at 3 years.",
], read=[("PMC full text 2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7238486"),
         ("PMC full text 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9851703"),
         ("PMC full text, sexual function", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12071503/")])

SPARTACUS = E("SPARTACUS, 2-year update (Canada)", "pelvic RT 30 Gy in 5 fractions after hysterectomy, uterine cancer", [
    "Update of the trial on this page. Phase I/II, single arm; 61 patients, 30 Gy in 5 fractions with volumetric arc therapy. Median follow-up 27 months (interquartile range 3-60).",
    "Leung EW, Davidson M, Han K, et al. ASTRO Annual Meeting 2026 (29 September 2026), abstract 328.",
    ("Outcomes:", [
        "Worst late toxicity at 6-24 months: GI grade 1 37.7%, grade 2 8.2%; urinary grade 1 16.4%, grade 2 11.5%; 2 patients had grade 3 events (infection, cholecystitis).",
        "No significant change in global health, bowel or urinary scores. Lymphoedema was worse at 18 and 24 months, and sexual and vaginal problems at 6 and 18 months.",
        "9 distant recurrences, 1 local recurrence during RT, 1 out-of-field distal vaginal recurrence with synchronous metastasis.",
    ]),
    "Conclusion: well tolerated up to 2 years; the authors call for longer follow-up and randomised data (SPARTACUS II is recruiting).",
], read=[("ASTRO 2026 abstract", "https://amportal.astro.org/sessions/ss-41-22939/quality-of-life-and-late-toxic-effects-of-stereotactic-pelvic-adjuvant-radiation-therapy-in-p-113096")],
   tags=["Phase II, single arm", "Congress report only"])


PORTEC3_QOL = E("PORTEC-3, late toxicity and quality of life",
    "CRT vs RT alone, 5-year adverse events and patient-reported outcomes", [
    "Report on the 660 patients of PORTEC-3; median follow-up about 6 years.",
    "Post CCB, de Boer SM, Powell ME, et al. Long-term toxicity and health-related quality of life after adjuvant chemoradiation therapy or radiation therapy alone for high-risk endometrial cancer in the randomized PORTEC-3 trial. Int J Radiat Oncol Biol Phys 2021;109(4):975-986. "
      + PL("Long-term toxicity and health-related quality of life after adjuvant chemoradiation therapy or radiation therapy alone for high-risk endometrial cancer in the randomized PORTEC-3 trial", "Post", 2021) + ".",
    ("Outcomes (CRT vs RT):", [
        "Grade 2 or higher adverse events at 5 years 38% vs 24% (p=0.008).",
        "Persistent grade 2 or higher sensory neuropathy at 3 and 5 years 6% vs 0% (p&lt;0.001).",
        "Limb weakness 21% vs 5% (p&lt;0.001). Physical and role functioning were lower after CRT for up to 3 years.",
        "Global quality of life was similar in the two arms.",
    ]),
    "Conclusion: lasting neuropathy after CRT should be part of the discussion about adjuvant chemotherapy.",
], read=[("University of Groningen abstract", "https://research.rug.nl/en/publications/long-term-toxicity-and-health-related-quality-of-life-after-adjuv/"),
         ("Maastricht University abstract", "https://cris.maastrichtuniversity.nl/en/publications/long-term-toxicity-and-health-related-quality-of-life-after-adjuv/")])

ICORG = E("CTRIAL-IE (ICORG) 09-06 (Ireland; NCT01164150)", "IMRT vs 3D conformal pelvic RT after surgery, endometrial cancer only", [
    "Randomised phase II (1:1); 92 patients accrued, 84 evaluable for the primary endpoint. 45 Gy in 25 fractions over 5 weeks, then vaginal vault brachytherapy. Primary endpoint: grade 2 or higher acute GI or urinary toxicity. Median follow-up 52 months. Closed early for futility, with a trend to more toxicity in the IMRT arm (as told in the 2026 quality-of-life report).",
    "Nugent K, et al. Prospective randomised phase II trial evaluating adjuvant pelvic radiotherapy using either IMRT or 3-dimensional planning for endometrial cancer. Acta Oncol 2023;62(8):907-914. "
      + PL("Prospective randomised phase II trial evaluating adjuvant pelvic radiotherapy using either IMRT or 3-Dimensional planning for endometrial cancer", "Nugent", 2023, pmid=37493622, doi="10.1080/0284186X.2023.2238555") + ".",
    ("Outcomes (IMRT vs 3D), acute grade 2 or higher:", [
        "GI or urinary toxicity 57% vs 50% (p=0.66).",
        "GI 34% vs 35%; urinary 39% vs 30% (p=0.49).",
        "Quality of life (Browne DP, et al. ESTRO 2026; 76 patients evaluable): better EORTC QLQ-C30 summary score in the last week of RT with IMRT (p=0.029).",
    ]),
    "Conclusion: no gain from IMRT in clinician-scored acute toxicity, but a possible gain in patient-reported quality of life at the end of RT. This fits RTOG 1203, where only patient-reported scores differed.",
], read=[("Acta Oncologica abstract", "https://medicaljournalssweden.se/actaoncologica/article/view/35028"),
         ("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/701322381/477/")],
   tags=["Randomised phase II", "Stopped early"])

PARCER = E("PARCER (India), related evidence", "image-guided IMRT vs 3D conformal pelvic RT after hysterectomy, cervical cancer", [
    "Randomised phase III in cervical cancer, not endometrial cancer; listed because the postoperative pelvic volume is similar. 300 patients (IMRT 151, 3D 149), 2011-2019.",
    "Chopra S, et al. J Clin Oncol 2021. "
      + PL("Late toxicity after adjuvant conventional radiation versus image-guided intensity-modulated radiotherapy for cervical cancer (PARCER): a randomized controlled trial", "Chopra", 2021, pmid=34506246, doi="10.1200/JCO.20.02530") + ".",
    ("Outcomes at 3 years (IMRT vs 3D):", [
        "Late grade 2 or higher bowel toxicity 21.1% vs 42.4%; HR 0.46 (95% CI 0.29-0.73), p&lt;0.001.",
        "Pelvic relapse-free survival 81.8% vs 84.0%; DFS 76.9% vs 81.2% (neither significant).",
    ]),
    "Conclusion: image-guided IMRT halved late bowel toxicity without a loss of tumour control.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2021/09-september/does-adjuvant-image-guided-intensity-modulated-radiotherapy-for-cervical-cancer-lead-to-increased-rates-of-late-toxicity/")])

PROTON = E("Massachusetts General Hospital proton trial (USA)", "adjuvant pencil beam scanning protons, node-positive uterine or cervical cancer", [
    "Phase II, single arm; 22 enrolled 2013-2018, 21 completed RT (15 uterine, 6 cervical). 45 Gy (RBE) in 25 fractions, extended field in 17. Median follow-up 60.6 months. No randomised proton vs photon data were found for endometrial cancer.",
    "Russo AL, Depauw N, Horick NK, et al. Long-term results of a phase 2 study of adjuvant proton radiation therapy for node-positive cancer of the uterus and cervix. Int J Radiat Oncol Biol Phys 2025;122(5):1301-1309. "
      + PL("Long-term results of a phase 2 study of adjuvant proton radiation therapy for node-positive cancer of the uterus and cervix", "Russo", 2025, doi="10.1016/j.ijrobp.2025.03.010") + ".",
    ("Outcomes:", [
        "5-year PFS 76%, OS 80%; no in-field recurrence.",
        "Grade 3 GI toxicity 14% acute and 4.7% late; grade 3 haematological 24% acute and 4.7% late; no grade 3 urinary toxicity.",
    ]),
    "Conclusion: feasible, with less normal tissue irradiated; small uncontrolled series.",
], read=[("journal abstract", "https://www.sciencedirect.com/science/article/abs/pii/S036030162500238X")], tags=["Phase II, single arm"])

PROBIOTIC = E("Swedish probiotic trial (Ahren)", "Lactiplantibacillus plantarum, low dose vs high dose vs placebo, pelvic RT for gynaecological cancer", [
    "Randomised, placebo-controlled; 97 women randomised, 75 analysed. 10 or 50 billion bacteria twice a day.",
    "Ahren IL, Bjurberg M, Steineck G, et al. Decreasing the adverse effects in pelvic radiation therapy: a randomized controlled trial evaluating the use of probiotics. Adv Radiat Oncol 2023;8(1):101089. "
      + PL("Decreasing the adverse effects in pelvic radiation therapy: a randomized controlled trial evaluating the use of probiotics", "Ahren", 2023, doi="10.1016/j.adro.2022.101089") + ".",
    "Outcomes: mean number of loose stools not significantly lower. Days with more than one loose stool 8.7 (high dose) vs 15.0 (placebo), p=0.014.",
    "Conclusion: a modest reduction in bowel symptoms; 23% of the randomised women were not analysed.",
], read=[("Lund University abstract", "https://portal.research.lu.se/en/publications/decreasing-the-adverse-effects-in-pelvic-radiation-therapy-a-rand/")])


# ============================================================== trials in progress

PROGRESS = E("Trials without results (status read December 2026)", "adjuvant treatment by molecular class, and shorter RT", [
    ("Running:", [
        "RAINBO (NCT05255653): recruiting, 1,615 patients planned, primary completion estimated January 2030. Design paper: "
          + PL("Refining adjuvant treatment in endometrial cancer based on molecular features: the RAINBO clinical trial program", "RAINBO Research Consortium", 2023, doi="10.1136/ijgc-2022-004039") + ".",
        "RAINBO p53abn-RED (phase III, n 554): stage III, or stage II with substantial LVSI; chemoradiotherapy with or without olaparib.",
        "RAINBO MMRd-GREEN (phase III, n 316): same stages; RT with or without durvalumab for 1 year.",
        "RAINBO NSMP-ORANGE (phase III non-inferiority, n 600): ER-positive, stage II with LVSI or stage III; RT + progestin for 2 years vs chemoradiotherapy.",
        "RAINBO POLEmut-BLUE and TAPER (CCTG EN.10, NCT05640999, and the matching NRG-GY032, NCT06388018; phase II, 325 planned): no adjuvant treatment or VBT alone in selected POLE-mutated and p53 wild-type/NSMP tumours; primary endpoint 3-year pelvic recurrence.",
        "SPARTACUS II (NCT04890912; randomised phase II, about 50 patients): pelvic RT 30 Gy in 5 fractions vs conventional fractionation.",
    ]),
    ("Closed:", [
        "ENGOT-EN2 (NCT01244789): carboplatin-paclitaxel x6 vs observation in node-negative stage I-II disease, VBT optional and no EBRT. Planned as a phase III trial of 678 patients, it was cut down to a phase II trial and closed with 244; last visit April 2024. No results were found.",
        "CAN-STAMP (NCT04159155): EBRT vs VBT after chemotherapy in early serous or p53-abnormal cancer. Terminated after 11 patients.",
    ]),
], read=[("RAINBO design paper (UCL)", "https://discovery.ucl.ac.uk/id/eprint/10163426/1/109.full.pdf"),
         ("RAINBO registry copy", "https://ichgcp.net/clinical-trials-registry/NCT05255653"),
         ("TAPER registry record", "https://classic.clinicaltrials.gov/show/NCT05640999"),
         ("NRG-GY032 listing", "https://www.centerwatch.com/clinical-trials/listings/NCT06388018/tailoring-therapy-in-post-surgical-patients-with-low-risk-endometrial-cancer"),
         ("SPARTACUS II (Sunnybrook)", "https://research.sunnybrook.ca/trials/spartacus-ii/"),
         ("ENGOT-EN2 abstract 2014", "https://ace.asco.org/content/126940/abstract/98495"),
         ("ENGOT-EN2 status (MaNGO 2025)", "https://www.mango-group.it/fileadmin/user_upload/pdf_assemblea2025/Endometrial_Piovano.pdf"),
         ("CAN-STAMP listing", "https://ctv.veeva.com/study/a-study-of-various-treatments-in-serous-or-p53-abnormal-endometrial-cancer")])

# ============================================================== boxes
BOXES = [
    (EARLY, "after:Adjuvant_RT", "Adjuvant RT by molecular class and risk profile (2015-2026)", "",
     [PORTEC4A, PORTEC12_MOL, PORTEC12_LVSI, GY020, MCALPINE, PROGRESS]),
    (EARLY, "after:Randomized", "More randomised trials and meta-analyses of adjuvant EBRT and vaginal brachytherapy", "",
     [SORBE2012, SORBE2009, KONG, SIBARANI, SECOND]),
    (EARLY, "after:Adjuvant_RT_+/-_Chemo", "Adding chemotherapy or immunotherapy to adjuvant RT (2010-2026)", "",
     [PORTEC3, PORTEC3_MOL, PORTEC3_QOL, HOGBERG, KNB21, JGOG2043, JOHNSON, AO, JINGJING]),
    (EARLY, "after:Adjuvant_RT_vs._Adjuvant_Chemo", "GOG-249: full results and molecular analysis", "",
     [GOG249, GOG249_MOL]),
    (EARLY, "after:Toxicity", "Bowel symptoms during pelvic RT", "The RTOG 1203 results marked \"to be continued\" below are in the green box under IMRT.",
     [PROBIOTIC]),
    (EARLY, "after:SBRT", "Five-fraction pelvic RT: 2026 update", "", [SPARTACUS]),
    (EARLY, "after:IMRT", "IMRT vs 3D pelvic RT, and protons", "", [RTOG1203, ICORG, PARCER, PROTON]),
    (LA, "after:Concurrent_radiation_therapy_with_chemotherapy", "PORTEC-3: chemoradiotherapy in stage III disease", "", [PORTEC3_LA]),
]
NAMES = {
    EARLY: ["PORTEC-4a", "PORTEC-1/2 molecular classes", "PORTEC-1/2 LVSI", "NRG-GY020", "POLE meta-analysis 2021", "Trials in progress (RAINBO, TAPER, ENGOT-EN2)",
            "Sorbe 2012", "Sorbe 2009", "Cochrane RT 2012", "Sibarani 2025", "PORTEC/TME second cancers",
            "PORTEC-3 (5 and 10 years)", "PORTEC-3 molecular", "PORTEC-3 quality of life", "NSGO/EORTC + MaNGO figures", "KEYNOTE-B21", "JGOG 2043",
            "Cochrane chemotherapy 2011", "Ao 2020", "Jingjing 2019", "GOG-249", "GOG-249 molecular", "Ahren probiotics", "SPARTACUS update",
            "NRG/RTOG 1203", "CTRIAL-IE 09-06", "PARCER", "Russo protons 2025"],
    LA: ["PORTEC-3 stage III"],
}
UNREADABLE = [
    "NRG-GY020, ESMO 2026 abstract 1239O: the abstract PDF would not open. Congress reports disagree on the primary endpoint (77% vs 73%, or 70% vs 73%); both are shown.",
    "KEYNOTE-B21, ESMO 2026 LBA36: only summaries on Trialsgram and OncoDaily were read; follow-up time and DFS rates not given there.",
    "PORTEC-3 quality-of-life paper (2021): journal page would not open; figures are from the university abstracts.",
    "DeCRESCEndo (25 Gy in 5 fractions, phase I, Washington University): paper would not open, so it is not on the page.",
    "Meta-analysis of probiotics during gynaecological RT (PubMed 43098354) and the Saccharomyces boulardii trial (Support Care Cancer 2025): not readable, so not on the page.",
    "Europe PMC searches were rate-limited in this session, so the check for further small randomised trials relied on web searches.",
]
NO_RESULTS = [
    "ENGOT-EN2/DGCG/EORTC 55102, NCT01244789: chemotherapy vs observation, node-negative stage I-II; reduced to phase II, 244 enrolled, last visit 15 April 2024 (MaNGO 2025 slides); no results found.",
    "RAINBO, NCT05255653: p53abn-RED, MMRd-GREEN, NSMP-ORANGE and POLEmut-BLUE; recruiting (registry copy updated 15 May 2026).",
    "TAPER / RAINBO BLUE (CCTG EN.10, NCT05640999) and NRG-GY032 (NCT06388018): phase II de-escalation; recruiting.",
    "SPARTACUS II, NCT04890912: 5-fraction vs conventional pelvic RT, randomised phase II; recruiting per the Sunnybrook page.",
    "CAN-STAMP, NCT04159155: terminated with 11 patients.",
    "Adjuvant trastuzumab deruxtecan vs chemotherapy in HER2 2+/3+ disease, NCT07022483: phase III, recruiting (clintrialfinder.info, November 2026).",
    "PURE cohort, NCT07779109: single-arm phase II, 27.5 Gy in 5 fractions (protocol on ClinicalTrials.gov).",
]
_H = a("https://core.ac.uk/download/83752702.pdf", "full paper, Table 3")
ORIGINAL_ERRORS = [
    "Endometrium/Early_Stage, Hogberg 2010 (PMID 20619634): the page gives pooled 5-year PFS 72% vs 80%, CSS 82% vs 89% and OS 79% vs 84%. The paper gives PFS 69% vs 78%, CSS 78% vs 87% and OS 75% vs 82% (" + _H + "). The Locally Advanced page is right.",
    "Endometrium/Early_Stage, same paper, EORTC trial alone: the page gives PFS 76% vs 85% and endometrioid OS 69% vs 80%. The paper gives PFS 72% vs 79% and endometrioid OS 75% vs 86%; 69% vs 80% is the pooled endometrioid PFS (" + _H + ").",
    "Endometrium/Randomized, PORTEC-1 relapse paper (PMID 12713981): the page gives 65% survival at 3 years after distant relapse. The abstract gives 14% (" + a("https://repub.eur.nl/pub/74006", "Erasmus University abstract") + "), as the Early Stage and Recurrence pages do. The 65% is the 5-year survival after vaginal relapse in the control group.",
]
