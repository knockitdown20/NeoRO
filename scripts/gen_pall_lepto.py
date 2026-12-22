#!/usr/bin/env python3
"""NeoRO page of its own: Palliation/Leptomeningeal_metastases (December 2026, second pass).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (research2_R2_bone_cns.md). Run from the repository root:
python3 scripts/gen_pall_lepto.py
"""
from neoro_lib import E, S, G, HTML, write_page, pm, doi, a, wiki

D = "2026-12-22"
PATH = "Palliation/Leptomeningeal_metastases"
TITLE = "Radiation Oncology/Palliation/Leptomeningeal metastases"
BM = "Palliation/Brain_Metastases/"

R_YANG = [("2022 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9671756"),
          ("2025 final analysis, journal abstract page (Ovid)", "https://www.ovid.com/journals/jamaon/fulltext/10.1001/jamaoncol.2025.3007~proton-craniospinal-irradiation-for-patients-with"),
          ("ASCO Post, September 2025", "https://ascopost.com/articles/2025/09-september/proton-craniospinal-irradiation-for-leptomeningeal-metastasis-in-lung-or-breast-cancer/")]
R_BN014 = [("MSKCC trial page", "https://www.mskcc.org/cancer-care/clinical-trials/25-150")]


def main():
    intro = ("<p>This page covers radiotherapy for leptomeningeal metastases from solid tumours: involved-field RT, "
             "whole-brain RT, photon and proton craniospinal irradiation, and how they fit with systemic and intra-CSF treatment. "
             "The wikibook has no section on this topic, so NeoRO wrote this page in December 2026. Parenchymal brain metastases are covered on the "
             + wiki(BM + "Overview", "Brain metastases") + " pages.</p>")

    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Only one randomised trial:</b> in a single-centre randomised phase II trial (MSKCC, J Clin Oncol 2022) in NSCLC or breast cancer, proton craniospinal irradiation (30 Gy in 10 fractions) gave longer CNS progression-free survival than photon involved-field RT (median 7.5 vs 2.3 months) and longer overall survival (9.9 vs 6.0 months), without more serious toxicity. The final analysis (JAMA Oncol 2025) confirmed this (CNS PFS 8.2 vs 2.3 months; OS 11.3 vs 4.9 months). The trial was small and stopped early; see Randomised trials below.</li>
<li><b>Phase III under way:</b> NRG-BN014 (RADIATE-LM) compares proton craniospinal irradiation with involved-field RT in breast cancer and NSCLC.</li>
<li><b>EANO-ESMO 2023:</b> focal RT should be considered for circumscribed, especially symptomatic, lesions, and WBRT can be considered for extensive nodular or symptomatic linear disease (both low-level recommendations). WBRT is not standard of care for newly diagnosed leptomeningeal metastases, and photon craniospinal RT is rarely an option in adults. No graded recommendation on craniospinal RT.</li>
<li><b>SNO-ASCO 2024</b> (consensus review, not graded) regards involved-field RT as palliative and suggests considering proton craniospinal irradiation for selected patients with good performance status and controllable extracranial disease. <b>DEGRO 2024</b> (breast cancer) gives local RT with systemic therapy for symptomatic disease and allows craniospinal RT for selected fit patients.</li>
<li>Systemic options for leptomeningeal disease in the Congress of Neurological Surgeons 2025 update (all Level III) are on the """ + wiki(BM + "Guidelines", "brain metastases Guidelines page") + """.</li>
</ul>""")

    yang = E("MSKCC (Yang; NCT04343573)", "proton craniospinal irradiation (pCSI) vs photon involved-field RT (IFRT) for solid-tumour leptomeningeal metastasis", [
        "Open-label randomised phase II, single institution, randomised April 2020 to October 2021. NSCLC or breast cancer with leptomeningeal metastasis randomised 2:1 to pCSI (n=42) or IFRT (n=21), stratified by histology and systemic disease status; plus an exploratory pCSI cohort of other solid tumours (n=35); 98 patients in all. Both arms 30 Gy in 10 fractions (3 Gy per fraction): pCSI by pencil-beam scanning to the whole CNS; IFRT to the brain and/or involved spinal segments. Eligibility: pathologically proven solid tumour, leptomeningeal metastasis confirmed on imaging and/or CSF cytology, KPS 60 or more, adequate marrow; parenchymal brain metastases allowed. Primary endpoint: CNS progression-free survival. Stopped early at the planned interim analysis on the data monitoring committee's advice because of the CNS PFS benefit.",
        "Yang JT, Wijetunga NA, Pentsova E, et al. Randomized phase II trial of proton craniospinal irradiation versus photon involved-field radiotherapy for patients with solid tumor leptomeningeal metastasis. J Clin Oncol 2022;40(33):3858-3867. "
        + doi("10.1200/JCO.22.01148") + ", " + pm(35802849) + ". Median follow-up 9.3 months (95% CI 7.8-17.6).",
        "Final analysis: Yang JT, Yerramilli D, Pentsova E, et al., Boire A. Proton craniospinal irradiation for patients with leptomeningeal metastasis: a randomized clinical trial. JAMA Oncol 2025 (volume and pages not seen). "
        + doi("10.1001/jamaoncol.2025.3007") + ". Median follow-up 26.8 months (95% CI 18.5 to not reached; ASCO Post).",
        ("Outcomes, 2022 report (pCSI vs IFRT):", [
            "Primary: median CNS PFS 7.5 months (95% CI 6.6 to not reached) vs 2.3 months (1.2-5.8), p<0.001; multivariable HR 0.15 (0.07-0.33), p<0.001.",
            "Median overall survival 9.9 months (7.5 to not reached) vs 6.0 months (3.9 to not reached), p=0.029; multivariable HR 0.43 (0.21-0.90), p=0.025.",
            "Exploratory pCSI cohort (other histologies): CNS PFS 5.8 months (4.4-9.1), overall survival 6.6 months (5.4-11).",
        ]),
        ("Outcomes, final analysis (JAMA Oncol 2025):", [
            "Median CNS PFS 8.2 months (95% CI 6.6-15.3) vs 2.3 months (1.2-4.0), p<0.001; 6-month cumulative incidence of CNS progression 22% vs 88% (p<0.001); multivariable HR 0.14 (0.06-0.30).",
            "Median overall survival 11.3 months (7.5-18.3) vs 4.9 months (3.9-15.0), p=0.04; 6-month overall survival 72% vs 47%; multivariable HR 0.50 (0.27-0.94), p=0.03.",
            "Exploratory cohort: CNS PFS 5.8 months (4.4-9.1), overall survival 7.0 months (5.4-10.6).",
        ]),
        "Toxicity (2022 report): no grade 5 events; the rate of high-grade treatment-related adverse events did not differ significantly (p=0.19). Grade 4 lymphopenia 10% (4/42) with pCSI vs 19% (4/21) with IFRT; grade 3 fatigue 2% vs 10%. Toxicity in the final report was not read.",
        "Conclusion: pCSI improved CNS PFS and overall survival over photon IFRT in NSCLC and breast cancer leptomeningeal metastasis without more serious toxicity. The trial was small and closed early, and the survival benefit needs phase III confirmation; the final report states that pCSI should be considered when available.",
    ], read=R_YANG, tags=["Randomised phase II", "Stopped early", "Final analysis read in the journal abstract page and a news report only"])

    bn014 = E("NRG-BN014 RADIATE-LM (NCT06500481)", "proton craniospinal irradiation vs involved-field RT", [
        "Randomised phase III for breast cancer or NSCLC with leptomeningeal metastasis: involved-field RT (x-rays to the brain and specific spinal areas) vs proton craniospinal irradiation (whole CNS).",
        "Doses, primary endpoint and accrual target could not be read: the ClinicalTrials.gov registry page did not load, and the MSKCC trial page does not give them.",
    ], read=R_BN014, tags=["Protocol only / ongoing"])

    eano = G("top", "EANO-ESMO 2023: leptomeningeal metastasis from solid tumours", [
        ("Diagnosis and classification", "Clinical findings, imaging and CSF cytology are all needed to classify leptomeningeal metastasis (EANO IV, NA; ESMO IV, B); standardised diagnostic criteria are strongly recommended (EANO III, C; ESMO IV, A). Type I is confirmed disease (positive CSF cytology or biopsy), with subtypes IA linear, IB nodular, IC linear and nodular, and ID hydrocephalus or normal MRI; type II is probable or possible disease on clinical and imaging grounds.", ""),
        ("Focal RT", "Focal RT should be considered for circumscribed lesions, particularly symptomatic ones.", "EANO IV, NA; ESMO V, NA"),
        ("WBRT", "WBRT can be considered for extensive nodular or symptomatic linear leptomeningeal metastasis.", "EANO IV, NA; ESMO V, NA"),
        ("Intra-CSF pharmacotherapy", "Should be considered for type IA/C disease (EANO III, B; ESMO III, B); ventricular rather than lumbar route when feasible (EANO IV, NA; ESMO V, NA).", ""),
        ("Systemic therapy", "Systemic therapy according to the primary tumour for most type B/C disease.", "EANO IV, NA; ESMO V, NA"),
        ("Follow-up", "Neurological examination every 2 months for 6 months, then every 3 months; craniospinal MRI every 6-12 weeks; CSF every 6-12 weeks during intra-CSF therapy.", "EANO IV, NA; ESMO V, NA"),
        ("Text on RT (not graded)", "WBRT is usually 30 Gy in 10 fractions, and 20 Gy in 5 may be considered with a poor prognosis; WBRT should not be considered standard of care for newly diagnosed leptomeningeal metastasis (no link with survival in contemporary retrospective series). Focal RT (hypofractionated stereotactic RT or SRS) is the consensual preferred option for nodular disease and symptomatic cerebral or spinal sites, and restores CSF flow in about 30% of spinal and 50% of intracranial blocks. Photon craniospinal RT is rarely an option in adults (grade 3-4 myelosuppression in up to 37%; survival 3.4-4.8 months in small selected cohorts). The guideline cites the randomised proton trial above but notes that it compared different techniques and volumes, and gives no graded recommendation on craniospinal RT. Craniospinal RT given with systemic or intra-CSF treatment should be avoided outside trials, and methotrexate with or after WBRT is not recommended.", ""),
    ], "From: Le Rhun E, Weller M, van den Bent M, et al.; EANO and ESMO Guidelines Committees. Leptomeningeal metastasis from solid tumours: EANO-ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. ESMO Open 2023;8(5):101624 ("
       + doi("10.1016/j.esmoop.2023.101624") + ", " + pm(37863528) + "; read in " + a("https://pmc.ncbi.nlm.nih.gov/articles/10619142", "full text (PMC)") + "). Levels as given (EANO level of evidence and grade; ESMO level of evidence and grade of recommendation). Summarised in NeoRO's words.")

    sno = G("top", "SNO-ASCO 2024: consensus review on leptomeningeal metastases from solid tumours", [
        ("Involved-field RT", "Partial or whole-brain RT and focal spinal RT are palliative and have not been shown to improve survival; suited to bulky or symptomatic disease, limited nodules and poor-risk patients. Typical doses 20-30 Gy in 5-10 fractions. WBRT is used more in the US, partial involved-field RT more in Europe.", ""),
        ("Photon craniospinal RT", "Too toxic for most adults (marrow and off-target effects); VMAT photon craniospinal RT needs prospective study.", ""),
        ("Proton craniospinal RT", "Phase I/II data show reasonable toxicity and better leptomeningeal control and survival than involved-field RT. Consider for patients with reasonable performance status, good-risk disease and potentially controllable extracranial disease when durable craniospinal control is the goal; take into account delays, access, insurance coverage and washout from systemic or intrathecal therapy. The review cites the phase I proton trial (Yang 2021): 30 Gy, 24 patients, median overall survival 8.0 months (95% CI 6.0 to not reached), median CNS PFS 7.0 months (5-13).", ""),
    ], "From: Wilcox JA, Chukwueke UN, Ahn MJ, et al. Leptomeningeal metastases from solid tumors: a Society for Neuro-Oncology and American Society of Clinical Oncology consensus review on clinical management and future directions. Neuro Oncol 2024;26(10):1781-1804 ("
       + doi("10.1093/neuonc/noae103") + ", " + pm(38902944) + "; read in " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11449070", "full text (PMC)") + "). An expert consensus review: no systematic search, no grading and no pooling, so the statements are not graded. Summarised in NeoRO's words.")

    degro = G("top", "DEGRO 2024: leptomeningeal carcinomatosis in breast cancer", [
        ("Symptomatic disease", "Local RT (WBRT, involved-field SRS/SRT or local spinal RT) plus systemic therapy.", ""),
        ("Disseminated disease", "With good general condition and limited, stable disease outside the CNS, craniospinal irradiation may be considered.", ""),
        ("Brain metastases", "The guideline's brain metastasis recommendations are on the " + wiki(BM + "Guidelines", "brain metastases Guidelines page") + ".", ""),
    ], "From: Borm KJ, Behzadi ST, Hörner-Rieber J, et al., Combs SE. DEGRO guideline for personalized radiotherapy of brain metastases and leptomeningeal carcinomatosis in patients with breast cancer. Strahlenther Onkol 2024 (published 15 March 2024; "
       + doi("10.1007/s00066-024-02202-0") + "; read in " + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10965583/", "full text (PMC)") + "). The guideline gives no evidence grades. Summarised in NeoRO's words.")

    see = ("<ul><li>" + wiki(BM + "Overview", "Brain metastases: overview") + "</li><li>"
           + wiki(BM + "Guidelines", "Brain metastases: guidelines") + " (including the Congress of Neurological Surgeons 2025 items on leptomeningeal disease)</li><li>"
           + wiki("Palliation/Guidelines", "Palliative RT guidelines") + "</li></ul>")

    write_page(PATH, TITLE,
               "Leptomeningeal metastases (new page): MSKCC randomised phase II proton CSI vs photon involved-field RT (J Clin Oncol 2022; JAMA Oncol 2025 final analysis), NRG-BN014 RADIATE-LM (ongoing); EANO-ESMO 2023 guideline, SNO-ASCO 2024 consensus review, DEGRO 2024 (breast cancer)",
               D, [intro, top,
                   '<h2 id="Randomised_trials">Randomised trials</h2>',
                   S("top", "Proton craniospinal vs photon involved-field RT", [yang]),
                   '<h2 id="Ongoing_trials">Ongoing trials</h2>',
                   S("top", "", [bn014]),
                   '<h2 id="Guidelines">Guidelines and consensus statements</h2>',
                   eano, sno, degro,
                   '<h2 id="See_also">See also</h2>', see])


if __name__ == "__main__":
    main()
