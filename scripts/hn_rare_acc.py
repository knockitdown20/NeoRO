"""Head and neck, salivary gland page (December 2026): adenoid cystic carcinoma, particle therapy for all salivary cancers, staging
(AJCC 8th edition and Version 9 / UICC 9th edition), WHO 2022 and guidelines for all salivary cancers. Read at the sources in each
entry, 26 Dec 2026. Non-adenoid-cystic evidence (postoperative RT, chemoradiotherapy, elective neck, RTOG-MRC trial) is in another module."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_rare_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Head_&_Neck/Salivary_gland"


def PM(pmid):
    return ("PubMed", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def PMC(n):
    return ("PMC full text", f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{n}/")


# ============================================================== staging

STAGING9 = HTML("after:Staging", """<h4>AJCC Version 9 / UICC 9th edition: one staging system for major and minor salivary gland carcinoma</h4>
<p>Released by the AJCC as a separate protocol, effective 1 January 2026; the UICC 9th edition was published in July 2025. It replaces the major salivary gland chapter of the 8th edition and the site-by-site staging of minor salivary gland cancers. The 7th edition below is kept for reading older series. Short own-word summary:</p>
<table class="wikitable">
<tr><th>Category</th><th>Version 9 / 9th edition</th></tr>
<tr><td>T1</td><td>2 cm or less, no gross extraparenchymal extension</td></tr>
<tr><td>T2</td><td>More than 2 cm, up to 4 cm, no gross extraparenchymal extension</td></tr>
<tr><td>T3</td><td>More than 4 cm, or (major glands only) gross extraparenchymal extension; minor gland tumours are T1-T3 by size alone. Microscopic extension alone does not count</td></tr>
<tr><td>T4a</td><td>Invades a directly adjacent structure: skin, bone, cartilage, named nerve, solid organ parenchyma, trachea, oesophagus. Erosion of cortical bone alone does not count</td></tr>
<tr><td>T4b</td><td>Invades beyond adjacent structures: skull base (except for nasopharyngeal primaries), carotid encasement, masticator or prevertebral space, orbital apex, intracranial, spinal column, mediastinum</td></tr>
<tr><td>N1</td><td>1-3 positive nodes, no extranodal extension</td></tr>
<tr><td>N2</td><td>More than 3 positive nodes, or any node with extranodal extension. There is no N3; size and side no longer count. Parotid nodes count with the cervical nodes</td></tr>
<tr><td>Stage</td><td>I: T1 N0. II: T2 N0. IIIA: T1-2 N1 or T3-4 N0. IIIB: any N2, or T3-4 N1. IV: M1 only</td></tr>
</table>
<ul>
<li>The same N rules apply to clinical staging (imaging node count and unequivocal extranodal extension on imaging or examination) and to pathological staging.</li>
<li>Squamous cell, neuroendocrine and basosquamous carcinoma are no longer staged here.</li>
<li>Grade was not added to the stage groups.</li>
</ul>
<p>Sources: """ + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13499081/", "Huang, Ann Surg Oncol 2026;33(6):4958-4963") + " (" + PL("Key Updates on the Version 9 AJCC/UICC Staging System for Salivary Gland Carcinoma", "Huang", 2026, pmid=41787039) + "); "
 + a("https://www.facs.org/media/ov3f0ch0/ajcc-oropharynx-hpv-associated-and-salivary-glands-insights-from-expert-panel.pdf", "AJCC expert panel slides") + "; "
 + a("https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/december-9-2025-issue/new-ajcc-staging-system-protocols-for-salivary-glands-and-oropharynx-are-live/", "ACS, December 2025 (effective date)") + "; "
 + a("https://www.cancer.org/cancer/types/salivary-gland-cancer/detection-diagnosis-staging/staging.html", "American Cancer Society stage table") + ". The abstract of the 2026 paper prints N2 as \"3 nodes\"; its table and text, and the AJCC slides, say more than 3.</p>")

STAGING_EV = S("after:Staging", "Evidence behind Version 9 and external validation", [
    E("Version 9 derivation and validation (Huang; NCDB, international and MSKCC cohorts)", "pathological staging after surgery, with or without postoperative RT", [
        "Retrospective prognostic cohorts: NCDB 2012-2017, 8409 patients with major salivary gland carcinoma (7659 M0, median follow-up 88.4 months); validated in 1015 international major gland and 444 minor gland patients.",
        "Huang SH, Cotler J, Palis B, et al. Proposed version nine of the AJCC and UICC TNM classification for salivary gland carcinoma. JAMA Otolaryngol Head Neck Surg 2026;152(4):366-375."
        + sp(PL("Proposed Version Nine of the AJCC and UICC TNM Classification for Salivary Gland Carcinoma", "Huang", 2026, pmid=41678147, doi="10.1001/jamaoto.2025.5396")),
        "5-year OS by nodes: pN0 87.2%, one node 68.2%, two 60.2%, three 68.4%, more than three 47.5% (all without extranodal extension), any extranodal extension 41.4%.",
        "Adjusted HR for death by stage (stage I = 1): II 1.34 (95% CI 1.11-1.61), IIIA 2.36 (1.99-2.80), IIIB 5.15 (4.38-6.06), IV 13.61 (11.37-16.29). C-index 0.792 vs 0.790 for the 8th edition.",
        "Conclusion: prognostic accuracy and patient balance between stages improved, for major and minor glands alike; the gain in C-index was small.",
    ], read=[PM(41678147), PMC(12902923)], tags=[REG]),
    E("External validation 2026: Princess Margaret, Hokkaido, Italy, China", "9th vs 8th edition", [
        "Princess Margaret (402 patients, 282 major and 120 minor): 5-year DFS by pathological stage I/II/IIIA/IIIB 97/88/61/33%; C-index 0.822 vs 0.817 for the 8th edition. The clinical N category did not separate cN1 from cN2 (36% vs 42%); imaging had 99% specificity but 30% sensitivity for pathological extranodal extension. Alsulami S, et al. Oral Oncol 2026;182:108140."
        + sp(PL("Validation of the ninth edition pathological and clinical TNM classifications for salivary gland carcinoma", "Alsulami", 2026, pmid=42732755, doi="10.1016/j.oraloncology.2026.108140")),
        "Hokkaido (166 patients): clearer separation of the survival curves, no statistical superiority. Kano S, et al. Int J Clin Oncol 2026;31(5):823-833."
        + sp(PL("Validation of the 9th Edition of the UICC TNM classification and the prognostic impact of nodal spread in salivary gland cancer", "Kano", 2026, pmid=41795756)),
        "Italy, 21 centres (892 major gland cancers): restaging moved 27.3% of pN0 patients to node positive, because intraparotid nodes now count; histological facial nerve infiltration was the most consistent prognostic factor (OS HR 1.78, 95% CI 1.12-2.81). De Luca P, et al. Oral Oncol 2026;182:108136."
        + sp(PL("Major salivary gland carcinomas: A 21-center cohort study of 892 patients with external validation of the UICC 9th edition n-classification", "De Luca", 2026, pmid=42727269)),
        "China (163 oral minor gland cancers): C-index 0.74 vs 0.68 for disease-specific survival. Li F, et al. BMC Oral Health 2026;26(1)."
        + sp(PL("Real-world multicenter evaluation of the AJCC TNM-9 staging for oral minor salivary gland carcinomas", "Li", 2026, pmid=42947091, doi="10.1186/s12903-026-09176-8")),
    ], read=[("PubMed (Alsulami)", "https://pubmed.ncbi.nlm.nih.gov/42732755/"), ("PubMed (Kano)", "https://pubmed.ncbi.nlm.nih.gov/41795756/"), ("PubMed (De Luca)", "https://pubmed.ncbi.nlm.nih.gov/42727269/"), ("PubMed (Li)", "https://pubmed.ncbi.nlm.nih.gov/42947091/")], tags=[RETRO, ABS]),
])

STAGING8 = HTML("after:Older_staging_systems", """<h4>AJCC 8th edition (in use until the end of 2025), major salivary glands only</h4>
<ul>
<li>T categories: as in the 7th edition above (T1 up to 2 cm; T2 2-4 cm; T3 over 4 cm or gross extraparenchymal extension; T4a skin, mandible, ear canal or facial nerve; T4b skull base, pterygoid plates or carotid encasement).</li>
<li>N categories: the change from the 7th edition was extranodal extension (ENE). N1 one node up to 3 cm without ENE. N2a one node up to 3 cm with ENE, or one node 3-6 cm without; N2b several ipsilateral and N2c bilateral or contralateral nodes up to 6 cm without ENE. N3a a node over 6 cm without ENE; N3b any other node with ENE (one over 3 cm, several, or contralateral). These are the pathological categories.</li>
<li>Stage groups: I T1 N0; II T2 N0; III T3 N0 or T1-3 N1; IVA T4a N0-1 or T1-4a N2; IVB T4b or N3; IVC M1.</li>
<li>Minor salivary gland cancers were staged by the rules of the site where they arose. All this was replaced by Version 9 (above, under Staging) from 1 January 2026.</li>
</ul>
<p>Source: 8th edition column in """ + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12902923/", "Huang, JAMA Otolaryngol Head Neck Surg 2026 (PMC full text)") + ".</p>")

WHO = HTML("after:Histology", """<h4>WHO classification, 5th edition: salivary glands</h4>
<ul>
<li>New malignant entities: microsecretory adenocarcinoma and sclerosing microcystic adenocarcinoma; mucinous adenocarcinoma now covers papillary, colloid, signet ring and mixed subtypes (recurrent AKT1 E17K mutations). New benign entities: sclerosing polycystic adenoma, keratocystoma, intercalated duct adenoma, striated duct adenoma.</li>
<li>Cribriform adenocarcinoma of salivary gland origin is a subtype of polymorphous adenocarcinoma; poorly differentiated and oncocytic carcinomas moved to "salivary carcinoma NOS and emerging entities".</li>
<li>Gene fusions and other recurrent alterations are part of the definition of several cancers, including mucoepidermoid, adenoid cystic, secretory, polymorphous and hyalinizing clear cell carcinoma.</li>
<li>Since then (review to 2025): proposed grading schemes for acinic cell and secretory carcinoma, and new proposed variants such as metatypical adenoid cystic carcinoma.</li>
</ul>
<p>Sources: Skalova A, et al. Head Neck Pathol 2022;16(1):40-53 (""" + PL("Update from the 5th Edition of the World Health Organization Classification of Head and Neck Tumors: Salivary Glands", "Skalova", 2022, pmid=35312980) + "); Skalova A, et al. Virchows Arch 2026;488(5):1005-1020 ("
 + PL("Recent developments in salivary gland pathology after the WHO 2024 classification: new developments in existing entities and evolving new entities", "Skalova", 2026, pmid=42032135) + "). Abstracts read.</p>")

# ============================================================== guidelines, all salivary cancers

ASCO = G("after:Treatment", "ASCO guideline 2021 (USA), all salivary gland cancers", [
    ("Postoperative RT:", "Should be offered to all patients with resected adenoid cystic carcinoma (3.1).", "evidence-based; intermediate; strong"),
    ("Postoperative RT, other histology:", "Should be offered for high grade, positive margins, perineural invasion, lymph node metastases, lymphatic or vascular invasion, and T3-T4 (3.2).", "evidence-based; intermediate; strong"),
    ("", "May be offered for close margins or intermediate grade (3.3).", "informal consensus; intermediate; weak"),
    ("Volumes:", "The high-dose volume should cover the surgical bed and appropriate nodal levels (3.4).", "evidence-based; intermediate; strong"),
    ("Nerves:", "With perineural invasion, the associated nerve or nerves may be covered with an elective or intermediate dose to the skull base (3.5).", "informal consensus; intermediate; moderate"),
    ("Neck:", "Elective neck irradiation may be offered in cN0 disease for T3-T4 or high-grade cancers (3.9).", "evidence-based; intermediate; moderate"),
    ("Timing:", "Start within 8 weeks of surgery (3.7).", "informal consensus; intermediate; moderate"),
    ("Particles:", "Proton, neutron or carbon ion therapy may be used; the panel saw no indication for heavy particles over photons or electrons (3.8).", "evidence-based; low; weak"),
    ("Unresectable:", "RT should be offered to patients who are not candidates for surgery (3.10).", "evidence-based; intermediate; moderate"),
    ("Chemoradiotherapy:", "Concurrent chemotherapy may not be routinely offered outside a trial, with adjuvant RT (4.1) or with RT for inoperable cancer (4.2).", "4.1 evidence-based, low, moderate; 4.2 informal consensus, intermediate, moderate"),
    ("Systemic treatment, adenoid cystic:", "A multitargeted kinase inhibitor such as lenvatinib or sorafenib may be offered if no trial is available (6.4).", "evidence-based; low; moderate"),
    ("Follow-up:", "Baseline contrast CT or MRI (or PET/CT) 3 months after treatment; imaging of the primary site and chest every 6-12 months for 2 years; yearly examination beyond 5 years for all, with yearly chest CT an option in high-grade or poor-prognosis cancers.", "informal consensus; low; moderate"),
], "Geiger JL, Ismaila N, Beadle B, et al. J Clin Oncol 2021;39(17):1909-1941. " + PL("Management of Salivary Gland Malignancy: ASCO Guideline", "Geiger", 2021, pmid=33900808, doi="10.1200/JCO.21.00449")
   + ". Wording and grades read in the " + a("https://guidelinecentral.com/guideline/328512", "Guideline Central summary") + " (type of recommendation; evidence quality; strength); the journal text was not open.")

ESMO = G("after:Treatment", "ESMO-EURACAN guideline 2022 (Europe), all salivary gland cancers", [
    ("Postoperative RT, primary site:", "T3-T4, intermediate or high grade, close margins of 1-5 mm (30 x 2 Gy), incomplete margins (33 x 2 Gy) or perineural growth.", "[IV, A]"),
    ("Postoperative RT, neck:", "pN+ (30 x 2 Gy) and extranodal extension (33 x 2 Gy); unilateral elective neck irradiation (25 x 2 Gy) on the same criteria as elective neck dissection.", "[IV, A]"),
    ("Nerves:", "With extensive perineural invasion the nerve pathway to the base of the skull should be delineated (text)."
     + refs(GR("Armstrong 2018 (nerve atlas)", "Guidelines for Clinical Target Volume Definition for Perineural Spread of Major Salivary Gland Cancers", "Armstrong", 2018, pmid=30224202)), ""),
    ("cN0 neck, minor glands:", "Laryngeal, sinonasal, external ear canal and lacrimal primaries: pN+ rates too low to justify elective dissection. Oral cavity, oropharynx, T3-T4 and high grade: elective dissection or irradiation.", "[IV, B]"),
    ("Primary RT:", "For functionally unresectable cancer or patients unfit for surgery.", "[IV, B]"),
    ("", "Photon IMRT/VMAT up to 35 x 2 Gy may give about 50% locoregional control.", "[IV, B]"),
    ("", "Carbon ions may give higher locoregional control than photons, with limited availability.", "[IV, C]"),
    ("Chemoradiotherapy:", "No proof of benefit from adding chemotherapy to postoperative RT or to primary RT.", "[IV, C]"),
    ("Recurrence:", "Re-irradiation with carbon ions can be considered."
     + refs(GR("Jensen 2015", "Re-irradiation of adenoid cystic carcinoma: analysis and evaluation of outcome in 52 consecutive patients treated with raster-scanned carbon ion therapy", "Jensen", 2015, pmid=25640299),
            GR("Vischioni 2020", "Reirradiation of salivary gland tumors with carbon ion radiotherapy at CNAO", "Vischioni", 2020, pmid=32044529)), "[IV, B]"),
    ("", "Evidence for an added value of protons is lacking.", "[V, C]"),
    ("Adenoid cystic, lung metastases only:", "Watch and wait until symptoms or rapid growth; local treatment in selected cases.", "[III, B]"),
    ("Adenoid cystic, systemic:", "Lower threshold to treat with liver or bone metastases [IV, C]; consider angiogenesis inhibitors [III, C] or platinum-based chemotherapy [III, B]; NOTCH inhibitor trial if NOTCH is activated [V, B].", ""),
    ("Adenoid cystic, follow-up:", "Locoregional imaging, preferably contrast MRI, every 3-4 months for 2 years, every 6 months in years 3-5, then yearly; chest CT at least yearly to be considered.", "[V, C]"),
], "van Herpen C, Vander Poorten V, Skalova A, et al. ESMO Open 2022;7(6):100602. " + PL("Salivary gland cancer: ESMO-European Reference Network on Rare Adult Solid Cancers (EURACAN) Clinical Practice Guideline for diagnosis, treatment and follow-up", "van Herpen", 2022, pmid=36567082, doi="10.1016/j.esmoop.2022.100602")
   + ". Read: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9808465/", "PMC full text") + " and the " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10470209", "2023 corrigendum") + ". The two re-irradiation papers are named here as the main series; the guideline's own reference list could not be read to the end.")

GERMAN = G("after:Treatment", "German S3 guideline 2025 (AWMF 007-102OL) and Onkopedia June 2026 (Germany, Austria, Switzerland)", [
    ("S3, postoperative RT (4.29):", "Should be given to all adenoid cystic carcinomas, and with at least one of: T3-4, high grade, nodal metastases, margin under 1 mm, perineural invasion, lymphatic or vascular invasion. May be given for intermediate grade with a margin of 1-3 mm.", "EK, strong consensus"),
    ("S3, definitive RT (4.30):", "For locally inoperable disease or when the patient cannot have surgery.", "EK, strong consensus"),
    ("S3, facial nerve (4.18):", "Adenoid cystic carcinoma infiltrating the facial nerve: adjuvant RT should be offered as an alternative to resecting the nerve.", "EK, strong consensus"),
    ("S3, recurrent pleomorphic adenoma (4.28):", "Adjuvant RT may be considered (\"kann erwogen werden\").", "Grade B, evidence level 3"),
    ("Onkopedia, adenoid cystic:", "Adjuvant RT is indicated even for T1/T2.", ""),
    ("Onkopedia, dose:", "High-risk volume at least 60 Gy; at least 64-66 Gy with narrow or positive margin or perineural invasion; 70 Gy after R2 resection; elective volume 50 Gy, usually ipsilateral, and including the course of the nerve to the skull base when there is perineural invasion. Definitive RT at least 72 Gy.", ""),
    ("Onkopedia, particles:", "Heavy ions may be appropriate for adenoid cystic carcinoma and postoperative residual tumour, and should be considered for untreated relapse; re-irradiation with heavy ions or stereotactic techniques should be considered.", ""),
    ("Onkopedia, chemoradiotherapy:", "No advantage over postoperative RT in retrospective analyses; cisplatin in individual cases.", ""),
], "S3 guideline, long version, August 2025: " + a("https://register.awmf.org/assets/guidelines/007-102OLl_S3_Diagnostik-Therapie-Speicheldruesentumoren-des-Kopfes_2025-08.pdf", "AWMF (German)")
   + "; only the text up to recommendation 4.32 could be read, so its recommendations on dose, particles and chemoradiotherapy are missing here (EK = expert consensus). Onkopedia, as of June 2026: " + a("https://www.onkopedia-guidelines.info/en/onkopedia/guidelines/salivary-gland-carcinomas/@@guideline/html/index.html", "Salivary gland carcinomas (English)") + "; it prints no grades.")

FRENCH = G("after:Treatment", "REFCOR 2024 and SFRO 2025 (France)", [
    ("REFCOR, postoperative RT:", "Primary site with or without nodes when the risk of locoregional recurrence exceeds 10%, i.e. any of: T3-T4, node positive, extraglandular invasion, close or positive margins, high grade, perineural invasion, vascular emboli, bone invasion. IMRT is the standard.", ""),
    ("REFCOR, inoperable:", "Carbon ion therapy may be considered.", ""),
    ("REFCOR, adenoid cystic, systemic:", "Not enough evidence for chemotherapy in localised disease; discuss local treatment for oligometastases; active surveillance is possible for indolent polymetastatic disease; molecular screening is recommended.", ""),
    ("SFRO 2025:", "Postoperative RT for high grade, pT3 or higher, positive margins or nodal involvement; include the affected nerve pathways when perineural invasion is extensive, above all in adenoid cystic carcinoma; ipsilateral neck dissection for intermediate or high grade.", ""),
], "Thariat J, et al. Eur Ann Otorhinolaryngol Head Neck Dis 2024;141(4):221-226 (" + PL("Radiotherapy for salivary gland cancer: REFCOR recommendations by the formal consensus method", "Thariat", 2024, pmid=38030445, doi="10.1016/j.anorl.2023.11.006")
   + "); Ferrand FR, et al. same journal 2024;141(5):286-291 (" + PL("Systemic therapies for salivary gland cancer: Adenoid cystic carcinoma. REFCOR recommendations by the formal consensus method", "Ferrand", 2024, pmid=38061943)
   + "); Larnaudie A, et al. Cancer Radiother 2025;29(7-8):104772 (" + PL("Radiotherapy of salivary gland tumours: 2025 update", "Larnaudie", 2025, pmid=41273889) + "). Abstracts only; doses and grades were not readable.")

UK = G("after:Treatment", "United Kingdom national multidisciplinary guidelines 2024 (6th edition, chapter 24)", [
    ("Postoperative RT:", "The standard head and neck indications apply.", "(R)"),
    ("Also for salivary cancer:", "All stage 3-4 tumours, high-grade cancers and adenoid cystic carcinoma.", "(G)"),
    ("Indications listed in the text:", "High grade, stage 3-4, involved margins (R1-2), perineural or lymphovascular invasion, extranodal extension, revision resection, adenoid cystic carcinoma. Not required for small, low-grade, completely excised tumours. No dose is given in the chapter's section on postoperative RT.", "text, no grade"),
    ("Chemotherapy with RT:", "The text cites a US registry analysis of 8,580 patients in which RT improved survival and added chemotherapy did not.", "text, no grade"),
    ("Neck:", "Neck dissection for clinically positive nodes (R); elective selective dissection in the cN0 neck for high, intermediate or indeterminate grade (R), to be considered for low grade (G).", "(R), (G)"),
    ("Primary:", "Total parotidectomy with preservation of facial nerve function for most parotid cancers; resection of nerve branches only with evidence of invasion before or during surgery. Wide excision with clear margins for submandibular cancer.", "(R)"),
], "Homer JJ, Winter SC, Abbey EC, et al. J Laryngol Otol 2024;138(S1):S1-S224." + sp(PL("Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition", "Homer", 2024, pmid=38482835, doi="10.1017/S0022215123001615")) + " Read at: " + a("https://www.cambridge.org/core/journals/journal-of-laryngology-and-otology/article/head-and-neck-cancer-united-kingdom-national-multidisciplinary-guidelines-sixth-edition/81BBBF470F5F55A75935F78A88B15422", "Cambridge Core full text") + ". (R) is an evidence-based recommendation, equivalent to offer; (G) a good practice point, equivalent to consider.")

CTV = HTML("after:Treatment", """<h4>Target volumes after surgery, and other guidance</h4>
<ul>
<li><b>International consensus 2026</b> (Biau J, Nutting C, Langendijk JA, et al. Radiother Oncol 2026;214:111317, """ + PL("International guidelines for the delineation of the postoperative clinical target volumes (CTV) for parotid and submandibular gland cancers", "Biau", 2026, pmid=41317999, doi="10.1016/j.radonc.2025.111317") + """): agreed peritumoral volumes and low-risk nodal volumes for parotid and submandibular cancers in the IMRT and proton era, built on local spread, perineural risk and nodal spread. The margins are in the paper, which was not open. The companion anatomy paper: Radiother Oncol 2022;170:48-54, """ + PL("Radiographic-anatomy, natural history and extension pathways of parotid and submandibular gland cancers", "Biau", 2022, pmid=35288225) + """.</li>
<li><b>Nerve atlas</b> (Armstrong K, et al. Clin Oncol 2018;30(12):773-779, """ + PL("Guidelines for Clinical Target Volume Definition for Perineural Spread of Major Salivary Gland Cancers", "Armstrong", 2018, pmid=30224202) + """): slice-by-slice bone and soft tissue volumes for the nerves supplying the parotid, submandibular and sublingual glands.</li>
<li><b>Princess Margaret 2019</b> (""" + a("https://www.uhn.ca/PrincessMargaret/Health_Professionals/Programs_Departments/Documents/CPG_HeadNeck_SalivaryGlandCarcinomas.pdf", "institutional guideline, July 2019") + """): 66 Gy in 33 fractions for positive margins or extranodal extension, otherwise 60 Gy in 30; adenoid cystic histology is a high-risk factor on its own; consider the nerve to the skull base when a named nerve is involved; unresectable 70 Gy in 35 fractions, 6 a week.</li>
<li><b>Children and adolescents</b>: EXPeRT/PARTNER consensus (Surun A, et al. Pediatr Blood Cancer 2021;68 Suppl 4:e29058, """ + PL("Salivary gland carcinoma in children and adolescents: The EXPeRT/PARTNER diagnosis and treatment recommendations", "Surun", 2021, pmid=34174160) + """): complete resection is the cornerstone; adjuvant treatment stays controversial because of late toxicity.</li>
<li><b>NCCN</b>: the guideline itself needs a login and was not read. Papers that cite it say that it recommends postoperative RT for all adenoid cystic carcinomas (""" + a("https://pubmed.ncbi.nlm.nih.gov/33152705/", "Chen 2020") + """) and lists axitinib plus avelumab for recurrent or metastatic disease (""" + a("https://pubmed.ncbi.nlm.nih.gov/41973043/", "Hoff 2026") + """). AHNS published an education review of the guidelines in 2019 (""" + a("https://pubmed.ncbi.nlm.nih.gov/30548929/", "Mantravadi 2019") + """), not a guideline of its own.</li>
</ul>""")

GL_ACC = G("after:Adenoid_Cystic_Carcinoma", "What guidelines say about adenoid cystic carcinoma (2021-2026)", [
    ("RT after surgery:", "For every resected adenoid cystic carcinoma: ASCO 2021 (strong), German S3 2025 (expert consensus, strong consensus), Onkopedia 2026 (T1/T2 included). ESMO-EURACAN 2022 ties RT to T3-T4, grade, margins and perineural growth, not to the histology itself.", ""),
    ("Sinonasal primaries, REFCOR 2026:", "Complete resection, then RT, preferably IMRT, when there are risk factors; particle therapy alone is a good option for unresectable or recurrent tumours; no recommendation for neoadjuvant treatment or concurrent chemoradiotherapy. 5-year OS 61-87% across 23 studies, with recurrence beyond 20 years.", ""),
    ("Details:", "see the guideline boxes under Treatment above.", ""),
], "Ebode D, Radulesco T, Michel J. Eur Ann Otorhinolaryngol Head Neck Dis 2026;143(3):201-206 (" + PL("REFCOR guidelines for sinonasal adenoid cystic carcinoma", "Ebode", 2026, pmid=42106206, doi="10.1016/j.anorl.2026.04.003")
   + ", abstract). It is a short version of French guidelines published in 2022, based on literature from 2009-2020.")

# ============================================================== neutrons in adenoid cystic carcinoma

NEUTRON = S("after:Neutron_Therapy", "Neutrons in adenoid cystic carcinoma: the series", [
    E("Heidelberg: neutrons, photons or mixed beam (Huber)", "inoperable, recurrent or incompletely resected adenoid cystic carcinoma of the head and neck", [
        "Retrospective, 75 patients 1983-1995: neutrons (median 16 Gy), photons (median 64 Gy) or both (8 Gy neutrons and 32 Gy photons). Median follow-up 51 months.",
        "Huber PE, Debus J, Latz D, et al. Radiotherapy for advanced adenoid cystic carcinoma: neutrons, photons or mixed beam? Radiother Oncol 2001;59(2):161-167."
        + sp(PL("Radiotherapy for advanced adenoid cystic carcinoma: neutrons, photons or mixed beam?", "Huber", 2001, pmid=11325445, doi="10.1016/s0167-8140(00)00273-5")),
        "5-year local control 75% with neutrons vs 32% with photons and with mixed beam (p=0.015); no significant difference in survival, which was ruled by distant metastases (39%).",
        "Severe late toxicity (grade 3-4): neutrons 19%, mixed beam 10%, photons 4% (p&gt;0.1).",
    ], read=[PM(11325445)], tags=[RETRO, ABS]),
    E("University of Washington 1985-1997 (Douglas)", "locally advanced or recurrent adenoid cystic carcinoma, not irradiated before", [
        "Retrospective, 159 patients, 151 with gross disease; median follow-up 32 months.",
        "Douglas JG, Laramore GE, Austin-Seymour M, et al. Treatment of locally advanced adenoid cystic carcinoma of the head and neck with neutron radiotherapy. Int J Radiat Oncol Biol Phys 2000;46(3):551-557."
        + sp(PL("Treatment of locally advanced adenoid cystic carcinoma of the head and neck with neutron radiotherapy", "Douglas", 2000, pmid=10701733, doi="10.1016/s0360-3016(99)00445-9")),
        "Gross disease: 5-year locoregional control 57%, OS 72%. Skull base involvement and biopsy only predicted worse control; without either, 80%. Microscopic residual disease (n=8): 100%.",
    ], read=[PM(10701733)], tags=[RETRO, ABS]),
    E("University of Washington, base of tongue 1994-2023 (Heng)", "untreated base of tongue adenoid cystic carcinoma, 3D conformal or intensity-modulated neutrons", [
        "Retrospective, 63 patients, 22.2% with metastases at treatment.",
        "Heng AK, Anderson A, Stewart RD, et al. Outcomes after fast neutron therapy for locally advanced base of tongue adenoid cystic carcinoma. Int J Part Ther 2026;19:101214."
        + sp(PL("Outcomes After Fast Neutron Therapy for Locally Advanced Base of Tongue Adenoid Cystic Carcinoma", "Heng", 2026, pmid=41488406, doi="10.1016/j.ijpt.2025.101214")),
        "M0 patients: locoregional recurrence-free survival 72.4% at 3 years and 59.4% at 5 years; 5-year OS in the whole group 75.1%. Feeding tube still needed 90 days or more after treatment in 14.5%.",
    ], read=[PM(41488406)], tags=[RETRO, ABS]),
], intro="No randomised trial of neutrons was done in adenoid cystic carcinoma alone; the RTOG-MRC trial took all salivary histologies.")

# ============================================================== outcome, metastases, systemic

OUTCOME = S("after:Overview", "Long-term outcome", [
    E("Meta-analysis of survival (Lavareze 2025)", "adenoid cystic carcinoma of the head and neck, all sites", [
        "Systematic review, 57 studies, 17 497 patients, search March 2024.",
        "Lavareze L, Kimura TC, Cacita N, et al. Survival outcomes in adenoid cystic carcinoma of the head and neck: a systematic review of 17 497 cases and meta-analysis. Head Neck 2025;47(5):1541-1553."
        + sp(PL("Survival Outcomes in Adenoid Cystic Carcinoma of the Head and Neck: A Systematic Review of 17 497 Cases and Meta-Analysis", "Lavareze", 2025, pmid=40098462, doi="10.1002/hed.28132")),
        "Survival 73.8% at 5, 48.5% at 10, 42.3% at 15 and 26.5% at 20 years. Distant metastasis was the most frequent event (on average at 34.8 months).",
        "Worse survival with advanced T stage, positive nodes, solid pattern, distant metastasis and positive margins.",
    ], read=[PM(40098462)], tags=[META, ABS]),
    E("Craniofacial adenoid cystic carcinoma, 8 centres 1984-2023 (Ferrari)", "surgery and RT vs non-surgical treatment, photons vs protons; 75.8% sinonasal", [
        "Retrospective, 578 patients; propensity-matched and multivariable comparisons.",
        "Ferrari M, Schiavo G, Gaudioso P, et al. Outcomes of different treatment patterns for adenoid cystic carcinoma of the anterior craniofacial area: a multi-institutional study on 578 patients. Eur J Cancer 2026;239:116680."
        + sp(PL("Outcomes of different treatment patterns for adenoid cystic carcinoma of the anterior craniofacial area: A multi-institutional study on 578 patients", "Ferrari", 2026, pmid=41941852, doi="10.1016/j.ejca.2026.116680")),
        "20-year cumulative incidence: local recurrence 74.1%, distant metastasis 55.6%. Grade 3 or higher toxicity at 10 years 36%.",
        "Gross total resection plus RT, above all protons, gave the best local control; R2 resection was no better than non-surgical treatment. Among 110 patients treated without surgery, protons gave more complete responses than photons, and responders had local control like that of operated patients.",
        "Conclusion: gross total resection plus modern RT gives the strongest local control, and R2 surgery should be avoided.",
    ], read=[PM(41941852)], tags=[RETRO, ABS]),
])

METS = S("after:Overview", "Oligometastases and lung metastases", [
    E("MD Anderson: local treatment of lung metastases (Hoff)", "metastasectomy or RT vs none, adenoid cystic carcinoma with lung metastases", [
        "Retrospective, 219 patients, 100 with local treatment; landmark analyses and propensity matching.",
        "Hoff CO, Feng L, Bonini F, et al. Survival outcomes of pulmonary metastasis-directed local therapy in adenoid cystic carcinoma. Cancer 2025;131(10):e35901."
        + sp(PL("Survival outcomes of pulmonary metastasis-directed local therapy in adenoid cystic carcinoma", "Hoff", 2025, pmid=40377125, doi="10.1002/cncr.35901")),
        "Multivariable OS effect: not significant with local treatment by 6 months (p=0.12), 1 year (p=0.08) or 3 years (p=0.08), borderline by 2 years (p=0.045); none in 104 patients with non-solid histology.",
        "Conclusion: no OS gain in unselected patients; treated patients had more oligometastases, non-solid tumours and a longer interval from diagnosis.",
    ], read=[PM(40377125)], tags=[RETRO, ABS]),
    E("Lung metastasectomy series (Yu 2025; Girelli 2017)", "surgery for lung metastases", [
        "Yu Z, et al. J Cancer Res Clin Oncol 2025;151(12):330: 204 patients, 68 matched pairs, 5-year OS 95.75% with vs 82.91% without surgery (p=0.0063)."
        + sp(PL("Surgical resection for pulmonary metastases from head and neck adenoid cystic carcinoma: a propensity-matched survival analysis", "Yu", 2025, pmid=41291298, doi="10.1007/s00432-025-06376-7")),
        "Girelli L, et al. Oral Oncol 2017;65:114-118: 109 patients from Milan and the International Registry of Lung Metastases, survival 66.8% at 5 and 40.5% at 10 years; 76.5% at 5 years when the disease-free interval was over 36 months."
        + sp(PL("Lung metastasectomy in adenoid cystic cancer: Is it worth it?", "Girelli", 2017, pmid=28341276, doi="10.1016/j.oraloncology.2016.10.018")),
        "The two retrospective comparisons (Yu and Hoff) disagree; selection of slow-growing disease is the likely limit of both.",
    ], read=[("PubMed (Yu)", "https://pubmed.ncbi.nlm.nih.gov/41291298/"), ("PubMed (Girelli)", "https://pubmed.ncbi.nlm.nih.gov/28341276/")], tags=[RETRO, ABS]),
    E("SBRT for oligometastatic salivary cancer (AIRO, Italy; Franzese)", "SBRT or palliative RT; 57.8% adenoid cystic", [
        "Retrospective, 9 centres, 64 patients (30 SBRT, 34 palliative RT); median follow-up 29.2 months.",
        "Franzese C, Ingargiola R, Tomatis S, et al. Metastatic salivary gland carcinoma: a role for stereotactic body radiation therapy? A study of AIRO-Head and Neck working group. Oral Dis 2022;28(2):345-351."
        + sp(PL("Metastatic salivary gland carcinoma: A role for stereotactic body radiation therapy? A study of AIRO-Head and Neck working group", "Franzese", 2022, pmid=33320410, doi="10.1111/odi.13755")),
        "Local control at 12 months after SBRT 57.5%, higher in adenoid cystic carcinoma.",
    ], read=[PM(33320410)], tags=[RETRO, ABS]),
], intro="No randomised trial of local treatment of metastases was found in adenoid cystic carcinoma.")

SYST_RCT = S("after:Overview", "Systemic treatment, randomised evidence (recurrent or metastatic disease)", [
    E("Axitinib vs observation (Korea; NCT02859012)", "recurrent or metastatic adenoid cystic carcinoma with progression in the past 9 months", [
        "Randomised phase II, multicentre, 60 patients, 1:1; axitinib 5 mg twice daily, crossover allowed at progression. Primary endpoint: 6-month PFS. The first randomised trial in this disease.",
        "Kang EJ, Ahn MJ, Ock CY, et al. Randomized phase II study of axitinib versus observation in patients with recurred or metastatic adenoid cystic carcinoma. Clin Cancer Res 2021;27(19):5272-5279."
        + sp(PL("Randomized Phase II Study of Axitinib versus Observation in Patients with Recurred or Metastatic Adenoid Cystic Carcinoma", "Kang", 2021, pmid=34315722, doi="10.1158/1078-0432.CCR-21-1061")),
        ("Outcomes (axitinib vs observation), median follow-up 25.4 months:", [
            "6-month PFS 73.0% vs 23.0%; median PFS 10.8 vs 2.8 months, p&lt;0.001.",
            "Objective response 0%; disease control 100.0% vs 51.9%.",
            "Median OS not reached vs 27.2 months, p=0.226, with crossover.",
        ]),
        "Conclusion: axitinib delayed progression; no survival gain was shown.",
    ], read=[PM(34315722)], tags=[RP2, ABS]),
    E("Pembrolizumab with or without RT (USA)", "progressive metastatic adenoid cystic carcinoma", [
        "Randomised phase II, 20 patients: pembrolizumab alone or with RT 30 Gy in 5 fractions. Primary endpoint: response outside the RT field.",
        "Mahmood U, Bang A, Chen YH, et al. A randomized phase 2 study of pembrolizumab with or without radiation in patients with recurrent or metastatic adenoid cystic carcinoma. Int J Radiat Oncol Biol Phys 2021;109(1):134-144."
        + sp(PL("A Randomized Phase 2 Study of Pembrolizumab With or Without Radiation in Patients With Recurrent or Metastatic Adenoid Cystic Carcinoma", "Mahmood", 2021, pmid=32781104, doi="10.1016/j.ijrobp.2020.08.018")),
        "No response outside the RT field in either arm; stable disease in 60%. All evaluable irradiated lesions responded locally. Median PFS 4.5 months with RT vs 6.6 months without; median OS not reached vs 27.2 months.",
        "Conclusion: no abscopal effect was seen; the combination was well tolerated.",
    ], read=[PM(32781104)], tags=[RP2, ABS]),
    E("Meta-analyses of VEGFR and other targeted drugs", "recurrent or metastatic disease", [
        "Hoff CO, et al. JAMA Otolaryngol Head Neck Surg 2024;150(7):587-597: VEGFR inhibitors, 17 studies, 560 patients. Response 6% (95% CI 3-12%), stable disease 82% (74-87%), 6-month disease control 54% (45-62%), grade 3 or higher toxicity 53% (42-64%). Response 14% with lenvatinib, 8% with axitinib, 24% with rivoceranib (very heterogeneous)."
        + sp(PL("Vascular Endothelial Growth Factor Receptor Inhibitors for Recurrent or Metastatic Adenoid Cystic Carcinoma: A Systematic Review and Meta-Analysis", "Hoff", 2024, pmid=38814585, doi="10.1001/jamaoto.2024.1177")),
        "Zhang L, et al. Ann Med 2024;56(1):2399867: all targeted drugs, 28 studies, 849 patients. Response 4.0% (0.7-8.8%), disease control 80.5% (72.2-87.7%), median PFS 8.35 and OS 25.62 months."
        + sp(PL("The effectiveness of targeted therapy for recurrence or metastasis adenoid cystic carcinoma: a systematic review and meta-analysis", "Zhang", 2024, pmid=39258959, doi="10.1080/07853890.2024.2399867")),
    ], read=[("PubMed (Hoff)", "https://pubmed.ncbi.nlm.nih.gov/38814585/"), ("PubMed (Zhang)", "https://pubmed.ncbi.nlm.nih.gov/39258959/")], tags=[META, ABS]),
], intro="No phase III trial of systemic treatment was found. The disease is often indolent, so single-arm control rates are hard to read without a comparison arm.")

SYST_2 = S("after:Overview", "Systemic treatment, single-arm trials", [
    E("VEGFR inhibitors: lenvatinib, rivoceranib (apatinib), regorafenib", "progressive recurrent or metastatic disease, phase II", [
        "Lenvatinib 24 mg (MSKCC, 33 patients): response 15.6%, stable disease 75%, median PFS 17.5 months (few events); 18 of 32 stopped for drug-related reasons. Tchekmedyian V, et al. J Clin Oncol 2019;37(18):1529-1537."
        + sp(PL("Phase II Study of Lenvatinib in Patients With Progressive, Recurrent or Metastatic Adenoid Cystic Carcinoma", "Tchekmedyian", 2019, pmid=30939095, doi="10.1200/JCO.18.01859")),
        "Lenvatinib (Milan, 28 patients): response 11.5%, median PFS 9.1 and OS 27 months; fatigue and dry mouth got worse. Locati LD, et al. Cancer 2020;126(9):1888-1894."
        + sp(PL("Patients with adenoid cystic carcinomas of the salivary glands treated with lenvatinib: Activity and quality of life", "Locati", 2020, pmid=32031693, doi="10.1002/cncr.32754")),
        "Rivoceranib 700 mg (USA and Korea, 80 patients): response 15.3% by investigator, 9.7% by blinded review; median PFS 9.0 months; grade 3 or higher toxicity 70.0%. Hanna GJ, et al. Clin Cancer Res 2023;29(22):4555-4563."
        + sp(PL("A Phase II Trial of Rivoceranib, an Oral Vascular Endothelial Growth Factor Receptor 2 Inhibitor, for Recurrent or Metastatic Adenoid Cystic Carcinoma", "Hanna", 2023, pmid=37643133, doi="10.1158/1078-0432.CCR-23-1030")),
        "Apatinib, the same drug, 500 mg (China, 68 patients): response 46.2% by investigator, 12-month PFS 75.2%; one fatal haemorrhage. Zhu G, et al. Ther Adv Med Oncol 2021;13:17588359211013626."
        + sp(PL("Apatinib in patients with recurrent or metastatic adenoid cystic carcinoma of the head and neck: a single-arm, phase II prospective study", "Zhu", 2021, pmid=33995600, doi="10.1177/17588359211013626")),
        "Regorafenib (MSKCC, 38 patients): no response, 6-month PFS 45%; trial negative. Desilets A, et al. Clin Cancer Res 2024;30(23):5281-5292."
        + sp(PL("Phase 2 Trial of Regorafenib in Recurrent/Metastatic Adenoid Cystic Carcinoma", "Desilets", 2024, pmid=39352719, doi="10.1158/1078-0432.CCR-24-1064")),
    ], read=[PM(30939095), PM(32031693), PM(37643133), PM(33995600), PM(39352719)], tags=[SA2, ABS]),
    E("Immunotherapy: axitinib plus avelumab; nivolumab plus ipilimumab", "recurrent or metastatic disease, phase II", [
        "Axitinib plus avelumab (MD Anderson, 28 evaluable): confirmed response 18% (95% CI 6.1-36.9%), median PFS 7.3 and OS 16.6 months; endpoint met. Ferrarotto R, et al. J Clin Oncol 2023;41(15):2843-2851."
        + sp(PL("Phase II Clinical Trial of Axitinib and Avelumab in Patients With Recurrent/Metastatic Adenoid Cystic Carcinoma", "Ferrarotto", 2023, pmid=36898078, doi="10.1200/JCO.22.02221")),
        "Biomarker update 2026: median PFS 1.8 months in the NOTCH1-activated subtype (ACC-I) vs 11.4 months in ACC-II, HR 0.14, p&lt;0.0001. Hoff CO, et al. Clin Cancer Res 2026;32(13):2614-2627."
        + sp(PL("Axitinib plus Avelumab in Recurrent/Metastatic Adenoid Cystic Carcinoma: Biomarker Analysis and Updated Results of the Phase II Trial", "Hoff", 2026, pmid=41973043, doi="10.1158/1078-0432.CCR-25-4599")),
        "Nivolumab plus ipilimumab (MSKCC, 32 with adenoid cystic carcinoma): 2 responses (6%), endpoint not met; median PFS 4.4 months. Vos JL, et al. Nat Med 2023;29(12):3077-3089."
        + sp(PL("Nivolumab plus ipilimumab in advanced salivary gland cancer: a phase 2 trial", "Vos", 2023, pmid=37620627, doi="10.1038/s41591-023-02518-x")),
        "Nivolumab, ipilimumab and RT 24 Gy in 3 fractions (University of Washington, 20 patients, all salivary histologies): response outside the field 21%, one of the four in adenoid cystic carcinoma. Rodriguez CP, et al. Head Neck 2025;47(9):2552-2557."
        + sp(PL("Dual PD-1 and CTLA4 Immune Checkpoint Blockade and Hypofractionated Radiation in Patients With Advanced Salivary Gland Cancers", "Rodriguez", 2025, pmid=40275643, doi="10.1002/hed.28169")),
    ], read=[PM(36898078), PM(41973043), PM(37620627), PM(40275643)], tags=[SA2, ABS]),
    E("NOTCH inhibitors", "NOTCH-activated adenoid cystic carcinoma", [
        "AL101, ACCURACY (NCT03691207; phase II, 87 patients with NOTCH mutation): response 14.6% at 4 mg and 8.3% at 6 mg weekly among 77 evaluable; grade 3 toxicity 40%. Ferrarotto R, et al. ESMO 2023, abstract 903P, congress report only.",
        "MD Anderson, AL101 or brontictuzumab (29 patients, retrospective): partial response 17%, median PFS 4.2 months (95% CI 2.7-8.6). Hoff CO, et al. Cancer Med 2025;14(5):e70663."
        + sp(PL("Clinical Outcomes With Notch Inhibitors in Notch-Activated Recurrent/Metastatic Adenoid Cystic Carcinoma", "Hoff", 2025, pmid=40025676, doi="10.1002/cam4.70663")),
        "Crenigacestat (phase I expansion, 22 patients, not selected by NOTCH): no confirmed response, median PFS 5.3 months. Even C, et al. Invest New Drugs 2020;38(2):402-409."
        + sp(PL("Safety and clinical activity of the Notch inhibitor, crenigacestat (LY3039478), in an open-label phase I trial expansion cohort of advanced or metastatic adenoid cystic carcinoma", "Even", 2020, pmid=30953269, doi="10.1007/s10637-019-00739-x")),
    ], read=[("ESMO abstract 903P", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2023/al101-therapy-in-patients-with-recurrent-metastatic-r-m-adenoid-cystic-carcinoma-acc-final-accuracy-trial-results-and-meta-analysis-of-clinica"), PM(40025676), PM(30953269)], tags=["Phase I-II and retrospective", ABS]),
    E("PSMA radioligand therapy with 177Lu", "PSMA-positive adenoid cystic carcinoma", [
        "Nijmegen prospective pilot, 177Lu-PSMA-I&amp;T, 4 cycles of about 7.4 GBq planned, 10 patients with adenoid cystic carcinoma: no objective response, stable disease for 6 months or more in 3; median tumour dose only 0.07 Gy/GBq. van Ruitenbeek NJ, et al. Theranostics 2024;14(14):5388-5399."
        + sp(PL("Lutetium-177-PSMA therapy for recurrent/metastatic salivary gland cancer: a prospective pilot study", "van Ruitenbeek", 2024, pmid=39310108, doi="10.7150/thno.99035")),
        "Seoul, 7 patients treated on compassionate use: limited effect. Sung H, et al. Nucl Med Mol Imaging 2026;60(1):21-28."
        + sp(PL("Clinical Characteristics Associated with High [68Ga]Ga-PSMA-11 Uptake and Preliminary Therapeutic Outcomes in Patients with Metastatic Adenoid Cystic Carcinoma", "Sung", 2026, pmid=41664806, doi="10.1007/s13139-025-00955-9")),
        "Beijing pilot, 177Lu-EB-PSMA-617 in 4 patients: remarkable response in 2. Wang G, et al. EJNMMI Res 2022;12(1):52."
        + sp(PL("A pilot study of 68 Ga-PSMA-617 PET/CT imaging and 177Lu-EB-PSMA-617 radioligand therapy in patients with adenoid cystic carcinoma", "Wang", 2022, pmid=35984529, doi="10.1186/s13550-022-00922-x")),
    ], read=[PM(39310108), PM(41664806), PM(35984529)], tags=["Pilot studies", ABS]),
    E("New drugs reported in 2026", "recurrent or metastatic disease", [
        "Amivantamab (EGFR-MET antibody; NCT05074940; phase II, 18 evaluable): response 5.6%, stable disease 66.7%; endpoint not met. Hanna GJ, et al. JAMA Otolaryngol Head Neck Surg 2026;152(4):376-383."
        + sp(PL("Amivantamab for Recurrent or Metastatic Adenoid Cystic Carcinoma: A Phase 2 Nonrandomized Clinical Trial", "Hanna", 2026, pmid=41746627, doi="10.1001/jamaoto.2025.5404")),
        "Chidamide plus cisplatin (China, phase II, 22 evaluable): response 13.6%, target not met; median PFS 17.9 and OS 40.3 months. Liu Y, et al. iScience 2026;29(11):117925."
        + sp(PL("A single arm phase II trial of chidamide plus cisplatin in advanced adenoid cystic carcinoma", "Liu", 2026, pmid=42964739, doi="10.1016/j.isci.2026.117925")),
        "Alrizomadlin (MDM2 inhibitor; NCT03781986; phase I, TP53 wild-type salivary cancers, 37 patients on the single drug): response 15%, median PFS 10.5 months; a planned randomisation against the combination with carboplatin was dropped for toxicity. Pearson AT, et al. Nat Commun 2026;17(1)."
        + sp(PL("MDM2 Inhibition with Alrizomadlin (APG-115) in TP53 wild-type salivary gland cancers: a phase I clinical trial", "Pearson", 2026, pmid=41857036, doi="10.1038/s41467-026-70653-3")),
        "Emiltatug ledadotin (B7-H4 antibody-drug conjugate; NCT05377996; phase I): response 46.9% (95% CI 29.1-65.3%) in 32 patients with aggressive disease, median PFS 7.8 months (4.7-11.6); grade 3 toxicity 79.2% in the adenoid cystic cohort. Hanna GJ, ASCO 2026, abstract 6010, post hoc interim analysis, congress report only.",
        "REM-422 (MYB degrader; NCT06118086; phase I/II): response in 3 of 7 biomarker-positive patients at the phase II dose. Company release for ASCO 2026, not peer reviewed.",
    ], read=[PM(41746627), PM(42964739), PM(41857036), ("OncLive, June 2026 (emiltatug ledadotin)", "https://www.onclive.com/news/emiltatug-ledadotin-elicits-responses-in-aggressive-adenoid-cystic-carcinoma"),
             ("Remix Therapeutics, May 2026 (REM-422)", "https://www.remixtx.com/rem422-myb-acc-asco-2026/")], tags=["Phase I-II, single arm"]),
])

# ============================================================== postoperative RT, nerves, neck, chemoradiotherapy, reirradiation (photons)

PORT = S("after:Photon_Therapy", "Postoperative RT vs surgery alone", [
    E("Meta-analysis of postoperative RT (Scarpa 2024)", "surgery plus RT vs surgery alone, adenoid cystic carcinoma of the salivary glands", [
        "Systematic review, 8 non-randomised studies, 3103 patients, search 1999 to July 2022; study quality fair to poor.",
        "Scarpa A, Viola P, Ralli M, et al. Post-operative radiotherapy in adenoid cystic carcinoma of salivary glands versus surgery alone: what is the evidence about survival and local control? Eur Arch Otorhinolaryngol 2024;281(2):563-571."
        + sp(PL("Post-operative radiotherapy in adenoid cystic carcinoma of salivary glands versus surgery alone: what is the evidence about survival and local control? A systematic review and meta-analysis", "Scarpa", 2024, pmid=37796320, doi="10.1007/s00405-023-08252-x")),
        "Local control at 5 years: OR 3.37 (95% CI 1.35-8.42), p=0.009, in favour of RT.",
        "OS: OR 0.87 (0.43-1.76), p=0.70 at 5 years; OR 1.23 (0.69-2.16), p=0.48 at 10 years.",
        "Conclusion: RT improves local control; no significant survival gain was shown.",
    ], read=[PM(37796320)], tags=[META, ABS]),
    E("US National Cancer Database analyses", "surgery with vs without postoperative RT, OS", [
        "Kaki PC, et al. Laryngoscope 2025;135(9):3202-3212: pT1-2 N0, 738 patients, 51.4% had RT. OS 94% vs 86% at 5 years and 85% vs 73% at 10 years; adjusted HR 0.30 (95% CI 0.13-0.69), p=0.005."
        + sp(PL("Adjuvant Radiotherapy in pT1-2N0M0 Head and Neck Adenoid Cystic Carcinoma", "Kaki", 2025, pmid=40145621, doi="10.1002/lary.32156")),
        "Lee A, et al. Laryngoscope 2017;127(9):2057-2062: major glands, 1784 patients. 5-year OS 82.4% vs 72.5%; adjusted HR 0.63 (0.50-0.80), p&lt;0.001; significant in pT1-2 N0, pT3-4 N0, node-positive and margin-positive disease, not with negative margins (p=0.053)."
        + sp(PL("Patterns of care and survival of adjuvant radiation for major salivary adenoid cystic carcinoma", "Lee", 2017, pmid=28194862, doi="10.1002/lary.26516")),
        "Cassidy RJ, et al. Laryngoscope 2019;129(2):377-386: all sites, 3136 patients, propensity matching. RT (71.8%) or chemotherapy was not associated with OS; 7.4% of cN0 patients had positive nodes at elective dissection."
        + sp(PL("Disparities in Postoperative Therapy for Salivary Gland Adenoid Cystic Carcinomas", "Cassidy", 2019, pmid=30194768, doi="10.1002/lary.27302")),
        "The database holds no data on local control, and the choice of RT was not random; the three analyses do not agree on OS.",
    ], read=[("PubMed (Kaki)", "https://pubmed.ncbi.nlm.nih.gov/40145621/"), ("PubMed (Lee)", "https://pubmed.ncbi.nlm.nih.gov/28194862/"), ("PubMed (Cassidy)", "https://pubmed.ncbi.nlm.nih.gov/30194768/")], tags=[REG, ABS]),
    E("SEER analyses (USA)", "surgery with vs without RT", [
        "Lloyd S, et al. Am J Clin Oncol 2011;34(1):76-81: 2286 patients; survival 77.3% at 5, 59.6% at 10 and 35.0% at 20 years; no OS or cause-specific gain from RT."
        + sp(PL("Determinants and patterns of survival in adenoid cystic carcinoma of the head and neck, including an analysis of adjuvant radiation therapy", "Lloyd", 2011, pmid=20177363, doi="10.1097/COC.0b013e3181d26d45")),
        "Tasoulas J, et al. Cancers 2021;13(4):589: 1439 patients; gain in OS only in stage III submandibular cancer, HR 0.64 (95% CI 0.42-0.98)."
        + sp(PL("Impact of Tumor Site and Adjuvant Radiotherapy on Survival of Patients with Adenoid Cystic Carcinoma: A SEER Database Analysis", "Tasoulas", 2021, pmid=33546179, doi="10.3390/cancers13040589")),
        "Du Y, Zeng Y. J Int Med Res 2022;50(8):3000605221115151: 742 patients, propensity matched; no OS or disease-specific gain overall, a gain in N1 disease."
        + sp(PL("Analysis of postoperative radiotherapy for non-metastatic head and neck adenoid cystic carcinoma based on SEER data", "Du", 2022, pmid=35929027, doi="10.1177/03000605221115151")),
        "Tan M, et al. Transl Cancer Res 2024;13(11):6045-6056: postoperative vs definitive RT, 2072 patients; matched 5-year OS 55% vs 37%; no significant disease-specific difference in T4 (p=0.42)."
        + sp(PL("Comparison of postoperative radiotherapy and definitive radiotherapy for non-metastatic adenoid cystic carcinoma of the head and neck, a propensity score matching based on the SEER database", "Tan", 2024, pmid=39697727, doi="10.21037/tcr-24-1221")),
    ], read=[("PubMed (Lloyd)", "https://pubmed.ncbi.nlm.nih.gov/20177363/"), ("PubMed (Tasoulas)", "https://pubmed.ncbi.nlm.nih.gov/33546179/"), ("PubMed (Du)", "https://pubmed.ncbi.nlm.nih.gov/35929027/"), ("PubMed (Tan)", "https://pubmed.ncbi.nlm.nih.gov/39697727/")], tags=[REG, ABS]),
    E("Hospital series with local control as endpoint (China 2020; Korea 2022)", "surgery with vs without RT", [
        "Chen Y, et al. J Natl Compr Canc Netw 2020;18(11):1476-1484: 319 patients. RT improved local recurrence-free survival (multivariable p&lt;0.01), not distant control or OS. Gain in intermediate risk (negative margins with T3-4 or a primary outside the salivary glands; positive margins without bone invasion) and high risk (positive margins with bone invasion); not significant in low risk (negative margins, T1-2, salivary gland primary; p=0.10)."
        + sp(PL("Role of Postoperative Radiotherapy in Nonmetastatic Head and Neck Adenoid Cystic Carcinoma", "Chen", 2020, pmid=33152705, doi="10.6004/jnccn.2020.7593")),
        "Choi SH, et al. Radiat Oncol 2022;17(1):197: 187 patients, median follow-up 84.7 months. Local failure 16.9% with vs 31.0% without RT (p=0.021), despite more adverse factors with RT; clearest with positive margins, T2-4 and minor gland tumours."
        + sp(PL("Role of postoperative radiotherapy in resected adenoid cystic carcinoma of the head and neck", "Choi", 2022, pmid=36456955, doi="10.1186/s13014-022-02165-5")),
    ], read=[("PubMed (Chen)", "https://pubmed.ncbi.nlm.nih.gov/33152705/"), ("PubMed (Choi)", "https://pubmed.ncbi.nlm.nih.gov/36456955/")], tags=[RETRO, ABS]),
], intro="No randomised trial of postoperative RT was found in adenoid cystic carcinoma. Local control is better with RT in the pooled and hospital data; the registries disagree on survival.")

VOLUMES = S("after:Photon_Therapy", "Nerve pathways and the clinically negative neck", [
    E("IMRT with trigeminal nerve pathway delineation (China; Jiang 2025)", "postoperative IMRT, nerve branches and neck covered according to clinical and pathological findings", [
        "Retrospective, 328 patients 2015-2022, median follow-up 61.1 months.",
        "Jiang W, Xiao Y, Hu H, et al. Postoperative intensity-modulated radiotherapy with trigeminal nerve pathway delineation for head and neck adenoid cystic carcinoma. Radiother Oncol 2025;213:111174."
        + sp(PL("Postoperative Intensity-Modulated radiotherapy with trigeminal nerve pathway delineation for head and neck adenoid cystic carcinoma", "Jiang", 2025, pmid=41027510, doi="10.1016/j.radonc.2025.111174")),
        "5-year locoregional recurrence-free survival 91.7%, PFS 63.0%, distant metastasis-free survival 67.1%, OS 91.3%.",
        "30 locoregional recurrences: 19 local, 6 regional, 5 both. 11 involved trigeminal branches, 8 in the field and 3 at its margin.",
    ], read=[PM(41027510)], tags=[RETRO, ABS]),
    E("Elective neck irradiation, cN0", "adenoid cystic carcinoma by primary site", [
        "Sinonasal, Song XM, et al. Radiother Oncol 2022;173:292-298: 166 patients; nodal disease in 7.8%, late neck recurrence in 1.2%; prophylactic RT in 36% of cN0 patients made no difference to OS (p=0.42), PFS (p=0.59) or nodal recurrence (p=0.46), T4b included."
        + sp(PL("Is prophylactic neck irradiation indicated for patients with cN0 adenoid cystic carcinoma of the paranasal sinuses?", "Song", 2022, pmid=35718010, doi="10.1016/j.radonc.2022.06.007")),
        "Sinonasal, Wang Z, et al. Oral Oncol 2022;124:105653: 60 patients, 21 matched pairs; 7-year regional relapse-free survival 85.4% with vs 73.3% without (p=0.845)."
        + sp(PL("Omitting elective neck irradiation in clinically N0 sinonasal adenoid cystic carcinoma: A propensity score-matched analysis", "Wang", 2022, pmid=34871873, doi="10.1016/j.oraloncology.2021.105653")),
        "Major glands, Qiu Z, et al. Radiol Med 2024;129(2):335-345: 139 patients; 5-year regional failure-free survival 93.2% in cN0; RT improved regional control, and leaving out level III did not raise failures there."
        + sp(PL("Omission of radiotherapy to lymph node level III in patients with cN0 adenoid cystic carcinoma of the major salivary gland: a single center experience", "Qiu", 2024, pmid=38308063, doi="10.1007/s11547-024-01763-5")),
    ], read=[("PubMed (Song)", "https://pubmed.ncbi.nlm.nih.gov/35718010/"), ("PubMed (Wang)", "https://pubmed.ncbi.nlm.nih.gov/34871873/"), ("PubMed (Qiu)", "https://pubmed.ncbi.nlm.nih.gov/38308063/")], tags=[RETRO, ABS]),
    E("Meta-analyses of the cN0 neck", "elective neck dissection in adenoid cystic carcinoma", [
        "Zocchi J, et al. J Clin Med 2022;11(16):4924: 16 studies, 2530 cN0 patients dissected; pooled occult metastases 17%."
        + sp(PL("Occult Neck Metastases in Head and Neck Adenoid Cystic Carcinoma: A Systematic Review and Meta-Analysis", "Zocchi", 2022, pmid=36013166, doi="10.3390/jcm11164924")),
        "Ning C, et al. Cancer Manag Res 2018;10:1677-1685: 18 studies, 2993 patients; nodal metastases 16% (95% CI 13-19%), occult 14% (9-20%), minor gland primaries 25% (11-38%)."
        + sp(PL("Cervical lymph node metastases in salivary gland adenoid cystic carcinoma: a systematic review and meta-analysis", "Ning", 2018, pmid=29970966, doi="10.2147/CMAR.S164677")),
        "Suton P, Luksic I. Int J Oral Maxillofac Surg 2021;50(11):1403-1407: 1934 patients with vs 3083 without elective dissection; 5-year OS no different, OR 0.94, p=0.76."
        + sp(PL("Prognostic value of elective neck dissection in adenoid cystic carcinoma of head and neck: a meta-analysis: A call for randomized trials and international consensus", "Suton", 2021, pmid=33602647, doi="10.1016/j.ijom.2021.01.010")),
        "Database exception: in T3-4 major gland cancer elective dissection went with better 5-year OS, 78.1% vs 70.4%, p=0.041 (NCDB, 2807 patients). Xiao R, et al. Laryngoscope 2019;129(9):2094-2104."
        + sp(PL("The role of elective neck dissection in patients with adenoid cystic carcinoma of the head and neck", "Xiao", 2019, pmid=30667061, doi="10.1002/lary.27814")),
    ], read=[("PubMed (Zocchi)", "https://pubmed.ncbi.nlm.nih.gov/36013166/"), ("PubMed (Ning)", "https://pubmed.ncbi.nlm.nih.gov/29970966/"), ("PubMed (Suton)", "https://pubmed.ncbi.nlm.nih.gov/33602647/"), ("PubMed (Xiao)", "https://pubmed.ncbi.nlm.nih.gov/30667061/")], tags=[META, ABS]),
])

CRT = S("after:Photon_Therapy", "Concurrent chemoradiotherapy", [
    E("Meta-analysis: postoperative chemoradiotherapy vs RT (Young 2026)", "adenoid cystic carcinoma of the head and neck", [
        "8 comparative non-randomised studies, search to May 2026; random-effects models with Hartung-Knapp adjustment.",
        "Young TC, Yap WK, Chang KP, et al. Chemoradiotherapy versus radiotherapy as adjuvant treatment for head and neck adenoid cystic carcinoma: a meta-analysis. Oral Oncol 2026;182:108193."
        + sp(PL("Chemoradiotherapy versus radiotherapy as adjuvant treatment for head and neck adenoid cystic carcinoma: a meta-analysis", "Young", 2026, pmid=42945915, doi="10.1016/j.oraloncology.2026.108193")),
        ("Outcomes (chemoradiotherapy vs RT):", [
            "OS HR 0.99 (95% CI 0.70-1.41), 6 studies, 648 patients.",
            "Disease-free or progression-free survival HR 1.04 (0.81-1.34); distant metastasis-free survival HR 0.95 (0.55-1.63).",
            "Locoregional failure-free survival HR 0.91 (0.32-2.60), imprecise.",
        ]),
        "Conclusion: no support for routine chemotherapy.",
    ], read=[PM(42945915)], tags=[META, ABS]),
    E("Chang Gung matched series (Taiwan; Hsieh)", "postoperative chemoradiotherapy (mostly cisplatin) vs RT", [
        "Retrospective, 91 patients 2000-2013, 33 matched pairs, median dose 66 Gy, median follow-up 71 months.",
        "Hsieh CE, Lin CY, Lee LY, et al. Adding concurrent chemotherapy to postoperative radiotherapy improves locoregional control but not overall survival in patients with salivary gland adenoid cystic carcinoma. Radiat Oncol 2016;11:47."
        + sp(PL("Adding concurrent chemotherapy to postoperative radiotherapy improves locoregional control but Not overall survival in patients with salivary gland adenoid cystic carcinoma-a propensity score matched study", "Hsieh", 2016, pmid=27000157, doi="10.1186/s13014-016-0617-7")),
        "Matched locoregional control 97% vs 79% at 5 years and 97% vs 67% at 8 years, p=0.017; no difference in distant metastasis-free, disease-free or overall survival.",
    ], read=[PM(27000157)], tags=[RETRO, ABS]),
    E("Liposomal doxorubicin and nab-paclitaxel, then chemoradiotherapy (China; Zhang 2026)", "unresectable locally advanced or recurrent/metastatic adenoid cystic carcinoma", [
        "Single-arm phase II, multicentre, 31 evaluable patients 2021-2024: three 21-day cycles, then RT with concurrent nab-paclitaxel if eligible for RT, otherwise 2-3 more cycles. Primary endpoint: response.",
        "Zhang X, Wei J, Chen N, et al. Liposomal doxorubicin plus nab-paclitaxel with/without chemoradiotherapy in head and neck adenoid cystic carcinoma: single-arm phase II study. Signal Transduct Target Ther 2026;11(1)."
        + sp(PL("Liposomal doxorubicin plus nab-paclitaxel with/without chemoradiotherapy in head and neck adenoid cystic carcinoma: single-arm phase II study", "Zhang", 2026, pmid=42285940, doi="10.1038/s41392-026-02725-1")),
        "Response 90.3% (95% CI 74.2-98.0%), complete in 48.4%; median PFS 25.7 months (6.5-44.8); 1-year OS 90.0%; median follow-up 15.7 months. Grade 3 toxicity 25.8%, none higher.",
        "PFS was longer in patients who had chemoradiotherapy (not reached vs 12.8 months), but they were selected by fitness for RT.",
    ], read=[PM(42285940)], tags=[SA2, ABS]),
    E("Definitive cisplatin-based series", "unresectable adenoid cystic carcinoma", [
        "Cetuximab, cisplatin and RT (Hungary, phase II; 9 locally advanced patients, mean dose 65 Gy): median PFS 64 months, 2-year OS 100%. Hitre E, et al. Br J Cancer 2013;109(5):1117-1122."
        + sp(PL("Cetuximab and platinum-based chemoradio- or chemotherapy of patients with epidermal growth factor receptor expressing adenoid cystic carcinoma: a phase II trial", "Hitre", 2013, pmid=23942070, doi="10.1038/bjc.2013.468")),
        "Weekly cisplatin and RT (Seoul, 10 patients): complete remission in 8; median relapse-free survival 34.5 months. Ha H, et al. Korean J Intern Med 2021;36(1):175-181."
        + sp(PL("Role of concurrent chemoradiation on locally advanced unresectable adenoid cystic carcinoma", "Ha", 2021, pmid=32218101, doi="10.3904/kjim.2019.104")),
        "Proton RT with cisplatin (MD Anderson, 9 patients): one local progression at a median of 27 months; one grade 4 optic nerve injury. Bhattasali O, et al. Head Neck 2016;38 Suppl 1:E1472-1480."
        + sp(PL("Definitive proton radiation therapy and concurrent cisplatin for unresectable head and neck adenoid cystic carcinoma: A series of 9 cases and a critical review of the literature", "Bhattasali", 2016, pmid=26561041, doi="10.1002/hed.24262")),
    ], read=[PM(23942070), PM(32218101), PM(26561041)], tags=["Small series", ABS]),
], intro="No randomised trial of chemoradiotherapy was found in adenoid cystic carcinoma. For other salivary cancers see the chemoradiotherapy entries for the whole salivary group on this page.")

RERT = S("after:Photon_Therapy", "Radiosurgery, brachytherapy and reirradiation without carbon ions", [
    E("Mayo Clinic radiosurgery series (Hong)", "single-fraction radiosurgery, definitive, adjuvant, salvage or palliative", [
        "Retrospective, 55 patients, 66 lesions, 61% recurrent.",
        "Hong S, Garces YI, Price KA, et al. Treatment outcomes of single-fraction stereotactic radiosurgery for adenoid cystic carcinoma: a case series of 55 patients. J Neurooncol 2024;166(2):369-376."
        + sp(PL("Treatment outcomes of single-fraction stereotactic radiosurgery for adenoid cystic carcinoma: a case series of 55 patients", "Hong", 2024, pmid=38180687, doi="10.1007/s11060-024-04561-1")),
        "Control inside the 50% isodose 60% at 5 and 33% at 10 years; inside or at the margin only 29% and 13%. Recurrent lesions without external beam RT: local or marginal control 5% at 5 years.",
        "Conclusion: marginal failure was frequent; adding external beam RT may help.",
    ], read=[PM(38180687)], tags=[RETRO, ABS]),
    E("SBRT for perineural spread (MD Anderson and Canada; Lawless 2026)", "head and neck cancers with perineural spread, all histologies", [
        "Retrospective, 36 patients 2015-2025, median follow-up 47.5 months; 2-year local control 72%. All in-field failures were adenoid cystic carcinoma. Grade 3 or higher toxicity 22%.",
        "Lawless AK, Goodman CD, Wang CH, et al. Stereotactic body radiation therapy for head and neck cancers with perineural spread. Head Neck 2026, online first."
        + sp(PL("Stereotactic Body Radiation Therapy for Head and Neck Cancers With Perineural Spread", "Lawless", 2026, pmid=42984456, doi="10.1002/hed.70499")),
    ], read=[PM(42984456)], tags=[RETRO, ABS]),
    E("Reirradiation with IMRT or protons (France; Mahe) and iodine-125 seeds (China; Chen)", "recurrent adenoid cystic carcinoma", [
        "IMRT (3) or protons (7), 10 patients, median maximum CTV dose 64.2 Gy: locoregional failure-free survival 55.6% at 2 and 41% at 3 years; brain necrosis in 2, osteoradionecrosis in 1. Better when the interval was over 2 years. Mahe M, et al. Int J Radiat Biol 2024;100(1):79-86."
        + sp(PL("Curative high-dose reirradiation for patients with recurrent head and neck adenoid cystic carcinomas: outcomes and analysis of patterns of failure", "Mahe", 2024, pmid=37526368, doi="10.1080/09553002.2023.2242934")),
        "Iodine-125 seeds, 21 patients after surgery or external beam RT: local control 68.8% at 3 and 55.1% at 5 years; better with D90 above 137.1 Gy. Chen Y, et al. J Pers Med 2021;11(9):839."
        + sp(PL("Long-Term Outcomes of Personalized Stereotactic Ablative Brachytherapy for Recurrent Head and Neck Adenoid Cystic Carcinoma after Surgery or External Beam Radiotherapy: A 9-Year Study", "Chen", 2021, pmid=34575616, doi="10.3390/jpm11090839")),
    ], read=[PM(37526368), PM(34575616)], tags=[RETRO, ABS]),
], intro="Reirradiation with carbon ions is under Carbon Ion below.")

CHECK_PHOTON = HTML("after:Photon_Therapy", """<h4>Check: figures in three of the older entries below</h4>
<p>The abstracts give different figures from the text below:</p>
<ul>
<li><b>Heidelberg 2006</b> (Munter): the mean follow-up was 22.8 months, not 1.9 months; 3-year recurrence-free survival was 38% (""" + a("https://pubmed.ncbi.nlm.nih.gov/16756669/", "PubMed") + """).</li>
<li><b>Hanover 2004</b> (Kokemueller): mean overall survival was 11.2 years; 4.7 years was the mean survival after tumour progression. No benefit of postoperative RT could be shown (""" + a("https://pubmed.ncbi.nlm.nih.gov/14690656/", "PubMed") + """).</li>
<li><b>MD Anderson 1995</b> (Garden): 95%, 86% and 79% at 5, 10 and 15 years are local control rates, not local recurrence. With positive margins crude control was 40% below 56 Gy and 88% at 56 Gy or more (p=0.006). Skull base and neck failures were uncommon with or without elective treatment, 2% and 3% (""" + a("https://pubmed.ncbi.nlm.nih.gov/7790247/", "PubMed") + """).</li>
</ul>""")

# ============================================================== protons

PROTON_META = S("after:Proton_Therapy", "Particle therapy pooled (protons, carbon ions, neutrons)", [
    E("Meta-analysis of charged particles (Tan 2024)", "protons or carbon ions, adenoid cystic carcinoma of the head and neck", [
        "14 studies, 1297 patients, search to December 2022.",
        "Tan M, Chen Y, Du T, et al. Assessing the impact of charged particle radiation therapy for head and neck adenoid cystic carcinoma: a systematic review and meta-analysis. Technol Cancer Res Treat 2024;23:15330338241246653."
        + sp(PL("Assessing the Impact of Charged Particle Radiation Therapy for Head and Neck Adenoid Cystic Carcinoma: A Systematic Review and Meta-Analysis", "Tan", 2024, pmid=38773763, doi="10.1177/15330338241246653")),
        "Pooled 5-year rates: local control 73% (95% CI 61-85%), PFS 55% (48-62%), OS 77% (73-82%). Untreated primary tumours: 5-year PFS 62% (47-77%), OS 78% (66-91%).",
        "Grade 3 or higher toxicity: acute 22% (13-32%), late 8% (3-13%). No comparison with photons was pooled.",
    ], read=[PM(38773763)], tags=[META, ABS]),
    E("Systematic review by particle (Rohit 2025)", "neutrons, protons, carbon ions", [
        "44 studies (41 retrospective, 3 prospective): 6 neutron, 16 proton, 12 carbon, 10 mixed.",
        "Rohit A, Bates JE, Frank SJ, et al. A systematic review of particle-based treatment modalities for adenoid cystic carcinomas of the head and neck. Radiother Oncol 2025;212:111115."
        + sp(PL("A systematic review of particle-based treatment modalities for adenoid cystic carcinomas of the head and neck", "Rohit", 2025, pmid=40876761, doi="10.1016/j.radonc.2025.111115")),
        "Median 5-year local control: neutrons 57-61%, protons 76%, carbon ions 68.6%. Median 5-year OS with carbon ions 74%.",
        "These are medians of separate series, not a comparison. The authors prefer protons and carbon ions over neutrons.",
    ], read=[PM(40876761)], tags=["Systematic review", ABS]),
])

PROTON = S("after:Proton_Therapy", "Proton series", [
    E("CNAO, Pavia 2017-2022 (Italy; Vischioni)", "protons after surgery or as definitive treatment, adenoid cystic carcinoma", [
        "Retrospective, 129 patients: 74 after R0/R1 and 30 after R2 surgery, 25 definitive; 59.4-74.2 Gy (RBE) in 28-37 fractions; median follow-up 34 months.",
        "Vischioni B, Bonora M, Fontana G, et al. Prognostic factors and clinical outcomes in a large cohort of head and neck adenoid cystic carcinoma patients treated with proton beam therapy: insights from an Italian referral center. Radiother Oncol 2025;213:111143."
        + sp(PL("Prognostic factors and clinical outcomes in a large cohort of head and neck adenoid cystic carcinoma patients treated with proton beam therapy: Insights from an Italian referral center", "Vischioni", 2025, pmid=40957490, doi="10.1016/j.radonc.2025.111143")),
        "5-year local control 84%, disease-free survival 64%, distant metastasis-free survival 66.6%, OS 86.7%. R2 surgery did no better than no surgery for local control (p=0.8).",
        "Toxicity: grade 3 acute in 11 and late in 9 patients; no grade 3 brain necrosis.",
    ], read=[PM(40957490)], tags=[RETRO, ABS]),
    E("University of Florida 2007-2021 (Augustin)", "protons, median 72.6 Gy (RBE), adjuvant (47) or definitive (9)", [
        "Prospective registry of one centre, 56 patients, 30 with concurrent chemotherapy; median follow-up 6.2 years, the longest for protons.",
        "Augustin E, Holtzman AL, Dagan R, et al. Long-term outcomes following definitive or adjuvant proton radiotherapy for adenoid cystic carcinoma. Int J Part Ther 2024;11:100008."
        + sp(PL("Long-Term Outcomes Following Definitive or Adjuvant Proton Radiotherapy for Adenoid Cystic Carcinoma", "Augustin", 2024, pmid=38757074, doi="10.1016/j.ijpt.2024.100008")),
        "5-year locoregional control 88%, disease-free survival 85%, OS 89%. Locoregional control 96% after gross total resection, 81% after subtotal resection, 76% after biopsy.",
        "Clinically significant grade 3 or higher toxicity 15% at 5 years, 23% crude at last follow-up.",
    ], read=[PM(38757074)], tags=[RETRO, ABS]),
    E("Proton Collaborative Group registry 2012-2023 (USA; McGee)", "postoperative (53; median 66 Gy) or definitive (26; median 70 Gy) protons", [
        "Registry, 79 patients, 62% T3-T4, median follow-up 3 years; reirradiation excluded.",
        "McGee LA, Rohit A, Buras M, et al. Proton therapy for head and neck adenoid cystic carcinoma: a multi-institutional review. Int J Part Ther 2026;20:101320."
        + sp(PL("Proton Therapy for Head and Neck Adenoid Cystic Carcinoma: A Multi-institutional Review", "McGee", 2026, pmid=42205853, doi="10.1016/j.ijpt.2026.101320")),
        "3-year locoregional control 98% (95% CI 94.3-100%), PFS 80.5% (70.6-91.7%), OS 89.2% (81.4-97.8%).",
        "Grade 3 toxicity: acute in 16, late in 2 patients; none higher.",
    ], read=[PM(42205853)], tags=[REG, ABS]),
    E("Major salivary gland cancer, all histologies (MD Anderson; Hanania)", "protons, 63 postoperative and 9 definitive", [
        "Prospective observational protocol, 72 patients 2011-2020, median 64 Gy (RBE), unilateral in 99%; median follow-up 30 months.",
        "Hanania AN, Zhang X, Gunn GB, et al. Proton therapy for major salivary gland cancer: clinical outcomes. Int J Part Ther 2021;8(1):261-272."
        + sp(PL("Proton Therapy for Major Salivary Gland Cancer: Clinical Outcomes", "Hanania", 2021, pmid=34285952, doi="10.14338/IJPT-20-00044.1")),
        "2-year local control 96% (95% CI 85-99%), OS 89% (76-95%). Grade 3 dermatitis 21%, grade 2 or higher mucositis 14%; no late grade 3 toxicity.",
    ], read=[PM(34285952)], tags=[RETRO, ABS]),
    E("Paul Scherrer Institute 2001-2017 (Switzerland; Pelak)", "pencil beam protons, 26 after surgery and 9 inoperable", [
        "Retrospective, 35 patients, median follow-up 30 months: 2-year local control 92.2%, PFS 74.3%, OS 88.8%; late grade 3 toxicity 6.1%.",
        "Pelak MJ, Walser M, Bachtiary B, et al. Clinical outcomes of head and neck adenoid cystic carcinoma patients treated with pencil beam-scanning proton therapy. Oral Oncol 2020;107:104752."
        + sp(PL("Clinical outcomes of head and neck adenoid cystic carcinoma patients treated with pencil beam-scanning proton therapy", "Pelak", 2020, pmid=32413727, doi="10.1016/j.oraloncology.2020.104752")),
    ], read=[PM(32413727)], tags=[RETRO, ABS]),
], intro="No randomised comparison of protons with photons was found. The 578-patient multicentre series that compared them is under Overview above.")

# ============================================================== carbon ions

C_RCT = S("after:Carbon_Ion", "Randomised trials of carbon ions: none reported yet", [
    E("ETOILE (France, with CNAO Italy; NCT02838602)", "carbon ions vs photons or protons, inoperable or R2-resected radioresistant cancers (sarcoma, chordoma, adenoid cystic carcinoma)", [
        "Randomised phase III, 250 patients planned; primary endpoint PFS, designed to show a 20% absolute gain at 5 years.",
        "Balosso J, Febvey-Combes O, Iung A, et al. A randomized controlled phase III study comparing hadrontherapy with carbon ions versus conventional radiotherapy - including photon and proton therapy - for the treatment of radioresistant tumors: the ETOILE trial. BMC Cancer 2022;22(1):575."
        + sp(PL("A randomized controlled phase III study comparing hadrontherapy with carbon ions versus conventional radiotherapy - including photon and proton therapy - for the treatment of radioresistant tumors: the ETOILE trial", "Balosso", 2022, pmid=35606739, doi="10.1186/s12885-022-09564-7")),
        "Status: listed among studies open to enrolment in a review of registries (search December 2025 to February 2026). No results found.",
    ], read=[PM(35606739), ("Registry review, PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13675797")], tags=["No results yet"]),
    E("ACCO (Heidelberg; NCT04214366)", "carbon ions alone vs photon IMRT plus carbon ion boost, node-negative adenoid cystic carcinoma", [
        "Randomised phase II, 314 patients planned. Carbon ions 51 Gy (RBE) in 17 fractions plus 15 Gy (RBE) in 5 vs IMRT 50 Gy in 25 plus carbon ions 24 Gy (RBE) in 8. Primary endpoint: local control at 5 years.",
        "Lang K, Adeberg S, Harrabi S, et al. Adenoid cystic carcinoma and carbon ion only irradiation (ACCO): study protocol for a prospective, open, randomized, two-armed, phase II study. BMC Cancer 2021;21(1):812."
        + sp(PL("Adenoid cystic Carcinoma and Carbon ion Only irradiation (ACCO): Study protocol for a prospective, open, randomized, two-armed, phase II study", "Lang", 2021, pmid=34266402, doi="10.1186/s12885-021-08473-5")),
        "Status: recruiting (listing updated November 2026). No results found. Both arms contain carbon ions, so it will not test them against photons.",
    ], read=[PM(34266402), ("CenterWatch listing", "https://www.centerwatch.com/clinical-trials/listings/NCT04214366/adenoid-cystic-carcinoma-and-carbon-ion-only-irradiation")], tags=["No results yet"]),
])

C_PROSP = S("after:Carbon_Ion", "Prospective carbon ion trials and comparisons", [
    E("COSMIC (Heidelberg)", "IMRT with carbon ion boost, malignant salivary gland tumours, R1, R2 or inoperable", [
        "Single-arm phase II, 54 patients 2010-2011 (53 evaluable; 89% adenoid cystic, 57% T4): carbon ions 24 Gy (RBE), then IMRT 50 Gy. Primary endpoint: grade 3 mucositis. Median follow-up 42 months.",
        "Jensen AD, Nikoghosyan AV, Lossner K, et al. COSMIC: a regimen of intensity modulated radiation therapy plus dose-escalated, raster-scanned carbon ion boost for malignant salivary gland tumors: results of the prospective phase 2 trial. Int J Radiat Oncol Biol Phys 2015;93(1):37-46."
        + sp(PL("COSMIC: A Regimen of Intensity Modulated Radiation Therapy Plus Dose-Escalated, Raster-Scanned Carbon Ion Boost for Malignant Salivary Gland Tumors: Results of the Prospective Phase 2 Trial", "Jensen", 2015, pmid=26279022, doi="10.1016/j.ijrobp.2015.05.013")),
        "3-year locoregional control 81.9%, PFS 57.9%, OS 78.4%; no difference by resection status. 55% of failures were distant.",
        "Toxicity: grade 3 mucositis 26%; hearing impairment 25%; one grade 4 carotid haemorrhage; grade 1 brain necrosis 6%.",
        "Conclusion: tolerable; the authors question mutilating surgery and warn that more dose may harm vessels.",
    ], read=[PM(26279022)], tags=[SA2, ABS]),
    E("ACCEPT (Heidelberg; NCT01192087)", "cetuximab with IMRT and carbon ion boost, non-metastatic adenoid cystic carcinoma", [
        "Single-arm phase I/II, 23 patients 2012-2017: weekly cetuximab, carbon ions 24 Gy (RBE) in 8 fractions, then IMRT 54 Gy. Median follow-up 38.5 months.",
        "Adeberg S, Akbaba S, Lang K, et al. The phase 1/2 ACCEPT trial: concurrent cetuximab and intensity modulated radiation therapy with carbon ion boost for adenoid cystic carcinoma of the head and neck. Int J Radiat Oncol Biol Phys 2020;106(1):167-173."
        + sp(PL("The Phase 1/2 ACCEPT Trial: Concurrent Cetuximab and Intensity Modulated Radiation Therapy with Carbon Ion Boost for Adenoid Cystic Carcinoma of the Head and Neck", "Adeberg", 2020, pmid=31586664, doi="10.1016/j.ijrobp.2019.09.036")),
        "3-year disease-free survival 67%, median OS 54 months; in-field relapse 22%, distant metastases 26%.",
        "Toxicity: grade 3 mucositis 48%, dermatitis 22%, rash 17%; no grade 4-5. The predefined feasibility criterion was not met.",
    ], read=[PM(31586664)], tags=[SA2, ABS]),
    E("Heidelberg pilot project, long-term: carbon boost vs photons (Jensen 2015)", "inoperable or subtotally resected adenoid cystic carcinoma, at least 90% T4; later report of the 2005 comparison below", [
        "Non-randomised, allocated by beam availability: IMRT 54 Gy plus carbon ions 18 Gy (RBE) (n=58) vs IMRT or stereotactic photons, median 66 Gy (n=37). Median follow-up 74 and 63 months.",
        "Jensen AD, Nikoghosyan AV, Poulakis M, et al. Combined intensity-modulated radiotherapy plus raster-scanned carbon ion boost for advanced adenoid cystic carcinoma of the head and neck results in superior locoregional control and overall survival. Cancer 2015;121(17):3001-3009."
        + sp(PL("Combined intensity-modulated radiotherapy plus raster-scanned carbon ion boost for advanced adenoid cystic carcinoma of the head and neck results in superior locoregional control and overall survival", "Jensen", 2015, pmid=26043145, doi="10.1002/cncr.29443")),
        "5-year locoregional control 59.6% vs 39.9%, PFS 48.4% vs 27%, OS 76.5% vs 58.7%, all significant according to the authors.",
        "The carbon group also had a higher total dose. Relapses stayed mostly in the field.",
    ], read=[PM(26043145)], tags=["Non-randomised comparison", ABS]),
    E("Gunma prospective study (Japan; UMIN000007886)", "carbon ions alone, non-squamous head and neck cancer, 60% adenoid cystic", [
        "Prospective observational, 35 patients, 57.6-64.0 Gy (RBE) in 16 fractions; primary endpoint 3-year local control; median follow-up 39 months.",
        "Shirai K, Saitoh JI, Musha A, et al. Prospective observational study of carbon-ion radiotherapy for non-squamous cell carcinoma of the head and neck. Cancer Sci 2017;108(10):2039-2044."
        + sp(PL("Prospective observational study of carbon-ion radiotherapy for non-squamous cell carcinoma of the head and neck", "Shirai", 2017, pmid=28730646, doi="10.1111/cas.13325")),
        "3-year local control 93%, OS 88%. Late mucositis grade 2 in 11 patients and grade 3 in one.",
    ], read=[PM(28730646)], tags=["Prospective cohort", ABS]),
])

C_SERIES = S("after:Carbon_Ion", "Large carbon ion series", [
    E("Heidelberg series, IMRT with carbon ion boost", "adenoid cystic carcinoma by site", [
        "All sites 1998-2013: 309 patients, 60% T4, 71% gross disease, median follow-up 33.9 months. Local control 83.7% at 3 and 58.5% at 5 years; 5-year PFS 56.1%, OS 74.6%; no effect of margin status. Jensen AD, et al. Radiother Oncol 2016;118(2):272-280."
        + sp(PL("High-LET radiotherapy for adenoid cystic carcinoma of the head and neck: 15 years' experience with raster-scanned carbon ion therapy", "Jensen", 2016, pmid=26164774, doi="10.1016/j.radonc.2015.05.010")),
        "Major glands 2009-2019: 207 patients, 85% postoperative, median follow-up 50 months. 5-year local control 84%, PFS 56%, OS 83%; worse with gross disease and higher T stage. Akbaba S, et al. Front Oncol 2020;10:593379."
        + sp(PL("Large German Multicenter Experience on the Treatment Outcome of 207 Patients With Adenoid Cystic Carcinoma of the Major Salivary Glands", "Akbaba", 2020, pmid=33262950, doi="10.3389/fonc.2020.593379")),
        "Sinonasal 2009-2019: 227 patients, median follow-up 50 months. 3-year local control 79% with primary and 82% with postoperative RT (p=0.33); late grade 3 toxicity 6% vs 17% (p&lt;0.001). Akbaba S, et al. Cancers 2019;11(11):1705."
        + sp(PL("Treatment Outcome of 227 Patients with Sinonasal Adenoid Cystic Carcinoma (ACC) after Intensity Modulated Radiotherapy and Active Raster-Scanning Carbon Ion Boost: A 10-Year Single-Center Experience", "Akbaba", 2019, pmid=31683896, doi="10.3390/cancers11111705")),
        "Nasopharynx 2009-2018: 59 patients, median follow-up 32 months. 5-year local control 49%, OS 69%; 11 of 19 recurrences at the margin where critical structures were spared. Akbaba S, et al. Oral Oncol 2019;91:39-46."
        + sp(PL("Results of a combination treatment with intensity modulated radiotherapy and active raster-scanning carbon ion boost for adenoid cystic carcinoma of the minor salivary glands of the nasopharynx", "Akbaba", 2019, pmid=30926061, doi="10.1016/j.oraloncology.2019.02.019")),
    ], read=[("PubMed (all sites)", "https://pubmed.ncbi.nlm.nih.gov/26164774/"), ("PubMed (major glands)", "https://pubmed.ncbi.nlm.nih.gov/33262950/"), ("PubMed (sinonasal)", "https://pubmed.ncbi.nlm.nih.gov/31683896/"), ("PubMed (nasopharynx)", "https://pubmed.ncbi.nlm.nih.gov/30926061/")], tags=[RETRO, ABS]),
    E("J-CROS 1402 HN (Japan, 4 centres)", "carbon ions alone", [
        "Adenoid cystic, 289 patients 2003-2014, 69% T4, median 64 Gy (RBE) in 16 fractions, median follow-up 30 months. 5-year local control 68%, PFS 44%, OS 74%. Late grade 3 or higher toxicity 15%, mostly jaw osteonecrosis; two deaths from bleeding ulcers in nasopharyngeal tumours. Sulaiman NS, et al. Int J Radiat Oncol Biol Phys 2018;100(3):639-646."
        + sp(PL("Multicenter Study of Carbon-Ion Radiation Therapy for Adenoid Cystic Carcinoma of the Head and Neck: Subanalysis of the Japan Carbon-Ion Radiation Oncology Study Group (J-CROS) Study (1402 HN)", "Sulaiman", 2018, pmid=29413278, doi="10.1016/j.ijrobp.2017.11.010")),
        "Major salivary gland cancers, all histologies, 69 patients (48% adenoid cystic), median follow-up 32.7 months. 3-year local control 81%, OS 94%; late grade 3 toxicity in 2, none higher. Hayashi K, et al. Cancer Sci 2018;109(5):1576-1582."
        + sp(PL("A retrospective multicenter study of carbon-ion radiotherapy for major salivary gland carcinomas: Subanalysis of J-CROS 1402 HN", "Hayashi", 2018, pmid=29493851, doi="10.1111/cas.13558")),
    ], read=[("PubMed (adenoid cystic)", "https://pubmed.ncbi.nlm.nih.gov/29413278/"), ("PubMed (major glands)", "https://pubmed.ncbi.nlm.nih.gov/29493851/")], tags=[RETRO, ABS]),
    E("NIRS (Japan)", "carbon ions alone in 16 fractions", [
        "Adenoid cystic, 100 patients, 57.6 or 64.0 Gy (RBE), median follow-up 60 months. 5-year local control 68.6%, OS 74.8%; dose (p=0.001) and tumour volume (p=0.002) predicted local control; solid pattern predicted worse OS but not local control. Ikawa H, et al. Radiother Oncol 2017;123(3):387-393."
        + sp(PL("Prognostic factors of adenoid cystic carcinoma of the head and neck in carbon-ion radiotherapy: The impact of histological subtypes", "Ikawa", 2017, pmid=28528680, doi="10.1016/j.radonc.2017.04.026")),
        "Locally advanced parotid cancer, all histologies, 46 patients, median follow-up 62 months. 5-year local control 74.5%, OS 70.1%; no new facial palsy in 25 of 30. Koto M, et al. Head Neck 2017;39(4):724-729."
        + sp(PL("Definitive carbon-ion radiotherapy for locally advanced parotid gland carcinomas", "Koto", 2017, pmid=28006083, doi="10.1002/hed.24671")),
    ], read=[("PubMed (Ikawa)", "https://pubmed.ncbi.nlm.nih.gov/28528680/"), ("PubMed (Koto)", "https://pubmed.ncbi.nlm.nih.gov/28006083/")], tags=[RETRO, ABS]),
    E("Protons vs carbon ions (Hyogo, Japan; Takagi)", "particle therapy alone, 40 patients each, adenoid cystic carcinoma", [
        "Retrospective, 80 patients 2002-2012, mostly 65.0 GyE in 26 fractions, median follow-up 38 months.",
        "Takagi M, Demizu Y, Hashimoto N, et al. Treatment outcomes of particle radiotherapy using protons or carbon ions as a single-modality therapy for adenoid cystic carcinoma of the head and neck. Radiother Oncol 2014;113(3):364-370."
        + sp(PL("Treatment outcomes of particle radiotherapy using protons or carbon ions as a single-modality therapy for adenoid cystic carcinoma of the head and neck", "Takagi", 2014, pmid=25467004, doi="10.1016/j.radonc.2014.11.031")),
        "5-year local control 75%, PFS 39%, OS 63%; no significant difference between protons and carbon ions. Late grade 3 or higher toxicity 26%, with 3 fatal bleeds from nasopharyngeal ulcers.",
    ], read=[PM(25467004)], tags=[RETRO, ABS]),
    E("Shanghai Proton and Heavy Ion Center", "protons, carbon ions or both", [
        "Major salivary gland cancers, newly diagnosed, 82 patients 2015-2022: 3-year locoregional control 97.2%, PFS 81.3%, OS 94.3%. Huang Q, et al. BMC Cancer 2025;25(1):452."
        + sp(PL("Clinical outcomes of particle beam radiation therapy for patients with newly-diagnosed major salivary gland tumors", "Huang", 2025, pmid=40082821, doi="10.1186/s12885-025-13846-1")),
        "Nasopharyngeal adenoid cystic, 26 patients, mostly protons plus carbon boost, median follow-up 46.95 months: 4-year local control 84.6%, OS 91.7%; one grade 4 loss of vision. Hu W, et al. BMC Cancer 2024;24(1):742."
        + sp(PL("Long-term outcomes after particle radiation therapy in patients with nasopharyngeal adenoid cystic carcinoma", "Hu", 2024, pmid=38890585, doi="10.1186/s12885-024-12471-8")),
        "Sinonasal adenoid cystic, 38 patients, median follow-up 27.2 months: 3-year local control 90.0%, OS 96.7%; one fatal haemorrhage. Hu W, et al. Front Oncol 2020;10:572493."
        + sp(PL("Particle Beam Radiation Therapy for Adenoid Cystic Carcinoma of the Nasal Cavity and Paranasal Sinuses", "Hu", 2020, pmid=33102230, doi="10.3389/fonc.2020.572493")),
    ], read=[("PubMed (major glands)", "https://pubmed.ncbi.nlm.nih.gov/40082821/"), ("PubMed (nasopharynx)", "https://pubmed.ncbi.nlm.nih.gov/38890585/"), ("PubMed (sinonasal)", "https://pubmed.ncbi.nlm.nih.gov/33102230/")], tags=[RETRO, ABS]),
    E("Perineural spread on MRI and marginal relapse (Gunma; Musha 2025)", "carbon ions, 57.6 or 64.0 Gy (RBE) in 16 fractions", [
        "Retrospective, 74 patients 2010-2022, median follow-up 46.4 months: 5-year local control 67.6%, PFS 47.7%, OS 79.0%. Perineural spread went with worse local control (p=0.005) and PFS (p=0.013), not OS.",
        "Musha A, Kubo N, Kawamura H, et al. Impact of perineural tumor spread in head and neck adenoid cystic carcinoma for carbon-ion radiotherapy. Clin Transl Radiat Oncol 2025;52:100928."
        + sp(PL("Impact of perineural tumor spread in head and neck adenoid cystic carcinoma for carbon-ion radiotherapy", "Musha", 2025, pmid=39995853, doi="10.1016/j.ctro.2025.100928")),
    ], read=[PM(39995853)], tags=[RETRO, ABS]),
])

C_RERT = S("after:Carbon_Ion", "Reirradiation with carbon ions", [
    E("Heidelberg 2010-2013 (Jensen)", "recurrent adenoid cystic carcinoma, inoperable in 43 of 52", [
        "Retrospective, 52 patients, median 51 GyE of carbon ions, median interval 61 months, median cumulative dose 128 Gy BED; median follow-up 14 months.",
        "Jensen AD, Poulakis M, Nikoghosyan AV, et al. Re-irradiation of adenoid cystic carcinoma: analysis and evaluation of outcome in 52 consecutive patients treated with raster-scanned carbon ion therapy. Radiother Oncol 2015;114(2):182-188."
        + sp(PL("Re-irradiation of adenoid cystic carcinoma: analysis and evaluation of outcome in 52 consecutive patients treated with raster-scanned carbon ion therapy", "Jensen", 2015, pmid=25640299, doi="10.1016/j.radonc.2015.01.002")),
        "Response 56.6%; 1-year local control 70.3%. Tissue necrosis in 2 patients, grade 4 bleeding in one. 13 of 18 local relapses were in the field.",
    ], read=[PM(25640299)], tags=[RETRO, ABS]),
    E("CNAO S14/2012C (Italy; Vischioni)", "inoperable recurrent salivary gland tumours, 74.5% adenoid cystic", [
        "Phase II protocol, 51 consecutive patients 2013-2016; median 60 Gy (RBE) at a mean of 3 Gy per fraction after a median of 60 Gy photons; median follow-up 19 months.",
        "Vischioni B, Dhanireddy B, Severo C, et al. Reirradiation of salivary gland tumors with carbon ion radiotherapy at CNAO. Radiother Oncol 2020;145:172-177."
        + sp(PL("Reirradiation of salivary gland tumors with carbon ion radiotherapy at CNAO", "Vischioni", 2020, pmid=32044529, doi="10.1016/j.radonc.2020.01.004")),
        "PFS 71.7% at 1 and 52.2% at 2 years; OS 90.2% and 64%. Grade 3 toxicity: acute 3.9%, late 17.5%.",
    ], read=[PM(32044529)], tags=[SA2, ABS]),
])

CHECK_CARBON = HTML("after:Carbon_Ion", """<h4>Check: Heidelberg feasibility trial 2003, below</h4>
<p>The abstract gives local control of 80.8% at 1 year and 64.6% at 3 years; the text below prints 65% for both. Acute side effects above grade 2 were seen in 2 of 16 patients, not in none; there were no late effects above grade 2. Source: """ + a("https://pubmed.ncbi.nlm.nih.gov/12738314/", "Schulz-Ertner, Int J Radiat Oncol Biol Phys 2003 (PubMed)") + """.</p>""")

BOXES = [
    (P, WHO), (P, STAGING9), (P, STAGING_EV), (P, STAGING8),
    (P, ASCO), (P, ESMO), (P, GERMAN), (P, FRENCH), (P, UK), (P, CTV),
    (P, NEUTRON),
    (P, GL_ACC), (P, OUTCOME), (P, METS), (P, SYST_RCT), (P, SYST_2),
    (P, PORT), (P, VOLUMES), (P, CRT), (P, RERT), (P, CHECK_PHOTON),
    (P, PROTON_META), (P, PROTON),
    (P, C_RCT), (P, C_PROSP), (P, C_SERIES), (P, C_RERT), (P, CHECK_CARBON),
]

NAMES = {P: ["AJCC Version 9 / UICC 9th edition staging", "WHO 5th edition", "ASCO 2021", "ESMO-EURACAN 2022", "German S3 2025", "Onkopedia 2026", "REFCOR 2024 and 2026", "SFRO 2025", "UK 2024",
             "International CTV consensus 2026", "Adenoid cystic carcinoma: postoperative RT meta-analysis (Scarpa)", "NCDB and SEER analyses", "chemoradiotherapy meta-analysis (Young 2026)", "elective neck meta-analyses",
             "8-centre craniofacial series (Ferrari 2026)", "neutron series", "proton series (CNAO, Florida, PCG, MD Anderson, PSI)", "COSMIC", "ACCEPT", "Heidelberg carbon ion series", "J-CROS 1402 HN", "NIRS", "SPHIC",
             "ETOILE and ACCO (no results yet)", "carbon ion reirradiation", "axitinib vs observation", "pembrolizumab with or without RT", "VEGFR inhibitor meta-analysis", "lenvatinib", "rivoceranib", "axitinib-avelumab",
             "ACCURACY (AL101)", "177Lu-PSMA pilots", "amivantamab", "chidamide-cisplatin", "emiltatug ledadotin"]}

NEWS = {P: [
    "<b>Staging:</b> AJCC Version 9 / UICC 9th edition, effective 1 January 2026, stages major and minor salivary cancers together; N1 is 1-3 nodes without extranodal extension, N2 more than 3 nodes or any extranodal extension, and stage IV means M1 only.",
    "<b>Guidelines:</b> ASCO 2021, the German S3 guideline 2025 and Onkopedia 2026 advise postoperative RT for every resected adenoid cystic carcinoma; an international consensus on postoperative target volumes was published in 2026.",
    "<b>Adenoid cystic, postoperative RT:</b> no randomised trial; a meta-analysis of 8 studies found better 5-year local control (OR 3.37) without a significant OS gain.",
    "<b>Adenoid cystic, chemoradiotherapy:</b> a 2026 meta-analysis of 8 studies found no gain in OS over postoperative RT alone (HR 0.99).",
    "<b>Particles:</b> no randomised results; ETOILE (carbon ions vs photons or protons) and ACCO are running. Pooled 5-year local control with protons or carbon ions is 73%.",
    "<b>Adenoid cystic, systemic:</b> axitinib delayed progression against observation in the first randomised phase II (median PFS 10.8 vs 2.8 months), with no response and no proven OS gain.",
]}

UNREADABLE = [
    "NCCN Head and Neck Cancers: needs a login; only what other papers cite is reported.",
    "German S3 guideline 2025: text readable only up to recommendation 4.32; recommendations on dose, particle therapy, chemoradiotherapy, neck irradiation, metastases and follow-up not read.",
    "International CTV guideline (Biau 2026), REFCOR 2024 and 2026, SFRO 2025: abstracts only.",
    "ASCO 2021: journal page did not open; wording and grades from the Guideline Central summary.",
    "ASCO 2025 abstract 6103 (lenvatinib plus pembrolizumab, salivary gland cancer): page did not open; left out.",
]

NO_RESULTS = [
    "ETOILE (NCT02838602), randomised phase III, carbon ions vs photons or protons: open to enrolment in a registry review of December 2025 to February 2026 (PMC13675797).",
    "ACCO (NCT04214366), randomised phase II, carbon ions alone vs photons plus carbon boost: recruiting, CenterWatch listing updated November 2026.",
    "Iodine-125 seeds vs IMRT for inoperable salivary cancer (NCT02048254), randomised, 90 patients planned: protocol only (BMC Cancer 2016;16:193, PMID 26951097); no result found.",
    "177Lu-PNT2002 in PSMA-positive adenoid cystic carcinoma (NCT06322576): protocol posted on ClinicalTrials.gov; no result found.",
    "EMBLEM-1 (NCT05377996), phase II part of emiltatug ledadotin in adenoid cystic carcinoma: running (OncLive, June 2026).",
]

ERRORS = [
    "Salivary_gland, Photon Therapy, Heidelberg 2006 (PMID 16756669): page says median follow-up 1.9 months; abstract says mean 22.8 months. Check box added.",
    "Salivary_gland, Photon Therapy, Hanover 2004 (PMID 14690656): page says mean OS 4.7 years; abstract says mean OS 11.2 years, 4.7 years is survival after progression. Check box added.",
    "Salivary_gland, Photon Therapy, MD Anderson 1995 (PMID 7790247): page says LR (local recurrence) 95/86/79%; these are local control rates. Check box added.",
    "Salivary_gland, Carbon Ion, feasibility 2003 (PMID 12738314): page says 1-year LC 65% and no grade 3+ acute toxicity; abstract says 80.8% at 1 year and acute effects above grade 2 in 2 patients. Check box added.",
    "Salivary_gland, Staging: AJCC 7th edition, two editions out of date; Version 9 and 8th edition boxes added.",
    "Salivary_gland, Adjuvant Radiation, Memorial Sloan Kettering matched pairs 1990 (PMID 2306346): page gives 5-year survival for stage III-IV as 51.3% vs 16.8%; in the abstract these are local control, and determinate survival was 51.2% vs 9.5%. NOT boxed here (other module's section).",
    "Salivary_gland, Neutron Therapy, RTOG-MRC final report 1993 (PMID 8407397): page gives 10-year OS 25% neutrons vs 15% photons; the abstract prints 'no improvement in overall survival (15% vs. 25%)' in the order neutrons, photons, so the page probably has the arms reversed. The abstract does not label the arms; full text not read. NOT boxed here (other module's section).",
    "Salivary_gland, Neutron Therapy, comment 'only randomized trial': still the only one with results in salivary cancer RT that was found here, but others have been registered (see NO_RESULTS).",
]
