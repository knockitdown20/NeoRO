"""Rectum C: organ preservation, local excision, watch-and-wait, contact X-ray / brachytherapy boost,
immunotherapy (dMMR and pMMR). NeoRO rectum update, December 2026.

Every figure comes from /home/claude/notes/rectum_C_organ_preservation.md (research session of
23 December 2026); the source of each entry is in its "Read at" line. Merged by gen_rectum.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from rectum_common import PL, GR, refs

OVERVIEW = wiki("Rectum/Overview", "Overview page")

# ============================================================== RT dose escalation (Neoadjuvant_RT)

DANISH_HDR = E("Danish endorectal HDR brachytherapy boost trial (Danish Colorectal Cancer Group South, Vejle; Jewish General Hospital, Montreal)",
    "chemoradiotherapy 50.4 Gy in 28 fractions with vs without an endorectal HDR brachytherapy boost of 10 Gy in 2 fractions, resectable T3-T4 rectal cancer with MRI circumferential margin of 5 mm or less", [
    "Randomised phase III; 248 patients randomised March 2005 - November 2008. Both arms: 50.4 Gy in 28 fractions to tumour and pelvic nodes with oral tegafur-uracil (Uftoral 300 mg/m2) and L-leucovorin 22.5 mg/day on treatment days, then surgery. Primary endpoint: pCR; secondary OS, PFS, freedom from locoregional failure.",
    "Primary report: Dose-effect relationship in chemoradiotherapy for locally advanced rectal cancer: a randomized trial comparing two radiation doses. Int J Radiat Oncol Biol Phys 2012;84(4) (authors and pages not seen). "
    + PL("Dose-effect relationship in chemoradiotherapy for locally advanced rectal cancer: a randomized trial comparing two radiation doses", "Jakobsen", 2012, pmid=22592048) + ".",
    "Long-term report: Appelt AL, Vogelius IR, Ploen J, Rafaelsen SR, Lindebjerg J, Havelund BM, Bentzen SM, Jakobsen A. Long-term results of a randomized trial in locally advanced rectal cancer: no benefit from adding a brachytherapy boost. Int J Radiat Oncol Biol Phys 2014;90(1):110-8. "
    + PL("Long-term results of a randomized trial in locally advanced rectal cancer: no benefit from adding a brachytherapy boost", "Appelt", 2014, pmid=25015203) + ".",
    ("Outcomes (standard vs brachytherapy boost):", [
        "2012 report: pCR 18% in both arms (intention to treat, not significant). T3 tumours: R0 resection 90% vs 99%, p=0.03; major response (TRG 1-2) 29% vs 44%, p=0.04.",
        "2014 report (224 Danish patients, 221 analysable: 111 vs 110; median follow-up 5.4 years): 5-year OS 70.6% vs 63.6% (HR 1.24, p=0.34); 5-year PFS 63.9% vs 52.0% (HR 1.22, p=0.32); 5-year freedom from locoregional failure 93.9% vs 85.7% (HR 2.60, p=0.06); stoma prevalence did not differ. Confidence intervals not read.",
    ]),
    "Toxicity: no significant difference in toxicity or surgical complications (2012 abstract; no percentages read).",
    "Conclusion: the boost increased major tumour response by about 50% in T3 tumours, but at 5 years gave no benefit in OS, PFS or locoregional control; better regression did not translate into clinical benefit when followed by high-quality surgery.",
], read=[("pubmed.gov abstract (2012)", "https://www.pubmed.gov/22592048/"),
         ("OSTI record (2012)", "https://www.osti.gov/scitech/biblio/22149631"),
         ("qxmd (title)", "https://www.qxmd.com/r/22592048"),
         ("OSTI record (2014)", "https://www.osti.gov/scitech/biblio/22420415-long-term-results-randomized-trial-locally-advanced-rectal-cancer-benefit-from-adding-brachytherapy-boost"),
         ("BVS record (2014 citation)", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-25015203")],
   tags=["Abstract only"])

RECTAL_BOOST = E("RECTAL-BOOST (Netherlands, PLCRC cohort, 2 centres; NCT01951521)",
    "chemoradiotherapy 50 Gy in 25 fractions with capecitabine, with vs without a preceding external-beam tumour boost of 15 Gy in 5 fractions, locally advanced rectal cancer", [
    "Randomised phase II within a cohort (trials-within-cohorts design); 128 randomised (64 vs 64); 51/64 (79.7%) in the boost arm accepted the boost (5 x 3 Gy without chemotherapy in the week before chemoradiotherapy). Primary endpoint: pCR (ypT0N0) at planned surgery at 12 weeks, or 2-year sustained cCR in organ-preservation patients (amended from pCR alone).",
    "Couwenberg AM, Burbach JPM, Berbee M, et al. Efficacy of dose-escalated chemoradiation on complete tumor response in patients with locally advanced rectal cancer (RECTAL-BOOST): a phase 2 randomized controlled trial. Int J Radiat Oncol Biol Phys 2020;108(4):1008-1018. "
    + PL("Efficacy of Dose-Escalated Chemoradiation on Complete Tumor Response in Patients with Locally Advanced Rectal Cancer (RECTAL-BOOST): A Phase 2 Randomized Controlled Trial", "Couwenberg", 2020, doi="10.1016/j.ijrobp.2020.06.013") + ".",
    ("Outcomes (boost vs control); watch-and-wait patients followed 2 years:", [
        "pCR or sustained cCR 23/64 (35.9%; 95% CI 24.3-48.9) vs 24/64 (37.5%; 25.7-50.5); OR 0.94 (0.46-1.92), p=0.86.",
        "Organ (sphincter) preservation 36/64 (56.3%) vs 22/64 (34.4%); OR 2.46 (1.20-5.01), p=0.01 (authors caution possible selection bias).",
        "Mandard TRG 1-2 in operated patients 34/49 (69.4%) vs 24/53 (45.3%); OR 2.74 (1.21-6.18), p=0.02. MRI ycT0 (near) ycN0 18/64 (28.1%) vs 12/64 (18.8%), p=0.21.",
    ]),
    "Toxicity: acute grade 3 6/64 (9.4%) vs 5/64 (7.8%), p=0.75; 2 grade 4 events in the boost arm, none in control; no grade 5. Clavien-Dindo grade 3 postoperative complications 14/53 (26.4%) vs 11/57 (19.3%), p=0.50; one 30-day death after APR in the boost arm (judged unrelated). QoL summary score lower with the boost at 3 months (mean difference -7.54, 95% CI -12.09 to -2.99, p=0.001), similar at 6 and 12 months.",
    "Conclusion: a 15 Gy external-beam boost before standard chemoradiotherapy did not increase pCR or sustained cCR; the authors see no current role for this strategy with planned surgery, but the high regression rate justifies further study for organ preservation.",
], read=[("White Rose eprints full-text PDF", "https://eprints.whiterose.ac.uk/162483/8/Efficacy%20of%20Dose-Escalated%20Chemoradiation%20on.pdf")],
   tags=["Randomised phase II"])

# ============================================================== Organ preservation (Neoadjuvant_RT)

OPERA = E("OPERA (ICORG/Lyon-Nice consortium, France/UK/Switzerland; NCT02505750)",
    "chemoradiotherapy (45 Gy in 25 fractions with capecitabine) followed by an external-beam boost of 9 Gy in 5 fractions vs a contact X-ray brachytherapy (CXB, Papillon) boost of 90 Gy in 3 fractions, operable cT2-cT3a/b low-mid rectal adenocarcinoma below 5 cm, cN0 or nodes of 8 mm or less", [
    "Randomised, multicentre, open-label phase III at 17 centres (8 offered contact therapy); 148 randomised 1:1 (74 vs 74) June 2015 - June 2020; 7 withdrew consent, 141 in the primary efficacy analysis (A 69, B 72). Capecitabine 825 mg/m2 twice daily. CXB given before external-beam RT for tumours below 3 cm, after it for larger tumours. Stratified by centre, cT2 vs cT3a/b and distance from the anal verge (below 6 vs 6 cm or more). Primary endpoint: 3-year organ preservation. (Same group as the Lyon R96-02 contact boost trial in the RT dose escalation section.)",
    "Gerard JP, Barbet N, Schiappa R, et al. Neoadjuvant chemoradiotherapy with radiation dose escalation with contact x-ray brachytherapy boost or external beam radiotherapy boost for organ preservation in early cT2-cT3 rectal adenocarcinoma (OPERA): a phase 3, randomised controlled trial. Lancet Gastroenterol Hepatol 2023;8:356-367. "
    + PL("Neoadjuvant chemoradiotherapy with radiation dose escalation with contact x-ray brachytherapy boost or external beam radiotherapy boost for organ preservation in early cT2-cT3 rectal adenocarcinoma (OPERA): a phase 3, randomised controlled trial", "Gerard", 2023, pmid=36801007, doi="10.1016/S2468-1253(22)00392-2") + ". 5-year update: ESMO 2024, abstract 508MO (Ann Oncol 2024 suppl.).",
    ("Outcomes (external-beam boost vs CXB boost), median follow-up 38.2 months (IQR 34.2-42.5) in the 2023 paper and 61.1 months in the 5-year update:", [
        "3-year organ preservation 59% (95% CI 48-72) vs 81% (72-91); HR 0.36 (0.19-0.70), p=0.0026. Tumours below 3 cm: 63% (47-84) vs 97% (91-100), HR 0.07 (0.01-0.57), p=0.012. Tumours 3 cm or more: 55% (41-74) vs 68% (54-85), HR 0.54 (0.26-1.10), p=0.11.",
        "Clinical complete or near-complete response at weeks 14-24 (figures from the ESMO 2024 5-year abstract): 65.7% (44 patients) vs 94.3% (66), p less than 0.001.",
        "5-year organ preservation 56% vs 79%, p=0.004; tumours below 3 cm 54% vs 93%.",
        "5-year local relapse (regrowth) 39% vs 17%, p=0.1; 28 local regrowths in total, 3 after 3 years. 5-year distant metastasis 14% vs 13% (not significant). OS and DFS not read.",
    ]),
    "Toxicity: early grade 2-3 adverse events 21 (30%) vs 30 (42%), p=1.0; proctitis 4 (6%) vs 9 (13%); radiation dermatitis 7 (10%) vs 2 (3%). Late grade 1-2 rectal bleeding (telangiectasia) 5/43 (12%) vs 37/59 (63%), p less than 0.0001, subsiding after 3 years. 5-year abstract: bowel function was not worsened by the CXB boost. A commentary notes no late fistulas or perforations.",
    "Conclusion: the CXB boost increased 3-year organ preservation, mainly in tumours below 3 cm, and the benefit was maintained at 5 years; late regrowths after 3 years justify close surveillance for 5 years. A German commentary (Dunst and von Wieding) suggests the effect is probably a dose effect rather than one of the technique, and notes that few centres have the device.",
], read=[("cancer.fr Nota Bene bulletin 554 (abstract summary of the Lancet GH paper)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-554/tra202/neoadjuvant-chemoradiotherapy-with-radiation-dose-escalation-with-contact-x-ray-brachytherapy-boost-or-external-beam-radiotherapy-boost-for-organ-p"),
         ("Dunst and von Wieding commentary, Strahlenther Onkol 2023;199(8):784-786 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10361854/"),
         ("ESMO 2024 abstract 508MO", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/organ-preservation-in-early-rectal-adenocarcinoma-5-year-results-of-the-randomized-opera-trial"),
         ("cancer.fr bulletin 625", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-625/a-phase-iii-randomized-trial-on-the-addition-of-a-contact-x-ray-brachytherapy-boost-to-standard-neoadjuvant-chemo-radiotherapy-for-organ-preservati")],
   tags=["Figures from a secondary report", "5-year data: Congress report only"])

MORPHEUS = E("MORPHEUS (McGill/Jewish General Hospital, Montreal; NCT03051464)",
    "pelvic chemoradiotherapy 45 Gy in 25 fractions followed by an external-beam boost of 9 Gy in 5 fractions vs an image-guided adaptive endorectal HDR brachytherapy boost (IGAEBT) of 30 Gy in 3 weekly fractions, operable cT2-3ab N0 M0 rectal cancer", [
    "Open-label randomised phase II-III (1:1), planned 146 patients; this is the pre-planned interim analysis of 40 (20 per arm). Concurrent 5-FU or capecitabine. Primary endpoint: TME-free survival (intention to treat).",
    "Garant A, Vasilevsky C-A, Boutros M, et al. MORPHEUS phase II-III study: a pre-planned interim safety analysis and preliminary results. Cancers (Basel) 2022;14(15):3665. "
    + PL("MORPHEUS Phase II-III Study: A Pre-Planned Interim Safety Analysis and Preliminary Results", "Garant", 2022, doi="10.3390/cancers14153665") + ".",
    ("Outcomes (external-beam boost vs IGAEBT), median follow-up 1.3 years (IQR 0.8-2.6) for the primary outcome:", [
        "cCR 10/20 (50%) vs 18/20 (90%).",
        "2-year TME-free survival 38.6% (95% CI 16.5-60.6) vs 76.6% (56.1-97.1); HR unadjusted 0.23 (0.07-0.71), p=0.011; adjusted 0.13 (0.03-0.50), p=0.003.",
        "TME in 12 vs 2 patients; one salvage TEM per arm.",
    ]),
    "Toxicity (median follow-up 2.4 years): any chemoradiotherapy toxicity 18 (90%) vs 15 (75%); diarrhoea 17 (85%) vs 10 (50%), none grade 3 or more; radiodermatitis 16 (80%) vs 12 (60%), grade 3 or more 1 (5%) each; proctitis in the IGAEBT arm 18 (90%): grade 1 13 (65%), grade 2 3 (15%), grade 3 or more 2 (10%). Deaths 0 vs 2 (both classed as cancer deaths in the text: heart failure during treatment, myocardial infarction awaiting salvage surgery).",
    "Conclusion: radiation intensification with IGAEBT is feasible, with preliminary higher TME-free survival than an external-beam boost; the efficacy boundary was not crossed and the sample is small, so confirmation is needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9367346")],
   tags=["Randomised phase II (phase II-III, interim)", "Early results only"])

STAR_TREC = E("STAR-TREC (UK/Netherlands/Sweden/Denmark/Belgium, 37 sites)",
    "long-course chemoradiotherapy (50 Gy in 25 fractions with capecitabine) vs short-course RT (25 Gy in 5 fractions) for response-adapted organ preservation, and vs primary TME, MRI-staged T1-T3b N0 rectal adenocarcinoma of 40 mm or less", [
    "Partially randomised phase II/III. Phase II: randomised to long-course chemoradiotherapy organ preservation (LCCRT), short-course RT organ preservation (SCRT) or primary TME. Phase III: patients chose organ preservation or TME; those choosing organ preservation were randomised LCCRT vs SCRT. Response-adapted: active surveillance after cCR, transanal local excision for small residual tumour, TME for poor response. 503 enrolled June 2017 - April 2024. Expanded 12-month analysis: 426 recruited before 8 August 2023 (120 phase II + 306 phase III), modified intention to treat 409 (LCCRT 163, SCRT 168, primary TME 78). Bayesian analysis. Phase III primary endpoint (successful organ preservation at 30 months) not yet reported.",
    "Bach SP, Sebag-Montefiore D, Homer V, et al. Chemoradiotherapy versus short-course radiotherapy for response-adapted organ preservation in early and intermediate stage rectal cancer (STAR-TREC): 12-month results of an international, randomised, phase II/III trial. Lancet Oncol 2026;27(9):1120-1132. "
    + PL("Chemoradiotherapy versus short-course radiotherapy for response-adapted organ preservation in early and intermediate stage rectal cancer (STAR-TREC): 12-month results of an international, randomised, phase II/III trial", "Bach", 2026, doi="10.1016/S1470-2045(26)00228-7") + ".",
    ("Outcomes (LCCRT vs SCRT), 12-month interim analysis:", [
        "Phase II: median TME-free survival not reached vs 7.6 months; HR 3.7 (95% CI 1.7-8.0), posterior probability of superiority above 99.5%. Overall 12-month TME-free survival in phase II 60% (47/78).",
        "Expanded analysis: 12-month TME-free survival 78.5% (95% CI 72.4-85.1) vs 60.6% (53.6-68.4); HR 1.90 (1.29-2.81).",
        "ASCO Post report: cCR 64% vs 36%; conversion to TME before surveillance 17% vs 33%; non-operative management 57% vs 32%; transanal local excision 20% vs 31%; no notable differences in pelvic tumour control, MFS, DFS or OS at 12 months.",
        "UCL counts at 12 months: cancer-free without further treatment 93/163 (57.1%) vs 53/168 (31.5%); rectum-preserving surgery 35 (21.5%) vs 49 (29.2%); radical surgery 35 (21.5%) vs 66 (39.3%).",
    ]),
    "Toxicity: grade 3-4 serious gastrointestinal adverse events 4 (2%) LCCRT, 6 (4%) SCRT, 6 (8%) TME; procedural complications 3 (2%), 5 (3%), 5 (6%); one death (TME arm, anastomotic leak). ASCO Post: grade 3 or higher serious adverse events 8% with organ preservation vs 19% with primary TME; among patients without a stoma, bowel function was better with organ preservation than with TME.",
    "Conclusion: LCCRT appears more effective than SCRT for organ preservation at 12 months; organ preservation may reduce toxicity compared with primary TME; the 30-month endpoint is pending, and the phase III comparison with TME is non-randomised (patient preference), so selection bias is possible.",
], read=[("White Rose eprints record (abstract)", "https://eprints.whiterose.ac.uk/id/eprint/241610/"),
         ("ASCO Post 8 Sep 2026", "https://ascopost.com/articles/2026/09-september/long-course-chemoradiotherapy-shows-early-organ-preservation-advantage-in-rectal-cancer/"),
         ("UCL news Aug 2026", "https://www.ucl.ac.uk/news/2026/aug/rectal-cancer-patients-could-be-spared-surgery")],
   tags=["Randomised phase II (phase III part randomised only between organ-preservation arms)", "Early results only"])

OPRA_LT = E("OPRA long-term (MSKCC-led, USA)",
    "induction chemotherapy then chemoradiotherapy (INCT-CRT) vs chemoradiotherapy then consolidation chemotherapy (CRT-CNCT), then TME or watch-and-wait by response, stage II/III rectal adenocarcinoma", [
    "Long-term report of the randomised phase II OPRA trial described above; 324 patients (INCT-CRT 158, CRT-CNCT 166). Chemotherapy: 8 x 2-weekly FOLFOX-type or 5 x 3-weekly CAPOX. RT 45 Gy in 25 fractions to the pelvis with a boost to 50-56 Gy to the primary and involved nodes. Median follow-up 5.1 years (IQR 3.5-5.7).",
    "Verheij FS, Omer DM, Williams H, et al. Long-term results of organ preservation in patients with rectal adenocarcinoma treated with total neoadjuvant therapy: the randomized phase II OPRA trial. J Clin Oncol 2024;42(5):500-506. "
    + PL("Long-Term Results of Organ Preservation in Patients With Rectal Adenocarcinoma Treated With Total Neoadjuvant Therapy: The Randomized Phase II OPRA Trial", "Verheij", 2024, pmid=37883738, doi="10.1200/JCO.23.01208") + ".",
    ("Outcomes (5-year, INCT-CRT vs CRT-CNCT):", [
        "DFS 71% (95% CI 64-79) vs 69% (62-77), p=0.68; OS 88% (83-94) vs 85% (79-91), p=0.25; DMFS 80% (74-87) vs 78% (71-85), p=0.64; LRFS 94% (90-98) vs 90% (85-96), p=0.35.",
        "TME-free survival 39% (32-48) vs 54% (46-62), p=0.012.",
        "Watch-and-wait (225 patients): regrowth 81 (36%): 46/105 (44%) vs 35/120 (29%); 94% of regrowths within 2 years and 99% within 3 years of restaging. Regrowth by restaging response: cCR 27/123 (22%), near-complete 49/94 (52%), incomplete 5/8 (63%).",
        "TME after regrowth vs TME at restaging: 5-year DFS 64% (95% CI 53-78) in both, p=0.94; R0 91% (58/64) vs 90% (64/71), p=1.0; sphincter-preserving surgery 44% (28/64) vs 55% (39/71), p=0.23.",
    ]),
    "Conclusion: long-term organ preservation was achieved in about half of patients with total neoadjuvant therapy; consolidation chemotherapy after chemoradiotherapy gave higher TME-free survival than induction chemotherapy, with similar DFS; delayed TME after regrowth did not compromise DFS.",
], read=[("eScholarship full-text PDF", "https://escholarship.org/content/qt0br1841c/qt0br1841c.pdf")],
   tags=["Randomised phase II"])

GRECCAR2 = E("GRECCAR 2 (France, 15 centres; NCT00427375)",
    "local excision (completion TME if ypT2-3) vs TME after good clinical response (residual tumour of 2 cm or less) to chemoradiotherapy, low rectal cancer within 8 cm of the anal verge, T2-T3, up to 4 cm, N0-1", [
    "Randomised, open-label, multicentre phase III; 186 enrolled, 148 good responders randomised 1:1, 145 analysed (local excision 74, TME 71). Chemoradiotherapy 50 Gy in 25 fractions over 5 weeks with fluorouracil-based chemotherapy; surgery about 8 weeks later. Optional adjuvant FOLFOX for 6 months for ypN1 after TME. Primary endpoint: 2-year composite of death, recurrence, severe morbidity and side effects.",
    "Rullier E, Vendrely V, Asselineau J, et al. Organ preservation with chemoradiotherapy plus local excision for rectal cancer: 5-year results of the GRECCAR 2 randomised trial. Lancet Gastroenterol Hepatol 2020;5:465-74. "
    + PL("Organ preservation with chemoradiotherapy plus local excision for rectal cancer: 5-year results of the GRECCAR 2 randomised trial", "Rullier", 2020, pmid=32043980, doi="10.1016/S2468-1253(19)30410-8") + ". 2-year primary report: Rullier E, et al. Lancet 2017;390:469-79 (abstract summary read only).",
    ("Outcomes (local excision vs TME), median follow-up 60 months:", [
        "2-year composite primary endpoint (modified intention to treat): 41/73 (56%) vs 33/69 (48%); OR 1.33 (95% CI 0.62-2.86), p=0.43; no difference in any component. 26/74 (35%) local excision patients had completion TME for ypT2-3.",
        "5-year local recurrence 7% (95% CI 3-16) vs 7% (3-16), adjusted HR 0.71 (0.19-2.58), p=0.60; uncontrolled local recurrence 3% (1-12) vs 4% (1-13), HR 0.48 (0.08-2.90), p=0.42.",
        "5-year metastatic disease 18% (11-30) vs 19% (11-31), HR 0.86 (0.36-2.06), p=0.73.",
        "5-year OS 84% (73-91) vs 82% (71-90), HR 0.92 (0.38-2.22), p=0.85; DFS 70% (58-79) vs 72% (60-82), HR 0.87 (0.44-1.72), p=0.68; cancer-specific mortality 7% (3-17) vs 10% (5-20), HR 0.65 (0.17-2.49), p=0.53.",
        "Local excision patients with ypT2-3 (n=33): local recurrence 7%, metastases 29%, OS 83%, DFS 62%.",
    ]),
    "Toxicity: no quantitative morbidity or function data in the 5-year paper; it states that completion TME after local excision carries more morbidity than primary TME.",
    "Conclusion: superiority of local excision for the 2-year composite endpoint was not shown, mainly because many patients needed completion TME; at 5 years there was no evidence of a difference in oncological outcome between local excision and TME in selected patients with small T2-T3 low rectal cancer and good clinical response.",
], read=[("ICM Montpellier PDF of the full paper", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202020%20GRECCAR%202.pdf"),
         ("pubmed.gov abstract", "https://www.pubmed.gov/32043980/"),
         ("cancer.fr bulletin 343 (2017 Lancet abstract)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-343/tra303/organ-preservation-for-rectal-cancer-greccar-2-a-prospective-randomised-open-label-multicentre-phase-3-trial")],
   tags=["2017 primary-endpoint figures from an abstract summary only"])

GRECCAR12 = E("GRECCAR 12 (France; NCT02514278)",
    "induction FOLFIRINOX (4 cycles every 2 weeks) then chemoradiotherapy (50 Gy with capecitabine) vs chemoradiotherapy alone, then local excision, surgery or organ preservation by response, cT2-T3 N0-1 M0 rectal cancer of 4 cm or less within 10 cm of the anal verge", [
    "Randomised phase III; 214 analysed (104 induction chemotherapy + chemoradiotherapy, 110 chemoradiotherapy alone; 218 in the Methods). Primary endpoint: organ preservation rate at 1 year after surgery. Secondary: cCR, local recurrence, 2-year DFS.",
    "Vendrely V, ... Rullier E. Organ preservation in rectal cancer: the GRECCAR12 randomized phase 3 trial (NCT02514278). ESTRO 2024 proffered paper, abstract 1929 (abstract book p. S1533). No peer-reviewed paper found.",
    ("Outcomes (induction FOLFIRINOX vs chemoradiotherapy alone):", [
        "pCR 45% vs 28% (OR 2.13; 95% CI 1.16-3.91) in the ESTRO abstract.",
        "1-year organ preservation 71.7% vs 62.7% (OR 1.88; 95% CI 0.99-3.57; p=0.056; not significant).",
        "3-year OS 95% and recurrence-free survival 86% overall, with no significant difference between arms.",
    ]),
    "Toxicity: compliance to induction chemotherapy 96.1%; grade 3 or higher adverse events (mainly diarrhoea and neutropenia) in 29% of induction patients.",
    "Conclusion (no conclusion section read): induction FOLFIRINOX increased pCR; the increase in 1-year organ preservation did not reach significance.",
], read=[("ESTRO 2024 Abstract Book p. 1540", "https://user-swndwmf.cld.bz/ESTRO-2024-Abstract-Book/1540/"),
         ("Ben Dhia et al. review, Acta Oncol 2025 (PMC11794997)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11794997/")],
   tags=["Abstract only", "Congress report only"])

TREC = E("TREC (UK, 21 tertiary centres; ISRCTN14422743)",
    "organ preservation with short-course RT (25 Gy in 5 fractions) then transanal endoscopic microsurgery (TEM) after 8-10 weeks vs TME without preoperative RT, early rectal adenocarcinoma T2 or lower, N0, up to 30 mm", [
    "Randomised, open-label feasibility study (randomised phase II) with a non-randomised registry (organ preservation where randomisation was judged inappropriate); 55 randomised 1:1 at 15 sites (27 organ preservation, 28 TME). Primary endpoint: feasibility (cumulative randomisation at 12, 18 and 24 months). Secondary: safety, organ preservation, recurrence, DFS, OS, QoL (EORTC QLQ-C30, CR29). Not powered for oncological outcomes.",
    "Bach SP, Gilbert A, Brock K, et al. Radical surgery versus organ preservation via short-course radiotherapy followed by transanal endoscopic microsurgery for early-stage rectal cancer (TREC): a randomised, open-label feasibility study. Lancet Gastroenterol Hepatol 2021;6(2):92-105. "
    + PL("Radical surgery versus organ preservation via short-course radiotherapy followed by transanal endoscopic microsurgery for early-stage rectal cancer (TREC): a randomised, open-label feasibility study", "Bach", 2021, doi="10.1016/S2468-1253(20)30333-2") + ".",
    ("Outcomes (organ preservation vs TME), median follow-up 4.28 years (IQR 3.27-5.02) randomised, 4.07 years registry:", [
        "Organ preservation 19/27 (70%) vs 1 (3%); complete response 8/27 (30%); early conversion to TME after TEM 5/27 (19%).",
        "Local recurrence 3/27 (11%) with organ preservation (2 isolated and salvageable), none after TME; isolated systemic metastasis 3/27 (11%) vs 2/28 (7%); 3-year local-recurrence-free rate 91% (95% CI 79-100) with organ preservation.",
        "DFS HR 2.32 (95% CI 0.77-6.95), p=0.12; OS HR 1.95 (0.47-8.16), p=0.35.",
        "QoL at 36 months favoured organ preservation (e.g. differences: body image 25.7, stool frequency 16.3, night stool frequency 25.4, embarrassment about bowel function 31.7; exploratory Bayesian probability of superiority of 90% or more for several domains).",
        "Registry (n=61, older, median 74 years): organ preservation 56/61 (92%); complete response 25/61 (41%); local recurrence 6/60 (10%); systemic recurrence 6/60 (10%); 3-year local-recurrence-free rate 91% (84-99).",
    ]),
    "Toxicity: serious adverse events 4/27 (15%) vs 11/28 (39%), p=0.04; no 30-day deaths; one death within 6 months in the organ-preservation arm after conversion to TME with anastomotic leak.",
    "Conclusion: organ preservation by short-course RT and TEM was feasible and acceptable, with less serious morbidity and better QoL than TME; larger randomised trials (STAR-TREC) are needed to establish oncological safety.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/7802515"),
         ("White Rose record (citation)", "https://eprints.whiterose.ac.uk/170564")],
   tags=["Randomised phase II (feasibility)"])

# ============================================================== Immunotherapy (Neoadjuvant_RT, after Organ_Preservation)

CERCEK22 = E("MSKCC dostarlimab dMMR trial, first report (NCT04165772)",
    "single-agent dostarlimab (anti-PD-1) 500 mg every 3 weeks for 6 months, mismatch-repair-deficient (dMMR) stage II/III rectal adenocarcinoma", [
    "Single-group prospective phase II; 16 enrolled and treated, 12 completed 6 months with 6 months or more of follow-up (planned 30). Chemoradiotherapy (50.4 Gy in 28 fractions with capecitabine) and TME planned only if no cCR; patients with cCR proceed to non-operative follow-up.",
    "Cercek A, Lumish M, Sinopoli J, et al. PD-1 blockade in mismatch repair-deficient, locally advanced rectal cancer. N Engl J Med 2022;386(25):2363-2376. "
    + PL("PD-1 Blockade in Mismatch Repair-Deficient, Locally Advanced Rectal Cancer", "Cercek", 2022, pmid=35660797, doi="10.1056/NEJMoa2201445") + ".",
    ("Outcomes, median follow-up 12 months (range 6-25) in the 12 evaluable patients:", [
        "cCR 12/12 (100%; 95% CI 74-100); no patient had received chemoradiotherapy or surgery at reporting; no progression or recurrence; all 16 alive.",
    ]),
    "Toxicity: any-grade adverse events 12/16 (75%; 95% CI 48-92); no grade 3 or higher events; common grade 1-2 events were rash or dermatitis, pruritus, fatigue and nausea.",
    "Conclusion: dMMR locally advanced rectal cancer was highly sensitive to single-agent PD-1 blockade; longer follow-up is needed to judge durability.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/9492301")],
   tags=["Single-arm phase II", "Early results only"])

CERCEK25 = E("MSKCC dostarlimab dMMR trial, expanded report (NCT04165772)",
    "neoadjuvant dostarlimab for 6 months, stage I-III dMMR solid tumours: cohort 1 locally advanced rectal cancer, cohort 2 non-rectal dMMR tumours (gastro-oesophageal, hepatobiliary, genitourinary, gynaecological)", [
    "Phase II; 117 patients enrolled; 103 completed treatment (49 rectal, 54 non-rectal). Non-operative management offered after cCR. Primary endpoint: cohort 1 sustained cCR at 12 months; cohort 2 cCR.",
    "Cercek A, Foote MB, Rousseau B, et al. Nonoperative management of mismatch repair-deficient tumors. N Engl J Med 2025;392(23):2297-2308. "
    + PL("Nonoperative Management of Mismatch Repair-Deficient Tumors", "Cercek", 2025, pmid=40293177, doi="10.1056/NEJMoa2404512") + ". Presented at AACR 2025 (abstract CT003).",
    ("Outcomes, median follow-up for recurrence 20.0 months (range 0-60.8):", [
        "Cohort 1 (rectal): all 49 who completed treatment had cCR and chose non-operative management; sustained cCR at 12 months in 37 (primary endpoint met). ASCO Post: responses in four rectal patients had lasted 5 years.",
        "Cohort 2: cCR 35/54; 33 chose non-operative management. Combined: 84/103 cCR; 82 avoided surgery.",
        "2-year recurrence-free survival 92% (95% CI 86-99) among all 117 patients (rectal and non-rectal cohorts together; not a rectal-only figure).",
    ]),
    "Toxicity: 95% had either grade 1-2 reversible adverse events (60%) or none (35%); the option of curative resection was not compromised in any patient.",
    "Conclusion: neoadjuvant PD-1 blockade led to organ preservation in a high proportion of patients with early-stage dMMR tumours amenable to curative surgery.",
], read=[("cancer.fr Nota Bene bulletin 643 (abstract summary)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-643/nonoperative-management-of-mismatch-repair-deficient-tumors"),
         ("MSKCC Synapse record (citation, abstract)", "https://synapse.mskcc.org/synapse/works/226336"),
         ("ASCO Post Apr 2025", "https://ascopost.com/articles/2025/04-april/nonoperative-management-of-mismatch-repair-deficient-tumors/")],
   tags=["Single-arm phase II"])

AZUR1 = E("AZUR-1 (GSK, global; NCT05723562)",
    "single-agent dostarlimab 500 mg every 3 weeks for 9 cycles, previously untreated stage II/III dMMR/MSI-H rectal cancer without symptomatic obstruction", [
    "Global single-arm registrational phase II; full analysis set 154 patients; non-operative management after cCR. Primary endpoint: cCR at 12 months (cCR12) by independent central review (ICR); secondary: investigator-assessed cCR12.",
    "Cercek A (lead author), et al. ESMO Congress 2026 (Madrid), abstract LBA87. No peer-reviewed paper found.",
    ("Outcomes, median follow-up 26.3 months (range 2-36):", [
        "cCR12 by ICR 47% (116 evaluable; ICR data 75% mature); by investigator 68% (144 evaluable; 94% mature); overall cCR 71% of the full analysis set; composite cCR12 or pCR after dostarlimab alone 76%. Confidence intervals not read.",
        "No recurrences among 100 patients with cCR and 12 months or more of follow-up; 98% of them kept cCR without further treatment (the other 2 chose surgery, pCR).",
        "Of 40 with less than cCR: 13 surgery (10 pCR), 7 chemotherapy or chemoradiotherapy and surgery (5 pCR), 4 RT and surgery (2 pCR), 3 refused further treatment. 93% remained on study without progression.",
    ]),
    "Toxicity: grade 3 or higher dostarlimab-related adverse events 10% (grade 1-2 64%); grade 3 or higher immune-mediated events 3%; pruritus 14%, hypothyroidism 12%, fatigue 10%; treatment-emergent serious adverse events 20% (5% related); 3 (2%) discontinued for related events; no fatal events.",
    "Conclusion: dostarlimab monotherapy produced durable cCRs, potentially sparing many patients chemoradiotherapy and surgery. OncLive reports FDA accelerated approval on 19 October 2026 based on these data.",
], read=[("OncLive 31 Oct 2026", "https://www.onclive.com/view/dostarlimab-monotherapy-elicits-durable-ccrs-in-dmmr-msi-h-locally-advanced-rectal-cancer")],
   tags=["Single-arm phase II", "Congress report only"])

TORCH = E("TORCH (China, multicentre)",
    "short-course RT (25 Gy in 5 fractions) then 6 cycles of consolidation toripalimab with CAPOX vs 2 cycles of induction toripalimab with CAPOX, short-course RT, then 4 cycles, pMMR/MSS locally advanced rectal cancer", [
    "Randomised phase II; 121 evaluable (A 62, B 59), randomised May 2021 - September 2022. 21-day cycles of toripalimab 240 mg day 1, oxaliplatin 130 mg/m2 day 1 and capecitabine 1,000 mg/m2 twice daily days 1-14. Both arms receive toripalimab: the trial tests sequencing, not the addition of immunotherapy. Watch-and-wait offered after cCR. Primary endpoint: complete response (pCR, or sustained cCR under watch-and-wait); success threshold 40% vs a historical 25%.",
    "Xia F, et al. J Clin Oncol 2024 (title, volume and pages not seen). "
    + PL("TORCH toripalimab short-course radiotherapy total neoadjuvant therapy pMMR MSS locally advanced rectal cancer", "Xia", 2024, doi="10.1200/JCO.23.02261") + ".",
    ("Outcomes (consolidation vs induction sequence), median follow-up 19 months:", [
        "Complete response 56.5% (35 patients: 20 pCR + 15 sustained cCR) vs 54.2% (32 patients: 17 pCR + 15 sustained cCR); both p less than 0.001 against the threshold.",
    ]),
    "Toxicity: grade 3-4 adverse events 45.2% vs 42.4%; thrombocytopenia 24.2% vs 33.9%; neutropenia 11.3% vs 5.1%.",
    "Conclusion: short-course RT-based total neoadjuvant therapy with toripalimab gave complete response rates above the prespecified threshold with both sequences.",
], read=[("ASCO Post 22 Jul 2024", "https://ascopost.com/articles/2024/07-july/pmmrmss-locally-advanced-rectal-cancer-immunotherapy-based-total-neoadjuvant-therapy/")],
   tags=["Randomised phase II", "Figures from a secondary report", "Early results only"])

# ============================================================== Elderly (Neoadjuvant_RT, after Preop_RT_vs_Preop_Chemo-RT)

NACRE = E("NACRE / PRODIGE 42 - GERICO 12 (France; NCT02551237)",
    "chemoradiotherapy 50 Gy in 25 fractions with capecitabine vs short-course RT 25 Gy in 5 fractions, both with surgery 7 (+/- 1) weeks later, patients aged 75 or more with resectable T3/T4 rectal adenocarcinoma within 12 cm of the anal verge or T2 of the very low rectum", [
    "Multicentre randomised non-blinded phase III; 103 randomised (52 chemoradiotherapy, 51 short-course RT); median age 80 (range 75-91); closed early for poor accrual; modified intention to treat 101, per protocol 95. Capecitabine 800 mg/m2 twice daily 5 days a week. Co-primary endpoints: R0 resection (non-inferiority, 7.5% margin) and change in IADL autonomy score to 12 months.",
    "Francois E, De Bari B, Ronchin P, et al. Comparison of short-course radiotherapy with chemoradiotherapy for locally advanced rectal cancers in the elderly: a multicentre, randomised, non-blinded, phase 3 trial. Eur J Cancer 2023;180:62-70. "
    + PL("Comparison of short-course radiotherapy with chemoradiotherapy for locally advanced rectal cancers in the elderly: a multicentre, randomised, non-blinded, phase 3 trial", "Francois", 2023, pmid=36535196, doi="10.1016/j.ejca.2022.11.020") + ".",
    ("Outcomes (chemoradiotherapy vs short-course RT), median follow-up 26 months:", [
        "R0 (modified intention to treat) 88% (95% CI 77.77-96.6) vs 84.3% (73.26-94.18), non-inferiority p=0.28 (not met); R0 (per protocol) 95.6% vs 88.0%, p=0.49.",
        "pCR 17.4% (8/46) vs 6.1% (3/49), p=0.16. Sphincter-sparing surgery 80.4% vs 72.4%; APR 19.6% vs 28.6%; ostomy at 12 months 32.5% vs 39.1% (not significant). Organ preservation below 5%.",
        "LRFS HR 1.7 (0.3-9.1), p=0.55; OS HR 0.28 (0.07-1.00), p=0.05; specific survival HR 0.21 (0.04-0.97), p=0.027; RFS HR 0.99 (0.47-2.09), p=1.00; deaths within 36 months 9 (18%) vs 3 (6%).",
        "IADL deterioration at 3 months 44.8% vs 14.8% (p=0.032); at 12 months 28.6% vs 29.2% (not significant).",
    ]),
    "Toxicity: preoperative grade 3 or higher toxicity 32% vs 21.5%; serious adverse events 22% vs 9.8%; postoperative grade 3-5 complications 34.7% vs 26.5%; two treatment-related deaths, both with chemoradiotherapy.",
    "Conclusion: neither co-primary endpoint was met (low accrual); the authors suggest short-course RT with delayed surgery could be a preferred option for patients aged 75 or more; the survival findings need cautious interpretation.",
], read=[("ICM Montpellier PDF of full paper", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202023%20NACRE.pdf")],
   tags=["Closed early"])

# ============================================================== Local excision (Overview, after Transanal_Excision)

TESAR = E("TESAR (Netherlands/France, 25 hospitals; NCT02371304)",
    "adjuvant chemoradiotherapy (45 Gy in 25 fractions to the mesorectum with capecitabine 825 mg/m2 twice daily) vs completion TME after local excision of high-risk pT1 or low-risk pT2 rectal cancer", [
    "Multicentre, open-label randomised phase III non-inferiority trial; 202 randomised November 2015 - September 2024, intention to treat 197 (chemoradiotherapy 101, completion TME 96); mean age 64.7 years. The target of 302 was not reached: switched to a patient-preference design on 1 October 2024 after loss of equipoise. Primary endpoint: 3-year locoregional recurrence (LRR), non-inferiority margin 7%.",
    "Moolenaar LR, Ali M, ... Tanis PJ, Cunningham C, Tuynman JB; TESAR Study Group. Adjuvant chemoradiotherapy versus completion total mesorectal excision after local excision for early rectal cancer (TESAR): a multicentre, randomised, controlled, phase 3, non-inferiority trial. Lancet Gastroenterol Hepatol, published online 27 May 2026 (volume and pages not seen). "
    + PL("Adjuvant chemoradiotherapy versus completion total mesorectal excision after local excision for early rectal cancer (TESAR): a multicentre, randomised, controlled, phase 3, non-inferiority trial", "Moolenaar", 2026) + ".",
    ("Outcomes (chemoradiotherapy vs completion TME), median follow-up 50.0 months (IQR 27.0-62.0):", [
        "LRR events 4 vs 1; 3-year LRR 5.0% (95% CI 1.6-11.3) vs 1.1% (0.0-5.5); difference 3.9% (90% CI 0.0-9.4), one-sided p=0.16: non-inferiority not shown. 4 of 5 recurrences salvaged; 3-year unsalvageable LRR 1.3% (0.1-6.1) vs 0.0% (0.0-5.6).",
        "3-year DFS 92.0% (84.4-96.4) vs 96.3% (89.7-99.1), HR 3.20 (0.88-11.6). 3-year OS 98.9% (94.1-99.9) vs 98.9% (93.7-99.9), HR 1.64 (0.22-18.0).",
        "3-year stoma rate 2.6% (0.5-8.3) vs 45.4% (35.0-55.3), p less than 0.0001. QoL at 1 year comparable or favouring chemoradiotherapy in nearly all domains.",
    ]),
    "Toxicity: chemoradiotherapy-related toxicity 82/105 (78%), grade 3 or higher 10/105 (9.5%); completion TME postoperative complications 32/73 (43.8%), Clavien-Dindo IIIa or higher 11 (15.1%), median Comprehensive Complication Index 21.8 (IQR 8.7-39.7).",
    "Conclusion: non-inferiority of adjuvant chemoradiotherapy for 3-year LRR was not formally shown (target not reached); LRR was numerically lower with completion TME, but chemoradiotherapy had a low unsalvageable recurrence rate and much lower morbidity and stoma rates.",
], read=[("cancer.fr bulletin 686 (abstract)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-686-du-1-juin-2026/adjuvant-chemoradiotherapy-versus-completion-total-mesorectal-excision-after-local-excision-for-early-rectal-cancer-tesar-a-multicentre-randomi"),
         ("OncoDaily (citation)", "https://oncodaily.com/gastrointestinal-oncology/tesar")],
   tags=["Abstract only", "Closed early (randomisation stopped before target)"])

TAUTEM = E("TAUTEM (Spain, 17 hospitals; NCT01308190)",
    "neoadjuvant chemoradiotherapy then local excision by transanal endoscopic microsurgery (CRT-TEM) vs TME, T2-T3ab N0 M0 rectal adenocarcinoma within 10 cm of the anal verge", [
    "Multicentre, open-label, non-inferiority randomised phase III; 173 patients (CRT-TEM 86, TME 87) July 2010 - October 2021; 11 excluded after randomisation, modified intention to treat 81 per arm; median age 67. Primary endpoint: local recurrence (one-sided non-inferiority margin 10%); also morbidity. Chemoradiotherapy dose and drugs not read.",
    "Serra-Aracil X, Pericay C, Cidoncha A, et al.; TAUTEM Collaborative Group. Chemoradiotherapy and local excision vs total mesorectal excision in T2-T3ab, N0, M0 rectal cancer: the TAUTEM randomized clinical trial. JAMA Surg 2025;160(7):783-793. "
    + PL("Chemoradiotherapy and Local Excision vs Total Mesorectal Excision in T2-T3ab, N0, M0 Rectal Cancer: The TAUTEM Randomized Clinical Trial", "Serra-Aracil", 2025, doi="10.1001/jamasurg.2025.1398") + ". Short-term report 2022 (journal not verified).",
    ("Outcomes (TME vs CRT-TEM), 5-year modified intention-to-treat analysis:", [
        "Local recurrence 6.2% (5/81) vs 7.4% (6/81), difference -1.23%.",
        "Distant recurrence 17.3% (14/81) vs 12.3% (10/81), difference 4.94%.",
        "OS 85.2% (69/81) vs 82.7% (67/81), difference 2.47%; DFS 88.9% (72/81) in both arms.",
        "Confidence intervals left out: those printed in the abstract summaries are reversed or do not contain the estimate.",
        "Short-term report: organ preservation 67/81 (82.7%) with CRT-TEM; pCR 44.3% (35/79); pN1 in the TME arm 17/81 (21%); chemoradiotherapy compliance 98.8%.",
    ]),
    "Toxicity: no chemoradiotherapy deaths; chemoradiotherapy-related morbidity 29.6% (24/81); postoperative morbidity 17/82 (20.7%) with CRT-TEM vs 41/81 (50.6%) with TME, p less than 0.001; 1 postoperative death per arm (1.2%); hospital stay significantly shorter with CRT-TEM (no figures read).",
    "Conclusion: CRT-TEM was non-inferior to TME for local recurrence, with similar distant recurrence, OS and DFS and lower postoperative morbidity.",
], read=[("ESCP paper of the month (citation, 5-year abstract)", "https://www.escp.eu.com/research/paper-of-the-month/2990-the-tautem-randomised-clinical-trial"),
         ("cancer.fr bulletin 647 (JAMA Surg abstract)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-647-du-3-juin-2025/tra201/chemoradiotherapy-and-local-excision-vs-total-mesorectal-excision-in-t2-t3ab-n0-m0-rectal-cancer-the-tautem-randomized-clinical-trial"),
         ("cancer.fr bulletin 540 (short-term abstract)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-540/short-term-outcomes-of-chemoradiotherapy-and-local-excision-vs-total-mesorectal-excision-in-t2-t3ab-n0-m0-rectal-cancer.-a-multicentre-randomised")],
   tags=["Abstract only"])

LEZOCHE = E("Lezoche ELRR vs laparoscopic TME (Urbino/Ancona, Italy; NCT01609504)",
    "endoluminal locoregional resection by TEM (ELRR) vs laparoscopic TME after long-course neoadjuvant chemoradiotherapy, cT2 N0 M0, G1-2 rectal cancer below 3 cm within 6 cm of the anal verge", [
    "Randomised trial; 100 analysed (50 per arm). RT dose and primary endpoint not read.",
    "Lezoche E, Baldarelli M, Lezoche G, Paganini AM, Gesuita R, Guerrieri M. Randomized clinical trial of endoluminal locoregional resection versus laparoscopic total mesorectal excision for T2 rectal cancer after neoadjuvant therapy. Br J Surg 2012;99(9):1211-1218. "
    + PL("Randomized clinical trial of endoluminal locoregional resection versus laparoscopic total mesorectal excision for T2 rectal cancer after neoadjuvant therapy", "Lezoche", 2012, pmid=22864880, doi="10.1002/bjs.8821") + ".",
    ("Outcomes (ELRR vs laparoscopic TME), follow-up not read:", [
        "Downstaging 51% and downsizing 26%, similar in both groups; all R0.",
        "Local recurrence 4 (8%) vs 3 (6%); distant metastases 2 (4%) each; DFS not significantly different (p=0.686).",
    ]),
    "Conclusion: in selected cT2N0 patients after chemoradiotherapy, ELRR gave oncological results similar to laparoscopic TME.",
], read=[("Sapienza IRIS record (abstract)", "https://iris.uniroma1.it/handle/11573/502974")],
   tags=["Abstract only"])

# ============================================================== Watch-and-wait meta-analyses (Overview, after Non-surgical_treatment)

DOSSA = E("Dossa et al. meta-analysis (Toronto)",
    "watch-and-wait after clinical complete response vs radical surgery with pathological complete response, and vs surgery after cCR", [
    "Systematic review and meta-analysis of 23 non-randomised studies (search to June 2016); 867 patients (age 39-86, 62% men); 5 studies compared watch-and-wait cCR (n=129) with surgery pCR (n=189); 3 studies compared watch-and-wait (n=71) with surgery (n=128) in cCR patients only. Primary endpoint: 2-year local regrowth. Study median follow-up 12-68 months.",
    "Dossa F, et al. Lancet Gastroenterol Hepatol 2017 (full title, volume and pages not seen). "
    + PL("Dossa watch and wait clinical complete response rectal cancer meta-analysis", "Dossa", 2017, doi="10.1016/S2468-1253(17)30074-2") + ".",
    ("Outcomes:", [
        "Pooled 2-year local regrowth 15.7% (95% CI 11.8-20.1); salvage therapy in 95.4% (89.6-99.3) of regrowths (only 3/157 with regrowth could not be salvaged).",
        "Watch-and-wait vs surgery with pCR: non-regrowth recurrence RR 1.46 (0.7-3.05); cancer-specific mortality RR 0.87 (0.38-1.99); OS HR 0.73 (0.35-1.51); DFS HR 0.47 (0.28-0.78), reported as worse DFS with watch-and-wait.",
        "Watch-and-wait vs surgery after cCR: non-regrowth recurrence RR 0.58 (0.18-1.9); cancer-specific mortality RR 0.58 (0.06-5.84); DFS HR 0.56 (0.2-1.6); OS HR 3.91 (0.57-26.72).",
    ]),
    "Conclusion: most watch-and-wait patients avoided radical surgery; regrowth was uncommon and usually salvageable; outcomes were broadly similar to surgery, except shorter DFS than in patients with pCR after surgery. The evidence is non-randomised.",
], read=[("Healio news report 4 May 2017", "https://www.healio.com/news/hematology-oncology/20170504/watchandwait-helps-patients-avoid-radical-surgery-for-rectal-cancer")],
   tags=["Meta-analysis", "Includes non-randomised studies", "Figures from a secondary report"])

LIN = E("Lin et al. meta-analysis (Singapore)",
    "watch-and-wait vs radical surgery (and vs local excision) after clinical complete response to neoadjuvant chemoradiotherapy", [
    "Systematic review and meta-analysis of 11 studies (8 retrospective, 3 prospective, none randomised); 1,112 patients (378 watch-and-wait, 663 radical surgery, 71 local excision).",
    "Lin W, Wee IJY, Seow-En I, et al. Ann Coloproctol 2023;39(6):447-456 (title not captured). "
    + PL("Lin watch and wait versus radical surgery clinical complete response rectal cancer meta-analysis", "Lin", 2023, pmid=38185947, doi="10.3393/ac.2022.01221.0174") + ".",
    ("Outcomes (watch-and-wait vs radical surgery):", [
        "Local regrowth RR 6.93 (95% CI 3.79-12.67), p less than 0.001, I2=0%; distant metastasis RR 1.05 (0.70-1.58), p=0.80.",
        "5-year OS RR 2.59 (0.51-13.26), p=0.25. (2-year OS left out: the full text and abstract print different figures.)",
        "2-year DFS RR 1.58 (1.01-2.48), p=0.05; 5-year DFS RR 2.07 (1.13-3.78), p=0.02; DFS adjusted for R0 salvage RR 0.82 (0.52-1.30), p=0.41.",
        "Salvage surgery after regrowth in 78.4%, R0 in 97.5% of those.",
        "Watch-and-wait vs local excision (3 studies): no significant difference in regrowth (RR 1.38, p=0.34), distant metastasis (RR 0.96, p=0.93) or DFS (RR 0.91, p=0.86).",
    ]),
    "Conclusion: watch-and-wait is a viable strategy after cCR; regrowth is more frequent but mostly salvageable with R0 surgery, giving similar long-term outcomes.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10781598")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

# ============================================================== boxes

ACO18_NOTE = ("The German ACO/ARO/AIO-18.1 trial (short-course RT vs 5-FU/oxaliplatin chemoradiotherapy, each followed by consolidation "
              "chemotherapy, with selective watch-and-wait after cCR) has randomised 702 patients; results were not yet published as of December 2026.")

BOXES = [
    ("Rectum/Neoadjuvant_RT", "after:RT_Dose_Escalation", "Brachytherapy and external-beam boost: newer randomised data", "",
     [DANISH_HDR, RECTAL_BOOST]),
    ("Rectum/Neoadjuvant_RT", "after:Organ_Preservation", "Organ preservation: newer randomised data", ACO18_NOTE,
     [OPERA, MORPHEUS, STAR_TREC, OPRA_LT, GRECCAR2, GRECCAR12, TREC]),
    ("Rectum/Neoadjuvant_RT", "after:Organ_Preservation", "Immunotherapy",
     "dMMR rectal cancer: single-arm phase II data only (no randomised data found); pMMR: randomised phase II TORCH.",
     [CERCEK22, CERCEK25, AZUR1, TORCH]),
    ("Rectum/Neoadjuvant_RT", "after:Preop_RT_vs_Preop_Chemo-RT", "Older patients (75 or more): short-course RT vs chemoradiotherapy", "",
     [NACRE]),
    ("Rectum/Overview", "after:Transanal_Excision", "Local excision: randomised trials", "",
     [TESAR, TAUTEM, LEZOCHE]),
    ("Rectum/Overview", "after:Non-surgical_treatment", "Watch-and-wait after clinical complete response: meta-analyses", "",
     [DOSSA, LIN]),
]

NAMES = {
    "Rectum/Neoadjuvant_RT": ["Danish endorectal HDR boost trial", "RECTAL-BOOST", "OPERA", "MORPHEUS", "STAR-TREC",
                              "OPRA 5-year", "GRECCAR 2", "GRECCAR 12", "TREC", "Cercek 2022 (dostarlimab, dMMR)",
                              "Cercek 2025 (dostarlimab, dMMR)", "AZUR-1", "TORCH", "NACRE"],
    "Rectum/Overview": ["TESAR", "TAUTEM", "Lezoche ELRR vs laparoscopic TME", "Dossa meta-analysis", "Lin meta-analysis"],
}

UNREADABLE = [
    "ACO/ARO/AIO-18.1: no results published or presented as of 23 Dec 2026 (registry entries and accrual-completion post only).",
    "OPERA 5-year full paper: only the ESMO 2024 abstract (508MO) and summaries found; 5-year OS/DFS not read.",
    "GRECCAR 2 2017 Lancet full text: only the abstract summary read; morbidity and function figures not read.",
    "GRECCAR 12: no peer-reviewed paper found; ESTRO 2024 abstract only.",
    "Danish HDR boost trial 2012 report: author list, pages and toxicity percentages not read.",
    "TAUTEM: full JAMA Surg 2025 text not read; printed confidence intervals in the abstract summaries are garbled.",
    "Dossa 2017 meta-analysis: original abstract not read (PubMed bot check); figures from a news report.",
    "MORPHEUS: final phase III results not found (2022 interim only).",
    "dMMR rectal cancer: no randomised data found (single-arm phase II only).",
]
