"""NeoRO breast chapter, topic C: regional nodal irradiation, internal mammary nodes, axillary surgery vs RT vs
nothing, post-mastectomy RT, RT after neoadjuvant chemotherapy, hypofractionated PMRT and locoregional RT, and PMRT
with breast reconstruction (December 2026).

Numbers were read at the sources in each entry's "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/C_nodes_pmrt.md). Nothing here was added from memory.
Second pass (20 December 2026): the SINODAR-ONE and OTOASOR entries, the AMAROS 10-year note and the axillary lines of the
Regional Lymphatics top box were rewritten from /home/claude/work/notes/I_axilla_pbi_meta.md; POSNOC, BOOG 2013-08 and the
second INSEMA randomisation are in gen_breast_i.py.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag
from breast_common import add, GR, refs

NEWS = "Numbers from a news report of the paper"
CONG = "Congress report only"

# ===================================================================== regional nodal RT and internal mammary nodes
EORTC22922 = E("EORTC 22922/10925 (EORTC)",
               "breast or chest wall RT with vs without internal mammary and medial supraclavicular (IM-MS) RT: 15-year and 20-year reports", [
    "Randomised, open-label, phase III. 4,004 women aged 75 or under with unilateral stage I-III breast cancer, 13 countries, "
    "randomised August 1996 to January 2004 to IM-MS RT 50 Gy in 25 fractions (n=2,002) or no IM-MS RT (n=2,002). "
    "The 10-year report (NEJM 2015) is in the book above.",
    ("2020 -- 15-year results: Poortmans PM, Weltens C, Fortpied C, et al. Lancet Oncol 2020;21(12):1602-1610. "
     + doi("10.1016/S1470-2045(20)30472-1") + ", " + pm(33152277) + ". Median follow-up 15.7 years (IQR 14.0-17.6).", [
        "15-year OS 73.1% (IM-MS) vs 70.9%; HR 0.95 (95% CI 0.84-1.06); p=0.36. DFS 60.8% vs 59.9%; HR 0.93 (0.84-1.03); p=0.18. "
        "Distant metastasis-free survival 70.0% vs 68.2%; HR 0.93 (0.83-1.04); p=0.18.",
        "Any breast cancer recurrence 24.5% vs 27.1%; HR 0.87 (0.77-0.98); p=0.024. Breast cancer mortality 16.0% vs 19.8%; HR 0.81 (0.70-0.94); p=0.0055.",
        "Non-breast-cancer death 7.8% vs 7.0%; HR 1.13 (0.91-1.40); p=0.29. Death from unknown cause 3.1% vs 2.3%; HR 1.66 (1.13-2.44); p=0.010.",
        "Second cancers 14.1% vs 14.8%; contralateral breast cancer 6.2% vs 6.9%; four in-field tumours after IM-MS RT (3 angiosarcomas, 1 pleural fibrosarcoma).",
        "Late toxicity: pulmonary fibrosis 5.1% vs 2.3%; cardiac fibrosis 2.0% vs 1.1%; any cardiac disease 8.6% vs 7.2%; cardiovascular death 1.2% in each arm.",
        "Conclusion: IM-MS RT significantly reduced breast cancer mortality and any breast cancer recurrence, but this did not translate into better overall survival.",
    ]),
    ("2026 -- 20-year final results: Kaidar-Person O, Weltens CG, Fortpied C, et al. ESTRO 2026, proffered paper 5580 (plenary); "
     "published as Kaidar-Person O, et al. CA Cancer J Clin 2026, " + doi("10.3322/caac.70082") + " (volume and pages not read). "
     "Median follow-up 22.2 years.", [
        "Median age 54; axillary nodes involved in 55.6%; systemic therapy in 99.0% of node-positive and 66.3% of node-negative patients. "
        "1,550 deaths (38.7%), 796 of them (51.4%) from breast cancer.",
        "20-year OS 61.0% (IM-MS) vs 61.8%; HR 1.00 (95% CI 0.90-1.10); p=0.967. DFS 48.2% vs 49.0%; HR 0.97 (0.89-1.06); p=0.515. "
        "DMFS 58.9% vs 59.8%; HR 0.97 (0.88-1.08); p=0.578.",
        "Breast recurrence 27.3% vs 30.2%; HR 0.88 (0.78-0.99); p=0.037. Breast cancer mortality 18.6% vs 22.4%; HR 0.82 (0.72-0.95); p=0.006. "
        "Death not due to breast cancer 20.4% vs 15.8%; HR 1.26 (1.09-1.46); p=0.002. Any second cancer about 23% and second breast cancer about 10% in both arms.",
        "Late effects: lung fibrosis 6.3% vs 3.2%; cardiac fibrosis 2.7% vs 1.7%; cardiac diseases 15.2% vs 11.7%. Severe events were very uncommon (press release).",
        "Conclusion: breast cancer mortality was significantly lower with IM-MS RT, but deaths from other causes rose after about 15 years, "
        "so there was no overall survival advantage at 20 years. The trial used older RT techniques.",
    ]),
    ("2026 -- pN0 subset (unplanned analysis): Kaidar-Person O, et al. Lancet Oncol 2026, " + doi("10.1016/S1470-2045(26)00233-0") + ". "
     "1,778 pN0 patients with medial or central tumours (890 IM-MS, 888 control); median age 55; median follow-up 22.2 years (IQR 20.1-24.5).", [
        "20-year OS 69.0% (95% CI 65.4-72.3) vs 68.4% (64.8-71.6); HR 0.98 (0.83-1.15); p=0.77. Deaths 276 vs 277.",
        "20-year breast cancer mortality 10.0% (8.0-12.3) vs 14.2% (11.9-16.8); HR 0.70 (0.53-0.92); p=0.010.",
        "20-year non-breast-cancer or unknown-cause mortality 20.9% (17.9-24.1) vs 17.4% (14.7-20.3); HR 1.24 (1.00-1.53); p=0.048; the excess appeared after 15 years.",
        "Late cardiac fibrosis in left-sided patients 3.4% vs 2.8%.",
        "Conclusion: lower breast cancer mortality but higher non-breast-cancer mortality after 15 years; no long-term overall survival benefit of IM-MS RT in pN0 disease.",
    ]),
], read=[("15-year report (ASCO Post)", "https://ascopost.com/news/november-2020/reduced-breast-cancer-mortality-and-risk-of-recurrence-with-internal-mammary-and-medial-supraclavicular-nodal-irradiation-in-stage-i-to-iii-breast-cancer"),
         ("15-year citation (BVS)", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-33152277"),
         ("ESTRO 2026 abstract book, abstract 5580", "https://online.flippingbook.com/view/700996046/1431/"),
         ("20-year report (ASCO Post)", "https://ascopost.com/news/may-2026/long-term-eortc-trial-challenges-assumptions-about-lymph-node-radiation-therapy-in-breast-cancer/"),
         ("press release (EurekAlert)", "https://www.eurekalert.org/news-releases/1128535"),
         ("EORTC news", "https://www.eortc.org/blog/2026/05/17/final-eortc-trial-results-estro-2026/"),
         ("pN0 subset (ASCO Post)", "https://ascopost.com/news/july-2026/node-negative-breast-cancer-20-year-outcomes-with-im-ms-lymph-node-irradiation/")],
   tags=["15-year and pN0 figures: " + NEWS, "20-year figures from the congress abstract; CA Cancer J Clin paper not opened"])

EBCTCG_RNI = E("EBCTCG (Early Breast Cancer Trialists' Collaborative Group)",
               "regional node RT vs none: individual patient data meta-analysis", [
    "Meta-analysis of 17 eligible trials, 16 with usable data, 14,324 women; trials started 1961-2008.",
    "2023 -- Taylor C, Dodwell D, McGale P, et al. (EBCTCG). Lancet 2023;402(10416):1991-2003. " + doi("10.1016/S0140-6736(23)01082-6") + ".",
    ("Newer trials (8 trials, 12,167 women, started 1989-2008; median follow-up 13.7 woman-years, IQR 9.9-16.0):", [
        "Recurrence at any site RR 0.88 (95% CI 0.81-0.95; p=0.0008), mainly through less distant recurrence.",
        "Breast cancer mortality RR 0.87 (0.80-0.94; p=0.0010). Non-breast-cancer mortality RR 0.97 (0.84-1.11; p=0.63). All-cause mortality RR 0.90 (0.84-0.96; p=0.0022).",
        "Estimated absolute reduction in 15-year breast cancer mortality: 1.6% (pN0), 2.7% (pN1-3), 4.5% (pN4+).",
    ]),
    "Older trials (8 trials, 2,157 women, started 1961-1978; median follow-up 25.6 woman-years): breast cancer mortality RR 1.04 (0.91-1.20; p=0.55); "
    "non-breast-cancer mortality RR 1.42 (1.18-1.71; p=0.00023), the excess mainly after year 20; all-cause mortality RR 1.17 (1.04-1.31; p=0.0067).",
    "Conclusion: the difference between eras is mainly due to modern RT (lower heart and lung doses, better coverage); in newer trials regional node RT "
    "reduced breast cancer mortality and all-cause mortality.",
], read=[("open-access full text (Queen's University Belfast)", "https://pureadmin.qub.ac.uk/ws/files/550513962/1-s2.0-S0140673623010826-main.pdf")])

KROG0806 = E("KROG 08-06 (Korea)", "regional nodal RT with vs without internal mammary node irradiation (IMNI)", [
    "Randomised phase III, 13 Korean hospitals, November 2008 to January 2013. 735 women with node-positive breast cancer after breast-conserving surgery or mastectomy "
    "with axillary dissection; no neoadjuvant therapy. Both arms had breast or chest wall plus regional nodal RT; the experimental arm added IMNI "
    "(362 IMNI, 373 no IMNI). Taxane-based chemotherapy 98.9%, endocrine therapy 67.2%. Primary endpoint 7-year DFS. RT dose and fractionation not read. NCT04803266.",
    "2022 -- Kim YB, Byun HK, Kim DY, et al. JAMA Oncol 2022;8(1):96-105 (online November 2021). Median follow-up 100.4 months (IQR 89.7-112.1).",
    ("Outcomes at 7 years, IMNI vs no IMNI:", [
        "DFS 85.3% vs 81.9%; HR 0.80 (95% CI 0.57-1.14); p=0.22.",
        "Breast cancer mortality 8.4% vs 10.8%; HR 0.74 (0.47-1.16); p=0.19. DMFS 85.8% vs 83.2%; HR 0.81 (0.56-1.16); p=0.25. OS 89.4% vs 88.2%; HR 0.87 (0.57-1.31); p=0.50.",
        "Ad hoc subgroup with medial or central tumours (n=306): DFS 91.8% vs 81.6%; HR 0.42 (0.22-0.82); p=0.008; breast cancer mortality 4.9% vs 10.2%; HR 0.41 (0.17-0.99); p=0.04.",
    ]),
    "Toxicity, IMNI vs no IMNI: arm oedema 24.0% vs 22.3%; rib fracture 1.1% vs 0.3%; cardiac toxicity 2.2% vs 1.3%; radiation pneumonitis 6.1% vs 3.2% (p=0.06), "
    "none grade 3 or worse. No significant differences.",
    "Conclusion: IMNI did not significantly improve DFS; patients with medially or centrally located tumours may benefit (hypothesis-generating).",
], read=[("Ewha University record", "https://pure.ewha.ac.kr/en/publications/effect-of-elective-internal-mammary-node-irradiation-on-disease-f/"),
         ("ASCO Post", "https://ascopost.com/news/november-2021/adjuvant-internal-mammary-node-irradiation-in-node-positive-breast-cancer")])

DBCG_IMN = E("DBCG-IMN (Denmark)", "internal mammary node irradiation by laterality (right-sided yes, left-sided no): 15-year results", [
    "Population-based prospective cohort with natural allocation, not randomised. 3,089 women with node-positive early breast cancer, 2003-2007: "
    "right-sided disease had IMNI (n=1,491), left-sided did not (n=1,598). Primary endpoint overall survival; intention to treat. The 2016 report is in the book above.",
    "2022 -- Thorsen LBJ, Overgaard J, Matthiessen LW, et al. J Clin Oncol 2022;40(36):4198-4206. " + doi("10.1200/JCO.22.00044") + ", " + pm(35394824) + ". Median follow-up 14.8 years.",
    "Outcomes, IMNI vs no IMNI: deaths 589 vs 701; 15-year OS 60.1% vs 55.4%, adjusted HR 0.86 (95% CI 0.77-0.96), p=0.007. "
    "15-year distant recurrence 35.6% vs 38.6%, adjusted HR 0.88 (0.79-0.99), p=0.04. 15-year breast cancer mortality 31.7% vs 33.9%, adjusted HR 0.88 (0.78-1.00), p=0.05. "
    "Deaths from other causes were similar.",
    "Conclusion: IMNI reduced the risk of distant recurrence and death from breast cancer, improving long-term survival.",
], read=[("Region H research record", "https://research.regionh.dk/en/publications/internal-mammary-node-irradiation-in-patients-with-node-positive-/"),
         ("PubMed", "https://www.pubmed.gov/35394824/"),
         ("ASCO Post", "https://ascopost.com/news/april-2022/internal-mammary-node-irradiation-in-node-positive-early-breast-cancer-15-year-outcomes")],
   tags=["Not randomised"])

# ===================================================================== axillary surgery vs RT vs nothing
Z0011 = E("ACOSOG Z0011 (Alliance)", "sentinel node dissection alone vs axillary dissection: 10-year overall survival", [
    "Randomised, non-inferiority (design in the book above). cT1-2, no palpable nodes, 1-2 positive sentinel nodes, breast-conserving surgery with whole-breast RT "
    "and systemic therapy. 891 randomised (446 SLND alone, 445 ALND); analysed 436 vs 420.",
    "2017 -- Giuliano AE, Ballman KV, McCall L, et al. JAMA 2017;318(10):918-926. " + doi("10.1001/jama.2017.11470") + ", " + pm(28898379) + ". Median follow-up 9.3 years (IQR 6.93-10.34).",
    ("Outcomes, SLND alone vs ALND:", [
        "10-year OS 86.3% vs 83.6%; deaths 51 vs 59; unadjusted HR 0.85 (1-sided 95% CI 0-1.16), p=0.02 for non-inferiority; adjusted HR 0.93 (1-sided 95% CI 0-1.28), p=0.72.",
        "10-year DFS 80.2% vs 78.2%; HR 0.85 (95% CI 0.62-1.17); p=0.32. Locoregional recurrence-free survival 83.0% vs 81.2%; HR 0.87 (0.62-1.22); p=0.41.",
        "Between years 5 and 10 there was one regional recurrence in the SLND-alone arm and none in the ALND arm.",
    ]),
    "Conclusion: SLND alone was non-inferior to ALND for 10-year overall survival; the findings do not support routine ALND in this population.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5672806")])

IBCSG2301 = E("IBCSG 23-01 (International Breast Cancer Study Group)", "axillary dissection vs none for sentinel node micrometastases: 10-year follow-up", [
    "Randomised phase III, non-inferiority (design in the book above). Tumour 5 cm or less, cN0, sentinel node micrometastases (2 mm or less), no extracapsular extension. "
    "934 randomised (469 no ALND, 465 ALND).",
    "2018 -- Galimberti V, Cole BF, Viale G, et al. Lancet Oncol 2018;19(10):1385-1393. " + doi("10.1016/S1470-2045(18)30380-2") + ", " + pm(30196031) + ". Median follow-up 9.7 years (IQR 7.8-12.7).",
    "10-year DFS 76.8% (95% CI 72.5-81.0) without ALND vs 74.9% (70.5-79.3) with ALND; HR 0.85 (0.65-1.11); log-rank p=0.24; p=0.0024 for non-inferiority. Overall survival not reported here.",
    "Long-term surgical events, no ALND vs ALND: lymphoedema (any grade) 4% (16/453) vs 13% (60/447); sensory neuropathy 13% vs 19%; motor neuropathy 3% vs 9%.",
    "Conclusion: the 10-year results agree with the 5-year findings and with Z0011, and support omitting ALND when sentinel node tumour burden is limited. The 10-year analysis was not prespecified.",
], read=[("University of Milan record", "https://air.unimi.it/handle/2434/623251")])

SENOMAC = E("SENOMAC (Sweden, Denmark, Germany, Greece, Italy)", "completion axillary dissection vs none for 1-2 sentinel node macrometastases", [
    "Randomised, non-inferiority, phase III. cN0, T1-T3, 1-2 sentinel node macrometastases (over 2 mm), breast-conserving surgery or mastectomy (mastectomy 919/2,540, 36%). "
    "2,766 enrolled January 2015 to December 2021; per-protocol 2,540 (1,335 SLNB only, 1,205 ALND). Primary endpoint overall survival; non-inferiority margin HR 1.44. "
    "RT including nodal target volumes 89.9% (SLNB only) vs 88.4% (ALND); about two thirds had chemotherapy. NCT02240472.",
    ("2024 -- recurrence-free survival (prespecified secondary endpoint): de Boniface J, Tvedskov TF, Ryden L, et al. N Engl J Med 2024;390(13):1163-1175. "
     + doi("10.1056/NEJMoa2313487") + ", " + pm(38598571) + ". Median follow-up 46.8 months.", [
        "191 events. 5-year RFS 89.7% (95% CI 87.5-91.9) with SLNB only vs 88.7% (86.3-91.1) with ALND; country-adjusted HR 0.89 (0.66-1.19); p&lt;0.001 for non-inferiority.",
        "Interim 5-year OS 92.9% vs 92.0%; breast cancer-specific survival 97.1% vs 96.6%.",
    ]),
    ("2026 -- overall survival (primary endpoint) and arm morbidity: de Boniface J, ASCO 2026, abstract LBA503. Median follow-up 60.1 months.", [
        "5-year OS 93.4% (ALND) vs 94.4% (omission); HR 0.89 (95% CI 0.67-1.17); p=0.001 for non-inferiority. 5-year breast cancer-specific survival 97.2% vs 97.9%; HR 0.75 (0.45-1.27). 196 deaths, 74 from breast cancer.",
        "Regional recurrence 0.6% (ALND) vs 0.7% (omission); distant recurrence 5.5% vs 4.9%. Further nodal disease in 34.5% of ALND specimens; final pN2-3 12.5% vs 0.5%.",
        "Mastectomy subgroup (n=919; T3 5.8%, extranodal extension 34%): results consistent with the whole trial (subgroup HRs not read).",
        "Severe or very severe arm symptoms 12.6% (ALND) vs 3.6% (omission), p&lt;0.001; global quality of life favoured omission.",
        "Conclusion (presenter): omission of completion ALND should be standard for 1-2 positive sentinel nodes; most patients received regional nodal RT.",
    ]),
], read=[("2024 record (Lund University)", "https://lup.lub.lu.se/record/4ebc8046-ab89-4071-a91b-2025ac28ce7d"),
         ("2024 report (ASCO Post)", "https://ascopost.com/news/april-2024/breast-cancer-with-sentinel-node-metastases-axillary-dissection-vs-sentinel-node-biopsy-alone"),
         ("ASCO 2026 report (ASCO Post)", "https://ascopost.com/articles/2026/06-june/senomac-trial-omission-of-completion-axillary-dissection-is-oncologically-safe-in-expanded-breast-cancer-population/")],
   tags=["Overall survival results: " + CONG])

SINODAR = E("SINODAR-ONE (Italy, multicentre)",
            "completion ALND vs sentinel node biopsy alone for 1-2 sentinel node macrometastases, T1-2, breast-conserving surgery or mastectomy", [
    "Prospective randomised 1:1 non-inferiority trial. Standard arm: removal of at least 10 level I/II non-sentinel nodes plus adjuvant therapy; "
    "experimental arm: no further axillary treatment. Primary endpoint overall survival. Planned 2,000 patients (as given in the mastectomy sub-analysis); "
    "889 enrolled April 2015 to April 2020, when enrolment stopped for low accrual and fewer events than expected. Non-inferiority margin, "
    "share of mastectomy and RT fields not read for the main report.",
    ("2022 -- Tinterri C, Gentile D, Gatzemeier W, et al. Ann Surg Oncol 2022;29(9):5732-5744. " + doi("10.1245/s10434-022-11866-w") + ", "
     + pm(35552930) + ". Median follow-up 34.0 months.", [
        "ALND vs SLNB alone: deaths 4 vs 4; 5-year OS 98.9% vs 98.8% (p=0.936); recurrences 11 vs 15; axillary recurrence 1 vs 1. The abstract "
        "also prints 5-year cumulative mortality 5.8% vs 2.1% (p=0.984) and cumulative recurrence 6.9% vs 3.3% (p=0.444), which do not fit the "
        "survival figures. The 2026 INSEMA paper quotes per-protocol figures (n=822): 5-year OS 99.2% vs 98.7%, recurrence-free survival 95.6% vs 96.4%.",
        "Conclusion: survival and relapse with SLNB alone plus adjuvant therapy were not inferior to ALND, and the results do not support routine "
        "ALND (the abstract conclusion refers to 3-year rates while the results are 5-year estimates).",
    ]),
    ("2023 -- mastectomy sub-analysis: Tinterri C, Canavese G, Gatzemeier W, et al. Br J Surg 2023;110(9):1143 (later pages not read; "
     "published 20 July 2023). " + doi("10.1093/bjs/znad215") + ". 218 patients (111 ALND, 107 SLNB alone), all with final mastectomy "
     "(8.3% converted from breast-conserving surgery). Median follow-up 33.0 months (IQR 19.1-45.4).", [
        "RT in 27% (30/111) of the ALND arm vs 8% (8/107) with SLNB alone; chemotherapy 53.2%, endocrine therapy 89.9%. Further positive "
        "non-sentinel nodes at ALND 47.8% (53/111).",
        "Intention to treat: deaths 2 vs 1; 5-year OS 97.8% vs 98.7% (p=0.597); recurrences 5 vs 5, no axillary recurrences; 5-year "
        "recurrence-free survival 95.7% vs 94.1% (p=0.821). Per protocol (n=200): OS 98.8% vs 98.6% (p=0.959); recurrence-free survival "
        "96.5% vs 93.6% (p=0.581).",
        "Conclusion: SLNB alone was not inferior in this small subgroup, but there is \"no certainty\" that omitting ALND extends to mastectomy; "
        "enrolment of mastectomy patients was reopened in June 2022 as a single-arm SLNB-only cohort (target 400).",
    ]),
], read=[("2022 paper (Springer PDF)", "https://link.springer.com/content/pdf/10.1245/s10434-022-11866-w.pdf"),
         ("2022 record (University of Modena)", "https://iris.unimore.it/handle/11380/1281623"),
         ("INSEMA 2026 paper (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12855813"),
         ("2023 sub-analysis (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10492188/"),
         ("2023 sub-analysis (University of Insubria)", "https://irinsubria.uninsubria.it/retrieve/f54eff88-83cb-492a-a71e-4174046ec30b/sinodar.pdf")],
   tags=["2022 figures from the abstract only", "Under-accrued; short follow-up"])

SOUND = E("SOUND (Italy, Spain, Switzerland, Chile)", "sentinel node biopsy vs no axillary surgery, small tumours with negative axillary ultrasound", [
    "Randomised, non-inferiority, phase III, 18 hospitals. Invasive cancer 2 cm or less, cN0, negative axillary ultrasound, planned breast-conserving surgery and RT. "
    "1,463 enrolled; analysed 1,405 (708 SLNB, 697 no axillary surgery). RT given to 98.0% vs 97.6%: intraoperative partial breast 21 Gy 10.7% vs 10.8%; "
    "intraoperative boost plus hypofractionated whole-breast RT 3.4% vs 5.6%; conventional whole-breast RT 83.8% vs 81.1%. Primary endpoint 5-year distant DFS; non-inferiority margin 2.5%.",
    "2023 -- Gentilini OD, Botteri E, Sangalli C, et al. JAMA Oncol 2023;9(11):1557-1564. " + doi("10.1001/jamaoncol.2023.3759") + ", " + pm(37733364) + ". Median follow-up 5.7 years.",
    ("Outcomes, SLNB vs no axillary surgery:", [
        "5-year distant DFS 97.7% vs 98.0%; HR 0.84 (90% CI 0.45-1.54); log-rank p=0.67; p=0.02 for non-inferiority.",
        "5-year axillary recurrence 0.4% in both arms (p=0.91); axillary recurrence as first event 3 (0.4%) vs 5 (0.7%). Locoregional relapse 12 (1.7%) vs 11 (1.6%).",
        "5-year DFS 94.7% vs 93.9% (p=0.30); 5-year OS 98.2% vs 98.4% (p=0.72).",
        "In the SLNB arm 13.7% were node-positive (micrometastases 5.1%, macrometastases 8.6%; 4 or more nodes 0.6%).",
    ]),
    "Conclusion: omitting axillary surgery was non-inferior to SLNB in small cancers with a negative axillary ultrasound; such patients can be spared axillary surgery "
    "when nodal information would not change adjuvant treatment.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10514873/")])

P_SLN_I = wiki("Breast/Regional_Lymphatics#SLN+:_completion_ALND_vs_no_further_dissection", "SLN+: completion ALND vs no further dissection")

INSEMA = E("INSEMA (Germany, Austria)", "no axillary surgery vs sentinel node biopsy (randomised 1:4), cN0 T1-2 with breast-conserving surgery", [
    "Prospective randomised non-inferiority trial. cN0 invasive cancer up to 5 cm, planned breast-conserving surgery with whole-breast RT; HER2-positive and triple-negative "
    "tumours excluded (mostly HR-positive/HER2-negative; grade 3 about 3.6%). 5,502 enrolled 2015-2019; per-protocol 4,858. Primary endpoint 5-year invasive DFS; "
    "non-inferiority margin HR 1.271.",
    "2025 -- Reimer T, Stachs A, Veselinovic K, et al. N Engl J Med 2025;392:1051-1064 (online 12 December 2024; SABCS 2024). " + doi("10.1056/NEJMoa2412063") + ". Median follow-up 73.6 months.",
    "5-year invasive DFS 91.9% (95% CI 89.9-93.5) without surgery vs 91.7% (90.8-92.6) with SLNB; HR 0.91 (0.73-1.14), within the non-inferiority margin. "
    "Axillary recurrence 1.0% vs 0.3%. Mortality 1.4% vs 2.4% (news report; formal overall survival figures not read).",
    "Less lymphoedema, better arm mobility and less movement-related pain without axillary surgery (figures not read).",
    "Conclusion: omitting axillary surgery was non-inferior to SLNB for invasive DFS in clinically node-negative T1-2 HR-positive/HER2-negative disease treated with "
    "breast-conserving surgery. The second INSEMA randomisation (positive sentinel node: ALND vs none) is under " + P_SLN_I + " above.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/01-january/therapeutic-de-escalation-in-breast-cancer-can-omitting-axillary-surgery-match-survival-while-improving-patient-outcomes/"),
         ("citation (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12014572/")],
   tags=[NEWS])

OTOASOR = E("OTOASOR (National Institute of Oncology, Budapest, Hungary)",
            "completion ALND vs regional nodal RT for a positive sentinel node (cN0, cT 3 cm or less)", [
    "Randomised, single-centre, phase III, non-inferiority. Primary invasive cancer, cN0, cT 3 cm or less, stage I-II; randomised before surgery "
    "(August 2002 to June 2009: 1,054 completion ALND, 1,052 regional nodal RT). Sentinel nodes examined in 2,073 (serial 0.5 mm sections, H&amp;E); "
    "526 (25.4%) were sentinel node positive and 474 evaluable (244 ALND, 230 RT). RT 50 Gy to the regional nodes in place of ALND (fields and "
    "fractionation not read). In the ALND arm 38.5% (94/244) had further positive nodes. Primary endpoint axillary recurrence; secondary OS and DFS.",
    ("2017 -- 8-year results: Savolt A, Peley G, Polgar C, et al. Eur J Surg Oncol 2017;43(4):672-679. " + doi("10.1016/j.ejso.2016.12.011") + ", "
     + pm(28139362) + ". Mean follow-up 97 months (Q1-Q3 80-120).", [
        "ALND vs regional nodal RT: axillary recurrence 2.0% vs 1.7% (p=1.00); 8-year OS 77.9% vs 84.8% (p=0.060); DFS 72.1% vs 77.4% (p=0.51). "
        "Lymphoedema and other morbidity are not in the abstract (not read).",
        "Conclusion: regional nodal RT was statistically non-inferior to ALND and did not increase axillary failure in selected patients "
        "(cT 3 cm or less, cN0, pN1(sn)); axillary RT may be an alternative.",
    ]),
], read=[("abstract (Hungarian Academy of Sciences repository)", "https://real.mtak.hu/80747/"),
         ("abstract (BVS)", "https://pesquisa.bvsalud.org/brasil/resource/en/mdl-28139362")],
   tags=["Numbers from the abstract only", "Single centre"])

AMAROS_NOTE = ("<b>AMAROS 10-year report, citation and figures:</b> the 10-year AMAROS report listed below as \"online ahead of print\" was published as "
               "Bartels SAL, Donker M, Poncet C, et al. Radiotherapy or surgery of the axilla after a positive sentinel node in breast cancer: 10-year results "
               "of the randomized controlled EORTC 10981-22023 AMAROS Trial. J Clin Oncol 2023;41(12):2159-2165 (" + doi("10.1200/JCO.22.01565") + ", "
               + pm(36383926) + "). 10-year axillary recurrence (intention to treat) 0.93% (95% CI 0.18-1.68; 7 events) after ALND vs 1.82% (0.74-2.94; "
               "11 events) after axillary RT, HR 1.71 (0.67-4.39); OS HR 1.17 (0.89-1.52); DFS HR 1.19 (0.97-1.46). Updated 5-year lymphoedema 24.5% "
               "(ALND) vs 11.9% (axillary RT), p&lt;0.001; quality of life did not differ up to 5 years. Exploratory 10-year second primary cancers "
               "12.1% (9.6-14.9) after axillary RT vs 8.3% (6.3-10.7) after ALND. No newer AMAROS report was found. Read at: "
               + a("https://scholarlypublications.universiteitleiden.nl/handle/1887/4301977", "Leiden University repository") + "; "
               + a("https://pure.eur.nl/en/publications/radiotherapy-or-surgery-of-the-axilla-after-a-positive-sentinel-n/", "Erasmus University repository") + ".")

# ===================================================================== post-mastectomy RT
SUPREMO = E("SUPREMO (BIG 2-04 / MRC / EORTC; UK-led, international)", "chest wall RT vs no RT after mastectomy, intermediate risk", [
    "Randomised phase III. 1,607 women (808 chest wall irradiation [CWI], 799 no CWI), enrolled 2006-2013, about three quarters from the UK. Unilateral intermediate-risk "
    "disease after mastectomy: pT1-2N1, or pT2N0 with grade 3 and/or lymphovascular invasion; later amendments added T3N0 and patients given neoadjuvant chemotherapy. "
    "Margin 1 mm or more; level II axillary clearance required for N1. Chest wall only, no nodal RT, 40 Gy in 15 fractions to 50 Gy in 25; in the CWI arm 55% had "
    "43 Gy in 16, 28.5% 50 Gy in 25, 12.5% other. Primary endpoint 10-year overall survival (intention to treat).",
    "2025 -- Kunkler IH, Russell NS, Anderson N, et al. N Engl J Med 2025;393(18):1771-1783. " + doi("10.1056/NEJMoa2412225") + ", " + pm(41191939)
    + ". First presented at SABCS 2024. Median follow-up 9.6 years; 295 overall survival events.",
    ("Outcomes, CWI vs no CWI:", [
        "10-year OS 81.4% vs 81.9%; HR 1.04 (95% CI 0.82-1.30); p=0.80.",
        "10-year DFS 76.2% vs 75.5%; HR 0.97 (0.79-1.18). DMFS HR 1.06 (0.86-1.31); 10-year DMFS 78.2% vs 79.2% (ASCO Post).",
        "Chest wall recurrence 9 (1.1%) vs 20 (2.5%); HR 0.45 (0.20-0.99). Locoregional recurrence 22 (2.7%) vs 36 (4.5%); HR 0.61 (0.36-1.03).",
        "No differential effect by nodal status or age. In triple-negative disease CWI was associated with worse overall survival, HR 2.05 (1.05-4.02); the authors suggest small numbers may explain this.",
        "Observed 10-year survival (about 82%) was far above the 56% assumed at design, so the trial had less power than planned.",
    ]),
    "Toxicity: mild. Grade 2 or worse lung toxicity in 13 vs 5 patients (OR 2.59, 95% CI 0.97-8.12; under 2% overall); cardiac deaths 6 (0.7%) vs 8 (1%); "
    "lung cancer deaths 7 (0.9%) in each arm. Quality of life is to be published separately.",
    "Conclusion: CWI did not improve overall survival; there is no evidence to support continued routine CWI in most patients with intermediate-risk early breast cancer "
    "treated with mastectomy and contemporary systemic therapy.",
    "Note: the PMC copy gives 10-year DFS with CWI as 78.2% in the abstract and 76.2% in the results; 76.2% (results and accepted manuscript) is used here.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7618363"),
         ("accepted manuscript (White Rose)", "https://eprints.whiterose.ac.uk/id/eprint/234909/1/12225.R3_Kunkler-DLLmbh_main_manuscript_CLEAN.pdf"),
         ("ASCO Post", "https://ascopost.com/articles/2025/11-november/long-term-survival-with-vs-without-postmastectomy-chest-wall-irradiation-in-breast-cancer/")])

# ===================================================================== RT after neoadjuvant chemotherapy
B51 = E("NSABP B-51 / NRG-RTOG 1304", "regional nodal RT vs none for cN1 converted to ypN0 after neoadjuvant chemotherapy: 8-year update", [
    "Randomised phase III (design and 5-year NEJM 2025 report in the book above). RNI n=820 vs no RNI n=821. NCT01872975.",
    "2026 -- Mamounas EP, SABCS 2026, rapid-fire session RF8-2 (December 2026). Median follow-up 93.1 months (IQR 73.6-109.2); data cut 15 September 2026; 138 invasive breast cancer recurrence-free interval (IBCRFI) events.",
    ("8-year outcomes, RNI vs no RNI:", [
        "IBCRFI (primary endpoint) 90.9% vs 89.3%; HR 0.91 (95% CI 0.65-1.27); p=0.57.",
        "Isolated locoregional recurrence-free interval 98.4% vs 97.8%; HR 0.63 (0.28-1.44); p=0.27. Distant recurrence-free interval 92.2% vs 91.2%; HR 1.01 (0.70-1.45); p=0.97.",
        "DFS 83.8% vs 82.7%; HR 0.99 (0.76-1.28); p=0.91. OS 91.0% vs 91.7%; HR 1.18 (0.84-1.67); p=0.34.",
        "Regional recurrences 0 vs 9 (all in the no-RNI arm); local recurrences including DCIS 9 vs 5.",
    ]),
    "Exploratory subgroups: lumpectomy HR 1.25 (0.79-1.99) vs mastectomy HR 0.63 (0.38-1.04), p for interaction 0.046; ER/PR-negative HR 1.22 vs positive 0.68 "
    "(p for interaction 0.087); triple-negative HR 2.40 (1.10-5.21; 22 vs 9 events) vs 0.67-0.72 in other subtypes (p for interaction 0.026). The presenter cautioned that events were few.",
    "Toxicity: not given in the report read.",
    "Conclusion: after conversion to ypN0, RNI did not significantly improve IBCRFI or any other endpoint; the triple-negative signal is exploratory.",
], read=[("SABCS 2026 report (CancerNetwork)", "https://www.cancernetwork.com/view/regional-nodal-irradiation-yields-no-added-benefit-in-node-converted-breast-cancer")],
   tags=[CONG])

# ===================================================================== hypofractionated PMRT and locoregional RT
CHN_HYPO = E("CHN-HYPOPMRT (Cancer Hospital, Chinese Academy of Medical Sciences, Beijing)",
             "PMRT 43.5 Gy in 15 fractions vs 50 Gy in 25, chest wall and supraclavicular region (no IMN)", [
    "Randomised, non-inferiority, open-label, phase III, single centre, June 2008 to June 2016. Age 18-75, mastectomy with level I-II axillary dissection, 4 or more positive "
    "axillary nodes or T3-4. Chest wall plus supraclavicular/level III; internal mammary nodes not treated. Primary endpoint 5-year locoregional recurrence (LRR); "
    "non-inferiority margin 5% (HR below 1.883). 820 randomised (414 conventional, 406 hypofractionated); analysed 409 vs 401. NCT00793962.",
    ("2019 -- Wang SL, Fang H, Song YW, et al. Lancet Oncol 2019;20(3):352-360. " + doi("10.1016/S1470-2045(18)30813-1") + ", " + pm(30711522) + ". Median follow-up 58.5 months (IQR 39.2-81.8).", [
        "LRR events 29 vs 31. 5-year LRR 8.3% (90% CI 5.8-10.7) hypofractionated vs 8.1% (5.4-10.6) conventional; difference 0.2% (90% CI -3.0 to 2.6); HR 1.10 (90% CI 0.72-1.69); p&lt;0.0001 for non-inferiority.",
        "Grade 3 acute skin toxicity 3% (14/401) vs 8% (32/409), p&lt;0.0001; no significant differences in other acute or late toxicity.",
        "Conclusion: hypofractionated PMRT was non-inferior to conventional PMRT, with similar toxicity.",
    ]),
    ("2026 -- 10-year results: Sun GY, Chen SY, Tang Y, et al. ASTRO 2026 (Boston). Median follow-up 11.5 years; updated data for 734 of 810 patients (91%).", [
        "10-year LRR 12.0% (hypofractionated) vs 10.3%; HR 1.19 (95% CI 0.79-1.82). Updated 5-year HR 1.13 (90% CI 0.77-1.66).",
        "10-year local recurrence 3.1% vs 2.0% (HR 1.37, 0.57-3.25); regional 9.9% vs 8.8% (HR 1.25, 0.81-1.93); 76 of 97 LRR events were regional, mostly supraclavicular.",
        "10-year DFS 69.9% vs 65.2%; HR 0.87 (0.69-1.10); p=0.24. 10-year OS 77.5% vs 72.9%; HR 0.82 (0.63-1.08); p=0.16.",
        "Late toxicity: no grade 4-5 events and no brachial plexopathy. 10-year lymphoedema (conventional vs hypofractionated) grade 1 21% vs 20%, grade 2 5% vs 4%, "
        "grade 3 1% vs under 1% (p=0.974). Grade 1 lung fibrosis 20% (hypofractionated) vs 12% (conventional), p=0.008, all asymptomatic. "
        "Skin, shoulder, ischaemic heart disease and rib fracture rates similar.",
        "Conclusion (presenter): the long-term results support hypofractionated PMRT with nodal RT as a standard for high-risk patients.",
    ]),
], read=[("2019 abstract record (Epistemonikos)", "https://www.epistemonikos.org/en/documents/7d4c3f9b6412d16f16a63ad974379a6d75692c11"),
         ("ASTRO 2026 report (CancerNetwork)", "https://www.cancernetwork.com/view/hypofractionated-pmrt-shows-durable-10-year-control-in-high-risk-breast-cancer")],
   tags=["10-year results: " + CONG])

HYPOMAST = E("HypoMast-IMNI (Fudan University Shanghai Cancer Center)",
             "PMRT including internal mammary nodes, 42.56 Gy in 16 fractions vs 50 Gy in 25", [
    "Randomised, open-label, non-inferiority, phase III, single centre, September 2018 to July 2022. Women 18-70 after mastectomy with negative margins and axillary dissection, "
    "high risk: pT1-4N2-3 or T3-4N1, or T1-2N1 with a high-risk feature (age under 40, grade 3, lymphovascular invasion, HR-negative, HER2-positive). Neoadjuvant chemotherapy excluded. "
    "Chest wall, regional nodes and IMN; mostly simplified IMRT (90.5% vs 91.4%); deep-inspiration breath hold in 21.2% of left-sided patients. 1,494 randomised (747 each); "
    "analysed 1,429 (716 hypofractionated, 713 conventional). Primary endpoint LRR; non-inferiority margin not read. Adjuvant chemotherapy 99.9%. NCT03856372.",
    "2026 -- Wang X, Zhang X, Chen X, et al. J Clin Oncol, published online 19 October 2026. " + doi("10.1200/JCO-25-02843") + ". Median follow-up 58.1 months (range 15.0-84.7).",
    ("Outcomes, hypofractionated vs conventional:", [
        "LRR events 11 vs 15; 5-year LRR 1.7% (95% CI 0.9-2.9) vs 2.2% (1.3-3.5); HR 0.69 (0.32-1.51); p=0.017 for non-inferiority.",
        "5-year DMFS 92.3% vs 92.7%, HR 1.00 (0.68-1.47). 5-year breast cancer recurrence-free survival 91.8% vs 92.3%, HR 0.99 (0.69-1.45). "
        "5-year DFS 88.5% vs 89.4%, HR 1.05 (0.76-1.44). 5-year OS 95.1% vs 96.1%, HR 1.21 (0.72-2.01), p=0.476.",
    ]),
    "Toxicity: grade 3 acute skin toxicity 1.7% vs 12.2% (p&lt;0.001); grade 1-2 pruritus 26.7% vs 35.2%; grade 1-2 skin pain 7.7% vs 23.3%; late grade 1-2 hyperpigmentation "
    "21.8% vs 27.2%; grade 2 pneumonitis 2.0% vs 2.1%; grade 2 pulmonary fibrosis 1.3% in each arm; no grade 4 events, treatment-related deaths or ischaemic cardiac events. "
    "Lymphoedema, rib fracture, shoulder and brachial plexus outcomes comparable. In 133 patients with reconstruction, hypofractionation did not increase complications (figures not given).",
    "Conclusion: the 16-fraction schedule with IMN irradiation was non-inferior for locoregional control, with less acute skin toxicity; longer follow-up is needed for cardiac effects.",
], read=[("ASCO Post", "https://ascopost.com/news/november-2026/hypofractionated-postmastectomy-radiotherapy-with-internal-mammary-node-irradiation-demonstrates-noninferior-locoregional-control/"),
         ("CancerNetwork", "https://cancernetwork.com/view/16-fraction-pmrt-with-imn-irradiation-noninferior-in-high-risk-breast-cancer")],
   tags=[NEWS])

SKAGEN = E("DBCG Skagen Trial 1 (Danish Breast Cancer Group; 17 centres in Denmark, Norway, Belgium, Germany and others)",
           "locoregional RT 40 Gy in 15 fractions vs 50 Gy in 25", [
    "Randomised phase III, non-inferiority, 2015-2021. High-risk breast cancer with an indication for locoregional RT after breast-conserving surgery or mastectomy "
    "(including reconstruction; proportions not read). 2,963 consented; analysed 2,908 (50 Gy: 1,444; 40 Gy: 1,464); median age 57. Primary endpoint 3-year arm lymphoedema; "
    "non-inferiority margin 5 percentage points (10% assumed with standard fractionation).",
    "2026 -- Offersen BV, Alsner J, Hogsbjerg K, et al. J Clin Oncol, published 23 July 2026. " + doi("10.1200/JCO-25-02705")
    + ". Primary results first presented at ESTRO 2022. Median follow-up 4.1 years (lymphoedema) and 5.25 years (cancer outcomes).",
    "3-year arm lymphoedema 9.4% (50 Gy) vs 8.0% (40 Gy); OR 0.84 (95% CI 0.62-1.14); p=0.27, within the non-inferiority margin.",
    "Hypofractionated vs standard: locoregional recurrence HR 0.96 (0.62-1.51); distant recurrence HR 1.10 (0.89-1.37); breast cancer mortality HR 1.25 (0.93-1.66); "
    "all-cause mortality HR 1.08 (0.85-1.36). Other toxicity and reconstruction outcomes not read.",
    "Conclusion: 40 Gy in 15 fractions caused no more lymphoedema than 50 Gy in 25, with no differences in recurrence or mortality.",
], read=[("Medical Dialogues", "https://medicaldialogues.in/oncology/news/hypofractionated-radiotherapy-matches-standard-treatment-in-high-risk-breast-cancer-study-177025"),
         ("OncoDaily", "https://oncodaily.com/radiotherapy/radiotherapy-breast-cancer")],
   tags=[NEWS])

HYPOG01 = E("HypoG-01 (UNICANCER, France)", "locoregional RT 40 Gy in 15 fractions vs 50 Gy in 25", [
    "Randomised, open-label, non-inferiority, phase III, 29 French centres, September 2016 to March 2020. T1-3 N0-3 M0 with an indication for regional nodal RT; "
    "mastectomy 45.0% vs 45.1%; axillary clearance 82.2% in each arm. 1,265 randomised; per-protocol 1,221 (614 hypofractionated, 607 standard). Primary endpoint arm lymphoedema "
    "(increase in arm circumference of 10% or more); non-inferiority margin HR 1.545. NCT03127995.",
    ("2024 -- Rivera S, Ghodssighassemabadi R, Brion T, et al. ESMO 2024 Presidential Symposium, abstract 231O. Median follow-up 4.8 years.", [
        "275 arm lymphoedema events; HR 1.02 (90% CI 0.83-1.26); 5-year cumulative arm lymphoedema 33.3% vs 32.8% (p&lt;0.001 for non-inferiority).",
        "Secondary endpoints (not powered): locoregional recurrence-free survival HR 0.62 (95% CI 0.32-1.00); distant DFS HR 0.54 (0.31-0.96); breast cancer-specific survival HR 0.53 (0.30-0.94); OS HR 0.59 (0.37-0.93).",
        "Grade 3 or worse adverse events 12.7% vs 12.6%; serious adverse events 17 vs 15 (3 RT-related); cardiac disorders at 5 years 2% vs 1%; impaired shoulder range of motion 19.6% vs 20.7%.",
    ]),
    ("2026 -- Rivera S, et al. Lancet 2026 (DOI not read). Median follow-up 4.8 years (IQR 4.01-5.02).", [
        "Arm lymphoedema 143 (hypofractionated) vs 132 (standard) events; HR 1.02 (95% CI 0.79-1.31); p&lt;0.001 for non-inferiority. 3-year cumulative arm lymphoedema 23.4% (19.7-27.6) vs 22.2% (19.5-26.3).",
        "Grade 3 or worse adverse events 8% vs 13% as given in the news report of the paper; this differs from the ESMO 2024 figure (12.7% vs 12.6%) and has not been checked against the paper.",
        "Conclusion: 3-week locoregional RT was non-inferior to 5-week RT for arm lymphoedema and comparably safe for other late normal tissue effects.",
    ]),
], read=[("ESMO 2024 abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/locoregional-hypo-vs-normofractionated-rt-in-early-breast-cancer-5-years-results-of-the-hypog-01-phase-iii-unicancer-trial"),
         ("ESMO 2024 report (Targeted Oncology)", "https://targetedonc.com/view/hypofractionated-radiation-shows-comparable-lymphedema-risk-to-standard-therapy-in-early-breast-cancer"),
         ("Lancet 2026 report (ASCO Post)", "https://ascopost.com/news/march-2026/hypofractionated-locoregional-rt-in-early-breast-cancer/")],
   tags=["2026 figures: " + NEWS])

FF_NODAL = E("FAST-Forward randomised nodal sub-study (UK)", "axillary/nodal RT 26 Gy in 5 fractions or 27 Gy in 5 vs 40 Gy in 15", [
    "Randomised, non-inferiority, non-blinded sub-study within FAST-Forward, 50 UK centres. 469 patients with pT1-3 pN1-3a M0 needing axillary RT; median age 61. "
    "40 Gy in 15 (n=182) vs 26 Gy in 5 (n=183) vs 27 Gy in 5 (n=104; closed early). Primary endpoint patient-reported moderate or marked arm or hand swelling; "
    "non-inferiority margin 10%. ISRCTN19906132. The main trial is in the book on the " + wiki("Breast/Randomized", "Randomized") + " page.",
    "2023 -- 2-year results in the HTA monograph: Brunt AM, Haviland JS, Wheatley D, et al. Health Technol Assess 2023. " + doi("10.3310/WWBF1044")
    + ". No swelling at baseline 80% (40 Gy) vs 77% (26 Gy), and 73% vs 76% at 24 months; moderate or marked swelling at 24 months 10% vs 7%.",
    "2025 -- 5-year normal tissue effects: Brunt AM, Cafferty FH, Wheatley D, et al. Radiother Oncol 2025, article 110915 (DOI not read). Moderate or marked arm or hand swelling "
    "at 5 years 11/107 (10%) with 40 Gy vs 13/116 (11%) with 26 Gy; difference 1% (90% CI -6% to 8%); p=0.49 as given in the record. Other arm and shoulder symptoms similar; "
    "no brachial plexopathy. Conclusion: the 5-year patient-reported outcomes support the safety of 26 Gy in 5 fractions for patients needing axillary RT.",
    "2026 -- 5-year efficacy of the nodal sub-study, reported with the 10-year main trial: Brunt AM, et al. Lancet Oncol 2026. 466 eligible patients, median follow-up 7 years, "
    "32 locoregional recurrences in total (split by arm not read); the authors call efficacy reassuring but imprecise because of the sample size.",
], read=[("HTA monograph (White Rose)", "https://eprints.whiterose.ac.uk/id/eprint/205536/"),
         ("5-year normal tissue record (ICR)", "https://repository.icr.ac.uk/items/ea15c0cc-ecb4-4fca-bd41-d970097989f9"),
         ("Lancet Oncol 2026 report (ASCO Post)", "https://ascopost.com/articles/2026/06-june/long-term-outcomes-of-adjuvant-hypofractionated-radiotherapy-for-breast-cancer/")],
   tags=["Nodal efficacy by arm not read"])

MARTA = E("Marta meta-analysis (2022)", "moderately hypofractionated vs conventional post-operative RT, breast-conserving surgery and mastectomy", [
    "Systematic review and meta-analysis of 8 randomised trials, 12,139 patients.",
    "2022 -- Marta GN, Riera R, Pacheco RL, et al. Breast 2022;62:84-92. " + doi("10.1016/j.breast.2022.01.018") + ".",
    "Local recurrence HR 1.07 (95% CI 0.80-1.43), p=0.65 (5 trials); locoregional recurrence HR 0.97 (0.79-1.20), p=0.79 (5 trials); DFS HR 0.96 (0.76-1.16), p=0.67 (3 trials); "
    "OS HR 0.95 (0.83-1.09), p=0.47 (6 studies). Toxicity was not pooled and a nodal RT subgroup analysis was not possible. All trials were at high risk of bias (no blinding).",
    "Conclusion: moderate hypofractionation is at least as effective and safe as conventional fractionation. It predates the full reports of Skagen 1, HypoG-01, RT CHARM and HypoMast-IMNI.",
], read=[("full text (University of Florence)", "https://flore.unifi.it/retrieve/e398c381-fed1-179a-e053-3705fe0a4cff/2022_Marta%20et%20al_The%20Breast_Systematic%20Review%20Hypofractionation.pdf")])

# ===================================================================== PMRT with reconstruction
RTCHARM = E("RT CHARM (Alliance A221505; USA and Canada)", "hypofractionated PMRT 42.56 Gy in 16 fractions vs 50 Gy in 25 with breast reconstruction", [
    "Randomised, open-label, non-inferiority, phase III, 209 sites, February 2018 to August 2021. Unilateral pT3N0 or pT0-2 pN1-2 after mastectomy, planning or undergoing "
    "reconstruction; median age 46. Stratified by reconstruction timing (immediate or delayed) and type (autologous or implant only). Chest wall and regional nodes "
    "(IMN details not read). Primary endpoint 24-month reconstruction complication rate (unplanned readmission, reoperation, severe capsular contracture or reconstruction failure); "
    "non-inferiority margin 10%. 898 enrolled (449 per arm); 650 completed reconstruction during the study (59% implant alone, 41% autologous).",
    "2024 -- Poppe MM, Le-Rademacher J, Haffty BG Jr, et al. ASTRO 2024, abstract 1 (plenary). 2-year reconstruction complications 14% (hypofractionated) vs 12% (conventional), "
    "p=0.0004 for non-inferiority; 3-year recurrence 1.5% vs 2.3%; treatment-related side effects under 6% in either arm; complications 8.7% with autologous vs 15.5% with implant-only reconstruction (p=0.0043).",
    ("2026 -- Poppe M, et al. J Clin Oncol, published 12 October 2026. " + doi("10.1200/JCO-26-00474") + ". Median follow-up 3.9 years; 825 evaluable (422 hypofractionated, 403 conventional).", [
        "24-month reconstruction complications 12.3% (52/422) vs 10.2% (41/403); difference -2.1 percentage points (95% CI -6.5 to 2.2); p=0.0001 for non-inferiority. "
        "Reconstructed within 18 months of RT (n=631): 12.6% vs 10.4% (p=0.001 for non-inferiority).",
        "Delayed vs immediate reconstruction OR 2.96 (1.42-6.17; p=0.004) whatever the schedule; implant-only numerically higher than autologous (not significant).",
        "3-year locoregional recurrence-free survival 97.0% vs 96.2%; HR 1.01 (0.53-1.96); p=0.97. Cumulative locoregional recurrence 1.5% vs 2.2%.",
        "Toxicity: acute grade 3 or worse 5.0% vs 7.7% (p=0.11); acute grade 2 dermatitis 20% vs 42% (p&lt;0.0001); grade 3 dermatitis 1% vs 3% (p=0.048); no significant difference in late toxicity (rates not read).",
        "Conclusion: 16-fraction hypofractionated PMRT is safe and non-inferior to conventional PMRT in women having reconstruction.",
    ]),
    "The ASTRO 2024 and JCO 2026 complication rates differ because the evaluable populations differ.",
], read=[("ASTRO 2024 report (ASCO Post)", "https://ascopost.com/articles/2024/10-october/duration-of-postmastectomy-radiation-therapy-in-patients-planning-breast-reconstruction/"),
         ("ASCO Post 2025", "https://ascopost.com/articles/2025/06-june/hypofractionation-vs-conventional-fractionation-in-patients-with-breast-cancer-planning-breast-reconstruction/"),
         ("JCO 2026 report (ASCO Post)", "https://ascopost.com/news/october-2026/phase-iii-rt-charm-trial-supports-shorter-postmastectomy-radiation-therapy-after-breast-reconstruction/"),
         ("press release (EurekAlert)", "https://www.eurekalert.org/news-releases/1148634")],
   tags=["2026 figures: " + NEWS])

FABREC = E("FABREC (USA, 16 centres)", "hypofractionated PMRT 42.56 Gy in 16 fractions vs 50 Gy in 25 after immediate expander or implant reconstruction", [
    "Randomised trial. 400 women (199 hypofractionated, 201 conventional), mastectomy with immediate tissue expander or implant, stage 0-III, unilateral PMRT; "
    "March 2018 to November 2021; median age 47. Primary endpoint change in FACT-B physical well-being at 6 months. First presented at ASTRO 2023 (late-breaking abstract 05).",
    "2024 -- Wong JS, Uno H, Tramontano AC, et al. JAMA Oncol 2024;10(10):1370-1378. " + doi("10.1001/jamaoncol.2024.2652") + ", " + pm(39115975) + ". Median follow-up 40.4 months (range 15.4-63.0).",
    ("Outcomes:", [
        "Physical well-being, mean change at 6 months: 0.18 (95% CI -0.53 to 0.88) hypofractionated vs 0.05 (-0.63 to 0.74) conventional; difference 0.13 (-0.86 to 1.11); p=0.80 (330 evaluable).",
        "Age by arm interaction p=0.03; age 45 or under: 6-month score 23.6 vs 22.0 (p=0.047) and less bother from adverse effects (p=0.02).",
        "Recurrence (as treated): locoregional 1 vs 1; distant 11 vs 12; deaths 2 per arm.",
    ]),
    "Toxicity: chest wall toxic effects 20 vs 19; HR 1.02 (0.52-2.00); p=0.95. Treatment breaks 2.7% vs 7.7% (p=0.03); unpaid time off work 8.5% vs 16.9% (p=0.02).",
    "Conclusion: hypofractionation did not significantly improve the change in physical well-being compared with conventional fractionation.",
], read=[("JAMA Oncol 2024 report (ASCO Post)", "https://ascopost.com/articles/2024/08-august/hypofractionated-vs-conventionally-fractionated-radiation-after-implant-based-breast-reconstruction/"),
         ("ASTRO 2023 report (ASCO Post)", "https://ascopost.com/news/october-2023/hypofractionated-vs-conventionally-fractionated-postmastectomy-radiation-fabrec-trial/"),
         ("citation (MSK)", "https://synapse.mskcc.org/synapse/works/220261")])

# ===================================================================== links used in pointer lines
L_RL = "Breast/Regional_Lymphatics"
L_PM = "Breast/Post_mastectomy"
L_NAC = "Breast/Neoadjuvant_chemotherapy"
P_HYPO = wiki(L_PM + "#Hypofractionation", "Post mastectomy: Hypofractionation")
P_RECON = wiki(L_PM + "#Breast_Reconstruction", "Post mastectomy: Breast Reconstruction")
P_SUPREMO = wiki(L_PM + "#Node_positive_(1-3_LN+)_2", "Post mastectomy: Node positive (1-3 LN+)")
P_IMN = wiki(L_RL + "#Supraclavicular/Internal_Mammary", "Regional Lymphatics: Supraclavicular/Internal Mammary")
P_IMN2 = wiki(L_RL + "#Internal_mammary", "Regional Lymphatics: Internal mammary")
P_SLN = wiki(L_RL + "#SLN+:_completion_ALND_vs_no_further_dissection", "Regional Lymphatics: SLN+ completion ALND vs no further dissection")
P_OBS = wiki(L_RL + "#Surgery_vs._Observation", "Regional Lymphatics: Surgery vs. Observation")
P_SVR = wiki(L_RL + "#Surgery_vs_Radiotherapy", "Regional Lymphatics: Surgery vs Radiotherapy")
P_B51 = wiki(L_NAC, "Neoadjuvant chemotherapy")

# ===================================================================== Breast/Regional_Lymphatics
TOP_RL = HTML("top", f"""<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Regional nodal RT:</b> the EBCTCG 2023 meta-analysis (14,324 women, 16 trials) found that in trials started 1989-2008 nodal RT reduced breast cancer mortality (RR 0.87) and all-cause mortality (RR 0.90); trials started 1961-1978 showed no such gain and more non-breast-cancer deaths.</li>
<li><b>Internal mammary and medial supraclavicular RT:</b> at 20 years EORTC 22922/10925 found lower breast cancer mortality (18.6% vs 22.4%) but more deaths from other causes, and no overall survival difference (61.0% vs 61.8%; congress abstract). KROG 08-06 found no significant DFS gain from adding IMN RT (HR 0.80, 0.57-1.14). The non-randomised DBCG-IMN cohort reported better 15-year survival with IMN RT (60.1% vs 55.4%).</li>
<li><b>Completion axillary dissection:</b> SENOMAC (1-2 sentinel node macrometastases, about 36% mastectomy, most had nodal RT) found 5-year overall survival non-inferior without ALND (congress report). Ten-year reports of Z0011 and IBCSG 23-01 showed no loss of survival or DFS without ALND. The smaller SINODAR-ONE (889 patients, stopped early) and the second INSEMA randomisation (386 per protocol, underpowered; invasive DFS HR 1.69, 0.98-2.94) found no significant differences without ALND.</li>
<li><b>Axillary RT, or no axillary treatment:</b> at 10 years AMAROS found axillary recurrence 0.93% after ALND vs 1.82% after axillary RT (HR 1.71, 0.67-4.39) with less lymphoedema (5-year 24.5% vs 11.9%); OTOASOR found 2.0% vs 1.7% at 8 years. POSNOC (1-2 macrometastases; control arm mostly axillary RT) found 5-year axillary recurrence 1.7% without vs 0.6% with axillary treatment, missing non-inferiority per protocol (met in the intention-to-treat analysis), with less lymphoedema (13.5% vs 22.9%) and no significant difference in distant disease or survival (congress report).</li>
<li><b>Omitting sentinel node biopsy:</b> SOUND and INSEMA found no axillary surgery non-inferior to SLNB in small clinically node-negative tumours treated with breast-conserving surgery and RT. BOOG 2013-08 found 5-year regional recurrence 1.2% without vs 0.5% with SLNB, within its 5% margin (congress report).</li>
<li><b>Hypofractionated nodal RT:</b> HypoG-01, DBCG Skagen 1 and the FAST-Forward nodal sub-study found no more arm lymphoedema with 3-week (or 1-week) schedules; details are on {P_HYPO}.</li>
</ul>
<p>Details are in the boxes under "SLN+: completion ALND vs no further dissection", "Surgery vs Radiotherapy", "Surgery vs. Observation", "Randomized trials" and "Prospective (non-randomized) studies" below. RT after neoadjuvant chemotherapy (NSABP B-51) is on {P_B51}; post-mastectomy chest wall RT (SUPREMO) is on {P_SUPREMO}. The American Society of Breast Surgeons updated its resource guide on axillary management in February 2026. Results awaited: POTENTIAL (IMN RT), NAUTILUS, SERC, TAXIS and Alliance A011202. A grey tag marks congress-only or second-hand figures.</p>""")

add(L_RL, "Regional nodes: EBCTCG 2023 nodal RT meta-analysis; EORTC 22922 15- and 20-year reports; KROG 08-06; DBCG-IMN 15-year; "
          "Z0011 and IBCSG 23-01 10-year; SENOMAC, SINODAR-ONE, SOUND, INSEMA; AMAROS 10-year figures; OTOASOR 8-year",
    TOP_RL,
    S("after:SLN+:_completion_ALND_vs_no_further_dissection", "Newer randomised evidence: omitting completion axillary dissection",
      [Z0011, IBCSG2301, SENOMAC, SINODAR],
      intro="Z0011 and IBCSG 23-01 are in the book above with their earlier reports; these are their 10-year reports. "
            "POSNOC (systemic therapy alone vs added axillary treatment for 1-2 sentinel node macrometastases) and the second INSEMA randomisation are in the other box under this heading."),
    S("after:Surgery_vs_Radiotherapy", "Newer reports: axillary RT vs dissection", [OTOASOR], intro=AMAROS_NOTE),
    S("after:Surgery_vs._Observation", "Newer randomised evidence: sentinel node biopsy vs no axillary surgery", [SOUND, INSEMA],
      intro="BOOG 2013-08 (Netherlands) is in the other box under this heading. Awaited: NAUTILUS (Korea)."),
    S("after:Randomized_trials", "Newer reports: regional nodal RT", [EORTC22922, EBCTCG_RNI],
      intro="MA.20 is above with its 10-year report; no later MA.20 report was looked for in this update."),
    S("after:Randomized_trials_2", "Newer randomised evidence: internal mammary node irradiation", [KROG0806],
      intro="EORTC 22922/10925 15-year, 20-year and pN0-subset results are under " + P_IMN + " above. Awaited: POTENTIAL (China, PMRT with vs without IMN RT)."),
    S("after:Prospective_(non-randomized)_studies", "Newer report: DBCG-IMN", [DBCG_IMN]),
    HTML("after:RT_Technique", "<h4>Hypofractionated nodal RT</h4><p>Randomised trials of 40 Gy in 15 fractions (HypoG-01, DBCG Skagen Trial 1, CHN-HYPOPMRT), "
         "42.56 Gy in 16 with internal mammary nodes (HypoMast-IMNI) and 26 Gy in 5 (FAST-Forward nodal sub-study) vs 50 Gy in 25 are on " + P_HYPO + ".</p>"),
)

# ===================================================================== Breast/Post_mastectomy
TOP_PM = HTML("top", f"""<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Intermediate risk (SUPREMO):</b> chest wall RT after mastectomy for pT1-2N1 or high-risk pT2N0 disease did not improve 10-year overall survival (81.4% vs 81.9%); chest wall recurrence fell from 2.5% to 1.1%.</li>
<li><b>Hypofractionation:</b> CHN-HYPOPMRT (43.5 Gy in 15, 10-year congress data), HypoMast-IMNI (42.56 Gy in 16 including IMN), DBCG Skagen Trial 1 and HypoG-01 (40 Gy in 15) found hypofractionated PMRT or locoregional RT non-inferior to 50 Gy in 25, with less acute skin toxicity in the trials that reported it.</li>
<li><b>Reconstruction:</b> RT CHARM found 16-fraction PMRT non-inferior for 24-month reconstruction complications (12.3% vs 10.2%); FABREC found no difference in physical well-being at 6 months after implant reconstruction.</li>
<li><b>After neoadjuvant chemotherapy:</b> NSABP B-51, listed below as ongoing, has reported; at 8 years nodal RT did not improve outcomes for cN1 disease converted to ypN0 (congress report). See {P_B51}.</li>
<li><b>Nodal and internal mammary RT:</b> the EBCTCG 2023 nodal RT meta-analysis, EORTC 22922/10925 at 20 years, KROG 08-06 and DBCG-IMN at 15 years are on {wiki(L_RL, "Regional Lymphatics")}.</li>
</ul>
<p>Details are in the boxes under "Node positive (1-3 LN+)" (in Mastectomy +/- RT), "Hypofractionation" and "Breast Reconstruction" below. A grey tag marks congress-only or second-hand figures.</p>""")

add(L_PM, "Post-mastectomy RT: SUPREMO; hypofractionated PMRT and locoregional RT (CHN-HYPOPMRT, HypoMast-IMNI, DBCG Skagen 1, HypoG-01, FAST-Forward nodal, Marta meta-analysis); "
          "reconstruction (RT CHARM, FABREC); pointers to B-51, EORTC 22922, KROG 08-06, EBCTCG 2023",
    TOP_PM,
    HTML("after:PMRT_Target", "<p><b>Update:</b> SUPREMO (chest wall only, no nodal RT) has reported its 10-year results; see " + P_SUPREMO + " below.</p>"),
    HTML("after:Overall_2", "<p><b>Update:</b> SUPREMO, listed below under \"Ongoing studies\", was published in 2025 (N Engl J Med 2025;393(18):1771-1783): "
         "chest wall RT did not improve 10-year overall survival (81.4% vs 81.9%; HR 1.04, 0.82-1.30). Details under " + P_SUPREMO + ".</p>"),
    S("after:Node_positive_(1-3_LN+)_2", "Newer randomised evidence: intermediate-risk PMRT", [SUPREMO]),
    HTML("after:Internal_mammary_irradiation", "<p><b>Update:</b> EORTC 22922/10925, listed below as ongoing, has reported at 10, 15 and 20 years; at 20 years breast cancer "
         "mortality was lower with internal mammary and medial supraclavicular RT but overall survival was the same (congress abstract). These reports, KROG 08-06 "
         "(randomised, IMN RT added to nodal RT) and the 15-year DBCG-IMN cohort are on " + P_IMN + " and " + P_IMN2 + ".</p>"),
    HTML("after:Indications_for_radiotherapy_following_neoadjuvant_chemotherapy", "<p><b>Update:</b> NSABP B-51/RTOG 1304, described below as ongoing, was published "
         "in 2025 (N Engl J Med) and updated at SABCS 2026: at 8 years nodal RT did not significantly improve the invasive breast cancer recurrence-free interval "
         "(90.9% vs 89.3%; HR 0.91, 0.65-1.27; congress report). Details on " + P_B51 + ".</p>"),
    HTML("after:Meta-analysis", "<p><b>Update:</b> the EBCTCG 2023 individual patient data meta-analysis of regional nodal RT (14,324 women, 16 trials) is on "
         + wiki(L_RL + "#Supraclavicular/Internal_Mammary", "Regional Lymphatics") + ".</p>"),
    S("after:Hypofractionation", "Randomised trials of hypofractionated PMRT and locoregional RT",
      [CHN_HYPO, HYPOMAST, SKAGEN, HYPOG01, FF_NODAL, MARTA],
      intro="Skagen 1, HypoG-01 and the FAST-Forward nodal sub-study included patients after breast-conserving surgery as well as mastectomy. "
            "Hypofractionated PMRT with reconstruction (RT CHARM, FABREC) is under " + P_RECON + " below."),
    S("after:Breast_Reconstruction", "Randomised trials: PMRT fractionation with breast reconstruction", [RTCHARM, FABREC]),
)

# ===================================================================== Breast/Neoadjuvant_chemotherapy
TOP_NAC = HTML("top", f"""<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>cN1 converted to ypN0:</b> NSABP B-51 (5-year NEJM 2025 report below) was updated at SABCS 2026 with 8-year results: nodal RT did not improve the invasive breast cancer recurrence-free interval (90.9% vs 89.3%; HR 0.91, 0.65-1.27), DFS or overall survival. All 9 regional recurrences were in the no-RNI arm.</li>
<li>Exploratory B-51 subgroups suggested worse outcomes with nodal RT in triple-negative disease (HR 2.40, 22 vs 9 events) and a possible benefit after mastectomy (HR 0.63); the presenter cautioned that events were few.</li>
<li><b>Residual nodal disease:</b> Alliance A011202 (axillary dissection plus nodal RT vs nodal RT alone after a positive sentinel node following neoadjuvant chemotherapy) has completed accrual; results are awaited.</li>
</ul>
<p>The 8-year B-51 update is in the box under "cN+ =&gt; ypN0" below. PMRT trials that allowed neoadjuvant chemotherapy (SUPREMO, after an amendment) and hypofractionated PMRT trials are on {wiki(L_PM, "Post mastectomy")}; nodal RT in general is on {wiki(L_RL, "Regional Lymphatics")}.</p>""")

add(L_NAC, "Neoadjuvant chemotherapy: NSABP B-51 8-year update (SABCS 2026); A011202 awaited",
    TOP_NAC,
    S("after:cN+_=&gt;_ypN0", "Newer report: NSABP B-51 at 8 years", [B51]),
    HTML("after:ypN+", "<p><b>Awaited:</b> Alliance A011202 (axillary dissection plus nodal RT vs nodal RT alone for a positive sentinel node after neoadjuvant chemotherapy); "
         "no primary results were found up to December 2026. Read at: "
         + a("https://www.allianceforclinicaltrialsinoncology.org/clinical-trials/comparison-of-axillary-lymph-node-dissection-with-axillary-radiation-for-patients-with-node-positive-breast-cancer-treated-with-chemotherapy/", "Alliance trial page")
         + ".</p>"),
)

# ===================================================================== Breast/Randomized (pointer boxes only)
add("Breast/Randomized", "Pointers to hypofractionated PMRT and axillary trials (topic C)",
    HTML("after:Hypofractionated_PMRT", "<h4>Newer randomised trials of hypofractionated PMRT and locoregional RT</h4><ul>"
         "<li>CHN-HYPOPMRT (43.5 Gy in 15 vs 50 Gy in 25; 10-year congress update), HypoMast-IMNI (42.56 Gy in 16 including IMN), DBCG Skagen Trial 1 and HypoG-01 "
         "(40 Gy in 15 locoregional), the FAST-Forward nodal sub-study (26 Gy in 5) and the Marta 2022 meta-analysis: see " + P_HYPO + ".</li>"
         "<li>Hypofractionated PMRT with reconstruction, RT CHARM and FABREC: see " + P_RECON + ".</li></ul>"),
    HTML("after:Extent_of_surgical_dissection", "<h4>Newer randomised axillary surgery trials</h4><ul>"
         "<li>Omitting completion dissection: Z0011 and IBCSG 23-01 10-year reports, SENOMAC and SINODAR-ONE: see " + P_SLN + ".</li>"
         "<li>No axillary surgery vs sentinel node biopsy: SOUND and INSEMA: see " + P_OBS + ".</li></ul>"),
    HTML("after:ALND_vs._Axillary_RT", "<p><b>Newer reports:</b> AMAROS 10-year results (J Clin Oncol 2023) and OTOASOR: see " + P_SVR + ".</p>"),
)

# ===================================================================== Breast/RT_technique (pointer boxes only)
add("Breast/RT_technique", "Pointers to reconstruction (RT CHARM, FABREC) and internal mammary node trials (topic C)",
    HTML("after:Irradiation_after_breast_reconstruction", "<p><b>Newer randomised evidence:</b> RT CHARM (42.56 Gy in 16 vs 50 Gy in 25 with reconstruction; "
         "24-month complications 12.3% vs 10.2%, non-inferior) and FABREC (same schedules after implant reconstruction; no difference in physical well-being) "
         "are on " + P_RECON + ".</p>"),
    HTML("after:IMN_irradiation", "<p><b>Newer clinical evidence:</b> EORTC 22922/10925 at 15 and 20 years, KROG 08-06 and DBCG-IMN at 15 years are on "
         + P_IMN + " and " + P_IMN2 + ". HypoMast-IMNI (42.56 Gy in 16 including IMN) is on " + P_HYPO + ".</p>"),
)
