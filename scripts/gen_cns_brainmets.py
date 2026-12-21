#!/usr/bin/env python3
"""NeoRO update files for the Brain Metastases pages (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Each trial has its full entry on one page only; other
pages carry a one-line cross-reference. Run from scripts/: python3 gen_cns_brainmets.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki, tag

D = "2026-12-21"
BM = "Palliation/Brain_Metastases/"


def p(page, frag, label):
    """Link to a Brain Metastases subpage, optionally at a heading."""
    return wiki(BM + page + ("#" + frag if frag else ""), label)


def X(name, text, link="", tags=()):
    """A one-line cross-reference."""
    t = "".join(tag(x) for x in tags)
    return f"<li><b>{name}</b>{t}: {text}" + (f" Full entry: {link}." if link else "") + "</li>"


# ---------------------------------------------------------------- read-at links
R_N0574 = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5313044")]
R_N107C = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5568757")]
R_CC001 = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7106984")]
R_MAHAJAN = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5560102")]
R_JLGK = [("abstract (QxMD)", "https://www.qxmd.com/r/24621620")]
R_AIZER = [("JAMA abstract", "https://jamanetwork.com/journals/jama/article-abstract/2845312"),
           ("ASCO Post", "https://ascopost.com/articles/2026/03-march/stereotactic-vs-whole-brain-radiation-for-patients-with-brain-metastases/")]
R_LI = [("ASCO Post", "https://ascopost.com/articles/2020/11-november/stereotactic-radiosurgery-may-delay-cognitive-deterioration-vs-whole-brain-radiotherapy-for-multiple-brain-metastases/")]
R_CC009 = [("ASTRO daily news", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/tuesday/abstract-lba-02"),
           ("ASCO Post, November 2026", "https://ascopost.com/articles/2026/11-november/phase-iii-trial-supports-stereotactic-radiosurgery-as-treatment-option-for-brain-metastases-from-sclc/"),
           ("ASCO Post, September 2026", "https://www.ascopost.com/articles/2026/09-september/srs-is-a-reasonable-option-for-patients-with-sclc-and-brain-metastases/"),
           ("Physics World", "https://physicsworld.com/a/radiotherapy-trials-shape-future-treatments-of-brain-metastases/")]
R_A071801 = [("ASTRO daily news", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/tuesday/abstract-lba-01"),
             ("ASCO Post", "https://ascopost.com/articles/2026/11-november/a-split-decision-fractionated-vs-single-fraction-radiosurgery-after-brain-metastasis-resection/"),
             ("Physics World", "https://physicsworld.com/a/radiotherapy-trials-shape-future-treatments-of-brain-metastases/")]
R_JCOG = [("abstract (cancer.fr)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-378/effects-of-surgery-with-salvage-stereotactic-radiosurgery-versus-surgery-with-whole-brain-radiation-therapy-in-patients-with-one-to-four-brain-meta")]
R_CC003 = [("ASCO Post", "https://ascopost.com/articles/2025/08-august/effect-of-hippocampal-avoidance-in-prophylactic-cranial-irradiation-in-sclc/"),
           ("NRG study summary", "https://www.nrgoncology.org/wp-content/uploads/2025/11/NRG-CC003-Study-Summary-Results_11.5.25-FINAL.pdf")]
R_SAHGAL = [("abstract (OSTI)", "https://www.osti.gov/scitech/biblio/22458642"),
            ("abstract (McMaster University)", "https://experts.mcmaster.ca/display/publication277023")]
R_TSAO = [("Cochrane summary", "https://www.cochrane.org/evidence/CD003869_whole-brain-radiotherapy-treatment-multiple-brain-metastases")]
R_PATIL = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6483798")]
R_BRAIN = [("OncLive congress report", "https://www.onclive.com/view/icotinib-improves-intracranial-pfs-in-egfrmutant-nsclc-and-brain-mets")]
R_ROADS = [("ASCO Post, October 2026 (JCO paper)", "https://www.ascopost.com/articles/2026/10-october/tile-based-radiation-outperforms-postoperative-stereotactic-radiation-therapy-in-resected-brain-metastases/"),
           ("ASCO Post, June 2026 (ASCO abstract)", "https://www.ascopost.com/articles/2026/06-june/implanted-cesium-131-tiles-improve-local-control-and-survival-in-patients-with-resected-brain-metastases/")]
R_YEBOA = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12177721/")]
R_TAIWAN = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7992885")]
R_QUARTZ = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5082599")]
R_DUTCH = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7954103")]


# ---------------------------------------------------------------- SRS page
def srs():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>1-3 metastases:</b> in NCCTG N0574 (JAMA 2016), adding WBRT to SRS improved intracranial control but caused more cognitive deterioration at 3 months (91.7% vs 63.5%), with no difference in overall survival. A meta-analysis of individual patient data found a survival advantage for SRS alone in patients aged 50 or under.</li>
<li><b>Multiple metastases:</b> in a randomised phase III trial of 5-20 metastases (Aizer, JAMA 2026), stereotactic RT gave better symptom scores than hippocampal-avoidance WBRT with memantine, with similar survival but more new brain metastases. Smaller or unpublished trials of 4-15 metastases point the same way, and the non-randomised JLGK0901 study found SRS alone for 5-10 metastases non-inferior to 2-4.</li>
<li><b>Small cell lung cancer:</b> NRG CC009 (ASTRO 2026, congress report only) found no difference in neurocognitive failure between SRS and hippocampal-avoidance WBRT with memantine.</li>
<li><b>Fractionation:</b> the randomised trial of fractionated vs single-fraction SRS (Alliance A071801) is in resection cavities; see the """ + p("Surgery", "Surgery_+_SRS", "Surgery page") + """. ASTRO 2022 dose recommendations by size are in the orange box under SRS Fractionation.</li>
</ul>""")

    n0574_note = HTML("after:Radiosurgery_+/-_WBRT",
                      "<p>The NCCTG N0574 trial listed just below as an open trial has reported; its results are under Randomized below. Its primary endpoint became cognitive deterioration.</p>")

    n0574 = E("NCCTG N0574 (Alliance; 34 North American centres)", "SRS alone vs SRS + WBRT for 1-3 brain metastases", [
        "Randomised phase III, 213 adults (2002-2013) with 1-3 metastases, each under 3 cm: SRS alone 111, SRS + WBRT 102. SRS alone 24 Gy (under 2.0 cm) or 20 Gy (2.0-2.9 cm); with WBRT 22 Gy or 18 Gy. WBRT 30 Gy in 12 fractions. Neuropsychologists were blinded; patients and clinicians were not. NCT00377156.",
        "Brown PD, Jaeckle K, Ballman KV, et al. JAMA 2016;316(4):401-409. " + doi("10.1001/jama.2016.9839") + ", " + pm(27458945) + ". Median follow-up 7.2 months (11.6 months in evaluable patients).",
        ("Outcomes:", [
            "Primary: cognitive deterioration at 3 months 63.5% (40/63) with SRS alone vs 91.7% (44/48) with SRS + WBRT; difference -28.2% (90% CI -41.9 to -14.4), p<0.001. The analysis was in evaluable patients.",
            "Long-term survivors, cognitive deterioration at 12 months: 60% (6/10) vs 94.4% (17/18), p=0.04.",
            "Intracranial control at 3 months 75.3% (SRS alone) vs 93.7% (SRS + WBRT), p<0.001. Cumulative intracranial progression at 6 and 12 months 35.3% and 49.5% vs 11.6% and 15.0%. Time to intracranial failure HR 3.6 (95% CI 2.2-5.9), p<0.001, favouring WBRT.",
            "Overall survival median 10.4 vs 7.4 months, HR 1.02 (0.75-1.38), p=0.92.",
            "Quality of life (FACT-Br) mean change at 3 months -0.1 vs -12.0, difference 11.9 (4.8-19.0), p=0.001, favouring SRS alone. No difference in daily living (Barthel index, p=0.26).",
        ]),
        "Toxicity: CNS necrosis 4.5% (SRS alone) vs 2.9% (p=0.72); no significant difference in grade 3 or worse events.",
        "Conclusion: SRS alone caused less cognitive deterioration than SRS + WBRT, with no difference in overall survival despite worse intracranial control; the authors suggest SRS alone may be preferred for 1-3 metastases suitable for SRS.",
    ], read=R_N0574)

    sahgal = E("Individual patient data meta-analysis (Sahgal 2015)", "SRS alone vs SRS + WBRT for 1-4 metastases", [
        "Pooled patient data from 3 phase III trials, by the investigators of JROSG 99-1, EORTC 22952 and the MD Anderson trial (the abstract read did not name the trials): 389 patients, 364 eligible; 51% had SRS alone.",
        "Sahgal A, Aoyama H, Kocher M, et al. Int J Radiat Oncol Biol Phys 2015;91(4):710-717. " + doi("10.1016/j.ijrobp.2014.10.024") + ".",
        "Age changed the effect on survival (interaction p=0.04). At age 50 or under, SRS alone was linked to longer survival: HR 0.46 (95% CI 0.24-0.90) at age 35, 0.58 (0.35-0.95) at 45 and 0.64 (0.42-0.99) at 50. No difference in older patients.",
        "Distant brain failure was similar between arms at 50 or under; over 50, WBRT lowered it (age interaction p=0.043). Local control was better with WBRT at all ages. Patients with a single metastasis did better than those with 2-4.",
        "Conclusion: in patients aged 50 or under, SRS alone may be preferred: survival was favoured and omitting WBRT did not raise distant brain relapse.",
    ], read=R_SAHGAL, tags=["Meta-analysis", "Abstract read only"])

    patil = E("Cochrane review (Patil 2017)", "WBRT alone vs WBRT + SRS", [
        "4 randomised trials eligible, 2 pooled (RTOG 9508 and Kondziolka 1999; 358 patients). Patil CG, Pricola K, Sarmiento JM, et al. Cochrane Database Syst Rev 2017;(9):CD006121. " + doi("10.1002/14651858.CD006121.pub4") + ". The review was declared stable in 2020.",
        "Overall survival HR 0.82 (95% CI 0.65-1.02), no significant difference. Local control better with the SRS boost, HR 0.27 (0.14-0.52). From single trials: KPS RR 0.78 (0.61-1.00) and steroid use RR 0.64 (0.42-0.97), both favouring the SRS boost. Neurocognition was not assessed. Toxicity was not increased by SRS.",
        "Conclusion: adding SRS to WBRT improves local control, function and steroid need, with no overall survival benefit; subgroup analyses of single trials showed a survival benefit with a single metastasis and in RPA class I. Risk of bias was unclear.",
    ], read=R_PATIL, tags=["Meta-analysis"])

    aizer = E("Dana-Farber/Brigham and 3 other US centres (Aizer 2026)", "stereotactic RT vs hippocampal-avoidance WBRT with memantine for 5-20 metastases", [
        "Randomised, open-label phase III, 196 patients (98 per arm), 2017-2024. 5-20 metastases (median 14), no earlier brain RT; 25% had had a resection. HA-WBRT 30 Gy in 10 fractions with memantine. The stereotactic dose schedule was not read. NCT03075072.",
        "Aizer AA, Shin K, Catalano PJ, et al. JAMA 2026;335(13):1127-1136. " + doi("10.1001/jama.2026.0076") + ". Median follow-up was not read.",
        ("Outcomes:", [
            "Primary: change in the MDASI-BT symptom score from baseline to 6 months -0.32 (stereotactic) vs +0.74 (HA-WBRT); difference -1.06 (95% CI -1.54 to -0.58), p<0.001, larger than the pre-set meaningful difference of 0.98. Only 83 of 196 patients (42%) completed the 6-month assessment.",
            "Overall survival median 8.3 vs 8.5 months (p=0.30); neurological death at 1 year 9.4% vs 8.5% (p=0.35).",
            "At 1 year, new brain metastases 45.4% vs 24.2% (p=0.003) and local recurrence 3.2% vs 39.5% (p<0.001). About 9% of patients in the stereotactic arm later needed WBRT (ASCO Post).",
            "Daily function (Barthel index) better with stereotactic RT at 4 and 12 months (p=0.02 each); KPS better at every time point from 2 to 12 months; several cognitive tests favoured stereotactic RT and none favoured HA-WBRT.",
        ]),
        "Toxicity: related grade 3-5 events 12% vs 13%; fatigue (grade 1-3) 28% vs 44%; radiation necrosis on imaging at 1 year 14.8% vs 1.1% (p=0.001).",
        "Conclusion: for 5-20 metastases, the results support stereotactic RT over HA-WBRT for symptoms and daily function. Limits: investigators were not blinded, and mortality and missing data were high.",
    ], read=R_AIZER, tags=["Abstract and journal reports read; paper not opened"])

    li = E("MD Anderson (Li 2020)", "SRS vs WBRT for 4-15 untreated non-melanoma metastases", [
        "Randomised phase III, closed early with 72 of 100 planned patients. SRS 15-24 Gy in one fraction vs WBRT 30 Gy in 10 fractions; memantine was encouraged and about two-thirds of the WBRT arm took it. NCI-2014-02058.",
        "Li J, et al. ASTRO 2020 Annual Meeting, abstract 41. No journal paper was found. Median follow-up was not read.",
        "Memory (HVLT) change at 4 months +0.21 (SRS) vs -0.74 (WBRT), p=0.041 (also better at 1 and 6 months); meaningful composite cognitive decline at 4 months 6% vs 50% (p=0.018). Local control 95% vs 87%; distant brain control 60% vs 80% (median time to distant failure 6.3 vs 10.5 months). Median overall survival 7.8 vs 8.9 months. Time to systemic therapy 1.7 vs 4.1 weeks (p=0.001).",
        "Toxicity: grade 3 or worse 8% vs 15%.",
        "Conclusion: SRS preserved cognition better, with similar survival; longer follow-up is needed.",
    ], read=R_LI, tags=["Congress report only", "Closed early"])

    dutch = E("Dutch multicentre trial (Hartgerink 2021)", "WBRT 20 Gy in 5 fractions vs SRS for 4-10 metastases", [
        "Randomised phase III, closed early for poor accrual: 29 of 230 planned patients (SRS 15, WBRT 14). KPS 70 or more, total GTV up to 30 cm3. SRS 16-24 Gy in one fraction or 24 Gy in 3. NCT02353000.",
        "Hartgerink D, Bruynzeel A, Eekers D, et al. Neurooncol Adv 2021;3(1):vdab021. " + doi("10.1093/noajnl/vdab021") + ", " + pm(33738451) + ".",
        "Quality of life (EQ-5D) change at 3 months -0.06 (SRS) vs -0.19 (WBRT), p=0.23. 1-year overall survival 57% vs 31% (p=0.52); 1-year brain salvage-free survival 50% vs 78% (p=0.22). Grade 2 hair loss in 6 WBRT patients and none after SRS.",
        "Conclusion: too small to show differences.",
    ], read=R_DUTCH, tags=["Closed early"])

    jlgk = E("JLGK0901 (Japan Leksell Gamma Knife Society, 23 centres)", "SRS alone for 1, 2-4 and 5-10 metastases", [
        "Prospective observational study, 1194 patients: 1 tumour 455, 2-4 tumours 531, 5-10 tumours 208. 22 Gy to tumours under 4 mL, 20 Gy for 4-10 mL. Tested whether results with 5-10 tumours were non-inferior to 2-4.",
        "Yamamoto M, Serizawa T, Shuto T, et al. Lancet Oncol 2014. " + pm(24621620) + ". Median follow-up was not read.",
        "Median overall survival 13.9 months (1 tumour), 10.8 months (2-4) and 10.8 months (5-10); 5-10 vs 2-4 HR 0.97 (95% CI 0.81-1.18), non-inferiority p<0.0001. Grade 3-4 events 2-3% in each group.",
        "Conclusion: SRS alone for 5-10 metastases was non-inferior to 2-4, and may be an alternative to WBRT for up to 10 metastases.",
    ], read=R_JLGK, tags=["Not randomised", "Abstract read only"])

    cc009 = E("NRG Oncology CC009 (42 US and Canadian centres)", "SRS vs HA-WBRT with memantine for brain metastases from small cell lung cancer", [
        "Randomised phase III; 151 patients randomised (SRS 75, HA-WBRT 76), 2021-2026. KPS 70 or more, no earlier brain RT, all metastases at least 5 mm from the hippocampi, largest up to 4 cm, total volume up to 30 cm3; median 2 metastases (up to 26). SRS in one or more fractions at the physician's choice (dose not read); HA-WBRT 30 Gy in 10 fractions; memantine recommended for 6 months. 15 patients (9.9%) did not receive the assigned treatment. NCT04804644.",
        "Rusthoven CG, Paulus R, Gondi V, et al. ASTRO 2026 Annual Meeting, abstract LBA 02 (plenary, September 2026). No journal paper seen. Median follow-up 9.5 months.",
        ("Outcomes:", [
            "Primary: time to neurocognitive failure did not differ; failure at 6 months 61.7% (SRS) vs 59.2% (p=0.66). Reports differ on the hazard ratio: adjusted HR 0.83 (95% CI 0.53-1.28), p=0.39, in the ASTRO meeting report, and multivariable HR 0.90, p=0.63, in the November ASCO Post report.",
            "Overall survival (secondary endpoint): median 17.4 vs 8.6 months; 1-year 58.9% vs 40.8%; 2-year 31.1% vs 18.5%. Adjusted HR 0.60 (0.39-0.91), p=0.016, in the ASTRO report; the November ASCO Post report gives HR 0.52, p=0.0034.",
            "Intracranial failure at 12 months 27.9% vs 12.6% (p=0.0034), not significant on multivariable analysis. Local failure at 1 year 15.3% vs 12.6% (p=0.13). At 2 years, leptomeningeal disease 3.8% vs 0% (p=0.19) and neurological death 11.5% vs 20.6% (p=0.36).",
        ]),
        "Toxicity: grade 3-4 treatment-related events 8.7% vs 14.9% (p=0.26); fatigue 18.8% vs 35.8%.",
        "Conclusion: SRS did not improve neurocognitive outcome over HA-WBRT with memantine, but is a reasonable option for selected patients with small cell lung cancer; the survival difference is a secondary finding to be read with caution.",
    ], read=R_CC009, tags=["Congress report only", "Early results only"])

    frac_xref = S("after:SRS_Fractionation", "Randomised evidence", [
        X("Alliance A071801", "fractionated SRS (27 Gy in 3 or 30 Gy in 5) to the resection cavity gave better 1-year surgical bed control than single-fraction SRS (87% vs 81%, p=0.046).",
          p("Surgery", "Surgery_+_SRS", "Surgery page"), tags=["Congress report only"]),
        "<li>No randomised trial of single vs fractionated SRS for intact large metastases was found in December 2026.</li>",
    ])

    astro_dose = G("after:SRS_Fractionation", "ASTRO 2022: SRS dose by size of intact metastasis", [
        ("Under 2 cm", "Single-fraction SRS 20-24 Gy; if fractionated, 27 Gy in 3 or 30 Gy in 5 fractions.", "Strong; moderate-quality evidence"),
        ("2 cm to under 3 cm", "Single fraction 18 Gy, or 27 Gy in 3 or 30 Gy in 5 fractions.", "Conditional; low-quality evidence"),
        ("3 cm to 4 cm", "Fractionated SRS; if a single fraction is used, up to 15 Gy. Discuss with a neurosurgeon if there is mass effect.", "Conditional; low-quality evidence"),
        ("Over 4 cm", "Surgery; if not feasible, fractionated SRS is preferred. SRS for tumours over 6 cm is discouraged.", "Conditional; low-quality evidence"),
        ("Normal brain", "For single-fraction SRS, keep V12Gy (brain including the target) at 10 cc or less.", "Conditional; low-quality evidence"),
    ], "From: Gondi V, Bauman G, Bradfield L, et al. Radiation therapy for brain metastases: an ASTRO clinical practice guideline. Pract Radiat Oncol 2022 ("
       + pm(35534352) + "; grading read in the " + a("https://guidelinecentral.com/guideline/1711303", "Guideline Central summary") + ", full paper not opened). The other ASTRO recommendations are on the "
       + p("Guidelines", "", "Guidelines page") + ". Summarised in NeoRO's words.")

    guide_ptr = HTML("after:Guidelines", "<p>Newer guidelines (ASTRO 2022, ASCO-SNO-ASTRO 2022 and EANO-ESMO 2021) are summarised on the "
                     + p("Guidelines", "", "Guidelines page") + ". All three recommend SRS rather than WBRT for up to 4 metastases in suitable patients.</p>")

    write(BM + "SRS",
          "Brain metastases, SRS: NCCTG N0574 results, Sahgal individual-patient meta-analysis, Cochrane 2017 (WBRT +/- SRS), Aizer JAMA 2026 (5-20 metastases), MD Anderson 4-15 (congress), Dutch 4-10, JLGK0901, NRG CC009 (SCLC, congress); ASTRO 2022 dose-by-size recommendations",
          D, [top, n0574_note,
              S("after:Randomized_2", "SRS with or without WBRT: newer evidence", [n0574, sahgal]),
              S("after:Randomized", "WBRT with or without an SRS boost: meta-analysis", [patil]),
              S("after:For_4_or_more_metastases", "SRS vs WBRT for multiple metastases: randomised trials", [aizer, li, dutch],
                intro="Hippocampal-avoidance WBRT itself is covered on the " + p("WBRT", "Overview", "WBRT page") + "."),
              S("after:For_4_or_more_metastases", "SRS for 5-10 metastases: prospective observational study", [jlgk]),
              S("after:For_4_or_more_metastases", "Small cell lung cancer: SRS vs hippocampal-avoidance WBRT", [cc009]),
              frac_xref, astro_dose, guide_ptr])


# ---------------------------------------------------------------- Surgery page
def surgery():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Cavity SRS instead of WBRT:</b> two randomised trials published in 2017 showed that cavity SRS lowers local recurrence compared with observation (MD Anderson) and preserves cognition better than WBRT with no difference in survival, at the cost of more intracranial relapse (N107C/CEC.3). JCOG0504 found salvage SRS non-inferior to WBRT for survival.</li>
<li><b>Fractionating cavity SRS:</b> Alliance A071801 (ASTRO 2026, congress report only) found better surgical bed control with 27 Gy in 3 or 30 Gy in 5 fractions than with single-fraction SRS.</li>
<li><b>Timing and brachytherapy:</b> pre-operative SRT looked as safe as post-operative SRT in an early MD Anderson analysis; caesium-131 tile brachytherapy at surgery (ROADS, J Clin Oncol 2026) gave fewer surgical bed recurrences than post-operative SRT.</li>
</ul>""")

    jcog = E("JCOG0504 (Japan Clinical Oncology Group)", "post-operative WBRT vs salvage SRS after resection of up to 4 metastases", [
        "Randomised non-inferiority phase III, 271 patients (WBRT 137, salvage SRS 134), 2006-2014; age 20-79, up to 4 metastases resected, only one over 3 cm. In the SRS arm, residual unresected lesions and later new lesions were treated with SRS. The WBRT dose and SRS details were not read. Primary endpoint overall survival. NCT00280475.",
        "Kayama T, et al. J Clin Oncol 2018. " + pm(29924704) + ". Median follow-up was not read.",
        "Median overall survival 15.6 months in both arms; HR 1.05 (90% CI 0.83-1.33), non-inferiority p=0.027. Intracranial PFS 10.4 months (WBRT) vs 4.0 months (salvage SRS). MMSE and performance status at 12 months were similar.",
        "Toxicity: grade 2-4 cognitive dysfunction after day 91 16.4% (WBRT) vs 7.7% (salvage SRS), p=0.048.",
        "Conclusion: salvage SRS was non-inferior to WBRT for overall survival after resection of up to 4 metastases.",
    ], read=R_JCOG, tags=["Abstract read only"])

    mahajan = E("MD Anderson (Mahajan 2017)", "cavity SRS vs observation after complete resection of 1-3 metastases", [
        "Randomised phase III, single centre, not blinded. 132 randomised, 128 analysed (observation 65, SRS 63). KPS 70 or more, cavity up to 4 cm, SRS within 30 days. Single-fraction Gamma Knife to the cavity plus 1 mm: 16 Gy (up to 10 cc), 14 Gy (10.1-15 cc), 12 Gy (over 15 cc); median cavity 8.9 cc. NCT00950001.",
        "Mahajan A, Ahmed S, McAleer MF, et al. Lancet Oncol 2017;18(8):1040-1048. " + doi("10.1016/S1470-2045(17)30414-X") + ", " + pm(28687375) + ". Median follow-up 11.1 months.",
        "Primary: 12-month freedom from local recurrence 43% (95% CI 31-59) with observation vs 72% (60-87) with SRS; HR 0.46 (0.24-0.88), p=0.015.",
        "12-month freedom from distant brain metastases 33% vs 42% (p=0.35); 12-month leptomeningeal disease 16% vs 28% (p=0.46); overall survival median 18 vs 17 months, HR 1.29 (0.84-1.98), p=0.24.",
        "Toxicity: no adverse events attributed to SRS and no radiation necrosis on imaging in the SRS arm.",
        "Conclusion: cavity SRS lowers local recurrence compared with observation and is an alternative to WBRT after resection of 1-3 metastases.",
    ], read=R_MAHAJAN)

    n107c = E("NCCTG N107C/CCTG CEC.3 (48 US and Canadian centres)", "post-operative cavity SRS vs WBRT", [
        "Randomised phase III, 194 adults (SRS 98, WBRT 96). One resected metastasis with a cavity under 5.0 cm; up to 3 unresected metastases under 3 cm allowed, treated with SRS. Cavity SRS dose by volume, from 20 Gy (under 4.2 mL) to 12 Gy (30 mL or more), the same scale as in the ASTRO box below. WBRT 30 Gy in 10 or 37.5 Gy in 15 fractions. NCT01372774.",
        "Brown PD, Ballman KV, Cerhan JH, et al. Lancet Oncol 2017;18(8):1049-1060. " + doi("10.1016/S1470-2045(17)30441-2") + ", " + pm(28687377) + ". Median follow-up 11.1 months.",
        ("Outcomes:", [
            "Co-primary: cognitive-deterioration-free survival median 3.7 months (SRS) vs 3.0 months (WBRT), HR 0.47 (95% CI 0.35-0.63), p<0.0001; overall survival median 12.2 vs 11.6 months, HR 1.07 (0.76-1.50), p=0.70.",
            "Cognitive deterioration at 6 months 52% vs 85% (p=0.00031).",
            "Surgical bed control 80.4% vs 87.1% at 6 months and 61% vs 81% at 12 months. Time to intracranial progression median 6.4 vs 27.5 months, HR 2.45 (1.62-3.72), p<0.0001. No difference in leptomeningeal disease.",
            "Functional independence lasted longer with SRS, HR 0.56 (0.32-0.96), p=0.034.",
        ]),
        "Toxicity: grade 3 or worse (any cause) 39% vs 40%; treatment-related 12% vs 18%; hearing impairment 3% vs 9%; grade 2 or worse CNS necrosis 4% after SRS vs 0%. No treatment-related deaths.",
        "Conclusion: cavity SRS should be considered one of the standards of care, as a less toxic alternative to WBRT: better cognition and no survival difference, but worse intracranial control.",
    ], read=R_N107C)

    a071801 = E("Alliance A071801 (USA)", "single-fraction vs fractionated SRS to the resection cavity", [
        "Randomised phase III, 242 patients (2019-2022) with 1-4 metastases and one resected lesion of 2 cm or more (cavity under 5 cm). Single-fraction SRS 12-20 Gy by volume vs fractionated SRS 27 Gy in 3 fractions (targets under 30 cc) or 30 Gy in 5 (over 30 cc); 91% of the fractionated arm had 3 fractions. Median cavity 14.8 cc vs 16.5 cc. NCT04114981.",
        "Brown PD, Ballman KV, Aizer AA, et al. ASTRO 2026 Annual Meeting, abstract LBA 01 (plenary, September 2026). No journal paper seen. Median follow-up about 4 years.",
        "Primary: 1-year surgical bed control 87% (fractionated) vs 81% (single fraction), p=0.046. The ASCO Post report gives HR 0.53; no confidence interval was reported.",
        "Failure of treated unresected metastases 4% vs 11% (p=0.063); freedom from salvage WBRT at 1 year 94% vs 84% (p=0.06).",
        "Overall survival (secondary endpoint) was longer with fractionated SRS, but reports differ slightly: median 29 vs 20 months, HR 0.69, p=0.035 (ASTRO meeting report); 28.6 vs 20.2 months, adjusted HR 0.66, p=0.02 (ASCO Post). No confidence intervals were reported.",
        "Toxicity: radiation necrosis (any grade) 14% vs 10%; cerebral oedema 8% vs 9%; overall toxicity similar.",
        "Conclusion: fractionated cavity SRS improved surgical bed control over single-fraction SRS without a clear rise in toxicity; the survival difference was unexpected and is hypothesis-generating. A commentary noted that single-fraction SRS remains reasonable for smaller cavities.",
    ], read=R_A071801, tags=["Congress report only"])

    yeboa = E("MD Anderson (Yeboa 2025)", "pre-operative vs post-operative stereotactic RT", [
        "Randomised phase III, single centre; preliminary analysis of 103 patients (pre-operative 51, post-operative 52), of whom 83 completed both RT and surgery. Pre-operative SRT in 1-5 fractions then resection within about a month, vs resection then SRT within 30 days. Commonest doses to the resected target: 17-19 Gy in one fraction (29%) or 24-27 Gy in 3 fractions (51.6%). The primary endpoint (1-year freedom from leptomeningeal disease) has not been reported.",
        "Yeboa DN, Li J, Lin R, et al. JAMA Oncol 2025;11(8):890-899. " + doi("10.1001/jamaoncol.2025.1770") + ", " + pm(40531511) + ".",
        "Events within 30 days of surgery 48.9% (22/45) pre-operative vs 44.7% (17/38) post-operative, p=0.87. Both treatments completed 88% vs 73% (p=0.09); median time from randomisation to completing both 10 vs 32.5 days (p<0.001). No radiation necrosis within 30 days in either arm.",
        "Conclusion: pre-operative SRT had similar 30-day safety and let brain-directed treatment finish sooner; efficacy results are awaited. Other phase III trials of pre- vs post-operative SRS (for example NRG BN012) had not reported by December 2026.",
    ], read=R_YEBOA, tags=["Early results only"])

    cavity_dose = G("after:Surgery_+_SRS", "ASTRO 2022: single-fraction cavity SRS dose by volume", [
        ("Cavity dose", "20 Gy under 4.2 cc; 18 Gy 4.2 to under 8.0 cc; 17 Gy 8.0 to under 14.4 cc; 15 Gy 14.4 to under 20.0 cc; 14 Gy 20.0 to under 30.0 cc; 12 Gy at 30 cc or more (maximum diameter under 5 cm).", "Not graded"),
        ("Graded recommendations", "RT after resection, SRS rather than WBRT with limited other metastases, and pre-operative SRS as an alternative: see the " + p("Guidelines", "", "Guidelines page") + ".", ""),
    ], "From: Gondi V, Bauman G, Bradfield L, et al. Radiation therapy for brain metastases: an ASTRO clinical practice guideline. Pract Radiat Oncol 2022 ("
       + pm(35534352) + "; read in the " + a("https://guidelinecentral.com/guideline/1711303", "Guideline Central summary") + "). Summarised in NeoRO's words.")

    roads = E("ROADS (32 US centres)", "caesium-131 collagen tile brachytherapy at surgery vs post-operative cavity SRT", [
        "Randomised, open-label phase III (non-inferiority, then superiority); 230 randomised, 204 in the modified intention-to-treat analysis (tiles 103, SRT 101). Newly diagnosed metastasis of 2.0-7.0 cm needing resection, plus up to 5 other metastases. Tiles were placed in the cavity after pathology was confirmed during surgery; cavity SRT was given in 1, 3 or 5 fractions about 3 weeks after surgery. Doses were not read. Funded by the tile maker (GT Medical Technologies). NCT04365374.",
        "Weinberg JS, ..., Beckham TH, et al. J Clin Oncol 2026 (" + doi("10.1200/JCO-26-01894") + "); first presented at ASCO 2026, abstract LBA2000. Median follow-up 12.9 months.",
        ("Outcomes:", [
            "Surgical bed recurrences 1 (tiles) vs 12 (SRT); time to surgical bed recurrence HR 0.06 (95% CI 0.01-0.46), p=0.007; 12-month cumulative incidence 1.3% vs 15.4%.",
            "Surgical-bed-recurrence-free survival median not reached vs 10.9 months, HR 0.48 (0.30-0.76), p=0.002; both non-inferiority and superiority were met.",
            "Overall survival median 42.5 vs 17.6 months, HR 0.59 (0.37-0.96), p=0.032; 2-year overall survival 61.7% vs 35.7% (ASCO abstract report).",
        ]),
        "Toxicity: radiation necrosis at 12 months 5.3% vs 5.7%; treatment-related grade 3 or worse 20.0% vs 21.7% (18.1% vs 19.3% in the ASCO abstract report). No differences in quality of life, function or cognition; leptomeningeal disease similar.",
        "Conclusion: tile brachytherapy at resection improved surgical bed control over post-operative SRT; the survival finding needs confirmation.",
    ], read=R_ROADS, tags=["Read in journal reports; paper not opened"])

    write(BM + "Surgery",
          "Brain metastases, surgery: N107C/CEC.3 and MD Anderson cavity SRS trials (2017), JCOG0504 (salvage SRS vs WBRT), Alliance A071801 (fractionated cavity SRS, congress), MD Anderson pre- vs post-operative SRT (early results), ROADS caesium-131 tiles; ASTRO 2022 cavity dose table",
          D, [top,
              S("after:Surgery_+/-_WBRT", "Post-operative WBRT vs salvage SRS", [jcog]),
              S("after:Surgery_+_SRS", "Randomised trials of cavity radiosurgery", [mahajan, n107c, a071801, yeboa],
                intro="The two randomised trials published in 2017, mentioned in the bare line below, are summarised first."),
              cavity_dose,
              S("after:Brachytherapy", "Randomised trial of brachytherapy at surgery", [roads])])


# ---------------------------------------------------------------- WBRT page
def wbrt():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Hippocampal avoidance with memantine:</b> NRG CC001 (J Clin Oncol 2020) found that sparing the hippocampi during WBRT, with memantine, delayed cognitive failure without worse control or survival.</li>
<li><b>Dose:</b> a 2018 Cochrane review of 54 trials found no gain from doses above 30 Gy in 10 fractions and worse survival with lower doses.</li>
<li><b>WBRT is used less:</b> for limited metastases SRS alone, and after resection cavity SRS, are now preferred in guidelines (see the """ + p("SRS", "", "SRS") + " and " + p("Surgery", "", "Surgery") + """ pages). In QUARTZ, WBRT added little for NSCLC patients unsuitable for surgery or SRS.</li>
<li><b>Targeted therapy:</b> in EGFR-mutant NSCLC with 3 or more metastases, icotinib gave longer intracranial PFS than WBRT with chemotherapy (BRAIN trial, congress report).</li>
</ul>""")

    cc001 = E("NRG Oncology CC001 (112 US and Canadian centres)", "hippocampal-avoidance WBRT + memantine vs WBRT + memantine", [
        "Randomised phase III, 518 patients (2015-2018). KPS 70 or more, metastases more than 5 mm from the hippocampi; earlier resection or SRS allowed; no earlier WBRT or leptomeningeal disease. Both arms 30 Gy in 10 fractions; hippocampal avoidance by IMRT with a 5 mm avoidance region. Memantine built up to 10 mg twice daily by week 4 and continued to week 24. NCT02360215.",
        "Brown PD, Gondi V, Pugh S, et al. J Clin Oncol 2020;38(10):1019-1029. " + doi("10.1200/JCO.19.02767") + ", " + pm(32058845) + ". Median follow-up 7.9 months (patients alive).",
        ("Outcomes:", [
            "Primary: time to cognitive failure, adjusted HR 0.74 (95% CI 0.58-0.95), p=0.02, favouring hippocampal avoidance.",
            "Deterioration in executive function (TMT-B) at 4 months 23.3% vs 40.4% (p=0.01); in learning (HVLT-R total recall) at 6 months 11.5% vs 24.7% (p=0.049); in delayed recognition at 6 months 16.4% vs 33.3% (p=0.02).",
            "Overall survival median 6.3 vs 7.6 months, HR 1.13 (0.90-1.41), p=0.31; intracranial PFS median 5.0 vs 5.3 months, HR 1.14 (0.93-1.41), p=0.21.",
            "At 6 months patients reported less fatigue, less difficulty remembering and less difficulty speaking with hippocampal avoidance.",
        ]),
        "Toxicity: grade 3 or worse 61.7% vs 58.8% (p=0.53); treatment-related 20.3% vs 19.4% (p=0.83). Relapses in the hippocampal region 11 vs 16 patients.",
        "Conclusion: hippocampal avoidance with memantine better preserves cognition and patient-reported symptoms, with no difference in intracranial PFS, survival or toxicity; the authors consider it a standard of care for patients with good performance status and no metastases in the avoidance region.",
    ], read=R_CC001)

    taiwan = E("National Taiwan University (Yang 2021)", "hippocampal-avoidance WBRT vs conventional WBRT, both without memantine", [
        "Randomised phase II, single centre, assessor-blinded; 70 randomised, 65 evaluable (33 vs 32). Both arms 30 Gy in 10 fractions by VMAT. NCT02393131.",
        "Yang WC, Chen YF, Yang CC, et al. Neuro Oncol 2021;23(3):478-486. " + doi("10.1093/neuonc/noaa193") + ", " + pm(32789503) + ".",
        "Primary endpoint not met: delayed recall change at 4 months -8.8% vs +3.8%, p=0.31. At 6 months hippocampal avoidance was better for recognition-discrimination (mean difference 1.78, p=0.019) and memory score (4.38, p=0.020). Overall survival median 13.3 vs 15.0 months, HR 1.32, p=0.355; brain PFS HR 1.17, p=0.557.",
        "Conclusion: without memantine, hippocampal avoidance preserved memory at 6 months (a secondary finding), but not verbal fluency or executive function, and did not affect survival or intracranial control.",
    ], read=R_TAIWAN, tags=["Randomised phase II"])

    cc003 = E("NRG Oncology CC003 (prophylactic cranial irradiation, cross-reference)", "hippocampal-avoidance PCI vs standard PCI in small cell lung cancer", [
        "Randomised phase II/III, 393 patients without brain metastases. Gondi V, Pugh SL, Mehta MP, et al. J Clin Oncol 2025. " + doi("10.1200/JCO-25-00221") + ", " + pm(40789106) + ". The PCI dose was not read. This trial belongs to the lung cancer chapter and is noted here only for the technique.",
        "12-month intracranial relapse 14.7% vs 14.8% (non-inferior). Primary memory endpoint not met (delayed recall failure at 6 months 25.5% vs 30.0%, p=0.28), but failure on any cognitive test was less likely with hippocampal avoidance (adjusted HR 0.78, 95% CI 0.61-0.99). Overall survival HR 0.88 (0.67-1.14).",
    ], read=R_CC003, tags=["Randomised phase II/III", "Read in journal reports; paper not opened"])

    ha_box = S("after:Overview", "Hippocampal avoidance and memantine", [cc001, taiwan, cc003,
        X("Aizer 2026", "for 5-20 metastases, stereotactic RT gave better symptom scores than hippocampal-avoidance WBRT with memantine, with similar survival.",
          p("SRS", "For_4_or_more_metastases", "SRS page")),
        X("NRG CC009", "for small cell lung cancer, SRS and hippocampal-avoidance WBRT with memantine gave similar rates of neurocognitive failure.",
          p("SRS", "For_4_or_more_metastases", "SRS page"), tags=["Congress report only"]),
    ], intro="The earlier memantine trial, RTOG 0614, is on the " + p("Overview", "Cognitive_function", "Overview page") + ".")

    quartz = E("QUARTZ (MRC; UK and Australia): figures not given above", "dexamethasone and supportive care with vs without WBRT, NSCLC unsuitable for surgery or SRS", [
        "538 patients (269 per arm). WBRT was 20 Gy in 5 daily fractions (the entry above says 20/4). Mulvenna P, et al. Lancet 2016;388(10055):2004-2014. " + doi("10.1016/S0140-6736(16)30825-X") + ", " + pm(27604504) + ".",
        "Quality-adjusted life years 46.4 vs 41.7 days; difference 4.7 days (two-sided 90% CI -12.7 to 3.3).",
        "Overall survival HR 1.06 (95% CI 0.90-1.26), p=0.81; median 9.2 weeks with WBRT vs 8.5 weeks without.",
        "Age changed the effect (interaction p=0.0062), with a possible survival benefit from WBRT in younger patients, especially under 60. Interaction with KPS p=0.096 and with GPA p=0.26; the authors suggest WBRT may have a role at GPA 2.5 or more.",
        "Moderate or severe effects at 4 weeks (WBRT vs none): drowsiness 42% vs 28% (p=0.015), hair loss 34% vs 1%, nausea 10% vs 2%. Serious adverse events 33% vs 30%.",
    ], read=R_QUARTZ)

    tsao = E("Cochrane review (Tsao 2018)", "WBRT for newly diagnosed multiple brain metastases", [
        "54 trials (45 full reports), 11,898 participants, searches to May 2017. Tsao MN, Xu W, Wong RKS, et al. Cochrane Database Syst Rev 2018;(1):CD003869. " + doi("10.1002/14651858.CD003869.pub4") + ".",
        ("Findings:", [
            "Lower biological dose than 30 Gy in 10 fractions: worse overall survival (HR 1.21, 95% CI 1.04-1.40) and less neurological improvement (HR 1.74, 1.06-2.84), both favouring 30 Gy in 10.",
            "Higher biological dose: no gain in overall survival (HR 0.97, 0.83-1.12) or neurological improvement (HR 1.14, 0.92-1.42).",
            "Radiosensitisers with WBRT: no survival gain (HR 1.05, 0.99-1.12) and no better response (OR 0.84, 0.63-1.11).",
            "WBRT + SRS boost vs WBRT: overall survival HR 0.61 (0.27-1.39), p=0.24; better 1-year brain control (HR 0.39, 0.25-0.60).",
            "SRS alone vs SRS + WBRT: adding WBRT improved local (HR 2.73, 1.87-3.99) and distant (HR 2.34, 1.73-3.18) brain control without changing survival (HR 1.00, 0.80-1.25); two trials found worse cognition and one worse quality of life with WBRT.",
        ]),
        "Conclusion: doses above 30 Gy in 10 fractions give no benefit and lower doses are worse; selected NSCLC patients may lose no survival if WBRT is left out; radiosensitisers, chemotherapy and targeted drugs with WBRT remain experimental.",
    ], read=R_TSAO, tags=["Meta-analysis"])

    brain = E("BRAIN / CTONG 1201 (17 Chinese centres)", "icotinib vs WBRT + chemotherapy for EGFR-mutant NSCLC with 3 or more brain metastases", [
        "Randomised phase III, 176 patients (2012-2015). Icotinib 125 mg three times daily (85) vs WBRT 30 Gy in 10 fractions with 4-6 cycles of doublet chemotherapy (91); crossover allowed. NCT01724801.",
        "Reported at the IASLC World Conference on Lung Cancer 2016 (abstract PR03.03). The journal paper was not opened.",
        "Intracranial PFS 10.0 vs 4.8 months, HR 0.56 (95% CI 0.36-0.90), p=0.014; PFS 6.8 vs 3.4 months, HR 0.44 (0.31-0.63), p<0.001; intracranial response 67.1% vs 40.9%. Overall survival 18.0 vs 20.5 months, HR 0.93, p=0.734.",
        "Toxicity: grade 3 or worse 8.2% vs 26.2%.",
        "Conclusion: icotinib gave longer intracranial PFS with fewer severe side effects than WBRT with chemotherapy, with no survival difference; Chinese patients only.",
    ], read=R_BRAIN, tags=["Congress report only"])

    write(BM + "WBRT",
          "Brain metastases, WBRT: NRG CC001 (hippocampal avoidance + memantine), Taiwan HA-WBRT phase II, NRG CC003 cross-reference, QUARTZ survival figures, Cochrane 2018 dose review, BRAIN/CTONG 1201 (icotinib vs WBRT, congress)",
          D, [top, ha_box,
              S("after:Steroids_+/-_RT", "", [quartz]),
              S("after:Dose_and_fractionation_studies", "Dose: systematic review", [tsao]),
              S("after:Chemo-RT", "Targeted therapy instead of WBRT", [brain])])


# ---------------------------------------------------------------- Overview page
def overview():
    box = S("after:Cognitive_function", "Newer trials on cognition (full entries on other pages)", [
        X("NRG CC001", "adding hippocampal avoidance to WBRT with memantine delayed cognitive failure (adjusted HR 0.74, 95% CI 0.58-0.95) with no loss of control or survival.",
          p("WBRT", "Overview", "WBRT page")),
        X("NCCTG N0574", "for 1-3 metastases, SRS alone caused less cognitive deterioration at 3 months than SRS + WBRT (63.5% vs 91.7%).",
          p("SRS", "Randomized_2", "SRS page")),
        X("N107C/CEC.3", "after resection, cavity SRS gave longer cognitive-deterioration-free survival than WBRT (HR 0.47, 0.35-0.63).",
          p("Surgery", "Surgery_+_SRS", "Surgery page")),
        X("Aizer 2026", "for 5-20 metastases, stereotactic RT gave better symptom scores and daily function than hippocampal-avoidance WBRT with memantine.",
          p("SRS", "For_4_or_more_metastases", "SRS page")),
    ], intro="The ASTRO and ASCO-SNO-ASTRO guidelines (2022) recommend memantine and hippocampal avoidance when WBRT is given to suitable patients; see the " + p("Guidelines", "", "Guidelines page") + ".")
    write(BM + "Overview",
          "Brain metastases, overview: cross-references to NRG CC001, N0574, N107C/CEC.3 and Aizer 2026 under Cognitive function",
          D, [box])


# ---------------------------------------------------------------- Randomized page
def randomized():
    top = HTML("top", "<h3>Where the evidence stands now (December 2026)</h3><p>The trials below are mostly from before 2013. Newer randomised trials and meta-analyses have full entries on the topic pages ("
               + p("SRS", "", "SRS") + ", " + p("Surgery", "", "Surgery") + ", " + p("WBRT", "", "WBRT") + "); a one-line summary of each is placed under the matching heading below. "
               "In short: SRS alone is preferred to SRS + WBRT for limited metastases because it spares cognition without shortening survival; guidelines now recommend cavity SRS rather than WBRT after resection; and when WBRT is used, hippocampal avoidance with memantine protects cognition.</p>")
    steroids = S("after:Steroids_+/-_WBRT", "Newer trial", [
        X("QUARTZ (Lancet 2016)", "in NSCLC unsuitable for surgery or SRS, adding WBRT 20 Gy in 5 fractions to dexamethasone and supportive care gave no meaningful gain in quality-adjusted life (46.4 vs 41.7 days) or survival (HR 1.06, 0.90-1.26).",
          p("WBRT", "Steroids_+/-_RT", "WBRT page")),
    ])
    surgery = S("after:Surgery_+/-_WBRT", "Newer trials after resection", [
        X("JCOG0504 (J Clin Oncol 2018)", "salvage SRS was non-inferior to post-operative WBRT for survival (median 15.6 months in both arms), with less cognitive dysfunction.",
          p("Surgery", "Surgery_+/-_WBRT", "Surgery page")),
        X("MD Anderson, Mahajan (Lancet Oncol 2017)", "cavity SRS vs observation: 12-month freedom from local recurrence 72% vs 43%.",
          p("Surgery", "Surgery_+_SRS", "Surgery page")),
        X("N107C/CEC.3 (Lancet Oncol 2017)", "cavity SRS vs WBRT: less cognitive deterioration, same survival, more intracranial relapse.",
          p("Surgery", "Surgery_+_SRS", "Surgery page")),
        X("Alliance A071801 (ASTRO 2026)", "fractionated vs single-fraction cavity SRS: 1-year surgical bed control 87% vs 81%.",
          p("Surgery", "Surgery_+_SRS", "Surgery page"), tags=["Congress report only"]),
        X("MD Anderson, Yeboa (JAMA Oncol 2025)", "pre- vs post-operative SRT: similar 30-day safety; efficacy not yet reported.",
          p("Surgery", "Surgery_+_SRS", "Surgery page"), tags=["Early results only"]),
        X("ROADS (J Clin Oncol 2026)", "caesium-131 tiles at surgery vs post-operative SRT: fewer surgical bed recurrences (1 vs 12).",
          p("Surgery", "Brachytherapy", "Surgery page")),
    ])
    srs = S("after:SRS_+/-_WBRT", "Newer evidence on SRS with or without WBRT", [
        X("NCCTG N0574 (JAMA 2016)", "for 1-3 metastases, SRS alone caused less cognitive deterioration at 3 months (63.5% vs 91.7%) with no difference in survival.",
          p("SRS", "Randomized_2", "SRS page")),
        X("Individual patient data meta-analysis (Sahgal 2015)", "survival favoured SRS alone in patients aged 50 or under.",
          p("SRS", "Randomized_2", "SRS page"), tags=["Meta-analysis"]),
    ])
    multi = S("after:SRS_+/-_WBRT", "SRS instead of WBRT for multiple metastases", [
        X("Aizer (JAMA 2026), 5-20 metastases", "stereotactic RT gave better symptom scores than hippocampal-avoidance WBRT with memantine, with similar survival.",
          p("SRS", "For_4_or_more_metastases", "SRS page")),
        X("MD Anderson, Li (ASTRO 2020), 4-15 metastases", "SRS preserved memory better than WBRT, with similar survival.",
          p("SRS", "For_4_or_more_metastases", "SRS page"), tags=["Congress report only"]),
        X("Dutch trial (Hartgerink 2021), 4-10 metastases", "closed early after 29 patients; no significant differences.",
          p("SRS", "For_4_or_more_metastases", "SRS page")),
        X("NRG CC009 (ASTRO 2026), small cell lung cancer", "no difference in neurocognitive failure between SRS and hippocampal-avoidance WBRT with memantine.",
          p("SRS", "For_4_or_more_metastases", "SRS page"), tags=["Congress report only"]),
    ])
    boost = S("after:WBRT_+/-_SRS", "Meta-analysis", [
        X("Cochrane review (Patil 2017)", "adding SRS to WBRT improved local control (HR 0.27, 0.14-0.52) but not overall survival (HR 0.82, 0.65-1.02).",
          p("SRS", "Randomized", "SRS page"), tags=["Meta-analysis"]),
    ])
    dose = S("after:Whole_Brain_RT_Dose", "Meta-analysis", [
        X("Cochrane review (Tsao 2018)", "54 trials: no benefit from doses above 30 Gy in 10 fractions; lower doses gave worse survival (HR 1.21, 1.04-1.40).",
          p("WBRT", "Dose_and_fractionation_studies", "WBRT page"), tags=["Meta-analysis"]),
    ])
    chemo = S("after:Chemo-RT", "Targeted therapy instead of WBRT", [
        X("BRAIN / CTONG 1201", "in EGFR-mutant NSCLC with 3 or more metastases, icotinib gave longer intracranial PFS than WBRT with chemotherapy (10.0 vs 4.8 months), with no survival difference.",
          p("WBRT", "Chemo-RT", "WBRT page"), tags=["Congress report only"]),
    ])
    protect = S("after:Radioprotectants", "Protecting cognition during WBRT", [
        X("NRG CC001 (J Clin Oncol 2020)", "hippocampal avoidance added to WBRT with memantine delayed cognitive failure (adjusted HR 0.74, 0.58-0.95).",
          p("WBRT", "Overview", "WBRT page")),
        X("National Taiwan University (Neuro Oncol 2021)", "hippocampal avoidance without memantine: primary memory endpoint not met; better memory at 6 months.",
          p("WBRT", "Overview", "WBRT page"), tags=["Randomised phase II"]),
        X("RTOG 0614", "memantine vs placebo with WBRT.", p("Overview", "Cognitive_function", "Overview page")),
    ])
    write(BM + "Randomized",
          "Brain metastases, randomised trials: one-line summaries of N0574, Sahgal meta-analysis, Aizer 2026, MD Anderson 4-15, Dutch 4-10, NRG CC009, N107C/CEC.3, MD Anderson cavity SRS, JCOG0504, A071801, pre-op SRT, ROADS, QUARTZ, Cochrane reviews, BRAIN/CTONG 1201, NRG CC001",
          D, [top, steroids, surgery, srs, multi, boost, dose, chemo, protect])


# ---------------------------------------------------------------- Guidelines page
def guidelines():
    top = HTML("top", """<h3>Where the guidelines stand now (December 2026)</h3>
<ul>
<li>Three guidelines from 2021-2022 have replaced much of what is listed below: ASTRO 2022 (which replaces the ASTRO 2012 guideline), the joint ASCO-SNO-ASTRO guideline (2022) and EANO-ESMO (2021, the successor to EFNS 2006).</li>
<li>All three recommend SRS alone for up to 4 metastases in suitable patients and SRS to the resection cavity rather than WBRT. ASTRO and ASCO-SNO-ASTRO also recommend memantine and hippocampal avoidance when WBRT is given to patients with a reasonable prognosis; EANO-ESMO called the implications of NRG CC001 for memantine unclear.</li>
<li>Trials reported since then (for example Aizer 2026 for 5-20 metastases, and A071801 for fractionated cavity SRS) are on the """ + p("SRS", "", "SRS") + " and " + p("Surgery", "", "Surgery") + """ pages.</li>
</ul>""")

    astro = G("top", "ASTRO 2022: radiation therapy for brain metastases", [
        ("Intact metastases, ECOG 0-2", "SRS for up to 4 metastases.", "Strong; high-quality evidence"),
        ("5-10 metastases", "SRS, in patients with ECOG 0-2.", "Conditional; low-quality evidence"),
        ("Dose by size", "Single-fraction or fractionated SRS according to diameter, surgery favoured above 4 cm, and a V12Gy limit; details in the orange box on the " + p("SRS", "SRS_Fractionation", "SRS page") + ".", ""),
        ("Symptomatic metastases", "In patients suitable for both local therapy and CNS-active systemic therapy, give local therapy first.", "Strong; low-quality evidence"),
        ("Asymptomatic metastases", "When CNS-active systemic therapy is planned, decide in a multidisciplinary team whether to defer local therapy.", "Conditional; expert opinion"),
        ("After resection", "RT (SRS or WBRT) to improve intracranial control (strong; high-quality evidence). With limited other metastases, SRS rather than WBRT (strong; moderate). Pre-operative SRS as an alternative to post-operative SRS (conditional; low). Cavity doses are on the " + p("Surgery", "Surgery_+_SRS", "Surgery page") + ".", ""),
        ("WBRT", "For patients with a favourable prognosis who are not suitable for surgery or SRS, WBRT such as 30 Gy in 10 fractions (strong; high). Hippocampal avoidance for favourable-prognosis patients having WBRT, unless there are metastases near the hippocampi or leptomeningeal disease (strong; high). Memantine with WBRT or HA-WBRT (strong; low).", ""),
        ("After SRS", "Routine WBRT added to SRS for limited metastases is not recommended.", "Strong; high-quality evidence"),
        ("Poor prognosis", "Early palliative care (strong; moderate). Supportive care alone may be considered; if WBRT is given, use a short course such as 5 fractions.", ""),
    ], "From: Gondi V, Bauman G, Bradfield L, et al. Radiation therapy for brain metastases: an ASTRO clinical practice guideline. Pract Radiat Oncol 2022 ("
       + pm(35534352) + "). Developed with AANS/CNS, ASCO and SNO, literature to September 2020; replaces the 2012 ASTRO guideline listed below. ASCO endorsed it in 2022. Grading was read in the "
       + a("https://guidelinecentral.com/guideline/1711303", "Guideline Central summary") + " and on the " + a("https://www.astro.org/provider-resources/guidelines/clinical-practice-guidelines/rt-for-brain-metastases", "ASTRO page")
       + "; the full paper was not opened. Summarised in NeoRO's words.")

    asco = G("top", "ASCO-SNO-ASTRO 2022: treatment for brain metastases (radiotherapy items)", [
        ("No RT", "Do not offer RT for asymptomatic metastases in patients with KPS 50 or less, or KPS under 70 with no systemic options.", "Evidence low; recommendation moderate"),
        ("1-4 unresected metastases", "Offer SRS alone, rather than WBRT or SRS + WBRT, except for small cell carcinoma.", "Evidence intermediate; recommendation moderate"),
        ("1-2 resected metastases", "Offer SRS alone to the cavity if it can be treated safely.", "Evidence intermediate; recommendation moderate"),
        ("More than 4 unresected, or more than 2 resected", "With KPS 70 or more, SRS, WBRT or both are reasonable; SRS is favoured with a better prognosis or CNS-active systemic therapy. No formal threshold for 5-10 metastases.", "Informal consensus; evidence low; recommendation weak"),
        ("WBRT", "Offer memantine and hippocampal avoidance to patients without hippocampal lesions and with expected survival of 4 months or more.", "Evidence high; recommendation strong"),
        ("Radiosensitisers", "Do not offer.", "Evidence low; recommendation strong"),
        ("Local therapy and systemic therapy", "Symptomatic metastases should have local therapy whatever systemic therapy is used, and local therapy for asymptomatic metastases should not be deferred unless specifically recommended (grading not reliably read). With selected CNS-active drugs (osimertinib or icotinib; alectinib, brigatinib or ceritinib; ipilimumab with nivolumab, or dabrafenib with trametinib; tucatinib with trastuzumab and capecitabine) local therapy may be deferred until intracranial progression (evidence low; weak). No consensus for deferral with pembrolizumab.", ""),
        ("Surgery", "May be offered for an unknown primary, large tumours with mass effect, and selected patients with multiple metastases.", "Informal consensus; moderate"),
    ], "From: Vogelbaum MA, Brown PD, Messersmith H, et al. Treatment for brain metastases: ASCO-SNO-ASTRO guideline. J Clin Oncol 2022; also published in Neuro Oncol 2022;24(3):331-357 ("
       + doi("10.1093/neuonc/noab262") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8917399", "PMC") + "). Summarised in NeoRO's words.")

    eano = G("top", "EANO-ESMO 2021: brain metastasis from solid tumours (radiotherapy items)", [
        ("1-4 metastases", "SRS is recommended.", "EANO I, A; ESMO I, A"),
        ("5-10 metastases", "SRS may be considered if the total tumour volume is under 15 mL.", "EANO II, B; ESMO II, B"),
        ("After resection", "SRS to the cavity, after complete or incomplete resection.", "EANO I, A; ESMO I, A"),
        ("Adjuvant WBRT", "WBRT after resection or SRS should be discouraged.", "EANO I, A; ESMO I, E"),
        ("Many metastases", "WBRT should be considered for metastases not suitable for SRS, depending on symptoms, size, number, location and CNS-active systemic options (EANO III, B; ESMO III, B). With poor performance status, supportive care without WBRT should be considered (EANO I, B; ESMO I, B).", ""),
        ("Large or critical lesions", "Fractionated SRS (for example 27 Gy in 3 or 30 Gy in 5 fractions) for lesions over 3 cm, near critical structures or previously irradiated.", "Not graded"),
        ("Targeted therapy", "Upfront WBRT should not be given in EGFR-mutant or ALK-rearranged NSCLC (not graded). In HER2-positive breast cancer with few or no symptoms, systemic therapy may be used to delay WBRT (EANO III, C; ESMO III, B).", ""),
        ("Small cell lung cancer", "PCI is still recommended after complete response to chemoradiotherapy (EANO I, A; ESMO I, A). Hippocampal sparing is not standard for PCI; the implications of NRG CC001 for memantine are unclear (not graded).", ""),
        ("Surgery", "Resection should be considered for a single metastasis (EANO I, A; ESMO II, A); MRI within 48 hours after surgery (EANO IV, C; ESMO V, C).", ""),
    ], "From: Le Rhun E, Guckenberger M, Smits M, et al. EANO-ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up of patients with brain metastasis from solid tumours. Ann Oncol 2021;32(11):1332-1347 ("
       + doi("10.1016/j.annonc.2021.07.016") + "; read in the " + a("https://iris.uniroma1.it/bitstream/11573/1676379/1/Le%20Rhun_EANO-ESMO%20Clinical_2021.pdf", "repository copy") + "). Replaces the EFNS 2006 guideline listed below. Summarised in NeoRO's words.")

    cns = HTML("top", "<p><b>Congress of Neurological Surgeons, 2025 update.</b> The Congress of Neurological Surgeons published an update of its metastatic brain tumour guidelines (the AANS/CNS 2010 series listed below) in Neurosurgery in March 2025: 162 studies from 2016 to 2022 and 23 new recommendations, covering NSCLC, melanoma, breast cancer, leptomeningeal metastases, laser interstitial thermal therapy, immune modulators and radiosensitisers. "
               "NeoRO read only the publisher's " + a("https://www.wolterskluwer.com/en/news/congress-of-neurological-surgeons-updated-its-guidelines-to-treat-metastatic-brain-tumors", "news release")
               + ". Its wording on EGFR-mutant NSCLC does not match the trial it is based on, so the recommendations are not reproduced here until the papers can be read.</p>")

    write(BM + "Guidelines",
          "Brain metastases guidelines: ASTRO 2022, ASCO-SNO-ASTRO 2022 and EANO-ESMO 2021 summarised; note on the 2025 Congress of Neurological Surgeons update",
          D, [top, astro, asco, eano, cns])


def main():
    srs()
    surgery()
    wbrt()
    overview()
    randomized()
    guidelines()


if __name__ == "__main__":
    main()
