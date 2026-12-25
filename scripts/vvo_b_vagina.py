"""Vagina chapter (evidence, staging, guidelines), vulva staging and guideline boxes, and a gestational
trophoblastic disease box for the GYN page. Read at the sources in each entry, 25 Dec 2026."""
from neoro_lib import E, G, S, HTML, a, wiki, tag  # noqa: F401
from vvo_common import PL, GR, refs, sp

T = "Vagina/Treatment"
O = "Vagina/Overview"

# ====================================================================== brachytherapy and dose
RETROEMBRAVE = E("RetroEMBRAVE (5 European centres)", "radiotherapy with image-guided adaptive brachytherapy (IGABT) for primary vaginal cancer, multicentre cohort", [
    "Design: retrospective, 148 consecutive patients treated July 2001 to September 2016; median age 63. T1 19%, T2 53%, T3 14%, T4 14%; node-positive 31%. EBRT 45-50.4 Gy in 1.7-2.0 Gy fractions, nodal boost to 60-64 Gy EQD2 (alpha/beta 10), then IGABT; median CTV D90 80 Gy EQD2 (IQR 73.0-85.2). Concurrent weekly cisplatin in 64%.",
    "Westerveld H, Schmid MP, Nout RA, et al. Image-Guided Adaptive Brachytherapy (IGABT) for Primary Vaginal Cancer: Results of the International Multicenter RetroEMBRAVE Cohort Study. Cancers (Basel) 2021;13(6):1459."
    + sp(PL("Image-Guided Adaptive Brachytherapy (IGABT) for Primary Vaginal Cancer: Results of the International Multicenter RetroEMBRAVE Cohort Study", "Westerveld", 2021, pmid=33806733, doi="10.3390/cancers13061459")),
    ("Outcomes (actuarial, 2 and 5 years):", [
        "Local control 86% and 83%; pelvic control 83% and 79%; disease-free survival 73% and 66%; overall survival 79% and 68%.",
        "5-year local control T1-2 85% vs T3-4 75% (p=0.088).",
        "CTV D90 above vs below 80 Gy EQD2: not significant in the whole cohort (p=0.099); in T2-T4 tumours 2-year local control 92% vs 75% (p=0.036); no dose effect seen in T1.",
    ]),
    "Toxicity: late grade 3 or higher in 25 patients (17%): urogenital 8.1%, gastrointestinal 3.0%, vaginal 8.1%; one grade 4 vesicovaginal fistula, no grade 5.",
    "Conclusion: IGABT gave good local and pelvic control with acceptable late morbidity; higher target dose was linked to better local control in larger tumours and needs prospective validation (see EMBRAVE under ongoing studies).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8004779")], tags=["Retrospective series"])

WANG = E("Dose-response meta-regression (Wang 2024)", "D90 of the HR-CTV or CTV vs local control in definitive radiotherapy for primary or recurrent vaginal cancer", [
    "Design: pooled published data (search to 12 August 2023), probit regression; 18 studies, 879 patients, most of them with recurrent disease in the vagina (573; 293 with primary vaginal cancer).",
    "Wang Z, Guo X, Zhao H. Dose-response relationship between volume base dose and tumor local control in definitive radiotherapy for vaginal cancer. BMC Cancer 2024;24:707."
    + sp(PL("Dose-response relationship between volume base dose and tumor local control in definitive radiotherapy for vaginal cancer", "Wang", 2024, doi="10.1186/s12885-024-12486-1")),
    ("Outcomes:", [
        "D90 was related to 2-year (p=0.013) and 3-year (p=0.014) local control; 80%, 90% and 95% 2-year local control corresponded to 65.1, 79.0 (95% CI 75.3-96.6) and 90.5 Gy EQD2 (alpha/beta 10).",
        "No significant dose relationship with disease-free (p=0.167) or overall survival (p=0.788).",
    ]),
    "Conclusion: local control at 2 and 3 years depended significantly on HR-CTV (or CTV) D90.",
], read=[("BMC Cancer full text", "https://bmccancer.biomedcentral.com/counter/pdf/10.1186/s12885-024-12486-1.pdf")], tags=["No randomised trials included"])

GUERRI = E("Guerri 2018 (systematic review)", "definitive radiotherapy in invasive vaginal carcinoma", [
    "Design: systematic review; 199 studies screened, 13 included, all retrospective, 793 patients (median 45 per study). EBRT plus brachytherapy in 74.2%.",
    "Guerri S, Perrone AM, Buwenge M, et al. Definitive Radiotherapy in Invasive Vaginal Carcinoma: A Systematic Review. Oncologist 2019;24(1):132-141 (published online 23 August 2018)."
    + sp(PL("Definitive Radiotherapy in Invasive Vaginal Carcinoma: A Systematic Review", "Guerri", 2019, pmid=30139838, doi="10.1634/theoncologist.2017-0546")),
    "Outcomes: 5-year local control 39-79%; 5-year overall survival 34-71% (median 63.5%). Better outcome with earlier stage, tumour under 4 cm, previous hysterectomy, higher haemoglobin and younger age.",
    "Toxicity: acute grade 3 or higher 0-24.4% (median 8.7%); late grade 3 or higher 0-22.5% (median 12.8%).",
    "Conclusion: only a limited number of retrospective, heterogeneous studies exist.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6324639")], tags=["No randomised trials included"])

GEBHARDT = E("Pittsburgh, multichannel cylinder (Gebhardt 2018)", "EBRT plus image-based HDR brachytherapy with a multichannel vaginal cylinder", [
    "Design: single-centre retrospective series 2011-2016; 60 patients (16 primary vaginal cancers, 44 vaginal recurrences of other gynaecological cancers) with residual disease 7 mm or less thick after EBRT; total dose 70-80 Gy equivalent.",
    "Gebhardt BJ, Vargo JA, Kim H, et al. Image-based multichannel vaginal cylinder brachytherapy for the definitive treatment of gynecologic malignancies in the vagina. Gynecol Oncol 2018;150(2):293-299."
    + sp(PL("Image-based multichannel vaginal cylinder brachytherapy for the definitive treatment of gynecologic malignancies in the vagina", "Gebhardt", 2018, pmid=29929925, doi="10.1016/j.ygyno.2018.06.011")),
    "Outcomes (median follow-up 45 months), 4 years: locoregional control 92.6% (primary 92% vs recurrent 93%, p=0.290), distant control 76.1%, disease-free survival 64.0%, overall survival 67.2%. Distant control in node-positive vs node-negative disease 22.7% vs 89.0% (p&lt;0.001).",
    "Toxicity: no acute grade 3 or higher; 4-year late grade 3 or higher 2.7% (abstract; 2.9% in the results text).",
    "Conclusion: high local control with low severe morbidity; may avoid interstitial implants in selected patients.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7409556")], tags=["Retrospective series"])

# ====================================================================== chemoradiation
NCDB_CCRT = E("NCDB, concurrent chemoradiotherapy (Rajagopalan 2014)", "radiotherapy with vs without concurrent chemotherapy, vaginal cancer", [
    "Design: US National Cancer Data Base, 13,689 patients diagnosed 1998-2011; 8,222 (60.1%) had radiotherapy, of whom 3,932 (47.8%) had concurrent chemotherapy (use rose from 20.8% to 59.1%).",
    "Rajagopalan MS, Xu KM, Lin JF, et al. Adoption and impact of concurrent chemoradiation therapy for vaginal cancer: a National Cancer Data Base (NCDB) study. Gynecol Oncol 2014;135(3):495-502."
    + sp(PL("Adoption and impact of concurrent chemoradiation therapy for vaginal cancer: a National Cancer Data Base (NCDB) study", "Rajagopalan", 2014, pmid=25281493, doi="10.1016/j.ygyno.2014.09.018")),
    "Outcomes: median overall survival 56.2 vs 41.2 months (p&lt;0.0005); concurrent chemotherapy was independently associated with better survival in the multivariable model.",
    "Conclusion: the authors recommended that concurrent chemoradiotherapy be included in vaginal cancer guidelines. Not randomised; selection of fitter patients for chemotherapy cannot be excluded.",
], read=[("Drexel repository abstract", "https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Adoption-and-impact-of-concurrent-chemoradiation/991021897292404721")], tags=["Registry analysis", "Abstract only"])

SEER_CRT = E("SEER 2004-2016, radiotherapy with or without chemotherapy (Zhou 2020)", "radiotherapy plus chemotherapy vs radiotherapy alone", [
    "Design: SEER registry, 1,813 patients (1,137 with, 676 without chemotherapy); inverse probability weighting and competing-risk models. SEER does not record whether chemotherapy was concurrent.",
    "Zhou WL, Yue YY. Radiotherapy Plus Chemotherapy Is Associated With Improved Survival Compared to Radiotherapy Alone in Patients With Primary Vaginal Carcinoma: A Retrospective SEER Study. Front Oncol 2020;10:570933."
    + sp(PL("Radiotherapy Plus Chemotherapy Is Associated With Improved Survival Compared to Radiotherapy Alone in Patients With Primary Vaginal Carcinoma: A Retrospective SEER Study", "Zhou", 2020, pmid=33392073, doi="10.3389/fonc.2020.570933")),
    ("Outcomes (with vs without chemotherapy):", [
        "Median overall survival 63 vs 34 months; adjusted HR 0.73 (95% CI 0.63-0.84), p&lt;0.001.",
        "Cancer-specific mortality adjusted sHR 0.81 (95% CI 0.69-0.96), p=0.016.",
        "No benefit seen in adenocarcinoma, FIGO stage I or tumours under 2 cm (there cancer-specific survival was worse: sHR 3.17, 95% CI 1.15-8.77, p=0.026).",
    ]),
    "Conclusion: adding chemotherapy was associated with better survival, but not in stage I, small tumours or adenocarcinoma.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7775586")], tags=["Registry analysis"])

HEIDELBERG = E("Heidelberg (Meixner 2021)", "curative EBRT plus brachytherapy, with or without concomitant chemotherapy", [
    "Design: single-centre retrospective series, 53 patients treated 2000-2021; median follow-up 64.5 months.",
    "Meixner E, Arians N, Bougatf N, et al. Vaginal cancer treated with curative radiotherapy with or without concomitant chemotherapy: oncologic outcomes and prognostic factors. Tumori 2023;109(1):112-120 (published online 1 November 2021)."
    + sp(PL("Vaginal cancer treated with curative radiotherapy with or without concomitant chemotherapy: oncologic outcomes and prognostic factors", "Meixner", 2023, pmid=34724840, doi="10.1177/03008916211056369")),
    ("Outcomes at 2, 5 and 7 years:", [
        "Overall survival 74.8%, 62.8%, 58.9%; progression-free survival 57.8%, 43.4%, 39.5%; local control 67.8%, 65.0%, 65.0%.",
        "Concomitant chemotherapy and overall survival: univariate HR 0.31 (p=0.009); multivariate HR 0.352 (95% CI 0.136-0.910). EQD2 of 65 Gy or more and local control: HR 0.216 (p=0.028).",
    ]),
    "Toxicity: no grade 3 or higher.",
    "Conclusion: high-dose radiotherapy with brachytherapy was well tolerated and effective; concomitant chemotherapy was an independent favourable factor.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9896533")], tags=["Retrospective series"])

# ====================================================================== VaIN
VAIN_RCT = E("Helsinki VaIN trial (Finland; ISRCTN45751386)", "vaginal imiquimod vs laser vaporisation vs expectant management, high-grade vaginal intraepithelial neoplasia (VaIN 2-3)", [
    "Design: pilot randomised three-arm trial, 30 patients (VaIN 2 in 25, VaIN 3 in 5), recruited 2012-2015. Self-administered vaginal imiquimod 12.5 mg over 8 weeks; primary endpoint histological regression to VaIN 1 or less at week 16.",
    "Tainio K, Jakobsson M, Louvanto K, et al. Randomised trial on treatment of vaginal intraepithelial neoplasia: Imiquimod, laser vaporisation and expectant management. Int J Cancer 2016;139(10):2353-2358."
    + sp(PL("Randomised trial on treatment of vaginal intraepithelial neoplasia-Imiquimod, laser vaporisation and expectant management", "Tainio", 2016, pmid=27428506, doi="10.1002/ijc.30275")),
    ("Outcomes (imiquimod, laser, expectant):", [
        "Histological regression 8/10 (80%), 10/10 (100%; p=0.474), 6/9 (67%; p=0.628); no lesion progressed.",
        "HPV clearance 5/8 (63%), 1/9 (11%; p=0.05), 1/6 (17%; p=0.138).",
    ]),
    "Conclusion: vaginal imiquimod appeared as effective as laser treatment in high-grade VaIN (small trial).",
], read=[("Tampere repository abstract", "https://researchportal.tuni.fi/en/publications/randomised-trial-on-treatment-of-vaginal-intraepithelial-neoplasi/"), ("ISRCTN45751386", "https://www.isrctn.com/pdf/45751386")], tags=["Randomised phase II", "Abstract only"])

# ====================================================================== chemoradiation, HPV
MIYAMOTO = E("Harvard (Miyamoto 2013)", "concurrent chemoradiotherapy (20 patients) vs radiotherapy alone (51), primary vaginal cancer", [
    "Design: single-institution retrospective comparison, 71 patients.",
    "Miyamoto DT, Viswanathan AN. Concurrent Chemoradiation for Vaginal Cancer. PLoS One 2013;8(6):e65048."
    + sp(PL("Concurrent chemoradiation for vaginal cancer", "Miyamoto", 2013, doi="10.1371/journal.pone.0065048")),
    ("Outcomes at 3 years (chemoradiotherapy vs radiotherapy alone):", [
        "Overall survival 79% vs 56% (p=0.037); disease-free survival 73% vs 43% (p=0.011).",
        "Disease-free survival, multivariate HR 0.31 (95% CI 0.10-0.97), p=0.04; overall survival, univariate only, HR 0.30 (95% CI 0.09-0.99), p=0.049.",
    ]),
    "Conclusion: concurrent chemotherapy should be considered; the sample is small and prospective trials are needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3676389/")], tags=["Retrospective series"])

HPV_TW = E("Chang Gung, Taiwan (Tung 2024)", "HPV and p16 status and cancer-specific survival, primary vaginal cancer", [
    "Design: retrospective, 79 patients treated 1989-2020 (73 squamous), median follow-up 134.3 months.",
    "Tung HJ, Wang YC, Lin CY, et al. Human papillomavirus prevalence, genotype distribution, and prognostic factors of vaginal cancer. Int J Cancer 2024;155(11):1996-2008."
    + sp(PL("Human papillomavirus prevalence, genotype distribution, and prognostic factors of vaginal cancer", "Tung", 2024, pmid=39046705)),
    ("Outcomes:", [
        "HPV DNA found in 97.5% of tumours with the most sensitive method (98.6% of squamous tumours); HPV16 49.4%, HPV52 15.2%, HPV58 8.9%.",
        "Cancer-specific survival: p16-positive HR 0.29-0.32; stage III/IV HR 3.64-4.56; lymph node metastasis HR 2.81-3.44 (ranges over several models; confidence intervals not in the abstract). 5-year survival was 0% with para-aortic node metastasis.",
    ]),
    "Conclusion: only p16 and stage were independently linked to prognosis.",
], read=[("BVS/MEDLINE abstract", "https://pesquisa.bvsalud.org/portal/resource/e/mdl-39046705")], tags=["Retrospective series", "Abstract only"])

HPV_SE = E("Karolinska (Hellman 2014)", "HPV, p16 and Ki-67 in primary vaginal carcinoma", [
    "Hellman K, Lindquist D, Ranhem C, et al. Human papillomavirus, p16INK4A, and Ki-67 in relation to clinicopathological variables and survival in primary carcinoma of the vagina. Br J Cancer 2014;110:1561-1570."
    + sp(PL("Human papillomavirus, p16(INK4A), and Ki-67 in relation to clinicopathological variables and survival in primary carcinoma of the vagina", "Hellman", 2014, doi="10.1038/bjc.2014.32")),
    "Outcomes: in this series HPV status was not associated with survival, and HPV-positive tumours were diagnosed at more advanced stages, in contrast to the Taiwanese data above.",
], read=[("Br J Cancer full text", "https://www.nature.com/articles/bjc201432")], tags=["Retrospective series"])

# ====================================================================== vaginal toxicity after pelvic RT
COCHRANE_DIL = E("Cochrane review, dilators (Miles and Johnson; republished 2014)", "vaginal dilator therapy during or after pelvic radiotherapy", [
    "Design: systematic review; searches to 2008, assessed as up to date in July 2010, republished in 2014 with unchanged conclusions. No trial comparing dilation with no dilation met the criteria; two randomised trials only studied how to improve dilator use.",
    "Miles T, Johnson N. Vaginal dilator therapy for women receiving pelvic radiotherapy. Cochrane Database Syst Rev 2010;(9):CD007291 (pub3: 2014)."
    + sp(PL("Vaginal dilator therapy for women receiving pelvic radiotherapy", "Miles", 2010, pmid=20824858, doi="10.1002/14651858.CD007291.pub2")),
    "Conclusion: routine dilation during or soon after treatment may be harmful; there is no reliable evidence that regular dilation prevents late effects or improves quality of life. Gentle exploration, or dilation once inflammation has settled, might help, but good comparative data are missing.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4171967")], tags=["No randomised trials included"])

CERENTINI = E("Porto Alegre dilator trial (Brazil; NCT03090217)", "vaginal dilators for 3 months (56) vs control (32) after brachytherapy", [
    "Design: single-centre open randomised trial (1:2), 88 women; only about 30% completed follow-up.",
    "Cerentini TM, Schl&ouml;ttgen J, Viana da Rosa P, et al. Clinical and Psychological Outcomes of the Use of Vaginal Dilators After Gynaecological Brachytherapy: a Randomized Clinical Trial. Adv Ther 2019;36(8):1936-1949."
    + sp(PL("Clinical and Psychological Outcomes of the Use of Vaginal Dilators After Gynaecological Brachytherapy: a Randomized Clinical Trial", "Cerentini", 2019, pmid=31209699, doi="10.1007/s12325-019-01006-4")),
    "Outcomes (intention to treat): no effect on vaginal length (p=0.111), width (p=0.484) or area (p=0.743).",
    "Conclusion: dilators did not change vaginal dimensions within the first 3 months; larger and longer studies are needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822871")])

MARTINS = E("UNICAMP trial (Brazil; RBR-23w5fv)", "topical oestrogen (66) vs testosterone (34) vs lubricant gel (66) vs vaginal dilator (29) after radiotherapy for cervical cancer", [
    "Design: open randomised trial, 195 women, stage I-IIIB, January 2013 to May 2018; 142 completed 12 months; registered retrospectively.",
    "Martins J, Vaz AF, Grion RC, et al. Topical estrogen, testosterone, and vaginal dilator in the prevention of vaginal stenosis after radiotherapy in women with cervical cancer: a randomized clinical trial. BMC Cancer 2021;21:682."
    + sp(PL("Topical estrogen, testosterone, and vaginal dilator in the prevention of vaginal stenosis after radiotherapy in women with cervical cancer: a randomized clinical trial", "Martins", 2021, doi="10.1186/s12885-021-08274-w")),
    ("Outcomes at 12 months:", [
        "Mean vaginal volume fell by 25.47% (115.43 to 88.71 mL) with no difference between arms (p=0.622, 0.407 and 0.844 for the three intervals).",
        "CTCAE stenosis grade worsened significantly with oestrogen, testosterone and gel (all p&lt;0.01) but not with the dilator (p=0.372). This is a within-arm comparison; the authors put the power at 44.9%.",
    ]),
    "Conclusion: vaginal volume fell in all arms without a significant difference; dilator users had less frequent and less severe stenosis at one year.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8191143")])

DELIA = E("Messina hyaluronic acid trial (Italy)", "low-molecular-weight hyaluronic acid vaginal suppositories from day 1 vs control, during adjuvant radiotherapy after surgery for cervical cancer", [
    "Design: randomised, 180 women, treatment and assessment over the 5 weeks of radiotherapy.",
    "Delia P, Sansotta G, Pontoriero A, et al. Clinical Evaluation of Low-Molecular-Weight Hyaluronic Acid-Based Treatment on Onset of Acute Side Effects in Women Receiving Adjuvant Radiotherapy after Cervical Surgery: A Randomized Clinical Trial. Oncol Res Treat 2019;42(4):217-223."
    + sp(PL("Clinical Evaluation of Low-Molecular-Weight Hyaluronic Acid-Based Treatment on Onset of Acute Side Effects in Women Receiving Adjuvant Radiotherapy after Cervical Surgery: A Randomized Clinical Trial", "Delia", 2019, doi="10.1159/000496036")),
    "Outcomes: at the end of radiotherapy nearly 90% of the treated group had no or only mild symptoms, while controls reported moderate or severe symptoms; pain was lower in the treated group (visual analogue scores 1.88 and 6.85). Acute effects only; stenosis was not an endpoint.",
], read=[("Karger abstract", "https://karger.com/ort/article-pdf/42/4/212/4140466/000496036.pdf")], tags=["Abstract only"])

WIERZ = E("Systematic review of topical treatments (Wierzbicka 2021)", "topical agents to prevent vaginitis and vaginal atrophy after radiotherapy", [
    "Design: 4 randomised studies, 376 participants: hyaluronic acid with vitamins A and E (two studies), vitamin E (alpha-tocopherol), and dienestrol (Pitkin 1971).",
    "Wierzbicka A, Mankowska-Wierzbicka D, Cieslewicz S, et al. Interventions Preventing Vaginitis, Vaginal Atrophy after Brachytherapy or Radiotherapy Due to Malignant Tumors of the Female Reproductive Organs - A Systematic Review. Int J Environ Res Public Health 2021;18(8):3932."
    + sp(PL("Interventions Preventing Vaginitis, Vaginal Atrophy after Brachytherapy or Radiotherapy Due to Malignant Tumors of the Female Reproductive Organs-A Systematic Review", "Wierzbicka", 2021, pmid=33918070, doi="10.3390/ijerph18083932")),
    "Outcomes: dyspareunia with dienestrol vs control 23.1% vs 44.4% (p&lt;0.05); hyaluronic acid with vitamins reduced dryness, dyspareunia and mucosal inflammation (p&lt;0.001); vitamin E reduced inflammation (p&lt;0.05) but not dryness or dyspareunia.",
    "Conclusion: all agents showed some benefit, but the data are insufficient; large placebo-controlled trials are needed.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8070443/")])

COCHRANE_SEX = E("Cochrane review, sexual dysfunction (Denton and Maher 2003)", "interventions for the physical aspects of sexual dysfunction after pelvic radiotherapy", [
    "Denton AS, Maher J. Interventions for the physical aspects of sexual dysfunction in women following pelvic radiotherapy. Cochrane Database Syst Rev 2003;(1):CD003750."
    + sp(PL("Interventions for the physical aspects of sexual dysfunction in women following pelvic radiotherapy", "Denton", 2003, doi="10.1002/14651858.CD003750")),
    "Outcomes: 32 references included, 4 suitable for analysis. Best evidence (grade IC) for topical oestrogens and benzydamine against acute vaginal changes; grade IIC for dilators; grade IIIC (case series) for hyperbaric oxygen and surgical reconstruction.",
    "Conclusion: the trials are old and allocation concealment is unclear; better studies are needed.",
], read=[("Cochrane Library abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD003750/abstract")], tags=["Abstract only"])

HADDAD = E("Dilator adherence trial (Haddad 2025, Brazil)", "follow-up by telephone vs text message to support dilator use after brachytherapy for cervical cancer", [
    "Haddad NC, Oliveira MAP, Soares LC. Use of vaginal dilators and effects on vaginal volume and quality of life: a randomized clinical trial. Fisioter Pesqui 2025;32:e24005924en."
    + sp(PL("Use of vaginal dilators and effects on vaginal volume and quality of life: a randomized clinical trial", "Haddad", 2025)),
    "Outcomes: 30 women; adherence did not differ by type of follow-up (p=0.79) and fell from 43.3% in month 1 to 23% in month 6. Larger volume gain in the most adherent women is an observational finding.",
], read=[("Journal abstract", "https://revistas.usp.br/fpusp/en/article/view/240536")], tags=["Abstract only"])

# ====================================================================== staging
CSS_T = ' style="border-collapse:collapse" border="1" cellpadding="4"'


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table{CSS_T}><tr>{h}</tr>{b}</table>"


VULVA_STAGE = HTML("after:Staging",
    "<h4>Current staging: FIGO 2021 and TNM/AJCC Version 9 (added December 2026)</h4>"
    "<p>AJCC Version 9 has applied to vulvar cancer since 2024 and follows FIGO 2021. The AJCC 7th edition below is kept for reading older studies.</p>"
    + table(["FIGO 2021", "TNM (9th)", "Definition"], [
        ["IA", "T1a N0", "Confined to the vulva, 2 cm or less and stromal invasion 1 mm or less"],
        ["IB", "T1b N0", "Confined to the vulva, over 2 cm or stromal invasion over 1 mm"],
        ["II", "T2 N0", "Any size, extension to the lower third of the urethra, lower third of the vagina or lower third of the anus; nodes negative"],
        ["IIIA", "T3; N1mi or N1a", "Extension to the upper two thirds of the urethra or vagina, bladder mucosa or rectal mucosa (T3); or inguinofemoral node metastasis 5 mm or less (N1mi: over 0.2 mm to 2 mm; N1a: over 2 mm to 5 mm)"],
        ["IIIB", "N1b", "Inguinofemoral node metastasis over 5 mm"],
        ["IIIC", "N1c", "Inguinofemoral node metastasis with extracapsular spread"],
        ["IVA", "T4 or N2", "Fixed to the pelvic bone (T4), or fixed or ulcerated inguinofemoral nodes (N2)"],
        ["IVB", "M1", "Distant metastasis, including pelvic lymph nodes"],
    ])
    + "<p><b>What changed from FIGO 2009 / AJCC 7th:</b></p><ul>"
    "<li>Invasion of the upper urethra, upper vagina, bladder mucosa or rectal mucosa moved from stage IVA to IIIA; only fixation to bone (new T4) stays IVA.</li>"
    "<li>The number of positive nodes no longer counts: the size of the metastasis (5 mm) and extracapsular spread decide. Isolated tumour cells are not a node metastasis.</li>"
    "<li>Depth of invasion is measured from the basement membrane of the deepest adjacent dysplastic, tumour-free rete ridge, no longer from the most superficial dermal papilla. This can move tumours from T1b to T1a.</li>"
    "<li>Findings on cross-sectional imaging may be used; p16/HPV status should be recorded; the system covers all vulvar cancers except melanoma.</li></ul>"
    "<p>Note on the older text below: the AJCC edition of 2002 is the 6th, not the 5th (see " + wiki("Vagina/Staging", "Vagina: Staging") + ", which numbers it correctly).</p>"
    '<p class="src">Olawaiye AB, Cotler J, Cuello MA, et al. FIGO staging for carcinoma of the vulva: 2021 revision. Int J Gynaecol Obstet 2021;155(1):43-47. '
    + PL("FIGO staging for carcinoma of the vulva: 2021 revision", "Olawaiye", 2021, pmid=34520062, doi="10.1002/ijgo.13880")
    + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9290586", "PMC full text") + "; "
    + a("https://www.rcpath.org/asset/91CFFCCE%2D53DA%2D4A0B%2DB4843DDF2591A2A0", "RCPath, Appendix A: FIGO 2021 and UICC TNM 9th edition") + "; "
    + a("https://www.facs.org/media/pxxj2ne2/2024_ajcc-staging-insights-into-new-2024-version-9-protocols_handouts.pdf", "ACS/AJCC, new 2024 Version 9 protocols") + ".</p>")

VAGINA_STAGE = HTML("top",
    "<h4>Current staging: AJCC 8th edition and FIGO (added December 2026)</h4>"
    "<p>The AJCC list read in December 2026 still shows the 8th edition as current for the vagina (no Version 9). FIGO still uses its 2009 stages. New against the 7th edition: T1 and T2 are split at 2 cm (T1a/T1b, T2a/T2b), which gives stages IA, IB, IIA and IIB in the AJCC system; FIGO stages I and II are not divided.</p>"
    + table(["AJCC 8th", "TNM", "FIGO", "Definition"], [
        ["IA", "T1a N0 M0", "I", "Confined to the vagina, 2 cm or less"],
        ["IB", "T1b N0 M0", "I", "Confined to the vagina, over 2 cm"],
        ["IIA", "T2a N0 M0", "II", "Through the vaginal wall (paravaginal tissue) but not to the pelvic wall, 2 cm or less"],
        ["IIB", "T2b N0 M0", "II", "As IIA, over 2 cm"],
        ["III", "T1-3 N1 M0", "III", "Pelvic or inguinal node metastasis"],
        ["III", "T3 N0 M0", "III", "Extension to the pelvic wall, or to the lower third of the vagina, or hydronephrosis"],
        ["IVA", "T4, any N, M0", "IVA", "Invasion of the bladder or rectum, or growth out of the pelvis"],
        ["IVB", "Any T, any N, M1", "IVB", "Distant metastasis"],
    ])
    + "<p>Staging of vaginal cancer is clinical, as in cervical cancer. The table in the FIGO Cancer Report 2021 lists growth in the lower third of the vagina under T3; the FIGO wording quoted by the US National Cancer Institute (PDQ, April 2025) defines stage III only as extension to the pelvic wall, so sources differ on this point.</p>"
    '<p class="src">Read at: Adams TS, Rogers LJ, Cuello MA. Cancer of the vagina: 2021 update. Int J Gynaecol Obstet 2021;155(Suppl 1):19-27, '
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9298013", "PMC full text") + " ("
    + PL("Cancer of the vagina: 2021 update", "Adams", 2021, pmid=34669198, doi="10.1002/ijgo.13867") + "); "
    + a("https://www.cancer.org/cancer/types/vaginal-cancer/detection-diagnosis-staging/staging.html", "American Cancer Society, AJCC 8th edition stages (October 2026)") + "; "
    + a("https://www.facs.org/media/4rkpk021/ajcc-current-staging-system.pdf", "AJCC, current staging systems") + "; "
    + a("https://www.cancer.gov/types/vaginal/hp/vaginal-treatment-pdq", "NCI PDQ") + ".</p>")

# ====================================================================== phase III including vaginal cancer
GY006 = E("NRG-GY006 (USA; NCT02466971)", "cisplatin chemoradiotherapy vs the same plus triapine, locally advanced cervical cancer or stage II-IV vaginal cancer", [
    "Design: randomised, phase III, 450 randomised, 448 eligible (224 per arm); 93.3% cervical cancer, vaginal cancer in only 13 vs 17 patients. EBRT 45 Gy in 25 fractions, or IMRT with an integrated boost (47.6 Gy elective, 54.0-59.4 Gy to nodes, in 28 fractions), then HDR brachytherapy 27.5-30.0 Gy in 4-5 fractions (or LDR 35-40 Gy); triapine 25 mg/m<sup>2</sup> three times weekly. Primary endpoint: overall survival.",
    "Leath CA 3rd, Deng W, Mell LK, et al. Incorporation of triapine (T) to cisplatin chemoradiation (CRT) for locally advanced cervical and vaginal cancer: Results from NRG-GY006, a phase III randomized trial. Gynecol Oncol 2025;195:122-133."
    + sp(PL("Incorporation of triapine (T) to cisplatin chemoradiation (CRT) for locally advanced cervical and vaginal cancer: Results from NRG-GY006, a phase III randomized trial", "Leath", 2025, pmid=40101606, doi="10.1016/j.ygyno.2025.03.007")),
    ("Outcomes (chemoradiotherapy vs plus triapine), median follow-up 28 months:", [
        "3-year overall survival 78.1% vs 79.6%, HR 1.018 (95% CI 0.634-1.635); 3-year progression-free survival 69.5% vs 71.4%, HR 1.021 (95% CI 0.694-1.501). Closed for futility at an interim analysis.",
        "No separate result for vaginal cancer was found in the text read.",
    ]),
    "Toxicity: grade 3-5 in 52% vs 49%; two grade 5 events, both with triapine.",
    "Conclusion: triapine added to chemoradiotherapy did not improve overall survival.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12009185"), ("MSKCC record of the abstract", "https://synapse.mskcc.org/synapse/works/223755")])

EMBRAVE = E("Ongoing: EMBRAVE (NCT06514235, Erasmus MC)", "prospective observational cohort of radio(chemo)therapy with image-guided adaptive brachytherapy", [
    "International registry study, not randomised. EBRT 45 Gy in 25 fractions with an integrated nodal boost of 55 or 57.5 Gy in 25 fractions; brachytherapy by department practice, reported with the GEC-ESTRO target concept. No upper patient limit: about 100 patients for estimates of outcome, about 300 for multivariable analysis.",
], read=[("Protocol", "https://cdn.clinicaltrials.gov/large-docs/35/NCT06514235/Prot_SAP_001.pdf"), ("Erasmus MC, study page (status: ongoing)", "https://www.erasmusmc.nl/en/research/projects/embrave")], tags=["No results yet"])

# ====================================================================== guidelines
R_GOG37 = GR("GOG 37 (Homesley 1986)", "Radiation therapy versus pelvic node resection for carcinoma of the vulva with positive groin nodes", "Homesley", 1986, pmid=3785783)
R_GROINSS2 = GR("GROINSS-V II (Oonk 2021)", "Radiotherapy Versus Inguinofemoral Lymphadenectomy as Treatment for Vulvar Cancer Patients With Micrometastases in the Sentinel Node: Results of GROINSS-V II", "Oonk", 2021, pmid=34432481)
R_GROINSS1 = GR("GROINSS-V I long-term (te Grootenhuis 2016)", "Sentinel nodes in vulvar cancer: Long-term follow-up of the GROningen INternational Study on Sentinel nodes in Vulvar cancer (GROINSS-V) I", "te Grootenhuis", 2016, pmid=26428940)
R_CARE1 = GR("AGO-CaRE-1 (Mahner 2015)", "Adjuvant therapy in lymph node-positive vulvar cancer: the AGO-CaRE-1 study", "Mahner", 2015, pmid=25618900)
R_GILL = GR("NCDB (Gill 2015)", "Impact of adjuvant chemotherapy with radiation for node-positive vulvar cancer: A National Cancer Data Base (NCDB) analysis", "Gill", 2015, pmid=25868965)
R_GOG205 = GR("GOG 205 (Moore 2012)", "A phase II trial of radiation therapy and weekly cisplatin chemotherapy for the treatment of locally-advanced squamous cell carcinoma of the vulva: a gynecologic oncology group study", "Moore", 2012, pmid=22079361)
R_GOG279 = GR("NRG/GOG 279 (Horowitz 2024)", "Phase II Trial of Cisplatin, Gemcitabine, and Intensity-Modulated Radiation Therapy for Locally Advanced Vulvar Squamous Cell Carcinoma: NRG Oncology/GOG Study 279", "Horowitz", 2024, pmid=38574312)
R_VISW = GR("Harvard margins and dose (Viswanathan 2013)", "Relationship of margin status and radiation dose to recurrence in post-operative vulvar carcinoma", "Viswanathan", 2013, pmid=23747330)
R_FAUL = GR("Pittsburgh adjuvant RT (Faul 1997)", "Adjuvant radiation for vulvar carcinoma: improved local control", "Faul", 1997, pmid=9226327)
R_RETRO = GR("RetroEMBRAVE (Westerveld 2021)", "Image-Guided Adaptive Brachytherapy (IGABT) for Primary Vaginal Cancer: Results of the International Multicenter RetroEMBRAVE Cohort Study", "Westerveld", 2021, pmid=33806733)
R_NCDB = GR("NCDB (Rajagopalan 2014)", "Adoption and impact of concurrent chemoradiation therapy for vaginal cancer: a National Cancer Data Base (NCDB) study", "Rajagopalan", 2014, pmid=25281493)
R_FRANK = GR("MD Anderson (Frank 2005)", "Definitive radiation therapy for squamous cell carcinoma of the vagina", "Frank", 2005, pmid=15850914)
R_ORTON = GR("SEER brachytherapy (Orton 2016)", "Brachytherapy improves survival in primary vaginal cancer", "Orton", 2016, pmid=27036631)
R_COCHDIL = GR("Cochrane (Miles 2010)", "Vaginal dilator therapy for women receiving pelvic radiotherapy", "Miles", 2010, pmid=20824858)
PAIR = "Papers were chosen by NeoRO to go with each point and are not always the guideline's own references."

ESGO_VULVA = G("top", "Guideline: ESGO vulvar cancer, update 2023", [
    ("Sentinel node", "Sentinel node procedure for unifocal tumours under 4 cm, deeper than T1a, without suspicious groin nodes; radioactive tracer is mandatory. Not established in recurrent disease (IV, C)." + refs(R_GROINSS1), "II, B"),
    ("Sentinel node positive, over 2 mm", "Inguinofemoral lymphadenectomy of the affected groin.", "I, A"),
    ("Sentinel node positive, 2 mm or less or isolated tumour cells", "Postoperative radiotherapy is a safe alternative to lymphadenectomy. Further treatment may be limited to the affected groin." + refs(R_GROINSS2), "III, B"),
    ("Adjuvant radiotherapy to the nodes", "Recommended with more than one metastatic node and/or extracapsular spread after lymphadenectomy." + refs(R_GOG37, R_CARE1), "II, A"),
    ("Adjuvant chemoradiotherapy", "Concurrent radiosensitising chemotherapy should be considered with nodal radiotherapy." + refs(R_GILL), "IV, B"),
    ("Adjuvant radiotherapy to the vulva", "Indicated when invasive disease reaches the margin (and re-excision is not an option). With close but clear margins it may be considered individually, for example with extensive lymphovascular invasion (IV, C)." + refs(R_VISW, R_FAUL), "IV, B"),
    ("Technique and time", "Intensity-modulated techniques (III, B). Volume and dose are set individually (III, A). Surgery to end of radiotherapy preferably under 104 days, without breaks (IV, B).", ""),
    ("Primary chemoradiotherapy", "Treatment of choice for unresectable disease, and to be considered where surgery would be exenterative with a stoma. Overall time over 50 days is linked to more recurrence (IV, B). Assess response at 12 weeks and consider surgery for residual disease." + refs(R_GOG205, R_GOG279), "III, B"),
    ("Recurrence", "Vulvar: excision; re-excision or radiotherapy if margins are involved; definitive (chemo)radiotherapy if advanced and not irradiated before. Groin: lymphadenectomy then (chemo)radiotherapy (IV, B). Pelvic nodes: (chemo)radiotherapy (V, B). Oligometastatic disease: resection and/or stereotactic radiotherapy can be considered (V, B-C).", "IV, B"),
    ("Systemic therapy", "Platinum combination first line for unresectable or metastatic disease (III, B); pembrolizumab (CPS 1 or more) and/or bevacizumab may be added (IV, C); checkpoint inhibitor alone after platinum (III, B).", ""),
    ("Palliation", "Radiotherapy for pelvic symptoms; hypofractionated small volumes can be used, for example 1 x 8 Gy, 5 x 4 Gy or 'quad shot' (3.3-3.7 Gy twice daily for 4 fractions, repeated every 2-4 weeks to 12 fractions).", "IV, B"),
], "Oonk MHM, Planchamp F, Baldwin P, et al. European Society of Gynaecological Oncology Guidelines for the Management of Patients with Vulvar Cancer - Update 2023. Int J Gynecol Cancer 2023;33(7):1023-1043. "
   + PL("European Society of Gynaecological Oncology Guidelines for the Management of Patients with Vulvar Cancer - Update 2023", "Oonk", 2023, pmid=37369376, doi="10.1136/ijgc-2023-004486")
   + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10359596", "PMC full text") + ". No later ESGO update was found up to December 2026. The guideline states no graded dose recommendations. " + PAIR)

NCCN_VULVA = G("top", "Guideline: NCCN vulvar cancer, Version 3.2024", [
    ("Margins", "Positive margin for invasive cancer: consider re-excision, otherwise adjuvant EBRT. Negative margin: observe, or EBRT with other risk factors (close margin, lymphovascular invasion, tumour size, depth over 5 mm, pattern of invasion)." + refs(R_VISW), ""),
    ("Positive sentinel node", "2 mm or less: EBRT with or without concurrent chemotherapy. Over 2 mm: completion lymphadenectomy preferred, then EBRT with or without chemotherapy. Radiotherapy is category 1 with 2 or more positive nodes or extranodal extension." + refs(R_GROINSS2, R_GOG37), ""),
    ("One positive node without extranodal extension after full dissection", "Radiotherapy may be favoured with a large primary, large node, node ratio over 20% or lymphovascular invasion." + refs(R_CARE1), ""),
    ("Dose, primary", "45-50 Gy to the bed with negative margins; 54-60 Gy with close or positive margins; 60-70 Gy to gross disease. Unresectable disease 59.4-64.8 Gy in 1.8 Gy fractions, up to about 70 Gy in selected bulky disease." + refs(R_GOG279), ""),
    ("Dose, groins", "45-50 Gy if uninvolved; 50-55 Gy if positive without extranodal extension or residual; 54-64 Gy with extranodal extension; 60-70 Gy to gross or unresectable nodes.", ""),
    ("Volumes", "Bilateral groins and pelvis when nodes are clinically or radiologically suspicious. No symmetrical expansion around the vessels in the groin; pelvic vessels plus at least 7 mm, excluding bone and muscle; PTV margin 7-10 mm. Midline blocks usually discouraged. Image-guided IMRT is described as essential.", ""),
    ("Concurrent chemotherapy", "Cisplatin preferred (carboplatin if intolerant); cisplatin with fluorouracil as another option; capecitabine with mitomycin, gemcitabine or paclitaxel if no platinum is available." + refs(R_GOG205), ""),
], "Abu-Rustum NR, et al. Vulvar Cancer, Version 3.2024, NCCN Clinical Practice Guidelines in Oncology. J Natl Compr Canc Netw 2024;22(2):117-135. "
   + PL("Vulvar Cancer, Version 3.2024, NCCN Clinical Practice Guidelines in Oncology", "Abu-Rustum", 2024, pmid=38503056, doi="10.6004/jnccn.2024.0013")
   + ". Read at: " + a("https://fasgo.org.ar/images/Cancer_de_vulva_NCCN_Guidelines_3.2024.pdf", "copy of the guideline (FASGO)") + ". Category 2A unless stated. Later NCCN versions need a login and were not read. " + PAIR)

RCR_VULVA = G("top", "Guideline: Royal College of Radiologists (UK), vulvar radiotherapy 2024", [
    ("Definitive, inoperable", "Expert panel 2024: 45-50.4 Gy in 25-28 fractions to elective nodes and vulva, with 60-68 Gy in 30-34 fractions to primary and nodal boost volumes. Dose fractionation, 4th edition: 45 Gy/25, 50 Gy/25 or 50.4 Gy/28, boosted by integrated boost or brachytherapy to 60-68 Gy EQD2, with or without weekly cisplatin 40 mg/m<sup>2</sup>." + refs(R_GOG205, R_GOG279), "Grade C"),
    ("Adjuvant, primary site", "45-50 Gy in 25 fractions; boost by margin: 1 mm or less, at least 60 Gy EQD2; over 1 to 3 mm, 56 Gy EQD2; over 3 mm, 45-50.4 Gy in 25-28 fractions." + refs(R_VISW), "Grade C (45-50 Gy)"),
    ("Adjuvant, nodes", "Sentinel node metastasis 2 mm or less: 50 Gy in 25 fractions. Resected nodes without extracapsular spread: bed boost to at least 56 Gy EQD2; with spread: at least 60 Gy EQD2." + refs(R_GROINSS2), ""),
    ("Brachytherapy boost", "Total at least 60 Gy EQD2; up to 80 Gy EQD2 may be appropriate for disease that is more vulvovaginal.", ""),
    ("Chemotherapy", "Weekly cisplatin 40 mg/m<sup>2</sup> for 4-6 cycles; carboplatin AUC 2 weekly if cisplatin is contraindicated; mitomycin with 5-FU if platinum is contraindicated. Evidence for neoadjuvant chemotherapy is insufficient.", ""),
], "Read at: " + a("https://www.rcr.ac.uk/media/l1zjohkm/rcr-vulval-cancer-treatment-recommendations.pdf", "RCR expert panel recommendations for radiotherapy treatment for vulval cancer (February 2024)") + "; "
   + a("https://www.rcr.ac.uk/media/14pl4jj3/06-gynaecological-cancers-radiotherapy-dose-fractionation-fourth-edition.pdf", "RCR, Radiotherapy dose fractionation, 4th edition, gynaecological cancers") + ". EQD2 with alpha/beta 10. " + PAIR)

BGCS_VULVA = G("top", "Guideline: BGCS vulval cancer, update 2023 (UK)", [
    ("Sentinel node", "Recommended for unifocal tumours under 4 cm (Grade B). Macrometastasis: lymphadenectomy of the affected groin, with radiotherapy as required (Grade C). Micrometastasis or isolated tumour cells: radiotherapy alone, with fewer complications (Grade C)." + refs(R_GROINSS1, R_GROINSS2), "B-C"),
    ("Positive margin", "Re-excision is the treatment of choice (Grade D). If not possible, postoperative vulvar radiotherapy; 60-64 Gy EQD2 should be considered, by EBRT or image-guided brachytherapy (text, no grade seen)." + refs(R_VISW), "D"),
    ("Adjuvant nodal radiotherapy", "Benefit with 2 or more positive nodes or extracapsular spread. The volume covers at least the involved groin and the distal iliac nodes; treating the ipsilateral pelvic nodes should be considered. Start within 8 weeks of surgery and finish within 105 days; IMRT or VMAT." + refs(R_GOG37, R_CARE1, R_GILL), ""),
], "Morrison J, Baldwin P, Hanna L, et al. British Gynaecological Cancer Society (BGCS) vulval cancer guidelines: An update on recommendations for practice 2023. Eur J Obstet Gynecol Reprod Biol 2024;292:210-238. "
   + PL("British Gynaecological Cancer Society (BGCS) vulval cancer guidelines: An update on recommendations for practice 2023", "Morrison", 2024, doi="10.1016/j.ejogrb.2023.11.013")
   + ". Read at: " + a("https://www.bgcs.org.uk/wp-content/uploads/2023/12/BGCS-Vulval-Cancer-Guidelines-Update-2023.pdf", "BGCS PDF") + "; its table of graded radiotherapy recommendations (Table 12) could not be read. " + PAIR)

_NRG = [
    ("Primary, intact", "CTV covers the entire vulva; if tumour extends beyond it, that region plus 1 cm.", ""),
    ("Primary, postoperative", "CTV covers the whole operative bed; close or positive margins should lie about 2 cm inside the CTV.", ""),
    ("Groins", "If one groin is involved, treat both; cover the nodal level above the highest involved node. Exclude tissue deep to the femoral vessels. Skin only if grossly involved.", ""),
    ("Pelvic nodes", "Obturator, internal and external iliac on both sides, for example with distal vaginal involvement; add perirectal and presacral nodes (S1-S3) with anal canal involvement.", ""),
    ("Margin and dose", "PTV margin 0.7-1 cm. Postoperative 45-50 Gy; locally advanced disease 60-70 Gy. Groin bolus is not routine.", ""),
]
NRG_VULVA = G("top", "Guideline: NRG Oncology contouring consensus 2016 (vulva), key points", _NRG,
    "Gaffney DK, King B, Viswanathan AN, et al. Consensus Recommendations for Radiation Therapy Contouring and Treatment of Vulvar Carcinoma. Int J Radiat Oncol Biol Phys 2016;95(4):1191-1200. "
    + PL("Consensus Recommendations for Radiation Therapy Contouring and Treatment of Vulvar Carcinoma", "Gaffney", 2016, pmid=27130794, doi="10.1016/j.ijrobp.2016.02.043")
    + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5189987", "PMC full text") + "; Appendices E1 and E2 (nodal boundaries, dose table) were not read. Atlas links are in the text below.")

OTHER_VULVA = HTML("top",
    "<h4>Where the vulvar guidelines agree and differ on radiotherapy</h4><ul>"
    "<li><b>Agree:</b> radiotherapy instead of lymphadenectomy for sentinel-node metastasis of 2 mm or less; lymphadenectomy for larger ones; nodal radiotherapy with 2 or more positive nodes or extracapsular spread; IMRT; chemoradiotherapy with cisplatin for unresectable disease.</li>"
    "<li><b>Differ, second groin:</b> ESGO allows treatment of the affected groin only (after a positive sentinel node); BGCS covers at least the ipsilateral groin and distal iliac nodes; NRG treats both groins when one is involved.</li>"
    "<li><b>Differ, margins:</b> ESGO indicates vulvar radiotherapy only for a positive margin; NCCN gives 54-60 Gy for close or positive margins; RCR sets the boost by margin width (1 mm or less, 1-3 mm, over 3 mm).</li></ul>"
    "<h4>Other guidelines</h4><ul>"
    "<li><b>FIGO Cancer Report 2025:</b> Olawaiye AB, Cuello MA, Beriwal S, Rogers LJ. Cancer of the vulva: 2025 update. Int J Gynaecol Obstet 2025;171(Suppl 1):36-47. "
    + PL("Cancer of the vulva: 2025 update: FIGO Cancer Report 2025", "Olawaiye", 2025, pmid=40735881, doi="10.1002/ijgo.70390")
    + ". Surgery and/or adjuvant radiotherapy, with definitive chemoradiotherapy as the alternative for advanced tumours. " + tag("Abstract only") + " Read at: "
    + a("https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Cancer-of-the-vulva-2025-update/991022071495404721", "Drexel repository") + ".</li>"
    "<li><b>Spanish Society of Radiation Oncology (GINECOR) 2023:</b> two-round Delphi consensus on EBRT and brachytherapy (technique, volumes, doses) for adjuvant treatment, locally advanced disease and recurrence. Cordoba Largo S, et al. Clin Transl Oncol 2023;25(7):2169-2182. "
    + PL("Radiation therapy for vulvar cancer: consensus technical guidelines of the GINECOR working group of the Spanish Society of Radiation Oncology. Part 2: radiotherapy recommendations", "Cordoba Largo", 2023, pmid=36961728, doi="10.1007/s12094-023-03101-z") + ". " + tag("Abstract only") + "</li>"
    "<li><b>Germany:</b> the S2k guideline (AWMF 015-059) dates from 2016 and is listed as expired; no published update was found.</li>"
    "<li>No GEC-ESTRO brachytherapy recommendation and no ACR/ARS appropriateness criteria for vulvar cancer turned up in the searches.</li></ul>")

POINTER = G("after:Official_Guidelines", "Vulvar cancer guidelines (December 2026)", [
    ("Where to look", "ESGO 2023, NCCN 3.2024, RCR 2024, BGCS 2023, the NRG contouring consensus and the FIGO 2025 report are summarised, with doses and volumes, on " + wiki("Vulva/Guidelines", "Vulva: Guidelines") + ".", ""),
], "NeoRO summary; sources are on that page.")

ESTRO_VAG = G("top", "Guideline: ESTRO/ESGO/SIOPe vaginal cancer, 2023", [
    ("Stage I", "EBRT plus brachytherapy with concomitant cisplatin. Surgery only for lesions up to 2 cm away from urethra and anal canal, if free margins are achievable with acceptable morbidity; avoid combining radical surgery with radiotherapy." + refs(R_FRANK, R_ORTON), "IV, A"),
    ("T2-T4 N0 and any N1", "Definitive platinum-based chemoradiotherapy with a brachytherapy boost is preferred. No valid evidence for neoadjuvant or adjuvant systemic therapy outside trials (V, C)." + refs(R_NCDB, R_RETRO), "IV, A"),
    ("Nodes", "Pelvic nodes are assessed for tumours of the upper two thirds, inguinal nodes for the lower third (IV, A). Sentinel node biopsy alone is not established (V, D).", ""),
    ("EBRT dose (text, no grade)", "45-46 Gy in 1.8-2.0 Gy fractions over 5-6 weeks with weekly cisplatin 40 mg/m<sup>2</sup>; para-aortic field to the renal vessels when pelvic nodes are involved; involved nodes to 55-60 Gy EQD2 including the brachytherapy contribution.", ""),
    ("Brachytherapy (text, no grade)", "Image-guided, preferably with MRI; 30-40 Gy EQD2 for a total D90 to the high-risk CTV of at least 75-85 Gy EQD2." + refs(R_RETRO), ""),
    ("After surgery", "Radiotherapy for positive margins or node metastasis (IV, A); add cisplatin with node metastasis (IV, A), consider it with positive margins (IV, B). Adjuvant brachytherapy only for a well-defined high-risk area.", ""),
    ("Recurrent or metastatic", "Not irradiated before: chemoradiotherapy plus brachytherapy (IV, A). Central recurrence after radiotherapy: exenteration if clear margins are possible, or re-irradiation with image-guided brachytherapy in experienced centres (IV, B). Oligometastatic at diagnosis: consider definitive chemoradiotherapy with brachytherapy plus systemic therapy (IV, C). Short-course palliative radiotherapy for bleeding or pain (IV, A).", ""),
    ("Late effects", "Offer vaginal dilation, lubricants and local oestrogen after chemoradiotherapy. The Cochrane review found no reliable evidence for routine dilation." + refs(R_COCHDIL), "IV, A"),
    ("Children", "Rhabdomyosarcoma and germ cell tumours: brachytherapy preferred over EBRT for the primary; protons preferred if EBRT is needed for rhabdomyosarcoma.", "IV, B"),
], "Nout R, Calaminus G, Planchamp F, et al. ESTRO/ESGO/SIOPe guidelines for the management of patients with vaginal cancer. Radiother Oncol 2023;186:109662, and Int J Gynecol Cancer 2023;33(8):1185-1202 "
   + "(" + PL("ESTRO/ESGO/SIOPe guidelines for the management of patients with vaginal cancer", "Nout", 2023, pmid=37244358) + ", " + a("https://doi.org/10.1136/ijgc-2023-004695", "doi:10.1136/ijgc-2023-004695")
   + "). Read at: " + a("https://ijgc.bmj.com/content/33/8/1185", "Int J Gynecol Cancer") + ". " + PAIR)

GEC_VAG = G("top", "Guideline: GEC-ESTRO target concept for image-guided brachytherapy, 2020", [
    ("Assessment", "Gynaecological examination and MRI are the methods of choice, recorded on a standard form with clinical drawings.", ""),
    ("At diagnosis (EBRT)", "GTV-T init: initial tumour on T2 MRI plus examination. Low-risk CTV: this plus the whole vagina, paravaginal space, paracolpium, parametria and cervix. Elective nodes by site; inguinofemoral nodes added if the lower third is involved.", ""),
    ("At brachytherapy", "GTV-T res: residual tumour. High-risk CTV: residual tumour plus thickened or irregular vaginal wall and grey zones in the paravaginal or parametrial space. Intermediate-risk CTV: at least the initial tumour extent and a 0.5 cm margin, limited by anatomical borders." + refs(R_RETRO), ""),
], "Schmid MP, Fokdal L, Westerveld H, et al. Recommendations from gynaecological (GYN) GEC-ESTRO working group - ACROP: Target concept for image guided adaptive brachytherapy in primary vaginal cancer. Radiother Oncol 2020;145:36-44. "
   + PL("Recommendations from gynaecological (GYN) GEC-ESTRO working group - ACROP: Target concept for image guided adaptive brachytherapy in primary vaginal cancer", "Schmid", 2020, pmid=31874348, doi="10.1016/j.radonc.2019.11.005")
   + ". Read at: " + a("https://www.pubmed.gov/31874348/", "PubMed abstract") + "; the definitions were read in the " + a("https://cdn.clinicaltrials.gov/large-docs/35/NCT06514235/Prot_SAP_001.pdf", "EMBRAVE protocol") + ", which uses this concept.")

RCR_VAG = G("top", "Guideline: RCR dose fractionation, 4th edition (vagina)", [
    ("Definitive EBRT", "45-50 Gy in 25 fractions over 5 weeks. The text notes that concurrent chemotherapy appears to give a survival advantage (level 4)." + refs(R_NCDB), "Grade C"),
    ("HDR brachytherapy after EBRT", "Upper vagina 24-28 Gy in 4 fractions; lower vagina 18.75-20 Gy in 5 fractions; total 70-80 Gy EQD2." + refs(R_RETRO), "Grade C"),
], "Read at: " + a("https://www.rcr.ac.uk/media/14pl4jj3/06-gynaecological-cancers-radiotherapy-dose-fractionation-fourth-edition.pdf", "RCR, Radiotherapy dose fractionation, 4th edition, gynaecological cancers") + ".")

FIGO_VAG = G("top", "Guideline: FIGO Cancer Report, vagina (2021 update)", [
    ("Locally advanced", "EBRT plus brachytherapy to a total of 70-80 Gy with concurrent weekly cisplatin is described as the current standard." + refs(R_NCDB), ""),
    ("Dose", "70 Gy is described as the threshold for better outcome; doses above 70 Gy are linked to more grade 3-4 toxicity." + refs(R_RETRO), ""),
    ("Volume and technique", "External iliac and obturator nodes, plus inguinal nodes for tumours of the distal vagina. Image-guided brachytherapy may allow a higher tumour dose.", ""),
    ("Young women", "Ovarian transposition may be offered before radiotherapy.", ""),
], "Adams TS, Rogers LJ, Cuello MA. Cancer of the vagina: 2021 update. Int J Gynaecol Obstet 2021;155(Suppl 1):19-27. "
   + PL("Cancer of the vagina: 2021 update", "Adams", 2021, pmid=34669198, doi="10.1002/ijgo.13867") + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9298013", "PMC full text")
   + ". A 2025 update exists (" + a("https://researchexchange.ocrahope.org/papers/ijgo-70325", "listing") + ") but could not be read.")

S2K_VAG = G("top", "Guideline: German S2k guideline, vaginal cancer (published 2019)", [
    ("Stages II-IV", "Radio(chemo)therapy is the standard. MRI at the start of planning and to monitor treatment.", "Expert consensus"),
    ("Primary radiotherapy", "Tumour and safety margin to over 70 Gy, with brachytherapy playing an important role; to be offered as simultaneous radiochemotherapy (cisplatin with or without 5-FU, or mitomycin with or without 5-FU)." + refs(R_FRANK), "Expert consensus"),
    ("Nodes", "If nodal staging was indicated but not done, irradiate inguinofemoral and pelvic nodes on both sides. Regions shown to be free of metastasis are not irradiated. Pelvic node metastasis: bilateral pelvic irradiation even if one-sided.", "Expert consensus"),
    ("After surgery", "Radiotherapy to the tumour bed after R1 or R2 resection when a second resection is not feasible. A narrow but clear margin alone is no indication.", "Expert consensus"),
], "Schn&uuml;rch HG, et al. Diagnosis, Therapy and Follow-up of Vaginal Cancer and Its Precursors. Geburtshilfe Frauenheilkd 2019;79(10):1060-1078. "
   + PL("Diagnosis, Therapy and Follow-up of Vaginal Cancer and Its Precursors.", "Schnurch", 2019, pmid=31680701, doi="10.1055/a-0919-4959") + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6820713", "PMC full text") + ".")

ABS_VAG = G("top", "Guideline: ABS interstitial brachytherapy 2012, key points", [
    ("Who", "Interstitial brachytherapy should be considered for bulky disease (thicker than about 0.5 cm) in primary vaginal cancer or vaginal recurrence of endometrial cancer.", ""),
    ("Planning", "Three-dimensional planning with CT and/or MRI; conform to the CTV and limit rectum, bladder, urethra and sigmoid. The dose tables were not read; the EMBRAVE protocol quotes ABS totals of 70-85 Gy for the upper vagina and 70-75 Gy for distal disease near the vulva or rectovaginal septum.", ""),
], "Beriwal S, Demanes DJ, Erickson B, et al. American Brachytherapy Society consensus guidelines for interstitial brachytherapy for vaginal cancer. Brachytherapy 2012;11(1):68-75. "
   + PL("American Brachytherapy Society consensus guidelines for interstitial brachytherapy for vaginal cancer", "Beriwal", 2012, pmid=22265440, doi="10.1016/j.brachy.2011.06.008") + ". Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/22265440/", "PubMed abstract") + ".")

OTHER_VAG = HTML("top",
    "<h4>Other sources on vaginal cancer</h4><ul>"
    "<li><b>NCCN Vaginal Cancer, Version 2.2026:</b> Abu-Rustum NR, Sambandam V, et al. (J Natl Compr Canc Netw 2026). Covers work-up, staging, principles of radiotherapy, primary treatment, recurrence and systemic therapy, much of it extrapolated from cervical cancer. Only a short summary could be read, so no recommendation is quoted. Read at: "
    + a("https://researchexchange.ocrahope.org/papers/jnccn-2026-0011", "listing with summary") + ".</li>"
    "<li><b>US National Cancer Institute PDQ (April 2025):</b> stage I thicker than 0.5 cm: at least 75 Gy to the primary, with 45-50 Gy to pelvic and/or inguinal nodes for lower-third lesions. Stages II-IVA: total tumour dose 75-80 Gy and 55-60 Gy at the lateral pelvic wall; if EBRT alone, 65-70 Gy with shrinking fields. Read at: "
    + a("https://www.cancer.gov/types/vaginal/hp/vaginal-treatment-pdq", "cancer.gov") + ".</li>"
    "<li>No separate BGCS guideline for vaginal cancer was found.</li></ul>")

# ====================================================================== gestational trophoblastic disease
GTD_SCORE = HTML("top",
    "<h4>Gestational trophoblastic disease (added December 2026)</h4>"
    "<p>The wikibook has no page on this disease. It is treated mainly with chemotherapy; radiotherapy has a small role, almost only for brain metastases.</p>"
    "<p><b>FIGO 2000 prognostic score for gestational trophoblastic neoplasia (GTN)</b></p>"
    + table(["Factor", "0", "1", "2", "4"], [
        ["Age", "under 40", "40 or over", "-", "-"],
        ["Previous pregnancy", "Mole", "Miscarriage", "Term", "-"],
        ["Months since that pregnancy", "&lt;4", "4 to &lt;7", "7 to &lt;13", "13 or more"],
        ["hCG before treatment (IU/L)", "&lt;1,000", "1,000 to &lt;10,000", "10,000 to &lt;100,000", "100,000 or more"],
        ["Largest tumour, uterus included", "-", "3 to &lt;5 cm", "5 cm or more", "-"],
        ["Site of metastases", "Lung", "Spleen, kidney", "Gastrointestinal", "Liver, brain"],
        ["Number of metastases", "-", "1-4", "5-8", "&gt;8"],
        ["Failed chemotherapy", "-", "-", "Single drug", "2 or more drugs"],
    ])
    + "<p>0-6 low risk; 7 or more high risk; 13 or more ultra-high risk. The score table read prints hCG in IU/mL; the FIGO 2025 report gives the same cut-offs in mIU/mL, which equals IU/L.</p>"
    '<p class="src">Read at: Lok 2025 (guideline box below), Tables A1 and A3; hCG units from Ngan 2025, Table 2.</p>')

JIANG = E("Chinese multicentre trial (Jiang 2025; NCT04562558)", "biweekly single-dose dactinomycin vs 8-day methotrexate with folinic acid, low-risk GTN with FIGO score 0-4", [
    "Design: randomised, 228 patients, 8 centres, September 2020 to June 2024.",
    "Jiang F, Xiang Y, et al. Efficacy and safety of biweekly single-dose actinomycin D versus multiday methotrexate in low-risk gestational trophoblastic neoplasia: a prospective multicenter randomized trial. Ann Oncol 2025;36(10):1123-1131."
    + sp(PL("Efficacy and safety of biweekly single-dose actinomycin D versus multiday methotrexate in low-risk gestational trophoblastic neoplasia: a prospective multicenter randomized trial", "Jiang", 2025, doi="10.1016/j.annonc.2025.06.006")),
    "Outcomes: complete response to the single agent 72.8% vs 54.4% (p=0.0038); median time to remission 7.86 vs 9.43 weeks (p=0.0296); all resistant patients were cured by combination chemotherapy; recurrence 0.88% in both arms.",
    "Conclusion: dactinomycin gave a higher response rate, with more nausea, vomiting and hair loss; methotrexate gave more liver enzyme rises.",
], read=[("Abstract summary", "https://researchexchange.ocrahope.org/papers/j-annonc-2025-06-006"), ("Peking Union Medical College Hospital", "https://www.pumch.cn/en/detail/42463.html")], tags=["Abstract only"])

GOG174 = E("GOG 174 (USA; NCT00003702)", "weekly intramuscular methotrexate 30 mg/m<sup>2</sup> vs biweekly dactinomycin 1.25 mg/m<sup>2</sup>, low-risk GTN", [
    "Design: randomised phase III, 240 enrolled, 216 analysed.",
    "Osborne RJ, Filiaci V, Schink JC, et al. Phase III trial of weekly methotrexate or pulsed dactinomycin for low-risk gestational trophoblastic neoplasia: a Gynecologic Oncology Group study. J Clin Oncol 2011;29(7):825-831."
    + sp(PL("Phase III trial of weekly methotrexate or pulsed dactinomycin for low-risk gestational trophoblastic neoplasia: a gynecologic oncology group study", "Osborne", 2011, pmid=21263100, doi="10.1200/JCO.2010.30.4386")),
    "Outcomes: complete response 53% (57/107) vs 70% (76/109), p=0.01. With a score of 5-6 or choriocarcinoma 1/11 vs 5/12.",
    "Conclusion: dactinomycin was superior to this weekly methotrexate schedule.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3068058")])

GOG275 = E("NRG/GOG 275 (international; NCT01535053)", "pulsed dactinomycin vs multi-day methotrexate, low-risk GTN", [
    "Design: randomised phase III non-inferiority trial; closed for poor accrual with 57 of 384 planned patients, so the primary question was not answered.",
    "Schink JC, Filiaci V, Huang HQ, et al. An international randomized phase III trial of pulse actinomycin-D versus multi-day methotrexate for the treatment of low risk gestational trophoblastic neoplasia; NRG/GOG 275. Gynecol Oncol 2020;158(2):354-360."
    + sp(PL("An international randomized phase III trial of pulse actinomycin-D versus multi-day methotrexate for the treatment of low risk gestational trophoblastic neoplasia; NRG/GOG 275", "Schink", 2020, pmid=32460997, doi="10.1016/j.ygyno.2020.05.013")),
    "Outcomes: complete response 79% (22/28) vs 88% (23/26), not significant; all patients survived.",
    "Toxicity: more mucositis with methotrexate (p=0.001).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7432963")])

COCH_LOW = E("Cochrane review, first-line treatment of low-risk GTN (Lawrie 2016)", "methotrexate vs dactinomycin", [
    "Design: 7 randomised trials, 667 women; 6 trials (577 women) in the main analysis.",
    "Lawrie TA, Alazzam M, Tidy J, et al. First-line chemotherapy in low-risk gestational trophoblastic neoplasia. Cochrane Database Syst Rev 2016;(6):CD007102."
    + sp(PL("First-line chemotherapy in low-risk gestational trophoblastic neoplasia", "Lawrie", 2016, pmid=27281496, doi="10.1002/14651858.CD007102.pub4")),
    "Outcomes: primary cure with methotrexate vs dactinomycin RR 0.65 (95% CI 0.57-0.75); treatment failure RR 3.55 (95% CI 1.81-6.95). Severe adverse events RR 0.35 (95% CI 0.08-1.66).",
    "Conclusion: dactinomycin probably gives more primary cures; differences in side effects are uncertain. GOG 275 and the Chinese trial below came later.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6768658")])

HAO = E("Meta-analysis (Hao 2021)", "dactinomycin vs methotrexate, randomised and high-quality non-randomised studies", [
    "Hao J, Zhou W, Zhang M, et al. Direct comparisons of efficacy and safety between actinomycin-D and methotrexate in women with low-risk gestational trophoblastic neoplasia: a meta-analysis of randomized and high-quality non-randomized studies. BMC Cancer 2021;21:1122."
    + sp(PL("Direct comparisons of efficacy and safety between actinomycin-D and methotrexate in women with low-risk gestational trophoblastic neoplasia: a meta-analysis of randomized and high-quality non-randomized studies", "Hao", 2021, doi="10.1186/s12885-021-08849-7")),
    "Outcomes: complete remission 80.2% vs 65.1%, OR 2.15 (95% CI 1.70-2.73); randomised trials only OR 2.17 (95% CI 1.49-3.16). Nausea OR 2.35 (95% CI 1.68-3.27), alopecia OR 2.76 (95% CI 1.60-4.75), liver toxicity OR 0.38 (95% CI 0.19-0.76).",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8524874/")])

COCH_PROPH = E("Cochrane review, prophylactic chemotherapy (Wang 2017)", "chemotherapy at evacuation of a complete mole vs none", [
    "Design: 3 randomised trials, 613 participants.",
    "Wang Q, et al. Prophylactic chemotherapy for hydatidiform mole to prevent gestational trophoblastic neoplasia. Cochrane Database Syst Rev 2017;(9):CD007289."
    + sp(PL("Prophylactic chemotherapy for hydatidiform mole to prevent gestational trophoblastic neoplasia", "Wang", 2017, doi="10.1002/14651858.CD007289.pub3")),
    "Outcomes: fewer GTN, RR 0.37 (95% CI 0.24-0.57; 550 participants, low-quality evidence); later diagnosis and more courses needed when GTN did occur.",
    "Conclusion: the practice cannot currently be recommended because of poor trials, possible drug resistance, delay and toxicity.",
], read=[("Cochrane", "https://www.cochrane.org/evidence/CD007289_prophylactic-preventive-chemotherapy-hydatidiform-mole-molar-pregnancy-prevent-cancerous-growth")])

HEMIDA = E("Second curettage trial (Hemida 2019, Egypt; NTR3390)", "second uterine curettage before methotrexate vs none, low-risk GTN after a mole", [
    "Design: randomised phase III, 89 patients, 43 per arm analysed, October 2011 to February 2016.",
    "Hemida R, Vos EL, El-Deek B, et al. Second Uterine Curettage and the Number of Chemotherapy Courses in Postmolar Gestational Trophoblastic Neoplasia: A Randomized Controlled Trial. Obstet Gynecol 2019;133(5):1024-1031."
    + sp(PL("Second Uterine Curettage and the Number of Chemotherapy Courses in Postmolar Gestational Trophoblastic Neoplasia: A Randomized Controlled Trial", "Hemida", 2019, pmid=30969220)),
    "Outcomes (curettage vs control): courses to normal hCG 3.8 vs 4.4 (p=0.14); relapse in the first year similar.",
    "Conclusion: second curettage reduced neither chemotherapy courses nor relapse. In contrast, the single-arm phase II GOG 242 (Osborne 2016, 60 patients, curettage instead of chemotherapy) cured 24 of 60 (40%)" + sp(PL("Second Curettage for Low-Risk Nonmetastatic Gestational Trophoblastic Neoplasia", "Osborne", 2016, pmid=27500329, doi="10.1097/AOG.0000000000001554")) + ", but none of 5 with a score of 5-6.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/30969220"), ("GOG 242, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4993663")], tags=["Abstract only"])

FAEV = E("FAEV vs EMA/CO (Peking Union; ChiCTR1800017423)", "primary multi-agent chemotherapy for GTN", [
    "Design: open randomised trial, 94 patients, 2015-2019; 46 and 43 analysed.",
    "Ji M, Jiang S, Zhao J, et al. Efficacies of FAEV and EMA/CO regimens as primary treatment for gestational trophoblastic neoplasia. Br J Cancer 2022;127:524-530."
    + sp(PL("Efficacies of FAEV and EMA/CO regimens as primary treatment for gestational trophoblastic neoplasia", "Ji", 2022, doi="10.1038/s41416-022-01809-3")),
    "Outcomes: complete remission 89.1% vs 79.1% (p=0.193); relapse 8.7% vs 9.3% (p=0.604); grade 4 myelosuppression before G-CSF 60.9% vs 32.6% (p=0.008). No deaths from disease.",
    "Conclusion: comparable efficacy and toxicity; FAEV may be another first-line option.",
], read=[("Br J Cancer", "https://www.nature.com/articles/s41416-022-01809-3")])

IO_GTN = E("Checkpoint inhibitors: prospective single-arm trials", "avelumab; camrelizumab with apatinib", [
    "<b>TROPHIMMUN cohort A</b> (France; NCT03135769): avelumab after failure of single-agent chemotherapy, 15 patients; hCG normalised in 8 (53%), no relapse in them at about 29 months. You B, et al. J Clin Oncol 2020;38(27):3129-3137." + sp(PL("Avelumab in Patients With Gestational Trophoblastic Tumors With Resistance to Single-Agent Chemotherapy: Cohort A of the TROPHIMMUN Phase II Trial", "You", 2020, pmid=32716740)),
    "<b>TROPHAMET</b> (France; NCT04396223): first-line avelumab with methotrexate in low-risk disease, phase I/II, 27 patients; hCG normalised in 96.2% of 26 (90% CI 85.9-97.9), no relapse at a median of 41 months. You B, et al. JAMA Oncol 2026.",
    "<b>CAP 01</b> (China; NCT04047017): camrelizumab with apatinib in high-risk chemorefractory or relapsed disease, phase II, 20 patients; response 55% (95% CI 32-77), complete in 10 of 20, median progression-free survival 9.5 months. Cheng H, et al. Lancet Oncol 2021;22(11):1609-1617." + sp(PL("Camrelizumab plus apatinib in patients with high-risk chemorefractory or relapsed gestational trophoblastic neoplasia (CAP 01): a single-arm, open-label, phase 2 trial", "Cheng", 2021, pmid=34624252)),
    "No randomised trial of a checkpoint inhibitor in GTN was found.",
], read=[("TROPHIMMUN, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7499607"), ("TROPHAMET, ASCO Post June 2026", "https://ascopost.com/news/june-2026/first-line-avelumab-plus-methotrexate-in-low-risk-gestational-trophoblastic-tumors/"),
         ("CAP 01, ASCO Post October 2021", "https://ascopost.com/news/october-2021/camrelizumabapatinib-for-high-risk-chemorefractory-or-relapsed-gestational-trophoblastic-neoplasia")], tags=["Single-arm phase II"])

GTN_RT = E("Radiotherapy for brain metastases", "reviews of retrospective series; no randomised trial exists", [
    "<b>Barcellini 2023:</b> 20 studies, 270 patients irradiated for brain metastases (253 whole brain, 16 stereotactic, 1 Gamma Knife); whole-brain dose 2-40 Gy. In one series 5-year local control was 91% with 22 Gy or more vs 24% below 22 Gy; severe proliferative retinopathy in 15.4% of the whole-brain group. Cancers (Basel) 2023;15(19):4817."
    + sp(PL("Radiation Therapy for Gestational Trophoblastic Neoplasia: Forward-Looking Lessons Learnt", "Barcellini", 2023, doi="10.3390/cancers15194817")),
    "<b>Borella 2022:</b> modern series rely on methotrexate-containing chemotherapy, with survival of 85% (Savage 2015, 27 patients, no whole-brain radiotherapy, 5 stereotactic for residual tumour). The authors do not support whole-brain radiotherapy at first diagnosis. Front Oncol 2022;12:859071."
    + sp(PL("From Uterus to Brain: An Update on Epidemiology, Clinical Features, and Treatment of Brain Metastases From Gestational Trophoblastic Neoplasia", "Borella", 2022, pmid=35493999, doi="10.3389/fonc.2022.859071")),
], read=[("Barcellini, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10571950/"), ("Borella, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9045690")], tags=["No randomised trials included"])

R_JIANG = GR("Jiang 2025", "Efficacy and safety of biweekly single-dose actinomycin D versus multiday methotrexate in low-risk gestational trophoblastic neoplasia: a prospective multicenter randomized trial", "Jiang", 2025, doi="10.1016/j.annonc.2025.06.006")
R_174 = GR("GOG 174 (Osborne 2011)", "Phase III trial of weekly methotrexate or pulsed dactinomycin for low-risk gestational trophoblastic neoplasia: a gynecologic oncology group study", "Osborne", 2011, pmid=21263100)
R_275 = GR("GOG 275 (Schink 2020)", "An international randomized phase III trial of pulse actinomycin-D versus multi-day methotrexate for the treatment of low risk gestational trophoblastic neoplasia; NRG/GOG 275", "Schink", 2020, pmid=32460997)
R_242 = GR("GOG 242 (Osborne 2016)", "Second Curettage for Low-Risk Nonmetastatic Gestational Trophoblastic Neoplasia", "Osborne", 2016, pmid=27500329)
R_HEM = GR("Hemida 2019", "Second Uterine Curettage and the Number of Chemotherapy Courses in Postmolar Gestational Trophoblastic Neoplasia: A Randomized Controlled Trial", "Hemida", 2019, pmid=30969220)
R_FAEV = GR("Ji 2022", "Efficacies of FAEV and EMA/CO regimens as primary treatment for gestational trophoblastic neoplasia", "Ji", 2022, doi="10.1038/s41416-022-01809-3")
R_COCHP = GR("Cochrane (Wang 2017)", "Prophylactic chemotherapy for hydatidiform mole to prevent gestational trophoblastic neoplasia", "Wang", 2017, doi="10.1002/14651858.CD007289.pub3")
R_BAR = GR("Barcellini 2023", "Radiation Therapy for Gestational Trophoblastic Neoplasia: Forward-Looking Lessons Learnt", "Barcellini", 2023, doi="10.3390/cancers15194817")
R_BOR = GR("Borella 2022", "From Uterus to Brain: An Update on Epidemiology, Clinical Features, and Treatment of Brain Metastases From Gestational Trophoblastic Neoplasia", "Borella", 2022, pmid=35493999)
R_TROPH = GR("TROPHIMMUN (You 2020)", "Avelumab in Patients With Gestational Trophoblastic Tumors With Resistance to Single-Agent Chemotherapy: Cohort A of the TROPHIMMUN Phase II Trial", "You", 2020, pmid=32716740)

GTD_GUIDE = G("top", "Guidelines: gestational trophoblastic disease (EOTTD/ESGO/GCIG/ISSTD 2025; FIGO 2025)", [
    ("Low risk (score 0-6)", "Single-agent methotrexate with folinic acid or dactinomycin. Multi-agent treatment from the start for metastatic choriocarcinoma or very high hCG (EOTTD group: over 410,000 IU/L without, over 150,000 IU/L with metastases)." + refs(R_174, R_275, R_JIANG), ""),
    ("High risk (7 or more)", "Multi-agent chemotherapy, usually EMA/CO, in a referral centre; survival above 96%. Low-dose etoposide-cisplatin first for 1-3 weeks in ultra-high-risk disease (13 or more)." + refs(R_FAEV), ""),
    ("Brain metastases", "Raise the methotrexate dose (FIGO: 1 g/m<sup>2</sup>); intrathecal methotrexate is used by some centres without consensus. FIGO: whole-brain radiotherapy is not recommended in newer guidelines, since there is no evidence of a higher cure rate; older practice was 30 Gy in 2 Gy fractions with chemotherapy. Stereotactic radiotherapy can be considered for residual viable lesions." + refs(R_BAR, R_BOR), ""),
    ("Second curettage", "FIGO: not routine; may be considered for bleeding with molar remnants. EOTTD group: an option on the basis of a 40% cure rate, but avoid repeated curettage." + refs(R_242, R_HEM), ""),
    ("Prophylactic chemotherapy", "FIGO: only where the risk is much raised or hCG follow-up is not reliable." + refs(R_COCHP), ""),
    ("Immunotherapy", "EOTTD group: not yet standard. FIGO: consider PD-1 inhibitors in resistant or recurrent disease; avelumab is not standard after methotrexate failure in low-risk disease." + refs(R_TROPH), ""),
    ("Placental site and epithelioid tumours", "Stage I within 48 months of the pregnancy: hysterectomy. Otherwise surgery plus platinum-based chemotherapy.", ""),
], "Lok C, van Trommel N, Braicu EI, et al. Practical Guidelines for the Treatment of Gestational Trophoblastic Disease (EOTTD-ESGO-GCIG-ISSTD). J Clin Oncol 2025;43(18):2119-2128, "
   + PL("Practical Guidelines for the Treatment of Gestational Trophoblastic Disease: Collaboration of the European Organisation for the Treatment of Trophoblastic Disease (EOTTD)-European Society of Gynaecologic Oncology (ESGO)-Gynecologic Cancer InterGroup (GCIG)-International Society for the Study of Trophoblastic Diseases (ISSTD)", "Lok", 2025, pmid=40359461, doi="10.1200/JCO-24-02326")
   + ", read at " + a("https://orbi.uliege.be/bitstream/2268/340461/1/2025-JCO-GTD%20GTN-Guidelines-Lok.pdf", "University of Li&egrave;ge repository") + "; Ngan HYS, Seckl MJ, Berkowitz RS, et al. Diagnosis and management of gestational trophoblastic disease: 2025 update. Int J Gynaecol Obstet 2025;171(Suppl 1):78-86, "
   + PL("Diagnosis and management of gestational trophoblastic disease: 2025 update", "Ngan", 2025, doi="10.1002/ijgo.70275") + ", read as a copy of the PMC full text (PMC12411817). Neither uses formal grades of evidence. " + PAIR)

GTD_TRIALS = S("top", "Gestational trophoblastic disease: trials and reviews", [COCH_LOW, JIANG, GOG174, GOG275, HAO, COCH_PROPH, HEMIDA, FAEV, IO_GTN, GTN_RT])

# ====================================================================== END: boxes
BOXES = [
    (T, "after:Primary_Radiotherapy", "Image-guided brachytherapy, dose and technique (added December 2026)",
     "No randomised trial testing radiotherapy dose, technique or brachytherapy in primary vaginal cancer was found; the evidence is retrospective.",
     [RETROEMBRAVE, WANG, GUERRI, GEBHARDT, EMBRAVE]),
    (T, "after:Chemo-RT", "Concurrent chemotherapy (added December 2026)",
     "No randomised comparison of radiotherapy with and without chemotherapy in vaginal cancer was found. NRG-GY006 is the only phase III radiotherapy trial found that admitted vaginal cancer.",
     [GY006, NCDB_CCRT, SEER_CRT, HEIDELBERG, MIYAMOTO]),
    (T, "after:Overview", "Intraepithelial neoplasia: randomised trial (added December 2026)", "", [VAIN_RCT]),
    (T, "after:Sequellae_of_Radiation_Therapy", "Preventing vaginal stenosis and dryness after pelvic radiotherapy (added December 2026)",
     "Randomised trials exist mainly in cervical cancer; most are small.",
     [COCHRANE_DIL, CERENTINI, MARTINS, HADDAD, WIERZ, DELIA, COCHRANE_SEX]),
    (O, "after:Prognostic_Factors", "HPV and p16 status (added December 2026)", "", [HPV_TW, HPV_SE]),
    ("Vulva", None, "", "", [VULVA_STAGE]),
    ("Vulva", None, "", "", [POINTER]),
    ("Vulva/Guidelines", None, "", "", [OTHER_VULVA, ESGO_VULVA, NCCN_VULVA, RCR_VULVA, BGCS_VULVA, NRG_VULVA]),
    ("Vagina/Staging", None, "", "", [VAGINA_STAGE]),
    ("Vagina/Guidelines", None, "", "", [ESTRO_VAG, GEC_VAG, RCR_VAG, FIGO_VAG, S2K_VAG, ABS_VAG, OTHER_VAG]),
    ("GYN", None, "", "", [GTD_SCORE, GTD_GUIDE, GTD_TRIALS]),
]
NAMES = {
    T: ["NRG-GY006", "RetroEMBRAVE", "Wang 2024 dose-response", "Guerri 2018 systematic review", "Pittsburgh multichannel cylinder",
        "NCDB chemoradiotherapy", "SEER chemoradiotherapy", "Heidelberg", "Helsinki VaIN trial",
        "Harvard chemoradiotherapy series", "Cochrane dilator review", "Porto Alegre dilator trial", "UNICAMP oestrogen, testosterone and dilator trial",
        "Dilator adherence trial", "Messina hyaluronic acid trial", "Topical treatment review 2021", "Cochrane sexual dysfunction review"],
    O: ["HPV and p16 series (Taiwan 2024, Karolinska 2014)"],
    "Vagina/Staging": ["AJCC 8th edition and FIGO"],
    "Vulva": ["FIGO 2021 and AJCC Version 9 staging"],
    "Vulva/Guidelines": ["ESGO 2023", "NCCN 3.2024", "RCR 2024", "BGCS 2023", "NRG contouring 2016", "FIGO 2025", "GINECOR 2023"],
    "Vagina/Guidelines": ["ESTRO/ESGO/SIOPe 2023", "GEC-ESTRO target concept 2020", "RCR 4th edition", "FIGO 2021", "German S2k 2019", "ABS 2012", "NCI PDQ 2025"],
    "GYN": ["Gestational trophoblastic disease: FIGO score, EOTTD/ESGO/GCIG/ISSTD and FIGO 2025 guidelines", "GOG 174", "GOG 275", "Jiang 2025", "Cochrane first-line and prophylactic chemotherapy",
            "Meta-analysis 2021", "Second curettage trial", "FAEV vs EMA/CO", "TROPHIMMUN", "TROPHAMET", "CAP 01", "Radiotherapy for brain metastases"],
}
UNREADABLE = [
    "NCCN Vaginal Cancer 2.2026 (JNCCN 2026): only a short summary was readable; later NCCN vulvar versions need a login.",
    "FIGO Cancer Report 2025, vulva: abstract only (publisher page refused); vagina 2025: not readable, the 2021 version was used.",
    "BGCS 2023: Table 12 with the graded radiotherapy recommendations did not come through.",
    "NRG contouring 2016: Appendices E1 and E2; ABS 2012: dose tables; GEC-ESTRO 2020: abstract only (definitions taken from the EMBRAVE protocol).",
    "GINECOR 2023 (Spanish consensus): abstract only.",
    "Dinicola 2015 and Pitkin 1971 (randomised studies of vaginal suppositories): only through the 2021 systematic review.",
]
NO_RESULTS = [
    "EMBRAVE (NCT06514235): prospective observational cohort of image-guided adaptive brachytherapy in vaginal cancer, ongoing (Erasmus MC page); not randomised.",
    "NCT04756713: second uterine evacuation in low-risk gestational trophoblastic neoplasia; listed at ClinicalTrials.gov, status not readable.",
    "NCT05139095: camrelizumab plus apatinib in high-risk gestational trophoblastic neoplasia, listed at ClinicalTrials.gov; status not read.",
    "No ongoing phase III trial of radiotherapy specific to vaginal cancer was found.",
]
ERRORS = [
    "Vulva, Staging: 'AJCC 5th Edition (2002)' and 'Changes from 5th edition': the 2002 edition is the 6th (the book's own page Vagina/Staging says '6th Edition (2002)').",
]
