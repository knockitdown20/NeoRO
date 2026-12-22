#!/usr/bin/env python3
"""NeoRO update files for the proliferative benign diseases (December 2026):
Dupuytren's disease, Peyronie's disease, desmoid tumours, keloids, heterotopic ossification,
gynaecomastia prophylaxis, PVNS/TGCT, localised amyloidosis and aggressive angiomyxoma,
plus two new NeoRO pages: Benign/Ledderhose and Benign/Benign_bone_lesions.

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes file research_B2_proliferative.md).
Run: cd scripts && python3 gen_benign_proliferative.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-22"

# ---------------------------------------------------------------- shared sources
RCR_URL = "https://www.rcr.ac.uk/media/1trgbgsb/rcr-publications_recommendations-for-using-radiotherapy-for-benign-disease-in-the-uk_march-2023.pdf"
RCR_SRC = ("From: Royal College of Radiologists. Recommendations for using radiotherapy for benign disease in the UK, 2nd edition. "
           "London: RCR; March 2023 (review and rewrite: Taylor R, Roques T, Sidek N, Prestwich R). Grades adapted from SIGN (A-D). "
           "Read at: " + a(RCR_URL, "RCR PDF") + ". Summarised in NeoRO's words.")

VA_EXEC = "https://hsrd.research.va.gov/publications/esp/Radiation-Benign-Conditions-exec.pdf"
VA_CITE = ("Jutkowitz E, Rieke K, Caputo E, et al. Radiation Therapy for Benign Conditions: A Systematic Review. "
           "Washington DC: VA Evidence Synthesis Program; March 2024. ESP Project #22-116. PROSPERO CRD42023447241.")
VA_METHOD = ("Systematic review of RT below 60 Gy for benign conditions: Medline, Embase and ClinicalTrials.gov to 1 April 2023 (plus one study from May 2023); "
             "48 studies; randomised trials prioritised; meta-analysis where 3 or more similar studies; GRADE where 3 or more comparative studies.")
VA_OVERALL = ("Overall: the authors found \"no indication that RT should not be used\" after conventional therapy fails; "
              "no study adequately assessed radiation-induced malignancy.")


def vaesp(findings):
    """The VA ESP 2024 review, with the findings for the condition of the page."""
    return E("VA Evidence Synthesis Program (Jutkowitz 2024)", "RT for benign conditions: systematic review", [
        VA_METHOD, VA_CITE, ("Findings for this condition:", findings), VA_OVERALL,
    ], read=[("executive summary (VA)", VA_EXEC)],
       tags=["Systematic review", "Executive summary only"])


# ---------------------------------------------------------------- links
DUP = wiki("Benign/Dupuytrens", "Dupuytren's contracture")
LED = wiki("Benign/Ledderhose", "Ledderhose disease")
BGUIDE = wiki("Benign/Guidelines", "Benign diseases: guidelines")
BRAND = wiki("Benign/Randomized", "Benign diseases: randomised evidence")
KELOID = wiki("Benign/Keloid", "Keloid")
GCTB = wiki("Giant_cell_tumor_of_bone", "Giant cell tumour of bone")
SARCOMA = wiki("Sarcoma", "Sarcoma")


# ================================================================ Dupuytren
SEEG_ABS = "https://www.themednet.org/publications/radiotherapy-optimization-in-early-stage-dupuytrens-contracture-first-results-of-a-randomized-clinical-study"
NICE_IPG4 = "https://www.nice.org.uk/guidance/IPG573/chapter/4-efficacy"


def dupuytren():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> NICE (IPG573) finds the evidence on efficacy "inadequate in quantity and quality" and allows RT only with special arrangements for governance, consent and audit or research. The RCR (2023) supports RT for early, progressing disease (stage N or N/I) with 30 Gy in 2 courses of 5 x 3 Gy, or 21 Gy in 7 fractions (Grade B).</li>
<li><b>Randomised evidence:</b> one dose-comparison trial (Essen, below: 30 Gy vs 21 Gy, equal at 1 year). DEPART, an international randomised trial of RT vs observation, has reported 3-year toxicity and quality of life (abstract): mostly grade 1 toxicity and better QuickDASH and pain scores after RT; its primary endpoint, disease progression, is not yet published.</li>
<li><b>Systematic reviews:</b> four reviews (2016-2026) find mostly retrospective data with high risk of bias; Ball 2016 and Kadhum 2017 call for randomised trials.</li>
<li>Ledderhose disease (plantar fibromatosis) now has a randomised sham-controlled trial (LedRad): see the NeoRO page """ + LED + """.</li>
</ul>""")

    nice = G("top", "NICE IPG573 (2016): radiation therapy for early Dupuytren's disease", [
        ("Efficacy and safety (1.1)", "No major safety concerns, but \"current evidence on its efficacy is inadequate in quantity and quality\"; use only with \"special arrangements for clinical governance, consent and audit or research\".", ""),
        ("Patients and governance (1.2)", "Inform clinical governance leads; tell patients about the uncertain efficacy, the unpredictable natural history of the disease and the theoretical long-term risk of malignancy; audit outcomes.", ""),
        ("Research (1.3)", "NICE encourages research, including randomised trials comparing long-term outcomes with and without RT.", ""),
    ], "From: NICE interventional procedures guidance IPG573, Radiation therapy for early Dupuytren's disease (2016). The same recommendation wording is shown under NICE HTG427 (that page did not show its date or say that it replaces IPG573). Read at: "
       + a("https://nice.org.uk/guidance/IPG573/chapter/1-recommendations", "IPG573") + "; " + a("https://www.nice.org.uk/guidance/HTG427/chapter/1-recommendations", "HTG427")
       + ". Summarised in NeoRO's words; NICE gives no grades.")

    rcr = G("top", "RCR 2023 (UK): Dupuytren's disease", [
        ("Selection", "Early disease only: stage N or N/I (contracture of 10 degrees or less) with progression in the last 6-12 months. Advanced disease is not irradiated.", "Grades B, C, C"),
        ("Dose", "30 Gy in 10 fractions, given as 2 courses of 15 Gy in 5 fractions with a 6-12 week gap; alternative 21 Gy in 7 fractions on alternate days over 2 weeks.", "Grade B"),
        ("Technique", "120-150 kV photons, or electrons of 6 MeV or less with bolus.", "Grade D"),
    ], RCR_SRC)

    corr = HTML("after:Overview", """<h4>Correction note</h4>
<p>The Overview says "Randomized evidence suggests 3 Gy x 7 fractions sufficient". The randomised trial it refers to (Seegenschmiedt 2001, Essen; under Evidence) found the two schedules equally effective at 12 months, and the authors wrote that follow-up of more than 5 years was needed before an optimised schedule could be recommended.</p>
<p class="src">Read at: """ + a(SEEG_ABS, "abstract (theMednet)") + "; " + a(NICE_IPG4, "NICE IPG573, section 4") + "</p>")

    verify = HTML("after:Evidence", """<h4>Essen trial: figures checked (December 2026)</h4>
<p>The abstract of Seegenschmiedt 2001 (""" + pm(11172962) + """) gives 129 patients (67 men, 62 women) and 198 hands (stage N 73, N/I 61, I 59, II 5 hands). Group A, 30 Gy (2 x 5 x 3 Gy, 8-week gap), 63 patients/95 hands; group B, 21 Gy (7 x 3 Gy), 66 patients/103 hands; orthovoltage 120 kV. At 12 months: regression 56% vs 53%, stable 37% vs 38%, progression 7% vs 9% (not significant). Failure 16/198 (8%), surgery 4 (2%). Acute CTC grade 1 38%, grade 2 6% (slightly more in group B); chronic LENT grade 1 5%. These match the entry below. NICE (IPG573, section 4) adds subjective regression in 65% (41/63) vs 53% (35/66).</p>
<p class="src">Read at: """ + a(SEEG_ABS, "abstract (theMednet)") + "; " + a(NICE_IPG4, "NICE IPG573, section 4") + "</p>")

    depart = E("DEPART (international, Australian-led; ACTRN12618000951257), prevention group, 3-year secondary analysis",
               "observation vs low-dose RT, 30 Gy in 10 fractions, for progressing Dupuytren's disease", [
        "Randomised 1:1 by hand. Eligibility: clinical Dupuytren's disease with patient-reported progression in the previous 6 months. 404 hands (202 observation, 202 RT), 2018-2024. Median follow-up 36 months (IQR 24-48).",
        "Martin JM, Burgess T, McClelland B, Christie D, Werker PMN, Rozen W, Steenbakkers RJHM, de Haan A, et al. Toxicities and quality of life following observation or radiation therapy for Dupuytren's disease: three year secondary analysis data from the Prevention Group of the International DEPART randomized trial. Int J Radiat Oncol Biol Phys 2025 (epub 28 September). "
        + pm(41027544) + ".",
        "Primary endpoint (disease progression) not yet reported; follow-up continues.",
        ("Quality of life at 36 months, observation vs RT:", [
            "QuickDASH 17.8 vs 10.9 (p=0.013).",
            "URAM 4.8 vs 3.1 (p=0.056).",
            "Pain 2.1 vs 1.0 (p=0.001).",
        ]),
        "Toxicity: any toxicity in 4 (observation) vs 158 (RT) patients; dermatitis, reduced sweating and localised oedema were commonest. 96.6% grade 1, 14 grade 2, no grade 3; only reduced sweating persisted to 24 months.",
        "Conclusion: low-dose RT was well tolerated and may improve quality of life; disease control is still under study.",
    ], read=[("abstract (theMednet)", "https://www.themednet.org/publications/toxicities-and-quality-of-life-following-observation-or-radiation-therapy-for-dupuytrens-disease-three-year-secondary-analysis-data-from-the-prevention-group-of-the-international-depart-randomized-trial")],
       tags=["Randomised trial", "Abstract only", "Primary endpoint not yet published"])

    ball = E("Ball 2016", "non-surgical treatments for early Dupuytren's disease: systematic review", [
        "26 studies (11 drug, 5 physical therapy, 10 RT). No randomised trial was included (the Essen trial is in the reference list only); all studies were Oxford CEBM level 4-5 with high risk of bias.",
        "Ball C, Izadi D, Verjee LS, Chan J, Nanchahal J. Systematic review of non-surgical treatments for early Dupuytren's disease. BMC Musculoskelet Disord 2016;17:345. "
        + doi("10.1186/s12891-016-1200-y") + ", " + pm(27526686) + ".",
        "RT examples: Keilholz 1996, nodules softened in 102/129 hands; Adamietz 2001, 156 hands followed 7-18 years: 18 regressed, 79 unchanged, 59 progressed; Weinzierl 1993, 34 hands at 7 years: 3 regressed, 14 unchanged, 17 progressed.",
        "Conclusion: only intralesional steroid and RT appeared beneficial, but the evidence is weak; adequately powered double-blind randomised trials are needed.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4986253")], tags=["Systematic review of non-randomised studies"])

    kadhum = E("Kadhum 2017", "RT in Dupuytren's disease: systematic review", [
        "6 articles (5 retrospective cohorts, 1 randomised trial), 770 hands, mostly Tubiana stage 0-1, mean dose about 30 Gy.",
        "Kadhum M, Smock E, Khan A, Fleming A. Radiotherapy in Dupuytren's disease: a systematic review of the evidence. J Hand Surg Eur Vol 2017;42(7):689-692. "
        + doi("10.1177/1753193417695996") + ", " + pm(28490266) + " (PMID from a PubMed search hit; the PubMed page itself did not load).",
        "Regression 0-56%, stability 14-98%, progression 2-86%. Salvage surgery succeeded in all progressions; no wound-healing problems or RT-associated malignancy were reported.",
        "Conclusion: RT is \"an unproven treatment for early Dupuytren's disease\"; randomised trials are needed.",
    ], read=[("abstract (ICR repository)", "https://repository.icr.ac.uk/handle/internal/1646?show=full")], tags=["Systematic review", "Abstract only"])

    dorsey = E("Dorsey 2026", "RT for Dupuytren disease: systematic review of outcomes and adverse effects", [
        "20 studies (2 prospective from the same German group, 17 retrospective, 1 survey); cohorts of 4-863; no pooled count. Commonest schedule 30 Gy split (2 x 5 x 3 Gy, 6-12 weeks apart); 21 Gy in 7 fractions also used; range 9-42 Gy.",
        "Dorsey H, Chang L. Radiation therapy for Dupuytren disease: a systematic review of clinical outcomes and adverse effects. Appl Radiat Oncol 2026;15(1). "
        + doi("10.37549/ARO-D-25-0053") + " (published 12 March 2026).",
        "Regression was the commonest outcome in 13/20 studies; regression 45-100% (mean 74.5%). Surgery after RT 2-20%; chronic effects mean 22.8% (13-30%).",
        "Seegenschmiedt 2012 prospective controlled study (non-randomised untreated controls), long-term results as reported in this review: progression 52% in untreated controls vs 22% after 21 Gy vs 16% after 30 Gy; doses not significantly different; untreated vs RT P&lt;.001. (Secondary report; the original book chapter was not read.)",
        "Conclusion: RT is well tolerated and appears to prevent contracture, especially for nodules or contracture under 10 degrees; about 85% of the evidence is retrospective.",
    ], read=[("full article (ARO)", "https://www.appliedradiationoncology.com/articles/radiation-therapy-for-dupuytren-disease-a-systematic-review-of-clinical-outcomes-and-adverse-effects")],
       tags=["Systematic review of non-randomised studies", "Seegenschmiedt 2012 figures: secondary source only"])

    va = vaesp(["Dupuytren's disease: 5 single-group studies; most hands improved or stable; not graded; high risk of bias.",
                "Ledderhose disease: 1 randomised trial (LedRad) and 3 single-group studies; pain and walking improved compared with sham."])

    betz = E("Erlangen (Betz 2010)", "long-term results of RT for early-stage Dupuytren's contracture", [
        "Retrospective: 135 patients, 208 hands, 1982-2006; orthovoltage 120 kV; 30 Gy as 2 x 5 x 3 Gy with a 6-8 week interval. Median follow-up 13 years (2-25).",
        "Betz N, Ott OJ, Adamietz B, et al. Radiotherapy in early-stage Dupuytren's contracture: long-term results after 13 years. Strahlenther Onkol 2010;186:82-90. "
        + doi("10.1007/s00066-010-2063-z") + ", " + pm(20127225) + " (PMID from a search).",
        "Stable 59%, improved 10%, progressed 31%. Stage N: 87% stable or regressed; stage N/I 70%; progression in 62% of stage I and 86% of stage II. Symptom relief 66%. Minor late toxicity 32%; no second malignancy; RT did not increase complications of salvage surgery.",
    ], read=[("abstract (Springer)", "https://link.springer.com/article/10.1007%2Fs00066-010-2063-z")], tags=["Retrospective (not level 1)", "Abstract only"])

    # Boxes after the same heading show in reverse order of this list.
    write("Benign/Dupuytrens",
          "Dupuytren's: NICE IPG573 and RCR 2023 guidelines; DEPART randomised trial (3-year toxicity and QoL, abstract); systematic reviews Ball 2016, Kadhum 2017, Dorsey 2026, VA ESP 2024; Betz 2010 long-term series; Essen trial figures checked; correction note on the overview line",
          D, [top, nice, rcr, corr, verify,
              S("after:Evidence", "Long-term non-randomised context", [betz]),
              S("after:Evidence", "Systematic reviews", [ball, kadhum, dorsey, va]),
              S("after:Evidence", "Randomised trial: RT vs observation (DEPART)", [depart],
                intro="The Essen dose-comparison trial is listed below in the original text.")])


# ================================================================ Ledderhose (new page)
def ledderhose():
    intro = ("<p>This page was written by NeoRO in December 2026; the wikibook has no page for Ledderhose disease (plantar fibromatosis), "
             "a fibroproliferative disorder of the plantar fascia related to " + DUP + ". It gives the guideline, the randomised trial and a systematic review. "
             "General guidelines for benign disease are on " + BGUIDE + "; other randomised trials are on " + BRAND + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Randomised evidence:</b> the Dutch LedRad phase III trial (84 patients, 130 feet) compared 30 Gy in 2 courses of 5 x 3 Gy with sham RT. Pain at 12 months was lower after RT (mean NRS 2.5 vs 3.6, p=0.03), and the difference held at 18 months; quality of life was better; toxicity was mostly grade I.</li>
<li><b>Guideline:</b> the RCR (2023) states that RT is effective, with good local control and symptom benefit, and recommends 30 Gy in 10 fractions as 2 x 15 Gy in 5 fractions, 12 weeks apart (Grade B).</li>
<li>LedRad had no wait-and-see arm, used electrons only and excluded previously operated feet.</li>
</ul>""")
    rcr = G("top", "RCR 2023 (UK): Ledderhose disease", [
        ("Effect", "RT is effective, with good local control and symptom benefit.", "Grade B"),
        ("Dose", "30 Gy in 10 fractions, given as 2 courses of 15 Gy in 5 fractions with 12 weeks between them.", "Grade B"),
    ], RCR_SRC)
    ledrad = E("LedRad (4 Dutch centres; NCT03507010)", "RT vs sham RT for symptomatic Ledderhose disease", [
        "Prospective, multicentre, randomised, double-blind phase III. 84 patients (130 feet), 42 per arm. RT 30 Gy as 2 courses of 5 x 3 Gy, 10 weeks apart, with 8-10 MeV electrons, vs sham (recorded linac sound). Previously operated patients excluded.",
        "de Haan A, van Nes JGH, Kolff MW, van der Toorn P-P, Westenberg AH, van der Vegt AE, Groen H, Overbosch J, van der Laan HP, Werker PMN, Langendijk JA, Steenbakkers RJHM. Radiotherapy for Ledderhose disease: results of the LedRad-study, a prospective multicentre randomised double-blind phase 3 trial. Radiother Oncol 2023;185:109718. "
        + doi("10.1016/j.radonc.2023.109718") + ", " + pm(37211283) + " (PMID from a search result).",
        ("Outcomes (RT vs sham):", [
            "Primary endpoint, pain (NRS) at 12 months: mean 2.5 vs 3.6, p=0.03. Pain response 74% vs 56%; overall response p=0.002.",
            "6 months: 3.2 vs 3.4 (p=0.55). 18 months: 2.1 vs 3.4 (p=0.008); response 77% vs 54%.",
            "Walking: no difference shod or in comfortable barefoot walking; barefoot speed-walking speed and step rate higher after RT (p=0.02).",
            "Quality of life: EQ-5D 0.85 vs 0.77 at 12 months and 0.84 vs 0.76 at 18 months (multilevel analysis p&lt;0.001); EQ VAS p=0.04.",
        ]),
        "Toxicity: 98 adverse events, 95% grade I, 5% grade II; at 18 months erythema was ongoing in 6 and dryness in 7 patients. 4 serious adverse events (3 sham, 1 RT), all unrelated.",
        "Conclusion: RT is effective for symptomatic Ledderhose disease. Limitations named by the authors: no wait-and-see arm, electrons only, previously operated patients excluded.",
    ], read=[("full text, author manuscript (Amsterdam UMC)", "https://pure.amsterdamumc.nl/ws/files/172035967/Radiotherapy-for-ledderhose-disease.pdf")],
       tags=["Randomised phase III, double-blind, sham-controlled"])
    va = vaesp(["Ledderhose disease: 1 randomised trial (LedRad) and 3 single-group studies; pain and walking improved compared with sham."])
    parts = [intro, top,
             '<h2 id="Guidelines">Guidelines</h2>', rcr,
             '<h2 id="Randomized">Randomised trial</h2>', S("top", "", [ledrad]),
             '<h2 id="Reviews">Systematic review</h2>', S("top", "", [va],
                                                           intro="The VA review also covers " + DUP + ", Peyronie's disease, keloids and heterotopic ossification.")]
    write_page("Benign/Ledderhose", "Radiation Oncology/Benign/Ledderhose",
               "New NeoRO page: Ledderhose disease. LedRad phase III double-blind sham-controlled trial (Radiother Oncol 2023); RCR 2023 recommendation (Grade B); VA ESP 2024 systematic review",
               D, parts)


# ================================================================ Peyronie
def peyronie():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines advise against RT:</b> the AUA guideline states that clinicians should not use RT (Statement 16). The American Radium Society Appropriate Use Criteria (2026) rate RT "usually not appropriate" in all five clinical scenarios and say it generally should not be used outside a clinical trial. The EAU 2026 penile curvature chapter does not mention RT, and the RCR removed its Peyronie chapter from the 2023 edition because RT is now rarely or no longer used in the UK.</li>
<li><b>No randomised trial of RT exists:</b> a Cochrane review of non-surgical treatments (14 trials, 1,810 men) found none, and the VA review (2024) found only 5 single-group studies with high risk of bias.</li>
<li>The Saarland series below is retrospective.</li>
</ul>""")
    aua = G("top", "AUA guideline: Peyronie's disease", [
        ("Statement 16", "\"Clinicians should not use radiotherapy (RT) to treat Peyronie's disease.\"", "Moderate Recommendation; Evidence Strength Grade C"),
    ], "From: American Urological Association. Peyronie's Disease guideline (Nehra A, et al., 2015; Guideline Central lists amendments of 14 March 2022 and 1 April 2024). Read at: "
       + a("https://www.auanet.org/guidelines/guidelines/peyronies-disease-guideline", "AUA") + "; " + a("https://guidelinecentral.com/guideline/346576", "Guideline Central") + ".")
    ars = G("top", "American Radium Society Appropriate Use Criteria (2026): RT for Peyronie disease", [
        ("Method", "Systematic review (PRISMA 2020; PubMed, Embase, Scopus 1970 to 24 June 2026): 90 articles, 19 selected (18 therapeutic, mostly retrospective); RAND-UCLA modified Delphi rating.", ""),
        ("Variant 1: early, active, painful, treatment-naive", "Usually not appropriate (3).", "Limited strength of evidence; strong strength of recommendation"),
        ("Variant 2: active disease after failed conservative treatment", "Usually not appropriate (3).", "Limited SOE; strong SOR"),
        ("Variant 3: active disease with severe progressive deformity", "Usually not appropriate (2).", "Limited SOE; strong SOR"),
        ("Variant 4: stable chronic disease after intralesional therapy", "Usually not appropriate (2).", "Limited SOE; strong SOR"),
        ("Variant 5: chronic disease with erectile dysfunction", "Usually not appropriate (1).", "Limited SOE; strong SOR"),
        ("Summary", "\"RT for treatment of PD generally should not be considered outside of a clinical trial.\" RT may have a role for pain not responding to NSAIDs and shock-wave therapy when collagenase is not possible; it is not useful for erectile dysfunction, deformity or chronic-phase disease.", ""),
        ("Background figures", "Historic schedules 9-20 Gy at 2-3 Gy per fraction; in a 2008 European survey the commonest was 20 Gy in 10 fractions. Retrospective literature: pain response 50-90%, curvature improvement 20-75%, plaque improvement 20-50%, curvature worsening 7.5-20%.", ""),
    ], "From: Ling DC, Helo S, Russo S, Doumanian L, Harrow AM, Jean-Baptiste S, Kirschner AN, Koneru B, Kluwe C, Newman N, Pearlstein K, Sharifzadeh Y, Tendulkar R, Dove A. Radiotherapy for the treatment of Peyronie disease (induratio penis plastica): an American Radium Society Appropriate Use Criteria. Am J Clin Oncol 2026 (epub 15 September 2026; volume, pages and DOI not shown). Read at: "
       + a("https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/appropriate_use_criteria/nmd/Peyronie_Website_Document.pdf", "full ARS document") + "; "
       + a("https://www.urotoday.com/recent-abstracts/men-s-health/peyronie-s-disease/171904-radiotherapy-for-the-treatment-of-peyronie-disease-induratio-penis-plastica-an-american-radium-society-ars-appropriate-use-criteria-auc.html", "citation (UroToday)")
       + ". Summarised in NeoRO's words.")
    eau = G("top", "EAU 2026 and RCR 2023: radiotherapy not addressed", [
        ("EAU Sexual and Reproductive Health (2026, a limited update of 2025)", "The \"Penile curvature\" chapter contains no text on radiotherapy; its recommendations cover platelet-rich plasma, collagenase, shock-wave therapy, traction and surgery. RT is neither recommended nor discussed (NeoRO notes the absence; there is no explicit statement).", ""),
        ("RCR 2023 (UK)", "The Peyronie chapter was removed from the 2nd edition because RT is rarely or no longer used for it in the UK.", ""),
    ], "Read at: " + a("https://uroweb.org/guidelines/Sexual-and-Reproductive-Health/chapter/penile-curvature", "EAU penile curvature chapter") + "; "
       + a("https://uroweb.org/guidelines/sexual-and-reproductive-health", "EAU guideline page") + "; " + a(RCR_URL, "RCR PDF") + ".")
    cochrane = E("Cochrane review CD012206.pub2", "non-surgical treatments for Peyronie's disease", [
        "Systematic review of randomised trials, search to 23 September 2022: 14 trials, 1,810 men. No randomised trial of RT was included or identified.",
        doi("10.1002/14651858.CD012206.pub2") + " (the page read did not show the authors or year).",
    ], read=[("Cochrane Library", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD012206.pub2")], tags=["Systematic review"])
    va = vaesp(["Peyronie's disease: 5 single-group studies; symptoms and pain improved or stable; erythema 39%; high risk of bias."])
    write("Benign/Peyronie's_Disease",
          "Peyronie's: AUA Statement 16 (should not use RT), ARS 2026 Appropriate Use Criteria (all variants usually not appropriate); EAU 2026 silent, RCR 2023 chapter removed; Cochrane review and VA ESP 2024 (no randomised trial of RT)",
          D, [top, aua, ars, eau,
              S("after:Peyronie's_disease", "Systematic reviews", [cochrane, va],
                intro="No randomised trial of RT for Peyronie's disease was found in December 2026.")])


# ================================================================ Desmoid
def desmoid():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Active surveillance first:</b> the 2020 global consensus (Desmoid Tumor Working Group) recommends surveillance as first line, with active treatment only for persistent progression. Its evidence for adjuvant RT after surgery is rated low, and RT alone ("moderate dose definitive radiotherapy") is an alternative to surgery for symptomatic or growing tumours at critical sites. ESMO-EURACAN-GENTURIS (2021) lists definitive RT after multiple failed lines of treatment or where surgery would carry prohibitive risk; GEIS (2025) lists RT among other treatments, case by case. The statements under Treatment below cite UpToDate 2010.</li>
<li><b>Prospective evidence:</b> no randomised trial of RT exists. The EORTC 62991 single-arm phase II trial of 56 Gy in 28 fractions for inoperable disease gave 3-year local control of 81.5%.</li>
<li><b>Meta-analyses:</b> adjuvant RT appears to lower recurrence after incomplete resection but not after R0 resection (Janssen 2017); pooled local failure was 22% after RT alone, 35% after surgery alone and 28% after surgery and RT (Rare Tumors 2013).</li>
<li>The NCCN soft tissue sarcoma guideline (desmoid section) was not readable (login).</li>
</ul>""")
    dtwg = G("after:Treatment", "Desmoid Tumor Working Group 2020: global consensus guideline (adults and children)", [
        ("First line", "Active surveillance (MRI within 1-2 months, then every 3-6 months). Active treatment only for persistent progression, generally not before 1 year (earlier for mesenteric and head and neck sites).", ""),
        ("Adjuvant RT after surgery", "\"Some reduction in the anticipated absolute risk of recurrence after surgery has been observed\", but it is \"not statistically significant\" (RR 0.69, 95% CI 0.41-1.17). \"The level of evidence for adjuvant radiotherapy is low\"; it is not devoid of risk in young patients. After R1 resection at first-line surgery there is \"insufficient evidence to recommend either perioperative radiotherapy or re-operation.\"", ""),
        ("RT alone", "\"Moderate dose definitive radiotherapy\" is an alternative to surgery for symptomatic or growing tumours at critical sites, and can be used if medical therapies are unavailable or inactive. Anticipated absolute risk of progression 19% after RT alone vs 29% after surgery (RR 0.65, 95% CI 0.35-1.22, not significant). No dose is given.", ""),
        ("By site", "Head and neck or intrathoracic: medical therapy usually first, but \"radiotherapy is a reasonable and effective first line alternative\" in selected cases (elderly patients, intolerance, rapid growth near vital organs). Extremity, girdle and chest wall: RT is listed with surgery and medical therapy as options. Abdominal wall: surgery first at progression. Intra-abdominal: systemic therapy first.", ""),
        ("Children", "Same algorithm as for adults; the risk of RT-induced sarcoma in young patients is noted.", ""),
    ], "From: Desmoid Tumor Working Group. The management of desmoid tumours: a joint global consensus-based guideline approach for adult and paediatric patients. Eur J Cancer 2020;127:96-107 ("
       + doi("10.1016/j.ejca.2019.11.013") + "; corresponding authors Gronchi A, Kasper B). Read at: " + a("https://air.unimi.it/bitstream/2434/809127/2/PIIS0959804919308329.pdf", "full text (University of Milan)") + ". Summarised in NeoRO's words.")
    esmo = G("after:Treatment", "ESMO-EURACAN-GENTURIS 2021: desmoid fibromatosis", [
        ("Definitive RT", "\"Definitive RT should be considered after multiple failed lines of treatment\" or \"for tumours in critical anatomical locations where surgery would involve prohibitive risk or functional impairment\".", "III, C (text)"),
        ("Progressing disease", "Options include \"surgery in favourable locations or RT\".", "IV, C (recommendations box; grade differs from the text)"),
    ], "From: Gronchi A, Miah AB, Dei Tos AP, et al. Soft tissue and visceral sarcomas: ESMO-EURACAN-GENTURIS Clinical Practice Guidelines. Ann Oncol 2021 ("
       + doi("10.1016/j.annonc.2021.07.006") + "). Read at: " + a("https://iris.unito.it/bitstream/2318/1795615/1/Annals%20of%20Oncology.pdf", "pre-proof PDF (University of Turin)")
       + ". An ESMO update after 2021 was not checked.")
    geis = G("after:Treatment", "GEIS 2025 (Spain): desmoid tumours", [
        ("Other treatments", "\"Other treatments include cryoablation, radiotherapy, and surgery\", to be evaluated case by case.", "IIIB"),
    ], "From: Vaz-Salgado MA, Valverde-Morales C, et al. Diagnosis and therapy of soft tissue sarcomas: GEIS guidelines. Cancers 2025;17:3158 ("
       + doi("10.3390/cancers17193158") + "). Read at: " + a("https://ddd.uab.cat/pub/artpub/2025/328237/328237.pdf", "full text (UAB)") + ".")
    eortc = E("EORTC 62991-22998 (EORTC STBSG and ROG)", "moderate-dose RT, 56 Gy in 28 fractions, for inoperable desmoid-type fibromatosis", [
        "Single-arm phase II pilot, 10 centres, 2001-2008. 44 patients (3 found ineligible on review; intention to treat), aged 16 or over, with inoperable progressive primary or recurrent disease or gross residual disease after surgery. 56 Gy in 28 x 2 Gy. Median follow-up 4.8 years.",
        "Keus RB, Nout RA, Blay JY, de Jong JM, Hennig I, Saran F, et al., van der Graaf WTA. Results of a phase II pilot study of moderate dose radiotherapy for inoperable desmoid-type fibromatosis. Ann Oncol 2013;24(10):2672-2676. "
        + doi("10.1093/annonc/mdt254") + ", " + pm(23868907) + " (PMID from a search).",
        "Primary endpoint, 3-year local control: 81.5% (90% one-sided CI 74-100%); 10 local progressions, 8 within 3 years.",
        "Best response within 3 years: complete 13.6%, partial 36.4%, stable 40.9%, progression 6.8%. Slow regression continued beyond 3 years.",
        "Toxicity: acute grade 3 limited to skin, mucosa and pain. Late: lymphoedema in 10 patients; skin in 18 (1 grade 3, 1 grade 4); pain in 8; fibrosis in 3. No second tumours.",
    ], read=[("full text (Leiden University repository)", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3247744/view")],
       tags=["Single-arm phase II (not level 1)"])
    janssen = E("Janssen 2017 meta-analysis", "surgical margin and adjuvant RT for local recurrence after resection of sporadic desmoid-type fibromatosis", [
        "Literature 1999-2015: 16 reports, 1,295 patients.",
        "Janssen ML, van Broekhoven DLM, Cates JMM, Bramer WM, Nuyttens JJ, Gronchi A, Salas S, Bonvalot S, Grunhagen DJ, Verhoef C. Meta-analysis of the influence of surgical margin and adjuvant radiotherapy on local recurrence after resection of sporadic desmoid-type fibromatosis. Br J Surg 2017;104(4):347-357.",
        ("Findings:", [
            "Surgery alone: R1 vs R0, RR of local recurrence 1.78 (95% CI 1.40-2.26).",
            "R0 resection plus adjuvant RT: no detectable reduction in recurrence.",
            "Incomplete resection: adjuvant RT reduced recurrence in primary tumours (RR 1.54, 95% CI 1.05-2.27) and recurrent tumours (RR 1.60, 95% CI 1.12-2.28); as given in the abstract, these RRs compare surgery alone with surgery plus RT.",
        ]),
        "Conclusion: adjuvant RT appears to lower recurrence after incomplete resection, especially for recurrent tumours.",
    ], read=[("abstract (Erasmus University)", "https://pure.eur.nl/en/publications/meta-analysis-of-the-influence-of-surgical-margin-and-adjuvant-ra/")],
       tags=["Meta-analysis of non-randomised studies", "Abstract only"])
    raretum = E("Rare Tumors 2013 meta-analysis (McMaster group)", "local control of extra-abdominal desmoid tumours", [
        "Systematic review and meta-analysis of 35 articles. Local control of extra-abdominal desmoid tumors: systematic review and meta-analysis. Rare Tumors, February 2013 (authors and volume not shown on the page read).",
        "Weighted local failure: RT alone 22% (95% CI 16-28%); surgery alone 35% (26-44%); surgery and RT 28% (18-39%). Surgery and RT vs RT alone OR 0.7 (0.4-1.2); surgery and RT vs surgery alone OR 0.7 (0.4-1.0).",
        "Conclusion: surgery alone has a high local recurrence rate; adding RT appears to improve local control.",
    ], read=[("abstract (DOAJ)", "https://doaj.org/article/1e6b573af5b84b349fb4e0c73ea2bf74")],
       tags=["Meta-analysis of non-randomised studies", "Abstract only"])
    seinen = E("Seinen 2018 systematic review", "four treatment strategies in aggressive fibromatosis", [
        "37 studies, 2,780 patients; no meta-analysis because of heterogeneity.",
        "Seinen JM, Niebling MG, Bastiaannet E, Pras B, Hoekstra HJ. Four different treatment strategies in aggressive fibromatosis: a systematic review. Clin Transl Radiat Oncol 2018;12:1-7. "
        + doi("10.1016/j.ctro.2018.03.001") + ", " + pm(30069502) + ".",
        "RT alone: 155 patients, median 50 Gy (30-72), median local control 85%. Surgery and RT: 815 patients, median 54 Gy (3-74), median local control 78%.",
        "RT alone was not better than observation (p=0.355). In recurrent disease, adjuvant RT of 50 Gy or more was superior to surgery alone (p=0.001).",
        "Toxicity: 4 in-field secondary sarcomas; complications mostly functional impairment and soft tissue defects, rising with dose.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6067057")], tags=["Systematic review of non-randomised studies"])
    nuy = HTML("after:Comparative_Review", """<p><b>Nuyttens 2000: figures checked (December 2026).</b> The abstract (MEDLINE 1983-1998, 22 articles) gives local control after surgery 72% (negative margins), 41% (positive margins), 61% overall; after surgery and RT 94%, 75% and 75%; after RT alone 78%; RT and surgery plus RT significantly better than surgery alone. These match the entry below.</p>
<p class="src">Read at: """ + a("https://read.qxmd.com/read/10738207", "abstract (QxMD)") + "</p>")
    # Boxes after the same heading show in reverse order of this list.
    write("Benign/Desmoid",
          "Desmoid: Desmoid Tumor Working Group 2020 consensus, ESMO-EURACAN-GENTURIS 2021, GEIS 2025; EORTC 62991 phase II (56 Gy); meta-analyses Janssen 2017 and Rare Tumors 2013, Seinen 2018 systematic review; Nuyttens 2000 figures checked",
          D, [top,
              S("after:Treatment", "Prospective trial: definitive RT for inoperable disease", [eortc],
                intro="No randomised trial of RT for desmoid tumours was found in December 2026."),
              geis, esmo, dtwg,
              nuy,
              S("after:Comparative_Review", "Meta-analyses and systematic reviews", [janssen, raretum, seinen])])


# ================================================================ Keloid
def keloid():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> the American Radium Society (ARS) Appropriate Use Criteria (2026) rate post-excision electron, kV or brachytherapy "usually appropriate" for earlobe, chest and abdominal keloids, with an external-beam BED over 30 Gy (alpha/beta 10) started ideally within 24 hours. The Japan Scar Workshop (2018) uses site-adapted doses (10 Gy/2 for earlobes to 20 Gy/4 for the chest), and the RCR (2023) supports post-excision RT within 24-72 hours (Grades C-D).</li>
<li><b>Randomised trials</b> with an RT arm are small; three newer ones were read only in the ARS evidence table. The VA review (2024) judged the evidence on recurrence insufficient.</li>
<li><b>Meta-analyses:</b> recurrence after post-excision RT pools at about 14-23% (Mankowski 2017, Hwang 2022, Seth 2026), lower with higher BED (Hwang 2022). Brachytherapy had the lowest recurrence in one meta-analysis; another found no difference by modality or timing.</li>
<li><b>Hidradenitis suppurativa</b> (no wikibook page): no randomised trial or meta-analysis. The VA review found 1 single-group study (231 patients; improvement or resolution 78%, full resolution 39%; high risk of bias), and the RCR removed its chapter in 2023 because RT is rarely used in the UK. Read at: <a href="https://hsrd.research.va.gov/publications/esp/Radiation-Benign-Conditions-exec.pdf">VA executive summary</a>.</li>
</ul>""")
    ars = G("after:Treatment_Overview", "American Radium Society Appropriate Use Criteria (2026): RT to prevent recurrent hypertrophic scars and keloids", [
        ("Method", "Systematic review (PRISMA 2020; Ovid Medline 1980-2026): 165 articles, 87 used as evidence (3 randomised or phase III, 23 moderately designed, 50 retrospective, 7 meta-analyses). RAND-UCLA modified Delphi. A = usually appropriate, M = may be appropriate, U = usually not appropriate.", ""),
        ("Effect", "Adjuvant RT reduces recurrence to about 20%, vs 45% or more after surgery alone. RT within 2 hours: recurrence 7% vs 16% at 6 hours (507 keloids, 8 observational studies).", ""),
        ("Earlobe keloid after piercing", "Electrons A, kV photons A, brachytherapy A; MV photons M; surgery alone M; RT alone U.", ""),
        ("Post-sternotomy chest and post-caesarean abdominal keloid", "Electrons, kV photons and brachytherapy A; MV photons M; surgery alone U; RT alone U.", ""),
        ("Burn scars", "Electrons, kV photons, brachytherapy and MV photons A (panel disagreement for kV).", ""),
        ("Prophylaxis in a high-risk patient", "Surgery alone A; kV photons or electrons M; brachytherapy U.", ""),
        ("Unresectable multiple keloids", "All RT modalities M.", ""),
        ("Recurrence after excision and RT", "Re-resection and re-irradiation M.", ""),
        ("Dose and technique", "External beam BED over 30 Gy (alpha/beta 10), for example 16 Gy/2, 18 Gy/3, 13 Gy x 2, 8 Gy x 2 or 6 Gy x 3; HDR brachytherapy BED over 20 Gy at 0.5 cm, for example 6 Gy x 2-3 (12 Gy/2 as an example). Start as soon as possible, ideally within 24 hours, and complete within 1 week. Margins 0.5-1 cm (superficial) or 1-2 cm (electrons). Avoid MV photons.", ""),
        ("Cautions", "\"Extreme caution\" in adolescents and children and in connective tissue disease. Estimated second malignancy risk 0.1-0.335%; pigmentation up to 61%; acute dermatitis about 18%.", ""),
    ], "From: American Radium Society Appropriate Use Criteria: Radiotherapy for the prevention of recurrent hypertrophic scars/keloids. Principal author Russo S, multispecialty panel. Literature search 5 May 2026; journal and year not stated in the website document. Read at: "
       + a("https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/auc/nmd/scarskeloids_website_documen.pdf", "ARS document") + "; "
       + a("https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/auc/nmd/scarskeloid_appendix_c_-evid.pdf", "evidence table (appendix C)") + ". Summarised in NeoRO's words.")
    jsw = G("after:Treatment_Overview", "Japan Scar Workshop Consensus Document 2018: keloids and hypertrophic scars", [
        ("Post-operative RT", "\"Significantly reduces the risk of recurrence\". Evidence for RT alone is \"relatively poor\"; use it only where surgery is difficult (pain, itch).", ""),
        ("Site-adapted doses", "Anterior chest, scapula and upper pubic region 20 Gy in 4 fractions over 4 days; earlobe 10 Gy in 2 fractions over 2 days; other sites (including auricular cartilage and lower jaw) 15 Gy in 3 fractions over 3 days. The commonest regimen is 15 Gy in 3 fractions. Do not exceed 30 Gy. RT alone: 24-30 Gy in 4-5 fractions over 2-5 weeks.", ""),
        ("Timing", "A BED of 30 Gy or more within 1 week after resection is cited as giving recurrence of 10% or less. After skin grafting, RT 1 week after surgery.", ""),
        ("Cautions", "No RT for children; avoid where the thyroid or breast lies directly beneath the skin; inform patients about secondary carcinogenesis.", ""),
    ], "From: Ogawa R, Akita S, Akaishi S, et al. Diagnosis and treatment of keloids and hypertrophic scars - Japan Scar Workshop Consensus Document 2018. Burns Trauma 2019;7:39 ("
       + doi("10.1186/s41038-019-0175-y") + ", " + pm(31890718) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6933735", "full text (PMC)")
       + ". Not formally graded. Summarised in NeoRO's words.")
    rcr = G("after:Treatment_Overview", "RCR 2023 (UK): keloids", [
        ("Post-excision RT", "Gives reasonably low recurrence rates; RT alone is possible in elderly or frail patients.", "Grade C"),
        ("Timing", "Within 24 hours of excision and no later than 72 hours.", "Grade D"),
        ("Schedule", "No agreed schedule: follow local protocols and consider site-specific fractionation.", "Grade C"),
    ], RCR_SRC + " The RCR cites Mankowski 2017, Ogawa 2022 and the German S2k guideline (Nast 2021); NeoRO did not read the last two.")

    ars_tab = ("ARS evidence table (appendix C)", "https://cdn.ymaws.com/www.americanradiumsociety.org/resource/resmgr/auc/nmd/scarskeloid_appendix_c_-evid.pdf")
    khalid = E("Khalid 2018 (Burns)", "excision plus intralesional 5-FU/triamcinolone vs excision plus RT for ear keloids", [
        "Prospective randomised trial, 60 ear keloids (30 per arm). RT: electrons, 10 Gy in 2 fractions (per the ARS text).",
        "Khalid FA, et al. Burns 2018. The registry entry (ACTRN12614000368639) lists 120 patients, phase 4, open label; the difference from the published 60 is unexplained.",
        "No recurrence at 6 months: 73.33% (22/30) with injections vs 43.33% (13/30) with RT, p=0.01 (favouring injections).",
    ], read=[ars_tab, ("registry summary (MedPath)", "https://trial.medpath.com/clinical-trial/c537cdada75e6036/comparative-trial-surgery-radiation-ear-keloids")],
       tags=["Randomised", "Secondary source only"])
    deng = E("Deng 2021 (PLoS One)", "strontium-90 brachytherapy after intralesional injections vs no adjuvant treatment", [
        "Prospective randomised, 31 patients, 42 keloids: Sr-90 brachytherapy 15-20 Gy after 3 triamcinolone/5-FU injections vs no adjuvant treatment.",
        "Deng K, et al. PLoS One 2021.",
        "1-year recurrence fell from 85.7% to 44.4% with brachytherapy (as summarised in the ARS evidence table).",
    ], read=[ars_tab], tags=["Randomised", "Secondary source only"])
    gao = E("Gao 2025 (Aesthetic Plast Surg)", "botulinum toxin A plus superficial RT vs superficial RT alone after excision of chest keloids", [
        "Randomised, 60 chest keloids. Gao Y, et al. Aesthetic Plast Surg 2025.",
        "Better effective rate and Vancouver Scar Scale scores with botulinum toxin A (p&lt;0.05); no other figures in the table.",
    ], read=[ars_tab], tags=["Randomised", "Secondary source only"])

    mankowski = E("Mankowski 2017 meta-analysis", "recurrence by radiation modality", [
        "Literature 1942 to October 2014: 72 studies, 9,048 keloids.",
        "Mankowski P, Kanevsky J, Tomlinson J, Dyachenko A, Luc M. Optimizing radiotherapy for keloids: a meta-analysis systematic review comparing recurrence rates between different radiation modalities. Ann Plast Surg 2017 (April). "
        + pm(28177974) + " (volume and pages not shown on the page read).",
        "Post-operative RT vs RT alone: recurrence 22% vs 37% (P=0.005). Post-operative brachytherapy 15% (lowest) vs X-rays 23% (P=0.04) and electrons 23% (P=0.1). Recurrence highest on the chest. Pigmentation was the commonest side effect.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/28177974/optimizing-radiotherapy-for-keloids-a-meta-analysis-systematic-review-comparing-recurrence-rates-between-different-radiation-modalities")],
       tags=["Meta-analysis of non-randomised studies", "Abstract only"])
    hwang = E("Hwang 2022 meta-analysis", "biologically effective dose of electron RT and recurrence after keloid excision", [
        "PubMed, Embase and Cochrane 1990 to December 2021: 28 studies, 37 dose datasets, 3,128 keloids.",
        "Hwang N-H, Chang JH, Lee NK, Yang K-S. Effect of the biologically effective dose of electron beam radiation therapy on recurrence rate after keloid excision: a meta-analysis. Radiother Oncol 2022;173:146-153. "
        + doi("10.1016/j.radonc.2022.06.003") + ", " + pm(35688397) + " (PMID from a search).",
        "Pooled recurrence, all sites 0.16 (95% CI 0.12-0.21); ear 0.11 (0.06-0.20).",
        "Dose models: all sites, recurrence (%) = -1.992 + 1018.226/BED2 or 2.982 + 330.51/BED10; ear, -16.8 + 1597.84/BED2 or -14.65 + 656.58/BED10. Higher BED went with lower recurrence.",
    ], read=[("abstract (Korea University)", "https://scholarworks.korea.ac.kr/kumedicine/handle/2021.sw.kumedicine/61205?mode=full")],
       tags=["Meta-analysis of non-randomised studies", "Abstract only"])
    seth = E("Seth 2026 meta-analysis", "post-excisional RT for keloids", [
        "Inception to June 2024: 106 studies, 10,745 lesions.",
        "Seth I, Gibson D, Marcaccini G, Pentangelo P, Xie Y, Lim B, Cuomo R, Khor R, Rozen WM, Ng SKH. Post-excisional radiotherapy for keloid treatment: a systematic review and meta-analysis. J Plast Reconstr Aesthet Surg 2026. "
        + doi("10.1016/j.bjps.2025.11.016") + ".",
        "Recurrence: X-rays 18%, brachytherapy 14%, electrons 16%; complications 9%, 18% and 16%. No significant difference by modality, or by early (24 hours or less) vs later (over 24 hours) timing (p&gt;0.05).",
    ], read=[("abstract (SWSLHD repository)", "https://swslhd.intersearch.com.au/swslhdjspui/handle/1/14233")],
       tags=["Meta-analysis of non-randomised studies", "Abstract only"])
    timing = E("Dermatologic Surgery 2021 meta-analysis", "timing of adjuvant RT after keloid excision", [
        "16 observational cohorts, 1,908 lesions.",
        "Timing of adjuvant radiotherapy after keloid excision: a systematic review and meta-analysis. Dermatol Surg 2021;47(11):1438-1443 (authors probably Hsieh C-L, Chi K-Y, Lin W-Y, Lee T-J, from a linked dataset; not confirmed on the article page).",
        "Electron beam: recurrence 3.80% (95% CI 1.78-8.13%) when started more than 24 hours after excision vs 37.16% (20.80-66.37%) within 24 hours (p&lt;.0001). No timing difference for brachytherapy or X-rays.",
        "Conclusion: immediate adjuvant RT did not significantly reduce recurrence.",
    ], read=[("abstract (Taipei Medical University)", "https://hub.tmu.edu.tw/en/publications/timing-of-adjuvant-radiotherapy-after-keloid-excision-a-systemati/"),
             ("linked dataset", "https://research-data.tmu.edu.tw/datasets/rpzv8ckwkj/1")],
       tags=["Meta-analysis of observational cohorts", "Abstract only"])
    wojarska = E("Wojarska 2026 systematic review (PROSPERO CRD420261336277)", "dose, fractionation and recurrence of adjuvant RT after keloid excision", [
        "22 studies (2013-2024/25), 2,219 patients, 2,227 keloids; no meta-analysis.",
        "Wojarska M, Kokot K, Borzyszkowska W, et al., Jankau J. Adjuvant radiotherapy following surgical excision of keloids: a systematic review of dose, fractionation, and recurrence. Life 2026;16:770. "
        + doi("10.3390/life16050770") + ".",
        "Recurrence 1.6-55.2% (most under 30%); brachytherapy 4.9-24.1%. Doses 8-24 Gy, with a trend to less recurrence at higher doses. 14 studies gave RT within 24 hours.",
        "3 secondary malignancies were reported, all outside the field; causality not established.",
    ], read=[("full text (MDPI)", "https://mdpi-res.com/d_attachment/life/life-16-00770/article_deploy/life-16-00770.pdf?version=1777802276")],
       tags=["Systematic review of non-randomised studies"])
    va = vaesp(["Keloids: 4 randomised trials and 2 non-randomised studies, 599 patients; evidence on recurrence insufficient; low-confidence finding of \"no significant difference in pain\"."])

    renz = E("Renz 2018 (2 institutions)", "electron dose and keloid recurrence", [
        "Retrospective: 124 patients, 250 keloids; 6 MeV electrons within 48 hours of excision. Median follow-up 40 months.",
        "Renz P, et al. Int J Radiat Oncol Biol Phys 2018;102(1):149-154. " + doi("10.1016/j.ijrobp.2018.05.027") + ", " + pm(29970316) + ".",
        "Recurrence 5.6% overall; 20 Gy in 5 fractions 1.6% vs less than 20 Gy 9.6% (OR 0.16, 95% CI 0.036-0.75, P=.02); 12 Gy in 3 fractions 10%; 16 Gy in 4 fractions 8.9%. No grade 3 toxicity.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7418482")], tags=["Retrospective (not level 1)"])
    zing = E("Zingaretti 2026", "surgery alone vs surgery plus HDR brachytherapy or electrons", [
        "Retrospective: 27 patients, 48 keloids. Zingaretti N, et al. JPRAS Open 2026;49:296-305. " + doi("10.1016/j.jpra.2026.02.010") + ".",
        "2-year recurrence: surgery alone 86% vs HDR brachytherapy 26% vs electrons 21% (p&lt;0.001 vs surgery).",
    ], read=[("full text (University of Udine)", "https://air.uniud.it/retrieve/0777b26d-7d95-4b1d-b13a-1ecfc5f32638/1-s2.0-S2352587826000653-main.pdf")],
       tags=["Retrospective (not level 1)"])
    # Boxes after the same heading show in reverse order of this list.
    write("Benign/Keloid",
          "Keloid: ARS 2026 Appropriate Use Criteria, JSW 2018 consensus, RCR 2023; randomised trials Khalid 2018, Deng 2021, Gao 2025 (secondary source); meta-analyses Mankowski 2017, Hwang 2022, Seth 2026, timing 2021, Wojarska 2026, VA ESP 2024; Renz 2018 and Zingaretti 2026 comparative series; hidradenitis note",
          D, [top, rcr, jsw, ars,
              S("after:Post-op_RT", "Non-randomised comparative series (context)", [renz, zing]),
              S("after:Post-op_RT", "Meta-analyses and systematic reviews (2017-2026)", [mankowski, hwang, seth, timing, wojarska, va]),
              S("after:Post-op_RT", "Randomised trials with an RT arm (read in a secondary source)", [khalid, deng, gao],
                intro="The original articles were not read; the figures come from the ARS evidence table. Sclafani 1996 is listed below in the original text.")])


# ================================================================ Heterotopic ossification
def ho():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> the RCR (2023) finds RT and NSAIDs both effective for hip HO, with NSAIDs more cost-effective (Grade A); RT is for NSAID intolerance or high risk of severe HO, generally avoided under age 50, given within 4 hours before or 96 hours after surgery, as a single 7 Gy fraction. The ARS Appropriate Use Criteria (2026) call RT "an effective and safe therapy" for prophylaxis in selected patients (executive summary read).</li>
<li><b>RT vs NSAIDs:</b> newer meta-analyses do not settle which is better. A 2025 network meta-analysis of 17 trials found irradiation, diclofenac, naproxen and indomethacin all better than control, with no significant difference between RT and NSAIDs; an umbrella review (2024) of 7 meta-analyses rated most of them low or critically low quality.</li>
<li><b>Acetabular fractures:</b> two randomised trials (Moore 1998, Burd 2001) found no significant difference between 8 Gy and indomethacin; a systematic review of prospective studies favoured RT for Brooker 3-4 HO (3.1% vs 8.9%).</li>
<li><b>Elbow trauma:</b> the only randomised trial of acute post-operative RT (single 7 Gy) stopped early because nonunion was more common after RT (38% vs 4%); see Other sites.</li>
<li>Two figures on this page do not match the sources: see the correction note under RT vs. NSAIDs.</li>
</ul>""")
    rcr = G("after:Treatment_Overview", "RCR 2023 (UK): heterotopic ossification of the hip", [
        ("RT vs NSAIDs", "Both effective, but NSAIDs more cost-effective.", "Grade A"),
        ("Selection", "RT for patients intolerant of NSAIDs or at high risk of severe HO; generally avoid in patients under 50.", ""),
        ("Timing", "Within 4 hours before or 96 hours after surgery.", "Grade A"),
        ("Dose", "A single 7 Gy fraction is optimal, as effective as higher doses or more fractions.", "Grades A-C"),
    ], RCR_SRC)
    ars = G("after:Treatment_Overview", "American Radium Society Appropriate Use Criteria (2026): prevention and treatment of HO", [
        ("Method", "Systematic review (Embase, Medline, PubMed 1980 to November 2025): 197 articles, 83 included; RAND-UCLA modified Delphi.", ""),
        ("Conclusion", "In appropriately selected patients RT is \"an effective and safe therapy for prophylaxis of HO formation.\"", ""),
        ("Not read", "The variant ratings and doses were not available (executive summary abstract only).", ""),
    ], "From: Dove A, Bennion P, Jean-Baptiste S, Kirschner AN, Koneru B, Kluwe C, Newman N, Paul TM, Pearlstein K, Sharifzade-Moghaddam YH, Scarcella N, Schaaf SM, Tendulkar R, Russo S. Executive summary of the American Radium Society (ARS) Appropriate Use Criteria (AUC) for the use of radiation in the prevention and treatment of heterotopic ossification (HO). Am J Clin Oncol 2026 ("
       + doi("10.1097/COC.0000000000001345") + "). Read at: " + a("https://www.citedrive.com/en/discovery/executive-summary-of-the-american-radium-society-ars-appropriate-use-criteria-auc-for-the-use-of-radiation-in-the-prevention-and-treatment-of-heterotopic-ossification-ho/", "abstract (CiteDrive)")
       + ". Abstract only.")

    corr = HTML("after:RT_vs._NSAIDs", """<h4>Correction note</h4>
<ul>
<li><b>Pakos 2004:</b> the entry below gives an "absolute risk difference 1.8%" for Brooker grade 3-4 HO. The abstract gives -1.18% (95% CI -2.45% to 0.09%). It also gives RR 0.42 (95% CI 0.18-0.97) for grade 3-4 and RR 0.75 (0.37-1.71) for any HO, with heterogeneity. Read at: """ + a("https://read.qxmd.com/read/15465207", "abstract (QxMD)") + """.</li>
<li><b>Kölbl 1998:</b> the entry below gives the historical-control HO rate as 68%. The abstract gives 65% (grade III 19%, grade IV 5%; 100 patients, 1988-92); HO 47.8% after pre-operative RT (n=46) vs 11.1% after diclofenac (n=54), p&lt;0.01; Brooker III-IV 2.2% vs 0% (not significant). Read at: """ + a("https://read.qxmd.com/read/9788422", "abstract (QxMD)") + """.</li>
</ul>""")

    moore = E("Moore 1998", "8 Gy vs indomethacin after acetabular fracture fixation", [
        "Prospective randomised, with blinded radiographic assessment. 75 enrolled, 72 analysed (33 RT, 39 indomethacin) after open reduction and internal fixation through Kocher-Langenbeck, combined or extended iliofemoral approaches. RT 8 Gy within 3 days vs indomethacin 25 mg three times daily for 6 weeks. Mean follow-up 12 months.",
        "Moore KD, Goss K, Anglen JO. Indomethacin versus radiation therapy for prophylaxis against heterotopic ossification in acetabular fractures. J Bone Joint Surg Br 1998;80-B(2):259-263. "
        + doi("10.1302/0301-620X.80B2.0800259") + ".",
        "Brooker grade III: RT 3/33 (about 9%), no grade IV. Indomethacin: 5 grade III and 2 grade IV (7/39, about 18%); both grade IV patients had taken the drug incorrectly. No significant difference (Cochran-Armitage test; p not given). No complications.",
        "Conclusion: both safe and effective; RT about 200 times more expensive.",
    ], read=[("abstract (Bone &amp; Joint)", "https://boneandjoint.org.uk/Article/10.1302/0301-620X.80B2.0800259")], tags=["Randomised", "Abstract only"])
    burd01 = E("Burd 2001", "8 Gy vs indomethacin after acetabular fracture fixation: primary efficacy report", [
        "Prospective randomised, 1992-1999: 166 patients (posterior, extensile or combined approach). RT 8 Gy within 72 hours (n=78) vs indomethacin 25 mg three times daily for 6 weeks, started within 24 hours (n=72); 16 randomised to no prophylaxis. Mean follow-up 14 months.",
        "Burd TA, Lowry KJ, Anglen JO. Indomethacin compared with localized irradiation for the prevention of heterotopic ossification following surgical treatment of acetabular fractures. J Bone Joint Surg Am 2001 (December). "
        + pm(11741055) + ". The page lists only the 2003 nonunion analysis of this trial (Burd 2003, below).",
        "Brooker III/IV: indomethacin 8/72 (11%) vs RT 3/78 (4%), p=0.22 (95% CI of the difference -1.1% to +15.7%). No prophylaxis: HO in all 16, grade III/IV in 6 (38%). No prophylaxis-related complications.",
        "Conclusion: both effective, with no significant difference.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/11741055/indomethacin-compared-with-localized-irradiation-for-the-prevention-of-heterotopic-ossification-following-surgical-treatment-of-acetabular-fractures")],
       tags=["Randomised", "Abstract only"])

    bang = E("Bang 2025 systematic review (VA Evidence Synthesis Program)", "low-dose external beam RT for HO", [
        "Medline, Embase and ClinicalTrials.gov to 1 April 2023; adults. 10 studies (9 randomised trials, 1988-2008, medium risk of bias); 1,530 participants, 566 given RT (fracture fixation, total hip arthroplasty or replacement). Journal version of the HO chapter of the VA review of RT for benign conditions (Jutkowitz 2024).",
        "Bang C, Jutkowitz E, Caputo E, Yan SX, Mai HJ, Kanaan G, Leonard T, Rickard T, Trikalinos T, Rudolph JL, Rieke K. Radiation therapy for heterotopic ossification: a systematic review. Pract Radiat Oncol 2025;15(3):228-247. "
        + doi("10.1016/j.prro.2024.10.013") + ".",
        "8 pooled randomised trials: HO OR 0.47 (95% CI 0.19-1.17), not significant but called \"clinically meaningful\". Adverse events minimal. The comparators were not stated in the abstract. The VA executive summary adds no difference in function, low confidence.",
    ], read=[("abstract (University of Minnesota)", "https://experts.umn.edu/en/publications/radiation-therapy-for-heterotopic-ossification-a-systematic-revie/"),
             ("VA executive summary", VA_EXEC)],
       tags=["Meta-analysis of randomised trials", "Abstract only"])
    yang = E("Yang 2025 network meta-analysis", "irradiation and six NSAIDs after total hip arthroplasty", [
        "17 randomised trials, 3,014 patients (522 irradiation, 926 controls).",
        "Yang F, Wen L, Chen C, Zhao Q, Feng Z, Ran B, Luo X, Xiao D, Fang Q. Effectiveness and priority of irradiation and six NSAIDs in prevention of heterotopic ossification after total hip arthroplasty: a network meta-analysis of randomized controlled studies. Front Pharmacol 2025 (published 21 May 2025). "
        + doi("10.3389/fphar.2025.1601349") + ".",
        ("Findings:", [
            "Any HO vs control (control incidence 55.2%): irradiation OR 0.08 (95% CrI 0.02-0.3); diclofenac 0.06 (0.01-0.29); naproxen 0.08 (0.01-0.60); indomethacin 0.13 (0.04-0.41). No significant difference between irradiation and any NSAID.",
            "Brooker III-IV could not be analysed by network meta-analysis; descriptively control 13.48% (91/675), ibuprofen 2.77%, indomethacin 1.58%, irradiation, diclofenac and etoricoxib 0%.",
            "SUCRA: diclofenac 78.0%, etoricoxib 71.6%, irradiation 67.3%, naproxen 66.7%, indomethacin 53.2%, celecoxib 38.8%, ibuprofen 18.6%.",
            "Gastrointestinal adverse events (descriptive): irradiation 5.22%, indomethacin 8.19%, naproxen 23.08%.",
        ]),
        "Conclusion: diclofenac and etoricoxib ranked best; irradiation, naproxen and indomethacin satisfactory; ibuprofen ineffective.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12134758")], tags=["Network meta-analysis of randomised trials"])
    cai = E("Cai 2019 network meta-analysis", "nonselective NSAIDs, selective NSAIDs and radiation vs placebo after total hip arthroplasty", [
        "Cai L, Wang Z, Luo X, She W, Zhang H. Optimal strategies for the prevention of heterotopic ossification after total hip arthroplasty: a network meta-analysis. Int J Surg 2019 (February). " + pm(30615954) + ".",
        "Abstract: radiation was most effective for overall HO and Brooker I-IV; selective NSAIDs were safest; after accounting for discontinuation and complications radiation ranked second overall. Conclusion: radiation the most efficacious. The abstract gives no numbers.",
        "Galietta 2024 (below) reports from this paper RT vs control OR 0.17 (95% CI 0.076-0.37), and lower HO with nonselective (OR 0.50) and selective NSAIDs (OR 0.41) than with RT, which conflicts with the abstract's wording; the full text was not read.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/30615954")], tags=["Network meta-analysis", "Abstract only"])
    shapira = E("Shapira 2021 meta-analysis", "NSAIDs vs RT in high-risk patients after total hip arthroplasty", [
        "Search to March 2019. Shapira J, Yelton MJ, Chen JW, Rosinsky PJ, Maldonado DR, Meghpara M, Lall AC, Domb BG. Efficacy of NSAIDs versus radiotherapy for heterotopic ossification prophylaxis following total hip arthroplasty in high-risk patients: a systematic review and meta-analysis. Hip Int 2021 (18 March). "
        + pm(33736491) + ".",
        "High-risk populations (13 studies): severe HO 0.0-11.9% after RT vs 0.0-1.8% after NSAIDs; no HO 28.6-97.4% vs 76.6-88.9%. Meta-analysis of 9 randomised trials: COX-2 vs nonselective NSAIDs RR 1.00 (CI 0.801-1.256).",
        "Conclusion: NSAIDs may offer better efficacy than RT in high-risk patients.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/33736491")], tags=["Meta-analysis", "Abstract only"])
    galietta = E("Galietta 2024 umbrella review", "AMSTAR-2 review of meta-analyses on prophylactic RT for hip HO", [
        "7 meta-analyses (2004-2021): Pakos 2004, Vavken 2009, Popovic 2014, Milakovic 2015, Cai 2019, Hu 2021, Shapira 2021. AMSTAR-2 quality: moderate 1 (Vavken), low 3, critically low 3 (Pakos, Popovic, Milakovic).",
        "Galietta E, Gaiani L, Giannini C, Sambri A, Buwenge M, Macchia G, Deodato F, Cilla S, Strigari L, Arcelli A, Fiore M, Cammelli S, De Paolis M, Morganti AG. Personalizing prophylactic radiotherapy for hip heterotopic ossification: an AMSTAR-2 compliant review of meta-analyses. In Vivo 2024;38:1530-1536. "
        + doi("10.21873/invivo.13603") + ", " + pm(38936917) + " (PMID from a search).",
        ("Findings (figures for the other meta-analyses as reported in this review):", [
            "RT vs NSAIDs: Vavken 2009 no difference (p=0.474); Cai 2019 lower HO with NSAIDs; Shapira 2021 NSAIDs possibly better in high-risk patients.",
            "Pre- vs post-operative RT: Milakovic 2015 HO 32.4% post-operative vs 42.2% pre-operative (p=0.43); Hu 2021 25.2% pre vs 18% post (not significant); Popovic 2014 no difference for grade III-IV (p=0.1).",
            "Single vs multiple fractions (secondary prevention setting): Milakovic 2015 p=0.04; Hu 2021 25.6% vs 12.1% favouring multiple fractions (mainly grade I-II).",
        ]),
        "Conclusion: no preference between RT and NSAIDs is established; individualise (RT for gastrointestinal comorbidity or NSAID contraindication, NSAIDs in younger patients).",
        "An earlier narrative review by the same group (Galietta 2022, In Vivo 36(2):533-542, " + doi("10.21873/invivo.12735") + ", " + pm(35241504) + ") reported HO after RT in 6-28%, grade III-IV 0-5%, and less effect with 4-5.5 Gy than with 7-8 Gy.",
    ], read=[("full text (In Vivo)", "https://iv.iiarjournals.org/content/invivo/38/4/1530.full.pdf"),
             ("2022 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/pmid/35241504")],
       tags=["Umbrella review", "Popovic, Milakovic, Hu and Vavken figures: secondary source only"])

    blokhuis = E("Blokhuis 2009 systematic review", "radiation vs indomethacin in acetabular fractures", [
        "5 prospective studies, 384 patients (224 indomethacin, 160 RT), including 2 randomised trials of RT vs indomethacin.",
        "Blokhuis TJ, Frolke JPM. Is radiation superior to indomethacin to prevent heterotopic ossification in acetabular fractures? A systematic review. Clin Orthop Relat Res 2009;467(2):526-530. "
        + doi("10.1007/s11999-008-0532-9") + ", " + pm(18820982) + ".",
        "Brooker 3-4: RT 5/160 (3.1%) vs indomethacin 20/224 (8.9%), p=0.034.",
        "Conclusion: \"evidence supports radiation therapy as the preferred method\", but the studies were of poor quality; about 265 patients per arm would be needed in a trial.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2628498")], tags=["Systematic review"])
    bueno = E("Bueno 2021 meta-analysis", "prophylaxis of HO in acetabular fractures: randomised trials only", [
        "Randomised trials to 4 August 2020. Bueno TSP, Godoy GPD, Furukava RB, Gaggioli NT, Tamaoki MJS, Matsunaga FT, Belloti JC. Heterotopic ossification in acetabular fractures: systematic review and meta-analysis of prophylaxis. Acta Ortop Bras 2021 (November). "
        + pm(34849100) + ".",
        "RT vs indomethacin (2 trials): RR 1.45 (95% CI 0.97-2.17), reported p=0.55 (the p value does not fit the confidence interval). Indomethacin vs placebo: RR 0.85 (0.68-1.06).",
        "Conclusion: insufficient evidence that RT or indomethacin prevents HO; more complications with indomethacin.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/34849100")], tags=["Meta-analysis of randomised trials", "Abstract only"])
    cantrell = E("Cantrell 2023 systematic review", "HO prophylaxis in acetabular fracture surgery", [
        "66 articles, 5,028 patients. Cantrell CK, Gerlach EB, Versteeg GH, Stover MD, Butler BA. Heterotopic ossification prophylaxis in acetabular fracture surgery: a systematic review. J Surg Orthop Adv 2023;32(4):217-224. "
        + pm(38551228) + ".",
        "HO 30% overall: indomethacin 27%, RT 24%, no prophylaxis 36%. Severe HO: RT 3%, indomethacin 7%, none 18%.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/38551228")], tags=["Systematic review", "Abstract only"])

    hamid = E("Hamid 2010 (3 centres; NCT00991887)", "single 7 Gy vs no RT after surgery for elbow trauma", [
        "Prospective randomised: intra-articular distal humerus fracture or elbow fracture-dislocation; single 7 Gy within 72 hours after surgery vs no RT. Stopped early because of adverse events; 45 of 48 patients evaluable.",
        "Hamid N, Ashraf N, Bosse MJ, Connor PM, Kellam JF, Sims SH, Stull DE, Jeray KJ, Hymes RA, Lowe TJ. Radiation therapy for heterotopic ossification prophylaxis acutely after elbow trauma: a prospective randomized study. J Bone Joint Surg Am 2010 (1 September). "
        + pm(20810853) + ".",
        "Nonunion 38% (8/21) after RT vs 4% (1/24) without, p=0.007. No significant differences in HO prevalence, range of motion or Mayo Elbow Performance Score at termination.",
        "Conclusion: acute single-fraction post-operative RT after elbow trauma may increase nonunion; its efficacy remains undetermined.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/20810853")], tags=["Randomised", "Stopped early", "Abstract only"])

    # Boxes after the same heading show in reverse order of this list.
    write("Heterotopic_ossification",
          "Heterotopic ossification: RCR 2023 and ARS 2026 guidelines; acetabular randomised trials Moore 1998 and Burd 2001; elbow trauma RCT Hamid 2010 (nonunion); meta-analyses Bang 2025, Yang 2025, Cai 2019, Shapira 2021, Galietta 2024 umbrella review; acetabular reviews Blokhuis 2009, Bueno 2021, Cantrell 2023; corrections to Pakos 2004 and Kolbl 1998",
          D, [top, ars, rcr,
              corr,
              S("after:RT_vs._NSAIDs", "Acetabular fractures: systematic reviews", [blokhuis, bueno, cantrell]),
              S("after:RT_vs._NSAIDs", "Newer meta-analyses (hip)", [bang, yang, cai, shapira, galietta]),
              S("after:RT_vs._NSAIDs", "Randomised trials: RT vs indomethacin after acetabular fracture surgery", [moore, burd01]),
              S("after:Other_sites", "Randomised trial: elbow trauma", [hamid],
                intro="The elbow series below are retrospective; this is the only randomised trial found.")])


# ================================================================ Gynaecomastia
def gynecomastia():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> NICE (NG131) recommends a single 8 Gy fraction of prophylactic RT to both breast buds within the first month of long-term bicalutamide monotherapy, with tamoxifen if RT fails. The DEGRO working group (2020) recommends tamoxifen 20 mg daily for prophylaxis and lists 1 x 10-12 Gy or 2 x 6 Gy as RT options.</li>
<li><b>Meta-analyses:</b> RT halves the risk of gynaecomastia (RR 0.48 in 5 trials; Spagnolo 2025); tamoxifen has the larger effect (RR 0.18). Viani 2012 found tamoxifen about twice as effective but with more adverse effects.</li>
<li>The Ozen 2010 randomised trial (2 x 6 Gy vs no RT) is not on this page; its figures were read only in secondary sources. Widmark 2003 (SPCG-7) is often cited, but RT was not randomised in it.</li>
<li>The EAU prostate cancer guideline's statement on gynaecomastia was not located.</li>
</ul>""")
    nice = G("top", "NICE NG131: prostate cancer, managing complications (algorithm 8)", [
        ("Prophylactic RT", "\"Offer people starting long term bicalutamide monotherapy (&gt;6 months) prophylactic radiotherapy to both breast buds\" \"within the first month of treatment\", \"a single fraction of 8 Gy using orthovoltage or electron beam radiotherapy\".", ""),
        ("If RT fails", "\"Consider tamoxifen if radiotherapy is unsuccessful in preventing gynaecomastia.\"", ""),
    ], "From: NICE guideline NG131, Prostate cancer: diagnosis and management, algorithm 8 (managing complications of treatment). Read at: "
       + a("https://www.nice.org.uk/guidance/ng131/resources/algorithm-8-managing-complications-of-treatment-pdf-6784207460", "algorithm PDF") + " (recommendation numbers not shown).")
    degro = G("top", "DEGRO working group prostate cancer (2020): preventing and treating antiandrogen-induced gynaecomastia", [
        ("Who", "Prophylaxis only for nonsteroidal antiandrogens or enzalutamide.", ""),
        ("Tamoxifen", "Tamoxifen 20 mg daily is recommended; the benefit stops when it is discontinued; off-label; no randomised trial has shown a negative effect on PSA. Anastrozole should not be used.", ""),
        ("Prophylactic RT", "1 x 10-12 Gy or 2 x 6 Gy (3-5 x 3 Gy also used); electrons 6-12 MeV to a 5 cm circle around each nipple; generally well tolerated; no randomised trial compares fractionation schedules.", ""),
        ("Therapeutic RT", "30-40 Gy is used (per the DEGRO benign disease guideline), but no data support it.", ""),
    ], "From: Ghadjar P, Aebersold DM, Albrecht C, et al. Treatment strategies to prevent and reduce gynecomastia and/or breast pain caused by antiandrogen therapy for prostate cancer: statement from the DEGRO working group prostate cancer. Strahlenther Onkol 2020;196(7):589-597 ("
       + doi("10.1007/s00066-020-01598-9") + ", " + pm(32166452) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7305090/", "full text (PMC)") + ". No formal evidence grades. Summarised in NeoRO's words.")

    ozen = E("Ozen 2010 (multi-institutional)", "prophylactic breast RT, 2 x 6 Gy, vs no RT with bicalutamide 150 mg", [
        "Prospective randomised, multi-institutional. 125 patients (number from secondary sources).",
        "Ozen H, Akyol F, Toktas G, Eskicorapci S, Unluer E, Kuyumcuoglu U, et al. Is prophylactic breast radiotherapy necessary in all patients with prostate cancer and gynecomastia and/or breast pain? J Urol 2010;184(2):519-524. "
        + doi("10.1016/j.juro.2010.03.137") + ".",
        "Gynaecomastia 15.8% with RT vs 50.8% without (P&lt;0.001); breast pain 36.4% vs 49.2% (not significant). These figures are from DEGRO 2020 and Fagerlund 2015; the abstract page read did not give them.",
    ], read=[("abstract page (Istanbul University)", "https://avesis.istanbul.edu.tr/yayin/9c5e9cb7-c7a1-4adb-8899-c3f9d5131af7/is-prophylactic-breast-radiotherapy-necessary-in-all-patients-with-prostate-cancer-and-gynecomastia-and-or-breast-pain"),
             ("DEGRO 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7305090/")],
       tags=["Randomised", "Secondary source only"])
    widmark = E("SPCG-7/SFUO-3 breast RT analysis (Widmark 2003; Scandinavia)", "prophylactic breast RT vs none with antiandrogen therapy", [
        "Not randomised for RT: within the SPCG-7 trial, the doctor and patient decided together on breast RT. 174/253 patients (69%) received RT, mostly single-fraction electrons of 12-15 Gy.",
        "Widmark A, Fossa SD, Lundmo P, Damber JE, Vaage S, Damber L, Wiklund F, Klepp O. Does prophylactic breast irradiation prevent antiandrogen-induced gynecomastia? Evaluation of 253 patients in the randomized Scandinavian trial SPCG-7/SFUO-3. Urology 2003;61(1):145-151. "
        + doi("10.1016/S0090-4295(02)02107-6") + ".",
        "At 1 year, no RT vs RT: doctor-reported gynaecomastia 71% vs 28% (P&lt;0.001); patient-reported breast enlargement 78% vs 44%; doctor-reported tenderness 75% vs 43% (all P&lt;0.001). Patient-reported tenderness was higher after RT at 3 months (skin reaction).",
    ], read=[("abstract (EM-Consulte)", "https://www.em-consulte.com/article/514449/does-prophylactic-breast-irradiation-prevent-antia")],
       tags=["Not randomised for RT (cohort within a randomised trial)", "Abstract only"])

    viani = E("Viani 2012 meta-analysis", "tamoxifen or RT to prevent ADT-induced gynaecomastia and breast pain", [
        "6 randomised trials (3 RT, 3 tamoxifen), 777 patients, each compared with observation (DEGRO 2020 describes it as 5 trials, 777 patients).",
        "Viani et al. Prevention of gynecomastia and breast pain caused by androgen deprivation therapy in prostate cancer: tamoxifen or radiotherapy? Int J Radiat Oncol Biol Phys 2012;83(4). "
        + pm(22925442) + " (PMID from a search; authors and pages not shown on the page read).",
        ("Findings:", [
            "RT vs observation: gynaecomastia OR 0.21 (95% CI 0.12-0.37), p&lt;0.0001; breast pain OR 0.34 (0.20-0.57), p&lt;0.0001; absolute risk reduction 29.4% and 19.9%; NNT 3.4 and 5.",
            "Tamoxifen vs observation: gynaecomastia OR 0.07 (CI as printed 0.0-0.14), p&lt;0.00001; breast pain OR 0.04 (0.02-0.08); absolute risk reduction 64.1% and 47.6%; NNT 1.56 and 2.1.",
            "Tamoxifen had about 6 times more adverse effects than RT. DEGRO 2020 reports adverse events 29% with RT vs 27.4% (NNH 62.5) and 38.8% with tamoxifen vs 29% (NNH 10).",
        ]),
        "Conclusion: both effective; tamoxifen about twice as effective; RT a safe option, especially with cardiovascular risk or a thrombotic diathesis.",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22058958"), ("DEGRO 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7305090/")],
       tags=["Meta-analysis of randomised trials", "Abstract only"])
    spagnolo = E("Spagnolo 2025 meta-analysis", "prevention of bicalutamide-induced breast events", [
        "9 randomised trials.",
        "Spagnolo L, Tienforti D, Moretto C, Tonni C, Donatelli V, Ferranti A, Puocci G, Capuano C, Barbonetti A. Prevention of bicalutamide-induced breast events in patients with prostate cancer: a meta-analysis of randomized controlled trials. J Endocrinol Invest 2025;48(7):1659-1668. "
        + doi("10.1007/s40618-025-02583-8") + ", " + pm(40244528) + ".",
        ("Findings:", [
            "RT (5 trials, 633 patients, 355 given RT): gynaecomastia RR 0.48 (95% CI 0.38-0.59), p&lt;0.00001; breast pain RR 0.66 (0.48-0.90), p=0.01.",
            "Tamoxifen (6 trials, 572 patients): gynaecomastia RR 0.18 (0.08-0.38); breast pain RR 0.18 (0.07-0.43).",
            "Anastrozole: not significant (gynaecomastia RR 0.75, 0.54-1.04; pain 0.88, 0.64-1.21). No direct pooled comparison of RT with tamoxifen.",
        ]),
        "Conclusion: tamoxifen is most effective, RT a viable alternative; no benefit from anastrozole.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12313775/")], tags=["Meta-analysis of randomised trials"])
    fagerlund = E("Fagerlund 2015 systematic review", "gynaecomastia in patients with prostate cancer", [
        "Qualitative review of 11 studies. Fagerlund A, Cormio L, Palangi L, Lewin R, Santanelli di Pompeo F, Elander A, Selvaggi G. Gynecomastia in patients with prostate cancer: a systematic review. PLoS One 2015;10(8):e0136094. "
        + doi("10.1371/journal.pone.0136094") + ", " + pm(26308532) + ".",
        "Conclusion: \"Tamoxifen appears to be more effective in preventing gynecomastia and/or mastodynia than RT\".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4550398")], tags=["Systematic review"])
    # Boxes after the same heading show in reverse order of this list.
    write("Supportive_care/Gynecomastia",
          "Gynaecomastia: NICE NG131 (single 8 Gy) and DEGRO 2020 guidance; Ozen 2010 RCT (secondary figures); Widmark 2003 SPCG-7 analysis (RT not randomised); meta-analyses Viani 2012 and Spagnolo 2025, Fagerlund 2015 review",
          D, [top, nice, degro,
              S("after:RT", "Not randomised for RT", [widmark]),
              S("after:RT", "Randomised trial not listed below", [ozen]),
              S("after:RT_vs._Hormonal_agents", "Meta-analyses and systematic reviews", [viani, spagnolo, fagerlund])])


# ================================================================ PVNS / TGCT
def pvns():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>PVNS is now called diffuse or localised <b>tenosynovial giant cell tumour (TGCT)</b>.</li>
<li><b>Expert consensus is cautious:</b> the 2023 global consensus found insufficient data to recommend RT in any setting, and most of its panel do not use it; the UK consensus (2026) limits RT to very select patients after sarcoma MDT review, once all other options are exhausted. The RCR (2023) supports surgery with post-operative RT for diffuse TGCT, 35-40 Gy in 15-20 fractions (Grade C).</li>
<li><b>Meta-analysis:</b> an individual-patient meta-analysis of observational studies of the knee (Mollon 2015) linked perioperative RT with fewer recurrences of diffuse disease (OR 0.31), on very low-quality evidence. No randomised trial exists.</li>
</ul>""")
    cons = G("top", "TGCT global consensus (2023): radiotherapy", [
        ("RT as standard treatment", "\"The available literature provides insufficient data to propose reliable recommendations\" for RT as standard treatment, \"including the neoadjuvant, adjuvant, or relapsed setting\", \"even though some retrospective series reported a positive impact.\"", ""),
        ("Use", "\"Most of the expert panelists do not use this modality.\" In young patients there is concern about malignant transformation, fibrosis and joint stiffness. \"Whether radiotherapy should be considered in select cases with no alternative treatment options is a matter of debate.\"", ""),
        ("Radiosynoviorthesis", "\"Radio-synoviorthesis has not shown to be effective in D-TGCT so far.\" \"It is not a method to compensate for suboptimal surgery.\"", ""),
    ], "From: Stacchiotti S, Durr HR, Schaefer IM, et al. Best clinical management of tenosynovial giant cell tumour (TGCT): a consensus paper from the community of experts. Cancer Treat Rev 2023;112:102491 ("
       + doi("10.1016/j.ctrv.2022.102491") + ", " + pm(36502615) + "; consensus meeting June 2022). Read at: " + a("https://air.unimi.it/bitstream/2434/1115261/2/TenosyviaGiantCellSarcoma.pdf", "full text (University of Milan)") + ". No evidence grades on the RT statements.")
    uk = G("top", "UK consensus (2026): tenosynovial giant cell tumours", [
        ("Radiotherapy", "\"Radiation as a treatment for TGCT should be limited to very select patients after sarcoma MDT review\" \"and only once all other options are exhausted\".", "Consensus level: strong"),
        ("Concerns", "Secondary malignancy, iatrogenic arthrosis, complicating later arthroplasty, haemarthrosis, fibrosis and stiffness.", ""),
    ], "From: Stern S, Ashford R, Aston W, et al. Optimal clinical management of tenosynovial giant cell tumours: a UK perspective. Bone Jt Open 2026;7(4):482-490 ("
       + doi("10.1302/2633-1462.74.BJO-2025-0365.R1") + "). Read at: " + a("https://eprints.whiterose.ac.uk/id/eprint/241729/3/2633-1462.74.BJO-2025-0365.R1.pdf", "full text (White Rose)") + ".")
    rcr = G("top", "RCR 2023 (UK): PVNS / TGCT", [
        ("Evidence", "Limited evidence. In diffuse TGCT, surgery with post-operative RT gives high local control with low toxicity; discuss with orthopaedics.", "Grade C"),
        ("Dose", "35-40 Gy in 15-20 fractions.", "Grade C"),
    ], RCR_SRC)
    mollon = E("Mollon 2015 individual-patient meta-analysis", "synovectomy approach and perioperative RT for PVNS of the knee", [
        "35 observational studies, 630 patients; 137 recurrences (21.8%).",
        "Mollon B, Lee A, Busse JW, Griffin AM, Ferguson PC, Wunder JS, Theodoropoulos J. The effect of surgical synovectomy and radiotherapy on the rate of recurrence of pigmented villonodular synovitis of the knee: an individual patient meta-analysis. Bone Joint J 2015;97-B(4):550-557. "
        + doi("10.1302/0301-620X.97B4.34907") + ", " + pm(25820897) + " (PMID from a search).",
        "Diffuse PVNS: open vs arthroscopic synovectomy OR 0.47 (95% CI 0.25-0.90), p=0.024; combined open and arthroscopic OR 0.19 (0.06-0.58), p=0.003 (low-quality evidence). Perioperative RT reduced recurrence, OR 0.31 (0.14-0.70), p=0.01 (very low-quality evidence). Localised PVNS: no effect of surgical approach.",
        "Conclusion: for diffuse PVNS, open synovectomy, or synovectomy with perioperative RT, was associated with fewer recurrences.",
    ], read=[("abstract (Bone &amp; Joint)", "https://boneandjoint.org.uk/Article/10.1302/0301-620x.97b4.34907")],
       tags=["Meta-analysis of observational studies", "Abstract only"])
    write("Benign/PVNS",
          "PVNS/TGCT: global TGCT consensus 2023, UK consensus 2026, RCR 2023 (35-40 Gy, Grade C); Mollon 2015 individual-patient meta-analysis (perioperative RT OR 0.31 for diffuse disease)",
          D, [top, cons, uk, rcr, S("top", "Meta-analysis", [mollon], intro="No randomised trial of RT for TGCT was found in December 2026.")])


# ================================================================ Amyloidosis
def amyloidosis():
    hall = E("Hall 2022", "external beam RT for localised AL amyloidosis: case report and literature review", [
        "Literature from 1970: small retrospective series only.",
        "Hall J, Rubinstein S, Lilly A, Blumberg JM, Chera B. Treatment of localized amyloid light chain amyloidosis with external beam radiation therapy. Pract Radiat Oncol 2022 (epub 7 September). " + pm(36088238) + ".",
        "RT gave good control with mild toxicity, as good as or better than surgery; doses 20-45 Gy with conventional fractionation.",
        "Recommendation: local therapy for symptomatic patients once systemic disease is excluded; RT for recurrence, surgical toxicity, poor surgical candidates, and elderly patients with non-obstructive lesions.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/36088238/treatment-of-localized-amyloid-light-chain-amyloidosis-with-external-beam-radiation-therapy")],
       tags=["Literature review of case series (not level 1)", "Abstract only"])
    write("Benign/Amyloidosis",
          "Amyloidosis: Hall 2022 literature review of RT for localised AL amyloidosis (20-45 Gy); no randomised trial or meta-analysis found",
          D, [S("top", "Literature review (December 2026)", [hall],
                intro="No randomised trial, meta-analysis or guideline on RT for localised amyloidosis was found in December 2026; the evidence is case series.")])


# ================================================================ Angiomyxoma
def angiomyxoma():
    dell = E("MITO Rare Tumors Group review (Dellino 2024)", "aggressive angiomyxoma of the lower female genital tract", [
        "Described as a systematic review of case reports and series, 1983 to February 2023 (the case count is internally inconsistent).",
        "Dellino M, Magazzino F, Domenici L, Cicogna S, Miano ST, Pignata S, Mangili G, Cormio G. Aggressive angiomyxoma of the lower female genital tract: a review of the MITO Rare Tumors Group. Cancers 2024;16(7):1375. "
        + doi("10.3390/cancers16071375") + ".",
        "Wide excision is the gold standard; recurrence about 30% (up to 70%). RT has \"limited indications\" (low mitotic activity) and may be considered after multiple recurrences; GnRH agonists are an emerging option.",
    ], read=[("full text (MDPI)", "https://www.mdpi.com/2072-6694/16/7/1375")], tags=["Systematic review of case reports and series"])
    write("Sarcoma/Angiomyxoma",
          "Angiomyxoma: MITO Rare Tumors Group review 2024 (RT has limited indications, after multiple recurrences)",
          D, [S("after:Angiomyxoma", "Review (December 2026)", [dell],
                intro="Evidence on RT for aggressive angiomyxoma is limited to case reports and series; no randomised trial or meta-analysis was found.")])


# ================================================================ Benign bone lesions (new page)
def bone_lesions():
    intro = ("<p>This page was written by NeoRO in December 2026. It gathers the evidence on RT for three rare benign bone conditions that the wikibook does not cover together: "
             "aneurysmal bone cyst, giant cell tumour of bone and Gorham-Stout disease. There is no randomised trial for any of them; the evidence is one systematic review with meta-analysis "
             "(aneurysmal bone cyst), a pooled literature review (giant cell tumour of bone) and a national patterns-of-care study (Gorham-Stout disease). "
             "The wikibook's page on " + GCTB + " lists single-institution series; vertebral haemangioma is covered on its own page. See also " + BGUIDE + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Aneurysmal bone cyst:</b> in a meta-analysis of mostly level 4 studies, cysts treated with RT healed in 90%, but recurred in 23%; the authors judge RT alone not advisable, with a possible role as adjuvant treatment or after surgical recurrence, and caution in children. The RCR removed its aneurysmal bone cyst chapter in 2023 because RT is rarely or no longer used for it in the UK.</li>
<li><b>Giant cell tumour of bone:</b> in pooled literature data, malignant transformation was 14% after orthovoltage vs 1.8% after megavoltage RT, and local recurrence 38% vs 17%.</li>
<li><b>Gorham-Stout disease:</b> a German patterns-of-care study (10 patients, 30-45 Gy) and literature review report local stabilisation in about 80%.</li>
</ul>""")
    strohm = E("Strohm 2023 systematic review and meta-analysis", "management of juvenile and aneurysmal bone cysts", [
        "163 publications, mostly level 4 evidence.",
        "Strohm JA, Strohm PC, Kuhle J, Schmal H, Zwingmann J. Management of juvenile and aneurysmal bone cysts: a systematic literature review with meta-analysis. Eur J Trauma Emerg Surg 2023;49(1):361-372. "
        + doi("10.1007/s00068-022-02077-9") + ", " + pm(35989377) + ".",
        "RT for aneurysmal bone cysts: healing 90% (10 studies, 52 cysts); recurrence 23% (14 studies, 56 cysts); complications 0.43 per cyst (15 studies, 68 cysts).",
        "Conclusion: RT alone \"does not appear to be an advisable treatment option\"; it may be used as adjuvant treatment or after surgical recurrence, with caution in children.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9925490")], tags=["Meta-analysis of non-randomised studies"])
    rcr = G("top", "RCR 2023 (UK): aneurysmal bone cyst", [
        ("Status", "The aneurysmal bone cyst chapter was removed from the 2nd edition because RT is rarely or no longer used for it in the UK (the vertebral haemangioma chapter was removed for the same reason).", ""),
    ], "Read at: " + a(RCR_URL, "RCR PDF") + ".")
    mush = E("Musharbash 2022", "orthovoltage vs megavoltage RT for giant cell tumour of bone", [
        "Literature review 1900-2019 (22 studies) plus 6 institutional patients: 168 tumours treated with orthovoltage vs 393 with megavoltage RT.",
        "Musharbash FN, Edelstein A, El Abiad JM, Levin AS, Alcorn SR, Morris CD. Risk of malignant transformation of giant cell tumors of bone is 8 times lower with megavoltage vs. orthovoltage radiation therapy. Sarcoma 2022. "
        + doi("10.1155/2022/7216296") + ".",
        "Malignant transformation 14% vs 1.8% (OR 9.1, 95% CI 3.9-22, p&lt;0.001); local recurrence 38% vs 17% (OR 3.3, 95% CI 2.0-4.6).",
        "Conclusion: modern RT is appropriate for inoperable or refractory giant cell tumour of bone.",
    ], read=[("abstract (AUB repository)", "https://scholarworks.aub.edu.lb/items/306476c1-d98d-42ec-803e-12eac1e8362c/full")],
       tags=["Pooled literature review (not level 1)", "Abstract only"])
    heyd = E("German Cooperative Group on Radiotherapy for Benign Diseases (Heyd 2011)", "RT for Gorham-Stout syndrome: national patterns-of-care study and literature review", [
        "Patterns-of-care study: 197 of 230 departments replied; 10 patients (4 post-operative, 6 primary RT), 30-45 Gy; median follow-up 42 months. Literature review: 38 articles, 44 irradiated patients.",
        "Heyd R, et al. Radiation therapy for Gorham-Stout syndrome: results of a national patterns-of-care study and literature review. Int J Radiat Oncol Biol Phys 2011;81(3). " + doi("10.1016/j.ijrobp.2011.01.006") + ".",
        "Local progression avoided in 8/10 patients (80%); grade 1 toxicity in 4. Literature: stable or regressed disease in 77.3%.",
        "Recommendation: 30-45 Gy.",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/21590465-radiation-therapy-gorham-stout-syndrome-results-national-patterns-care-study-literature-review")],
       tags=["Patterns-of-care study and case series (not level 1)", "Abstract only"])
    parts = [intro, top,
             '<h2 id="Aneurysmal_bone_cyst">Aneurysmal bone cyst</h2>', rcr, S("top", "Systematic review with meta-analysis", [strohm]),
             '<h2 id="Giant_cell_tumour_of_bone">Giant cell tumour of bone</h2>', S("top", "Pooled literature review", [mush],
                                                                                    intro="Single-institution series are on the wikibook page " + GCTB + "."),
             '<h2 id="Gorham-Stout_disease">Gorham-Stout disease</h2>', S("top", "Patterns of care and literature review", [heyd])]
    write_page("Benign/Benign_bone_lesions", "Radiation Oncology/Benign/Benign bone lesions",
               "New NeoRO page: benign bone lesions. Aneurysmal bone cyst (Strohm 2023 meta-analysis; RCR 2023 chapter removed), giant cell tumour of bone (Musharbash 2022 pooled review: orthovoltage vs megavoltage), Gorham-Stout disease (Heyd 2011 patterns-of-care study)",
               D, parts)


if __name__ == "__main__":
    dupuytren()
    ledderhose()
    peyronie()
    desmoid()
    keloid()
    ho()
    gynecomastia()
    pvns()
    amyloidosis()
    angiomyxoma()
    bone_lesions()
