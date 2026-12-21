#!/usr/bin/env python3
"""Write the NeoRO update file for the penile cancer chapter (page: Penis), 21 December 2026.

Numbers were read at the sources in each entry's "Read at" line during the 21 December 2026 research session
(notes: /home/claude/work/notes/penile_A_primary.md, penile_B_nodes.md, penile_C_systemic.md, penile_D_guidelines.md).
Nothing here was added from memory. The EAU-ASCO recommendation wording was re-read on uroweb.org in the same session.

Penile cancer has no randomised trial of radiotherapy with results: InPACT (nodal) has not reported. So the green boxes
hold the systematic reviews and meta-analyses (all built on retrospective series), the one completed randomised trial of
systemic therapy, and, where they are the best evidence, prospective single-arm trials and the largest retrospective or
registry series, each tagged grey.

Run: python3 scripts/gen_penile.py, then python3 scripts/build_site.py.
PubMed IDs for supporting papers without one come from data/pmids_penile.json (GitHub Actions, scripts/resolve_pmids.py),
used only when the title match is 0.85 or more; otherwise the DOI is linked.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neoro_lib import ROOT, E, S, HTML, G, pm, doi, a, wiki, tag, esc, write  # noqa: E402,F401

D = "2026-12-21"
PAGE = "Penis"
REFS = {}
try:
    _PM = json.load(open(os.path.join(ROOT, "data", "pmids_penile.json"), encoding="utf-8"))
except FileNotFoundError:
    _PM = {}


def GR(label, title, first, year, pmid=None, doi_=None):
    """A supporting paper, linked to PubMed (known PMID, or a checked title match of 0.85 or more), else its DOI."""
    key = f"{first}_{year}_{title[:40]}"
    if not pmid:
        hit = _PM.get(key)
        if hit and hit.get("pmid") and (hit.get("score") or 0) >= 0.85:
            pmid = hit["pmid"]
        else:
            REFS[key] = {"first": first, "title": title, "year": str(year), **({"doi": doi_} if doi_ else {})}
    if pmid:
        return f'<a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" title="{esc(title)}">{label}</a>'
    if doi_:
        return f'<a href="https://doi.org/{esc(doi_)}" title="{esc(title)}">{label}</a>'
    return label


def refs(*items):
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def P(pmid=None, doi_=None):
    """Identifier links for a citation."""
    out = []
    if doi_:
        out.append(doi(doi_))
    if pmid:
        out.append(pm(pmid))
    return ", ".join(out)


CONG = "Congress report only"
ABS = "Abstract only"
RETRO = "Retrospective series"
REG = "Registry analysis"
SA2 = "Single-arm phase II"
NORCT = "No randomised trials included"

# ----------------------------------------------------------------------------------------------- supporting papers
R_SAKALIS = GR("Sakalis 2022, Eur Urol Open Sci (EAU panel systematic review)",
               "What Is the Most Effective Management of the Primary Tumor in Men with Invasive Penile Cancer: A Systematic Review of the Available Treatment Options and Their Outcomes",
               "Sakalis", 2022, pmid="35540709")
R_HASAN = GR("Hasan 2015, Brachytherapy (meta-analysis)",
             "The role of brachytherapy in organ preservation for penile cancer: a meta-analysis and review of the literature",
             "Hasan", 2015, pmid="25944394")
R_CREV = GR("de Crevoisier 2009, IJROBP",
            "Long-term results of brachytherapy for carcinoma of the penis confined to the glans (N- or NX)",
            "de Crevoisier", 2009)
R_CORDOBA = GR("Cordoba 2016, Radiat Oncol",
               "Low-dose brachytherapy for early stage penile cancer: a 20-year single-institution study (73 patients)",
               "Cordoba", 2016)
R_AZRIF = GR("Azrif 2006, Clin Oncol", "External-beam radiotherapy in T1-2 N0 penile carcinoma", "Azrif", 2006)
R_OTTEN = GR("Ottenhof 2023, IJROBP (prospective, single arm)",
             "A Prospective Study of Chemoradiotherapy as Primary Treatment in Patients With Locoregionally Advanced Penile Carcinoma",
             "Ottenhof", 2023, pmid="37030606")
R_ROBINSON = GR("Robinson 2018, Eur Urol (EAU panel systematic review)",
                "Risks and Benefits of Adjuvant Radiotherapy After Inguinal Lymphadenectomy in Node-positive Penile Cancer: A Systematic Review by the European Association of Urology Penile Cancer Guidelines Panel",
                "Robinson", 2018, doi_="10.1016/j.eururo.2018.04.003")
R_TANG = GR("Tang 2017, Urol Oncol",
            "Adjuvant pelvic radiation is associated with improved survival and decreased disease recurrence in pelvic node-positive penile cancer after lymph node dissection: A multi-institutional study",
            "Tang", 2017, pmid="28666722")
R_WINTERS = GR("Winters 2018, Urol Oncol (NCDB)",
               "Is there a benefit to adjuvant radiation in stage III penile cancer after lymph node dissection? Findings from the National Cancer Database",
               "Winters", 2018, pmid="29174944")
R_JOHN = GR("Johnstone 2019, Eur Urol Focus",
            "Primary penile cancer: the role of adjuvant radiation therapy in the management of extranodal extension in lymph nodes",
            "Johnstone", 2019, pmid="30327282")
R_AGER = GR("Ager 2021, BJU Int",
            "Long-term multicentre experience of adjuvant radiotherapy for pN3 squamous cell carcinoma of the penis",
            "Ager", 2021, doi_="10.1111/bju.15309")
R_JAIP = GR("Jaipuria 2020, Urol Oncol",
            "Adjuvant radiation compares favorably to chemotherapy in patients with carcinoma penis and nodal positivity restricted to groin",
            "Jaipuria", 2020, doi_="10.1016/j.urolonc.2020.03.026")
R_INPACT_RT = GR("Cooper 2025, IJROBP (InPACT radiotherapy standard)",
                 "Standardization of Radiation Therapy to Inguinal and Pelvic Lymph Nodes in Locally Advanced Cancer of the Penis, as Defined by the International Penile Advanced Cancer Trial (InPACT)",
                 "Cooper", 2025, pmid="40180061")
R_PATEL = GR("Patel 2022, Asian J Urol (narrative review)",
             "Updates in the use of radiotherapy in the management of primary and locally-advanced penile cancer",
             "Patel", 2022, pmid="36381600")
R_ABS = GR("Crook 2013, Brachytherapy (ABS-GEC-ESTRO consensus)",
           "American Brachytherapy Society-Groupe Europeen de Curietherapie-European Society of Therapeutic Radiation Oncology (ABS-GEC-ESTRO) consensus statement for penile brachytherapy",
           "Crook", 2013, pmid="23453681")

# ================================================================================================= top: what's new
TOP = HTML("top", (
    "<h3>What's new in this chapter (December 2026)</h3>"
    "<p>The penile cancer page of the wikibook was written around 2009-2010 and cites the AJCC 7th edition. NeoRO has added the "
    "current guidelines and the level-1 evidence on radiotherapy and related systemic therapy published up to December 2026.</p>"
    "<p><b>How strong the evidence is:</b> no randomised trial of radiotherapy for penile cancer has reported results. The only phase III "
    "trial that tests radiotherapy, InPACT (inguinal and pelvic nodes), closed to recruitment on 31 May 2025 and has not reported. "
    "The only completed randomised trial of systemic therapy is a small Indian trial of two adjuvant chemotherapy regimens, closed "
    "early with 49 patients. All the systematic reviews and meta-analyses below pool retrospective series. Where nothing better "
    "exists, NeoRO also lists prospective single-arm trials and the largest retrospective or registry series, each with a grey tag, "
    "and says so. The guideline recommendations on radiotherapy rest on level III-V evidence (ESMO-EURACAN), LE 2b-3 (EAU-ASCO) or "
    "NCCN categories 2B-3; the only level 1b statements are borrowed from anal, vulvar and head and neck cancer.</p>"
    "<ul>"
    "<li><b>Staging:</b> what changed in the AJCC/UICC 8th edition (the 9th is unchanged for penis).</li>"
    "<li><b>Sentinel Lymph Node:</b> two diagnostic meta-analyses of dynamic sentinel node biopsy.</li>"
    "<li><b>Treatment Guidelines:</b> EAU-ASCO 2023 (current web version 2026), ESMO-EURACAN 2024, RCR dose fractionation "
    "(4th edition) and NCCN (2013 published version; the current version could not be read) in orange boxes; then evidence on "
    "radiotherapy and chemoradiation to the inguinal and pelvic nodes (InPACT, two EAU panel systematic reviews, the best "
    "observational data), the InPACT target volume definitions, including when one pelvic side is treated alone, and on systemic therapy (one randomised trial, four meta-analyses, key single-arm trials).</li>"
    "<li><b>Surgery vs. RT:</b> the EAU panel systematic review and two meta-analyses of brachytherapy vs penectomy.</li>"
    "<li><b>Brachytherapy:</b> the ABS-GEC-ESTRO 2013 consensus and the French SFRO 2025 update (both read as abstracts only), "
    "and the largest brachytherapy series (408 patients).</li>"
    "</ul>"
    "<p>Not readable this session: the current NCCN guideline (needs a login), the full texts of the ABS-GEC-ESTRO 2013 and "
    "SFRO 2025 recommendations, the full text of the Hasan 2015 meta-analysis and of the randomised adjuvant chemotherapy trial. "
    "Each entry says what was read.</p>"))

# ================================================================================================= staging
STAGING = HTML("after:Staging", (
    "<h4>Current staging: AJCC 8th and UICC 8th/9th edition</h4>"
    "<p>The book's table above is the AJCC 7th edition (2009). The EAU-ASCO 2026 guideline uses the UICC TNM 8th edition and states "
    "that the 9th edition (2025) does not differ from the 8th for penile cancer. Main changes, as described in the sources read "
    "(the AJCC and UICC manuals themselves were not read):</p><ul>"
    "<li><b>T1</b> is split into T1a (no lymphovascular or perineural invasion and not poorly differentiated) and T1b (lymphovascular "
    "or perineural invasion, or poorly differentiated). AJCC 8th defines T1 by site: glans, invades lamina propria; foreskin, dermis, "
    "lamina propria or dartos fascia; shaft, connective tissue between epidermis and corpora.</li>"
    "<li><b>T2</b> now means invasion of the corpus spongiosum and <b>T3</b> invasion of the corpus cavernosum, each with or without "
    "urethral invasion. Urethral invasion no longer defines T3: the EAU notes that it is not linked to a worse outcome, and that "
    "spongiosum invasion carries fewer nodal metastases and better survival than cavernosum invasion. <b>T4</b>: adjacent structures "
    "(for example scrotum, prostate, pubic bone).</li>"
    "<li><b>pN</b>: pN1 is 1-2 unilateral inguinal metastases without extranodal extension (ENE); pN2 is 3 or more unilateral, or "
    "bilateral, inguinal metastases without ENE; pN3 is ENE or pelvic nodal metastasis. <b>cN</b>: cN1 one palpable mobile unilateral "
    "node; cN2 two or more mobile unilateral, or bilateral, nodes; cN3 fixed inguinal mass or pelvic lymphadenopathy.</li>"
    "<li><b>Stage groups</b>: I T1a N0; IIA T1b or T2 N0; IIB T3 N0; IIIA T1-3 N1; IIIB T1-3 N2; IV T4 any N, any T N3, or M1. "
    "Retroperitoneal nodes outside the pelvic template count as distant metastases (EAU).</li></ul>"
    '<p class="src">Read at: ' + a("https://uroweb.org/guidelines/penile-cancer/chapter/staging-and-classification-systems",
                                     "EAU-ASCO 2026, staging chapter") + "; "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8140030/", "Stecca CE et al. Oncol Ther 2021;9(1):21-39 (AJCC 8th table)") + "; "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7974529/", "Li Z et al. J Cancer 2021;12(7):1960-1966") + ".</p>"))

# ================================================================================================= sentinel node
FALLARA = E("Fallara 2022 (EAU-YAU Penile and Testis Cancer Working Group)", "diagnostic accuracy of dynamic sentinel node biopsy: meta-analysis", [
    "Fallara G, Pozzi E, Cakir OO, Tandogdu Z, Castiglione F, Salonia A, Alnajjar HM, Muneer A. Diagnostic Accuracy of Dynamic Sentinel "
    "Lymph Node Biopsy for Penile Cancer: A Systematic Review and Meta-analysis. Eur Urol Focus, published online 2 December 2022 "
    "(volume, pages and DOI not read). 28 studies, 2,893 patients (2000-2022).",
    "Pooled sensitivity for nodal metastasis 0.87 (95% CI 0.82-0.91); log diagnostic odds ratio 6.17. For predicting further positive "
    "nodes at completion inguinal dissection: sensitivity 0.50 (0.24-0.59), specificity 0.82 (0.78-0.87). Heterogeneity was high.",
], read=[("UroToday abstract", "https://urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/141162-diagnostic-accuracy-of-dynamic-sentinel-lymph-node-biopsy-for-penile-cancer-a-systematic-review-and-meta-analysis.html")],
   tags=[ABS])
ZOU = E("Zou 2016 (China)", "radiocolloid dynamic sentinel node biopsy in cN0 penile cancer: meta-analysis", [
    "Zou Z, Liu Z, Tang L, et al. Radiocolloid-based dynamic sentinel lymph node biopsy in penile cancer with clinically negative inguinal "
    "lymph node: an updated systematic review and meta-analysis. Int Urol Nephrol 2016;48(12):2001-2013. " + doi("10.1007/s11255-016-1405-x")
    + ". 29 cohorts.",
    "Pooled sensitivity 88% (95% CI 84-90%); pooled negative predictive value 99% (98-99%).",
    "The EAU-ASCO 2026 text reports that a meta-analysis found a pooled false-negative rate of 12%, lower in high-volume centres, against "
    "4-8% in experienced centres.",
], read=[("Springer abstract", "https://link.springer.com/doi/10.1007/s11255-016-1405-x"),
         ("EAU-ASCO 2026 PDF", "https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-ASCO-Guidelines-on-Penile-Cancer-2026.pdf")],
   tags=[ABS])
SLN_BOX = S("after:Sentinel_Lymph_Node", "Dynamic sentinel node biopsy: meta-analyses",
            [FALLARA, ZOU], intro="No randomised trial of sentinel node biopsy was found; the evidence is diagnostic accuracy.")
SLN_GL = G("after:Sentinel_Lymph_Node", "Guideline recommendations: nodal staging", [
    ("EAU-ASCO 2023:", "\"When surgical staging is indicated, offer DSNB\" (dynamic sentinel node biopsy).", "Strong"),
    ("ESMO-EURACAN 2024:", "dynamic sentinel node biopsy before radical inguinal dissection.", "[III, A]"),
], "From: the 2023 EAU-ASCO summary of recommendations table (ASCO) and Muneer A et al., ESMO Open 2024;9(7):103481 (full "
   "citations in the orange boxes under Treatment Guidelines). The ESMO line is a paraphrase. Read at: "
   + a("https://old-prod.asco.org/sites/new-www.asco.org/files/content-files/practice-patients/2023-EAU-ASCO-Penile-Cancer-Summary-of-Recs-Table.pdf", "EAU-ASCO 2023 table")
   + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11360427/", "ESMO-EURACAN 2024 (PMC)") + ".")

# ================================================================================================= guidelines
EAU = G("after:Treatment_Guidelines", "Guideline recommendations: EAU-ASCO 2023, current web version 2026", [
    ("Primary T1-T2:", "\"Offer radiotherapy to selected patients with biopsy-confirmed T1 or T2 lesions.\"" + refs(R_SAKALIS, R_HASAN, R_CREV, R_AZRIF), "Strong"),
    ("Advanced primary:", "\"Offer induction chemotherapy followed by surgery to responders, or chemoradiotherapy to patients with nonresectable\" "
     "advanced primary lesions (wording after \"nonresectable\" as summarised, not read verbatim)." + refs(R_OTTEN), "Weak"),
    ("Adjuvant nodal RT:", "\"Offer adjuvant radiotherapy (with or without chemosensitisation) to patients with pN2/N3 disease, including those "
     "who received prior neoadjuvant chemotherapy.\"" + refs(R_ROBINSON, R_JAIP, R_JOHN, R_AGER, R_TANG, R_WINTERS), "Weak"),
    ("Definitive nodal RT:", "\"Offer definitive radiotherapy (with or without chemosensitisation) to patients unwilling or unable to undergo surgery.\"", "Weak"),
    ("cN3:", "\"Offer radiotherapy (with or without chemosensitisation) to cN3 patients who are not candidates for multiagent chemotherapy.\"", "Weak"),
    ("Palliation:", "\"Offer radiotherapy for symptom control (palliation) in advanced disease.\"", "Strong"),
    ("Summary of evidence:", "\"The cumulative mean five-year RFRs are 78.6% after brachytherapy and 55.2% after EBRT\" (LE 3); \"Adjuvant radiotherapy "
     "results in increased OS if greater than two inguinal LN-positive and PLND-dissection negative\" (LE 2b); \"Adjuvant conventional "
     "radiotherapy doses are often insufficient for durable control\" (LE 3); 54 Gy for extranodal extension and 57-60 Gy for positive "
     "margins are needed for better disease-specific and recurrence-free survival (LE 3). Chemoradiotherapy improves "
     "locoregional control over RT alone in anal and head and neck SCC and survival in vulvar cancer (LE 1b, as printed), but \"the evidence "
     "is sparse in penile cancer\".", ""),
    ("Doses and technique in the text:", "external beam RT to at least 60 Gy EQD2, combined with a brachytherapy boost, or brachytherapy alone; "
     "brachytherapy limited to lesions under 4 cm because only these were studied; pulsed dose rate can replace low dose rate, high dose rate "
     "experience is limited; RT for locally advanced primaries should be given with concurrent chemotherapy; RT alone, 45-50 Gy in conventional "
     "daily fractions, may be considered before surgery when nodal treatment is needed and chemotherapy is not possible; including the prepubic "
     "fat may cover in-transit lymphatics. Toxicity quoted: urethral stenosis 20-35%, glans necrosis 10-20%; meatal stenosis 6.6% in a "
     "contemporary series of 73 patients." + refs(R_CORDOBA, R_PATEL, R_INPACT_RT), ""),
    ("Other decisions that bear on RT:", "prophylactic ipsilateral pelvic lymph node dissection if three or more inguinal nodes are involved on "
     "one side (and/or extranodal extension; see the guideline) (Weak); cisplatin- and taxane-based neoadjuvant chemotherapy in preference to "
     "upfront surgery for cN3 (Weak) and as an alternative for bulky mobile cN2 (Weak); platinum-based chemotherapy as preferred first-line "
     "palliative systemic therapy (Weak).", ""),
], "From: Brouwer OR, Albersen M, Parnham A, et al. European Association of Urology-American Society of Clinical Oncology Collaborative "
   "Guideline on Penile Cancer: 2023 Update. Eur Urol 2023;83(6):548-560 (" + doi("10.1016/j.eururo.2023.02.027") + ", " + pm("36906413")
   + "); current web version 2026, summarised in Parnham A et al. Eur Urol 2026;90:60-71 (" + doi("10.1016/j.eururo.2026.03.022")
   + "). The RT recommendations have the same wording and strength in the 2023 table and the 2026 text. Strength: Strong or Weak (GRADE); "
   "LE as printed (the scale is not defined on the methods page read). Quotes were read on the uroweb chapter; the 2023 paper itself is "
   "paywalled. Read at: " + a("https://uroweb.org/guidelines/penile-cancer/chapter/disease-management", "EAU-ASCO 2026 disease management chapter")
   + "; " + a("https://old-prod.asco.org/sites/new-www.asco.org/files/content-files/practice-patients/2023-EAU-ASCO-Penile-Cancer-Summary-of-Recs-Table.pdf", "2023 summary table (ASCO)")
   + "; " + a("https://uroweb.org/guidelines/penile-cancer/chapter/references", "reference list") + ".")

ESMO = G("after:Treatment_Guidelines", "Guideline recommendations: ESMO-EURACAN 2024", [
    ("pT1:", "\"Brachytherapy is an alternative to surgery in pT1 disease and patients should be referred to specialist centres for multidisciplinary consideration\".", "[III, A]"),
    ("T1-T2:", "\"In selected patients with low-volume T1-T2 disease, brachytherapy is an option in specialist centres\".", "[III, B]"),
    ("Technique:", "\"Physicians in specialist centres may recommend LDR or HDR brachytherapy\".", "[III, C]"),
    ("Brachytherapy dose:", "\"The usual dose is 60-65 Gy delivered continuously (LDR) or in hourly pulses (PDR) over 5 days\" and \"35 Gy in nine "
     "fractions over 5 days for HDR brachytherapy\".", "[III, B]"),
    ("HDR:", "\"Low-volume residual disease can be treated with 38.4 Gy in 12 fractions but for intact tumours ... the most frequently proposed "
     "schedule is 42-45 Gy in 12-14 fractions\".", "[III, C]"),
    ("External beam:", "\"A typical EBRT course is 66-74 Gy in 2 Gy fractions, five times per week\". The text adds that brachytherapy suits "
     "glans tumours under 4 cm, that circumcision should precede brachytherapy in all cases, and that EBRT suits superficial or exophytic "
     "lesions under 4 cm on the glans or coronal sulcus; late effects with standard fractionation: necrosis 1-3%, meatal stenosis 10%, "
     "urethral stenosis 17%." + refs(R_PATEL, R_HASAN), "[III, C]"),
    ("Adjuvant nodal RT:", "\"Clinicians may consider the use of adjuvant RT with at least 50 Gy in 2 Gy fractions in combination with adjuvant ChT "
     "in patients with pN3 disease\". Higher doses up to 66 Gy have been recommended; in one series 50 Gy or less gave more in-field "
     "recurrences than over 50 Gy (31% vs 14%)." + refs(R_JOHN, R_AGER, R_WINTERS, R_TANG, R_JAIP), "[III, B]"),
    ("Nodal recurrence or progression:", "systemic chemotherapy, EBRT, surgery or a combination for regional recurrence; for progression or "
     "unresectable nodes, systemic chemotherapy, local-field RT or a clinical trial. Neoadjuvant RT or chemoradiation is not recommended; "
     "InPACT \"will establish the standard of care\".", "[III, C]"),
    ("Palliation:", "\"Palliative RT or RT with concurrent ChT for sites requiring local control should be considered\".", "[V, C]"),
    ("Related:", "neoadjuvant TIP or TPF for fixed cN3 nodes [III, B]; adjuvant chemotherapy for pN2-pN3 [III, B]; ipsilateral pelvic node "
     "dissection for two or more inguinal metastases, a node of 30 mm or more, or extranodal extension [III, A].", ""),
], "From: Muneer A, Bandini M, Compérat E, et al.; ESMO Guidelines Committee. Penile cancer: ESMO-EURACAN Clinical Practice Guideline for "
   "diagnosis, treatment and follow-up. ESMO Open 2024;9(7):103481 (" + doi("10.1016/j.esmoop.2024.103481") + ", " + pm("39089768")
   + "). It replaces the ESMO 2013 guideline. Levels: [level of evidence I-V, grade of recommendation A-E]; the grading table (Supplementary "
   "Table S9) and references 67-96 could not be read, so some supporting papers were matched by the guideline's description. Read at: "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11360427/", "full text (PMC)") + ".")

RCR = G("after:Treatment_Guidelines", "Guideline recommendations: RCR dose fractionation (4th edition) and NCCN", [
    ("RCR, radical EBRT to the primary (with bolus):", "50 Gy in 16 fractions over 3 weeks (Grade C); 55 Gy in 20 fractions over 4 weeks (D); "
     "60 Gy in 30 fractions over 6 weeks (C); 66 Gy in 33 fractions over 6.5 weeks (C); 70 Gy in 35 fractions over 7 weeks (C).", ""),
    ("RCR, brachytherapy:", "can be considered for T1-2 and selected T3 lesions (level 3), referring to the ABS-GEC-ESTRO 2013 consensus; no "
     "schedule given." + refs(R_ABS), ""),
    ("RCR, nodes or unresectable disease (chemo)RT:", "45-50 Gy in 25 fractions over 5 weeks, 50.4 Gy in 28 fractions over 5.5 weeks, or 45 Gy "
     "in 20 fractions over 4 weeks, with a boost to gross disease to a total of 55-66 Gy (all Grade D).", ""),
    ("RCR, adjuvant nodal RT:", "inguinal 54 Gy in 25 fractions over 5 weeks, residual disease boosted to 57 Gy (D); pelvis 45 Gy in 25 fractions, "
     "considering a boost to 54 Gy for high risk (D), or 45 Gy in 20 fractions to pelvis and groins plus a 10-12 Gy boost in 5 fractions (D). "
     "Concurrent chemotherapy \"can be considered\" (no direct evidence in penile cancer, level 4).", ""),
    ("NCCN (2013 published version):", "penile-preserving RT (EBRT or interstitial brachytherapy) for T1 G1-2, category 2B; RT alone for T1 G3-4 "
     "2B and RT with concurrent chemotherapy category 3; RT with or without chemotherapy for T2, 2B; postoperative RT after pelvic node "
     "dissection for two or more positive ipsilateral inguinal nodes or extranodal involvement, 2B; circumcision should precede RT. No doses "
     "in the published text. The current NCCN version (2026, per a comparison paper) needs a login and was not read.", ""),
], "From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition. Chapter 12: Penile cancer, pp. 116-119 "
   "(chapter undated; its references were accessed November 2023). Grades and levels as printed (Oxford CEBM 2009, cited but not defined "
   "in the chapter). Read at: " + a("https://www.rcr.ac.uk/media/xj1dvihx/12-penile-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "RCR chapter 12")
   + ". And: Clark PE, Spiess PE, Agarwal N, et al. Penile cancer: Clinical Practice Guidelines in Oncology. J Natl Compr Canc Netw "
   "2013;11(5):594-615 (" + doi("10.6004/jnccn.2013.0075") + "); NCCN categories 1, 2A, 2B, 3, all 2A unless noted. Read at: "
   + a("https://escholarship.org/content/qt53d840zs/qt53d840zs.pdf", "full text (eScholarship)") + ".")

# ================================================================================================= nodes: RT and chemoradiation
INPACT = E("InPACT (International Penile Advanced Cancer Trial; ICR-CTSU, UK, and ECOG-ACRIN EA8134, US; NCT02305654, ISRCTN13580965)",
           "inguinal node dissection alone vs neoadjuvant chemotherapy vs neoadjuvant chemoradiation before dissection; then, for high risk, "
           "prophylactic pelvic node dissection plus chemoradiation vs chemoradiation alone", [
    "Phase III, international, open label, Bayesian design (no formal hypothesis test), two sequential randomisations. Penile SCC, any T, N1-3, "
    "M0, ECOG 0-2, no prior chemotherapy or RT. Primary endpoint overall survival.",
    "First randomisation: inguinal node dissection (ILND) alone; or up to 4 cycles of TIP (paclitaxel, ifosfamide, cisplatin) then ILND; or "
    "chemoradiation then ILND about 6 weeks later: 45 Gy in 25 fractions over 5 weeks (6-10 MV IMRT) with weekly cisplatin 40 mg/m2 if GFR "
    "over 45 mL/min.",
    "Second randomisation (extranodal extension, bilateral nodes or 3 or more involved nodes at ILND): prophylactic pelvic node dissection plus "
    "chemoradiation vs chemoradiation alone; patients without neoadjuvant chemoradiation get adjuvant chemoradiation in both arms.",
    ("RT standard (Cooper S, Nicholson S, Crook J, et al. Int J Radiat Oncol Biol Phys 2025;123(1):171-182, " + P("40180061", "10.1016/j.ijrobp.2025.03.022")
     + "): all 25 fractions over 5 weeks with weekly cisplatin 40 mg/m2.", [
        "Neoadjuvant: 45 Gy (1.8 Gy per fraction) to involved inguinal and pelvic nodal groups and prepubic fat, common iliac nodes if pelvic "
        "nodes are involved.",
        "Adjuvant: 54 Gy (2.16 Gy per fraction) to high-risk compartments and prepubic fat, 45 Gy to a low-risk contralateral groin, residual "
        "macroscopic disease boosted to 57 Gy.",
        "Volumes (full definitions, including one-sided pelvic treatment, in the next box): inguinal vessels expanded 30 mm anteriorly and medially and 10 mm posteriorly, laterally and inferiorly; pelvic vessels "
        "7 mm; presacral nodes excluded; PTV 5-8 mm. Constraints include rectum V54 under 35%, bladder V54 under 25%, bowel bag V54 under "
        "0.5 cm3, femoral head and neck V50 under 50%.",
    ]),
    "Accrual: target cut from 400 to 200 in 2021; 114 of 200 by November 2023 (congress report). Recruitment ran from 12 May 2017 to 31 May 2025 "
    "(CRUK); the final number was not found. Estimated primary completion 31 May 2027 (ClinicalTrials.gov, last update 31 August 2026).",
    "Results: none published or presented by 21 December 2026.",
], read=[("RT standard (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12396133/"),
         ("ClinicalTrials.gov record", "https://classic.clinicaltrials.gov/ct2/show/NCT02305654"),
         ("CRUK trial page", "https://www.cancerresearchuk.org/about-cancer/find-a-clinical-trial/a-study-looking-at-treatment-of-cancer-of-the-penis-that-has-spread-to-the-lymph-nodes-inpact"),
         ("ICR trial page", "https://www.icr.ac.uk/our-research/our-research-centres/clinical-trials-and-statistics-unit/clinical-trials/inpact"),
         ("SUO 2023 report", "https://www.urotoday.com/conference-highlights/suo-2023/suo-2023-testicular-and-penile-cancer/148297-suo-2023-updates-from-the-inpact-trial.html")],
   tags=["No results yet"])

ROBINSON = E("Robinson 2018 (EAU Penile Cancer Guidelines Panel)", "adjuvant inguinal RT after node dissection: systematic review", [
    "Robinson R, Marconi L, MacPepple E, et al. Risks and Benefits of Adjuvant Radiotherapy After Inguinal Lymphadenectomy in Node-positive "
    "Penile Cancer: A Systematic Review by the European Association of Urology Penile Cancer Guidelines Panel. Eur Urol 2018;74(1):76-83. "
    + doi("10.1016/j.eururo.2018.04.003") + ". 7 retrospective studies at high risk of bias, 1,605 men; no pooled analysis.",
    "Regional recurrence after adjuvant inguinal RT 10% to 91.7%. Only one study reported toxicity. The two studies that compared with and "
    "without adjuvant RT found no significant difference.",
    "Conclusion: no benefit shown for relapse or survival; adjuvant inguinal RT \"cannot be recommended for routine practice\".",
], read=[("UroToday abstract", "https://www.urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/103912-risks-and-benefits-of-adjuvant-radiotherapy-after-inguinal-lymphadenectomy-in-node-positive-penile-cancer-a-systematic-review-by-the-european-association.html")],
   tags=[ABS, NORCT])

SACHDEVA = E("Sachdeva 2024 (EAU-ASCO Penile Cancer Guidelines Panel)", "management of node-positive penile cancer: systematic review", [
    "Sachdeva A, McGuinness L, Zapala L, et al. Management of Lymph Node-positive Penile Cancer: A Systematic Review. Eur Urol 2024;85:257-273. "
    + doi("10.1016/j.eururo.2023.04.018") + ". 107 studies, 9,582 patients: 2 randomised trials (both surgical: videoendoscopic vs open "
    "dissection, and wound closure; neither involved RT), 28 non-randomised comparative studies, 77 case series. No meta-analysis; evidence "
    "rated low quality.",
    "Abstract: \"Adjuvant radiotherapy may benefit pN2-3 but not pN1 disease.\"",
    "Neoadjuvant chemotherapy (11 studies, 410 patients, qualitative pooled summary): pathological complete response 13%, objective response "
    "51%, 5-year OS 29% (95% CI 17-37%), grade 3 or higher toxicity 51%, chemotherapy-related death 4.0%.",
], read=[("author accepted full text", "https://openaccess.sgul.ac.uk/116175/12/1-s2.0-S0302283823027793-main.pdf")],
   tags=[NORCT])

OTTENHOF = E("Ottenhof 2023 (Netherlands Cancer Institute)", "primary chemoradiation for locoregionally advanced penile cancer", [
    "Ottenhof SR, de Vries HM, Doodeman B, et al. A Prospective Study of Chemoradiotherapy as Primary Treatment in Patients With Locoregionally "
    "Advanced Penile Carcinoma. Int J Radiat Oncol Biol Phys 2023;117(1):139-147. " + P("37030606", "10.1016/j.ijrobp.2023.03.066") + ".",
    "Prospective, single centre, single arm, 33 patients (29 stage IV). 49.5 Gy in 33 fractions of 1.5 Gy to inguinal and pelvic regions, "
    "boost to 59.4 Gy in 33 fractions of 1.8 Gy to the primary and PET-positive disease; mitomycin C on day 1 and capecitabine on RT days. "
    "Primary endpoint 1-year PFS of 50% or more.",
    "Median follow-up 41 months. Response 73% (24/33), complete response 39%; 52% had later surgery (27% salvage). PFS 34% at 1 year and 31% "
    "at 2 years, so the target was missed; OS 73% and 46%. Grade 3 toxicity 33%, no grade 4-5.",
    "Conclusion: chemoradiation is \"a viable option\" with acceptable toxicity. The EAU-ASCO panel finds one observational study insufficient "
    "for a recommendation over established options.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/37030606/")], tags=["Prospective single-arm", ABS])

TANG = E("Tang 2017 (4 international centres)", "adjuvant pelvic RT vs none after pelvic node dissection for pN3 (pelvic node-positive) disease", [
    "Tang DH, Djajadiningrat R, Diorio G, et al. Urol Oncol 2017;35(10):605.e17-605.e23. " + P("28666722", "10.1016/j.urolonc.2017.06.001")
    + ". 1980-2013, 92 patients after inguinal and pelvic dissection; 40 (43.5%) had pelvic RT (27 of 40 with a recorded dose: 50 Gy in 25 "
    "fractions). Median follow-up 9.3 months.",
    "Median OS 12.2 vs 8 months (p=0.044), disease-specific survival 14.4 vs 8 months (p=0.023). Multivariable, no RT vs RT: OS HR 1.7 "
    "(95% CI 1.01-2.92), disease-specific survival HR 1.9 (1.09-3.36), recurrence HR 1.8 (1.06-3.12). The authors call for confirmation in trials.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7771352")], tags=[RETRO])
WINTERS = E("Winters 2018 (US National Cancer Database)", "adjuvant RT vs none after node dissection for stage III", [
    "Winters BR, Kearns JT, Holt SK, et al. Urol Oncol 2018. " + pm("29174944") + ". 1998-2012, 589 patients; 136 (23%) had adjuvant RT.",
    "OS HR with adjuvant RT 0.58 (95% CI 0.39-0.86); N2 0.53 (0.32-0.88); N1 1.36 (0.60-3.09).",
], read=[("abstract (theMednet)", "https://www.themednet.org/publications/is-there-a-benefit-to-adjuvant-radiation-in-stage-iii-penile-cancer-after-lymph-node-dissection-findings-from-the-national-cancer-database")],
   tags=[REG, ABS])
JOHNSTONE = E("Johnstone 2019 (4 international centres)", "adjuvant inguinopelvic RT by extranodal extension in pN3", [
    "Johnstone PAS, Boulware D, Djajadiningrat R, et al. Eur Urol Focus (published online 13 October 2018). " + pm("30327282")
    + ". 93 patients with pN3 disease; usual dose 50 Gy in 25 fractions; inguinal extranodal extension 72%, pelvic 49%.",
    "Without extranodal extension, inguinopelvic RT was associated with better OS (p=0.037) and recurrence-free survival (p=0.006); with "
    "extranodal extension, only with better disease-specific survival (p=0.041). Benefit for regional control appeared limited to patients "
    "without extranodal extension.",
], read=[("UroToday abstract", "https://urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/107893-primary-penile-cancer-the-role-of-adjuvant-radiation-therapy-in-the-management-of-extranodal-extension-in-lymph-nodes.html")],
   tags=[RETRO, ABS])
AGER = E("Ager 2021 (St George's and Leeds, UK)", "adjuvant RT for pN3", [
    "Ager M, Njoku K, Serra M, et al. BJU Int 2021;128(4):451-459. " + doi("10.1111/bju.15309") + ". 146 patients; 121 completed RT; most "
    "common regimen 45 Gy in 20 fractions.",
    "5-year recurrence-free survival 51%, cancer-specific survival 51%, OS 44%. Of 125 who started RT, 55 relapsed; 26 of the 30 nodal relapses "
    "were in-field. (ESMO-EURACAN 2024 cites this series for more in-field recurrences at 50 Gy or less.)",
], read=[("White Rose abstract", "https://eprints.whiterose.ac.uk/id/eprint/169834/")], tags=[RETRO, ABS])
CHEN = E("Chen 2020 (US SEER)", "chemotherapy plus RT vs chemotherapy alone in node-positive disease", [
    "Chen WK, Wu ZG. Transl Androl Urol 2020;9(6):2587-2595. " + doi("10.21037/tau-20-1044") + ". 294 patients; median follow-up 25 months.",
    "Cancer-specific survival HR with added RT 0.90 (95% CI 0.63-1.29) overall; in N3 0.54 (0.30-0.98), 2-year cancer-specific survival 51% vs "
    "24%; no difference in N0-N2.",
], read=[("full text", "https://tau.amegroups.org/article/view/55772/html")], tags=[REG])

NODE_BOX = S("after:Treatment_Guidelines", "Inguinal and pelvic nodes: radiotherapy and chemoradiation",
             [INPACT, ROBINSON, SACHDEVA, OTTENHOF, TANG, WINTERS, JOHNSTONE, AGER, CHEN],
             intro="InPACT is the only randomised trial of nodal RT in penile cancer and has no results yet. No meta-analysis with a pooled "
                   "effect of adjuvant or neoadjuvant RT or chemoradiation exists: the two EAU panel systematic reviews are narrative. "
                   "Below them, because nothing better exists, are the one prospective chemoradiation study and the largest retrospective "
                   "and registry analyses, each tagged.")

# ================================================================================================= InPACT target volumes
_CR = 'Cooper S, Nicholson S, Crook J, et al. Int J Radiat Oncol Biol Phys 2025;123(1):171-182'
def _row(*cells, th=False):
    t = "th" if th else "td"
    return "<tr>" + "".join(f"<{t}>{c}</{t}>" for c in cells) + "</tr>"
INPACT_CTV = HTML("after:Treatment_Guidelines", (
    "<h4>InPACT radiotherapy target volumes (CTV definitions)</h4>"
    "<p>" + tag("Trial protocol standard, not outcome data") + " From the InPACT radiotherapy standardisation paper: " + _CR + " ("
    + P("40180061", "10.1016/j.ijrobp.2025.03.022") + "), an international consensus written for the trial. Doses: 45 Gy, 54 Gy or 57 Gy, "
    "all in 25 fractions over 5 weeks (1.8, 2.16 and 2.28 Gy per fraction), IMRT or VMAT, weekly cisplatin 40 mg/m2 if GFR over 45 mL/min. "
    "Wording below is paraphrased except where in quotation marks.</p>"
    "<p><b>Laterality: one pelvic side can be treated alone.</b> \"Each side of the pelvis should be considered separately\"; the paper "
    "states that this \"allows for asymmetric nodal volumes\", unlike vulvar and anal cancer, where nodal volumes are symmetrical. Its "
    "example: \"if the left groin is node negative, then left-sided pelvic treatment is not indicated\". Right and left pelvic and inguinal "
    "CTVs are contoured as separate structures (CTV_Pelvis_R/L, CTV_Inguinal_R/L), and each side gets its own dose from Table 1 below. "
    "The common iliac CTV is a single bilateral volume, treated only when pelvic nodes are involved.</p>"
    "<ul>"
    "<li><b>CTV_Pelvis_R / CTV_Pelvis_L</b> (external iliac, internal iliac and obturator nodes): the vessels expanded 7 mm laterally, "
    "medially, anteriorly and posteriorly, with an extra 10 mm along the iliopsoas for the anterolateral external iliac nodes; external "
    "and internal iliac regions joined with an 18 mm \"roller ball\" along the lateral pelvis; bone, muscle, bowel and bladder edited out. "
    "Caudal extent: \"the slice at the top of the femoral heads\". Presacral nodes are not included.</li>"
    "<li><b>CTV_CommonIliac</b>: one bilateral volume, vessels expanded 7 mm, excluding bone, muscle, bowel and sacral nerve roots.</li>"
    "<li><b>CTV_Inguinal_R / CTV_Inguinal_L</b>: the main inguinal vessels expanded 30 mm anteriorly and medially and 10 mm posteriorly, "
    "laterally and inferiorly; \"There should be no expansion superiorly\". Bone, muscle and bladder excluded.</li>"
    "<li><b>CTV_PrepubicFat</b>: a separate structure between the two inguinal volumes, joining both; when only one groin is treated it "
    "crosses the midline to 30 mm medial to the contralateral inguinal vessels; \"The anterior border for prepubic fat should be extended "
    "to the skin\" (an anterior abdominal fat apron is left out). It covers in-transit lymphatics. On the primary site the paper says "
    "the primary is treated by complete excision with negative margins and that involved penile margins are included in this volume "
    "(as summarised by the reading tool, not read verbatim).</li>"
    "<li><b>Cranial and caudal limits</b> for every nodal CTV: at least 2 cm above the most superior and 2 cm below the most inferior "
    "macroscopic disease.</li>"
    "<li><b>Macroscopic nodes</b> (GTV_P pelvic, GTV_I inguinal): GTV plus 5 mm, edited to anatomical barriers. <b>PTV</b>: a uniform "
    "5-8 mm (by institution), not edited.</li>"
    "</ul>"
    '<table class="wikitable"><caption>Which volumes are treated, and to what dose (Table 1 of the paper, cell wording paraphrased)</caption>'
    + _row("Setting", "Pelvic side (each side separately)", "Inguinal side (each side separately)", "Common iliac", "Prepubic fat", th=True)
    + _row("Neoadjuvant (chemoradiation before inguinal dissection)",
           "45 Gy if inguinal disease on that side or histology unknown; none if that groin is negative on imaging and histology",
           "45 Gy if disease present or histology unknown; none if negative", "45 Gy only if pelvic nodes involved", "45 Gy in all",
           )
    + _row("Postoperative, no pelvic dissection",
           "None if that groin is node negative or low risk; 54 Gy if that groin is high risk or there is macroscopic inguinal or "
           "same-side pelvic disease; macroscopic pelvic nodes boosted (54 Gy)",
           "None if node negative; 45 Gy if low risk; 54 Gy if high risk; macroscopic disease boosted to 57 Gy",
           "45 Gy only if pelvic nodes involved", "54 Gy in all (57 Gy if macroscopic disease)")
    + _row("Postoperative, after pelvic dissection",
           "None if that side's pelvic dissection is negative; 54 Gy if positive",
           "None, 45 Gy (low risk) or 54 Gy (high risk); macroscopic disease 57 Gy",
           "None if pelvic dissection negative; 45 Gy if positive", "54 Gy in all (57 Gy if macroscopic inguinal disease)")
    + "</table>"
    "<ul>"
    "<li><b>Risk of each groin</b> (Table 1): low risk is one positive node without extracapsular spread; high risk is extracapsular "
    "spread or 2 or more positive nodes (or macroscopic disease). The Methods text defines \"pathological high risk\" for entry to the "
    "second randomisation (InPACT-pelvis) differently: \"extranodal extension, bilateral nodal involvement, or 3 or more involved nodes\". "
    "The two thresholds differ within the paper, and the trial protocol itself was not read.</li>"
    "<li><b>Contralateral groin with contralateral pelvic disease</b> (Table 1 footnote, postoperative without pelvic dissection): if there "
    "is macroscopic nodal disease in the contralateral pelvis, \"the contralateral inguinal region should be treated to the same dose as "
    "the contralateral pelvis\" (54 Gy), irrespective of that groin's own status.</li>"
    "<li>After pelvic dissection, a low-risk groin gets 45 Gy where high-risk disease lies elsewhere in the pelvis.</li>"
    "<li><b>Organs at risk</b> (optimal, with mandatory limits in brackets where given): rectum V45 under 50% (60%), V54 under 35% (50%); "
    "bladder V45 under 50%, V54 under 25%; bowel bag V45 under 17 cm3 (110), V54 under 0.5 cm3 (6); femoral head and neck V50 under 50% "
    "(mandatory). PTV: D95% at least 98%, D2% at most 107%; target dose is not to be compromised to meet organ constraints.</li>"
    "</ul>"
    "<p>The paper's nodal contouring atlas is in its supplementary material, which was not read. The paper reports no outcomes.</p>"
    '<p class="src">Read at: ' + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12396133/", "full text (PMC)") + "; "
    + a("https://repository.icr.ac.uk/items/8b8aca1e-06b7-4d57-9e10-c1fbe6528b8f", "ICR repository record") + ".</p>"))

# ================================================================================================= systemic therapy
TATA = E("Tata Memorial adjuvant chemotherapy trial (India; CTRI/2016/12/007567)",
         "adjuvant cisplatin-5FU vs cisplatin-paclitaxel after resection and node dissection for high-risk node-positive disease", [
    "Randomised 1:1, open label, phase III, non-inferiority; primary endpoint progression-free survival. March 2017 to October 2024; planned 150, "
    "closed early for slow accrual with 49 randomised (25 vs 24). Eligible: 18-70 years, ECOG 0-2, curative resection with node dissection and "
    "at least one of more than one inguinal node, a node of 4 cm or more, pelvic node or perinodal extension; pN3 84% vs 83.3%. Cisplatin "
    "75 mg/m2 day 1 with 5-FU 1,000 mg/m2 days 1-4, or with paclitaxel 175 mg/m2 day 1, every 3 weeks for 4 cycles. Use of RT was not "
    "reported in the sources read.",
    ("2026 -- final results: Noronha V, Menon N, Shah M, et al. Randomized trial of adjuvant 5-FU-platinum vs paclitaxel-platinum for high-risk "
     "penile cancer. J Natl Cancer Inst, published online 24 August 2026 (volume, pages and DOI not verified). First presented at ASCO 2025, "
     "abstract LBA5012. Median follow-up 69 months.", [
        "Median PFS 12.4 months (95% CI 3.38-not reached) with 5-FU-platinum vs 19.6 months (5.82-not reached) with paclitaxel-platinum; HR 1.16 "
        "(0.55-2.45), p=0.686. Median OS 21.3 vs 36.7 months; HR 1.13 (0.52-2.44), p=0.754.",
        "Grade 3 or higher toxicity 77.3% vs 40.9% (p=0.014); grade 3 or higher haematological 54.5% vs 4.5% (p&lt;0.001); hospitalisation for "
        "toxicity 45.5% vs 9.1%; all cycles completed 48% vs 83.3%. Quality of life and sexual health similar.",
        "Conclusion: paclitaxel-platinum was better tolerated; \"Early termination precluded definitive efficacy comparisons.\" The ASCO 2025 "
        "congress report gives different interim figures; those of the journal abstract are shown.",
    ]),
], read=[("UroToday (journal abstract)", "https://www.urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/171436-randomized-trial-of-adjuvant-5-fu-platinum-vs-paclitaxel-platinum-for-high-risk-penile-cancer.html"),
         ("Urology Times (ASCO 2025 report)", "https://www.urologytimes.com/view/rct-compares-platinum-5-fu-platinum-paclitaxel-in-high-risk-penile-cancer")],
   tags=["Closed early (49 of 150)", ABS])

AZIZI = E("Azizi 2020 (US and international)", "neoadjuvant chemotherapy for locally advanced penile SCC: meta-analysis", [
    "Azizi M, Aydin AM, Hajiran A, et al. J Urol 2020;203(6):1147-1155. " + P("31928407", "10.1097/JU.0000000000000746")
    + ". 10 studies, 182 patients (66 non-taxane platinum, 116 taxane-platinum), none randomised.",
    "Pooled objective response 53% (95% CI 42-64), pathological complete response 16%, grade 3 or higher toxicity 40% (19-64), overall mortality "
    "55% (40-70). Non-taxane vs taxane-platinum: response 55% vs 49%, complete response 9% vs 20%, toxicity 26% vs 49%.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/31928407")], tags=[ABS, NORCT])
YI = E("Yi 2022 (China)", "neoadjuvant chemotherapy for locally advanced penile cancer: updated meta-analysis", [
    "Yi XYL, Cao DH, You PH, et al. Asian J Androl 2022;24(2):180-185. " + pm("34975068") + ". 14 studies.",
    "Pooled objective response 0.57, pathological complete response 0.11, grade 3 or higher toxicity 0.36 (confidence intervals not shown in "
    "the abstract read). Taxane-platinum vs non-taxane: response 0.57 vs 0.54, complete response 0.14 vs 0.07, toxicity 0.41 vs 0.26. "
    "Responders survived longer than non-responders.",
], read=[("DOAJ abstract", "https://doaj.org/article/e571e6520c3f4138a3daed88d67c6179")], tags=[ABS, NORCT])
PAZ = E("Paz Rojas 2022 (Colombia)", "adjuvant vs neoadjuvant chemotherapy for node-positive disease: meta-analysis", [
    "Paz Rojas JF, Ballestas Almario CA, García-Perdomo HA. Urol Oncol 2022;40(5):200.e11-200.e18. " + pm("35307290")
    + ". Observational studies, 1,197 patients (7 reporting OS, 3 PFS).",
    "Pooled OS HR 1.41 (95% CI 0.99-2.02) and PFS HR 1.63 (1.09-2.44); the abstract read does not state the reference arm. The authors found "
    "no OS difference between adjuvant and neoadjuvant chemotherapy and better PFS with adjuvant chemotherapy.",
], read=[("BVS abstract record", "https://busqueda.bvsalud.org/portal/resource/pt/mdl-35307290")], tags=[ABS, NORCT])
NORONHA = E("Noronha 2025 (Brazil)", "immune checkpoint inhibitors in advanced penile cancer: meta-analysis", [
    "Noronha MM, Almeida LFC, Passos PRC, et al. Clin Genitourin Cancer, published online 22 December 2025 (volume, pages and DOI not "
    "verified). 12 single-arm cohorts, 488 patients.",
    "Pooled objective response 34.1% (95% CI 20.6-56.5): with chemotherapy 60.7% vs checkpoint inhibitor alone 16.7%. 12-month PFS 62.6%, "
    "12-month OS 80.2%; immune-related adverse events grade 3 or higher 13.8%. The authors call the result hypothesis-generating.",
], read=[("UroToday abstract", "https://www.urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/166193-efficacy-and-safety-of-immune-checkpoint-blockade-in-locally-advanced-or-metastatic-penile-cancer-a-systematic-review-and-meta-analysis.html")],
   tags=[ABS, NORCT])
PAGLIARO = E("Pagliaro 2010 (MD Anderson; NCT00512096)", "neoadjuvant TIP before node dissection for N2-N3 disease", [
    "Pagliaro LC, Williams DL, Daliani D, et al. J Clin Oncol 2010;28(24):3851-3857. " + P("20625118", "10.1200/JCO.2010.29.5477")
    + ". 30 patients (40 planned); paclitaxel 175 mg/m2 day 1, ifosfamide 1,200 mg/m2 days 1-3, cisplatin 25 mg/m2 days 1-3, 4 cycles.",
    "Median follow-up 34 months. Response 50% (15/30; 95% CI 31-69%), 3 pathological complete responses; 22 had surgery; 9 (30%) alive without "
    "recurrence. Median time to progression 8.1 months, OS 17.1 months; response was associated with both.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2940402")], tags=[SA2])
HERCULES = E("HERCULES (LACOG 0218, Brazil; NCT04224740)", "pembrolizumab plus platinum-5FU, first line, advanced disease", [
    "Maluf FC, Trindade K, Preto D, et al. JAMA Oncol 2025;11(11):1314-1320. " + P("40965911", "10.1001/jamaoncol.2025.3266")
    + ". 37 enrolled, 33 evaluable; 5-FU 1,000 mg/m2/day days 1-4 with cisplatin 70 mg/m2 or carboplatin AUC 5, plus pembrolizumab 200 mg, every "
    "3 weeks for 6 cycles, then pembrolizumab.",
    "Median follow-up 24 months. Response 39.4% (95% CI 22.9-57.9), one complete response; median PFS 5.4 months, OS 9.6 months. "
    "Treatment-related grade 3-4 events 51.4%.",
], read=[("UroToday abstract", "https://www.urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/163306-pembrolizumab-plus-platinum-based-chemotherapy-for-patients-with-advanced-penile-cancer-the-nonrandomized-hercules-lacog-0218-clinical-trial.html"),
         ("ASCO Post", "https://ascopost.com/articles/2025/10-october/pembrolizumab-plus-platinum-based-chemotherapy-in-advanced-penile-cancer/")],
   tags=[SA2, ABS])
PERICLES = E("PERICLES (Netherlands Cancer Institute; NCT03686332)", "atezolizumab with or without RT, advanced disease", [
    "de Vries HM, Rafael TS, Gil-Jimenez A, et al. J Clin Oncol 2023;41(31):4872-4880. " + P("37487169", "10.1200/JCO.22.02894")
    + ". 32 patients; atezolizumab 1,200 mg every 3 weeks for up to 1 year; 20 patients judged likely to benefit received concurrent "
    "normofractionated IMRT (not randomised; dose not in the sources read).",
    "Median follow-up 29.1 months. 1-year PFS 12.5% (95% CI 5.0-31.3), missing the 15% target; with RT 10%, without 16.7%. Response 16.7% "
    "(2 complete). Median OS 11.3 months. Grade 3-4 RT-related events 65% (13/20).",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/07-july/atezolizumab-with-or-without-radiotherapy-in-advanced-penile-cancer/")],
   tags=["Non-randomised phase II", "Journal news report"])

SYS_BOX = S("after:Treatment_Guidelines", "Systemic therapy with or around radiotherapy",
            [TATA, AZIZI, YI, PAZ, NORONHA, PAGLIARO, HERCULES, PERICLES],
            intro="One randomised trial has reported (Tata Memorial, closed early). The meta-analyses pool non-randomised series. The three "
                  "single-arm or non-randomised phase II trials listed are the evidence the guidelines cite for neoadjuvant TIP and "
                  "first-line chemo-immunotherapy, and the one trial combining immunotherapy with RT. Awaited: InPACT (above), BRAVA "
                  "(randomised phase II, cemiplimab maintenance vs best supportive care; not yet recruiting in late 2025) and a planned "
                  "randomised trial of immunotherapy plus platinum vs platinum (congress report only).")

# ================================================================================================= primary: surgery vs RT
SAKALIS = E("Sakalis 2022 (EAU-ASCO Penile Cancer Guidelines Panel; PROSPERO CRD42021270148)",
            "treatment of the primary tumour, including brachytherapy and EBRT vs surgery: systematic review", [
    "Sakalis VI, Campi R, Barreto L, et al. What Is the Most Effective Management of the Primary Tumor in Men with Invasive Penile Cancer: A "
    "Systematic Review of the Available Treatment Options and Their Outcomes. Eur Urol Open Sci 2022;40:58-94. "
    + P("35540709", "10.1016/j.euros.2022.04.002") + ". 88 studies to May 2021 (16 non-randomised comparative studies, 72 case series), "
    "no randomised trials; \"lack of RCTs precluded quantitative pooling\", so crude cumulative rates are given. 21 RT studies.",
    "Brachytherapy (1,222 men, all circumcised first): cumulative 5-year recurrence-free rate 78.6% (861/1,096); penile preservation 86.3% "
    "(69.5-96.5%). EBRT (2 series, 67 men): 5-year recurrence-free rate 55.2% (37/67); preservation 62.0-69.2%. Comparators: penile-sparing "
    "surgery 82.0% (case series), amputation 83.9%.",
    "Brachytherapy toxicity: ulceration 24.2% (2.6-43%), meatal or urethral stenosis 20.0% (1.3-40%), necrosis up to 17.7% in individual series; "
    "potency kept in 81.5-100%. EBRT: urethral or meatal stenosis 26.9-29%.",
    "Conclusion: brachytherapy gives better 5-year recurrence-free rates than EBRT, comparable to penile-sparing surgery; RT carries a higher "
    "risk of local recurrence but may better preserve sexual function and quality of life.",
], read=[("full text", "https://openaccess.sgul.ac.uk/116195/1/1-s2.0-S2666168322000775-main.pdf"),
         ("PMC record", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9079254/")], tags=[NORCT])
HASAN = E("Hasan 2015 (US)", "brachytherapy vs penectomy: meta-analysis", [
    "Hasan S, Francis A, Hagenauer A, et al. The role of brachytherapy in organ preservation for penile cancer: a meta-analysis and review of "
    "the literature. Brachytherapy 2015;14(4):517-524. " + P("25944394", "10.1016/j.brachy.2015.03.008")
    + ". 19 retrospective studies (1984-2012), 2,178 men: surgery 1,505, brachytherapy 673. Median follow-up 59 months (penectomy) and 67 "
    "months (brachytherapy).",
    "5-year OS 76% surgery vs 73% brachytherapy, OR 1.17 (95% CI 0.95-1.44), p=0.128. 5-year local control 84% vs 79%, OR 1.45 (1.09-1.92), "
    "p=0.009. Organ preservation with brachytherapy 74%. Stage I-II: no significant difference (OS 80% vs 79%, local control 86% vs 84%).",
    "Conclusion (paraphrase): penectomy gave better local control but no survival benefit, suggesting brachytherapy failures can often be "
    "salvaged by surgery.",
], read=[("UroToday abstract", "https://urotoday.com/recent-abstracts/urologic-oncology/penile-cancer/81045-the-role-of-brachytherapy-in-organ-preservation-for-penile-cancer-a-meta-analysis-and-review-of-the-literature-abstract.html"),
         ("ScienceDirect abstract page", "https://www.sciencedirect.com/science/article/abs/pii/S1538472115004560")],
   tags=[ABS, NORCT])
HU = E("Hu 2017 (China)", "brachytherapy vs penectomy: meta-analysis", [
    "Hu X, Huang J, Wen S, Fu J, Chen M. Comparison of efficacy between brachytherapy and penectomy in patients with penile cancer: a "
    "meta-analysis. Oncotarget 2017;8(59):100469-100477. " + doi("10.18632/oncotarget.18761") + ". 22 retrospective studies, about 2,560 "
    "patients (746 brachytherapy, 1,814 penectomy); random effects. Many source series probably overlap with Hasan 2015.",
    "Brachytherapy vs penectomy: 5-year OS 76% (95% CI 71-81) vs 74% (69-79), OR 1.11 (0.91-1.36), p=0.284; 5-year local control 80% (77-83) "
    "vs 85% (82-88), OR 0.72 (0.58-0.90), p=0.003; DFS 72% vs 77%, OR 0.77 (0.63-0.93). Heterogeneity not reported.",
    "Conclusion: \"Penectomy provided better control efficacy, and not improved the survival status compared with brachytherapy solely.\"",
], read=[("full text (Oncotarget)", "https://oncotarget.com/article/18761/text")], tags=[NORCT])
MURESAN = E("Muresan 2026 (PROSPERO CRD420251136499)", "organ-sparing RT for penile cancer: systematic review", [
    "Muresan A, Domnutiu Suciu M, Schitcu VH, et al. Organ-sparing radiotherapy in penile cancer: therapeutic approaches. Int Urol Nephrol "
    "2026;58(9):3419-3438. " + doi("10.1007/s11255-026-05135-y") + ". 18 studies (2010-2025), 1,137 patients, about 90% retrospective; narrative "
    "synthesis without pooling.",
    "5-year cancer-specific survival 85-100% (9 studies); penile preservation 66-100%; surgical salvage of local failure successful in "
    "77-100%; meatal or urethral stenosis 7-43%.",
    "Conclusion: penile brachytherapy is \"an effective, curative-intent, organ-sparing treatment for T1-T2 disease\"; no modality has been "
    "shown superior.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13506616/"),
         ("Springer", "https://link.springer.com/article/10.1007/s11255-026-05135-y")], tags=[NORCT])
PRIMARY_BOX = S("after:Surgery_vs._RT", "Radiotherapy for the primary tumour: systematic reviews and meta-analyses",
                [SAKALIS, HASAN, HU, MURESAN],
                intro="No randomised trial of RT for the primary tumour, or of RT vs surgery, has been published; the EAU panel, ESMO-EURACAN "
                      "2024 (\"large randomised trials unfeasible\") and the reviews below say so. These pooled analyses rest on retrospective "
                      "series with selection bias.")

# ================================================================================================= brachytherapy
BT_GL = G("after:Brachytherapy", "Recommendations: ABS-GEC-ESTRO 2013 and French SFRO 2025 (abstracts only)", [
    ("ABS-GEC-ESTRO 2013:", "brachytherapy is supported as initial treatment for \"invasive T1, T2, and selected T3\" penile cancer; LDR iridium-192 "
     "wire and PDR are established; for HDR \"the optimal HDR dose and fractionation schemes are being developed\"; penile preservation about 70% "
     "at 10 years; main morbidity meatal stenosis and soft-tissue ulceration (non-healing ulcers may be treated with hyperbaric oxygen). Doses "
     "and dose-volume constraints are in the full text, which was not read.", ""),
    ("SFRO 2025:", "\"Organ-preservation with brachytherapy should be discussed whenever it is possible\" for tumours limited to the glans; for "
     "locoregionally advanced disease \"chemoradiotherapy as primary treatment could be discussed\"; centralised care; sentinel node biopsy from "
     "T1b with HPV status. Doses are in the full text, which was not read.", ""),
], "From: Crook JM, Haie-Meder C, Demanes DJ, Mazeron JJ, Martinez AA, Rivard MJ. American Brachytherapy Society-Groupe Européen de "
   "Curiethérapie-European Society of Therapeutic Radiation Oncology (ABS-GEC-ESTRO) consensus statement for penile brachytherapy. "
   "Brachytherapy 2013;12(3) (" + doi("10.1016/j.brachy.2013.01.167") + ", " + pm("23453681") + "); no grading in the abstract. And: Loos G, "
   "Escande A, Aziez S, et al. Radiotherapy for penile cancers: 2025 update. Cancer Radiother 2025;29(7-8):104761 ("
   + doi("10.1016/j.canrad.2025.104761") + "). Read at: "
   + a("https://www.qxmd.com/r/23453681", "ABS-GEC-ESTRO abstract (QxMD)") + "; "
   + a("https://www.em-consulte.com/article/1782254", "SFRO 2025 abstract (EM Consulte)") + ".")
SFRO_SERIES = E("French SFRO brachytherapy group (4 centres)", "brachytherapy for T1-T3 N0-2 penile carcinoma, the largest series", [
    "Oncological Outcomes and Organ Preservation After Brachytherapy for Penile Carcinoma: A Multicentric Retrospective Study. Int J Radiat "
    "Oncol Biol Phys 2025;123(5):1269-1276. " + P("40889719", "10.1016/j.ijrobp.2025.07.052") + ". 408 patients treated 1970-2020 with LDR, "
    "PDR or HDR. Median follow-up 76 months.",
    "5-year local control 86%, penile preservation 85%, OS 82%. Acute grade 2 or higher toxicity 34.3%; late urethral stenosis 18.1%. Prior "
    "circumcision was associated with less acute grade 2 or higher toxicity.",
    "Listed because it is the largest brachytherapy cohort and was published after all the pooled analyses above.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/40889719/")], tags=[RETRO, ABS])
BT_BOX = S("after:Brachytherapy", "Largest brachytherapy series", [SFRO_SERIES])


def main():
    # boxes for one heading are inserted straight after it, so each heading's boxes are written in reverse display order
    display = [
        STAGING,
        SLN_GL, SLN_BOX,
        EAU, ESMO, RCR, NODE_BOX, INPACT_CTV, SYS_BOX,
        PRIMARY_BOX,
        BT_GL, BT_BOX,
    ]
    by_anchor = {}
    order = []
    for s in display:
        place = s.split('data-place="', 1)[1].split('"', 1)[0]
        if place not in by_anchor:
            order.append(place)
        by_anchor.setdefault(place, []).append(s)
    sections = [TOP]
    for place in order:
        sections.extend(by_anchor[place][::-1])
    write(PAGE, "Penile cancer chapter: current guidelines (EAU-ASCO 2023/2026, ESMO-EURACAN 2024, RCR, NCCN 2013, ABS-GEC-ESTRO 2013, "
                "SFRO 2025) and all level-1 evidence (no randomised trial of RT has reported; InPACT awaited), with systematic reviews, "
                "meta-analyses and the best lower-level evidence tagged", D, sections)
    f = os.path.join(ROOT, "data", "refs_penile.json")
    if REFS:
        json.dump(REFS, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(len(REFS), "references without a PubMed ID written to data/refs_penile.json")
    elif os.path.exists(f):
        print("all supporting papers have PubMed IDs")


if __name__ == "__main__":
    main()
