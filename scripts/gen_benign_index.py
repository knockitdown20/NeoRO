#!/usr/bin/env python3
"""NeoRO update files for the Benign diseases index and the Benign/Randomized page (December 2026).

These boxes hold links only: every trial figure sits on the linked page with its sources.
Run: python3 scripts/gen_benign_index.py
"""
from neoro_lib import HTML, write, wiki

D = "2026-12-22"

NEW = [
    ("Benign/Osteoarthritis", "Osteoarthritis", "low-dose RT for knee, hand and hip osteoarthritis: the sham-controlled trials (negative Dutch trials, positive Korean LoRD-KNeA 2026), ArthroRad 3.0 vs 0.3 Gy, meta-analyses and the DEGRO and American Radium Society criteria."),
    ("Benign/Periarticular_disorders", "Periarticular disorders", "painful shoulder, epicondylitis, Achilles tendinopathy and trochanteric bursitis, with the Erlangen dose trials and guideline grades."),
    ("Benign/Ledderhose", "Ledderhose disease", "plantar fibromatosis, including the LedRad sham-controlled phase III trial."),
    ("Benign/Benign_bone_lesions", "Benign bone lesions", "aneurysmal bone cyst, giant cell tumour of bone and Gorham-Stout disease."),
    ("Benign/Hemangioma", "Haemangioma", "vertebral haemangioma (guidelines, series and a radiosurgery meta-analysis) and choroidal haemangioma."),
    ("Pterygium", "Pterygium", "postoperative beta-irradiation, with the randomised trials and a network meta-analysis."),
    ("Orbital_pseudotumor", "Orbital pseudotumour", "idiopathic orbital inflammation and IgG4-related orbital disease."),
    ("Benign/Macular_degeneration", "Macular degeneration", "stereotactic RT and epimacular brachytherapy for neovascular AMD, including the 2026 STAR long-term report showing worse vision with RT."),
    ("Benign/Sialorrhoea", "Sialorrhoea", "salivary gland RT for drooling, with the guidelines and a sham-controlled trial."),
    ("Benign/Functional_radiosurgery", "Functional radiosurgery", "Gamma Knife thalamotomy for essential tremor and capsulotomy for obsessive-compulsive disorder."),
    ("Benign/COVID-19_pneumonia", "COVID-19 pneumonia", "low-dose lung RT, with the randomised trials and meta-analyses."),
    ("Benign/Neurodegenerative_disease", "Neurodegenerative disease", "low-dose whole-brain RT for Alzheimer's disease."),
]

UPDATED = [
    ("Benign/Guidelines", "Official guidelines", "DEGRO S2e 2022 with its full table of doses and grades, RCR 2023, American Radium Society criteria, the VA 2024 systematic review and the cancer-risk review."),
    ("Eye/Graves", "Graves' orbitopathy", "EUGOGO 2021, ATA/ETA 2022, CIRTED and the meta-analyses."),
    ("Heterotopic_ossification", "Heterotopic ossification", "RCR 2023, ARS 2026, acetabular and elbow trials, 2019-2025 meta-analyses and two corrections."),
    ("Heel_Spurs", "Heel spurs", "DEGRO, RCR and ARS statements and five randomised trials."),
    ("Benign/Ankylosing_spondylitis", "Ankylosing spondylitis", "cancer-risk cohorts."),
    ("Benign/Multiple_sclerosis", "Multiple sclerosis", "the sham-controlled total lymphoid irradiation trial."),
    ("Benign/Rheumatoid_arthritis", "Rheumatoid arthritis", "the randomised total lymphoid irradiation dose trial."),
    ("Benign/PVNS", "PVNS / tenosynovial giant cell tumour", "2023 and 2026 consensus statements and the patient-level meta-analysis."),
    ("Benign/Amyloidosis", "Amyloidosis", "2022 review of RT for localised amyloidosis."),
    ("Benign/Dupuytrens", "Dupuytren's contracture", "NICE, RCR 2023, the DEPART trial and four systematic reviews."),
    ("Benign/Peyronie%27s_Disease", "Peyronie's disease", "AUA and American Radium Society statements against RT."),
    ("Benign/Desmoid", "Desmoid tumours", "2020 global consensus, ESMO 2021, GEIS 2025, EORTC 62991 and meta-analyses."),
    ("Benign/Keloid", "Keloid", "ARS 2026, JSW 2018, RCR 2023 and six meta-analyses or reviews."),
    ("Sarcoma/Angiomyxoma", "Angiomyxoma", "MITO 2024 review."),
    ("Benign/Vascular_Brachytherapy", "Vascular brachytherapy", "placebo-controlled restenosis trials, drug-eluting stent comparisons, meta-analyses and the current cardiology position."),
    ("Supportive_care/Gynecomastia", "Gynaecomastia", "NICE NG131, DEGRO 2020 and the meta-analyses."),
    ("Arrythmia", "Arrhythmia", "EHRA/HRS 2024/25 consensus on cardiac radioablation, the first randomised trial and meta-analyses."),
]

CNS = ("The benign CNS pages (trigeminal neuralgia, sphenopalatine neuralgia, cluster headache, acoustic neuroma, "
       "arteriovenous and cavernous malformations, paraganglioma and epilepsy) were updated on 20-21 December 2026 "
       "as part of the CNS chapter.")


def index():
    li_new = "".join(f"<li>{wiki(p, t)}: {d}</li>" for p, t, d in NEW)
    li_upd = "".join(f"<li>{wiki(p, t)}: {d}</li>" for p, t, d in UPDATED)
    body = f"""<h3>What NeoRO added to this section (December 2026)</h3>
<p>Each subsection was checked against current guidelines (DEGRO S2e 2022, RCR 2023, American Radium Society criteria and disease-specific society guidance) and all randomised trials and meta-analyses found. Figures taken only from an abstract, a summary or a news report are tagged on each page.</p>
<p><b>New NeoRO pages</b> (not part of the wikibook):</p>
<ul>{li_new}</ul>
<p><b>Existing pages updated:</b></p>
<ul>{li_upd}</ul>
<p>{CNS}</p>"""
    write("Benign", "Benign index: list of 12 new NeoRO pages (osteoarthritis, periarticular disorders, Ledderhose, benign bone lesions, haemangioma, pterygium, orbital pseudotumour, macular degeneration, sialorrhoea, functional radiosurgery, COVID-19 pneumonia, neurodegenerative disease) and of the 17 updated benign pages",
          D, [HTML("top", body)])


def randomized():
    top = HTML("top", f"""<h3>Randomised evidence added by NeoRO (December 2026)</h3>
<p>The trials and meta-analyses below are given in full, with sources, on each disease page. Randomised trials added in December 2026:</p>
<ul>
<li>{wiki("Benign/Osteoarthritis", "Osteoarthritis")}: five sham-controlled trials and the ArthroRad dose trial.</li>
<li>{wiki("Benign/Periarticular_disorders", "Periarticular disorders")}: Erlangen dose trials for shoulder, elbow and Achilles tendon.</li>
<li>{wiki("Heel_Spurs/Randomized", "Heel spurs, randomised trials")}: Erlangen 0.5 vs 1.0 Gy, Niewald 6 vs 0.6 Gy and 6 x 1 vs 12 x 0.5 Gy, RT vs steroid injection.</li>
<li>{wiki("Benign/Ledderhose", "Ledderhose disease")}: LedRad sham-controlled phase III trial.</li>
<li>{wiki("Benign/Dupuytrens", "Dupuytren's contracture")}: DEPART trial (toxicity and quality of life so far).</li>
<li>{wiki("Benign/Keloid", "Keloid")} and {wiki("Heterotopic_ossification", "Heterotopic ossification")}: newer trials and meta-analyses.</li>
<li>{wiki("Eye/Graves", "Graves' orbitopathy")}: CIRTED and the network meta-analyses.</li>
<li>{wiki("Pterygium", "Pterygium")}, {wiki("Benign/Macular_degeneration", "Macular degeneration")} and {wiki("Benign/Sialorrhoea", "Sialorrhoea")}.</li>
<li>{wiki("Benign/Vascular_Brachytherapy/Randomized", "Vascular brachytherapy, randomised trials")}.</li>
<li>{wiki("Benign/Rheumatoid_arthritis", "Rheumatoid arthritis")} and {wiki("Benign/Multiple_sclerosis", "Multiple sclerosis")}: total lymphoid irradiation trials.</li>
<li>{wiki("Arrythmia", "Arrhythmia")}, {wiki("Benign/Functional_radiosurgery", "Functional radiosurgery")}, {wiki("Benign/COVID-19_pneumonia", "COVID-19 pneumonia")} and {wiki("Benign/Neurodegenerative_disease", "Neurodegenerative disease")}.</li>
</ul>""")
    secs = [top]
    for anchor, page, label in [
        ("Graves'_Disease", "Eye/Graves", "Graves' orbitopathy"),
        ("Heterotopic_Ossification", "Heterotopic_ossification", "Heterotopic ossification"),
        ("Heel_Spurs", "Heel_Spurs/Randomized", "Heel spurs, randomised trials"),
        ("Rheumatoid_Arthritis", "Benign/Rheumatoid_arthritis", "Rheumatoid arthritis"),
        ("Vascular_Brachytherapy", "Benign/Vascular_Brachytherapy/Randomized", "Vascular brachytherapy, randomised trials"),
    ]:
        secs.append(HTML("after:" + anchor, f"<p>NeoRO (December 2026): newer randomised trials, meta-analyses and guidelines for this topic are on the {wiki(page, label)} page.</p>"))
    write("Benign/Randomized", "Benign randomised evidence: list of randomised trials and meta-analyses added in December 2026, with links from each topic to its updated page",
          D, secs)


if __name__ == "__main__":
    index()
    randomized()
