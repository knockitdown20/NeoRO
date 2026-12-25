"""NET guidelines module (December 2026): WHO grading and guideline boxes for Neuroendocrine/Overview; AJCC TNM
tables (8th edition / Version 9) and ENETS guidance for Carcinoid/GI_Carcinoid, Carcinoid/Appendix and
Pancreatic_Endocrine_Neoplasm; evidence on surgery for appendiceal NET.

Every number was read at its source on 25 December 2026; audit notes in the session's notes/ne_net_guidelines.md.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG  # noqa: F401


def table(caption, header, rows):
    """Simple wikitable: header is a list of cells, rows a list of lists; the first cell of a row is a th."""
    h = "<tr>" + "".join(f"<th>{c}</th>" for c in header) + "</tr>"
    b = "".join("<tr>" + f"<th>{r[0]}</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


def src(*links):
    return '<p class="src">Read at: ' + "; ".join(a(u, l) for l, u in links) + ".</p>"


# ------------------------------------------------------------------ sources used more than once
V9_PMC = ("Chauhan 2024, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11938941")
V9_FACS = ("AJCC 2024 Version 9 webinar handout (facs.org PDF)", "https://www.facs.org/media/pxxj2ne2/2024_ajcc-staging-insights-into-new-2024-version-9-protocols_handouts.pdf")
V9_DATE = ("Wu 2024, abstract (date of implementation)", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-39004990")
PDQ = ("NCI PDQ, GI neuroendocrine tumours (8th edition tables)", "https://www.cancer.gov/cancertopics/pdq/treatment/gastrointestinalcarcinoid/healthprofessional/page7")
ACS = ("American Cancer Society, GI NET stages (stage groups, 8th edition)", "https://www.cancer.org/cancer/types/gastrointestinal-carcinoid-tumor/detection-diagnosis-staging/staged.html")
CAP_CR = ("CAP protocol, colorectal NET 5.0.0.0 (AJCC Version 9)", "https://documents.cap.org/protocols/ColoRectal.NET_5.0.0.0.REL_CAPCP.pdf")
CAP_APP = ("CAP protocol, appendix NET 5.0.0.0 (AJCC Version 9)", "https://documents.cap.org/protocols/Appendix.NET_5.0.0.0.REL_CAPCP.pdf")
CAP_PANC = ("CAP protocol, endocrine pancreas 5.0.1.0 (AJCC Version 9)", "https://documents.cap.org/protocols/Panc.Endo_5.0.1.0.REL_CAPCP.pdf")
V9_CIT = ("Chauhan A, CA Cancer J Clin 2024;74(4):359-367" + sp(PL(
    "Critical updates in neuroendocrine tumors: Version 9 American Joint Committee on Cancer staging system for gastroenteropancreatic neuroendocrine tumors",
    "Chauhan", 2024, pmid=38685134)))
EDITION = ("<b>Edition in use:</b> AJCC Version 9 for well-differentiated NET of the digestive tract and pancreas is in use from January 2024 (released October 2023; the dates are "
           "printed for the gastric chapter, and the AJCC handout presents all six sites together as 2024 protocols). It replaces the 8th edition (2017). ")
V7 = "The 7th edition (2009) tables printed in the original text of this page are out of date. "
MCAT = "M1a liver only; M1b at least one extrahepatic site (e.g. lung, ovary, non-regional node, peritoneum, bone); M1c both"

# ------------------------------------------------------------------ Overview: WHO grading
WHO = HTML("after:Background",
    "<h4>WHO classification and grading (2019, kept in 2022)</h4>"
    + table("Epithelial neuroendocrine neoplasms of the gastrointestinal tract and pancreas, WHO 5th edition 2019",
            ["Class", "Differentiation", "Mitoses per 2 mm&sup2;", "Ki-67 index"],
            [["NET G1", "Well differentiated", "&lt;2", "&lt;3%"],
             ["NET G2", "Well differentiated", "2-20", "3-20%"],
             ["NET G3", "Well differentiated", "&gt;20", "&gt;20%"],
             ["NEC, small-cell or large-cell type", "Poorly differentiated", "&gt;20", "&gt;20%"],
             ["MiNEN (mixed neuroendocrine-non-neuroendocrine neoplasm)", "Well or poorly differentiated", "Variable", "Variable"]])
    + "<ul><li>If mitoses and Ki-67 point to different grades, the higher grade is assigned. Mitoses are counted in 50 fields of 0.2 mm&sup2; and given per 2 mm&sup2;.</li>"
    "<li>The main change against the older two-tier wording is NET G3: well-differentiated tumours with Ki-67 above 20% are no longer counted as carcinoma. NEC is high grade by definition and is not graded.</li>"
    "<li>WHO 2022 (5th edition, endocrine volume) keeps the split between well-differentiated NET, generally graded G1-G3 by proliferation, and NEC (Rindi G, Endocr Pathol 2022;33:115-154"
    + sp(PL("Overview of the 2022 WHO Classification of Neuroendocrine Neoplasms", "Rindi", 2022, doi="10.1007/s12022-022-09708-2")) + "; abstract read).</li></ul>"
    + src(("WHO 2019 table in PMC9030061", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9030061/table/cancers-14-02028-t001"),
          ("same in PMC10047148", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10047148/table/cancers-15-01861-t001"),
          ("PMC10922891", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10922891/table/T2"),
          ("WHO 2022 overview, abstract", "https://link.springer.com/content/pdf/10.1007/s12022-022-09708-2.pdf")))

CAP_DUO = ("CAP protocol, duodenum and ampulla NET 2.0.0.1 (AJCC Version 9)", "https://documents.cap.org/protocols/DuodAmp.NET_2.0.0.1.REL_CAPCP.pdf")
PDQ_P = ("NCI PDQ, pancreatic NET (8th edition stage groups; University of Michigan Health copy)", "https://uofmhealth.org/health-library/ncicdr0000062794")
GRADES_ENETS = "Grades as printed: level of evidence, then strength of recommendation. "
NEC_PAGE = wiki("Extrapulmonary_high_grade_neuroendocrine_tumors", "extrapulmonary high-grade page")

NETTER1 = GR("NETTER-1 (Strosberg 2017)", "Phase 3 Trial of 177Lu-Dotatate for Midgut Neuroendocrine Tumors", "Strosberg", 2017, pmid=28076709, doi="10.1056/NEJMoa1607427")
NETTER2 = GR("NETTER-2 (Singh 2024)", "[177Lu]Lu-DOTA-TATE plus long-acting octreotide versus high-dose long-acting octreotide for the treatment of newly diagnosed, advanced grade 2-3, well-differentiated, gastroenteropancreatic neuroendocrine tumours (NETTER-2)", "Singh", 2024, pmid=38851203)


def cit(authors_etc, title, first, year, pmid=None, doi=None):
    return authors_etc + sp(PL(title, first, year, pmid=pmid, doi=doi))


# ------------------------------------------------------------------ Overview: guidelines
SUMMARY = HTML("after:Official_Guidelines",
    "<h4>What current NET guidelines say about radiotherapy</h4><ul>"
    "<li><b>Radioligand therapy (PRRT, 177Lu-DOTATATE):</b> all guidelines read recommend it for SSTR-positive midgut NET progressing on a somatostatin analogue (ESMO 2020 [I, A]; ENETS 2024 A-1b; NANETS/SNMMI 2020 score 9; ASCO 2023; NICE TA539). "
    "For pancreatic NET it is one of several options after progression, with no agreed order. "
    "First-line use in G2-3 disease appears in the ENETS 2025 position statement on G3 NET, but most guidelines read were written before or without NETTER-2, and the EU application for newly diagnosed disease was withdrawn in May 2025.</li>"
    "<li><b>External beam radiotherapy and SBRT:</b> no NET-specific guideline from ASTRO, ESTRO or ARS was found in this search. ESMO 2020 and the ENETS papers on gastroduodenal, pancreatic and small-intestinal NET give no recommendation on external beam treatment. "
    "NANETS 2020 (pancreas) does not support routine adjuvant radiotherapy and accepts palliative radiotherapy, mainly for bone metastases; NANETS 2023 finds no role for neoadjuvant radiotherapy in G3 NET; ENETS 2025 accepts SBRT for selected lung carcinoids and mentions it for oligometastatic G3 NET.</li>"
    "<li><b>Neuroendocrine carcinoma</b> is the exception, where chemoradiotherapy is part of the guidance: see the " + NEC_PAGE + ".</li>"
    "</ul>")

ESMO = G("after:Official_Guidelines", "ESMO 2020: gastroenteropancreatic neuroendocrine neoplasms", [
    ("PRRT, midgut NET:", "recommended second line after progression on a somatostatin analogue (SSA)." + refs(NETTER1), "I, A"),
    ("PRRT, pancreatic NET:", "to be used after failure of approved therapies.", "III, A"),
    ("PRRT, NET G3:", "may be considered in carefully selected patients.", "IV, C"),
    ("SSA with PRRT:", "combination not recommended in non-functioning NET [IV, C]; SSA should be combined with PRRT in functioning tumours (carcinoid syndrome), to prevent worsening symptoms [II, A].", ""),
    ("Carcinoid syndrome:", "PRRT may improve diarrhoea in progressive disease.", "II, B"),
    ("Liver metastases:", "vascular and ablative locoregional treatments are valid options.", "V, C"),
    ("Non-functioning pancreatic NET up to 2 cm:", "a conservative approach with yearly high-quality imaging is suggested.", "IV, B"),
    ("External beam radiotherapy:", "not mentioned in the guideline.", ""),
], cit("Pavel M, Ann Oncol 2020;31(7):844-860", "Gastroenteropancreatic neuroendocrine neoplasms: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Pavel", 2020)
   + ". No newer full ESMO guideline for this group was found up to December 2026. Read at: " + a("https://repub.eur.nl/pub/127609/Repub_127609.pdf", "Erasmus University repository, full text") + "; "
   + a("https://www.esmo.org/guidelines/endocrine-and-neuroendocrine-cancers/neuroendocrine-gastroenteropancreatic-tumours", "ESMO guideline page") + ".")

ENETS_SI = "https://cris.fau.de/publications/325750163"
ENETS_LA = "https://iris.unisr.it/retrieve/91b566f9-3b12-46be-b5ad-95e907e7bbfe/J%20Neuroendocrinology%20-%202025%20-%20Tesselaar%20-%20Controversies%20in%20NEN%20An%20ENETS%20position%20statement%20on%20the%20management%20of%20locally.pdf"
ENETS_LUNG = "https://iris.unimore.it/retrieve/725fb0cb-d1ab-4ed8-a81f-fad26659211c/J%20Neuroendocrinology%20-%202026%20-%20Baudin%20-%20European%20Society%20of%20Neuroendocrine%20Tumors%20%20ENETS%20%202025%20guidance%20paper%20for%20lung%20and.pdf"
ENETS_CR = "https://cris.unibo.it/retrieve/0b2f795d-557d-4bbb-9fcd-fba65063b6a4/J%20Neuroendocrinology%20-%202023%20-%20Rinke%20-%20European%20Neuroendocrine%20Tumor%20Society%20%20ENETS%20%202023%20guidance%20paper%20for%20colorectal.pdf"
ENETS_GD = "https://iris.unisr.it/retrieve/103073fa-fa27-4357-913e-97eba2af4d7c/J%20Neuroendocrinology%20-%202023%20-%20Panzuto.pdf"
ENETS_NF = "https://boris.unibe.ch/187443/1/J_Neuroendocrinology_-_2023_-_Kos_Kud_a_-_European_Neuroendocrine_Tumour_Society_ENETS_2023_guidance_paper_for.pdf"
ENETS_F = "https://boris.unibe.ch/185465/1/J_Neuroendocrinology_-_2023_-_Hofland.pdf"
ENETS_G3 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12678015/"
ENETS_NEC = "https://cris.unibo.it/bitstream/11585/962098/2/J%20Neuroendocrinology%20-%202023%20-%20Sorbye%20-%20European%20Neuroendocrine%20Tumor%20Society%20%20ENETS%20%202023%20guidance%20paper%20for%20digestive.pdf"

C_SI = cit("Lamarca A, J Neuroendocrinol 2024;36(9):e13423", "European Neuroendocrine Tumor Society (ENETS) 2024 guidance paper for the management of well-differentiated small intestine neuroendocrine tumours", "Lamarca", 2024, doi="10.1111/jne.13423")
C_NF = cit("Kos-Kudla B, J Neuroendocrinol 2023;e13343", "European Neuroendocrine Tumour Society (ENETS) 2023 guidance paper for nonfunctioning pancreatic neuroendocrine tumours", "Kos-Kudla", 2023, doi="10.1111/jne.13343")
C_AP = cit("Kaltsas G, J Neuroendocrinol 2023;35(10):e13332", "European Neuroendocrine Tumor Society (ENETS) 2023 guidance paper for appendiceal neuroendocrine tumours (aNET)", "Kaltsas", 2023, pmid=37682701, doi="10.1111/jne.13332")
C_F = cit("Hofland J, J Neuroendocrinol 2023;e13318", "European Neuroendocrine Tumor Society 2023 guidance paper for functioning pancreatic neuroendocrine tumour syndromes", "Hofland", 2023, doi="10.1111/jne.13318")
C_CR = cit("Rinke A, J Neuroendocrinol 2023;35(6):e13309", "European Neuroendocrine Tumor Society (ENETS) 2023 guidance paper for colorectal neuroendocrine tumours", "Rinke", 2023, doi="10.1111/jne.13309")
C_GD = cit("Panzuto F, J Neuroendocrinol 2023;35(8):e13306", "European Neuroendocrine Tumor Society (ENETS) 2023 guidance paper for gastroduodenal neuroendocrine tumours (NETs) G1-G3", "Panzuto", 2023, doi="10.1111/jne.13306")
C_NEC = cit("Sorbye H, J Neuroendocrinol 2023;e13249", "European Neuroendocrine Tumor Society (ENETS) 2023 guidance paper for digestive neuroendocrine carcinoma", "Sorbye", 2023, doi="10.1111/jne.13249")
C_LU = cit("Baudin E, J Neuroendocrinol 2026;38(4):e70174", "European Society of Neuroendocrine Tumors (ENETS) 2025 guidance paper for lung and thymic carcinoids", "Baudin", 2026, doi="10.1111/jne.70174")
C_LA = cit("Tesselaar MET, J Neuroendocrinol 2025;37(12):e70083", "Controversies in NEN: An ENETS position statement on the management of locally advanced neuroendocrine neoplasia of the small intestine and pancreas without distant metastases", "Tesselaar", 2025, doi="10.1111/jne.70083")
C_G3 = cit("McNamara MG, J Neuroendocrinol 2025;37(12):e70080", "Controversies in NEN: An ENETS position statement on the treatment of patients with Grade 3 well-differentiated neuroendocrine tumours of the gastro-enteropancreatic tract", "McNamara", 2025, pmid=40781987, doi="10.1111/jne.70080")

ENETS_RT = G("after:Official_Guidelines", "ENETS 2023-2026: radiotherapy and PRRT statements across the guidance papers", [
    ("Small-intestinal NET (2024), PRRT:", "the recommended second-line treatment in SSTR-positive disease [A-1b]; retreatment with PRRT is an option [C-4]." + refs(NETTER1), ""),
    ("Pancreatic NET, non-functioning (2023), PRRT:", "may be considered second line in G1-G2 [2b, B]; before surgery in SSTR-positive G1-2 locally advanced or oligometastatic disease [3, B]; in G3 only within clinical trials (text, no grade).", ""),
    ("Colorectal NET (2023), PRRT:", "recommended for SSTR-positive metastatic disease progressing after earlier treatment.", "4, B"),
    ("NET G3 (position statement 2025), PRRT:", "\"PRRT is now a first-line treatment option for patients with NET G3 with homogeneous SRI uptake\"; whether it should be standard for all is left open, and data for Ki-67 above 55% are lacking. "
     "SBRT \"may also be an option\" for local control of oligometastatic disease in patients unfit for surgery." + refs(NETTER2), "No formal grades"),
    ("Locally advanced NET without distant metastases (position statement 2025):", "neoadjuvant PRRT should be discussed in a tumour board for pancreatic NET; PRRT to shrink mesenteric masses of small-intestinal NET is not currently recommended. "
     "\"Very little data\" exist on induction chemoradiotherapy for locally advanced pancreatic or small-intestinal NET.", "No formal grades"),
    ("Lung and thymic carcinoids (2025):", "SBRT is an ablative option for patients with limited reserve or comorbidities and an alternative after R1 resection in patients not fit for reoperation [5, C]; radiotherapy is \"not recommended in case of large mediastinal lymph nodes that have not been completely resected\" (no grade); PRRT is generally a fourth-line salvage option [4, B].", ""),
    ("Digestive NEC (2023):", "initial chemoradiation suggested for localised oesophageal and anal NEC; benefit uncertain for resectable rectal NEC (no grade in the text read). Details on the " + NEC_PAGE + ".", ""),
], GRADES_ENETS + "Citations: " + "; ".join([C_SI, C_NF, C_CR, C_G3, C_LA, C_LU, C_NEC]) + ". Read at: " + "; ".join([
    a(ENETS_SI, "small-intestinal (university record; recommendations read in a hospital-hosted copy of the full text)"), a(ENETS_NF, "pancreatic, University of Bern"),
    a(ENETS_CR, "colorectal, University of Bologna"), a(ENETS_G3, "G3 NET, PMC"), a(ENETS_LA, "locally advanced, San Raffaele"),
    a(ENETS_LUNG, "lung and thymic, University of Modena"), a(ENETS_NEC, "NEC, University of Bologna")]) + ".")

ENETS_LIST = HTML("after:Official_Guidelines",
    "<h4>ENETS guidance papers 2022-2026</h4>"
    "<p>These replace the ENETS consensus guidelines of 2016 site by site. All are in the Journal of Neuroendocrinology.</p><ul>"
    "<li>2026: lung and thymic carcinoids. " + C_LU + "</li>"
    "<li>2024: small-intestinal NET. " + C_SI + "</li>"
    "<li>2023: non-functioning pancreatic NET. " + C_NF + "</li>"
    "<li>2023: functioning pancreatic NET syndromes. " + C_F + "</li>"
    "<li>2023: appendiceal NET. " + C_AP + "</li>"
    "<li>2023: colorectal NET. " + C_CR + "</li>"
    "<li>2023: gastroduodenal NET G1-G3. " + C_GD + "</li>"
    "<li>2023: digestive neuroendocrine carcinoma. " + C_NEC + "</li>"
    "<li>2022: carcinoid syndrome and carcinoid heart disease, " + a("https://doi.org/10.1111/jne.13146", "doi:10.1111/jne.13146") + "</li>"
    "<li>Position statements \"Controversies in NEN\" 2025-2026, among them: G3 NET (" + a("https://doi.org/10.1111/jne.70080", "2025") + "), locally advanced disease (" + a("https://doi.org/10.1111/jne.70083", "2025")
    + "), endoscopic management of gastric, duodenal and rectal tumours (" + a("https://doi.org/10.1111/jne.70060", "2025") + "), surgery of the primary in metastatic disease (" + a("https://doi.org/10.1111/jne.70156", "2026")
    + "), liver transplantation (" + a("https://doi.org/10.1111/jne.70250", "2026") + ") and MiNEN (" + a("https://doi.org/10.1111/jne.70306", "2026") + ").</li></ul>"
    + src(("ENETS guidelines page", "https://www.enets.org/guidelines.html"), ("ENETS consensus papers page", "https://www.enets.org/consensus-papers.html")))

NANETS = G("after:Official_Guidelines", "NANETS 2019-2026", [
    ("External beam radiotherapy, pancreatic NET (2020):", "the data do not support routine radiotherapy, with or without chemotherapy, after surgery. Radiotherapy can be considered as palliative treatment and can relieve symptoms, particularly from bone metastases.", "Consensus text, no grade"),
    ("Radiotherapy, NET G3 (2023):", "no role for neoadjuvant radiotherapy or chemoradiotherapy (majority of the panel); no agreement on adjuvant use, whatever the margin status (lack of consensus).", ""),
    ("PRRT, when to use (NANETS/SNMMI 2020; score 7-9 = appropriate, 4-6 = may be appropriate):", "midgut NET progressing after first-line SSA 9; progressive pancreatic NET 8; unknown primary progressing after SSA 8; bronchial NET after everolimus 7, before everolimus 6." + refs(NETTER1), ""),
    ("PRRT, NET G3 (2023):", "reasonable to consider in progressive tumours with uniformly high SSTR uptake (consensus).", ""),
    ("PRRT, pancreatic NET (2020):", "no consensus on the order of treatments or on early PRRT after SSA; radiosensitising chemotherapy with PRRT is not recommended outside a trial; most of the panel would avoid radioembolisation after PRRT.", ""),
    ("PRRT, how to give it (procedure standard 2019):", "7.4 GBq (200 mCi) 177Lu-DOTATATE for 4 cycles, every 8 weeks (+/- 1 week), with a lysine/arginine infusion (18-24 g each). Lesion uptake on SSTR imaging should exceed background liver uptake. "
     "Suggested limits before the first cycle: haemoglobin above 8 g/dL, white cells above 2,000/mm&sup3;, platelets above 70,000/mm&sup3;, eGFR above 50 mL/min. After marrow toxicity above grade 1: delay, reduce to 3.7 GBq or stop.", ""),
    ("Newest papers:", "stage I-III rectal NET (2026; recommendations not read), biomarkers in advanced disease (2024).", ""),
], "Citations: " + "; ".join([
    cit("Halfdanarson TR, Pancreas 2020;49(7):863-881", "The North American Neuroendocrine Tumor Society Consensus Guidelines for Surveillance and Medical Management of Pancreatic Neuroendocrine Tumors", "Halfdanarson", 2020, doi="10.1097/MPA.0000000000001597"),
    cit("Eads JR, Endocr Relat Cancer 2023;30(8)", "Expert Consensus Practice Recommendations of the North American Neuroendocrine Tumor Society for the management of high grade gastroenteropancreatic and gynecologic neuroendocrine neoplasms", "Eads", 2023, doi="10.1530/ERC-22-0206"),
    cit("Hope TA, J Nucl Med 2020;61(2):222-227", "NANETS/SNMMI Consensus Statement on Patient Selection and Appropriate Use of 177Lu-DOTATATE Peptide Receptor Radionuclide Therapy", "Hope", 2020, doi="10.2967/jnumed.119.240911"),
    cit("Hope TA, J Nucl Med 2019;60(7):937-943", "NANETS/SNMMI Procedure Standard for Somatostatin Receptor-Based Peptide Receptor Radionuclide Therapy with 177Lu-DOTATATE", "Hope", 2019, doi="10.2967/jnumed.118.230607"),
    cit("rectal NET, Endocr Relat Cancer 2026;33(2):e250303", "NANETS Guidelines for the diagnosis and management of stage I-III rectal neuroendocrine tumors", "", 2026, pmid=41562331, doi="10.1530/ERC-25-0303")])
   + ". Read at: " + "; ".join([
    a("http://nanets.net/images/guidelines/2020_NANETS_Guidelines_2020_Surveillance_and_Medical_Management_of_Pancreatic_Neuroendocrine_Tumors.pdf", "pancreatic NET, nanets.net"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10388681/", "high grade, PMC"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9364765", "PRRT consensus, PMC"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12079155/", "PRRT procedure standard, PMC"), a("https://nanets.net/net-guidelines-library", "NANETS guideline library")]) + ".")

ASCO = G("after:Official_Guidelines", "ASCO 2023: systemic therapy for metastatic well-differentiated GEP-NET", [
    ("G1-2 gastrointestinal NET:", "SSA first line for most patients; observation is an option in low-volume or slow-growing disease without symptoms. After progression on SSA, PRRT is recommended for SSTR-positive tumours; everolimus is an alternative, particularly in non-functioning or SSTR-negative tumours." + refs(NETTER1), ""),
    ("Pancreatic NET:", "SSA first line if SSTR-positive. Second line: PRRT (if SSTR-positive), cytotoxic chemotherapy, everolimus or sunitinib. If SSTR-negative: chemotherapy, everolimus or sunitinib first line. The data are insufficient to recommend an order.", ""),
    ("G3 GEP-NET:", "the options for G1-2 may be considered; chemotherapy is likely the most effective option when there are tumour-related symptoms, and SSA is relatively ineffective.", ""),
], cit("Del Rivero J, J Clin Oncol 2023;41(32):5049-5067", "Systemic Therapy for Tumor Control in Metastatic Well-Differentiated Gastroenteropancreatic Neuroendocrine Tumors: ASCO Guideline", "Del Rivero", 2023, pmid=37774329, doi="10.1200/JCO.23.01529")
   + ". Only the abstract was read, which prints no evidence grades. It predates NETTER-2 and CABINET. Read at: " + a("https://ohsu.elsevierpure.com/en/publications/systemic-therapy-for-tumor-control-in-metastatic-well-differentia/", "Oregon Health and Science University record, abstract") + ".")

OTHERS = G("after:Official_Guidelines", "PRRT: NICE, EMA, EANM/IAEA/SNMMI and AIOM/ITANET", [
    ("NICE TA539 (England):", "177Lu-oxodotreotide is recommended as an option for unresectable or metastatic, progressive, well-differentiated (grade 1 or 2), SSTR-positive GEP-NET in adults, within the commercial arrangement.", ""),
    ("EMA (May 2025):", "the application to extend Lutathera to newly diagnosed unresectable or metastatic G2-G3 GEP-NET was withdrawn on 9 May 2025. The agency's provisional opinion was against it: progression-free survival was longer, but an effect on overall survival was not established. The company called the withdrawal its own decision." + refs(NETTER2), ""),
    ("EANM, IAEA and SNMMI (2026):", "new joint practical guidance on SSTR-targeted radionuclide therapy: indications, contraindications, response and follow-up. The abstract gives persistent cytopenia or myelodysplastic disease in about 2-6%. Its recommendations were not read.", ""),
    ("AIOM/ITANET (Italy, 2025):", "177Lu-oxodotreotide should be recommended in progressive, SSTR-2-positive, advanced non-functioning GEP-NET.", "Strong in favour; certainty low"),
], "Citations: " + cit("Bodei L, EANM J 2026;3:100017", "Joint EANM, IAEA, and SNMMI practical guidance on somatostatin receptor-targeted radionuclide therapy of neuroendocrine tumours", "Bodei", 2026, doi="10.1016/j.eanmj.2026.100017") + "; "
   + cit("Spada F, ESMO Open 2025;10(11):105878", "Clinical practice guidelines for the management of non-functioning advanced GEP-NENs: a GRADE approach for evidence evaluation and recommendations by the Italian Association of Medical Oncology (AIOM) in collaboration with the Italian Association for Neuroendocrine Tumors (ITANET)", "Spada", 2025, doi="10.1016/j.esmoop.2025.105878")
   + ". Read at: " + "; ".join([a("https://www.nice.org.uk/guidance/TA539/chapter/1-Recommendations", "NICE TA539"),
    a("https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-withdrawal-application-change-marketing-authorisation-lutathera-lutetium-177lu-oxodotreotide-ii-52_en.pdf", "EMA questions and answers, 23 May 2025"),
    a("https://iro.uiowa.edu/esploro/outputs/journalArticle/Joint-EANM-IAEA-and-SNMMI-practical/9985147077202771", "EANM/IAEA/SNMMI, University of Iowa record (abstract)"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12657748/", "AIOM/ITANET, PMC")]) + ".")

NCCN = G("after:Official_Guidelines", "NCCN: what is openly readable", [
    ("Current version:", "Neuroendocrine and Adrenal Tumors, Version 2.2026, summarised in NCCN Guidelines Insights (December 2026). The text could not be read, so no current NCCN category is given here.", ""),
    ("Older patient edition (based on Version 1.2022):", "palliative radiotherapy for symptomatic bone metastases in advanced gastrointestinal and pancreatic NET; PRRT with 177Lu-dotatate if SSTR-positive and progressing on octreotide or lanreotide; SBRT or thermal ablation as options in stage I-II lung NET.", "No categories printed"),
], cit("NCCN Guidelines Insights, J Natl Compr Canc Netw 2026;24(12):e260056", "NCCN Guidelines Insights: Neuroendocrine and Adrenal Tumors, Version 2.2026", "", 2026, pmid=43165989)
   + " (title only). Read at: " + a("https://www.nccn.org/patients/guidelines/content/PDF/neuroendocrine-patient.pdf", "NCCN Guidelines for Patients, 2022") + ".")

# ------------------------------------------------------------------ GI: staging
OSCOLS = ["Site", "Stage I", "Stage II", "Stage III", "Stage IV"]
GI_STAGE = HTML("top",
    "<h4>AJCC staging of gastrointestinal NET: 8th edition and Version 9</h4>"
    "<p>" + EDITION + V7 + "The tables are for well-differentiated NET.</p>"
    + table("T categories", ["", "Stomach", "Duodenum and ampulla", "Jejunum and ileum", "Colon and rectum"], [
        ["T1", "Lamina propria or submucosa, and up to 1 cm", "Duodenum: mucosa or submucosa only, and up to 1 cm. Ampulla: up to 1 cm and confined within the sphincter of Oddi",
         "Lamina propria or submucosa, and up to 1 cm", "Mucosa or submucosa, and up to 2 cm. T1a: up to 1 cm; T1b: &gt;1 to 2 cm"],
        ["T2", "Muscularis propria, or &gt;1 cm", "Duodenum: muscularis propria, or &gt;1 cm. Ampulla: through the sphincter into duodenal submucosa or muscularis propria, or &gt;1 cm",
         "Muscularis propria, or &gt;1 cm", "Muscularis propria, or &gt;2 cm with invasion of mucosa or submucosa"],
        ["T3", "Through the muscularis propria into subserosa, serosa not breached", "Pancreas or peripancreatic fat", "Through the muscularis propria into subserosa, serosa not breached", "Through the muscularis propria into subserosa, serosa not breached"],
        ["T4", "Visceral peritoneum (serosa), other organs or adjacent structures", "Visceral peritoneum (serosa) or other organs", "Visceral peritoneum (serosa), other organs or adjacent structures", "Visceral peritoneum (serosa), other organs or adjacent structures"]])
    + table("N and M categories", ["", "Definition"], [
        ["N1", "Regional node metastasis. Jejunum and ileum: fewer than 12 nodes"],
        ["N2", "Jejunum and ileum only: large mesenteric masses (&gt;2 cm) and/or extensive nodal deposits (12 or more)"],
        ["M1", MCAT]])
    + table("Stage groups", ["Stage", "Stomach; duodenum and ampulla", "Jejunum and ileum", "Colon and rectum"], [
        ["I", "T1 N0 M0; Version 9 adds T1 NX M0", "T1 N0 M0", "T1 N0 M0; Version 9 adds T1 NX M0"],
        ["II", "T2-3 N0 M0", "T2-3 N0 M0", "IIA: T2 N0 M0. IIB: T3 N0 M0"],
        ["III", "T4 N0 M0; any T N1 M0", "T4 N0 M0; any T N1-2 M0", "IIIA: T4 N0 M0. IIIB: any T N1 M0"],
        ["IV", "Any T, any N, M1", "Any T, any N, M1", "Any T, any N, M1"]])
    + "<h4>What Version 9 changed</h4><ul>"
    "<li>T1 NX M0 is now stage I for stomach, duodenum and ampulla, and colon and rectum, so that endoscopically removed tumours without node sampling can be staged. No change to the T, N or M definitions was listed in the sources read.</li>"
    "<li>NET G3 of the WHO 2019 classification is included, and mitoses are counted per 2 mm&sup2; rather than per 10 high-power fields.</li>"
    "<li>Serum chromogranin A is no longer recommended for diagnosis or monitoring.</li>"
    "<li>New prognostic factors: mesenteric fibrosis (jejunum and ileum), lymphovascular invasion (colon and rectum), type of gastric NET.</li></ul>"
    + table("5-year overall survival by stage, US National Cancer Database 2010-2016 (%)", OSCOLS, [
        ["Stomach", "88.25", "86.28", "74.38", "47.82"],
        ["Duodenum and ampulla", "84.68", "83.74", "83.87", "67.37"],
        ["Jejunum and ileum", "87.37", "84.16", "90.62", "76.67"],
        ["Colon and rectum", "95.71", "91.10", "85.55", "49.66"]])
    + "<p>" + V9_CIT + ".</p>"
    + src(V9_PMC, V9_FACS, V9_DATE, PDQ, ACS, CAP_CR, CAP_DUO)
    + "<p class=\"src\">The tables combine the 8th edition text (PDQ, American Cancer Society) with the Version 9 pathology protocols (duodenum/ampulla, colorectum) and the published list of changes; the AJCC protocols themselves are not openly readable.</p>")

GI_SI = G("top", "ENETS 2024: small-intestinal NET", [
    ("PRRT:", "\"The recommended second-line treatment in the presence of SST-positive Si-NET is PRRT\"; retreatment is an option [C-4]." + refs(NETTER1), "A-1b"),
    ("Surgery:", "all localised, resectable tumours should be operated on, with organ-sparing techniques in high-volume centres.", "A-2b"),
    ("Mesenteric masses:", "PRRT for downstaging is not currently recommended; an objective response of the mesenteric mass is unlikely (position statement 2025, no formal grade).", ""),
    ("External beam radiotherapy:", "no recommendation in the text read.", ""),
], C_SI + "; " + C_LA + ". Read at: " + a(ENETS_SI, "University of Erlangen record (recommendations read in a hospital-hosted copy of the full text)") + "; " + a(ENETS_LA, "position statement, San Raffaele repository") + ".")

GI_CR = G("top", "ENETS 2023: colorectal NET", [
    ("Rectal NET up to 10 mm:", "endoscopic resection (modified EMR, submucosal dissection or full-thickness resection) is recommended.", "3, C"),
    ("Rectal NET 10-20 mm:", "full imaging, then multidisciplinary choice between endoscopic and surgical treatment.", "3, C"),
    ("Rectal NET 20 mm or more:", "low anterior or abdominoperineal resection is recommended.", "3, C"),
    ("After R1 resection:", "a second endoscopic resection or transanal surgery for small tumours; oncological resection if &gt;2 cm or with adverse features (higher G2 or G3, L1, V1) once distant metastases are excluded.", "3, C"),
    ("Colon NET:", "endoscopic resection in selected small G1 tumours (usually up to 10 mm); surgical resection in all other cases and after R1 endoscopic resection.", "4, C"),
    ("PRRT:", "recommended for SSTR-positive metastatic disease progressing after earlier treatment.", "4, B"),
    ("Radiotherapy:", "no graded recommendation; the text calls data on neoadjuvant chemoradiotherapy for rectal primaries sparse. Neoadjuvant therapy in general could be considered in carefully selected patients.", "4, D (neoadjuvant therapy)"),
    ("Follow-up:", "none needed after R0 resection of a G1 rectal NET up to 10 mm without lymphatic or vascular invasion.", "5, C"),
], GRADES_ENETS + C_CR + ". Read at: " + a(ENETS_CR, "University of Bologna repository, full text") + ".")

GI_GD = G("top", "ENETS 2023: gastroduodenal NET", [
    ("Gastric type I:", "endoscopic resection of tumours larger than 1 cm; surgery if &gt;20 mm or if invasion of the muscularis propria is suspected.", "2b, A"),
    ("Gastric type III:", "endoscopic resection may be considered for localised G1 tumours up to 10 mm [3a, C]; radical resection with lymphadenectomy if nodal metastases are found or suspected, Ki-67 &gt;20% or diameter &gt;20 mm [2b, B].", ""),
    ("Duodenal NET:", "endoscopic resection for 5-10 mm tumours, up to 15 mm in some centres [3b, C]; surgery if larger than 10-15 mm and/or extending beyond the submucosa [3, B].", ""),
    ("Metastatic disease:", "biotherapy, everolimus, PRRT or chemotherapy, chosen by grade.", "4, B"),
    ("Radiotherapy:", "not mentioned.", ""),
], GRADES_ENETS + C_GD + ". Read at: " + a(ENETS_GD, "San Raffaele repository, full text") + ".")

# ------------------------------------------------------------------ Appendix
APP_STAGE = HTML("top",
    "<h4>AJCC staging of appendiceal NET: Version 9</h4>"
    "<p>" + EDITION + V7 + "T1a and T1b, and extension to caecum or ileum, no longer define T categories.</p>"
    + table("AJCC Version 9, well-differentiated NET of the appendix", ["Category", "Definition"], [
        ["T1", "Up to 2 cm"],
        ["T2", "&gt;2 to 4 cm"],
        ["T3", "&gt;4 cm, or subserosal invasion, or involvement of the mesoappendix"],
        ["T4", "Perforates the peritoneum, or directly invades adjacent organs or structures such as abdominal wall or skeletal muscle (direct mural extension to the subserosa of adjacent bowel does not count)"],
        ["N1", "Regional node metastasis"],
        ["M1", MCAT]])
    + table("Stage groups and 5-year overall survival (US National Cancer Database 2010-2016)", ["Stage", "TNM", "5-year survival"], [
        ["I", "T1 N0 M0; Version 9 adds T1 NX M0", "95.40%"],
        ["II", "T2-3 N0 M0; Version 9 adds T2 NX M0", "95.79%"],
        ["III", "T4 N0 M0; any T N1 M0", "96.46%"],
        ["IV", "Any T, any N, M1", "60.62%"]])
    + "<p>" + V9_CIT + ".</p>" + src(CAP_APP, V9_PMC, V9_FACS, V9_DATE, ACS))

APP_ENETS = G("top", "ENETS 2023: appendiceal NET", [
    ("Up to 2 cm, completely resected:", "completion right hemicolectomy is not generally recommended.", "2b-B"),
    ("1-2 cm with risk factors:", "certain risk factors, including high grade, and the patient's own expectations may justify completion hemicolectomy.", "5-C"),
    ("Above 2 cm, or R1/R2 appendicectomy:", "completion right hemicolectomy is indicated.", "2b-B"),
    ("Metastatic disease:", "treated like other gastrointestinal NET; PRRT is named as one option, without its own grade.", "4-B"),
    ("Follow-up:", "none needed after hemicolectomy without node metastases.", "3b-B"),
    ("Radiotherapy:", "no recommendation in the text read. ESMO 2020: G1 tumours under 1 cm need no follow-up [IV, A].", ""),
], C_AP + ". Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/37682701/", "PubMed abstract") + "; the recommendations were read in a copy of the full text. ESMO: " + a("https://repub.eur.nl/pub/127609/Repub_127609.pdf", "Pavel 2020") + ".")

APP_SURG = S("top", "Appendicectomy or right hemicolectomy for appendiceal NET", [
    E("SurvivApp (Nesti; 40 centres, Europe)", "completion right-sided hemicolectomy vs appendicectomy alone after complete resection of a 1-2 cm tumour",
      ["Retrospective pooled cohort, 278 patients (115 vs 163). Nesti C, Lancet Oncol 2023"
       + sp(PL("Hemicolectomy versus appendectomy for patients with appendiceal neuroendocrine tumours 1-2 cm in size: a retrospective, Europe-wide, pooled cohort study", "Nesti", 2023, doi="10.1016/S1470-2045(22)00750-1")),
       "Median follow-up 13.0 years (IQR 11.0-15.6).",
       "Regional node metastases in 22 of 112 hemicolectomy specimens (20%); the estimate after appendicectomy alone is 12.8% (95% CI 6.5-21.1).",
       "10-year overall survival 91% (95% CI 84-95) vs 92% (95% CI 86-95); adjusted HR for death 0.88 (95% CI 0.36-2.17), p=0.71. Deaths from any cause 13 (11%) vs 20 (12%).",
       "Distant metastases in 9 patients (3%): 5 vs 4. No patient died of the tumour.",
       "Authors: hemicolectomy is not indicated after complete resection of a 1-2 cm tumour; the regional node metastases appear clinically irrelevant."],
      read=[("Erasmus University record, abstract", "https://pure.eur.nl/en/publications/hemicolectomy-versus-appendectomy-for-patients-with-appendiceal-n/"),
            ("author manuscript, University of Bern", "https://boris.unibe.ch/177406/8/Nesti_LancetOncol_2023_AAM.pdf"),
            ("ASCO Post", "https://ascopost.com/articles/2023/01-january/appendectomy-with-or-without-hemicolectomy-for-1-to-2-cm-appendiceal-neuroendocrine-tumors/")], tags=[RETRO]),
    E("Ahmed 2024 (US National Cancer Database)", "right hemicolectomy vs appendicectomy, 1-2 cm tumours",
      ["2004-2018, 3,189 patients: 1,573 (49.3%) hemicolectomy, 1,616 (50.7%) appendicectomy. Ahmed FA, Surgery 2024;175(2):251-257"
       + sp(PL("Surgical management of 1- to 2-cm neuroendocrine tumors of the appendix: Appendectomy or right hemicolectomy?", "Ahmed", 2024, doi="10.1016/j.surg.2023.09.048")),
       "Overall survival, adjusted for grade: HR 1.03 (95% CI 0.67-1.59), no difference.",
       "Appendicectomy alone rose from about 38% in 2004 to about 59% in 2018. G2-3 tumours were less often treated by appendicectomy alone (OR 0.41).",
       "Authors: hemicolectomy was not associated with better overall survival, and may not help in G2-3 tumours either."],
      read=[("ScienceDirect, abstract", "https://www.sciencedirect.com/science/article/abs/pii/S0039606023007171")], tags=[REG, ABS]),
    E("Tsilimigras 2025 (US National Cancer Database)", "right hemicolectomy vs appendicectomy when the mesoappendix or subserosa is invaded (pT3a: up to 4 cm with such invasion)",
      ["Resections from 2018 on, 4,819 patients, 1,662 of them pT3; nodes positive in 7.5%. Tsilimigras DI, Ann Surg Oncol 2025;32(10):7627-7633"
       + sp(PL("Appendiceal Neuroendocrine Tumors: Prognostic Role of Mesoappendiceal Invasion and Implications for Recommending Right Hemicolectomy versus Simple Appendectomy", "Tsilimigras", 2025, pmid=40762775, doi="10.1245/s10434-025-17982-7")),
       "pT3a, 3-year overall survival: 92.7% after hemicolectomy vs 95.2% after appendicectomy, p=0.43.",
       "Node metastases: about 3.4% when this invasion was the only risk factor. Predictors: size 2-4 cm OR 6.54 (95% CI 2.84-15.1), lymphovascular invasion OR 3.81 (95% CI 2.25-6.46).",
       "Authors: \"The presence of MAI/SI alone should not be an indication for RHC.\" (MAI/SI: mesoappendiceal or subserosal invasion.)"],
      read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12454516/")], tags=[REG]),
    E("Daskalakis 2019", "risk factors for node metastases, and what they mean for survival",
      ["Systematic review and meta-analysis: 11 adult studies (602 patients) and 3 paediatric studies (77 patients). Daskalakis K, Endocrine 2020;67(1):20-34 (online September 2019)"
       + sp(PL("The risk of lymph node metastases and their impact on survival in patients with appendiceal neuroendocrine neoplasms: a systematic review and meta-analysis of adult and paediatric patients", "Daskalakis", 2020, doi="10.1007/s12020-019-02072-y")),
       "Tumours above vs below 10 mm: node metastases 48.6% vs 12.1%, OR 4.8 (95% CI 1.5-15.8). Above vs below 20 mm: 61% vs 28.2%, OR 3.2 (95% CI 1.3-7.8).",
       "Vascular invasion OR 4.3 (95% CI 1.7-11), lymphovascular invasion 3.4 (1.7-6.8), perineural invasion 5.8 (1.8-18.2); mesoappendiceal invasion not significant, 1.4 (0.8-2.4).",
       "10-year disease-specific survival 99.2% without vs 95.6% with node metastases; OR 0.2 (95% CI 0.02-2.4).",
       "In children no clear predictor of node metastases was found; disease-specific survival was 100%.",
       "The rates come from patients who had nodes removed, so they overstate the risk for all appendiceal NET (NeoRO comment)."],
      read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6969007")], tags=[META]),
    E("Rodriguez Franco 2024 (US National Cancer Database)", "pathological predictors of node metastases",
      ["2004-2021, 5,353 patients; nodes positive in 1,004 (18.8%). Rodriguez Franco S, Cancers (Basel) 2024;16(16):2922"
       + sp(PL("Pathological Features Associated with Lymph Node Disease in Patients with Appendiceal Neuroendocrine Tumors", "Rodriguez Franco", 2024, pmid=39199692, doi="10.3390/cancers16162922")),
       "Adjusted OR: lymphovascular invasion 4.09 (95% CI 3.37-4.97); size 1 to &lt;2 cm 4.16 (3.18-5.43) and 2 cm or more 14.43 (11.27-18.49), both vs &lt;1 cm; invasion to the subserosa or beyond 1.07 (0.84-1.37).",
       "Survival was not analysed. Authors: the extent of resection should not rest on tumour depth alone."],
      read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11352421/")], tags=[REG]),
    E("GPOH-MET (Kuhlen; Germany)", "children and adolescents, with or without completion right hemicolectomy",
      ["Registry 1997-2022, 662 patients. Kuhlen M, Eur J Surg Oncol 2024;50(4):108051" + sp(PL("Lymph node metastases are more frequent in paediatric appendiceal NET >=1.5 cm but without impact on outcome - Data from the German MET studies", "Kuhlen", 2024, pmid=38430702)),
       "Median follow-up 2.2 years, short for this disease.",
       "Nodes positive in 10 of 131 examined (7.6%): 14.0% at 1.5 cm or more vs 2.7% below, p=0.039.",
       "27.0% were high risk by ENETS criteria. How many of these had a second operation differs within the paper: 55.9% in the abstract, 66 of 166 (39.8%, hemicolectomy in 50) in the results. No recurrence and no tumour death, with or without it; overall and event-free survival 100%.",
       "Authors ask for harmonised recommendations that avoid completion hemicolectomy in these patients."],
      read=[("University of Augsburg repository, full text", "https://opus.bibliothek.uni-augsburg.de/opus4/files/111613/1-s2.0-S0748798324001033-main.pdf"),
            ("MEDLINE abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/esSiqueira/mdl-38430702")], tags=[REG]),
], intro="No randomised trial compares the two operations; all evidence is retrospective. The newer series question hemicolectomy for tumours up to 2 cm. No study of radiotherapy for localised appendiceal NET was found.")

# ------------------------------------------------------------------ Pancreas
P_STAGE = HTML("top",
    "<h4>AJCC staging of pancreatic NET: Version 9</h4>"
    "<p>" + EDITION + "For the pancreas the T, N and M categories are unchanged from the 8th edition.</p>"
    + table("AJCC Version 9, well-differentiated NET of the pancreas", ["Category", "Definition"], [
        ["T1", "Limited to the pancreas, up to 2 cm"],
        ["T2", "Limited to the pancreas, &gt;2 to 4 cm"],
        ["T3", "Limited to the pancreas, &gt;4 cm; or invading the duodenum, ampulla of Vater or common bile duct"],
        ["T4", "Invading adjacent organs (stomach, spleen, colon, adrenal gland) or the wall of large vessels (such as the coeliac axis or superior mesenteric artery)"],
        ["N1", "Regional node metastasis"],
        ["M1", MCAT]])
    + table("Stage groups and 5-year overall survival (US National Cancer Database 2010-2016)", ["Stage", "TNM", "5-year survival"], [
        ["I", "T1 N0 M0", "92.98%"], ["II", "T2-3 N0 M0", "91.86%"], ["III", "T4 N0 M0; any T N1 M0", "85.18%"], ["IV", "Any T, any N, M1", "53.59%"]])
    + "<ul><li>Extension into peripancreatic fat does not change the T category.</li>"
    "<li>Version 9 adds sections on SSTR PET and on possible markers (loss of ATRX or DAXX, ARX/PDX1), without advising their routine use. The WHO grade is given separately: see the " + wiki("Neuroendocrine/Overview", "overview page") + ".</li></ul>"
    + "<p>" + V9_CIT + ".</p>" + src(CAP_PANC, V9_PMC, V9_FACS, V9_DATE, PDQ_P))

P_RT = G("top", "Guidelines on radiotherapy and PRRT for pancreatic NET", [
    ("External beam radiotherapy (NANETS 2020):", "the data do not support routine adjuvant radiotherapy, with or without chemotherapy; palliative radiotherapy can be considered and can relieve symptoms, particularly from bone metastases.", "Consensus text, no grade"),
    ("External beam radiotherapy (NCI PDQ):", "\"With the exception of pain relief from bone metastases, radiation therapy has a limited role in this disease.\"", ""),
    ("External beam radiotherapy (ENETS 2023, ESMO 2020):", "not addressed.", ""),
    ("PRRT, second line:", "ENETS: may be considered in G1-G2 non-functioning tumours [2b, B]. ESMO: after failure of approved therapies [III, A]. ASCO: one of the second-line options if SSTR-positive. NANETS/SNMMI: appropriate for progressive disease (score 8).", ""),
    ("PRRT before surgery:", "ENETS: in SSTR-positive G1-2 locally advanced or oligometastatic tumours.", "3, B"),
    ("PRRT, G3:", "ENETS guidance 2023: only within trials. ENETS position statement 2025: a first-line option when SSTR uptake is homogeneous." + refs(NETTER2), "No formal grades"),
], "Read at: " + "; ".join([a("http://nanets.net/images/guidelines/2020_NANETS_Guidelines_2020_Surveillance_and_Medical_Management_of_Pancreatic_Neuroendocrine_Tumors.pdf", "NANETS 2020 (Halfdanarson)"),
    a(PDQ_P[1], "PDQ"), a(ENETS_NF, "ENETS 2023 (Kos-Kudla)"), a("https://repub.eur.nl/pub/127609/Repub_127609.pdf", "ESMO 2020 (Pavel)"),
    a("https://ohsu.elsevierpure.com/en/publications/systemic-therapy-for-tumor-control-in-metastatic-well-differentia/", "ASCO 2023 abstract (Del Rivero)"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9364765", "NANETS/SNMMI 2020 (Hope)"), a(ENETS_G3, "ENETS position statement G3 (McNamara)")]) + ". Full citations on the " + wiki("Neuroendocrine/Overview", "overview page") + ".")

P_NF = G("top", "ENETS 2023: non-functioning pancreatic NET", [
    ("Up to 1 cm, no symptoms, no duct dilation:", "active surveillance.", "3, B"),
    ("&gt;1 to 2 cm, no duct dilation:", "individual decision, weighing the type of resection needed.", "3, B"),
    ("&gt;2 cm, or main pancreatic duct dilation:", "surgery is strongly recommended.", "3, B"),
    ("Lymphadenectomy:", "routinely for tumours above 3 cm (text).", "No grade"),
    ("Advanced disease:", "SSA first line in slow-growing SSTR-positive tumours [2b, A]; everolimus and sunitinib in progressive G1-G2 [1a, A]; temozolomide with capecitabine, or streptozotocin with 5-FU, may be considered in G1-G2 [2b, B].", ""),
    ("MEN1:", "tumours up to 2 cm may be observed; resection is advised above 2 cm.", "2, B"),
    ("Von Hippel-Lindau disease:", "belzutifan is discussed; its value in metastatic pancreatic NET is called unclear.", "No grade"),
], GRADES_ENETS + C_NF + ". Read at: " + a(ENETS_NF, "University of Bern repository, full text") + ".")

P_F = G("top", "ENETS 2023: functioning pancreatic NET", [
    ("Insulinoma:", "parenchyma-sparing resection, including enucleation, as first-line surgery [2b, A]; endoscopic ultrasound-guided radiofrequency ablation might be considered up to 2 cm in patients unfit for surgery [2a, C].", ""),
    ("Gastrinoma:", "resection of the primary with systematic lymphadenectomy for sporadic disease without disseminated metastases [3, A]; proton pump inhibitors for acid control [3, A].", ""),
    ("PRRT, chemotherapy, everolimus, sunitinib:", "generally reserved for SSA-refractory cases [4, B]; PRRT or everolimus can be considered for refractory hypoglycaemia in advanced insulinoma [4, C].", ""),
    ("MEN1:", "to be suspected with typical features and onset before 30 years [2, A]; in MEN1 gastrinoma, the higher chance of cure with pancreatoduodenectomy should be discussed with the patient [3, A].", ""),
    ("External beam radiotherapy:", "not addressed in the text read.", ""),
], GRADES_ENETS + C_F + ". Read at: " + a(ENETS_F, "University of Bern repository, full text") + ".")

P_ASPEN = S("top", "Surveillance or surgery for small non-functioning pancreatic NET", [
    E("ASPEN (international; NCT03084770)", "active surveillance vs surgery, sporadic asymptomatic tumours up to 2 cm; treatment chosen by the centre, not randomised",
      ["Prospective cohort, 41 centres. Interim analysis, 500 patients: surveillance 406, surgery 94. Partelli S, Br J Surg 2022;109(12):1186-1190"
       + sp(PL("Management of asymptomatic sporadic non-functioning pancreatic neuroendocrine neoplasms no larger than 2 cm: interim analysis of prospective ASPEN trial", "Partelli", 2022, doi="10.1093/bjs/znac267")),
       "Median follow-up 25 months (IQR 16-35): 9 patients under surveillance (2%) later had surgery; 3 deaths, none from the tumour. Severe complications in 13% after surgery, no surgical death.",
       "ESMO congress, October 2025 (speaker interview, automatic transcript): about 1,000 patients, more than 860 under surveillance, of whom 3 developed liver metastases; no full paper was found.",
       "Authors: surveillance is the preferred approach; surgery if the main duct is dilated; longer follow-up is needed."],
      read=[("British Journal of Surgery", "https://academic.oup.com/bjs/article/109/12/1186/6672718"),
            ("VJOncology, ESMO 2025", "https://www.vjoncology.com/video/qhxnlbnymnk-aspen-active-surveillance-vs-surgery-for-small-nonfunctioning-pannets/")], tags=["Prospective cohort"]),
])

BOXES = [
    ("Neuroendocrine/Overview", WHO),
    ("Neuroendocrine/Overview", SUMMARY),
    ("Neuroendocrine/Overview", ENETS_RT),
    ("Neuroendocrine/Overview", NANETS),
    ("Neuroendocrine/Overview", ESMO),
    ("Neuroendocrine/Overview", OTHERS),
    ("Neuroendocrine/Overview", ASCO),
    ("Neuroendocrine/Overview", NCCN),
    ("Neuroendocrine/Overview", ENETS_LIST),
    ("Carcinoid/GI_Carcinoid", GI_STAGE),
    ("Carcinoid/GI_Carcinoid", GI_SI),
    ("Carcinoid/GI_Carcinoid", GI_CR),
    ("Carcinoid/GI_Carcinoid", GI_GD),
    ("Carcinoid/Appendix", APP_STAGE),
    ("Carcinoid/Appendix", APP_ENETS),
    ("Carcinoid/Appendix", APP_SURG),
    ("Pancreatic_Endocrine_Neoplasm", P_STAGE),
    ("Pancreatic_Endocrine_Neoplasm", P_RT),
    ("Pancreatic_Endocrine_Neoplasm", P_NF),
    ("Pancreatic_Endocrine_Neoplasm", P_F),
    ("Pancreatic_Endocrine_Neoplasm", P_ASPEN),
]
NAMES = {
    "Neuroendocrine/Overview": ["WHO 2019/2022 grading", "ENETS 2022-2026", "NANETS 2019-2026", "ESMO 2020", "ASCO 2023", "NICE TA539", "EANM/IAEA/SNMMI 2026", "AIOM/ITANET 2025", "NCCN"],
    "Carcinoid/GI_Carcinoid": ["AJCC 8th edition and Version 9", "ENETS small-intestinal 2024", "ENETS colorectal 2023", "ENETS gastroduodenal 2023"],
    "Carcinoid/Appendix": ["AJCC Version 9", "ENETS appendix 2023", "SurvivApp (Nesti 2023)", "Ahmed 2024", "Tsilimigras 2025", "Daskalakis 2019 meta-analysis", "Rodriguez Franco 2024", "GPOH-MET (Kuhlen 2024)"],
    "Pancreatic_Endocrine_Neoplasm": ["AJCC Version 9", "ENETS non-functioning and functioning pancreatic NET 2023", "NANETS 2020", "ASPEN"],
}
UNREADABLE = [
    "NCCN Neuroendocrine and Adrenal Tumors v2.2026 (JNCCN Insights, December 2026): journal page refused, PubMed page rate-limited; full guideline needs a login",
    "NANETS rectal NET guideline 2026 (ERC 33(2):e250303): publisher pages refused, PubMed page came back empty",
    "ASCO 2023 full text (evidence grades): publisher page refused; abstract read",
    "Joint EANM/IAEA/SNMMI guidance 2026: abstract only",
    "AJCC Version 9 protocols and their stage-table supplement: not openly readable; Version 9 taken from CAP protocols and the 2024 AJCC paper",
    "ESMO Annals page refused; full text read at the Erasmus repository",
    "Ricci 2019 meta-analysis (Endocrine 66:460-466, PMID 31227991; when to perform a right hemicolectomy): abstract figures not available",
    "Sena 2025 meta-analysis of small pancreatic NET (Cancers 17:1649): read, but left out because its confidence intervals are inconsistent with its p values",
    "NICE pages on other lutetium and cabozantinib appraisals: not retrievable",
]
NO_RESULTS = ["ASPEN (NCT03084770): full results presented at ESMO 2025, no full paper found; read at VJOncology"]
ERRORS = [
    "Carcinoid/GI_Carcinoid and Carcinoid/Appendix: not wrong but out of date - the original gives the AJCC 7th edition (2009); the 8th edition (2017) and Version 9 (January 2024) changed the appendix T categories (T3 now includes subserosal or mesoappendiceal invasion) and the stage groups; https://documents.cap.org/protocols/Appendix.NET_5.0.0.0.REL_CAPCP.pdf",
    "Carcinoid/GI_Carcinoid: the intro says the staging applies to stomach, colon, rectum and ampulla, but the table that follows covers duodenum, ampulla, jejunum, ileum, colon and rectum and gives no gastric T categories",
]
