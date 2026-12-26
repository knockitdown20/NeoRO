"""Salivary gland cancer other than adenoid cystic carcinoma-specific studies (December 2026): postoperative radiotherapy and chemoradiotherapy,
neck, target volumes, definitive radiotherapy, neutrons, brachytherapy, SBRT, minor glands, pleomorphic adenoma, systemic therapy.
Read at the sources in each entry, 26 Dec 2026. Adenoid cystic carcinoma, particles, staging and guidelines are in another module."""
from neoro_lib import E, S, HTML, a, wiki
from hn_rare_common import PL, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Head_&_Neck/Salivary_gland"


def PM(n):
    return f"https://pubmed.ncbi.nlm.nih.gov/{n}/"


def R(n, *more):
    return [("PubMed abstract", PM(n))] + list(more)


# ================================================================= randomised trials of postoperative radiotherapy

RTOG1008 = E("NRG/RTOG 1008 (USA; NCT01220583)", "postoperative RT with vs without weekly cisplatin, resected high-risk malignant salivary gland tumours", [
    "Randomised phase II/III. Protocol: stage T3-4 or N1-3, or T1-2 N0 with a close (1 mm or less) or microscopically positive margin; RT 60-66 Gy in 30-33 fractions of 2 Gy; cisplatin 40 mg/m2 weekly for 7 doses. Registry primary endpoint: progression-free survival.",
    "Status: 252 patients enrolled; the trial opened in January 2011 and is closed to accrual. The registry gives 30 September 2026 as the actual primary completion date and September 2031 as the estimated end.",
    "Results: none found in PubMed or in congress searches (ASCO and ASTRO 2025-2026) up to 26 December 2026. The 2026 meta-analysis below expected first results in 2026.",
], read=[("NRG Oncology trial page", "https://www.nrgoncology.org/Clinical-Trials/Protocol/rtog-1008?filter=rtog-1008"),
         ("protocol", "https://irochouston.mdanderson.org/rpc/credentialing/files/1008.pdf"),
         ("registry copy (ICH GCP)", "https://ichgcp.net/clinical-trials-registry/NCT01220583"),
         ("PMC full text of the 2026 meta-analysis", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13149990/")], tags=["No results yet"])

SANTAL = E("GORTEC 2016-02 SANTAL (France, Belgium; NCT02998385)", "RT with vs without cisplatin, salivary gland and sinonasal tumours at intermediate to high risk of relapse", [
    "Randomised phase III, 342 patients planned. RT 66-70 Gy in 2 Gy fractions (IMRT or protons) with or without cisplatin 100 mg/m2 on days 1, 22 and 43. Primary endpoint: progression-free survival.",
    "Status: recruitment ended in March 2025 (France); no efficacy results found. Estimated primary completion February 2030.",
    "Surgical quality study, 87 salivary carcinomas from 26 centres (37% adenoid cystic): neck dissection in 70%; major deviations from the REFCOR surgical guideline in 20%, balanced between the arms. Hershkovitch J, Verillaud B, Moya-Plana A, et al. Eur J Surg Oncol 2026;52(10):112049."
    + sp(PL("Quality of surgical reporting and adequacy of surgical treatment in salivary gland cancer: a quality assurance ancillary study of the GORTEC 2016-02 SANTAL trial", "Hershkovitch", 2026, pmid=42617583, doi="10.1016/j.ejso.2026.112049")),
], read=[("PubMed abstract (surgical quality)", PM(42617583)), ("EU trial register copy", "https://ctis.eu/trial/2024-513972-16-00"),
         ("trial listing (arms)", "https://ctv.veeva.com/study/chemo-radiotherapy-versus-radiotherapy-in-the-treatment-of-salivary-glands-and-nasal-tumors-imrt-or"),
         ("trial dashboard (dates)", "https://dashboard.datalookout.com/trial/NCT02998385")], tags=["No results yet"])

COSTAR = E("COSTAR (UK; CRUK/08/004)", "cochlear-sparing IMRT vs 3D conformal RT after surgery for parotid cancer", [
    "Randomised phase III, 22 centres, August 2008 - February 2013; 110 patients (54 3DCRT, 56 IMRT), pT1-4 N0-3. 60 or 65 Gy in 30 fractions. Primary endpoint: hearing loss of 10 dB or more (bone conduction, 4000 Hz) in the ipsilateral ear at 12 months.",
    "Nutting CM, Morden JP, Beasley M, et al. Results of a multicentre randomised controlled trial of cochlear-sparing intensity-modulated radiotherapy versus conventional radiotherapy in patients with parotid cancer (COSTAR; CRUK/08/004). Eur J Cancer 2018;103:249-258."
    + sp(PL("Results of a multicentre randomised controlled trial of cochlear-sparing intensity-modulated radiotherapy versus conventional radiotherapy in patients with parotid cancer (COSTAR; CRUK/08/004)", "Nutting", 2018, pmid=30286418, doi="10.1016/j.ejca.2018.08.006")),
    ("Outcomes (3DCRT vs IMRT), median follow-up 49.9 months:", [
        "Median dose to the ipsilateral cochlea 56.2 vs 35.7 Gy, p&lt;0.0001.",
        "Hearing loss at 12 months 14/36 (39%) vs 11/31 (36%), p=0.81; no difference at 6 or 24 months. Only 67 of 110 patients (61%) could be evaluated.",
        "Recurrence-free at 2 years 88% vs 88%, HR 1.16 (95% CI 0.48-2.79); 2-year OS 82% vs 92%, HR 0.85 (0.36-2.01), p=0.72.",
        "Dry mouth of any grade at 12 months 51% vs 79%, p=0.008 (worse with IMRT).",
    ]),
    "Conclusion: IMRT brought the cochlear dose below the accepted tolerance, but this did not lower the proportion of patients with clinically relevant hearing loss.",
], read=R(30286418, ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6202674/")))

# ================================================================= PORT vs surgery alone

PORT_MA = E("Wang 2024: outcome after postoperative RT", "systematic review and meta-analysis, salivary gland cancer of the head and neck", [
    "26 studies from 2007-2023, 2962 patients; median RT dose 64 Gy (56-66). Median proportion high grade 42%, pT3-4 40%, node positive 31%.",
    "Wang J, Moon JE, Guo X, et al. The current position of postoperative radiotherapy for salivary gland cancer: a systematic review and meta-analysis. Cancers (Basel) 2024;16(13):2375."
    + sp(PL("The Current Position of Postoperative Radiotherapy for Salivary Gland Cancer: A Systematic Review and Meta-Analysis", "Wang", 2024, pmid=39001437, doi="10.3390/cancers16132375")),
    ("Pooled rates at 3, 5 and 10 years:", [
        "Locoregional control 92%, 89% (95% CI 86-93%) and 84% (73-92%).",
        "Disease-free survival 77%, 67% (60-74%) and 61% (55-67%).",
        "OS 84%, 75% (72-79%) and 68% (62-74%).",
    ]),
    "Late toxicity: grade 3 or higher 7% (3-14%); any-grade hearing impairment 25%, osteoradionecrosis 1%. Heterogeneity was high (I2 78% for 5-year locoregional control).",
    "Conclusion: favourable long-term results after postoperative RT; disease-free survival keeps falling, so trials of intensified treatment are warranted. There is no arm without RT in this analysis.",
], read=R(39001437, ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11240508/")), tags=[META])

NCDB_PORT = E("National Cancer Database (USA): postoperative RT vs observation", "registry comparisons, no randomised trial of this question was found", [
    ("Resection with a neck dissection of 10 nodes or more, 2004-2013, n=4145 (median follow-up 54 months):", [
        "RT and OS: HR 0.26 (95% CI 0.20-0.34) up to 9 months from diagnosis and 0.75 (0.66-0.86) later. Matched 5-year OS 67.1% vs 60.6%, p&lt;0.001.",
        "Chemotherapy was not associated with better OS: HR 1.15 (0.99-1.34), p=0.06.",
        "Aro K, Ho AS, Luu M, et al. Otolaryngol Head Neck Surg 2019;160(6):1048-1057."
        + sp(PL("Survival Impact of Adjuvant Therapy in Salivary Gland Cancers following Resection and Neck Dissection", "Aro", 2019, pmid=30721113, doi="10.1177/0194599819827851")),
    ]),
    ("pT3-4 N0 without lymphovascular invasion or positive margins, 2006-2018, n=897 (41.0% had RT):", [
        "5-year OS 82.9% with vs 67.0% without RT; adjusted HR 0.50 (0.37-0.66), p&lt;0.001. Patients given RT were younger (median 61 vs 67 years).",
        "Patel AM, Haleem A, Kaki PC, et al. Am J Otolaryngol 2025;46(5):104628."
        + sp(PL("Adjuvant radiotherapy in pT3-4N0M0 major salivary gland Cancer without other adverse features", "Patel", 2025, pmid=40561739, doi="10.1016/j.amjoto.2025.104628")),
    ]),
    "Both authors' conclusion: postoperative RT is associated with longer survival in these groups; selection bias cannot be excluded in a registry.",
], read=[("PubMed abstract (Aro)", PM(30721113)), ("PubMed abstract (Patel)", PM(40561739))], tags=[REG, ABS])

UPMC = E("Single-centre series, ASTRO 2026 (USA; Shogan)", "surgery alone vs surgery and RT, risk-adjusted, 2005-2022", [
    "286 patients (134 surgery alone, 152 with RT), median follow-up 104 months. The RT group had more high-risk histology, positive margins and positive nodes.",
    "Shogan J, Wilke CT, Skinner HD, et al. Adjuvant radiotherapy is associated with improved risk-adjusted outcomes in resected salivary gland cancers. ASTRO Annual Meeting 2026, abstract 3623 (poster).",
    "Outcomes with RT: recurrence-free survival HR 0.43 (95% CI 0.21-0.88), p=0.021, and OS HR 0.61 (0.32-1.13), p=0.116, in the multivariable model; propensity-score model 0.38 (0.19-0.74) and 0.56 (0.31-1.01).",
    "Failure pattern: locoregional 13%, mostly after surgery alone; distant 16%, more often in the RT group.",
], read=[("ASTRO meeting portal", "https://amportal.astro.org/sessions/pqa-07-22882/adjuvant-radiotherapy-is-associated-with-improved-risk-adjusted-outcomes-in-resected-salivary-112828")], tags=[CONG, RETRO])

WHO_NEEDS = E("Who needs postoperative RT: series with and without RT", "retrospective comparisons", [
    ("UCSF, surgery alone, 1960-2004 (n=207):", [
        "10-year locoregional control 74%. Predictors of recurrence: positive nodes (HR 4.8), high grade (4.2), positive margins (2.6), T3-4 (2.0); with any one of these, 10-year control was 37-63%.",
        "Chen AM, Granchi PJ, Garcia J, et al. Int J Radiat Oncol Biol Phys 2007;67(4):982-987."
        + sp(PL("Local-regional recurrence after surgery without postoperative irradiation for carcinomas of the major salivary glands: implications for adjuvant therapy", "Chen", 2007, pmid=17241753, doi="10.1016/j.ijrobp.2006.10.043")),
    ]),
    ("Korea, node-negative parotid cancer, 2004-2019 (n=261, 45.2% had RT; median follow-up 66.8 months):", [
        "High grade: RT improved 5-year locoregional control (p=0.005) and PFS (p=0.009). Low to intermediate grade: benefit limited to T3-4 or margins below 1 mm.",
        "Park JB, Wu HG, Kim JH, et al. Radiother Oncol 2023;183:109554."
        + sp(PL("Adjuvant radiotherapy in node-negative salivary malignancies of the parotid gland: A multi-institutional analysis", "Park", 2023, pmid=36813174, doi="10.1016/j.radonc.2023.109554")),
    ]),
    ("Yonsei, low-grade parotid cancer, 1999-2018 (n=287):", [
        "10-year disease-specific survival 93.9%. T1-2 with clear margins, even below 1 mm, was well controlled by surgery alone; with adverse features RT reduced locoregional recurrence.",
        "Park YM, Kang MS, Kim DH, et al. Oral Oncol 2020;107:104780."
        + sp(PL("Surgical extent and role of adjuvant radiotherapy of surgically resectable, low-grade parotid cancer", "Park", 2020, pmid=32442895, doi="10.1016/j.oraloncology.2020.104780")),
    ]),
    ("Taiwan, early-stage major gland cancer (n=655, 54.2% had RT):", [
        "No difference in locoregional recurrence or disease-specific survival with RT, also in patients with positive margins or moderate to poor differentiation: a result that points the other way.",
        "Hong WJ, Chang SL, Tsai CJ, et al. Head Neck 2022;44(12):2865-2874."
        + sp(PL("The effect of adjuvant radiotherapy on clinical outcomes in early major salivary gland cancer", "Hong", 2022, pmid=36165049, doi="10.1002/hed.27203")),
    ]),
], read=[("Chen", PM(17241753)), ("Park JB", PM(36813174)), ("Park YM", PM(32442895)), ("Hong", PM(36165049))], tags=[RETRO, ABS])

HISTO = E("Postoperative RT by histology", "series and registries for single tumour types", [
    ("Acinic cell carcinoma:", [
        "REFCOR prospective cohort (France, n=187): 5-year OS 92.8%, DFS 76.2%. In matched cN0 patients without high-grade transformation, RT did not improve DFS: HR 0.87, p=0.8. Chatelet F, Ferrand FR, Atallah S, et al. Eur J Cancer 2023;185:11-27."
        + sp(PL("Survival outcomes, prognostic factors, and effect of adjuvant radiotherapy and prophylactic neck dissection in salivary acinic cell carcinoma: A prospective multicenter REFCOR study of 187 patients", "Chatelet", 2023, pmid=36947928, doi="10.1016/j.ejca.2023.02.020")),
        "Systematic review of 12 retrospective studies: no high-quality evidence that RT improves survival; a possible advantage in high-grade tumours. Patil R, Uzzaman L, Kelly C, et al. Clin Oncol (R Coll Radiol) 2023;35(9):e489-e497."
        + sp(PL("Role of Adjuvant Radiotherapy in Acinic Cell Carcinoma of the Salivary Glands: A Systematic Review", "Patil", 2023, pmid=37355414, doi="10.1016/j.clon.2023.06.011")),
    ]),
    ("Carcinoma ex pleomorphic adenoma of the parotid (UCSF, n=63):", [
        "5-year local control 75% with vs 49% without RT, p=0.005 (median 60 Gy). Chen AM, Garcia J, Bucci MK, et al. Int J Radiat Oncol Biol Phys 2007;67(1):138-143."
        + sp(PL("The role of postoperative radiation therapy in carcinoma ex pleomorphic adenoma of the parotid gland", "Chen", 2007, pmid=17049183, doi="10.1016/j.ijrobp.2006.07.1380")),
    ]),
    ("Squamous cell carcinoma of the parotid (SEER, n=931):", [
        "5-year OS 47.7% with vs 35.9% without RT, p=0.005; the gain was seen in the intermediate-risk group only. Qiu W, Yang Y, Sun S, et al. Front Oncol 2020;10:618564."
        + sp(PL("The Role of Postoperative Radiotherapy and Prognostic Model in Primary Squamous Cell Carcinoma of Parotid Gland", "Qiu", 2020, pmid=33659214, doi="10.3389/fonc.2020.618564")),
    ]),
    ("Salivary duct carcinoma (National Cancer Database, n=495):", [
        "5-year OS 79.5% in stage I-II and 40.4% in stage III-IVB; no significant OS difference with adjuvant RT, chemotherapy or both. Osborn V, Givi B, Lee A, et al. Oral Oncol 2017;71:41-46."
        + sp(PL("Characterization, treatment and outcomes of salivary ductal carcinoma using the National Cancer Database", "Osborn", 2017, pmid=28688689, doi="10.1016/j.oraloncology.2017.05.005")),
    ]),
], read=[("Chatelet", PM(36947928)), ("Patil", PM(37355414)), ("Chen", PM(17049183)), ("Qiu", PM(33659214)), ("Osborn", PM(28688689))], tags=[RETRO, REG, ABS])

# ================================================================= postoperative chemoradiotherapy

CRT_MA = E("Wilhelmy 2026: postoperative chemoradiotherapy vs RT", "systematic review and meta-analysis, resected salivary gland cancer", [
    "Search to October 2024; 11 retrospective studies, 26,612 patients. No randomised comparison existed. Five studies drew on the same database.",
    "Wilhelmy A, Schlattmann P, Guntinas-Lichius O. Postoperative radiotherapy versus postoperative radiochemotherapy after surgery of salivary gland cancer: a systematic review and meta-analysis. Sci Rep 2026;16(1)."
    + sp(PL("Postoperative radiotherapy versus postoperative radiochemotherapy after surgery of salivary gland cancer: a systematic review and meta-analysis", "Wilhelmy", 2026, pmid=42091689, doi="10.1038/s41598-026-52018-4")),
    "OS: pooled HR 1.065 (95% CI 0.998-1.137), I2 24.1%, no significant difference, although two of the included registry studies had found worse OS with chemotherapy (next entry). The paper labels its hazard ratios chemoradiotherapy over RT.",
    "Conclusion: the data are highly confounded and do not allow a reliable statement; benefit in high-risk subgroups could not be tested. The authors call for randomised data.",
], read=R(42091689, ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13149990/")), tags=[META])

CRT_REG = E("Registries: postoperative chemoradiotherapy vs RT", "USA and Taiwan, OS", [
    ("National Cancer Database 1998-2011, grade 2-3 with T3-4, N+ or positive margin, n=2210 (16.7% chemoradiotherapy):", [
        "5-year OS 38.5% vs 54.2%; multivariable HR 1.22 (95% CI 1.03-1.44), p=0.02; matched HR 1.20 (0.98-1.47), p=0.08.",
        "Amini A, Waxweiler TV, Brower JV, et al. JAMA Otolaryngol Head Neck Surg 2016;142(11):1100-1110."
        + sp(PL("Association of Adjuvant Chemoradiotherapy vs Radiotherapy Alone With Survival in Patients With Resected Major Salivary Gland Carcinoma: Data From the National Cancer Data Base", "Amini", 2016, pmid=27541166, doi="10.1001/jamaoto.2016.2168")),
    ]),
    ("SEER-Medicare 1992-2009, older patients, n=741 (100 chemoradiotherapy):", [
        "Median OS 24 vs 41.0 months; propensity-adjusted HR for death 1.49 (1.14-1.94); more toxicity with chemotherapy.",
        "Tanvetyanon T, Fisher K, Caudell J, et al. Head Neck 2016;38(6):863-870."
        + sp(PL("Adjuvant chemoradiotherapy versus with radiotherapy alone for locally advanced salivary gland carcinoma among older patients", "Tanvetyanon", 2016, pmid=26340707, doi="10.1002/hed.24172")),
    ]),
    ("Taiwan Cancer Registry 2009-2017, T3-4 or N+, n=395 (45.1% chemoradiotherapy), median 66 Gy in 33 fractions:", [
        "OS adjusted HR 0.94 (0.72-1.23); disease-specific survival 0.96 (0.72-1.28).",
        "Kang NW, Kuo YH, Wu HC, et al. Sci Rep 2022;12(1):20862."
        + sp(PL("No survival benefit from adding chemotherapy to adjuvant radiation in advanced major salivary gland cancer", "Kang", 2022, pmid=36460788, doi="10.1038/s41598-022-25468-9")),
    ]),
], read=[("Amini", PM(27541166)), ("Tanvetyanon", PM(26340707)), ("Kang", PM(36460788))], tags=[REG, ABS])

CRT_SERIES = E("Series: which patients might gain from added chemotherapy", "postoperative chemoradiotherapy vs RT, subgroup findings only", [
    ("Multicentre series (Hsieh), 2000-2015, n=411 (148 chemoradiotherapy), median follow-up 10.9 years:", [
        "No difference in the whole cohort. Node-positive patients: 10-year OS 46.2% vs 18.2% (p=0.009) and PFS 38.7% vs 10.0%. Gross residual disease (R2): 10-year locoregional control 74.2% vs 40.7%, p=0.034.",
        "Hsieh RC, Chou YC, Hung CY, et al. Radiother Oncol 2023;188:109891."
        + sp(PL("A multicenter retrospective analysis of patients with salivary gland carcinoma treated with postoperative radiotherapy alone or chemoradiotherapy", "Hsieh", 2023, pmid=37659659, doi="10.1016/j.radonc.2023.109891")),
    ]),
    ("Fudan, 2026: phase II chemoradiotherapy cohort (n=55) vs retrospective RT cohort (n=61), non-adenoid cystic, T3-4 or N1-3:", [
        "66-70 Gy with docetaxel 70 mg/m2 and nedaplatin 35 mg/m2 days 1-2, two cycles. 5-year DFS 47.6% vs 36.9%, p=0.207; OS HR 0.671 (95% CI 0.313-1.438), p=0.305. Without extranodal extension 5-year OS 83.4% vs 69.0%, p=0.032.",
        "Dou S, Wang X, Zhang L, et al. Cancer Med 2026;15(3):e71722."
        + sp(PL("Long-Term Survival Outcomes of Concurrent Chemoradiotherapy for Postoperative High-Risk Salivary Gland Carcinomas", "Dou", 2026, pmid=41878954, doi="10.1002/cam4.71722")),
    ]),
    ("Fudan, major glands, n=586 (67 chemoradiotherapy), weighted analysis:", [
        "No OS gain overall (p=0.095) or in patients at high risk of distant metastasis (p=0.98); higher mortality with chemotherapy in the low-risk group (p=0.002).",
        "Yan W, Huang L, Jiang J, et al. Cancers (Basel) 2022;14(22):5583."
        + sp(PL("Postoperative Chemoradiotherapy versus Radiotherapy Alone in Major Salivary Gland Cancers: A Stratified Study Based on the External Validation of the Distant Metastasis Risk Score Model", "Yan", 2022, pmid=36428676, doi="10.3390/cancers14225583")),
    ]),
    "These subgroup results come from retrospective or non-randomised comparisons and contradict each other in part; they do not settle the question.",
], read=[("Hsieh", PM(37659659)), ("Dou", PM(41878954)), ("Dou, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13140899/"), ("Yan", PM(36428676))], tags=[RETRO])

ADJ_SYS = E("Adjuvant targeted or sequential systemic therapy, salivary duct carcinoma", "retrospective comparisons with no such treatment; no randomised data found", [
    ("Androgen deprivation, stage IVA, AR-positive (Netherlands, Italy): 22 treated vs 111 controls:", [
        "3-year DFS 48.2% (95% CI 14.0-82.4%) vs 27.7% (18.5-36.9%), p=0.037; median follow-up only 20 vs 26 months.",
        "van Boxtel W, Locati LD, van Engen-van Grunsven ACH, et al. Eur J Cancer 2019;110:62-70."
        + sp(PL("Adjuvant androgen deprivation therapy for poor-risk, androgen receptor-positive salivary duct carcinoma", "van Boxtel", 2019, pmid=30771738, doi="10.1016/j.ejca.2018.12.035")),
    ]),
    ("Trastuzumab with chemoradiotherapy, HER2-positive (Dana-Farber): 9 of 17 patients treated:", [
        "HER2 3+ tumours: median DFS 117 vs 9 months and OS 74 vs 43 months (both p=0.02); no difference with lower staining.",
        "Hanna GJ, Bae JE, Lorch JH, et al. Oncologist 2020;25(7):598-608."
        + sp(PL("The Benefits of Adjuvant Trastuzumab for HER-2-Positive Salivary Gland Cancers", "Hanna", 2020, pmid=32310325, doi="10.1634/theoncologist.2019-0841")),
    ]),
    ("Three cycles of cisplatin-based chemotherapy after RT (Korea): 55 vs 80 patients:", [
        "Matched OS HR 0.40 (0.12-1.29), DFS 0.69 (0.30-1.56), distant metastasis-free survival 0.96 (0.46-1.99); none significant.",
        "Jeong HS, Kim Y, Choi N, et al. Oncology 2025;103(10):888-898."
        + sp(PL("Adjuvant Sequential Chemotherapy for Salivary Duct Carcinomas: A Retrospective Comparative Analysis", "Jeong", 2025, pmid=39715602, doi="10.1159/000543281")),
    ]),
], read=[("van Boxtel", PM(30771738)), ("Hanna", PM(32310325)), ("Jeong", PM(39715602))], tags=[RETRO, ABS])

# ================================================================= technique, volumes, timing

PMH = E("Princess Margaret 2000-2012 (Canada)", "3DCRT or IMRT after surgery, major salivary gland carcinoma", [
    "Retrospective, 304 patients (48% stage III-IVB, 50% involved margins); IMRT in 56%; neck dissection in 51%; chemotherapy in 3%. Median follow-up 82 months.",
    "Hosni A, Huang SH, Goldstein D, et al. Outcomes and prognostic factors for major salivary gland carcinoma following postoperative radiotherapy. Oral Oncol 2016;54:75-80."
    + sp(PL("Outcomes and prognostic factors for major salivary gland carcinoma following postoperative radiotherapy", "Hosni", 2016, pmid=26723908, doi="10.1016/j.oraloncology.2015.11.023")),
    "5- and 10-year rates: local control 96% and 96%, regional 95% and 94%, distant 80% and 77%, OS 78% and 75%. Distant metastasis was the main failure (62 patients).",
    "Late toxicity: no grade 4; grade 3 in 9 patients (osteoradionecrosis 4, neck fibrosis 3, trismus 1, dysphagia 1).",
], read=R(26723908), tags=[RETRO, ABS])

PNI = E("Facial nerve palsy and perineural invasion", "prognosis and control after surgery and RT", [
    "Meta-analysis of 14 studies, parotid cancer: perineural invasion raised overall mortality (HR 3.64), recurrence (3.56) and distant metastasis (3.84), all p&lt;0.001. Kazemian E, Solinski M, Adams W, et al. Oral Oncol 2022;130:105937."
    + sp(PL("The role of perineural invasion in parotid malignancy outcomes: A systematic review and meta-analysis", "Kazemian", 2022, pmid=35662029, doi="10.1016/j.oraloncology.2022.105937")),
    "Dutch cooperative group, 324 parotid cancers: disease-free survival 69%, 37% and 13% with normal, partly and completely impaired facial nerve function before treatment. Terhaard C, Lubsen H, Tan B, et al. Eur J Cancer 2006;42(16):2744-2750 (erratum 2007;43(12):1883, not read)."
    + sp(PL("Facial nerve function in carcinoma of the parotid gland", "Terhaard", 2006, pmid=16950616, doi="10.1016/j.ejca.2006.06.010")),
    "Utah, 129 patients: recurrence in 64% with palsy and perineural invasion, 43% with palsy only, 27% with perineural invasion only, 16% with neither. The authors conclude that RT cannot replace nerve sacrifice in high-risk patients. Terakedis BE, Hunt JP, Buchmann LO, et al. Am J Clin Oncol 2017;40(3):323-328."
    + sp(PL("The Prognostic Significance of Facial Nerve Involvement in Carcinomas of the Parotid Gland", "Terakedis", 2017, pmid=25503431, doi="10.1097/COC.0000000000000157")),
    "Erlangen, 65 patients with perineural spread or R1/R2 margins, photon (chemo)RT: 5-year locoregional failure 12.9%, distant metastasis 44.0%; only R2 resection predicted locoregional failure. Haderlein M, Scherl C, Semrau S, et al. Radiat Oncol 2019;14(1):68."
    + sp(PL("Salivary gland carcinoma (SGC) with perineural spread and/or positive resection margin - high locoregional control rates after photon (chemo) radiotherapy - experience from a monocentric analysis", "Haderlein", 2019, pmid=31014362, doi="10.1186/s13014-019-1260-x")),
], read=[("Kazemian", PM(35662029)), ("Terhaard", PM(16950616)), ("Terakedis", PM(25503431)), ("Haderlein", PM(31014362))], tags=[META, RETRO, ABS])

CTV = E("Dose, fields and failure pattern", "postoperative RT of the major glands; for the 2026 contouring consensus see the target volume box under Treatment", [
    "MD Anderson, 166 parotid cancers, 1965-1989, median 60 Gy, mostly an ipsilateral field: local recurrence 9%, neck recurrence 6%. No dose-response overall, but a trend to better control above 60 Gy with positive margins or named nerve involvement. Garden AS, el-Naggar AK, Morrison WH, et al. Int J Radiat Oncol Biol Phys 1997;37(1):79-85."
    + sp(PL("Postoperative radiotherapy for malignant tumors of the parotid gland", "Garden", 1997, pmid=9054880, doi="10.1016/s0360-3016(96)00464-6")),
    "Hiroshima, 32 patients, primary bed and ipsilateral neck in 78%: seven had cervical nodes at first recurrence, five of them outside the irradiated area. Miyoshi S, Nishibuchi I, Ochi H, et al. Jpn J Clin Oncol 2025;55(7):751-757."
    + sp(PL("Treatment outcomes and failure patterns in postoperative radiotherapy for major salivary gland carcinoma", "Miyoshi", 2025, pmid=40292834, doi="10.1093/jjco/hyaf068")),
    "Children: 31 patients had proton therapy with small volumes (50.4 Gy, boost to a median of 64.8 Gy; elective nodal RT in three). Local control 94%, OS 96%, no nodal recurrence, median follow-up 7.5 years. Augustin EM, Indelicato DJ, Bradley JA, et al. Pediatr Blood Cancer 2025;72(5):e31571."
    + sp(PL("Long-Term Outcomes Following Radiotherapy for Pediatric Salivary Gland Tumors", "Augustin", 2025, pmid=39948319, doi="10.1002/pbc.31571")),
], read=[("Garden", PM(9054880)), ("Miyoshi", PM(40292834)), ("Augustin", PM(39948319))], tags=[ABS])

TIMING = E("Interval from surgery to RT", "National Cancer Database (USA) and single-centre analyses", [
    "2004-2017, n=5701: starting after 6 weeks was not associated with worse OS, adjusted HR 1.00 (95% CI 0.89-1.11), except in mucoepidermoid carcinoma, 1.27 (1.01-1.58). Yan F, Liu JC, Shulman R, et al. Head Neck 2024;46(11):2861-2869."
    + sp(PL("Timing of postoperative radiation therapy for major salivary gland cancers", "Yan", 2024, pmid=38864240, doi="10.1002/hed.27845")),
    "2004-2013, n=5953: a prolonged RT course was associated with worse OS, 5-year 62% vs 75%, HR 1.26 (1.09-1.47), p=0.002; a prolonged surgery-to-RT interval was not (HR 0.93). Morse E, Fujiwara RJT, Judson B, et al. Otolaryngol Head Neck Surg 2018;159(2):283-292."
    + sp(PL("Treatment Times in Salivary Gland Cancer: National Patterns and Association with Survival", "Morse", 2018, pmid=29460669, doi="10.1177/0194599818758020")),
    "Fudan, n=346: an interval above 8.5 weeks (data-derived cut-off) went with worse OS in patients with two or more risk factors, p=0.006. Yan W, Ou X, Shen C, et al. J Natl Cancer Cent 2022;2(3):188-194."
    + sp(PL("The impact of interval between surgery and postoperative radiotherapy in major salivary gland carcinoma", "Yan", 2022, pmid=39036445, doi="10.1016/j.jncc.2022.06.001")),
], read=[("Yan F", PM(38864240)), ("Morse", PM(29460669)), ("Yan W", PM(39036445))], tags=[REG, RETRO, ABS])

# ================================================================= neck

OCCULT_MA = E("Occult neck metastases: four meta-analyses", "clinically node-negative patients who had elective neck dissection; all source studies retrospective", [
    "All salivary sites, 22 studies: 21% overall, 36% in T3-4 and 34% in high grade. The authors recommend elective dissection of levels II-III for high or unknown grade or T3-4, plus level I for submandibular, sublingual and minor oral glands. Westergaard-Nielsen M, Rosenberg T, Gerke O, et al. J Oral Pathol Med 2020;49(7):606-616."
    + sp(PL("Elective neck dissection in patients with salivary gland carcinoma: A systematic review and meta-analysis", "Westergaard-Nielsen", 2020, pmid=32430929, doi="10.1111/jop.13034")),
    "Parotid, 12 studies, 542 cN0 dissections: 0.22 (99% CI 0.14-0.30), level II most often. Borsetto D, Iocca O, De Virgilio A, et al. J Oral Pathol Med 2021;50(2):136-144."
    + sp(PL("Elective neck dissection in primary parotid carcinomas: A systematic review and meta-analysis", "Borsetto", 2021, pmid=33222323, doi="10.1111/jop.13137")),
    "Parotid by level, 9 studies, n=548: level I 2.2%, II 16.51%, III 4.23%, IV 0.39%, V 1.7%. Warshavsky A, Rosen R, Muhanna N, et al. Ann Surg Oncol 2021;28(7):3664-3671."
    + sp(PL("Rate of Occult Neck Nodal Metastasis in Parotid Cancer: A Meta-Analysis", "Warshavsky", 2021, pmid=33175260, doi="10.1245/s10434-020-09331-7")),
    "Parotid, 13 publications, 818 patients: 32% (95% CI 14-53%) in cN0, mainly levels II (28%) and III (11%). In cN+ necks: I 33%, II 73%, III 48%, IV 39%, V 37%. Ho JPK, Mair M, Noor A, et al. Otolaryngol Head Neck Surg 2023;168(6):1279-1288."
    + sp(PL("Systematic Review and Meta-Analysis on the Incidence of Level-Specific Cervical Nodal Metastasis in Primary Parotid Malignancies", "Ho", 2023, pmid=36939620, doi="10.1002/ohn.207")),
], read=[("Westergaard-Nielsen", PM(32430929)), ("Borsetto", PM(33222323)), ("Warshavsky", PM(33175260)), ("Ho", PM(36939620))], tags=[META, ABS])

ENI = E("Elective neck irradiation or dissection: outcome", "cN0 neck; no randomised trial was found", [
    "UK review (20 studies) and survey of 33 cancer centres: 5-year locoregional control 74-100% after elective irradiation and 64-100% after elective dissection; nodal relapse mainly in levels I-III. The authors regard irradiation as a reasonable alternative to dissection in high-grade or T3-4 disease, covering at least levels I-III. Ng-Cheng-Hin B, Glaholm J, Awad Z, et al. Clin Oncol (R Coll Radiol) 2018;30(12):764-772."
    + sp(PL("Elective Management of the Neck in Parotid Tumours", "Ng-Cheng-Hin", 2018, pmid=30220613, doi="10.1016/j.clon.2018.08.017")),
    "National Cancer Database, cN0 high-grade parotid cancer, n=1547: 3-year OS 69.9% (95% CI 67.2-72.6) with vs 66.1% (62.7-69.5) without elective dissection, not significant after adjustment; adjuvant RT and parotidectomy had the strongest effect on mortality. Harbison RA, Gray AJ, Westling T, et al. Laryngoscope 2020;130(6):1487-1495."
    + sp(PL("The role of elective neck dissection in high-grade parotid malignancy: A hospital-based cohort study", "Harbison", 2020, pmid=31468551, doi="10.1002/lary.28238")),
    "Danish national cohort, 259 elective dissections: occult metastases in 14%, linked to high grade and vascular invasion. Westergaard-Nielsen M, Godballe C, Grau Eriksen J, et al. Head Neck 2021;43(6):1898-1911."
    + sp(PL("Surgical treatment of the neck in patients with salivary gland carcinoma", "Westergaard-Nielsen", 2021, pmid=33733522, doi="10.1002/hed.26667")),
    "Contralateral neck: no comparative study was found; the evidence is still the Memorial Sloan Kettering series of 1990 cited above in the original text (46 patients).",
], read=[("Ng-Cheng-Hin", PM(30220613)), ("Harbison", PM(31468551)), ("Westergaard-Nielsen", PM(33733522))], tags=[REG, RETRO, ABS])

# ================================================================= definitive RT, SBRT, brachytherapy

MSK_PHOTON = E("Memorial Sloan Kettering: definitive photon RT 1990-2009 (USA)", "unresectable salivary gland cancer", [
    "Retrospective, 27 patients, median dose 70 Gy; 18 also had chemotherapy, mostly platinum-based. Median follow-up 52.4 months.",
    "Spratt DE, Salgado LR, Riaz N, et al. Results of photon radiotherapy for unresectable salivary gland tumors: is neutron radiotherapy's local control superior? Radiol Oncol 2014;48(1):56-61."
    + sp(PL("Results of photon radiotherapy for unresectable salivary gland tumors: is neutron radiotherapy's local control superior?", "Spratt", 2014, pmid=24587780, doi="10.2478/raon-2013-0046")),
    "2- and 5-year local control 69% and 55%, locoregional control 65% and 47%, OS 50% and 29%.",
    "Toxicity: acute grade 3 in 48%, late grade 3 in 11%.",
    "Conclusion: photon RT is an acceptable alternative to neutrons in unresectable disease, with fewer late complications (cross-study comparison only).",
], read=R(24587780), tags=[RETRO, ABS])

SDC_UNRES = E("Joint SDC Study Group registry (Japan)", "biomarker-driven systemic therapy first vs RT first, unresectable non-metastatic salivary duct carcinoma", [
    "Retrospective, 31 patients. Kano S, Kawakita D, Honma Y, et al. Biomarker-driven initial systemic therapy enabling curative-intent treatment in non-metastatic unresectable salivary duct carcinoma. Head Neck 2027;49(1):214-226."
    + sp(PL("Biomarker-Driven Initial Systemic Therapy Enabling Curative-Intent Treatment in Non-Metastatic Unresectable Salivary Duct Carcinoma: A Multi-Institutional Retrospective Study", "Kano", 2027, pmid=42538489, doi="10.1002/hed.70416")),
    "3-year PFS 47.6% with systemic therapy first vs 30.0% with RT first, p=0.031; no difference in OS. Trastuzumab and docetaxel had a 75% response rate and all these patients went on to curative-intent treatment.",
    "Conclusion: hypothesis-generating only.",
], read=R(42538489), tags=[RETRO, ABS])

BRACHY = E("Iodine-125 seed brachytherapy (Peking University)", "series from one centre, alone or after surgery", [
    ("Alone, inoperable, recurrent or irradiated disease, 2006-2020, n=176:", [
        "5-year local control 48.6% (primary 72.6%, recurrent 39.5%, previously irradiated 34.5%); 5-year OS 52.6%; pain scores fell from a mean of 6.923 to 2.154.",
        "Zhong Y, Lyu X, Huang M, et al. Radiother Oncol 2024;190:110022."
        + sp(PL("Sole brachytherapy for inoperable, recurrent, and irradiated salivary gland cancer", "Zhong", 2024, pmid=38043903, doi="10.1016/j.radonc.2023.110022")),
    ]),
    ("After surgery, mucoepidermoid carcinoma of the parotid, 2004-2016, n=108:", [
        "5- and 10-year local control 91.4%; OS 98.8% and 95.8%.",
        "Wu ZY, Wu WJ, Zheng L, et al. Head Neck 2019;41(9):3219-3225."
        + sp(PL("Efficacy of combined surgery and 125 I seed brachytherapy for treatment of primary mucoepidermoid carcinoma of the parotid gland", "Wu", 2019, pmid=31116488, doi="10.1002/hed.25813")),
    ]),
    "Randomised trial of seeds vs IMRT in inoperable salivary cancer (NCT02048254, 90 patients planned): only the protocol was found, no results. Liu SM, Wang HB, Sun Y, et al. BMC Cancer 2016;16:193."
    + sp(PL("The efficacy of iodine-125 permanent brachytherapy versus intensity-modulated radiation for inoperable salivary gland malignancies: study protocol of a randomised controlled trial", "Liu", 2016, pmid=26951097, doi="10.1186/s12885-016-2248-7")),
], read=[("Zhong", PM(38043903)), ("Wu", PM(31116488)), ("Liu (protocol)", PM(26951097))], tags=[RETRO, ABS])

SBRT = E("Stereotactic RT and re-irradiation", "small retrospective series", [
    "Oligometastases, 9 Italian centres, n=64 (37 adenoid cystic, 27 other): 30 patients had SBRT; local control at 12 months 57.5%, higher in adenoid cystic carcinoma. Franzese C, Ingargiola R, Tomatis S, et al. Oral Dis 2022;28(2):345-351."
    + sp(PL("Metastatic salivary gland carcinoma: A role for stereotactic body radiation therapy? A study of AIRO-Head and Neck working group", "Franzese", 2022, pmid=33320410, doi="10.1111/odi.13755")),
    "Re-irradiation by SBRT, Georgetown, n=18, median 30 Gy in 5 fractions: 2-year locoregional control 53%, OS 39%, median OS 11.5 months; soft tissue necrosis in four patients, related to cumulative dose. Karam SD, Snider JW, Wang H, et al. J Radiat Oncol 2012;1(2):147-153."
    + sp(PL("Reirradiation of recurrent salivary gland malignancies with fractionated stereotactic body radiation therapy", "Karam", 2012, pmid=23440688, doi="10.1007/s13566-012-0010-6")),
    "Surgery and chemo-re-irradiation, Chicago, n=14, median 66 Gy: 3-year locoregional control 51.6%, OS 35.7%. Pederson AW, Haraf DJ, Blair EA, et al. Radiother Oncol 2010;95(3):308-311."
    + sp(PL("Chemoreirradiation for recurrent salivary gland malignancies", "Pederson", 2010, pmid=20385414, doi="10.1016/j.radonc.2010.03.006")),
], read=[("Franzese", PM(33320410)), ("Karam", PM(23440688)), ("Pederson", PM(20385414))], tags=[RETRO, ABS])

SALVAGE = E("Huh 2026: salvage of locoregional recurrence", "non-surgical management vs surgery-based salvage, meta-analysis", [
    "5 retrospective studies, 163 patients. Huh G, Kang JW, Kim GJ, et al. Surgery-based salvage for locoregional recurrent salivary gland carcinoma: comparative survival evidence from a systematic review and meta-analysis. Clin Exp Otorhinolaryngol 2026 (online first)."
    + sp(PL("Surgery-Based Salvage for Locoregional Recurrent Salivary Gland Carcinoma: Comparative Survival Evidence from a Systematic Review and Meta-analysis", "Huh", 2026, pmid=42210504, doi="10.21053/ceo.2026-00056")),
    "Non-surgical management (re-irradiation, brachytherapy, systemic or palliative) had the worse outcome: OS HR 3.40 (95% CI 1.17-9.84), I2 80.1%; DFS HR 3.09 (1.21-7.91).",
    "Conclusion: exploratory only; the studies are small, heterogeneous and prone to selection bias.",
], read=R(42210504), tags=[META, ABS])

# ================================================================= neutrons

NCDB_N = E("National Cancer Database 2004-2014: neutrons vs photons (USA)", "high-grade parotid and submandibular cancer", [
    "Registry analysis, 1844 patients: 1777 photon, 67 neutron.",
    "Cash H, Harbison RA, Futran N, et al. Neutron therapy for high-grade salivary carcinomas in the adjuvant and primary treatment setting. Laryngoscope 2021;131(3):541-547."
    + sp(PL("Neutron Therapy for High-Grade Salivary Carcinomas in the Adjuvant and Primary Treatment Setting", "Cash", 2021, pmid=32603506, doi="10.1002/lary.28830")),
    "After surgery: no difference in restricted mean survival at 1, 2 and 5 years. Primary RT: mean survival longer with neutrons by 2.29 months at 1 year and 5.05 months at 2 years, but no longer at 5 years.",
], read=R(32603506), tags=[REG, ABS])

UW = E("University of Washington 1997-2010 (USA)", "fast neutron RT, all salivary sites", [
    "Retrospective, 545 patients (47% adenoid cystic, 56% parotid).",
    "Timoshchuk MA, Dekker P, Hippe DS, et al. The efficacy of neutron radiation therapy in treating salivary gland malignancies. Oral Oncol 2019;88:51-57."
    + sp(PL("The efficacy of neutron radiation therapy in treating salivary gland malignancies", "Timoshchuk", 2019, pmid=30616797, doi="10.1016/j.oraloncology.2018.11.006")),
    "6- and 10-year locoregional control 84% and 79%, survival 72% and 62%; osteoradionecrosis 3.4%.",
], read=R(30616797), tags=[RETRO, ABS])

THEMBA = E("iThemba LABS (South Africa)", "fast neutron RT, mostly irresectable or gross residual tumours", [
    "Retrospective, 335 patients (176 irresectable, 104 gross residual, 55 unresected); median 20.4 Gy in 12-15 fractions over 4-5 weeks.",
    "Stannard C, Vernimmen F, Carrara H, et al. Malignant salivary gland tumours: can fast neutron therapy results point the way to carbon ion therapy? Radiother Oncol 2013;109(2):262-268."
    + sp(PL("Malignant salivary gland tumours: can fast neutron therapy results point the way to carbon ion therapy?", "Stannard", 2013, pmid=24044797, doi="10.1016/j.radonc.2013.08.013")),
    "Locoregional control 60.6% at 5 and 39.1% at 10 years; disease-specific survival 66.8% and 53.7%. Worse with tumours above 6 cm, squamous histology, irresectable disease and positive nodes.",
], read=R(24044797), tags=[RETRO, ABS])

NEUT_CHECK = HTML("after:Neutron_Therapy",
    "<h4>Check: the RTOG-MRC neutron trial</h4>"
    "<p>The original text below gives 10-year overall survival as 25% with neutrons and 15% with photons. The trial group's own later paper gives the reverse: 15% with neutrons and 25% with photons, not significant ("
    + a(PM(8018355), "Stelzer 1994") + "), the same order as in the abstract of the final report (" + a(PM(8407397), "Laramore 1993") + ").</p>"
    "<p>Of the 32 patients entered, only 25 were eligible and analysed (13 neutron, 12 photon; " + a(PM(2846479), "Griffin 1988") + "). "
    "Severe or worse toxicity: 9 patients (69%) with neutrons vs 4 (33%) with photons, p=0.07, as cited by " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3908848/", "Spratt 2014") + ".</p>"
    "<p>The comment that this is the only randomised trial in malignant salivary tumours is out of date: see COSTAR, RTOG 1008 and SANTAL under Adjuvant Radiation, and the EORTC 1206 and vinorelbine trials under Treatment.</p>")

ARM_CHECK = HTML("after:Adjuvant_Radiation",
    "<h4>Check: the Memorial Sloan Kettering matched-pair analysis (1990)</h4>"
    "<p>For stage III-IV disease the original text below gives 51.3% vs 16.8% as 5-year survival. In the abstract these are the local control rates; 5-year determinate survival was 51.2% with surgery and RT vs 9.5% with surgery alone ("
    + a(PM(2306346), "Armstrong 1990") + "). The Dutch series listed first had 538 patients: 498 had surgery and 40 had primary RT (" + a(PM(15629600), "Terhaard 2005") + ").</p>")

# ================================================================= minor salivary glands

MINOR = E("Minor salivary gland cancer: RT series since 2009", "surgery and RT, or RT alone; adenoid cystic carcinoma is the largest group in most", [
    ("Memorial Sloan Kettering 1990-2010, surgery and RT, n=98, median 63 Gy, median follow-up 7.3 years:", [
        "5- and 10-year local control 87.9% and 83%, locoregional control 80.5% and 73.7%; freedom from distant metastasis 83% and 63%; median OS 19.6 years. Late grade 3 toxicity 6%.",
        "Salgado LR, Spratt DE, Riaz N, et al. Am J Clin Oncol 2014;37(5):492-497."
        + sp(PL("Radiation therapy in the treatment of minor salivary gland tumors", "Salgado", 2014, pmid=23428950, doi="10.1097/COC.0b013e31827e54e5")),
    ]),
    ("Stanford, surgery and RT, n=90 (64% adenoid cystic), median follow-up 71 months:", [
        "Local control 90% and 88% and OS 76% and 63% at 5 and 10 years; relapse local in 8, neck in 4, distant in 24 patients.",
        "Zeidan YH, Shultz DB, Murphy JD, et al. Laryngoscope 2013;123(11):2675-2680."
        + sp(PL("Long-term outcomes of surgery followed by radiation therapy for minor salivary gland carcinomas", "Zeidan", 2013, pmid=23553253, doi="10.1002/lary.24081")),
    ]),
    ("University of Florida 1966-2006, n=140 (64 RT alone, 76 surgery and RT):", [
        "10-year local control 66%, cause-specific survival 56%, OS 45%; RT alone had lower local control than surgery and RT (p=0.0004), partly from selection.",
        "Cianchetti M, Sandow PS, Scarborough LD, et al. Laryngoscope 2009;119(7):1334-1338."
        + sp(PL("Radiation therapy for minor salivary gland carcinoma", "Cianchetti", 2009, pmid=19507222, doi="10.1002/lary.20501")),
    ]),
], read=[("Salgado", PM(23428950)), ("Zeidan", PM(23553253)), ("Cianchetti", PM(19507222))], tags=[RETRO, ABS])

# ================================================================= pleomorphic adenoma

PA_RECUR = E("Recurrent pleomorphic adenoma of the parotid", "surgery and RT vs surgery alone; no randomised data", [
    "Meta-analysis, 14 studies, 697 patients: further recurrence 10% with RT vs 26% with surgery alone (21 of 159 vs 151 of 538 patients, p&lt;0.0001). Hintze JM, O'Duffy F, White-Gibson A, et al. Acta Otolaryngol 2021;141(10):971-976."
    + sp(PL("Supporting the use of adjuvant radiotherapy in recurrent pleomorphic adenoma of the parotid", "Hintze", 2021, pmid=34622733, doi="10.1080/00016489.2021.1980226")),
    "Systematic review, 8 studies, 366 patients: two showed significantly fewer recurrences with RT, four a trend. Mc Loughlin L, Gillanders SL, Smith S, et al. Eur Arch Otorhinolaryngol 2019;276(2):283-295."
    + sp(PL("The role of adjuvant radiotherapy in management of recurrent pleomorphic adenoma of the parotid gland: a systematic review", "Mc Loughlin", 2019, pmid=30426229, doi="10.1007/s00405-018-5205-z")),
    "Johns Hopkins, 49 patients: 34 further recurrences after surgery alone (28 patients) vs 1 after surgery and RT (21 patients); HR 0.09 (95% CI 0.02-0.41), p=0.002. Nicholas SE, Fu W, Liang AL, et al. Adv Radiat Oncol 2021;6(3):100674."
    + sp(PL("Radiation Therapy After Surgical Resection Improves Outcomes for Patients With Recurrent Pleomorphic Adenoma", "Nicholas", 2021, pmid=34195493, doi="10.1016/j.adro.2021.100674")),
    "Neutrons, n=16, multiply recurrent, ten with gross disease: 15-year locoregional control 85%; grade 3-4 complications 21% at 15 years; one malignant transformation. Douglas JG, Einck J, Austin-Seymour M, et al. Head Neck 2001;23(12):1037-1042."
    + sp(PL("Neutron radiotherapy for recurrent pleomorphic adenomas of major salivary glands", "Douglas", 2001, pmid=11774388, doi="10.1002/hed.10027")),
], read=[("Hintze", PM(34622733)), ("Mc Loughlin", PM(30426229)), ("Nicholas", PM(34195493)), ("Douglas", PM(11774388))], tags=[META, RETRO, ABS])

PA_MARGIN = E("Pleomorphic adenoma with incomplete excision or close margins", "RT vs observation", [
    "West of Scotland 1981-2008, 78 incomplete excisions: recurrence in 1 of 25 with RT vs 11 of 53 observed. 21 of the 25 irradiated patients reported significant side effects, and the authors advise against routine RT. Robertson BF, Robertson GA, Shoaib T, et al. J Plast Reconstr Aesthet Surg 2014;67(12):e297-302."
    + sp(PL("Pleomorphic adenomas: post-operative radiotherapy is unnecessary following primary incomplete excision: a retrospective review", "Robertson", 2014, pmid=25287582, doi="10.1016/j.bjps.2014.09.030")),
    "Mount Sinai Beth Israel, n=21, close or positive margins, median 57.6 Gy: locoregional control 90% at a median of 92 months; no late toxicity of grade 2 or higher. Patel S, Mourad WF, Wang C, et al. Anticancer Res 2014;34(8):4247-4251."
    + sp(PL("Postoperative radiation therapy for parotid pleomorphic adenoma with close or positive margins: treatment outcomes and toxicities", "Patel", 2014, pmid=25075054)),
], read=[("Robertson", PM(25287582)), ("Patel", PM(25075054))], tags=[RETRO, ABS])

# ================================================================= systemic therapy

EORTC1206 = E("EORTC 1206 (international; NCT01969578)", "androgen deprivation (triptorelin and bicalutamide) vs chemotherapy, AR-positive recurrent or metastatic salivary cancer", [
    "Randomised phase II, 89 patients enrolled. Cohort A (no earlier chemotherapy, n=60) randomised 1:1 to androgen deprivation (29) or cisplatin 75 mg/m2 with doxorubicin 60 mg/m2 or carboplatin AUC 5 with paclitaxel 175 mg/m2, every 3 weeks for up to 6 cycles (31); primary endpoint PFS. Cohort B (pretreated) had androgen deprivation without randomisation: 29 enrolled directly and 25 who switched from cohort A at progression; primary endpoint response rate.",
    "Licitra L, Locati L, Digue L, et al. A randomised phase II study to evaluate the efficacy and safety of androgen deprivation therapy (ADT) vs chemotherapy (CT) in patients with recurrent and/or metastatic, androgen receptor (AR) expressing, salivary gland cancers. Ann Oncol 2024;35:S1227-S1228 (ESMO 2024, LBA36). " + a("https://doi.org/10.1016/j.annonc.2024.08.2275", "doi:10.1016/j.annonc.2024.08.2275"),
    ("Outcomes, cohort A (androgen deprivation vs chemotherapy):", [
        "Median PFS 4.0 months (95% CI 3.6-8.7) vs 6.5 months (5.3-8.6); response 23% vs 35%.",
        "OS HR 1.91 (95% CI 0.92-3.98), one-sided p=0.9580. The abstract prints no HR for PFS.",
    ]),
    "Cohort B: response 19% with one complete response, median PFS 3.5 months (95% CI 2.0-5.9), median OS 20.2 months (9.8-29.5). 17% of patients had HER2 amplification.",
    "Toxicity in cohort A: any adverse event 67% vs 96%; grade 3-5 events 15% in both arms.",
    "Conclusion: neither superiority nor inferiority of androgen deprivation was shown; its effect seemed independent of sequence, line and HER2 amplification. No full paper was found.",
], read=[("abstract LBA36, copy at the Montpellier cancer institute (Unicancer)", "https://www.icm.unicancer.fr/sites/default/files/resources/Docs%20%C3%A0%20t%C3%A9l%C3%A9charger/Publication%202024%20EORTC%201206.pdf"),
         ("EORTC summary", "https://www.eortc.org/blog/2024/09/17/eortc-trials-presented-at-esmo-2024/"),
         ("OncLive report", "https://www.onclive.com/view/the-top-news-from-esmo-2024-a-variety-of-data-inform-solid-tumor-landscapes"),
         ("trial record copy", "https://trial.medpath.com/clinical-trial/3500a83edf667267"),
         ("citation in the DISCOVARY paper", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13581294/")], tags=[RP2, CONG])

VNB = E("Vinorelbine with or without cisplatin (Italy, 1993-1997)", "recurrent salivary gland cancer", [
    "Randomised phase II, 36 patients (22 adenoid cystic): cisplatin 80 mg/m2 and vinorelbine 25 mg/m2 days 1 and 8 (n=16) vs vinorelbine 30 mg/m2 weekly (n=20).",
    "Airoldi M, Pedani F, Succo G, et al. Phase II randomized trial comparing vinorelbine versus vinorelbine plus cisplatin in patients with recurrent salivary gland malignancies. Cancer 2001;91(3):541-547."
    + sp(PL("Phase II randomized trial comparing vinorelbine versus vinorelbine plus cisplatin in patients with recurrent salivary gland malignancies", "Airoldi", 2001, pmid=11169936, doi="10.1002/1097-0142(20010201)91:3<541::aid-cncr1032>3.0.co;2-y")),
    "Complete response 19% vs 0, partial response 25% vs 20%; alive beyond 12 months 6 vs 1 patients, p&lt;0.05. More nausea and vomiting with cisplatin.",
    "A later single-arm phase II of the combination (n=40): response 35.0%, median PFS 6.3 and OS 16.9 months. Hong MH, Kim CG, Koh YW, et al. Head Neck 2018;40(1):55-62."
    + sp(PL("Efficacy and safety of vinorelbine plus cisplatin chemotherapy for patients with recurrent and/or metastatic salivary gland cancer of the head and neck", "Hong", 2018, pmid=29044862, doi="10.1002/hed.24933")),
], read=[("PubMed abstract", PM(11169936)), ("PubMed abstract (Hong)", PM(29044862))], tags=[RP2, ABS])

HER2_T = E("HER2-positive disease: trastuzumab with docetaxel", "single-arm phase II trials, mainly salivary duct carcinoma", [
    "Japan, single centre, n=57: response 70.2% (95% CI 56.6-81.6%), median PFS 8.9 (7.8-9.9) and OS 39.7 months; grade 3 febrile neutropenia 14%. Takahashi H, Tada Y, Saotome T, et al. J Clin Oncol 2019;37(2):125-134."
    + sp(PL("Phase II Trial of Trastuzumab and Docetaxel in Patients With Human Epidermal Growth Factor Receptor 2-Positive Salivary Duct Carcinoma", "Takahashi", 2019, pmid=30452336, doi="10.1200/JCO.18.00545")),
    "Japan, multicentre, 16 treated: response by blinded review 60.0% (32.3-83.7%), PFS 8.5 and OS 33.8 months; one treatment-related death. It led to approval of trastuzumab for this use in Japan. Kano S, Kiyota N, Kinoshita I, et al. Jpn J Clin Oncol 2025;55(10):1131-1140."
    + sp(PL("Multicenter phase II trial of trastuzumab and docetaxel for HER2-positive salivary gland cancer", "Kano", 2025, pmid=40561362, doi="10.1093/jjco/hyaf106")),
    "Korea, docetaxel-PM and a trastuzumab biosimilar, n=43: response 69.8% (53.9-82.8%), PFS 7.9 and OS 23.3 months. Lee J, Park S, Jung HA, et al. Cancer 2023;129(19):2966-2974."
    + sp(PL("A phase 2 multicenter study of docetaxel-PM and trastuzumab-pkrb combination therapy in recurrent or metastatic salivary gland carcinomas", "Lee", 2023, pmid=37246414, doi="10.1002/cncr.34892")),
    "Without chemotherapy, trastuzumab and pertuzumab (MyPathway basket, n=15): response 60%, median PFS 8.6 and OS 20.4 months. Kurzrock R, Bowles DW, Kang H, et al. Ann Oncol 2020;31(3):412-421."
    + sp(PL("Targeted therapy for advanced salivary gland carcinoma based on molecular profiling: results from MyPathway, a phase IIa multiple basket study", "Kurzrock", 2020, pmid=32067683, doi="10.1016/j.annonc.2019.11.018")),
], read=[("Takahashi", PM(30452336)), ("Kano", PM(40561362)), ("Lee", PM(37246414)), ("Kurzrock", PM(32067683))], tags=[SA2, ABS])

HER2_ADC = E("HER2: antibody-drug conjugates and zanidatamab", "trastuzumab deruxtecan, trastuzumab rezetecan and a bispecific antibody", [
    "MYTHOS (Japan), trastuzumab deruxtecan, HER2-positive cohort, n=19: confirmed response 68.4% (95% CI 43.4-87.4%), median PFS 15.9 months (5.8-not estimable); interstitial lung disease 36.8% (one grade 3). ESMO 2024 abstract 849O. The HER2-low cohort was reported at ASCO 2026 (abstract 6011); its figures could not be read.",
    "Pooled phase I data for trastuzumab deruxtecan, n=17, 14 of them after other HER2 drugs: response 58.8% (32.9-81.6%), PFS 20.5 months; lung disease 29.4%. Takahashi S, Bando H, Kinoshita I, et al. Jpn J Clin Oncol 2024;54(4):434-443."
    + sp(PL("Trastuzumab deruxtecan in patients with human epidermal growth factor receptor 2-expressing salivary gland carcinoma: a pooled analysis of two phase I studies", "Takahashi", 2024, pmid=38231777, doi="10.1093/jjco/hyad181")),
    "Trastuzumab rezetecan (SHR-A1811, China), phase II: HER2-high cohort, n=24, confirmed response 91.7% (73.0-99.0%), PFS and OS not reached at 21.9 months; HER2-low cohort, n=22, 45.5% (24.4-67.8%), PFS 12.7 and OS 21.3 months. Grade 3 or higher toxicity 41.3%; lung disease 6.5%, all grade 1. Chen GL, Guo Y, Liu X, et al. J Clin Oncol 2026;44(27):2614-2624 (erratum 44(30):2979, content not read)."
    + sp(PL("Biomarker-Stratified Phase II Trial of Trastuzumab Rezetecan in Advanced Salivary Gland Carcinoma Across Cohorts With High and Low Human Epidermal Growth Factor Receptor 2 Expression", "Chen", 2026, pmid=42579830, doi="10.1200/JCO-26-00671")),
    "Zanidatamab, three early trials, 9 patients on monotherapy: confirmed response 44% (14-79%), PFS 10.1 months. Lee KW, Elimova E, Oh DY, et al. Clin Cancer Res 2026;32(11):2136-2143."
    + sp(PL("Zanidatamab, a Dual HER2-Targeted Bispecific Antibody, in Patients with Unresectable Locally Advanced or Metastatic HER2-Positive Salivary Gland Cancer: A Combined Analysis of Early-Phase Studies", "Lee", 2026, pmid=41870284, doi="10.1158/1078-0432.CCR-25-4158")),
], read=[("MYTHOS slides, ESMO 2024 (company site)", "https://datasourcebydaiichisankyo.com/documents/20833/21627/ESMO%202024_T-DXd_Kinoshita_Oral_FINAL.pdf"),
         ("Takahashi", PM(38231777)), ("Chen", PM(42579830)), ("Lee", PM(41870284))], tags=[SA2])

AR_T = E("Androgen receptor-positive disease: single-arm trials", "mainly salivary duct carcinoma, unresectable, recurrent or metastatic", [
    "Leuprorelin and bicalutamide (Japan), n=36: response 41.7% (95% CI 25.5-59.2%), median PFS 8.8 and OS 30.5 months. Fushimi C, Tada Y, Takahashi H, et al. Ann Oncol 2018;29(4):979-984."
    + sp(PL("A prospective phase II study of combined androgen blockade in patients with androgen receptor-positive metastatic or locally advanced unresectable salivary gland carcinoma", "Fushimi", 2018, pmid=29211833, doi="10.1093/annonc/mdx771")),
    "DISCOVARY (Japan), darolutamide: alone, n=24, response 8.3% (90% CI 1.5-24.0%), PFS 5.7 months; with goserelin, n=33, 45.2% (29.7-61.3%), PFS 13.1 months. Sequential, not randomised, cohorts. Okano S, Tahara M, Tsukahara K, et al. J Clin Oncol 2026;44(27):2602-2613."
    + sp(PL("Darolutamide Alone and in Combination With Goserelin in Androgen Receptor-Positive Salivary Gland Carcinoma: Results From the Phase II DISCOVARY Trial", "Okano", 2026, pmid=42546251, doi="10.1200/JCO-25-03028")),
    "YATAGARASU (Japan), apalutamide and goserelin: response 25.0% (6 of 24; 9.8-46.7%), primary endpoint not met; PFS 7.4 months. Honma Y, Monden N, Yamazaki K, et al. Clin Cancer Res 2024;30(16):3416-3427."
    + sp(PL("Apalutamide and Goserelin for Androgen Receptor-Positive Salivary Gland Carcinoma: A Phase II Nonrandomized Clinical Trial, YATAGARASU", "Honma", 2024, pmid=38940667, doi="10.1158/1078-0432.CCR-24-0455")),
    "Alliance A091404 (USA), enzalutamide alone, n=46: confirmed response 4.3%, primary endpoint not met; PFS 5.6 and OS 17.0 months. Ho AL, Foster NR, Zoroufy AJ, et al. J Clin Oncol 2022;40(36):4240-4249."
    + sp(PL("Phase II Study of Enzalutamide for Patients With Androgen Receptor-Positive Salivary Gland Cancers (Alliance A091404)", "Ho", 2022, pmid=35867947, doi="10.1200/JCO.22.00229")),
    "After failure of androgen deprivation: abiraterone with an LHRH agonist (Italy), n=24, response 21%, PFS 3.65 and OS 22.47 months. Locati LD, Cavalieri S, Bergamini C, et al. J Clin Oncol 2021;39(36):4061-4068."
    + sp(PL("Abiraterone Acetate in Patients With Castration-Resistant, Androgen Receptor-Expressing Salivary Gland Cancer: A Phase II Trial", "Locati", 2021, pmid=34597119, doi="10.1200/JCO.21.00468")),
    "Randomised phase II in progress: DUCT (Netherlands; NCT05513365), combined androgen blockade with or without dutasteride, 74 patients planned; protocol only. Weijers JAM, Verhaegh GW, Lassche G, et al. BMC Cancer 2024;24(1):1174."
    + sp(PL("A randomized phase II trial on the addition of dutasteride to combined androgen blockade therapy versus combined androgen blockade therapy alone in patients with advanced or metastatic salivary duct carcinoma - the DUCT study protocol", "Weijers", 2024, pmid=39304797, doi="10.1186/s12885-024-12889-0")),
], read=[("Fushimi", PM(29211833)), ("Okano", PM(42546251)), ("Honma", PM(38940667)), ("Ho", PM(35867947)), ("Locati", PM(34597119)), ("Weijers", PM(39304797))], tags=[SA2, ABS])

NTRK = E("NTRK fusion: larotrectinib", "TRK fusion-positive salivary cancer, 54% secretory carcinoma", [
    "Pooled from two single-arm trials (NCT02122913, NCT02576431), 24 patients, all with ETV6-NTRK3 fusion.",
    "Le X, Baik C, Bauman J, et al. Larotrectinib treatment for patients with TRK fusion-positive salivary gland cancers. Oncologist 2022;29(6):e779-e788."
    + sp(PL("Larotrectinib Treatment for Patients With TRK Fusion-Positive Salivary Gland Cancers", "Le", 2022, pmid=35536733, doi="10.1093/oncolo/oyac080")),
    "Response 92% (95% CI 73-99%), complete in 13%; PFS at 24 months 78%, median follow-up 30.9 months. No patient stopped for toxicity.",
], read=R(35536733), tags=[ABS])

IO = E("Immune checkpoint inhibitors", "recurrent or metastatic salivary cancer; figures for tumours other than adenoid cystic where separate", [
    "Nivolumab and ipilimumab (Memorial Sloan Kettering), n=32: response 16%, primary endpoint met; PFS 2.2 months. Vos JL, Burman B, Jain S, et al. Nat Med 2023;29(12):3077-3089."
    + sp(PL("Nivolumab plus ipilimumab in advanced salivary gland cancer: a phase 2 trial", "Vos", 2023, pmid=37620627, doi="10.1038/s41591-023-02518-x")),
    "Nivolumab and ipilimumab (SWOG S1609 DART), n=34: response 9%, 6-month PFS 34%. Chae YK, Sun R, Patel SP, et al. Ther Adv Med Oncol 2026;18:17588359261451739."
    + sp(PL("A phase II basket trial of DART SWOG S1609: the salivary gland tumor cohort", "Chae", 2026, pmid=42499790, doi="10.1177/17588359261451739")),
    "Nivolumab alone: NISCAHN (France), n=52, 6-month non-progression 14.0%, response 3.8%, PFS 1.8 months, endpoint not met. Fayette J, Even C, Digue L, et al. BMJ Oncol 2023;2(1):e000065."
    + sp(PL("NISCAHN: a phase II trial of nivolumab in patients with salivary gland carcinoma (Unicancer ORL-08)", "Fayette", 2023, pmid=39886516, doi="10.1136/bmjonc-2023-000065")),
    "Nivolumab alone after platinum (Japan), n=24, all types: response 8.3%, both in salivary duct carcinoma, endpoint not met; PFS 3.0 months. Nagatani Y, Kiyota N, Yamazaki T, et al. Jpn J Clin Oncol 2026;56(3):274-281."
    + sp(PL("A phase II trial of nivolumab for patients with platinum-refractory recurrent or metastatic salivary gland cancer", "Nagatani", 2026, pmid=41342548, doi="10.1093/jjco/hyaf192")),
    "Pembrolizumab, PD-L1-positive (KEYNOTE-028), n=26: response 12% (95% CI 2-30%). Cohen RB, Delord JP, Doi T, et al. Am J Clin Oncol 2018;41(11):1083-1088."
    + sp(PL("Pembrolizumab for the Treatment of Advanced Salivary Gland Carcinoma: Findings of the Phase 1b KEYNOTE-028 Study", "Cohen", 2018, pmid=29462123, doi="10.1097/COC.0000000000000429")),
], read=[("Vos", PM(37620627)), ("Chae", PM(42499790)), ("Fayette", PM(39886516)), ("Nagatani", PM(41342548)), ("Cohen", PM(29462123))], tags=[SA2, ABS])

SYST_REV = E("Systemic therapy overall: reviews and large cohorts", "choice by histology and biomarker, no randomised comparison beyond the two trials above", [
    "Joint SDC Study Group (Japan), 323 patients with advanced salivary duct carcinoma: median OS 50.6 months with HER2-targeted therapy, 32.8 with androgen deprivation, 21.6 with neither, p&lt;0.001. In tumours positive for both, HER2 drugs first gave better response and PFS but not OS. Kawakita D, Nagao T, Takahashi H, et al. Ther Adv Med Oncol 2022;14:17588359221119538."
    + sp(PL("Survival benefit of HER2-targeted or androgen deprivation therapy in salivary duct carcinoma", "Kawakita", 2022, pmid=36090801, doi="10.1177/17588359221119538")),
    "Radboud cohort (Netherlands), 662 patients: of 381 with a molecular alteration, 54% had matched therapy. Salivary duct carcinoma, first androgen-directed therapy (n=110): PFS 5.3 months, 19.1 with an HRAS mutation vs 3.8 without, p=0.007. Weijers JAM, van Ruitenbeek NJ, van Engen-van Grunsven ACH, et al. ESMO Open 2026;11(5):106961."
    + sp(PL("Real-world effectiveness of molecular-matched therapies in salivary gland cancer", "Weijers", 2026, pmid=42066686, doi="10.1016/j.esmoop.2026.106961")),
    "Systematic review, 44 studies, 426 individual cases: response 80% with trastuzumab and chemotherapy and 42.8% with bicalutamide; publication bias is likely in case-based data. Prost D, Iseas S, Gatineau M, et al. ESMO Open 2024;9(10):103722."
    + sp(PL("Systemic treatments in recurrent or metastatic salivary gland cancer: a systematic review", "Prost", 2024, pmid=39368417, doi="10.1016/j.esmoop.2024.103722")),
    "Trial registers to August 2024: 134 drug trials open to salivary cancer, 6% of them randomised. Jimenez-Labaig P, Lorini L, Gurizzan C, et al. Crit Rev Oncol Hematol 2025;211:104747."
    + sp(PL("Clinical trials for patients with salivary gland cancers: A systematic review of worldwide registers and an evaluation of current challenges", "Jimenez-Labaig", 2025, pmid=40294876, doi="10.1016/j.critrevonc.2025.104747")),
], read=[("Kawakita", PM(36090801)), ("Weijers", PM(42066686)), ("Prost", PM(39368417)), ("Jimenez-Labaig", PM(40294876))], tags=[RETRO, ABS])

# ================================================================= layout

BOXES = [
    (P, S("after:Treatment", "Recurrent or metastatic disease: randomised trials of systemic therapy", [EORTC1206, VNB],
          intro="Only two randomised comparisons with results were found, both phase II. Studies of adenoid cystic carcinoma alone are in the section on that tumour. Randomised trials of radiotherapy are under Adjuvant Radiation and Neutron Therapy.")),
    (P, S("after:Treatment", "Recurrent or metastatic disease: targeted therapy and immunotherapy", [HER2_T, HER2_ADC, AR_T, NTRK, IO, SYST_REV],
          intro="Single-arm phase II trials and cohorts, grouped by target. Response rates of different trials are not directly comparable.")),
    (P, S("after:Treatment", "Benign pleomorphic adenoma: radiotherapy", [PA_RECUR, PA_MARGIN],
          intro="Retrospective evidence only.")),
    (P, ARM_CHECK),
    (P, S("after:Adjuvant_Radiation", "Randomised trials of postoperative radiotherapy", [RTOG1008, SANTAL, COSTAR],
          intro="COSTAR, a trial of technique, is the only one with results. RTOG 1008 and SANTAL test added cisplatin and had not reported by 26 December 2026.")),
    (P, S("after:Adjuvant_Radiation", "Postoperative chemoradiotherapy vs radiotherapy", [CRT_MA, CRT_REG, CRT_SERIES, ADJ_SYS])),
    (P, S("after:Adjuvant_Radiation", "Postoperative radiotherapy vs surgery alone", [PORT_MA, NCDB_PORT, UPMC, WHO_NEEDS, HISTO],
          intro="No randomised trial of radiotherapy against observation was found.")),
    (P, S("after:Adjuvant_Radiation", "Technique, dose, nerve involvement and timing", [PMH, PNI, CTV, TIMING])),
    (P, S("after:Elective_Nodal_Irradiation", "Clinically negative neck: risk by level, irradiation or dissection", [OCCULT_MA, ENI])),
    (P, S("after:Definitive_Radiation_Therapy", "Inoperable, recurrent or oligometastatic disease", [MSK_PHOTON, BRACHY, SBRT, SALVAGE, SDC_UNRES],
          intro="No randomised trial with results was found apart from the RTOG-MRC neutron trial below.")),
    (P, NEUT_CHECK),
    (P, S("after:Neutron_Therapy", "Neutron therapy: newer series", [NCDB_N, UW, THEMBA])),
    (P, S("after:Minor_Salivary_Glands", "Radiotherapy series", [MINOR])),
]

NAMES = {P: ["RTOG 1008 status", "SANTAL status", "COSTAR", "Wilhelmy 2026 and Wang 2024 meta-analyses", "NCDB, SEER-Medicare and Taiwan registry analyses", "elective neck meta-analyses", "iodine-125 brachytherapy", "neutron series", "EORTC 1206", "MYTHOS", "trastuzumab rezetecan", "DISCOVARY", "pleomorphic adenoma meta-analysis"]}

NEWS = {P: [
    "<b>Postoperative chemoradiotherapy:</b> a 2026 meta-analysis of 11 retrospective studies (26,612 patients) found no OS difference from radiotherapy alone, HR 1.065 (95% CI 0.998-1.137). The randomised RTOG 1008 (252 patients) and SANTAL trials have not reported.",
    "<b>Postoperative radiotherapy:</b> pooled 5-year locoregional control 89% and OS 75% (26 studies, 2962 patients); distant metastasis is the main failure.",
    "<b>Hearing (COSTAR, phase III):</b> cochlear-sparing IMRT cut the cochlear dose from 56.2 to 35.7 Gy but not hearing loss at 12 months (36% vs 39%).",
    "<b>Clinically negative neck:</b> pooled occult metastases 21% overall and 34-36% in high-grade or T3-4 tumours, mostly in levels II-III.",
    "<b>AR-positive advanced disease (EORTC 1206):</b> androgen deprivation was not superior to first-line chemotherapy (median PFS 4.0 vs 6.5 months, response 23% vs 35%); darolutamide with goserelin had a 45.2% response rate in a 2026 phase II trial.",
    "<b>HER2-positive advanced disease:</b> single-arm phase II response rates of 60-70% with trastuzumab and docetaxel, 68.4% with trastuzumab deruxtecan and 91.7% with trastuzumab rezetecan (2026).",
]}

UNREADABLE = [
    "MYTHOS HER2-low cohort (ASCO 2026, abstract 6011): ASCO page returned a cookie error; figures not read.",
    "Erratum of the trastuzumab rezetecan paper (J Clin Oncol 2026;44(30):2979, PMID 42748389): no text in PubMed.",
    "Erratum of Terhaard 2006 (Eur J Cancer 2007;43(12):1883): not read.",
    "2026 Multidisciplinary Head and Neck Cancers Symposium abstract book (ASTRO PDF): site refused.",
    "ClinicalTrials.gov pages for NCT01220583, NCT02998385 and NCT01969578 return no content to the reader; registry copies used.",
]
NO_RESULTS = [
    "NRG/RTOG 1008 (NCT01220583): 252 enrolled, primary completion 30 September 2026, no results (ichgcp.net registry copy; PubMed, ASCO/ASTRO searches).",
    "GORTEC 2016-02 SANTAL (NCT02998385): 342 planned, recruitment ended March 2025, no efficacy results (ctis.eu).",
    "DUCT (NCT05513365): androgen blockade with or without dutasteride, protocol only (PMID 39304797).",
    "Iodine-125 seeds vs IMRT (NCT02048254): protocol 2016 only (PMID 26951097).",
]
ERRORS = [
    "Head_&_Neck/Salivary_gland, Adjuvant Radiation, Memorial Sloan Kettering 1990 (PMID 2306346): the page gives 51.3% vs 16.8% as 5-year survival for stage III-IV; in the abstract these are local control, and survival was 51.2% vs 9.5%. https://pubmed.ncbi.nlm.nih.gov/2306346/",
    "Head_&_Neck/Salivary_gland, Neutron Therapy, RTOG-MRC final report: the page gives 10-year OS 25% neutrons vs 15% photons; the trial group reports 15% neutrons vs 25% photons (not significant). https://pubmed.ncbi.nlm.nih.gov/8018355/ and https://pubmed.ncbi.nlm.nih.gov/8407397/",
    "Head_&_Neck/Salivary_gland, Neutron Therapy: 'Remains as only randomized trial for malignant salivary gland tumors' is out of date (COSTAR 2018, EORTC 1206, Airoldi 2001, RTOG 1008, SANTAL). https://pubmed.ncbi.nlm.nih.gov/30286418/",
    "Head_&_Neck/Salivary_gland, Adjuvant Radiation, Dutch series: the page says 498 patients; the study had 538 (498 surgery, 40 primary RT). https://pubmed.ncbi.nlm.nih.gov/15629600/",
]
