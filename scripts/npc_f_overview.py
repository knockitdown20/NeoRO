"""Nasopharynx update (December 2026), part F: epidemiology, screening, diagnosis and imaging, pathology, spread,
prognosis and follow-up, general treatment guidelines, children (Overview page), and TNM staging (Staging page).

Every number was read on 26 December 2026 at the PubMed abstract, PMC full text or web page named in each entry.
CIT holds the PubMed citations: pmid -> authors, title, journal, year;volume:pages, first author, year, doi.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from npc_common import PL, GR, refs, sp, META, ABS, RP2, SA2, RETRO, REV, OV, STG

CIT = {
    11903375: ('Goldsmith DB, West TM, Morton R', 'HLA associations with nasopharyngeal carcinoma in Southern Chinese: a meta-analysis', 'Clin Otolaryngol Allied Sci', '2002;27(1):61-7', 'Goldsmith', '2002', '10.1046/j.0307-7772.2001.00529.x'),
    18459174: ('Tang L, Li L, Mao Y, et al', 'Retropharyngeal lymph node metastasis in nasopharyngeal carcinoma detected by magnetic resonance imaging : prognostic value and staging categories', 'Cancer', '2008;113(2):347-54', 'Tang', '2008', '10.1002/cncr.23555'),
    19251378: ('Liang SB, Sun Y, Liu LZ, et al', 'Extension of local disease in nasopharyngeal carcinoma detected by magnetic resonance imaging: improvement of clinical target volume delineation', 'Int J Radiat Oncol Biol Phys', '2009;75(3):742-50', 'Liang', '2009', '10.1016/j.ijrobp.2008.11.053'),
    20085478: ('Bachand AM, Mundt KA, Mundt DJ, et al', 'Epidemiological studies of formaldehyde exposure and risk of leukemia and nasopharyngeal cancer: a meta-analysis', 'Crit Rev Toxicol', '2010;40(2):85-100', 'Bachand', '2010', '10.3109/10408440903341696'),
    20529563: ('Li S, Deng Y, Li X, et al', 'Diagnostic value of Epstein-Barr virus capsid antigen-IgA in nasopharyngeal carcinoma: a meta-analysis', 'Chin Med J (Engl)', '2010;123(9):1201-5', 'Li', '2010', ''),
    21410354: ('Liu Y, Fang Z, Liu L, et al', 'Detection of Epstein-Barr virus DNA in serum or plasma for nasopharyngeal cancer: a meta-analysis', 'Genet Test Mol Biomarkers', '2011;15(7-8):495-502', 'Liu', '2011', '10.1089/gtmb.2011.0012'),
    22039283: ('Zhao Y, Wang Y, Zeng S, et al', 'LMP1 expression is positively associated with metastasis of nasopharyngeal carcinoma: evidence from a meta-analysis', 'J Clin Pathol', '2012;65(1):41-5', 'Zhao', '2012', '10.1136/jclinpath-2011-200198'),
    22056739: ('Chen QY, Wen YF, Guo L, et al', 'Concurrent chemoradiotherapy vs radiotherapy alone in stage II nasopharyngeal carcinoma: phase III randomized trial', 'J Natl Cancer Inst', '2011;103(23):1761-70', 'Chen', '2011', '10.1093/jnci/djr432'),
    22433671: ('Ho FC, Tham IW, Earnest A, et al', 'Patterns of regional lymph node metastasis of nasopharyngeal carcinoma: a meta-analysis of clinical evidence', 'BMC Cancer', '2012;12:98', 'Ho', '2012', '10.1186/1471-2407-12-98'),
    22854064: ('Li WF, Sun Y, Chen M, et al', 'Locoregional extension patterns of nasopharyngeal carcinoma and suggestions for clinical target volume delineation', 'Chin J Cancer', '2012;31(12):579-87', 'Li', '2012', '10.5732/cjc.012.10095'),
    22938423: ('Han BL, Xu XY, Zhang CZ, et al', 'Systematic review on Epstein-Barr virus (EBV) DNA in diagnosis of nasopharyngeal carcinoma in Asian populations', 'Asian Pac J Cancer Prev', '2012;13(6):2577-81', 'Han', '2012', '10.7314/apjcp.2012.13.6.2577'),
    23083522: ('Chang MC, Chen JH, Liang JA, et al', 'Accuracy of whole-body FDG-PET and FDG-PET/CT in M staging of nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Eur J Radiol', '2013;82(2):366-73', 'Chang', '2013', '10.1016/j.ejrad.2012.06.031'),
    23785114: ('Xue WQ, Qin HD, Ruan HL, et al', 'Quantitative association of tobacco smoking with the risk of nasopharyngeal carcinoma: a comprehensive meta-analysis of studies conducted between 1979 and 2011', 'Am J Epidemiol', '2013;178(3):325-38', 'Xue', '2013', '10.1093/aje/kws479'),
    24353651: ('Song C, Yang S', 'A meta-analysis on the EBV DNA and VCA-IgA in diagnosis of Nasopharyngeal Carcinoma', 'Pak J Med Sci', '2013;29(3):885-90', 'Song', '2013', '10.12669/pjms.293.2907'),
    24521891: ('Li AD, Tai J, Huang YB, et al', '[Relationship of alcohol drinking and tea consumption with the risk of nasopharynx cancer among Chinese population: a meta-analysis]', 'Zhonghua Yi Xue Za Zhi', '2013;93(44):3510-5', 'Li', '2013', ''),
    24737587: ('Zhang X, Zhang Y, Nie Y, et al', 'Serum Zta antibody of Epstein-Barr virus exerts potential function in the diagnosis of nasopharyngeal cancer', 'Tumour Biol', '2014;35(7):6879-86', 'Zhang', '2014', '10.1007/s13277-014-1940-y'),
    24879626: ('Sun D, Yang Z, Fu Y, et al', 'Clinical value of serum Epstein-Barr virus DNA assay in the diagnosis of nasopharyngeal carcinoma', 'Tumour Biol', '2014;35(9):8787-93', 'Sun', '2014', '10.1007/s13277-014-2148-x'),
    25008797: ('Jin J, Ouyang Z, Wang Z', 'Association of fruit and vegetables with the risk of nasopharyngeal cancer: evidence from a meta-analysis', 'Sci Rep', '2014;4:5229', 'Jin', '2014', '10.1038/srep05229'),
    25302611: ('Tang LL, Guo R, Zhou G, et al', 'Prognostic value and staging classification of retropharyngeal lymph node metastasis in nasopharyngeal carcinoma patients treated with intensity-modulated radiotherapy', 'PLoS One', '2014;9(10):e108375', 'Tang', '2014', '10.1371/journal.pone.0108375'),
    25348201: ('Shen G, Zhang W, Jia Z, et al', 'Meta-analysis of diagnostic value of 18F-FDG PET or PET/CT for detecting lymph node and distant metastases in patients with nasopharyngeal carcinoma', 'Br J Radiol', '2014;87(1044):20140296', 'Shen', '2014', '10.1259/bjr.20140296'),
    25435845: ('Vellayappan BA, Soon YY, Earnest A, et al', 'Accuracy of (18)F-flurodeoxyglucose-positron emission tomography/computed tomography in the staging of newly diagnosed nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Radiol Oncol', '2014;48(4):331-8', 'Vellayappan', '2014', '10.2478/raon-2014-0011'),
    25748143: ('Wang X, Hu C, Ying H, et al', 'Patterns of lymph node metastasis from nasopharyngeal carcinoma based on the 2013 updated consensus guidelines for neck node levels', 'Radiother Oncol', '2015;115(1):41-5', 'Wang', '2015', '10.1016/j.radonc.2015.02.017'),
    25997061: ('Zhang W, Chen Y, Chen L, et al', 'The clinical utility of plasma Epstein-Barr virus DNA assays in nasopharyngeal carcinoma: the dawn of a new era?: a systematic review and meta-analysis of 7836 cases', 'Medicine (Baltimore)', '2015;94(20):e845', 'Zhang', '2015', '10.1097/MD.0000000000000845'),
    26055204: ('You R, Zou X, Wang SL, et al', 'New surgical staging system for patients with recurrent nasopharyngeal carcinoma based on the AJCC/UICC rTNM classification system', 'Eur J Cancer', '2015;51(13):1771-9', 'You', '2015', '10.1016/j.ejca.2015.05.014'),
    26541775: ('Zhou H, Shen G, Zhang W, et al', '18F-FDG PET/CT for the Diagnosis of Residual or Recurrent Nasopharyngeal Carcinoma After Radiotherapy: A Metaanalysis', 'J Nucl Med', '2016;57(3):342-7', 'Zhou', '2016', '10.2967/jnumed.115.165407'),
    26545403: ('Bei JX, Su WH, Ng CC, et al', 'A GWAS Meta-analysis and Replication Study Identifies a Novel Locus within CLPTM1L/TERT Associated with Nasopharyngeal Carcinoma in Individuals of Chinese Ancestry', 'Cancer Epidemiol Biomarkers Prev', '2016;25(1):188-192', 'Bei', '2016', '10.1158/1055-9965.EPI-15-0144'),
    26547126: ('Wei J, Pei S, Zhu X', 'Comparison of 18F-FDG PET/CT, MRI and SPECT in the diagnosis of local residual/recurrent nasopharyngeal carcinoma: A meta-analysis', 'Oral Oncol', '2016;52:11-7', 'Wei', '2016', '10.1016/j.oraloncology.2015.10.010'),
    26588425: ('Pan JJ, Ng WT, Zong JF, et al', 'Proposal for the 8th edition of the AJCC/UICC staging system for nasopharyngeal cancer in the era of intensity-modulated radiotherapy', 'Cancer', '2016;122(4):546-58', 'Pan', '2016', '10.1002/cncr.29795'),
    26666649: ('Casanova M, Özyar E, Patte C, et al', 'International randomized phase 2 study on the addition of docetaxel to the combination of cisplatin and 5-fluorouracil in the induction treatment for nasopharyngeal carcinoma in children and adolescents', 'Cancer Chemother Pharmacol', '2016;77(2):289-98', 'Casanova', '2016', '10.1007/s00280-015-2933-2'),
    26908557: ('Riley CA, Marino MJ, Hawkey N, et al', 'Sinonasal Tract Inflammation as a Precursor to Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis', 'Otolaryngol Head Neck Surg', '2016;154(5):810-6', 'Riley', '2016', '10.1177/0194599816629436'),
    27023116: ('Shen L, Li W, Wang S, et al', 'Image-based Multilevel Subdivision of M1 Category in TNM Staging System for Metastatic Nasopharyngeal Carcinoma', 'Radiology', '2016;280(3):805-14', 'Shen', '2016', '10.1148/radiol.2016151344'),
    27135270: ('Kontny U, Franzen S, Behrends U, et al', 'Diagnosis and Treatment of Nasopharyngeal Carcinoma in Children and Adolescents - Recommendations of the GPOH-NPC Study Group', 'Klin Padiatr', '2016;228(3):105-12', 'Kontny', '2016', '10.1055/s-0041-111180'),
    27367552: ('Li F, Duan F, Zhao X, et al', 'Red Meat and Processed Meat Consumption and Nasopharyngeal Carcinoma Risk: A Dose-response Meta-analysis of Observational Studies', 'Nutr Cancer', '2016;68(6):1034-43', 'Li', '2016', '10.1080/01635581.2016.1192200'),
    27468579: ('Chen Y, Xin X, Cui Z, et al', 'Diagnostic Value of Serum Epstein-Barr Virus Capsid Antigen-IgA for Nasopharyngeal Carcinoma: a Meta-Analysis Based on 21 Studies', 'Clin Lab', '2016;62(6):1155-66', 'Chen', '2016', '10.7754/clin.lab.2015.151122'),
    27535842: ('Yao K, Yang S, Shen J, et al', 'HLA-DRB1 allele polymorphism and nasopharyngeal carcinoma risk: a meta-analysis', 'Eur Arch Otorhinolaryngol', '2017;274(1):297-303', 'Yao', '2017', '10.1007/s00405-016-4264-2'),
    27567279: ('Zhang L, Huang Y, Hong S, et al', 'Gemcitabine plus cisplatin versus fluorouracil plus cisplatin in recurrent or metastatic nasopharyngeal carcinoma: a multicentre, randomised, open-label, phase 3 trial', 'Lancet', '2016;388(10054):1883-1892', 'Zhang', '2016', '10.1016/S0140-6736(16)31388-5'),
    27583859: ('Zhang M, Wei S, Su L, et al', 'Prognostic significance of pretreated serum lactate dehydrogenase level in nasopharyngeal carcinoma among Chinese population: A meta-analysis', 'Medicine (Baltimore)', '2016;95(35):e4494', 'Zhang', '2016', '10.1097/MD.0000000000004494'),
    27749596: ('Zhang J, Shu C, Song Y, et al', 'Epstein-Barr virus DNA level as a novel prognostic factor in nasopharyngeal carcinoma: A meta-analysis', 'Medicine (Baltimore)', '2016;95(40):e5130', 'Zhang', '2016', '10.1097/MD.0000000000005130'),
    27841121: ('Simo R, Robinson M, Lei M, et al', 'Nasopharyngeal carcinoma: United Kingdom National Multidisciplinary Guidelines', 'J Laryngol Otol', '2016;130(S2):S97-S103', 'Simo', '2016', '10.1017/S0022215116000517'),
    27904660: ('Chen WS, Li JJ, Hong L, et al', 'Comparison of MRI, CT and 18F-FDG PET/CT in the diagnosis of local and metastatic of nasopharyngeal carcinomas: an updated meta analysis of clinical studies', 'Am J Transl Res', '2016;8(11):4532-4547', 'Chen', '2016', ''),
    27980228: ('Lin J, Xie G, Liao G, et al', 'Prognostic value of 18F-FDG-PET/CT in patients with nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Oncotarget', '2017;8(20):33884-33896', 'Lin', '2017', '10.18632/oncotarget.13934'),
    28218577: ('Liu TB, Zheng ZH, Pan J, et al', 'Prognostic role of plasma Epstein-Barr virus DNA load for nasopharyngeal carcinoma: a meta-analysis', 'Clin Invest Med', '2017;40(1):E1-E12', 'Liu', '2017', '10.25011/cim.v40i1.28049'),
    28275034: ('Chen YP, Wang YQ, Li WF, et al', 'Critical Evaluation of the Quality and Recommendations of Clinical Practice Guidelines for Nasopharyngeal Carcinoma', 'J Natl Compr Canc Netw', '2017;15(3):336-344', 'Chen', '2017', '10.6004/jnccn.2017.0033'),
    28391025: ('Zou X, You R, Liu H, et al', 'Establishment and validation of M1 stage subdivisions for de novo metastatic nasopharyngeal carcinoma to better predict prognosis and guide treatment', 'Eur J Cancer', '2017;77:117-126', 'Zou', '2017', '10.1016/j.ejca.2017.02.029'),
    28445287: ('Huang Y, Feng M, He Q, et al', 'Prognostic value of pretreatment 18F-FDG PET-CT for nasopharyngeal carcinoma patients', 'Medicine (Baltimore)', '2017;96(17):e6721', 'Huang', '2017', '10.1097/MD.0000000000006721'),
    28607599: ('Xu C, Zhang Y, Peng L, et al', 'Optimal Modality for Detecting Distant Metastasis in Primary Nasopharyngeal Carcinoma during Initial Staging: A Systemic Review and Meta-analysis of 1774 Patients', 'J Cancer', '2017;8(7):1238-1248', 'Xu', '2017', '10.7150/jca.18361'),
    28687579: ('Tang LL, Chen YP, Mao YP, et al', 'Validation of the 8th Edition of the UICC/AJCC Staging System for Nasopharyngeal Carcinoma From Endemic Areas in the Intensity-Modulated Radiotherapy Era', 'J Natl Compr Canc Netw', '2017;15(7):913-919', 'Tang', '2017', '10.6004/jnccn.2017.0121'),
    28792880: ('Chan KCA, Woo JKS, King A, et al', 'Analysis of Plasma Epstein-Barr Virus DNA to Screen for Nasopharyngeal Cancer', 'N Engl J Med', '2017;377(6):513-522', 'Chan', '2017', '10.1056/NEJMoa1701717'),
    28797463: ('OuYang PY, Xiao Y, You KY, et al', 'Validation and comparison of the 7th and 8th edition of AJCC staging systems for non-metastatic nasopharyngeal carcinoma, and proposed staging systems from Hong Kong, Guangzhou, and Guangxi', 'Oral Oncol', '2017;72:65-72', 'OuYang', '2017', '10.1016/j.oraloncology.2017.07.011'),
    28906411: ('Li Q, Zhang J, Cheng W, et al', 'Prognostic value of maximum standard uptake value, metabolic tumor volume, and total lesion glycolysis of positron emission tomography/computed tomography in patients with nasopharyngeal carcinoma: A systematic review and meta-analysis', 'Medicine (Baltimore)', '2017;96(37):e8084', 'Li', '2017', '10.1097/MD.0000000000008084'),
    28938677: ('Xu C, Zhang R, Zhang H, et al', 'Comparison of 18FDG PET/PET-CT and bone scintigraphy for detecting bone metastases in patients with nasopharyngeal cancer: a meta-analysis', 'Oncotarget', '2017;8(35):59740-59747', 'Xu', '2017', '10.18632/oncotarget.20026'),
    28982817: ('Long M, Fu Z, Li P, et al', 'Cigarette smoking and the risk of nasopharyngeal carcinoma: a meta-analysis of epidemiological studies', 'BMJ Open', '2017;7(10):e016582', 'Long', '2017', '10.1136/bmjopen-2017-016582'),
    29137033: ('Fang Y, Xu C, Wu P, et al', 'Prognostic role of C-reactive protein in patients with nasopharyngeal carcinoma: A meta-analysis and literature review', 'Medicine (Baltimore)', '2017;96(45):e8463', 'Fang', '2017', '10.1097/MD.0000000000008463'),
    29226643: ('Zhai C, Gu K, Zhai X, et al', 'Prognostic Value of Serum Lactate Dehydrogenase in Patients with Nasopharyngeal Carcinoma: a Meta-Analysis', 'Clin Lab', '2017;63(11):1777-1785', 'Zhai', '2017', '10.7754/Clin.Lab.2017.170323'),
    29535542: ('Guo G, Fu M, Wei S, et al', 'Impact of diabetes mellitus on the risk and survival of nasopharyngeal carcinoma: a meta-analysis', 'Onco Targets Ther', '2018;11:1193-1201', 'Guo', '2018', '10.2147/OTT.S152217'),
    29611462: ('Sun C, Zhang Y, Han X, et al', 'Diagnostic Performance of Narrow Band Imaging for Nasopharyngeal Cancer: A Systematic Review and Meta-analysis', 'Otolaryngol Head Neck Surg', '2018;159(1):17-24', 'Sun', '2018', '10.1177/0194599818758302'),
    30026934: ('Yeung DC, Vlantis AC, Wong EW, et al', 'A meta-analysis of narrow-band imaging for the diagnosis of primary nasopharyngeal carcinoma', 'F1000Res', '2018;7:759', 'Yeung', '2018', '10.12688/f1000research.15183.1'),
    30029797: ('Tham T, Teegala S, Bardash Y, et al', 'Is human papillomavirus and p16 expression associated with survival outcomes in nasopharyngeal cancer?: A systematic review and meta-analysis', 'Am J Otolaryngol', '2018;39(6):764-770', 'Tham', '2018', '10.1016/j.amjoto.2018.07.005'),
    30192385: ('Lee VH, Kwong DL, Leung TW, et al', 'The addition of pretreatment plasma Epstein-Barr virus DNA into the eighth edition of nasopharyngeal cancer TNM stage classification', 'Int J Cancer', '2019;144(7):1713-1722', 'Lee', '2019', '10.1002/ijc.31856'),
    30351466: ('Guo R, Tang LL, Mao YP, et al', 'Proposed modifications and incorporation of plasma Epstein-Barr virus DNA improve the TNM staging system for Epstein-Barr virus-related nasopharyngeal carcinoma', 'Cancer', '2019;125(1):79-89', 'Guo', '2019', '10.1002/cncr.31741'),
    30352836: ('Gao N, Yang RN, Meng Z, et al', 'The prognostic value of C-reactive protein/albumin ratio in nasopharyngeal carcinoma: a meta-analysis', 'Biosci Rep', '2018;38(6)', 'Gao', '2018', '10.1042/BSR20180686'),
    30485420: ('Zhang Y, Tang LL, Li YQ, et al', 'Spontaneous remission of residual post-therapy plasma Epstein-Barr virus DNA and its prognostic implication in nasopharyngeal carcinoma: A large-scale, big-data intelligence platform-based analysis', 'Int J Cancer', '2019;144(9):2313-2319', 'Zhang', '2019', '10.1002/ijc.32021'),
    30578604: ('Li Z, Li Y, Li N, et al', 'Positron emission tomography/computed tomography outperforms MRI in the diagnosis of local recurrence and residue of nasopharyngeal carcinoma: An update evidence from 44 studies', 'Cancer Med', '2019;8(1):67-79', 'Li', '2019', '10.1002/cam4.1882'),
    30677637: ('Beigzadeh Z, Pourhassan B, Kalantary S, et al', 'Occupational exposure to wood dust and risk of nasopharyngeal cancer: A systematic review and meta-analysis', 'Environ Res', '2019;171:170-176', 'Beigzadeh', '2019', '10.1016/j.envres.2018.12.022'),
    30882625: ('Sun L, Song J, Huang Q', 'Clinicopathological and prognostic significance of p16 protein in nasopharynx cancer patients: A PRISMA-compliant meta-analysis', 'Medicine (Baltimore)', '2019;98(11):e14602', 'Sun', '2019', '10.1097/MD.0000000000014602'),
    31139018: ('Huang ZL, Liu S, Wang GN, et al', 'The prognostic significance of PD-L1 and PD-1 expression in patients with nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Cancer Cell Int', '2019;19:141', 'Huang', '2019', '10.1186/s12935-019-0863-5'),
    31150573: ('Zhang Y, Chen L, Hu GQ, et al', 'Gemcitabine and Cisplatin Induction Chemotherapy in Nasopharyngeal Carcinoma', 'N Engl J Med', '2019;381(12):1124-1135', 'Zhang', '2019', '10.1056/NEJMoa1905287'),
    31195216: ('Huang L, Zhang Y, Liu Y, et al', 'Prognostic value of retropharyngeal lymph node metastasis laterality in nasopharyngeal carcinoma and a proposed modification to the UICC/AJCC N staging system', 'Radiother Oncol', '2019;140:90-97', 'Huang', '2019', '10.1016/j.radonc.2019.04.024'),
    31199710: ('Xie X, Ren Y, Wang K, et al', 'Molecular Prognostic Value of Circulating Epstein-Barr Viral DNA in Nasopharyngeal Carcinoma: A Meta-Analysis of 27,235 Cases in the Endemic Area of Southeast Asia', 'Genet Test Mol Biomarkers', '2019;23(7):448-459', 'Xie', '2019', '10.1089/gtmb.2018.0304'),
    31258763: ('Yang S, Zhao K, Ding X, et al', 'Prognostic Significance of Hematological Markers for Patients with Nasopharyngeal Carcinoma: A Meta-analysis', 'J Cancer', '2019;10(11):2568-2577', 'Yang', '2019', '10.7150/jca.26770'),
    31345383: ('Zhang Y, Zhang ZC, Li WF, et al', 'Prognosis and staging of parotid lymph node metastasis in nasopharyngeal carcinoma: An analysis in 10,126 patients', 'Oral Oncol', '2019;95:150-156', 'Zhang', '2019', '10.1016/j.oraloncology.2019.06.013'),
    31373615: ('Ji MF, Sheng W, Cheng WM, et al', 'Incidence and mortality of nasopharyngeal carcinoma: interim analysis of a cluster randomized controlled screening trial (PRO-NPC-001) in southern China', 'Ann Oncol', '2019;30(10):1630-1637', 'Ji', '2019', '10.1093/annonc/mdz231'),
    31436869: ('Du T, Chen K, Zheng S, et al', 'Association Between Alcohol Consumption and Risk of Nasopharyngeal Carcinoma: A Comprehensive Meta-Analysis of Epidemiological Studies', 'Alcohol Clin Exp Res', '2019;43(11):2262-2273', 'Du', '2019', '10.1111/acer.14184'),
    31484795: ('Peng H, Li Z, Long Y, et al', 'Clinical value of a plasma Epstein-Barr virus DNA assay in the diagnosis of recurrent or metastatic nasopharyngeal carcinoma: a meta-analysis', 'Biosci Rep', '2019;39(9)', 'Peng', '2019', '10.1042/BSR20190691'),
    31527689: ('Nicholls JM, Lee VH, Chan SK, et al', 'Negative plasma Epstein-Barr virus DNA nasopharyngeal carcinoma in an endemic region and its influence on liquid biopsy screening programmes', 'Br J Cancer', '2019;121(8):690-698', 'Nicholls', '2019', '10.1038/s41416-019-0575-6'),
    31567957: ('Cen RX, Li YG', 'Platelet-to-lymphocyte ratio as a potential prognostic factor in nasopharyngeal carcinoma: A meta-analysis', 'Medicine (Baltimore)', '2019;98(38):e17176', 'Cen', '2019', '10.1097/MD.0000000000017176'),
    31573757: ('Yang H, Wang K, Liang Z, et al', 'Prognostic role of pre-treatment serum albumin in patients with nasopharyngeal carcinoma: A meta-analysis and systematic review', 'Clin Otolaryngol', '2020;45(2):167-176', 'Yang', '2020', '10.1111/coa.13454'),
    31586896: ('Wu LR, Zhang XM, Xie XD, et al', 'Validation of the 8th edition of AJCC/UICC staging system for nasopharyngeal carcinoma: Results from a non-endemic cohort with 10-year follow-up', 'Oral Oncol', '2019;98:141-146', 'Wu', '2019', '10.1016/j.oraloncology.2019.09.029'),
    31659449: ('Qu H, Huang Y, Zhao S, et al', 'Prognostic value of Epstein-Barr virus DNA level for nasopharyngeal carcinoma: a meta-analysis of 8128 cases', 'Eur Arch Otorhinolaryngol', '2020;277(1):9-18', 'Qu', '2020', '10.1007/s00405-019-05699-9'),
    31709181: ('Liu X, Shan C, Song Y, et al', 'Prognostic Value of Programmed Cell Death Ligand-1 Expression in Nasopharyngeal Carcinoma: A Meta-Analysis of 1,315 Patients', 'Front Oncol', '2019;9:1111', 'Liu', '2019', '10.3389/fonc.2019.01111'),
    31759378: ('Okekpa SI, S M N Mydin RB, Mangantig E, et al', 'Nasopharyngeal Carcinoma (NPC) Risk Factors: A Systematic Review and Meta-Analysis of the Association with Lifestyle, Diets, Socioeconomic and Sociodemographic in Asian Region', 'Asian Pac J Cancer Prev', '2019;20(11):3505-3514', 'Okekpa', '2019', '10.31557/APJCP.2019.20.11.3505'),
    31826376: ('Feng XX, Wang MX, Li M, et al', 'Citrus fruit intake and the risk of nasopharyngeal carcinoma', 'Asia Pac J Clin Nutr', '2019;28(4):783-792', 'Feng', '2019', '10.6133/apjcn.201912_28(4).0015'),
    31950991: ('E M, Yin J, Jin W, et al', 'Wood dust exposure and risks of nasopharyngeal carcinoma: a meta-analysis', 'Eur J Public Health', '2020;30(4):817-822', 'E', '2020', '10.1093/eurpub/ckz239'),
    32112431: ('Wotman M, Herman SW, Costantino P, et al', 'The Prognostic Role of Programmed Death-Ligand 1 in Nasopharyngeal Carcinoma', 'Laryngoscope', '2020;130(11):2598-2606', 'Wotman', '2020', '10.1002/lary.28523'),
    32117766: ('Zhou GQ, Lv JW, Tang LL, et al', 'Evaluation of the National Comprehensive Cancer Network and European Society for Medical Oncology Nasopharyngeal Carcinoma Surveillance Guidelines', 'Front Oncol', '2020;10:119', 'Zhou', '2020', '10.3389/fonc.2020.00119'),
    32175376: ('Zheng WH, He XJ, Chen FP, et al', 'Establishing M1 stage subdivisions by incorporating radiological features and Epstein-Barr virus DNA for metastatic nasopharyngeal carcinoma', 'Ann Transl Med', '2020;8(4):83', 'Zheng', '2020', '10.21037/atm.2020.01.13'),
    32217076: ('Hui EP, Li WF, Ma BB, et al', 'Integrating postradiotherapy plasma Epstein-Barr virus DNA and TNM stage for risk stratification of nasopharyngeal carcinoma to adjuvant therapy', 'Ann Oncol', '2020;31(6):769-779', 'Hui', '2020', '10.1016/j.annonc.2020.03.289'),
    32701129: ('You R, Liu YP, Huang PY, et al', 'Efficacy and Safety of Locoregional Radiotherapy With Chemotherapy vs Chemotherapy Alone in De Novo Metastatic Nasopharyngeal Carcinoma: A Multicenter Phase 3 Randomized Clinical Trial', 'JAMA Oncol', '2020;6(9):1345-1352', 'You', '2020', '10.1001/jamaoncol.2020.1808'),
    32919361: ('Tu X, Ren J, Zhao Y', 'Prognostic value of prognostic nutritional index in nasopharyngeal carcinoma: A meta-analysis containing 4511 patients', 'Oral Oncol', '2020;110:104991', 'Tu', '2020', '10.1016/j.oraloncology.2020.104991'),
    33014147: ('Shi Z, Jiang W, Chen X, et al', 'Prognostic and clinicopathological value of Ki-67 expression in patients with nasopharyngeal carcinoma: a meta-analysis', 'Ther Adv Med Oncol', '2020;12:1758835920951346', 'Shi', '2020', '10.1177/1758835920951346'),
    33202328: ('Tham T, Machado R, Russo DP, et al', 'Viral markers in nasopharyngeal carcinoma: A systematic review and meta-analysis on the detection of p16INK4a, human papillomavirus (HPV), and Ebstein-Barr virus (EBV)', 'Am J Otolaryngol', '2021;42(1):102762', 'Tham', '2021', '10.1016/j.amjoto.2020.102762'),
    33358989: ('Bossi P, Chan AT, Licitra L, et al', 'Nasopharyngeal carcinoma: ESMO-EURACAN Clinical Practice Guidelines for diagnosis, treatment and follow-up', 'Ann Oncol', '2021;32(4):452-465', 'Bossi', '2021', '10.1016/j.annonc.2020.12.007'),
    33393626: ('Li Y, Yue L, Li Y, et al', 'Prognostic value of Ki-67 in nasopharyngeal carcinoma: a meta-analysis', 'Biosci Rep', '2021;41(5)', 'Li', '2021', '10.1042/BSR20203334'),
    33405943: ('Chen YP, Ismaila N, Chua MLK, et al', 'Chemotherapy in Combination With Radiotherapy for Definitive-Intent Treatment of Stage II-IVA Nasopharyngeal Carcinoma: CSCO and ASCO Guideline', 'J Clin Oncol', '2021;39(7):840-859', 'Chen', '2021', '10.1200/JCO.20.03237'),
    33600761: ('Liu YP, Wen YH, Tang J, et al', 'Endoscopic surgery compared with intensity-modulated radiotherapy in resectable locally recurrent nasopharyngeal carcinoma: a multicentre, open-label, randomised, controlled, phase 3 trial', 'Lancet Oncol', '2021;22(3):381-390', 'Liu', '2021', '10.1016/S1470-2045(20)30673-2'),
    33691680: ('Liu W, Chen G, Gong X, et al', 'The diagnostic value of EBV-DNA and EBV-related antibodies detection for nasopharyngeal carcinoma: a meta-analysis', 'Cancer Cell Int', '2021;21(1):164', 'Liu', '2021', '10.1186/s12935-021-01862-7'),
    33787881: ('Lin JH, Wen CP, Jiang CQ, et al', 'Smoking and nasopharyngeal cancer: individual data meta-analysis of six prospective studies on 334 935 men', 'Int J Epidemiol', '2021;50(3):975-986', 'Lin', '2021', '10.1093/ije/dyab060'),
    33844410: ('Ben-Ami T, Kontny U, Surun A, et al', 'Nasopharyngeal carcinoma in children and adolescents: The EXPeRT/PARTNER diagnostic and therapeutic recommendations', 'Pediatr Blood Cancer', '2021;68 Suppl 4:e29018', 'Ben-Ami', '2021', '10.1002/pbc.29018'),
    33849968: ('Chang ET, Ye W, Zeng YX, et al', 'The Evolving Epidemiology of Nasopharyngeal Carcinoma', 'Cancer Epidemiol Biomarkers Prev', '2021;30(6):1035-1047', 'Chang', '2021', '10.1158/1055-9965.EPI-20-1702'),
    34027599: ('Liu W, Chen G, Zhang C, et al', 'Prognostic significance of tumor-infiltrating lymphocytes and macrophages in nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Eur Arch Otorhinolaryngol', '2022;279(1):25-35', 'Liu', '2022', '10.1007/s00405-021-06879-2'),
    34111416: ('Chen YP, Liu X, Zhou Q, et al', 'Metronomic capecitabine as adjuvant therapy in locoregionally advanced nasopharyngeal carcinoma: a multicentre, open-label, parallel-group, randomised, controlled, phase 3 trial', 'Lancet', '2021;398(10297):303-313', 'Chen', '2021', '10.1016/S0140-6736(21)01123-5'),
    34153713: ('Lee AWM, Lee VHF, Ng WT, et al', 'A systematic review and recommendations on the use of plasma EBV DNA for nasopharyngeal carcinoma', 'Eur J Cancer', '2021;153:109-122', 'Lee', '2021', '10.1016/j.ejca.2021.05.022'),
    34174189: ('Yang Y, Qu S, Li J, et al', 'Camrelizumab versus placebo in combination with gemcitabine and cisplatin as first-line treatment for recurrent or metastatic nasopharyngeal carcinoma (CAPTAIN-1st): a multicentre, randomised, double-blind, phase 3 trial', 'Lancet Oncol', '2021;22(8):1162-1174', 'Yang', '2021', '10.1016/S1470-2045(21)00302-8'),
    34193149: ('Liang T, Liu W, Xie J, et al', 'Serum EA-IgA and D-dimer, but not VCA-IgA, are associated with prognosis in patients with nasopharyngeal carcinoma: a meta-analysis', 'Cancer Cell Int', '2021;21(1):329', 'Liang', '2021', '10.1186/s12935-021-02035-2'),
    34341578: ('Mai HQ, Chen QY, Chen D, et al', 'Toripalimab or placebo plus chemotherapy as first-line treatment in advanced nasopharyngeal carcinoma: a multicenter randomized phase 3 trial', 'Nat Med', '2021;27(9):1536-1543', 'Mai', '2021', '10.1038/s41591-021-01444-0'),
    34433440: ('Wu CF, Lin L, Mao YP, et al', 'Liquid biopsy posttreatment surveillance in endemic nasopharyngeal carcinoma: a cost-effective strategy to integrate circulating cell-free Epstein-Barr virus DNA', 'BMC Med', '2021;19(1):193', 'Wu', '2021', '10.1186/s12916-021-02076-4'),
    34465768: ('Zhou X, Cao SM, Cai YL, et al', 'A comprehensive risk score for effective risk stratification and screening of nasopharyngeal carcinoma', 'Nat Commun', '2021;12(1):5189', 'Zhou', '2021', '10.1038/s41467-021-25402-z'),
    34490092: ('Chen X, Liang R, Lai L, et al', 'Prognostic Role of EGFR/p-EGFR in Patients With Nasopharyngeal Carcinoma: A Meta-Analysis', 'Front Oncol', '2021;11:697369', 'Chen', '2021', '10.3389/fonc.2021.697369'),
    34490093: ('Jing SW, Xu Q, Zhang XY, et al', 'Are People With Blood Group O More Susceptible to Nasopharyngeal Carcinoma and Have Worse Survival Rates? A Systematic Review and Meta-Analysis', 'Front Oncol', '2021;11:698113', 'Jing', '2021', '10.3389/fonc.2021.698113'),
    34507205: ('Tsai TY, Chou YC, Lu YA, et al', 'The prognostic value of radiologic extranodal extension in nasopharyngeal carcinoma: Systematic review and meta-analysis', 'Oral Oncol', '2021;122:105518', 'Tsai', '2021', '10.1016/j.oraloncology.2021.105518'),
    34540670: ('Chiang CL, Guo Q, Ng WT, et al', 'Prognostic Factors for Overall Survival in Nasopharyngeal Cancer and Implication for TNM Staging by UICC: A Systematic Review of the Literature', 'Front Oncol', '2021;11:703995', 'Chiang', '2021', '10.3389/fonc.2021.703995'),
    34554238: ('Li WZ, Wu HJ, Lv SH, et al', 'Assessment of Survival Model Performance Following Inclusion of Epstein-Barr Virus DNA Status in Conventional TNM Staging Groups in Epstein-Barr Virus-Related Nasopharyngeal Carcinoma', 'JAMA Netw Open', '2021;4(9):e2124721', 'Li', '2021', '10.1001/jamanetworkopen.2021.24721'),
    34556743: ('Lee MK, Choi Y, Jung SL', 'Diffusion-weighted MRI for predicting treatment response in patients with nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Sci Rep', '2021;11(1):18986', 'Lee', '2021', '10.1038/s41598-021-98508-5'),
    34699681: ('Tang LL, Chen YP, Chen CB, et al', 'The Chinese Society of Clinical Oncology (CSCO) clinical guidelines for the diagnosis and treatment of nasopharyngeal carcinoma', 'Cancer Commun (Lond)', '2021;41(11):1195-1227', 'Tang', '2021', '10.1002/cac2.12218'),
    34721672: ('Chen FP, Lin L, Liang JH, et al', 'Development of a risk classification system combining TN-categories and circulating EBV DNA for non-metastatic NPC in 10,149 endemic cases', 'Ther Adv Med Oncol', '2021;13:17588359211052417', 'Chen', '2021', '10.1177/17588359211052417'),
    34743068: ('Liang YJ, Wen DX, Luo MJ, et al', 'Induction or adjuvant chemotherapy plus concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in paediatric nasopharyngeal carcinoma in the IMRT era: A recursive partitioning risk stratification analysis based on EBV DNA', 'Eur J Cancer', '2021;159:133-143', 'Liang', '2021', '10.1016/j.ejca.2021.09.045'),
    35040516: ('Wu SS, Chen B, Fleming CW, et al', 'Nasopharyngeal cancer: Incidence and prognosis of human papillomavirus and Epstein-Barr virus association at a single North American institution', 'Head Neck', '2022;44(4):851-861', 'Wu', '2022', '10.1002/hed.26976'),
    35050540: ('Gao P, Peng W, Hu Y', 'Prognostic and clinicopathological significance of lymphocyte-to-monocyte ratio in patients with nasopharyngeal carcinoma', 'Head Neck', '2022;44(3):624-632', 'Gao', '2022', '10.1002/hed.26952'),
    35060503: ('Hong X, Wang G, Xu G, et al', 'Prognostic value of EGFR and p-EGFR in nasopharyngeal carcinoma: A systematic review and meta-analysis', 'Medicine (Baltimore)', '2022;101(3):e28507', 'Hong', '2022', '10.1097/MD.0000000000028507'),
    35094122: ('Lian M', 'Salted fish and processed foods intake and nasopharyngeal carcinoma risk: a dose-response meta-analysis of observational studies', 'Eur Arch Otorhinolaryngol', '2022;279(5):2501-2509', 'Lian', '2022', '10.1007/s00405-021-07210-9'),
    35101468: ('Sun XS, Zhu MY, Wen DX, et al', 'Establishment and validation of a recursive partitioning analysis based prognostic model for guiding re-radiotherapy in locally recurrent nasopharyngeal carcinoma patients', 'Radiother Oncol', '2022;168:61-68', 'Sun', '2022', '10.1016/j.radonc.2022.01.026'),
    35121396: ('Chan SK, Lin C, Huang SH, et al', 'Refining TNM-8 M1 categories with anatomic subgroups for previously untreated de novo metastatic nasopharyngeal carcinoma', 'Oral Oncol', '2022;126:105736', 'Chan', '2022', '10.1016/j.oraloncology.2022.105736'),
    35145598: ('Alami IE, Gihbid A, Charoute H, et al', 'Prognostic value of Epstein-Barr virus DNA load in nasopharyngeal carcinoma: a meta-analysis', 'Pan Afr Med J', '2022;41:6', 'Alami', '2022', '10.11604/pamj.2022.41.6.28946'),
    35223448: ('Chen S, Yang D, Liao X, et al', 'Failure Patterns of Recurrence and Metastasis After Intensity-Modulated Radiotherapy in Patients With Nasopharyngeal Carcinoma: Results of a Multicentric Clinical Study', 'Front Oncol', '2021;11:693199', 'Chen', '2021', '10.3389/fonc.2021.693199'),
    35279160: ('Wu Z, Zhang L, He Q, et al', 'Characteristics of locoregional extension of unilateral nasopharyngeal carcinoma and suggestions for clinical target volume delineation', 'Radiat Oncol', '2022;17(1):52', 'Wu', '2022', '10.1186/s13014-022-02017-2'),
    35414057: ('He YQ, Wang TM, Ji M, et al', 'A polygenic risk score for nasopharyngeal carcinoma shows potential for risk stratification and personalized screening', 'Nat Commun', '2022;13(1):1966', 'He', '2022', '10.1038/s41467-022-29570-4'),
    35491007: ('Chan DCT, Lam WKJ, Hui EP, et al', 'Improved risk stratification of nasopharyngeal cancer by targeted sequencing of Epstein-Barr virus DNA in post-treatment plasma', 'Ann Oncol', '2022;33(8):794-803', 'Chan', '2022', '10.1016/j.annonc.2022.04.068'),
    35499636: ('Gorolay VV, Niles NN, Huo YR, et al', 'MRI detection of suspected nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Neuroradiology', '2022;64(8):1471-1481', 'Gorolay', '2022', '10.1007/s00234-022-02941-w'),
    35571639: ('Feng H, Zhou Y, Wang L, et al', 'Consumption of processed food and risk of nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Transl Cancer Res', '2022;11(4):872-879', 'Feng', '2022', '10.21037/tcr-22-690'),
    35596198: ('Ai QH, Hung KF, So TY, et al', 'Prognostic value of cervical nodal necrosis on staging imaging of nasopharyngeal carcinoma in era of intensity-modulated radiotherapy: a systematic review and meta-analysis', 'Cancer Imaging', '2022;22(1):24', 'Ai', '2022', '10.1186/s40644-022-00462-6'),
    35658769: ('Jin X, Hu R, Guo H, et al', 'Pretreatment Body Mass Index (BMI) as an Independent Prognostic Factor in Nasopharyngeal Carcinoma Survival: A Systematic Review and Meta-Analysis', 'Nutr Cancer', '2022;74(10):3457-3467', 'Jin', '2022', '10.1080/01635581.2022.2084557'),
    35908365: ('Chow JCH, Lee AWM, Wong CHL, et al', 'Epstein-Barr virus directed screening for nasopharyngeal carcinoma in individuals with positive family history: A systematic review', 'Oral Oncol', '2022;133:106031', 'Chow', '2022', '10.1016/j.oraloncology.2022.106031'),
    36159905: ('Thamboo A, Tran KH, Ye AX, et al', 'Surveillance tools for detection of recurrent nasopharyngeal carcinoma: An evidence-based review and recommendations', 'World J Otorhinolaryngol Head Neck Surg', '2022;8(3):187-204', 'Thamboo', '2022', '10.1016/j.wjorl.2020.12.002'),
    36227615: ('Miao J, Wang L, Tan SH, et al', 'Adjuvant Capecitabine Following Concurrent Chemoradiotherapy in Locoregionally Advanced Nasopharyngeal Carcinoma: A Randomized Clinical Trial', 'JAMA Oncol', '2022;8(12):1776-85', 'Miao', '2022', '10.1001/jamaoncol.2022.4656'),
    36241564: ('Lian M', 'Combining Epstein-Barr virus antibodies for early detection of nasopharyngeal carcinoma: A meta-analysis', 'Auris Nasus Larynx', '2023;50(3):430-439', 'Lian', '2023', '10.1016/j.anl.2022.09.010'),
    36375563: ('Yao JJ, Jin YN, Lin YJ, et al', 'The feasibility of reduced-dose radiotherapy in childhood nasopharyngeal carcinoma with favorable response to neoadjuvant chemotherapy', 'Radiother Oncol', '2023;178:109414', 'Yao', '2023', '10.1016/j.radonc.2022.11.003'),
    36380690: ('Li W, Liu Q, Xu H, et al', 'Innovative Fudan rT staging in endoscopic surgery for recurrent nasopharyngeal carcinoma', 'Head Neck', '2023;45(2):355-364', 'Li', '2023', '10.1002/hed.27244'),
    36403072: ('Zeng Z, Xu S, Wang D, et al', 'Prognostic significance of systemic immune-inflammation index in patients with nasopharyngeal carcinoma: a meta-analysis', 'Syst Rev', '2022;11(1):247', 'Zeng', '2022', '10.1186/s13643-022-02123-y'),
    36455583: ('Lee VH, Adham M, Ben Kridis W, et al', 'International recommendations for plasma Epstein-Barr virus DNA measurement in nasopharyngeal carcinoma in resource-constrained settings: lessons from the COVID-19 pandemic', 'Lancet Oncol', '2022;23(12):e544-e551', 'Lee', '2022', '10.1016/S1470-2045(22)00505-8'),
    36529446: ('Bossi P, Chan AT, Even C, et al', 'ESMO-EURACAN Clinical Practice Guideline update for nasopharyngeal carcinoma: adjuvant therapy and first-line treatment of recurrent/metastatic disease', 'Ann Oncol', '2023;34(3):247-250', 'Bossi', '2023', '10.1016/j.annonc.2022.11.011'),
    36568172: ('Ding H, Liang J, Qiu L, et al', 'Prospective comparison of 68Ga-FAPI-04 and 18F-FDG PET/CT for tumor staging in nasopharyngeal carcinoma', 'Front Oncol', '2022;12:1047010', 'Ding', '2022', '10.3389/fonc.2022.1047010'),
    36723440: ('Lam WKJ, King AD, Miller JA, et al', 'Recommendations for Epstein-Barr virus-based screening for nasopharyngeal cancer in high- and intermediate-risk regions', 'J Natl Cancer Inst', '2023;115(4):355-364', 'Lam', '2023', '10.1093/jnci/djad012'),
    36816962: ('Wang L, Qin X, Zhang Y, et al', 'The prognostic predictive value of systemic immune index and systemic inflammatory response index in nasopharyngeal carcinoma: A systematic review and meta-analysis', 'Front Oncol', '2023;13:1006233', 'Wang', '2023', '10.3389/fonc.2023.1006233'),
    36858784: ('Rodrigues Dias D, Breda E, Sousa F, et al', 'Nasopharyngeal carcinoma in a non-endemic country-Validation of the new NPC staging system', 'Acta Otorrinolaringol Esp (Engl Ed)', '2023;74(1):39-49', 'Rodrigues Dias', '2023', '10.1016/j.otoeng.2022.04.001'),
    36976818: ('Feng Y, Xu T, Xu Y, et al', 'Do all patients at the initial stage of nasopharyngeal carcinoma need bone metastasis screening? A retrospective study', 'Head Neck', '2023;45(6):1476-1485', 'Feng', '2023', '10.1002/hed.27360'),
    37116129: ('Romdhoni AC, Rejeki PS, Guo HR, et al', 'Risk Factors Associated with Nasopharyngeal Cancer Incidences in Indonesia: A Systematic Review and Meta-Analysis', 'Asian Pac J Cancer Prev', '2023;24(4):1105-1111', 'Romdhoni', '2023', '10.31557/APJCP.2023.24.4.1105'),
    37418058: ('Jin YN, Ruan ZH, Cao WW, et al', 'Concurrent chemoradiotherapy with or without neoadjuvant chemotherapy in pediatric patients with stage III-IVa nasopharyngeal carcinoma: a real-world propensity score-matched cohort study', 'J Cancer Res Clin Oncol', '2023;149(13):11929-11940', 'Jin', '2023', '10.1007/s00432-023-05041-1'),
    37478397: ('Lou PJ, Jacky Lam WK, Hsu WL, et al', 'Performance and Operational Feasibility of Epstein-Barr Virus-Based Screening for Detection of Nasopharyngeal Carcinoma: Direct Comparison of Two Alternative Approaches', 'J Clin Oncol', '2023;41(26):4257-4266', 'Lou', '2023', '10.1200/JCO.22.01979'),
    37587425: ('Wang X, Sun H, Li L, et al', 'Changing patterns of nasopharyngeal carcinoma incidence in Hong Kong: a 30-year analysis and future projections', 'BMC Cancer', '2023;23(1):761', 'Wang', '2023', '10.1186/s12885-023-11296-1'),
    37646678: ('Li T, Li F, Guo X, et al', 'Anti-Epstein-Barr Virus BNLF2b for Mass Screening for Nasopharyngeal Cancer', 'N Engl J Med', '2023;389(9):808-819', 'Li', '2023', '10.1056/NEJMoa2301496'),
    37691885: ('Luo DH, Li XY, Guo SS, et al', 'Paclitaxel liposome, cisplatin and 5-fluorouracil-based induction chemotherapy followed by de-escalated intensity-modulated radiotherapy with concurrent cisplatin in stage IVA-IVB childhood nasopharyngeal carcinoma in endemic area: a phase II, single-arm trial', 'Lancet Reg Health West Pac', '2023;40:100895', 'Luo', '2023', '10.1016/j.lanwpc.2023.100895'),
    37728964: ('Zhang Y, Rumgay H, Li M, et al', 'Nasopharyngeal Cancer Incidence and Mortality in 185 Countries in 2020 and the Projected Burden in 2040: Population-Based Global Epidemiological Profiling', 'JMIR Public Health Surveill', '2023;9:e49968', 'Zhang', '2023', '10.2196/49968'),
    37736546: ('Zong D, Jiang N, Kong C, et al', 'Distribution pattern of medial group retropharyngeal lymph nodes and its implication in optimizing clinical target volume in nasopharyngeal carcinoma', 'Front Oncol', '2023;13:1228994', 'Zong', '2023', '10.3389/fonc.2023.1228994'),
    37902657: ('You R, Liu YP, Chen XZ, et al', 'Surgical treatment of nasopharyngeal cancer - a consensus recommendation from two Chinese associations', 'Rhinology', '2024;62(1):23-34', 'You', '2024', '10.4193/Rhin23.054'),
    38015220: ('Mai HQ, Chen QY, Chen D, et al', 'Toripalimab Plus Chemotherapy for Recurrent or Metastatic Nasopharyngeal Carcinoma: The JUPITER-02 Randomized Clinical Trial', 'JAMA', '2023;330(20):1961-1970', 'Mai', '2023', '10.1001/jama.2023.20181'),
    38056062: ('Neo J, Yip PL, Ong EHW, et al', 'Longitudinal post-radiotherapy plasma Epstein-Barr virus DNA trends inform on optimal risk stratification in endemic nasopharyngeal carcinoma', 'Oral Oncol', '2024;148:106655', 'Neo', '2024', '10.1016/j.oraloncology.2023.106655'),
    38073447: ('Lu TZ, Zeng FJ, Hu YJ, et al', 'Anatomic prognostic factors and their potential roles in refining M1 classification for de novo metastatic nasopharyngeal carcinoma', 'Cancer Med', '2023;12(24):22091-22102', 'Lu', '2023', '10.1002/cam4.6816'),
    38101457: ('Ai QYH, King AD, Yuan H, et al', 'Radiologic extranodal extension for nodal staging in nasopharyngeal carcinoma', 'Radiother Oncol', '2024;191:110050', 'Ai', '2024', '10.1016/j.radonc.2023.110050'),
    38156901: ('Wang L, Wu Z, He Q, et al', 'Distribution of regional lymph nodes metastasis in 870 cases of nasopharyngeal carcinoma and the suggestions for individualized elective prophylactic neck irradiation with intensity-modulated radiotherapy', 'Cancer Med', '2024;13(3):e6723', 'Wang', '2024', '10.1002/cam4.6723'),
    38171488: ('King AD, Ai QYH, Lam WKJ, et al', 'Early detection of nasopharyngeal carcinoma: performance of a short contrast-free screening magnetic resonance imaging', 'J Natl Cancer Inst', '2024;116(5):665-672', 'King', '2024', '10.1093/jnci/djad260'),
    38242125: ('Du XJ, Wang GY, Zhu XD, et al', 'Refining the 8th edition TNM classification for EBV related nasopharyngeal carcinoma', 'Cancer Cell', '2024;42(3):464-473.e3', 'Du', '2024', '10.1016/j.ccell.2023.12.020'),
    38285234: ('van Velsen JS, van der Vegt B, Plaat BEC, et al', 'Nasopharyngeal carcinoma: nationwide trends in subtype-specific incidence and survival over 3 decades in a non-endemic area', 'J Cancer Res Clin Oncol', '2024;150(2):49', 'van Velsen', '2024', '10.1007/s00432-023-05547-8'),
    38320164: ('Chan KCA, Lam WKJ, King A, et al', 'Plasma Epstein-Barr Virus DNA and Risk of Future Nasopharyngeal Cancer', 'NEJM Evid', '2023;2(7):EVIDoa2200309', 'Chan', '2023', '10.1056/EVIDoa2200309'),
    38805547: ('Wong KW, Hui KF, Lam KP, et al', 'Meta-analysis of Epstein-Barr virus genomes in Southern Chinese identifies genetic variants and high risk viral lineage associated with nasopharyngeal carcinoma', 'PLoS Pathog', '2024;20(5):e1012263', 'Wong', '2024', '10.1371/journal.ppat.1012263'),
    38850403: ('Zhu M, Li P, Zhang H, et al', 'New T staging recommendations for recurrent nasopharyngeal carcinoma', 'J Cancer Res Clin Oncol', '2024;150(6):298', 'Zhu', '2024', '10.1007/s00432-024-05821-3'),
    39213210: ('Deng Q, Hou Y, Zhang X, et al', 'A systematic review of the predictive value of radiomics for nasopharyngeal carcinoma prognosis', 'Medicine (Baltimore)', '2024;103(35):e39302', 'Deng', '2024', '10.1097/MD.0000000000039302'),
    39244576: ('Liu H, Lei L, Song S, et al', 'The serological diagnostic value of EBV-related IgA antibody panels for nasopharyngeal carcinoma: a diagnostic test accuracy meta-analysis', 'BMC Cancer', '2024;24(1):1115', 'Liu', '2024', '10.1186/s12885-024-12878-3'),
    39272869: ('Quartuccio N, Pulizzi S, Modica DM, et al', 'Head-to-Head Comparison of [18F]FDG PET Imaging and MRI for the Detection of Recurrence or Residual Tumor in Patients with Nasopharyngeal Carcinoma: A Meta-Analysis', 'Cancers (Basel)', '2024;16(17)', 'Quartuccio', '2024', '10.3390/cancers16173011'),
    39353160: ('Chen WJ, Yu X, Lu YQ, et al', 'Impact of an Epstein-Barr Virus Serology-Based Screening Program on Nasopharyngeal Carcinoma Mortality: A Cluster-Randomized Controlled Trial', 'J Clin Oncol', '2025;43(1):22-31', 'Chen', '2025', '10.1200/JCO.23.01296'),
    39383626: ('Zhao BY, Hirayama S, Goss D, et al', 'Human papillomavirus-associated nasopharyngeal carcinoma: A systematic review and meta-analysis', 'Oral Oncol', '2024;159:107057', 'Zhao', '2024', '10.1016/j.oraloncology.2024.107057'),
    39388190: ('Pan JJ, Mai HQ, Ng WT, et al', 'Ninth Version of the AJCC and UICC Nasopharyngeal Cancer TNM Staging Classification', 'JAMA Oncol', '2024;10(12):1627-35', 'Pan', '2024', '10.1001/jamaoncol.2024.4354'),
    39426079: ('Wen D, Gu L, Long H, et al', 'Recursive partitioning analysis model for de novo metastatic nasopharyngeal carcinoma treated with locoregional radiotherapy following chemoimmunotherapy', 'ESMO Open', '2024;9(11):103960', 'Wen', '2024', '10.1016/j.esmoop.2024.103960'),
    39440663: ('Possenti I, Martini A, Bagnardi V, et al', 'Association between cigarette smoking and nasopharyngeal cancer risk: a meta-analysis', 'Rhinology', '2025;63(1):13-21', 'Possenti', '2025', '10.4193/Rhin24.265'),
    39478819: ('Lei J, Li X, Xue W, et al', '[18F]FDG PET/CT versus [18F]FDG PET/MRI in the diagnosis of lymph node metastasis in nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Front Med (Lausanne)', '2024;11:1450526', 'Lei', '2024', '10.3389/fmed.2024.1450526'),
    39492804: ('Schiess E, Jensen KH, Kristensen MH, et al', 'Epidemiology and treatment outcome of nasopharyngeal carcinoma in a low-incidence population - a DAHANCA analysis in Denmark 2000-2018', 'Acta Oncol', '2024;63:850-857', 'Schiess', '2024', '10.2340/1651-226X.2024.40499'),
    39838879: ('Su S, Wang G, Ye X, et al', 'The role of 18 F-FDG PET/CT in detecting recurrence and metastasis in posttreatment nasopharyngeal carcinoma patients with elevated Epstein-Barr virus DNA', 'Nucl Med Commun', '2025;46(4):356-361', 'Su', '2025', '10.1097/MNM.0000000000001954'),
    39889966: ('Zhong J, Chen H, Chen X, et al', 'Identifying adverse nodal features associated with poor prognosis in stage IB nasopharyngeal carcinoma patients based on the 9th AJCC/UICC staging system: Implications for treatment intensification', 'Radiother Oncol', '2025;205:110747', 'Zhong', '2025', '10.1016/j.radonc.2025.110747'),
    39954311: ('Xu H, Hu Y, Xie T, et al', 'Validation and development of a refined M1 category for nasopharyngeal carcinoma based on the version-nine of AJCC/UICC TNM staging system in the immunotherapy era: A multicenter cohort study', 'Eur J Cancer', '2025;219:115305', 'Xu', '2025', '10.1016/j.ejca.2025.115305'),
    40054465: ('Lam WKJ, Kang G, Chan CML, et al', 'Fragmentomics profiling and quantification of plasma Epstein-Barr virus DNA enhance prediction of future nasopharyngeal carcinoma', 'Cancer Cell', '2025;43(4):728-739.e5', 'Lam', '2025', '10.1016/j.ccell.2025.02.002'),
    40179820: ('Neo J, Ong EHW, Zhang X, et al', 'Plasma Epstein-Barr virus DNA for disease surveillance in endemic nasopharyngeal carcinoma: Analysis of a real-world database', 'Eur J Cancer', '2025;220:115396', 'Neo', '2025', '10.1016/j.ejca.2025.115396'),
    40398958: ('Qu B, Sun L, Deng H, et al', 'Diagnostic value of BNLF2b antibody, dual-antibody testing and Epstein-Barr virus DNA in nasopharyngeal carcinoma: a prospective cohort study in Hunan Province, China', 'BMJ Open', '2025;15(5):e100538', 'Qu', '2025', '10.1136/bmjopen-2025-100538'),
    40575840: ('Wang CW, Huang BS, Liang HK, et al', 'Nasopharyngeal Carcinoma in Intensity-Modulated Radiation Therapy Era: Competing-Risk Analysis, Recurrence, and Postrecurrence Survival', 'Head Neck', '2025;47(11):3076-3085', 'Wang', '2025', '10.1002/hed.28228'),
    40644429: ('Gu X, Shi Y', 'Prognostic value of sarcopenia in patients with nasopharyngeal carcinoma: a meta-analysis', 'Ann Med', '2025;57(1):2530695', 'Gu', '2025', '10.1080/07853890.2025.2530695'),
    40692079: ('Zheng S, Liu Y, He Z, et al', 'CNG (Collaborative Nasopharyngeal Carcinoma Group) stage: Improved prognostic stratification of nasopharyngeal carcinoma and association with Epstein-Barr virus DNA in the intensity-modulated radiation therapy era', 'Radiother Oncol', '2025;210:111051', 'Zheng', '2025', '10.1016/j.radonc.2025.111051'),
    41421245: ('Liu Q, Wei JN, Zhou JY, et al', 'Development of a simplified scoring system for MRI-detected retropharyngeal lymph node features to optimize AJCC 9th edition N classification in nasopharyngeal carcinoma', 'Oral Oncol', '2026;173:107825', 'Liu', '2026', '10.1016/j.oraloncology.2025.107825'),
    41548058: ('Zhou HN, Li T, Peng YN, et al', 'Five-year comparison of magnetic resonance imaging and endoscopy for nasopharyngeal carcinoma detection among high-risk populations undergoing screening', 'Cancer', '2026;132(2):e70256', 'Zhou', '2026', '10.1002/cncr.70256'),
    41587532: ('Zhong J, Chen H, Yan Z, et al', 'Refinement of N category in version-nine of AJCC/UICC TNM staging system for nasopharyngeal carcinoma based on the international consensus recommendations for diagnosing extranodal extension', 'Oral Oncol', '2026;174:107866', 'Zhong', '2026', '10.1016/j.oraloncology.2026.107866'),
    41632574: ('Chen SH, Cheng NM, Fan KS, et al', 'Refining M1-Stage Stratification in De Novo Metastatic Nasopharyngeal Carcinoma Using 18F-FDG PET/CT: Preliminary Evidence', 'Clin Nucl Med', '2026;51(3):195-202', 'Chen', '2026', '10.1097/RLU.0000000000006292'),
    41701473: ('Rueda Domínguez A, Cirauqui B, García Castaño A, et al', 'SEOM-TTCC clinical guideline for nasopharyngeal carcinoma (update 2025)', 'Clin Transl Oncol', '2026;28(4):1151-1164', 'Rueda Domínguez', '2026', '10.1007/s12094-026-04252-5'),
    41718535: ('Gu B, Lin S, Bai L, et al', 'Prospective Head-to-Head Comparison of 18F-FDG and 68Ga-FAPI PET/CT in De Novo and Recurrent Epstein-Barr Virus-associated Nasopharyngeal Carcinoma', 'Radiol Imaging Cancer', '2026;8(2):e250437', 'Gu', '2026', '10.1148/rycan.250437'),
    41827264: ('Zhao YN, Lan XW, He Y, et al', 'Diagnostic and Economic Evaluation of [18F]FDG PET/CT Versus MRI for Lymph Node Staging in Nasopharyngeal Carcinoma: Implications for Individualized Upper-Neck-Only Irradiation', 'J Clin Med', '2026;15(5)', 'Zhao', '2026', '10.3390/jcm15051849'),
    41869805: ('Cheng G, Zhang X, Fang Y, et al', 'Comparison of the eighth and ninth editions of American Joint Committee on Cancer/Union for International Cancer Control staging for non-metastatic nasopharyngeal carcinoma', 'Otolaryngol Pol', '2026;80(2):23-30', 'Cheng', '2026', '10.5604/01.3001.0055.6383'),
    41889314: ('Begum F, Yasmin F, Khan ER, et al', 'Outcome of Pediatric Nasopharyngeal Carcinoma With Induction Chemotherapy and Concurrent Chemoradiotherapy-Experiences in a Tertiary Cancer Center, Bangladesh', 'J Pediatr Hematol Oncol', '2026;48(3):133-138', 'Begum', '2026', '10.1097/MPH.0000000000003187'),
    42009870: ('Cao C, Treechairusame T, Wu Y, et al', 'Staging of non-metastatic nasopharyngeal carcinoma with PET/CT', 'Eur Radiol', '2026;36(8):6389-6398', 'Cao', '2026', '10.1007/s00330-026-12537-0'),
    42020409: ('Wu ZC, Yu X, Yi GC, et al', 'Nasopharyngeal carcinoma screening using Epstein-Barr virus Cp methylation triage in two population-based screening cohorts', 'Nat Commun', '2026;17(1)', 'Wu', '2026', '10.1038/s41467-026-72285-z'),
    42166171: ('Hsu WL, Tang J, Lam HY, et al', 'Novel Anti-BNLF2b Antibody Screening and Early Detection of Nasopharyngeal Carcinoma', 'JAMA Otolaryngol Head Neck Surg', '2026;152(7):669-676', 'Hsu', '2026', '10.1001/jamaoto.2026.0838'),
    42268307: ('Huang Y, Wu Z, Huang D, et al', 'Head-to-head pathologic validation of Node-RADS vs size-based criteria for cervical lymph node metastasis in nasopharyngeal carcinoma', 'Eur Radiol', '2026;36(10):7419-7430', 'Huang', '2026', '10.1007/s00330-026-12675-5'),
    42361386: ('Zhang H, Song X, Yang J, et al', 'A novel surgical T staging system for recurrent nasopharyngeal carcinoma: advancing prognostic accuracy and clinical applicability', 'J Neurosurg', '2026;145(3):777-785', 'Zhang', '2026', '10.3171/2026.1.JNS251258'),
    42426668: ('Sebsibe S, Desale S, Kassa S, et al', 'Burden of Epstein-Barr virus in gastric cancer, nasopharyngeal carcinoma, and Burkitt lymphoma in Africa: a systematic review and meta-analysis', 'BMC Infect Dis', '2026;26(1)', 'Sebsibe', '2026', '10.1186/s12879-026-13980-6'),
    42435818: ('Kaufmann J, Nikolaidou E, Krabbes I, et al', 'Medial retropharyngeal lymph node involvement in nasopharyngeal cancer patients treated with radiotherapy in Germany - A multicenter analysis', 'Radiother Oncol', '2026;222:111696', 'Kaufmann', '2026', '10.1016/j.radonc.2026.111696'),
    42482762: ('Wang Y, Zhang L, Liu Q, et al', 'Prognostic significance of inflammation-based markers in nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Front Oncol', '2026;16:1806939', 'Wang', '2026', '10.3389/fonc.2026.1806939'),
    42528661: ('Nguyen Van D, Nguyen Huy P, Le Thi H, et al', 'Results of applying the 9th edition TNM classification in the staging assessment of nasopharyngeal carcinoma: first data in Vietnam', 'Front Oncol', '2026;16:1830412', 'Nguyen Van', '2026', '10.3389/fonc.2026.1830412'),
    42557921: ('Xu H, Chen X, Huang D, et al', 'Upper Versus Middle-Neck Involvement in TNM-9 Stage IB Nasopharyngeal Carcinoma: Implications for De-Escalation and Intensification Strategies', 'Cancer Med', '2026;15(8):e72166', 'Xu', '2026', '10.1002/cam4.72166'),
    42726913: ('Liu Q, Handoko, Li JS, et al', 'A systematic review of international/national guidelines for the management of nasopharyngeal carcinoma: Convergence and divergence of recommendations', 'Cancer', '2026;132(18):e70604', 'Liu', '2026', '10.1002/cncr.70604'),
    42746852: ('Lindegaard AM, Haakansson K, Andersen M, et al', 'Pattern of Failure in Nasopharyngeal Carcinoma After Radiotherapy in a Low-Incidence Population: A DAHANCA Study', 'Head Neck', '2026 (online ahead of print)', 'Lindegaard', '2026', '10.1002/hed.70460'),
    42756520: ('Jin T, Bu T, Lu B, et al', 'Validation and refinement of the N classification for nasopharyngeal carcinoma based on the 9th version AJCC/UICC TNM staging system in non-endemic regions of China: a multicenter cohort study', 'Clin Transl Radiat Oncol', '2027;62:101285', 'Jin', '2027', '10.1016/j.ctro.2026.101285'),
    42764246: ('Wei Y, Qin D, Yang B, et al', 'Validation of the 9th Edition of the Tumor-Node-Metastasis Staging System for Non-Metastatic Nasopharyngeal Carcinoma: A Multicenter Retrospective Analysis From High-Incidence Regions', 'Cancer Med', '2026;15(9):e72303', 'Wei', '2026', '10.1002/cam4.72303'),
    42870785: ('Lu Y, Chen B, Ye J, et al', 'Prognostic value of neutrophil-to-lymphocyte ratio in nasopharyngeal carcinoma: a systematic review and meta-analysis of 30 cohorts through June 30, 2026', 'Transl Cancer Res', '2026;15(9):710', 'Lu', '2026', '10.21037/tcr-2026-1021'),
    42897534: ('Wang G, Huo L, Zhu X, et al', 'Defining optimal treatment strategies for nasopharyngeal carcinoma based on the ninth edition TNM staging system: insights from a multicenter cohort study in an endemic region', 'BMC Med', '2026;24(1)', 'Wang', '2026', '10.1186/s12916-026-05085-3'),
    42900724: ('Wang CY, Yao F, Zhang X, et al', 'Meta-analysis of 990 EBV genomes identifies EBER2 SNP7048 and its interaction with HLA-A*11:01 driving nasopharyngeal carcinoma risk', 'Proc Natl Acad Sci U S A', '2026;123(43):e2617057123', 'Wang', '2026', '10.1073/pnas.2617057123'),
    43008242: ('Chen YP, Ismaila N, Huang SH, et al', 'Treatment of Stage IB to III Nasopharyngeal Carcinoma: CSCO-ASCO Guideline Update', 'J Clin Oncol', '2026:101200JCO2602648 (online ahead of print)', 'Chen', '2026', '10.1200/JCO-26-02648'),
    43008736: ('Wen MY, Qin GJ, Wang GY, et al', 'Imaging-detected extranodal extension grading and T-category adjustment to refine the TNM-9 classification for nasopharyngeal carcinoma', 'Med', '2026:101357 (online ahead of print)', 'Wen', '2026', '10.1016/j.medj.2026.101357'),
    43036952: ('Yu S, Shen L, Huang Y', 'Global and Regional Epidemiology of Early-Onset Nasopharyngeal Carcinoma From 1990 to 2021', 'Otolaryngol Head Neck Surg', '2026 (online ahead of print)', 'Yu', '2026', '10.1002/ohn.70515'),
    43086751: ('Huang D, Xu H, Xie X, et al', 'Subdivision of metachronous metastatic nasopharyngeal carcinoma based on the framework of TNM-9: A recursive partitioning analysis of real-world data', 'BMC Cancer', '2026;26(1)', 'Huang', '2026', '10.1186/s12885-026-16889-0'),
    43223476: ('Qin GJ, Wen MY, Wang GY, et al', 'Risk stratification in stage N3 nasopharyngeal carcinoma based on the 9th edition of the AJCC/UICC staging system', 'Radiother Oncol', '2026;227:111916', 'Qin', '2026', '10.1016/j.radonc.2026.111916'),
    9552031: ('Al-Sarraf M, LeBlanc M, Giri PG, et al', 'Chemoradiotherapy versus radiotherapy in patients with advanced nasopharyngeal cancer: phase III randomized Intergroup study 0099', 'J Clin Oncol', '1998;16(4):1310-7', 'Al-Sarraf', '1998', '10.1200/JCO.1998.16.4.1310'),
}


def _links(p):
    c = CIT[p]
    return PL(c[1], c[4], c[5], pmid=p, doi=c[6] or None)


def C(p):
    """Full citation with links."""
    c = CIT[p]
    return f"{c[0]}. {c[1]}. {c[2]} {c[3]}. {_links(p)}."


def L(p, text):
    """One line of a grouped entry: first author, journal, year, links: result."""
    c = CIT[p]
    return f"{c[4]}, {c[2]} {c[5]} ({_links(p)}): {text}."


def P(p, label=None):
    """Short link to one paper."""
    c = CIT[p]
    return GR(label or f"{c[4]} {c[5]}", c[1], c[4], c[5], pmid=p)


def AB(p):
    return (f"PubMed abstract ({CIT[p][4]} {CIT[p][5]})", f"https://pubmed.ncbi.nlm.nih.gov/{p}/")


def FT(pmc, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/")


# ================================================================== OV: epidemiology

BURDEN = E("Global burden", "GLOBOCAN 2024 and 2022, and population-based studies", [
    "GLOBOCAN 2024 (IARC fact sheet): 119,750 new cases and 62,060 deaths a year worldwide; age-standardised rate 1.3 (incidence) and 0.62 (mortality) per 100,000. Share of new cases: Asia 81.0%, Africa 10.3%, Europe 4.0%, Latin America and Caribbean 2.3%, Northern America 2.1%. GLOBOCAN 2022 gave 120,434 new cases (as cited in the SEOM-TTCC guideline); the estimates are modelled anew each time, so small differences are not a trend.",
    "GLOBOCAN 2020 with projection: 133,354 cases and 80,008 deaths; China 46.8% of cases and 43.5% of deaths; rates in men about 3 times those in women; highest rates in South-Eastern Asia (7.7 per 100,000 men, 2.5 per 100,000 women). Demographic projection for 2040: 179,476 cases and 113,851 deaths. " + C(37728964),
    "Falling incidence: Hong Kong Cancer Registry 1991-2020, crude and age-standardised incidence fell in both sexes and all age groups, and is projected to go on falling to 2030. " + C(37587425),
    "Early onset (age 15-49, Global Burden of Disease 2021): average annual change 1990-2021 -0.32% for incidence (95% CI -0.39 to -0.26) and -2.12% for mortality (-2.16 to -2.08). " + C(43036952),
    "Low-incidence countries: Denmark 2000-2018, 394 patients, 0.5 (men) and 0.2 (women) per 100,000; 160 of 221 tested tumours (72%) EBV-positive; 5-year OS 56%; stage, smoking and histology, but not EBV status, were independently prognostic. " + C(39492804)
    + " Netherlands 1989-2018: total incidence stable, non-keratinising differentiated carcinoma rising by 3.8% a year (95% CI 2.2-5.5). " + C(38285234),
], read=[("IARC GLOBOCAN fact sheet, nasopharynx", "https://gco.iarc.who.int/media/globocan/factsheets/cancers/4-nasopharynx-fact-sheet.pdf"), FT("PMC13009139", "SEOM-TTCC guideline (GLOBOCAN 2022 figure)"), AB(37728964), AB(37587425), AB(43036952), AB(39492804), AB(38285234)], tags=["Registry data"])

SMOKE = E("Smoking", "individual-patient-data and aggregate meta-analyses; corrects 'no clear association' in the original text of this section", [
    "Individual-participant data, 6 prospective cohorts in endemic regions (Guangzhou, Taiwan, Hong Kong, Singapore), 334,935 men, 399 NPC events: ever vs never smokers HR 1.32 (95% CI 1.07-1.63, p=0.0088); 16 or more cigarettes a day HR 1.67 (1.29-2.16); start before age 16 HR 2.16 (1.33-3.50); dose-response trend p=0.0028. " + C(33787881),
    "Largest recent aggregate meta-analysis (40 studies, to May 2023): RR 1.61 for current, 1.28 for former and 1.62 for ever smokers; by histology 2.37 for squamous cell and 1.06 for undifferentiated NPC (confidence intervals not in the abstract). " + C(39440663),
    ("Other aggregate-data meta-analyses:", [
        L(28982817, "21 studies, 5,960 cases; current smokers 59% and ever smokers 56% higher risk; +15% per 10 pack-years; undifferentiated type OR 1.15 (95% CI 0.90-1.46)"),
        L(23785114, "32 studies, 10,274 cases; ever smokers 60% higher risk (95% CI 1.38-1.87)"),
        L(31759378, "smoking OR 1.89 (95% CI 1.49-2.38), alcohol OR 1.42 (1.23-1.65), salted fish OR 1.41 (1.13-1.75)"),
        L(37116129, "Indonesia, 7 studies, 764 participants; smoking OR 4.39 (95% CI 0.79-24.40), not significant"),
    ]),
    "Conclusion: smoking raises the risk of NPC with a dose-response relationship; the effect is strongest for keratinising/differentiated and weak or absent for undifferentiated carcinoma.",
], read=[AB(33787881), AB(39440663), AB(28982817), AB(23785114), AB(31759378), AB(37116129)], tags=["IPD " + META.lower(), META])

DIET = E("Alcohol, diet and occupation", "meta-analyses of observational studies", [
    ("Alcohol:", [
        L(31436869, "no significant association in cohort studies; case-control studies: ever vs never OR 1.10 (95% CI 1.01-1.19), 7 or more times a week OR 1.29 (1.05-1.53), less often OR 0.77 (0.60-0.94)"),
        L(24521891, "China, 14 studies, 6,559 cases: OR 1.12 (95% CI 0.98-1.26)"),
    ]),
    ("Salted fish, processed food, meat:", [
        L(35094122, "dose-response: salted fish RR 1.23 (95% CI 1.04-1.47) for low and 1.45 (1.19-1.76) for high intake; processed meat 1.33 (1.09-1.62) and 1.65 (1.35-2.02); processed vegetables 1.28 (1.05-1.55) and 1.45 (1.17-1.79)"),
        L(35571639, "29 case-control studies, 14,378 patients: highest vs lowest processed food intake OR 1.67 (95% CI 1.56-1.79)"),
        L(27367552, "15 studies: high intake of red meat RR 1.71 (95% CI 1.14-2.55), of processed meat RR 2.11 (1.31-3.42)"),
        "The large southern Chinese case-control study summarised in the 2021 epidemiology review found a diminished role of salted fish. " + C(33849968),
    ]),
    ("Fruit and vegetables (lower risk):", [
        L(25008797, "15 articles, 8,208 cases: vegetables RR 0.60 (95% CI 0.47-0.76), fruit RR 0.63 (0.56-0.70)"),
        L(31826376, "citrus fruit, 9 studies, 3,304 cases: OR 0.72 (95% CI 0.58-0.91)"),
    ]),
    ("Occupation and other conditions:", [
        L(31950991, "wood dust, 11 studies, highest vs lowest exposure: OR 2.18 (95% CI 1.62-2.93)"),
        L(30677637, "wood dust, 7 case-control studies: OR 1.5 (95% CI 1.09-2.07)"),
        L(20085478, "formaldehyde: not raised after excluding one plant with a cluster (cohort RR 0.72, 95% CI 0.40-1.28); smoking-adjusted case-control OR 1.10 (0.80-1.50); the 2021 epidemiology review calls the association unclear"),
        L(26908557, "chronic rhinosinusitis or allergic rhinitis, 5 studies: OR 2.35 (95% CI 2.00-2.76), low level of evidence"),
        L(29535542, "diabetes: OR 0.65 (95% CI 0.43-0.98); no effect on OS, HR 1.17 (0.94-1.46)"),
        L(34490093, "ABO blood group, 6 studies, 6,938 patients (China): group O had a lower incidence but worse 5-year OS"),
    ]),
    "All are observational and most are case-control studies, so recall bias and confounding remain.",
], read=[AB(x) for x in (31436869, 24521891, 35094122, 35571639, 27367552, 33849968, 25008797, 31826376, 31950991, 30677637, 20085478, 26908557, 29535542, 34490093)], tags=[META])

EBVGEN = E("EBV strains and inherited susceptibility", "genome-wide meta-analyses", [
    "EBV strain: meta-analysis of 990 EBV genomes (Singapore, Hong Kong, southern China). High-risk strains carrying the EBER2 variant SNP7048 accounted for about 68% of the attributable risk in South-East Asia; people carrying such a strain and lacking the protective HLA-A*11:01 allele had a 30.9-fold higher risk. " + C(42900724),
    "Southern China, 279 cases and 227 controls: a 4-bp deletion downstream of EBER2 was the strongest variant, part of one high-risk EBV lineage defined by 38 SNPs (EBER2 and BALF2 loci). " + C(38805547),
    ("Host genes:", [
        L(26545403, "meta-analysis of 4 genome-wide studies (2,152 cases) with replication (4,716 cases): CLPTM1L/TERT rs31489 OR 0.81; support for MECOM, TNFRSF19 and CDKN2A/B outside the HLA region"),
        L(27535842, "12 studies, 1,152 cases: HLA-DRB1*03 OR 1.55 (95% CI 1.30-1.86), *08, *09, *10 raise and *01, *11, *12 lower the risk"),
        L(11903375, "southern Chinese, 13 studies: HLA-A2, B14, B46 positively and A11, B13, B22 negatively associated"),
    ]),
    "Family history: systematic review of EBV-directed testing in relatives (10 cross-sectional studies, n=7,436; 3 cohorts, n=4,306): VCA-IgA positivity RR 2.79 (95% CI 1.37-5.68) vs people without a family history; NPC incidence 90.2-266 per 100,000 person-years; EBV-positive relatives had a 2.5 to 30.7-fold risk compared with EBV-negative relatives. " + C(35908365),
    "Risk scores: adding a polygenic risk score to EBV serology raised the positive predictive value of screening from 4.84% to 11.91% in the top 5%. " + C(35414057) + " A combined EBV and host genetic score raised it from 4.70% to 43.24% in the top quintile. " + C(34465768),
], read=[AB(x) for x in (42900724, 38805547, 26545403, 27535842, 11903375, 35908365, 35414057, 34465768)], tags=[META])

# ------------------------------------------------------------------ OV: screening

PRONPC = E("PRO-NPC-001 (Sihui and Zhongshan, China; NCT00941538)", "EBV serology (VCA-IgA plus EBNA1-IgA) screening vs no screening, residents aged 30-69", [
    "Cluster-randomised controlled trial, 16 towns (8 vs 8); 174,943 residents in screening and 186,263 in control towns, included 2008-2015, followed to the end of 2019. Endpoint: NPC-specific mortality. Medium-risk serology retested every year, high-risk serology referred for endoscopy with or without biopsy.",
    C(39353160) + " Interim analysis: " + C(31373615),
    ("Outcomes:", [
        "NPC mortality 30% lower in the screening towns: adjusted rate ratio 0.70 (95% CI 0.49-0.997, p=0.048); standardised NPC mortality 8.2 vs 12.5 (the abstract prints 'per 1,000 person-years', which does not fit the reported incidence; read it as per 100,000).",
        "Age 50 or over: rate ratio 0.56 (95% CI 0.37-0.85, p=0.007); under 50: 0.96 (0.64-1.46, p=0.856).",
        "Only 52,498 residents (30.0%) took the blood test, and 67.6% of those ever classified as high risk had endoscopy. NPC incidence and overall mortality were similar in the two groups.",
        "Interim analysis (Zhongshan site): early-stage share 79.0% in people screened, 45.9% in the screening towns, 20.6% in control towns; NPC mortality RR 0.82 (95% CI 0.37-1.79) by allocation and 0.22 (0.09-0.49) in actual participants (the latter open to selection bias).",
    ]),
    "Conclusion: the first randomised evidence that EBV-based screening lowers NPC mortality in an endemic region, despite an uptake of only 30%.",
], read=[AB(39353160), AB(31373615)], tags=["Cluster-randomised", ABS])

CHAN = E("Hong Kong plasma EBV DNA screening study (NCT02063399)", "plasma EBV DNA by PCR, repeated after about 4 weeks if positive, then endoscopy and MRI; asymptomatic men aged 40-62", [
    "Prospective single-arm study, 20,174 participants; compared with a historical cohort. " + C(28792880) + " Second round: " + C(38320164),
    ("First round:", [
        "1,112 (5.5%) had detectable EBV DNA, 309 (1.5%) on both samples; 34 NPC found. Sensitivity 97.1%, specificity 98.6%.",
        "Stage I-II 71% vs 20% in the historical cohort (p less than 0.001); 3-year progression-free survival (PFS) 97% vs 70%, HR 0.10 (95% CI 0.05-0.18).",
    ]),
    ("Second round (median 43 months later):", [
        "17,838 (88.6%) rescreened; 423 (2.37%) persistently positive; 24 NPC, 67% stage I-II; 3-year PFS 100% vs 78.8% in the historical cohort.",
        "Risk of cancer in round 2 by round 1 result: transiently positive RR 4.4 (95% CI 1.3-15.0), persistently positive RR 16.8 (5.7-49.6), compared with undetectable.",
    ]),
    "Fragment size, end motifs and methylation of EBV DNA in first-round samples (n=558 PCR-positive): people with aberrant patterns and a higher quantity had an 87.1-fold risk of NPC in round 2 compared with PCR-negative people. " + C(40054465),
    "Limits: men only, no randomised control, so lead-time and overdiagnosis bias cannot be excluded.",
], read=[AB(28792880), AB(38320164), AB(40054465), FT("PMC10086631")], tags=["Prospective, historical control"])

P85 = E("Anti-BNLF2b total antibody (P85-Ab)", "new serology marker vs the VCA-IgA/EBNA1-IgA pair (NCT04085900)", [
    "Prospective screening cohort in southern China, 24,852 people, 47 NPC (38 early stage). " + C(37646678),
    "P85-Ab vs two-antibody test: sensitivity 97.9% vs 72.3%, specificity 98.3% vs 97.0%, positive predictive value 10.0% vs 4.3%. Both tests positive: predictive value 44.6% (95% CI 33.8-55.9), sensitivity 70.2% (56.0-81.4).",
    "Independent validation, Taiwan, 892 patients and 1,804 controls: sensitivity 92.5% (95% CI 90.7-94.3), specificity 98.7% (98.2-99.2); early-stage sensitivity 93% vs 87% for the two-antibody score and for the EBV DNA algorithm. Numbers needed to screen at an incidence of 20-100 per 100,000: 5,405 to 1,081. " + C(42166171),
    "Hospital cohort, Hunan, 350 patients with suspected NPC (74 confirmed): sensitivity 83.78%, specificity 95.65%. " + C(40398958),
], read=[AB(37646678), AB(42166171), AB(40398958)], tags=["Prospective diagnostic study"])

TRIAGE = E("Which test, and how to work up a positive result", "comparisons and triage studies", [
    "EBV antibody score vs plasma EBV DNA with sequencing, Taiwan, 819 patients and 1,768 controls: sensitivity 88.4% vs 93.2% (p=0.00013), specificity 94.9% vs 98.1%; for early-stage NPC 87.1% vs 87.0%. " + C(37478397),
    "MRI vs endoscopy in 814 EBV-seropositive people followed for 5 years (32 NPC): sensitivity 93.8% vs 65.6% (p=0.007), specificity 84.0% vs 92.8%; early-stage detection 20.9 vs 12.3 per 1,000. " + C(41548058),
    "Short contrast-free MRI in 354 EBV-DNA-positive people (18 NPC): sensitivity 88.9%, specificity 91.1%; endoscopy 77.8% and 92.3%; MRI found NPC in 3 endoscopy-negative and 2 biopsy-negative patients. " + C(38171488),
    "EBV C-promoter methylation in a nasopharyngeal swab as triage after positive serology, two population cohorts (55,682 people): sensitivity 91.7% (22/24) and 100% (15/15), specificity 91.7% and 96.1%, 85.3% and 91.9% fewer referrals. " + C(42020409),
    "Caution: 78 of 518 patients (15.1%) with non-metastatic NPC in Hong Kong had negative plasma EBV DNA (0-20 copies/ml), mostly low-volume disease. " + C(31527689),
    ("Meta-analyses of serology and EBV DNA for diagnosis:", [
        L(39244576, "70 articles, 11,863 patients, 34,995 controls: EBNA1-IgA + VCA-IgA sensitivity 0.928 (95% CI 0.898-0.950); adding Zta-IgA 0.962 (0.909-0.985)"),
        L(36241564, "21 studies, 4,753 patients: VCA-IgA + EBNA1-IgA sensitivity 0.93, specificity 0.88; VCA-IgA + EA-IgA + Rta-IgG 0.94 and 0.95"),
        L(33691680, "47 studies, 8,382 patients: EBV DNA sensitivity 0.76 (95% CI 0.73-0.77), specificity 0.96 (0.95-0.97); VCA-IgA 0.85 and 0.89; EBNA1-IgA 0.86 and 0.87"),
        "Older pooled analyses on the same question (VCA-IgA, Zta, EBV DNA; 2010-2016): " + ", ".join(P(x) for x in (27468579, 24879626, 24737587, 24353651, 22938423, 21410354, 20529563)) + ".",
    ]),
], read=[AB(x) for x in (37478397, 41548058, 38171488, 42020409, 31527689, 39244576, 36241564, 33691680)], tags=["Prospective cohorts", META])

G_SCREEN = G("after:Epidemiology", "Guideline: Nasopharyngeal cancer screening, international expert meeting (JNCI) 2023", [
    ("Who, high-incidence regions:", "One or two rounds of EBV-based screening of adults aged 30-69 in high-risk regions such as southern China, either men only or both sexes; a second round 5 years after the first was judged cost-effective." + refs(P(37646678, "Li 2023"), P(28792880, "Chan 2017"), P(31373615, "Ji 2019")), "consensus, no grades"),
    ("Who, intermediate-incidence regions:", "The same for people with a family history of NPC (e.g. South-East Asia). Not recommended in low-incidence regions.", ""),
    ("Test:", "Serum VCA-IgA/EBNA1-IgA score (referral threshold 0.98) or plasma EBV DNA by PCR; sequencing of PCR-positive samples may be added to raise specificity. Other assays only after formal bridging studies.", ""),
    ("Work-up:", "Endoscopy with targeted biopsy (no random biopsies) and, ideally, MRI.", ""),
    ("Test positive, no cancer found:", "Every 6 months in the first year and one full reassessment in the second year (endoscopy, EBV test, MRI if still positive and not done before); stop if all are negative.", ""),
], "Summarised in our own words from " + C(36723440) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10086631/", "PMC full text") + ". The mortality result of the cluster-randomised trial (2025) came after this text.")

G_HK = G("after:Epidemiology", "Guideline: Hong Kong Cancer Expert Working Group, NPC screening, June 2025", [
    ("Average risk:", "Evidence judged insufficient to recommend a population programme with EBV serology or EBV DNA.", ""),
    ("Increased risk:", "Middle-aged adults with a first-degree relative with NPC: decide on EBV serology or EBV DNA testing together with their doctor.", ""),
], "Centre for Health Protection, Hong Kong: Recommendations on prevention and screening for nasopharyngeal cancer, for health professionals, June 2025. Read at: " + a("https://www.chp.gov.hk/files/pdf/npc_hp_version_hp.pdf", "chp.gov.hk (PDF)") + ".")

# ================================================================== OV: clinical presentation -> diagnosis and imaging

MRIDX = E("Detecting the primary: MRI and endoscopy", "meta-analyses", [
    "MRI for suspected NPC (9 studies, 1,736 patients, 337 NPC): sensitivity 98.1% (95% CI 95.2-99.3), specificity 91.7% (88.3-94.2), negative likelihood ratio 0.02 (0.01-0.05). " + C(35499636),
    ("Narrow-band imaging vs white-light endoscopy:", [
        L(30026934, "5 studies, 2,480 patients: sensitivity 0.90 (95% CI 0.73-0.97) vs 0.77 (0.58-0.89), specificity 0.95 vs 0.91; no significant difference (p=0.14 for the curves)"),
        L(29611462, "10 studies, 1,337 lesions: sensitivity 0.83 (95% CI 0.80-0.86) vs 0.79 (0.75-0.83), specificity 0.91 vs 0.87"),
    ]),
    "Conclusion: a normal MRI makes NPC very unlikely; narrow-band imaging adds little to white-light endoscopy.",
], read=[AB(35499636), AB(30026934), AB(29611462)], tags=[META])

PETST = E("Staging: PET-CT, MRI and conventional work-up", "meta-analyses and large series", [
    "Distant metastases, PET-CT vs conventional work-up (pooled 1,774 patients; 1,029 compared head to head): sensitivity 83.7% vs 40.1% (p less than 0.001), specificity 97.7% vs 97.8% (p=0.892); the gain is mainly in bone, liver metastases remain a weak point. " + C(28607599),
    ("Other meta-analyses:", [
        L(28938677, "bone metastases, 6 studies, 1,238 patients: PET sensitivity 0.81 (95% CI 0.70-0.98) vs bone scintigraphy 0.39 (0.26-0.54)"),
        L(39478819, "nodes, 9 articles, 916 patients: PET-CT sensitivity 0.94 (95% CI 0.85-0.99), PET-MRI 1.00 (0.94-1.00), p=0.20"),
        L(25435845, "15 studies, 851 patients: PET-CT sensitivity 0.77 for T, 0.84 for N, 0.87 for M; specificity 0.90 for N, 0.98 for M"),
        L(25348201, "20 studies: N and M staging, sensitivity 0.89 (95% CI 0.86-0.91), specificity 0.96 (0.95-0.96)"),
        L(23083522, "8 studies, M staging: sensitivity 0.83 (95% CI 0.77-0.88), specificity 0.97 (0.95-0.98)"),
        L(27904660, "23 studies: MRI best for T (sensitivity 0.95), PET-CT best for M (0.82; MRI 0.53)"),
    ]),
    "Biopsy-verified nodes, PET-CT vs MRI (694 nodes, 649 patients, retrospective): sensitivity 96.0% vs 92.6% (p=0.001), specificity 64.0% vs 59.0% (p=0.317). " + C(41827264),
    "Node-RADS score of 4 or more on MRI, 335 nodes with cytology: sensitivity 96.0%, specificity 98.9%; it found 43 of 49 metastatic nodes missed by size criteria. " + C(42268307),
    "Who can skip bone imaging: in 6,652 patients a low-risk group of 46.3% had synchronous bone metastases in 0.71%. " + C(36976818),
    "FAPI PET-CT, prospective head-to-head with FDG: in 65 patients accuracy 100% vs 84% in new (p=0.06) and 94% vs 85% in recurrent disease (p=0.25) " + C(41718535) + "; in 28 patients more nodes (92% vs 80%) but fewer distant lesions found (5 of 7 vs 7 of 7). " + C(36568172),
], read=[AB(x) for x in (28607599, 28938677, 39478819, 25435845, 25348201, 23083522, 27904660, 41827264, 42268307, 36976818, 41718535, 36568172)], tags=[META])

# ================================================================== OV: pathology

WHO5 = HTML("after:Pathology", "<h4>WHO classification, 5th edition (2022), and viral status</h4>"
    "<p>The 5th edition describes three subtypes by name; the numbers I-III of the original text correspond as follows.</p>"
    "<table><tr><th>WHO 5th edition</th><th>Older name</th><th>Viral association</th></tr>"
    "<tr><td>Non-keratinising squamous cell carcinoma (undifferentiated or differentiated)</td><td>WHO III (undifferentiated), WHO II (differentiated)</td><td>EBV in most cases</td></tr>"
    "<tr><td>Keratinising squamous cell carcinoma</td><td>WHO I</td><td>EBV variable; related to smoking; under 25% of cases worldwide, about 2-5% in endemic areas</td></tr>"
    "<tr><td>Basaloid squamous cell carcinoma</td><td>-</td><td>EBV variable; rare, aggressive course</td></tr></table>"
    "<p>In situ hybridisation for EBV-encoded RNA (EBER) on the biopsy is recommended.</p>"
    "<p class=\"src\">Sources: Badoual C. Update from the 5th edition of the World Health Organization classification of head and neck tumors: oropharynx and nasopharynx. Head Neck Pathol 2022;16:19-30. "
    + a("https://doi.org/10.1007/s12105-022-01449-2", "doi:10.1007/s12105-022-01449-2") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9019010/", "PMC full text")
    + "; percentages from the SEOM-TTCC guideline 2025, " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13009139/", "PMC full text") + ". The WHO book itself is behind a login and was not read.</p>")

HPV = E("HPV-associated NPC", "meta-analyses and a North American series", [
    "Prevalence (46 studies, 6,314 patients): 18% worldwide (95% CI 14-23), 25% in North America (17-36), 13% in Asia (8-22); HPV 16 in 44% and HPV 18 in 33% of HPV-positive tumours. " + C(39383626),
    "By histology: HPV DNA in 34.4% of WHO type I and 18.4% of type II/III; type I was mostly negative for both viruses (56.4%) or HPV-positive/EBV-negative (21.5%), type II/III mostly EBV-positive/HPV-negative (87.5%). " + C(33202328),
    "Prognosis (7 studies, 2,646 patients): HPV or p16 positivity not associated with OS, HR 0.77 (95% CI 0.55-1.09, p=0.14). " + C(30029797),
    "p16 (28 studies, 2,612 patients): loss of p16 linked with higher stage but not with survival. " + C(30882625),
    "One North American centre, 78 patients: 3-year OS 89.9% (EBV-positive), 69.8% (HPV-positive), 52.5% (negative for both), p=0.006, not significant after adjustment for performance status, age and stage; no co-infection. " + C(35040516),
    "EBV in African series (meta-analysis): 66.0% of NPC, 80.4% (95% CI 67.0-93.3) when tested by EBER. " + C(42426668),
    "Unlike in the oropharynx, HPV status does not change the staging or treatment of NPC in the guidelines read for this page.",
], read=[AB(x) for x in (39383626, 33202328, 30029797, 30882625, 35040516, 42426668)], tags=[META])

# ================================================================== OV: spread

LOCAL = E("Local spread on MRI", "large series", [
    "943 patients: spread is stepwise from sites next to the nasopharynx to distant ones; sites at medium risk were involved in up to 55.2% when the adjacent high-risk site was involved and mostly in under 10% when it was not; bilateral invasion of paired sites under 10%, except the prevertebral muscles (13.1%). The foramen ovale was the commonest single route to the cavernous sinus (26.4%). " + C(19251378),
    "2,366 patients: the same stepwise pattern; skip nodal metastases 1.2%. " + C(22854064),
    "176 unilateral tumours: no invasion of the contralateral parapharyngeal space or skull base foramina, no discontinuous spread. " + C(35279160),
    "Note: the original text names the foramen lacerum as the route to the cavernous sinus; on MRI the foramen ovale was the most frequent one.",
], read=[AB(19251378), AB(22854064), AB(35279160)], tags=[RETRO])

NODES = E("Nodal spread by level", "meta-analysis and large MRI series", [
    "Meta-analysis (13 studies, 2,920 patients staged by MRI): nodes in 85%; retropharyngeal 69%, level II 70%, III 45%, V 27%, IV 11%, supraclavicular 3%, IB 3%, parotid 1%, IA and VI 0%; skip metastases 0.5-7.9%. " + C(22433671),
    "3,100 patients, 2013 neck level definitions: nodes in 86.4%. Of node-positive patients: IIb 87.4%, VIIa (retropharyngeal) 75.1%, IIa 67.1%, III 44.2%, Va/b 37.1%, IVa 13.1%, VIIb 6.6%, Ib 4.3%, VIII (parotid) 2.0%. In 25.9% of patients with level II nodes these reached above the caudal edge of C1. " + C(25748143),
    "870 patients (2019): nodes in 94.5%; first station (VIIa, II) 94.3%, second (III, Va) 61.1%, third (IV, Vb, Vc) 22.9%; skipping between stations 0.5%. " + C(38156901),
    "Parotid nodes, 10,126 patients: 0.4%, with outcome like N3 disease (3-year disease-free survival 70.0% vs 71.1%). " + C(31345383),
    "For target volumes see " + wiki("Head_&_Neck/Nasopharynx/Early_Stage", "Early Stage") + " and " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Advanced Stage") + ".",
], read=[AB(22433671), AB(25748143), AB(38156901), AB(31345383)], tags=[META, RETRO])

RLN = E("Retropharyngeal nodes in the MRI and IMRT era", "update of the CT-based series in the original text", [
    "Question settled: retropharyngeal nodes up to 6 cm, on one or both sides, are N1 in the 7th edition, the 8th edition and version 9 of the TNM (see " + wiki("Head_&_Neck/Nasopharynx/Staging", "Staging") + ").",
    "924 patients, MRI: involved in 73.5%; independent factor for distant metastasis (p=0.040); N0 with retropharyngeal nodes behaved like N1; no difference between one and both sides. " + C(18459174),
    "749 patients, all IMRT: involved in 64.2%; 5-year disease-free survival 70.6% vs 85.4% and distant metastasis-free survival (DMFS) 79.2% vs 90.1% with vs without (both p less than 0.001); necrotic nodes did worse. " + C(25302611),
    "1,225 patients: unilateral in 38.7%, bilateral in 27.5%; within N1, bilateral vs unilateral involvement gave 5-year OS 82.6% vs 89.4% (p=0.016) and DMFS 82.9% vs 91.5% (p=0.004); the authors propose N2 for bilateral disease, which version 9 did not adopt. " + C(31195216),
    "Risk score of retropharyngeal features (several nodes, size, advanced extranodal extension, necrosis), 1,507 patients (1,035 and 472): involved in 68.3%; high score OS HR 2.22 (95% CI 1.56-3.15), distant metastasis HR 2.71 (1.88-3.91). " + C(41421245),
], read=[AB(18459174), AB(25302611), AB(31195216), AB(41421245)], tags=[RETRO])

MRLN = E("Medial retropharyngeal group", "how often it is involved", [
    ("Series:", [
        L(25748143, "3,100 patients: 6 patients, 0.3% of those with level VII nodes"),
        L(37736546, "549 patients, MRI with diffusion: 14 patients; found between C1 and the upper third of C3"),
        L(42435818, "Germany, non-endemic, 305 patients, 9 centres, central review: 9 patients (2.95%); one recurrence in this region, in a patient who had been irradiated there"),
    ]),
    "The randomised trial of sparing this region is on the " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Advanced Stage") + " page.",
], read=[AB(25748143), AB(37736546), AB(42435818)], tags=[RETRO])

# ================================================================== OV: response, prognosis, follow-up

FAIL = E("Pattern of failure with IMRT", "replaces 'high incidence of local failure' in the original text of this section, which dates from the 2D era", [
    "One series, 1,554 patients treated 2005-2019: cumulative incidence of recurrence or death 14.3% at 3, 16.2% at 5 and 18.7% at 10 years; most within 2-3 years; distant failure follows the N category, local failure is mainly a problem of T4. " + C(40575840),
    "Guangxi, 3 centres, 645 patients treated 2009-2012: 5-year local recurrence 9.0%, distant metastasis 17.2%; 93.3% of recurrences in field, 81.7% within 3 years. " + C(35223448),
    "Denmark (low incidence), 331 patients 2000-2018: 5-year locoregional failure 16.9%, distant 14.2%; distant failure by stage I/II/III/IVA 0%, 4.2%, 21.1%, 19.4%; no difference by EBV status (any failure 29.7% vs 32.0%). " + C(42746852),
], read=[AB(40575840), AB(35223448), AB(42746852)], tags=[RETRO])

EBVPROG = E("Plasma EBV DNA as a prognostic factor", "meta-analyses and large cohorts", [
    "Meta-analysis (22 studies, 8,128 patients), high vs low: before treatment OS HR 2.70 (95% CI 2.06-3.54), DMFS HR 3.49 (2.35-5.17); mid-treatment OS HR 3.02 (1.54-5.29); after treatment OS HR 4.86 (3.30-7.17), PFS HR 6.29 (3.41-11.60). The level after treatment matters most. " + C(31659449),
    ("Other meta-analyses, OS HR (95% CI):", [
        L(31199710, "40 studies, 27,235 patients: before (cut-off 2,000 copies/ml) 2.47 (2.10-2.89), during 2.67 (1.50-4.75), after 5.25 (3.58-7.71)"),
        L(35145598, "26 studies, 9,966 patients: before 2.09 (1.74-2.51), after 4.52 (2.44-8.36)"),
        L(27749596, "23 studies, 10,732 patients: before 2.78 (2.19-3.55), after 5.43 (2.72-10.82)"),
        L(28218577, "16 studies, 7,698 patients: before 3.005 (2.245-4.022)"),
        L(25997061, "14 studies, 7,836 patients: before 2.81, during 3.29, after 4.26 (no intervals in the abstract)"),
    ]),
    "Combined with stage (Hong Kong, 745 patients; validated in 340 and 837): EBV DNA after radiotherapy (0, 1-49, 50-499, 500 or more copies/ml) plus TNM stage gave 5-year OS of 89.4%, 78.5% and 37.2% in low, intermediate and high-risk groups; c-index 0.712 vs 0.604 for stage alone. " + C(32217076),
    "Timing: 3,269 patients, 7.0% still detectable at the end of therapy; it cleared within 3 months in 72.4% of those retested, but their 3-year disease-free survival stayed worse (55.1% vs 89.8%). " + C(30485420) + " In 110 patients tested twice, the value at 8-12 weeks predicted relapse better than that at 0-2 weeks (AUC 0.817 vs 0.654). " + C(38056062),
    "Blind spot: in 769 patients PCR at 6-8 weeks had a sensitivity of 42.3% for later local and 85.3% for distant recurrence; sequencing of EBV DNA raised this to 88.5% and 97.1%. " + C(35491007),
    "Trials that use EBV DNA to change treatment are on the " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Advanced Stage") + " page.",
], read=[AB(x) for x in (31659449, 31199710, 35145598, 27749596, 28218577, 25997061, 32217076, 30485420, 38056062, 35491007)], tags=[META])

NODALPROG = E("Extranodal extension and nodal necrosis on imaging", "meta-analyses", [
    "Radiological extranodal extension (9 studies, 7,532 patients): unambiguous advanced extension OS HR 2.62 (95% CI 2.12-3.25), DMFS HR 3.14 (1.85-5.33); any (ungraded) extension OS HR 1.85 (1.04-3.27), DMFS HR 2.07 (1.36-3.13). " + C(34507205),
    "Adding advanced extension to N3 in 750 patients raised the c-index for 5-year disease-free survival from 0.69 to 0.72 and the sensitivity of N3 for recurrence from 22.4% to 47.1%; confirmed in 179 external patients. " + C(38101457),
    "Cervical nodal necrosis (6 studies pooled, 4,359 patients), adjusted: DMFS HR 1.34 (95% CI 1.17-1.54), OS HR 1.61 (1.27-2.04). " + C(35596198),
    "Advanced extranodal extension became an N3 criterion in version 9 of the TNM; necrosis did not.",
], read=[AB(34507205), AB(38101457), AB(35596198)], tags=[META])

OTHERPROG = E("Other prognostic markers", "aggregate-data meta-analyses, one line each (HR for OS, high vs low, unless stated)", [
    ("Blood and general condition:", [
        L(42870785, "neutrophil-to-lymphocyte ratio (NLR), 30 cohorts, 11,671 patients, adjusted: 2.16 (95% CI 1.76-2.66); certainty very low (GRADE), not ready for routine use"),
        L(31258763, "23 studies, 23,417 patients: NLR 1.46 (1.30-1.63), platelet-to-lymphocyte ratio 1.62 (1.32-1.98), lymphocyte-to-monocyte ratio 0.50 (0.43-0.58)"),
        L(42482762, "9 studies, 2,986 patients: inflammation markers together 1.86 (1.42-2.43)"),
        L(36403072, "systemic immune-inflammation index, 6 studies, 2,169 patients: 1.69 (1.36-2.09)"),
        L(36816962, "same index, 9 studies: 1.78 (1.44-2.20)"),
        L(31567957, "platelet-to-lymphocyte ratio, 8 studies, 3,033 patients: 1.77 (1.46-2.15)"),
        L(35050540, "low lymphocyte-to-monocyte ratio, 7 studies, 3,773 patients: 1.94 (1.71-2.20)"),
        L(29226643, "lactate dehydrogenase, 18 studies, 13,789 patients: 1.86 (1.66-2.08)"),
        L(27583859, "lactate dehydrogenase, 16 studies, 14,803 patients: 1.79 (1.47-2.12)"),
        L(30352836, "C-reactive protein/albumin ratio, 5 studies, 5,533 patients: 1.51 (1.30-1.75)"),
        L(29137033, "C-reactive protein, 5 studies, 5,215 patients: 1.84 (1.57-2.17)"),
        L(32919361, "low prognostic nutritional index, 10 studies, 4,511 patients: 1.89 (1.59-2.25)"),
        L(31573757, "low albumin, 10 studies, 7,339 patients: 1.32 (1.17-1.48)"),
        L(35658769, "body mass index: underweight 1.54 (1.25-1.90), overweight 0.63 (0.48-0.83), vs normal"),
        L(40644429, "sarcopenia, 8 studies, 5,458 patients: 1.88 (1.47-2.40)"),
        L(34193149, "9 studies, 5,729 patients: EA-IgA 1.63 (1.07-2.48), D-dimer 1.75 (1.24-2.47), VCA-IgA 1.24 (0.95-1.60)"),
    ]),
    ("Imaging:", [
        L(27980228, "FDG PET, 15 studies, 1,938 patients: SUVmax 2.07 (1.54-2.79), metabolic tumour volume 3.86 (1.85-8.06), total lesion glycolysis 2.60 (1.55-4.34)"),
        L(28906411, "FDG PET, 10 studies, 941 patients: SUVmax 2.50 (1.65-3.78), volume 3.30 (1.92-5.69)"),
        L(28445287, "FDG PET, 14 studies, 1,134 patients: SUVmax of the primary 2.19 (1.47-3.27); nodal values not prognostic"),
        L(34556743, "low pretreatment ADC on diffusion MRI: 1.42 (1.09-1.85)"),
        L(39213210, "radiomics, 13 papers pooled: overall AUC 0.8265"),
    ]),
    ("Tumour tissue:", [
        L(34027599, "high tumour-infiltrating lymphocytes, 19 studies, 3,708 patients: 0.46 (0.38-0.57)"),
        L(31139018, "PD-L1, 15 studies, 1,836 patients: 1.34 (0.93-1.93), not significant"),
        L(31709181, "PD-L1, 11 studies, 1,315 patients: 1.48 (1.00-2.18)"),
        L(32112431, "PD-L1, 11 studies, 1,356 patients: 1.10 (0.79-1.55), not significant"),
        L(33393626, "Ki-67, 13 studies, 1,314 patients: 2.70 (1.97-3.71)"),
        L(33014147, "Ki-67: 2.86 (1.91-4.27)"),
        L(34490092, "EGFR, 20 studies, 1,545 patients: 1.70 (1.24-3.15)"),
        L(35060503, "EGFR: 1.71 (1.21-2.41); phosphorylated EGFR 1.01 (0.88-1.15)"),
        L(22039283, "LMP1, 12 articles, 718 patients: odds ratio for metastasis 2.27 (1.10-4.69)"),
    ]),
    "Systematic review for the UICC (108 studies, 2013-2019): strong evidence for EBV DNA, primary and nodal tumour volume, NLR, lactate dehydrogenase, C-reactive protein/albumin ratio, platelet count, SUVmax and total lesion glycolysis. " + C(34540670),
    "None of these markers is part of version 9 of the TNM. Each figure was read in the PubMed abstract linked in its line.",
], read=[AB(34540670)], tags=[META, ABS])

RECUR = E("Finding residual or recurrent disease", "meta-analyses of PET, MRI and EBV DNA", [
    "FDG PET vs MRI, head to head, primary site (5 studies, 1,908 patients): sensitivity 93.3% (95% CI 91.3-94.9) vs 80.1% (77.2-82.8), specificity 93.8% vs 91.8%; areas under the curve not significantly different (p=0.23). " + C(39272869),
    ("Other meta-analyses:", [
        L(30578604, "44 studies, 3,369 patients: PET-CT sensitivity 0.92, specificity 0.89; MRI 0.83 and 0.78"),
        L(26541775, "23 studies, 1,253 patients: PET sensitivity 0.93 (95% CI 0.91-0.95), specificity 0.87 (0.84-0.89)"),
        L(26547126, "17 studies: specificity PET-CT 93% vs MRI 76% (p=0.033)"),
    ]),
    "EBV DNA for recurrent or metastatic disease (25 studies, 2,496 patients): sensitivity 0.858 (95% CI 0.801-0.901), specificity 0.890 (0.866-0.909). " + C(31484795),
    "EBV DNA surveillance in practice (one centre, 393 patients, 1,746 tests, harmonised assay): negative predictive value 97.6-99.3% over the following year; within 3 months of a positive test, recurrence in 71.4-100% at 500 copies/ml or more, but 16.9-23.1% below that. " + C(40179820),
    "PET-CT in 103 patients in remission with a first rise in EBV DNA: recurrence or metastasis confirmed in 97; sensitivity 100%, specificity 50% per patient. " + C(39838879),
    "Cost-effectiveness model: imaging only when EBV DNA is raised gave similar survival to routine imaging with about a quarter of the scans per recurrence found; clinical follow-up alone was adequate for stage I. " + C(34433440),
    "749 patients followed for a median 100.8 months: following the NCCN 2018, NCCN 2015 or ESMO 2012 schedules strictly would have found 11.3%, 31.5% and 27.4% of the recurrences. " + C(32117766),
    "Evidence review of surveillance tools (24 studies): endoscopy for the mucosa, MRI and PET for deep and distant sites, EBV DNA as an adjunct. " + C(36159905),
], read=[AB(x) for x in (39272869, 30578604, 26541775, 26547126, 31484795, 40179820, 39838879, 34433440, 32117766, 36159905)], tags=[META])

G_EBV = G("after:Response_to_treatment", "Consensus: Plasma EBV DNA, 33 experts for 51 societies (Lancet Oncology) 2022", [
    ("Use in routine care:", "Measure before treatment, during and after radical treatment, in follow-up for early detection of relapse, and to monitor salvage treatment of recurrent or metastatic disease." + refs(P(34153713, "Lee 2021, systematic review")), "strong agreement (80% or more)"),
    ("As the only screening or diagnostic test:", "Rejected, even combined with VCA-IgA and even when resources are scarce: endoscopy, biopsy and imaging stay necessary.", "strong disagreement"),
    ("Confirming remission without imaging or endoscopy:", "Rejected (91% disagreed).", "strong disagreement"),
    ("Surveillance when resources are severely limited:", "EBV DNA plus imaging may stand in for routine endoscopy (70% agreed); EBV DNA alone may not (82% disagreed).", "agreement / strong disagreement"),
    ("Suspected recurrence:", "A rising titre alone is not enough for the diagnosis: tissue and imaging are needed (94%).", "strong disagreement with EBV DNA alone"),
], "Summarised in our own words from " + C(36455583) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9704820/", "PMC full text") + ". The 2021 systematic review (81 articles) stresses that assays still need harmonising. " + C(34153713))

# ================================================================== OV: treatment guidelines

JCO26 = "https://ascopubs.org/doi/10.1200/JCO-26-02648"
G_ASCO26 = G("after:Treatment_Overview", "Guideline: CSCO-ASCO, stage IB-III (version 9 stages), 2026 update", [
    ("Radiotherapy:", "Image-guided IMRT with targets drawn on MRI is the core of treatment. After induction chemotherapy, targets adapted to the response may be used in selected patients, and elective nodal irradiation may be reduced in suitable patients.", "graded text not readable"),
    ("Sequence:", "Chemotherapy timing chosen by stage and biological risk, around cisplatin-based concurrent chemoradiotherapy.", ""),
    ("Induction:", "Gemcitabine-cisplatin (GP) or docetaxel-cisplatin-fluorouracil (TPF) preferred.", ""),
    ("Adjuvant:", "Selected options, including metronomic capecitabine when the risk left after chemoradiotherapy is higher.", ""),
    ("PD-1 inhibitors:", "No recommendation for or against routine addition to induction and concurrent chemoradiotherapy: trials show better disease control but OS is immature; decide individually.", ""),
], "Summarised in our own words from the abstract only: " + C(43008242) + " The full text with doses, volumes and grades could not be opened. It replaces the 2021 version and uses the version 9 stages. The trials behind it are on the " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Advanced Stage") + " and " + wiki("Head_&_Neck/Nasopharynx/Early_Stage", "Early Stage") + " pages.")

G_ASCO21 = G("after:Treatment_Overview", "Guideline: CSCO-ASCO, stage II-IVA (8th edition), 2021", [
    ("Radiotherapy, technique:", "IMRT with daily image guidance for everyone, with transfer if it is not available.", "evidence high; strong"),
    ("Radiotherapy, dose:", "70 Gy in 33-35 fractions of 2.0-2.12 Gy over 7 weeks", "evidence high; strong"),
    ("Radiotherapy, boost:", "Sequential or simultaneous integrated boost.", "evidence intermediate; moderate"),
    ("Radiotherapy, volumes:", "Gross tumour drawn with MRI-CT fusion; after induction chemotherapy the pre-induction scan is fused with the new planning CT. Elective neck on both sides from the retropharyngeal nodes to levels IV-V, following international consensus; IB and lower neck may be left out under conditions.", "consensus, intermediate; strong (MRI-CT fusion), moderate (others)"),
    ("T2N0:", "Chemotherapy not routine; may be offered with adverse features." + refs(P(22056739, "Chen QY 2011")), "evidence intermediate; moderate"),
    ("T1-2N1:", "Concurrent chemotherapy may be offered, above all for T2N1." + refs(P(22056739, "Chen QY 2011")), "evidence intermediate; moderate"),
    ("T3N0:", "Concurrent chemoradiotherapy; adjuvant or induction chemotherapy may be added.", "evidence intermediate; moderate"),
    ("Stage III-IVA except T3N0, induction:", "Induction chemotherapy plus concurrent chemoradiotherapy; GP, TPF, PF, PX or TP every 3 weeks for 3 (at least 2) cycles, and radiotherapy 21-28 days after day 1 of the last cycle." + refs(P(31150573, "Zhang Y 2019 (GP)")), "evidence high; strong (sequence)"),
    ("Stage III-IVA except T3N0, adjuvant:", "If no induction was given: concurrent plus adjuvant chemotherapy (cisplatin-fluorouracil, 3 cycles)." + refs(P(9552031, "Al-Sarraf 1998")), "evidence intermediate; moderate"),
    ("Concurrent cisplatin:", "40 mg/m2 weekly or 100 mg/m2 (at least 80) every 3 weeks", "evidence high; strong"),
    ("Cumulative dose:", "Aim for 200 mg/m2 or more in total.", "consensus, intermediate; moderate"),
    ("Cisplatin contraindicated:", "Nedaplatin 100 mg/m2 every 3 weeks; otherwise carboplatin AUC 5-6 or oxaliplatin 70 mg/m2 weekly.", "evidence intermediate; strong"),
], "Summarised in our own words. " + C(33405943) + " Superseded by the 2026 update, kept because its doses and grades are readable. Read at: " + a("https://www.guidelinecentral.com/guideline/328470/", "Guideline Central summary") + " (grading codes such as EBBHS written out here).")

G_ESMO = G("after:Treatment_Overview", "Guideline: ESMO-EURACAN 2021 with 2023 update", [
    ("Diagnosis and staging:", "Endoscopic biopsy of the primary, avoiding neck biopsy or dissection; EBV on the biopsy; MRI for T and N; FDG PET at least in locally advanced disease; plasma EBV DNA has prognostic value.", "II, A (biopsy); III, B (others)"),
    ("Radiotherapy, technique:", "IMRT is the mainstay.", "II, A"),
    ("Radiotherapy, dose and volumes:", "About 70 Gy to visible disease and 50-60 Gy to sites at risk, generally including both sides of the neck.", "no grade printed"),
    ("Stage I-II:", "Radiotherapy alone; for stage II this holds only when IMRT is used.", "II, B"),
    ("Stage III-IVA:", "Concurrent chemoradiotherapy with cisplatin 100 mg/m2 every 3 weeks", "I, A"),
    ("Concurrent alternatives:", "Weekly cisplatin 40 mg/m2 (II, A); cumulative dose above 200 mg/m2 (IV, B); nedaplatin (II, B); carboplatin, conflicting evidence (II, C).", "as given"),
    ("Induction:", "Cisplatin-gemcitabine before chemoradiotherapy." + refs(P(31150573, "Zhang Y 2019")), "I, A"),
    ("Adjuvant (2023 update):", "Metronomic or standard-dose capecitabine after chemoradiotherapy may be considered in high-risk locoregionally advanced disease." + refs(P(34111416, "Chen YP 2021"), P(36227615, "Miao 2022")), "II, B"),
    ("Local recurrence:", "Small recurrences are potentially curable by surgery, brachytherapy, stereotactic RT or IMRT (III, A); resectable rT1-3 may do better with endoscopic surgery than with IMRT (IV, B); neck dissection for nodal recurrence (III, A).", "as given"),
    ("Metastatic at diagnosis:", "Add locoregional radiotherapy to systemic treatment." + refs(P(32701129, "You 2020")), "II, A"),
    ("Metastatic, first line:", "Cisplatin-gemcitabine (I, A); 2023 update: add immunotherapy and continue it as maintenance (II, A)." + refs(P(27567279, "Zhang L 2016"), P(34174189, "CAPTAIN-1st 2021"), P(34341578, "JUPITER-02 2021")), "as given"),
    ("Follow-up:", "First imaging at about 3 months with MRI or PET (II, B); then endoscopy and clinical examination, MRI every 6 months for at least 3 years for T2-T4 (V, B); EBV DNA at least once a year (V, B); thyroid function once a year.", "as given"),
], "Summarised in our own words. " + C(33358989) + " " + C(36529446) + " Read at: " + a("https://dial.uclouvain.be/pr/boreal/object/boreal%3A245834/datastream/PDF_01/view", "UCLouvain repository, 2021") + "; " + a("https://research.dial.uclouvain.be/bitstreams/398bd2d3-a2d1-45c2-9bb6-0a51de129d8e/download", "UCLouvain repository, 2023") + ". Stages are those of the 8th edition.")

G_SEOM = G("after:Treatment_Overview", "Guideline: SEOM-TTCC (Spain), update 2025", [
    ("Radiotherapy, dose:", "70 Gy in 33-35 fractions of 2.0-2.12 Gy over 7 weeks to the primary and involved nodes; 50-60 Gy to sites at risk", "I, A"),
    ("Radiotherapy, technique and volumes:", "IMRT; both sides of the neck (levels II-V) and the retropharyngeal nodes. Sequential or simultaneous integrated boost.", "II, B (boost)"),
    ("Stage I-II:", "Radiotherapy alone. Chemoradiotherapy may be considered for N1, bulky T2 or EBV DNA above 4,000 copies/ml." + refs(P(22056739, "Chen QY 2011")), "II, B"),
    ("Locally advanced:", "Concurrent cisplatin 100 mg/m2 every 3 weeks (I, A); weekly cisplatin (II, A) or carboplatin (II, B) if that is contraindicated.", "as given"),
    ("Induction:", "Cisplatin-gemcitabine before chemoradiotherapy." + refs(P(31150573, "Zhang Y 2019")), "I, A"),
    ("Adjuvant:", "Controversial after chemoradiotherapy; capecitabine is an option in high-risk disease." + refs(P(34111416, "Chen YP 2021"), P(36227615, "Miao 2022")), "II, B"),
    ("PET-CT:", "For N3, suspected metastases or EBV DNA of 4,000 copies/ml or more.", "III, B"),
    ("Recurrence:", "Local treatment recommended (II, B); endoscopic nasopharyngectomy for selected small recurrences, not with carotid or intracranial invasion (II, E); careful selection for re-irradiation (III, B); protons and carbon ions still considered experimental." + refs(P(33600761, "Liu 2021")), "as given"),
    ("Metastatic:", "Cisplatin-gemcitabine plus a PD-1 antibody (I, A); locoregional radiotherapy after response in newly metastatic disease (II, A); local treatment of oligometastases (II, B)." + refs(P(38015220, "JUPITER-02 2023"), P(34174189, "CAPTAIN-1st 2021"), P(32701129, "You 2020")), "as given"),
    ("Follow-up:", "Response at about 3 months by endoscopy and MRI and/or PET-CT (II, B). Endoscopy every 3-4 months in year 1, every 6 months in years 2-5; CT or MRI every 6 months in years 1-3, then once a year; EBV DNA, thyroid function and chest X-ray once a year.", "V, B"),
], "Summarised in our own words. " + C(41701473) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13009139/", "PMC full text") + ". It still stages by the 8th edition.")

G_CSCO = G("after:Treatment_Overview", "Guideline: CSCO (China) 2021", [
    ("Radiotherapy, technique:", "IMRT with daily image guidance, sequential or simultaneous integrated boost.", ""),
    ("Radiotherapy, dose:", "70 Gy in 33-35 fractions of 2.0-2.12 Gy over 7 weeks, adjusted to volume and response (e.g. 66-68 Gy for a small, well-responding primary; 2-4 Gy extra for residual disease). Hypofractionation to be avoided.", ""),
    ("Radiotherapy, primary:", "70 Gy to gross tumour plus 5 mm and the whole nasopharynx; 60 Gy to gross tumour plus 10 mm and the neighbouring sites at risk. After induction chemotherapy the shrunken volume is used, except in bone and sinuses.", ""),
    ("Radiotherapy, neck:", "60 Gy to retropharyngeal nodes, II, III and Va on both sides; 50 Gy to IV and Vb, left out on a side without cervical nodes; IB only in high-risk situations.", ""),
    ("T1N0; T2N0:", "Radiotherapy alone; for T2N0 chemoradiotherapy if poor factors (grade II).", "2A; 2B"),
    ("T1-2N1; T3N0:", "Concurrent chemoradiotherapy; radiotherapy alone (T1-2N1) or added induction or adjuvant chemotherapy (T3N0) as second choice.", "2A"),
    ("Stage III-IVA except T3N0:", "Induction (TPF or GP preferred) plus concurrent chemoradiotherapy; metronomic capecitabine added when the risk of relapse is high." + refs(P(31150573, "Zhang Y 2019"), P(34111416, "Chen YP 2021")), "1A"),
    ("Imaging:", "MRI of nasopharynx and neck; PET-CT routinely before treatment for N2-3, T3-4 or EBV DNA above 4,000 copies/ml.", ""),
    ("Follow-up:", "First check at 12-16 weeks; then 10-14 visits over 5 years depending on T, N and EBV DNA.", ""),
], "Summarised in our own words. " + C(34699681) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8626602/", "PMC full text") + ". Newer yearly editions are in Chinese and were not read.")

G_UK = G("after:Treatment_Overview", "Guideline: United Kingdom National Multidisciplinary Guidelines 2016", [
    ("Radiotherapy, dose:", "70 Gy in 2 Gy fractions to the primary, 66-70 Gy to involved nodes, at least 50 Gy to the neck on both sides (levels I-V)", "text"),
    ("Radiotherapy, technique:", "IMRT for all patients.", "R"),
    ("Stage I-II:", "Radiotherapy; most stage II except T2N0 is treated with chemoradiotherapy in practice.", "R (radiotherapy)"),
    ("Stage III-IV:", "Concurrent chemoradiotherapy.", "R"),
    ("Response:", "PET-CT, CT or MRI 3 months after treatment.", "R"),
    ("Recurrence:", "Nasopharyngectomy or neck dissection first; re-irradiation second.", "R"),
], "Summarised in our own words. " + C(27841121) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4873914/", "PMC full text") + ". R = recommendation, G = good practice point. Written before the induction chemotherapy, capecitabine and PD-1 trials; no newer UK text on NPC was found.")

GLREV = E("Systematic review of 26 NPC guidelines (2000 - November 2025)", "where guidelines agree and where they do not", [
    C(42726913),
    "26 guidelines passed the quality appraisal. Agreement: work-up, staging system, induction plus concurrent chemoradiotherapy for advanced disease.",
    "Disagreement: radiotherapy details, above all target volume delineation, extent of elective coverage and dose; also second-choice systemic options.",
    "Earlier appraisal of 7 guidelines to 2015 (AGREE II): none scored above 50% in all six domains. " + C(28275034),
], read=[AB(42726913), AB(28275034)], tags=[REV, ABS])

# ---------------------------------------------------------------- children and adolescents

G_PAED = G("after:Treatment_Overview", "Guideline: Children and adolescents, EXPeRT/PARTNER (Europe) 2021 and GPOH (Germany) 2016", [
    ("Radiotherapy, dose:", "EXPeRT: adapt the dose to the response to induction chemotherapy, to lower late effects. GPOH: 59.4 Gy to the primary, 54.4 Gy as printed in the abstract (54 Gy in the study protocol) after complete remission; IMRT.", "abstract, no grades"),
    ("Induction:", "Cisplatin plus fluorouracil." + refs(P(26666649, "Casanova 2016 (adding docetaxel)")), ""),
    ("Advanced disease:", "Concurrent chemoradiotherapy.", ""),
    ("Maintenance:", "EXPeRT: interferon beta to be considered in selected high-risk patients. GPOH: interferon beta after chemoradiotherapy.", ""),
], "Summarised in our own words from the abstracts: " + C(33844410) + " " + C(27135270))

COG = E("Children's Oncology Group ARAR0331 (USA)", "induction chemotherapy, then response-adapted radiotherapy with cisplatin; children with stage IIB-IV", [
    "Prospective single-arm trial, 111 patients, February 2006 - January 2012. Three cycles of cisplatin and fluorouracil, then radiotherapy with 3 cycles of cisplatin (later amended to 2): 61.2 Gy after complete or partial response, 71.2 Gy for stable disease.",
    "Rodriguez-Galindo C, Krailo MD, Krasin MJ, et al. Treatment of childhood nasopharyngeal carcinoma with induction chemotherapy and concurrent chemoradiotherapy: results of the Children's Oncology Group ARAR0331 study. J Clin Oncol 2019;37(35):3369-3376." + sp(PL("Treatment of Childhood Nasopharyngeal Carcinoma With Induction Chemotherapy and Concurrent Chemoradiotherapy: Results of the Children's Oncology Group ARAR0331 Study", "Rodriguez-Galindo", 2019, pmid=31553639, doi="10.1200/JCO.19.01276")) + ".",
    "5-year event-free survival (EFS) 84.3%, OS 89.2%; EFS by stage IIB/III/IV 100%, 82.8%, 82.7%.",
    "EFS after induction with 3 vs 2 concurrent cisplatin cycles 90.7% vs 81.2% (p=0.14, not a randomised comparison).",
    "Conclusion: excellent results with a radiotherapy dose below the adult 70 Gy for responders; fewer cisplatin cycles may cost some control.",
], read=[("theMednet abstract page", "https://www.themednet.org/publications/treatment-of-childhood-nasopharyngeal-carcinoma-with-induction-chemotherapy-and-concurrent-chemoradiotherapy-results-of-the-childrens-oncology-group-arar0331-study"), ("Children's Oncology Group publication page", "https://childrensoncologygroup.org/publications/treatment-of-childhood-nasopharyngeal-carcinoma-with-induction-chemotherapy-and-concurrent-chemoradiotherapy-results-of-the-childrens-oncology-group-arar0331-study/"), ("NCI PDQ", "https://www.cancer.gov/types/head-and-neck/hp/child/nasopharyngeal-treatment-pdq")], tags=["Single-arm prospective", ABS])

GPOH = E("NPC-91-GPOH and NPC-2003-GPOH/DCOG (Germany, Netherlands)", "induction chemotherapy, radiotherapy up to 59.4 Gy, interferon beta for 6 months; patients up to 25 years", [
    "Prospective multicentre studies. NPC-2003: 3 cycles of cisplatin 100 mg/m2 and fluorouracil 5,000 mg/m2; then radiotherapy with cisplatin 20 mg/m2 for 3 days in the first and last week; 45 Gy in 1.8 Gy fractions plus a boost of 9 Gy (54 Gy) after complete response or 14.4 Gy (59.4 Gy) otherwise.",
    "Römer T, et al. Multimodal treatment of nasopharyngeal carcinoma in children, adolescents and young adults - extended follow-up of the NPC-2003-GPOH study cohort and patients of the interim cohort. Cancers (Basel) 2022;14(5):1261." + sp(PL("Multimodal Treatment of Nasopharyngeal Carcinoma in Children, Adolescents and Young Adults-Extended Follow-Up of the NPC-2003-GPOH Study Cohort and Patients of the Interim Cohort", "Römer", 2022, pmid=35267570, doi="10.3390/cancers14051261")) + ".",
    "NPC-2003 plus interim cohort (n=66, median follow-up 73 months): EFS 93.6% (95% CI 83.8-97.5), OS 96.7% (87.3-99.2). All 4 relapses were bone metastases within 2 years. None of the 7 patients given 54 Gy after complete response relapsed.",
    "Predecessor NPC-91 (59 patients enrolled): 58 patients with stage III-IV, 59.4 Gy, median follow-up 4 years: EFS 91%, OS 95%.",
    "Late effects in 60 evaluable patients: at least one in 81.7%; hypothyroidism 70.0%, hearing loss 26.7%, dry mouth 23.3%.",
    "Conclusion: very high cure rates with doses clearly below the adult 70 Gy, at the price of frequent late effects. The role of interferon beta has never been tested in a randomised trial.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8909003/"), ("German National Library copy", "https://d-nb.info/1254164308/34")], tags=["Prospective cohort"])

TPFPAED = E("International randomised phase II trial (under 21 years)", "docetaxel-cisplatin-fluorouracil (TPF) vs cisplatin-fluorouracil (PF) induction, then chemoradiotherapy, stage IIB-IV", [
    "Randomised 2:1, 75 patients (50 vs 25), median age 16; 3 cycles every 3 weeks. Primary endpoint: complete response after induction. " + C(26666649),
    "Complete response 1 vs 0 patients; partial response 76.0% vs 80.0%; estimated 3-year OS 85.7% vs 78.0% (median follow-up 3.3 years).",
    "Conclusion: no difference in efficacy or toxicity; the only randomised trial in childhood NPC found for this page.",
], read=[AB(26666649)], tags=[RP2, ABS])

DEESC = E("Reduced radiotherapy dose and choice of chemotherapy in children", "endemic-area phase II trial and cohorts", [
    "Phase II, single arm (NCT03020329), 44 children with stage IVA-IVB: 3 cycles of liposomal paclitaxel, cisplatin and fluorouracil, then 60 Gy with cisplatin after response (70 Gy otherwise). Complete response 80% (95% CI 65-90) at the end of chemoradiotherapy, 100% at 3 months; 3-year PFS 91% (82-99), OS 100%; late dry mouth 41%, no severe late toxicity. " + C(37691885),
    "Retrospective, 132 patients up to 18 years responding to induction, 60-65.9 vs 66-72 Gy: matched 5-year disease-free survival 80.3% vs 82.7% (p=0.841) and OS 91.3% vs 91.7%; severe mucositis 32.1% vs 51.3%, severe late effects 13.7% vs 31.8%. " + C(36375563),
    "Retrospective, 549 children: induction plus concurrent vs concurrent chemoradiotherapy improved 3-year PFS only for stage IVA with EBV DNA below 4,000 copies/ml (87.35% vs 75.89%, p=0.04). " + C(34743068),
    "Retrospective, 195 patients (68 matched with 34): induction vs none, 5-year DMFS 94.0% vs 82.4% (HR 0.31, 95% CI 0.09-1.10, p=0.055). " + C(37418058),
    "Bangladesh, 50 children, 61.2-66 Gy after response: 4-year OS 80%, EFS 76%. " + C(41889314),
], read=[AB(37691885), FT("PMC10491633"), AB(36375563), AB(34743068), AB(37418058), AB(41889314)], tags=[SA2, RETRO])

# ================================================================== OV: surgery

SURG = E("Surgery today", "consensus of two Chinese associations 2024 and where to find the trials", [
    "Delphi-type consensus with voting by a panel of 1,096 specialists; recommendations of high to moderate agreement on indications and approaches (details not in the abstract). The authors note the lack of high-quality data. " + C(37902657),
    "The randomised trial of endoscopic surgery vs re-irradiation for resectable local recurrence is on the " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Advanced Stage") + " page, primary surgery of early tumours on the " + wiki("Head_&_Neck/Nasopharynx/Early_Stage", "Early Stage") + " page.",
    "Biopsy: ESMO, SEOM and UK guidelines all advise endoscopic biopsy of the nasopharynx and against open neck biopsy as a first step.",
], read=[AB(37902657)], tags=["Consensus", ABS])

# ================================================================== STG

T9 = HTML("after:Staging", "<h4>AJCC/UICC version 9 (in force since January 2025) next to the 8th edition (2017)</h4>"
"<p>The original list on this page is the 7th edition. Version 9 changes the N3 definition, splits M1 and renames all stage groups, so <b>a stage III of version 9 is a stage IVA of the 8th edition</b>: always give the edition.</p>"
"<table><tr><th></th><th>8th edition</th><th>Version 9</th></tr>"
"<tr><td><b>T0</b></td><td>No primary found, EBV-positive cervical node</td><td>not listed in the paper's table</td></tr>"
"<tr><td><b>T1</b></td><td>Nasopharynx, or extension to oropharynx or nasal cavity, no parapharyngeal involvement</td><td>Same (nasal cavity includes the septum)</td></tr>"
"<tr><td><b>T2</b></td><td>Parapharyngeal space and/or medial pterygoid, lateral pterygoid, prevertebral muscles</td><td>Same</td></tr>"
"<tr><td><b>T3</b></td><td>Bone of the skull base, cervical vertebrae, pterygoid structures, and/or paranasal sinuses</td><td>Same sites, but the infiltration must be unequivocal</td></tr>"
"<tr><td><b>T4</b></td><td>Intracranial, cranial nerves, hypopharynx, orbit, parotid gland, and/or soft tissue beyond the lateral surface of the lateral pterygoid muscle</td><td>Same; cranial nerve involvement unequivocal on imaging and/or clinically; orbit includes the inferior orbital fissure; soft tissue beyond the anterolateral surface of the lateral pterygoid</td></tr>"
"<tr><td><b>N0</b></td><td>None</td><td>None</td></tr>"
"<tr><td><b>N1</b></td><td>Cervical nodes on one side and/or retropharyngeal nodes on one or both sides, 6 cm or less, above the caudal border of the cricoid cartilage</td><td>Same, and no advanced extranodal extension</td></tr>"
"<tr><td><b>N2</b></td><td>Cervical nodes on both sides, 6 cm or less, above the caudal border of the cricoid</td><td>Same, and no advanced extranodal extension</td></tr>"
"<tr><td><b>N3</b></td><td>Over 6 cm and/or below the caudal border of the cricoid</td><td>Over 6 cm, or below the caudal border of the cricoid, <b>or advanced extranodal extension on imaging</b> (into muscle, skin and/or neurovascular bundle)</td></tr>"
"<tr><td><b>M1</b></td><td>Distant metastasis</td><td><b>M1a</b> 3 lesions or fewer, <b>M1b</b> more than 3 lesions (in one or more organs)</td></tr>"
"</table>"
"<table><tr><th>TNM</th><th>8th edition</th><th>Version 9</th></tr>"
"<tr><td>T1 N0 M0</td><td>I</td><td>IA</td></tr>"
"<tr><td>T2 N0 M0</td><td>II</td><td>IA</td></tr>"
"<tr><td>T1-2 N1 M0</td><td>II</td><td>IB</td></tr>"
"<tr><td>T1-2 N2 M0, T3 N0-2 M0</td><td>III</td><td>II</td></tr>"
"<tr><td>T4 any N M0, any T N3 M0</td><td>IVA</td><td>III</td></tr>"
"<tr><td>Any T any N M1</td><td>IVB</td><td>IVA (M1a), IVB (M1b)</td></tr></table>"
"<p>Changes from the 7th to the 8th edition: pterygoid muscles moved from T4 to T2 and prevertebral muscle added to T2; the lower neck (below the cricoid) replaced the supraclavicular fossa and was merged with over 6 cm as a single N3; T4 and N3 together became IVA.</p>"
"<p class=\"src\">In our own words from " + C(39388190) + " Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11581663/", "PMC full text") + ". 8th edition: " + C(26588425) + " T0 from the SEOM-TTCC guideline.</p>")

PAN = E("The study behind version 9 (China, Hong Kong; AJCC/UICC panel)", "ninth version vs 8th edition, patients treated 2014-2015", [
    "Eight centres, 4,914 patients (4,701 without and 213 with metastases), MRI reviewed, all M0 patients treated with IMRT with or without chemotherapy; 97.5% non-keratinising. Median follow-up 68 months; primary endpoint OS. Internal validation (7:3 split, 5,000 bootstraps) and an external cohort. Stage split I/II/III/IV: 17.3%, 40.4%, 38.0%, 4.3%. " + C(39388190),
    ("5-year OS:", [
        "Version 9: IA 97.2%, IB 95.5% (p=0.47); stage I 96.0% vs II 93.1% (p less than 0.001); metastatic IVA (M1a) 60.7% vs IVB (M1b) 44.2% (p=0.01).",
        "8th edition: stage I 96.7% vs II 95.6% (p=0.27); range 97% to 82% from stage I to IVA.",
        "The value for version 9 stage III is in a figure only and was not readable.",
    ]),
    "Why N3 changed: advanced extranodal extension, adjusted OS HR 1.67 (95% CI 1.26-2.19), distant failure HR 2.14 (1.66-2.76), nodal failure HR 2.03 (1.26-3.28); extension into fat only (0.87, 0.63-1.20) or coalescent nodes (1.40, 0.89-2.22) were not significant.",
    "Why IA and IB are separate although OS is alike: after adjustment for chemotherapy N1 did worse than N0 (HR 2.84, 95% CI 1.05-7.71); radiotherapy alone was given to 16% vs 64%.",
    "Rejected proposals: pterygoid muscle invasion to T3, early skull base invasion to T2, liver involvement as an M1 criterion.",
    "Limits: retrospective, endemic centres only, no reader agreement study, EBV DNA not included.",
], read=[FT("PMC11581663")], tags=[RETRO, "Multicentre"])

DU = E("External validation cohort (six Chinese centres)", "proposal used by the panel", [
    "8,834 patients without metastases. The 8th edition separated T2 from T3 and the N categories poorly. Proposed: early skull base invasion to T2, grade 3 extranodal extension to N3, T1-2N0 as stage IA, M1a for 1-3 lesions without liver involvement and M1b for more than 3 lesions or liver involvement. The N3 and IA changes were adopted; the T2 and liver proposals were not. " + C(38242125),
], read=[AB(38242125)], tags=[RETRO, ABS])

VAL9 = E("Validation of version 9 in non-metastatic disease", "retrospective cohorts, endemic and non-endemic", [
    ("In favour:", [
        L(43008736, "6,049 patients (IMRT 2016-2017): version 9 better than the 8th edition by Groome's criteria, but T2 and T3 close (5-year OS 90.0% vs 88.0%) and T3 (44.3%) and N1 (48.0%) crowded"),
        L(42764246, "470 patients, high-incidence regions: 6.6% moved to N3; stage separated OS (p=0.002; 8th edition p=0.121)"),
        L(42756520, "1,356 patients, eastern China (non-endemic): 136 moved to N3, with the same outcome as other N3; small gain in c-index; within N3 advanced extranodal extension OS HR 1.78, distant metastasis HR 2.03"),
    ]),
    ("Not in favour (low-incidence regions):", [
        L(41869805, "SEER, 4,981 patients, surrogate for extranodal extension: AUC for OS 0.5299 vs 0.5330 with the 8th edition (p=0.549)"),
        L(42009870, "one centre, 301 patients, 99.3% with PET-CT: 5-year OS for stage I/II/III 91.7%, 84.8%, 76.8% (p=0.090); AUC 0.6239 vs 0.6678, better with the 8th edition (p=0.0003)"),
    ]),
    "Vietnam, 555 patients: stage group changed in 88.3% (mostly renaming), N category in 6 patients, treatment in 1. " + C(42528661),
    "Conclusion: the new N3 is confirmed; the gain over the 8th edition is modest, and small or absent outside endemic areas.",
], read=[AB(x) for x in (43008736, 42764246, 42756520, 41869805, 42009870, 42528661)], tags=[RETRO, ABS])

TX9 = E("Treatment results by version 9 stage", "multicentre cohort, 6,049 non-metastatic and 127 metastatic patients (2016-2017)", [
    "Propensity-matched comparisons, not randomised. " + C(42897534),
    "Stage IA: chemoradiotherapy vs IMRT alone, HR 0.50 (95% CI 0.05-5.50, p=0.562). Stage IB and T3N0: 5-year OS 97.9% vs 91.0% (p=0.001) in favour of concurrent chemotherapy. T1-3N2 and stage III: induction plus concurrent vs concurrent, 5-year OS 83.9% vs 78.6% (p=0.003).",
    "Patients moved to a higher category by version 9 (n=301): 5-year OS with vs without induction chemotherapy 83.2% vs 66.4% (p=0.001).",
], read=[AB(42897534), FT("PMC13682135")], tags=[RETRO])

NREF = E("Differences within the version 9 N categories", "proposals for the next revision, none adopted yet", [
    ("Stage IB (T1-2N1):", [
        L(39889966, "318 patients: nodal necrosis and matted nodes; with none, one or both 5-year OS 98.9%, 97.7%, 78.1% and PFS 95.2%, 87.3%, 70.3%"),
        L(42557921, "370 patients: middle-neck vs upper-neck nodes only, 5-year OS 91.1% vs 98.8% and PFS 78.6% vs 95.6% (both p less than 0.001; an erratum was published in September 2026)"),
    ]),
    ("Matted nodes (grade 2 extranodal extension):", [
        L(41587532, "1,334 patients, present in 34.6%: OS HR 1.453 (p=0.042); proposal to move N1 with matted nodes to N2"),
        L(43008736, "N1 with matted nodes had the OS of N2 (HR 1.03, 95% CI 0.79-1.34); T3 with early skull base invasion that of T2 (HR 1.01), T3 with cranial nerve foramen invasion that of T4 (HR 1.11)"),
    ]),
    ("N3:", [
        L(43223476, "1,894 patients: worse with every extra N3 criterion; four risk tiers with 5-year OS 87.4%, 74.7%, 65.3%, 53.8%; nodes over 6 cm on one side as the only criterion did well"),
    ]),
    "Retropharyngeal features: see the " + wiki("Head_&_Neck/Nasopharynx/Overview", "Overview") + " page.",
], read=[AB(x) for x in (39889966, 42557921, 41587532, 43008736, 43223476)], tags=[RETRO, ABS])

M1 = E("Subdividing M1", "validation of M1a (3 lesions or fewer) and M1b, and other proposals", [
    ("Version 9 categories tested:", [
        L(39954311, "472 patients, five centres, chemotherapy plus PD-1/PD-L1 inhibitor 2019-2023: M1a vs M1b 2-year OS 90.4% vs 73.7%, PFS 69.2% vs 40.6% (p less than 0.001). Three groups using the number of organs as well: 2-year OS 91.5%, 81.4%, 69.8%"),
        L(43086751, "218 patients with metastases after primary treatment: 3-year OS 63.2% vs 40.8%; best group 3 lesions or fewer and more than 12 months disease-free, 74.6% vs 40.6%"),
        L(41632574, "185 patients staged by PET-CT: a cut-off of 4 lesions in a single organ separated better (2-year OS 60.4% vs 29.0%)"),
    ]),
    ("Earlier proposals:", [
        L(28391025, "3 cohorts, 977 patients: oligometastatic without liver, multiple without liver, liver; 3-year OS 54.5-72.8%, 34.3-41.6%, 22.6-23.6%"),
        L(27023116, "1,172 patients with metachronous metastases: single lesion, several in one organ (HR 2.28), several organs (HR 3.65)"),
        L(38073447, "197 and 307 patients: up to 5 lesions in up to 2 organs without liver vs the rest, 3-year OS 66.5% vs 31.7%"),
        L(35121396, "183 patients: combined liver and bone metastases as M1b, median OS 23.7 vs 39.5 months"),
        L(32175376, "1,007 patients, with EBV DNA: four groups, 3-year OS 49.9%, 33.4%, 22.6%, 6.7%"),
    ]),
    "With chemo-immunotherapy and locoregional radiotherapy (364 patients), number of lesions, liver metastases and EBV DNA after treatment gave three risk groups, 2-year PFS 94.4%, 69.4%, 13.7%; local treatment of metastases helped only the middle group (HR 0.535, 95% CI 0.297-0.966). " + C(39426079),
    "Limits: retrospective, and the count depends on whether PET-CT was done.",
], read=[AB(x) for x in (39954311, 43086751, 41632574, 28391025, 27023116, 38073447, 35121396, 32175376, 39426079)], tags=[RETRO, ABS])

RPA = E("Stage plus plasma EBV DNA", "recursive-partitioning models; not part of the official TNM", [
    "10,149 patients (training 9,259, validation 890): six risk groups from T, N and EBV DNA (cut-off 2,000 copies/ml); c-index 0.707 vs 0.662-0.700 for TNM and earlier models. " + C(34721672),
    "2,354 patients, two hospitals: EBV DNA-positive vs negative; group I = T1-3N0 or negative T1-3N1; group III = positive T4 or N3; a higher stage meant worse survival only in EBV DNA-positive patients. " + C(34554238),
    "979 patients plus a prospective cohort of 550 (cut-off 2,000): five groups with 5-year PFS 100%, 87.9%, 76.7%, 68.7%, 50.4%. " + C(30351466),
    "518 patients, Hong Kong (cut-off 500): T1-4N0-2 with low EBV DNA 5-year PFS 94% and OS 89%; T3-4N3 63% and 60%. " + C(30192385),
    "CNG stage, prospective observational, 1,930 patients: three groups, 5-year OS 97.0%, 91.4%, 72.1%. " + C(40692079),
    "The version 9 authors see EBV DNA as the first candidate for a non-anatomical factor in a later revision.",
], read=[AB(x) for x in (34721672, 34554238, 30351466, 30192385, 40692079)], tags=["Prognostic model"])

RSTAGE = E("Staging recurrent disease", "proposals; the official rT categories predict poorly after irradiation", [
    ("Surgical staging systems:", [
        L(26055204, "894 patients: 'surgical' stages I-IV with 5-year OS 72.0%, 55.1%, 21.1%, 10.1%; AUC 0.68 vs 0.63 for rTNM"),
        L(36380690, "Fudan rT staging: distance to the internal carotid artery and dural invasion; better than AJCC rT (figures not in the abstract)"),
        L(42361386, "211 patients after endoscopic nasopharyngectomy: fascial barriers and dura, 5-year OS 93.4%, 80.3%, 60.0%, 34.0% for sT1-4; AJCC rT1-4 92.9%, 72.9%, 69.3%, 37.1%; c-index 0.624 vs 0.546"),
        L(38850403, "175 patients: the 8th edition did not separate rT1 from rT2 (p=0.8059); own proposal"),
    ]),
    "For re-irradiation: 531 patients, risk groups from rT and EBV DNA; re-irradiation was associated with longer OS in the low (p less than 0.001) and intermediate (p=0.017), not in the high-risk group (p=0.328). " + C(35101468),
], read=[AB(x) for x in (26055204, 36380690, 42361386, 38850403, 35101468)], tags=[RETRO, ABS])

VAL8 = E("8th edition (2017): origin and validation", "retrospective IMRT cohorts", [
    "Proposal: 1,609 patients from Hong Kong and mainland China, MRI-staged, IMRT; no OS difference between pterygoid muscle, prevertebral muscle and parapharyngeal involvement; T4N0-2 and N3 alike. " + C(26588425),
    ("Validation:", [
        L(28687579, "1,790 patients, endemic: N better than in the 7th edition; T2 and T3 nearly overlapped (p=0.735 for disease-free survival), stage II and III not clearly separated"),
        L(28797463, "899 patients: c-index for stage 0.6791 vs 0.6766 (7th edition)"),
        L(31586896, "607 patients, non-endemic, 10-year follow-up: c-index for OS 0.798 vs 0.721 (7th edition); better for N and stage, not for T"),
        L(36858784, "Portugal, 113 patients: N, not T, predicted OS"),
    ]),
], read=[AB(x) for x in (26588425, 28687579, 28797463, 31586896, 36858784)], tags=[RETRO, ABS])

EQUIV = HTML("after:Older_staging_systems", "<h4>Reading older trials: the same patient in three editions</h4>"
"<table><tr><th>Disease</th><th>7th (2009)</th><th>8th (2017)</th><th>Version 9 (2025)</th></tr>"
"<tr><td>T1 N0</td><td>I</td><td>I</td><td>IA</td></tr>"
"<tr><td>T2 N0</td><td>II</td><td>II</td><td>IA</td></tr>"
"<tr><td>T1-2 N1</td><td>II</td><td>II</td><td>IB</td></tr>"
"<tr><td>T3 N0-2, T1-2 N2</td><td>III</td><td>III</td><td>II</td></tr>"
"<tr><td>T4 N0-2</td><td>IVA</td><td>IVA</td><td>III</td></tr>"
"<tr><td>Any T N3</td><td>IVB</td><td>IVA</td><td>III</td></tr>"
"<tr><td>M1, 3 lesions or fewer</td><td>IVC</td><td>IVB</td><td>IVA</td></tr>"
"<tr><td>M1, more than 3 lesions</td><td>IVC</td><td>IVB</td><td>IVB</td></tr></table>"
"<p>The T and N categories also changed between editions: medial or lateral pterygoid muscle alone was T4 in the 7th and is T2 since the 8th edition; advanced extranodal extension makes N3 only in version 9.</p>"
"<p class=\"src\">Compiled from the 7th edition list on this page, " + P(26588425, "Pan 2016") + " and " + P(39388190, "Pan 2024") + ".</p>")

BOXES = [
    (OV, S("after:Epidemiology", "Incidence and risk factors", [BURDEN, SMOKE, DIET, EBVGEN], intro="About 120,000 new cases a year, four in five in Asia, with falling rates in Hong Kong. Individual-patient data show that smoking does raise the risk; the link with alcohol is weak.")),
    (OV, S("after:Epidemiology", "Screening with EBV markers", [PRONPC, CHAN, P85, TRIAGE], intro="In endemic regions EBV-based screening finds cancers earlier and, in a cluster-randomised trial with 30% uptake, lowered NPC mortality by 30%.")),
    (OV, G_SCREEN),
    (OV, G_HK),
    (OV, S("after:Clinical_Presentation", "Diagnosis and imaging", [MRIDX, PETST], intro="MRI for the primary and neck, PET-CT for distant metastases: pooled sensitivity 98% for MRI in finding NPC, and 84% vs 40% for PET-CT vs conventional work-up in finding metastases.")),
    (OV, WHO5),
    (OV, S("after:Pathology", "HPV and EBV in the tumour", [HPV], intro="HPV-positive NPC is mainly a finding of low-incidence countries, and it has not been shown to carry the good prognosis known from the oropharynx.")),
    (OV, S("after:Spread", "How NPC spreads: MRI data", [LOCAL, NODES], intro="Spread is stepwise, locally and down the neck; skip metastases are rare.")),
    (OV, S("after:Retropharyngeal_lymph_nodes", "Retropharyngeal nodes: newer data", [RLN, MRLN], intro="Involved in about 65-75% on MRI, staged as N1 whatever the side; the medial group is hardly ever involved.")),
    (OV, S("after:Response_to_treatment", "Failure pattern, prognosis and follow-up", [FAIL, EBVPROG, NODALPROG, OTHERPROG, RECUR], intro="With IMRT distant metastasis is a commoner or equally common failure as local recurrence. Detectable EBV DNA after radiotherapy is the strongest single prognostic marker.")),
    (OV, G_EBV),
    (OV, G_ASCO26),
    (OV, G_ASCO21),
    (OV, G_ESMO),
    (OV, G_SEOM),
    (OV, G_CSCO),
    (OV, G_UK),
    (OV, S("after:Treatment_Overview", "Comparing the guidelines", [GLREV], intro="Guidelines agree on the backbone of treatment and differ most in radiotherapy detail.")),
    (OV, S("after:Treatment_Overview", "Children and adolescents", [COG, GPOH, TPFPAED, DEESC], intro="Induction chemotherapy followed by 54-61 Gy in responders gave survival of about 90% or more in the two large prospective programmes; late effects are frequent.")),
    (OV, G_PAED),
    (OV, S("after:Surgery", "Update", [SURG])),
    (STG, T9),
    (STG, S("after:Staging", "Evidence for version 9", [PAN, DU, VAL9, TX9, NREF, M1, RPA, RSTAGE], intro="Version 9 rests on 4,914 patients from endemic centres. Its new N3 criterion has been confirmed; outside endemic regions its advantage over the 8th edition was small or absent.")),
    (STG, S("after:Older_staging_systems", "8th edition: evidence", [VAL8])),
    (STG, EQUIV),
]

NAMES = {
    OV: ["PRO-NPC-001 screening trial", "Hong Kong EBV DNA screening (2 rounds)", "P85-Ab", "JNCI screening recommendations 2023", "smoking IPD meta-analysis", "WHO 5th edition", "CSCO-ASCO 2026 and 2021", "ESMO-EURACAN 2021/2023", "SEOM-TTCC 2025", "CSCO 2021", "UK 2016", "ARAR0331", "NPC-2003-GPOH", "EXPeRT/PARTNER 2021"],
    STG: ["AJCC/UICC version 9 (2025)", "AJCC/UICC 8th edition", "M1a/M1b", "EBV DNA risk models", "recurrent disease staging"],
}

UNREADABLE = [
    "CSCO-ASCO 2026 guideline, stage IB-III (JCO-26-02648): full text answers with a cookie error page; only the PubMed abstract was read, so no doses, volumes or grades.",
    "CSCO-ASCO 2021 full text: grades taken from the Guideline Central summary, not from the journal.",
    "NCCN Head and Neck Cancers (version 1.2026 exists): behind registration, not read; no content given.",
    "WHO Classification of Head and Neck Tumours, 5th edition: subscription only; read through Badoual 2022 and the SEOM guideline.",
    "EXPeRT/PARTNER 2021 and GPOH 2016: abstract only (doses and grades in the full text not read).",
    "Childhood NPC comparison in Int J Radiat Oncol Biol Phys 2026 (S0360-3016(26)00567-5): page could not be opened; not in the PubMed records; left out.",
    "Pan 2024, eTables and figure 2: 5-year OS of version 9 stage III not readable; the content of the December 2024 erratum was not found.",
    "Chinese consensus on surgery 2024: abstract only.",
    "CSCO guideline editions after 2021: Chinese only, not read.",
]

NO_RESULTS = [
    "Nivolumab-NPC (GPOH; EudraCT 2021-006477-32): phase II, started January 2023, 57 patients planned, nivolumab with induction chemotherapy so that more children can have 54 instead of 59.4 Gy; no results found (gpoh.de, protocol PMID 38214716).",
    "NPC-2016-GPOH: registry (ukaachen.de), no separate results found.",
]

ERRORS = [
    (OV, "Epidemiology says smoking has no clear association with NPC; individual data of 334,935 men show HR 1.32 (95% CI 1.07-1.63) for ever smokers with a dose-response.", "https://pubmed.ncbi.nlm.nih.gov/33787881/"),
    (OV, "Retropharyngeal section says it is not clear whether these nodes are N0 or N1; they are N1 since the 7th edition (2009), as the Staging page itself says.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11581663/"),
    (OV, "Response to treatment says high incidence of local failure; with IMRT 5-year local recurrence was 9.0% and distant metastasis 17.2%.", "https://pubmed.ncbi.nlm.nih.gov/35223448/"),
    (OV, "Treatment overview says it is not clear whether chemotherapy beyond concurrent chemoradiotherapy helps in stage III-IV; induction chemotherapy is now recommended (ESMO I, A; CSCO-ASCO evidence high, strong).", "https://www.guidelinecentral.com/guideline/328470/"),
    (OV, "Spread names the foramen lacerum as route to the cavernous sinus; on MRI the foramen ovale was the commonest single route (26.4%).", "https://pubmed.ncbi.nlm.nih.gov/19251378/"),
    (OV, "Pathology lists the WHO types I-III of older editions with 20% keratinising; the SEOM guideline gives under 25% worldwide but 2-5% in endemic areas, and the 5th edition (2022) is current.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13009139/"),
    (OV, "Anatomy (from general knowledge, no source read): the roof of the nasopharynx is the floor of the sphenoid sinus and the clivus, not the cribriform plate; Horner's syndrome in Villaret's syndrome comes from the sympathetic chain, not from CN X.", ""),
    (STG, "Page stops at the 7th edition (2009) although the 8th (2017) and version 9 (2025) followed.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11581663/"),
]

EXCLUDED = {
    "42870973": "Uric acid meta-analysis (2026): pooled values printed as HR (0.245, interval 0.092-0.398; PFS interval 0.070-1.044) look like untransformed estimates; not usable",
    "30045284": "C-reactive protein/albumin ratio: same five studies as PMID 30352836",
    "31789058": "Platelet-to-lymphocyte ratio: no figures in the abstract; overlaps with PMID 31567957",
    "28296774": "Blood markers 2017: superseded by PMID 31258763 and 42870785",
    "28723793": "NLR 2017: superseded by PMID 42870785", "28715474": "NLR 2017: superseded by PMID 42870785",
    "38130245": "NLR 2023: superseded by PMID 42870785", "27640138": "NLR in two trials: covered by later meta-analyses",
    "33029749": "Prognostic nutritional index: overlaps with PMID 32919361", "32924631": "Prognostic nutritional index: overlaps with PMID 32919361",
    "34323154": "Tumour-infiltrating lymphocytes: overlaps with PMID 34027599", "32991403": "Tumour-associated macrophages: laboratory marker, not clinical practice",
    "39314950": "Preprint of PMID 39383626", "41339904": "EBV DNA with checkpoint inhibitors: belongs to the metastatic module",
    "33665166": "EBV DNA guiding induction chemotherapy: belongs to the sequence module", "42434449": "Primary endoscopic surgery: belongs to the early-stage module",
    "25966558": "PET for recurrence (Chinese): superseded by later meta-analyses", "18037523": "PET, CT, MRI for recurrence 2007: superseded",
    "43158784": "Machine learning for diagnosis: no clinical use yet", "38732337": "MRI radiomics: overlaps with PMID 39213210",
    "42699318": "Correction to PMID 42482762 (content not in PubMed)",
    "gene polymorphisms": "Candidate-gene meta-analyses (GSTM1, XRCC1, p53, IL-10, CYP2E1 and others), microRNA, methylation and tissue marker meta-analyses: no use in practice",
}
