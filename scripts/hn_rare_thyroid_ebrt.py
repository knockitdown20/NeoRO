"""Rare head and neck: differentiated and poorly differentiated thyroid cancer (pages Thyroid/Papillary_and_follicular and
Thyroid/Hurthle_cell). External beam radiotherapy, stereotactic and palliative radiotherapy, iodine-125 seeds, extent of surgery,
systemic therapy and guidelines. Radioiodine, TSH and follow-up on the papillary/follicular page are in another module.
Read at the sources given in each entry, 26 December 2026. Citations (CIT) were copied from the PubMed records."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_rare_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

P = "Thyroid/Papillary_and_follicular"
H = "Thyroid/Hurthle_cell"

CIT = {   # pmid: (first author, year, authors, title, journal reference, doi), copied from the PubMed record
    '19322503': ('Biermann', 2009, 'Biermann M, Pixberg M, Riemann B, et al', 'Clinical outcomes of adjuvant external-beam radiotherapy for differentiated thyroid cancer - results after 874 patient-years of follow-up in the MSDS-trial', 'Nuklearmedizin 2009;48(3):89-98', '10.3413/nukmed-0221'),
    '26335228': ('Fussey', 2016, 'Fussey JM, Crunkhorn R, Tedla M, et al', 'External beam radiotherapy in differentiated thyroid carcinoma: A systematic review', 'Head Neck 2016;38 Suppl 1:E2297-2305', '10.1002/hed.24218'),
    '32129545': ('Jacomina', 2020, 'Jacomina LE, Jacinto JKM, Co LBA, et al', 'The Role of postoperative external beam radiotherapy for differentiated thyroid carcinoma: A Systematic review and meta-analysis', 'Head Neck 2020;42(8):2181-2193', '10.1002/hed.26133'),
    '33722108': ('Dicuonzo', 2021, 'Dicuonzo S, Pedretti S, Mangoni M, et al', 'Adjuvant radiotherapy and radioiodine treatment for locally advanced differentiated thyroid cancer: systematic review and meta-analysis', 'Tumori 2021;107(6):489-497', '10.1177/0300891621996817'),
    '41016492': ('Beddok', 2026, 'Beddok A, Morvan JB, Boudin L, et al', 'The Role of External Beam Radiation Therapy in Thyroid Cancer Management: A Scoping Review', 'Int J Radiat Oncol Biol Phys 2026;124(1):70-91', '10.1016/j.ijrobp.2025.09.050'),
    '34004228': ('Sit', 2021, 'Sit D, Koh WX, Shokoohi A, et al', 'External Beam Radiation Therapy in pT4 Well-Differentiated Thyroid Cancer: A Population-Based Study of 405 Patients', 'Int J Radiat Oncol Biol Phys 2021;111(2):468-478', '10.1016/j.ijrobp.2021.05.006'),
    '31248183': ('Servagi Vernat', 2019, 'Servagi Vernat S, Khalifa J, Sun XS, et al', '10-Year Locoregional Control with Postoperative External Beam Radiotherapy in Patients with Locally Advanced High-Risk Non-Anaplastic Thyroid Carcinoma De Novo or at Relapse, a Propensity Score Analysis', 'Cancers (Basel) 2019;11(6)', '10.3390/cancers11060849'),
    '28446057': ('Yang', 2017, 'Yang Z, Flores J, Katz S, et al', 'Comparison of Survival Outcomes Following Postsurgical Radioactive Iodine Versus External Beam Radiation in Stage IV Differentiated Thyroid Carcinoma', 'Thyroid 2017;27(7):944-952', '10.1089/thy.2016.0650'),
    '30620424': ('Megwalu', 2019, 'Megwalu UC, Orloff LA, Ma Y', 'Adjuvant external beam radiotherapy for locally invasive papillary thyroid cancer', 'Head Neck 2019;41(6):1719-1724', '10.1002/hed.25639'),
    '37117278': ('Zhou', 2023, 'Zhou J, Wu C, Fan S, et al', 'Prognostic value of adjuvant external beam radiotherapy for papillary thyroid cancer based on competitive risk model and propensity score matching', 'Sci Rep 2023;13(1):6925', '10.1038/s41598-023-34269-7'),
    '39838779': ('Toraih', 2025, 'Toraih EA, Jishu JA, Hussein MH, et al', 'Prognostic Indicators and Comparative Treatment Outcomes in High-Risk Thyroid Cancer with Laryngotracheal Invasion', 'Endocrinol Metab (Seoul) 2025;40(2):201-215', '10.3803/EnM.2024.2033'),
    '36535908': ('Ryu', 2023, 'Ryu H, Wu HG, Lee KE, et al', 'Effect of postoperative radiotherapy for patients with differentiated thyroid cancer', 'Clin Endocrinol (Oxf) 2023;98(6):803-812', '10.1111/cen.14865'),
    '36600104': ('Kawamoto', 2023, 'Kawamoto T, Shikama N, Fukumori T, et al', 'Propensity score matching analysis of adjuvant external-beam radiotherapy for the treatment of papillary thyroid carcinoma with other organ invasions', 'Endocrine 2023;80(3):589-599', '10.1007/s12020-023-03300-2'),
    '29098272': ('Tam', 2017, 'Tam S, Amit M, Boonsripitayanon M, et al', 'Adjuvant External Beam Radiotherapy in Locally Advanced Differentiated Thyroid Cancer', 'JAMA Otolaryngol Head Neck Surg 2017;143(12):1244-1251', '10.1001/jamaoto.2017.2077'),
    '40408021': ('Jonker', 2025, 'Jonker PKC, Koetje JH, Turchini J, et al', 'Adjuvant External Beam Radiotherapy Reduces Local Recurrence in Poorly Differentiated Thyroid Cancer : A Multicenter Retrospective Cohort Study Describing Outcomes in the Treatment of Resectable Poorly Differentiated Thyroid Cancer', 'Ann Surg Oncol 2025;32(9):6752-6764', '10.1245/s10434-025-17434-2'),
    '40662300': ('Laskar', 2025, 'Laskar SG, Mohanty S, Sinha S, et al', 'Adjuvant External Beam Radiotherapy in Differentiated Thyroid Cancers: An Audit of Clinical Practice, Adapting to New Evidence', 'Head Neck 2025;47(12):3285-3293', '10.1002/hed.28222'),
    '26716601': ('Kiess', 2016, 'Kiess AP, Agrawal N, Brierley JD, et al', 'External-beam radiotherapy for differentiated thyroid cancer locoregional control: A statement of the American Head and Neck Society', 'Head Neck 2016;38(4):493-498', '10.1002/hed.24357'),
    '34293201': ('Romesser', 2021, 'Romesser PB, Sherman EJ, Whiting K, et al', 'Intensity-modulated radiation therapy and doxorubicin in thyroid cancer: A prospective phase 2 trial', 'Cancer 2021;127(22):4161-4170', '10.1002/cncr.33804'),
    '40504742': ('Choi', 2025, 'Choi J, Sherman E, Dee EC, et al', 'Long-Term Results of External Beam Radiation Therapy with or Without Concurrent Chemotherapy in Differentiated Thyroid Cancer', 'Thyroid 2025;35(6):633-641', '10.1089/thy.2025.0052'),
    '30105947': ('Beckham', 2018, 'Beckham TH, Romesser PB, Groen AH, et al', 'Intensity-Modulated Radiation Therapy With or Without Concurrent Chemotherapy in Nonanaplastic Thyroid Cancer with Unresectable or Gross Residual Disease', 'Thyroid 2018;28(9):1180-1189', '10.1089/thy.2018.0214'),
    '24961938': ('Romesser', 2014, 'Romesser PB, Sherman EJ, Shaha AR, et al', 'External beam radiotherapy with or without concurrent chemotherapy in advanced or recurrent non-anaplastic non-medullary thyroid cancer', 'J Surg Oncol 2014;110(4):375-382', '10.1002/jso.23656'),
    '19095376': ('Schwartz', 2009, 'Schwartz DL, Lobo MJ, Ang KK, et al', 'Postoperative external beam radiotherapy for differentiated thyroid cancer: outcomes and morbidity with conformal treatment', 'Int J Radiat Oncol Biol Phys 2009;74(4):1083-1091', '10.1016/j.ijrobp.2008.09.023'),
    '34981752': ('Groen', 2022, 'Groen AH, van Dijk D, Sluiter W, et al', 'Postoperative external beam radiotherapy for locoregional control in iodine refractory differentiated thyroid cancer', 'Eur Thyroid J 2022;11(1)', '10.1530/ETJ-21-0033'),
    '29525412': ('Rooney', 2018, 'Rooney KP, Miah AB, Bhide SA, et al', 'Intensity modulated radiotherapy in locally advanced thyroid cancer: Outcomes of a sequential phase I dose-escalation study', 'Radiother Oncol 2018;127(1):43-48', '10.1016/j.radonc.2018.02.002'),
    '27020481': ('Shugard', 2016, 'Shugard E, Chen J, Quivey JM, et al', 'Does radiation dose matter in thyroid cancer?: Patterns of local-regional failure in recurrent and metastatic well-differentiated thyroid cancers treated with dose-painted intensity-modulated radiation therapy', 'J Med Imaging Radiat Oncol 2016;60(4):560-567', '10.1111/1754-9485.12452'),
    '28680291': ('Vulpe', 2017, 'Vulpe H, Kwan JYY, McNiven A, et al', 'Patterns of failure in anaplastic and differentiated thyroid carcinoma treated with intensity-modulated radiotherapy', 'Curr Oncol 2017;24(3):e226-e232', '10.3747/co.24.3551'),
    '20687967': ('Kim', 2010, 'Kim TH, Chung KW, Lee YJ, et al', 'The effect of external beam radiotherapy volume on locoregional control in patients with locoregionally advanced or recurrent nonanaplastic thyroid cancer', 'Radiat Oncol 2010;5:69', '10.1186/1748-717X-5-69'),
    '18579244': ('Azrif', 2008, 'Azrif M, Slevin NJ, Sykes AJ, et al', 'Patterns of relapse following radiotherapy for differentiated thyroid cancer: implication for target volume delineation', 'Radiother Oncol 2008;89(1):105-113', '10.1016/j.radonc.2008.05.023'),
    '34285957': ('Yu', 2021, 'Yu NY, Khurana A, Ma DJ, et al', 'Initial Experience with Proton Beam Therapy for Differentiated Thyroid Cancer', 'Int J Part Ther 2021;8(1):311-318', '10.14338/IJPT-D-20-00053'),
    '39098367': ('Ciccone', 2024, 'Ciccone LP, Franzetti J, Bonora M, et al', 'Charged particle radiotherapy for thyroid cancer. A systematic review', 'Crit Rev Oncol Hematol 2024;202:104463', '10.1016/j.critrevonc.2024.104463'),
    '9445196': ('Tsang', 1998, 'Tsang RW, Brierley JD, Simpson WJ, et al', 'The effects of surgery, radioiodine, and external radiation therapy on the clinical outcome of patients with differentiated thyroid carcinoma', 'Cancer 1998;82(2):375-388', None),
    '39840437': ('van den End', 2025, 'van den End JW, Jager EC, Verbeek HHG, et al', 'Toxicity and Quality of Life After Locoregional Radiotherapy in Patients With Thyroid Cancer', 'Head Neck 2025;47(6):1653-1664', '10.1002/hed.28076'),
    '39662038': ('Dudzinski', 2024, 'Dudzinski SO, Cabanillas ME, Hamidi S, et al', 'Definitive Radiotherapy for Oligometastatic and Oligoprogressive Thyroid Cancer: A Potential Strategy for Systemic Therapy Deferral', 'J Natl Compr Canc Netw 2024;23(1)', '10.6004/jnccn.2024.7072'),
    '35394605': ('Lancellotta', 2022, 'Lancellotta V, Fanetti G, Monari F, et al', 'Stereotactic radiotherapy (SRT) for differentiated thyroid cancer (DTC) oligometastases: an AIRO (Italian association of radiotherapy and clinical oncology) systematic review', 'Radiol Med 2022;127(6):681-689', '10.1007/s11547-022-01489-2'),
    '32059183': ('Boyce-Fappiano', 2020, 'Boyce-Fappiano D, Gjyshi O, Pezzi TA, et al', 'Spine stereotactic radiosurgery for metastatic thyroid cancer: a single-institution experience', 'J Neurosurg Spine 2020;32(6):941-949', '10.3171/2019.12.SPINE191269'),
    '27334245': ('Bernstein', 2016, 'Bernstein MB, Chang EL, Amini B, et al', 'Spine Stereotactic Radiosurgery for Patients with Metastatic Thyroid Cancer: Secondary Analysis of Phase I/II Trials', 'Thyroid 2016;26(9):1269-1275', '10.1089/thy.2016.0046'),
    '43180977': ('Punukollu', 2026, 'Punukollu A, Shah S, Mendieta CD, et al', 'Safety and efficacy of stereotactic radiosurgery in treatment of spinal metastasis from thyroid carcinoma: a systematic review and meta-analysis', 'Clin Transl Oncol 2026', '10.1007/s12094-026-04642-9'),
    '41896393': ('Izhar', 2026, 'Izhar M, Hori YS, Ahmad Z, et al', 'Treatment outcomes of stereotactic radiosurgery for thyroid cancer spine metastases-systematic review', 'Neurosurg Rev 2026;49(1)', '10.1007/s10143-026-04257-2'),
    '31423531': ('Ishigaki', 2019, 'Ishigaki T, Uruno T, Sugino K, et al', 'Stereotactic radiotherapy using the CyberKnife is effective for local control of bone metastases from differentiated thyroid cancer', 'J Radiat Res 2019;60(6):831-836', '10.1093/jrr/rrz056'),
    '41868579': ('Faulkner', 2026, 'Faulkner C, Mesci A, Alfadli F, et al', 'Radiotherapy for the management of bone metastases in differentiated thyroid cancer', 'Clin Transl Radiat Oncol 2026;58:101139', '10.1016/j.ctro.2026.101139'),
    '42876475': ('Gui', 2026, 'Gui B, Sekar J, Locke M, et al', 'Local control after stereotactic radiation for thyroid cancer: a histology risk-stratified analysis', 'Front Oncol 2026;16:1898567', '10.3389/fonc.2026.1898567'),
    '33978475': ('Bunevicius', 2021, 'Bunevicius A, Fribance S, Pikis S, et al', 'Stereotactic Radiosurgery for Differentiated Thyroid Cancer Brain Metastases: An International, Multicenter Study', 'Thyroid 2021;31(8):1244-1252', '10.1089/thy.2020.0947'),
    '35229625': ('Blomain', 2022, 'Blomain E, Berta S, Hug N, et al', 'Radiotherapy for Brain Metastases from Thyroid Cancer: An Institutional and National Retrospective Cohort Study', 'Thyroid 2022;32(7):781-788', '10.1089/thy.2021.0628'),
    '41416947': ('Kampel', 2026, 'Kampel L, Edalati S, Yosefof E, et al', 'Brain Metastases From Differentiated Thyroid Cancer in the Era of Targeted Therapies: A Multi-Center Retrospective Cohort', 'Head Neck 2026;48(5):1332-1339', '10.1002/hed.70139'),
    '43040188': ('Pan', 2026, 'Pan XH, Ma LB, Han HT, et al', 'Efficacy of iodine-125 seed implantation for differentiated thyroid cancer: a time-stratified systematic review and meta-analysis of comparative and single-arm studies', 'Endocrine 2026;91(1)', '10.1007/s12020-026-04858-3'),
    '41780125': ('Salim', 2026, 'Salim HA, Learned K, Zafereo M, et al', 'Whole-Brain Radiation Therapy for Brain Metastases due to Thyroid Cancer: A Systematic Review and Meta-Analysis', 'Clin Oncol (R Coll Radiol) 2026;52:104049', '10.1016/j.clon.2026.104049'),
    '43062043': ('Medas', 2026, 'Medas F, Canu GL, Cappellacci F, et al', 'Prophylactic central neck dissection in clinically node-negative, low- to intermediate-risk papillary thyroid carcinoma: a meta-analysis and trial sequential analysis of randomized controlled trials', 'Br J Surg 2026;113(11)', '10.1093/bjs/znag168'),
    '42971900': ('Finn', 2027, 'Finn CB, Cher BAY, Druar NM, et al', 'Recurrence and surveillance intensity after prophylactic central neck dissection for papillary thyroid carcinoma: Long-term follow-up of a randomized trial', 'Surgery 2027;201:110598', '10.1016/j.surg.2026.110598'),
    '39983243': ('Papini', 2025, 'Papini P, Rossi L, Matrone A, et al', 'Prophylactic central neck dissection in clinically node-negative papillary thyroid carcinoma: 10-year impact on surgical and oncologic outcomes', 'Surgery 2025;181:109258', '10.1016/j.surg.2025.109258'),
    '33759836': ('Sippel', 2020, 'Sippel RS, Robbins SE, Poehls JL, et al', 'A Randomized Controlled Clinical Trial: No Clear Benefit to Prophylactic Central Neck Dissection in Patients With Clinically Node Negative Papillary Thyroid Cancer', 'Ann Surg 2020;272(3):496-503', '10.1097/SLA.0000000000004345'),
    '31664515': ('Kim', 2020, 'Kim BY, Choi N, Kim SW, et al', 'Randomized trial of prophylactic ipsilateral central lymph node dissection in patients with clinically node negative papillary thyroid microcarcinoma', 'Eur Arch Otorhinolaryngol 2020;277(2):569-576', '10.1007/s00405-019-05702-3'),
    '37118818': ('Hartl', 2023, 'Hartl D, Godbert Y, Carrat X, et al', 'ESTIMation of the ABiLity of prophylactic central compartment neck dissection to modify outcomes in low-risk differentiated thyroid cancer: a prospective randomized trial', 'Trials 2023;24(1):298', '10.1186/s13063-023-07294-0'),
    '34708877': ('Alsubaie', 2022, 'Alsubaie KM, Alsubaie HM, Alzahrani FR, et al', 'Prophylactic Central Neck Dissection for Clinically Node-Negative Papillary Thyroid Carcinoma', 'Laryngoscope 2022;132(6):1320-1328', '10.1002/lary.29912'),
    '40891682': ('Wong', 2025, 'Wong RSH, Sri Ram TM, Xia Y, et al', 'Lobectomy Versus Total Thyroidectomy Across 2015 American Thyroid Association Low-to-Intermediate-Risk Papillary Thyroid Carcinoma', 'Otolaryngol Head Neck Surg 2025;173(5):1099-1110', '10.1002/ohn.70009'),
    '32028431': ('Zhang', 2020, 'Zhang C, Li Y, Li J, et al', 'Total thyroidectomy versus lobectomy for papillary thyroid cancer: A systematic review and meta-analysis', 'Medicine (Baltimore) 2020;99(6):e19073', '10.1097/MD.0000000000019073'),
    '38967517': ('Cao', 2024, 'Cao M, Yu T, Miao X, et al', 'The preferred surgical choice for intermediate-risk papillary thyroid cancer: total thyroidectomy or lobectomy? A systematic review and meta-analysis', 'Int J Surg 2024;110(8):5087-5100', '10.1097/JS9.0000000000001556'),
    '40557546': ('Li', 2025, 'Li X, Gui Z, Xu C, et al', 'Comparison of total thyroidectomy and lobectomy for intermediate-risk papillary thyroid carcinoma with lateral lymph node metastasis: a systematic review and meta-analysis', 'Int J Surg 2025;111(9):6343-6350', '10.1097/JS9.0000000000002673'),
    '36205563': ('Lee', 2022, 'Lee EK, Moon JH, Hwangbo Y, et al', 'Progression of Low-Risk Papillary Thyroid Microcarcinoma During Active Surveillance: Interim Analysis of a Multicenter Prospective Cohort Study of Active Surveillance on Papillary Thyroid Microcarcinoma in Korea', 'Thyroid 2022;32(11):1328-1336', '10.1089/thy.2021.0614'),
    '42825257': ('Molinaro', 2026, 'Molinaro E, Ghirri A, Prete A, et al', 'Active surveillance for a small low-risk papillary thyroid cancer: a 10-year prospective, observational study in an Italian tertiary care centre', 'BMJ Oncol 2026;5(2):e001154', '10.1136/bmjonc-2026-001154'),
    '39668225': ('Nguyen', 2025, 'Nguyen VC, Song CM, Ji YB, et al', 'Outcomes and effectiveness of active surveillance for low-risk papillary thyroid carcinoma: a systematic review and meta-analysis', 'Eur Arch Otorhinolaryngol 2025;282(5):2239-2252', '10.1007/s00405-024-09141-7'),
    '41816978': ('Sawka', 2026, 'Sawka AM, Ghai S, Rotstein L, et al', 'Patient-Reported Outcomes Three Years After Deciding on Surgery or Active Surveillance for Small, Low-Risk Papillary Thyroid Cancer: Results of a Prospective Cohort Study', 'Thyroid 2026;36(4):385-396', '10.1177/10507256251408857'),
    '40113470': ('Chen', 2025, 'Chen Y, Li J, Zhao S, et al', 'Ultrasound-Guided Thermal Ablation vs Surgery in T1N0M0 Papillary Thyroid Carcinoma: A Systematic Review and Meta-analysis', 'Acad Radiol 2025;32(6):3291-3303', '10.1016/j.acra.2025.02.048'),
    '42644737': ('Şahin', 2026, 'Şahin M, Elhan AH, Mauri G', 'Image-Guided Thyroid Ablation versus Surgery for T1N0M0 Papillary Thyroid Carcinoma: A Consensus-Aligned Systematic Review and Meta-Analysis', 'Balkan Med J 2026;43(10):546-553', '10.4274/balkanmedj.galenos.2026.2026-3-104'),
    '42834747': ('Ha', 2026, 'Ha EJ, Lee MK, Lee JH, et al', 'Radiofrequency Ablation for Papillary Thyroid Carcinoma versus Surgery and Other Thermal Ablation Techniques: A Systematic Review and Meta-Analysis of Outcomes', 'Endocrinol Metab (Seoul) 2026', '10.3803/EnM.2026.2976'),
    '39212950': ('Lee', 2024, 'Lee JY, Na DG, Sim JS, et al', 'A Prospective Clinical Trial of Radiofrequency Ablation in Patients with Low-Risk Unifocal Papillary Thyroid Microcarcinoma Favoring Active Surveillance Over Surgery', 'Thyroid 2024;34(9):1126-1136', '10.1089/thy.2024.0098'),
    '41376351': ('Feng', 2025, 'Feng Y, Sang L, Guo J, et al', 'Comparative efficacy and safety of thermal ablation versus surgery in thyroid cancer: umbrella review of meta-analyses of observational cohort studies', 'Int J Surg 2025', '10.1097/JS9.0000000000004411'),
    '24768112': ('Brose', 2014, 'Brose MS, Nutting CM, Jarzab B, et al', 'Sorafenib in radioactive iodine-refractory, locally advanced or metastatic differentiated thyroid cancer: a randomised, double-blind, phase 3 trial', 'Lancet 2014;384(9940):319-328', '10.1016/S0140-6736(14)60421-9'),
    '25671254': ('Schlumberger', 2015, 'Schlumberger M, Tahara M, Wirth LJ, et al', 'Lenvatinib versus placebo in radioiodine-refractory thyroid cancer', 'N Engl J Med 2015;372(7):621-630', '10.1056/NEJMoa1406470'),
    '29752332': ('Gianoukakis', 2018, 'Gianoukakis AG, Dutcus CE, Batty N, et al', 'Prolonged duration of response in lenvatinib responders with thyroid cancer', 'Endocr Relat Cancer 2018;25(6):699-704', '10.1530/ERC-18-0049'),
    '28613956': ('Brose', 2017, 'Brose MS, Worden FP, Newbold KL, et al', 'Effect of Age on the Efficacy and Safety of Lenvatinib in Radioiodine-Refractory Differentiated Thyroid Cancer in the Phase III SELECT Trial', 'J Clin Oncol 2017;35(23):2692-2699', '10.1200/JCO.2016.71.6472'),
    '33611104': ('Tahara', 2021, 'Tahara M, Kiyota N, Hoff AO, et al', 'Impact of lung metastases on overall survival in the phase 3 SELECT study of lenvatinib in patients with radioiodine-refractory differentiated thyroid cancer', 'Eur J Cancer 2021;147:51-57', '10.1016/j.ejca.2020.12.032'),
    '34664662': ('Brose', 2022, 'Brose MS, Panaseykin Y, Konda B, et al', 'A Randomized Study of Lenvatinib 18 mg vs 24 mg in Patients With Radioiodine-Refractory Differentiated Thyroid Cancer', 'J Clin Endocrinol Metab 2022;107(3):776-787', '10.1210/clinem/dgab731'),
    '34326132': ('Zheng', 2021, 'Zheng X, Xu Z, Ji Q, et al', 'A Randomized, Phase III Study of Lenvatinib in Chinese Patients with Radioiodine-Refractory Differentiated Thyroid Cancer', 'Clin Cancer Res 2021;27(20):5502-5509', '10.1158/1078-0432.CCR-21-0761'),
    '34237250': ('Brose', 2021, 'Brose MS, Robinson B, Sherman SI, et al', 'Cabozantinib for radioiodine-refractory differentiated thyroid cancer (COSMIC-311): a randomised, double-blind, placebo-controlled, phase 3 trial', 'Lancet Oncol 2021;22(8):1126-1138', '10.1016/S1470-2045(21)00332-6'),
    '36259380': ('Brose', 2022, 'Brose MS, Robinson BG, Sherman SI, et al', 'Cabozantinib for previously treated radioiodine-refractory differentiated thyroid cancer: Updated results from the phase 3 COSMIC-311 trial', 'Cancer 2022;128(24):4203-4212', '10.1002/cncr.34493'),
    '38062732': ('Capdevila', 2024, 'Capdevila J, Krajewska J, Hernando J, et al', 'Increased Progression-Free Survival with Cabozantinib Versus Placebo in Patients with Radioiodine-Refractory Differentiated Thyroid Cancer Irrespective of Prior Vascular Endothelial Growth Factor Receptor-Targeted Therapy and Tumor Histology: A Subgroup Analysis of the COSMIC-311 Study', 'Thyroid 2024;34(3):347-359', '10.1089/thy.2023.0463'),
    '42442381': ('Gao', 2026, 'Gao M, Park YJ, Lin CC, et al', 'Efficacy and safety of dabrafenib plus trametinib in adults with differentiated thyroid cancer: a randomised, double-blind, placebo-controlled, phase 3 trial', 'Lancet Oncol 2026;27(8):994-1003', '10.1016/S1470-2045(26)00133-6'),
    '35658604': ('Busaidy', 2022, 'Busaidy NL, Konda B, Wei L, et al', 'Dabrafenib Versus Dabrafenib + Trametinib in BRAF-Mutated Radioactive Iodine Refractory Differentiated Thyroid Cancer: Results of a Randomized, Phase 2, Open-Label Multicenter Trial', 'Thyroid 2022;32(10):1184-1192', '10.1089/thy.2022.0115'),
    '27460442': ('Brose', 2016, 'Brose MS, Cabanillas ME, Cohen EE, et al', 'Vemurafenib in patients with BRAF(V600E)-positive metastatic or unresectable papillary thyroid cancer refractory to radioactive iodine: a non-randomised, multicentre, open-label, phase 2 trial', 'Lancet Oncol 2016;17(9):1272-1282', '10.1016/S1470-2045(16)30166-8'),
    '34913959': ('Lin', 2022, 'Lin Y, Qin S, Li Z, et al', 'Apatinib vs Placebo in Patients With Locally Advanced or Metastatic, Radioactive Iodine-Refractory Differentiated Thyroid Cancer: The REALITY Randomized Clinical Trial', 'JAMA Oncol 2022;8(2):242-250', '10.1001/jamaoncol.2021.6268'),
    '37184934': ('Lin', 2023, 'Lin Y, Qin S, Yang H, et al', 'Multicenter Randomized Double-Blind Phase III Trial of Donafenib in Progressive Radioactive Iodine-Refractory Differentiated Thyroid Cancer', 'Clin Cancer Res 2023;29(15):2791-2799', '10.1158/1078-0432.CCR-22-3613'),
    '32907500': ('Lin', 2021, 'Lin YS, Yang H, Ding Y, et al', 'Donafenib in Progressive Locally Advanced or Metastatic Radioactive Iodine-Refractory Differentiated Thyroid Cancer: Results of a Randomized, Multicenter Phase II Trial', 'Thyroid 2021;31(4):607-615', '10.1089/thy.2020.0235'),
    '37594724': ('Chi', 2023, 'Chi Y, Zheng X, Zhang Y, et al', 'Anlotinib in Locally Advanced or Metastatic Radioiodine-Refractory Differentiated Thyroid Carcinoma: A Randomized, Double-Blind, Multicenter Phase II Trial', 'Clin Cancer Res 2023;29(20):4047-4056', '10.1158/1078-0432.CCR-22-3406'),
    '38828895': ('Brose', 2024, 'Brose MS, Capdevila J, Elisei R, et al', 'Vandetanib in locally advanced or metastatic differentiated thyroid cancer refractory to radioiodine therapy', 'Endocr Relat Cancer 2024;31(8)', '10.1530/ERC-23-0354'),
    '22898678': ('Leboulleux', 2012, 'Leboulleux S, Bastholt L, Krause T, et al', 'Vandetanib in locally advanced or metastatic differentiated thyroid cancer: a randomised, double-blind, phase 2 trial', 'Lancet Oncol 2012;13(9):897-905', '10.1016/S1470-2045(12)70335-2'),
    '39015176': ('Leboulleux', 2024, 'Leboulleux S, Kapiteijn E, Litière S, et al', 'Safety and efficacy of nintedanib as second-line therapy for patients with differentiated or medullary thyroid cancer progressing after first-line therapy. A randomized phase II study of the EORTC Endocrine Task Force (protocol 1209-EnTF)', 'Front Endocrinol (Lausanne) 2024;15:1403687', '10.3389/fendo.2024.1403687'),
    '41836236': ('Wang', 2026, 'Wang P, Li L, Liu Y, et al', 'A Bayesian network meta-analysis: evaluating the efficacy and safety of targeted therapies in metastatic or advanced radioiodine-refractory differentiated thyroid cancer', 'Front Oncol 2026;16:1720670', '10.3389/fonc.2026.1720670'),
    '36091770': ('Ji', 2022, 'Ji X, Liang W, Lv G, et al', 'Efficacy and safety of targeted therapeutics for patients with radioiodine-refractory differentiated thyroid cancer: Systematic review and network meta-analysis', 'Front Pharmacol 2022;13:933648', '10.3389/fphar.2022.933648'),
    '38970485': ('Jing', 2024, 'Jing R, Wu N, Wu Y, et al', 'Efficacy and Safety of Multikinase Inhibitors for Patients With Refractory Thyroid Cancer: Systematic Review and Network Meta-Analysis', 'J Clin Endocrinol Metab 2024;109(10):2658-2672', '10.1210/clinem/dgae454'),
    '38608050': ('Zhao', 2024, 'Zhao M, Li R, Song Z, et al', 'Efficacy and safety of tyrosine kinase inhibitors for advanced metastatic thyroid cancer: A systematic review and network meta-analysis of randomized controlled trials', 'Medicine (Baltimore) 2024;103(15):e37655', '10.1097/MD.0000000000037655'),
    '39292866': ('Zhang', 2025, 'Zhang Y, Zhang X, Lin L, et al', 'Efficacy and Safety of Targeted Therapy for Radioiodine-Refractory Differentiated Thyroid Cancer', 'J Clin Endocrinol Metab 2025;110(3):873-886', '10.1210/clinem/dgae617'),
    '42730470': ('Roy', 2026, 'Roy P, Banik D, Chowdhury F, et al', 'Magnitude of Survival Benefit Associated With Tyrosine Kinase Inhibitors in Advanced Thyroid Carcinoma: A Systematic Review and Meta-Analysis Incorporating Updated Long-Term Evidence From SELECT (Lenvatinib) and COSMIC-311 (Cabozantinib) Trials', 'World J Oncol 2026;17(5):599-613', '10.14740/wjon2842'),
    '31931920': ('Fleeman', 2020, 'Fleeman N, Houten R, Bagust A, et al', 'Lenvatinib and sorafenib for differentiated thyroid cancer after radioactive iodine: a systematic review and economic evaluation', 'Health Technol Assess 2020;24(2):1-180', '10.3310/hta24020'),
    '35909569': ('Zhu', 2022, 'Zhu Y, Liu K, Wang K, et al', 'Vascular Endothelial Growth Factor Receptor Inhibitors in Chinese Patients With Advanced Radioactive Iodine-Refractory Differentiated Thyroid Cancer: A Network Meta-Analysis and Cost-Effectiveness Analysis', 'Front Endocrinol (Lausanne) 2022;13:909333', '10.3389/fendo.2022.909333'),
    '39094065': ('Wirth', 2024, 'Wirth LJ, Brose MS, Subbiah V, et al', 'Durability of Response With Selpercatinib in Patients With RET-Activated Thyroid Cancer: Long-Term Safety and Efficacy From LIBRETTO-001', 'J Clin Oncol 2024;42(27):3187-3195', '10.1200/JCO.23.02503'),
    '38009200': ('Subbiah', 2024, 'Subbiah V, Hu MI, Mansfield AS, et al', 'Pralsetinib in Patients with Advanced/Metastatic Rearranged During Transfection (RET)-Altered Thyroid Cancer: Updated Efficacy and Safety Data from the ARROW Study', 'Thyroid 2024;34(1):26-40', '10.1089/thy.2023.0363'),
    '42454511': ('Waguespack', 2026, 'Waguespack SG, Brose MS, Lin JJ, et al', 'Larotrectinib in TRK fusion differentiated thyroid carcinoma: updated trial data', 'Endocr Relat Cancer 2026;33(8)', '10.1530/ERC-25-0531'),
    '41021893': ('Singareddy', 2026, 'Singareddy CTR, Bal C, Satapathy S, et al', 'Radioiodine Plus Low-Dose Lenvatinib in Radioiodine-Sensitive High-Volume Metastatic Differentiated Thyroid Cancer: A Pilot Study', 'Clin Nucl Med 2026;51(1):e11-e18', '10.1097/RLU.0000000000006146'),
    '37074727': ('Leboulleux', 2023, 'Leboulleux S, Do Cao C, Zerdoud S, et al', 'A Phase II Redifferentiation Trial with Dabrafenib-Trametinib and 131I in Metastatic Radioactive Iodine Refractory BRAF p.V600E-Mutated Differentiated Thyroid Cancer', 'Clin Cancer Res 2023;29(13):2401-2409', '10.1158/1078-0432.CCR-23-0046'),
    '37350119': ('Leboulleux', 2023, 'Leboulleux S, Benisvy D, Taieb D, et al', 'MERAIODE: A Phase II Redifferentiation Trial with Trametinib and 131I in Metastatic Radioactive Iodine Refractory RAS Mutated Differentiated Thyroid Cancer', 'Thyroid 2023;33(9):1124-1129', '10.1089/thy.2023.0240'),
    '43002139': ('Yang', 2026, 'Yang SP, Loke KSH, Chua WM, et al', 'Kinetics of Re-differentiation with Short-Course Dabrafenib and Trametinib in Patients with Radioiodine-Refractory Thyroid Cancer', 'Clin Cancer Res 2026', '10.1158/1078-0432.CCR-26-2415'),
    '42557384': ('Zampella', 2026, 'Zampella E, Cantoni V, Green R, et al', 'Efficacy of redifferentiation therapy in radioactive iodine refractory thyroid cancer: a systematic review and meta-analysis', 'Eur J Nucl Med Mol Imaging 2026;53(13):8177-8188', '10.1007/s00259-026-08115-7'),
    '41920291': ('Shi', 2026, 'Shi K, Zhang X, Sun C, et al', 'BRAF/MEK inhibitors for redifferentiation in patients with radioiodine refractory thyroid cancer: A systematic review and Meta-Analysis', 'Endocrine 2026;91(1)', '10.1007/s12020-026-04588-6'),
    '40803667': ('Bauzon', 2025, 'Bauzon J, Ponce de Leon-Ballesteros G, Lincango E, et al', 'Neoadjuvant Therapy with Multikinase Inhibitors for Locally Advanced Differentiated Thyroid Cancer: A Systematic Review', 'Thyroid 2025;35(10):1108-1119', '10.1177/10507256251367286'),
    '42048110': ('Kampel', 2026, 'Kampel L, Dorman A, Trejo LL, et al', 'Pathologic and radiologic response to neoadjuvant therapy in advanced differentiated thyroid cancer', 'Eur Thyroid J 2026;15(3)', '10.1530/ETJ-25-0394'),
    '39133806': ('Konda', 2025, 'Konda B, Sherman EJ, Massarelli E, et al', 'Cabozantinib Plus Ipilimumab/Nivolumab in Patients With Previously Treated Advanced Differentiated Thyroid Cancer', 'J Clin Endocrinol Metab 2025;110(3):830-837', '10.1210/clinem/dgae512'),
    '38922338': ('French', 2024, 'French JD, Haugen BR, Worden FP, et al', 'Combination Targeted Therapy with Pembrolizumab and Lenvatinib in Progressive, Radioiodine-Refractory Differentiated Thyroid Cancers', 'Clin Cancer Res 2024;30(17):3757-3767', '10.1158/1078-0432.CCR-23-3417'),
    '40844370': ('Ringel', 2025, 'Ringel MD, Sosa JA, Baloch Z, et al', '2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer', 'Thyroid 2025;35(8):841-985', '10.1177/10507256251363120'),
    '41921121': ('Saba', 2026, 'Saba NF, Ismaila N, Adkins D, et al', 'Systemic Treatment of Thyroid Cancer: ASCO Guideline', 'J Clin Oncol 2026;44(14):1349-1372', '10.1200/JCO-26-00235'),
    '35288841': ('Baloch', 2022, 'Baloch ZW, Asa SL, Barletta JA, et al', 'Overview of the 2022 WHO Classification of Thyroid Neoplasms', 'Endocr Pathol 2022;33(1):27-63', '10.1007/s12022-022-09707-3'),
    '39166490': ('Stegenga', 2025, 'Stegenga MT, Oudijk L, van Velsen EFS, et al', 'Impact of Reclassification of Oncocytic and Follicular Thyroid Carcinoma by the 2022 WHO Classification', 'J Clin Endocrinol Metab 2025;110(5):e1343-e1350', '10.1210/clinem/dgae581'),
    '38206595': ('Bischoff', 2024, 'Bischoff LA, Ganly I, Fugazzola L, et al', 'Molecular Alterations and Comprehensive Clinical Management of Oncocytic Thyroid Carcinoma: A Review and Multidisciplinary 2023 Update', 'JAMA Otolaryngol Head Neck Surg 2024;150(3):265-272', '10.1001/jamaoto.2023.4323'),
    '36038373': ('Humphreys', 2022, 'Humphreys BM, Memeh KO, Funkhouser A, et al', 'Prognostic factors and survival analysis of Hurthle cell carcinoma: A population-based study', 'Surgery 2022;172(5):1379-1384', '10.1016/j.surg.2022.07.007'),
    '34423400': ('Coca-Pelaz', 2021, 'Coca-Pelaz A, Rodrigo JP, Shah JP, et al', 'Hürthle Cell Carcinoma of the Thyroid Gland: Systematic Review and Meta-analysis', 'Adv Ther 2021;38(10):5144-5164', '10.1007/s12325-021-01876-7'),
    '34731935': ('Jin', 2021, 'Jin M, Kim ES, Kim BH, et al', 'Clinicopathological Characteristics and Disease-Free Survival in Patients with Hürthle Cell Carcinoma: A Multicenter Cohort Study in South Korea', 'Endocrinol Metab (Seoul) 2021;36(5):1078-1085', '10.3803/EnM.2021.1151'),
    '35078345': ('Matsuura', 2022, 'Matsuura D, Yuan A, Wang L, et al', 'Follicular and Hurthle Cell Carcinoma: Comparison of Clinicopathological Features and Clinical Outcomes', 'Thyroid 2022;32(3):245-254', '10.1089/thy.2021.0424'),
    '27150319': ('Jillard', 2016, 'Jillard CL, Youngwirth L, Scheri RP, et al', 'Radioactive Iodine Treatment Is Associated with Improved Survival for Patients with Hürthle Cell Carcinoma', 'Thyroid 2016;26(7):959-964', '10.1089/thy.2016.0246'),
    '42217256': ('Boualoy', 2026, 'Boualoy T, Helbing AH, Sherman S, et al', 'Adherence to Guidelines and Survival Impact of Radioactive Iodine in Oncocytic Thyroid Carcinoma: A National Cancer Database Study', 'J Surg Res 2026;324:162-171', '10.1016/j.jss.2026.05.001'),
    '35908290': ('Wang', 2022, 'Wang X, Zheng X, Zhu J, et al', 'Radioactive Iodine Therapy Does not Improve Cancer-specific Survival in Hürthle Cell Carcinoma of the Thyroid', 'J Clin Endocrinol Metab 2022;107(11):3144-3151', '10.1210/clinem/dgac448'),
    '38572629': ('Zhang', 2024, 'Zhang K, Wang X, Wei T, et al', 'Radioactive iodine therapy improves overall survival outcome in oncocytic carcinoma of the thyroid by reducing death risks from noncancer causes: A competing risk analysis of 4641 patients', 'Head Neck 2024;46(10):2550-2568', '10.1002/hed.27758'),
    '34975765': ('Lukovic', 2021, 'Lukovic J, Petrovic I, Liu Z, et al', 'Oncocytic Papillary Thyroid Carcinoma and Oncocytic Poorly Differentiated Thyroid Carcinoma: Clinical Features, Uptake, and Response to Radioactive Iodine Therapy, and Outcome', 'Front Endocrinol (Lausanne) 2021;12:795184', '10.3389/fendo.2021.795184'),
    '12829143': ('Foote', 2003, 'Foote RL, Brown PD, Garces YI, et al', 'Is there a role for radiation therapy in the management of Hürthle cell carcinoma?', 'Int J Radiat Oncol Biol Phys 2003;56(4):1067-1072', '10.1016/s0360-3016(03)00199-8'),
    '25730603': ('Zavitsanos', 2017, 'Zavitsanos P, Amdur RJ, Drew PA, et al', 'Favorable Outcome of Hurthle Cell Carcinoma of the Thyroid Treated With Total Thyroidectomy, Radioiodine, and Selective Use of External-Beam Radiotherapy', 'Am J Clin Oncol 2017;40(4):433-437', '10.1097/COC.0000000000000180'),
    '26921186': ('Besic', 2016, 'Besic N, Schwarzbartl-Pevec A, Vidergar-Kralj B, et al', 'Treatment and outcome of 32 patients with distant metastases of Hürthle cell thyroid carcinoma: a single-institution experience', 'BMC Cancer 2016;16:162', '10.1186/s12885-016-2179-3'),
    '12599224': ('Lopez-Penabad', 2003, 'Lopez-Penabad L, Chiu AC, Hoff AO, et al', 'Prognostic factors in patients with Hürthle cell neoplasms of the thyroid', 'Cancer 2003;97(5):1186-1194', '10.1002/cncr.11176'),
    '14668957': ('Biermann', 2003, 'Biermann M, Pixberg MK, Schuck A, et al', 'Multicenter study differentiated thyroid carcinoma (MSDS). Diminished acceptance of adjuvant external beam radiotherapy', 'Nuklearmedizin 2003;42(6):244-250', None),
    '34610756': ('Huang', 2021, 'Huang NS, Wei WJ, Xiang J, et al', 'The Efficacy and Safety of Anlotinib in Neoadjuvant Treatment of Locally Advanced Thyroid Cancer: A Single-Arm Phase II Clinical Trial', 'Thyroid 2021;31(12):1808-1813', '10.1089/thy.2021.0307'),
    '37543550': ('Chen', 2023, 'Chen JY, Huang NS, Wei WJ, et al', 'The Efficacy and Safety of Surufatinib Combined with Anti PD-1 Antibody Toripalimab in Neoadjuvant Treatment of Locally Advanced Differentiated Thyroid Cancer: A Phase II Study', 'Ann Surg Oncol 2023;30(12):7172-7180', '10.1245/s10434-023-14031-z'),
    '35491008': ('Filetti', 2022, 'Filetti S, Durante C, Hartl DM, et al', 'ESMO Clinical Practice Guideline update on the use of systemic therapy in advanced thyroid cancer', 'Ann Oncol 2022;33(7):674-684', '10.1016/j.annonc.2022.04.009'),
    '31768334': ('Fugazzola', 2019, 'Fugazzola L, Elisei R, Fuhrer D, et al', '2019 European Thyroid Association Guidelines for the Treatment and Follow-Up of Advanced Radioiodine-Refractory Thyroid Cancer', 'Eur Thyroid J 2019;8(5):227-245', '10.1159/000502229'),
    '8630926': ('Farahati', 1996, 'Farahati J, Reiners C, Stuschke M, et al', 'Differentiated thyroid cancer. Impact of adjuvant external radiotherapy in patients with perithyroidal tumor infiltration (stage pT4)', 'Cancer 1996;77(1):172-180', '10.1002/(SICI)1097-0142(19960101)77:1<172::AID-CNCR28>3.0.CO;2-1'),
    '10396858': ('Busutti', 1999, 'Busutti L, Blotta AB, Calò-Gabrieli G, et al', '[Transcutaneous radiotherapy after thyroidectomy for differentiated thyroid carcinoma]', 'Clin Ter 1999;150(2):103-107', None),
}


def pub(pmid):
    return f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"


def cite(pmid):
    """Full citation line with links, from CIT."""
    first, year, au, title, ref, doi = CIT[str(pmid)]
    return f"{au}. {title}. {ref}." + sp(PL(title, first, year, pmid=pmid, doi=doi))


def sup(label, pmid):
    """Supporting paper for refs()."""
    first, year, au, title, ref, doi = CIT[str(pmid)]
    return GR(label, title, first, year, pmid=pmid)


def T(name, comp, pmids, items, tags=(), read=(), full=False):
    """Entry: design (items[0]), citations, then the other items. Tagged 'Abstract only' unless full=True."""
    pmids = pmids if isinstance(pmids, (list, tuple)) else [pmids]
    rd = [("PubMed" + (f" ({CIT[str(p)][0]} {CIT[str(p)][1]})" if len(pmids) > 1 else ""), pub(p)) for p in pmids] + list(read)
    return E(name, comp, [items[0]] + [cite(p) for p in pmids] + list(items[1:]), read=rd,
             tags=list(tags) + ([] if full else [ABS]))


# ============================================================== external beam radiotherapy: evidence for and against adding it

MSDS = T("MSDS (Germany): final results", "adjuvant EBRT vs no EBRT after thyroidectomy, radioiodine and TSH suppression, pT4 (UICC 1997) N0-1 M0 differentiated cancer", 19322503, [
    "The only trial found that clearly randomised patients to adjuvant EBRT; changed to a prospective cohort in April 2003 because only 45 of the 311 patients enrolled by then had consented to randomisation. 351 of 422 patients met the inclusion criteria; papillary 90%, follicular 10%. 47 were randomised or allocated to EBRT and 26 received it. The first reports and the doses are in the original text below.",
    ("Outcomes, mean follow-up 930 days, by treatment actually given (EBRT vs none):", [
        "Complete remission 25/26 (96%) vs 86%.",
        "Recurrence 0 vs 3%: six nodal reoperations, one tracheal invasion, one local invasion needing laryngectomy and two distant metastases.",
    ]),
    "Toxicity: serious chronic toxicity in 1 of 26 irradiated patients.",
    "Conclusion: the gain in local control was weak and not statistically significant, and routine EBRT in locally invasive differentiated cancer could no longer be recommended. With 26 irradiated patients and few events the trial cannot exclude a benefit in higher-risk disease.",
])

BUSUTTI = T("Italian comparison 1982-1995 (Busutti 1999)", "radioiodine plus EBRT vs radioiodine after radical thyroidectomy, pT0-4 N0-1b differentiated cancer", 10396858, [
    "408 patients, 243 with and 165 without EBRT. PubMed indexes the paper as a randomised trial, but the abstract only says that patients were divided into two comparable groups; the unequal groups and the long period make randomisation doubtful, and the 2016 systematic review below found no randomised trial. The Italian full text was not read.",
    "Outcomes: 6.25% died of thyroid cancer. The abstract reports a significant survival gain with EBRT (p&lt;0.01) in tumours with extracapsular spread, especially pT4 N1b or tracheal involvement, without giving the survival rates.",
    "Toxicity: acute tracheal or oesophageal effects 14.8%, late effects 2.4%.",
], tags=["Randomisation unclear"])

EB_META = E("Meta-analyses and systematic reviews of postoperative EBRT (2016-2026)", "EBRT vs no EBRT in differentiated thyroid cancer", [
    ("Overlapping reviews of the same, mainly retrospective, cohorts; none pools randomised data:", [
        "Fussey 2016: 16 studies, 5114 patients, one of them prospective and none randomised. Most evidence suggested better locoregional control in patients over 45 at high risk of locoregional recurrence. " + cite(26335228),
        "Jacomina 2020: 9 cohorts (2 prospective, 7 retrospective). EBRT improved 5-year locoregional recurrence-free survival, not overall survival or distant metastasis failure-free survival; the gain was seen with advanced age, locoregionally advanced disease, gross or microscopic residual tumour and structural invasion. Serious toxicity was rare. " + cite(32129545),
        "Dicuonzo 2021 (Italian radiotherapy association, GRADE): locoregional control improved without considerable toxicity, but the balance of benefit and harm was judged uncertain; the recommendation was conditional both for EBRT with radioiodine and for radioiodine alone. " + cite(33722108),
        "Beddok 2026 (scoping review, 91 studies from 2012-2024, 31 on differentiated cancer): postoperative EBRT with radioiodine lowered 5-year locoregional recurrence by up to 30% in high-risk patients, without a consistent survival gain; IMRT gave better locoregional failure-free survival than 3D-conformal treatment. " + cite(41016492),
    ]),
    "The pooled effect sizes are not in the abstracts and were not read.",
], read=[("PubMed (Fussey)", pub(26335228)), ("PubMed (Jacomina)", pub(32129545)), ("PubMed (Dicuonzo)", pub(33722108)), ("PubMed (Beddok)", pub(41016492))],
   tags=[META, ABS])

SIT = T("Provincial pT4 cohort 1985-2013 (Canada; Sit)", "EBRT vs no EBRT, pT4 well-differentiated cancer (AJCC 8th edition)", 34004228, [
    "Population-based retrospective cohort of 405 consecutive patients, 211 (52%) irradiated; median follow-up 14.3 years. Irradiated patients were older and more often had airway invasion (42% vs 8%) and R1/2 resection (81% vs 51%).",
    ("Outcomes at 10 years (EBRT vs none):", [
        "Locoregional recurrence 11.4% vs 21.6%; multivariable HR 0.334, p&lt;0.001; after propensity matching HR 0.261, p=0.0003.",
        "Cause-specific survival: multivariable HR 1.56, p=0.142. The abstract prints 93.1% with EBRT vs 84.1% without, which cannot be right beside the overall survival figures below (85.7% without EBRT); the two figures look exchanged.",
        "Overall survival 67.5% vs 85.7%; multivariable HR 1.216, p=0.335; no difference in either survival endpoint after matching.",
    ]),
    "Conclusion: EBRT was associated with fewer locoregional recurrences but no difference in cause-specific or overall survival.",
], tags=[REG])

SERVAGI = T("French multicentre cohort 1995-2015 (Servagi Vernat)", "postoperative EBRT vs surgery only, high-risk non-anaplastic cancer (pT3-4, pN+ or residual disease), first treatment or relapse", 31248183, [
    "Retrospective, 254 patients: 216 irradiated (106 at first treatment, 110 at relapse; median dose 60 Gy) and 38 surgery only; inverse probability weighting.",
    "Outcomes: 10-year locoregional failure 23% (95% CI 17-30%) with EBRT vs 56% (32-74%) without; weighted HR 0.30 (0.18-0.49), p&lt;0.001; no effect on overall survival.",
    "Within the EBRT group, non-IMRT plans and treatment interruption were associated with poorer survival; extended vs limited fields and dose were not.",
    "Conclusion: postoperative EBRT reduced locoregional failure; the authors prefer limited-field IMRT.",
], tags=[RETRO])

REGISTRIES = E("Registry analyses of survival after EBRT (NCDB, SEER; 2017-2025)", "EBRT vs no EBRT in locally advanced differentiated cancer", [
    ("All show equal or worse survival with EBRT. None records local control, and patients were chosen for EBRT because of worse disease:", [
        "NCDB 2002-2012, 11,832 patients with stage IV disease (Yang): 10-year HR for death with EBRT 2.12 (95% CI 1.79-2.52) in papillary stage IVA and 2.03 (1.33-3.10) in stage IVB, against no radiation; radioiodine was associated with better survival in every sub-stage. The authors state that the indications for EBRT carried the poorer survival. " + cite(28446057),
        "SEER 1988-2013, 870 patients with resected T4 papillary cancer, propensity analysis (Megwalu): overall survival HR 1.60 (1.18-2.16); disease-specific survival HR 1.58 (1.09-2.30). " + cite(30620424),
        "SEER, locally invasive papillary cancer, matched (Zhou): 6-year overall survival 59.62% with vs 74.6% without EBRT; disease-specific survival 66.6% vs 78.2%; both p&lt;0.001. " + cite(37117278),
        "SEER 2000-2015, laryngeal or tracheal invasion, matched (Toraih): adding radioiodine to surgery lowered mortality by 30%; EBRT did not improve survival over surgery alone. " + cite(39838779),
    ]),
], read=[("PubMed (Yang)", pub(28446057)), ("PubMed (Megwalu)", pub(30620424)), ("PubMed (Zhou)", pub(37117278)), ("PubMed (Toraih)", pub(39838779))],
   tags=[REG, ABS])

MATCHED = E("Matched series from Korea and Japan (2023)", "postoperative EBRT vs none", [
    ("Two retrospective propensity-matched comparisons:", [
        "Korea 1985-2019 (Ryu): 187 patients with pT4, pN1b, poorly differentiated or other unfavourable disease, 108 after matching; median follow-up 10.4 years. 5-year locoregional recurrence-free survival 86.1% with vs 72.7% without, p=0.022; multivariable HR 0.3 (95% CI 0.1-0.8). 10-year cancer-specific survival 97.8% vs 85.9%, p=0.122. No severe toxicity. " + cite(36535908),
        "Japan 2005-2019 (Kawamoto): papillary cancer invading other organs, EBRT plus radioiodine vs radioiodine alone, 48 matched patients. 5-year locoregional recurrence-free survival 100% vs 74%, p=0.003; recurrence-free survival 91% vs 74%, p=0.035. No grade 3 or higher toxicity. " + cite(36600104),
    ]),
], read=[("PubMed (Ryu)", pub(36535908)), ("PubMed (Kawamoto)", pub(36600104))], tags=[RETRO, ABS])

TAM = T("MD Anderson T4a cohort 2000-2015 (USA; Tam)", "radioiodine plus EBRT vs radioiodine alone after surgery for T4a differentiated cancer", 29098272, [
    "Retrospective, 88 patients, 44 per group; median follow-up 117 months. Patients without EBRT mostly had limited invasion (recurrent laryngeal nerve only, or tracheal perichondrium or oesophageal muscularis only).",
    "Outcomes: 5-year disease-free survival 57% with EBRT vs 43%, difference 14% (95% CI -7 to 33%); locoregional failure was more frequent with radioiodine alone, difference 32% (16-47%). Oesophageal invasion predicted worse disease-free survival, adjusted HR 2.30 (1.16-4.60).",
    "Conclusion: good disease control when EBRT was added, particularly with tracheal or oesophageal invasion.",
], tags=[RETRO])

PDTC = T("Poorly differentiated cancer, two referral centres (Jonker 2025)", "adjuvant IMRT vs none, resectable poorly differentiated cancer (Turin criteria)", 40408021, [
    "Retrospective, 51 consecutive patients treated 1997-2018; 53% presented with metastases.",
    "Outcomes: 5-year local control after resection with positive margins 100% with IMRT vs 17.5% without, p=0.02; more grade 1-3 complications with IMRT, p=0.005. Radioiodine-refractory disease developed in 62.7% within 13 months.",
    "Conclusion: IMRT may reduce thyroid-bed recurrence when margins are positive, at the cost of more complications.",
], tags=[RETRO])

LASKAR = T("IMRT audit 2011-2024 (India; Laskar)", "adjuvant IMRT after total thyroidectomy", 40662300, [
    "Retrospective, 59 patients; gross extrathyroidal extension 76%, R1/R2 resection 54%, high-risk histology 51%; median follow-up 53 months.",
    "Outcomes: 5-year locoregional control 89.3%, overall survival 84.6%.",
    "Toxicity: acute grade 3 dermatitis 12% and dysphagia 10%; tracheostomy in three patients and feeding-tube dependence in one.",
], tags=[RETRO])

PMH_CHECK = HTML("after:Post-operative_Radiotherapy", "<h4>Check: Princess Margaret Hospital 1998 (Tsang)</h4><p>The original entry below gives a 10-year overall survival of 93% for papillary and 86% for follicular cancer. The abstract gives other figures: 10-year cause-specific survival 93% (papillary) and 69% (follicular), 10-year overall survival 85% and 56%; 86% is the local relapse-free rate for both types together. It also reports no significant difference in cause-specific survival or local relapse between irradiated and non-irradiated patients overall; the gain (local relapse-free 93% vs 78%, p=0.01) was in 155 patients with papillary cancer and microscopic residuum. Source: " + a(pub(9445196), "PubMed 9445196") + ".</p>")

# ============================================================== IMRT, gross residual disease, concurrent chemotherapy, dose, volumes

ROM21 = T("MSKCC phase II of IMRT with or without doxorubicin (USA; NCT01882816)", "gross residual or unresectable non-anaplastic thyroid cancer", 34293201, [
    "Prospective, not randomised; 27 patients (12 unresectable, 15 gross residual). The first 8 had IMRT alone; after an amendment in July 2014 the next 19 had weekly doxorubicin 10 mg/m2 as well. 70 Gy in 33-35 fractions to gross disease, 66 Gy to close or positive margins, 60 Gy to high-risk and 54 Gy to low-risk central nodal areas; the lateral neck was not treated routinely. Primary endpoint: 2-year locoregional progression-free survival.",
    ("Outcomes, median follow-up 45.6 months:", [
        "2-year locoregional progression-free survival 79.7%; 2-year overall survival 77.3%.",
        "Post hoc: 2-year locoregional failure 0% with doxorubicin vs 50% with IMRT alone, p=0.001 (four in-field failures, all without chemotherapy).",
    ]),
    "Toxicity: acute grade 3 or higher 33.4%, mainly dermatitis; two patients needed a feeding tube; one late grade 3 dysphagia. Swallowing at 12 months did not differ from baseline, and quality of life was back to baseline after 6 months.",
    "Conclusion: the authors suggested that IMRT with doxorubicin may be preferred. The later and larger series from the same centre (next entry) did not confirm this.",
], tags=["Prospective phase II, not randomised"], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9455581/")], full=True)

CHOI = T("MSKCC long-term series 1989-2023 (USA; Choi 2025)", "EBRT with vs without concurrent chemotherapy; recurrent, gross residual or unresected differentiated cancer", 40504742, [
    "The largest series of its kind: retrospective, 327 patients, 153 chemoradiotherapy and 174 radiotherapy alone; median follow-up 109.7 months. Incomplete resection and unfavourable histology were preferentially given chemotherapy.",
    ("Outcomes at 4 years (radiotherapy alone vs chemoradiotherapy):", [
        "Locoregional control 89.0% vs 86.6%, p=0.76.",
        "Distant metastasis-free survival 64.2% vs 54.5%, p=0.08.",
        "Overall survival 58.5% vs 56.9%, p=0.28. No difference at 10 years either.",
    ]),
    "Toxicity: grade 3 or higher acute dermatitis 10% vs 29%, p&lt;0.0001; other acute and late toxicity similar. Eight tracheo-oesophageal fistulas, six of them after chemoradiotherapy followed by a tyrosine kinase inhibitor, a median 7.3 months after starting the drug.",
    "Conclusion: no benefit from concurrent chemotherapy was shown, although these patients had worse disease. An erratum was published in 2026 (Thyroid 36(1):113); its content was not read.",
], tags=[RETRO])

BECKHAM = E("Earlier MSKCC series of gross residual or unresectable disease (2014, 2018)", "IMRT or EBRT with vs without weekly doxorubicin (overlapping patients)", [
    "Beckham 2018: 88 patients, definitive IMRT 2000-2015, median 70 Gy in 33 fractions; 45 had doxorubicin 10 mg/m2 weekly. 4-year local progression-free survival 77.3% overall, 85.8% with vs 68.8% without chemotherapy, p=0.036; 4-year overall survival 68.0% vs 47.0%, p=0.043. Acute grade 3 or higher toxicity 23.9%; feeding tube beyond 12 months 10.1%. " + cite(30105947),
    "Romesser 2014: 66 patients treated 1990-2012. 3-year locoregional progression-free survival 77.3%, 90.0% with vs 73.0% without chemotherapy, p=0.347; better local control with poorly differentiated histology (89.4% vs 66.1%, p=0.020). " + cite(24961938),
    "The survival difference seen in 2018 was not present in the 2025 update above.",
], read=[("PubMed (Beckham)", pub(30105947)), ("PMC full text (Beckham)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6154443/"), ("PubMed (Romesser)", pub(24961938))], tags=[RETRO])

RESID = E("Residual disease as the main predictor of control", "microscopic vs macroscopic residual disease at EBRT", [
    "Netherlands 1990-2016 (Groen): 49 patients with iodine-refractory disease. 5-year locoregional control 84.3% after R1 vs 44.9% after R2 resection, p=0.016; 5-year overall survival 72.1% vs 33.1%. " + cite(34981752),
    "MD Anderson 1996-2005 (Schwartz): 131 patients, median 60 Gy (range 38-72 Gy). 4-year locoregional relapse-free survival 79%, overall survival 73%; gross residual disease and high-risk histology were adverse. IMRT (57 patients) did not change survival but was associated with less severe late morbidity, 2% vs 12%. " + cite(19095376),
    "UK 1990-2000 (Azrif): 49 patients, 40-50 Gy in 16 fractions. 5-year locoregional control 89.1% with clear or microscopically positive margins vs 69.2% with macroscopic or inoperable disease. " + cite(18579244),
], read=[("PubMed (Groen)", pub(34981752)), ("PubMed (Schwartz)", pub(19095376)), ("PubMed (Azrif)", pub(18579244))], tags=[RETRO, ABS])

VOLUMES = E("Dose and target volume", "what the available studies show; no randomised comparison was found", [
    "Dose escalation, phase I (UK; Rooney): 58.8 Gy in 28 fractions to the operated bed and 50 Gy to elective nodes (15 patients) vs 66.6 Gy in 30 fractions to the bed, 60 Gy to operated and 54 Gy to elective nodes (29 patients). Grade 3 or higher toxicity at 12 months 8.3% in both; one death from radiation toxicity at the higher dose. The better control at the higher dose was not significant. " + cite(29525412),
    "Site of failure after dose-painted IMRT (Shugard): 30 patients, 17 with gross residual. Of seven analysable failures one lay inside the 70 Gy volume, and six of seven were peri-oesophageal, where the oesophagus had been spared. " + cite(27020481),
    "Site of failure after postoperative IMRT (Vulpe): 4 regional failures in 30 patients, one in field and three out of field, all three in level II. " + cite(28680291),
    "Elective vs limited field (Korea; Kim): 23 patients; 5-year locoregional control 89% with cervical and upper mediastinal nodes included vs 40% with the tumour bed and positive nodes only, p=0.041. The larger French cohort above found no such difference. " + cite(20687967),
    "Mediastinum (UK; Azrif): all four mediastinal recurrences were in level VII and none was isolated; the authors advise covering the bed, the neck nodes and level VII, and leaving out the nodes below the brachiocephalic veins. " + cite(18579244),
    "Princess Margaret institutional guideline (revised August 2019): 66 Gy in 33 fractions to the high-risk volume and 56 Gy to the rest of the bed after T4a resection; 60-70 Gy for unresectable disease; 20-30 Gy hypofractionated for symptoms, 30-50 Gy for longer control of metastases (" + a("https://www.uhn.ca/PrincessMargaret/Health_Professionals/Programs_Departments/Documents/CPG_Endocrine_Thyroid.pdf", "PDF") + "). AHNS dose levels are in the guideline box under External beam radiotherapy. No ESTRO contouring guideline for thyroid cancer was found.",
], read=[("PubMed (Rooney)", pub(29525412)), ("PubMed (Shugard)", pub(27020481)), ("PubMed (Vulpe)", pub(28680291)), ("PubMed (Kim)", pub(20687967)), ("PubMed (Azrif)", pub(18579244))], tags=[ABS])

PROTON = E("Protons, and quality of life after EBRT", "small series only", [
    "US series (Yu): intensity-modulated proton therapy without chemotherapy for recurrent iodine-refractory disease, 14 treated and 11 analysed; median follow-up 8 months. No locoregional failure; one acute grade 3 dysphagia with a feeding tube, two late grade 3 oesophageal stenoses. " + cite(34285957),
    "Systematic review of particle therapy to January 2024 (Ciccone): 14 papers, only 4 of them clinical. " + cite(39098367),
    "Groningen 2007-2023 (van den End): 66 patients; among 24 with prospective questionnaires acute dermatitis was reported by 91%, dysphagia by 65%; at 6 months only social eating and dry mouth were worse than before treatment. " + cite(39840437),
], read=[("PubMed (Yu)", pub(34285957)), ("PubMed (Ciccone)", pub(39098367)), ("PubMed (van den End)", pub(39840437))], tags=[RETRO, ABS])

# ============================================================== metastases: stereotactic and conventional radiotherapy; seeds

DUDZ = T("MD Anderson definitive radiotherapy for oligometastases 2005-2024 (USA; Dudzinski)", "oligometastatic or oligoprogressive thyroid cancer", 39662038, [
    "Retrospective, 119 patients (34% oligometastatic, 66% oligoprogressive; 61% papillary, 15% poorly differentiated, 13% follicular, 10% oncocytic), 207 courses to 344 sites (50% thoracic, 37% bone, 7.5% brain); median BED10 72 Gy. 96% had radioiodine-refractory disease and 77% were on no systemic therapy.",
    ("Outcomes, median follow-up 2.5 years:", [
        "Local control per site 91% at 3 years; overall survival 81.5% at 3 and 70% at 5 years.",
        "Median progression-free survival after the first course 17 months (95% CI 10-24); worse with poorly differentiated histology, HR 2.20 (1.24-3.90).",
        "Median time to starting or changing systemic therapy 4.1 years (1.7-6.5); still deferred in 73% at 2 and 46% at 5 years.",
    ]),
    "Toxicity: grade 3 in 1.5% of courses, no grade 4-5.",
    "Conclusion: repeated definitive radiotherapy is a feasible way to defer systemic therapy. There is no randomised comparison.",
], tags=[RETRO])

AIRO = T("AIRO systematic review 2022 (Italy; Lancellotta)", "stereotactic radiotherapy for oligometastases of differentiated cancer", 35394605, [
    "Clinical studies published 1990-2021; 146 patients with 267 lesions.",
    "Outcomes: median 1-year local control 82% (range 67.0-97.1%), median disease-free survival 12 months, median 1-year overall survival 72%. No grade 3-5 acute toxicity and no late effects were reported.",
], tags=["Systematic review"])

SPINE = E("Spinal metastases: stereotactic radiotherapy", "prospective trials, the largest series and pooled data", [
    "MD Anderson phase I/II trials, secondary analysis (Bernstein): 23 patients, 27 lesions, 16-18 Gy in one or 27-30 Gy in three to five fractions; median follow-up 28.9 months. Local control 88% at 2 and 79% at 3 years, 88% at 3 years after failed conventional radiotherapy. No grade 3-5 toxicity; pain flare 30%. " + cite(27334245),
    "MD Anderson series (Boyce-Fappiano): 67 patients, 133 lesions; 18 Gy in 1, 27 Gy in 3 or 30 Gy in 5 fractions. Local control 96%, 89% and 82% at 1, 2 and 5 years; median survival 43 months; five vertebral fractions and one grade 3 or higher event (oesophageal stenosis). No dose-response was seen. " + cite(32059183),
    "Meta-analysis 2026 (Punukollu): 3 studies, 98 patients; pooled local control 92%, 84% and 70% and overall survival 77%, 59% and 39% at 1, 2 and 3 years; grade 3 or higher toxicity 1%, vertebral fracture 4%. " + cite(43180977),
    "Systematic review 2026 (Izhar): 4 studies, crude local control 72-91%, median survival 28.9-43 months. " + cite(41896393),
], read=[("PubMed (Bernstein)", pub(27334245)), ("PubMed (Boyce-Fappiano)", pub(32059183)), ("PubMed (Punukollu)", pub(43180977)), ("PubMed (Izhar)", pub(41896393))], tags=[META, ABS])

BONE = E("Bone metastases: dose and local control", "retrospective series", [
    "Princess Margaret 2003-2023 (Faulkner 2026): 107 patients, 280 metastases of differentiated cancer. BED10 of 40 or more vs below 40: lower cumulative incidence of progression, HR 0.50, p=0.003; median time to progression not reached vs 3.3 years. No mutation predicted control. " + cite(41868579),
    "CyberKnife series, Japan (Ishigaki): 60 metastases in 13 patients, median 27 Gy in 1-10 fractions; 1-year local control 97.1% in the 40 lesions with follow-up CT. " + cite(31423531),
    "Histology and stereotactic treatment of any site (Gui 2026): 32 patients, 66 lesions; crude local control 95.1% with papillary, follicular, medullary or oncocytic vs 40.0% with poorly differentiated or squamous histology (only 5 lesions), p=0.002; BED10 was not associated with control. " + cite(42876475),
], read=[("PubMed (Faulkner)", pub(41868579)), ("PubMed (Ishigaki)", pub(31423531)), ("PubMed (Gui)", pub(42876475))], tags=[RETRO, ABS])

BRAIN = E("Brain metastases: radiosurgery and whole-brain radiotherapy", "retrospective series and a meta-analysis", [
    "International Radiosurgery Research Foundation, 10 centres (Bunevicius): 42 patients, 122 papillary or follicular metastases, median 20 Gy (range 8-24 Gy). Local failure in five metastases (4%); median survival 14 months, shorter with two or more metastases. No symptomatic adverse radiation event. " + cite(33978475),
    "US single institution and NCDB (Blomain): 33 patients with 212 metastases, 1-year local failure 7.0%, distant intracranial failure 38%, radiation necrosis 3.3%, survival 6.6 months; NCDB 289 patients, median survival 10.2 months (anaplastic included). " + cite(35229625),
    "Tel Aviv 1985-2024 (Kampel): 20 patients with differentiated cancer, median survival 16.2 months; 80 months after resection vs 13 months without, p=0.03 (selected patients). " + cite(41416947),
    "Whole-brain radiotherapy (Salim 2026, individual-patient meta-analysis): 20 studies, 247 patients, 90.3% differentiated; not associated with survival, HR 1.25 (95% CI 0.85-1.84), also when combined with surgery, radiosurgery or systemic therapy. " + cite(41780125),
], read=[("PubMed (Salim)", pub(41780125)), ("PubMed (Bunevicius)", pub(33978475)), ("PubMed (Blomain)", pub(35229625)), ("PubMed (Kampel)", pub(41416947))], tags=[RETRO, ABS])

SEEDS = T("Iodine-125 seed implantation: meta-analysis 2026 (China; Pan)", "125I seeds vs other treatment, or single arm, in differentiated cancer", 43040188, [
    "12 studies to July 2026: 5 controlled and 7 single-arm.",
    "Outcomes: objective response at 12 months higher with seeds, RR 3.06 (95% CI 2.18-4.27); at 6 months RR 2.33 (1.16-4.65); at 3 months, in a single comparison with sorafenib, RR 0.79 (0.59-1.06). Disease control did not differ. Pooled single-arm response 82.0%, 78.9% and 69.4% at 3, 6 and 12 months.",
    "Conclusion: the authors rate the certainty as very low and ask for larger randomised trials. No survival data are given.",
], tags=[META])
# ============================================================== surgery, surveillance, ablation

PCND = T("Prophylactic central neck dissection: meta-analysis of randomised trials (Medas 2026)", "thyroidectomy with vs without prophylactic central neck dissection, clinically node-negative papillary cancer", 43062043, [
    "Six randomised trials, 1303 analysed patients, mostly T1-T2 and low to intermediate risk; trial sequential analysis.",
    "Outcomes: structural recurrence 3.4% vs 4.5%, risk difference 0.00 (95% CI -0.02 to 0.01); no reduction in biochemical recurrence; a small, non-significant signal of more parathyroid morbidity. Only about 13% of the required information had accrued, so a small absolute benefit is not excluded, but a relative reduction of 50% or more is.",
    "Conclusion: randomised evidence does not support routine dissection in T1-T2 disease; the result should not be carried over to T3-T4.",
], tags=[META])

PCND_RCT = E("Prophylactic central neck dissection: trials with recent or long follow-up", "randomised, clinically node-negative papillary cancer", [
    "Wisconsin (Sippel 2020; long-term report Finn 2027): 61 patients randomised, 57 analysed at a median of 6.4 years with no recurrence needing reintervention in either group; dissection raised surveillance intensity by 21% (95% credible interval 1-43%). " + cite(42971900) + " First report: " + cite(33759836),
    "Pisa (Papini 2025): 196 patients randomised 2008-2010, 151 analysed after more than 10 years; no difference in further surgery, further radioiodine, nerve palsy or permanent hypocalcaemia. " + cite(39983243),
    "Korea (Kim 2020): 164 patients with microcarcinoma, hemithyroidectomy with or without ipsilateral dissection; three vs one regional recurrences, 5-year recurrence-free survival similar. " + cite(31664515),
    "ESTIMABL3 (France; NCT03570021): non-inferiority trial of thyroidectomy without dissection, cT1b-T2N0, 598 patients planned, primary endpoint excellent response at 1 year. Protocol only; no results found to December 2026. " + cite(37118818),
    "Older meta-analysis (Alsubaie 2022): 5 randomised trials, 795 patients; structural locoregional recurrence RR 0.49 (0.19-1.27), hypoparathyroidism RR 1.48 (0.73-2.97). " + cite(34708877),
], read=[("PubMed (Finn)", pub(42971900)), ("PMC full text (Finn)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13770473/"), ("PubMed (Sippel)", pub(33759836)), ("PubMed (Papini)", pub(39983243)), ("PubMed (Kim)", pub(31664515)), ("PubMed (ESTIMABL3)", pub(37118818)), ("PubMed (Alsubaie)", pub(34708877))], tags=[ABS])

LOBE = E("Lobectomy vs total thyroidectomy (meta-analyses 2020-2025)", "papillary cancer; no completed randomised trial found", [
    ("Meta-analyses of observational studies:", [
        "Low to intermediate risk (Wong 2025): 10 studies, 17,082 patients; 5-year recurrence-free survival in intermediate risk 96% vs 95%, HR 1.19 (95% CI 0.69-2.04). " + cite(40891682),
        "Intermediate risk (Cao 2024): 8 studies, 2984 patients; recurrence RR 1.05 (0.76-1.46), overall survival RR 1.00 (0.97-1.03); fewer complications with lobectomy, RR 0.32 (0.24-0.44). " + cite(38967517),
        "Unilateral lateral neck nodes (Li 2025): 8 studies, 2462 patients; recurrence-free survival HR 1.08 (0.83-1.40). " + cite(40557546),
        "All papillary cancer (Zhang 2020): 13 studies; recurrence-free survival better with total thyroidectomy, HR 0.56 (0.41-0.77); overall survival HR 1.04 (0.90-1.21), but 0.88 (0.79-0.99) in favour of total thyroidectomy for tumours of 2-4 cm. " + cite(32028431),
    ]),
    "HoT (UK; ISRCTN17004671, NCT05604963): phase III, hemithyroidectomy vs total thyroidectomy in low-risk cancer, 456 patients planned, primary endpoint recurrence at 3 years; listed as recruiting, enrolment planned to July 2028.",
], read=[("PubMed (Wong)", pub(40891682)), ("PubMed (Cao)", pub(38967517)), ("PubMed (Li)", pub(40557546)), ("PubMed (Zhang)", pub(32028431)), ("ISRCTN record (HoT)", "https://www.isrctn.com/ISRCTN17004671")], tags=[META, ABS])

AS = E("Active surveillance of small papillary cancer", "prospective cohorts and meta-analysis; no randomised trial found", [
    "Meta-analysis (Nguyen 2025): 21 studies, 9397 patients; progression 14.53% (95% CI 9.59-21.43%), delayed surgery 14.91%, no thyroid cancer death; complications and recurrence were more frequent after delayed than after immediate surgery. " + cite(39668225),
    "MAeSTro (Korea; NCT02938702): 1177 patients, 755 chose surveillance. Progression 5.3% at 2 and 14.2% at 5 years; new nodal metastasis 1.3%, no distant metastasis. Risk factors: age below 30, male sex, size 6 mm or more. " + cite(36205563),
    "Pisa 2014-2024 (Molinaro 2026): 260 patients, tumours up to 13 mm; progression about 5%, no disease-specific death; 18.5% left surveillance without progression. " + cite(42825257),
    "Canada (Sawka 2026): quality of life, worry and regret similar at 3 years after choosing surveillance or surgery (120 respondents); more worry and regret in those who later crossed over to surgery. " + cite(41816978),
], read=[("PubMed (Nguyen)", pub(39668225)), ("PubMed (MAeSTro)", pub(36205563)), ("PubMed (Molinaro)", pub(42825257)), ("PubMed (Sawka)", pub(41816978))], tags=[META, ABS])

ABL = E("Thermal ablation vs surgery, T1N0M0 papillary cancer", "meta-analyses of observational studies; no randomised trial found", [
    "Sahin 2026 (radiofrequency, microwave or laser): surgery had lower odds of recurrence, OR 0.64 (95% CI 0.42-0.97), but more complications, OR 2.75 (1.79-4.22), including permanent hoarseness, OR 2.24. " + cite(42644737),
    "Chen 2025: 16 studies, 5045 patients; recurrence OR 1.464 (0.881-2.433) and nodal metastasis OR 0.817 (0.492-1.356) for ablation, not significant. " + cite(40113470),
    "Ha 2026 (radiofrequency): 15 studies, 3612 patients; progression OR 0.91 (0.55-1.51), complications OR 0.35 (0.20-0.63). " + cite(42834747),
    "Umbrella review (Feng 2025): 8 meta-analyses, median follow-up 25 months; evidence rated moderate to low and insufficient to judge long-term oncological safety. " + cite(41376351),
    "Prospective trial of radiofrequency in patients who had preferred surveillance (Korea; NCT03432299): 100 patients, progression 3.1% at a median of 30 months, no major complication. " + cite(39212950),
], read=[("PubMed (Sahin)", pub(42644737)), ("PubMed (Chen)", pub(40113470)), ("PubMed (Ha)", pub(42834747)), ("PubMed (Feng)", pub(41376351)), ("PubMed (Lee)", pub(39212950))], tags=[META, ABS])

# ============================================================== systemic therapy, radioiodine-refractory disease

SELECT = T("SELECT (international; NCT01321554)", "lenvatinib 24 mg/day vs placebo, progressive radioiodine-refractory differentiated cancer", [25671254, 29752332, 28613956, 33611104], [
    "Randomised, double-blind, phase III, 2:1; 261 vs 131 patients; crossover allowed at progression. Primary endpoint: PFS.",
    ("Outcomes:", [
        "PFS 18.3 vs 3.6 months, HR 0.21 (99% CI 0.14-0.31), p&lt;0.001; updated 19.4 vs 3.7 months, HR 0.24 (99% CI 0.17-0.35).",
        "Response 64.8% vs 1.5%; median duration of response 30.0 months (95% CI 18.4-36.7).",
        "Overall survival: not reached in either arm in the first report. In patients over 65, HR 0.53 (95% CI 0.31-0.91), p=0.020; with lung metastases of 1.0 cm or more, 44.7 vs 33.1 months, HR 0.63 (0.47-0.85); with any lung metastasis, HR 0.76 (0.57-1.01). Crossover was 89%.",
    ]),
    "Toxicity: treatment-related hypertension 67.8%, diarrhoea 59.4%, fatigue 59.0%; discontinuation 14.2% vs 2.3%; 6 of 20 deaths on lenvatinib were considered drug-related. Grade 3 or higher events were more frequent over 65 (89% vs 67%).",
])

STUDY211 = T("Study 211, lenvatinib starting dose", "18 mg/day vs 24 mg/day, radioiodine-refractory differentiated cancer", 34664662, [
    "Randomised, non-inferiority (margin: odds ratio 0.4). Primary endpoints: response at week 24 and grade 3 or higher adverse events by week 24.",
    "Outcomes (18 vs 24 mg): response 40.3% vs 57.3%, OR 0.50 (95% CI 0.26-0.96); grade 3 or higher events 57.1% vs 61.3%.",
    "Conclusion: 18 mg was not shown to be non-inferior, and toxicity was similar; the results support starting at 24 mg and adjusting.",
], tags=[RP2])

CHINA308 = T("Study 308 (China; NCT02966093)", "lenvatinib 24 mg/day vs placebo, radioiodine-refractory differentiated cancer", 34326132, [
    "Randomised phase III, 2:1; 103 vs 48 patients.",
    "Outcomes: PFS 23.9 vs 3.7 months, HR 0.16 (95% CI 0.10-0.26), p&lt;0.0001; response 69.9% vs 0%.",
    "Toxicity: grade 3 or higher 87.4%, mainly hypertension (62.1%) and proteinuria (23.3%).",
])

DECISION = T("DECISION (international; NCT00984282)", "sorafenib 400 mg twice daily vs placebo, radioiodine-refractory disease that progressed within 14 months", 24768112, [
    "Randomised, double-blind, phase III; 417 patients (207 vs 210); crossover allowed. Primary endpoint: PFS.",
    "Outcomes: PFS 10.8 vs 5.8 months, HR 0.59 (95% CI 0.45-0.76), p&lt;0.0001, in all prespecified subgroups. A UK health technology assessment found no significant overall survival gain after adjustment for crossover, unlike in SELECT (see the meta-analyses below).",
    "Toxicity: hand-foot skin reaction 76.3%, diarrhoea 68.6%, alopecia 67.1%, rash 50.2%.",
])

COSMIC = T("COSMIC-311 (international; NCT03690388): updated results", "cabozantinib 60 mg/day vs placebo after lenvatinib and/or sorafenib", [36259380, 38062732, 34237250], [
    "Randomised, double-blind, phase III, 2:1; 258 patients (170 vs 88); median follow-up 10.1 months.",
    ("Outcomes:", [
        "PFS 11.0 vs 1.9 months, HR 0.22 (96% CI 0.15-0.32), p&lt;0.0001; response 11.0% vs 0%. 40 placebo patients crossed over.",
        "By earlier drug: sorafenib only 16.6 vs 3.2 months, HR 0.13 (95% CI 0.06-0.26); lenvatinib only 5.8 vs 1.9, HR 0.28 (0.16-0.48); both 7.6 vs 1.9, HR 0.27 (0.13-0.54).",
        "By histology: poorly differentiated 7.4 vs 1.8 months, HR 0.18 (0.08-0.43); oncocytic 11.2 vs 2.5, HR 0.06 (0.02-0.21).",
    ]),
    "Toxicity: grade 3-4 events 62% vs 28%: hypertension 12%, hand-foot syndrome 10%, fatigue 9%.",
])

DABTRAM = T("Dabrafenib plus trametinib, phase III 2026 (11 countries; NCT04940052)", "vs placebo, BRAF V600E, radioiodine-refractory differentiated cancer after VEGFR-targeted therapy", 42442381, [
    "Randomised, double-blind, 2:1; 153 patients (101 vs 52), December 2021 - May 2024; 86% Asian. Primary endpoint: PFS by blinded review.",
    "Outcomes, median follow-up 17.4 months: PFS 12.8 months (95% CI 10.2-21.2) vs 3.7 (2.3-7.5), HR 0.38 (0.25-0.57), p&lt;0.0001; response 57% vs 4%; interim overall survival HR 0.66 (0.36-1.19), not significant.",
    "Toxicity: pyrexia 48%, serious adverse events 43% vs 25%, grade 3 or worse pneumonia 8% vs 2%, serous retinopathy 7% vs 0%; one treatment-related death.",
    "Conclusion: supports the combination as second-line treatment in BRAF V600E-positive disease.",
])

BRAF2 = E("BRAF inhibitors: phase II", "BRAF-mutated radioiodine-refractory cancer", [
    "Dabrafenib vs dabrafenib plus trametinib (USA; NCT01723202; randomised, 53 patients): response 35% vs 30% by RECIST 1.1, 42% vs 48% by modified RECIST, p=0.67. The combination was not superior. " + cite(35658604),
    "Vemurafenib (NCT01286753; single arm, 51 patients): response 38.5% in patients without earlier VEGFR inhibitor. " + cite(27460442),
], read=[("PubMed (Busaidy)", pub(35658604)), ("PubMed (Brose)", pub(27460442))], tags=[RP2, ABS])

ASIA = E("Other VEGFR inhibitors against placebo (China)", "radioiodine-refractory differentiated cancer", [
    "Apatinib, REALITY (phase III; NCT03048877; 92 patients): PFS 22.2 vs 4.5 months, HR 0.26 (95% CI 0.14-0.47); response 54.3% vs 2.2%; overall survival HR 0.42 (0.18-0.97), p=0.04, at a median follow-up of 18.1 months. Grade 3 or higher hypertension 34.8%. " + cite(34913959),
    "Donafenib (phase III; 191 patients, 2:1): PFS 12.9 vs 6.4 months, HR 0.39 (0.25-0.61); response 23.3% vs 1.7%. " + cite(37184934),
    "Donafenib dose (randomised phase II; 35 patients): response 12.5% with 200 mg vs 13.33% with 300 mg twice daily. " + cite(32907500),
    "Anlotinib (randomised phase II; 113 patients): PFS 40.5 vs 8.4 months, HR 0.21 (0.12-0.37); overall survival immature, HR 0.57 (0.29-1.12). " + cite(37594724),
], read=[("PubMed (REALITY)", pub(34913959)), ("PubMed (donafenib III)", pub(37184934)), ("PubMed (donafenib II)", pub(32907500)), ("PubMed (anlotinib)", pub(37594724))], tags=[ABS])

VANDET = E("Vandetanib and nintedanib: no or little benefit", "radioiodine-refractory differentiated cancer, vs placebo", [
    "Vandetanib, VERIFY (phase III; NCT01876784; 117 vs 118 patients): PFS 10.0 vs 5.7 months, HR 0.75 (95% CI 0.55-1.03), p=0.080, not significant; grade 3 or higher events 55.6% vs 25.4%; deaths 28.2% vs 13.6%. " + cite(38828895),
    "Vandetanib, earlier randomised phase II (NCT00537095; 145 patients): PFS 11.1 vs 5.9 months, HR 0.63 (60% CI 0.54-0.74), one-sided p=0.008. " + cite(22898678),
    "Nintedanib after first-line therapy, EORTC 1209 (randomised phase II; NCT01788982; 70 patients): PFS 3.7 vs 2.9 months, HR 0.65 (80% CI 0.42-0.99); no response. " + cite(39015176),
], read=[("PubMed (VERIFY)", pub(38828895)), ("PubMed (phase II)", pub(22898678)), ("PubMed (EORTC 1209)", pub(39015176))], tags=[ABS])

SYS_META = E("Network and pairwise meta-analyses of kinase inhibitors (2020-2026)", "randomised trials in advanced thyroid cancer", [
    ("Overlapping analyses of the trials above; rankings are indirect and differ:", [
        "Wang 2026: 9 trials, 1760 patients. Lenvatinib ranked first for PFS and response; no drug significantly improved overall survival. " + cite(41836236),
        "Roy 2026: 13 trials, 2671 patients (medullary cancer included). PFS HR 0.36 (95% CI 0.26-0.50); overall survival HR 0.78 (0.67-0.91). Dose-comparison trials: HR 1.18 (0.87-1.60). " + cite(42730470),
        "Zhang 2025: 8 randomised and 17 single-arm studies, 3270 patients. PFS HR 0.35 (0.23-0.53), overall survival HR 0.53 (0.32-0.86). An erratum was published. " + cite(39292866),
        "Jing 2024: cabozantinib 60 mg ranked highest for PFS, then lenvatinib and apatinib. " + cite(38970485),
        "Zhao 2024: 12 trials, 2535 patients. Apatinib best for overall survival, lenvatinib 18 mg for PFS. " + cite(38608050),
        "Ji 2022: 12 trials, 1959 patients. Lenvatinib best for PFS, HR vs sorafenib 0.33 (0.23-0.48); apatinib ranked first for overall survival. " + cite(36091770),
        "Zhu 2022: apatinib vs lenvatinib in China, 2 trials; mainly a cost-effectiveness analysis. " + cite(35909569),
        "Fleeman 2020 (UK health technology assessment): SELECT and DECISION only; crossover 75% or more in both; overall survival adjusted for crossover was better with lenvatinib but not with sorafenib. An indirect comparison of the two was judged inappropriate. " + cite(31931920),
    ]),
], read=[("PubMed (Wang)", pub(41836236)), ("PubMed (Roy)", pub(42730470)), ("PubMed (Zhang)", pub(39292866)), ("PubMed (Jing)", pub(38970485)), ("PubMed (Zhao)", pub(38608050)), ("PubMed (Ji)", pub(36091770)), ("PubMed (Zhu)", pub(35909569)), ("PubMed (Fleeman)", pub(31931920))], tags=[META, ABS])

FUSION = E("RET and TRK inhibitors: single-arm trials", "fusion-positive thyroid cancer", [
    "Selpercatinib, LIBRETTO-001 (NCT03157128): 66 patients with RET fusion-positive cancer of several histologies. Untreated: response 95.8%, 3-year PFS 87.3%, median not reached. Pretreated: median PFS 27.4 months. " + cite(39094065),
    "Pralsetinib, ARROW: 22 pretreated patients with a RET fusion; response 90.9% (95% CI 70.8-98.9), median PFS 25.4 months. " + cite(38009200),
    "Larotrectinib (update 2026): 24 patients with TRK fusion-positive differentiated cancer; response 79% (58-93), median PFS 44 months, 6-year overall survival 71% (50-91). " + cite(42454511),
], read=[("PubMed (selpercatinib)", pub(39094065)), ("PubMed (pralsetinib)", pub(38009200)), ("PubMed (larotrectinib)", pub(42454511))], tags=[SA2, ABS])


LENVA_RAI = T("Lenvatinib with radioiodine, pilot trial 2026 (India; Singareddy)", "radioiodine 5.5-7.4 GBq every 6-9 months with vs without lenvatinib 10 mg/day, high-volume metastases that still take up iodine", 41021893, [
    "Randomised pilot, 50 patients. Primary endpoint: response.",
    "Outcomes: response 54.5% vs 24%, p=0.03; PFS 36 vs 26 months, p=0.09.",
    "Toxicity: grade 3 or higher 45.5% vs 8%.",
], tags=["Small randomised trial"])

REDIFF = E("Redifferentiation before radioiodine", "MAPK inhibitors, then radioiodine, in refractory disease; no randomised trial found", [
    "French phase II, BRAF V600E (NCT03244956): dabrafenib and trametinib for 42 days, radioiodine 5.5 GBq at day 35; 24 enrolled, 21 evaluable. Partial response at 6 months 38%, stable disease 52%; PFS 82% at 12 and 68% at 24 months. " + cite(37074727),
    "MERAIODE, RAS cohort (France): trametinib; 11 enrolled, 10 evaluable. Partial response at 6 months 20% (95% CI 2-56), stable disease 70%. Figures from the ESMO 2021 abstract; the paper has no PubMed abstract. " + cite(37350119),
    "Singapore, short course of 2-4 weeks guided by iodine-124 PET (2026): 9 of 14 patients met the dose criterion of 20 Gy and were treated; response 75% of those treated, median PFS 10.8 months. " + cite(43002139),
    "Meta-analysis (Zampella 2026): 15 studies, 234 patients; uptake restored in 51% (30-71%); response 28% (13-44%) in patients with restored uptake. " + cite(42557384),
    "Meta-analysis (Shi 2026): 7 studies, 119 patients; uptake restored in 50% (40-60%), response 29% (15-44%). " + cite(41920291),
], read=[("PubMed (BRAF trial)", pub(37074727)), ("ESMO 2021 abstract (MERAIODE RAS)", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2021/meraiode-a-redifferentiation-phase-ii-trial-with-trametinib-followed-by-radioactive-iodine-for-metastatic-radioactive-iodine-refractory-differenti"), ("PubMed (Yang)", pub(43002139)), ("PubMed (Zampella)", pub(42557384)), ("PubMed (Shi)", pub(41920291))], tags=[SA2, META, ABS])

NEOADJ = E("Neoadjuvant and combination therapy", "small uncontrolled studies", [
    "Neoadjuvant kinase inhibitors for locally advanced disease (Bauzon 2025, systematic review): 119 patients in 23 studies; 95 of 114 patients (83.3%) with inoperable or high-morbidity disease went on to surgery. Evidence quality low. " + cite(40803667),
    "Neoadjuvant phase II trials (China, single arm): anlotinib, 13 patients, response 76.9%, R0/R1 resection 61.5%; surufatinib with toripalimab, 10 patients, response 60%, nine R0/R1 resections. " + cite(34610756) + " " + cite(37543550),
    "Lenvatinib plus pembrolizumab (phase II): untreated patients response 65.5%, median PFS 26.8 months, no complete response (the primary endpoint); after lenvatinib response 16%, PFS 10.0 months. " + cite(38922338),
    "Cabozantinib, nivolumab and ipilimumab (phase II; NCT03914300): 11 patients, response 10%, two treatment-related deaths; stopped for low activity. " + cite(39133806),
], read=[("PubMed (Bauzon)", pub(40803667)), ("PubMed (Huang)", pub(34610756)), ("PubMed (Chen)", pub(37543550)), ("PubMed (French)", pub(38922338)), ("PubMed (Konda)", pub(39133806))], tags=[SA2, ABS])
# ============================================================== guidelines

ATA25 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13090833/"
ATA_SRC = "Ringel MD, Sosa JA, Baloch Z, et al. Thyroid 2025;35(8):841-985, " + a(pub(40844370), "PubMed") + ". Read at: " + a(ATA25, "PMC full text")
NICE = "https://www.nice.org.uk/guidance/ng230/resources/thyroid-cancer-assessment-and-management-pdf-66143889414853"
NICE_ER = "https://nice.org.uk/guidance/ng230/documents/evidence-review-12"

G_ATA = G("after:External_beam_radiotherapy", "Guideline: American Thyroid Association 2025 (radiotherapy)", [
    ("Adjuvant EBRT (recommendation 44A):", "may be considered in selected patients with high-risk features for locoregional progression (aggressive histology, gross extrathyroidal extension, positive margins, visceral or soft-tissue invasion), especially if progression could not be salvaged by surgery. A possible gain in locoregional relapse-free survival has to be weighed against toxicity and the absence of data showing longer overall survival; the text does not support adjuvant EBRT as a standard of care."
     + refs(sup("Sit 2021", 34004228), sup("Servagi Vernat 2019", 31248183), sup("Jacomina 2020", 32129545), sup("MSDS 2009", 19322503)), "Conditional recommendation, low certainty evidence"),
    ("Gross residual or unresectable disease (44B):", "EBRT with or without concurrent chemotherapy may be considered in selected patients; it may improve locoregional control but causes acute and long-term toxicity. The text does not recommend chemoradiotherapy for all such patients."
     + refs(sup("Romesser 2021", 34293201), sup("Beckham 2018", 30105947), sup("Choi 2025", 40504742)), "Conditional recommendation, low certainty evidence"),
    ("Doses named in the text of 44:", "mostly 60-66 Gy in adjuvant series and 70 Gy for gross disease, with better locoregional control above 50 Gy; IMRT has replaced 3D conformal techniques.", "Text, no grade"),
    ("Neck recurrence (54):", "EBRT with modern techniques such as IMRT or stereotactic radiation may be considered if the recurrence is not resectable, or with extranodal extension or soft-tissue involvement. Stereotactic RT has no role in most patients with resectable nodes.", "Conditional recommendation, low certainty evidence"),
    ("Oligometastases, radioiodine-refractory (76):", "focal ablative treatment may be considered for one or for two to five lesions, best discussed in a multidisciplinary team. The text names surgery, stereotactic RT and thermal ablation, and also considers ablative treatment of oligoprogression during a kinase inhibitor."
     + refs(sup("Dudzinski 2024", 39662038), sup("Lancellotta 2022", 35394605)), "Conditional recommendation, low certainty evidence"),
    ("Symptomatic sites, radioiodine-refractory (77):", "local treatment is suggested: surgery, radiotherapy or percutaneous thermal ablation. The text generally prefers stereotactic RT for lung lesions, and describes postoperative RT as typical after surgery for vertebral or long-bone metastases."
     + refs(sup("Faulkner 2026", 41868579), sup("Ishigaki 2019", 31423531)), "Conditional recommendation, moderate certainty evidence"),
    ("Bone metastases that take up radioiodine (57A):", "radioiodine should be used. The text advises considering directed treatment as well (surgery, EBRT or other focal treatment) when the lesion is visible on anatomical imaging.", "Strong recommendation, low certainty evidence"),
    ("Brain metastases (79A):", "resection and/or stereotactic RT are the mainstay. The text prefers stereotactic to whole-brain RT, also for multiple lesions."
     + refs(sup("Bunevicius 2021", 33978475), sup("Blomain 2022", 35229625)), "Conditional recommendation, low certainty evidence"),
    ("Before radioiodine for brain metastases (79B):", "stereotactic RT and glucocorticoids first, because of the risk of swelling. The text for recommendation 55 says the same of EBRT for metastases in the spinal canal.", "Good practice statement"),
    ("Bone-modifying agents, radioiodine-refractory (78):", "recommended for symptomatic and/or multiple bone metastases (A); dosing every 3 months may be considered (B).", "A: strong, low certainty; B: conditional, low certainty"),
], ATA_SRC + ". The 2025 corrigendum (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13521431/", "Thyroid 2025;35(11):1350") + ") does not touch these recommendations. The supporting papers were chosen by NeoRO from the entries on this page, not taken from the guideline.")

G_AHNS = G("after:External_beam_radiotherapy", "Guideline: American Head and Neck Society 2016 (EBRT statement)", [
    ("Gross residual or unresectable disease:", "EBRT is recommended, except in patients under 45 with limited gross disease that takes up radioiodine." + refs(sup("Romesser 2014", 24961938), sup("Schwartz 2009", 19095376)), "No grade given"),
    ("After complete resection of gross disease:", "EBRT should not be routine. It may be considered in selected patients over 45 with a high likelihood of microscopic residual disease and a low likelihood of response to radioiodine." + refs(sup("Farahati 1996", 8630926), sup("Tsang 1998", 9445196), sup("MSDS 2009", 19322503)), "No grade given"),
    ("Nodes:", "cervical node involvement alone is not an indication.", "No grade given"),
    ("Dose:", "70 Gy to visible tumour, 66 Gy to positive margins or shave excision, 60 Gy to high-risk microscopic areas (bed, tracheo-oesophageal groove, level VI) and 54 Gy to low-risk areas (uninvolved levels II-V and VII), at 2 Gy per fraction or less, with IMRT and image guidance. Some experts treat only gross disease and the central neck.", ""),
    ("Toxicity quoted:", "acute grade 3 mucositis about 20%, dysphagia 17%, dermatitis 12%; long-term feeding tube about 5% with IMRT.", ""),
], "Kiess AP, Agrawal N, Brierley JD, et al. Head Neck 2016;38(4):493-498, " + a(pub(26716601), "PubMed") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4975923/", "PMC full text") + ". Supporting papers chosen by NeoRO.")

G_NICE = G("after:External_beam_radiotherapy", "Guideline: NICE NG230 (UK; EBRT)", [
    ("EBRT (1.3.19):", "consider EBRT if there is macroscopic disease after surgery or local disease that is unlikely to be controlled with radioiodine. The committee advises a person-by-person decision." + refs(sup("Servagi Vernat 2019", 31248183), sup("Sit 2021", 34004228), sup("Farahati 1996", 8630926)), "Consider"),
    ("Palliation (1.3.20):", "consider EBRT for symptom control in palliative care.", "Consider"),
    ("Evidence:", "eight non-randomised studies (draft evidence review, June 2022): adjusted HR with EBRT 0.23 (95% CI 0.17-0.32) for local or regional recurrence (four studies, low certainty), 1.57 (1.19-2.07) for disease-specific mortality and 1.36 (1.08-1.71) for all-cause mortality (three studies each, very low certainty). NICE asks for a randomised trial.", ""),
    ("Surgery, in short:", "hemithyroidectomy or total thyroidectomy from T1a(m) to T2N0M0 (Offer); total thyroidectomy for T3-T4, N1, adverse pathology or M1 (Offer); hemithyroidectomy or active surveillance for a solitary T1a microcarcinoma without nodes (Consider).", ""),
], "Sources: " + a(NICE, "NICE NG230") + "; " + a(NICE_ER, "draft evidence review on EBRT") + ". The supporting papers are among the studies in the evidence review.")

G_SURG = G("after:Anatomy", "Guideline: American Thyroid Association 2025 (surgery)", [
    ("Up to 2 cm, cT1 cN0 cM0 (15A):", "lobectomy should be the first operation, unless there are bilateral cancers or another reason to remove the other lobe.", "Strong recommendation, moderate certainty evidence"),
    ("Over 2 and up to 4 cm, unilateral, low risk, cT2 cN0 cM0 (15B):", "lobectomy may be preferred because of its lower risk; total thyroidectomy can be chosen to allow radioiodine or easier follow-up.", "Conditional recommendation, low-moderate certainty evidence"),
    ("Over 4 cm, gross extrathyroidal extension, cN1 or cM1 (15C):", "total thyroidectomy with gross removal of the primary tumour, and node dissection.", "Strong recommendation, moderate certainty evidence"),
    ("Prophylactic central neck dissection (19):", "should not be performed for most small non-invasive cN0 papillary cancers (cT1-T2) and most follicular cancers (A); may be considered in cN0 papillary cancer with a T3 or T4 primary, or when the result will guide further treatment (B).", "A: strong, moderate certainty; B: conditional, low certainty"),
    ("cT1a cN0 cM0 papillary cancer (11, 12):", "active surveillance may be offered to some patients (11A); ultrasound-guided percutaneous ablation may be considered in selected patients (11B). Surveillance uses neck ultrasound (12); the text gives every 6 months for 1-2 years, then yearly.", "11A and 11B: conditional, low certainty; 12: good practice statement"),
], ATA_SRC + ". NICE recommendations on surgery are in the box under External beam radiotherapy.")

G_SYS = G("after:Recurrent_disease", "Guidelines: systemic and local treatment of radioiodine-refractory disease (ASCO 2026, ATA 2025, ESMO 2022, ETA 2019)", [
    ("ASCO 2026:", "lenvatinib is preferred to sorafenib first line when there is no actionable alteration; selpercatinib for RET fusions, larotrectinib or entrectinib for NTRK fusions; dabrafenib plus trametinib first line for BRAF V600E rests on weaker evidence; cabozantinib after VEGFR-targeted therapy. Poorly differentiated cancer: lenvatinib, or targeted agents where applicable, by extrapolation." + refs(sup("SELECT", 25671254), sup("COSMIC-311", 36259380), sup("LIBRETTO-001", 39094065)), "Grades not read"),
    ("ATA 2025, before a drug:", "tissue-based testing for actionable alterations before systemic therapy for progressive disease (61). Lenvatinib or another drug without delay in symptomatic disease when local treatment, such as radiotherapy or surgery, is not appropriate (63A).", "Strong, moderate certainty"),
    ("ATA 2025, no actionable alteration:", "lenvatinib or sorafenib first line, in most cases lenvatinib (62), started at 24 mg/day in most patients (64A); cabozantinib second line (66).", "Strong, high certainty"),
    ("ATA 2025, fusions:", "targeted drug first line for NTRK (67), RET (68) and ALK (69) fusions.", "Strong; moderate (NTRK, RET) or low certainty (ALK)"),
    ("ATA 2025, BRAF V600E:", "BRAF-directed therapy after progression on, or intolerance of, a multikinase inhibitor (70B); it may be considered first line in poor candidates for lenvatinib (70A).", "70B: strong, moderate certainty; 70A: conditional, moderate certainty"),
    ("ATA 2025, redifferentiation:", "may be considered in selected patients with progressive refractory disease and a targetable mutation, preferably in a trial (74A); not recommended with adjuvant radioiodine in high-risk disease without gene selection (74B).", "74A: conditional, low certainty; 74B: strong, moderate certainty"),
    ("ATA 2025, other drugs:", "immunotherapy in selected cases such as high mutational burden or mismatch repair deficiency (73); cytotoxic chemotherapy only when other approaches cannot control rapidly progressive or threatening disease (75).", "Conditional, low certainty"),
    ("ESMO 2022 update:", "cabozantinib after kinase inhibitors", "I, A"),
    ("ESMO 2022 update:", "selpercatinib or pralsetinib for RET fusions, larotrectinib or entrectinib for NTRK fusions (approval differs between Europe and the USA)", "V, B"),
    ("ESMO 2022 update:", "genetic testing when systemic therapy is planned", "III, C"),
    ("ETA 2019, local treatment first:", "consider local treatment when progression is limited to one lesion or one organ, also during systemic therapy when a single lesion grows, and before a kinase inhibitor is started. EBRT can be used for inoperable primary or recurrent disease, recurrent nodes after repeated surgery, painful bone metastases and brain metastases." + refs(sup("Dudzinski 2024", 39662038), sup("Faulkner 2026", 41868579)), "No grade given"),
], "Sources: ASCO (Saba 2026), " + a(pub(41921121), "PubMed") + ", recommendations as summarised by " + a("https://www.cancernetwork.com/view/navigating-the-2026-asco-guideline-update-on-managing-thyroid-cancer", "CancerNetwork") + "; ATA: " + ATA_SRC + "; ESMO (Filetti 2022), " + a(pub(35491008), "PubMed") + ", " + a("https://iris.unipv.it//retrieve/handle/11571/1513561/672305/esmo%20locati.pdf", "author repository PDF") + "; ETA (Fugazzola 2019), " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6873012", "PMC full text") + ". Supporting papers chosen by NeoRO.")

# ============================================================== Hurthle cell (oncocytic) carcinoma

WHO = E("Name and definition: WHO classification 2022", "oncocytic carcinoma is now a separate entity, no longer a variant of follicular carcinoma", [
    "WHO discourages the term Hurthle cell as a misnomer. Oncocytic carcinoma is a follicular cell-derived tumour with more than 75% oncocytic cells, without the nuclear features of papillary carcinoma and without high-grade features (necrosis or 5 or more mitoses per 2 mm2). " + cite(35288841),
    "Effect of the new subtypes on prognosis (Rotterdam; Stegenga 2025), 52 oncocytic carcinomas: 10-year disease-specific survival 100% minimally invasive, 92.9% encapsulated angioinvasive, 56.5% widely invasive. " + cite(39166490),
    "Review by the International Thyroid Oncology Group and the American Head and Neck Society (Bischoff 2024): about 5% of thyroid cancers; more often nodal metastases than follicular carcinoma and more often distant metastases than papillary carcinoma; rarely takes up radioiodine. " + cite(38206595),
], read=[("PubMed (WHO overview)", pub(35288841)), ("Springer full text", "https://link.springer.com/content/pdf/10.1007/s12022-022-09707-3.pdf"), ("PubMed (Stegenga)", pub(39166490)), ("PubMed (Bischoff)", pub(38206595))])

H_PROG = E("Survival and prognostic factors since 2003", "population-based and institutional data", [
    "SEER 2000-2018 (Humphreys 2022): 4643 patients, median follow-up 90 months; 10-year overall survival 78.1% (95% CI 76.7-79.5%) and disease-specific survival 91.8% (90.9-92.9%). Age 55 or more, male sex, higher grade and stage were adverse; extent of surgery had no effect. " + cite(36038373),
    "Systematic review (Coca-Pelaz 2021): 27 papers, 9638 patients; extrathyroidal extension 24%, nodal metastasis 9%; mean 5- and 10-year overall survival 91% and 76%. " + cite(34423400),
    "MSKCC (Matsuura 2022): 111 oncocytic and 79 follicular carcinomas; recurrence was most frequent in oncocytic carcinoma with extensive vascular invasion or wide invasion (disease-free survival 73%). " + cite(35078345),
    "Korea, multicentre (Jin 2021): 97 patients, median follow-up 8.5 years; 8.2% persistent or recurrent disease, no cancer death; gross extrathyroidal extension HR 27.7 (2.2-346.4), widely invasive type HR 6.5 (1.1-39.4). " + cite(34731935),
], read=[("PubMed (Humphreys)", pub(36038373)), ("PubMed (Coca-Pelaz)", pub(34423400)), ("PubMed (Matsuura)", pub(35078345)), ("PubMed (Jin)", pub(34731935))], tags=[REG, RETRO, ABS])

H_CHECK = HTML("after:Patterns_of_failure", "<h4>Check: mortality</h4><p>The original gives a cause-specific mortality of about 30% without a source. In the M.D. Anderson series quoted on this page 40% of patients died of thyroid carcinoma (treated 1944-1995; " + a(pub(12599224), "PubMed 12599224") + "); in SEER 2000-2018 the 10-year disease-specific survival was 91.8% (" + a(pub(36038373), "PubMed 36038373") + ").</p>")

H_META = T("Distant metastases (Slovenia; Besic 2016)", "oncocytic carcinoma with metastases at diagnosis or later", 26921186, [
    "Retrospective, 32 of 108 patients treated 1972-2011; lung in 24 and bone in 8. Radioiodine uptake in metastases was seen in 16; 19 had EBRT.",
    "Outcomes: 10-year disease-specific survival 60%, median 77 months from the diagnosis of metastases; locoregional control in 19 of the 21 patients who died of the cancer.",
], tags=[RETRO])

H_RAI = E("Radioiodine in oncocytic carcinoma: registries disagree", "radioiodine vs none after thyroidectomy; no randomised trial found", [
    ("Survival associations, all open to selection bias:", [
        "NCDB 1998-2006 (Jillard): 1909 patients, T1 with N1/M1 or T2-4. 10-year overall survival 74.4% with vs 65.0% without radioiodine; HR 0.703, p=0.001. " + cite(27150319),
        "NCDB 2000-2024 (Boualoy 2026): 12,719 patients. High risk HR 0.78 (95% CI 0.67-0.92); low risk HR 0.62 (0.37-1.03), not significant. 32.4% of high-risk patients had no radioiodine and 41% of low-risk patients did. " + cite(42217256),
        "SEER 2000-2018 (Wang 2022): 2279 patients after total thyroidectomy; no effect on cancer-specific survival, before or after matching or in any high-risk subgroup. " + cite(35908290),
        "SEER 2000-2018 (Zhang 2024): 4641 patients; overall survival was better with radioiodine because of fewer non-cancer deaths; patient selection is a likely explanation (NeoRO comment). " + cite(38572629),
    ]),
    "Uptake: 38% of patients with metastases in the M.D. Anderson series had uptake (original text above: about 7% respond); 40% in oncocytic poorly differentiated carcinoma treated for metastases in Toronto (Lukovic). " + cite(12599224) + " " + cite(34975765),
], read=[("PubMed (Jillard)", pub(27150319)), ("PubMed (Boualoy)", pub(42217256)), ("PubMed (Wang)", pub(35908290)), ("PubMed (Zhang)", pub(38572629)), ("PubMed (M.D. Anderson)", pub(12599224)), ("PubMed (Lukovic)", pub(34975765))], tags=[REG, ABS])

A091302 = E("Alliance A091302 / ITOG 1706 (USA; NCT02143726)", "sorafenib plus everolimus vs sorafenib, progressive radioiodine-refractory oncocytic (Hurthle cell) carcinoma", [
    "Randomised phase II, 35 patients, October 2014 - September 2019. Primary endpoint: PFS, one-sided test at a significance level of 0.20. Crossover: 11 of 18 patients on sorafenib later received everolimus.",
    "Sherman EJ, et al. Randomized phase II study of sorafenib with or without everolimus in patients with radioactive iodine refractory Hurthle cell thyroid cancer (HCC) (Alliance A091302/ ITOG 1706). J Clin Oncol 2021;39(15_suppl):6076. " + a("https://doi.org/10.1200/JCO.2021.39.15_suppl.6076", "doi:10.1200/JCO.2021.39.15_suppl.6076"),
    ("Outcomes (combination vs sorafenib):", [
        "ASCO 2021, 34 patients: PFS 24.7 vs 10.9 months, HR 0.65 (95% CI 0.26-1.57), one-sided p=0.17; response 18% vs 24%.",
        "Later registry results, 33 patients: PFS 24.7 vs 9.4 months, HR 0.56 (0.23-1.33), p=0.09; response 23.5% vs 18.8%; overall survival HR 1.62 (0.53-4.96), not significant.",
    ]),
    "Toxicity: grade 3 or higher events 77% in both arms.",
    "Conclusion: the authors considered the combination promising; the confidence intervals include no effect, and no full paper was found.",
], read=[("ASCO 2021 abstract", "https://ascopubs.org/doi/10.1200/JCO.2021.39.15_suppl.6076"), ("ClinicalTrials.gov results", "https://classic.clinicaltrials.gov/ct2/show/results/NCT02143726")], tags=[RP2, "Congress report and registry"])

H_COSMIC = T("COSMIC-311, oncocytic subgroup (NCT03690388)", "cabozantinib vs placebo after lenvatinib and/or sorafenib", 38062732, [
    "Subgroup analysis of a phase III trial; 43 of 258 patients had oncocytic carcinoma.",
    "Outcomes: PFS 11.2 vs 2.5 months, HR 0.06 (95% CI 0.02-0.21); response 11% vs 0%. The full trial is under " + wiki("Thyroid/Papillary_and_follicular", "Papillary and follicular thyroid cancer") + ", with the other systemic trials.",
], tags=["Subgroup of phase III"])

G_H = G("after:Treatment", "Guideline: American Thyroid Association 2025 (oncocytic carcinoma)", [
    ("Radioiodine (33):", "outcome data are too limited for a definite recommendation; if radioiodine is not given empirically, a diagnostic whole-body scan may be considered to test iodine avidity." + refs(sup("Jillard 2016", 27150319), sup("Wang 2022", 35908290)), "Conditional recommendation, very low certainty evidence"),
    ("FDG PET/CT (50A):", "may be performed in patients at high risk of recurrence with raised thyroglobulin, particularly with oncocytic cancer or aggressive histology and after negative radioiodine imaging.", "Conditional recommendation, moderate certainty evidence"),
    ("Risk of recurrence (Fig. 2):", "low (below 10%): up to 4 cm with capsular invasion only. Low-intermediate (10-15%): T3a, or vascular invasion of fewer than 4 vessels or microscopic extrathyroidal extension. High (above 30%): widely invasive, 4 or more invaded vessels, T3b or T4, poorly differentiated or high grade, extranodal extension or distant metastases. Shortened.", "28A, use of the system: strong, moderate certainty"),
    ("Refractory disease (59A):", "oncocytic cancer cannot be called radioiodine-refractory before an ablative or treatment activity has been given.", "Good practice statement"),
    ("EBRT and systemic therapy:", "no separate recommendation for oncocytic carcinoma was found; those for differentiated cancer are under " + wiki("Thyroid/Papillary_and_follicular", "Papillary and follicular thyroid cancer") + ".", ""),
], ATA_SRC + ". Supporting papers chosen by NeoRO.")

H_RT = E("Radiotherapy series, figures added", "EBRT in oncocytic (Hurthle cell) carcinoma; no randomised or controlled study found", [
    "Mayo Clinic (Foote 2003; listed below without results): 18 patients treated 1943-1995, median follow-up 107.1 months. Adjuvant radiotherapy prevented recurrence in 4 of 5; salvage EBRT controlled 3 of 5 unresectable recurrences; palliative treatment gave lasting relief at 67% of sites. 5-year overall survival 66.7%. The authors call the tumour radiosensitive. " + cite(12829143),
    "University of Florida (Zavitsanos 2017): 16 patients with T1-3 N0-1b M0 disease, total thyroidectomy and radioiodine, EBRT in only 3. 5-year cancer-specific survival 92%, relapse-free survival 65%. " + cite(25730603),
    "M.D. Anderson (Lopez-Penabad 2003): EBRT was associated with worse survival in univariate analysis; this disappeared after adjustment for distant metastases and other factors, and no survival benefit was shown. " + cite(12599224),
], read=[("PubMed (Foote)", pub(12829143)), ("PubMed (Zavitsanos)", pub(25730603)), ("PubMed (Lopez-Penabad)", pub(12599224))], tags=[RETRO, ABS])

H_RT2 = E("Oncocytic carcinoma within larger radiotherapy series", "mixed non-anaplastic cohorts", [
    "MSKCC, gross residual or unresectable disease (Beckham 2018): 10 of 88 patients had Hurthle cell carcinoma; 4-year local progression-free survival 77.3% for the whole cohort. " + cite(30105947),
    "MD Anderson, spinal metastases (Boyce-Fappiano 2020): 13% oncocytic among 67 patients; local control 96% at 1 and 82% at 5 years for all. " + cite(32059183),
    "MD Anderson, oligometastases (Dudzinski 2024): 10% oncocytic among 119 patients; local control per site 91% at 3 years for all. " + cite(39662038),
    "Results by histology were not given separately. Details are under " + wiki("Thyroid/Papillary_and_follicular", "Papillary and follicular thyroid cancer") + ".",
], read=[("PubMed (Beckham)", pub(30105947)), ("PMC full text (Beckham)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6154443/"), ("PubMed (Boyce-Fappiano)", pub(32059183)), ("PubMed (Dudzinski)", pub(39662038))], tags=[RETRO])

# ============================================================== boxes in reading order

BOXES = [
    (P, S("after:Anatomy", "Extent of surgery, surveillance and ablation (to 2026)", [PCND, PCND_RCT, LOBE, AS, ABL])),
    (P, G_SURG),
    (P, G_ATA), (P, G_AHNS), (P, G_NICE),
    (P, PMH_CHECK),
    (P, S("after:Post-operative_Radiotherapy", "Postoperative EBRT: trials, meta-analyses and registries (to 2026)", [MSDS, BUSUTTI, EB_META, SIT, SERVAGI, REGISTRIES, MATCHED, TAM, PDTC, LASKAR],
          intro="MSDS, the only clearly randomised trial, was stopped early and showed no significant benefit from adjuvant EBRT. Most cohorts report better locoregional control in high-risk disease; none of the matched or population-based ones shows longer survival.")),
    (P, S("after:IMRT", "Gross residual or unresectable disease, concurrent chemotherapy, dose and volumes", [ROM21, CHOI, BECKHAM, RESID, VOLUMES, PROTON])),
    (P, S("after:Recurrent_disease", "Radiotherapy for metastases and recurrence", [DUDZ, AIRO, SPINE, BONE, BRAIN, SEEDS],
          intro="All data are retrospective or from small prospective single-arm trials; no randomised trial of radiotherapy for metastatic thyroid cancer was found.")),
    (P, G_SYS),
    (P, S("after:Recurrent_disease", "Systemic therapy for radioiodine-refractory disease: randomised trials", [SELECT, STUDY211, CHINA308, DECISION, COSMIC, DABTRAM, BRAF2, ASIA])),
    (P, S("after:Recurrent_disease", "Systemic therapy: negative trials, meta-analyses, targeted drugs and combinations with radioiodine", [VANDET, SYS_META, FUSION, LENVA_RAI, REDIFF, NEOADJ],
          intro="ASTRA, the phase III trial of selumetinib with adjuvant radioiodine, is in the radioiodine boxes above.")),
    (H, S("top", "Oncocytic carcinoma: WHO 2022", [WHO])),
    (H, S("after:Prognostic_factors", "Prognosis (to 2026)", [H_PROG])),
    (H, H_CHECK),
    (H, S("after:Patterns_of_failure", "Metastatic disease", [H_META])),
    (H, G_H),
    (H, S("after:Treatment", "Radioiodine and systemic therapy (to 2026)", [H_RAI, A091302, H_COSMIC])),
    (H, S("after:Adjuvant_Radiation_Therapy", "Radiotherapy (to 2026)", [H_RT, H_RT2])),
]
NAMES = {
    P: ["MSDS final results", "EBRT meta-analyses (Fussey, Jacomina, Dicuonzo)", "pT4 cohort (Sit)", "MSKCC IMRT with or without doxorubicin", "definitive radiotherapy for oligometastases (Dudzinski)",
        "spine radiosurgery", "iodine-125 seeds", "prophylactic central neck dissection trials", "SELECT", "Study 211", "Study 308", "DECISION", "COSMIC-311", "dabrafenib plus trametinib phase III", "REALITY", "VERIFY",
        "ATA 2025", "AHNS 2016", "NICE NG230", "ASCO 2026", "ESMO 2022", "ETA 2019"],
    H: ["WHO 2022 oncocytic carcinoma", "radioiodine in NCDB and SEER", "Alliance A091302", "COSMIC-311 oncocytic subgroup", "ATA 2025"],
}
NEWS = {
    P: ["<b>Adjuvant EBRT:</b> MSDS, the only clearly randomised trial, became a cohort and found no significant benefit; in 405 pT4 patients EBRT halved 10-year locoregional recurrence (11.4% vs 21.6%) without a survival gain.",
        "<b>Gross residual disease:</b> in 327 patients at MSKCC, 4-year locoregional control was 89.0% with radiotherapy alone and 86.6% with concurrent chemotherapy.",
        "<b>ATA 2025:</b> EBRT may now be considered for selected high-risk patients after surgery, and with or without chemotherapy for gross residual or unresectable disease (conditional recommendation, low certainty evidence). Focal treatment may be considered for up to five metastases, and stereotactic RT is preferred to whole-brain RT for brain metastases.",
        "<b>Oligometastases:</b> definitive radiotherapy gave 91% local control per site at 3 years and deferred a change of systemic therapy by a median of 4.1 years (retrospective).",
        "<b>BRAF V600E:</b> first phase III trial (2026): dabrafenib plus trametinib, PFS 12.8 vs 3.7 months, HR 0.38, after VEGFR-targeted therapy.",
        "<b>Central neck:</b> six randomised trials (2026 meta-analysis) show no reduction in recurrence from prophylactic dissection in T1-T2 cN0 disease."],
    H: ["<b>WHO 2022:</b> Hurthle cell carcinoma is now oncocytic carcinoma, an entity separate from follicular carcinoma (more than 75% oncocytic cells).",
        "<b>Radioiodine:</b> associated with better survival in the NCDB (high risk HR 0.78) but not with cancer-specific survival in SEER; ATA 2025 makes no definite recommendation.",
        "<b>EBRT:</b> evidence is still limited to small series; the tumour is described as radiosensitive.",
        "<b>Systemic therapy:</b> sorafenib plus everolimus vs sorafenib, PFS 24.7 vs 9.4-10.9 months, not significant (35 patients); cabozantinib HR 0.06 vs placebo in the COSMIC-311 subgroup."],
}
UNREADABLE = [
    "ASCO 2026 guideline on systemic therapy: publisher page shows a bot check; recommendations from CancerNetwork, without grades.",
    "Japan Association of Endocrine Surgery 2024 guideline: PMC text cut off before the radiotherapy questions.",
    "ENDOCAN-TUTHYREF 2025 guideline on locoregional therapies: paywall, abstract only, no recommendations read.",
    "Chinese 2025 guideline on radioiodine-refractory disease: publisher page could not be fetched.",
    "NCCN: not used (login).",
    "Busutti 1999 (Italian; EBRT added to radioiodine): only the abstract was read; whether it was randomised is unclear.",
    "Choi 2025 (MSKCC) full text and its 2026 erratum, and the pooled effect sizes of Jacomina 2020 and Dicuonzo 2021: only the abstracts were read.",
]
NO_RESULTS = [
    "THYRO-RT (NCT03669432): randomised phase II of postoperative IMRT vs no IMRT with radioiodine, locally advanced cancer, 72 patients; registry status unknown (last update May 2022), no results found; read at classic.clinicaltrials.gov.",
    "ESTIMABL3 (NCT03570021): thyroidectomy with vs without prophylactic central neck dissection; protocol 2023, no results found.",
    "HoT (ISRCTN17004671, NCT05604963): hemithyroidectomy vs total thyroidectomy; recruiting, enrolment planned to July 2028; read at isrctn.com.",
    "Dabrafenib plus trametinib phase III (NCT04940052): final overall survival pending.",
]
ERRORS = [
    "Thyroid/Papillary_and_follicular, Post-operative Radiotherapy: Princess Margaret 1998 entry gives 10-year OS 93% (papillary) and 86% (follicular); the abstract gives cause-specific survival 93% and 69%, overall survival 85% and 56%, and 86% as local relapse-free rate; https://pubmed.ncbi.nlm.nih.gov/9445196/ (box added).",
    "Thyroid/Papillary_and_follicular, External beam radiotherapy: 'Modern series appear to show benefit' is outdated without the MSDS final results (no significant benefit); https://pubmed.ncbi.nlm.nih.gov/19322503/.",
    "Thyroid/Hurthle_cell: 'Variant of follicular carcinoma' is outdated; WHO 2022 lists oncocytic carcinoma as a separate entity; https://pubmed.ncbi.nlm.nih.gov/35288841/.",
    "Thyroid/Hurthle_cell, Patterns of failure: 'cause-specific mortality approximately 30%' has no source; M.D. Anderson 40% (1944-1995), SEER 10-year disease-specific survival 91.8% (2000-2018) (box added).",
]
