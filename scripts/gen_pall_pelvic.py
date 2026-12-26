#!/usr/bin/env python3
"""NeoRO update files for palliative pelvic RT, liver metastases, re-irradiation, and two new NeoRO pages
(haemostatic radiotherapy, visceral pain) (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the December 2026
research session for the palliative section. Run: python3 scripts/gen_pall_pelvic.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki
from hn_general_common import CIT, ABSTRACT

D = "2026-12-22"

PELVIC = wiki("Palliation/Pelvic", "Palliation/Pelvic")
LIVERMETS = wiki("Liver/Liver_Mets", "Liver metastases")
HEMO = wiki("Palliation/Hemostatic_radiotherapy", "Hemostatic radiotherapy")
VISC = wiki("Palliation/Visceral_pain", "Visceral pain")
GUIDE = wiki("Palliation/Guidelines", "Palliative RT guidelines")
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")
REIRR = wiki("Reirradiation", "Reirradiation")
REIRR_LUNG = wiki("Reirradiation/Lung", "Lung reirradiation")
REIRR_PELVIS = wiki("Reirradiation/Pelvis", "Pelvic reirradiation")
REIRR_ABD = wiki("Reirradiation/Abdomen", "Abdominal reirradiation")
HN_REC = wiki("Head_%26_Neck/Recurrent", "Head & Neck/Recurrent")
PANC_UNRES = wiki("Pancreas/Unresectable", "Pancreas/Unresectable")
LIVER_TX = wiki("Liver/Treatment", "Liver/Treatment")
LUNG_TUMOR = wiki("Palliation/Lung_tumor", "Palliation/Lung tumor")
RECTUM_SALV = wiki("Rectum/RT_Salvage", "Rectum/RT Salvage")

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10802363%20OR%20EXT_ID:27332723%20OR%20EXT_ID:39127573&format=json&resultType=core"

# ================================================================ pelvic: bladder

BA09 = E("MRC BA09 (UK and international)", "35 Gy in 10 fractions vs 21 Gy in 3 fractions for palliation of bladder cancer", [
    "Multicentre randomised trial, 500 patients with muscle-invasive bladder carcinoma unsuitable for curative treatment because of stage or comorbidity. Primary outcome: overall symptomatic improvement at 3 months (improvement of at least 1 grade in one bladder symptom without worsening of any other bladder symptom).",
    "Duchesne GM, Bolger JJ, Griffiths GO, Roberts JT, Graham JD, Hoskin PJ, Fossa SD, Uscinska BM, Parmar MK. A randomized trial of hypofractionated schedules of palliative radiotherapy in the management of bladder carcinoma: results of Medical Research Council trial BA09. Int J Radiat Oncol Biol Phys 2000;47(2):379-388. "
    + doi("10.1016/s0360-3016(00)00430-2") + ", " + pm(10802363) + ".",
    ("Outcomes:", [
        "3-month symptom data were available for only 272 of 500 patients. Symptomatic improvement 68% overall: 71% (35 Gy) vs 64% (21 Gy); no evidence of a difference in efficacy or toxicity.",
        "Overall survival HR 0.99 (95% CI 0.82-1.21), p=0.933.",
        "From a 2020 narrative review (Raby, Hoskin, Choudhury, Ann Palliat Med 2020;9(6):4294-4299, " + doi("10.21037/apm-20-1347") + "): 167 of 494 had significant haematuria at baseline, which resolved in 88% of surviving patients at 3 months, with a median time to symptom deterioration of 9 months. Relief of urinary symptoms at 3 months: dysuria 88%, nocturia 62%, frequency 72%; benefit lasted on average 9 months, with no significant difference between arms.",
    ]),
    "Toxicity: no evidence of a difference between arms. At the end of treatment frequency 36%, diarrhoea 40%, worse rectal pain 20%; 15 of 500 did not complete RT (narrative review).",
    "Conclusion: 21 Gy in 3 fractions appears as effective as 35 Gy in 10 fractions, but modest differences in survival, symptoms and toxicity cannot be excluded. It is described as the largest prospective palliative bladder trial.",
], read=[("abstract (theMednet)", "https://themednet.org/publications/a-randomized-trial-of-hypofractionated-schedules-of-palliative-radiotherapy-in-the-management-of-bladder-carcinoma-results-of-medical-research-council-trial-ba09"),
         ("narrative review (Ann Palliat Med)", "https://apm.amegroups.org/article/view/55615/html"), ("Europe PMC record", EPMC)],
   tags=["Abstract only"])

TEY21 = E("Meta-analysis (Tey 2021, Singapore)", "palliative RT for bladder cancer", [
    "Systematic review and meta-analysis: PubMed, PMC and Embase 1990-2019; 13 studies, 1,320 patients (1 randomised, 4 prospective, 8 retrospective non-comparative). Schedules from a single 8 Gy to 60 Gy at 2-8 Gy per fraction. Primary outcomes: haematuria, dysuria and frequency response.",
    "Tey J, Ho F, Koh WY, Chia D, Ooi KH, Tuan JKL, Vellayappan B, Soon YY. Palliative radiotherapy for bladder cancer: a systematic review and meta-analysis. Acta Oncol 2021;60(5):635-644. " + doi("10.1080/0284186X.2021.1880025") + ".",
    ("Outcomes:", [
        "Pooled response: haematuria 74%, dysuria 58%, frequency 71%.",
        "Higher dose was not associated with better haematuria or frequency response; it was associated with a longer duration of haematuria response and a lower dysuria response.",
    ]),
    "Toxicity: grade 3 gastrointestinal and genitourinary toxicity up to 26%. Quality of life reported in only 1 study.",
    "Conclusion: higher bladder doses do not improve haematuria or frequency response and reduce dysuria response, but give more durable haematuria control; prospective quality-of-life studies are needed.",
], read=[("abstract (Acta Oncologica)", "https://medicaljournalssweden.se/actaoncologica/article/view/23756")],
   tags=["Meta-analysis", "Mostly non-randomised studies", "Abstract only"])

# ================================================================ pelvic: rectal

CAMERON14 = E("Systematic review (Cameron 2014, Norway)", "palliative pelvic RT for symptomatic incurable rectal cancer", [
    "27 studies (4 prospective: 2 randomised, 1 non-randomised, 1 observational; 23 retrospective), about 1,759 patients; pooled response analysis of 1,084 cases.",
    "Cameron MG, Kersten C, Vistad I, Fossa S, Guren MG. Palliative pelvic radiotherapy of symptomatic incurable rectal cancer - a systematic review. Acta Oncol 2014;53(2):164-173. " + doi("10.3109/0284186X.2013.837582") + ", " + pm(24195692) + ".",
    ("Outcomes:", [
        "Overall symptom response 75% (818/1084): pain 78% (437/561), bleeding and discharge 81% (251/308), mass or tenesmus 71% (65/91), other 72% (26/32).",
        "Most common fraction size 2 Gy (range 1.5-10 Gy); total dose 5-70 Gy, most often 30-60 Gy. Responses were reported at 20 Gy or less, and no significant dose-response was shown (one study found no benefit from escalating 20-30 Gy to 64 Gy). Duration of response from about 1 month to more than 44 months in prospective studies. No study reported patient-reported outcomes or quality of life.",
    ]),
    "Toxicity: mostly mild to moderate (for example grade 3-4 gastrointestinal toxicity in 11 of 37 in one trial), and probably under-reported.",
    "Conclusion: palliation was consistent across schedules, but no optimal regimen is documented; prospective studies with modern planning and patient-reported outcomes are needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3894715")], tags=["Systematic review", "Mostly retrospective studies"])

BISSON = E("Systematic review (Bisson 2025, France)", "palliative pelvic RT for frail or metastatic patients with symptomatic rectal adenocarcinoma", [
    "Medline, Embase and Cochrane through 2023; 13 studies (5 prospective).",
    "Bisson E, Piton L, Durand B, Sarrade T, Huguet F. Palliative pelvic radiotherapy for symptomatic frail or metastatic patients with rectal adenocarcinoma: a systematic review. Dig Liver Dis 2025;57(1):8-13. " + doi("10.1016/j.dld.2024.07.026") + ", " + pm(39127573) + ".",
    "Pooled overall symptomatic response 71%: pain 90%, bleeding 85%, pelvic symptoms 84%. 25 Gy in 5 fractions was the most common schedule. Acute toxicity mostly mild genitourinary or gastrointestinal.",
    "Conclusion: short-course palliative RT is effective with few adverse effects; short-course RT with an integrated IMRT boost is worth investigating.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/bvsdip/resource/pt/mdl-39127573"), ("Europe PMC record", EPMC)], tags=["Systematic review", "Abstract only"])

CAMERON16 = E("Norway, prospective multicentre (Cameron 2016)", "palliative pelvic RT 30-39 Gy for symptomatic rectal cancer", [
    "Single-arm prospective study, 51 patients with symptomatic primary or recurrent rectal cancer. Cameron MG, Kersten C, Vistad I, et al. Palliative pelvic radiotherapy for symptomatic rectal cancer - a prospective multicenter study. Acta Oncol 2016;55(12):1400-1407. "
    + doi("10.1080/0284186X.2016.1191666") + ", " + pm(27332723) + ".",
    "85% of evaluable patients reported symptom improvement at 12 weeks; median survival 9 months. Toxicity low, no grade 4.",
], read=[("Europe PMC record", EPMC)], tags=["Not randomised", "Abstract only"])

# ================================================================ pelvic: prostate

CAMERON13 = E("Systematic review (Cameron 2013, Norway)", "palliative pelvic RT for symptomatic incurable prostate cancer", [
    "Medline, Embase and Cochrane through 2011; 9 studies, all retrospective chart reviews, with wide variation in dose and fractionation.",
    "Cameron MG, Kersten C, Guren MG, Fossa SD, Vistad I. Palliative pelvic radiotherapy of symptomatic incurable prostate cancer - a systematic review. Radiother Oncol 2013 (online 14 September 2013). " + doi("10.1016/j.radonc.2013.08.008") + ", " + pm(24044801) + ".",
    "Overall symptom response 75%: haemorrhage 73%, pain 80%, bladder outlet obstruction 63%, rectal symptoms 78%, ureteric obstruction 62%. Toxicity could not be evaluated.",
    "Conclusion: pelvic RT appears to palliate a range of symptoms, but there are no valid data on onset or duration of response, and no recommendation on dose or fractionation is possible.",
], read=[("abstract (UroToday)", "https://urotoday.com/recent-abstracts/urologic-oncology/prostate-cancer/65081-palliative-pelvic-radiotherapy-of-symptomatic-incurable-prostate-cancer-a-systematic-review-abstract.html")],
   tags=["Systematic review", "Retrospective studies only", "Abstract only"])

# ================================================================ pelvic: gynaecological

PGIMER = E("PGIMER Chandigarh, India (Dhiman, ASTRO 2022)", "30 Gy in 10 fractions vs single 8 Gy repeated monthly (up to 3) for advanced gynaecological cancers", [
    "Prospective randomised trial, 50 patients (25 per arm) with advanced or metastatic cancer of the cervix, endometrium, vulva or vagina, significant pelvic symptoms and unfit for curative treatment. Arm 1: 30 Gy in 10 fractions over 2 weeks. Arm 2: 8 Gy single fraction, repeated monthly up to 3 fractions according to symptom relief and tumour response. Primary endpoint: symptom response (ESAS-r); secondary endpoints quality of life (FACT), objective response (WHO) and toxicity (CTCAE v5).",
    "Dhiman S, Rai B, Vamsi K, Gowda S, Anand D, Miriyala R, Arora M, Jain V, Ghoshal S. Hypofractionated two week short-course radiotherapy vs. monthly single fraction palliative pelvic radiation in advanced gynecologic cancers. Int J Radiat Oncol Biol Phys 2022;114(3 Suppl):S16-S17 (abstract 122). "
    + doi("10.1016/j.ijrobp.2022.07.360") + ". Median follow-up 7.5 months.",
    ("Outcomes:", [
        "All 25 patients completed the 2-week arm; in the single-fraction arm 24% needed 1 fraction, 32% 2 fractions and 44% 3 fractions.",
        "Symptom scores improved at 1, 3 and 6 months in both arms with no significant difference between arms. Symptom response more than 80% for pelvic pain, 96% for vaginal bleeding and more than 80% for discharge.",
        "Quality of life improved in all domains in both arms; emotional (p=0.02) and physical (p=0.04) well-being at 3 months were better with 30 Gy in 10 fractions. Objective response at last follow-up: 24% partial response, 50% stable, 26% progression, no difference between arms.",
    ]),
    "Toxicity: no difference between arms.",
    "Conclusion: single-fraction palliative pelvic RT was comparable to 2-week hypofractionated RT. No full paper was found.",
], read=[("abstract (Int J Radiat Oncol Biol Phys)", "https://www.sciencedirect.com/science/article/abs/pii/S0360301622010811")],
   tags=["Congress report only", "Randomised, small, phase not stated"])

VANLONK = E("Systematic review (van Lonkhuijzen and Thomas 2011)", "palliative RT for cervical carcinoma", [
    "Medline, Embase, Cochrane, CINAHL and Google Scholar to January 2010; 8 papers, mostly retrospective; none compared fractionation schedules, and none used validated symptom or quality-of-life endpoints. Schedules: 10 Gy single or repeated monthly, or higher totals in 2-4 fractions over 48 hours to 1 week.",
    "van Lonkhuijzen L, Thomas G. Palliative radiotherapy for cervical carcinoma, a systematic review. Radiother Oncol 2011;98(3):287-291. " + doi("10.1016/j.radonc.2011.01.009") + ".",
    "Relief of bleeding was variable; pain and discharge could not be evaluated; toxicity was poorly documented.",
    "Conclusion: no evidence that a high dose in many small fractions gives better or longer palliation; comparative trials are needed.",
], read=[("abstract (Radiother Oncol)", "https://www.sciencedirect.com/science/article/abs/pii/S0167814011000247")], tags=["Systematic review", "Abstract only"])

ANGHEL = E("Systematic review (Anghel 2024, Romania)", "palliative pelvic RT in gynaecological cancers", [
    "31 studies, 1,365 patients (median 44 per study; 3 prospective; treated 1983-2020); no randomised trials in the analysis.",
    "Anghel B, Georgescu MT, Serboiu CS, et al. Optimizing palliative pelvic radiotherapy in gynecological cancers: a systematic review and analysis. Diagnostics (Basel) 2024;14(5):547. " + doi("10.3390/diagnostics14050547") + ".",
    "Response ranges: bleeding 45-100% (reported in 17 of 31 studies), pain 0-83% (22 of 31), vaginal discharge 39-49% (4 studies), obstruction 19-100%. Schedules included 10 Gy single fraction (some repeated at 3-4 weeks), 7 Gy single fraction, 3 x 10 Gy, 14.8 Gy in 4 fractions (3.7 Gy twice daily), 2 x 5 Gy, median 30 Gy in 10, median 35 Gy in 15 and median 45 Gy in 18 fractions.",
    "Toxicity: 12 studies reported minimal toxicity; severe toxicity (grade 3 diarrhoea, vomiting, fatigue) was linked to 10 Gy single or repeated fractions.",
    "Conclusion: palliative pelvic RT is effective but the best dose and fractionation are unresolved; there may be a trend, not confirmed, towards better control and relief with higher doses.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10930860/")], tags=["Systematic review", "Non-randomised studies"])

CHEMA = E("Tikur Anbessa Specialised Hospital, Ethiopia (Chema 2026)", "QUADSHOT (RTOG 85-02-type) regimen for advanced cervical cancer", [
    "Prospective single-institution cohort, 2022; 53 patients; 3.7 Gy twice daily (at least 6 hours apart) on 2 days, repeated every 21 days for 3 cycles, 44.4 Gy in 12 fractions; 44 completed the full dose (9 stopped after at least two-thirds of the dose because of machine failure).",
    "Chema TZ, Woldetsadik ES, Zingeta GT, et al. Symptom palliation with QUADSHOT regimen for advanced cervical cancer patients in Tikur Anbessa Specialised Hospital: a prospective cohort study. ecancermedicalscience 2026;20:2085. " + doi("10.3332/ecancer.2026.2085") + ".",
    "Complete response: bleeding 86% at 2 months (n=50), 92% at 3-5 months (n=46), 95% at 6 months (n=19); discharge 72%, 80% and 89%; pelvic pain 50%, 63% and 68%.",
    "Toxicity: acute in 43% (fatigue 19%, grade 1 diarrhoea 17%, nausea or vomiting 6%); subacute or late in 17%, including grade 3 bladder complications 7.5% and grade 2 proctitis 3.8%.",
], read=[("full text (ecancer)", "https://ecancer.org/en/journal/article/2085-symptom-palliation-with-quadshot-regimen-for-advanced-cervical-cancer-patients-in-tikur-anbessa-specialised-hospital-a-prospective-cohort-study/pdf")],
   tags=["Not randomised"])

PALLSOFT = E("PallSoft (Norway; NCT06398314)", "8 Gy x1 (optional second 8 Gy) vs 25 Gy in 5 fractions for symptomatic pelvic soft-tissue tumours", [
    "National, randomised, open-label phase III non-inferiority trial in 11 Norwegian centres; 200 patients planned. Gastrointestinal, urological or gynaecological primary not suitable for curative treatment, with a symptomatic pelvic soft-tissue tumour (pain, bleeding, bowel, urinary or vaginal dysfunction), mean symptom NRS 4 or more, ECOG 0-3, expected survival more than 12 weeks. Arm A 8 Gy x1 with an optional second 8 Gy at 4 weeks for unsatisfactory response; arm B 5 Gy x5. Stratified by target symptom (pain or bleeding). Primary endpoint: change in average target-symptom NRS at 12 weeks; non-inferiority margin 1 NRS point. First patient February 2025.",
    "Skipar K, Orvik MS, Evers C, et al. Palliative radiotherapy in symptomatic pelvic soft tissue tumors (PallSoft): protocol for a national, randomized, non-inferiority study. BMC Cancer 2025 (journal taken from the DOI prefix). " + doi("10.1186/s12885-025-14424-1") + ".",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12211963/")], tags=["Protocol only / ongoing"])

STAGE4B = E("Systematic review (Int J Gynecol Cancer 2023)", "definitive pelvic RT vs systemic chemotherapy (with or without palliative pelvic RT) for newly diagnosed FIGO 2018 stage IVB cervical cancer", [
    "PROSPERO CRD42022333433; MOOSE; MEDLINE, Embase and CENTRAL to August 2022. Definitive RT defined as 45 Gy or more, palliative as 30 Gy. 8 studies, 2,424 patients (1,357 definitive RT, 1,067 chemotherapy); all retrospective cohorts (2 database studies), no randomised trials; heterogeneity precluded meta-analysis; all at serious risk of bias.",
    "Definitive pelvic radiotherapy for patients with newly diagnosed stage IVB cervical cancer: a systematic review. Int J Gynecol Cancer 2023;33(7):1057-1062. " + doi("10.1136/ijgc-2023-004465") + ", " + pm(37192760) + ". Authors were not shown on the page read.",
    "Median overall survival, definitive RT vs chemotherapy, by study: 63.7 vs 18.4 months (p<0.01); 14 vs 16 (p not reported); 17.6 vs 10.6 (p<0.01); 32 vs 24 (p<0.01); 17.3 vs 10 (p<0.01); 41.6 vs 17.6 (p<0.01); not reached vs 19 (p=0.13).",
    "Conclusion: definitive pelvic RT may improve outcomes, but the evidence is of low quality and prospective evaluation is needed. The University of Tennessee NCDB analysis below is one of the cohorts of this kind.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/37192760/")], tags=["Systematic review", "Retrospective studies only", "Abstract only"])

ESGO_SRC = ("From: Cibula D, Raspollini MR, Planchamp F, et al. ESGO/ESTRO/ESP Guidelines for the management of patients with cervical cancer - Update 2023. Int J Gynecol Cancer 2023;33(5):649-666 ("
            + doi("10.1136/ijgc-2023-004429") + ", " + pm(37127326) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10176411/", "full text")
            + "); also published in Radiother Oncol 2023. Levels of evidence and grades are given as in the guideline. Summarised in NeoRO's words.")

ESGO_PALL = G("after:Palliation_of_Pelvic_Malignancies", "ESGO/ESTRO/ESP 2023 cervical cancer guideline: palliative RT", [
    ("Painful pelvic progression", "Palliative external beam RT, where feasible, is effective for painful pelvic progression and for bone metastases.", "IV, B"),
    ("Vaginal bleeding", "Vaginal packing, selective embolisation or palliative RT (where feasible) are recommended; there is not enough evidence to prefer one of them. See also " + HEMO + ".", "IV, B"),
], ESGO_SRC)

ESGO_MET = G("after:Definitive_Treatment_in_Metastatic_Setting", "ESGO/ESTRO/ESP 2023 cervical cancer guideline: metastatic and oligometastatic disease", [
    ("Metastatic at diagnosis", "Patients with distant metastases at diagnosis who respond to systemic chemotherapy may be considered for additional radical pelvic RT, including image-guided brachytherapy in selected cases.", "IV, C"),
    ("Residual oligometastases", "Residual oligometastatic disease after systemic treatment may be considered for regional treatment, including RT.", "IV, C"),
    ("Oligometastatic or oligorecurrent", "Should be considered for radical, potentially curative treatment; oligo-organ metastases (lung, liver) may be treated with SABR or interventional brachytherapy. See also " + OLIGO + ".", "IV, B"),
    ("Nodal recurrence outside previous fields", "Localised para-aortic, mediastinal and/or periclavicular recurrence outside previous fields: radical external beam RT with or without chemotherapy.", "IV, C"),
], ESGO_SRC)

ASTRO_BLADDER = G("after:Palliation_of_Pelvic_Malignancies", "ASTRO 2026 bladder cancer guideline: non-curative RT (from the press release and news summaries)", [
    ("Bladder-directed RT", "Recommended for local control and/or palliation (bleeding, pain) in high-burden metastatic disease and in locally symptomatic disease. A CancerNetwork summary describes this as a strong recommendation; the ASTRO press release says only \"recommended\".", "Recommended (press release)"),
    ("Symptomatic metastatic sites", "Palliative RT is recommended for metastatic sites that are symptomatic or likely to become so.", "Recommended (press release)"),
    ("Low-burden metastatic disease", "Bladder RT is conditionally recommended for low-burden metastatic disease (5 or fewer sites, per CancerNetwork) responding to systemic therapy; RT to a limited number of metastatic sites may be considered.", "Conditionally recommended; may be considered (press release)"),
    ("Asymptomatic high-burden disease", "Bladder RT is not recommended for asymptomatic high-burden metastatic disease.", "Not recommended (press release)"),
    ("Dose-fractionation", "The guideline gives curative and palliative schedules. A CancerNetwork news summary listed 21 Gy in 3 fractions on alternate days, 34.5-36 Gy in 6 weekly fractions, and shorter options of a single 6-8 Gy, 20 Gy in 5 or 30 Gy in 10 fractions; NeoRO did not read these in the guideline itself.", ""),
], "From: Ballas LK, Solanki AA, Baumann BC, Dirix P, Hassanzadeh C, Zaorsky NG, et al. Radiation therapy for bladder cancer: an ASTRO clinical practice guideline. Pract Radiat Oncol, epub 15 September 2026 (volume and pages not seen; DOI "
   + doi("10.1016/j.prro.2026.09.001", "10.1016/j.prro.2026.09.001") + " as given in a news summary, not confirmed on the journal page). Key question 4 covers RT for metastatic or symptomatic disease with non-curative intent. Read in the "
   + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2026/astro-issues-its-first-clinical-guideline-on-radiation-therapy-for-bladder-cancer", "ASTRO press release") + ", the "
   + a("https://www.urotoday.com/recent-abstracts/urologic-oncology/bladder-cancer/171882-radiation-therapy-for-bladder-cancer-an-astro-clinical-practice-guideline.html", "abstract") + " and a "
   + a("https://www.cancernetwork.com/view/astro-issues-first-clinical-practice-guideline-on-radiation-for-bladder-cancer", "CancerNetwork news summary")
   + "; the full text was not opened, so the strength labels are the press release's words and quality-of-evidence labels are not given. Correction: NeoRO's first December 2026 version labelled the bladder-directed RT statement \"Strong\" from the news summary alone. Summarised in NeoRO's words.")

RCR_NOTE = HTML("after:Palliation_of_Pelvic_Malignancies",
                "<p><b>Forthcoming UK guidance:</b> the Royal College of Radiologists has put a palliative radiotherapy guidance document out for consultation in 2026. The draft says it must not be cited or implemented, so NeoRO does not summarise its recommendations here; it will be added once it is published. Other palliative RT guidelines are collected on "
                + GUIDE + ".</p>")


# ================================================================ liver metastases

HE1 = E("CCTG HE.1 (Canada, 9 centres; NCT02511522)", "single 8 Gy liver RT plus best supportive care vs best supportive care alone for painful hepatic cancer", [
    "Multicentre, open-label, randomised 1:1 phase III; 66 patients (33 per arm) randomised July 2015 to June 2022. Hepatocellular carcinoma or liver metastases refractory to standard treatment, worst pain or discomfort in the past 24 hours 4/10 or more on the Brief Pain Inventory (BPI), stable after up to 7 days of analgesia optimisation. RT arm: single 8 Gy to the liver, with ondansetron 8 mg (or equivalent) and dexamethasone 4 mg 1-2 hours before RT. Supportive care arm: non-opioid or opioid analgesia, dexamethasone, or both. Primary endpoint: improvement of 2 or more points in BPI worst pain at 1 month.",
    "Dawson LA, Ringash J, Fairchild A, Stos P, Dennis K, Mahmud A, Stuckless TL, Vincent F, Roberge D, Follwell M, Wong RKW, Jonker DJ, Knox JJ, Zimmermann C, Wong P, Barry AS, Gaudet M, Wong RKS, Purdie TG, Tu D, O'Callaghan CJ. Palliative radiotherapy versus best supportive care in patients with painful hepatic cancer (CCTG HE1): a multicentre, open-label, randomised, controlled, phase 3 study. Lancet Oncol 2024;25:1337-1346 (online 5 September 2024). "
    + doi("10.1016/S1470-2045(24)00438-8") + ", " + pm(39245060) + ". Data cut-off 8 September 2022; median follow-up 3.2 months (95% CI 3.0-3.4). Median age 65; 65% liver metastases, 35% HCC; minimisation by centre and cancer type; ECOG 0-3 and life expectancy over 3 months required.",
    ("Outcomes:", [
        "Baseline and 1-month pain assessments were available for 24 of 33 (73%) RT patients and 18 of 33 (55%) supportive care patients.",
        "Pain improvement at 1 month 67% (16/24) with RT vs 22% (4/18), p=0.0042.",
        "Opioid use at 1 month (oral morphine equivalent per day, change from baseline): median decrease 6.25 mg with RT vs median increase 34.00 mg with supportive care alone.",
    ]),
    "Toxicity: grade 2 or worse adverse events within 1 month 58% vs 33% (p=0.08); grade 3-4 18% vs 12%, most often abdominal pain (9% vs 3%) and ascites (6% vs 3%) in the RT arm. No serious adverse events or treatment-related deaths.",
    "Conclusion: single-fraction RT with supportive care improved pain compared with supportive care alone and could be considered a standard palliative option for painful hepatic cancer. A small trial, with the analysis limited to patients with both pain assessments.",
], read=[("abstract (University College Cork)", "https://research.ucc.ie/en/publications/palliative-radiotherapy-versus-best-supportive-care-in-patients-w/"),
         ("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-39245060"),
         ("citation details (Wong 2025, Transl Gastroenterol Hepatol)", "https://tgh.amegroups.org/article/view/9600/html"),
         ("ASCO Post report", "https://ascopost.com/articles/2024/09-september/addition-of-palliative-radiotherapy-to-best-supportive-care-in-painful-hepatic-cancer/")],
   tags=["Abstract and news report only", "Small trial: 66 patients"])

LAVA = E("LAVA-CRLM (Denmark, 2 Copenhagen centres; NCT03654131)", "SBRT vs microwave ablation for oligometastatic colorectal liver metastases", [
    "Investigator-initiated, randomised 1:1 phase II; 100 randomised January 2019 to December 2024; modified intention-to-treat population 92 (45 SBRT, 47 microwave ablation). 1-3 colorectal liver metastases each 4.0 cm or less, Child-Pugh A (median size 1.2 cm; all treated lesions 3.0 cm or less). SBRT preferably 45 Gy in 3 fractions over 1 week, or 50 Gy in 5 fractions over 2 weeks if organ-at-risk constraints were not met; all regimens BED above 173 Gy to the GTV. Microwave ablation under general anaesthesia, percutaneous or surgical, ultrasound-guided. Primary endpoint: freedom from local progression (FFLP), masked assessment.",
    "Risumlund SL, Stick LB, Appelt A, Vogelius IR, Nyhuus B, Schultz NA, Penninga L, van Overeem Felter M, Josipovic M, Larsen PN. Microwave ablation versus stereotactic body radiotherapy for oligometastatic colorectal liver metastases (LAVA-CRLM): a prospective, randomised, phase II trial. Lancet Reg Health Eur 2026;71:101879. "
    + doi("10.1016/j.lanepe.2026.101879") + ", " + pm(42829779) + ". Median follow-up 34.9 months.",
    ("Outcomes:", [
        "1-year FFLP 83.0% (95% CI 72.3-95.4) SBRT vs 77.7% (66.5-90.9) microwave ablation; HR 0.87 (0.43-1.74), p=0.70. Local progression in 15 vs 17 patients.",
        "Overall survival: 1-year 88.9% vs 95.7%, 3-year 71.5% vs 63.3%; HR 0.91, p=0.80. No difference in QLQ-C30 summary scores.",
    ]),
    "Toxicity: grade 2 or worse treatment-related events 3% (1/40) with SBRT vs 25% (13/52) with ablation; grade 3 or worse only after ablation (4 patients, 8%), including 1 treatment-related death.",
    "Conclusion: no detectable difference in local control, with a more favourable safety profile for SBRT; the trial was not powered for equivalence or non-inferiority.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22LAVA-CRLM%22%20OR%20(Risumlund%20AND%20microwave)&format=json&resultType=core"),
         ("OncoDaily report", "https://oncodaily.com/radiotherapy/lava-crlm")],
   tags=["Randomised phase II"])

COLLISION_XL = E("COLLISION-XL (Netherlands; NCT04081168)", "SBRT vs microwave ablation for unresectable 3-5 cm colorectal liver metastases", [
    "Phase II/III multicentre randomised trial, 68 patients (34 per arm); 1-3 unresectable colorectal liver metastases of 3-5 cm suitable for both treatments. Arm A percutaneous microwave ablation (margin of 1 cm or more); arm B SBRT 60 Gy in 3, 5 or 8 fractions to 95% of the PTV (5 or 8 fractions for central lesions). Primary endpoint: 1-year local tumour progression-free survival (intention to treat).",
    "van der Lei S, Dijkstra M, Nieuwenhuizen S, et al.; COLLISION Trial Group. Unresectable intermediate-size (3-5 cm) colorectal liver metastases: stereotactic ablative body radiotherapy versus microwave ablation (COLLISION-XL): protocol of a phase II/III multicentre randomized controlled trial. Cardiovasc Intervent Radiol 2023;46(8):1076-1085. "
    + doi("10.1007/s00270-023-03498-8") + ", " + pm(37430016) + ". No results were found.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10382334/")], tags=["Protocol only / ongoing"])

ISRS = E("Meta-analysis with ISRS practice guidelines (Franzese 2025)", "SBRT for liver metastases", [
    "PRISMA systematic review and meta-analysis: 33 studies, 3,101 patients, 4,437 liver metastases.",
    "Franzese C, Louie AV, Kotecha R, Zhang Z, Guckenberger M, Kim MS, Tree AC, Slotman BJ, Sahgal A, Scorsetti M. Stereotactic body radiation therapy for liver metastases: systematic review and meta-analysis with International Stereotactic Radiosurgery Society (ISRS) practice guidelines. Pract Radiat Oncol 2025;15(2):e172-e188 (online 2024). "
    + doi("10.1016/j.prro.2024.09.011") + ", " + pm(39419281) + ".",
    "Pooled local control 85% at 1 year, 75% at 2 years and 68% at 3 years; overall survival 79%, 54% and 37%. Primary histology, lesion characteristics and dose predicted outcome (no BED threshold or confidence intervals in the abstract). Grade 3-4 toxicity in 3% of patients.",
    "The graded ISRS recommendations, confidence intervals and any BED threshold were not read (summary paywalled; repository copies had no file or refused). The pooled studies are mostly non-randomised. NeoRO's first December 2026 version dated this paper 2024 (its online date); the print citation is 2025.",
], read=[("abstract (Amsterdam UMC)", "https://pure.amsterdamumc.nl/en/publications/stereotactic-body-radiation-therapy-for-liver-metastases-systemat/"),
         ("abstract (Medthority)", "https://www.medthority.com/guidelines/cancer-of-liver-and-bile-duct/stereotactic-body-radiation-therapy-for-liver-metastases-systematic-review-and-meta-analysis-with-international-stereotactic-radiosurgery-society-isrs-practice-guidelines/")],
   tags=["Meta-analysis", "Mostly non-randomised studies", "Abstract only"])

FOXFIRE = E("FOXFIRE, SIRFLOX and FOXFIRE-Global, combined analysis", "first-line SIRT (yttrium-90 resin microspheres) plus FOLFOX vs FOLFOX for colorectal liver metastases", [
    "Combined analysis of three multicentre randomised phase III trials; 1,103 randomised (554 FOLFOX plus SIRT, 549 FOLFOX).",
    "Wasan HS, Gibbs P, Sharma NK, et al. First-line selective internal radiotherapy plus chemotherapy versus chemotherapy alone in patients with liver metastases from colorectal cancer (FOXFIRE, SIRFLOX, and FOXFIRE-Global): a combined analysis of three multicentre, randomised, phase 3 trials. Lancet Oncol 2017;18(9):1159-1171. "
    + doi("10.1016/S1470-2045(17)30457-6") + ", " + pm(28781171) + ".",
    ("Outcomes:", [
        "Median overall survival 22.6 months (95% CI 21.0-24.5) with SIRT vs 23.3 months (21.8-24.7); HR 1.04 (0.90-1.19), p=0.61.",
        "Median PFS 11.0 vs 10.3 months; HR 0.90 (0.79-1.02), p=0.11. 12-month cumulative incidence of liver progression 22% (19-26) vs 39% (35-43).",
    ]),
    "Toxicity: grade 3 or worse adverse events 74% (375/507) vs 67% (380/571), OR 1.42 (1.09-1.85); grade 3-4 neutropenia 37% vs 24%; treatment-related deaths 8 vs 3.",
    "Conclusion: no overall survival benefit; early SIRT with first-line chemotherapy in unselected patients cannot be recommended.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5593813")])

EPOCH = E("EPOCH (international, 95 centres; NCT01483027)", "TARE (yttrium-90 glass microspheres) plus second-line chemotherapy vs chemotherapy alone for colorectal liver metastases", [
    "Open-label phase III; 428 patients (215 TARE plus chemotherapy, 213 chemotherapy), May 2012 to August 2020. Unresectable, liver-dominant colorectal liver metastases progressing on first-line oxaliplatin- or irinotecan-based chemotherapy; performance status 0-1, bilirubin 1.2 x ULN or less, albumin 3.0 g/dl or more; no previous liver-directed therapy, ascites or confirmed extrahepatic disease. TheraSphere planned 120 Gy plus or minus 10% (single-compartment dosimetry), whole-liver or unilobar, before second-line chemotherapy. Imaging every 8 weeks. Co-primary endpoints: PFS and hepatic PFS by blinded central review (intention to treat).",
    "Mulcahy MF, Mahvash A, Pracht M, Montazeri AH, Bandula S, Martin RCG 2nd, Herrmann K, Brown E, Zuckerman D, Wilson G, Kim TY, Weaver A, Ross P, Harris WP, Graham J, Mills J, Esteban AY, Johnson MS, Sofocleous CT, Padia SA, Lewandowski RJ, Garin E, Sinclair P, Salem R; EPOCH Investigators. Radioembolization with chemotherapy for colorectal liver metastases: a randomized, open-label, international, multicenter, phase III trial. J Clin Oncol 2021;39(35):3897-3907. "
    + doi("10.1200/JCO.21.01839") + ", " + pm(34541864) + ". Median follow-up 36.0 months (TARE) and 42.3 months (chemotherapy), reverse Kaplan-Meier.",
    ("Outcomes (TARE vs chemotherapy alone):", [
        "Median PFS 8.0 vs 7.2 months, HR 0.69 (95% CI 0.54-0.88), one-sided p=0.0013; median hepatic PFS 9.1 (7.8-9.7) vs 7.2 (5.7-7.6) months, HR 0.59 (0.46-0.77), one-sided p<0.0001.",
        "Objective response 34.0% vs 21.1% (one-sided p=0.0019). Median overall survival 14.0 vs 14.4 months, HR 1.07 (0.86-1.32), one-sided p=0.7229; the trial was not powered for overall survival.",
        "KRAS-mutant tumours (about 47%): PFS HR 0.57 (0.40-0.80); KRAS wild-type HR 0.79.",
    ]),
    "Toxicity (safety cohort 394: 187 vs 207): grade 3 or worse adverse events 68.4% vs 49.3%; grade 5 events 8 vs 4.",
    "Conclusion: TARE added to second-line chemotherapy improved PFS and hepatic PFS, not overall survival. NeoRO's first December 2026 version took these figures from a news report; they are now checked against the full text.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8660005"), ("citation (MSKCC)", "https://synapse.mskcc.org/synapse/works/191864")])

ASTRO_LIVER_SRC = ("From: Apisarnthanarax S, Barry A, Cao M, et al. External beam radiation therapy for primary liver cancers: an ASTRO clinical practice guideline. Pract Radiat Oncol 2022;12:28-51. Read in an "
                   + a("https://ascopost.com/articles/2022/02-february/astro-issues-clinical-guideline-on-external-beam-radiation-therapy-for-primary-liver-cancers/", "ASCO Post summary")
                   + " only; the quality of evidence was not read. Summarised in NeoRO's words.")


def astro_liver(place):
    return G(place, "ASTRO 2022 primary liver cancer guideline: palliation (context for HE.1, which included HCC)", [
        ("Palliation", "External beam RT is conditionally recommended for palliation of symptomatic primary HCC and/or HCC with vascular invasion.", "Conditional"),
    ], ASTRO_LIVER_SRC)


# ================================================================ re-irradiation guidance

ESTRO_EORTC = G("after:General", "ESTRO-EORTC 2022 consensus on re-irradiation: definitions, reporting and decisions", [
    ("Re-irradiation type 1", "A new course whose irradiated volume overlaps geometrically with that of a previous course.", ""),
    ("Re-irradiation type 2", "No direct overlap, but concern about toxicity from cumulative doses.", ""),
    ("Repeat organ irradiation", "No overlap and no cumulative-dose concern; current and previous targets in the same organ but in different regions. <b>Repeat irradiation</b>: no overlap and no cumulative-dose concern, targets in different organs.", ""),
    ("Required reporting items", "Performance status, organ function, histology, type of recurrence, position relative to the previous field (in-field, marginal, out-of-field), re-treatment volume, number of previous courses, interval since previous RT, persistent toxicity (current CTCAE), previous dose, fractionation and technique, treatment intent and goal, dose and fractionation, organ-at-risk constraints, image registration technique, dose-summation method (3D or point; physical or biological), cumulative organ-at-risk doses, follow-up schedule and standardised toxicity scoring. Recommended: biological recalculation of accumulated dose, efficacy of previous RT, image guidance and motion management.", ""),
    ("Team and intent", "Discuss alternatives and salvage options in an interdisciplinary team with the patient (S1); define and communicate treatment intent interdisciplinarily (S3).", "88% and 100% agreement"),
    ("Palliative re-irradiation", "With limited life expectancy, re-irradiation for symptom control may be considered despite excessive cumulative doses (S2).", "76% agreement"),
    ("Against high-dose curative re-irradiation", "Not recommended if estimated survival is under 6 months (S5) or if the best response to previous treatment was progressive disease (S8); weigh carefully within 6 months of previous RT (S7); discuss critically if there is persistent grade 3 or worse radiation-induced toxicity (S6, 88%). Decide on the response to and benefit from the first course rather than general radiobiological assumptions (S9).", "82% agreement"),
    ("Dose accumulation", "Use alpha/beta values established for primary irradiation (S10, 82%); serial organs by maximum dose, parallel organs by irradiated volume (S11, 94%). Full previous treatment information is strongly recommended for high-dose re-irradiation (S12, 76%); if the previous dose distribution is unavailable, assume the prescription dose was given homogeneously (S13, 76%); a 3D overlay is mandatory when the previous dose distribution is available electronically (S15, 88%); sum plans as biologically equieffective doses, EQD2 or BED (S16, 82%).", ""),
    ("Priorities and safety", "Prioritise target vs organs at risk by life expectancy, accepted risk and goal (S17, 94%). If organ-at-risk constraints are not exceeded on summation, re-irradiation can be considered safe (S19, 88%). Reliable recommendations on tissue recovery (dose discounting) exist only for the CNS and spinal cord (S20, 82%).", ""),
    ("Follow-up", "After high-dose re-irradiation, follow up every 3-4 months in the first year, then yearly (S22).", "100% agreement"),
    ("Method and the literature it reviewed", "17 panellists; baseline assessment and 3 Delphi rounds; consensus was 75% or more agree or strongly agree on a 5-point scale. The PRISMA review of PubMed 2000-2020 (493 studies) found that organ-at-risk constraints were reported in 14% of studies, cumulative organ-at-risk dose-volume data in 17%, cumulative target data in 8% and quality of life in 8%; 79% were retrospective and 61% had 50 patients or fewer; head and neck (32%) and brain (24%) were the most common sites.", ""),
], "From: Andratschke N, Willmann J, Appelt AL, Alyamani N, Balermpas P, Baumert BG, Hurkmans C, Hoyer M, Langendijk JA, Kaidar-Person O, van der Linden Y, Meattini I, Niyazi M, Reynaert N, De Ruysscher D, Tanadini-Lang S, Hoskin P, Poortmans P, Nieder C. European Society for Radiotherapy and Oncology and European Organisation for Research and Treatment of Cancer consensus on re-irradiation: definition, reporting, and clinical decision making. Lancet Oncol 2022;23(10):e469-e478 ("
   + doi("10.1016/S1470-2045(22)00447-8") + "; " + a("https://pure.eur.nl/en/publications/european-society-for-radiotherapy-and-oncology-and-european-organ/", "abstract") + ", "
   + a("https://eprints.whiterose.ac.uk/192998/6/Re-irradiation%20Consensus%20-%20Tables.pdf", "author-accepted tables") + ", "
   + a("https://eprints.whiterose.ac.uk/id/eprint/192998/1/Re-irradiation%20Consensus%20-%20Manuscript.pdf", "accepted manuscript")
   + "). Adapted Delphi process with a PRISMA-guided systematic review; endorsed by ESTRO and EORTC. The definitions were first read in a secondary source (Lee and Hoskin, Ann Palliat Med 2024;13(4):1150-1153, "
   + doi("10.21037/apm-24-4") + ", " + a("https://apm.amegroups.org/article/view/124890/html", "full text") + ") and checked in the second pass against the accepted manuscript (not the typeset version). The final list of 41 graded reporting items (Table 1) was not read in full. Percentages are panel agreement. Summarised in NeoRO's words.")

RCR = G("after:General", "Royal College of Radiologists (UK) 2024: principles of re-irradiation", [
    ("Decision", "Discuss every case at the tumour-site MDT and at a separate multidisciplinary RT forum. Ideally 6 months or more after primary treatment and ECOG performance status 2 or better. Re-irradiation is likely inappropriate after long-standing severe late toxicity or non-haematological grade 4 toxicity in an organ that would receive significant dose.", ""),
    ("SABR", "Outside trials, no SABR re-irradiation when tumour infiltrates the lumen of a hollow viscus (gastrointestinal tract, airway, bladder wall). Daily CBCT is recommended for SABR.", ""),
    ("Work-up and planning", "Restage (including PET-CT); review or reconstruct the original plans; classify with the ESTRO-EORTC (Andratschke) system; record cumulative doses as EQD2 or BED with the alpha/beta stated, as physical-dose plan sums are inadequate (especially for SABR). Any recovery discount is at the clinician's discretion and must be documented; no recovery factor is specified. Cumulative organ-at-risk dose usually takes priority over PTV coverage.", ""),
    ("Process", "Prospective peer review; re-consent after planning; toxicity recorded with CTCAE. The document is non-prescriptive and gives no numerical cumulative organ-at-risk limits or alpha/beta values.", ""),
], "From: The Royal College of Radiologists, Clinical Oncology. Principles of reirradiation. London: RCR; April 2024 ("
   + a("https://rcr.ac.uk/media/yd0hya2t/rcr-principles-of-reirradiation-2024.pdf", "full text") + "). Summarised in NeoRO's words.")

BEDDOK = E("ESTRO re-irradiation focus group (Beddok 2026)", "clinical evidence and reporting standards in 28 re-irradiation studies presented at ESTRO 2025", [
    "2,962 abstracts screened, 51 re-irradiation studies, 28 with clinical outcomes analysed. Beddok A, Appelt AL, Corradini S, et al. Clinical evidence and reporting standards in reirradiation: insights from 28 studies at ESTRO 2025, endorsed by the ESTRO reirradiation focus group. Clin Transl Radiat Oncol 2026;57:101090. "
    + doi("10.1016/j.ctro.2025.101090") + ".",
    "Median adherence to the 10 mandatory ESTRO-EORTC reporting items 5 of 10 (IQR 4-7); organ function, cumulative organ-at-risk doses and dose-summation methods were often omitted, and only a minority stated type 1 or type 2. Grade 3 or worse toxicity was generally under 10% in the reported series.",
], read=[("abstract (University of Glasgow)", "https://eprints.gla.ac.uk/376334")], tags=["Review of congress abstracts", "Abstract only"])

GORTEC = E("GETTEC-GORTEC salvage surgery trial (France and Belgium; Janot 2008)", "postoperative re-irradiation with chemotherapy vs observation after salvage surgery for recurrent or second primary head and neck SCC", [
    "Randomised phase III, 1999-2005; 130 patients (65 per arm) with a recurrence or second primary in a previously irradiated area, macroscopically complete resection, no distant metastases and good general condition. RT arm: 60 Gy over 11 weeks with concomitant 5-FU and hydroxyurea. Control: wait and see.",
    "Janot F, de Raucourt D, Benhamou E, Ferron C, Dolivet G, Bensadoun RJ, Hamoir M, Gery B, Julieron M, Castaing M, Bardet E, Gregoire V, Bourhis J. Randomized trial of postoperative reirradiation combined with chemotherapy after salvage surgery compared with salvage surgery alone in head and neck carcinoma. J Clin Oncol 2008;26(34):5518-5523. " + pm(18936479) + ".",
    "Disease-free survival significantly improved with re-irradiation, HR 1.68 (95% CI 1.13-2.50), p=0.01 (HR as expressed in the abstract, favouring the RT arm). Overall survival not significantly different (figures not given in the abstract).",
    "Toxicity: acute grade 3-4 mucositis 28% in the RT arm; late grade 3-4 (RTOG) toxicity at 2 years 39% vs 10% (p=0.06).",
    "Conclusion: full-dose re-irradiation with chemotherapy after salvage surgery improves disease-free survival without a significant effect on overall survival, at the cost of more acute and late toxicity.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/18936479/randomized-trial-of-postoperative-reirradiation-combined-with-chemotherapy-after-salvage-surgery-compared-with-salvage-surgery-alone-in-head-and-neck-carcinoma"),
         ("citation (BVS)", "https://pesquisa.bvsalud.org/portal/resource/e/mdl-18936479")],
   tags=["Abstract only"])

NIVO = E("CA209-9KY (USA, 3 institutions; NCT03521570)", "IMRT re-irradiation 60-66 Gy with concurrent and adjuvant nivolumab for recurrent or second primary head and neck SCC", [
    "Single-arm phase II, 51 patients; previous RT above 40 Gy; RPA class I-II; salvage resection allowed. IMRT 60-66 Gy in 30-33 fractions; nivolumab 240 mg from 2 weeks before RT every 2 weeks x5, then 480 mg every 4 weeks for up to 52 weeks. Primary endpoint: 1-year PFS (40% to 55%).",
    CIT("38780927") + " Median follow-up 24.5 months.",
    "1-year PFS 61.7% (95% CI 49.2-77.4%), above the historical 43.8% (p=0.002). Quality of life stable. The ASCO 2022 report had given 57.8%, and 1-year overall survival 81.7%.",
    "Toxicity: the most common treatment-related event of grade 3 or higher was lymphopenia (12%).",
], read=[ABSTRACT("38780927"), ("abstract (ASCO 2022)", "https://ace.asco.org/content/368132/abstract/207070")], tags=["Abstract only", "Not randomised"])

HN_CONSENSUS = G("after:General", "ReCOG, ESTRO re-irradiation focus group and ASTRO 2026: re-irradiation for recurrent head and neck SCC", [
    ("Patient selection", "Review the previous plan to separate in-field from marginal failure (high, 100%). Avoid re-irradiation for recurrence within 6 months except for urgent palliation (high, 100%); at 6-12 months only in highly selected cases (high, 88%). Postoperative re-irradiation for RPA class I (resected recurrence more than 2 years after the first RT) with positive margins or extracapsular extension (high, 100%); consider it when R0 resection is unlikely even without clearly positive margins (moderate, 82%). Generally no curative-intent re-irradiation for RPA class III (moderate, 76%).", ""),
    ("Volumes", "Definitive CTV = GTV + 5 mm (high, 94%); postoperative high-risk CTV as in primary RT (moderate, 82%); no elective nodal irradiation (high, 100%).", ""),
    ("Dose", "Conventional IMRT: 66 Gy definitive is commonly used (moderate, 82%), 60 Gy postoperative (high, 94%); hyperfractionation is an option but not clearly superior (moderate, 76%). SBRT about 40 Gy in 5 fractions generally recommended (moderate, 76%). Protons can be considered in selected cases (high, 88%); brachytherapy for small (under 25 cc), well-delineated oral cavity or oropharynx tumours (high, 88%).", ""),
    ("Technique", "Postoperative re-irradiation preferably with IMRT rather than SBRT (high, 94%). RPA class II tumours of 25 cc or less: IMRT or SBRT similar (high, 88%); over 25 cc: IMRT appears superior to SBRT (high, 88%). SBRT for unresected laryngeal or hypopharyngeal recurrence only with caution (high, 94%).", ""),
    ("Systemic therapy", "Concomitant chemotherapy case by case, especially for large tumours in fit patients (high, 88%). There is no numbered statement on immunotherapy sequencing.", ""),
    ("Cumulative EQD2 limits", "Carotid: avoid more than 120-125 Gy (alpha/beta 2) where feasible (high, 94%); blowout risk is higher with encasement of more than 180 degrees and prior ulceration (high, 100%). Mandible: osteoradionecrosis risk rises above 114-119 Gy (high, 100%). Spinal cord D0.1cc 50 Gy or less and brainstem 55 Gy or less (moderate, 70%); cord and brainstem surface about 60 Gy case by case (high, 94%). Recovery factors (10-25%) used cautiously and documented (high, 88%).", ""),
    ("Palliation", "Palliative re-irradiation schedules (for example the QUAD shot) are not addressed in the text NeoRO read.", ""),
], "From: Biau J, Beddok A, Sharma M, Malik N, Ghosh Laskar S, Cacicedo J, Embring A, Nuyts S, Mayo C, Paradis KC, Ward MC, Bonomo P, Gan GN, Bahl A, Balermpas P, Chua MLK, Popovtzer A, Simone CB, Vasquez Osorio E, Yom SS, Blanchard P; ReCOG and ESTRO Reirradiation Focus Group. Reirradiation for recurrent head and neck squamous cell carcinoma: international expert consensus recommendations endorsed by the Reirradiation Collaborative Group, the ESTRO Reirradiation Focus Group, and the American Society for Radiation Oncology. Lancet Oncol 2026;27(7):e350-e361 ("
   + doi("10.1016/S1470-2045(26)00174-9") + "; " + a("https://escholarship.org/content/qt4kq0x28z/qt4kq0x28z.pdf", "full text, author repository") + ", " + a("https://escholarship.org/uc/item/4kq0x28z", "record")
   + "). Structured expert consensus with formal agreement levels; the level (high or moderate) and percentage agreement are given in brackets as in the paper. NeoRO's first December 2026 version had the abstract only. Summarised in NeoRO's words. See also " + HN_REC + " and " + wiki("Head_%26_Neck/Palliation", "Head and neck palliation") + ".")

SOAR = E("SOAR-HN (MD Anderson)", "SBRT vs conventionally fractionated re-irradiation, recurrent previously irradiated head and neck SCC not suitable for surgery", [
    "Randomised phase II (number of patients not stated in the source read). ASTRO 2026 Annual Meeting abstract (Phan J; abstract number not seen).",
    "As reported: at 2 years grade 3 or worse radiation toxicity was significantly higher with conventional re-irradiation, with no significant difference in overall survival; the SBRT course took about 2 weeks against several weeks. No figures were given in the source read.",
], read=[("MD Anderson report", "https://www.mdanderson.org/cancerwise/2026/09/astro-2026--top-4-abstracts-advancing-radiation-therapies.html")],
   tags=["Congress report only", "Randomised phase II", "No figures available"])

# ================================================================ lung re-irradiation

ESTRO_LUNG = G("after:External_Beam_Reirradiation", "ESTRO 2026 guideline: high-dose thoracic re-irradiation for NSCLC", [
    ("Selection", "Curative-intent re-irradiation for ECOG 0-1 (Rec 1; moderate, conditional, 87.5%). Avoid it with active widespread distant metastases (Rec 2; moderate, strong, 95.7%). Life expectancy 6 months or more (Rec 3; moderate, strong, 92.0%) and 6 months or more since previous thoracic RT (Rec 4; moderate, strong, 95.8%). Interstitial lung disease only in highly selected cases (Rec 8; moderate, strong, 91.7%). Consider critically after previous or persistent grade 3 or worse toxicity (Rec 9; moderate, strong, 80.0%).", ""),
    ("Palliative re-irradiation", "Palliative re-irradiation is generally safe for symptom control even when high-dose re-irradiation is not feasible (Rec 10). No palliative dose schedules are given.", "88.0% agreement; strength not applicable"),
    ("Work-up", "FDG PET/CT, contrast chest CT and brain MRI before curative-intent re-irradiation (Rec 11; moderate, strong, 92.0%); pathological confirmation when feasible (Rec 12; moderate, conditional, 87.5%).", ""),
    ("Dose", "Peripheral lesions 5 cm or less: SBRT with BED10 100 Gy or more; central tumours need individual evaluation (Rec 22; moderate, conditional, 91.7%). Alternatives of 66 Gy in 33 or 60 Gy in 15 fractions (BED10 84 Gy) need careful cumulative evaluation (Stmt 23; low, 91.7%); 60 Gy in 30 or 55 Gy in 20 fractions for tumours unsuitable for SBRT if cumulative constraints are met (Stmt 24; low, 88.0%). PTV compromise may be considered to meet organ-at-risk constraints (Stmt 25; expert opinion, conditional, 84.0%).", ""),
    ("Technique", "PTV margins 5 mm or less (Rec 20; expert opinion, strong, 100%); VMAT or IMRT (Rec 26; expert opinion, strong, 96.0%); type B or C dose algorithms (Rec 28; moderate, strong, 88.0%); daily online imaging (Rec 30; expert opinion, strong, 84.0%); rigid registration first, with patient-specific QA, for dose accumulation (Rec 33; expert opinion, strong, 96.0%). EQD2 is the preferred accumulation metric. No numerical cumulative organ-at-risk constraints are given; the guideline refers to the ARS consensus.", ""),
    ("Systemic therapy", "Concurrent chemotherapy may improve local control but increases toxicity (oesophagitis), mainly for nodal recurrence (Rec 34; moderate, conditional, 95.8%). Immunotherapy sequentially rather than concurrently, preferably in trials (Rec 35; expert opinion, conditional, 80.0%).", ""),
    ("Follow-up", "Early review at 4-6 weeks (Rec 40; expert opinion, strong, 92.0%); chest CT every 3-4 months for 2 years, then 6-monthly to 5 years (Rec 41; expert opinion, strong, 95.7%).", ""),
], "From: Andratschke N, Willmann J, Ippolito E, Greco C, Rulach R, Vasquez Osorio E, Rimner A, Le Pechoux C, Belderbos J, Dahele M, Guckenberger M, Hanna G, Van Houtte P, Lievens Y, Nestle U, Palma DA, Pottgen C, Ramella S, Salem A, Grimes H, Schytte T, Nuyttens JJ, Chan C, Harrow S, Simone CB 2nd, Ricardi U. ESTRO clinical practice guideline on high-dose thoracic reirradiation for non-small cell lung cancer. Radiother Oncol 2026;222:111707, online 17 July 2026 ("
   + doi("10.1016/j.radonc.2026.111707") + "; " + a("https://eprints.gla.ac.uk/391587/", "abstract") + ", " + a("https://eprints.gla.ac.uk/391587/1/391587.pdf", "accepted manuscript")
   + "). Modified Delphi with 25 experts; 42 recommendations and statements across 8 key questions; built on the American Radium Society systematic review (below) rather than a new review. Labels are quality of evidence, strength and agreement as given in the guideline tables. Summarised in NeoRO's words.")

ARS_LUNG = G("after:External_Beam_Reirradiation", "American Radium Society 2025: appropriate use criteria for re-irradiation of NSCLC", [
    ("Evidence base", "PRISMA review to May 2020: 52 studies (3 prospective); no meta-analysis because of heterogeneity. Across individual studies of definitive re-irradiation: grade 3 or worse oesophageal toxicity 0-9%, pulmonary 0-21%; grade 5 pulmonary 0-3.6%; delayed fatal great-vessel haemorrhage 0-12%.", ""),
    ("Key recommendations", "Definitive thoracic re-irradiation can improve outcomes in selected locoregional recurrences. SBRT is effective, especially after conventional RT, but riskier centrally and not for nodal targets. Concurrent chemotherapy may improve control (nodal disease) but adds toxicity. Image-guided IMRT or protons preferred over 3D conformal RT for central or nodal disease. Insufficient data to recommend hyperfractionation.", ""),
    ("Recurrence after SBRT", "Primary recurrence: SBRT and IMRT usually appropriate; conventional fractionation and IMPT may be appropriate; hyperfractionation and 3D conformal RT usually not appropriate. Nodal recurrence: conventional fractionation, IMRT and IMPT usually appropriate, SBRT usually not; concurrent chemoradiation usually appropriate, sequential may be appropriate, RT alone usually not.", "A / M / U as given"),
    ("Recurrence after definitive chemoradiation", "Primary recurrence: conventional fractionation and IMRT usually appropriate; SBRT, hyperfractionation and IMPT may be appropriate; RT alone usually appropriate, with concurrent or sequential chemotherapy may be appropriate. Nodal, or primary plus nodal, recurrence: conventional fractionation, IMRT and IMPT usually appropriate, SBRT usually not; concurrent chemoradiation usually appropriate (RT alone may be appropriate for primary plus nodal).", "A / M / U as given"),
    ("Composite EQD2 constraints", "Oesophagus V60 under 40%, Dmax under 100 Gy; lung V20 under 40%; heart V40 under 50% (mean as low as reasonably achievable); aorta and great vessels Dmax under 120 Gy; trachea and proximal bronchi Dmax under 110 Gy; spinal cord Dmax under 57 Gy; brachial plexus Dmax under 85 Gy.", ""),
], "From: Simone CB, Amini A, Chetty IJ, et al. American Radium Society appropriate use criteria systematic review and guidelines on reirradiation for non-small cell lung cancer: executive summary. Int J Radiat Oncol Biol Phys 2025;123(1):204-220 ("
   + doi("10.1016/j.ijrobp.2025.03.056") + "; " + a("https://pure.amsterdamumc.nl/ws/files/141994921/American-radium-society-appropriate-use-criteria-systematic-review-and-guidelines-on-reirradiation-for-non-small-cell-lu.pdf", "accepted manuscript")
   + "). A = usually appropriate, M = may be appropriate, U = usually not appropriate. The ESTRO 2026 guideline refers to these constraints. Summarised in NeoRO's words.")

RULACH = E("Systematic review with pooled dose-toxicity modelling (Rulach 2026)", "cumulative oesophageal dose and grade 3 or worse toxicity in thoracic re-irradiation", [
    "Systematic review and pooled logistic regression: 21 studies, 505 patients, 49 grade 3 or worse events (about 43 from studies of recurrent oesophageal cancer).",
    "Rulach R, Harrow S, Chalmers AJ, Fenwick J. Cumulative oesophageal dose and risk of high-grade toxicity in thoracic re-irradiation: a dose/toxicity analysis. Clin Transl Radiat Oncol 2026;57:101108. " + doi("10.1016/j.ctro.2026.101108") + ".",
    ("Findings:", [
        "Median cumulative oesophageal Dmax 84.8 Gy3 EQD2 (range 3.7-220.6); median interval between courses 15.5 months.",
        "Concurrent chemotherapy and cumulative Dmax predicted toxicity (p<0.001); the interval did not (p=0.991).",
        "Dose for a 5% risk of grade 3 or worse toxicity: 94.2 Gy3 without chemotherapy (95% CI 79.6-142.8) and 43.0 Gy3 with chemotherapy (-18.5 to 108.8). In a 144-patient subset, toxicity was 46.6% above vs 7% below 94.2 Gy3.",
    ]),
    "Conclusion: the authors propose a cumulative oesophageal Dmax under 95 Gy3 EQD2 to keep grade 3 or worse toxicity under 5%, consistent with the American Radium Society limit; concurrent chemotherapy raises the risk substantially. The data are retrospective and heterogeneous.",
], read=[("full text (UCL Discovery)", "https://discovery.ucl.ac.uk/id/eprint/10220869/1/Fenwick_1-s2.0-S2405630826000030-main.pdf")],
   tags=["Systematic review", "Pooled modelling of retrospective data"])

LUNG_PLAN = G("after:External_Beam_Reirradiation", "ESTRO re-irradiation and lung focus groups with ReCOG 2026: how to plan and deliver lung cancer re-irradiation", [
    ("Workflow", "Expert panel from 14 centres. Retrieve previous treatment data, positioning and motion management; accumulate the previous dose on an equieffective basis by deformable registration or organ-at-risk-focused rigid registration; include the previous dose explicitly in optimisation; use daily online volumetric imaging; document the process.", ""),
], "From: Hoffmann L, Matrosic CK, Andratschke N, et al. How to plan and deliver lung cancer reirradiation: a consensus approach from the ESTRO reirradiation and lung focus groups and ReCOG. Radiother Oncol 2026 (early online); "
   + doi("10.1016/j.radonc.2026.111837") + ", " + pm(42906635) + " (" + a("https://eprints.gla.ac.uk/397710/", "abstract") + "). Abstract only. Summarised in NeoRO's words.")

# ================================================================ pelvic re-irradiation

SLEVIN = G("after:General", "International Delphi consensus 2021: pelvic SABR re-irradiation (Slevin)", [
    ("Selection", "WHO performance status 2 or better is generally advised (86%). Grade 2 late toxicity warrants caution; grade 3 or worse late toxicity should generally preclude SABR re-irradiation.", ""),
    ("Dose", "30-37.5 Gy in 5-6 fractions, or 21-27 Gy in 3 fractions on alternate days (76%).", ""),
    ("Technique", "Supine, reproducible immobilisation, IMRT and daily online verification (95%). If needed to meet organ-at-risk constraints, at least 70% of the PTV should receive the prescription dose (81%); organ-at-risk constraints generally take priority over coverage (90%).", ""),
    ("Cumulative EQD2 limits (0.5 cc unless stated)", "Bladder: optimal 80 Gy (alpha/beta 3; no consensus), mandatory maximum 110 Gy after 12 months or more (consensus, 81%). Small bowel: optimal 70 Gy, maximum 90 Gy (neither reached consensus). Cauda equina and sacral plexus: optimal 67 Gy (alpha/beta 2) to 0.1 cc (consensus), maximum 85 Gy (no consensus). Colon, sigmoid and rectum: optimal 80 Gy, maximum 100 Gy (no consensus).", ""),
    ("No consensus", "A minimum interval of 12 months (43%), a maximum of 3 lesions, a maximum size of 6 cm, or a maximum PTV point dose of 140% (73%).", ""),
], "From: Slevin F, Aitken K, Alongi F, et al. An international Delphi consensus for pelvic stereotactic ablative radiotherapy re-irradiation. Radiother Oncol 2021 (pages 104-114); "
   + doi("10.1016/j.radonc.2021.09.010") + " (" + a("https://discovery-pp.ucl.ac.uk/10135766/1/1-s2.0-S0167814021067335-main.pdf", "accepted manuscript") + "). 41 radiation oncologists invited; 23, 21 and 22 took part in rounds 1-3; consensus was 75% or more agreement, reached for 29 of 44 statements (66%). Percentages are panel agreement. Summarised in NeoRO's words.")

RECTAL_SR14 = E("Systematic review (2014, PMID 25613395)", "re-irradiation of locally recurrent rectal cancer", [
    "Medline, Embase and Cochrane; 353 records; 10 publications on 7 studies, 375 patients. Title, authors and journal were not shown on the page read (Elsevier Ireland, 2014). " + pm(25613395) + ".",
    "Median initial dose 50.4 Gy, given 8-30 months before re-irradiation. Re-irradiation was mostly hyperfractionated chemoradiation (1.2-1.5 Gy twice daily) or 1.8 Gy daily chemoradiation, to a median total of 30-40 Gy to the GTV with 2-4 cm margins. Median survival 39-60 months after resection vs 12-16 months in palliative patients. Good symptom relief in 82-100%.",
    "Toxicity: acute diarrhoea 9-20%; late toxicity insufficiently reported.",
    "Conclusion: limited-volume re-irradiation is feasible; hyperfractionated chemoradiation is preferred when resection is planned; good symptom relief in the palliative setting.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/25613395/")], tags=["Systematic review", "Abstract only"])

MANTELLO = E("Systematic review (Mantello 2023, Italy)", "modern techniques (carbon ions, IMRT, SBRT) for re-irradiation of locally recurrent rectal cancer", [
    "7 publications (8 cohorts), 230 patients, 2011-2022 (6 retrospective, 1 phase II). Mantello G, Galofaro E, Bisello S, et al. Modern techniques in re-irradiation for locally recurrent rectal cancer: a systematic review. Cancers (Basel) 2023;15(19):4838. " + doi("10.3390/cancers15194838") + ".",
    "Previous RT median 50.2 Gy; re-irradiation median 46.8 Gy (16.0-70.4) at a median 4.4 Gy per fraction (1.3 Gy twice daily to 12 Gy). Median local control 89.0% at 1 year, 71.6% at 2, 69% at 3 and 62% at 5 years; median overall survival 90.0%, 73.0%, 61% and 49%; median overall survival 36.9 months.",
    "Toxicity: acute grade 3 0-22.7%; late grade 3 0-37.7% (highest in a carbon-ion cohort, including 16.9% infection).",
    "Conclusion: promising compared with 3D techniques; comparative prospective data are needed.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10571716/")], tags=["Systematic review", "Non-randomised studies"])

RECOG_GI = E("ReCOG lower GI working group (Kronborg 2026)", "survey of ongoing rectal and anal re-irradiation trials", [
    "Kronborg C, Appelt A, Burger P, et al. Reirradiation of lower gastrointestinal cancer: a survey of ongoing trials by the Reirradiation Collaborative group (ReCOG). Tech Innov Patient Support Radiat Oncol 2026;40:100434. " + doi("10.1016/j.tipsro.2026.100434") + ".",
    "21 eligible trials identified (registries searched July 2024, updated January 2025); 9 principal investigators answered a 40-item questionnaire. Most trials were of type 1 re-irradiation, with wide variation in dose-fractionation, modality, margins, organ-at-risk objectives and dose-accumulation methods. Pragmatic (not formal consensus) reporting recommendations: intent, terminology, previous plans in DICOM-RT, predefined cumulative-dose methods, endpoints, uniform toxicity timepoints and patient-reported outcomes.",
], read=[("full text (University of Glasgow)", "https://eprints.gla.ac.uk/395841/1/395841.pdf")], tags=["Survey of ongoing trials"])

ESGO_REIRR = G("after:Gynecologic_cancer", "ESGO/ESTRO/ESP 2023 cervical cancer guideline: central recurrence after RT", [
    ("Re-irradiation", "Re-irradiation with image-guided adaptive brachytherapy could be considered in selected patients with central recurrence after RT, only in specialised centres.", "IV, C"),
], ESGO_SRC)

# ================================================================ haemostatic RT

TEY17 = E("Meta-analysis (Tey 2017, Singapore)", "palliative RT for gastric cancer", [
    "7 non-comparative retrospective observational studies, 291 patients.",
    "Tey J, Soon YY, Koh WY, Leong CN, Choo BA, Ho F, Vellayappan B, Lim K, Tham IWK. Palliative radiotherapy for gastric cancer: a systematic review and meta-analysis. Oncotarget 2017 (published 20 February 2017). " + doi("10.18632/oncotarget.15554") + ".",
    ("Outcomes:", [
        "Pooled response: bleeding 74% (95% CI 0.64-0.85; I2 68%); pain 67% (0.36-1.23; I2 66%); obstruction 68% (0.45-1.03; I2 64%).",
        "BED data were available for only 122 patients; bleeding response was not different for BED 39 Gy or more vs less than 39 Gy (p=0.39). The paper also prints a risk ratio for this comparison that does not agree with the p value, so it is left out here. Two studies suggested worse local control with BED below 41 Gy. Duration of response 1.5-11.4 months.",
    ]),
    "Toxicity: grade 3-4 acute toxicity up to 15% with RT alone and up to 25% with chemoradiotherapy; 1 of 12 had late grade 3 gastrointestinal haemorrhage after chemoradiotherapy. No quality-of-life data.",
    "Conclusion: about two-thirds of patients benefit; low-BED regimens appear adequate; the best fractionation is unclear.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5421969/")], tags=["Meta-analysis", "Retrospective studies only"])

VIANI = E("Meta-analysis and meta-regression (Viani 2020, Brazil)", "bleeding response vs BED in palliative RT for gastric cancer", [
    "PRISMA and MOOSE; 11 non-comparative studies (10 retrospective, 1 prospective), 409 patients; meta-regression of BED against bleeding response.",
    "Viani GA, Arruda CV, Hamamura AC, Faustino AC, Danelichen AFB, Matsuura FK, Neves LVF. Palliative radiotherapy for gastric cancer: is there a dose relationship between bleeding response and radiotherapy? Clinics (Sao Paulo) 2020;e1644. " + doi("10.6061/clinics/2020/e1644") + ".",
    "Pooled bleeding response 0.77 (95% CI 0.73-0.81). By BED10: 40 Gy or more 0.79; 30-39 Gy 0.79 (0.71-0.86); below 30 Gy 0.64 (0.5-0.7), significantly lower. Responders survived about 2.5 months longer (pooled).",
    "Conclusion: bleeding response correlates with BED; the authors suggest BED10 above 30 Gy, keeping short high-dose-per-fraction schedules for urgent haemostasis, with 3D conformal technique; no exact optimal cut-off was identified.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7454140/")], tags=["Meta-analysis", "Observational studies"])

TEY19 = E("National University Hospital Singapore (Tey 2019; NCT01341756)", "36 Gy in 12 fractions for symptomatic locally advanced gastric cancer", [
    "Single-arm phase II, October 2009 to July 2014; 50 patients (target of 63 not reached because of slow accrual); 36 Gy in 12 daily fractions, 3D conformal. Primary endpoint: symptom response (for bleeding, no further transfusion and/or melaena at the end of RT).",
    "Tey J, Zheng H, Soon YY, et al. Palliative radiotherapy in symptomatic locally advanced gastric cancer: a phase II trial. Cancer Med 2019. " + doi("10.1002/cam4.2021") + ".",
    "Bleeding response 80% (40/50), median duration of response 102 days; pain 1 of 1, obstruction 2 of 2. Fatigue (QLQ-C30) improved in 50% at the end of RT and 63% at 1 month; dysphagia (STO22) improved in 42% and 44%; questionnaire completion fell to 42% at 1 month. Median overall survival about 83-85 days.",
    "Toxicity: grade 1-2 nausea 40%, grade 1-2 fatigue 12%; grade 3 in 2 patients (5%: gastritis, anorexia).",
    "Conclusion: effective and well tolerated; a phase III trial against a shorter schedule was planned (not found by NeoRO).",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6488108/")], tags=["Not randomised", "Phase II"])

JROSG = E("JROSG 17-3 (Japan, 15 institutions; UMIN000029580)", "palliative RT for bleeding gastric cancer", [
    "Multicentre prospective observational study, October 2017 to September 2020; 55 patients with bleeding needing transfusion or Hb below 8.0 g/dL within 4 weeks, ECOG 0-3. 3D RT, median 20 Gy (range 8-45) in a median of 5 fractions, mostly 8 Gy in 1, 20 Gy in 5 or 30 Gy in 10 fractions; 50 of 53 treated completed RT. Primary endpoint: bleeding response at 4 weeks.",
    "Saito T, Kosugi T, Shikama N, et al. Treatment response after palliative radiotherapy for bleeding gastric cancer: a multicenter prospective observational study (JROSG 17-3). Gastric Cancer 2022;25:411-421. " + doi("10.1007/s10120-021-01254-w") + ". Median follow-up 12.1 months.",
    ("Outcomes:", [
        "Bleeding response at 4 weeks 53% (95% CI 39-66%) by intention to treat and 78% (61-90%) per protocol; by intention to treat 47% at 2 weeks and 49% at 8 weeks; per protocol 56% at 2 weeks and 90% at 8 weeks.",
        "Rebleeding in 12 of 38 responders (32%); restricted mean duration of response 2.3 months. Median overall survival 3.8 months (2.8-6.1). BED was not associated with response, rebleeding or survival.",
    ]),
    "Toxicity: RT-related grade 1 20%, grade 2 16%, grade 3 2%; no grade 4 or worse.",
    "Secondary analyses: (a) Clin Oncol (R Coll Radiol) 2022;34(12):e505-e514 (" + pm(35654667) + "): breathlessness, pain and distress improved over time after adjustment for the Palliative Prognostic Index (PPI); fatigue and distress improved only with BED 14.4 Gy or less (a single 8 Gy). (b) Sekii S, Saito T, Kosugi T, et al. Clin Transl Radiat Oncol 2023, "
    + doi("10.1016/j.ctro.2023.100657") + ": median overall survival 6.7 months (PPI 2 or less), 2.8 months (PPI 2.5-4) and 1.0 month (PPI above 4), log-rank p=0.021; a PPI cut-off of 2 for death within 2 months had a positive predictive value of 47% and negative predictive value of 95%; the authors recommend a single 8 Gy for PPI above 2.",
    "Conclusion: relatively low-dose palliative RT may improve anaemia with mild toxicity; randomised trials are needed to define the dose.",
], read=[("abstract (Springer)", "https://link.springer.com/article/10.1007/s10120-021-01254-w"), ("full text (Springer)", "https://link.springer.com/content/pdf/10.1007/s10120-021-01254-w.pdf"),
         ("quality-of-life analysis (BVS)", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-35654667"), ("prognostic analysis (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10339127/")],
   tags=["Not randomised"])

TANAKA = E("Literature review (Tanaka 2024)", "haemostatic palliative RT for gastric cancer", [
    "Tanaka O. Hemostatic palliative radiotherapy for gastric cancer: a literature review. Tech Innov Patient Support Radiat Oncol 2024. " + doi("10.1016/j.tipsro.2024.100266") + ".",
    "No randomised trials of haemostatic gastric RT were identified. Prospective studies: Tey 2019 phase II and JROSG 17-3 (above), and a Tanaka 2020 pilot (UMIN000026362) of 20 Gy in 5 fractions to the whole stomach in 31 patients, with a response in 80% (25/31); 6 responders were re-irradiated (15 Gy in 5 fractions, partial stomach) and all responded.",
    "The review notes that about BED10 30 Gy (EQD2 24 Gy) has a haemostatic effect, and calls for trials comparing 1, 5 or 10 fractions.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11345308/")], tags=["Narrative review"])

VERSCHUREN = E("Narrative review (Verschuren 2024, Belgium)", "haemostatic RT across tumour sites", [
    "Verschuren P, Christiaens M, Oldenburger E. Hemostatic radiotherapy: a narrative review of the literature. Ann Palliat Med 2024. " + doi("10.21037/apm-24-26") + ".",
    "PubMed 2003 to December 2023; 54 studies (45 retrospective, 9 prospective: 1 phase I, 3 phase II); about 63% from Asia; no meta-analysis.",
    "Gastric (22 studies): response mostly 70-95%. Bladder haematuria: for example 61% with low BED vs 77% with high BED in Tey et al.; in Ogita et al. BED10 36 Gy or more prolonged haematuria control (8.4 vs 0.7 months, p=0.02). Rectal: 86.7% (Chia et al.). Haemoptysis: 86-97% in several series. Mixed sites: 75.7-89%.",
    "30 Gy in 10 fractions (BED10 39 Gy) is widely used; shorter courses are preferred with poor performance status.",
], read=[("full text (KU Leuven)", "https://lirias.kuleuven.be/retrieve/768364")], tags=["Narrative review"])

SR_BLEED = E("Systematic review (2023, PMID 37355413)", "palliative RT for bleeding across tumour types", [
    "Medline, Embase and Cochrane, January 1947 to May 2017; 836 abstracts screened; 13 prospective and 45 retrospective studies; heterogeneity prevented quantitative pooling. Authors and journal were not shown on the page read (Elsevier, 2023). " + pm(37355413) + ".",
    "Higher median doses and hypofractionated schedules gave numerically higher control rates; brachytherapy appeared effective, particularly for gynaecological malignancies.",
    "Conclusion: palliative RT helps manage bleeding; treatment should be individualised, and prospective dose studies are needed.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/37355413/")], tags=["Systematic review", "Abstract only"])

ASTRO_GASTRIC = G("after:hemo-guidelines", "ASTRO 2026 gastric cancer guideline: palliation (from the press release and news summaries)", [
    ("Palliative RT", "Palliative RT is recommended for unresectable locally advanced or metastatic gastric cancer to relieve bleeding, pain, obstruction and other symptoms.", "Recommended (press release; quality of evidence not stated)"),
    ("Re-irradiation", "Re-irradiation may be considered in the palliative setting for selected patients.", ""),
    ("Limited metastatic sites", "RT or surgery to all visible metastases, with systemic therapy, is conditionally recommended.", "Conditionally recommended (press release)"),
], "From: Anker CJ, Arshad J, Cellini F, Dehal A, Dolan J, Gillett SR, Haddock MG, Haustermans K, Hong TS, Howell KJ, Jabbour SK, Kitano M, Lin C, Lloyd S, Peterson J, Roeder F, Smith GL, Stewart J, Tchelebi LT, Bradfield L, Willett CG. Radiation therapy for gastric cancer: an ASTRO clinical practice guideline. Pract Radiat Oncol 2026;16(2):119-141 ("
   + doi("10.1016/j.prro.2025.10.010") + ", " + pm(41317985) + "), web-posted November 2025; endorsed by ARS, ESTRO, RANZCR and SSO. Key question 2 covers unresectable locoregional disease, oligometastases and palliation. Strength labels are the press release's words. Read in the "
   + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer", "ASTRO news release") + ", an "
   + a("https://ascopost.com/articles/2025/11-november/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer/", "ASCO Post summary") + " and a truncated "
   + a("https://scholars.duke.edu/publication/1696123", "abstract")
   + " only: the strength and quality labels of the palliative recommendations and the palliative dose-fractionation were not read. Summarised in NeoRO's words.")


def esgo_bleed(place):
    return G(place, "ESGO/ESTRO/ESP 2023 cervical cancer guideline: vaginal bleeding", [
        ("Vaginal bleeding", "Vaginal packing, selective embolisation or palliative RT (where feasible) are recommended; there is not enough evidence to prefer one of them.", "IV, B"),
    ], ESGO_SRC)


# ================================================================ visceral pain

CELIAC = E("Coeliac plexus radiosurgery (8 hospitals in Israel, Poland, Canada, USA and Portugal; NCT03323489)", "single 25 Gy to the coeliac plexus for retroperitoneal pain (single-arm phase II, no comparator)", [
    "Single-arm phase II, not randomised and not level 1 evidence. 125 treated January 2018 to December 2021, 90 evaluable for efficacy (92% pancreatic cancer, 86% metastatic; median baseline pain 6). Age 18 or over, BPI-SF average pain 5-10, ECOG 0-2, pancreatic cancer or another tumour involving the coeliac axis. Single 25 Gy photon fraction to the coeliac plexus. Primary endpoint: reduction of 2 or more points in BPI-SF average pain at 3 weeks.",
    "Lawrence YR, Miszczyk M, Dawson LA, Diaz Pardo DA, Aguiar A, Limon D, Pfeffer RM, Buckstein M, Barry AS, Meron T, Dicker AP, Wydmanski J, Zimmermann C, Margalit O, Hausner D, Morag O, Golan T, Jacobson G, Dubinski S, Stanescu T, Fluss R, Freedman LS, Ben-Ayun M, Symon Z. Celiac plexus radiosurgery for pain management in advanced cancer: a multicentre, single-arm, phase 2 trial. Lancet Oncol 2024;25(8):1070-1079. "
    + doi("10.1016/S1470-2045(24)00223-7") + ".",
    ("Outcomes:", [
        "Partial or better pain response at 3 weeks 53% (48/90; 95% CI 42-64%).",
        "From a news report of the paper: median average pain fell by 2.5 points at 3 weeks and 3.2 at 6 weeks; mean change in worst pain -2.5 at 3 weeks and -3.4 at 6 weeks; 84 patients were on opioids at baseline (median 30.9 mg intravenous morphine equivalent per day), and at 3 weeks the mean change was -5.3 mg in responders and +5.4 mg in non-responders.",
    ]),
    "Toxicity (125 treated): grade 3-4 events regardless of attribution: abdominal pain 28%, fatigue 18%. 11 serious grade 3 or worse events: 2 grade 3 events probably treatment-related (abdominal pain, nausea) and 9 possibly related, including 2 duodenal haemorrhages and 2 grade 5 events (gastrointestinal bleeding from suspected varices on day 24; progressive pancreatic cancer on day 89).",
    ("Quality-of-life follow-up (pre-specified secondary analysis):", [
        "Barry AS, Fluss R, Dawson LA, et al., Lawrence YR. Celiac plexus radiosurgery for retroperitoneal pain in advanced cancer: a pre-specified secondary analysis of health-related quality of life in a phase II single-arm trial. eClinicalMedicine 2026;95:103968. " + doi("10.1016/j.eclinm.2026.103968") + ", " + pm(42163973) + ".",
        "FACT-Hep available in 51 patients (57%) at 3 weeks and 44 (49%) at 6 weeks. Mean FACT-Hep total +9.3 at 3 weeks (p=0.0017) and +19.6 at 6 weeks (95% CI 13-26.3, p<0.0001), a 22% improvement, clinically significant at 6 weeks; mean daily intravenous morphine equivalent 35.9 mg. (Percentages are of the 90 evaluable patients.)",
    ]),
    "Conclusion: the authors see a possible non-invasive palliative option and recommend a randomised comparison with coeliac block or neurolysis. A long-term efficacy abstract (J Clin Oncol 2026;44(2 suppl):714, ASCO GI 2026) exists, but its results could not be read. NeoRO's first December 2026 version took the main figures from a news report; the design, citation and toxicity are now from the abstract.",
], read=[("abstract (University College Cork)", "https://research.ucc.ie/en/publications/celiac-plexus-radiosurgery-for-pain-management-in-advanced-cancer-2/"),
         ("citation with DOI (library record)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_3082834053"),
         ("quality-of-life analysis (Jefferson)", "https://jdc.jefferson.edu/radoncfp/235"),
         ("ASCO Post report", "https://ascopost.com/articles/2024/07-july/pancreatic-cancer-celiac-plexus-radiosurgery-for-retroperitoneal-pain-syndrome/")],
   tags=["Single-arm phase II", "Not randomised", "Abstract only"])

BUWENGE22 = E("Systematic review (Buwenge 2022, Bologna)", "pain relief after SBRT for pancreatic adenocarcinoma (update)", [
    "19 papers, 615 patients (296 with pain before SBRT); risk of bias (ROBINS-I) mostly serious or critical; GRADE certainty mostly low or very low.",
    "Buwenge M, Arcelli A, Cellini F, et al. Pain relief after stereotactic radiotherapy of pancreatic adenocarcinoma: an updated systematic review. Curr Oncol 2022;29(4):2616-2629. " + doi("10.3390/curroncol29040214") + ".",
    "Pooled complete pain response 51.9% (95% CI 39.3-64.3%; 3 studies; I2 79.1%); overall response 78.3% (71.0-84.5%; 9 studies; I2 79.4%); analgesic reduction or suspension 71.5% (61.6-80.0%; 6 studies). Intermediate EQD2 (68-79.7 Gy) gave higher overall response (78.6-90%) than low doses (31.3-50 Gy; 44.4-57.1%); dose-response regression p=0.005 after removing one outlier.",
    "Toxicity: gastric perforation only in the study with the highest dose (EQD2 93.8 Gy).",
    "Conclusion: SBRT is reasonably effective for pain; very high doses may be harmful; prospective studies with patient-reported outcomes are needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9032429/")], tags=["Systematic review", "Non-randomised studies"])

BUWENGE18 = E("Systematic review (Buwenge 2018)", "SBRT for pain relief in pancreatic cancer", [
    "Buwenge M, Macchia G, Arcelli A, et al. Stereotactic radiotherapy of pancreatic cancer: a systematic review on pain relief. J Pain Res 2018;11:2169-2178. " + doi("10.2147/JPR.S167994") + ".",
    "14 studies, 479 patients. Global pain response 84.9% (95% CI 75.8-91.5%; 5 studies); analgesic reduction or suspension 69.5% (59.5-78.3%); complete response 54.2% (40.8-67.3%; 3 studies).",
    "Toxicity: grade 3 or worse acute 3.3-18.0%; grade 3 or worse late 6.0-8.2% (duodenal obstruction or ulcer, bleeding, gastric perforation).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6174909")], tags=["Systematic review"])

MASPAC = E("MASPAC (Germany and Switzerland; NCT05114213, DRKS00025801)", "MR-guided adaptive SBRT to the primary plus chemotherapy vs chemotherapy alone for pain in metastatic pancreatic cancer", [
    "Open-label randomised trial in 3 centres, 92 patients planned (1:1); metastatic pancreatic ductal adenocarcinoma with at least stable disease after 8 weeks of chemotherapy; SBRT 5 x 6.6 Gy at the 80% isodose between chemotherapy cycles. Primary endpoint: mean cumulative pain index (NRS). First results were expected at the end of 2024; none were found.",
    "Pavic M, Niyazi M, Wilke L, et al. MR-guided adaptive stereotactic body radiotherapy (SBRT) of primary tumor for pain control in metastatic pancreatic ductal adenocarcinoma (mPDAC): an open randomized, multicentric, parallel group clinical trial (MASPAC). Radiat Oncol 2022;17:18. "
    + doi("10.1186/s13014-022-01988-6") + ", " + pm(35078490) + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8788088")], tags=["Protocol only / ongoing"])


# ================================================================ pages

def pelvic():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Bladder:</b> in the MRC BA09 randomised trial (500 patients), 21 Gy in 3 fractions palliated about as well as 35 Gy in 10 fractions (symptomatic improvement 64% vs 71%, survival HR 0.99). A 2021 meta-analysis found that higher doses did not improve haematuria response but made it last longer.</li>
<li><b>Rectal and prostate:</b> systematic reviews of mostly retrospective series report symptom responses of about 70-75%, with no clear dose-response; no randomised trial of schedules was found.</li>
<li><b>Gynaecological:</b> a small randomised trial from PGIMER (congress abstract only) found monthly single 8 Gy fractions comparable to 30 Gy in 10 fractions; systematic reviews show no proven advantage for higher, more fractionated doses. The Norwegian PallSoft trial (8 Gy x1 vs 25 Gy in 5) is recruiting.</li>
<li><b>Guidelines:</b> ASTRO 2026 recommends bladder-directed RT for local control and palliation of high-burden metastatic or locally symptomatic bladder cancer, conditionally recommends it for low-burden metastatic disease responding to systemic therapy, and does not recommend it for asymptomatic high-burden disease (press-release wording; strength and quality labels in the guideline itself not read); ESGO/ESTRO/ESP 2023 supports palliative RT for painful pelvic progression and vaginal bleeding. UK RCR guidance is forthcoming. See also """ + GUIDE + " and " + HEMO + """.</li>
<li><b>Metastatic cervical cancer:</b> a 2023 systematic review of retrospective cohorts suggests longer survival with definitive pelvic RT, but the evidence is of low quality (under Definitive Treatment in Metastatic Setting).</li>
</ul>""")
    bladder = S("after:Palliation_of_Pelvic_Malignancies", "Bladder cancer", [BA09, TEY21])
    rectal = S("after:Palliation_of_Pelvic_Malignancies", "Rectal cancer", [CAMERON14, BISSON, CAMERON16],
               intro="No randomised trial of palliative pelvic RT schedules for rectal cancer was found.")
    prostate = S("after:Palliation_of_Pelvic_Malignancies", "Prostate cancer", [CAMERON13],
                 intro="No randomised trial of palliative pelvic RT schedules for prostate cancer was found.")
    gyn = S("after:Palliation_of_Pelvic_Malignancies", "Gynaecological cancers", [PGIMER, VANLONK, ANGHEL, CHEMA],
            intro="The Ethiopian cohort used the RTOG 85-02 quad-shot schedule described below.")
    ongoing = S("after:Palliation_of_Pelvic_Malignancies", "Ongoing randomised trials", [PALLSOFT])
    met_review = S("after:Definitive_Treatment_in_Metastatic_Setting", "Systematic review", [STAGE4B])
    # Boxes with the same anchor appear in reverse order of listing, so each anchor's list is bottom-up.
    write("Palliation/Pelvic",
          "Palliative pelvic RT: MRC BA09; meta-analysis and systematic reviews for bladder (Tey 2021), rectal (Cameron 2014, Bisson 2025), prostate (Cameron 2013) and gynaecological cancers (van Lonkhuijzen 2011, Anghel 2024); PGIMER randomised abstract; QUADSHOT cohort; PallSoft (ongoing); stage IVB cervix review; ASTRO 2026 bladder guideline (second pass: statements and strengths from the press release) and ESGO/ESTRO/ESP 2023 cervix guidelines",
          D, [top,
              ongoing, gyn, prostate, rectal, bladder, RCR_NOTE, ESGO_PALL, ASTRO_BLADDER,
              met_review, ESGO_MET])


def liver_mets():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Painful liver metastases:</b> in the CCTG HE.1 randomised phase III trial (66 patients; Lancet Oncol 2024;25:1337-1346), a single 8 Gy to the liver with supportive care improved pain at 1 month more often than supportive care alone (67% vs 22% of assessable patients). See also """ + VISC + """.</li>
<li><b>SBRT vs ablation:</b> the randomised phase II LAVA-CRLM trial found no difference in local control between SBRT and microwave ablation for small colorectal liver metastases, with less toxicity after SBRT; COLLISION-XL (3-5 cm lesions) is recruiting.</li>
<li><b>SBRT outcomes:</b> a meta-analysis of mostly non-randomised studies with ISRS practice guidelines (Franzese, Pract Radiat Oncol 2025; 33 studies, 3,101 patients) reports pooled local control of 85% at 1 year and 68% at 3 years, with grade 3-4 toxicity of 3%; its graded recommendations were not read.</li>
<li><b>Radioembolisation:</b> first-line SIRT added to FOLFOX did not improve survival (FOXFIRE/SIRFLOX/FOXFIRE-Global); second-line TARE in EPOCH (phase III, 428 patients; figures now checked against the full text) improved PFS (HR 0.69) and hepatic PFS (HR 0.59) without a survival difference (HR 1.07), with more grade 3 or worse events (68.4% vs 49.3%).</li>
<li>The boxes are under Treatment; see also """ + LIVER_TX + " and " + OLIGO + """.</li>
</ul>""")
    pall = S("after:Treatment", "Palliative liver RT for pain", [HE1])
    sbrt = S("after:Treatment", "SBRT for liver metastases", [LAVA, COLLISION_XL, ISRS])
    sirt = S("after:Treatment", "Radioembolisation (SIRT/TARE) for colorectal liver metastases", [FOXFIRE, EPOCH])
    write("Liver/Liver_Mets",
          "Liver metastases: CCTG HE.1 (palliative 8 Gy; full citation); LAVA-CRLM (SBRT vs microwave ablation, randomised phase II); COLLISION-XL (protocol); ISRS 2025 meta-analysis (Franzese); FOXFIRE/SIRFLOX/FOXFIRE-Global combined analysis; EPOCH (full-text figures); ASTRO 2022 primary liver cancer guideline (palliation)",
          D, [top, sirt, sbrt, pall, astro_liver("after:Treatment")])


def reirradiation():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Definitions and reporting:</b> the ESTRO-EORTC 2022 consensus separates re-irradiation type 1 (overlapping volumes) and type 2 (no overlap but cumulative-dose concern) from repeat organ and repeat irradiation, lists required reporting items, and advises summing doses as EQD2 or BED. A 2026 review of ESTRO 2025 abstracts found that studies reported a median of only 5 of the 10 mandatory items.</li>
<li><b>UK practice:</b> the RCR 2024 principles ask for MDT and RT-forum review, ideally 6 months or more after the first course, and advise against SABR re-irradiation where tumour infiltrates the lumen of a hollow viscus outside trials.</li>
<li><b>Palliative intent:</b> with limited life expectancy, re-irradiation for symptom control may be considered despite excessive cumulative doses (ESTRO-EORTC, 76% agreement).</li>
<li><b>Head and neck:</b> in the GETTEC-GORTEC randomised phase III trial (Janot 2008), postoperative re-irradiation with chemotherapy improved disease-free survival but not overall survival, with more late toxicity. Further trials are on """ + HN_REC + """. The randomised phase II SOAR-HN trial (ASTRO 2026 congress report, no figures) reported less grade 3 or worse toxicity with SBRT than with conventional re-irradiation and no survival difference.</li>
<li><b>ReCOG/ESTRO/ASTRO 2026 head and neck consensus:</b> no re-irradiation within 6 months of the first course except for urgent palliation (100% agreement); SBRT about 40 Gy in 5 fractions; IMRT preferred over SBRT for tumours over 25 cc; cumulative carotid dose below 120-125 Gy EQD2 where feasible, cord D0.1cc 50 Gy or less and brainstem 55 Gy or less. See also """ + HN_REC + """.</li>
<li>Site guidance: the ESTRO 2026 thoracic guideline, the American Radium Society 2025 lung criteria and a 2026 pooled oesophageal dose-toxicity analysis on """ + REIRR_LUNG + ", the pelvic SABR Delphi limits on " + REIRR_PELVIS + """.</li>
</ul>""")
    hn = S("after:General", "Head and neck re-irradiation", [GORTEC, SOAR, NIVO],
           intro="SOAR-HN is a randomised phase II congress report; the single-arm phase II nivolumab study is listed for context only. More on " + HN_REC + ".")
    report = S("after:General", "Reporting in recent re-irradiation studies", [BEDDOK])
    lung = HTML("after:Lung_Reirradiation", "<p>The <b>ESTRO 2026 clinical practice guideline on high-dose thoracic re-irradiation for NSCLC</b> and the 2026 ESTRO/ReCOG planning consensus are summarised on " + REIRR_LUNG + ".</p>")
    pelvis = HTML("after:Pelvic_Reirradiation", "<p>The <b>2021 international Delphi consensus on pelvic SABR re-irradiation</b>, with cumulative EQD2 limits for the bladder, bowel and sacral plexus, and systematic reviews of rectal re-irradiation are summarised on " + REIRR_PELVIS + ".</p>")
    abd = HTML("after:Abdominal_Reirradiation", "<p>Guideline statements on abdominal re-irradiation (ASTRO 2026 gastric guideline, RCR 2024) are on " + REIRR_ABD + "; haemostatic re-irradiation for gastric bleeding is on " + HEMO + ".</p>")
    write("Reirradiation",
          "Reirradiation: ESTRO-EORTC 2022 consensus (definitions, reporting, decision statements; accepted manuscript); RCR 2024 principles; Beddok 2026 reporting review; GETTEC-GORTEC salvage surgery trial; SOAR-HN (ASTRO 2026 congress report); nivolumab re-irradiation phase II; ReCOG/ESTRO/ASTRO 2026 head and neck consensus (full statements, agreement levels, cumulative dose limits)",
          D, [top, hn, HN_CONSENSUS, report, RCR, ESTRO_EORTC, abd, lung, pelvis])


def reirr_abdomen():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>NeoRO found no randomised trial or meta-analysis of abdominal re-irradiation.</li>
<li>The <b>ASTRO 2026 gastric cancer guideline</b> says re-irradiation may be considered in the palliative setting for selected patients (read in news summaries only). In a small pilot cited in a 2024 review, 6 patients re-irradiated for gastric bleeding (15 Gy in 5 fractions) all responded; see """ + HEMO + """.</li>
<li>The <b>RCR 2024 principles</b> advise against SABR re-irradiation, outside trials, where tumour infiltrates the lumen of the gastrointestinal tract.</li>
<li>General definitions, reporting items and dose-summation advice (ESTRO-EORTC 2022) are on """ + REIRR + """.</li>
</ul>""")
    g = G("top", "Guidance relevant to abdominal re-irradiation", [
        ("ASTRO 2026 gastric cancer guideline", "Re-irradiation may be considered in the palliative setting for selected patients (strength not read; news summaries only).", ""),
        ("RCR 2024 principles of re-irradiation", "Outside trials, no SABR re-irradiation when tumour infiltrates the lumen of a hollow viscus such as the gastrointestinal tract; record cumulative doses as EQD2 or BED with the alpha/beta stated; cumulative organ-at-risk dose usually takes priority over PTV coverage.", ""),
    ], "From: Anker CJ, Arshad J, Cellini F, et al. Radiation therapy for gastric cancer: an ASTRO clinical practice guideline. Pract Radiat Oncol 2026;16(2):119-141 (" + doi("10.1016/j.prro.2025.10.010") + "; read in the "
       + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer", "ASTRO news release") + " and an "
       + a("https://ascopost.com/articles/2025/11-november/astro-publishes-first-clinical-guideline-on-radiation-therapy-for-gastric-cancer/", "ASCO Post summary")
       + "). The Royal College of Radiologists. Principles of reirradiation. April 2024 (" + a("https://rcr.ac.uk/media/yd0hya2t/rcr-principles-of-reirradiation-2024.pdf", "full text") + "). Summarised in NeoRO's words.")
    write("Reirradiation/Abdomen",
          "Abdominal reirradiation: ASTRO 2026 gastric guideline (palliative re-irradiation, news summary) and RCR 2024 principles; pointer to haemostatic gastric re-irradiation",
          D, [top, g])


def reirr_lung():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>NeoRO found no randomised trial of lung re-irradiation and no meta-analysis of survival. The American Radium Society 2025 systematic review (52 studies, 3 prospective) did not pool results; across studies of definitive re-irradiation grade 5 pulmonary toxicity was 0-3.6% and fatal great-vessel haemorrhage 0-12%.</li>
<li>The <b>ESTRO 2026 clinical practice guideline</b> (42 recommendations) supports curative-intent re-irradiation for selected patients: ECOG 0-1, life expectancy 6 months or more, 6 months or more since thoracic RT, no widespread metastases; SBRT with BED10 100 Gy or more for peripheral lesions up to 5 cm; EQD2 dose accumulation.</li>
<li>It also states that <b>palliative re-irradiation is generally safe for symptom control</b> even when high-dose re-irradiation is not feasible, but gives no palliative schedules.</li>
<li><b>Cumulative dose limits:</b> the American Radium Society 2025 criteria give composite EQD2 limits (for example oesophagus Dmax under 100 Gy, aorta and great vessels under 120 Gy, spinal cord under 57 Gy) and appropriateness ratings by recurrence pattern; a 2026 pooled dose-toxicity analysis (Rulach; 21 studies, 505 patients) proposes a cumulative oesophageal Dmax under 95 Gy3 EQD2 without concurrent chemotherapy, with a much lower threshold when chemotherapy is given.</li>
<li>A 2026 ESTRO/ReCOG consensus sets out how to plan and deliver lung re-irradiation (abstract only). All are under External Beam Reirradiation; definitions are on """ + REIRR + """.</li>
</ul>""")
    sbrt = HTML("after:SBRT_Reirradiation", "<p><b>ESTRO 2026 guideline, SBRT re-irradiation:</b> for peripheral lesions of 5 cm or less, SBRT with BED10 100 Gy or more; central tumours need individual evaluation (Rec 22; moderate quality, conditional, 91.7% agreement). See the guideline box under External Beam Reirradiation.</p>")
    pooled = S("after:External_Beam_Reirradiation", "Pooled dose-toxicity analysis", [RULACH],
               intro="Not randomised evidence: a systematic review with pooled modelling of retrospective series.")
    write("Reirradiation/Lung",
          "Lung reirradiation: ESTRO 2026 clinical practice guideline on high-dose thoracic re-irradiation for NSCLC (full citation); American Radium Society 2025 appropriate use criteria; Rulach 2026 pooled oesophageal dose-toxicity analysis; ESTRO/ReCOG 2026 planning and delivery consensus (abstract)",
          D, [top, pooled, LUNG_PLAN, ARS_LUNG, ESTRO_LUNG, sbrt])


def reirr_pelvis():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>The <b>2021 international Delphi consensus</b> on pelvic SABR re-irradiation suggests 30-37.5 Gy in 5-6 fractions or 21-27 Gy in 3 fractions, gives priority to organ-at-risk constraints over coverage, and reached consensus on a cumulative EQD2 maximum of 110 Gy to 0.5 cc of bladder (after 12 months or more) and an optimal 67 Gy to 0.1 cc of the cauda equina and sacral plexus; other bowel limits did not reach consensus.</li>
<li><b>Rectal cancer:</b> systematic reviews of non-randomised series report symptom relief in 82-100% of palliative patients after re-irradiation, and with modern techniques median local control of 71.6% at 2 years; a 2026 ReCOG survey found 21 ongoing trials with very different methods. See also """ + RECTUM_SALV + """.</li>
<li><b>Cervical cancer:</b> ESGO/ESTRO/ESP 2023 says re-irradiation with image-guided adaptive brachytherapy could be considered for selected central recurrences, only in specialised centres [IV, C].</li>
<li>No pelvis-specific ESTRO-EORTC consensus was found; general definitions and dose-summation advice are on """ + REIRR + """.</li>
</ul>""")
    rectal = S("after:Rectal_cancer", "Systematic reviews and trial survey", [RECTAL_SR14, MANTELLO, RECOG_GI])
    write("Reirradiation/Pelvis",
          "Pelvic reirradiation: Slevin 2021 international Delphi consensus (pelvic SABR, cumulative EQD2 limits); rectal re-irradiation systematic reviews (2014, Mantello 2023); ReCOG 2026 lower GI trial survey; ESGO/ESTRO/ESP 2023 central cervical recurrence",
          D, [top, SLEVIN, rectal, ESGO_REIRR])


def hemostatic():
    intro = ("<p>This page collects the evidence on radiotherapy to stop or reduce bleeding from tumours (haemostatic RT) in the stomach, bladder, pelvis and rectum. "
             "The wikibook has no page on this topic; NeoRO wrote this one in December 2026. Haemoptysis is covered under " + LUNG_TUMOR + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No randomised trial of haemostatic RT dose or fractionation was found</b> for gastric, bladder, gynaecological or rectal bleeding; a 2024 review of gastric haemostatic RT says the same. The Norwegian PallSoft trial (8 Gy x1 vs 25 Gy in 5 for pelvic tumours) includes bleeding as a stratum.</li>
<li><b>Gastric bleeding:</b> two meta-analyses of observational studies report pooled bleeding responses of 74% and 77%; Viani 2020 found lower response below BED10 30 Gy. In the prospective JROSG 17-3 study, BED was not associated with response, and a single 8 Gy was suggested for patients with a poor prognosis.</li>
<li><b>Bladder, gynaecological and rectal bleeding:</b> pooled responses of about 74% for haematuria, 81-85% for rectal bleeding, and 45-100% for vaginal bleeding across non-randomised series.</li>
<li><b>Guidelines:</b> ASTRO 2026 recommends palliative RT for bleeding gastric cancer, and recommends bladder-directed RT for bleeding or pain from bladder cancer (both press-release wording; quality-of-evidence labels not read); ESGO/ESTRO/ESP 2023 lists packing, embolisation or RT for vaginal bleeding without preferring one. UK RCR guidance is forthcoming. See also """ + GUIDE + """.</li>
</ul>""")
    parts = [intro, top,
             '<h2 id="hemo-guidelines">Guidelines</h2>',
             ASTRO_GASTRIC,
             esgo_bleed("after:hemo-guidelines"),
             HTML("after:hemo-guidelines", "<p><b>Forthcoming UK guidance:</b> the Royal College of Radiologists put a palliative radiotherapy guidance document, which covers haemostatic RT, out for consultation in 2026. The draft says it must not be cited or implemented, so NeoRO does not summarise it; it will be added once published.</p>"),
             '<h2 id="hemo-gastric">Gastric bleeding</h2>',
             S("after:hemo-gastric", "Meta-analyses", [TEY17, VIANI]),
             S("after:hemo-gastric", "Prospective studies", [TEY19, JROSG], intro="Neither study was randomised."),
             S("after:hemo-gastric", "Review", [TANAKA]),
             '<h2 id="hemo-bladder">Bladder (haematuria)</h2>',
             S("after:hemo-bladder", "Meta-analysis", [TEY21]),
             HTML("after:hemo-bladder", "<p><b>MRC BA09</b> (35 Gy in 10 vs 21 Gy in 3 fractions, 500 patients): of 167 patients with significant haematuria at baseline, haematuria resolved in 88% of surviving patients at 3 months, with a median time to deterioration of 9 months, and no significant difference between arms. Full entry on "
                  + PELVIC + ". The ASTRO 2026 bladder guideline (also on that page) recommends bladder-directed RT for local control and/or palliation of bleeding or pain in locally symptomatic or high-burden metastatic disease (press-release wording).</p>"),
             '<h2 id="hemo-gyn">Gynaecological bleeding</h2>',
             HTML("after:hemo-gyn", "<p>In the small randomised <b>PGIMER</b> trial (congress abstract only), vaginal bleeding responded in 96% with either 30 Gy in 10 fractions or monthly single 8 Gy fractions. In a prospective <b>QUADSHOT</b> cohort from Ethiopia (44.4 Gy in 12 fractions), complete bleeding response was 86% at 2 months. Systematic reviews report bleeding responses of 45-100% (Anghel 2024, 31 studies) and variable relief with no evidence that many small fractions do better (van Lonkhuijzen 2011). A 2023 systematic review of bleeding across tumour types found brachytherapy effective, particularly for gynaecological tumours (below). Full entries on "
                  + PELVIC + ".</p>"),
             '<h2 id="hemo-rectal">Rectal bleeding</h2>',
             S("after:hemo-rectal", "Systematic reviews", [CAMERON14, BISSON]),
             '<h2 id="hemo-all">Across tumour sites</h2>',
             S("after:hemo-all", "Reviews", [SR_BLEED, VERSCHUREN]),
             '<h2 id="hemo-ongoing">Ongoing trials</h2>',
             S("after:hemo-ongoing", "", [PALLSOFT], intro="Stratified by target symptom, pain or bleeding."),
             ]
    write_page("Palliation/Hemostatic_radiotherapy", "Radiation Oncology/Palliation/Hemostatic radiotherapy",
               "New NeoRO page, hemostatic radiotherapy: meta-analyses Tey 2017 and Viani 2020 (gastric), Tey 2021 (bladder), Cameron 2014 and Bisson 2025 (rectal); Tey 2019 phase II; JROSG 17-3 and secondary analyses; reviews Tanaka 2024, Verschuren 2024 and a 2023 systematic review; PallSoft (ongoing); ASTRO 2026 gastric (press release; full citation) and ESGO/ESTRO/ESP 2023 guidelines; ASTRO 2026 bladder strengths corrected to press-release wording",
               D, parts)


def visceral():
    intro = ("<p>This page covers radiotherapy for pain from abdominal organs: painful liver metastases and pain from pancreatic cancer involving the coeliac plexus. "
             "The wikibook has no page on this topic; NeoRO wrote this one in December 2026. Bone pain is covered under " + wiki("Palliation/Bone_metastases", "Bone metastases") + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Liver:</b> CCTG HE.1 (phase III) is the one randomised trial: a single 8 Gy to the liver improved pain at 1 month more often than supportive care alone (67% vs 22% of assessable patients), with less opioid use. The full entry is on """ + LIVERMETS + """.</li>
<li><b>Coeliac plexus:</b> in a single-arm international phase II study (not randomised; Lancet Oncol 2024), a single 25 Gy to the coeliac plexus gave a partial or better pain response at 3 weeks in 53%; grade 3-4 abdominal pain (any attribution) occurred in 28%, and two grade 5 events (a gastrointestinal bleed and progressive cancer) were judged possibly related. A 2026 quality-of-life analysis found FACT-Hep scores 22% better at 6 weeks in the patients assessed. A randomised comparison with coeliac block or neurolysis is still needed.</li>
<li><b>Pancreatic SBRT:</b> systematic reviews of non-randomised studies report overall pain responses of 78-85% after SBRT to the pancreas, with higher response at intermediate doses. The randomised MASPAC trial has not reported. See also """ + PANC_UNRES + """.</li>
</ul>""")
    he1_short = HTML("after:visc-liver", "<p><b>CCTG HE.1</b> (Canada; Dawson LA et al., Lancet Oncol 2024;25:1337-1346, " + doi("10.1016/S1470-2045(24)00438-8") + ", " + pm(39245060) + "): randomised phase III, 66 patients with painful hepatocellular carcinoma or liver metastases. A single 8 Gy to the liver with supportive care vs supportive care alone. Pain improvement of 2 or more points at 1 month in 67% (16/24) vs 22% (4/18) of patients with both assessments, p=0.0042; median opioid use fell by 6.25 mg vs rose by 34.00 mg oral morphine equivalent per day. Grade 3-4 events 18% vs 12%; no treatment-related deaths. Read in the "
                     + a("https://research.ucc.ie/en/publications/palliative-radiotherapy-versus-best-supportive-care-in-patients-w/", "abstract") + " and an "
                     + a("https://ascopost.com/articles/2024/09-september/addition-of-palliative-radiotherapy-to-best-supportive-care-in-painful-hepatic-cancer/", "ASCO Post report")
                     + ". The full entry, with design and toxicity, is on " + LIVERMETS + ".</p>")
    parts = [intro, top,
             '<h2 id="visc-liver">Painful liver metastases</h2>',
             he1_short,
             astro_liver("after:visc-liver"),
             '<h2 id="visc-pancreas">Pancreatic cancer and coeliac plexus pain</h2>',
             S("after:visc-pancreas", "Coeliac plexus radiosurgery (single-arm phase II, not randomised)", [CELIAC]),
             S("after:visc-pancreas", "Systematic reviews: SBRT to the pancreas for pain", [BUWENGE22, BUWENGE18],
               intro="A 2025 meta-analysis of coeliac plexus RT for pancreatic pain (Ann Med Surg, " + doi("10.1097/ms9.0000000000004120") + ") could not be read."),
             S("after:visc-pancreas", "Ongoing randomised trials", [MASPAC]),
             "<p>More on RT for unresectable pancreatic cancer: " + PANC_UNRES + ".</p>",
             ]
    write_page("Palliation/Visceral_pain", "Radiation Oncology/Palliation/Visceral pain",
               "New NeoRO page, visceral pain: CCTG HE.1 (painful liver metastases, summary); coeliac plexus radiosurgery single-arm phase II (Lancet Oncol 2024; full citation, toxicity) and its 2026 quality-of-life analysis (eClinicalMedicine); systematic reviews Buwenge 2018 and 2022; MASPAC (protocol); ASTRO 2022 primary liver cancer guideline (palliation)",
               D, parts)


def main():
    pelvic()
    liver_mets()
    reirradiation()
    reirr_abdomen()
    reirr_lung()
    reirr_pelvis()
    hemostatic()
    visceral()


if __name__ == "__main__":
    main()
