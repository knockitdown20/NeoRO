#!/usr/bin/env python3
"""NeoRO update files for general benign-disease guidelines and the musculoskeletal and historic
autoimmune benign pages (December 2026): Benign/Guidelines, Heel_Spurs, Heel_Spurs/Randomized,
Benign/Ankylosing_spondylitis, Benign/Rheumatoid_arthritis, Benign/Multiple_sclerosis, and two new
NeoRO pages, Benign/Osteoarthritis and Benign/Periarticular_disorders.

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes B1). Run: cd scripts && python3 gen_benign_msk.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki, esc

D = "2026-12-22"

# ---------------------------------------------------------------- links
GUIDE = wiki("Benign/Guidelines", "Benign disease guidelines")
HEEL = wiki("Heel_Spurs", "Heel spurs / plantar fasciitis")
HEEL_R = wiki("Heel_Spurs/Randomized", "heel spur randomised trials")
OA = wiki("Benign/Osteoarthritis", "Osteoarthritis")
PERI = wiki("Benign/Periarticular_disorders", "Periarticular disorders")
AS_P = wiki("Benign/Ankylosing_spondylitis", "Ankylosing spondylitis")

# ---------------------------------------------------------------- shared source lines
DEGRO_URL_EN = "https://degro.org/wp-content/uploads/2024/10/S2e-Guideline-Radiotherapy-of-Benign-Diseases-Ready-Final-Version-Englisch-USA.pdf"
DEGRO_URL_TAB = "https://www.degro.org/gutartige-erkrankungen/wp-content/uploads/sites/14/2023/10/Leitlinie-20221130-Tabelle.pdf"
DEGRO_URL_VER = "https://www.degro.org/gutartige-erkrankungen/?p=29"
DEGRO_SRC = ("From: DEGRO S2e guideline \"Strahlentherapie gutartiger Erkrankungen\" (Radiotherapy of benign diseases), version 3.0, 30 November 2022 "
             "(the English translation gives 19 November 2022 as the date of issue); coordination R. Mücke, U. Schäfer, O. Micke, M.H. Seegenschmiedt, J. Kriz; "
             "English translation edited by R. Shaffer, R. Blach, M. Sonnhoff, R. Mücke, O. Micke, J. Kriz (posted 2024). Read at: "
             + a(DEGRO_URL_EN, "English translation (PDF; about the first 120,000 characters readable)") + "; "
             + a(DEGRO_URL_TAB, "summary table, Tabelle 20 (read in full)") + "; " + a(DEGRO_URL_VER, "list of versions") + ".")

RCR_URL = "https://www.rcr.ac.uk/media/1trgbgsb/rcr-publications_recommendations-for-using-radiotherapy-for-benign-disease-in-the-uk_march-2023.pdf"
RCR_SRC = ("From: The Royal College of Radiologists. Recommendations for using radiotherapy for benign disease in the UK, 2nd edition, March 2023 "
           "(review by Roger Taylor, Tom Roques, Norma Sidek, Robin Prestwich). Read at: " + a(RCR_URL, "full text (PDF)")
           + ". The grade definitions (Appendix 2) were not in the text read.")

ARS_OA_URL = "https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/auc/nmd/full_website_document-oa.pdf"
ARS_PERI_URL = "https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/appropriate_use_criteria/nmd/periarticular_disorders_webs.pdf"

BJR15_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4628533/"
VA_URL = "https://hsrd.research.va.gov/publications/esp/Radiation-Benign-Conditions-exec.pdf"
KIM_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12014772"
COLIN_URL = "https://orbi.uliege.be/bitstream/2268/350581/1/1-s2.0-S2665913126001500-main.pdf"
RACGP_URL = "https://www1.racgp.org.au/ajgp/2026/august/low-dose-radiotherapy-for-osteoarthritis"


# ================================================================ guideline boxes

DEGRO_GENERAL = G("top", "DEGRO S2e guideline v3.0 (2022): radiotherapy of benign diseases", [
    ("Status", "The current German guideline (S2e, version 3.0, November 2022), written by the DEGRO specialist group \"Radiotherapy of Benign Diseases\". It replaces S2e version 1.0 (2017) and the S2 update (2018); French (2026) and Spanish (2025) versions are also posted. It is \"to be updated at regular intervals (e.g., every 3 or 5 years)\".", ""),
    ("Grading", "Levels of evidence follow the Oxford CEBM scale (1a-5). Grade A \"is to be implemented\" (level Ia/Ib); grade B \"should be carried out\" (level II/III); grade C \"can be performed\" (level IV); grade D \"decision is open\" (level V).", ""),
    ("Dose for low-dose pain RT", "Typical total doses 3.0-6.0 Gy; the authors' own cohort was treated almost exclusively with 6 x 1 Gy orthovoltage. A second series may be given after 6-12 weeks if necessary. A lifetime cumulative dose to organs at risk should be recorded; skin reference about 25 Gy (\"half the oncological tolerance dose\").", ""),
    ("Gonarthrosis (knee OA)", "\"Radiotherapy can be performed, if indicated.\" 0.5-1.0 Gy per fraction to 3.0-6.0 Gy, 2-3 times a week.", "EL 2c, grade C"),
    ("Coxarthrosis (hip OA)", "Same wording and dose as for the knee.", "EL 4, grade C"),
    ("Upper and lower ankle joint", "\"The data for this indication are limited, so that no level of evidence can be determined.\"", ""),
    ("Small joints / hand OA", "0.5-1.0 Gy per fraction to 3.0-6.0 Gy, twice weekly; 0.5 Gy per fraction if symptoms have lasted under 3 months and 1 Gy if over 3 months, 6 fractions.", "EL 4, grade C (summary table)"),
    ("Other indications", "Grades and doses for all indications are in the summary table below. The guideline's narrative recommendation wording for shoulder, trochanteric bursitis, plantar fasciitis and epicondylitis was not readable; the grades given for these come from the summary table.", ""),
], DEGRO_SRC)


def degro_table():
    rows = [
        ("Gonarthrosis (knee OA)", "0.5-1 Gy", "3-6 Gy", "2c", "C"),
        ("Coxarthrosis (hip OA)", "0.5-1 Gy", "3-6 Gy", "4", "C"),
        ("OA of small joints", "0.5-1 Gy", "3-6 Gy", "4", "C"),
        ("Painful shoulder syndrome", "0.5-1 Gy", "3-6 Gy", "4", "C"),
        ("Trochanteric bursitis", "0.5-1 Gy", "3-6 Gy", "4", "C"),
        ("Calcaneodynia (plantar fasciitis / heel spur)", "0.5 Gy", "3 Gy", "1b", "A"),
        ("Elbow syndrome (epicondylitis)", "0.5 Gy", "3 Gy", "2c", "B"),
        ("Dupuytren's disease (active nodule stage)", "3 Gy", "15 Gy (repeat series after 8-12 weeks)", "2c", "B"),
        ("Ledderhose disease", "3 Gy", "15 Gy (repeat after 8-12 weeks)", "4", "C"),
        ("Keloid", "3 Gy", "12 Gy", "4", "C"),
        ("Gorham-Stout disease", "1.8-2 Gy", "36-45 Gy", "3", "B"),
        ("Induratio penis plastica (Peyronie's disease)", "2-3 Gy", "10-20 Gy", "3b", "C"),
        ("Heterotopic ossification", "7 Gy", "7 Gy", "1", "A"),
        ("Endocrine orbitopathy, early inflammatory", "0.3-2 Gy", "2.4-16 Gy", "2", "B"),
        ("Endocrine orbitopathy, advanced", "2 Gy", "16-20 Gy", "2", "B"),
        ("Lymphatic fistula", "0.3-3 Gy", "1-15 Gy", "4", "C"),
        ("Vertebral haemangioma", "2 Gy", "34-36 Gy", "2c", "B"),
        ("PVNS", "1.8-2 Gy", "36-40 Gy", "2c", "B"),
        ("Desmoid", "1.8-2 Gy", "50-65 Gy", "4", "C"),
        ("Gynaecomastia prophylaxis", "3 Gy", "9-15 Gy", "1", "A"),
    ]
    trs = "".join(f"<tr><td>{esc(i)}</td><td>{d}</td><td>{t}</td><td>{e}</td><td>{g}</td></tr>" for i, d, t, e, g in rows)
    return (f'<section data-place="top" data-kind="guideline" data-label="DEGRO S2e v3.0 (2022): summary table of indications, doses, evidence levels and grades">\n'
            f'<table class="wikitable"><caption>Tabelle 20, "Übersicht über die Indikationen, Bestrahlungsdosierungen, Evidenzlevel und Empfehlungsgrade" (overview of indications, doses, levels of evidence and grades of recommendation)</caption>'
            f'<tr><th>Indication</th><th>Dose per fraction</th><th>Total dose</th><th>Level of evidence</th><th>Grade</th></tr>{trs}</table>\n'
            f'<p class="src">Indication names translated by NeoRO. ' + DEGRO_SRC + '</p>\n</section>')


RCR = G("top", "RCR 2023 (UK): recommendations for using radiotherapy for benign disease", [
    ("Status", "Second edition, March 2023; it supersedes the 2015 first edition (\"Radiotherapy for benign disease; a guide for clinical oncologists\"). Grades follow SIGN (A-D); the authors note that \"much of the evidence is Grade C\".", ""),
    ("Counselling", "Patients should be counselled on the risk of radiation-induced cancer, especially younger patients, and, for heterotopic ossification, on infertility. Example quoted: Dupuytren's disease, 30 Gy to one hand at age 45 with a 60 cm<sup>2</sup> field gives an excess lethal skin cancer risk of about 0.02%, against a background cancer death risk of about 24% (about double for both hands, about double at age 25, about half at 60). A phantom study for heterotopic ossification estimated the risk at about 2-4%. Hip RT for heterotopic ossification is generally avoided under age 50.", ""),
    ("Plantar fasciitis", "\"may be considered for symptoms over six months that have failed conservative management\". Dose 3-6 Gy in 6 fractions over 3 weeks (0.5-1 Gy per fraction): single lateral field, parallel-opposed lateral pair, or 200-250 kV.", "Grade A"),
    ("Dupuytren's disease", "Effective in early stages N and N/I (grade B); treat only disease that has progressed within 6-12 months (grade C); 30 Gy in 10 fractions (2 x 15 Gy in 5 fractions, 6-12 weeks apart) or 21 Gy in 7 fractions on alternate days over 2 weeks (grade B); advanced disease should not be treated (grade C).", "Grades B-C"),
    ("Ledderhose disease", "Effective; 30 Gy in 10 fractions in two phases 12 weeks apart.", "Grade B"),
    ("Heterotopic ossification (hip)", "RT and NSAIDs equally effective, NSAIDs more cost-effective (grade A); RT if NSAIDs are contraindicated or risk is high; avoid under about 50; within 4 hours before or 96 hours after surgery (grade A); single 7 Gy (grades A-C).", "Grades A-C"),
    ("Other benign conditions", "Diffuse PVNS/TSGCT after surgery about 35-40 Gy in 15-20 fractions (grade C); keloid (grade C/D; start within 24 hours, no later than 72 hours); paraganglioma EBRT 45-54 Gy (grade D), SRS 12-15 Gy (grade C); juvenile nasopharyngeal angiofibroma 36 Gy in 20 fractions (grade C); pleomorphic adenoma about 50 Gy in 25; sialorrhoea 20 Gy in 4 or 12 Gy in 2 (grade C); Graves' orbitopathy 20 Gy in 10 (grade B); vestibular schwannoma SRS 12-13 Gy (grade C); total lymphatic irradiation for refractory solid-organ rejection 8 Gy in 10 fractions twice weekly (grade D). Actinic keratosis, Bowen's disease and lentigo maligna are also covered.", ""),
    ("Not covered", "Osteoarthritis, painful shoulder, epicondylitis, Achilles tendinopathy, ankylosing spondylitis and rheumatoid arthritis are not covered; Peyronie's disease, pterygium and meningioma were removed from this edition.", ""),
], RCR_SRC)

BJR15 = G("top", "GCG-BD / DEGRO evidence-based guideline summary (Seegenschmiedt, BJR 2015)", [
    ("Status", "English summary of the DEGRO evidence-based guidelines by the German Cooperative Group on Radiotherapy for Non-malignant Diseases (GCG-BD), using the 2015 grading (A should, B shall, C might). Superseded for grades by the DEGRO S2e v3.0 table above.", ""),
    ("Grades (2015)", "Knee OA 2c B; hip OA 4 C; hand/finger OA 4 C; painful shoulder 2b (dose-optimisation study) B; elbow 2b B; trochanteric bursitis 4 C; plantar fasciitis 1b A; Dupuytren 2b B; Ledderhose 4 C; keloid 2c B; Peyronie 2c B; desmoid 2c B; vertebral haemangioma 2c B; PVNS 2c B; Gorham-Stout 2c B; heterotopic ossification 1b A; Graves 2b B.", ""),
    ("Changes in the 2022 table", "Knee OA is now grade C (was B); painful shoulder is now EL 4, grade C (was 2b, B); Peyronie's disease is now 3b, C (was 2c, B).", ""),
    ("Doses (Table 4)", "Knee, hip and hand OA, shoulder, elbow, trochanter and plantar fasciitis 0.5-1.0 Gy per fraction to 3.0-6.0 Gy; Dupuytren and Ledderhose 3 Gy x 5 = 15 Gy, repeated after 12 weeks; keloid 12 Gy (3 Gy per fraction); Peyronie 10-20 Gy (2-3 Gy); desmoid 50-65 Gy; vertebral haemangioma 34-36 Gy; PVNS 36-40 Gy; Gorham-Stout 36-45 Gy; heterotopic ossification 7 Gy x 1 before surgery or 17.5 Gy in 3.5 Gy fractions after surgery; Graves early 2.4-16 Gy, advanced 16-20 Gy.", ""),
    ("Age", "Patients under 40 years only in exceptional cases, after weighing risk and benefit (no numerical estimate given).", ""),
    ("Patterns of care", "About 50,000 patients a year in Germany, in more than 300 facilities; benign disease makes up 10-30% of patients in most German RT departments. German surveys 1999 vs 2004: overall 20,082 vs 37,410 patients (+86.3%); degenerative 12,600 vs 23,754 (+88.5%); inflammatory 456 vs 503; hyperproliferative 972 vs 1,252; functional/other 6,099 vs 10,637.", ""),
], "From: Seegenschmiedt MH, Micke O, Muecke R; GCG-BD. Radiotherapy for non-malignant disorders: state of the art and update of the evidence-based practice guidelines. Br J Radiol 2015;88(1051):20150080 ("
   + doi("10.1259/bjr.20150080") + ", " + pm(25955230) + "; correction Br J Radiol 2015;88(1056):20159003). It cites the DEGRO guideline parts in Strahlenther Onkol: Part II painful degenerative skeletal disorders (Ott OJ et al. 2015;191:1-6, "
   + pm(25238992) + "), Part III hyperproliferative disorders (" + pm(25753848) + ", not opened) and Part IV symptomatic functional disorders (Reinartz G et al. 2015;191:295-302). Read at: "
   + a(BJR15_URL, "full text (PMC; first 100,000 characters)") + ".")

ARS_OA = G("top", "American Radium Society appropriate use criteria: osteoarthritis (2025)", [
    ("Method", "Expert panel (radiation oncology, rheumatology, orthopaedics; principal author Austin Dove; co-principal authors Richard Shaffer, Bobby Koneru, Amanda E. Nelson). PRISMA/Cochrane systematic review to 10 May 2025 (548 screened, 44 + 8 included; 52 evidence references: 10 category 1, 15 category 2, 18 category 3) and RAND-UCLA modified Delphi rating: 1-3 usually not appropriate, 4-6 may be appropriate, 7-9 usually appropriate. All ratings assume the joint is refractory to, or the patient cannot tolerate, other therapies.", ""),
    ("Selection", "Generally not under age 40; generally Kellgren-Lawrence (KL) grade 1-3 (response in KL 4 about 40-50%); shared decision making. Estimated fatal cancer risk for a 6 Gy knee course about 2 per 1,000 at age 25, falling to 0.3 per 1,000 at age 70; extra caution for the shoulder (breast and lung dose).", ""),
    ("Dose", "6 x 0.5 Gy (3 Gy) or 6 x 1 Gy (6 Gy); the panel favours 0.5 Gy per fraction (ALARA; Erlangen elbow trial). Second course if response is limited at 8-12 weeks; about 70% of knee patients need a second phase and about 10% a third.", "3 Gy/0.5 Gy: 8 (usually appropriate); 6 Gy/1 Gy: 7 (usually appropriate)"),
    ("Bilateral knees, KL 3, age 72", "Usually appropriate.", "Median 8, strong agreement"),
    ("Hip, KL 4, age 92", "May be appropriate.", "Median 6"),
    ("Bilateral thumbs", "May be appropriate.", "Median 6"),
    ("Foot/ankle", "May be appropriate.", "Median 6"),
    ("Unilateral elbow", "May be appropriate.", "Median 5"),
    ("Shoulder, age 32", "May be appropriate.", "Median 4"),
    ("Lumbar spine", "Usually not appropriate.", ""),
    ("Re-irradiation", "After a previous response, may be appropriate.", ""),
    ("Panel view of the Dutch sham trials", "High quality but small (about 25 per arm), powered for a large effect, and without re-irradiation of non-responders; the panel did not let them override the observational data. It calls for powered sham-controlled randomised trials.", ""),
], "From: ARS Appropriate Use Criteria (AUC) for Use of Radiotherapy for Treatment of Osteoarthritis. Expert Panel for Use of Radiotherapy in the Treatment of Arthritis, 2025; web document (journal publication not identified). Read at: "
   + a(ARS_OA_URL, "ARS document (PDF; first 100,000 of 111,000 characters)") + ". Wording summarised by NeoRO.")

ARS_PERI = G("top", "American Radium Society appropriate use criteria: inflammatory periarticular disorders (2026)", [
    ("Method", "Panel led by Austin N. Kirschner (Vanderbilt). Literature 1996 to 1 January 2026 (662 screened, 51 + 9 included; 60 evidence references); RAND-UCLA rating. The numerical variant scores were not in the text read.", ""),
    ("Dose", "3.0-6.0 Gy in 0.5-1.0 Gy fractions, 2-3 times a week on non-consecutive days over 2-3 weeks; assess at 6-12 weeks and re-irradiate if inadequate. Orthovoltage or electrons for superficial targets (epicondyle, plantar fascia); 4-10 MV for hip and shoulder.", ""),
    ("Early-stage periarticular disease, including subacromial pain", "First-line RT usually not appropriate.", "Usually not appropriate"),
    ("Full-thickness tendon tears", "Usually not appropriate.", "Usually not appropriate"),
    ("Chronic refractory tendinosis or bursitis without full-thickness tear", "May be appropriate.", "May be appropriate"),
    ("Acute lateral epicondylitis", "Usually not appropriate.", "Usually not appropriate"),
    ("Refractory lateral epicondylitis", "May be appropriate.", "May be appropriate"),
    ("Greater trochanteric pain syndrome with complete tendon tear", "Usually not appropriate.", "Usually not appropriate"),
    ("Refractory greater trochanteric pain syndrome without structural tear", "May be appropriate.", "May be appropriate"),
    ("Chronic plantar fasciitis persisting despite conservative care", "Usually appropriate.", "Usually appropriate"),
    ("Achilles tendinopathy", "No separate rating.", ""),
    ("Age and comorbidity", "Consider from age 40; under 40 only in carefully selected patients; avoid in children and adolescents. Caution in connective tissue disease (scleroderma, SLE, rheumatoid arthritis, Sjögren's).", ""),
], "From: ARS Appropriate Use Criteria (AUC) for Low Dose Radiotherapy for the Treatment of Inflammatory Periarticular Disorders (2026 presumed; date not stated in the text read). Read at: "
   + a(ARS_PERI_URL, "ARS document (PDF; first 100,000 of 120,000 characters)") + ". Wording summarised by NeoRO.")


# ================================================================ systematic reviews and risk

VA_ALL = E("VA Evidence Synthesis Program (Jutkowitz 2024; PROSPERO CRD42023447241)", "systematic review of RT for nine benign conditions", [
    "Systematic review of low-dose RT (under 60 Gy) in adults for heterotopic ossification, keloid, plantar fasciitis, pterygium (brachytherapy), osteoarthritis, Dupuytren's, Ledderhose, Peyronie's and hidradenitis; Medline, Embase and ClinicalTrials.gov to 1 April 2023; 48 studies. Epicondylitis and the shoulder were not covered.",
    "Jutkowitz E, Rieke K, Caputo E, et al. Radiation Therapy for Benign Conditions: A Systematic Review. Washington DC: Evidence Synthesis Program, Department of Veterans Affairs; March 2024. VA ESP Project #22-116.",
    ("Findings:", [
        "Heterotopic ossification (10 RCTs, 1,530 patients): pooled OR for occurrence 0.47 (95% CI 0.19-1.17), not significant; low certainty.",
        "Keloid (4 RCTs + 2 non-randomised studies, 599 patients): OR for recurrence 1.32 (0.40-4.33); insufficient evidence.",
        "Plantar fasciitis (2 RCTs, 1 non-randomised and 2 single-arm studies; 1,153 patients): function may improve compared with alternative treatment (low confidence); no difference in thickness or composite pain/function (low); insufficient for pain or remission.",
        "Pterygium brachytherapy: OR 0.75 (0.30-1.92); insufficient.",
        "Osteoarthritis (2 RCTs + 3 single-arm studies + 1 systematic review; about 3,574 patients): the RCTs found no difference in pain, function, stiffness, global assessment or quality of life; side effects comparable to sham; certainty not assessed.",
        "Ledderhose: one sham-controlled RCT, positive for pain, walking speed and quality of life.",
    ]),
    "Harms: inconsistently reported, mostly skin; no study reported radiation-induced cancer (studies too small and too short). The authors recommend a registry.",
    "Conclusion: low-confidence evidence that RT may reduce heterotopic ossification and improve function in plantar fasciitis; equipoise remains, and sham-controlled comparative studies are needed.",
], read=[("executive summary (PDF)", VA_URL)], tags=["Systematic review", "Executive summary only"])

MCKEOWN = E("RCR working group (McKeown 2015)", "risk of radiation-induced cancer after intermediate-dose RT for benign disease", [
    "Narrative synthesis of theoretical models, phantom studies (ICRP average about 10% per Sv), the atomic-bomb Life Span Study, high-dose cancer cohorts and historical benign-disease cohorts.",
    "McKeown SR, Hatfield P, Prestwich RJD, Shaffer RE, Taylor RE. Radiotherapy for benign disease; assessing the risk of radiation-induced cancer following exposure to intermediate dose radiation. Br J Radiol 2015;88(1056):20150405. "
    + doi("10.1259/bjr.20150405") + ", " + pm(26462717) + ".",
    ("Estimates:", [
        "Phantom study for benign conditions (heterotopic ossification, arthritis, heel spur, hidradenitis): 0.5-40 excess cancers per 1,000 treated (effective dose 5-400 mSv).",
        "Life Span Study, whole body: about 15% per Sv in children under 10 vs about 1% per Sv in adults over 60.",
        "Skin (about 100 cm<sup>2</sup>, mean 3 Gy): lifetime basal cell carcinoma risk about 0.006%, up to 0.1% in sun-exposed fields.",
        "Brain (orbital RT about 20 Gy): about 0.2% above expected. Thyroid (children under 10): about 1% per Gy.",
        "Leukaemia: about 1% lifetime per 1 Gy whole body in adults; about 0.2% for ankylosing spondylitis (mean marrow dose 1 Gy).",
        "Sarcoma (about 100 cm<sup>2</sup>, intermediate dose): under 1 in 100,000.",
        "Breast (1 Gy): about 5% if under 35 years, under 3% at 35-45, much less and possibly zero over 45. Lung (1 Gy): about 1% within 25 years.",
    ]),
    "Conclusion: the risk is very small in older adults and at peripheral sites, and falls with age; most skin cancers are basal cell carcinomas; red marrow volume should be minimised. \"The balance of risk vs benefit needs to be considered in younger adults\" and \"caution is advised when considering RT for these conditions in children and young adults\". Benign RT has a legitimate role, and its under-use partly reflects concern about cancer risk.",
], read=[("full text (PMC; first 100,000 characters)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4984935")], tags=["Narrative risk synthesis (not a trial)"])

KIM = E("Kim A 2025 (Korea; PROSPERO CRD42023408374)", "kilovoltage vs megavoltage low-dose RT for painful degenerative musculoskeletal disease", [
    "Systematic review and meta-analysis: 33 studies (9 prospective, 24 retrospective; all European), 12,143 patients; knee, hand, foot, shoulder, hip, ankle and elbow.",
    "Kim A, Kwon J, Kim JY, Kim BH. Comparative effectiveness of kilo- and megavoltage energies in low-dose radiotherapy for painful degenerative musculoskeletal diseases: a systematic review and meta-analysis. Strahlenther Onkol 2025;201(5):483-494. "
    + doi("10.1007/s00066-024-02329-0") + ", " + pm(39633160) + ".",
    ("Pooled response:", [
        "Short term (6 months or less): overall response kV 64% (95% CI 46-78%), MV 62% (54-70%); complete response kV 30%, MV 23% (13-37%). Heterogeneity I<sup>2</sup> 97% (kV) and 89% (MV).",
        "Long term (12 months or more): overall response kV 85% (65-95%; 4 studies), MV 69% (62-75%; 12 studies); complete response kV 57% (40-72%), MV 32% (20-46%).",
        "No significant subgroup difference by energy. No clinically significant adverse events.",
    ]),
    "Conclusion: effectiveness \"may not depend on the level of energy used\"; hypothesis-generating. Most included studies (24 of 33) were retrospective.",
], read=[("full text (PMC)", KIM_URL)], tags=["Meta-analysis of mostly non-randomised studies"])

MICKE18 = E("Micke 2018 (Germany)", "prospective quality assessment of low-dose RT for five painful conditions", [
    "Single-arm prospective cohort, 703 patients: 12 x 0.5 Gy (n=596) or 6 x 1.0 Gy (n=107). Median follow-up 33 months.",
    "Micke O, Ugrak E, Bartmann S, Adamietz IA, Schaefer U, Bueker R, Kisters K, Seegenschmiedt MH, Fakhrian K, Muecke R. Radiotherapy for calcaneodynia, achillodynia, painful gonarthrosis, bursitis trochanterica, and painful shoulder syndrome: early and late results of a prospective clinical quality assessment. Radiat Oncol 2018;13:71. "
    + doi("10.1186/s13014-018-1025-y") + ", " + pm(29673383) + ".",
    "Good response rose from 37.6% at the end of RT to 58.4% at follow-up (p&lt;0.001). By condition (end of RT to follow-up): calcaneodynia 46.0% to 80.7%; achillodynia 39.1% to 88.9%; trochanteric bursitis 27.1% to 46.3%; painful shoulder 32.7% to 60%; gonarthrosis no change (30.9% vs 29.2%, p=0.612). No side effects.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5907721")], tags=["Prospective, non-randomised (not level 1)"])


# ================================================================ Benign/Guidelines

def guidelines():
    top = HTML("top", """<h3>Where guidance stands now (December 2026)</h3>
<ul>
<li><b>Germany:</b> the DEGRO S2e guideline version 3.0 (November 2022) is current; it replaces the 2014/2015 Part II paper and the 2002 consensus listed below on this page. Only plantar fasciitis, heterotopic ossification and gynaecomastia prophylaxis carry grade A; most degenerative joint indications are grade C (summary table below).</li>
<li><b>UK:</b> the Royal College of Radiologists' second edition (March 2023) gives grade A for plantar fasciitis (3-6 Gy in 6 fractions) and does not cover osteoarthritis or other enthesopathies.</li>
<li><b>USA:</b> the American Radium Society has published appropriate use criteria for osteoarthritis (2025) and for inflammatory periarticular disorders (2026). NeoRO found no ASTRO, ACR or ESTRO guideline on benign musculoskeletal RT.</li>
<li><b>Evidence and risk:</b> a 2024 systematic review for the US Department of Veterans Affairs found mostly low-certainty evidence across nine benign conditions; the RCR working group's 2015 review estimates the radiation-induced cancer risk (both below).</li>
<li>Disease pages: """ + OA + ", " + PERI + " (new NeoRO pages), " + HEEL + ".</li>\n</ul>")
    note = HTML("top", "<p><b>Verification note (Part II paper listed below).</b> PMID 25238992, listed below as \"2014\", is the DEGRO guideline Part II (painful degenerative skeletal disorders), cited in print as Ott OJ et al. Strahlenther Onkol 2015;191:1-6. It has been superseded by the S2e guideline version 3.0 (November 2022) summarised above. "
                       "Source: citation in Seegenschmiedt et al., Br J Radiol 2015 (" + a(BJR15_URL, "full text, PMC") + ").</p>")
    risk = S("top", "Risk of radiation-induced cancer", [MCKEOWN],
             intro="The RCR guideline (above) quotes example risks for Dupuytren's disease and heterotopic ossification, and the ARS osteoarthritis criteria give an estimate for a knee course (see " + OA + "). Cohort data from the historical treatment of ankylosing spondylitis are on " + AS_P + ".")
    write("Benign/Guidelines",
          "Benign guidelines: DEGRO S2e v3.0 2022 with its summary table of doses, levels and grades; RCR 2nd edition 2023; GCG-BD/DEGRO BJR 2015 summary; ARS appropriate use criteria for osteoarthritis (2025) and periarticular disorders (2026); VA 2024 systematic review; McKeown 2015 cancer-risk review",
          D, [top, DEGRO_GENERAL, degro_table(), RCR, BJR15, ARS_OA, ARS_PERI,
              S("top", "Systematic review across benign indications", [VA_ALL]), risk, note])


# ================================================================ Heel spurs / plantar fasciitis

NIEWALD12 = E("Germany, multicentre (Niewald 2012; ISRCTN94220918)", "6.0 Gy vs 0.6 Gy for plantar fasciitis (very-low-dose control arm)", [
    "Randomised multicentre controlled trial: 66 randomised, 62 evaluable. 6.0 Gy (6 x 1.0 Gy twice weekly) vs 0.6 Gy (6 x 0.1 Gy twice weekly), lateral opposed 4-6 MV fields. Non-responders at 3 months could be re-irradiated with the standard dose. Follow-up 12 months. Protocol: Radiat Oncol 2008;3:27.",
    "Niewald M et al. Randomized, multicenter trial on the effect of radiation therapy on plantar fasciitis (painful heel spur) comparing a standard dose with a very low dose: mature results after 12 months' follow-up. Int J Radiat Oncol Biol Phys 2012. "
    + pm(22836057) + ". Volume, pages and DOI not read; author list not shown on the page read.",
    "At 3 months the standard dose was superior on VAS pain (p=.001), the Calcaneodynia score (p=.027) and SF-12 (p=.045), and accrual was stopped. At 12 months significantly fewer patients needed re-irradiation in the standard arm (p&lt;.001); low-dose patients who were re-irradiated did as well as standard-dose patients who were not, and the benefit persisted at 12 months. Mean scores are not given in the abstract.",
    "Conclusion: the trial \"confirms the superior analgesic effect of radiation therapy with 6-Gy doses\" for at least 1 year.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/22836057")], tags=["Randomised", "Abstract only"])

NIEWALD15 = E("Germany, multicentre (Niewald 2015, Prokein 2017; DRKS00004458)", "6 x 1.0 Gy vs 12 x 0.5 Gy (same 6 Gy total) for painful heel spur", [
    "Multicentre randomised trial planned as phase III with 2 x 120 patients, terminated after the interim analysis: 127 randomised, 117 evaluable (59 standard, 58 experimental). Standard 6 x 1.0 Gy twice weekly; experimental 12 x 0.5 Gy three times weekly; 6 MV lateral opposed fields. Protocol: Holtmann H et al. Radiat Oncol 2015;10:23 (" + pm(25601335) + ").",
    "Niewald M, Holtmann H, Prokein B, Hautmann MG, Rösler HP, Graeber S, Dzierma Y, Ruebe C, Fleckenstein J. Radiat Oncol 2015;10:174. " + doi("10.1186/s13014-015-0471-z") + ", " + pm(26281833) + ". "
    "48-week report: Prokein B, Holtmann H, Hautmann MG, et al. Radiotherapy of painful heel spur with two fractionation regimens. Strahlenther Onkol 2017;193:483-490. " + doi("10.1007/s00066-017-1116-y") + ".",
    "12 weeks (54 vs 53 patients): VAS change -42.3 vs -44.4 (p=0.778); Calcaneodynia score +28.0 vs +28.4 (p=0.779); SF-12 somatic (doctor) +8.8 vs +10.4 (p=0.321).",
    "48 weeks: no significant difference in VAS, Calcaneodynia score or SF-12 somatic (values not in the abstract); re-irradiation of non-responders at 12 weeks gave a significant benefit.",
    "Toxicity: no relevant acute (2015) or chronic (2017) toxicity.",
    "Conclusion: \"Favorable laboratory results could not be translated into an enhanced pain relief\"; 12 x 0.5 Gy \"was not superior to the current standard dose of 6 x 1 Gy\". The authors called for trials of 3 Gy total.",
], read=[("2015 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4554291"),
         ("2017 abstract (Springer)", "https://link.springer.com/article/10.1007/s00066-017-1116-y")],
   tags=["Randomised (stopped at interim analysis)", "2017 report: abstract only"])

OTT_HEEL = E("Erlangen Dose Optimization (EDO) trial, calcaneodynia (Ott 2013, 2014)", "0.5 Gy vs 1.0 Gy per fraction (3.0 vs 6.0 Gy) for benign calcaneodynia", [
    "Prospective randomised trial (the German abstract calls it phase IV), February 2006 to February 2010: 457 evaluable patients. Orthovoltage, 6 fractions over 3 weeks of 0.5 Gy (3.0 Gy) or 1.0 Gy (6.0 Gy); a second course if pain relief was insufficient at 6 weeks.",
    "Ott O, Jeremias C, Gaipl U, et al. Radiotherapy for benign calcaneodynia. Strahlenther Onkol 2014;190:671-675. " + doi("10.1007/s00066-014-0618-0") + " (PMID not read). Median follow-up 32 months (9-57). "
    "Earlier report: Ott O, Jeremias C, Gaipl U, et al. Radiotherapy for calcaneodynia. Strahlenther Onkol 2013;189:329-334. " + doi("10.1007/s00066-012-0256-3") + ".",
    ("Outcomes (0.5 Gy vs 1.0 Gy):", [
        "Overall response: early 87%, delayed (6 weeks) 88%, long term 95%. The 2013 report found no difference between arms in early (p=0.216) or delayed (p=0.080) response.",
        "Mean VAS: before RT 65.5 vs 64.0; early 34.8 vs 39.0 (p=0.12); delayed 25.1 vs 28.9 (p=0.16); long term 16.3 vs 14.1 (p=0.68).",
        "Comprehensive pain score, long term, 2.1 vs 2.3 (p=0.34); long-term response quality p=0.50.",
    ]),
    "Conclusion: \"Radiotherapy is a very effective treatment for the management of benign calcaneodynia\"; for radiation protection, the dose per series should not exceed 3.0 Gy.",
], read=[("2014 abstract (Springer)", "https://link.springer.com/doi/10.1007/s00066-014-0618-0"),
         ("2013 abstract (Springer)", "https://link.springer.com/doi/10.1007/s00066-012-0256-3")],
   tags=["Randomised", "Abstract only"])

CANYILMAZ = E("Trabzon, Turkey (Canyilmaz 2015)", "RT vs local steroid injection for plantar fasciitis", [
    "Randomised trial, March 2013 to April 2014: 128 patients (split between arms not stated in the abstract). RT 6 x 1.0 Gy three times weekly vs palpation-guided injection of methylprednisolone 40 mg with 0.5 ml 1% lidocaine. Median follow-up 12.5 months (RT 13, steroid 12.1).",
    "Canyilmaz E et al. Prospective randomized comparison of the effectiveness of radiation therapy and local steroid injection for the treatment of plantar fasciitis. Int J Radiat Oncol Biol Phys 2015;92(3) (pages not read). " + pm(25936814) + " (author list not read at the source).",
    "At 3 months RT was superior on VAS pain (p&lt;.001), the modified von Pannewitz score (p&lt;.001) and a 5-level function score (p&lt;.001). The need for a second treatment did not differ, but time to second treatment was shorter after steroid (p=.045). The ARS 2026 criteria quote VAS falling from 7.6-6.9 to 2.8 after RT vs 4.6 after steroid (p&lt;0.001) (secondary source).",
    "Conclusion: RT gives better pain relief than steroid injection for at least 6 months.",
], read=[("abstract (OSTI)", "https://www.osti.gov/scitech/biblio/22462361-prospective-randomized-comparison-effectiveness-radiation-therapy-local-steroid-injection-treatment-plantar-fasciitis"),
         ("ARS 2026 AUC (PDF)", ARS_PERI_URL)],
   tags=["Randomised", "Abstract only"])

GOGNA = E("India (Gogna 2016)", "platelet-rich plasma vs low-dose RT for plantar fasciitis in sportspersons", [
    "Random allocation, unconcealed and unblinded (PEDro score 4/10). 40 patients according to the ARS 2026 criteria.",
    "Gogna P, Gaba S, Mukhopadhyay R, Gupta R, Rohilla R, Yadav L. Plantar fasciitis: a randomized comparative study of platelet rich plasma and low dose radiation in sportspersons. Foot 2016;28:16-19. " + doi("10.1016/j.foot.2016.08.002") + ", " + pm(27521483) + ".",
    "Similar improvement in both arms at 6 months (as summarised by the ARS 2026 criteria; the abstract was not read, and no figures are given here).",
], read=[("PEDro record", "https://search.pedro.org.au/search-results/record-detail/50434"), ("ARS 2026 AUC (PDF)", ARS_PERI_URL)],
   tags=["Small randomised trial", "Secondary source only"])

PIRAS = E("Piras 2022 systematic review", "RT for heel spur / plantar fasciitis", [
    "PRISMA systematic review of 15 articles, 1996-2020 (6-7 randomised, 8 retrospective), with a case report; no pooling or meta-analysis.",
    "Piras A, Boldrini L, et al. Heel spur and radiotherapy: case report and systematic literature review. J Am Podiatr Med Assoc 2022;112(4):21090. " + doi("10.7547/21-090") + ".",
    "Conclusion: RT \"seems to be safe and effective\"; the authors note that no randomised trial compared RT with an untreated control population.",
], read=[("journal page", "https://www.mdpi.com/1930-8264/112/4/21090")], tags=["Systematic review (no meta-analysis)"])

VA_HEEL = E("VA Evidence Synthesis Program (Jutkowitz 2024)", "plantar fasciitis part of a systematic review of RT for benign conditions", [
    "2 RCTs, 1 non-randomised and 2 single-arm studies, 1,153 patients. Function may improve compared with alternative treatment (low confidence); no difference in plantar fascia thickness or in composite pain/function (low confidence); evidence insufficient for pain or remission. Full entry on " + GUIDE + ".",
], read=[("executive summary (PDF)", VA_URL)], tags=["Systematic review", "Executive summary only"])

DJIEPMO = E("Djiepmo 2022 (Germany)", "long-term outcome after RT for painful heel spur, with a table of historical series", [
    "Retrospective: 102 patients, 117 heels; median follow-up 94.4 months. Its table of 19 historical series (3,325 cases) gives complete response 55.8%, partial response 31.2% and no response 13.0% (descriptive, not pooled statistically).",
    "Djiepmo F et al. Eur J Med Res 2022. " + doi("10.1186/s40001-022-00642-x") + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8867737")], tags=["Retrospective (not level 1)"])

HEEL_GUIDE = G("top", "Guidelines on RT for plantar fasciitis / painful heel spur (DEGRO 2022, RCR 2023, ARS 2026)", [
    ("DEGRO S2e v3.0 (2022)", "Calcaneodynia (plantar fasciitis / heel spur): 0.5 Gy per fraction to 3 Gy total (summary table). The narrative recommendation wording was not readable.", "EL 1b, grade A"),
    ("RCR, 2nd edition (2023)", "\"may be considered for symptoms over six months that have failed conservative management\". 3-6 Gy in 6 fractions over 3 weeks (0.5-1 Gy per fraction): single lateral field, parallel-opposed lateral pair, or 200-250 kV.", "Grade A"),
    ("ARS periarticular disorders AUC (2026)", "Chronic plantar fasciitis persisting despite conservative care: usually appropriate. Dose 3.0-6.0 Gy in 0.5-1.0 Gy fractions, 2-3 times a week; orthovoltage or electrons for the plantar fascia.", "Usually appropriate"),
    ("GCG-BD / DEGRO summary (BJR 2015)", "Plantar fasciitis 0.5-1.0 Gy per fraction to 3.0-6.0 Gy.", "1b, A (2015 grading)"),
], "From: DEGRO S2e guideline v3.0, Tabelle 20 (" + a(DEGRO_URL_TAB, "PDF") + "); RCR 2023 (" + a(RCR_URL, "PDF") + "); ARS AUC for inflammatory periarticular disorders (" + a(ARS_PERI_URL, "PDF") + "); Seegenschmiedt et al. Br J Radiol 2015 (" + a(BJR15_URL, "PMC") + "). "
   "Full guideline boxes are on " + GUIDE + " and " + PERI + ".")


def heel():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> plantar fasciitis is the best-supported benign pain indication: DEGRO grade A (6 x 0.5 Gy = 3 Gy), RCR grade A (3-6 Gy in 6 fractions) and ARS \"usually appropriate\" for chronic refractory disease.</li>
<li><b>Dose:</b> in randomised dose comparisons, 3.0 Gy and 6.0 Gy gave the same pain relief (Erlangen trial, 457 patients; Offenbach trial, below), and 12 x 0.5 Gy was no better than 6 x 1 Gy. 0.6 Gy was inferior to 6 Gy (Niewald 2012), the closest any trial has come to a placebo arm.</li>
<li><b>RT vs other treatment:</b> one randomised trial found RT gave better pain relief than steroid injection at 3 months; a small unblinded trial found RT and platelet-rich plasma similar.</li>
<li><b>No sham-controlled trial</b> of heel RT was found. The VA 2024 systematic review rates the evidence as low confidence.</li>
<li>Related: """ + PERI + " (shoulder, elbow, Achilles, trochanter), " + OA + ", " + GUIDE + ".</li>\n</ul>")
    note = HTML("top", "<p><b>Verification note (Offenbach 2007, below).</b> NeoRO re-read the Heyd 2007 abstract (Strahlenther Onkol 2007;183(1):3-9, " + doi("10.1007/s00066-007-1589-1")
                + "): 130 heels, 65 per arm; a second course was given at 24 high-dose and 17 low-dose sites. At 6 months, excellent/good function 44/65 (68%) with 6.0 Gy vs 43/65 (66%) with 3.0 Gy (NeoRO's sums of the abstract's categories: excellent 31 vs 35, good 13 vs 8), not significant (no exact p given). The English abstract says the dose \"should not exceed 3.0 Gy\". The figures below are correct.</p>")
    rcts = S("top", "Randomised trials (NeoRO, December 2026)", [NIEWALD12, OTT_HEEL, NIEWALD15, CANYILMAZ, GOGNA],
             intro="Listed with the wikibook's Offenbach trial on " + HEEL_R + ".")
    revs = S("top", "Systematic reviews", [VA_HEEL, PIRAS],
             intro="The kV vs MV meta-analysis of degenerative musculoskeletal disease (Kim 2025) includes foot sites; it is on " + OA + ".")
    ctx = S("top", "Non-randomised context", [MICKE18, DJIEPMO],
            intro="Large cohorts, given as context only. Ongoing: NCT06104410, \"Optimization of Fractionation Schedules of Heel Spur Radiotherapy\", an open-label randomised trial (registry title only seen).")
    write("Heel_Spurs",
          "Heel spurs: DEGRO 2022 (1b/A), RCR 2023 (grade A) and ARS 2026 guideline statements; 5 randomised trials (Niewald 2012 and 2015/2017, Erlangen EDO 2013/2014, Canyilmaz 2015 RT vs steroid, Gogna 2016 RT vs PRP); VA 2024 and Piras 2022 reviews; verification of Heyd 2007",
          D, [top, HEEL_GUIDE, rcts, revs, ctx, note])

    write("Heel_Spurs/Randomized",
          "Heel spur randomised trials: Erlangen EDO 0.5 vs 1.0 Gy per fraction (457 patients); Niewald 2012 (6 vs 0.6 Gy), Niewald 2015/Prokein 2017 (6 x 1 vs 12 x 0.5 Gy), Canyilmaz 2015 (RT vs steroid), Gogna 2016 (RT vs PRP)",
          D, [S("top", "Further randomised trials (NeoRO, December 2026)", [NIEWALD12, NIEWALD15, CANYILMAZ, GOGNA],
                intro="Guidelines and reviews are on " + HEEL + "."),
              S("after:RT_dose_3.0_Gy_vs._6.0_Gy", "Larger trial of the same comparison", [OTT_HEEL],
                intro="NeoRO re-read the Offenbach abstract below: 65 heels per arm, excellent/good 68% (6.0 Gy) vs 66% (3.0 Gy) at 6 months, not significant; the figures are correct.")])


# ================================================================ Osteoarthritis (new page)

MAHLER = E("Nijmegen, Netherlands (Mahler 2019; NTR4574)", "6 x 1 Gy vs sham RT for knee osteoarthritis", [
    "Randomised, double-blind, sham-controlled: 55 patients (27 LDRT, 28 sham); age 50 or over, pain 5/10 or more despite analgesics and exercise; stratified by pain under 8 vs 8 or more. LDRT 6 x 1 Gy over 2 weeks vs sham.",
    "Mahler EAM, Minten MJM, Leseman-Hoogenboom MM, Poortmans PMP, Leer JWH, Boks SS, van den Hoogen FHJ, den Broeder AA, van den Ende CHM. Effectiveness of low-dose radiation therapy on symptoms in patients with knee osteoarthritis: a randomised, double-blinded, sham-controlled trial. Ann Rheum Dis 2019;78(1):83-90. "
    + doi("10.1136/annrheumdis-2018-214104") + ", " + pm(30366945) + ".",
    "Primary endpoint, OMERACT-OARSI responders at 3 months: 12/27 (44%; 95% CI 26-63%) vs 12/28 (43%; 25-61%); difference 2% (95% CI printed as \"25% to 28%\", presumably -25% to 28%); adjusted OR 1.1 (0.4-3.2). No differences in pain, function or inflammation (ultrasound, MRI, serum markers).",
    "Conclusion: \"no substantial beneficial effect on symptoms and inflammatory signs of LDRT in patients knee OA.\"",
], read=[("abstract (Institut Curie)", "https://institut-curie.org/publications/effectiveness-low-dose-radiation-therapy-symptoms-patients-knee-osteoarthritis-randomised-double"),
         ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/30366945")],
   tags=["Randomised, sham-controlled", "Abstract only"])

MINTEN18 = E("Nijmegen, Netherlands (Minten 2018)", "6 x 1 Gy vs sham RT for hand osteoarthritis", [
    "Randomised 1:1, blinded, sham-controlled: 56 patients with hand OA, age 50 or over, pain 5/10 or more refractory to conservative therapy. LDRT 6 x 1 Gy over 2 weeks vs 6 x 0 Gy.",
    "Minten MJM et al. Lack of beneficial effects of low-dose radiation therapy on hand osteoarthritis symptoms and inflammation: a randomised, blinded, sham-controlled trial. Osteoarthritis Cartilage 2018;26(10):1283-1290. "
    + doi("10.1016/j.joca.2018.06.010") + ", " + pm(30231990) + ".",
    "Primary endpoint, OMERACT-OARSI responders at 3 months: 8 (29%) vs 10 (36%); difference -7% (95% CI -31% to 17%). Inflammatory measures (ESR, CRP, ultrasound effusion, synovial thickening, power Doppler): small, not significant differences.",
    "Conclusion: \"We were unable to demonstrate a substantial beneficial effect of LDRT on symptoms and inflammation\"; an effect larger than 20% is very unlikely.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-30231990")], tags=["Randomised, sham-controlled", "Abstract only"])

VANDENENDE = E("Nijmegen, long-term follow-up (van den Ende 2020)", "both Dutch sham-controlled trials at 6 and 12 months", [
    "Follow-up of the knee (n=55) and hand (n=56) trials above.",
    "van den Ende CHM, Minten MJM, Leseman-Hoogenboom MM, van den Hoogen FHJ, den Broeder AA, Mahler EAM, Poortmans PM. Long-term efficacy of low-dose radiation therapy on symptoms in patients with knee and hand osteoarthritis: follow-up results of two parallel randomised, sham-controlled trials. Lancet Rheumatol 2020;2(1):e42-e49. "
    + doi("10.1016/S2665-9913(19)30096-7") + ", " + pm(38258275) + ".",
    ("Responders, LDRT vs sham (as given in a news report):", [
        "Knee, 6 months: 41% vs 35%, difference 7% (95% CI -20 to 33), OR 1.34 (0.41-4.42). 12 months: 52% vs 44%, difference 8% (-19 to 35), OR 1.41 (0.45-4.48).",
        "Hand, 6 months: 28% vs 31%, OR 0.57 (0.18-1.81); the report gives the difference as \"12% (-38 to 13)\", which does not match the response rates. 12 months: 31% vs 27%, difference 4% (-20 to 29), OR 1.23 (0.37-4.12).",
    ]),
    "Serious adverse events: 3 in the knee sham group and 2 in the hand LDRT group, none related to the intervention.",
], read=[("news report (HCPLive)", "https://hcplive.com/view/low-dose-radiation-therapy-knee-hand-osteoarthritis-questioned"),
         ("bibliographic record (Institut Curie)", "https://institut-curie.org/publications/long-term-efficacy-low-dose-radiation-therapy-symptoms-patients-knee-and-hand-osteoarthritis-follow")],
   tags=["Randomised, sham-controlled", "News report only"])

LORD = E("LoRD-KNeA (Korea, 3 centres; NCT05562271)", "3 Gy vs 0.3 Gy vs sham RT for knee osteoarthritis", [
    "Multicentre, patient-blinded, sham-controlled, three arms; 114 patients: sham n=39, 0.3 Gy (6 x 0.05 Gy) n=37, 3 Gy (6 x 0.5 Gy) n=38; twice weekly to the most symptomatic knee. Age 50-85, primary knee OA (mild to moderate according to the press release), walking VAS 50-90 mm; rescue analgesia acetaminophen only. Protocol: Kim BH et al. BMJ Open 2023;13(2):e069691 (" + pm(36764712) + "). Presented at ASTRO 2025 (LBA 06).",
    "Kim BH, Ro DH, Wang JH, Lee DH, Shin K, Kim MJ, et al. Single course low-dose radiation therapy in knee osteoarthritis (LoRD-KNeA): a randomized controlled trial. BMC Med 2026 (online 2 October 2026). " + doi("10.1186/s12916-026-05287-9") + ". Volume, article number and PMID not read.",
    ("Outcomes (as given in a secondary summary of the paper):", [
        "Primary endpoint, OMERACT-OARSI responders at 4 months: 3 Gy 70.3% vs sham 41.7% (p=0.021); 0.3 Gy 58.3% vs 41.7% (p=0.168). The ASTRO 2025 press release gave 70% vs 42% (p=0.014) and p=0.157 for 0.3 Gy.",
        "8 months: 3 Gy 76.5% vs sham 45.5% (p=0.013). 12 months: 66.7% vs 50.0%, not significant.",
        "No significant differences in WOMAC subscales, patient global assessment, ESR/CRP or MRI. Composite WOMAC improvement at 4 months 56.8% vs 30.6% (p=0.024; press release).",
    ]),
    "Toxicity: no treatment-related toxicity.",
    "Conclusion: a single course of 3 Gy improved the short-term responder rate compared with sham; 0.3 Gy did not; the effect was not significant at 12 months; the placebo response was about 40%.",
], read=[("secondary summary (2 Minute Medicine)", "https://www.2minutemedicine.com/low-dose-radiotherapy-may-be-effective-as-a-short-term-therapeutic-option-in-knee-osteoarthritis/"),
         ("ASTRO press release (EurekAlert)", "https://www.eurekalert.org/news-releases/1099873"),
         ("Colin 2026 review table (PDF)", COLIN_URL)],
   tags=["Randomised, sham-controlled", "Secondary source only", "Journal article not read"])

FAZILAT = E("Iran (Fazilat-Panah 2025)", "6 x 0.5 Gy vs sham RT for knee osteoarthritis", [
    "Double-blind, sham-controlled: 60 patients (30 vs 30); 6 x 0.5 Gy (3 Gy) daily vs 6 x 0 Gy. Follow-up 6 months.",
    "Fazilat-Panah D, Javadinia SA, Shabestani Monfared A, Attarian F, Babaei M, Yousefghahari B, et al. Effects of low dose rate radiotherapy on pain relief, performance score, and quality of life in patients with knee osteoarthritis; a double-blind sham-controlled randomized clinical trial. Int J Radiat Biol 2025;101(5):541-548. "
    + doi("10.1080/09553002.2025.2473975") + ", " + pm(40043233) + ".",
    "Median VAS pain fell from 9 to 6 cm at 6 months with LDRT and stayed at 9 with sham; VAS and Lysholm scores differed between groups from month 1 to month 6. No adverse effects reported.",
    "The Colin 2026 review notes repeated monthly rank comparisons rather than prespecified longitudinal estimates, and very high baseline pain.",
], read=[("Colin 2026 review (PDF)", COLIN_URL), ("RACGP AJGP 2026 review", RACGP_URL)],
   tags=["Randomised, sham-controlled", "Secondary source only"])

ARTHRORAD = E("ArthroRad (DEGRO \"Benign diseases\" working group, Germany; DRKS00011870)", "3.0 Gy vs 0.3 Gy for painful knee or hand osteoarthritis", [
    "Randomised, single-blind (patient), multicentre, randomised per joint: hand/finger or knee OA with pain for more than 3 months; 244 joints in 133 patients, 229 joints randomised (117 standard, 112 experimental). 3.0 Gy (6 x 0.5 Gy twice weekly) vs 0.3 Gy (6 x 0.05 Gy twice weekly), 6 MV linac. Planned 135 per arm; closed early for slow accrual (underpowered). Mean follow-up 12.5 months.",
    "3-month report: Niewald M, Müller LN, Hautmann MG, Dzierma Y, Melchior P, Gräber S, Rübe C, Fleckenstein J. Strahlenther Onkol 2022;198:370-377. " + doi("10.1007/s00066-021-01866-2") + ", " + pm(34724085) + ". "
    "Final report: Niewald M, Moumeniahangar S, Müller LN, Hautmann MG, Dzierma Y, Fleckenstein J, Gräber S, Rübe C, Hecht M, Melchior P. ArthroRad trial: randomized multicenter single-blinded trial on the effect of low-dose radiotherapy for painful osteoarthritis -- final results after 12-month follow-up. Strahlenther Onkol 2024;200(2):134-142. "
    + doi("10.1007/s00066-023-02152-z") + ", " + pm(37815599) + ".",
    ("Outcomes (3.0 Gy vs 0.3 Gy):", [
        "3 months (2022 report): VAS change -18.9 vs -15.8 (p=0.49); KOOS-PS -5.5 vs -4.9 (p=0.85); SF-SACRAH -5.7 vs -4.4 (p=0.66); responders (VAS improvement of 30 or more) 42% vs 40%.",
        "3-month pain response (final report): marked improvement 41% vs 44%; improved 20% vs 21%; stable 18% vs 8%; worse 21% vs 27%.",
        "12 months: mean VAS change -19.5 vs -16.2 (p=0.641); SF-SACRAH -7.5 vs -6.6 (not significant); SF-12 mental (doctor) p=0.008 favouring 3.0 Gy (judged clinically irrelevant); knee KOOS-PS change 0.3 vs 7.2 (p=0.049).",
        "Only baseline pain predicted response (p=0.001). Re-irradiation of 72 non-responders had a marginal effect.",
    ]),
    "Toxicity: no acute side effects (2022); no side effects recorded (2024).",
    "Conclusion: no difference in analgesic effect between 3.0 and 0.3 Gy; \"Potentially, very-low-dose radiotherapy is effective as well\" (2022). The authors call for placebo-controlled and dose-finding trials.",
], read=[("2022 full text (Regensburg)", "https://epub.uni-regensburg.de/56900/1/s00066-021-01866-2.pdf"),
         ("2024 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10806033/")],
   tags=["Randomised dose comparison (closed early)"])

MAKAROVA = E("Russia (Makarova)", "low-dose RT plus drugs vs drugs alone for early knee osteoarthritis (open label, no sham)", [
    "Open-label randomised trial: 292 patients (146 LDRT 10 x 0.45 Gy = 4.5 Gy, orthovoltage, plus NSAIDs and glucosamine/chondroitin vs 146 drugs alone); mostly KL grade 0-1 (KL 0-2 in the press release), mean age about 38.",
    "Published in Russian journals as cited by Colin 2026: Diagn Radiol Radiother 2019;10(3):86-93 and 2019;(4):71-79; Acta Biomed Sci 2023;8(5):100-106; Russ Open Med J 2023;12(3):1-5. Long-term analysis presented at ASTRO 2026 (B. Koneru).",
    ("Outcomes (secondary reviews):", [
        "Median VAS at 12 months 21.2 vs 54.9 mm; less MRI progression at 36 months.",
        "10-year disability 9.5% vs 17.8% (crude HR 0.49; adjusted HR 0.24); the RACGP review gives disability-free survival 90.2% vs 79.6%.",
    ]),
    ("ASTRO 2026 press release:", [
        "Median follow-up 11.9 years; adjusted hazard of disability 67% lower with RT (no HR or CI in the release).",
        "KL 2 subgroup (n=78): disability 31% vs 61%; knee replacement 14% vs 36%. Knee replacement overall not significantly different. No cancers in the treated area.",
    ]),
    "Not blinded, and a young population with early disease; the primary papers were not read.",
], read=[("Colin 2026 review (PDF)", COLIN_URL), ("RACGP AJGP 2026 review", RACGP_URL),
         ("ASTRO 2026 press release", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2026/low-dose-radiation-therapy-may-slow-progression-of-knee-osteoarthritis,-long-term-study-indicates")],
   tags=["Randomised, open label", "Secondary source only", "News report only"])

MINTEN16 = E("Minten 2016 systematic review", "efficacy and safety of low-dose RT for osteoarthritis", [
    "7 studies, all retrospective and uncontrolled, all of weak quality (EPHPP tool). Pain improved in 25-90% and function in 29-71% of patients.",
    "Minten MJM, Mahler E, den Broeder AA, et al. The efficacy and safety of low-dose radiotherapy on pain and functioning in patients with osteoarthritis: a systematic review. Rheumatol Int 2016;36(1):133-142. " + doi("10.1007/s00296-015-3337-7") + ", " + pm(26747050) + ".",
    "Conclusion: \"insufficient evidence for efficacy or to confirm the safety\"; the authors called for a sham-controlled randomised trial (the same group then ran the Dutch sham-controlled trials above).",
], read=[("abstract (Springer)", "https://link.springer.com/10.1007/s00296-015-3337-7")], tags=["Systematic review of non-randomised studies", "Abstract only"])

VA_OA = E("VA Evidence Synthesis Program (Jutkowitz 2024)", "osteoarthritis part of a systematic review of RT for benign conditions", [
    "2 RCTs, 3 single-arm studies and 1 systematic review (about 3,574 patients). The RCTs found no difference from sham in pain, function, stiffness, global assessment or quality of life; side effects were comparable to sham; certainty was not assessed. Full entry on " + GUIDE + ".",
], read=[("executive summary (PDF)", VA_URL)], tags=["Systematic review", "Executive summary only"])

DONAUBAUER = E("Erlangen (Donaubauer 2020)", "0.5 Gy vs 1.0 Gy per fraction for finger osteoarthritis", [
    "Retrospective, 483 patients. Best improvement median about 50% with 0.5 Gy vs about 30% with 1.0 Gy (p=0.031), not significant on multivariate analysis (OR 1.642, 95% CI 0.650-3.985).",
    "Donaubauer AJ et al. Int J Mol Sci 2020;21(16):5854. " + pm(32824064) + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7461565")], tags=["Retrospective (not level 1)"])

DEGRO_OA = G("top", "DEGRO S2e v3.0 (2022): osteoarthritis", [
    ("Gonarthrosis (knee)", "\"Radiotherapy can be performed, if indicated.\" 0.5-1.0 Gy per fraction to 3.0-6.0 Gy, 2-3 times a week.", "EL 2c, grade C"),
    ("Coxarthrosis (hip)", "Same wording and dose.", "EL 4, grade C"),
    ("Small joints / hand", "0.5-1.0 Gy per fraction to 3.0-6.0 Gy, twice weekly; 0.5 Gy per fraction if symptoms under 3 months, 1 Gy if over 3 months; 6 fractions.", "EL 4, grade C"),
    ("Upper and lower ankle joint", "\"The data for this indication are limited, so that no level of evidence can be determined.\"", ""),
    ("Target volume, knee and hip", "Joint capsule, effusion, soft-tissue swelling, osteophytes and adjacent joints; block the gonads.", ""),
    ("Grading", "Grade C \"can be performed\" (level IV). Knee OA was grade B in the 2015 grading (GCG-BD summary, BJR 2015).", ""),
], DEGRO_SRC + " The full summary table is on " + GUIDE + ".")


def osteoarthritis():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no osteoarthritis page. It covers low-dose RT for painful osteoarthritis of the knee, hand, hip and other joints: guidelines, "
             "all sham-controlled and dose-comparison randomised trials, systematic reviews and meta-analyses, and ongoing trials. Enthesopathies and bursitis are on " + PERI + "; plantar fasciitis on " + HEEL + "; general guidelines on " + GUIDE + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Sham-controlled trials disagree.</b> Two small Dutch trials (6 x 1 Gy, about 55 patients each) found no benefit over sham in knee or hand OA at 3 or 12 months. LoRD-KNeA (Korea, 114 patients) found more responders with 3 Gy than with sham at 4 and 8 months (70.3% vs 41.7%) but not at 12 months, and no benefit with 0.3 Gy (read only in secondary sources). A small Iranian trial (60 patients) also reported benefit (secondary sources). Responder rates with sham were 36-43% in these trials.</li>
<li><b>Dose:</b> ArthroRad (229 joints) found no difference between 3.0 and 0.3 Gy.</li>
<li><b>Open-label data:</b> a Russian trial in young patients with early knee OA reported less pain and less disability at 10 years with RT added to drugs (secondary sources and a press release only).</li>
<li><b>Reviews:</b> a 2016 systematic review found only weak uncontrolled studies; a 2025 meta-analysis of 33 mostly uncontrolled studies found response rates of about 60-85% with no difference between kV and MV; the VA 2024 review found no benefit over sham in the RCTs.</li>
<li><b>Guidelines:</b> DEGRO grade C for knee, hip and small joints; the ARS (2025) rates bilateral knee OA in an older patient \"usually appropriate\" and most other joints \"may be appropriate\"; RCR 2023 does not cover OA.</li>
<li>Several sham-controlled trials are recruiting (see <i>Ongoing trials</i>).</li>
</ul>""")
    hammadeh = HTML("top", "<p><b>Hammadeh 2025 meta-analysis (not read).</b> Hammadeh BM, Aldalati AY, Al Matairi A, et al. Efficacy, safety, and pain management of low-dose radiation therapy in osteoarthritis: a comprehensive systematic review and meta-analysis. Rheumatol Int 2025;45(9):210 ("
                    + pm(40888940) + "). NeoRO could not read its pooled estimates. The Colin 2026 review states only that its conclusions were broadly similar to the sham-controlled evidence, and notes discrepancies in the reported study characteristics and possible overlap of trial populations ("
                    + a(COLIN_URL, "Colin 2026, PDF") + ").</p>")
    ongoing = HTML("top", "<p>Registered trials without results (December 2026), as listed in the Colin 2026 review (" + a(COLIN_URL, "PDF") + "):</p><ul>"
                   "<li><b>Radio-KO</b> (NCT06887829): knee OA, 6 x 0.5 Gy vs sham.</li>"
                   "<li><b>NCT07217405</b>: hand OA, 6 x 0.5 Gy vs corticosteroid injection, open label.</li>"
                   "<li><b>IMMO-LDRT02</b> (NCT05887284): OA of the hand, elbow, shoulder, knee or foot, 6 x 0.5 Gy vs sham, double-blind.</li>"
                   "<li><b>KORT</b> (Germany): planned sham-controlled phase III trial in knee OA; protocol Müller JA et al., Osteoarthr Cartil Open 2026 (" + pm(41859527) + "; title only read).</li>"
                   "<li><b>NCT07886697</b>: registry title only seen.</li></ul>")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', DEGRO_OA, ARS_OA,
        '<h2 id="Sham_controlled">Sham-controlled randomised trials</h2>',
        S("top", "Knee and hand OA vs sham", [MAHLER, MINTEN18, VANDENENDE, LORD, FAZILAT]),
        '<h2 id="Dose">Dose-comparison randomised trial</h2>',
        S("top", "", [ARTHRORAD], intro="LoRD-KNeA (above) also tested 0.3 Gy, against sham."),
        '<h2 id="Open_label">Open-label randomised trial</h2>',
        S("top", "", [MAKAROVA]),
        '<h2 id="Reviews">Systematic reviews and meta-analyses</h2>',
        S("top", "", [KIM, MINTEN16, VA_OA]), hammadeh,
        '<h2 id="Context">Non-randomised context</h2>',
        S("top", "", [MICKE18, DONAUBAUER], intro="Given as context only; not level 1 evidence."),
        '<h2 id="Ongoing">Ongoing trials</h2>', ongoing,
    ]
    write_page("Benign/Osteoarthritis", "Radiation Oncology/Benign/Osteoarthritis",
               "New NeoRO page: low-dose RT for osteoarthritis. DEGRO 2022 (grade C) and ARS 2025 criteria; sham-controlled RCTs (Mahler 2019, Minten 2018, van den Ende 2020, LoRD-KNeA 2026, Fazilat-Panah 2025); ArthroRad 3.0 vs 0.3 Gy; Makarova open-label RCT; Kim 2025 and Minten 2016 reviews, VA 2024; ongoing trials",
               D, parts)


# ================================================================ Periarticular disorders (new page)

OTT_SHOULDER = E("Erlangen Dose Optimization (EDO) trial, painful shoulder (Ott 2014)", "0.5 Gy vs 1.0 Gy per fraction (3.0 vs 6.0 Gy) for benign painful shoulder syndrome", [
    "Prospective randomised trial, enrolment February 2006 to February 2010: 312 evaluable patients. Orthovoltage, 6 fractions over 3 weeks of 0.5 Gy or 1.0 Gy; a second course if relief was insufficient at 6 weeks.",
    "Ott O, Hertel S, Gaipl US, Frey B, Schmidt M, Fietkau R. The Erlangen Dose Optimization Trial for radiotherapy of benign painful shoulder syndrome: long-term results. Strahlenther Onkol 2014;190:394-398. " + doi("10.1007/s00066-013-0520-1") + ", " + pm(24638241)
    + ". Median follow-up 35 months (11-57). Initial results: Strahlenther Onkol 2012 (" + doi("10.1007/s00066-012-0237-6") + ", not read).",
    ("Outcomes (0.5 Gy vs 1.0 Gy):", [
        "Overall response: early 83%, delayed 85%, long term 82%.",
        "Mean VAS: baseline 56.8 vs 53.2; early 38.2 vs 34.0 (p=0.19); delayed 33.0 vs 23.7 (p=0.04); long term 27.9 vs 32.1 (p=0.25).",
        "Comprehensive pain score: delayed 5.3 vs 4.1 (p=0.05); long term 4.0 vs 5.3 (p=0.05). Long-term response quality p=0.28.",
    ]),
    "Conclusion: low-dose RT is effective; the total dose per series should not exceed 3.0 Gy.",
], read=[("abstract (Springer)", "https://link.springer.com/article/10.1007/s00066-013-0520-1")], tags=["Randomised dose comparison", "Abstract only"])

OTT_ELBOW = E("Erlangen Dose Optimization (EDO) trial, painful elbow (Ott 2014)", "0.5 Gy vs 1.0 Gy per fraction (3.0 vs 6.0 Gy) for benign painful elbow syndrome (epicondylitis)", [
    "Prospective randomised trial, enrolment February 2006 to February 2010: 216 treated, 199 evaluable. Orthovoltage, 6 fractions over 3 weeks; a second course if relief was insufficient at 6 weeks.",
    "Ott OJ, Hertel S, Gaipl US, Frey B, Schmidt M, Fietkau R. The Erlangen Dose Optimization trial for low-dose radiotherapy of benign painful elbow syndrome: long-term results. Strahlenther Onkol 2014 (issue 3; volume and pages not shown). " + doi("10.1007/s00066-013-0504-1")
    + ". Median follow-up 35 months (9-57). Initial results: Strahlenther Onkol 2012 (" + doi("10.1007/s00066-012-0179-z") + ", " + pm(22918610) + ", not read).",
    ("Outcomes (0.5 Gy vs 1.0 Gy):", [
        "Overall response: early 80%, delayed 90%, long term 94%.",
        "Mean VAS: before RT 59.6 vs 55.7; early 32.1 vs 34.4 (p=0.26); delayed 27.0 vs 23.5 (p=0.82); long term 10.7 vs 21.5 (p=0.12).",
        "Comprehensive pain score, long term, 1.5 vs 2.4 (p=0.27); long-term response quality p=0.28.",
    ]),
    "Conclusion: \"Low-dose radiotherapy is an effective treatment for the management of benign painful elbow syndrome\"; the total dose per series should not exceed 3.0 Gy.",
], read=[("abstract (Springer Medicine)", "https://www.springermedicine.com/the-erlangen-dose-optimization-trial-for-low-dose-radiotherapy-o/20545150")], tags=["Randomised dose comparison", "Abstract only"])

OTT_ACHILLES = E("Erlangen Dose Optimization (EDO) trial, achillodynia (Ott 2015)", "0.5 Gy vs 1.0 Gy per fraction (3.0 vs 6.0 Gy) for benign achillodynia", [
    "Prospective randomised trial, enrolment February 2006 to February 2010: 112 evaluable patients. Orthovoltage, 6 fractions over 3 weeks; a second course if relief was insufficient at 6 weeks.",
    "Ott O, Jeremias C, Gaipl U, Frey B, Schmidt M, Fietkau R. Radiotherapy for benign achillodynia. Long-term results of the Erlangen Dose Optimization Trial. Strahlenther Onkol 2015;191(12):979-984. " + doi("10.1007/s00066-015-0893-4") + ". Median follow-up 24 months (11-56).",
    ("Outcomes (0.5 Gy vs 1.0 Gy):", [
        "Overall response: early 84%, delayed 88%, long term 95%.",
        "Mean VAS, in the order the abstract gives them (presumably before RT, early, delayed, long term): 55.7 vs 58.2 (p=0.53); 38.0 vs 30.4 (p=0.08); 35.5 vs 30.9 (p=0.52); 11.2 vs 15.3 (p=0.16). Long-term response quality p=0.73.",
    ]),
    "Conclusion: low-dose RT is very effective; the total dose per series should not exceed 3.0 Gy.",
], read=[("abstract (FAU CRIS)", "https://cris.fau.de/publications/121500324")], tags=["Randomised dose comparison", "Abstract only"])

DEGRO_PERI = G("top", "DEGRO S2e v3.0 (2022): periarticular disorders", [
    ("Painful shoulder syndrome", "0.5-1 Gy per fraction to 3-6 Gy. Target volume: exclude lung and breast.", "EL 4, grade C"),
    ("Elbow syndrome (epicondylitis)", "0.5 Gy per fraction to 3 Gy. Target volume: the whole lateral or medial epicondyle with adjacent bony and muscular structures.", "EL 2c, grade B"),
    ("Trochanteric bursitis", "0.5-1 Gy per fraction to 3-6 Gy. Target volume: the superficial and deep gluteus maximus bursae and the gluteofemoral bursa (may extend up to 7 cm craniocaudally).", "EL 4, grade C"),
    ("Achillodynia", "Target volume: the entire painful tendon plus the calcaneal tuberosity. Achillodynia has no row in the summary table.", ""),
    ("Calcaneodynia (plantar fasciitis)", "0.5 Gy per fraction to 3 Gy; see " + HEEL + ".", "EL 1b, grade A"),
    ("2015 grading (GCG-BD summary, BJR 2015)", "Painful shoulder 2b (dose-optimisation study), B; elbow 2b, B; trochanteric bursitis 4, C. Shoulder was downgraded to EL 4, grade C in 2022.", ""),
    ("Wording", "The guideline's narrative recommendation text for these indications was not readable; grades and doses come from the summary table (Tabelle 20).", ""),
], DEGRO_SRC + " The full summary table is on " + GUIDE + ".")


def periarticular():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no page for these indications. It covers low-dose RT for painful shoulder syndrome, epicondylitis (painful elbow), "
             "Achilles tendinopathy (achillodynia) and trochanteric bursitis (greater trochanteric pain syndrome): guidelines and the Erlangen dose-optimisation randomised trials. "
             "Plantar fasciitis has its own page, " + HEEL + "; joint osteoarthritis is on " + OA + "; general guidelines on " + GUIDE + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No sham-controlled trial</b> of RT for shoulder, elbow, Achilles or trochanteric pain was found.</li>
<li><b>Dose:</b> the Erlangen Dose Optimization trials randomised 0.5 Gy vs 1.0 Gy per fraction (3.0 vs 6.0 Gy) for painful shoulder (312 patients), elbow (199) and Achilles tendon (112): long-term pain relief was the same with both doses, with overall long-term response rates of 82-95%. The authors recommend no more than 3.0 Gy per series.</li>
<li><b>Trochanteric bursitis:</b> no randomised trial; evidence is from non-randomised series.</li>
<li><b>Guidelines:</b> DEGRO grade B for epicondylitis (6 x 0.5 Gy) and grade C for shoulder and trochanteric bursitis. The ARS (2026) rates RT \"may be appropriate\" for refractory tendinosis, bursitis, lateral epicondylitis and trochanteric pain without a structural tear, and \"usually not appropriate\" first-line, in acute epicondylitis or with full-thickness tears. RCR 2023 does not cover these conditions.</li>
</ul>""")
    troch = HTML("top", "<p>NeoRO found no randomised trial for trochanteric bursitis. The DEGRO grade (EL 4, C) and the ARS ratings are in the guideline boxes above. In the prospective non-randomised Micke 2018 cohort (below), good response rose from 27.1% at the end of RT to 46.3% at follow-up.</p>")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', DEGRO_PERI, ARS_PERI,
        '<h2 id="Shoulder">Painful shoulder syndrome</h2>',
        S("top", "Randomised dose comparison", [OTT_SHOULDER]),
        '<h2 id="Epicondylitis">Epicondylitis (painful elbow syndrome)</h2>',
        S("top", "Randomised dose comparison", [OTT_ELBOW], intro="The ARS osteoarthritis panel cites this trial for favouring 0.5 Gy per fraction (see " + OA + ")."),
        '<h2 id="Achilles">Achilles tendinopathy (achillodynia)</h2>',
        S("top", "Randomised dose comparison", [OTT_ACHILLES]),
        '<h2 id="Trochanteric_bursitis">Trochanteric bursitis</h2>', troch,
        '<h2 id="Context">Reviews and non-randomised context</h2>',
        S("top", "", [MICKE18],
          intro="The kV vs MV meta-analysis of degenerative musculoskeletal disease (Kim 2025, on " + OA + ") includes shoulder and elbow sites. The VA 2024 systematic review did not cover epicondylitis or the shoulder. The Erlangen calcaneodynia trial (457 patients) is on " + HEEL + "."),
    ]
    write_page("Benign/Periarticular_disorders", "Radiation Oncology/Benign/Periarticular disorders",
               "New NeoRO page: low-dose RT for painful shoulder, epicondylitis, Achilles tendinopathy and trochanteric bursitis. DEGRO 2022 grades and ARS 2026 criteria; Erlangen dose-optimisation RCTs (shoulder 312, elbow 199, Achilles 112 patients); Micke 2018 prospective cohort",
               D, parts)


# ================================================================ Ankylosing spondylitis

def ankylosing():
    weiss = E("UK X-ray cohort, update (Weiss 1994)", "cancer mortality after X-ray treatment for ankylosing spondylitis", [
        "Cohort of 15,577 UK patients with ankylosing spondylitis diagnosed 1935-57, 14,556 of them treated with X-rays; more than half had died by 1 January 1992. Mean total body dose 2.64 Gy (from a 1-in-15 sample).",
        "Weiss HA, Darby SC, Doll R. Cancer mortality following X-ray treatment for ankylosing spondylitis. Int J Cancer 1994;59(3):327-338. " + doi("10.1002/ijc.2910590307") + ", " + pm(7927937) + ".",
        "Overall cancer mortality relative to national rates: RR 1.30 in irradiated vs 0.79 in unirradiated patients. Leukaemia significantly raised, with the relative risk falling with time. All neoplasms other than leukaemia: excess relative risk 0.18 per Gy 5-24.9 years after treatment and 0.11 per Gy beyond 25 years. Colon cancer increased with a significant dose-response. The lung cancer excess had gone by 35 years. A linear model fitted no worse than a linear-quadratic one.",
    ], read=[("abstract (Scilit)", "https://scilit.com/publications/838aadc67a4a930bb3c4d70344c269c8")], tags=["Cohort study (not a trial)", "Abstract only"])
    wick = E("German radium-224 cohort (Wick 2009)", "leukaemia and other cancers after repeated injections of radium-224", [
        "1,471 patients with ankylosing spondylitis given repeated intravenous <sup>224</sup>Ra in 1948-1975 (no X-ray treatment) vs 1,324 patients with ankylosing spondylitis given neither; mean follow-up 26.3 years (exposed) and 24.6 years (controls).",
        "Wick RR, Atkinson MJ, Nekolla EA. Incidence of leukaemia and other malignant diseases following injections of the short-lived alpha-emitter 224Ra into man. Radiat Environ Biophys 2009;48:287-294. " + doi("10.1007/s00411-009-0227-y") + ".",
        "Observed vs expected (registry rates), exposed patients: all leukaemia 21 vs 6.8 (p&lt;0.001) [controls 12 vs 7.5]; myeloid leukaemia 12 vs 2.9 (p&lt;0.001) [controls 4 vs 3.1]; AML 7 vs 1.8 (p=0.003); kidney cancer 18 vs 9.1 (p&lt;0.01); thyroid cancer 4 vs 1.2 (p=0.03). The increase in leukaemia was significant compared with the controls (p&lt;0.05).",
    ], read=[("abstract (Springer)", "https://link.springer.com/doi/10.1007/s00411-009-0227-y")], tags=["Cohort study (not a trial)", "Abstract only"])
    priest = E("German radium-224 cohort, re-analysis (Priest 2020)", "lower ('typical') doses of radium-224 vs no treatment", [
        "Re-analysis of the Wick cohort archive (men only). Typical dose 5.6-11.1 MBq (about 10 weekly injections of about 1 MBq; mean about 10.1 MBq; skeletal dose about 0.4 Gy), n=820, vs 1,351 controls.",
        "Priest ND, Dauer LT, Hoel DG. Administration of lower doses of radium-224 to ankylosing spondylitis patients results in no evidence of significant overall detriment. PLoS One 2020;15(4):e0232597. " + doi("10.1371/journal.pone.0232597") + ", " + pm(32353063) + ".",
        "Typical dose vs controls: leukaemia HR 2.56 (95% CI 0.89-7.54, p=0.08); solid cancer 1.15 (0.90-1.45); non-cancer death 0.81 (0.72-0.91); all-cause death 0.88 (0.79-0.98, p=0.012). All treated men (n=1,462): leukaemia HR 3.19 (1.26-8.09, p=0.015); all-cause death 1.01 (0.93-1.11). No osteosarcoma.",
        "Limitations: controls were about 4 years older and came from different hospitals.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7192484")], tags=["Cohort re-analysis (not a trial)"])
    mck = HTML("after:Risk_of_malignancy", "<p><b>Estimated leukaemia risk.</b> The RCR working group's review (McKeown 2015, " + pm(26462717)
               + ") estimates the lifetime leukaemia risk after X-ray treatment for ankylosing spondylitis at about 0.2% (mean marrow dose 1 Gy). Full entry on " + GUIDE + ". Read at: "
               + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4984935", "full text (PMC)") + ".</p>"
               "<p><b>Verification note (Darby 1987, below).</b> The abstract gives the cohort as 14,106 patients (the wikibook rounds to 14,000), followed to 1 January 1983. It also reports a 51% excess of non-neoplastic deaths, attributed mainly to the disease, and an excess of neoplasm deaths peaking 10-12 years after RT and small after 25 years. The other figures below (28%, 3-fold, 30%) are correct. Read at: "
               + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC2002095", "abstract (PMC)") + ".</p>")
    top = HTML("top", "<p><b>NeoRO, December 2026.</b> NeoRO found no randomised trial of RT for ankylosing spondylitis; it has no row in the DEGRO 2022 summary table, and RCR 2023 does not cover it (see " + GUIDE
               + "). NeoRO added the long-term cancer data from the UK X-ray cohort and the German radium-224 cohort under <i>Risk of malignancy</i>.</p>")
    write("Benign/Ankylosing_spondylitis",
          "Ankylosing spondylitis: Weiss 1994 update of the UK X-ray cohort; Wick 2009 and Priest 2020 radium-224 cohorts; McKeown 2015 leukaemia estimate; verification of Darby 1987",
          D, [top, mck, S("after:Risk_of_malignancy", "Long-term cancer risk: cohort studies", [weiss, wick, priest])])


# ================================================================ Rheumatoid arthritis

def rheumatoid():
    hanly = E("Dublin, St Vincent's Hospital (Hanly 1986)", "total lymphoid irradiation 750 rad vs 2,000 rad for intractable rheumatoid arthritis", [
        "Randomised, double-blind: 20 patients; 750 rad (7.5 Gy) vs 2,000 rad (20 Gy). Follow-up 12 months.",
        "Hanly JG, Hassan J, Moriarty M, Barry C, Molony J, Casey E, Whelan A, Feighery C, Bresnihan B. Lymphoid irradiation in intractable rheumatoid arthritis. A double-blind, randomized study comparing 750-rad treatment with 2,000-rad treatment. Arthritis Rheum 1986;29(1):16-25. " + pm(3947414) + ".",
        "Significant improvement in 4 of 7 disease-activity measures after 750 rad and 6 of 7 after 2,000 rad. Both doses gave sustained lymphopenia, depletion of Leu-3a+ (CD4) helper T cells and reduced mitogen responses in blood, but not in synovial fluid. Transient toxicity was less frequent after 750 rad.",
        "Conclusion: \"750-rad lymphoid irradiation is as effective as, but less toxic than, that with 2,000 rads.\"",
    ], read=[("abstract (CureHunter)", "https://curehunter.com/public/pubmed3947414.do"), ("abstract (OSTI)", "https://www.osti.gov/biblio/5730767")],
       tags=["Randomised", "Abstract only"])
    harvard = E("Harvard (1981)", "fractionated total lymphoid irradiation, uncontrolled", [
        "10 patients, 3,000 rad (30 Gy) fractionated TLI: objective improvement in 8 of 10, with partial recurrence before 1 year. N Engl J Med vol 305 no 17 (1981; year not shown on the page read).",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/5920994")], tags=["Uncontrolled (not level 1)", "Abstract only"])
    note = HTML("top", "<p><b>Verification note (Stanford trial, below).</b> NeoRO re-read the Strober 1985 abstract: 26 patients were randomised after failure of gold and penicillamine, to 2,000 rad or 200 rad (the wikibook's 20 Gy vs 2 Gy), and 13 and 11 completed RT. Morning stiffness, joint tenderness and global functional score improved significantly more after 2,000 rad at 3 and 6 months; marked T-cell reduction and the toxicity listed below occurred only in the full-dose group. The summary below is correct. Read at: "
                + a("https://www.osti.gov/biblio/5555710", "abstract (OSTI)") + ".</p>")
    write("Benign/Rheumatoid_arthritis",
          "Rheumatoid arthritis: Hanly 1986 randomised trial of 750 vs 2,000 rad total lymphoid irradiation; Harvard 1981 uncontrolled series; verification of Strober 1985",
          D, [S("top", "Second randomised trial of total lymphoid irradiation (NeoRO, December 2026)", [hanly, harvard],
                intro="Rheumatoid arthritis has no row in the DEGRO 2022 summary table and is not covered by RCR 2023 (see " + GUIDE + "). The ARS 2026 periarticular criteria advise caution with low-dose RT in patients with rheumatoid arthritis (see " + PERI + ")."),
              note])


# ================================================================ Multiple sclerosis

def ms():
    wiles = E("Wiles 1994", "total lymphoid irradiation vs sham for chronic progressive multiple sclerosis", [
        "Randomised, double-blind, sham-controlled. Planned 56 patients; 27 recruited in 2.5 years (3 open), 24 randomised: 14 TLI (1,980 cGy to the lymphoid system and spleen), 10 sham after full simulation. Follow-up 2 years.",
        "Wiles CM, Omar L, Swan AV, Sawle G, Frankel J, Grunewald R, Joannides T, Jones P, Laing H, Richardson PH. Total lymphoid irradiation in multiple sclerosis. J Neurol Neurosurg Psychiatry 1994;57(2):154-163. " + doi("10.1136/jnnp.57.2.154") + ".",
        "Primary endpoint (rate of EDSS change): no significant benefit. Small significant benefits in bladder score and rate of new MRI lesions. Profound and prolonged fall in CD4 cells. More amenorrhoea and infections after TLI. 3 deaths (1 TLI, 2 sham). Post hoc risk of a false-negative result 35%.",
        "Conclusion: TLI cannot be recommended for routine treatment of chronic progressive multiple sclerosis.",
    ], read=[("abstract (Scilit)", "https://scilit.com/publications/deace96b89a6684351fbf19e6c91b1b0"), ("abstract (JNNP)", "https://jnnp.bmj.com/content/57/2/154")],
       tags=["Randomised, sham-controlled", "Abstract only"])
    cook95 = E("Cook 1995", "TLI plus low-dose prednisone, open trial", [
        "Open trial: 27 patients given TLI plus 1 year of low-dose prednisone, compared with the earlier sham and TLI-only groups. Greater lymphopenia and significantly less progression over 4 years; excluding the spleen made no difference.",
        "Cook SD et al. Combination total lymphoid irradiation and low-dose corticosteroid therapy for progressive multiple sclerosis. Acta Neurol Scand 1995;91(1):22-27.",
    ], read=[("abstract (Penn State)", "https://pure.psu.edu/en/publications/combination-total-lymphoid-irradiation-and-lowdose-corticosteroid/")], tags=["Open, non-randomised (not level 1)", "Abstract only"])
    troiano = E("Troiano 1988", "T-cell subsets in the original double-blind TLI trial", [
        "16 TLI vs 18 sham patients from Cook's original double-blind trial: the helper/suppressor T-cell ratio was higher in sham patients who worsened.",
        "Troiano R, Devereux C, Oleske J, et al. T cell subsets and disease progression after total lymphoid irradiation in chronic progressive multiple sclerosis. J Neurol Neurosurg Psychiatry 51(7):980 (1988 by volume; year not read).",
    ], read=[("abstract (JNNP)", "https://jnnp.bmj.com/content/51/7/980")], tags=["Sub-study of a randomised trial", "Abstract only"])
    note = HTML("top", "<p><b>Also:</b> a 1988 paper, \"Clinical drawbacks of total lymphoid irradiation: the cons\" (Neurology 1988;38(7 Suppl 2):38-41; authors not shown), advised against TLI for multiple sclerosis because of cost, side effects, morbidity and mortality ("
                + a("https://pesquisa.bvsalud.org/bvsiec/resource/pt/mdl-3386844", "abstract, BVS") + "). The original Cook double-blind sham-controlled trial (Lancet 1986 / Ann Neurol 1987) was not read. Multiple sclerosis has no row in the DEGRO 2022 summary table (see " + GUIDE + ").</p>"
                "<p><b>Verification note (US multi-institutional trial, below).</b> NeoRO re-read the Cook 1997 abstract (" + doi("10.1016/S0022-510X(97)00189-5") + "): 46 patients; fewer TLI patients had a sustained 1-point EDSS decline (p&lt;0.005), relapses needing IV methylprednisolone fell by 54% (p&lt;0.05), fewer gadolinium-enhancing and new T2 lesions (p=0.018); lymphocytes stayed reduced for 12 months or more; side effects mild. The summary below is correct. Read at: "
                + a("https://pure.psu.edu/en/publications/modified-total-lymphoid-irradiation-and-low-dose-corticosteroids-/", "abstract (Penn State)") + ".</p>")
    write("Benign/Multiple_sclerosis",
          "Multiple sclerosis: Wiles 1994 negative sham-controlled TLI trial; Cook 1995 open trial and Troiano 1988 sub-study; verification of Cook 1997",
          D, [S("top", "Further trials of total lymphoid irradiation (NeoRO, December 2026)", [wiles, cook95, troiano],
                intro="A second sham-controlled trial (Wiles 1994) was negative on its primary endpoint."), note])


if __name__ == "__main__":
    guidelines()
    heel()
    osteoarthritis()
    periarticular()
    ankylosing()
    rheumatoid()
    ms()
