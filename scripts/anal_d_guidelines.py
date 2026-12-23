"""Anal canal D: guideline boxes for Anal_canal/Guidelines and an AJCC Version 9 / UICC TNM9 box for
Anal_canal/Staging.

Source notes: /mnt/project-files/neoro-notes/anal/anal_D_guidelines.md (research session 23 December 2026).
Grades are shown exactly as printed; where only a summary was read, the box says so. The UK RCR guidance is on
Anal_canal/RT_Technique (module anal_b_rt). Defines BOXES, NAMES and UNREADABLE for scripts/gen_anal.py.
"""
from neoro_lib import G, HTML, a, wiki
from anal_common import PL

GL = "Anal_canal/Guidelines"
ST = "Anal_canal/Staging"
RTT = wiki("Anal_canal/RT_Technique", "RT Technique page")
RND = wiki("Anal_canal/Randomized", "Randomized Evidence page")

INTRO = HTML("top",
    "<h4>Anal cancer guidelines: December 2026 update</h4>"
    "<p>The orange boxes below give current guidelines, with grades exactly as printed. The UK RCR 2024 planning guidance, the Nordic and ECOG-ACRIN contouring documents and the dose trials are on the "
    + RTT + "; the trials behind the recommendations are on the " + RND + ". AJCC Version 9 and UICC TNM9 are on the "
    + wiki("Anal_canal/Staging", "Staging page") + ".</p>"
    "<p><b>Where the guidelines differ (as printed):</b></p><ul>"
    "<li>Elective nodal dose: UK RCR 40 Gy in 28 fractions (Grade A); ECOG-ACRIN 42 Gy in 28; eviQ 40-45 Gy; Alberta 42-45 Gy; ARS rates 45 Gy usually appropriate (40-42 Gy usually appropriate only for T2N0); French TNCD 36-45 Gy; ASTRO 36-45 Gy in 20-30 fractions.</li>"
    "<li>Primary dose for advanced tumours: ESMO 50.4 Gy or higher [III, B]; UK 53.2 Gy in 28; SEOM 55-60 Gy (III, B); ARS 54-59.4 Gy; ASCRS sees no benefit above 59 Gy (1B).</li>"
    "<li>Response assessment: ESMO, SEOM and the German S3 guideline give 26 weeks (the German guideline counts from the start of chemoradiation); ASCRS starts surveillance 8-12 weeks after completion.</li>"
    "<li>Cisplatin in place of mitomycin: ASCO (M, S) and ARS (usually appropriate) accept it; French TNCD grade C; ASTRO calls it a conditional alternative (summary only).</li>"
    "<li>First-line metastatic disease: ESMO 2021 carboplatin-paclitaxel [I, B]; SEOM 2025 adds retifanlimab with carboplatin-paclitaxel (I, B); French TNCD 2024 prefers modified DCF for performance status 0-1 (grade B).</li>"
    "<li>Anal margin excision: ASCRS 1 cm (IC); German S3 0.5 cm (A); ESMO and TNCD more than 1 mm.</li></ul>")

ESMO = G("top", "ESMO 2021: anal cancer", [
    ("Work-up:", "biopsy is mandatory [I, A]; high-resolution T2-weighted MRI of the primary and nodes [III, A]; contrast CT of thorax, abdomen and pelvis for all [III, A]; PET-CT may be considered for staging and RT planning [III, C]; HIV testing may be considered in at-risk patients [III, C]; HPV or p16 status may be considered [V, C]; discussion at an MDT with an interest in anal cancer [V, C].", ""),
    ("Chemoradiation:", "RT with concomitant 5-FU and mitomycin is the standard of care [I, A]; capecitabine can be used in place of 5-FU [III, B]; neoadjuvant or adjuvant chemotherapy is generally not recommended [I, D]; consider a colostomy before chemoradiation for pain, incontinence or fistula [III, C].", ""),
    ("RT dose and technique:", "more than 50 Gy for locally advanced disease, optimal dose by stage not known [III, B]; at least 45-50 Gy for T1-2N0 and 50.4 Gy or higher for T3-4 or N1 [III, B]; IMRT, VMAT or 3D conformal RT with normal-tissue constraints [III, B]; contouring guidelines are helpful [V, C].", ""),
    ("Response and follow-up:", "the optimum time to assess response is 26 weeks [II, B]; PET-CT not routinely for response or follow-up [III, C]; in complete remission review every 3-6 months for 2 years, then every 6-12 months to 5 years [II, B]; no extended imaging after 3 years [II, C].", ""),
    ("Salvage:", "consider salvage surgery for residual or recurrent disease [III, B]; abdominoperineal excision is the mainstay [III, C]; flap reconstruction in almost all cases [IV, C]; centralise salvage surgery [IV, B].", ""),
    ("Metastatic disease:", "carboplatin with paclitaxel should be considered a new standard first line [I, B]; cisplatin with 5-FU or capecitabine, or docetaxel-based combinations, are alternatives [III, B]; immunotherapy after first-line progression, ideally in trials [III, B].", ""),
    ("Special groups:", "older patients who can tolerate it should have curative chemoradiation; those who cannot may benefit from RT alone [V, C]. Anal margin T1N0: local excision aiming at more than 1 mm clearance [IV, C]; chemoradiation if the margin is 1 mm or less [III, B].", ""),
], "Rao S, Guren MG, Khan K, Brown G, Renehan AG, Steigen SE, Deutsch E, Martinelli E, Arnold D; ESMO Guidelines Committee. Anal cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2021. "
   + PL("Anal cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Rao", 2021, doi="10.1016/j.annonc.2021.06.015")
   + ". Grades: [level of evidence I-V, grade of recommendation A-E]. Full text read in the author copy hosted by "
   + a("https://www.acpgbi.org.uk/_userfiles/pages/files/anal_cancer_esmo_clinical_practice_guidelines_for_diagnosis_treatment_and.pdf", "ACPGBI (PDF)")
   + "; wording quoted or closely paraphrased. No ESMO update after 2021 was found (" + a("https://esmo.org/guidelines/gastrointestinal-cancers/anal-cancer", "ESMO page") + ").")

ASTRO = G("top", "ASTRO 2025: radiation therapy for anal squamous cell carcinoma (summary only)", [
    ("Decision-making:", "multidisciplinary evaluation and decision-making are recommended for all patients.", ""),
    ("Chemoradiation:", "RT with concurrent 5-FU or capecitabine plus mitomycin for most patients; cisplatin is a conditional alternative to mitomycin; diversion before treatment may be considered for obstruction or symptoms that could stop treatment.", ""),
    ("Local excision:", "may be considered for carefully selected patients with very early-stage disease without higher-risk histological features.", ""),
    ("Technique and dose:", "IMRT with daily image guidance recommended over 3D conformal RT; the guideline gives target volumes (anal canal and rectum, mesorectal, presacral, internal and external iliac, obturator and inguinal nodes), dose ranges (primary 45-59.4 Gy in 25-33 fractions, involved nodes 50.4-54 Gy in 28-30, elective nodes 36-45 Gy in 20-30) and organ limits; treatment breaks should be minimised.", ""),
], "Feng M, Hallemeier CL, Almada C, et al. Radiation therapy for anal squamous cell carcinoma: an ASTRO clinical practice guideline. Pract Radiat Oncol 2025;15(4):367-386. "
   + PL("Radiation therapy for anal squamous cell carcinoma: an ASTRO clinical practice guideline", "Feng", 2025, pmid=40023252, doi="10.1016/j.prro.2025.02.001")
   + ". ASTRO's first anal cancer guideline, based on the 2024 AHRQ review. Only the abstract (" + a("https://scholars.duke.edu/publication/1667614", "Duke Scholars")
   + ") and the " + a("https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/astro-issues-its-first-clinical-guideline-on-radiation-therapy-for-anal-cancer", "ASTRO press release")
   + " could be read, so strengths of recommendation and quality of evidence are not shown.")

ASCO = G("top", "ASCO 2024: systemic therapy for stage I-III anal cancer (summary)", [
    ("Radiosensitising chemotherapy (1.1-1.2):", "mitomycin with 5-FU or capecitabine; avoid mitomycin in immunosuppressed patients. Cisplatin with 5-FU is an additional option, not for renal dysfunction, neuropathy or hearing loss; no evidence supports carboplatin as a substitute.", "(M, S)"),
    ("Doses (1.3):", "mitomycin 10 mg/m2 (max 20 mg) days 1 and 29, or 12 mg/m2 (max 20 mg) day 1 only, with caution about the second dose; 5-FU 1000 mg/m2/day days 1-4 and 29-32; capecitabine 825 mg/m2 twice daily on RT days; cisplatin 60 mg/m2 days 1 and 29.", "(M, C)"),
    ("Single-agent 5-FU (1.4):", "where combination chemotherapy is not suitable, for example poor performance status.", "(L, C)"),
    ("Induction and adjuvant chemotherapy (2.1, 3.1):", "routine induction chemotherapy before chemoradiation, and additional chemotherapy after it, are not recommended.", "(M, S)"),
], "Morris VK, Kennedy EB, Amin MA, et al. Systemic therapy for stage I-III anal squamous cell carcinoma: ASCO guideline. J Clin Oncol 2024 (online 16 December 2024). "
   + PL("Systemic Therapy for Stage I-III Anal Squamous Cell Carcinoma: ASCO Guideline", "Morris", 2024, doi="10.1200/JCO.24.02120")
   + ". Read as the " + a("https://guidelinecentral.com/guideline/4074128", "Guideline Central summary")
   + "; pairs are evidence quality and strength as printed (by ASCO convention H/M/L and S strong / C conditional).")

NCCN = G("top", "NCCN Anal Carcinoma (JNCCN Version 2.2023; summary only)", [
    ("What changed:", "staging aligned with AJCC Version 9 for anus, and systemic therapy for metastatic disease revised on newer evidence. Individual recommendations of this version were not read.", ""),
    ("Earlier version (2.2018, read in full, superseded):", "concurrent chemoradiation is the primary treatment for non-metastatic anal canal cancer, with mitomycin and 5-FU or capecitabine (cisplatin with 5-FU category 2B); at least 45 Gy to the primary; IMRT preferred over 3D conformal RT; response assessed 8-12 weeks after chemoradiation, and persistent but regressing disease may be followed for up to 6 months; treatment should not be changed solely because of HIV status.", "category 2A unless noted"),
], "Benson AB, Venook AP, Al-Hawary MM, et al. Anal Carcinoma, Version 2.2023, NCCN Clinical Practice Guidelines in Oncology. J Natl Compr Canc Netw 2023;21(6):653-677. "
   + PL("Anal Carcinoma, Version 2.2023, NCCN Clinical Practice Guidelines in Oncology", "Benson", 2023, pmid=37308125, doi="10.6004/jnccn.2023.0030")
   + " (" + a("https://scholars.duke.edu/publication/1583622", "abstract summary") + "). Version 2.2018: J Natl Compr Canc Netw 2018;16(7):852-871, "
   + PL("Anal Carcinoma, Version 2.2018, NCCN Clinical Practice Guidelines in Oncology", "Benson", 2018, pmid=30006428, doi="10.6004/jnccn.2018.0060")
   + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10181270", "PMC") + "). The current NCCN version could not be checked: nccn.org requires a sign-in.")

ASCRS = G("top", "ASCRS 2018: anal squamous cell cancers", [
    ("Chemoradiation:", "the primary treatment for all anal canal and most perianal squamous cancers is chemoradiation, superior to RT alone for locoregional control; 5-FU and mitomycin with RT remain first-line.", "1A"),
    ("RT dose and breaks:", "no oncological benefit from doses above 59 Gy; missed treatments should be avoided.", "1B"),
    ("Surveillance and salvage:", "surveillance starts 8-12 weeks after chemoradiation and continues for 5 years with DRE, anoscopy and imaging; abdominoperineal resection is effective salvage.", "1B"),
    ("HIV:", "patients who are not medically deconditioned can be treated with the same regimens as immunocompetent patients.", "Strong recommendation based on medium-quality evidence, IC (as printed)"),
    ("Anal margin:", "well-differentiated node-negative T1 perianal cancers can be treated by wide local excision with 1 cm margins; other anal margin cancers preferably by chemoradiation.", "IC"),
    ("Metastatic disease:", "systemic chemotherapy; metastasectomy, radiation or ablation in selected patients.", "2C"),
    ("Precancer:", "HPV vaccination under age 26 for primary prevention but not as secondary prevention (2A); ablation for HSIL (2B); anal cytology for high-risk groups only (2B).", ""),
], "Stewart DB, Gaertner WB, Glasgow SC, Herzig DO, Feingold D, Steele SR. The American Society of Colon and Rectal Surgeons clinical practice guidelines for anal squamous cell cancers (revised 2018). Dis Colon Rectum 2018;61(7):755-774. "
   + PL("The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Anal Squamous Cell Cancers (Revised 2018)", "Stewart", 2018, doi="10.1097/DCR.0000000000001114")
   + ". GRADE. Full text read at " + a("https://www.ascrsu.com/ascrs/view/ASCRS-Evidence-Based-Guidelines-and-Expert-Consensus/3982001/all/Anal_Squamous_Cell_Cancers__Revised_2018_", "ASCRS University")
   + ". A newer ASCRS guideline on anal dysplasia and squamous cell carcinoma appears in a guideline listing, but it could not be opened, so this may be superseded.")

ARS = G("top", "American Radium Society 2019: appropriate use criteria for treatment", [
    ("Chemotherapy with RT:", "5-FU and mitomycin usually appropriate (9); 5-FU and cisplatin usually appropriate (7.5); capecitabine and mitomycin may be appropriate (6); 5-FU alone or RT alone usually not appropriate.", ""),
    ("Primary dose:", "T2N0 (3 cm): 50-50.4 Gy usually appropriate (8), 54 Gy (7.5), 59.4 Gy may be appropriate (5), 45 Gy usually not appropriate. T3N0 (6 cm): 54 and 59.4 Gy usually appropriate (8). T4N1: 56-59.4 Gy usually appropriate (9). Involved nodes: 3 cm or less 50-54 Gy, over 3 cm 54-59.4 Gy.", ""),
    ("Elective nodes:", "45 Gy usually appropriate (8); 40-42 Gy usually appropriate for T2N0 (7); 30.6 Gy usually not appropriate. Pelvic plus inguinal elective nodes usually appropriate for T2N0 and T3N0 (9); the text notes groin RT might be withheld for tumours under 4 cm.", ""),
    ("Technique:", "IMRT usually appropriate (9, strong); 3D conformal RT may be appropriate (4).", ""),
    ("Response and recurrence:", "assessment from about 8 weeks; do not biopsy stable or regressing disease early because complete response can take up to 26 weeks; for local recurrence after chemoradiation abdominoperineal resection is usually appropriate (9) and re-irradiation usually not appropriate.", ""),
], "Russo S, Anker CJ, Abdel-Wahab M, et al. Executive summary of the American Radium Society appropriate use criteria for treatment of anal cancer. Int J Radiat Oncol Biol Phys 2019;105(3):591-605. "
   + PL("Executive Summary of the American Radium Society Appropriate Use Criteria for Treatment of Anal Cancer", "Russo", 2019, pmid=31288054, doi="10.1016/j.ijrobp.2019.06.2544")
   + ". Panel median ratings (1-9) as printed: usually appropriate, may be appropriate, usually not appropriate. Successor to the ACR treatment criteria. Full text at "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11101015", "PMC") + ".")

ACR = G("top", "ACR 2025: imaging for staging and follow-up (summary)", [
    ("Staging:", "pelvic MRI and FDG-PET/CT, with clinical examination and DRE, are usually appropriate for locoregional staging; CT and FDG-PET/CT for distant staging; abdominal MRI to solve indeterminate liver lesions.", ""),
    ("After treatment:", "imaging remains debated, but MRI and FDG-PET/CT are usually appropriate when surgery is being considered.", ""),
], "Expert Panel on Gastrointestinal Imaging: Horvat N, Liu PS, Fowler KJ, et al. ACR Appropriateness Criteria Staging and Follow-up of Anal Cancer. J Am Coll Radiol 2025;22(5):S396-S404. "
   + PL("ACR Appropriateness Criteria Staging and Follow-up of Anal Cancer", "Horvat", 2025, pmid=40409890, doi="10.1016/j.jacr.2025.02.018")
   + ". Abstract only (" + a("https://pure.psu.edu/en/publications/acr-appropriateness-criteria-staging-and-follow-up-of-anal-cancer/", "Penn State repository") + ").")

SEOM = G("top", "SEOM-GEMCAD-TTD 2025 (Spain)", [
    ("Chemoradiation:", "5-FU with 2 cycles of mitomycin and RT 50.4 Gy (55-59 Gy if locally advanced) is the best option (I, A); capecitabine 825 mg/m2 twice daily as an alternative to 5-FU (III, B).", ""),
    ("RT dose and technique:", "at least 45-50 Gy without a gap for T1-2N0 (III, B); 55-60 Gy for T3-4 or N+ (III, B); IMRT/VMAT to reduce toxicity and avoid interruptions (III, B).", ""),
    ("Response and follow-up:", "evaluate at 3 and 6 months; persistent non-progressing disease at 3 months is followed closely (II, B); routine PET/CT not recommended (III, C); after complete response, review every 3-6 months for 2 years then every 6-12 months to 5 years (III, C).", ""),
    ("Metastatic disease:", "carboplatin-paclitaxel is the optimal approved regimen (I, B); retifanlimab with carboplatin-paclitaxel positioned as the near-future treatment of choice (I, B); modified DCF or platinum-5-FU are alternatives (III, B).", ""),
    ("Older patients:", "geriatric assessment, and radical chemoradiation if fit (II, B); reduced-dose treatment or RT alone if frail (IV, C).", ""),
], "Guillot Morales M, Fernandez Montes A, Fernandez-Plana J, et al. SEOM-GEMCAD-TTD clinical guidelines for anal cancer (2025). Clin Transl Oncol 2026;28(4):1138-1150. "
   + PL("SEOM-GEMCAD-TTD clinical guidelines for anal cancer (2025)", "Guillot Morales", 2026, pmid=41653360, doi="10.1007/s12094-025-04163-x")
   + ". Grades (level, grade) as printed. Full text at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13009044/", "PMC") + "; paraphrased.")

TNCD = G("top", "French TNCD 2024: cancer du canal anal (translated)", [
    ("Chemoradiation:", "5-FU 1000 mg/m2/day days 1-4 with mitomycin 10 mg/m2 in weeks 1 and 5 is first line for T2N0 and above (grade A); capecitabine (grade C); cisplatin-5-FU (grade C); induction chemotherapy only in trials (grade A); no maintenance chemotherapy.", ""),
    ("RT:", "IMRT with image guidance; pelvis 36-45 Gy, boost 15-25 Gy by external beam or interstitial brachytherapy, no benefit above 60 Gy; keep any gap short; a single-course integrated boost is an option (expert agreement). Small T2N0 under 3 cm: RT alone is an option (expert agreement).", ""),
    ("Response and follow-up:", "assess at least 6-8 weeks after treatment, judging at 26 weeks; avoid biopsy before 6 months without progression; then every 4 months for 2 years and every 6 months for 3 years, with yearly CT and/or MRI for 5 years (expert agreement).", ""),
    ("Metastatic disease:", "modified DCF for performance status 0-1 (grade B); carboplatin-paclitaxel or 5-FU-cisplatin for performance status 2 (grade B).", ""),
    ("HIV:", "same regimens and doses, ideally with viral load under 10,000/mL and CD4 over 200/mm3.", ""),
], "Moureau-Zabotto L, Vendrely V, Abramowitz L, et al. Thesaurus National de Cancerologie Digestive, chapitre 6: cancer du canal anal. Version 13 February 2024. Read in full at "
   + a("https://onconormandie.fr/wp-content/uploads/2024/01/tncd_chap-06_cancer-canal-anal_2024-02-13.pdf", "OncoNormandie (PDF)") + "; translated and paraphrased; grades A, B, C or expert agreement as printed.")

S3 = G("top", "German S3 guideline 2020: anal carcinoma (translated)", [
    ("Early disease:", "anal margin stage I under 2 cm: local excision with 0.5 cm margin (A); anal canal stage I under 2 cm: primary chemoradiation (B), R0 excision alone as an alternative (0); RT alone may be considered for elderly or multimorbid patients (0).", ""),
    ("Chemoradiation (stages II-III):", "concurrent chemoradiation (A) with mitomycin and 5-FU (A); cisplatin with 5-FU (0); capecitabine in place of 5-FU (0); no induction (A) and no maintenance chemotherapy (A).", ""),
    ("RT:", "total dose with chemoradiation should not exceed 59.4 Gy (A); IMRT (A); continuous RT without a planned break (A); stage-dependent boost (A).", ""),
    ("Response:", "clinical examination 11, 18 and 26 weeks after the start of chemoradiation (A); biopsy or imaging for residual tumour no earlier than 26 weeks (A).", ""),
    ("Screening:", "yearly anal cancer screening for people with HIV (expert consensus).", ""),
], "Leitlinienprogramm Onkologie (DKG, DKH, AWMF). S3-Leitlinie Analkarzinom, AWMF 081/004OL, short version 1.1, November 2020 ("
   + a("https://register.awmf.org/assets/guideline_bkp/081-004OLk_Analkarzinom_Diagnostik-Therapie-Nachsorge-Analkanalkarzinom-Analrandkarzinom_2020-11.pdf", "PDF")
   + "). Grades: A strong (soll), B weak (sollte), 0 open (kann), as printed. Read in full (short version); translated and paraphrased. Its planned review date (October 2025) has passed and no update was found.")

ALBERTA = G("top", "Alberta 2025 (Canada) and eviQ 2024 (Australia): dose schedules", [
    ("Alberta GI-001 v6, chemoradiation:", "stage II-IIIA: mitomycin (10 mg/m2 in weeks 1 and 5, or 12 mg/m2 once; max 20 mg) with 5-FU and RT 45-54 Gy [I,A]; capecitabine if a central line is not feasible [III,B]; metastatic first line carboplatin-paclitaxel [I,B].", ""),
    ("Alberta RT doses:", "primary T2N0 50.4-54 Gy, T2N1 54 Gy, T3-4 54-59.4 Gy; elective nodes 42-45 Gy (T2N0) or 45 Gy (T3-4 or N+); involved nodes 50.4 Gy (3 cm or less) or 54 Gy.", ""),
    ("eviQ protocol 1860:", "IMRT simultaneous integrated boost: non-bulky disease 50.4 Gy in 28 fractions with 40-42 Gy to elective nodes; bulky disease 54 Gy in 30 with 40-45 Gy; overall treatment time 42 days or less, compensating for missed days; daily CBCT; in T1N0 the inguinal nodes and nodes above the caudal sacroiliac joint may be left out.", "no grades"),
], "Alberta Health Services. Anal canal cancer, clinical practice guideline GI-001, version 6, May 2025 ("
   + a("https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-gi001-anal-canal.pdf", "PDF") + "); Cancer Institute NSW. eviQ protocol 1860, anal definitive EBRT chemoradiation, version 8, reviewed June 2024 ("
   + a("https://www.eviq.org.au/radiation-oncology/colorectal/1860-anal-definitive-ebrt-chemoradiation", "eviQ") + "). Both read in full; paraphrased.")

IANS = G("top", "IANS 2024: anal cancer screening (after ANCHOR)", [
    ("Who:", "men who have sex with men and transgender women with HIV from age 35; other people with HIV, and men who have sex with men and transgender women without HIV, from age 45; vulvar HSIL or cancer within a year of diagnosis; solid organ transplant recipients from 10 years after transplant. Shared decision-making from 45 for other groups, such as cervical or vaginal HSIL or cancer.", ""),
    ("Tests:", "anal cytology, high-risk HPV testing or both (BII); a digital anal rectal examination at every screening visit (BII); referral thresholds for high-resolution anoscopy depend on local capacity.", ""),
], "Stier EA, Clarke MA, Deshmukh AA, et al. International Anal Neoplasia Society's consensus guidelines for anal cancer screening. Int J Cancer 2024;154(10):1694-1702. "
   + PL("International Anal Neoplasia Society's consensus guidelines for anal cancer screening", "Stier", 2024, pmid=38297406, doi="10.1002/ijc.34850")
   + ". Grades (strength A-E, evidence I-III) as printed. Full text read; paraphrased. ANCHOR is on the " + wiki("Anal_canal/Overview", "Overview page") + ".")

OTHER = HTML("top",
    "<h4>Older or partial guidance read</h4><ul>"
    "<li>ACPGBI position statement on anal cancer (Colorectal Dis 2011;13 suppl 1:1-52): the only ACPGBI statement found; read in part and outdated for RT practice (" + a("https://www.acpgbi.org.uk/_userfiles/import/Anal_Cancer_Position_Statement.pdf", "PDF") + ").</li>"
    "<li>No current Japanese or NICE anal cancer guideline was found; NICE lists a technology appraisal of retifanlimab.</li></ul>")

STAGING = HTML("after:Current_staging",
    "<h4>AJCC Version 9 (2023) and UICC TNM 9th edition (2025)</h4>"
    "<ul><li><b>AJCC Version 9, anus</b> (effective for cases from 1 January 2023): stage IIB is now T1-2 N1 M0 (8th edition: T3 N0); stage IIIA is now T3 N0-1 M0 (8th: T1-2 N1); "
    "stage 0 and Tis were removed (Tis = HSIL, which is not cancer; ANCHOR was cited); obturator nodes were added to N1a; perianal and perineal definitions were added; p16 is collected as a registry item. "
    "The reason: with 8th-edition data, T1-2N1 disease had better survival than T3N0, so T category matters more than N.</li>"
    "<li><b>Version 9 stage groups:</b> I T1N0; IIA T2N0; IIB T1-2 N1; IIIA T3 N0-1; IIIB T4 N0; IIIC T4 N1; IV M1.</li>"
    "<li><b>UICC TNM 9th edition</b> (announced July 2025; implementation recommended from 1 January 2026): the same stage II and III groups, but it keeps Tis and stage 0, and the obturator nodes are not listed in N1a.</li></ul>"
    "<p>Sources: Janczewski LM, et al. Survival outcomes used to generate version 9 American Joint Committee on Cancer staging system for anal cancer. CA Cancer J Clin 2023 "
    + PL("Survival outcomes used to generate version 9 American Joint Committee on Cancer staging system for anal cancer", "Janczewski", 2023, pmid=37114458, doi="10.3322/caac.21780")
    + " (abstract); " + a("https://www.facs.org/media/gm0biit3/ajcc-anus-version-9_15min-2023webinar_kag_dmg.pdf", "AJCC Version 9 webinar slides (2023)")
    + "; " + a("https://www.cancer.org/cancer/types/anal-cancer/detection-diagnosis-staging/staging.html", "American Cancer Society staging page")
    + "; " + a("https://www.rcpath.org/resourceLibrary/anal-tnm9.html", "RCPath TNM9 tables")
    + "; " + a("https://www.uicc.org/news-and-updates/25-7-announcements/9th-edition-uicc-tnm-classification-malignant-tumours-now-available", "UICC announcement")
    + ". The AJCC manual chapter and the TNM9 book were not read.</p>")

BOXES = [
    (GL, None, None, None, [INTRO, ESMO, ASTRO, ASCO, NCCN, ASCRS, ARS, ACR, SEOM, TNCD, S3, ALBERTA, IANS, OTHER]),
    (ST, None, None, None, [STAGING]),
]

NAMES = {
    GL: ["ESMO 2021", "ASTRO 2025 (summary)", "ASCO 2024 (summary)", "NCCN 2.2023 (summary)", "ASCRS 2018", "ARS 2019 AUC",
         "ACR 2025 imaging (summary)", "SEOM-GEMCAD-TTD 2025", "French TNCD 2024", "German S3 2020", "Alberta 2025 and eviQ 2024", "IANS 2024 screening"],
    ST: ["AJCC Version 9 and UICC TNM9 changes"],
}

UNREADABLE = [
    "ASTRO 2025 guideline: full text blocked on every route; strengths of recommendation and quality of evidence not shown.",
    "NCCN: current version not verified (nccn.org needs a sign-in); Version 2.2023 abstract only.",
    "ASCO 2024 systemic therapy guideline: Guideline Central summary only.",
    "Newer ASCRS guideline on anal dysplasia and squamous cell carcinoma: listing only, page refused.",
    "ACR 2025 imaging criteria: abstract only. AJCC Version 9 manual chapter and UICC TNM9 book not read.",
    "AGITG 2012 and SFRO 2022 contouring atlases not re-read.",
]
