#!/usr/bin/env python3
"""NeoRO update files for benign and functional CNS pages, skull base tumours,
leptomeningeal disease, CNS toxicity and the RTOG brain trial list (December 2026, second CNS sweep).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Run: cd scripts && python3 gen_cns_benign.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki
import tox_cns  # Toxicity section additions of 2026-12-24
from tox_common import D as D_TOX

D = "2026-12-21"


# ---------------------------------------------------------------- Epilepsy
def epilepsy():
    rose = E("ROSE trial (NIH-funded, multicentre, USA, UK and India; NCT00860145)",
             "Gamma Knife radiosurgery vs anterior temporal lobectomy for mesial temporal lobe epilepsy", [
        "Randomised, unblinded, non-inferiority trial. Unilateral mesial temporal sclerosis with concordant video-EEG. 58 patients treated: 31 radiosurgery, 27 anterior temporal lobectomy. The trial stopped early.",
        "Radiosurgery: single session of 24 Gy to the 50% isodose volume (5.5-7.5 cc) covering the amygdala, the anterior 2 cm of the hippocampus and the parahippocampal gyrus (dose and volume as given in the visual field paper). Surgery: standard anterior temporal resection including the anterior hippocampus and amygdala.",
        "Barbaro NM, Quigg M, Ward MM, Chang EF, et al. Radiosurgery versus open surgery for mesial temporal lobe epilepsy: the randomized, controlled ROSE trial. Epilepsia 2018;59(6):1198-1207. " + pm(29600809) + ". Visual fields: Quigg M, Barbaro NM, Ward MM, et al. Seizure 2018;63:62-67 (" + doi("10.1016/j.seizure.2018.10.017") + ", " + pm(30408713) + "). The length of follow-up was not read.",
        ("Outcomes:", [
            "Seizure remission 16/31 (52%) after radiosurgery vs 21/27 (78%) after surgery; difference 26% (upper one-sided 95% confidence limit 46%), p=0.82 against the 15% non-inferiority margin, so non-inferiority of radiosurgery was not shown.",
            "Verbal memory (21 English-speaking patients treated on the dominant hemisphere): mean change from baseline did not differ; consistent worsening in 36% after radiosurgery vs 57% after surgery.",
            "Visual fields: a defect on perimetry in 49/54 (91%), 93% after radiosurgery vs 88% after surgery, p=0.65; mostly superior homonymous quadrantanopia sparing the macula, no hemianopia. Severity of the defect was not linked to seizure remission or driving.",
        ]),
        "Toxicity: after radiosurgery, the expected cerebral oedema and related symptoms; after surgery, cerebritis, subdural haematoma and other events.",
        "Conclusion: surgery gave seizure remission more often than radiosurgery; both appeared effective and reasonably safe, and the authors see radiosurgery as an alternative for patients who cannot have, or do not want, open surgery.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-29600809"),
             ("visual field paper, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6413861")],
       tags=["Main paper read in abstract; full text not opened"])
    write("Epilepsy", "Epilepsy: ROSE randomised trial of radiosurgery vs temporal lobectomy (Epilepsia 2018) and its visual field analysis",
          D, [S("top", "Randomised trial: radiosurgery vs open surgery (ROSE)", [rose],
                intro="The UCSF trial below compared two radiosurgery doses. ROSE is the only randomised comparison of radiosurgery with surgery found in December 2026.")])


# ---------------------------------------------------------------- Leptomeningeal disease
def csf():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Proton craniospinal irradiation (CSI) vs photon involved-field RT:</b> in a randomised phase II trial at Memorial Sloan Kettering (breast and non-small cell lung cancer), proton CSI improved CNS progression-free survival (median 7.5 vs 2.3 months) and overall survival (9.9 vs 6.0 months), without more serious toxicity. The phase III NRG-BN014 trial, with overall survival as its endpoint, is enrolling.</li>
<li><b>Intrathecal therapy:</b> in DEPOSEIN (breast cancer), adding intrathecal liposomal cytarabine to systemic therapy lengthened leptomeningeal progression-free survival but did not significantly lengthen overall survival.</li>
<li>The EANO-ESMO guideline (2023 update) is summarised in the orange box under Treatment. All of its radiotherapy statements rest on expert opinion.</li>
</ul>""")
    yang = E("Memorial Sloan Kettering (Yang; NCT04343573)",
             "proton craniospinal irradiation vs photon involved-field RT for leptomeningeal metastasis from breast or non-small cell lung cancer", [
        "Open-label randomised phase II, 2:1. 63 patients (42 proton CSI, 21 involved-field RT), enrolled April 2020 to October 2021; 57% lung, 43% breast (as given in the ASCO Post). Proton CSI: pencil-beam scanning to the whole CNS, 30 Gy in 10 fractions of 3 Gy. Involved-field RT: photon whole-brain RT and/or focal spine RT to symptomatic sites (30 Gy in 10 fractions according to the 2025 ASCO Post summary; the 2022 paper as read did not state it). Primary endpoint CNS progression-free survival. A further non-randomised proton cohort of 35 patients had other solid tumours.",
        "Yang JT, Wijetunga NA, Pentsova E, et al. J Clin Oncol 2022;40(33):3858-3867. " + doi("10.1200/JCO.22.01148") + ", " + pm(35802849) + ". Update: Yang JT et al. JAMA Oncol 2025 (" + doi("10.1001/jamaoncol.2025.3007") + "). Median follow-up 9.3 months (2022) and 26.8 months (2025).",
        ("Outcomes:", [
            "2022 (planned interim analysis): median CNS PFS 7.5 months (95% CI 6.6-not reached) vs 2.3 months (1.2-5.8), p&lt;0.001; multivariable HR 0.15 (0.07-0.33). Median overall survival 9.9 months (7.5-not reached) vs 6.0 months (3.9-not reached), p=0.029; multivariable HR 0.43 (0.21-0.90), p=0.025. The data monitoring committee recommended early closure because of the CNS PFS benefit.",
            "2025 update (as reported by the ASCO Post): median CNS PFS 8.2 vs 2.3 months, p&lt;0.001, HR 0.14 (0.06-0.30); 6-month CNS progression 22% vs 88%. Median overall survival 11.3 vs 4.9 months, p=0.04, HR 0.50 (0.27-0.94); 6-month overall survival 72% vs 47%.",
        ]),
        "Toxicity (2022): grade 4 lymphopenia 4 (10%) after proton CSI vs 4 (19%) after involved-field RT; grade 3 non-haematological events were few in both arms (for example fatigue 2% vs 10%); difference in high-grade events p=0.19; no grade 5 events. Toxicity in the 2025 update was not read.",
        "Conclusion: proton CSI improved CNS PFS and overall survival compared with photon involved-field RT, without more serious treatment-related events; the authors called for phase III confirmation of the survival benefit (2022) and wrote in 2025 that proton CSI should be considered when available. The two arms differed in both technique and treated volume.",
    ], read=[("2022 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9671756"),
             ("2025 update (ASCO Post)", "https://ascopost.com/articles/2025/09-september/proton-craniospinal-irradiation-for-leptomeningeal-metastasis-in-lung-or-breast-cancer/")],
       tags=["Randomised phase II", "2025 update read in a summary; paper not opened"])
    bn014 = E("NRG-BN014 / RADIATE-LM (NRG Oncology; NCT06500481)",
              "proton CSI vs photon involved-field RT for newly diagnosed leptomeningeal metastasis from breast or non-small cell lung cancer", [
        "Randomised open-label phase III, about 115 patients at 58 sites. Both arms are given over 10 treatment days (doses not stated on the registry page read). Primary endpoint overall survival; secondary endpoints include CNS PFS, radiation necrosis and patient-reported outcomes. Listed as enrolling.",
    ], read=[("registry entry (ClinicalTrials.gov mirror)", "https://ctv.veeva.com/study/testing-proton-craniospinal-radiation-therapy-versus-the-usual-radiation-therapy-for-leptomeningeal")],
       tags=["Ongoing"])
    deposein = E("DEPOSEIN (France, 5 centres; NCT01645839)",
                 "systemic therapy with vs without intrathecal liposomal cytarabine for newly diagnosed leptomeningeal metastasis from breast cancer", [
        "Randomised open-label phase III, 74 enrolled, 73 analysed (37 control, 36 intrathecal). Liposomal cytarabine 50 mg intrathecally every 14 days for 2 months (5 injections), then monthly up to 1 year. Focal RT was given during the study to 6 control and 3 experimental patients.",
        "Le Rhun E, Wallet J, Mailliez A, et al. Neuro Oncol 2020;22(4):524-538. " + pm(31637444) + ".",
        "Leptomeningeal PFS: median 2.2 (control) vs 3.8 months, HR 0.61 (0.38-0.98), p=0.04 (adjusted HR 0.47, 0.27-0.83). Overall survival: median 4.0 vs 7.3 months, HR 0.85 (0.53-1.36), p=0.51 (adjusted HR 0.60, 0.35-1.02, p=0.057). No difference in quality of life.",
        "Toxicity: severe adverse events were similar except for more infections with intrathecal therapy, including 4 infection deaths in the experimental arm; chemical meningitis in 3.",
        "Conclusion: intrathecal liposomal cytarabine improved leptomeningeal PFS; confirmatory trials are needed for a survival benefit.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7158648")])
    guide = G("after:Treatment", "EANO-ESMO 2023: radiotherapy for leptomeningeal metastasis from solid tumours", [
        ("Classification", "Type I is confirmed disease (positive CSF cytology or leptomeningeal biopsy); type II is probable or possible disease (clinical signs and imaging only). MRI subtypes: A linear, B nodular, C linear and nodular, D hydrocephalus only or normal MRI. Clinical findings, imaging and CSF cytology are all needed to classify.", "EANO IV; ESMO IV, B"),
        ("Focal RT", "Consider stereotactic or hypofractionated focal RT for circumscribed, especially symptomatic, lesions; stereotactic approaches are preferred for nodular disease and symptomatic brain or spinal sites, particularly with favourable prognostic factors. Focal RT can restore CSF flow in some patients with a block, and may be used for cauda equina syndrome or cranial neuropathies in exceptional cases.", "EANO IV; ESMO V"),
        ("Whole-brain RT", "Can be considered for extensive nodular or symptomatic linear disease, but is not standard for newly diagnosed leptomeningeal metastasis (no survival benefit shown, added toxicity).", "EANO IV; ESMO V"),
        ("Craniospinal RT", "No formal recommendation. Photon CSI is rarely an option because of myelosuppression (grade 3-4 in up to 37%) and mucositis, and should not be combined with systemic or intrathecal therapy outside trials. Proton CSI improved CNS PFS and overall survival in a randomised phase II trial, but the arms differed in technique and volume, and more data are needed.", ""),
        ("Intrathecal therapy", "Should be considered for type IA and IC disease, given into the ventricle rather than by lumbar puncture whenever feasible.", "EANO III, B; ESMO III, B"),
    ], "From: Le Rhun E, Weller M, van den Bent M, et al. Leptomeningeal metastasis from solid tumours: EANO-ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. ESMO Open 2023;8(5):101624 ("
       + doi("10.1016/j.esmoop.2023.101624") + ", " + pm(37863528) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/10619142", "PMC") + "). Updates the 2017 guideline (Le Rhun E, Weller M, Brandsma D, et al. Ann Oncol 2017;28(suppl 4):iv84-iv99, "
       + doi("10.1093/annonc/mdx221") + "). Summarised in NeoRO's words.")
    # Boxes after the same heading appear in reverse order: the trials box shows first, then the guideline.
    write("CNS/CSF_involvement",
          "Leptomeningeal metastasis: MSKCC randomised phase II of proton CSI vs photon involved-field RT (2022, 2025 update), NRG-BN014 (ongoing), DEPOSEIN intrathecal trial; EANO-ESMO 2023 guideline",
          D, [top, guide, S("after:Treatment", "Randomised trials", [yang, bn014, deposein])])


# ---------------------------------------------------------------- Toxicity/Brain
def tox_brain():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Treating radiation necrosis:</b> two small randomised trials favour bevacizumab, one against placebo (14 patients) and one against corticosteroids after RT for nasopharyngeal cancer (112 patients). A Cochrane review (2018) judged the evidence to be of low certainty. Alliance A221208 (bevacizumab with steroids after radiosurgery) was terminated without results.</li>
<li><b>Protecting cognition during whole-brain RT:</b> in RTOG 0614, memantine delayed cognitive failure, though the primary endpoint was not met.</li>
<li><b>Dose-volume tolerance:</b> HyTEC (2021) pooled radiosurgery data link the brain volume receiving 12 Gy in one fraction (V12) to the risk of symptomatic necrosis; PENTEC (2024) pooled necrosis rates after re-irradiation in children.</li>
""" + "\n".join(tox_cns.BRAIN_TOP_BULLETS) + """
</ul>""")
    memantine = E("RTOG 0614 (USA)", "memantine vs placebo during whole-brain RT for brain metastases", [
        "Randomised, double-blind, placebo-controlled phase III. 554 accrued, 508 eligible (256 memantine, 252 placebo). WBRT 37.5 Gy in 15 fractions. Memantine started by day 3 of WBRT, built up to 10 mg twice daily, and taken for 24 weeks.",
        "Brown PD, Pugh S, Laack NN, et al. Neuro Oncol 2013;15(10):1429-1437. " + doi("10.1093/neuonc/not114") + ", " + pm(23956241) + ".",
        "Primary endpoint (delayed recall on the HVLT-R at 24 weeks): median decline 0 vs -0.90, p=0.059, not significant; only 149 patients could be analysed, giving about 35% power. Time to cognitive failure HR 0.78 (0.62-0.99), p=0.01; cognitive failure at 24 weeks 53.8% vs 64.9%. Delayed recognition, MMSE, Trail Making A and executive function were better with memantine.",
        "Toxicity: grade 3-4 events 28% in both arms; no treatment-related grade 5 events.",
        "Conclusion: memantine was well tolerated and delayed cognitive decline; the authors suggested it be considered during WBRT despite the non-significant primary endpoint. See also " + wiki("Palliation/Brain_Metastases/Overview", "Brain metastases: overview") + ".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3779047")])
    levin = E("MD Anderson (Levin 2011, USA)", "bevacizumab vs placebo for symptomatic CNS radiation necrosis", [
        "Randomised, double-blind, placebo-controlled; 14 patients with symptomatic necrosis after RT for head and neck or brain tumours. Bevacizumab 7.5 mg/kg or saline every 3 weeks for 2 doses; responders had 2 more doses. Crossover allowed on failure. Primary endpoint change in T2-FLAIR oedema volume at 6 weeks.",
        "Levin VA, Bidaut L, Hou P, et al. Int J Radiat Oncol Biol Phys 2011;79(5):1487-1495. " + doi("10.1016/j.ijrobp.2009.12.061") + ", " + pm(20399573) + ".",
        "No placebo patient responded; every patient given bevacizumab responded, including those who crossed over. Median change in T2-FLAIR volume -59% with bevacizumab vs an increase with placebo, p=0.0149; T1 contrast enhancement -63% vs +17%, p=0.0058. All bevacizumab patients improved neurologically by 6 weeks, while 5 of 7 on placebo worsened. No significant difference in the composite cognitive score.",
        "Toxicity: adverse events in 6 of 11 bevacizumab-treated patients, 3 serious (aspiration pneumonia, pulmonary embolism after deep vein thrombosis, superior sagittal sinus thrombosis); none on placebo.",
        "Conclusion: the authors called this class I evidence that bevacizumab works for radiation necrosis; the trial was small and the best dose and interval are unknown. The paper gives slightly different numbers in different places for crossover patients and for the placebo volume change.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2908725")])
    xu = E("Sun Yat-sen University (Xu 2018, China; NCT01621880)",
           "bevacizumab vs corticosteroids for brain necrosis after RT for nasopharyngeal carcinoma", [
        "Randomised; 112 eligible patients. Bevacizumab 5 mg/kg every 2 weeks for 4 cycles vs intravenous methylprednisolone 500 mg daily for 3 days, tapered, then oral prednisone 10 mg daily, for 2 months in all. Primary endpoint response at 2 months on MRI and clinically.",
        "Xu Y, et al. Int J Radiat Oncol Biol Phys 2018;101(5):1087-1095. " + pm(29885994) + ".",
        "Overall response 65.5% vs 31.5%, p&lt;0.001. Mean volume reduction on T1 contrast 25.5% vs 5.0% and on T2-FLAIR 51.8% vs 19.3%. Clinical improvement 62.1% vs 42.6%, p=0.039. Recurrence within 6 months in 14 vs 13 patients.",
        "Toxicity: hypertension was the commonest event with bevacizumab (20.6%).",
        "Conclusion: bevacizumab gave better symptom relief and imaging response than corticosteroids.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-29885994")], tags=["Read in abstract only"])
    a221208 = E("Alliance A221208 \"BEST\" (USA; NCT02490878)", "corticosteroids with bevacizumab vs with placebo for necrosis after radiosurgery for brain metastases", [
        "Double-blind randomised phase II; bevacizumab 10 mg/kg on days 1 and 15 every 28 days for 4 cycles. Terminated after 19 patients (reason not given); no results posted.",
    ], read=[("registry entry (ClinicalTrials.gov mirror)", "https://ctv.veeva.com/study/corticosteroids-bevacizumab-vs-corticosteroids-placebo-best-for-radionecrosis-after-radiosurg")],
       tags=["Randomised phase II", "Terminated; no results"])
    cochrane = E("Cochrane review (Chung 2018)", "interventions for brain radionecrosis after RT or radiosurgery", [
        "2 randomised trials and 1 prospective non-randomised study, 180 participants: bevacizumab vs placebo (Levin 2011, 14), edaravone with corticosteroids vs corticosteroids (Tang 2014, open-label, 137), vitamin E vs nothing (29). Xu 2018 was published after the search.",
        "Chung C, Bryant A, Brown PD. Cochrane Database Syst Rev 2018;7:CD011492. " + doi("10.1002/14651858.CD011492.pub2") + ", " + pm(29987845) + ".",
        "Edaravone with steroids: greater T2 reduction (mean difference 3.03, 0.14-5.92), no difference in enhancement, more clinical improvement on LENT/SOMA (OR 2.51, 1.26-5.01), similar toxicity (low certainty). No quality-of-life data and no evidence on non-drug treatments such as hyperbaric oxygen.",
        "Conclusion: good-certainty evidence is lacking; the bevacizumab response is promising but comes from a very small trial.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6513335")], tags=["Systematic review"])
    hytec = E("HyTEC (Milano 2021, AAPM working group)", "single- and multi-fraction radiosurgery dose-volume tolerance of the brain", [
        "Pooled review of published data. Milano MT, Grimm J, Niemierko A, et al. Int J Radiat Oncol Biol Phys 2021;110(1):68-86. " + doi("10.1016/j.ijrobp.2020.08.013") + ", " + pm(32921513) + ".",
        "Single-fraction radiosurgery for brain metastases: a V12 (brain tissue receiving 12 Gy) of 5 cc, 10 cc and more than 15 cc goes with a risk of symptomatic necrosis of about 10%, 15% and 20%. Rates are somewhat lower after radiosurgery for arteriovenous malformations at the same V12.",
        "3 fractions: brain V18 under 30 cc and V23 under 7 cc go with a risk under 10%. 5 fractions: V28.8 under 3 cc and under 7 cc went with no symptomatic oedema or necrosis needing surgery. Fractionation appears to reduce the risk for larger volumes.",
        "Other risk factors named: tumour diameter over 1 cm, eloquent location, earlier radiosurgery and some histologies (renal). The authors stress that the models describe the data and do not predict individual risk.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9387178")], tags=["Pooled review"])
    pentec = E("PENTEC (Ajithkumar 2024)", "brain and brainstem necrosis after re-irradiation of recurrent childhood CNS tumours", [
        "Pooled review of 17 studies, 449 children and young adults (279 ependymoma, 98 medulloblastoma). Ajithkumar T, Avanzo M, Yorke E, et al. Int J Radiat Oncol Biol Phys 2024. " + doi("10.1016/j.ijrobp.2023.12.043") + ".",
        "Brain necrosis 22/449 (4.9%, 95% CI 3.1-7.3%); brainstem necrosis 14/449 (3.1%, 1.7-5.2%). Median cumulative EQD2 (alpha/beta 2) 103.8 Gy, and 112.1 Gy in patients with brainstem necrosis. Median interval between courses 2.3 years; median time to necrosis 5.7 months. Hypofractionated re-irradiation had more events than conventional, not significant (p=0.46).",
        "Conclusion: a cumulative EQD2 of about 112 Gy (after a conventional first course) goes with a 5-7% risk of brain or brainstem necrosis at a median follow-up of 1.6 years.",
    ], read=[("abstract (MD Anderson)", "https://mdanderson.elsevierpure.com/en/publications/pentec-organ-specific-report-brain-and-brain-stem-necrosis-after-")],
       tags=["Pooled review", "Read in abstract only"])
    # Same-heading boxes show in reverse order of this list.
    write("Toxicity/Brain",
          "Brain toxicity: bevacizumab trials for radiation necrosis (Levin 2011, Xu 2018), Alliance A221208, Cochrane 2018; RTOG 0614 memantine; HyTEC 2021 radiosurgery tolerance; PENTEC 2024 re-irradiation necrosis; " + tox_cns.BRAIN_SUMMARY_ADD,
          D_TOX, tox_cns.BRAIN_SECTIONS + [top, S("top", "Protecting cognition during whole-brain RT", [memantine]),
              S("after:Treatment", "Treatment of radiation necrosis: randomised trials and review", [levin, xu, a221208, cochrane]),
              S("after:Studies", "Pooled report: necrosis after re-irradiation in children", [pentec]),
              S("after:Radiosurgery", "Dose-volume tolerance after radiosurgery", [hytec])])


def tox_brainstem():
    nci = E("NCI workshop on proton therapy for children (Haas-Kogan 2018)", "brainstem injury after proton therapy", [
        "Consensus report. Haas-Kogan D, Terezakis S, et al. Int J Radiat Oncol Biol Phys 2018;101(1):152-168. " + doi("10.1016/j.ijrobp.2018.01.013") + ".",
        "Average symptomatic brainstem toxicity across the 3 largest US paediatric proton centres was 2.38% (671 children with focal posterior fossa tumours, 2006-2016). At one centre, actuarial grade 2 or higher brainstem toxicity fell from 12.7% to 0% after its planning guidelines were changed. The consensus proton brainstem constraints are in the full paper, which was not read.",
    ], read=[("abstract (University of Minnesota)", "https://experts.umn.edu/en/publications/national-cancer-institute-workshop-on-proton-therapy-for-children/")],
       tags=["Consensus report", "Read in abstract only"])
    hytec = E("HyTEC brain report (Milano 2021)", "brainstem metastases treated with radiosurgery", [
        "Within the HyTEC brain radiosurgery review (" + doi("10.1016/j.ijrobp.2020.08.013") + "), a cited Gamma Knife series of 547 patients with brainstem metastases had grade 3 or higher toxicity in 7.4%; risk was higher with tumour volume over 1 mL and margin dose over 16 Gy. A separate HyTEC brainstem paper was not found. See " + wiki("Toxicity/Brain", "brain toxicity") + " for the brain tolerance figures.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9387178")], tags=["Pooled review"])
    pentec = E("PENTEC (Ajithkumar 2024)", "brainstem necrosis after re-irradiation of recurrent childhood CNS tumours", [
        "449 children and young adults from 17 studies: brainstem necrosis 14/449 (3.1%, 95% CI 1.7-5.2%); median cumulative EQD2 (alpha/beta 2) 112.1 Gy in those with brainstem necrosis. " + doi("10.1016/j.ijrobp.2023.12.043") + ". The main PENTEC brain and brainstem report (without re-irradiation) could not be opened.",
    ], read=[("abstract (MD Anderson)", "https://mdanderson.elsevierpure.com/en/publications/pentec-organ-specific-report-brain-and-brain-stem-necrosis-after-")],
       tags=["Pooled review", "Read in abstract only"])
    write("Toxicity/Brainstem",
          "Brainstem toxicity: NCI paediatric proton brainstem workshop (2018), HyTEC brainstem metastasis data, PENTEC 2024 re-irradiation brainstem necrosis; " + tox_cns.BRAINSTEM_SUMMARY_ADD,
          D_TOX, tox_cns.BRAINSTEM_SECTIONS + [S("top", "Brainstem necrosis: pooled and consensus reports", [nci, hytec, pentec],
                intro="No randomised trials of brainstem tolerance exist. These pooled reports give the best available figures.")])


# ---------------------------------------------------------------- Chordoma and chondrosarcoma
ESMO_BONE = ("Strauss SJ, Frezza AM, Abecassis N, et al. Bone sarcomas: ESMO-EURACAN-GENTURIS-ERNPaedCan Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2021;32(12):1520-1536 ("
             + doi("10.1016/j.annonc.2021.08.1995") + ", " + pm(34500044) + "; accepted manuscript read at "
             + a("https://discovery.ucl.ac.uk/10142480/1/ESMO%20EURACAN%20GENTURIS%20PaedCan-BONE-Manuscript-Revised-Clean-TablesFiguresSupplementary.pdf", "UCL") + ")")


def chordoma():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trial results have been published. The Heidelberg HIT-1 trial (carbon ions vs protons for skull base chordoma) has not reported comparative results.</li>
<li>A 2024 meta-analysis of mostly retrospective series found similar 5-year local control with protons (76%) and carbon ions (74%).</li>
<li>The ESMO bone sarcoma guideline (2021) calls for at least 74 Gy and names particle therapy as the treatment of choice; the Chordoma Global Consensus Group (2017) gives advice for recurrent disease. Both are summarised in the orange box.</li>
</ul>""")
    guide = G("after:Treatment_Overview", "ESMO 2021 and Chordoma Global Consensus Group 2017: radiotherapy for chordoma", [
        ("Dose and modality (ESMO)", "High doses, at least 74 Gy, are needed. Particle therapy allows dose escalation with better local control and survival and should be considered the treatment of choice; conformal photon RT is acceptable if it gives equivalent dose uniformity and sparing of organs at risk.", "II, B (photons V, B)"),
        ("Skull base and upper cervical spine (ESMO)", "Adjuvant RT should always be considered; R1-R2 surgery followed by high-dose RT is described as the treatment of choice. Definitive RT without debulking is an alternative when complete resection is not feasible, the patient is inoperable or the sequelae would be unacceptable.", "V, B; V, C"),
        ("Sacrum and mobile spine (ESMO)", "Adjuvant RT for R1 margins. Tumours at S4 and below: surgery first; above S3, discuss alternatives including RT.", "IV, B"),
        ("Recurrent disease (Consensus Group)", "If there was no earlier RT, consider postoperative RT, especially after R1 resection; preoperative RT can be considered. Curative RT in RT-naive disease: photons or protons to at least 74 GyE in 1.8-2 GyE fractions, or carbon ions moderately hypofractionated (3-4.4 Gy RBE per fraction to 60-70.4 Gy RBE). Re-irradiation only if organ-at-risk constraints can be met with adequate coverage; carbon ions may be considered after earlier low-LET RT. Metal implants may favour photons over particles.", "V-A to IV-B"),
    ], "From: " + ESMO_BONE + "; Stacchiotti S, Gronchi A, Fossati P, et al. Best practices for the management of local-regional recurrent chordoma: a position paper by the Chordoma Global Consensus Group. Ann Oncol 2017;28(6):1230-1242 ("
       + doi("10.1093/annonc/mdx054") + ", " + pm(28184416) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5452071", "PMC") + "). The earlier consensus (Stacchiotti S, Sommer J. Lancet Oncol 2015;16(2):e71-83, "
       + doi("10.1016/S1470-2045(14)71190-8") + ") could be read only in abstract, so its RT advice is not summarised. Summarised in NeoRO's words.")
    hit1 = E("HIT-1 (Heidelberg University; NCT01182779)", "carbon ions vs protons for skull base chordoma", [
        "Randomised phase III; carbon ions 60-66 Gy (RBE) vs protons 70-76 Gy (RBE), as described by Mattke 2023. Listed as ongoing in 2023; no comparative results found.",
        ("Related non-randomised series from the same centre (outside the trial):", [
            "Mattke M, Ohlinger M, Bougatf N, et al. Strahlenther Onkol 2023;199:160-168. " + doi("10.1007/s00066-022-02002-4") + ". 147 patients with gross residual skull base chordoma: 111 carbon ions (median 66 Gy RBE in 3 Gy RBE fractions) and 36 protons (median 74 Gy RBE in 2 Gy RBE fractions). Median follow-up 49.3 months.",
            "Local control at 1, 3 and 5 years 97%, 80% and 61% (protons) vs 96%, 80% and 65% (carbon), p=0.87; overall survival 100%, 92% and 92% vs 99%, 91% and 83%, p=0.45. Temporal lobe reactions 31% vs 29.8%; 20 patients had temporal lobe necrosis, mostly without symptoms or responding to steroids or bevacizumab; no grade 4 events or treatment deaths.",
        ]),
    ], read=[("Mattke 2023 (Springer)", "https://link.springer.com/article/10.1007/s00066-022-02002-4")], tags=["Ongoing", "Not randomised (series)"])
    rodrigues = E("Meta-analysis (Rodrigues 2024, Virginia, USA)", "proton vs carbon ion RT for skull base chordoma", [
        "14 studies (10 retrospective, 3 prospective, 1 trial), 1,145 patients (671 protons, 474 carbon ions), with meta-regression and trial sequential analysis. Rodrigues ACLF, Tos SM, Shaaban A, et al. Neurosurg Rev 2024;47:893. " + doi("10.1007/s10143-024-03117-1") + ".",
        "Pooled 5-year local control 76% (69-83%) with protons vs 74% (65-83%) with carbon ions, RR 1.04 (0.86-1.26), p=0.70. 5-year overall survival 83% vs 89%, RR 1.00 (0.83-1.20). 3-year local control 90% vs 83%, p=0.05. The trial sequential analysis showed that the information size had not been reached.",
        "Toxicity: acute effects mostly grade 1-2; late grade 3-4 effects, especially radiation necrosis, appeared more frequent with carbon ions in the authors' figure, without formal confirmation.",
        "Conclusion: both give comparable long-term results; larger studies are needed.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11625079/")], tags=["Meta-analysis"])
    write("Chordoma",
          "Chordoma: ESMO 2021 bone sarcoma guideline and Chordoma Global Consensus 2017 (recurrent disease); HIT-1 carbon vs proton trial (unreported) and Heidelberg series; Rodrigues 2024 proton vs carbon meta-analysis",
          D, [top, guide, S("after:Carbon_Ion_Radiotherapy", "Protons vs carbon ions", [hit1, rodrigues])])


def chondrosarcoma():
    guide = G("after:Treatment_Overview", "ESMO 2021: radiotherapy for chondrosarcoma", [
        ("Skull base", "High-dose RT is recommended for skull base chondrosarcoma (local control of 80-90% reported); modern techniques, including heavy-particle RT, should be considered.", "III, B"),
        ("Conventional chondrosarcoma elsewhere", "RT can be considered for unresectable disease, after incomplete surgery and for palliation.", "IV, B"),
        ("Other subtypes", "Mesenchymal chondrosarcoma: usually adjuvant or neoadjuvant chemotherapy with an anthracycline and an alkylating agent [IV, C]. Dedifferentiated chondrosarcoma: chemotherapy can be considered [V, C].", ""),
    ], "From: " + ESMO_BONE + ". Summarised in NeoRO's words.")
    csp12c = E("CSP12C (Heidelberg University; NCT01182753)", "carbon ions vs protons for low- and intermediate-grade skull base chondrosarcoma", [
        "Randomised, open-label, single centre (HIT); about 154 patients aged 18-80. Carbon ions: 45 Gy(E) in 15 fractions of 3 Gy(E) to the larger volume, then a boost to 60 Gy(E). Protons: 50-56 Gy(E) in 2 Gy(E) fractions, then a boost to 70 Gy(E). Primary endpoint 5-year local progression-free survival. Status unknown; no results posted.",
    ], read=[("registry entry (ClinicalTrials.gov mirror)", "https://ctv.veeva.com/study/trial-of-proton-versus-carbon-ion-radiation-therapy-in-patients-with-low-and-inter-mediate-grade-cho")],
       tags=["Ongoing or unreported"])
    write("Sarcoma/Chondrosarcoma",
          "Chondrosarcoma: ESMO 2021 bone sarcoma guideline (high-dose RT for skull base disease); CSP12C carbon vs proton randomised trial (no results)",
          D, [guide, S("after:Proton_Beam_Radiotherapy", "Randomised trial: protons vs carbon ions", [csp12c],
                         intro="No randomised results have been published for skull base chondrosarcoma.")])


# ---------------------------------------------------------------- Paraganglioma
def paraganglioma():
    fatima = E("Meta-analysis (Fatima 2021, Stanford, USA)", "radiosurgery for head and neck paragangliomas", [
        "37 articles, 1,144 tumours (993 glomus jugulare, 94 tympanicum, 28 carotid body, 16 vagale). Fatima N, Pollom E, Soltys S, Chang SD, Meola A. Neurosurg Rev 2021;44(2):741-752. " + doi("10.1007/s10143-020-01292-5") + ". Median follow-up 44 months.",
        "Pooled local control 94.2%. A median marginal dose of 15 Gy (range 12-30 Gy) was needed for local control of 90% or more. The complication rate was not read.",
        "Conclusion: radiosurgery is associated with good clinical and radiological outcomes.",
    ], read=[("abstract (Springer)", "https://link.springer.com/content/pdf/10.1007/s10143-020-01292-5.pdf")], tags=["Meta-analysis", "Read in abstract only"])
    guide = G("after:Treatment", "International guideline 2023 (SDHD variant carriers): radiotherapy for head and neck paraganglioma", [
        ("Observation first", "Newly diagnosed jugular, vagal and carotid paragangliomas without a compelling reason to treat should first be observed to see how they behave (median growth may be about 1 mm a year).", "R6: strong, low"),
        ("When to treat", "Intervene for sustained growth, compression of vital structures or progression after RT.", "R7: strong, low"),
        ("Radiotherapy", "RT is recommended for radiologically progressive or symptomatic tumours; elderly or comorbid patients, and those with difficult resections or cranial nerve palsies, are strong candidates for primary RT. RT is also recommended for progressive residual or recurrent disease after surgery.", "R15, R16: strong, low"),
        ("Technique", "Radiosurgery as primary treatment or alongside resection; single-fraction radiosurgery works best for tumours under 3 cm; hypofractionated RT may be recommended for larger tumours.", "R17: strong, moderate"),
    ], "From: Ahmad M, Amar L, Bourdeau I, et al. Clinical guideline on the management of pheochromocytoma and paraganglioma in patients harboring germline pathogenic variants in the succinate dehydrogenase subunit D gene. Lancet Diabetes Endocrinol 2023;11(5):345-361 ("
       + doi("10.1016/S2213-8587(23)00038-4") + ", " + pm(37011647) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10182476", "PMC") + "). Written for SDHD carriers, but its RT evidence concerns head and neck paragangliomas in general. No randomised trials exist. Summarised in NeoRO's words.")
    write("Paraganglioma",
          "Paraganglioma: Fatima 2021 meta-analysis of radiosurgery (local control 94.2%); 2023 international SDHD guideline RT recommendations; 25 December 2026: Alberta 2026 guideline with RT doses, NANETS 2021, ESMO-EURACAN 2020, AAES 2022, further meta-analyses (Campbell, Dharnipragada, Suarez, Ivan, Guss), the Sheehan multicentre series, and metastatic phaeochromocytoma and paraganglioma (FIRSTMAPPP, 131I-MIBG, 177Lu-DOTATATE, belzutifan, cabozantinib, EBRT)",
          "2026-12-25", extra("Paraganglioma", [guide, S("after:Stereotactic_Radiosurgery", "Meta-analysis", [fatima])]))


# ---------------------------------------------------------------- Solitary fibrous tumour
def sft():
    note = HTML("top", "<p><b>Name change:</b> the 2021 WHO classification of CNS tumours (CNS5) no longer uses the term haemangiopericytoma, to match soft tissue pathology. These tumours are now <b>solitary fibrous tumour</b>, graded CNS WHO 1, 2 or 3, with a characteristic NAB2-STAT6 fusion. Louis DN, Perry A, Wesseling P, et al. Neuro Oncol 2021;23(8):1231-1251 (" + doi("10.1093/neuonc/noab106") + ", " + pm(34185076) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/8328013", "PMC") + "). No randomised trials of radiotherapy exist.</p>")
    kwon = E("Meta-analysis (Kwon 2023, Korea)", "extent of resection and postoperative RT in intracranial solitary fibrous tumour", [
        "27 studies, 1,348 patients (723 with postoperative RT vs 578 surgery alone; 819 gross total vs 381 subtotal resection). Kwon SM, Na MK, Choi KS, et al. Neurosurg Rev 2023;46:138. " + doi("10.1007/s10143-023-02046-9") + ", " + pm(37294374) + ".",
        "Postoperative RT was associated with better PFS at 1, 3, 5 and 10 years, and better overall survival at 3 and 5 years but not at 10 years. Hazard ratios were not read.",
        "Conclusion: gross total resection and postoperative RT both bring PFS and survival benefits; the authors favour aggressive resection followed by RT where feasible.",
    ], read=[("abstract (Springer)", "https://link.springer.com/10.1007/s10143-023-02046-9")], tags=["Meta-analysis", "Read in abstract only"])
    haas = E("European sarcoma centres (Haas 2020)", "surgery alone vs surgery and postoperative RT for primary meningeal solitary fibrous tumour", [
        "Retrospective, 48 adults treated 1990-2018 at 7 sarcoma centres: 7 surgery alone, 41 surgery and RT. Haas RL, Walraven I, Lecointe-Artzner E, et al. Acta Oncol 2020. " + doi("10.1080/0284186X.2020.1826574") + ".",
        "5-year local control 60% vs 90%, p=0.052. R1 resection was linked to worse local control; mitotic count was linked to overall survival.",
        "Conclusion: adding RT to surgery may reduce the risk of local failure.",
    ], read=[("abstract (Leiden University)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/3182041")], tags=["Not randomised", "Read in abstract only"])
    write("Sarcoma/Hemangiopericytoma",
          "Haemangiopericytoma: WHO 2021 renaming to solitary fibrous tumour; Kwon 2023 meta-analysis of postoperative RT; Haas 2020 multicentre series",
          D, [note, S("after:Overview", "Postoperative RT: meta-analysis and multicentre series", [kwon, haas])])


# ---------------------------------------------------------------- Cavernous malformations
def cavernous():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trial has compared radiosurgery, surgery and observation.</li>
<li>The Angioma Alliance guideline (2017) allows radiosurgery for a solitary malformation in an eloquent area after a symptomatic bleed when surgery is too risky, and advises against it for asymptomatic, surgically accessible or familial lesions.</li>
<li>A 2024 meta-analysis found far fewer bleeds after radiosurgery than before it for deep-seated malformations, but such before-and-after comparisons are distorted by the natural clustering of bleeds.</li>
<li>The related page <i>Cerebral Cavernous Malformation</i> holds the Poorthuis 2013 meta-regression.</li>
</ul>""")
    guide = G("after:Treatment", "Angioma Alliance 2017: management of cerebral cavernous malformations", [
        ("Radiosurgery", "May be considered for a solitary malformation that has bled with symptoms, if it lies in an eloquent area where the surgical risk is unacceptably high.", "Class IIb, level B"),
        ("When not to use radiosurgery", "Not recommended for asymptomatic malformations, for those that are surgically accessible, or in familial disease (concern that it may cause new malformations).", "Class III, level C"),
        ("Surgery", "Resection is not recommended for asymptomatic malformations, especially eloquent, deep or brainstem ones [III, B]; it may be considered for a solitary asymptomatic, easily accessible, non-eloquent lesion [IIb, C], for symptomatic accessible lesions [IIb, B] and for deep lesions after a bleed [IIb, B]. Early surgery should be considered for epilepsy [IIa, B]; support is weaker for brainstem lesions after one disabling bleed [IIb, C].", ""),
    ], "From: Akers A, Al-Shahi Salman R, Awad IA, et al. Synopsis of guidelines for the clinical management of cerebral cavernous malformations. Neurosurgery 2017;80(5):665-680 ("
       + doi("10.1093/neuros/nyx091") + ", " + pm(28387823) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5808153", "PMC") + "). An ISRS practice guideline on radiosurgery for cavernous malformations was published in 2024 (Tos SM, et al. World Neurosurg 2024;192:e366-e401, "
       + doi("10.1016/j.wneu.2024.09.106") + "), but its recommendations could not be opened, so they are not summarised. Summarised in NeoRO's words.")
    tos = E("Meta-analysis (Tos 2024, Virginia, USA)", "radiosurgery for deep-seated cavernous malformations", [
        "14 studies, 850 patients (855 lesions); 9 studies of brainstem lesions. Bleed rates after vs before radiosurgery in the same patients. Tos SM, Mantziaris G, Shaaban A, Sheehan JP. Neurosurg Rev 2024. " + doi("10.1007/s10143-024-02434-9") + ".",
        "Bleed rate after vs before radiosurgery: RR 0.13 (0.11-0.16) overall; 0.22 (0.18-0.28) in the first 2 years and 0.07 (0.05-0.09) after 2 years. Brainstem only: 0.13 (0.10-0.17).",
        "Toxicity: symptomatic radiation-induced change 9% (7-11%). Permanent adverse radiation effects were reported as 3%, but the confidence interval as printed does not fit.",
        "Conclusion: radiosurgery reduced bleed rates and is a reasonable option after a symptomatic bleed, given the risks of surgery in deep locations. Comparing bleeds before and after treatment overstates the effect, because bleeds tend to cluster and then settle.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11039535/")], tags=["Meta-analysis"])
    brainstem = E("Brainstem cavernous malformations, Gamma Knife multicentre series (Sci Rep 2024)", "radiosurgery at 11 centres", [
        "170 patients: annual bleed rate 14.8 per 100 lesion-years before vs 2.3 after radiosurgery; adverse radiation effects 5.3% (symptomatic 2.4%); clinical worsening 8.0% at a median of 3.4 years. Sci Rep 2024;14(1):25933. " + doi("10.1038/s41598-024-77140-z") + ", " + pm(39472707) + ".",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/39472707/")], tags=["Not randomised", "Read in abstract only"])
    write("CNS/Cavernous_malformation",
          "Cavernous malformation: Angioma Alliance 2017 guideline; Tos 2024 meta-analysis of radiosurgery for deep-seated lesions; brainstem Gamma Knife multicentre series 2024",
          D, [top, guide, S("after:Stereotactic_radiosurgery", "Radiosurgery: meta-analysis and series", [tos, brainstem])])
    write("CNS/Cerebral_Cavernous_Malformation",
          "Cerebral cavernous malformation: pointer to the 2017 guideline and 2024 radiosurgery meta-analysis on the Cavernous malformation page",
          D, [HTML("top", "<p>Checked in December 2026: no randomised trials exist. The Angioma Alliance guideline (2017) and a 2024 meta-analysis of radiosurgery for deep-seated malformations are summarised on the "
                    + wiki("CNS/Cavernous_malformation", "Cavernous malformation") + " page, which covers the same condition.</p>")])


# ---------------------------------------------------------------- Pain and headache
def cluster():
    franzini = E("Systematic review (Franzini 2022, Milan, Italy)", "Gamma Knife radiosurgery for cluster headache", [
        "5 studies, 52 patients (48 analysed); target trigeminal nerve in 34, sphenopalatine ganglion in 1, both in 13. Franzini A, Clerici E, Navarria P, et al. Neurosurg Rev 2022;45:1923-1931. " + doi("10.1007/s10143-021-01725-9") + ".",
        "Initial meaningful pain reduction in 37/48 (77%; 60-100% across studies), lasting to last follow-up in 20 (42%).",
        "Toxicity: trigeminal sensory disturbance 28 (58%); deafferentation pain 3 (6%).",
        "Conclusion: the evidence comes from a few small, open, varied studies; short-term relief is high but long-term results are inconsistent.",
    ], read=[("Springer", "https://link.springer.com/article/10.1007/s10143-021-01725-9")], tags=["Systematic review"])
    haji = E("Meta-analysis (Hajikarimloo 2026)", "radiosurgery for cluster headache", [
        "5 studies, 51 patients, all Gamma Knife; trigeminal nerve alone or trigeminal nerve and sphenopalatine ganglion. Hajikarimloo B, Tos SM, Mohammadzadeh I, et al. Published online 31 January 2026. " + doi("10.1007/s10143-025-04119-3") + ".",
        "Initial complete pain relief 60.1% (95% CI 24.4-91.3%); initial adequate relief 80% (67-91%). At last follow-up before salvage: complete relief 28.8% (0.0-89.3%), adequate relief 41.7% (0.01-91.8%); recurrence 59.8% (22.9-92.1%); salvage treatment 19%.",
        "Toxicity: adverse radiation effects 50-90% across studies (mostly transient; permanent 0-20%); not pooled.",
        "Conclusion: early improvement with limited durability; a selective, temporising option needing careful counselling. Sensory side effects are more frequent than after radiosurgery for trigeminal neuralgia.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12860871/")], tags=["Meta-analysis"])
    write("CNS/Cluster_Headaches",
          "Cluster headache: Franzini 2022 systematic review and Hajikarimloo 2026 meta-analysis of Gamma Knife radiosurgery",
          D, [S("top", "Systematic reviews of radiosurgery (December 2026)", [franzini, haji],
                intro="No randomised trials exist. Both reviews pool the same few small Gamma Knife series.")])


def sphenopalatine():
    write("CNS/Sphenopalatine_neuralgia", "Sphenopalatine neuralgia: reviewed December 2026, nothing new (note added)",
          D, [HTML("top", "<p>Checked in December 2026: no randomised trials, guidelines or systematic reviews of radiotherapy or radiosurgery for sphenopalatine neuralgia were found, only case reports such as the one below. Data on radiosurgery aimed at the sphenopalatine ganglion are within the reviews on the "
                    + wiki("CNS/Cluster_Headaches", "Cluster headache") + " page.</p>")])


def cancer_pain():
    hu = E("Narrative review (Hu 2025, China)", "hypophysectomy, pituitary neuroadenolysis and pituitary radiosurgery for refractory cancer pain", [
        "Historical review, not systematic. Hu Y, Zhang W, Chen Z, et al. Front Neurol 2025;15:1529944. " + doi("10.3389/fneur.2024.1529944") + ".",
        "Pituitary radiosurgery (64 patients across series): initial pain relief 95.9% (range 80-100%), long-term 73.5% (30-100%); diabetes insipidus 0-14.3%; visual or cranial nerve effects rare (one transient abducens palsy). Early series at 200-250 Gy had frequent diabetes insipidus and hormone deficits. Surgical hypophysectomy (117 patients): initial relief 85.5%; neuroadenolysis (397 patients): about 75%.",
        "Conclusion: radiosurgery has the best safety profile with high initial efficacy; the best dose and the mechanism are unknown, and larger studies are needed.",
    ], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2024.1529944/full")], tags=["Narrative review"])
    write("CNS/Cancer_pain", "Cancer pain: Hu 2025 review of pituitary radiosurgery for refractory cancer pain",
          D, [S("top", "Pituitary radiosurgery for cancer pain: review", [hu],
                intro="Checked in December 2026: no randomised trials were found.")])


def tn():
    guide = G("after:Treatment", "European Academy of Neurology 2019: surgery and radiosurgery for trigeminal neuralgia", [
        ("When to offer surgery", "Offer surgery when pain is not controlled well enough with medication.", "Very low quality"),
        ("Classical trigeminal neuralgia", "Microvascular decompression is recommended as first-line surgery when MRI shows neurovascular contact with morphological change (strong, high quality), and is preferred over Gamma Knife radiosurgery for patients willing and able to have posterior fossa surgery (strong, low quality).", ""),
        ("No neurovascular contact", "When MRI shows no neurovascular contact, neuroablative treatments, including Gamma Knife radiosurgery, should be preferred. For idiopathic trigeminal neuralgia, no neuroablative treatment is preferred over another.", ""),
        ("Evidence summarised", "In 4 prospective non-randomised studies (561 patients), pain-free rates were about 68-88% after microvascular decompression vs 24-71% after Gamma Knife at 1-2 years, and 61-88% vs 33-56% at 4-5 years (low quality).", ""),
    ], "From: Bendtsen L, Zakrzewska JM, Abbott J, et al. European Academy of Neurology guideline on trigeminal neuralgia. Eur J Neurol 2019;26(6):831-849 ("
       + doi("10.1111/ene.13950") + ", " + pm(30860637) + "; submitted manuscript read at " + a("https://discovery.ucl.ac.uk/10096165/1/Zakrzewska%20_190120%20EAN%20TN%20guidelines%20Submitted%20manuscript.pdf", "UCL")
       + ", so wording may differ slightly from the final paper). See also the ISRS 2019 review on the " + wiki("CNS/Trigeminal_neuralgia/Treatment", "Treatment") + " page. Summarised in NeoRO's words.")
    write("CNS/Trigeminal_neuralgia/Overview", "Trigeminal neuralgia: European Academy of Neurology 2019 guideline (surgery and radiosurgery)", D, [guide])
    valeri = E("Meta-analysis (Valeri 2025, Italy)", "repeat radiosurgery for recurrent or refractory trigeminal neuralgia", [
        "13 retrospective studies, 461 patients (434 in the meta-analysis), all Gamma Knife. Mean maximum dose 77.5 Gy at the first and 67.6 Gy at the second treatment; mean cumulative 145.9 Gy (105-180 Gy). Valeri F, Della Pepa GM, et al. Neurosurg Rev 2025;48(1):720. " + doi("10.1007/s10143-025-03853-y") + ", " + pm(41108438) + ".",
        "Pain relief (BNI I-III) after the second treatment 73% (317/434); recurrence 101/428 (23.5%) at a mean of 19.2 months. A good response to the first treatment predicted response to the second, OR 6.00 (1.34-26.81).",
        "Toxicity: new or worse facial numbness in 43.8% (202/461), mostly mild; anaesthesia dolorosa 6 (1%). Numbness was 23.5% in studies before 2010 vs 48.7% after 2010, when doses were higher. No radionecrosis or brainstem damage reported.",
        "Conclusion: repeat radiosurgery is effective and relatively safe; standard protocols and dose reporting are needed.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12535530/")], tags=["Meta-analysis"])
    write("CNS/Trigeminal_neuralgia/Retreatment", "Trigeminal neuralgia retreatment: Valeri 2025 meta-analysis of repeat radiosurgery",
          D, [S("after:Gamma_Knife_Retreatment", "Meta-analysis of repeat radiosurgery", [valeri])])
    write("CNS/Trigeminal_neuralgia/Retrospective", "Trigeminal neuralgia retrospective series: reviewed December 2026, nothing new (note added)",
          D, [HTML("top", "<p>Checked in December 2026: no randomised trials of radiosurgery for trigeminal neuralgia were found. The single-centre series below are summarised by the ISRS systematic review (2019) on the "
                    + wiki("CNS/Trigeminal_neuralgia/Treatment", "Treatment") + " page; a 2025 meta-analysis of repeat radiosurgery is on the "
                    + wiki("CNS/Trigeminal_neuralgia/Retreatment", "Retreatment") + " page, and the European Academy of Neurology guideline (2019) on the "
                    + wiki("CNS/Trigeminal_neuralgia/Overview", "Overview") + " page.</p>")])


# ---------------------------------------------------------------- Introduction and miscellaneous
def intro():
    write("CNS/Introduction", "CNS introduction: note on WHO 2021 naming (haemangiopericytoma is now solitary fibrous tumour)",
          D, [HTML("after:CNS_tumors_that_are_most_likely_to_metastasize_outside_the_CNS",
                   "<p><b>Naming:</b> the 2021 WHO classification of CNS tumours (CNS5) dropped the term haemangiopericytoma. These tumours are now called <b>solitary fibrous tumour</b> (CNS WHO grade 1, 2 or 3; NAB2-STAT6 fusion). Louis DN, Perry A, Wesseling P, et al. Neuro Oncol 2021;23(8):1231-1251 ("
                   + doi("10.1093/neuonc/noab106") + ", " + pm(34185076) + "). See " + wiki("Sarcoma/Hemangiopericytoma", "Haemangiopericytoma") + ".</p>")])


def misc():
    write("CNS/Miscellaneous_CNS", "Miscellaneous CNS: WHO 2021 classification note for meningeal melanocytic tumours; reviewed, nothing new at trial level",
          D, [HTML("after:Meningeal_Melanocytomas",
                   "<p>Checked in December 2026: no randomised trials or new guidelines on radiotherapy for meningeal melanocytoma were found. The 2021 WHO classification of CNS tumours lists meningeal melanocytoma and meningeal melanoma among the circumscribed meningeal melanocytic neoplasms, with characteristic alterations in GNAQ, GNA11, PLCB4 or CYSLTR2. Louis DN, Perry A, Wesseling P, et al. Neuro Oncol 2021;23(8):1231-1251 ("
                   + doi("10.1093/neuonc/noab106") + ", " + pm(34185076) + ").</p>")])


# ---------------------------------------------------------------- RTOG brain list
def rtog():
    def li(trial, text):
        return f"<li><b>RTOG {trial}</b>: {text}</li>"
    rows = [
        li("0837 (cediranib with chemoradiation, newly diagnosed glioblastoma; randomised phase II)",
           "158 randomised. cediranib vs placebo: 6-month PFS 46.6% vs 24.5% (p=0.005); median PFS 6.2 vs 2.7 months, HR 0.67 (0.47-0.95); median overall survival 14.5 vs 13.8 months, HR 0.87 (0.60-1.24), p=0.44; more grade 3 or higher events with cediranib. Batchelor TT, Won M, Chakravarti A, et al. Neuro-Oncol Adv 2023;5(1):vdad116 ("
           + doi("10.1093/noajnl/vdad116") + ", " + pm(38024244) + ")."),
        li("0834 (CATNON)", "published; see " + wiki("CNS/Anaplastic_glioma", "Anaplastic glioma") + " and " + wiki("CNS/Glioma/Randomized", "Glioma: randomised trials") + "."),
        li("0825 (bevacizumab with chemoradiation, glioblastoma)", "published; see " + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "High-grade glioma: adjuvant therapy") + "."),
        li("0627 (dasatinib, recurrent glioblastoma; phase II)",
           "6-month PFS 6%, median overall survival 7.9 months; judged ineffective and closed before stage 2. Lassman AB, Pugh SL, Gilbert MR, et al. Neuro Oncol 2015;17(7):992-998."),
        li("0625 (bevacizumab with irinotecan vs with dose-dense temozolomide, recurrent glioblastoma; randomised phase II)",
           "117 eligible. 6-month PFS 39% (with temozolomide) vs 38.6% (with irinotecan); median overall survival 9.4 vs 7.7 months; both arms passed the 35% threshold. Gilbert MR, Pugh SL, Aldape K, et al. J Neurooncol 2016;131(1):193-199 ("
           + doi("10.1007/s11060-016-2288-5") + ", " + pm(27770279) + ")."),
        li("0614 (memantine during whole-brain RT; phase III)",
           "primary endpoint not met (p=0.059), but memantine delayed cognitive failure, HR 0.78 (0.62-0.99). Brown PD, et al. Neuro Oncol 2013 (" + pm(23956241) + "). Detail on " + wiki("Toxicity/Brain", "Brain toxicity") + "."),
        li("0611 (urinary VEGF and MMP in glioblastoma)", "not checked in this review."),
        li("0539 (risk-adapted meningioma)", "published; see " + wiki("CNS/Meningioma", "Meningioma") + "."),
        li("0525 (dose-dense temozolomide, glioblastoma)", "published; see " + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "High-grade glioma: adjuvant therapy") + "."),
        li("0320 (WBRT and radiosurgery alone or with temozolomide or erlotinib, 1-3 brain metastases from non-small cell lung cancer; phase III)",
           "closed for slow accrual after 126 of 381 planned. Median overall survival 13.4 vs 6.3 vs 6.1 months (not significant); grade 3-5 toxicity 11% vs 41% vs 49% (p&lt;0.001). The drugs did not improve survival and may have harmed. Sperduto PW, Wang M, Robins HI, et al. Int J Radiat Oncol Biol Phys 2013;85(5):1312-1318 ("
           + doi("10.1016/j.ijrobp.2012.11.042") + ", " + pm(23391814) + ")."),
        li("0227 (primary CNS lymphoma: rituximab, methotrexate and temozolomide, hyperfractionated WBRT 36 Gy in 1.2 Gy twice daily, then temozolomide; phase I/II)",
           "53 patients in phase II: 2-year overall survival 80.8% (vs 64% historical, p=0.006), 2-year PFS 63.6%; median overall survival 7.5 years; MMSE decline over 3 points in 1 of 33. Glass J, Won M, Schultz CJ, et al. J Clin Oncol 2016;34(14):1620-1625 ("
           + doi("10.1200/JCO.2015.64.8634") + ", " + pm(27022122) + "). See " + wiki("Primary_CNS_Lymphoma", "Primary CNS lymphoma") + "."),
        li("9813 (RT with temozolomide vs with nitrosourea, anaplastic astrocytoma)", "not checked in this review."),
        li("0513 (motexafin gadolinium, temozolomide and RT, glioblastoma; phase I/II)",
           "87 treated in phase II: median overall survival 15.6 months vs 13.69 months historical (p=0.36), no significant benefit. Brachman DG, Pugh SL, Ashby LS, et al. Int J Radiat Oncol Biol Phys 2015;91(5):961-967 ("
           + doi("10.1016/j.ijrobp.2014.12.050") + ", " + pm(25832688) + ")."),
        li("0424 (temozolomide with RT, high-risk low-grade glioma; phase II)",
           "129 eligible; median overall survival 8.2 years and PFS 4.5 years as cited in the molecular update, with better survival for IDH-mutant tumours. Fleming JL, Pugh SL, Fisher BJ, et al. JCO Precis Oncol 2021;5:1397-1407 ("
           + doi("10.1200/PO.21.00112") + "). See " + wiki("CNS/Low_grade_glioma", "Low-grade glioma") + "."),
        li("9802 (low-grade glioma) and 9402 (anaplastic oligodendroglioma)",
           "see " + wiki("CNS/Low_grade_glioma", "Low-grade glioma") + " and " + wiki("CNS/Anaplastic_glioma", "Anaplastic glioma") + "."),
        li("9508 (WBRT with vs without radiosurgery boost)", "see " + wiki("Palliation/Brain_Metastases/Randomized", "Brain metastases: randomised trials") + "."),
    ]
    body = ("<h3>Results of the trials listed below (checked December 2026)</h3>\n"
            "<p>All the trials in the \"open trials\" table below have now closed. One or two lines per trial; detailed entries are on the linked pages. Older trials in the closed table already carry PubMed links and were not re-checked.</p>\n<ul>\n"
            + "\n".join(rows) + "\n</ul>")
    write("CNS/RTOG_Brain",
          "RTOG brain trials: results for 0837, 0627, 0625, 0614, 0320, 0227, 0513 and 0424, with links to pages holding CATNON, 0825, 0525, 0539, 9802, 9402 and 9508",
          D, [HTML("top", body)])


from ne_merge import extra  # noqa: E402  (boxes added on 25 December 2026 with the neuroendocrine section)


def main():
    epilepsy(); csf(); tox_brain(); tox_brainstem(); chordoma(); chondrosarcoma(); paraganglioma(); sft()
    cavernous(); cluster(); sphenopalatine(); cancer_pain(); tn(); intro(); misc(); rtog()


if __name__ == "__main__":
    main()
