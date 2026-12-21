#!/usr/bin/env python3
"""Write the NeoRO update files for the testis chapter (pages Testis, Testis/Overview, Testis/Staging, Testis/Seminoma,
Testis/NSGCT, Testis/NSGCT/Randomized), 21 December 2026.

Numbers were read at the sources in each entry's "Read at" line during the 21 December 2026 research session
(notes: /home/claude/work/notes/testis_A_seminoma_stage1.md, testis_B_seminoma_stage2_3.md, testis_C_nsgct.md,
testis_D_guidelines.md). Nothing was added from memory. The EAU 2026 recommendations and the RCR schedules were re-read
at source in the same session.

The germ cell chapter (Germ_cell, Germ_cell/Guidelines, Germ_cell/Extragonadal) is written by scripts/gen_germ_cell.py;
this chapter links to it for the full guideline summaries and the randomised salvage trials instead of repeating them.

Run: python3 scripts/gen_testis.py, then python3 scripts/build_site.py.
PubMed links: a PMID is linked only when data/pmids_testis.json (GitHub Actions, scripts/resolve_pmids.py, input
data/refs_testis.json) confirms it with a title match of 0.85 or more; otherwise the DOI is linked.

Several boxes with the same place appear on the page in the reverse of their order in the list passed to write().
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neoro_lib import ROOT, E, S, HTML, G, a, wiki, tag, esc, write  # noqa: E402
from testis_refs import R  # noqa: E402

D = "2026-12-21"
try:
    _PM = json.load(open(os.path.join(ROOT, "data", "pmids_testis.json"), encoding="utf-8"))
except FileNotFoundError:
    _PM = {}
USED = set()
# Checked by hand: the PubMed record has the same PMID, first author, journal and year, and its title extends the one cited here.
HAND_CHECKED = {"weissbach2000"}


def _ok(key):
    hit = _PM.get(key) or {}
    return bool(hit.get("pmid") and ((hit.get("score") or 0) >= 0.85 or key in HAND_CHECKED))


def ids(key):
    """DOI and (checked) PubMed links for a reference."""
    USED.add(key)
    first, year, title, pmid, d = R[key]
    hit = _PM.get(key) or {}
    ok = _ok(key)
    out = []
    if d:
        out.append(a(f"https://doi.org/{d}", f"doi:{d}"))
    if ok:
        out.append(a(f"https://pubmed.ncbi.nlm.nih.gov/{hit['pmid']}/", "PubMed"))
    return ", ".join(out)


def C(key, text):
    """Citation text followed by its identifier links."""
    l = ids(key)
    return f"{text}" + (f" {l}." if l else "")


def GR(key, label):
    """A supporting paper inside a guideline box (cyan list)."""
    USED.add(key)
    first, year, title, pmid, d = R[key]
    hit = _PM.get(key) or {}
    if _ok(key):
        url = f"https://pubmed.ncbi.nlm.nih.gov/{hit['pmid']}/"
    elif d:
        url = f"https://doi.org/{d}"
    else:
        return label
    return f'<a href="{esc(url)}" title="{esc(title)}">{label}</a>'


def refs(*items):
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


ABS = "Abstract only"
CONG = "Congress report only"
RETRO = "Retrospective series"
REG = "Registry analysis"
SA2 = "Single-arm phase II"
NORCT = "No randomised trials included"
NOPOOL = "No pooled analysis"
EARLY = "Early results only"
PROSP = "Prospective, not randomised"
SECOND = "Read second-hand only"

EAU_URL = "https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Testicular-Cancer-2026.pdf"
ESMO_URL = "https://core.ac.uk/download/519051553.pdf"
RCR_URL = "https://www.rcr.ac.uk/media/lo2lt1e0/17-seminoma-radiotherapy-dose-fractionation-fourth-edition.pdf"
CUA_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9245964"
GLPAGE = wiki("Germ_cell/Guidelines", "Germ cell guidelines page")


def eau_src():
    return ("From: EAU Guidelines on Testicular Cancer, limited update March 2026 (Heidenreich A, chair), EAU Guidelines Office, "
            "Arnhem; summary paper " + C("eau2026", "Patrikidou A et al. Eur Urol 2026;90:163-174") + " Strength: Strong or Weak; LE "
            "modified from Oxford CEBM (as stated in the summary paper). Read at: " + a(EAU_URL, "EAU 2026 full guideline (PDF)") + ".")


def esmo_src():
    return ("From: " + C("esmo2022", "Oldenburg J, Berney DM, Bokemeyer C, et al. Testicular seminoma and non-seminoma: ESMO-EURACAN "
            "Clinical Practice Guideline. Ann Oncol 2022;33(4):362-375") + " Levels [I-V, A-D]; the grading table (Supplementary Table "
            "S2) was not read. No later ESMO version was found. Read at: " + a(ESMO_URL, "accepted manuscript (CORE)") + ".")


def rcr_src():
    return ("From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition (launched January 2024), chapter 17: "
            "Seminoma. Grades and levels as printed (Oxford CEBM). Read at: " + a(RCR_URL, "RCR chapter 17 (PDF)") + ".")


def cua_src():
    return ("From: " + C("cua2022", "Hamilton RJ, Canil C, Shrem NS, et al. Canadian Urological Association consensus guideline: "
            "Management of testicular germ cell cancer. Can Urol Assoc J 2022;16(6):155-173") + " No grades; the figure in brackets "
            "is the panel's agreement. Read at: " + a(CUA_URL, "full text (PMC)") + ".")


# ====================================================================================================== Testis (index)
INDEX_TOP = HTML("top", (
    "<h3>What's new in this chapter (December 2026)</h3>"
    "<p>The testis pages of the wikibook date from about 2007-2014 and use the AJCC 7th edition. NeoRO has added the current "
    "guidelines and the level-1 evidence (phase III randomised trials and meta-analyses) on radiotherapy and on the treatments it is "
    "weighed against, published up to December 2026. Where no randomised trial exists, the best prospective or registry data are "
    "listed with a grey tag that says so.</p><ul>"
    "<li><b>" + wiki("Testis/Staging", "Staging") + ":</b> AJCC 8th and UICC 9th edition changes, and the 2021 IGCCCG update.</li>"
    "<li><b>" + wiki("Testis/Overview", "Overview") + ":</b> the IGCCCG 2021 update, and the evidence on second cancers and "
    "cardiovascular disease after radiotherapy (one meta-analysis, dose-response studies, the largest cohorts).</li>"
    "<li><b>" + wiki("Testis/Seminoma", "Seminoma") + ":</b> stage I (mature results of MRC TE10, TE18 and TE19; the TRISST "
    "imaging trial; meta-analyses of surveillance against adjuvant treatment; new risk models), GCNIS dose, stage IIA/B "
    "(meta-analysis of RT against chemotherapy, registry comparisons, SAKK 01/10 carboplatin plus involved-node RT, primary RPLND "
    "trials), advanced disease and residual masses (MRC carboplatin trial, PET studies), target volumes, and guideline boxes "
    "(EAU 2026, ESMO-EURACAN 2022, RCR 4th edition, CUA 2022).</li>"
    "<li><b>" + wiki("Testis/NSGCT", "Non-seminoma") + ":</b> the AUO AH 01/94 13-year update, the 111 study and SWENOTECA "
    "(one cycle of BEP), a meta-analysis of risk factors, stage II, all phase III trials of first-line chemotherapy found, "
    "and radiotherapy for brain metastases.</li></ul>"
    "<p>The full guideline summaries, the randomised salvage chemotherapy trials (IT-94, TIGER) and extragonadal germ cell tumours "
    "are on the " + wiki("Germ_cell", "Germ cell") + " pages. Not readable this session: the current NCCN guideline (needs a login), "
    "the full text of the 2018 ESMO consensus, and several trials whose numbers could be read only in the abstract; each entry "
    "says what was read.</p>"))

# ====================================================================================================== Staging
STAGING = HTML("top", (
    "<h4>Current staging: AJCC 8th (2017) and UICC TNM 9th (2025)</h4>"
    "<p>The table below is the AJCC 7th edition. The AJCC 8th edition changed the primary tumour (pT) categories; the UICC TNM 8th "
    "edition did not adopt these changes, and the UICC 9th edition (used by the EAU 2026 guideline and in the UK from 1 January "
    "2026) adopted part of them. As described in the sources read (the AJCC manual and the UICC book themselves were not read):</p><ul>"
    "<li><b>pT1a / pT1b (AJCC 8th only):</b> pure seminoma confined to the testis is split by size at 3 cm; the split does not change "
    "the stage group, and it is not used for non-seminoma. The sources word the boundary differently (under 3 cm vs 3 cm or more; or "
    "3 cm or less vs more than 3 cm), so the exact wording was not confirmed. In one series of 58 pT1 seminomas, recurrence did not "
    "differ between pT1a and pT1b.</li>"
    "<li><b>pT2:</b> AJCC 8th moves invasion of the hilar soft tissue and of the epididymis to pT2. UICC 9th defines pT1 as "
    "\"Tumour limited to testis, including the rete testis, but without vascular/lymphatic invasion or invasion of the epididymis\" "
    "and pT2 as \"Tumour limited to testis with vascular/lymphatic invasion, or invading hilar soft tissue or epididymis\" (or "
    "through the tunica albuginea into the tunica vaginalis). That UICC 9th thereby changed these two points from UICC 8th is NeoRO's "
    "reading of the definitions; no source read lists the changes.</li>"
    "<li><b>Spermatic cord:</b> pT3 is direct invasion of the spermatic cord; AJCC 8th counts discontinuous involvement of the cord "
    "as M1. UICC 9th mentions both the pT1a/pT1b split and this M1 rule only as footnotes attributed to AJCC.</li>"
    "<li><b>N, M, S and stage groups</b> in UICC 9th are as in the table below (S1: LDH under 1.5 x ULN, hCG under 5,000 mIU/mL "
    "and AFP under 1,000 ng/mL; S3: LDH over 10 x ULN, hCG over 50,000 or AFP over 10,000). No source read listed changes to N, M, S "
    "or stage groups between AJCC 7th and 8th.</li></ul>"
    '<p class="src">Read at: ' + a("https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets-v9/testis-tumours",
                                     "NHS NDRS TNM 9 staging sheet") + "; "
    + a("https://www.rcpath.org/resourceLibrary/testis-tnm9.html", "RCPath appendix A (UICC TNM 9)") + "; "
    + a("https://uroweb.org/guidelines/testicular-cancer/chapter/staging-amp-classification-systems", "EAU 2026 staging chapter") + "; "
    + C("fontes2020", "Fontes-Sousa M et al. BMC Urol 2020;20:127") + " ("
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7439661/", "full text") + "); "
    + C("scandura2021", "Scandura G et al. Mod Pathol 2021;34(4):834-841") + " ("
    + a("https://www.nature.com/articles/s41379-020-00717-2", "full text") + ").</p>"))


def igcccg_entries():
    sem = E("IGCCCG Update Consortium, seminoma (Beyer 2021)", "prognosis of metastatic seminoma treated in 1990-2013", [
        C("beyer2021", "Beyer J, Collette L, Sauve N, et al. Survival and New Prognosticators in Metastatic Seminoma: Results From the "
          "IGCCCG-Update Consortium. J Clin Oncol 2021;39(14):1553-1562.") + " 2,451 men given first-line cisplatin-etoposide-based "
        "chemotherapy, validation set 764; median follow-up for PFS 6.1 years.",
        "5-year PFS: good prognosis 89% (95% CI 87-90), intermediate 79% (70-85); 5-year OS 95% (94-96) and 88% (80-93). The 1997 "
        "classification had given 5-year PFS 82% and 67% and OS 86% and 72%.",
        "New factor: LDH over 2.5 x ULN within the good-prognosis group (22% of the training set): 3-year PFS 80% (75-84) vs 92% "
        "(90-94); 3-year OS 92% (88-95) vs 97% (96-98).",
        "Conclusion: \"The original IGCCCG classification retains its relevance, but can be further refined\" by this LDH cut-off.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8099394")], tags=["Pooled analysis, not randomised"])
    ns = E("IGCCCG Update Consortium, non-seminoma (Gillessen 2021)", "prognosis of metastatic non-seminoma treated in 1990-2013", [
        C("gillessen2021", "Gillessen S, Sauve N, Collette L, et al. Predicting Outcomes in Men With Metastatic Nonseminomatous Germ Cell "
          "Tumors (NSGCT): Results From the IGCCCG Update Consortium. J Clin Oncol 2021;39(14):1563-1574.") + " 9,728 men; median "
        "follow-up for PFS 6.4 years.",
        "5-year PFS, 1997 vs updated: good 89% vs 90%, intermediate 75% vs 78%, poor 41% vs 54%. 5-year OS: good 92% vs 96%, "
        "intermediate 80% vs 89%, poor 48% vs 67%.",
        "New adverse factors in the update model: each decade of age adds 25% to the risk of progression; lung metastases add 62%; "
        "a single LDH cut-off of 2.5 x ULN. Non-pulmonary visceral metastases (HR 6.61) and mediastinal primary (HR 2.68) remain the "
        "strongest factors. The hazard ratios for age and lung metastases are in an image table that was not read.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8099402")], tags=["Pooled analysis, not randomised"])
    return sem, ns


IG_SEM, IG_NS = igcccg_entries()
STAGING_IG = S("after:Older_staging_systems", "Metastatic disease: the 2021 IGCCCG update", [IG_SEM, IG_NS],
               intro="The 1997 IGCCCG risk groups are unchanged; the update re-estimated survival and added factors. The same two "
               "papers are summarised on the " + wiki("Germ_cell", "Germ cell") + " page.")

# ====================================================================================================== Overview
OV_PROG = S("after:Prognostic_factors", "The 2021 IGCCCG update", [IG_SEM, IG_NS])

MOUSA = E("Mousa 2025", "second non-germ-cell cancers after treatment of testicular germ cell tumours, by treatment: meta-analysis", [
    C("mousa2025", "Mousa A, Amiri A, Kaushal S, et al. Secondary malignancies after treatment of testicular germ cell tumors: a "
      "systematic review and meta-analysis. J Natl Cancer Inst 2025 (online ahead of print; volume and pages not read).")
    + " 21 observational studies, 88,863 patients, 5,180 second cancers; median follow-up 12.5 years.",
    "Pooled standardised incidence ratio against the general population: surgery alone 0.99 (95% CI 0.84-1.17); radiotherapy 1.66 "
    "(1.43-1.93); chemotherapy 1.65 (1.39-1.96); chemotherapy plus radiotherapy 2.73 (2.23-3.33). GRADE certainty low to moderate.",
    "Conclusion: \"Chemotherapy, radiation, and their combination are associated with an increased risk of non-germ cell SMNs\".",
], read=[("abstract (MSKCC)", "https://synapse.mskcc.org/synapse/works/228769")], tags=[ABS, NORCT])

HORWICH14 = E("Horwich 2014 (UK and Norway, 12 centres)", "second cancers and mortality after RT for stage I seminoma, by field and dose", [
    C("horwich2014", "Horwich A, Fossa SD, Huddart R, et al. Second cancer risk and mortality in men treated with radiotherapy for stage I "
      "seminoma. Br J Cancer 2014;110(1):256-263.") + " 2,543 men treated 1960-1992 (about 91% para-aortic plus pelvic fields; 30, "
    "35-36 or 40 Gy); median follow-up 21.8 years.",
    "Second cancers SIR 1.61 (95% CI 1.47-1.76); in-field sites 1.62 (1.43-1.83), no significant excess out of field. Pancreas 3.14, "
    "bladder 2.46, stomach 1.93. SIR 2.90 if treated under age 30.",
    "By field: para-aortic only 0.91 (0.49-1.69; 10 cases); para-aortic plus pelvic 1.46 (1.29-1.66); whole abdomen 1.74 (1.49-2.02). "
    "By dose: 31 Gy or less 1.31 (1.12-1.54); 32-38 Gy 1.62; over 38 Gy 1.83 (1.53-2.20); trend p = 0.006.",
    "Non-testicular cancer deaths SMR 1.46 (1.30-1.65); circulatory deaths SMR 0.80 (0.70-0.92).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3887279")], tags=[RETRO])

HELLESNES20 = E("Hellesnes 2020 (Cancer Registry of Norway)", "second cancers by treatment, field and dose", [
    C("hellesnes2020", "Hellesnes R, Kvammen O, Myklebust TA, et al. Continuing increased risk of second cancer in long-term testicular "
      "cancer survivors after treatment in the cisplatin era. Int J Cancer 2020;147(1):21-32.") + " 5,625 survivors diagnosed "
    "1980-2009; median follow-up 16.6 years.",
    "After RT alone: SIR 1.64 (1.46-1.85); stomach 2.56, pancreas 3.90, bladder 2.42, kidney 2.23.",
    "Against surgery alone (over 10 years): L-field (dog-leg) HR 1.66 (1.23-2.25), para-aortic field 1.65 (0.95-2.87). No dose trend: "
    "20-29 Gy 1.88, 30-39 Gy 1.71, 40 Gy or more 1.42 (0.93-2.18).",
], read=[("author version (CORE)", "https://core.ac.uk/download/392177691.pdf")], tags=[REG])

HELLESNES21 = E("Hellesnes 2021 (Norway)", "causes of death in men treated in the cisplatin era", [
    C("hellesnes2021", "Hellesnes R, et al. Testicular Cancer in the Cisplatin Era: Causes of Death and Mortality Rates in a "
      "Population-Based Cohort. J Clin Oncol 2021 (volume and pages not read).") + " 5,707 men; median follow-up 18.7 years.",
    "Non-testicular-cancer mortality SMR 1.23 (1.14-1.33). After RT: SMR 1.28 (1.15-1.43), 19.55 excess deaths per 10,000 person-years; "
    "after platinum chemotherapy SMR 1.23 (1.07-1.43). Surgery alone: no increase.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2021/08-august/non-testicular-cancer-mortality-rates-in-men-with-testicular-cancer-in-the-cisplatin-era/"),
         ("thesis manuscript (CORE)", "https://core.ac.uk/download/489822813.pdf")], tags=[REG, SECOND])

GROOT = E("Groot 2018 (Netherlands, multicentre)", "solid second cancers in the platinum era", [
    C("groot2018", "Groot HJ, Lubberts S, de Wit R, et al. Risk of Solid Cancer After Treatment of Testicular Germ Cell Cancer in the "
      "Platinum Era. J Clin Oncol 2018;36(24):2504-2513.") + " 5,848 survivors treated 1976-2007; median follow-up 14.1 years.",
    "SIR 1.8 (95% CI 1.6-2.0); 25-year cumulative incidence 10.3%. Infradiaphragmatic RT: risk of a second cancer in the field rose 8% "
    "per Gy (6-9%). Platinum chemotherapy HR 2.40 (1.58-3.62).",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/bvsespana/resource/es/mdl-29989856")], tags=[ABS, REG])

TRAVIS = E("Travis 2005 (14 registries, Europe and North America)", "second solid cancers in 40,576 survivors", [
    C("travis2005", "Travis LB, et al. Second cancers among 40,576 testicular cancer patients: focus on long-term survivors. J Natl "
      "Cancer Inst 2005 (volume and pages not read)."),
    "RR after RT alone 2.0 (95% CI 1.9-2.2), chemotherapy alone 1.8 (1.3-2.5), both 2.9 (1.9-4.2). Still raised 35 years later (1.7). "
    "Cumulative solid cancer risk to age 75 after diagnosis at 35: 36% (seminoma) vs 23% in the general population.",
], read=[("abstract (QxMD)", "https://www.qxmd.com/r/16174857")], tags=[ABS, REG])

HAUPT = E("Hauptmann 2015 and 2016, Gilbert 2017 (international nested case-control studies)", "organ dose and second stomach and pancreatic cancer", [
    C("hauptmann2015", "Hauptmann M, Fossa SD, Stovall M, et al. Increased stomach cancer risk following radiotherapy for testicular "
      "cancer. Br J Cancer 2015;112(1):44-51.") + " 92 cases, 180 controls: stomach cancer OR 5.9 (95% CI 1.7-20.7) after any RT; "
    "rising with stomach dose to 20.5 at 50 Gy or more (trend p < 0.001); excess OR per Gy 0.27.",
    C("hauptmann2016", "Hauptmann M, Johannesen TB, Gilbert ES, et al. Increased pancreatic cancer risk following radiotherapy for "
      "testicular cancer. Br J Cancer 2016;115(7):901-908.") + " 80 cases, 145 controls: OR 4.6 (1.9-11.0) for 25 Gy or more vs "
    "under 25 Gy to the pancreas; excess OR per Gy 0.12. Typical pancreas dose with a para-aortic field about 30-31 Gy (historical "
    "dose regimens).",
    C("gilbert2017", "Gilbert ES, Curtis RE, Hauptmann M, et al. Stomach Cancer Following Hodgkin Lymphoma, Testicular Cancer and "
      "Cervical Cancer: A Pooled Analysis. Radiat Res 2017;187(2):186-195.") + " Pooled excess OR per Gy 0.091 (0.036-0.20).",
], read=[("2015 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4453604"), ("2016 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5046216"),
         ("2017 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5410713")], tags=["Case-control studies"])

KIER = E("Kier 2016 (Denmark, nationwide)", "second cancers and death by treatment against population controls", [
    C("kier2016", "Kier MG, Hansen MK, Lauritsen J, et al. Second Malignant Neoplasms and Cause of Death in Patients With Germ Cell "
      "Cancer: A Danish Nationwide Cohort Study. JAMA Oncol 2016;2(12):1624-1627.") + " 5,190 men, 1984-2007; median follow-up 14.4 years.",
    "20-year cumulative incidence of a second cancer: surveillance 7.8%, BEP 7.6%, retroperitoneal RT 13.5%, controls 7.0%. HR vs "
    "controls after RT 1.8 (1.5-2.3); death from a second cancer after RT HR 2.1 (1.5-2.9). Surveillance: no increase.",
], read=[("abstract (University of Copenhagen)", "https://test01.ku.dk/:obvius/pureproxy/3974268/en/publications/second-malignant-neoplasms-and-cause-of-death-in-patients-with-ge")], tags=[ABS, REG])

CVD = E("Cardiovascular disease: van den Belt-Dusebout 2006 and 2007, Huddart 2003, Haugnes 2010", "the largest cohorts", [
    C("vdbelt2006", "van den Belt-Dusebout AW, Nuver J, de Wit R, et al. J Clin Oncol 2006;24(3):467-475") + " 2,512 Dutch 5-year "
    "survivors: mediastinal RT raised myocardial infarction risk (HR 3.7, 95% CI 2.2-6.2); infradiaphragmatic RT did not.",
    C("vdbelt2007", "van den Belt-Dusebout AW, de Wit R, Gietema JA, et al. J Clin Oncol 2007;25(28):4370-4378") + " 2,707 survivors: "
    "subdiaphragmatic RT HR 2.6 (1.7-4.0) for second cancers vs surgery alone, but not raised for cardiovascular disease.",
    C("huddart2003", "Huddart RA, Norman A, Shahidi M, et al. J Clin Oncol 2003;21(8):1513-1523") + " 992 UK men: cardiovascular "
    "events against surveillance, RT RR 2.40 (1.04-5.45), chemotherapy 2.59 (1.15-5.84); the share of mediastinal fields was not read.",
    C("haugnes2010", "Haugnes HS, Wethal T, Aass N, et al. J Clin Oncol 2010") + " 990 Norwegian men, median 19 years: "
    "atherosclerotic disease against surgery alone, infradiaphragmatic RT HR 2.3 (1.04-5.3), chemotherapy 2.6 (1.1-5.9).",
], read=[("2006 abstract", "https://vufind.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c465t-c22c8bbbf9c7fa194786305d314a8f6df97e8c9f838a9cbcecb6cfcc569c27b13"),
         ("2007 abstract", "https://data.zhenzhi.com/details/1/872442288"),
         ("2003 abstract", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_73194068"),
         ("2010 abstract (QxMD)", "https://read.qxmd.com/read/20855830/cardiovascular-risk-factors-and-morbidity-in-long-term-survivors-of-testicular-cancer-a-20-year-follow-up-study")],
   tags=[ABS, REG])

HEEMS = E("Heemsbergen 2025", "second cancers after seminoma RT with current and older protocols, including protons: systematic review", [
    C("heemsbergen2025", "Heemsbergen WD, Spampinato S, Dirkx M, et al. Radiother Oncol 2025;209:110955.") + " 11 cohort studies, 2 "
    "dose-response studies, 5 photon-proton planning studies; no pooled estimate.",
    "Excess pancreas, kidney and stomach cancer throughout, and bladder and colorectal cancer after dog-leg fields. Protons lowered "
    "organ doses in all 5 planning studies; IMRT gave similar or higher organ doses than conventional RT.",
], read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/second-primary-cancer-risks-in-seminoma-patients-treated-with-cur/")], tags=[ABS, NOPOOL])

OV_TOX = S("after:Toxicity", "Late effects of radiotherapy: second cancers and cardiovascular disease",
           [MOUSA, HORWICH14, HELLESNES20, HELLESNES21, GROOT, TRAVIS, HAUPT, KIER, CVD, HEEMS],
           intro="No randomised trial has reported late toxicity (the TE10, TE18 and TE19 registries list no late-effects paper). The "
           "evidence is one meta-analysis of observational studies and the largest cohorts. Most men in these cohorts were treated with "
           "older, larger fields and doses of 30-40 Gy.")

# ====================================================================================================== Seminoma
SEM_PROG = S("after:Prognostic_Factors", "Relapse risk on surveillance: newer models and reviews", [
    E("Boormans 2024 (EAU Testicular Cancer Guidelines Panel)", "individual patient data from 9 institutions", [
        C("boormans2024", "Boormans JL, Sylvester R, Anson-Cartwright L, et al. Prognostic Factor Risk Groups for Clinical Stage I "
          "Seminoma: An Individual Patient Data Analysis. Eur Urol Oncol 2024;7(3):537-543.") + " 1,016 men on surveillance, 1994-2019; "
        "median follow-up 7.7 years; validation cohort 285.",
        "149 relapses (14.7%). Model from tumour size (2 cm or less, over 2-5 cm, over 5 cm), rete testis invasion and lymphovascular "
        "invasion: low risk (56% of men), intermediate (41%) and high (2.3%), 5-year relapse 8%, 20% and 44%. Harrell's C 0.65 vs 0.61 "
        "for size over 4 cm plus rete testis invasion.",
    ], read=[("abstract (Erasmus University)", "https://pure.eur.nl/en/publications/prognostic-factor-risk-groups-for-clinical-stage-i-seminoma-an-in/")], tags=[ABS]),
    E("Boormans 2018 (EAU panel) and Zengerling 2018", "systematic reviews of tumour size and rete testis invasion", [
        C("boormans2018", "Boormans JL, Mayor de Castro J, Marconi L, et al. Eur Urol 2018;73(3):394-405.") + " 20 studies, no pooled "
        "estimate. Size over 4 cm: HR for relapse 1.59-2.8; rete testis invasion: HR 1.4-1.7.",
        C("zengerling2018", "Zengerling F, Kunath F, Jensen K, et al. Urol Oncol 2018;36(10):448-458.") + " 19 studies: size significant "
        "in 10 of 14 studies; rete testis invasion in only 4 of 13; no cut-off could be recommended.",
    ], read=[("2018 Boormans abstract", "https://repub.eur.nl/pub/103177"), ("Zengerling abstract", "https://epub.ub.uni-muenchen.de/64160/")], tags=[ABS, NOPOOL]),
    E("Chung 2015 (Copenhagen, Toronto, Vancouver)", "validation of the Warde model", [
        C("chung2015", "Chung P, Daugaard G, Tyldesley S, et al. Evaluation of a prognostic model for risk of relapse in stage I seminoma "
          "surveillance. Cancer Med 2015;4(1):155-160.") + " 685 men; median follow-up 3.85 years; 5-year relapse-free 85%.",
        "Tumour 3 cm or more HR 1.87 (1.15-3.06); rete testis invasion HR 1.36 (0.81-2.28, NS). \"The use of risk-adapted therapy based "
        "on this model is not recommended.\"",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4312129")], tags=[RETRO]),
    E("Aparicio 2014 (Spanish Germ Cell Cancer Group)", "nomogram from three prospective risk-adapted studies", [
        C("aparicio2014", "Aparicio J, Maroto P, Garcia del Muro X, et al. Ann Oncol 2014;25(11):2173-2178.") + " 744 men: surveillance "
        "396, carboplatin AUC 7 x 2 348; median follow-up 80 months.",
        "Relapse 14.8% on surveillance vs 3.2% after carboplatin; 10-year DFS 85.2% vs 96.8%; no seminoma deaths. On surveillance, rete "
        "testis invasion: 10-year DFS 64.5% vs 88.6%. 0.8% of all relapses came after 5 years.",
    ], read=[("full text (University of Malaga)", "https://riuma.uma.es/bitstreams/c4663a32-ab87-4719-9772-6e84ab7c4c74/download")], tags=[PROSP]),
], intro="The Danish registry series of 924 men (Wagner 2024, below) is the basis of the EAU 2026 text on risk factors.")

GCNIS_GL = G("after:Stage_0_(TIN)_Treatment", "Guideline recommendations: GCNIS", [
    ("EAU 2026:", "\"In a solitary testis, local radiotherapy (18-20Gy in fractions of 2Gy) should be considered\"; the text adds that it "
     "causes infertility and raises the long-term risk of Leydig cell insufficiency, and that men who wish to father children may defer "
     "it. No strength-rated recommendation.", ""),
    ("ESMO-EURACAN 2022:", "\"Radiotherapy (RT) is the standard treatment for GCNIS with 9-10 fractions of 2 Gy\", 18-20 Gy (ungraded text).", ""),
    ("RCR 4th edition:", "GCNIS in a solitary testis, \"18-20 Gy in 9-10 fractions over 2 weeks\".", "Grade B"),
    ("CUA 2022:", "after organ-preserving surgery with GCNIS in the remaining testis, \"options include completion orchiectomy, adjuvant "
     "radiotherapy, or surveillance\" (no dose).", "100%"),
], "Sources: EAU 2026 (" + a(EAU_URL, "PDF") + "), ESMO-EURACAN 2022 (" + a(ESMO_URL, "manuscript") + "), RCR chapter 17 ("
   + a(RCR_URL, "PDF") + "), CUA 2022 (" + a(CUA_URL, "PMC") + "); full citations in the stage I guideline box below.")

GCNIS = S("after:Stage_0_(TIN)_Treatment", "GCNIS: newer dose data", [
    E("Rajpert-De Meyts 2022 (Copenhagen)", "contralateral biopsy and RT for GCNIS", [
        C("rajpert2022", "Rajpert-De Meyts E, Jorgensen N, Petersen JH, et al. Optimized detection of germ cell neoplasia in situ in "
          "contralateral biopsy reduces the risk of second testis cancer. BJU Int 2022;130(5):646-654.") + " 655 biopsied men "
        "1996-2007; median follow-up 17.3 years.",
        "GCNIS in 47 (7.2%), all irradiated. 0 of 45 men given 16 Gy (2 Gy x 8, the centre's standard) developed a second testicular "
        "tumour; both men given 14 Gy did.",
        "20-year cumulative incidence of a second tumour 0.95% with biopsy vs 2.9% without (historical controls), p = 0.012.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9796833")], tags=[RETRO]),
    E("Dieckmann 2023 (Germany)", "tumour 15 years after 18 Gy: case report and literature review", [
        C("dieckmann2023", "Dieckmann KP, Tribius S, Angerer M, et al. Strahlenther Onkol 2023;199(3):322-326."),
        "Six earlier failures reported after about 300 courses of 18-20 Gy in the literature; the authors estimate the failure rate at "
        "about 1%, with relapses possible after more than 10 years.",
    ], read=[("full text (Springer)", "https://link.springer.com/article/10.1007/s00066-022-02025-x")], tags=["Case report and review"]),
], intro="No new prospective dose study was found after Petersen 2002 and Classen 2003 (below).")

SEM_I_GL = G("after:Treatment_Overview", "Guideline recommendations: clinical stage I seminoma", [
    ("EAU 2026:", "\"Offer surveillance as the preferred management option if resources are available and the patient is compliant.\" "
     "\"Offer one dose of carboplatin at area under curve 7 if adjuvant chemotherapy is considered.\" \"Do not perform adjuvant treatment "
     "in patients at very low risk of recurrence (no risk factors).\" \"Do not routinely perform adjuvant radiotherapy.\" \"Adjuvant "
     "radiotherapy should be reserved only for highly selected patients.\"" + refs(GR("mead2011", "Mead 2011"), GR("boormans2024", "Boormans 2024")), "all Strong"),
    ("EAU 2026 text:", "RT to \"the ipsilateral retroperitoneal and common iliac field with a cumulative dose of 20Gy\" only for men "
     "unsuitable for chemotherapy, because of the long-term risk of second cancers in the field; risk factors are size over 4 cm and "
     "stromal rete testis invasion, with hilar invasion, LVI and raised hCG and LDH from the Danish series.", "LE 1b-2b"),
    ("ESMO-EURACAN 2022:", "\"Do not offer or apply RT as an adjuvant post-orchiectomy management option\" [II, D]; \"Do not offer "
     "adjuvant carboplatin to patients without risk factors\" [III, D]; inform about surveillance or adjuvant carboplatin [II, A].", ""),
    ("RCR 4th edition:", "\"Single-agent carboplatin will be the usual adjuvant treatment for high-risk stage I disease seminoma\" "
     "(Grade B); when adjuvant para-aortic RT is indicated, \"20 Gy in 10 fractions over 2 weeks\".", "Grade A"),
    ("CUA 2022:", "surveillance \"should be the preferred option\" (100%); if adjuvant therapy is chosen, \"carboplatin chemotherapy and "
     "radiation therapy are options\" (94%).", ""),
    ("NCCN:", "the current guideline needs a login and was not read; the latest published summary is "
     + C("nccn2025", "Gilligan T et al. NCCN Guidelines Insights: Testicular Cancer, Version 2.2025. J Natl Compr Canc Netw 2025;23(4):e250018")
     + " (full text not read).", ""),
], eau_src() + " " + esmo_src() + " " + rcr_src() + " " + cua_src() + " Longer summaries of EAU, ESMO and RCR are on the " + GLPAGE + ".")

MEAD = E("MRC/EORTC TE10, TE18 and TE19: mature joint analysis (Mead 2011)", "para-aortic vs dog-leg field; 20 vs 30 Gy; carboplatin vs RT", [
    C("mead2011", "Mead GM, Fossa SD, Oliver RT, et al. Randomized trials in 2466 patients with stage I seminoma: patterns of relapse and "
      "follow-up. J Natl Cancer Inst 2011;103(3):241-249.") + " Three randomised non-inferiority trials, 1989-2001; non-inferiority if "
    "the upper 90% CI excluded a doubling of relapse (HR 2.0).",
    "TE10 (478 men, 30 Gy), median follow-up 10.7-12.0 years: 5-year relapse-free rate para-aortic 96.1% vs dog-leg 96.2%, HR 1.15 "
    "(90% CI 0.54-2.44).",
    "TE18 extended to 1,094 men (550 at 30 Gy, 544 at 20 Gy, mostly para-aortic fields), median follow-up 7 years: 95.1% vs 96.8%, HR 0.63 "
    "(90% CI 0.38-1.04).",
    "TE19 (1,477 men; RT 904, carboplatin AUC 7 x 1 573), median follow-up 6.4-6.5 years: RT 96.0% vs carboplatin 94.7%, HR 1.25 (90% CI "
    "0.83-1.89).",
    "Relapse sites (98 relapses): after dog-leg RT 65% in the mediastinum or neck; after para-aortic RT 37% in the pelvis; after "
    "carboplatin 67% in the retroperitoneum. Only 4 of 2,466 men (0.2%) relapsed after 3 years. 4 deaths from relapse.",
    "The authors suggest that CT may be unnecessary after RT, abdominal CT at years 1 and 2 after carboplatin, and no screening CT after 3 years.",
], read=[("full text (University of Wisconsin copy)", "https://urology.wisc.edu/wp-content/uploads/2020/04/EORTC-RTCs-stage-I-seminoma.pdf")])

TRISST = E("TRISST (MRC, UK; ISRCTN65987321)", "surveillance imaging: CT vs MRI, and 7 vs 3 scans", [
    "Randomised phase III non-inferiority, 2 x 2 factorial, 669 men, 35 UK centres, 2008-2014. 7 scans (6, 12, 18, 24, 36, 48, 60 months) "
    "or 3 (6, 18, 36 months), by CT or MRI. Primary endpoint: 6-year incidence of relapse at stage IIC or higher; margin an absolute 5.7%.",
    C("trisst", "Joffe JK, Cafferty FH, Murphy L, et al. Imaging Modality and Frequency in Surveillance of Stage I Seminoma Testicular "
      "Cancer: Results From a Randomized, Phase III, Noninferiority Trial (TRISST). J Clin Oncol 2022;40(22):2468-2478.") + " Median "
    "follow-up 72 months.",
    "Stage IIC or higher relapse: CT 2.6% vs MRI 0.6% (difference -1.9%, 90% CI -3.5 to -0.3); 7 scans 0.3% vs 3 scans 2.8% (+2.5%, 1.0 "
    "to 4.1). Both non-inferior. Overall relapse 12%; no tumour deaths; 5-year OS 98% or more in all groups.",
    "Conclusion: \"MRI can be recommended to avoid irradiation\".",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7614664")])

KANG = E("Kang 2022 (Korea)", "surveillance vs adjuvant chemotherapy or RT: meta-analysis", [
    C("kang2022", "Kang DH, Cho KS, Jeong JY, et al. Surveillance versus Adjuvant Treatment with Chemotherapy or Radiotherapy for Stage I "
      "Seminoma: A Systematic Review and Meta-Analysis. Medicina (Kaunas) 2022;58(11):1514.") + " 14 observational studies (2 "
    "prospective), 12,358 men; no randomised trial exists.",
    "5-year OS: OR 0.99 (95% CI 0.41-2.39). 5-year RFS: OR 0.15 (0.08-0.26); relapse 3.7% with adjuvant treatment vs 15.8% on surveillance. "
    "No separate estimate for RT vs carboplatin.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9692719/")], tags=[NORCT])

RUF = E("Ruf 2022 (German S3 guideline group)", "surveillance vs adjuvant treatment: systematic review", [
    C("ruf2022", "Ruf CG, Schmidt S, Kliesch S, et al. World J Urol 2022;40(12):2889-2900.") + " 2010-2021; no pooled analysis; no "
    "randomised trial of surveillance against carboplatin or RT in seminoma.",
    "Recurrence on surveillance 6.1-22.3% (comparative studies), carboplatin 0-5.2%, RT 0.8-7.7%; overall survival did not differ.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9712330")], tags=[NOPOOL])

DAN_SURV = E("Danish surveillance cohorts (Mortensen 2014; Lindahl 2025)", "nationwide registry data", [
    C("mortensen2014", "Mortensen MS, Lauritsen J, Gundgaard MG, et al. A Nationwide Cohort Study of Stage I Seminoma Patients Followed "
      "on a Surveillance Program. Eur Urol 2014;66(6):1172-1178.") + " 1,954 men, 1984-2008; median follow-up 15.1 years; 369 relapses, "
    "median 13.7 months; 15-year disease-specific survival 99.3%.",
    C("lindahl2025", "Lindahl NB, Lauritsen J, Wagner T, et al. Acta Oncol 2025;64:42281.") + " 924 men, 2013-2018: 5-year relapse 16%; "
    "about 90% within 2 years; found by imaging alone in 71%, markers alone in 8%, physical examination in none; 92% retroperitoneal only.",
], read=[("2014 abstract", "https://test01.ku.dk/:obvius/pureproxy/3974268/en/publications/a-nationwide-cohort-study-of-stage-i-seminoma-patients-followed-o"),
         ("2025 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11811535")], tags=[REG])

SURV = S("after:Surveillance_Only", "Surveillance: randomised trial, meta-analysis and registry data", [TRISST, KANG, RUF, DAN_SURV])

RISK = S("after:Risk-Adapted_Management", "Risk-adapted management: newer prospective data", [
    E("SWENOTECA (Sweden and Norway)", "one course of carboplatin AUC 7 or surveillance, by risk factors and patient choice", [
        C("tandstad2016", "Tandstad T, Stahl O, Dahl O, et al. Ann Oncol 2016;27(7):1299-1304.") + " 897 men, 2007-2010 (carboplatin 469, "
        "surveillance 422); median follow-up 5.6 years.",
        "Rete testis stromal invasion HR 1.9; tumour over 4 cm HR 2.7. No risk factors: relapse 4.0% on surveillance vs 2.2% after "
        "carboplatin; one or two factors: 15.5% vs 9.3%.",
        "Conclusion: \"The efficacy of adjuvant carboplatin is relatively low\"; no adjuvant therapy without risk factors.",
    ], read=[("abstract (Lund University)", "https://lup.lub.lu.se/record/3e3d6197-3796-4f8a-8790-eb4fe9ad479c")], tags=[ABS, PROSP]),
    E("Fourth Spanish Germ Cell Cancer Group study (Aparicio 2018)", "rete testis invasion as the only risk factor", [
        C("aparicio2018", "Aparicio J, Sanchez-Munoz A, Guma J, et al. Oncology 2018;95(1):8-12.") + " 135 men, 2013-2015; invasion (47%): "
        "carboplatin AUC 7 x 2; otherwise surveillance. Median follow-up 33 months.",
        "3-year DFS 92.0% on surveillance vs 98.2% after carboplatin; all 6 relapses salvaged; 3-year OS 100%.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/infofrontera/resource/es/mdl-29587278")], tags=[ABS, PROSP, EARLY]),
    E("German pattern-of-care study (Dieckmann 2016)", "routine care in 130 institutions", [
        C("dieckmann2016", "Dieckmann KP, Dralle-Filiz I, Matthies C, et al. Testicular seminoma clinical stage 1: treatment outcome on a "
          "routine care level. J Cancer Res Clin Oncol 2016.") + " 725 men, 2008-2013; median follow-up 30 months.",
        "Relapse: surveillance 8.2%, RT 20 Gy 2.4% (1 of 41), carboplatin x 1 5.0%, carboplatin x 2 1.5%; disease-specific survival 100%. "
        "After one cycle, tumours over 4 cm relapsed in 6.8% vs 2.3%.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4899489")], tags=[PROSP, EARLY]),
])

CARBO = S("after:RT_vs._Chemo", "Mature results and carboplatin data", [
    MEAD,
    E("Rohozneanu 2023", "one vs two cycles of adjuvant chemotherapy: systematic review", [
        C("rohozneanu2023", "Rohozneanu EF, Deac C, Cainap CI. Medicina (Kaunas) 2023;59(5):916.") + " No randomised trial of one vs two "
        "cycles of carboplatin exists; no pooled estimate.",
        "Conclusion: \"there is not enough evidence to support the superiority of two cycles of chemotherapy instead of one.\"",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10223662/")], tags=[NOPOOL]),
    E("Chau 2015 (South Central England) and Fischer 2017 (international)", "relapse after one cycle of carboplatin", [
        C("chau2015", "Chau C, Cathomas R, Wheater M, et al. Ann Oncol 2015;26(9):1865-1870.") + " 517 men: 5-year RFS 95.0%; 20 of 21 "
        "relapses retroperitoneal; new contralateral tumours 3.9%; tumour size the only factor linked to relapse.",
        C("fischer2017", "Fischer S, Tandstad T, Wheater M, et al. J Clin Oncol 2017;35(2):194-200.") + " 185 men relapsing after carboplatin: "
        "median 19 months after orchidectomy, 15% after more than 3 years; 5-year OS 98% after salvage chemotherapy.",
    ], read=[("Chau abstract (BVS)", "https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-26037797"),
             ("Fischer abstract (BVS)", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-27893332")], tags=[ABS, RETRO]),
    E("Powles 2008 (UK)", "long-term risks of adjuvant carboplatin", [
        C("powles2008", "Powles T, Robinson D, Shamash J, et al. Ann Oncol 2008;19(3):443-447.") + " 199 men, median follow-up 9.0 years: "
        "all-cause SMR 0.89 (95% CI 0.36-1.83); second non-testicular cancers SIR 0.96 (0.26-2.45).",
    ], read=[("abstract (LSHTM)", "https://researchonline.lshtm.ac.uk/id/eprint/8290")], tags=[ABS, "Small cohort"]),
], intro="Mead 2011 updates TE10 (RT field size, above), TE18 (RT dose, above) and TE19 (below). No later TE19 report and no "
         "randomised trial of a new adjuvant RT dose or field was found.")

# ---------------------------------------------------------------------------------------------------- stage II
SEM_II_GL = G("after:Stage_II", "Guideline recommendations: clinical stage IIA/IIB seminoma", [
    ("EAU 2026:", "\"Offer cisplatin chemotherapy according to IGCCCG prognosis groups, or alternatively radiotherapy to seminoma patients "
     "with stage II A/B\" and inform them of the long-term side effects of both (Weak). \"Recommended radiation doses for stage IIA and IIB "
     "are 30Gy and 36Gy, respectively.\" New in 2026: \"All de-escalation strategies, including retroperitoneal lymph node dissection "
     "should only be considered in high volume\" specialised centres (Weak). The text describes SAKK 01/10 (carboplatin then involved-node "
     "RT 30 Gy/15 or 36 Gy/18) and primary RPLND for nodes 3 cm or less." + refs(GR("giannatempo2015", "Giannatempo 2015"),
     GR("sakk0110", "SAKK 01/10"), GR("semitep", "SEMITEP")), "Weak"),
    ("EAU 2026, IIC and higher:", "\"Treat seminoma stage IIC and higher, with primary chemotherapy according to IGCCCG classification\" "
     "(BEP x 3 good, BEP x 4 intermediate prognosis).", "Strong"),
    ("ESMO-EURACAN 2022:", "\"Treat patients with seminoma stage IIA with either RT (30 Gy in 2 Gy fractions) or cisplatin-based ChT (three "
     "cycles of BEP or four cycles of EP)\", RT to para-aortic and ipsilateral iliac nodes [II, A]. Stage IIB: chemotherapy is standard; "
     "if unsuitable for chemotherapy, \"para-aortic and ipsilateral iliac field RT up to 36 Gy in 2 Gy fractions\" [II, A].", ""),
    ("RCR 4th edition:", "dog-leg (para-aortic and ipsilateral iliac) RT, or para-aortic RT alone after carboplatin, 30 Gy in 15 fractions "
     "over 3 weeks (Grade B). Involved-node RT only after carboplatin: IIA 30 Gy in 15 fractions, IIB 36 Gy in 18 fractions over 3.5 weeks "
     "(Grade B; level 1b as printed, although SAKK 01/10 is single-arm). A 5-6 Gy boost to enlarged nodes may be considered (level 2b).", ""),
    ("CUA 2022:", "IIA: \"radiation therapy or chemotherapy are standard treatment options\" (100%); IIB: chemotherapy \"is the preferred "
     "option in most cases\" (94%); RPLND \"is investigational\" (94%). Text: 30-35 Gy to para-aortic and ipsilateral pelvic nodes.", ""),
], "Sources as in the stage I box: EAU 2026 (" + a(EAU_URL, "PDF") + "), ESMO-EURACAN 2022 (" + a(ESMO_URL, "manuscript") + "), RCR "
   "chapter 17 (" + a(RCR_URL, "PDF") + "), CUA 2022 (" + a(CUA_URL, "PMC") + "). More on the " + GLPAGE + ".")

SAKK = E("SAKK 01/10 (Swiss SAKK and German Testicular Cancer Study Group; NCT01593241)", "one cycle of carboplatin then involved-node RT", [
    "Single-arm phase II, 20 centres, 2012-2018; 116 men (IIA 46, IIB 70), at diagnosis or at relapse on surveillance. Carboplatin AUC 7 x 1, "
    "then involved-node RT 30 Gy in 15 fractions (IIA) or 36 Gy in 18 fractions (IIB).",
    C("sakk0110", "Papachristofilou A, Bedke J, Hayoz S, et al. Single-dose carboplatin followed by involved-node radiotherapy for stage IIA "
      "and stage IIB seminoma (SAKK 01/10): a single-arm, multicentre, phase 2 trial. Lancet Oncol 2022;23(11):1441-1450.") + " Median "
    "follow-up 4.5 years.",
    "3-year PFS 93.7% (90% CI 88.5-96.6): the 95% target was not met. IIA 95.2%, IIB 92.6%. 7 progressions, all outside the RT volume, "
    "salvaged with chemotherapy; 3-year OS 99.3%. Grade 3-4: neutropenia 4%, thrombocytopenia 3%.",
    "10-year update (ESMO 2025): PFS 92.8% (95% CI 86.1-96.3), IIA 95.2%, IIB 91.3%; OS 99.1%; no late relapses; 8 second primary "
    "tumours, all outside the RT fields.",
    "Successor SAKK 01/18 (NCT03937843): IIA carboplatin then 24 Gy in 12 fractions; IIB one cycle of EP then 30 Gy in 15 fractions. No "
    "results by December 2026.",
], read=[("abstract (EM-Consulte)", "https://www.em-consulte.com/article/1552596"),
         ("ASCO Post", "https://ascopost.com/news/october-2022/single-dose-carboplatin-plus-involved-node-radiotherapy-in-stage-iiaiib-seminoma/"),
         ("ESMO 2025 report", "https://www.targetedonc.com/view/long-term-follow-up-confirms-benefits-of-low-dose-seminoma-treatment"),
         ("SAKK 01/18 record", "https://ctv.veeva.com/study/reduced-intensity-radio-chemotherapy-for-stage-iia-b-seminoma")],
   tags=[SA2, ABS])

HORW13 = E("Royal Marsden pilot (Horwich 2013)", "one cycle of carboplatin before RT", [
    C("horwich2013", "Horwich A, Dearnaley DP, Sohaib A, et al. Neoadjuvant carboplatin before radiotherapy in stage IIA and IIB seminoma. "
      "Ann Oncol 2013;24(8):2104-2107.") + " 51 men, 1996-2011; field reduced over time to para-aortic only, dose from 35 to 30 Gy.",
    "Median follow-up 55 months: no relapses (95% CI for 5-year RFS 93-100%); grade 3 toxicity in 5.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/23592702/")], tags=[ABS, "Single-arm pilot"])

SEM_II_RT = S("after:Radiation", "Combined carboplatin and smaller-field RT", [SAKK, HORW13])

SEM_II_CMP = S("after:Comparisons", "RT vs chemotherapy: meta-analysis and registry comparisons", [
    E("Giannatempo 2015 (Milan)", "RT vs chemotherapy for clinical stage IIA/IIB: meta-analysis", [
        C("giannatempo2015", "Giannatempo P, Greco T, Mariani L, et al. Radiotherapy or chemotherapy for clinical stage IIA and IIB "
          "seminoma: a systematic review and meta-analysis of patient outcomes. Ann Oncol 2015;26(4):657-668.") + " 13 studies (4 "
        "prospective, 9 retrospective): RT 607, chemotherapy 283 men. \"No randomized trials compared RT and CT.\"",
        "Pooled relapse: RT 0.11 (95% CI 0.08-0.14) vs chemotherapy 0.08 (0.01-0.15). IIB: 0.12 (0.06-0.17) vs 0.05 (0-0.11). Second "
        "non-testicular cancers more often after RT (0.04 vs 0.02).",
        "Conclusion: RT and chemotherapy appear comparable; chemotherapy showed a trend to fewer relapses in IIB.",
    ], read=[("abstract (UroToday)", "https://urotoday.com/recent-abstracts/urologic-oncology/testicular-cancer/75456-radiotherapy-or-chemotherapy-for-clinical-stage-iia-and-iib-seminoma-a-systematic-review-and-meta-analysis-of-patient-outcomes-abstract.html")],
       tags=[ABS, NORCT]),
    E("Heinzelbecker 2022 (German S3 guideline group)", "therapy of IIA/IIB: systematic review", [
        C("heinzelbecker2022", "Heinzelbecker J, Schmidt S, Lackner J, et al. Therapy of clinical stage IIA and IIB seminoma: a "
          "systematic review. World J Urol 2022.") + " 7 comparative studies, 5,049 men; no pooled analysis.",
        "Relapse after RT: IIA 0-4.8% (30 Gy prospective series), IIB 9.5-21.1% (36 Gy); after chemotherapy IIA 0%, IIB 0-14.2%.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9712301/")], tags=[NOPOOL]),
    E("NCDB (Glaser 2016; Paly 2016) and SWENOTECA (Tandstad 2011)", "registry and population comparisons", [
        C("glaser2016", "Glaser SM, Vargo JA, Balasubramani GK, et al. Clin Oncol (R Coll Radiol) 2016;28(8):513-521.") + " 2,437 men: "
        "5-year OS IIA RT 99.0% vs multi-agent chemotherapy 93.0%, propensity-adjusted HR 0.28 (95% CI 0.09-0.86); IIB no difference "
        "after adjustment.",
        C("paly2016", "Paly JJ, Lin CC, Gray PJ, et al. Pract Radiat Oncol 2016;6(6):e249-e258.") + " 1,885 men: 5-year OS IIA 99.4% vs "
        "91.2%; IIB 96.1% vs 92.8% (p = 0.08).",
        C("tandstad2011", "Tandstad T, Smaaland R, Solberg A, et al. J Clin Oncol 2011;29(4):719-725.") + " Prospective Norwegian-Swedish "
        "cohort: relapse in stage IIA 3 of 29 after RT vs 0 of 73 after chemotherapy in IIA/B, p = 0.011; 5-year cause-specific survival "
        "99.6% overall.",
    ], read=[("Glaser abstract (BVS)", "https://busqueda.bvsalud.org/portal/resource/es/mdl-27146264"),
             ("Paly abstract", "https://nufind.nu.edu.sa/EdsRecord/cmedm,27345128"),
             ("Tandstad abstract (Lund)", "https://lup.lub.lu.se/record/1777777")], tags=[ABS, REG]),
], intro="No randomised trial has compared RT with chemotherapy in stage IIA/IIB seminoma, and none was found registered.")

SEM_II_RPLND = S("after:Comparisons", "Primary retroperitoneal lymph node dissection (RPLND)", [
    E("PRIMETEST (Dusseldorf; NCT02797626)", "RPLND alone", [
        C("primetest", "Hiester A, Che Y, Lusch A, et al. Eur Urol 2023;84(1):25-31.") + " 33 men, nodes under 5 cm; median follow-up 32 "
        "months.",
        "10 recurrences (30%, 95% CI 16-49%): the endpoint (under 30%) was not met.",
    ], read=[("abstract (QxMD)", "https://www.qxmd.com/r/36372627")], tags=[SA2, ABS]),
    E("SEMS (US and Canada; NCT02537548)", "RPLND for nodes 1-3 cm", [
        C("sems", "Daneshmand S, Cary C, Masterson T, et al. J Clin Oncol 2023;41(16):3009-3018.") + " 55 men; median follow-up 33 months.",
        "12 recurrences (22%); 2-year RFS 81%; 2-year OS 100%; anejaculation 3.",
    ], read=[("ASCO Post", "https://ascopost.com/news/march-2023/retroperitoneal-lymph-node-dissection-for-early-metastatic-testicular-seminoma/")], tags=[SA2, ABS]),
    E("COTRIMS (Cologne)", "nerve-sparing unilateral template RPLND", [
        C("cotrims", "Heidenreich A, Paffenholz P, Hartmann F, et al. Eur Urol Oncol 2024;7(1):122-127.") + " Final results ESMO 2025: "
        "34 men (IIA 22, IIB 12), median follow-up 54.2 months, 4 relapses (11.7%), all salvaged; antegrade ejaculation kept in 88%.",
    ], read=[("ESMO 2025 report (UroToday)", "https://www.urotoday.com/conference-highlights/esmo-2025/esmo-2025-testicular-and-penile-cancer/164166-esmo-2025-final-results-of-the-cotrims-cologne-trial-of-retroperitoneal-lymphadectomy-in-metastastic-seminoma-trial.html")],
       tags=["Prospective single-arm", CONG]),
    E("Melao 2024", "primary RPLND for IIA/IIB: meta-analysis", [
        C("melao2024", "Melao BVLA, de Amorim LGCR, Sanches MR, et al. Int Braz J Urol 2024;50(4):415-432.") + " 7 studies, 331 men.",
        "Pooled recurrence 17.7% (95% CI 12.3-24.8); 2-year RFS 81% (77-86); Clavien-Dindo over 2 8.8%; retrograde ejaculation 7.0%.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11262717/")], tags=["Single-arm series pooled"]),
])

SEM_III = S("after:Stage_III", "Advanced seminoma: randomised evidence and de-escalation", [
    E("MRC Testicular Tumour Working Party", "carboplatin alone vs etoposide-cisplatin (EP)", [
        "Randomised equivalence trial, 1990-1994; 130 of 250 planned men (closed early). Carboplatin 400 mg/m2 x 4 vs EP x 4.",
        C("horwich2000", "Horwich A, Oliver RT, Wilkinson PM, et al. Br J Cancer 2000;83(12):1623-1629.") + " Median follow-up 4.5 years.",
        "3-year PFS 71% vs 81%, HR 0.64 (95% CI 0.32-1.28), p = 0.21; 3-year OS 84% vs 89%. Grade 3 neutropenia 3% vs 32%.",
        "Conclusion: \"Standard initial chemotherapy for advanced seminoma should be based on cisplatin combinations.\"",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2363456/")], tags=["Closed early"]),
    E("Bokemeyer 2004", "carboplatin vs cisplatin combinations: pooled analysis of two randomised trials (MRC; German carboplatin vs VIP)", [
        C("bokemeyer2004", "Bokemeyer C, Kollmannsberger C, Stenning S, et al. Br J Cancer 2004;91(4):683-687.") + " 361 men.",
        "2-year PFS 72% vs 92% (p < 0.001); 2-year OS 90% vs 94% (p = 0.09). Carboplatin \"cannot be recommended as an equivalent "
        "therapeutic alternative\".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2364800")]),
    E("GETUG SEMITEP (NCT01887340)", "PET-guided de-escalation after two cycles of EP", [
        C("semitep", "Loriot Y, Texier M, Culine S, et al. Eur Urol 2022;82(2):172-179.") + " 102 good-prognosis men; PET-negative after "
        "EP x 2 (68%): carboplatin x 1; PET-positive: EP x 2 more.",
        "3-year PFS 90.8% (carboplatin group) vs 90.0% (EP group).",
    ], read=[("abstract (PubMed)", "https://www.pubmed.gov/35599187/")], tags=[SA2, ABS]),
], intro="No randomised trial of BEP x 3 against EP x 4 restricted to seminoma was found. The IGCCCG 2021 seminoma update is on the "
         + wiki("Testis/Staging", "Staging") + " page.")

RESID = S("after:Stage_III", "Residual masses after chemotherapy: PET and radiotherapy", [
    E("SEMPET (De Santis 2004) and validation (Bachner 2012)", "FDG-PET for residual seminoma", [
        C("sempet", "De Santis M, Becherer A, Bokemeyer C, et al. J Clin Oncol 2004;22(6):1034-1039.") + " 51 men: PET specificity 100%, "
        "sensitivity 80%, NPV 96%; CT size: specificity 74%, NPV 92%.",
        C("bachner2012", "Bachner M, Loriot Y, Gross-Goupil M, et al. Ann Oncol 2012;23(1):59-64.") + " 127 scans: more than 6 weeks after "
        "chemotherapy NPV 95%, PPV 69%; under 6 weeks NPV 91%, PPV 25%.",
    ], read=[("SEMPET abstract (QxMD)", "https://www.qxmd.com/r/15020605"), ("Bachner abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/PT/mdl-21460378")],
       tags=["Prospective diagnostic study", ABS]),
    E("Cathomas 2018 (Global Germ Cell Cancer Group registry)", "PET-positive residual masses", [
        C("cathomas2018", "Cathomas R, Klingbiel D, Bernard B, et al. J Clin Oncol 2018;36(34):3381-3387.") + " 90 men with PET-positive "
        "residuals; median follow-up 29 months.",
        "PPV 23% overall; no SUV cut-off improved it. RT given to 4%. \"This cautions against clinical decisions based on PET positivity alone.\"",
    ], read=[("full text (University of Barcelona)", "https://diposit.ub.edu/dspace/bitstream/2445/135643/1/688180.pdf")], tags=[REG]),
    E("Treglia 2014", "FDG-PET after chemotherapy: diagnostic meta-analysis", [
        C("treglia2014", "Treglia G, Sadeghi R, Annunziata S, et al. Biomed Res Int 2014;2014:852681.") + " 9 studies, 375 scans.",
        "Pooled sensitivity 78%, specificity 86%, PPV 58%, NPV 94%. Lesions over 3 cm: sensitivity 89%; under 3 cm: 47%.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4052095/")], tags=["Diagnostic meta-analysis"]),
    E("MRC Testicular Tumour Working Party (Duchesne 1997)", "RT after chemotherapy", [
        C("duchesne1997", "Duchesne GM, Stenning SP, Aass N, et al. Eur J Cancer 1997;33(6):829-835.") + " 302 men, 1978-1990; 174 with "
        "residual disease, about half irradiated by institutional policy.",
        "No PFS difference with RT after platinum chemotherapy; estimated absolute benefit for abdominal residuals 2.3%. \"The potential "
        "benefit of postchemotherapy radiotherapy is minimal\".",
    ], read=[("abstract (QxMD)", "https://www.qxmd.com/r/9291801")], tags=[ABS, RETRO]),
    E("PROsem (Tata Memorial Centre; NCT05142982)", "RT 30-36 Gy vs observation for a residual mass", [
        "Randomised, 74 planned, stratified by residual mass under or over 3 cm. Enrolling; no results.",
    ], read=[("trial record", "https://ctv.veeva.com/study/radiotherapy-vs-observation-for-post-chemotherapy-residual-mass-in-advanced-seminoma")],
       tags=["No results yet"]),
], intro="No randomised trial of RT to a residual mass has reported.")

RESID_GL = G("after:Stage_III", "Guideline recommendations: residual seminoma", [
    ("EAU 2026:", "FDG-PET-CT for residual masses over 3 cm at least 2 months after chemotherapy: \"high NPV\" (LE 2b); \"A single positive "
     "PET-CT alone should not guide additional treatment decisions\". No recommendation of RT to residual seminoma.", ""),
    ("ESMO-EURACAN 2022:", "residual tumour over 3 cm: FDG-PET at least six weeks after chemotherapy [III, B]; \"75% of positive PET scans "
     "are falsely positive\"; biopsy before RT or resection.", ""),
    ("CUA 2022:", "residuals 3 cm or less: no PET, surveillance (100%); \"Radiation therapy may be given in select cases\".", ""),
], "Sources as in the stage I box: EAU 2026 (" + a(EAU_URL, "PDF") + "), ESMO-EURACAN 2022 (" + a(ESMO_URL, "manuscript") + "), CUA 2022 ("
   + a(CUA_URL, "PMC") + ").")

VOL = HTML("after:Volumes", (
    "<h4>Target volumes: what the current sources say</h4><ul>"
    "<li><b>Field names in the guidelines:</b> EAU 2026, stage I: \"ipsilateral retroperitoneal and common iliac field\", 20 Gy (summary "
    "paper: \"ipsilateral para-aortic/para-caval and common iliac strip\"); ESMO 2022 and CUA 2022, stage II: para-aortic and ipsilateral "
    "iliac (pelvic) nodes, 30-36 Gy; RCR: para-aortic only for stage I, dog-leg or para-aortic after carboplatin, or involved-node after "
    "carboplatin for stage II. No ESTRO-ACROP contouring guideline for seminoma was found.</li>"
    "<li><b>" + C("paly2013", "Paly JJ, Efstathiou JA, Hedgire SS, et al. Mapping patterns of nodal metastases in seminoma: rethinking "
                  "radiotherapy fields. Radiother Oncol 2013;106(1):64-68.") + "</b> 145 involved nodes in 90 men: 84% para-aortic, 9% "
    "common iliac, 7% pelvic; \"Ninety-nine percent of nodes were within a 2.5 cm lateral and 2.1cm anterior expansion of the aorta "
    "inferior to T12/L1\"; none in the renal hilum. (Abstract only.)</li>"
    "<li><b>" + C("wilder2012", "Wilder RB, Buyyounouski MK, Efstathiou JA, Beard CJ. Radiotherapy treatment planning for testicular "
                  "seminoma. Int J Radiat Oncol Biol Phys 2012;83(4):e445-e452.") + "</b> Review: superior border at the top of T12; "
    "modified dog-leg to the top of the acetabulum, 20 Gy in 10 fractions, then a boost with a 2 cm margin to block edge of 10 Gy in 5 "
    "(IIA) or 16 Gy in 8 (IIB). (Abstract only.)</li>"
    "<li><b>" + C("ronde2025", "Ronde HS, Kallehauge JF, Hoyer M, et al. Clinical implementation of intensity modulated proton therapy "
                  "for testicular seminoma. Acta Oncol 2025;64:1321-1325.") + "</b> Danish elective CTV for stage IIA/IIB: 8 mm to the "
    "vena cava laterally on the right, 12 mm anterior to aorta and cava, 17 mm lateral to the aorta; 7 mm around iliac vessels (15 mm "
    "antero-laterally on the external iliac vein); from 15 mm above the renal artery to the top of the acetabulum; involved node plus "
    "10 mm.</li>"
    "<li><b>" + C("sfro2025", "Raynaud C, Supiot S, Le Guevelou J, et al. Role of radiotherapy in the management of testicular cancer: "
                  "Recommendations from the French society for radiation oncology. Cancer Radiother 2025;29(7-8):104712.") + "</b> Its "
    "volumes and doses could not be read (abstract only).</li>"
    "<li>SAKK 01/10 involved-node volumes: not readable (restricted full text).</li></ul>"
    '<p class="src">Read at: ' + a("https://pubmed.ncbi.nlm.nih.gov/23321493", "Paly abstract") + "; "
    + a("https://www.qxmd.com/r/22436787", "Wilder abstract") + "; "
    + a("https://medicaljournalssweden.se/actaoncologica/article/download/43848/51580/168459", "Ronde full text") + "; "
    + a("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22role%20of%20radiotherapy%20in%20the%20management%20of%20testicular%20cancer%22&format=json&resultType=core", "SFRO abstract (Europe PMC)")
    + "; guideline sources as in the guideline boxes above.</p>"))

# ====================================================================================================== NSGCT
NS_PROG = S("after:Prognostic_factors", "Risk factors and the 2021 IGCCCG update", [
    E("Blok 2020", "lymphovascular invasion and embryonal carcinoma in clinical stage I: meta-analysis", [
        C("blok2020", "Blok JM, Pluim I, Daugaard G, et al. BJU Int 2020;125(3):355-368.") + " 35 studies (24 in the meta-analysis), "
        "7,113 men on surveillance or with RPLND.",
        "Occult metastasis with LVI 47.5% vs 16.9%: OR 4.33 (95% CI 3.55-5.30). Embryonal carcinoma present: OR 2.49 (1.64-3.77); over "
        "50%: OR 2.62 (1.93-3.56). \"LVI is the strongest risk factor for relapse\".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7065076")], tags=[NORCT]),
    IG_NS,
])

NS_GL = G("after:Treatment_Overview", "Guideline recommendations: non-seminoma", [
    ("EAU 2026, stage I:", "\"Offer surveillance or risk-adapted treatment based on lymphovascular invasion\" (Strong). Without vascular "
     "invasion: surveillance, or one course of BEP if not willing or unsuitable (Strong). With vascular invasion: \"Offer adjuvant "
     "chemotherapy with one course of BEP, or surveillance\" (Strong); nerve-sparing RPLND only for highly selected patients (Strong). "
     "Relapse on surveillance \"up to 50%\" with LVI; after one cycle of BEP \"up to 3%\" (LE 2a)." + refs(GR("cullen2020", "111 study"),
     GR("tandstad2014", "SWENOTECA 2014"), GR("hiester2021", "AUO AH 01/94 update"), GR("blok2020", "Blok 2020")), "Strong"),
    ("ESMO-EURACAN 2022, stage I:", "inform about surveillance and adjuvant chemotherapy [II, A]; with vascular invasion, one cycle of BEP "
     "(text); \"RPLND is not recommended\" [II, D].", ""),
    ("CUA 2022, stage I:", "surveillance \"should be the preferred option\" for all risk groups (100%); if adjuvant, \"one cycle of BEP is "
     "the preferred option\" (100%).", ""),
    ("Radiotherapy:", "none of these guidelines recommends RT for stage I-II non-seminoma. RT appears only for brain metastases (EAU text: "
     "consolidation RT \"should therefore be used in patients with brain metastases at relapse, but must be carefully discussed in a "
     "first-line setting\"; stereotactic treatment preferred to whole brain RT, also in the CUA text), bone metastases (\"of uncertain "
     "benefit\") and unresectable localised late relapse.", ""),
], eau_src() + " " + esmo_src() + " " + cua_src() + " More on the " + GLPAGE + ".")

AUO_UPD = E("AUO AH 01/94: 13-year update (Hiester 2021)", "RPLND vs one cycle of BEP", [
    C("hiester2021", "Hiester A, Fingerhut A, Niegisch G, et al. Late toxicities and recurrences in patients with clinical stage I "
      "non-seminomatous germ cell tumours after 1 cycle of adjuvant BEP versus primary RPLND: a 13-year follow-up analysis of a phase III "
      "trial cohort. Eur J Cancer 2021;155:64-73.") + " Median follow-up 13.8 years; recurrence status in 337 of 382 men.",
    "Recurrence 1.6% (BEP) vs 8.4% (RPLND). 15-year PFS 99% vs 92%, p = 0.0049; 15-year OS 93% in both arms. Retrograde ejaculation 10% "
    "vs 24% (p = 0.01); no other difference in late toxicity.",
], read=[("abstract (University of Cologne)", "https://kups.ub.uni-koeln.de/59993")], tags=[ABS])

NS_ADJ = S("after:Adjuvant_Therapy", "Stage I and II: newer evidence", [
    AUO_UPD,
    E("The 111 study (ICR-CTSU, UK)", "one cycle of BEP (BE500P) for stage 1 with vascular invasion", [
        C("cullen2020", "Cullen M, Huddart R, Joffe J, et al. The 111 Study: a single-arm, phase 3 trial evaluating one cycle of bleomycin, "
          "etoposide, and cisplatin as adjuvant chemotherapy in high-risk, stage 1 nonseminomatous or combined germ cell tumours of the "
          "testis. Eur Urol 2020;77(3):344-351.") + " 236 men, 33 hospitals, 2010-2014; median follow-up 49 months.",
        "2-year malignant recurrence 1.3% (95% CI 0.3-3.7); 1 death from disease. Grade 3-4 acute events 41%; febrile neutropenia 6.8%.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7026695")], tags=["Single-arm (called phase 3 by the authors)"]),
    E("SWENOTECA (Sweden and Norway)", "risk-adapted one cycle of BEP", [
        C("tandstad2009", "Tandstad T, Dahl O, Cohn-Cedermark G, et al. J Clin Oncol 2009;27:2122-2128.") + " 745 men, 1998-2005: relapse "
        "on surveillance 41.7% with vascular invasion vs 13.2% without; after one BEP 3.2% vs 1.3%.",
        C("tandstad2014", "Tandstad T, Stahl O, Hakansson U, et al. Ann Oncol 2014;25(11):2167-2172.") + " 517 men given one BEP, median "
        "follow-up 7.9 years: 5-year relapse 3.2% with LVI, 1.6% without; latest relapse 3.3 years.",
    ], read=[("2009 record (Lund)", "https://lup.lub.lu.se/record/1367533"), ("2014 abstract (BVS)", "https://pesquisa.bvsalud.org/oncologiauy/resource/es/mdl-25114021")],
       tags=[ABS, PROSP]),
    E("One vs two cycles of BEP: reviews", "no randomised comparison exists", [
        C("huddart2018", "Huddart RA, Reid AM. Adv Urol 2018;2018:8781698.") + " Crude pooled relapse (no CI): two cycles 1.3% (949 men), "
        "one cycle 1.6% (1,004 men).",
        C("rohozneanu2023", "Rohozneanu 2023 (see the Seminoma page)") + " and " + C("ruf2022", "Ruf 2022") + ": no randomised trial of "
        "one vs two cycles, or of surveillance vs adjuvant treatment; surveillance relapse about 50-60% with LVI.",
    ], read=[("Huddart full text (CORE)", "https://core.ac.uk/download/237405395.pdf"), ("Rohozneanu (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10223662/"),
             ("Ruf (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9712330/")], tags=[NOPOOL]),
    E("Testicular Cancer Intergroup Study (Williams 1987)", "pathological stage II after RPLND: two cycles of adjuvant chemotherapy vs observation", [
        "Randomised, 195 men, 1979-1984; cisplatin-based chemotherapy (regimens not read).",
        C("williams1987", "Williams SD, Stablein DM, Einhorn LH, et al. N Engl J Med 1987;317(23):1433-1438.") + " Median follow-up 4 years.",
        "Relapse 6% vs 49%; deaths from testicular cancer 1 vs 3. Observation with chemotherapy at relapse gave equivalent cure.",
    ], read=[("abstract (Duke)", "https://scholars.duke.edu/publication/662185")], tags=[ABS]),
    E("German multicentre trial (Weissbach 2000)", "clinical stage IIA/B: primary RPLND then 2 cycles vs primary chemotherapy", [
        C("weissbach2000", "Weissbach L, Bussar-Maatz R, Flechtner H, et al. Eur Urol 2000;37(5):582-594.") + " 187 men, 57 centres; median "
        "follow-up 36 months. Whether allocation was randomised is not stated in the abstract read.",
        "Relapse 7% vs 11%; loss of ejaculation 32% vs 16%; acute toxicity higher with primary chemotherapy.",
    ], read=[("abstract (Scilit)", "https://scilit.com/publications/22db5145ca9aed1d3736607cd7bf85bd")], tags=[ABS, "Randomisation not confirmed"]),
])

NS_SURV = S("after:Surveillance", "Surveillance imaging", [
    E("TRISST", "imaging trial in stage I seminoma (no trial of imaging schedules in non-seminoma since TE08 was found)", [
        C("trisst", "Joffe JK et al. J Clin Oncol 2022;40(22):2468-2478") + " MRI was non-inferior to CT, and 3 scans to 7, for "
        "stage IIC or higher relapse (details on the " + wiki("Testis/Seminoma", "Seminoma") + " page).",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7614664")]),
])


def chemo_entries():
    good = [
        E("SECSG (Einhorn 1989; Saxman 1998)", "BEP x 3 vs x 4, favourable prognosis", [
            C("einhorn1989", "Einhorn LH, Williams SD, Loehrer PJ, et al. J Clin Oncol 1989;7(3):387-391.") + " 184 men: NED 98% vs 97%; "
            "continuously NED 92% in both.",
            C("saxman1998", "Saxman SB, Finch D, Gonin R, Einhorn LH. J Clin Oncol 1998;16(2):702-706.") + " 118 Indiana men, median 10.1 "
            "years: no difference in OS or DFS.",
        ], read=[("1989 abstract (Scilit)", "https://scilit.com/publications/3a9d8225cb9d7ce7be5f792eaf99e8f1"), ("1998 abstract (Scilit)", "https://scilit.com/publications/d0d29fb4a006f4508bc1ebcf164ea1a9")], tags=[ABS]),
        E("EORTC 30941 / MRC TE20 (de Wit 2001)", "BEP x 3 vs BEP x 3 + EP x 1, and 3-day vs 5-day, good prognosis", [
            C("dewit2001", "de Wit R, Roberts JT, Wilkinson PM, et al. J Clin Oncol 2001;19(6):1629-1640.") + " 812 men (681 in the "
            "schedule comparison).",
            "2-year PFS 90.4% vs 89.4% (difference -1.0%, 80% CI -3.8 to 1.8); 5-day 88.8% vs 3-day 89.7%: both equivalent.",
        ], read=[("abstract (QxMD)", "https://www.qxmd.com/r/11250991")], tags=[ABS]),
        E("ECOG (Loehrer 1995) and EORTC (de Wit 1997)", "is bleomycin needed?", [
            C("loehrer1995", "Loehrer PJ, Johnson D, Elson P, et al. J Clin Oncol 1995;13(2):470-476.") + " EP x 3 vs BEP x 3, 171 men: "
            "failure-free survival 69% vs 86% (p = 0.01), OS 86% vs 95% (p = 0.01).",
            C("dewit1997", "de Wit R, Stoter G, Kaye SB, et al. J Clin Oncol 1997;15(5):1837-1843.") + " EP x 4 vs BEP x 4 (etoposide "
            "360 mg/m2), 395 men: complete response 87% vs 95% (p = 0.0075); survival not significantly different; 2 bleomycin deaths.",
        ], read=[("Loehrer abstract", "https://data.zhenzhi.com/details/1/993912842"), ("de Wit abstract (Scilit)", "https://scilit.com/publications/ccedd76746be965807a2ba122a7092d2")], tags=[ABS]),
        E("GETUG T93BP (Culine 2007)", "BEP x 3 vs EP x 4, good risk", [
            C("culine2007", "Culine S, Kerbrat P, Kramar A, et al. Ann Oncol 2007;18(5):917-924.") + " 257 men; median follow-up 53 "
            "months: 4-year EFS 91% vs 86% (p = 0.135); deaths 5 vs 12 (p = 0.096). Underpowered for survival.",
        ], read=[("abstract (theMednet)", "https://www.themednet.org/publications/refining-the-optimal-chemotherapy-regimen-for-good-risk-metastatic-nonseminomatous-germ-cell-tumors-a-randomized-trial-of-the-genito-urinary-group-of-the-french-federation-of-cancer-centers-getug-t93bp")], tags=[ABS]),
        E("MRC/EORTC (Horwich 1997)", "BEP vs carboplatin-based CEB, good prognosis", [
            C("horwich1997", "Horwich A, Sleijfer DT, Fossa SD, et al. J Clin Oncol 1997;15(5):1844-1852.") + " 598 men: 1-year failure-free "
            "91% vs 77%; deaths 10 vs 27 (p = 0.003); 3-year survival 97% vs 90%.",
        ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/9164194/")], tags=[ABS]),
        E("Australian and New Zealand GCTG (Grimison 2010 update)", "3 cycles of 5-day BEP vs 4 cycles of 3-day lower-dose BEP", [
            C("grimison2010", "Grimison PS, Stockler MR, Thomson DB, et al. J Natl Cancer Inst 2010;102(16):1253-1262.") + " 166 men, "
            "stopped early; median follow-up 8.5 years: 8-year OS 92% vs 83%, HR 0.38 (95% CI 0.15-0.97).",
        ], read=[("abstract (ANU)", "https://openresearch-repository.anu.edu.au/items/ac430572-55cd-44b6-8a8a-0f3c3124aea6/full")], tags=[ABS]),
    ]
    poor = [
        E("EORTC (de Wit 1998) and ECOG/SWOG/CALGB (Nichols 1998)", "BEP vs VIP, intermediate and poor prognosis", [
            C("dewit1998", "de Wit R, Stoter G, Sleijfer DT, et al. Br J Cancer 1998;78(6):828-832.") + " 84 intermediate-prognosis men: "
            "5-year PFS 85% (VIP) vs 83% (BEP), HR 0.83 (0.30-2.28); more leucopenia with VIP.",
            C("nichols1998", "Nichols CR, Catalano PJ, Crawford ED, et al. J Clin Oncol 1998;16(4):1287-1293.") + " 304 men: 2-year "
            "failure-free 64% vs 60%, OS 74% vs 71% (VIP vs BEP), not significant; more toxicity with VIP.",
        ], read=[("de Wit full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2062963"), ("Nichols abstract", "https://data.zhenzhi.com/details/1/907100399")]),
        E("EORTC (de Wit 1995) and MRC/EORTC (Kaye 1998)", "alternating or intensified regimens vs BEP, poor prognosis", [
            C("dewit1995", "de Wit R, Stoter G, Sleijfer DT, et al. Br J Cancer 1995;71:1311-1314.") + " BEP x 4 vs PVB/BEP, 234 men: no "
            "difference in complete response, progression or survival; PVB/BEP more toxic.",
            C("kaye1998", "Kaye SB, Mead GM, Fossa S, et al. J Clin Oncol 1998;16:692-701.") + " BOP/VIP-B vs BEP/EP, 380 men: no difference "
            "in failure-free or overall survival; toxic deaths 9% vs 5%.",
        ], read=[("de Wit full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2033818"), ("Kaye abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/9469359/")]),
        E("GETUG 13 (Fizazi 2014; update 2024)", "dose-dense chemotherapy after unfavourable marker decline, poor prognosis", [
            C("fizazi2014", "Fizazi K, Pagliaro L, Laplanche A, et al. Lancet Oncol 2014;15(13):1442-1450.") + " 263 men; 203 with "
            "unfavourable decline after one BEP randomised: 3-year PFS 59% vs 48%, HR 0.66 (0.44-1.00), p = 0.05.",
            C("fizazi2024", "Fizazi K, Le Teuff G, Flechon A, et al. J Clin Oncol 2024 (volume and pages not read).") + " Median 7.1 years: "
            "5-year PFS 58.9% vs 46.7%, HR 0.65 (0.44-0.97), p = 0.036; 5-year OS 70.9% vs 61.3%, HR 0.74 (0.46-1.20), p = 0.22.",
        ], read=[("2014 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4400870"), ("2024 ASCO Post", "https://ascopost.com/articles/2024/09-september/poor-prognosis-germ-cell-tumors/")]),
        E("First-line high-dose chemotherapy (Motzer 2007; EORTC 30974, Daugaard 2011)", "BEP vs BEP plus high-dose chemotherapy with stem-cell rescue", [
            C("motzer2007", "Motzer RJ, Nichols CJ, Margolin KA, et al. J Clin Oncol 2007;25(3):247-256.") + " 219 men: 1-year durable complete "
            "response 52% vs 48% (p = 0.53).",
            C("daugaard2011", "Daugaard G, Skoneczna I, Aass N, et al. Ann Oncol 2011;22(5):1054-1061.") + " Closed at 137 of 222 planned: no "
            "significant difference in failure-free (p = 0.060) or overall survival.",
        ], read=[("Motzer abstract", "https://vivo.weill.cornell.edu/display/pubid17235042"), ("Daugaard abstract (Erasmus)", "https://repub.eur.nl/pub/25749")], tags=[ABS]),
    ]
    return good, poor


GOOD, POOR = chemo_entries()
NS_META = S("after:Treatment_Overview", "Metastatic disease: phase III trials of first-line chemotherapy", GOOD + POOR,
            intro="Good prognosis trials first, then intermediate and poor prognosis. Relapsed disease (IT-94; TIGER, which closed in "
            "October 2022 with 420 men and has no published results) is covered on the " + wiki("Germ_cell", "Germ cell") + " page.")

NS_BRAIN = S("after:Treatment_Overview", "Radiotherapy for brain metastases", [
    E("Global Germ Cell Cancer Group (Feldman 2016)", "pooled multicentre series", [
        C("feldman2016", "Feldman DR, Lorch A, Kramar A, et al. J Clin Oncol 2016;34(4):345-351.") + " 523 men, 46 centres.",
        "3-year OS 48% with brain metastases at diagnosis vs 27% at relapse. At relapse, multimodality treatment HR 0.51 (95% CI 0.36-0.73); "
        "the effect of RT alone is not given in the abstract.",
    ], read=[("abstract (University of Adelaide)", "https://digital.library.adelaide.edu.au/items/4d201f74-fcb1-4be3-94fd-61208c01a4e1/full")], tags=[ABS, RETRO]),
    E("MSKCC (Casey 2019)", "RT dose for non-seminoma brain metastases", [
        C("casey2019", "Casey DL, Pitter KL, Imber BS, et al. J Neurooncol 2019;142(3):523-528.") + " 63 men, 2002-2017; median follow-up "
        "3.6 years.",
        "Higher BED was linked with intracranial control (HR 0.93, p = 0.03) and survival (HR 0.93, p = 0.005); 4-year OS 68.1% with "
        "intracranial control vs 0% with brain relapse.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7443359")], tags=[RETRO]),
], intro="No randomised trial or meta-analysis of RT for germ cell tumour brain metastases was found.")

RAND_TOP = HTML("top", (
    "<h4>Randomised evidence added by NeoRO (December 2026)</h4><p>The " + wiki("Testis/NSGCT", "Non-seminoma") + " page now lists, "
    "with full figures: the 13-year update of AUO AH 01/94 (below); the Testicular Cancer Intergroup trial of adjuvant chemotherapy in "
    "pathological stage II; and the phase III trials of first-line chemotherapy for metastatic disease (SECSG 3 vs 4 BEP, EORTC/MRC TE20, "
    "ECOG and EORTC bleomycin trials, GETUG T93BP, MRC/EORTC BEP vs CEB, ANZ GCTG, BEP vs VIP, PVB/BEP, BOP/VIP-B, GETUG 13, and first-line "
    "high-dose chemotherapy). No randomised trial of one vs two cycles of BEP, or of surveillance vs adjuvant treatment, exists in clinical "
    "stage I.</p>"))
RAND_ADJ = S("after:Adjuvant_Therapy", "", [AUO_UPD])

# ====================================================================================================== write
write("Testis", "Testis chapter: what NeoRO added across the testis pages (staging, IGCCCG 2021, late effects, seminoma, non-seminoma) --", D, [INDEX_TOP])
write("Testis/Staging", "AJCC 8th and UICC 9th testis staging changes; IGCCCG 2021 update for seminoma and non-seminoma --", D, [STAGING, STAGING_IG])
write("Testis/Overview", "IGCCCG 2021 update; second cancers and cardiovascular disease after radiotherapy (Mousa 2025 meta-analysis, "
      "dose-response studies, largest cohorts) --", D, [OV_PROG, OV_TOX])
write("Testis/Seminoma", "Seminoma: EAU 2026, ESMO 2022, RCR and CUA recommendations; mature TE10/TE18/TE19 (Mead 2011), TRISST, "
      "surveillance meta-analysis, new risk models, GCNIS dose, stage II meta-analysis and registries, SAKK 01/10, RPLND trials, advanced "
      "disease and residual masses, target volumes --", D,
      [SEM_PROG, GCNIS, GCNIS_GL, SEM_I_GL, SURV, RISK, CARBO, SEM_II_GL, SEM_II_RT, SEM_II_RPLND, SEM_II_CMP, RESID, RESID_GL, SEM_III, VOL])
write("Testis/NSGCT", "Non-seminoma: EAU 2026, ESMO 2022 and CUA recommendations; AUO AH 01/94 13-year update, 111 study, SWENOTECA, "
      "Blok 2020 meta-analysis, stage II trials, phase III first-line chemotherapy trials, IGCCCG 2021, RT for brain metastases --", D,
      [NS_PROG, NS_BRAIN, NS_META, NS_GL, NS_ADJ, NS_SURV])
write("Testis/NSGCT/Randomized", "Non-seminoma randomised evidence: AUO AH 01/94 13-year update; pointer to the trials added on the "
      "Non-seminoma page --", D, [RAND_TOP, RAND_ADJ])

missing = sorted(set(R) - USED)
if missing:
    print("references not used:", ", ".join(missing))
unchecked = sorted(k for k in USED if not _ok(k))
print(f"{len(USED)} references used; {len(unchecked)} without a checked PubMed ID")
