#!/usr/bin/env python3
"""NeoRO update files for the non-glioma CNS pages (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Run: python3 scripts/gen_cns_other.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki
from gen_cns_glioma import fig

D = "2026-12-20"


def meningioma():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>ROAM/EORTC-1308</b> (Lancet 2026), a randomised phase III trial: after complete resection of a grade 2 (atypical) meningioma, 60 Gy in 30 fractions halved the risk of recurrence (5-year disease-free survival 79.9% vs 64.3%), with no difference in overall survival and more adverse events. NRG BN003 asks the same question and is still recruiting.</li>
<li>Long-term <b>RTOG 0539</b> results (2026) support observation for low-risk meningioma.</li>
<li>The 2021 WHO classification added molecular grading criteria (below), and EANO published a meningioma guideline in 2021, before ROAM.</li>
</ul>""")
    who = HTML("after:WHO_Classification", "<p><b>WHO 2021 (CNS5) grading.</b> Grade 3: 20 or more mitoses per 10 high-power fields, frank anaplasia, TERT promoter mutation or CDKN2A/B homozygous deletion. Grade 2: brain invasion alone, 4 or more mitoses per 10 high-power fields, or 3 of 5 minor features (spontaneous necrosis, sheeting, macronucleoli, hypercellularity, small cells); chordoid and clear cell subtypes are grade 2. "
               "Source: Marastoni E, Barresi V. Cancers (Basel) 2023;15(11):2945 (" + doi("10.3390/cancers15112945") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10251969", "PMC") + ").</p>")
    roam = E("ROAM/EORTC-1308 (UK-led, 58 centres, 11 countries)", "early adjuvant RT vs MRI observation after complete resection of grade 2 (atypical) meningioma", [
        "Randomized, open-label phase III. 157 patients (2016-2021) aged 16 or more, Simpson grade I-III resection. IMRT 60 Gy in 30 fractions, usually within about 3 months of surgery. 12 patients allocated RT did not receive it.",
        "Jenkinson MD, Rosala-Hallas A, Sahm F, et al. Lancet 2026;408(10549):1473-1484. " + doi("10.1016/S0140-6736(26)01804-0") + ". Published online 25 September 2026. Median follow-up 64 months.",
        ("Outcomes:", [
            "Recurrence 14% (11/78) vs 30% (24/79).",
            "5-year disease-free survival 79.9% (95% CI 67.6-87.9) vs 64.3% (51.9-74.2); HR 0.51 (0.27-0.97), p=0.0396.",
            "Overall survival did not differ (13 deaths, none from treatment).",
            "Exploratory molecular analysis (132 tumours): benefit also in the benign methylation class, HR 0.49 (0.25-0.95).",
        ]),
        "Toxicity: any adverse event 71% vs 46%; serious adverse events 20% vs 10% of patients; late RT-related adverse events 26%. Quality of life and cognition broadly similar.",
        "Conclusion: adjuvant RT halves the risk of recurrence with little late toxicity; decisions should be individual (observation is reasonable, for example, in older patients or easily re-operable tumours) until NRG BN003 reports.",
    ], read=[("CancerNetwork", "https://www.cancernetwork.com/view/adjuvant-radiotherapy-reduced-recurrence-in-resected-atypical-meningioma"),
             ("Cure Today", "https://www.curetoday.com/view/radiation-after-surgery-cut-recurrence-risk-in-atypical-meningioma")],
       tags=["Read in journal reports; Lancet paper not opened"])
    bn003 = E("NRG BN003 (NRG Oncology, USA)", "adjuvant RT vs observation after gross total resection of newly diagnosed grade 2 meningioma", [
        "Randomized phase III, still recruiting; enrolment expected to finish in 2027. Dose and accrual target not confirmed."],
      read=[("NRG Oncology", "https://www.nrgoncology.org/BN003")], tags=["Ongoing"])
    rtog0539 = E("NRG/RTOG 0539 (USA)", "risk-adapted observation (low risk) or RT 54 Gy (intermediate) or 60 Gy (high risk)", [
        "Non-randomised phase II, 165 patients: low risk (grade 1 after any resection) observed; intermediate risk (recurrent grade 1, or new grade 2 after gross total resection) 54 Gy in 30 fractions; high risk (new grade 2 after subtotal resection, grade 3, recurrent grade 2-3) 60 Gy.",
        "Initial intermediate-risk report: Rogers L et al. J Neurosurg 2017;129(1):35-47 (" + doi("10.3171/2016.11.JNS161170") + "): 3-year PFS 93.8%.",
        "Long-term report: Kotecha R, ..., Rogers CL. J Clin Oncol 2026;44(23):2169-2175 (" + doi("10.1200/JCO-25-01441") + "). Median follow-up 11-12 years. 10-year PFS / overall survival: low risk 85.2% / 94.1%; intermediate 72.2% / 84.7%; high risk 42.5% / 51.1%. RT-related grade 3 or worse toxicity 9.6% (intermediate) and 15.1% (high risk).",
        "Conclusion: the results support observation for low-risk meningioma and set benchmarks for RT in intermediate- and high-risk disease.",
    ], read=[("2017 report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5889346"), ("2026 abstract (JCO)", "https://ascopubs.org/doi/10.1200/JCO-25-01441")], tags=["Not randomised"])
    eortc22042 = E("EORTC 22042-26042", "60 Gy after Simpson I-III resection of atypical meningioma", [
        "Non-randomised phase II, 56 eligible patients given 60 Gy. Weber DC, Ares C, Villa S, et al. Radiother Oncol 2018;128(2):260-265 (" + doi("10.1016/j.radonc.2018.06.018") + "). Median follow-up 5.1 years.",
        "3-year PFS 88.7%; 3-year overall survival 98.2%; late grade 3 or worse effects 14.3%.",
    ], read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/adjuvant-postoperative-high-dose-radiotherapy-for-atypical-and-ma/")], tags=["Not randomised"])
    guide = G("after:Treatment_Overview", "EANO 2021 meningioma guideline", [
        ("Observation", "Observation should be the first option for asymptomatic patients; annual MRI for 5 years.", "Evidence 3, grade C"),
        ("Radiosurgery", "Consider radiosurgery as an alternative to surgery for small tumours. Hypofractionated stereotactic RT (2-5 fractions of 4-10 Gy, 18-25 Gy in total) is commonly used.", "Evidence 3, grade C"),
        ("Grade 1", "Treat with radiosurgery or fractionated RT if surgery is not possible. Subtotal surgery followed by radiosurgery or fractionated RT should be considered.", "Evidence 2, grade B"),
        ("Grade 2 and recurrent", "Recurrent or atypical meningiomas should receive fractionated RT; RT is recommended after Simpson IV-V resection. Whether early RT after gross total resection reduces recurrence was unanswered in 2021 (ROAM has since reported).", "Evidence 2, grade B"),
        ("Grade 3", "Radical surgery and fractionated RT.", "Evidence 3, grade B"),
        ("Systemic therapy", "Only when no local option remains; there is no standard drug.", "Evidence 3, grade C"),
    ], "From: Goldbrunner R, Stavrinou P, Jenkinson MD, et al. EANO guideline on the diagnosis and management of meningiomas. Neuro Oncol 2021;23(11):1821-1834 ("
       + doi("10.1093/neuonc/noab150") + ", " + pm(34181733) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8563316", "PMC") + "). Summarised in NeoRO's words.")
    write("CNS/Meningioma", "Meningioma: ROAM/EORTC-1308 (adjuvant RT vs observation, phase III), NRG BN003, RTOG 0539 long-term, EORTC 22042; WHO 2021 grading; EANO 2021 guideline",
          D, [top, who, guide, S("after:Adjuvant_Radiation", "Adjuvant RT for grade 2 meningioma: trials", [roam, bn003, rtog0539, eortc22042])])


def ependymoma():
    acns0831 = E("COG ACNS0831 (Children's Oncology Group)", "conformal RT alone vs RT followed by maintenance chemotherapy, newly diagnosed intracranial ependymoma", [
        "Randomized phase III, ages 1-21. 325 children with gross or near-total resection randomised to RT alone (161) or RT then 4 cycles of vincristine, cyclophosphamide, etoposide and cisplatin (164). RT 59.4 Gy (54 Gy under 18 months after gross total resection), CTV margin 0.5 cm. Supratentorial grade 2 tumours after gross total resection were observed without RT.",
        "Smith AA, Onar-Thomas A, Lensing S, et al. Neuro Oncol 2026;28(5):1286-1297. " + doi("10.1093/neuonc/noaf285") + ", " + pm(41423745) + ". Median follow-up 5.2 years.",
        "5-year event-free survival 63.7% vs 69.2%, HR 0.866, one-sided p=0.299. 5-year overall survival 86.9% vs 88.3%, HR 0.757.",
        "Observed supratentorial grade 2 after gross total resection: 5-year event-free survival 66.9%, overall survival 100%. In posterior fossa tumours, 1q gain (event-free survival 34.1% vs 71.2%) and 6q loss (19.0% vs 63.9%) marked worse outcome.",
        "Conclusion: maintenance chemotherapy gave no benefit; longer follow-up is needed for late relapses.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13186469")])
    siop = HTML("after:Radiation", "<p><b>SIOP Ependymoma II</b> (Europe, children and young adults) randomises RT alone against RT with chemotherapy after complete resection, and tests an 8 Gy stereotactic boost to residual tumour; no randomised results had been published by December 2026 (protocol: Leblond P et al. Front Neurol 2022, "
                + doi("10.3389/fneur.2022.887544") + ").</p>")
    guide = G("after:Treatment_Overview", "EANO 2018 guideline for adult ependymal tumours", [
        ("Grade 2, intracranial", "After incomplete resection, conformal RT 54-59.4 Gy. After gross total resection in adults, RT is controversial.", "Class III, level C"),
        ("Grade 3", "Postoperative conformal RT up to 60 Gy, whatever the extent of resection.", "Class II, level B"),
        ("CSF spread", "Craniospinal RT 36 Gy, with a boost up to 45-54 Gy to focal lesions.", "Class IV, good practice point"),
        ("Spinal", "Grade 2 after gross total resection: watch and wait (class III, level C). After incomplete resection: local RT 45-54 Gy (class II, level B). Myxopapillary ependymoma after incomplete resection: 50 Gy or more (class II, level B).", ""),
        ("Relapse", "Offer re-operation and/or re-irradiation whenever possible.", "Class III, level C"),
    ], "From: Rudà R, Reifenberger G, Frappaz D, et al. EANO guidelines for the diagnosis and treatment of ependymal tumors. Neuro Oncol 2018;20(4):445-456 ("
       + doi("10.1093/neuonc/nox166") + ", " + pm(29194500) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5909649", "PMC") + "). No newer EANO version was found. Summarised in NeoRO's words.")
    write("CNS/Ependymoma", "Ependymoma: COG ACNS0831 (maintenance chemotherapy after RT, negative), SIOP Ependymoma II status; EANO 2018 adult guideline",
          D, [guide, S("after:Radiation", "Randomised trial", [acns0831]), siop])


def brainstem():
    top = HTML("top", "<p>Under the 2021 WHO classification, a diffuse glioma in the midline (including the pons) with an H3 K27 alteration is <b>diffuse midline glioma, H3 K27-altered, grade 4</b> (see the figure below). Randomised trials have tested shorter RT courses; dordaviprone (ONC201) gained FDA accelerated approval in 2025 for recurrent H3 K27M-mutant diffuse midline glioma.</p>")
    trials = [
        E("Zaghloul 2014 (Egypt)", "39 Gy in 13 fractions vs 54 Gy in 30 fractions, children with DIPG", [
            "Randomized non-inferiority trial, 71 children. Zaghloul MS, et al. Radiother Oncol 2014. " + pm(24560760) + ".",
            "Median overall survival 7.8 vs 9.5 months, HR 1.14 (0.70-1.89); PFS 6.6 vs 7.3 months. Non-inferiority was not shown. Side effects did not differ."],
          read=[("abstract (PubMed)", "https://www.pubmed.gov/24560760/")]),
        E("Zaghloul 2022 (Egypt)", "39 Gy in 13 fractions vs 45 Gy in 15 fractions vs 54 Gy in 30 fractions, children with DIPG", [
            "Randomized non-inferiority trial, 253 children. Zaghloul MS, Nasr A, Tolba M, et al. Int J Radiat Oncol Biol Phys 2022. " + doi("10.1016/j.ijrobp.2022.01.054") + ", " + pm(35150788) + ".",
            "Median overall survival 9.6 (39 Gy), 8.2 (45 Gy) and 8.7 months (54 Gy); 1.5-year overall survival 17.9%, 13.1% and 12.1%; HR vs 54 Gy 0.776 and 1.124. Toxicity similar.",
            "Conclusion: both shorter schedules were non-inferior; caution with 45 Gy in 15 fractions in children aged 2-5."],
          read=[("abstract (brainlife.org)", "https://www.brainlife.org/fulltext/2022/Zaghloul_MS220209_IntJRadiatOncolBiolPhys.pdf")]),
        E("Izzuddeen 2020 (India)", "39 Gy in 13 fractions with temozolomide vs 60 Gy in 30 fractions, DIPG", [
            "Randomized, 35 patients. Izzuddeen Y, Gupta S, Haresh KP, et al. J Neurooncol 2020. " + pm(31728883) + ".",
            "Median overall survival 11 vs 12 months, p=0.208; grade 3-4 haematological toxicity 28% with temozolomide. Conclusion: no survival gain, more toxicity."],
          read=[("abstract (QxMD)", "https://read.qxmd.com/read/31728883/hypofractionated-radiotherapy-with-temozolomide-in-diffuse-intrinsic-pontine-gliomas-a-randomized-controlled-trial")]),
        E("Meta-analysis (Park 2020)", "hypofractionated vs conventional RT for DIPG", [
            "4 studies (2 randomised), 194 patients; does not include Zaghloul 2022. Park J, Yea JW, Park JW. Medicine (Baltimore) 2020;99(42):e22721. " + doi("10.1097/MD.0000000000022721") + ".",
            "Overall survival HR 1.07 (0.77-1.47); PFS HR 1.04 (0.75-1.45)."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7571996")], tags=["Meta-analysis"]),
    ]
    drug = HTML("after:Radiation_Therapy_for_Diffuse_Brainstem_Glioma", "<p><b>Dordaviprone (ONC201).</b> FDA accelerated approval on 6 August 2025 for patients aged 1 year or more with H3 K27M-mutant diffuse midline glioma that progressed after earlier treatment, based on 50 patients pooled from 5 non-randomised trials: response rate 22% (95% CI 12-36), median response duration 10.3 months ("
                + a("https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-dordaviprone-diffuse-midline-glioma", "FDA") + "). The phase III <b>ACTION</b> trial (dordaviprone vs placebo after RT in newly diagnosed H3 K27M-mutant glioma, excluding DIPG) is still enrolling (Arrillaga-Romany I et al. Neuro Oncol 2024;26(Suppl 2):S173-S181, "
                + doi("10.1093/neuonc/noae031") + ").</p>")
    guide = G("after:Radiation_Therapy_for_Diffuse_Brainstem_Glioma", "SIOPE 2023 recommendations: DIPG and diffuse midline glioma in children", [
        ("Dose", "Standard 54 Gy in 1.8 Gy fractions. 39 Gy in 13 fractions without concurrent systemic therapy is an option to reduce treatment burden. Hyperfractionation has no role.", ""),
        ("Volumes", "GTV = contrast-enhancing tumour plus T2/FLAIR abnormality; CTV = GTV + 10 mm limited by anatomical barriers; PTV = CTV + 2-5 mm.", ""),
        ("Re-irradiation", "Benefits more than two thirds of patients; best candidates responded at first and are at least 3 months from the first course. 20 Gy or more may give slightly better symptom control.", ""),
        ("Diagnosis", "Typical DIPG can be diagnosed on MRI and clinical criteria; biopsy is advised for suspected non-pontine diffuse midline glioma and atypical brainstem lesions.", ""),
    ], "From: SIOPE High-Grade Glioma Working Group. Standard clinical practice recommendations for paediatric high-grade glioma, version 5.13, September 2023 ("
       + a("https://siope.eu/media/documents/escp-paediatrichigh-grade-glioma.pdf", "siope.eu") + "). Many recommendations are expert consensus. Summarised in NeoRO's words.")
    write("Brainstem_Glioma", "Brainstem glioma: WHO 2021 figure (diffuse midline glioma); Zaghloul 2014 and 2022, Izzuddeen hypofractionation trials, meta-analysis; dordaviprone approval and ACTION; SIOPE 2023 recommendations",
          D, [top, fig("after:Subtypes"), S("after:Radiation_Therapy_for_Diffuse_Brainstem_Glioma", "Hypofractionation: randomised trials and meta-analysis", trials), drug, guide])


def avm():
    aruba = E("ARUBA (39 centres, 9 countries)", "medical management alone vs medical management plus intervention (surgery, embolisation and/or stereotactic RT), unruptured brain AVM", [
        "Randomized, non-blinded; 226 patients (2007-2013). Stopped early because medical management was better. Of 94 treated in the first report, 31 had stereotactic RT alone and 15 embolisation plus RT.",
        "First report: Mohr JP, Parides MK, Stapf C, et al. Lancet 2014;383(9917):614-621. " + doi("10.1016/S0140-6736(13)62302-8") + ", " + pm(24268105) + ". Death or symptomatic stroke 10.1% vs 30.7%, HR 0.27 (0.14-0.54).",
        "Final follow-up: Mohr JP, Overbey JR, Hartmann A, et al. Lancet Neurol 2020. " + pm(32562682) + ". Mean follow-up 50.4 months. Death or symptomatic stroke 3.39 vs 12.32 per 100 patient-years, HR 0.31 (0.17-0.56). Adverse events 58.97 vs 78.73 per 100 patient-years.",
        "Conclusion: medical management alone remained better at preventing death or stroke; longer-term differences are uncertain. The trial did not report results for radiosurgery separately.",
    ], read=[("first report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4119885"),
             ("final follow-up abstract (QxMD)", "https://read.qxmd.com/read/32562682/medical-management-with-interventional-therapy-versus-medical-management-alone-for-unruptured-brain-arteriovenous-malformations-aruba-final-follow-up-of-a-multicentre-non-blinded-randomised-controlled-trial")])
    write("CNS/Arteriovenous_malformation", "Arteriovenous malformation: ARUBA results (2014) and final follow-up (2020)", D,
          [S("after:Management_overview", "Randomised trial: unruptured AVM", [aruba],
             intro="The ARUBA text on this page describes the trial's design; its results are below.")])


def acoustic():
    vrex = E("V-REX (Norway, single centre)", "upfront Gamma Knife radiosurgery vs wait-and-scan, small or medium newly diagnosed vestibular schwannoma", [
        "Randomized, investigator-blinded trial, 100 adults with a unilateral tumour under 2 cm. 12 Gy to the margin.",
        "Dhayalan D, Tveiten OV, Finnkirk M, et al. JAMA 2023;330(5):421-431. " + doi("10.1001/jama.2023.12222") + ", " + pm(37526718) + ". 4 years of yearly MRI and hearing tests.",
        "Tumour volume ratio at 4 years 0.87 vs 1.51, ratio 1.73 (1.23-2.44), p=0.002. 42% of the wait-and-scan group had radiosurgery after growth. Hearing did not differ (serviceable hearing 33% vs 40%; underpowered). 25 of 26 secondary outcomes did not differ.",
        "Toxicity: altered facial sensation 12% vs 0%; no hydrocephalus or brainstem necrosis.",
        "Conclusion: upfront radiosurgery shrank tumours more at 4 years without changing hearing or most clinical outcomes.",
        "A 2026 review (Brudvik E et al. Acta Neurochir 2026;168:231) calls V-REX the only randomised study in vestibular schwannoma management.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10394573")])
    guide = G("after:Treatment", "EANO 2020 vestibular schwannoma guideline", [
        ("Observation", "Appropriate for incidental, asymptomatic tumours; radiosurgery is an alternative.", "III/C (observation), II/B (radiosurgery)"),
        ("Radiosurgery vs surgery", "Radiosurgery is superior to microsurgery for tumours under 3 cm for facial nerve and hearing preservation (non-randomised prospective data). For Koos III-IV tumours under 3 cm, surgery and radiosurgery are recommended at a similar level.", "Class II; grade C"),
        ("Dose", "11-14 Gy to the margin; 11-12 Gy when hearing loss is a critical concern.", "III/C"),
        ("Larger tumours", "Fractionation is mandatory for larger tumours; tumours compressing the brainstem (Koos IV) are treated with surgery first, and incomplete resection can be followed by radiosurgery or observation.", "IV/GPP"),
        ("NF2", "Use radiation with caution in young NF2 patients; bevacizumab is an option.", "II/B (bevacizumab)"),
    ], "From: Goldbrunner R, Weller M, Regis J, et al. EANO guideline on the diagnosis and treatment of vestibular schwannoma. Neuro Oncol 2020;22(1):31-45 ("
       + doi("10.1093/neuonc/noz153") + ", " + pm(31504802) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6954440", "PMC") + "). Summarised in NeoRO's words.")
    write("CNS/Acoustic_neuroma", "Acoustic neuroma: V-REX randomised trial (radiosurgery vs wait-and-scan); EANO 2020 guideline",
          D, [guide, S("after:Observation", "Randomised trial: radiosurgery vs wait-and-scan", [vrex])])


def germinoma():
    body = S("after:Studies", "Recent prospective trials (no randomised trials exist)", [
        E("SIOP CNS GCT 96 (multinational)", "craniospinal RT alone vs chemotherapy plus focal RT, localised germinoma", [
            "Non-randomised prospective trial, 235 patients. Localised: craniospinal 24 Gy + 16 Gy boost (125) or 2 courses of carboplatin/etoposide alternating with etoposide/ifosfamide, then 40 Gy focal RT (65).",
            "Calaminus G, Kortmann R, Worch J, et al. Neuro Oncol 2013;15(6):788-796. " + doi("10.1093/neuonc/not019") + ", " + pm(23460321) + ".",
            "Localised: 5-year event-free survival 0.94 vs 0.88 (p=0.13), PFS 0.97 vs 0.88 (p=0.04), overall survival 0.95 vs 0.96. Six of 7 relapses after combined treatment involved the ventricles.",
            "Conclusion: reduced-dose craniospinal RT alone, or chemotherapy with reduced-field RT that includes the ventricles, are both effective."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3661100")], tags=["Not randomised"]),
        E("COG ACNS1123 germinoma stratum", "response-based whole-ventricular RT after carboplatin and etoposide", [
            "Non-randomised phase II, ages 3-21, 90 evaluable. Complete response: 18 Gy whole-ventricular RT + 12 Gy boost (74); partial response: 24 Gy + 12 Gy (16).",
            "Bartels U, Onar-Thomas A, Patel SK, et al. Neuro Oncol 2022;24(6):974-983. " + doi("10.1093/neuonc/noab270") + ", " + pm(34850169) + ".",
            "3-year PFS 94.5% and overall survival 100% with 18 Gy. The preset non-inferiority threshold (95%) was formally missed because non-assessable patients counted as failures.",
            "Conclusion: high response rates and good survival with reduced RT doses."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9159444")], tags=["Not randomised"]),
    ], intro="SIOP CNS GCT II (carboplatin, etoposide and ifosfamide, then response-adapted RT) has so far published chemotherapy toxicity data only.")
    write("CNS/Germinoma", "Germinoma: SIOP CNS GCT 96 final report and COG ACNS1123 reduced-dose RT", D, [body])


def craniopharyngioma():
    body = S("after:Proton_Therapy", "Recent prospective proton data (no completed randomised RT trial)", [
        E("RT2CR (St. Jude / University of Florida)", "limited surgery plus protons vs a historical photon cohort, children", [
            "Non-randomised phase II, 94 proton patients vs 101 historical photon patients. Merchant TE, et al. Lancet Oncol 2023.",
            "5-year PFS 93.6% (protons) vs 90.0% (photons); 5-year overall survival 100% vs 98.0%. Cognition at 5 years favoured protons by an estimated 4.58 IQ points. Severe complications similar (CNS necrosis 2% vs 2%, severe vasculopathy 4% vs 7%).",
            "Conclusion: protons did not improve survival but gave better cognitive outcomes."],
          read=[("ASCO Post", "https://ascopost.com/articles/2023/05-may/limited-surgery-plus-proton-therapy-in-pediatric-and-adolescent-patients-with-craniopharyngioma/")], tags=["Not randomised"]),
        E("KRANIOPHARYNGEOM 2007 (Germany)", "protons vs photons (non-randomised); immediate vs deferred RT after incomplete resection (randomised subgroup)", [
            "290 patients, 99 irradiated (64 protons, 35 photons). Friedrich C, Boekhoff S, Bischoff M, et al. Front Oncol 2023. " + doi("10.3389/fonc.2023.1180993") + ".",
            "5-year event-free survival 92% (protons) vs 91% (photons), p=0.42. The randomised comparison of immediate vs deferred RT showed no meaningful difference in quality of life; event-free survival by arm was not reported in the text read."],
          read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10641508/")]),
    ])
    write("Craniopharyngioma", "Craniopharyngioma: RT2CR proton trial and KRANIOPHARYNGEOM 2007", D, [body])


def pituitary():
    body = S("after:Stereotactic_Radiosurgery_(SRS)", "Meta-analyses and ISRS practice recommendations", [
        E("ISRS, non-functioning adenoma (Kotecha 2020)", "radiosurgery and hypofractionated stereotactic RT", [
            "Meta-analysis of 35 retrospective studies. Kotecha R, Sahgal A, Rubens M, et al. Neuro Oncol 2020;22(3):318-332. " + doi("10.1093/neuonc/noz225") + ", " + pm(31790121) + ".",
            "5-year local control about 94% after radiosurgery and 97% after hypofractionated RT; 10-year about 83% after radiosurgery. New hypopituitarism about 21% vs 3%. Visual decline 0-7%.",
            "Practice opinion: single-fraction 14-16 Gy; 21 Gy in 3, 20 Gy in 4 or 25 Gy in 5 fractions for adenomas over about 2-3 cm or near the optic apparatus; keep the anterior visual pathway to 10-12 Gy in a single fraction."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7058447")], tags=["Meta-analysis of retrospective studies"]),
        E("ISRS, secretory adenomas (2022)", "radiosurgery for acromegaly, Cushing's disease and prolactinoma", [
            "Systematic review of 45 studies. J Neurosurg 2022;136(3):801-812. " + pm(34479203) + ".",
            "Tumour control 97% (acromegaly), 92% (Cushing's), 93% (prolactinoma); endocrine remission 44%, 48% and 28%; new hypopituitarism 17%, 21% and 12%. Margin dose was not linked to remission or hypopituitarism."],
          read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/enfermeria/resource/pt/mdl-34479203")], tags=["Meta-analysis of retrospective studies"]),
    ])
    write("CNS/Pituitary_adenoma", "Pituitary adenoma: ISRS meta-analyses and practice recommendations (2020, 2022)", D, [body])


def trigeminal():
    body = S("after:Treatment_Overview", "Systematic review and ISRS consensus (2019)", [
        E("ISRS (Tuleasca 2019)", "stereotactic radiosurgery for trigeminal neuralgia", [
            "Systematic review of 65 studies, 6461 patients (nearly all retrospective). Tuleasca C, Regis J, Sahgal A, et al. J Neurosurg 2019;130(3):733-757. " + doi("10.3171/2017.9.JNS17545") + ", " + pm(29701555) + ".",
            "Initially pain-free without medication: mean 53.1% (Gamma Knife), 49.3% (linac), 56.3% (CyberKnife). Hypoaesthesia 21.7%, 27.6% and 29.1%; recurrence 24.6%, 32.2% and 25.8%. Maximum doses 50-97 Gy.",
            "As quoted by a later review (Boling W et al. Brain Sci 2019;9(6):134): level II evidence that an anterior (retrogasserian) target reduces facial numbness with similar pain relief to a root entry zone target.",
            "Conclusion: radiosurgery is safe and effective for drug-resistant trigeminal neuralgia, but the evidence is limited."],
          read=[("abstract (SUNY)", "https://researchconnect.suny.edu/en/publications/stereotactic-radiosurgery-for-trigeminal-neuralgia-a-systematic-r/"), ("Boling 2019 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6628154")], tags=["Systematic review"]),
    ])
    write("CNS/Trigeminal_neuralgia/Treatment", "Trigeminal neuralgia: ISRS systematic review and consensus (2019)", D, [body])


if __name__ == "__main__":
    meningioma()
    ependymoma()
    brainstem()
    avm()
    acoustic()
    germinoma()
    craniopharyngioma()
    pituitary()
    trigeminal()
