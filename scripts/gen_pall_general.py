#!/usr/bin/env python3
"""NeoRO update files for the palliative section index, Palliation Overview, RTOG palliative trials,
and two new NeoRO pages: Palliation/Oligometastases and Palliation/Guidelines (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (palliative sweep, notes A-D; second pass 22 December 2026, notes research2_R1-R4,
with corrections applied in place). Run: python3 scripts/gen_pall_general.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-22"

# ---------------------------------------------------------------- links
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")
GUIDE = wiki("Palliation/Guidelines", "Palliative RT guidelines")
DYSPH = wiki("Palliation/Dysphagia", "Dysphagia")
HEMO = wiki("Palliation/Hemostatic_radiotherapy", "Haemostatic radiotherapy")
VISC = wiki("Palliation/Visceral_pain", "Visceral pain")
BONE = wiki("Palliation/Bone_metastases", "Bone metastases")
MSCC = wiki("Palliation/Spinal_Cord_Compression", "Spinal cord compression")
SRS_SPINE = wiki("Spinal_radiosurgery", "Spinal radiosurgery")
BM_GUIDE = wiki("Palliation/Brain_Metastases/Guidelines", "Brain metastases guidelines")
BM_SRS = wiki("Palliation/Brain_Metastases/SRS", "Brain metastases: SRS")
BM_RAND = wiki("Palliation/Brain_Metastases/Randomized", "Brain metastases: randomised trials")
LUNG_G = wiki("Palliation/Lung_tumor/Guidelines", "Lung tumour palliation: guidelines")
LUNG_T = wiki("Palliation/Lung_tumor", "Lung tumour palliation")
LUNG_M = wiki("Palliation/Lung_metastases", "Lung metastases")
SVC = wiki("Palliation/SVC_Syndrome", "Superior vena cava syndrome")
HN = wiki("Head_%26_Neck/Palliation", "Head and neck palliation")
PELVIC = wiki("Palliation/Pelvic", "Pelvic palliation")
LIVER = wiki("Liver/Liver_Mets", "Liver metastases")
REIRR = wiki("Reirradiation", "Reirradiation")
OVERVIEW = wiki("Palliation/Palliation_Overview", "Palliation overview")
RTOG = wiki("Palliation/RTOG_Palliation", "RTOG palliative trials")
PROSTATE_OLIGO = wiki("Prostate/Advanced_disease", "Prostate: advanced disease")
NSCLC_PALL = wiki("NSCLC/Palliation", "NSCLC palliation")
ESOPH = wiki("Esophagus/Advanced_Stage", "Oesophagus: advanced stage")

LEPTO = wiki("Palliation/Leptomeningeal_metastases", "Leptomeningeal metastases")
HAEM = wiki("Palliation/Haematological_malignancies", "Haematological malignancies")
RTSYS = wiki("Palliation/Radiotherapy_with_systemic_therapy", "Radiotherapy with systemic therapy")
SKIN = wiki("Palliation/Skin_and_soft_tissue", "Skin and soft tissue")
OTHERMETS = wiki("Palliation/Other_metastatic_sites", "Other metastatic sites")
BM = wiki("Palliation/Brain_Metastases", "Brain metastases")

RCR_DRAFT = a("https://www.rcr.ac.uk/media/j0kjog3a/draft-palliative-radiotherapy-guidance.pdf", "consultation draft")

# ================================================================ general palliative RT evidence

PARK = E("Park 2017 (systematic review)", "palliative RT in the last 30 days of life", [
    "Systematic review of 18 studies; no pooled analysis.",
    "Park KR, Lee CG, Tseng YD, Liao JJ, Reddy S, Bruera E, Yennurajalingam S. Palliative radiation therapy in the last 30 days of life: a systematic review. Radiother Oncol 2017;125(2):193-199. "
    + doi("10.1016/j.radonc.2017.09.016") + ", " + pm(29050955) + ".",
    ("Findings:", [
        "Palliative RT in the last month of life was given to 5-10% of all cancer decedents and to 9-15.3% of patients receiving palliative RT.",
        "The most common regimen was 30 Gy in 10 fractions (36-90% of courses); single-fraction use ranged from 0% to 59%.",
        "ECOG 3-4 was associated with RT in the last 30 days and with shorter survival. 26% of patients who survived less than 1 month reported symptom palliation.",
    ]),
    "Conclusion: about 10% of cancer decedents get RT near the end of life, mostly 30 Gy in 10 fractions; the authors suggest more use of short or single-fraction courses, especially with poor performance status.",
], read=[("abstract (MD Anderson)", "https://mdanderson.elsevierpure.com/en/publications/palliative-radiation-therapy-in-the-last-30-days-of-life-a-system")],
   tags=["Systematic review", "Abstract only"])

KUTZKO = E("Kutzko 2022 (meta-analysis)", "expected 30-day mortality after palliative RT", [
    "Meta-analysis of 42 observational studies, 88,516 patients, 14 countries.",
    "Kutzko JH, Dadwal P, Holt T, Rahman MA, Zahir SF, Hickey B. Defining the expected 30-day mortality for patients undergoing palliative radiotherapy: a meta-analysis. Radiother Oncol 2022;168. "
    + doi("10.1016/j.radonc.2022.01.030") + ".",
    ("Outcomes:", [
        "Pooled 30-day mortality 16% (95% CI 14-18%; I2 98.8%); crude rate 21.4%.",
        "Exploratory subgroups: bone metastases 15% (12-18); brain metastases 20% (15-28); lung cancer 23%; inpatients 40% (36-45) vs outpatients 15% (12-19); ECOG 0-1 4% (3-6), ECOG 2 13% (11-17), ECOG 3-4 33% (21-47); incomplete course 55% (39-70).",
        "By number of fractions: 1 fraction 22% (15-30), 2-5 fractions 18% (10-31), 6-10 fractions 9% (4-19), more than 10 fractions 10% (4-20); the higher rate after single fractions reflects the choice of single fractions for frailer patients.",
        "US studies 25% (21-30); studies from 2016 onward 15% (13-18) vs before 2016 18% (13-23).",
    ]),
    "Conclusion: about 16% 30-day mortality may serve as a benchmark for palliative RT services; the subgroup data are exploratory and some tables are internally inconsistent.",
], read=[("full text (author manuscript, Cancer Alliance Queensland)", "https://cancerallianceqld.health.qld.gov.au/media/1990/defining-the-expected-30-day-mortality-for-patients-undergoing-palliative-radiotherapy-a-meta-analysis.pdf")],
   tags=["Meta-analysis", "Observational studies"])

WU = E("UCSF cohort (Wu 2019)", "palliative RT near the end of life", [
    "Retrospective single-institution cohort, 518 patients, 2012-2016. Wu SY, Singer L, Boreta L, Garcia MA, Fogh SE, Braunstein SE. Palliative radiotherapy near the end of life. BMC Palliat Care 2019. " + doi("10.1186/s12904-019-0415-8") + ".",
    "24% received RT within 30 days of death; median time from RT to death 74 days. 42% of those dying within 30 days did not complete RT vs 6% of the others. Fractionation: 1 fraction 17%, 5 fractions 32%, 10 fractions 34%.",
    "RT in the last 30 days was associated with lower KPS, liver metastases, inpatient status and higher Chow and TEACHH scores; hospice involvement 44% vs 71%. The authors found that TEACHH and Chow lack specificity for imminent death.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6431041")], tags=["Retrospective cohort", "Context, not level 1"])

GUAN = E("Queensland population cohort (Guan 2024)", "30-day mortality as a quality metric for palliative RT", [
    "Retrospective linked-data cohort of 22,501 patients who received palliative RT and died, Queensland, Australia, 2008-2017.",
    "Guan TL, Kutzko JH, Lunn DP, Dunn NAM, Burmeister BH, Dadwal P, Tran N, Holt TR. Utility of 30-day mortality as a quality metric for palliative radiation treatment: a population-based analysis from Queensland, Australia. J Med Imaging Radiat Oncol 2024. "
    + doi("10.1111/1754-9485.13633") + ".",
    "30-day mortality after palliative RT 22.2% (95% CI 21.7-22.8%), falling from about 25% to about 20% by 2017 (p=0.001). Associated factors: male sex (HR 1.20), 1 fraction (HR 2.97) or 2-5 fractions (HR 2.17) vs more than 5, and treatment in a private facility (HR 1.61).",
    "The authors compare their figure with the 16% international benchmark from the Kutzko 2022 meta-analysis above.",
], read=[("full text (Cancer Alliance Queensland)", "https://cancerallianceqld.health.qld.gov.au/media/5xele4o4/2024-utility-of-30-day-mortality-as-a-quality-metric-for-palliative-radiation-treatment-a.pdf")],
   tags=["Retrospective cohort", "Context, not level 1"])

GALIETTA = E("Galietta 2025 (narrative review)", "adoption of single-fraction palliative RT for bone metastases in low- and middle-income countries", [
    "Galietta E, Donati CM, Vadalà M, et al. (last author Morganti AG). Breaking barriers to better care: a narrative review on the adoption of single-fraction palliative radiotherapy for bone metastases in low- and middle-income countries. Palliat Med Rep 2025;6(1):122-128. " + doi("10.1089/pmr.2024.0085") + ".",
    "11 non-randomised studies from low- and middle-income countries: single fraction was the only option in 1, one option among others in 7 and absent in 3. In an African survey (Sharma 2008), 23% of centres used 8 Gy x1. Four randomised trials from these countries (Iran 2008, n=58; India 2012, n=64; Egypt 2015, n=100; India 2018, n=60) all found similar pain relief with single and multiple fractions.",
    "Barriers named: concern about retreatment, patient beliefs, outdated guidelines, training and habit.",
], read=[("full text (University of Bologna)", "https://cris.unibo.it/retrieve/handle/11585/1048869/c221b8be-9819-4f2c-ae9c-1b328baf3ebc/galietta-et-al-2025-breaking-barriers-to-better-care-a-narrative-review-on-the-adoption-of-single-fraction-palliative%20%281%29.pdf")],
   tags=["Narrative review", "Context, not level 1"])

PRAVIN = E("Pravin 2026 (meta-analysis)", "palliative RT for pain in children with cancer", [
    "Systematic review and meta-analysis of 7 retrospective observational studies (2003-2024); patients aged 21 or under with terminal cancer; 63 patients, 235 metastatic sites, 139 RT courses. Primary outcome: pain control; secondary: opioid reduction.",
    "Pravin RR, Sultana R, Longo M, Chua WYG, Rawlinson F, Chan MY. The role of palliative radiotherapy as adjuvant therapy for pain control in pediatric oncology patients: a systematic review and meta-analysis. J Palliat Med 2026 (online 28 June 2026; in press). " + doi("10.1177/10966218261463852") + ".",
    "Pooled pain reduction 77.9% (95% CI 71.2-84.6); opioid reduction 43.2% (31.8-54.7; 2 studies); pain reduction for bone lesions 80.0% (69.9-90.1).",
    "Conclusion (authors): the evidence is insufficient to show that palliative RT reduces pain in terminally ill children; it supports integrated symptom control, and more research is needed.",
], read=[("abstract (Cardiff University)", "https://orca.cardiff.ac.uk/id/eprint/188013/")],
   tags=["Meta-analysis of retrospective studies", "Abstract only"])

PAEDS_REVIEW = E("Narrative review 2024 (Ann Palliat Med)", "palliative and emergency RT for paediatric cancers", [
    "Little patients, big impacts: a narrative review of palliative and emergent radiotherapy for pediatric cancers. Ann Palliat Med 2024;13(2):355-372. " + pm(38247450) + " (authors not shown on the page read).",
    "Covers anaesthesia, effects on the developing child and logistics; the guiding principle is the lowest effective dose, chosen by histology and site (haematological, CNS, solid tumours). The authors call for prospective dose-fractionation data and patient- and caregiver-reported outcomes.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-38247450")], tags=["Narrative review", "Abstract only"])

ODONOVAN = E("O'Donovan and Morris 2020 (review)", "palliative RT in older adults", [
    "O'Donovan A, Morris L. Palliative radiation therapy in older adults with cancer: age-related considerations. Clin Oncol (R Coll Radiol) 2020;32(11):766-774. " + doi("10.1016/j.clon.2020.06.011") + ".",
    "Frailty (physiological reserve) should guide decisions, with a two-step approach: a brief screen, then a Comprehensive Geriatric Assessment. Positioning, immobilisation and dose may need adapting; courses should be as short as practical, travel burden counts, and single-fraction or hypofractionated schedules may suit. The authors note that RT is both under- and over-used in older adults.",
], read=[("abstract (BVB library record)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2422011025")], tags=["Narrative review", "Abstract only"])

PIRAS = E("Piras 2021 (systematic review)", "hypofractionated RT for older patients with head and neck cancer (mostly palliative series)", [
    "Piras A, Boldrini L, Menna S, et al. Hypofractionated radiotherapy in head and neck cancer elderly patients: a feasibility and safety systematic review for the clinician. Front Oncol 2021;11:761393. " + doi("10.3389/fonc.2021.761393") + ", " + pm(34868976) + ".",
    "17 small, mostly retrospective studies. Examples: 'quad shot' (Toya, n=34, median age 81) overall response 94%, symptom relief 77%, no grade 3 toxicity; Corry (n=30) objective response 53%; Porceddu (about 35 patients) response 80% with grade 3 toxicity 37%.",
    "Conclusion: hypofractionated RT seems a good option with acceptable disease control; heterogeneity prevents comparison. See " + HN + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8633531")], tags=["Systematic review", "Non-randomised studies"])

BONE_ENDPOINTS_2026 = E("International Bone Metastases Consensus, second update (2026)", "endpoints for palliative RT trials in bone metastases", [
    "Modified two-phase Delphi: 125 invited, 58 took part in phase I and 44 in phase II; consensus threshold 75%. Consensus on 38 of 49 statements (78%), 18 new or revised (the ASTRO 2025 abstract gave 37 of 48 and 16). Follows the 2002 consensus and its 2012 update.",
    "International consensus on palliative radiotherapy endpoints for future clinical trials in bone metastases: a second update. Radiother Oncol 2026;214:111300 (online 22 November 2025). Presented at ASTRO 2025 (abstract 3500) by Oldenburger ESA with 15 co-authors; author order of the journal paper and DOI not seen.",
    "Key points (ASTRO abstract): quality of life recommended for all trials; net pain relief and skeletal-related events added as endpoints; ESTRO-ACROP definitions of complicated and uncomplicated bone metastases; minimum baseline pain 2/10 on a 0-10 scale with a body diagram and oral morphine equivalents; conformal techniques allowed; pain flare assessed at 7-10 days; pain response at 1, 2 and 3 months; follow-up reduced after 6 months. Unresolved: the pre-treatment assessment window, the timing of the first assessment after RT (3 vs 7 days), and worst vs mean pain.",
    "Full entry on " + BONE + ".",
], read=[("abstract (UMC Utrecht)", "https://researchinformation.umcutrecht.nl/en/publications/international-consensus-on-palliative-radiotherapy-endpoints-for-/"),
         ("ASTRO 2025 abstract", "https://am25.astro.org/sessions/pqa-08-21641/international-consensus-on-palliative-radiotherapy-endpoints-for-bone-metastases-trials-secon-108340")],
   tags=["Consensus", "Not level 1"])

FABIAN = E("Fabian 2022 (systematic review)", "use and reporting of patient-reported outcomes in palliative RT trials", [
    "Fabian A, Domschikowski J, Letsch A, Schmalz C, Freitag-Wolf S, Dunst J, Krug D. Use and reporting of patient-reported outcomes in trials of palliative radiotherapy: a systematic review. JAMA Netw Open 2022. " + doi("10.1001/jamanetworkopen.2022.31930") + ".",
    "225 published trials (24,281 patients) and 67 ongoing registrations. Patient-reported outcomes were used in 52% (116/225): as primary endpoint in 20% and secondary in 31%. Mean adherence to CONSORT-PRO was 54.0% when the patient-reported outcome was primary and 36.7% when secondary; no trial cited CONSORT-PRO. Instruments: numeric or visual analogue scales (38 trials), EORTC QLQ-C30 (32), unvalidated trial-specific tools (25).",
    "Conclusion: patient-reported outcomes are used modestly and reported poorly; the authors call for trials with well-reported patient-reported primary endpoints.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9500555/")], tags=["Systematic review"])

ONEIL = E("O'Neil 2026 (modified Delphi)", "simulation-free palliative RT", [
    "O'Neil M, Tan VS, Schuler T, et al. (last author Palma DA). Clinical implementation of simulation-free palliative radiation therapy: consensus recommendations from a modified Delphi study. Adv Radiat Oncol 2026;11(4):101993. " + doi("10.1016/j.adro.2025.101993") + ".",
    "4 rounds, 11 experts from 8 institutions; consensus on 95% of statements. Suitable: palliative intent (100%); thoracic and lumbar spine and pelvis as first sites (100%); mediastinum, lung and abdomen (88.9%); low-dose conventional schedules 30 Gy in 10, 20 Gy in 5 and 8 Gy x1 (100%); not for SBRT or dose-escalated schedules. A diagnostic scan less than 72 hours old is preferred (100%), up to 2 weeks acceptable (77.8%); 3D imaging at the first fraction is required (100%).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12907222")], tags=["Expert consensus", "Not level 1"])

TAM = E("Tam 2024 (systematic review with graded recommendations)", "prognostic factors and tools for patients receiving palliative RT", [
    "MEDLINE, EMBASE and PubMed, January 2005 to December 2023; 57 papers; PRISMA, not registered; no meta-analysis because of heterogeneity; modified GRADE.",
    "Tam A, Scarpi E, Maltoni MC, Rossi R, Fairchild A, Dennis K, Vaska M, Kerba M. A systematic review of prognostic factors in patients with cancer receiving palliative radiotherapy: evidence-based recommendations. Cancers (Basel) 2024;16(9):1654. "
    + doi("10.3390/cancers16091654") + ", " + pm(38730606) + ".",
    "35 factors identified: patient factors (for example age, KPS/ECOG, ESAS symptoms, cachexia, sarcopenia, prior hospitalisations, Charlson index, opioid or steroid use, pleural effusion), disease and treatment factors (cancer type, systemic therapy, disease-free interval, progression, metastatic site) and laboratory factors (LDH, leukocytosis, anaemia, CRP).",
    ("Recommendations (each graded quality moderate, strength moderate):", [
        "Evidence-based prognostic factors may help guide palliative RT decisions.",
        "Some biological factors are relevant for specific diseases, but the evidence is limited.",
        "Published prognostic models and tools can inform the decision to prescribe palliative RT.",
        "Decisions on SBRT and re-irradiation can be guided by life-expectancy estimates; patients with longer predicted survival are better candidates.",
    ]),
    ("Scores reviewed:", [
        "Chow 3-item score (non-breast primary, metastases other than bone only, KPS under 60; C-statistic 0.63); Chow RPA (median survival 32, 23 and 11 weeks).",
        "TEACHH (Type of cancer, ECOG, Age, prior palliative Chemotherapy, prior Hospitalisations, Hepatic metastases): median survival 19.9, 5 and 1.7 months in 3 groups.",
        "Survival Prediction Score (Angelo 2014: ECOG 3-4, opioid use, low haemoglobin, steroid use, progressive disease outside the treated field) correctly identified 75% of courses given in the last 30 days of life.",
        "Other models: Westhoff (painful bone metastases) C 0.72; Gensheimer electronic-record model C 0.745; METSSS C 0.71; Bollen (spine) C 0.69.",
    ]),
    "Conclusion: tools should not be the only basis for prognosis; most were validated retrospectively.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11083084/")], tags=["Systematic review"])

TIPZO = E("TIPZO-RT (Netherlands; PRESENT+ cohort)", "offer of a hospital palliative care consultation vs usual care for patients referred for RT of symptomatic bone metastases", [
    "Randomised 1:1 within a cohort (Trials within Cohorts design); 246 patients planned. Primary endpoint: satisfaction with care (EORTC PATSAT-C33) at 4 weeks.",
    "van Oss A, van der Velden JM, Verkooijen HM, et al. PLoS One 2026. " + doi("10.1371/journal.pone.0349792") + " (protocol). Related registrations: NCT06805396 (same concept); NCT05351294 (early radiation oncology involvement alongside standard oncologic care; record not readable).",
    "NeoRO found no completed randomised trial of early specialist palliative care integration specifically in radiation oncology patients.",
], read=[("protocol record (Leiden University)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/4310497")], tags=["Protocol only / ongoing"])

ASCO_PC_SRC = ("From: Sanders JJ, Temin S, Ghoshal A, et al. Palliative care for patients with cancer: ASCO guideline update. J Clin Oncol 2024;42(19):2336-2357 ("
               + doi("10.1200/JCO.24.00542") + ", " + pm(38748941) + "). Read in the " + a("https://capc.org/documents/download/475", "recommendation table hosted by CAPC")
               + ", the " + a("https://synapse.mskcc.org/synapse/works/217344", "citation record") + " and an "
               + a("https://ascopost.com/articles/2024/08-august/asco-guideline-update-highlights-the-importance-of-early-integration-of-palliative-care-for-patients-with-cancer/", "ASCO Post report")
               + "; the JCO paper itself was not opened, so check the exact wording there. Labels are evidence quality / recommendation strength as given in the copy read. Summarised in NeoRO's words.")

ASCO_PC = G("after:General_review", "ASCO 2024: palliative care for patients with cancer (guideline update)", [
    ("Early referral", "Refer patients with advanced solid tumours and haematological malignancies to interdisciplinary specialist palliative care teams early in the disease course, alongside active treatment.", "Moderate / strong"),
    ("How care is delivered", "Palliative care for advanced cancer delivered by interdisciplinary teams with outpatient and inpatient consultation (intermediate / moderate, earlier ASCO method); provide palliative care services, which may include referral (intermediate / moderate).", ""),
    ("Unaddressed distress", "Cancer programmes should offer dedicated specialist palliative care to patients with unaddressed physical, psychosocial or spiritual distress.", "Low / weak"),
    ("Other groups", "Clinicians may refer family caregivers (low / weak); consider early specialist involvement for uncontrolled symptoms or quality-of-life concerns (low / weak); refer patients with haematological malignancies (moderate / weak); patients in early-phase trials may be referred (low / weak).", ""),
    ("Timing", "The update sets no specific time point from diagnosis for referral.", ""),
], ASCO_PC_SRC)

RAPID = HTML("after:General_review", """<h4>Rapid-access palliative RT clinics</h4>
<p>NeoRO found no randomised trial or meta-analysis of rapid-access palliative RT programmes; the evidence is a narrative review and single-centre cohorts.</p>
<ul>
<li><b>Narrative review (Dennis 2020):</b> Dennis K, Harris G, Kamel R, Barnes T, Balboni T, Fenton P, Rembielak A. Rapid access palliative radiotherapy programmes. Clin Oncol (R Coll Radiol) 2020;32(11):704-712, """ + doi("10.1016/j.clon.2020.08.002") + """. Such programmes improve access, support evidence-based short-course practice, serve vulnerable groups, and expand multidisciplinary roles, collaboration and education; no pooled figures. Read at: """ + a("https://eld.bl.uk/catalog/100112769920_0x000001", "abstract (British Library)") + """. <span class="neoro-tag">Narrative review</span></li>
<li><b>Odette Rapid Response Radiotherapy Program, Toronto:</b> 693 patients with uncomplicated bone metastases, 1999-2005; single fraction in 65% (mostly 8 Gy), multiple fractions in 35% (90% of these 20 Gy in 5); single-fraction use rose from 51% (1999) to 70-71% (2001-2004); pelvis vs spine adjusted OR 5.63. Citation details were not shown on the page read. Read at: """ + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7126631", "full text (PMC)") + """. <span class="neoro-tag">Retrospective cohort</span></li>
<li><b>St Luke's network, Ireland (O'Leary 2023):</b> Ir J Med Sci 2023, """ + doi("10.1007/s11845-023-03494-4") + """. In the rapid-access clinic (n=40), 67% had a single fraction (80% for bone), median time from consultation to RT start 2 days, 49% treated the same day; 30-day mortality 0% (35 treated) vs 15.8% in the general palliative RT cohort (n=645, 2018). Read at: """ + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10961263/", "full text (PMC)") + """. <span class="neoro-tag">Cohort</span></li>
</ul>""")

BERK_LINE = ("<b>Berk 2024</b> (meta-analysis of 27 mostly non-randomised studies, 1,318 patients; Cureus 2024, " + doi("10.7759/cureus.51925")
             + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10851327/", "full text (PMC)") + "): overall pain response 80.9% (95% CI 76.8-84.7), complete response 28.6% (21.5-36.2); treatment-related deaths 2.1% (28/1,318), 0.6% when upper hemibody doses of 8 Gy or more were excluded.")

SALAZAR86 = ("<b>RTOG 78-10 final report</b> (Salazar OM, Rubin P, Hendrickson FR, et al. Single-dose half-body irradiation for palliation of multiple bone metastases from solid tumors: final Radiation Therapy Oncology Group report. Cancer 1986; "
             + pm(2423225) + "; " + a("https://themednet.org/publications/single-dose-half-body-irradiation-for-palliation-of-multiple-bone-metastases-from-solid-tumors-final-radiation-therapy-oncology-group-report", "abstract (theMednet)")
             + "): pain relief 73% (complete 20%), about half of responders within 48 hours and 80% within 1 week; optimal doses 6 Gy upper and 8 Gy lower or mid hemibody, with more toxicity and no more benefit above these; no deaths among 168 treated patients.")


def overview():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>End of life:</b> a 2017 systematic review found that 5-10% of cancer decedents get palliative RT in the last month of life, most often 30 Gy in 10 fractions; a 2022 meta-analysis of 88,516 patients put 30-day mortality after palliative RT at 16%, rising to 33% with ECOG 3-4 and 40% in inpatients. A Queensland population cohort (2024) found 22.2%, falling over time (boxes under General review).</li>
<li><b>Prognosis:</b> a 2024 systematic review with graded recommendations supports using prognostic factors and published tools (Chow, TEACHH, Survival Prediction Score) to inform palliative RT and SBRT or re-irradiation decisions, but not as the only basis (box under the PaP score).</li>
<li><b>Palliative care:</b> the ASCO 2024 guideline recommends early referral to specialist palliative care for advanced cancer (strong). No completed randomised trial of palliative care integration in radiation oncology was found; TIPZO-RT is under way.</li>
<li><b>Children and frail older adults:</b> no randomised evidence exists; a 2026 meta-analysis of retrospective paediatric studies reported pain reduction in 77.9%, and reviews advise frailty assessment and the shortest practical courses for older adults.</li>
<li><b>Service and trial design:</b> rapid-access clinics and simulation-free RT rest on cohorts and expert consensus; a 2026 international consensus updated the endpoints for bone metastasis trials, and a 2022 review found patient-reported outcomes used in only half of palliative RT trials.</li>
<li><b>Hemibody RT:</b> meta-analyses now sit on """ + BONE + """; the guideline overview for all palliative sites is on """ + GUIDE + """.</li>
</ul>""")
    eol = S("after:General_review", "End of life: RT in the last 30 days", [PARK, KUTZKO, GUAN, WU],
            intro="Benchmarks for how often palliative RT is given near death and what 30-day mortality to expect.")
    pc = S("after:General_review", "Palliative care integration: trials", [TIPZO])
    special = S("after:General_review", "Children and frail older adults", [PRAVIN, PAEDS_REVIEW, ODONOVAN, PIRAS],
                intro="NeoRO found no randomised trial or meta-analysis of randomised trials of palliative RT in children or in frail older adults; the evidence is reviews of non-randomised series.")
    service = S("after:General_review", "Service models, single-fraction uptake and trial endpoints", [ONEIL, GALIETTA, BONE_ENDPOINTS_2026, FABIAN],
                intro="Context for how palliative RT is delivered and studied; none of these is level 1 evidence.")
    prog = S("after:Palliative_Prognostic_(PaP)_Score", "Prognostic factors and tools in palliative RT", [TAM],
             intro="The PaP score below was built for terminally ill patients in general; this review covers tools developed in palliative RT populations.")
    hbi = HTML("after:Hemibody_Irradiation", "<p><b>Newer evidence on hemibody irradiation</b> (meta-analyses and the modern-technique review) is summarised on the " + BONE
               + " page. In brief: " + BERK_LINE + "</p><p>" + SALAZAR86 + " See also " + RTOG + ".</p>")
    # Same-anchor boxes appear in reverse order of listing, so the list is bottom-up.
    write("Palliation/Palliation_Overview",
          "Palliation overview: Park 2017 (RT in last 30 days), Kutzko 2022 30-day mortality meta-analysis, Guan 2024 Queensland cohort, UCSF cohort, Tam 2024 prognostic tools review, rapid-access clinics, ASCO 2024 palliative care guideline, TIPZO-RT protocol; children and older adults (Pravin 2026 meta-analysis, 2024 paediatric review, O'Donovan 2020, Piras 2021); O'Neil 2026 simulation-free consensus, Galietta 2025, bone metastases endpoint consensus 2026, Fabian 2022 PRO review; hemibody (Berk 2024, RTOG 78-10 final report)",
          D, [top, pc, ASCO_PC, RAPID, service, special, eol, prog, hbi])


# ================================================================ RTOG / NRG palliative trials

R7402 = E("RTOG 74-02", "five dose-fractionation schedules for painful bone metastases", [
    "Randomised; 759 patients (per the Blitzer reanalysis) to 2.7 Gy x15 (40.5 Gy), 3 Gy x10 (30 Gy), 3 Gy x5 (15 Gy), 4 Gy x5 (20 Gy) or 5 Gy x5 (25 Gy). The solitary vs multiple metastasis strata were not read.",
    "Tong D, Gillick L, Hendrickson FR. The palliation of symptomatic osseous metastases: final results of the study by the Radiation Therapy Oncology Group. Cancer 1982;50(5):893-899. " + pm(6178497) + ".",
    "Outcomes (Tong): about 90% had some pain relief and 54% eventual complete relief; initial pain score and primary site were prognostic; low-dose short-course schedules were as effective as protracted ones.",
    "Reanalysis: Blitzer PH. Reanalysis of the RTOG study of the palliation of symptomatic osseous metastasis. Cancer 1985;55(7):1468-1472. " + pm(2579716) + ". With logistic regression and complete combined relief (no pain and no narcotics) as the endpoint, the number of fractions was significantly associated with complete combined relief, and the author concluded that protracted schedules were more effective.",
], read=[("abstract (Tong 1982, Scilit)", "https://www.scilit.com/publications/52a8e92d27e526d34e36c77c6000aba9"), ("abstract (Blitzer 1985, Scilit)", "https://www.scilit.com/publications/230ec36936ca7fd60ba3ac4ce257d3c9")],
   tags=["Abstract only"])

R7810 = E("RTOG 78-10 (final report)", "single-dose half-body irradiation, dose escalation", [
    "Prospective dose escalation, not randomised. Salazar OM, Rubin P, Hendrickson FR, et al. Single-dose half-body irradiation for palliation of multiple bone metastases from solid tumors: final Radiation Therapy Oncology Group report. Cancer 1986. " + pm(2423225) + ". The preliminary report (Salazar 1981) is on " + OVERVIEW + ".",
    "Pain relief 73% (complete 20%; more than 50% relief in over two-thirds); about 50% of responders within 48 hours and 80% within 1 week; relief lasted without retreatment for at least half of the remaining life.",
    "Optimal doses 6 Gy upper hemibody and 8 Gy lower or mid hemibody; higher doses added toxicity without benefit. No deaths among 168 treated patients. Breast and prostate cancer did best: more than 80% relief, 30% complete.",
], read=[("abstract (theMednet)", "https://themednet.org/publications/single-dose-half-body-irradiation-for-palliation-of-multiple-bone-metastases-from-solid-tumors-final-radiation-therapy-oncology-group-report")],
   tags=["Not randomised", "Abstract only"])

R8206 = E("RTOG 82-06", "local field RT 30 Gy in 10 fractions with or without single-dose hemibody irradiation (8 Gy)", [
    "Phase III, 499 patients. Poulter CA, et al. Int J Radiat Oncol Biol Phys 1992;23(1):207-214. " + pm(1374061) + ".",
    "1-year retreatment 60% with hemibody RT vs 76% without; 1-year new disease 35% vs 46%. Fuller details are in the wikibook text on " + OVERVIEW + "; NeoRO did not re-read the paper in December 2026.",
])

R8502 = E("RTOG 85-02", "multiple daily fraction palliation (3.7 Gy twice daily, the 'quad shot' type) for advanced pelvic malignancies: late effects", [
    "Late effect of multiple daily fraction palliation schedule for advanced pelvic malignancies (RTOG 8502). Int J Radiat Oncol Biol Phys 1994;29(5) (Spanos WJ et al.; authors and pages not shown on the page read).",
    "193 patients evaluable for late toxicity. No late toxicity with less than 30 Gy (fewer than 3 courses). Grade 3 or worse late toxicity in 11/193 (6%: 9 grade 3, 1 grade 4, 1 grade 5); actuarial grade 3-5 rate plateaued at 6.9% at 18 months; grade 4-5 2.0% at 12 months. A 2-week vs 4-week rest between courses made no difference (p=0.47).",
    "The authors contrast this with 49% late complications after 10 Gy x3 in RTOG 79-05. See also " + PELVIC + ".",
], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/68506-late-effect-multiple-daily-fraction-palliation-schedule-advanced-pelvic-malignancies-rtog")],
   tags=["Abstract only"])

R9714 = E("RTOG 97-14", "8 Gy x1 vs 30 Gy in 10 fractions for painful bone metastases from breast or prostate cancer", [
    "Phase III; 898 patients (455 vs 443); breast or prostate primary, 1-3 painful bone metastasis sites, moderate to severe pain. Primary endpoint: pain and narcotic relief at 3 months.",
    "Hartsell WF, Scott CB, Bruner DW, Scarantino CW, Ivker RA, Roach M 3rd, Suh JH, Demas WF, Movsas B, Petersen IA, Konski AA, Cleeland CS, Janjan NA, DeSilvio M. Randomized trial of short- versus long-course radiotherapy for palliation of painful bone metastases. J Natl Cancer Inst 2005;97(11):798-804. "
    + doi("10.1093/jnci/dji139") + ", " + pm(15928300) + ". NCT00003162.",
    ("Outcomes:", [
        "Overall response 66%; complete response 15% vs 18%, partial response 50% vs 48% (p=0.6); 33% narcotic-free at 3 months.",
        "Acute grade 2-4 toxicity 10% vs 17% (difference 7%, 95% CI 3-12%, p=0.002); late toxicity 4% in both arms; pathological fracture 5% vs 4%; retreatment 18% vs 9% (p<0.001).",
    ]),
    "Vertebral subset (Howell DD, James JL, Hartsell WF, et al. Cancer 2013;119(4):888-896, " + doi("10.1002/cncr.27616") + "): 235 patients with painful vertebral metastases; 3-month pain response 70% vs 62% (p=0.59); acute grade 2-4 toxicity 10% vs 20% (p=0.01); retreatment at 3 years 15% vs 5% (p=0.01); no myelopathy; median survival 9.3 vs 10.6 months (p=0.51).",
], read=[("abstract (Mayo Clinic)", "https://mayoclinic.elsevierpure.com/en/publications/randomized-trial-of-short-versus-long-course-radiotherapy-for-pal"),
         ("authors and PMID (UCSF)", "https://cancer.ucsf.edu/node/213621"),
         ("vertebral subset, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5746185"),
         ("vertebral subset record (Penn State)", "https://pure.psu.edu/en/publications/single-fraction-radiotherapy-versus-multifraction-radiotherapy-fo/")])

R8822 = E("RTOG 88-22", "fractionated hemibody irradiation, phase I/II", [
    "Listed in the wikibook table below; NeoRO could not find the publication details in December 2026.",
])

R0631 = E("NRG Oncology/RTOG 0631", "spine SRS 16-18 Gy x1 vs 8 Gy x1", [
    "Phase 3: SRS was not better than 8 Gy x1 for pain at 3 months (41.3% vs 60.5%). Summarised in full on " + SRS_SPINE + ".",
])

BR002_SHORT = E("NRG-BR002", "first-line systemic therapy with or without SBRT or surgical ablation of all metastases, oligometastatic breast cancer", [
    "Randomised phase II portion of a phase II/III trial, 125 analysed (65 systemic therapy alone, 60 systemic therapy plus ablation; 93% of ablations by SBRT). Chmura SJ, et al. J Clin Oncol 2026, " + doi("10.1200/JCO-26-00201") + ". No improvement in progression-free survival (extended analysis HR 0.93, 0.60-1.44) or overall survival (HR 0.94, 0.56-1.60); the phase III part was not opened. Full entry on " + OLIGO + ".",
], tags=["Randomised phase II", "News reports of the journal paper"])

LU002_SHORT = E("NRG-LU002", "maintenance systemic therapy with or without local consolidative therapy, oligometastatic NSCLC", [
    "Phase II portion of a phase II/III trial, 215 eligible (134 local therapy, 81 maintenance alone). Iyengar P, Hu C, Gomez D, et al. J Clin Oncol 2026, " + doi("10.1200/JCO-25-02395") + ". 2-year progression-free survival 40.1% vs 35.9%, HR 0.93 (0.65-1.31), above the 0.83 threshold, so the trial did not continue to phase III; overall survival HR 1.05 (0.70-1.56); more grade 3 or worse pneumonitis with local therapy (10% vs 1%). Full entry on " + OLIGO + ".",
], tags=["Randomised phase II", "News report of the journal paper"])

PREEMPT = E("NRG-CC014 PREEMPT (NCT06745024)", "RT plus usual care vs usual care for high-risk asymptomatic bone metastases", [
    "Pragmatic phase III through NCORP. RT given in a single day or up to 5 fractions (SBRT or conventional); stratified by bone-modifying agent use and histology (breast or prostate vs other). High risk by location (hip, shoulder, long bones, certain spinal levels) or size of 2 cm or more. Primary endpoint: skeletal-related events, excluding RT for pain alone.",
    "PI Erin Gillespie, co-PI Jonathan Yang. Activated about May 2025; the NCI page (December 2026) lists it as active, not recruiting. See " + BONE + " for the MSKCC randomised trial it builds on.",
], read=[("NRG Oncology news", "https://www.nrgoncology.org/Home/News/Post/nrg-cc014-the-preempt-study/"), ("NCI trial record", "https://www.prevention.cancer.gov/clinical-trials/clinical-trials-search/nct06745024")],
   tags=["Protocol only / ongoing"])

BRAIN_XREF = E("RTOG 95-08 and NRG-CC009 (brain metastases)", "WBRT with or without SRS boost; SRS vs hippocampal-avoidance WBRT for small cell lung cancer brain metastases", [
    "Summarised on " + BM_SRS + " and " + BM_RAND + " (updated 2026-12-21), with the other RTOG/NRG brain metastasis trials.",
])


def rtog():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>NeoRO added result summaries for the closed RTOG palliative trials in the table below (74-02 with the Blitzer reanalysis, 78-10, 82-06, 85-02, 97-14 with its vertebral subset). The RTOG 97-14 entry now carries the full citation (PMID 15928300).</li>
<li><b>RTOG 97-14</b> (898 patients) found the same pain response after 8 Gy x1 and 30 Gy in 10 fractions, with less acute toxicity (10% vs 17%) but more retreatment (18% vs 9%) after the single fraction.</li>
<li><b>NRG Oncology era:</b> the two oligometastatic trials, NRG-BR002 (breast) and NRG-LU002 (NSCLC), were both negative in their randomised phase II parts, published in the Journal of Clinical Oncology in October and November 2026 (see """ + OLIGO + """). NRG-CC014 PREEMPT (prophylactic RT for high-risk bone metastases) is under way.</li>
<li>RTOG 0631 (spine SRS) and the brain metastasis trials are on """ + SRS_SPINE + """ and the brain metastases pages.</li>
</ul>""")
    closed = S("top", "RTOG palliative trials: results", [R7402, R7810, R8206, R8502, R9714, R8822],
               intro="In order of trial number. Links to the individual trial pages are in the wikibook table below.")
    nrg = S("top", "NRG Oncology palliative and oligometastatic trials", [BR002_SHORT, LU002_SHORT, PREEMPT])
    xref = S("top", "Covered on other NeoRO pages", [R0631, BRAIN_XREF])
    # Several top boxes: they appear in reverse order of listing, so the list is bottom-up.
    write("Palliation/RTOG_Palliation",
          "RTOG palliative trials: RTOG 74-02 (with Blitzer reanalysis), 78-10 final report, 82-06, 85-02, 97-14 (with vertebral subset; full citation added), 88-22; NRG-BR002 and NRG-LU002 (JCO 2026 papers), NRG-CC014 PREEMPT; cross-references to RTOG 0631, 95-08 and NRG-CC009",
          D, [xref, nrg, closed, top])


# ================================================================ oligometastases page

ESTRO_EORTC_SRC = ("From: Guckenberger M, Lievens Y, Bouma AB, et al. Characterisation and classification of oligometastatic disease: a European Society for Radiotherapy and Oncology and European Organisation for Research and Treatment of Cancer consensus recommendation. Lancet Oncol 2020;21(1):e18-e28 ("
                   + doi("10.1016/S1470-2045(19)30718-1") + ", " + a("https://cris.maastrichtuniversity.nl/ws/files/74763149/Dekker_2020_Characterisation_and_classification_of_oligometastatic.pdf", "full text, Maastricht repository")
                   + "). Systematic review (806 records, 26 prospective trials) and a 4-round Delphi among 20 experts, consensus threshold 75%. Summarised in NeoRO's words.")

ESTRO_EORTC = G("top", "ESTRO-EORTC 2020: characterisation and classification of oligometastatic disease", [
    ("Umbrella term", "'Oligometastatic disease' is the umbrella term (94% agreement).", ""),
    ("Classification (5 questions)", "1) Any history of polymetastatic disease? Yes = induced oligometastatic disease (polymetastatic disease reduced to few lesions by systemic therapy); no = genuine. 2) Prior oligometastatic disease? No = de novo; yes = repeat. 3) Diagnosed more than 6 months after the primary? No = synchronous; yes = metachronous (a conventional cut-off, not validated). 4) On active systemic therapy at diagnosis? No = oligorecurrence. 5) Any lesion progressing on current imaging? Yes = oligoprogression; no = oligopersistence.", ""),
    ("Nine states", "De novo synchronous; de novo metachronous oligorecurrence; de novo metachronous oligoprogression; repeat oligorecurrence, oligoprogression and oligopersistence; induced oligorecurrence, oligoprogression and oligopersistence.", ""),
    ("Characterisation", "17 factors (descriptive, quantitative such as number of lesions and organs and maximum size, developmental and metastasis-specific) should be recorded for every patient given radical local therapy, in and outside trials. Pathological proof did not reach consensus.", ""),
    ("Limits", "No formal lesion cut-off (trials generally allow 3-5 metastases); PET not mandated; no validated biomarker. The classification is not yet a validated decision tool and is being tested in the OligoCare registry (NCT03818503).", ""),
], ESTRO_EORTC_SRC)

ESTRO_ASTRO_SRC = ("From: Lievens Y, Guckenberger M, Gomez D, et al. Defining oligometastatic disease from a radiation oncology perspective: an ESTRO-ASTRO consensus document. Radiother Oncol 2020;148:157-166 ("
                   + doi("10.1016/j.radonc.2020.04.003") + ", " + a("https://repub.eur.nl/pub/130575/Repub_130575_O-A.pdf", "full text, Erasmus repository")
                   + "). Delphi among ESTRO and ASTRO experts (10-11 respondents per item), 75% threshold; agreement percentages as given. Summarised in NeoRO's words.")

ESTRO_ASTRO = G("top", "ESTRO-ASTRO 2020: defining oligometastatic disease for radiation oncology", [
    ("Definition", "Not defined by primary tumour type (100%) or metastatic site, except diffuse disease such as malignant pleural effusion or carcinomatosis (100%). The authors' summary: 1-5 metastatic lesions, controlled primary optional, all sites safely treatable; the 5-lesion upper bound for off-protocol use was the authors' position, not a Delphi outcome.", ""),
    ("Burden", "No fixed maximum number; the limit is the ability to deliver safe curative-intent RT (82%). 'Safe does not mean treat' (90%); do not treat if unsafe, whatever the number (100%).", ""),
    ("Imaging", "Best modality for common sites of that histology (91%); CT chest, abdomen and pelvis plus brain or spine MRI when indicated (91%); PET-CT recommended (82%).", ""),
    ("States", "Synchronous and metachronous disease are distinct (91%); oligoprogression to be defined differently from oligometastasis (90%); polymetastatic disease converted by systemic therapy can become oligometastatic (82%). Disease-free and treatment-free intervals are not mandatory for the definition.", ""),
    ("Technique and dose", "SBRT-level technique is a minimum requirement (82%); aim for control of the target metastasis, with BED10 above 100 Gy where safely feasible (90%).", ""),
    ("Endpoints", "Overall survival (91%), PFS/DFS (100%), local control (91%), toxicity (100%), quality of life and patient-reported outcomes (82% each), cost and delay of systemic therapy (82%).", ""),
], ESTRO_ASTRO_SRC)

OLIGOCARE_ENDPOINTS = HTML("top", "<p><b>EORTC-ESTRO OligoCare endpoint consensus, 2026.</b> Widder J, et al. Clinical trial endpoints for metastases-directed therapy in oligometastatic cancer: a review and Delphi consensus on behalf of the EORTC-ESTRO OligoCare consortium. Lancet Oncol 2026 ("
                           + doi("10.1016/S1470-2045(26)00075-6") + "). According to a press report, the panel judged progression-free survival inadequate for trials of metastasis-directed therapy because metastases can be re-treated; it keeps survival with good quality of life and proposes two new endpoints: start or switch of systemic therapy-free survival (STFS) and polymetastatic progression-free survival (pPFS, time to widespread disease). Read at: "
                           + a("https://www.news-medical.net/news/20260428/Experts-establish-new-clinical-trial-endpoints-for-oligometastatic-cancer.aspx", "press report (News-Medical)")
                           + ". <span class=\"neoro-tag\">Press report only; paper not read</span></p>")

ASTRO_NSCLC_SRC = ("From: Iyengar P, All S, Berry MF, et al. Treatment of oligometastatic non-small cell lung cancer: an ASTRO/ESTRO clinical practice guideline. Pract Radiat Oncol 2023;13(5):393-412 ("
                   + doi("10.1016/j.prro.2023.04.004") + "). Endorsed by CARO and RANZCR. Grades read in the " + a("https://guidelinecentral.com/guideline/2736315", "Guideline Central recommendation list")
                   + ", with the " + a("https://pure.eur.nl/en/publications/treatment-of-oligometastatic-non-small-cell-lung-cancer-an-astroe/", "abstract") + " and an "
                   + a("https://ascopost.com/articles/2023/04-april/astro-and-estro-issue-new-clinical-guidelines-on-local-therapy-for-patients-with-oligometastatic-nsclc/", "ASCO Post report")
                   + "; the full paper was not opened. Labels are strength, quality of evidence. Summarised in NeoRO's words.")

ASTRO_NSCLC = G("top", "ASTRO/ESTRO 2023: oligometastatic NSCLC", [
    ("Who", "Definitive local therapy only if technically feasible and clinically safe for all sites (strong, moderate), whatever the driver mutation status (strong, moderate), and only for up to 5 distant metastases on appropriate imaging (strong, moderate); most trial patients had 1-2 treated lesions.", ""),
    ("Which state", "Synchronous disease: local therapy to all sites plus standard systemic therapy (conditional, moderate). Metachronous oligorecurrence and induced oligopersistence: local therapy to all sites plus systemic therapy (conditional, low). Induced oligoprogression: local therapy to progressing sites and continue the current line (conditional, expert opinion).", ""),
    ("Timing", "For synchronous disease, at least 3 months of systemic therapy before definitive local therapy (strong, moderate); up-front local therapy for symptomatic lesions such as brain metastases (strong, low); maintenance systemic therapy after local therapy (conditional, low).", ""),
    ("Staging and technique", "FDG-PET, brain MRI, and MRI when spine or liver metastases are suspected (strong, high); individual motion assessment for lung and upper abdominal targets (strong, high); highly conformal inverse-planned image-guided RT (strong, moderate).", ""),
    ("Dose", "Risk-adapted: SBRT preferred, then hypofractionated RT or definitive chemoradiation, by location and burden (strong, high). Use doses that give durable local control, at least 85% at 2 years (strong, high); BED10 above about 75 Gy with SBRT alone is associated with optimal control, BED10 50-75 Gy acceptable, typically with systemic therapy.", ""),
    ("Progression", "Widespread progression: systemic therapy preferred (strong, expert opinion). Repeat oligoprogression or recurrence: multidisciplinary discussion (strong, expert opinion), local therapy conditionally recommended (conditional, low).", ""),
], ASTRO_NSCLC_SRC)

NHS_SRC = ("From: NHS England. Clinical commissioning policy: stereotactic ablative radiotherapy (SABR) for patients with metachronous extracranial oligometastatic cancer (all ages). URN 1908 [200205P], March 2020, version 1.0 ("
           + a("https://www.england.nhs.uk/wp-content/uploads/2020/03/1908-cc-policy-sbar-for-metachronous-extracranial-oligometastatic-cancer.pdf", "full policy")
           + "). It replaces the 2016 policy and rests on 16 studies, including 2 randomised trials (STOMP and SABR-COMET), and on the Commissioning through Evaluation programme. Summarised in NeoRO's words.")

NHS = G("top", "NHS England 2020: SABR for metachronous extracranial oligometastatic cancer (commissioning policy)", [
    ("Eligible", "Histologically confirmed metastatic carcinoma, sarcoma or melanoma; disease-free interval of 6 months or more from primary treatment; 1-3 extracranial metastatic sites confined to 1-2 of bone, spine, lymph node, liver, adrenal and lung; each metastasis 5 cm or less; life expectancy 6 months or more; WHO performance status 2 or better; no more than 2 spinal sites.", ""),
    ("Not eligible", "Haematological malignancy; intracranial disease (separate policy); cord compression or spinal instability; severe interstitial lung disease (lung metastases); Child-Pugh B (liver metastases); more than 3 sites, or new metastases after 3 have been treated; need for whole nodal field RT; previous SABR to the same site.", ""),
    ("Dose", "1, 3, 5 or 8 fractions depending on site; no specific doses are set because the optimal dose is unknown.", ""),
], NHS_SRC)

CTE = E("NHS England Commissioning through Evaluation (Chalkidou, van As)", "national prospective single-arm evaluation of SABR for metachronous extracranial oligometastases (up to 3)", [
    "Prospective, single arm, June 2015 to January 2019, 17 centres, 1,422 patients (prostate 28.6%, colorectal 27.9%, renal 10.1%; median age 69). Median follow-up 13 months.",
    "Chalkidou A, Macmillan T, Grzeda MT, et al. Stereotactic ablative body radiotherapy in patients with oligometastatic cancers: a national prospective, single-arm, evaluation study. Author manuscript; the file name points to Lancet Oncology, but journal and year were not printed in the text read.",
    "1-year overall survival 92.3% (95% CI 90.5-93.9), 2-year 79.2% (76.0-82.1); 1-year local control 86.9% (84.6-88.9), 2-year 72.3% (68.7-75.6). The policy document gives 2-year survival by histology from 33.5% (oesophageal) to 94.6% (prostate).",
    "Toxicity: grade 3 4.4% (3.3-5.4), grade 4 0.6% (0.2-1.0), no grade 5. The policy document quotes 5.8% and 1.8%, calculated on a different basis.",
    "Conclusion: confirmation in phase III randomised trials is needed.",
], read=[("full text (author manuscript, UCL)", "https://discovery-pp.ucl.ac.uk/10122143/3/Hawkins_Lancet%20Oncology%20v1.13_clean.pdf"),
         ("NHS England policy", "https://www.england.nhs.uk/wp-content/uploads/2020/03/1908-cc-policy-sbar-for-metachronous-extracranial-oligometastatic-cancer.pdf")],
   tags=["Not randomised", "Prospective registry"])

OTHER_OLIGO_G = G("top", "Histology-specific guidance on oligometastases", [
    ("ESMO 2023, metastatic NSCLC", "Hendriks LE, Kerr KM, Menis J, et al. Ann Oncol 2023;34(4):358-376 (" + doi("10.1016/j.annonc.2022.12.013") + "). The guideline has a section on oligometastatic disease, but NeoRO could read only the abstract, so its recommendations and levels are not given here.", ""),
    ("ESTRO Delphi 2024, renal cell carcinoma (EAU endorsed)", "Marvaso G, Jereczek-Fossa BA, Zaffaroni M, et al. Lancet Oncol 2024;25(5):e193-e204 (" + doi("10.1016/S1470-2045(24)00023-8") + ", " + pm(38697165)
     + "). Consensus on 8 of 37 questions: no restriction by age or RCC histology; up to 3 lesions for ablative treatment of oligoprogression; concurrent immune checkpoint inhibitors acceptable; SABR preferred for bone (80%) and adrenal (88%) oligometastases; no consensus on fractionation. Read at: "
     + a("https://researchprofiles.ku.dk/en/publications/delphi-consensus-on-stereotactic-ablative-radiotherapy-for-oligom/", "abstract (University of Copenhagen)") + ".", ""),
    ("ESTRO-ACROP 2022, prostate cancer", "Zilli T, et al. Radiother Oncol 2022;176:199-207 (" + doi("10.1016/j.radonc.2022.10.005") + ", " + pm(36228761)
     + "). PSMA-PET preferred for staging and restaging; multidisciplinary discussion in de novo, oligorecurrent and oligoprogressive settings. Read at: " + a("https://archive-ouverte.unige.ch/unige:178750", "abstract (University of Geneva)") + ". See " + PROSTATE_OLIGO + ".", ""),
    ("ESGO/ESTRO/ESP 2023, cervical cancer", "Oligometastatic or oligorecurrent disease should be considered for radical, potentially curative treatment [IV, B]; oligo-organ metastases (lung, liver) may be treated with SABR or interventional brachytherapy [IV, B]. Cibula D, Raspollini MR, Planchamp F, et al. Int J Gynecol Cancer 2023;33(5):649-666 ("
     + doi("10.1136/ijgc-2023-004429") + ", " + pm(37127326) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10176411/", "full text") + ").", ""),
    ("ASTRO 2026, bladder cancer", "Ablative metastasis-directed therapy for oligometastatic or oligoprogressive disease is conditionally recommended (as reported by " + a("https://www.cancernetwork.com/view/astro-issues-first-clinical-practice-guideline-on-radiation-for-bladder-cancer", "CancerNetwork")
     + "; quality-of-evidence labels not read). Ballas LK, Solanki AA, Baumann BC, et al. Pract Radiat Oncol 2026 (" + doi("10.1016/j.prro.2026.09.001") + ").", ""),
    ("ESMO 2026, metastatic breast cancer (journal pre-proof)", "Oligometastatic disease: systemic treatment can be recommended as initial therapy [V, B]; ablative procedures may be considered case by case for individual lesions after multidisciplinary discussion [II, C]; multimodality approaches with local or regional therapies can be combined with systemic treatment [V, B]. No separate SBRT recommendation. de Azambuja E, Barrios CH, Bartsch R, et al. Ann Oncol 2026 ("
     + doi("10.1016/j.annonc.2026.05.707") + "; " + a("https://iris.uniupo.it/retrieve/a0a14096-5e57-41ba-9e48-6439a3a9584a/MBC%20GUIDELINES%20ESMO%202026.pdf", "pre-proof full text") + "); the final text may differ.", ""),
    ("OMEC-4 2024, oesophagogastric cancer", "Definition (consensus): up to 3 metastases in one organ or one extra-regional lymph node station, still oligometastatic if the number does not rise on systemic therapy; not oligometastatic if organ and extra-regional nodal metastases coexist; peritoneal, pleural and brain metastases excluded. FDG PET-CT at baseline and before local treatment (consensus). Synchronous disease or disease-free interval of 2 years or less: systemic therapy first, then restage (consensus); disease-free interval over 2 years: upfront local treatment or systemic therapy first (fair agreement); local treatment only after at least 3 months of systemic therapy; SBRT, metastasectomy or radiofrequency ablation chosen by the MDT, with no separate SBRT grade. Evidence: one randomised and four non-randomised phase II trials (moderate-strength recommendations). Kroese TE, Bronzwaer S, van Rossum PSN, et al. Eur J Cancer 2024;204:114062 ("
     + doi("10.1016/j.ejca.2024.114062") + "; " + a("https://discovery.ucl.ac.uk/10191815/1/1-s2.0-S0959804924007184-main.pdf", "full text") + "). See ESO-Shanghai 13 below.", ""),
], "Sources as given in each row. Summarised in NeoRO's words.")

# ---- randomised trials

SABRCOMET = E("SABR-COMET (Canada, Netherlands, UK, Australia; NCT01446744)", "SABR to all metastases plus standard of care vs palliative standard of care", [
    "Randomised phase II screening design (two-sided alpha 0.20, 80% power); 99 patients at 10 hospitals (Canada, Netherlands, Scotland, Australia), 2012-2016, randomised 1:2 in permuted blocks of nine (33 standard of care, 66 SABR). Age 18 or over, ECOG 0-1, life expectancy 6 months or more, controlled primary and 1-5 metastases all amenable to SABR; stratified by 1-3 vs 4-5 metastases. Control arm: palliative RT (8 Gy x1 to 30 Gy in 10) as needed. Primary endpoint: overall survival.",
    "Palma DA, Olson R, Harrow S, Gaede S, Louie AV, Haasbeek C, Mulroy L, Lock M, Rodrigues GB, Yaremko BP, Schellenberg D, Ahmad B, Griffioen G, Senthi S, Swaminath A, Kopek N, Liu M, Moore K, Currie S, Bauman GS, Warner A, Senan S. Stereotactic ablative radiotherapy versus standard of care palliative treatment in patients with oligometastatic cancers (SABR-COMET): a randomised, phase 2, open-label trial. Lancet 2019;393(10185):2051-2058. " + doi("10.1016/S0140-6736(18)32487-5") + ", " + pm(30982687) + ". Long-term results: Palma DA, et al. J Clin Oncol 2020;38(25):2830-2838. " + doi("10.1200/JCO.20.00818") + ", " + pm(32484754)
    + ". Median follow-up 28 months (first report) and 51 months (95% CI 46-58) (long-term).",
    ("Outcomes:", [
        "First report: median overall survival 28 vs 41 months (p=0.09); median PFS about 6 vs 12 months (p=0.012).",
        "Long-term: 5-year overall survival 17.7% (95% CI 6-34) standard of care vs 42.3% (28-56) SABR; median 28 (18-39) vs 50 (29-83) months; HR 0.47 (0.27-0.81), stratified log-rank p=0.006.",
        "Median PFS 5.4 vs 11.6 months, HR 0.48 (0.31-0.76), p=0.001; 5-year PFS 17.3% with SABR; 4-year PFS 3.2% with standard of care, and none progression-free at 5 years.",
    ]),
    "Toxicity: grade 2 or worse treatment-related events 9% (3/33) vs 29% (19/66), p=0.03; grade 5 in 3/66 (4.5%) SABR patients, none in the control arm; no new grade 2-5 events in the long-term analysis. No difference in FACT-G quality of life.",
    "Conclusion: SABR was associated with an overall survival gain of more than 20% at 5 years without new toxicity; phase III trials are needed.",
], read=[("long-term paper, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7460150"), ("editorial on the 2019 paper (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6944625"),
         ("2019 paper, citation and design (BVB library record)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2226394922"),
         ("NHS England policy", "https://www.england.nhs.uk/wp-content/uploads/2020/03/1908-cc-policy-sbar-for-metachronous-extracranial-oligometastatic-cancer.pdf")],
   tags=["Randomised phase II", "2019 Lancet paper read via an editorial"])

EXTEND_AGG = E("EXTEND, all baskets (MD Anderson; NCT03599765)", "standard of care with or without metastasis-directed therapy, 1-5 metastases", [
    "Randomised phase II basket trial; 521 screened 2018-2023, 350 randomised, 334 per protocol (166 MDT plus standard of care, 168 standard of care). Baskets: prostate (intermittent and continuous ADT), pancreas, breast, renal, other; each basket powered for PFS (one-sided alpha 0.10). Median follow-up 53 months (IQR 38-60).",
    "Sherry AD, Haymaker C, ... Ludmir EB, Tang C. ASTRO 2025 late-breaking abstract 11. Published as: Addition of metastasis-directed therapy to standard of care for oligometastatic disease: primary aggregated analysis of all baskets from the phase II randomized EXTEND trial. J Clin Oncol, online 17 May 2026. " + doi("10.1200/JCO-25-02856") + " (paper not read).",
    ("PFS, HR (95% CI):", [
        "All baskets 0.54 (0.41-0.72), p<0.001; all without prostate (n=160) 0.60 (0.40-0.89), p=0.01.",
        "Prostate, intermittent ADT (n=87) 0.44 (0.25-0.77), p=0.003; prostate, continuous ADT (n=87) 0.56 (0.28-1.09), p=0.08.",
        "Pancreas (n=40) 0.40 (0.19-0.84), p=0.01; breast (n=40) 0.73 (0.28-1.82), p=0.5; renal (n=40) 1.03 (0.46-2.33), p=0.93; other (n=40) 0.41 (0.17-0.99), p=0.04. Overall survival was not reported in the abstract.",
    ]),
    "Toxicity: MDT-related grade 3 or worse 6% (10/166). Induction of activated CD8+ T cells was associated with PFS (HR 0.10, 0.03-0.33).",
    "Prostate baskets, separate paper: Sherry AD, Siddiqui BA, Haymaker C, et al. (last author Tang C). Continuous androgen deprivation therapy with or without metastasis-directed therapy for oligometastatic prostate cancer: the multicenter phase 2 randomized EXTEND trial. Eur Urol 2025;88(5):496- (last page not shown). "
    + doi("10.1016/j.eururo.2025.07.006") + ", " + pm(40750497) + ". 174 randomised, September 2018 to August 2022. Continuous ADT basket (n=87): median PFS 47 vs 22 months, HR 0.50, one-sided p=0.036 (this later analysis differs from the HR 0.56 in the congress abstract above). Both prostate baskets combined: median PFS 36 vs 17 months, HR 0.45, p<0.001.",
    "Conclusion: benefit varied by histology (pancreas, prostate, other; not breast or renal), supporting histology-specific phase III trials.",
], read=[("ASTRO 2025 abstract", "https://am25.astro.org/sessions/lba-01-21634/addition-of-metastasis-directed-therapy-to-standard-of-care-primary-aggregate-analysis-and-im-109472"),
         ("title and date (Nature Index)", "https://www.nature.com/nature-index/article/10.1200/jco-25-02856"), ("OncoDaily summary", "https://oncodaily.com/oncolibrary/radiotherapy/extend-trial"),
         ("Eur Urol 2025 prostate paper, abstract (Texas Medical Center library)", "https://digitalcommons.library.tmc.edu/uthgsbs_docs/6178")],
   tags=["Randomised phase II", "Congress abstract; paper not read"])

EXTEND_PANC = E("EXTEND, pancreatic arm (Ludmir 2024)", "metastasis-directed therapy plus systemic therapy vs systemic therapy, oligometastatic pancreatic adenocarcinoma", [
    "Randomised phase II basket arm; 41 randomised 1:1 (March 2019 to February 2023), 40 analysable (19 MDT, 21 control); up to 5 metastases; stratified by number of metastases (1-2 vs 3-5), prior lines and CA19-9. Primary endpoint: PFS (per protocol). Median follow-up 17 months.",
    "Ludmir EB, Sherry AD, Fellman BM, et al. Addition of metastasis-directed therapy to systemic therapy for oligometastatic pancreatic ductal adenocarcinoma (EXTEND): a multicenter, randomized phase II trial. J Clin Oncol 2024;42(32):3795-3805. " + doi("10.1200/JCO.24.00081") + ", " + pm(39102622) + ".",
    "Median PFS 10.3 (95% CI 4.6-14.0) vs 2.5 (1.7-5.1) months; HR 0.43 (0.20-0.94), stratified log-rank p=0.030. No grade 3 or worse MDT-related events. Exploratory: MDT was associated with systemic immune activation, which correlated with PFS.",
], read=[("abstract (MD Anderson)", "https://mdanderson.elsevierpure.com/en/publications/addition-of-metastasis-directed-therapy-to-systemic-therapy-for-o/"),
         ("abstract (Houston Methodist)", "https://scholars.houstonmethodist.org/en/publications/addition-of-metastasis-directed-therapy-to-standard-of-care-syste/")],
   tags=["Randomised phase II", "Abstract only"])

GOMEZ = E("MD Anderson LCT trial (Gomez; NCT01725165)", "local consolidative therapy vs maintenance therapy or observation, oligometastatic NSCLC", [
    "Randomised phase II, 3 institutions; 49 randomised 1:1 (of 74 enrolled). Stage IV NSCLC with up to 3 metastases (excluding the primary), no progression at least 3 months after front-line systemic therapy, ECOG 2 or better. Local therapy: RT and/or surgery to all active sites. Primary endpoint: PFS. Closed early by the DSMB after a planned annual analysis showed a PFS benefit.",
    "Gomez DR, Blumenschein GR Jr, Lee JJ, et al. Lancet Oncol 2016;17:1672-1682 (" + doi("10.1016/S1470-2045(16)30532-0") + "; not read). Long-term: Gomez DR, Tang C, Zhang J, et al. J Clin Oncol 2019;37(18):1558-1565. " + doi("10.1200/JCO.19.00201") + ", " + pm(31067138) + ". Median follow-up 38.8 months (28.3-61.4).",
    "Median PFS 14.2 (95% CI 7.4-23.1) vs 4.4 (2.2-8.3) months, p=0.022. Median overall survival 41.2 (18.9-not reached) vs 17.0 (10.1-39.8) months, p=0.017; adjusted HR 0.46 (0.21-0.99), p=0.048.",
    "Toxicity: no new grade 3 or worse toxicity beyond the 2016 report.",
    "Conclusion: local consolidative therapy prolonged PFS and overall survival in patients without progression after front-line therapy. Also on " + NSCLC_PALL + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/6599408")], tags=["Randomised phase II", "Stopped early for benefit"])

IYENGAR = E("UT Southwestern (Iyengar; NCT02045446)", "consolidative SAbR plus maintenance chemotherapy vs maintenance alone, limited metastatic NSCLC", [
    "Randomised phase II, single institution; 29 patients (14 SAbR plus maintenance, 15 maintenance; target 36). KPS 70 or more, stable or partial response after 4-6 cycles of first-line platinum chemotherapy, no targetable EGFR or ALK alteration; primary plus up to 5 metastatic sites. SAbR to all gross disease: 21-27 Gy x1, 26.5-33 Gy in 3, 30-37.5 Gy in 5, or 45 Gy in 15 if constraints were not met. Primary endpoint: PFS. Stopped early after an unplanned interim analysis.",
    "Iyengar P, Wardak Z, Gerber DE, et al. Consolidative radiotherapy for limited metastatic non-small-cell lung cancer: a phase 2 randomized clinical trial. JAMA Oncol 2018;4(1):e173501. " + doi("10.1001/jamaoncol.2017.3501") + ", " + pm(28973074) + ". Median follow-up 9.6 months.",
    "Median PFS 9.7 vs 3.5 months; HR 0.304 (95% CI 0.113-0.815), p=0.01. Overall survival not reached in the SAbR arm (not powered). In-field failures 0 vs 7.",
    "Toxicity: no grade 5; 4 grade 3 events in the SAbR arm; 2 grade 3 and 1 grade 4 in the maintenance arm.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5833648")], tags=["Randomised phase II", "Stopped early"])

SINDAS = E("SINDAS (China; NCT02893332)", "first-generation EGFR-TKI with or without upfront RT to all sites, synchronous oligometastatic EGFR-mutant NSCLC", [
    "Phase III, open label, 5 centres, January 2016 to June 2019; 133 randomised 1:1 (65 TKI, 68 TKI plus RT). EGFR exon 19 deletion or exon 21 adenocarcinoma, untreated synchronous disease with up to 5 distant metastases and no more than 2 per organ, no brain metastases. TKI: gefitinib, erlotinib or icotinib (no osimertinib). RT 25-40 Gy in 5 fractions to all metastases and the primary and involved nodes. Primary endpoint: PFS. Accrual stopped by the ethics committee after a prespecified interim analysis at 68% accrual.",
    "Wang XS, Bai YF, Verma V, et al. Randomized trial of first-line tyrosine kinase inhibitor with or without radiotherapy for synchronous oligometastatic EGFR-mutated non-small cell lung cancer. J Natl Cancer Inst 2023;115(6):742-748 (online 30 January 2022). " + doi("10.1093/jnci/djac015") + ", " + pm(35094066) + ". Median follow-up 23.6 months.",
    "<b>Expression of concern:</b> the journal issued an expression of concern (J Natl Cancer Inst 2023;115(6):769) and a correction (115(6):773), listed on the PMC page.",
    "Median PFS 12.5 vs 20.2 months, HR 0.22 (95% CI 0.17-0.46), p<0.001. Median overall survival 17.4 (17.6 in the results text) vs 25.5 months, HR 0.44 (0.28-0.68), p<0.001.",
    "Toxicity: no grade 5; grade 3-4 rash 13.8% vs 14.7%; grade 3-4 pneumonitis 5/68 (7.4%) with TKI plus RT.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10248839")], tags=["Phase III", "Expression of concern issued"])

NROG002 = E("NROG-002 (China; Sun et al.)", "icotinib with or without thoracic RT 60 Gy in 30 fractions, EGFR-mutant oligo-organ metastatic NSCLC", [
    "Phase III, multicentre, April 2016 to February 2022; 118 randomised 1:1. Icotinib 125 mg three times daily with or without 60 Gy in 30 fractions to the primary and involved nodes; RT to other metastases at the clinician's discretion (27 vs 34 patients). Primary endpoint: PFS. Median follow-up 27.5 months.",
    "Sun H, Li M, Huang W, Zhang J, Wei S, Yang Y, et al. Thoracic radiotherapy improves the survival in patients with EGFR-mutated oligo-organ metastatic non-small cell lung cancer treated with epidermal growth factor receptor-tyrosine kinase inhibitors: a multicenter, randomized, controlled, phase III trial. J Clin Oncol 2025;43:412-421 (online 7 October 2024). " + doi("10.1200/JCO.23.02075") + ".",
    "Median PFS 17.1 vs 10.6 months, HR 0.57, p=0.004; 1-, 3- and 5-year PFS 61.0%, 21.3% and 11.4% vs 47.5%, 7.2% and 2.7%. Median overall survival 34.4 vs 26.2 months, HR 0.62, p=0.029; 1-, 3- and 5-year 91.5%, 44.5% and 24.9% vs 88.1%, 27.7% and 12.8%.",
    "Toxicity: grade 3-4 treatment-related 11.9% vs 5.1%; oesophagitis 6.8% vs 0; pneumonitis 5.1% vs 0.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2024/10-october/addition-of-thoracic-radiotherapy-to-first-line-treatment-of-egfr-mutated-metastatic-nsclc/"),
         ("citation (reference 9 in Gu 2025, PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12689311/"),
         ("online date (ESTRO newsletter)", "https://estro.org/About/Newsroom/Newsletter/Read-it-before-your-patients/Thoracic-Radiotherapy-Improves-the-Survival-in-Pat")],
   tags=["Phase III", "Numbers from a news report"])

LU002 = E("NRG-LU002 (NCT03137771)", "local consolidative therapy plus maintenance systemic therapy vs maintenance alone, oligometastatic NSCLC", [
    "Integrated randomised phase II/III, 68 sites, April 2017 to November 2021; 218 randomised 2:1, 215 evaluable (134 local therapy, 81 maintenance). Up to 3 residual extracranial metastatic sites after 4-5 cycles of first-line chemotherapy and/or immunotherapy with stable disease or partial response; EGFR/ALK-directed therapy excluded. Local therapy to all sites (at least one irradiated): SBRT when feasible, otherwise 45 Gy in 15 fractions. About 90% of maintenance regimens contained immunotherapy. Phase II primary endpoint: PFS, with HR 0.83 or lower needed to continue to phase III. Median follow-up 21.9 months.",
    "Iyengar P, Hu C, Gomez D, et al. Multicenter randomized phase II trial of maintenance systemic therapy versus local consolidative therapy plus maintenance systemic therapy for limited metastatic non-small cell lung cancer (NRG-LU002). J Clin Oncol 2026 (online 23 November 2026; volume, pages and PMID not yet seen). " + doi("10.1200/JCO-25-02395") + ". The journal page could not be opened; the figures here are from a news report of the paper, and they supersede the ASCO 2024 abstract (8506) figures used in NeoRO's first version. Median age 65.",
    ("Outcomes:", [
        "PFS HR 0.93 (95% CI 0.65-1.31), p=0.66; 1-year PFS 51.5% vs 48.0%, 2-year 40.1% vs 35.9%. The HR threshold was not met and the monitoring committee recommended closure, so phase III did not accrue.",
        "Overall survival HR 1.05 (0.70-1.56); 1-year 76.5% vs 75.8%, 2-year 54.1% vs 58.1%. Immunotherapy subgroup (n=185): PFS HR 0.90 (0.61-1.32), overall survival HR 1.05 (0.68-1.63).",
    ]),
    "Toxicity: grade 2 or worse events 84% vs 73% (p=0.05); grade 3 or worse pneumonitis 10% vs 1% (p=0.02), linked post hoc to hypofractionated thoracic RT (45 Gy in 15); grade 5 events of any attribution 8% vs 6%.",
    "Conclusion: adding local therapy to maintenance did not improve PFS or overall survival in unselected limited metastatic NSCLC and increased toxicity; future trials need biomarker-informed selection. Not applicable to EGFR/ALK-targeted therapy.",
], read=[("Targeted Oncology report of the JCO paper", "https://www.targetedonc.com/view/nrg-lu002-local-consolidative-therapy-oligometastatic-nsclc"), ("ASCO 2024 abstract", "https://ace.asco.org/content/452924/abstract/232878"),
         ("OncoDaily summary", "https://oncodaily.com/oncolibrary/lung-oncology/nrg-lu002")],
   tags=["Randomised phase II", "News report of the journal paper; paper not read"])

SARON = E("SARON (UK; NCT02417662; sponsor UCL, funded by CRUK)", "first-line systemic therapy with or without radical RT to the primary and nodes plus SABR to all metastases, synchronous oligometastatic NSCLC", [
    "Randomised phase II (as both 2026 reports describe it); 140 patients (70 vs 70), enrolled 2016-2023 at 19 UK centres (22 in another report; not resolved), 1:1. Median age 68; 59.3% male; 58.6% adenocarcinoma. Synchronous NSCLC with 1-5 metastases in up to 3 organs, no actionable genomic alteration; randomised after about 6-8 weeks of initial systemic therapy (overall 40% chemotherapy, 15% immunotherapy, 45% chemoimmunotherapy; maintenance allowed; immunotherapy allowed in the control arm from January 2020). Experimental arm: conventional radical RT or SABR to the primary (with or without nodes), SABR or SRS to metastases; doses not given in any source read. Primary endpoint: overall survival; key secondary: PFS. Median follow-up 37.4 months.",
    "ESMO Congress 2026, abstract 2613O, presented 24-25 October 2026 (McDonald F, et al.; Royal Marsden/ICR). No journal paper found as of 22 December 2026.",
    "Median overall survival 31.0 vs 28.0 months, HR 0.99 (95% CI 0.63-1.55), p=0.95. Median PFS 13.9 vs 8.9 months, HR 0.64 (0.43-0.95), p=0.03. 12-month cumulative local failure 13.0% vs 39.5% (p<0.01). Progression at new sites 36.2% vs 32.3% (no significant difference).",
    "Toxicity: grade 3 or worse events 28.6% in each arm; 6 grade 3 events possibly related to RT; quality of life similar.",
    "Conclusion: consolidative RT improved local control and PFS, not overall survival.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2026/10-october/radiation-added-to-systemic-therapy-improves-pfs-but-not-os-for-oligometastatic-nsclc/"),
         ("UCL news", "https://www.ucl.ac.uk/news/2026/oct/advanced-lung-cancer-patients-lived-56-longer-progression-free-added-radiotherapy"),
         ("OncoDaily summary", "https://oncodaily.com/oncolibrary/lung-oncology/saron"),
         ("ecancer report", "https://ecancer.org/en/news/29086-esmo-2026-patients-with-a-form-of-advanced-lung-cancer-lived-56-longer-without-their-disease-progressing-after-receiving-radiotherapy-in-addition-to-standard-treatment")],
   tags=["Randomised phase II", "Congress report only", "Numbers from news reports"])

LONESTAR = E("LONESTAR (MD Anderson; NCT03391869)", "nivolumab and ipilimumab with or without local consolidative therapy after 12 weeks of induction, metastatic NSCLC", [
    "Phase III, open label, single centre, randomised 1:1; 166 randomised (83 nivolumab and ipilimumab alone, 83 local therapy then nivolumab and ipilimumab) after 12 weeks of induction without progression or dose-limiting toxicity. In the local therapy arm 71 patients received RT and 16 surgery. 77 of 166 were oligometastatic at randomisation (definition not given in the sources). Co-primary endpoints: overall survival overall and in the oligometastatic subgroup. Data cut-off 15 June 2026.",
    "Presented at the IASLC World Conference on Lung Cancer 2026, Seoul, 12 September 2026 (Altan M). Abstract number and journal paper not found.",
    "Overall survival 52.8 months (immunotherapy alone) vs 43.2 months (plus local therapy), HR 1.14 (95% CI 0.75-1.74), p=0.54. Median PFS 24.3 vs 31.3 months, HR 0.79 (0.54-1.15), p=0.22.",
    "Oligometastatic subgroup (immunotherapy alone first): overall survival 75.8 vs 42 months, HR 1.68 (0.87-3.26), p=0.121; PFS 44.0 vs 35.7 months, HR 1.38 (0.76-2.52), p=0.284 (HRs from the OncLive report).",
    "Toxicity: no increase in grade 3 or worse events; pneumonitis 9.5% with local therapy vs 4.9%; lymphocyte counts markedly lower when systemic therapy restarted after local therapy.",
    "<b>Correction (22 December 2026):</b> NeoRO's first version gave 133 enrolled patients and left out the PFS medians; two further reports give 166 randomised and PFS medians that agree with the HR.",
    "Conclusion: closed early for futility; local therapy did not improve overall survival or PFS, overall or in the oligometastatic subgroup.",
], read=[("EurekAlert release", "https://www.eurekalert.org/news-releases/1142910"),
         ("ecancer report", "https://ecancer.org/en/news/28897-wclc-2026-local-consolidative-therapy-does-not-improve-survival-after-dual-immunotherapy-in-metastatic-nsclc"),
         ("OncLive report", "https://onclive.com/view/lct-after-nivolumab-ipilimumab-induction-fails-improve-metastatic-nsclc-survival")],
   tags=["Phase III", "Congress report only", "Numbers from news reports"])

BR002 = E("NRG-BR002 (NCT02364557)", "first-line systemic therapy with or without SBRT and/or surgical ablation of all metastases, newly oligometastatic breast cancer", [
    "Randomised phase II portion of a phase II/III trial; 129 enrolled at 47 US and Canadian sites, December 2014 to September 2019; 125 analysed (65 systemic therapy alone, 60 systemic therapy plus ablation); 1:1. Up to 4 metastases (initially up to 2), each 5 cm or less, controlled primary, no progression on up to 12 months of first-line systemic therapy; brain metastases and malignant effusion excluded. Ablation arm: 56 SBRT, 1 resection (93% SBRT). Median age 54; 79% HR-positive/HER2-negative; 60% a single metastasis; 37% bone only and 50% any bone involvement; 78% relapsed (metachronous) disease. Primary endpoint (phase II): PFS; the phase III part (overall survival) was not opened.",
    "Chmura SJ, Winter KA, Woodward WA, et al. J Clin Oncol 2026 (online 7 October 2026; volume, pages and PMID not seen). " + doi("10.1200/JCO-26-00201") + " (paper not read). First presented at ASCO 2022. Median follow-up 29.9 months at the go/no-go analysis and 57.5 months in the extended analysis.",
    ("Outcomes:", [
        "Go/no-go (primary) analysis, 72 PFS events: median PFS 23.0 vs 19.5 months (systemic therapy vs ablation, as reported); 2-year PFS 45.7% vs 46.8%; HR 0.92 (95% CI 0.57-1.47), one-sided p=0.36.",
        "Extended: median PFS 23.0 vs 29.5 months, HR 0.93 (0.60-1.44), p=0.38; 4-year PFS 26.8% vs 33.8%.",
        "Overall survival HR 0.94 (0.56-1.60), one-sided p=0.41 (56 deaths); 4-year 63.4% vs 59.7%; 2-year 88.4% vs 78.0%.",
    ]),
    "Toxicity: no grade 5; grade 3 in 3 patients (5%) with ablation and no grade 4; grade 3 in 7 and grade 4 in 1 with systemic therapy alone.",
    "Conclusion: ablation of metastases did not improve PFS or overall survival; the authors advise against routine use outside trials, except for palliation.",
], read=[("Targeted Oncology report", "https://www.targetedonc.com/view/sbrt-ablation-fails-extend-pfs-oligometastatic-breast-cancer"),
         ("ASCO Post report of the JCO paper", "https://ascopost.com/news/october-2026/metastasis-directed-ablation-does-not-improve-survival-outcomes-in-oligometastatic-breast-cancer/"),
         ("MD Anderson news", "https://www.mdanderson.org/newsroom/research-newsroom/randomized-trial-finds-targeting-individual-metastases-in-oligometastatic-breast-cancer-does-not-improve-survival.h00-159858501.html"),
         ("protocol design (Duke)", "https://scholars.duke.edu/publication/1244607")],
   tags=["Randomised phase II", "News reports of the journal paper"])

CURB = E("CURB (MSKCC; NCT03808662)", "SBRT to all progressing sites plus standard systemic therapy vs standard therapy, oligoprogressive breast cancer or NSCLC", [
    "Randomised phase II, open label, MSKCC and 6 regional sites, January 2019 to July 2021; 106 patients 1:1 (standard of care 51: 23 breast, 28 NSCLC; SBRT 55: 24 breast, 31 NSCLC). Oligoprogression: up to 5 progressive lesions on PET-CT or CT. Primary endpoint: PFS (up to 12 months); closed early after a preplanned interim analysis met the primary endpoint. Median follow-up 11.6 and 12.1 months.",
    "Tsai CJ, Yang JT, Shaverdian N, et al. Standard-of-care systemic therapy with or without stereotactic body radiotherapy in patients with oligoprogressive breast cancer or non-small-cell lung cancer (CURB): an open-label, randomised, controlled, phase 2 study. Lancet 2024;403(10422):171-182. "
    + doi("10.1016/S0140-6736(23)01857-3") + ", " + pm(38104577) + ".",
    ("Median PFS:", [
        "Overall 3.2 (95% CI 2.0-4.5) vs 7.2 (4.5-10.0) months, HR 0.53 (0.35-0.81), p=0.0035.",
        "NSCLC 2.2 (2.0-4.5) vs 10.0 (7.2-not reached) months, HR 0.41 (0.22-0.75), p=0.0039.",
        "Breast 4.2 (1.8-5.5) vs 4.4 (2.5-8.7) months, HR 0.78 (0.43-1.43), p=0.43.",
    ]),
    "Toxicity: grade 2 or worse events 41% vs 62%; SBRT-related grade 2 or worse in 9 patients (16%): reflux, pain flare, pneumonitis, brachial plexopathy, low counts.",
    "Conclusion: SBRT improved PFS overall and in NSCLC, not in breast cancer.",
], read=[("abstract (MSKCC)", "https://synapse.mskcc.org/synapse/works/214043"), ("ASCO Post report", "https://ascopost.com/articles/2024/01-january/addition-of-sbrt-to-standard-of-care-systemic-therapy-in-oligoprogressive-disease/")],
   tags=["Randomised phase II", "Stopped early at interim analysis", "Abstract only"])

STOP = E("STOP (Canada; NCT02756793)", "SABR to all progressing lesions plus standard of care vs standard of care, oligoprogression (1-5 lesions), all solid tumours", [
    "Randomised phase II, 8 Canadian centres; 90 patients (127 lesions), 1:2 (59 SABR, 31 standard of care); stratified by cytotoxic vs non-cytotoxic therapy; started as NSCLC only, then opened to all solid tumours (lung 44%, genitourinary 23%, breast 13%). Primary endpoint: PFS. 11 control patients (35%) received high-dose or ablative therapy against protocol or withdrew. Median follow-up 31 months.",
    "Schellenberg D, Gabos Z, Duimering A, et al. Stereotactic ablative radiation for oligoprogressive cancers: results of the randomized phase 2 STOP trial. Int J Radiat Oncol Biol Phys 2025;121(1):28-38. " + doi("10.1016/j.ijrobp.2024.08.031") + ".",
    "PFS not different (p=0.91): median 8.4 vs 4.3 months, but the curves crossed; 2-year PFS 9% vs 24%. Median overall survival 31.2 vs 27.4 months (p=0.22). Lesional control 70% vs 38% (p=0.0015).",
    "Toxicity: SABR-attributed grade 3 in 2 patients (3.4%); no grade 4-5.",
    "Conclusion: SABR improved lesional control, not PFS or overall survival; accrual was difficult and the control arm was contaminated.",
], read=[("abstract (BVB library record)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_3095675636")],
   tags=["Randomised phase II", "Abstract only"])

ESO13 = E("ESO-Shanghai 13 (China; NCT03904927)", "systemic therapy with or without local therapy (mostly RT), oligometastatic oesophageal squamous cell carcinoma", [
    "Randomised phase II, open label, 6 hospitals in China; 116 enrolled, 104 randomised 1:1 (53 local plus systemic, 51 systemic), March 2019 to September 2021. ECOG 0-1, oligometastatic (oligorecurrent) disease with controlled primary, 1-4 lesions in up to 3 organs, each 5 cm or less. Systemic: 4 cycles of chemotherapy (optional anti-PD-1 after July 2020; anti-PD-1-based therapy in 20 [38%] vs 23 [45%]; 3 patients in the combined arm received no systemic therapy). Local therapy was RT in about 89% (SABR 38%, generally up to 5 fractions of 7 Gy or more; conventional IMRT 47%, 45-66 Gy at 1.8-2.0 Gy), otherwise hypofractionated RT, surgery or thermal ablation. Primary endpoint: PFS.",
    "Liu Q, Chen J, Lin Y, Ye J, Shen W, Luo H, Li B, Huang W, Wei S, Song J, Wang Y, Yang H, Lai S, Zhu H, Ai D, Chen Y, Deng J, Hao S, Zhao K. Systemic therapy with or without local intervention for oligometastatic oesophageal squamous cell carcinoma (ESO-Shanghai 13): an open-label, randomised, phase 2 trial. Lancet Gastroenterol Hepatol 2024;9(1):45-55. " + doi("10.1016/S2468-1253(23)00316-3") + ", " + pm(37980921) + ". Median follow-up 30.5 months (IQR 24.7-37.8).",
    "Median PFS 15.3 (95% CI 10.1-20.5) vs 6.4 (5.2-7.6) months, stratified HR 0.26 (0.16-0.42), p<0.0001. Median overall survival not reached vs 18.6 months, HR 0.42 (0.24-0.74), p=0.0020. Local control HR 0.11 (0.05-0.24) (83% vs 26%). Time to new lesion 16.8 vs 12.3 months (p=0.0075).",
    "Toxicity: grade 3 or worse treatment-related events 25 (47%) vs 21 (41%), p=0.538; grade 1-2 acute oesophagitis 19% vs 2% (p=0.036); leukopenia 32% vs 35%; neutropenia 36% vs 39%; treatment-related deaths 2 vs 1. Quality of life not different. <b>Correction (22 December 2026):</b> NeoRO's first version gave grade 3 or worse events as 47% vs 51%; the trial abstract gives 47% vs 41%.",
    "Conclusion (authors): local therapy improved PFS; a phase III trial is needed. See also " + ESOPH + ".",
], read=[("abstract (BVS, MEDLINE record)", "https://pesquisa.bvsalud.org/opsuruguay/resource/es/mdl-37980921"),
         ("editorial (Chinese Clinical Oncology)", "https://cco.amegroups.org/article/view/127073/html"), ("second editorial (Chinese Clinical Oncology)", "https://cco.amegroups.org/article/view/127905/html")],
   tags=["Randomised phase II", "Abstract and editorials read; paper not read"])

COMET3 = E("SABR-COMET-3 (NCT03862911)", "SABR to all sites plus standard of care vs standard of care, 1-3 metastases", [
    "Phase III, 297 patients planned, 1:2. Controlled primary, ECOG 0-2, life expectancy more than 6 months. Primary endpoint: overall survival. Standard-of-care palliative RT 8 Gy x1 or 20 Gy in 5.",
    "Protocol: Olson R, et al. BMC Cancer 2020;20:380. " + doi("10.1186/s12885-020-06876-4") + ". No published or presented results found as of December 2026.",
], read=[("protocol, full text (BMC Cancer)", "https://bmccancer.biomedcentral.com/articles/10.1186/s12885-020-06876-4")], tags=["Protocol only / ongoing"])

COMET10 = E("SABR-COMET-10 (NCT03721341)", "SABR to all sites plus standard of care vs standard of care, 4-10 metastases", [
    "Phase III, 159 patients planned, 1:2. KPS above 60, controlled primary, all metastases safely treatable; stratified by histology (prostate, breast or renal vs other) and type of systemic therapy. SABR 20 Gy x1 (16-24), 30 Gy in 3 (24-33) or 35 Gy in 5 (25-40); standard-of-care palliative RT 8 Gy x1, 20 Gy in 5 or 30 Gy in 10. Primary endpoint: overall survival.",
    "Protocol: Palma DA, et al. BMC Cancer 2019;19:816. " + doi("10.1186/s12885-019-5977-6") + ", " + pm(31426760) + ". No published or presented results found as of December 2026.",
], read=[("protocol, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/6699121")], tags=["Protocol only / ongoing"])

# ---- meta-analyses

MA_RCT_2026 = E("Meta-analysis of randomised trials (Radiation Oncology 2026)", "metastasis-directed therapy vs standard of care, up to 5 lesions", [
    "MEDLINE, Embase and CENTRAL to 9 June 2025; randomised trials only; 37 records, about 3,500 participants. PROSPERO CRD420251075947. Efficacy and safety of metastasis-directed therapy for oligometastatic cancer: a systematic review and meta-analysis of randomized controlled trials. Radiat Oncol 2026 (open access; authors and DOI not shown on the page read).",
    ("Outcomes, HR (95% CI):", [
        "Upfront MDT: PFS 0.45 (0.32-0.64), overall survival 0.49 (0.38-0.64).",
        "Consolidative MDT: PFS 0.56 (0.40-0.78), no overall survival benefit.",
        "De novo disease: PFS 0.50 (0.32-0.78), no overall survival benefit. Recurrent disease: PFS 0.57 (0.42-0.78), overall survival 0.70 (0.52-0.93).",
        "Grade 2 or worse adverse events OR 1.77 (1.30-2.41).",
    ]),
    "Conclusion: MDT improved PFS and overall survival with a moderate increase in adverse events. The search predates the full results of NRG-LU002, NRG-BR002, SARON and LONESTAR, all negative for overall survival.",
], read=[("abstract (INCa Nota Bene bulletin)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-686-du-1-juin-2026/efficacy-and-safety-of-metastasis-directed-therapy-for-oligometastatic-cancer-a-systematic-review-and-meta-analysis-of-randomized-controlled-trials")],
   tags=["Meta-analysis", "Abstract only"])

LEHRER = E("Lehrer 2021 (JAMA Oncology)", "safety and survival after SABR for oligometastatic cancer, prospective trials", [
    "Search to 23 December 2019; 21 prospective trials (2004-2020), 943 patients, 1,290 oligometastases; up to 5 extracranial metastases; SABR in 8 fractions or fewer of at least 5 Gy; random effects.",
    "Lehrer EJ, Singh R, Wang M, et al. Safety and survival rates associated with ablative stereotactic radiotherapy for patients with oligometastatic cancer: a systematic review and meta-analysis. JAMA Oncol 2021;7(1). " + doi("10.1001/jamaoncol.2020.6146") + ", " + pm(33237270) + ".",
    "Acute grade 3-5 toxicity 1.2% (95% CI 0-3.8; 12 studies); late grade 3-5 1.7% (0.2-4.6; 12 studies). 1-year local control 94.7% (88.6-98.6); 1-year overall survival 85.4% (77.1-92.0); 1-year PFS 51.4% (42.7-60.1). Publication bias was detected for acute toxicity.",
    "Conclusion: SABR appears relatively safe; the findings are hypothesis-generating.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7689573"),
         ("ASCO Post report", "https://ascopost.com/articles/2020/12-december/meta-analysis-of-toxicity-and-treatment-outcomes-with-stereotactic-ablative-radiotherapy-for-oligometastatic-cancer/")],
   tags=["Meta-analysis", "Prospective, mostly single-arm trials"])

WILLMANN = E("Willmann 2025 (JAMA Network Open)", "SBRT without systemic therapy for oligometastatic cancer: systemic therapy-free survival", [
    "PubMed and EMBASE to 10 July 2024; 29 studies (2,074 patients), 13 (984 patients) in the meta-analysis; random effects.",
    "Willmann J, von Wachter C, Zehnder R, et al. (last author Guckenberger M). Stereotactic body radiotherapy without systemic therapy for oligometastatic cancer: a systematic review and meta-analysis. JAMA Netw Open 2025;8(12) (online 29 December 2025).",
    "Pooled 1-2-year systemic therapy-free survival 69.7% (95% CI 57.4-80.9; I2 93%); renal cell carcinoma 87.0% (76.2-95.2); prostate 78.1% (67.4-87.3); gynaecological 66.3%; sarcoma 56.2%.",
    "Of 19 studies reporting grade 3 or worse events, 15 (79%) reported none; otherwise 1.9-8.8%. Quality of life was preserved (6 studies). Repeat SBRT was used in 14 studies (52%).",
], read=[("full text (JAMA Network)", "https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2843222")], tags=["Meta-analysis", "Mostly non-randomised studies"])

TAN = E("Tan 2024 (Radiotherapy and Oncology)", "SABR for oligoprogressive solid tumours", [
    "5 databases, January 2010 to January 2023; SABR to all oligoprogressive lesions; random effects. 25 studies, all after 2017 and mostly retrospective (prostate 8, kidney 6, colorectal 4, breast 3, lung 2, mixed 3); predates CURB and STOP.",
    "Tan VS, Padayachee J, Rodrigues GB, et al. Stereotactic ablative radiotherapy for oligoprogressive solid tumours: a systematic review and meta-analysis. Radiother Oncol 2024;200:110505. " + doi("10.1016/j.radonc.2024.110505") + ".",
    "Pooled 1-year PFS 44% (95% CI 34-53, I2 91%); prostate 53% (45-60); kidney 49% (33-65); lung 62% (11-113, I2 96%); breast 13% (3-24); mixed 30% (19-41).",
    "Conclusion: the evidence is mostly retrospective and concentrated in prostate and kidney cancer; uniform reporting is needed.",
], read=[("abstract (University College Cork)", "https://research.ucc.ie/en/publications/stereotactic-ablative-radiotherapy-for-oligoprogressive-solid-tum/")],
   tags=["Meta-analysis", "Mostly non-randomised studies", "Abstract only"])

BRUNETTI = E("Brunetti, Cortellini 2026 (Journal of Thoracic Oncology)", "first-line local ablative therapy added to EGFR-TKI in advanced EGFR-mutant NSCLC", [
    "MEDLINE, Embase and Elicit to December 2025; 31 studies, 24 comparative studies pooled (6 RCTs, 2 prospective non-randomised, 16 retrospective); 3,012 patients; random effects (Hartung-Knapp).",
    "Brunetti L, Cortellini A, et al. First-line integration of local ablative therapy (LAT) with EGFR tyrosine kinase inhibitors in advanced EGFR+ NSCLC: a systematic review and meta-analysis. J Thorac Oncol 2026 (pre-proof). " + doi("10.1016/j.jtho.2026.103735") + ".",
    ("HR (95% CI):", [
        "All: PFS 0.45 (0.37-0.55; I2 62.3%), overall survival 0.52 (0.40-0.67; I2 67.5%).",
        "Oligometastatic: PFS 0.44 (0.34-0.58), overall survival 0.42 (0.34-0.53). Prospective studies only: PFS 0.59 (0.49-0.70), overall survival 0.58 (0.47-0.72).",
        "Third-generation TKI: PFS 0.50 (0.38-0.64), overall survival 0.52 (0.25-1.08).",
    ]),
    "Toxicity: grade 3 or worse events 2-18% with local therapy vs 0-9% with TKI alone; any-grade pneumonitis 6-90% vs 0-24%.",
], read=[("full text (pre-proof, University of Turin)", "https://iris.unito.it/retrieve/bea0f8d4-eebc-4ae7-806c-8993f20ae70e/1-s2.0-S1556086426001887-main.pdf")],
   tags=["Meta-analysis", "Mixed randomised and non-randomised studies"])

# ---- second pass (22 December 2026): new trials, registries and reviews

OLIGOMA = E("OLIGOMA (Germany and Austria)", "systemic therapy with or without local therapy (preferably SBRT) to all metastases, oligometastatic breast cancer", [
    "Randomised 1:1, multicentre (31 hospitals in Germany and Austria); 87 patients, March 2021 to April 2024; up to 5 metastases, eligible for palliative systemic therapy. Control: systemic therapy alone (or palliative RT); experimental: added local therapy, preferably RT/SBRT to all lesions (doses not reported). Co-primary endpoints: PFS and quality of life at 12 weeks. Phase not stated. Closed early (June 2025) for slow recruitment.",
    "Krug D, et al. ESTRO 2026 (Stockholm), abstract 5611. No journal paper found. The protocol publication (PubMed 33912695) was not read.",
    ("Outcomes:", [
        "39 PFS events. Median PFS 20.6 months (95% CI 12.5-28.6) control vs 36.2 months (24.3-not reached) with local therapy; HR 0.48 (0.25-0.92), p=0.022 (p=0.021 and slide medians 20.4 vs 35.8 months in one report).",
        "Quality of life change at 12 weeks -2.1 points (95% CI -9.2 to 5.1), within the 10-point non-inferiority margin.",
        "Overall survival and toxicity not reported.",
    ]),
    "Conclusion (as reported): local RT to all metastases improved PFS without harming quality of life. The result contrasts with NRG-BR002 above; OLIGOMA was small and stopped early.",
], read=[("ASCO Post report", "https://ascopost.com/news/may-2026/local-radiotherapy-may-help-control-oligometastatic-breast-cancer/"),
         ("OncoDaily summary", "https://oncodaily.com/oncolibrary/breast-oncology/oligoma-trial"), ("EurekAlert release", "https://www.eurekalert.org/news-releases/1127634")],
   tags=["Randomised (phase not stated)", "Congress report only", "Stopped early"])

NORTHSTAR = E("NorthStar (MD Anderson-led; NCT03410043)", "osimertinib with or without local consolidative therapy (surgery and/or RT), metastatic EGFR-mutant NSCLC", [
    "Randomised 1:1 multicentre phase II; 119 patients (local therapy plus osimertinib 56: surgery 17, RT 33, both 6; osimertinib alone 63). ECOG 0-1, TKI-naive EGFR exon 19 deletion or L858R, or acquired T790M without prior third-generation TKI, no progression after 6-12 weeks of osimertinib induction. Primary endpoint: PFS.",
    "Elamin YY, Gandhi S, Antonoff M, et al. Ann Oncol 2025;36(suppl 2):S1614, ESMO 2025 LBA72. " + doi("10.1016/j.annonc.2025.09.086") + ". RT dose analysis: Gandhi SN, Chang E, Antonoff MB, et al. ELCC 2026, abstract LBA3. No journal paper seen.",
    ("Outcomes:", [
        "Median PFS 25.3 vs 17.5 months, HR 0.66 (95% CI 0.50-0.87), one-sided log-rank p=0.025. Overall survival not reported.",
        "Subgroups: more than 3 metastases 20.7 vs 15.9 months, HR 0.73 (0.45-1.20); exon 19 deletion 39.8 vs 22.8 months, HR 0.58 (0.33-1.0); L858R 19.1 vs 11.0 months, HR 0.60 (0.31-1.16); comprehensive vs partial local therapy 33.1 vs 15.1 months, HR 0.42 (0.19-0.90). Local control above 90%.",
        "Exploratory dose analysis (ELCC 2026): PFS 49.1 months with 75 Gy or more (n=14) vs 22.3 months below 75 Gy (n=16), HR 0.31 (0.14-0.70), p=0.006; the dose metric was not defined in the source.",
    ]),
    "Toxicity: three grade 3 events specific to local therapy (pneumonitis, arterial injury, empyema). RT cohort: pneumonitis grade 2 11.9%, grade 3 2.3%; oesophagitis grade 1 7.1%, grade 2 2.3%.",
    "Conclusion: local therapy after osimertinib induction prolonged PFS; the discussant noted the small, heterogeneous sample and the need for long-term toxicity data.",
], read=[("ESMO Daily Reporter", "https://dailyreporter.esmo.org/esmo-congress-2025/thoracic-malignancies/local-consolidative-therapy-combined-with-osimertinib-improves-progression-free-survival-in-metastatic-egfr-mutant-nsclc"),
         ("OncLive report", "https://www.onclive.com/view/adding-lct-to-osimertinib-improves-pfs-outcomes-local-control-rates-in-egfr-mutated-nsclc")],
   tags=["Randomised phase II", "Congress report only"])

ABLATE = E("ABLATE (Korea, KCSG-LU21-11; NCT05167851)", "lazertinib with or without upfront SBRT, synchronous oligometastatic (up to 5 lesions) EGFR-mutant NSCLC", [
    "Randomised, non-comparative multicentre phase II: no formal comparison between arms. 67 treatment-naive patients (lazertinib 34; lazertinib plus SBRT 33). Primary endpoint: PFS.",
    "Lee JB, Kim KH, Yoon S, et al. Lazertinib with stereotactic body radiotherapy in oligometastatic EGFR-mutant non-small-cell lung cancer (ABLATE trial). ESMO Open 2026;11(2):106057. " + doi("10.1016/j.esmoop.2025.106057") + " (a correction was linked on 10 March 2026).",
    "Median PFS 34.0 months (90% CI 19.2-not reached) with SBRT vs 24.8 months (15.7-not reached) with lazertinib alone; PFS at 12, 18 and 24 months 88%, 72% and 65% vs 71%, 65% and 50%. Objective response 58% vs 68%. Overall survival immature (3 deaths): median not reached vs 31.4 months.",
    "Toxicity: grade 3 or worse events 18% vs 9%; grade 1-2 pneumonitis in 4/33 (12%) with SBRT, no grade 3 or worse.",
    "Conclusion: upfront SBRT with lazertinib was feasible with manageable toxicity; the results are hypothesis-generating and a phase III trial is needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12874586/")], tags=["Randomised phase II (non-comparative)"])

ORCHESTRA = E("ORCHESTRA (Netherlands and UK; NCT01792934)", "tumour debulking (resection, RT and/or thermal ablation, aiming at 80% or more tumour reduction) plus first-line systemic therapy vs systemic therapy alone, multi-organ metastatic colorectal cancer", [
    "Investigator-initiated randomised 1:1 phase III, 28 hospitals, May 2013 to May 2023; 454 enrolled, 382 randomised (192 standard, 190 debulking) after clinical benefit from 3-4 cycles of first-line CAPOX or FOLFOX with or without bevacizumab; debulking of 80% or more had to be judged feasible by the MDT. Primary endpoint: overall survival. The share of patients debulked with RT or SBRT is in a supplementary table that was not read.",
    "ORCHESTRA Consortium (Gootjes EC, Adhin AA, Bakkerus L, ... Verheul HMW). Tumor debulking in combination with chemotherapy in multi-organ metastatic colorectal cancer: the ORCHESTRA randomized clinical trial. JAMA 2026 (online 16 March 2026). Two different DOIs were seen for the JAMA paper, so none is given here. First presented at ASCO 2024: J Clin Oncol 2024;42(17 suppl):LBA3502, "
    + doi("10.1200/JCO.2024.42.17_suppl.LBA3502") + ". Median follow-up 32.3 months.",
    ("Outcomes:", [
        "Median overall survival 27.5 (standard) vs 30.0 months (debulking), adjusted HR 0.88 (95% CI 0.70-1.10), p=0.26 (0.225 in the ASCO abstract).",
        "Median PFS 10.4 vs 10.5 months, adjusted HR 0.83 (0.67-1.02), p=0.08.",
        "In the debulking arm, 137 (72%) reached 80% or more debulking (73 radical), 25 were incompletely debulked and 28 had no attempt; exploratory median overall survival 16.8 months with incomplete debulking. 6 months or more of chemotherapy was completed by 64% vs 77%.",
    ]),
    "Toxicity: grade 2 or worse serious adverse events 101 (53%) vs 74 (39%), p=0.006; risk difference 14.62% (95% CI 4.21-25.03).",
    "Conclusion: debulking added to first-line systemic therapy did not improve overall survival in multi-organ metastatic colorectal cancer and should not be standard of care. The trial enrolled multi-organ disease, unlike most of the oligometastatic trials on this page.",
], read=[("ASCO 2024 abstract", "https://ace.asco.org/content/457010/abstract/234191"), ("accepted manuscript record (University of Southampton)", "https://eprints.soton.ac.uk/510709/"),
         ("MDedge report", "https://mdedge.com/content/tumor-debulking-fails-boost-survival-metastatic-crc")],
   tags=["Phase III", "Accepted manuscript and congress abstract read"])

CORE = E("CORE (UK and Australia; ISRCTN45961438, NCT02759783)", "standard of care with or without SBRT, 1-3 oligometastases from breast cancer, prostate cancer or NSCLC", [
    "Randomised 1:1 phase II/III, multicentre, open label (registry); minimisation by primary site and centre; stratified by ER status (breast), EGFR status (NSCLC) and endocrine-naive vs castration-resistant disease (prostate). Primary endpoint: PFS (RECIST). 245 enrolled (target about 206), 7 October 2016 to 28 February 2019. SBRT dose by site and nearby organs (on average 3 fractions over 5 days; up to 8 fractions over 19 days); Persson 2024 lists 24-60 Gy in 3-8 fractions for metachronous oligorecurrence with 1-3 metastases in 1-2 organs. Chief investigator Khoo V (Royal Marsden); ICR-CTSU; funded by CRUK.",
    "Primary results abstract: Khoo V, Kirby A, Ahmed M, Dewan M, Van As N, Franks K, et al. CORE - standard of care +/- stereotactic body radiotherapy for oligometastases - primary results. Radiother Oncol 2023;182(Suppl 1):S627 (ESTRO 2023 late-breaking).",
    "Results not readable: the ESTRO abstract page is offline, the registry lists no results and no journal paper was found. Persson 2024 notes significantly lower completion of standard care in the SBRT arm.",
], read=[("ISRCTN record", "https://www.isrctn.com/pdf/ISRCTN45961438"), ("ICR-CTSU page", "https://www.icr.ac.uk/research-and-discoveries/centres-and-strategic-collaborations/clinical-trials-and-statistics-unit-icr-ctsu/detail/core"),
         ("Persson 2024, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11654405")],
   tags=["Randomised phase II/III", "Results not readable"])

HALT = E("HALT (UK-led with EORTC and SAKK; ISRCTN53398136, NCT03256981)", "SBRT plus continued TKI vs TKI alone, oligoprogressive oncogene-addicted NSCLC", [
    "Randomised 2:1 phase II/III with seamless move to phase III. Stage IV NSCLC with an actionable mutation responding to TKI, then oligoprogression (up to 3 sites, amended in October 2021 to up to 5). Primary endpoint: PFS (composite). Recruitment October 2017 to July 2023; final enrolment 113 on the registry (registered or randomised not stated). Planned completion 31 December 2027.",
    "Progress abstracts: McDonald F, Guckenberger M, Popat S, Faivre-Finn C, Andratschke N, et al. Lung Cancer 2020;139(Suppl):S92 and Lung Cancer 2021;156(Suppl):S70-S71. No results as of December 2026 (registry status ongoing, last edited 9 November 2026).",
], read=[("ISRCTN record", "https://www.isrctn.com/pdf/ISRCTN53398136"), ("progress abstract (Christie repository)", "https://christie.openrepository.com/entities/publication/e4ae6aef-c890-4105-b819-b4685646f35b")],
   tags=["Protocol only / ongoing"])

STEREOSEIN = E("STEREO-SEIN (France; NCT02089100)", "SBRT to all metastases plus systemic therapy vs systemic therapy, oligometastatic breast cancer", [
    "Randomised open-label phase III; primary endpoint PFS (at least 5 years of follow-up); secondary local failure and overall survival. Started 26 February 2014; 154 enrolled (280 planned); active, not recruiting since 17 March 2026; primary completion estimated October 2033. No results.",
    "Described as an ongoing phase III trial (with TAORMINA, NCT05377047) by Leblanc J, et al. Breast 2025, " + doi("10.1016/j.breast.2025.104546") + ".",
], read=[("registry record (DataLookout)", "https://dashboard.datalookout.com/trial/NCT02089100"), ("Leblanc 2025, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12329079")],
   tags=["Protocol only / ongoing"])

OLIGORARE = E("OligoRARE (EORTC 1945; NCT04498767)", "SBRT plus standard of care vs standard of care, rare oligometastatic cancers", [
    "Randomised open-label international phase III; 200 patients planned; primary endpoint overall survival. Listed as recruiting (page last updated February 2021); no results found as of December 2026.",
], read=[("Anticancer Fund trial page", "https://www.anticancerfund.org/en/trials/radiotherapy-patients-rare-oligometastatic-cancers")], tags=["Protocol only / ongoing"])

OLIGOCARE_REG = E("ESTRO-EORTC E2-RADIatE OligoCare cohort (2026 interim analysis)", "local control after SABR for oligometastases in routine practice", [
    "Prospective observational registry; 2,805 enrolled, 2,447 analysed from 57 institutions; prostate 41.7%, NSCLC 21.7%, colorectal 21.2%, breast 15.4%. Median follow-up 31 months.",
    "Joye I, Ricardi U, Scorsetti M, Alongi F, et al. (last author Ost P). Local control in oligometastatic cancer patients following metastasis-directed stereotactic ablative radiotherapy: an interim analysis of ESTRO EORTC E2-RADIatE OligoCare cohort. Radiother Oncol 2026;220:111545. " + doi("10.1016/j.radonc.2026.111545") + ".",
    "Local progression 5.0% at 1 year and 11.4% at 3 years. In patients with a single lesion (n=1,714), each 10 Gy EQD2 increase in PTV minimum dose: HR 0.89 (97.5% CI 0.82-0.98), p=0.005, the only independent predictor. De novo vs repeat oligometastatic disease HR 0.65 (0.47-0.91), p=0.004, largely dose-driven. Colorectal vs prostate HR 2.63 (1.71-4.05), p<0.001.",
    "Conclusion: SABR gave durable local control in routine practice; PTV minimum dose was the key technical factor, and colorectal metastases did worse.",
], read=[("abstract (University of Turin)", "https://iris.unito.it/handle/2318/2146711"), ("abstract (University of Brescia)", "https://iris.unibs.it/handle/11379/650130")],
   tags=["Prospective registry", "Not randomised", "Abstract only"])

VANWERK = E("van Werkhoven 2024 (systematic review)", "toxicity of SBRT for abdominal and pelvic lymph node oligometastases", [
    "PRISMA review; 35 studies (26 retrospective, 7 prospective, 2 mixed), 1,512 patients; no pooled meta-analysis.",
    "van Werkhoven LA, Cammareri E, Hoogeman MS, Nout RA, Milder MTW, Nuyttens JJME. Stereotactic body radiation therapy on abdominal-pelvic lymph node oligometastases: a systematic review on toxicity. Acta Oncol 2024;63:822-832. " + doi("10.2340/1651-226X.2024.40681") + ".",
    "Late grade 3 toxicity 0.6%, acute grade 3 0.2%; late and acute grade 4 0.1% each; no grade 5 reported. Nearly half of the late grade 3 or worse events followed re-irradiation, and all followed BED10 of 72 Gy or more.",
], read=[("full text (Acta Oncologica)", "https://medicaljournalssweden.se/actaoncologica/article/download/40681/48129?inline=1")],
   tags=["Systematic review", "Mostly retrospective studies"])

WOLVERINE_LINE = ("<p><b>WOLVERINE individual patient data meta-analysis (X-MET consortium).</b> Tang C, et al. Lancet Oncol 2026 (volume and pages not seen). 7 randomised trials of metastasis-directed therapy added to standard care in oligometastatic prostate cancer (named: STOMP, ORIOLE, SABR-COMET, ARTO, RADIOSA and the EXTEND prostate baskets), 574 men. "
                  "Median PFS gain 7.6 months, radiological PFS gain 4.9 months and castration resistance-free survival gain 2.5 months; no pooled HRs or overall survival were given in the source. Grade 3 or worse adverse events were similar, with no grade 5 in either arm. Read at: "
                  + a("https://ascopost.com/articles/2026/02-february/metastasis-directed-therapy-for-oligometastatic-prostate-cancer/", "ASCO Post report")
                  + ". <span class=\"neoro-tag\">IPD meta-analysis</span> <span class=\"neoro-tag\">Numbers from a news report</span> See " + PROSTATE_OLIGO + ".</p>")

CONTEXT_SINGLE_ARM = ("<p><b>Single-arm studies (context, not level 1).</b> BRIGHTSTAR (MD Anderson): brigatinib plus local consolidative therapy in ALK-rearranged NSCLC, 34 patients, 32 (94%) completed local therapy; median PFS 66 months, 5-year PFS 51% (WCLC 2025; read at "
                      + a("https://www.mdanderson.org/newsroom/research-highlights/---brigatinib-with-local-therapy-can-potentially-improve-outcome.h00-159779601.html", "MD Anderson news") + "). "
                      "Tang 2025 (MD Anderson, Lancet Oncol 2025): SBRT to all sites without systemic therapy for 1-5 metastases of clear-cell renal cell carcinoma, 121 patients, 5 fractions or fewer at 7 Gy or more; median follow-up 36.3 months; median PFS 17.7 months (95% CI 14.9-22.4) and median systemic therapy-free survival 34.0 months (28.3-54.1); grade 2 or worse possibly related toxicity 21%, no treatment-related deaths (read at "
                      + a("https://ascopost.com/articles/2025/09-september/metastasis-directed-radiotherapy-for-oligometastatic-clear-cell-renal-cell-carcinoma/", "ASCO Post report")
                      + "). NeoRO found no randomised trial of metastasis-directed therapy in renal cell carcinoma beyond the EXTEND renal basket, nor in melanoma, sarcoma or SCLC. <span class=\"neoro-tag\">Single-arm phase II</span> <span class=\"neoro-tag\">Numbers from news reports</span></p>")


def oligometastases():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no page on oligometastatic disease. It brings together the definitions and classification of oligometastatic disease, the guidelines, "
             "the randomised trials of metastasis-directed therapy (mostly SABR) across tumour types, and the meta-analyses. Site-specific trials are cross-referenced to their own pages: prostate cancer to "
             + PROSTATE_OLIGO + ", lung oligometastases (SAFRON II) to " + LUNG_M + ", liver metastases (LAVA-CRLM) to " + LIVER + ", and spine SBRT dose (24 Gy x1 vs 9 Gy x3) to " + SRS_SPINE + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Definitions:</b> ESTRO-EORTC (2020) classify oligometastatic disease into nine states (synchronous, metachronous, repeat, induced; oligorecurrence, oligoprogression, oligopersistence); ESTRO-ASTRO (2020) set no fixed maximum but treat up to 5 lesions as the working limit, with SBRT-level technique and BED10 above 100 Gy where safe.</li>
<li><b>Early positive trials:</b> SABR-COMET (multi-histology), the Gomez and Iyengar NSCLC trials, CURB in oligoprogressive NSCLC, EXTEND and ESO-Shanghai 13 were randomised phase II trials with PFS (and in SABR-COMET and Gomez, overall survival) gains. In EGFR-mutant NSCLC, SINDAS and NROG-002 (phase III, China) were positive (SINDAS carries an expression of concern), and NorthStar (randomised phase II, 2025 congress report) found longer PFS with local therapy after osimertinib.</li>
<li><b>Recent negative trials:</b> in 2026, NRG-LU002 (NSCLC on maintenance, mostly immunotherapy) and NRG-BR002 (breast) found no PFS or survival gain, SARON improved PFS but not survival, and LONESTAR (with immunotherapy) closed for futility; benefit in breast and renal cancer was also absent in EXTEND. ORCHESTRA (phase III) found no survival gain from debulking multi-organ colorectal metastases.</li>
<li><b>Breast cancer is unsettled:</b> OLIGOMA (87 patients, stopped early, 2026 congress report) found longer PFS with SBRT to all metastases (HR 0.48), against the negative NRG-BR002; STEREO-SEIN has not reported.</li>
<li><b>Meta-analyses and toxicity:</b> a 2026 meta-analysis of randomised trials found better PFS and survival with metastasis-directed therapy, but its search predates the negative 2026 trials; pooled grade 3-5 toxicity of SABR in prospective trials was under 2%, and the 2026 OligoCare registry reported 11.4% local progression at 3 years.</li>
<li><b>Guidelines:</b> ASTRO/ESTRO 2023 recommend local therapy for up to 5 metastases in NSCLC when safe for all sites (strong); NHS England commissions SABR for 1-3 metachronous extracranial metastases; ESMO 2026 (breast, pre-proof) allows ablation case by case [II, C]; OMEC-4 (2024) defines oligometastatic oesophagogastric cancer. Phase III trials (SABR-COMET-3 and -10, OligoRARE) have not reported. <i>Second pass (22 December 2026): LONESTAR, ESO-Shanghai 13 and NRG-LU002 entries were corrected; see the notes in each entry.</i></li>
</ul>""")
    xref_prostate = HTML("top", "<p><b>Prostate cancer.</b> The randomised trials of metastasis-directed therapy in oligometastatic prostate cancer (STOMP, ORIOLE, ARTO and others) are on " + PROSTATE_OLIGO
                         + ". The EXTEND prostate baskets are given in the EXTEND entry above. A 2024 meta-analysis of 7 phase II randomised trials (559 participants; Persson AE, Hallqvist A, Larsen LB, et al. Radiat Oncol 2024, "
                         + doi("10.1186/s13014-024-02559-7") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11654405", "full text (PMC)")
                         + ") found a pooled PFS HR of 0.31 (95% CI 0.21-0.45) from 4 trials (ORIOLE/STOMP, SABR-COMET, ARTO, EXTEND; 314 participants), grade 3 or worse toxicity RR 0.78 (0.37-1.65) and no grade 5 events, with low (PFS) to moderate (overall survival) GRADE certainty.</p>")
    xref_other = HTML("top", "<p><b>Other site pages.</b> SAFRON II (28 Gy x1 vs 48 Gy in 4 SABR for lung oligometastases) is on " + LUNG_M + "; LAVA-CRLM (microwave ablation vs SBRT for colorectal liver metastases) is on "
                      + LIVER + "; the MSKCC trial of 24 Gy x1 vs 9 Gy x3 for oligometastases is on " + SRS_SPINE + "; the bone guidelines' statements on oligometastatic bone lesions are on " + BONE
                      + "; and SBRT combined with targeted therapy or immunotherapy is on " + wiki("Palliation/Radiotherapy_with_systemic_therapy", "Radiotherapy with systemic therapy") + ".</p>")
    parts = [
        intro, top,
        '<h2 id="Definitions">Definitions and classification</h2>', ESTRO_EORTC, ESTRO_ASTRO, OLIGOCARE_ENDPOINTS,
        '<h2 id="Guidelines">Guidelines and commissioning</h2>', ASTRO_NSCLC, NHS,
        S("top", "The NHS England evaluation", [CTE]),
        OTHER_OLIGO_G,
        '<h2 id="Randomized">Randomised trials</h2>',
        '<h3 id="Multi-histology">Several tumour types</h3>', S("top", "", [SABRCOMET, EXTEND_AGG, EXTEND_PANC]),
        '<h3 id="NSCLC">Non-small cell lung cancer</h3>',
        S("top", "Consolidation after first-line systemic therapy", [GOMEZ, IYENGAR, LU002, SARON, LONESTAR],
          intro="In order of publication; SARON and LONESTAR have been reported only at congresses."),
        S("top", "EGFR-mutant NSCLC", [SINDAS, NROG002, NORTHSTAR, ABLATE],
          intro="NorthStar has been reported only at congresses; ABLATE did not compare its arms formally."),
        '<h3 id="Breast">Breast cancer</h3>', S("top", "", [BR002, OLIGOMA],
                                                  intro="The two trials point in different directions: NRG-BR002 (phase II, 125 patients) was negative; OLIGOMA (87 patients, stopped early, congress report only) found longer PFS."),
        '<h3 id="Oligoprogression">Oligoprogression</h3>', S("top", "", [CURB, STOP]),
        '<h3 id="Oesophagus">Oesophageal cancer</h3>', S("top", "", [ESO13]),
        '<h3 id="Colorectal">Colorectal cancer: debulking of multi-organ disease</h3>', S("top", "", [ORCHESTRA]),
        '<h3 id="Prostate">Prostate cancer and other sites</h3>', xref_prostate, HTML("top", WOLVERINE_LINE), xref_other, HTML("top", CONTEXT_SINGLE_ARM),
        '<h3 id="Ongoing">Ongoing trials and trials without readable results</h3>', S("top", "", [COMET3, COMET10, OLIGORARE, STEREOSEIN, HALT, CORE],
                                                            intro="No results found as of December 2026, except CORE, whose 2023 results abstract could not be read."),
        '<h2 id="Meta-analyses">Meta-analyses</h2>',
        S("top", "", [MA_RCT_2026, LEHRER, WILLMANN, TAN, BRUNETTI]),
        '<h2 id="Registries">Registries and toxicity reviews</h2>',
        S("top", "", [OLIGOCARE_REG, VANWERK], intro="Not randomised; they describe local control and toxicity of SABR in routine practice."),
    ]
    write_page("Palliation/Oligometastases", "Radiation Oncology/Palliation/Oligometastases",
               "New NeoRO page: oligometastases. ESTRO-EORTC 2020 and ESTRO-ASTRO 2020 definitions, OligoCare 2026 endpoints; ASTRO/ESTRO 2023 NSCLC, NHS England 2020 policy and CtE evaluation, RCC/prostate/cervix/bladder/ESMO 2026 breast/OMEC-4 guidance; SABR-COMET, EXTEND (with Eur Urol 2025 prostate baskets), Gomez, Iyengar, NRG-LU002 (JCO 2026), SARON, LONESTAR (corrected), SINDAS, NROG-002, NorthStar, ABLATE, NRG-BR002, OLIGOMA, CURB, STOP, ESO-Shanghai 13 (corrected), ORCHESTRA; ongoing SABR-COMET-3/-10, OligoRARE, STEREO-SEIN, HALT, CORE; meta-analyses (Radiat Oncol 2026, Lehrer 2021, Willmann 2025, Tan 2024, Brunetti 2026, WOLVERINE IPD); OligoCare registry 2026, van Werkhoven 2024 nodal SBRT toxicity",
               D, parts)


# ================================================================ guidelines hub page

def guidelines():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no single list of palliative RT guidelines. It lists the current guidelines by topic, with one to three key recommendations each and the strength or level labels where the guideline gives them. "
             "The full guideline boxes are on the topic pages linked under each heading. All recommendations are summarised in NeoRO's words; check the source before quoting.</p>")
    top = HTML("top", """<h3>Where the guidelines stand now (December 2026)</h3>
<ul>
<li><b>Bone metastases:</b> ASTRO 2024, ESMO 2020, ESTRO-ACROP 2022 and the RCR fourth edition all support a single 8 Gy fraction for uncomplicated painful bone metastases; ASTRO also lists 20 Gy in 5, 24 Gy in 6 and 30 Gy in 10, and conditionally recommends SBRT for selected patients.</li>
<li><b>Spinal cord compression and brain metastases</b> guidelines were reviewed on NeoRO on 2026-12-21 (NICE NG234 2023, ASTRO 2024, ESTRO 2024; ASTRO 2022, ASCO-SNO-ASTRO 2022, EANO-ESMO 2021); this pass adds DEGRO 2024 (breast cancer brain metastases), the CNS 2025 update on systemic therapies, ESMO 2026 (metastatic breast cancer, pre-proof) and the 2026 international MSCC consensus on definitions and endpoints.</li>
<li><b>Leptomeningeal metastases and haematological malignancies:</b> EANO-ESMO 2023 advise focal RT for circumscribed, symptomatic lesions and do not regard WBRT as standard for newly diagnosed disease; SNO-ASCO 2024 discuss proton craniospinal RT for selected patients. ILROG 2020 lists short palliative schedules for lymphoma, myeloma and leukaemia.</li>
<li><b>Chest, SVC and dysphagia:</b> ASTRO 2018 recommends concurrent chemotherapy with moderately hypofractionated palliative thoracic RT for selected stage III NSCLC; ESMO 2023 recommends stenting for SVC obstruction; NICE (2023) advises against routine RT after oesophageal stenting.</li>
<li><b>Re-irradiation and oligometastases:</b> ESTRO-EORTC 2022 define re-irradiation types; the American Radium Society (2025) set appropriateness criteria for lung re-irradiation and ReCOG/ESTRO/ASTRO (2026) for head and neck re-irradiation; ASTRO/ESTRO 2023 cover oligometastatic NSCLC and OMEC-4 (2024) oligometastatic oesophagogastric cancer.</li>
<li><b>Trial endpoints:</b> 2026 consensus statements update the endpoints for bone metastasis trials, define endpoints for MSCC trials and propose new endpoints for oligometastasis trials.</li>
<li><b>General:</b> ASCO 2024 recommends early specialist palliative care. A UK RCR palliative RT guideline is in consultation draft and is listed only as forthcoming.</li>
</ul>""")

    general = G("top", "General palliative care and end of life", [
        ("ASCO 2024", "Refer patients with advanced cancer to interdisciplinary specialist palliative care early, alongside active treatment.", "Moderate / strong"),
        ("ASCO 2024", "Offer dedicated specialist palliative care to patients with unaddressed physical, psychosocial or spiritual distress.", "Low / weak"),
        ("Prognostic tools (Tam 2024)", "A systematic review with graded recommendations (not a society guideline): published prognostic models can inform the decision to prescribe palliative RT, and life-expectancy estimates can guide SBRT and re-irradiation decisions.", "Quality moderate; strength moderate"),
    ], "Sources: Sanders JJ, Temin S, Ghoshal A, et al. J Clin Oncol 2024;42(19):2336-2357 (" + doi("10.1200/JCO.24.00542") + ", " + pm(38748941) + "; wording read in a CAPC-hosted table, check the JCO paper before quoting); Tam A, et al. Cancers 2024;16(9):1654 ("
       + doi("10.3390/cancers16091654") + "). Full boxes on " + OVERVIEW + ". Summarised in NeoRO's words.")

    bone = G("top", "Bone metastases", [
        ("ASTRO 2024", "Conventional palliative RT: 8 Gy x1, 20 Gy in 5, 24 Gy in 6 or 30 Gy in 10 fractions (strong; high). SBRT 12-16 Gy x1 for non-spine sites or 24 Gy in 2 for spine (strong; moderate), conditionally recommended over conventional RT for ECOG 0-2 patients without planned surgery or neurological symptoms (conditional; moderate).", ""),
        ("ESMO 2020", "A single 8 Gy fraction is recommended for painful uncomplicated bone metastases.", "I, A"),
        ("ESTRO-ACROP 2022", "Standard fractionation is a single 8 Gy fraction (grade A, level 1); randomised trials do not support routine SBRT for painful metastases (grade A, level 1); for diffuse pain from multiple metastases consider single-fraction hemibody or wide-field RT (grade A, level 1b).", ""),
        ("RCR fourth edition", "8 Gy single fraction for uncomplicated localised bone pain (grade A, level 1a); retreatment with 8 Gy x1 or 20 Gy in 5 if pain persists after 4-6 weeks (grade B). ASTRO Choosing Wisely 2014: do not routinely use more than 10 fractions.", ""),
        ("ESMO 2026, metastatic breast cancer (pre-proof)", "RT for bone lesions at moderate fracture risk or with moderate to severe pain [I, A]; a single 8 Gy fraction for uncomplicated bone metastases [I, A]; RT after stabilisation or separation surgery for MSCC [III, B].", ""),
    ], "Sources: Alcorn S, Artal Cortes A, Bradfield L, et al. Pract Radiat Oncol 2024;14(5):377-397 (" + doi("10.1016/j.prro.2024.04.018") + ", " + pm(38788923)
       + "; developed with ASCO and the Musculoskeletal Tumor Society, endorsed by CARO, ESTRO, MSTS and RANZCR; the ASTRO grades have not been checked against the journal text, which NeoRO could not open; grades read in the " + a("https://assets.ctfassets.net/07cwnclyy106/1Srxu0Ev30olVrPXlaAwWT/6a3d37cb3148eaee996a6eeb346d0067/EGT-727.v2_Download.pdf", "ECRI Guidelines Trust summary") + "); Coleman R, Hadji P, Body J-J, et al. Ann Oncol 2020;31(12):1650-1663 ("
       + doi("10.1016/j.annonc.2020.07.019") + "); van der Velden J, et al. Radiother Oncol 2022;173:197-206 (" + doi("10.1016/j.radonc.2022.05.024") + ") and Oldenburger E, et al. Radiother Oncol 2022;173:240-253 (" + doi("10.1016/j.radonc.2022.06.002")
       + "); RCR Radiotherapy dose fractionation, fourth edition, " + a("https://www.rcr.ac.uk/media/bx5l5jjt/19-bone-metastases-radiotherapy-dose-fractionation-fourth-edition.pdf", "chapter 19") + "; Hahn C, et al. Pract Radiat Oncol 2014;4(6):349-355 ("
       + doi("10.1016/j.prro.2014.06.003") + "); de Azambuja E, Barrios CH, Bartsch R, et al. Ann Oncol 2026 (" + doi("10.1016/j.annonc.2026.05.707") + "; journal pre-proof, final text may differ). Full boxes on " + BONE + ". Summarised in NeoRO's words.")

    mscc = G("top", "Spinal cord compression", [
        ("NICE NG234 (2023)", "MRI within 24 hours when compression is suspected; urgent RT within 24 hours for compression not suitable for surgery; use a single 8 Gy fraction, considering more fractions for people at high risk of side effects.", ""),
        ("ASTRO 2024", "RT is strongly recommended for spinal cord or cauda equina compression, with dexamethasone; surgery then postoperative RT is conditionally recommended over RT alone; conventional doses 8 Gy x1, 16 Gy in 2, 20 Gy in 5 or 30 Gy in 10.", ""),
        ("ESTRO 2024 (spine SBRT)", "SBRT is not recommended for symptomatic spinal cord or cauda equina compression.", "Strong / high"),
        ("International MSCC consensus 2026 (trial definitions, not treatment)", "Delphi among experts from 20 countries after a systematic review of prospective MSCC trials; 49 statements agreed: definitions of clinical, radiological and impending MSCC (Bilsky scale), baseline and follow-up assessment of pain, motor and sensory function, ambulation and sphincter function, response criteria, core and secondary endpoints, and minimum reporting of surgery and RT toxicity. Statement wording not read (abstract only). Wong HCY, Choi JI, Marta GN, et al. Lancet Oncol 2026;27(2):e111-e122 (" + doi("10.1016/S1470-2045(25)00602-3") + ").", ""),
    ], "Sources: NICE guideline NG234, 6 September 2023 (" + a("https://www.nice.org.uk/guidance/NG234/chapter/recommendations", "recommendations") + "); Alcorn S, et al. Pract Radiat Oncol 2024 ("
       + doi("10.1016/j.prro.2024.04.018") + "); Guckenberger M, Andratschke N, Belka C, et al. Radiother Oncol 2024;190:109966 (" + doi("10.1016/j.radonc.2023.109966") + "). Full boxes on " + MSCC + " and " + SRS_SPINE
       + " (reviewed 2026-12-21). Summarised in NeoRO's words.")

    brain = G("top", "Brain metastases", [
        ("ASTRO 2022", "SRS for up to 4 intact metastases in patients with ECOG 0-2 (strong; high-quality evidence); routine WBRT added to SRS for limited metastases is not recommended (strong; high).", ""),
        ("ASCO-SNO-ASTRO 2022", "For 1-4 unresected metastases, offer SRS alone rather than WBRT or SRS plus WBRT, except for small cell carcinoma (evidence intermediate; recommendation moderate). With WBRT, offer memantine and hippocampal avoidance when expected survival is 4 months or more (evidence high; recommendation strong).", ""),
        ("EANO-ESMO 2021", "SRS is recommended for 1-4 metastases and to the resection cavity.", "EANO I, A; ESMO I, A"),
        ("DEGRO 2024 (breast cancer)", "Up to 4 metastases: SRS or SRT whatever the subtype and systemic therapy; 5-10 intact metastases (cumulative volume under 15 ml): SRS should be considered, WBRT an alternative; more than 10: WBRT generally recommended; WBRT may be postponed with reassessment at 8-12 weeks for asymptomatic disseminated disease on tucatinib/trastuzumab/capecitabine or trastuzumab deruxtecan; caution with SRS or SRT within 7 days before or 21 days after antibody-drug conjugates. The guideline gives no evidence grades.", ""),
        ("CNS 2025 update (emerging therapies)", "Level I: icotinib with WBRT for EGFR-mutant NSCLC with 3 or more untreated brain metastases (the supporting trial compared icotinib with WBRT); gefitinib added to WBRT when EGFR/ALK status is unknown; ipilimumab plus nivolumab, used without RT, for asymptomatic untreated melanoma brain metastases; temozolomide or chloroquine with WBRT not recommended for breast cancer. Level III: immune checkpoint inhibitors with RT for NSCLC brain metastases.", ""),
        ("ESMO 2026, metastatic breast cancer (pre-proof)", "SRT recommended over WBRT [I, A]; SRT given at the same time as antibody-drug conjugates cannot be recommended [IV, D]; continue ongoing systemic therapy after SRT without extracranial progression [III, A].", ""),
    ], "Sources: Gondi V, Bauman G, Bradfield L, et al. Pract Radiat Oncol 2022 (" + pm(35534352) + "); Vogelbaum MA, Brown PD, Messersmith H, et al. Neuro Oncol 2022;24(3):331-357 (" + doi("10.1093/neuonc/noab262")
       + "); Le Rhun E, Guckenberger M, Smits M, et al. Ann Oncol 2021;32(11):1332-1347 (" + doi("10.1016/j.annonc.2021.07.016") + "); Borm KJ, Behzadi ST, Hörner-Rieber J, et al. Strahlenther Onkol 2024 (" + doi("10.1007/s00066-024-02202-0")
       + ", " + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10965583/", "full text") + "); Huntoon K, Elder JB, Finger G, et al. Neurosurgery 2025 (" + doi("10.1227/neu.0000000000003383") + ", "
       + a("https://2020tumorsection.cns.org/Assets/f4f0fc51-acbc-4a40-8eb1-571fda4a80fc/638786655262870000/brain-mets-et-update-pdf", "advance PDF") + "); de Azambuja E, et al. Ann Oncol 2026 (" + doi("10.1016/j.annonc.2026.05.707")
       + "; pre-proof). Full boxes on " + BM_GUIDE + " (reviewed 2026-12-21 and updated again on 2026-12-22). Summarised in NeoRO's words.")

    lepto = G("top", "Leptomeningeal metastases from solid tumours", [
        ("EANO-ESMO 2023", "Focal RT should be considered for circumscribed lesions, particularly symptomatic ones; WBRT can be considered for extensive nodular or symptomatic linear disease. The text adds that WBRT should not be regarded as standard of care for newly diagnosed leptomeningeal metastases and that photon craniospinal RT is rarely an option in adults. No graded recommendation on craniospinal RT.", "EANO IV, NA; ESMO V, NA"),
        ("SNO-ASCO 2024 (consensus review, not graded)", "Involved-field RT (partial or whole brain, focal spine; typically 20-30 Gy in 5-10 fractions) is palliative and has not been shown to improve survival. Photon craniospinal RT is too toxic for most adults. Proton craniospinal RT may be considered for patients with reasonable performance status, good-risk disease and potentially controllable extracranial disease when durable craniospinal control is the goal.", ""),
        ("DEGRO 2024 (breast cancer)", "Symptomatic leptomeningeal carcinomatosis: local RT (WBRT, involved-field SRS/SRT or local spinal RT) with systemic therapy; craniospinal RT may be considered for disseminated disease in good general condition with limited, stable disease outside the CNS. No evidence grades given.", ""),
    ], "Sources: Le Rhun E, Weller M, van den Bent M, et al. ESMO Open 2023;8(5):101624 (" + doi("10.1016/j.esmoop.2023.101624") + ", " + pm(37863528) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/10619142", "full text")
       + "); Wilcox JA, Chukwueke UN, Ahn MJ, et al. Neuro Oncol 2024;26(10):1781-1804 (" + doi("10.1093/neuonc/noae103") + ", " + pm(38902944) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11449070", "full text")
       + "); Borm KJ, et al. Strahlenther Onkol 2024 (" + doi("10.1007/s00066-024-02202-0") + "). Full boxes and the randomised proton craniospinal trial on " + LEPTO + ". Summarised in NeoRO's words.")

    haem = G("top", "Haematological malignancies", [
        ("ILROG 2020 (COVID-19 emergency guideline)", "Indolent lymphoma, symptomatic palliation: standard 4 Gy in 2, emergency option 4 Gy x1 (20 Gy in 5 for cord compression). Aggressive lymphoma, symptomatic palliation: 25 Gy in 5 if life expectancy is 3 months or more, 8 Gy x1 if less; chemorefractory aggressive lymphoma 30 Gy in 6. Symptomatic myeloma: 8 Gy x1 without cord compression, 20 Gy in 5 with it. Leukaemia: cranial leptomeningeal disease 8 Gy in 2; focal spinal leptomeningeal disease or symptomatic chloroma outside the CNS 12 Gy in 3. Mycosis fungoides: 8-12 Gy in 2-3 weekly 4 Gy fractions. The authors stress that these schedules were for the pandemic emergency.", ""),
        ("ILROG 2018 (plasmacytoma and myeloma; chloroma)", "Definitive RT is standard for solitary plasmacytoma, and palliative RT has a supportive role in multiple myeloma; separate ILROG guidance covers extramedullary leukaemia (chloroma). The palliative dose recommendations were not read (abstracts only).", ""),
    ], "Sources: Yahalom J, Dabaja BS, Ricardi U, et al. Blood 2020;135(21):1829-1832 (" + doi("10.1182/blood.2020006028") + ", " + pm(32275740) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7243146/", "full text")
       + "); Tsang RW, Campbell BA, Goda JS, et al. Int J Radiat Oncol Biol Phys 2018;101(4):794-808 (" + doi("10.1016/j.ijrobp.2018.05.009") + ", " + pm(29976492) + "); Bakst RL, Dabaja BS, Specht LK, Yahalom J. Int J Radiat Oncol Biol Phys 2018;102(2):314-319 ("
       + doi("10.1016/j.ijrobp.2018.05.045") + ", " + pm(30191865) + "). Trials and reviews on " + HAEM + ". Summarised in NeoRO's words.")

    rtsys = G("top", "Radiotherapy combined with targeted therapy or immunotherapy", [
        ("EORTC-ESTRO OligoCare 2023", "Systematic review and Delphi among 28 experts on metastasis-directed SBRT with targeted therapy or immunotherapy: risk mitigation, whether and how long to interrupt systemic therapy around SBRT, and dose adjustment. The drug-by-drug recommendations were not read (abstract only).", ""),
        ("DEGRO 2024 and ESMO 2026 (breast cancer brain metastases)", "Caution with SRS or SRT within 7 days before or 21 days after antibody-drug conjugates (DEGRO); SRT given at the same time as antibody-drug conjugates cannot be recommended (ESMO 2026, pre-proof) [IV, D].", ""),
    ], "Sources: Kroeze SGC, Pavic M, Stellamans K, et al. Lancet Oncol 2023;24(3):e121-e132 (" + doi("10.1016/S1470-2045(22)00752-5") + ", " + pm(36858728) + "); DEGRO and ESMO as above. Trials and meta-analyses on " + RTSYS + ". Summarised in NeoRO's words.")

    endpoints = G("top", "Endpoints for palliative RT trials (consensus, not treatment guidance)", [
        ("Bone metastases, second update (2026)", "Consensus on 38 of 49 statements: quality of life in all trials; net pain relief and skeletal-related events added as endpoints; ESTRO-ACROP definitions of complicated and uncomplicated bone metastases; minimum baseline pain 2/10; pain flare assessed at 7-10 days; pain response at 1, 2 and 3 months; follow-up reduced after 6 months.", ""),
        ("MSCC (2026)", "Definitions of clinical, radiological and impending MSCC and core endpoints for trials and audits (see the spinal cord compression box above).", ""),
        ("Oligometastases, EORTC-ESTRO OligoCare (2026)", "Per a press report: progression-free survival judged inadequate for trials of metastasis-directed therapy; proposed endpoints are systemic therapy-free survival and polymetastatic progression-free survival.", ""),
    ], "Sources: International consensus on palliative radiotherapy endpoints for future clinical trials in bone metastases: a second update. Radiother Oncol 2026;214:111300 (" + a("https://researchinformation.umcutrecht.nl/en/publications/international-consensus-on-palliative-radiotherapy-endpoints-for-/", "abstract")
       + "; key points from the ASTRO 2025 abstract); Wong HCY, et al. Lancet Oncol 2026 (" + doi("10.1016/S1470-2045(25)00602-3") + "); Widder J, et al. Lancet Oncol 2026 (" + doi("10.1016/S1470-2045(26)00075-6")
       + "). Full entries on " + BONE + ", " + MSCC + " and " + OLIGO + ". Summarised in NeoRO's words.")

    thoracic = G("top", "Thoracic palliation (lung cancer)", [
        ("ASTRO 2018", "Incurable stage III NSCLC, chemotherapy candidates, ECOG 0-2, life expectancy 3 months or more: concurrent platinum doublet with moderately hypofractionated palliative thoracic RT rather than either alone. Routine concurrent chemoradiation for stage IV is not recommended.", "Strong; moderate"),
        ("ESMO 2023 (NSCLC)", "EBRT is indicated for haemoptysis and symptomatic airway obstruction [III, B]; high-dose RT does not give greater palliation [II, D]; EBRT alone palliates better than endobronchial brachytherapy alone [II, B].", ""),
        ("RCR fourth edition (lung)", "Good performance status: 39 Gy in 13, 36 Gy in 12, 30 Gy in 10 or 20 Gy in 5; poor performance status: 17 Gy in 2 or 10 Gy x1.", "Grade A"),
    ], "Sources: Moeller B, Balagamwala EH, Chen A, et al. Pract Radiat Oncol 2018;8(4):245-250 (" + doi("10.1016/j.prro.2018.02.009") + ", " + pm(29625898) + "; labels from " + a("https://guidelinecentral.com/guideline/8721", "Guideline Central")
       + "); Hendriks LE, Kerr KM, Menis J, et al. Ann Oncol 2023;34(4):358-376 (" + doi("10.1016/j.annonc.2022.12.013") + "); RCR fourth edition, " + a("https://www.rcr.ac.uk/media/ji2p1gog/09-lung-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "lung chapter")
       + "; NICE NG122 (" + a("https://www.nice.org.uk/guidance/NG122/chapter/palliative-interventions-and-supportive-and-palliative-care", "palliative interventions") + "). Full boxes on " + LUNG_G + ". Summarised in NeoRO's words.")

    svc = G("top", "Superior vena cava obstruction", [
        ("ESMO 2023 (NSCLC)", "Vascular stenting is recommended for NSCLC-related SVC compression as a minimally invasive procedure.", "III, B"),
        ("NICE NG122", "Offer chemotherapy and RT according to stage and performance status; consider stent insertion for immediate relief of severe symptoms or after failure of earlier treatment.", "[2005]"),
        ("CIRSE 2015", "Quality-assurance guideline: stenting for symptomatic malignant SVC obstruction at presentation or after failed chemotherapy or RT; technical success 95-100%, clinical success 87-100%; no randomised trial compares stenting with RT or chemotherapy.", ""),
    ], "Sources: Hendriks LE, et al. Ann Oncol 2023 (" + doi("10.1016/j.annonc.2022.12.013") + "); NICE NG122; Uberoi R. CIRSE quality assurance guidelines for SVC stenting in malignant disease, revised 2015 ("
       + a("https://www.cirse.org/wp-content/uploads/2018/11/2015_-SVC-Stenting-in-Malignant-Disease_Revision_Uberoi.pdf", "full text") + "). Full boxes on " + SVC + ". Summarised in NeoRO's words.")

    dysph = G("top", "Malignant dysphagia (oesophagus and gastro-oesophageal junction)", [
        ("NICE NG83", "Offer self-expanding stents or RT depending on the degree of dysphagia, nutrition, quality of life, performance status and prognosis [2018]; do not routinely offer EBRT after stenting [2023].", ""),
        ("ESGE 2021", "Brachytherapy is a valid alternative, alone or with stenting, for malignant dysphagia with longer expected survival (strong; high quality); concurrent RT is not recommended with a stent in place (strong; low quality).", ""),
        ("RCR fourth edition (oesophagus)", "Intraluminal brachytherapy 12 Gy x1 or 12-16 Gy in 2 (grade B); EBRT 30 Gy in 10, 35 Gy in 15 or 20 Gy in 5 (grade C). ESMO 2022 oesophageal guideline: graded palliative statements not read.", ""),
    ], "Sources: NICE NG83 (" + a("https://nice.org.uk/guidance/NG83/chapter/recommendations", "recommendations") + "); Spaander MCW, van der Bogt RD, Baron TH, et al. Endoscopy 2021;53(7):751-762 (" + doi("10.1055/a-1475-0063")
       + "); RCR fourth edition, " + a("https://www.rcr.ac.uk/media/0dvanjpu/05-gastrooesophageal-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "gastro-oesophageal chapter") + "; Obermannova R, et al. Ann Oncol 2022;33(10):992-1004 ("
       + doi("10.1016/j.annonc.2022.07.003") + ", " + pm(35914638) + "). Full boxes on " + DYSPH + ". Summarised in NeoRO's words.")

    hn = G("top", "Head and neck", [
        ("RCR fourth edition (head and neck)", "No high-level evidence for a specific schedule; examples include 8-10 Gy x1 (grade D), 25 Gy in 5 (grade C), 24 Gy in 3 on days 1, 8 and 22 (grade C), 40 Gy in 10 split course (grade C) and 14 Gy in 4 fractions repeated up to twice at 4-weekly intervals (grade C).", ""),
        ("ReCOG/ESTRO/ASTRO 2026 (re-irradiation)", "Avoid re-irradiation for recurrence within 6 months of the first course except for urgent palliation (high, 100%); 6-12 months only in highly selected cases (high, 88%); generally no curative-intent re-irradiation for RPA class III (moderate, 76%). Definitive CTV = GTV + 5 mm (high, 94%) without elective nodal irradiation (high, 100%); conventional IMRT 66 Gy definitive (moderate, 82%) or 60 Gy postoperative (high, 94%); SBRT about 40 Gy in 5 (moderate, 76%). Cumulative EQD2 limits: carotid below 120-125 Gy where feasible (high, 94%); spinal cord D0.1cc 50 Gy or less and brainstem 55 Gy or less (moderate, 70%). Palliative re-irradiation such as the quad shot was not addressed in the text read.", "Agreement level, %"),
    ], "Sources: RCR fourth edition, " + a("https://www.rcr.ac.uk/media/2ahl12m4/07-head-neck-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "head and neck chapter") + "; Biau J, Beddok A, Sharma M, et al. Lancet Oncol 2026;27(7):e350-e361 (" + doi("10.1016/S1470-2045(26)00174-9") + ", " + a("https://escholarship.org/content/qt4kq0x28z/qt4kq0x28z.pdf", "full text, author repository") + ")"
       + ". Full boxes on " + HN + ". Summarised in NeoRO's words.")

    pelvic = G("top", "Pelvic palliation", [
        ("ASTRO 2026 (bladder)", "Bladder-directed RT is strongly recommended for high-burden metastatic and locally symptomatic disease, or locoregional disease treated without curative intent; options include 21 Gy in 3 on alternate days, 34.5-36 Gy in 6 weekly fractions, or 6-8 Gy x1, 20 Gy in 5 or 30 Gy in 10 (as reported by CancerNetwork; quality labels not read). Per ASTRO's release: palliative RT recommended for metastatic sites that are symptomatic or likely to become so; bladder RT conditionally recommended for low-burden metastatic disease responding to systemic therapy and not recommended for asymptomatic high-burden metastatic disease.", "Strong"),
        ("ESGO/ESTRO/ESP 2023 (cervix)", "Palliative EBRT, if feasible, is effective for painful pelvic progression and bone metastases.", "IV, B"),
    ], "Sources: Ballas LK, Solanki AA, Baumann BC, et al. Pract Radiat Oncol 2026 (" + doi("10.1016/j.prro.2026.09.001") + "; " + a("https://www.cancernetwork.com/view/astro-issues-first-clinical-practice-guideline-on-radiation-for-bladder-cancer", "CancerNetwork report")
       + "); Cibula D, Raspollini MR, Planchamp F, et al. Int J Gynecol Cancer 2023;33(5):649-666 (" + doi("10.1136/ijgc-2023-004429") + "). Full boxes on " + PELVIC + ". Summarised in NeoRO's words.")

    hemo = G("top", "Haemostatic radiotherapy", [
        ("ESMO 2023 (NSCLC)", "EBRT is indicated for haemoptysis.", "III, B"),
        ("ESGO/ESTRO/ESP 2023 (cervix)", "For vaginal bleeding, vaginal packing, selective embolisation or palliative RT (if feasible) are recommended; the evidence is insufficient to prefer one.", "IV, B"),
        ("ASTRO 2025/2026 (gastric) and RCR fourth edition", "ASTRO recommends palliative RT for unresectable locally advanced or metastatic gastric cancer to relieve bleeding, pain and obstruction (labels not read). RCR: gastric bleeding 6-8 Gy x1 or 20 Gy in 5 (grade D), with no clear evidence that any schedule is superior.", ""),
    ], "Sources: Hendriks LE, et al. Ann Oncol 2023 (" + doi("10.1016/j.annonc.2022.12.013") + "); Cibula D, et al. Int J Gynecol Cancer 2023 (" + doi("10.1136/ijgc-2023-004429") + "); Anker CJ, Arshad J, Cellini F, et al. Pract Radiat Oncol 2026;16(2):119-141 ("
       + doi("10.1016/j.prro.2025.10.010") + ", " + pm(41317985) + "; " + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer", "ASTRO news release")
       + "); RCR fourth edition gastro-oesophageal chapter. Full boxes on " + HEMO + ". Summarised in NeoRO's words.")

    liver = G("top", "Liver and visceral pain", [
        ("ASTRO 2022 (primary liver cancer)", "EBRT is conditionally recommended for palliation of symptomatic HCC and/or HCC with vascular invasion (quality of evidence not read).", "Conditional"),
        ("ISRS 2025 (liver metastases)", "Franzese C, Louie AV, Kotecha R, et al. Pract Radiat Oncol 2025;15(2):e172-e188 (online October 2024; " + doi("10.1016/j.prro.2024.09.011") + ", " + pm(39419281) + "): meta-analysis of 33 studies (3,101 patients, 4,437 liver metastases) with ISRS practice guidelines. Pooled local control 85%, 75% and 68% at 1, 2 and 3 years; overall survival 79%, 54% and 37%; grade 3-4 toxicity 3%. NeoRO read only the abstract, so the graded guideline statements are not given.", ""),
    ], "Sources: Apisarnthanarax S, Barry A, Cao M, et al. Pract Radiat Oncol 2022;12:28-51 (read in an " + a("https://ascopost.com/articles/2022/02-february/astro-issues-clinical-guideline-on-external-beam-radiation-therapy-for-primary-liver-cancers/", "ASCO Post summary")
       + "); " + a("https://pure.amsterdamumc.nl/en/publications/stereotactic-body-radiation-therapy-for-liver-metastases-systemat/", "ISRS abstract") + ". Evidence on " + LIVER + " and " + VISC + ". Summarised in NeoRO's words.")

    reirr = G("top", "Re-irradiation", [
        ("ESTRO-EORTC 2022", "Defines re-irradiation type 1 (overlap with a previous course) and type 2 (no overlap but concern about cumulative dose); with limited life expectancy, re-irradiation for symptom control may be considered despite excessive cumulative doses (76% agreement); high-dose curative re-irradiation is not recommended with estimated survival under 6 months (82%).", ""),
        ("RCR 2024", "Discuss every case at the tumour-site MDT and a separate RT forum; record cumulative doses as EQD2 or BED with alpha/beta stated; outside trials, no SABR re-irradiation when tumour infiltrates the lumen of a hollow viscus.", ""),
        ("ESTRO 2026 (thoracic) and ASTRO 2024 (bone)", "ESTRO (modified Delphi, 25 experts, 42 recommendations over 8 key questions): palliative thoracic re-irradiation is generally safe for symptom control even when high-dose re-irradiation is not feasible (88.0% agreement). Spine re-irradiation with conventional RT: 8 Gy x1, 20 Gy in 5, 24 Gy in 6 or 20 Gy in 8 (ASTRO, strong; moderate).", ""),
        ("American Radium Society 2025 (lung)", "Appropriate use criteria from a systematic review of 52 studies (no pooling). Recurrence of the primary after SBRT: SBRT or IMRT usually appropriate. Nodal recurrence after SBRT or after chemoradiation: conventional RT, IMRT or proton therapy usually appropriate, SBRT usually not; concurrent chemoradiation usually appropriate. Recurrence of the primary after chemoradiation: conventional RT or IMRT usually appropriate, SBRT may be appropriate. Composite EQD2 limits include oesophagus Dmax under 100 Gy, aorta and great vessels Dmax under 120 Gy, spinal cord Dmax under 57 Gy and brachial plexus Dmax under 85 Gy.", "A / M / U (usually, may be, usually not appropriate)"),
    ], "Sources: Andratschke N, Willmann J, Appelt AL, et al. Lancet Oncol 2022;23(10):e469-e478 (" + doi("10.1016/S1470-2045(22)00447-8") + "); RCR, " + a("https://rcr.ac.uk/media/yd0hya2t/rcr-principles-of-reirradiation-2024.pdf", "Principles of reirradiation, April 2024")
       + "; Andratschke N, Willmann J, Ippolito E, et al. Radiother Oncol 2026;222:111707 (online 17 July 2026; " + doi("10.1016/j.radonc.2026.111707") + "; abstract level only); Alcorn S, et al. Pract Radiat Oncol 2024 (" + doi("10.1016/j.prro.2024.04.018")
       + "); Simone CB, Amini A, Chetty IJ, et al. Int J Radiat Oncol Biol Phys 2025;123(1):204-220 (" + doi("10.1016/j.ijrobp.2025.03.056") + ", "
       + a("https://pure.amsterdamumc.nl/ws/files/141994921/American-radium-society-appropriate-use-criteria-systematic-review-and-guidelines-on-reirradiation-for-non-small-cell-lu.pdf", "accepted manuscript")
       + "). Full boxes on " + REIRR + " and " + LUNG_G + "; head and neck re-irradiation is in the Head and neck box above. Summarised in NeoRO's words.")

    oligo = G("top", "Oligometastases", [
        ("ESTRO-EORTC 2020 and ESTRO-ASTRO 2020", "Classification into nine states of oligometastatic disease; no fixed maximum number of lesions, with up to 5 as the working limit; SBRT-level technique and BED10 above 100 Gy where safely feasible.", ""),
        ("ASTRO/ESTRO 2023 (NSCLC)", "Definitive local therapy only if feasible and safe for all sites, and only for up to 5 distant metastases (strong; moderate); for synchronous disease, at least 3 months of systemic therapy first (strong; moderate).", ""),
        ("NHS England 2020", "SABR commissioned for 1-3 metachronous extracranial metastases (each 5 cm or less, disease-free interval of 6 months or more, WHO performance status 2 or better).", ""),
        ("ESMO 2026 (breast, pre-proof) and OMEC-4 2024 (oesophagogastric)", "Breast: systemic treatment as initial therapy [V, B]; ablative procedures may be considered case by case after multidisciplinary discussion [II, C]. Oesophagogastric: up to 3 metastases in one organ or one extra-regional nodal station; local treatment (SBRT, metastasectomy or ablation) only after at least 3 months of systemic therapy (consensus).", ""),
    ], "Sources: Guckenberger M, et al. Lancet Oncol 2020;21(1):e18-e28 (" + doi("10.1016/S1470-2045(19)30718-1") + "); Lievens Y, et al. Radiother Oncol 2020;148:157-166 (" + doi("10.1016/j.radonc.2020.04.003")
       + "); Iyengar P, All S, Berry MF, et al. Pract Radiat Oncol 2023;13(5):393-412 (" + doi("10.1016/j.prro.2023.04.004") + "); NHS England URN 1908, March 2020; de Azambuja E, et al. Ann Oncol 2026 (" + doi("10.1016/j.annonc.2026.05.707") + "); Kroese TE, Bronzwaer S, van Rossum PSN, et al. Eur J Cancer 2024;204:114062 (" + doi("10.1016/j.ejca.2024.114062") + "). Full boxes on " + OLIGO + ". Summarised in NeoRO's words.")

    draft = HTML("top", "<p><b>Forthcoming: RCR palliative radiotherapy guidance (UK).</b> The Royal College of Radiologists has circulated a " + RCR_DRAFT
                 + " of palliative radiotherapy guidance (references accessed May 2026). The document says it is not final and should not be cited or implemented, so NeoRO does not reproduce its content as recommendations. It covers haemostatic RT, airway obstruction, SVC obstruction and dysphagia, with schedules chosen by prognosis. NeoRO will summarise it when the final version is published.</p>")

    parts = [intro, top,
             '<h2 id="General">General palliative care and end of life</h2>', general,
             '<h2 id="Bone_metastases">Bone metastases</h2>', bone,
             '<h2 id="Spinal_cord_compression">Spinal cord compression</h2>', mscc,
             '<h2 id="Brain_metastases">Brain metastases</h2>', brain,
             '<h2 id="Leptomeningeal_metastases">Leptomeningeal metastases</h2>', lepto,
             '<h2 id="Haematological">Haematological malignancies</h2>', haem,
             '<h2 id="Thoracic">Thoracic palliation</h2>', thoracic,
             '<h2 id="SVC">Superior vena cava obstruction</h2>', svc,
             '<h2 id="Dysphagia">Dysphagia</h2>', dysph,
             '<h2 id="Head_and_neck">Head and neck</h2>', hn,
             '<h2 id="Pelvic">Pelvic palliation</h2>', pelvic,
             '<h2 id="Haemostatic">Haemostatic radiotherapy</h2>', hemo,
             '<h2 id="Liver">Liver and visceral pain</h2>', liver,
             '<h2 id="Reirradiation">Re-irradiation</h2>', reirr,
             '<h2 id="Oligometastases">Oligometastases</h2>', oligo,
             '<h2 id="Systemic_therapy">Radiotherapy with targeted therapy or immunotherapy</h2>', rtsys,
             '<h2 id="Endpoints">Trial endpoints</h2>', endpoints,
             '<h2 id="Forthcoming">Forthcoming guidance</h2>', draft]
    write_page("Palliation/Guidelines", "Radiation Oncology/Palliation/Guidelines",
               "New NeoRO page: palliative RT guidelines by topic. ASCO 2024; ASTRO 2024, ESMO 2020, ESTRO-ACROP 2022, RCR, ESMO 2026 breast (bone); NICE NG234, ASTRO 2024, ESTRO 2024, MSCC consensus 2026 (cord compression); ASTRO 2022, ASCO-SNO-ASTRO 2022, EANO-ESMO 2021, DEGRO 2024, CNS 2025, ESMO 2026 (brain); EANO-ESMO 2023, SNO-ASCO 2024 (leptomeningeal); ILROG 2020 and 2018 (haematological); ASTRO 2018, ESMO 2023, RCR, NICE NG122 (thoracic, SVC, CIRSE 2015); NICE NG83, ESGE 2021 (dysphagia); RCR head and neck, ReCOG/ESTRO/ASTRO 2026; ASTRO 2026 bladder, ESGO 2023; ASTRO gastric 2026; ASTRO 2022 liver, ISRS 2025; ESTRO-EORTC 2022, RCR 2024, ESTRO 2026, American Radium Society 2025 re-irradiation; oligometastases incl. ESMO 2026 breast and OMEC-4 2024; OligoCare 2023 (RT with targeted/immunotherapy); bone metastases endpoint consensus 2026; RCR 2026 draft as forthcoming",
               D, parts)


# ================================================================ section index

def index():
    top = HTML("top", """<h3>What NeoRO added to this section (December 2026)</h3>
<p><b>New NeoRO pages</b> (not part of the wikibook):</p>
<ul>
<li>""" + GUIDE + """: the current palliative RT guidelines by topic, with key recommendations and links to the full boxes.</li>
<li>""" + OLIGO + """: definitions, guidelines, all randomised trials of metastasis-directed therapy (including the negative 2026 trials NRG-LU002, NRG-BR002, SARON and LONESTAR, and the positive OLIGOMA and NorthStar congress reports), the meta-analyses and the OligoCare registry.</li>
<li>""" + DYSPH + """: stenting, external beam RT and brachytherapy for malignant dysphagia, with the randomised trials and guidelines.</li>
<li>""" + HEMO + """: RT for tumour bleeding (gastric, bladder, rectal and other sites), with meta-analyses, prospective studies and reviews.</li>
<li>""" + VISC + """: RT for painful liver disease and coeliac plexus or pancreatic pain.</li>
<li>""" + LEPTO + """: RT for leptomeningeal metastases from solid tumours, including the randomised trial of proton craniospinal RT and the EANO-ESMO 2023 and SNO-ASCO 2024 guidance.</li>
<li>""" + HAEM + """: palliative RT in lymphoma, myeloma and leukaemia, including the FoRT trial of 4 Gy in 2 and the ILROG schedules.</li>
<li>""" + RTSYS + """: palliative and metastasis-directed RT combined with immunotherapy or targeted therapy, with the randomised trials, meta-analyses and the OligoCare consensus.</li>
<li>""" + SKIN + """: palliative RT for fungating tumours, skin metastases, melanoma and Merkel cell carcinoma.</li>
<li>""" + OTHERMETS + """: orbital and choroidal metastases and SBRT for adrenal metastases.</li>
</ul>
<p><b>Existing pages updated</b> (December 2026):</p>
<ul>
<li>""" + OVERVIEW + """: end-of-life RT (review, 30-day mortality meta-analysis and the Queensland cohort), prognostic tools, rapid-access clinics and simulation-free RT, the ASCO 2024 palliative care guideline, palliative RT in children and frail older adults, and trial endpoints.</li>
<li>""" + BONE + """: current guidelines, meta-analyses of single vs multiple fractions and of SBRT, SBRT trials, prophylactic RT, re-irradiation, pain flare, postoperative RT, hemibody RT and radiopharmaceuticals.</li>
<li>""" + BM + " and " + MSCC + """: first updated on 2026-12-21 and updated again on 2026-12-22 with 2025-2026 evidence and guidelines.</li>
<li>""" + LUNG_T + " and " + LUNG_M + """: thoracic RT guidelines, dose-fractionation reviews, chemoradiation trials and endobronchial brachytherapy; the SAFRON II trial of SABR for lung oligometastases.</li>
<li>""" + SVC + """: meta-analyses of stenting, non-randomised comparisons with RT, and the guidelines.</li>
<li>""" + PELVIC + """: bladder, rectal and gynaecological palliative RT trials and reviews, and the 2026 ASTRO bladder guideline.</li>
<li>""" + LIVER + """: the CCTG HE.1 trial of single-fraction liver RT for pain, SBRT vs microwave ablation (LAVA-CRLM), an SBRT meta-analysis and radioembolisation trials.</li>
<li>""" + HN + """: randomised trials and a meta-analysis of palliative schedules for incurable head and neck cancer.</li>
<li>""" + REIRR + """: the ESTRO-EORTC 2022 consensus, RCR 2024 principles, head and neck re-irradiation trials and the 2026 head and neck consensus.</li>
<li>""" + RTOG + """: result summaries of the RTOG palliative trials and the NRG Oncology trials.</li>
</ul>
<p><i>A second pass on 2026-12-22 corrected several entries (for example the LONESTAR trial size and PFS figures, the ESO-Shanghai 13 toxicity figures and the NRG-LU002 figures from its journal paper), completed citations, and added the new pages and entries listed above.</i></p>""")
    write("Palliation",
          "Palliation section index: list of the 10 new NeoRO pages (Guidelines, Oligometastases, Dysphagia, Haemostatic radiotherapy, Visceral pain, Leptomeningeal metastases, Haematological malignancies, Radiotherapy with systemic therapy, Skin and soft tissue, Other metastatic sites) and of the December 2026 updates to each subsection, with a note on the second-pass corrections",
          D, [top])


def main():
    index()
    overview()
    rtog()
    oligometastases()
    guidelines()


if __name__ == "__main__":
    main()
