#!/usr/bin/env python3
"""Write the NeoRO update files for the germ cell chapter (pages: Germ_cell, Germ_cell/Extragonadal, Germ_cell/Guidelines),
21 December 2026.

Numbers were read at the sources in each entry's "Read at" line during the 21 December 2026 research session
(notes: /home/claude/work/notes/germ_A_guidelines.md and germ_B_evidence.md). Nothing here was added from memory.
PubMed pages were behind a bot check that day, so abstracts were read on PMC, repository copies or indexers, as named.

Scope: the CNS germ cell pages (CNS/Germinoma, CNS/NGGCT) were updated on 20-21 December 2026 by gen_cns_*.py, and the
Testis pages belong to the testis chapter. Germ cell tumours outside the testis have no randomised trial of radiotherapy,
so the green boxes hold the cross-site randomised trials of chemotherapy, the meta-analyses that exist (ovarian), and
the large pooled analyses, each tagged.

Run: python3 scripts/gen_germ_cell.py, then python3 scripts/build_site.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag, write  # noqa: E402,F401

D = "2026-12-21"

POOLED = "Pooled analysis, not randomised"
RETRO = "Retrospective series"
REG = "Registry analysis"
SA = "Single-arm prospective"
ABS = "Abstract only"
CONG = "Congress report only"
NORES = "No results yet"
NORCT = "No randomised trials included"
DIAG = "Prospective diagnostic study"


def P(pmid=None, doi_=None):
    out = []
    if doi_:
        out.append(doi(doi_))
    if pmid:
        out.append(pm(pmid))
    return ", ".join(out)


def refs(*items):
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def R(label, pmid=None, doi_=None):
    """A supporting paper in cyan, linked to PubMed when the PMID is known, else to its DOI."""
    if pmid:
        return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)
    return a(f"https://doi.org/{doi_}", label)


# ============================================================================================ shared entries
IGCCCG_SEM = E("IGCCCG Update Consortium, seminoma (Beyer 2021)", "prognosis of metastatic seminoma after cisplatin-etoposide chemotherapy, 1990-2013", [
    "Pooled trial and registry data from 30 institutions or groups (Australia, Europe, North America). 2,451 men (2,077 cohort, 374 trial); "
    "separate validation set of 764 treated up to March 2016.",
    "Beyer J, Collette L, Sauvé N, et al. Survival and New Prognosticators in Metastatic Seminoma: Results From the IGCCCG-Update Consortium. "
    "J Clin Oncol 2021;39(14):1553-1562. " + P(33729863, "10.1200/JCO.20.03292"),
    "Median follow-up for PFS 6.1 years.",
    "5-year PFS and OS: good prognosis 89% (95% CI 87-90) and 95% (94-96), against 82% and 86% in the 1997 classification; intermediate "
    "prognosis 79% (70-85) and 88% (80-93), against 67% and 72%.",
    "New factor: LDH above 2.5 times the upper limit of normal in 22.3% of good-prognosis patients. 3-year PFS 80% (75-84) vs 92% (90-94); "
    "3-year OS 92% (88-95) vs 97% (96-98). The PFS difference held in the validation set.",
    "Extragonadal primaries: 206 of 2,451 (8.4%; 136 retroperitoneal, 70 mediastinal). No survival figures are given by primary site; the "
    "authors report that an extragonadal primary added no significant prognostic information once LDH was counted.",
    "Authors' conclusion: the original IGCCCG classification \"retains its relevance\"; LDH above 2.5 times normal refines the good-prognosis group.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8099394"),
         ("appendix (UCL repository PDF)", "https://discovery-pp.ucl.ac.uk/10124779/1/jco.20.03292.pdf")], tags=[POOLED])

IGCCCG_NSGCT = E("IGCCCG Update Consortium, non-seminoma (Gillessen 2021)", "prognosis of metastatic non-seminoma after cisplatin-etoposide chemotherapy, 1990-2013", [
    "Pooled trial and registry data from 30 institutions or groups. 9,728 men; model built on 4,955 (3,543 training, 1,360 validation).",
    "Gillessen S, Sauvé N, Collette L, et al. Predicting Outcomes in Men With Metastatic Nonseminomatous Germ Cell Tumors (NSGCT): Results From "
    "the IGCCCG Update Consortium. J Clin Oncol 2021;39(14):1563-1574 (correction J Clin Oncol 2022;40(20):2283). " + P(33822655, "10.1200/JCO.20.03296"),
    "Median follow-up 6.4 years.",
    "5-year PFS (updated vs 1997): good 89% vs 90%, intermediate 75% vs 78%, poor 54% (52-56) vs 41%. 5-year OS: good 96% vs 92%, "
    "intermediate 89% vs 80%, poor 67% (65-69) vs 48%.",
    "New PFS model: non-pulmonary visceral metastases HR 6.61 (4.62-9.46); mediastinal primary HR 2.68 (2.04-3.53); lung metastases HR 1.62 "
    "(1.36-1.92); age HR 1.25 (1.15-1.36) per 10 years; LDH above 2.5 times normal HR 1.46 (1.18-1.81) without non-pulmonary visceral "
    "metastases. Online calculator at " + a("https://www.eortc.org/IGCCCG-Update", "eortc.org/IGCCCG-Update") + ".",
    "182 of the 4,955 had a mediastinal primary (3.7%); no separate survival figures are given for them, and all remain poor prognosis in the "
    "original classification.",
    "Authors' conclusion: the update model improves individual prognostication; the original classification remains the reference for treatment decisions.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8099402"),
         ("Table 3 (Bern repository PDF)", "https://boris.unibe.ch/159239/3/jco.20.03296.pdf")], tags=[POOLED])

MAGIC_RISK = E("MaGIC risk classification (Frazier)", "children and adolescents with extracranial GCT, stage II-IV, pooled UK and US trials", [
    "Pooled data from 7 COG and CCLG trials (1983-2009); 519 patients given platinum chemotherapy; cure model.",
    "Frazier AL, Hale JP, Rodriguez-Galindo C, et al. Revised Risk Classification for Pediatric Extracranial Germ Cell Tumors Based on 25 Years "
    "of Clinical Trial Data From the United Kingdom and United States. J Clin Oncol 33(2):195-201 (online 2014). " + P(25452439, "10.1200/JCO.2014.58.3369"),
    "Adverse factors (log-odds of cure): extragonadal vs testicular site -1.97, ovarian vs testicular -0.83 (site P<.001); age 11 or over -1.72 "
    "(P<.001); stage IV -1.02 (P=.001). Carboplatin-based (JEB) vs cisplatin-based (PEB) chemotherapy not significant (P=.25).",
    "Predicted long-term disease-free survival, age 11 or over: ovarian stage II-III 85% (77-91), ovarian stage IV 67% (49-80); extragonadal "
    "stage II-III 65% (48-78), extragonadal stage IV 40% (24-56). Under 11: ovarian stage IV 92% (83-96).",
    "Groups below 70% (age 11 or over with stage IV ovarian, or stage II-IV extragonadal disease) were defined as poor risk; this "
    "classification is the basis of risk stratification in current COG trials.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4279239")], tags=[POOLED])

# BEP vs VIP: the randomised evidence behind using VIP when bleomycin must be avoided (for example before mediastinal surgery)
NICHOLS = E("ECOG/SWOG/CALGB intergroup E3887 (Nichols 1998)", "BEP x4 vs VIP x4 in advanced disseminated GCT", [
    "Randomised phase III; 304 men, 286 evaluable for response.",
    "Nichols CR, Catalano PJ, Crawford ED, Vogelzang NJ, Einhorn LH, Loehrer PJ. Randomized comparison of cisplatin and etoposide and either "
    "bleomycin or ifosfamide in treatment of advanced disseminated germ cell tumors: an Eastern Cooperative Oncology Group, Southwest Oncology "
    "Group, and Cancer and Leukemia Group B Study. J Clin Oncol 1998;16(4):1287-1293. " + P(9552027, "10.1200/JCO.1998.16.4.1287"),
    "VIP vs BEP: complete response 37% vs 31%; favourable response 63% vs 60%; failure-free at 2 years 64% vs 60%; 2-year OS 74% vs 71%; "
    "none significant.",
    "Grade 3 or worse toxicity, mainly haematological and genitourinary, significantly higher with VIP.",
    "Authors' conclusion: \"Four courses of BEP remain the standard treatment for advanced disseminated germ cell tumors.\" No mediastinal "
    "subgroup is reported in the abstract.",
], read=[("abstract (indexer copy)", "https://data.zhenzhi.com/details/1/907100399"), ("SWOG record", "https://www.swog.org/node/59067")], tags=[ABS])

HINTON = E("Same intergroup trial, final analysis (Cancer 2003)", "BEP vs VIP, median follow-up 7.3 years", [
    "304 randomised 1987-1992; 283 reclassified by IGCCCG.",
    "Cisplatin, etoposide and either bleomycin or ifosfamide in the treatment of disseminated germ cell tumors: final analysis of an intergroup "
    "trial. Cancer, 2003 (published 16 April 2003). " + pm(12673712) + ". Authors, volume and pages could not be read.",
    "VIP vs BEP: PFS 64% vs 58%, OS 69% vs 67%. IGCCCG poor-risk subset: OS 62% vs 57%, PFS 56% vs 49%; not significant. More toxicity with VIP.",
    "Authors' conclusion: the two are comparable; VIP is an alternative for patients with underlying pulmonary disease, and BEP remains standard.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/12673712")], tags=[ABS])

# ================================================================================================ Germ_cell
GC_TOP = HTML("top", "<p>NeoRO additions for the germ cell chapter: the 2021 IGCCCG update (under Overview), the evidence for ovarian germ "
              "cell tumours and for salvage chemotherapy at any primary site (under Chapters), and current guidelines on the "
              + wiki("Germ_cell/Guidelines", "Guidelines page") + ". Mediastinal and retroperitoneal tumours are on the "
              + wiki("Germ_cell/Extragonadal", "Extragonadal page") + "; CNS germ cell tumours on the " + wiki("CNS/Germinoma", "Germinoma")
              + " and " + wiki("CNS/NGGCT", "NGGCT") + " pages. No randomised trial of radiotherapy exists for germ cell tumours outside "
              "the testis and CNS.</p>")

GC_PROG = S("after:Overview", "Prognostic classification: the 2021 IGCCCG update and the paediatric MaGIC model",
            [IGCCCG_SEM, IGCCCG_NSGCT, MAGIC_RISK],
            intro="The International Germ Cell Cancer Collaborative Group (IGCCCG) classification covers metastatic GCT at any primary site; "
                  "a mediastinal primary non-seminoma is poor prognosis in both the 1997 and the 2021 versions.")

COCHRANE = E("Cochrane review (Abdul Razak 2011)", "chemotherapy for malignant ovarian GCT in adults", [
    "Systematic review, searched to April 2010. Two studies, 32 women: one randomised trial (Sumi 2000, BAP vs BEP, 12 adults) and one "
    "retrospective cohort. No meta-analysis was possible.",
    "Abdul Razak AR, Li L, Bryant A, Diaz-Padilla I. Chemotherapy for malignant germ cell ovarian cancer in adult patients with early stage, "
    "advanced and recurrent disease. Cochrane Database Syst Rev 2011;(3):CD007584. " + P(21412906, "10.1002/14651858.CD007584.pub2"),
    "In the one trial, deaths at 5 years 1 of 8 vs 1 of 4, RR 0.50 (95% CI 0.04-6.08). GRADE quality low.",
    "Authors' conclusion: \"We found only low quality evidence on the use of chemotherapy in malignant germ cell tumours of the ovaries.\" "
    "No later update was found.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4171002")])

LI_MA = E("Meta-analysis, stage I immature teratoma (Li 2023)", "adjuvant chemotherapy vs surveillance in stage I pure ovarian immature teratoma", [
    "15 non-randomised studies (14 retrospective), 707 patients, searched to 15 December 2022.",
    "Li S, Wang Y, Zhang X, Zhang T, Yin M, Yang J. Cancers 2023;15(6):1741. " + doi("10.3390/cancers15061741"),
    "Recurrence 9.1% with surveillance vs 4.9% with chemotherapy, RR 0.74 (0.39-1.42), p=0.37. Mortality RR 0.31 (0.11-0.88), p=0.03.",
    "Adults: recurrence RR 0.17 (0.03-0.83), p=0.03. Children: RR 2.33 (0.29-18.74), p=0.43. Stage IA grade 2-3: RR 0.30 (0.06-1.57), p=0.15.",
    "Authors' conclusion: be cautious with surveillance beyond stage IA grade 1, especially in adults.",
], read=[("MDPI full text", "https://www.mdpi.com/2072-6694/15/6/1741/html")], tags=[NORCT])

HAN_MA = E("Meta-analysis, lymphadenectomy (Han 2022)", "lymphadenectomy vs none in malignant ovarian GCT", [
    "14 retrospective studies, 10,759 women.",
    "Han L, Chen Y, Liu Y, Zheng A, Chen H. Am J Cancer Res 2022;12(9):4458-4467. " + pm(36225634),
    "OS HR 0.82 (0.51-1.31), p=0.40; DFS HR 0.74 (0.56-0.97), p=0.03; more complications with lymphadenectomy (p=0.003).",
    "Authors' conclusion: lymphadenectomy should not be routine in children and young patients.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9548013")], tags=[NORCT])

SHAH = E("MaGIC dysgerminoma analysis (Shah 2018)", "carboplatin-based vs cisplatin-based chemotherapy in stage II-IV dysgerminoma, children to young adults", [
    "Pooled, non-randomised: six trials 1983-2009, 126 patients (56 carboplatin-based, 70 cisplatin-based). No patient received radiotherapy.",
    "Shah R, Xia C, Krailo M, et al. Is carboplatin-based chemotherapy as effective as cisplatin-based chemotherapy in the treatment of "
    "advanced-stage dysgerminoma in children, adolescents and young adults? Gynecol Oncol 2018;150(2):253-260. " + doi("10.1016/j.ygyno.2018.05.025"),
    "Median follow-up 10.3 years. 5-year EFS 94.1% and OS 96.6% overall; carboplatin 96.0% vs cisplatin 93.2%, HR 0.51 (0.10-2.65), p=0.42 "
    "(7 events in all).",
    "Authors' conclusion: the data support testing carboplatin-based regimens, now randomised in COG AGCT1531.",
], read=[("White Rose repository PDF", "https://eprints.whiterose.ac.uk/id/eprint/133116/3/Dygerminoma.pdf")], tags=[POOLED])

PASHANKAR = E("MaGIC immature teratoma analysis (Pashankar 2016)", "surgery alone vs adjuvant chemotherapy in pure ovarian immature teratoma", [
    "Four trials (INT 0106, GC2, GOG 0078, GOG 0090): 98 children (90 surgery alone) and 81 adults (all given chemotherapy).",
    "Pashankar F, Hale JP, Dang H, et al. Is Adjuvant Chemotherapy Indicated in Ovarian Immature Teratomas? A Combined Data Analysis From the "
    "Malignant Germ Cell Tumor International Collaborative. Cancer 2016;122(2):230-237. " + P(26485622, "10.1002/cncr.29732"),
    "5-year EFS and OS: children 91% (84-95) and 99% (93-100); adults 87% (77-93) and 93% (85-97). No relapse in grade 1 at any age; grade 3 "
    "relapsed in 21% of children and 20% of adults despite chemotherapy in the adults.",
    "Authors' conclusion: \"Adjuvant chemotherapy did not decrease relapses in the pediatric cohort; its role in adults remains unresolved.\"",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5134834")], tags=[POOLED])

BILLMIRE = E("COG AGCT0132 (Billmire 2014)", "surveillance after surgery for stage I ovarian GCT in girls", [
    "Prospective single arm, 25 girls (median age 12), 2003-2011.",
    "Billmire DF, Cullen JW, Rescorla FJ, et al. Surveillance After Initial Surgery for Pediatric and Adolescent Girls With Stage I Ovarian Germ "
    "Cell Tumors. J Clin Oncol 2014;32(5):465-470. " + P(24395845, "10.1200/JCO.2013.51.1006"),
    "Median follow-up 42 months. 4-year EFS 52% (31-69), OS 96% (74-99). 12 of 25 relapsed, all with rising AFP; 11 of 12 were salvaged.",
    "Authors' conclusion: \"Fifty percent of patients with stage I pediatric MOGCT can be spared chemotherapy.\"",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4876316")], tags=[SA])

AGCT1531 = E("COG AGCT1531", "surveillance for low risk; randomised carboplatin- vs cisplatin-based chemotherapy for standard risk (children to age 25)", [
    "Low risk (stage I, all sites including ovarian immature teratoma): active surveillance. Standard risk 1 (under 11): CEb vs PEb. Standard "
    "risk 2 (11 to under 25): BEC vs BEP.",
    "Still listed as recruiting or active; no results published or presented as of December 2026.",
], read=[("St Jude trial page", "https://www.stjude.org/care-treatment/clinical-trials/agct1531-germ-cell-tumors.html"),
         ("MaGIC trials page", "https://magicconsortium.com/magic-research/clinical-trials/")], tags=[NORES])

GC_OVARY = S("after:Chapters", "Ovarian germ cell tumours (no NeoRO page yet)",
             [COCHRANE, LI_MA, HAN_MA, SHAH, PASHANKAR, BILLMIRE, AGCT1531],
             intro="No randomised trial or meta-analysis has compared radiotherapy with chemotherapy in dysgerminoma, and no meta-analysis of "
                   "fertility-sparing surgery specific to ovarian GCT was found. Current pooled datasets contain no irradiated patients. "
                   "Guidelines (ESMO 2018, ESGO-SIOPE 2020, MaGIC 2024) are on the " + wiki("Germ_cell/Guidelines", "Guidelines page") + ".")

IT94 = E("IT-94 (Pico 2005)", "conventional salvage chemotherapy x4 vs x3 followed by one high-dose cycle (CarboPEC) with stem-cell support", [
    "Randomised phase III; 280 patients failing first-line platinum chemotherapy, 43 institutions in 11 countries, 1994-2001. Arm A: cisplatin, "
    "ifosfamide and etoposide (or vinblastine) x4. Arm B: the same x3, then high-dose carboplatin, etoposide and cyclophosphamide.",
    "Pico J-L, Rosti G, Kramar A, et al. A randomised trial of high-dose chemotherapy in the salvage treatment of patients failing first-line "
    "platinum chemotherapy for advanced germ cell tumours. Ann Oncol 2005;16(7):1152-1159. " + P(15928070, "10.1093/annonc/mdi228"),
    "Response (CR+PR) 56% in both arms. 3-year EFS 35% vs 42% (P=0.16); OS 53% (46-59), no difference. Toxic deaths 3% vs 7%. In complete "
    "responders, 3-year DFS 55% vs 75% in favour of high dose (P<0.04).",
    "Authors' conclusion: one high-dose cycle after three conventional cycles did not change outcome. Whether mediastinal primaries were "
    "included could not be read in the abstract.",
], read=[("abstract (Scilit)", "https://scilit.com/publications/53500e58aafe8caa3df87c17712a552c")], tags=[ABS])

TIGER = E("TIGER (Alliance A031102, EORTC, ICR-CTSU; NCT02375204)", "TIP x4 vs TI-CE (paclitaxel-ifosfamide, then high-dose carboplatin-etoposide x3) as first salvage", [
    "Randomised phase III, primary endpoint OS. Germ cell tumours of any primary site eligible, so extragonadal primaries were included.",
    "Accrual closed on 26 October 2022 with 420 patients. No results published or presented: the ICR page lists no presentations, and an EBMT "
    "registry paper (Tateo et al, ESMO Open 2026, " + doi("10.1016/j.esmoop.2026.108365") + ") still describes it as ongoing.",
], read=[("ICR-CTSU trial page", "https://www.icr.ac.uk/research-and-discoveries/centres-and-strategic-collaborations/clinical-trials-and-statistics-unit-icr-ctsu/detail/tiger"),
         ("EORTC announcement", "https://www.eortc.org/blog/2022/12/19/completion-of-patient-recruitment-tiger-study/")], tags=[NORES])

GC_SALV = S("after:Chapters", "Relapsed germ cell tumours, any primary site: randomised trials of high-dose chemotherapy", [IT94, TIGER])

GC_GL = HTML("after:Official_Guidelines", "<p>Current guidelines added on the " + wiki("Germ_cell/Guidelines", "Guidelines page") + ": "
             "EAU Testicular Cancer 2026, ESMO-EURACAN 2022 (testicular seminoma and non-seminoma), RCR dose fractionation (seminoma), the "
             "status of the ASCO 2010 marker guideline, ESMO 2018 and ESGO-SIOPE 2020 for ovarian germ cell tumours, the MaGIC 2024 "
             "consensus on ovarian immature teratoma, the third European consensus (2013), and the prospective microRNA-371a-3p study.</p>")

# =========================================================================================== Extragonadal
SEER_EG = E("SEER, mediastinal and retroperitoneal GCT (Am J Clin Oncol 2022)", "outcomes of extragonadal GCT, diagnoses 1975-2016", [
    "1,674 patients: 1,297 mediastinal (77.5%), 377 retroperitoneal (22.5%); non-seminoma 56.3%, seminoma 43.7%.",
    "Extragonadal Germ Cell Tumors of the Mediastinum and Retroperitoneum: A Surveillance, Epidemiology, and End Results-based Study. Am J Clin "
    "Oncol, online 2 December 2022. " + pm(36394133) + ". Authors, volume and DOI could not be read.",
    "Median follow-up 137 months. 10-year OS 57.4% (55-59.7); 10-year cause-specific survival 63% (60.6-65.2).",
    "Adverse on multivariable analysis: older age, mediastinal site, non-seminoma, distant disease. Mediastinal choriocarcinoma and embryonal "
    "carcinoma each had a median cause-specific survival of 12 months.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/36394133")], tags=[REG, ABS])

WINTER = E("Systematic review, extragonadal GCT (Winter 2022, German S3 guideline group)", "classification, diagnosis, treatment and follow-up", [
    "PRISMA review, Medline and Cochrane January 2010 to February 2021; nine studies, all retrospective; no meta-analysis.",
    "Winter C, Zengerling F, Busch J, et al. How to classify, diagnose, treat and follow-up extragonadal germ cell tumors? A systematic review of "
    "available evidence. World J Urol 2022;40(12):2863-2878. " + P(35554637, "10.1007/s00345-022-04009-z"),
    "Figures quoted in the review: 5-year survival 62% for retroperitoneal and 45% for mediastinal non-seminoma; mediastinal non-seminoma 5-year "
    "OS 50% if confined to the mediastinum vs 27% with spread beyond it; extragonadal seminoma 5-year PFS 87% and OS 90% in one series of 103.",
    "Authors' conclusions: classify and treat extragonadal seminoma by IGCCCG group whatever the site, and retroperitoneal seminoma of limited "
    "extent can be irradiated as for testicular stage IIA/B; all mediastinal non-seminoma is poor prognosis; retroperitoneal non-seminoma is "
    "treated like metastatic testicular disease; residual tumour resection after chemotherapy is standard; refer to experienced centres. The "
    "evidence is weak.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9712285")], tags=[NORCT])

EG_OVER = S("after:Overview", "Outcomes: pooled and population data since 2002",
            [IGCCCG_SEM, IGCCCG_NSGCT, SEER_EG, WINTER],
            intro="No randomised trial and no meta-analysis specific to extragonadal GCT exists. The international series of 635 patients "
                  "(1975-1996) in the original text under Treatment is still the reference dataset; the entries here add the 2021 IGCCCG update "
                  "and later population data.")

EG_DX = G("after:Overview", "Guideline recommendations: diagnosis and referral", [
    ("EAU 2026:", "\"Scrotal US is also recommended for all males with retroperitoneal or visceral masses\" (wording from the web chapter).", ""),
    ("Third European consensus 2013:", "extragonadal germ cell cancer \"should always be considered in young men with a retroperitoneal, "
     "supraclavicular or mediastinal mass\"; men with normal testes \"may or may not have a testicular biopsy\" (most panelists voted against "
     "biopsy when both testes are normal on examination and ultrasound).", "Panel vote"),
    ("ASCO 2010:", "\"measuring serum AFP, hCG, and LDH before chemotherapy begins for those with mediastinal or retroperitoneal NSGCTs\"; in "
     "medically unstable patients, \"substantially elevated serum AFP and/or hCG may be considered sufficient for diagnosis of GCT\".", ""),
    ("ESMO-EURACAN 2022:", "non-seminoma patients with CNS metastases or primary mediastinal tumours \"should always be treated at high-volume "
     "expert centres\".", "[II, A]"),
], "Full citations and read-at links are on the " + wiki("Germ_cell/Guidelines", "Guidelines page") + ". None of these guidelines has a "
   "section of its own on extragonadal GCT.")

KESLER = E("Indiana surgical series (Kesler 2021)", "surgery for primary mediastinal non-seminoma after cisplatin chemotherapy, 1982-2017", [
    "Retrospective, 255 operated patients. Median follow-up 26 months.",
    "Kesler KA, Stram AR, Timsina LR, Turrentine MW, Brown JW, Einhorn LH. Outcomes following surgery for primary mediastinal nonseminomatous "
    "germ cell tumors in the cisplatin era. J Thorac Cardiovasc Surg 2021;161(6):1947-1959.e1. " + doi("10.1016/j.jtcvs.2020.01.118"),
    "Postoperative ARDS in 10.9%, causing all 11 postoperative deaths (4.3%). ARDS after bleomycin-containing chemotherapy 25 of 169 (14.8%) "
    "vs 2 of 77 without bleomycin (2.6%; 70 of the 77 had VIP), p=0.004.",
    "Residual pathology: necrosis 25.0%, teratoma 34.4%, malignancy 39.8% (p<0.001 for survival). More than 50% viable malignancy: 2.3-fold "
    "risk of death (p=0.008). Raised postoperative markers adverse (p<0.001).",
    "Authors' conclusion: avoid bleomycin-containing chemotherapy before mediastinal surgery.",
    "Related congress abstract from the same centre (Ranganath, ASCO 2015, abstract 4538; 166 BEP vs 55 VIP): respiratory failure or "
    "pneumonia 22 vs 0 (p=0.004), postoperative deaths 11 vs 0 (p=0.05).",
], read=[("CORE repository PDF", "https://core.ac.uk/download/516412181.pdf"),
         ("ASCO 2015 abstract", "https://ace.asco.org/content/147865/abstract/109744")], tags=[RETRO])

EG_CHEMO = S("after:Treatment", "Primary mediastinal non-seminoma: BEP or VIP before surgery", [NICHOLS, HINTON, KESLER],
             intro="No trial has randomised patients with mediastinal primaries. The only randomised comparison of BEP with VIP (all primary "
                   "sites) found them equally effective, with more myelotoxicity from VIP; the case for VIP in mediastinal disease rests on "
                   "lung toxicity at later thoracic surgery in retrospective series.")

HUANG = E("SEER nomogram, primary mediastinal seminoma (Huang 2021)", "factors associated with survival, including radiotherapy", [
    "SEER 1988-2016, 476 patients (333 training, 143 validation). Treatment received: chemotherapy 85.5%, surgery 23.7%, radiotherapy 19.7%.",
    "Huang W, Luo J, Zhou X, Zhao Y, Zhang T, Ma X. Nomograms for Predicting Prognosis of Primary Mediastinal Seminoma: A Population-Based "
    "Study. 2021. " + doi("10.1155/2021/9048375") + " (journal and volume could not be read).",
    "5-year OS 70.4%, 10-year 68.4%; 5-year cause-specific survival 74.8%.",
    "Multivariable (training): no radiotherapy OS HR 1.11 (0.70-1.74), p=0.664; no chemotherapy HR 1.56 (0.90-2.68), p=0.112; no surgery "
    "HR 1.86, p=0.013. Age 40 or over, chemotherapy HR 0.20 (0.10-0.41), p<0.001.",
    "SEER does not record chemotherapy reliably, and these survival figures are well below the IGCCCG seminoma data.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8154308")], tags=[REG])

EG_SEM = S("after:Treatment", "Mediastinal seminoma and radiotherapy", [HUANG],
           intro="No randomised trial or meta-analysis has compared radiotherapy with chemotherapy for mediastinal or retroperitoneal seminoma. "
                 "In the 2002 international series, PFS was lower after initial radiotherapy alone than after chemotherapy, with OS 88% at "
                 "either site.")

EG_TX_GL = G("after:Treatment", "Guideline recommendations: treatment", [
    ("ESMO-EURACAN 2022:", "\"In case of contraindications against bleomycin, four cycles of VIP\" with G-CSF (for example, reduced lung "
     "capacity).", ""),
    ("EAU 2026:", "\"Four cycles of VIP including primary G-CSF prophylaxis should be applied in patients with contraindications to bleomycin.\" "
     "The text names primary mediastinal non-seminoma as a group with poor survival after standard-dose chemotherapy that may be considered "
     "for upfront intensified treatment (paraphrase).", ""),
    ("EAU 2026 and ESMO-EURACAN 2022:", "resect residual non-seminoma masses over 1 cm after chemotherapy with normal or normalising markers.",
     "Strong; [II, A]"),
    ("EAU 2026:", "bone metastases at diagnosis are \"associated with primary mediastinal disease\"; \"additional bone lesion radiotherapy can "
     "be considered but is of uncertain benefit\".", ""),
], "Neither ESMO 2022 nor EAU 2026 has a sentence linking bleomycin to mediastinal surgery; that advice comes from the surgical series above. "
   "Full citations are on the " + wiki("Germ_cell/Guidelines", "Guidelines page") + ".")

# ============================================================================================= Guidelines
ESMO_SRC = ("Oldenburg J, Berney DM, Bokemeyer C, et al. Testicular seminoma and non-seminoma: ESMO-EURACAN Clinical Practice Guideline for "
            "diagnosis, treatment and follow-up. Ann Oncol 2022;33(4):362-375. " + P(35065204, "10.1016/j.annonc.2022.01.002")
            + ". Read at: " + a("https://core.ac.uk/download/519051553.pdf", "accepted manuscript (CORE)")
            + "; the published version could not be opened.")
GL_ESMO = G("top", "Guideline recommendations: ESMO-EURACAN 2022, testicular seminoma and non-seminoma", [
    ("Risk:", "\"IGCCCG is recommended for stratification of metastatic patients\"; the 2022 table uses the 2021 IGCCCG update figures.", "[III, A]"),
    ("Markers:", "AFP, beta-hCG and LDH \"should be determined before and after orchiectomy and throughout follow-up\".", "[II, A]"),
    ("MicroRNA:", "miR-371a-3p \"cannot be recommended yet in routine clinical care\".", "[III, D]"),
    ("Stage I seminoma:", "\"Do not offer or apply RT as an adjuvant post-orchiectomy management option\".", "[II, D]"),
    ("Stage IIA seminoma:", "radiotherapy, 30 Gy in 2 Gy fractions to the para-aortic and ipsilateral iliac nodes, or 3 x BEP or 4 x EP "
     "(paraphrase).", "[II, A]"),
    ("Stage IIB seminoma unfit for chemotherapy:", "\"should receive para-aortic and ipsilateral iliac field RT up to 36 Gy in 2 Gy fractions\".", "[II, A]"),
    ("Residual seminoma:", "\"FDG-PET scan at least six weeks after completion of ChT is recommended for residual tumours >3 cm\".", "[III, B]"),
    ("Mediastinal and CNS disease:", "non-seminoma with CNS metastases or a primary mediastinal tumour \"should always be treated at high-volume "
     "expert centres\".", "[II, A]"),
], ESMO_SRC)

EAU_SRC = ("Heidenreich A (chair) et al. EAU Guidelines on Testicular Cancer, limited update March 2026. European Association of Urology. "
           "Summary: Patrikidou A, Cazzaniga W, Oing C, et al. European Association of Urology Guidelines on Testicular Cancer: Summary of the "
           "2026 Guidelines. Eur Urol 2026;90:163-174. " + doi("10.1016/j.eururo.2026.03.021") + ". Read at: "
           + a("https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Testicular-Cancer-2026.pdf", "full 2026 PDF")
           + "; " + a("https://uroweb.org/guidelines/testicular-cancer/chapter/disease-management", "uroweb chapters") + ".")
GL_EAU = G("top", "Guideline recommendations: EAU Testicular Cancer 2026", [
    ("Workup:", "\"Perform bilateral testicular ultrasound (US) in all patients with suspicion of TC\"; scrotal US is also recommended for males "
     "with retroperitoneal or visceral masses.", "Strong"),
    ("Markers:", "\"Measure serum tumour markers both before and after orchidectomy taking into account half-life kinetics.\" MicroRNA "
     "\"should be considered investigational\" (summary paper; no graded recommendation); it is not expressed in teratoma.", "Strong"),
    ("Stage I seminoma:", "\"Do not routinely perform adjuvant radiotherapy\"; reserve it (20 Gy) for highly selected patients.", "Strong"),
    ("Stage IIA/B seminoma:", "\"Offer cisplatin chemotherapy according to IGCCCG prognosis groups, or alternatively radiotherapy\"; "
     "\"Recommended radiation doses for stage IIA and IIB are 30Gy and 36Gy, respectively\"; 27 Gy for IIA had a higher relapse rate.", "Weak"),
    ("De-escalation:", "carboplatin then involved-node RT (SAKK 01/10: 30 Gy in 15 fractions for IIA, 36 Gy in 18 for IIB) and other "
     "de-escalation \"should only be considered in high volume specialised centres\"; such approaches \"lack the required level of evidence\" "
     "for routine use.", "Weak"),
    ("Residual seminoma:", "PET for masses over 3 cm not before two months after chemotherapy; \"A single positive PET-CT alone should not guide "
     "additional treatment decisions.\"", ""),
    ("GCNIS in a solitary testis:", "local radiotherapy 18-20 Gy in 2 Gy fractions should be considered (not a rated recommendation).", ""),
    ("Brain metastases:", "consolidation RT at relapse; \"stereotactic treatments offer superior outcomes\" (no dose or rating). Bone "
     "metastases (new 2026): radiotherapy \"of uncertain benefit\".", ""),
], EAU_SRC)

GL_RCR = G("top", "Dose fractionation: RCR 4th edition, seminoma", [
    ("Stage I, if adjuvant RT is used:", "\"20 Gy in 10 fractions over 2 weeks\" to the para-aortic nodes; single-agent carboplatin is the usual "
     "adjuvant treatment.", "Grade A"),
    ("GCNIS, solitary testis:", "\"18–20 Gy in 9–10 fractions over 2 weeks\".", "Grade B"),
    ("Stage IIA/IIB:", "para-aortic and ipsilateral iliac (dog-leg) field, \"30 Gy in 15 fractions over 3 weeks\"; a 5-6 Gy boost to enlarged "
     "nodes may be considered.", "Grade B"),
    ("Involved-node RT after carboplatin:", "IIA 30 Gy in 15 fractions; IIB \"36 Gy in 18 fractions over 3.5 weeks\".", "Grade B"),
], "The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition: Seminoma. Read at: "
   + a("https://www.rcr.ac.uk/media/lo2lt1e0/17-seminoma-radiotherapy-dose-fractionation-fourth-edition.pdf", "RCR PDF")
   + ". Mediastinal and other extragonadal seminoma are not covered.")

GL_ASCO = G("top", "ASCO 2010 serum tumour marker guideline: current status and extragonadal points", [
    ("Status:", "ASCO lists the guideline as \"Review in Progress\" (last updated 20 August 2024); it has not been withdrawn or replaced.", ""),
    ("Extragonadal:", "\"measuring serum AFP, hCG, and LDH before chemotherapy begins for those with mediastinal or retroperitoneal NSGCTs\".", ""),
    ("Unknown primary:", "\"recommends against using serum AFP and hCG assay results to guide treatment of patients with CUP\"; consider GCT "
     "chemotherapy for undifferentiated midline carcinoma (paraphrase).", ""),
    ("Seminoma:", "\"The Panel recommends against using STMs to monitor response or progression of seminomas during treatment\".", ""),
], "Gilligan TD, Seidenfeld J, Basch EM, et al. J Clin Oncol 2010;28(20):3388-3404 (" + pm(20530278) + "); summary Gilligan TD et al. "
   "J Oncol Pract 2010;6(4):199-202 (" + P(21037873, "10.1200/JOP.777010") + "). Read at: "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC2900872", "J Oncol Pract summary (PMC)") + "; "
   + a("https://ace.asco.org/guidelines/9506", "ASCO status page") + ". No formal evidence grades.")

GL_OVARY = G("top", "Guideline recommendations: ovarian germ cell tumours", [
    ("ESMO 2018, surgery:", "fertility-sparing surgery \"appears to be safe with excellent survival after long-term follow-up\"; nodal dissection "
     "only for abnormal nodes.", "[III, A]"),
    ("ESMO 2018, surveillance:", "\"Stage IA pure dysgerminoma should be treated with surgery only\"; stage IA grade 1 immature teratoma needs no "
     "adjuvant chemotherapy.", "[III, A]"),
    ("ESMO 2018, chemotherapy:", "\"three cycles of BEP for completely resected stage I disease and four cycles for those with more advanced disease\".", "[III, A]"),
    ("ESMO 2018, radiotherapy:", "for dysgerminoma \"its use is limited to selected cases because of the negative impact on fertility\" (no grade).", ""),
    ("ESGO-SIOPE 2020 (adolescents and young adults):", "active surveillance preferred for completely resected stage IA with normalising "
     "markers (C); restaging lymphadenectomy to be avoided (C); radiotherapy has no role in primary treatment, and \"In pure dysgerminoma, "
     "radiotherapy could also be discussed\" at relapse.", "Grade C"),
    ("MaGIC consensus 2024:", "\"close surveillance alone after surgery for all paediatric ovarian IT patients\"; adults: surgery and surveillance "
     "for all stage I immature teratoma, regardless of grade.", "Consensus"),
], "Ray-Coquard I, Morice P, Lorusso D, et al. Non-epithelial ovarian cancer: ESMO Clinical Practice Guidelines. Ann Oncol 2018;29(Suppl 4):iv1-iv18 "
   "(" + doi("10.1093/annonc/mdy001") + "; read in a copy of the published PDF). Sessa C, Schneider DT, Planchamp F, et al. ESGO-SIOPE "
   "guidelines for the management of adolescents and young adults with non-epithelial ovarian cancers. Lancet Oncol 2020;21(7):e360-e368 ("
   + P(32615119, "10.1016/S1470-2045(20)30091-7") + "; read in the " + a("https://guidelines.esgo.org/media/2020/05/ESGO-SIOPE_Ovarian_Cancer_in_Adolescents.pdf", "ESGO pocket guideline")
   + "). Pashankar F, Murray MJ, Gell J, et al. eClinicalMedicine 2024;69:102453 (" + P(38544795, "10.1016/j.eclinm.2024.102453") + "; "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10965411/", "PMC") + "). The GCIG consensus review (Brown J et al., Int J Gynecol Cancer "
   "2014;24(9 Suppl 3):S48-54, " + pm(25341580) + ") could be read as an abstract only.")

GL_OTHER = G("top", "Other consensus documents", [
    ("Third European consensus 2013:", "IIA seminoma: \"radiotherapy was still considered as an adequate treatment option\"; IIB: \"the majority of "
     "panelists favored chemotherapy with three cycles of BEP\"; VIP \"should be used instead of BEP\" when bleomycin is contraindicated; brain "
     "metastases at diagnosis: opinions divided on adding surgery or irradiation.", "Panel vote"),
    ("NCCN Testicular Cancer:", "link only; the latest version confirmed was the NCCN Guidelines Insights, Version 2.2025 (focus on seminoma). "
     + a("https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1468", "NCCN page (free login)") + ".", ""),
], "Beyer J, Albers P, Altena R, et al. Maintaining success, reducing treatment burden, focusing on survivorship: highlights from the third "
   "European consensus conference on diagnosis and treatment of germ-cell cancer. Ann Oncol 2013;24(4):878-888. "
   + P(23152360, "10.1093/annonc/mds579") + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3603440", "PMC")
   + ". Not read: the ESMO Consensus Conference 2018 (Honecker F et al., Ann Oncol 2018;29(8):1658-1686, " + pm(30113631)
   + ") and the ACR Appropriateness Criteria on testicular cancer staging (2021). No ASTRO or ESTRO statement on germ cell tumours was found.")

M371 = E("M371 test (Dieckmann 2019)", "serum microRNA-371a-3p as a marker of testicular GCT", [
    "Prospective, 37 centres in Germany, Austria, Switzerland, Hungary and Italy; 616 patients (359 seminoma, 257 non-seminoma) and 258 male controls.",
    "Dieckmann KP, Radtke A, Geczi L, et al. Serum Levels of MicroRNA-371a-3p (M371 Test) as a New Biomarker of Testicular Germ Cell Tumors: "
    "Results of a Prospective Multicentric Study. J Clin Oncol 2019;37(16):1412-1423. " + P(30875280, "10.1200/JCO.18.01480"),
    "Primary diagnosis: sensitivity 90.1%, specificity 94.0%, AUC 0.966, PPV 97.2%, NPV 82.7%. Classic markers had sensitivities below 50% in seminoma.",
    "Relapse: sensitivity 82.6%, specificity 96.1%, AUC 0.921. \"Teratoma did not express miR-371a-3p.\"",
    "Authors' conclusion: \"The M371 test outperforms the classic markers of GCT with both a sensitivity and a specificity greater than 90%.\" "
    "ESMO 2022 and EAU 2026 still regard it as not ready for routine use.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6544462")], tags=[DIAG])
GL_M371 = S("top", "Tumour markers: newer evidence", [M371])


def main():
    # boxes for one heading are inserted straight after it, so each heading's boxes are written in reverse display order
    write("Germ_cell", "Germ cell chapter: 2021 IGCCCG update and MaGIC risk model, ovarian GCT meta-analyses and pooled analyses, "
                       "randomised salvage trials (IT-94; TIGER without results), pointer to current guidelines",
          D, [GC_TOP, GC_PROG, GC_SALV, GC_OVARY, GC_GL])
    write("Germ_cell/Extragonadal", "Extragonadal GCT: IGCCCG 2021, SEER 2022, systematic review 2022, BEP vs VIP randomised trial, "
                                    "bleomycin and mediastinal surgery, mediastinal seminoma and RT, ESMO 2022 / EAU 2026 / ASCO / European consensus",
          D, [EG_DX, EG_OVER, EG_TX_GL, EG_SEM, EG_CHEMO])
    write("Germ_cell/Guidelines", "Germ cell guidelines: EAU 2026, ESMO-EURACAN 2022, RCR seminoma doses, ASCO 2010 marker status, ESMO 2018 "
                                  "and ESGO-SIOPE 2020 ovarian, MaGIC 2024, third European consensus, NCCN link, M371 microRNA study",
          D, [GL_EAU, GL_ESMO, GL_RCR, GL_ASCO, GL_OVARY, GL_OTHER, GL_M371])


if __name__ == "__main__":
    main()
