"""Cervix chapter, topic E: guidelines, staging, screening and advanced disease (session 25 December 2026).

Notes: /mnt/project-files/neoro-notes/cervix/cervix_e_guidelines.md. Guideline texts were read in full on PMC where the source line says so.
"""
from neoro_lib import E, G, HTML, a, wiki
from cervix_common import PL, GR, refs, sp

# ---------------------------------------------------------------- supporting papers (PMIDs read this session)
P = {
 "GOG92a": GR("Sedlis 1999, Gynecol Oncol (GOG 92)", "A randomized trial of pelvic radiation therapy versus no further therapy in selected patients with stage IB carcinoma of the cervix after radical hysterectomy and pelvic lymphadenectomy", "Sedlis", 1999, pmid=10329031),
 "GOG92": GR("Rotman 2006, IJROBP (GOG 92 follow-up)", "A phase III randomized trial of postoperative pelvic irradiation in stage IB cervical carcinoma with poor prognostic features", "Rotman", 2006, pmid=16427212),
 "ROG": GR("Rogers 2012, Cochrane", "Radiotherapy and chemoradiation after surgery for early cervical cancer", "Rogers", 2012, pmid=22592722),
 "FAL": GR("Falcetta 2016, Cochrane", "Adjuvant platinum-based chemotherapy for early stage cervical cancer", "Falcetta", 2016, pmid=27873308),
 "GOG109": GR("Peters 2000, JCO (GOG 109)", "Concurrent chemotherapy and pelvic radiation therapy compared with pelvic radiation therapy alone as adjuvant therapy after radical surgery in high-risk early-stage cancer of the cervix", "Peters", 2000, pmid=10764420),
 "9001": GR("Eifel 2004, JCO (RTOG 90-01)", "Pelvic irradiation with concurrent chemotherapy versus pelvic and para-aortic irradiation for high-risk cervical cancer", "Eifel", 2004, pmid=14990643),
 "GOG85": GR("Whitney 1999, JCO (GOG 85)", "Randomized comparison of fluorouracil plus cisplatin versus hydroxyurea as an adjunct to radiation therapy in stage IIB-IVA carcinoma of the cervix", "Whitney", 1999, pmid=10334517),
 "GOG120": GR("Rose 2007, JCO (GOG 120)", "Long-term follow-up of a randomized trial comparing concurrent single agent cisplatin, cisplatin-based combination chemotherapy, or hydroxyurea during pelvic irradiation", "Rose", 2007, pmid=17502627),
 "GOG71": GR("Keys 2003, Gynecol Oncol (GOG 71)", "Radiation therapy with and without extrafascial hysterectomy for bulky stage IB cervical carcinoma", "Keys", 2003, pmid=12798694),
 "GOG123": GR("Keys 1999, NEJM (GOG 123)", "Cisplatin, radiation, and adjuvant hysterectomy compared with radiation and adjuvant hysterectomy for bulky stage IB cervical carcinoma", "Keys", 1999, pmid=10202166),
 "SHRI": GR("Shrivastava 2018, JAMA Oncol", "Cisplatin chemoradiotherapy vs radiotherapy in FIGO stage IIIB squamous cell carcinoma of the uterine cervix", "Shrivastava", 2018, pmid=29423520),
 "ZUL": GR("Zuliani 2014, JCO", "Concomitant cisplatin plus radiotherapy and high-dose-rate brachytherapy versus radiotherapy alone for stage IIIB epidermoid cervical cancer", "Zuliani", 2014, pmid=24449243),
 "CETINA": GR("Cetina 2013, Ann Oncol", "Brachytherapy versus radical hysterectomy after external beam chemoradiation with gemcitabine plus cisplatin", "Cetina", 2013, pmid=23609186),
 "SHIM": GR("Shim 2018, J Gynecol Oncol (meta-analysis)", "Impact of adjuvant hysterectomy on prognosis in patients with locally advanced cervical cancer treated with concurrent chemoradiotherapy: a meta-analysis", "Shim", 2018, pmid=29400018),
 "SHI": GR("Shi 2018, BMC Cancer (meta-analysis)", "The effect of surgery on the survival status of patients with locally advanced cervical cancer after radiotherapy/chemoradiotherapy: a meta-analysis", "Shi", 2018, pmid=29558900),
 "TIME-C": GR("Klopp 2018, JCO (NRG/RTOG 1203)", "Patient-reported toxicity during pelvic intensity-modulated radiation therapy: NRG Oncology-RTOG 1203", "Klopp", 2018, pmid=29989857),
 "GANDHI": GR("Gandhi 2013, IJROBP", "Early clinical outcomes and toxicity of intensity modulated versus conventional pelvic radiation therapy for locally advanced cervix carcinoma: a prospective randomized study", "Gandhi", 2013, pmid=24074927),
 "MELL": GR("Mell 2017, IJROBP (INTERTECC-2)", "Bone marrow-sparing intensity modulated radiation therapy with concurrent cisplatin for stage IB-IVA cervical cancer", "Mell", 2017, pmid=28126303),
 "NAIK": GR("Naik 2016, Cancer Radiother", "Comparison of dosimetric parameters and acute toxicity of intensity-modulated and three-dimensional radiotherapy in patients with cervix carcinoma: a randomized prospective study", "Naik", 2016, pmid=27368915),
 "LINY": GR("Lin 2018, Radiat Oncol (meta-analysis)", "Intensity-modulated radiation therapy for definitive treatment of cervical cancer: a meta-analysis", "Lin", 2018, pmid=30217165),
 "SHIH": GR("Shih 2016, Gynecol Oncol", "Postoperative intensity-modulated radiation therapy and bowel obstruction in gynecologic malignancy", "Shih", 2016, pmid=27486131),
 "HAN": GR("Han 2013, IJROBP", "Trends in the utilization of brachytherapy in cervical cancer in the United States", "Han", 2013, pmid=23849695),
 "GILL": GR("Gill 2014, IJROBP (NCDB)", "National Cancer Data Base analysis of radiation therapy consolidation modality for cervical cancer", "Gill", 2014, pmid=25216857),
 "KARL": GR("Karlsson 2017, Brachytherapy", "Differences in outcome for cervical cancer patients treated with or without brachytherapy", "Karlsson", 2017, pmid=27836496),
 "LIR": GR("Li 2018, IJROBP", "Survival benefit of adjuvant brachytherapy after hysterectomy with positive surgical margins in cervical cancer", "Li", 2018, pmid=29890264),
 "POT11": GR("Potter 2011, Radiother Oncol", "Clinical outcome of protocol based image (MRI) guided adaptive brachytherapy combined with 3D conformal radiotherapy with or without chemotherapy in patients with locally advanced cervical cancer", "Potter", 2011, pmid=21821305),
 "POT07": GR("Potter 2007, Radiother Oncol", "Clinical impact of MRI assisted dose volume adaptation and dose escalation in brachytherapy of locally advanced cervix cancer", "Potter", 2007, pmid=17531904),
 "MAZ": GR("Mazeron 2016, Radiother Oncol (EMBRACE)", "Dose-volume effect relationships for late rectal morbidity in patients treated with chemoradiation and MRI-guided adaptive brachytherapy", "Mazeron", 2016, pmid=27396811),
 "UT11": GR("Marnitz 2016, IJROBP (Uterus-11)", "Surgical versus clinical staging prior to primary chemoradiation in patients with cervical cancer FIGO stages IIB-IVA", "Marnitz", 2016, pmid=26853333),
 "9210": GR("Grigsby 2001, IJROBP (RTOG 92-10)", "Long-term follow-up of RTOG 92-10: cervical cancer with positive para-aortic lymph nodes", "Grigsby", 2001, pmid=11704321),
 "LACC": GR("Ramirez 2018, NEJM (LACC)", "Minimally invasive versus abdominal radical hysterectomy for cervical cancer", "Ramirez", 2018, pmid=30380365),
 "SUCCOR": GR("Chiva 2020, IJGC (SUCCOR)", "SUCCOR study: an international European cohort observational study comparing minimally invasive surgery versus open abdominal radical hysterectomy in patients with stage IB1 cervical cancer", "Chiva", 2020, pmid=32788262),
 "SHAPE": GR("Plante 2024, NEJM (SHAPE)", "Simple versus radical hysterectomy in women with low-risk cervical cancer", "Plante", 2024, pmid=38416430),
 "CCCMAC": GR("CCCMAC 2008, JCO (IPD meta-analysis)", "Reducing uncertainties about the effects of chemoradiotherapy for cervical cancer: a systematic review and meta-analysis of individual patient data from 18 randomized trials", "Chemoradiotherapy for Cervical Cancer Meta-Analysis Collaboration", 2008, pmid=19001332),
 "OUTBACK": GR("Mileshkin 2023, Lancet Oncol (OUTBACK)", "Adjuvant chemotherapy following chemoradiotherapy as primary treatment for locally advanced cervical cancer versus chemoradiotherapy alone (OUTBACK)", "Mileshkin", 2023, pmid=37080223),
 "A18": GR("Lorusso 2024, Lancet (KEYNOTE-A18)", "Pembrolizumab or placebo with chemoradiotherapy followed by pembrolizumab or placebo for newly diagnosed, high-risk, locally advanced cervical cancer (ENGOT-cx11/GOG-3047/KEYNOTE-A18)", "Lorusso", 2024, pmid=38521086),
 "EORTC": GR("Kenter 2023, JCO (EORTC 55994)", "Randomized phase III study comparing neoadjuvant chemotherapy followed by surgery versus chemoradiation in stage IB2-IIB cervical cancer: EORTC-55994", "Kenter", 2023, pmid=37656948),
 "GUPTA": GR("Gupta 2018, JCO", "Neoadjuvant chemotherapy followed by radical surgery versus concomitant chemotherapy and radiotherapy in patients with stage IB2, IIA, or IIB squamous cervical cancer", "Gupta", 2018, pmid=29432076),
 "GOG204": GR("Monk 2009, JCO (GOG 204)", "Phase III trial of four cisplatin-containing doublet combinations in stage IVB, recurrent, or persistent cervical carcinoma", "Monk", 2009, pmid=19720909),
 "GOG240": GR("Tewari 2017, Lancet (GOG 240)", "Bevacizumab for advanced cervical cancer: final overall survival and adverse event analysis of a randomised, controlled, open-label, phase 3 trial", "Tewari", 2017, pmid=28756902),
 "JCOG0505": GR("Kitagawa 2015, JCO (JCOG0505)", "Paclitaxel plus carboplatin versus paclitaxel plus cisplatin in metastatic or recurrent cervical cancer", "Kitagawa", 2015, pmid=25732161),
 "KN826a": GR("Colombo 2021, NEJM (KEYNOTE-826)", "Pembrolizumab for persistent, recurrent, or metastatic cervical cancer", "Colombo", 2021, pmid=34534429),
 "KN826": GR("Monk 2023, JCO (KEYNOTE-826 final)", "First-line pembrolizumab + chemotherapy versus placebo + chemotherapy for persistent, recurrent, or metastatic cervical cancer: final overall survival results of KEYNOTE-826", "Monk", 2023, pmid=37910822),
 "EMP": GR("Tewari 2022, NEJM (EMPOWER-Cervical 1)", "Survival with cemiplimab in recurrent cervical cancer", "Tewari", 2022, pmid=35139273),
}
def R(*k):
    return refs(*[P[x] for x in k])

# ---------------------------------------------------------------- guideline boxes
ESGO_SRC = ("From: Cibula D, Raspollini MR, Planchamp F, et al. ESGO/ESTRO/ESP Guidelines for the management of patients with cervical cancer - Update 2023. "
   "Int J Gynecol Cancer 2023;33(5):649-666" + sp(PL("ESGO/ESTRO/ESP Guidelines for the management of patients with cervical cancer - Update 2023", "Cibula", 2023, pmid=37127326, doi="10.1136/ijgc-2023-004429"))
   + "; the same text is in Radiother Oncol 2023;184:109682 and Virchows Arch 2023;482:935-966. Full text read: "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10247855/", "PMC10247855")
   + ". Brackets give [level of evidence, grade] as printed. The guideline does not attach references to single recommendations in the text read, so the supporting papers were chosen by NeoRO.")
REC = wiki("Reirradiation/Pelvis", "Reirradiation: pelvis")
PAL = wiki("Palliation/Pelvic", "Palliation: pelvic")

r_combine = ("Avoid combining treatments:", "aim to avoid radical surgery plus postoperative RT because of its morbidity; if risk factors that would require adjuvant treatment are known at diagnosis, consider definitive chemoradiation with brachytherapy without prior radical surgery." + R("GOG109", "GOG92"), "[IV, A]")
r_alt = ("Definitive RT as the alternative (T1b1, T1b2, T2a1, nodes negative on imaging):", "definitive chemoradiation with image-guided brachytherapy is an alternative to surgery [IV, B]. Neoadjuvant chemotherapy, or chemoradiation, followed by surgery is not recommended [IV, D].", "")
r_adjI = ("Adjuvant RT, intermediate risk:", "consider RT for a combination of tumour size, lymphovascular invasion and depth of stromal invasion [IV, A]; after an adequate radical hysterectomy, observation is an alternative, especially in experienced teams [IV, B]." + R("GOG92a", "GOG92", "ROG"), "")
r_adjH = ("Adjuvant chemoradiation, high risk:", "pelvic node metastasis (macro- or micrometastasis), positive margins (vagina, parametrium, paracervix) or parametrial involvement [IV, A]. A brachytherapy boost may be considered for positive vaginal or parametrial disease [IV, B]. Isolated tumour cells only: adjuvant treatment may be considered, prognostic impact uncertain [IV, C]." + R("GOG109", "LIR"), "")
r_surg = ("Surgery:", "nodal assessment first, with sentinel node biopsy before pelvic lymphadenectomy and frozen section [III, A]. If a node is positive during surgery, stop further lymphadenectomy and radical hysterectomy and refer for definitive chemoradiation [III, A]; para-aortic dissection may be considered for staging [IV, C]. Open surgery is the standard for any procedure with radical parametrectomy [I, A]; a minimally invasive approach only for tumours under 2 cm with free margins after conisation, in high-volume centres [IV, C]." + R("LACC", "SUCCOR"), "")
r_crt = ("Chemoradiation:", "definitive RT should include concomitant chemotherapy whenever possible [I, A]; weekly cisplatin is standard, with weekly carboplatin or hyperthermia as alternatives if cisplatin is unsuitable [III, B]." + R("CCCMAC", "GOG85", "GOG120", "9001", "SHRI"), "")
r_bt = ("Brachytherapy:", "image-guided brachytherapy is an essential component and should not be replaced by an external boost; refer if it is not available. MRI-guided adaptive technique preferred, with interstitial needles where needed. No external boost to the primary tumour or parametria." + R("POT11", "GILL", "KARL"), "[III, B]")
r_dose = ("External beam RT:", "45 Gy in 25 fractions or 46 Gy in 23 fractions by IMRT or VMAT; involved nodes get a boost, preferably simultaneous integrated, to about 60 Gy EQD2 (external beam plus the brachytherapy contribution)." + R("GANDHI", "MELL", "LINY"), "[III, B]")
r_time = ("Overall treatment time:", "chemoradiation plus brachytherapy should not exceed 7 weeks.", "[III, B]")
r_pa = ("Para-aortic nodes:", "with positive pelvic and negative para-aortic nodes on imaging, para-aortic dissection up to at least the inferior mesenteric artery may be used to decide on elective para-aortic RT [IV, C]. Without dissection, the number of positive nodes at level 1 can guide the decision (the text gives more than 2 as an example), and any positive node at level 2 or above calls for elective para-aortic RT [IV, B]. Include the groins if the lower third of the vagina is involved [IV, B]. Removing large nodes before chemoradiation is not routinely recommended [IV, D]." + R("UT11", "9001", "9210"), "")
r_noadd = ("Not recommended with definitive chemoradiation:", "neoadjuvant chemotherapy outside trials [II, D]; adjuvant chemotherapy outside trials [IV, D]; completion hysterectomy [II, E]. The guideline predates the INTERLACE and KEYNOTE-A18 publications (see " + wiki("Cervix/Locally_Advanced", "Locally advanced") + ")." + R("OUTBACK", "GOG71", "CETINA"), "")
r_t1b3 = ("T1b3 and T2a2, node-negative:", "surgery or chemoradiation with brachytherapy, chosen by the multidisciplinary team [IV, B]; avoid combining surgery and postoperative external RT [IV, B]; neoadjuvant chemotherapy followed by surgery should not be used outside trials [I, E]." + R("EORTC", "GUPTA"), "")
r_btdose = ("Brachytherapy dose (principles, ungraded):", "HDR usually 3-4 fractions at least 6-8 hours apart, or PDR. With 45 Gy external beam, total EQD2: HR-CTV D90 85-95 Gy, IR-CTV D98 at least 60 Gy, residual GTV D98 at least 90 Gy." + R("POT07", "POT11", "MAZ"), "")
r_target = ("Target volumes (principles, ungraded):", "supine, controlled bladder filling, 3D-image based contouring. Elective nodes: obturator, internal, external and common iliac and presacral; add the para-aortic region up to the renal vessels when nodal risk is high. Adjuvant RT follows the same contouring and dose principles as definitive RT. Weekly cisplatin 40 mg/m2.", "")
r_resp = ("Response and persistent disease:", "image no earlier than 3 months after treatment, with the same modality as at baseline; if complete remission is uncertain, repeat after another 2-3 months [IV, B]; no routine biopsy [IV, D]. Persistent tumour at 3-6 months without regional or distant spread: refer to a specialised centre for salvage surgery [IV, B].", "")
r_t1a = ("Microinvasive disease (T1a):", "conisation can be definitive. T1a1: radical surgery is overtreatment [IV, D]; no nodal staging without LVSI, consider sentinel node biopsy with LVSI [IV, B]. T1a2: conisation with clear margins or simple hysterectomy is adequate [IV, B], parametrial resection is not indicated [IV, D]; sentinel node biopsy can be considered without LVSI and should be done with LVSI [IV, B].", "")

ESGO = G("top", "ESGO/ESTRO/ESP 2023: cervical cancer (Europe)", [
    r_crt, r_dose, r_bt, r_btdose, r_time, r_pa, r_noadd, r_t1b3, r_combine, r_alt, r_surg, r_adjI, r_adjH, r_t1a,
    ("Staging:", "record both TNM and FIGO stage [IV, A]. Pelvic MRI is mandatory except for T1a with free margins after conisation; expert ultrasound is an option [II, A]. PET-CT (or CT of chest and abdomen) for T1b3 and higher except T2a1, or for suspicious nodes [III, B]; PET-CT before curative chemoradiation [III, B]. Cystoscopy and proctoscopy not routine [IV, D].", ""),
    ("Occult cancer after simple hysterectomy:", "no further treatment for T1a1, or T1a2 without LVSI, with clear margins [III, B]. T1b1 with clear margins and no residual disease: surgical nodal staging [III, B]. For T1b2 and above with free margins and no residual tumour, (chemo)radiation is recommended to avoid further radical surgery [IV, B]; residual tumour, suspicious nodes or involved margins: chemoradiation with or without brachytherapy [III, B].", ""),
    ("Fertility-sparing treatment:", "for tumours under 2 cm, squamous or usual-type HPV-associated adenocarcinoma [III, B]; conisation or simple trachelectomy for T1a1, T1a2 and T1b1 without LVSI [IV, B]; radical trachelectomy for T1b1 with LVSI [III, B]; not for neuroendocrine, HPV-independent adenocarcinoma or carcinosarcoma [V, D].", ""),
    ("Recurrence after surgery, no prior RT:", "chemoradiation with image-guided adaptive brachytherapy for central recurrence [IV, A], and chemoradiation for pelvic sidewall recurrence [IV, A]; an external boost in place of brachytherapy is not recommended [IV, D]. After prior RT: exenteration for central recurrence without sidewall, extrapelvic nodal or peritoneal disease [IV, B]. Re-irradiation: see " + REC + ".", ""),
    ("Oligometastatic and distant disease:", "radical RT, ablation and pelvic RT recommendations are on the " + PAL + " page. First line: carboplatin or cisplatin with paclitaxel [I, A]; add bevacizumab after discussing GI and GU toxicity [I, A]; add pembrolizumab if PD-L1 CPS is 1 or more [I, A]. After platinum: cemiplimab regardless of PD-L1 if no prior immunotherapy [I, A]." + R("GOG204", "JCOG0505", "GOG240", "KN826a", "KN826", "EMP"), ""),
    r_resp,
    ("Follow-up:", "risk-adapted; the ESGO recurrence risk calculator may be used [IV, B]. Imaging when symptomatic [IV, A]; vaginal vault cytology not recommended [IV, D]. After chemoradiation and brachytherapy: sexual rehabilitation including dilators, and topical oestrogens [IV, B]; hormone replacement for premature menopause [IV, B].", ""),
    ("Pregnancy:", "treat only in centres linked to top-level perinatal care [V, A]. MRI or expert ultrasound without gadolinium [III, A]; avoid PET-CT [IV, B]. Options by stage, week and wishes [IV, B]: conisation or simple trachelectomy with nodal staging; platinum-based chemotherapy after 14 weeks and up to 37 weeks; delaying treatment to fetal maturity; or definitive treatment as in non-pregnant patients (fetal evacuation before chemoradiation where possible). Caesarean delivery [IV, B]. Bevacizumab and checkpoint inhibitors are contraindicated.", ""),
], ESGO_SRC)

ASTRO_SRC = ("From: Chino J, Annunziata CM, Beriwal S, et al. Radiation therapy for cervical cancer: executive summary of an ASTRO clinical practice guideline. Pract Radiat Oncol 2020;10(4):220-234"
   + sp(PL("Radiation Therapy for Cervical Cancer: Executive Summary of an ASTRO Clinical Practice Guideline", "Chino", 2020, pmid=32473857, doi="10.1016/j.prro.2020.04.002"))
   + ". Full text read: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8802172/", "PMC8802172") + ". Supporting papers are those the guideline cites for each statement. No later ASTRO update was found.")
k1a = ("KQ1, high risk after radical hysterectomy:", "positive margins, positive nodes or parametrial extension: external beam RT with concurrent platinum-based chemotherapy; 45-50.4 Gy in 1.8 Gy fractions with weekly cisplatin 40 mg/m2." + R("GOG109", "FAL"), "Strong; high quality")
k1b = ("KQ1, intermediate risk:", "external beam RT to reduce locoregional recurrence (LVSI with deep or middle-third invasion or sufficient size, or no LVSI with deep or middle-third invasion and tumour of 4 cm or more); 45-50.4 Gy in 1.8 Gy fractions or 40-44 Gy in 2 Gy fractions." + R("GOG92a", "GOG92", "ROG"), "Strong; high quality")
k2a = ("KQ2, FIGO 2018 IB3-IVA:", "RT with concurrent platinum-based chemotherapy, cisplatin 40 mg/m2 weekly for 5-6 cycles; pelvic or extended-field RT 45-50.4 Gy in 1.8 Gy fractions, then brachytherapy, total time within about 7-8 weeks." + R("9001", "GOG85", "GOG120", "GOG123", "SHRI", "ZUL"), "Strong; high quality")
k2b = ("KQ2, hysterectomy:", "planned adjuvant hysterectomy after RT or chemoradiation is not recommended for IB3-IVA." + R("GOG71", "SHI", "SHIM", "CETINA"), "Strong; high quality")
k2c = ("KQ2, medically inoperable IA1-IB2:", "RT with or without chemotherapy.", "Conditional; expert opinion")
k3a = ("KQ3, postoperative IMRT:", "recommended to reduce acute and chronic toxicity." + R("TIME-C", "SHIH"), "Strong; moderate quality (acute), low quality (chronic)")
k3b = ("KQ3, definitive IMRT:", "conditionally recommended to reduce acute and chronic toxicity." + R("GANDHI", "MELL", "NAIK", "LINY"), "Conditional; moderate quality")
k4a = ("KQ4, brachytherapy for intact cervix:", "recommended for all patients having definitive RT." + R("HAN", "GILL", "KARL"), "Strong; moderate quality")
k4b = ("KQ4, postoperative, positive margin:", "a brachytherapy boost is conditionally recommended." + R("LIR"), "Conditional; low quality")
k5a = ("KQ5, planning:", "imaging during applicator insertion where available (strong, low quality); MRI- or CT-based volume planning and prescription (strong, moderate quality); 2D point-based planning if volume-based planning is not possible (strong, moderate quality)." + R("POT11"), "")
k5b = ("KQ5, dose:", "total EQD2 (alpha/beta 10) of at least 80 Gy (strong, moderate quality); HR-CTV D90 at least 80 Gy (conditional, moderate quality), with 85 Gy or more reasonable for poor response or tumours over 4 cm." + R("POT11", "POT07"), "")
k5c = ("KQ5, organs at risk (EQD2, alpha/beta 3):", "D2cc ideal / maximum: rectum under 65 / 75 Gy, bladder under 80 / 90 Gy, sigmoid under 70 / 75 Gy, bowel under 70 / 75 Gy; rectovaginal point under 65 / 75 Gy." + R("MAZ"), "Strong; moderate quality")
ASTRO = G("top", "ASTRO 2020: radiation therapy for cervical cancer (USA)", [k1a, k1b, k2a, k2b, k2c, k3a, k3b, k4a, k4b, k5a, k5b, k5c], ASTRO_SRC)

SEOM = G("top", "SEOM-GEICO 2023: cervical cancer (Spain)", [
    ("Locally advanced:", "external RT with weekly cisplatin followed by brachytherapy is the standard [I, A]; adjuvant chemotherapy not recommended [I, D]; adding pembrolizumab to chemoradiation 'will likely become standard' [I, A]; induction carboplatin-paclitaxel may be an option for selected patients [I, B]; neoadjuvant chemotherapy before radical surgery is not standard [I, D]." + R("CCCMAC", "OUTBACK", "A18", "EORTC", "GUPTA"), ""),
    ("Adjuvant:", "high risk: pelvic RT with concurrent platinum [I, A]; two or more Sedlis factors: external RT improved PFS but not OS [II, B]." + R("GOG109", "GOG92"), ""),
    ("Early stage:", "surgery is preferred for IB1, IB2 and IIA1 [I, A], by laparotomy for radical parametrectomy [I, A]; definitive chemoradiation with brachytherapy if surgery is not feasible [IV, B]. Simple hysterectomy may be considered for low-risk tumours of 2 cm or less (no grade)." + R("LACC", "SUCCOR", "SHAPE"), ""),
    ("Recurrent or metastatic:", "platinum-paclitaxel plus pembrolizumab if CPS is 1 or more [I, A], with bevacizumab where the fistula and perforation risk has been assessed [I, A]; cemiplimab after platinum regardless of PD-L1 [I, A]." + R("KN826a", "KN826", "GOG240", "JCOG0505", "EMP"), ""),
], "From: Manso L, Ramchandani-Vaswani A, Romero I, et al. SEOM-GEICO Clinical Guidelines on cervical cancer (2023). Clin Transl Oncol 2024;26(11):2771-2782" + sp(PL("SEOM-GEICO Clinical Guidelines on cervical cancer (2023)", "Manso", 2024, pmid=39215938, doi="10.1007/s12094-024-03604-3")) + ". Full text read: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11466906/", "PMC11466906") + ". Supporting papers are the guideline's own references.")

# ---- short page-specific boxes
B_IA = [G("top", "ESGO/ESTRO/ESP 2023: T1a (stage IA)", [r_t1a,
      ("T1a1 and T1a2 adenocarcinoma, childbearing completed:", "simple hysterectomy is offered.", "[IV, B]"),
      ("Fertility desired:", "conisation or simple trachelectomy is adequate for T1a1 and T1a2 regardless of LVSI [IV, B]; loop or laser conisation with an intact, oriented specimen and clear margins [IV, B].", "")], ESGO_SRC),
    G("top", "ASTRO 2020: stage IA, medically inoperable", [k2c], ASTRO_SRC)]
B_NB = [G("top", "ESGO/ESTRO/ESP 2023: T1b1, T1b2 and T2a1 (IB1, IB2, IIA1)", [r_combine, r_alt, r_surg, r_adjI, r_adjH], ESGO_SRC),
    G("top", "ASTRO 2020: early stage", [k1a, k1b, k3a, k4b, k2c], ASTRO_SRC)]
B_BU = [G("top", "ESGO/ESTRO/ESP 2023: T1b3 and T2a2 (IB3, IIA2)", [r_t1b3, r_crt, r_bt, r_noadd, r_adjH], ESGO_SRC),
    G("top", "ASTRO 2020: IB3 and above, and adjuvant RT", [k2a, k2b, k1a, k1b], ASTRO_SRC)]
B_LA = [G("top", "ESGO/ESTRO/ESP 2023: locally advanced disease (T1b3-T4a)", [r_crt, r_dose, r_bt, r_time, r_pa, r_noadd, r_resp], ESGO_SRC),
    G("top", "ASTRO 2020: definitive treatment, IB3-IVA", [k2a, k2b, k3b, k4a, k5b], ASTRO_SRC)]
B_RT = [G("top", "ESGO/ESTRO/ESP 2023: external beam technique, dose and fields", [r_dose, r_target, r_pa, r_time], ESGO_SRC),
    G("top", "ASTRO 2020: IMRT and dose", [k3a, k3b, k1a, k1b, k2a], ASTRO_SRC)]

# ---------------------------------------------------------------- ESMO 2026
from cervix_common import _cite  # noqa: E402

RMP = wiki("Cervix/Recurrent_and_Metastatic", "Recurrent and metastatic")
ESMO_SRC = ("From: " + _cite(42914498) + " Text read: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13728282/", "PMC13728282")
   + ". Brackets give [level of evidence, grade] as printed. The supporting papers shown were chosen by NeoRO.")
m_stage = ("Work-up:", "biopsy is mandatory [II, A]. Pelvic MRI and PET-CT are preferred [III, A]; expert ultrasound is an alternative to MRI [III, B]. Record TNM and FIGO 2018 [IV, A]. Surgical staging of the nodes is not recommended [I, E]. Test PD-L1 (CPS) when it decides treatment [I, A]." + R("UT11"), "")
m_ia = ("Stage IA:", "IA1: simple hysterectomy by laparotomy [I, A], with sentinel node biopsy if there is LVSI [I, A]; brachytherapy if surgery is unsuitable [III, B]. IA2: simple hysterectomy by laparotomy and bilateral sentinel node biopsy if the conservative criteria are met (squamous, adeno- or adenosquamous carcinoma, depth under 10 mm or less than 50% of the stroma, negative imaging) [I, A]." + R("SHAPE"), "")
m_early = ("Early stage:", "IB1 meeting the conservative criteria (depth under 10 mm or less than 50% of the stroma, negative imaging): simple hysterectomy by laparotomy and bilateral sentinel node biopsy [I, A]. IB1 not meeting them, IB2 and IIA1: radical hysterectomy by laparotomy and bilateral sentinel node biopsy [I, A]; systematic pelvic dissection if no sentinel node is found [I, A]. If surgery is unsuitable: RT and brachytherapy, with or without chemotherapy [III, B]." + R("SHAPE", "LACC"), "")
m_nodes = ("Sentinel nodes:", "ultrastaging [III, A]; frozen section only for a grossly suspicious node [III, A].", "")
m_fert = ("Fertility:", "for tumours up to 2 cm with negative nodes [III, B]: conisation with clear margins for IA1 without LVSI [III, A], and for IA1 with LVSI and IA2-IB1 meeting the conservative criteria [III, A]; otherwise simple trachelectomy [III, A]. IB2: neoadjuvant chemotherapy may be considered [IV, C], followed by trachelectomy [III, C].", "")
m_adj = ("Adjuvant treatment:", "consider RT for a combination of intermediate-risk factors [I, B]; adding chemotherapy to that RT cannot be recommended [I, D]. With any high-risk factor: concurrent chemoradiation [I, A]." + R("GOG92a", "GOG92", "GOG109"), "")
m_crt = ("Locally advanced (IB3-IVA):", "cisplatin chemoradiation followed by image-guided adaptive brachytherapy [I, A], external beam by IMRT or VMAT [I, A]." + R("CCCMAC"), "")
m_bt = ("Brachytherapy:", "MRI-based image-guided adaptive brachytherapy is the standard [I, A], with combined intracavitary and interstitial applicators for asymmetric or large residual tumour [I, A]. HR-CTV D90 above 85 Gy EQD2, total time within 50 days and at most 56 [III, A].", "")
m_ici = ("Pembrolizumab with chemoradiation:", "with chemoradiation and as maintenance (15 cycles), for FIGO 2018 stage IIIA, IIIB or IVA whatever the node status." + R("A18"), "[I, A]")
m_ind = ("Induction chemotherapy:", "six weekly cycles of carboplatin-paclitaxel may be considered for IB3-IIB when IMRT or VMAT and/or image-guided brachytherapy is not available.", "[II, B]")
m_surgla = ("Surgery for larger tumours:", "radical hysterectomy may be an alternative in specialised centres for selected IB3-IIA2.", "[IV, C]")
m_rec = ("Pelvic recurrence:", "no prior RT: chemoradiation [III, A]. Central recurrence after RT: exenteration could be considered [III, B], with PET-CT first [IV, A]; re-irradiation may be considered if surgery is not possible [III, C] (see " + REC + ").", "")
m_first = ("First-line systemic therapy:", "PD-L1 CPS 1 or more: pembrolizumab with platinum-paclitaxel, with or without bevacizumab [I, A]. CPS below 1: bevacizumab with platinum-paclitaxel [I, A], or platinum-paclitaxel if bevacizumab is contraindicated [I, A]." + R("KN826a", "KN826", "GOG240"), "")
m_second = ("After first line:", "cemiplimab if no prior checkpoint inhibitor [I, A]; tisotumab vedotin [I, B]; trastuzumab deruxtecan for HER2 3+ [III, A]; pembrolizumab for PD-L1 positive disease without a prior checkpoint inhibitor [III, B]; single-agent chemotherapy [III, C]." + R("EMP"), "")
m_local = ("Local treatment in metastatic disease:", "oligoprogression: SBRT, surgery or ablation [IV, B]. Stage IVB with systemic control: pelvic RT can be considered [III, B]. The text gives no graded recommendation on SBRT to oligometastases.", "")
m_fu = ("Follow-up:", "every 3-4 months for 2 years, every 6-12 months in years 3-5, then yearly [IV, A]. After chemoradiation: MRI and PET-CT at 3 months, repeated at 6 months if disease persists [III, A]. Hormone replacement [IV, A]; pelvic floor exercises after surgery [III, B].", "")
ESMO = G("top", "ESMO 2026: cervical cancer", [m_stage, m_ia, m_early, m_nodes, m_fert, m_adj, m_crt, m_bt, m_ici, m_ind, m_surgla, m_rec, m_first, m_second, m_local, m_fu], ESMO_SRC)
MB_IA = G("top", "ESMO 2026: stage IA", [m_ia, m_nodes, m_fert], ESMO_SRC)
MB_NB = G("top", "ESMO 2026: IB1, IB2 and IIA1, and adjuvant treatment", [m_early, m_nodes, m_adj, m_fert], ESMO_SRC)
MB_BU = G("top", "ESMO 2026: IB3 and IIA2", [m_crt, m_bt, m_surgla, m_ind, m_adj], ESMO_SRC)
MB_LA = G("top", "ESMO 2026: locally advanced disease", [m_crt, m_bt, m_ici, m_ind, m_stage, m_fu], ESMO_SRC)
MB_RT = G("top", "ESMO 2026: radiotherapy", [m_crt, m_bt, m_adj], ESMO_SRC)
MB_RM = G("top", "ESMO 2026: recurrent and metastatic disease", [m_rec, m_first, m_second, m_local], ESMO_SRC)
B_RM = [MB_RM, G("top", "ESGO/ESTRO/ESP 2023: metastatic disease", [
    ("Systemic therapy:", "first line: carboplatin or cisplatin with paclitaxel [I, A]; add bevacizumab after discussing GI and GU toxicity [I, A]; add pembrolizumab if PD-L1 CPS is 1 or more [I, A]. After platinum: cemiplimab regardless of PD-L1 if no prior immunotherapy [I, A]. Local treatment: see " + PAL + "." + R("GOG204", "JCOG0505", "GOG240", "KN826", "EMP"), "")], ESGO_SRC)]

# ---------------------------------------------------------------- other guidelines
def _li(note, *p):
    return "<li>" + " ".join(_cite(x) for x in p) + (f" <i>{note}</i>" if note else "") + "</li>"


OTHER = HTML("top", "<h4>Other current guidelines</h4><p>Linked here without recommendations unless stated; only the abstract was read.</p>"
    "<h5>General</h5><ul>"
    + _li("NCCN: covers work-up, surgery, primary treatment and systemic therapy. The full guideline needs a free NCCN account.", 41671440)
    + _li("ASCO, by level of resources.", 35245079) + _li("ESGO, by level of resources.", 41494219)
    + _li("France: 158 graded recommendations (35 strong, 52 weak) on 130 questions; no recommendation was possible for 71.", 42946055)
    + _li("Korea.", 39900345, 38389404) + _li("Japan.", 38037547) + _li("Poland.", 39124620) + _li("China.", 35873886)
    + "</ul><h5>Radiotherapy and imaging</h5><ul>"
    + _li("France: brachytherapy after chemoradiation is 'not optional'; preoperative brachytherapy is an option in early disease with local risk factors.", 41086563)
    + _li("CT-based contouring for image-guided brachytherapy where MRI is not available.", 34019918)
    + _li("PET-CT for RT planning.", 33275178) + _li("Imaging before treatment and in follow-up.", 38823948)
    + "</ul><h5>Special situations</h5><ul>"
    + _li("Fertility-sparing treatment.", 39216500)
    + _li("Pelvic exenteration: peritoneal or distant disease, para-aortic nodes included, is a contraindication; systemic therapy and re-irradiation come first.", 42950582)
    + _li("Neuroendocrine carcinoma of the cervix, China (in Chinese).", 41167775)
    + "</ul><h5>Screening and precancer</h5><ul>"
    + _li("Self-collected vaginal samples accepted: repeat after 3 years if negative, or 5 years for samples taken by a clinician.", 41342729)
    + _li("", 32729638) + _li("Management of abnormal results, based on risk.", 32243307) + "</ul>")

GL, IA_, NB_, BU_, LA_, RT_ = ("Cervix/" + x for x in ("Guidelines", "IA", "Early_Stage_Nonbulky", "Early_Stage_Bulky", "Locally_Advanced", "Radiation_Technique"))
GLN = HTML("top", "<p>The full guideline boxes are on " + wiki("Cervix/Guidelines", "Cervical cancer guidelines") + ".</p>")
BOXES = [
    (GL, None, None, "", [ESMO, ESGO, ASTRO, SEOM, OTHER]),
    (IA_, None, None, "", [MB_IA] + B_IA),
    (NB_, None, None, "", [MB_NB] + B_NB),
    (BU_, None, None, "", [MB_BU] + B_BU),
    (LA_, None, None, "", [MB_LA] + B_LA),
    (RT_, None, None, "", [MB_RT] + B_RT),
]
_gn = ["ESMO 2026", "ESGO/ESTRO/ESP 2023", "ASTRO 2020 recommendations"]
NAMES = {GL: ["ESMO 2026", "ESGO/ESTRO/ESP 2023", "ASTRO 2020", "SEOM-GEICO 2023", "links to NCCN, ASCO, French, Korean, Japanese, Polish, Chinese and screening guidelines"],
         IA_: _gn, NB_: _gn, BU_: _gn, LA_: _gn, RT_: _gn}
UNREADABLE = ["NCCN 2.2026: only the summary article's abstract; the full text needs an account", "French, Korean, Japanese, Polish and Chinese guidelines: linked, recommendations not transcribed"]
NO_RESULTS = []
ORIGINAL_ERRORS = []
