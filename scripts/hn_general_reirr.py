"""Local treatment of recurrent head and neck cancer (salvage surgery, re-irradiation, SBRT, oligometastases) and gaps of the Palliation page"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

P = "Head_&_Neck/Recurrent"
PAL = "Head_&_Neck/Palliation"
SMALL = "Small single-centre trial"
OBS = "Observational studies only"
PITT = "https://am25.astro.org/sessions/ss-37-21592/high-bleeding-rates-in-a-randomized-phase-2-trial-of-sbrt-with-concurrent-and-adjuvant-cetuxi-106668"
SOAR = "https://www.mdanderson.org/cancerwise/2026/09/astro-2026--top-4-abstracts-advancing-radiation-therapies.html"
R0421 = "https://ctv.veeva.com/study/combination-chemotherapy-with-or-without-radiation-therapy-in-treating-patients-with-recurrent-head"
CARE = "https://ctv.veeva.com/study/carbon-ion-re-radiotherapy-in-patients-with-recurrent-or-progressive-locally-advanced-head-and-neck"
META_RT = "https://ctv.veeva.com/study/study-on-the-efficacy-of-treatment-by-radiotherapy-and-pembrolizumab-in-newly-diagnosed-metastatic-h"


def L(text, *pmids):
    """One line of a grouped entry with its citation(s)."""
    return (text, [CIT(p) for p in pmids])


# ---------------------------------------------------------------- salvage surgery
SALVAGE = [
    E("GORTEC (France; Tao 2018)", "two ways of giving postoperative re-irradiation after salvage surgery: 60 Gy over 11 weeks + 5-FU/hydroxyurea vs "
      "60 Gy over 5 weeks (1.2 Gy twice daily) + cetuximab", [
          "Randomised, n=53 (26 vs 27); recurrence or second primary in a previously irradiated area. Primary endpoint: treatment interruption of more "
          "than 15 days for acute toxicity",
          CIT("29784451"),
          "Interruption of more than 15 days: 1 patient vs none. All patients received at least 60 Gy",
          "Median OS 37.4 vs 21.9 months (p=0.12); DFS and toxicity did not differ",
          "Conclusion: the 5-week twice-daily schedule with cetuximab was tolerable, with no significant difference in treatment delays"],
      read=[ABSTRACT("29784451")], tags=[RP2, ABS]),
    E("RMAC (Tata Memorial, India; CTRI/2016/04/006872)", "adjuvant oral metronomic chemotherapy vs observation after salvage surgery, patients not "
      "eligible for re-irradiation", [
          "Randomised integrated phase II/III; phase II part reported (105 patients required). Methotrexate 15 mg/m2 weekly + celecoxib 200 mg twice daily "
          "for 6 months. Primary endpoint of the phase II part: DFS. Median follow-up 30.2 months",
          CIT("35367787"),
          "2-year DFS 37.6% (95% CI 24.1-51) vs 54.2% (39.8-66.5): HR 1.45 (0.87-2.47), p=0.15",
          "2-year OS 48% (34.1-62) vs 65.5% (50.9-76.7): HR for death 1.7 (0.94-3.08), p=0.08",
          "Conclusion: 6 months of metronomic chemotherapy did not improve outcome (the point estimates favour observation)"],
      read=[ABSTRACT("35367787")], tags=[RP2, ABS]),
    E("Meta-analysis (Bulbul 2022)", "salvage surgery vs non-surgical management of recurrent HNSCC", [
        "15 studies (search to March 2020); 6 reported a hazard ratio", CIT("34729845"),
        "OS: pooled HR 0.25 (95% CI 0.16-0.38), p&lt;0.0001. Range of 5-year OS 26-67% with surgery vs 0-32% without",
        "Conclusion: selection for salvage surgery was associated with a quarter of the mortality of non-surgical management, with confounding by subsite and "
        "treatment intent"],
      read=[ABSTRACT("34729845")], tags=[META, OBS, ABS]),
    E("Meta-analysis (Grajewski 2026)", "postoperative vs definitive IMRT re-irradiation for recurrent HNSCC", [
        "10 studies, 958 patients (455 postoperative, 503 definitive), two of them prospective; median follow-up 24.9 months", CIT("41281631"),
        "1-year OS 68% vs 55%: risk ratio 0.84 (95% CI 0.76-0.93); 1-year locoregional control 65% vs 58%: risk ratio 0.89 (0.798-0.997). Other endpoints not "
        "significant; toxicity too poorly reported to compare",
        "Conclusion: postoperative IMRT is preferred by the authors for patients who can have surgery; the certainty of the evidence is low"],
      read=[FULL("41281631")], tags=[META, OBS]),
    E("Other salvage surgery meta-analyses and reviews", "outcome, prognostic factors, function", [
        L("Elbers 2019, advanced-stage recurrence after (chemo)radiotherapy (16 studies, 729 patients): pooled 5-year OS 37% (95% CI 30-45%), positive margins "
          "32%, fistula 33%, treatment-related mortality 1%", "30673847"),
        L("Lee 2024, recurrent oral cavity cancer (14 studies, 2069 patients): 5-year OS 43.0%; late vs early relapse 63.8% vs 30.0% (p=0.004)", "39243149"),
        L("Lupato 2022 (25 studies): worse OS with age over 60, advanced initial stage, early recurrence, regional recurrence, positive margins, extracapsular "
          "extension and perineural invasion", "34843929"),
        L("Goel 2025, salvage transoral robotic surgery (15 studies, 515 patients): 2-year OS 73.8%, DFS 56.1%, positive margins 19.4%, complications 32.3%",
          "39737644"),
        L("Williamson 2023, function (34 studies): long-term feeding tube 18%, tracheostomy 7%; feeding tube 41% after open oral or oropharyngeal surgery, 25% after "
          "transoral robotic surgery and 11% after total laryngectomy", "37329358"),
        L("Cooke 2024, hypopharynx (systematic review, 15 studies, 442 patients): 5-year OS 15.5-57.1%, carotid rupture 2.9-13.3%", "38716810"),
        "For elective neck dissection at salvage laryngectomy see also " + wiki("Head_&_Neck/Larynx", "Larynx")],
      read=[ABSTRACT("30673847"), ABSTRACT("39243149"), ABSTRACT("34843929"), ABSTRACT("39737644"), ABSTRACT("37329358"), ABSTRACT("38716810")],
      tags=[META, OBS, ABS]),
    E("Tata Memorial (Patil 2020)", "patients who accepted vs refused salvage surgery, post hoc analysis of a phase III trial", [
        "113 patients with residual or recurrent disease judged fit for salvage surgery (91 willing, of whom 78 were operated; 22 unwilling); median follow-up "
        "28.7 months", CIT("32014275"),
        "Median survival 22.0 vs 9.7 months: HR 0.262 (95% CI 0.147-0.469)",
        "Conclusion: the authors regard salvage surgery as the standard for eligible patients; the comparison was not randomised"],
      read=[ABSTRACT("32014275")], tags=["Not randomised", ABS]),
    E("PD-1 blockade around salvage surgery", "single-arm phase II trials in previously irradiated recurrence", [
        L("An 2026 (n=34; 26 operated): tislelizumab + nab-paclitaxel + cisplatin x2, surgery, adjuvant tislelizumab: major pathological response 19.2%, 2-year "
          "event-free survival 39.6%, 2-year OS 54.8%", "41941265"),
        L("Dou 2023 (n=20, oral cavity): adjuvant toripalimab with or without S-1: 1-year PFS 58.2% and OS 93.8% in patients with CPS 1 or more", "37096116")],
      read=[ABSTRACT("41941265"), ABSTRACT("37096116")], tags=[SA2, ABS]),
]

# ---------------------------------------------------------------- re-irradiation
RERT = [
    E("GORTEC 98-03 (Tortochaux 2011)", "re-irradiation + 5-FU/hydroxyurea vs methotrexate, recurrent or second primary HNSCC in a previously irradiated area, "
      "palliative intent", [
          "Randomised phase III, closed for very slow accrual after 57 patients. Primary endpoint: OS. All patients had died, with follow-up of up to 5 years",
          CIT("21741720"),
          "1-year OS 23% vs 22% (not significant); 4 complete responses vs none",
          "Clinical late toxicity of grade 3 or worse: 11 vs 5 patients",
          "Conclusion: no firm conclusion possible, but no suggestion that re-irradiation with chemotherapy improved OS over methotrexate"],
      read=[ABSTRACT("21741720")], tags=[EARLY, ABS]),
    E("RTOG 0421 (NCT00113399)", "twice-daily re-irradiation + cisplatin/paclitaxel vs cisplatin-based chemotherapy alone, unresectable recurrence", [
        "Randomised phase III, primary endpoint OS; planned accrual 240. Terminated with 15 patients enrolled; no results were found",
        "The two trials that asked whether re-irradiation adds to systemic therapy (GORTEC 98-03 and RTOG 0421) therefore enrolled 72 patients together"],
      read=[("trial record", R0421)], tags=[EARLY, "No results"]),
    E("Kaunas, Lithuania (Rud&#382;ianskas 2014)", "high-dose-rate brachytherapy 30 Gy in 12 fractions vs 3D conformal RT 50 Gy in 25 fractions, recurrent head and neck "
      "cancer", [
          "Randomised 1:1, single centre, n=64", CIT("25172603"),
          "2-year OS 67% vs 32% (p=0.002); 2-year local control 63% vs 25% (p&lt;0.001)",
          "Severe late toxicity 3.1% vs 35.5% (p=0.001); no grade 5 toxicity",
          "Conclusion: brachytherapy was more effective and safer than 3D conformal RT (IMRT was not tested)"],
      read=[ABSTRACT("25172603")], tags=[SMALL, ABS]),
    E("MIRI Collaborative (USA; Ward 2018)", "IMRT re-irradiation: outcome and prognostic classes (RPA)", [
        "7 institutions, 412 patients with squamous carcinoma in a field that had received 40 Gy or more; median re-irradiation dose 60 Gy, median interval 2.4 years, "
        "chemotherapy in 76%. Median follow-up 22.9 months in survivors",
        CIT("28865925"),
        ("2-year OS 40.0% overall, and by class", [
            "Class I: more than 2 years from the first course, resected: 61.9%",
            "Class II: more than 2 years and unresected, or 2 years or less without feeding tube or tracheostomy dependence: 40.0%",
            "Class III: 2 years or less with feeding tube or tracheostomy dependence: 16.8% (median survival 8.0 months)"]),
        "Acute grade 3 or worse 19%, grade 5 1.2%; 2-year cumulative incidence of late grade 3 or worse 14.2%; crude carotid blowout 1.2%",
        "Validation: in the Korean KROG 1707 study (7 institutions, 118 patients, 2-year OS 43.1%) class I had better OS than classes II and III. In a Turkish SBRT series "
        "of 191 patients the classes were not prognostic (Yilmaz 2025, listed under toxicity)",
        CIT("32632081"),
        "Conclusion: the three classes can guide selection; class III patients are not ideal candidates for protracted chemoradiation, resected or not"],
      read=[FULL("28865925"), FULL("32632081")], tags=[RETRO, "Multi-institution"]),
    E("MIRI Collaborative (Caudell 2018)", "dose, elective neck volume and fractionation in IMRT re-irradiation", [
        "8 institutions, 505 patients; no elective neck treatment in 56.4%, hyperfractionation in 20.2%", CIT("29413274"),
        "Definitive (n=244): 2-year OS 49.3% with 66 Gy or more, 34.2% with 60-65.9 Gy, 30.4% with less than 60 Gy (p=0.009). Postoperative without gross disease (n=168): "
        "no relation between dose and outcome",
        "Elective nodal RT did not lower locoregional failure or improve OS and was associated with more acute toxicity after surgery. Hyperfractionation gave no "
        "benefit",
        "Acute grade 3 or worse 22.1%, late 16.7%",
        "Conclusion: 66 Gy or more may improve outcome in fit patients treated definitively; 50-66 Gy appears adequate after removal of gross disease"],
      read=[FULL("29413274")], tags=[RETRO, "Multi-institution"]),
    E("Meta-analysis (Lee 2020)", "IMRT re-irradiation, nasopharynx-only studies excluded", [
        "17 studies, 1635 patients (14 retrospective)", CIT("32437021"),
        "2-year local control 52% (95% CI 46-57%), 2-year OS 46% (41-50%). Local control higher where 42% or more had salvage surgery (58.5% vs 45.9%, p=0.011)",
        "Late grade 3 or worse 26% (20-32%); grade 5 3.1% (2-5%)",
        "Conclusion: effective compared with results before IMRT"],
      read=[ABSTRACT("32437021")], tags=[META, OBS, ABS]),
    E("Re-irradiation vs no re-irradiation, and dose", "cohorts and a review of randomised trials", [
        L("Tata Memorial prospective cohort (Ghosh Laskar 2025, n=250, median follow-up 52 months): after propensity matching 3-year OS 48.8% with re-irradiation vs "
          "31.3% without (p=0.04), with more toxicity", "39955966"),
        L("Chen 2024 (n=65, inoperable, not randomised): 2-year OS 32% with re-irradiation vs 11% with systemic therapy alone; late grade 3 or worse toxicity 48% vs "
          "12%, with 3 treatment-related deaths after re-irradiation", "38636710"),
        L("Germany, 16 university hospitals (Roesch 2023, n=253, definitive): median OS 13.2 months, 2-year OS 29%; median OS 17.8 months above 50 Gy EQD2 vs 11.7 "
          "months at lower doses (p&lt;0.01)", "36273736"),
        L("Systematic review of randomised re-irradiation trials in all sites (Nieder 2023): 7 further trials published 2015-2023, median 60 patients; in "
          "the head and neck they change decisions mainly for nasopharynx (see " + wiki("Head_&_Neck/Nasopharynx", "Nasopharynx") + ")", "37500926")],
      read=[ABSTRACT("39955966"), ABSTRACT("38636710"), ABSTRACT("36273736"), FULL("37500926")], tags=["Not randomised"]),
    E("Nivolumab with IMRT re-irradiation (CA209-9KY; NCT03521570)", "60-66 Gy in 30-33 fractions with nivolumab before, during and after, recurrent or second primary HNSCC, "
      "RPA class I-II", [
          "Multicentre single-arm phase II, 51 evaluable patients (salvage surgery in 75%), 2018-2021. Nivolumab for 52 weeks in total. Primary endpoint: PFS. Median "
          "follow-up 24.5 months", CIT("38780927"),
          "1-year PFS 61.7% (95% CI 49.2-77.4%), above the historical 43.8% (p=0.002)",
          "Treatment-related grade 3 or worse: lymphopenia 12%, colitis 4%; quality of life stable",
          "Conclusion: promising against historical controls; further evaluation deserved",
          L("REPORT (Norway, Eide 2026; phase I/II, n=20, inoperable, poor prognosis): 60 Gy in 40 fractions twice daily + nivolumab: response 40%, 12-month PFS 15%, median "
            "OS 11 months, no dose-limiting toxicity", "41916446")],
      read=[ABSTRACT("38780927"), ABSTRACT("41916446")], tags=[SA2, ABS]),
    E("Protons and carbon ions", "prospective trial, multicentre series, systematic review", [
        L("Multicentre phase II of proton re-irradiation (Dee 2026; NCT03217188; n=85, median follow-up 38 months): 60-70 Gy fractionated (n=57), 12-month "
          "locoregional recurrence-free rate 71% (90% CI 59-81%); QUAD shot 14.8 Gy per cycle up to 4 cycles (n=28), 6-month rate 76% (58-89%). 5-year OS 29%. Late toxicity "
          "from re-irradiation: grade 3 20%, grade 4 11%, grade 5 4%", "42963935"),
        L("Systematic review (Gamez 2021; 26 retrospective studies, 1118 patients): 2-year local control 50-86% with protons and 41-92% with carbon ions; 2-year OS 33-80% "
          "and 50-86%; late grade 3 or worse 0-37%; grade 5 1.4%", "34285942"),
        L("New York (Lee 2023; n=242, protons): 1-year local control 71.8% and OS 66.6% after fractionated treatment; 1-year OS 28.5% after QUAD shot", "36689229"),
        L("Two US proton centres (Romesser 2016; n=92): 12-month locoregional failure 25.1%, OS 65.2%; 2 fatal bleeds", "27084656"),
        L("Heidelberg (Held 2019; carbon ions, n=229, 54.1% adenoid cystic): median 51 Gy (RBE) in 3 Gy fractions, median local PFS 24.2 months, OS 26.1 months; late "
          "grade 3 or worse 14.5%", "31349059"),
        L("Japan (Takahashi 2022; carbon ions after photons, n=56): 2-year local control 66.5%, OS 67.9%; late grade 3 or worse 25.0%", "35393701"),
        L("CARE (Heidelberg; NCT04185974), carbon ions 51-60 Gy (RBE) in 3 Gy fractions vs IMRT 54-60 Gy: randomised phase II, up to 72 patients, primary endpoint "
          "grade 3 or worse toxicity within 6 months. Protocol only; listed as enrolling, no results found", "32758267")],
      read=[ABSTRACT("42963935"), FULL("34285942"), FULL("36689229"), FULL("27084656"), ABSTRACT("31349059"), FULL("35393701"), FULL("32758267"), ("CARE trial record", CARE)],
      tags=["Prospective and retrospective series"]),
    E("Brachytherapy, hyperthermia, boron neutron capture and electrochemotherapy", "reviews and small prospective studies", [
        L("Brachytherapy, systematic review (Rodin 2018, 30 studies): with surgery, locoregional control and OS appeared better than published rates for external-beam "
          "re-irradiation; no pooled estimate", "30479623"),
        L("Hyperthermia, randomised trial in superficial tumours of several sites (Jones 2005, 109 randomised): complete response 66.1% with vs 42.3% without hyperthermia (OR 2.7, "
          "95% CI 1.2-5.8); in previously irradiated patients 68.2% vs 23.5%. No OS benefit", "15860867"),
        L("Hyperthermia + chemo-re-irradiation, single-arm phase II (Yang 2025, n=35): 50 Gy in 22 fractions: response 82.9%, 2-year OS 57.1%, osteonecrosis in 12 patients",
          "39920700"),
        L("Boron neutron capture therapy, meta-analysis (Sun 2026; 7 studies, 361 patients): response 70% (95% CI 65-75%), 2-year OS 45% (39-50%), carotid haemorrhage 4.8%",
          "41455578"),
        L("Electrochemotherapy for mucosal cancer, systematic review (Strojan 2021; 164 patients, 78% palliative): objective response 73.1% with palliative intent; no randomised trial",
          "33809141")],
      read=[ABSTRACT("30479623"), ABSTRACT("15860867"), ABSTRACT("39920700"), ABSTRACT("41455578"), ABSTRACT("33809141")], tags=["Mixed evidence", ABS]),
]

TOX = [
    E("Carotid blowout: pooled analysis (McDonald 2012)", "27 studies of re-irradiation", [
        "1554 patients, 41 carotid blowouts: 2.6%, of which 76% fatal", CIT("21549520"),
        "1.3% with continuous daily 1.8-2 Gy or twice-daily 1.2 Gy, vs 4.5% with 1.5 Gy twice daily in alternating weeks or delayed accelerated hyperfractionation "
        "(p=0.002). No significant difference by chemotherapy or by salvage surgery",
        "Conclusion: infrequent but usually fatal; to be part of informed consent"],
      read=[ABSTRACT("21549520")], tags=["Pooled analysis", OBS, ABS]),
    E("Carotid blowout after SBRT", "HyTEC review and series", [
        L("HyTEC (Grimm 2021; 6 articles pooled for modelling): bleeding probably less likely with treatment on non-consecutive days, less circumferential tumour around the vessel and "
          "no surgery before or after SBRT; the authors call the data too limited for firm limits", "33583641"),
        L("Japan, 7 CyberKnife centres (Yamazaki 2013, n=381): 8.4% carotid blowout, median 5 months after re-irradiation", "23751378"),
        L("Japan, matched analysis in pharyngeal cancer (Yamazaki 2015): carotid blowout only with more than 180 degrees of carotid invasion (12 of 50 vs 0 of 22, p=0.03); ulceration and "
          "lymph node irradiation were further risk factors", "25827266"),
        L("Pittsburgh (Gebhardt 2018, n=75, 5 fractions on non-consecutive days): bleeding 5.3%, fatal blowout 2.7%; none below a carotid D0.1cc of 47.6 Gy (SBRT course)",
          "29398127"),
        L("Turkey (Yilmaz 2025, n=191): carotid blowout 13.6%, associated with age and 180 degrees or more of encasement; 2-year OS 39%", "40578450")],
      read=[ABSTRACT("33583641"), ABSTRACT("23751378"), ABSTRACT("25827266"), FULL("29398127"), ABSTRACT("40578450")], tags=[RETRO]),
    E("Organ-at-risk tolerance and bone", "systematic reviews, meta-analysis and dose-response data", [
        L("Osteoradionecrosis, meta-analysis (Fritz 2027; 62 studies, 3278 patients): pooled incidence 3.6% (95% CI 2.8-4.6%), 4.0% (3.0-5.3%) in patients evaluable for late events; higher "
          "with adjuvant re-irradiation; dose, modality and interval not predictive", "42999878"),
        L("Dose limits, review (Dionisi 2019; 39 studies, 3766 patients): grade 3 or worse toxicity 32% acute and 29.3% late; carotid blowout 4.1%; discusses cumulative limits for "
          "carotids, temporal lobes and mandible", "31536844"),
        L("Stockholm (Embring 2021, n=54): cumulative maximum carotid dose predicted blowout, cut-off 119 Gy (AUC 0.92, 95% CI 0.83-1.00); near-maximum bone dose and "
          "osteoradionecrosis, cut-off 119 Gy (AUC 0.74, 0.52-0.95)", "34202135"),
        L("Prevention of carotid blowout, systematic review (Alterio 2020, 35 studies): risk factors and endovascular prophylaxis, low level of evidence", "32956946"),
        L("Treatment of blowout after RT, systematic review (Zhu 2024; 39 articles, 917 cases): 1-year OS 48.9%, median survival 11.3 months; rebleeding 35.6% after stents and 1.4% after "
          "bypass surgery", "39197500"),
        "Agreed cumulative dose limits are on " + wiki("Reirradiation", "Reirradiation")],
      read=[FULL("42999878"), ABSTRACT("31536844"), FULL("34202135"), ABSTRACT("32956946"), ABSTRACT("39197500")], tags=[META, OBS]),
]

# ---------------------------------------------------------------- SBRT
SBRT = [
    E("SOAR-HN (MD Anderson, USA; Phan, Spurr)", "SBRT vs conventionally fractionated re-irradiation, recurrent previously irradiated head and neck cancer", [
        "Randomised phase II. ASTRO 2026 Annual Meeting (presented 29 September 2026). Number of patients, abstract number and percentages were not in the report read",
        "At 2 years grade 3 or worse radiation toxicity was significantly more frequent with conventional re-irradiation; OS did not differ significantly. SBRT took about 2 weeks "
        "instead of several",
        "Conclusion: SBRT shortens treatment without apparent loss of disease control in selected patients; larger phase III trials are needed"],
      read=[("MD Anderson report", SOAR)], tags=[RP2, CONG]),
    E("Pittsburgh (USA; ASTRO 2025 abstract 316)", "SBRT + cetuximab vs SBRT + cetuximab + docetaxel, each concurrent and adjuvant, previously irradiated recurrent HNSCC", [
        "Randomised phase II, closed early for poor accrual: 38 patients (19 per arm). SBRT 44-50 Gy in 5 fractions every other day. Primary endpoint: 1-year locoregional PFS. Median "
        "follow-up 10 months. The abstract reports bleeding only",
        "Vera A, et al. High bleeding rates in a randomized phase 2 trial of SBRT with concurrent and adjuvant cetuximab +/- docetaxel in previously-irradiated HNSCC. ASTRO 2025 Annual "
        "Meeting, abstract 316",
        "Grade 4 or worse arterial bleeding in 7 patients (18%; 3 vs 4), fatal in 6; the group's earlier cetuximab trial had 2%. Median 6.1 months from SBRT; 5 were probably related to "
        "tumour progression",
        "Associated with tumour encasement of more than 180 degrees and with no normal tissue between air, tumour and artery; not with arm or carotid dose",
        "Conclusion: patient selection is critical, above all where a major artery is encased"],
      read=[("ASTRO 2025 abstract", PITT)], tags=[RP2, EARLY, CONG]),
    E("MIRI Collaborative (Vargo 2018)", "SBRT vs IMRT for unresectable recurrent or second primary squamous carcinoma", [
        "8 institutions, 414 patients (197 SBRT, 217 IMRT), not randomised. Median follow-up of survivors 24 and 28 months", CIT("28899556"),
        "Unadjusted 2-year OS 16.3% with SBRT vs 35.4% with IMRT. After weighting for baseline differences: OS HR 0.877 (95% CI 0.702-1.097, p=0.251), locoregional failure HR 1.154 "
        "(0.886-1.505, p=0.289)",
        ("RPA class II", [
            "Tumours of 25 cc or less (or rT0-2): 2-year OS 50.3% with IMRT, 38.5% with SBRT of 35 Gy or more (p=0.42), 14.4% with SBRT below 35 Gy",
            "Tumours over 25 cc (or rT3-4): 28.2% with IMRT vs 8.8% with SBRT of 35 Gy or more (p&lt;0.001)"]),
        "Acute grade 4 or worse 0.5% with SBRT vs 5.1% with IMRT (p&lt;0.01); late toxicity similar",
        "Conclusion: both appear relatively safe; outcome varies by class and is poor in class III whichever technique is used"],
      read=[FULL("28899556")], tags=[RETRO, "Multi-institution"]),
    E("Meta-analysis (Lee 2020)", "SBRT re-irradiation for recurrent or second primary head and neck cancer", [
        "10 studies, 575 patients (12% with salvage surgery); median 30 Gy in 5 fractions", CIT("32388412"),
        "2-year OS 30.0% (95% CI 24.5-36.1), 2-year local control 47.3%; response 61.7% (51.1-71.3), complete response 31.3% (23.3-40.5)",
        "Late grade 3 or worse 9.6% (5.0-17.6); grade 5 4.6% (2.4-8.6)",
        "Conclusion: feasible in patients not suitable for salvage surgery; dose escalation and systemic combinations should be studied"],
      read=[ABSTRACT("32388412")], tags=[META, OBS, ABS]),
    E("Dose-response review (AAPM working group/HyTEC; Vargo 2021)", "tumour control probability for SBRT re-irradiation", [
        "More than 300 cases in 8 publications", CIT("29477291"),
        "Better local control, and possibly better OS, with 35-45 Gy in 5 fractions than with less than 30 Gy",
        "Conclusion: doses equivalent to 40-50 Gy in 5 fractions are suggested for retreatment"],
      read=[ABSTRACT("29477291")], tags=["Modelling study", OBS, ABS]),
    E("Prospective single-arm SBRT re-irradiation trials", "all previously irradiated, mostly inoperable", [
        L("Pittsburgh (Vargo 2015, phase II, n=50): 40-44 Gy in 5 fractions + cetuximab: 1-year locoregional PFS 37%, OS 40%; late grade 3 toxicity 6%", "25680594"),
        L("France, 3 centres (Lartigau 2013, phase II, 60 included, 56 treated): 36 Gy in 6 fractions + cetuximab: response 58.4% at 3 months, 1-year OS 47.5%, one toxic death", "24262821"),
        L("Los Angeles (Nikitas 2026, phase II, n=29, tumours under 5 cm): up to 55 Gy in 5 fractions with non-coplanar VMAT: 1-year local control 83.8% (95% CI 62.4-93.6%), grade 3 or "
          "worse 17.4%", "41242408"),
        L("Egypt (Fouda 2025, phase II, n=30; 10 postoperative): 30-50 Gy in 5 fractions: 2-year OS 54.2%, local control 54.8%; late grade 3 or worse 29%", "40939483"),
        L("Moffitt (Echevarria 2023, phase I, n=20): up to 40 Gy in 5 fractions + cisplatin 15 mg/m2 before each fraction was tolerable; 2-year OS 22%", "37105404")],
      read=[ABSTRACT("25680594"), ABSTRACT("24262821"), ABSTRACT("41242408"), ABSTRACT("40939483"), ABSTRACT("37105404")], tags=[SA2, ABS]),
    E("KEYSTROKE (RTOG Foundation 3507; NCT03546582)", "SBRT re-irradiation with or without pembrolizumab for up to 2 years, recurrent or second primary HNSCC", [
        "Randomised phase II with a safety run-in; primary endpoint PFS; crossover to pembrolizumab allowed at progression",
        "No efficacy results were found up to December 2026; the current status could not be read"],
      read=[("RTOG Foundation", "https://qartog.acr.org/Clinical-Trials/Foundation-Studies/3507"), ("trial summary", "https://www.mycancergenome.org/content/clinical_trials/NCT03546582/")],
      tags=[RP2, "No results"]),
]

OLIGO = [
    E("GORTEC 2014-04 'OMET' (France; NCT03070366)", "SABR alone vs EXTREME chemotherapy + SABR, HNSCC with 1-3 oligometastases", [
        "Randomised phase II, open label, n=69 (34 vs 35), 2015-2022; lung-only metastases in 82.6%, a single metastasis in 58.0%. Primary endpoint: alive at 1 year without definitive "
        "quality-of-life deterioration. Median follow-up 55.3 months",
        CIT("39612953"),
        "Primary endpoint: 55.2% vs 53.3%. Quality-of-life deterioration was deeper with chemotherapy",
        "Median OS 41.1 months (95% CI 32.1-66.9) vs 42.3 (26.5-not reached); median PFS 7.4 (4.2-15.6) vs 12.9 months (7.5-17.3)",
        "Severe treatment-related toxicity 8.8% vs 60.0%",
        L("Quality assurance: median OS 61.7 months without protocol deviation, 50.9 with a minor and 20.9 with a major deviation (exploratory)", "40714135"),
        "Conclusion: leaving out upfront chemotherapy gave similar survival with much less toxicity; SABR alone could be a reasonable alternative"],
      read=[ABSTRACT("39612953"), ABSTRACT("40714135")], tags=[RP2, ABS]),
    E("MSKCC (McBride 2021; NCT02684253)", "nivolumab + SBRT (9 Gy x3 to one lesion) vs nivolumab, metastatic HNSCC with at least two lesions", [
        "Randomised phase II, single centre, n=62 (32 vs 30), 2016-2018. Primary endpoint: response in non-irradiated lesions", CIT("32822275"),
        "Response 29.0% (95% CI 16.1-46.6) vs 34.5% (19.9-52.7), p=0.86. OS (p=0.75) and PFS (p=0.79) no different",
        "Grade 3-5 toxicity 9.7% vs 13.3% (p=0.70)",
        "Conclusion: no better response and no evidence of an abscopal effect in unselected patients"],
      read=[ABSTRACT("32822275")], tags=[RP2, ABS]),
    E("CHEERS (Belgium; NCT03511391)", "PD-1/PD-L1 inhibitor with or without SBRT (8 Gy x3 to up to 3 lesions), advanced solid tumours including HNSCC", [
        "Randomised phase II, 5 hospitals, n=99 (96 analysed), 2018-2020. Primary endpoint: PFS. Median follow-up 12.5 months", CIT("37410476"),
        "Median PFS 4.4 vs 2.8 months: HR 0.95 (95% CI 0.58-1.53), p=0.82. Median OS 14.3 vs 11.0 months: HR 0.82 (0.48-1.41), p=0.47",
        "Grade 3 or worse treatment-related toxicity 18% in each arm",
        "Conclusion: safe, but no PFS or OS gain. Results for the head and neck subgroup are not in the abstract"],
      read=[ABSTRACT("37410476")], tags=[RP2, "Several tumour types", ABS]),
    E("Meta-analysis (Mutsaers 2024)", "SBRT for extracranial oligometastases from head and neck cancer", [
        "15 studies, 639 patients, 831 lesions (one prospective); 20-70 Gy in 1-10 fractions, lung most often", CIT("38473213"),
        "Local control 86.9% (95% CI 79.3-91.9) at 1 year and 77.9% (66.4-86.3) at 2 years; PFS 43.0% and 23.9%; OS 80.1% and 60.7%",
        "No grade 4-5 toxicity; grade 3 below 5%",
        "Conclusion: excellent local control and promising OS; lasting PFS remains rare"],
      read=[FULL("38473213")], tags=[META, OBS]),
    E("SBRT to metastases: large series and immunotherapy combinations", "not randomised", [
        L("Germany, Austria and Switzerland, 16 centres (N&auml;gler 2025; 178 patients, 284 lung metastases): median OS 33 months, PFS 9 months; 1-year local failure 5.5%; no grade 4-5 toxicity",
          "39761798"),
        L("Durvalumab + tremelimumab + SBRT (Bahig 2026; phase I/II, 33 evaluable, 2-10 lesions): median PFS 12.8 months, OS 28.4 months; one fatal radionecrosis after mucosal "
          "re-irradiation", "42586218"),
        L("Pembrolizumab + SBRT after PD-1 failure (So 2026; phase II, n=18): 3-month PFS 17% when one lesion was irradiated and 67% when all were", "41520892")],
      read=[ABSTRACT("39761798"), ABSTRACT("42586218"), ABSTRACT("41520892")], tags=["Not randomised", ABS]),
    E("Locoregional RT in de novo metastatic HNSCC", "retrospective comparisons; no completed randomised trial found", [
        L("National Cancer Database (Zumsteg 2017, 3269 patients given systemic therapy): 2-year OS after matching 34.2% with vs 20.6% without local treatment (p&lt;0.001); benefit only with "
          "60 Gy or more, or resection", "28817183"),
        L("Toronto (R&uuml;hle 2026, n=222): locoregional RT HR for death 0.49 (95% CI 0.32-0.75); within those treated, 50 Gy or more HR 0.53 (0.34-0.83); median OS 7 months", "42697275"),
        L("France, one centre (Tang 2023, n=148): 1-year OS 65.8% with vs 41.1% without locoregional treatment (p&lt;0.001)", "37151099"),
        L("France, multicentre, EXTREME-type chemotherapy (Rambeau 2019, n=65): median OS 16.1 vs 7.5 months (p&lt;0.01); after response or stable disease 22.1 vs 11.8 months (p=0.21)", "31109695"),
        "All are open to selection of fitter patients. A randomised trial of pembrolizumab with or without locoregional RT (PembroMetaRT, NCT04747054; 102 patients planned) is listed as enrolling",
        "Nasopharyngeal cancer, where randomised evidence exists, is on " + wiki("Head_&_Neck/Nasopharynx", "Nasopharynx")],
      read=[ABSTRACT("28817183"), ABSTRACT("42697275"), ABSTRACT("37151099"), ABSTRACT("31109695"), ("PembroMetaRT record", META_RT)], tags=[RETRO]),
]

FAIL = [
    E("MD Anderson (Mohamed 2024)", "where disease recurs after salvage surgery and postoperative IMRT re-irradiation", [
        "61 patients treated 2003-2014 with 60 Gy or more; 55 evaluable", CIT("38058404"),
        "Locoregional recurrence in 23 (42%): by visual review 61% in field, 13% marginal, 26% out of field; with deformable registration 44%, 17% and 39%",
        "After a free flap, 56% of failures lay within 1 cm of the flap",
        "Conclusion: the site of the first recurrence (mucosal or nodal) was the main predictor of a further one"],
      read=[FULL("38058404")], tags=[RETRO]),
]

# ---------------------------------------------------------------- palliation
PALL = [
    E("OpRAH (India; Mallick 2025)", "30 Gy in 5 fractions vs 20 Gy in 5 fractions, each over 5 days, locally advanced HNSCC not suitable for curative treatment", [
        "Randomised phase III, April 2020-August 2023; 390 randomised, 305 analysed. Endpoint: PFS. Median follow-up 13.9 months", CIT("39522825"),
        "No significant difference in PFS (p=0.553) or OS (p=0.203); whole cohort median PFS 7.4 and OS 10.03 months. Medians by arm are not in the abstract",
        "Toxicity similar in both arms",
        "Conclusion: the largest phase III trial of one-week palliative schedules showed no further gain from the higher dose"],
      read=[ABSTRACT("39522825")], tags=[ABS]),
    E("AIIMS, New Delhi (Kumar 2015)", "20 Gy in 5 fractions with or without cisplatin 6 mg/m2 daily x5, unresectable HNSCC unfit for radical treatment (larynx and nasopharynx "
      "excluded)", [
          "Randomised phase II, n=114 (111 analysed). Patients with at least a partial response went on to RT to a biological equivalent of 70 Gy, with weekly cisplatin 40 mg/m2 in the "
          "cisplatin arm",
          CIT("26303014"),
          "At least partial response 50% with vs 27.27% without cisplatin (p=0.01); locoregional control at 6 months 32.14% vs 16.36% (p=0.15)",
          "Median PFS 6.2 vs 3.2 months (p=0.02); median OS 10.1 vs 5.9 months (p=0.03)",
          "Conclusion: low-dose concurrent chemoradiotherapy can be effective; a larger phase III trial is needed"],
      read=[ABSTRACT("26303014")], tags=[RP2, ABS]),
    E("Small Indian randomised trials of schedules", "one line per trial; symptom relief was similar between arms unless stated", [
        L("Choudhary 2019 (n=50, stage IVB-IVC): QUAD shot 14 Gy in 4 fractions, up to 3 cycles, vs 30 Gy in 10: dysphagia relief 52.17% vs 60.86%; grade 3 mucositis none vs 56.52%", "31673207"),
        L("Soni 2017 (n=90): QUAD shot 14.8 Gy x3 vs 50 Gy in 16 vs 20 Gy in 5 given twice: complete response 30%, 43.33% and 26.67%, partial 53.33%, 36.67% and 50% (p=0.350); "
          "grade 3 mucositis 36%, 56% and 24%. Quality of life improved in all arms", "28983378"),
        L("Adlakha 2022 (n=70): 20 Gy in 5 vs 30 Gy in 10: similar palliation and response; more grade 3 or worse mucositis with 20 Gy in 5 (p=0.027); median OS 6.1 vs 5.9 months", "36510956"),
        L("Pandey 2013 (51 enrolled, 45 analysed; after failed induction chemotherapy): 6 Gy x3 then 2 Gy x5 vs 30 Gy in 10: PFS HR 0.5966 (95% CI 0.3216-1.1066), OS HR 0.6062 (0.2676-1.3734); "
          "underpowered", "24347903")],
      read=[FULL("31673207"), FULL("28983378"), ABSTRACT("36510956"), FULL("24347903")], tags=[SMALL]),
    E("Meta-analysis in older adults (Desideri 2021)", "palliative RT for HNSCC", [
        "33 studies, 2000-2020", CIT("34044315"),
        "Pooled median OS 7.7 months, PFS 5.4 months. PFS was worse below 40 Gy EQD2 (p=0.01), but 2-year OS was worse with higher doses (p=0.02)",
        "Acute grade 3 mucositis 7%, dysphagia 15%; late grade 3 dysphagia 7%",
        "Conclusion: an effective palliative treatment, to be tailored with geriatric assessment"],
      read=[ABSTRACT("34044315")], tags=[META, OBS, ABS]),
    E("QUAD shot: new prospective studies", "not randomised", [
        L("Japan, multicentre (JROSG 18-2, Toya 2026, n=48 treated): 14-14.8 Gy in 4 fractions, up to 3 cycles (81% completed 3): response 88%, grade 3 toxicity 8% and grade 4 2%, median OS 8.3 "
          "months", "41974367"),
        L("With pembrolizumab, phase II (Hughes 2026; NCT04454489; 15 evaluable): response 47% (95% CI 21-73%); median PFS 9.2 and OS 14.9 months in 20 treated patients", "42313403"),
        L("As proton re-irradiation (Dee 2026, n=28): 6-month locoregional recurrence-free rate 76% (90% CI 58-89%); see " + wiki(P, "Recurrent"), "42963935")],
      read=[ABSTRACT("41974367"), ABSTRACT("42313403"), ABSTRACT("42963935")], tags=["Not randomised", ABS]),
    E("Randomised trials of supportive and metronomic care", "context, not RT trials (Tata Memorial and Indian multicentre)", [
        L("Early palliative care + systemic therapy vs systemic therapy (phase III, Patil 2021, n=180): no difference in FACT-H&amp;N score at 3 months (p=0.94) or OS (HR 1.01, 95% CI 0.74-1.35)",
          "33606023"),
        L("Oral triple metronomic chemotherapy vs physician's choice, platinum-refractory disease (phase III, 16 sites, Kothari 2025, n=114): median OS 181 vs 123 days, PFS 120 vs 70 days "
          "(p&lt;0.001). Systemic therapy in full: " + wiki(P, "Recurrent"), "40209850")],
      read=[ABSTRACT("33606023"), ABSTRACT("40209850")], tags=["Not RT", ABS]),
]

BIAU = "Lancet Oncol 2026"
BOXES = [
    (P, G("after:Overview", "ReCOG/ESTRO/ASTRO-endorsed consensus 2026: re-irradiation (short summary)", [
        ("Selection:", "no re-irradiation within 6 months of the first course except for urgent palliation, and only highly selected cases at 6-12 months; generally no curative intent in RPA "
         "class III.", "High agreement, 100% and 88%; moderate, 76%"),
        ("Technique and dose:", "IMRT to about 66 Gy definitive or 60 Gy postoperative; SBRT about 40 Gy in 5 fractions. For tumours over 25 cc IMRT appears better than SBRT. No elective nodal "
         "irradiation.", "Moderate to high agreement"),
        ("Full summary:", "all statements with cumulative dose limits are on " + wiki("Reirradiation", "Reirradiation") + ".", "")],
        "From: " + CIT("42372755") + " Structured expert consensus, not based on randomised comparisons. Summarised in NeoRO's words.")),
    (P, G("after:Overview", "International Delphi consensus 2027: SABR in head and neck cancer", [
        ("Indications:", "re-irradiation of small isolated recurrences, unresectable tumours or second primaries in an irradiated field; oligometastatic lesions in untreated patients; local "
         "palliation; patients unfit for standard fractionation, within a trial.", "Consensus (75% or more)"),
        ("No consensus:", "postoperative SABR (including positive margins or extranodal extension), SABR boost in first-course treatment, and how to combine systemic therapy.", "No consensus"),
        ("Technique:", "VMAT, PTV margins of 2-3 mm, planning with thin-slice CT, MRI and PET/CT, daily volumetric imaging; treatment every other day; lower dose near critical structures. "
         "CTV expansion is discouraged and elective nodal irradiation is not recommended.", "Consensus (75% or more)"),
        ("Follow-up:", "imaging 2-3 months after SABR.", "Consensus (75% or more)")],
        "From: " + CIT("42176868") + " Three rounds, 17 of 26 invited experts; 56 of 103 statements reached consensus. Read in abstract. Summarised in NeoRO's words.")),
    (P, G("after:Overview", "Other guidance on recurrent disease: what each covers", [
        ("Salvage surgery (International Centre for Recurrent Head and Neck Cancer, 2025):", "73 UK expert consensus statements on work-up, subsite surgery and perioperative care; 29 unanimous. "
         "The single statements were not read. " + refs(GR("Williamson 2025", "40515663")), "Delphi consensus"),
        ("American Radium Society appropriate use criteria, 2022:", "patient selection, adjuvant and definitive re-irradiation, SBRT and non-squamous cancer. Votes not read. "
         + refs(GR("Ward 2022", "35398456")), "Modified Delphi"),
        ("ACR Appropriateness Criteria, 2011:", "the older US criteria on retreatment after definitive RT. " + refs(GR("McDonald 2011", "21530100")), ""),
        ("French society (SFRO), 2026:", "technical advice on re-irradiation of brain and head and neck tumours. " + refs(GR("Escande 2026", "42777301")), "")],
        "Sources: " + CIT("40515663") + " " + CIT("35398456") + " " + CIT("21530100") + " " + CIT("42777301") + " Only the abstracts were read, so no recommendation is repeated here.")),
    (P, S("after:Surgery_+/-_Reirradiation", "Salvage surgery and postoperative re-irradiation (added December 2026)", SALVAGE,
          intro="The trial by Janot below is the only randomised comparison found of postoperative re-irradiation with observation: better disease-free but not overall survival. Changing the schedule "
          "(Tao 2018) or adding metronomic chemotherapy (RMAC) did not improve outcome in small randomised trials. Meta-analyses of observational studies link salvage surgery to much longer survival "
          "(5-year OS about 37-43%), but the operated patients were selected.")),
    (P, S("after:Reirradiation_and_chemo-reirradiation", "Re-irradiation: trials, patient selection and particles (added December 2026)", RERT,
          intro="No randomised trial has shown that definitive re-irradiation lengthens survival compared with systemic therapy: GORTEC 98-03 stopped at 57 patients without a signal and RTOG 0421 at 15. "
          "In IMRT series about 40-46% of patients are alive at 2 years, with late grade 3 or worse toxicity in about 14-26%. The MIRI classes (interval over 2 years, resection, organ "
          "function) separate 2-year survival of 62%, 40% and 17%. Protons, carbon ions and nivolumab have single-arm or retrospective data only.")),
    (P, S("after:Reirradiation_and_chemo-reirradiation", "Toxicity and dose limits of re-irradiation (added December 2026)", TOX)),
    (P, S("after:SBRT", "SBRT re-irradiation (added December 2026)", SBRT,
          intro="Two small randomised phase II trials are known from congress reports only. SOAR-HN found less grade 3 or worse toxicity with SBRT than with conventional re-irradiation and no survival "
          "difference; the Pittsburgh trial found 18% severe arterial bleeding with cetuximab-based SBRT, linked to encasement of the artery. In retrospective data SBRT of 35 Gy or more matched IMRT in "
          "tumours up to 25 cc but not in larger ones. No results of KEYSTROKE (SBRT with or without pembrolizumab) were found.")),
    (P, S("after:SBRT", "Oligometastatic and de novo metastatic disease (added December 2026)", OLIGO,
          intro="In OMET, SABR alone gave the same survival as chemotherapy with SABR and far less toxicity, in patients with 1-3 mostly lung metastases. Neither randomised trial of SBRT to a few "
          "lesions with a PD-1 inhibitor showed a gain. Retrospective comparisons link locoregional RT in de novo metastatic disease to longer survival, but no completed randomised trial was "
          "found outside the nasopharynx.")),
    (P, S("after:Pattern_of_Failure", "Pattern of failure after postoperative re-irradiation (added December 2026)", FAIL)),
    (PAL, S("top", "Further palliative trials (added 26 December 2026)", PALL,
            intro="These trials add to the box dated earlier in December 2026. The phase III OpRAH trial found no gain from 30 Gy over 20 Gy, both in 5 fractions, which supports the lower dose "
            "(305 patients analysed). Unlike the two trials in the earlier box, a randomised phase II trial (Kumar 2015) found longer survival when low-dose cisplatin was added to 20 Gy in 5 fractions, with further "
            "RT for responders. In small trials grade 3 mucositis was rarer with QUAD shot than with 30 Gy in 10 or 50 Gy in 16 fractions.")),
]

NAMES = {
    P: ["GORTEC 98-03", "RMAC", "Tao 2018", "RTOG 0421 status", "MIRI Collaborative", "SOAR-HN", "Pittsburgh SBRT trial", "OMET", "McBride", "CHEERS", "CA209-9KY",
        "proton and carbon re-irradiation", "salvage surgery and SBRT meta-analyses", "SABR Delphi consensus"],
    PAL: ["OpRAH", "Kumar 2015", "small randomised trials of schedules", "Desideri meta-analysis", "QUAD shot with pembrolizumab"],
}
UNREADABLE = [
    "KEYSTROKE safety run-in abstract (Red Journal 2020): the journal page refused the fetch; only its title was seen",
    "ClinicalTrials.gov records for KEYSTROKE, CARE and SOAR-HN: pages came back empty or behind a check; status taken from other pages, which may be out of date",
    "SOAR-HN ASTRO 2026 abstract: only the MD Anderson news report, without figures",
    "Williamson 2025, ARS 2022, ACR 2011, SFRO 2026 and Petit 2027: abstract only",
]
NO_RESULTS = [
    "RTOG 0421 (NCT00113399): terminated after 15 patients, no results (ctv.veeva.com)",
    "KEYSTROKE/RTOG Foundation 3507 (NCT03546582): no efficacy results found (RTOG Foundation page, web and PubMed searches)",
    "CARE (NCT04185974): listed as enrolling, 72 planned (ctv.veeva.com)",
    "PembroMetaRT (NCT04747054): listed as enrolling, 102 planned (ctv.veeva.com)",
]
ERRORS = [
    "Head_&_Neck/Recurrent, Overview (original): RTOG 99-11 2-year OS is given as 25.2%; the abstract says 25.9% (the page's own later entry, 26%, is right); https://pubmed.ncbi.nlm.nih.gov/17947728/",
    "Head_&_Neck/Recurrent, Overview (original): 2-year OS of RTOG 96-10 is given as 16.9%; the final report says 15.2% (5-year 3.8%); https://pubmed.ncbi.nlm.nih.gov/17764087/",
    "Head_&_Neck/Recurrent, RTOG 96-10 (original): '> 4 hrs between fractions'; the abstract says 6 hours or more; https://pubmed.ncbi.nlm.nih.gov/11728690/",
    "Head_&_Neck/Recurrent (original): Janot 2008 figures checked and correct (DFS HR 1.68, late grade 3-4 toxicity 39% vs 10%, p=0.06); https://pubmed.ncbi.nlm.nih.gov/18936479/",
    "Reirradiation (NeoRO box): the Janot trial is labelled GORTEC/GETTEC 98-03. GORTEC 98-03 is the Tortochaux trial (re-irradiation + chemotherapy vs methotrexate, title of PMID 21741720); "
    "the group's own pilot paper (PMID 11391587) calls the postoperative trial GETTEC-GORTEC 99-01. The summary there also calls it the one randomised phase III trial listed",
    "Reirradiation (NeoRO box): CA209-9KY is cited as an ASCO 2022 abstract (1-year PFS 57.8%); it is now published with 1-year PFS 61.7% (95% CI 49.2-77.4%), median follow-up 24.5 months; "
    "https://pubmed.ncbi.nlm.nih.gov/38780927/",
    "Head_&_Neck/Palliation (NeoRO box): 'the only phase III trial (Al-Mamgani 2020)' is out of date: OpRAH (phase III, 305 analysed) was published in 2025; https://pubmed.ncbi.nlm.nih.gov/39522825/",
    "Head_&_Neck/Palliation (NeoRO box): 'two small randomised trials found no gain' from adding chemotherapy omits Kumar 2015 (n=114), which found longer PFS and OS with cisplatin; "
    "https://pubmed.ncbi.nlm.nih.gov/26303014/",
    "Head_&_Neck/Palliation (NeoRO box): the one-week trial from Lucknow is credited to Chakrabarti as first author; PubMed gives Prakash S, Chakrabarti D, Kumar R, et al, "
    "doi 10.1136/bmjspcare-2021-002908; https://pubmed.ncbi.nlm.nih.gov/35428653/",
    "Head_&_Neck/Palliation (NeoRO box): ELAN-RT is cited without authors or volume: Ortholan C, Auperin A, Tao Y, et al. Lancet Healthy Longev 2026;7(1):100812, "
    "doi 10.1016/j.lanhl.2025.100812; 202 randomised, 201 analysed, median follow-up 56.6 months; https://pubmed.ncbi.nlm.nih.gov/41713468/",
]
