#!/usr/bin/env python3
"""NeoRO update file for palliative RT of bone metastases (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 palliative research session (notes research_A_bone.md, plus the hemibody and
RTOG 97-14 entries of research_D_oligomets_general.md), and the second pass of 2026-12-22
(research2_R2_bone_cns.md, research2_R1_retry.md, research2_R3_new_topics.md). Spine SBRT trial
entries (VERTICAL, ROBOMET, Heidelberg phase II) are reused from gen_cns_spine.py.
Run: python3 scripts/gen_pall_bone.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki
from gen_cns_spine import VERTICAL, ROBOMET, SPRAVE, BONE

D = "2026-12-22"
PAGE = "Palliation/Bone_metastases"

SRS = wiki("Spinal_radiosurgery", "Spinal radiosurgery")
MSCC = wiki("Palliation/Spinal_Cord_Compression", "Spinal cord compression")
PGUIDE = wiki("Palliation/Guidelines", "Palliative RT guidelines")
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")

# The reused entries end with a link to this very page; drop it here.
SELF = " See also " + BONE + "."
VERTICAL_B = VERTICAL.replace(SELF, "")
ROBOMET_B = ROBOMET.replace(SELF, "")

# ---------------------------------------------------------------- guidelines

ASTRO_SRC = ("From: Alcorn S, Artal Cortes A, Bradfield L, Brennan M, Dennis K, Diaz DA, Doung Y, Elmore S, Hertan L, Johnstone C, Jones J, Larrier N, Lo SS, Nguyen Q, Tseng YD, Yerramilli D, Zaky S, Balboni T. External beam radiation therapy for palliation of symptomatic bone metastases: an ASTRO clinical practice guideline. "
             "Pract Radiat Oncol 2024;14(5):377-397 (" + doi("10.1016/j.prro.2024.04.018") + ", " + pm(38788923) + "). Developed with ASCO and the Musculoskeletal Tumor Society and endorsed by CARO, ESTRO, MSTS and RANZCR; based on an AHRQ systematic review of the literature to January 2023 plus RTOG 0631; 5 key questions; replaces the 2017 update. "
             "The journal's full text refused access, so the recommendations and their strength and quality labels were read in the "
             + a("https://assets.ctfassets.net/07cwnclyy106/1Srxu0Ev30olVrPXlaAwWT/6a3d37cb3148eaee996a6eeb346d0067/EGT-727.v2_Download.pdf", "ECRI Guidelines Trust summary")
             + " (a secondary summary; consensus percentages were not given there), with the "
             + a("https://scholars.duke.edu/publication/1634048", "abstract") + ", the "
             + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2024/astro-clinical-guideline-on-radiation-therapy-for-bone-metastases-emphasizes-patient-centered-care", "ASTRO press release")
             + " and a " + a("https://www.healio.com/news/hematology-oncology/20240726/astro-issues-updated-guideline-for-symptomatic-bone-metastases", "Healio report")
             + ". A second attempt in December 2026 still could not open the journal's full text, so these labels remain unverified against the journal; a "
             + a("https://scholar.rochesterregional.org/rrhpubs/2479", "repository abstract") + " confirms the content of the recommendations. Labels are strength; quality of evidence. Summarised in NeoRO's words.")

ASTRO = G("after:Guidelines", "ASTRO 2024 (with ASCO and MSTS): EBRT for symptomatic bone metastases, all key questions", [
    ("KQ1.1 Pain", "RT is recommended to reduce pain from symptomatic bone metastases.", "Strong; High (overall pain), Moderate (neuropathic pain)"),
    ("KQ1.2 Spine and cord compression", "For spine metastases, including spinal cord or cauda equina compression, RT is recommended to improve ambulation, sphincter function and pain. Assess spinal stability and surgical candidacy before RT.", "Strong; High"),
    ("KQ1.3 Quality of life", "With a life expectancy of 4 weeks or more, RT is conditionally recommended to improve quality of life (function, mobility).", "Conditional; Low"),
    ("KQ2.1 Surgery for cord compression", "Surgery followed by postoperative RT is conditionally recommended over RT alone.", "Conditional; Low"),
    ("KQ2.2 Postoperative RT", "After surgery for non-spine metastases, or for spine metastases without cord or cauda equina compression, postoperative RT is recommended.", "Strong; Low"),
    ("KQ2.3 Dexamethasone", "For cord compression, RT with dexamethasone is recommended over RT alone.", "Strong; Low"),
    ("KQ3.1 Conventional dose", "8 Gy in 1, 20 Gy in 5, 24 Gy in 6 or 30 Gy in 10 fractions.", "Strong; High"),
    ("KQ3.2 Cord compression, no initial decompression", "8 Gy in 1, 16 Gy in 2, 20 Gy in 5 or 30 Gy in 10 fractions; consider prognosis and radiosensitivity.", "Strong; High"),
    ("KQ3.3 Dose-escalated RT for cord compression", "Highly conformal techniques such as IMRT are conditionally recommended.", "Conditional; Low"),
    ("KQ3.4 SBRT dose", "12-16 Gy in 1 fraction for non-spine sites; 24 Gy in 2 fractions for the spine. Other established SBRT schedules of similar BED (for example 3-5 fractions) may be options.", "Strong; Moderate"),
    ("KQ3.5 SBRT vs conventional RT", "For ECOG 0-2, no planned surgery and no neurological symptoms, SBRT is conditionally recommended over conventional palliative RT; consider life expectancy, radiosensitivity and disease burden.", "Conditional; Moderate"),
    ("KQ4.1 Spine re-irradiation, conventional", "8 Gy in 1, 20 Gy in 5, 24 Gy in 6 or 20 Gy in 8 fractions; consider the previous dose, the interval and cumulative cord tolerance.", "Strong; Moderate"),
    ("KQ4.2 Spine re-irradiation, SBRT", "SBRT is conditionally recommended, weighing urgency, prognosis and radioresistance, and the previous dose, interval and cord tolerance when choosing fractionation.", "Conditional; Expert opinion"),
    ("KQ4.3 Non-spine re-irradiation", "8 Gy in 1, 20 Gy in 5 or 24 Gy in 6 fractions.", "Strong; Moderate"),
    ("KQ5.1 Shared decision-making", "Recommended for choosing dose, fractionation and supportive measures, such as dexamethasone pain-flare prophylaxis weighed against side effects and contraindications (the Healio report gives active immunotherapy as an example).", "Strong; Expert opinion"),
    ("Press release", "A single fraction has higher re-treatment rates; pain relief and toxicity were similar across the four conventional schedules.", ""),
], ASTRO_SRC)

ESTRO1 = G("after:Guidelines", "ESTRO-ACROP 2022, part 1: EBRT for uncomplicated bone metastases", [
    ("Definition", "Uncomplicated means painful, with no impending or existing pathological fracture and no cord or cauda equina compression.", "Grade B, Level 1"),
    ("Assessment", "At minimum, pain score, performance status and estimated survival. Judge response by clinical assessment of pain and function; routine imaging after treatment is discouraged.", "Grade C, Level 3"),
    ("Indication", "Conventional RT for painful uncomplicated metastases, especially with inadequate analgesia or to reduce opioids.", "Grade A, Level 1"),
    ("Dose", "The standard is a single 8 Gy fraction.", "Grade A, Level 1"),
    ("SBRT", "Randomised trials do not currently support routine SBRT for painful metastases (Grade A, Level 1); higher-dose conventional RT or SBRT offers no pain-response advantage over single-dose conventional RT (Grade B, Level 1b).", ""),
    ("Side effects", "Potential side effects should not be a reason to withhold conventional RT.", "Grade A, Level 1a"),
    ("Diffuse pain", "For diffuse pain from multiple metastases, single-fraction hemibody or wide-field RT should be considered.", "Grade A, Level 1b"),
    ("Radionuclides", "Radionuclide therapy can be considered for painful osteoblastic or mixed prostate cancer metastases.", "Grade A, Level 1a"),
    ("Pain flare", "Manage symptomatically, for example with paracetamol or dexamethasone.", "Grade D, Level 5"),
    ("Re-irradiation", "Re-irradiate for no or insufficient relief or relapse (Grade A, Level 1); assess response 4 weeks or more after RT (Grade B, Level 3); re-irradiate with a single 8 Gy (Grade A, Level 1).", ""),
    ("Asymptomatic lesions", "Preventive RT is not generally recommended.", "Grade C, Level 4"),
    ("Oligometastases", "Local ablative SBRT may be offered with counselling; phase 3 survival evidence is lacking. See " + OLIGO + ".", "Grade B, Level 2b"),
    ("Technique", "No technique is proven superior; simple and conformal techniques are both acceptable. GTV, CTV and PTV per ICRU 50 for image-guided 3D-CRT; a CTV approach when there is a soft-tissue mass.", "Grade D, Level 4"),
], "From: van der Velden J, Willmann J, Spałek M, Oldenburger E, Brown S, Kazmierska J, Andratschke N, Menten J, van der Linden Y, Hoskin P. ESTRO ACROP guidelines for external beam radiotherapy of patients with uncomplicated bone metastases. Radiother Oncol 2022;173:197-206 ("
   + doi("10.1016/j.radonc.2022.05.024") + "; read as the " + a("https://lirias.kuleuven.be/retrieve/669396", "accepted manuscript") + ", not the typeset version; "
   + a("https://researchinformation.umcutrecht.nl/en/publications/estro-acrop-guidelines-for-external-beam-radiotherapy-of-patients/", "citation page") + "). Grading: Oxford CEBM levels and grades A-D. Summarised in NeoRO's words.")

ESTRO2 = G("after:Guidelines", "ESTRO-ACROP 2022, part 2: EBRT for complicated bone metastases", [
    ("Neuropathic pain", "RT alongside drug and neurostimulatory treatments, as a single 8 Gy with a conventional technique.", "Grade A, Level 1b"),
    ("Spinal cord compression", "IV dexamethasone 10-16 mg then an oral taper over 10-14 days (Grade C, Level 2b); whole-spine MRI within 24 hours (Grade A, Level 1a); single-site compression, paraplegia under 48 hours and life expectancy over 3 months: surgery then postoperative RT (Grade A, Level 1B); unfit for surgery: single 8-10 Gy (Grade A, Level 1a); SBRT not routinely outside trials (Grade D, Level 5); re-irradiation safe after 6 months with cumulative BED 100-135.5 Gy2 (Grade B, Level 2). See " + MSCC + ".", ""),
    ("Fracture risk", "The Mirels score has low predictive value and is of limited use outside the femur (Grade C, Level 3); 30 mm of axial cortical involvement is an alternative (no grade); SINS for the spine (Grade C, Level 3).", ""),
    ("Impending fracture", "Discuss surgery plus RT in a multidisciplinary team (Grade B, Level 2); RT alone may be considered for poor performance status, myeloma or lymphoma (Grade B, Level 2).", ""),
    ("Fracture prevention and recalcification", "8 Gy in 1, 20 Gy in 5 or 30 Gy in 10 fractions (fracture prevention Grade C, Level 3; recalcification Grade C, Level 1).", ""),
    ("Previously irradiated bone", "With threatened or actual fracture: surgery and postoperative RT, or primary re-irradiation (8 Gy, 20 Gy in 5, 30 Gy in 10).", "Grade D, Level 5"),
    ("Postoperative RT", "30 Gy in 10 fractions in the absence of high-level comparative data (stated in the cord compression section); for pathological fracture, surgery followed by RT (no separate grade).", "Grade B, Level 1"),
    ("Soft-tissue extension", "RT covering the whole mass, for example 8 Gy, 20 Gy in 5 or 30 Gy in 10 fractions.", "Grade D, Level 5"),
], "From: Oldenburger E, Brown S, Willmann J, van der Velden JM, Spałek M, van der Linden YM, Kazmierska J, Menten J, Andratschke N, Hoskin P. ESTRO ACROP guidelines for external beam radiotherapy of patients with complicated bone metastases. Radiother Oncol 2022;173:240-253 ("
   + doi("10.1016/j.radonc.2022.06.002") + "; " + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A4252107/view", "full text") + "; "
   + a("https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2675607422", "citation") + "). Grading: Oxford CEBM. Summarised in NeoRO's words.")

ESMO = G("after:Guidelines", "ESMO 2020: bone health in cancer (radiotherapy and radionuclides)", [
    ("EBRT", "External beam RT remains the treatment of choice for localised moderate to severe bone pain from metastases.", "I, A"),
    ("Dose", "A single 8 Gy fraction is recommended for painful uncomplicated bone metastases.", "I, A"),
    ("Supportive care", "Prophylactic antiemetics and dexamethasone are recommended to minimise nausea, vomiting and pain flare.", "II, B"),
    ("Postoperative RT", "Postoperative RT should follow orthopaedic fixation of a long bone or spinal decompression and/or stabilisation.", "III, B"),
    ("Radium-223", "A valuable option for castration-resistant prostate cancer with symptomatic multiple skeletal metastases (bone-dominant disease) [I, A]; for now give it as a single agent, with an LHRH analogue, bone-targeted agents allowed [III, A].", ""),
    ("Narrative (no grade)", "Single-fraction re-irradiation is effective; SBRT gives pain relief and local control above 80%; strontium-89 and samarium-153 palliate pain but are limited by marrow toxicity and give no survival benefit. Hemibody RT is not mentioned.", ""),
    ("Bone-targeted agents (in brief)", "Zoledronate or denosumab for breast cancer [I, A] and castration-resistant prostate cancer [I, A] bone metastases; not for castration-sensitive prostate cancer except to prevent bone loss [I, B]; lung, renal and other solid tumours with clinically significant bone metastases and life expectancy of 3 months or more [I, B]; myeloma at diagnosis [I, A]; zoledronate 12-weekly after 3-6 months of monthly dosing [I, B]; denosumab 4-weekly [III, D]; dental evaluation [III, A]; vitamin D and calcium [I, A].", ""),
], "From: Coleman R, Hadji P, Body J-J, et al. Bone health in cancer: ESMO Clinical Practice Guidelines. Ann Oncol 2020;31(12):1650-1663 ("
   + doi("10.1016/j.annonc.2020.07.019") + "; " + a("https://iris.uniroma1.it/retrieve/1b997e88-73f1-46da-af33-fccb2fe6f3ff/Coleman_Bone_2020.pdf", "full text") + "). "
   + a("https://esmo.org/guidelines/supportive-and-palliative-care/bone-health-in-cancer-patients", "ESMO's guideline page") + " listed only this 2020 version in December 2026. Labels are [level of evidence, grade]. Summarised in NeoRO's words.")

RCR = G("after:Guidelines", "Royal College of Radiologists (UK): Radiotherapy dose fractionation, 4th edition, chapter 19", [
    ("Uncomplicated localised bone pain", "8 Gy single fraction, based on the meta-analyses of Gouveia 2021, Chow 2019 (cumulative) and Behroozian 2022.", "Grade A, Level 1a"),
    ("Re-treatment", "If significant pain persists after 4-6 weeks despite analgesia (about 25% may need it): 8 Gy in 1 or 20 Gy in 5 fractions (Level 1b evidence: SC.20).", "Grade B"),
    ("Neuropathic pain", "8 Gy single fraction (Roos 2005).", "Grade A"),
    ("Re-irradiation, complicated", "8 Gy in 1 (Grade B), or 20 Gy in 5 or in 8 fractions over the spinal cord (Grade B).", ""),
    ("Prophylaxis of pathological fracture", "8 Gy in 1 or 20 Gy in 5 fractions (common practice). High-risk features: more than 50% cortical destruction, more than 3 cm, axial cortical involvement more than 3 cm, multifocal lytic disease; consider fixation.", "Grade C; Level 5"),
    ("Inoperable established fracture", "8 Gy in 1 or 20 Gy in 5 fractions.", "Grade D"),
    ("Postoperative RT after fixation", "8 Gy in 1 or 20 Gy in 5 fractions; limited evidence and no consensus.", "Grade D"),
    ("Oligometastatic bone disease", "No SBRT schedule is given here; the chapter refers to the oligometastases chapter.", ""),
], "From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition. Chapter 19, Bone metastases, pp. 162-164 ("
   + a("https://www.rcr.ac.uk/media/bx5l5jjt/19-bone-metastases-radiotherapy-dose-fractionation-fourth-edition.pdf", "full chapter") + "; the year of publication is not printed on the chapter). Summarised in NeoRO's words.")

CHOOSING = G("after:Guidelines", "ASTRO Choosing Wisely (2014)", [
    ("Item 3", "Don't routinely use extended fractionation schemes (more than 10 fractions) for palliation of bone metastases.", ""),
], "From: Hahn C, Kavanagh B, Bhatnagar A, et al. Choosing wisely: the American Society for Radiation Oncology's top 5 list. Pract Radiat Oncol 2014;4(6):349-355 ("
   + doi("10.1016/j.prro.2014.06.003") + "; " + a("https://academicworks.medicine.hofstra.edu/publications/104", "abstract") + "). The item is quoted; the rest is in NeoRO's words.")

DOSE_TABLE = HTML("after:Guidelines", """<h4>Dose schedules in current guidelines, side by side</h4>
<p>Compiled by NeoRO from the guideline boxes on this page (labels as each guideline gives them). For the full wording see the boxes, and """ + PGUIDE + """ for palliative RT guidelines in general.</p>
<table class="wikitable">
<tr><th>Setting</th><th>ASTRO 2024</th><th>ESTRO-ACROP 2022</th><th>ESMO 2020</th><th>RCR 4th edition</th></tr>
<tr><td>Painful uncomplicated (conventional RT)</td><td>8 Gy/1, 20 Gy/5, 24 Gy/6 or 30 Gy/10 (Strong; High)</td><td>8 Gy/1 standard (A, 1)</td><td>8 Gy/1 [I, A]</td><td>8 Gy/1 (A, 1a)</td></tr>
<tr><td>Neuropathic pain</td><td>RT recommended (Strong; Moderate for neuropathic pain)</td><td>8 Gy/1 (A, 1b)</td><td>-</td><td>8 Gy/1 (A)</td></tr>
<tr><td>SBRT</td><td>12-16 Gy/1 non-spine, 24 Gy/2 spine (Strong; Moderate); preferred for selected patients (Conditional; Moderate)</td><td>Not routine for pain (A, 1); may be offered for oligometastases (B, 2b)</td><td>Narrative only</td><td>Refers to oligometastases chapter</td></tr>
<tr><td>Re-irradiation</td><td>Spine 8/1, 20/5, 24/6 or 20/8 (Strong; Moderate); non-spine 8/1, 20/5 or 24/6 (Strong; Moderate)</td><td>8 Gy/1 (A, 1)</td><td>Narrative only</td><td>8/1 or 20/5 (B)</td></tr>
<tr><td>Spinal cord compression, no surgery</td><td>8/1, 16/2, 20/5 or 30/10 (Strong; High)</td><td>8-10 Gy/1 if unfit for surgery (A, 1a)</td><td>-</td><td>-</td></tr>
<tr><td>Postoperative</td><td>Recommended (Strong; Low), dose not given in the summary read</td><td>30 Gy/10 (B, 1)</td><td>Should follow fixation [III, B]</td><td>8/1 or 20/5 (D)</td></tr>
<tr><td>Fracture prevention</td><td>-</td><td>8/1, 20/5 or 30/10 (C, 3)</td><td>-</td><td>8/1 or 20/5 (C)</td></tr>
<tr><td>Diffuse pain from many metastases</td><td>-</td><td>Single-fraction hemibody or wide-field RT (A, 1b)</td><td>Hemibody not mentioned</td><td>-</td></tr>
</table>
<p>A dash means the guideline gives no statement on that setting in the parts NeoRO read.</p>""")

# ---------------------------------------------------------------- endpoints

CONSENSUS26 = E("International Bone Metastases Consensus Working Party (second update, 2026)", "palliative RT endpoints for future trials in bone metastases; supersedes the 2012 update", [
    "Modified two-phase Delphi: 125 invited, 58 took part in phase I and 44 in phase II; consensus threshold 75%. Consensus on 38 of 49 statements (78%), 18 of them new or revised (journal abstract; the ASTRO 2025 congress abstract gave 37 of 48 and 16).",
    "International consensus on palliative radiotherapy endpoints for future clinical trials in bone metastases: a second update. Radiother Oncol 2026;214:111300 (online 22 November 2025). Authors per the ASTRO 2025 abstract: Oldenburger ESA, Jomy J, van der Velden JM, Lee SF, Wong HY, Spalek M, Marta GN, Simone CB II, Rembielak A, Hoskin P, van der Linden Y, Navarro Domènech I, Rades D, Chow E, Wong P, Raman S (author order of the journal paper not verified; DOI not shown).",
    ("Key points (ASTRO 2025 abstract):", [
        "Use the ESTRO-ACROP definitions of uncomplicated and complicated bone metastases; minimum baseline pain 2/10.",
        "Pain on a 0-10 scale with a body diagram; analgesics as oral morphine equivalents, recording adjuvant analgesics and steroids.",
        "Net pain relief introduced as an endpoint; quality of life and skeletal-related events as endpoints in all trials; stratify by tumour type and include all ages.",
        "Highly conformal techniques allowed, with the CTV limited to the affected bone or a GTV expansion.",
        "Pain flare assessed at 7-10 days; pain response at 1, 2 and 3 months; follow-up de-intensified after 6 months.",
        "Unresolved: the pre-treatment assessment window, the timing of the first assessment after RT (3 vs 7 days), and worst vs mean pain.",
    ]),
], read=[("abstract (UMC Utrecht)", "https://researchinformation.umcutrecht.nl/en/publications/international-consensus-on-palliative-radiotherapy-endpoints-for-/"),
         ("ASTRO 2025 abstract", "https://am25.astro.org/sessions/pqa-08-21641/international-consensus-on-palliative-radiotherapy-endpoints-for-bone-metastases-trials-secon-108340")],
   tags=["Consensus, not level 1", "Abstract only"])

CONSENSUS12 = E("International Bone Metastases Consensus Working Party (2012 update)", "palliative RT endpoints for trials in bone metastases; superseded by the 2026 second update above", [
    "Two-phase survey of 49 experts from ASTRO, ESTRO, the RANZCR Faculty of Radiation Oncology and CARO; consensus on response definitions, eligibility, re-irradiation, changes in systemic therapy and follow-up. Updates the 2002 consensus listed below.",
    "Chow E, Hoskin P, Mitera G, Zeng L, Lutz S, Roos D, et al. Update of the international consensus on palliative radiotherapy endpoints for future clinical trials in bone metastases. Int J Radiat Oncol Biol Phys 2012;82(5):1730-1737. " + doi("10.1016/j.ijrobp.2011.02.008") + ".",
], read=[("abstract (Duke)", "https://scholars.duke.edu/publication/744202")], tags=["Abstract only"])

ICPRE_MA = E("Meta-analysis of response by the international consensus endpoints (Int J Radiat Oncol Biol Phys 2022)", "pain response after conventional RT, initial and repeat", [
    "Systematic review and meta-analysis of prospective studies from 2002 to 2021 that used the International Consensus Pain Response Endpoints: 32 studies of initial RT and 3 of re-irradiation. Authors not seen on the page read.",
    ("Outcomes:", [
        "Initial RT: overall response 60.4% in evaluable patients (n=4,775; 95% CI 55.2-65.4) and 45.4% by intention to treat (n=6,775; 38.7-52.4).",
        "Re-irradiation: 70.8% evaluable (n=733; 15.7-96.9) and 62.2% by intention to treat (n=1,085; 5.3-98.0).",
        "No difference between randomised and non-randomised studies.",
    ]),
    "Conclusion: response for initial RT judged by these endpoints is lower than earlier estimates (previous meta-analyses 72-75% evaluable, 61-62% intention to treat), and the authors propose the figures as benchmarks.",
], read=[("digest (French National Cancer Institute)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-552/pain-response-rates-after-conventional-radiation-therapy-for-bone-metastases-assessed-using-the-international-consensus-pain-response-endpoints-a")],
   tags=["Meta-analysis", "Abstract only"])

# ---------------------------------------------------------------- fractionation meta-analyses

RICH = E("Rich 2018 (Radiother Oncol)", "updated meta-analysis, single vs multiple fractions", [
    "Systematic review and meta-analysis: 10 new randomised trials since 2010, 5 with adequate data, 29 randomised trials in all; random effects, Mantel-Haenszel odds ratios.",
    "Rich SE, Chow R, Raman S, Liang Zeng K, Lutz S, Lam H, Silva MF, Chow E. Update of the systematic review of palliative radiation therapy fractionation for bone metastases. Radiother Oncol 2018;126(3):547-557. " + doi("10.1016/j.radonc.2018.01.003") + ".",
    ("Outcomes (intention to treat):", [
        "Overall response 61% (1867/3059) single fraction vs 62% (1890/3040); complete response 23% vs 24%.",
        "Re-treatment at the same site 20% vs 8% (p<0.01).",
        "No significant difference in pathological fracture, cord compression at the index site or acute toxicity.",
        "As quoted by eviQ protocol 268 (version 7, 2025) for the 29-trial, 5,617-patient analysis, which it attributes to Chow et al. 2019 (secondary source, not read in the paper): overall response OR 0.98, p=0.36; re-treatment OR 2.42 (95% CI 1.87-3.12), p<0.01; fracture p=0.42; cord compression 2.8% vs 1.9% (p=0.13).",
        "A sensitivity analysis excluding patients without follow-up, as reported by Grosinger and Alcorn (Curr Oncol Rep 2024;26(4):400-408): overall response 74% vs 76%, a small but statistically significant difference in favour of multiple fractions.",
    ]),
    "Conclusion: similar pain control and toxicity, with more re-treatment after a single fraction.",
], read=[("record (British Library)", "https://eld.bl.uk/catalog/100103112571_0x000001"), ("Grosinger and Alcorn review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11021281/"),
         ("record (BVB)", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1994367468"), ("eviQ protocol 268", "https://www.eviq.org.au/radiation-oncology/palliative/268-palliative-bone-metastases-ebrt")],
   tags=["Meta-analysis", "Abstract only"])

CHOW19 = E("Chow R 2019 (Radiother Oncol)", "cumulative meta-analysis, single vs multiple fractions", [
    "Cumulative meta-analysis of 29 studies; Cochrane risk-of-bias tool; funnel plots.",
    "Chow R, Hoskin P, Schild SE, Raman S, Im J, Zhang D, Chan S, Chiu N, Chiu L, Lam H, Chow E, Lock M. Single vs multiple fraction palliative radiation therapy for bone metastases: cumulative meta-analysis. Radiother Oncol 2019;141:56-61. " + doi("10.1016/j.radonc.2019.06.037") + ".",
    "Outcomes: every endpoint except overall response in assessable patients kept the same conclusion over time; newer trials confirmed and refined the estimates; most studies were at low risk of bias. The abstract gives no effect sizes.",
    "Conclusion: a single fraction is as effective as multiple fractions, and further single- vs multiple-fraction trials are not a good use of resources.",
], read=[("abstract (University of Manchester)", "https://research.manchester.ac.uk/en/publications/15a13c06-dd49-409f-b4be-bd51a2f33d6b"), ("record (British Library)", "https://eld.bl.uk/catalog/100098090739_0x000001")],
   tags=["Meta-analysis", "Abstract only"])

CHOW12 = E("Chow 2012 (Clin Oncol)", "updated meta-analysis, single vs multiple fractions for uncomplicated bone metastases", [
    "Systematic review and meta-analysis of 25 randomised trials; random effects, Mantel-Haenszel odds ratios. Updates the 2007 review listed below.",
    "Chow E, Zeng L, Salvo N, Dennis K, Tsao M, Lutz S. Update on the systematic review of palliative radiotherapy trials for bone metastases. Clin Oncol (R Coll Radiol) 2012;24(2):112-124. " + doi("10.1016/j.clon.2011.11.004") + ".",
    ("Outcomes (intention to treat):", [
        "Overall response 1696/2818 (60%) single fraction vs 1711/2799 (61%); complete response 620/2641 (23%) vs 634/2622 (24%); no significant difference.",
        "Pathological fracture no different (p=0.72); cord compression a non-significant trend in favour of multiple fractions (p=0.13).",
        "Re-treatment 2.6 times more likely after a single fraction (95% CI 1.92-3.47; p<0.00001). Acute toxicity generally similar.",
    ]),
    "Conclusion: equal pain relief, with significantly more re-treatment after a single fraction.",
], read=[("abstract", "https://data.zhenzhi.com/details/1/892949893"), ("DARE summary (Epistemonikos)", "https://www.epistemonikos.org/en/documents/1db0b5566d4cfd502763b1c82cc93df39c34d475")],
   tags=["Meta-analysis", "Abstract only"])

SZE = E("Cochrane review (Sze 2002, edited 2011)", "single vs multifraction RT for metastatic bone pain", [
    "The same Cochrane review (CD004721) as the 2004 entry below; edited in Issue 5, 2011 with conclusions unchanged. 11 randomised trials, 3,435 patients (3,487 painful sites).",
    "Sze WM, Shelley M, Held I, Mason M. Palliation of metastatic bone pain: single fraction versus multifraction radiotherapy. Cochrane Database Syst Rev 2002, Issue 1: CD004721. " + doi("10.1002/14651858.CD004721") + ".",
    ("Outcomes:", [
        "Overall response 60% (1059/1779) single fraction vs 59% (1038/1769), OR 1.03 (95% CI 0.89-1.19); complete response 34% vs 32%, OR 1.11 (0.94-1.30).",
        "Re-treatment 21.5% (267/1240) vs 7.4% (91/1236), OR 3.44 (2.67-4.43); pathological fracture 3% vs 1.6%, OR 1.82 (1.06-3.11); cord compression OR 1.41 (0.72-2.75).",
    ]),
], read=[("abstract (Cochrane Library)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004721/pdf/CDSR/CD004721/CD004721_abstract.pdf")],
   tags=["Meta-analysis", "Abstract only", "Older review"])

CHOW17 = E("Chow R 2017 (Ann Palliat Med)", "single-fraction dose: 4, 6, 8 or 10 Gy", [
    "Systematic review and meta-analysis; 27 studies in the quantitative synthesis (searches to June 2016).",
    "Chow R, Hoskin P, Hollenberg D, Lam M, Dennis K, Lutz S, Lam H, Mesci A, DeAngelis C, Chan S, Chow E. Efficacy of single fraction conventional radiation therapy for painful uncomplicated bone metastases: a systematic review and meta-analysis. Ann Palliat Med 2017;6(2):125-142.",
    "Outcomes: 10 Gy and 6 Gy may give better overall and complete response than 8 Gy (few studies); in direct comparisons 8 Gy was better than 4 Gy and 6 Gy. The abstract gives no effect sizes.",
], read=[("abstract (University of Manchester)", "https://research.manchester.ac.uk/en/publications/efficacy-of-single-fraction-conventional-radiation-therapy-for-pa/")],
   tags=["Meta-analysis", "Abstract only"])

MIGLIORINI = E("Migliorini 2021 (Clin Exp Metastasis)", "Bayesian network meta-analysis: 8 Gy/1 vs 20 Gy/5 vs 30 Gy/10", [
    "Network meta-analysis of 15 randomised trials, 3,595 patients, mean follow-up 9.5 months.",
    "Migliorini F, Eschweiler J, Trivellas A, Driessen A, Knobe M, Tingart M, Maffulli N. Better pain control with 8-gray single fraction palliative radiotherapy for skeletal metastases: a Bayesian network meta-analysis. Clin Exp Metastasis 2021;38(2):197-208. "
    + doi("10.1007/s10585-020-10067-7") + ", " + pm(33559808) + ".",
    ("Outcomes (log odds ratios):", [
        "Pain response favoured 8 Gy, LOR -5.88 (95% CI -6.69 to -5.07); complete remission LOR -7.05 (-7.64 to -6.47).",
        "Re-irradiation LOR 2.97 (1.83-4.11), reported by the authors as lower with 8 Gy.",
        "Pathological fracture LOR 1.16 (-0.11 to 2.43) and cord compression LOR 1.31 (-1.14 to 3.76), confidence intervals crossing zero. Mean survival 7.93, 6.65 and 8.71 months (8, 20 and 30 Gy), not significant.",
    ]),
    "Conclusion (authors): 8 Gy in 1 fraction gives better pain control. Caution: this runs against every other meta-analysis, which show more re-irradiation after a single fraction, and the paper's discussion contradicts its own results on re-irradiation.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7987640/")], tags=["Network meta-analysis", "Conflicts with other meta-analyses"])

SAITO = E("Saito 2019 (Adv Radiat Oncol)", "single vs multiple fractions in non-randomised studies", [
    "Meta-analysis of 9 non-randomised studies.",
    "Saito T, Yamaguchi K, Toya R, Oya N. Single- versus multiple-fraction radiation therapy for painful bone metastases: a systematic review and meta-analysis of nonrandomized studies. Adv Radiat Oncol 2019;4(4):706-715. " + doi("10.1016/j.adro.2019.06.003") + ", " + pm(31673664) + ".",
    "Outcomes: overall response 67% (884/1321) single fraction vs 70% (953/1360), OR 0.85 (95% CI 0.66-1.08); complete response (5 studies) 26% vs 35%, OR 0.89 (0.70-1.13). All studies at serious risk of bias; the result was inconclusive.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6817531/")], tags=["Meta-analysis", "Non-randomised studies"])

BOMBOKA = E("Bomboka 2024 (J Med Imaging Radiat Oncol)", "palliative RT for painful bone metastases in low- and middle-income countries", [
    "Systematic review without meta-analysis (heterogeneity and risk of bias): 11 studies, 860 patients (6 randomised trials, 4 prospective non-randomised, 1 retrospective). GRADE certainty moderate in 1, low in 9, very low in 1.",
    "Bomboka VK, Galietta E, Donati CM, et al. Assessing the effectiveness of palliative radiotherapy for painful bone metastases in low- and middle-income countries: a systematic review. J Med Imaging Radiat Oncol 2024. " + doi("10.1111/1754-9485.13647") + ".",
    "Findings (medians of study-level rates): single fraction (8 Gy or 8-10 Gy x1) complete response 22% (11.5-37.1), partial 53.8%, overall about 75.8%; multiple fractions (30 Gy/10, 20 Gy/5, 27 Gy/3) complete response 19% (0-35.1), partial 65%, overall about 84%. The four randomised trials of single vs multiple fractions from these countries (each under 100 patients) found no significant difference in pain relief.",
], read=[("full text (University of Bologna)", "https://cris.unibo.it/retrieve/e11950fb-4cab-4af5-918b-eff7f13bbf76/J%20Med%20Imag%20Rad%20Onc%20-%202024%20-%20Kaganda%20Bomboka%20-%20Assessing%20the%20effectiveness%20of%20palliative%20radiotherapy%20for%20painful%20bone.pdf")],
   tags=["Systematic review, no pooling"])

BEHROOZIAN = E("Behroozian 2022 (Radiother Oncol)", "update of the systematic review and meta-analysis (editorial)", [
    "Behroozian T, Navarro I, Hoskin P, et al. Update on the systematic review/meta-analysis of uncomplicated bone metastases treated with external beam radiation. Radiother Oncol 2022;174:109-110. " + doi("10.1016/j.radonc.2022.07.010") + ", " + pm(35850265) + ". An editorial; no numbers were read. The RCR cites it as Level 1a support for 8 Gy.",
], read=[("record (MSKCC)", "https://synapse.mskcc.org/synapse/works/197180"), ("record (Utrecht University)", "https://dspace.library.uu.nl/handle/1874/448091")], tags=["Editorial"])

GOUVEIA = E("Gouveia 2021 (Radiother Oncol)", "critical review (not a meta-analysis)", [
    "Gouveia AG, Chan DCW, Hoskin PJ, et al. Advances in radiotherapy in bone metastases in the context of new target therapies and ablative alternatives: a critical review. Radiother Oncol 2021;163:55-67. " + doi("10.1016/j.radonc.2021.07.022") + ". It quotes re-treatment of 20% vs 8% after single vs multiple fractions, about 35% of patients having complicated bone metastases, and SABR local control above 80% in most studies.",
], read=[("abstract (British Library)", "https://eld.bl.uk/catalog/100146484934_0x000001")], tags=["Review", "Abstract only"])

# ---------------------------------------------------------------- randomised: pain flare, neuropathic pain, RTOG 97-14 subset

SC23 = E("NCIC CTG SC.23 (Canada, 23 centres; NCT01248585)", "dexamethasone vs placebo to prevent pain flare after a single 8 Gy", [
    "Double-blind, placebo-controlled phase 3, May 2011 - December 2014; 298 patients with painful bone metastases from non-haematological cancers. Dexamethasone 8 mg orally at least 1 hour before 8 Gy x1 (day 0), then 8 mg daily on days 1-4, vs placebo. Primary endpoint: pain flare on days 0-10 (worst pain up 2 points or more without less analgesia, or analgesia up 25% or more without less pain, then back to baseline or below), intention to treat, missing data counted as flare.",
    "Chow E, Meyer RM, Ding K, et al. Dexamethasone in the prophylaxis of radiation-induced pain flare after palliative radiotherapy for bone metastases: a double-blind, randomised placebo-controlled, phase 3 trial. Lancet Oncol 2015;16(15):1463-1472. " + doi("10.1016/S1470-2045(15)00199-0") + ".",
    "Outcomes: pain flare 26% (39/148) with dexamethasone vs 35% (53/150) with placebo; difference 8.9%, lower 95% confidence bound 0.0; one-sided p=0.05.",
    "Toxicity: with dexamethasone, 2 grade 3 and 1 grade 4 biochemical hyperglycaemia without clinical effects (none with placebo). Bone pain 41% vs 48%, fatigue 39% vs 34%, constipation 32% vs 26%, nausea 23% vs 24%, mostly grade 1-2.",
    "Conclusion: dexamethasone reduces radiation-induced pain flare.",
], read=[("abstract (McMaster)", "https://experts.mcmaster.ca/display/publication647261")], tags=["Abstract only"])

DEXA = E("Dutch DEXA study (NCT01669499)", "dexamethasone 8 mg for 4 days vs 8 mg once vs placebo", [
    "Multicentre double-blind placebo-controlled 3-arm randomised trial, January 2012 - April 2016; 295 patients (411 planned) having short-course palliative RT (1-6 fractions) for painful uncomplicated bone metastases. Arm A: dexamethasone 8 mg before RT then 3 daily doses; arm B: 8 mg once then 3 placebo doses; arm C: 4 placebo doses. Primary endpoint: pain flare (Chow criteria).",
    "van der Linden YM, Westhoff PG, Stellato RK, et al. Dexamethasone for the prevention of a pain flare after palliative radiotherapy for painful bone metastases: the multicenter double-blind placebo-controlled 3-armed randomized Dutch DEXA study. Int J Radiat Oncol Biol Phys 2020;108(3):546-553. " + doi("10.1016/j.ijrobp.2020.05.007") + ". Protocol: Westhoff PG et al. BMC Cancer 2014;14:347, " + doi("10.1186/1471-2407-14-347") + ", " + pm(24885354) + ".",
    ("Outcomes:", [
        "Pain flare 38% (A), 27% (B), 39% (C); p=0.07. Mean flare duration 2.1, 4.5 and 3.3 days; p=0.0567.",
        "Flares starting on days 2-5: 52%, 73% and 99%; p=0.02 (dexamethasone postponed onset). Pain scores on days 2-5 lower in arm A (p<0.001).",
    ]),
    "Toxicity: side effects similar across arms (details not read).",
    "Conclusion: insufficient evidence that dexamethasone reduced the incidence of pain flare.",
], read=[("excerpt (Leiden University)", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3455442/view"), ("protocol (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4031326/")],
   tags=["Abstract only", "Under-accrued: 295 of 411"])

VIANI = E("Viani 2021 meta-analysis (Rep Pract Oncol Radiother)", "prophylactic corticosteroids for pain flare", [
    "Meta-analysis of 3 randomised trials, 713 patients; searches to June 2020.",
    "Viani GA, Pavoni JF, Issa De Fendi L. Prophylactic corticosteroid to prevent pain flare in bone metastases treated by radiotherapy. Rep Pract Oncol Radiother 2021;26(2):218-225. " + doi("10.5603/RPOR.a2021.0031") + ", " + pm(34211772) + ".",
    "Outcomes: early pain flare 20.5% (51/248) vs 32% (80/250), OR 0.55 (95% CI 0.36-0.82), p=0.002. Mean days with flare reduced to 1.6 (1.3-1.9), p=0.0001. No flare and no pain progression OR 1.63 (1.14-2.32), p=0.007. No significant effect on pain progression or late flare.",
    "Conclusion: corticosteroids reduce early pain flare and flare days, not late flare or pain progression.",
], read=[("abstract (Via Medica)", "https://journals.viamedica.pl/rpor/article/view/75366")], tags=["Meta-analysis", "Abstract only"])

SALAR = E("Salar 2025 meta-analysis (BMJ Support Palliat Care)", "glucocorticoids for pain flare prophylaxis", [
    "Systematic review and meta-analysis of randomised trials (searches to August 2024): 4 trials, 765 patients (3 dexamethasone vs placebo, 1 methylprednisolone vs placebo); random effects. Risk of bias low in 2, moderate in 1, high in 1.",
    "Salar M, Salar H, Ali SMF, et al. Glucocorticoids for pain flare prophylaxis after palliative radiotherapy for bone metastases: a systematic review and meta-analysis of randomised controlled trials. BMJ Support Palliat Care 2025 (article spcare-2025-005680; volume, pages and DOI not on the page read).",
    "Outcomes: flare incidence RR 0.59 (95% CI 0.35-0.98); risk difference -0.13 (-0.24 to -0.02).",
    "Conclusion: randomised evidence supports glucocorticoid prophylaxis.",
], read=[("abstract (Aga Khan University)", "https://scholars.aku.edu/en/publications/glucocorticoids-for-pain-flare-prophylaxis-after-palliative-radio/")], tags=["Meta-analysis", "Abstract only"])

TROG9605 = E("TROG 96.05 (Australia 11, New Zealand 3, UK 1 centres)", "8 Gy/1 vs 20 Gy/5 for neuropathic pain from bone metastases: additional figures", [
    "Already listed below; these are figures the wikibook entry lacks. Randomised, 272 patients (137 vs 135), February 1996 - December 2002; radiologically confirmed bone metastases with neuropathic pain, no cord or cauda equina compression; primaries lung 31%, prostate 29%, breast 8%; spine 89%, rib 9%. Primary endpoints: pain response within 2 months and time to treatment failure; non-inferiority hypothesis.",
    "Roos DE, et al. Radiother Oncol 2005;75(1):54-63. " + pm(15878101) + ". Median overall survival 4.8 months (95% CI 4.2-5.7).",
    "Outcomes (intention to treat): overall response 53% (45-62) vs 61% (53-70), p=0.18; complete response 26% vs 27%, p=0.89; median time to treatment failure 2.4 vs 3.7 months, HR 1.35 (0.99-1.85), log-rank p=0.056. No significant differences in re-treatment, cord compression or pathological fracture.",
    "Conclusion: 8 Gy in 1 was not shown to be as effective as 20 Gy in 5, nor was it significantly worse; differences were small. ESTRO-ACROP 2022 and the RCR recommend a single 8 Gy for neuropathic pain (guideline boxes under Guidelines).",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-15878101")], tags=["Abstract only"])

RTOG9714V = E("RTOG 97-14 vertebral subset (Howell 2013)", "8 Gy/1 vs 30 Gy/10 for painful vertebral metastases", [
    "Subset of the RTOG 97-14 trial listed below (898 patients with breast or prostate cancer): 235 patients with painful vertebral metastases.",
    "Howell DD, James JL, Hartsell WF, et al. Cancer 2013;119(4):888-896. " + doi("10.1002/cncr.27616") + ".",
    "Outcomes: pain response at 3 months 70% vs 62% (p=0.59); acute grade 2-4 toxicity 10% vs 20% (p=0.01); re-treatment at 3 years 15% vs 5% (p=0.01); no myelopathy; median overall survival 9.3 vs 10.6 months (p=0.51).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5746185"), ("record (Penn State)", "https://pure.psu.edu/en/publications/single-fraction-radiotherapy-versus-multifraction-radiotherapy-fo/")])

RTOG9714C = E("RTOG 97-14 (NCT00003162; Hartsell 2005)", "8 Gy/1 vs 30 Gy/10: full citation and figures the wikibook entry lacks", [
    "Already listed below. Phase III; breast or prostate cancer with 1-3 painful sites and moderate to severe pain; 455 patients 8 Gy x1 vs 443 30 Gy in 10 fractions; Brief Pain Inventory at 3 months.",
    "Hartsell WF, Scott CB, Bruner DW, Scarantino CW, Ivker RA, Roach M 3rd, Suh JH, Demas WF, Movsas B, Petersen IA, Konski AA, Cleeland CS, Janjan NA, DeSilvio M. Randomized trial of short- versus long-course radiotherapy for palliation of painful bone metastases. J Natl Cancer Inst 2005;97(11):798-804. " + doi("10.1093/jnci/dji139") + ", " + pm(15928300) + ".",
    "Outcomes: overall response 66%; complete response 15% vs 18% and partial 50% vs 48% (p=0.6); 33% off narcotics at 3 months; pathological fracture 5% vs 4%; re-treatment 18% vs 9% (p<0.001).",
    "Toxicity: acute grade 2-4 toxicity 10% vs 17% (difference 7%, 95% CI 3-12%; p=0.002); late toxicity 4% in both arms.",
], read=[("abstract (Mayo Clinic)", "https://mayoclinic.elsevierpure.com/en/publications/randomized-trial-of-short-versus-long-course-radiotherapy-for-pal"),
         ("citation (UCSF)", "https://cancer.ucsf.edu/node/213621"), ("record with DOI (Jio Institute)", "https://searchworks.jioinstitute.edu.in/articles/cmedm__15928300")],
   tags=["Abstract only"])

SHARON = E("SHARON Bone (Italy, 4 centres; NCT03503682)", "accelerated 20 Gy in 4 fractions (5 Gy twice daily over 2 days) vs 30 Gy in 10 fractions for complicated bone metastases", [
    "Open-label randomised phase III non-inferiority trial, February 2018 - November 2021; 83 patients (42 SHARON, 41 standard). Painful complicated bone metastases (neuraxis involvement, pathological fracture and/or soft-tissue component), NRS 2 or more, ECOG under 4, no previous RT to the site. Primary endpoint: pain response at 1 month (NRS; complete = 0, partial = fall of 2 or more); non-inferiority margin 13% (absolute, from an expected 65%), one-sided alpha 0.05, power 65%.",
    "Zamagni A, Siepe G, Gibertoni D, Donati CM, Cellini F, Fiorica F, Pezzulla D, Deodato F, Candoli F, Bisello S, Scirocco E, Manfrida S, Gabbani M, Cilla S, Macchia G, Morganti AG. Accelerated radiotherapy for complicated bone metastases: SHARON Bone randomized phase III trial shows non-inferiority compared to standard palliative fractionation (NCT03503682). Cancers (Basel) 2025;17(12):2000. " + doi("10.3390/cancers17122000") + ". Visits at 1, 2, 3, 6 and 12 months.",
    ("Outcomes (SHARON vs 30 Gy/10):", [
        "Overall pain response, intention to treat, 71.4% vs 63.4% (p=0.436); per protocol 78.9% vs 74.3% (p=0.638). Complete response 26.2% vs 19.5%. Response including the analgesic score 61.9% vs 46.3% (p=0.155). No confidence intervals reported.",
        "RT not completed 0% vs 12.2% (p=0.026). Re-treatment 7.1% vs 14.6% (p=0.313). Overall survival no different (log-rank p=0.335; about half the patients had died by about 6 months).",
    ]),
    "Toxicity: any acute toxicity 31.0% vs 43.9% (p=0.190); grade 3 events 4.8% with SHARON; grade 4 vertebral fractures 4.8% in the standard arm, judged unlikely to be RT-related; no late toxicity. Quality of life to be published separately.",
    "Conclusion: the 2-day schedule was non-inferior for pain response at 1 month, safe and had fewer interruptions; the trial was small, had low power (65%) and high attrition.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12190215")], tags=["Phase III, small and underpowered"])

LIAKOULI = E("Athens (Liakouli 2024)", "8 Gy/1 vs 20 Gy/5 vs 30 Gy/10 for osteolytic bone metastases: remineralisation", [
    "Randomised, 3 arms; 93 patients randomised (28, 33 and 32 analysed). Endpoints: bone density on CT (relative electron density), quality of life (QLQ-C30), pain and symptoms.",
    "Liakouli Z, Zygogianni A, Georgakopoulos I, Mystakidou K, Kouvaris J, Antypas C, Nikoloudi M, Kouloulias V. Osteolytic bone metastasis: different radiotherapy fractionation schedules compared clinically and radiographically. Curr Oncol 2024;31(6):3064-3072. " + doi("10.3390/curroncol31060233") + ".",
    "Outcomes: relative electron density at 3 months higher after 30 Gy/10 than after 8 Gy/1 (p=0.014; overall Kruskal-Wallis p=0.047). Quality of life and symptom scores improved in all groups (p<0.001), with no between-group difference reported.",
], read=[("full text (MDPI)", "https://mdpi.com/1718-7729/31/6/233")], tags=["Small randomised trial", "Patient numbers do not reconcile in the source"])

RIB = E("RIB (UK, 58 centres; ISRCTN86185157)", "single-dose ibandronate 6 mg IV vs 8 Gy x1 for localised metastatic bone pain in prostate cancer", [
    "Open-label randomised phase III non-inferiority trial, April 2003 - November 2009; 470 men with prostate cancer (235 per arm) referred for palliative RT for localised bone pain, life expectancy over 3 months (breast and lung cancer were recruited at first, then excluded for poor accrual). 8 Gy x1 vs ibandronate 6 mg IV over 15 minutes. Primary endpoint: pain response at 4 weeks (WHO analgesic ladder and Effective Analgesic Score); non-inferiority margin 15% (90% CI). Sample size reduced from 580 to 470 after an interim analysis.",
    "Hoskin P, Sundar S, Reczko K, Forsyth S, Mithal N, Sizer B, Bloomfield D, Upadhyay S, Wilson P, Kirkwood A, Stratford M, Jitlal M, Hackshaw A. A multicenter randomized trial of ibandronate compared with single-dose radiotherapy for localized metastatic bone pain in prostate cancer. J Natl Cancer Inst 2015;107(10):djv197. " + doi("10.1093/jnci/djv197") + ". Median follow-up 11.7 months; 84% had died by June 2012.",
    ("Outcomes (ibandronate vs RT, worst pain, intention to treat):", [
        "WHO response at 4 weeks 49.5% vs 53.1%, difference -3.7% (90% CI -12.4 to 5.0), p=0.49; at 12 weeks 56.1% vs 49.4%, +6.7% (-2.6 to 16.0); at 26 weeks 48.8% vs 52.8% (p=0.53).",
        "Effective Analgesic Score response at 4 weeks 52.7% vs 60.2%, -7.5% (-15.7 to 0.7), p=0.14, the lower bound just outside the margin; at 12 weeks 56.7% vs 60.2%. RT relieved pain faster in the first 4 weeks (p=0.04).",
        "Crossover or re-treatment 31% after starting ibandronate vs 24% after starting RT. Overall survival median 12.9 vs 12.2 months, HR 0.89 (95% CI 0.73-1.09), p=0.25.",
    ]),
    "Toxicity: diarrhoea 6% vs 12% (p=0.014); nausea 18% vs 26% (p=0.058); other toxicities 19% vs 9% (p=0.001); any 39% vs 41%. Quality of life no different except social well-being at 12 weeks.",
    "Conclusion: a single ibandronate infusion gave outcomes similar to 8 Gy x1, RT may relieve pain faster in the first 4 weeks, and ibandronate could be considered where RT is not available.",
], read=[("author accepted manuscript (UCL Discovery)", "https://discovery.ucl.ac.uk/10204827/1/Hackshaw_Hoskin%2014-0207%20trk%20chg%201.pdf"), ("record (UCL Discovery)", "https://discovery.ucl.ac.uk/id/eprint/10204827")])

# ---------------------------------------------------------------- prophylactic RT

GILLESPIE = E("MSKCC-led multicentre (Gillespie 2024; NCT03523351)", "prophylactic RT vs standard of care for asymptomatic high-risk bone metastases: full entry", [
    "Randomised phase II, May 2018 - August 2021; 78 adults with widely metastatic (more than 5 sites) solid tumours and at least one asymptomatic high-risk bone metastasis (122 lesions). High risk: bulky 2 cm or more; hip, shoulder or sacroiliac involvement; long-bone involvement of 1/3-2/3 of cortical thickness; junctional spine and/or posterior element involvement. Unstable lesions needing surgery (by Mirels score, or SINS 13 or more) were excluded. RT to all high-risk lesions vs standard of care, 1:1, stratified by histology and planned systemic therapy; common schedules 27 Gy/3, 20 Gy/5, 8 Gy/1 and 30 Gy/10. Primary endpoint: skeletal-related events (fracture, cord compression, orthopaedic surgery, palliative RT for pain) per lesion at 1 year. 73 patients evaluable (62 RT vs 49 standard-of-care lesions).",
    "Gillespie EF, Yang JC, Mathis NJ, et al. Prophylactic radiation therapy versus standard of care for patients with high-risk asymptomatic bone metastases: a multicenter, randomized phase II clinical trial. J Clin Oncol 2024;42(1):38-46. " + doi("10.1200/JCO.23.00753") + ", " + pm(37748124) + ". Reply to correspondence: J Clin Oncol 2024;42(11):1328-1329, " + doi("10.1200/JCO.23.02566") + ", " + pm(38320232) + ". Median follow-up 2.5 years.",
    ("Outcomes:", [
        "Skeletal-related events at 1 year 1.6% (1/62 lesions) with RT vs 29% (14/49), p<0.001; excluding palliative RT events 0% vs 12%, p=0.008. Time to event HR 0.09 (95% CI 0.01-0.66), p=0.018.",
        "Hospitalisation for skeletal events 0/35 vs 4/36 (11%), p=0.045.",
        "Overall survival median 1.7 vs 1.0 years, HR 0.49 (0.27-0.89), p=0.018 (multivariable HR 0.46, p=0.01).",
        "Pain (BPI) no different at 3 and 6 months, better at 12 months (-2.0; -3.9 to -0.1; p=0.039). EQ-5D-5L and opioid-free survival not different.",
    ]),
    "Toxicity: no grade 3 or worse RT-related events; grade 2 or worse 13% with RT vs 3%.",
    "Conclusion: prophylactic RT reduced skeletal events and hospitalisations; the survival benefit is promising but preliminary (the trial was not powered for it, and correspondence noted an imbalance in high-risk lesions, 41% vs 23%); a phase III trial is needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10730067/"), ("reply to correspondence (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11095854")], tags=["Randomised phase II"])

PREEMPT = E("NRG-CC014 PREEMPT (NCT06745024)", "RT plus usual care vs usual care for high-risk asymptomatic bone metastases", [
    "Pragmatic phase III through NCORP. RT in a single day or up to 5 fractions (SBRT or conventional). Stratified by use of bone-modifying agents and histology (breast or prostate vs other). High risk by location (hip, shoulder, long bones, certain spinal levels) or size 2 cm or more. Primary endpoint: skeletal-related events excluding RT for pain alone. Principal investigators Erin Gillespie and Jonathan Yang. Activated about May 2025; the NCI page listed it as active, not recruiting in December 2026.",
], read=[("NRG Oncology", "https://www.nrgoncology.org/Home/News/Post/nrg-cc014-the-preempt-study/"), ("NCI trial page", "https://www.prevention.cancer.gov/clinical-trials/clinical-trials-search/nct06745024")],
   tags=["Protocol only / ongoing"])

# ---------------------------------------------------------------- postoperative RT

WILLEUMIER = E("Willeumier 2016 systematic review (Radiother Oncol)", "postoperative RT after fixation of impending or actual long-bone pathological fractures", [
    "Systematic review that found only 2 retrospective cohorts (64 and 110 patients; postoperative RT in 55% and 28%, at the surgeon's discretion).",
    "Willeumier JJ, van der Linden YM, Dijkstra PDS. Lack of clinical evidence for postoperative radiotherapy after surgical fixation of impending or actual pathologic fractures in the long bones in patients with cancer; a systematic review. Radiother Oncol 2016. " + pm(27524407) + ".",
    "Findings: the first study reported better function, fewer re-interventions and better survival with postoperative RT; the second found no difference in complications. Evidence quality very low (indication bias, small samples).",
    "Conclusion: insufficient evidence to decide whether postoperative RT should be standard.",
], read=[("abstract (theMednet)", "https://www.themednet.org/publications/lack-of-clinical-evidence-for-postoperative-radiotherapy-after-surgical-fixation-of-impending-or-actual-pathologic-fractures-in-the-long-bones-in-patients-with-cancer-a-systematic-review")],
   tags=["Systematic review", "Abstract only"])

NGUYEN_TK = E("Nguyen TK 2023 (Cancers)", "narrative review of postoperative RT for non-spine bone metastases", [
    "Nguyen TK, Ramadan S, Arifin AJ. The role of post-operative radiotherapy for non-spine bone metastases (NSBMs). Cancers (Basel) 2023;15(13):3315. " + doi("10.3390/cancers15133315") + ", " + pm(37444424) + ". Six retrospective studies, no randomised trials: local control 20%-95.6%; in Rosen et al., local recurrence 12% vs 21% at 1 year and 16% vs 41% at 2 years with full vs partial coverage of the hardware; in Townsend et al., second surgery 15% after surgery alone vs 3% with postoperative RT. Schedules 8 Gy/1, 20 Gy/5, 30-45 Gy/10; the authors suggest RT within about 5 weeks of surgery, covering all the hardware.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10341253")], tags=["Narrative review", "Not level 1"])

PORTRAIT = E("PORTRAIT (UK; NIHR HTA NIHR159676, York Trials Unit)", "postoperative RT vs no RT after surgery for long-bone metastatic fracture", [
    "Multicentre non-inferiority randomised trial with an internal pilot and economic evaluation; 350 adults after surgery for a pathological or impending long-bone fracture. Control: postoperative RT 4-10 weeks after surgery; experimental: no RT, with monitoring and RT on local progression. Primary outcome: BPI pain interference at 4 months. Recruitment planned from June 2025 for about 30 months; funded September 2024 - May 2029.",
], read=[("York Trials Unit", "https://www.york.ac.uk/healthsciences/research/trials/ytutrialsandstudies/trials/portrait/")], tags=["Protocol only / ongoing"])

# ---------------------------------------------------------------- SBRT vs conventional RT

NGUYEN19 = E("MD Anderson (Nguyen 2019)", "single-fraction SBRT 12 or 16 Gy vs 30 Gy/10 for predominantly non-spine bone metastases", [
    "Randomised, non-blinded phase 2 non-inferiority trial (phase 2 part of a phase 2/3), single institution, September 2014 - June 2018; 160 patients (81 SBRT, 79 multifraction). SBRT 12 Gy x1 for lesions 4 cm or more, 16 Gy x1 for smaller lesions, vs 30 Gy in 10 fractions. Pain 2/10 or more, life expectancy over 3 months. Primary endpoint: pain response (complete plus partial, international consensus criteria), non-inferiority margin 10%.",
    "Nguyen QN, Chun SG, Chow E, et al. Single-fraction stereotactic vs conventional multifraction radiotherapy for pain relief in patients with predominantly nonspine bone metastases: a randomized phase 2 trial. JAMA Oncol 2019;5(6):872-878. " + doi("10.1001/jamaoncol.2019.0192") + ", " + pm(31021390) + ". "
    "Correction: JAMA Oncol 2021;7(10):1581 (" + doi("10.1001/jamaoncol.2021.3081") + ", " + pm(34383015) + "), stating that the reported primary and secondary outcomes were inconsistent with the approved protocol and that the table had numerical errors (corrected values not given in the notice). Assessments to 12 months; median overall survival 6.7 months in both arms.",
    ("Outcomes (intention to treat, SBRT vs multifraction):", [
        "Pain response at 2 weeks 42% vs 24% (p=0.03); 1 month 44% vs 30% (p=0.18); 3 months 38% vs 21% (p=0.05); 6 months 23% vs 21% (p=0.89); 9 months 21% vs 15% (p=0.06).",
        "Per protocol: 3 months 72% (31/43) vs 49% (17/35), p=0.03; 9 months 77% vs 46% (p=0.04 in the text, 0.03 in the abstract).",
        "Local progression-free survival 100% vs 90.5% at 1 year and 100% vs 75.6% at 2 years (p=0.01). Re-irradiation 0% vs 3.3% at 1 year (p=0.10).",
    ]),
    "Toxicity: no significant differences; grade 3 nausea 1.2% vs 5.0%, grade 3 vomiting 0% vs 2.5%, grade 3 fatigue 9.9% vs 5.1%; fracture 1.2% vs 0%.",
    "Conclusion: SBRT was non-inferior, and the authors suggest it for patients with a long expected survival; a phase 3 trial is needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6487911"), ("correction (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8531989")],
   tags=["Randomised phase II", "Correction published"])

BERWOUTS = E("Ghent (Berwouts 2015)", "FDG-PET dose painting by numbers: 8 Gy conventional vs 8 Gy dose painting vs 16 Gy dose painting", [
    "Three-arm blinded randomised phase II; 45 patients with painful uncomplicated bone metastases. Arm A 8 Gy x1 conventional; arm B 8 Gy x1 dose painting (6-10 Gy); arm C 16 Gy x1 dose painting. Primary endpoint: overall pain response at 1 month (pick-the-winner).",
    "Berwouts D, De Wolf K, Lambert B, et al. Biological 18[F]-FDG-PET image-guided dose painting by numbers for painful uncomplicated bone metastases: a 3-arm randomized phase II trial. Radiother Oncol 2015;115(2):272-278. " + doi("10.1016/j.radonc.2015.04.022") + ", " + pm(25981049) + ".",
    "Outcomes: overall response 8/15 (53%) A, 12/15 (80%) B, 9/15 (60%) C; OR B vs A 3.5 (95% CI 0.44-17.71, p=0.12); C vs A 1.31 (0.31-5.58, p=0.71).",
    "Conclusion: the 8 Gy dose-painting arm was selected for phase III.",
], read=[("abstract (Jio Institute)", "https://searchworks.jioinstitute.edu.in/articles/cmedm__25981049")], tags=["Randomised phase II", "Abstract only"])

SAKR = E("Cairo (Sakr 2020)", "27 Gy/3 vs 20 Gy/5", [
    "Randomised pilot phase II, single centre, May 2018 - January 2019; 22 patients (12 vs 10) with 3 or fewer metastases, KPS 40 or more; fracture, cord compression and lesions within 5 mm of the cord excluded. Primary endpoint: pain relief (NRS) at 3 months. Sakr A, Hashem WB, Ebrahim N, Mashhour KN. Asian Pac J Cancer Prev 2020;21(6):1807-. " + doi("10.31557/APJCP.2020.21.6.1807") + ".",
    "Partial relief at 3 months 75% (9/12) vs 80% (8/10), p=0.6; no complete responses; immediate partial relief 8% vs 70% (p=0.06).",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7568878/")], tags=["Randomised pilot", "Very small"])

BINDELS = E("Bindels 2024 meta-analysis (JAMA Netw Open)", "SBRT vs conventional RT for painful bone metastases, 8 randomised trials", [
    "Systematic review and meta-analysis (PROSPERO CRD42021264315), searches to 5 June 2023; 18 comparative studies, 8 randomised trials meta-analysed (1,090 randomised; 980 treated as allocated: 518 SBRT, 462 conventional): Nguyen 2019, Sprave 2018, Berwouts 2015, Pielkenrood 2021 (VERTICAL), Sakr 2020, Sahgal 2021 (SC.24), Ryu 2023 (RTOG 0631) and Mercier 2023 (ROBOMET).",
    "Bindels BJJ, Mercier C, Gal R, et al. Stereotactic body and conventional radiotherapy for painful bone metastases: a systematic review and meta-analysis. JAMA Netw Open 2024 (published 12 February 2024). " + doi("10.1001/jamanetworkopen.2023.55409") + ".",
    ("Outcomes:", [
        "Overall pain response (intention to treat): RR 1.14 (95% CI 0.99-1.30) at 1 month, 1.19 (0.96-1.47) at 3 months, 1.22 (0.96-1.54) at 6 months, not significant. Per protocol, pooled response 52% at 1, 3 and 6 months with conventional RT vs 62%, 64% and 62% with SBRT; RR at 1 month 1.17 (1.01-1.36).",
        "Complete pain response (intention to treat): RR 1.43 (1.02-2.01) at 1 month, 1.80 (1.16-2.78) at 3 months, 2.47 (1.24-4.91) at 6 months. Per protocol 18%, 16% and 18% with conventional RT vs 26%, 31% and 48% with SBRT.",
        "No association between SBRT EQD2 and response. No significant differences in toxicity (6 trials), pathological fracture (6) or overall survival (7); quality of life comparable.",
    ]),
    "Conclusion: SBRT does not improve overall pain response but gives more complete pain responses; the data do not support routine SBRT for all patients, and an individual patient data meta-analysis is planned to find subgroups.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10862159/")], tags=["Meta-analysis"])

ITO = E("Ito 2022 meta-analysis (Radiat Oncol)", "SBRT vs conventional RT for painful bone metastases, 7 randomised trials", [
    "Systematic review and meta-analysis, PubMed to 22 January 2022; 7 randomised trials (2 phase III, 5 phase II), 964 patients (522 SBRT, 442 conventional): Nguyen 2019, Berwouts 2015, Ryu 2019 (RTOG 0631 abstract), Sakr 2020, Sahgal 2021, Pielkenrood 2021 and Sprave 2018. Random-effects risk ratios.",
    "Ito K, Saito T, Nakamura N, Imano N, Hoskin P. Stereotactic body radiotherapy versus conventional radiotherapy for painful bone metastases: a systematic review and meta-analysis of randomised controlled trials. Radiat Oncol 2022 (published 13 September 2022). " + doi("10.1186/s13014-022-02128-w") + ".",
    ("Outcomes:", [
        "Overall response at 3 months (intention to treat, primary) 45% vs 36%, RR 1.19 (95% CI 0.93-1.53), p=0.14, I2 37%; evaluable patients 62% vs 54%, RR 1.09 (0.84-1.42), p=0.45.",
        "Complete response at 3 months (4 studies) 31% vs 13%, RR 2.42 (1.60-3.66), p=0.01. Overall response at 6 months 28% vs 21%, RR 1.24 (0.82-1.87), p=0.20.",
        "Spine subgroup: overall response at 3 months RR 1.14 (0.71-1.84); complete response at 3 months 35% vs 14%, RR 2.52.",
    ]),
    "Toxicity: no myelopathy; pathological fracture 5.6% vs 7.5%; vertebral compression fracture 6.6% vs 10.0%; grade 3 or worse adverse events 5.8% vs 5.1%. No consistent difference in quality of life or overall survival.",
    "Conclusion: superiority of SBRT for overall pain response was not confirmed; safety was comparable.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9472415/")], tags=["Meta-analysis"])

WANG = E("Wang 2022 meta-analysis (Front Oncol)", "SBRT vs conventional RT, 4 randomised trials", [
    "Systematic review and meta-analysis (to 1 May 2022); 4 randomised trials, 533 patients (Pielkenrood 2021, Sahgal 2021, Nguyen 2019, Sprave 2018), 3 in the primary intention-to-treat analysis.",
    "Wang Z, Li L, Yang X, et al. Efficacy and safety of stereotactic body radiotherapy for painful bone metastases: evidence from randomized controlled trials. Front Oncol 2022 (published 19 October 2022). " + doi("10.3389/fonc.2022.979201") + ".",
    "Outcomes: pain response at 3 months RR 1.41 (95% CI 1.12-1.77), I2 0%, p=0.003; at 1 month RR 1.19 (0.91-1.54), p=0.201; at 6 months RR 1.25 (0.93-1.69), p=0.140. Oral morphine equivalent WMD -1.11 (-17.51 to 15.28), p=0.894. Adverse events RR 0.72 (0.46-1.14), p=0.162.",
    "Conclusion: better pain relief at 3 months with SBRT without more adverse events; the evidence base is small.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9627033/")], tags=["Meta-analysis"])

APPRAISAL = ("Figures from a critical appraisal of the four 2022-2023 meta-analyses (Wong HCY, Chan AW, Johnstone P, et al. Ann Palliat Med 2023;12(6):1318-1330, "
             + doi("10.21037/apm-23-218") + "), not read in the meta-analysis itself. The appraisal found that the four (Ito, Lee, Song, Wang) drew on 7 randomised trials and that 3-month pain response was better with SBRT in Song and Wang but not in Ito or Lee.")
APPRAISAL_LINK = ("critical appraisal (AME)", "https://apm.amegroups.org/article/view/114330/html")

LEE22 = E("Lee 2022 meta-analysis (Crit Rev Oncol Hematol)", "SBRT vs conventional RT for painful bone metastases, randomised trials", [
    "Lee CC, Soon YY, Cheo T, et al. Stereotactic body radiation therapy versus conventional external beam radiation therapy for painful bone metastases: a systematic review and meta-analysis of randomized trials. Crit Rev Oncol Hematol 2022;178:103775. " + doi("10.1016/j.critrevonc.2022.103775") + ".",
    "Outcomes: overall pain response at 3 months not significantly better with SBRT; local progression OR 0.19, p<0.01, in favour of SBRT (from the Nguyen and Sahgal trials).",
    APPRAISAL,
], read=[APPRAISAL_LINK], tags=["Meta-analysis", "Figures second-hand"])

SONG23 = E("Song 2023 meta-analysis (Int J Radiat Oncol Biol Phys)", "SBRT vs conventional RT for pain relief from bone metastases", [
    "Song X, Wei J, Sun R, et al. Stereotactic body radiation therapy versus conventional radiation therapy in pain relief for bone metastases: a systematic review and meta-analysis. Int J Radiat Oncol Biol Phys 2023;115:909-921. " + doi("10.1016/j.ijrobp.2022.10.017") + ". It excluded the RTOG 0631 abstract.",
    "Outcomes: overall pain response at 3 months better with SBRT; local progression-free survival pooled HR 0.18, p=0.334 (confidence interval not given).",
    APPRAISAL,
], read=[APPRAISAL_LINK], tags=["Meta-analysis", "Figures second-hand"])

WONG25 = E("Wong 2025 (Ann Palliat Med)", "update of the spine SBRT meta-analysis adding RTOG 0631 complete-response data and DOSIS", [
    "Wong HCY, Lee SF, Ryu S, et al. Impact of recent clinical trials on meta-analysis of stereotactic body radiation therapy for spine metastases and urgent call for consistent study endpoints. Ann Palliat Med 2025;14(2):155-159. " + doi("10.21037/apm-24-145") + ".",
    "Complete response in RTOG 0631 38.4% vs 46.1% at 3 months and 51.5% vs 56.4% at 6 months; in DOSIS 19.4% vs 16.1% at 3 months (p=0.73) and 22.2% vs 29.0% at 6 months (p=0.53). With these added, the pooled complete response at 3 and 6 months was no longer significant (I2 72% and 68%). In a network meta-analysis only 24 Gy in 2 fractions (SC.24) was better than conventional RT at 3 months. Updates the 2023 meta-analysis on the " + SRS + " page.",
], read=[("full text (AME)", "https://apm.amegroups.org/article/view/136221/html"), ("record (Utrecht University)", "https://dspace.library.uu.nl/handle/1874/461110")],
   tags=["Meta-analysis", "Brief report", "Spine only"])

CCTG_NONSPINE = E("CCTG phase III, non-spine (NCT06391242)", "20 Gy/5 vs SBRT 30 Gy/5 or 35 Gy/5 for a painful non-spine bone metastasis", [
    "Open-label randomised phase III at 16 Canadian sites, target 230 patients. Dominant painful non-spine bone metastasis (BPI worst pain 2 or more), expected survival over 6 months, ECOG 0-2; hands, feet, cranium, spine and sacrum excluded. Primary endpoint: complete pain response. Started 7 March 2025; primary completion July 2027 per the registry. Presented as a trial in progress at ASCO 2025 (TPS12141).",
], read=[("registry summary (MedPath)", "https://trial.medpath.com/clinical-trial/99ff5db99441e731/nct06391242-sbrt-vs-crt-painful-bone-metastases")], tags=["Protocol only / ongoing"])

# ---------------------------------------------------------------- hemibody

BERK = E("Berk 2024 meta-analysis (Cureus)", "single-fraction hemibody irradiation for bone metastases", [
    "PubMed search with no date or language limit; 27 studies, 1,318 patients over 44 years; single-proportion random-effects meta-analysis (MetaXL) with quality-weighted sensitivity analyses.",
    "Berk L, Scarantino C, Finkelstein S, Finkelstein M. Hemibody irradiation for bone metastases: a systematic review and meta-analysis. Cureus 2024 (published 9 January 2024). " + doi("10.7759/cureus.51925") + ".",
    ("Outcomes:", [
        "Overall pain response 80.9% (95% CI 76.8-84.7); complete response 28.6% (21.5-36.2).",
        "Standard doses 6 Gy upper and 8 Gy lower hemibody (earlier upper hemibody doses of 8 Gy or more).",
        "Treatment-related deaths 2.1% (28/1,318), 0.6% when upper hemibody doses of 8 Gy or more are excluded; pneumonitis was the main limiting toxicity of early upper hemibody RT at 8-10 Gy. Modern bone-targeted techniques (tomotherapy, 3D-CRT, VMAT, for example 3 Gy twice daily for 2 days) appear to lower toxicity.",
    ]),
    "Conclusion: pain relief with hemibody RT is comparable to focal EBRT and radiopharmaceuticals; the evidence is of poor quality, and prospective studies with modern techniques are needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10851327/")], tags=["Meta-analysis", "Mostly non-randomised studies"])

BILSKI = E("Bilski 2024 systematic review (Clin Transl Radiat Oncol)", "half-body irradiation with modern techniques", [
    "PubMed, Cochrane, Scopus and Web of Science to 25 February 2024; 3D-CRT, IMRT, VMAT or tomotherapy only; 4 single-arm studies included (of 343 records); no formal pooling.",
    "Bilski M, Konat-Baska K, Mastroleo F, et al. Half body irradiation (HBI) for bone metastases in the modern radiotherapy technique era: a systematic review. Clin Transl Radiat Oncol 2024;49:100845. " + doi("10.1016/j.ctro.2024.100845") + ", " + pm(39290455) + ".",
    "Findings: overall pain response median 84% (75.6-84.6% across studies); complete response median 36%; time to response about 2-3 weeks; more than half reduced analgesics; grade 3 toxicity 0-23% (mostly grade 1-2); in-field re-treatment 16.7% (one study).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11403250/")], tags=["Systematic review", "Single-arm studies"])

RTOG7810F = E("RTOG 78-10 final report (Salazar 1986): additional figures", "single-dose half-body irradiation, dose escalation", [
    "Already listed below; figures from the final report's abstract: pain relief 73% (complete 20%; more than 50% relief in over two-thirds); about half of responders within 48 hours and 80% within 1 week; relief lasted without re-treatment for at least half of the remaining life. Optimal doses 6 Gy upper and 8 Gy lower or mid hemibody; higher doses added toxicity without benefit. No deaths among 168 treated patients. Breast and prostate cancer did best: more than 80% relief, 30% complete. Salazar OM, Rubin P, Hendrickson FR, et al. Cancer 1986. " + pm(2423225) + ".",
], read=[("abstract (theMednet)", "https://themednet.org/publications/single-dose-half-body-irradiation-for-palliation-of-multiple-bone-metastases-from-solid-tumors-final-radiation-therapy-oncology-group-report")],
   tags=["Not randomised", "Abstract only"])

# ---------------------------------------------------------------- radiopharmaceuticals

ALSYMPCA = E("ALSYMPCA (NCT00699751)", "radium-223 vs placebo in castration-resistant prostate cancer with symptomatic bone metastases", [
    "Phase 3 double-blind placebo-controlled; 921 men with castration-resistant prostate cancer, 2 or more bone metastases and symptoms, after docetaxel, unfit for it or declining it; randomised 2:1 to radium-223 50 kBq/kg IV every 4 weeks for 6 injections plus best standard care vs placebo. Primary endpoint: overall survival.",
    "Parker C, Nilsson S, Heinrich D, et al. Alpha emitter radium-223 and survival in metastatic prostate cancer. N Engl J Med 2013;369(3):213-223. " + doi("10.1056/NEJMoa1213755") + ".",
    ("Outcomes:", [
        "Interim analysis (314 deaths, 809 patients): median overall survival 14.0 vs 11.2 months, HR 0.70 (95% CI 0.55-0.88), p=0.002. Updated (528 deaths, 921 patients, before crossover): 14.9 vs 11.3 months, HR 0.70 (0.58-0.83), p<0.001. All main secondary endpoints favoured radium-223.",
    ]),
    ("Symptomatic skeletal events (Sartor O, Coleman R, Nilsson S, et al. Effect of radium-223 dichloride on symptomatic skeletal events in patients with castration-resistant prostate cancer and bone metastases: results from a phase 3, double-blind, randomised trial. Lancet Oncol 2014;15(7):738-746; 921 patients, 614 vs 307; events had to be clinically apparent, not found on routine imaging):", [
        "Symptomatic skeletal event in 33% (202/614) vs 38% (116/307). Time to first event median 15.6 months (95% CI 13.5-18.0) vs 9.8 (7.3-23.7), HR 0.66 (0.52-0.83), p=0.00037.",
        "Components: EBRT for bone pain HR 0.67 (0.53-0.85); spinal cord compression HR 0.52 (0.29-0.93); symptomatic pathological fracture HR 0.62 (0.35-1.09) and tumour-related orthopaedic surgery HR 0.72 (0.28-1.82), neither significant.",
    ]),
    "Toxicity: low myelosuppression and fewer adverse events than placebo (abstract).",
    "Conclusion: the trial was stopped for efficacy at the interim analysis; radium-223 improved overall survival.",
], read=[("abstract (University of Warwick)", "https://wrap.warwick.ac.uk/id/eprint/70577"), ("skeletal-event analysis, abstract (Queen's University Belfast)", "https://pure.qub.ac.uk/en/publications/effect-of-radium-223-dichloride-on-symptomatic-skeletal-events-in/")],
   tags=["Abstract only"])

NILSSON = E("Nilsson 2007 (Lancet Oncol)", "radium-223 vs placebo added to EBRT for painful bone metastases from castration-resistant prostate cancer", [
    "Randomised multicentre placebo-controlled phase II; 64 patients with bone pain needing EBRT: EBRT plus radium-223 50 kBq/kg every 4 weeks for 4 injections (n=33) vs EBRT plus placebo (n=31). Primary endpoints: change in bone alkaline phosphatase and time to skeletal-related event.",
    "Nilsson S, Franzén L, Parker C, et al. Bone-targeted radium-223 in symptomatic, hormone-refractory prostate cancer: a randomised, multicentre, placebo-controlled phase II study. Lancet Oncol 2007;8(7):587-594. " + doi("10.1016/S1470-2045(07)70147-X") + ", " + pm(17544845) + ".",
    "Outcomes: bone alkaline phosphatase median change -65.6% vs +9.3% (p<0.0001); time to first skeletal-related event adjusted HR 1.75 (95% CI 0.96-3.19), p=0.065 (not significant); PSA progression 26 vs 8 weeks (p=0.048); median overall survival 65.3 vs 46.4 weeks (log-rank p=0.066; adjusted HR 2.12, 1.13-3.98, p=0.020 as reported).",
    "Toxicity: no significant haematological difference; no discontinuations for toxicity.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/17544845/"), ("record (Lund University)", "https://lup.lub.lu.se/record/645562")], tags=["Randomised phase II", "Abstract only"])

ROQUE = E("Cochrane review (Roqué i Figuls 2017 update)", "radioisotopes (strontium-89, samarium-153 and others) for metastatic bone pain", [
    "15 randomised trials, 1,146 participants analysed (3 at low risk of bias).",
    "Roqué i Figuls M, Martinez-Zapata MJ, Scott-Brown M, Alonso-Coello P. Radioisotopes for metastatic bone pain. Cochrane Database Syst Rev 2017;(3):CD003347. " + doi("10.1002/14651858.CD003347.pub3") + ".",
    ("Outcomes vs placebo (8 studies, 499 participants, 1-6 months):", [
        "Complete pain relief RR 2.10 (95% CI 1.32-3.35), NNT 5; complete or partial relief RR 1.72 (1.13-2.63), NNT 4.",
        "No conclusive effect on analgesic use. Pain flare RR 0.74 (0.27-2.06).",
    ]),
    "Toxicity: leucocytopenia and thrombocytopenia RR 5.03 (1.35-18.70), NNH 13 (abstract); in the full text, leucocytopenia RR 5.90 (1.62-21.47) and thrombocytopenia RR 2.21 (0.98-4.99).",
    "Conclusion: some evidence of complete pain relief at 1-6 months, with frequent severe haematological toxicity; no conclusive differences between isotopes or doses.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6464104")], tags=["Meta-analysis"])

VISION = E("VISION (in brief: palliation endpoints)", "lutetium-177-PSMA-617 plus standard care vs standard care in metastatic castration-resistant prostate cancer", [
    "Open-label phase III, 831 patients randomised 2:1. Sartor O, de Bono J, Chi KN, et al. Lutetium-177-PSMA-617 for metastatic castration-resistant prostate cancer. N Engl J Med 2021. " + doi("10.1056/NEJMoa2107322") + ". Quality-of-life and pain analysis: Fizazi K, et al. (journal not shown on the page read).",
    "Overall survival 15.3 vs 11.3 months, HR 0.62 (0.52-0.74). Time to first symptomatic skeletal event or death 11.5 vs 6.8 months, HR 0.50 (0.40-0.62). Time to worsening BPI-SF pain intensity HR 0.52 (0.42-0.63, prespecified composite) and 0.45 (0.33-0.60, post hoc). Grade 3 or worse adverse events 52.7% vs 38.0%.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2021/09-september/adding-lupsma-to-standard-care-improves-outcomes-in-castration-resistant-prostate-cancer/"), ("pain and quality-of-life analysis (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10641914")],
   tags=["News report and secondary analysis"])

RAVENS = E("RAVENS (Johns Hopkins-led, North America)", "radium-223 plus SABR vs SABR alone for oligometastatic castration-sensitive prostate cancer with 1-5 bone metastases", [
    "Open-label randomised phase II, August 2019 - March 2023; 64 patients: radium-223 55 kBq/kg every 4 weeks for 6 doses plus SABR 28-50 Gy in 2-5 fractions (n=31) vs SABR alone (n=33). Primary endpoint: composite progression-free survival (PSA rise of 25% or more, radiological or symptomatic progression, or start of ADT).",
    "Wang et al. (corresponding author Kiess AP). J Clin Oncol 2025. " + doi("10.1200/JCO-25-00131") + ". Full author list, volume, pages and follow-up were not shown on the page read.",
    "Outcomes: median progression-free survival 10.5 vs 11.8 months, adjusted HR 1.42 (95% CI 0.79-2.56), p=0.24; metastasis-free survival HR 1.09 (p=0.84); ADT-free survival HR 1.53 (0.65-3.41), p=0.30; no delay in bone progression (p=0.63). High-risk mutations (ATM, BRCA1/2, RB1, TP53) predicted worse progression-free survival (HR 5.95, 1.83-19.3).",
    "Toxicity: grade 3 treatment-related adverse events 17% vs 6%, mostly lymphopenia; no grade 4-5.",
    "Conclusion: adding radium-223 to SABR did not delay progression. See also " + OLIGO + ".",
], read=[("ASCO Post report", "https://ascopost.com/articles/2025/05-may/addition-of-radium-223-to-stereotactic-ablative-radiotherapy-in-oligometastatic-prostate-cancer/")],
   tags=["Randomised phase II", "Numbers from a news report"])

# ---------------------------------------------------------------- re-treatment

SC20 = E("NCIC CTG SC.20 / TROG / EORTC / Dutch (9 countries; NCT00080912)", "re-irradiation 8 Gy/1 vs 20 Gy in multiple fractions", [
    "Multicentre non-blinded randomised non-inferiority trial, January 2004 - May 2012; 850 patients (425 per arm) with previously irradiated painful bone metastases (BPI 2 or more) on stable analgesia; 8 Gy x1 vs 20 Gy in multiple fractions (exact schedules not read). Stratified by previous schedule, response to the first RT and centre. Primary endpoint: overall pain response at 2 months (BPI plus analgesics); non-inferiority margin 10%.",
    "Chow E, van der Linden YM, Roos D, et al. Single versus multiple fractions of repeat radiation for painful bone metastases: a randomised, controlled, non-inferiority trial. Lancet Oncol 2014;15(2):164-171. " + doi("10.1016/S1470-2045(13)70556-4") + ", " + pm(24369114) + ".",
    ("Outcomes:", [
        "Not assessable at 2 months: 140 (33%) vs 132 (31%).",
        "Intention to treat: overall response 28% (118) with 8 Gy vs 32% (135) with 20 Gy, p=0.21; difference 4.0%, upper 95% confidence limit 9.2%, within the 10% margin.",
        "Per protocol: 45% (116/258) vs 51% (134/263), p=0.17; difference 6.0%, upper limit 13.2%, beyond the margin.",
        "Pathological fracture 7% vs 5% (OR 1.54, 95% CI 0.85-2.75, p=0.15); cord or cauda equina compression 2% vs under 1% (OR 3.54, 0.73-17.15, p=0.094).",
    ]),
    "Toxicity at day 14: lack of appetite 56% vs 66% (p=0.011); diarrhoea 23% vs 31% (p=0.018).",
    "Conclusion: 8 Gy in 1 fraction seems non-inferior and less toxic by intention to treat; the per-protocol result was not robust, so there may be trade-offs.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/24369114/single-versus-multiple-fractions-of-repeat-radiation-for-painful-bone-metastases-a-randomised-controlled-non-inferiority-trial"), ("record (McMaster)", "https://experts.mcmaster.ca/scholarly-works/1503134")],
   tags=["Abstract only"])

SC20QOL = E("SC.20 secondary analysis (Chow 2014, J Clin Oncol)", "quality of life and function after re-irradiation", [
    "Chow E, Meyer RM, Chen BE, et al. Impact of reirradiation of painful osseous metastases on quality of life and function: a secondary analysis of the NCIC CTG SC.20 randomized trial. J Clin Oncol 2014;32(34):3867-3873. " + doi("10.1200/JCO.2014.57.6264") + ", " + pm(25349296) + ".",
    "528 evaluable patients, 253 (48%) responders. Responders improved on all 7 BPI functional interference items (about -1.6 to -2.8 points; for example general activity -2.8 vs -0.3; p<0.001). QLQ-C30 at 2 months: pain -28.1 vs -4.6, physical functioning +6.8 vs -5.9, global quality of life +8.1 vs -4.7 (all p<0.001).",
    "Conclusion: patients who respond to re-irradiation have better quality of life and function, which supports offering re-treatment.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4239305")], tags=["Secondary analysis"])

LEE24 = E("ASTRO 2023 education panel (Lee 2024, Ann Palliat Med)", "re-treatment of bone metastases for pain control", [
    "Lee SF, Simone CB II, Rades D, Wong HCY, Chow E. Re-treatment of bone metastases for pain control: 2023 ASTRO education panel. Ann Palliat Med 2024;13(4):1154-1160. " + doi("10.21037/apm-24-15") + ". A narrative summary from an education session, not an ASTRO guideline.",
    "It summarises SC.20 (above), the Dutch Bone Metastasis Study re-treatment analysis (van der Linden 2004: response to re-treatment 72% after a single first fraction vs 44% after multiple fractions), the Huisman 2012 meta-analysis (58%) and spinal cord re-irradiation tolerance (Nieder 2006: minimal myelopathy risk with a cumulative BED under 135.5 Gy2, an interval of 6 months or more and each course under 98 Gy2). SBRT has not been compared prospectively with conventional RT for re-irradiation.",
    "The panel suggests 8 Gy in 1 fraction for most re-irradiation and SBRT for patients with a good prognosis (expert opinion).",
], read=[("full text (AME)", "https://apm.amegroups.org/article/view/125376/html")], tags=["Narrative review, not level 1"])

# ---------------------------------------------------------------- page

def main():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Dose:</b> in the meta-analyses of the randomised trials (Cochrane, Chow 2012, Rich 2018 and a 2019 cumulative analysis), a single 8 Gy relieves pain as well as multiple fractions (overall response about 60-62%) but is followed by more re-treatment (20% vs 8%). ASTRO 2024 lists 8 Gy/1, 20 Gy/5, 24 Gy/6 or 30 Gy/10; ESTRO-ACROP 2022, ESMO 2020 and the RCR name 8 Gy/1 as the standard (orange boxes and a side-by-side table under Guidelines). For complicated metastases, the small SHARON Bone phase III found 20 Gy in 4 fractions over 2 days non-inferior to 30 Gy/10 for pain at 1 month (71.4% vs 63.4%), though it was underpowered (see Randomized).</li>
<li><b>SBRT vs conventional RT:</b> of five meta-analyses of the randomised trials, three (Ito 2022, Lee 2022, Bindels 2024) found no clear gain in overall pain response and two (Wang 2022, Song 2023) found a gain at 3 months; complete responses were more frequent with SBRT in Ito 2022 and Bindels 2024; ROBOMET (20 Gy x1 vs 8 Gy x1) missed its primary endpoint. ASTRO 2024 conditionally prefers SBRT for selected fit patients; ESTRO-ACROP 2022 does not support it routinely (see SBRT, and """ + SRS + """ for spine trials).</li>
<li><b>Re-irradiation and pain flare:</b> in SC.20 (850 patients) a single 8 Gy was non-inferior to 20 Gy for repeat RT by intention to treat (28% vs 32%) and less toxic. Dexamethasone reduced pain flare in SC.23 (26% vs 35%) and in two meta-analyses (see Re-treatment and Randomized).</li>
<li><b>Prophylactic RT:</b> in a randomised phase II trial, RT to asymptomatic high-risk bone metastases cut skeletal events at 1 year (1.6% vs 29%); the NRG-CC014 PREEMPT phase III is under way (see External Beam Asymptomatic).</li>
<li><b>Postoperative RT and hemibody RT:</b> no completed randomised trial of postoperative RT after fixation was found (PORTRAIT is ongoing), though all four guidelines advise it; for hemibody RT a 2024 meta-analysis of mostly non-randomised studies found pain response of about 81%.</li>
<li><b>Alternatives to EBRT and trial endpoints:</b> in the RIB phase III trial (470 men with prostate cancer) a single ibandronate infusion gave pain response similar to 8 Gy x1 at 4 weeks (49.5% vs 53.1%), though RT worked faster. Radium-223 delayed symptomatic skeletal events in ALSYMPCA (HR 0.66), but adding it to SABR did not delay progression in the RAVENS phase II (see Unsealed Sources). The 2026 second update of the international endpoint consensus replaces the 2012 update (see Palliative RT Endpoints).</li>
</ul>""")

    guide_intro = HTML("after:Guidelines", "<p><b>Current guidelines (December 2026).</b> The orange boxes below summarise ASTRO 2024, ESTRO-ACROP 2022 (parts 1 and 2), ESMO 2020, the RCR dose-fractionation guidance and ASTRO Choosing Wisely, followed by a table of their dose schedules. Guidelines for spine SBRT (ESTRO 2024) and spinal cord compression (NICE NG234) are on the "
                       + SRS + " and " + MSCC + " pages; " + PGUIDE + " collects palliative RT guidelines across sites.</p>")

    orif = S("after:Open_Reduction_Internal_Fixation_(ORIF)", "Postoperative RT after fixation", [WILLEUMIER, NGUYEN_TK, PORTRAIT],
             intro="NeoRO found no completed randomised trial of postoperative RT after fixation of bone metastases. The guidelines all advise it: ASTRO 2024 (Strong; Low), ESMO 2020 [III, B], ESTRO-ACROP 2022 (30 Gy in 10 fractions, Grade B, Level 1) and the RCR (8 Gy in 1 or 20 Gy in 5 fractions, Grade D); see the guideline boxes under Guidelines.")

    proph_fix = HTML("after:Prophylactic_Fixation", "<p><b>Fracture risk in current guidelines:</b> ESTRO-ACROP 2022 (part 2) rates the Mirels score as of low predictive value and of limited use outside the femur (Grade C, Level 3), gives 30 mm of axial cortical involvement as an alternative (no grade) and SINS for the spine (Grade C, Level 3), and advises multidisciplinary discussion of surgery plus RT for any impending fracture (Grade B, Level 2), with RT alone an option for poor performance status, myeloma or lymphoma (Grade B, Level 2). "
                     "The RCR lists as high-risk features more than 50% cortical destruction, size over 3 cm, axial cortical involvement over 3 cm and multifocal lytic disease, and advises considering fixation; for prophylaxis it gives 8 Gy in 1 or 20 Gy in 5 fractions (Grade C). Prophylactic RT for asymptomatic lesions is under External Beam Asymptomatic.</p>")

    endpoints = S("after:Palliative_RT_Endpoints", "Updated consensus (second update, 2026) and benchmark response rates", [CONSENSUS26, CONSENSUS12, ICPRE_MA])

    asympt = S("after:External_Beam_Asymptomatic", "Prophylactic RT for asymptomatic high-risk metastases", [GILLESPIE, PREEMPT],
               intro="ESTRO-ACROP 2022 does not generally recommend preventive RT for asymptomatic lesions (Grade C, Level 4); it predates the trial below.")

    meta = S("after:Meta-analyses", "Newer meta-analyses of dose and fractionation", [RICH, CHOW19, CHOW12, SZE, CHOW17, MIGLIORINI, SAITO, BOMBOKA, BEHROOZIAN, GOUVEIA],
             intro="Placed above the wikibook's 2003-2007 meta-analyses. The SBRT vs conventional RT meta-analyses are under SBRT, re-irradiation under Re-treatment, and pain-flare meta-analyses under Randomized.")

    flare = S("after:Randomized", "Pain flare prophylaxis: randomised trials and meta-analyses", [SC23, DEXA, VIANI, SALAR],
              intro="ESMO 2020 recommends prophylactic dexamethasone [II, B]; ESTRO-ACROP 2022 advises symptomatic management such as paracetamol or dexamethasone (Grade D, Level 5); ASTRO 2024 asks for shared decision-making on it (Strong; Expert opinion).")
    added = S("after:Randomized", "Additional figures for trials listed below (RTOG 97-14 and its vertebral subset, neuropathic pain)", [RTOG9714C, RTOG9714V, TROG9605])
    newrct = S("after:Randomized", "Newer randomised trials: fractionation, remineralisation and an alternative to RT", [SHARON, LIAKOULI, RIB],
               intro="Multiple myeloma: a single-centre randomised trial (Rudzianskiene 2017, 101 patients) of 8 Gy x1 vs 30 Gy in 10 fractions for painful myeloma bone lesions, and the ILROG 2018 guideline, are summarised on the " + wiki("Palliation/Haematological_malignancies", "Haematological malignancies") + " page.")

    hemi = S("after:Hemibody_radiation", "Systematic reviews of hemibody RT", [BERK, BILSKI, RTOG7810F],
             intro="No randomised trial or meta-analysis of randomised trials of hemibody RT published after 2000 was found. ESTRO-ACROP 2022 recommends considering single-fraction hemibody or wide-field RT for diffuse pain from multiple metastases (Grade A, Level 1b); eviQ protocol 268 (version 7, 2025) says 6 Gy in a single fraction can be considered for upper hemibody or large lung volumes; ESMO 2020 does not mention hemibody RT.")

    sbrt_meta = S("after:SBRT", "SBRT vs conventional RT: meta-analyses of randomised trials", [BINDELS, ITO, WANG, LEE22, SONG23, WONG25],
                  intro="ASTRO 2024 recommends 12-16 Gy in 1 fraction for non-spine sites and 24 Gy in 2 for the spine (Strong; Moderate) and conditionally prefers SBRT for selected patients (Conditional; Moderate); ESTRO-ACROP 2022 says randomised trials do not support routine SBRT for painful metastases (Grade A, Level 1).")
    sbrt_rct = S("after:SBRT", "SBRT vs conventional RT: randomised trials", [ROBOMET_B, VERTICAL_B, NGUYEN19, BERWOUTS, SAKR, SPRAVE],
                 intro="ROBOMET was published as Mercier C, et al. J Clin Oncol 2025 (" + doi("10.1200/JCO-24-01447") + "). Spine-only trials are summarised on the " + SRS + " page: CCTG SC.24 (24 Gy in 2 fractions vs 20 Gy in 5; complete pain response at 3 months 35% vs 14%), NRG/RTOG 0631 (16-18 Gy x1 vs 8 Gy x1; pain response at 3 months 41.3% vs 60.5%, SRS not superior) and DOSIS (dose-intensified SBRT; pain response at 6 months 69.4% vs 41.9%). The Heidelberg phase II (spine only) is repeated here because the meta-analyses above include it.")
    sbrt_ongoing = S("after:SBRT", "SBRT vs conventional RT: ongoing", [CCTG_NONSPINE])

    unsealed = S("after:Unsealed_Sources", "Radiopharmaceuticals for bone metastases", [ALSYMPCA, NILSSON, ROQUE, VISION, RAVENS],
                 intro="ESMO 2020 calls radium-223 a valuable option for castration-resistant prostate cancer with symptomatic multiple skeletal metastases [I, A], given as a single agent [III, A]; ESTRO-ACROP 2022 says radionuclide therapy can be considered for painful osteoblastic or mixed prostate cancer metastases (Grade A, Level 1a).")

    retreat = S("after:Re-treatment", "Re-irradiation: randomised trial, secondary analysis and an ASTRO education panel", [SC20, SC20QOL, LEE24],
                intro="Guidelines: ASTRO 2024 recommends 8 Gy in 1, 20 Gy in 5, 24 Gy in 6 or 20 Gy in 8 fractions for spine re-irradiation and 8 Gy in 1, 20 Gy in 5 or 24 Gy in 6 for other sites (both Strong; Moderate), and conditionally recommends SBRT for spine re-irradiation (Conditional; Expert opinion); ESTRO-ACROP 2022 recommends re-irradiation with a single 8 Gy (Grade A, Level 1), with response judged 4 weeks or more after the first course (Grade B, Level 3); the RCR gives 8 Gy in 1 or 20 Gy in 5 fractions if significant pain persists after 4-6 weeks (Grade B). "
                      "The Huisman 2012 meta-analysis below pooled an overall response of 58% (95% CI 49-67%; I2 63.3%); a 2022 meta-analysis using the consensus endpoints found 70.8% in evaluable patients and 62.2% by intention to treat for re-irradiation, with wide confidence intervals (see Palliative RT Endpoints). Spine SBRT re-irradiation is on the " + SRS + " page.")

    # Boxes with the same anchor appear in reverse order of listing, so each group is written bottom-up.
    write(PAGE,
          "Bone metastases: guidelines (ASTRO 2024 all key questions, full citation; ESTRO-ACROP 2022 parts 1 and 2, ESMO 2020, RCR 4th edition, Choosing Wisely) with a dose table; fractionation meta-analyses (Rich 2018, Chow 2019, Chow 2012, Cochrane 2011, Chow 2017, Migliorini 2021, Saito 2019) and Bomboka 2024 LMIC review; newer RCTs (SHARON Bone, Liakouli 2024, RIB ibandronate vs 8 Gy); SBRT trials (ROBOMET, VERTICAL, MD Anderson 2019, Ghent, Cairo, Heidelberg) and meta-analyses (Bindels 2024, Ito 2022, Wang 2022, Lee 2022, Song 2023, Wong 2025); prophylactic RT (Gillespie 2024, PREEMPT); re-irradiation (SC.20, ASTRO 2023 education panel); pain flare (SC.23, Dutch DEXA, Viani 2021, Salar 2025); RTOG 97-14 full citation and vertebral subset, TROG 96.05; postoperative RT (Willeumier 2016, PORTRAIT); hemibody (Berk 2024, Bilski 2024); radiopharmaceuticals (ALSYMPCA with Sartor 2014 skeletal events, Nilsson 2007, Cochrane 2017, VISION, RAVENS); endpoint consensus 2026 second update (supersedes 2012)",
          D, [top,
              DOSE_TABLE, CHOOSING, RCR, ESMO, ESTRO2, ESTRO1, ASTRO, guide_intro,
              orif,
              proph_fix,
              endpoints,
              asympt,
              meta,
              added, flare, newrct,
              hemi,
              sbrt_ongoing, sbrt_rct, sbrt_meta,
              unsealed,
              retreat])


if __name__ == "__main__":
    main()
