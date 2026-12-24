"""Toxicity/Brain, Toxicity/Brainstem and Toxicity/Pituitary boxes (December 2026 toxicity update).

Source notes: /home/claude/notes/cns_brain.md (research session December 2026). Every figure is copied
from those notes; where a paper was read only as an abstract or through a secondary report, the entry
says so. Defines BRAIN_SECTIONS, BRAIN_TOP_BULLETS, BRAIN_SUMMARY_ADD (added to Toxicity/Brain by
gen_cns_benign.py), BRAINSTEM_SECTIONS, BRAINSTEM_SUMMARY_ADD, and pages() for Toxicity/Pituitary.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from tox_common import PL, GR, refs  # noqa: F401  (GR/refs kept for a uniform interface)


def cite(text, title, first, year, pmid=None, doi=None):
    """Citation text followed by its links (doi, PubMed) when any are known."""
    links = PL(title, first, year, pmid=pmid, doi=doi)
    return text + (" " + links + "." if links else "")


WBRT = wiki("Palliation/Brain_Metastases/WBRT", "Brain metastases: WBRT")
SRS = wiki("Palliation/Brain_Metastases/SRS", "Brain metastases: SRS")
SURG = wiki("Palliation/Brain_Metastases/Surgery", "Brain metastases: surgery")
PCI = wiki("SCLC/PCI", "SCLC: PCI")
HGG = wiki("CNS/High_grade_glioma", "High-grade glioma")

# ======================================================================== Toxicity/Brain
quantec_brain = E("QUANTEC (Lawrence 2010)", "dose-volume effects in the brain", [
    "Pooled review: literature review and dose-response modelling (QUANTEC brain chapter).",
    cite("Lawrence YR, Li XA, el Naqa I, et al. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S20-S27.",
         "Radiation dose-volume effects in the brain", "Lawrence", 2010, pmid=20171513,
         doi="10.1016/j.ijrobp.2009.02.091"),
    ("Dose-volume findings:", [
        "Fractionated partial-brain RT (standard fractionation, under 2.5 Gy per fraction): 5% risk of symptomatic radiation necrosis at a BED of about 120 Gy (range 100-140) and 10% at about 150 Gy (range 140-170); in 2-Gy fractions about 72 Gy (60-84) and 90 Gy (84-102).",
        "Twice-daily fractionation: steep increase in toxicity when the BED is over 80 Gy.",
        "Fraction size of 2.5 Gy or more: incidence and severity of toxicity unpredictable.",
        "Single-fraction radiosurgery: toxicity increases rapidly once the volume of brain receiving more than 12 Gy exceeds 5-10 cm3; eloquent areas (brainstem, corpus callosum) need stricter limits. V12 is recommended as the standard reporting measure.",
        "Children: cognitive changes after 18 Gy or more to the whole brain. Adults: no substantial evidence that RT causes irreversible cognitive decline within 4 years.",
        "Necrosis typically appears 1-2 years after RT; the risk is modified by chemotherapy, age, diabetes and location (per the abstract summary).",
    ]),
    "Conclusion: dose, volume, fraction size and twice-daily schedules drive necrosis risk; variation between centres prevented firm risk prediction.",
], read=[("full text, author manuscript (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3554255")],
   tags=["Pooled review"])

pentec_mahajan = E("PENTEC (Mahajan 2024)", "neurocognitive effects and brain necrosis in childhood cancer survivors treated with RT", [
    "Pooled review: systematic review and dose-response modelling of 6 predefined CNS toxicities; usable literature was found only for neurocognition and brain necrosis.",
    "Mahajan A, Stavinoha PL, Rongthong W, et al. Neurocognitive Effects and Necrosis in Childhood Cancer Survivors Treated With Radiation Therapy: A PENTEC Comprehensive Review. Int J Radiat Oncol Biol Phys 2024;119(2):401-416. DOI and PubMed ID not seen."
    + (" " + PL("Neurocognitive Effects and Necrosis in Childhood Cancer Survivors Treated With Radiation Therapy: A PENTEC Comprehensive Review", "Mahajan", 2024) or ""),
    ("Findings (2 Gy per fraction):", [
        "5% risk of an IQ under 85 when 10%, 20%, 50% or 100% of the brain receives 35.7, 29.1, 22.2 or 18.1 Gy respectively (without methotrexate).",
        "Methotrexate raised the risk of an IQ under 85 by about as much as a uniform whole-brain dose of 5.9 Gy. The expected-IQ model includes dose, age and methotrexate (no specific values in the abstract).",
        "Brain necrosis: 5% risk after 59.8 Gy (primary RT) or 63.6 Gy (re-irradiation) to any part of the brain. The re-irradiation figure overlaps the separate PENTEC re-irradiation report on this page.",
    ]),
    "Conclusion: dose, irradiated volume, age and methotrexate drive neurocognitive risk; necrosis thresholds as above.",
], read=[("abstract (Princess Maxima Center)", "https://pure.prinsesmaximacentrum.nl/en/publications/neurocognitive-effects-and-necrosis-in-childhood-cancer-survivors/")],
   tags=["Pooled review", "Read in abstract only"])

# ---------------------------------------------------------------- neurocognitive randomised trials
cc001 = E("NRG CC001 (USA/Canada)", "hippocampal-avoidance whole-brain RT with memantine vs whole-brain RT with memantine for brain metastases", [
    "Randomised phase III, 518 patients (2015-2018, 112 sites). Both arms 30 Gy in 10 fractions with memantine (weeks 4-24); hippocampal-avoidance WBRT (HA-WBRT) vs standard WBRT.",
    cite("Brown PD, Gondi V, Pugh S, et al. J Clin Oncol 2020;38(10):1019-1029.",
         "Hippocampal avoidance during whole-brain radiotherapy plus memantine for patients with brain metastases: phase III trial NRG Oncology CC001",
         "Brown", 2020, pmid=32058845, doi="10.1200/JCO.19.02767"),
    "Median follow-up 7.9 months in patients alive (range 0-15.6).",
    ("Outcomes:", [
        "Time to cognitive failure (primary): adjusted HR 0.74 (0.58-0.95), p=0.02, favouring HA-WBRT; unadjusted HR 0.76 (0.60-0.98), p=0.03.",
        "Executive function (Trail Making B) deterioration at 4 months 23.3% vs 40.4% (p=0.01). HVLT-R at 6 months: total recall deterioration 11.5% vs 24.7% (p=0.049); delayed recognition 16.4% vs 33.3% (p=0.02).",
        "Patient-reported at 6 months: less fatigue (p=0.04), less difficulty remembering (p=0.01) and less difficulty speaking (p=0.049) with HA-WBRT; less symptom interference (p=0.008) and fewer cognitive symptoms (p=0.01) with imputed data.",
        "Median OS 6.3 (HA-WBRT) vs 7.6 months, HR 1.13 (0.90-1.41), p=0.31; intracranial PFS 5.0 vs 5.3 months, HR 1.14 (0.93-1.41), p=0.21.",
    ]),
    "Toxicity: grade 3 or higher from any cause 61.7% (WBRT) vs 58.8% (HA-WBRT), p=0.53; treatment-related 20.3% vs 19.4%, p=0.83.",
    "Conclusion: HA-WBRT with memantine better preserved cognitive function and patient-reported symptoms, with no difference in intracranial PFS or OS. The overall rates of cognitive failure at 4 and 6 months were not extracted. Tumour-control results: see " + WBRT + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7106984")])

n0574 = E("NCCTG/Alliance N0574 (North America)", "radiosurgery alone vs radiosurgery with whole-brain RT for 1-3 brain metastases", [
    "Randomised phase III, 213 patients (34 sites). SRS alone (24 Gy for lesions under 2 cm, 20 Gy for 2-2.9 cm; n=111) vs SRS (22/18 Gy) with WBRT 30 Gy in 12 fractions (n=102).",
    cite("Brown PD, Jaeckle K, Ballman KV, et al. JAMA 2016;316(4):401-409.",
         "Effect of radiosurgery alone vs radiosurgery with whole brain radiation therapy on cognitive function in patients with 1 to 3 brain metastases",
         "Brown", 2016, pmid=27458945, doi="10.1001/jama.2016.9839"),
    "Median follow-up 7.2 months (all patients), 11.6 months (evaluable patients).",
    ("Outcomes:", [
        "Cognitive deterioration at 3 months (primary): 63.5% (40/63) with SRS alone vs 91.7% (44/48) with SRS and WBRT; difference -28.2% (90% CI -41.9 to -14.4), p&lt;0.001.",
        "Immediate recall decline 8.2% vs 30.4% (p=0.004); delayed recall 19.7% vs 51.1% (p&lt;0.001); verbal fluency 1.9% vs 18.6% (p=0.01).",
        "Survivors of 12 months or more (n=34): deterioration at 3 months 45.5% vs 94.1% (p=0.007) and at 12 months 60% (6/10) vs 94.4% (17/18) (p=0.04).",
        "Quality of life at 3 months: overall mean change -0.1 vs -12.0 (difference 11.9, 95% CI 4.8-19.0; p=0.001); functional well-being 2.5 vs -22.3 (p=0.006). Barthel activities of daily living: no difference (p=0.26).",
        "Intracranial control at 3 months 75.3% vs 93.7% (p&lt;0.001); time to intracranial failure HR 3.6 (2.2-5.9) favouring WBRT. Median OS 10.4 vs 7.4 months, HR 1.02 (0.75-1.38), p=0.92.",
    ]),
    "Toxicity: CNS necrosis 4.5% (SRS alone) vs 2.9% (SRS with WBRT), p=0.72; no difference in grade 3 or higher adverse events.",
    "Conclusion: adding WBRT to SRS caused more cognitive deterioration at 3 months without improving survival. Caveats: completers analysis (3-month completion 66.7% with WBRT vs 79.7% with SRS alone), unblinded, about 70% lung primaries. Tumour-control results: see " + SRS + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5313044")])

n107c = E("NCCTG N107C / CCTG CEC.3 (USA/Canada)", "postoperative cavity radiosurgery vs whole-brain RT after resection of one brain metastasis", [
    "Randomised phase III, 194 patients (48 sites). Cavity SRS 12-20 Gy in one fraction by cavity volume (n=98) vs WBRT 30 Gy in 10 or 37.5 Gy in 15 fractions (n=96).",
    cite("Brown PD, Ballman KV, Cerhan JH, et al. Lancet Oncol 2017;18(8):1049-1060.",
         "Postoperative stereotactic radiosurgery compared with whole brain radiotherapy for resected metastatic brain disease (NCCTG N107C/CEC.3)",
         "Brown", 2017, pmid=28687377, doi="10.1016/S1470-2045(17)30441-2"),
    "Median follow-up 11.1 months (IQR 5.1-18.0).",
    ("Outcomes:", [
        "Cognitive-deterioration-free survival (co-primary): median 3.7 months with SRS vs 3.0 months with WBRT; HR 0.47 (0.35-0.63), p&lt;0.0001.",
        "Cognitive deterioration at 6 months: 52% (28/54) vs 85% (41/48); difference -33.6% (95% CI -45.3 to -21.8), p=0.00031.",
        "Quality of life: clinically significant improvement in FACT-Br physical well-being more frequent with SRS; no difference in overall FACT-Br.",
        "OS (co-primary) median 12.2 vs 11.6 months, HR 1.07 (0.76-1.50), p=0.70. Surgical bed control at 6 months 80.4% vs 87.1%.",
    ]),
    "Toxicity: grade 3-4 events over 4%: hearing impairment 3/93 (SRS) vs 8/92 (WBRT), cognitive disturbance 3 vs 5; any grade 3 or higher 39% vs 40%. Radionecrosis (grade 2 or higher) 4/93 (4%) vs 0. No treatment-related deaths.",
    "Conclusion: cognitive decline was more frequent after WBRT, with no difference in OS; SRS is a less toxic alternative after resection. Tumour-control results: see " + SURG + ".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5568757")])

eortc22952 = E("EORTC 22952-26001 quality of life (Europe)", "adjuvant whole-brain RT vs observation after radiosurgery or surgery for 1-3 brain metastases", [
    "Randomised phase III, 359 patients (180 WBRT, 179 observation); health-related quality of life (HRQOL) analysed in 341 with valid baseline forms (EORTC QLQ-C30 and BN20). The WBRT dose was not given in the paper read.",
    cite("Soffietti R, Kocher M, Abacioglu UM, et al. J Clin Oncol 2013;31(1):65-72.",
         "A European Organisation for Research and Treatment of Cancer phase III trial of adjuvant whole-brain radiotherapy versus observation in patients with one to three brain metastases from solid tumors after surgical resection or radiosurgery: quality-of-life results",
         "Soffietti", 2013, doi="10.1200/JCO.2011.41.0639"),
    ("Outcomes (observation vs WBRT):", [
        "Global health status at 9 months 63.2 vs 52.2 (p=0.0148); no difference at other time points.",
        "Physical functioning at 8 weeks 52.3 vs 41.6 (p=0.0073). Cognitive functioning at 8 weeks 81.2 vs 73.9 (p=0.0263) and at 12 months 80.4 vs 69.7 (p=0.0486).",
        "Fatigue worse with WBRT at 8 weeks (50.8 vs 38.9, p&lt;0.001) and 3 months (49.5 vs 41.3, p=0.0438). Exploratory: drowsiness, hair loss and loss of appetite worse with WBRT across post-baseline time points.",
        "Questionnaire compliance 88.3% at baseline, 62% at 8 weeks, 45% at 12 months.",
    ]),
    "Conclusion: adjuvant WBRT may transiently worsen some aspects of HRQOL; observation with MRI monitoring was not detrimental to HRQOL. Main trial results: see " + WBRT + ".",
], read=[("full text, open-access manuscript (University of Turin)", "https://iris.unito.it/bitstream/2318/135900/2/Soffietti%202013%20J%20Clin%20Oncol%20WBR_OA.pdf")])

chang = E("MD Anderson (Chang 2009, USA; NCT00548756)", "radiosurgery vs radiosurgery with whole-brain RT for 1-3 brain metastases", [
    "Randomised, single institution, 58 patients (30 SRS alone, 28 SRS with WBRT), 1-3 newly diagnosed metastases, 2001-2007; Bayesian monitoring; stopped early by the data monitoring committee. Doses were not read.",
    cite("Chang EL, Wefel JS, Hess KR, et al. Neurocognition in patients with brain metastases treated with radiosurgery or radiosurgery plus whole-brain irradiation: a randomised controlled trial. Lancet Oncol 2009;10(11):1037-1044 (authors, volume and pages not shown on the page read and not verified).",
         "Neurocognition in patients with brain metastases treated with radiosurgery or radiosurgery plus whole-brain irradiation: a randomised controlled trial",
         "Chang", 2009, pmid=19801201),
    "HVLT-R total recall decline of 5 points or more at 4 months (primary): posterior probability 52% with SRS and WBRT vs 24% with SRS alone; 96% probability that SRS with WBRT was more likely to cause decline.",
    "Deaths by 4 months 4 (13%) vs 8 (29%) (SRS alone vs SRS with WBRT). Free of CNS recurrence at 1 year 73% with SRS and WBRT vs 27% with SRS alone (p=0.0003).",
    "Toxicity: SRS with WBRT, one grade 3 event; SRS alone, one grade 3 event (aphasia) and two grade 4 radiation necrosis.",
    "Conclusion: SRS with WBRT carried a greater risk of decline in learning and memory at 4 months.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/19801201")], tags=["Read in abstract only"])

aoyama = E("JROSG 99-1 neurocognition (Aoyama 2007, Japan)", "whole-brain RT with radiosurgery vs radiosurgery alone for 1-4 brain metastases, MMSE", [
    "Randomised phase III, secondary neurocognitive analysis: 132 enrolled, 110 with MMSE, 92 with follow-up MMSE.",
    cite("Aoyama H, Tago M, Kato N, et al. Neurocognitive function of patients with brain metastasis who received either whole brain radiotherapy plus stereotactic radiosurgery or radiosurgery alone. Int J Radiat Oncol Biol Phys 2007;68(5):1388-1395 (authors and pages not shown on the page read and not verified; DOI not seen).",
         "Neurocognitive Function of Patients with Brain Metastasis Who Received Either Whole Brain Radiotherapy Plus Stereotactic Radiosurgery or Radiosurgery Alone",
         "Aoyama", 2007),
    "MMSE improvement of 3 points or more: 9 (WBRT with SRS) vs 11 (SRS alone), p=0.85.",
    "Freedom from a 3-point MMSE deterioration (n=82) at 12, 24 and 36 months: 76.1%, 68.5% and 14.7% with WBRT and SRS vs 59.3%, 51.9% and 51.9% with SRS alone. Average time to deterioration 16.5 vs 7.6 months, p=0.05.",
    "Conclusion: control of brain tumour was the most important factor in stabilising cognition for most patients, but long-term adverse effects of WBRT on cognition may still be significant. MMSE is insensitive, and there were baseline imbalances (tumour volume, oedema, age, KPS). The direction differs from N0574 and Chang 2009.",
], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/20953595")], tags=["Read in abstract only"])

li2020 = E("MD Anderson 4-15 metastases (Li 2020, USA)", "radiosurgery vs whole-brain RT for 4-15 brain metastases", [
    "Randomised phase III 1:1, stopped early at 72 patients (target 100); untreated non-melanoma metastases. SRS 15-24 Gy in one fraction vs WBRT 30 Gy in 10 fractions (about two-thirds of WBRT patients received memantine).",
    "Li J, Ludmir EB, Wang Y, et al. ASTRO 2020 Annual Meeting, Abstract 41 (presented 24 October 2020). No full peer-reviewed publication was found.",
    "HVLT memory at 4 months +0.21 (SRS) vs -0.74 (WBRT), p=0.041; also favoured SRS at 1 month (p=0.033) and 6 months (p=0.012). Clinically meaningful decline in the composite cognitive score at 4 months 6% vs 50% (p=0.018).",
    "Grade 3 or higher toxicity 8% vs 15%. Median OS 7.8 vs 8.9 months. Local control at 4 months 95% vs 87%; distant brain control 60% vs 80%.",
    "Conclusion (per report): SRS better preserved cognition without a detriment in OS. Small and stopped early.",
], read=[("secondary report (ASCO Post)", "https://ascopost.com/articles/2020/11-november/stereotactic-radiosurgery-may-delay-cognitive-deterioration-vs-whole-brain-radiotherapy-for-multiple-brain-metastases/")],
   tags=["Congress report only", "Secondary report only"])

protons = E("MD Anderson (Brown 2021, USA; NCT01854554)", "proton therapy vs IMRT for glioblastoma, cognitive failure", [
    "Randomised phase II 1:1, unblinded; 90 enrolled, 67 treated (28 protons, 39 IMRT per the text; numbers differ between text and table). 50 Gy/60 Gy in 30 fractions (simultaneous integrated boost) with temozolomide.",
    cite("Brown PD, Chung C, Liu DD, et al. Neuro Oncol 2021;23(8):1337-1347.",
         "A prospective phase II randomized trial of proton radiotherapy vs intensity-modulated radiotherapy for patients with newly diagnosed glioblastoma",
         "Brown", 2021, pmid=33647972, doi="10.1093/neuonc/noab040"),
    "Time to cognitive failure HR 0.88 (0.45-1.75), p=0.74, no difference.",
    "Toxicity: mean grade 2 or higher toxicities per patient 0.35 (protons) vs 1.15 (IMRT), p=0.02; patients with grade 2 or higher toxicity 6/26 vs 20/41 (p=0.06). Worsening fatigue at 6 months 24% vs 58% (p=0.05; exploratory).",
    "PFS HR 0.74 (0.44-1.23); OS HR 0.86 (0.49-1.50). Tumour-control context: see " + HGG + ".",
    "Conclusion: protons did not delay cognitive failure but lowered normal-tissue dose, toxicity burden and fatigue.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8328012")], tags=["Randomised phase II"])

cc003 = E("NRG CC003 (USA/Canada)", "hippocampal-avoidance PCI vs PCI in small cell lung cancer", [
    "Open-label randomised phase II/III (phase III component for neurocognition), 393 patients (147 institutions), SCLC without brain metastases responding to chemotherapy, December 2015-June 2022; HA-PCI (n=197) vs PCI (n=196). The dose was not stated in the sources read.",
    cite("Gondi V, Pugh SL, Mehta MP, et al. Hippocampal Avoidance During Prophylactic Cranial Irradiation for Patients With Small Cell Lung Cancer: Randomized Phase II/III Trial NRG-CC003. J Clin Oncol 2025 (online 11 August). Volume and pages not seen.",
         "Hippocampal Avoidance During Prophylactic Cranial Irradiation for Patients With Small Cell Lung Cancer: Randomized Phase II/III Trial NRG-CC003",
         "Gondi", 2025, doi="10.1200/JCO-25-00221"),
    "Median follow-up 17.0 months (all), 30.8 months (survivors).",
    ("Outcomes:", [
        "Intracranial relapse at 12 months (phase II, non-inferiority): 14.7% with HA-PCI vs 14.8% with PCI; non-inferiority p&lt;0.0001.",
        "HVLT-R delayed recall deterioration at 6 months (phase III primary): 25.5% vs 30.0%, p=0.28; the primary endpoint was not met.",
        "Failure on any neurocognitive test: adjusted HR 0.78 (0.61-0.99), p=0.039, favouring HA-PCI. No significant differences in HRQOL.",
        "OS adjusted HR 0.88 (0.67-1.14), p=0.33.",
    ]),
    "Toxicity: grade 3 or higher 30.7% vs 31.4%, p=0.88.",
    "Conclusion (per summary): hippocampal avoidance did not increase intracranial relapse and reduced overall cognitive failure, but did not prevent decline in delayed recall. The journal paper itself was not read; figures are from the ASCO Post summary. See also " + PCI + ".",
], read=[("secondary report (ASCO Post)", "https://ascopost.com/articles/2025/08-august/effect-of-hippocampal-avoidance-in-prophylactic-cranial-irradiation-in-sclc/"),
         ("NRG study summary (PDF)", "https://www.nrgoncology.org/wp-content/uploads/2025/11/NRG-CC003-Study-Summary-Results_11.5.25-FINAL.pdf")],
   tags=["Secondary report only"])

premer = E("PREMER (GICOR, Spain; NCT02397733)", "hippocampal-avoidance PCI vs PCI in small cell lung cancer", [
    "Randomised phase III, 150 patients (13 institutions; 75 per arm; 68 PCI and 69 HA-PCI evaluable). PCI 25 Gy in 10 fractions (HA-PCI dose not stated in the source read).",
    cite("Rodriguez de Dios N, et al. J Clin Oncol 2021. Volume and pages not seen.",
         "Randomized phase III trial of prophylactic cranial irradiation with or without hippocampal avoidance for small-cell lung cancer (PREMER)",
         "Rodriguez de Dios", 2021, doi="10.1200/JCO.21.00639"),
    "Survival follow-up 60 months (as stated).",
    ("Outcomes:", [
        "Delayed free recall (FCSRT) decline of 3 points or more at 3 months (primary): 5.8% with HA-PCI vs 23.5% with PCI; OR 5.0 (1.57-15.86), p=0.003.",
        "Total recall at 3 months 8.7% vs 20.6% (p=0.049); delayed free recall at 6 months 11.1% vs 33.3% (p=0.005); total recall at 6 months 20.3% vs 38.9% (p=0.035) and at 24 months 14.2% vs 47.6% (p=0.019).",
        "Brain metastases at 2 years 22.8% (HA-PCI) vs 17.7% (PCI), p=0.430; one isolated dentate-gyrus metastasis in the HA-PCI arm. Median OS 23.4 vs 24.9 months (p=0.556). No differences in quality of life (QLQ-C30, BN20).",
    ]),
    "Conclusion: HA-PCI better preserved memory than standard PCI without differences in brain metastases, OS or quality of life. Journal paper not read directly. See also " + PCI + ".",
], read=[("secondary report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/does-sparing-the-hippocampus-during-prophylactic-cranial-irradiation-for-sclc-help-to-preserve-cognitive-function/")],
   tags=["Secondary report only"])

belderbos = E("Dutch-Belgian HA-PCI trial (Belderbos 2021, Netherlands/Belgium; NCT01780675)", "PCI vs hippocampal-avoidance PCI in small cell lung cancer", [
    "Multicentre randomised phase III, 168 patients (April 2013-March 2018); both arms 25 Gy in 10 fractions; about 70% limited stage.",
    cite("Belderbos JSA, De Ruysscher DKM, De Jaeger K, et al. J Thorac Oncol 2021;16(5):840-849. DOI and PubMed ID not seen.",
         "Phase 3 randomized trial of prophylactic cranial irradiation with or without hippocampus avoidance in SCLC",
         "Belderbos", 2021),
    "Median follow-up 26.6 months.",
    "HVLT-R total recall decline of 5 points or more at 4 months (primary): 29% with PCI vs 28% with HA-PCI (p=1.000). No significant differences over time in memory, executive function, attention, motor function or processing speed.",
    "Brain metastases at 2 years (cumulative incidence) 20% (12-29) vs 16% (7-24); OS no difference (p=0.43).",
    "Conclusion: HA-PCI did not reduce cognitive decline compared with PCI, and brain metastases at 2 years were not increased. See also " + PCI + ".",
], read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/phase-3-randomized-trial-of-prophylactic-cranial-irradiation-with/")],
   tags=["Read in abstract only"])

zheng = E("Zheng 2023 (China)", "hippocampal-avoidance cranial RT (HA-PCI and HA-WBRT) in lung cancer", [
    "Systematic review and meta-analysis of 14 prospective studies (5 randomised, 9 non-randomised), 922 patients; search to July 2023; PROSPERO CRD42022360890.",
    cite("Zheng Y, You L, Feng B, et al. Front Oncol 2023;13:1268754.",
         "Hippocampal-avoidance cranial irradiation in lung cancer: a systematic review and meta-analysis",
         "Zheng", 2023, doi="10.3389/fonc.2023.1268754"),
    "Pooled single-arm proportions with decline after hippocampal avoidance: total recall 0.22 (0.15-0.29) at 6 months and 0.16 (0.08-0.23) at 12 months; delayed recall 0.20 (0.13-0.27) and 0.10 (0.04-0.16). There was no pooled randomised comparison of cognitive endpoints.",
    "Randomised trials: relapse in the hippocampal-avoidance zone RR 2.72 (0.53-13.87); brain metastases at 2 years RR 1.20 (0.82-1.75); 1-year OS RR 1.07 (0.95-1.20). Pooled hippocampal-zone relapse across all studies 0.02 (0.01-0.03).",
    "Conclusion: hippocampal-avoidance cranial RT appears safe in lung cancer but may not outperform conventional cranial RT; larger randomised trials are needed. It predates NRG CC003.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/articles/10.3389/fonc.2023.1268754/full")],
   tags=["Meta-analysis", "Observational studies"])

# ---------------------------------------------------------------- drugs for cognition, fatigue and necrosis
donepezil = E("Wake Forest NCORP (Rapp 2015, USA; NCT00369785)", "donepezil vs placebo in irradiated brain tumour survivors", [
    "Randomised, double-blind, placebo-controlled phase III, 198 adult brain tumour survivors at least 6 months after 30 Gy or more of partial or whole-brain RT. Donepezil 5 mg daily for 6 weeks then 10 mg daily for 18 weeks (24 weeks) vs placebo.",
    cite("Rapp SR, Case LD, Peiffer A, et al. J Clin Oncol 2015;33(15):1653-1659.",
         "Donepezil for irradiated brain tumor survivors: a phase III randomized placebo-controlled clinical trial",
         "Rapp", 2015, pmid=25897156, doi="10.1200/JCO.2014.58.4508"),
    "Follow-up 24 weeks; retention 74% at 24 weeks.",
    "Primary cognitive composite at 24 weeks: no significant difference (least-squares mean 0.22 vs 0.19; difference 0.03, 95% CI -0.06 to 0.13; p=0.48).",
    "Secondary, favouring donepezil: memory recognition (HVLT-R) difference 0.57 (0.07-1.07), p=0.027; memory discrimination 0.94 (0.26-1.62), p=0.007; motor speed and dexterity (Grooved Pegboard) -11.92 s (-21.58 to -2.27), p=0.016. Benefit was greater in patients more impaired at baseline (interaction for the composite p=0.01).",
    "Toxicity: diarrhoea 25% vs 9% (p=0.005); fatigue 58% vs 67% (p=0.24).",
    "Conclusion: donepezil did not improve the overall composite score but modestly improved several cognitive functions, especially in more impaired patients.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4429174")])

dmph = E("Wake Forest CCOP (Butler 2007, USA)", "prophylactic d-threo-methylphenidate vs placebo during brain RT", [
    "Randomised, double-blind, placebo-controlled phase III, 68 patients with primary or metastatic brain tumours receiving brain RT. d-MPH 5 mg twice daily, increased to a maximum of 15 mg twice daily, vs placebo.",
    cite("Butler JM Jr, et al. A phase III, double-blind, placebo-controlled prospective randomized clinical trial of d-threo-methylphenidate HCl in brain tumor patients receiving radiation therapy. Int J Radiat Oncol Biol Phys 2007;69(5):1496-1501 (author list not shown on the page read).",
         "A phase III, double-blind, placebo-controlled prospective randomized clinical trial of d-threo-methylphenidate HCl in brain tumor patients receiving radiation therapy",
         "Butler", 2007, pmid=17869448, doi="10.1016/j.ijrobp.2007.05.076"),
    "FACIT-F fatigue subscale at baseline 34.7 vs 33.3 (p=0.61); 8 weeks after RT adjusted mean 33.7 (d-MPH) vs 35.6 (placebo), p=0.64. No differences in secondary outcomes (CES-D depression, MMSE).",
    "Conclusion: prophylactic d-MPH did not improve fatigue or quality of life during brain RT.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/17869448/")], tags=["Read in abstract only"])

armodafinil = E("Wake Forest NCORP (Page 2015, USA; NCT01032200)", "armodafinil vs placebo for fatigue during brain RT", [
    "Randomised, double-blind, placebo-controlled phase II, 54 patients with primary brain tumours (26 armodafinil 150 mg daily, 28 placebo), started by fraction 5 and continued to 4 weeks after RT.",
    cite("Page et al. (authors not shown on the pages read). Phase II double-blind placebo-controlled randomized study of armodafinil for brain radiation-induced fatigue. Neuro Oncol 2015;17(10):1393-1401.",
         "Phase II double-blind placebo-controlled randomized study of armodafinil for brain radiation-induced fatigue",
         "Page", 2015),
    "No overall differences in FACIT-Fatigue, Brief Fatigue Inventory or Epworth Sleepiness Scale (end-of-RT FACIT-F difference -1.25, 90% CI -7.28 to 4.78). Post hoc: patients with more fatigue at baseline improved (difference 8.24, 90% CI 2.16-14.3) and those with less fatigue did worse (-13.9, 90% CI -23.6 to -4.11). No cognitive differences.",
    "Toxicity: no grade 4-5 events.",
    "Conclusion: well tolerated but no overall benefit for fatigue; the possible benefit in more fatigued patients (post hoc) warrants a phase III trial.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4578583"),
         ("citation (BVS)", "https://pesquisa.bvsalud.org/portal/resource/en/mdl-25972454")],
   tags=["Randomised phase II"])

kirkman = E("Cochrane review (Kirkman 2022)", "interventions for preventing and ameliorating cognitive deficits after cranial irradiation in adults", [
    "Systematic review of randomised trials: 8 studies (6 from the 2014 review and 2 new), 4 on prevention and 4 on amelioration; 5 drug and 3 non-drug interventions. No pooling was possible. Hippocampal avoidance was not covered.",
    cite("Kirkman MA, Day J, Gehring K, et al. Cochrane Database Syst Rev 2022, Issue 11, CD011335.pub3.",
         "Interventions for preventing and ameliorating cognitive deficits in adults treated with cranial irradiation",
         "Kirkman", 2022, doi="10.1002/14651858.CD011335.pub3"),
    "Memantine (n=508): the primary 6-month memory outcome was not significant, but overall cognitive function improved compared with placebo. d-MPH: no difference. Ketogenic diet: no effect. Donepezil (n=198): no overall improvement, but one individual memory test improved. Methylphenidate vs modafinil: improvements in both arms (small study). Goal Management Training: suggested benefit for executive function and processing speed.",
    "Conclusion: limited additional evidence; supportive evidence for memantine (prevention, brain metastases) and for donepezil, methylphenidate and modafinil (treatment) in adults with brain tumours; non-drug evidence comes from single small studies. Formal GRADE ratings were not in the abstract.",
], read=[("abstract (Cochrane Library, PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD011335.pub3/pdf/CDSR/CD011335/CD011335_abstract.pdf")],
   tags=["Systematic review", "Read in abstract only"])

edaravone = E("Sun Yat-sen University (Tang 2014, China; NCT01865201)", "edaravone with corticosteroids vs corticosteroids alone for radiation brain necrosis after RT for nasopharyngeal carcinoma", [
    "Randomised, open-label (phase not stated); 154 enrolled, 137 analysed (72 edaravone, 65 control). Edaravone 30 mg IV twice daily for 14 days with steroids vs steroids alone (methylprednisolone 500 mg IV daily for 3 days, then oral prednisolone tapered over 30 days). Study period 3 months; 28 withdrew or were lost.",
    cite("Tang Y, Rong X, Hu W, et al. J Neurooncol 2014 (volume and pages not shown on the page read).",
         "Effect of edaravone on radiation-induced brain necrosis in patients with nasopharyngeal carcinoma after radiotherapy: a randomized controlled trial",
         "Tang", 2014, doi="10.1007/s11060-014-1573-4"),
    "T2 oedema response (reduction of 25% or more) 55.6% (40/72) vs 35.4% (23/65), p=0.025; mean oedema reduction 5.08 vs 2.05 cm2, p=0.042. Reduction in enhancement 1.67 vs 1.20 cm2, p=0.468 (not significant). LENT/SOMA improvement of 1 point or more 61.1% vs 38.5%, p=0.006.",
    "Toxicity: adverse events 9/72 vs 10/65, none serious.",
    "Conclusion: adding edaravone to steroids may be beneficial; larger trials are needed. This trial is also part of the Cochrane 2018 necrosis review on this page.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4220954/")])

uzal = E("Ankara (Uzal 1998, Turkey)", "dexamethasone 4 vs 2 mg/m2 during prophylactic cranial irradiation in childhood ALL", [
    "Randomised, double-blind, 32 children with acute lymphoblastic leukaemia; PCI 18 Gy in 10 fractions with oral dexamethasone 2 mg/m2 or 4 mg/m2 during RT; minimum follow-up 8 months.",
    cite("Uzal D, Ozyar E, Hayran M, et al. Reduced incidence of the somnolence syndrome after prophylactic cranial irradiation in children with acute lymphoblastic leukemia. Radiother Oncol 1998 (July); volume and pages not shown on the page read.",
         "Reduced incidence of the somnolence syndrome after prophylactic cranial irradiation in children with acute lymphoblastic leukemia",
         "Uzal", 1998, pmid=9756169),
    "Somnolence syndrome overall 40%: 64.3% (9/14) with 2 mg/m2 vs 17.6% (3/17) with 4 mg/m2, p=0.008. Median onset 4 weeks; duration 2-14 days; all resolved spontaneously. Not related to age, sex or acute reactions. The arms add up to 31 of the 32 enrolled.",
    "Conclusion: 4 mg/m2 steroid cover during cranial RT may reduce the somnolence syndrome; a multicentre randomised trial is needed.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/9756169/reduced-incidence-of-the-somnolence-syndrome-after-prophylactic-cranial-irradiation-in-children-with-acute-lymphoblastic-leukemia")],
   tags=["Read in abstract only"])

astro2022 = G("after:Studies", "ASTRO 2022: radiation therapy for brain metastases, cognition-related recommendations (secondary report only)", [
    ("Hippocampal avoidance and memantine:", "for patients with a favourable prognosis receiving WBRT who are not candidates for surgery or SRS, hippocampal avoidance is recommended when appropriate to preserve memory, and memantine to delay neurocognitive decline.", ""),
    ("Radiosurgery:", "SRS recommended for 1-4 metastases (ECOG 0-2) and conditionally recommended for 5-10.", ""),
    ("Adjuvant WBRT:", "routine adjuvant WBRT after SRS is not recommended.", ""),
    ("After resection:", "postoperative SRS recommended over WBRT to preserve neurocognition and quality of life.", ""),
], "Gondi V, et al. Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline. Pract Radiat Oncol 2022 (volume, pages and DOI not seen)."
   + (" " + PL("Radiation Therapy for Brain Metastases: An ASTRO Clinical Practice Guideline", "Gondi", 2022) or "")
   + " Read at " + a("https://ascopost.com/articles/2022/05-may/astro-issues-clinical-guideline-on-radiation-therapy-for-brain-metastases/", "ASCO Post")
   + " (secondary report only); the guideline text itself was not read, so strengths of recommendation and quality of evidence are not shown.")

# Same-place boxes show in reverse order of this list.
BRAIN_SECTIONS = [
    S("after:Radiation_necrosis", "Dose-volume tolerance: QUANTEC and PENTEC pooled reports", [quantec_brain, pentec_mahajan]),
    astro2022,
    S("after:Studies", "Neurocognitive effects: randomised trials",
      [cc001, n0574, n107c, eortc22952, chang, aoyama, li2020, protons, cc003, premer, belderbos, zheng],
      intro="Trials of whole-brain RT, radiosurgery, hippocampal avoidance and protons with cognitive or quality-of-life endpoints. RTOG 0614 (memantine) is at the top of this page."),
    S("after:Treatment", "Drugs for cognition and fatigue after brain RT, and edaravone for necrosis: randomised trials",
      [donepezil, dmph, armodafinil, kirkman, edaravone]),
    S("after:Somnolence_Syndrome", "Somnolence syndrome: randomised trial of steroid dose", [uzal]),
]

BRAIN_TOP_BULLETS = [
    "<li><b>Cognition after brain-metastasis RT:</b> in NRG CC001, hippocampal avoidance with memantine delayed cognitive failure (HR 0.74, 0.58-0.95) without a difference in OS. Radiosurgery alone gave less cognitive deterioration than radiosurgery with WBRT in N0574 (63.5% vs 91.7% at 3 months), and cavity radiosurgery less than WBRT after resection in N107C (52% vs 85% at 6 months), with no OS difference.</li>",
    "<li><b>Hippocampal-avoidance PCI in small cell lung cancer:</b> results differ. PREMER found less delayed-recall decline (5.8% vs 23.5% at 3 months); the Dutch-Belgian trial found none (29% vs 28%); NRG CC003 missed its primary endpoint (25.5% vs 30.0%) but had fewer failures on any cognitive test (HR 0.78, 0.61-0.99).</li>",
    "<li><b>Dose-volume:</b> QUANTEC (2010) gives a 5% risk of symptomatic necrosis at a BED of about 120 Gy (about 72 Gy in 2-Gy fractions) and a rapid rise after radiosurgery once V12 exceeds 5-10 cm3; PENTEC (2024) gives a 5% risk of necrosis in children after 59.8 Gy and a 5% risk of an IQ under 85 after 18.1 Gy to the whole brain.</li>",
    "<li><b>Drug trials:</b> donepezil did not improve the overall cognitive score but improved some memory and motor tests; d-methylphenidate and armodafinil did not reduce fatigue overall; edaravone with steroids gave more oedema responses than steroids alone (55.6% vs 35.4%). In a small trial, a higher dexamethasone dose during PCI lowered the somnolence syndrome (17.6% vs 64.3%).</li>",
]

BRAIN_SUMMARY_ADD = ("QUANTEC 2010 and PENTEC 2024 dose-volume reports; neurocognitive randomised trials (NRG CC001, N0574, N107C, "
                     "EORTC 22952 quality of life, Chang 2009, JROSG 99-1, MD Anderson 4-15 metastases, protons vs IMRT, "
                     "NRG CC003, PREMER, Dutch-Belgian HA-PCI) and Zheng 2023 meta-analysis; donepezil, d-methylphenidate, armodafinil "
                     "and edaravone trials; Cochrane 2022 cognitive review; Uzal 1998 somnolence syndrome; ASTRO 2022 (summary)")

# ======================================================================== Toxicity/Brainstem
quantec_bs = E("QUANTEC (Mayo 2010)", "radiation-associated brainstem injury", [
    "Pooled review of the literature.",
    cite("Mayo C, Yorke E, Merchant TE. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S36-S41.",
         "Radiation associated brainstem injury", "Mayo", 2010, pmid=20171516, doi="10.1016/j.ijrobp.2009.08.078"),
    ("Dose-volume findings:", [
        "The whole brainstem may receive 54 Gy (conventional fractionation, photons) with limited risk of severe or permanent neurological effects. Smaller volumes (1-10 mL) may receive a maximum of up to 59 Gy with fractions of 2 Gy or less; the risk appears to rise markedly above 64 Gy.",
        "Single-fraction radiosurgery: a maximum of 12.5 Gy goes with a low (under 5%) risk; 15-20 Gy has been reported with low incidence, but this may reflect short survival.",
        "Protons (Debus, 367 skull base patients): 19 late brainstem toxicities (3 deaths); univariate predictors Dmax over 64 Gy(RBE), V50 over 5.9 mL, V55 over 2.7 mL, V60 over 0.9 mL; on multivariate analysis V60 over 0.9 mL.",
        "Hypofractionated radiosurgery (Clark, 6 x 7 Gy for meningioma): 4/20 brainstem complications, correlated with a mean BED (alpha/beta 2.5) over 70 Gy.",
        "Emami/Lyman-Kutcher-Burman: 5% risk of necrosis at 5 years at 50, 53 and 60 Gy for the whole, two-thirds and one-third of the brainstem (TD50 65 Gy, n 0.16, m 0.14).",
        "Paediatric ependymoma (Merchant, 54-59.4 Gy, 68 children): one death with a mean brainstem dose of 59 Gy and autopsy-proven focal necrosis.",
    ]),
    "Risk factors named: larger targets near the brainstem, lack of MRI-based planning, number of operations, hydrocephalus, diabetes and hypertension.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2899702")], tags=["Pooled review"])

mascc = G("after:Nausea", "MASCC/ESMO 2023: radiotherapy-induced nausea and vomiting, brain and craniospinal RT", [
    ("Brain RT:", "low emetic risk; no routine prophylaxis; rescue therapy with dexamethasone.", "Level IV, Grade B"),
    ("Craniospinal RT:", "moderate emetic risk (grouped with upper abdomen); prophylaxis with a 5-HT3 receptor antagonist, with optional short-course dexamethasone.", "Level II, Grade A"),
    ("Total body irradiation:", "classed as high emetic risk.", ""),
    ("Incidence figures:", "rates for each risk level have been left out deliberately since the 2015 update because of uncertainty. The guideline has no separate brainstem category.", ""),
], "Ruhlmann CH, Jordan K, Jahn F, et al. 2023 Updated MASCC/ESMO Consensus Recommendations: prevention of radiotherapy- and chemoradiotherapy-induced nausea and vomiting. Support Care Cancer 2023;32(1):26. "
   + PL("2023 Updated MASCC/ESMO Consensus Recommendations: prevention of radiotherapy- and chemoradiotherapy-induced nausea and vomiting",
        "Ruhlmann", 2023, pmid=38097904, doi="10.1007/s00520-023-08226-z")
   + ". Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10721706/", "PMC (full text)") + ".")

BRAINSTEM_SECTIONS = [
    S("top", "QUANTEC brainstem dose-volume tolerance (2010)", [quantec_bs]),
    mascc,
]
BRAINSTEM_SUMMARY_ADD = "QUANTEC 2010 brainstem dose-volume report; MASCC/ESMO 2023 antiemetic guidance for brain and craniospinal RT"

# ======================================================================== Toxicity/Pituitary
wheeler = E("PENTEC (Wheeler 2024)", "hypothalamic-pituitary axis dose and growth hormone, TSH and ACTH deficiency in children", [
    "Pooled review (PRISMA): 4,629 publications screened, 16 used for dose modelling (570 patients, 19 cohorts): 18 cohorts for growth hormone deficiency (GHD), 7 for central hypothyroidism, 6 for ACTH deficiency.",
    cite("Wheeler G, Grassberger C, Samers J, et al. Central Endocrine Complications Among Childhood Cancer Survivors Treated With Radiation Therapy: A PENTEC Comprehensive Review. Int J Radiat Oncol Biol Phys 2024;119(2):457-466.",
         "Central Endocrine Complications Among Childhood Cancer Survivors Treated With Radiation Therapy: A PENTEC Comprehensive Review",
         "Wheeler", 2024, doi="10.1016/j.ijrobp.2023.04.024"),
    ("Mean hypothalamic-pituitary axis (HPA) dose, EQD2 in 2-Gy fractions:", [
        "GHD (18 cohorts, 545 patients): D50 24.9 Gy (20.9-28.0), gamma50 0.5 (0.27-0.78); for whole-brain RT in children with a median age over 5 years, 20% risk of GHD at a mean HPA dose of 21 Gy.",
        "Central hypothyroidism (7 cohorts, 250 patients): D50 39 Gy (34.1-53.2), gamma50 0.81 (0.46-1.35); 20% risk at a mean HPA dose of 22 Gy (the shallow slope explains the gap from the D50).",
        "ACTH deficiency (6 cohorts, 230 patients): D50 61 Gy (44.7-119.4), gamma50 0.76 (0.5-1.19); 20% risk at a mean HPA dose of 34 Gy.",
        "No modelled figures for gonadotropin deficiency or central precocious puberty in the abstract.",
    ]),
    "Conclusion: HPA dose increases the risk of GHD, central hypothyroidism and ACTH deficiency; these may be hard to avoid, so counselling is important.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-37269265"),
         ("citation (Peter MacCallum)", "https://publications.petermac.org/Publications/1944")],
   tags=["Pooled review", "Read in abstract only"])

appelman = E("Leiden (Appelman-Dijkstra 2011, Netherlands)", "hypopituitarism in adults after cranial RT for non-pituitary tumours", [
    "Systematic review and random-effects meta-analysis of cohort studies: 18 studies, 813 adults (608 nasopharyngeal cancer, 205 intracerebral tumours); search to August 2010.",
    cite("Appelman-Dijkstra NM, Kokshoorn NE, Dekkers OM, et al. J Clin Endocrinol Metab 2011;96(8):2330-2340.",
         "Pituitary dysfunction in adult patients after cranial radiotherapy: systematic review and meta-analysis",
         "Appelman-Dijkstra", 2011, pmid=21613351, doi="10.1210/jc.2011-0306"),
    "Pooled prevalence (95% CI): any hypopituitarism 0.66 (0.55-0.76); GH deficiency 0.45 (0.33-0.57); LH/FSH 0.30 (0.23-0.37); TSH 0.25 (0.16-0.37); ACTH 0.22 (0.15-0.30); hyperprolactinaemia 0.34 (0.15-0.60).",
    "Intracerebral tumours 0.54 (0.42-0.66) vs nasopharyngeal cancer 0.74 (0.57-0.86), p=0.14. Consecutive unselected cohorts 0.62 (0.45-0.77).",
    "Mean time to onset roughly 2.6 years for GH, 3.8 years for gonadal and prolactin, 6 years for ACTH and 11 years for TSH deficiency. Total doses 14-83 Gy (nasopharyngeal) and 40-97 Gy (intracerebral); a dose-response was not quantified. Most studies lacked proper stimulation tests.",
    "Conclusion: hypopituitarism is common after cranial RT in adults; the authors advise structured periodic pituitary assessment for all such patients, for at least about 15 years.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3146793")],
   tags=["Meta-analysis", "Observational studies"])

sklar = G("top", "Endocrine Society 2018: hypothalamic-pituitary and growth disorders in survivors of childhood cancer", [
    ("Growth hormone (2.1, 2.2, 2.4):", "lifelong periodic clinical assessment for GH deficiency after hypothalamic-pituitary (HP) radiation over 18 Gy (height every 6-12 months); do not rely only on IGF-1 to diagnose GH deficiency after HP radiation; do not use GHRH (alone or with arginine) to test for it.", ""),
    ("Growth hormone treatment (2.7-2.9):", "retest adults with HP radiation and isolated childhood GH deficiency; offer GH to those with confirmed deficiency; suggest waiting until 1 year disease-free before starting GH.", ""),
    ("Puberty and gonadotropins (3.1, 4.1):", "periodic assessment for central precocious puberty after HP radiation (or hydrocephalus or HP-region tumours); screen for LH/FSH deficiency after HP radiation of 30 Gy or more.", ""),
    ("TSH (5.1):", "lifelong annual screening for TSH deficiency after HP radiation of 30 Gy or more.", ""),
    ("ACTH (6.1, 6.2):", "lifelong annual screening for ACTH deficiency after more than 30 Gy; suggest screening after 24-30 Gy if more than 10 years have passed since RT or there are symptoms.", ""),
    ("Dose summary:", "under 30 Gy mainly GH deficiency and precocious puberty; over 30 Gy also LH/FSH, TSH and ACTH deficits, often years later.", ""),
], "Sklar CA, Antal Z, Chemaitilly W, et al. Hypothalamic-Pituitary and Growth Disorders in Survivors of Childhood Cancer: An Endocrine Society Clinical Practice Guideline. J Clin Endocrinol Metab 2018 (August). "
   + PL("Hypothalamic-Pituitary and Growth Disorders in Survivors of Childhood Cancer: An Endocrine Society Clinical Practice Guideline",
        "Sklar", 2018, doi="10.1210/jc.2018-01175")
   + ". Read at the " + a("https://www.endocrine.org/guidelines-and-clinical-practice/clinical-practice-guidelines/disorders-in-survivors-of-childhood-cancer", "Endocrine Society summary page")
   + "; the full guideline was not read, so evidence grades are not shown.")

ighg = G("top", "IGHG / PanCareSurFup 2022: hypothalamic-pituitary and other endocrine surveillance in childhood cancer survivors (abstract only)", [
    ("Surveillance:", "a panel of 42 international experts recommends regular surveillance of at-risk survivors with history, anthropometry, examination and laboratory tests, and timely referral when an endocrine disorder is suspected. Dose thresholds and schedules are in the full text, which was not read.", ""),
], "van Iersel L, Mulder RL, Denzer C, et al. Hypothalamic-Pituitary and Other Endocrine Surveillance Among Childhood Cancer Survivors. Endocr Rev 2022;43(5):794-823. "
   + PL("Hypothalamic-Pituitary and Other Endocrine Surveillance Among Childhood Cancer Survivors", "van Iersel", 2022, doi="10.1210/endrev/bnab040")
   + ". Read at " + a("https://pure.prinsesmaximacentrum.nl/en/publications/hypothalamic-pituitary-and-other-endocrine-surveillance-among-chi/", "Princess Maxima Center (abstract)") + ".")

pit_top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Children, dose-response:</b> PENTEC (2024) modelled mean hypothalamic-pituitary dose against hormone loss: a 20% risk of growth hormone deficiency at 21 Gy, of central hypothyroidism at 22 Gy and of ACTH deficiency at 34 Gy (EQD2).</li>
<li><b>Adults:</b> a 2011 meta-analysis of 18 cohort studies (813 adults treated for nasopharyngeal or brain tumours) found hypopituitarism in 66% (55-76%), most often growth hormone deficiency (45%); TSH deficiency appeared latest (mean about 11 years).</li>
<li><b>Surveillance guidance for childhood cancer survivors:</b> the Endocrine Society (2018) ties screening to hypothalamic-pituitary dose: growth hormone after more than 18 Gy, and LH/FSH, TSH and ACTH after about 30 Gy or more. The IGHG (2022) also recommends regular endocrine surveillance of survivors at risk.</li>
</ul>""")


def pages():
    # Same-place boxes show in reverse order: the summary box is last so it shows first.
    return [("Toxicity/Pituitary",
             "Pituitary toxicity: PENTEC 2024 hypothalamic-pituitary dose-response in children; Appelman-Dijkstra 2011 meta-analysis of hypopituitarism in adults; Endocrine Society 2018 and IGHG 2022 surveillance guidance",
             [ighg, sklar, S("top", "Pooled reports: hypothalamic-pituitary dose and hormone deficiency", [wheeler, appelman]), pit_top])]
