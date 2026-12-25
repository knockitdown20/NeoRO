"""Cervix chapter, topic D: brachytherapy (page Cervix/Brachytherapy).

Session 25 December 2026. Notes: /mnt/project-files/neoro-notes/cervix/cervix_d_brachy.md
PubMed records were read in the cloud browser (Europe PMC REST was down/rate-limited), a few through WebFetch.
"""
from neoro_lib import E, G, HTML, a, wiki
from cervix_common import PL, GR, refs, sp

P = "Cervix/Brachytherapy"


def ab(pmid):
    return ("abstract (PubMed)", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def pmc(i):
    return ("full text (PMC)", f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/")


AO = ["Abstract only"]

# ---------------------------------------------------------------- HDR vs LDR
TATA_LDR = E("Tata Memorial (1996-2005)", "HDR vs LDR intracavitary brachytherapy, final results", [
    "Randomised, phase III, 816 patients (LDR 441, HDR 369 as given in the abstract), stratified by FIGO stage group. Stage I-II: 40 Gy/20 with midline block, then LDR 30 Gy to point A x2 or HDR 7 Gy to point A x5 weekly. Stage III: 50 Gy/25 (midline block after 40 Gy), then LDR 30 Gy x1 or HDR 7 Gy x3 weekly.",
    "Mahantshetty U, Lewis S, Engineer R, et al. Low-Dose-Rate versus High-Dose-Rate intracavitary brachytherapy in cervical cancer - Final Results of a Phase III randomized trial. Brachytherapy 2021;20(6):1146-1155." + sp(PL("Low-Dose-Rate versus High-Dose-Rate intracavitary brachytherapy in cervical cancer", "Mahantshetty", 2021, pmid=34598883, doi="10.1016/j.brachy.2021.08.012")) + ".",
    "Median follow-up 64 months (IQR 21-111).",
    "Moderate to severe late effects, stage I-II (LDR vs HDR): rectal 9.7% vs 3.6%, p=0.02; bladder 10.5% vs 5.5%, p=0.06. Stage III: no difference.",
    "Disease-free and overall survival similar in both arms for all stages; local control similar.",
    "Conclusion: HDR 7 Gy per weekly fraction caused fewer late rectal and bladder complications than LDR, with similar control and survival.",
], read=[ab(34598883)], tags=AO)

CHULA = E("Chulalongkorn, Bangkok (1995-2001)", "HDR vs LDR intracavitary brachytherapy", [
    "Randomised, phase III, 237 patients; 109 (LDR) and 112 (HDR) analysed. External beam plus LDR or HDR by the Chulalongkorn schedule.",
    "Lertsanguansinchai P, Lertbutsayanukul C, Shotelersuk K, et al. Phase III randomized trial comparing LDR and HDR brachytherapy in treatment of cervical carcinoma. Int J Radiat Oncol Biol Phys 2004;59(5):1424-1431." + sp(PL("Phase III randomized trial comparing LDR and HDR brachytherapy in treatment of cervical carcinoma", "Lertsanguansinchai", 2004, pmid=15275728, doi="10.1016/j.ijrobp.2004.01.034")) + ".",
    "Median follow-up 40.2 (LDR) and 37.2 months (HDR).",
    ("3-year outcomes (LDR vs HDR):", ["OS 70.9% vs 68.4%, p=0.75.", "Pelvic control 89.1% vs 86.4%, p=0.51.", "Relapse-free survival 69.9% in both, p=0.35.", "Grade 3-4 complications 2.8% vs 7.1%, p=0.23."]),
    "Conclusion: comparable outcomes; most failures were distant.",
], read=[ab(15275728)], tags=AO)

IGR_LDR = E("Institut Gustave-Roussy (1985-1988)", "preoperative LDR brachytherapy at 0.38 vs 0.73 Gy/h", [
    "Randomised, phase III, 204 patients, stage IB-II, uterovaginal Cs-137 brachytherapy followed by surgery.",
    "Lambin P, Gerbaulet A, Kramar A, et al. Phase III trial comparing two low dose rates in brachytherapy of cervix carcinoma: report at two years. Int J Radiat Oncol Biol Phys 1993;25(3):405-412." + sp(PL("Phase III trial comparing two low dose rates in brachytherapy of cervix carcinoma: report at two years", "Lambin", 1993, pmid=8436517, doi="10.1016/0360-3016(93)90060-9")) + ".",
    "Complications: Haie-Meder C, Kramar A, Lambin P, et al. Analysis of complications in a prospective randomized trial comparing two brachytherapy low dose rates in cervical carcinoma. Int J Radiat Oncol Biol Phys 1994;29(5):953-960." + sp(PL("Analysis of complications in a prospective randomized trial comparing two brachytherapy low dose rates in cervical carcinoma", "Haie-Meder", 1994, pmid=8083096, doi="10.1016/0360-3016(94)90388-3")) + ".",
    "OS 85% and local control 93% at 2 years, similar in both arms. Grade 3 complications 7% vs 13% (lower vs higher dose rate), p=0.12; prevalence of complications at 2 years 30% vs 45%, p=0.03.",
    "Conclusion: doubling the dose rate within the LDR range did not improve control and raised the prevalence of long-term complications.",
], read=[ab(8436517), ab(8083096)], tags=AO)

PGI_MDR = E("PGIMER Chandigarh, medium dose rate", "20% vs 30% dose reduction from LDR at 2.2 Gy/h", [
    "Two studies, the second randomised: at a point A dose rate of 220 cGy/h, 24.5 Gy (30% reduction from 35 Gy LDR) vs 28 Gy (20% reduction).",
    "Patel FD, Negi PS, Sharma SC, et al. Dose rate correction in medium dose rate brachytherapy for carcinoma cervix. Radiother Oncol 1998;49(3):317-323." + sp(PL("Dose rate correction in medium dose rate brachytherapy for carcinoma cervix", "Patel", 1998, pmid=10075265, doi="10.1016/s0167-8140(98)00100-5")) + ".",
    "3-year local control 66.6% (30% reduction) vs 74.8% (20%). In the first, non-randomised study a 12.5% reduction gave more grade 3-4 morbidity than LDR (12.5% vs 5.3%, p&lt;0.05).",
    "Rectal morbidity rose with rectal BED: 10% at 100-120 Gy3 vs 62.5% at 140-160 Gy3, p&lt;0.001.",
    "Conclusion: the authors suggest a reduction of about 30% at this dose rate.",
], read=[ab(10075265)], tags=AO)

CF252 = E("Brno (1985-1993)", "californium-252 neutron vs conventional gamma brachytherapy", [
    "Randomised, 227 patients, stage IIB-IIIB. Cf-252 6 Gy (40 Gy-eq) to point A in week 1 plus 16 Gy Ra-226/Cs-137 in week 5, vs gamma sources alone 56 Gy in two fractions; both with external beam 40 Gy (point A total 85 Gy).",
    "Tacev T, Ptackova B, Strnad V. Californium-252 (252Cf) versus conventional gamma radiation in the brachytherapy of advanced cervical carcinoma: long-term treatment results of a randomized study. Strahlenther Onkol 2003;179(6):377-384." + sp(PL("Californium-252 (252Cf) versus conventional gamma radiation in the brachytherapy of advanced cervical carcinoma", "Tacev", 2003, pmid=12789463, doi="10.1007/s00066-003-1005-4")) + ".",
    "5-year OS 75.2% vs 56.3%, p&lt;0.001 (stage IIIB 66.1% vs 43.3%, p&lt;0.003); local relapse 12.8% vs 31.8%, p&lt;0.0009.",
    "Conclusion: better survival and local control with the neutron source in this single-centre trial.",
], read=[ab(12789463)], tags=AO)

# ---------------------------------------------------------------- HDR fractionation
IAEA = E("IAEA multicentre trial (2005-2010)", "7 Gy x4 vs 9 Gy x2 HDR, each +/- weekly cisplatin (2x2)", [
    "Randomised, 2x2 factorial, 601 patients in seven countries, stage IIB (73.2%) and IIIB (26.8%). Pelvic EBRT 46 Gy/23 plus HDR 7 Gy x4 or 9 Gy x2, with or without cisplatin 40 mg/m2 in weeks 1-5.",
    "Presented at ASTRO 2017 (abstract LBA2); IAEA study.",
    "Median follow-up 48 months (range 1-84) in surviving patients.",
    ("5-year outcomes (7x4 + cisplatin / 7x4 / 9x2 + cisplatin / 9x2):", ["Locoregional control 88% / 89% / 78% / 75%, p=0.0007.", "OS 73.1% / 62.2% / 65.1% / 68.3%, p=0.1.", "Grade 3 or higher genitourinary 5.9% / 7.3% / 7.2% / 7.3%; gastrointestinal 6% / 5.3% / 5.9% / 5.3%."]),
    "Conclusion: four fractions of 7 Gy gave better locoregional control than two of 9 Gy, without a significant difference in survival or severe toxicity. The trial was not powered for control differences below 10%.",
], read=[("news report (ASCO Post)", "https://ascopost.com/News/58078")], tags=["Congress report only"])

PGI_9 = E("PGIMER Chandigarh (2003-2007)", "9 Gy x2 vs 6.8 Gy x3 HDR", [
    "Randomised, 104 patients, stage IIB-IIIB, after external beam radiotherapy; fractions one week apart, same calculated biologically equivalent dose.",
    "Patel FD, Kumar P, Karunanidhi G, et al. Optimization of high-dose-rate intracavitary brachytherapy schedule in the treatment of carcinoma of the cervix. Brachytherapy 2011;10(2):147-153." + sp(PL("Optimization of high-dose-rate intracavitary brachytherapy schedule in the treatment of carcinoma of the cervix", "Patel", 2011, pmid=20685179, doi="10.1016/j.brachy.2010.05.003")) + ".",
    "Median follow-up 31.5 months.",
    "3-year results (9x2 vs 6.8x3): local control 81.4% vs 65.2%, p=0.042; DFS 65.0% vs 49.5%, p=0.039; grade 3 or worse late toxicity 7.5% vs 3.6%, p=0.29.",
    "Conclusion: 9 Gy x2 was safe and effective in this setting.",
], read=[ab(20685179)], tags=AO)

GHOSH = E("South India (2012-2013)", "9 Gy x2 vs 7 Gy x3 HDR", [
    "Randomised, 124 patients (120 analysed), stage IIB-IIIB squamous, EBRT 50.4 Gy/28 with central shielding after 45 Gy and weekly cisplatin 40 mg/m2; point A prescription on orthogonal films.",
    "Ghosh S, Rao P. High-Dose-Rate Orthogonal Intracavitary Brachytherapy with 9 Gy/Fraction in Locally Advanced Cervical Cancer: Is it Feasible?? J Obstet Gynaecol India 2016;66(Suppl 1):452-458." + sp(PL("High-Dose-Rate Orthogonal Intracavitary Brachytherapy with 9 Gy/Fraction in Locally Advanced Cervical Cancer", "Ghosh", 2016, pmid=27651645, doi="10.1007/s13224-015-0812-8")) + ".",
    "Median follow-up 25.2 months.",
    "2-year results (7x3 vs 9x2): local control 88.5% vs 91.5%, p=0.63; DFS 86.9% vs 88.1%, p=0.89; OS 92.6% vs 86.4%, p=0.27. Any late rectal toxicity 27.9% vs 39%, late bladder 13.1% vs 22% (overall difference p=0.69); one grade 3 event, in the 9 Gy arm.",
    "Conclusion: 9 Gy x2 was as effective as 7 Gy x3; small trial, short follow-up.",
], read=[pmc("PMC5016425")])

CHIANGMAI = E("Chiang Mai (2004-2006)", "7.2 Gy x3 vs 6 Gy x4 HDR with chemoradiation", [
    "377 patients; PubMed lists it as randomised, but the abstract speaks of 377 'randomly selected' patients divided into two groups, so the allocation is unclear.",
    "Tharavichitkul E, Klunkin P, Lorvidhaya V, et al. The effects of two HDR brachytherapy schedules in locally advanced cervical cancer treated with concurrent chemoradiation: a study from Chiang Mai, Thailand. J Radiat Res 2012;53(2):281-287." + sp(PL("The effects of two HDR brachytherapy schedules in locally advanced cervical cancer treated with concurrent chemoradiation", "Tharavichitkul", 2012, pmid=22510600, doi="10.1269/jrr.11038")) + ".",
    "Median follow-up 35 months. Local control 80.8% vs 86.7%, DFS 63.4% vs 63.8%, OS 98.8% vs 97.3%; no significant differences, complications included.",
    "Conclusion: both schedules seemed safe and effective.",
], read=[ab(22510600)], tags=AO)

NAM = E("Chonnam, Korea (1999-2000)", "3 Gy x10 vs 5 Gy x5 HDR", [
    "Randomised, 46 patients, stage IB-IVA, whole pelvis 30.6 Gy then midline shield to 45 Gy.",
    "Nam TK, Ahn SJ. A prospective randomized study on two dose fractionation regimens of high-dose-rate brachytherapy for carcinoma of the uterine cervix. J Korean Med Sci 2004;19(1):87-94." + sp(PL("A prospective randomized study on two dose fractionation regimens of high-dose-rate brachytherapy for carcinoma of the uterine cervix", "Nam", 2004, pmid=14966348, doi="10.3346/jkms.2004.19.1.87")) + ".",
    "3-year disease-specific survival 90.5% vs 84.9%, p=0.64; pelvic control 90.0% vs 90.9%, p=0.92; late rectal or bladder complications of grade 2 or more 23.8% vs 9.1%, p=0.24.",
    "Conclusion: comparable; 5 Gy fractions shorten treatment.",
], read=[ab(14966348)], tags=AO)

CO60_7V6 = E("Udaipur (2018)", "7 Gy x3 vs 6 Gy x4 with a cobalt-60 HDR source", [
    "Randomised, 66 patients, stage IIB-IIIC1, after chemoradiation; acute toxicity only, 3 months' follow-up.",
    "Gagrani V, Kabara J, Shukla A, et al. A comparative study between two different dose fractionation schedules of cobalt-60-based HDR intracavitary brachytherapy in carcinoma cervix stages IIB-IIIC1. J Cancer Res Ther 2024;20(5):1551-1556." + sp(PL("A comparative study between two different dose fractionation schedules of cobalt-60-based HDR intracavitary brachytherapy in carcinoma cervix stages IIB-IIIC1", "Gagrani", 2024, pmid=38261446, doi="10.4103/jcrt.jcrt_286_23")) + ".",
    "No significant difference in acute gastrointestinal or genitourinary toxicity.",
], read=[ab(38261446)], tags=AO)

# ---------------------------------------------------------------- overall time, concurrent
SHORT_BT = E("Tehran (2016-2017)", "HDR brachytherapy within 1 week vs the usual 3 weeks", [
    "Randomised, 75 patients (68 analysed), stage IB2-IVA. Primary endpoint: treatment-related complications.",
    "Babaie M, Aghili M, Poudineh M, et al. Short course versus conventional interventional radiotherapy (brachytherapy) regimen in locally advanced cervical cancer: A randomized clinical trial. Brachytherapy 2026;25(6):998-1008." + sp(PL("Short course versus conventional interventional radiotherapy (brachytherapy) regimen in locally advanced cervical cancer", "Babaie", 2026, pmid=42722513, doi="10.1016/j.brachy.2026.07.163")) + ".",
    "At 5 years' follow-up: median overall treatment time 59 vs 64.5 days, p=0.01; complete response 53.1% vs 31.3%, p=0.041; no significant difference in OS (p=0.962) or DFS (p=0.128); acute and late toxicity comparable.",
    "Conclusion: a shorter brachytherapy course cut the treatment time and raised complete response without more toxicity or a survival benefit.",
], read=[ab(42722513)], tags=AO)

CIS_BT = E("Aligarh (2017-2018)", "cisplatin on the day of HDR brachytherapy vs brachytherapy alone", [
    "Randomised, locally advanced disease, sequential EBRT and HDR intracavitary brachytherapy.",
    "Alim S, Siddiqui SA, Akram M, et al. A Comparative Study of Clinical Outcomes in Locally Advanced Cervical Cancer: External Beam Radiotherapy (EBRT) and Sequential High Dose Rate Intracavitary Brachytherapy (HDRICBT) with or without Concurrent Cisplatin on the Day of ICBT Insertion. Asian Pac J Cancer Prev 2024;25(4):1333-1338." + sp(PL("External Beam Radiotherapy (EBRT) and Sequential High Dose Rate Intracavitary Brachytherapy (HDRICBT) with or without Concurrent Cisplatin on the Day of ICBT Insertion", "Alim", 2024, pmid=38679994, doi="10.31557/APJCP.2024.25.4.1333")) + ".",
    "Complete response 73.3% in both arms at 1 month, 86.7% vs 80% at 3 months and 83.3% vs 76.6% at 6 months; not significant.",
], read=[ab(38679994)], tags=AO)

HYPER = E("Warsaw, interstitial hyperthermia", "HDR interstitial brachytherapy +/- interstitial hyperthermia after chemoradiation", [
    "Randomised, phase III, 205 patients analysed, FIGO II-III. Hyperthermia above 42.5 C for 45 minutes before and during HDR brachytherapy, once a week.",
    "Zolciak-Siwinska A, Piotrkowicz N, Jonska-Gmyrek J, et al. HDR brachytherapy combined with interstitial hyperthermia in locally advanced cervical cancer patients initially treated with concomitant radiochemotherapy - a phase III study. Radiother Oncol 2013;109(2):194-199." + sp(PL("HDR brachytherapy combined with interstitial hyperthermia in locally advanced cervical cancer patients initially treated with concomitant radiochemotherapy", "Zolciak-Siwinska", 2013, pmid=23684588, doi="10.1016/j.radonc.2013.04.011")) + ".",
    "Median follow-up 45 months. No effect on DFS (p=0.178) or local control (p=0.991); early and late complications similar.",
    "Conclusion: well tolerated, no benefit.",
], read=[ab(23684588)], tags=AO)

# ---------------------------------------------------------------- boost: surgery instead / preop
CETINA = E("INCan Mexico (2004-2009)", "brachytherapy vs radical hysterectomy after chemoradiation", [
    "Randomised, phase III, 211 patients (brachytherapy 100, surgery 111), FIGO IB2-IIB. All: 50.4 Gy with weekly cisplatin 40 mg/m2 and gemcitabine 125 mg/m2, then brachytherapy to a point A total of 85 Gy or type III radical hysterectomy with node dissection 4-6 weeks later.",
    "Cetina L, Gonzalez-Enciso A, Cantu D, et al. Brachytherapy versus radical hysterectomy after external beam chemoradiation with gemcitabine plus cisplatin: a randomized, phase III study in IB2-IIB cervical cancer patients. Ann Oncol 2013;24(8):2043-2047." + sp(PL("Brachytherapy versus radical hysterectomy after external beam chemoradiation with gemcitabine plus cisplatin", "Cetina", 2013, pmid=23609186, doi="10.1093/annonc/mdt142")) + ".",
    "Median follow-up 36 months (range 3-80).",
    "Outcomes (brachytherapy vs surgery): PFS 74.8% vs 71.7%, HR 0.65 (95% CI 0.35-1.21), p=0.186; OS 76.3% vs 74.5%, HR 0.70 (0.31-1.34), p=0.236.",
    "Conclusion: surgery after chemoradiation was not superior to standard brachytherapy.",
], read=[ab(23609186)], tags=AO)

HUNGARY = E("Hungarian preoperative HDR trial (from 2005)", "preoperative HDR 8 Gy x2 vs surgery alone in early disease", [
    "Randomised, multicentre; preliminary report on the first 185 patients with operable early-stage cancer, all having Wertheim (Piver III) hysterectomy.",
    "Vizkeleti J, Vereczkey I, Frohlich G, et al. Pathologic complete remission after preoperative high-dose-rate brachytherapy in patients with operable cervical cancer: preliminary results of a prospective randomized multicenter study. Pathol Oncol Res 2015;21(2):247-256." + sp(PL("Pathologic complete remission after preoperative high-dose-rate brachytherapy in patients with operable cervical cancer", "Vizkeleti", 2015, pmid=25011515, doi="10.1007/s12253-014-9815-5")) + ".",
    "Pathological complete remission 25.7% vs 11.2%, p=0.03; positive margins 1.5% vs 11.4%, p=0.02; no difference in local control, distant metastasis-free survival or OS so far.",
], read=[ab(25011515)], tags=AO)

SUNDFOR = E("Norwegian Radium Hospital (1968-1980)", "intracavitary radium plus surgery vs radium plus external beam, stage IIA-IIB", [
    "Randomised, 142 operable patients (122 stage IIA, 20 IIB). Radium, then radical surgery with lymphadenectomy (72) or 40 Gy external beam (70).",
    "Sundfor K, Trope CG, Kjorstad KE. Radical radiotherapy versus brachytherapy plus surgery in carcinoma of the cervix 2A and 2B - long-term results from a randomized study 1968-1980. Acta Oncol 1996;35 Suppl 8:99-107." + sp(PL("Radical radiotherapy versus brachytherapy plus surgery in carcinoma of the cervix 2A and 2B", "Sundfor", 1996, pmid=9073055, doi="10.3109/02841869609098527")) + ".",
    "Survival (surgery vs radiotherapy) 87% vs 72% at 5 years, 84% vs 69% at 10 years, 81% vs 68% at 20 years, p&lt;0.05; severe urinary and bowel complications and lymphoedema more common after surgery.",
], read=[ab(9073055)], tags=AO)

# ---------------------------------------------------------------- imaging / applicators
STIC = E("STIC (France, from 2005)", "3D vs 2D brachytherapy planning", [
    "Prospective, multicentre, <b>not randomised</b> (method chosen by centre availability; PubMed tags it as a randomised trial). 705 of 801 patients analysed in three groups: brachytherapy then surgery (165), chemoradiation, brachytherapy, then surgery (305), definitive chemoradiation and brachytherapy (235). 2D LDR/PDR on radiographs vs 3D PDR, mainly on CT.",
    "Charra-Brunaud C, Harter V, Delannes M, et al. Impact of 3D image-based PDR brachytherapy on outcome of patients treated for cervix carcinoma in France: results of the French STIC prospective study. Radiother Oncol 2012;103(3):305-313." + sp(PL("Impact of 3D image-based PDR brachytherapy on outcome of patients treated for cervix carcinoma in France", "Charra-Brunaud", 2012, pmid=22633469, doi="10.1016/j.radonc.2012.04.007")) + ".",
    ("At 24 months, 2D vs 3D:", ["Local relapse-free survival 91.9% vs 100%, 84.7% vs 93% and 73.9% vs 78.5% in groups 1, 2 and 3.", "Grade 3-4 toxicity 14.6% vs 8.9%, 12.5% vs 8.8% and 22.7% vs 2.6%."]),
    "HR-CTV D90 in the 3D arm 73.1 Gy in the definitive group.",
    "Conclusion: 3D brachytherapy was feasible, with better local control and half the toxicity of 2D dosimetry.",
], read=[ab(22633469)], tags=["Prospective cohort", "Abstract only"])

PET_CT = E("AIIMS Delhi (2019-2021)", "PET-CT vs CT-guided intracavitary brachytherapy", [
    "Randomised, 50 patients, stage IIB-IIIB, after EBRT with weekly cisplatin.",
    "Sarawagi R, Sharma DN, Kumar R, et al. Positron emission tomography versus computed tomography-guided intracavitary brachytherapy for locally advanced cervical cancer: A prospective randomized study. J Cancer Res Ther 2025;21(1):151-155." + sp(PL("Positron emission tomography versus computed tomography-guided intracavitary brachytherapy for locally advanced cervical cancer", "Sarawagi", 2025, pmid=40214368, doi="10.4103/jcrt.jcrt_1582_24")) + ".",
    "HR-CTV D90 87.7 vs 85.6 Gy; local control at 6 months 79.1% vs 72.7%, p=0.3; 2-year OS 82.9% vs 89%, p=0.6; no grade 3-4 bowel or bladder toxicity.",
    "Conclusion: comparable outcomes.",
], read=[ab(40214368)], tags=AO)

TAUS = E("AIIMS Delhi, transabdominal ultrasound", "ultrasound-guided vs unguided tandem insertion", [
    "Randomised, phase III, 160 patients.",
    "Pareek V, Barthwal M, Giridhar P, et al. A phase III randomised trial of trans-abdominal ultrasound in improving application quality and dosimetry of intra-cavitary brachytherapy in locally advanced cervical cancer. Gynecol Oncol 2021;160(2):375-378." + sp(PL("A phase III randomised trial of trans-abdominal ultrasound in improving application quality and dosimetry of intra-cavitary brachytherapy in locally advanced cervical cancer", "Pareek", 2021, pmid=33293047, doi="10.1016/j.ygyno.2020.11.032")) + ".",
    "Uterine perforation 1.25% vs 12.5%, p=0.005; mean procedure time 19 vs 26 minutes, p=0.001; lower organ-at-risk doses with ultrasound.",
    "Conclusion: ultrasound should be used routinely for intracavitary insertions, above all where resources are limited.",
], read=[ab(33293047)], tags=AO)

RING_OVOID = E("Tirupati (2023-2024)", "tandem-ring vs tandem-ovoid", [
    "Randomised, 36 patients (72 applications per arm), EBRT 46 Gy/23, CT-based HDR 7 Gy x4 twice weekly. Primary endpoint: rectal D2cc.",
    "Bonala SR, Raja SA, Subramanian BV, et al. Randomized comparison of tandem-ring versus tandem-ovoid applicators in volume-based brachytherapy for cervical cancer: Dosimetric analysis and early clinical outcomes. Brachytherapy 2026;25(3):424-431." + sp(PL("Randomized comparison of tandem-ring versus tandem-ovoid applicators in volume-based brachytherapy for cervical cancer", "Bonala", 2026, pmid=41679999, doi="10.1016/j.brachy.2025.12.009")) + ".",
    "Mean rectal D2cc 2.7 Gy EQD2 lower with the ring (95% CI 0.1-5.2), p=0.04; sigmoid D2cc 6.8 Gy lower (2.2-11.4), p=0.005; bladder and HR-CTV D90 similar. No clinical difference at a median of 7 months.",
], read=[ab(41679999)], tags=AO)

SINGLE_CH = E("Luzhou, single-channel applicator (2011-2017)", "shielded single-channel vs Fletcher-type applicator", [
    "Randomised, preliminary analysis of the first 151 of 299 patients, stage IB2-IVA, chemoradiation then HDR brachytherapy.",
    "Li D, Wen E, Zhang Y, et al. Preliminary report of a single-channel applicator in high dose rate afterloading brachytherapy for cervical cancer. Cancer Sci 2018;109(12):3953-3961." + sp(PL("Preliminary report of a single-channel applicator in high dose rate afterloading brachytherapy for cervical cancer", "Li", 2018, pmid=30353607, doi="10.1111/cas.13845")) + ".",
    "2-year results (Fletcher vs single-channel): OS 80.3% vs 86.3%, PFS 77.5% vs 82.5%, locoregional failure-free survival 78.9% vs 83.8%; late grade 3-4 rectal 2.8% vs 2.5%, grade 3 bladder 2.8% vs 1.3%.",
], read=[ab(30353607)], tags=AO)

APPL_SMALL = E("Applicator dosimetry trials", "small randomised comparisons", [
    ("Manchester vs Fletcher-Suit-Delclos, 30 patients:", ["Bajwa HK, Talluri AK, Maqbool A, et al. Comparison of dose delivered to vagina using two different intracavitary brachytherapy applicators for carcinoma cervix. Brachytherapy 2022;21(2):151-157." + sp(PL("Comparison of dose delivered to vagina using two different intracavitary brachytherapy applicators for carcinoma cervix", "Bajwa", 2022, pmid=34756698, doi="10.1016/j.brachy.2021.09.004")) + ".", "Higher vaginal (PIBS point) doses with the Manchester applicator."]),
    ("Shielded Henschke vs Fletcher-Suit-Delclos, 20 patients:", ["Thirion P, Kelly C, Salib O, et al. A randomised comparison of two brachytherapy devices for the treatment of uterine cervical carcinoma. Radiother Oncol 2005;74(3):247-250." + sp(PL("A randomised comparison of two brachytherapy devices for the treatment of uterine cervical carcinoma", "Thirion", 2005, pmid=15763304, doi="10.1016/j.radonc.2004.10.018")) + ".", "Advantage for the shielded Henschke applicator at the ICRU 38 bladder and rectal points."]),
], read=[ab(34756698), ab(15763304)], tags=AO)

SPACER_BALLOON = E("PGIMER bladder-rectum spacer balloon", "spacer balloon vs vaginal gauze packing", [
    "Two randomised studies: crossover in 40 evaluable patients, then 80 patients in parallel groups.",
    "Rai B, Patel FD, Chakraborty S, et al. Bladder-rectum spacer balloon in high-dose-rate brachytherapy in cervix carcinoma. Int J Radiat Oncol Biol Phys 2013;85(5):e217-e222." + sp(PL("Bladder-rectum spacer balloon in high-dose-rate brachytherapy in cervix carcinoma", "Rai", 2013, pmid=23517809, doi="10.1016/j.ijrobp.2012.09.037")) + ".",
    "Part II: Rai B, Patel FD, Chakraborty S, et al. Bladder-Rectum Spacer Balloon versus Vaginal Gauze Packing in High Dose Rate Brachytherapy in Cervical Cancer: A Randomised Study. Clin Oncol (R Coll Radiol) 2015;27(12):713-719." + sp(PL("Bladder-Rectum Spacer Balloon versus Vaginal Gauze Packing in High Dose Rate Brachytherapy in Cervical Cancer: A Randomised Study. Part II", "Rai", 2015, pmid=26144319, doi="10.1016/j.clon.2015.06.014")) + ".",
    "Lower rectal D0.1cc, D1cc and D2cc with the balloon in the first study, bladder dose unchanged. In the second, variation of rectal D2cc between fractions 0.80 vs 1.16 Gy, p=0.04; other volumes no different.",
], read=[ab(23517809), ab(26144319)], tags=AO)

BRACHYGEL = E("BrachyGel", "hydrogel vs gauze vaginal packing", [
    "Randomised crossover, 20 patients having HDR brachytherapy.",
    "Romano KD, Petroni G, Ward K, et al. A randomized trial evaluating a novel hydrogel packing system compared to standard packing during image-guided high-dose rate brachytherapy boost for cervical cancer. Brachytherapy 2024;23(3):248-256." + sp(PL("A randomized trial evaluating a novel hydrogel packing system compared to standard packing during image-guided high-dose rate brachytherapy boost for cervical cancer", "Romano", 2024, pmid=38519352, doi="10.1016/j.brachy.2024.02.004")) + ".",
    "No clinically relevant difference in organ-at-risk or HR-CTV dose; discomfort similar; packing rated complete more often with the gel (79.0% vs 56.4%).",
], read=[ab(38519352)], tags=AO)

HA_SPACER = E("Chulalongkorn hyaluronate spacer", "rectocervical hyaluronate gel vs none, MRI-guided adaptive brachytherapy", [
    "Randomised, phase II, 26 patients analysed; underpowered.",
    "Suntiruamjairucksa J, Khorprasert C, Alisanant P, et al. Dosimetric and clinical outcomes of hyaluronic acid rectal spacer in MRI-guided adaptive brachytherapy for cervical Cancer: A phase II randomized controlled trial. Clin Transl Radiat Oncol 2027;62:101329 (online October 2026)." + sp(PL("Dosimetric and clinical outcomes of hyaluronic acid rectal spacer in MRI-guided adaptive brachytherapy for cervical Cancer", "Suntiruamjairucksa", 2026, pmid=43168964, doi="10.1016/j.ctro.2026.101329")) + ".",
    "Rectal D2cc per fraction 3.8 vs 4.1 Gy (difference -0.3 Gy, 95% CI -1.0 to 0.2), p=0.206; sigmoid D2cc higher with the gel (66.8 vs 62.8 Gy EQD2, p=0.044); no grade 3 or worse acute events.",
    "Conclusion: feasible, but no significant rectal sparing; routine use not supported.",
], read=[ab(43168964)], tags=["Randomised phase II", "Abstract only"])

# ---------------------------------------------------------------- anaesthesia, comfort
REMI = E("Sichuan, remimazolam", "remimazolam vs propofol sedation for three interstitial fractions", [
    "Randomised, 100 patients (91 per protocol).",
    "Wang Y, Yang H, Gu Q, et al. Repeated remimazolam sedation for interstitial brachytherapy in cervical cancer: a randomized controlled trial. Ann Med 2026;58(1):2740294." + sp(PL("Repeated remimazolam sedation for interstitial brachytherapy in cervical cancer: a randomized controlled trial", "Wang", 2026, pmid=42829852, doi="10.1080/07853890.2026.2740294")) + ".",
    "Adverse events in 17.8% vs 59.4% of sedations, RR 0.30 (95% CI 0.18-0.49), p&lt;0.001; respiratory depression 3.7% vs 26.1%, hypotension 8.2% vs 41.3%.",
], read=[ab(42829852)], tags=AO)

PCB = E("Hebei, paracervical block", "ultrasound-guided paracervical block vs none", [
    "Randomised, 80 patients.",
    "Rong Y, Yang Y, Zhang X, et al. Pain scores reduction with the use of ultrasound-guided paracervical nerve block in patients with cervical cancer undergoing intracavitary brachytherapy: A randomized controlled trial. PLoS One 2024;19(10):e0310238." + sp(PL("Pain scores reduction with the use of ultrasound-guided paracervical nerve block in patients with cervical cancer undergoing intracavitary brachytherapy", "Rong", 2024, pmid=39446820, doi="10.1371/journal.pone.0310238")) + ".",
    "Lower pain scores during treatment delivery and needle withdrawal, less movement, and higher satisfaction and willingness to continue with the block.",
], read=[ab(39446820)], tags=AO)

LIDO = E("Kaohsiung, topical lidocaine", "10% lidocaine spray vs placebo, crossover", [
    "Randomised, double sequence, 40 patients having HDR fractions without general anaesthesia.",
    "Chen HC, Leung SW, Wang CJ, et al. Local vaginal anesthesia during high-dose-rate intracavitary brachytherapy for cervical cancer. Int J Radiat Oncol Biol Phys 1998;42(3):541-544." + sp(PL("Local vaginal anesthesia during high-dose-rate intracavitary brachytherapy for cervical cancer", "Chen", 1998, pmid=9806512, doi="10.1016/s0360-3016(98)00243-0")) + ".",
    "Mean pain score (VAS) 49.9 vs 60.1, p&lt;0.001; no difference in side effects.",
], read=[ab(9806512)], tags=AO)

MEP = E("Chulabhorn, Bangkok", "benzodiazepine with meperidine vs with fentanyl", [
    "Randomised, double-blind, 40 patients (160 fractions).",
    "Thanthong S, Rojthamarat S, Worasawate W, et al. Comparison of efficacy of meperidine and fentanyl in terms of pain management and quality of life in patients with cervical cancer receiving intracavitary brachytherapy: a double-blind, randomized controlled trial. Support Care Cancer 2017;25(8):2531-2537." + sp(PL("Comparison of efficacy of meperidine and fentanyl in terms of pain management and quality of life in patients with cervical cancer receiving intracavitary brachytherapy", "Thanthong", 2017, pmid=28315010, doi="10.1007/s00520-017-3662-3")) + ".",
    "Pain was mild in both arms, with no significant difference in pain score or quality of life.",
], read=[ab(28315010)], tags=AO)

REFLEX = E("Ohio State, reflexology and aromatherapy", "foot reflexology plus aromatherapy vs standard care", [
    "Randomised, 41 women having intracavitary brachytherapy.",
    "Blackburn L, Hill C, Lindsey AL, et al. Effect of Foot Reflexology and Aromatherapy on Anxiety and Pain During Brachytherapy for Cervical Cancer. Oncol Nurs Forum 2021;48(3):265-276." + sp(PL("Effect of Foot Reflexology and Aromatherapy on Anxiety and Pain During Brachytherapy for Cervical Cancer", "Blackburn", 2021, pmid=33855996, doi="10.1188/21.ONF.265-276")) + ".",
    "Significantly less anxiety after reflexology only; pain scores equal or lower at each time point.",
], read=[ab(33855996)], tags=AO)

MISO = E("Indore, misoprostol", "sublingual misoprostol 400 mcg 3 hours before insertion vs none", [
    "Randomised, 36 patients, stage IIIB.",
    "Ali T, Palod S, Khan A, et al. Use of misoprostol before tandem application for intracavitary brachytherapy in patients of carcinoma cervix: An institution study. J Cancer Res Ther 2022;18(6):1569-1571." + sp(PL("Use of misoprostol before tandem application for intracavitary brachytherapy in patients of carcinoma cervix", "Ali", 2022, pmid=36412412, doi="10.4103/jcrt.JCRT_116_20")) + ".",
    "Easier identification of the os and tandem placement, and less bleeding, with misoprostol (no figures in the abstract).",
], read=[ab(36412412)], tags=AO)

# ---------------------------------------------------------------- IGABT: EMBRACE
EMB1 = E("EMBRACE-I (24 centres, 2008-2015)", "chemoradiation and MRI-guided adaptive brachytherapy", [
    "Prospective observational cohort, 1416 registered, 1341 analysed for disease and 1251 for morbidity; FIGO IB-IVA, or IVB limited to para-aortic nodes below L1-L2. EBRT 45-50 Gy at 1.8-2 Gy with weekly cisplatin 40 mg/m2, then MRI-based brachytherapy with GEC-ESTRO targets and an open, institutional dose prescription. Primary endpoints: local control and late morbidity.",
    "Potter R, Tanderup K, Schmid MP, et al. MRI-guided adaptive brachytherapy in locally advanced cervical cancer (EMBRACE-I): a multicentre prospective cohort study. Lancet Oncol 2021;22(4):538-547." + sp(PL("MRI-guided adaptive brachytherapy in locally advanced cervical cancer (EMBRACE-I): a multicentre prospective cohort study", "Potter", 2021, pmid=33794207, doi="10.1016/S1470-2045(20)30753-1")) + ".",
    "Median follow-up 51 months. Median HR-CTV 28 cm3, median D90 90 Gy EQD2 (IQR 85-94).",
    ("5-year results:", ["Local control 92% (95% CI 90-93).", "Grade 3-5 genitourinary 6.8% (5.4-8.6), gastrointestinal 8.5% (6.9-10.6), vaginal 5.7% (4.3-7.6), fistula 3.2% (2.2-4.5)."]),
    "Overall severe morbidity: 18.4% (16.0-21.2) at 5 years for any organ-related grade 3 or worse event and 26.6% (23.8-29.6) for all grade 3 or worse endpoints together; 13 treatment-related deaths. Vittrup AS, Kirchheiner K, Potter R, et al. Overall Severe Morbidity After Chemo-Radiation Therapy and Magnetic Resonance Imaging-Guided Adaptive Brachytherapy in Locally Advanced Cervical Cancer. Int J Radiat Oncol Biol Phys 2023;116(4):807-824." + sp(PL("Overall Severe Morbidity After Chemo-Radiation Therapy and Magnetic Resonance Imaging-Guided Adaptive Brachytherapy in Locally Advanced Cervical Cancer", "Vittrup", 2023, pmid=36641039, doi="10.1016/j.ijrobp.2023.01.002")) + ".",
    "Conclusion: effective and stable local control across all stages with limited severe morbidity per organ; proposed as a benchmark for practice and future studies.",
], read=[ab(33794207), ab(36641039)], tags=["Prospective cohort", "Abstract only"])

EMB_DM = E("EMBRACE-I: distant metastasis", "patterns and risk factors", [
    "Prospective cohort, 1318 patients, median follow-up 52 months.",
    "Knoth J, Nout RA, Potter R, et al. Distant Metastasis After Chemoradiation and Image Guided Adaptive Brachytherapy in Locally Advanced Cervical Cancer. Int J Radiat Oncol Biol Phys 2025;123(2):503-512." + sp(PL("Distant Metastasis After Chemoradiation and Image Guided Adaptive Brachytherapy in Locally Advanced Cervical Cancer", "Knoth", 2025, pmid=40354949, doi="10.1016/j.ijrobp.2025.04.037")) + ".",
    "5-year cumulative incidence 14%. Risk factors: non-squamous histology HR 1.89 (95% CI 1.30-2.75), pelvic nodes HR 1.56 (1.07-2.26), para-aortic nodes HR 3.15 (1.93-5.16), large target at brachytherapy HR 1.93 (1.21-3.08), fewer than 4 cycles of chemotherapy HR 1.52 (1.08-2.13).",
], read=[ab(40354949)], tags=["Prospective cohort", "Abstract only"])

EMB_RECT = E("EMBRACE-I: rectum", "dose-effect for late rectal morbidity", [
    "Prospective cohort, 960 patients, median follow-up 25.4 months. Mean rectal D2cc 62.8 Gy EQD2.",
    "Mazeron R, Fokdal LU, Kirchheiner K, et al. Dose-volume effect relationships for late rectal morbidity in patients treated with chemoradiation and MRI-guided adaptive brachytherapy for locally advanced cervical cancer. Radiother Oncol 2016;120(3):412-419." + sp(PL("Dose-volume effect relationships for late rectal morbidity in patients treated with chemoradiation and MRI-guided adaptive brachytherapy for locally advanced cervical cancer", "Mazeron", 2016, pmid=27396811, doi="10.1016/j.radonc.2016.06.006")) + ".",
    "A 10% risk of grade 2 or worse rectal morbidity corresponded to 69.5 Gy. D2cc of 75 Gy or more: 12.5% risk of fistula at 3 years vs 0-2.7% below; D2cc below 65 Gy halved the risk of proctitis.",
    "Conclusion: 65 Gy or less is associated with minor and less frequent, 75 Gy or more with major and more frequent rectal morbidity.",
], read=[ab(27396811)], tags=["Prospective cohort", "Abstract only"])

EMB_BLAD = E("EMBRACE-I: bladder", "dose-effect for fistula, bleeding and cystitis", [
    "Prospective cohort, 1153 patients without bladder infiltration, median follow-up 48 months.",
    "Spampinato S, Fokdal LU, Potter R, et al. Risk factors and dose-effects for bladder fistula, bleeding and cystitis after radiotherapy with imaged-guided adaptive brachytherapy for cervical cancer: An EMBRACE analysis. Radiother Oncol 2021;158:312-320." + sp(PL("Risk factors and dose-effects for bladder fistula, bleeding and cystitis after radiotherapy with imaged-guided adaptive brachytherapy for cervical cancer", "Spampinato", 2021, pmid=33545254, doi="10.1016/j.radonc.2021.01.019")) + ".",
    "Crude grade 2 or worse fistula 0.7%, bleeding 2.7%, cystitis 8.8%. Raising bladder D2cc from 75 to 80 Gy raised the 4-year estimate of grade 2 or worse cystitis from 8% to 13%. Baseline urinary symptoms and overweight also raised the risk.",
], read=[ab(33545254)], tags=["Prospective cohort", "Abstract only"])

EMB_APPL = E("EMBRACE-I: applicator type", "tandem-ring vs tandem-ovoids, and intracavitary vs intracavitary/interstitial", [
    "Prospective cohort, not randomised: 725 tandem-ring, 346 tandem-ovoids; 559 intracavitary, 512 combined intracavitary/interstitial; median follow-up 48 months.",
    "Serban M, Spampinato S, de Leeuw A, et al. Evaluation of brachytherapy applicators and their association with morbidity and local control in cervix cancer: An EMBRACE I analysis. Radiother Oncol 2025;210:110954." + sp(PL("Evaluation of brachytherapy applicators and their association with morbidity and local control in cervix cancer: An EMBRACE I analysis", "Serban", 2025, pmid=40449684, doi="10.1016/j.radonc.2025.110954")) + ".",
    "Local failure 7.3% with ovoids vs 6.6% with the ring. Morbidity risk higher with ovoids (HR above 1.3 for 14 of 16 grade 2 symptoms and 3 of 4 pooled grade 3 endpoints), partly explained by dose; centre practice may confound this. Interstitial needles did not raise morbidity.",
], read=[ab(40449684)], tags=["Prospective cohort", "Abstract only"])

EMB_DILAT = E("EMBRACE-I: vaginal dilation", "regular dilator use and/or sexual activity vs none or infrequent", [
    "Prospective cohort, 882 patients, median follow-up 60 months; 64% reported regular dilation.",
    "Kirchheiner K, Zaharie A, Smet S, et al. Association Between the Regular Use of Vaginal Dilators and/or Sexual Activity and Vaginal Morbidity in Locally Advanced Cervical Cancer Survivors: An EMBRACE-I Study Report. Int J Radiat Oncol Biol Phys 2025;121(2):452-464." + sp(PL("Association Between the Regular Use of Vaginal Dilators and/or Sexual Activity and Vaginal Morbidity in Locally Advanced Cervical Cancer Survivors", "Kirchheiner", 2025, pmid=39278418, doi="10.1016/j.ijrobp.2024.09.011")) + ".",
    "5-year risk of grade 2 or worse stenosis 23% vs 37%, p&lt;=0.001; adjusted HR 0.63, p=0.001. More grade 1 dryness (72% vs 67%) and bleeding (61% vs 34%).",
], read=[ab(39278418)], tags=["Prospective cohort", "Abstract only"])

EMB2_ACUTE = E("EMBRACE-II: acute toxicity", "IG-IMRT, weekly cisplatin and MRI-guided adaptive brachytherapy", [
    "Prospective interventional cohort, 1415 patients.",
    "Charnalia M, Spampinato S, Potter R, et al. Acute adverse events in locally advanced cervical cancer patients treated with image-guided intensity-modulated external beam radiotherapy and MRI guided adaptive brachytherapy: results from the EMBRACE-II study. Radiother Oncol 2026 (online 24 December):111913." + sp(PL("Acute adverse events in locally advanced cervical cancer patients treated with image-guided intensity-modulated external beam radiotherapy and MRI guided adaptive brachytherapy", "Charnalia", 2026, pmid=43240872, doi="10.1016/j.radonc.2026.111913")) + ".",
    "Organ-related acute events of grade 2 or worse 44.8%, grade 3 or worse 5.1%, grade 4 or worse 0.5%, grade 5 0.1%; 1% did not complete radiotherapy for medical reasons.",
    "Elective para-aortic irradiation: no more gastrointestinal events than pelvic fields, but more chemotherapy changes for haematological toxicity (15.6% vs 6.9%, p&lt;0.001). A para-aortic nodal boost gave more diarrhoea, cramping, proctitis and urgency.",
], read=[ab(43240872)], tags=["Prospective cohort", "Abstract only"])

EMB2_REAL = E("Aarhus, EMBRACE-II protocol in all patients (2015-2019)", "trial participants vs non-participants", [
    "Consecutive series, 209 of 215 patients completed treatment; 96 (46%) were in the EMBRACE studies.",
    "Lindegaard JC, Kirisits C, Schmid MP, et al. Impact of Patient Selection on Real-World Outcomes by Using the EMBRACE-II Treatment Protocol in Locally Advanced Cervical Cancer. Int J Radiat Oncol Biol Phys 2025;123(3):669-680." + sp(PL("Impact of Patient Selection on Real-World Outcomes by Using the EMBRACE-II Treatment Protocol in Locally Advanced Cervical Cancer", "Lindegaard", 2025, pmid=40460895, doi="10.1016/j.ijrobp.2025.05.068")) + ".",
    "5-year local control 89%, severe radiation side effects 7%. Dose aims were met in and out of the trial, but five cycles of cisplatin were completed by 69% vs 27%, p&lt;0.001.",
], read=[ab(40460895)], tags=["Retrospective series", "Abstract only"])

RETRO_ICIS = E("retroEMBRACE: interstitial needles", "combined intracavitary/interstitial vs intracavitary brachytherapy", [
    "Retrospective, multicentre, 610 patients (intracavitary 310, combined 300, by centre practice).",
    "Fokdal L, Sturdza A, Mazeron R, et al. Image guided adaptive brachytherapy with combined intracavitary and interstitial technique improves the therapeutic ratio in locally advanced cervical cancer: Analysis from the retroEMBRACE study. Radiother Oncol 2016;120(3):434-440." + sp(PL("Image guided adaptive brachytherapy with combined intracavitary and interstitial technique improves the therapeutic ratio in locally advanced cervical cancer", "Fokdal", 2016, pmid=27113795, doi="10.1016/j.radonc.2016.03.020")) + ".",
    "HR-CTV D90 92 vs 83 Gy, p&lt;0.01, organ doses unchanged. 3-year local control 10% higher with needles when the HR-CTV was 30 cm3 or more (p=0.02), no difference below 30 cm3 (p=0.50); late morbidity similar.",
], read=[ab(27113795)], tags=["Retrospective series", "Abstract only"])

MA_2D3D = E("2D vs 3D brachytherapy (Kim 2020)", "meta-analysis of comparative studies", [
    "Systematic review to April 2019; six studies, eight cohorts, mostly non-randomised.",
    "Kim YJ, Kang HC, Kim YS. Impact of intracavitary brachytherapy technique (2D versus 3D) on outcomes of cervical cancer: a systematic review and meta-analysis. Strahlenther Onkol 2020;196(11):973-982." + sp(PL("Impact of intracavitary brachytherapy technique (2D versus 3D) on outcomes of cervical cancer: a systematic review and meta-analysis", "Kim", 2020, pmid=32632466, doi="10.1007/s00066-020-01658-0")) + ".",
    "3D vs 2D: severe toxicity HR 0.54 (95% CI 0.37-0.77); locoregional recurrence-free survival HR 0.61 (0.40-0.93); PFS HR 0.75 (0.59-0.96); OS HR 0.65 (0.40-1.06).",
    "Conclusion: 3D brachytherapy might reduce severe toxicity and improve locoregional control and PFS.",
], read=[ab(32632466)], tags=["Meta-analysis", "Abstract only"])

MA_MRI = E("MRI-guided vs conventional or CT-guided brachytherapy (Zhang 2026)", "meta-analysis of retrospective cohorts", [
    "Search to October 2026; 12 retrospective comparative studies, 2129 patients. No randomised data.",
    "Zhang D, Fang Y, Zhang L. Comparative effectiveness and safety of magnetic resonance imaging-guided adaptive brachytherapy versus conventional brachytherapy in locally advanced cervical cancer: a systematic review and meta-analysis. Front Oncol 2026;16:1976143." + sp(PL("Comparative effectiveness and safety of magnetic resonance imaging-guided adaptive brachytherapy versus conventional brachytherapy in locally advanced cervical cancer", "Zhang", 2026, pmid=43141369, doi="10.3389/fonc.2026.1976143")) + ".",
    ("Results:", ["Against conventional, non-volumetric brachytherapy: OS HR 0.50 (95% CI 0.36-0.71), PFS/DFS HR 0.31 (0.20-0.50), pelvic control HR 0.19 (0.09-0.42).", "Against CT-guided brachytherapy: OS HR 0.59 (0.27-1.29), PFS/DFS HR 0.81 (0.43-1.51), late grade 3 or worse gastrointestinal toxicity RR 1.26 (0.72-2.22)."]),
    "Conclusion: better than historical techniques; no clear added clinical benefit of MRI over CT guidance has been shown.",
], read=[ab(43141369)], tags=["Meta-analysis", "Abstract only"])

MA_CTMRI = E("CT vs MRI planning (Wang 2020)", "meta-analysis of dose parameters", [
    "13 clinical studies. Wang X, Fan L, Yan W, et al. Comparison of accuracy and long-term prognosis between computed tomography-based and magnetic resonance imaging-based brachytherapy for cervical cancer: A meta-analysis. J Med Imaging Radiat Oncol 2020;64(1):151-162." + sp(PL("Comparison of accuracy and long-term prognosis between computed tomography-based and magnetic resonance imaging-based brachytherapy for cervical cancer: A meta-analysis", "Wang", 2020, pmid=31845539, doi="10.1111/1754-9485.12984")) + ".",
    "No difference in HR-CTV volume or D90; lower total D2cc to bladder, rectum and sigmoid with MRI.",
    "Conclusion: at least one MRI is needed to assess tumour extension and guide CT-based contouring.",
], read=[ab(31845539)], tags=["Meta-analysis", "Abstract only"])

MA_DOSE = E("Dose-effect meta-regressions", "HR-CTV and IR-CTV D90 vs local control", [
    ("Mazeron 2016, 13 series, 1299 patients:", ["90% local control at an HR-CTV D90 of 81.4 Gy (95% CI 78.3-83.8); 90 Gy corresponded to 95.0% (92.8-96.3).", "Mazeron R, Castelnau-Marchand P, Escande A, et al. Tumor dose-volume response in image-guided adaptive brachytherapy for cervical cancer: A meta-regression analysis. Brachytherapy 2016;15(5):537-542." + sp(PL("Tumor dose-volume response in image-guided adaptive brachytherapy for cervical cancer: A meta-regression analysis", "Mazeron", 2016, pmid=27371991, doi="10.1016/j.brachy.2016.05.009")) + "."]),
    ("Tang 2020, 33 studies, 2893 patients:", ["90% local control at 83.7 Gy (80.6-87.8); an IR-CTV D90 of 60 Gy corresponded to 86.1% (82.0-89.8).", "Tang X, Mu X, Zhao Z, et al. Dose-effect response in image-guided adaptive brachytherapy for cervical cancer: A systematic review and meta-regression analysis. Brachytherapy 2020;19(4):438-446." + sp(PL("Dose-effect response in image-guided adaptive brachytherapy for cervical cancer: A systematic review and meta-regression analysis", "Tang", 2020, pmid=32265118, doi="10.1016/j.brachy.2020.02.012")) + "."]),
    ("Li 2022, 19 studies, 3616 patients:", ["90% local control at 79.1 Gy (69.8-83.7); 85 Gy corresponded to 92.1% (90.2-95.3). No relation between organ D2cc and grade 3 toxicity at study level.", "Li F, Shi D, Bu M, et al. Four-Dimensional Image-Guided Adaptive Brachytherapy for Cervical Cancer: A Systematic Review and Meta-Regression Analysis. Front Oncol 2022;12:870570." + sp(PL("Four-Dimensional Image-Guided Adaptive Brachytherapy for Cervical Cancer: A Systematic Review and Meta-Regression Analysis", "Li", 2022, pmid=35860574, doi="10.3389/fonc.2022.870570")) + "."]),
], read=[ab(27371991), ab(32265118), ab(35860574)], tags=["Meta-analysis", "Abstract only"])

MA_SBRT = E("SCORE (da Silva 2025)", "SBRT boost instead of brachytherapy, meta-analysis", [
    "13 studies, 2012-2024, 6 to 55 patients each; patients who could not have brachytherapy.",
    "da Silva JL, de Miranda AVSS, Arruda GV, et al. Stereotactic body radiotherapy as an alternative to brachytherapy in cervical cancer (SCORE): A systematic review and meta-analysis. Crit Rev Oncol Hematol 2025;213:104789." + sp(PL("Stereotactic body radiotherapy as an alternative to brachytherapy in cervical cancer (SCORE): A systematic review and meta-analysis", "da Silva", 2025, pmid=40460923, doi="10.1016/j.critrevonc.2025.104789")) + ".",
    "Pooled local control 94% (95% CI 91-97), OS 56% (48-63), late grade 3 or worse gastrointestinal and genitourinary toxicity 2% each.",
    "Conclusion: an option for patients who cannot have brachytherapy; randomised trials are needed.",
], read=[ab(40460923)], tags=["Meta-analysis", "Abstract only"])

EMB_LF = E("EMBRACE-I: local failure", "risk factors and HR-CTV dose-response", [
    "Prospective cohort, 1318 patients, median follow-up 52 months; 98 local failures, 90% of them inside the brachytherapy target volumes.",
    "Schmid MP, Lindegaard JC, Mahantshetty U, et al. Risk Factors for Local Failure Following Chemoradiation and Magnetic Resonance Image-Guided Brachytherapy in Locally Advanced Cervical Cancer: Results From the EMBRACE-I Study. J Clin Oncol 2023;41(10):1933-1942." + sp(PL("Risk Factors for Local Failure Following Chemoradiation and Magnetic Resonance Image-Guided Brachytherapy in Locally Advanced Cervical Cancer", "Schmid", 2023, pmid=36599120, doi="10.1200/JCO.22.01096")) + ".",
    "HR-CTV D90 of 85 Gy gave 3-year local control of 95% (95% CI 94-97) in squamous and 86% (81-90) in adeno- or adenosquamous carcinoma.",
    "Independent factors: histology, HR-CTV D90, tumour size, HR-CTV above 45 cm3, overall treatment time, necrosis on MRI, corpus infiltration, mesorectal infiltration.",
    "Of 81 patients with persistent disease 3 months after treatment, 60 reached local control by 6-9 months without further treatment.",
    "Conclusion: supports the GEC-ESTRO/ICRU 89 target concept and dose prescription.",
], read=[ab(36599120)], tags=["Prospective cohort", "Abstract only"])

RETRO = E("retroEMBRACE (12 centres)", "image-guided brachytherapy outcome, and dose, volume and time effects", [
    "Retrospective, 731 patients, mean HR-CTV D90 87 Gy, 77.4% with chemotherapy, median follow-up 43 months.",
    "Sturdza A, Potter R, Fokdal LU, et al. Image guided brachytherapy in locally advanced cervical cancer: Improved pelvic control and survival in RetroEMBRACE, a multicenter cohort study. Radiother Oncol 2016;120(3):428-433." + sp(PL("Image guided brachytherapy in locally advanced cervical cancer: Improved pelvic control and survival in RetroEMBRACE", "Sturdza", 2016, pmid=27134181, doi="10.1016/j.radonc.2016.03.011")) + ".",
    "3- and 5-year local control 91%/89%, pelvic control 87%/84%, OS 74%/65%; 5-year local control 98% in stage IB, 91% IIB, 75% IIIB. 5-year grade 3-5 morbidity: bladder 5%, gastrointestinal 7%, vagina 5%.",
    ("Dose-effect in 488 patients, 43 local failures:", ["Local failure fell with HR-CTV D90 (HR 0.967 per Gy), and rose with volume (1.017 per cm3) and overall treatment time (1.023 per day).", "85 Gy or more in 7 weeks: 3-year local control above 94% for a 20 cm3, 93% for a 30 cm3 and 86% for a 70 cm3 HR-CTV. One extra week needs 5 Gy more; 10 cm3 more volume needs 5 Gy more.", "Tanderup K, Fokdal LU, Sturdza A, et al. Effect of tumor dose, volume and overall treatment time on local control after radiochemotherapy including MRI guided brachytherapy of locally advanced cervical cancer. Radiother Oncol 2016;120(3):441-446." + sp(PL("Effect of tumor dose, volume and overall treatment time on local control after radiochemotherapy including MRI guided brachytherapy of locally advanced cervical cancer", "Tanderup", 2016, pmid=27350396, doi="10.1016/j.radonc.2016.05.014")) + "."]),
], read=[ab(27134181), ab(27350396)], tags=["Retrospective series", "Abstract only"])

EMB_VAG = E("EMBRACE: vagina", "dose-effect for vaginal stenosis", [
    "Prospective cohort, 630 patients, median follow-up 24 months; 2-year grade 2 or worse stenosis 21%.",
    "Kirchheiner K, Nout RA, Lindegaard JC, et al. Dose-effect relationship and risk factors for vaginal stenosis after definitive radio(chemo)therapy with image-guided brachytherapy for locally advanced cervical cancer in the EMBRACE study. Radiother Oncol 2016;118(1):160-166." + sp(PL("Dose-effect relationship and risk factors for vaginal stenosis after definitive radio(chemo)therapy with image-guided brachytherapy for locally advanced cervical cancer in the EMBRACE study", "Kirchheiner", 2016, pmid=26780997, doi="10.1016/j.radonc.2015.12.025")) + ".",
    "Risk 20% at a recto-vaginal reference point dose of 65 Gy, 27% at 75 Gy, 34% at 85 Gy. Vaginal extension HR 2.26, p&lt;=0.001; EBRT above 45 Gy/25 HR 1.77, p=0.056.",
    "Conclusion: keep EBRT at 45 Gy/25 and aim for 65 Gy EQD2 or less at the recto-vaginal point.",
], read=[ab(26780997)], tags=["Prospective cohort", "Abstract only"])

EMB_BOWEL = E("EMBRACE: bowel", "physician- and patient-reported late morbidity", [
    "Prospective cohort, 1176 patients.",
    "Jensen NBK, Potter R, Kirchheiner K, et al. Bowel morbidity following radiochemotherapy and image-guided adaptive brachytherapy for cervical cancer: Physician- and patient reported outcome from the EMBRACE study. Radiother Oncol 2018;127(3):431-439." + sp(PL("Bowel morbidity following radiochemotherapy and image-guided adaptive brachytherapy for cervical cancer", "Jensen", 2018, pmid=29880222, doi="10.1016/j.radonc.2018.05.016")) + ".",
    "Grade 3-4 bowel morbidity 5.0% at 3 and 5.9% at 5 years (stenosis, stricture or fistula 2.0% and 2.6%); grade 1-2 prevalence 28-33%. Difficulty controlling the bowel rose from 11% to 26% by 3 months and worsened with time.",
], read=[ab(29880222)], tags=["Prospective cohort", "Abstract only"])

EMB_NODE = E("EMBRACE-I: nodal failure", "patterns, and effect of elective para-aortic irradiation", [
    "Prospective cohort, 1338 patients, 52% node-positive, median follow-up 34 months.",
    "Nomden CN, Potter R, de Leeuw AAC, et al. Nodal failure after chemo-radiation and MRI guided brachytherapy in cervical cancer: Patterns of failure in the EMBRACE study cohort. Radiother Oncol 2019;134:185-190." + sp(PL("Nodal failure after chemo-radiation and MRI guided brachytherapy in cervical cancer: Patterns of failure in the EMBRACE study cohort", "Nomden", 2019, pmid=31005214, doi="10.1016/j.radonc.2019.02.007")) + ".",
    "Peters M, de Leeuw AAC, Nomden CN, et al. Risk factors for nodal failure after radiochemotherapy and image guided brachytherapy in locally advanced cervical cancer: An EMBRACE analysis. Radiother Oncol 2021;163:150-158." + sp(PL("Risk factors for nodal failure after radiochemotherapy and image guided brachytherapy in locally advanced cervical cancer: An EMBRACE analysis", "Peters", 2021, pmid=34480958, doi="10.1016/j.radonc.2021.08.020")) + ".",
    "Nodal failure in 11% (7% node-negative, 16% node-positive); 68% of these involved the para-aortic region. Elective para-aortic irradiation (not randomised) was associated with fewer para-aortic failures: HR 0.53 (95% CI 0.28-1.00) overall, HR 0.38 (0.17-0.86) with pelvic nodes.",
], read=[ab(31005214), ab(34480958)], tags=["Prospective cohort", "Abstract only"])

EMB_URET = E("EMBRACE studies: ureter", "risk of ureteral stricture", [
    "Prospective cohorts, 1860 patients, median follow-up 34 months.",
    "Fokdal L, Tanderup K, Potter R, et al. Risk Factors for Ureteral Stricture After Radiochemotherapy Including Image Guided Adaptive Brachytherapy in Cervical Cancer: Results From the EMBRACE Studies. Int J Radiat Oncol Biol Phys 2019;103(4):887-894." + sp(PL("Risk Factors for Ureteral Stricture After Radiochemotherapy Including Image Guided Adaptive Brachytherapy in Cervical Cancer", "Fokdal", 2019, pmid=30419309, doi="10.1016/j.ijrobp.2018.11.006")) + ".",
    "Grade 3-4 stricture 1.7% at 3 and 2.1% at 5 years; 5-year risk 1.0% for T1 and T2, 4.8% for T3-4 without and 11.5% with hydronephrosis at diagnosis, the only independent risk factor. Dose and applicator were not.",
], read=[ab(30419309)], tags=["Prospective cohort", "Abstract only"])

SAPPORO = E("Sapporo (1984-1997)", "HDR vs LDR intracavitary therapy", [
    "Randomised by month of birth (quasi-randomised), 132 patients, stage II or IIIB, same external beam dose; LDR to HDR dose factor 0.588.",
    "Hareyama M, Sakata K, Oouchi A, et al. High-dose-rate versus low-dose-rate intracavitary therapy for carcinoma of the uterine cervix: a randomized trial. Cancer 2002;94(1):117-124." + sp(PL("High-dose-rate versus low-dose-rate intracavitary therapy for carcinoma of the uterine cervix: a randomized trial", "Hareyama", 2002, pmid=11815967, doi="10.1002/cncr.10207")) + ".",
    "5-year results (HDR vs LDR): disease-specific survival stage II 69% vs 87%, stage III 51% vs 60%; pelvic recurrence-free survival stage II 89% vs 100%, stage III 73% vs 70%; grade 3-5 complications 10% vs 13%. No significant differences.",
    "Conclusion: comparable, although stage II survival looked better with LDR.",
], read=[ab(11815967)], tags=AO)

OSAKA = E("Osaka University (1975-1983)", "HDR cobalt-60 vs LDR caesium-137", [
    "Randomised, 430 patients, stage I-III (HDR 259, LDR 171).",
    "Teshima T, Inoue T, Ikeda H, et al. High-dose rate and low-dose rate intracavitary therapy for carcinoma of the uterine cervix. Final results of Osaka University Hospital. Cancer 1993;72(8):2409-2414." + sp(PL("High-dose rate and low-dose rate intracavitary therapy for carcinoma of the uterine cervix. Final results of Osaka University Hospital", "Teshima", 1993, pmid=8402457)) + ".",
    "5-year cause-specific survival (HDR vs LDR): stage I 85% vs 93%, stage II 73% vs 78%, stage III 53% vs 47%, not significant. Moderate to severe complications 10% vs 4%, p=0.023.",
    "Conclusion: equal survival, more complications with HDR.",
], read=[ab(8402457)], tags=AO)

PDR_HDR = E("AIIMS Delhi, PDR vs HDR (2010-2012)", "pulsed-dose-rate vs high-dose-rate intracavitary radiotherapy", [
    "Randomised, 37 patients, stage IIB-IIIB squamous. HDR 7 Gy x3 weekly vs PDR 27 Gy in hourly 70 cGy pulses over 39 hours, after external beam.",
    "Kumar P, Sharma DN, Kumar S, et al. Pulsed-dose-rate vs. high-dose-rate intracavitary radiotherapy for locally advanced carcinoma of cervix: A prospective randomized study. Brachytherapy 2016;15(3):327-332." + sp(PL("Pulsed-dose-rate vs. high-dose-rate intracavitary radiotherapy for locally advanced carcinoma of cervix: A prospective randomized study", "Kumar", 2016, pmid=26996595, doi="10.1016/j.brachy.2016.02.006")) + ".",
    "Median follow-up 34 (HDR) and 29 months (PDR). HDR vs PDR: grade 3 or worse late rectal toxicity 10.5% vs 0%, p=0.49; 4-year DFS 67.1% vs 71.8%, p=0.195; OS 77% vs 75%, p=0.322.",
    "Conclusion: fewer late events with PDR, not significant; very small trial.",
], read=[ab(26996595)], tags=AO)

MA_DR = E("Later HDR vs LDR meta-analyses", "Viani 2009 (randomised trials) and Lee 2015 (all studies)", [
    ("Viani 2009, five randomised trials, 2065 patients:", ["No difference in mortality (p=0.52), local recurrence (p=0.68) or late rectal (p=0.7), bladder (p=0.95) and small bowel (p=0.06) complications.", "Viani GA, Manta GB, Stefano EJ, et al. Brachytherapy for cervix cancer: low-dose rate or high-dose rate brachytherapy - a meta-analysis of clinical trials. J Exp Clin Cancer Res 2009;28(1):47." + sp(PL("Brachytherapy for cervix cancer: low-dose rate or high-dose rate brachytherapy - a meta-analysis of clinical trials", "Viani", 2009, pmid=19344527, doi="10.1186/1756-9966-28-47")) + "."]),
    ("Lee 2015, three randomised trials and 12 retrospective studies, 18,937 patients:", ["Odds ratio 5-year OS 1.14 (95% CI 0.92-1.40), pelvic recurrence 0.95 (0.76-1.19), rectal complications 0.76 (0.51-1.15), bladder 0.91 (0.61-1.33).", "Lee KK, Lee JY, Nam JM, et al. High-dose-rate vs. low-dose-rate intracavitary brachytherapy for carcinoma of the uterine cervix: Systematic review and meta-analysis. Brachytherapy 2015;14(4):449-457." + sp(PL("High-dose-rate vs. low-dose-rate intracavitary brachytherapy for carcinoma of the uterine cervix: Systematic review and meta-analysis", "Lee", 2015, pmid=25906951, doi="10.1016/j.brachy.2015.02.390")) + "."]),
    "US practice: HDR use in the National Cancer Database rose from 50.2% (2003) to 83.9% (2011) with similar survival, HR 0.93 (95% CI 0.83-1.03), 10,564 patients. Patankar SS, Tergas AI, Deutsch I, et al. High versus low-dose rate brachytherapy for cervical cancer. Gynecol Oncol 2015;136(3):534-541." + sp(PL("High versus low-dose rate brachytherapy for cervical cancer", "Patankar", 2015, pmid=25575481, doi="10.1016/j.ygyno.2014.12.038")) + ".",
], read=[ab(19344527), ab(25906951), ab(25575481)], tags=["Meta-analysis", "Abstract only"])

# ---------------------------------------------------------------- second session: guideline boxes, further entries and boxes
from cervix_common import T, M
import cervix_e_guidelines as _g

G_ESGO = G("top", "ESGO/ESTRO/ESP 2023: brachytherapy", [_g.r_bt, _g.r_btdose, _g.r_time, _g.r_adjH], _g.ESGO_SRC)
G_ASTRO = G("top", "ASTRO 2020: brachytherapy", [_g.k4a, _g.k4b, _g.k5a, _g.k5b, _g.k5c], _g.ASTRO_SRC)
PEG = T("China, PEG hydrogel spacer (2022-2025)", "rectal hydrogel spacer vs none before image-guided brachytherapy", 40876576, "Wang Y, Zhang X, Wang F, et al.",
    "Dosimetric and Clinical Effects of Polyethylene Glycol Gel in Radical Concurrent Chemoradiation Therapy for Cervical Cancer: A Phase 3 Prospective Multicenter Randomized Controlled Trial", "Int J Radiat Oncol Biol Phys 2026;124(2):349-358", "10.1016/j.ijrobp.2025.08.045", [
    "Randomised, phase III, nine centres, 94 patients analysed (45 vs 49), 10 mL hydrogel after 45-50.4 Gy, then CT- or MRI-based HDR 6 Gy x5 or 7 Gy x4. Primary endpoint: cumulative rectal D2cc.",
    "Rectal D2cc 64.2 vs 69.8 Gy, p&lt;0.001; other organs unchanged. Acute rectal injury 55.6% vs 46.9% and chronic 9.5% vs 16.7%, not significant. One rectovaginal fistula (2.2%) in the hydrogel arm; more constipation.",
    "Conclusion: lower rectal dose, no proven clinical benefit yet."])

STRAAT = M("Applicator and needles: target dose and organ sparing", "meta-analyses", [
    ("Straathof 2026, 34 studies", 41444098, "Interstitial needles went with about 4 Gy more HR-CTV D90, with no change in organ dose; tandem and ring did better than tandem and ovoids."),
    ("Hande 2022, point A vs volume-based planning, 24 studies, 5488 patients", 35259419, "3-year DFS 67% vs 79% (P = .001), local control 86% vs 92% (P = .01); OS 72% vs 79%, P = .12; no difference in late severe toxicity. Not randomised."),
], tags=["Meta-analysis"])

BOXES = [
    (P, None, None, "", [G_ESGO, G_ASTRO]),
    (P, "after:European_Society_for_Therapeutic_Radiation_Oncology_(ESTRO)", "Image-guided adaptive brachytherapy: outcome, dose-effect and technique",
     "No randomised trial has compared MRI-guided adaptive with conventional brachytherapy; the evidence is the EMBRACE cohorts and meta-analyses of comparative series.",
     [EMB1, EMB_LF, EMB_NODE, EMB_DM, EMB2_ACUTE, EMB2_REAL, RETRO, STIC, MA_2D3D, MA_MRI, MA_CTMRI, MA_DOSE, STRAAT, PET_CT]),
    (P, "after:Interstitial_brachytherapy", "Interstitial needles, applicators, guidance and spacers", "", [RETRO_ICIS, EMB_APPL, TAUS, RING_OVOID, SINGLE_CH, APPL_SMALL, PEG, HA_SPACER, SPACER_BALLOON, BRACHYGEL]),
    (P, "after:LDR", "LDR and other dose rates and sources", "", [IGR_LDR, PGI_MDR, CF252]),
    (P, "after:Clinical_Comparison", "HDR vs LDR or PDR: further randomised trials and meta-analyses", "", [TATA_LDR, CHULA, OSAKA, SAPPORO, PDR_HDR, MA_DR]),
    (P, "after:Clinical_Evidence", "HDR fractionation, timing and drugs given with brachytherapy", "", [IAEA, PGI_9, GHOSH, CHIANGMAI, NAM, CO60_7V6, SHORT_BT, CIS_BT, HYPER]),
    (P, "after:Dose_limits", "Dose-effect relationships for organs at risk (EMBRACE)", "", [EMB_RECT, EMB_BLAD, EMB_VAG, EMB_BOWEL, EMB_URET, EMB_DILAT]),
    (P, "after:Acute_complications", "Anaesthesia and comfort during brachytherapy", "", [REMI, PCB, LIDO, MEP, REFLEX, MISO]),
    (P, "after:Miscellaneous", "Brachytherapy compared with surgery or stereotactic boost", "", [CETINA, SUNDFOR, HUNGARY, MA_SBRT]),
]
NAMES = {P: ["EMBRACE-I", "EMBRACE-II", "retroEMBRACE", "STIC", "Tata HDR vs LDR", "Chulalongkorn HDR vs LDR", "Osaka", "Sapporo", "PDR vs HDR (Delhi)", "IAEA 2x2 fractionation", "PGIMER 9 Gy x2", "Cetina (brachytherapy vs surgery)", "PEG hydrogel spacer", "hyaluronate spacer", "SCORE", "interstitial hyperthermia (Warsaw)"]}
UNREADABLE = ["IAEA HDR fractionation trial: news report of the 2017 ASTRO presentation only, no journal paper found"]
NO_RESULTS = ["EMBRACE-II (NCT03617133): disease outcome not reported yet, acute toxicity only"]
ORIGINAL_ERRORS = []
