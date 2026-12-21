#!/usr/bin/env python3
"""NeoRO update files for the paediatric CNS pages (second CNS sweep, December 2026).

Medulloblastoma (Overview, Protons, Randomized, Staging, Therapy), supratentorial embryonal
tumours (Peds/CNS_PNET), pineal tumours, ATRT, NGGCT, choroid plexus tumours, pilocytic
astrocytoma, optic pathway glioma and retinoblastoma.

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Run: cd scripts && python3 gen_cns_paeds.py
Pure navigation stubs (Medulloblastoma, Peds/Brain_tumors, Peds/Germ_cell) get no file.
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a, wiki

D = "2026-12-21"

MB_RAND = "Medulloblastoma/Randomized"


def xref(page, label, text):
    """One-line cross-reference to a full entry on another page."""
    return f"<li>{text} Full entry: {wiki(page, label)}.</li>"


# ---------------------------------------------------------------- medulloblastoma trials

ACNS0331 = E("COG ACNS0331 (Children's Oncology Group, NCT00085735)",
             "low-dose CSI 18 Gy vs standard 23.4 Gy (age 3-7), and involved-field (tumour-bed) boost vs whole posterior-fossa boost to 54 Gy (age 3-21), average-risk medulloblastoma", [
    "Randomized phase III with two randomisations. 549 children enrolled 2004-2014; 513 eligible; 464 eligible and evaluable for the boost comparison; 226 aged 3-7 for the CSI dose comparison. Average risk: age 3-21, no dissemination, residual 1.5 cm2 or less. Weekly vincristine during RT, then 9 cycles of maintenance chemotherapy (cisplatin, lomustine and vincristine alternating with cyclophosphamide and vincristine).",
    "Michalski JM, Janss AJ, Vezina LG, et al. J Clin Oncol 2021;39(24):2685-2697. " + doi("10.1200/JCO.20.02730") + ", " + pm(34110925) + ". Median follow-up 9.3 years for patients without events.",
    ("Outcomes:", [
        "Whole cohort (464): 5-year EFS 81.4% (95% CI 77.7-85.1), overall survival 84.9% (81.4-88.4).",
        "Boost volume: 5-year EFS 82.5% (77.2-87.8) with involved-field vs 80.5% (75.2-85.8) with posterior-fossa boost, HR 0.97; the upper confidence bound was below the 1.6 non-inferiority margin, so the smaller boost was non-inferior. 5-year overall survival 84.6% vs 85.2%.",
        "CSI dose (age 3-7): 5-year EFS 71.4% (62.8-80) with 18 Gy vs 82.9% (75.6-90.2) with 23.4 Gy, HR 1.67, p=0.028; the upper bound (2.10) exceeded the margin, so 18 Gy was inferior. 5-year overall survival 77.5% vs 85.6%, p=0.049.",
        "Patterns of failure: 5-year local failure 10.1% (involved-field) vs 7.6% (posterior fossa), p=0.21; no posterior-fossa failures outside the involved-field boost volume. Isolated neuraxis failure 12.5% (18 Gy) vs 8.7% (23.4 Gy), p=0.34.",
        "Molecular subgroups (362 patients, post hoc): 5-year EFS WNT 93.3%, SHH 82.6%, group 3 63.3%, group 4 86.7%. In SHH tumours EFS was 90.7% with involved-field vs 74.9% with posterior-fossa boost (p=0.018). In group 4, 77.2% with 18 Gy vs 97.1% with 23.4 Gy (p=0.047). No significant CSI dose difference in WNT, SHH or group 3.",
    ]),
    "Toxicity: more grade 3 or worse thrombocytopenia, transaminase rise and sensory neuropathy with 23.4 Gy. Hearing (148 tested): 81% had at least mild loss at the end of therapy, 24.1% severe. IQ (age 3-7): the decline from baseline to the second assessment was greater with 23.4 Gy, but the paper gives two figures for the difference (5.87 points in the abstract, 7.34 in the results); the difference was not significant at the third assessment. The involved-field boost was linked to higher IQ at the second assessment but not at the third.",
    "Conclusion: reducing the boost volume to the tumour bed is safe and does not compromise survival. Reducing CSI to 18 Gy in young children gave worse outcomes, possibly depending on molecular subgroup, though with better neurocognitive results; the authors call for molecularly stratified trials.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8376317")])

PNET4 = E("HIT-SIOP PNET 4 (SIOP-Europe, 122 European centres)",
          "hyperfractionated vs conventional RT, both followed by maintenance chemotherapy, standard-risk medulloblastoma", [
    "Randomized phase III, 340 children aged 4-21 (2001-2006). Conventional: 1.8 Gy daily, CSI 23.4 Gy with a posterior-fossa boost of 30 Gy (54 Gy). Hyperfractionated: 1 Gy twice daily, CSI 36 Gy with a posterior-fossa boost of 24 Gy and a further 8 Gy tumour-bed boost (68 Gy to the tumour bed). Both arms: weekly vincristine during RT, then 8 six-weekly cycles of cisplatin, lomustine and vincristine.",
    "Lannering B, Rutkowski S, Doz F, et al. J Clin Oncol 2012;30(26):3187-3193. " + doi("10.1200/JCO.2011.39.8719") + ", " + pm(22851561) + ". Median follow-up 4.8 years. Relapse and 10-year report: Sabel M, Fleischhack G, Tippelt S, et al. J Neurooncol 2016;129(3):515-524 (" + doi("10.1007/s11060-016-2202-1") + ", " + pm(27423645) + "), median follow-up 7.8 years.",
    "5-year EFS 77% (conventional) vs 78% (hyperfractionated), not significant; 5-year overall survival 87% vs 85%, not significant. Residual tumour over 1.5 cm2 was the strongest adverse factor, and a delay of more than 7 weeks before RT was linked to a worse prognosis.",
    "10-year EFS 76% overall (78% hyperfractionated vs 76% conventional, not significant); overall survival 78%. 72 of 338 children (21%) relapsed.",
    "Toxicity: severe hearing loss did not differ significantly between arms. Neuropsychology (137 children; Camara-Costa H et al. Int J Radiat Oncol Biol Phys 2015;92(5):978-985, " + pm(26194675) + "): full-scale IQ difference 3.88 points (95% CI -2.66 to 10.42), p=0.24; in children under 8 at diagnosis, hyperfractionated RT was linked to higher verbal IQ (12.02 points, 2.37-21.67), p=0.02.",
    "Conclusion: hyperfractionated RT was not superior, so conventional RT remains the standard.",
], read=[("2012 abstract (Erasmus University)", "https://repub.eur.nl/pub/66288"), ("Sabel 2016 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5020107"),
         ("neuropsychology abstract (Southampton)", "https://eprints.soton.ac.uk/376604/")])

ACNS0332 = E("COG ACNS0332 (Children's Oncology Group, NCT00392327)",
             "2x2 factorial: with vs without carboplatin during RT, and with vs without isotretinoin maintenance, high-risk medulloblastoma", [
    "Randomized phase III, 2007-2018; 294 enrolled, 261 evaluable after central review. Age 3-21; high risk meant metastatic disease, residual over 1.5 cm2, or diffuse anaplasia. All: CSI 36 Gy, posterior-fossa boost to 55.8 Gy and weekly vincristine. Carboplatin 35 mg/m2 daily for 30 doses during RT, or none. Maintenance: 6 cycles of cisplatin, cyclophosphamide and vincristine, with or without isotretinoin.",
    "Leary SES, Packer RJ, Li Y, et al. JAMA Oncol 2021;7(9):1313-1321. " + doi("10.1001/jamaoncol.2021.2224") + ", " + pm(34292305) + ". Median follow-up 6.7 years.",
    "Whole cohort: 5-year EFS 62.9%, overall survival 73.4%. Carboplatin vs none: 5-year EFS 66.4% vs 59.2% (p=0.11); overall survival 77.6% vs 68.8% (p=0.28). The isotretinoin randomisation closed early for futility.",
    "Group 3 only: carboplatin gave 5-year EFS 73.2% vs 53.7% (p=0.047) and overall survival 82.8% vs 63.7% (p=0.06); no benefit in WNT, SHH or group 4. 5-year overall survival by subgroup: WNT 100%, group 4 76.9%, group 3 73.7%, SHH 53.6%.",
    "Toxicity: more haematological toxicity with carboplatin; ototoxicity 9.2% vs 11.1%; carboplatin anaphylaxis (grade 3) in 4 patients; no neurocognitive harm from carboplatin was found.",
    "Conclusion: the authors recommend carboplatin during RT for high-risk group 3 medulloblastoma only, and an integrated molecular diagnosis for risk grouping.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8299367")])

ACNS0334 = E("COG ACNS0334 (Children's Oncology Group, NCT00336024)",
             "induction chemotherapy with vs without high-dose methotrexate, then 3 cycles of high-dose chemotherapy with stem-cell rescue, children under 36 months with high-risk embryonal brain tumours", [
    "Randomized phase III, small (77 eligible, 59 evaluable for response); one-sided tests. Includes medulloblastoma, pineoblastoma, embryonal tumour with multilayered rosettes (ETMR) and others. The RT approach was not described in the abstract read; the trial does not test RT.",
    "Mazewski C, Leary SES, Kang G, et al. Neuro Oncol 2025 (online 9 June 2025):noaf132. " + doi("10.1093/neuonc/noaf132") + ", " + pm(40485042) + ".",
    "Complete response overall 50% with vs 45% without methotrexate (p=0.35). Medulloblastoma: complete response 63% vs 30% (p=0.039). Group 3 medulloblastoma: 5-year EFS 70% (90% CI 39.6-87.2; 10 children) vs 33.3% (15.0-52.9; 15 children), p=0.037. All 11 children with SHH medulloblastoma survived. ETMR (14): EFS 20.0% vs 33.3% (p=0.58). Pineoblastoma (9): EFS 16.7% vs 0% (p=0.52).",
    "Conclusion: adding high-dose methotrexate improved response and EFS in young children with high-risk group 3 medulloblastoma, but not in other diagnoses; molecular grouping was done afterwards.",
], read=[("full text (brainlife.org)", "https://www.brainlife.org/fulltext/2025/Mazewski_C250609_NeuroOncol.pdf")])

SMITH2026 = E("Integrated analysis of ACNS0331, ACNS0332 and SJMB03 (COG / St Jude)",
              "molecular risk stratification across three trials", [
    "Pooled secondary analysis of trial cohorts (not a meta-analysis of randomised comparisons): 1,055 enrolled, 898 with methylation profiling (WNT 131, SHH 151, group 3 220, group 4 396). CSI 18 Gy (ACNS0331, age 3-7), 23.4 Gy, or 36-39.6 Gy; boost 54 Gy (ACNS0331) or 55.8 Gy (SJMB03, ACNS0332).",
    "Smith KS, Dhanda SK, Billups CA, et al. Neuro Oncol 2026;28(1):268-281. " + doi("10.1093/neuonc/noaf250") + ", " + pm(41159377) + ".",
    "Nine risk groups were defined (WNT low/high; SHH low/average/very high; group 3/4 low/average/high/very high). Carboplatin with 36 Gy CSI improved PFS in two group 3/4 subgroups (p=0.048 and p=0.035). 18 Gy CSI was inferior to 23.4 Gy overall and in groups 3 and 4 in the full cohort, but not significantly when the analysis was restricted to age 3-7.",
], read=[("Neuro-Oncology", "https://academic.oup.com/neuro-oncology/article/28/1/268/8305586")], tags=["Pooled analysis of trial cohorts"])

SJMB12 = E("SJMB12, WNT stratum W1 (St Jude and collaborators, NCT01878617)",
           "CSI 15 Gy, primary site 51 Gy and reduced chemotherapy for low-risk WNT medulloblastoma", [
    "Single-arm stratum of a risk-stratified trial (2013-2023). W1: WNT, M0, no residual, classic histology, monosomy 6. CSI 15 Gy, primary site 51 Gy (CTV margin 0.5 cm), 4 cycles of chemotherapy. 72 patients, median age 10.3 years.",
    "Robinson GW, Merchant TE, Orr BA, et al. Neuro Oncol 2024;26(Suppl):iv157 (ISPNO abstract MDB-92). " + doi("10.1093/neuonc/noae064.540") + ". Median follow-up 4.5 years.",
    "5-year PFS 90.4%, overall survival 98.6%. 4 relapses (2 local, 1 distant, 1 mixed), 3 of them more than 2 years after enrolment. Grade 3 or worse ototoxicity at the end of therapy 14.4%. Neurocognitive and endocrine data pending.",
    "Conclusion (authors): PFS stayed above 90% with reduced-dose CSI and chemotherapy. The full SJMB12 publication (other strata) was not found.",
], read=[("abstract (Queensland Health)", "https://dora.health.qld.gov.au/qldresearchjspui/handle/1/7121?mode=full")],
   tags=["Not randomised", "Congress report only", "Early results only"])

PNET5 = E("SIOP PNET5 MB (SIOP-Europe, NCT02066220)",
          "standard risk: CSI 23.4 Gy and 54 Gy boost with vs without carboplatin during RT; low-risk WNT: reduced-intensity maintenance", [
    "Age over 3-5 to under 22, M0, residual under 1.5 cm2. Low risk: WNT with CTNNB1 mutation, age under 16. Recruitment closed on 6 April 2022; no efficacy results found. Sources disagree on the CSI dose in the low-risk stratum (23.4 Gy on the GPOH page, 18 Gy in the SIOPE consensus), so it is not given here.",
], read=[("GPOH trial page", "https://www.gpoh.de/kinderkrebsinfo/content/health_professionals/clinical_trials/therapy_trials_and_registries/siop_pnet_5_mb/index_eng.html")],
   tags=["Ongoing", "Randomised phase II"])

SJMB96 = E("St Jude Medulloblastoma-96 (SJMB96)", "risk-adapted CSI then 4 cycles of high-dose chemotherapy with stem-cell rescue", [
    "Prospective multicentre trial, 134 children (86 average risk, 48 high risk); CSI 23.4 Gy (average risk) or 36.0-39.6 Gy (high risk). Lancet Oncol 2006. " + pm(17012043) + ".",
    "5-year EFS 83% (95% CI 73-93) average risk and 70% (55-85) high risk; 5-year overall survival 85% (75-94) and 70% (54-84).",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/17012043")], tags=["Not randomised"])

YOCK = E("MGH proton phase II (Massachusetts General Hospital, NCT00105560)", "proton CSI and boost for medulloblastoma, late effects", [
    "Single-arm phase II, 59 patients aged 3-21, treated 2003-2009. Yock TI, et al. Lancet Oncol 2016. " + pm(26830377) + ".",
    "3-year PFS 83%; in a post-hoc analysis, 5-year PFS 80% and overall survival 83%.",
    "Late effects (approximate figures from the abstract): grade 3-4 hearing loss about 12% at 3 years and 16% at 5 years; neuroendocrine deficit about 55% at 5 years, mostly growth hormone deficiency; full-scale IQ fell by about 1.5 points a year; no late cardiac, pulmonary or gastrointestinal toxicity was recorded.",
    "Conclusion: toxicity was acceptable and survival similar to photon RT; protons may be an alternative to photons.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/26830377/")], tags=["Not randomised"])

SIOPE_MB_SRC = ("From: Bailey S, Jacobs S, Kourti M, et al. Medulloblastoma therapy: consensus treatment recommendations from SIOP-Europe and the European Reference Network PaedCan. EJC Paediatric Oncology 2025;5:100205 ("
                + doi("10.1016/j.ejcped.2024.100205") + "; online 29 November 2024; " + a("https://iris.unito.it/retrieve/0a8ff59d-18be-401c-9f66-ac7c16247036/medulloblastoma.pdf", "full text, University of Turin")
                + "; most of the text was read). No formal evidence grades. Summarised in NeoRO's words.")


def mb_randomized():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Boost volume:</b> in COG ACNS0331, a tumour-bed boost was non-inferior to a whole posterior-fossa boost (5-year EFS 82.5% vs 80.5%).</li>
<li><b>CSI dose:</b> in the same trial, 18 Gy CSI in children aged 3-7 gave worse EFS than 23.4 Gy (71.4% vs 82.9%), so 23.4 Gy remains the standard-risk dose.</li>
<li><b>Fractionation:</b> HIT-SIOP PNET 4 found no gain from hyperfractionated RT over conventional RT.</li>
<li><b>High risk:</b> in COG ACNS0332, carboplatin during RT helped only group 3 tumours. Later trials are molecularly stratified; SIOP PNET5 MB has not reported.</li>
</ul>""")
    return write(MB_RAND,
                 "Medulloblastoma randomized trials: COG ACNS0331 (CSI dose and boost volume), HIT-SIOP PNET 4 (hyperfractionation), COG ACNS0332 (carboplatin, isotretinoin), COG ACNS0334 (methotrexate in young children)",
                 D, [top,
                     S("after:CSI_RT_Dose", "CSI dose, boost volume and fractionation: newer randomised trials", [ACNS0331, PNET4]),
                     S("after:CSI_+/-_Chemo", "High-risk medulloblastoma: chemotherapy during RT", [ACNS0332]),
                     S("after:Pre-RT_chemo_vs._Post-RT_chemo", "Young children: intensive chemotherapy to delay or avoid RT", [ACNS0334])])


def mb_therapy():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>Standard-risk medulloblastoma: CSI 23.4 Gy with a 54 Gy boost to the tumour bed (not the whole posterior fossa), supported by COG ACNS0331 and the SIOP-Europe/ERN consensus (2024).</li>
<li>Lowering CSI below 23.4 Gy is still experimental: 18 Gy was inferior in ACNS0331, and 15 Gy for low-risk WNT tumours (SJMB12) has only early single-arm results.</li>
<li>High risk: CSI 36 Gy with a boost to 54-55.8 Gy; carboplatin during RT helped group 3 tumours only in ACNS0332.</li>
<li>See the {} page for the full trial entries.</li>
</ul>""".format(wiki(MB_RAND, "Randomized Trials")))
    guide = G("after:Treatment_Overview", "SIOP-Europe / ERN PaedCan consensus (2024): radiotherapy in medulloblastoma", [
        ("Timing", "Start RT within 28 days of surgery and no later than 40 days; a delay beyond 49 days is linked to worse outcome.", ""),
        ("Standard risk", "CSI 23.4 Gy in 13 fractions, then 30.6 Gy in 17 fractions to the tumour bed (54 Gy in total).", ""),
        ("High risk (not infants)", "CSI 36 Gy in 20 fractions and a tumour-bed boost of 18 Gy in 10 fractions (54 Gy); boost M2/M3 metastatic sites to 45-50.4 Gy where appropriate.", ""),
        ("Boost volume", "Boost the tumour bed (GTV = residual and/or tumour bed, CTV margin 0.5-1 cm), not the whole posterior fossa; use VMAT or protons to limit temporal lobe dose.", ""),
        ("Favourable-risk WNT", "Under 16 and M0: CSI is still considered necessary, at 23.4 Gy; reduced doses should not be used routinely until trials report.", ""),
        ("Hyperfractionated accelerated RT", "1.3 Gy twice daily to 59.8 Gy at the primary site only within the SIOP-HRMB trial.", ""),
        ("Concurrent carboplatin", "The ACNS0332 benefit in high-risk group 3 is noted as coming from a small group with limited follow-up, not independently confirmed.", ""),
        ("Infants and young children", "Avoid or delay CSI. Low-risk infants (under 4, desmoplastic/nodular or MBEN histology, M0, TP53 wild type, no MYCN amplification): chemotherapy with intraventricular methotrexate without RT. Standard- and high-risk infants: induction and high-dose chemotherapy with stem-cell rescue, with RT decided later.", ""),
        ("Relapse", "No re-irradiation recommendation is made; outcome after relapse following CSI remains very poor.", ""),
    ], SIOPE_MB_SRC)
    tech = S("after:RT_Technique", "Newer randomised evidence on RT technique", [
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "COG ACNS0331 (J Clin Oncol 2021): with 9.3 years' follow-up, a tumour-bed boost was non-inferior to a posterior-fossa boost (5-year EFS 82.5% vs 80.5%), and 18 Gy CSI was inferior to 23.4 Gy in children aged 3-7 (71.4% vs 82.9%, HR 1.67)."),
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "HIT-SIOP PNET 4 (J Clin Oncol 2012): hyperfractionated RT (CSI 36 Gy, 68 Gy to the tumour bed, 1 Gy twice daily) was not better than conventional RT (5-year EFS 78% vs 77%)."),
    ])
    deline = G("after:RT_Technique", "SIOPE Brain Tumour Group consensus (2018): craniospinal target volume", [
        ("Cranial CTV", "Whole brain, cribriform plate, the most inferior parts of the temporal lobes and the pituitary fossa; extend along the dural cuffs of cranial nerves through the skull-base foramina. Do not spare the cochlea by leaving out the CSF in the internal auditory canal.", ""),
        ("Optic nerves", "No consensus on including the whole optic nerve; record the dose.", ""),
        ("Spinal CTV", "The whole subarachnoid space including the lateral nerve roots, down to the end of the thecal sac on MRI; sacral root canals are not included.", ""),
    ], "From: SIOPE Brain Tumor Group consensus guideline on craniospinal target volume delineation for high-precision radiotherapy. Radiother Oncol 2018 ("
       + pm(29729847) + "; abstract only was read). Summarised in NeoRO's words.")
    hr = S("after:CSI_+/-_chemo", "High-risk medulloblastoma: newer randomised trial", [
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "COG ACNS0332 (JAMA Oncol 2021): carboplatin during 36 Gy CSI did not improve EFS overall (66.4% vs 59.2%, p=0.11) but did in group 3 tumours (73.2% vs 53.7%, p=0.047); isotretinoin was stopped for futility."),
    ])
    strat = S("after:CSI_+_adjuvant_chemo_alternatives", "Risk-adapted and molecularly stratified trials", [SJMB96, SJMB12, PNET5])
    young = S("after:Chemotherapy_to_Delay_XRT", "Young children: newer randomised trial", [
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "COG ACNS0334 (Neuro Oncol 2025): in children under 36 months, adding high-dose methotrexate to intensive chemotherapy improved 5-year EFS in group 3 medulloblastoma (70% vs 33.3%, small numbers) but not in other tumours."),
    ])
    adult = HTML("after:Adult", "<p>An EANO-EURACAN guideline for post-pubertal and adult medulloblastoma was published in 2019 (Lancet Oncol 2019;20(12):e715-e728, "
                 + doi("10.1016/S1470-2045(19)30669-2") + ", " + pm(31797797) + "). NeoRO could read only its abstract, so its radiotherapy recommendations are not summarised here.</p>")
    write("Medulloblastoma/Therapy",
          "Medulloblastoma therapy: SIOP-Europe/ERN 2024 consensus, SIOPE 2018 CSI delineation guideline, SJMB96, SJMB12 WNT abstract, SIOP PNET5 status; links to ACNS0331, PNET 4, ACNS0332 and ACNS0334",
          D, [top, guide, hr, strat, young, tech, deline, adult])


def mb_overview():
    histo = HTML("after:Histology", "<p><b>WHO 2021 (CNS5).</b> Medulloblastomas are now classified mainly by molecular type: WNT-activated; SHH-activated and TP53-wildtype; SHH-activated and TP53-mutant; and non-WNT/non-SHH (groups 3 and 4), alongside the histological types. "
                 "Source: Louis DN, Perry A, Wesseling P, et al. Neuro Oncol 2021;23(8):1231-1251 (" + doi("10.1093/neuonc/noab106") + ", " + pm(34185076) + ").</p>")
    prog = S("after:Prognostic_Factors", "Molecular subgroup and outcome: recent trial data", [
        SMITH2026,
        "<li>Outcome by subgroup in recent randomised trials: in COG ACNS0331 (average risk), 5-year EFS was 93.3% (WNT), 82.6% (SHH), 63.3% (group 3) and 86.7% (group 4); in COG ACNS0332 (high risk), 5-year overall survival was 100%, 53.6%, 73.7% and 76.9%. TP53-altered tumours in ACNS0331 (7 children) had 5-year EFS of 14.3%. Full entries: "
        + wiki(MB_RAND, "Medulloblastoma randomized trials") + ". The 2015 consensus risk groups are on the " + wiki("Medulloblastoma/Staging", "Staging") + " page.</li>",
    ])
    write("Medulloblastoma/Overview", "Medulloblastoma overview: WHO 2021 molecular types; integrated ACNS0331/ACNS0332/SJMB03 risk analysis (2026); outcome by subgroup",
          D, [histo, prog])


def mb_staging():
    body = HTML("after:Risk_Stratification", """<h4>Molecular risk stratification</h4>
<p><b>Heidelberg consensus (2015)</b>, for children aged 3-17 who are not infants, with the expected survival for each group:</p>
<ul>
<li><b>Low risk (over 90%):</b> WNT; non-metastatic group 4 with whole chromosome 11 loss.</li>
<li><b>Standard risk (75-90%):</b> non-metastatic SHH without TP53 mutation or MYCN amplification; group 3 without MYC amplification; group 4 without chromosome 11 loss.</li>
<li><b>High risk (50-75%):</b> metastatic SHH or group 4; SHH with MYCN amplification.</li>
<li><b>Very high risk (under 50%):</b> metastatic group 3; SHH with TP53 mutation.</li>
</ul>
<p>Source: Ramaswamy V, Remke M, Bouffet E, et al. Acta Neuropathol 2016;131(6):821-831 (""" + doi("10.1007/s00401-016-1569-6") + ", " + pm(27040285) + ", "
                + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4867119", "PMC") + """).</p>
<p>Trials now use molecular risk groups. SIOP PNET5 MB defines low risk as a WNT tumour with a CTNNB1 mutation in a child under 16 with no metastases, and the SIOP-Europe/ERN consensus (2024) treats WNT tumours in children under 16 without metastases as favourable risk. A 2026 analysis of three US trials (ACNS0331, ACNS0332, SJMB03) proposed nine molecular risk groups; see the """ + wiki("Medulloblastoma/Overview", "Overview") + " page.</p>")
    write("Medulloblastoma/Staging", "Medulloblastoma staging: molecular risk groups (2015 consensus) and their use in current trials", D, [body])


def mb_protons():
    body = S("after:Clinical_Data", "Prospective proton data (no randomised trial of protons vs photons found)", [YOCK],
             intro="The SIOP-Europe/ERN consensus (2024) notes that a 2016 case-matched analysis found no difference in failure pattern or survival between protons and photons, that a late-effect benefit is suggested but long-term data are awaited, and that most countries are moving to protons where available (Bailey S et al. EJC Paediatric Oncology 2025, " + doi("10.1016/j.ejcped.2024.100205") + ").")
    write("Medulloblastoma/Protons", "Medulloblastoma protons: MGH phase II late-effects trial; SIOP-Europe 2024 consensus position", D, [body])


# ---------------------------------------------------------------- embryonal / pineal

ACNS0332_PNET = E("COG ACNS0332, CNS-PNET and pineoblastoma cohort (Children's Oncology Group, NCT00392327)",
                  "with vs without carboplatin during RT, and with vs without isotretinoin maintenance", [
    "Randomised phase III stratum, closed early in 2013 after genomic data showed the group was biologically mixed; 87 enrolled, 85 analysed, age 3-22. CSI 36 Gy, tumour-bed boost to 55.8 Gy and weekly vincristine; then 6 cycles of cisplatin, vincristine and cyclophosphamide. Methylation profiling was done afterwards in 60 patients.",
    "Hwang EI, Kool M, Burger PC, et al. J Clin Oncol 2018;36(34):3388-3395. " + doi("10.1200/JCO.2017.76.4720") + ", " + pm(30332335) + ".",
    "Molecular review: 26 of 29 pineal tumours were pineoblastomas; 22 of 31 non-pineal tumours (71%) were outside the intended scope, including 18 high-grade gliomas, 2 ATRT and 2 RELA ependymomas.",
    "All patients: 5-year EFS 47.3%, overall survival 58.6%. Supratentorial embryonal tumours and pineoblastoma (36): 5-year EFS 62.8% (95% CI 43.4-82.2), overall survival 78.5% (62.2-94.8). Molecular high-grade glioma (18): EFS 5.6%, overall survival 12.0%. Carboplatin and isotretinoin did not significantly change outcome in the embryonal and pineoblastoma group. In M0 patients, residual over 1.5 cm2 was linked to worse overall survival (p=0.012).",
    "Conclusion: once molecular high-grade gliomas are removed, prognosis is better than assumed; molecular profiling should be standard at diagnosis.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9153369")], tags=["Randomised; stratum closed early"])


def cns_pnet():
    who = HTML("top", "<p><b>Terminology (WHO 2021).</b> The term CNS-PNET is no longer used. Tumours once called CNS-PNET are now classified as specific embryonal tumours (for example embryonal tumour with multilayered rosettes, CNS neuroblastoma FOXR2-activated, or CNS tumour with BCOR internal tandem duplication) or turn out to be other tumours such as high-grade gliomas. "
               "Source: Louis DN, et al. Neuro Oncol 2021;23(8):1231-1251 (" + doi("10.1093/neuonc/noab106") + ", " + pm(34185076) + ").</p>")
    studies = S("after:Studies", "Newer prospective data", [
        ACNS0332_PNET,
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "COG ACNS0334 (Neuro Oncol 2025), children under 36 months: adding high-dose methotrexate did not improve EFS in ETMR (20.0% vs 33.3%, 14 children)."),
    ])
    write("Peds/CNS_PNET", "CNS-PNET: WHO 2021 terminology; COG ACNS0332 CNS-PNET/pineoblastoma cohort (molecular heterogeneity); ACNS0334 ETMR result", D, [who, studies])


def pineal():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trial of RT in pineoblastoma exists; evidence comes from trial cohorts and pooled analyses.</li>
<li>Older age, absence of metastases and the use of RT are linked to better survival; children under 4 treated without RT do poorly.</li>
<li>Molecular groups differ widely in outcome (5-year overall survival from 23.8% to 100%).</li>
</ul>""")
    path = HTML("after:Pathology", "<p><b>WHO 2021 (CNS5)</b> keeps pineoblastoma among the pineal tumours; molecular groups of pineoblastoma (below, under Pineoblastoma) carry very different outcomes. Source: Louis DN, et al. Neuro Oncol 2021;23(8):1231-1251 ("
                + doi("10.1093/neuonc/noab106") + ").</p>")
    liu = E("Pineal parenchymal tumour consensus study (Liu 2021)", "molecular groups and outcome", [
        "Pooled analysis of 221 molecularly characterised pineoblastomas and pineal parenchymal tumours of intermediate differentiation (PPTID) from three retrospective cohorts.",
        "Liu APY, Li BK, Pfaff E, et al. Acta Neuropathol 2021;141(5):771-785. " + doi("10.1007/s00401-021-02284-5") + ", " + pm(33619588) + ".",
        "5-year PFS / overall survival: PB-miRNA2 86.1% / 100%; PB-miRNA1 56.7% / 70.3%; PPTID 80.8% / 86.2%; PB-MYC/FOXR2 16.7% / 23.8%; PB-RB1 19.2% / 29.8%. Age, metastases and RT use were linked to survival; extent of resection mattered only in M0 disease.",
        "The authors judged reduced-dose CSI adequate for average-risk PB-miRNA1/2 tumours (from comparisons of ACNS0332 and SJMB03). Children under 3 with MYC/FOXR2 or RB1 tumours did very poorly.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9302019")], tags=["Pooled analysis of retrospective cohorts"])
    mynarek = E("Pooled SIOP-E and Head Start analysis (Mynarek 2017)", "age-dependent treatment of pineoblastoma", [
        "135 children and young adults from European (SIOP-E) and US Head Start cohorts. Mynarek M, Pizer B, Dufour C, et al. Neuro Oncol 2017;19(4):576-585.",
        "Age 4 or over and receiving RT were linked to better PFS; metastases to worse; residual tumour was not prognostic. Survival was poor in children under 4 treated without RT; CSI with chemotherapy was effective in M0 patients aged 4 or over. Exact percentages could not be read.",
    ], read=[("abstract (Princess Máxima Center)", "https://pure.prinsesmaximacentrum.nl/en/publications/evaluation-of-age-dependent-treatment-strategies-for-children-and/")],
       tags=["Pooled analysis of trial cohorts"])
    pb = S("after:Pineoblastoma", "Newer data on pineoblastoma", [
        liu, mynarek,
        xref("Peds/CNS_PNET", "CNS-PNET",
             "COG ACNS0332 (J Clin Oncol 2018): with CSI 36 Gy and a 55.8 Gy boost, supratentorial embryonal tumours and pineoblastoma had 5-year EFS 62.8% and overall survival 78.5%; carboplatin and isotretinoin did not change outcome."),
        xref(MB_RAND, "Medulloblastoma randomized trials",
             "COG ACNS0334 (Neuro Oncol 2025), children under 36 months: pineoblastoma EFS 16.7% vs 0% with vs without high-dose methotrexate (9 children)."),
    ])
    write("CNS/Pineal", "Pineal tumours: WHO 2021 note; pineoblastoma molecular consensus (Liu 2021), pooled SIOP-E/Head Start analysis; links to ACNS0332 and ACNS0334",
          D, [top, path, pb])


# ---------------------------------------------------------------- ATRT

def atrt():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trial of RT in ATRT exists.</li>
<li>COG ACNS0333 (high-dose chemotherapy and conformal RT) reported 4-year EFS of 37% and overall survival of 43%; RT before or after consolidation gave similar survival.</li>
<li>In the European EU-RHAB cohorts, first-line RT was linked to longer PFS and overall survival in a retrospective analysis.</li>
<li>ESTRO and SIOP-Europe issued an RT guideline in 2024 (orange box).</li>
</ul>""")
    guide = G("after:Treatment", "ESTRO-SIOPE guideline (2024): radiotherapy in ATRT", [
        ("Indication", "Age 36 months or more: RT is part of first-line treatment. Non-metastatic disease: focal RT is recommended from about 12-18 months of age; younger children get age- and risk-adapted RT after tumour board review.", ""),
        ("Focal dose", "54 Gy in 1.8 Gy fractions; 50.4 Gy may be considered case by case (for example under 36 months); boost macroscopic residual by 5.4 Gy in 3 fractions to 59.4 Gy.", ""),
        ("CSI", "Only for metastatic disease: over 36 months 35.2-36.0 Gy (1.6-1.8 Gy per fraction); under 36 months case by case, possibly 23.4-24 Gy; boost persistent metastases to 45-50.4 Gy.", ""),
        ("Volumes and technique", "GTV = tumour bed and residual on pre- and post-operative MRI; CTV = GTV + 10 mm, limited by anatomy (a 5 mm margin is a question for trials). Protons preferred, otherwise IMRT or VMAT, in specialised centres.", ""),
        ("Chemotherapy with RT", "Avoid actinomycin D and doxorubicin from at least 2 weeks before to 2-4 weeks after RT; avoid intrathecal or intraventricular chemotherapy during and after RT, and intravenous chemotherapy during CSI.", ""),
        ("Selected constraints", "Brainstem mean 54 Gy, D1% 59 Gy (63 Gy in high-risk cases only); cochlea mean 30 Gy, D1% 45 Gy (mean 25 Gy, D1% 30 Gy with ototoxic chemotherapy); lens mean 5 Gy; hippocampus under 30 Gy to 30% or less.", ""),
    ], "From: Timmermann B, Alapetite C, Dieckmann K, et al. ESTRO-SIOPE guideline: clinical management of radiotherapy in atypical teratoid/rhabdoid tumors (AT/RTs). Radiother Oncol 2024;196:110227 ("
       + doi("10.1016/j.radonc.2024.110227") + ", " + pm(38492671) + ", " + a("https://boris.unibe.ch/194383", "University of Bern") + "). Treatment within trials or registries is advised. Summarised in NeoRO's words.")
    acns0333 = E("COG ACNS0333 (Children's Oncology Group)", "induction chemotherapy, 3 cycles of high-dose carboplatin and thiotepa with stem-cell rescue, and 3D conformal RT", [
        "Single-arm trial (labelled phase III), age 0-22; 70 enrolled, 65 evaluable. Focal conformal RT between induction and consolidation for M0 patients aged 6 months or more (infratentorial) or 12 months or more (supratentorial), otherwise after consolidation. Dose 50.4 Gy under 36 months, 54 Gy if older.",
        "Reddy AT, Strother DR, Judkins AR, et al. J Clin Oncol 2020;38(11):1175-1185. " + doi("10.1200/JCO.19.01776") + ", " + pm(32105509) + ".",
        ("Outcomes:", [
            "4-year EFS 37%, overall survival 43%. Under 36 months (54): 4-year EFS 35% vs 6.4% in historical controls (HR 0.43, p<0.0005). 36 months or older (11): EFS 48%, overall survival 57%.",
            "RT timing (48): 4-year overall survival 49% with RT before consolidation vs 48% after; no EFS or overall survival difference.",
            "4-year overall survival 54% infratentorial vs 35% supratentorial (not significant); 20% with germline SMARCB1 variants; by molecular group 56% (SHH/NOTCH), 41% (TYR), 27% (MYC). 91% of failures were within 2 years.",
        ]),
        "Toxicity: mainly haematological and infectious; 4 treatment-related deaths (6%).",
        "Conclusion: the regimen improved survival compared with historical therapy; since RT timing did not affect survival, the authors suggest giving RT after consolidation in future trials.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7145589")], tags=["Not randomised"])
    frisch = E("EU-RHAB cohorts and precursors (Germany and Europe)", "RT vs no RT in ATRT", [
        "Retrospective registry analysis of 186 children treated 1990-2016 (median age 1.57 years; 74% under 3). RT in 128 (69%): 104 first-line, 24 after progression. RT was analysed as a time-dependent factor.",
        "Frisch S, Libuschewski H, Peters S, et al. Int J Radiat Oncol Biol Phys 2024. " + doi("10.1016/j.ijrobp.2024.01.200") + ".",
        "First-line RT vs no RT: 2-year PFS 52% vs 10%; 2-year overall survival 65% vs 18%. Multivariable: RT PFS HR 0.45 (95% CI 0.27-0.75), overall survival HR 0.54 (0.32-0.93); age under 18 months overall survival HR 1.79 (1.17-2.73). No overall survival difference above vs below 54 Gy, or between focal RT and CSI.",
        "Conclusion: RT plays an important role in ATRT; the analysis is exploratory and open to selection bias. The main EU-RHAB efficacy paper was not read.",
    ], read=[("accepted manuscript (University of Augsburg)", "https://opus.bibliothek.uni-augsburg.de/opus4/files/111060/1-s2.0-S036030162400244X-main.pdf")],
       tags=["Not randomised"])
    write("Peds/ATRT", "ATRT: COG ACNS0333 (JCO 2020), EU-RHAB RT analysis (2024), ESTRO-SIOPE 2024 RT guideline",
          D, [top, guide, S("after:Radiation_Therapy", "Newer prospective and registry data (no randomised trials)", [acns0333, frisch])])


# ---------------------------------------------------------------- NGGCT

def nggct():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trials exist in intracranial NGGCT; evidence comes from single-arm trials.</li>
<li>COG ACNS0122 (chemotherapy, then CSI 36 Gy and a 54 Gy boost) gave 5-year EFS of 84% and overall survival of 93%.</li>
<li>COG ACNS1123 replaced CSI with whole-ventricular RT in responders: 3-year PFS was 87.8%, but all relapses involved the spine.</li>
<li>In SIOP CNS GCT 96, focal RT without CSI in localised disease did not increase relapses outside the field; high AFP and residual tumour predicted relapse. Germinoma trials are on the """ + wiki("CNS/Germinoma", "Germinoma") + """ page.</li>
</ul>""")
    acns0122 = E("COG ACNS0122 (Children's Oncology Group)", "neoadjuvant chemotherapy with or without second-look surgery, then CSI 36 Gy and a 54 Gy boost", [
        "Single-arm phase II, 102 eligible patients aged 3-24 (2004-2008), NGGCT or high-risk germinoma. 6 cycles alternating carboplatin/etoposide and ifosfamide/etoposide; second-look surgery for residual tumour or raised markers.",
        "Goldman S, Bouffet E, Fisher PG, et al. J Clin Oncol 2015;33(22):2464-2471. " + doi("10.1200/JCO.2014.59.5132") + ", " + pm(26101244) + ". Median follow-up 5.1 years.",
        "Response 69% (institutional) and 87% (central review). 5-year EFS 84%, overall survival 93%; in complete or partial responders, 3-year EFS 92% and overall survival 98%. Raised AFP tended to predict worse EFS (p=0.063). Of 15 second-look operations, only 2 found residual NGGCT. No treatment-related deaths.",
        "Conclusion: high response and excellent survival; the authors propose the regimen as the backbone for further studies.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4507465")], tags=["Not randomised"])
    acns1123 = E("COG ACNS1123, stratum 1 (Children's Oncology Group)", "response-based whole-ventricular RT 30.6 Gy and a 54 Gy boost, without CSI, for localised NGGCT", [
        "Single-arm phase II, closed early; 107 eligible, age 3-21. 6 cycles alternating carboplatin/etoposide and ifosfamide/etoposide; complete or partial responders (with or without second-look surgery) had reduced RT. 66 of 107 (61.7%) had reduced RT; the target was 77.",
        "Fangusaro J, et al. J Clin Oncol 2019;37(34):3283-3290. " + doi("10.1200/JCO.19.00701") + ", " + pm(31545689) + ".",
        "Reduced-RT group (66): 3-year PFS 87.8%, overall survival 92.4%, apparently similar to ACNS0122 (not powered for comparison). 8 relapsed (6 isolated spinal, 2 local and distant); all 8 involved the spine.",
        "Conclusion: reduced RT gave encouraging PFS in responders, but the spinal failures suggest stronger induction may be needed. Small study, closed early, short follow-up.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6900864")], tags=["Not randomised"])
    siop96 = E("SIOP CNS GCT 96, NGGCT cohort (multinational)", "cisplatin, etoposide and ifosfamide (PEI) x4, then focal RT 54 Gy (localised) or CSI 30 Gy and a 24 Gy boost (metastatic)", [
        "Prospective non-randomised trial, 149 NGGCT (116 localised, 33 metastatic). Neuro Oncol 2017 (" + pm(29048505) + "). Full author list and pages not confirmed.",
        "5-year PFS 72% and overall survival 82% (localised); 68% and 75% (metastatic). Of 27 relapses in localised disease, 14 were local, 6 combined and 7 distant. AFP over 1000 ng/mL: relapse 58% vs 22% (p=0.0003). Residual tumour at the end of treatment: relapse 50% vs 14% (p=0.0002).",
        "Conclusion: in localised disease CSI could be avoided without more relapses outside the field; chemotherapy and CSI remain the standard for metastatic disease.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5716085")], tags=["Not randomised"])
    guide = G("top", "SIOPE Brain Tumour Group (2024): germ cell tumours", [
        ("Radiotherapy", "RT is required for intracranial germ cell tumours, except completely resected pure mature teratomas. All patients treated with curative intent should have highly conformal RT, with quality assurance and peer review of volumes and plans.", ""),
    ], "From: Otth M, Scheinemann K, Ajithkumar T, et al. Overview of European standard clinical practice recommendations for multidisciplinary teams involved in the treatment of central nervous system tumours in children and adolescents. EJC Paediatric Oncology 2024;3:100166 ("
       + doi("10.1016/j.ejcped.2024.100166") + "). No evidence grades. Summarised in NeoRO's words.")
    write("CNS/NGGCT", "NGGCT: COG ACNS0122, COG ACNS1123 stratum 1, SIOP CNS GCT 96 NGGCT report; SIOPE 2024 general recommendation",
          D, [top, guide, S("top", "Newer prospective trials (no randomised trials exist)", [acns0122, acns1123, siop96])])


# ---------------------------------------------------------------- choroid plexus

def choroid():
    cpt = E("CPT-SIOP-2000 (SIOP, 23 countries)", "registry with randomised chemotherapy (carboplatin/etoposide/vincristine vs cyclophosphamide/etoposide/vincristine) for high-risk choroid plexus carcinoma, with age-adapted RT", [
        "158 patients registered 2000-2010 (papilloma 55, atypical papilloma 49, carcinoma 54). The randomisation was of chemotherapy only, open-label and small; the number randomised could not be confirmed. RT from age 3 after 2 cycles: focal 54 Gy in 30 fractions for non-metastatic carcinoma, atypical papilloma with residual, and metastatic papilloma; CSI 35.2 Gy in 22 fractions with boosts (54 Gy primary, 49.6 Gy metastases) for metastatic carcinoma or atypical papilloma.",
        "Wolff JE, Van Gool SW, Kutluk T, et al. J Neurooncol 2022;156(3):599-613. " + doi("10.1007/s11060-021-03942-0") + ".",
        "5-year overall survival / EFS: papilloma 100% / 92%; atypical papilloma 96% / 76%; carcinoma 65% / 41%.",
        "Carcinoma by arm (intention to treat): carboplatin-based overall survival 73%, PFS 62% vs cyclophosphamide-based 53% and 27% (PFS HR 2.6, p=0.032).",
        "Carcinoma, 2-year outcome with vs without RT: EFS 76.5% vs 47% (p=0.23); overall survival 96.7% vs 55% (p=0.052). 12 of 33 children with carcinoma under 3 were alive without RT.",
        "Conclusion: chemotherapy for carcinoma is feasible and effective, the carboplatin-based regimen gave better PFS, histological grade was the strongest prognostic factor, and some carcinomas were cured without RT.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/8860833")], tags=["Randomised for chemotherapy only"])
    note = HTML("after:Deferred_Radiation_in_Young_Children", "<p>In CPT-SIOP-2000 (final results 2022, entry above under Adjuvant Radiotherapy), RT was withheld under age 3, and 12 of 33 children with choroid plexus carcinoma under 3 were alive without RT.</p>")
    write("CNS/Choroid_Plexus", "Choroid plexus tumours: CPT-SIOP-2000 final results (randomised chemotherapy, age-adapted RT)",
          D, [S("after:Adjuvant_Radiotherapy", "Newer prospective data (no randomised RT trial)", [cpt]), note])


# ---------------------------------------------------------------- paediatric low-grade glioma

PLA = "Pilocytic_Astrocytoma"
OPG = "Optic_Pathway_Glioma"

NOPHO_SRC = ("From: Embring A, Skytta T, Engellau J, et al. NOPHO Radiotherapy Working Group consensus guidelines on radiotherapy for paediatric low-grade gliomas. Acta Oncol 2026;65:44815 ("
             + doi("10.2340/1651-226X.2026.44815") + ", " + pm(41693214) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12926702/", "PMC")
             + "). Expert consensus without formal grades. Summarised in NeoRO's words.")


def pilocytic():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>No randomised trial of RT exists in paediatric low-grade glioma. In COG ACNS0221, conformal RT to 54 Gy with a 5 mm CTV margin gave 5-year PFS of 71% with no marginal failures.</li>
<li>For BRAF V600-mutant tumours, dabrafenib plus trametinib beat carboplatin plus vincristine as first-line therapy in a randomised phase II trial (NEJM 2023).</li>
<li>Nordic (NOPHO) guidelines (2026) keep RT for selected cases: unresectable tumours, threatened vision, or progression on systemic therapy.</li>
<li>Randomised trials of targeted drugs vs chemotherapy (LOGGIC/FIREFLY-2, COG ACNS1833) have not reported.</li>
</ul>""")
    acns0221 = E("COG ACNS0221 (Children's Oncology Group)", "conformal RT 54 Gy with a 5 mm CTV margin for paediatric low-grade glioma", [
        "Single-arm phase II; 85 eligible, age 3-21 (median 13.6), NF1 excluded. 54 Gy in 30 fractions (60 IMRT, 25 3D-CRT). CTV = GTV + 5 mm, limited by anatomy; PTV 3-5 mm.",
        "Cherlow JM, Shaw DWW, Margraf LR, et al. Int J Radiat Oncol Biol Phys 2019;103(4):861-868. " + doi("10.1016/j.ijrobp.2018.11.004") + ", " + pm(30419305) + ". Median follow-up 5.15 years.",
        "5-year PFS 71%, overall survival 93%. No marginal failures (19 central, 4 distant). Tumours 5 cm or larger (HR 1.56) and non-pilocytic histology (HR 7.3) had worse overall survival; age under 10 did not affect PFS.",
        "Toxicity: 2 grade 4 and 2 grade 3 events; 2 ocular radiation events.",
        "Conclusion: a 5 mm CTV margin gives acceptable PFS without a high rate of marginal relapse; use in young children should be limited because of toxicity, and some pseudoprogression may have been counted as failure.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6548322")], tags=["Not randomised"])
    nopho = G("after:Juvenile_Pilocytic_Astrocytoma", "NOPHO guideline (2026): radiotherapy for paediatric low-grade glioma", [
        ("Indications", "RT is described as the most effective treatment for unresectable tumours but is kept for selected cases: unresectable disease, threatened vision, or progression on systemic therapy in sensitive sites. Early RT may be considered with high-risk features (diffuse astrocytoma histology, midbrain or hypothalamic site).", ""),
        ("Age and NF1", "Children under about 5-7 have more cognitive decline, and young age is a relative contraindication for large tumours. In NF1, generally avoid RT (second tumours, vasculopathy) except in very selected cases.", ""),
        ("Volumes", "GTV on T2/FLAIR and contrast T1; CTV = GTV + 5 mm (10 mm may be considered for infiltrative grade 2 tumours); include the tumour bed after partial resection.", ""),
        ("Dose", "50.4-54 Gy in 1.8 Gy fractions for cranial tumours; 50.4 Gy for spinal cord tumours; for large volumes a simultaneous boost of 45 Gy in 1.5 Gy fractions to the CTV and 54 Gy in 1.8 Gy fractions to the GTV. Disseminated disease: CSI 36 Gy in 1.8 Gy fractions (35.2 Gy in 1.6 Gy fractions in younger children) with boosts to 45-54 Gy.", ""),
        ("Technique", "Protons preferred where accessible, otherwise highly conformal fractionated stereotactic photons. Stop systemic therapy about 5 half-lives before RT. Pseudoprogression occurs in 29-40%; treat only if symptomatic.", ""),
        ("Selected constraints", "Brainstem Dmax (0.1 cc) 56.6 Gy; optic nerves and chiasm Dmax 55 Gy; cochlea mean under 35 Gy.", ""),
    ], NOPHO_SRC + " The SIOP-Europe Brain Tumour Group (Otth M et al. EJC Paediatric Oncology 2024;3:100166, " + doi("10.1016/j.ejcped.2024.100166")
       + ") likewise describes RT as indicated for progressive disease and not a first- or second-line approach; a separate SIOPe LGG Working Group recommendation (EJC Paediatric Oncology, December 2024) could be read only in abstract.")
    dt = E("Study G2201 (Novartis, NCT02684058)", "dabrafenib plus trametinib vs carboplatin plus vincristine, first-line, BRAF V600-mutant paediatric glioma", [
        "Randomised (2:1) open-label phase II, 110 children aged 1-17 (73 vs 37). Crossover allowed after progression.",
        "Bouffet E, Hansford JR, Garre ML, et al. N Engl J Med 2023;389(12):1108-1120. " + doi("10.1056/NEJMoa2303815") + ", " + pm(37733309) + ". Median follow-up 18.9 months.",
        "Response (independent review) 47% vs 11%, OR 7.19 (95% CI 2.30-22.40), p<0.001. Median PFS 20.1 vs 7.4 months, HR 0.31 (0.17-0.55).",
        "Toxicity: grade 3 or worse adverse events 47% vs 94%; stopping for adverse events 4% vs 18%.",
        "Conclusion: dabrafenib plus trametinib gave more responses, longer PFS and better safety than chemotherapy.",
    ], read=[("full text (UCL)", "https://discovery.ucl.ac.uk/10178270/1/nejmoa2303815.pdf")], tags=["Randomised phase II"])
    firefly1 = E("FIREFLY-1", "tovorafenib in relapsed or refractory BRAF-altered paediatric low-grade glioma", [
        "Single-arm phase II, 77 patients for efficacy. Kilburn LB, Khuong-Quang DA, Hansford JR, et al. Nat Med 2024;30(1):207-217. " + doi("10.1038/s41591-023-02668-y") + ", " + pm(37978284) + ". Response 67% (RANO-HGG) or 51% (RAPNO); median PFS 19.4 months; 7% stopped for toxicity.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10803270")], tags=["Not randomised"])
    ongoing = E("Ongoing randomised trials", "targeted therapy vs chemotherapy as first-line treatment", [
        "LOGGIC/FIREFLY-2 (NCT05566795): weekly tovorafenib vs chemotherapy, about 400 untreated patients under 25 with RAF-altered low-grade glioma; primary endpoint response.",
        "COG ACNS1833 (NCT04166409): selumetinib vs carboplatin and vincristine, non-inferiority, age 2-21, non-NF1 tumours without BRAF V600E; recruiting.",
    ], read=[("LOGGIC/FIREFLY-2 protocol (BMC Cancer)", "https://link.springer.com/10.1186/s12885-024-11820-x"), ("ACNS1833 (St Jude)", "https://www.stjude.org/care-treatment/clinical-trials/acns1833-low-grade-glioma.html")],
       tags=["Ongoing"])
    systemic = S("after:Juvenile_Pilocytic_Astrocytoma", "Systemic therapy: randomised and recent trials", [
        dt,
        xref(OPG, "Optic pathway glioma",
             "SIOP-LGG 2004 (Eur J Cancer 2017): adding etoposide to vincristine and carboplatin did not improve 5-year PFS (45.3% with vs 46.1% without) in 497 children."),
        firefly1, ongoing])
    write(PLA, "Pilocytic astrocytoma: COG ACNS0221 (5 mm CTV), NOPHO 2026 RT guideline, dabrafenib-trametinib randomised phase II (NEJM 2023), FIREFLY-1, ongoing LOGGIC/FIREFLY-2 and ACNS1833",
          D, [top, S("after:Juvenile_Pilocytic_Astrocytoma", "Conformal RT: prospective trial (no randomised RT trial exists)", [acns0221]), nopho, systemic])


def opg():
    siop = E("SIOP-LGG 2004 (SIOP-Europe)", "vincristine and carboplatin with vs without etoposide induction, childhood low-grade glioma", [
        "Randomized phase III, 497 children aged 16 or under without NF1 (249 vs 248), within an 18-month programme. 59 later had RT for progression; RT doses were not reported.",
        "Gnekow AK, Walker DA, Kandels D, et al. Eur J Cancer 2017;81:206-225. " + doi("10.1016/j.ejca.2017.04.019") + ", " + pm(28649001) + ".",
        "5-year PFS 46.1% vs 45.3%; 5-year overall survival 89.2% vs 88.8%; stopped for futility (p=0.28). Response 46% vs 41%.",
        "Conclusion: etoposide added nothing; vincristine and carboplatin remain the first-line standard. Infants with diencephalic syndrome and early progressors need new treatments.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5517338")])
    chemo = S("after:Chemotherapy", "Newer randomised trials of systemic therapy", [
        siop,
        xref(PLA, "Pilocytic astrocytoma",
             "Dabrafenib plus trametinib vs carboplatin plus vincristine for BRAF V600-mutant paediatric glioma (N Engl J Med 2023): response 47% vs 11%, median PFS 20.1 vs 7.4 months (HR 0.31). Randomised trials of tovorafenib and selumetinib are ongoing."),
    ])
    rt = S("after:Radiation", "Newer RT evidence and guidance", [
        xref(PLA, "Pilocytic astrocytoma",
             "COG ACNS0221 (2019): conformal RT 54 Gy with a 5 mm CTV margin in 85 children (NF1 excluded) gave 5-year PFS 71% with no marginal failures."),
        xref(PLA, "Pilocytic astrocytoma",
             "NOPHO guideline (2026): RT for selected cases such as threatened vision or progression on systemic therapy; 50.4-54 Gy in 1.8 Gy fractions, CTV = GTV + 5 mm; optic nerve and chiasm Dmax 55 Gy; generally avoid RT in NF1."),
    ])
    write(OPG, "Optic pathway glioma: SIOP-LGG 2004 randomised trial; links to dabrafenib-trametinib trial, COG ACNS0221 and NOPHO 2026 RT guideline",
          D, [chemo, rt])


# ---------------------------------------------------------------- retinoblastoma

def retinoblastoma():
    note = HTML("top", "<p><b>Checked in December 2026.</b> NeoRO searched for randomised trials and new guidelines on radiotherapy for retinoblastoma and found none; RT is now rarely used for intraocular disease. The most relevant newer data, below, are a single-arm COG trial in extraocular disease and a small retrospective series. "
                "Results of COG ARET0332 (adjuvant chemotherapy after enucleation, described under Treatment) were not found.</p>")
    aret = E("COG ARET0321 (Children's Oncology Group, NCT00554788)", "intensive multimodality therapy for extraocular retinoblastoma", [
        "Single-arm strata compared with historical controls, 57 evaluable: regional disease (stages II/III, 19), metastatic without CNS involvement (IVa, 18), CNS involvement (IVb, 20). Induction with vincristine, cisplatin, cyclophosphamide and etoposide. Stages II/III: involved-field RT 45 Gy. Stages IVa/IVb with at least partial response: high-dose carboplatin, thiotepa and etoposide with stem-cell rescue; RT for residual tumour (dose not given in the source read).",
        "Dunkel IJ, et al. J Clin Oncol 2022. " + doi("10.1200/JCO.21.02337") + ".",
        "3-year EFS and overall survival 88.1% (stages II/III); 3-year EFS and overall survival 76.7% (IVa); 3-year EFS 14.2% and overall survival 12.3% (IVb). Toxicity was significant, with 2 therapy-related deaths.",
        "Conclusion: intensive multimodality therapy is highly effective for regional extraocular disease; better treatment is needed for CNS involvement.",
    ], read=[("ASCO Post", "https://ascopost.com/news/july-2022/cog-trial-of-intensive-multimodality-therapy-for-extraocular-retinoblastoma/")],
       tags=["Not randomised", "Read in a news report; paper not opened"])
    sait = E("MSKCC stage 4a metastatic retinoblastoma (Sait 2023)", "high-dose chemotherapy with stem-cell rescue, with or without involved-field RT to bone", [
        "Retrospective, 24 patients; involved-field RT 21-45 Gy in 12. No bone relapse at original sites in the 20 with bone disease, with or without RT, but 4 of the 12 irradiated children developed in-field osteosarcoma (3.9-14 years later). 5-year overall survival 81%. "
        "Sait SF, et al. Pediatr Blood Cancer 2023;70(1):e29921. " + doi("10.1002/pbc.29921") + ", " + pm(35934994) + ". The authors judged RT unnecessary for bone control in this setting (small, retrospective).",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9701149")], tags=["Not randomised"])
    write("Retinoblastoma", "Retinoblastoma: reviewed December 2026, no randomised RT trials; COG ARET0321 (extraocular disease) and in-field osteosarcoma after bone RT (Sait 2023)",
          D, [note, S("after:Treatment", "Extraocular retinoblastoma: prospective trial", [aret]),
              S("after:Secondary_Malignancies_after_RT", "Second cancers after RT to bone metastases", [sait])])


def main():
    mb_randomized()
    mb_therapy()
    mb_overview()
    mb_staging()
    mb_protons()
    cns_pnet()
    pineal()
    atrt()
    nggct()
    choroid()
    pilocytic()
    opg()
    retinoblastoma()


if __name__ == "__main__":
    main()
