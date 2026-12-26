"""Nasopharynx update (26 December 2026), part E: early disease (stage I-II and low-risk T3N0: RT alone vs
chemoradiotherapy, primary endoscopic surgery) and residual or recurrent disease (salvage surgery, re-irradiation
schedules, stereotactic RT, brachytherapy, particles, systemic therapy with re-irradiation, regional recurrence,
late toxicity, guidelines).

Every number was read on 26 December 2026 at the sources in each entry's "Read at" line: PubMed records, PMC full
texts, The ASCO Post and the accepted manuscript of the 2021 re-irradiation recommendations. Merged by gen_hn_npc.py.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from npc_common import PL, GR, refs, sp, META, ABS, RP2, RP3, SA2, RETRO, REG, REV, EARLY, ADV

# PMID: (authors, title, "journal year;volume(issue):pages", year, doi), from the PubMed records
CIT = {
    "42726913": ('Liu Q, Handoko, Li JS, et al', 'A systematic review of international/national guidelines for the management of nasopharyngeal carcinoma: Convergence and divergence of recommendations', 'Cancer 2026;132(18):e70604', 2026, '10.1002/cncr.70604'),
    "30739837": ('Li XY, Chen QY, Sun XS, et al', 'Ten-year outcomes of survival and toxicity for a phase III randomised trial of concurrent chemoradiotherapy versus radiotherapy alone in stage II nasopharyngeal carcinoma', 'Eur J Cancer 2019;110:24-31', 2019, '10.1016/j.ejca.2018.10.020'),
    "22056739": ('Chen QY, Wen YF, Guo L, et al', 'Concurrent chemoradiotherapy vs radiotherapy alone in stage II nasopharyngeal carcinoma: phase III randomized trial', 'J Natl Cancer Inst 2011;103(23):1761-70', 2011, '10.1093/jnci/djr432'),
    "35997729": ('Tang LL, Guo R, Zhang N, et al', 'Effect of Radiotherapy Alone vs Radiotherapy With Concurrent Chemoradiotherapy on Survival Without Disease Relapse in Patients With Low-risk Nasopharyngeal Carcinoma: A Randomized Clinical Trial', 'JAMA 2022;328(8):728-736', 2022, '10.1001/jama.2022.13997'),
    "32850414": ('Huang X, Chen X, Zhao C, et al', 'Adding Concurrent Chemotherapy to Intensity-Modulated Radiotherapy Does Not Improve Treatment Outcomes for Stage II Nasopharyngeal Carcinoma: A Phase 2 Multicenter Clinical Trial', 'Front Oncol 2020;10:1314', 2020, '10.3389/fonc.2020.01314'),
    "38324078": ('Liao S, Zhang B, Su Y, et al', 'Intensity-modulated radiotherapy alone compared with intensity-modulated radiotherapy plus concurrent chemotherapy in intermediate-risk nasopharyngeal carcinoma : A prospective multicenter phase II trial', 'Strahlenther Onkol 2024;200(10):867-875', 2024, '10.1007/s00066-024-02201-1'),
    "39455344": ('Zeng H, Wang H, Liu S, et al', 'Concurrent Chemoradiotherapy versus Radiotherapy Alone in the Treatment of Stage II and T3N0M0 Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis', 'Clin Oncol (R Coll Radiol) 2025;38:103652', 2025, '10.1016/j.clon.2024.10.004'),
    "35903695": ('Xu YC, Chen KH, Liang ZG, et al', 'A Systematic Review and Meta-Analysis of Studies Comparing Concurrent Chemoradiotherapy With Radiotherapy Alone in the Treatment of Stage II Nasopharyngeal Carcinoma', 'Front Oncol 2022;12:843675', 2022, '10.3389/fonc.2022.843675'),
    "29566078": ('Liu F, Jin T, Liu L, et al', 'The role of concurrent chemotherapy for stage II nasopharyngeal carcinoma in the intensity-modulated radiotherapy era: A systematic review and meta-analysis', 'PLoS One 2018;13(3):e0194733', 2018, '10.1371/journal.pone.0194733'),
    "28243333": ('Xu C, Zhang LH, Chen YP, et al', 'Chemoradiotherapy Versus Radiotherapy Alone in Stage II Nasopharyngeal Carcinoma: A Systemic Review and Meta-analysis of 2138 Patients', 'J Cancer 2017;8(2):287-297', 2017, '10.7150/jca.17317'),
    "31859464": ('Liu DH, Zhou XY, Pan YG, et al', 'Survival of stage II nasopharyngeal carcinoma patients with or without concurrent chemotherapy: A propensity score matching study', 'Cancer Med 2020;9(4):1287-1297', 2020, '10.1002/cam4.2785'),
    "38432309": ('Zhang WW, Lin JY, Wang GY, et al', 'Radiotherapy alone versus concurrent chemoradiotherapy in patients with stage II and T3N0 nasopharyngeal carcinoma with adverse features: A propensity score-matched cohort study', 'Radiother Oncol 2024;194:110189', 2024, '10.1016/j.radonc.2024.110189'),
    "42401810": ('Liao ZW, Xu Q, Sun XS, et al', 'Intensity-modulated radiotherapy alone versus concurrent chemoradiotherapy ± induction chemotherapy in older patients with low-risk stage II or T3N0M0 nasopharyngeal carcinoma', 'BMC Cancer 2026;26(1)', 2026, '10.1186/s12885-026-16457-6'),
    "38185256": ('Wang F, Zhou L, Zhang LJ, et al', 'Concurrent chemoradiotherapy versus radiotherapy alone in older patients with stage II nasopharyngeal carcinoma after intensity-modulated radiotherapy: A propensity score-matched cohort study', 'Radiother Oncol 2024;191:110081', 2024, '10.1016/j.radonc.2024.110081'),
    "30790468": ('Ahmed Z, Kujtan L, Kennedy K, et al', 'The role of chemotherapy in the treatment of stage II nasopharyngeal carcinoma: Retrospective analysis of the national cancer database', 'Cancer Med 2019;8(4):1500-1507', 2019, '10.1002/cam4.2033'),
    "36114787": ('Lai Y, Wang C, Yang X, et al', 'The impairment of induction chemotherapy for stage II nasopharyngeal carcinoma treated with intensity-modulated radiotherapy with or without concurrent chemotherapy: A propensity score-matched analysis', 'Cancer Med 2023;12(3):2970-2978', 2023, '10.1002/cam4.5199'),
    "29675112": ('Tang LQ, Lu TY, Li Y, et al', 'Patterns of Failure and Survival Trends Of 720 Patients with Stage I Nasopharyngeal Carcinoma Diagnosed from 1990-2012: A Large-scale Retrospective Cohort Study', 'J Cancer 2018;9(7):1308-1317', 2018, '10.7150/jca.21009'),
    "30913870": ('Sun XS, Liu DH, Liu SL, et al', 'Patterns of Failure and Survival Trends in 3,808 Patients with Stage II Nasopharyngeal Carcinoma Diagnosed from 1990 to 2012: A Large-Scale Retrospective Cohort Study', 'Cancer Res Treat 2019;51(4):1449-1463', 2019, '10.4143/crt.2018.688'),
    "28723264": ('Verma V, Ryckman JM, Simone CB, et al', 'Patterns of care and outcomes with the addition of chemotherapy to radiation therapy for stage I nasopharyngeal cancer', 'Acta Oncol 2018;57(2):257-261', 2018, '10.1080/0284186X.2017.1351039'),
    "32272183": ('Miao J, Di M, Chen B, et al', 'A Prospective 10-Year Observational Study of Reduction of Radiation Therapy Clinical Target Volume and Dose in Early-Stage Nasopharyngeal Carcinoma', 'Int J Radiat Oncol Biol Phys 2020;107(4):672-682', 2020, '10.1016/j.ijrobp.2020.03.029'),
    "21035959": ('Su SF, Han F, Zhao C, et al', 'Long-term outcomes of early-stage nasopharyngeal carcinoma patients treated with intensity-modulated radiotherapy alone', 'Int J Radiat Oncol Biol Phys 2012;82(1):327-33', 2012, '10.1016/j.ijrobp.2010.09.011'),
    "34098625": ('Wang L, Miao J, Huang H, et al', 'Long-term Survivals, Toxicities and the Role of Chemotherapy in Early-Stage Nasopharyngeal Carcinoma Patients Treated with Intensity-Modulated Radiation Therapy: A Retrospective Study with 15-Year Follow-up', 'Cancer Res Treat 2022;54(1):118-129', 2022, '10.4143/crt.2021.101'),
    "42434449": ('Ding S, Li L, Lee J, et al', 'Primary endoscopic nasopharyngectomy for nasopharyngeal carcinoma: systematic review &amp; meta-analysis', 'Front Surg 2026;13:1779795', 2026, '10.3389/fsurg.2026.1779795'),
    "31730020": ('Liu YP, Lv X, Zou X, et al', 'Minimally invasive surgery alone compared with intensity-modulated radiotherapy for primary stage I nasopharyngeal carcinoma', 'Cancer Commun (Lond) 2019;39(1):75', 2019, '10.1186/s40880-019-0415-3'),
    "32922081": ('Weng JJ, Wei JZ, Li M, et al', 'Effects of Surgery Combined with Chemoradiotherapy on Short- and Long-Term Outcomes of Early-Stage Nasopharyngeal Carcinoma', 'Cancer Manag Res 2020;12:7813-7826', 2020, '10.2147/CMAR.S262567'),
    "38858110": ('Weng J, Gao J, Li M, et al', 'Effect of endoscopic surgery combined with chemotherapy and radiotherapy on prognosis of early nasopharyngeal carcinoma patients in high incidence area', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2024;38(6):472-476;484', 2024, '10.13201/j.issn.2096-7993.2024.06.004'),
    "28743209": ('Huang Y, Qiu QH', 'Endoscopic surgery for early-stage nasopharyngeal carcinoma: a justified initial option', 'Acta Otolaryngol 2017;137(11):1194-1198', 2017, '10.1080/00016489.2017.1351041'),
    "36842439": ('You R, Liu YP, Xie YL, et al', 'Hyperfractionation compared with standard fractionation in intensity-modulated radiotherapy for patients with locally advanced recurrent nasopharyngeal carcinoma: a multicentre, randomised, open-label, phase 3 trial', 'Lancet 2023;401(10380):917-927', 2023, '10.1016/S0140-6736(23)00269-6'),
    "25056602": ('Tian YM, Zhao C, Guo Y, et al', 'Effect of total dose and fraction size on survival of patients with locally recurrent nasopharyngeal carcinoma treated with intensity-modulated radiotherapy: a phase 2, single-center, randomized controlled trial', 'Cancer 2014;120(22):3502-9', 2014, '10.1002/cncr.28934'),
    "26879049": ('Guan Y, Liu S, Wang HY, et al', 'Long-term outcomes of a phase II randomized controlled trial comparing intensity-modulated radiotherapy with or without weekly cisplatin for the treatment of locally recurrent nasopharyngeal carcinoma', 'Chin J Cancer 2016;35:20', 2016, '10.1186/s40880-016-0081-7'),
    "40197313": ('Tan C, Li Y, Chen X, et al', 'Reirradiation based on diffusion-weighted magnetic resonance imaging-guided dose- painting for locally advanced recurrent nasopharyngeal carcinoma: a phase 2 randomized controlled trial', 'BMC Cancer 2025;25(1):622', 2025, '10.1186/s12885-025-13969-5'),
    "16703746": ('Li JC, Hu CS, Jiang GL, et al', 'Dose escalation of three-dimensional conformal radiotherapy for locally recurrent nasopharyngeal carcinoma: a prospective randomised study', 'Clin Oncol (R Coll Radiol) 2006;18(4):293-9', 2006, '10.1016/j.clon.2006.02.003'),
    "27775992": ('Ma WS, Ma JG, Xing LN', 'Efficacy and safety of recombinant human adenovirus p53 combined with chemoradiotherapy in the treatment of recurrent nasopharyngeal carcinoma', 'Anticancer Drugs 2017;28(2):230-236', 2017, '10.1097/CAD.0000000000000448'),
    "33600761": ('Liu YP, Wen YH, Tang J, et al', 'Endoscopic surgery compared with intensity-modulated radiotherapy in resectable locally recurrent nasopharyngeal carcinoma: a multicentre, open-label, randomised, controlled, phase 3 trial', 'Lancet Oncol 2021;22(3):381-390', 2021, '10.1016/S1470-2045(20)30673-2'),
    "40413023": ('Li W, Wang T, Xu H, et al', 'Tislelizumab as adjuvant therapy following endoscopic surgery for resectable recurrent nasopharyngeal carcinoma: a randomized clinical trial', 'J Immunother Cancer 2025;13(5)', 2025, '10.1136/jitc-2025-011998'),
    "37932841": ('Liu Y, Huang N, Gao J, et al', 'Endoscopic surgery versus intensity-modulated radiotherapy in locally advanced recurrent nasopharyngeal carcinoma: a multicenter, case-matched comparison', 'J Otolaryngol Head Neck Surg 2023;52(1):72', 2023, '10.1186/s40463-023-00656-3'),
    "35751380": ('Li W, Zhang Q, Chen F, et al', 'Endoscopic surgery is superior to intensity-modulated radiotherapy in the treatment of advanced recurrent nasopharyngeal carcinoma', 'Int Forum Allergy Rhinol 2023;13(2):140-150', 2023, '10.1002/alr.23051'),
    "25987536": ('You R, Zou X, Hua YJ, et al', 'Salvage endoscopic nasopharyngectomy is superior to intensity-modulated radiation therapy for local recurrence of selected T1-T3 nasopharyngeal carcinoma - A case-matched comparison', 'Radiother Oncol 2015;115(3):399-406', 2015, '10.1016/j.radonc.2015.04.024'),
    "31350940": ('Ng WT, Wong ECY, Cheung AKW, et al', 'Patterns of care and treatment outcomes for local recurrence of NPC after definite IMRT-A study by the HKNPCSG', 'Head Neck 2019;41(10):3661-3669', 2019, '10.1002/hed.25892'),
    "42718472": ('Cai T, Lai CCF, Yeung DCM, et al', 'Endoscopic nasopharyngectomy for recurrent or persistent nasopharyngeal carcinoma: a 10-year outcome from a tertiary centre in Hong Kong', 'Front Oncol 2026;16:1938802', 2026, '10.3389/fonc.2026.1938802'),
    "42873226": ('Xu H, Li W, Zhang H, et al', 'Prior internal carotid artery embolization to optimize oncological and surgical outcomes in salvage endoscopic nasopharyngectomy for recurrent nasopharyngeal carcinoma', 'Rhinology 2026', 2026, '10.4193/Rhin26.296'),
    "29130584": ('Leong YH, Soon YY, Lee KM, et al', 'Long-term outcomes after reirradiation in nasopharyngeal carcinoma with intensity-modulated radiotherapy: A meta-analysis', 'Head Neck 2018;40(3):622-631', 2018, '10.1002/hed.24993'),
    "36420965": ('Wang D, Liao M, Wu J, et al', 'Salvage treatments for locally recurrent nasopharyngeal cancer: Systematic review and meta-analysis', 'Head Neck 2023;45(2):503-520', 2023, '10.1002/hed.27253'),
    "34403174": ('Newton E, Valenzuela D, Foley J, et al', 'Outcomes for the treatment of locoregional recurrent nasopharyngeal cancer: Systematic review and pooled analysis', 'Head Neck 2021;43(12):3979-3995', 2021, '10.1002/hed.26836'),
    "32452124": ('Yang J, Song X, Sun X, et al', 'Outcomes of recurrent nasopharyngeal carcinoma patients treated with endoscopic nasopharyngectomy: a meta-analysis', 'Int Forum Allergy Rhinol 2020;10(8):1001-1011', 2020, '10.1002/alr.22552'),
    "34692495": ('Feng Y, Dai Z, Yan R, et al', 'Outcomes of Recurrent Nasopharyngeal Carcinoma Patients Treated With Salvage Surgery: A Meta-Analysis', 'Front Oncol 2021;11:720418', 2021, '10.3389/fonc.2021.720418'),
    "31550759": ('Wang JQ, Han R, Li XP, et al', 'The efficacy and safety of salvage surgery for local recurrent nasopharyngeal carcinoma: a systematic review and Meta-analysis', 'Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2019;54(9):676-684', 2019, '10.3760/cma.j.issn.1673-0860.2019.09.006'),
    "27865062": ('Vlantis AC, Lee DL, Wong EW, et al', 'Endoscopic nasopharyngectomy in recurrent nasopharyngeal carcinoma: a case series, literature review, and pooled analysis', 'Int Forum Allergy Rhinol 2017;7(4):425-432', 2017, '10.1002/alr.21881'),
    "40400377": ('Daloiso A, Gaudioso P, Vinciguerra A, et al', 'Margins in oncologic nasopharyngeal surgery: a systematic review with meta-analysis', 'Acta Otorhinolaryngol Ital 2025;45(Suppl. 1):S56-S70', 2025, '10.14639/0392-100X-suppl.1-45-2025-N1170'),
    "29884418": ('Yue Q, Zhang M, Chen Y, et al', 'Establishment of prognostic factors in recurrent nasopharyngeal carcinoma patients who received salvage intensity-modulated radiotherapy: A meta-analysis', 'Oral Oncol 2018;81:81-88', 2018, '10.1016/j.oraloncology.2018.04.017'),
    "39272869": ('Quartuccio N, Pulizzi S, Modica DM, et al', 'Head-to-Head Comparison of [18F]FDG PET Imaging and MRI for the Detection of Recurrence or Residual Tumor in Patients with Nasopharyngeal Carcinoma: A Meta-Analysis', 'Cancers (Basel) 2024;16(17)', 2024, '10.3390/cancers16173011'),
    "30578604": ('Li Z, Li Y, Li N, et al', 'Positron emission tomography/computed tomography outperforms MRI in the diagnosis of local recurrence and residue of nasopharyngeal carcinoma: An update evidence from 44 studies', 'Cancer Med 2019;8(1):67-79', 2019, '10.1002/cam4.1882'),
    "26547126": ('Wei J, Pei S, Zhu X', 'Comparison of 18F-FDG PET/CT, MRI and SPECT in the diagnosis of local residual/recurrent nasopharyngeal carcinoma: A meta-analysis', 'Oral Oncol 2016;52:11-7', 2016, '10.1016/j.oraloncology.2015.10.010'),
    "22209574": ('Han F, Zhao C, Huang SM, et al', 'Long-term outcomes and prognostic factors of re-irradiation for locally recurrent nasopharyngeal carcinoma using intensity-modulated radiotherapy', 'Clin Oncol (R Coll Radiol) 2012;24(8):569-76', 2012, '10.1016/j.clon.2011.11.010'),
    "22835782": ('Hua YJ, Han F, Lu LX, et al', 'Long-term treatment outcome of recurrent nasopharyngeal carcinoma treated with salvage intensity modulated radiotherapy', 'Eur J Cancer 2012;48(18):3422-8', 2012, '10.1016/j.ejca.2012.06.016'),
    "25244494": ('Tian YM, Guan Y, Xiao WW, et al', 'Long-term survival and late complications in intensity-modulated radiotherapy of locally recurrent T1 to T2 nasopharyngeal carcinoma', 'Head Neck 2016;38(2):225-31', 2016, '10.1002/hed.23880'),
    "28427216": ('Tian YM, Huang WZ, Yuan X, et al', 'The challenge in treating locally recurrent T3-4 nasopharyngeal carcinoma: the survival benefit and severe late toxicities of re-irradiation with intensity-modulated radiotherapy', 'Oncotarget 2017;8(26):43450-43457', 2017, '10.18632/oncotarget.15896'),
    "32514613": ('Boustani J, Ruffier A, Moya-Plana A, et al', 'Long-term outcomes and safety after reirradiation in locally recurrent nasopharyngeal carcinoma in a non-endemic area', 'Strahlenther Onkol 2021;197(3):188-197', 2021, '10.1007/s00066-020-01647-3'),
    "26451876": ('Karam I, Huang SH, McNiven A, et al', 'Outcomes after reirradiation for recurrent nasopharyngeal carcinoma: North American experience', 'Head Neck 2016;38 Suppl 1:E1102-9', 2016, '10.1002/hed.24166'),
    "33781049": ('Nam H, Ahn YC, Yang K, et al', 'Re-irradiation with Moderate Hypo-fractionation Using Intensity Modulated Photon or Proton Radiation Therapy in Locally Recurrent Squamous Cell Carcinoma of Nasopharynx', 'Cancer Res Treat 2022;54(1):96-108', 2022, '10.4143/crt.2020.1349'),
    "36788727": ('Huang R, Li Z, Yang F, et al', 'Efficacy and safety of PLDR-IMRT for the re-irradiation of recurrent NPC: A prospective, single-arm, multicenter trial', 'Cancer Sci 2023;114(6):2534-2543', 2023, '10.1111/cas.15759'),
    "31617636": ('Ng WT, Lee MC, Fung NT, et al', 'Dose volume effects of re-irradiation for locally recurrent nasopharyngeal carcinoma', 'Head Neck 2020;42(2):180-187', 2020, '10.1002/hed.25988'),
    "39095403": ('Lin C, Lu Q, Chen Y, et al', 'Failure patterns and individualized treatment plans of reirradiation for inoperable locally recurrent nasopharyngeal carcinoma', 'Sci Rep 2024;14(1):17887', 2024, '10.1038/s41598-024-68676-1'),
    "37678621": ('Yan W, Liu T, He M, et al', 'Induction chemotherapy plus re-irradiation versus re-irradiation alone in locally recurrent nasopharyngeal carcinoma: A model-based analysis', 'Radiother Oncol 2023;188:109903', 2023, '10.1016/j.radonc.2023.109903'),
    "35101468": ('Sun XS, Zhu MY, Wen DX, et al', 'Establishment and validation of a recursive partitioning analysis based prognostic model for guiding re-radiotherapy in locally recurrent nasopharyngeal carcinoma patients', 'Radiother Oncol 2022;168:61-68', 2022, '10.1016/j.radonc.2022.01.026'),
    "34998900": ('Liu T, Shen BW, Liu LT, et al', 'Impact of salvage radiotherapy on survival of patients with advanced locally recurrent nasopharyngeal carcinoma: Derivation and validation of a predictive model', 'Radiother Oncol 2022;167:252-260', 2022, '10.1016/j.radonc.2021.12.046'),
    "27717335": ('Liu LT, Chen QY, Tang LQ, et al', 'With or without reirradiation in advanced local recurrent nasopharyngeal carcinoma: a case-control study', 'BMC Cancer 2016;16(1):774', 2016, '10.1186/s12885-016-2803-2'),
    "41106122": ('Wang Q, Yang Q, Wang Z, et al', 'Efficacy of primary lesion re-irradiation in nasopharyngeal carcinoma with synchronous recurrence and distant metastasis', 'Oral Oncol 2025;170:107743', 2025, '10.1016/j.oraloncology.2025.107743'),
    "41548086": ('Xiao Z, Liang Z, Huang H, et al', 'Toripalimab plus concurrent chemoradiotherapy for recurrent nasopharyngeal carcinoma: A single-arm, phase 2 clinical trial', 'Cancer 2026;132(2):e70257', 2026, '10.1002/cncr.70257'),
    "41067232": ('Xia TL, Huang W, Liu YP, et al', 'TQB2450 plus intensity-modulated radiotherapy in recurrent nasopharyngeal carcinoma: An open-label, single-arm, phase II trial', 'Med 2025;6(11):100846', 2025, '10.1016/j.medj.2025.100846'),
    "39308690": ('Liu TX, Sun QQ, Hua YH, et al', 'PD-1 Inhibitors Combined with Chemotherapy versus Re-irradiation/chemoradiotherapy for Unresectable Locally Recurrent T3-4 Nasopharyngeal Carcinoma: A Retrospective Study', 'J Cancer 2024;15(17):5506-5514', 2024, '10.7150/jca.98775'),
    "34823489": ('Zong JF, Liang QD, Lu QJ, et al', 'Comparison of radiotherapy combined with nimotuzumab vs. chemoradiotherapy for locally recurrent nasopharyngeal carcinoma', 'BMC Cancer 2021;21(1):1274', 2021, '10.1186/s12885-021-08995-y'),
    "38129782": ('Xu H, Li W, Zhang H, et al', 'Preliminary evidence for endoscopic surgery combined with postoperative anti-PD-1 immunotherapy in advanced recurrent nasopharyngeal carcinoma', 'BMC Cancer 2023;23(1):1259', 2023, '10.1186/s12885-023-11760-y'),
    "32931035": ('Hu J, Huang Q, Gao J, et al', 'Clinical outcomes of carbon-ion radiotherapy for patients with locoregionally recurrent nasopharyngeal carcinoma', 'Cancer 2020;126(23):5173-5183', 2020, '10.1002/cncr.33197'),
    "43110140": ('Guan X, Xing X, Sun Y, et al', 'Carbon-ion re-irradiation via pencil-beam scanning for recurrent nasopharyngeal carcinoma: survival, prognostic factors, and competing-risk predictors of fatal hemorrhage', 'Radiother Oncol 2026;227:111877', 2026, '10.1016/j.radonc.2026.111877'),
    "38387259": ('Hu J, Huang Q, Hu W, et al', 'Tumor volume instead of recurrent T category predicts clinical outcome of patients with locally recurrent nasopharyngeal carcinoma salvaged by carbon ion radiation therapy', 'Oral Oncol 2024;151:106683', 2024, '10.1016/j.oraloncology.2024.106683'),
    "42610991": ('Du J, Huang Q, Wang W, et al', 'Association Between Linear Energy Transfer Distribution and Local Recurrence in Recurrent Nasopharyngeal Carcinoma Reirradiated With Intensity-Modulated Carbon Ion Therapy', 'Int J Radiat Oncol Biol Phys 2026;126(4):1115-1125', 2026, '10.1016/j.ijrobp.2026.07.033'),
    "31155998": ('Dionisi F, Croci S, Giacomelli I, et al', 'Clinical results of proton therapy reirradiation for recurrent nasopharyngeal carcinoma', 'Acta Oncol 2019;58(9):1238-1245', 2019, '10.1080/0284186X.2019.1622772'),
    "36065359": ('Ng WT, But B, Wong CHL, et al', 'Particle beam therapy for nasopharyngeal cancer: A systematic review and meta-analysis', 'Clin Transl Radiat Oncol 2022;37:41-56', 2022, '10.1016/j.ctro.2022.08.011'),
    "34470708": ('Hung HM, Chan OCM, Mak CH, et al', 'Dosimetric comparison of intensity modulated radiotherapy and intensity modulated proton therapy in the treatment of recurrent nasopharyngeal carcinoma', 'Med Dosim 2022;47(1):14-19', 2022, '10.1016/j.meddos.2021.07.002'),
    "41501971": ('Wang LW, Hsueh Liu YW, Peir JJ, et al', 'Compassionate boron neutron capture therapy for locally recurrent nasopharyngeal cancer: A retrospective study', 'J Chin Med Assoc 2026;89(2):109-115', 2026, '10.1097/JCMA.0000000000001339'),
    "21514737": ('Ozyigit G, Cengiz M, Yazici G, et al', 'A retrospective comparison of robotic stereotactic body radiotherapy and three-dimensional conformal radiotherapy for the reirradiation of locally recurrent nasopharyngeal carcinoma', 'Int J Radiat Oncol Biol Phys 2011;81(4):e263-8', 2011, '10.1016/j.ijrobp.2011.02.054'),
    "24870757": ('Dizman A, Coskun-Breuneval M, Altinisik-Inan G, et al', 'Reirradiation with robotic stereotactic body radiotherapy for recurrent nasopharyngeal carcinoma', 'Asian Pac J Cancer Prev 2014;15(8):3561-6', 2014, '10.7314/apjcp.2014.15.8.3561'),
    "36861705": ('Uysal E, Aksaray F, Dincer S, et al', 'Robotic stereotactic body radiotherapy for recurrent nasopharyngeal carcinoma', 'Indian J Cancer 2023;60(3):353-358', 2023, '10.4103/ijc.IJC_1414_20'),
    "31775216": ('Lee C, Park SH, Yoon SY, et al', 'Gamma Knife Radiosurgery Using Co-Registration with PET-CT and MRI for Recurrent Nasopharyngeal Carcinoma with Previous Radiotherapy : A Single Center 14-Year Experience', 'J Korean Neurosurg Soc 2020;63(3):397-405', 2020, '10.3340/jkns.2019.0011'),
    "12419437": ('Law SC, Lam WK, Ng MF, et al', 'Reirradiation of nasopharyngeal carcinoma with intracavitary mold brachytherapy: an effective means of local salvage', 'Int J Radiat Oncol Biol Phys 2002;54(4):1095-113', 2002, '10.1016/s0360-3016(02)03009-2'),
    "31134143": ('Lin Y, Ouyang Y, Lu Z, et al', 'Long-Term Outcomes of Three-Dimensional High-Dose-Rate Brachytherapy for Locally Recurrent Early T-Stage Nasopharyngeal Carcinoma', 'Front Oncol 2019;9:278', 2019, '10.3389/fonc.2019.00278'),
    "19467802": ('Koutcher L, Lee N, Zelefsky M, et al', 'Reirradiation of locally recurrent nasopharynx cancer with external beam radiotherapy with or without brachytherapy', 'Int J Radiat Oncol Biol Phys 2010;76(1):130-7', 2010, '10.1016/j.ijrobp.2009.01.055'),
    "28819412": ('Yan H, Mo Z, Xiang Z, et al', 'CT-guided 125I brachytherapy for locally recurrent nasopharyngeal carcinoma', 'J Cancer 2017;8(11):2104-2113', 2017, '10.7150/jca.19078'),
    "25366703": ('Qiu S, Lu J, Zheng W, et al', 'Advantages of intensity modulated radiotherapy in recurrent T1-2 nasopharyngeal carcinoma: a retrospective study', 'BMC Cancer 2014;14:797', 2014, '10.1186/1471-2407-14-797'),
    "2406228": ('Yan JH, Xu GZ, Hu YH, et al', 'Management of local residual primary lesion of nasopharyngeal carcinoma: II. Results of prospective randomized trial on booster dose', 'Int J Radiat Oncol Biol Phys 1990;18(2):295-8', 1990, '10.1016/0360-3016(90)90092-x'),
    "33392660": ('Fei Z, Xu T, Qiu X, et al', 'Significance of boost dose for T4 nasopharyngeal carcinoma with residual primary lesion after intensity-modulated radiotherapy', 'J Cancer Res Clin Oncol 2021;147(7):2047-2055', 2021, '10.1007/s00432-020-03479-1'),
    "39920660": ('Xu M, Wang L, Ding J, et al', 'The prognostic value of boost dose in residual cervical lymph nodes in nasopharyngeal carcinoma patients after intensity-modulated radiotherapy: a retrospective study', 'BMC Cancer 2025;25(1):222', 2025, '10.1186/s12885-025-13665-4'),
    "42643794": ('Hong X, Li Y, Lin C, et al', 'Risk stratification and boost dose optimization for locoregionally advanced nasopharyngeal carcinoma with residual lesions based on clinical stage and post-radiotherapy EBV DNA', 'Ther Adv Med Oncol 2026;18:17588359261483547', 2026, '10.1177/17588359261483547'),
    "36345003": ('Jin T, Liu NF, Jin QF, et al', 'Radiation dose escalation for locally advanced nasopharyngeal carcinoma patients with local and/or regional residual lesions after standard chemoradiotherapy: a non-randomized, observational study', 'Radiat Oncol 2022;17(1):176', 2022, '10.1186/s13014-022-02147-7'),
    "10802367": ('Leung TW, Tung SY, Sze WK, et al', 'Salvage brachytherapy for patients with locally persistent nasopharyngeal carcinoma', 'Int J Radiat Oncol Biol Phys 2000;47(2):405-12', 2000, '10.1016/s0360-3016(00)00463-6'),
    "23826875": ('Ren YF, Cao XP, Xu J, et al', '3D-image-guided high-dose-rate intracavitary brachytherapy for salvage treatment of locally persistent nasopharyngeal carcinoma', 'Radiat Oncol 2013;8:165', 2013, '10.1186/1748-717X-8-165'),
    "15337552": ('Zheng XK, Chen LH, Chen YQ, et al', 'Three-dimensional conformal radiotherapy versus intracavitary brachytherapy for salvage treatment of locally persistent nasopharyngeal carcinoma', 'Int J Radiat Oncol Biol Phys 2004;60(1):165-70', 2004, '10.1016/j.ijrobp.2004.02.059'),
    "15390194": ('Yau TK, Sze WM, Lee WM, et al', 'Effectiveness of brachytherapy and fractionated stereotactic radiotherapy boost for persistent nasopharyngeal carcinoma', 'Head Neck 2004;26(12):1024-30', 2004, '10.1002/hed.20093'),
    "38297016": ('Cao X, Huang HY, Liang CX, et al', 'Toripalimab plus capecitabine in the treatment of patients with residual nasopharyngeal carcinoma: a single-arm phase 2 trial', 'Nat Commun 2024;15(1):949', 2024, '10.1038/s41467-024-45276-1'),
    "38627711": ('Chen Y, Huang Y, Chen X, et al', 'Efficacy of salvage surgery versus re-irradiation for isolated regional lymph node recurrence in patients with nasopharyngeal carcinoma', 'BMC Cancer 2024;24(1):483', 2024, '10.1186/s12885-024-12259-w'),
    "35822664": ('Xiao XT, Wu YS, Chen YP, et al', 'Patterns and prognosis of regional recurrence in nasopharyngeal carcinoma after intensity-modulated radiotherapy', 'Cancer Med 2023;12(2):1399-1408', 2023, '10.1002/cam4.5020'),
    "41840670": ('Lin Y, Xu S, Yan L, et al', 'Patterns of regional recurrences after treatment of nasopharyngeal carcinoma', 'Radiat Oncol 2026;21(1)', 2026, '10.1186/s13014-026-02827-8'),
    "20737217": ('Zhang L, Zhu YX, Wang Y, et al', 'Salvage surgery for neck residue or recurrence of nasopharyngeal carcinoma: a 10-year experience', 'Ann Surg Oncol 2011;18(1):233-8', 2011, '10.1245/s10434-010-1292-9'),
    "24931018": ('Lou J, Wang S, Guo L, et al', 'Salvage surgery for neck recurrence or residue of nasopharyngeal carcinoma after primary radiotherapy', 'Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2014;49(4):300-4', 2014, ''),
    "27033572": ('Wang Y, Lan G, Si Y, et al', 'Treatment and outcome of recurrent cervical lymph nodes in patients with nasopharyngeal carcinoma after radiotherapy', 'Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2016;51(3):183-8', 2016, '10.3760/cma.j.issn.1673-0860.2016.03.006'),
    "23468231": ('Chan JY, Chow VL, Wong ST, et al', 'Surgical salvage for recurrent retropharyngeal lymph node metastasis in nasopharyngeal carcinoma', 'Head Neck 2013;35(12):1726-31', 2013, '10.1002/hed.23214'),
    "33378575": ('Ding X, Lin QG, Zou X, et al', 'Transoral Robotic Retropharyngeal Lymph Node Dissection in Nasopharyngeal Carcinoma With Retropharyngeal Lymph Node Recurrence', 'Laryngoscope 2021;131(6):E1895-E1902', 2021, '10.1002/lary.29319'),
    "24986091": ('Liu S, Lu T, Zhao C, et al', 'Temporal lobe injury after re-irradiation of locally recurrent nasopharyngeal carcinoma using intensity modulated radiotherapy: clinical characteristics and prognostic factors', 'J Neurooncol 2014;119(2):421-8', 2014, '10.1007/s11060-014-1513-3'),
    "38873258": ('Guan X, Peng J, Sun J, et al', 'Normal tissue complication probability model of temporal lobe injury following re-irradiation of IMRT for local recurrent nasopharyngeal carcinoma', 'Front Oncol 2024;14:1394111', 2024, '10.3389/fonc.2024.1394111'),
    "42434735": ('Guan X, Sun J, Peng J, et al', 'Normal tissue complication probability model of temporal lobe injury following re-irradiation of CIRT for local recurrent nasopharyngeal carcinoma', 'Front Oncol 2026;16:1853143', 2026, '10.3389/fonc.2026.1853143'),
    "37995006": ('Ni MS, Kong FF, Pan GS, et al', 'Radiation-induced nasopharyngeal ulcers after re-irradiation with intensity-modulated radiotherapy in locoregional recurrent nasopharyngeal carcinoma patients: a dose-volume-outcome analysis', 'Eur Arch Otorhinolaryngol 2024;281(3):1425-1434', 2024, '10.1007/s00405-023-08330-0'),
    "36544627": ('Wang T, Hu J, Huang Q, et al', 'Development of a normal tissue complication probability (NTCP) model using an artificial neural network for radiation-induced necrosis after carbon ion re-irradiation in locally recurrent nasopharyngeal carcinoma', 'Ann Transl Med 2022;10(22):1194', 2022, '10.21037/atm-20-7805'),
    "24604752": ('Chen KC, Yen TT, Hsieh YL, et al', 'Postirradiated carotid blowout syndrome in patients with nasopharyngeal carcinoma: a case-control study', 'Head Neck 2015;37(6):794-9', 2015, '10.1002/hed.23671'),
    "39373897": ('Chin YC, Lin CC, Lan MY, et al', 'Risk factors of post-irradiation carotid blowout syndrome in patients with nasopharyngeal carcinoma', 'Support Care Cancer 2024;32(10):706', 2024, '10.1007/s00520-024-08905-5'),
    "38869645": ('Yang A, Duan F, Lan Zao R, et al', 'Clinical and MRI risk factors predicting post-irradiation carotid blowout syndrome in patients with nasopharyngeal cancer', 'Strahlenther Onkol 2024;200(10):876-881', 2024, '10.1007/s00066-024-02247-1'),
    "42103101": ('Tan Q, Wang Q, Zhang Y, et al', 'Clinical Heterogeneity and Risk Stratification of Carotid Blowout Syndrome After Definitive Radiation Therapy for Nasopharyngeal Carcinoma', 'Pract Radiat Oncol 2026;16(6):e491-e498', 2026, '10.1016/j.prro.2026.04.013'),
    "38415115": ('Tang R, Liu S, Mao S, et al', 'Safety and efficacy of protective stent insertion to prevent carotid blowout syndrome at the distal internal carotid artery in nasopharyngeal carcinoma patients: a comparison with endovascular occlusion', 'Quant Imaging Med Surg 2024;14(2):1791-1802', 2024, '10.21037/qims-23-604'),
    "31268626": ('Liu MZ, Fang SG, Huang W, et al', 'Clinical characteristics and prognostic value of pre-retreatment plasma epstein-barr virus DNA in locoregional recurrent nasopharyngeal carcinoma', 'Cancer Med 2019;8(10):4633-4643', 2019, '10.1002/cam4.2339'),
    "41631491": ('Ouyang YF, Liang JL, Xie RQ, et al', 'The value of nasopharyngeal brush versus plasma EBV DNA detection in diagnosing local recurrence of nasopharyngeal carcinoma', 'Int J Cancer 2026;158(12):3279-3287', 2026, '10.1002/ijc.70357'),
    "40179820": ('Neo J, Ong EHW, Zhang X, et al', 'Plasma Epstein-Barr virus DNA for disease surveillance in endemic nasopharyngeal carcinoma: Analysis of a real-world database', 'Eur J Cancer 2025;220:115396', 2025, '10.1016/j.ejca.2025.115396'),
    "39486162": ('Zhang Q, Zhu L, Lv W, et al', 'Liquid biopsy with plasma Epstein-Barr virus DNA characterizes biological relapse for the prediction of cancer recurrence in non-disseminated nasopharyngeal carcinoma', 'Eur J Cancer 2024;213:115098', 2024, '10.1016/j.ejca.2024.115098'),
    "33571626": ('Ng WT, Soong YL, Ahn YC, et al', 'International Recommendations on Reirradiation by Intensity Modulated Radiation Therapy for Locally Recurrent Nasopharyngeal Carcinoma', 'Int J Radiat Oncol Biol Phys 2021;110(3):682-695', 2021, '10.1016/j.ijrobp.2021.01.041'),
    "39009321": ('Li JS, Blanchard P, Wong CHL, et al', 'International Recommendations on Postoperative Management for Potentially Resectable Locally Recurrent Nasopharyngeal Carcinoma', 'Int J Radiat Oncol Biol Phys 2024;120(5):1294-1306', 2024, '10.1016/j.ijrobp.2024.07.2143'),
    "37902657": ('You R, Liu YP, Chen XZ, et al', 'Surgical treatment of nasopharyngeal cancer - a consensus recommendation from two Chinese associations', 'Rhinology 2024;62(1):23-34', 2024, '10.4193/Rhin23.054'),
    "37339892": ('Chen MY, Wen WP, Han DM, et al', 'The consensus recommendation of surgical treatment for nasopharyngeal cancer', 'Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2023;58(6):533-543', 2023, '10.3760/cma.j.cn115330-20221218-00760'),
}


def D(pmid, first, year, title, src, doi):
    """Short linked citation for the lines added after the coverage check."""
    return f"{src}." + sp(PL(title, first, year, pmid=pmid, doi=doi))


def C(pmid, short=False):
    """Citation with links; short=True leaves out the title (for grouped one-line entries)."""
    au, title, src, year, doi = CIT[pmid]
    first = au.split(",")[0].rsplit(" ", 1)[0]
    head = f"{au}." if short else f"{au}. {title}."
    return f"{head} {src}." + sp(PL(title, first, year, pmid=pmid, doi=doi or None)) + ("" if short else ".")


# ================================================================== EARLY

GUIDE_EARLY = E("Guideline comparison, stage I to T3N0 (Liu Q, 2026)", "systematic review of 26 national and international NPC guidelines published 2000 to November 2025", [
    C("42726913"),
    ("What the eight major guidelines compared for treatment say (TNM 8th edition stages):", [
        "Stage I (T1N0): all advise RT alone.",
        "T2N0: IMRT alone is a standard option in all. NCCN, CACA, ASCO, SEOM-TTCC and INC add concurrent chemotherapy when there are adverse features; CSCO and ESMO-EURACAN list IMRT alone or chemoradiotherapy.",
        "T3N0: all advise less intensive treatment than for other stage III-IVA disease; seven of eight take concurrent chemoradiotherapy as the standard, one (INC) favours IMRT alone with chemotherapy only for adverse features.",
    ]),
    "So there is full agreement for stage I, while the authors speak of substantial disparities for stage II.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13568505/"), ("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/42726913/")], tags=[REV])

CHEN10 = E("Chinese stage II trial: 10-year results (Chen QY 2011, Li XY 2019)", "RT alone vs RT plus weekly cisplatin 30 mg/m2, Chinese 1992 stage II", [
    "Update of the Chinese stage II trial below. Randomised phase III; 230 patients (RT 114, chemoradiotherapy 116), two-dimensional RT. Primary endpoint: OS.",
    C("30739837") + " First report: " + C("22056739"),
    ("Outcomes at a median follow-up of 125 months (chemoradiotherapy vs RT), 10-year rates:", [
        "OS 83.6% vs 65.8%, p=0.001; cancer-specific survival 86.2% vs 71.9%, p=0.002.",
        "Progression-free survival 76.7% vs 64.0%, p=0.014; distant metastasis-free survival 94.0% vs 83.3%, p=0.007; no clear effect on locoregional relapse.",
        "The benefit was seen mainly in T2N1.",
    ]),
    "5-year results of 2011 with confidence intervals: OS 94.5% vs 85.8%, HR 0.30 (95% CI 0.12-0.76); PFS 87.9% vs 77.8%, HR 0.45 (0.23-0.88); distant metastasis-free survival 94.8% vs 83.9%, HR 0.27 (0.10-0.74); locoregional relapse-free survival 93.0% vs 91.1%, HR 0.61 (0.25-1.51).",
    "Toxicity: more acute toxicity with chemotherapy (p=0.001); late toxicity and treatment-related deaths similar at 10 years.",
    "Conclusion: concurrent cisplatin improved long-term OS over two-dimensional RT without more late toxicity. Points made by later authors: no patient had IMRT, and 31 of 236 (13.1%) had N2 disease by the 7th AJCC edition, i.e. stage III.",
], read=[("PubMed abstract (2019)", "https://pubmed.ncbi.nlm.nih.gov/30739837/"), ("PubMed abstract (2011)", "https://pubmed.ncbi.nlm.nih.gov/22056739/"),
         ("Restaging figure: Huang 2020, PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7426506/")], tags=[RP3, ABS])

TANG = E("Low-risk NPC trial (China, 5 hospitals; NCT02633202)", "IMRT alone vs IMRT plus cisplatin 100 mg/m2 every 3 weeks x 3, low-risk stage II or T3N0", [
    "Randomised phase III, open-label, non-inferiority (margin 10%); 341 patients (172 vs 169), November 2015 - August 2020. Low risk: all nodes under 3 cm, no level IV or Vb nodes, no extranodal extension and EBV DNA under 4000 copies/mL. Primary endpoint: 3-year failure-free survival.",
    C("35997729") + " Update: Guo R, Zhang Y, Zhang N, et al. Abstract 142, ASCO Breakthrough, 8 August 2024.",
    ("Outcomes (IMRT alone vs chemoradiotherapy):", [
        "3-year failure-free survival 90.5% vs 91.9% (difference -1.4%, one-sided 95% CI -7.4% to infinity), non-inferiority p less than 0.001; median follow-up 46 months. No significant difference in OS, locoregional relapse or distant metastasis.",
        "Update, median follow-up 70.1 months: 5-year failure-free survival 86.2% vs 88.4%, HR 1.16 (95% CI 0.64-2.07), p=0.63; 5-year OS 95.2% vs 98.2%, HR 2.27 (0.70-7.40), p=0.16.",
    ]),
    "Toxicity: grade 3-4 adverse events 17% vs 46% (difference -29%, 95% CI -39 to -20); quality of life during RT better with IMRT alone (global health, social functioning, fatigue, nausea and vomiting, pain, insomnia, appetite, constipation). Update: hearing impairment 23.3% vs 30.9%.",
    "Conclusion: in this selected low-risk group IMRT alone was not inferior to chemoradiotherapy and was much less toxic. The 5-year update has so far been reported only at a congress.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/35997729/"),
         ("The ASCO Post, 10 September 2024", "https://ascopost.com/issues/september-10-2024/chinese-study-finds-radiation-alone-may-be-as-effective-as-chemoradiation-in-patients-with-low-risk-nasopharyngeal-cancer/")], tags=[RP3])

HUANG = E("Three-centre stage II trial (China; NCT01187238)", "IMRT alone vs IMRT plus weekly cisplatin 40 mg/m2, stage II (AJCC 2010)", [
    "Randomised phase II; 84 patients (43 vs 41), May 2010 - July 2012. IMRT 69.96 Gy in 33 fractions to the tumour and positive nodes, 60.06 Gy in 33 fractions to the high-risk volume, 50.96 Gy in 28 fractions to the elective neck. Primary endpoint: OS.",
    C("32850414"),
    ("5-year outcomes (IMRT alone vs chemoradiotherapy), median follow-up 75 months:", [
        "OS 100% vs 94.0%, p=0.25; disease-free survival 90.4% vs 86.6%, p=0.72.",
        "Local failure-free survival 93.0% vs 89.3%, p=0.79; regional 97.7% vs 95.1%, p=0.54; distant metastasis-free survival 95.2% vs 94.5%, p=0.77. Seven failures in each arm; 4 of the 5 patients with distant metastases had T2N1.",
    ]),
    "Toxicity: grade 2-4 leucopenia 18.6% vs 41.4% (p=0.02) and gastrointestinal toxicity 14.0% vs 36.6% (p=0.02); liver, renal, skin and mucosal toxicity similar.",
    "Conclusion: weekly cisplatin did not improve survival or control with IMRT and added marrow toxicity; the trial was small. Its discussion cites a further randomised comparison of the same design (Chen; 160 patients analysed) with 5-year OS 91.4% with vs 88.6% without chemotherapy (p=0.562), which we could not find as a full paper.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7426506/")], tags=[RP2])

LIAO = E("Intermediate-risk trial (China; ChiCTR1800017132)", "IMRT alone vs IMRT plus cisplatin 80 mg/m2 every 3 weeks x 3, stage II and T3N0", [
    "Randomised phase II, multicentre; only 42 patients (20 vs 22), November 2015 - July 2019. Primary endpoint: 3-year PFS.",
    C("38324078"),
    "Outcomes, median follow-up 58 months: 3-year PFS 90% (IMRT) vs 86.4% (chemoradiotherapy), HR 1.387 (95% CI 0.240-8.014), p=0.719; OS, distant and locoregional control did not differ.",
    "Toxicity: less nausea and vomiting, leucopenia and dry mouth with IMRT alone.",
    "Conclusion of the authors: no survival gain from chemotherapy but more toxicity; with 42 patients the confidence interval is very wide.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/38324078/")], tags=[RP2, ABS])

ZENG = E("Zeng H 2025", "meta-analysis: concurrent chemoradiotherapy vs RT alone, stage II and T3N0, by RT technique", [
    "10 studies, 5015 patients, search to 1 April 2024.",
    C("39455344"),
    ("Outcomes:", [
        "All studies: only PFS favoured chemoradiotherapy; OS, distant metastasis-free, locoregional recurrence-free and failure-free survival did not differ.",
        "Two-dimensional RT: OS HR 0.57 (95% CI 0.46-0.71), PFS 0.65 (0.53-0.78), distant metastasis-free survival 0.54 (0.37-0.79), locoregional recurrence-free survival 0.63 (0.49-0.82), all in favour of chemotherapy.",
        "IMRT: no significant gain in any of these endpoints.",
        "Grade 3 or higher adverse events more frequent with chemotherapy: OR 3.77 (2.75-5.15).",
    ]),
    "Conclusion: the benefit of concurrent chemotherapy was confined to two-dimensional RT.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/39455344/")], tags=[META, ABS])

METAS_II = E("Other aggregate-data meta-analyses", "concurrent chemoradiotherapy vs RT alone, stage II (mostly retrospective studies)", [
    "Xu YC 2022: 9 studies, 4092 patients. With two-dimensional RT: OS HR 0.61 (95% CI 0.44-0.82), PFS 0.65 (0.54-0.79). With IMRT: OS HR 0.84 (0.62-1.15), PFS 0.96 (0.66-1.37). N1 subgroup: OS HR 1.04 (0.37-2.96). Grade 3-4 leucopenia RR 4.00 (2.29-6.97), mucositis RR 1.43 (1.16-1.77). " + C("35903695", 1),
    "Liu F 2018 (IMRT only): 7 studies, 1302 patients. OS HR 1.17 (0.73-1.89), PFS 0.76 (0.38-1.50), distant metastasis-free survival 0.89 (0.33-2.41); grade 3-4 leucopenia OR 4.432 (2.195-8.952). " + C("29566078", 1),
    "Xu C 2017: 11 studies, 2138 patients. OS HR 0.67 (0.45-0.98), locoregional relapse-free survival 0.61 (0.46-0.80), distant metastasis-free survival 0.83 (0.52-1.31); against IMRT alone no significant difference (p=0.14, 0.06 and 0.89). " + C("28243333", 1),
    "Wang S 2018: 16 studies, 3038 patients, risk ratios of survival. Against conventional RT: OS 1.09 (1.03-1.15), PFS 1.20 (1.08-1.35). Against IMRT: OS 1.01 (0.99-1.03), PFS 0.99 (0.95-1.03). " + D("29759802", "Wang", 2018, "Combined chemoradiation vs radiation therapy alone in stage-II nasopharyngeal carcinoma: A meta-analysis of the published literature", "Curr Probl Cancer 2018;42(3):302-318", "10.1016/j.currproblcancer.2018.03.004"),
], read=[("PubMed abstract, Xu YC", "https://pubmed.ncbi.nlm.nih.gov/35903695/"), ("Liu F", "https://pubmed.ncbi.nlm.nih.gov/29566078/"), ("Xu C", "https://pubmed.ncbi.nlm.nih.gov/28243333/")], tags=[META])

COHORTS_II = E("Large cohorts outside the trial criteria", "RT alone vs chemoradiotherapy where randomised data are lacking", [
    "China, 4157 patients with stage II, propensity matched: with two-dimensional RT, chemotherapy improved OS, PFS and locoregional control in T1-2N1 but not in T2N0; with IMRT, RT alone gave equivalent OS, PFS, locoregional and distant control (p=0.209, 0.448, 0.477, 0.602) with less acute toxicity. " + C("31859464", 1),
    "Stage II or T3N0 with adverse features, 287 patients, IMRT, propensity matched, median follow-up 90.8 months: 5-year failure-free survival 84.3% without vs 82.7% with chemotherapy (p=0.68), OS 87.3% vs 90.6% (p=0.11), distant metastasis-free survival 92.8% vs 92.5%. The authors want more study where more than one adverse factor is present. " + C("38432309", 1),
    "Age 60 or over, low-risk stage II or T3N0, 1265 patients in three centres, propensity matched: 5-year cancer-specific survival 91.4% in both groups (HR 1.07, p=0.87); more grade 3-4 leucopenia with chemotherapy (10.5% vs 1.1%). " + C("42401810", 1),
    "Age 60 or over, stage II, 220 patients (53 matched pairs), with the opposite result: 5-year cancer-specific survival 98.1% with vs 83.0% without chemotherapy (p=0.02), PFS 98.1% vs 79.2% (p=0.01). " + C("38185256", 1),
    "United States (National Cancer Database), stage II, 611 patients (527 chemoradiotherapy, 84 RT): 5-year OS 80.5% vs 65.7%; adjusted HR 0.59 (95% CI 0.39-0.89). " + C("30790468", 1),
    "Induction chemotherapy in stage II, 141 matched pairs: worse 5-year PFS (75.5% vs 88.0%, p=0.032) and distant metastasis-free survival (86.0% vs 96.5%, p=0.009) than with RT or concurrent chemoradiotherapy. " + C("36114787", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/31859464/"), ("PMC full text (2026 study)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13632114/")], tags=[RETRO])

STAGE1 = E("Stage I and stage II cohorts, China 1990-2012", "outcome by treatment period as two-dimensional RT gave way to IMRT", [
    "Stage I, 720 patients, RT alone, median follow-up 105 months: 5-year OS rose from 86.7% (1990-1996) to 99.3% (2008-2012), 7-year OS from 81.7% to 98.0% (p less than 0.001); 5-year distant metastasis rate 0.2-2.5% in all periods. " + C("29675112"),
    "Stage II, 3808 patients, RT with or without chemotherapy, median follow-up 84.7 months: 5-year OS rose from 78.7% to 94.5% (p less than 0.001); 5-year distant metastasis-free survival 90.5-94.7%, without a trend. " + C("30913870"),
    "Conclusion: the gain over time came mainly from better locoregional control with modern RT.",
], read=[("PubMed abstract (stage I)", "https://pubmed.ncbi.nlm.nih.gov/29675112/"), ("PubMed abstract (stage II)", "https://pubmed.ncbi.nlm.nih.gov/30913870/")], tags=[RETRO, ABS])

STAGE1CT = E("National Cancer Database, stage I (USA, 2004-2013)", "RT alone vs chemoradiotherapy, T1N0", [
    "396 patients, 147 (37%) of whom received chemotherapy.",
    C("28723264"),
    "Outcomes: 5-year OS 77% with RT alone vs 75% with chemoradiotherapy, p=0.428; chemotherapy was not an independent predictor of OS (p=0.447).",
    "Conclusion: the data do not support routine chemotherapy for T1N0.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/28723264/")], tags=[REG, ABS])

MIAO = E("Reduced volume and dose (China; NCT03839602)", "prospective single-arm study of IMRT alone, T1-2N0-1", [
    "103 patients, May 2001 - August 2006. In 30 fractions: primary tumour 68 Gy, nodes 60-66 Gy, high-risk volume (tumour plus 5 mm, 3 mm posteriorly) 60 Gy, low-risk volume (a further 5 mm, 3 mm posteriorly) 54 Gy. Primary endpoint: local recurrence-free survival.",
    C("32272183"),
    "Outcomes, median follow-up 15.2 years: one local failure; 10-year local recurrence-free survival 90.3%, regional 88.3%, distant metastasis-free survival 90.3%, OS 91.2%.",
    "Late toxicity: grade 3 hearing loss in 3 patients, grade 3 fibrosis in 3, grade 1 cranial nerve injury in 2; no temporal lobe necrosis, brainstem injury or trismus.",
    "Conclusion: smaller margins and doses gave lasting control with mild late effects in early disease.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/32272183/")], tags=["Prospective cohort", ABS])

IMRT_ALONE = E("IMRT series with long follow-up", "T1-2N0-1", [
    "Su 2012: 198 patients, IMRT alone, 68 Gy at 2.27 Gy per fraction, median follow-up 50.9 months. 5-year disease-specific survival 97.3%, local recurrence-free survival 97.7%, distant metastasis-free survival 97.8%; local recurrences only in T2b, and 4 of the 5 distant failures in T2bN1. No grade 3-4 xerostomia at 24 months, no encephalopathy or cranial nerve injury. " + C("21035959"),
    "Wang L 2022: 187 patients, IMRT with or without chemotherapy, median follow-up 15.7 years. 10-year locoregional control 93.3%, distant metastasis-free survival 93.5%, disease-specific survival 92.9%, OS 88.2%. Late grade 3: fibrosis 4.3%, deafness or otitis 4.8%, skin 2.1%, xerostomia 1.1%; no grade 4. Chemotherapy did not improve survival in stage II, T2N1 included, and added acute toxicity, ear toxicity and cranial nerve injury. " + C("34098625"),
], read=[("PubMed abstract, Su", "https://pubmed.ncbi.nlm.nih.gov/21035959/"), ("PubMed abstract, Wang", "https://pubmed.ncbi.nlm.nih.gov/34098625/")], tags=[RETRO])

PENPG_META = E("Primary endoscopic nasopharyngectomy: meta-analysis (Ding S, 2026)", "surgery as first treatment, with or without (chemo)radiotherapy", [
    "4 reports, all retrospective, 164 surgical patients, 58% of them T1N0; search January 2025.",
    C("42434449"),
    ("Outcomes:", [
        "Pooled 5-year OS 90.6% for all stages, many with added RT or chemotherapy.",
        "Stage I treated by surgery alone: 11 patients in two reports, all alive at 3 to 5 years.",
        "Surgery vs IMRT, two studies: 5-year mortality risk ratio 0.93, not significant.",
    ]),
    "Selection used in the one study that gave it: tumour 1.5 cm or less, at least 0.5 cm from the internal carotid artery, retropharyngeal nodes no larger than 0.4 cm and cervical nodes no larger than 0.6 cm.",
    "Conclusion: feasible in early disease to avoid RT toxicity, but prospective studies are needed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13350451/")], tags=[META])

PENPG = E("Surgery first: main comparative series", "early-stage NPC, no randomised data", [
    "Liu YP 2019, stage I: 10 patients with endoscopic surgery alone vs 329 with IMRT, median follow-up 59.0 months. 5-year OS 100% vs 99.1%, local control 100% vs 97.7% (not significant); less dry mouth and sticky saliva and lower cost with surgery. The authors reserve it for patients who refuse RT. " + C("31730020", 1),
    "Weng 2020: 58 patients with surgery plus chemoradiotherapy vs 98 matched patients without surgery. 5-year OS 98.30% vs 91.70%, disease-free survival 98.30% vs 81.40%. " + C("32922081", 1),
    "Weng 2024, T1-2N0: surgery plus chemotherapy vs surgery plus RT, 24 matched pairs. 3-year OS 100% in both, disease-free survival 95.8% vs 100%. " + C("38858110", 1),
    "Huang Y 2017, T1-2N0: 10 patients with surgery and chemotherapy; 2 recurrences, one of them cervical after a patient had declined PET-CT. " + C("28743209", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/31730020/")], tags=[RETRO])

# ================================================================== ADV: re-irradiation, randomised trials

HFX = E("Hyperfractionated re-irradiation (Guangzhou, 3 centres; NCT02456506)", "65 Gy in 54 fractions twice daily vs 60 Gy in 27 fractions once daily, both IMRT, locally advanced recurrence", [
    "Randomised phase III, open-label; 144 patients (72 vs 72), 10 July 2015 - 23 December 2019, age 18-65, non-keratinising rT2-T4 N0-2; 1.2 Gy twice daily at least 6 h apart vs 2.22 Gy daily. Co-primary endpoints: grade 3 or higher late complications, and OS.",
    C("36842439"),
    ("Outcomes (hyperfractionated vs standard), median follow-up 45.0 months:", [
        "Grade 3 or higher late toxicity 34% (23/68) vs 57% (39/68), difference -23% (95% CI -39 to -7), p=0.023.",
        "3-year OS 74.6% (95% CI 64.4-84.8) vs 55.0% (43.4-66.6); HR for death 0.54 (0.33-0.88), p=0.014.",
        "Fatal late complications 7% (5 nasal haemorrhages) vs 24% (16: 11 nasal haemorrhages, 3 temporal lobe necroses, 2 nasopharyngeal necroses).",
    ]),
    "Conclusion: twice-daily low-dose fractions lowered severe late toxicity and improved OS; the authors propose this schedule as standard. No longer follow-up was found up to December 2026.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/36842439/")], tags=[RP3, ABS])

TIAN14 = E("Dose and fraction size (Tian YM, 2014)", "60 Gy in 27 fractions vs 68 Gy in 34 fractions, IMRT alone", [
    "Randomised phase II, single centre; 117 patients (59 vs 58), January 2003 - December 2007.",
    C("25056602"),
    ("Outcomes (60 Gy vs 68 Gy), median follow-up 25.0 months:", [
        "5-year OS 44.2% vs 30.3%, p=0.06; local failure-free survival 63.7% vs 71.0%, p=0.41.",
        "Mucosal necrosis 28.8% vs 50.8%, p=0.02; massive haemorrhage 18.6% vs 31.0%, p=0.12. Severe late complications were the main cause of death.",
    ]),
    "Conclusion: the lower dose kept local control and reduced severe late complications.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/25056602/")], tags=[RP2, ABS])

GUAN16 = E("Weekly cisplatin with re-irradiation (Guan Y, 2016)", "IMRT 60 Gy in 27 fractions with vs without cisplatin 30 mg/m2 weekly", [
    "Randomised phase II; 69 patients (34 vs 35), April 2002 - January 2008.",
    C("26879049"),
    ("Outcomes (with vs without cisplatin), median follow-up 35 months:", [
        "OS 68.7% vs 42.2% at 3 years (p=0.016) and 41.8% vs 27.5% at 5 years (p=0.049).",
        "Larger gain in rT3-4 (5-year OS 33.0% vs 13.2%), recurrence after more than 30 months (49.0% vs 20.6%) and tumour volume above 26 cm3 (37.6% vs 0%).",
    ]),
    "Late toxicity: massive haemorrhage 8.8% vs 34.3% (p=0.010), mucosal necrosis 23.5% vs 37.1% (p=0.219), radiation encephalopathy 11.8% vs 14.3%, trismus 0% vs 14.3%.",
    "Conclusion: concurrent cisplatin improved OS, above all in advanced recurrences; a small trial.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4753647/")], tags=[RP2])

DWI = E("DWI-guided dose painting (Hunan; ChiCTR2100052340)", "60 Gy in 30 fractions with 65.4 Gy to the low-ADC volume vs 60 Gy in 30 fractions, rT3-4 N0-3", [
    "Randomised phase II; 150 patients (75 vs 75), after 3 planned cycles of gemcitabine-cisplatin. Dose to the volume with below-average ADC 2.18 Gy per fraction. Primary endpoints: PFS and local recurrence-free survival. Brainstem limited to 40 Gy and spinal cord to 30 Gy in the second course.",
    C("40197313"),
    ("Outcomes at 18 months (dose painting vs conventional), median follow-up 16 months:", [
        "PFS 75.1% vs 53.6%, p=0.006; adjusted HR 0.427 (95% CI 0.220-0.828).",
        "Local recurrence-free survival 83.4% vs 61.8%, p=0.010; locoregional 73.1% vs 64.9%, p=0.025.",
    ]),
    "Toxicity, grade 3-4: mucosal necrosis 24.0% vs 28.0%, central nervous system injury 21.3% vs 18.7%, massive epistaxis 4.0% vs 6.7%. Of 33 deaths, 14 were attributed to nasal bleeding (6 vs 8) and 3 to temporal lobe necrosis (0 vs 3), although the paper states that there was no grade 5 toxicity.",
    "Conclusion: better early control without more toxicity; follow-up is short.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11974203/")], tags=[RP2])

LI06 = E("3D-conformal dose escalation (Li JC, 2006)", "conventional RT 54 Gy plus a 3D-conformal boost of 16, 20 or 24 Gy", [
    "Randomised, three arms of 12 patients (36 in all); recurrence more than 6 months after RT, node-negative; boost in 4 Gy fractions, 3 per week.",
    C("16703746"),
    "Outcomes, median follow-up 27 months: 3-year local recurrence-free survival 37%, 28% and 72% (p=0.047); OS 72%, 59% and 82% (not significant). One fatal bleed, in the 24 Gy arm.",
    "Conclusion: 78 Gy in total gave better local control than lower doses, in a very small pre-IMRT trial. Later IMRT data point to an optimum near 60 Gy (see dose and volume below).",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/16703746/")], tags=["Randomised", ABS])

RADP53 = E("Recombinant adenovirus p53 (Ma WS, 2017)", "rAd-p53 plus chemoradiotherapy vs chemoradiotherapy vs rAd-p53, recurrent NPC", [
    "Randomised, 162 patients in three arms; the abstract gives neither RT dose nor survival figures.",
    C("27775992"),
    "Outcomes as reported: higher response, PFS and 3-year survival with the combination than with either treatment alone, and less leucopenia and oral mucositis than with chemoradiotherapy.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/27775992/")], tags=["Randomised", ABS])

# ------------------------------------------------------------------ surgery vs IMRT
ENPG = E("Endoscopic surgery vs IMRT (southern China, 3 hospitals; ChiCTR-TRC-11001573)", "endoscopic nasopharyngectomy vs IMRT, resectable local recurrence", [
    "Randomised phase III, open-label; 200 patients (100 vs 100), 30 September 2011 - 16 January 2017. Tumour confined to the nasopharyngeal cavity, post-naris or nasal septum, superficial parapharyngeal space or base wall of the sphenoid sinus. IMRT 60-70 Gy in 27-35 fractions. Primary endpoint: OS at 3 years.",
    C("33600761"),
    ("Outcomes (surgery vs IMRT), median follow-up 56.0 months:", [
        "3-year OS 85.8% (95% CI 78.9-92.7) vs 68.0% (58.6-77.4); HR 0.47 (0.29-0.76), p=0.0015. 5-year OS 73.8% vs 57.2%.",
        "Locoregional recurrence-free survival 89.8% vs 78.2% at 3 years and 77.0% vs 66.6% at 5 years (HR 0.51); disease-free survival 76.5% vs 56.5% and 59.0% vs 42.4% (HR 0.54, p=0.0026).",
    ]),
    "Toxicity: grade 3 or higher late RT-related events 13% vs 37%, most often pharyngeal mucositis (5% vs 26%); deaths from late RT toxicity 5% vs 20% (first or second course cannot be separated); grade 3-4 surgical events 6%.",
    "Conclusion: endoscopic surgery improved OS in resectable recurrence. No later report of this trial was found up to December 2026.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/33600761/"),
         ("The ASCO Post, February 2021", "https://ascopost.com/news/february-2021/endoscopic-nasopharyngectomy-vs-imrt-for-previously-treated-resectable-locally-recurrent-nasopharyngeal-carcinoma")], tags=[RP3])

TISLE = E("Adjuvant tislelizumab after surgery (Shanghai; NCT05092217)", "tislelizumab 200 mg every 3 weeks for up to 1 year vs observation after endoscopic surgery", [
    "Randomised phase II, single centre; 42 patients (22 vs 20) with no visible tumour on postoperative imaging, November 2021 - May 2024 (66 planned). Primary endpoint: 1-year PFS.",
    C("40413023"),
    ("Outcomes (tislelizumab vs observation), median follow-up 18 months:", [
        "1-year PFS 94% (95% CI 83-100) vs 57% (38-85); HR 0.19 (0.06-0.67), p=0.02. After complete (R0) resection 93% vs 68%, p=0.047.",
        "No difference in 1-year OS.",
    ]),
    "Toxicity: grade 3 or higher immune-related events 9% (raised creatine phosphokinase), hypothyroidism 27%. In the surgery-alone arm 2 patients died of carotid bleeding after flap necrosis and osteonecrosis.",
    "Conclusion: promising early disease control; small trial, still being followed.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12104945/")], tags=[RP2])

SURG_OBS = E("Surgery vs re-irradiation outside the trial", "matched and registry comparisons", [
    "rT3-4, multicentre, 53 matched pairs: 3-year OS 68.4% (surgery) vs 65.4% (IMRT), p=0.401; locoregional failure-free survival 36.6% vs 45.3%, p=0.076; severe complications 37.7% vs 67.9%, p=0.002 (temporal lobe necrosis 47.2% after IMRT). " + C("37932841", 1),
    "rT3-4, 254 patients: 3-year OS 59.3% with endoscopic surgery (192) vs 34.7% with IMRT (51); adjusted HR for IMRT 2.068 (95% CI 1.395-3.069). " + C("35751380", 1),
    "rT1-3 in the resectable area, 72 matched pairs: 5-year OS 77.1% vs 55.5%, p=0.003; complications 12.5% vs 65.3%. " + C("25987536", 1),
    "Hong Kong registry, 272 recurrences after IMRT: 5-year OS 30.2% overall, 56.3% after surgery (30.9% of patients, mostly resectable) and 21.8% after re-irradiation (35.7%). " + C("31350940", 1),
    "Hong Kong, Prince of Wales Hospital 2015-2025, 42 endoscopic resections (33 T1): 5-year OS 77%, disease-free survival 60%; margins negative in 25, close in 5, positive in 12. Negative margins predicted better disease-free survival; postoperative RT for close or positive margins brought no survival gain in this small cohort. " + C("42718472", 1),
    "Recurrence touching the internal carotid artery, 50 matched pairs: embolisation before surgery improved PFS and R0 rate and reduced fatal carotid rupture; OS not significantly different (no figures in the abstract). " + C("42873226", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/37932841/")], tags=[RETRO])

# ------------------------------------------------------------------ meta-analyses
LEONG = E("Leong 2018", "meta-analysis of IMRT re-irradiation for local recurrence", [
    "12 studies (4 comparative), 1768 patients, 2005 - September 2016.",
    C("29130584"),
    "Pooled 5-year rates: local failure-free survival 72% (95% CI 66-78), distant failure-free survival 85% (82-88), OS 41% (36-47), all with marked heterogeneity; fatal (grade 5) toxicity 33% (30-35), with little heterogeneity.",
    "Conclusion: IMRT can give long-term control, but at the price of a substantial treatment-related mortality.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/29130584/")], tags=[META, ABS])

WANGD = E("Wang D 2023", "meta-analysis of all salvage treatments for local recurrence", [
    "89 studies, 101 cohorts.",
    C("36420965"),
    "Outcomes: 5-year OS better with endoscopic nasopharyngectomy than with conformal RT (p=0.027) or IMRT (p=0.016), but 2-, 3- and 5-year OS were similar across treatments within each recurrent T stage. Grade 3 or higher complications fewer with endoscopic surgery than with IMRT (p less than 0.001) or open surgery (p=0.028).",
    "Conclusion: in selected resectable recurrences endoscopic surgery gives results comparable to re-irradiation with less toxicity.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/36420965/")], tags=[META, ABS])

METAS_R = E("Other meta-analyses and pooled reviews", "local recurrence, almost all from retrospective series", [
    "Newton 2021: 66 studies, 5286 patients (IMRT 39%, conformal RT 31%, open surgery 12%, endoscopic surgery 10%, stereotactic RT 4%, brachytherapy 4%); survival after surgery and re-irradiation similar, morbidity and mortality lower after surgery. " + C("34403174", 1),
    "Yang J 2020, endoscopic surgery: pooled OS 97%, 92% and 73% at 1, 2 and 5 years; 5-year disease-free survival 62%; 2-year OS 100%, 87%, 78% and 38% for rT1, rT2, rT3 and rT4. " + C("32452124", 1),
    "Feng 2021, salvage surgery: 21 studies, 778 patients; 2-year OS 71%, 5-year OS 50%; 5-year OS 44% with vs 56% without adjuvant therapy (selected patients). " + C("34692495", 1),
    "Wang JQ 2019: 24 series; 5-year OS 72% (95% CI 37-97) after endoscopic vs 48% (40-56) after open surgery; local recurrence 27% vs 32%. " + C("31550759", 1),
    "Vlantis 2017: pooled analysis of 300 endoscopic resections; OS 82.9%, local recurrence 20.1%, negative margins 90.2%, major complications 13.6%. " + C("27865062", 1),
    "Daloiso 2025, resection margins: 45 studies, 12 pooled; positive margins worsened 5-year disease-free survival, OR 2.21 (95% CI 1.55-3.14); positive in 16.9% of endoscopic and 20.6% of open operations. " + C("40400377", 1),
    "Yue 2018, prognostic factors with IMRT: 7 studies, 783 patients; worse OS with higher rT stage, HR 1.77 (1.15-2.39), and larger tumour volume, HR 2.12 (1.42-2.82); re-irradiation dose and interval not significant. " + C("29884418", 1),
    "Peng 2021, rT3-4 only: 23 publications, 1611 patients with rT3-4 (endoscopic surgery 358, IMRT 1253); 5-year OS 52% vs 31%, 2-year OS 64% vs 65%; the authors ask for more studies before concluding. " + D("34381725", "Peng", 2021, "Comparing the Effectiveness of Endoscopic Surgeries With Intensity-Modulated Radiotherapy for Recurrent rT3 and rT4 Nasopharyngeal Carcinoma: A Meta-Analysis", "Front Oncol 2021;11:703954", "10.3389/fonc.2021.703954"),
    "Li G 2020, endoscopic vs open surgery: 2-year OS 93% vs 87% for rT1, 77% vs 63% for rT2, 67% vs 53% for rT3 and 35% vs 35% for rT4; local recurrence 27% vs 32%. " + D("33463833", "Li", 2020, "Comparing endoscopic surgeries with open surgeries in terms of effectiveness and safety in salvaging residual or recurrent nasopharyngeal cancer: Systematic review and meta-analysis", "Head Neck 2020;42(11):3415-3426", "10.1002/hed.26397"),
    "Na'ara 2014, salvage surgery: 17 studies, 779 patients; 5-year OS 51.2%, local recurrence-free survival 63.4%; 5-year OS 63% with vs 39% without adjuvant RT (p=0.05), unlike Feng 2021. " + D("24743908", "Na'ara", 2014, "Outcome of patients undergoing salvage surgery for recurrent nasopharyngeal carcinoma: a meta-analysis", "Ann Surg Oncol 2014;21(9):3056-3062", "10.1245/s10434-014-3683-9"),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/34403174/")], tags=[META])

IMAGING = E("Imaging for residual or recurrent NPC", "FDG PET(-CT) vs MRI at the primary site, diagnostic meta-analyses", [
    "Quartuccio 2024, head-to-head studies: 5 studies, 1908 patients; sensitivity 93.3% (95% CI 91.3-94.9) for PET vs 80.1% (77.2-82.8) for MRI, specificity 93.8% (92.2-95.2) vs 91.8% (90.1-93.4); area under the curve 0.978 vs 0.924, p=0.23. " + C("39272869", 1),
    "Li Z 2019: 44 studies, 3369 patients; PET-CT vs MRI sensitivity 0.92 vs 0.83, specificity 0.89 vs 0.78. " + C("30578604", 1),
    "Wei 2016: 17 studies; sensitivity 90% (PET-CT), 85% (SPECT), 77% (MRI); specificity 93%, 81%, 76%. " + C("26547126", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/39272869/")], tags=[META])

# ------------------------------------------------------------------ dose, volume, selection
LARGE = E("Large IMRT re-irradiation series", "what to expect outside trials", [
    "Han 2012, 239 patients, mean dose 70.04 Gy: 5-year OS 44.9%, local recurrence-free survival 85.8%. " + C("22209574", 1),
    "Hua 2012, 151 patients, median mean dose 70.4 Gy: 5-year OS 71.4%, 62.9%, 35.5% and 30.2% for recurrent stage I, II, III and IV; grade 3-4 late toxicity in 39.0% of stage III-IV. " + C("22835782", 1),
    "Tian 2016, 60 patients, rT1-2: 5-year local failure-free survival 85.7% and OS 67.2%, but 65.0% had a severe late complication and 18 patients died of it. " + C("25244494", 1),
    "Tian 2017, 245 patients, rT3-4: 5-year OS 27.5%, locoregional failure-free survival 60.9%; mucosal necrosis 22.0%, temporal lobe necrosis 14.6%, cranial neuropathy 27.0%, trismus 14.6%. " + C("28427216", 1),
    "Outside endemic areas, Boustani 2021: 33 patients, median 66 Gy; 5-year OS 37%, grade 3 or higher toxicity 74%, grade 5 21%. " + C("32514613", 1),
    "North America, Karam 2016: 42 patients, mostly 1.1-1.4 Gy twice daily to 40-60 Gy; 3-year OS 49%, local control 46%, late grade 3-4 toxicity 37%. " + C("26451876", 1),
    "Moderate hypofractionation, Nam 2022: 60 patients, IMRT with or without protons in two thirds; 5-year OS 45.8%, local failure-free survival 52.5%, grade 3 or higher toxicity in 50.0%, 7 of them fatal. " + C("33781049", 1),
    "Pulsed low-dose-rate IMRT, Huang R 2023 (prospective, multicentre): 36 patients, median 60 Gy; 1-year OS 80.6%, PFS 75%; late grade 3 or higher toxicity 19.4%. " + C("36788727", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/22209574/")], tags=[RETRO])

DOSE = E("Dose, target volume and who benefits", "retrospective evidence on planning and selection", [
    "Dose: 91 patients; local control and fatal complications both rose with dose and OS peaked at about 60 Gy in 2 Gy equivalents; larger tumours were controlled less often. " + C("31617636", 1),
    "Clinical target volume: 97 patients; adding a CTV to the recurrent GTV did not change local recurrence, failure pattern, severe toxicity or survival; 64.3% of second failures were in-field. Low risk by rT stage and volume: 3-year OS 66.7% vs 23.4%. " + C("39095403", 1),
    "Induction chemotherapy: 480 patients in three centres; no OS gain overall (p=0.58), a gain only in an intermediate-risk group (p=0.03) defined by sex, age 60 or over, volume 16 cm3 or more and LDH. " + C("37678621", 1),
    "Re-irradiation or not, model of rT stage and EBV DNA: 531 patients; re-irradiation was linked to longer survival in low- and intermediate-risk groups but not in the high-risk group (p=0.328), confirmed in the validation cohort. " + C("35101468", 1),
    "SARTOS score: 809 patients with advanced local recurrence; high score 3-year OS 71.8% with RT vs 22.8% with palliative chemotherapy (validation cohort, HR 0.40, 95% CI 0.17-0.97), low score no benefit. Less benefit in women, poor performance status and grade 3 or higher late toxicity from the first course. " + C("34998900", 1),
    "rT3-4 treated with chemotherapy alone vs re-irradiation, 44 matched pairs: 5-year OS 23.4% vs 27.5%, not significantly different. " + C("27717335", 1),
    "Local recurrence with synchronous metastases, 248 patients: no OS gain from re-irradiating the primary overall; possible gain with EBV DNA 4000 copies/mL or less (5-year OS 87.5% vs 37.2%, p=0.031). " + C("41106122", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/31617636/")], tags=[RETRO])

# ------------------------------------------------------------------ immunotherapy
TORI = E("Toripalimab plus chemoradiotherapy (Xiao Z, 2026)", "single-arm phase II, locally recurrent NPC", [
    "40 patients, April 2020 - September 2023. Primary endpoint: objective response rate.",
    C("41548086"),
    "Outcomes: response 87.5% (95% CI 72.0-95.0); median PFS 18.1 months (15.2-28.8), median OS 28.3 months; 3-year PFS 15.5%, 3-year OS 44.8%.",
    "Toxicity: nasopharyngeal wall necrosis 40.0%; fatal epistaxis was the cause of death in 22.5% of patients.",
    "Conclusion: active, but the authors warn that the rate of fatal bleeding must be weighed against the benefit.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/41548086/")], tags=[SA2, ABS])

TQB = E("TQB2450 (anti-PD-L1) plus IMRT (China; NCT04895345)", "single-arm phase II, unresectable recurrence", [
    "25 patients; IMRT with 1200 mg every 3 weeks, median 17 cycles. Primary endpoint: response 3 months after RT.",
    C("41067232"),
    "Outcomes: response 72.0% (95% CI 50.6-87.9); median PFS 29.60 months (15.11 to not reached).",
    "Toxicity: grade 3 or higher 40.0%, mostly nasopharyngeal necrosis (32.0%).",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/41067232/")], tags=[SA2, ABS])

IO_OBS = E("Other systemic therapy with or instead of re-irradiation", "retrospective comparisons", [
    "PD-1 inhibitor plus chemotherapy vs re-irradiation, unresectable rT3-4, 42 patients: 3-year OS 59.6% vs 23.3% (p=0.042), PFS 62.6% vs 45.3% (p=0.482); grade 3 or higher nasopharyngeal necrosis 41.7% after re-irradiation. Small and not matched. " + C("39308690", 1),
    "Nimotuzumab plus RT vs chemoradiotherapy, 87 patients: 4-year OS 37.1% vs 40.7% (p=0.735); fewer severe late injuries with nimotuzumab (12 of 32 vs 36 of 55 patients, p=0.011). " + C("34823489", 1),
    "PD-1 inhibitor after surgery for advanced recurrence, 10 vs 20 matched patients: 2-year PFS 80.0% vs 40.0%, OS 90.0% vs 75.0% (p=0.50). " + C("38129782", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/39308690/")], tags=[RETRO])

# ------------------------------------------------------------------ particles, SBRT, brachytherapy
CIRT = E("Carbon-ion re-irradiation", "retrospective consecutive series, partly overlapping; no randomised comparison with IMRT", [
    "Hu 2020 (Shanghai Proton and Heavy Ion Center): 206 patients, 50-69 Gy(RBE) in fractions of 2.0-3.0, median follow-up 22.8 months. 2-year OS 83.7%, local control 58.0%, regional control 87.3%. Grade 3 or higher late toxicity: mucosal necrosis 16.02%, hearing loss 1.46%, temporal lobe necrosis 0.97%; massive haemorrhage in 16 patients, fatal in 10. " + C("32931035"),
    "Guan X 2026: 135 patients, 57-69 Gy(RBE) in 19-23 fractions, median follow-up 42.2 months. OS 58.3% at 3 and 44.8% at 5 years; local control 47.3% and 36.5%. Fatal haemorrhage 15.6% (95% CI 10.0-22.2) at 3 and 18.0% (12.0-24.9) at 5 years; nasopharyngeal necrosis present before re-irradiation was the only independent predictor (subdistribution HR 5.32, 1.68-16.84). Local control was lower below 63 Gy(RBE) and not better above it. " + C("43110140"),
    "Tumour volume: 157 patients; 2-year OS 88.6% up to 25 mL vs 62.3% above, local progression-free survival 54.7% vs 35.5%. " + C("38387259", 1),
    "Linear energy transfer: 76 patients; 2-year local control 94.4% when LETd99 was 39.4 keV/um or more vs 65.3% below. " + C("42610991", 1),
    "In the series with longer follow-up local control fell below 50% at 3 years and fatal bleeding remained the main late risk.",
], read=[("PMC full text (Hu 2020)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7693227/"), ("PubMed abstract (Guan 2026)", "https://pubmed.ncbi.nlm.nih.gov/43110140/")], tags=[RETRO])

PROTON = E("Protons, neutrons and the particle meta-analysis", "small series", [
    "Dionisi 2019 (Italy, protons): 17 patients, median 60 Gy(RBE), median follow-up 10 months; 18-month OS 54.4%, local control 66.6%; late grade 3 or higher toxicity 23.5%, one fatal bleed. " + C("31155998", 1),
    "Ng WT 2022, systematic review of proton and carbon therapy (26 studies, 1502 patients): recurrent disease could only be described, not pooled; 1-year OS 65-92%, local control 80-88%, mortality from bleeding about 5%. " + C("36065359", 1),
    "Planning study, 20 locally advanced recurrences, 60 Gy: protons covered the target better and spared cord, brainstem and chiasm, but gave higher maximum doses to the internal carotid artery (about 68 vs 62.6 Gy) and nasopharyngeal mucosa (about 72 vs 62.8 Gy) than IMRT. " + C("34470708", 1),
    "Boron neutron capture therapy, compassionate use in Taiwan: 10 patients, 2 responses among 8 evaluable; 1-year OS 44.4%; one temporal lobe necrosis, no carotid blowout. " + C("41501971", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/31155998/"), ("PMC full text (Ng 2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9440257/")], tags=[RETRO])

SBRT = E("Stereotactic radiotherapy", "retrospective series; see also the Guangzhou 2007 series on this page", [
    "Single vs multiple fractions, 43 matched pairs (Hong Kong and Guangzhou): median 12.5 Gy in 1 vs 34 Gy in 2-6 fractions. 3-year local failure-free rate 51% vs 83% (p=0.003), OS 66% vs 61% (p=0.31); severe late complications 33% vs 21%. Chua DT, Wu SX, Lee V, et al. Comparison of single versus fractionated dose of stereotactic radiotherapy for salvaging local failures of nasopharyngeal carcinoma: a matched-cohort analysis. Head Neck Oncol 2009;1:13."
    + sp(PL("Comparison of single versus fractionated dose of stereotactic radiotherapy for salvaging local failures of nasopharyngeal carcinoma: a matched-cohort analysis", "Chua", 2009, pmid=19463191, doi="10.1186/1758-3284-1-13")),
    "Robotic SBRT 30 Gy in 5 consecutive days (24 patients) vs conformal RT median 57 Gy with or without brachytherapy (27): 2-year local control 82% vs 80%; grade 3 or higher late toxicity 21% vs 48% (p=0.04); fatal complications 12.5% vs 14.8%. " + C("21514737", 1),
    "Dizman 2014, 24 patients (7 with metastases), median 30 Gy in 5: locoregional control 64%, 38% and 21% at 1, 2 and 3 years; 3-year OS 31%. " + C("24870757", 1),
    "Uysal 2023, 10 patients, 25-50 Gy in 3-5: 3-year OS 57%, one grade 3 toxicity. " + C("36861705", 1),
    "Gamma Knife, 10 patients, median 18 Gy: local failure-free survival 32% and OS 77% at 3 years. " + C("31775216", 1),
], read=[("PMC full text (Chua 2009)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2694191"), ("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/21514737/")], tags=[RETRO])

BRACHY = E("Brachytherapy for recurrence", "small, superficial (mostly rT1-2) recurrences", [
    "Intracavitary mould (Law 2002): 118 patients with local failure, 50-55 Gy in 4-7 days for recurrence, 40 Gy for persistence. 5-year local control 85%, OS 61.3%, major complications 46.9%. " + C("12419437", 1),
    "3D high-dose-rate (Lin 2019): 36 patients; brachytherapy alone median 32 Gy, or external RT 60 Gy plus 16 Gy. 5-year locoregional control 75.4%, OS 74.3%; 10-year locoregional control 93.8% with vs 58.8% without external RT (p=0.025); no grade 4 late toxicity. " + C("31134143", 1),
    "Koutcher 2010: 29 patients, external RT with or without brachytherapy; 5-year local control 52%, OS 60%; late grade 3 or higher events 8% with vs 73% without brachytherapy (p=0.005), the latter group having more advanced disease. " + C("19467802", 1),
    "CT-guided iodine-125 seeds vs IMRT (Yan H 2017), 39 vs 42 patients: 3-year OS 30.7% vs 32.6%; grade 3 or higher complications 25.6% vs 66.7%, fatal 0 vs 14.3%. " + C("28819412", 1),
    "rT1-2, 168 patients, four RT techniques (Qiu 2014): brachytherapy was more toxic than conformal RT or IMRT; the authors favour IMRT. " + C("25366703", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/12419437/")], tags=[RETRO])

# ------------------------------------------------------------------ residual disease
YAN90 = E("Booster dose for residual primary tumour (Yan JH, 1990)", "boost to 90 Gy vs observation, biopsy-positive residual disease at 70 Gy", [
    "Randomised from January 1980; 78 patients in all: 30 had a positive biopsy and were randomised (16 vs 14), 48 with a negative biopsy were followed.",
    C("2406228"),
    "Outcomes: local recurrence 6% (1/16) with boost vs 36% (5/14) without, and 4% (2/48) after a negative biopsy; 5-year survival 3 of 4 vs 1 of 3 patients.",
    "Conclusion of the authors: biopsy-proven residual tumour needs a boost; very small numbers, pre-IMRT.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/2406228/")], tags=["Randomised", ABS])

RESID = E("Boost for residual disease in later series", "retrospective", [
    "T4 with residual primary, 398 patients, propensity matched: boost of 4-6.75 Gy in 2-3 fractions vs none; 3-year OS 86.6% vs 72.7% and local recurrence-free survival 93.4% vs 83.5% (both p=0.022). " + C("33392660", 1),
    "Residual neck nodes, 1057 patients, 199 boosted, matched: 3-year OS 89.4% vs 80.0% (p less than 0.001), regional relapse-free survival 95.0% vs 89.8% (p=0.019). " + C("39920660", 1),
    "Locally advanced with residual disease, 364 patients: boost of 6 Gy or more was linked to better OS only in stage IVA with detectable EBV DNA after RT (HR 0.344, 95% CI 0.122-0.967). " + C("42643794", 1),
    "Boost of 4-18 Gy (median 9) after induction and concurrent chemotherapy, 259 patients: 5-year locoregional relapse-free survival 79.5%, OS 86.3%. " + C("36345003", 1),
    "Stereotactic boost, 136 patients, median 19.5 Gy at 2-10 Gy per fraction, 24.5 days after RT: 5-year local control 92.5%, OS 76.2%; massive haemorrhage in 5 patients, temporal lobe necrosis in 6. Liu F, Xiao JP, Xu GZ, et al. Fractionated stereotactic radiotherapy for 136 patients with locally residual nasopharyngeal carcinoma. Radiat Oncol 2013;8:157."
    + sp(PL("Fractionated stereotactic radiotherapy for 136 patients with locally residual nasopharyngeal carcinoma", "Liu", 2013, pmid=23806065, doi="10.1186/1748-717X-8-157")),
    "Brachytherapy, 87 patients, 22.5-24 Gy in 3 weekly sessions: 5-year local control 85% vs 76.6% in a comparison group after external RT alone (p=0.15). " + C("10802367", 1),
    "3D image-guided brachytherapy after IMRT, 32 patients, median 16 Gy: 5-year local control 93.8%. " + C("23826875", 1),
    "Conformal RT vs brachytherapy, 117 patients: 5-year local control 88.93% vs 76.28% (p=0.07), and 84.01% vs 60.50% (p=0.03) for initial T3-4. " + C("15337552", 1),
    "Stereotactic boost vs brachytherapy, 45 patients: only the stereotactic group (82% local control at 3 years) came close to patients without residual disease (86%). " + C("15390194", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/33392660/"), ("PMC full text (Liu F 2013)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3702464")], tags=[RETRO])

TORICAP = E("Toripalimab plus capecitabine for residual NPC (China; ChiCTR1900023710)", "single-arm phase II, residual disease after definitive treatment", [
    "23 patients, June 2020 - May 2021, 6 cycles every 3 weeks. Primary endpoint: response.",
    C("38297016"),
    "Outcomes: response 95.7% (95% CI 78.1-99.9), complete in 56.5%.",
    "Toxicity: hand-foot syndrome 47.8% (grade 3 in 8.7%); no grade 4-5 events.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/38297016/")], tags=[SA2, ABS])

# ------------------------------------------------------------------ regional recurrence
REGIONAL = E("Isolated regional recurrence", "neck dissection or re-irradiation; no randomised data", [
    "Surgery vs re-irradiation, 124 patients (55 vs 69), median follow-up 70 months: 5-year OS 75.6% vs 72.4% (p=0.973), regional recurrence-free survival 62.7% vs 71.1% (p=0.330). Radiological extranodal extension, rN class and age were prognostic. " + C("38627711"),
    "After IMRT, 175 patients: level IIb 49.1%, IIa 36%, III 18.9%, IVa 12%, retropharyngeal 8%, parotid 6.9%; 56.4% of recurrent nodes had received 66 Gy or more, 8.7% lay outside the fields (mostly parotid and level Ib); 5-year OS 66.9%. " + C("35822664", 1),
    "After IMRT, 145 patients (2012-2022): 95.2% of failures in initially involved areas, no skip metastases; 5-year OS 69.4%, and 74.2% after salvage surgery. " + C("41840670", 1),
    "Neck dissection 1998-2007, 355 patients: neck control 60.98% and OS 26.03% at 5 years; results differed between residual and recurrent disease. " + C("20737217", 1),
    "Neck dissection 2001-2011, 153 patients: 5-year OS 40.6%; level I involved in 13.1%, parotid in 4.6%; worse with rN3, nodes above 6 cm and age over 50. " + C("24931018", 1),
    "Recurrent neck nodes, 79 patients: 5-year OS 39.7%; the authors found surgery better than re-irradiation. " + C("27033572", 1),
    "Retropharyngeal recurrence, maxillary swing resection, 82 patients: 5-year tumour control 79.6%, disease-free survival 59%. " + C("23468231", 1),
    "Retropharyngeal recurrence, transoral robotic dissection, 10 patients (2 converted to open surgery): all margins clear, 1 neck recurrence at a median of 19 months. " + C("33378575", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/38627711/")], tags=[RETRO])

# ------------------------------------------------------------------ toxicity
TOX = E("Dose limits for a second course: what the data show", "temporal lobe, mucosa", [
    "Temporal lobe, IMRT, 227 patients: injury in 31.3%, median latency 15 months; below 5% when the sum of maximum doses (EQD2) stayed under 125 Gy and below 50% under 145 Gy. The authors find under 125 Gy with an interval above 2 years relatively safe. " + C("24986091", 1),
    "Temporal lobe, IMRT, 78 patients, summed plans (alpha/beta 3): injury in 33.3%; cumulative D1.5cc for 5% risk 65.26 Gy (46.72-80.69) and for 50% risk 125.25 Gy (89.51-152.18). " + C("38873258", 1),
    "Temporal lobe, carbon ions, 89 patients: injury in 30.3%; second-course D0.5cc for 5% risk 34.27 and for 50% risk 78.53 Gy(RBE). " + C("42434735", 1),
    "Nasopharyngeal mucosa, IMRT, 363 patients, 29 with ulcers: cumulative D80 of the lesion side (EQD2) best predicted ulceration, cut-off 137.035 Gy. " + C("37995006", 1),
    "Mucosal necrosis after carbon ions, 150 patients: a neural network reached an accuracy of only 66.7%; the volume receiving 25 Gy(RBE) and the dose of the first course were the best predictors. " + C("36544627", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/24986091/")], tags=[RETRO])

CBS = E("Carotid blowout", "risk factors and prevention after RT for NPC", [
    "31 cases vs matched controls: re-irradiation HR 3.599 (95% CI 1.465-8.839); skull-base osteoradionecrosis and local recurrence far more frequent in cases. " + C("24604752", 1),
    "660 patients, 17 blowouts: independent predictors were skull-base osteoradionecrosis, local recurrence, tumour encasing the carotid and low body mass index. " + C("39373897", 1),
    "49 cases vs 49 controls: osteonecrosis (82.9% vs 51.2%) and an exposed artery (29.3% vs 4.9%) were the main signs. " + C("38869645", 1),
    "After a single course, 31 cases vs 62 matched controls: carotid encasement, hypertension and carotid D0.5cc predicted blowout (area under the curve 0.83). " + C("42103101", 1),
    "Prevention, 28 patients at high risk: protective stent (15) vs carotid occlusion (13); procedure-related stroke 0 vs 15.4%, one bleed in each group, median survival 23.3 vs 15.8 months (p=0.04). " + C("38415115", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/24604752/")], tags=[RETRO])

EBV = E("EBV DNA in finding and grading recurrence", "plasma and nasopharyngeal brush", [
    "Recurrence often gives no plasma signal: only 49.1% of 401 patients with locoregional recurrence had detectable plasma EBV DNA before retreatment; 3-year OS 51.6% if detectable vs 65.9% if not (p=0.01). " + C("31268626", 1),
    "Nasopharyngeal brush vs plasma, 187 patients: sensitivity 95.7% vs 61.4%, specificity 94.0% vs 96.6%, negative predictive value 97.3% vs 80.7%. " + C("41631491", 1),
    "Surveillance, 393 patients, 1746 tests: negative predictive value 97.6-99.3%; positive predictive value in the next 3 months 71.4-100% at 500 copies/mL or more but 16.9-23.1% below. " + C("40179820", 1),
    "Surveillance, 950 patients in remission: recurrence in 6.6% with persistently negative, 10.1% after one positive and 65.8% after two or more positive tests. " + C("39486162", 1),
], read=[("PubMed abstracts, linked in each line", "https://pubmed.ncbi.nlm.nih.gov/31268626/")], tags=[RETRO])

# ================================================================== guideline boxes
SRC_RERT = ("International recommendations on re-irradiation by IMRT for locally recurrent NPC (24 specialists, repeated voting; the grade shown is the share of the panel in agreement). " + C("33571626")
            + " Read at: " + a("https://repository.icr.ac.uk/rest/bitstreams/b8f4009d-2e91-4034-b005-09b5b0909e0d/retrieve", "accepted manuscript, Institute of Cancer Research repository") + ".")
G_RERT = G("after:Reirradiation", "Guideline: International panel on re-irradiation by IMRT 2021", [
    ("Surgery first:", "resection is preferred when a clear margin is likely and the expertise is there; re-irradiate after a positive margin and consider it after a close one."
     + refs(GR("Liu YP 2021 (surgery vs IMRT)", "Endoscopic surgery compared with intensity-modulated radiotherapy in resectable locally recurrent nasopharyngeal carcinoma", "Liu", 2021, pmid=33600761)), "100%; close margin 79%"),
    ("Do not re-irradiate radically:", "when recurrence comes within 6-12 months of the first course; with any late damage of brainstem, cord or chiasm; or with grade 3 or higher damage of temporal lobe, optic nerve, brachial plexus, soft tissue or bone. Bulk alone, dry mouth, hearing loss or hormone deficiency are no bar.", "interval 96%; neural damage 96-100%"),
    ("Work-up:", "MRI with or without CT, full restaging (preferably FDG PET-CT), and retrieval of the first RT plan. Plasma EBV DNA is of limited use for local recurrence.", ""),
    ("Technique:", "IMRT or VMAT; protons or heavy ions may be considered where available.", "96%"),
    ("Volumes:", "CTV = recurrent GTV plus up to 5 mm, edited to anatomy and reduced next to critical organs; PTV = CTV plus 2-3 mm with image guidance; no elective nodal irradiation of a clinically negative neck.", "96-100%"),
    ("Dose:", "60-66 Gy (EQD2); hyperfractionation at 1.1-1.2 Gy twice daily, at least 6 h apart, was favoured by a smaller majority."
     + refs(GR("Tian 2014 (60 vs 68 Gy)", "Effect of total dose and fraction size on survival of patients with locally recurrent nasopharyngeal carcinoma treated with intensity-modulated radiotherapy", "Tian", 2014, pmid=25056602),
            GR("Ng WT 2020 (dose-volume)", "Dose volume effects of re-irradiation for locally recurrent nasopharyngeal carcinoma", "Ng", 2020, pmid=31617636),
            GR("You 2023 (hyperfractionation, published later)", "Hyperfractionation compared with standard fractionation in intensity-modulated radiotherapy for patients with locally advanced recurrent nasopharyngeal carcinoma", "You", 2023, pmid=36842439)), "100%; hyperfractionation 71%"),
    ("Chemotherapy:", "add systemic therapy for rT3-4N0 and for any node-positive recurrence, most often gemcitabine-cisplatin induction followed by concurrent cisplatin; no agreement for rT1-2N0. At that time 52% of the panel would not add immunotherapy."
     + refs(GR("Guan 2016 (weekly cisplatin)", "Long-term outcomes of a phase II randomized controlled trial comparing intensity-modulated radiotherapy with or without weekly cisplatin for the treatment of locally recurrent nasopharyngeal carcinoma", "Guan", 2016, pmid=26879049)), "96%"),
    ("Cumulative dose limits, D0.03cc in EQD2 of both courses, desirable / acceptable:",
     "brainstem 70.2 / 81 Gy; spinal cord 58.5 / 67.5 Gy; optic chiasm 70.2 / 81 Gy; optic nerves 70.2 / 81 Gy (one nerve may exceed this if the patient accepts blindness of that eye); temporal lobe 91 / 105 Gy; carotid artery 125 Gy, no fixed upper limit, but no hot spots in the vessel. Except for the carotid these are 130% and 150% of single-course tolerance. Brainstem, cord, chiasm, the optic nerves as a pair and the recurrent GTV have first priority; the PTV, temporal lobe and a single optic nerve second; the carotid third.", "75-100%; carotid 67%"),
], SRC_RERT)

G_POSTOP = G("after:Reirradiation", "Guideline: International panel on postoperative management 2024", [
    ("Resectability and margins:", "the panel asks for a clearer and broader definition of resectability and for clear margins, preferably by en bloc resection with frozen-section control.", "Delphi consensus"),
    ("Postoperative re-irradiation:", "consider it for positive or close margins; dose usually about 60 Gy; hyperfractionation is promising for lower toxicity."
     + refs(GR("Daloiso 2025 (margins, published later)", "Margins in oncologic nasopharyngeal surgery: a systematic review with meta-analysis", "Daloiso", 2025, pmid=40400377)), "Delphi consensus"),
], "International recommendations on postoperative management for potentially resectable locally recurrent NPC. " + C("39009321")
    + " Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/39009321/", "PubMed abstract") + " only; the votes on each statement are in the full text.")

G_SURG = HTML("after:Reirradiation", "<h4>Surgery for NPC: Chinese consensus and guideline comparison</h4><ul>"
    "<li>Two Chinese associations issued a consensus on surgery through the whole course of NPC, drafted from the literature and voted on by a panel of 1096 specialists; the abstract reports high-to-moderate agreement on indications and approaches but not the statements themselves. " + C("37902657") + " Chinese version: " + C("37339892", 1) + "</li>"
    "<li>A systematic review of 26 guidelines (to November 2025) finds that all advise salvage surgery as standard for resectable residual or recurrent disease; six (NCCN, ESMO-EURACAN, CACA, CSCO, INC, SEOM-TTCC) list re-irradiation as an alternative there, and re-irradiation with or without chemotherapy is the standard for unresectable local recurrence. " + C("42726913", 1) + "</li>"
    '<li class="src">Read at: ' + a("https://pubmed.ncbi.nlm.nih.gov/37902657/", "PubMed abstract (consensus)") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13568505/", "PMC full text (guideline comparison)") + "</li></ul>")

R = "after:Reirradiation"
BOXES = [
    (EARLY, S("after:Overview", "Early-stage NPC: outcome in the IMRT era and what guidelines say", [STAGE1, GUIDE_EARLY],
              intro="Stage groups in these boxes follow the edition used in each paper (Chinese 1992 to AJCC/UICC 8th); for the current one see " + wiki("Head_&_Neck/Nasopharynx/Staging", "Staging") + ".")),
    (EARLY, S("after:ChemoRT_for_Stage_II", "Stage II and T3N0: randomised trials", [TANG, CHEN10, HUANG, LIAO],
              intro="Concurrent cisplatin improved survival when added to two-dimensional RT; with IMRT, a non-inferiority phase III trial in low-risk disease and two small phase II trials found no gain and more toxicity.")),
    (EARLY, S("after:ChemoRT_for_Stage_II", "Stage II and T3N0: meta-analyses and cohorts", [ZENG, METAS_II, COHORTS_II])),
    (EARLY, S("after:Radiotherapy_alone", "IMRT alone for T1-2N0-1", [MIAO, IMRT_ALONE, STAGE1CT])),
    (EARLY, S("after:Radiotherapy_alone", "Primary endoscopic nasopharyngectomy", [PENPG_META, PENPG],
              intro="Surgery instead of RT for stage I rests on very small retrospective series; no randomised trial was found.")),
    (ADV, G_RERT),
    (ADV, G_POSTOP),
    (ADV, G_SURG),
    (ADV, S(R, "Resectable local recurrence: surgery vs re-irradiation", [ENPG, TISLE, SURG_OBS],
            intro="One phase III trial: endoscopic surgery gave better OS than IMRT in limited, resectable recurrence.")),
    (ADV, S(R, "Re-irradiation: randomised trials of dose, fractionation and chemotherapy", [HFX, TIAN14, GUAN16, DWI, LI06, RADP53],
            intro="In randomised comparisons 60 Gy caused less mucosal necrosis than 68 Gy, and small fractions twice daily reduced severe late toxicity and improved OS.")),
    (ADV, S(R, "Local recurrence: meta-analyses", [LEONG, WANGD, METAS_R, IMAGING])),
    (ADV, S(R, "IMRT re-irradiation: outcome, dose and patient selection", [LARGE, DOSE])),
    (ADV, S(R, "Re-irradiation with immunotherapy or targeted drugs", [TORI, TQB, IO_OBS],
            intro="Only single-arm and retrospective data so far; no randomised results were found.")),
    (ADV, S(R, "Carbon ions, protons, stereotactic RT and brachytherapy", [CIRT, PROTON, SBRT, BRACHY])),
    (ADV, S(R, "Residual disease after primary treatment", [YAN90, RESID, TORICAP])),
    (ADV, S(R, "Regional recurrence", [REGIONAL])),
    (ADV, S(R, "Late toxicity after re-irradiation, carotid blowout and EBV DNA", [TOX, CBS, EBV])),
]

NAMES = {
    EARLY: ["Low-risk NPC trial NCT02633202 (IMRT alone vs chemoradiotherapy, with 5-year update)", "Chinese stage II trial, 10-year results", "two randomised phase II trials of IMRT with or without cisplatin", "meta-analyses of chemoradiotherapy in stage II/T3N0", "primary endoscopic nasopharyngectomy"],
    ADV: ["hyperfractionated re-irradiation trial NCT02456506", "endoscopic surgery vs IMRT for recurrence", "adjuvant tislelizumab after salvage surgery", "DWI dose painting", "international recommendations on re-irradiation 2021 and postoperative management 2024", "carbon-ion re-irradiation", "residual disease and regional recurrence"],
}
UNREADABLE = [
    "ASCO page of the updated low-risk trial abstract (asco.org/abstracts-presentations/239473): the site returned an error; the 5-year figures were read in The ASCO Post of 10 September 2024 (ASCO Breakthrough abstract 142).",
    "International recommendations on postoperative management 2024 (PMID 39009321): only the abstract; the HAL repository page was behind a bot check, not tried further, so votes per statement are missing.",
    "Chinese surgical consensus (Rhinology 2024, PMID 37902657; Chinese version PMID 37339892): only the abstract, which does not list the statements.",
    "Lancet 2023 (hyperfractionation) and Lancet Oncol 2021 (surgery vs IMRT): abstracts only, and for 2021 also The ASCO Post.",
    "ClinicalTrials.gov page of NCT04143984: behind a browser check, so its current status is not known.",
]
NO_RESULTS = [
    "NCT04143984 (Shanghai, randomised phase II, carbon ions 63 Gy(RBE) in 21 fractions with or without camrelizumab, 146 patients planned): protocol published 2024 (PMID 38205914), no results found.",
    "NCT07332247 (Sun Yat-sen University, randomised phase II, 94 patients planned: PD-1 inhibitor plus chemotherapy, then immediate vs selective re-irradiation for locally advanced recurrence): enrolling, read at ctv.veeva.com.",
    "Phase I/II carbon-ion trials of Kong L (PMID 27162535 and 28007028: carbon ions alone; carbon ions plus cisplatin): only the design papers were found.",
]
ERRORS = [
    (EARLY, "Chinese Stage II Trial (Chen QY 2011): the page gives 5-year PFS as 88% vs 79%; the abstract says 87.9% vs 77.8% (so 78%). The other figures agree.", "https://pubmed.ncbi.nlm.nih.gov/22056739/"),
]
EXCLUDED = {
    "35381763": "retracted (robotic SBRT for recurrent NPC; retraction notice PMID 37470629)",
    "36683266": "meta-analysis of proton/carbon toxicity in PRIMARY NPC: belongs to npc_d_rt",
    "38026072": "systematic review of brachytherapy boost in primary NPC: belongs to npc_d_rt",
    "31790913": "nomogram from the Chen stage II trial: no new trial result",
    "29501366": "nedaplatin vs cisplatin, stage II-IVB: npc_a_concurrent",
    "34928359": "5-year report of the nedaplatin trial: npc_a_concurrent",
    "34926289": "meta-analysis of sequencing, stage II-IVA: npc_b_sequence",
    "25966558": "Chinese PET/CT meta-analysis (2015); newer ones of 2016, 2019 and 2024 are given",
    "40445072": "skull-base osteoradionecrosis meta-analysis: left to npc_g_toxicity",
    "36404655": "Markov cost-effectiveness model, not trial data",
    "33255751": "narrative review with COVID-19 advice",
    "32596489": "COVID-19 surgical advice",
    "27738820": "hyperfractionated IMRT in 10 patients vs historical controls, superseded by the phase III trial",
    "25793245": "German comment on the Tian 2014 trial, not a separate trial",
}
