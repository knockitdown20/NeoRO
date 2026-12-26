"""Anaplastic thyroid cancer (page Thyroid/Anaplastic) and gap-filling boxes for medullary thyroid cancer (page Thyroid/Medullary).
Covers radiotherapy dose, fractionation, chemoradiotherapy, registries, randomised trials, BRAF-directed, neoadjuvant and immunotherapy trials,
staging (AJCC 8th edition) and guidelines. Sources read 26 December 2026: PubMed abstracts, PMC full texts and guideline pages named in each entry."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_rare_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

# pmid: (authors, title, journal ref, first author, year, doi), copied from the PubMed records
CIT = {
    36681089: ('Sherman EJ, Harris J, Bible KC, et al', 'Radiotherapy and paclitaxel plus pazopanib or placebo in anaplastic thyroid cancer (NRG/RTOG 0912): a randomised, double-blind, placebo-controlled, multicentre, phase 2 trial', 'Lancet Oncol 2023;24(2):175-186', 'Sherman', 2023, '10.1016/S1470-2045(22)00763-X'),
    23721245: ('Sosa JA, Elisei R, Jarzab B, et al', 'Randomized safety and efficacy study of fosbretabulin with paclitaxel/carboplatin against anaplastic thyroid carcinoma', 'Thyroid 2014;24(2):232-40', 'Sosa', 2014, '10.1089/thy.2013.0078'),
    27766105: ('Catalano MG, Pugliese M, Gallo M, et al', 'Valproic Acid, a Histone Deacetylase Inhibitor, in Combination with Paclitaxel for Anaplastic Thyroid Cancer: Results of a Multicenter Randomized Controlled Phase II/III Trial', 'Int J Endocrinol 2016;2016:2930414', 'Catalano', 2016, '10.1155/2016/2930414'),
    3902203: ('Shimaoka K, Schoenfeld DA, DeWys WD, et al', 'A randomized trial of doxorubicin versus doxorubicin plus cisplatin in patients with advanced thyroid carcinoma', 'Cancer 1985;56(9):2155-60', 'Shimaoka', 1985, '10.1002/1097-0142(19851101)56:9<2155::aid-cncr2820560903>3.0.co;2-e'),
    28026871: ('Pezzi TA, Mohamed ASR, Sheu T, et al', 'Radiation therapy dose is associated with improved survival for unresected anaplastic thyroid carcinoma: Outcomes from the National Cancer Data Base', 'Cancer 2017;123(9):1653-1661', 'Pezzi', 2017, '10.1002/cncr.30493'),
    32899355: ('Oliinyk D, Augustin T, Koehler VF, et al', 'Hypofractionated Radiotherapy for Anaplastic Thyroid Cancer: Systematic Review and Pooled Analysis', 'Cancers (Basel) 2020;12(9)', 'Oliinyk', 2020, '10.3390/cancers12092506'),
    27014798: ('Kwon J, Kim BH, Jung HW, et al', 'The prognostic impacts of postoperative radiotherapy in the patients with resected anaplastic thyroid carcinoma: A systematic review and meta-analysis', 'Eur J Cancer 2016;59:34-45', 'Kwon', 2016, '10.1016/j.ejca.2016.02.015'),
    29719407: ('Xia Q, Wang W, Xu J, et al', 'Evidence from an updated meta-analysis of the prognostic impacts of postoperative radiotherapy and chemotherapy in patients with anaplastic thyroid carcinoma', 'Onco Targets Ther 2018;11:2251-2257', 'Xia', 2018, '10.2147/OTT.S153759'),
    40309640: ('Negahban H, Heidari N, Heidari A, et al', 'Evaluation of Treatment Response and Survival Outcomes in Anaplastic Thyroid Cancer Patients Following Surgery With and Without Other Treatment Modalities: A Systematic Review', 'Health Sci Rep 2025;8(5):e70710', 'Negahban', 2025, '10.1002/hsr2.70710'),
    34715395: ('Gao RW, Foote RL, Garces YI, et al', 'Outcomes and Patterns of Recurrence for Anaplastic Thyroid Cancer Treated With Comprehensive Chemoradiotherapy', 'Pract Radiat Oncol 2022;12(2):113-119', 'Gao', 2022, '10.1016/j.prro.2021.10.006'),
    21162687: ('Foote RL, Molina JR, Kasperbauer JL, et al', 'Enhanced survival in locoregionally confined anaplastic thyroid carcinoma: a single-institution experience using aggressive multimodal therapy', 'Thyroid 2011;21(1):25-30', 'Foote', 2011, '10.1089/thy.2010.0220'),
    24690325: ('He X, Li D, Hu C, et al', 'Outcome after intensity modulated radiotherapy for anaplastic thyroid carcinoma', 'BMC Cancer 2014;14:235', 'He', 2014, '10.1186/1471-2407-14-235'),
    19885924: ('Bhatia A, Rao A, Ang KK, et al', 'Anaplastic thyroid cancer: Clinical outcomes with conformal radiotherapy', 'Head Neck 2010;32(7):829-36', 'Bhatia', 2010, '10.1002/hed.21257'),
    21981877: ('Sherman EJ, Lim SH, Ho AL, et al', 'Concurrent doxorubicin and radiotherapy for anaplastic thyroid cancer: a critical re-evaluation including uniform pathologic review', 'Radiother Oncol 2011;101(3):425-30', 'Sherman', 2011, '10.1016/j.radonc.2011.09.004'),
    12085174: ('Tennvall J, Lundell G, Wahlberg P, et al', 'Anaplastic thyroid carcinoma: three protocols combining doxorubicin, hyperfractionated radiotherapy and surgery', 'Br J Cancer 2002;86(12):1848-53', 'Tennvall', 2002, '10.1038/sj.bjc.6600361'),
    15519785: ('De Crevoisier R, Baudin E, Bachelot A, et al', 'Combined treatment of anaplastic thyroid carcinoma with surgery, chemotherapy, and hyperfractionated accelerated external radiotherapy', 'Int J Radiat Oncol Biol Phys 2004;60(4):1137-43', 'De Crevoisier', 2004, '10.1016/j.ijrobp.2004.05.032'),
    19395202: ('Dandekar P, Harmer C, Barbachano Y, et al', 'Hyperfractionated Accelerated Radiotherapy (HART) for anaplastic thyroid carcinoma: toxicity and survival analysis', 'Int J Radiat Oncol Biol Phys 2009;74(2):518-21', 'Dandekar', 2009, '10.1016/j.ijrobp.2008.08.016'),
    29019001: ('Jacobsen AB, Grøholt KK, Lorntzsen B, et al', 'Anaplastic thyroid cancer and hyperfractionated accelerated radiotherapy (HART) with and without surgery', 'Eur Arch Otorhinolaryngol 2017;274(12):4203-4209', 'Jacobsen', 2017, '10.1007/s00405-017-4764-8'),
    30800638: ('Takahashi N, Matsushita H, Umezawa R, et al', 'Hypofractionated Radiotherapy for Anaplastic Thyroid Carcinoma: 15 Years of Experience in a Single Institution', 'Eur Thyroid J 2019;8(1):24-30', 'Takahashi', 2019, '10.1159/000493315'),
    25379320: ('Stavas MJ, Shinohara ET, Attia A, et al', 'Short course high dose radiotherapy in the treatment of anaplastic thyroid carcinoma', 'J Thyroid Res 2014;2014:764281', 'Stavas', 2014, '10.1155/2014/764281'),
    26282714: ('Lok BH, Jiang G, Gutiontov S, et al', 'Palliative head and neck radiotherapy with the RTOG 8502 regimen for incurable primary or metastatic cancers', 'Oral Oncol 2015;51(10):957-62', 'Lok', 2015, '10.1016/j.oraloncology.2015.07.011'),
    41760331: ('Rennollet R, Gurtner R, Belka C, et al', 'Stereotactic Radiotherapy for Metastatic Anaplastic Thyroid Cancer: A Single-center Experience and Systematic Review', 'In Vivo 2026;40(2):946-953', 'Rennollet', 2026, '10.21873/invivo.14250'),
    33402497: ('Augustin T, Oliinyk D, Rauch J, et al', 'Radiation to the Primary Tumor in Metastatic Anaplastic Thyroid Cancer', 'In Vivo 2021;35(1):461-465', 'Augustin', 2021, '10.21873/invivo.12279'),
    38181007: ('Tan JSH, Tay TKY, Ong EHW, et al', 'Combinatorial Hypofractionated Radiotherapy and Pembrolizumab in Anaplastic Thyroid Cancer', 'Eur Thyroid J 2024;13(1)', 'Tan', 2024, '10.1530/ETJ-23-0144'),
    31595822: ('Chintakuntlawar AV, Yin J, Foote RL, et al', 'A Phase 2 Study of Pembrolizumab Combined with Chemoradiotherapy as Initial Treatment for Anaplastic Thyroid Cancer', 'Thyroid 2019;29(11):1615-1622', 'Chintakuntlawar', 2019, '10.1089/thy.2019.0086'),
    40609521: ('Cabanillas ME, Busaidy NL, Gunn GB, et al', 'Adjuvant Pembrolizumab after Upfront Multimodal Therapy for Stage IVB Anaplastic Thyroid Cancer', 'Thyroid 2025;35(7):763-770', 'Cabanillas', 2025, '10.1089/thy.2025.0194'),
    32011055: ('Saeed NA, Kelly JR, Deshpande HA, et al', 'Adjuvant external beam radiotherapy for surgically resected, nonmetastatic anaplastic thyroid cancer', 'Head Neck 2020;42(5):1031-1044', 'Saeed', 2020, '10.1002/hed.26086'),
    23839797: ('Haymart MR, Banerjee M, Yin H, et al', 'Marginal treatment benefit in anaplastic thyroid cancer', 'Cancer 2013;119(17):3133-9', 'Haymart', 2013, '10.1002/cncr.28187'),
    34790169: ('Zhou W, Yue Y, Zhang X', 'Radiotherapy Plus Chemotherapy Leads to Prolonged Survival in Patients With Anaplastic Thyroid Cancer Compared With Radiotherapy Alone Regardless of Surgical Resection and Distant Metastasis: A Retrospective Population Study', 'Front Endocrinol (Lausanne) 2021;12:748023', 'Zhou', 2021, '10.3389/fendo.2021.748023'),
    39071680: ('Zhang W, Wang H, Li W, et al', 'Combined radiation and chemotherapy versus monotherapy for anaplastic thyroid cancer: A SEER retrospective analysis', 'Heliyon 2024;10(13):e34168', 'Zhang', 2024, '10.1016/j.heliyon.2024.e34168'),
    22311136: ('Sugitani I, Miyauchi A, Sugino K, et al', 'Prognostic factors and treatment outcomes for anaplastic thyroid carcinoma: ATC Research Consortium of Japan cohort study of 677 patients', 'World J Surg 2012;36(6):1247-54', 'Sugitani', 2012, '10.1007/s00268-012-1437-z'),
    27484330: ('Onoda N, Sugino K, Higashiyama T, et al', 'The Safety and Efficacy of Weekly Paclitaxel Administration for Anaplastic Thyroid Cancer Patients: A Nationwide Prospective Study', 'Thyroid 2016;26(9):1293-9', 'Onoda', 2016, '10.1089/thy.2016.0072'),
    32460234: ('de Ridder M, Nieveen van Dijkum E, Engelsman A, et al', 'Anaplastic thyroid carcinoma: a nationwide cohort study on incidence, treatment and survival in the Netherlands over 3 decades', 'Eur J Endocrinol 2020;183(2):203-209', 'de Ridder', 2020, '10.1530/EJE-20-0080'),
    42081146: ('Singer S, Taylor KJ, Machlah YM, et al', 'Anaplastic thyroid cancer: Cases, incidence, prevalence and survival in Germany', 'Endocrine 2026;91(1)', 'Singer', 2026, '10.1007/s12020-026-04643-2'),
    42179176: ('Mascaró-Baselga P, Rodellar Sanz JM, Nunes da Silva T, et al', 'Real-world outcomes and prognostic factors in anaplastic thyroid cancer: evidence from the REGETNE-Thyroid cohort', 'Oncologist 2026;31(7)', 'Mascaró-Baselga', 2026, '10.1093/oncolo/oyag158'),
    42046902: ('Graf KE, Adam P, Megerle F, et al', 'Outcome of first-line chemotherapy for anaplastic thyroid cancer-a multicenter registry analysis', 'J Clin Endocrinol Metab 2026;111(10):2861-2870', 'Graf', 2026, '10.1210/clinem/dgag177'),
    40897520: ('Kini S, Yildiz V, Mitchell D, et al', 'Immunotherapy in Initial Treatment of Anaplastic Thyroid Cancer: Evaluation of Overall Survival in a National Cancer Database Study', 'Thyroid 2025;35(10):1129-1137', 'Kini', 2025, '10.1177/10507256251372191'),
    39340869: ('Marshall TE, Ibrahim R, Lee-Saxton YJ, et al', 'Disparities in postoperative adjuvant therapy utilization and factors impacting survival among anaplastic thyroid cancer patients', 'Am J Surg 2024;238:115944', 'Marshall', 2024, '10.1016/j.amjsurg.2024.115944'),
    30915116: ('Huang NS, Shi X, Lei BW, et al', 'An Update of the Appropriate Treatment Strategies in Anaplastic Thyroid Cancer: A Population-Based Study of 735 Patients', 'Int J Endocrinol 2019;2019:8428547', 'Huang', 2019, '10.1155/2019/8428547'),
    37804443: ('Abdel-Rahman O, Ghosh S', 'Changes in the outcomes of patients with anaplastic thyroid carcinoma over the past two decades', 'Endocrine 2024;84(1):155-159', 'Abdel-Rahman', 2024, '10.1007/s12020-023-03556-8'),
    38183567: ('Yin Y, Wang L, Huang C', 'Surgery combined with adjuvant radiation and chemotherapy prolonged overall survival in stage IVC anaplastic thyroid cancer: a SEER-based analysis', 'Endocrine 2024;85(1):250-257', 'Yin', 2024, '10.1007/s12020-023-03662-7'),
    29983030: ('Park JW, Choi SH, Yoon HI, et al', 'Treatment outcomes of radiotherapy for anaplastic thyroid cancer', 'Radiat Oncol J 2018;36(2):103-113', 'Park', 2018, '10.3857/roj.2018.00045'),
    32120853: ('Onoda N, Sugitani I, Ito KI, et al', 'Evaluation of the 8th Edition TNM Classification for Anaplastic Thyroid Carcinoma', 'Cancers (Basel) 2020;12(3)', 'Onoda', 2020, '10.3390/cancers12030552'),
    33368530: ('Xiang J, Wang Z, Sun W, et al', 'A relook at the 8th edition of the AJCC TNM staging system of anaplastic thyroid carcinoma: A SEER-based study', 'Clin Endocrinol (Oxf) 2021;94(4):700-710', 'Xiang', 2021, '10.1111/cen.14371'),
    41519753: ('Bonner AB, Chen H, Spencer SA, et al', 'The effect of timing of post-operative radiation on outcomes in anaplastic thyroid cancer', 'Radiat Oncol 2026;21(1):28', 'Bonner', 2026, '10.1186/s13014-026-02787-z'),
    31593317: ('Fan D, Ma J, Bell AC, et al', 'Outcomes of multimodal therapy in a large series of patients with anaplastic thyroid cancer', 'Cancer 2020;126(2):444-452', 'Fan', 2020, '10.1002/cncr.32548'),
    39489425: ('Bronk JK, Augustyn A, Mohamed ASR, et al', 'Patterns of loco-regional progression and patient outcomes after definitive-dose radiation therapy for anaplastic thyroid cancer', 'Radiother Oncol 2025;202:110602', 'Bronk', 2025, '10.1016/j.radonc.2024.110602'),
    40570786: ('Shi Y, Hsu CC, Robbins JR', 'Clinical outcomes for unresectable anaplastic thyroid cancer treated with radiation: Impacts of radiation intent and the percentage of life spent receiving treatment', 'Oral Oncol 2025;167:107447', 'Shi', 2025, '10.1016/j.oraloncology.2025.107447'),
    35521657: ('Lee NY, Riaz N, Wu V, et al', 'A Pilot Study of Durvalumab (MEDI4736) with Tremelimumab in Combination with Image-Guided Stereotactic Body Radiotherapy in the Treatment of Metastatic Anaplastic Thyroid Cancer', 'Thyroid 2022;32(7):799-806', 'Lee', 2022, '10.1089/thy.2022.0050'),
    41935063: ('Capdevila J, Hernando J, Molina-Cerillo J, et al', 'Durvalumab plus tremelimumab for the treatment of patients with progressive, refractory advanced thyroid carcinoma: the phase II GETNE-DUTHY trial', 'Nat Commun 2026;17(1)', 'Capdevila', 2026, '10.1038/s41467-026-71155-y'),
    35026411: ('Subbiah V, Kreitman RJ, Wainberg ZA, et al', 'Dabrafenib plus trametinib in patients with BRAF V600E-mutant anaplastic thyroid cancer: updated analysis from the phase II ROAR basket study', 'Ann Oncol 2022;33(4):406-415', 'Subbiah', 2022, '10.1016/j.annonc.2021.12.014'),
    37059834: ('Subbiah V, Kreitman RJ, Wainberg ZA, et al', 'Dabrafenib plus trametinib in BRAFV600E-mutated rare cancers: the phase 2 ROAR trial', 'Nat Med 2023;29(5):1103-1112', 'Subbiah', 2023, '10.1038/s41591-023-02321-8'),
    39446377: ('Cabanillas ME, Dadu R, Ferrarotto R, et al', 'Anti-Programmed Death Ligand 1 Plus Targeted Therapy in Anaplastic Thyroid Carcinoma: A Nonrandomized Clinical Trial', 'JAMA Oncol 2024;10(12):1672-1680', 'Cabanillas', 2024, '10.1001/jamaoncol.2024.4729'),
    38226606: ('Hamidi S, Iyer PC, Dadu R, et al', 'Checkpoint Inhibition in Addition to Dabrafenib/Trametinib for BRAFV600E-Mutated Anaplastic Thyroid Carcinoma', 'Thyroid 2024;34(3):336-346', 'Hamidi', 2024, '10.1089/thy.2023.0573'),
    32364844: ('Capdevila J, Wirth LJ, Ernst T, et al', 'PD-1 Blockade in Anaplastic Thyroid Carcinoma', 'J Clin Oncol 2020;38(23):2620-2627', 'Capdevila', 2020, '10.1200/JCO.19.02727'),
    42673705: ('Cabanillas ME, Busaidy NL, Zafereo M, et al', 'Lenvatinib plus pembrolizumab for the treatment of patients with non-BRAF mutated anaplastic thyroid cancer: A single center, phase 2 clinical trial', 'Eur J Cancer 2026;246:117013', 'Cabanillas', 2026, '10.1016/j.ejca.2026.117013'),
    41791883: ('Hamidi S, Vodopivec DM, Busaidy NL, et al', 'Real-World Experience with Lenvatinib plus Pembrolizumab in Metastatic BRAF Wild-Type Anaplastic Thyroid Carcinoma', 'Thyroid 2026;36(2):153-161', 'Hamidi', 2026, '10.1177/10507256251409138'),
    35932627: ('Higashiyama T, Sugino K, Hara H, et al', 'Phase II study of the efficacy and safety of lenvatinib for anaplastic thyroid cancer (HOPE)', 'Eur J Cancer 2022;173:210-218', 'Higashiyama', 2022, '10.1016/j.ejca.2022.06.044'),
    33961488: ('Wirth LJ, Brose MS, Sherman EJ, et al', 'Open-Label, Single-Arm, Multicenter, Phase II Trial of Lenvatinib for the Treatment of Patients With Anaplastic Thyroid Cancer', 'J Clin Oncol 2021;39(21):2359-2366', 'Wirth', 2021, '10.1200/JCO.20.03093'),
    41579120: ('Gui L, Zhu H, Tang L, et al', 'Anlotinib Plus Sintilimab for BRAFV600E Negative Unresectable or Metastatic Anaplastic Thyroid Carcinoma: A Single-Center, Single-Arm, Phase 2 Trial', 'Thyroid 2026;36(3):268-277', 'Gui', 2026, '10.1177/10507256261416838'),
    39446365: ('Sehgal K, Pappa T, Shin KY, et al', 'Dual Immune Checkpoint Inhibition in Patients With Aggressive Thyroid Carcinoma: A Phase 2 Nonrandomized Clinical Trial', 'JAMA Oncol 2024;10(12):1663-1671', 'Sehgal', 2024, '10.1001/jamaoncol.2024.4019'),
    36762947: ('Zhao X, Wang JR, Dadu R, et al', 'Surgery After BRAF-Directed Therapy Is Associated with Improved Survival in BRAFV600E Mutant Anaplastic Thyroid Cancer: A Single-Center Retrospective Cohort Study', 'Thyroid 2023;33(4):484-491', 'Zhao', 2023, '10.1089/thy.2022.0504'),
    32761153: ('Maniakas A, Dadu R, Busaidy NL, et al', 'Evaluation of Overall Survival in Patients With Anaplastic Thyroid Carcinoma, 2000-2019', 'JAMA Oncol 2020;6(9):1397-1404', 'Maniakas', 2020, '10.1001/jamaoncol.2020.3362'),
    31319771: ('Wang JR, Zafereo ME, Dadu R, et al', 'Complete Surgical Resection Following Neoadjuvant Dabrafenib Plus Trametinib in BRAFV600E-Mutated Anaplastic Thyroid Carcinoma', 'Thyroid 2019;29(8):1036-1043', 'Wang', 2019, '10.1089/thy.2019.0133'),
    40927298: ('Wächter S, Bartsch DK, Knorrenschild JR, et al', 'Mutation-based, neoadjuvant treatment for advanced anaplastic thyroid carcinoma', 'Front Endocrinol (Lausanne) 2025;16:1619875', 'Wächter', 2025, '10.3389/fendo.2025.1619875'),
    38709445: ('Priantti JN, Rodrigues NMV, de Moraes FCA, et al', 'Efficacy and safety of BRAF/MEK inhibitors in BRAFV600E-mutated anaplastic thyroid cancer: a systematic review and meta-analysis', 'Endocrine 2024;86(1):284-292', 'Priantti', 2024, '10.1007/s12020-024-03845-w'),
    40518758: ('Xu L, Dong X, Deng T, et al', 'The Efficacy and Safety of Pembrolizumab in Anaplastic Thyroid Carcinoma: A Systematic Review and Meta-Analysis', 'Clin Endocrinol (Oxf) 2025;103(3):281-289', 'Xu', 2025, '10.1111/cen.15291'),
    35846304: ('Huang D, Zhang J, Zheng X, et al', 'Efficacy and Safety of Lenvatinib in Anaplastic Thyroid Carcinoma: A Meta-Analysis', 'Front Endocrinol (Lausanne) 2022;13:920857', 'Huang', 2022, '10.3389/fendo.2022.920857'),
    43176661: ('Publik MA, Ceausu MC, Hanzu FA, et al', 'Efficacy and Safety of PD-1-Based Regimens for Anaplastic Thyroid Carcinoma: A Systematic Review and Single-Arm Meta-Analysis', 'Cells 2026;15(23)', 'Publik', 2026, '10.3390/cells15232233'),
    42536275: ('Sugitani I, Kiyota N, Imai H, et al', 'Encorafenib plus binimetinib for BRAF V600-mutated thyroid cancer in Japan: final analysis', 'Int J Clin Oncol 2026;31(10):2223-2233', 'Sugitani', 2026, '10.1007/s10147-026-03129-5'),
    26287849: ('Hyman DM, Puzanov I, Subbiah V, et al', 'Vemurafenib in Multiple Nonmelanoma Cancers with BRAF V600 Mutations', 'N Engl J Med 2015;373(8):726-36', 'Hyman', 2015, '10.1056/NEJMoa1502309'),
    39983078: ('Marczyk VR, Fazeli S, Dadu R, et al', 'NTRK Fusion-Positive Thyroid Carcinoma: From Diagnosis to Targeted Therapy', 'JCO Precis Oncol 2025;9:e2400321', 'Marczyk', 2025, '10.1200/PO.24.00321'),
    36379836: ('Lorimer C, Cheng L, Chandler R, et al', 'Dabrafenib and Trametinib Therapy for Advanced Anaplastic Thyroid Cancer - Real-World Outcomes From UK Centres', 'Clin Oncol (R Coll Radiol) 2023;35(1):e60-e66', 'Lorimer', 2023, '10.1016/j.clon.2022.10.017'),
    41849729: ('Qazi M, Ahsan MD, Telvizian T, et al', 'Therapeutically Targetable Mutational Landscape of Anaplastic Thyroid Cancer', 'JCO Precis Oncol 2026;10(3):e2500655', 'Qazi', 2026, '10.1200/PO-25-00655'),
    25215461: ('Mani N, McNamara K, Lowe N, et al', 'Management of the compromised airway and role of tracheotomy in anaplastic thyroid carcinoma', 'Head Neck 2016;38(1):85-8', 'Mani', 2016, '10.1002/hed.23857'),
    37900643: ('Arora RD, Rao KN, Satpute S, et al', 'Emergency Tracheostomy in Locally Advanced Anaplastic Thyroid Cancer', 'Indian J Surg Oncol 2023;14(3):714-722', 'Arora', 2023, '10.1007/s13193-023-01753-5'),
    27131079: ('Anker CJ, Grossmann KF, Atkins MB, et al', 'Avoiding Severe Toxicity From Combined BRAF Inhibitor and Radiation Treatment: Consensus Guidelines from the Eastern Cooperative Oncology Group (ECOG)', 'Int J Radiat Oncol Biol Phys 2016;95(2):632-46', 'Anker', 2016, '10.1016/j.ijrobp.2016.01.038'),
    33728999: ('Bible KC, Kebebew E, Brierley J, et al', '2021 American Thyroid Association Guidelines for Management of Patients with Anaplastic Thyroid Cancer', 'Thyroid 2021;31(3):337-386', 'Bible', 2021, '10.1089/thy.2020.0944'),
    42721060: ('Califano I, Callegari FM, Cerutti JM, et al', 'Latin American Thyroid Society expert panel consensus on anaplastic thyroid cancer', 'Arch Endocrinol Metab 2026;70(5):e260100', 'Califano', 2026, '10.20945/2359-4292-2026-0100'),
    40350149: ('Lamartina L, Jannin A, Decaussin-Petrucci M, et al', 'ENDOCAN TUTHYREF network consensus recommendations: Anaplastic thyroid cancer', 'Ann Endocrinol (Paris) 2025;86(4):101788', 'Lamartina', 2025, '10.1016/j.ando.2025.101788'),
    38990526: ('Hamidi S, Dadu R, Zafereo ME, et al', 'Initial Management of BRAF V600E-Variant Anaplastic Thyroid Cancer: The FAST Multidisciplinary Group Consensus Statement', 'JAMA Oncol 2024;10(9):1264-1271', 'Hamidi', 2024, '10.1001/jamaoncol.2024.2133'),
    41921121: ('Saba NF, Ismaila N, Adkins D, et al', 'Systemic Treatment of Thyroid Cancer: ASCO Guideline', 'J Clin Oncol 2026;44(14):1349-1372', 'Saba', 2026, '10.1200/JCO-26-00235'),
    35491008: ('Filetti S, Durante C, Hartl DM, et al', 'ESMO Clinical Practice Guideline update on the use of systemic therapy in advanced thyroid cancer', 'Ann Oncol 2022;33(7):674-684', 'Filetti', 2022, '10.1016/j.annonc.2022.04.009'),
    28463585: ('Tuttle RM, Haugen B, Perrier ND', 'Updated American Joint Committee on Cancer/Tumor-Node-Metastasis Staging System for Differentiated and Anaplastic Thyroid Cancer (Eighth Edition): What Changed and Why?', 'Thyroid 2017;27(6):751-756', 'Tuttle', 2017, '10.1089/thy.2017.0102'),
    37474696: ('Ginzberg SP, Gasior JA, Passman JE, et al', 'Disparities in Presentation, Treatment, and Survival in Anaplastic Thyroid Cancer', 'Ann Surg Oncol 2023;30(11):6788-6798', 'Ginzberg', 2023, '10.1245/s10434-023-13945-y'),
    39093805: ('Cao RB, Ge Y, Zhang WX, et al', 'The efficacy and safety of antiangiogenesis tyrosine kinase inhibitors in patients with advanced anaplastic thyroid cancer: A meta-analysis of prospective studies', 'Medicine (Baltimore) 2024;103(31):e38679', 'Cao', 2024, '10.1097/MD.0000000000038679'),
    38988997: ('Wang BC, Lin GH, Kuang BH, et al', 'Emerging chemotherapy-based treatments in anaplastic thyroid cancer: an updated analysis of prospective studies', 'Front Endocrinol (Lausanne) 2024;15:1385747', 'Wang', 2024, '10.3389/fendo.2024.1385747'),
    39658800: ('Limonard A, Zhang J, Inchley J, et al', 'Systematic review and meta-analysis of the efficacy of dabrafenib and trametinib in the multi-modal treatment of anaplastic thyroid cancer', 'J Laryngol Otol 2025;139(6):441-450', 'Limonard', 2025, '10.1017/S0022215124001166'),
    40865971: ('Ning K, Chen Q, Guo Y, et al', 'Efficacy and safety of immunotherapy in anaplastic thyroid carcinoma: a systematic review and meta-analysis', 'Int J Surg 2026;112(1):1708-1721', 'Ning', 2026, '10.1097/JS9.0000000000003301'),
    40075624: ('Tunio MA, Hinder D, Emery B, et al', 'Modern Therapeutic Approaches in Anaplastic Thyroid Cancer: A Meta-Analytic Review of Randomised and Single Arm Studies on Efficacy and Survival', 'Cancers (Basel) 2025;17(5)', 'Tunio', 2025, '10.3390/cancers17050777'),
    22774206: ('Bible KC, Suman VJ, Menefee ME, et al', 'A multiinstitutional phase 2 trial of pazopanib monotherapy in advanced anaplastic thyroid cancer', 'J Clin Endocrinol Metab 2012;97(9):3179-84', 'Bible', 2012, '10.1210/jc.2012-1520'),
    41016492: ('Beddok A, Morvan JB, Boudin L, et al', 'The Role of External Beam Radiation Therapy in Thyroid Cancer Management: A Scoping Review', 'Int J Radiat Oncol Biol Phys 2026;124(1):70-91', 'Beddok', 2026, '10.1016/j.ijrobp.2025.09.050'),
    39207088: ('Bhuvana J, Shivhare V, Rath S, et al', 'The current role of adjuvant radiotherapy in management of medullary thyroid carcinoma: A single institute analysis', 'J Cancer Res Ther 2025;21(1):16-21', 'Bhuvana', 2025, '10.4103/jcrt.jcrt_1174_23'),
    38009416: ('Maniakas A, Sullivan A, Hu MI, et al', 'Decreasing utilization for postoperative radiation therapy in locoregionally advanced medullary thyroid cancer', 'Head Neck 2024;46(2):328-335', 'Maniakas', 2024, '10.1002/hed.27584'),
    31778360: ('Kukulska A, Krajewska J, Kolosza Z, et al', 'The role of postoperative adjuvant radiotherapy in the local control in medullary thyroid carcinoma', 'Endocr Connect 2020;9(1):1-8', 'Kukulska', 2020, '10.1530/EC-19-0387'),
    35116326: ('Huang S, Zhong J, Zhang Z, et al', 'Prognosis of radiotherapy in medullary thyroid carcinoma patients without distant metastasis', 'Transl Cancer Res 2021;10(11):4714-4726', 'Huang', 2021, '10.21037/tcr-21-1179'),
    9005145: ('Fife KM, Bower M, Harmer CL', 'Medullary thyroid cancer: the role of radiotherapy in local control', 'Eur J Surg Oncol 1996;22(6):588-91', 'Fife', 1996, '10.1016/s0748-7983(96)92294-5'),
    39015176: ('Leboulleux S, Kapiteijn E, Litière S, et al', 'Safety and efficacy of nintedanib as second-line therapy for patients with differentiated or medullary thyroid cancer progressing after first-line therapy. A randomized phase II study of the EORTC Endocrine Task Force (protocol 1209-EnTF)', 'Front Endocrinol (Lausanne) 2024;15:1403687', 'Leboulleux', 2024, '10.3389/fendo.2024.1403687'),
    38009200: ('Subbiah V, Hu MI, Mansfield AS, et al', 'Pralsetinib in Patients with Advanced/Metastatic Rearranged During Transfection (RET)-Altered Thyroid Cancer: Updated Efficacy and Safety Data from the ARROW Study', 'Thyroid 2024;34(1):26-40', 'Subbiah', 2024, '10.1089/thy.2023.0363'),
    34118198: ('Subbiah V, Hu MI, Wirth LJ, et al', 'Pralsetinib for patients with advanced or metastatic RET-altered thyroid cancer (ARROW): a multi-cohort, open-label, registrational, phase 1/2 study', 'Lancet Diabetes Endocrinol 2021;9(8):491-501', 'Subbiah', 2021, '10.1016/S2213-8587(21)00120-0'),
    38261313: ('Zheng X, Fang M, Fan Y, et al', 'Efficacy and safety of pralsetinib in Chinese advanced RET-mutant medullary thyroid cancer patients', 'Endocr Relat Cancer 2024;31(4)', 'Zheng', 2024, '10.1530/ERC-23-0134'),
    40828665: ('Elisei R, Wirth LJ, Capdevila J, et al', 'Patient-Reported Tolerability of Selpercatinib Compared to Cabozantinib/Vandetanib: A Secondary Analysis of the LIBRETTO-531 Randomized-Controlled Trial in RET-Mutant Medullary Thyroid Cancer', 'Thyroid 2025;35(10):1162-1172', 'Elisei', 2025, '10.1177/10507256251367352'),
    41467761: ('Del Rivero J, Donahue RN, Marte JL, et al', 'A phase 2 study of GI-6207 in patients with recurrent medullary thyroid cancer', 'Oncologist 2026;31(2)', 'Del Rivero', 2026, '10.1093/oncolo/oyaf429'),
    41709229: ('Abdlkadir AS, Al-Adhami D, Shi H, et al', 'Safety and efficacy of peptide receptor radionuclide therapy for advanced medullary thyroid cancer: a systematic review and meta-analysis', 'Thyroid Res 2026;19(1):7', 'Abdlkadir', 2026, '10.1186/s13044-026-00290-x'),
    34016077: ('Maghsoomi Z, Emami Z, Malboosbaf R, et al', 'Efficacy and safety of peptide receptor radionuclide therapy in advanced radioiodine-refractory differentiated thyroid cancer and metastatic medullary thyroid cancer: a systematic review', 'BMC Cancer 2021;21(1):579', 'Maghsoomi', 2021, '10.1186/s12885-021-08257-x'),
    31755622: ('Parghane RV, Naik C, Talole S, et al', 'Clinical utility of 177 Lu-DOTATATE PRRT in somatostatin receptor-positive metastatic medullary carcinoma of thyroid patients with assessment of efficacy, survival analysis, prognostic variables, and toxicity', 'Head Neck 2020;42(3):401-416', 'Parghane', 2020, '10.1002/hed.26024'),
    34379772: ('Hayes AR, Crawford A, Al Riyami K, et al', 'Metastatic Medullary Thyroid Cancer: The Role of 68Gallium-DOTA-Somatostatin Analogue PET/CT and Peptide Receptor Radionuclide Therapy', 'J Clin Endocrinol Metab 2021;106(12):e4903-e4916', 'Hayes', 2021, '10.1210/clinem/dgab588'),
    36723881: ('Liu Q, Kulkarni HR, Zhao T, et al', 'Peptide Receptor Radionuclide Therapy in Patients With Advanced Progressive Medullary Thyroid Cancer: Efficacy, Safety, and Survival Predictors', 'Clin Nucl Med 2023;48(3):221-227', 'Liu', 2023, '10.1097/RLU.0000000000004539'),
    30953466: ('Beukhof CM, Brabander T, van Nederveen FH, et al', 'Peptide receptor radionuclide therapy in patients with medullary thyroid carcinoma: predictors and pitfalls', 'BMC Cancer 2019;19(1):325', 'Beukhof', 2019, '10.1186/s12885-019-5540-5'),
    41136893: ('Bilgic S, Nazari A, Sağer MS, et al', 'Anatomical-biochemical discordance and prognostic role of bone metastases in advanced MTC treated with [¹⁷⁷Lu]Lu-DOTA-TATE', 'BMC Cancer 2025;25(1):1644', 'Bilgic', 2025, '10.1186/s12885-025-15101-z'),
    32371670: ('Satapathy S, Mittal BR, Sood A, et al', 'Efficacy and safety of concomitant 177Lu-DOTATATE and low-dose capecitabine in advanced medullary thyroid carcinoma: a single-centre experience', 'Nucl Med Commun 2020;41(7):629-635', 'Satapathy', 2020, '10.1097/MNM.0000000000001205'),
    31519804: ('Rottenburger C, Nicolas GP, McDougall L, et al', 'Cholecystokinin 2 Receptor Agonist 177Lu-PP-F11N for Radionuclide Therapy of Medullary Thyroid Carcinoma: Results of the Lumed Phase 0a Study', 'J Nucl Med 2020;61(4):520-526', 'Rottenburger', 2020, '10.2967/jnumed.119.233031'),
    42981561: ('Shi X, Liu Q, Xu B, et al', 'International Initiative on a Refined Staging System for Medullary Thyroid Cancer: A Multinational Multicenter Study', 'J Clin Oncol 2026;44(36):3615-3627', 'Shi', 2026, '10.1200/JCO-26-01146'),
    40081320: ('Shen C, Du Y, Xiang S, et al', 'Revised Perspective on the AJCC Staging System for Medullary Thyroid Cancer: A Study of Two Nationwide Cohorts', 'J Natl Compr Canc Netw 2025;23(4)', 'Shen', 2025, '10.6004/jnccn.2024.7095'),
    40288439: ('Lasolle H, Do Cao C, Lamartina L, et al', 'ENDOCAN-TUTHYREF network consensus recommendations. Refractory medullary thyroid cancer', 'Ann Endocrinol (Paris) 2025;86(4):101733', 'Lasolle', 2025, '10.1016/j.ando.2025.101733'),
    41104970: ('Huang NS, Chen JY, Wei WJ, et al', 'Personalized treatment of 95 poorly differentiated thyroid cancer/anaplastic thyroid cancer in 2019-2023', 'Eur Thyroid J 2025;14(6)', 'Huang', 2025, '10.1530/ETJ-24-0371'),
    42804425: ('Brandenburg T, Machlah YM, Srasra LM, et al', 'Clinical outcomes of pembrolizumab combination therapy in heavily pretreated PDTC and anaplastic thyroid cancer', 'Eur Thyroid J 2026;15(5)', 'Brandenburg', 2026, '10.1530/ETJ-26-0053'),
}


def C(p, pre=""):
    """Citation line with links, from the PubMed record."""
    au, ti, jr, first, year, doi = CIT[p]
    if "<" in doi:
        doi = None
    return f"{pre}{au}. {ti}. {jr}." + sp(PL(ti, first, year, pmid=p, doi=doi))


def R(*ps):
    """'Read at' links to PubMed abstracts."""
    if len(ps) == 1:
        return [("PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{ps[0]}/")]
    return [(f"PubMed abstract ({CIT[p][3]} {CIT[p][4]})", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in ps]


def F(pmc, label="PMC full text"):
    return [(label, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/")]


def K(p, label):
    """Supporting paper of a guideline."""
    au, ti, jr, first, year, doi = CIT[p]
    return GR(label, ti, first, year, pmid=p)


A = "Thyroid/Anaplastic"
M = "Thyroid/Medullary"

# ===================================================================== ANAPLASTIC: epidemiology, biology, staging

EPI = E("Population registries: Germany, the Netherlands, USA", "incidence and survival, all stages", [
    ("Germany 2011-2022: 2127 new cases (924 men, 1203 women), about 2 per million inhabitants a year; 5-year relative survival 11% (2020-2022) to 15% (2017-2019), with no change over time.", [C(42081146)]),
    ("Netherlands 1989-2016: 812 patients; incidence 0.18 per 100 000, rising 1.3% a year (95% CI 0.4-2.1%). Median OS 2.2 months; 1-year survival 12%, or 21.6% without distant metastases.", [C(32460234)]),
    ("SEER (USA) 2004-2020: 1804 patients; 1-year OS 25% for 2017-2020 vs 15% for 2011-2016 and 19% for 2004-2010. HR for diagnosis in 2011-2016 vs 2017-2020 1.251 (1.103-1.419).", [C(37804443)]),
    ("NCDB (USA) 2004-2020: 5359 patients, 58% women; unadjusted 1-year survival 23%.", [C(37474696)]),
], read=R(42081146, 32460234, 37804443, 37474696), tags=[REG, ABS])

EPI_MDACC = E("MD Anderson 2000-2019 (Maniakas)", "overall survival by period, one referral centre", [
    "Retrospective cohort, 479 patients: stage IVA 11%, IVB 36%, IVC 53%.",
    C(32761153),
    "Median OS 9.5 months. 1-year OS 35% (2000-2013), 47% (2014-2016) and 59% (2017-2019); 2-year 18%, 25% and 42%. HR 0.50 (95% CI 0.38-0.67) for the last vs the first period.",
    "Associated with better OS: targeted therapy (HR 0.49, 0.39-0.63), immunotherapy added to targeted therapy (HR 0.58, 0.36-0.94) and surgery after neoadjuvant BRAF-directed therapy (HR 0.29, 0.10-0.78; n=20, 1-year survival 94%).",
], read=R(32761153), tags=[RETRO, ABS])

EPI_CHECK = HTML("after:Epidemiology", "<h4>Check: sex ratio and age</h4><p>The list above gives F&gt;M 3:1 and a mean age of 65. The series cited on this page show less of a female excess and older patients: "
    "SEER 1973-2000 had 345 women and 171 men with a mean age of 71.3 years (" + a("https://pubmed.ncbi.nlm.nih.gov/15739211/", "Kebebew 2005") + "); the Mayo Clinic series had a female-to-male ratio of 1.5:1 and a mean age of 67 ("
    + a("https://pubmed.ncbi.nlm.nih.gov/11742333/", "McIver 2001") + "); German registries 2011-2022 counted 1203 women and 924 men (" + a("https://pubmed.ncbi.nlm.nih.gov/42081146/", "Singer 2026") + ").</p>")

GENES = E("AACR GENIE (Qazi 2026) and NTRK series (Marczyk 2025)", "treatable alterations in anaplastic tumours", [
    ("350 tumour samples: at least one alteration in a potentially targetable pathway in 72.0%; MAPK genes (BRAF, KRAS, NRAS, EIF1AX) 57.7%, PI3K/Akt/mTOR 26.6%, homologous recombination genes 8.0%, mismatch repair genes 3.7%.", [C(41849729)]),
    ("65 patients with NTRK fusion-positive thyroid cancer, 7 of them anaplastic: responses of anaplastic tumours to a single TRK inhibitor were short-lived, with solvent-front mutations as the main resistance mechanism.", [C(39983078)]),
    "BRAF V600E is present in about 45% of anaplastic tumours according to the 2024 BRAF/MEK inhibitor meta-analysis (Priantti, see the systemic treatment box below), so BRAF status is needed before the first treatment is chosen.",
], read=R(41849729, 39983078, 38709445), tags=[RETRO, ABS])

STAGE_HTML = HTML("after:Staging", """<h4>AJCC/UICC 8th edition for anaplastic carcinoma</h4>
<p>All anaplastic carcinomas remain stage IV. In the 7th edition every anaplastic tumour was T4 (T4a inside the thyroid, T4b beyond it). The 8th edition uses the same T categories as differentiated cancer, and positive nodes alone now make the stage IVB.</p>
<table>
<tr><th>Stage</th><th>TNM</th><th>Meaning</th></tr>
<tr><td>IVA</td><td>T1-T3a N0 M0</td><td>Confined to the thyroid, no nodes</td></tr>
<tr><td>IVB</td><td>T3b-T4 any N M0, or any T N1 M0</td><td>Gross extension beyond the thyroid and/or regional nodes</td></tr>
<tr><td>IVC</td><td>Any T, any N, M1</td><td>Distant metastases</td></tr>
</table>
<p>The T categories (T1 2 cm or less; T2 more than 2 to 4 cm; T3a more than 4 cm, all inside the thyroid; T3b strap muscles; T4a and T4b deeper invasion) are listed on the """ + wiki("Thyroid/Staging", "staging page") + """.</p>
<p class="src">Read at: """ + a("https://guidelinecentral.com/guideline/7119/pocket-guide/9959", "ATA 2021 pocket guide (Guideline Central)") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5467103/", "Tuttle 2017 (PMC)") + """. Tuttle RM, Haugen B, Perrier ND. Thyroid 2017;27(6):751-756.""" + sp(PL("Updated American Joint Committee on Cancer/Tumor-Node-Metastasis Staging System for Differentiated and Anaplastic Thyroid Cancer (Eighth Edition): What Changed and Why?", "Tuttle", 2017, pmid=28463585, doi="10.1089/thy.2017.0102")) + "</p>")

STAGE_VAL = E("Validation of the 8th edition: Japan (Onoda) and SEER (Xiang)", "7th vs 8th edition in the same patients", [
    ("Japan, 757 patients: median OS 15.8 months in stage IVA (only 5.9% of patients), 6.1 months in IVB (55.7%) and 2.8 months in IVC. The HR for IVB vs IVA rose from 1.1 to 2.1 with the revision; 63 patients moved from IVA to IVB because of nodes.", [C(32120853)]),
    ("SEER 2004-2015, 669 patients: the new T categories separated survival better (explained variation 3.53% vs 1.72%); the stage groups performed the same (10.69% vs 10.73%). The authors question whether nodes should define the stage.", [C(33368530)]),
], read=R(32120853, 33368530), tags=[REG, ABS])

# ===================================================================== ANAPLASTIC: guidelines

ATA_SRC = ("Bible KC, Kebebew E, Brierley J, et al. Thyroid 2021;31(3):337-386." + sp(PL(CIT[33728999][1], "Bible", 2021, pmid=33728999, doi="10.1089/thy.2020.0944"))
    + ". Recommendations and grades read at " + a("https://guidelinecentral.com/guideline/7119", "Guideline Central (ATA summary)") + "; dose examples at "
    + a("https://guidelinecentral.com/guideline/7119/pocket-guide/9959", "the ATA pocket guide") + ". Evidence for nearly all recommendations was graded low. The radiotherapy chapter of the full text was not reached, so target volumes and dose constraints are not given here, and the supporting papers named were chosen from those on this page, not from the guideline's reference list.")

G_ATA = G("after:Treatment", "Guideline: ATA anaplastic thyroid cancer 2021", [
    ("After R0 or R1 resection (14):", "Good performance status, no metastases and a wish for aggressive treatment: IMRT with standard fractionation and concurrent systemic therapy."
        + refs(K(31593317, "MSKCC 2020"), K(32011055, "NCDB 2020"), K(27014798, "Kwon 2016")), "Strong, low-quality evidence"),
    ("After R2 resection or unresectable, M0 (15):", "IMRT with standard fractionation and systemic therapy; with a BRAF V600E mutation, BRAF/MEK inhibitors are an alternative."
        + refs(K(28026871, "NCDB 2017"), K(31593317, "MSKCC 2020")), "Strong, low-quality evidence"),
    ("Technique (17):", "IMRT whenever radiotherapy is given, postoperative or for unresectable disease." + refs(K(19885924, "MD Anderson 2010"), K(29983030, "Park 2018")), "Strong, low-quality evidence"),
    ("Concurrent chemotherapy (18):", "With definitive-intent radiotherapy: a taxane, with or without doxorubicin or a platinum drug.", "Strong, low-quality evidence"),
    ("Timing:", "Radiotherapy should start no later than 6 weeks after surgery; chemotherapy can start within 1 week of surgery once healing allows.", "Good practice statement"),
    ("Doses given as examples:", "Definitive: from 50 Gy in 20 fractions to 70 Gy in 35 fractions, with 66 Gy in 33 as the usual neck schedule; accelerated hyperfractionation 60 Gy in 40 fractions twice daily over 4 weeks. Palliative: 20 Gy in 5 or 30 Gy in 10 fractions.", "Definitions, not graded"),
    ("Poor performance status:", "Palliative or preventive locoregional radiotherapy is preferred to high-dose radiotherapy.", "Good practice statement"),
    ("BRAF V600E, unresectable stage IVB (21):", "When radiotherapy is feasible, chemoradiotherapy and neoadjuvant dabrafenib plus trametinib are alternatives for the first treatment.", "Conditional, low-quality evidence"),
    ("Low burden of metastases, no BRAF mutation (22):", "Radiotherapy with concurrent chemotherapy should be considered to keep the airway open.", "Strong, low-quality evidence"),
    ("Brain and bone metastases (26, 28-31):", "Brain MRI at diagnosis; referral to neurosurgery and radiation oncology for brain metastases. Palliative radiotherapy for bone metastases, after orthopaedic fixation where a weight-bearing bone or the cord is at risk. Bone-modifying drugs are a conditional suggestion.", "Strong (drugs: conditional), low-quality evidence"),
    ("Surgery (12, 16):", "Resection for stage IVA/IVB when R0/R1 is expected; reconsider surgery when radiotherapy or systemic therapy makes the tumour resectable. Radical resection of larynx, trachea or oesophagus is generally discouraged (13).", "Strong, low-quality evidence"),
    ("Systemic therapy (19, 20, 23, 24):", "Dabrafenib plus trametinib for BRAF V600E-mutated stage IVC, and for unresectable IVB when radiotherapy is declined (strong). Early chemotherapy as a bridge until mutation results arrive (conditional). TRK or RET inhibitors for fusions, and checkpoint inhibitors with high PD-L1, in stage IVC (conditional).", "Low or very low-quality evidence"),
    ("Tracheostomy:", "Not advised as a precaution when the airway is not under threat.", "Good practice statement"),
], ATA_SRC)

G_S3 = G("after:Treatment", "Guideline: German S3 thyroid cancer 2025 (anaplastic chapter)", [
    ("After R0 or R1 resection (9.8):", "Good performance status and no metastases: offer IMRT with normal fractionation and concurrent systemic therapy.", "Consensus-based (EK), 100%"),
    ("Start (9.9):", "As soon as the patient has recovered from neck surgery, as a rule 2-3 weeks after the operation.", "EK, 100%"),
    ("Technique (9.10):", "IMRT for inoperable and postoperative treatment.", "EK, 95.7%"),
    ("Concurrent chemotherapy (9.11):", "With 50 Gy or more, a taxane and/or an anthracycline and/or a platinum drug.", "EK, 100%"),
    ("Poor performance status (9.12):", "Preferably palliative locoregional radiotherapy with a reduced dose.", "EK, 100%"),
    ("After R2 resection, M0 (9.19):", "IMRT with normal fractionation and systemic therapy; BRAF/MEK inhibitors are an alternative with a BRAF mutation.", "EK, 100%"),
    ("Unresectable with BRAF V600E (9.14, 9.15):", "Neoadjuvant targeted therapy, then surgery if the tumour becomes resectable and benefit is expected.", "EK, 100%"),
    ("Dose (text):", "40-70 Gy is usual; a shorter overall time is the aim. Twice-daily treatment only within intensified chemoradiotherapy protocols; split-course pre- and postoperative radiotherapy is not recommended."
        + refs(K(28026871, "NCDB 2017"), K(29983030, "Park 2018"), K(12085174, "Sweden 2002"), K(15519785, "Gustave Roussy 2004"), K(31593317, "MSKCC 2020"), K(27014798, "Kwon 2016"), K(29719407, "Xia 2018")), "Text, not graded"),
    ("Tracheostomy (9.17):", "Avoid a prophylactic tracheostomy.", "EK, 100%"),
], "German Guideline Program in Oncology, S3 guideline Thyroid Cancer, chapter 9 (recommendations dated 2025). Read at: "
   + a("https://hub.leitlinienprogramm-onkologie.de/leitlinie/thyroid-cancer/anaplastisches-schilddruesenkarzinom", "guideline hub (English version)") + ". All recommendations listed are expert consensus; the percentage is the agreement printed.")

G_LATS = G("after:Treatment", "Guideline: Latin American Thyroid Society 2026", [
    ("After R0/R1 resection (24, 25):", "Postoperative EBRT should be indicated for all patients; radiosensitising chemotherapy is recommended with it.", "should = 100% agreement; is recommended = 70% or more"),
    ("Unresectable (26):", "EBRT should be part of treatment, for regional control and symptoms.", "should"),
    ("Dose and technique (text):", "60 Gy in 2 Gy fractions is the most standard schedule; below 50 Gy is not recommended; IMRT is preferred, but lack of it should not delay treatment. Hypofractionation may be considered with a poor performance status; hyperfractionation is not recommended."
        + refs(K(28026871, "NCDB 2017"), K(32899355, "Oliinyk 2020")), "Text"),
    ("BRAF V600E (20, 28, 34):", "Dabrafenib plus trametinib started promptly; neoadjuvant use should be strongly considered when unresectable; adding pembrolizumab is recommended.", "as worded"),
    ("Tracheostomy (23):", "Elective tracheostomy should not be done routinely.", "should"),
], C(42721060) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13560782/", "PMC full text (first part)") + ". An erratum was published in October 2026 (not read). The supporting papers named were chosen from those on this page.")

G_OTHER = G("after:Treatment", "Guidelines: ASCO 2026, ESMO 2022, FAST 2024, NCCN and others", [
    ("ASCO 2026, radiotherapy:", "The guideline covers systemic treatment only.", ""),
    ("ASCO 2026, BRAF V600E:", "Dabrafenib plus trametinib should be offered first; pembrolizumab may be added, first or later.", "should / may"),
    ("ASCO 2026, other tumours:", "NTRK or RET fusion: a TRK inhibitor or selpercatinib may be offered. No target: lenvatinib with or without pembrolizumab, or ipilimumab plus nivolumab, may be offered. Chemotherapy should not be the first choice outside a trial in candidates for targeted or multikinase drugs.", "should / may"),
    ("ESMO 2022 update:", "IMRT is the recommended radiotherapy technique, preferably within 3 weeks of surgery (footnote of the treatment algorithm). Dabrafenib plus trametinib for BRAF V600E.", "ESCAT I-B (drugs); radiotherapy not graded"),
    ("FAST group 2024 (MD Anderson):", "Expert consensus on BRAF V600E disease: rapid BRAF testing and sequential treatment, with immunotherapy added to BRAF/MEK inhibitors and a neoadjuvant approach (abstract read).", "Expert consensus"),
    ("NCCN:", "As quoted in a 2026 NCDB paper, adjuvant radiotherapy should ideally start 2-3 weeks after surgery. The anaplastic pages themselves were not read.", "Not read"),
    ("UK (NICE NG230) and France:", "The NICE recommendations read cover differentiated cancer; no anaplastic recommendation was seen. The ENDOCAN-TUTHYREF consensus 2025 has chapters on neck radiotherapy, but only its abstract is open.", "Not read"),
], "ASCO: " + C(41921121) + " Read through " + a("https://www.guidelinecentral.com/insights/may-2026-anaplasticthyroidcancer-guideline-sidebyside/", "Guideline Central's comparison of ATA and ASCO")
   + " (evidence quality and strength are not printed there; the JCO text could not be opened). ESMO: " + C(35491008) + " Read at " + a("https://iris.unipv.it//retrieve/handle/11571/1513561/672305/esmo%20locati.pdf", "University of Pavia repository")
   + ". FAST: " + C(38990526) + " NCCN quote: " + a("https://pubmed.ncbi.nlm.nih.gov/41519753/", "Bonner 2026") + ". NICE: " + a("https://www.nice.org.uk/guidance/ng230/resources/thyroid-cancer-assessment-and-management-pdf-66143889414853", "NG230") + ". ENDOCAN: " + C(40350149))

TREAT_CHECK = HTML("after:Treatment", "<h4>Check: hyperfractionated radiotherapy with doxorubicin</h4><p>The text below names hyperfractionated radiotherapy with doxorubicin (60 Gy in 40 fractions over 4 weeks) as the treatment of choice. "
    "Current guidelines recommend IMRT with standard fractionation and concurrent systemic therapy, usually a taxane (" + a("https://guidelinecentral.com/guideline/7119", "ATA 2021") + "; "
    + a("https://hub.leitlinienprogramm-onkologie.de/leitlinie/thyroid-cancer/anaplastisches-schilddruesenkarzinom", "German S3 2025") + "). The ATA still lists 60 Gy in 40 twice-daily fractions as an example of an altered schedule. "
    "BRAF V600E testing now comes before the choice of first treatment.</p>")

# ===================================================================== ANAPLASTIC: randomised trials

RTOG0912 = E("NRG/RTOG 0912 (USA; NCT01236547)", "IMRT and weekly paclitaxel with pazopanib vs placebo, any stage", [
    "Randomised, double-blind phase II, 34 centres, 2014-2016; 89 enrolled, 71 eligible (36 vs 35), 37% with metastases. IMRT 66 Gy in 33 fractions with weekly paclitaxel 50 mg/m2, after 2-3 weeks of paclitaxel 80 mg/m2; pazopanib 400 mg, then 300 mg with radiotherapy. Primary endpoint OS.",
    C(36681089),
    ("Outcomes (pazopanib vs placebo), median follow-up 2.9 years:", [
        "Median OS 5.7 (95% CI 4.0-12.8) vs 7.3 months (4.3-10.6); HR 0.86 (0.52-1.43), one-sided p=0.28. 1-year OS 37.1% vs 29.0%.",
        "Locoregional failure at 1 year 28.6% vs 33.6%, HR 1.22 (0.55-2.67), p=0.69. Objective response 30.4% vs 33.3%.",
        "Without metastases, post hoc: OS HR 0.65 (0.32-1.31); interaction p=0.23.",
    ]),
    "Delivery: at least 95% of the 66 Gy reached in 72% and 69%.",
    "Toxicity: grade 3-5 in 88.9% vs 85.3%; dysphagia 36% vs 29%, dermatitis 22% vs 38%, raised ALT 33% vs none. One treatment-related death in each arm.",
    "Conclusion: pazopanib did not improve OS. This is the only randomised trial of a radiotherapy-based treatment found in anaplastic thyroid cancer; it did not test radiotherapy itself.",
], read=R(36681089) + F("PMC9969528"), tags=[RP2])

FACT = E("FACT (international)", "carboplatin and paclitaxel with vs without fosbretabulin, advanced disease", [
    "Randomised 2:1, open label, phase II; stopped for slow accrual at 80 of 180 planned patients (55 vs 25). Paclitaxel 200 mg/m2 and carboplatin AUC 6 every 3 weeks, 6 cycles. Primary endpoint OS.",
    C(23721245),
    "Median OS 5.2 months (95% CI 3.1-9.0) with vs 4.0 months (2.8-6.2) without fosbretabulin; HR 0.73 (0.44-1.21), p=0.22. 1-year survival 26% vs 9%. No difference in PFS.",
    "Toxicity: more grade 1-2 hypertension and grade 3-4 neutropenia with fosbretabulin.",
    "Conclusion: OS was not significantly better; the regimen was well tolerated.",
], read=R(23721245), tags=[RP2, ABS])

VPA = E("Valproic acid trial (Italy; EudraCT 2008-005221-11)", "weekly paclitaxel with vs without valproic acid", [
    "Randomised phase II/III, 5 centres, 25 patients (11 vs 14). Paclitaxel 80 mg/m2 weekly, valproic acid 1000 mg a day. Primary endpoints OS and progression.",
    C(27766105),
    "Median OS 122 vs 148 days (p=0.9); time to progression 48 vs 51 days (p=0.6).",
    "Conclusion: no effect of valproic acid on survival or progression.",
], read=R(27766105) + F("PMC5059567"), tags=["Randomised"])

ECOG = E("ECOG trial (Shimaoka 1985)", "doxorubicin vs doxorubicin plus cisplatin, advanced thyroid cancer of all types", [
    "Randomised, stratified by histology; 92 entered, 84 evaluable (41 vs 43). Not limited to anaplastic cancer; the abstract gives no separate anaplastic figures.",
    C(3902203),
    "Response 17% (no complete response) with doxorubicin vs 26% (5 complete responses) with the combination; overall response p&gt;0.1, complete response p=0.03. Four of the 5 complete responders lived more than 2 years.",
    "Toxicity: life-threatening in 2 vs 5 patients, none fatal.",
], read=R(3902203), tags=["Randomised", ABS])

# ===================================================================== ANAPLASTIC: systemic, BRAF and neoadjuvant

NEO_DTP = E("Neoadjuvant dabrafenib, trametinib and pembrolizumab (USA; NCT04675710)", "BRAF V600E-mutated stage IVB or IVC, then surgery", [
    "Single-arm phase II, several centres, September 2021 to January 2025; 42 enrolled, 36 in the analysis (3 not evaluable, 3 awaiting surgery). Primary endpoints: R0/R1 resection and OS.",
    "ASCO Annual Meeting 2025, abstract 6008. J Clin Oncol 2025;43(suppl 16):6008." + sp(PL("Neoadjuvant pembrolizumab in combination with dabrafenib and trametinib (DTP) for BRAF V600E-mutated anaplastic thyroid cancer (BRAFm-ATC): A multicenter phase 2 trial", "Zafereo", 2025, doi="10.1200/JCO.2025.43.16_suppl.6008")),
    ("Outcomes:", [
        "Surgery in 30 of 36 (83%); R0/R1 in 29 of 30 (97%).",
        "No anaplastic cancer left in the specimen in 20 of 30 (67%); 2-year OS 69% in these patients vs 22% with residual anaplastic cancer (p=0.02).",
        "Median OS 20 months (95% CI 12.6-not reached), 2-year OS 48%. Median PFS 13.9 months (7.5-not reached), 2-year 36%.",
        "Neck radiotherapy after surgery in 11 of 30 (37%).",
    ]),
    "Toxicity: grade 5 events in 8 of 36 (22%); one judged possibly (duodenal perforation) and one probably related (kidney injury with sepsis).",
    "Congress and press reports differ slightly (the MD Anderson press release gives 40 patients analysed and resection in 74%). No full paper was found up to December 2026.",
], read=[("OncoDaily", "https://oncodaily.com/oncolibrary/301603"), ("HMP Global, ASCO 2025", "https://www.hmpgloballearningnetwork.com/site/onc/conference-coverage/neoadjuvant-pembrolizumab-plus-dabrafenib-and-trametinib-improved"),
         ("MD Anderson press release", "https://www.mdanderson.org/newsroom/asco--pre-surgical-combination-therapy-boosts-survival-in-patien.h00-159776445.html")], tags=[SA2, CONG])

NEO_RETRO = E("Surgery after BRAF-directed therapy (MD Anderson; Zhao 2023, Wang 2019)", "BRAF V600E-mutated, stage IVB-IVC", [
    ("57 patients 2017-2021, 65% stage IVC. 12-month OS 93.6% (95% CI 84.9-100) with BRAF-directed therapy then surgery (n=32), 74.1% (48.7-99.5) with surgery first (n=12) and 38.5% (12.1-64.9) without later surgery (n=13). 12-month PFS 84.4%, 50% and 15.4%.", [C(36762947)]),
    ("First six patients: complete resection in all, then chemoradiotherapy; locoregional control 100%, 1-year OS 83%, two deaths from distant metastases.", [C(31319771)]),
    "The authors point to selection bias: patients who respond are the ones who reach surgery.",
], read=R(36762947, 31319771), tags=[RETRO, ABS])

NEO_DE = E("Neoadjuvant treatment by mutation (W&auml;chter 2025)", "BRAF V600E-mutated or not, stage IVB and limited IVC", [
    "12 patients treated 2021-2024: lenvatinib plus pembrolizumab without, or dabrafenib plus trametinib with, a BRAF V600E mutation (n=2), for 4-6 weeks.",
    C(40927298),
    "Tumour regression in 8, resection in 9 (R0 2, R1 6, R2 1). Tracheal fistula in 2 patients during treatment. Median OS 9 months, PFS 3 months.",
], read=R(40927298), tags=[RETRO, ABS])

ROAR = E("ROAR, final results (NCT02034110)", "dabrafenib plus trametinib, BRAF V600E-mutated unresectable or metastatic disease", [
    "Single-arm phase II basket trial; 36 patients in the anaplastic cohort. Dabrafenib 150 mg twice daily and trametinib 2 mg daily.",
    C(35026411),
    C(37059834, "Final report, all cohorts: "),
    "Response 56% (95% CI 38.1-72.1), 3 complete; median duration of response 14.4 months. Median PFS 6.7 and OS 14.5 months; OS 51.7% at 12 and 31.5% at 24 months.",
    "Outside trials: 17 UK patients had a median OS of 6.9 and PFS of 4.7 months. " + C(36379836),
], read=R(35026411, 37059834, 36379836), tags=[SA2, ABS])

DTP_RETRO = E("Pembrolizumab added to dabrafenib and trametinib (MD Anderson; Hamidi 2024)", "BRAF V600E-mutated, first-line targeted therapy", [
    "Retrospective, 71 patients: 23 with dabrafenib and trametinib, 48 with pembrolizumab as well, first or at progression.",
    C(38226606),
    "Median OS 17.0 (95% CI 11.9-22.1) vs 9.0 months (4.5-13.5), p=0.037; median PFS 11.0 vs 4.0 months, p=0.049, when all three were given first. In 23 patients who also had surgery, median OS was 63.0 months (15.5-110.5).",
    "Immune-related adverse events in 32.4%.",
], read=R(38226606), tags=[RETRO, ABS])

ENCO = E("Other BRAF-directed trials: encorafenib plus binimetinib (Japan), vemurafenib", "BRAF V600-mutated thyroid cancer; small anaplastic subgroups", [
    ("Encorafenib plus binimetinib, phase II, 22 patients, 5 anaplastic: in these, median PFS 17.7 and OS 24.3 months in the final analysis (median follow-up 28.7 months). An erratum of November 2026 was not read.", [C(42536275)]),
    ("Vemurafenib basket trial: only single responses in anaplastic thyroid cancer are mentioned in the abstract.", [C(26287849)]),
], read=R(42536275, 26287849), tags=[SA2, ABS])

ATEZO = E("Atezolizumab with targeted therapy (Cabanillas; NCT03181100)", "drugs chosen by mutation, no earlier systemic therapy", [
    "Single-centre phase II with parallel cohorts, 2017-2021; 43 enrolled, 42 analysed. Primary endpoint: OS against a historical 5 months.",
    C(39446377),
    "Median OS 19 months (95% CI 7.79-43.24) overall. BRAF V600E (vemurafenib and cobimetinib): OS 43 months (16-not estimable), PFS 13.9. RAS/NF (cobimetinib): OS 8.7, PFS 4.8. Others (bevacizumab): OS 6.21, PFS 1.3.",
], read=R(39446377), tags=[SA2, ABS])

LENPEM = E("Lenvatinib plus pembrolizumab (USA; NCT04171622)", "no BRAF V600E mutation, metastatic", [
    "Single-centre phase II, 25 patients; lenvatinib 20 mg daily and pembrolizumab 400 mg every 6 weeks. Median follow-up 18.5 months. Primary endpoint OS.",
    C(42673705),
    "Median OS 13 months (95% CI 7.8-35.6), PFS 5.4 months (3.8-11.0); response 36%, one complete.",
    ("Outside the trial at the same centre, 36 patients: median OS 7.7 months (4.6-22.9), PFS 6.2, response 36%; 14% stopped pembrolizumab for immune toxicity.", [C(41791883)]),
    "The German ATLEP trial of the same drugs: no full paper was found.",
], read=R(42673705, 41791883), tags=[SA2, ABS])

ANLO = E("Anlotinib plus sintilimab (China; ChiCTR2200067045)", "no BRAF V600E mutation, unresectable or metastatic", [
    "Single-arm phase II, one centre, 21 patients, median follow-up 9.97 months. Primary endpoint response.",
    C(41579120),
    "Response 47.6% (10 of 21), one complete; median PFS 9.63 months; median OS not reached. Grade 3 adverse events 19.0%.",
], read=R(41579120), tags=[SA2, ABS])

ICI = E("Checkpoint inhibitors alone: spartalizumab, nivolumab plus ipilimumab, durvalumab plus tremelimumab", "advanced disease, with or without BRAF mutation", [
    ("Spartalizumab, 42 patients: response 19% (3 complete); 29% if PD-L1 positive, 0 of 12 if negative. 1-year OS 52.1% in PD-L1-positive disease.", [C(32364844)]),
    ("Nivolumab plus ipilimumab (NCT03246958): response in 3 of 10 patients with anaplastic cancer (30.0%, 95% CI 6.7-65.2).", [C(39446365)]),
    ("Durvalumab plus tremelimumab (GETNE-DUTHY, NCT03753919), anaplastic cohort of 12: 6-month OS 65.6% (43.2-99.8), response 33%; the primary endpoint was met.", [C(41935063)]),
], read=R(32364844, 39446365, 41935063), tags=[SA2, ABS])

LENV = E("Lenvatinib or pazopanib alone", "phase II trials, unresectable disease", [
    ("HOPE (Japan), 42 patients analysed: 1-year OS 11.9% (95% CI 4.4-23.6), response 11.9%.", [C(35932627)]),
    ("International trial, 34 patients, stopped for futility: response 2.9%, median PFS 2.6 and OS 3.2 months.", [C(33961488)]),
    ("Pazopanib, 15 patients: no confirmed response, median survival 111 days.", [C(22774206)]),
], read=R(35932627, 33961488, 22774206), tags=[SA2, ABS])

META_SYS = E("Meta-analyses of systemic treatment (2022-2026)", "pooled single-arm and retrospective studies; none compares randomised arms", [
    ("BRAF/MEK inhibitors: 9 studies, 168 patients; response 68.15% (95% CI 55.31-80.99), median PFS 6.7 months, 1-year OS 64.97% and 2-year 52.08%; higher in the neoadjuvant setting.", [C(38709445)]),
    ("Dabrafenib plus trametinib: 8 studies, 95 patients; response 71%, median OS 10.4 months, 12-month OS 51%.", [C(39658800)]),
    ("PD-1-based treatment: 17 studies, 285 patients; response 47%, median OS 7.20 months; with a tyrosine kinase inhibitor 58% and 8.19 months, alone 24% and 4.58 months.", [C(43176661)]),
    ("Pembrolizumab: 8 studies; response 46.0%, median OS 9.62 months.", [C(40518758)]),
    ("Immunotherapy, 18 studies: benefit in about one third to one half of patients; better responses with PD-L1 expression or BRAF V600E.", [C(40865971)]),
    ("Antiangiogenic drugs alone: 6 prospective trials, 140 patients; response 9%, median OS 4.8 months.", [C(39093805)]),
    ("Lenvatinib: 10 studies; partial response 15.0%, median OS 3.16 months.", [C(35846304)]),
    ("Chemotherapy-based treatment: 6 prospective trials, 232 patients; response 21%, median OS 6.0 months (4.1-9.7), grade 3 or worse toxicity 68%.", [C(38988997)]),
    ("All modern drugs: 47 studies, 980 patients; response 29.7%, median PFS 5.4 months.", [C(40075624)]),
], read=R(38709445, 39658800, 43176661, 40518758, 40865971, 39093805, 35846304, 38988997, 40075624), tags=[META, ABS])

AIRWAY = E("Airway and tracheostomy (Mani 2016, Arora 2023, Jacobsen 2017)", "stridor before, during or after radiotherapy", [
    ("26 patients: stridor at presentation in 19% and during or soon after radiotherapy in another 23%; 36% of the 25 deaths were from airway obstruction. Tracheostomy can allow palliative treatment to be completed.", [C(25215461)]),
    ("17 patients with emergency tracheostomy: 30-day mortality 17.6%, 1-year OS 36%.", [C(37900643)]),
    "Norway, 31 patients given hyperfractionated accelerated radiotherapy: none died of suffocation; 6 needed a tracheostomy (see the fractionation box below).",
], read=R(25215461, 37900643, 29019001), tags=[RETRO, ABS])

# ===================================================================== ANAPLASTIC: prognostic factors / registries of treatment

ATCCJ = E("ATC Research Consortium of Japan (Sugitani 2012)", "prognostic factors and treatment, 38 centres", [
    "677 patients treated 1995-2008; 1-year cause-specific survival 18% for the common type.",
    C(22311136),
    "Worse survival with age 70 or more, acute symptoms, leucocytosis (10 000/mm3 or more), tumour over 5 cm, T4b and distant metastases. 6-month cause-specific survival: 60% in stage IVA, 45% in IVB, 19% in IVC.",
    "Radiotherapy combined with chemotherapy after radical surgery improved cause-specific survival in stage IVB (80 of 242 had surgery) but not in stage IVA (36 of 69).",
], read=R(22311136), tags=[REG, ABS])

NCDB_HAY = E("NCDB 1998-2008 (Haymart 2013)", "surgery, radiotherapy and chemotherapy, all stages", [
    "Registry analysis, 2742 patients.",
    C(23839797),
    "Higher mortality when treatment was left out: radiotherapy HR 1.56 (95% CI 1.41-1.73), surgery 1.79 (1.61-1.99), chemotherapy 1.28 (1.15-1.43). The gain from all three was a matter of months.",
], read=R(23839797), tags=[REG, ABS])

SEER_NEW = E("SEER 2004-2016 (Huang 2019, Yin 2024)", "combinations of treatment by stage", [
    ("735 patients: 2-year OS 36.5% in stage IVA, 15.6% in IVB and 1.4% in IVC. Surgery with radiotherapy HR 0.600 (p=0.004), chemotherapy HR 0.692 (p=0.010).", [C(30915116)]),
    ("Stage IVC only: median OS 2.0 months; radiotherapy HR 0.571 (95% CI 0.445-0.733), surgery 0.554 (0.401-0.766), chemotherapy 0.684 (0.531-0.881).", [C(38183567)]),
], read=R(30915116, 38183567), tags=[REG, ABS])

SEER_CRT = E("SEER: chemoradiotherapy vs radiotherapy alone (Zhou 2021, Zhang 2024)", "two analyses with different answers", [
    ("Zhou, 2004-2015, 491 patients: median OS 4 vs 2 months; adjusted HR 0.69 (95% CI 0.56-0.85), with and without surgery or metastases.", [C(34790169)]),
    ("Zhang, 2010-2015, 516 patients: after propensity matching, no significant OS gain over radiotherapy alone (p=0.065) or chemotherapy alone (p=0.382).", [C(39071680)]),
    "Neither analysis knew the radiotherapy intent or performance status from what the abstracts report.",
], read=R(34790169, 39071680), tags=[REG, ABS])

REGETNE = E("REGETNE-Thyroid network (Mascar&oacute;-Baselga 2026)", "real-world treatment 1992-2024", [
    "214 patients, median OS 4.5 months.",
    C(42179176),
    "Longer OS with molecular testing (HR 0.42), BRAF V600E (HR 0.50) and local surgery (stage IVA/IVB HR 0.54; IVC 0.36). In metastatic disease: immunotherapy HR 0.31, kinase inhibitors 0.40, both 0.24; chemotherapy 0.76 (p=0.096).",
], read=R(42179176), tags=[RETRO, ABS])

PROG_CHECK = HTML("after:Treatment_Prognostic_Factors", "<h4>Check: SEER 2005 (Kebebew)</h4><p>The entry below names two independent predictors. The abstract gives three: age under 60, a tumour inside the thyroid, and "
    "the combined use of surgery and external beam radiotherapy (" + a("https://pubmed.ncbi.nlm.nih.gov/15739211/", "PubMed") + ").</p>")

# ===================================================================== ANAPLASTIC: combined modality

PORT_META = E("Meta-analyses of postoperative radiotherapy (Kwon 2016, Xia 2018) and review (Negahban 2025)", "surgery with vs without radiotherapy, retrospective studies", [
    ("Kwon: 17 studies, 1147 patients; HR for death 0.556 (95% CI 0.419-0.737), p&lt;0.001. Stage IVA HR 0.364 (p=0.012), IVB 0.460 (p=0.059); no clear benefit in IVC.", [C(27014798)]),
    ("Xia: 10 studies, 1163 patients; radiotherapy HR 0.51 (0.36-0.73), p=0.0002; chemotherapy HR 0.63 (0.33-1.21), p=0.17.", [C(29719407)]),
    ("Negahban: systematic review without pooling, 56 articles; surgery with adjuvant chemoradiotherapy was the most often effective approach in resectable disease.", [C(40309640)]),
    "All included studies were retrospective; fitter patients are more likely to get radiotherapy. No randomised trial was found.",
], read=R(27014798, 29719407, 40309640), tags=[META, ABS])

NCDB_PORT = E("NCDB: adjuvant radiotherapy after resection (Saeed 2020, Marshall 2024)", "non-metastatic, or all stages after upfront thyroidectomy", [
    ("Saeed, 2004-2014, 496 patients without metastases, 375 irradiated: median OS 12.3 vs 9.1 months; HR 0.7 (95% CI 0.6-0.9), p=0.004. With concurrent chemotherapy 14.0 months; HR 0.6 (0.5-0.8).", [C(32011055)]),
    ("Marshall, 2010-2017, 563 patients: 160 had no adjuvant treatment, mostly because it was not planned. Total thyroidectomy, R0/R1 resection and radiotherapy or combined treatment went with better survival.", [C(39340869)]),
], read=R(32011055, 39340869), tags=[REG, ABS])

PORT_TIME = E("NCDB: time from surgery to radiotherapy (Bonner 2026)", "start within 21 days vs 22-90 days, stage IVA-IVB, 60-70.2 Gy", [
    "Registry analysis 2004-2018, 277 patients (57 early, 220 later).",
    C(41519753),
    "The later start was linked to better OS: HR 0.563 (95% CI 0.401-0.790). Early starters more often had an R2 resection or stage IVB disease.",
    "Mean interval 16.8 vs 39.0 days. The authors conclude only that starting after 3 weeks was not harmful in this registry and that timing should be individual; selection is a likely explanation.",
], read=R(41519753) + F("PMC12905978"), tags=[REG])

FAN = E("Memorial Sloan Kettering 1984-2017 (Fan 2020)", "curative-intent or postoperative radiotherapy, mostly with chemotherapy", [
    "Retrospective, 104 patients, 29.8% with metastases; median dose 66 Gy; concurrent chemotherapy in 95.2%, surgery as well in 51.0%.",
    C(31593317),
    ("Outcomes:", [
        "1-year OS 34.4%, local progression-free survival 74.4%.",
        "60 Gy or more vs less: 1-year local progression-free survival 87.2% vs 55.3%, OS 47.9% vs 17.4%; adjusted HR 0.135 (p=0.001) and 0.487 (p=0.004).",
        "Trimodal therapy: HR 0.060 for local progression (p=0.017).",
    ]),
    "Toxicity: acute grade 3 dermatitis 20%, mucositis 13%. Current practice there: 69.96 Gy in 33 fractions to gross and 59.4 Gy to microscopic disease.",
    ("The earlier report from the same centre, doxorubicin with a median of 57.6 Gy in 37 patients: 1-year OS 28%, locoregional PFS 45%.", [C(21981877)]),
], read=R(31593317, 21981877) + F("PMC7302673", "PMC full text (Fan 2020)"), tags=[RETRO])

MAYO = E("Mayo Clinic: IMRT with docetaxel and doxorubicin (Foote 2011, Gao 2022)", "aggressive treatment of locoregional disease; nodal failures and target volumes", [
    ("Foote: 10 patients with stage IVA-IVB disease treated 2003-2007; OS 70% at 1 year and 60% at 2 years, 5 alive without cancer beyond 32 months.", [C(21162687)]),
    ("Gao: 47 patients 2006-2020 with definitive or adjuvant IMRT and chemotherapy. Locoregional recurrence or progression 26.1% at 3 months and 35.7% at 12; isolated in 8.9% at 12 months. No effect of 66 Gy or more vs less was seen.", [C(34715395)]),
    "Volumes (Gao): levels II-IV and VI were treated in all. Failures at the field edge were mostly in the mediastinum; the authors suggest covering mediastinal levels 1-6 when treating comprehensively, and that level I and the retropharyngeal nodes can be left out.",
], read=R(21162687, 34715395), tags=[RETRO, ABS])

BRONK = E("MD Anderson: failures after IMRT for gross disease (Bronk 2025)", "unresected or incompletely resected, all with concurrent chemotherapy", [
    "Retrospective, 40 patients 2010-2020, 19 with metastases; median 66 Gy (45-70), altered fractionation in 60%.",
    C(39489425),
    "Median OS 7.1 months (14.4 in stage IVB, 4.5 in IVC). Free from locoregional progression 71% at 3 and 47% at 12 months.",
    "71% of the recurrences were in the centre of the high-dose volume, so the failures come from radioresistance rather than missed targets. Five patients (12.5%) needed an airway procedure.",
    ("The earlier 3D/IMRT series from the same centre, 53 patients, median 55 Gy: 1-year OS 29% after definitive radiotherapy; IMRT did not change toxicity.", [C(19885924)]),
], read=R(39489425, 19885924) + F("PMC11720968", "PMC full text (Bronk 2025)"), tags=[RETRO])

IGR = E("Gustave Roussy (France; De Crevoisier 2004)", "surgery, doxorubicin and cisplatin, and accelerated twice-daily radiotherapy", [
    "Prospective protocol, 30 patients 1990-2000: two cycles before and four after radiotherapy; 40 Gy in 1.25 Gy fractions twice daily to neck nodes and upper mediastinum.",
    C(15519785),
    "3-year OS 27% (95% CI 10-44), median 10 months. Of 7 long-term survivors, 6 had a complete resection. Only 5% of deaths were from local progression alone; 68% from distant metastases.",
    "Toxicity: grade 3-4 pharyngo-oesophagitis in 10, grade 4 neutropenia in 21 patients.",
], read=R(15519785), tags=["Prospective, single arm", ABS])

PACLI = E("Chemotherapy: weekly paclitaxel (Japan) and carboplatin-paclitaxel (Germany)", "before, with or without radiotherapy", [
    ("Japan, prospective single-arm study, 56 patients, paclitaxel 80 mg/m2 weekly: response 21%, median OS 6.7 months (4.4-9.0). Only 6 patients had concurrent radiotherapy, with no added effect shown.", [C(27484330)]),
    ("German registry, 158 patients 2000-2024: carboplatin-paclitaxel vs other regimens, with or without radiotherapy: OS 278 vs 295 days (p=0.50), PFS 102 vs 89 days (p=0.23).", [C(42046902)]),
], read=R(27484330, 42046902), tags=[ABS])

IO_RT = E("Immunotherapy with or after radiotherapy", "small prospective and retrospective studies", [
    ("Pembrolizumab with chemoradiotherapy (Mayo Clinic, phase II): stopped after 3 patients; the neck responded in all, but all died within 6 months, two of unexpected lung complications.", [C(31595822)]),
    ("Pembrolizumab after multimodal therapy, stage IVB (MD Anderson): 16 patients (a trial closed early plus a retrospective cohort) vs 16 matched controls. PFS HR 0.24 (95% CI 0.08-0.73), OS HR 0.11 (0.01-0.83); 2-year OS 100% vs 52%.", [C(40609521)]),
    ("Durvalumab and tremelimumab with SBRT 27 Gy in 3 fractions (NCT03122496), 12 metastatic patients: no confirmed response, median OS 14.5 weeks.", [C(35521657)]),
    ("QUAD shot radiotherapy with pembrolizumab, 5 patients: 2 complete and 2 partial responses; 1-year OS 40%.", [C(38181007)]),
    ("NCDB 2008-2020: 87 of 3318 patients had immunotherapy; median OS 9.1 vs 3.78 months, not adjusted for selection.", [C(40897520)]),
], read=R(31595822, 40609521, 35521657, 38181007, 40897520), tags=[ABS])

BRAF_RT = E("Radiotherapy around BRAF and MEK inhibitors", "what is known about timing", [
    "No trial results in anaplastic thyroid cancer were found. The ATA, German and Latin American guidance read here gives no interval.",
    ("ECOG consensus, written for melanoma: stop BRAF and/or MEK inhibitors at least 3 days before and after fractionated radiotherapy, and at least 1 day before and after radiosurgery. No fatal reaction had been described below 4 Gy per fraction; time off the drugs should be short.", [C(27131079)]),
    "NCT03975231 (phase I, IMRT over 6.5 weeks with dabrafenib and trametinib, BRAF-mutated anaplastic cancer) is listed as suspended, with 6 patients planned; no results.",
], read=R(27131079) + [("Trial listing NCT03975231", "https://ctv.veeva.com/study/dabrafenib-trametinib-and-imrt-in-treating-patients-with-braf-mutated-anaplastic-thyroid-cancer")], tags=["Consensus"])

MAYO_CHECK = HTML("after:Combined_Modality_Approach", "<h4>Check: Mayo Clinic 2001 (McIver)</h4><p>The entry below says that a combined approach was the only one that led to long-term survivors. The abstract says that multimodal therapy, including surgery, chemotherapy and radiotherapy, "
    "did not improve survival; postoperative radiotherapy gave a median of 5 vs 3 months (p&lt;0.08, not significant) (" + a("https://pubmed.ncbi.nlm.nih.gov/11742333/", "PubMed") + ").</p>")

# ===================================================================== ANAPLASTIC: dose and fractionation

PEZZI = E("NCDB: radiotherapy dose, unresected disease (Pezzi 2017)", "no radiotherapy vs under 45, 45-59.9 and 60-75 Gy", [
    "Registry analysis, 1288 patients without surgery or with gross residual disease; 47.6% had neck radiotherapy.",
    C(28026871),
    ("Outcomes:", [
        "OS vs no radiotherapy: under 45 Gy HR 0.843 (95% CI 0.718-0.988); 45-59.9 Gy 0.596 (0.479-0.743); 60-75 Gy 0.419 (0.339-0.517).",
        "Median OS 1.31 months without radiotherapy, 1.97, 4.24 and 6.77 months in the three dose groups.",
        "Matched 60-75 vs 45-59.9 Gy: 1-year OS 31% vs 16%, p=0.008.",
    ]),
    "The link held in stage IVA/IVB and in IVC. Patients who die or worsen early cannot reach a high dose, which exaggerates such comparisons.",
], read=R(28026871) + F("PMC5906051"), tags=[REG])

SHI = E("NCDB: intent and share of life spent in treatment (Shi 2025)", "unresectable disease", [
    "859 irradiated patients, 69% with definitive intent.",
    C(40570786),
    "Planned radiotherapy was completed by 43% (definitive) and 49% (palliative). Median OS 3.6 vs 1.3 months. Definitive hypofractionated schedules gave similar survival and took a smaller share of the remaining life.",
], read=R(40570786), tags=[REG, ABS])

PARK = E("IMRT vs 3D conformal radiotherapy (Park 2018)", "40 Gy or more", [
    "Retrospective, 41 patients 2000-2015 (28 IMRT, 13 3D); median follow-up of survivors 38.0 months.",
    C(29983030),
    "Median OS 7.2 months, 1-year 29%. IMRT vs 3D, multivariable: OS HR 0.30 (p=0.005), PFS HR 0.33 (p=0.005), with a higher EQD2 (66 vs 60 Gy). Grade 3 dermatitis in 2 patients after IMRT.",
], read=R(29983030), tags=[RETRO, ABS])

SWEDEN = E("Sweden: three hyperfractionated protocols (Tennvall 2002)", "update of the 1994 report below", [
    "Prospective, 55 patients 1984-1999. 46 Gy in twice-daily fractions of 1.0 Gy (A), 1.3 Gy (B) or 1.6 Gy (C), with weekly doxorubicin 20 mg; all given before surgery in protocol C.",
    C(12085174),
    "No local recurrence in 5 of 16 (A), 11 of 17 (B) and 17 of 22 (C), p=0.017; after surgery in 17 of 17 with protocol C. Local failure caused 24% of deaths; 9% lived more than 2 years.",
    "Local control was best in the most accelerated protocol; long-term survival stayed uncommon.",
], read=R(12085174), tags=["Prospective, single arm", ABS])

HART = E("Hyperfractionated accelerated radiotherapy: Royal Marsden (Dandekar 2009) and Norway (Jacobsen 2017)", "about 60-64 Gy twice daily without chemotherapy", [
    ("Royal Marsden, 31 patients 1991-2002, up to 60 Gy in 1.8 and 2 Gy fractions, mastoid to carina: median OS 70 days (95% CI 40-99); grade 3 or worse dysphagia 74%, oesophagitis 79%. The protocol was stopped.", [C(19395202)]),
    ("Norway, 31 patients 2002-2014, 64 Gy, then surgery where feasible: no death from suffocation; median OS 19 months in the 13 with surgery, 3 months in stage IVC.", [C(29019001)]),
], read=R(19395202, 29019001), tags=[RETRO, ABS])

HYPO = E("Hypofractionated radiotherapy (Oliinyk 2020, Takahashi 2019, Stavas 2014)", "shorter courses, pooled data and two series", [
    ("Systematic review, 6 studies with 152 patients; pooled 60 patients: median OS 5.3 months. EQD2 of 50 Gy or more (p=0.014) and multimodal treatment (HR 0.636, 95% CI 0.469-0.861) went with longer OS. OS was similar to normal fractionation after matching.", [C(32899355)]),
    ("Takahashi, 33 patients, 19 with fractions of 5 Gy or more: OS better with EQD2 of 50 Gy or more (p=0.016); fewer deaths from local recurrence with hypofractionation (p=0.025).", [C(30800638)]),
    ("Stavas, 17 patients, mostly 54 Gy in 18 fractions: median OS 9.3 months, death from local progression 18%, grade 3 toxicity 41%, none grade 4.", [C(25379320)]),
], read=R(32899355, 30800638, 25379320), tags=[RETRO, ABS])

PALL = E("Palliative and metastatic: QUAD shot (Lok 2015), stage IVC (Augustin 2021), SBRT (Rennollet 2026)", "poor performance status or metastases", [
    ("RTOG 8502 schedule (3.7 Gy twice daily for 2 days, repeated every 4 weeks) in 75 patients with head and neck tumours of many types, not specifically anaplastic: palliative response 65%, grade 3 toxicity 5%. Median OS 5.67 months.", [C(26282714)]),
    ("Neck radiotherapy in 20 patients with metastatic anaplastic cancer: median OS 2 months; longer with more than 39 Gy (p=0.038), surgery and chemotherapy.", [C(33402497)]),
    ("SBRT or radiosurgery for metastases: 4 of 31 patients in a prospective cohort, and two earlier studies with OS of 2.1-3.6 months; symptom relief with little toxicity.", [C(41760331)]),
], read=R(26282714, 33402497, 41760331), tags=[RETRO, ABS])

PARTICLE = E("Protons and carbon ions; scoping review of EBRT (Beddok 2026)", "what the reviews found", [
    "No trial of protons or carbon ions in anaplastic thyroid cancer was found in the PubMed search of 26 December 2026.",
    ("Scoping review, 91 studies 2012-2024, 36 on anaplastic cancer: EBRT stays a main option for inoperable disease; the studies could not show whether targeted drugs have changed its indications. Recent guidelines favour BRAF/MEK inhibitors first in unresectable BRAF-mutated disease, with EBRT after reassessment.", [C(41016492)]),
], read=R(41016492), tags=["Review", ABS])

FRAC_CHECK = HTML("after:Altered_Fractionation_of_Radiotherapy", "<h4>Check: Princess Margaret 2006 (Wang)</h4><p>The entry below concludes that twice-daily treatment leads to better outcome. The 3.3-month difference in median OS (13.6 vs 10.3 months; 9 and 14 patients) was not statistically significant (p=0.3); "
    "the authors speak of a trend that needs a larger study (" + a("https://pubmed.ncbi.nlm.nih.gov/16967442/", "PubMed") + ").</p>")

# ===================================================================== MEDULLARY: gaps only

MTC_RT = E("Newer and further series (Bhuvana 2025, Maniakas 2024, Kukulska 2020)", "surgery with vs without postoperative radiotherapy", [
    ("Bhuvana, 30 patients without metastases 2015-2020, 15 irradiated (median 60 Gy in 30 fractions, conventional technique), median follow-up 4 years: OS 92.9% vs 71.4% (p=0.202), locoregional recurrence-free 100% vs 85.7% (p=0.157), disease-free 64.3% in both. No significant benefit; too small to exclude one.", [C(39207088)]),
    ("Maniakas (MD Anderson), 346 patients, 49 irradiated: worse OS with radiotherapy, adjusted HR 2.0 (95% CI 1.3-3.3); no better locoregional control after adjustment for stage. Its use has fallen since targeted drugs arrived.", [C(38009416)]),
    ("Kukulska, 254 patients, 120 with adjuvant radiotherapy, median follow-up 10 years: fewer nodal recurrences only in high-risk patients, above all with nodal metastases at diagnosis.", [C(31778360)]),
    "Patients chosen for radiotherapy had worse disease in all these series. No randomised trial was found.",
], read=R(39207088, 38009416, 31778360), tags=[RETRO, ABS])

MTC_SEER = E("SEER 2010-2015 (Huang 2021)", "radiotherapy after total thyroidectomy, no distant metastases", [
    "718 patients, 74 irradiated; 148 after propensity matching.",
    C(35116326),
    "3-year cancer-specific survival 85.3% with radiotherapy vs 95% with surgery alone. The abstract does not say how residual disease or margins were balanced.",
], read=R(35116326), tags=[REG, ABS])

MTC_FIFE = E("Royal Marsden 1960-1992 (Fife 1996)", "radiotherapy for locoregional disease, by residual tumour", [
    "Retrospective, 51 patients.",
    C(9005145),
    "5-year local control 100% with no residual disease, 65% with microscopic and 24% with macroscopic residual disease (p=0.0005). A trend to better control with 60 Gy or more (p=0.23). OS 69% at 5 and 52% at 10 years.",
], read=R(9005145), tags=[RETRO, ABS])

EORTC1209 = E("EORTC-1209, medullary cohort (NCT01788982)", "nintedanib vs placebo after one or two earlier systemic treatments", [
    "Randomised 2:1, double blind, phase II; 31 of 67 planned patients (22 vs 9), 20 in the per-protocol analysis. Primary endpoint PFS.",
    C(39015176),
    "PFS 7.0 vs 3.9 months; HR 0.49 (95% CI 0.16-1.53). No objective response. OS 16.4 vs 12.3 months. Grade 3-4 adverse events 59.1% vs 33.3%.",
    "Conclusion: no clinically significant improvement; the trial was too small for a firm answer.",
], read=R(39015176), tags=[RP2, ABS])

L531PRO = E("LIBRETTO-531, patient-reported tolerability (Elisei 2025)", "selpercatinib vs cabozantinib or vandetanib", [
    "Planned secondary analysis of the randomised phase III trial (NCT04211337; main results elsewhere on this page); 242 patients (161 vs 81) with weekly questionnaires.",
    C(40828665),
    "Share of treatment time with a high side-effect burden: 8% vs 24%, p&lt;0.0001. Severe diarrhoea 5% vs 38%, fatigue 6% vs 21% of the time.",
], read=R(40828665), tags=["Phase III", ABS])

ARROW = E("ARROW (pralsetinib; NCT03037385)", "RET-mutant advanced disease", [
    "Single-arm phase I/II; pralsetinib 400 mg daily. Update to October 2021: 61 patients after cabozantinib and/or vandetanib and 62 without earlier treatment, with measurable disease.",
    C(38009200),
    "Response 55.7% (95% CI 42.4-68.5) after earlier drugs, median PFS 25.8 months; 77.4% (65.0-87.1) without earlier treatment, PFS not reached. An erratum was published in July 2025 (not read).",
    "Toxicity, all 175 patients with RET-altered thyroid cancer: 5.7% stopped and 52.6% had a dose reduction for related events; one related death.",
    ("Chinese cohort, 26 evaluable patients: response 73.1% (52.2-88.4).", [C(38261313)]),
    "The German S3 guideline notes that pralsetinib is approved in Germany only for RET fusion-positive lung cancer and that approval in medullary cancer is not being sought.",
], read=R(38009200, 38261313) + [("German S3 guideline, chapter 8", "https://hub.leitlinienprogramm-onkologie.de/leitlinie/thyroid-cancer/7")], tags=["Phase I/II", ABS])

MTC_IO = E("Immunotherapy (three trials)", "advanced or recurrent disease", [
    ("CEA vaccine GI-6207 (NCT01856920), randomised phase II, 34 patients, vaccine at once vs after 6 months: no change in calcitonin growth rate (p=0.3760).", [C(41467761)]),
    ("Durvalumab plus tremelimumab (GETNE-DUTHY), 30 patients after earlier drugs: 6-month PFS 40.8% (95% CI 26.3-63.6), response 10%.", [C(41935063)]),
    ("Nivolumab plus ipilimumab (NCT03246958): no response in the exploratory medullary cohort.", [C(39446365)]),
], read=R(41467761, 41935063, 39446365), tags=[ABS])

PRRT_META = E("Systematic reviews of radiopeptide therapy (Abdlkadir 2026, Maghsoomi 2021)", "somatostatin receptor-positive metastatic or progressive disease", [
    ("2026 meta-analysis of single-arm studies (search to April 2025): imaging response 17% (95% CI 7-26), disease control 58% (46-70); calcitonin response 32% (23-42). 177Lu-DOTATATE vs 90Y-DOTATOC: disease control 64% vs 50%, toxicity 7% vs 24%.", [C(41709229)]),
    ("2021 review, 220 patients: objective response 10.6%, biochemical response 37.2%.", [C(34016077)]),
    "No randomised trial of radiopeptide therapy in medullary carcinoma was found.",
], read=R(41709229, 34016077), tags=[META, ABS])

PRRT_SERIES = E("Largest series of 177Lu- or 90Y-labelled somatostatin analogues", "selected patients with receptor-positive disease", [
    ("Parghane, 43 patients, 177Lu-DOTATATE: median PFS 24 and OS 26 months; response (RECIST) in 62% by the authors' definition; no grade 3-4 toxicity.", [C(31755622)]),
    ("Liu (Bad Berka, Germany), 28 patients with progressive disease: median PFS 10.1 and OS 63.7 months; disease control 56% (partial remission 12%).", [C(36723881)]),
    ("Hayes, 5 centres: of 61 patients with distant disease only 26% had uptake above liver in at least half of the sites; 21 were treated, median time to treatment failure 14 months.", [C(34379772)]),
    ("Bilgic, 18 patients: median PFS 37.0 months, shorter with bone metastases (24.6 vs 47.0).", [C(41136893)]),
    ("Beukhof, 10 patients in 17 years: stable disease in 4, progression in 6; high uptake was rare (none among 35 untreated patients).", [C(30953466)]),
], read=R(31755622, 36723881, 34379772, 41136893, 30953466), tags=[RETRO, ABS])

LUMED = E("Lumed phase 0a: 177Lu-PP-F11N", "a radiopeptide against the cholecystokinin-2 receptor", [
    "Randomised crossover dosimetry study with and without kidney protection, 6 patients.",
    C(31519804),
    "Median absorbed dose 0.88 Gy/GBq in tumours, 0.42 in the stomach, 0.11 in the kidneys and 0.028 in bone marrow. The stomach is probably the dose-limiting organ. No efficacy data.",
], read=R(31519804), tags=["Phase 0", ABS])

G_MTC_ASCO = G("after:Guidelines", "Guidelines: ASCO 2026 and German S3 2025 (medullary)", [
    ("S3, radiotherapy (8.28):", "Recurrence or painful nodes in the central neck: tumour bed irradiation can help with symptoms once surgical options are exhausted.", "Consensus-based, 97%"),
    ("S3, radiotherapy (8.29):", "May be indicated for locally inoperable disease with local symptoms, or to prevent complications.", "Consensus-based, 68.75%"),
    ("S3, adjuvant radiotherapy:", "No recommendation on routine adjuvant radiotherapy was found in the chapter." + refs(K(31778360, "Kukulska 2020"), K(38009416, "MD Anderson 2024")).replace("Supporting papers", "Related papers on this page"), ""),
    ("S3, metastases (8.27, 8.30):", "Check local treatment before starting drugs in progressive disease. Radiotherapy or surgery for painful bone metastases or fracture risk.", "Consensus-based, 87.5% / 68.75%"),
    ("S3, radionuclide therapy (8.25):", "Confirm uptake first: MIBG SPECT/CT before 131I-MIBG, somatostatin receptor PET/CT before radiopeptides." + refs(K(34379772, "Hayes 2021"), K(30953466, "Beukhof 2019")).replace("Supporting papers", "Related papers on this page"), "Consensus-based, 95.2%"),
    ("S3, systemic (8.31, 8.32):", "Selective RET inhibitor for advanced RET-altered disease with high tumour burden and symptoms or progression; cabozantinib or vandetanib shall be considered in advanced disease, vandetanib only if RET-mutated.", "Grade A, evidence level 1b"),
    ("ASCO 2026, first line:", "RET-mutated: selpercatinib should be offered. RET wild type: cabozantinib or vandetanib should be offered. No immunotherapy outside a trial.", "should (strength not read)"),
], "German S3 guideline Thyroid Cancer, chapter 8 (2025). Read at: " + a("https://hub.leitlinienprogramm-onkologie.de/leitlinie/thyroid-cancer/7", "guideline hub") + ". ASCO: " + C(41921121)
   + " Read through " + a("https://www.cancernetwork.com/view/navigating-the-2026-asco-guideline-update-on-managing-thyroid-cancer", "CancerNetwork's summary") + "; the JCO text with evidence grades could not be opened, and it covers systemic treatment only.")

G_MTC_OTHER = G("after:Guidelines", "Guideline: ENDOCAN-TUTHYREF 2025 (medullary)", [
    ("ENDOCAN-TUTHYREF 2025 (France):", "Consensus on refractory medullary cancer; the abstract stresses RET testing, calcitonin doubling time, high-grade histology and care in an expert centre. The recommendations are behind a paywall.", "Abstract only"),
], "ENDOCAN: " + C(40288439) + " Read as abstract.")

MTC_STAGE = E("Proposed new staging (Shi 2026, Shen 2025)", "not yet part of AJCC/UICC", [
    ("International consortium, 43 centres in 15 countries, 2573 patients, median follow-up 76.3 months: level VII nodes had worse survival and become N1c. The proposed stage groups separated disease-specific survival better than the 8th edition (C-index 0.892 vs 0.856, p&lt;0.001), also in 1909 SEER patients.", [C(42981561)]),
    ("Shen, 19 Chinese centres, 827 patients: level VII metastases in 12.6%, also proposed as N1c.", [C(40081320)]),
    "In the current 8th edition level VII counts as N1a, so mediastinal nodes may be understaged.",
], read=R(42981561, 40081320), tags=[RETRO, ABS])

# ===================================================================== boxes in reading order

T, TP, CM, AF = "after:Treatment", "after:Treatment_Prognostic_Factors", "after:Combined_Modality_Approach", "after:Altered_Fractionation_of_Radiotherapy"
BOXES = [
    (A, S("after:Epidemiology", "Incidence and survival: recent registries", [EPI, EPI_MDACC])),
    (A, EPI_CHECK),
    (A, S("after:Pathophysiology", "Treatable mutations", [GENES])),
    (A, STAGE_HTML),
    (A, S("after:Staging", "How well the 8th edition works", [STAGE_VAL])),
    (A, G_ATA), (A, G_S3), (A, G_LATS), (A, G_OTHER), (A, TREAT_CHECK),
    (A, S(T, "Randomised trials", [RTOG0912, FACT, VPA, ECOG],
          intro="Four randomised trials were found, all of drugs. None has compared radiotherapy with no radiotherapy, two doses or two fractionation schedules. No phase III trial has been completed.")),
    (A, S(T, "BRAF V600E-mutated disease: targeted therapy and neoadjuvant treatment", [NEO_DTP, NEO_RETRO, NEO_DE, ROAR, DTP_RETRO, ENCO],
          intro="No randomised comparison exists. Whether radiotherapy is still needed after a complete response to targeted therapy and surgery is not known; in the phase II trial 37% of operated patients had it.")),
    (A, S(T, "Immunotherapy and other drugs", [ATEZO, LENPEM, ANLO, ICI, LENV, META_SYS])),
    (A, S(T, "Airway", [AIRWAY])),
    (A, PROG_CHECK),
    (A, S(TP, "Prognostic factors and treatment in large registries", [ATCCJ, NCDB_HAY, SEER_NEW, SEER_CRT, REGETNE],
          intro="Registry comparisons of treated and untreated patients are strongly affected by selection: the fittest patients get the most treatment.")),
    (A, S(CM, "Postoperative radiotherapy", [PORT_META, NCDB_PORT, PORT_TIME])),
    (A, S(CM, "Chemoradiotherapy series: outcome, volumes and failures", [FAN, MAYO, BRONK, IGR, PACLI])),
    (A, S(CM, "Radiotherapy with immunotherapy or BRAF inhibitors", [IO_RT, BRAF_RT])),
    (A, MAYO_CHECK),
    (A, S(AF, "Dose and technique", [PEZZI, SHI, PARK, PARTICLE])),
    (A, S(AF, "Hyperfractionated, hypofractionated and palliative schedules", [SWEDEN, HART, HYPO, PALL],
          intro="No randomised comparison of fractionation was found.")),
    (A, FRAC_CHECK),
    (M, S("after:Staging", "Staging proposals after the 8th edition", [MTC_STAGE])),
    (M, S("after:Treatment", "Systemic treatment: further trials", [EORTC1209, L531PRO, ARROW, MTC_IO])),
    (M, S("after:Treatment", "Radiopeptide therapy", [PRRT_META, PRRT_SERIES, LUMED])),
    (M, S("after:Adjuvant_Radiation", "Postoperative radiotherapy: further series", [MTC_RT, MTC_SEER, MTC_FIFE])),
    (M, G_MTC_ASCO), (M, G_MTC_OTHER),
]

NAMES = {
    A: ["NRG/RTOG 0912", "FACT", "valproic acid trial", "ECOG (Shimaoka)", "NCDB dose (Pezzi)", "Kwon and Xia meta-analyses", "MSKCC (Fan)", "neoadjuvant dabrafenib-trametinib-pembrolizumab", "ROAR", "lenvatinib-pembrolizumab",
        "ATA 2021", "German S3 2025", "LATS 2026", "ASCO 2026", "AJCC 8th edition"],
    M: ["EORTC-1209", "ARROW", "LIBRETTO-531 tolerability", "radiopeptide therapy reviews", "Bhuvana 2025", "MD Anderson 2024", "IMTCSC staging proposal", "ASCO 2026", "German S3 2025", "ENDOCAN-TUTHYREF"],
}
NEWS = {
    A: ["<b>Radiotherapy evidence:</b> no randomised trial has tested radiotherapy, its dose or its fractionation; the only randomised radiotherapy-based trial (RTOG 0912) added pazopanib to 66 Gy and paclitaxel, without a survival gain.",
        "<b>Dose:</b> in registry and single-centre data, 60 Gy or more goes with longer survival and better local control than lower doses, with strong selection.",
        "<b>After surgery:</b> two meta-analyses of retrospective studies link postoperative radiotherapy to a lower risk of death (HR 0.56 and 0.51).",
        "<b>BRAF V600E:</b> dabrafenib, trametinib and pembrolizumab before surgery (phase II, ASCO 2025) allowed surgery in 83%, with a median survival of 20 months.",
        "<b>Guidelines:</b> ATA 2021, German S3 2025 and Latin American 2026 recommend IMRT with standard fractionation and concurrent systemic therapy; ASCO 2026 covers drugs.",
        "<b>Staging:</b> the 8th edition uses the same T categories as differentiated cancer; positive nodes make it stage IVB."],
    M: ["<b>Radiopeptide therapy:</b> a 2026 meta-analysis gives an imaging response of 17% and disease control of 58%; no randomised trial.",
        "<b>Postoperative radiotherapy:</b> newer series, including MD Anderson 2024, show no survival benefit; still no randomised trial.",
        "<b>Guidelines:</b> ASCO 2026 (selpercatinib first for RET-mutated disease) and the German S3 guideline 2025 (radiotherapy for inoperable or symptomatic neck disease).",
        "<b>Staging:</b> an international group proposed new stage groups in 2026 with mediastinal nodes as N1c."],
}
UNREADABLE = [
    "ASCO 2026 guideline (Saba, JCO): ascopubs.org shows a bot check, also in a full browser; recommendations taken from Guideline Central's comparison and CancerNetwork, without evidence grades.",
    "ATA 2021 full text: only the first part could be read; the radiotherapy chapter with volumes and constraints was not reached. Recommendations and grades come from Guideline Central.",
    "NCCN Thyroid Carcinoma guideline: needs a login, so neither its anaplastic nor its medullary recommendations are given.",
    "ENDOCAN-TUTHYREF consensus papers 2025 (anaplastic and medullary): paywalled, abstracts only.",
    "ESMO 2019 guideline: publisher PDF refused; the 2022 update was read, so no graded ESMO radiotherapy recommendation is given.",
    "NICE NG230: read in part; no anaplastic or medullary radiotherapy recommendation seen in the part read.",
    "Japanese guideline (Ito 2020): not opened.",
    "Neoadjuvant pembrolizumab trial (ASCO 2025 abstract 6008): abstract page would not open; congress reports used.",
]
NO_RESULTS = [
    "NCT03975231 (IMRT with dabrafenib and trametinib, phase I): suspended, 6 patients planned; ctv.veeva.com",
    "NCT04238624 (cemiplimab added to dabrafenib and trametinib): ASCO 2025 abstract e18149 exists but could not be opened; no paper found",
    "ATLEP (lenvatinib plus pembrolizumab, Germany): no full paper found",
    "jRCT2080224758 (lenvatinib plus nivolumab, Japan): called ongoing in a 2024 review (MDPI Biomedicines 12:1286); no results found",
]
ERRORS = [
    "Thyroid/Anaplastic, Epidemiology: F>M 3:1 and mean age 65; the page's own sources give 2:1 (SEER, mean age 71.3) and 1.5:1 (Mayo, mean age 67); https://pubmed.ncbi.nlm.nih.gov/15739211/ (box added)",
    "Thyroid/Anaplastic, Treatment: hyperfractionated RT with doxorubicin as treatment of choice is outdated against ATA 2021 and German S3 2025 (box added)",
    "Thyroid/Anaplastic, SEER 2005: leaves out the third independent factor, combined surgery and EBRT; https://pubmed.ncbi.nlm.nih.gov/15739211/ (box added)",
    "Thyroid/Anaplastic, Mayo 2001: says only combined modality led to long-term survivors; the abstract says multimodal therapy did not improve survival; https://pubmed.ncbi.nlm.nih.gov/11742333/ (box added)",
    "Thyroid/Anaplastic, Princess Margaret 2006: twice-daily 'better' although p=0.3; https://pubmed.ncbi.nlm.nih.gov/16967442/ (box added)",
    "Thyroid/Anaplastic, 'Princess Margaret, 2001' (Haigh): the author group (Clark, Duh) points to San Francisco, not Toronto; the abstract names no institution, so not confirmed and no box added; https://pubmed.ncbi.nlm.nih.gov/11413523/",
    "Thyroid/Medullary, MDACC 1988: the PMID is the 1989 Horm Metab Res paper; the 1988 paper is PMID 2901430 (same 202 patients). Label only.",
]
