#!/usr/bin/env python3
"""Four new NeoRO pages for the palliative section (December 2026, second pass):
Palliation/Haematological_malignancies, Palliation/Radiotherapy_with_systemic_therapy,
Palliation/Skin_and_soft_tissue and Palliation/Other_metastatic_sites (orbit, choroid, adrenal).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (second-pass notes R3 and R2). Run: python3 scripts/gen_pall_newtopics.py
"""
from neoro_lib import E, S, G, HTML, write_page, pm, doi, a, wiki

D = "2026-12-22"

# ---------------------------------------------------------------- links
BONE = wiki("Palliation/Bone_metastases", "Bone metastases")
MSCC = wiki("Palliation/Spinal_Cord_Compression", "Spinal cord compression")
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")
LUNG_T = wiki("Palliation/Lung_tumor", "Lung tumour palliation")
HEMO = wiki("Palliation/Hemostatic_radiotherapy", "Haemostatic radiotherapy")
BM_SRS = wiki("Palliation/Brain_Metastases/SRS", "Brain metastases: SRS")
HN = wiki("Head_%26_Neck/Palliation", "Head and neck palliation")
FOLL = wiki("NHL/Follicular", "Follicular lymphoma")
MALT = wiki("NHL/MALT", "MALT lymphoma")
MYEL = wiki("Multiple_myeloma", "Multiple myeloma")
SPLEEN = wiki("Spleen", "Spleen")
LEUK = wiki("Leukemia", "Leukaemia")
MF = wiki("Mycosis_fungoides", "Mycosis fungoides")
MEL_RB = wiki("Melanoma/Radiobiology", "Melanoma radiobiology")
MEL_MET = wiki("Melanoma/Metastatic", "Metastatic melanoma")
MERKEL = wiki("Merkel", "Merkel cell carcinoma")
NMSC = wiki("Skin/Nonmelanoma", "Non-melanoma skin cancer")
CHOROID = wiki("Eye/Choroidal_metastasis", "Choroidal metastasis")

HAEM = wiki("Palliation/Haematological_malignancies", "Haematological malignancies")
SYST = wiki("Palliation/Radiotherapy_with_systemic_therapy", "Radiotherapy with systemic therapy")


# ================================================================ 1. haematological malignancies

FORT14 = E("FoRT (UK, 43 centres; NCT00310167, ISRCTN65687530), first report", "4 Gy in 2 fractions vs 24 Gy in 12 fractions for follicular and marginal zone lymphoma", [
    "Randomised, unblinded, non-inferiority phase III, April 2006 - June 2011. 548 patients, 614 sites randomised 1:1 by site (299 sites 24 Gy/12, 315 sites 4 Gy/2), minimised by histology, treatment intent (radical or palliative) and centre. Follicular (86%) or marginal zone (14%) lymphoma needing radical or palliative RT; no performance status limit; earlier chemotherapy or RT elsewhere allowed. Primary endpoint: time to local progression in the irradiated volume (intention to treat). Non-inferiority margin: 4 Gy no more than 10% worse at 2 years (HR 1.37).",
    "Hoskin PJ, Kirkwood AA, Popova B, Smith P, Robinson M, Gallop-Evans E, et al. 4 Gy versus 24 Gy radiotherapy for patients with indolent lymphoma (FORT): a randomised phase 3 non-inferiority trial. Lancet Oncol 2014;15(4):457-463. "
    + pm(24572077) + ". Median follow-up 26 months (range 0.39-75.4).",
    ("Outcomes:", [
        "91 local progressions: 21 after 24 Gy, 70 after 4 Gy.",
        "4 Gy was not non-inferior: HR 3.42 (95% CI 2.09-5.55), p&lt;0.0001.",
    ]),
    "Toxicity: acute grade 3-4 events in 8/282 (3%) after 24 Gy vs 4/300 (1%) after 4 Gy; late events in 4 patients (1%) in each arm; grade 3 mucositis only after 24 Gy.",
    "Conclusion: 24 Gy in 12 fractions is the more effective schedule and the standard; 4 Gy remains a useful alternative for palliative treatment.",
], read=[("abstract (BVS/LILACS)", "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-24572077")],
   tags=["Randomised phase III", "Abstract only"])

FORT21 = E("FoRT, long-term follow-up (2021)", "4 Gy in 2 fractions vs 24 Gy in 12 fractions, same trial", [
    "Design as above (548 patients, 614 sites).",
    "Hoskin P, Popova B, Schofield O, Brammer C, Robinson M, Brunt AM, Madhavan K, et al. 4 Gy versus 24 Gy radiotherapy for follicular and marginal zone lymphoma (FoRT): long-term follow-up of a multicentre, randomised, phase 3, non-inferiority trial. Lancet Oncol 2021;22(3):332-340. "
    + doi("10.1016/S1470-2045(20)30686-0") + ". Median follow-up 73.8 months (IQR 61.9-88.0).",
    ("Outcomes (24 Gy vs 4 Gy):", [
        "117 local progression events (27 vs 90).",
        "Local progression-free survival at 2 years 94.1% (95% CI 90.6-96.4) vs 79.8% (74.8-83.9); difference -13.0% (95% CI -21.7 to -6.9), outside the 10% non-inferiority margin.",
        "At 5 years 89.9% (85.5-93.1) vs 70.4% (64.7-75.4); HR 3.46 (95% CI 2.25-5.33), p&lt;0.0001.",
        "Follicular lymphoma: 5-year 88.2% vs 67.5%, HR 3.25 (2.10-5.01), p&lt;0.0001. Marginal zone lymphoma: 5-year 100% vs 88.0%, p=0.015.",
        "Overall survival no different: HR 1.03, p=0.86; 5-year 75.1% vs 77.6%.",
    ]),
    "Toxicity: grade 2 or worse events at 12 weeks 10% vs 4% (p=0.0029), at 1 year 5% vs 2%, at 5 years 1% vs 0%. At week 12, alopecia 7% vs 2%, dry mouth 4% vs 2%, mucositis 2% vs 1%. No treatment-related deaths.",
    "Conclusion: 24 Gy in 12 fractions is the optimal dose when durable local control is the aim; low-dose RT keeps a palliative role.",
], read=[("abstract (UCL Discovery)", "https://discovery-pp.ucl.ac.uk/id/eprint/10129483"),
         ("ASCO Post summary", "https://ascopost.com/articles/2021/02-february/optimal-radiotherapy-dose-for-follicular-and-marginal-zone-lymphoma/"),
         ("ESTRO newsletter summary", "https://www.estro.org/ESTRO/media/ESTRO/About/Newsletters/Read%20it%20before/4-Gy-vs-24-Gy-RT-for-follicular-and-marginal-zone-lymphoma-(FoRT)-lng-trm-follow-up-of-a-multicentre,-randomised,-phase-III,-non-inferiority-trial.pdf")],
   tags=["Randomised phase III", "Abstract and secondary summaries"])

IMBER = E("MSKCC (Imber 2021)", "very-low-dose RT, 4 Gy (2 x 2 Gy), indolent B-cell lymphoma", [
    "Retrospective, single institution, 2005-2018: 250 patients, 299 lesions (follicular, marginal zone, low-grade NHL not otherwise specified); PET staging, involved-site RT.",
    "Imber BS, Chau KW, Lee J, et al. Excellent response to very-low-dose radiation (4 Gy) for indolent B-cell lymphomas: is 4 Gy suitable for curable patients? Blood Adv 2021;5(20):4185-4197. "
    + doi("10.1182/bloodadvances.2021004939") + ", " + pm(34529789) + ". Median follow-up 2.4 years.",
    "Overall response 90% (complete 68%, partial 22%) in 227 evaluable sites. Cumulative local progression 22% at 1 year, 25% at 2 years, 33% at 5 years; at 2 years 9% for potentially curable vs 29% for non-curable lesions. Lesions of 6 cm or more: HR 4.7 for local progression; no complete response by 6 months: HR 2.3. About 39% received further RT or systemic therapy.",
    "Conclusion: 4 Gy controls most lesions; caution for bulky (over 6 cm) disease.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8945632")], tags=["Retrospective (not level 1)"])

CERRATO = E("Torino (Cerrato 2021)", "2 x 2 Gy for marginal zone and MALT lymphoma, including palliative intent", [
    "Cerrato M, Orlandi E, Vella A, et al. Efficacy of low-dose radiotherapy (2 Gy x 2) in the treatment of marginal zone and mucosa-associated lymphoid tissue lymphomas. Br J Radiol 2021;94(1123):20210012. "
    + doi("10.1259/bjr.20210012") + ", " + pm(34111959) + ".",
    "45 patients (41 MALT), median follow-up 18 months: overall response 93% (complete 51%); 2-year local control 93%. Palliative-intent subgroup (14/45) vs curative intent: response 86% vs 97% (not significant); 2-year PFS 54% vs 85% (p&lt;0.01); local relapse 7% vs 6%. No significant toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8248200")], tags=["Retrospective (not level 1)"])

LITH = E("Lithuania (Rudzianskiene 2017; Lithuanian University of Health Sciences)", "single 8 Gy vs 30 Gy in 10 fractions for painful myeloma bone lesions", [
    "Prospective randomised trial (phase not stated), single centre, 2010-2015. 101 patients: 3 Gy x 10 (n=58) vs 8 Gy x 1 (n=43); arms unequal in size and imbalanced for age and sites (more spinal sites). Multiple myeloma (IMWG criteria) with painful bone destruction or impending fracture, KPS over 40%; solitary plasmacytoma and previous RT to the site excluded. Endpoints: pain relief, recalcification and quality of life (QLQ-C30, QLQ-MY20); no primary endpoint labelled.",
    "Rudzianskiene M, Inciura A, Gerbutavicius R, Rudzianskas V, Macas A, Simoliuniene R, Dambrauskiene R, Kiavialaitis GE, Juozaityte E. Single vs. multiple fraction regimens for palliative radiotherapy treatment of multiple myeloma: a prospective randomised study. Strahlenther Onkol 2017;193(9). "
    + doi("10.1007/s00066-017-1154-5") + ". Pain assessed at 4, 12 and 24 weeks, recalcification at 4 and 12 weeks, quality of life at 4 weeks.",
    ("Outcomes (30 Gy/10 vs 8 Gy/1):", [
        "Overall pain response 80.2% (81/101): 84.5% vs 74.4%, p=0.209. Complete response among responders 69.4% vs 68.8%, p=0.952.",
        "Median VAS pain score fell from 8 to 4 (multifraction) and from 8 to 3 (single fraction) at 4 weeks, and was 0 at 12 and 24 weeks in both arms.",
        "Recalcification 32.1% vs 35.9%, p=0.703.",
        "Quality of life improved significantly only in the multifraction arm.",
    ]),
    "Toxicity: uncommon, low grade and reversible, no difference between arms (no figures given). Re-treatment rates were not reported.",
    "Conclusion: the same analgesic and recalcification response with both schedules; the authors suggest the multifraction schedule where improving quality of life matters.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5570777/"),
         ("Springer Medicine", "https://www.springermedicine.com/single-vs-multiple-fraction-regimens-for-palliative-radiotherapy/20546404")],
   tags=["Small randomised trial", "Phase not stated"])

SONG = E("Korea (Song 2011)", "dose-response for extramedullary leukaemic lesions (chloroma)", [
    "Retrospective: 24 patients, 42 lesions with follow-up imaging (AML 75%, ALL 21%); median 20 Gy (range 18-40.8) at about 2 Gy per fraction.",
    "Song JH, Son SH, Lee JH, Chung SM, Jang HS, Choi BO. Defining the optimal dose of radiation in leukemic patients with extramedullary lesions. BMC Cancer 2011;11:428. " + doi("10.1186/1471-2407-11-428") + ".",
    "Overall response 76.2% (complete 35.7%, partial 40.5%); pain relieved at 85.7% of sites. Response 94.1% (16/17) with more than 25 Gy vs 64.0% (16/25) with less than 25 Gy, p=0.031. Median survival 11.5 months.",
    "Conclusion: 20 Gy or more may suffice for palliation; more than 25 Gy may improve response (hypothesis-generating).",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3196724/")], tags=["Retrospective (not level 1)"])

ZAORSKY = E("Zaorsky 2017 systematic review", "splenic irradiation for symptomatic splenomegaly", [
    "Systematic review and meta-analysis (PRISMA), MEDLINE 1960-2016: 27 studies, all retrospective series and case reports; 486 patients, 766 courses, mostly CLL and myeloproliferative disorders. No randomised trial exists.",
    "Zaorsky NG, Williams GR, Barta SK, Esnaola NF, Kropf PL, Hayes SB, Meyer JE. Splenic irradiation for splenomegaly: a systematic review. Cancer Treat Rev 2017;53:47-52. "
    + doi("10.1016/j.ctrv.2016.11.016") + ", " + pm(28063304) + ".",
    ("Findings:", [
        "Commonest schedule 10 Gy in 1 Gy fractions over 2 weeks.",
        "Partial or complete response (symptoms or blood counts) 85-90% (median partial response 88%); spleen size reduced in 72% of courses, pain relieved in 59%, cytopenia improved in 78%.",
        "27% re-treated (83/309), about 30% of them within 6-12 months.",
        "No correlation of BED with response duration, pain relief, spleen size reduction or cytopenia improvement (r<sup>2</sup> below 0.4); the authors suggest that doses as low as 5 Gy in 5 fractions may be as effective (not directly tested).",
    ]),
    "Toxicity: grade 3-4 events in 22% of courses per the abstract (18.5%, 142/766, in the main text), mainly leukopenia and infection; grade 5 in 0.7% (5 courses; haemorrhage or sepsis related to cytopenia, attributed to the underlying disease).",
    "Conclusion: splenic irradiation is generally safe and effective for symptomatic splenomegaly.",
], read=[("full text, author manuscript (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7537354"),
         ("Houston Methodist record", "https://scholars.houstonmethodist.org/en/publications/splenic-irradiation-for-splenomegaly-a-systematic-review/")],
   tags=["Systematic review of non-randomised series"])

ILROG20 = G("top", "ILROG 2020: emergency (COVID-19) schedules for haematological malignancies, palliative settings", [
    ("Status", "Emergency schedules written for the COVID-19 pandemic only. The authors stress that hypofractionation has not been tested in randomised trials for curative treatment of haematological cancers, and that RT may be delayed for stable low-grade lymphoma treated palliatively. Each line gives the standard schedule, then the emergency option.", ""),
    ("Indolent lymphoma, symptomatic palliation", "Standard 4 Gy in 2 fractions; emergency 4 Gy in 1 fraction (20 Gy in 5 if there is spinal cord compression).", ""),
    ("Indolent lymphoma, limited stage", "Standard 24 Gy in 12 fractions; emergency 4 Gy in 1 fraction, reassessed at 2-3 months, then 20 Gy in 5 fractions if the response is not sufficient.", ""),
    ("Aggressive NHL, symptomatic palliation", "25 Gy in 5 fractions if life expectancy is 3 months or more; 8 Gy in 1 fraction if less than 3 months. Chemorefractory aggressive NHL: 30 Gy in 6 fractions (standard 40-50 Gy in 20-25).", ""),
    ("Myeloma", "Symptomatic myeloma: 8 Gy in 1 fraction without cord compression, 20 Gy in 5 fractions with cord compression. Solitary plasmacytoma: 30 Gy in 6 fractions (outside the spine and head and neck) or 36 Gy in 12 fractions (spine, head and neck).", ""),
    ("Leukaemia and chloroma", "Cranial leptomeningeal disease 8 Gy in 2 fractions; focal spinal leptomeningeal disease, or symptomatic chloroma outside the CNS, 12 Gy in 3 fractions.", ""),
    ("Cutaneous T-cell lymphoma and mycosis fungoides (including total skin electron beam)", "8-12 Gy in 2-3 weekly fractions of 4 Gy (standard 10-12 Gy in 6-10 fractions).", ""),
], "From: Yahalom J, Dabaja BS, Ricardi U, Ng A, Mikhaeel NG, Vogelius IR, Illidge T, Qi S, Wirth A, Specht L; ILROG. ILROG emergency guidelines for radiation therapy of hematological malignancies during the COVID-19 pandemic. Blood 2020;135(21):1829-1832 ("
   + doi("10.1182/blood.2020006028") + ", " + pm(32275740) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7243146/", "full text (PMC)") + "; "
   + a("https://iris.unito.it/retrieve/handle/2318/1795631/975445/Blood2020.pdf", "full text (University of Turin)") + ". Table 1 summarised in NeoRO's words; the guideline gives no grades.")

ILROG18_MM = G("top", "ILROG 2018: solitary plasmacytoma and multiple myeloma", [
    ("Method", "Literature review and international consensus panel; ICRU volume definitions, with volumes, doses and case scenarios in the full text.", ""),
    ("Solitary plasmacytoma", "Definitive RT is the standard: long-term local control in bone, and potentially curative for extramedullary disease.", ""),
    ("Multiple myeloma", "Palliative RT has a supportive role alongside modern systemic therapy.", ""),
    ("Palliative doses (secondary source)", "As summarised by Elhammali et al. (Haematologica 2020;105(7):e355-e357, " + doi("10.3324/haematol.2019.235804") + ", " + pm(31919088)
     + "): painful bone lesions 8 Gy in 1 fraction, 20 Gy in 5 fractions, or 20-30 Gy in 10-20 fractions; 30 Gy in 10-15 fractions for bulky masses or spinal cord compression when durable control is wanted. Not checked against the guideline itself.", ""),
], "From: Tsang RW, Campbell BA, Goda JS, Kelsey CR, Kirova YM, Parikh RR, Ng AK, Ricardi U, Suh CO, Mauch PM, Specht L, Yahalom J. Radiation therapy for solitary plasmacytoma and multiple myeloma: guidelines from the International Lymphoma Radiation Oncology Group. Int J Radiat Oncol Biol Phys 2018;101(4):794-808 ("
   + doi("10.1016/j.ijrobp.2018.05.009") + ", " + pm(29976492) + "). Read at: " + a("https://researchprofiles.ku.dk/da/publications/radiation-therapy-for-solitary-plasmacytoma-and-multiple-myeloma-/", "abstract (University of Copenhagen)") + "; "
   + a("https://iris.unito.it/handle/2318/1670997", "abstract (University of Turin)") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7327656", "Elhammali 2020 (PMC)")
   + ". Summarised in NeoRO's words. Abstract only: the full text was not readable, and the palliative doses come from a secondary source.")

ILROG18_CHL = G("top", "ILROG 2018: extramedullary leukaemia and chloroma", [
    ("Content", "Reviews the role of RT for extramedullary manifestations of leukaemia. The dose recommendations were not read. For comparison, the ILROG 2020 emergency guideline above lists 12 Gy in 3 fractions for symptomatic chloroma outside the CNS.", ""),
], "From: Bakst RL, Dabaja BS, Specht LK, Yahalom J. Use of radiation in extramedullary leukemia/chloroma: guidelines from the International Lymphoma Radiation Oncology Group. Int J Radiat Oncol Biol Phys 2018;102(2):314-319 ("
   + doi("10.1016/j.ijrobp.2018.05.045") + ", " + pm(30191865) + "). Read at: " + a("https://synapse.mskcc.org/synapse/works/131738", "abstract (MSKCC Synapse)")
   + ". Summarised in NeoRO's words. Abstract only.")


def haematological():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no palliative page for haematological cancers. It brings together the evidence on palliative RT for lymphoma, multiple myeloma, extramedullary leukaemia (chloroma), "
             "cutaneous T-cell lymphoma and symptomatic splenomegaly: the ILROG guidelines, the randomised trials (FoRT and a small myeloma trial), one systematic review, and a few retrospective series given only as context. "
             "Curative treatment is on the disease pages, for example " + FOLL + ", " + MYEL + " and " + MF + "; general dose-fractionation trials for bone pain are on " + BONE + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Indolent lymphoma:</b> in the FoRT phase III trial, 4 Gy in 2 fractions was not non-inferior to 24 Gy in 12 for local control (5-year local PFS 70.4% vs 89.9%, HR 3.46), with no difference in survival; the authors keep 4 Gy as a palliative option. Retrospective series of 2 x 2 Gy report response rates of about 90% (see <i>Lymphoma</i>).</li>
<li><b>Myeloma:</b> one small randomised trial (101 patients) found similar pain relief with a single 8 Gy and 30 Gy in 10 fractions (74.4% vs 84.5%, p=0.209), with quality of life improving only after 30 Gy (see <i>Multiple myeloma</i>). No meta-analysis exists.</li>
<li><b>Guidelines:</b> ILROG (2020) lists short palliative schedules for lymphoma, myeloma, chloroma and cutaneous T-cell lymphoma, written as pandemic emergency options; the ILROG 2018 myeloma and chloroma guidelines were read only as abstracts (see <i>Guidelines</i>).</li>
<li><b>Chloroma and splenomegaly:</b> evidence is retrospective only. A systematic review of splenic irradiation (27 studies, no trials) reports responses in 85-90% of courses, grade 3-4 toxicity (mainly low blood counts) in 18.5-22%, and no dose-response (see <i>Leukaemia and chloroma</i> and <i>Spleen</i>).</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', ILROG20, ILROG18_MM, ILROG18_CHL,
        '<h2 id="Lymphoma">Lymphoma</h2>',
        S("top", "Randomised trial: indolent lymphoma", [FORT14, FORT21],
          intro="FoRT included both radical and palliative treatment; the wikibook's " + FOLL + " page lists it too."),
        S("top", "Non-randomised context: very-low-dose RT", [IMBER, CERRATO],
          intro="Retrospective series, given as context only. MALT lymphoma is on " + MALT + "."),
        '<h2 id="Myeloma">Multiple myeloma</h2>',
        S("top", "Randomised trial", [LITH],
          intro="The only randomised comparison of palliative doses in myeloma that NeoRO found. For spinal cord compression from myeloma, see " + MSCC + "."),
        '<h2 id="Leukaemia">Leukaemia and chloroma</h2>',
        S("top", "Non-randomised context", [SONG],
          intro="No randomised trial exists; the ILROG doses are in the guideline boxes above. See also " + LEUK + "."),
        '<h2 id="Spleen">Splenic irradiation</h2>',
        S("top", "", [ZAORSKY], intro="See also the wikibook's " + SPLEEN + " page."),
    ]
    write_page("Palliation/Haematological_malignancies", "Radiation Oncology/Palliation/Haematological malignancies",
               "New NeoRO page: palliative RT in haematological malignancies. FoRT 2014 and 2021 (4 Gy vs 24 Gy), Lithuanian myeloma RCT (8 Gy/1 vs 30 Gy/10); ILROG 2020 emergency schedules, ILROG 2018 myeloma and chloroma guidelines (abstracts); Zaorsky 2017 splenic irradiation review; retrospective context (Imber 2021, Cerrato 2021, Song 2011)",
               D, parts)


# ================================================================ 2. RT with systemic therapy

SHA = E("Sha 2020 meta-analysis", "toxicity of immune checkpoint inhibitors plus RT vs checkpoint inhibitors alone", [
    "Systematic review and meta-analysis (PRISMA; MEDLINE and NCCN): 51 studies, 15,398 patients; 35 studies of checkpoint inhibitors alone (13,956) and 16 of checkpoint inhibitors plus RT (1,442), compared across studies. Primary outcome grade 3 or worse toxicity; DerSimonian-Laird random effects.",
    "Sha CM, Lehrer EJ, Hwang C, Trifiletti DM, Mackley HB, Drabick JJ, Zaorsky NG. Toxicity in combination immune checkpoint inhibitor and radiation therapy: a systematic review and meta-analysis. Radiother Oncol 2020;151:141-148. "
    + doi("10.1016/j.radonc.2020.07.035") + ", " + pm(32717359) + ".",
    ("Findings:", [
        "Grade 3-4 toxicity 16.3% (95% CI 11.1-22.3) with RT vs 22.3% (18.1-26.9) without: comparable.",
        "Grade 5 toxicity 1.9% vs 1.1%.",
        "No significant difference by timing of RT or irradiated site; anti-CTLA-4 agents and melanoma were associated with more toxicity. Heterogeneity was significant; no publication bias.",
    ]),
    "Conclusion: comparable grade 3-4 toxicity (in CNS melanoma metastases, NSCLC and prostate cancer); the combination is considered safe for further trials.",
], read=[("abstract (Penn State)", "https://pure.psu.edu/en/publications/toxicity-in-combination-immune-checkpoint-inhibitor-and-radiation/")],
   tags=["Meta-analysis of mostly non-randomised cohorts", "Abstract only"])

WU = E("Wu 2023 meta-analysis (NSCLC)", "RT or chemoradiotherapy plus checkpoint inhibitors: safety and efficacy", [
    "25 trials (24 non-randomised, 1 randomised), 1,645 patients with stage II-IV NSCLC; pooled single-arm rates.",
    "Wu J, Ni T, Deng R, et al. Safety and efficacy of radiotherapy/chemoradiotherapy combined with immune checkpoint inhibitors for non-small cell lung cancer: a systematic review and meta-analysis. Front Immunol 2023 (published 13 March 2023). "
    + doi("10.3389/fimmu.2023.1065510") + ".",
    ("Findings:", [
        "Grade 3-5 adverse events 30.18% (95% CI 10.04-50.33); grade 5 2.03% (0.03-4.04).",
        "Pneumonitis any grade 28.53% (19.22-38.88), grade 3 or worse 5.82% (3.75-8.32). Any-grade pneumonitis 33.70% with 60 Gy or more vs 15.98% below 60 Gy, and 29.92% with conventional RT vs 12.79% with SBRT (no formal test reported).",
        "Stage IV: 1-year overall survival 50%, 2-year 25%.",
    ]),
    "Conclusion: adding checkpoint inhibitors to RT or chemoradiotherapy appears safe and feasible; heterogeneity was high.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10040597")], tags=["Meta-analysis of mostly single-arm studies"])

LIU = E("Liu 2023 meta-analysis (metastatic NSCLC)", "checkpoint inhibitors with vs without RT", [
    "PRISMA, PROSPERO CRD42022327432: 15 studies (3 randomised, 12 non-randomised controlled); 713 patients with RT plus checkpoint inhibitor vs 1,275 with checkpoint inhibitor alone.",
    "Liu Z, Xu T, Chang P, et al. Efficacy and safety of immune checkpoint inhibitors with or without radiotherapy in metastatic non-small cell lung cancer: a systematic review and meta-analysis. Front Pharmacol 2023 (published 24 Jan 2023). "
    + doi("10.3389/fphar.2023.1064227") + ".",
    ("Findings:", [
        "PFS HR 0.79 (95% CI 0.70-0.89), p&lt;0.001; overall survival HR 0.72 (0.63-0.82), p&lt;0.001.",
        "Randomised trials only: PFS HR 0.75 (0.58-0.98), overall survival HR 0.67 (0.55-0.82).",
        "Out-of-field (abscopal) response OR 1.94 (1.19-3.17), p=0.008; abscopal disease control OR 1.79 (1.08-2.97), p=0.024.",
        "Adverse events overall OR 1.24 (0.92-1.67), p=0.155; pneumonitis OR 1.76 (1.12-2.77), p=0.014.",
    ]),
    "Conclusion: RT added to checkpoint inhibitors improved PFS, survival and out-of-field control without more adverse events overall, but with more pneumonitis; few randomised trials and heterogeneous RT.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9902364/")], tags=["Meta-analysis", "Mixed randomised and non-randomised studies"])

PEMBRORT = E("PEMBRO-RT (Netherlands, 3 centres; NCT02492568)", "SBRT 24 Gy in 3 fractions then pembrolizumab vs pembrolizumab alone, pretreated metastatic NSCLC", [
    "Randomised phase II: 76 patients (40 control, 36 SBRT), progressing after at least one line of chemotherapy, immunotherapy-naive. SBRT 24 Gy in 3 fractions to a single site, then pembrolizumab 200 mg every 3 weeks. Primary endpoint: overall response rate at 12 weeks.",
    "Theelen WSME, Peulen HMU, Lalezari F, et al. Effect of pembrolizumab after stereotactic body radiotherapy vs pembrolizumab alone on tumor response in patients with advanced non-small cell lung cancer: results of the PEMBRO-RT phase 2 randomized clinical trial. JAMA Oncol 2019;5(9):1276-1282. "
    + doi("10.1001/jamaoncol.2019.1478") + ", " + pm(31294749) + ".",
    ("Outcomes (SBRT vs control):", [
        "Response at 12 weeks 36% vs 18%, p=0.07.",
        "Median PFS 6.6 vs 1.9 months, HR 0.71 (95% CI 0.42-1.18), p=0.19; median overall survival 15.9 vs 7.6 months, HR 0.66 (0.37-1.18), p=0.16.",
        "PD-L1-negative tumours: PFS HR 0.49 (0.26-0.94), p=0.03; overall survival HR 0.48 (0.24-0.99), p=0.046.",
    ]),
    "Toxicity: no difference in grade 3-5 pembrolizumab-related toxicity; more fatigue with SBRT (p=0.05).",
    "Conclusion: the response rate doubled but did not meet the prespecified criterion for meaningful benefit; a larger trial is needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6624814")], tags=["Randomised phase II"])

MDACC = E("MD Anderson (Welsh 2020; NCT02444741)", "pembrolizumab with or without RT (SBRT 50 Gy in 4 fractions or 45 Gy in 15), metastatic NSCLC", [
    "Randomised phase I/II; phase II 80 patients randomised 1:1. 1-4 lung or liver lesions for RT plus at least one other lesion; PD-L1 not required; pembrolizumab 200 mg every 3 weeks; SBRT 50 Gy in 4 fractions where feasible, otherwise 45 Gy in 15. Primary endpoint: best out-of-field response rate.",
    "Welsh J, Menon H, Chen D, et al. Pembrolizumab with or without radiation therapy for metastatic non-small cell lung cancer: a randomized phase I/II trial. J Immunother Cancer 2020;8(2):e001001. "
    + doi("10.1136/jitc-2020-001001") + ", " + pm(33051340) + ".",
    ("Outcomes:", [
        "Out-of-field response 22% (8/36) with RT vs 25% (9/36) without, p=0.99. Exploratory: pembrolizumab plus SBRT 38% vs pembrolizumab plus conventional RT 10% (p=0.11).",
        "Median PFS 9.1 vs 5.1 months (p=0.52); exploratory low PD-L1 subgroup 20.8 vs 4.6 months.",
    ]),
    "Toxicity: in phase II, two grade 4 events (one patient, cardiac, out of field); no grade 5.",
    "Conclusion: safe; no significant difference in response or PFS; possible benefit with low PD-L1 (exploratory).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7555111")], tags=["Randomised phase I/II"])

POOLED = E("Theelen 2021 pooled analysis (PEMBRO-RT plus MD Anderson)", "pembrolizumab with or without RT, metastatic NSCLC", [
    "Post hoc pooled analysis of individual data from the two trials above: 148 patients (76 pembrolizumab alone, 72 pembrolizumab plus RT). RT 24 Gy in 3 fractions to one site (PEMBRO-RT) or 50 Gy in 4 or 45 Gy in 15 fractions to 1-4 sites (MD Anderson, concurrent).",
    "Theelen WSME, Chen D, Verma V, et al. Pembrolizumab with or without radiotherapy for metastatic non-small-cell lung cancer: a pooled analysis of two randomised trials. Lancet Respir Med 2021;9(5):467-475. "
    + doi("10.1016/S2213-2600(20)30391-X") + ". Median follow-up 33 months (IQR 32.4-33.6).",
    ("Outcomes (alone vs with RT):", [
        "Out-of-field (abscopal) response 19.7% vs 41.7%, OR 2.96 (95% CI 1.42-6.20), p=0.0039; abscopal disease control 43.4% vs 65.3%, OR 2.51 (1.28-4.91), p=0.0071.",
        "Median PFS 4.4 vs 9.0 months, HR 0.67 (0.45-0.99), p=0.045; median overall survival 8.7 vs 19.2 months, HR 0.67 (0.54-0.84), p=0.0004.",
        "PD-L1 below 1%: abscopal response 16.7% vs 37.9%, OR 3.00 (0.96-10.00), p=0.080.",
    ]),
    "Toxicity: high-grade RT-related adverse events were very uncommon; no new safety concerns.",
    "Conclusion: adding RT increased responses and improved outcomes; hypothesis-generating, needs phase III validation. The trials predate chemo-immunotherapy as first-line standard.",
], read=[("full text, accepted manuscript (Erasmus University)", "https://pure.eur.nl/ws/files/53158899/Pembrolizumab_with_or_without_radiotherapy_for_metastatic.pdf")],
   tags=["Pooled analysis of two randomised phase II and I/II trials"])

SCHOENFELD = E("NCI ETCTN (Schoenfeld 2022; NCT02888743)", "durvalumab plus tremelimumab alone or with low-dose RT or 24 Gy in 3 fractions, NSCLC refractory to PD-(L)1 therapy", [
    "Randomised 1:1:1 phase II, 18 US sites: 90 randomised, 78 treated (26 per arm). Arms: no RT; low-dose fractionated RT (0.5 Gy twice daily on 2 days per cycle for 4 cycles, 8 Gy in total); hypofractionated RT (24 Gy in 3 fractions during cycle 1). Primary endpoint: response rate excluding the irradiated lesion.",
    "Schoenfeld JD, Giobbie-Hurder A, Ranasinghe S, et al. Durvalumab plus tremelimumab alone or in combination with low-dose or hypofractionated radiotherapy in metastatic non-small-cell lung cancer refractory to previous PD(L)-1 therapy: an open-label, multicentre, randomised, phase 2 trial. Lancet Oncol 2022;23(2):279-291. "
    + doi("10.1016/S1470-2045(21)00658-6") + ", " + pm(35033226) + ". Median follow-up 12.4 months.",
    "Outcomes: response 11.5% without RT vs 7.7% with low-dose RT (p=0.64) vs 11.5% with hypofractionated RT (p=0.99); no complete responses; stopped early for futility; no differences in PFS or overall survival.",
    "Toxicity: grade 3-4 treatment-related events 15%, 31% and 12% (p=0.27); one grade 5 respiratory failure (low-dose RT arm).",
    "Conclusion: RT did not improve response to durvalumab plus tremelimumab.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8813905")], tags=["Randomised phase II", "Stopped for futility"])

CHEERS = E("CHEERS (Belgium, 5 hospitals)", "anti-PD-(L)1 with or without SBRT 24 Gy in 3 fractions to up to 3 lesions, advanced solid tumours", [
    "Open-label randomised phase II, March 2018 - October 2020: 99 randomised (52 checkpoint inhibitor alone, 47 with SBRT), 96 analysed. Melanoma, renal cell, urothelial, head and neck squamous and non-small cell lung cancer. SBRT 24 Gy in 3 fractions on alternate days to at most 3 lesions before the second or third cycle. Primary endpoint: PFS (iRECIST).",
    "Spaas M, Sundahl N, Kruse V, et al. Checkpoint inhibitors in combination with stereotactic body radiotherapy in patients with advanced solid tumors: the CHEERS phase 2 randomized clinical trial. JAMA Oncol 2023;9(9):1205-1213. "
    + doi("10.1001/jamaoncol.2023.2132") + ".",
    ("Outcomes (alone vs with SBRT):", [
        "Median PFS 2.8 vs 4.4 months, HR 0.95 (95% CI 0.58-1.53), p=0.82.",
        "Median overall survival 11.0 vs 14.3 months, HR 0.82 (0.48-1.41), p=0.47.",
        "Response 22% vs 27%, p=0.56; local control of irradiated lesions 75%.",
    ]),
    "Toxicity: treatment-related events of any grade 79% vs 78%, grade 3 or worse 18% vs 18%; no grade 5; grade 4 lymphopenia only with SBRT (2 patients).",
    "Conclusion: safe, but subablative SBRT to several sites did not improve PFS or overall survival.",
], read=[("JAMA Oncology", "https://jamanetwork.com/journals/jamaoncology/article-abstract/2806787")], tags=["Randomised phase II"])

MCBRIDE = E("MSKCC (McBride 2020; NCT02684253)", "nivolumab with or without SBRT 27 Gy in 3 fractions, metastatic head and neck squamous cell carcinoma", [
    "Single-centre, open-label randomised phase II, March 2016 - June 2018: 62 patients (30 nivolumab alone, 32 nivolumab plus SBRT 9 Gy x 3 to one lesion). Primary endpoint: response rate of non-irradiated lesions.",
    "McBride S, Sherman E, Tsai CJ, et al. Randomized phase II trial of nivolumab with stereotactic body radiotherapy versus nivolumab alone in metastatic head and neck squamous cell carcinoma. J Clin Oncol 2020 (online; print 2021). "
    + doi("10.1200/JCO.20.00290") + ". Median follow-up 20.2 months in survivors.",
    "Outcomes (alone vs with SBRT): response 34.5% vs 29.0%, p=0.86; median PFS 1.9 vs 2.6 months (p=0.79); median overall survival 14.2 vs 13.9 months (p=0.75).",
    "Toxicity: any-grade events 70% vs 87.1% (p=0.12); grade 3 or worse 13.3% vs 9.7% (p=0.70).",
    "Conclusion: no improvement in response and no evidence of an abscopal effect.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2020/09-september/assessment-of-potential-abscopal-effect-of-sbrt-added-to-nivolumab-in-metastatic-head-and-neck-cancer/")],
   tags=["Randomised phase II", "Numbers from a news report"])

CHECKPRO = E("CheckPRO (Denmark; NCT05655715)", "SBRT 24 Gy in 3 fractions plus nivolumab and ipilimumab vs nivolumab and ipilimumab, heavily pretreated metastatic castration-resistant prostate cancer", [
    "Single-centre randomised phase II, November 2019 - January 2024: 91 randomised (evaluable 37 vs 44). Co-primary endpoints: PSA50 response and objective response.",
    "Eefsen RL, Spindler NJ, Theile S, et al. J Immunother Cancer 2026;14(7):e014803. " + doi("10.1136/jitc-2026-014803") + " (title not seen).",
    "Outcomes (with vs without SBRT): PSA50 21.6% vs 20.5%; objective response 16.7% (4/24) vs 22.2% (8/36); median overall survival 10.2 months (95% CI 7.1-15.2) vs 9.2 months (7.1-14.4). No HR or p values in the source. The abscopal hypothesis was not supported.",
    "Toxicity: grade 3-4 treatment-related events 32.4% vs 34.1%; no treatment-related deaths.",
], read=[("OncLive report", "https://www.onclive.com/view/adding-sbrt-to-nivolumab-ipilimumab-fails-to-improve-outcomes-in-mcrpc")],
   tags=["Randomised phase II", "Numbers from a news report"])

GUIMOND = E("Guimond 2022 review (Princess Margaret)", "metastasis-directed RT with systemic, immune and targeted therapies: suggested drug holds", [
    "Literature review of 130 publications (PubMed/Medline to August 2021), mostly retrospective series and case reports; no formal grading of evidence. The authors leave decisions to the multidisciplinary team.",
    "Guimond E, Tsai CJ, Hosni A, O'Kane G, Yang J, Barry A. Safety and tolerability of metastasis-directed radiation therapy in the era of evolving systemic, immune, and targeted therapies. Adv Radiat Oncol 2022;7(6):101022. "
    + doi("10.1016/j.adro.2022.101022") + ", " + pm(36177487) + ".",
    ("Suggested holds around RT:", [
        "BRAF inhibitors about 3 days before and after; trametinib about 1-2 days.",
        "Erlotinib and gefitinib about 1-2 days; osimertinib and crizotinib at least 2 days.",
        "Cetuximab: hold during the week of SBRT or hypofractionated RT.",
        "Bevacizumab about 4 weeks before and after (serious bowel toxicity reported with SBRT).",
        "Sorafenib and sunitinib about 5-10 days.",
        "CDK4/6 inhibitors about 3 days (the abstract says 1-2 days).",
        "Ipilimumab: 2 days around a single 8 Gy fraction to bone.",
        "Trastuzumab and pertuzumab: generally acceptable to continue, with attention to cardiac dose.",
    ]),
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9513086")], tags=["Narrative review (not level 1)"])

KROEZE17 = E("Kroeze 2017 systematic review", "toxicity of concurrent stereotactic RT and targeted therapy or immunotherapy", [
    "Kroeze SGC, Fritz C, Hoyer M, Lo SS, Ricardi U, Sahgal A, Stahel R, Stupp R, Guckenberger M. Toxicity of concurrent stereotactic radiotherapy and targeted therapy or immunotherapy: a systematic review. Cancer Treat Rev 2017. " + pm(28056412) + ".",
    "PubMed and EMBASE to April 2016; stereotactic RT during or within 30 days of targeted therapy or immunotherapy, with grade 3 or worse toxicity reported. Cranial stereotactic RT with concurrent agents was mostly well tolerated, but severe toxicity rates were high with BRAF inhibitors; scarce extracranial data suggest possible added toxicity with EGFR TKIs and bevacizumab. No figures in the abstract.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/28056412/toxicity-of-concurrent-stereotactic-radiotherapy-and-targeted-therapy-or-immunotherapy-a-systematic-review")],
   tags=["Systematic review", "Abstract only"])

OLIGOCARE23 = G("top", "EORTC-ESTRO OligoCare 2023: SBRT combined with targeted therapy or immunotherapy", [
    ("Method", "Systematic review of the toxicity of metastasis-directed SBRT with targeted therapy or immunotherapy, fed into an international Delphi consensus of 28 experts from several disciplines.", ""),
    ("Scope", "The consensus covers risk mitigation, whether and for how long systemic therapy should be interrupted around SBRT, and adjustment of dose and fractionation.", ""),
    ("Not read", "The drug-by-drug recommendations were not readable (full text restricted), so NeoRO does not list them here; the Guimond review below gives one set of practical suggestions.", ""),
], "From: Kroeze SGC, Pavic M, Stellamans K, et al. Metastases-directed stereotactic body radiotherapy in combination with targeted therapy or immunotherapy: systematic review and consensus recommendations by the EORTC-ESTRO OligoCare consortium. Lancet Oncol 2023;24(3):e121-e132 ("
   + doi("10.1016/S1470-2045(22)00752-5") + ", " + pm(36858728) + "). Read at: " + a("https://boris.unibe.ch/179404", "abstract (BORIS, Bern)") + "; "
   + a("https://pesquisa.bvsalud.org/portal/resource/pt/mdl-36858728", "abstract (BVS)") + "; " + a("https://project.eortc.org/e2-radiate/2023/02/28/metastases-directed-stereotactic-body-radiotherapy-targeted-therapy-immunotherapy/", "EORTC E2-RADIatE news")
   + ". Summarised in NeoRO's words. Abstract only.")

NIRVANA = E("NIRVANA-Lung (France)", "pembrolizumab plus chemotherapy with or without RT to several sites, first-line advanced NSCLC", [
    "Randomised 1:1 phase III, 460 patients planned; control pembrolizumab plus chemotherapy, experimental arm adds RT to several tumour sites. Primary endpoint: overall survival at 1 year. RT doses not given in the abstract read.",
    "Doyen J, Besse B, Texier M, Bonnet N, Levy A. PD-1 iNhibitor and chemotherapy with concurrent IRradiation at VAried tumor sites in advanced Non-small cell lung cAncer: the prospective randomized phase 3 NIRVANA-Lung trial. Clin Lung Cancer 2022;23(3):e252-e256. "
    + doi("10.1016/j.cllc.2021.10.008") + ".",
    "Results: NeoRO found none reported as of December 2026.",
], read=[("abstract (ScienceDirect)", "https://www.sciencedirect.com/science/article/abs/pii/S1525730421002692")], tags=["Protocol only / ongoing"])

BRAIN_IO = HTML("top", "<p><b>Brain metastases: SRS with immunotherapy (context only).</b> NeoRO found only retrospective data from 2025-2026 on adding SRS to immunotherapy or targeted therapy. In one series of 453 patients with melanoma brain metastases on ipilimumab plus nivolumab "
                "(Mandal&agrave; M, Amaral T, Rutkowski P, et al. Eur J Cancer 2025;225:115567, " + doi("10.1016/j.ejca.2025.115567") + ", "
                + a("https://ricerca.uniba.it/bitstream/11586/543368/1/2025_European%20Journal%20of%20Cancer.pdf", "full text, University of Bari")
                + "), median overall survival was 9.4 months without RT, 27.3 months with sequential and 22.2 months with concurrent stereotactic RT (p&lt;0.001; multivariable HR 0.45, 95% CI 0.32-0.64, and 0.48, 0.33-0.69), with radionecrosis in 10.3%; this is a non-randomised comparison open to selection bias. "
                "The randomised phase II ABC-X trial (NCT03340129; ipilimumab plus nivolumab with or without stereotactic RT) has not reported. Randomised trials of SRS are on " + BM_SRS + ".</p>")


def systemic():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no page on combining palliative or metastasis-directed RT with modern systemic therapy. It covers the safety meta-analyses of RT with immune checkpoint inhibitors, "
             "the randomised trials that tested whether RT adds to immunotherapy in metastatic disease (the 'abscopal' question), and the guidance on holding targeted and immune therapies around RT. "
             "Consolidative RT for oligometastatic disease (including LONESTAR and NRG-LU002, which used immunotherapy) is on " + OLIGO + "; thoracic RT added to chemo-immunotherapy in small cell and non-small cell lung cancer (TRIPLEX, TREASURE) is on " + LUNG_T + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No phase III trial has reported</b> on adding palliative or immunostimulatory RT to immunotherapy in metastatic disease; NIRVANA-Lung (phase III) is published only as a protocol (see <i>Ongoing trials</i>).</li>
<li><b>Randomised phase II trials are mixed:</b> in NSCLC, PEMBRO-RT narrowly missed its endpoint (response 36% vs 18%, p=0.07) and the MD Anderson trial was negative, but their post hoc pooled analysis found better out-of-field response, PFS and survival with RT (overall survival HR 0.67). CHEERS (several tumour types), the MSKCC head and neck trial, the NCI trial in immunotherapy-refractory NSCLC and CheckPRO (prostate cancer, 2026) found no benefit (see <i>Randomised trials</i>).</li>
<li><b>Safety:</b> meta-analyses (Sha 2020, Wu 2023, Liu 2023) found no clear excess of grade 3 or worse toxicity overall when RT is added to checkpoint inhibitors, but more pneumonitis with thoracic RT (OR 1.76 in Liu 2023). Most included studies were not randomised (see <i>Safety meta-analyses</i>).</li>
<li><b>Holding drugs around RT:</b> the EORTC-ESTRO OligoCare consensus (2023) addresses interruption of targeted and immune therapy around SBRT, but its drug-by-drug statements were not readable; a 2022 review suggests holds such as about 4 weeks for bevacizumab and a few days for BRAF and MEK inhibitors, based mainly on case series (see <i>Holding systemic therapy</i>).</li>
</ul>""")
    ongoing = HTML("top", "<p>Also without results as of December 2026: KEYSTROKE (RTOG Foundation 3507, NCT03546582; randomised phase II of SBRT re-irradiation with or without pembrolizumab for recurrent head and neck squamous cell carcinoma) and ABC-X (above). "
                   "A 2026 PubMed record of a meta-analysis of checkpoint inhibitors with or without RT (" + pm(42208279, "PMID 42208279") + ") came up in the search but could not be read, so its findings are not given here.</p>")
    parts = [
        intro, top,
        '<h2 id="Safety">Safety meta-analyses</h2>',
        S("top", "", [SHA, WU, LIU], intro="Liu 2023 also pooled efficacy; its randomised subgroup includes PEMBRO-RT and the MD Anderson trial below."),
        '<h2 id="Randomized">Randomised trials of RT added to immunotherapy</h2>',
        '<h3 id="NSCLC">Non-small cell lung cancer</h3>',
        S("top", "", [PEMBRORT, MDACC, POOLED, SCHOENFELD]),
        '<h3 id="Other_tumours">Other tumour types</h3>',
        S("top", "", [CHEERS, MCBRIDE, CHECKPRO], intro="For other palliative head and neck trials, see " + HN + "."),
        '<h2 id="Drug_holding">Holding systemic therapy around RT</h2>',
        OLIGOCARE23,
        S("top", "Reviews", [GUIMOND, KROEZE17]),
        '<h2 id="Brain">Brain metastases</h2>', BRAIN_IO,
        '<h2 id="Ongoing">Ongoing trials</h2>',
        S("top", "", [NIRVANA]), ongoing,
    ]
    write_page("Palliation/Radiotherapy_with_systemic_therapy", "Radiation Oncology/Palliation/Radiotherapy with systemic therapy",
               "New NeoRO page: RT with immunotherapy and targeted therapy in metastatic disease. Meta-analyses (Sha 2020, Wu 2023, Liu 2023); randomised phase II trials PEMBRO-RT, MD Anderson, Theelen 2021 pooled analysis, NCI Schoenfeld 2022, CHEERS, McBride, CheckPRO 2026; EORTC-ESTRO OligoCare 2023 consensus (abstract), Guimond 2022 and Kroeze 2017 reviews; NIRVANA-Lung protocol",
               D, parts)


# ================================================================ 3. skin and soft tissue

RTOG8305 = E("RTOG 83-05", "4 x 8 Gy once weekly vs 20 x 2.5 Gy daily, melanoma with measurable lesions", [
    "Prospective randomised trial: 137 randomised, 126 evaluable (62 given 8 Gy once weekly x 4 over 21 days; 64 given 2.5 Gy x 20, 5 days a week over 26-28 days); stratified by lesion size (under 5 cm vs 5 cm or more). Closed on 31 May 1988 after an interim analysis suggested that more accrual would not show a difference.",
    "Sause WT, Cooper JS, Rush S, Ago CT, Cosmatos D, Coughlin CT, JanJan N, Lipsett J. Fraction size in external beam radiation therapy in the treatment of melanoma. Int J Radiat Oncol Biol Phys 1991 (March). " + pm(1995527) + ".",
    "Outcomes: overall complete response 23.8%, partial 34.9%. 4 x 8 Gy: complete 24.2%, partial 35.5%; 20 x 2.5 Gy: complete 23.4%, partial 34.4%. No difference (no p value in the abstract).",
    "Conclusion: no advantage for a high dose per fraction.",
], read=[("abstract (theMednet)", "https://www.themednet.org/publications/fraction-size-in-external-beam-radiation-therapy-in-the-treatment-of-melanoma")],
   tags=["Randomised trial", "Abstract only"])

IYER = E("Seattle (Iyer 2015)", "single 8 Gy for metastatic Merkel cell carcinoma", [
    "Retrospective analysis of a prospective database, December 2010 - February 2013: 26 patients, 93 metastases (92 evaluable by RECIST 1.1); 8 Gy in 1 fraction with electrons or photons (including IMRT).",
    "Iyer JG, Parvathaneni U, Gooley T, et al. Single-fraction radiation therapy in patients with metastatic Merkel cell carcinoma. Cancer Med 2015;4(8):1161-1170. "
    + doi("10.1002/cam4.458") + ", " + pm(25908228) + ". Median follow-up 277 days in living patients.",
    "Outcomes: objective response 94% (86/92; complete 45% per the abstract), in tumours up to 16 cm; in-field control 77% (69/89); in-field progression 9% in low-risk vs 30% in high-risk tumours (p=0.02-0.03).",
    "Toxicity: minimal; 2 patients had transient significant effects (nausea and vomiting, pain flare); no late effects attributed to RT.",
    "Conclusion: single-fraction RT is a convenient palliative option with high in-field control and low toxicity, and could complement immune therapy.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4559027")], tags=["Retrospective (not level 1)"])

REINKING = E("Göttingen (Reinking 2025)", "RT for malignant fungating wounds", [
    "Single-centre retrospective cohort, 2000-2022: 101 patients, 69.3% treated with palliative intent; 59.4% received 1.8-2 Gy fractions.",
    "Reinking AL, Leu M, Droge LH, et al. Radiotherapy in the treatment of malignant fungating wounds: clinical practice, response rates, and outcome from a tertiary cancer center. Strahlenther Onkol 2025. " + doi("10.1007/s00066-025-02443-7") + ".",
    "Outcomes: the composite treatment goal (tumour reduction, bleeding stopped, pain reduced) was met in 84.2% (85/101); local progression or recurrence in 30.7% (median 4 months); median overall survival about 7.8-8 months. Total dose and fractionation were not associated with reaching the goal or with survival. No data on odour.",
    "Toxicity: grade 3 RT-related events in 10.9%; dermatitis most common.",
], read=[("Springer", "https://link.springer.com/article/10.1007/s00066-025-02443-7")], tags=["Retrospective (not level 1)"])

FURKA = E("Furka 2022 systematic review", "treatment algorithm for cancerous wounds", [
    "Furka A, Simko C, Kostyal L, et al. Treatment algorithm for cancerous wounds: a systematic review. Cancers (Basel) 2022;14(5):1203. " + doi("10.3390/cancers14051203") + ".",
    "RT content: suggests 30 Gy in 10 fractions (weekdays) as the most appropriate palliative schedule, with 20 Gy in 5 or 40 Gy in 20 in special situations; 6-10 MeV electrons with bolus for superficial wounds and 6-10 MV photons for deeper ones. No pooled RT response figures.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8909326/")], tags=["Systematic review (narrative algorithm, no pooled data)"])

HYPO_SR = E("Systematic review 2018", "hypofractionated RT for non-melanoma skin cancer", [
    "Efficacy of hypofractionated radiotherapy in patients with non-melanoma skin cancer: results of a systematic review. J Med Imaging Radiat Oncol 2018;62(3):401-411. " + doi("10.1111/1754-9485.12718") + ", " + pm(29524319) + " (authors not shown on the page read).",
    "40 publications, 1983-2017, 12,337 lesions (basal cell 75.2%, squamous cell 23.5%; 96.5% definitive intent). Weighted mean total dose 38.15 Gy, mean 7.95 Gy per fraction, about 3 treatments a week. Local recurrence 7.9% or less in 33 of 36 reporting publications; local control above 90% in 29 publications.",
    "Conclusion: hypofractionation is effective with no obvious loss of local control.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/29524319/")],
   tags=["Systematic review of mostly retrospective series", "Mostly definitive intent", "Abstract only"])

SHARON = E("SHARON (Ferro 2022)", "5 Gy x 4 twice daily in cycles, patients aged 80 or more with head and neck non-melanoma skin cancer", [
    "Phase I dose escalation, single arm: 30 patients (median age 91); 20, 40 or 60 Gy given as 1-3 cycles of 4 x 5 Gy twice daily over 2 days, a month apart.",
    "Ferro M, Deodato F, Ferro M, et al. A SHort course Accelerated RadiatiON therapy (SHARON) dose-escalation trial in older adults head and neck non-melanoma skin cancer. Br J Radiol 2022;95(1134):20211347. "
    + doi("10.1259/bjr.20211347") + ", " + pm(35451856) + ".",
    "Outcomes: symptom response 90% (85.8% in the abstract); pain response 75%. One grade 4 acute skin ulceration; maximum tolerated dose not reached.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10996410")], tags=["Phase I, single arm"])


def skin():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no palliative page for skin and soft-tissue disease. It covers palliative RT for skin and nodal melanoma, metastatic Merkel cell carcinoma, malignant fungating wounds and cutaneous metastases, "
             "and short hypofractionated schedules for skin cancer in older or frail patients. Definitive treatment is on " + MEL_MET + ", " + MERKEL + " and " + NMSC
             + "; bleeding tumours are also covered on " + HEMO + ", and cutaneous lymphoma on " + HAEM + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Only one randomised trial:</b> RTOG 83-05 (1991, melanoma) is the only randomised trial of palliative dose for skin or soft-tissue disease that NeoRO found. It showed no difference between 4 x 8 Gy weekly and 20 x 2.5 Gy daily (complete response 24.2% vs 23.4%). No meta-analysis exists (see <i>Melanoma</i>).</li>
<li><b>Merkel cell carcinoma:</b> a single 8 Gy gave a 94% response and 77% in-field control in one retrospective series (see <i>Merkel cell carcinoma</i>).</li>
<li><b>Fungating wounds:</b> a 2025 series (101 patients) met the combined goal of tumour shrinkage, haemostasis and pain relief in 84.2%, with no link to dose; a 2022 systematic review suggests 30 Gy in 10 fractions, but without pooled data (see <i>Fungating wounds</i>).</li>
<li><b>Older patients:</b> hypofractionated skin RT (mean 7.95 Gy per fraction) keeps local control above 90% in most series, mostly with definitive intent, and a phase I trial of 5 Gy x 4 twice-daily cycles in patients with a median age of 91 relieved symptoms in 90% (see <i>Older patients</i>).</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Melanoma">Melanoma</h2>',
        S("top", "Randomised trial", [RTOG8305], intro="The wikibook lists this trial on " + MEL_RB + "; NeoRO gives the results here. RT combined with immunotherapy in melanoma is on " + SYST + "."),
        '<h2 id="Merkel">Merkel cell carcinoma</h2>',
        S("top", "Non-randomised evidence", [IYER], intro="NeoRO found no randomised trial of palliative RT for Merkel cell carcinoma."),
        '<h2 id="Fungating_wounds">Fungating wounds and cutaneous metastases</h2>',
        S("top", "", [REINKING, FURKA], intro="NeoRO found no randomised trial or meta-analysis of palliative RT for fungating tumours or cutaneous metastases."),
        '<h2 id="Older_patients">Older and frail patients</h2>',
        S("top", "Hypofractionated skin RT", [HYPO_SR, SHARON], intro="Mostly definitive-intent data, given because the same short schedules are used for palliation. For head and neck palliation in older patients, see " + HN + "."),
    ]
    write_page("Palliation/Skin_and_soft_tissue", "Radiation Oncology/Palliation/Skin and soft tissue",
               "New NeoRO page: palliative RT for skin and soft tissue. RTOG 83-05 (melanoma, 4 x 8 Gy vs 20 x 2.5 Gy; the only randomised trial found), Merkel cell single 8 Gy series (Iyer 2015), fungating wounds (Reinking 2025, Furka 2022 systematic review), hypofractionated skin RT in older patients (systematic review 2018, SHARON phase I)",
               D, parts)


# ================================================================ 4. other metastatic sites (orbit, choroid, adrenal)

ARO = E("ARO 95-08 (German Cancer Society, multicentre)", "40 Gy in 20 fractions for choroidal metastases", [
    "Prospective single-arm study, 1994-1998: 56 enrolled, 50 analysed (65 eyes; 77% symptomatic); breast 62%, lung 26%. 40 Gy in 20 fractions; a unilateral field for unilateral disease, bilateral asymmetric fields for bilateral disease.",
    "Wiegel T, Bottke D, Kreusel KM, Schmidt S, Bornfeld N, Foerster MH, Hinkelbein W; German Cancer Society. External beam radiotherapy of choroidal metastases: final results of a prospective study of the German Cancer Society (ARO 95-08). Radiother Oncol 2002 (July). "
    + pm(12208569) + ". Median follow-up 5.8 months; median overall survival 7 months (breast 10 months).",
    "Outcomes: in 50 symptomatic eyes, visual acuity improved by 2 lines or more in 36%, was stable in 50% and worse in 14%; none of 15 asymptomatic eyes became symptomatic; no contralateral metastasis after a unilateral field.",
    "Toxicity: severe effects in 3 eyes (5%, possibly related to progression); grade 1 erythema or conjunctivitis in about 50%; late effects in 3 eyes (5%).",
    "Conclusion: 40 Gy is effective and safe and preserves vision in most patients; a unilateral field is enough for unilateral disease.",
], read=[("abstract (theMednet)", "https://www.themednet.org/publications/external-beam-radiotherapy-of-choroidal-metastases-final-results-of-a-prospective-study-of-the-german-cancer-society-aro-95-08")],
   tags=["Prospective, not randomised", "Abstract only"])

CHIK = E("Hong Kong (Chik 2020)", "palliative RT for orbital and ocular metastases", [
    "Chik JYK, Leung CWL, Wong KH. Palliative radiation therapy for patients with orbital and ocular metastases. Ann Palliat Med 2020;9(6):4458-4466. " + doi("10.21037/apm.2019.12.02") + ".",
    "15 patients (19 eyes), 2016-2018. Schedules: 30 Gy in 10 fractions (n=5), 20 Gy in 4 (n=4), 30 Gy in 15 (n=2), 6 Gy in 1 (n=2), 24 Gy in 12 and 4 Gy in 1.",
    "Vision improved in 11 of 13 with impaired vision (84.6%); complete response 33.3%, partial 50%; periorbital swelling, pain and proptosis improved in all. No grade 3-4 toxicity. Median follow-up 8 months, median overall survival 9.1 months.",
    "The authors' literature summary: most series used 20-30 Gy in 2-4 Gy fractions, with symptom control in 57-91%; retinopathy in up to 5% after 30 Gy in 10 to 40 Gy in 20.",
], read=[("full text (Annals of Palliative Medicine)", "https://apm.amegroups.org/article/view/37240/html")], tags=["Retrospective (not level 1)"])

EVBUOMWAN = E("Iowa (Evbuomwan 2024)", "choroidal and ciliary body metastases in the era of targeted therapy", [
    "Evbuomwan MO, Bhuyan R, Uzomah UA, Jamshidi F, Anderson C, Boldt HC, Binkley E. Management of choroidal/ciliary body metastasis in the era of targeted cancer therapy. Front Oncol 2024;14:1516783. " + doi("10.3389/fonc.2024.1516783") + ".",
    "26 patients (33 eyes), 2018-2023; 15 patients (20 eyes) had external beam RT of 20-30 Gy, with a good response in 14 of 20 eyes. Local control in 20 of 23 eyes with follow-up (all treatments); final logMAR acuity 0.11 after RT vs 0.18 after other treatment (p=0.48). Targeted or immune therapy alone also produced responses.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2024.1516783/full")], tags=["Retrospective (not level 1)"])

CHEN = E("Chen 2020 meta-analysis (UCSF)", "SBRT for adrenal metastases: 39 studies, 1,006 patients", [
    "PRISMA systematic review and pooled meta-analysis of studies published 2009-2019 (search to September 2019): 39 studies, 1,006 patients, nearly all non-randomised series.",
    "Chen WC, Baal JD, Baal U, Pai J, Gottschalk A, Boreta L, Braunstein SE, Raleigh DR. Stereotactic body radiation therapy of adrenal metastases: a pooled meta-analysis and systematic review of 39 studies with 1006 patients. Int J Radiat Oncol Biol Phys 2020;107(1):48-61. "
    + doi("10.1016/j.ijrobp.2020.01.017") + ".",
    ("Findings:", [
        "Pooled local control at 1 year 82% (95% CI 74-88%), 2 years 63% (50-74%); overall survival at 1 year 66% (57-74%), 2 years 42% (31-53%).",
        "Higher BED10 was associated with better local control at 1 year (p&lt;0.0001) and 2 years (p=0.0002), and with 2-year overall survival (p=0.03).",
        "Meta-regression predicted 1-year local control of 70.5%, 84.8% and 92.9%, and 2-year local control of 47.8%, 70.1% and 85.6%, at BED10 of 60, 80 and 100 Gy.",
    ]),
    "Toxicity: grade 3 or worse 1.8% (18 patients); grade 4 0.2%; one possible grade 5 (patient on nivolumab); grade 2 adrenal insufficiency 0.5%.",
    "Conclusion: good 1-year local control with excellent safety; dose escalation may improve local control; prospective randomised data are needed.",
], read=[("full text, author manuscript (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8177042"),
         ("eScholarship", "https://escholarship.org/content/qt7cr08185/qt7cr08185.pdf?t=rvudi0")],
   tags=["Meta-analysis of non-randomised series"])

LIAO = E("Liao 2023 meta-analysis", "risk factors for local control after adrenal SBRT: 33 studies, 1,483 patients", [
    "PRISMA systematic review and meta-analysis (search to 22 September 2022): 33 studies, 2009-2022; 1,483 patients, 1,660 adrenal metastases (about 61% from lung primaries).",
    "Liao X, Kishi K, Du K, Komaki R, Mizoe J, Aikawa G, Zheng W, Pan C. Risk factors of local control in adrenal metastases treated by stereotactic body radiation therapy: a systematic review and meta-analysis. Front Oncol 2023;13:1193574. "
    + doi("10.3389/fonc.2023.1193574") + ", " + pm(38045003) + ".",
    ("Findings:", [
        "Local control at 1 year 81.7% (95% CI 75.6-86.5), 2 years 62.8% (53.8-71.8); overall survival at 1 year 67.4% (61.8-73.1), 2 years 46.5% (40.4-52.6).",
        "1-year local control by BED10: 69% below 70 Gy, 86% at 70-99 Gy, 96% at 100 Gy or more (p&lt;0.0001). Within BED10 60-80 Gy, 91% with 9 Gy or more per fraction vs 78% with less (p=0.001).",
        "Small cell lung cancer was associated with lower 1-year local control (p=0.037) and 2-year overall survival (p=0.002). Use of tumour tracking was associated with better survival (1-year 78.7%, 2-year 62.9% in the group of studies using it most).",
    ]),
    "Toxicity: grade 3 or worse 1.3% (19/1,483); adrenal insufficiency 1.6% (22/1,401); fiducial-related complications in 1.2% of tracked patients.",
    "Conclusion: SBRT is safe; the authors suggest about 9 Gy or more per fraction and tracking, pending prospective confirmation.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10691549/")], tags=["Meta-analysis of non-randomised series"])


def other_sites():
    intro = ("<p>This page was written by NeoRO in December 2026. It covers two metastatic sites that the wikibook's palliative section does not treat on their own: orbital and choroidal (eye) metastases, and adrenal metastases treated with SBRT. "
             "For neither site is there level-1 evidence: NeoRO found no randomised trial of dose or technique and no meta-analysis of randomised data. The wikibook's " + CHOROID
             + " page lists the older literature; adrenal lesions were also eligible in the randomised oligometastasis trials on " + OLIGO + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No level-1 evidence for either site.</b> All of the data below come from a prospective single-arm study, retrospective series, or meta-analyses of non-randomised series.</li>
<li><b>Choroidal and orbital metastases:</b> the prospective ARO 95-08 study (40 Gy in 20 fractions) improved visual acuity in 36% of symptomatic eyes and kept it stable in 50%, with severe effects in 5%; retrospective series mostly used 20-30 Gy in 2-4 Gy fractions, with symptom control in 57-91% (see <i>Orbital and choroidal metastases</i>).</li>
<li><b>Adrenal metastases:</b> two meta-analyses of SBRT series (Chen 2020, 1,006 patients; Liao 2023, 1,483 patients) found 1-year local control of about 82% and 2-year about 63%, with grade 3 or worse toxicity under 2%. Both found a dose-response: 1-year local control rose from 69% below BED10 70 Gy to 96% at 100 Gy or more in Liao 2023 (see <i>Adrenal metastases</i>).</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Orbit_choroid">Orbital and choroidal metastases</h2>',
        S("top", "Prospective single-arm study", [ARO]),
        S("top", "Retrospective series", [CHIK, EVBUOMWAN]),
        '<h2 id="Adrenal">Adrenal metastases (SBRT)</h2>',
        S("top", "Meta-analyses of non-randomised series", [CHEN, LIAO],
          intro="NeoRO found no randomised trial of adrenal SBRT. Combining SBRT with immunotherapy or targeted therapy is covered on " + SYST + "."),
    ]
    write_page("Palliation/Other_metastatic_sites", "Radiation Oncology/Palliation/Other metastatic sites",
               "New NeoRO page: orbital, choroidal and adrenal metastases (no level-1 evidence). ARO 95-08 prospective single-arm study (40 Gy/20), Chik 2020 and Evbuomwan 2024 series; adrenal SBRT meta-analyses of series (Chen 2020, Liao 2023) with BED10 dose-response",
               D, parts)


def main():
    haematological()
    systemic()
    skin()
    other_sites()


if __name__ == "__main__":
    main()
