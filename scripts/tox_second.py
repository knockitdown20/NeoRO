"""Toxicity/Second_malignancies: December 2026 update boxes.

Source notes: /home/claude/notes/second_malignancies.md (research session December 2026). Everything was read
through a web-fetch tool that summarises pages; figures are as the notes give them. Registry cohorts the notes
exclude (Rombouts Ann Oncol 2017, SEER prostate cohorts, the Yeh colorectal modelling study) are left out.
Used by scripts/gen_toxicity.py through pages().
"""
from neoro_lib import E, S, G, HTML, a, pm, doi, wiki, tag
from tox_common import PL, GR, refs

P = "Toxicity/Second_malignancies"


# ---------------------------------------------------------------- summary
def _top():
    return HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Breast RT:</b> in the EBCTCG overview of 75 trials (Taylor 2017), lung cancer was raised 10 years or more after RT (RR 2.10, 1.48-2.98), by 0.11 per Gy of whole-lung dose; with modern doses the absolute risk of lung cancer death was estimated at about 4% for long-term continuing smokers vs about 0.3% for non-smokers.</li>
<li><b>Prostate and pelvic RT:</b> a meta-analysis of observational studies (Wallis 2016) linked prostate RT to more bladder (adjusted HR 1.67, 1.55-1.80) and rectal cancer, with low absolute excess; in pooled rectal and endometrial trials (Wiltink 2015, median follow-up 13 years) RT did not raise the probability of a second cancer, while the Swedish trials gave conflicting results (Birgisson 2005 RR 1.85; Martling 2016 HR 1.03).</li>
<li><b>Hodgkin lymphoma:</b> in the Cochrane individual-patient-data review (Franklin 2017), chemotherapy alone vs the same chemotherapy with RT gave fewer second cancers (Peto OR 0.43, 0.23-0.82; estimated 8-year risk 4% vs 8%); smaller fields or lower doses did not clearly change the risk.</li>
<li><b>Seminoma:</b> in MRC TE19/EORTC 30982, carboplatin gave fewer new contralateral germ cell tumours than RT (2 vs 15; HR 0.22, 0.05-0.95).</li>
<li><b>Childhood cancer survivors:</b> PENTEC (2024) found a dose-response for meningioma (ERR 0.44 per Gy), malignant CNS tumours, sarcoma and lung cancer; IGHG advises annual mammography and breast MRI from age 25 after chest RT of 10 Gy or more, and makes no recommendation for or against routine MRI surveillance after cranial RT.</li>
</ul>""")


# ---------------------------------------------------------------- Hodgkin
def _hodgkin():
    franklin06 = E("International IPD meta-analysis (Franklin 2006)",
                   "RT vs chemoradiation, chemotherapy vs chemoradiation and involved-field vs extended-field RT in untreated Hodgkin lymphoma", [
        "Meta-analysis of randomised trials with individual patient data (Peto method): RT vs chemoradiation 15 trials, 3,343 patients; chemotherapy vs chemoradiation 16 trials, 2,861 patients; involved-field vs extended-field RT 19 trials, 3,221 patients. Individual data for 53-69% of eligible patients.",
        "Franklin J, Pluetschow A, Paus M, et al. Ann Oncol 2006;17(12):1749-1760. "
        + PL("Second malignancy risk associated with treatment of Hodgkin's lymphoma: meta-analysis of the randomised trials", "Franklin", 2006, pmid=16984979, doi="10.1093/annonc/mdl302") + ". Median follow-up not read.",
        "Overall second malignancy risk (including the effect of salvage treatment): RT vs chemoradiation, lower with chemoradiation, OR 0.78 (0.62-0.98), P=0.03. Chemotherapy vs chemoradiation, marginally higher with chemoradiation, OR 1.38 (1.00-1.89), P=0.05. Involved-field vs extended-field RT: no significant difference overall (P=0.28), but breast cancer was more frequent after extended-field RT (OR 3.25, P=0.04).",
        "Conclusion: adding chemotherapy to RT reduced second malignancies (fewer relapses needing salvage); adding RT to chemotherapy slightly increased them in advanced stage; extended-field RT substantially raised breast cancer risk. The authors urge caution in applying these old trials, with large fields and doses, to current treatment.",
    ], read=[("abstract (Duke Scholars)", "https://scholars.duke.edu/publication/790709")],
       tags=["Meta-analysis", "Read in abstract only"])
    franklin17 = E("Cochrane IPD review (Franklin 2017, CD008814)",
                   "optimising chemotherapy and RT in untreated Hodgkin lymphoma with respect to second malignant neoplasms", [
        "Cochrane systematic review with individual patient data: 21 eligible randomised trials, data from 16; 3-6 trials and 1,101-2,996 participants per question; mostly adults under 60. Median follow-up 6.7-10.8 years.",
        "Franklin J, Eichenauer DA, Becker I, Monsef I, Engert A. Cochrane Database Syst Rev 2017;(9):CD008814. "
        + PL("Optimisation of chemotherapy and radiotherapy for untreated Hodgkin lymphoma patients with respect to second malignant neoplasms", "Franklin", 2017, doi="10.1002/14651858.CD008814.pub2") + ".",
        ("Second malignant neoplasm, Peto OR:", [
            "Chemotherapy alone vs the same chemotherapy with RT (all stages): OR 0.43 (0.23-0.82; low certainty); estimated 8-year risk 8% with RT vs 4% without, the reduction mainly in secondary acute leukaemia. Overall survival HR 0.71 (0.46-1.11); progression-free survival HR 1.31 (0.99-1.73).",
            "Involved-field vs extended-field RT (early stage): OR 0.86 (0.64-1.16). Lower vs higher RT dose (early stage): OR 1.03 (0.71-1.50). Fewer vs more chemotherapy courses (early stage): OR 1.10 (0.74-1.62).",
            "Escalated or intensified chemotherapy vs ABVD-like: OR 1.37 (0.89-2.10); escalated BEACOPP overall survival HR 0.58 (0.43-0.79).",
        ]),
        "Companion paper from the same project: Eichenauer DA, Becker I, Monsef I, et al. Haematologica 2017;102(10):1748-1757 ("
        + PL("Secondary malignant neoplasms, progression-free survival and overall survival in patients treated for Hodgkin lymphoma: a systematic review and meta-analysis of randomized clinical trials", "Eichenauer", 2017, doi="10.3324/haematol.2017.167478")
        + "; " + a("https://eprints.soton.ac.uk/415087", "abstract, University of Southampton") + "): 9,498 patients from 16 trials enrolled 1984-2007, median follow-up 7.4 years. Combined modality vs chemotherapy alone: no difference in progression-free or overall survival but more second malignancies (P=0.010). Intensified vs standard chemotherapy: better progression-free survival (P=0.007) but more therapy-related AML/MDS (P=0.0028). Extended- vs involved-field RT, higher vs 20 Gy RT dose and more vs fewer cycles: no significant differences in outcomes or second malignancies.",
        "Conclusion: consolidation RT was linked to more second malignancies, so identifying patients who can safely omit RT matters; smaller fields or lower doses in early stage did not clearly change the risk. Follow-up is too short for solid tumours, and many trials are old. The number of second-malignancy events was not read.",
    ], read=[("abstract (Cochrane, PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD008814.pub2/pdf/CDSR/CD008814/CD008814_abstract.pdf"),
             ("plain-language summary (Cochrane)", "https://www.cochrane.org/evidence/CD008814_optimisation-chemotherapy-and-radiotherapy-hodgkin-lymphoma-patients-respect-second-cancers-and")],
       tags=["Systematic review", "Meta-analysis", "Read in abstract only"])
    blank = E("Cochrane review (Blank 2017; update Goldkuhle 2024, CD007110)",
              "chemotherapy alone vs chemotherapy with RT in early-stage Hodgkin lymphoma", [
        "Cochrane systematic reviews of randomised trials. 2017: 7 trials, 2,564 adults (5 trials, 1,388 patients, same number of chemotherapy cycles in both arms; 2 trials, 1,176 patients, different numbers). 2024 update: 8 trials, 3,840 participants, 9 comparisons, split into favourable, mixed and unfavourable disease.",
        "Blank O, von Tresckow B, Monsef I, et al. Cochrane Database Syst Rev 2017;(4):CD007110. "
        + PL("Chemotherapy alone versus chemotherapy plus radiotherapy for adults with early stage Hodgkin lymphoma", "Blank", 2017, doi="10.1002/14651858.CD007110.pub3")
        + ". Update: Goldkuhle M, Kreuzberger N, von Tresckow B, et al. Cochrane Database Syst Rev 2024 (published 2 December 2024), CD007110.pub4 ("
        + PL("Chemotherapy alone versus chemotherapy plus radiotherapy for adults with early-stage Hodgkin lymphoma (update)", "Goldkuhle", 2024, doi="10.1002/14651858.CD007110.pub4") + "); issue not read.",
        "Only second-cancer-related mortality was reported, not incidence. 2017: same cycles RR 0.53 (0.07-4.29; 3 trials, 1,199 patients; low certainty); different cycles (HD6) RR 2.22 (0.70-7.03; 276 patients). Same cycles: overall survival HR 0.48 (0.22-1.06) and progression-free survival HR 0.42 (0.25-0.72), favouring added RT.",
        "2024 (all very low certainty): favourable, same cycles RR 0.93 (0.01-74.24; 2 trials, 1,245); mixed, same cycles RR 0.52 (0.09-2.98; 1 trial, 572); favourable, different cycles RR 0.21 (0.01-4.34; 465); unfavourable, different cycles RR 2.19 (0.77-6.19; 2 trials, 870). Progression-free survival, favourable same cycles, HR 0.36 (0.20-0.68), moderate certainty. The 2024 figures were read in the Spanish-language abstract, through translation.",
        "Conclusion: adding RT probably or may improve progression-free survival; the evidence on overall survival and on second-cancer mortality is too uncertain to draw conclusions, and longer follow-up is needed. The trials themselves are covered on " + wiki("Hodgkin/Early_stage", "Hodgkin lymphoma: early stage") + ".",
    ], read=[("full text 2017 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6478261"),
             ("2024 abstract, Spanish (Cochrane, PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD007110.pub4/pdf/CDSR/CD007110/CD007110_es_abstract.pdf"),
             ("2024 record (Cochrane)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD007110.pub4/information")],
       tags=["Systematic review", "Meta-analysis"])
    return S("after:Hodgkin's_disease", "Hodgkin lymphoma: meta-analyses of randomised trials", [franklin06, franklin17, blank],
             intro="Breast cancer surveillance after chest RT (IGHG 2020) is under Childhood Cancer Survivors below.")


# ---------------------------------------------------------------- Brain
def _brain():
    upadhyay = E("Upadhyay 2022 (meta-analysis of cohort studies)",
                 "proton vs photon RT: secondary malignant neoplasms after childhood CNS tumours", [
        "Systematic review and meta-analysis of retrospective and prospective cohorts (no randomised trials exist): 24 studies, 38,163 patients (photon 21 studies, 36,763; proton 4 studies, 1,400). Median follow-up 8.8 years (photon 8.8, proton 6.9).",
        "Upadhyay R, Yadav D, Venkatesulu BP, et al. Front Oncol 2022 (published 12 August 2022), article 893855. "
        + PL("Risk of secondary malignant neoplasms in children following proton therapy vs photon therapy for primary CNS tumors: a systematic review and meta-analysis", "Upadhyay", 2022, doi="10.3389/fonc.2022.893855") + ". Volume not read.",
        "Pooled incidence of secondary malignant neoplasms: photon 1.8% (1.1-2.6%) vs proton 1.5% (0-4.5%), p=0.91. All secondary neoplasms: 3.6% (2.5-4.8%) vs 1.5% (0-4.5%), p=0.21. Heterogeneity I2 80-96%. Median latency 11.9 years with photons vs 5.9 years with protons. Commonest second neoplasms: glioma 40.6%, meningioma 38.7%, sarcoma 4.8%, thyroid 4.2%.",
        "Conclusion: rates were similar with protons and photons; longer follow-up is needed, including for pencil-beam scanning and VMAT. Very heterogeneous cohort data with short proton follow-up: low-level evidence.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9413159")],
       tags=["Meta-analysis", "Observational studies"])
    box = S("after:Brain", "Protons vs photons after childhood CNS tumours", [upadhyay],
            intro="Dose-response figures for meningioma and malignant CNS tumours (PENTEC 2024) are under Childhood Cancer Survivors below.")
    ighg = G("after:Brain", "IGHG 2021: surveillance for subsequent CNS neoplasms after cranial RT", [
        ("Risk:", "cranial RT increases the risk of subsequent CNS neoplasms (meningioma, glioma); the evidence is scarce and of low quality.", ""),
        ("MRI surveillance:", "evidence is insufficient that early detection reduces morbidity or mortality, so the panel makes no recommendation for or against routine MRI surveillance.", ""),
        ("Shared decision:", "whether to start surveillance should be decided between survivor and provider, weighing harms and benefits (including those related to meningioma).", ""),
    ], "Bowers DC, Verbruggen LC, Kremer LCM, et al. Surveillance for subsequent neoplasms of the CNS for childhood, adolescent, and young adult cancer survivors: a systematic review and recommendations from the International Late Effects of Childhood Cancer Guideline Harmonization Group. Lancet Oncol 2021;22(5):e196-e206. "
       + PL("Surveillance for subsequent neoplasms of the CNS for childhood, adolescent, and young adult cancer survivors: a systematic review and recommendations from the International Late Effects of Childhood Cancer Guideline Harmonization Group", "Bowers", 2021, pmid=33845037, doi="10.1016/S1470-2045(20)30688-4")
       + ". Read at " + a("https://scholars.duke.edu/publication/1483472", "Duke Scholars")
       + " (abstract only; risk figures, dose thresholds and recommendation strengths in the full text were not read).")
    # Same-place boxes show in reverse order: guideline first, then the meta-analysis.
    return [box, ighg]


# ---------------------------------------------------------------- Breast
def _breast():
    ebctcg05 = E("EBCTCG overview (Clarke 2005)", "breast RT vs no RT and RT vs more surgery: second cancers and non-breast-cancer deaths", [
        "Meta-analysis of randomised trials with individual patient data: 42,000 women in 78 randomised comparisons begun by 1995 (RT vs none 23,500; more vs less surgery 9,300; more surgery vs RT 9,300). 15-year outcomes.",
        "Clarke M, Collins R, Darby S, et al.; EBCTCG. Lancet 2005;366(9503):2087-2106. "
        + PL("Effects of radiotherapy and of differences in the extent of surgery for early breast cancer on local recurrence and 15-year survival: an overview of the randomised trials", "Clarke", 2005, pmid=16360786, doi="10.1016/S0140-6736(05)67887-7") + ".",
        "RT trials and RT vs more-surgery trials combined (at least some older regimens): contralateral breast cancer rate ratio 1.18 (SE 0.06, 2p=0.002); non-breast-cancer mortality rate ratio 1.12 (SE 0.04, 2p=0.001), mainly from heart disease (RR 1.27, SE 0.07, 2p=0.0001) and lung cancer (RR 1.78, SE 0.22, 2p=0.0004). Both excesses were slight in the first 5 years and continued after year 15.",
        "Conclusion: older RT regimens caused small excesses of contralateral breast cancer and of lung cancer and cardiac deaths that persist beyond 15 years. Regimens were mostly from before 1995; no dose information in the abstract. The local control and survival results are covered on " + wiki("Breast/Early_breast/BCT", "Breast: breast-conserving therapy") + ".",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/16360786/")], tags=["Meta-analysis", "Read in abstract only"])
    taylor = E("EBCTCG (Taylor 2017)", "breast RT vs no RT: lung cancer and cardiac mortality with modern doses, and the effect of smoking", [
        "Meta-analysis of 75 randomised trials (40,781 women, RT vs no RT, individual patient data) combined with a systematic review of 647 regimens published 2010-2015 for modern organ doses. Mean doses in the trials: whole lung 9.6 Gy, whole heart 6.3 Gy; modern regimens: whole lung 5.7 Gy, whole heart 4.4 Gy.",
        "Taylor C, Correa C, Duane FK, et al.; EBCTCG. J Clin Oncol 2017;35(15):1641-1649. "
        + PL("Estimating the risks of breast cancer radiotherapy: evidence from modern radiation doses to the lungs and heart and from previous randomized trials", "Taylor", 2017, pmid=28319436, doi="10.1200/JCO.2016.72.0722") + ".",
        ("Outcomes:", [
            "Lung cancer: no significant excess in the first decade; 10 years or more after RT RR 2.10 (1.48-2.98), P&lt;.001 (134 cancers, 94 vs 40). Excess rate ratio 0.11 per Gy whole-lung dose (0.05-0.20).",
            "Oesophageal cancer RR 2.42 (1.19-4.92); 30 of the 33 cases were in trials irradiating the internal mammary and supraclavicular nodes. Leukaemia RR 1.71 (1.05-2.79). Other second cancers (excluding breast and lung) RR 1.19 (1.07-1.32).",
            "Contralateral breast cancer RR 1.20 (1.08-1.33); in non-orthovoltage trials RR 1.12 (1.00-1.26), absolute 15-year increase 1.0% (0.2-1.8%); in orthovoltage trials RR 1.57 (1.24-1.99).",
            "Cardiac mortality RR 1.30 (1.15-1.46); excess rate ratio 0.04 per Gy whole-heart dose (0.02-0.06).",
            "Estimated absolute risk with modern RT: lung cancer death about 4% for long-term continuing smokers vs about 0.3% for non-smokers (for example, a 50-year-old smoker's risk of lung cancer death by 80 rises from 9.4% to 13.8%; a non-smoker's from about 0.5% to 0.8%); cardiac death about 1% for smokers vs about 0.3% for non-smokers.",
        ]),
        "Conclusion: for long-term smokers the absolute risks of modern breast RT may outweigh its benefit; for most non-smokers the benefit far outweighs the risk; stopping smoking substantially reduces the risk from RT. Smoking status was not recorded in the trials, and the smoking interaction comes from external data.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5548226")], tags=["Meta-analysis"])
    grantzau = E("Grantzau and Overgaard 2015 (Denmark)", "second non-breast cancer after breast RT, irradiated vs unirradiated women", [
        "Systematic review and meta-analysis of observational cohort studies: 13 studies, 762,468 women with breast cancer; random-effects RR; literature to 1 August 2013.",
        "Grantzau T, Overgaard J. Radiother Oncol 2015;114(1):56-65. "
        + PL("Risk of second non-breast cancer after radiotherapy for breast cancer: a systematic review and meta-analysis", "Grantzau", 2015) + ".",
        "5 years or more after diagnosis: any second non-breast cancer RR 1.12 (1.06-1.19); lung RR 1.39 (1.28-1.51); oesophagus RR 1.53 (1.01-2.31); sarcoma RR 2.53 (1.74-3.70). 15 years or more: lung RR 1.66 (1.36-2.01); oesophagus RR 2.17 (1.11-4.25). No significant association between RT and thyroid cancer.",
        "Conclusion: RT is associated with a raised overall risk of second non-breast cancer, mainly in organs next to the fields; the absolute risk is small, but the findings support techniques that spare normal tissue. Mostly older RT techniques.",
    ], read=[("abstract (Epistemonikos)", "https://www.epistemonikos.org/en/documents/9e4fb6b8fcfdec07cc9ca44513bd81b47859c440")],
       tags=["Meta-analysis", "Observational studies", "Read in abstract only"])
    pan = E("Pan 2016 (China)", "partial vs whole breast irradiation: second malignancies", [
        "Meta-analysis of 4 randomised trials (Budapest/Polgar, ELIOT, Rodriguez, Florence/Livi), 2,185 patients; median follow-up about 60-70 months.",
        "Pan XB, Huang ST, Jiang YM, et al. Oncotarget 2016 (published online 4 October 2016). "
        + PL("Partial breast irradiation versus whole breast irradiation and the risk of second malignancies: a meta-analysis", "Pan", 2016, doi="10.18632/oncotarget.12442") + ". Volume and pages not read.",
        "Partial vs whole breast: contralateral breast cancer at 5 years OR 0.86 (0.31-2.42), p=0.78; at 10 years OR 1.15 (0.43-3.09; 1 trial). Second non-breast cancer at 5 years OR 0.91 (0.49-1.67), p=0.77 (2 trials); at 10 years OR 1.20 (0.39-3.66; 1 trial).",
        "Conclusion: second-malignancy risk was similar after partial and whole breast irradiation, with low absolute rates; few trials and events, and follow-up short for second cancers. The trials are covered on " + wiki("Breast/Partial_breast_irradiation", "Breast: partial breast irradiation") + ".",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5342135/")], tags=["Meta-analysis"])
    eortc = E("EORTC 22922/10925 (Poortmans 2021; NCT00002851)", "internal mammary and medial supraclavicular nodal RT vs none: late effects including second malignancies", [
        "Randomised phase III: 4,004 patients with stage I-III node-positive and/or medial tumours, 1996-2004, 46 centres in 13 countries. Median follow-up 15.7 years.",
        "Poortmans PM, Struikmans H, De Brouwer P, et al. J Natl Cancer Inst 2021;113(10):1360-1368. "
        + PL("Side effects 15 years after lymph node irradiation in breast cancer: randomized EORTC trial 22922/10925", "Poortmans", 2021, pmid=34320651, doi="10.1093/jnci/djab113") + ".",
        "No difference in the incidence of second malignancies, contralateral breast cancer or cardiovascular death (second-cancer counts by arm not read). 15-year cumulative lung fibrosis 2.9% vs 5.7% (P&lt;.001); any cardiac disease 9.4% vs 11.1% (P=.04); no increase in non-breast-cancer mortality.",
        "Conclusion: more late lung and some cardiac events with nodal RT, but absolute rates were very low and there was no excess non-breast-cancer mortality. The main results are covered on " + wiki("Breast/Regional_Lymphatics", "Breast: regional lymphatics") + ".",
    ], read=[("abstract (UMC Utrecht)", "https://researchinformation.umcutrecht.nl/en/publications/side-effects-15-years-after-lymph-node-irradiation-in-breast-canc/")],
       tags=["Read in abstract only"])
    breast = S("after:Breast", "Breast RT and second cancers: meta-analyses and randomised trials", [taylor, ebctcg05, grantzau, pan, eortc])

    wallis = E("Wallis 2016 (Canada)", "second malignancies after prostate RT", [
        "Systematic review and meta-analysis of observational studies: 21 studies (13 with surgery controls, 8 with unexposed controls); Medline and Embase to 6 April 2015; random effects; lag analyses at 5 and 10 years.",
        "Wallis CJD, Mahar AL, Choo R, et al. BMJ 2016;352:i851. "
        + PL("Second malignancies after radiotherapy for prostate cancer: systematic review and meta-analysis", "Wallis", 2016, pmid=26936410, doi="10.1136/bmj.i851") + ".",
        ("Outcomes (RT vs unexposed unless stated):", [
            "Bladder: adjusted HR 1.67 (1.55-1.80; 4 studies); unadjusted OR 1.39 (1.12-1.71); 10-year lag OR 1.89 (1.65-2.16); vs surgery adjusted HR 1.62 (1.38-1.91).",
            "Colorectal: adjusted HR 1.79 (1.34-2.38); OR 1.68 (1.33-2.12); vs surgery OR 1.45 (1.07-1.96). Rectal: adjusted HR 1.79 (1.34-2.38) (identical to colorectal as printed in the paper); OR 1.62 (1.26-2.08); 10-year lag OR 2.20 (1.72-2.81).",
            "Lung: adjusted HR 1.45 (0.70-3.01), not significant. Haematological: adjusted HR 1.64 (0.90-2.99), not significant; unadjusted OR 1.33 (1.05-1.69).",
            "External beam vs brachytherapy: bladder adjusted HR 1.62 (1.20-2.20) vs 1.04 (0.52-2.09); colorectal OR 1.78 (1.38-2.29) vs 0.99 (0.39-2.53); rectal OR 1.64 (1.21-2.21) vs 0.65 (0.36-1.19).",
            "Absolute excess (post hoc, per 100 patients): bladder 0 to 0.6; colorectal 0.2 to 1.4; rectal -0.2 to 1.0.",
        ]),
        "Conclusion: RT was associated with a higher risk of bladder, colorectal and rectal second cancers, with no consistent link to lung or haematological cancer; absolute rates were low and longer follow-up is needed. Observational data with limited adjustment for confounders such as smoking, and few studies per analysis.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4775870")], tags=["Meta-analysis", "Observational studies"])
    prostate = S("after:Breast", "Prostate RT and second cancers", [wallis])

    degro = G("after:Breast", "DEGRO 2024: second malignancies after prostate RT in the conformal era (statement)", [
        ("Absolute risk:", "curative prostate RT carries an absolute excess of second primary cancer of roughly 0.7-1% up to 25 years compared with surgery (for example SEER: 1.1% without RT vs 1.8% with RT at 25 years); in a VA study the adjusted HR for RT was 1.24 (1-5 years), 1.50 (5-10 years), 1.59 (10-15 years) and 1.47 (15-20 years).", ""),
        ("Bladder cancer:", "vs radical prostatectomy (SEER, median follow-up 11.6 years): HR external beam 1.72, brachytherapy 1.85, external beam with brachytherapy 1.80, prostatectomy then external beam 1.53; incidence per 100 person-years 0.12 after prostatectomy vs 0.22 after external beam.", ""),
        ("Technique:", "IMRT does not appear to raise second-cancer risk vs 3D conformal RT (SEER HR 0.91, 0.83-0.99); pelvic nodal IMRT may not add risk (whole-pelvis vs prostate-only aOR 1.046, 0.968-1.130); SBRT and brachytherapy may not raise risk vs prostatectomy (NCDB aOR vs prostatectomy: conventionally fractionated IMRT 1.20, hypofractionated IMRT 1.25, brachytherapy 1.11, SBRT 0.95, not significant; SBRT vs conventional IMRT aOR 0.78, 0.66-0.93).", ""),
        ("Interpretation:", "long-term randomised data are preferred, and confounders such as smoking and comorbidity must be accounted for. The statement also cites ProtecT 15-year data (about 10% died of a second primary cancer, with no difference between arms); this was read only in the statement.", ""),
    ], "Zamboglou C, Aebersold DM, Albrecht C, et al.; DEGRO Prostate Cancer Working Group. Strahlenther Onkol 2024 (published 28 August 2024). "
       + PL("Second primary cancer after radiotherapy for prostate cancer: a statement of the DEGRO Prostate Cancer Working Group", "Zamboglou", 2024, doi="10.1007/s00066-024-02288-6")
       + ". A qualitative review, not a formal systematic review: 6 registry publications from 2021-2024 (SEER, VA, NCDB) with more than 50,000 patients each, not covered by the 2014 PROBATE review. No grades. Volume and pages not read; the journal name is inferred from the DOI. Read at "
       + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11739244/", "PMC (full text)")
       + "; the fetch noted table and text discrepancies for the IMRT-period HRs.")
    # Same-place boxes show in reverse order: breast box, then prostate box, then the DEGRO statement.
    return [degro, prostate, breast]


# ---------------------------------------------------------------- Pelvic RT (rectum, endometrium)
def _pelvis():
    birgisson = E("Uppsala Trial and Swedish Rectal Cancer Trial (Birgisson 2005, Sweden)", "preoperative RT vs surgery alone or postoperative RT for rectal cancer: second cancers", [
        "Second-cancer analysis of two randomised trials linked to the Swedish Cancer Registry: the Uppsala Trial (preoperative RT for all stages vs postoperative RT for stage II-III; completed 1985) and the Swedish Rectal Cancer Trial (preoperative RT vs surgery alone; completed 1990); 1,599 patients. The 25 Gy in 5 fractions schedule comes from the trial background, not this abstract. Older 2- or 4-field techniques.",
        "Birgisson H, Pahlman L, Gunnarsson U, Glimelius B. J Clin Oncol 2005;23(25):6126-6131. "
        + PL("Occurrence of second cancers in patients treated with radiotherapy for rectal cancer", "Birgisson", 2005, pmid=16135478, doi="10.1200/JCO.2005.02.543") + ". Median follow-up not read.",
        "115 of 1,599 patients (7%) developed 122 second cancers. RT vs no RT: RR 1.85 (1.23-2.78). Organs within or next to the field RR 2.04 (1.10-3.79); organs outside the field RR 1.78 (0.97-3.27), not significant. Swedish Rectal Cancer Trial: local recurrence or second cancer 20.3% with RT vs 30.7% without (RR 0.55, 0.44-0.70).",
        "Conclusion: RT increased second-cancer risk mainly in or next to the field, but the combined rate of local recurrence and second cancer was lower with RT. The trials are covered on " + wiki("Rectum/Neoadjuvant_RT", "Rectum: neoadjuvant RT") + ".",
    ], read=[("abstract (Scilit)", "https://scilit.com/publications/5c5d7113618e148e5f425bd8d5c46245")], tags=["Read in abstract only"])
    martling = E("Five Swedish randomised trials and national registry (Martling 2016, Sweden)", "RT vs surgery alone for rectal cancer: second primary cancers", [
        "Pooled analysis of 5 randomised trials plus the Swedish Colorectal Cancer Registry, linked to the Swedish Cancer Registry: 13,457 patients, 7,024 (52.2%) RT vs 6,433 (47.8%) surgery alone; Cox regression. Follow-up up to 31 years in the trials (median not read). The registry part is observational; the trial population overlaps with Birgisson 2005.",
        "Martling A, Smedby KE, Birgisson H, et al. Br J Surg 2016 (online 1 November 2016). "
        + PL("Risk of second primary cancer in patients treated with radiotherapy for rectal cancer", "Martling", 2016, pmid=27802358) + ". Volume, pages and DOI not read.",
        "Overall RT vs surgery alone: HR 1.03 (0.92-1.15), irrespective of follow-up time or position in or out of the field. Randomised trials only: outside the irradiated volume HR 1.33 (1.01-1.74); inside HR 1.11 (0.73-1.67). Prostate cancer was less frequent in irradiated men: HR 0.68 (0.51-0.91).",
        "Conclusion: rectal cancer RT did not increase second primary cancer inside or outside the irradiated volume up to 20 years, and irradiated men had less prostate cancer; longer follow-up of an overlapping population led to a different conclusion from Birgisson 2005.",
    ], read=[("abstract (theMednet)", "https://themednet.org/publications/risk-of-second-primary-cancer-in-patients-treated-with-radiotherapy-for-rectal-cancer")],
       tags=["Read in abstract only"])
    wiltink = E("Dutch TME, PORTEC-1 and PORTEC-2 (Wiltink 2015, Netherlands)", "pelvic RT vs no RT or vaginal brachytherapy for rectal and endometrial cancer: second cancers", [
        "Pooled second-cancer analysis of three randomised phase III trials, 2,554 patients: TME (rectal, n=1,530; preoperative 25 Gy in 5 fractions vs no RT); PORTEC-1 (endometrial, n=714; postoperative 46 Gy in 2 Gy fractions vs no RT); PORTEC-2 (endometrial, n=427; external beam vs vaginal brachytherapy).",
        "Wiltink LM, Nout RA, Fiocco M, et al. J Clin Oncol 2015;33(15):1640-1646. "
        + PL("No increased risk of second cancer after radiotherapy in patients treated for rectal or endometrial cancer in the randomized TME, PORTEC-1, and PORTEC-2 trials", "Wiltink", 2015, pmid=25534376, doi="10.1200/JCO.2014.58.6693") + ". Median follow-up 13.0 years (range 1.8-21.2).",
        "Probability of a second cancer: no RT 15.8% at 10 years and 26.5% at 15 years; external beam 15.4% and 25.6%; vaginal brachytherapy 14.9% at 10 years. No significant difference between arms within any trial. All survivors vs the age- and sex-matched population: SIR for any second cancer 2.98 (2.82-3.14).",
        "Conclusion: external beam RT or vaginal brachytherapy did not increase the probability of a second cancer compared with surgery alone; patients with rectal or endometrial cancer have a higher probability of second cancer than the general population. The trials were not powered for second cancers, and the result conflicts with Birgisson 2005. The trials are covered on " + wiki("Rectum/Neoadjuvant_RT", "Rectum: neoadjuvant RT") + " and " + wiki("Endometrium/Randomized", "Endometrium: randomised trials") + ".",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/25534376/"),
             ("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/no-increased-risk-of-second-cancer-after-radiotherapy-in-patients/")],
       tags=["Read in abstract only"])
    rombouts = E("Rombouts 2018 (Netherlands)", "rectal cancer incidence after pelvic RT for other cancers", [
        "Systematic review and meta-analysis of observational studies: 23 studies; 403,243 irradiated and 615,530 non-irradiated patients with primary pelvic cancers (prostate, cervix, ovary and others).",
        "Rombouts AJM, Hugen N, van Beek JJP, et al. Cancer Treat Rev 2018 (Epub 26 June 2018). "
        + PL("Does pelvic radiation increase rectal cancer incidence? A systematic review and meta-analysis", "Rombouts", 2018) + ". Volume and pages not read.",
        "RT vs no RT, all sites: rectal cancer RR 1.43 (1.18-1.72); after prostate RT RR 1.36 (1.10-1.67); after cervical cancer RT RR 1.61 (1.10-2.35); no association after ovarian cancer. RT modality did not change incidence.",
        "Conclusion: a modest increase, not confirmed for all pelvic sites, which the authors judged does not justify changing rectal cancer surveillance after pelvic RT.",
    ], read=[("abstract (UroToday)", "https://www.urotoday.com/recent-abstracts/urologic-oncology/prostate-cancer/105462-does-pelvic-radiation-increase-rectal-cancer-incidence-a-systematic-review-and-meta-analysis.html")],
       tags=["Meta-analysis", "Observational studies", "Read in abstract only"])
    return S("after:Cervix", "Pelvic RT (rectum, endometrium) and second cancers", [wiltink, birgisson, martling, rombouts],
             intro="No level-1 evidence specific to second cancers after cervical cancer RT was found; the meta-analysis below includes cervical cancer.")


# ---------------------------------------------------------------- Testis
def _testis():
    te19 = E("MRC TE19 / EORTC 30982 (Oliver 2011, UK and Europe; ISRCTN27163214)", "single-dose carboplatin vs RT for stage I seminoma: contralateral germ cell tumours", [
        "Randomised phase III non-inferiority trial: 1,477 patients randomised 3:5 (carboplatin 573, RT 904); one dose of carboplatin 7 x (GFR + 25). The abstract as rendered printed 1,447, but the arm totals add to 1,477. RT field and dose not read.",
        "Oliver RT, Mead GM, Rustin GJ, et al. J Clin Oncol 2011 (mature results). "
        + PL("Randomized trial of carboplatin versus radiotherapy for stage I seminoma: mature results on relapse and contralateral testis cancer rates in MRC TE19/EORTC 30982 study", "Oliver", 2011, pmid=21282539)
        + ". Volume, pages and DOI not read. First report: Oliver RTD, et al. Lancet 2005;366:293-300. Median follow-up 6.5 years.",
        "5-year relapse-free rate 94.7% with carboplatin vs 96.0% with RT (HR 1.25, 90% CI 0.83-1.89). New contralateral germ cell tumours: 2 with carboplatin vs 15 with RT (HR 0.22, 95% CI 0.05-0.95; P=.03). A pre-treatment FSH over 12 IU/L predicted a contralateral tumour (HR 8.57, 1.82-40.38). One seminoma death (RT arm).",
        "Conclusion: single-dose carboplatin was non-inferior to RT for relapse and gave a significant medium-term reduction in second germ cell tumours. The reduction is thought to reflect an effect of carboplatin on germ cell neoplasia in situ in the remaining testis rather than an excess caused by RT; follow-up is too short for RT-induced solid cancers. The trial is covered on " + wiki("Testis/Seminoma", "Testis: seminoma") + ".",
    ], read=[("abstract (QxMD)", "https://www.qxmd.com/r/21282539")], tags=["Read in abstract only"])
    mousa = E("Mousa 2025 (Canada)", "second non-germ-cell malignancies after treatment of testicular germ cell tumours", [
        "Systematic review and meta-analysis of observational studies (SIR vs the general population; GRADE): 21 studies, 88,863 patients, 5,180 second malignant neoplasms; median follow-up 12.5 years; random effects.",
        "Mousa A, Amiri A, Kaushal S, et al. J Natl Cancer Inst 2025 (online ahead of print). "
        + PL("Secondary malignancies after treatment of testicular germ cell tumors: a systematic review and meta-analysis", "Mousa", 2025, doi="10.1093/jnci/djaf099") + ". Volume and pages not read.",
        "Non-germ-cell second malignancies vs the general population: surgery alone SIR 0.99 (0.84-1.17); RT SIR 1.66 (1.43-1.93); chemotherapy SIR 1.65 (1.39-1.96); chemotherapy with RT SIR 2.73 (2.23-3.33). Certainty low to moderate (GRADE). Site-specific SIRs and analyses by RT field, dose or era were not read.",
        "Conclusion: chemotherapy, RT and their combination are associated with a higher risk of non-germ-cell second malignancies; surgery alone is not.",
    ], read=[("abstract reproduced by INCa", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-640-du-15-avril-2025/secondary-malignancies-after-treatment-of-testicular-germ-cell-tumors-a-systematic-review-meta-analysis"),
             ("citation (MSK)", "https://synapse.mskcc.org/synapse/works/228769")],
       tags=["Meta-analysis", "Observational studies", "Read in abstract only"])
    return S("after:Testis", "Testicular germ cell tumours: randomised trial and meta-analysis", [te19, mousa])


# ---------------------------------------------------------------- Sarcoma (cross-references)
def _sarcoma():
    pentec = E("PENTEC (Casey 2024)", "sarcoma after childhood RT: dose-response", [
        "Pooled review of 118 studies of sarcoma: excess relative risk 0.045 per Gy (0.023-0.067); younger age at diagnosis and alkylators and anthracyclines were associated with higher risk. Int J Radiat Oncol Biol Phys 2024;119(2):640-654, "
        + PL("Risk of subsequent neoplasms in childhood cancer survivors after radiation therapy: a comprehensive PENTEC review", "Casey", 2024, pmid=37777927)
        + ". Details under Childhood Cancer Survivors below.",
    ], read=[("abstract reproduced by INCa", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-579/risk-of-subsequent-neoplasms-in-childhood-cancer-survivors-after-radiation-therapy-a-comprehensive-pentec-review")],
       tags=["Pooled review", "Read in abstract only"])
    grantzau = E("Grantzau and Overgaard 2015", "sarcoma after breast RT", [
        "In the meta-analysis of 13 observational studies (762,468 women), sarcoma 5 years or more after diagnosis RR 2.53 (1.74-3.70) for irradiated vs unirradiated women. Details under Breast above.",
    ], read=[("abstract (Epistemonikos)", "https://www.epistemonikos.org/en/documents/9e4fb6b8fcfdec07cc9ca44513bd81b47859c440")],
       tags=["Meta-analysis", "Observational studies", "Read in abstract only"])
    return S("after:RT-induced_soft-tissue_sarcoma", "Sarcoma risk: pooled figures", [pentec, grantzau])


# ---------------------------------------------------------------- Childhood cancer survivors
def _ccs():
    pentec = E("PENTEC (Casey 2024)", "subsequent CNS neoplasms, sarcoma and lung cancer after childhood RT: dose-response", [
        "Pooled review of the literature 1975-2022: 83 studies of CNS neoplasms, 118 of sarcoma and 10 of lung cancer (plus 4 added); inverse-variance weighted linear regression for excess relative risk (ERR) per Gy.",
        "Casey DL, Vogelius IR, Brodin NP, et al. Int J Radiat Oncol Biol Phys 2024;119(2):640-654. "
        + PL("Risk of subsequent neoplasms in childhood cancer survivors after radiation therapy: a comprehensive PENTEC review", "Casey", 2024, pmid=37777927) + ". DOI not read.",
        "ERR per Gy: meningioma 0.44 (0.19-0.68); malignant CNS neoplasm 0.15 (0.11-0.18); sarcoma 0.045 (0.023-0.067); lung cancer 0.068 (0.03-0.11).",
        "Younger age at diagnosis went with higher meningioma and sarcoma risk; age at exposure had no significant effect on malignant CNS neoplasms. Females had a higher meningioma risk (OR 1.46, 1.22-1.76; P&lt;.0001). Alkylators and anthracyclines were associated with sarcoma. Excess absolute risks and explicit dose constraints were not read.",
        "Conclusion: there is a significant dose-response for CNS neoplasms, sarcoma and lung cancer; better conformality and limiting the high-dose volume may reduce the risk, and age and chemotherapy modify it.",
    ], read=[("abstract reproduced by INCa", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-579/risk-of-subsequent-neoplasms-in-childhood-cancer-survivors-after-radiation-therapy-a-comprehensive-pentec-review"),
             ("citation (UMass Chan)", "https://profiles.umassmed.edu/display/37707154")],
       tags=["Pooled review", "Read in abstract only"])
    box = S("after:Childhood_Cancer_Survivors", "Dose-response for subsequent neoplasms: PENTEC", [pentec])

    breast = G("after:Childhood_Cancer_Survivors", "IGHG 2020: breast cancer surveillance after chest RT (female childhood, adolescent and young adult survivors)", [
        ("High risk, chest RT of 10 Gy or more:", "annual mammography and breast MRI, starting at age 25 or 8 years after RT, whichever is later, and continuing to at least age 60; the combination is superior to either alone. Screening performance quoted: mammography sensitivity 54-73%, MRI 67-100%, combined 86-100%.", "strong recommendation, level A evidence"),
        ("Upper abdominal RT exposing breast tissue at a young age:", "annual surveillance from age 25 is reasonable, individualised.", "moderate recommendation, level B"),
        ("Chest RT 1-9 Gy, TBI under 10 Gy:", "too few data; no recommendation.", ""),
        ("Anthracyclines without chest RT:", "no routine surveillance; 250 mg/m2 or more carries a moderately to highly increased risk, so surveillance is a shared decision.", ""),
        ("Evidence quoted:", "cumulative breast cancer incidence 13-20% by age 40-45 in childhood cancer survivors and up to 35% by age 50 in Hodgkin lymphoma survivors; SIR 43.6 after whole-lung RT (median 14 Gy), 24.2 after mantle RT (median 40 Gy) and 13.0 after a mediastinal field excluding the axilla (median 30 Gy). Ovarian RT over 5 Gy (premature ovarian insufficiency) was associated with a lower breast cancer risk after chest RT.", "level A"),
    ], "Mulder RL, Hudson MM, Bhatia S, et al. Updated breast cancer surveillance recommendations for female survivors of childhood, adolescent, and young adult cancer from the International Guideline Harmonization Group. J Clin Oncol 2020;38(35):4194-4207. "
       + PL("Updated breast cancer surveillance recommendations for female survivors of childhood, adolescent, and young adult cancer from the International Guideline Harmonization Group", "Mulder", 2020, pmid=33078972, doi="10.1200/JCO.20.00562")
       + ". Update of the 2013 IGHG recommendation (Lancet Oncol 2013, not read). Read at "
       + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7723685", "PMC (full text)") + ".")

    thyroid = G("after:Childhood_Cancer_Survivors", "IGHG / PanCareSurFup 2018: thyroid cancer surveillance after RT exposing the thyroid", [
        ("Who is at risk:", "survivors whose thyroid was exposed to RT (or 131I-MIBG) are at risk of differentiated thyroid cancer; no data show an increased risk after chemotherapy alone.", ""),
        ("Surveillance:", "reasonable after counselling, as a shared decision (a decision aid is provided); start 5 years after exposure; neck palpation every 1-2 years or thyroid ultrasound every 3-5 years; neither modality has been shown superior; refer to a thyroid specialist if a nodule is found.", ""),
    ], "Clement SC, Kremer LCM, Verburg FA, et al. Balancing the benefits and harms of thyroid cancer surveillance in survivors of childhood, adolescent and young adult cancer: recommendations from the International Late Effects of Childhood Cancer Guideline Harmonization Group in collaboration with the PanCareSurFup Consortium. Cancer Treat Rev 2018;63:28-39. "
       + PL("Balancing the benefits and harms of thyroid cancer surveillance in survivors of childhood, adolescent and young adult cancer", "Clement", 2018, pmid=29202445, doi="10.1016/j.ctrv.2017.11.005")
       + ". 33-member panel. Read at " + a("https://scholars.duke.edu/publication/1292877", "Duke Scholars")
       + " (abstract only); the start time and intervals were read only in the "
       + a("https://thyroid.org/patient-thyroid-information/ct-for-patients/june-2018/vol-11-issue-6-p-3-4", "American Thyroid Association lay summary")
       + " (secondary source). The full text was not read, so the strength of each recommendation is not shown.")

    cog = G("after:Childhood_Cancer_Survivors", "COG Long-Term Follow-Up Guidelines v5.0 (2018): colorectal cancer screening after abdominal or pelvic RT", [
        ("Who:", "survivors who had RT to the \"abdomen, pelvis, spine (lumbar, sacral, whole), and TBI without dose threshold\". Version 5.0 removed dose thresholds from most second-cancer screening sections, so target organs are screened after any dose."
         + refs(GR("Hudson 2021", "Updates to the Children's Oncology Group Long-Term Follow-Up Guidelines (version 5.0)", "Hudson", 2021, pmid=34462344)), ""),
        ("When and how:", "\"beginning 5 years after radiation or at age 30, whichever occurs last\"; \"Colonoscopy every 5 years is the gold standard for screening in high-risk populations\"; alternative: \"multitarget stool DNA test every 3 years\".", ""),
    ], "Children's Oncology Group. Long-Term Follow-Up Guidelines for Survivors of Childhood, Adolescent and Young Adult Cancers, Version 5.0, October 2018, Section 85 (colorectal cancer). Read in a mirror copy of the full guideline "
       + a("https://assets.childrens.com/m/7c020715aa14d67e/original/cog_ltfu_guidelines_v5-pdf.pdf", "(PDF)")
       + "; the removal of dose thresholds was confirmed in Hudson MM, et al. Pediatrics 2021;148(3):e2021053127 ("
       + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9014377", "PMC, full text") + ", " + pm(34462344)
       + "). The current version (v6.0, 2023) could not be read, so this may be superseded. No separate IGHG colorectal guideline was found.")
    # Same-place boxes show in reverse order: PENTEC, then IGHG breast, IGHG thyroid, COG colorectal.
    return [cog, thyroid, breast, box]


def pages():
    sections = [_top(), _hodgkin()] + _brain() + _breast() + [_pelvis(), _testis(), _sarcoma()] + _ccs()
    summary = ("Second malignancies: EBCTCG breast RT overviews (2005, 2017), Grantzau 2015, partial breast and EORTC 22922; "
               "prostate RT meta-analysis (Wallis 2016) and DEGRO 2024 statement; rectal and endometrial trials (Birgisson 2005, Martling 2016, Wiltink 2015) and Rombouts 2018; "
               "Hodgkin lymphoma IPD and Cochrane reviews; MRC TE19 and Mousa 2025 for testis; protons vs photons in children (Upadhyay 2022); "
               "PENTEC 2024 dose-response; IGHG breast, thyroid and CNS surveillance and COG colorectal screening")
    return [(P, summary, sections)]
