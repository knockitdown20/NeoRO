"""Nasopharynx, Advanced Stage (December 2026), part C: PD-1/PD-L1 inhibitors with curative radiotherapy; metastatic
disease -- locoregional and metastasis-directed radiotherapy, first-line and later-line systemic therapy, guidelines.

Numbers read on 26 December 2026 in the PubMed records, PMC full texts and web pages listed in each "Read at" line.
Merged by gen_hn_npc.py.
"""
from neoro_lib import E, G, S, a
from npc_common import ABS, ADV, CONG, GR, META, PL, REG, RETRO, RP2, SA2, refs, sp

# PMID: (authors, title, journal year;volume(issue):pages, first author, year, doi, journal)
REF = {
    38824941: ("Liu X, Zhang Y, Yang KY, et al. ", "Induction-concurrent chemoradiotherapy with or without sintilimab in patients with locoregionally advanced nasopharyngeal carcinoma in China (CONTINUUM): a multicentre, open-label, parallel-group, randomised, controlled, phase 3 trial.", "Lancet 2024;403(10445):2720-2731.", "Liu", 2024, "10.1016/S0140-6736(24)00594-4", "Lancet"),
    40079940: ("Liang YL, Liu X, Shen LF, et al. ", "Adjuvant PD-1 Blockade With Camrelizumab for Nasopharyngeal Carcinoma: The DIPPER Randomized Clinical Trial.", "JAMA 2025;333(18):1589-1598.", "Liang", 2025, "10.1001/jama.2025.1132", "JAMA"),
    41667193: ("You R, Xu GQ, Ding X, et al. ", "Standard chemoradiotherapy with concurrent and adjuvant camrelizumab in patients with high risk nasopharyngeal carcinoma: multicentre, randomised, open label, phase 3 trial.", "BMJ 2026;392:e085863.", "You", 2026, "10.1136/bmj-2025-085863", "BMJ"),
    40839372: ("Xu C, Liang XY, Huang XQ, et al. ", "Toripalimab Combination Therapy Without Concurrent Cisplatin for Nasopharyngeal Carcinoma: The DIAMOND Randomized Clinical Trial.", "JAMA 2025;334(11):973-983.", "Xu", 2025, "10.1001/jama.2025.13205", "JAMA"),
    39522541: ("Liu SL, Li XY, Yang JH, et al. ", "Neoadjuvant and adjuvant toripalimab for locoregionally advanced nasopharyngeal carcinoma: a randomised, single-centre, double-blind, placebo-controlled, phase 2 trial.", "Lancet Oncol 2024;25(12):1563-1575.", "Liu", 2024, "10.1016/S1470-2045(24)00504-7", "Lancet Oncol"),
    43231476: ("Liu LT, Li YF, Chen J, et al. ", "Adjuvant Sintilimab-Capecitabine vs Capecitabine Alone in Locoregionally Advanced Nasopharyngeal Carcinoma: A Randomized Clinical Trial.", "JAMA Oncol 2026, ahead of print.", "Liu", 2026, "10.1001/jamaoncol.2026.5486", "JAMA Oncol"),
    42168759: ("Chun SH, Seo S, Cho JH, et al. ", "Randomized Phase II Trial of Consolidation Pembrolizumab After Definitive Chemoradiotherapy in Locally Advanced Nasopharyngeal Carcinoma: KCSG HN19-09, CONPELAN Study.", "Head Neck 2026;48(11):3103-3112.", "Chun", 2026, "10.1002/hed.70329", "Head Neck"),
    42819186: ("Srinivasmurthy R, Ta J, Afifi S, et al. ", "Addition of immune checkpoint inhibitor to standard of care chemoradiotherapy in patients with locally advanced nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Explor Target Antitumor Ther 2026;7:1002403.", "Srinivasmurthy", 2026, "10.37349/etat.2026.1002403", "Explor Target Antitumor Ther"),
    41669379: ("Stawarz K, Gorzelnik A, Klos W, et al. ", "Immunotherapy for locoregionally advanced nasopharyngeal carcinoma: a meta-analysis of randomized clinical trials.", "Ther Adv Med Oncol 2026;18:17588359251412043.", "Stawarz", 2026, "10.1177/17588359251412043", "Ther Adv Med Oncol"),
    41286686: ("Liu X, Shang Z, Gao J, et al. ", "PD-1/PD-L1 inhibitors for locally advanced nasopharyngeal carcinoma: a systematic review and meta-analysis based on randomized controlled trials.", "BMC Cancer 2025;26(1):1.", "Liu", 2025, "10.1186/s12885-025-15229-y", "BMC Cancer"),
    40913058: ("Wu KP, Luo XQ, Li QQ, et al. ", "Efficacy and safety of induction immunotherapy plus chemotherapy in patients with locoregionally advanced nasopharyngeal carcinoma: a meta-analysis.", "Br J Cancer 2025;133(10):1518-1525.", "Wu", 2025, "10.1038/s41416-025-03169-0", "Br J Cancer"),
    43072315: ("Zeng J, Qiu L, Zhou Y, et al. ", "Network meta-analysis of induction chemotherapy combined with concurrent chemoradiotherapy and immunotherapy in advanced nasopharyngeal carcinoma.", "Am J Otolaryngol 2026;48(1):104995.", "Zeng", 2026, "10.1016/j.amjoto.2026.104995", "Am J Otolaryngol"),
    40020668: ("Xu C, Zhou GQ, Li WF, et al. ", "Nivolumab combined with induction chemotherapy and radiotherapy in nasopharyngeal carcinoma: A multicenter phase 2 PLATINUM trial.", "Cancer Cell 2025;43(5):925-936.e4.", "Xu", 2025, "10.1016/j.ccell.2025.01.014", "Cancer Cell"),
    41690301: ("Xu C, Lin ZQ, Wang YZ, et al. ", "Patient-reported outcomes from a phase 2 PLATINUM trial of nivolumab combination therapy sparing concurrent cisplatin in nasopharyngeal carcinoma.", "Med 2026;7(3):100994.", "Xu", 2026, "10.1016/j.medj.2025.100994", "Med"),
    38310101: ("Liang H, Jiang YF, Liu GY, et al. ", "Camrelizumab and apatinib plus induction chemotherapy and concurrent chemoradiotherapy in stage N3 nasopharyngeal carcinoma: a phase 2 clinical trial.", "Nat Commun 2024;15(1):1029.", "Liang", 2024, "10.1038/s41467-024-45126-0", "Nat Commun"),
    40016735: ("Wang Z, Sun Y, Wang Q, et al. ", "Induction chemotherapy plus camrelizumab combined with concurrent chemoradiotherapy in locoregionally advanced nasopharyngeal carcinoma in non-endemic areas: a phase 2 clinical trial in North China.", "BMC Med 2025;23(1):126.", "Wang", 2025, "10.1186/s12916-025-03964-9", "BMC Med"),
    43022375: ("Cao C, Shen Y, Qiang M, et al. ", "Efficacy and safety of neoadjuvant chemotherapy with toripalimab in locally advanced nasopharyngeal carcinoma: a phase II trial and biological correlate analysis.", "EClinicalMedicine 2026;101:104316.", "Cao", 2026, "10.1016/j.eclinm.2026.104316", "EClinicalMedicine"),
    43127346: ("Li H, Li Y, Lin F, et al. ", "Tislelizumab plus gemcitabine-cisplatin induction chemotherapy followed by concurrent chemoradiotherapy for high-risk locally advanced nasopharyngeal carcinoma in a non-endemic region of China: a prospective single-center pilot phase II study.", "BMC Cancer 2026;26(1).", "Li", 2026, "10.1186/s12885-026-16702-y", "BMC Cancer"),
    41859748: ("Zhou L, Tao Z, Zhou Y, et al. ", "Neoadjuvant Chemoimmunotherapy for the Treatment of Locally Advanced Nasopharyngeal Carcinoma in Non-Endemic Regions: A Single-Arm Phase 2 Clinical Trial.", "Cancer Manag Res 2026;18:559229.", "Zhou", 2026, "10.2147/CMAR.S559229", "Cancer Manag Res"),
    40651471: ("Zou SQ, Huang CL, Zhang JJ, et al. ", "Association of anti-PD-1 therapy with severe radiation-induced oral mucositis: A retrospective cohort study and validation in the CONTINUUM trial.", "Med 2025;6(10):100770.", "Zou", 2025, "10.1016/j.medj.2025.100770", "Med"),
    41653927: ("Wu KP, Luo XQ, Tan PX, et al. ", "Incidence and spectrum of immune-related adverse events in nasopharyngeal carcinoma patients treated with immune checkpoint inhibitors.", "Med 2026;7(3):100988.", "Wu", 2026, "10.1016/j.medj.2025.100988", "Med"),
    32701129: ("You R, Liu YP, Huang PY, et al. ", "Efficacy and Safety of Locoregional Radiotherapy With Chemotherapy vs Chemotherapy Alone in De Novo Metastatic Nasopharyngeal Carcinoma: A Multicenter Phase 3 Randomized Clinical Trial.", "JAMA Oncol 2020;6(9):1345-1352.", "You", 2020, "10.1001/jamaoncol.2020.1808", "JAMA Oncol"),
    39454735: ("Zhang X, Yan J, Lei Q, et al. ", "A Randomized, Multicenter, Phase 2 Trial of Camrelizumab With or Without Metastasis-directed Stereotactic Body Radiation Therapy in Recurrent or Metastatic Nasopharyngeal Carcinoma.", "Int J Radiat Oncol Biol Phys 2025;121(4):980-990.", "Zhang", 2025, "10.1016/j.ijrobp.2024.10.019", "Int J Radiat Oncol Biol Phys"),
    37480994: ("Liu J, Zhang B, Su Y, et al. ", "Hypofractionated radiotherapy compared with conventionally fractionated radiotherapy to treat initial distant metastases in nasopharyngeal carcinoma: A multicenter, prospective, randomized, phase II trial.", "Radiother Oncol 2023;187:109815.", "Liu", 2023, "10.1016/j.radonc.2023.109815", "Radiother Oncol"),
    39488901: ("Shang K, Li T, Chen Y, et al. ", "Gemcitabine plus cisplatin versus docetaxel plus cisplatin and fluorouracil induction chemotherapy combined with locoregional radiotherapy in de novo metastatic nasopharyngeal carcinoma: A single center prospective phase II clinical trial.", "Oral Oncol 2024;159:107087.", "Shang", 2024, "10.1016/j.oraloncology.2024.107087", "Oral Oncol"),
    37660406: ("Hu YJ, Lu TZ, Zhang H, et al. ", "Locoregional radiotherapy improves survival outcomes in de novo metastatic nasopharyngeal carcinoma treated with chemoimmunotherapy.", "ESMO Open 2023;8(5):101629.", "Hu", 2023, "10.1016/j.esmoop.2023.101629", "ESMO Open"),
    39709030: ("He SQ, Liu GY, Yu YH, et al. ", "Efficacy of local-regional radiotherapy in de novo metastatic nasopharyngeal carcinoma patients receiving chemo-immunotherapy: A multicenter, propensity score matching study.", "Radiother Oncol 2025;203:110687.", "He", 2025, "10.1016/j.radonc.2024.110687", "Radiother Oncol"),
    40081316: ("Wen D, Jin J, Lin J, et al. ", "Locoregional Radiotherapy Candidates in de Novo Metastatic Nasopharyngeal Carcinoma: Real-World Insights in the Immunotherapy Era.", "J Natl Compr Canc Netw 2025;23(4).", "Wen", 2025, "10.6004/jnccn.2024.7086", "J Natl Compr Canc Netw"),
    37837738: ("Liu ZQ, Zhao YN, Wu YS, et al. ", "Immunochemotherapy alone or immunochemotherapy plus subsequent locoregional radiotherapy in de novo metastatic nasopharyngeal carcinoma.", "Oral Oncol 2023;147:106583.", "Liu", 2023, "10.1016/j.oraloncology.2023.106583", "Oral Oncol"),
    38366057: ("Chen Y, Chen C, Peng H, et al. ", "Risk-adapted locoregional radiotherapy strategies based on a prognostic nomogram for de novo metastatic nasopharyngeal carcinoma patients treated with chemoimmunotherapy.", "Sci Rep 2024;14(1):3950.", "Chen", 2024, "10.1038/s41598-024-54230-6", "Sci Rep"),
    41331509: ("He JR, Xiao YX, Wu LF, et al. ", "Who may omit locoregional radiotherapy in de novo metastatic nasopharyngeal carcinoma: a failure-pattern-based strategy in the immunotherapy era.", "NPJ Precis Oncol 2025;9(1):389.", "He", 2025, "10.1038/s41698-025-01176-1", "NPJ Precis Oncol"),
    42962562: ("Zhang QT, He JR, Guo HB, et al. ", "Efficacy of immediate radiotherapy versus salvage radiotherapy in patients with de novo metastatic nasopharyngeal carcinoma responsive to chemoimmunotherapy.", "ESMO Open 2026;11(11):108608.", "Zhang", 2026, "10.1016/j.esmoop.2026.108608", "ESMO Open"),
    42828792: ("Wu L, He J, Zhou Z, et al. ", "Concurrent Versus Sequential PD-1 Blockade With Locoregional Radiotherapy After Chemoimmunotherapy in De Novo Metastatic Nasopharyngeal Carcinoma: A Landmark Analysis.", "Oral Oncol 2026;182:108164.", "Wu", 2026, "10.1016/j.oraloncology.2026.108164", "Oral Oncol"),
    39318329: ("Jin T, Li PJ, Jin QF, et al. ", "Evaluating the reduction of elective radiotherapy fields for de novo metastatic nasopharyngeal carcinoma in the immunotherapy era.", "Head Neck 2025;47(2):559-566.", "Jin", 2025, "10.1002/hed.27931", "Head Neck"),
    39991777: ("Hu Y, Lu T, Zhang H, et al. ", "Efficacy and optimal duration of maintenance immunotherapy following systemic chemoimmunotherapy and locoregional radiotherapy in de novo metastatic nasopharyngeal carcinoma: A multicenter retrospective cohort study.", "Int J Cancer 2025;157(1):139-150.", "Hu", 2025, "10.1002/ijc.35382", "Int J Cancer"),
    37951218: ("Chen SY, Duan XT, Li HF, et al. ", "Efficacy of sequential chemoradiotherapy combined with toripalimab in de novo metastatic nasopharyngeal carcinoma: A phase II trial.", "Cell Rep Med 2023;4(11):101279.", "Chen", 2023, "10.1016/j.xcrm.2023.101279", "Cell Rep Med"),
    38317293: ("Ma L, Lan F, Chen P, et al. ", "Loco-regional radiotherapy in de novo metastatic nasopharyngeal carcinoma with chemotherapy and immunotherapy: A real-world retrospective study from two cancer centers.", "Head Neck 2024;46(8):1932-1937.", "Ma", 2024, "10.1002/hed.27665", "Head Neck"),
    42366617: ("Ma L, Fu F, Wang W, et al. ", "Local Consolidative Radiotherapy Combined With Immunochemotherapy for De Novo Metastatic Nasopharyngeal Carcinoma: A Meta-Analysis.", "Head Neck 2026;48(12):3399-3410.", "Ma", 2026, "10.1002/hed.70366", "Head Neck"),
    33474951: ("Wang G, Shen L. ", "The efficacy of locoregional radiotherapy plus chemotherapy vs. chemotherapy alone in metastatic nasopharyngeal carcinoma: a meta-analysis.", "Ann Palliat Med 2021;10(3):2584-2595.", "Wang", 2021, "10.21037/apm-20-1561", "Ann Palliat Med"),
    29118230: ("Verma V, Allen PK, Simone CB, et al. ", "Addition of Definitive Radiotherapy to Chemotherapy in Patients With Newly Diagnosed Metastatic Nasopharyngeal Cancer.", "J Natl Compr Canc Netw 2017;15(11):1383-1391.", "Verma", 2017, "10.6004/jnccn.2017.7001", "J Natl Compr Canc Netw"),
    28389658: ("Hu J, Kong L, Gao J, et al. ", "Use of Radiation Therapy in Metastatic Nasopharyngeal Cancer Improves Survival: A SEER Analysis.", "Sci Rep 2017;7(1):721.", "Hu", 2017, "10.1038/s41598-017-00655-1", "Sci Rep"),
    32154638: ("Huang T, Su N, Zhang X, et al. ", "Systemic chemotherapy and sequential locoregional radiotherapy in initially metastatic nasopharyngeal carcinoma: Retrospective analysis with 821 cases.", "Head Neck 2020;42(8):1970-1980.", "Huang", 2020, "10.1002/hed.26130", "Head Neck"),
    33194602: ("Sun XS, Liang YJ, Chen QY, et al. ", "Optimizing the Treatment Pattern for De Novo Metastatic Nasopharyngeal Carcinoma Patients: A Large-Scale Retrospective Cohort Study.", "Front Oncol 2020;10:543646.", "Sun", 2020, "10.3389/fonc.2020.543646", "Front Oncol"),
    30665378: ("Sun XS, Liu LT, Liu SL, et al. ", "Identifying optimal candidates for local treatment of the primary tumor among patients with de novo metastatic nasopharyngeal carcinoma: a retrospective cohort study based on Epstein-Barr virus DNA level and tumor response to palliative chemotherapy.", "BMC Cancer 2019;19(1):92.", "Sun", 2019, "10.1186/s12885-019-5281-5", "BMC Cancer"),
    34365221: ("Zeng F, Lu T, Xie F, et al. ", "Effects of locoregional radiotherapy in de novo metastatic nasopharyngeal carcinoma: A real-world study.", "Transl Oncol 2021;14(11):101187.", "Zeng", 2021, "10.1016/j.tranon.2021.101187", "Transl Oncol"),
    35073926: ("Zheng SH, Wang YT, Liu SR, et al. ", "Addition of chemoradiotherapy to palliative chemotherapy in de novo metastatic nasopharyngeal carcinoma: a real-world study.", "Cancer Cell Int 2022;22(1):36.", "Zheng", 2022, "10.1186/s12935-022-02464-7", "Cancer Cell Int"),
    42595962: ("Wan JLY, Chow JCH. ", "Consolidative Radiotherapy After Gemcitabine-Platinum Chemotherapy in De Novo Metastatic Nasopharyngeal Carcinoma: Impact of Chemotherapy Backbone and Prognostic Factors on Survival.", "Asia Pac J Clin Oncol 2026, ahead of print.", "Wan", 2026, "10.1111/ajco.70159", "Asia Pac J Clin Oncol"),
    41331414: ("He SQ, Lv SH, Wen SQ, et al. ", "Efficacy of metastasis-directed therapy in de novo metastatic nasopharyngeal carcinoma patients receiving chemo-immunotherapy and local regional radiotherapy: a multicenter retrospective study.", "BMC Cancer 2025;25(1):1847.", "He", 2025, "10.1186/s12885-025-15175-9", "BMC Cancer"),
    40998268: ("He SQ, Lv SH, Wen SQ, et al. ", "Efficacy of metastatic lesion radiotherapy in de novo metastatic nasopharyngeal carcinoma patients receiving local regional radiotherapy and chemo-immunotherapy: a multicenter retrospective study.", "Radiother Oncol 2025;213:111160.", "He", 2025, "10.1016/j.radonc.2025.111160", "Radiother Oncol"),
    39426079: ("Wen D, Gu L, Long H, et al. ", "Recursive partitioning analysis model for de novo metastatic nasopharyngeal carcinoma treated with locoregional radiotherapy following chemoimmunotherapy.", "ESMO Open 2024;9(11):103960.", "Wen", 2024, "10.1016/j.esmoop.2024.103960", "ESMO Open"),
    42921250: ("Wang X, Chen S, Zhang X, et al. ", "Estimating Individualized Survival Benefit of Consolidative Metastasis-Directed Radiotherapy Following Chemoimmunotherapy in Nasopharyngeal Carcinoma With Exclusive Distant Metastasis.", "MedComm 2026;7(11):e71089.", "Wang", 2026, "10.1002/mco2.71089", "MedComm"),
    41747458: ("Zhao ZY, He SQ, Liu GY, et al. ", "Efficacy of radiotherapy to metastatic lesion in de novo metastatic nasopharyngeal carcinoma patients: A multicenter, propensity score matching study.", "Oral Oncol 2026;175:107907.", "Zhao", 2026, "10.1016/j.oraloncology.2026.107907", "Oral Oncol"),
    38670263: ("Liu Y, Ma J, Zeng XY, et al. ", "Efficacy of metastatic lesion radiotherapy in patients with metastatic nasopharyngeal carcinoma: A multicenter retrospective study.", "Radiother Oncol 2024;196:110311.", "Liu", 2024, "10.1016/j.radonc.2024.110311", "Radiother Oncol"),
    35860835: ("Zhang MX, Liu T, You R, et al. ", "Efficacy of local therapy to metastatic foci in nasopharyngeal carcinoma: large-cohort strictly-matched retrospective study.", "Ther Adv Med Oncol 2022;14:17588359221112486.", "Zhang", 2022, "10.1177/17588359221112486", "Ther Adv Med Oncol"),
    37554098: ("Liu GY, Li Z, Chen XX, et al. ", "Effective of metastasis-directed therapy for de novo metastatic nasopharyngeal carcinoma: A propensity score matched analysis.", "Head Neck 2023;45(10):2571-2579.", "Liu", 2023, "10.1002/hed.27480", "Head Neck"),
    42999892: ("Laskar SG, Kumar A, Malhotra R, et al. ", "Metastasis-directed therapy in addition to definitive locoregional radiotherapy for De novo metastatic nasopharyngeal carcinoma: a retrospective cohort study.", "Clin Transl Radiat Oncol 2027;62:101338.", "Laskar", 2027, "10.1016/j.ctro.2026.101338", "Clin Transl Radiat Oncol"),
    33939262: ("Liao W, He J, Gou Q, et al. ", "Local treatment of metastases plus systemic chemotherapy on overall survival of patients with metastatic nasopharyngeal carcinoma.", "Head Neck 2021;43(8):2423-2433.", "Liao", 2021, "10.1002/hed.26706", "Head Neck"),
    34962007: ("Yang L, Xue Y, Wei Z, et al. ", "Local radiotherapy versus nonradiotherapy to distant lesions for metastatic nasopharyngeal carcinoma: Retrospective cohort study.", "Head Neck 2022;44(3):615-623.", "Yang", 2022, "10.1002/hed.26953", "Head Neck"),
    33116875: ("Liao W, He J, Gou Q, et al. ", "Synchronous Metastatic Nasopharyngeal Carcinoma: Characteristics and Survival of Patients Adding Definitive Nasopharyngeal-Neck Radiotherapy to Systematic Chemotherapy.", "Cancer Manag Res 2020;12:10211-10219.", "Liao", 2020, "10.2147/CMAR.S276286", "Cancer Manag Res"),
    32266152: ("Li XY, Jia GD, Sun XS, et al. ", "Intensive Local Radiotherapy Is Associated With Better Local Control and Prolonged Survival in Bone-Metastatic Nasopharyngeal Carcinoma Patients.", "Front Oncol 2020;10:378.", "Li", 2020, "10.3389/fonc.2020.00378", "Front Oncol"),
    34983459: ("Lin C, Lin S, Zhu L, et al. ", "Optimizing the treatment mode for de novo metastatic nasopharyngeal carcinoma with bone-only metastasis.", "BMC Cancer 2022;22(1):35.", "Lin", 2022, "10.1186/s12885-021-09152-1", "BMC Cancer"),
    38148586: ("Yang J, Liao W, Su S, et al. ", "Long-term outcomes of metastasis-directed stereotactic body radiation therapy in metastatic nasopharyngeal carcinoma.", "Cancer Med 2024;13(1):e6764.", "Yang", 2024, "10.1002/cam4.6764", "Cancer Med"),
    40585874: ("Zhu Y, Xue F. ", "Clinical outcomes and prognostic factors of stereotactic body radiation therapy in metastatic nasopharyngeal carcinoma.", "Ther Adv Med Oncol 2025;17:17588359251351226.", "Zhu", 2025, "10.1177/17588359251351226", "Ther Adv Med Oncol"),
    38262250: ("Li L, Chen L, Fan M, et al. ", "A prospective, single-arm trial of PD-1 inhibitors plus chemoradiotherapy for solitary metachronous metastasis nasopharyngeal carcinoma.", "Oral Oncol 2024;150:106695.", "Li", 2024, "10.1016/j.oraloncology.2024.106695", "Oral Oncol"),
    35790987: ("Lin J, Guo Q, Guo Z, et al. ", "Stereotactic body radiotherapy extends the clinical benefit of PD-1 inhibitors in refractory recurrent/metastatic nasopharyngeal carcinoma.", "Radiat Oncol 2022;17(1):117.", "Lin", 2022, "10.1186/s13014-022-02073-8", "Radiat Oncol"),
    41106122: ("Wang Q, Yang Q, Wang Z, et al. ", "Efficacy of primary lesion re-irradiation in nasopharyngeal carcinoma with synchronous recurrence and distant metastasis.", "Oral Oncol 2025;170:107743.", "Wang", 2025, "10.1016/j.oraloncology.2025.107743", "Oral Oncol"),
    39843651: ("Li L, Deng M, Ren J, et al. ", "Efficacy of radiotherapy in treating local recurrence concomitant with distant metastasis of nasopharyngeal carcinoma: a long-term retrospective multicenter study.", "Clin Exp Metastasis 2025;42(2):11.", "Li", 2025, "10.1007/s10585-025-10329-2", "Clin Exp Metastasis"),
    27567279: ("Zhang L, Huang Y, Hong S, et al. ", "Gemcitabine plus cisplatin versus fluorouracil plus cisplatin in recurrent or metastatic nasopharyngeal carcinoma: a multicentre, randomised, open-label, phase 3 trial.", "Lancet 2016;388(10054):1883-1892.", "Zhang", 2016, "10.1016/S0140-6736(16)31388-5", "Lancet"),
    34379443: ("Hong S, Zhang Y, Yu G, et al. ", "Gemcitabine Plus Cisplatin Versus Fluorouracil Plus Cisplatin as First-Line Therapy for Recurrent or Metastatic Nasopharyngeal Carcinoma: Final Overall Survival Analysis of GEM20110714 Phase III Study.", "J Clin Oncol 2021;39(29):3273-3282.", "Hong", 2021, "10.1200/JCO.21.00396", "J Clin Oncol"),
    34341578: ("Mai HQ, Chen QY, Chen D, et al. ", "Toripalimab or placebo plus chemotherapy as first-line treatment in advanced nasopharyngeal carcinoma: a multicenter randomized phase 3 trial.", "Nat Med 2021;27(9):1536-1543.", "Mai", 2021, "10.1038/s41591-021-01444-0", "Nat Med"),
    38015220: ("Mai HQ, Chen QY, Chen D, et al. ", "Toripalimab Plus Chemotherapy for Recurrent or Metastatic Nasopharyngeal Carcinoma: The JUPITER-02 Randomized Clinical Trial.", "JAMA 2023;330(20):1961-1970.", "Mai", 2023, "10.1001/jama.2023.20181", "JAMA"),
    43222650: ("Chen QY, Chen D, Hu C, et al. ", "First-Line Toripalimab Plus Chemotherapy for Recurrent or Metastatic Nasopharyngeal Carcinoma: Six-Year Survival Follow-Up and Quality of Life From JUPITER-02 Study.", "J Clin Oncol 2026, ahead of print.", "Chen", 2026, "10.1200/JCO-26-01366", "J Clin Oncol"),
    34174189: ("Yang Y, Qu S, Li J, et al. ", "Camrelizumab versus placebo in combination with gemcitabine and cisplatin as first-line treatment for recurrent or metastatic nasopharyngeal carcinoma (CAPTAIN-1st): a multicentre, randomised, double-blind, phase 3 trial.", "Lancet Oncol 2021;22(8):1162-1174.", "Yang", 2021, "10.1016/S1470-2045(21)00302-8", "Lancet Oncol"),
    41609753: ("Huang Y, Sun D, Zhou H, et al. ", "Five-Year Outcome of Camrelizumab Plus Chemotherapy in Recurrent or Metastatic Nasopharyngeal Carcinoma: A Secondary Analysis of the CAPTAIN-1st Randomized Clinical Trial.", "JAMA Oncol 2026;12(3):295-302.", "Huang", 2026, "10.1001/jamaoncol.2025.6245", "JAMA Oncol"),
    37207654: ("Yang Y, Pan J, Wang H, et al. ", "Tislelizumab plus chemotherapy as first-line treatment for recurrent or metastatic nasopharyngeal cancer: A multicenter phase 3 trial (RATIONALE-309).", "Cancer Cell 2023;41(6):1061-1072.e4.", "Yang", 2023, "10.1016/j.ccell.2023.04.014", "Cancer Cell"),
    41746630: ("Yang Y, Yen CJ, Pan J, et al. ", "First-Line Tislelizumab Plus Chemotherapy for Recurrent or Metastatic Nasopharyngeal Cancer: Three-Year Follow-Up of the Phase 3 RATIONALE-309 Randomized Clinical Trial.", "JAMA Oncol 2026;12(4):384-393.", "Yang", 2026, "10.1001/jamaoncol.2026.0020", "JAMA Oncol"),
    38671587: ("Yang Y, Pan J, Chen N, et al. ", "Effects of tislelizumab on health-related quality of life in patients with recurrent or metastatic nasopharyngeal cancer.", "Head Neck 2024;46(9):2301-2314.", "Yang", 2024, "10.1002/hed.27785", "Head Neck"),
    41946687: ("Huang S, Liu F, Qu S, et al. ", "Anti-PD-1 antibody penpulimab plus chemotherapy for recurrent or metastatic nasopharyngeal carcinoma: a randomized, double-blind phase 3 study.", "Signal Transduct Target Ther 2026;11(1).", "Huang", 2026, "10.1038/s41392-026-02645-0", "Signal Transduct Target Ther"),
    38897625: ("Liu GY, Ye YF, Jiang YF, et al. ", "Nab-paclitaxel, cisplatin, and capecitabine versus cisplatin and gemcitabine as first line chemotherapy in patients with recurrent or metastatic nasopharyngeal carcinoma: randomised phase 3 clinical trial.", "BMJ 2024;385:e077890.", "Liu", 2024, "10.1136/bmj-2023-077890", "BMJ"),
    39241963: ("Toh HC, Yang MH, Wang HM, et al. ", "Gemcitabine, carboplatin, and Epstein-Barr virus-specific autologous cytotoxic T lymphocytes for recurrent or metastatic nasopharyngeal carcinoma: VANCE, an international randomized phase III trial.", "Ann Oncol 2024;35(12):1181-1190.", "Toh", 2024, "10.1016/j.annonc.2024.08.2344", "Ann Oncol"),
    35175316: ("Liu GY, Li WZ, Wang DS, et al. ", "Effect of Capecitabine Maintenance Therapy Plus Best Supportive Care vs Best Supportive Care Alone on Progression-Free Survival Among Patients With Newly Diagnosed Metastatic Nasopharyngeal Carcinoma Who Had Received Induction Chemotherapy: A Phase 3 Randomized Clinical Trial.", "JAMA Oncol 2022;8(4):553-561.", "Liu", 2022, "10.1001/jamaoncol.2021.7366", "JAMA Oncol"),
    36075994: ("Lu Y, Huang H, Yang H, et al. ", "Maintenance therapy improves the survival outcomes of patients with metastatic nasopharyngeal carcinoma responding to first-line chemotherapy: a multicentre, randomized controlled clinical study.", "J Cancer Res Clin Oncol 2023;149(8):4327-4338.", "Lu", 2023, "10.1007/s00432-022-04341-2", "J Cancer Res Clin Oncol"),
    35678594: ("Lu Y, Jiang Z, Lin H, et al. ", "Association of Epstein-Barr virus DNA and SAA with S1 maintenance therapy outcomes in patients with metastatic nasopharyngeal carcinoma.", "Future Oncol 2022;18(22):2441-2451.", "Lu", 2022, "10.2217/fon-2022-0010", "Future Oncol"),
    39198304: ("Hu L, Huang Y, Zhang J. ", "Maintenance treatment with oral anticancer agents after first-line chemotherapy in patients with recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Eur Arch Otorhinolaryngol 2025;282(2):589-595.", "Hu", 2025, "10.1007/s00405-024-08920-6", "Eur Arch Otorhinolaryngol"),
    40577355: ("Li YF, Chen Y, Cheng H, et al. ", "Anti-PD-1 antibody with or without capecitabine as maintenance therapy after first-line therapy of recurrent or metastatic nasopharyngeal carcinoma.", "Oncologist 2025;30(7).", "Li", 2025, "10.1093/oncolo/oyaf188", "Oncologist"),
    34837744: ("Zhou T, Yang Y, Ma S, et al. ", "Bevacizumab versus placebo in combination with paclitaxel and carboplatin as first-line treatment for recurrent or metastatic nasopharyngeal carcinoma: a multicentre, randomised, open-label, phase II trial.", "ESMO Open 2021;6(6):100313.", "Zhou", 2021, "10.1016/j.esmoop.2021.100313", "ESMO Open"),
    34084103: ("Yang H, Lu Y, Xu Z, et al. ", "Gemcitabine Plus Platinum versus Docetaxel Plus Platinum as First-Line Therapy for Metastatic Nasopharyngeal Carcinoma: A Randomized Clinical Study.", "Saudi J Med Med Sci 2021;9(2):125-134.", "Yang", 2021, "10.4103/sjmms.sjmms_471_20", "Saudi J Med Med Sci"),
    9332680: ("Jelić S, Kovcin V, Milanović N, et al. ", "Randomized study of zorubicin versus zorubicin-cisplatin in undifferentiated carcinoma of the nasopharynx (UCNT).", "Ann Oncol 1997;8(8):739-44.", "Jelić", 1997, "10.1023/a:1008210527637", "Ann Oncol"),
    25342504: ("Zheng J, Lin J, Wang L, et al. ", "Metastatic nasopharyngeal carcinoma outcomes in patients on cisplatin with nolatrexed or 5-fluorouracil.", "Oncol Res Treat 2014;37(10):540-4.", "Zheng", 2014, "10.1159/000368107", "Oncol Res Treat"),
    22306907: ("Li JJ, Gu MF, Pan K, et al. ", "Autologous cytokine-induced killer cell transfusion in combination with gemcitabine plus cisplatin regimen chemotherapy for metastatic nasopharyngeal carcinoma.", "J Immunother 2012;35(2):189-95.", "Li", 2012, "10.1097/CJI.0b013e318241d9de", "J Immunother"),
    42093316: ("Huang S, Han YQ, Yang KY, et al. ", "Penpulimab and Gemcitabine With or Without Anlotinib in Metastatic Nasopharyngeal Carcinoma: A Randomized, Open-Label, Multicenter Phase 2 Study.", "Int J Cancer 2026;159(9):2231-2243.", "Huang", 2026, "10.1002/ijc.70542", "Int J Cancer"),
    21256000: ("Zhao YY, Xue C, Hou X, et al. ", "Changes of bone resorption marker (NTX) in chemotherapy plus zoledronic acid versus chemotherapy alone for nasopharyngeal cancer patients with bone metastases.", "Eur J Cancer 2011;47(6):848-53.", "Zhao", 2011, "10.1016/j.ejca.2010.12.004", "Eur J Cancer"),
    39602325: ("Yu Z, Hong S, Yu H, et al. ", "Efficacy and safety of immune checkpoint inhibitors in the treatment of recurrent or metastatic nasopharyngeal carcinoma: A systematic review and meta-analysis.", "Chin Med J 2025;138(5):531-539.", "Yu", 2025, "10.1097/CM9.0000000000003371", "Chin Med J"),
    38914820: ("Wang S, Huang X, Li R, et al. ", "Immune checkpoint inhibitor combined with chemotherapy versus chemotherapy alone in the first-line treatment for recurrent or metastatic nasopharyngeal carcinoma: a meta-analysis of random controlled trials.", "Eur Arch Otorhinolaryngol 2024;281(10):5111-5118.", "Wang", 2024, "10.1007/s00405-024-08768-w", "Eur Arch Otorhinolaryngol"),
    37227161: ("Guven DC, Stephen B, Sahin TK, et al. ", "Immunotherapy in the First-Line Treatment of Advanced Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis.", "Laryngoscope 2024;134(1):7-17.", "Guven", 2024, "10.1002/lary.30754", "Laryngoscope"),
    39797440: ("Yan X, Chen S, Dai G, et al. ", "Efficacy and safety of PD-1 inhibitor plus chemotherapy in advanced nasopharyngeal carcinoma: A meta-analysis.", "Tumori 2025;111(1):88-99.", "Yan", 2025, "10.1177/03008916241302924", "Tumori"),
    36407786: ("Polintan ET, Canicula SK, Catahay JA, et al. ", "Adjunctive PD-1 inhibitor versus standard chemotherapy in recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Ther Adv Med Oncol 2022;14:17588359221137429.", "Polintan", 2022, "10.1177/17588359221137429", "Ther Adv Med Oncol"),
    37488978: ("Sun H, Bu F, Li L, et al. ", "Efficacy and Safety of Immune Checkpoint Inhibitors Combined With Chemotherapy as First-line Treatment for Recurrent or Metastatic Nasopharyngeal Carcinoma: A Network Meta-analysis of Randomized Controlled Trials.", "Ann Pharmacother 2024;58(4):349-359.", "Sun", 2024, "10.1177/10600280231188171", "Ann Pharmacother"),
    40552283: ("Cai T, Lin C, Li Q, et al. ", "Efficacy and safety of first-line treatments for recurrent or metastatic nasopharyngeal carcinoma: a systematic review and network meta-analysis.", "Front Immunol 2025;16:1485609.", "Cai", 2025, "10.3389/fimmu.2025.1485609", "Front Immunol"),
    37435624: ("Han J, Zeng N, Tian K, et al. ", "First-line immunotherapy combinations for recurrent or metastatic nasopharyngeal carcinoma: An updated network meta-analysis and cost-effectiveness analysis.", "Head Neck 2023;45(9):2246-2258.", "Han", 2023, "10.1002/hed.27452", "Head Neck"),
    35668931: ("Zhu Y, Liu K, Ding D, et al. ", "Chemo-Immunotherapy Regimes for Recurrent or Metastatic Nasopharyngeal Carcinoma: A Network Meta-Analysis and Cost-Effectiveness Analysis.", "Front Pharmacol 2022;13:858207.", "Zhu", 2022, "10.3389/fphar.2022.858207", "Front Pharmacol"),
    41234878: ("Qiu L, Wei Q, Hu Y, et al. ", "Efficacy, safety and cost-effectiveness of chemo-immunotherapy combinations for recurrent or metastatic nasopharyngeal carcinoma: an updated systematic review and cost-effectiveness analysis.", "Transl Cancer Res 2025;14(10):7102-7118.", "Qiu", 2025, "10.21037/tcr-2025-415", "Transl Cancer Res"),
    42376655: ("Sun W, Liu Y, Dong H, et al. ", "Efficacy, long-term survival and safety of different PD-1 inhibitors plus chemotherapy in recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Front Oncol 2026;16:1849030.", "Sun", 2026, "10.3389/fonc.2026.1849030", "Front Oncol"),
    38037076: ("Luo J, Xiao W, Hua F, et al. ", "Efficacy and safety of PD-1 inhibitors in recurrent or metastatic nasopharyngeal carcinoma patients after failure of platinum-containing regimens: a systematic review and meta-analysis.", "BMC Cancer 2023;23(1):1172.", "Luo", 2023, "10.1186/s12885-023-11318-y", "BMC Cancer"),
    36413976: ("Yeo BSY, Song HJJMD, Soong YL, et al. ", "Efficacy of Anti-PD1 Blockade in Treating Recurrent or Metastatic Nasopharyngeal Cancer: A Systematic Review and Meta-analysis.", "Oral Oncol 2023;136:106242.", "Yeo", 2023, "10.1016/j.oraloncology.2022.106242", "Oral Oncol"),
    41861185: ("Bai W, Xu S, Miao L, et al. ", "PD-1/PD-L1 inhibitors in recurrent or metastatic nasopharyngeal carcinoma: A systematic review and meta-analysis.", "Medicine 2026;105(12):e47828.", "Bai", 2026, "10.1097/MD.0000000000047828", "Medicine"),
    36699086: ("Yan L, Ren B, Hu R, et al. ", "Are PD-1 inhibitors effective for recurrent/metastatic nasopharyngeal carcinoma? Meta-analysis and systematic review.", "Front Pharmacol 2022;13:1095734.", "Yan", 2022, "10.3389/fphar.2022.1095734", "Front Pharmacol"),
    32182550: ("Wang BC, Cao RB, Fu C, et al. ", "The efficacy and safety of PD-1/PD-L1 inhibitors in patients with recurrent or metastatic nasopharyngeal carcinoma: A systematic review and meta-analysis.", "Oral Oncol 2020;104:104640.", "Wang", 2020, "10.1016/j.oraloncology.2020.104640", "Oral Oncol"),
    34045134: ("Xiao L, Kang W, Liao J, et al. ", "Efficacy and tolerability of immunotherapy in advanced nasopharyngeal carcinoma with or without chemotherapy: a meta-analysis.", "Braz J Otorhinolaryngol 2022;88 Suppl 1(Suppl 1):S70-S81.", "Xiao", 2022, "10.1016/j.bjorl.2021.04.002", "Braz J Otorhinolaryngol"),
    31238988: ("Lv JW, Li JY, Luo LN, et al. ", "Comparative safety and efficacy of anti-PD-1 monotherapy, chemotherapy alone, and their combination therapy in advanced nasopharyngeal carcinoma: findings from recent advances in landmark trials.", "J Immunother Cancer 2019;7(1):159.", "Lv", 2019, "10.1186/s40425-019-0636-7", "J Immunother Cancer"),
    38887234: ("Xu R, Wong CHL, Chan KSK, et al. ", "PD-L1 expression as a potential predictor of immune checkpoint inhibitor efficacy and survival in patients with recurrent or metastatic nasopharyngeal cancer: a systematic review and meta-analysis of prospective trials.", "Front Oncol 2024;14:1386381.", "Xu", 2024, "10.3389/fonc.2024.1386381", "Front Oncol"),
    37063822: ("Qian X, Chen H, Tao Y. ", "Biomarkers predicting clinical outcomes in nasopharyngeal cancer patients receiving immune checkpoint inhibitors: A systematic review and meta-analysis.", "Front Immunol 2023;14:1146898.", "Qian", 2023, "10.3389/fimmu.2023.1146898", "Front Immunol"),
    30023364: ("Ma SX, Zhou T, Huang Y, et al. ", "The efficacy of first-line chemotherapy in recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Ann Transl Med 2018;6(11):201.", "Ma", 2018, "10.21037/atm.2018.05.14", "Ann Transl Med"),
    36327674: ("Xue S, Song G, Zhu Y, et al. ", "The efficacy and safety of VEGF/VEGFR inhibitors in patients with recurrent or metastatic nasopharyngeal carcinoma: A meta-analysis.", "Oral Oncol 2022;135:106231.", "Xue", 2022, "10.1016/j.oraloncology.2022.106231", "Oral Oncol"),
    35836539: ("Lin H, Weng X, Wu X, et al. ", "The efficacy and safety of apatinib in patients with recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Transl Cancer Res 2022;11(6):1770-1780.", "Lin", 2022, "10.21037/tcr-22-1467", "Transl Cancer Res"),
    38803463: ("An Z, He L, Chen T, et al. ", "The efficacy and safety of EGFR-TKI in recurrent/metastatic nasopharyngeal carcinoma patients: A systematic review and meta-analysis.", "Laryngoscope Investig Otolaryngol 2024;9(3):e1279.", "An", 2024, "10.1002/lio2.1279", "Laryngoscope Investig Otolaryngol"),
    42811914: ("Hu R, Li T, Luo Z, et al. ", "Efficacy and Safety of PD-1/PD-L1 Inhibitors Combined With Anti-Angiogenic Tyrosine Kinase Inhibitors for Recurrent or Metastatic Nasopharyngeal Carcinoma: A Systematic Review and Single-Arm Meta-Analysis.", "Cancer Med 2026;15(10):e72340.", "Hu", 2026, "10.1002/cam4.72340", "Cancer Med"),
    41258596: ("Gao J, Zong D, He Y, et al. ", "Efficacy and safety of PD-1 inhibitors combined with anti-angiogenic agents in patients with recurrent or metastatic nasopharyngeal carcinoma: a systematic review and meta-analysis.", "Discov Oncol 2025;16(1):2204.", "Gao", 2025, "10.1007/s12672-025-04049-y", "Discov Oncol"),
    40450144: ("Li Y, Liang Y, Ye P, et al. ", "Effectiveness and safety of camrelizumab plus apatinib in treating recurrent/metastatic nasopharyngeal carcinoma: a single-arm meta-analysis.", "Eur Arch Otorhinolaryngol 2025;282(11):5509-5518.", "Li", 2025, "10.1007/s00405-025-09482-x", "Eur Arch Otorhinolaryngol"),
    38615584: ("Yeo BSY, Lee RS, Lim NE, et al. ", "Efficacy and Safety of Cell-based Immunotherapy in The Treatment of Recurrent or Metastatic Nasopharyngeal Carcinoma - A Systematic Review and Meta-analysis.", "Oral Oncol 2024;152:106786.", "Yeo", 2024, "10.1016/j.oraloncology.2024.106786", "Oral Oncol"),
    39838362: ("Htet H, Anaghan JRJ, Jaiprakash H, et al. ", "Efficacy and safety of molecular targeted therapies in nasopharyngeal carcinoma: a network meta-analysis.", "BMC Cancer 2025;25(1):110.", "Htet", 2025, "10.1186/s12885-025-13528-y", "BMC Cancer"),
    36535566: ("Chan ATC, Lee VHF, Hong RL, et al. ", "Pembrolizumab monotherapy versus chemotherapy in platinum-pretreated, recurrent or metastatic nasopharyngeal cancer (KEYNOTE-122): an open-label, randomized, phase III trial.", "Ann Oncol 2023;34(3):251-261.", "Chan", 2023, "10.1016/j.annonc.2022.12.007", "Ann Oncol"),
    41631899: ("Chan ATC, Lee VHF, Hong RL, et al. ", "Analysis of Plasma Epstein-Barr Virus DNA and Clinical Outcomes to Pembrolizumab or Chemotherapy in Recurrent/Metastatic Nasopharyngeal Cancer in KEYNOTE-122.", "Cancer Med 2026;15(2):e71496.", "Chan", 2026, "10.1002/cam4.71496", "Cancer Med"),
    34433653: ("Even C, Wang HM, Li SH, et al. ", "Phase II, Randomized Study of Spartalizumab (PDR001), an Anti-PD-1 Antibody, versus Chemotherapy in Patients with Recurrent/Metastatic Nasopharyngeal Cancer.", "Clin Cancer Res 2021;27(23):6413-6423.", "Even", 2021, "10.1158/1078-0432.CCR-21-0822", "Clin Cancer Res"),
    39826567: ("Chong WQ, Low JL, Tay JK, et al. ", "Pembrolizumab with or without bevacizumab in platinum-resistant recurrent or metastatic nasopharyngeal carcinoma: a randomised, open-label, phase 2 trial.", "Lancet Oncol 2025;26(2):175-186.", "Chong", 2025, "10.1016/S1470-2045(24)00677-6", "Lancet Oncol"),
    41125110: ("Yang Y, Zhou H, Tang L, et al. ", "Izalontamab brengitecan, an EGFR and HER3 bispecific antibody-drug conjugate, versus chemotherapy in heavily pretreated recurrent or metastatic nasopharyngeal carcinoma: a multicentre, randomised, open-label, phase 3 study in China.", "Lancet 2025;406(10516):2235-2243.", "Yang", 2025, "10.1016/S0140-6736(25)01954-3", "Lancet"),
    42309209: ("Han F, Xiang YQ, Wang XH, et al. ", "Becotatug vedotin for recurrent/metastatic nasopharyngeal carcinoma (Magic-M001): a multicenter, randomized trial.", "Ann Oncol 2026;37(10):1414-1422.", "Han", 2026, "10.1016/j.annonc.2026.06.003", "Ann Oncol"),
    41720100: ("Han F, Lv X, Zhou YJ, et al. ", "Becotatug vedotin, MRG003, in previously treated recurrent or metastatic nasopharyngeal carcinoma: A multicenter, single-arm, phase IIa trial.", "Med 2026;7(4):101029.", "Han", 2026, "10.1016/j.medj.2026.101029", "Med"),
    42641116: ("Ruan DY, Wang FH, Zhou Y, et al. ", "Becotatug Vedotin Combined With Pucotenlimab in Platinum- and Immunotherapy-Resistant Recurrent or Metastatic Nasopharyngeal Carcinoma.", "J Clin Oncol 2026;44(28):2690-2699.", "Ruan", 2026, "10.1200/JCO-26-00640", "J Clin Oncol"),
    36735896: ("Ding X, Zhang WJ, You R, et al. ", "Camrelizumab Plus Apatinib in Patients With Recurrent or Metastatic Nasopharyngeal Carcinoma: An Open-Label, Single-Arm, Phase II Study.", "J Clin Oncol 2023;41(14):2571-2582.", "Ding", 2023, "10.1200/JCO.22.01450", "J Clin Oncol"),
    37580352: ("Yuan L, Jia GD, Lv XF, et al. ", "Camrelizumab combined with apatinib in patients with first-line platinum-resistant or PD-1 inhibitor resistant recurrent/metastatic nasopharyngeal carcinoma: a single-arm, phase 2 trial.", "Nat Commun 2023;14(1):4893.", "Yuan", 2023, "10.1038/s41467-023-40402-x", "Nat Commun"),
    37415845: ("Ding X, Hua YJ, Zou X, et al. ", "Camrelizumab plus famitinib in patients with recurrent or metastatic nasopharyngeal carcinoma treated with PD-1 blockade: data from a multicohort phase 2 study.", "EClinicalMedicine 2023;61:102043.", "Ding", 2023, "10.1016/j.eclinm.2023.102043", "EClinicalMedicine"),
    37593221: ("Lu N, Jiang YF, Xia WX, et al. ", "Efficacy and safety of sintilimab plus bevacizumab in metastatic nasopharyngeal carcinoma after failure of platinum-based chemotherapy: an open-label phase 2 study.", "EClinicalMedicine 2023;62:102136.", "Lu", 2023, "10.1016/j.eclinm.2023.102136", "EClinicalMedicine"),
    33492986: ("Wang FH, Wei XL, Feng J, et al. ", "Efficacy, Safety, and Correlative Biomarkers of Toripalimab in Previously Treated Recurrent or Metastatic Nasopharyngeal Carcinoma: A Phase II Clinical Trial (POLARIS-02).", "J Clin Oncol 2021;39(7):704-712.", "Wang", 2021, "10.1200/JCO.20.02712", "J Clin Oncol"),
    29584545: ("Ma BBY, Lim WT, Goh BC, et al. ", "Antitumor Activity of Nivolumab in Recurrent and Metastatic Nasopharyngeal Carcinoma: An International, Multicenter Study of the Mayo Clinic Phase 2 Consortium (NCI-9742).", "J Clin Oncol 2018;36(14):1412-1418.", "Ma", 2018, "10.1200/JCO.2017.77.0388", "J Clin Oncol"),
    28837405: ("Hsu C, Lee SH, Ejadi S, et al. ", "Safety and Antitumor Activity of Pembrolizumab in Patients With Programmed Death-Ligand 1-Positive Nasopharyngeal Carcinoma: Results of the KEYNOTE-028 Study.", "J Clin Oncol 2017;35(36):4050-4056.", "Hsu", 2017, "10.1200/JCO.2017.73.3675", "J Clin Oncol"),
    37188668: ("Lim DW, Kao HF, Suteja L, et al. ", "Clinical efficacy and biomarker analysis of dual PD-1/CTLA-4 blockade in recurrent/metastatic EBV-associated nasopharyngeal carcinoma.", "Nat Commun 2023;14(1):2781.", "Lim", 2023, "10.1038/s41467-023-38407-7", "Nat Commun"),
    38387261: ("Chen QY, Guo SS, Luo Y, et al. ", "Efficacy and safety of cadonilimab in previously treated recurrent or metastatic nasopharyngeal carcinoma(COMPASSION-06): A phase II multicenter study.", "Oral Oncol 2024;151:106723.", "Chen", 2024, "10.1016/j.oraloncology.2024.106723", "Oral Oncol"),
    40069710: ("Jiang Y, Bei W, Wang L, et al. ", "Efficacy and safety of cadonilimab (PD-1/CTLA-4 bispecific) in combination with chemotherapy in anti-PD-1-resistant recurrent or metastatic nasopharyngeal carcinoma: a single-arm, open-label, phase 2 trial.", "BMC Med 2025;23(1):152.", "Jiang", 2025, "10.1186/s12916-025-03985-4", "BMC Med"),
    42307653: ("Low JL, Chong WQ, Hui EP, et al. ", "A Multicentre Phase II Study of Trifluridine/Tipiracil in Recurrent/Metastatic Platinum-Resistant Nasopharyngeal Carcinomas.", "Clin Cancer Res 2026;32(17):3768-3775.", "Low", 2026, "10.1158/1078-0432.CCR-26-1167", "Clin Cancer Res"),
    42729623: ("He S, Bei WX, Lu N, et al. ", "Efficacy and safety of liposomal irinotecan plus nimotuzumab in immune checkpoint inhibitor-refractory recurrent or metastatic nasopharyngeal carcinoma: a single-arm, open-label, phase II trial.", "EClinicalMedicine 2026;99:104170.", "He", 2026, "10.1016/j.eclinm.2026.104170", "EClinicalMedicine"),
    42933448: ("Guo QJ, Liu Q, Bossi P, et al. ", "Curative-intent management of de novo metastatic nasopharyngeal carcinoma: an evidence-based consensus guideline from the International Collaborating Oncology Organisations.", "Lancet Oncol 2026;27(11):e557-e570.", "Guo", 2026, "10.1016/S1470-2045(26)00347-5", "Lancet Oncol"),
    43008245: ("Jiang W, Ismaila N, Chua ML, et al. ", "Treatment of Recurrent and/or Metastatic Nasopharyngeal Carcinoma: CSCO and ASCO Joint Guideline.", "J Clin Oncol 2026, ahead of print.", "Jiang", 2026, "10.1200/JCO-26-02650", "J Clin Oncol"),
}


def _links(p):
    r = REF[p]
    return sp(PL(r[1].rstrip("."), r[3], r[4], pmid=p, doi=r[5]))


def c(p):
    """Full citation with links."""
    r = REF[p]
    return f"{r[0]}{r[1]} {r[2]}{_links(p)}."


def s(p):
    """Short citation (first author, journal, year) with a PubMed link, for grouped entries."""
    r = REF[p]
    return f"{r[3]}, {r[6]} {r[4]} (" + a(f"https://pubmed.ncbi.nlm.nih.gov/{p}/", "PubMed") + ")"


def pub(p, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{p}/")


def gr(p, label):
    r = REF[p]
    return GR(label, r[1].rstrip("."), r[3], r[4], pmid=p, doi=r[5])


# ================================================================== curative intent: PD-1 inhibitors

CONTINUUM = E("CONTINUUM (China, 9 hospitals; NCT03700476)", "gemcitabine/cisplatin induction then cisplatin-RT, with vs without sintilimab through all phases, high-risk stage III-IVA", [
    "Randomised phase III, open label; 425 patients, December 2018 - March 2020 (sintilimab 210, standard 215). Stage III-IVA without T3-4N0 and T3N1, age 18-65. Sintilimab 200 mg every 3 weeks for 12 cycles: 3 with induction, 3 with RT, 6 adjuvant. Primary endpoint: event-free survival (EFS).",
    c(38824941),
    ("Outcomes (sintilimab vs standard), median follow-up 41.9 months:", [
        "3-year EFS 86% (95% CI 81-90) vs 76% (70-81); stratified HR 0.59 (0.38-0.92), p=0.019.",
        "No overall survival benefit reported; the authors ask for longer follow-up.",
    ]),
    "Toxicity: grade 3-4 events 74% vs 65% (stomatitis 33% vs 30%, leucopenia 26% vs 22%, neutropenia 24% vs 21%); grade 3-4 immune-related events 10%. Deaths 2 (both considered immune-related) vs 1.",
    "Conclusion: sintilimab added to chemoradiotherapy improved EFS with more, but manageable, toxicity; whether it becomes standard depends on longer follow-up.",
], read=[pub(38824941)], tags=[ABS])

DIPPER = E("DIPPER (China, 11 centres; NCT03427827)", "adjuvant camrelizumab vs observation after induction chemotherapy and chemoradiotherapy, T4N1 or T1-4N2-3", [
    "Randomised phase III, open label; 450 patients, August 2018 - November 2021 (camrelizumab 226, observation 224), all after completed induction-concurrent chemoradiotherapy (69.96 Gy in 33 fractions). Camrelizumab 200 mg every 3 weeks for 12 cycles. Primary endpoint: event-free survival (EFS).",
    c(40079940),
    ("Outcomes (camrelizumab vs observation), median follow-up 39 months:", [
        "3-year EFS 86.9% vs 77.3%; stratified HR 0.56 (95% CI 0.36-0.89), p=0.01.",
        "3-year distant metastasis-free survival 92.4% vs 84.5%, HR 0.54 (0.30-0.97); locoregional relapse-free survival 92.8% vs 87.0%, HR 0.53 (0.28-0.99).",
        "3-year overall survival 96.4% vs 92.9%, HR 0.80 (0.35-1.82).",
    ]),
    "Toxicity: grade 3-4 events 11.2% vs 3.2%; reactive capillary endothelial proliferation grade 1-2 in 85.8%, grade 3-4 in 2%. No significant loss of quality of life.",
    "Conclusion: adjuvant camrelizumab improved EFS with manageable toxicity.",
], read=[pub(40079940), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11907361/")])

CAMRE = E("Concurrent and adjuvant camrelizumab (China, 7 hospitals; NCT04453826)", "cisplatin-RT with vs without camrelizumab during and after RT, high risk after gemcitabine/cisplatin induction", [
    "Randomised phase III, open label; 390 patients, August 2020 - June 2022 (camrelizumab 194, standard 196). After 3 cycles of gemcitabine/cisplatin: stage IVA (T4 or N3), or stage II-III with stable or progressive disease or still detectable EBV DNA. IMRT with cisplatin 200 mg/m2 in 2 cycles; camrelizumab 200 mg every 3 weeks, 2 concurrent and 17 adjuvant cycles. Primary endpoint: progression-free survival (PFS).",
    c(41667193),
    ("Outcomes (camrelizumab vs standard), median follow-up 39.9 months:", [
        "3-year PFS 83.4% (95% CI 78.3-88.8) vs 71.3% (65.2-77.9); stratified HR 0.51 (0.34-0.77), p=0.001.",
        "3-year distant metastasis-free survival 88.9% vs 80.7%, HR 0.54 (0.32-0.90); locoregional relapse-free survival 92.8% vs 83.2%, HR 0.38 (0.21-0.70). Of the locoregional relapses, 13 of 14 vs 30 of 32 were in-field.",
        "3-year overall survival 94.8% vs 92.2%, HR 0.59 (0.27-1.28).",
    ]),
    "Toxicity: acute grade 3-4 events 50.5% vs 48.7% (mucositis 21.0% vs 22.2%); late grade 3-4 events 3.2% vs 3.7%; grade 3-4 immune-related events 10.2%; steroids needed in 5.4%.",
    "Conclusion: camrelizumab during and after chemoradiotherapy improved PFS, distant and locoregional control in patients with high-risk disease after induction; survival data need longer follow-up.",
], read=[pub(41667193), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12887725/")])

DIAMOND = E("DIAMOND (China, 13 hospitals; NCT04907370)", "toripalimab plus gemcitabine/cisplatin induction, then RT without vs with concurrent cisplatin, T4N1 or T1-4N2-3", [
    "Randomised phase III, open label, non-inferiority; 532 patients, August 2021 - July 2022 (266 per arm). Toripalimab 240 mg every 3 weeks for 17 cycles in both arms (3 induction, 3 with RT, 11 adjuvant). IMRT 69.96 Gy at 2.12 Gy per fraction. Standard arm: cisplatin 100 mg/m2 every 3 weeks x2 with RT. Co-primary endpoints: failure-free survival (FFS; margin 8%) and all-grade vomiting.",
    c(40839372) + " A correction appeared in JAMA 2025;334(18):1682.",
    ("Outcomes (no concurrent cisplatin vs cisplatin), median follow-up 37.0 months:", [
        "3-year FFS 88.3% vs 87.6%; difference 0.7% (lower limit of the one-sided 95% CI -3.9%), p=0.002 for non-inferiority; stratified HR 0.92 (95% CI 0.66-1.79 as printed), p=0.73.",
        "3-year overall survival 96.1% vs 96.5% (10 vs 9 deaths, p=0.81); locoregional recurrence-free survival 92.9% vs 93.6% (p=0.70); distant metastasis-free survival 93.2% vs 91.6% (p=0.40).",
    ]),
    "Toxicity: vomiting of any grade 26.2% vs 59.8% (p less than 0.001); acute grade 3-4 events 52.3% vs 63.6%. Quality of life and tolerability were better without concurrent cisplatin.",
    "Conclusion: when toripalimab is part of all phases, concurrent cisplatin could be left out without loss of failure-free survival. Both arms had a PD-1 inhibitor, so the trial does not test omission of cisplatin without one.",
], read=[pub(40839372), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12371549/")])

TORI2 = E("Neoadjuvant and adjuvant toripalimab (Sun Yat-sen, China; NCT03925090)", "toripalimab vs placebo before and after cisplatin-RT, no induction chemotherapy, stage III-IVA with EBV DNA of 1500 copies/mL or more", [
    "Randomised (2:1), double-blind, single-centre phase II; 150 patients, December 2019 - December 2021 (toripalimab 100, placebo 50). Toripalimab 240 mg every 2 weeks x2, then IMRT with cisplatin 100 mg/m2 on days 1, 22 and 43, then toripalimab every 3 weeks for up to 8 cycles. Primary endpoint: 2-year progression-free survival (PFS).",
    c(39522541),
    ("Outcomes (toripalimab vs placebo), median follow-up 37.8 months:", [
        "2-year PFS 92.0% (95% CI 86.7-97.3) vs 74.0% (61.8-86.2); stratified HR 0.40 (0.18-0.89), p=0.019.",
    ]),
    "Toxicity: grade 3 or higher mucositis 28% vs 20%, leucopenia 40% vs 44%; late hearing loss 8% vs 8%; grade 3 or higher immune-related events 10% vs 0. No treatment-related deaths with toripalimab.",
    "Conclusion: a 'sandwich' of toripalimab around chemoradiotherapy is promising; the authors propose a phase III comparison with gemcitabine/cisplatin induction.",
], read=[pub(39522541)], tags=[RP2, ABS])

SINTICAP = E("Adjuvant sintilimab-capecitabine (China; NCT05201859)", "adjuvant sintilimab plus capecitabine vs capecitabine alone after induction chemotherapy and chemoradiotherapy, suboptimal response to induction", [
    "Randomised phase II, open label; 150 patients, May 2022 - October 2023 (76 vs 74). Stage II-IVA (without T2N0) with detectable EBV DNA and/or stable or progressive disease after induction. Sintilimab 200 mg for 10 cycles; capecitabine 1000 mg/m2 twice daily on days 1-14 every 3 weeks for 8 cycles in both arms. Primary endpoint: 2-year progression-free survival (PFS).",
    c(43231476),
    "Outcomes (with vs without sintilimab), median follow-up 41.0 months: 2-year PFS 88.2% (90% CI 80.4-93.0) vs 87.8% (79.9-92.8); stratified HR 0.87 (90% CI 0.44-1.72), p=0.77.",
    "Toxicity: grade 3 or higher neutropenia 12% vs 6%, hand-foot syndrome 8% vs 10%, anaemia 8% vs 8%; two grade 3 immune-mediated myocarditis with sintilimab. No treatment-related deaths.",
    "Conclusion: no significant gain from adding sintilimab to adjuvant capecitabine; with few events a relevant benefit cannot be excluded.",
], read=[pub(43231476)], tags=[RP2, ABS])

CONPELAN = E("CONPELAN (KCSG HN19-09, South Korea)", "consolidation pembrolizumab vs placebo after chemoradiotherapy, unselected stage II-IVB", [
    "Randomised (2:1), placebo-controlled phase II; 53 of 112 planned patients (pembrolizumab 34, placebo 19). RT of at least 60 Gy and cisplatin of at least 180 mg/m2 before entry; most patients had normal EBV DNA. Pembrolizumab 200 mg every 3 weeks for up to 17 cycles. Primary endpoint: 3-year progression-free survival (PFS).",
    c(42168759),
    "Outcomes: 3-year PFS 56.5% vs 57.8% (one-sided p=0.142); stratified HR 0.408 (80% CI 0.159-1.047). Only 11 events.",
    "Toxicity: grade 3 or higher events 8.8%, only with pembrolizumab; no treatment-related deaths.",
    "Conclusion: endpoint not met; the trial reached 47% of its planned size and is hypothesis-generating. It was run in a non-endemic country.",
], read=[pub(42168759), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13653293/")], tags=[RP2, "Underpowered"])

IOMETA = E("Meta-analyses of PD-1 inhibitors with curative chemoradiotherapy", "randomised trials, aggregate data", [
    ("Srinivasmurthy 2026: CONTINUUM, DIPPER and the phase II toripalimab trial, 1022 patients. " + c(42819186), [
        "Progression- or event-free survival HR 0.54 (95% CI 0.40-0.72); distant metastasis-free survival HR 0.52 (0.36-0.75); locoregional recurrence-free survival HR 0.47 (0.31-0.71); overall survival HR 0.77 (0.49-1.20). More immune-related events; most radiotherapy-related toxicity not significantly increased.",
    ]),
    ("Stawarz 2026: the three phase III trials CONTINUUM, DIPPER and DIAMOND, 1237 patients. To be read with caution: both DIAMOND arms received toripalimab, so it does not test PD-1 blockade, and the per-trial hazard ratios in its Table 2 (0.53, 0.62 and 0.65) differ from those in the trial reports (0.59, 0.56 and 0.92). " + c(41669379), [
        "As published: event- or failure-free survival HR 0.66 (95% CI 0.49-0.89); distant metastasis-free survival HR 0.61 (0.43-0.85); locoregional relapse-free survival HR 0.67 (0.41-1.11); overall survival HR 0.94 (0.60-1.48).",
    ]),
    ("Other aggregate-data meta-analyses:", [
        s(41286686) + ": 2 trials, 575 patients; distant metastasis OR 0.50 (95% CI 0.30-0.85), locoregional recurrence OR 0.43 (0.22-0.81), overall survival HR 0.83 (0.48-1.43), grade 3 or higher events OR 1.50 (1.04-2.17).",
        s(40913058) + ": induction chemo-immunotherapy, 7 studies, 1680 patients; complete response OR 2.61 (95% CI 1.55-4.38) vs induction chemotherapy; pooled complete response 24.3%.",
        s(43072315) + ": network of 15 trials, 5160 patients; vs chemoradiotherapy alone, distant metastasis-free survival HR 0.23 (95% CI 0.11-0.49) for concurrent-adjuvant camrelizumab, 0.23 (0.10-0.51) for adjuvant camrelizumab, 0.25 (0.11-0.53) for sintilimab in all phases.",
    ]),
], read=[pub(41669379, "PubMed abstract (Stawarz)"), pub(42819186, "PubMed abstract (Srinivasmurthy)"), pub(41286686, "Liu"), pub(40913058, "Wu"), pub(43072315, "Zeng"), ("PMC full text (Stawarz)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12883717/")], tags=[META])

IOPH2 = E("PD-1 inhibitors with curative radiotherapy: single-arm phase II trials", "background to the randomised trials", [
    ("Concurrent cisplatin left out:", [
        "PLATINUM (NCT03984357), 152 patients, nivolumab x12 with induction chemotherapy and RT, no concurrent cisplatin; median follow-up 43 months: 3-year failure-free survival 88.5% (95% CI 83.4-93.8), overall survival 97.9%; acute grade 3-4 events 40.2%, late 5.2%. " + s(40020668) + ". Patient-reported outcomes: decline came mainly from RT, not from induction or nivolumab; 44.1% reached social reintegration. " + s(41690301) + ".",
    ]),
    ("Added to induction chemotherapy and chemoradiotherapy:", [
        "N3 disease, 49 patients, camrelizumab and apatinib with induction: 1-year distant metastasis-free survival 98%, complete response after induction 26.5%, grade 3 or higher toxicity 65.3%. " + s(38310101) + ".",
        "North China, 57 patients, camrelizumab with docetaxel/cisplatin, then chemoradiotherapy and maintenance: 3-year disease-free survival 84% at a median follow-up of 21 months. " + s(40016735) + ".",
        "Toripalimab with gemcitabine/cisplatin induction, 91 patients: complete response 33.0%; 2-year locoregional recurrence-free survival 97.1%. " + s(43022375) + ".",
        "T4 or N3, 21 patients treated, tislelizumab with gemcitabine/cisplatin induction: 3-year event-free survival 80.0%. " + s(43127346) + ".",
        "Non-endemic China, 38 patients, camrelizumab with gemcitabine/cisplatin induction: response 89.4%, 1-year disease-free survival 94.7%. " + s(41859748) + ".",
    ]),
], read=[pub(40020668, "PLATINUM"), pub(41690301, "PLATINUM quality of life"), pub(38310101, "Liang"), pub(40016735, "Wang"), pub(43022375, "Cao"), pub(43127346, "Li"), pub(41859748, "Zhou")], tags=[SA2, ABS])

IOTOX = E("Toxicity of PD-1 inhibitors given with radiotherapy", "mucositis and immune-related events", [
    "Severe oral mucositis: multicentre cohort of 840 patients, 215 matched pairs: 42.8% with vs 43.3% without a PD-1 inhibitor. The risk was higher with a PD-1 inhibitor in patients under 45 years, after docetaxel-based induction (TPF/X or TP) and with a neutrophil-to-lymphocyte ratio of 2.5 or more before RT; model checked in 197 CONTINUUM patients. " + c(40651471),
    "Immune-related events across 27 trials in nasopharyngeal carcinoma (all stages): any grade 69.1% (95% CI 50.4-80.7), grade 3 or higher 8.1% (6.1-10.6); hypothyroidism 22.4%, rash 10.7%, pneumonia 1.5%; 17 deaths. No difference by stage, treatment line or combination. " + c(41653927),
], read=[pub(40651471, "PubMed abstract (Zou)"), pub(41653927, "PubMed abstract (Wu)")], tags=[RETRO, META, ABS])

# ================================================================== metastatic: radiotherapy

YOU = E("You 2020 (NCT02111460) - extra details", "locoregional RT after cisplatin/5-FU vs cisplatin/5-FU alone, de novo metastatic", [
    "Adds to the trial report above. No longer-term report was found. RT began 21 days after the last cycle: IMRT 70 Gy to the primary tumour, 60-66 Gy to the nodes, 56-66 Gy and 50-60 Gy to the elective volumes, all in 33 fractions (the original entry below says 25). Closed at 126 of 204 planned patients because of the imbalance in deaths.",
    c(32701129),
    ("Outcomes (with vs without RT):", [
        "Overall survival HR 0.42 (95% CI 0.23-0.77), p=0.004; 2-year rate 76.4% (64.4-88.4) vs 54.5% (41.0-68.0).",
        "Progression-free survival HR 0.36 (0.23-0.57).",
        "Late grade 3 or higher hearing loss 5.2% and trismus 3.4% with RT.",
    ]),
    "Note: neither arm had a PD-1 inhibitor or gemcitabine. No randomised trial of locoregional RT with first-line chemo-immunotherapy has reported results yet (see the cohorts below).",
], read=[pub(32701129), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7378870/")])

SBRTRCT = E("Camrelizumab with or without SBRT (China, 3 centres; NCT04830267)", "camrelizumab vs camrelizumab plus SBRT to one metastasis, recurrent or metastatic, no earlier immunotherapy", [
    "Randomised phase II; 39 patients, April 2021 - August 2023 (camrelizumab 20, plus SBRT 19), at least 2 lesions; 43.6% had 3 or fewer lesions, 46.2% liver involvement. SBRT 27 Gy in 3 fractions on alternate days to one lesion. Primary endpoint: response of the lesions that were not irradiated.",
    c(39454735),
    ("Outcomes (with vs without SBRT), median follow-up 25.8 months:", [
        "Response of unirradiated lesions 26.3% vs 30.0% (p=1.0); disease control of these lesions 73.7% vs 60.0% (p=0.571).",
        "Median progression-free survival 9.3 vs 8.8 months (p=0.750).",
        "Exploratory: longer overall survival with SBRT in patients with more than 3 lesions, HR 0.23 (95% CI 0.07-0.77).",
    ]),
    "Toxicity: grade 3 or higher 15.8% vs 20.0%.",
    "Conclusion: no abscopal effect was shown; the endpoint was not met. The trial irradiated a single lesion, so it does not test ablation of all metastases.",
], read=[pub(39454735)], tags=[RP2, ABS])

HYPO = E("Hypofractionated vs conventional RT (China; NCT03598218)", "both with chemotherapy, initially metastatic", [
    "Randomised, multicentre phase II; 35 patients, May 2014 - June 2020, 28 analysed (7 excluded). 60 Gy in 25 fractions (n=17) vs 69.96 Gy in 33 fractions (n=18). Primary endpoint: progression-free survival (PFS).",
    c(37480994),
    "Outcomes (hypofractionated vs conventional): 2-year PFS 33.3% vs 30.0%, HR 1.09 (95% CI 0.45-2.65), p=0.843; 2-year overall survival 66.7% vs 62.5%, HR 0.88 (0.31-2.51), p=0.806.",
    "Toxicity: no acute grade 3-4 events. Hearing loss in 2 vs 3 patients (one grade 3, hypofractionated); one mucosal necrosis with hypofractionation.",
    "Conclusion: the authors favour a lower total dose with larger fractions; the trial is far too small to show equivalence.",
], read=[pub(37480994)], tags=[RP2, ABS])

SHANG = E("GP vs TPF before locoregional RT (China, single centre)", "4-6 cycles of gemcitabine/cisplatin vs docetaxel/cisplatin/5-FU, then locoregional RT, de novo metastatic", [
    "Randomised phase II; 146 patients, 1:1. Primary endpoint: overall survival (OS). RT dose not given in the abstract.",
    c(39488901),
    "Outcomes (GP vs TPF), median follow-up 60.0 months: median OS 35.4 vs 34.8 months (p=0.2609); 5-year OS 40.1% (95% CI 29.6-54.2) vs 27.2% (17.9-41.3), HR 0.79 (0.53-1.20); median progression-free survival 15.8 vs 14.3 months (p=0.2318).",
    "Toxicity: more grade 3-4 neutropenia, leucopenia, nausea and diarrhoea with TPF.",
    "Conclusion: similar efficacy. The trial also gives a benchmark of long-term survival after chemotherapy plus locoregional RT without immunotherapy.",
], read=[pub(39488901)], tags=[RP2, ABS])

LRRTIO = E("Locoregional RT after first-line chemotherapy plus a PD-1 inhibitor", "cohorts comparing patients with and without RT, de novo metastatic", [
    "All are retrospective, mostly from southern China and probably partly overlapping; patients given RT were selected after response, so selection and immortal-time bias remain despite matching or weighting.",
    ("With vs without locoregional RT:", [
        "Hu 2023, 4 centres, 163 patients: median progression-free survival (PFS) 28 vs 15 months after weighting (p less than 0.001). Benefit only with undetectable EBV DNA after 4-6 cycles, HR 0.41 (95% CI 0.22-0.79); detectable, HR 1.30 (0.59-2.87). " + c(37660406),
        "He 2025, 4 centres, 546 patients: 3-year PFS 53.2% vs 31.2%; after matching (244 vs 122) RT was not an independent factor (p=0.156). Better 3-year PFS with RT in oligometastatic disease (70.6% vs 49.3%) and with undetectable EBV DNA (57.9% vs 43.4%), not in polymetastatic disease (35.8% vs 27.8%, p=0.17). " + c(39709030),
        "Wen 2025, 500 patients: from a 6-month landmark, median PFS not reached vs 21.5 months (p less than 0.001). Benefit in low-risk patients (not reached vs 23.6 months), none in high-risk patients (18.3 vs 16.5 months, p=0.210); model of LDH, EBV DNA after treatment, number of lesions and liver metastases. " + c(40081316),
        "Liu 2023, 273 patients: 1-year PFS 80.6% vs 65.1%, overall survival 98.3% vs 89.5%; median follow-up 18 months. " + s(37837738) + ".",
        "Chen 2024, 90 patients: better overall survival with RT in the high-risk group only. " + s(38366057) + ".",
    ]),
    ("Who may do without RT:", [
        "He 2025, 398 patients: 2-year PFS with vs without RT 69.8% vs 45.1% (HR 0.45) in 'partial responders' prone to isolated locoregional progression, but 81.4% vs 73.4% (p=0.28) in durable responders and 12.4% vs 8.6% (p=0.33) in resistant disease. " + c(41331509),
    ]),
], read=[pub(37660406, "Hu"), pub(39709030, "He (Radiother Oncol)"), pub(40081316, "Wen"), pub(37837738, "Liu"), pub(38366057, "Chen"), pub(41331509, "He (NPJ Precis Oncol)")], tags=[RETRO, ABS])

SALV = E("Immediate vs salvage locoregional RT after response to chemo-immunotherapy (Sun Yat-sen, China)", "RT at once vs only at locoregional progression, de novo metastatic, complete or partial response", [
    "Retrospective cohort, July 2018 - July 2025: 439 responders to at least 4 cycles of platinum chemotherapy plus a PD-1 inhibitor; 331 had immediate RT, 108 deferred RT (32 of them later had salvage RT). The deferred group had more disease (3 or fewer lesions 23.1% vs 51.4%).",
    c(42962562),
    ("Outcomes after weighting (deferred vs immediate), median follow-up 35.0 months:", [
        "Overall survival HR 0.93 (95% CI 0.54-1.59), p=0.78; 2-year rate 97.4% vs 90.1%, 3-year 88.5% vs 84%.",
        "Locoregional control worse, HR 4.78 (2.98-7.66); distant control better, HR 0.62 (0.41-0.95).",
    ]),
    "Toxicity: radiotherapy-related effects much more frequent with immediate RT.",
    "Conclusion: deferring RT until locoregional progression did not shorten survival among responders. Single-centre and non-randomised, so a hypothesis for trials.",
], read=[pub(42962562), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13733456/")], tags=[RETRO])

SEQ = E("PD-1 inhibitor during RT, target volumes and maintenance", "de novo metastatic, chemo-immunotherapy plus locoregional RT", [
    "Concurrent PD-1 inhibitor: 238 patients, 185 with and 53 without PD-1 blockade during RT. From a 12-month landmark, concurrent use went with worse progression-free survival (PFS), weighted HR 3.189 (95% CI 1.352-7.524), p=0.008, and worse distant control; locoregional control was similar. The best results came from PD-1 blockade before and after, but not during RT. Small groups, retrospective. " + c(42828792),
    "Gross disease only: 45 patients, RT to the primary tumour, retropharyngeal nodes and involved neck nodes without elective volumes. Median follow-up 45 months: no recurrence in the omitted regions; 3-year locoregional recurrence-free survival 95.4%, PFS 44.6%, overall survival 90.8%; acute grade 3-4 mucositis 8.9%, dermatitis 4.4%. " + c(39318329),
    "Maintenance: 258 patients with disease control after chemo-immunotherapy and RT: 2-year PFS 69.7% with vs 53.5% without maintenance immunotherapy, HR 0.581, p=0.006; gain up to about 15 months of treatment. " + c(39991777),
], read=[pub(42828792, "PubMed abstract (Wu)"), pub(39318329, "PubMed abstract (Jin)"), pub(39991777, "PubMed abstract (Hu)")], tags=[RETRO, ABS])

CHEN = E("Toripalimab with sequential chemoradiotherapy (China; NCT04398056)", "single-arm phase II, de novo metastatic", [
    "22 patients, May 2020 - January 2021: 6 cycles of cisplatin/5-FU, then IMRT 70 Gy to the primary tumour and 60-66 Gy to the nodes in 33 fractions, with toripalimab 240 mg every 3 weeks from day 1 of RT for up to 2 years.",
    c(37951218),
    "Outcomes: response 3 months after RT 81.8% (complete 22.7%); 3-year progression-free survival 44.9% (95% CI 26.4-76.3).",
    "Toxicity: grade 3-4 events 68.2%, mucositis 31.8%.",
    "Smaller series: 16 patients after immunochemotherapy and locoregional RT, no deaths at a median of 28 months, 3-year progression-free survival 50.1%, grade 3 or higher mucositis 12.5%. " + s(38317293) + ".",
], read=[pub(37951218), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10694661/"), pub(38317293, "PubMed abstract (Ma)")], tags=[SA2])

LRRTMETA = E("Meta-analyses of locoregional RT in metastatic disease", "aggregate data, almost all from retrospective cohorts", [
    ("With chemo-immunotherapy:", [
        "Ma 2026: 7 studies, 802 patients. Progression-free survival (PFS) HR 0.48 (95% CI 0.38-0.60); overall survival HR 0.52 (0.18-1.61), not significant. Pooled grade 3-4 mucositis 9.57%, dermatitis 3.5%, ear toxicity 1.37%. " + c(42366617),
        "Wu 2026 (ASCO 2026 abstract 6039): 6 studies; longer PFS and overall survival with RT, with the greatest benefit after a partial or complete response, with undetectable EBV DNA after treatment and in oligometastatic disease; pooled figures could not be checked. " + a("https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.6039", "Abstract"),
    ]),
    ("With chemotherapy alone:", [
        "Wang 2021: 15 retrospective studies and the randomised trial above, 3402 patients. Overall survival HR 0.45 (95% CI 0.40-0.52), PFS HR 0.37 (0.29-0.49). " + c(33474951),
    ]),
], read=[pub(42366617, "PubMed abstract (Ma)"), ("ASCO abstract 6039", "https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.6039"), pub(33474951, "PubMed abstract (Wang)")], tags=[META, ABS])

LRRTCT = E("Locoregional RT in the chemotherapy era: other large cohorts", "de novo metastatic", [
    ("With vs without locoregional RT:", [
        "NCDB, 555 patients, RT of 60 Gy or more: median overall survival (OS) 25.8 vs 13.7 months, p less than 0.001. " + s(29118230) + ".",
        "SEER 1988-2012, 679 patients: OS HR 0.50 (95% CI 0.41-0.60). " + s(28389658) + ".",
        "821 patients: 3-year OS 40.3% after chemotherapy then RT, 11.7% after chemotherapy alone. " + s(32154638) + ".",
        "Sun Yat-sen, 502 patients: 3-year OS 63.7% vs 31.8%, HR 0.52 (0.40-0.68). " + s(33194602) + ". In the same series, a gain only with undetectable EBV DNA and response after chemotherapy: 3-year OS 80.4% vs 45.3%. " + s(30665378) + ".",
        "168 patients: 3-year OS 66.3% vs 25.2% in oligometastatic disease (up to 5 lesions in up to 2 organs); 38.9% vs 11.5% (p=0.115) in polymetastatic disease. " + s(34365221) + ".",
    ]),
    ("Concurrent chemotherapy during that RT - conflicting results:", [
        "355 patients: 5-year OS 53.0% with vs 36.2% without; matched 55.7% vs 39.0% (p=0.034). " + s(35073926) + ".",
        "The 502-patient series above: no benefit, HR 1.31 (95% CI 0.92-1.86).",
    ]),
    "Hong Kong 2014-2024, 66 patients, gemcitabine/platinum then RT of 60 Gy or more: median progression-free survival 6.8 months, OS 22.3 months; grade 3 dermatitis 18.2%, two treatment-related deaths; liver metastases and carboplatin went with worse progression-free survival. " + s(42595962) + ".",
], read=[pub(29118230, "NCDB"), pub(28389658, "SEER"), pub(32154638, "Huang"), pub(33194602, "Sun 2020"), pub(30665378, "Sun 2019"), pub(34365221, "Zeng"), pub(35073926, "Zheng"), pub(42595962, "Wan")], tags=[RETRO, REG, ABS])

MDT = E("RT and other local treatment of the metastases", "comparative cohorts", [
    "No results of a randomised trial of treating all metastases were found. Patients treated locally were selected (oligometastatic disease in 88% vs 41% in the Tata series), so these comparisons are biased towards local treatment.",
    ("With chemo-immunotherapy and locoregional RT:", [
        "He 2025, 4 centres, 364 patients (94 treated): progression-free survival (PFS) HR 0.6 (95% CI 0.38-0.93) after matching; gain in the low-risk group only. " + s(41331414) + ". Probably overlapping report, 347 patients: 3-year PFS 82.8% vs 69.1% (p=0.031) in low-risk patients (few metastases, undetectable EBV DNA), no gain at medium or high risk. " + s(40998268) + ".",
        "Wen 2024, 364 patients: gain only in the medium-risk group, 2-year PFS 77.5% vs 64.0%, HR 0.535 (0.297-0.966). " + s(39426079) + ".",
        "Wang 2026, 1083 patients with distant metastases only, emulated trial: 4.2 months more 3-year restricted mean PFS (95% CI 2.4-5.9) with RT to the metastases. " + s(42921250) + ".",
    ]),
    ("Mixed or chemotherapy era:", [
        "Zhao 2026, 1503 patients: 3-year overall survival (OS) 79.0% vs 65.8% after matching, HR 0.64; larger gain with a total dose above 60 Gy EQD2. " + s(41747458) + ".",
        "Liu 2024, 1157 patients: OS HR 0.67; authors suggest a BED of at least 56 Gy. " + s(38670263) + ".",
        "Zhang 2022, 2041 patients: 5-year OS 46.2% vs 31.6%, HR 0.634; benefit for liver and lung, not for bone metastases (p=0.614). " + s(35860835) + ".",
        "Liu 2023, 107 matched pairs: OS HR 0.640; gain in low-risk patients only (5-year OS 69.9% vs 57.8%). " + s(37554098) + ".",
        "Laskar 2027 (Tata, India), 54 patients: multivariable recurrence-free survival HR 0.27 (95% CI 0.08-0.98), OS HR 0.25 (0.06-1.13, not significant). " + s(42999892) + ".",
        "Smaller cohorts: 147 patients, median OS 55.6 vs 17.6 months after matching " + s(33939262) + "; 109 patients, OS HR 0.482 (95% CI 0.278-0.834) " + s(34962007) + "; 150 patients, no added benefit on top of locoregional RT, 25.8 vs 35.1 months " + s(33116875) + ".",
    ]),
    ("Bone metastases, dose:", [
        "300 patients: 60-75 Gy in 30-35 fractions vs lower doses, bone relapse-free survival HR 0.53 (95% CI 0.37-0.78), OS HR 0.63 (0.46-0.84). " + s(32266152) + ".",
        "131 patients with bone-only disease: no significant gain from RT to bone, and none from more than 30 Gy. " + s(34983459) + ".",
    ]),
], read=[pub(41331414, "He (BMC Cancer)"), pub(40998268, "He (Radiother Oncol)"), pub(39426079, "Wen"), pub(42921250, "Wang"), pub(41747458, "Zhao"), pub(38670263, "Liu 2024"), pub(35860835, "Zhang"), pub(37554098, "Liu 2023"), pub(42999892, "Laskar"), pub(33939262, "Liao 2021"), pub(34962007, "Yang"), pub(33116875, "Liao 2020"), pub(32266152, "Li"), pub(34983459, "Lin")], tags=[RETRO, ABS])

SBRT = E("SBRT of metastases: series", "dose and local control", [
    "West China Hospital, 54 patients, 76 sites (51.3% lung, 35.5% liver); median 48 Gy at 8 Gy per fraction. Median follow-up 49 months: 3-year local control 89.1%, progression-free survival (PFS) 29.4%, overall survival (OS) 57.9%; median OS longer with a BED of 80 Gy or more (not reached vs 29.5 months, p=0.004) and with 1-5 metastases. " + c(38148586),
    "62 patients, 84 lesions; usually 48 Gy in 8 Gy or 50 Gy in 10 Gy fractions to thorax and abdomen, 24 Gy in 8 Gy or 35 Gy in 7 Gy fractions to bone. Median follow-up 44 months: 3-year local control 86.5%, PFS 35.5%, OS 87.2%; better PFS when all lesions were treated and with first-line therapy. " + c(40585874),
    "Radical treatment of metachronous metastases: prospective single-arm trial, 47 patients, PD-1 inhibitor plus chemotherapy, then RT to the metastases (median 45 Gy) with a PD-1 inhibitor, then maintenance. Median follow-up 16.5 months: response 85.1%, 2-year PFS 47.7%, OS 78.4%. " + c(38262250),
    "SBRT after failure of a PD-1 inhibitor: 7 of 8 patients irradiated, response in 6 of 7, no abscopal effect in the 3 assessable patients. " + s(35790987) + ".",
], read=[pub(38148586, "PubMed abstract (Yang)"), ("PMC full text (Yang)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10807683/"), pub(40585874, "PubMed abstract (Zhu)"), ("PMC full text (Zhu)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12202923/"), pub(38262250, "PubMed abstract (Li)"), pub(35790987, "PubMed abstract (Lin)")], tags=[RETRO, "Prospective single-arm"])

SYNCREC = E("Local recurrence together with distant metastases", "re-irradiation of the primary site or systemic therapy alone", [
    "Sun Yat-sen, 2008-2024, 248 patients: re-irradiation of the primary lesion did not improve overall survival (OS) or local control in the whole group; exploratory 5-year OS 87.5% vs 37.2% (p=0.031) with EBV DNA of 4000 copies/mL or less. " + c(41106122),
    "Five hospitals, 52 patients: median OS 47.1 months with chemotherapy plus RT, 24.2 months with chemotherapy plus a PD-1 inhibitor, 10.8 months with chemotherapy (overall p=0.071). RT helped in oligometastatic disease (50.1 vs 24.1 months, p=0.021), not in polymetastatic disease (8.6 vs 14.8 months). " + c(39843651),
], read=[pub(41106122, "PubMed abstract (Wang)"), pub(39843651, "PubMed abstract (Li)")], tags=[RETRO, ABS])

# ================================================================== metastatic: first-line systemic therapy

GEM = E("GEM20110714 (China, 22 hospitals; NCT01528618)", "gemcitabine/cisplatin vs 5-FU/cisplatin, first line", [
    "Randomised phase III, open label; 362 patients, February 2012 - October 2015 (181 per arm). Gemcitabine 1 g/m2 on days 1 and 8 vs 5-FU 4 g/m2 over 96 hours, both with cisplatin 80 mg/m2, every 3 weeks for up to 6 cycles. Primary endpoint: progression-free survival (PFS).",
    c(27567279) + " Final survival: " + c(34379443),
    ("Outcomes (gemcitabine vs 5-FU):", [
        "Median PFS 7.0 vs 5.6 months; HR 0.55 (95% CI 0.44-0.68), p less than 0.0001.",
        "Final overall survival (OS), median follow-up 69.5 months: median 22.1 (19.2-25.0) vs 18.6 (15.4-21.7) months, HR 0.72 (0.58-0.90), p=0.004; 5-year OS 19.2% vs 7.8%.",
        "Subgroup: HR close to 1.00 in de novo metastatic disease.",
    ]),
    "Toxicity: grade 3-4 leucopenia 29% vs 9%, neutropenia 23% vs 13%, thrombocytopenia 13% vs 2%, mucosal inflammation 0 vs 14%. No treatment-related deaths.",
    "Conclusion: gemcitabine/cisplatin became the first-line chemotherapy backbone.",
], read=[pub(27567279, "PubMed abstract (2016)"), pub(34379443, "PubMed abstract (2021)"), ("PMC full text (2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8500603/")])

JUP = E("JUPITER-02 (China, Taiwan, Singapore; NCT03581786)", "gemcitabine/cisplatin with toripalimab vs placebo, then maintenance for up to 2 years, first line", [
    "Randomised phase III, double-blind, 35 centres; 289 patients, November 2018 - October 2019 (toripalimab 146, placebo 143). Primary endpoint: progression-free survival (PFS) by blinded review.",
    c(34341578) + " Corrections: Nat Med 2022;28:214 and 2026;32:4784. Final PFS and overall survival: " + c(38015220) + " Six-year report: " + c(43222650),
    ("Outcomes (toripalimab vs placebo):", [
        "Final median PFS 21.4 vs 8.2 months, HR 0.52 (95% CI 0.37-0.73).",
        "Six-year follow-up (data to June 2025): median overall survival 64.8 (38.8-not estimable) vs 33.7 (26.7-44.2) months, HR 0.62 (0.45-0.85), nominal p=0.0027. EBV DNA clearance by cycle 3 went with longer survival in both arms.",
        "Benefit with high and low PD-L1 expression. Quality of life maintained; better swallowing and social eating scores.",
    ]),
    "Toxicity: grade 3 or higher events 89.0% vs 89.5% (2021 report); immune-related events of grade 3 or higher 9.6% vs 1.4%; stopping toripalimab or placebo 11.6% vs 4.9%.",
    "Conclusion: durable survival benefit from toripalimab with first-line chemotherapy.",
], read=[pub(34341578, "PubMed abstract (2021)"), pub(38015220, "PubMed abstract (2023)"), pub(43222650, "PubMed abstract (2026)")], tags=[ABS])

CAP = E("CAPTAIN-1st (China, 28 hospitals; NCT03707509)", "gemcitabine/cisplatin with camrelizumab vs placebo, then maintenance, first line", [
    "Randomised phase III, double-blind; 263 patients, November 2018 - November 2019 (camrelizumab 134, placebo 129); 4-6 cycles. Primary endpoint: progression-free survival (PFS) by independent review.",
    c(34174189) + " Five-year report: " + c(41609753),
    ("Outcomes (camrelizumab vs placebo):", [
        "Median PFS 9.7 (95% CI 8.3-11.4) vs 6.9 (5.9-7.3) months, HR 0.54 (0.39-0.76), one-sided p=0.0002.",
        "Overall survival, median follow-up 63.5 months: median 34.5 (29.4-45.7) vs 26.6 (19.8-33.5) months, HR 0.74 (0.55-0.99), p=0.047; adjusted for an age imbalance HR 0.65 (0.48-0.89). 5-year rate 37.8% vs 24.2%.",
    ]),
    "Toxicity: grade 3 or higher neutropenia 64% vs 66%, anaemia 40% vs 44%; serious events 44% vs 37%; treatment-related deaths 5 (4%) vs 1.",
    "Conclusion: camrelizumab improved survival at 5 years. Of the 65 five-year survivors 63 had no EBV DNA at baseline or cleared it within 3 cycles.",
], read=[pub(34174189, "PubMed abstract (2021)"), pub(41609753, "PubMed abstract (2026)"), ("PMC full text (2026)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12856745/")])

RAT = E("RATIONALE-309 (Asia, 42 sites; NCT03924986)", "gemcitabine/cisplatin with tislelizumab vs placebo, first line, crossover allowed", [
    "Randomised phase III, double-blind; 263 patients, April 2019 - September 2020 (tislelizumab 131, placebo 132); 4-6 cycles. Primary endpoint: progression-free survival (PFS) by independent review.",
    c(37207654) + " Three-year report: " + c(41746630) + " Quality of life: " + c(38671587),
    ("Outcomes at the 3-year follow-up (tislelizumab vs placebo):", [
        "Median PFS 9.6 (95% CI 7.6-11.6) vs 7.4 (5.6-7.6) months, HR 0.53 (0.39-0.71).",
        "Median overall survival 45.3 (33.4-not estimable) vs 31.8 (25.0-not estimable) months, HR 0.73 (0.51-1.05); 3-year rate 55.6% vs 46.4%. 52.3% of the placebo arm crossed over; crossover-adjusted HR 0.62 (0.40-0.97) by the two-stage method and 0.56 (0.27-1.19) by the rank-preserving method.",
        "Quality of life: no difference to cycle 4; less pain by cycle 8 with tislelizumab.",
    ]),
    "Toxicity: rates of grade 3 or higher events comparable; immune-mediated events 53.4% vs 37.7%, mostly grade 1-2.",
    "Conclusion: lasting PFS benefit; the survival difference was not statistically significant in the unadjusted analysis.",
], read=[pub(37207654, "PubMed abstract (2023)"), pub(41746630, "PubMed abstract (2026)"), ("PMC full text (2026)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12947082/"), pub(38671587, "Quality of life")])

PEN = E("Penpulimab phase III (36 sites in China, 10 outside Asia; NCT04974398)", "gemcitabine with cisplatin or carboplatin, with penpulimab vs placebo, first line", [
    "Randomised phase III, double-blind; 291 patients (penpulimab 144, placebo 147), up to 6 cycles then maintenance. Only 11 patients came from outside Asia. Primary endpoint: progression-free survival (PFS) by blinded review.",
    c(41946687),
    ("Outcomes at the interim analysis (penpulimab vs placebo), median follow-up 19.1 months:", [
        "Median PFS 9.63 vs 7.00 months, HR 0.45 (95% CI 0.33-0.62), p less than 0.0001.",
        "Overall survival immature, HR 0.94 (0.63-1.40); 46.3% of the placebo arm crossed over to penpulimab and 28.6% had another PD-1 inhibitor.",
    ]),
    "Toxicity: grade 3 or higher treatment-related events 89.0% vs 85.9%; grade 3 or higher immune-related events 4.1%.",
    "Conclusion: clear PFS benefit, no survival benefit shown so far.",
], read=[pub(41946687), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13056984/")])

TAG = E("Tagitanlimab (KL-A167) phase III (KL167-III-08; NCT05294172)", "gemcitabine/cisplatin with the PD-L1 inhibitor tagitanlimab vs placebo, first line", [
    "Randomised (2:1) phase III; 295 patients, June 2022 - May 2023 (tagitanlimab 197, placebo 98). Primary endpoint: progression-free survival (PFS) by blinded review. Presented at ASCO 2025; no full paper found.",
    ("Outcomes (tagitanlimab vs placebo), median follow-up 11.7 months:", [
        "Median PFS not reached vs 7.9 months, HR 0.47 (95% CI 0.33-0.66), one-sided p less than 0.0001; 12-month PFS 56.7% vs 26.7%.",
        "Overall survival immature, HR 0.62 (0.32-1.22); 36.7% of the placebo arm crossed over.",
    ]),
    "Toxicity: grade 3 or higher treatment-related neutropenia 57.9% vs 49.0%, anaemia 38.6% vs 40.8%.",
], read=[("OncoDaily report of the ASCO 2025 presentation", "https://oncodaily.com/oncolibrary/tagitanlimab-at-asco-2025")], tags=[CONG, "Secondary source"])

NAB = E("Nab-TPC vs gemcitabine/cisplatin (China, 4 hospitals; ChiCTR1900027112)", "nab-paclitaxel, cisplatin and capecitabine then capecitabine maintenance vs gemcitabine/cisplatin, first line", [
    "Randomised phase III, open label, stopped at the planned interim analysis; 81 patients of about 134 planned, October 2019 - August 2022 (41 vs 40); all had distant metastases. Nab-paclitaxel 200 mg/m2 and cisplatin 60 mg/m2 on day 1, capecitabine 1000 mg/m2 twice daily on days 1-14, up to 6 cycles, then capecitabine for up to 2 years; control up to 6 cycles, then best supportive care. Primary endpoint: progression-free survival (PFS).",
    c(38897625) + " A correction appeared in BMJ 2024;385:q1381.",
    ("Outcomes (nab-TPC vs gemcitabine/cisplatin):", [
        "Median follow-up 15.8 months: median PFS 11.3 (95% CI 9.7-12.9) vs 7.7 (6.5-9.0) months, HR 0.43 (0.25-0.73), p=0.002. Updated June 2023: 11.9 vs 7.6 months, HR 0.39 (0.24-0.65).",
        "Response 83% vs 63% (p=0.05). Overall survival immature (8 deaths in each arm).",
    ]),
    "Toxicity: grade 3-4 leucopenia 10% vs 33%, neutropenia 15% vs 40%, anaemia 2% vs 20%.",
    "Conclusion: longer PFS and less marrow toxicity, but small, without a PD-1 inhibitor, and with maintenance in one arm only.",
], read=[pub(38897625), ("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11190944/")])

VANCE = E("VANCE (Singapore, Malaysia, Taiwan, Thailand, USA; NCT02578641)", "gemcitabine/carboplatin x4 then EBV-specific T cells vs gemcitabine/carboplatin x6, first line", [
    "Randomised phase III, 30 sites; 330 patients. Primary endpoint: overall survival.",
    c(39241963),
    "Outcomes (with vs without T cells): median overall survival 25.0 vs 24.9 months, HR 1.19 (95% CI 0.91-1.56), p=0.194.",
    "Toxicity: one serious (grade 2) event related to the T cells.",
    "Conclusion: safe, but no survival gain from adoptive T-cell therapy.",
], read=[pub(39241963)], tags=[ABS])

MAINT = E("Oral maintenance chemotherapy after first-line chemotherapy", "capecitabine or S-1 vs no maintenance, before the PD-1 era", [
    ("Capecitabine (Sun Yat-sen; NCT02460419), randomised phase III, 104 patients with newly diagnosed metastatic disease controlled after 4-6 cycles of paclitaxel/cisplatin/capecitabine. " + c(35175316), [
        "Median follow-up 33.8 months: median progression-free survival (PFS) 35.9 (95% CI 20.5-not reached) vs 8.2 (6.4-10.0) months, HR 0.44 (0.26-0.74), p=0.002. Grade 3-4 anaemia 12.0%, hand-foot syndrome 10.0%.",
    ]),
    ("S-1 (5 hospitals in Guangxi; ChiCTR-IOR-16007939), randomised, 204 enrolled and 183 evaluable (88 vs 95). " + c(36075994) + " Biomarker report: " + s(35678594) + ".", [
        "Median follow-up 24.3 months: median PFS 16.9 vs 9.3 months, overall survival 33.6 vs 20.6 months (both p less than 0.001). Mostly grade 1-2 skin pigmentation, mucositis and hand-foot syndrome.",
    ]),
    "Meta-analysis of these two trials (294 patients as counted there): PFS HR 0.44 (95% CI 0.34-0.58), overall survival HR 0.42 (0.30-0.58). " + c(39198304),
    "With a PD-1 inhibitor: retrospective, 58 patients given capecitabine plus PD-1 maintenance and 174 matched patients on PD-1 maintenance alone: 2-year PFS 66.8% vs 51.3% (p=0.0063), with more grade 3-4 hand-foot syndrome. " + c(40577355),
], read=[pub(35175316, "Capecitabine"), pub(36075994, "S-1"), ("PMC full text (S-1)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10349704/"), pub(39198304, "Meta-analysis"), pub(40577355, "Capecitabine plus PD-1")])

SMALL = E("Other randomised trials of first-line systemic therapy", "small trials", [
    ("One line per trial:", [
        "Bevacizumab (NCT02250599), phase II, 80 patients, carboplatin/paclitaxel with vs without bevacizumab 7.5 mg/kg: median progression-free survival (PFS) 7.5 vs 6.5 months, HR 0.71 (95% CI 0.44-1.13), p=0.148; overall survival (OS) 21.0 vs 24.7 months (p=0.326); no grade 3-4 bleeding. " + s(34837744) + ".",
        "Gemcitabine vs docetaxel, each with a platinum, 120 patients (113 analysed): response 71.4% vs 52.6%, median PFS 9.7 vs 7.8 months, OS 20.6 vs 16.8 months (p less than 0.01). " + s(34084103) + ".",
        "Zorubicin alone vs zorubicin/cisplatin, 80 patients: response 20% vs 67.5% by intention to treat; complete response 4 vs 10 patients. " + s(9332680) + ".",
        "Cisplatin with nolatrexed vs 5-FU, 33 patients: no difference in response, time to progression or survival; less stomatitis with nolatrexed. " + s(25342504) + ".",
        "Cytokine-induced killer cells with gemcitabine/cisplatin vs gemcitabine/cisplatin, 60 patients: longer PFS (p=0.0234), OS not significantly different (p=0.1374). " + s(22306907) + ".",
        "Penpulimab/gemcitabine with cisplatin and/or anlotinib, phase II, 20 patients randomised in the lead-in: gemcitabine, penpulimab and anlotinib without cisplatin was taken forward, response 93.3% in the expansion cohort. " + s(42093316) + ".",
        "Zoledronic acid with cisplatin/5-FU vs cisplatin/5-FU, bone metastases, phase II, 60 patients: urinary NTX down by 85.9% vs 51.5% at 3 months; no clinical endpoint reported. " + s(21256000) + ".",
    ]),
], read=[pub(34837744, "Zhou"), ("PMC full text (Zhou)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8637468/"), pub(34084103, "Yang"), pub(9332680, "Jelic"), pub(25342504, "Zheng"), pub(22306907, "Li"), pub(42093316, "Huang"), pub(21256000, "Zhao")], tags=["Randomised, small"])

RMMETA = E("Meta-analyses of PD-1 or PD-L1 inhibitors in recurrent or metastatic disease", "aggregate data; no individual-patient-data meta-analysis found", [
    ("Yu 2025: 15 trials, 1928 patients. " + c(39602325), [
        "First line with chemotherapy (3 trials): progression-free survival (PFS) HR 0.52 (95% CI 0.43-0.63), whatever the PD-L1 expression; no increase in adverse events (RR 1.01, 0.99-1.03).",
        "Later line, inhibitor alone: response 24% (20-28), but shorter PFS than with chemotherapy, HR 1.31 (1.01-1.68).",
    ]),
    ("Other first-line meta-analyses, mostly of JUPITER-02, CAPTAIN-1st and RATIONALE-309 (815 patients):", [
        s(38914820) + ": 3 trials; PFS HR 0.53 (95% CI 0.44-0.64), overall survival (OS) HR 0.63 (0.49-0.81).",
        s(37227161) + ": 3 trials; PFS HR 0.52 (0.43-0.63), OS HR 0.63 (0.47-0.84).",
        s(39797440) + ": 7 studies, 1204 patients; PFS HR 0.51 (0.42-0.61), OS HR 0.60 (0.45-0.80).",
        s(36407786) + ": 4 trials; OS HR 0.64 (0.45-0.90) with chemotherapy, 0.87 (0.67-1.13) for the inhibitor alone.",
        s(37488978) + ": network, 3 trials; toripalimab OS HR 0.59 (0.37-0.95), tislelizumab PFS HR 0.50 (0.37-0.67), each vs chemotherapy.",
        s(40552283) + ": network, 7 trials, 1495 patients, 8 regimens; tislelizumab ranked first (SUCRA 83.16% for PFS); adding RT to chemotherapy tended to improve PFS and OS.",
        s(37435624) + "; " + s(35668931) + "; " + s(41234878) + ": network and cost-effectiveness analyses of the same trials; toripalimab the most cost-effective in China in all three.",
        s(42376655) + ": 19 studies, 1459 patients, single-arm pooling; response 64%.",
    ]),
    ("Later-line or mixed, inhibitor alone:", [
        s(38037076) + ": 9 studies, 842 patients; response 24% (95% CI 21-26), 1-year PFS 25%.",
        s(36413976) + ": 18 studies, 1887 patients; second-line response 23% (19-28).",
        s(41861185) + ": 9 studies, 883 patients; median PFS 4.21 months, OS 16.27 months.",
        s(36699086) + ": 10 studies; response not different from chemotherapy, OR 1.11 (0.49-2.52).",
        s(32182550) + ": 3 studies pooled; response 27% (19-36). " + s(34045134) + ": 7 studies; response higher with chemotherapy, RR 2.90 (2.07-4.08). " + s(31238988) + ": phase I-II trials; response with camrelizumab plus chemotherapy 90.9% vs 64.1% with chemotherapy.",
    ]),
    ("Predictive markers:", [
        "PD-L1: first-line PFS benefit with expression of 1% or more (RR 0.76, 95% CI 0.62-0.92) and below 1% (RR 0.68, 0.35-1.32) alike; later-line response 37% vs 22%. 14 trials, 1312 patients. " + s(38887234) + ".",
        "EBV DNA: lower baseline level, PFS HR 0.52 (0.42-0.63). 15 studies, 1407 patients. " + s(37063822) + ".",
    ]),
], read=[pub(39602325, "Yu"), pub(38914820, "Wang"), pub(37227161, "Guven"), pub(39797440, "Yan 2025"), pub(36407786, "Polintan"), pub(37488978, "Sun H"), pub(40552283, "Cai"), pub(37435624, "Han"), pub(35668931, "Zhu"), pub(41234878, "Qiu"), pub(42376655, "Sun W"), pub(38037076, "Luo"), pub(36413976, "Yeo"), pub(41861185, "Bai"), pub(36699086, "Yan 2022"), pub(32182550, "Wang BC"), pub(34045134, "Xiao"), pub(31238988, "Lv"), pub(38887234, "Xu"), pub(37063822, "Qian")], tags=[META, ABS])

CTMETA = E("Meta-analyses of chemotherapy and targeted drugs in recurrent or metastatic disease", "aggregate data, mostly single-arm trials", [
    ("One line each:", [
        s(30023364) + ": first-line chemotherapy, 16 trials, 973 patients; 1-year overall survival (OS) 63% with 5-FU/platinum, 71% with gemcitabine/platinum, 79% with taxane/platinum, 74% with triplets.",
        s(36327674) + ": VEGF or VEGFR inhibitors, 10 studies, 357 patients; response 37% (95% CI 17-60), median OS 12.61 months.",
        s(35836539) + ": apatinib, 12 studies, 408 patients; response 41.5%, median OS 14.8 months.",
        s(38803463) + ": tyrosine kinase inhibitors, 9 papers; response 38%, grade 3-4 events 49%, among them nasopharyngeal necrosis.",
        s(42811914) + ": PD-1/PD-L1 inhibitor plus antiangiogenic tyrosine kinase inhibitor, 9 studies, 357 patients; response 48% (39-57), serious nasopharyngeal necrosis 14%.",
        s(41258596) + ": PD-1 inhibitor plus antiangiogenic drug, 8 trials, 271 patients; response 49% (39-59).",
        s(40450144) + ": camrelizumab plus apatinib, 4 trials, 205 patients; response 60%.",
        s(38615584) + ": cell-based immunotherapy, 13 studies, 403 patients; response of monotherapy 10% (3-29).",
        s(39838362) + ": targeted drugs in all stages, 10 studies, 940 patients; low to very low certainty.",
    ]),
], read=[pub(30023364, "Ma"), pub(36327674, "Xue"), pub(35836539, "Lin"), pub(38803463, "An"), pub(42811914, "Hu"), pub(41258596, "Gao"), pub(40450144, "Li"), pub(38615584, "Yeo"), pub(39838362, "Htet")], tags=[META, ABS])

# ================================================================== metastatic: later lines

KN122 = E("KEYNOTE-122 (29 sites worldwide; NCT02611960)", "pembrolizumab vs capecitabine, gemcitabine or docetaxel after platinum", [
    "Randomised phase III, open label; 233 patients, May 2016 - May 2018 (117 vs 116). Primary endpoint: overall survival.",
    c(36535566) + " EBV DNA analysis: " + s(41631899) + ".",
    "Outcomes (pembrolizumab vs chemotherapy), median time to data cut-off 45.1 months: median overall survival 17.2 (95% CI 11.7-22.9) vs 15.3 (10.9-18.1) months, HR 0.90 (0.67-1.19), p=0.2262. Higher baseline EBV DNA went with worse survival, and a larger fall by cycle 2 with better survival, in both arms.",
    "Toxicity: grade 3-5 treatment-related events 10.3% vs 43.8%; treatment-related deaths 1 vs 2.",
    "Conclusion: no survival gain over chemotherapy, but much less toxicity.",
], read=[pub(36535566), pub(41631899, "PubMed abstract (EBV DNA)")], tags=[ABS])

SPARTA = E("Spartalizumab (NCT02605967)", "spartalizumab vs investigator's choice of chemotherapy after platinum", [
    "Randomised (2:1) phase II; 122 patients (82 vs 40). Primary endpoint: progression-free survival (PFS).",
    c(34433653),
    "Outcomes: median PFS 1.9 vs 6.6 months (p=0.915); response 17.1% vs 35.0%; median duration of response 10.2 vs 5.7 months; median overall survival 25.2 vs 15.5 months.",
    "Conclusion: primary endpoint not met.",
], read=[pub(34433653)], tags=[RP2, ABS])

PEMBEV = E("Pembrolizumab with or without bevacizumab (Singapore; NCT03813394)", "platinum-resistant recurrent or metastatic disease", [
    "Randomised phase II; 48 patients, May 2019 - December 2023 (24 per arm). Pembrolizumab 200 mg every 3 weeks with or without bevacizumab 7.5 mg/kg one week before each dose. Primary endpoint: response.",
    c(39826567),
    "Outcomes (with vs without bevacizumab), median follow-up 28.3 months: response 58.3% (95% CI 36.6-77.9) vs 12.5% (2.7-32.4), p=0.0010.",
    "Toxicity: grade 3 treatment-related events 29% vs 8%; thrombosis or bleeding of grade 3 17% vs 0. No treatment-related deaths.",
    "Conclusion: more active than pembrolizumab alone; needs a phase III trial.",
], read=[pub(39826567)], tags=[RP2, ABS])

IZA = E("Izalontamab brengitecan (iza-bren), phase III (China, 55 hospitals; NCT06118333)", "EGFR/HER3 bispecific antibody-drug conjugate vs chemotherapy, after at least 2 lines including platinum and a PD-1/PD-L1 inhibitor", [
    "Randomised phase III, open label; 386 patients, December 2023 - February 2025 (191 vs 195). Iza-bren 2.5 mg/kg on days 1 and 8 every 3 weeks. Dual primary endpoints: response and overall survival; first interim analysis.",
    c(41125110),
    ("Outcomes (iza-bren vs chemotherapy), median follow-up 7.66 vs 7.10 months:", [
        "Response 54.6% (95% CI 45.2-63.8) vs 27.0% (19.1-36.0), p less than 0.0001.",
        "Median progression-free survival 8.38 vs 4.34 months, HR 0.44 (0.32-0.62).",
        "Overall survival immature.",
    ]),
    "Toxicity: grade 3 or higher treatment-related events 80% vs 62% (anaemia 50% vs 10%, thrombocytopenia 43% vs 7%); 4 treatment-related deaths (2%) with iza-bren.",
    "Conclusion: twice the response rate of chemotherapy in heavily pretreated patients, at the cost of marrow toxicity.",
], read=[pub(41125110), ("OncLive (progression-free survival)", "https://www.onclive.com/view/adc-iza-bren-generates-responses-and-improves-pfs-vs-chemo-in-metastatic-npc")])

MAGIC = E("Magic-M001 (China)", "becotatug vedotin (MRG003, EGFR antibody-drug conjugate) vs capecitabine or docetaxel, after chemotherapy and a PD-1/PD-L1 inhibitor", [
    "Randomised, open label, multicentre; 173 patients, April - December 2023 (86 vs 87), at least 2 earlier lines. Becotatug vedotin 2.3 mg/kg every 3 weeks. Co-primary endpoints: response, progression-free survival (PFS) and overall survival.",
    c(42309209),
    ("Outcomes (becotatug vedotin vs chemotherapy):", [
        "Response 30.2% vs 11.5% (p=0.003); median PFS 5.82 vs 2.83 months, HR 0.63 (95% CI 0.43-0.91), p=0.01.",
        "Interim overall survival, median follow-up 13.47 months: 17.08 vs 11.99 months, HR 0.73 (0.48-1.12), p=0.15.",
    ]),
    "Toxicity: comparable between arms.",
    "Earlier single-arm phase IIa, 61 patients: response 42%, median PFS 5.8 months. " + s(41720100) + ". With the PD-1 inhibitor pucotenlimab, 31 patients resistant to platinum and PD-1 blockade: response 71.0% (52.0-85.8), median PFS 12.0 months; a phase III trial is running. " + s(42641116) + ".",
], read=[pub(42309209), pub(41720100, "PubMed abstract (phase IIa)"), pub(42641116, "PubMed abstract (with pucotenlimab)")], tags=[ABS])

LATEPH2 = E("Later-line single-arm phase II trials", "PD-1-based and other combinations", [
    ("Of note for radiation oncologists - necrosis and bleeding after earlier RT:", [
        "Camrelizumab plus apatinib, 58 patients: response 65.5% (95% CI 51.9-77.5), median progression-free survival (PFS) 10.4 months, but nasopharyngeal necrosis of grade 3 or higher in 15.5%; the risk was higher with recurrence in the nasopharynx (OR 5.94, 1.45-24.24) and after re-irradiation (OR 5.33, 1.15-24.79). " + c(36735896),
        "Camrelizumab plus apatinib: response 65% in 40 platinum-resistant patients, 34.3% in 32 patients resistant to a PD-1 inhibitor. " + s(37580352) + ".",
        "Camrelizumab plus famitinib after a PD-1 inhibitor, 18 patients: response 33.3%; grade 3 or higher nasopharyngeal necrosis in 4. " + s(37415845) + ".",
        "Sintilimab plus bevacizumab, 33 patients: response 54.5%, median PFS 6.8 months, nasal necrosis in 3. " + s(37593221) + ".",
    ]),
    ("Other:", [
        "Toripalimab alone (POLARIS-02), 190 patients: response 20.5%, median overall survival 17.4 months. " + s(33492986) + ". Nivolumab, 44 patients: response 20.5%. " + s(29584545) + ". Pembrolizumab (KEYNOTE-028), 27 patients: response 25.9%. " + s(28837405) + ".",
        "Nivolumab plus ipilimumab, 40 patients: response 38%, median overall survival 19.5 months. " + s(37188668) + ".",
        "Cadonilimab (PD-1/CTLA-4) alone, 23 patients: response 26.1% " + s(38387261) + "; with nab-paclitaxel- or paclitaxel-based triplet chemotherapy after a PD-1 inhibitor, 25 patients: response 68%, median PFS 10.6 months " + s(40069710) + ".",
        "Trifluridine/tipiracil, 35 patients: response 22.9%, median PFS 6.5 months. " + s(42307653) + ". Liposomal irinotecan plus nimotuzumab, 36 patients: response 36.1%, median PFS 3.0 months. " + s(42729623) + ".",
    ]),
], read=[pub(36735896, "Ding 2023 (JCO)"), pub(37580352, "Yuan"), pub(37415845, "Ding 2023 (EClinicalMedicine)"), pub(37593221, "Lu"), pub(33492986, "Wang"), pub(29584545, "Ma"), pub(28837405, "Hsu"), pub(37188668, "Lim"), pub(38387261, "Chen"), pub(40069710, "Jiang"), pub(42307653, "Low"), pub(42729623, "He")], tags=[SA2, ABS])

# ================================================================== guidelines

GL_ICO = G("after:Local_Radiation_in_the_setting_of_Metastatic_Disease", "Guideline: International Collaborating Oncology Organisations 2026, de novo metastatic", [
    ("Curative intent:", "Offer curative-intent treatment to medically fit patients with no more than three metastatic lesions in no more than two organs, either at diagnosis or after response to systemic therapy." + refs(gr(32701129, "You 2020"), gr(42366617, "Ma 2026")), "grade not shown in the abstract"),
    ("Components:", "Combine immunochemotherapy, locoregional radiotherapy, metastasis-directed therapy and maintenance therapy." + refs(gr(38015220, "JUPITER-02"), gr(39709030, "He 2025"), gr(41747458, "Zhao 2026")), "grade not shown in the abstract"),
    ("Scope:", "32 recommendations in seven domains: 29 strong (at least 80% agreement or high-quality evidence) and 3 conditional (67-79% agreement), by 54 experts from 46 centres in 18 countries or regions, endorsed by 17 organisations. The individual recommendations, including those on radiotherapy, are in the paywalled full text and could not be read.", ""),
], "Source: " + c(42933448) + " Summarised from the abstract, in our own words; the supporting papers are added by NeoRO, not taken from the guideline.")

GL_ASCO = G("after:Local_Radiation_in_the_setting_of_Metastatic_Disease", "Guideline: CSCO-ASCO 2026, recurrent or metastatic", [
    ("Locoregional RT:", "Selected patients who respond to first-line chemotherapy may have consolidation with locoregional IMRT." + refs(gr(32701129, "You 2020")), "may"),
    ("Isolated locoregional recurrence:", "Salvage surgery or re-irradiation for suitably selected patients. See " + '<a href="#Reirradiation">Reirradiation</a>.', "recommended"),
    ("First line:", "Chemotherapy plus a PD-1 inhibitor, then the PD-1 inhibitor as maintenance for up to 2 years. Chemotherapy alone where immunotherapy is unsuitable or declined." + refs(gr(38015220, "JUPITER-02"), gr(41609753, "CAPTAIN-1st"), gr(41746630, "RATIONALE-309"), gr(27567279, "GEM20110714")), "should; may"),
    ("Oral maintenance:", "Selected patients who respond to first-line chemotherapy may have oral maintenance chemotherapy." + refs(gr(35175316, "capecitabine"), gr(36075994, "S-1")), "may"),
    ("Later lines:", "Chemotherapy, PD-1 inhibitors and antibody-drug conjugates are options, according to earlier treatment and local approval." + refs(gr(36535566, "KEYNOTE-122"), gr(41125110, "iza-bren"), gr(42309209, "Magic-M001")), "options"),
    ("Supportive care:", "Early supportive and specialist palliative care alongside active treatment of incurable disease.", ""),
], "Source: " + c(43008245) + " Summarised from the abstract, in our own words; the evidence quality and strength ratings are in the full text, which could not be read. Supporting papers are added by NeoRO, not taken from the guideline.")

# ================================================================== boxes

M1 = "after:Local_Radiation_in_the_setting_of_Metastatic_Disease"
BOXES = [
    (ADV, S("after:Concurrent_RT_with_biologics", "PD-1 inhibitors with curative radiotherapy",
            [CAMRE, CONTINUUM, DIPPER, DIAMOND, TORI2, SINTICAP, CONPELAN, IOMETA, IOPH2, IOTOX],
            intro="Three phase III trials show better event- or progression-free survival when a PD-1 inhibitor is added to induction chemotherapy and chemoradiotherapy in high-risk disease; none has shown an overall survival benefit yet. With toripalimab in every phase, concurrent cisplatin could be left out.")),
    (ADV, S(M1, "Radiotherapy in metastatic disease: new evidence",
            [YOU, SBRTRCT, HYPO, SHANG, LRRTIO, SALV, SEQ, CHEN, LRRTMETA, MDT, SBRT, LRRTCT, SYNCREC],
            intro="The survival benefit of locoregional RT rests on one randomised trial from before the PD-1 era. With chemo-immunotherapy, cohorts suggest that patients with few metastases, a response and cleared EBV DNA gain most; randomised results are awaited.")),
    (ADV, GL_ICO),
    (ADV, GL_ASCO),
    (ADV, S(M1, "First-line systemic therapy of recurrent or metastatic disease",
            [JUP, CAP, RAT, PEN, TAG, GEM, NAB, VANCE, MAINT, SMALL, RMMETA, CTMETA],
            intro="Gemcitabine/cisplatin plus a PD-1 or PD-L1 inhibitor improved progression-free survival in all five placebo-controlled phase III trials; significant overall survival benefit has been reported for toripalimab and camrelizumab.")),
    (ADV, S(M1, "Later-line systemic therapy",
            [IZA, MAGIC, KN122, SPARTA, PEMBEV, LATEPH2],
            intro="PD-1 inhibitors alone were not better than chemotherapy after platinum; two EGFR-directed antibody-drug conjugates gave higher response rates and longer progression-free survival.")),
]

NAMES = {ADV: ["CONTINUUM", "DIPPER", "DIAMOND", "concurrent-adjuvant camrelizumab (BMJ 2026)", "neoadjuvant-adjuvant toripalimab", "adjuvant sintilimab-capecitabine", "CONPELAN",
               "camrelizumab with or without SBRT", "locoregional RT with chemo-immunotherapy", "International consensus on de novo metastatic disease 2026", "CSCO-ASCO 2026 recurrent/metastatic",
               "GEM20110714", "JUPITER-02 (6 years)", "CAPTAIN-1st (5 years)", "RATIONALE-309 (3 years)", "penpulimab", "tagitanlimab", "nab-TPC", "VANCE", "KEYNOTE-122", "izalontamab brengitecan", "Magic-M001"]}

UNREADABLE = [
    "CSCO-ASCO 2026 recurrent/metastatic guideline (JCO-26-02650): publisher page did not open (cookie wall); only the PubMed abstract read, so evidence quality and strength ratings are missing.",
    "International consensus on de novo metastatic disease (Lancet Oncol 2026;27:e557): publisher page refused and full text paywalled; only the abstract read. The individual radiotherapy recommendations are missing.",
    "ASCO 2026 abstract 6039 (Wu, meta-analysis of locoregional RT with immunochemotherapy): opened, but its pooled hazard ratios were not given to us; reported without figures.",
    "Tagitanlimab phase III: Cancer Therapy Advisor page refused; figures come from OncoDaily's report of the ASCO 2025 talk. No full paper in PubMed.",
    "ClinicalTrials.gov: a human-check page stopped us, so the status of running trials was read in the papers, not in the registry.",
    "DIAMOND: the JAMA correction (2025;334(18):1682) could not be read; the confidence intervals of its hazard ratios are printed asymmetrically (e.g. HR 0.92, 95% CI 0.66-1.79).",
    "Abstract only (no open full text): CONTINUUM, sintilimab-capecitabine, neoadjuvant-adjuvant toripalimab, KEYNOTE-122, iza-bren, Magic-M001, VANCE, SBRT and hypofractionation trials.",
]

NO_RESULTS = [
    "NCT05211232 (BEACON): tislelizumab with induction and as adjuvant, phase III; no results found (Cancer Biol Med 2026 perspective).",
    "NCT05587374 (GEMSTONE): cadonilimab with induction and as adjuvant, phase III; no results found (same source).",
    "NCT05342792: tislelizumab plus metronomic capecitabine after chemoradiotherapy, phase III; no results found (same source).",
    "NCT06900218: maintenance capecitabine plus sintilimab vs sintilimab after induction immunochemotherapy; no results found (same source).",
    "NCT07154069: risk-adapted immunotherapy-based treatment, omission of concurrent chemotherapy in low-risk patients; no results found (same source).",
    "NCT06239727: reduced-dose RT with chemo-immunotherapy vs conventional-dose RT, stage III, phase III non-inferiority; no results found (Cancer Innov 2026 review).",
    "NCT06455410: adebrelimab with gemcitabine/cisplatin induction, randomised phase II; no results found (Cancer Innov 2026 review).",
    "ChiCTR2200055494 (Tori-013): short-course toripalimab, randomised phase II; protocol only (Front Immunol 2025).",
    "NCT05128201 and NCT04421469: RT to all metastatic lesions, phase III; no results found (ESMO Open 2023;8:101629).",
    "NCT05385926, NCT05431764, NCT05290194, NCT04944914: RT or SBRT with a PD-1 inhibitor in (oligo)metastatic disease; no results found (Curr Treat Options Oncol 2023 review).",
]

ERRORS = [
    (ADV, "You 2020 entry says 'IMRT 70 Gy in 25 fractions'; the paper gave 70 Gy (primary tumour) in 33 fractions, 5 times per week.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7378870/"),
]

EXCLUDED = {
    "35880116": "retracted meta-analysis (GP vs FP, J Oncol 2022; retraction notice PMID 42569211)",
    "42569211": "retraction notice of 35880116",
    "42465577": "network meta-analysis with implausible and wrongly expressed estimates (negative hazard ratios); not PD-1 or metastatic specific",
    "40578185": "network meta-analysis of all timings and anti-EGFR drugs; belongs to the concurrent/sequence topics",
    "42591691": "letter on Stawarz 2026",
    "40952475": "systematic review of the phase III trials without pooling",
    "40749515": "toripalimab, single-arm pooling of response only; covered by JUPITER-02 and the other meta-analyses",
    "40855414": "toripalimab, single-arm trials only",
    "41339904": "EBV DNA and survival on PD-1 inhibitors; same question as 37063822",
    "40901464": "protocol (Tori-013), listed under NO_RESULTS",
    "32816944": "sunitinib or bevacizumab with induction, mainly locally advanced; belongs to npc_a/npc_b",
    "40413023": "adjuvant tislelizumab after surgery for resectable recurrence; belongs to npc_e",
    "41548086": "toripalimab with re-irradiation (22.5% fatal epistaxis); belongs to npc_e",
    "38906541": "correction notice of nab-TPC (cited in the entry)",
    "31720816": "cost-effectiveness only", "31178217": "cost-effectiveness only", "35428025": "cost-effectiveness only", "43032392": "cost-effectiveness only", "42130296": "cost-effectiveness only", "40703356": "cost-effectiveness only", "39246032": "cost-effectiveness only",
    "40912043": "Chinese consensus on PD-1 inhibitors based on the CSCO 2024 guideline; superseded by CSCO-ASCO 2026",
    "42089269": "Gulf region position paper on toripalimab; no graded recommendations",
    "22684794": "retrospective comparison of five cisplatin regimens; superseded by randomised trials",
}
