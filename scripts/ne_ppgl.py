"""Paraganglioma page: radiosurgery meta-analyses and multicentre series for head and neck paraganglioma;
metastatic phaeochromocytoma/paraganglioma (trials, radionuclides, EBRT, guidelines, staging).
Sources read 25 December 2026; audit notes in /home/claude/work/notes/ne_ppgl.md. Merged by gen_neuroendocrine.py."""
from neoro_lib import E, S, G, HTML, a, wiki
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Paraganglioma"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
REVIEW = ("Endocrine Connections review 2026 (PMC)", PMC + "PMC13427976/")
SEC = "Read in a review only"
RCP = "https://www.rcpath.org/asset/E1AB6201%2D2171%2D4BA1%2DA057F0B1B8C9008C"
ESMO = "https://iris.unibs.it/bitstream/11379/534098/2/Adrenocortical%20carcinomas%20and%20malignant%20phaeochromocytomas-ESMO%20EURACAN.pdf"
NAN = "https://ncf.net/_files/ugd/7b0ae8_7c8945351c8d49cf8a315eb2b4744e7c.pdf"

# ---------------------------------------------------------------- metastatic disease
RADIONUC = S("after:Treatment", "Metastatic phaeochromocytoma and paraganglioma: radionuclide therapy and external beam RT", [
    E("High-specific-activity 131I-MIBG (Pryma 2019)", "single arm; advanced phaeochromocytoma or paraganglioma", [
        "81 screened, 68 given at least one therapeutic dose of about 18.5 GBq. Primary endpoint: antihypertensive drug use cut by at least 50% for at least 6 months.",
        "Pryma DA, Chin BB, Noto RB, et al. J Nucl Med 2019;60(5):623-630." + sp(PL("Efficacy and Safety of High-Specific-Activity 131I-MIBG Therapy in Patients with Advanced Pheochromocytoma or Paraganglioma", "Pryma", 2019, doi="10.2967/jnumed.118.217463")),
        "Primary endpoint met in 17 of 68 (25%; 95% CI 16-37%). Partial response or stable disease as best response in 59 of 64 evaluable patients (92%).",
        "Median OS 36.7 months (95% CI 29.9-49.1). Common side effects: nausea, myelosuppression, fatigue; no drug-related acute hypertensive events.",
        "Availability: a 2026 review says commercial production was halted after early 2024.",
    ], read=[("J Nucl Med", "https://jnm.snmjournals.org/content/60/5/623"), REVIEW], tags=[SA2]),
    E("NIH 177Lu-DOTATATE trial (Lin 2025)", "single arm; progressive metastatic disease, with SDHx variants or apparently sporadic", [
        "Phase II, interim analysis; four cycles of 7.4 GBq, every 8 weeks; 36 evaluable patients (18 SDHx, 18 sporadic). Primary endpoint: 6-month PFS. J Clin Oncol 2025." + sp(PL("Phase II Study of 177Lu-DOTATATE for Progressive Metastatic Pheochromocytomas and Paragangliomas: Interim Analysis of Efficacy, Safety, and Biomarkers", "Lin", 2025, doi="10.1200/JCO-25-00791")),
        "6-month PFS 86.1% (95% CI 75.5-98.2): 72.0% with SDHx variants vs 100% sporadic (p=0.009). Median PFS 19.9 months (12.9 vs 24.3; p=0.162); median OS 51.7 months.",
        "Partial response in 10 of 36 (27.8%).",
        "Grade 3 or worse treatment-related events 69%, mostly lymphopenia; catecholamine release syndrome of grade 3 or worse 17%; no treatment-related death.",
    ], read=[("ASCO Post", "https://ascopost.com/news/august-2025/lu-177-dotatate-in-progressive-metastatic-pheochromocytomas-and-paragangliomas/")], tags=[SA2, "Interim analysis", "Journal report read"]),
    E("Meta-analysis of peptide receptor radionuclide therapy (Marretta 2023)", "177Lu- or 90Y-labelled somatostatin analogues", [
        "12 studies, 213 patients (149 given 177Lu, 64 given 90Y).",
        "Marretta AL, et al. J Clin Med 2023;12(4):1494." + sp(PL("Response to Peptide Receptor Radionuclide Therapy in Pheocromocytomas and Paragangliomas: A Systematic Review and Meta-Analysis", "Marretta", 2023, pmid=36836029, doi="10.3390/jcm12041494")),
        "Pooled disease control 81% (95% CI 74-87%): 83% (75-88%) with 177Lu and 76% (56-89%) with 90Y. The paper's discussion prints a different figure, 84% (77-89%).",
        "Haematological toxicity was described as manageable. The pooled objective response is only in the supplement and was not read.",
    ], read=[("PMC full text", PMC + "PMC9964778")], tags=[META]),
    E("Mayo Clinic (Breen 2018)", "EBRT or stereotactic RT for malignant or unresectable disease", [
        "41 patients, 107 treated sites (30 lesions with curative and 77 with palliative intent). Median dose 40 Gy (range 6.5-70).",
        "Breen W, Bancos I, Young WF Jr, et al. Adv Radiat Oncol 2018;3(1):25-29 (online 2017)." + sp(PL("External beam radiation therapy for advanced/unresectable malignant paraganglioma and pheochromocytoma", "Breen", 2018, doi="10.1016/j.adro.2017.11.002")),
        "Symptoms improved in 94% of symptomatic lesions. 5-year local control 81% for all lesions.",
        "Local control by biologically effective dose (alpha/beta 10): 91% at 53 Gy or more vs 62% below 53 Gy (p=0.001).",
        "No acute toxicity of grade 3 or worse and no hypertensive crises; two patients had a late event of grade 3 or worse.",
        "Conclusion: EBRT is useful, and a higher dose went with better local control.",
    ], read=[("PMC full text", PMC + "PMC5856976")], tags=[RETRO]),
], intro="No randomised trial of external beam RT or of radionuclide therapy was found for metastatic disease. NeoRO keeps these entries here because the book has no page of its own for phaeochromocytoma.")

SYSTEMIC = S("after:Treatment", "Metastatic phaeochromocytoma and paraganglioma: systemic therapy", [
    E("FIRSTMAPPP (Europe; NCT01371201)", "sunitinib vs placebo; progressive metastatic disease", [
        "Randomised, double-blind, phase II, 2011-2019, 14 centres in four countries; 78 patients (39 vs 39). Sunitinib 37.5 mg daily. Primary endpoint: 12-month PFS on central review. 32% had germline SDHx variants. The abstract calls it the first randomised trial in this disease.",
        "Lancet 2024." + sp(PL("Sunitinib for metastatic progressive phaeochromocytomas and paragangliomas: results from FIRSTMAPPP, an academic, multicentre, international, randomised, placebo-controlled, double-blind, phase 2 trial", "Baudin", 2024, pmid=38402886)),
        "12-month PFS 36% (14 of 39; 90% CI 23-50) vs 19% (7 of 39; 90% CI 11-31). Primary endpoint met.",
        "Grade 3-4 asthenia 18% vs 3%, hypertension 13% vs 10%. Three deaths with sunitinib, one of them (rectal bleeding) judged drug-related; two with placebo.",
        "Conclusion: sunitinib has the highest level of evidence for anti-tumour efficacy in this setting.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/38402886/")], tags=[RP2, ABS]),
    E("LITESPARK-015 (NCT04924075)", "belzutifan 120 mg daily; advanced disease", [
        "72 patients, no control arm. Median follow-up 30.2 months.",
        "Jimenez C, et al. N Engl J Med 2025;393(20):2012-2022." + sp(PL("Belzutifan for Advanced Pheochromocytoma or Paraganglioma", "Jimenez", 2025, pmid=41124218, doi="10.1056/NEJMoa2504964")),
        "Confirmed objective response 26% (95% CI 17-38%); disease control 85% (74-92%). Median response duration 20.4 months.",
        "Median PFS 22.3 months (95% CI 13.8 to not reached); 24-month OS 76%. Antihypertensive dose halved for 6 months or more in 19 of 60 (32%).",
        "Grade 3 anaemia 22%; treatment-related serious events 11%. Approved by the US FDA from the age of 12 years.",
    ], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/41124218/"), REVIEW], tags=[SA2, ABS]),
    E("NATALIE (MD Anderson, USA; NCT02302833)", "cabozantinib 60 mg daily; unresectable, progressive metastatic disease", [
        "Single arm, 2015-2021; 17 enrolled, 16 evaluable for response. Median follow-up 25 months.",
        "Jimenez C, et al. Lancet Oncol 2024." + sp(PL("Cabozantinib in patients with unresectable and progressive metastatic phaeochromocytoma or paraganglioma (the Natalie Trial): a single-arm, phase 2 trial", "Jimenez", 2024)),
        "Objective response 4 of 16 (25.0%; 95% CI 7.3-52.4%). Median PFS 16.6 months (8.1-34.9); median OS 24.9 months (23.6 to not reached).",
        "Grade 3 events in 6 of 17 (35%); dose reduced in 15 of 17; no grade 4 events or treatment-related deaths.",
    ], read=[("ASCO Post", "https://ascopost.com/news/april-2024/cabozantinib-in-metastatic-pheochromocytomas-or-paragangliomas")], tags=[SA2]),
], intro="One randomised trial in metastatic disease has been reported (FIRSTMAPPP). A randomised phase II trial of temozolomide with or without olaparib (A021804, NCT04394858) is listed as active and not recruiting. PRESCRIPT, a trial of phenoxybenzamine vs doxazosin, concerned blood pressure control at surgery, not tumour control.")

GL_NANETS = G("after:Treatment", "Metastatic or unresectable phaeochromocytoma and paraganglioma: NANETS 2021", [
    ("Bone metastases:", "External beam RT is one of the listed tumour-directed options. RT alone or after surgery may give rapid pain relief.", "No grade printed"),
    ("Alpha-blockade during RT:", "Evidence on whether it is needed is conflicting.", "No grade printed"),
    ("131I-MIBG:", "A 123I-MIBG scan is required to select patients.", "Significant majority"),
    ("131I-MIBG activity:", "Low-dose schedule typically about 74 MBq/kg for 4 cycles, 3 months apart; high-dose typically about 296 MBq/kg for 1-2 cycles. High-dose treatment acts faster but is more toxic.", "No grade printed"),
    ("Chemotherapy:", "Consider first for bulky disease; also for symptomatic or rapidly progressive disease.", "Significant majority (bulky); consensus (symptomatic or rapid)"),
    ("Tyrosine kinase inhibitors:", "A possible option in metastatic disease.", "Consensus"),
], "From: Fishbein L, Del Rivero J, Else T, et al. Pancreas 2021;50(4):469-493" + sp("(" + PL("The North American Neuroendocrine Tumor Society Consensus Guidelines for Surveillance and Management of Metastatic and/or Unresectable Pheochromocytoma and Paraganglioma", "Fishbein", 2021, doi="10.1097/MPA.0000000000001792") + ").") + " Read in " + a(NAN, "the copy at ncf.net") + ". The text available was cut short, so the sections on somatostatin-analogue radionuclide therapy were not read. The guideline predates FIRSTMAPPP and the belzutifan trial. Summarised in NeoRO's words.")

GL_ESMO = G("after:Treatment", "Malignant phaeochromocytoma and paraganglioma: ESMO-EURACAN 2020", [
    ("External beam RT:", "Named only as one of several local therapies; no graded recommendation was found.", ""),
    ("Radionuclide therapy:", "131I-MIBG can be considered first when all lesions take up MIBG and disease is unresectable and progressive, or of high tumour burden. Radiolabelled somatostatin analogues may be similarly effective, on limited data.", "MIBG [III, A]; somatostatin analogues [V, B]"),
    ("Chemotherapy:", "Case by case for symptoms, high tumour burden or progression; may be first line when there is no significant tracer uptake.", "[IV, B]"),
    ("Adjuvant treatment:", "No established indication.", "No grade printed"),
], "From: Adrenocortical carcinomas and malignant phaeochromocytomas: ESMO-EURACAN Clinical Practice Guidelines. Ann Oncol 2020" + sp("(" + PL("Adrenocortical carcinomas and malignant phaeochromocytomas: ESMO-EURACAN Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Fassnacht", 2020, pmid=32861807) + ").") + " Read in " + a(ESMO, "the University of Brescia repository") + ". Summarised in NeoRO's words.")

GL_AAES = G("after:Treatment", "Surgery for phaeochromocytoma and paraganglioma: AAES 2022", [
    ("Before resection:", "Selective or non-selective alpha-blockade.", "Strong, moderate-quality evidence"),
    ("Metastatic disease:", "The primary tumour may be resected to improve OS.", "Weak, low-quality evidence"),
], "From: Yip L, Duh QY, Wachtel H, et al. JAMA Surg 2022;157(10):870-877" + sp("(" + PL("American Association of Endocrine Surgeons Guidelines for Adrenalectomy: Executive Summary", "Yip", 2022, pmid=35976622, doi="10.1001/jamasurg.2022.3544") + ",") + " " + a(PMC + "PMC9386598", "PMC") + "). Executive summary only; it has no radiotherapy recommendation. Summarised in NeoRO's words.")

STAGING = HTML("after:Clinical_characteristics",
    "<h4>TNM staging of phaeochromocytoma and sympathetic paraganglioma</h4>"
    '<table class="wikitable"><caption>UICC TNM, 9th edition, as printed by the Royal College of Pathologists</caption>'
    "<tr><th>Category or stage</th><th>Definition</th></tr>"
    "<tr><td>T1</td><td>Phaeochromocytoma under 5 cm, no extra-adrenal invasion</td></tr>"
    "<tr><td>T2</td><td>Phaeochromocytoma 5 cm or more without extra-adrenal invasion, or sympathetic paraganglioma of any size without local invasion</td></tr>"
    "<tr><td>T3</td><td>Any size, invading adjoining tissues or adjacent organs</td></tr>"
    "<tr><td>N1</td><td>Regional node metastasis</td></tr>"
    "<tr><td>M1a / M1b / M1c</td><td>Bone only / distant sites other than bone / bone and other sites</td></tr>"
    "<tr><td>Stage I / II</td><td>T1 N0 M0 / T2 N0 M0</td></tr>"
    "<tr><td>Stage III</td><td>T1-2 N1 M0, or T3 with any N, M0</td></tr>"
    "<tr><td>Stage IV</td><td>Any T, any N, M1</td></tr></table>"
    "<p>The table covers phaeochromocytoma and sympathetic paraganglioma; the appendix gives no stage grouping for head and neck (parasympathetic) paraganglioma.</p>"
    '<p class="src">Read at: ' + a(RCP, "Royal College of Pathologists staging appendix") + "</p>")

# ---------------------------------------------------------------- head and neck
SERIES = S("after:Stereotactic_Radiosurgery", "Largest multicentre radiosurgery series", [
    E("Eight-centre Gamma Knife study (Sheehan 2012)", "radiosurgery for glomus tumours", [
        "132 patients, 134 procedures; 51 had earlier resection and 6 earlier fractionated RT. Median margin dose 15 Gy. Median follow-up 50.5 months (range 5-220).",
        "Sheehan JP, et al. J Neurosurg 2012." + sp(PL("Gamma Knife surgery for the management of glomus tumors: a multicenter study", "Sheehan", 2012, doi="10.3171/2012.4.jns11214")),
        "Tumour control 93% at last follow-up; actuarial 88% at 5 years.",
        "Pulsatile tinnitus improved in 49% of those who had it. Existing cranial nerve deficits improved in 11%; new or worse deficits in 15%.",
        "Conclusion: well tolerated, with a high rate of long-term control.",
    ], read=[("abstract (Synapse library record)", "https://synapsesocial.com/papers/W1523634510")], tags=[RETRO, ABS]),
])

METAS = S("after:Surgery_vs._SRS", "Meta-analyses of radiosurgery and of surgery vs radiosurgery", [
    E("Campbell 2023", "surgery vs radiosurgery for jugular paraganglioma", [
        "107 studies published 1995-2019; 3,498 patients (2,215 surgery, 1,283 radiosurgery).",
        "Campbell JC, Lee JW, Ledbetter L, et al. Otol Neurotol 2023;44(3):195-200." + sp(PL("Systematic Review and Meta-analysis for Surgery Versus Stereotactic Radiosurgery for Jugular Paragangliomas", "Campbell", 2023)),
        "Long-term recurrence 15% after surgery vs 7% after radiosurgery.",
        "Cerebrospinal fluid leak, dysphagia and palsies of cranial nerves VII and IX to XII were less frequent after radiosurgery (rates not given in the abstract).",
    ], read=[("abstract (Washington University)", "https://profiles.wustl.edu/en/publications/systematic-review-and-meta-analysis-for-surgery-versus-stereotact/")], tags=[META, ABS]),
    E("Dharnipragada 2023", "surgery vs radiosurgery for tympanojugular paraganglioma", [
        "19 studies, 852 patients (153 radiosurgery, 699 surgery); random-effects model.",
        "Dharnipragada R, Butterfield JT, Dhawan S, et al. World Neurosurg 2023;170:149-156.e3." + sp(PL("Modern Management of Complex Tympanojugular Paragangliomas: Systematic Review and Meta-Analysis", "Dharnipragada", 2023, pmid=36400356, doi="10.1016/j.wneu.2022.11.037")),
        "Growth after radiosurgery 3.5% (95% CI 0.5-6.4%) vs recurrence after surgery 3.9% (1.8-6.0%), p=0.90.",
        "Complications 7.6% (2.8-12.4%) with radiosurgery vs 29.6% (17.1-42.0%) with surgery, p=0.04.",
        "Conclusion: similar recurrence, less morbidity with radiosurgery, but only modest shrinkage.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/36400356/")], tags=[META, ABS]),
    E("Guss 2011", "radiosurgery for glomus jugulare tumours", [
        "19 studies, 335 patients.",
        "Guss ZD, Batra S, Limb CJ, et al. Int J Radiat Oncol Biol Phys 2011;81(4):e497-e502." + sp(PL("Radiosurgery of glomus jugulare tumors: a meta-analysis", "Guss", 2011, pmid=21703782, doi="10.1016/j.ijrobp.2011.05.006")),
        "Tumour control 97%, clinical control 95%. In the eight studies with more than 36 months of follow-up: 96% and 95%.",
    ], read=[("abstract (Stanford Health Care)", "https://aemreview.stanfordhealthcare.org/publications/109/109819.html")], tags=[META, ABS]),
], intro="No randomised trial compares surgery with radiotherapy. All the meta-analyses pool retrospective series, so patient selection may explain differences between the groups. The Fatima 2021 meta-analysis is in another box on this page.")

AHS = G("after:Treatment", "Alberta Health Services 2026: radiotherapy for unresectable or metastatic phaeochromocytoma and paraganglioma", [
    ("Head and neck paraganglioma, indication:", "radiotherapy can be considered for unresectable disease, medically inoperable patients, patients who decline surgery, or progression after incomplete resection.", "Level III, strength B"),
    ("Head and neck, small tumours:", "radiosurgery 13-18 Gy in 1 fraction for lesions under 3 cm above the T2/T3 interspace.", "Level III, strength B"),
    ("Head and neck, larger tumours:", "fractionated stereotactic RT 21-30 Gy in 3-5 fractions; if stereotactic treatment is not possible, protons or IMRT/VMAT 45-54 Gy in 25-30 fractions, or a hypofractionated regimen.", "Level III, strength B"),
    ("Phaeochromocytoma:", "RT can be considered for unresectable disease (with or without debulking), medically inoperable patients or recurrence; SBRT or IMRT/VMAT; a dose above 40 Gy is recommended for malignant phaeochromocytoma.", "Level IV, strength B"),
    ("Limited unresectable metastatic disease:", "RT, local ablation or transarterial chemoembolisation.", "Level III, strength B"),
    ("Metastatic, palliative:", "palliative RT for oligometastatic or symptomatic sites such as bone; radiosurgery for brain metastases.", "Level IV, strength B"),
], "From: Management of Metastatic and/or Unresectable Pheochromocytoma and Paraganglioma, Clinical Practice Guideline ENDO-008, version 1, February 2026. Provincial guideline (Canada). Read at: " + a("https://www.albertahealthservices.ca/assets/info/hp/cancer/if-hp-cancer-guide-endo008-ppgl.pdf", "Alberta Health Services (PDF)") + ". The Endocrine Society guideline is still the 2014 one (" + PL("Pheochromocytoma and paraganglioma: an endocrine society clinical practice guideline", "Lenders", 2014, pmid=24893135, doi="10.1210/jc.2014-1498") + "); its abstract has no radiotherapy recommendation, and no newer edition was found. Summarised in NeoRO's words.")

METAS_MORE = S("after:Surgery_vs._SRS", "Older reviews that also cover conventional radiotherapy", [
    E("Suarez 2013", "surgery vs external beam radiotherapy vs radiosurgery for jugular and vagal paraganglioma", [
        "Systematic review: 41 surgical studies (1,310 patients), 20 of external beam radiotherapy (461 patients) and 14 of radiosurgery (261 patients)." + sp(PL("Jugular and vagal paragangliomas: Systematic study of management with surgery and radiotherapy", "Suarez", 2013, pmid=22422597)),
        "Jugular tumours, long-term control: surgery 78.2%, external beam radiotherapy 89.1%, radiosurgery 93.7%. Vagal tumours after surgery 93.3%; the vagus nerve kept its function in 11 of 254 (4.3%).",
        "Conclusion: external beam radiotherapy and radiosurgery offer a similar chance of control with less morbidity than surgery for jugular tumours. Retrospective series only.",
    ], read=[("PubMed abstract", "https://www.pubmed.gov/22422597/")], tags=["Systematic review", ABS]),
    E("Ivan 2011", "subtotal resection, gross total resection, subtotal resection plus radiosurgery, or radiosurgery alone for glomus jugulare tumours", [
        "Meta-analysis of 109 studies, 869 patients. J Neurosurg 2011." + sp(PL("A meta-analysis of tumor control rates and treatment-related morbidity for patients with glomus jugulare tumors", "Ivan", 2011, pmid=21029039)),
        "Tumour control: radiosurgery alone 95% (95% CI 92-99), gross total resection 86% (81-91), subtotal resection plus radiosurgery 71% (53-83), subtotal resection 69% (57-82); mean follow-up 71-96 months.",
        "Cranial nerve IX to XI deficits were more frequent after gross total resection than after radiosurgery alone.",
    ], read=[("abstract (Read by QxMD)", "https://www.qxmd.com/r/21029039")], tags=[META, ABS]),
])

NEWS = HTML("top", "<h3>What's new on this page (December 2026)</h3><ul>"
    "<li><b>Head and neck:</b> no randomised trial. Meta-analyses of retrospective series report control of about 90% or more with radiosurgery or fractionated radiotherapy, with less morbidity than surgery.</li>"
    "<li><b>Doses:</b> a Canadian guideline of February 2026 gives radiosurgery, five-fraction and conventional schedules; an international guideline for SDHD carriers (2023) covers observation, radiotherapy and technique.</li>"
    "<li><b>Metastatic phaeochromocytoma and paraganglioma</b> (no page of its own): sunitinib vs placebo (FIRSTMAPPP), 131I-MIBG, 177Lu-DOTATATE, belzutifan, cabozantinib and external beam radiotherapy.</li>"
    "<li><b>Staging:</b> a TNM table for phaeochromocytoma and sympathetic paraganglioma.</li></ul>")

BOXES = [(P, NEWS), (P, STAGING), (P, AHS), (P, GL_NANETS), (P, GL_ESMO), (P, GL_AAES), (P, RADIONUC), (P, SYSTEMIC), (P, SERIES), (P, METAS), (P, METAS_MORE)]
NAMES = {P: ["Alberta 2026 guideline (RT doses)", "Suarez 2013", "Ivan 2011", "Campbell 2023", "Dharnipragada 2023", "Guss 2011", "Sheehan 2012", "FIRSTMAPPP", "HSA 131I-MIBG (Pryma 2019)", "177Lu-DOTATATE phase II", "Marretta 2023",
             "Breen 2018", "LITESPARK-015", "NATALIE", "NANETS 2021", "ESMO-EURACAN 2020", "AAES 2022", "UICC TNM 9"]}
UNREADABLE = [
    "Radiosurgery Society case-based discussion 2024 (Pract Radiat Oncol): publisher page would not open",
    "NANETS 2021: read in a hosted copy (ncf.net) whose text was cut at 120,000 characters, so later sections (PRRT, any RT dose advice) were not read",
    "No ISRS guideline on paraganglioma and no Endocrine Society update after 2014 was found",
]
NO_RESULTS = ["A021804 temozolomide with or without olaparib (NCT04394858): active, not recruiting, per Endocr Connect 2026 review"]
ERRORS = []
