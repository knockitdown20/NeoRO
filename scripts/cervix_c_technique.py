"""Cervix chapter, topic C: external beam technique, fields, nodes, PET, protons, para-aortic disease.

Session 25 December 2026. PubMed records read this session (abstracts unless a PMC full text is linked).
"""
from neoro_lib import E, G, HTML, a, wiki
from cervix_common import PL, GR, refs, sp, T, Q, M

RT = "Cervix/Radiation_Technique"
LA = "Cervix/Locally_Advanced"
OV = "Cervix/Overview"
PRO = "Cervix/Protons"
PAR = "Cervix/Para-aortic_Recurrence"
MA = ["Meta-analysis"]
P2 = ["Randomised phase II"]

def GRP(name, comparison, studies, tags=(), last=()):
    """Several small studies in one entry. studies: (label, pmid, authors, title, cite, doi, [lines])."""
    from cervix_common import PMIDS, TITLES
    items, read = [], []
    for lab, pmid, au, ti, cite, doi, lines in studies:
        PMIDS.add(str(pmid))
        ti = (TITLES.get(str(pmid)) or ti).rstrip(".")
        items.append((f"<b>{lab}</b>:", list(lines) + [f"{au} {ti}. {cite}" + sp(PL(ti, au.split()[0], cite.split(";")[0][-4:], pmid=pmid, doi=doi)) + "."]))
        read.append((f"{lab.split(' (')[0]} abstract", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"))
    return E(name, comparison, items + list(last), read=read, tags=list(tags) + ["Abstract only"])


RAI = T("PGIMER Chandigarh (Rai 2024)", "image-guided IMRT vs 3D-conformal RT with weekly cisplatin", 39209678, "Rai B, Dey T, Ballari N, et al.",
    "Three-dimensional conformal radiotherapy versus image-guided intensity-modulated radiotherapy in locally advanced cervical cancer: a phase III randomised trial", "Clin Oncol (R Coll Radiol) 2024;36(11):728-737", "10.1016/j.clon.2024.08.004", [
    "Randomised, phase III, 200 screened, 173 analysed (89 3D, 84 IMRT), FIGO 2009 II-IIIB squamous, node-negative. 46 Gy in 23 fractions with weekly cisplatin, patient-specific ITV margins for IMRT, then brachytherapy.",
    "Acute dermatitis, genitourinary and gastrointestinal toxicity significantly lower with IMRT; local, pelvic and distant control comparable (no figures in the abstract).",
    "Conclusion: image-guided IMRT reduces acute toxicity without loss of control."])
BMD = T("China, bone-marrow-sparing IMRT and bone density (Huang 2025)", "pelvic bone marrow constraint vs none", 39074565, "Huang J, Gao J, Zhang F, et al.",
    "Pelvic bone marrow sparing intensity modulated radiation therapy reduces bone mineral density loss in cervical cancer", "Int J Radiat Oncol Biol Phys 2025;121(1):107-117", "10.1016/j.ijrobp.2024.07.2314", [
    "Randomised, 176 analysed (90 vs 86), stage IB2-IIIC, not operated; median follow-up 12 months.",
    "Loss of bone mineral density at last follow-up 43% vs 53%; lumbar or pelvic fractures 7.8% vs 12.8% (no p value in the abstract)."])
HYPOCX = E("HYPOCx-iRex (Siriraj, Bangkok)", "44 Gy in 20 fractions vs 45 Gy in 25 fractions, with weekly cisplatin and image-guided brachytherapy", [
    "Randomised, phase II, single centre, 40 patients (21 vs 19), locally advanced disease.",
    "Early results: Dankulchai P, Prasartseree T, Sittiwong W, et al. Clin Oncol (R Coll Radiol) 2025;46:103907. " + PL("HYPOCx-iRex: early results of 44 Gy/20 fractions vs 45 Gy/25 fractions hypofractionated chemoradiation in cervical cancer", "Dankulchai", 2025, pmid=40897075, doi="10.1016/j.clon.2025.103907") + ". 2-year results, pooled with 28 non-randomised EMBRACE-II patients: Prasartseree T, Dankulchai P, Sittiwong W, et al. Brachytherapy 2026;25(6):1016-1031. " + PL("Hypofractionated 44 Gy in 20 fractions versus conventional chemoradiation in cervical cancer: 2-year results of the randomized HYPOCx-iRex trial with an exploratory pooled analysis of a single-institute EMBRACE-II cohort", "Prasartseree", 2026, pmid=42823295, doi="10.1016/j.brachy.2026.08.004") + ".",
    ("Results (hypofractionated vs conventional):", ["Median overall treatment time 39 vs 46-47 days, p&lt;0.001.", "Pooled 2-year locoregional control 95.2% vs 77.5%, HR 0.43, p=0.260; OS 100% vs 76.8%, HR 0.22, p=0.107.", "2-year late gastrointestinal toxicity grade 2 or worse 23.8% vs 10.8%, p=0.168; grade 3 or worse 19.1% vs 5.3%, p=0.066."]),
    "Conclusion: shorter and cheaper with similar control, but the higher late bowel toxicity is clinically meaningful; the authors want tighter brachytherapy and dose constraints before clinical use.",
], read=[("early results abstract", "https://pubmed.ncbi.nlm.nih.gov/40897075/"), ("2-year abstract", "https://pubmed.ncbi.nlm.nih.gov/42823295/")], tags=["Randomised phase II", "Abstract only"])
SOET = T("Prophylactic para-aortic irradiation (Soetomo 2025)", "meta-analysis of randomised trials", 40849724, "Soetomo CT, Gunawan MFB, De Liyis BG, et al.",
    "Impact of prophylactic para-aortic nodal irradiation in cervical cancer: a meta-analysis of randomised controlled trials", "Asian Pac J Cancer Prev 2025;26(8):3075-3084", "10.31557/APJCP.2025.26.8.3075", [
    "Six randomised trials, 1028 patients (508 extended field, 520 pelvic field), no para-aortic involvement.",
    "Para-aortic metastasis OR 0.23 (95% CI 0.12-0.44); OS HR 0.97 (0.82-1.16). More gastrointestinal, not urological or gynaecological, complications.",
    "Conclusion: fewer para-aortic failures, no survival benefit."], tags=MA)
CANNES = T("CANNES (Czech Republic, Italy, 2026)", "expert ultrasound vs PET-CT vs diffusion-weighted MRI for pelvic nodes before surgery", 42178785, "Fruhauf F, Fischerova D, Moro F, et al.",
    "Diagnostic accuracy of ultrasound versus PET/CT and diffusion-weighted MRI for preoperative pelvic lymph node staging in cervical cancer (CANNES)", "Ultrasound Obstet Gynecol 2026;67(6):836-851", "10.1002/uog.70241", [
    "Prospective, multicentre, paired diagnostic study, 120 analysed, stage IA1 with LVSI to IIIC2.",
    "Accuracy for macrometastasis 85.8% (ultrasound), 84.2% (PET-CT), 86.1% (diffusion MRI); sensitivity 79.3%, 75.9% and 70.8%; specificity 87.9%, 86.8% and 90.5%.",
    "Conclusion: ultrasound was not inferior in expert hands."], tags=["Prospective cohort"])
SIB_FT = T("Fudan, full-thickness stromal invasion (2019-2024)", "postoperative chemoradiation with a simultaneous integrated boost to 58.8 Gy vs 50.4 Gy", 40971156, "Liu S, Fang C, Wu X, et al.",
    "Chemoradiotherapy With or Without Simultaneous Integrated Boost for Cervical Cancer With Full-Thickness Stromal Invasion: A Phase 3 Randomized Clinical Trial", "JAMA Netw Open 2025;8(9):e2532501", "10.1001/jamanetworkopen.2025.32501", [
    "Randomised, phase III, single centre, 466 patients (233 per arm), FIGO 2018 IB-IIA and IIIC with full or outer full-thickness stromal invasion after radical hysterectomy. 28 fractions with cisplatin 40 mg/m2 weekly; boost 58.8 Gy in the same 28 fractions.",
    "Median follow-up 33 months. 3-year PFS 84.6% vs 76.8%; HR 0.64 (95% CI 0.42-0.99), p=0.04. Toxicity comparable.",
    "Conclusion: the integrated boost improved PFS without more toxicity."])

PR = "Cervix/Protons"
PA = "Cervix/Para-aortic_Recurrence"
STG = "Cervix/Staging"
KROG0701 = Q(35751421, "KROG 07-01 (Korea, 2006-2011)", "extended-field vs pelvic RT, with chemoradiation, para-aortic nodes negative on PET-CT", [
    "Randomised, phase II, multicentre; the 2022 report covers 288 patients.",
    "5-year para-aortic recurrence-free survival 97.6% vs 87.2%, significant; DFS 78% vs 70%, p=0.066. The DFS gain was limited to a group defined by the hypoxia marker CA9.",
    "First report (2016, 116 patients, median follow-up 69.2 months): in CA9-positive tumours 5-year para-aortic control 100% vs 81.7%, p=0.007, DFS 78.6% vs 71.3%, p=0.353."], tags=["Randomised phase II"], also=[27102843])
EFRT_MA = M("Extended-field RT: meta-analyses", "no para-aortic involvement", [
    ("Cochrane review (Thamronganantasakul 2018), five trials", 30362204, ["Extended field vs pelvic RT, both without chemotherapy: death HR 0.67 (95% CI 0.48-0.94), one trial; para-aortic recurrence RR 0.36 (0.18-0.70).", "Pelvic chemoradiation vs extended-field RT: death HR 0.50 (0.39-0.64) in favour of pelvic chemoradiation.", "Extended-field vs pelvic chemoradiation, 74 patients: death HR 0.37 (0.14-0.96), very low certainty."]),
    ("Sapienza 2017, four randomised trials, 1000 patients", 27908530, "Para-aortic failure HR 0.35 (0.19-0.64); other distant metastasis HR 0.69 (0.50-0.96); cancer death OR 0.68 (0.45-1.01)."),
    ("Bukkems 2022, three cohorts with chemoradiation, 1113 patients", 35669003, "DFS adjusted HR 0.87 (0.79-0.97); non-randomised data."),
], tags=["Meta-analysis"])
EFRT_RCT = M("Extended-field IMRT: smaller trials", "", [
    ("Luo 2021, randomised phase II, 129 patients, several positive pelvic nodes after surgery", 35116266, "Extended-field vs pelvic IMRT with cisplatin, follow-up about 61 months: 5-year survival 75.9% with the extended field, not different from pelvic IMRT; toxicity similar."),
    ("Daga 2022, 50 patients, stage III", 36149164, "Similar response at 12 months; grade 3 diarrhoea 20% vs 12%."),
])
BMS_RCT = M("Bone marrow-sparing IMRT: randomised trials", "with weekly cisplatin", [
    ("INTERTECC phase II/III, PET-guided (Williamson 2022), 101 patients", 34419564, "Closed early. Acute grade 3 or worse neutropenia 19% vs 54% in randomised patients, p=0.048; cisplatin delivery, PFS and OS not different."),
    ("Li 2024, 242 patients", 38594678, "Grade 3 or worse haematological toxicity 16.5% vs 65.3%, neutropenia 10.7% vs 43.8%, both p&lt;0.001; marrow V40 under 25% was the useful limit."),
    ("Wang 2023, SPECT-defined marrow, 192 patients", 37043337, "Grade 3 or worse haematological toxicity 32.3% vs 53.1%, p&lt;0.01; five cisplatin cycles in 88.5% vs 75%, p=0.02; 2-year PFS and OS not different."),
    ("Huang 2020, 164 patients", 32727497, "Grade 2 or worse haematological toxicity 50.0% vs 69.5%, p=0.02."),
    ("Kapoor 2022, vs 3D conformal RT, 80 patients", 36412399, "Grade 2 or worse neutropenia 15% vs 42.5%, p&lt;0.001."),
])
BMS_MA = M("Bone marrow sparing: meta-analyses", "", [
    ("Miszczyk 2024, 17 randomised trials, 1297 patients", 38946805, "Grade 3 or worse haematological events OR 0.39 (95% CI 0.28-0.55); fewer interruptions of chemotherapy; too few data on survival."),
    ("Zhou 2021, 65 publications", 34718055, "Grade 3 or worse haematological toxicity OR 0.42 (0.28-0.63), no increase in bowel or urinary toxicity."),
], tags=["Meta-analysis"])
PARCER = Q(36270474, "PARCER (India), later analyses", "postoperative image-guided IMRT vs 3D conformal RT", [
    "Further analyses of the randomised phase III trial (300 patients).",
    "Time-weighted toxicity: bowel HR 0.59 (95% CI 0.38-0.92), any late toxicity HR 0.72 (0.52-0.99) in favour of IMRT, although the usual 3-year incidence of grade 1 or worse events did not differ in this analysis.",
    "Patterns of relapse: distant 15%, pelvic 8%; 9 of 19 relapses lay inside the older contouring guideline and 12 of 19 inside the 2021 NRG/RTOG guideline.",
    "Dose and toxicity model (283 patients): bowel V30 and V40 predicted grade 2 or worse diarrhoea."], also=[35157993, 41698508])
IMRT_POST = M("Postoperative or definitive IMRT vs 3D conformal RT: smaller randomised trials", "", [
    ("Ni 2017, postoperative, cervix and endometrium, 183 patients", 28355688, "Grade 2-3 bowel reactions 13% vs 24%, p=0.048; better quality of life after treatment."),
    ("Yu 2015, stage IIA-IIIB, 72 patients", 26189253, "Grade 3 diarrhoea 5.6% vs 30.6%; survival not different."),
])
HYPO_IRAN = Q(38244105, "Hypofractionated vs standard chemoradiation (Maddah Safaei 2024)", "interim result after half the planned accrual", [
    "Randomised, phase II, non-inferiority, 59 patients (30 vs 29), FIGO IIA-IIIC.",
    "Complete clinical response at 3 months 65.5% (hypofractionated) vs 66.7%; non-inferiority not shown. Acute grade 3 or worse bowel toxicity 27.6% vs 6.7%, p=0.032.",
    "Conclusion: the trial continues with IMRT because of the bowel toxicity."], tags=["Randomised phase II", "Early results only"])
CTV_NRG = M("Contouring guidelines", "target volumes", [
    ("NRG/RTOG 2021, postoperative pelvic IMRT", 32905846, "Consensus of 13 contour sets: agreement substantial for the common iliac region (kappa 0.64), moderate for external iliac, para-aortic, internal iliac and vaginal cuff, fair for presacral and obturator regions. The updated atlas follows from it."),
    ("EANM/SNMMI 2021, PET-CT for external beam planning", 33275178, "Endorsed by ESTRO; mostly stage IB3-IVA and IVB treated for cure."),
], tags=["Guideline"])
OTT_MA = Q(43005054, "Overall treatment time (Ruan 2026)", "meta-analysis, definitive RT or chemoradiation", [
    "19 studies, 15,859 patients.", "Prolonged vs shorter time: OS HR 1.61 (95% CI 1.30-1.99); over 56 days vs up to 56 days, HR 1.16 (1.04-1.31); pelvic failure HR 1.80 (1.26-2.56).",
    "Conclusion: supports finishing within 56 days."], tags=["Meta-analysis"])
ACCEL = M("Shorter schedules", "randomised", [
    ("Gupta 2023, brachytherapy interdigitated with external RT, 102 patients", 37898849, "Treatment time 46 vs 60 days; 2-year locoregional control 84.3% vs 72.5%, p=0.148."),
    ("Vias 2021, accelerated chemoradiation, 90 patients", 34528557, "Response similar; more acute toxicity."),
])
CIRC = M("Morning vs evening RT: further randomised trials", "", [
    ("Wang 2022, multicentre", 36457490, "Response 93.5% (morning) vs 96.3%; more bowel reactions in the morning, more marrow suppression in the evening."),
    ("Chang 2016, 67 patients", 27615005, "Response similar; severe haematological toxicity higher in the evening, diarrhoea numerically higher in the morning."),
])
FRACT = Q(33622908, "Pelvic insufficiency fracture after RT (Chung 2021)", "meta-analysis", ["15 cohort studies, 3633 patients.", "Prevalence 14% (95% CI 10-19%); 17% where MRI was used; higher with age."], tags=["Meta-analysis"])
VAG = M("Vaginal toxicity after chemoradiation", "prevention and frequency", [
    ("Martins 2021, randomised, 195 women", 34112100, "Topical oestrogen, topical testosterone, lubricant or dilators for a year: vaginal volume fell by 25% on average with no difference between arms; stenosis did not worsen only in dilator users."),
    ("Raj 2024, meta-analysis, 24 studies", 39629092, "Overall vaginal toxicity 39% (95% CI 21-56%); stenosis most common, median 61.5%."),
    ("Ramalho 2026, topical oestrogen, randomised pilot, 60 patients", 42468465, "No histological benefit."),
    ("Koohachaiskun 2026, estriol-lactobacilli vs moisturiser, randomised, 34 women", 42836699, "Better vaginal maturation and less dryness at 4 weeks."),
])
PET_RCT = M("PET-CT before chemoradiation: randomised trials", "", [
    ("Elit 2018 (PET-CT vs CT, 171 patients)", 30646153, "Stopped early for slow accrual. More extensive chemoradiation or palliation 39.3% vs 25.0%, OR 2.05 (95% CI 0.96-4.37), not significant."),
    ("Lin 2015, enlarged pelvic nodes on MRI, 129 patients, long-term", 25936817, "PET found extrapelvic metastasis in 7 patients; OS, DFS and freedom from extrapelvic metastasis not different."),
])
UPSTAGE = Q(34969533, "Upstaging by para-aortic node dissection (Thelissen 2022)", "meta-analysis", ["16 studies, 1530 patients without suspicious para-aortic nodes on imaging.", "Nodes found in 12% (95% CI 10-15%) after a negative PET or PET-CT, 11% after negative MRI or CT, and 21% (17-26%) when pelvic nodes were positive."], tags=["Meta-analysis"])

# ---- para-aortic and oligometastatic recurrence
PA_SAL = M("Isolated para-aortic recurrence", "retrospective series", [
    ("Kubota 2019 (Japan), 50 patients", 31878944, "3-year OS 47.0% overall: chemoradiation 85.7%, surgery 66.7%, chemotherapy 48.8%, RT alone 41.3%, supportive care 0%. 3-year local control 100%, 100%, 33.6% and 55.5%."),
    ("Cho 2019 (Korea), 67 patients", 31474588, "After curative RT. 3-year OS 60.8% for isolated para-aortic recurrence, 42.1% with other nodes, 7.7% with organ metastasis; better when free of disease for 12 months or more."),
    ("Kobayashi 2019 (Japan), 41 patients", 31471420, "Up to five recurrences after pelvic RT: local RT gave better local control than chemotherapy, OS not different."),
], tags=["Retrospective"])
SBRT_PA = M("SBRT for recurrent or oligometastatic cervical cancer", "retrospective, multicentre", [
    ("KROG 14-11 (Korea), 85 patients, 100 lesions", 26254414, "2- and 5-year local control 82.5% and 78.8%; OS 57.5% and 32.9%; control lower after previous RT to the same site."),
    ("MITO-RT2/RAD (Italy), 83 patients, 125 lesions", 35193941, "Median 35 Gy in 5 fractions; complete response 58.4% of lesions, clinical benefit 94.4%; late toxicity in 4.8%."),
    ("Lee 2026 (Korea), 83 patients, 114 courses", 41783374, "Local control 60.8%; 2-year PFS 14.5%, OS 62.9%; progression mostly outside the treated field."),
    ("Onal 2020 (Turkey), 29 gynaecological patients, 21 cervix", 32273293, "1- and 2-year local control 84% and 84%, 2-year OS 62%."),
    ("Gao 2023 (China), 1-3 metastases, 56 patients", 36229079, "RT, surgery or ablation: 3-year local control 93.5% or higher; better with lesions up to 15 mm."),
], tags=["Retrospective"])
OLIGO = M("How often is a recurrence limited?", "and what centres do", [
    ("Bartl 2025, 139 patients after chemoradiation", 40350705, "38.8% had a distant recurrence, 40.7% of these oligometastatic; survival after recurrence was better in that group."),
    ("EMBRACE survey 2021, 22 centres", 33144247, "77.3% recommended stereotactic RT for oligometastases; all treated the pelvis in newly diagnosed oligometastatic disease."),
    ("Corrigan 2022, long-term survivors, 48 patients", 34974906, "Survival beyond 5 years after definitive RT of a recurrence or oligometastasis is possible; 11 had cervical cancer."),
], tags=["Retrospective"])
PA_LINK = HTML("after:SBRT", "<p>Re-irradiation of the pelvis and central recurrence are on " + wiki("Reirradiation/Pelvis", "Reirradiation: pelvis") + "; pelvic RT in stage IVB on " + wiki("Palliation/Pelvic", "Palliation: pelvic") + "; systemic therapy on " + wiki("Cervix/Recurrent_and_Metastatic", "Cervix: recurrent and metastatic disease") + ".</p>")

# ---- protons and carbon ions
PT_REV = Q(42600706, "PTCOG gynaecological subcommittee (2026)", "scoping review of particle therapy", ["41 publications, 1976-2025; 63.4% from Japan, 65.8% cohort studies or case series, 29.3% phase I or II trials.", "Carbon ions were used most. The authors call for treatment in networks and adequately powered prospective studies. No randomised trial of protons or carbon ions in cervical cancer was found by December 2026."], tags=["Systematic review"])
PT_CLIN = M("Proton therapy: clinical series", "mostly after hysterectomy", [
    ("Russo 2025, phase II, node-positive uterus or cervix, 21 patients (6 cervix)", 40089072, "45 Gy (RBE), 17 of 21 extended-field; median follow-up 60.6 months. Grade 3 bowel toxicity 14% acute and 4.7% late; no grade 3 urinary toxicity; quality of life better at 5 years than at baseline."),
    ("Brown 2026, protons vs VMAT, 155 patients (49 vs 106)", 41187862, "Retrospective. Grade 2 or worse acute non-haematological toxicity 27% vs 43%, OR 0.36 (95% CI 0.15-0.86); bowel 10% vs 25%, OR 0.26 (0.08-0.85)."),
    ("Berlin 2023, whole pelvis, 23 patients (10 cervix)", 37003073, "Median follow-up 4.8 years: 5-year local control 95.2%, regional control 90.9%, OS 91.3%."),
    ("APROVE, phase II, 25 patients", 36624483, "Postoperative. No grade 3 or worse toxicity; global health back to normal values at 2 years."),
], tags=["Not randomised"])
CARBON = M("Carbon-ion therapy (Japan)", "", [
    ("Murata 2025, prospective registry, adenocarcinoma, 42 patients", 39424081, "Stage IIB-IVA, median follow-up 24 months: 2-year OS 97.5%, local control 80.9%, DFS 64.3%; three grade 3 events."),
    ("DECISION 2023, phase Ib, with durvalumab, three patients", 37445743, "74.4 Gy (RBE) in 20 fractions with weekly cisplatin: feasible."),
    ("Nakano 2006, hypoxia study, 49 patients", 16609033, "Hypoxic vs well-oxygenated tumours: 4-year DFS 37% vs 21%, local control 58% vs 54%; no dependence on oxygenation was seen."),
], tags=["Not randomised"])
PT_DOS = Q(38845139, "Bone marrow with protons vs IMRT (Wark 2024)", "matched pairs, postoperative", ["50 patients (25 per group), cervix or endometrium.", "Low dose to the pelvic marrow and haematological toxicity were lower with protons; sacral insufficiency fractures were similar to IMRT series."], tags=["Not randomised"])

# ---- FIGO 2018 staging
FIGO_TAB = HTML("after:Current_staging", "<h4>FIGO 2018 (current)</h4><p>Main changes from the 2009 system above: imaging and pathology may be used to assign the stage; horizontal spread no longer counts for IA; IB has three size groups; positive nodes make stage IIIC.</p><table class=\"wikitable\"><tr><th>Stage</th><th>Extent</th></tr>"
  + "".join(f"<tr><td>{a_}</td><td>{b_}</td></tr>" for a_, b_ in [
    ("IA1", "Microscopic, stromal invasion up to 3 mm"), ("IA2", "Microscopic, more than 3 mm and up to 5 mm"),
    ("IB1", "Invasion deeper than IA, up to 2 cm"), ("IB2", "More than 2 cm, up to 4 cm"), ("IB3", "More than 4 cm"),
    ("IIA1", "Upper two thirds of the vagina, no parametrial invasion, up to 4 cm"), ("IIA2", "As IIA1, more than 4 cm"), ("IIB", "Parametrial invasion, not to the pelvic wall"),
    ("IIIA", "Lower third of the vagina, not the pelvic wall"), ("IIIB", "Pelvic wall, hydronephrosis or a non-functioning kidney"),
    ("IIIC1", "Pelvic nodes only, whatever the tumour size (add r for imaging, p for pathology)"), ("IIIC2", "Para-aortic nodes (r or p)"),
    ("IVA", "Bladder or rectal mucosa (biopsy proven; bullous oedema alone does not count) or adjacent pelvic organs"), ("IVB", "Distant organs")])
  + "</table><p>Micrometastases count as IIIC; isolated tumour cells are recorded but do not change the stage. Lymphovascular invasion does not change the stage. In doubt, the lower stage is given.</p>"
  + "<p>From: Bhatla N, Aoki D, Sharma DN, Sankaranarayanan R. Cancer of the cervix uteri: 2021 update. Int J Gynaecol Obstet 2021;155(Suppl 1):28-44 " + sp(PL("Cancer of the cervix uteri: 2021 update", "Bhatla", 2021, pmid=34669203, doi="10.1002/ijgo.13865")).strip() + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9298213/", "full text (PMC)") + ".</p>")
STG_VAL = M("FIGO 2018: survival and validation", "", [
    ("National Cancer Database (Wright 2019), 62,212 women", 31188324, "5-year survival: IB1 91.6%, IB2 83.3%, IB3 76.1%, IIIA 40.7%, IIIB 41.4%, IIIC1 60.8%, IIIC2 37.5%."),
    ("Han 2024, meta-analysis, 25 studies, 82,954 patients", 39411135, "18-37% of FIGO 2009 IB-IIA and 32-52% of IIB-IIIB moved to IIIC. IIIC1 did better than IIIA and IIIB and worse than IB1 and IB2."),
    ("Zhang 2024, meta-analysis, 10 studies", 37950594, "OS of IIIC1 vs IIIA HR 0.62 (95% CI 0.41-0.93), vs IIIB HR 0.56 (0.44-0.71); IIIC2 no better than IIIA or IIIB."),
    ("Denmark (Mohamud 2022), 4461 patients", 35346512, "41.4% changed stage; better separation in stages I and IV, wide variation within IIIC."),
    ("Grigsby 2020 (single centre, USA), 1282 patients", 32248993, "53% moved to a higher stage, mostly for nodes on imaging. 5-year PFS stage I 87%, stage II 71%."),
    ("Raut 2020, 632 patients after chemoradiation", 32681859, "3-year DFS: IIB 84%, IIIB 77%, IIIC1 74%, IIIC2 61%, IVA 61%; tumour volume mattered."),
    ("SEER (Matsuo 2019), 20,642 women", 30389105, "Cancer death IB2 vs IB1 HR 1.98 (1.62-2.41); survival in IIIC1 depends on the T stage."),
])

BOXES = [
    (RT, "after:Overall_treatment_time", "Overall treatment time and shorter schedules", "", [OTT_MA, ACCEL]),
    (RT, "after:Target_Volume_Delineation", "Contouring guidelines since 2020", "", [CTV_NRG]),
    (RT, "after:Image_Guided_IMRT", "IMRT and bone marrow sparing: further randomised trials and meta-analyses", "", [PARCER, RAI, SIB_FT, IMRT_POST, BMS_RCT, BMS_MA, BMD]),
    (RT, "after:Para-aortic_Lymph_Nodes", "Prophylactic extended-field radiotherapy", "Details and further trials are on the " + wiki("Cervix/Locally_Advanced", "Locally advanced") + " page.", [EFRT_RCT]),
    (RT, "after:Dose", "Hypofractionated external beam radiotherapy", "", [HYPOCX, HYPO_IRAN]),
    (RT, "after:Circadian_variation", "Time of day", "", [CIRC]),
    (RT, "after:Brachytherapy", "Late effects of pelvic RT", "", [VAG, FRACT]),
    (LA, "after:Para-aortic_node_RT", "Prophylactic extended-field radiotherapy", "", [KROG0701, SOET, EFRT_MA]),
    (LA, "after:PET_Staging", "PET-CT and surgical upstaging", "", [PET_RCT, UPSTAGE]),
    (OV, "after:Use_of_PET_in_staging", "Imaging of nodes before treatment", "Randomised PET trials are on the " + wiki("Cervix/Locally_Advanced", "Locally advanced") + " page.", [CANNES]),
    (PR, "after:Clinical", "Proton and carbon-ion therapy: clinical results", "No randomised trial was found.", [PT_REV, PT_CLIN, CARBON]),
    (PR, "after:Dosimetric", "Bone marrow", "", [PT_DOS]),
    (PA, "after:Fractionated_Radiation", "Isolated para-aortic recurrence: newer series", "No randomised trial was found; all data are retrospective.", [PA_SAL]),
    (PA, None, None, "", [PA_LINK]),
    (PA, "after:SBRT", "SBRT and oligometastatic recurrence", "", [SBRT_PA, OLIGO]),
    (STG, "after:Current_staging", "How well does FIGO 2018 separate patients?", "", [STG_VAL]),
    (STG, None, None, "", [FIGO_TAB]),
]
NAMES = {
    RT: ["PARCER later analyses", "bone marrow-sparing trials (INTERTECC and others)", "Fudan integrated boost", "HYPOCx-iRex", "treatment-time meta-analysis", "NRG/RTOG 2021 contouring", "circadian trials", "vaginal toxicity trials"],
    LA: ["KROG 07-01", "extended-field meta-analyses", "PET-CT randomised trials"],
    OV: ["CANNES nodal imaging study"],
    PR: ["proton and carbon-ion clinical series", "PTCOG 2026 review"],
    PA: ["para-aortic salvage series", "SBRT series (KROG 14-11, MITO-RT2)"],
    STG: ["FIGO 2018 staging table", "FIGO 2018 validation studies"],
}
UNREADABLE = []
NO_RESULTS = ["POHIM-P3 (postoperative hypofractionated vs conventional IMRT with cisplatin, Korea): protocol only", "Two randomised trials of prophylactic para-aortic RT in pelvic node-positive disease (Shinghal, BMJ Open 2024; PROPARA, Trials 2026): protocols only"]
ORIGINAL_ERRORS = ["Para-aortic Recurrence: the first study (Hague 2009) is a series of gastrointestinal cancers re-irradiated in the abdomen, not cervical cancer", "Staging: the page still gives FIGO 2009 and AJCC 7th edition as current"]
