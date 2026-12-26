"""Staging editions in force and guidelines for larynx, hypopharynx and oropharynx (read 26 December 2026).

AJCC 8th edition / Version 9 and UICC 9th edition (via AJCC web documents, CAP protocols, NHS England staging sheets and the
published derivation papers; the AJCC and UICC books themselves were not read), validation studies, UK 2024, RCR 2024, German S3
2019 and 2024, EHNS-ESMO-ESTRO 2020 with the Pan-Asian adaptation, ASCO 2018/2019, SFRO 2025, SEOM-TTCC 2025, Korean 2025,
Japanese 2022/2025, NICE NG36, CAP HPV testing 2025, contouring (Gregoire 2018, Biau 2019). ASTRO and NCCN are linked only."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_sites_common import PL, GR, refs, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

LS = "Head_&_Neck/Larynx/Staging"
LO = "Head_&_Neck/Larynx/Overview"
LG = "Head_&_Neck/Larynx/Glottis"
LSU = "Head_&_Neck/Larynx/Supraglottis"
LSB = "Head_&_Neck/Larynx/Subglottis"
HY = "Head_&_Neck/Hypopharynx"
OP = "Head_&_Neck/Oropharynx"

# ------------------------------------------------------------------ addresses
U_AJCC26 = "https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf"
U_AJCC9 = "https://www.facs.org/quality-programs/cancer-programs/american-joint-committee-on-cancer/version-9/"
U_AJCCB = "https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/december-9-2025-issue/new-ajcc-staging-system-protocols-for-salivary-glands-and-oropharynx-are-live/"
U_AJCCX = "https://www.facs.org/media/ov3f0ch0/ajcc-oropharynx-hpv-associated-and-salivary-glands-insights-from-expert-panel.pdf"
U_UICC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13432304/"
U_HNO = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13615012"
U_RCPATH = "https://www.rcpath.org/discover-pathology/news/recommendation-on-the-use-of-tumour-staging-systems-from-the-college-s-working-group-on-cancer-services-october-2025.html"
U_NDRS = "https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets-v9"
U_NDL = U_NDRS + "/larynx"
U_NDP = U_NDRS + "/pharynx"
U_CAPL = "https://documents.cap.org/protocols/HN.Larynx_4.3.0.0.REL_CAPCP.docx"
U_CAPH = "https://documents.cap.org/protocols/HN.HPV-Ind_Oropharynx_Hypopharynx_1.0.0.0.REL_CAPCP.pdf"
U_CAPO = "https://documents.cap.org/protocols/HN.HPV-Assoc_Oropharynx.Res_1.1.0.0.REL_CAPCP.pdf"
U_PDQ = "https://www.cancer.gov/types/head-and-neck/hp/adult/laryngeal-treatment-pdq"
U_RSNA = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13620332/"
U_KUNO = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12860831/"
U_UK = "https://www.cambridge.org/core/journals/journal-of-laryngology-and-otology/article/head-and-neck-cancer-united-kingdom-national-multidisciplinary-guidelines-sixth-edition/81BBBF470F5F55A75935F78A88B15422"
U_RCR = "https://www.rcr.ac.uk/media/2ahl12m4/07-head-neck-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf"
U_S3L = "https://hub.leitlinienprogramm-onkologie.de/leitlinie/larynxkarzinom/7-behandlungsempfehlungen"
U_S3O = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12247573/"
U_ESMO = "https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf"
U_PANA = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8710460/"
U_NICE = "https://www.nice.org.uk/guidance/ng36/chapter/Recommendation"
U_NICEU = "https://www.nice.org.uk/guidance/ng36/chapter/Update-information"
U_KOR = "https://www.e-ceo.org/journal/view.php?number=948"
U_JPN = "https://eprints.lib.hokudai.ac.jp/repo/huscap/all/94660/HUSCAP_%20head%20and%20neck%20cancer-2022%20update.pdf"
U_SEOM = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/"
U_BIAU = "https://www.srobf.cz/downloads/selection-of-lymph-node-target_.pdf"
U_MDC = "https://www.mdcalc.com/guidelines/10220/other/use-larynx-preservation-strategies-treatment-laryngeal-cancer"
U_ASCON = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7098829/"
U_CAPT = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12480157/"
U_DEGRO = "https://scidok.sulb.uni-saarland.de/bitstream/20.500.11880/41819/1/s00066-026-02511-6.pdf"
U_ICMR = "https://www.icmr.gov.in/icmrobject/custom_data/pdf/resource-guidelines/Larynx%20and%20Hypopharynx%20Cancers_0.pdf"


def pmu(i):
    return f"https://pubmed.ncbi.nlm.nih.gov/{i}/"


# ------------------------------------------------------------------ supporting papers (GR) and guideline citations
R = {
    "VA": GR("VA larynx trial 1991, NEJM", "Induction chemotherapy plus radiation compared with surgery plus radiation in patients with advanced laryngeal cancer", "Wolf", 1991, pmid=2034244),
    "9111": GR("Forastiere 2013, JCO (RTOG 91-11)", "Long-term results of RTOG 91-11: a comparison of three nonsurgical treatment strategies to preserve the larynx in patients with locally advanced larynx cancer", "Forastiere", 2013, pmid=23182993),
    "9111a": GR("Forastiere 2003, NEJM (RTOG 91-11)", "Concurrent chemotherapy and radiotherapy for organ preservation in advanced laryngeal cancer", "Forastiere", 2003, pmid=14645636),
    "24891": GR("Lefebvre 1996, JNCI (EORTC 24891)", "Larynx preservation in pyriform sinus cancer: preliminary results of a European Organization for Research and Treatment of Cancer phase III trial", "Lefebvre", 1996, pmid=8656441),
    "MACH": GR("Lacas 2021, Radiother Oncol (MACH-NC)", "Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): An update on 107 randomized trials and 19,805 patients, on behalf of MACH-NC Group", "Lacas", 2021, pmid=33515668),
    "MACHS": GR("Blanchard 2011, Radiother Oncol (MACH-NC by site)", "Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): a comprehensive analysis by tumour site", "Blanchard", 2011, pmid=21684027),
    "MARCH": GR("Lacas 2017, Lancet Oncol (MARCH)", "Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis", "Lacas", 2017, pmid=28757375),
    "SAP": GR("Sapienza 2019, Oral Oncol", "Altered-fractionation radiotherapy improves local control in early-stage glottic carcinoma: A systematic review and meta-analysis of 1762 patients", "Sapienza", 2019, pmid=31109700),
    "DIX": GR("Dixon 2017, Radiat Oncol", "Conventional fractionation should not be the standard of care for T2 glottic cancer", "Dixon", 2017, pmid=29137654),
    "OHA": GR("O'Hara 2013, J Laryngol Otol", "Transoral laser surgery versus radiotherapy for tumour stage 1a or 1b glottic squamous cell carcinoma: systematic review of local control outcomes", "O'Hara", 2013, pmid=23835287),
    "AAL": GR("Aaltonen 2014, IJROBP (randomised)", "Voice quality after treatment of early vocal cord cancer: a randomized trial comparing laser surgery with radiation therapy", "Aaltonen", 2014, pmid=25304787),
    "ASCOL": GR("Forastiere 2018, JCO (ASCO guideline)", "Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society of Clinical Oncology Clinical Practice Guideline Update", "Forastiere", 2018, pmid=29172863),
    "1016": GR("Gillison 2019, Lancet (RTOG 1016)", "Radiotherapy plus cetuximab or cisplatin in human papillomavirus-positive oropharyngeal cancer (NRG Oncology RTOG 1016): a randomised, multicentre, non-inferiority trial", "Gillison", 2019, pmid=30449625),
    "DEESC": GR("Mehanna 2019, Lancet (De-ESCALaTE HPV)", "Radiotherapy plus cisplatin or cetuximab in low-risk human papillomavirus-positive oropharyngeal cancer (De-ESCALaTE HPV): an open-label randomised controlled phase 3 trial", "Mehanna", 2019, pmid=30449623),
    "TROG": GR("Rischin 2021, IJROBP (TROG 12.01)", "Randomized Trial of Radiation Therapy With Weekly Cisplatin or Cetuximab in Low-Risk HPV-Associated Oropharyngeal Cancer (TROG 12.01) - A Trans-Tasman Radiation Oncology Group Study", "Rischin", 2021, pmid=34098030),
    "PETN": GR("Mehanna 2016, NEJM (PET-NECK)", "PET-CT Surveillance versus Neck Dissection in Advanced Head and Neck Cancer", "Mehanna", 2016, pmid=27007578),
    "BERN": GR("Bernier 2005, Head Neck (EORTC 22931 and RTOG 9501)", "Defining risk levels in locally advanced head and neck cancers: a comparative analysis of concurrent postoperative radiation plus chemotherapy trials of the EORTC (#22931) and RTOG (#9501)", "Bernier", 2005, pmid=16161069),
    "GREG": GR("Gregoire 2018, Radiother Oncol", "Delineation of the primary tumour Clinical Target Volumes (CTV-P) in laryngeal, hypopharyngeal, oropharyngeal and oral cavity squamous cell carcinoma", "Gregoire", 2018, pmid=29180076),
    "BIAU": GR("Biau 2019, Radiother Oncol", "Selection of lymph node target volumes for definitive head and neck radiation therapy: a 2019 Update", "Biau", 2019, pmid=31005201),
    "SPEN": GR("Spencer 2014, Cancer", "Eliminating radiotherapy to the contralateral retropharyngeal and high level II lymph nodes in head and neck squamous cell carcinoma is safe and improves quality of life", "Spencer", 2014, pmid=25143048),
    "SHER": GR("Sher 2017, PRO (ASTRO)", "Radiation therapy for oropharyngeal squamous cell carcinoma: Executive summary of an ASTRO Evidence-Based Clinical Practice Guideline", "Sher", 2017, pmid=28428019),
    "ORAT": GR("Nichols 2022, JCO (ORATOR)", "Randomized Trial of Radiotherapy Versus Transoral Robotic Surgery for Oropharyngeal Squamous Cell Carcinoma: Long-Term Results of the ORATOR Trial", "Nichols", 2022, pmid=34995124),
    "ESMO": GR("Machiels 2020, Ann Oncol (EHNS-ESMO-ESTRO)", "Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Machiels", 2020, pmid=33239190),
}

C_UK = ("Homer JJ, Winter SC, et al. Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition. J Laryngol Otol 2024;138(S1):S1-S224 "
        + PL("Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition", "Homer", 2024, pmid=38482835, doi="10.1017/S0022215123001615")
        + " (open access). (R) = evidence-based recommendation, about the same as \"offer\" in NICE wording; (G) = good practice point, about \"consider\". It uses the 8th edition of the TNM. An erratum and a corrigendum were issued in 2024 ("
        + a(pmu(38682705), "erratum") + ", " + a(pmu(38716668), "corrigendum") + "), text not read. Read: " + a(U_UK, "Cambridge full text"))
C_RCR = ("Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition: head and neck cancer. Grades A-C as printed (Oxford 2009 system). Read: " + a(U_RCR, "RCR document"))
C_S3L = ("S3-Leitlinie Diagnostik, Therapie und Nachsorge des Larynxkarzinoms, version 1.1, 2019 (AWMF 017-076OL). Grades: A strong, B recommendation, 0 open, EK expert consensus. The German register file is marked as expired; no later version was found in December 2026. "
         + a("https://doi.org/10.1007/s00106-020-00908-y", "Bootz F. HNO 2020;68(10):757-762") + ". Read: " + a(U_S3L, "guideline hub, chapter 7 (recommendations 7.1-7.44)"))
C_S3O = ("German S3 guideline on oropharyngeal and hypopharyngeal carcinoma, 2024 (AWMF 017-082OL), English version. GoR A strong, B recommendation; EC expert consensus. Based on the UICC 8th edition. Read: "
         + a(U_S3O, "PMC full text"))
C_ESMO = ("Machiels JP, Leemans CR, Golusinski W, Grau C, Licitra L, Gregoire V. Ann Oncol 2020;31(11):1462-1475 "
          + PL("Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up", "Machiels", 2020, pmid=33239190, doi="10.1016/j.annonc.2020.07.011")
          + "; Pan-Asian adaptation: Keam B, et al. ESMO Open 2021;6(6):100309 "
          + PL("Pan-Asian adaptation of the EHNS-ESMO-ESTRO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with squamous cell carcinoma of the head and neck", "Keam", 2021, pmid=34844180, doi="10.1016/j.esmoop.2021.100309")
          + ". No newer European version was found in December 2026. Read: " + a(U_ESMO, "2020 guideline (University of Milan repository)") + "; " + a(U_PANA, "Pan-Asian adaptation, PMC"))
C_NICE = ("NICE guideline NG36 (2016; the January 2026 update removed general principles of care and updated links, without changing these recommendations). Read: "
          + a(U_NICE, "recommendations") + "; " + a(U_NICEU, "update information"))
C_BIAU = ("Biau J, Lapeyre M, Troussier I, et al. Selection of lymph node target volumes for definitive head and neck radiation therapy: a 2019 update. Radiother Oncol 2019;134:1-9 "
          + PL("Selection of lymph node target volumes for definitive head and neck radiation therapy: a 2019 Update", "Biau", 2019, pmid=31005201, doi="10.1016/j.radonc.2019.01.018")
          + ". Read: " + a(U_BIAU, "copy of the paper on the site of the Czech radiation oncology society"))
C_GREG = ("Gregoire V, Evans M, Le QT, et al. Radiother Oncol 2018;126(1):3-24 "
          + PL("Delineation of the primary tumour Clinical Target Volumes (CTV-P) in laryngeal, hypopharyngeal, oropharyngeal and oral cavity squamous cell carcinoma: AIRO, CACA, DAHANCA, EORTC, GEORCC, GORTEC, HKNPCSG, HNCIG, IAG-KHT, LPRHHT, NCIC CTG, NCRI, NRG Oncology, PHNS, SBRT, SOMERA, SRO, SSHNO, TROG consensus guidelines", "Gregoire", 2018, pmid=29180076, doi="10.1016/j.radonc.2017.10.016"))

# ================================================================== STAGING: larynx
EDITION = HTML("after:AJCC_8th_Edition",
    "<h4>Which edition is in force (December 2026)</h4>"
    '<table class="wikitable"><tr><th>Site</th><th>AJCC (United States)</th><th>UICC TNM 9th edition (published 2025)</th></tr>'
    "<tr><td>Larynx (all subsites)</td><td>8th edition remains current; no Version 9 protocol, and none on the list for 2027</td><td>In use from 1 January 2026; no change to T, N, M or stage groups, but see imaging below</td></tr>"
    "<tr><td>Hypopharynx and HPV-independent (p16-negative) oropharynx</td><td>8th edition remains current</td><td>As for larynx</td></tr>"
    "<tr><td>HPV-associated oropharynx</td><td>Version 9 for cases diagnosed from 1 January 2026</td><td>Same new N categories and stage groups, see " + hn("Oropharynx", "Oropharynx") + "</td></tr></table>"
    "<ul><li><b>Imaging and extranodal extension (ENE):</b> in the 8th edition cN3b needs clinically overt ENE; imaging alone was not enough. The UICC committee writes that unequivocal ENE on imaging is now accepted for cN3 in tumours that are not virus-related, and the English staging sheets add that imaging is becoming a standard method of detecting unequivocal ENE. AJCC has not issued a Version 9 for these sites, so the same scan can give cN3b under UICC 9 and a lower category under AJCC 8. Record the edition used.</li>"
    "<li><b>Uptake:</b> the UK Royal College of Pathologists recommends TNM 9 for patients diagnosed on or after 1 January 2026, and the NHS England sheets use it from the same date. The US CAP larynx protocol (posted April 2026, required from January 2027) still uses AJCC 8.</li>"
    "<li>The AJCC and UICC books are sold, not free, and were not read; the statements above come from the sources listed.</li></ul>"
    '<p class="src">Read at: ' + "; ".join([
        a(U_AJCC26, "AJCC current staging systems 2026"), a(U_AJCC9, "AJCC Version 9 page"),
        a(U_UICC, "Brierley 2026, Int J Cancer 159:1588-1601 (UICC)"), a(U_HNO, "Sauter 2026, HNO 74:673-677"),
        a(U_KUNO, "Kuno 2026, Jpn J Radiol 44:221-241"), a(U_NDL, "NHS England larynx sheet, TNM 9"),
        a(U_RCPATH, "RCPath, October 2025"), a(U_CAPL, "CAP larynx protocol 4.3")]) + "</p>")

LFIX = HTML("after:AJCC_8th_Edition",
    "<h4>AJCC 8th edition: points that differ from the text below</h4><ul>"
    "<li><b>pN2a</b> is a single <i>ipsilateral</i> node 3 cm or smaller with ENE, or a single ipsilateral node larger than 3 cm up to 6 cm without ENE. A contralateral node with ENE is not pN2a.</li>"
    "<li><b>pN3b</b> is a single ipsilateral node larger than 3 cm with ENE, or multiple ipsilateral, contralateral or bilateral nodes with ENE in any of them, or a <i>single contralateral node of any size with ENE</i>. Midline nodes count as ipsilateral.</li>"
    "<li><b>T categories</b> are not entirely unchanged from the 7th edition: for the subglottis, T3 now also includes invasion of the paraglottic space and/or the inner cortex of the thyroid cartilage (the 7th edition had cord fixation only), and T4a of the supraglottis and glottis is worded as invasion through the <i>outer</i> cortex of the thyroid cartilage.</li>"
    "<li>The UICC definition of subglottic T3 stays at cord fixation only in both the 8th and the 9th edition, so AJCC and UICC differ here.</li></ul>"
    '<p class="src">Read at: ' + a(U_CAPL, "CAP larynx protocol 4.3 (AJCC 8), April 2026") + "; " + a(U_PDQ, "NCI PDQ laryngeal cancer, staging tables") + "; "
    + a(U_NDL, "NHS England larynx sheet, TNM 9") + "; " + a("https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets/larynx", "TNM 8 sheet") + "</p>")

LGROUP = HTML("after:AJCC_Overall_Stage",
    "<h4>Stage groups in use (AJCC 8th edition; UICC 9th edition has the same groups)</h4>"
    '<table class="wikitable"><tr><th>Stage</th><th>TNM</th></tr>'
    "<tr><td>I</td><td>T1 N0 M0</td></tr><tr><td>II</td><td>T2 N0 M0</td></tr>"
    "<tr><td>III</td><td>T3 N0 M0; T1-3 N1 M0</td></tr>"
    "<tr><td>IVA</td><td>T4a N0-1 M0; T1-4a N2 M0</td></tr>"
    "<tr><td>IVB</td><td>Any T N3 M0; T4b any N M0</td></tr>"
    "<tr><td>IVC</td><td>Any T any N M1</td></tr></table>"
    "<p>The table is unchanged, but stage migration is real: with the 8th edition any node with overt clinical ENE is cN3b and therefore stage IVB, whatever its size.</p>"
    '<p class="src">Read at: ' + a(U_PDQ, "NCI PDQ laryngeal cancer") + "; " + a(U_NDL, "NHS England larynx sheet, TNM 9") + "</p>")

HO18 = E("Number of positive nodes, larynx and hypopharynx (USA, National Cancer Database)", "number of metastatic nodes vs the size- and side-based N categories, after primary surgery", [
    "Registry study, 8351 patients operated 2004-2013 with at least 10 nodes examined (4710 node-positive). Endpoint: overall survival.",
    "Ho AS, Kim S, Tighiouart M, et al. JAMA Oncol 2018;4(7):985-989" + sp(PL("Association of Quantitative Metastatic Lymph Node Burden With Survival in Hypopharyngeal and Laryngeal Cancer", "Ho", 2018, pmid=29192305, doi="10.1001/jamaoncol.2017.3852")),
    "Mortality rose with each positive node, HR 1.19 per node (95% CI 1.16-1.23), most steeply up to 5 nodes; ENE HR 1.34 (1.13-1.59).",
    "Node size, contralateral nodes (N2c) and lower-neck nodes were not associated with mortality once the number of nodes was included.",
    "Conclusion: a system based on node number agreed better with survival than the 8th edition. Neither AJCC 8 nor UICC 9 uses node number for the larynx or hypopharynx.",
], read=[("PubMed abstract", pmu(29192305))], tags=[REG, ABS])

LTNOTE = HTML("after:Older_staging_systems",
    "<p><b>T2a and T2b of the glottis</b> (normal vs impaired cord mobility, 2nd edition) are no longer categories, but the split still carries prognosis: in 112 patients with T2 glottic cancer treated with 52.5 Gy in 3.28 Gy fractions, 5-year local control was 88.8% for T2a and 70.8% for T2b (p=0.032). The UK 2024 guideline notes that with modern imaging many T2 tumours with impaired mobility are upstaged to T3 because of paraglottic space invasion.</p>"
    '<p class="src">Dixon LM, et al. Radiat Oncol 2017;12:178 ' + PL("Conventional fractionation should not be the standard of care for T2 glottic cancer", "Dixon", 2017, pmid=29137654, doi="10.1186/s13014-017-0915-8") + "; " + a(U_UK, "UK guideline 2024") + "</p>")

# ================================================================== GUIDELINES: larynx overview
G_LO_UK = G("after:Practice_Guidelines", "Guideline: UK National Multidisciplinary Guidelines, 6th edition, 2024 - advanced larynx, with RCR doses", [
    ("T3 and selected early T4a, larynx functioning:", "offer primary RT with or without chemotherapy." + refs(R["VA"], R["9111a"], R["ASCOL"]), "(R)"),
    ("Obstructing tumour, poor laryngeal function, most T4a:", "offer primary total laryngectomy. Low-volume T4a with limited cartilage invasion and good function can still be considered for chemoradiotherapy.", "(R)"),
    ("Assessment:", "laryngeal function before treatment must be assessed, because it steers the choice.", "(R)"),
    ("Radical dose with chemotherapy (RCR):", "70 Gy in 35 fractions over 7 weeks (Grade B); 65-66 Gy in 30 fractions over 6 weeks (Grade C).", ""),
    ("RT alone (RCR):", "70 Gy in 35 fractions over 7 weeks (Grade A); 70 Gy in 35 fractions, 6 a week (Grade B); 65-66 Gy in 30 fractions (Grade C)." + refs(R["MARCH"]), ""),
    ("Elective nodal dose (RCR):", "54 Gy in 30 fractions or 56-57 Gy in 35 fractions in a single-phase IMRT plan.", "Grade C"),
    ("Elective neck, T3-4 N0:", "levels IIA-IV; bilateral when the supraglottis is involved or the tumour reaches the midline.", ""),
    ("After laryngectomy:", "offer RT with or without chemotherapy to all except selected pT3 N0. RCR: 60 Gy in 30 fractions, up to 66 Gy in 33 fractions to high-risk volumes (Grade B).", "(G)"),
    ("T4b, unresectable:", "radical RT with or without chemotherapy, palliative RT or systemic treatment are all possible.", "(G)"),
], C_UK + ". " + C_RCR)

G_LO_S3 = G("after:Practice_Guidelines", "Guideline: German S3 laryngeal carcinoma, version 1.1, 2019", [
    ("Total laryngectomy would be needed (T1-2 N+, T3, T4a):", "either resection with adjuvant RT or chemoradiotherapy, or primary chemoradiotherapy (7.27).", "A, level 1a"),
    ("Induction as a third way:", "induction chemotherapy, then RT or chemoradiotherapy in responders and resection in the others (7.28); if used, up to 3 cycles of cisplatin and docetaxel, with or without 5-FU (7.17, grade B). No induction outside this selection role (7.16, grade A).", "0, level 1a"),
    ("Not operated:", "chemoradiotherapy preferred to RT alone, above all up to the age of 70 (7.13); cisplatin at the same time as RT (7.14).", "A, level 1a"),
    ("Dose:", "70-72 Gy to macroscopic disease in conventional fractionation (7.19, grade A); elective levels 50-60 Gy by risk in 1.5-2.0 Gy fractions (7.23, grade B); IMRT (7.21, grade B).", ""),
    ("cT4a:", "primary surgery when R0 is feasible, with chemoradiotherapy or an induction strategy as an alternative that has more local recurrence (7.33, EK); primary chemoradiotherapy when R0 is unlikely (7.34, grade A).", ""),
    ("Postoperative RT:", "54-60 Gy in 27-30 fractions, 66 Gy in 33 fractions at higher risk, elective nodes 45-54 Gy (7.40, grade B). May be left out in pT3 pN0 with margins over 5 mm and at least 10 negative nodes (7.35, EK).", ""),
    ("p16:", "should not steer treatment of laryngeal cancer (7.20).", "EK"),
], C_S3L)

G_LO_ESMO = G("after:Practice_Guidelines", "Guideline: EHNS-ESMO-ESTRO 2020 and Pan-Asian adaptation 2021 - larynx and hypopharynx", [
    ("Larynx preservation:", "induction TPF (up to three courses) followed by RT alone is a validated option; apart from this use, induction is not routinely recommended." + refs(R["VA"], R["24891"], R["9111"]), "[I, A]"),
    ("Concurrent chemoradiotherapy:", "improves locoregional control and survival over RT alone [I, A]; cisplatin 100 mg/m2 on days 1, 22 and 43 is the standard [II, A in the Pan-Asian text]. Weekly 40 mg/m2 was added by the Asian panel for the postoperative setting [II, A].", ""),
    ("Unfit for cisplatin:", "carboplatin with 5-FU, cetuximab with RT, or hyperfractionated or accelerated RT without chemotherapy.", "[II, A]"),
    ("T4a larynx:", "massive cartilage invasion should be excluded from larynx preservation and offered surgery first.", "[III, A]"),
    ("Hypopharynx:", "advanced tumours may also be treated surgically.", "[III, A]"),
    ("Technique and neck:", "IMRT or VMAT for all [I, A]; prophylactic nodal dose equivalent to 50 Gy; no neck dissection when PET-CT at 12 weeks is negative and nodes are of normal size [I, A].", ""),
], C_ESMO)

G_LO_ASCO = G("after:Practice_Guidelines", "Guideline: ASCO larynx preservation update 2018", [
    ("T1-T2:", "treat with the intent to preserve the larynx, by endoscopic resection or RT, with similar survival.", ""),
    ("T3-T4:", "organ-preserving surgery, chemoradiotherapy and RT alone all offer a chance of keeping the larynx without a survival cost; no preservation approach improves survival over total laryngectomy with adjuvant treatment.", ""),
    ("Best chance of keeping the larynx without surgery:", "concurrent chemoradiotherapy, more than RT alone or induction followed by RT, at the price of more acute toxicity and without better survival; cisplatin is the best-supported drug. RT alone suits patients who want to keep the larynx but cannot have surgery or chemoradiotherapy.", ""),
    ("Extensive T3, large T4a, or a larynx that already works poorly:", "total laryngectomy may give better survival and quality of life.", ""),
    ("Neck:", "elective treatment is not needed for most T1-2 N0 glottic cancers, but is for advanced glottic and all supraglottic cancers. N+ with a complete clinical and PET-CT response at 12 weeks or later needs no neck dissection.", ""),
    ("Function:", "baseline voice and swallowing assessment for every patient.", ""),
], "Forastiere AA, Ismaila N, Lewin JS, et al. J Clin Oncol 2018;36(11):1143-1169 "
   + PL("Use of Larynx-Preservation Strategies in the Treatment of Laryngeal Cancer: American Society of Clinical Oncology Clinical Practice Guideline Update", "Forastiere", 2018, pmid=29172863, doi="10.1200/JCO.2017.75.7385")
   + ". Updates the 2006 guideline listed below; no newer ASCO version was found. The journal page could not be opened, so the strength of each recommendation is not given here. Read: " + a(pmu(29172863), "PubMed abstract") + "; " + a(U_MDC, "recommendation texts on MDCalc"))

G_LO_FR = G("after:Practice_Guidelines", "Guideline: French SFRO 2025 update - larynx RT (abstract)", [
    ("Early stage:", "surgery or RT, chosen individually to balance tumour control and laryngeal function; moderate hypofractionation is proven in early glottic cancer only, and there is no formal reason to leave standard fractionation elsewhere.", ""),
    ("Advanced stage:", "concurrent chemoradiotherapy, or induction chemotherapy followed by chemoradiotherapy; total laryngectomy first, often with adjuvant treatment, when neither is feasible.", ""),
    ("Technique:", "examine cord mobility in the sitting position with the endoscope; allow for laryngeal movement with breathing and swallowing; daily volumetric image guidance.", ""),
], "Maury A, Bosset M, Coutte A, et al. Cancer Radiother 2025;29(7-8):104727 "
   + PL("Radiotherapy for laryngeal cancers: 2025 update", "Maury", 2025, pmid=40939264, doi="10.1016/j.canrad.2025.104727") + ". Only the abstract was read; no grades in it.")

G_LO_KR = G("after:Practice_Guidelines", "Guideline: Korean Society of Head and Neck Surgery 2025 - larynx", [
    ("Early glottic or supraglottic:", "surgery or RT as initial treatment (R1, R3).", "strong; low-quality evidence"),
    ("Locally advanced:", "larynx preservation by chemoradiotherapy or by larynx-preserving surgery can be used (R6A); total laryngectomy can also be the first treatment (R5).", "conditional; low-quality evidence"),
    ("After radical surgery:", "adjuvant RT or chemoradiotherapy can be considered (R13A, low quality); chemoradiotherapy should be considered with positive margins (R13B, high quality).", "conditional"),
    ("Neck N0:", "elective dissection not mandatory in T1-2 glottic (R7); levels II-III can be considered in T1-2 supraglottic (R8) and should be considered in T3-4 (R9).", "conditional; low-quality evidence"),
], "Jang JY, Kim GJ, Kim SY, et al. Clin Exp Otorhinolaryngol 2025;18(2):89-108 "
   + PL("Guidelines for the Treatment of Laryngeal Cancer from the Korean Society of Head and Neck Surgery", "Jang", 2025, doi="10.21053/ceo.2025.00009") + ". Read: " + a(U_KOR, "journal page"))

LO_CONS = HTML("after:Practice_Guidelines",
    "<h4>Other current documents</h4><ul>"
    "<li><b>International Delphi consensus 2025</b> on larynx preservation in laryngeal and hypopharyngeal cancer: 137 statements, covering T2-T3 and T4a indications, baseline function, comorbidity, older patients, salvage organ-preserving surgery, follow-up and rehabilitation. Ferrari M, et al. Lancet Oncol 2025;26(5):e264-e281 "
    + PL("International consensus on laryngeal preservation strategies in laryngeal and hypopharyngeal cancer", "Ferrari", 2025, pmid=40318658, doi="10.1016/S1470-2045(25)00020-8")
    + "; letter and reply in the September 2025 issue (" + a(pmu(40907519), "letter") + ", " + a(pmu(40907520), "reply") + "). Only the abstract could be read, so no statement is quoted.</li>"
    "<li><b>Spain, SEOM-TTCC 2025:</b> larynx-preserving surgery, concurrent chemoradiotherapy or induction TPF are the three options for locally advanced disease; concurrent chemoradiotherapy gives a higher chance of larynx preservation than RT alone or induction then RT (I, A) and is unsuitable for large T4a tumours or poor laryngeal function. Doses 70 Gy in 35 fractions or 65-66 Gy in 30 fractions (I, A). " + a(U_SEOM, "PMC full text") + "</li>"
    "<li><b>Japan 2022</b> (a 2025 edition with 63 questions exists, " + a(pmu(41124841), "abstract only") + "): TPF induction is a larynx-preserving option where total laryngectomy is indicated (weak recommendation, certainty B); chemoradiotherapy may be an option in T2 (weak, certainty C). " + a(U_JPN, "English summary, Hokkaido University") + "</li>"
    "<li><b>India:</b> consensus guideline for locoregional laryngeal cancer, update 2023 (Cancer Res Stat Treat 2024;7(Suppl 2):S59-S63, " + a("https://doi.org/10.4103/crst.crst_123_24", "doi:10.4103/crst.crst_123_24") + ", full text not opened); ICMR consensus document 2017: 66-70 Gy in 33-35 fractions with 50-54 Gy to uninvolved nodal regions (" + a(U_ICMR, "ICMR") + ").</li>"
    "<li><b>Germany, DEGRO statement 2026</b> on perioperative pembrolizumab: the decision for larynx preservation should not depend on the availability of immunotherapy; when resection would mean laryngectomy, primary chemoradiotherapy (or induction) should still be offered. " + a(U_DEGRO, "Strahlenther Onkol 2026;202:359-361") + "; trial data on " + hn("Neoadjuvant_Chemo", "Neoadjuvant chemotherapy") + ".</li>"
    "<li><b>NCCN Head and Neck Cancers</b> (link only): US guideline with algorithms for each laryngeal subsite and stage; it needs a free login. " + a(pmu(39938471), "NCCN Insights, version 2.2025") + "</li></ul>")

G_LO_CTV = G("after:Practice_Guidelines", "Contouring: international consensus for the primary (2018) and the nodes (2019) - larynx", [
    ("Primary tumour:", "two volumes, CTV-P1 for the high dose and CTV-P2 for the lower dose. In outline 5 mm and 10 mm around the GTV, edited for air and anatomical barriers; the full paper gives drawings for each subsite and T stage." + refs(R["GREG"]), ""),
    ("T1 glottic, N0:", "neck not irradiated.", ""),
    ("Other larynx, N0-1:", "levels II, III and IVa on both sides (IIb can be left out on a side without nodes).", ""),
    ("N2a-b:", "add Va-b on the involved side; N3: also Ib, VI and, for bulky upper level II disease, VIIb.", ""),
    ("Level VI:", "for transglottic or subglottic extension. Level Ib when the anterior part of level II is involved; IVb when IVa is involved.", ""),
    ("Involved nodes:", "5 mm around the node for the high-dose nodal volume.", ""),
], C_GREG + ", abstract read; margins as described in " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6614748/", "a comparison study") + ". " + C_BIAU)

SYNTH = HTML("after:Larynx_preservation",
    "<h4>How current guidelines place larynx preservation (T3 and T4a)</h4>"
    '<table class="wikitable"><tr><th>Guideline</th><th>T3, working larynx</th><th>T4a</th></tr>'
    "<tr><td>UK 2024</td><td>RT with or without chemotherapy (R)</td><td>Laryngectomy for most (R); chemoradiotherapy for selected low-volume disease with good function</td></tr>"
    "<tr><td>NICE NG36 (2016, 2026 wording)</td><td>Choice of chemoradiotherapy or surgery with adjuvant RT</td><td>Consider surgery with adjuvant RT, with or without chemotherapy</td></tr>"
    "<tr><td>German S3 2019</td><td>Surgery or chemoradiotherapy (A); induction selection possible (0)</td><td>Surgery when R0 is feasible (expert consensus)</td></tr>"
    "<tr><td>EHNS-ESMO-ESTRO 2020</td><td>Chemoradiotherapy, or induction TPF then RT [I, A]</td><td>Surgery first with massive cartilage invasion [III, A]</td></tr>"
    "<tr><td>ASCO 2018</td><td>Preservation options without survival cost</td><td>Laryngectomy may be better in large T4a or poor function</td></tr></table>"
    "<p>All of them make pre-treatment laryngeal function the deciding factor. The randomised comparisons with laryngectomy (VA and GETTEC larynx trials) used induction chemotherapy and RT. For concurrent chemoradiotherapy the only one is the small mixed-site Singapore trial (119 patients, about a third larynx), described in the text below.</p>"
    '<p class="src">Read at: ' + a(U_UK, "UK 2024") + "; " + a(U_NICE, "NICE NG36") + "; " + a(U_S3L, "German S3") + "; " + a(U_ESMO, "EHNS-ESMO-ESTRO") + "; " + a(pmu(29172863), "ASCO abstract") + "</p>")

# ================================================================== GLOTTIS
G_LG = G("after:Overview", "Guidelines: early glottic cancer (UK 2024, RCR, German S3 2019, Japan 2022, NICE)", [
    ("RT dose, T1-2 N0 (RCR):", "63 Gy in 28 fractions over 5.5 weeks (Grade B); 55 Gy in 20 fractions over 4 weeks (Grade C); 50 Gy in 16 fractions over 3 weeks, T1 only (Grade C). Primary site only, no elective nodal RT." + refs(R["SAP"], R["DIX"]), ""),
    ("Fractionation (UK):", "hypofractionated schedules, such as 55 Gy in 20 fractions, are regarded as superior to conventional fractionation. The RCR adds that T2 was under-represented in the evidence and that higher-risk T2 may be treated like advanced disease.", ""),
    ("Fractionation (Japan):", "2.25-2.5 Gy a day is an option for early glottic cancer.", "weak; certainty C"),
    ("RT or transoral laser surgery (UK):", "discuss both with every patient (R); aim for a single modality (R); do not choose transoral surgery if complete excision is in doubt (R)." + refs(R["OHA"], R["AAL"]), ""),
    ("T1a:", "laser surgery is cost-effective and favoured by NICE (UK: G; NICE: offer transoral laser microsurgery). RT is recommended when access is poor or the tumour lies posteriorly near the arytenoid (UK text).", ""),
    ("T1b-T2:", "NICE offers a choice of laser surgery or RT. UK: chemotherapy with RT may be considered for deeply invasive T2 with impaired mobility.", ""),
    ("German S3:", "surgery alone or RT alone for cT1-2 N0, with the same overall survival (7.6, 7.7); no elective neck dissection in stage I (7.8).", "EK"),
    ("Margins after laser surgery (UK):", "1 mm is taken as clear; further surgery for involved margins.", "(G)"),
], C_UK + ". " + C_RCR + ". " + C_S3L + ". " + C_NICE + ". Japan 2022: " + a(U_JPN, "English summary") + ". The Korean 2025 and French 2025 guidelines are on " + hn("Larynx/Overview", "Larynx overview") + ".")

G_ELS = G("after:Specific_Situations", "Consensus: European Laryngological Society 2025 - follow-up after early glottic cancer", [
    ("Scope:", "risk-adapted follow-up for T1-T2 N0, with separate schedules after surgery and after RT: endoscopy, imaging and thyroid function tests. Reached by discussion among experts, not by a formal Delphi process.", ""),
    ("Second-look microlaryngoscopy:", "indicated with a positive deep margin, more than one positive superficial margin, uncertain margins or poor healing; not before 3 months after treatment.", ""),
    ("After RT:", "tissue changes make endoscopy harder to read, which favours CT or MRI at least in T2; hypothyroidism is common (about 36% in the review cited, across head and neck RT) and should be screened for.", ""),
], "Wierzbicka M, Baidun A, Bertolin A, et al. Eur Arch Otorhinolaryngol 2025;282(9):4699-4710 "
   + PL("European Laryngological Society consensus statement on optimal monitoring schedules after treatment for early glottic cancer: a risk-stratification", "Wierzbicka", 2025, pmid=40759787, doi="10.1007/s00405-025-09609-0") + ". No grades. Read: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12423193/", "PMC full text"))

# ================================================================== SUPRAGLOTTIS
SU_ST = HTML("after:Staging",
    "<p><b>Update:</b> the nodal list below is from the 7th edition. The AJCC 8th edition (since 2018, still in force for the larynx) adds extranodal extension: clinically overt ENE is cN3b, stage IVB, whatever the node size. T3 is worded as invasion of the inner cortex, and T4a as invasion through the outer cortex, of the thyroid cartilage. Details, and the UICC 9th edition, are on "
    + hn("Larynx/Staging", "Larynx staging") + ".</p>"
    '<p class="src">Read at: ' + a(U_CAPL, "CAP larynx protocol 4.3 (AJCC 8)") + "; " + a(U_PDQ, "NCI PDQ laryngeal cancer") + "</p>")

G_LSU = G("after:Treatment", "Guidelines: supraglottic cancer (UK 2024, NICE, German S3 2019, ASCO 2018, SEOM-TTCC 2025, Korea 2025)", [
    ("T1-2, RT or transoral surgery:", "no good data show a difference in tumour control or function (UK). NICE offers a choice of the two; Korea the same (strong; low-quality evidence).", ""),
    ("Elective neck:", "both sides are usually treated, with little evidence for T1; a well-lateralised, low-volume tumour away from the epiglottis and pre-epiglottic space may have one side treated (UK). ASCO asks for elective neck treatment in all supraglottic cancers.", ""),
    ("Elective levels for RT:", "II, III and IVa on both sides for N0-1, with VI for transglottic or subglottic extension (2019 international consensus)." + refs(R["BIAU"]), ""),
    ("Transoral robotic surgery:", "safe and effective in supraglottic cancer, without prospective comparison with RT (SEOM-TTCC).", "IV, B"),
    ("pT3 pN0 after surgery:", "RT may be left out with margins over 5 mm and at least 10 negative nodes on each side (German S3, 7.36).", "EK"),
    ("T3-T4a:", "see the larynx preservation table on " + hn("Larynx/Overview", "Larynx overview") + ".", ""),
], C_UK + ". " + C_NICE + ". " + C_S3L + ". " + a(U_KOR, "Korean guideline 2025") + "; " + a(U_SEOM, "SEOM-TTCC 2025") + "; " + a(pmu(29172863), "ASCO 2018 abstract"))

# ================================================================== SUBGLOTTIS
SB = HTML("after:Overview",
    "<h4>Subglottis in current staging and guidelines</h4><ul>"
    "<li><b>T3 differs between systems:</b> AJCC 8th edition - cord fixation and/or invasion of the paraglottic space and/or inner cortex of the thyroid cartilage; UICC 8th and 9th editions - cord fixation only. State the system used.</li>"
    "<li><b>Prognosis:</b> worse than for glottic or supraglottic tumours of the same stage (German S3 2019, statement 7.5, expert consensus). None of the guidelines summarised in this section gives a separate treatment pathway, and no randomised trial exists.</li>"
    "<li><b>Nodal volumes:</b> level VI (anterior compartment) is added to II, III and IVa on both sides when there is subglottic extension (2019 international consensus).</li>"
    "<li><b>Surgery:</b> advanced tumours that involve the subglottis have a clearly higher risk of thyroid gland invasion, which bears on whether the gland is removed (UK 2024).</li></ul>"
    '<p class="src">Read at: ' + a(U_CAPL, "CAP larynx protocol 4.3 (AJCC 8)") + "; " + a(U_NDL, "NHS England larynx sheet, TNM 9") + "; " + a(U_S3L, "German S3") + "; " + a(U_BIAU, "Biau 2019") + "; " + a(U_UK, "UK 2024") + "</p>")

# ================================================================== HYPOPHARYNX
NODES8 = ('<table class="wikitable"><tr><th></th><th>Clinical (cN)</th><th>Pathological (pN)</th></tr>'
    "<tr><td>N1</td><td>One ipsilateral node, 3 cm or less, no ENE</td><td>Same</td></tr>"
    "<tr><td>N2a</td><td>One ipsilateral node, over 3 to 6 cm, no ENE</td><td>Same, <i>or</i> one ipsilateral node 3 cm or less with ENE</td></tr>"
    "<tr><td>N2b</td><td>Several ipsilateral nodes, none over 6 cm, no ENE</td><td>Same</td></tr>"
    "<tr><td>N2c</td><td>Bilateral or contralateral nodes, none over 6 cm, no ENE</td><td>Same</td></tr>"
    "<tr><td>N3a</td><td>A node over 6 cm, no ENE</td><td>Same</td></tr>"
    "<tr><td>N3b</td><td>Any node with clinically overt ENE (skin, deep fixation, or nerve signs)</td><td>One ipsilateral node over 3 cm with ENE; several nodes, any with ENE; or one contralateral node of any size with ENE</td></tr></table>")

HYST = HTML("after:Staging",
    "<h4>Staging in force for the hypopharynx (December 2026)</h4>"
    "<p>The text here is the 7th edition. <b>AJCC 8th edition</b> applies since 2018 and has not been replaced; the <b>UICC 9th edition</b> (from 1 January 2026) keeps the same categories and stage groups but accepts unequivocal ENE on imaging for cN3, see " + hn("Larynx/Staging", "Larynx staging") + ".</p><ul>"
    "<li><b>T3:</b> larger than 4 cm, or fixation of the hemilarynx, or extension to oesophageal <i>mucosa</i>. <b>T4a:</b> thyroid or cricoid cartilage, hyoid, thyroid gland, oesophageal <i>muscle</i>, or central compartment soft tissue. <b>T4b:</b> prevertebral fascia, carotid encasement or mediastinum.</li>"
    "<li><b>Nodes</b> now depend on extranodal extension:</li></ul>" + NODES8 +
    "<p>Stage groups: I T1 N0; II T2 N0; III T3 N0 or T1-3 N1; IVA T4a N0-1 or T1-4a N2; IVB T4b or any N3; IVC M1.</p>"
    '<p class="src">Read at: ' + a(U_CAPH, "CAP protocol for HPV-independent oropharynx and hypopharynx (AJCC 8), April 2026") + "; " + a(U_PDQ, "NCI PDQ (same N categories and groups)") + "; " + a(U_AJCC26, "AJCC current staging systems 2026") + "; " + a(U_NDP, "NHS England pharynx sheet, TNM 9") + "; " + a(U_UICC, "Brierley 2026 (UICC)") + "</p>")

HYHO = E("Number of positive nodes (USA, National Cancer Database)", "node number vs TNM nodal categories in operated hypopharyngeal and laryngeal cancer", [
    "Registry study, 8351 patients: HR for death 1.19 per positive node (95% CI 1.16-1.23) and 1.34 (1.13-1.59) for ENE; node size and side added nothing once number was known. Full entry on " + hn("Larynx/Staging", "Larynx staging") + sp(PL("Association of Quantitative Metastatic Lymph Node Burden With Survival in Hypopharyngeal and Laryngeal Cancer", "Ho", 2018, pmid=29192305)),
], read=[("PubMed abstract", pmu(29192305))], tags=[REG, ABS])

G_HYN = G("after:Nodal_Drainage", "Guidelines: nodal volumes for the hypopharynx (international consensus 2019; UK 2024)", [
    ("N0:", "levels II, III and IVa on both sides (IIb can be left out on a side without nodes)." + refs(R["BIAU"]), ""),
    ("Add VIIa (retropharyngeal):", "for posterior pharyngeal wall tumours when N0, and on the involved side from N1 upward.", ""),
    ("Add VI:", "for tumours of the piriform apex or postcricoid area, or with oesophageal extension.", ""),
    ("N1 to N2b:", "involved side Ib, II, III, IVa, Va-b and VIIa, with VIIb for bulky upper level II nodes; N3 adds VI and VIIb.", ""),
    ("One side only:", "suggested only for small tumours of the lateral wall of the piriform sinus.", ""),
    ("UK - levels:", "II-IV when N0 (R), II-V when N+ (R); prophylactic retropharyngeal RT is described as effective.", "(R)"),
    ("UK - both sides:", "midline, postcricoid, medial piriform wall or posterior wall tumours.", "(R)"),
], C_BIAU + ". " + C_UK)

G_HYS3 = G("after:Treatment", "Guideline: German S3 oropharynx and hypopharynx, 2024 - hypopharynx", [
    ("T1-2 N0:", "resection (with adjuvant treatment if needed) or primary RT-based treatment (8.52).", "A"),
    ("RT for stage I-II:", "RT alone; chemoradiotherapy may be offered for larger T2 (8.53).", "EC"),
    ("T3, any N:", "resection with or without adjuvant RT or chemoradiotherapy, or primary RT or chemoradiotherapy; registry data show no significant survival difference (8.61, 8.62).", "B"),
    ("Total laryngectomy would be needed:", "induction chemotherapy, then RT or chemoradiotherapy after at least partial regression and resection otherwise, is an additional option (8.63; repeated as 8.76 with grade A)." + refs(R["24891"]), "B"),
    ("T4a:", "surgery when R0 seems possible, with chemoradiotherapy or induction as alternatives that carry more local recurrence (8.65, EC); chemoradiotherapy when R0 is unlikely (8.66, grade A).", ""),
    ("Stage III-IVB without surgery:", "chemoradiotherapy (8.69, EC), cisplatin-based (8.71, grade A)." + refs(R["MACH"]), ""),
    ("Dose:", "70 Gy in 2 Gy fractions, or equivalent, to tumour and involved nodes; uninvolved levels 45-54 Gy (1.5-2 Gy per fraction); IMRT (8.73-8.75).", "EC"),
    ("Postoperative RT:", "for pT3-4, pN2-3, margins under 5 mm, perineural or vascular invasion, or ENE (8.78); with cisplatin for margins under 5 mm or ENE (8.79); start within 6 weeks (8.84).", "EC"),
], C_S3O)

G_HYUK = G("after:Treatment", "Guideline: UK National Multidisciplinary Guidelines, 6th edition, 2024 - hypopharynx", [
    ("Early stage:", "single-modality treatment, with all workable options offered; most UK patients have RT.", "(R)"),
    ("Dose:", "UK practice is mainly 70 Gy in 35 fractions over 7 weeks or 65 Gy in 30 fractions over 6 weeks, by IMRT or VMAT." + refs(R["ESMO"]), ""),
    ("Locally advanced:", "primary chemoradiotherapy or RT, or surgery followed by RT or chemoradiotherapy.", "(R)"),
    ("T4a:", "pharyngolaryngectomy is generally recommended; extensive invasion and poor laryngeal function predict poor function after chemoradiotherapy.", ""),
    ("Over 70:", "RT alone is generally used, because the benefit of chemotherapy falls with age.", ""),
    ("Induction chemotherapy:", "not recommended by this guideline - in contrast with the German, European, French and Japanese documents, which keep it as a larynx-preserving option.", ""),
    ("After surgery:", "consider RT with adverse features (G), 60-66 Gy in 30-33 fractions, within 6-7 weeks; add chemotherapy for positive margins or extracapsular spread (R).", ""),
], C_UK)

G_HYFR = G("after:Treatment", "Guideline: French SFRO 2025 update - hypopharynx RT (abstract)", [
    ("T1-2:", "RT alone, or surgery followed by RT when the risk of recurrence is high.", ""),
    ("T2-3 needing total pharyngolaryngectomy, or large nodes:", "chemoradiotherapy, or induction followed by RT alone. T4: surgery must be proposed.", ""),
    ("Curative schedules:", "70 Gy in 35 fractions; 69.96 Gy in 33 fractions; 66 Gy in 30 fractions. More than 2 Gy per fraction only without chemotherapy, because of possible laryngeal toxicity.", ""),
    ("Elective dose:", "50-56 Gy with the 35-fraction schedule, 52.8-54 Gy with 33 fractions, 54 Gy with 30 fractions.", ""),
    ("Postoperative:", "tumour bed 57.6-60 Gy after complete resection and 60-66 Gy after R1; nodal areas 50-66 Gy depending on extracapsular spread.", ""),
], "Bocha D, Biau J, Coutte A, et al. Cancer Radiother 2025;29(7-8):104755 "
   + PL("Radiotherapy for hypopharynx cancers: 2025 update", "Bocha", 2025, pmid=41092502, doi="10.1016/j.canrad.2025.104755") + ". Only the abstract was read; no grades in it.")

HY_OTH = HTML("after:Treatment",
    "<h4>Other current guidance on the hypopharynx</h4><ul>"
    "<li><b>NICE NG36:</b> offer larynx-preserving treatment for locally advanced disease if RT-based treatment is suitable and there is no tumour-related dysphagia needing a feeding tube, no compromised airway and no recurrent aspiration pneumonia; RT is given with induction chemotherapy, concurrent chemotherapy or both. Surgery with adjuvant RT if chemotherapy is unsuitable. " + a(U_NICE, "NICE") + "</li>"
    "<li><b>EHNS-ESMO-ESTRO 2020:</b> induction TPF then RT is a validated option for larynx preservation [I, A]; the box is on " + hn("Larynx/Overview", "Larynx overview") + ".</li>"
    "<li><b>Japan 2022:</b> definitive RT or larynx-preserving surgery for early disease (strong recommendation, certainty C); transoral resection is useful in selected cases (weak, certainty C, 9 of 16 votes). " + a(U_JPN, "English summary") + "</li>"
    "<li><b>DEGRO 2026:</b> hypopharyngeal tumours were few in KEYNOTE-689; perioperative pembrolizumab could be considered because of the poor prognosis, but where larynx preservation is feasible (cT1-3 N0-2) definitive chemoradiotherapy or induction followed by RT should be considered instead. " + a(U_DEGRO, "Statement") + "</li>"
    "<li><b>China:</b> no consensus paper in English was found; a 2025 review by Fang and Wang on individualised larynx-preserving treatment of hypopharyngeal cancer is in Chinese without an abstract (" + a(pmu(41167737), "PubMed") + "). <b>India:</b> consensus update 2023, " + a("https://doi.org/10.4103/crst.crst_121_24", "doi:10.4103/crst.crst_121_24") + ", not opened.</li>"
    "<li><b>Contouring of the primary:</b> " + C_GREG + " has separate drawings for each hypopharyngeal T stage (CTV-P1 and CTV-P2, about 5 mm and 10 mm around the GTV, edited for anatomy).</li></ul>")

# ================================================================== OROPHARYNX: staging
OPV9 = HTML("after:Staging",
    "<h4>HPV-associated oropharynx: AJCC Version 9 and UICC 9th edition, in force from 1 January 2026</h4>"
    "<p>The text here is the 7th edition. For cases diagnosed from 1 January 2026, Version 9 replaces the 8th edition for HPV-associated tumours. The T categories are unchanged and T4 is not split. What is new is extranodal extension (ENE): it raises N1 and N2 by one category.</p>"
    '<table class="wikitable"><tr><th></th><th>Clinical, 8th edition</th><th>Clinical, Version 9</th><th>Pathological, 8th edition</th><th>Pathological, Version 9</th></tr>'
    "<tr><td>N1</td><td>Ipsilateral, 6 cm or less</td><td>Same, no ENE</td><td>1-4 nodes</td><td>N1a: 1 node, no ENE; N1b: 2-4 nodes, no ENE</td></tr>"
    "<tr><td>N2</td><td>Bilateral or contralateral, 6 cm or less</td><td>Same, no ENE; <i>or</i> ipsilateral with ENE</td><td>More than 4 nodes</td><td>1-4 nodes with ENE; or more than 4 nodes, no ENE</td></tr>"
    "<tr><td>N3</td><td>Over 6 cm</td><td>Over 6 cm; <i>or</i> bilateral or contralateral with ENE</td><td>-</td><td>More than 4 nodes with ENE</td></tr>"
    "<tr><td>Stage I</td><td>T1-2 N0-1</td><td>T0-2 N0-1</td><td>T0-2 N0-1</td><td>T0-2 N0-1</td></tr>"
    "<tr><td>Stage II</td><td>T1-2 N2; T3 N0-2</td><td>T0-2 N2; T3 N0-2</td><td>T0-2 N2; T3-4 N0-1</td><td>T0-2 N2-3; T3 N0-2</td></tr>"
    "<tr><td>Stage III</td><td>T4 any N; any T N3</td><td>T4 any N; any T N3</td><td>T3-4 N2</td><td>T3 N3; T4 any N</td></tr>"
    "<tr><td>Stage IV</td><td>M1</td><td>M1</td><td>M1</td><td>M1</td></tr></table><ul>"
    "<li><b>Clinical ENE</b> counts if clearly present on examination or <i>unequivocal</i> on imaging: tumour through the capsule into fat or adjacent tissue, or a coalescent mass of two or more nodes. When in doubt, it is not ENE. <b>pENE</b> must be definite.</li>"
    "<li>The name changed from p16-positive to HPV-associated, so other HPV tests are accepted beside p16.</li>"
    "<li>CT or MRI often misses ENE (sensitivity 44.5% in the HNCIG series below), and a stage in Version 9 cannot be compared with the same stage in the 8th edition: worse stage I cases have moved up.</li>"
    "<li>The UICC authors state that a change of stage group does not mean that treatment can be reduced or should be increased.</li>"
    "<li>Trials and guidelines published so far (UK 2024, German S3 2024, ASTRO 2024) use the 8th edition or the 7th.</li></ul>"
    '<p class="src">Read at: ' + "; ".join([
        a(U_AJCCB, "AJCC announcement, December 2025"), a(U_AJCCX, "AJCC expert panel slides"), a(U_CAPO, "CAP protocol for HPV-associated oropharynx, June 2026"),
        a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13317659/", "Ho 2025 (table of 7th, 8th and Version 9)"), a(U_RSNA, "Rai 2026, Radiol Imaging Cancer"),
        a(U_NDP, "NHS England pharynx sheet, TNM 9"), a(U_UICC, "Brierley 2026 (UICC)"), a("https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets/pharynx", "TNM 8 sheet (clinical groups)")])
    + ". The AJCC Version 9 protocol itself is sold and was not read.</p>")

OPNEG = HTML("after:Staging",
    "<h4>HPV-independent (p16-negative) oropharynx: AJCC 8th edition, still in force</h4>" + NODES8 +
    "<p>T categories and stage groups are as in the 7th edition below (IVB is T4b or any N3). The UICC 9th edition keeps them and accepts unequivocal ENE on imaging for cN3; AJCC has no Version 9 for this group.</p>"
    '<p class="src">Read at: ' + a(U_CAPH, "CAP protocol for HPV-independent oropharynx and hypopharynx (AJCC 8), April 2026") + "; " + a(U_AJCC26, "AJCC current staging systems 2026") + "; " + a(U_UICC, "Brierley 2026 (UICC)") + "; " + a(U_PDQ, "NCI PDQ (same clinical N categories)") + "</p>")

ICONS = E("ICON-S (Europe and North America)", "derivation of the 8th edition clinical stage for HPV-positive oropharyngeal cancer", [
    "Seven centres, 1907 patients with non-metastatic HPV-positive disease (661 training, 1246 validation). Endpoint: 5-year overall survival.",
    "O'Sullivan B, Huang SH, Su J, et al. Lancet Oncol 2016;17(4):440-451" + sp(PL("Development and validation of a staging system for HPV-related oropharyngeal cancer by the International Collaboration on Oropharyngeal cancer Network for Staging (ICON-S): a multicentre cohort study", "O'Sullivan", 2016, pmid=26936027, doi="10.1016/S1470-2045(15)00560-4")),
    "7th edition stages I, II, III and IVA did not separate survival (88%, 82%, 84%, 81%; p=0.25); IVB was worse (60%).",
    "New groups: I T1-2 N0-1; II T1-2 N2 or T3 N0-2; III T4 or N3; IV reserved for M1. T4a and T4b were merged.",
], read=[("PubMed abstract", pmu(26936027))], tags=[RETRO, ABS])

ICONN = E("ICON-N (international)", "imaging-detected ENE added to the 8th edition cN - basis of the Version 9 clinical N", [
    "Four centres, 2053 patients (1898 node-positive; ENE on imaging in 710, 37.4%); validation in 451 patients from Montreal. Median follow-up 5.1 years. Endpoint: overall survival.",
    "Huang SH, Su J, Koyfman SA, et al. JAMA Otolaryngol Head Neck Surg 2025;151(7):655-664" + sp(PL("A Proposal for HPV-Associated Oropharyngeal Carcinoma in the Ninth Edition Clinical TNM Classification", "Huang", 2025, pmid=40338536, doi="10.1001/jamaoto.2025.0848")),
    "ENE on imaging was the strongest nodal factor: adjusted HR for death 2.43 (95% CI 1.96-3.03), validation 2.04 (1.28-3.23).",
    "Conclusion: moving ENE-positive cases up one N category separated disease-free and overall survival better than the 8th edition.",
], read=[("PubMed abstract", pmu(40338536)), ("UICC summary", U_UICC)], tags=[RETRO, ABS])

HO25 = E("AJCC Version 9 pathological stage (USA, National Cancer Database)", "node number and pathological ENE - basis of the Version 9 pN", [
    "14 447 patients operated 2010-2019 at 984 hospitals (derivation 7768, validation 6679); pathological ENE in 31.5%. Median follow-up 52.4 months.",
    "Ho AS, Huang SH, O'Sullivan B, et al. Lancet Oncol 2025;26(8):1113-1122" + sp(PL("Derivation and validation of the AJCC9V pathological stage classification for HPV-positive oropharyngeal carcinoma: a multicentre registry analysis", "Ho", 2025, pmid=40645195, doi="10.1016/S1470-2045(25)00281-5")) + "; correction " + a(pmu(40907524), "2025;26(9):e465") + " (text not read).",
    "Mortality HR 1.20 (95% CI 1.11-1.29) per positive node up to about 4; ENE HR 1.47 (1.30-1.65). Minor vs major ENE made no significant difference.",
    "5-year overall survival by Version 9 stage: I 92.3%, II 85.2%, III 71.3%. By node group: N1a 93.0%, N1b 89.3%, N2 86.7%, N3 75.2%.",
    "Stage I fell from 81% of patients (8th edition) to 55%. Consistency, prediction and balance were better than in the 8th edition; separation between stages was not.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13317659/")], tags=[REG])

LV26 = E("Version 9 in RT-treated patients (China)", "clinical Version 9 vs 8th edition in a cohort from a region with less HPV-related disease", [
    "One centre, 191 patients, RT or chemoradiotherapy 2011-2022; ENE on imaging in 34.6%. Median follow-up 44.0 months.",
    "Lv W, Zhang D, Zhu L, et al. Clin Transl Radiat Oncol 2026;59:101181" + sp(PL("Validation of the 9th edition cTNM classification for HPV-positive oropharyngeal carcinoma in a non-endemic Chinese cohort", "Lv", 2026, pmid=42112247, doi="10.1016/j.ctro.2026.101181")),
    "3-year progression-free survival 70.8% with ENE vs 96.8% without (p&lt;0.001); multivariable HR 6.67 (95% CI 2.36-18.84).",
    "21.9% of stage I moved to II and 29.3% of stage II to III. 3-year overall survival by Version 9 stage I / II / III: 97.1% / 96.8% / 82.6%; I vs II not different (p=0.56).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13157015/")], tags=[RETRO])

IENE = E("HNCIG real-world study of ENE on imaging (9 countries)", "accuracy of routine imaging for ENE in p16-positive oropharyngeal cancer", [
    "Retrospective, 13 hospitals, 821 consecutive patients (638 analysed), surgery or chemoradiotherapy 1999-2020.",
    "Mehanna H, Abou-Foul AK, Henson C, et al. Int J Radiat Oncol Biol Phys 2025;123(2):432-441" + sp(PL("Accuracy and Prognosis of Extranodal Extension on Radiologic Imaging in Human Papillomavirus-Mediated Oropharyngeal Cancer: A Head and Neck Cancer International Group (HNCIG) Real-world Study", "Mehanna", 2025, pmid=40286939, doi="10.1016/j.ijrobp.2025.04.003")),
    "Against pathology: sensitivity 44.5% (95% CI 37.8-51.4), specificity 87.6% (84.1-90.6). With both CT and MRI: 84.6% and 94.5%.",
    "ENE on imaging was not an independent predictor of overall survival, adjusted HR 1.50 (0.97-2.32; p=0.071), and two proposed TNM changes gave no large improvement.",
    "Conclusion: be cautious about treatment decisions based on imaging ENE until criteria are validated. This contrasts with ICON-N, where neuroradiologists re-read all scans.",
], read=[("PubMed abstract", pmu(40286939))], tags=[RETRO, ABS])

EPIC = E("HNCIG-EPIC-OPC (Europe and Canada)", "p16 and HPV test results that disagree", [
    "Individual patient data from 13 cohorts, 7654 patients; 3805 p16-positive, of whom 415 (10.9%) were HPV-negative.",
    "Mehanna H, Taberna M, von Buchwald C, et al. Lancet Oncol 2023;24(3):239-251" + sp(PL("Prognostic implications of p16 and HPV discordance in oropharyngeal cancer (HNCIG-EPIC-OPC): a multicentre, multinational, individual patient data analysis", "Mehanna", 2023, pmid=36796393, doi="10.1016/S1470-2045(23)00013-X")),
    "5-year overall survival: p16+/HPV+ 81.1%; p16+/HPV- 54.7%; p16-/HPV+ 53.2%; p16-/HPV- 40.4%.",
    "Discordance was commonest where few cancers are HPV-related, and outside the tonsil and tongue base (29.7% vs 9.0%).",
    "Conclusion: test for HPV beside p16 in trials, and wherever the result might change care.",
], read=[("PubMed abstract", pmu(36796393))], tags=[META, ABS])

NEG8 = E("HPV-negative oropharynx, 8th edition cN (Toronto)", "clinical vs radiological ENE", [
    "One centre, 361 patients treated with IMRT 2005-2016 (264 node-positive). Median follow-up 5.4 years.",
    "Pilar A, Yu E, Su J, et al. Oral Oncol 2021;114:105167" + sp(PL("Prognostic value of clinical and radiologic extranodal extension and their role in the 8th edition TNM cN classification for HPV-negative oropharyngeal carcinoma", "Pilar", 2021, pmid=33508706, doi="10.1016/j.oraloncology.2020.105167")),
    "3-year disease-free survival: clinical ENE 23% vs 45% without (adjusted HR 1.68, p=0.008); radiological ENE 29% vs 45% (1.44, p=0.037).",
    "Conclusion: the 8th edition predicted better than the 7th. The authors proposed raising radiological ENE by one N category, whereas UICC 9 now takes unequivocal ENE on imaging straight to cN3.",
], read=[("PubMed abstract", pmu(33508706)), ("UICC summary", U_UICC)], tags=[RETRO, ABS])

G_CAPT = G("after:Staging", "Guideline: College of American Pathologists HPV testing, 2025 update", [
    ("Oropharynx, tissue:", "test by p16 immunohistochemistry; add an HPV-specific test in set situations, for example equivocal p16 (50-70% staining, or extensive but weak).", ""),
    ("Extra HPV-specific testing:", "at the discretion of the pathologist or treating clinician.", ""),
    ("Fine-needle aspirates of nodes:", "test them, with an HPV-specific method.", ""),
    ("Larynx, hypopharynx, oral cavity:", "no routine HPV testing for prognosis.", ""),
], "Lewis JS, Beadle B, Bishop JA, et al. Arch Pathol Lab Med 2025;149(6):e115-e150 "
   + PL("Human Papillomavirus Testing in Head and Neck Carcinomas: Guideline Update", "Lewis", 2025, pmid=40126379, doi="10.5858/arpa.2024-0388-CP")
   + " (7 strong and 4 conditional recommendations, 5 good practice statements; the strength of each was not seen). ASCO endorsed the first version in 2018 (" + a(pmu(30188786), "Fakhry 2018") + "); no ASCO endorsement of the update was found. Read: " + a(U_CAPT, "Faquin 2025, Head Neck Pathol 19:115, summary by the panel"))

# ================================================================== OROPHARYNX: treatment guidelines
P = "after:Radiation_+_Concurrent_Chemo_Options"
G_OPUK = G(P, "Guideline: UK National Multidisciplinary Guidelines, 6th edition, 2024 - oropharynx RT, with RCR doses", [
    ("Dose and technique:", "equivalent to 70 Gy (R), typically 65-66 Gy in 30 fractions; IMRT with 5 + 5 mm margins (G)." + refs(R["GREG"]), ""),
    ("RCR schedules with chemotherapy:", "70 Gy in 35 fractions (Grade B); 70 Gy in 33 fractions for oropharynx or 65-66 Gy in 30 fractions (Grade C).", ""),
    ("Advanced disease (T3-4 or N2+):", "RT with platinum-based chemotherapy in suitable patients; cetuximab is inferior to cisplatin." + refs(R["MACHS"], R["1016"], R["DEESC"]), "(G)"),
    ("Early disease:", "add chemotherapy to RT for more than one node, or a node of 3 cm or more, whatever the p16 status.", ""),
    ("After surgery:", "RT for close margins or several nodes (R), 60 Gy in 30 fractions, up to 66 Gy in 33 fractions to high-risk volumes; with chemotherapy under the age of 70 for positive margins or ENE (R)." + refs(R["BERN"]), ""),
    ("De-escalation:", "changing adjuvant treatment because of HPV status belongs in a trial. NICE NG36: do not offer de-intensified curative treatment for HPV-positive cancer outside trials.", ""),
], C_UK + ". " + C_RCR + ". " + C_NICE)

G_OPS3 = G(P, "Guideline: German S3 oropharynx and hypopharynx, 2024 - oropharynx RT", [
    ("T1 N0, any p16:", "RT alone if treated without surgery (8.12).", "B"),
    ("p16-positive stage I with N1 (more than one node), and stage II:", "chemoradiotherapy (8.13).", "B"),
    ("p16-positive stage III; p16-negative stage III-IVB:", "chemoradiotherapy (8.33); better control and survival than RT alone (8.34)." + refs(R["MACH"]), "A"),
    ("Drug:", "cisplatin (8.35, grade A for p16-positive; EC for p16-negative). If not possible: carboplatin with 5-FU, mitomycin C with 5-FU, a taxane, or cetuximab for p16-positive disease (8.37, EC).", ""),
    ("Cetuximab:", "should not be used when cisplatin can be given (8.38)." + refs(R["1016"], R["DEESC"], R["TROG"]), "A"),
    ("Dose:", "70 Gy in 2 Gy fractions, or equivalent (8.17, 8.39); uninvolved levels 45-54 Gy (8.40); 50-60 Gy by risk in p16-negative disease (8.41).", "EC"),
    ("De-escalation of dose:", "in clinical trials only (8.11, 8.32).", "B"),
    ("Induction or adjuvant drug treatment:", "in clinical trials only (8.28).", "EC"),
    ("After surgery, p16-positive stage I-II:", "adjuvant treatment for margins under 5 mm, one node over 3 cm, more than one node, or ENE (8.21); involved levels 54-60 Gy, with ENE 66 Gy (8.25); start within 6 weeks (8.20).", "EC"),
    ("PET-CT 12 weeks after chemoradiotherapy, node-positive:", "before any neck dissection, which can be left out if the PET-CT is negative (7.14-7.16)." + refs(R["PETN"]), "B"),
], C_S3O)

OP_OTH = HTML(P,
    "<h4>ASTRO, NCCN and other guidelines on RT for the oropharynx</h4><ul>"
    "<li><b>ASTRO 2024, HPV-positive disease</b> (link only): graded advice on when to give definitive and postoperative RT, when to add systemic treatment, dose, volumes, normal tissues and follow-up; it does not weigh surgery against RT. Margalit DN, et al. Pract Radiat Oncol 2024;14(5):398-425 "
    + PL("Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline", "Margalit", 2024, pmid=39078350, doi="10.1016/j.prro.2024.05.007") + "</li>"
    "<li><b>ASTRO 2017, all oropharyngeal cancer</b> (link only): the older evidence-based guideline, still the ASTRO reference for HPV-negative disease. Sher DJ, et al. Pract Radiat Oncol 2017;7(4):246-253 "
    + PL("Radiation therapy for oropharyngeal squamous cell carcinoma: Executive summary of an ASTRO Evidence-Based Clinical Practice Guideline", "Sher", 2017, pmid=28428019, doi="10.1016/j.prro.2017.02.002") + "</li>"
    "<li><b>NCCN Head and Neck Cancers</b> (link only): US pathways, with separate ones for p16-positive and p16-negative oropharynx. " + a(pmu(39938471), "NCCN Insights, version 2.2025") + "</li>"
    "<li><b>EHNS-ESMO-ESTRO 2020:</b> treat HPV-positive disease in the same way as HPV-negative [I, A]; de-escalation is investigational. Pan-Asian adaptation: agreed. " + a(U_ESMO, "2020 guideline") + "; " + a(U_PANA, "Pan-Asian") + "</li>"
    "<li><b>Spain, SEOM-TTCC 2025:</b> T3-4, one node over 3 cm, several nodes or ENE - chemoradiotherapy rather than surgery (IIC); cisplatin 100 mg/m2 every 3 weeks is the standard; it stages with the 8th edition but bases treatment on the 7th. " + a(U_SEOM, "PMC full text") + "</li>"
    "<li><b>Japan 2022:</b> do not reduce the dose for HPV-associated cancer (weak, certainty C); concurrent cisplatin stays the standard drug (strong, certainty A). " + a(U_JPN, "English summary") + "</li>"
    "<li><b>France, SFRO 2025:</b> update on external RT, brachytherapy, systemic treatment and target volumes. Gregoire V, et al. Cancer Radiother 2025;29(7-8):104776 "
    + PL("Management of oropharyngeal squamous cell carcinoma: 2025 update", "Gregoire", 2025, pmid=41273887, doi="10.1016/j.canrad.2025.104776") + " (abstract only, no figures in it)</li>"
    "<li><b>Germany, DEGRO 2026:</b> locally advanced HPV-positive cancer should not receive perioperative immunotherapy; weak recommendation in HPV-negative disease. " + a(U_DEGRO, "Statement") + "; data on " + hn("Neoadjuvant_Chemo", "Neoadjuvant chemotherapy") + ".</li></ul>")

G_OPS = G("after:Surgery_vs_RT", "Guidelines: surgery or RT for the oropharynx (UK 2024, German S3 2024, NICE, ASCO 2019)", [
    ("UK, T1-2 N0-1:", "tell patients about both options (R); every team should be able to offer both (R). Consider the non-surgical route if surgery would probably be followed by chemoradiotherapy, above all in HPV-related disease (G). Consider transoral surgery first when R0 is likely (R). Open surgery is not recommended (G).", ""),
    ("German S3, stage I-II, p16-positive or p16-negative:", "surgery (with adjuvant treatment if needed) or primary RT or chemoradiotherapy (8.7, 8.8); no significant difference in survival or control for p16-positive disease (8.6)." + refs(R["ORAT"]), "B"),
    ("German S3, p16-positive stage III; p16-negative III-IVB:", "surgery with adjuvant treatment if R0 and good function are likely, otherwise chemoradiotherapy (8.30). This rests on registry data and is not shared by the UK, Spanish or European documents, which treat most advanced tumours without surgery.", "B"),
    ("NICE, T1-2 N0:", "a choice of transoral resection or primary RT.", ""),
    ("ASCO 2019:", "offer non-surgical treatment for node-positive disease with unequivocal ENE, or carotid or cranial nerve involvement (5.1).", "moderate; intermediate evidence"),
    ("ASCO 2019, if operated:", "ipsilateral levels II-IV with at least 18 nodes for a lateralised tumour (4.1); both sides if the tumour reaches the midline tongue base or palate, or the posterior wall, unless bilateral RT is planned (4.3).", "moderate; intermediate evidence"),
], C_UK + ". " + C_S3O + ". " + C_NICE + ". ASCO: Koyfman SA, et al. J Clin Oncol 2019;37(20):1753-1774 "
   + PL("Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO Clinical Practice Guideline", "Koyfman", 2019, pmid=30811281, doi="10.1200/JCO.18.01921") + ", read: " + a(U_ASCON, "PMC"))

OP_SURG = HTML("after:Surgery_vs_RT",
    "<ul><li><b>ACR Appropriateness Criteria 2016</b>, resectable oropharyngeal cancer (7th edition): T1-2 N0 surgery or RT without chemotherapy; T1-2 N1-2a RT, chemoradiotherapy or transoral surgery; T1-2 N2b-3 chemoradiotherapy or transoral surgery; T3-4 chemoradiotherapy preferred. Beitler JJ, et al. Head Neck 2016;38(9):1299-1309 "
    + PL("ACR Appropriateness Criteria(R) Locoregional therapy for resectable oropharyngeal squamous cell carcinomas", "Beitler", 2016, pmid=27330003, doi="10.1002/hed.24447") + " (abstract)</li>"
    "<li><b>European consensus on transoral robotic surgery 2026:</b> 22 experts, 38 of 41 statements agreed; suited to small, accessible oropharyngeal and supraglottic tumours with good exposure. Lechien JR, et al. Oral Oncol 2026;173:107826 "
    + PL("European surgical guidelines: transoral robotic surgery for head and neck cancers", "Lechien", 2026, pmid=41455326, doi="10.1016/j.oraloncology.2025.107826") + " (abstract)</li></ul>")

G_OPN = G("after:Contralateral_Neck", "Guidelines: nodal volumes and the contralateral neck (international consensus 2019; UK 2024)", [
    ("N0-1 (one node, levels II-IV):", "II, III and IVa on both sides; Ib when the tumour extends into the oral cavity or the anterior part of level II is involved." + refs(R["BIAU"]), ""),
    ("N2a-b:", "involved side Ib, II, III, IVa, Va-b and VIIa, with VIIb for bulky upper level II nodes. Other side II, III, IVa.", ""),
    ("Level VIIa on both sides:", "for posterior pharyngeal wall tumours.", ""),
    ("p16-positive disease:", "choose by the number, size and side of the nodes, not by the 8th edition N category alone; no data support different volumes from p16-negative disease.", ""),
    ("One side only (consensus):", "recommended for N0-N2a tonsil fossa tumours that do not infiltrate the soft palate or tongue base; can be discussed for N2b, with caution for bulky nodes.", ""),
    ("One side only (UK):", "the other side can be left out for well-lateralised T1-2 tonsil cancer with N0 or one ipsilateral node, and can be considered with fewer than three nodes, all under 3 cm and in levels II-III. Well lateralised: over 10 mm from the midline, under 10 mm onto the soft palate, no tongue base or posterior wall involvement." + refs(R["SHER"]), ""),
    ("Uninvolved contralateral neck (UK):", "leave out the high part of level II; the contralateral retropharyngeal nodes can also be left out if no ipsilateral ones are involved and the primary spares the soft palate and posterior wall." + refs(R["SPEN"], R["BIAU"]), ""),
    ("Not lateralised (UK):", "treat the contralateral neck.", "(G)"),
], C_BIAU + ". " + C_UK)

BOXES = [
    (LS, EDITION),
    (LS, LFIX),
    (LS, LTNOTE),
    (LS, S("after:Lymph_Node_Stage", "Is node number better than node size?", [HO18])),
    (LS, LGROUP),
    (LO, SYNTH),
    (LO, G_LO_UK), (LO, G_LO_S3), (LO, G_LO_ESMO), (LO, G_LO_ASCO), (LO, G_LO_FR), (LO, G_LO_KR), (LO, G_LO_CTV), (LO, LO_CONS),
    (LG, G_LG),
    (LG, G_ELS),
    (LSU, SU_ST),
    (LSU, G_LSU),
    (LSB, SB),
    (HY, G_HYN),
    (HY, HYST),
    (HY, S("after:Staging", "", [HYHO])),
    (HY, G_HYS3), (HY, G_HYUK), (HY, G_HYFR), (HY, HY_OTH),
    (OP, OPV9),
    (OP, OPNEG),
    (OP, S("after:Staging", "Staging studies behind the 8th edition and Version 9", [ICONS, ICONN, HO25, LV26, IENE, EPIC, NEG8])),
    (OP, G_CAPT),
    (OP, G_OPS), (OP, OP_SURG),
    (OP, G_OPUK), (OP, G_OPS3), (OP, OP_OTH),
    (OP, G_OPN),
]

NAMES = {
    LS: ["AJCC 8th edition corrections", "UICC TNM 9th edition (in use from January 2026)", "node-number study (NCDB)"],
    LO: ["UK guidelines 2024 with RCR doses", "German S3 2019", "EHNS-ESMO-ESTRO 2020 and Pan-Asian 2021", "ASCO 2018", "SFRO 2025", "Korea 2025", "International Delphi consensus 2025", "contouring consensus 2018-2019"],
    LG: ["early glottic guidelines (UK 2024, RCR, German S3, Japan, NICE)", "ELS follow-up consensus 2025"],
    LSU: ["staging update", "supraglottic guidelines (UK 2024, NICE, German S3, ASCO, SEOM-TTCC, Korea)"],
    LSB: ["subglottic T3 in AJCC and UICC", "nodal volumes"],
    HY: ["AJCC 8th edition and UICC 9th edition", "nodal volumes consensus 2019", "German S3 2024", "UK 2024", "SFRO 2025", "NICE NG36", "Japan 2022", "DEGRO 2026"],
    OP: ["AJCC Version 9 and UICC 9th edition", "ICON-S", "ICON-N", "NCDB Version 9 pathological stage", "HNCIG imaging ENE", "EPIC-OPC", "CAP HPV testing 2025", "UK 2024", "German S3 2024", "ASTRO 2024 and 2017 (links)", "ASCO neck guideline 2019", "nodal volumes consensus 2019"],
}

UNREADABLE = [
    "AJCC Version 9 protocol (oropharynx, HPV-associated) and UICC TNM 9th edition book: sold only; categories were taken from AJCC slides, CAP protocols, NHS England staging sheets and the derivation papers",
    "ASCO larynx preservation guideline 2018: journal page stops at a bot check; abstract and MDCalc texts read, strengths of recommendation not given",
    "International Delphi consensus on larynx preservation 2025 (Lancet Oncol): paywalled, repository copy refused; abstract only",
    "Gregoire 2018 primary-tumour contouring consensus: paywalled; abstract and a secondary description only",
    "SFRO 2025 updates (larynx, hypopharynx, oropharynx): abstracts only",
    "Japanese guideline 2025 edition: abstract only (2022 English summary read)",
    "Indian consensus guidelines (larynx, hypopharynx, oropharynx, updates 2022-2025): publisher pages refused; only an index record for the larynx read",
    "ASTRO 2024 and 2017 and NCCN: linked only, as the site rules require",
    "Errata of the UK 2024 guideline and of Ho 2025 (Lancet Oncol): listed in PubMed, text not read",
    "German S3 laryngeal guideline: recommendations after 7.44 (neck, recurrence, rehabilitation) not read",
]

NO_RESULTS = []

ERRORS = [
    "Head_&_Neck/Larynx/Staging: 8th edition pN2a is given as 'Single node (ipsi or contralateral), <= 3cm, and ENE(+)'; AJCC 8 (CAP larynx protocol 4.3, April 2026) has a single IPSILATERAL node only. The list for pN3b leaves out 'a single contralateral node of any size and ENE(+)'. " + U_CAPL,
    "Head_&_Neck/Larynx/Staging: 'T-Stage unchanged from 7th edition' is not exact: AJCC 8 subglottic T3 adds invasion of the paraglottic space and/or inner cortex of the thyroid cartilage, and T4a is worded as the outer cortex. " + U_CAPL,
    "Head_&_Neck/Hypopharynx: 'T4a and T4b are the same as for larynx' is wrong for T4a: the hypopharynx has its own list (thyroid/cricoid cartilage, hyoid, thyroid gland, oesophageal muscle, central compartment soft tissue). In AJCC 8, oesophageal mucosa is T3 and oesophageal muscle T4a, not simply 'esophagus' T3. " + U_CAPH,
    "Head_&_Neck/Oropharynx, Hypopharynx and Larynx/Supraglottis: only 7th edition nodes and stage groups are given (outdated since 2018, and again since January 2026 for HPV-associated oropharynx). " + U_AJCC26,
    "Head_&_Neck/Oropharynx, RTOG 0129 (2010, PMID 20530316): the page says '317 of 433 patients', 'HPV positive 83%' and median follow-up 4.4 years; the abstract says 63.8% HPV-positive (206 of 323) and median follow-up 4.8 years. " + pmu(20530316),
    "Head_&_Neck/Oropharynx, Singapore trial (PMID 16012523): '199 patients'; the abstract says 119 randomised (the Larynx overview page has it right). " + pmu(16012523),
    "Head_&_Neck/Oropharynx, Hypopharynx and Larynx/Supraglottis, RTOG 73-03: labelled '10-years; 1999'; the paper (PMID 1993628) is from 1991. " + pmu(1993628),
    "Head_&_Neck/Larynx/Overview and Larynx/Glottis: 'No randomized trials comparing surgery to RT to laser resection' is out of date: Aaltonen 2014 randomised 60 men with T1a glottic cancer to laser surgery or RT (voice endpoint). " + pmu(25304787),
]
