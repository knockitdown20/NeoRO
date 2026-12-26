"""Head and neck squamous cell carcinoma of unknown primary (HNSCCUP), December 2026 update: HPV/EBV, work-up, staging,
treatment, target volumes, IMRT/protons and guidelines. Abstracts and full texts read at PubMed/PMC, guidelines at the pages
named in each box, on 26 December 2026. No completed randomised treatment trial exists; the best evidence is tagged."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_sites_common import PL, GR, refs, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

U = "Head_&_Neck/Unknown_primary"
PRO = "Prospective cohort"
SR = "Systematic review"

CIT = {  # pmid: (authors, title, journal, year, volume(issue):pages, doi, PMC id), copied from the PubMed records
    40448922: ('Pinborg CH, Carlander AF, Hansen J, et al', 'Prognostic impact of p16 and HPV discordance in cancer of unknown primary: a systematic review and meta-analysis', 'Acta Otolaryngol', 2025, '145(8):735-743', '10.1080/00016489.2025.2509655', ''),
    26358913: ('Boscolo-Rizzo P, Schroeder L, Romeo S, et al', 'The prevalence of human papillomavirus in squamous cell carcinoma of unknown primary site metastatic to neck lymph nodes: a systematic review', 'Clin Exp Metastasis', 2015, '32(8):835-45', '10.1007/s10585-015-9744-z', ''),
    30926066: ('Luo WJ, Feng YF, Guo R, et al', 'Patterns of EBV-positive cervical lymph node involvement in head and neck cancer and implications for the management of nasopharyngeal carcinoma T0 classification', 'Oral Oncol', 2019, '91:7-12', '10.1016/j.oraloncology.2019.01.012', ''),
    29909891: ('Horowitz G, Hosni A, Yu E, et al', 'Prevalence, prognosis, and treatment implications of retropharyngeal nodes in unknown primary head and neck carcinoma', 'Oral Oncol', 2018, '82:162-167', '10.1016/j.oraloncology.2018.05.023', ''),
    38039876: ('Kalavacherla S, Li V, Voora R, et al', 'Factors associated with unknown primary status in head and neck squamous cell carcinoma', 'Oral Oncol', 2024, '148:106650', '10.1016/j.oraloncology.2023.106650', ''),
    42734252: ('Jörtsö E, Näsman A, Schliemann I, et al', 'Combined Assessment of HPV and p16 Optimizes Clinical Decision-Making in Head and Neck Cancer of Unknown Primary', 'Cancer Med', 2026, '15(9):e72291', '10.1002/cam4.72291', 'PMC13573625'),
    23849685: ('Zhu L, Wang N', '18F-fluorodeoxyglucose positron emission tomography-computed tomography as a diagnostic tool in patients with cervical nodal metastases of unknown primary site: a meta-analysis', 'Surg Oncol', 2013, '22(3):190-4', '10.1016/j.suronc.2013.06.002', ''),
    15517576: ('Rusthoven KE, Koshy M, Paulino AC', 'The role of fluorodeoxyglucose positron emission tomography in cervical lymph node metastases from an unknown primary tumor', 'Cancer', 2004, '101(11):2641-9', '10.1002/cncr.20687', ''),
    18023031: ('Johansen J, Buus S, Loft A, et al', 'Prospective study of 18FDG-PET in the detection and management of patients with lymph node metastases to the neck from an unknown primary tumor. Results from the DAHANCA-13 study', 'Head Neck', 2008, '30(4):471-8', '10.1002/hed.20734', ''),
    21674668: ('Rudmik L, Lau HY, Matthews TW, et al', 'Clinical utility of PET/CT in the evaluation of head and neck squamous cell carcinoma with an unknown primary: a prospective clinical trial', 'Head Neck', 2011, '33(7):935-40', '10.1002/hed.21566', ''),
    31714611: ('Di Maio P, Iocca O, De Virgilio A, et al', 'Narrow band imaging in head and neck unknown primary carcinoma: A systematic review and meta-analysis', 'Laryngoscope', 2020, '130(7):1692-1700', '10.1002/lary.28350', ''),
    30575162: ('Di Maio P, Iocca O, De Virgilio A, et al', 'Role of palatine tonsillectomy in the diagnostic workup of head and neck squamous cell carcinoma of unknown primary origin: A systematic review and meta-analysis', 'Head Neck', 2019, '41(4):1112-1121', '10.1002/hed.25522', ''),
    30926070: ('Farooq S, Khandavilli S, Dretzke J, et al', 'Transoral tongue base mucosectomy for the identification of the primary site in the work-up of cancers of unknown origin: Systematic review and meta-analysis', 'Oral Oncol', 2019, '91:97-106', '10.1016/j.oraloncology.2019.02.018', ''),
    31064689: ('Meccariello G, Cammaroto G, Ofo E, et al', 'The emerging role of trans-oral robotic surgery for the detection of the primary tumour site in patients with head-neck unknown primary cancers: A meta-analysis', 'Auris Nasus Larynx', 2019, '46(5):663-671', '10.1016/j.anl.2019.04.007', ''),
    35144209: ('Al-Lami A, Gao C, Saddiq M, et al', 'Reducing the unknowns: A systematic review &amp; meta-analysis of the effectiveness of trans-oral surgical techniques in identifying head and neck primary cancer in carcinoma unknown primary', 'Oral Oncol', 2022, '126:105748', '10.1016/j.oraloncology.2022.105748', ''),
    38980583: ('Gupta KK, Khan H, Mughal Z, et al', 'Primary Tumour Detection in Carcinoma of Unknown Primary with Transoral Robotic Surgery (TORS) Tongue Base Mucosectomy: A Meta-analysis', 'Ann Surg Oncol', 2024, '31(9):6065-6076', '10.1245/s10434-024-15758-z', ''),
    39560574: ('Wang D, Zou T, Gao T, et al', 'Diagnosis and prognosis of different methods of tongue base mucosectomy for occult head and neck cancer: A systematic review and meta-analysis', 'Medicine (Baltimore)', 2024, '103(46):e40250', '10.1097/MD.0000000000040250', 'PMC11576005'),
    39854869: ('Charlton A, Mughal Z, Sharin F, et al', 'Prevalence of synchronous bilateral/contralateral tonsil carcinoma: A systematic review and meta-analysis', 'Oral Oncol', 2025, '162:107180', '10.1016/j.oraloncology.2025.107180', ''),
    38773941: ('Thomas R, Kelemen N, Molena E, et al', 'Indications for oropharyngeal biopsy in head and neck squamous cell carcinoma of unknown primary: A systematic review (HNSCCUP)', 'Clin Otolaryngol', 2024, '49(5):552-566', '10.1111/coa.14168', ''),
    38664927: ('Bowe CM, Garg M', 'The role of non-oropharyngeal biopsies in head and neck squamous cell carcinoma of unknown primary: A systematic review', 'Clin Otolaryngol', 2024, '49(5):531-537', '10.1111/coa.14157', ''),
    37846889: ('Madani G, Arain Z, Awad Z', 'The radiological unknown primary of the head and neck: Recommendations for imaging strategies based on a systematic review', 'Clin Otolaryngol', 2024, '49(1):16-28', '10.1111/coa.14111', ''),
    39779315: ('Hardman JC, Constable J, Williamson A, et al', 'Investigations for Suspected Head and Neck Squamous Cell Carcinoma of Unknown Primary (HNSCCUP): A National Cohort Study', 'Clin Otolaryngol', 2025, '50(3):462-473', '10.1111/coa.14272', ''),
    38602692: ('de Almeida JR, Martino R, Hosni A, et al', 'Transoral Robotic Surgery and Radiation Volume Deintensification in Unknown Primary Squamous Cell Carcinoma of the Neck: The Phase 2 FIND Nonrandomized Controlled Trial', 'JAMA Otolaryngol Head Neck Surg', 2024, '150(6):463-471', '10.1001/jamaoto.2024.0423', 'PMC11009865'),
    40719095: ('Tzelnick S, Metser U, Yu E, et al', 'PET-CT Test Properties for HPV Positive Unknown Primary of the Neck: A FIND Trial Correlative Study', 'Head Neck', 2025, '47(12):3394-3400', '10.1002/hed.28238', ''),
    32239774: ('Kubik MW, Channir HI, Rubek N, et al', 'TORS Base-of-Tongue Mucosectomy in Human Papilloma Virus-Negative Carcinoma of Unknown Primary', 'Laryngoscope', 2021, '131(1):78-81', '10.1002/lary.28617', ''),
    42547961: ('Jain PV, Khanal B, Kekatpure V, et al', 'Role of Tonsillectomy in Cervical Squamous Cell Carcinoma With Unknown Primary in Human Papillomavirus-Negative Patients: A Prospective Observational Study', 'Asia Pac J Clin Oncol', 2026, '', '10.1111/ajco.70150', ''),
    38127339: ("Hardman JC, Harrington K, O'Leary B, et al", 'Step Serial Sectioning in Head and Neck Squamous Cell Carcinoma of Unknown Primary', 'JAMA Otolaryngol Head Neck Surg', 2024, '150(2):118-126', '10.1001/jamaoto.2023.3993', 'PMC10853833'),
    39298177: ('Ferrandino RM, Barlow J, Gold B, et al', 'Diagnostic Accuracy of Circulating Tumor HPV DNA Testing in Patients With a Lateral Neck Mass', 'JAMA Otolaryngol Head Neck Surg', 2024, '150(12):1089-96', '10.1001/jamaoto.2024.2702', 'PMC11413757'),
    38628671: ('Kais A, Santiago SP, Han PC, et al', 'Human papillomavirus circulating tumor DNA: a diagnostic tool in squamous cell carcinoma of unknown primary-a pilot study', 'Front Oncol', 2024, '14:1376595', '10.3389/fonc.2024.1376595', 'PMC11018957'),
    34486724: ('Tanaka H, Suzuki M, Takemoto N, et al', 'Performance of oral HPV DNA, oral HPV mRNA and circulating tumor HPV DNA in the detection of HPV-related oropharyngeal cancer and cancer of unknown primary', 'Int J Cancer', 2022, '150(1):174-186', '10.1002/ijc.33798', 'PMC9290341'),
    38272706: ('Gu B, Yang Z, Du X, et al', 'Imaging of Tumor Stroma Using 68Ga-FAPI PET/CT to Improve Diagnostic Accuracy of Primary Tumors in Head and Neck Cancer of Unknown Primary: A Comparative Imaging Trial', 'J Nucl Med', 2024, '65(3):365-371', '10.2967/jnumed.123.266556', 'PMC10924163'),
    41451817: ('Jansen RW, Martens RM, Abdulrahman O, et al', 'Efficacy of Multimodal Work-Up of Head and Neck Squamous Cell Carcinoma Lymph Node Metastasis of Unknown Primary', 'Head Neck', 2026, '48(6):1426-1436', '10.1002/hed.70147', 'PMC13155188'),
    42059064: ('Townes TG, Martinez J, Gross ND, et al', "A Standardized Algorithm's Impact on Primary Detection in Head and Neck Carcinoma of Unknown Primary", 'Otolaryngol Head Neck Surg', 2026, '175(2):385-393', '10.1002/ohn.70265', 'PMC13417944'),
    40148848: ('Bastit V, Lequesne J, Leconte A, et al', 'Effectiveness of bilateral tongue base mucosectomy by transoral robotic surgery or transoral laser microsurgery in combination with tonsillectomy in identifying head and neck primary cancer of unknown primary: a randomized phase 2 protocol (RoboCUP trial)', 'BMC Cancer', 2025, '25(1):551', '10.1186/s12885-025-13913-7', 'PMC11948765'),
    33734438: ('Boeker R, Stromberger C, Heiland M, et al', 'Carcinoma of Unknown Primary and the 8th Edition TNM Classification for Head and Neck Cancer', 'Laryngoscope', 2021, '131(9):E2534-E2542', '10.1002/lary.29499', ''),
    42261202: ('Brierley JD, Van Eycken LJ, Giuliani ME, et al', 'The 9th Edition of the UICC TNM Classification of Malignant Tumours: Updates and Rationale for Change', 'Int J Cancer', 2026, '159(7):1588-1601', '10.1002/ijc.70561', 'PMC13432304'),
    41543592: ('Sauter C, Laban S, Hoffmann TK, et al', '[The 9th edition of the UICC Cancer Staging Manual : Updates in otorhinolaryngology, head and neck surgery]', 'HNO', 2026, '74(10):673-677', '10.1007/s00106-026-01724-6', 'PMC13615012'),
    39388190: ('Pan JJ, Mai HQ, Ng WT, et al', 'Ninth Version of the AJCC and UICC Nasopharyngeal Cancer TNM Staging Classification', 'JAMA Oncol', 2024, '10(12):1627-35', '10.1001/jamaoncol.2024.4354', 'PMC11581663'),
    40338536: ('Huang SH, Su J, Koyfman SA, et al', 'A Proposal for HPV-Associated Oropharyngeal Carcinoma in the Ninth Edition Clinical TNM Classification', 'JAMA Otolaryngol Head Neck Surg', 2025, '151(7):655-664', '10.1001/jamaoto.2025.0848', 'PMC12062977'),
    22538837: ('Balaker AE, Abemayor E, Elashoff D, et al', 'Cancer of unknown primary: does treatment modality make a difference?', 'Laryngoscope', 2012, '122(6):1279-82', '10.1002/lary.22424', ''),
    27791201: ('Liu X, Li D, Li N, et al', 'Optimization of radiotherapy for neck carcinoma metastasis from unknown primary sites: a meta-analysis', 'Oncotarget', 2016, '7(48):78736-78746', '10.18632/oncotarget.12852', 'PMC5346673'),
    39753047: ('Nielsen SB, Lyhne NM, Andersen M, et al', 'Management of head and neck cancer of unknown primary: A phase IV study by DAHANCA', 'Eur J Cancer', 2025, '216:115211', '10.1016/j.ejca.2024.115211', ''),
    41016667: ('Nielsen SB, Kristensen MH, Holm AIS, et al', 'Failure pattern and salvage in head and neck cancer of unknown primary: A national study by DAHANCA', 'Radiother Oncol', 2025, '213:111162', '10.1016/j.radonc.2025.111162', ''),
    38766691: ('Hardman JC, Constable J, Dobbs S, et al', 'Survival outcomes in head and neck squamous cell carcinoma of unknown primary: A national cohort study', 'Clin Otolaryngol', 2024, '49(5):604-620', '10.1111/coa.14167', ''),
    34377181: ('Axelsson L, Holmberg E, Nyman J, et al', 'Swedish National Multicenter Study on Head and Neck Cancer of Unknown Primary: Prognostic Factors and Impact of Treatment on Survival', 'Int Arch Otorhinolaryngol', 2021, '25(3):e433-e442', '10.1055/s-0040-1712106', 'PMC8321641'),
    34067697: ('Abu-Shama Y, Salleron J, Carsuzaa F, et al', 'Impact of Neck Dissection in Head and Neck Squamous Cell Carcinomas of Unknown Primary', 'Cancers (Basel)', 2021, '13(10):2416', '10.3390/cancers13102416', 'PMC8156697'),
    23996575: ('Demiroz C, Vainshtein JM, Koukourakis GV, et al', 'Head and neck squamous cell carcinoma of unknown primary: neck dissection and radiotherapy or definitive radiotherapy', 'Head Neck', 2014, '36(11):1589-1595', '10.1002/hed.23479', 'PMC4241546'),
    30151832: ('Cheraghlou S, Torabi SJ, Husain ZA, et al', 'HPV status in unknown primary head and neck cancer: Prognosis and treatment outcomes', 'Laryngoscope', 2019, '129(3):684-691', '10.1002/lary.27475', ''),
    20933340: ('Chen AM, Farwell DG, Lau DH, et al', 'Radiation therapy in the management of head-and-neck cancer of unknown primary origin: how does the addition of concurrent chemotherapy affect the therapeutic ratio?', 'Int J Radiat Oncol Biol Phys', 2011, '81(2):346-52', '10.1016/j.ijrobp.2010.06.031', ''),
    12881397: ('Argiris A, Smith SM, Stenson K, et al', 'Concurrent chemoradiotherapy for N2 or N3 squamous cell carcinoma of the head and neck from an occult primary', 'Ann Oncol', 2003, '14(8):1306-11', '10.1093/annonc/mdg330', ''),
    16933316: ('Shehadeh NJ, Ensley JF, Kucuk O, et al', 'Benefit of postoperative chemoradiotherapy for patients with unknown primary squamous cell carcinoma of the head and neck', 'Head Neck', 2006, '28(12):1090-8', '10.1002/hed.20470', ''),
    34026656: ('Wichmann G, Willner M, Kuhnt T, et al', 'Standardized Diagnostics Including PET-CT Imaging, Bilateral Tonsillectomy and Neck Dissection Followed by Risk-Adapted Post-Operative Treatment Favoring Radio-Chemotherapy Improve Survival of Neck Squamous Cell Carcinoma of Unknown Primary Patients', 'Front Oncol', 2021, '11:682088', '10.3389/fonc.2021.682088', 'PMC8138574'),
    41299003: ('Jin Q, Zhang X, Yuan J, et al', "Breaking New Ground in Cervical Metastatic Carcinoma of Unknown Primary: Neoadjuvant Immunochemotherapy's Pathologic Regression and Survival Advantage", 'Ann Surg Oncol', 2026, '33(3):2493-2502', '10.1245/s10434-025-18739-y', ''),
    40312871: ('Gao X, Fu S, Yang C, et al', 'Evaluation of Efficacy of Neoadjuvant Immunochemotherapy for Cervical Metastatic Squamous Cell Carcinoma of Unknown Primary', 'Cancer Med', 2025, '14(9):e70869', '10.1002/cam4.70869', 'PMC12045924'),
    39800989: ('Takhar A, Wilkie MD, Srinivasan D, et al', 'Head and Neck Squamous Cell Carcinoma of Unknown Primary-Who Can Be Offered Surgery as the Sole Treatment Modality? A Systematic Review', 'Clin Otolaryngol', 2025, '50(3):399-414', '10.1111/coa.14279', ''),
    11891955: ('Iganej S, Kagan R, Anderson P, et al', 'Metastatic squamous cell carcinoma of the neck from an unknown primary: management options and patterns of relapse', 'Head Neck', 2002, '24(3):236-46', '10.1002/hed.10017', ''),
    41031644: ('Barrett TF, Boukind A, Enin K, et al', 'Long-Term Outcomes of Patients With HPV+ Unknown Primary Squamous Cell Carcinoma Treated With Transoral Surgery', 'Otolaryngol Head Neck Surg', 2025, '173(6):1414-1420', '10.1002/ohn.70029', ''),
    40799137: ('Gobillot TA, Weinstein G, Cao A, et al', 'Outcomes of HPV+ Oropharyngeal Carcinoma of Unknown Primary Following Transoral Robotic Surgery', 'Laryngoscope', 2025, '135(12):4707-4715', '10.1002/lary.32449', 'PMC12706573'),
    41355498: ('Daoud GE, Burnham AJ, Vettikattu NT, et al', 'Minimizing Chemoradiation Using a Surgical Algorithm for HPV-Associated Cancer of Unknown Primary', 'Head Neck', 2026, '48(5):1235-1240', '10.1002/hed.70124', ''),
    40886425: ('Barrett TF, Apicelli AJ, Ramadan S, et al', 'Management of HPV+ head and neck squamous cell carcinoma with unknown primary in the era of treatment de-escalation', 'Oral Oncol', 2025, '169:107631', '10.1016/j.oraloncology.2025.107631', 'PMC13556924'),
    31953927: ('Dou S, Li R, Zhang L, et al', 'Long-term results of elective mucosal irradiation for head and neck cancer of unknown primary in Chinese population: The EMICUP study', 'Cancer Med', 2020, '9(5):1712-1720', '10.1002/cam4.2856', 'PMC7050068'),
    27180092: ('Richards TM, Bhide SA, Miah AB, et al', 'Total Mucosal Irradiation with Intensity-modulated Radiotherapy in Patients with Head and Neck Carcinoma of Unknown Primary: A Pooled Analysis of Two Prospective Studies', 'Clin Oncol (R Coll Radiol)', 2016, '28(9):e77-e84', '10.1016/j.clon.2016.04.035', ''),
    31411747: ('Grewal AS, Rajasekaran K, Cannady SB, et al', 'Pharyngeal-sparing radiation for head and neck carcinoma of unknown primary following TORS assisted work-up', 'Laryngoscope', 2020, '130(3):691-697', '10.1002/lary.28200', ''),
    28797451: ('Patel SA, Parvathaneni A, Parvathaneni U, et al', 'Post-operative therapy following transoral robotic surgery for unknown primary cancers of the head and neck', 'Oral Oncol', 2017, '72:150-156', '10.1016/j.oraloncology.2017.07.019', ''),
    34285950: ('Sherry AD, Pasalic D, Gunn GB, et al', 'Proton Beam Therapy for Head and Neck Carcinoma of Unknown Primary: Toxicity and Quality of Life', 'Int J Part Ther', 2021, '8(1):234-247', '10.14338/IJPT-20-00034.1', 'PMC8270080'),
    37815913: ('Holm AIS, Elstrøm UV, Nielsen SB, et al', 'Dose planning study of proton versus photon radiotherapy for head and neck squamous cell carcinoma of unknown primary in the primary and recurrent setting', 'Acta Oncol', 2023, '62(11):1412-1417', '10.1080/0284186X.2023.2263156', ''),
    41253268: ('Peters AL, Poon WY, Walters S, et al', 'Involved Neck Only Versus Mucosal Radiation Therapy for Head and Neck Squamous Cell Cancer of Unknown Primary (HNSCCUP): A National Retrospective Multicenter Cohort Study', 'Int J Radiat Oncol Biol Phys', 2026, '125(2):404-417', '10.1016/j.ijrobp.2025.11.013', ''),
    30826659: ('Pflumio C, Troussier I, Sun XS, et al', 'Unilateral or bilateral irradiation in cervical lymph node metastases of unknown primary? A retrospective cohort study', 'Eur J Cancer', 2019, '111:69-81', '10.1016/j.ejca.2019.01.004', ''),
    33845043: ('Brenet E, Philouze P, Schiffler C, et al', 'Influence of postoperative radiotherapy target volumes in unilateral head and neck carcinoma of unknown primary: A multicentric study using propensity score', 'Radiother Oncol', 2021, '160:1-8', '10.1016/j.radonc.2021.04.002', ''),
    31737971: ('Podeur F, Pommier P, Crozes C, et al', 'Management of unilateral head and neck carcinoma of unknown primary: Retrospective analysis of the impact of postoperative radiotherapy target volumes', 'Head Neck', 2020, '42(2):302-311', '10.1002/hed.26007', ''),
    30659688: ('Le NS, Janik S, Simmel H, et al', 'Bilateral vs ipsilateral adjuvant radiotherapy in patients with cancer of unknown primary of the head and neck: An analysis of the clinical outcome and radiation-induced side effects', 'Head Neck', 2019, '41(6):1785-1794', '10.1002/hed.25637', ''),
    33869753: ('Berzenji D, Monserez DA, Verduijn GM, et al', 'Treatment of head and neck carcinoma of unknown primary: Cracking a nut with a sledgehammer?', 'Laryngoscope Investig Otolaryngol', 2021, '6(2):211-218', '10.1002/lio2.539', 'PMC8035952'),
    32501648: ('Poon WY, Thomson M, McLoone P, et al', 'Comparative cohort study of volumetric modulated arc therapy for squamous cell cancer of unknown primary in the head and neck-Involved neck only versus mucosal irradiation', 'Clin Otolaryngol', 2020, '45(6):847-852', '10.1111/coa.13593', ''),
    38192301: ('Oebel L, Mayer A, Kaufmann J, et al', 'Is bilateral radiotherapy necessary for patients with unilateral squamous cell carcinoma of unknown primary of the head and neck region?', 'Clin Transl Radiat Oncol', 2024, '45:100713', '10.1016/j.ctro.2023.100713', 'PMC10772399'),
    34245371: ('Li R, Liao K, Wei Z, et al', 'The prognostic role of radiotherapy and radiotherapy target in cervical lymph node metastatic squamous cell carcinoma with unknown primary: a retrospective study', 'J Cancer Res Clin Oncol', 2022, '148(6):1437-1445', '10.1007/s00432-021-03724-1', 'PMC11801032'),
    29481710: ('Tiong A, Rischin D, Young RJ, et al', 'Unilateral radiotherapy treatment for p16/human papillomavirus-positive squamous cell carcinoma of unknown primary in the head and neck', 'Laryngoscope', 2018, '128(9):2076-2083', '10.1002/lary.27131', ''),
    35905781: ('Ghatasheh H, Huang SH, Su J, et al', 'Evaluation of risk-tailored individualized selection of radiation therapy target volume for head and neck carcinoma of unknown primary', 'Radiother Oncol', 2022, '175:56-64', '10.1016/j.radonc.2022.07.016', ''),
    42662753: ('Allaf M, Diederich L, Buchali A, et al', 'Comparable Outcomes Without Routine Pan-mucosal Irradiation in Head and Neck Carcinoma of Unknown Primary', 'Adv Radiat Oncol', 2026, '11(11):102130', '10.1016/j.adro.2026.102130', 'PMC13520607'),
    42666021: ('Harris P, Mabrouki DE, Nguyen-Tan FP, et al', 'Head and Neck Lymph Node Metastases From Cancer of Unknown Primary: Outcomes From p16-Guided Mucosal Radiotherapy', 'Head Neck', 2026, '', '10.1002/hed.70431', ''),
    29247568: ('Chen AM, Meshman J, Hsu S, et al', 'Oropharynx-directed ipsilateral irradiation for p16-positive squamous cell carcinoma involving the cervical lymph nodes of unknown primary origin', 'Head Neck', 2018, '40(2):227-232', '10.1002/hed.24906', ''),
    28622886: ('Hu KS, Mourad WF, Gamez ME, et al', 'Five-year outcomes of an oropharynx-directed treatment approach for unknown primary of the head and neck', 'Oral Oncol', 2017, '70:14-22', '10.1016/j.oraloncology.2017.05.001', ''),
    41426171: ('Laskar SG, Manjali JJ, Budrukkar A, et al', 'Patterns of Failure in Head and Neck Carcinoma of Unknown Primary: Insights from a Tobacco-Associated Cancer Cohort', 'South Asian J Cancer', 2025, '14(2):352-359', '10.1055/s-0045-1806744', 'PMC12714480'),
    38545823: ('Iqbal MS, Jackson M, Paterson C', 'Radiotherapy to the neck after neck dissection for head and neck squamous cell carcinoma from an unknown primary: A narrative review', 'Clin Otolaryngol', 2024, '49(4):376-383', '10.1111/coa.14155', ''),
    30196912: ('Cabrera Rodríguez J, Cacicedo J, Giralt J, et al', 'GEORCC recommendations on target volumes in radiotherapy for Head Neck Cancer of Unkown Primary', 'Crit Rev Oncol Hematol', 2018, '130:51-59', '10.1016/j.critrevonc.2018.07.006', ''),
    30852793: ('Trignani M, Argenone A, Di Biase S, et al', 'Inter-observer variability of clinical target volume delineation in definitive radiotherapy of neck lymph node metastases from unknown primary. A cooperative study of the Italian Association of Radiotherapy and Clinical Oncology (AIRO) Head and Neck Group', 'Radiol Med', 2019, '124(7):682-692', '10.1007/s11547-019-01006-y', ''),
    29338089: ('Kamal M, Mohamed ASR, Fuller CD, et al', 'Outcomes of patients diagnosed with carcinoma metastatic to the neck from an unknown primary source and treated with intensity-modulated radiation therapy', 'Cancer', 2018, '124(7):1415-1427', '10.1002/cncr.31235', 'PMC11362832'),
    33083655: ('Kamal M, Mohamed ASR, Fuller CD, et al', 'Patterns of Failure After Intensity Modulated Radiation Therapy in Head and Neck Squamous Cell Carcinoma of Unknown Primary: Implication of Elective Nodal and Mucosal Dose Coverage', 'Adv Radiat Oncol', 2020, '5(5):929-935', '10.1016/j.adro.2020.04.025', 'PMC7557124'),
    25581274: ('Cuaron J, Rao S, Wolden S, et al', 'Patterns of failure in patients with head and neck carcinoma of unknown primary treated with radiation therapy', 'Head Neck', 2016, '38 Suppl 1(Suppl 1):E426-31', '10.1002/hed.24013', 'PMC5508510'),
    30620435: ('LaVigne AW, Margalit DN, Rawal B, et al', 'IMRT-based treatment of unknown primary malignancy of the head and neck: Outcomes and improved toxicity with decreased mucosal dose and larynx sparing', 'Head Neck', 2019, '41(4):959-966', '10.1002/hed.25531', ''),
    28370570: ('de Ridder M, Klop M, Hamming-Vrieze O, et al', 'Unknown primary head and neck squamous cell carcinoma in the era of fluorodeoxyglucose-positron emission tomography/CT and intensity-modulated radiotherapy', 'Head Neck', 2017, '39(7):1382-1391', '10.1002/hed.24762', ''),
    21177045: ('Sher DJ, Balboni TA, Haddad RI, et al', 'Efficacy and toxicity of chemoradiotherapy using intensity-modulated radiotherapy for unknown primary of head and neck', 'Int J Radiat Oncol Biol Phys', 2011, '80(5):1405-11', '10.1016/j.ijrobp.2010.04.029', ''),
    18258383: ('Madani I, Vakaet L, Bonte K, et al', 'Intensity-modulated radiotherapy for cervical lymph node metastases from unknown primary cancer', 'Int J Radiat Oncol Biol Phys', 2008, '71(4):1158-66', '10.1016/j.ijrobp.2007.11.059', ''),
    20421143: ('Chen AM, Li BQ, Farwell DG, et al', 'Improved dosimetric and clinical outcomes with intensity-modulated radiotherapy for head-and-neck cancer of unknown primary origin', 'Int J Radiat Oncol Biol Phys', 2011, '79(3):756-62', '10.1016/j.ijrobp.2009.11.020', ''),
    27812692: ('Hosni A, Dixon PR, Rishi A, et al', 'Radiotherapy Characteristics and Outcomes for Head and Neck Carcinoma of Unknown Primary vs T1 Base-of-Tongue Carcinoma', 'JAMA Otolaryngol Head Neck Surg', 2016, '142(12):1208-1215', '10.1001/jamaoto.2016.3083', ''),
    26351351: ('Galloway TJ, Ridge JA', 'Management of Squamous Cancer Metastatic to Cervical Nodes With an Unknown Primary Site', 'J Clin Oncol', 2015, '33(29):3328-37', '10.1200/JCO.2015.61.0063', ''),
    37844736: ('Chen AM', 'Management of unknown primary head and neck cancer with radiation therapy in the era of human papillomavirus (HPV): No longer cutting down the tree to get an apple', 'Radiother Oncol', 2023, '189:109952', '10.1016/j.radonc.2023.109952', ''),
    40961759: ('Musset X, Troussier I, Delaby N, et al', 'Management of cervical lymphadenopathies of unknown primary cancer', 'Cancer Radiother', 2025, '29(7-8):104721', '10.1016/j.canrad.2025.104721', ''),
    37103581: ('Fritz C, Ng JJ, Harris J, et al', 'Clinical practice guidelines for management of head and neck squamous cell carcinoma of unknown primary: an AGREE II appraisal', 'Eur Arch Otorhinolaryngol', 2023, '280(9):4195-4204', '10.1007/s00405-023-07997-9', ''),
    32324430: ('Maghami E, Ismaila N, Alvarez A, et al', 'Diagnosis and Management of Squamous Cell Carcinoma of Unknown Primary in the Head and Neck: ASCO Guideline', 'J Clin Oncol', 2020, '38(22):2570-2596', '10.1200/JCO.20.00275', ''),
    38482835: ('Homer JJ, Winter SC, Abbey EC, et al', 'Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition', 'J Laryngol Otol', 2024, '138(S1):S1-S224', '10.1017/S0022215123001615', ''),
    33239190: ('Machiels JP, René Leemans C, Golusinski W, et al', 'Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up', 'Ann Oncol', 2020, '31(11):1462-1475', '10.1016/j.annonc.2020.07.011', ''),
    39933131: ('Holsinger FC, Ismaila N, Adkins DR, et al', 'Transoral Robotic Surgery in the Multidisciplinary Care of Patients With Oropharyngeal Squamous Cell Carcinoma: ASCO Guideline', 'J Clin Oncol', 2025, '43(11):1369-1392', '10.1200/JCO-24-02755', ''),
    27841129: ('Mackenzie K, Watson M, Jankowska P, et al', 'Investigation and management of the unknown primary with metastatic neck disease: United Kingdom National Multidisciplinary Guidelines', 'J Laryngol Otol', 2016, '130(S2):S170-S175', '10.1017/S0022215116000591', 'PMC4873921'),
    39077817: ('Paleri V, Hardman J, Roques T, et al', 'Management of Head Neck Squamous Cell Cancer From an Unknown Primary: Systematic Reviews and National Audit Outcome Data to Generate National Guidelines', 'Clin Otolaryngol', 2024, '49(6):837-841', '10.1111/coa.14204', ''),
    20207504: ('Frank SJ, Rosenthal DI, Petsuksiri J, et al', 'Intensity-modulated radiotherapy for cervical node squamous cell carcinoma metastases from unknown head-and-neck primary site: M. D. Anderson Cancer Center outcomes and patterns of failure', 'Int J Radiat Oncol Biol Phys', 2010, '78(4):1005-10', '10.1016/j.ijrobp.2009.09.006', ''),
    28335889: ('Schroeder L, Boscolo-Rizzo P, Dal Cin E, et al', 'Human papillomavirus as prognostic marker with rising prevalence in neck squamous cell carcinoma of unknown primary: A retrospective multicentre study', 'Eur J Cancer', 2017, '74:73-81', '10.1016/j.ejca.2016.12.020', ''),
    10799723: ('Grau C, Johansen LV, Jakobsen J, et al', 'Cervical lymph node metastases from unknown primary tumours. Results from a national survey by the Danish Society for Head and Neck Oncology', 'Radiother Oncol', 2000, '55(2):121-9', '10.1016/s0167-8140(00)00172-9', ''),
    9128954: ('Reddy SP, Marks JE', 'Metastatic carcinoma in the cervical lymph nodes from an unknown primary site: results of bilateral neck plus mucosal irradiation vs. ipsilateral neck irradiation', 'Int J Radiat Oncol Biol Phys', 1997, '37(4):797-802', '10.1016/s0360-3016(97)00025-4', ''),
}


def first(p):
    """Surname of the first author."""
    return CIT[p][0].split(",")[0].rsplit(" ", 1)[0]


def cit(p):
    """Full citation with links."""
    au, ti, jo, yr, vol, doi, pmc = CIT[p]
    dot = "" if ti.endswith("?") else "."
    return f"{au}. {ti}{dot} {jo} {yr}{(';' + vol) if vol else ' (online first)'}." + sp(PL(ti, first(p), yr, pmid=p, doi=doi))


def ab(p, label=None):
    return ((label + ": " if label else "") + "PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{p}/")


def full(p, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{CIT[p][6]}/")


def g(p, label):
    return GR(label, CIT[p][1], first(p), CIT[p][3], pmid=p)


def link(p, label=None):
    """Short linked reference for tables."""
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{p}/", label or f"{first(p)} {CIT[p][3]}")


# ================================================================= Epidemiology: HPV

HPV_META = E("Pinborg 2025: p16 and HPV status and survival", "strictly defined unknown primary (primary not found), by p16 and HPV status", [
    "Systematic review and meta-analysis, 12 studies, 864 patients.",
    cit(40448922),
    ("Outcomes:", [
        "Pooled prevalence: HPV+/p16+ 23% (95% CI 14-33%); HPV-/p16- 50% (32-67%); HPV-/p16+ 13% (6-19%); HPV+/p16- 6% (1-10%).",
        "OS: p16+ vs p16- HR 0.37 (0.17-0.78); HPV+ vs HPV- HR 0.35 (0.19-0.64); double positive vs double negative HR 0.24 (0.12-0.50).",
    ]),
    "Conclusion: HPV and p16 are each favourable prognostic markers and are often discordant; the data (one study of 103 patients compared all four groups) do not yet support four separate risk groups.",
], read=[ab(40448922)], tags=[META, ABS])

HPV_PREV = E("How often HPV-related: Boscolo-Rizzo 2015 and later cohorts", "neck node metastasis, initial vs definitive unknown primary", [
    "Systematic review of 18 retrospective cohorts, 659 patients. Median prevalence overall: HPV DNA 37.0%, p16 48.5%, both 36.0%; in patients labelled unknown primary only at first presentation: 81.8%, 86.2% and 80.8%.",
    cit(26358913),
    "Germany, Italy and Spain, 180 patients: 16% HPV-driven by viral mRNA plus a second marker, rising from 9% (1998-2004) to 23% (2005-2014), p=0.007; better OS and PFS (p&le;0.008). " + cit(28335889),
    "Karolinska (Sweden), 128 patients tested 2000-2024: HPV DNA-negative disease did badly whatever the p16 result; the authors prefer HPV DNA to p16 where only one test can be done. " + cit(42734252),
    "In the UK national cohort (2015-2019) 65.7% of patients treated as unknown primary were HPV positive (see Treatment Overview).",
], read=[ab(26358913, "Boscolo-Rizzo"), ab(28335889, "Schroeder"), ab(42734252, "Jortso")], tags=[SR, ABS])

NCDB_DET = E("NCDB 2004-2019 (USA; Kalavacherla)", "unknown primary vs detected oropharyngeal primary", [
    "Registry analysis, 81,053 unknown primary and oropharyngeal cases; matched by clinical nodal disease and HPV status.",
    cit(38039876),
    "Outcomes: detected primary vs unknown primary, HR for death 0.85 in HPV-positive and 0.87 in HPV-negative disease (both p&lt;0.001). Lower odds of detection in women (OR 0.95), Black (0.82) and Asian (0.7) patients.",
    "Conclusion: finding the primary was associated with better survival whatever the HPV status. The comparison is not randomised, and stage migration or selection cannot be excluded.",
], read=[ab(38039876)], tags=[REG, ABS])

# ================================================================= Natural history: nodal pattern

EBV = E("EBV-positive neck nodes: where the primary turns out to be (Luo 2019, China)", "269 patients with EBV-positive cervical node metastasis", [
    cit(30926066),
    "Primary site: nasopharynx 51.7%, salivary gland 24.5%, lung 7.8%, oropharynx 3.3%, nasal cavity or maxilla 3.3%; none found in 15 patients (5.6%). Lung and liver primaries went to the lower neck (levels IV-VI).",
    "Of 13 unknown-primary patients who had no prophylactic nasopharyngeal irradiation, one developed nasopharyngeal carcinoma.",
    "Conclusion: an EBV-positive node does not prove a nasopharyngeal origin, so the T0 nasopharyngeal label needs care.",
], read=[ab(30926066)], tags=[RETRO, ABS])

RPN = E("Retropharyngeal nodes: Princess Margaret 2000-2014", "radiologically positive retropharyngeal nodes, 68 patients", [
    cit(29909891),
    "7 of 68 (10.3%) had suspicious retropharyngeal nodes; this did not affect recurrence or OS. Radiological extracapsular spread predicted locoregional (p=0.023) and distant recurrence (p=0.0066) and, with matted nodes, OS.",
], read=[ab(29909891)], tags=[RETRO, ABS])

# ================================================================= Work-up: imaging and pathology

PET = E("FDG PET/CT: meta-analysis and prospective studies", "detection of the primary after clinical examination and CT or MRI", [
    "Meta-analysis of PET/CT, 7 studies, 246 patients: detection rate 0.44 (95% CI 0.31-0.58), sensitivity 0.97 (0.63-0.99), specificity 0.68 (0.49-0.83). " + cit(23849685),
    "DAHANCA 13 (Denmark; prospective, 60 eligible patients): overall detection rate 29%; treatment changed in 25%; fewer false positives when PET came before panendoscopy. " + cit(18023031),
    "Prospective single-blinded trial (Rudmik), 20 patients: primary found in 25% without vs 55% with PET/CT (5 vs 11), p=0.03. " + cit(21674668),
    "FIND correlative study (Canada; prospective, 22 p16-positive patients with surgical pathology as reference): any FDG uptake gave sensitivity 53%, specificity 20%, positive predictive value 69%, negative predictive value 11%. The authors advise pathological confirmation, not PET alone, for treatment planning. " + cit(40719095),
    "The review by Rusthoven quoted below (16 studies, 302 patients, 1994-2003) also gives sensitivity 88.3%, specificity 74.9%, false positives in the tonsil 39.3%, and unsuspected regional or distant metastases in 27%.",
], read=[ab(23849685, "Zhu"), ab(18023031, "DAHANCA 13"), ab(21674668, "Rudmik"), ab(40719095, "FIND"), ab(15517576, "Rusthoven")], tags=[META, ABS])

FAPI = E("68Ga-FAPI vs FDG PET/CT (Fudan, China; Gu)", "same patients imaged with both tracers, primary not found or equivocal on examination and conventional imaging", [
    "Prospective comparative imaging trial, 91 patients, June 2020 - September 2022.",
    cit(38272706),
    "Outcomes (FAPI vs FDG): primaries detected 46 vs 17, p&lt;0.001; sensitivity 51% vs 25%, positive predictive value 98% vs 43%, accuracy 51% vs 19%. Management changed in 24%.",
    "Conclusion: FAPI PET/CT found more primaries than FDG PET/CT; single centre, not yet confirmed elsewhere.",
], read=[ab(38272706)], tags=[PRO, ABS])

NBI = E("Narrow band imaging (Di Maio 2020)", "primary not seen on examination and cross-sectional imaging", [
    "Systematic review and meta-analysis, 5 studies, 169 patients.",
    cit(31714611),
    "Outcomes: detection rate 0.35 (99% CI 0.18-0.53), 61 of 169 patients; sensitivity 0.83 (0.54-0.95), specificity 0.88 (0.55-0.97). The review reports 99%, not 95%, confidence intervals.",
], read=[ab(31714611)], tags=[META, ABS])

CTDNA = E("Circulating tumour HPV DNA", "diagnosis of HPV-related oropharyngeal cancer in patients with a neck mass", [
    "Prospective diagnostic study in one US health system, 138 adults with a lateral neck mass (47 HPV-related oropharyngeal cancers), December 2021 - June 2023: sensitivity 95.7% (95% CI 85.5-99.5%), specificity 97.8% (92.3-99.7%). " + cit(39298177),
    "Unknown primary only: sensitivity 90.9%, specificity 100% in a pilot study with 14 such patients (" + link(38628671) + "); 100% sensitivity for HPV16-related unknown primary in a series with 8 unknown primaries (95% CI 54-100%), where oral-rinse HPV DNA found 20% (" + link(34486724) + ").",
    "The assay shows that the disease is HPV related; it does not localise the primary. Numbers for true unknown primary are very small.",
], read=[ab(39298177, "Ferrandino"), ab(38628671, "Kais"), ab(34486724, "Tanaka")], tags=[PRO, ABS])

UK_INV = E("UK national cohort: diagnostic pathway (Hardman 2025)", "suspected unknown primary, all with FDG PET/CT, 57 centres", [
    "Retrospective cohort, 965 patients, 5 years from January 2015; 68.5% HPV related.",
    cit(39779315),
    ("Outcomes:", [
        "No primary on PET/CT in 49.8% (478 of 960). PET/CT with MRI found more primaries than PET/CT with CT (p=0.003).",
        "Yield of diagnostic surgery: ipsilateral tonsillectomy 18.7% (52 of 278), tongue base mucosectomy 15.4% (16 of 104), contralateral tonsillectomy 0.9% (2 of 234).",
        "Median time from referral to first treatment 92 days; 15.2% were treated within 62 days.",
    ]),
    "Conclusion: earlier PET/CT together with MRI may shorten the pathway; tongue base mucosectomy was more productive than contralateral tonsillectomy.",
], read=[ab(39779315)], tags=[RETRO, ABS])

# ================================================================= Work-up: surgery

TONSIL = E("Palatine tonsillectomy: two meta-analyses", "occult tonsil primary, and bilateral or contralateral disease", [
    "Di Maio 2019, 14 studies, 673 patients, 416 tonsillectomies: pooled detection rate 0.34 (99% CI 0.23-0.46); of 140 tonsil cancers 89% were ipsilateral, 1% contralateral and 10% synchronous bilateral. " + cit(30575162),
    "Charlton 2025, 13 retrospective studies, 2623 patients with tonsil cancer or unknown primary: synchronous contralateral tonsil cancer in 4% overall and 10% in unknown primary; the authors consider contralateral tonsillectomy generally warranted in unknown primary. " + cit(39854869),
    "HPV-negative disease: in a prospective Indian study of bilateral tonsillectomy (21 patients) the only tonsil primary was in a p16-positive patient (" + link(42547961) + ").",
], read=[ab(30575162, "Di Maio"), ab(39854869, "Charlton"), ab(42547961, "Jain")], tags=[META, ABS])

TBM = E("Tongue base mucosectomy by robotic or laser surgery: five meta-analyses", "primary not found on examination and imaging, with or without previous tonsillectomy", [
    "Farooq 2019, 21 studies: 78% (433 of 556) found by transoral surgery; tongue base mucosectomy found the primary in 53% (222 of 427), in 64% (95% CI 50-79%) after negative examination, imaging and PET/CT, and in 78% (41-92%) when tonsillectomy was negative too. Haemorrhage 4.9%. " + cit(30926070),
    "Meccariello 2019, 12 studies, 349 patients, robotic surgery: detection 70.8%, positive margins 19.4%. " + cit(31064689),
    "Al-Lami 2022, 30 studies, 777 patients: detection 64% (54-73%); 82% in HPV-positive vs 12% in HPV-negative disease; haemorrhage 5.3%. " + cit(35144209),
    "Gupta 2024, 9 studies, 235 patients, robotic mucosectomy: detection 66.2% (56.1-75.8%); 81.5% (60.8-96.4%) in HPV-positive vs 2.3% (0-45.7%) in HPV-negative disease; complications 11.4% (7.2-16.2%). " + cit(38980583),
    "Wang 2024, 20 studies: detection 60.7% (49.4-72%) with robotic and 75.7% (60.7-90.7%) with laser surgery; HPV positive 79% vs HPV negative 10%. " + cit(39560574),
    "HPV-negative disease alone, two centres, 23 patients with negative endoscopy, imaging and tonsillectomy: primary found in 3 (13.0%). " + cit(32239774),
    "Conclusion: high yield in HPV-positive and low yield in HPV-negative disease in every pooled analysis; the studies are small, mostly retrospective and overlap between reviews.",
], read=[ab(30926070, "Farooq"), ab(31064689, "Meccariello"), ab(35144209, "Al-Lami"), ab(38980583, "Gupta"), ab(39560574, "Wang"), ab(32239774, "Kubik")], tags=[META, ABS])

BIOPSY = E("Random biopsies: UK systematic reviews 2024", "blind biopsies vs tonsillectomy and mucosectomy", [
    "Oropharynx, 41 studies: random or deep biopsies found under 5% in most studies, against 34% for ipsilateral tonsillectomy and 64% for tongue base mucosectomy. " + cit(38773941),
    "Outside the oropharynx, 11 studies, 990 patients: random biopsies 0-9%, targeted biopsies 0.6-16.6%. The authors would not biopsy normal-looking mucosa, except the nasopharynx when the node is EBV positive. " + cit(38664927),
    "Imaging review, 28 studies: CT and MRI find up to 44% of occult primaries; PET/CT is the most sensitive test and should come before panendoscopy. " + cit(37846889),
], read=[ab(38773941, "Thomas"), ab(38664927, "Bowe"), ab(37846889, "Madani")], tags=[SR, ABS])

MOSES = E("MOSES (UK): step serial sectioning", "conventional histopathology vs step serial sectioning of mucosectomy and tonsillectomy specimens", [
    "Prospective multicentre cohort, 58 patients having tongue base mucosectomy, from November 2019.",
    cit(38127339),
    "Outcomes: primary found in 50.0% (95% CI 37.5-62.5%); 42.9% after a negative bilateral tonsillectomy. Step sectioning added one tumour; central review of the conventional slides found two missed primaries. Multifocal disease in 5 patients (8.6%), all HPV related and in the tongue base.",
    "Conclusion: step serial sectioning added much work and little yield; a second opinion on the slides may help more.",
], read=[ab(38127339)], tags=[PRO, ABS])

ALGO = E("Institutional algorithms for HPV-associated disease", "before vs after a standard work-up with robotic surgery", [
    "One US cancer centre (Townes), 139 PET-negative patients: after a standard algorithm (2022-2023) the primary was found in 88% vs 59% before (p=0.003); unilateral RT 78% vs 43.5% (p=0.002); surgery alone 21.2% vs 5.7%; no locoregional failure since. " + cit(42059064),
    "Jansen 2026, 79 patients 2019-2024: combined MRI, FDG PET, image-guided endoscopy and robotic surgery found 75% of primaries in HPV-positive and 39% in HPV-negative disease. " + cit(41451817),
], read=[ab(42059064, "Townes"), ab(41451817, "Jansen")], tags=[RETRO, ABS])

ROBOCUP = E("RoboCUP (France; NCT04767048)", "tonsillectomy with vs without bilateral tongue base mucosectomy (robotic or laser), negative full work-up", [
    "Randomised non-comparative phase II, 72 patients planned (36 per arm). Primary endpoint: proportion with a primary found. IMRT follows in both arms.",
    cit(40148848),
    "Status: recruiting; primary completion expected March 2029 (ClinicalTrials.gov, read 26 December 2026). No results.",
], read=[full(40148848), ("ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT04767048")], tags=["No results yet"])

# ================================================================= Staging

TNM9 = E("TNM ninth edition (UICC 2026; AJCC version 9): what changes for T0 neck nodes", "changes from the eighth edition described below", [
    ("Virus status still decides the table:", [
        "EBV-positive T0: staged as nasopharynx. Version 9 groups T1-2 N0-1 as stage I, T3 or N2 as II, T4 or N3 as III and M1 as IV; advanced radiological extranodal extension (into muscle, skin or neurovascular bundles) is now N3. EBV-positive unknown primary with N1 is therefore stage I (IB; II in the eighth edition).",
        "HPV-associated T0, clinical: cN1 ipsilateral nodes up to 6 cm, cN2 bilateral or contralateral up to 6 cm, cN3 over 6 cm; unequivocal imaging-detected extranodal extension raises the category by one. Stage I T0 N1, stage II T0 N2, stage III T0 N3, stage IV M1.",
        "HPV-associated T0, pathological: pN1a one node, pN1b two to four nodes, both without extranodal extension; pN2 one to four nodes with, or more than four without, extension; pN3 more than four with extension. Stage I T0 pN0-1, stage II T0 pN2-3.",
        "Virus-negative T0: categories and stage groups unchanged, but unequivocal imaging-detected extranodal extension now also defines cN3 (the eighth edition accepted clinical extension only).",
    ]),
    "Dates (USA): nasopharynx version 9 was implemented in 2025; HPV-associated oropharynx version 9 applies from 1 January 2026.",
    cit(42261202),
    cit(39388190),
    "Data behind the HPV clinical change, 2053 patients: " + cit(40338536),
    "The authors of the UICC paper stress that a lower stage does not mean that treatment can safely be reduced.",
], read=[full(42261202, "UICC paper, PMC full text"), full(41543592, "German summary (HNO 2026), PMC full text"), ab(39388190, "Nasopharynx version 9"),
         ("RSNA review of HPV version 9", "https://pubs.rsna.org/doi/10.1148/rycan.260013"),
         ("American College of Surgeons slides", "https://www.facs.org/media/wlmmwiz0/ajcc-staging-insights-into-new-2026-changes-and-clarification-of-staging-issues.pdf")])

TNM8VAL = E("Eighth edition tested in unknown primary (Boeker 2021)", "seventh vs eighth edition, 97 patients 2009-2018", [
    cit(33734438),
    "37.1% were p16 positive, 4.1% EBV positive and 66% had extranodal extension. With the eighth edition 86.1% of p16-positive patients were stage I and 56.1% of p16-negative patients stage IVB; stage predicted survival in both editions (p&lt;0.001).",
], read=[ab(33734438)], tags=[RETRO, ABS])

# ================================================================= Treatment overview

EORTC = E("EORTC 24001-22005 (international; NCT00047125): the only phase III radiotherapy trial, never completed", "ipsilateral neck RT vs both sides of the neck plus all pharyngolaryngeal mucosa", [
    "Randomised phase III, opened July 2002, 600 patients planned. Selective arm: ipsilateral levels I-V, 60 Gy in 30 fractions. Extensive arm: mucosa of nasopharynx, oropharynx, hypopharynx and larynx plus both sides of the neck, 50 Gy in 25 fractions, then 10 Gy to the ipsilateral neck. Primary endpoint: disease-free survival.",
    "Closed for very poor accrual; no results were posted or published. The registry still says \"completed\" (2004).",
    "No completed randomised trial of surgery, radiotherapy volume, dose or chemotherapy in this disease was found up to December 2026.",
], read=[("ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT00047125"), ("ICH GCP trial registry page", "https://ichgcp.net/clinical-trials-registry/NCT00047125"),
         full(29338089, "MD Anderson paper (accrual)"), full(38192301, "Mainz paper (accrual)")], tags=["No results"])

SUPERIOR = E("SUPERIOR (Canada; NCT06578871)", "transoral surgery and neck dissection, then mucosal plus neck RT vs no mucosal RT, p16-positive unknown primary, N1 (eighth edition)", [
    "Randomised phase II, 90 patients planned, randomised 1:2 (control:experimental). Control: 60 Gy to the ipsilateral neck and 54 Gy to the mucosa at risk. Experimental: no mucosal RT; neck RT only if disease exceeds one node of 3 cm or less. Primary endpoint: emergence of a p16-positive mucosal primary.",
    "Status: not yet recruiting on ClinicalTrials.gov (read 26 December 2026). No results.",
], read=[("ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT06578871"), ("Trial summary", "https://ctv.veeva.com/study/surgery-and-reducing-ionizing-radiation-of-the-unknown-primary")], tags=["No results yet"])

DAH4 = E("DAHANCA phase IV (Denmark; Nielsen 2025)", "neck dissection alone, primary (chemo)radiotherapy, or neck dissection plus postoperative (chemo)radiotherapy, chosen by national guideline", [
    "Prospectively registered national cohort 2014-2020; 288 patients, 254 treated with curative intent: 60 neck dissection alone, 81 (chemo)radiotherapy, 113 combined. 43% p16 positive. Median follow-up 6.7 years.",
    cit(39753047),
    "Outcomes at 5 years: locoregional failure 22%, disease-specific mortality 15%, OS 73%; p16 positive 16%, 5% and 85%. Guideline adherence was 76%; deviations did not affect outcome.",
], read=[ab(39753047)], tags=[PRO, ABS])

UK_SURV = E("UK national cohort: treatment and survival (Hardman 2024)", "surgery alone vs radiotherapy alone vs both, by HPV status", [
    "Retrospective cohort, 57 centres, 482 patients treated as unknown primary, from January 2015; all had FDG PET/CT; 65.7% HPV positive.",
    cit(38766691),
    ("Outcomes at 5 years:", [
        "OS 85.0% (95% CI 78.4-92.3%) in HPV-positive vs 43.5% (32.9-57.5%) in HPV-negative disease, p&lt;0.0001.",
        "Unilateral HPV-positive disease, surgery alone vs RT alone vs combined: DFS 24.9%, 82.3% and 94.3%; local control 41.8%, 98.8% and 98.6% (both p&lt;0.0001); OS not different (p=0.16).",
        "Unilateral HPV-negative disease: local control also worse with surgery alone (p=0.017).",
    ]),
    "Conclusion: surgery alone gave poorer disease control in unilateral neck disease; whether diagnostic oropharyngeal surgery improves outcome is not established.",
], read=[ab(38766691)], tags=[RETRO, ABS])

SURG_RT = E("Neck dissection plus RT vs (chemo)radiotherapy without surgery", "comparisons without randomisation", [
    "Liu 2016 meta-analysis (33 articles): surgery plus RT vs RT alone, 5-year OS RR 0.66 (95% CI 0.52-0.83), p=0.0004; neck recurrence RR 0.74 (0.59-0.92), p=0.008. " + cit(27791201),
    "Balaker 2012 meta-analysis (18 studies, 1726 patients): 5-year OS 52.4% with surgery plus RT or chemoradiotherapy vs 46.6% without surgery, not significant. By N stage: N1 60.8%, N2a 63.6%, N2b 42.5%, N2c 37.5%, N3 26.3%. " + cit(22538837),
    "Swedish national study 2008-2012, 260 patients: 5-year OS 73% with neck dissection plus (chemo)radiotherapy (n=122) vs 71% with (chemo)radiotherapy (n=87), no significant difference. " + cit(34377181),
    "French multicentre series, 322 patients: any nodal surgery lowered nodal relapse and progression but not mortality; the benefit fell with nodal stage and did not depend on the extent of dissection; severe toxicity exceeded 40% after radical neck dissection. " + cit(34067697),
    "Conclusion: the older pooled data favour combined treatment; recent national data show similar survival with either approach. Selection by nodal stage explains much of the difference.",
], read=[full(27791201, "Liu, PMC full text"), ab(22538837, "Balaker"), ab(34377181, "Axelsson"), ab(34067697, "Abu-Shama")], tags=[META, RETRO])

CHEMO = E("Concurrent chemotherapy: evidence specific to unknown primary", "chemoradiotherapy vs RT; no randomised trial", [
    "NCDB 2010-2013, 978 patients: HPV-negative cN2-3, definitive RT alone vs chemoradiotherapy HR for death 5.507, p=0.005; in HPV-positive cN2-3 disease all treatments gave equivalent survival. 3-year OS 94.8% HPV positive vs 80.3% HPV negative. " + cit(30151832),
    "Chen 2011, 60 patients: chemoradiotherapy vs RT, 2-year OS 89% vs 90%, locoregional control 89% vs 92%, PFS 79% vs 83% (none significant); more grade 3 or higher acute and late toxicity with chemotherapy (p&lt;0.001). " + cit(20933340),
    "Leipzig, 115 patients: after PET/CT, bilateral tonsillectomy, neck dissection and cisplatin-based postoperative treatment became standard, 5-year OS rose from 45.3% (1988-2006) to 66.1% (2007-2018), p=0.025. " + cit(34026656),
    "Prospective chemoradiotherapy data: Argiris 2003, 25 patients with N2-3 disease in five phase II protocols, 5-year PFS 87% and OS 75% (" + link(12881397) + "). Surgery then cisplatin 100 mg/m2 with bilateral neck RT, 37 patients: regional recurrence 5%, distant failure 11% (" + link(16933316) + ", retrospective).",
    "Trials in known primaries are on the pages " + hn("Concurrent_Chemo-RT", "Concurrent chemoradiotherapy") + " and " + hn("Post-op", "Postoperative treatment") + ".",
], read=[ab(30151832, "Cheraghlou"), ab(20933340, "Chen"), ab(34026656, "Wichmann"), ab(12881397, "Argiris"), ab(16933316, "Shehadeh")], tags=[RETRO, ABS])

NEOIO = E("Neoadjuvant anti-PD-1 plus chemotherapy (China)", "retrospective series only", [
    "98 patients 2015-2024, neoadjuvant immunochemotherapy (n=33) vs standard treatment (n=65): pathological complete response 45.5%; 3-year OS 84.8% vs 61.5%, multivariable HR 0.55 (95% CI 0.32-0.93), p=0.017; recurrence-free survival 78.8% vs 49.2%, HR 0.45 (0.24-0.87). " + cit(41299003),
    "Sun Yat-sen, all patients given PD-1 inhibitor plus nab-paclitaxel and cisplatin: response 84.2%; pathological complete response in 7 of 9 operated; 2-year OS 94.4%. " + cit(40312871),
    "Conclusion: hypothesis-generating; time periods, selection and small numbers limit the comparison, and no prospective trial was found.",
], read=[ab(41299003, "Jin"), ab(40312871, "Gao")], tags=[RETRO, ABS])

# ================================================================= Surgery alone

SURG_SR = E("Surgery as the only treatment: systematic review (Takhar 2025)", "neck dissection with or without oropharyngeal surgery, no RT", [
    "14 observational studies, 1780 patients, 294 treated by surgery alone; search January 2000 - October 2021.",
    cit(39800989),
    "Outcomes: 3-year OS 43.9-100%, DFS 42.8-67.0%; primary emergence 11.1-33.3%; regional relapse 0-50.0%; distant metastasis 0-3.3%. Patients were mostly p16 positive, N1 (seventh edition), without extracapsular spread.",
    "Conclusion: may be reasonable in selected early p16-positive disease; data are lacking for p16-negative disease, where the primary emerges more often.",
], read=[ab(39800989)], tags=[SR, ABS])

SURG_DK = E("Denmark: neck dissection alone and salvage (Nielsen 2025)", "neck dissection alone (n=60) vs treatment that included IMRT (n=194)", [
    "National cohort 2014-2020, 254 patients treated with curative intent, 43% p16 positive.",
    cit(41016667),
    "Outcomes: a primary emerged in 35% after neck dissection alone vs 6% after IMRT; salvage cured 78% vs 27%. Counting salvage, locoregional failure did not differ significantly.",
    "Conclusion: supports choosing treatment by HPV status and reporting outcome after salvage.",
], read=[ab(41016667)], tags=[PRO, ABS])

SURG_KAISER = E("Kaiser Permanente Southern California 1969-1994 (Iganej 2002)", "excision or radical neck dissection with or without RT, 106 patients", [
    cit(11891955),
    "A primary appeared in 32% without RT vs 3% within the irradiated field after RT, p=0.006. N1-2a without extracapsular extension: surgery alone, with salvage, controlled disease above the clavicles in 81%. Survival did not differ by initial treatment.",
], read=[ab(11891955)], tags=[RETRO, ABS])

TOS = E("Transoral surgery plus neck dissection, HPV-positive disease", "primary resected when found, adjuvant treatment by pathology", [
    "Gobillot 2025, treated 2010-2021, 157 patients: primary found in 88%; surgery only in 21%, adjuvant RT 46%, chemoradiotherapy 33%; 5-year OS 94%, recurrence-free survival 92%; median follow-up 62 months. " + cit(40799137),
    "Barrett 2025, treated 2001-2012, median follow-up 13.0 years: 10-year OS 87.7% (95% CI 79.9-96.7%), disease-specific survival 96.7%; second head and neck primary in 10.9% at a mean of 9.23 years. " + cit(41031644),
    "Barrett 2025, treated 2012-2021, 66 patients: primary found in 86.4%; 5-year OS 94.7% with standard and 100% with trial-based reduced adjuvant treatment (n=13). " + cit(40886425),
    "Daoud 2026, treated 2019-2022, 48 patients: primary found in 87.5%; 39.5% avoided RT to the primary site and 20.8% had no RT; no local recurrence. " + cit(41355498),
], read=[ab(40799137, "Gobillot"), ab(41031644, "Barrett, long term"), ab(40886425, "Barrett, de-escalation"), ab(41355498, "Daoud")], tags=[RETRO, ABS])

# ================================================================= Definitive radiation: prospective trials

FIND = E("FIND (Canada; NCT03281499)", "robotic surgery to find or remove the primary, then pharynx-sparing and unilateral neck RT where possible, p16-positive unknown primary", [
    "Single-arm phase II, one centre, 22 patients 2017-2019 (19 cN1). Pharynx-sparing RT for clear margins or pT0; unilateral neck RT for unilateral nodes with a lateralised or absent primary. Primary endpoint: failure outside the irradiated volume, below 15% acceptable.",
    cit(38602692),
    ("Outcomes at 2 years:", [
        "Out-of-volume failure 0%, locoregional control 100%, distant control 95%, OS 100%.",
        "Of 20 patients irradiated, 9 had pharynx-sparing and 10 unilateral neck RT. No primary was found in 5 of 22.",
        "Pharynx-sparing vs other RT: superior constrictor dose 37 vs 53 Gy; worse swallowing on videofluoroscopy 0% vs 60% (difference 60%, 95% CI 30-90%).",
    ]),
    "Toxicity grade 3-4: surgical 9%, acute 23%, late 5%.",
    "Conclusion: robotic surgery allowed smaller RT volumes with excellent early control; the authors call for randomised trials.",
], read=[ab(38602692)], tags=[SA2, ABS])

EMICUP = E("EMICUP (China)", "elective mucosal IMRT chosen by presumed origin: nasopharyngeal pattern or not", [
    "Single-arm phase II, two centres, 48 enrolled 2010-2018, 46 analysed (24 presumed nasopharyngeal, 22 not). Nasopharyngeal pattern: nasopharynx 60 Gy, both sides of the neck, gross nodes 66 Gy, 54 Gy to the low neck, in 30 fractions. Other: neck dissection, then unilateral oropharynx, hypopharynx and supraglottis 60 Gy in 30 fractions with unilateral or bilateral neck. Primary endpoint: 3-year mucosal recurrence-free survival.",
    cit(31953927),
    "Median follow-up 70 months (abstract; the text gives 76). Outcomes: no mucosal primary emerged; 3-year mucosal recurrence-free survival 90.6% (95% CI 76.4-96.4%, deaths appear to count as events); 5-year regional recurrence-free survival 86.0% (71.1-93.7%), OS 90.6% (76.4-96.4%). One of 46 recurred in the untreated contralateral neck.",
    "Toxicity: no grade 4; grade 3 mucositis 45.7%; late grade 3 dysphagia 8.7%, xerostomia 4.3%.",
], read=[full(31953927)], tags=[SA2])

RMH = E("Total mucosal IMRT: two prospective UK studies pooled (Richards 2016)", "all potential primary sites plus elective neck nodes", [
    "Two sequential single-arm phase II studies, 36 patients, 69.4% p16 positive. Chemotherapy with primary RT or extracapsular extension. Median follow-up 36.1 months.",
    cit(27180092),
    "Outcomes at 2 years: mucosal control 97.1% (95% CI 91.4-100%), nodal control 89.8% (78.4-100%).",
    "Toxicity: grade 3 dysphagia 33%; tube feeding at 1 year 2.7%; high-grade subjective xerostomia at 2 years 15%.",
], read=[ab(27180092)], tags=[SA2, ABS])

PSRT = E("Omitting the pharynx after negative robotic surgery (Grewal 2020)", "neck-only RT vs RT that included the pharynx, pT0 after robotic work-up", [
    "Retrospective, 172 patients had robotic work-up 2009-2018; 54 were pT0 and 45 had RT (49% pharynx sparing). Median follow-up 24 vs 28 months.",
    cit(31411747),
    "Outcomes (sparing vs pharyngeal RT): 2-year recurrence-free survival 86% vs 74% (p=0.30), OS 91% vs 74% (p=0.31).",
    "Toxicity: grade 2 or higher mucositis 18% vs 91%, feeding tube 5% vs 43%, new opioid need 27% vs 91% (all p&lt;0.01).",
], read=[ab(31411747)], tags=[RETRO, ABS])

# ================================================================= Volume

LIU = E("Liu 2016: meta-analysis of target volumes", "bilateral vs ipsilateral neck; neck plus potential primary sites vs neck only", [
    "33 comparative articles published up to September 2015; no randomised study.",
    cit(27791201),
    ("Outcomes (relative risks, 95% CI):", [
        "Bilateral vs ipsilateral neck: neck recurrence 0.61 (0.41-0.91), p=0.01; primary emergence 0.44 (0.26-0.77), p=0.004; 5-year DFS 0.81 (0.64-1.03), p=0.09.",
        "Neck plus potential primary sites vs neck only: neck recurrence 0.72 (0.56-0.92), p=0.009; primary emergence 0.23 (0.12-0.45), p&lt;0.0001; 5-year DFS 0.75 (0.61-0.92), p=0.005.",
        "Severe acute toxicity higher with bilateral neck plus mucosa, RR 1.91 (1.26-2.88), p=0.002 (two studies).",
    ]),
    "Conclusion: comprehensive RT was linked to fewer recurrences and more toxicity. Most later series below, in patients staged with PET, found no survival difference.",
], read=[full(27791201)], tags=[META])

PETERS = E("UK multicentre cohort (Peters 2026)", "involved neck only (n=73) vs bilateral neck and/or mucosal RT (n=122), unilateral disease", [
    "Retrospective, 195 patients treated 2015-2023, all with FDG PET/CT; 66% HPV associated. Median follow-up 58 months.",
    cit(41253268),
    ("Outcomes (involved neck vs mucosal):", [
        "Primary emergence 2.7% vs 0.8%, p=0.56.",
        "5-year OS 80% (95% CI 70-90%) vs 82% (75-90%), p=0.74.",
        "Cause of death differed: from this cancer 17.8% vs 5.7%; from other causes 4.1% vs 15.6%.",
    ]),
    "Toxicity: tube feeding at 12 months or later 0% vs 5.7%, p=0.046.",
    "Conclusion: the authors regard involved-neck RT as a feasible alternative in current practice. The higher cancer-specific mortality in that group is a caution in a non-randomised comparison.",
], read=[ab(41253268)], tags=[RETRO, ABS])

PFLUMIO = E("French multicentre cohort (Pflumio 2019)", "bilateral vs unilateral nodal RT", [
    "Retrospective, 350 patients, RT 2000-2015; unilateral disease: 155 bilateral vs 61 unilateral RT. Median follow-up 37 months.",
    cit(30826659),
    "Outcomes in unilateral disease at 3 years (bilateral vs unilateral RT): regional relapse 7.7% vs 16.9%, HR 0.56, p=0.17; local relapse 4.3% vs 11.1%, HR 0.61, p=0.32; cancer death 9.2% vs 15.5%, p=0.92. Mucosal RT was associated with better local control in multivariate analysis.",
    "Toxicity was higher after bilateral RT (p&lt;0.05). Interruptions of more than 4 days and no neck dissection were linked to poorer regional control.",
], read=[ab(30826659)], tags=[RETRO, ABS])

BRENET = E("French propensity-score study (Brenet 2021)", "postoperative ipsilateral neck RT vs bilateral neck plus whole pharyngeal mucosa, unilateral disease", [
    "Retrospective multicentre, 138 patients 2002-2017, all with PET, panendoscopy and neck dissection; 32.6% p16 positive, 71.0% extracapsular extension. Median follow-up 5 years.",
    cit(33845043),
    "Outcomes (ipsilateral vs comprehensive): locoregional control 80.3% vs 75.3%, p=0.688; contralateral nodal recurrence 0% vs 2.6%, p=0.503; primary emergence 11.5% vs 9.1%, p=0.778; OS not different, p=0.95.",
    "Conclusion: unilateral RT gave similar results after neck dissection for unilateral disease.",
], read=[ab(33845043)], tags=[RETRO, ABS])


def row(*c):
    return "<tr>" + "".join(f"<td>{x}</td>" for x in c) + "</tr>"


UNI_TAB = HTML("after:Volume",
    "<h4>Smaller modern comparisons of limited vs comprehensive RT (all retrospective)</h4>"
    '<table class="wikitable"><tr><th>Series</th><th>Compared</th><th>Outcome (limited vs comprehensive)</th><th>Toxicity</th></tr>'
    + row(link(31737971, "Podeur 2020"), "Postoperative ipsilateral neck (23) vs bilateral neck + mucosa (46)", "Median follow-up 6.3 years. Emergence p=0.68, neck recurrence p=0.34, OS p=0.33: no difference", "Trend to better quality of life with limited RT")
    + row(link(33869753, "Berzenji 2021, Rotterdam"), "Postoperative ipsilateral neck (39) vs both sides + pharynx (39)", "3-year OS 74.4% vs 74.1%, p=0.654", "Late xerostomia 44.1% vs 83.8%, p=0.001")
    + row(link(30659688, "Le 2019"), "Postoperative ipsilateral (29) vs bilateral (47)", "OS, recurrence, emergence and distant metastasis not different; whole group 5-year OS 67.9%", "Less acute toxicity with ipsilateral RT")
    + row(link(38192301, "Oebel 2024, Mainz"), "Unilateral (20) vs bilateral neck (30)", "5-year locoregional control 70.0% vs 66.2%, p=0.91; OS 64.0% vs 52.6%, p=0.37; no contralateral neck recurrence in either group", "No significant difference")
    + row(link(32501648, "Poon 2020"), "Involved neck (20) vs neck + mucosa (10), VMAT", "2-year PFS 74.7% vs 70%; OS 79.7% vs 70%; no primary emerged", "Grade 2-3 mucositis 45% vs 89%; grade 3 or higher dysphagia 10% vs 50%")
    + row(link(42662753, "Allaf 2026"), "Nodal RT (88) vs nodal + 50 Gy pan-mucosal RT (46), two centres", "Recurrence 27.3% vs 32.6%, p=0.519; mucosal recurrence 9 vs 4 patients, p=0.282, all beyond 36 months and in persistent smokers; OS p=0.899", "Not reported in the abstract")
    + row(link(34245371, "Li 2022, China"), "Involved field (41) vs comprehensive (49)", "<b>Comprehensive RT better</b> for OS and DFS (both p&lt;0.001); whole cohort of 139 patients 5-year OS 39%", "Not reported in the abstract")
    + "</table><p>Read in the PubMed abstracts linked in the first column. Most series found no survival difference; Li 2022 is the exception. None was randomised, so selection by nodal stage cannot be excluded.</p>")

RISKVOL = E("Volumes adapted to risk: larger single-centre series", "mucosal and nodal targets chosen by p16 status, nodal level and side", [
    "Princess Margaret 2005-2018, 203 patients, definitive IMRT: spared the nasopharynx in 72%, larynx 87%, one or both sides of the hypopharynx 72%, contralateral tonsil 55%, contralateral neck 21%. At 5 years local failure 3%, regional failure 14%, OS 79%, late grade 3 or higher toxicity 7%; no contralateral neck failure after ipsilateral neck RT. " + cit(35905781),
    "Montreal 2009-2023, 126 patients: p16 positive (n=97) ipsilateral naso- and oropharynx only, p16 negative (n=29) all mucosa and larynx. 5-year OS 90.0% vs 69.2%; every mucosal or neck recurrence lay inside the irradiated field. " + cit(42666021),
    "Tiong 2018, treated 2004-2012: 21 p16 or HPV-positive patients had unilateral RT: no primary emerged, one ipsilateral and one contralateral neck failure (the latter with distant metastases); 5-year OS 90% (95% CI 79-100%). " + cit(29481710),
    "Chen 2018, 25 p16-positive patients: ipsilateral oropharynx (54-60 Gy) and neck; 2-year locoregional control 91%, one contralateral neck failure, no grade 3 toxicity. " + cit(29247568),
    "Hu 2017, treated 1998-2011, 60 patients: oropharynx and both sides of the neck; 5-year regional control 90%, primary emergence 10% (3% outside the oropharynx), OS 79%. " + cit(28622886),
], read=[ab(35905781, "Ghatasheh"), ab(42666021, "Harris"), ab(29481710, "Tiong"), ab(29247568, "Chen"), ab(28622886, "Hu")], tags=[RETRO, ABS])

WHERE = E("Where treatment fails", "patterns of failure mapped to the RT plan", [
    "Denmark, 194 patients treated with IMRT: 89% of regional failures began inside the elective nodal volume; a primary emerged in 6%. " + cit(41016667),
    "MD Anderson, 260 patients, 32 with mucosal or nodal recurrence: most nodal failures were central in the high-dose volume. " + cit(33083655),
    "India (Laskar), 108 patients, 75% tobacco users: neck failure in 35.1%; all later mucosal primaries were in the oral cavity, six of nine patients having had comprehensive mucosal RT. Locoregional control at 3 years 89.7% after surgery plus RT vs 48.6% after definitive RT, p&lt;0.001. " + cit(41426171),
    "Contralateral recurrence when only the involved neck was irradiated after neck dissection: 0-10% in eight retrospective studies. " + cit(38545823),
], read=[ab(41016667, "Nielsen"), ab(33083655, "Kamal"), ab(41426171, "Laskar"), ab(38545823, "Iqbal")], tags=[RETRO, ABS])

CONTOUR = E("Contouring guidance", "no international consensus specific to unknown primary was found", [
    "GEORCC (Spain) recommendations on target volumes, 2018; only the abstract could be read, which gives no volumes. " + cit(30196912),
    "Why it matters: 17 Italian radiation oncologists contoured the same case; mean Dice similarity with the reference centre was 0.48 for the high-dose and 0.46 for the low-dose volume. " + cit(30852793),
    "The ASCO, UK, Danish and French guidelines state volumes and doses (see the orange boxes under Treatment Overview). Node level and elective volume guidelines common to all sites are on " + hn("RT_Technique", "RT technique") + ".",
], read=[ab(30196912, "GEORCC"), ab(30852793, "AIRO")], tags=[ABS])

# ================================================================= IMRT / protons

MDACC = E("MD Anderson 2000-2015 (Kamal 2018), largest IMRT series", "IMRT to both sides of the neck and to the nasopharynx and oropharynx, larynx and hypopharynx increasingly spared", [
    "Retrospective, 260 patients. Mucosa treated in 94% (naso- and oropharynx only in 63%, whole pharyngolarynx in 30%), median 54 Gy; gross nodes 66 Gy, postoperative neck 60 Gy.",
    cit(29338089),
    "Outcomes at 5 years: OS 84%, regional control 91%, distant metastasis-free survival 94%. A head and neck mucosal primary appeared in 10 patients (4%), in 3 of 178 when only the naso- and oropharynx had been treated.",
    "Toxicity: feeding tube in over 40% during treatment; chronic dysphagia 7%.",
    "Conclusion: neither chemotherapy nor surgery was associated with better disease control or with more toxicity. The first 52 patients were reported by " + link(20207504, "Frank 2010") + ".",
], read=[full(29338089)], tags=[RETRO])

MUCDOSE = E("Mucosal dose and larynx sparing", "dose to uninvolved mucosa and late swallowing", [
    "Dana-Farber 2004-2013, 58 patients: 56 Gy vs 60 Gy or more to the mucosa, no difference in recurrence; mucosal dose and chemotherapy type predicted stricture; shorter gastrostomy dependence with 56 Gy, and fewer strictures with larynx sparing. " + cit(30620435),
    "Earlier Dana-Farber series, 24 patients, median mucosal dose 60 Gy with chemotherapy in 22: 2-year locoregional control 100%, but 46% needed dilation for stricture. " + cit(21177045),
    "Cuaron 2016, treated 1995-2012, 85 patients: no failure in the pharyngeal axis; relapse at initially involved nodes 8.2% (median 70 Gy) and at other neck sites 4.7% (median 54 Gy); gastrostomy dependence at 12 months 7.4%, stricture 5.9%. " + cit(25581274),
    "Netherlands Cancer Institute 2006-2016, 80 patients staged with PET: local control 100% with mucosal RT, regional control 90%, 5-year OS 62%. " + cit(28370570),
], read=[ab(30620435, "LaVigne"), ab(21177045, "Sher"), ab(25581274, "Cuaron"), ab(28370570, "de Ridder")], tags=[RETRO, ABS])

IMRTvCRT = E("IMRT vs conventional RT", "historical comparisons, bilateral neck and mucosa", [
    "Madani 2008, 23 IMRT vs 18 conventional: grade 3 acute dysphagia 4.5% vs 50% (p=0.003); grade 3 xerostomia at 6 months 11.8% vs 53.4% (p=0.03); 2-year OS 74.8% vs 61.1%, not significant. " + cit(18258383),
    "Chen 2011, 27 IMRT vs 24 conventional: severe late xerostomia 11% vs 58%, tube dependence at 6 months 11% vs 42% (both p&lt;0.001); no difference in control or survival. " + cit(20421143),
], read=[ab(18258383, "Madani"), ab(20421143, "Chen")], tags=[RETRO, ABS])

PROTON = E("Protons", "small prospective series and a planning study", [
    "MD Anderson 2011-2019, 14 patients followed prospectively, protons to naso- and oropharynx and both sides of the neck: grade 3 mucositis 7%, xerostomia 21%, dermatitis 36%; no gastrostomy; 2-year locoregional control 100%, OS 90%. " + cit(34285950),
    "Danish planning study, 12 patients: treating only one side of the neck cut the predicted risk of dysphagia by 17-18% and of xerostomia by 4-5% with photons or protons; changing from photons to protons added little, except less high-dose overlap at reirradiation. " + cit(37815913),
    "In the planning study reducing the volume mattered more than the beam. Randomised proton trials in head and neck cancer are on " + hn("Protons", "Protons") + ".",
], read=[ab(34285950, "Sherry"), ab(37815913, "Holm")], tags=[ABS])

# ================================================================= Guidelines

ASCO_SRC = (cit(32324430) + " Recommendations and gradings read at " + a("https://guidelinecentral.com/guideline/41153", "Guideline Central")
            + "; the journal's own page could not be opened. Wording shortened. N categories are AJCC eighth edition.")
ASCO_DX = G("after:Diagnostic_Workup", "Guideline (work-up): ASCO 2020", [
    ("Examination:", "history, examination and fibreoptic laryngoscopy, with narrow band imaging where helpful.", "evidence quality low; strength moderate"),
    ("Tissue:", "fine needle or core biopsy of the node.", "evidence quality intermediate; strength strong"),
    ("Virus tests:", "high-risk HPV testing routinely on level II and III nodes; consider EBV testing if HPV negative.", "evidence quality intermediate; strength moderate"),
    ("Imaging:", "contrast-enhanced CT of the neck first; PET/CT next if no primary is seen.", "evidence quality intermediate; strength strong"),
    ("Endoscopy:", "full operative examination of the mucosa with biopsy of suspicious areas; no random biopsies.", "evidence quality intermediate; strength strong"),
    ("Unilateral nodes:", "ipsilateral palatine tonsillectomy; if negative, ipsilateral lingual tonsillectomy may follow; bilateral palatine tonsillectomy at the surgeon's discretion.", "evidence quality intermediate; strength moderate"),
    ("Bilateral nodes:", "lingual tonsillectomy on the side with more nodal disease, then the other side if negative; avoid bilateral palatine after bilateral lingual tonsillectomy.", "evidence quality intermediate; strength moderate"),
], ASCO_SRC)

ASCO_TX = G("after:Treatment_Overview", "Guideline (treatment): ASCO 2020", [
    ("Small-volume unilateral neck disease:", "surgery or RT, after multidisciplinary discussion.", "evidence quality intermediate; strength moderate"),
    ("Large-volume bilateral disease or gross extranodal extension:", "favours definitive chemoradiotherapy.", "evidence quality intermediate; strength moderate"),
    ("RT volumes:", "gross nodes, neck at risk and the mucosa at risk of holding the primary, according to the findings after full work-up.", "evidence quality intermediate; strength strong"),
    ("HPV-related, unilateral:", "consider covering the ipsilateral tonsillar bed, ipsilateral soft palate and whole tongue base mucosa, modified by earlier diagnostic surgery; bilateral oropharyngeal mucosa for bilateral nodes. The same for HPV-negative disease.", "evidence quality intermediate; strength moderate"),
    ("Suspected nasopharyngeal origin:", "mucosal RT may be limited to the nasopharynx; nodes bilateral levels II-V and retropharyngeal.", "evidence quality intermediate; strength moderate"),
    ("Neck, primary RT:", "bilateral for multiple unilateral nodes, N3, bilateral nodes or extranodal extension.", "evidence quality intermediate; strength strong"),
    ("Neck, single node without extranodal extension:", "RT to the involved side only may be considered, unless a nasopharyngeal primary is likely.", "evidence quality intermediate; strength moderate"),
    ("Dose, primary RT:", "equivalent of 70 Gy in 7 weeks to gross nodes, about 50 Gy in 2 Gy fractions or slightly more to mucosa at risk, 40-50 Gy to elective nodes.", "evidence quality intermediate; strength moderate"),
    ("After neck dissection:", "no RT for a single positive node without extranodal extension after a high-quality dissection when no primary is found; RT for multiple nodes or extranodal extension.", "evidence quality intermediate; strength strong"),
    ("Dose, adjuvant RT:", "equivalent of 60 Gy to dissected levels that held disease, 50 Gy to other regions at risk, 60-66 Gy may be considered for extranodal extension.", "evidence quality intermediate; strength moderate"),
    ("Cisplatin with primary RT:", "HPV-negative with unresected N2-N3 nodes; HPV-positive with multiple or bilateral nodes or a node over 3 cm; EBV-positive stage II-IVA.", "evidence quality high; strength strong"),
    ("Cisplatin with adjuvant RT:", "pathological extranodal extension.", "evidence quality high; strength strong"),
], ASCO_SRC)

UK_SRC = (cit(38482835) + " Chapter 27, read on " + a("https://www.cambridge.org/core/journals/journal-of-laryngology-and-otology/article/head-and-neck-cancer-united-kingdom-national-multidisciplinary-guidelines-sixth-edition/81BBBF470F5F55A75935F78A88B15422", "Cambridge Core")
          + " (open access, CC BY); shortened. (R) evidence-based recommendation, (G) good practice point. Built on a national audit, a consensus day and a Delphi exercise; the authors note that clinical oncology input may have been under-represented. It replaces the "
          + link(27841129, "2016 edition") + ".")
UK_DX = G("after:Diagnostic_Workup", "Guideline (work-up): UK Multidisciplinary 2024", [
    ("Tissue:", "ultrasound-guided sampling first, with p16 and/or HPV typing; no open biopsy as first test.", "(R)"),
    ("Imaging:", "MRI and PET/CT together as first-line cross-sectional imaging, before any diagnostic surgery."
     + refs(g(39779315, "Hardman 2025"), g(37846889, "Madani 2024")), "(R)"),
    ("Image-enhanced endoscopy:", "consider narrow band imaging or similar." + refs(g(31714611, "Di Maio 2020")), "(G)"),
    ("Biopsies:", "nasopharyngeal biopsies if the node is EBV positive; no biopsies of normal-looking mucosa, tonsillectomy and mucosectomy excepted."
     + refs(g(38664927, "Bowe 2024"), g(38773941, "Thomas 2024")), "(R)"),
    ("Ipsilateral tonsillectomy:", "offer to all patients.", "(R)"),
    ("Tongue base mucosectomy (either side) and contralateral tonsillectomy:", "consider." + refs(g(30926070, "Farooq 2019")), "(G)"),
], UK_SRC)

UK_TX = G("after:Treatment_Overview", "Guideline (treatment): UK Multidisciplinary 2024", [
    ("Surgery:", "for one node of 3 cm or less without radiological extranodal extension, consider ipsilateral tonsillectomy, tongue base mucosectomy and neck dissection, whatever the HPV status.", "(G)"),
    ("HPV-negative N3, or advanced disease unfit for chemotherapy:", "consider neck dissection before RT." + refs(g(30151832, "Cheraghlou 2019")), "(G)"),
    ("Adjuvant RT may be omitted:", "one node of 3 cm or less without extranodal extension.", "(G)"),
    ("Adjuvant RT to the ipsilateral neck:", "offer for a node over 3 cm, multiple nodes or extranodal extension." + refs(g(20207504, "Frank 2010")), "(R)"),
    ("Bilateral neck RT, primary or adjuvant:", "consider for multiple ipsilateral nodes or extranodal extension.", "(G)"),
    ("Mucosa, HPV-positive unilateral disease:", "consider including the ipsilateral oropharynx.", "(G)"),
    ("Mucosa, HPV-negative unilateral disease:", "consider possible primary sites, chosen by nodal pattern, pathology and risk factors such as smoking.", "(G)"),
    ("Mucosal dose:", "50 Gy in 2 Gy fractions or equivalent, for example 54 Gy in 30 or 56 Gy in 35 fractions.", "(R)"),
    ("Level II involved:", "include ipsilateral retropharyngeal and retrostyloid nodes.", "(R)"),
    ("Cisplatin:", "offer with adjuvant RT for pathological extranodal extension, and with primary RT for multiple nodes or radiological extranodal extension.", "(R)"),
    ("Evidence gap:", "the text says the evidence neither supports nor opposes mucosal RT, and that omitting it assumes an adequate work-up and suitable surveillance.", ""),
], UK_SRC)

DK_SRC = ("Danish Head and Neck Cancer Group (DAHANCA), Head and neck cancer of unknown primary tumour: diagnostic work-up, treatment and follow-up, English version; content approved 7 October 2025, issued 8 May 2026, revision due 2029. "
          + a("https://www.sundhed.dk/assets-cms/media/r1pf22du/dahanca_head-and-neck-cancer-of-unknown-primary-_v10_admgodk_080526.pdf", "PDF")
          + ". Letters are the guideline's own grades (A highest, D lowest); shortened.")
DK = G("after:Treatment_Overview", "Guideline: DAHANCA 2025", [
    ("Imaging:", "whole-body FDG PET/CT and MRI of the neck.", "(B)"),
    ("Tonsils and tongue base:", "bilateral palatine tonsillectomy (B); robotic tongue base mucosectomy if the node is HPV associated (B), to be considered if HPV independent (C); no random biopsies (C).", ""),
    ("RT volume, general rule:", "unilateral, volume-reduced RT is preferred unless there are bilateral nodes or N3 disease.", "(C)"),
    ("Volume-reduced RT defined:", "levels II-IV and other involved levels on one side, no larynx or pharynx; feasible in unilateral disease after complete work-up." + refs(g(30826659, "Pflumio 2019"), g(33845043, "Brenet 2021")), "(B)"),
    ("One node of 6 cm or less:", "selective neck dissection, or volume-reduced RT with or without chemotherapy." + refs(g(39753047, "Nielsen 2025")), "(B)"),
    ("Multiple unilateral nodes:", "volume-reduced RT with or without chemotherapy.", "(C)"),
    ("Bilateral nodes or N3:", "RT to both sides of the neck and to the pharyngeal and laryngeal mucosa, with or without chemotherapy.", "(B)"),
    ("Tongue base:", "included only if robotic mucosectomy has not been done.", ""),
    ("Suspected EBV-related nasopharyngeal origin:", "follow the nasopharyngeal carcinoma guideline.", "(A)"),
    ("Doses (text):", "typically 66-68 Gy in 33-34 fractions for primary RT and 60-66 Gy in 30-33 fractions after surgery; weekly cisplatin with primary RT, extranodal extension or incomplete resection; nimorazole with primary RT; protons as an alternative below age 40.", ""),
], DK_SRC)

FR = G("after:Treatment_Overview", "Guideline: French national reference 2025", [
    ("Work-up:", "FDG PET/CT (grade B); p16 immunohistochemistry on every node sample (grade A); ipsilateral tonsillectomy when no lesion is seen and the histology fits an oropharyngeal origin; neither bilateral tonsillectomy nor tongue base mucosectomy as routine (expert opinion).", ""),
    ("Surgery first:", "for early nodal disease (cN1, cN2a, cN2b) when low morbidity is expected.", "expert opinion"),
    ("RT first:", "bilateral neck and mucosa for advanced nodal disease or HPV-related carcinoma.", "expert opinion"),
    ("After surgery:", "RT to both sides of the neck and the pharyngeal mucosa, to lower nodal recurrence and primary emergence.", "grade B"),
    ("Unilateral neck RT:", "can be discussed for a single node of 3 cm or less without adverse pathology.", "expert opinion"),
    ("No RT:", "neck RT might be spared in pN1 R0 disease without extranodal extension (no grade printed).", ""),
    ("Mucosa:", "p16 positive and confirmed by molecular test: may be limited to tongue base and tonsil after multidisciplinary discussion; p16 negative: preferably all pharyngeal mucosa from oropharynx to hypopharynx with the supraglottic larynx, sparing the oral cavity (expert opinion).", ""),
    ("Doses:", "70 Gy to nodes in place, 60-66 Gy to high-risk postoperative volumes, 54-56 Gy to low-risk volumes including mucosa.", ""),
    ("Chemotherapy with primary RT, HPV-related:", "platinum rather than cetuximab.", "grade A"),
], "Oncologik, Adenopathies metastatiques de carcinome epidermoide sans porte d'entree, published 3 April 2025 (evidence to 16 June 2023), in the Referentiel national de traitement des cancers des VADS, "
   + a("https://www.sforl.org/wp-content/uploads/2025/04/Referentiel-national-de-traitement-des-cancers-des-VADS.pdf", "PDF at SFORL") + "; translated and shortened. It favours larger volumes than the Danish and UK guidelines.")

EU = G("after:Treatment_Overview", "Guideline: EHNS-ESMO-ESTRO 2020", [
    ("Pathology:", "p16 on the node, confirmed by a specific HPV test if positive; EBER in situ hybridisation to exclude nasopharyngeal cancer.", "[III, A]"),
    ("Work-up:", "FDG PET, head and neck imaging (preferably MRI), panendoscopy with bilateral tonsillectomy, and tongue base mucosectomy in HPV-positive disease.", "[III, A]"),
    ("Treatment:", "neck dissection alone or followed by RT or chemoradiotherapy, or primary RT or chemoradiotherapy with neck dissection for residual disease; the same for HPV-positive and HPV-negative disease.", "[III, A]"),
    ("pN1 without other risk factors:", "no postoperative RT if at least 15 nodes were examined (no grade printed).", ""),
    ("Mucosa:", "total mucosal RT is called controversial and is not recommended, because of its morbidity; RT to the oropharynx can be an option in some cases (the grade follows this last sentence).", "[III, B]"),
], cit(33239190) + " Read in the " + a("https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf", "University of Milan repository copy") + "; shortened.")

NICE = G("after:Treatment_Overview", "Guideline: NICE NG36", [
    ("Finding the primary (1.2.3-1.2.7):", "consider FDG PET/CT as the first investigation; consider narrow band imaging if that is negative; offer surgical assessment, which may include guided biopsies, tonsillectomy and tongue base mucosectomy; consider MRI or CT before diagnostic surgery to help RT planning.", "[2016]"),
    ("Treatment (1.7.5):", "offer the choice of neck dissection and adjuvant RT with or without chemotherapy, or primary RT with or without chemotherapy with surgery for persistent disease.", "[2016]"),
    ("pN1 without extracapsular spread (1.7.6):", "consider no further treatment after neck dissection.", "[2016]"),
    ("Volume (1.7.7):", "consider including potential primary sites in the RT volume.", "[2016]"),
], "National Institute for Health and Care Excellence, Cancer of the upper aerodigestive tract (NG36), " + a("https://www.nice.org.uk/guidance/ng36/chapter/Recommendation", "recommendations")
   + "; shortened. NICE words: offer = strong, consider = weaker. An AGREE II appraisal of seven unknown-primary guidelines advised consulting NICE and ASCO: " + cit(37103581))

OTHERG = G("after:Treatment_Overview", "Guideline: other documents", [
    ("NCCN Head and Neck Cancers:", "cover the work-up and treatment, including radiotherapy, of an occult primary in the neck; see the " + a("https://www.nccn.org/", "NCCN website") + ". Not reproduced here.", ""),
    ("Norway (Directorate of Health, updated November 2023):", "68-70 Gy to gross disease; 50-60 Gy to elective areas including mucosa; no grades printed. " + a("https://www.helsedirektoratet.no/retningslinjer/hode-hals-kreft-handlingsprogram/metastaser-til-lymfeknuter-pa-hals-med-ukjent-utgangspunkt/behandling", "Treatment chapter") + ".", ""),
    ("Cancer of unknown primary guidelines:", "SEOM-GECOD (Spain, 2025 update), in line with ESMO 2023, treats favourable subsets as the matching known primary and keeps PET/CT mainly for localised disease such as head and neck-like neck nodes. " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13099792/", "Full text") + ". The ESMO 2023 text itself could not be read.", ""),
], "Read on 26 December 2026 at the links given (NCCN: not opened).")

# ================================================================= Reviews

REV = HTML("after:Reviews", "<h4>Newer reviews</h4><ul>" + "".join(f"<li>{x}</li>" for x in [
    cit(37844736) + " Systematic review of radiotherapy, 2002-2023; concludes that prospective evidence is lacking.",
    cit(26351351) + " Notes that efficacy with and without elective mucosal or contralateral RT seems similar, so toxicity should be compared.",
    cit(40961759) + " French review of doses and target volumes: unilateral RT or surgery for N1-2a or small N2b, EBV-negative disease; bilateral RT or chemoradiotherapy above that.",
    cit(39077817) + " Introduces the systematic reviews and national audit behind the 2024 UK guideline.",
]) + "</ul>")

# =================================================================

BOXES = [
    (U, S("after:Epidemiology", "HPV and unknown primary", [HPV_META, HPV_PREV, NCDB_DET])),
    (U, S("after:Natural_History", "EBV-positive nodes and retropharyngeal nodes", [EBV, RPN])),
    (U, S("after:Diagnostic_Workup", "Imaging, endoscopy and circulating HPV DNA", [PET, FAPI, NBI, UK_INV, CTDNA],
          intro="No randomised trial compares work-up strategies; diagnostic studies and meta-analyses follow.")),
    (U, S("after:Diagnostic_Workup", "Diagnostic surgery: tonsillectomy, tongue base mucosectomy, biopsies", [TONSIL, TBM, BIOPSY, MOSES, ALGO, ROBOCUP])),
    (U, ASCO_DX),
    (U, UK_DX),
    (U, S("after:Staging", "Update: TNM ninth edition", [TNM9, TNM8VAL])),
    (U, S("after:Treatment_Overview", "Randomised trials: none completed", [EORTC, SUPERIOR])),
    (U, S("after:Treatment_Overview", "National cohorts, surgery vs radiotherapy, and systemic therapy", [DAH4, UK_SURV, SURG_RT, CHEMO, NEOIO])),
    (U, ASCO_TX),
    (U, UK_TX),
    (U, DK),
    (U, FR),
    (U, EU),
    (U, NICE),
    (U, OTHERG),
    (U, S("after:Surgery_Alone", "Surgery alone, and transoral surgery with risk-directed adjuvant treatment", [SURG_SR, SURG_DK, SURG_KAISER, TOS])),
    (U, S("after:Definitive_Radiation", "Prospective radiotherapy trials", [FIND, EMICUP, RMH, PSRT],
          intro="All single-arm; the retrospective pharynx-sparing series is added because it tests the same idea as FIND.")),
    (U, S("after:Volume", "How much to irradiate: neck only, one side or both, mucosa", [LIU, PETERS, PFLUMIO, BRENET])),
    (U, UNI_TAB),
    (U, S("after:Volume", "Risk-adapted volumes, patterns of failure and contouring", [RISKVOL, WHERE, CONTOUR])),
    (U, S("after:IMRT", "IMRT and protons", [MDACC, MUCDOSE, IMRTvCRT, PROTON])),
    (U, REV),
]

NAMES = {U: ["EORTC 24001-22005 (closed, no results)", "SUPERIOR", "FIND", "EMICUP", "RoboCUP", "MOSES", "DAHANCA 13", "DAHANCA phase IV 2025", "UK national cohorts 2024-2026",
             "Liu 2016 meta-analysis", "tongue base mucosectomy meta-analyses", "TNM ninth edition", "ASCO 2020", "UK Multidisciplinary 2024", "DAHANCA 2025",
             "French national reference 2025", "EHNS-ESMO-ESTRO 2020", "NICE NG36"]}

UNREADABLE = [
    "ASCO 2020 and ASCO robotic surgery 2025 guidelines at ascopubs.org: cookie error, then a bot check in the browser, which was left alone. The 2020 recommendations were read at Guideline Central; the 2025 robotic surgery guideline (PMID 39933131) is not used.",
    "ESMO cancer of unknown primary guideline 2023 (PMID 36563965): the journal page refused the fetch and the ESMO page holds no text; not summarised.",
    "German S3 guideline oropharynx/hypopharynx 2024 (short version, first 120,000 characters): no recommendation on neck unknown primary found; the end of the document could not be opened.",
    "GEORCC target volume recommendations 2018 (PMID 30196912) and the Chinese expert consensus 2024 (PMID 38310371): abstract without volumes, and no abstract, respectively.",
    "French REFCOR/SFRO papers (PMID 24095636, 29731331, 40961759): abstracts only.",
    "Last 20,000 characters of the DAHANCA 2025 PDF (reference list) could not be read; the supporting papers named are those its text cites (Pflumio, Brenet) and the DAHANCA cohort.",
    "FIND, DAHANCA 2025, Peters 2026 and most other series: abstract only.",
]

NO_RESULTS = [
    "EORTC 24001-22005 / DAHANCA (NCT00047125): closed for poor accrual, registry status completed, no results posted (ClinicalTrials.gov, 26 December 2026)",
    "SUPERIOR (NCT06578871): randomised phase II, not yet recruiting, 90 planned",
    "RoboCUP (NCT04767048): randomised phase II, recruiting, 72 planned, primary completion March 2029",
    "Mucosal-sparing adjuvant RT after surgical exploration (NCT04489212): completed with 2 patients, no results",
    "SAVAL (NCT06088381), NCT06445114 and NCT06554158: phase II adjuvant de-escalation trials for HPV-related disease that also admit T0 or omit primary-site RT; recruiting",
]

ERRORS = [
    "Head_&_Neck/Unknown_primary (Definitive Radiation, Danish survey, PMID 10799723): the page gives 5-year OS 37% and mucosal emergence 16% with 50% of emerging primaries in lung or oesophagus. The abstract gives OS 36%, emergence 19% (66 patients), about half of them in the head and neck, 19 in the lung and 5 in the oesophagus (24 of 66). https://pubmed.ncbi.nlm.nih.gov/10799723/",
    "Same entry: the page says comprehensive RT appeared to reduce distant metastases and improved median OS. The abstract reports fewer locoregional failures (control 51% vs 27%, p=0.05) but only a trend in disease-specific survival (45% vs 28%, p=0.10), and does not mention distant metastases.",
    "Head_&_Neck/Unknown_primary (Definitive Radiation, Gainesville, PMID 11316546): the page gives 10% persistent and 12% recurrent nodal disease; the abstract gives 13% persistent (16 patients) and 10% recurrent (12 patients). Planned neck dissection also affected survival. https://pubmed.ncbi.nlm.nih.gov/11316546/",
    "Head_&_Neck/Unknown_primary (Volume, Princess Margaret, PMID 7480823): the page reports a trend to better survival with treatment of both primary sites and nodes, but omits that it disappeared after adjustment for nodal extent (p=0.18; cause-specific p=0.22) and that the authors found node-only RT adequate for some patients. https://pubmed.ncbi.nlm.nih.gov/7480823/",
    "Head_&_Neck/Unknown_primary (IMRT, Memorial Sloan Kettering, PMID 17980501): \"2-year PFS 90%\" is regional PFS, and \"Acute Grade 1 57%, Grade 2 43%\" is xerostomia, which the page does not say. https://pubmed.ncbi.nlm.nih.gov/17980501/",
    "Head_&_Neck/Unknown_primary (Volume, Loyola, PMID 9128954): figures for contralateral failure and emergence agree with the abstract; \"no difference in 5yr OS\" is not in the abstract (unconfirmed, not a proven error). https://pubmed.ncbi.nlm.nih.gov/9128954/",
    "Head_&_Neck/Unknown_primary (Diagnostic Workup, Rusthoven review, PMID 15517576): the 24.5% yield is right; the \"Emory\" attribution could not be checked in the record. https://pubmed.ncbi.nlm.nih.gov/15517576/",
    "Head_&_Neck/Unknown_primary (Staging): the AJCC eighth edition text is correct but out of date for EBV-positive (version 9, 2025) and HPV-positive (version 9, from 1 January 2026) disease.",
]
