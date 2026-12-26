"""Nasopharynx update (December 2026), part G: side effects of treatment for nasopharyngeal carcinoma.

Randomised trials and meta-analyses of preventing or treating side effects in NPC patients, dose constraints and
dose-response data, late toxicity, quality of life and second cancers. Every number was read on 26 December 2026 at the
sources in each entry's "Read at" line (PubMed records, PMC open-access full texts, a few web pages).
C holds the citations as printed in the PubMed records: authors, title, journal, year, volume, issue, pages, doi, PMC id.
"""
import re

from neoro_lib import E, G, HTML, S, a
from npc_common import ABS, EARLY, GR, META, PL, RETRO, RP2, SA2, sp

C = {
 '33484752': ('Wen DW, Lin L, Mao YP, et al', 'Normal tissue complication probability (NTCP) models for predicting temporal lobe injury after intensity-modulated radiotherapy in nasopharyngeal carcinoma: A large registry-based retrospective study from China', 'Radiother Oncol', '2021', '157', '', '99-105', '10.1016/j.radonc.2021.01.008', None),
 '38537680': ('Dong J, Ng WT, Wong CHL, et al', 'Dosimetric parameters predict radiation-induced temporal lobe necrosis in nasopharyngeal carcinoma patients: A systematic review and meta-analysis', 'Radiother Oncol', '2024', '195', '', '110258', '10.1016/j.radonc.2024.110258', None),
 '25658039': ('Zeng L, Huang SM, Tian YM, et al', 'Normal Tissue Complication Probability Model for Radiation-induced Temporal Lobe Injury after Intensity-modulated Radiation Therapy for Nasopharyngeal Carcinoma', 'Radiology', '2015', '276', '1', '243-9', '10.1148/radiol.14141721', None),
 '27210263': ('Kong C, Zhu XZ, Lee TF, et al', 'LASSO-based NTCP model for radiation-induced temporal lobe injury developing after intensity-modulated radiotherapy of nasopharyngeal carcinoma', 'Sci Rep', '2016', '6', '', '26378', '10.1038/srep26378', 'PMC4876467'),
 '29473319': ('Feng M, Huang Y, Fan X, et al', 'Prognostic variables for temporal lobe injury after intensity modulated-radiotherapy of nasopharyngeal carcinoma', 'Cancer Med', '2018', '7', '3', '557-564', '10.1002/cam4.1291', 'PMC5852358'),
 '22857858': ('Su SF, Huang Y, Xiao WW, et al', 'Clinical and dosimetric characteristics of temporal lobe injury following intensity modulated radiotherapy of nasopharyngeal carcinoma', 'Radiother Oncol', '2012', '104', '3', '312-6', '10.1016/j.radonc.2012.06.012', None),
 '23336282': ('Su SF, Huang SM, Han F, et al', 'Analysis of dosimetric factors associated with temporal lobe necrosis (TLN) in patients with nasopharyngeal carcinoma (NPC) after intensity modulated radiotherapy', 'Radiat Oncol', '2013', '8', '', '17', '10.1186/1748-717X-8-17', 'PMC3573909'),
 '30736809': ('Huang J, Kong FF, Oei RW, et al', 'Dosimetric predictors of temporal lobe injury after intensity-modulated radiotherapy for T4 nasopharyngeal carcinoma: a competing risk study', 'Radiat Oncol', '2019', '14', '1', '31', '10.1186/s13014-019-1229-9', 'PMC6368802'),
 '38873258': ('Guan X, Peng J, Sun J, et al', 'Normal tissue complication probability model of temporal lobe injury following re-irradiation of IMRT for local recurrent nasopharyngeal carcinoma', 'Front Oncol', '2024', '14', '', '1394111', '10.3389/fonc.2024.1394111', 'PMC11169595'),
 '42434735': ('Guan X, Sun J, Peng J, et al', 'Normal tissue complication probability model of temporal lobe injury following re-irradiation of CIRT for local recurrent nasopharyngeal carcinoma', 'Front Oncol', '2026', '16', '', '1853143', '10.3389/fonc.2026.1853143', 'PMC13349748'),
 '33692949': ('Zhang T, Xu M, Mi J, et al', 'Loosening Neuro-Optic Structures Dosimetric Constraints Provides High 5-Year Local Recurrence-Free Survival With Acceptable Toxicity in T4 Nasopharyngeal Carcinoma Patients Treated With Intensity-Modulated Radiotherapy', 'Front Oncol', '2021', '11', '', '598320', '10.3389/fonc.2021.598320', 'PMC7937960'),
 '42972536': ('Zhang X, Cai SQ, Chen HJ, et al', 'A Delphi consensus recommendations from China for the management of radiation-induced hearing loss in patients with nasopharyngeal carcinoma', 'BMC Med', '2026', '24', '1', '', '10.1186/s12916-026-05062-w', 'PMC13726270'),
 '30870056': ('Zhu W, Chen F, Li J, et al', 'Dosimetric parameters associated with conductive or sensorineural hearing loss 5 years after intensity-modulated radiation therapy in nasopharyngeal carcinoma', 'Acta Otolaryngol', '2019', '139', '3', '263-268', '10.1080/00016489.2019.1566778', None),
 '37926330': ('Chen L, Li J, Li K, et al', 'Evaluation and analysis of risk factors of hearing impairment for nasopharyngeal carcinoma treated using intensity-modulated radiotherapy', 'Radiother Oncol', '2024', '190', '', '109985', '10.1016/j.radonc.2023.109985', None),
 '34772581': ('Yip PL, Mok KCJ, Ho HS, et al', 'Sensorineural Hearing Loss in Nasopharyngeal Carcinoma Survivors in the Modern Treatment Era - The Early and Late Effects of Radiation and Cisplatin', 'Clin Oncol (R Coll Radiol)', '2022', '34', '4', 'e160-e167', '10.1016/j.clon.2021.10.013', None),
 '37626342': ('Xu Y, Peng H, Su G, et al', 'Thyroid V40 is a good predictor for subclinical hypothyroidism in patients with nasopharyngeal carcinoma after intensity modulated radiation therapy: a randomized clinical trial', 'Radiat Oncol', '2023', '18', '1', '141', '10.1186/s13014-023-02329-x', 'PMC10463286'),
 '37996086': ('Wongwattananard S, Prayongrat A, Srimaneekarn N, et al', 'A multivariable normal tissue complication probability model for predicting radiation-induced hypothyroidism in nasopharyngeal carcinoma patients in the modern radiotherapy era', 'J Radiat Res', '2024', '65', '1', '119-126', '10.1093/jrr/rrad091', 'PMC10803165'),
 '29750261': ('Lertbutsayanukul C, Kitpanit S, Prayongrat A, et al', 'Validation of previously reported predictors for radiation-induced hypothyroidism in nasopharyngeal cancer patients treated with intensity-modulated radiation therapy, a post hoc analysis from a Phase III randomized trial', 'J Radiat Res', '2018', '59', '4', '446-455', '10.1093/jrr/rry036', 'PMC6054176'),
 '27235379': ('Lee V, Chan SY, Choi CW, et al', 'Dosimetric Predictors of Hypothyroidism After Radical Intensity-modulated Radiation Therapy for Non-metastatic Nasopharyngeal Carcinoma', 'Clin Oncol (R Coll Radiol)', '2016', '28', '8', 'e52-60', '10.1016/j.clon.2016.05.004', None),
 '31560840': ('Huang CL, Tan HW, Guo R, et al', 'Thyroid dose-volume thresholds for the risk of radiation-related hypothyroidism in nasopharyngeal carcinoma treated with intensity-modulated radiotherapy-A single-institution study', 'Cancer Med', '2019', '8', '16', '6887-6893', '10.1002/cam4.2574', 'PMC6853830'),
 '28738294': ('Li K, Yang L, Hu QY, et al', 'Oral Mucosa Dose Parameters Predicting Grade ≥3 Acute Toxicity in Locally Advanced Nasopharyngeal Carcinoma Patients Treated With Concurrent Intensity-Modulated Radiation Therapy and Chemotherapy: An Independent Validation Study Comparing Oral Cavity versus Mucosal Surface Contouring Techniques', 'Transl Oncol', '2017', '10', '5', '752-759', '10.1016/j.tranon.2017.06.011', 'PMC5524298'),
 '40301785': ('Yang XL, Lin L, He SS, et al', 'Nasopharyngeal necrosis following intensity-modulated radiation therapy of primary nasopharyngeal carcinoma-incidence rate and predictors of risk', 'BMC Cancer', '2025', '25', '1', '802', '10.1186/s12885-025-14086-z', 'PMC12042485'),
 '37995006': ('Ni MS, Kong FF, Pan GS, et al', 'Radiation-induced nasopharyngeal ulcers after re-irradiation with intensity-modulated radiotherapy in locoregional recurrent nasopharyngeal carcinoma patients: a dose-volume-outcome analysis', 'Eur Arch Otorhinolaryngol', '2024', '281', '3', '1425-1434', '10.1007/s00405-023-08330-0', None),
 '29885994': ('Xu Y, Rong X, Hu W, et al', 'Bevacizumab Monotherapy Reduces Radiation-induced Brain Necrosis in Nasopharyngeal Carcinoma Patients: A Randomized Controlled Trial', 'Int J Radiat Oncol Biol Phys', '2018', '101', '5', '1087-1095', '10.1016/j.ijrobp.2018.04.068', None),
 '40616328': ('Li H, Qi B, He Y, et al', 'Efficacy and safety of low-dose vs medium-dose bevacizumab for radiation-induced brain necrosis in nasopharyngeal carcinoma survivors', 'Neurol Res', '2026', '48', '3', '300-309', '10.1080/01616412.2025.2528155', None),
 '25142813': ('Tang Y, Rong X, Hu W, et al', 'Effect of edaravone on radiation-induced brain necrosis in patients with nasopharyngeal carcinoma after radiotherapy: a randomized controlled trial', 'J Neurooncol', '2014', '120', '2', '441-7', '10.1007/s11060-014-1573-4', 'PMC4220954'),
 '23978128': ('Sun Y, Zhou GQ, Qi ZY, et al', 'Radiation-induced temporal lobe injury after intensity modulated radiotherapy in nasopharyngeal carcinoma patients: a dose-volume-outcome analysis', 'BMC Cancer', '2013', '13', '', '397', '10.1186/1471-2407-13-397', 'PMC3851326'),
 '25066214': ('Zhou X, Ou X, Xu T, et al', 'Effect of dosimetric factors on occurrence and volume of temporal lobe necrosis following intensity modulated radiation therapy for nasopharyngeal carcinoma: a case-control study', 'Int J Radiat Oncol Biol Phys', '2014', '90', '2', '261-9', '10.1016/j.ijrobp.2014.05.036', None),
 '30866964': ('Wang J, Miao Y, Ou X, et al', 'Development and validation of a model for temporal lobe necrosis for nasopharyngeal carcinoma patients with intensity modulated radiation therapy', 'Radiat Oncol', '2019', '14', '1', '42', '10.1186/s13014-019-1250-z', 'PMC6416868'),
 '33868994': ('Du QH, Gan YX, Wang RS, et al', 'Half-Brain Delineation for Prediction of Radiation-Induced Temporal Lobe Injury in Nasopharyngeal Carcinoma Receiving Intensity-Modulated Radiotherapy', 'Front Oncol', '2021', '11', '', '599942', '10.3389/fonc.2021.599942', 'PMC8047307'),
 '30220323': ('Lu L, Sheng Y, Zhang G, et al', 'Temporal lobe injury patterns following intensity modulated radiotherapy in a large cohort of nasopharyngeal carcinoma patients', 'Oral Oncol', '2018', '85', '', '8-14', '10.1016/j.oraloncology.2018.07.020', None),
 '42628876': ('Liao H, Wang J, Lai Y, et al', 'Overlap-Adapted Subvolume Prescription to Reduce Temporal Lobe Injury Risk in T4 Nasopharyngeal Carcinoma: A Prospective Cohort Study With a Contemporaneous Comparator', 'Pract Radiat Oncol', '2026', '', '', '', '10.1016/j.prro.2026.07.007', None),
 '41507960': ('Liu Q, Yao WY, Xu PX, et al', 'Comparison of radiation-induced temporal lobe injury after helical tomotherapy versus conventional intensity-modulated radiotherapy for nasopharyngeal carcinoma: a propensity score-matched cohort study', 'Radiat Oncol', '2026', '21', '1', '23', '10.1186/s13014-026-02788-y', 'PMC12874937'),
 '42945740': ('Cheng HS, Dee EC, Terry A, et al', 'Radiation-induced brain necrosis among patients with nasopharyngeal cancer treated with proton vs photon radiotherapy', 'Eur J Cancer', '2026', '249', '', '117792', '10.1016/j.ejca.2026.117792', None),
 '21300460': ('Lam TC, Wong FC, Leung TW, et al', 'Clinical outcomes of 174 nasopharyngeal carcinoma patients with radiation-induced temporal lobe necrosis', 'Int J Radiat Oncol Biol Phys', '2012', '82', '1', 'e57-65', '10.1016/j.ijrobp.2010.11.070', None),
 '32294652': ('Zhang P, Cao Y, Chen S, et al', 'Combination of Vinpocetine and Dexamethasone Alleviates Cognitive Impairment in Nasopharyngeal Carcinoma Patients following Radiation Injury', 'Pharmacology', '2021', '106', '1-2', '37-44', '10.1159/000506777', None),
 '37619657': ('Iyizoba-Ebozue Z, Prestwich R, Brown S, et al', 'Neurocognitive function following (chemo)radiotherapy for nasopharyngeal cancer and other head and neck cancers: A systematic review', 'Radiother Oncol', '2023', '188', '', '109863', '10.1016/j.radonc.2023.109863', None),
 '42503714': ('Gai X, Huang S, Ye J, et al', 'Effects of Hippocampal Avoidance on Anxiety in Patients With Nasopharyngeal Carcinoma Undergoing Intensity-Modulated Radiotherapy: A Single-Center, Single-Arm, Prospective Clinical Trial', 'Int J Cancer', '2026', '159', '11', '2804-2812', '10.1002/ijc.70631', None),
 '43038651': ('Wong GC, Lui JCF, Lau AMC, et al', 'Fine motor impairment in long-term survivors of nasopharyngeal carcinoma after intensity-modulated radiotherapy', 'Oral Oncol', '2026', '183', '', '108232', '10.1016/j.oraloncology.2026.108232', None),
 '14571612': ('Xu BP, Long SX, Hu WH', '[Study on prevention and treatment of radiotherapy caused post-visual pathway injury in nasopharyngeal carcinoma patients by traditional Chinese medicine]', 'Zhongguo Zhong Xi Yi Jie He Za Zhi', '2003', '23', '9', '661-3', None, None),
 '43175101': ('Kamal TR, Spooner K, Ahmed U, et al', 'Retinal Microvascular, Structural and Visual Outcomes After Radiotherapy for Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis', 'J Clin Med', '2026', '15', '23', '', '10.3390/jcm15239145', 'PMC13859263'),
 '35117184': ('Qian J, Yang Y, Xing P, et al', 'Differences in lower cranial nerve complications predicted by the NTCP model between RTOG and reduced-volume IMRT planning in radiotherapy for nasopharyngeal carcinoma', 'Transl Cancer Res', '2020', '9', '1', '300-308', '10.21037/tcr.2019.12.75', 'PMC8798443'),
 '37858458': ('Chen F, Jen YM, He K, et al', 'Hypoglossal nerve delineation in nasopharyngeal carcinoma patients may reduce the radiation dose and damage to the nerve', 'Med Dosim', '2024', '49', '2', '102-108', '10.1016/j.meddos.2023.09.001', None),
 '3281542': ('Chowdhury CR, Ho JH, Wright A, et al', 'Prospective study of the effects of ventilation tubes on hearing after radiotherapy for carcinoma of nasopharynx', 'Ann Otol Rhinol Laryngol', '1988', '97', '2 Pt 1', '142-5', '10.1177/000348948809700210', None),
 '12512893': ('Ho WK, Wei WI, Kwong DL, et al', 'Randomized evaluation of the audiologic outcome of ventilation tube insertion for middle ear effusion in patients with nasopharyngeal carcinoma', 'J Otolaryngol', '2002', '31', '5', '287-93', '10.2310/7070.2002.34311', None),
 '12838861': ('Li G, Liang C, Wang L, et al', '[The comparative study of clinical therapy of secretory otitis media in nasopharyngeal carcinoma patients]', 'Lin Chuang Er Bi Yan Hou Ke Za Zhi', '2003', '17', '4', '209-10', None, None),
 '23937016': ('Xian X, Jiang G, Xie M', '[Clinical application of tympanostomy tube placement to prevent secretory otitis media in patients with nasopharyngeal carcinoma after radiotherapy]', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi', '2013', '27', '10', '490-1', None, None),
 '41923272': ('Chua NYM, Chan YH, Loh WS, et al', 'Radiotherapy-Induced Otitis Media With Effusion in Nasopharyngeal Carcinoma: A Meta-Analysis', 'Laryngoscope', '2026', '136', '9', '3718-3731', '10.1002/lary.70535', 'PMC13460465'),
 '23937010': ('He J, Wu P, Wu S, et al', '[Study on the preventive effect of the gelomyrtol forte from secretory otitis media in patients with nasopharyngeal carcinoma after radiotherapy]', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi', '2013', '27', '10', '473-4', None, None),
 '26112091': ('Atchariyasathian V, Pruegsanusak K, Wongsriwattanakul S', 'Sensorineural hearing loss following induction chemotherapy plus concurrent chemoradiotherapy for advanced nasopharyngeal carcinoma', 'J Laryngol Otol', '2015', '129', '8', '767-72', '10.1017/S0022215115001632', None),
 '26309227': ('Chen J, Zhao Y, Zhou X, et al', 'Methylprednisolone use during radiotherapy extenuates hearing loss in patients with nasopharyngeal carcinoma', 'Laryngoscope', '2016', '126', '1', '100-3', '10.1002/lary.25527', None),
 '40620689': ('Wungcharoen P, Prayongrat A, Tangjaturonrasme N', 'Hearing Loss and Middle Ear Effusion in Nasopharyngeal Carcinoma Following Radiotherapy: Dose-Response Relationship and Normal Tissue Complication Probability Modeling', 'Int Arch Otorhinolaryngol', '2025', '29', '2', '1-9', '10.1055/s-0045-1805045', 'PMC12226208'),
 '21333025': ('Petsuksiri J, Sermsree A, Thephamongkhol K, et al', 'Sensorineural hearing loss after concurrent chemoradiotherapy in nasopharyngeal cancer patients', 'Radiat Oncol', '2011', '6', '', '19', '10.1186/1748-717X-6-19', 'PMC3048471'),
 '12413668': ('Raaijmakers E, Engelen AM', 'Is sensorineural hearing loss a possible side effect of nasopharyngeal and parotid irradiation? A systematic review of the literature', 'Radiother Oncol', '2002', '65', '1', '1-7', '10.1016/s0167-8140(02)00211-6', None),
 '42811759': ('Roberts KA, Williamson LE, Nguyen SA, et al', 'Cochlear Implants for Radiation-Induced Hearing Loss in Nasopharyngeal Cancer: A Systematic Review', 'Laryngoscope', '2026', '', '', '', '10.1002/lary.70952', None),
 '22072272': ('Meng Z, Garcia MK, Hu C, et al', 'Randomized controlled trial of acupuncture for prevention of radiation-induced xerostomia among patients with nasopharyngeal carcinoma', 'Cancer', '2012', '118', '13', '3337-44', '10.1002/cncr.26550', 'PMC3422773'),
 '22285177': ('Meng Z, Kay Garcia M, Hu C, et al', 'Sham-controlled, randomised, feasibility trial of acupuncture for prevention of radiation-induced xerostomia among patients with nasopharyngeal carcinoma', 'Eur J Cancer', '2012', '48', '11', '1692-9', '10.1016/j.ejca.2011.12.030', 'PMC3832185'),
 '35817320': ('Huang H, Miao J, Xiao X, et al', 'Impact on xerostomia for nasopharyngeal carcinoma patients treated with superficial parotid lobe-sparing intensity-modulated radiation therapy (SPLS-IMRT): A prospective phase II randomized controlled study', 'Radiother Oncol', '2022', '175', '', '1-9', '10.1016/j.radonc.2022.07.006', None),
 '33576030': ('Poon DMC, Kam MKM, Johnson D, et al', 'Durability of the parotid-sparing effect of intensity-modulated radiotherapy (IMRT) in early stage nasopharyngeal carcinoma: A 15-year follow-up of a randomized prospective study of IMRT versus two-dimensional radiotherapy', 'Head Neck', '2021', '43', '6', '1711-1720', '10.1002/hed.26634', None),
 '24555575': ('Zhang X, Liu F, Lan X, et al', 'Clinical observation of submandibular gland transfer for the prevention of xerostomia after radiotherapy for nasopharyngeal carcinoma: a prospective randomized controlled study of 32 cases', 'Radiat Oncol', '2014', '9', '', '62', '10.1186/1748-717X-9-62', 'PMC3984745'),
 '23700804': ('Zhang X, Yu L, Wu W, et al', '[Long-term efficacy of submandibular gland transfer for prevention of xerostomia after radiotherapy for nasopharyngeal carcinoma]', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi', '2013', '27', '3', '128-30, 133', None, None),
 '20629074': ('Liu XK, Su Y, Jha N, et al', 'Submandibular salivary gland transfer for the prevention of radiation-induced xerostomia in patients with nasopharyngeal carcinoma: 5-Year outcomes', 'Head Neck', '2011', '33', '3', '389-95', '10.1002/hed.21461', None),
 '33175253': ('Marimuthu D, Han KM, Mohamad MSF, et al', 'Saliva substitute mouthwash in nasopharyngeal cancer survivors with xerostomia: a randomized controlled trial', 'Clin Oral Investig', '2021', '25', '5', '3105-3115', '10.1007/s00784-020-03634-5', 'PMC8060215'),
 '25261399': ('Sim CP, Wee J, Xu Y, et al', 'Anti-caries effect of CPP-ACP in irradiated nasopharyngeal carcinoma patients', 'Clin Oral Investig', '2015', '19', '5', '1005-11', '10.1007/s00784-014-1318-y', None),
 '42462348': ('Lv S, Xu Z, He Q, et al', 'Short-Term Effects of Comprehensive Periodontal Initial Therapy on Subgingival Microbiota in Nasopharyngeal Carcinoma Patients Undergoing Radiotherapy: A Pilot Randomised Controlled Trial', 'Int Dent J', '2026', '76', '5', '109743', '10.1016/j.identj.2026.109743', 'PMC13384002'),
 '19386439': ('Teguh DN, Levendag PC, Noever I, et al', 'Early hyperbaric oxygen therapy for reducing radiotherapy side effects: early results of a randomized trial in oropharyngeal and nasopharyngeal cancer', 'Int J Radiat Oncol Biol Phys', '2009', '75', '3', '711-6', '10.1016/j.ijrobp.2008.11.056', None),
 '31265972': ('Sommat K, Hussain A, Ong WS, et al', 'Clinical and dosimetric predictors of physician and patient reported xerostomia following intensity modulated radiotherapy for nasopharyngeal cancer - A prospective cohort analysis', 'Radiother Oncol', '2019', '138', '', '149-157', '10.1016/j.radonc.2019.05.023', None),
 '33505916': ('Pan XB, Liu Y, Huang ST, et al', 'Dosimetry of Submandibular Glands on Xerostomia for Nasopharyngeal Carcinoma', 'Front Oncol', '2020', '10', '', '601403', '10.3389/fonc.2020.601403', 'PMC7832343'),
 '38802747': ('Zhou J, Wang L, Qiu T, et al', 'Long-term follow-up of protective effects on salivary and swallowing structures and improvement of late xerostomia and dysphagia by level IIb optimisation in clinical target volume of nasopharyngeal carcinoma', 'BMC Cancer', '2024', '24', '1', '648', '10.1186/s12885-024-12391-7', 'PMC11129453'),
 '29664218': ('Lou J, Huang P, Ma C, et al', 'Parotid gland radiation dose-xerostomia relationships based on actual delivered dose for nasopharyngeal carcinoma', 'J Appl Clin Med Phys', '2018', '19', '3', '251-260', '10.1002/acm2.12327', 'PMC5978560'),
 '42125696': ('Teng F, Liu Q, Meng L, et al', 'Radiation-induced xerostomia and oncologic outcomes in nasopharyngeal carcinoma treated with comprehensive salivary gland-sparing helical tomotherapy: a prospective study of 266 patients', 'Front Oncol', '2026', '16', '', '1798736', '10.3389/fonc.2026.1798736', 'PMC13158075'),
 '41016666': ('Zhang M, Gong J, Zhu Y, et al', 'A predictive model based on the dosimetric parameters of the parotid stem cell region to assess the recovery of radiation-induced xerostomia in long-term survivors of nasopharyngeal carcinoma after radical radiotherapy', 'Radiother Oncol', '2025', '213', '', '111163', '10.1016/j.radonc.2025.111163', None),
 '37955647': ('Zhao D, Fan W, Jiang H, et al', 'The impact of submandibular glands protection on xerostomia as monitored by diffusion-weighted imaging in nasopharyngeal carcinoma patients', 'Strahlenther Onkol', '2024', '200', '5', '377-388', '10.1007/s00066-023-02167-6', None),
 '28581397': ('Sommat K, Ong WS, Hussain A, et al', 'Thyroid V40 Predicts Primary Hypothyroidism After Intensity Modulated Radiation Therapy for Nasopharyngeal Carcinoma', 'Int J Radiat Oncol Biol Phys', '2017', '98', '3', '574-580', '10.1016/j.ijrobp.2017.03.007', None),
 '33102218': ('Peng L, Mao YP, Huang CL, et al', 'A New Model for Predicting Hypothyroidism After Intensity-Modulated Radiotherapy for Nasopharyngeal Carcinoma', 'Front Oncol', '2020', '10', '', '551255', '10.3389/fonc.2020.551255', 'PMC7546200'),
 '28438291': ('Zhai RP, Kong FF, Du CR, et al', 'Radiation-induced hypothyroidism after IMRT for nasopharyngeal carcinoma: Clinical and dosimetric predictors in a prospective cohort study', 'Oral Oncol', '2017', '68', '', '44-49', '10.1016/j.oraloncology.2017.03.005', None),
 '32293496': ('Zhou L, Chen J, Shen W, et al', 'Thyroid V50 is a risk factor for hypothyroidism in patients with nasopharyngeal carcinoma treated with intensity-modulated radiation therapy: a retrospective study', 'Radiat Oncol', '2020', '15', '1', '68', '10.1186/s13014-020-01490-x', 'PMC7087364'),
 '29776390': ('Luo R, Wu VWC, He B, et al', 'Development of a normal tissue complication probability (NTCP) model for radiation-induced hypothyroidism in nasopharyngeal carcinoma patients', 'BMC Cancer', '2018', '18', '1', '575', '10.1186/s12885-018-4348-z', 'PMC5960211'),
 '34504792': ('Shen G, Peng Y, Li J, et al', 'Multivariate NTCP Model of Hypothyroidism After Intensity-Modulated Radiotherapy for Nasopharyngeal Carcinoma', 'Front Oncol', '2021', '11', '', '714536', '10.3389/fonc.2021.714536', 'PMC8421234'),
 '34174518': ('Zhu MY, Wu HJ, Miao JJ, et al', 'Radiation-induced hypothyroidism in patients with nasopharyngeal carcinoma treated with intensity-modulated radiation therapy with or without chemotherapy: Development of a nomogram based on the equivalent dose', 'Oral Oncol', '2021', '120', '', '105378', '10.1016/j.oraloncology.2021.105378', None),
 '40409363': ('Ding J, Yin X, Lin Y, et al', 'Transforming the management of radiotherapy-induced hypothyroidism in nasopharyngeal carcinoma through an Innovative individualized radiation dosage model: A multicenter retrospective analysis', 'Radiother Oncol', '2025', '208', '', '110943', '10.1016/j.radonc.2025.110943', None),
 '28532605': ('Fan CY, Lin CS, Chao HL, et al', 'Risk of hypothyroidism among patients with nasopharyngeal carcinoma treated with radiation therapy: A Population-Based Cohort Study', 'Radiother Oncol', '2017', '123', '3', '394-400', '10.1016/j.radonc.2017.04.025', None),
 '39053589': ('Lian CL, Chen GP, Zhou R, et al', 'Efficacy of Thyroid Hormone Replacement Therapy in Nasopharyngeal Carcinoma Patients with Radiation-Induced Subclinical Hypothyroidism', 'Exp Clin Endocrinol Diabetes', '2024', '132', '11', '614-621', '10.1055/a-2373-0030', None),
 '39800271': ('Lu T, Gao X, Yu Z, et al', "Reducing radiation-induced hypothyroidism by modified delineation of cervical lymphatic drainage area for nasopharyngeal carcinoma treated by intensity-modulated radiation Therapy: 3 years' experience", 'Radiother Oncol', '2025', '204', '', '110713', '10.1016/j.radonc.2025.110713', None),
 '42824063': ('Lui JCF, Lee VHF, Lee FKH, et al', 'Impact of Updated Level IVa Nodal Delineation on Thyroid Dose and Hypothyroidism Risk in Nasopharyngeal Carcinoma', 'Adv Radiat Oncol', '2026', '11', '12', '102178', '10.1016/j.adro.2026.102178', 'PMC13626938'),
 '40575166': ('Xie R, Lu J, Cai Q, et al', 'Thyroid-sparing volume-modulated arc therapy in patients with non-distant metastatic nasopharyngeal carcinoma: a feasibility study', 'Front Oncol', '2025', '15', '', '1443226', '10.3389/fonc.2025.1443226', 'PMC12198196'),
 '8040015': ('Sham J, Choy D, Kwong PW, et al', 'Radiotherapy for nasopharyngeal carcinoma: shielding the pituitary may improve therapeutic ratio', 'Int J Radiat Oncol Biol Phys', '1994', '29', '4', '699-704', '10.1016/0360-3016(94)90556-8', None),
 '40773220': ('Liao Z, Xiong X, Zhao L, et al', 'Bacterial Decolonization With Mupirocin Ointment for Acute Radiation Oral Mucositis Prevention: A Phase 3 Randomized Clinical Trial', 'JAMA Oncol', '2025', '11', '10', '1141-1149', '10.1001/jamaoncol.2025.2361', 'PMC12332761'),
 '41051489': ('Dejonckheere CS, Käsmann L', '[Bacterial decolonization with mupirocin ointment reduces severe radiation-induced oral mucositis in nasopharyngeal carcinoma: results of a randomized phase 3 trial]', 'Strahlenther Onkol', '2026', '202', '1', '109-111', '10.1007/s00066-025-02472-2', None),
 '40122906': ('Wang X, Wu H, Lei F, et al', 'Ulinastatin in the treatment of radiotherapy-induced oral mucositis in locoregionally advanced nasopharyngeal carcinoma: a phase 3 randomized clinical trial', 'Nat Commun', '2025', '16', '1', '2848', '10.1038/s41467-025-57884-6', 'PMC11930952'),
 '34910297': ('Liang L, Liu Z, Zhu H, et al', 'Efficacy and safety of thalidomide in preventing oral mucositis in patients with nasopharyngeal carcinoma undergoing concurrent chemoradiotherapy: A multicenter, open-label, randomized controlled trial', 'Cancer', '2022', '128', '7', '1467-1474', '10.1002/cncr.34074', None),
 '29353657': ('Zheng B, Zhu X, Liu M, et al', 'Randomized, Double-Blind, Placebo-Controlled Trial of Shuanghua Baihe Tablets to Prevent Oral Mucositis in Patients With Nasopharyngeal Cancer Undergoing Chemoradiation Therapy', 'Int J Radiat Oncol Biol Phys', '2018', '100', '2', '418-426', '10.1016/j.ijrobp.2017.10.013', None),
 '27375766': ('Luo Y, Feng M, Fan Z, et al', 'Effect of Kangfuxin Solution on Chemo/Radiotherapy-Induced Mucositis in Nasopharyngeal Carcinoma Patients: A Multicenter, Prospective Randomized Phase III Clinical Study', 'Evid Based Complement Alternat Med', '2016', '2016', '', '8692343', '10.1155/2016/8692343', 'PMC4914730'),
 '20826029': ('Wu SX, Cui TT, Zhao C, et al', 'A prospective, randomized, multi-center trial to investigate Actovegin in prevention and treatment of acute oral mucositis caused by chemoradiotherapy for nasopharyngeal carcinoma', 'Radiother Oncol', '2010', '97', '1', '113-8', '10.1016/j.radonc.2010.08.003', None),
 '30521105': ('Jiang C, Wang H, Xia C, et al', 'A randomized, double-blind, placebo-controlled trial of probiotics to reduce the severity of oral mucositis induced by chemoradiotherapy for patients with nasopharyngeal carcinoma', 'Cancer', '2019', '125', '7', '1081-1090', '10.1002/cncr.31907', None),
 '33841399': ('Xia C, Jiang C, Li W, et al', 'A Phase II Randomized Clinical Trial and Mechanistic Studies Using Improved Probiotics to Prevent Oral Mucositis Induced by Concurrent Radiotherapy and Chemotherapy in Nasopharyngeal Carcinoma', 'Front Immunol', '2021', '12', '', '618150', '10.3389/fimmu.2021.618150', 'PMC8024544'),
 '41853273': ('Huang XT, Feng H, Tan Y, et al', 'Effectiveness of Streptococcus salivarius probiotics on alleviating radiation-induced oral mucositis via inflammatory and microecological modulation: a prospective pragmatic interventional study in nasopharyngeal carcinoma', 'Front Immunol', '2026', '17', '', '1745549', '10.3389/fimmu.2026.1745549', 'PMC12992303'),
 '37350940': ('He LL, Xiao S, Jiang CH, et al', 'A randomized, controlled trial to investigate cognitive behavioral therapy in prevention and treatment of acute oral mucositis in patients with locoregional advanced nasopharyngeal carcinoma undergoing chemoradiotherapy', 'Front Oncol', '2023', '13', '', '1143401', '10.3389/fonc.2023.1143401', 'PMC10282775'),
 '37537945': ('Lv J, Liao S, Li B, et al', 'Scheduling radiotherapy for patients with nasopharyngeal carcinoma in the corresponding time window can reduce radiation-induced oral mucositis: A randomized, prospective study', 'Cancer Med', '2023', '12', '15', '16032-16040', '10.1002/cam4.6252', 'PMC10469752'),
 '34343545': ('Yang G, Feng D, Li F, et al', 'A randomized, controlled phase II trial of maxillofacial and oral massage in attenuating severe radiotherapy-induced oral mucositis and lipid metabolite changes in nasopharyngeal carcinoma', 'Radiother Oncol', '2021', '163', '', '76-82', '10.1016/j.radonc.2021.07.024', None),
 '41878529': ('Xu X, Li F, Xie F, et al', 'A phase II randomized controlled trial of orally administered yeast-derived beta-glucan for alleviating chemoradiotherapy-induced oral mucositis in nasopharyngeal carcinoma patients', 'Front Oncol', '2026', '16', '', '1775554', '10.3389/fonc.2026.1775554', 'PMC13006314'),
 '34989325': ('Yin J, Xie J, Lin J, et al', 'Evaluation of the efficacy of the anti-ulcer oral mucosal protective agent RADoralex in the prevention and treatment of radiation-induced oral mucosal reactions induced during treatment of nasopharyngeal carcinoma', 'Cancer Biol Ther', '2022', '23', '1', '27-33', '10.1080/15384047.2021.2013704', 'PMC8812764'),
 '39811879': ('Yang J, Liu Y, Yao H, et al', 'Effect of Dendrobium Officinale on Radioactive Oral Mucositis of Nasopharyngeal Carcinoma and Changes of Oral Microecology', 'Integr Cancer Ther', '2025', '24', '', '15347354251313524', '10.1177/15347354251313524', 'PMC11733883'),
 '35902936': ('Hamzah MH, Mohamad I, Musa MY, et al', 'Propolis mouthwash for preventing radiotherapy-induced mucositis in patients with nasopharyngeal carcinoma', 'Med J Malaysia', '2022', '77', '4', '462-467', None, None),
 '20574929': ('Lin YS, Lin LC, Lin SW, et al', 'Discrepancy of the effects of zinc supplementation on the prevention of radiotherapy-induced mucositis between patients with nasopharyngeal carcinoma and those with oral cancers: subgroup analysis of a double-blind, randomized study', 'Nutr Cancer', '2010', '62', '5', '682-91', '10.1080/01635581003605532', None),
 '14558957': ('Huang GX, Zhao C, Han F, et al', '[Clinical study in prophylactic use of chinese medicine to prevent chemoradiotherapy induced mucositis in nasopharyngeal carcinoma]', 'Ai Zheng', '2003', '22', '10', '1084-7', None, None),
 '17355792': ('Qin WJ, Luo W, Lin SR, et al', '[Sparing normal oral tissues with individual dental stent in radiotherapy for primary nasopharyngeal carcinoma patients]', 'Ai Zheng', '2007', '26', '3', '285-9', None, None),
 '9192551': ('Shieh SH, Wang ST, Tsai ST, et al', 'Mouth care for nasopharyngeal cancer patients undergoing radiotherapy', 'Oral Oncol', '1997', '33', '1', '36-41', '10.1016/s0964-1955(96)00053-x', None),
 '26163437': ('Xu T, Liu Y, Dou S, et al', 'Weekly cetuximab concurrent with IMRT aggravated radiation-induced oral mucositis in locally advanced nasopharyngeal carcinoma: Results of a randomized phase II study', 'Oral Oncol', '2015', '51', '9', '875-9', '10.1016/j.oraloncology.2015.06.008', None),
 '41973719': ('Leelasawatsuk P, Supanimitjaroenporn P, Rodsom N, et al', 'Effect of intravenous vitamin C administration on chemotherapy-induced adverse events in patients with nasopharyngeal cancer', 'PLoS One', '2026', '21', '4', 'e0346818', '10.1371/journal.pone.0346818', 'PMC13075686'),
 '17650803': ('Song PR, Qiu BS, Wu YT', '[Clinical observation on TCM treatment according to syndrome differentiation in relieving acute radio-reaction in nasopharyngeal carcinoma patients]', 'Zhongguo Zhong Xi Yi Jie He Za Zhi', '2007', '27', '5', '452-5', None, None),
 '41158262': ('Hsieh HY, Yang SN, Lien MY, et al', 'Combination of Danggui Buxue Tang and concurrent chemoradiotherapy improves treatment outcomes by strengthening B cell immunity in patients with nasopharyngeal carcinoma-a double-blind, randomized trial', 'Transl Cancer Res', '2025', '14', '9', '5199-5210', '10.21037/tcr-2025-406', 'PMC12554453'),
 '43115718': ('Li PJ, Hua YH, Chen XZ, et al', 'Pirfenidone for the Prevention of Radiation-Induced Oral Mucositis in Patients With Nasopharyngeal Carcinoma: A Prospective, Open-Label, Single-Arm, Phase II Study', 'MedComm (2020)', '2026', '7', '12', 'e71177', '10.1002/mco2.71177', 'PMC13817428'),
 '35529930': ('Huang J, Kan J, Fan T, et al', 'Efficacy of the Nourishing Yin and Clearing Heat Therapy Based on Traditional Chinese Medicine in the Prevention and Treatment of Radiotherapy-Induced Oral Mucositis in Nasopharyngeal Carcinomas: A Systematic Review and Meta-Analysis of Thirty Randomized Controlled Trials', 'Evid Based Complement Alternat Med', '2022', '2022', '', '4436361', '10.1155/2022/4436361', 'PMC9068295'),
 '37094771': ('Li J, Zhu C, Zhang Y, et al', 'Incidence and Risk Factors for Radiotherapy-Induced Oral Mucositis Among Patients With Nasopharyngeal Carcinoma: A Meta-Analysis', 'Asian Nurs Res (Korean Soc Nurs Sci)', '2023', '17', '2', '70-82', '10.1016/j.anr.2023.04.002', None),
 '40651471': ('Zou SQ, Huang CL, Zhang JJ, et al', 'Association of anti-PD-1 therapy with severe radiation-induced oral mucositis: A retrospective cohort study and validation in the CONTINUUM trial', 'Med', '2025', '6', '10', '100770', '10.1016/j.medj.2025.100770', None),
 '37560248': ('Cai Y, Zhong H, Huang Z', 'Meta-analysis of efficacy of Chinese medicine compound combined with concurrent radiotherapy and chemotherapy in the treatment of locally advanced nasopharyngeal carcinoma', 'Am J Transl Res', '2023', '15', '7', '4439-4453', None, 'PMC10408497'),
 '34177576': ('Wu Z, Wang H, Wu J, et al', 'Investigation on the Efficiency of Chinese Herbal Injections combined with Concurrent Chemoradiotherapy for Treating Nasopharyngeal Carcinoma based on Multidimensional Bayesian Network Meta-analysis', 'Front Pharmacol', '2021', '12', '', '656724', '10.3389/fphar.2021.656724', 'PMC8226160'),
 '40950668': ('Gu Z, Zhang T, Chen X', 'Comparisons of the efficacy of different Chinese medicine injections on immune function in patients with nasopharyngeal carcinoma during combined therapy: a systematic review and network meta-analysis', 'Transl Cancer Res', '2025', '14', '8', '5059-5076', '10.21037/tcr-2025-1479', 'PMC12432771'),
 '25698710': ('Kim W, Lee WB, Lee J, et al', 'Traditional herbal medicine as adjunctive therapy for nasopharyngeal cancer: a systematic review and meta-analysis', 'Integr Cancer Ther', '2015', '14', '3', '212-20', '10.1177/1534735415572881', None),
 '24965419': ('Mao CG, Tao ZZ, Wan LJ, et al', 'The efficacy of traditional Chinese Medicine as an adjunctive therapy in nasopharyngeal carcinoma: a systematic review and meta-analysis', 'J BUON', '2014', '19', '2', '540-8', None, None),
 '19212827': ('Cho WC, Chen HY', 'Clinical efficacy of traditional Chinese medicine as a concomitant therapy for nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Cancer Invest', '2009', '27', '3', '334-44', '10.1080/07357900802392683', None),
 '35037118': ('Zhang Q, Wang Y, Yang S, et al', 'What is the appropriate skin cleaning method for nasopharyngeal cancer radiotherapy patients? A randomized controlled trial', 'Support Care Cancer', '2022', '30', '5', '3875-3883', '10.1007/s00520-022-06835-8', None),
 '39612268': ('Qiu S, Chen A, Li Q, et al', 'Clinical Study of Tuhuanglian Liquid Wet Compress on Acute Radiation Dermatitis of Nasopharyngeal Carcinoma', 'Crit Rev Biomed Eng', '2025', '53', '1', '23-35', '10.1615/CritRevBiomedEng.v53.i1.20', None),
 '24186620': ('Zhong WH, Tang QF, Hu LY, et al', 'Mepilex Lite dressings for managing acute radiation dermatitis in nasopharyngeal carcinoma patients: a systematic controlled clinical trial', 'Med Oncol', '2013', '30', '4', '761', '10.1007/s12032-013-0761-y', None),
 '16330964': ('Mak SS, Zee CY, Molassiotis A, et al', 'A comparison of wound treatments in nasopharyngeal cancer patients receiving radiation therapy', 'Cancer Nurs', '2005', '28', '6', '436-45', '10.1097/00002820-200511000-00005', None),
 '42577173': ('Liao DX, Zhao D, Yang FL, et al', 'Risk factors for severe radiation-induced dermatitis in nasopharyngeal carcinoma patients undergoing radiotherapy', 'Front Oncol', '2026', '16', '', '1851374', '10.3389/fonc.2026.1851374', 'PMC13453732'),
 '43018988': ('Su L, Bai ZG, Liu RQ, et al', 'Early vs Routine Oral Nutritional Supplementation During Concurrent Chemoradiotherapy for Nasopharyngeal Carcinoma: A Randomized Clinical Trial', 'JAMA Oncol', '2026', '', '', '', '10.1001/jamaoncol.2026.4535', 'PMC13760544'),
 '41325872': ('Guan C, Lu T, Zhan C, et al', 'Effects of Nutritional Interventions on Quality of Life in Patients with Nasopharyngeal Carcinoma Undergoing Radiation Therapy Based on Dynamic Nutritional Risk Screening and Assessment: An Open-Label Single-Center Randomized Phase 3 Trial', 'Int J Radiat Oncol Biol Phys', '2026', '125', '3', '795-807', '10.1016/j.ijrobp.2025.11.052', None),
 '33032180': ('Huang S, Piao Y, Cao C, et al', 'A prospective randomized controlled trial on the value of prophylactic oral nutritional supplementation in locally advanced nasopharyngeal carcinoma patients receiving chemo-radiotherapy', 'Oral Oncol', '2020', '111', '', '105025', '10.1016/j.oraloncology.2020.105025', None),
 '30633580': ('Jiang W, Ding H, Li W, et al', 'Benefits of Oral Nutritional Supplements in Patients with Locally Advanced Nasopharyngeal Cancer during Concurrent Chemoradiotherapy: An Exploratory Prospective Randomized Trial', 'Nutr Cancer', '2018', '70', '8', '1299-1307', '10.1080/01635581.2018.1557222', None),
 '33565516': ('Dou S, Ding H, Jiang W, et al', 'Effect of oral supplements on the nutritional status of nasopharyngeal carcinoma patients undergoing concurrent chemotherapy: A randomized controlled Phase II trial', 'J Cancer Res Ther', '2020', '16', '7', '1678-1685', '10.4103/jcrt.JCRT_273_20', None),
 '40811043': ('Hua Y, Zhou S, Xu W, et al', 'The Impact of Whole-Course Immunonutrition Management on Patients With Stage III and IV Nasopharyngeal Carcinoma Undergoing Concurrent Chemoradiotherapy: A Randomized Controlled Trial', 'Nutr Cancer', '2025', '77', '9', '1035-1042', '10.1080/01635581.2025.2528269', None),
 '40814729': ('Fasitasari M, Fatimah-Muis S, Prajoko YW, et al', 'Efficacy of Synbiotic Maintenance Dose on Cancer Cachexia in Advanced Nasopharyngeal Cancer: A Randomized Controlled Trial', 'J Food Sci', '2025', '90', '8', 'e70482', '10.1111/1750-3841.70482', None),
 '37036536': ('Zeng X, Huang X, Wang P, et al', 'The application of the PDCA cycle in the nutritional management of patients with nasopharyngeal carcinoma', 'Support Care Cancer', '2023', '31', '5', '251', '10.1007/s00520-023-07724-4', None),
 '35756497': ('Ge Y', 'Effect of Standardized Nutritional Intervention in Patients with Nasopharyngeal Carcinoma Receiving Radiotherapy Complicated with Diabetes Mellitus', 'Dis Markers', '2022', '2022', '', '6704347', '10.1155/2022/6704347', 'PMC9217529'),
 '34275745': ('Xiao W, Chan CW, Jinnan X, et al', 'Managing the nutrition impact symptom cluster in patients with nasopharyngeal carcinoma using an educational intervention program: A pilot study', 'Eur J Oncol Nurs', '2021', '53', '', '101980', '10.1016/j.ejon.2021.101980', None),
 '32102557': ('Xiang L, Rong JF, Pang HW, et al', 'Nutritional outcomes after radiotherapy target volume reduction for nasopharyngeal cancer: a Phase III trial', 'Future Oncol', '2020', '16', '9', '427-437', '10.2217/fon-2019-0785', None),
 '39367230': ('Zeng H, Zhao W, Zhang X, et al', 'How enteral nutrition modes influence nasopharyngeal carcinoma survivors with late dysphagia after radiotherapy: a randomized controlled study', 'Support Care Cancer', '2024', '32', '10', '702', '10.1007/s00520-024-08912-6', None),
 '37832079': ('He Y, Chen X, Yang T, et al', 'Nutritional intervention for the prognosis of nasopharyngeal carcinoma chemoradiotherapy patients: A meta-analysis', 'Medicine (Baltimore)', '2023', '102', '41', 'e35386', '10.1097/MD.0000000000035386', 'PMC10578778'),
 '42265930': ('Li J, Huang Z, Chair SY', 'Effects of Exercise Interventions on Radiation-Induced Trismus and Dysphagia in Patients With Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis of Randomized Controlled Trials', 'Cancer Nurs', '2026', '', '', '', '10.1097/NCC.0000000000001588', None),
 '42851298': ('Lin Z, Shi H, Tao Y, et al', 'Efficacy and safety of acupuncture for dysphagia after radiotherapy or chemoradiotherapy in patients with nasopharyngeal carcinoma: a systematic review and meta-analysis', 'Front Oncol', '2026', '16', '', '1919320', '10.3389/fonc.2026.1919320', 'PMC13645590'),
 '22762238': ('Long YB, Wu XP', 'A randomized controlled trail of combination therapy of neuromuscular electrical stimulation and balloon dilatation in the treatment of radiation-induced dysphagia in nasopharyngeal carcinoma patients', 'Disabil Rehabil', '2013', '35', '6', '450-4', '10.3109/09638288.2012.697250', None),
 '41805548': ('Wu T, Han T, Zhang X, et al', 'A Telemedicine App for Nonrigid Facial Rehabilitation Training Enhanced by Efficient Fully Convolutional Neural Network With Residual Network (EffiFCNN-ResNet) to Improve Accessibility for Patients With Nasopharyngeal Carcinoma Cancer: Randomized Controlled Trial', 'JMIR Mhealth Uhealth', '2026', '14', '', 'e72560', '10.2196/72560', 'PMC13014076'),
 '27859286': ('Law T, Lee KY, Wong RW, et al', 'Effects of electrical stimulation on vocal functions in patients with nasopharyngeal carcinoma', 'Laryngoscope', '2017', '127', '5', '1119-1124', '10.1002/lary.26243', None),
 '29798149': ('Pi GL, Bi JP, He HP, et al', '[The protective effect of optimized target delineation in intensity modulated radiation therapy on swallowing function in patients with different TNM staging of nasopharyngeal carcinoma]', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi', '2018', '32', '8', '617-620', '10.13201/j.issn.1001-1781.2018.08.015', None),
 '30966802': ('Cetin ZE, Eyigor S, Ozturk K, et al', 'Evaluation of the Effect of Various Radiotherapy Modalities on Swallowing Function in Patients With Nasopharyngeal Cancer', 'Ear Nose Throat J', '2019', '98', '9', '566-570', '10.1177/0145561319840511', None),
 '40773044': ('Hu KH, Lee IP, Tsai SW, et al', 'The Effectiveness of Botulinum Toxin Injection for Cricopharyngeal Dysfunction-Related Dysphagia in Nasopharyngeal Carcinoma Patients', 'Dysphagia', '2026', '41', '1', '179-189', '10.1007/s00455-025-10868-6', None),
 '28487142': ('Wang JJ, Jiang RS, Yen TT, et al', 'Risk factors for recurrent pneumonia in post-irradiated patients with nasopharyngeal carcinoma', 'J Chin Med Assoc', '2017', '80', '9', '558-562', '10.1016/j.jcma.2017.01.006', None),
 '36039334': ('Li H, He Y, Zhuo X, et al', 'Establishment and Validation of a Predictive Model for Radiation-Associated Aspiration Pneumonia in Patients with Radiation-Induced Dysphagia after Nasopharyngeal Carcinoma', 'Behav Neurol', '2022', '2022', '', '6307804', '10.1155/2022/6307804', 'PMC9418526'),
 '18588757': ('Liang KL, Kao TC, Lin JC, et al', 'Nasal irrigation reduces postirradiation rhinosinusitis in patients with nasopharyngeal carcinoma', 'Am J Rhinol', '2008', '22', '3', '258-62', '10.2500/ajr.2008.22.3166', None),
 '24814695': ('Luo HH, Fu ZC, Cheng HH, et al', 'Clinical observation and quality of life in terms of nasal sinusitis after radiotherapy for nasopharyngeal carcinoma: long-term results from different nasal irrigation techniques', 'Br J Radiol', '2014', '87', '1039', '20140043', '10.1259/bjr.20140043', 'PMC4075587'),
 '26740194': ('Feng S, Fan Y, Liang Z, et al', 'Effect of intranasal steroids on rhinosinusitis after radiotherapy for nasopharyngeal carcinoma: clinical study', 'J Laryngol Otol', '2016', '130', '3', '265-71', '10.1017/S0022215115003448', None),
 '22931614': ('Li H, Wang H, Ma Y, et al', '[Clarithromycin combined with tanshinone for rhinosinusal and laryngeal radiation injury in patients with nasopharyngeal carcinoma after radiotherapy]', 'Nan Fang Yi Ke Da Xue Xue Bao', '2012', '32', '8', '1168-70', None, None),
 '41838570': ('Huang C, Sun H, Wen Y, et al', 'Position-Guided Nasopharyngeal Irrigation for Post-Radiotherapy Ulcer Care in Nasopharyngeal Carcinoma', 'J Vis Exp', '2026', '', '228', '', '10.3791/70362', None),
 '40406956': ('Chua NYM, Lau WK, Chui AL, et al', 'Chronic rhinosinusitis in nasopharyngeal carcinoma patients post- IMRT: a meta-analysis', 'Rhinology', '2025', '63', '4', '405-415', '10.4193/Rhin25.095', None),
 '37707613': ('Chen Y, Liu J', 'Traditional Chinese medicine treatment in sinusitis after radiotherapy for nasopharyngeal carcinoma: a systematic review and network meta-analysis', 'Eur Arch Otorhinolaryngol', '2024', '281', '1', '1-11', '10.1007/s00405-023-08221-4', 'PMC10764406'),
 '41354303': ('Li J, Ji Y, Yang Z, et al', 'Nasal irrigation reduces radiation-induced rhinosinusitis in nasopharyngeal carcinoma treated with volumetric modulated arc therapy', 'J Stomatol Oral Maxillofac Surg', '2026', '127', '3', '102677', '10.1016/j.jormas.2025.102677', None),
 '40445072': ('Ding S, Liao CXY, Mak WHB, et al', 'Clinical features and outcomes of skull base osteoradionecrosis in nasopharyngeal carcinoma patients: a systematic review and meta-analysis', 'Rhinology', '2025', '63', '4', '416-430', '10.4193/Rhin25.522', None),
 '29960057': ('Han P, Wang X, Liang F, et al', 'Osteoradionecrosis of the Skull Base in Nasopharyngeal Carcinoma: Incidence and Risk Factors', 'Int J Radiat Oncol Biol Phys', '2018', '102', '3', '552-555', '10.1016/j.ijrobp.2018.06.027', None),
 '42594765': ('Li L, Wang Z, Qin Z, et al', 'Association of glycaemic control with post-radiation nasopharyngeal necrosis in diabetic patients with nasopharyngeal carcinoma', 'Oral Oncol', '2026', '181', '', '108112', '10.1016/j.oraloncology.2026.108112', None),
 '42108516': ('Chang YF, Wang WH, Huang YW, et al', 'Prognostic indicators and microbial landscape of post-radiation nasopharyngeal necrosis in nasopharyngeal carcinoma patients', 'J Chin Med Assoc', '2026', '89', '6', '423-430', '10.1097/JCMA.0000000000001384', 'PMC13286453'),
 '42966810': ('Hwang J, Lee DH, Lim SC', 'Clinical characteristics, management, and long-term outcomes of nasopharyngeal osteoradionecrosis after radiotherapy for nasopharyngeal carcinoma: a single-institution experience', 'Eur Arch Otorhinolaryngol', '2026', '283', '13', '8739-8746', '10.1007/s00405-026-10748-1', None),
 '42988578': ('Xu X, Ong YK, Loh KS', 'Skull Base Osteoradionecrosis in Nasopharyngeal Carcinoma: Long-Term Outcomes of Vascularized Flaps', 'Laryngoscope', '2026', '', '', '', '10.1002/lary.71041', None),
 '16213108': ('Cheng SJ, Lee JJ, Ting LL, et al', 'A clinical staging system and treatment guidelines for maxillary osteoradionecrosis in irradiated nasopharyngeal carcinoma patients', 'Int J Radiat Oncol Biol Phys', '2006', '64', '1', '90-7', '10.1016/j.ijrobp.2005.06.021', None),
 '28862391': ('See Toh YL, Soong YL, Chim YX, et al', 'Dental extractions for preradiation dental clearance and incidence of osteoradionecrosis in patients with nasopharyngeal carcinoma treated with intensity-modulated radiotherapy', 'J Investig Clin Dent', '2018', '9', '2', 'e12295', '10.1111/jicd.12295', None),
 '36127266': ('Liang H, Zhou Y, Xiong W, et al', 'Impact of radiotherapy for nasopharyngeal carcinoma on carotid stenosis risk: a meta-analysis', 'Braz J Otorhinolaryngol', '2022', '88 Suppl 4', 'Suppl 4', 'S98-S107', '10.1016/j.bjorl.2022.03.001', 'PMC9756067'),
 '30935575': ('Liao W, Zheng Y, Bi S, et al', 'Carotid stenosis prevalence after radiotherapy in nasopharyngeal carcinoma: A meta-analysis', 'Radiother Oncol', '2019', '133', '', '167-175', '10.1016/j.radonc.2018.11.013', None),
 '42103101': ('Tan Q, Wang Q, Zhang Y, et al', 'Clinical Heterogeneity and Risk Stratification of Carotid Blowout Syndrome After Definitive Radiation Therapy for Nasopharyngeal Carcinoma', 'Pract Radiat Oncol', '2026', '16', '6', 'e491-e498', '10.1016/j.prro.2026.04.013', None),
 '39373897': ('Chin YC, Lin CC, Lan MY, et al', 'Risk factors of post-irradiation carotid blowout syndrome in patients with nasopharyngeal carcinoma', 'Support Care Cancer', '2024', '32', '10', '706', '10.1007/s00520-024-08905-5', None),
 '24604752': ('Chen KC, Yen TT, Hsieh YL, et al', 'Postirradiated carotid blowout syndrome in patients with nasopharyngeal carcinoma: a case-control study', 'Head Neck', '2015', '37', '6', '794-9', '10.1002/hed.23671', None),
 '38869645': ('Yang A, Duan F, Lan Zao R, et al', 'Clinical and MRI risk factors predicting post-irradiation carotid blowout syndrome in patients with nasopharyngeal cancer', 'Strahlenther Onkol', '2024', '200', '10', '876-881', '10.1007/s00066-024-02247-1', None),
 '34558142': ('Xu X, Ong YK, Loh WS, et al', 'Clinical predictors of internal carotid artery blowout in patients with radiated nasopharyngeal carcinoma', 'Head Neck', '2021', '43', '12', '3757-3763', '10.1002/hed.26869', None),
 '29122618': ('Zhou W, Wan YH, Chen Q, et al', 'Effects of Tai Chi Exercise on Cancer-Related Fatigue in Patients With Nasopharyngeal Carcinoma Undergoing Chemoradiotherapy: A Randomized Controlled Trial', 'J Pain Symptom Manage', '2018', '55', '3', '737-744', '10.1016/j.jpainsymman.2017.10.021', None),
 '33159422': ('Hu Q, Zhao D', 'Effects of resistance exercise on complications, cancer-related fatigue and quality of life in nasopharyngeal carcinoma patients undergoing chemoradiotherapy: A randomised controlled trial', 'Eur J Cancer Care (Engl)', '2021', '30', '1', 'e13355', '10.1111/ecc.13355', None),
 '36562869': ('Wen L, Chen X, Cui Y, et al', 'Effects of Baduanjin exercise in nasopharyngeal carcinoma patients after chemoradiotherapy: a randomized controlled trial', 'Support Care Cancer', '2022', '31', '1', '79', '10.1007/s00520-022-07548-8', None),
 '38981883': ('Zhou S, Zhang Y, Yang G, et al', 'Effect of modified Baduanjin exercise on nutritional status in patients with nasopharyngeal carcinoma: a randomized controlled trial', 'Support Care Cancer', '2024', '32', '8', '498', '10.1007/s00520-024-08646-5', None),
 '40154230': ('Lin N, Zhou X, Wang Y, et al', 'Effect of enhanced recovery after radiotherapy (ERAR) on the quality of life in patients with nasopharyngeal carcinoma after radiotherapy: A randomized controlled trial', 'Oral Oncol', '2025', '164', '', '107269', '10.1016/j.oraloncology.2025.107269', None),
 '35915490': ('Liao T, Qiu L, Zhu J, et al', 'A mHealth-based nursing model for assessing the health outcomes of the discharged patients with nasopharyngeal carcinoma: a pilot RCT', 'BMC Nurs', '2022', '21', '1', '210', '10.1186/s12912-022-00993-0', 'PMC9344690'),
 '29871226': ('Di RQ, Li GW, Zhao YL, et al', '[Effect of smart-phone application on complications of chemoradiotherapy and quality of life in patients with nasopharyngeal carcinoma]', 'Lin Chuang Er Bi Yan Hou Tou Jing Wai Ke Za Zhi', '2017', '31', '3', '215-218', '10.13201/j.issn.1001-1781.2017.03.012', None),
 '26514499': ('Shi RC, Meng AF, Zhou WL, et al', 'Effects of Home Nursing Intervention on the Quality of Life of Patients with Nasopharyngeal Carcinoma after Radiotherapy and Chemotherapy', 'Asian Pac J Cancer Prev', '2015', '16', '16', '7117-21', '10.7314/apjcp.2015.16.16.7117', None),
 '19945106': ('Yang XL, Li HH, Hong MH, et al', 'The effects of Chinese calligraphy handwriting and relaxation training in Chinese Nasopharyngeal Carcinoma patients: a randomized controlled trial', 'Int J Nurs Stud', '2010', '47', '5', '550-9', '10.1016/j.ijnurstu.2009.10.014', None),
 '33784875': ('Liu F, Fu SN, Chen YZ, et al', 'Effects of Cognitive Behavioral Therapy for Depression and Anxiety, Response Rates and Adverse Events in Patients with Locoregional Advanced Nasopharyngeal Carcinoma', 'Integr Cancer Ther', '2021', '20', '', '15347354211006179', '10.1177/15347354211006179', 'PMC8020041'),
 '39813291': ('Yang L, Yu L, Du X, et al', 'Study of PEG-rhG-CSF for the prevention of neutropenia in concurrent chemoradiotherapy for nasopharyngeal carcinoma', 'PLoS One', '2025', '20', '1', 'e0315001', '10.1371/journal.pone.0315001', 'PMC11734975'),
 '40994374': ('Jin T, Jin Q, Hua Y, et al', 'Recombinant Human Thrombopoietin Combined With Avatrombopag for Chemoradiotherapy-Induced Thrombocytopenia in Nasopharyngeal Carcinoma: A Prospective, Randomized Controlled Trial', 'Br J Hosp Med (Lond)', '2025', '86', '9', '1-11', '10.12968/hmed.2025.0641', None),
 '41267197': ('Xiao M, Li J, Xiao CQ, et al', 'Comparison of PICC versus PICC-port in terms of complications and cost-effectiveness in nasopharyngeal carcinoma patients: A randomized controlled trial', 'J Vasc Access', '2026', '27', '3', '1195-1205', '10.1177/11297298251381132', None),
 '43106517': ('Alsamari FA, Alrajhi NM, Aldakheel AA, et al', 'Radiation-Induced Lymphopenia in Nasopharyngeal Carcinoma: Common, Profound, but Prognostically Uncertain', 'Hematol Oncol Stem Cell Ther', '2026', '19', '2', 'e0044', '10.4103/hemoncstem.HEMONCSTEM-D-26-00044', None),
 '25889937': ('Du CR, Ying HM, Kong FF, et al', 'Concurrent chemoradiotherapy was associated with a higher severe late toxicity rate in nasopharyngeal carcinoma patients compared with radiotherapy alone: a meta-analysis based on randomized controlled trials', 'Radiat Oncol', '2015', '10', '', '70', '10.1186/s13014-015-0377-9', 'PMC4464879'),
 '31272262': ('Wang C, Wang F, Min X, et al', 'Toxicities of chemoradiotherapy and radiotherapy in nasopharyngeal carcinoma: an updated meta-analysis', 'J Int Med Res', '2019', '47', '7', '2832-2847', '10.1177/0300060519858031', 'PMC6683919'),
 '18723296': ('Lee AW, Ng WT, Hung WM, et al', 'Major late toxicities after conformal radiotherapy for nasopharyngeal carcinoma-patient- and treatment-related risk factors', 'Int J Radiat Oncol Biol Phys', '2009', '73', '4', '1121-8', '10.1016/j.ijrobp.2008.05.023', None),
 '26485757': ('Ou X, Zhou X, Shi Q, et al', 'Treatment outcomes and late toxicities of 869 patients with nasopharyngeal carcinoma treated with definitive intensity modulated radiation therapy: new insight into the value of total dose of cisplatin and radiation boost', 'Oncotarget', '2015', '6', '35', '38381-97', '10.18632/oncotarget.5420', 'PMC4742007'),
 '36741709': ('Meng L, Teng F, Liu Q, et al', 'Long-term outcomes of nasopharyngeal carcinoma treated with helical tomotherapy using simultaneous integrated boost technique: A 10-year result', 'Front Oncol', '2022', '12', '', '1083440', '10.3389/fonc.2022.1083440', 'PMC9896002'),
 '23576020': ('Chen Y, Sun Y, Liang SB, et al', 'Progress report of a randomized trial comparing long-term survival and late toxicity of concurrent chemoradiotherapy with adjuvant chemotherapy versus radiotherapy alone in patients with stage III to IVB nasopharyngeal carcinoma from endemic regions of China', 'Cancer', '2013', '119', '12', '2230-8', '10.1002/cncr.28049', None),
 '41134501': ('Ong JJH, Koh JEJ, Fu EW', 'Quality of life in nasopharyngeal carcinoma survivors: a systematic review and meta-analysis of longitudinal outcomes', 'Qual Life Res', '2025', '34', '11', '3051-3072', '10.1007/s11136-025-04080-0', None),
 '39236704': ('Chen K, Cai Y, Jiang L, et al', 'Radiotherapy-Related Quality of Life in Nasopharyngeal Carcinoma Patients: A Systematic Review and Meta-Analysis', 'ORL J Otorhinolaryngol Relat Spec', '2024', '86', '5-6', '200-210', '10.1159/000541124', None),
 '34425533': ('Yang Q, Xia L, Lin M, et al', 'The impact of induction chemotherapy on long-term quality of life in patients with locoregionally advanced nasopharyngeal carcinoma: Outcomes from a randomised phase 3 trial', 'Oral Oncol', '2021', '121', '', '105494', '10.1016/j.oraloncology.2021.105494', None),
 '27259317': ('Chen J, Liu P, Wang Q, et al', 'Influence of Intensity-Modulated Radiation Therapy on the Life Quality of Patients with Nasopharyngeal Carcinoma', 'Cell Biochem Biophys', '2015', '73', '3', '731-6', '10.1007/s12013-015-0638-0', None),
 '28515352': ('Pan XB, Huang ST, Chen KH, et al', 'Intensity-modulated radiotherapy provides better quality of life than two-dimensional conventional radiotherapy for patients with stage II nasopharyngeal carcinoma', 'Oncotarget', '2017', '8', '28', '46211-46218', '10.18632/oncotarget.17582', 'PMC5542261'),
 '28152511': ('Pan XB, Huang ST, Chen KH, et al', 'Concurrent chemoradiotherapy degrades the quality of life of patients with stage II nasopharyngeal carcinoma as compared to radiotherapy', 'Oncotarget', '2017', '8', '8', '14029-14038', '10.18632/oncotarget.14932', 'PMC5355159'),
 '24758521': ('Zhao C, Chen J, Yu B, et al', 'Improvement in quality of life in patients with nasopharyngeal carcinoma treated with non-invasive extracorporeal radiofrequency in combination with chemoradiotherapy', 'Int J Radiat Biol', '2014', '90', '10', '853-8', '10.3109/09553002.2014.916579', None),
 '42732821': ('Huang R, Lou J, Li C, et al', 'Risk and prognostic survival analysis of radiation-related second malignant neoplasms following radiotherapy for nasopharyngeal carcinoma: intensity-modulated radiotherapy and two-dimensional radiotherapy', 'Radiother Oncol', '2026', '225', '', '111776', '10.1016/j.radonc.2026.111776', None),
 '37495725': ('Svärd F, Alabi RO, Leivo I, et al', 'The risk of second primary cancer after nasopharyngeal cancer: a systematic review', 'Eur Arch Otorhinolaryngol', '2023', '280', '11', '4775-4781', '10.1007/s00405-023-08144-0', 'PMC10562268'),
 '17237987': ('Scélo G, Boffetta P, Corbex M, et al', 'Second primary cancers in patients with nasopharyngeal carcinoma: a pooled analysis of 13 cancer registries', 'Cancer Causes Control', '2007', '18', '3', '269-78', '10.1007/s10552-006-0101-z', None),
 '32308488': ('Haciislamoglu E, Cinar Y, Eren M, et al', 'Comparison of Radiation-Induced Secondary Malignancy Risk Between Sequential and Simultaneous Integrated Boost for the Treatment of Nasopharyngeal Carcinoma: Intensity-Modulated Radiotherapy versus Volumetric-Modulated Arc Therapy', 'Cancer Manag Res', '2020', '12', '', '2513-2521', '10.2147/CMAR.S244901', 'PMC7152539'),
}


def _t(x):
    return x.replace("&", "&amp;").replace("<", "&lt;")


def c(pmid):
    """Full citation with links."""
    au, ti, jo, yr, vo, iss, pg, doi, _ = C[str(pmid)]
    ref = f"{jo} {yr}" + (f";{vo}" + (f"({iss})" if iss else "") + (f":{pg}" if pg else "") if vo else " (online ahead of print)")
    return f"{_t(au)}. {_t(ti)}. {_t(ref)}." + sp(PL(ti, au.split()[0], yr, pmid=pmid, doi=doi)) + "."


def x(pmid, label, title, first, year):
    """Short link for papers added after the coverage check."""
    return GR(label, title, first, year, pmid=pmid)


def l(pmid):
    """Short link for grouped entries: 'Surname, Journal Year'."""
    au, ti, jo, yr = C[str(pmid)][:4]
    return GR(_t(f"{re.split(r' [A-Z]+(?:,|$)', au)[0]}, {jo} {yr}"), ti, au.split()[0], yr, pmid=pmid)


def ab(pmid):
    au, _, _, yr = C[str(pmid)][:4]
    return (f"PubMed abstract ({re.split(r' [A-Z]+(?:,|$)', au)[0]} {yr})", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def ft(pmid):
    au, _, _, yr = C[str(pmid)][:4]
    return (f"PMC full text ({re.split(r' [A-Z]+(?:,|$)', au)[0]} {yr})", f"https://pmc.ncbi.nlm.nih.gov/articles/{C[str(pmid)][8]}/")


CHOWL = GR("Chow, Radiother Oncol 2019", "Radiation-induced hypoglossal nerve palsy after definitive radiotherapy for nasopharyngeal carcinoma: Clinical predictors and dose-toxicity relationship", "Chow", 2019, pmid=31252300)
SET = "after:Side_Effect_Trials"




# ================================================================== dose table

_ROWS = [
    # organ, constraint as stated by the source, risk figures, source
    ("Temporal lobe", "D0.5cc: tolerance dose 65.06 Gy (5% at 5 years); 89.75 Gy (50%)", "8,194 patients, IMRT; injury in 12.1%", 33484752),
    ("Temporal lobe", "Dmax above 72 Gy and D1cc above 62 Gy: higher risk of necrosis", "systematic review, 30 studies; mean crude incidence about 14%", 38537680),
    ("Temporal lobe", "D1cc 62.83 Gy in 2 Gy equivalents (5%); 77.58 Gy (50%)", "351 patients, 5-year injury-free 91.3%", 25658039),
    ("Temporal lobe", "Dmax 69.0 Gy, D1cc 62.8 Gy (5%); 82.1 and 80.9 Gy (50%)", "132 patients", 27210263),
    ("Temporal lobe", "D2cc 60.3 Gy (5% at 5 years); 76.9 Gy (50%)", "695 patients; injury in 8.5%", 29473319),
    ("Temporal lobe", "Dmax below 68 Gy or D1cc below 58 Gy: relatively safe", "870 patients; no injury below Dmax 64 Gy or D1cc 52 Gy; about 2.5% more per extra Gy", 22857858),
    ("Temporal lobe", "V40 below 10% or below 5 cc: 5-year necrosis under 5%; V40 of 15% or 10 cc or more: over 20%", "259 patients analysed", 23336282),
    ("Temporal lobe, T4", "D1cc 71.14 Gy or less and V20 42.22 cc or less", "506 T4 patients; 5-year injury 13.2%", 30736809),
    ("Temporal lobe, second course of IMRT", "summed D1.5cc in 2 Gy equivalents 65.26 Gy (5%); 125.25 Gy (50%)", "78 patients; injury in 33.3%", 38873258),
    ("Temporal lobe, carbon ion re-irradiation", "second-course D0.5cc 34.27 Gy (RBE) (5%); 78.53 Gy (RBE) (50%)", "89 patients; injury in 30.3%", 42434735),
    ("Hypoglossal nerve", "D1cc below 74 Gy in 2 Gy equivalents: palsy 2.4% vs 20.8% at or above it", "797 patients, median 8.1 years; palsy in 8.7%", "chow"),
    ("Optic nerves and chiasm, T4", "maximum dose cut-off 70.77 Gy for optic neuropathy", "256 T4 patients; no grade 3-5 neuropathy", 33692949),
    ("Cochlea", "mean dose 35 Gy or less", "Delphi consensus 2026 (Level II; 46.7% agreement)", 42972536),
    ("Tympanic cavity (middle ear)", "mean dose 34 Gy or less", "Delphi consensus 2026 (Level II)", 42972536),
    ("Internal auditory canal", "mean dose 45 Gy or less", "Delphi consensus 2026 (Level III)", 42972536),
    ("Internal auditory canal, middle ear, Eustachian tube", "canal Dmax 42.13 Gy, Dmean 32.71 Gy (sensorineural loss at 4 kHz); middle ear Dmax 44.27 Gy, Dmean 29.28 Gy, Eustachian tube Dmax 57.23 Gy (conductive loss at 4 kHz): higher risk above", "117 ears, 5 years", 30870056),
    ("Inner ear, internal auditory canal", "inner ear V45 below 50% and/or canal V50 below 40% (any hearing impairment); canal Dmin below 44 Gy and/or V60 below 40% (severe)", "588 adolescents and young adults; impairment in 39.5%", 37926330),
    ("Cochlea", "constraint 40 Gy vs 44 Gy: severe late high-frequency loss 14% vs 25%", "81 patients, 90 ears late", 34772581),
    ("Thyroid", "V40 85% or less", "tested in a randomised trial: subclinical hypothyroidism 19.6% vs 41.3%", 37626342),
    ("Thyroid", "mean dose 45 Gy or less", "hypothyroidism 2% vs 61% above 45 Gy; 200 patients", 37996086),
    ("Thyroid", "volume spared from 60 Gy (VS60) 10 cm3 or more; VS45 5 cm3 or more", "149 patients; VS60 confirmed in 178 patients of a phase III trial (" + "{29750261}" + ")", 27235379),
    ("Thyroid", "V25 60% or less, V35 55% or less, V45 45% or less", "345 patients; 2-year hypothyroidism 13.2% when met vs 25.8% overall", 31560840),
    ("Oral cavity / mucosa", "oral cavity V30 above 73.155% or mucosal surface V50 above 14.32%: grade 3 or higher acute mucositis more likely", "92 patients; grade 3+ in 20.7%", 28738294),
    ("Nasopharyngeal mucosa, first course", "D0.5cc 80.20 Gy in 2 Gy equivalents; V110% (77 Gy) of the planning target volume under 0.2%", "5,798 patients; necrosis in 0.89%", 40301785),
    ("Nasopharyngeal mucosa, two courses", "summed D80 of 137.035 Gy in 2 Gy equivalents", "363 re-irradiated patients; ulcer in 29", 37995006),
]


def _row(o, d, r, p):
    r = re.sub(r"\{(\d+)\}", lambda m: l(m[1]), r)
    s = CHOWL if p == "chow" else l(p)
    return f"<tr><td>{o}</td><td>{d}</td><td>{r}</td><td>{s}</td></tr>"


DOSES = HTML(SET, "<h4>Dose constraints and dose-response in nasopharyngeal carcinoma patients</h4>"
    "<p>Values as each source states them; most come from retrospective series, and only the thyroid V40 limit was tested in a randomised trial. "
    "Percentages in brackets are the modelled complication probability. The endpoint is mostly injury seen on MRI, not symptoms. Details are in the boxes below.</p>"
    '<table class="wikitable"><tr><th>Organ</th><th>Constraint or tolerance dose</th><th>Evidence</th><th>Source</th></tr>'
    + "".join(_row(*x) for x in _ROWS) + "</table>")

# ================================================================== temporal lobe

BEV = E("Bevacizumab for brain necrosis (China; NCT01621880)", "bevacizumab vs corticosteroids, radiation-induced brain necrosis after radiotherapy for NPC", [
    "Multicentre open-label randomised trial; 121 screened, 112 entered. Bevacizumab 5 mg/kg every 2 weeks for 4 cycles vs methylprednisolone 500 mg/day for 3 days, tapered, then prednisone 10 mg/day, 2 months in total. Primary endpoint: response at 2 months (MRI and symptoms).",
    c(29885994),
    "Response 65.5% vs 31.5% (p less than 0.001); clinical improvement 62.1% vs 42.6% (p=0.039).",
    "Mean fall in necrosis volume: contrast-enhanced T1 25.5% vs 5.0%; FLAIR 51.8% vs 19.3%.",
    "Within 6 months necrosis recurred in 14 vs 13 patients. Hypertension was the most frequent adverse event of bevacizumab (20.6%).",
    "Conclusion: bevacizumab gave better symptom relief and radiographic response than corticosteroids.",
], read=[ab(29885994)], tags=[ABS])

BEVLOW = E("Bevacizumab dose (China; NCT03908502)", "2.5 mg/kg vs 5 mg/kg, brain necrosis after radiotherapy for NPC", [
    "Cohort of 195 patients, not randomised; propensity-matched sensitivity analysis. Primary outcome: response at 8 weeks (oedema at least 25% smaller without worse symptoms).",
    c(40616328),
    "Response 84.8% (low dose) vs 73.6% (5 mg/kg); adjusted OR 3.06 (95% CI 0.89-10.52), p=0.077.",
    "Adverse events 21.2% vs 55.8%; adjusted OR 0.22 (95% CI 0.09-0.54), p=0.001. (The abstract prints the pair in the opposite order but states that events were less common with the low dose.)",
], read=[ab(40616328)], tags=[ABS, "Cohort study"])

EDAR = E("Edaravone (China; NCT01865201)", "edaravone plus steroids vs steroids alone, brain necrosis after radiotherapy for NPC", [
    "Randomised trial 2009-2012; 154 enrolled, 137 analysed. Edaravone 30 mg IV twice daily for 2 weeks. Primary endpoint: MRI response at 3 months.",
    c(25142813),
    "Oedema smaller by 25% or more: 55.6% vs 35.4% (p=0.025). Neurological improvement (LENT/SOMA): 61.1% vs 38.5% (p=0.006).",
    "Conclusion: adding edaravone to steroids might improve outcome.",
], read=[ab(25142813), ft(25142813)])

THAL = E("Thalidomide for radiation-induced brain injury (China; NCT03208413)", "single arm, after radiotherapy for head and neck cancer", [
    "Phase II, 58 patients; primary outcome: less oedema on MRI. There was no control group. The university report does not say how many had NPC.",
    "A phase 2 study of thalidomide for the treatment of radiation-induced blood-brain barrier injury. Sci Transl Med 2023." + sp(PL("A phase 2 study of thalidomide for the treatment of radiation-induced blood-brain barrier injury", "Cheng", 2023, pmid=36812346, doi="10.1126/scitranslmed.abm6543")) + ".",
    "MRI response 27 of 58 (46.6%, 95% CI 33.3-60.1%); LENT/SOMA improvement 43.1%; better cognition on MoCA 62.1%.",
], read=[("Sun Yat-sen University news page", "https://www.sysu.edu.cn/sysuen/info/1012/1851.htm")], tags=[SA2])

TLNTP = E("Registry NTCP model (China)", "temporal lobe injury after IMRT", [
    "Retrospective, 8,194 patients, median follow-up 66.8 months; injury on MRI in 12.1% (989), median latency 36 months.",
    c(33484752),
    "D0.5cc was the best single dose parameter (AUC 0.799). Tolerance dose for 5% and 50% risk at 5 years: 65.06 Gy (95% CI 64.19-65.92) and 89.75 Gy (87.39-92.11).",
    "Adding age and T stage improved prediction (C-index 0.775 vs 0.73 in the test set).",
], read=[ab(33484752)], tags=[ABS, RETRO])

TLMA = E("Dose parameters and temporal lobe necrosis: systematic review and meta-analysis", "3D conformal RT, IMRT or VMAT for NPC", [
    "30 studies published up to July 2023, median follow-up 28-110 months.",
    c(38537680),
    "Crude incidence 2.3% to 47.3%, on average about 14%. Dmax above 72 Gy and D1cc above 62 Gy went with a higher risk.",
], read=[ab(38537680)], tags=[ABS, META])

TLSER = E("Other dose-response series of temporal lobe injury", "IMRT for NPC; one line each", [
    l(25658039) + ": 351 patients, median 76 months, injury 8.3%. Only D1cc was independent; tolerance 62.83 Gy (95% CI 59.68-65.97) for 5% and 77.58 Gy (74.85-80.32) for 50%, in 2 Gy equivalents. An erratum was published in 2025.",
    l(27210263) + ": 132 patients; Dmax 69.0 and 82.1 Gy, D1cc 62.8 and 80.9 Gy for 5% and 50%.",
    l(29473319) + ": 695 patients, median 73 months, injury 8.5%. D2cc 60.3 and 76.9 Gy for 5% and 50%; fraction size, T stage and chemotherapy were also independent factors.",
    l(22857858) + ": 870 patients, injury 4.6% (T1-2 none, T3 3.1%, T4 13.4%); 5-year risk under 5% with Dmax 64-68 Gy or D1cc 52-58 Gy.",
    l(23336282) + ": necrosis under 5% at 5 years with V40 below 10% or 5 cc.",
    l(23978128) + ": 20 patients with one-sided injury; D0.5cc cut-off 69 Gy.",
    l(25066214) + ": 43 cases and 43 controls; V45 below 15.1 cm3 was relatively safe against large lesions (over 5 cm3).",
    l(30736809) + ": 506 T4 patients, median 40.1 months; D1cc above 71.14 Gy raised the risk 7.920-fold and V20 above 42.22 cc 3.123-fold.",
    l(30866964) + ": 256 training and 493 test patients; model of D0.5cc and D10, C-index 0.685 (95% CI 0.6048-0.765).",
    l(33868994) + ": 220 patients; half-brain contouring varied less than temporal lobe contouring. Half-brain D1.2cc 58.7 and 80.0 Gy for 5% and 50% at 5 years.",
    l(30220323) + ": 4,186 patients, injury in 188; larger oedema volume predicted enhancement and necrosis.",
], read=[("PubMed abstracts (linked above)", "https://pubmed.ncbi.nlm.nih.gov/25658039/"), ft(33868994)], tags=[ABS, RETRO])

TLT4 = E("Overlap-adapted prescription in T4 disease (China; NCT03539250)", "66 Gy vs 70 Gy to the part of the target that overlaps the temporal lobe", [
    "Prospective cohort with a contemporaneous comparator, not randomised; 361 patients with T4N0-3M0 NPC, 2018-2022 (104 vs 257). The overlap of target and temporal lobe planning risk volume got 66 Gy instead of 70 Gy as a simultaneous integrated boost.",
    c(42628876),
    "5-year temporal lobe injury 23.2% vs 36.2% (p=0.019); HR 0.56 (95% CI 0.34-0.94). The fall in symptomatic injury was not significant.",
    "5-year local relapse-free survival 92.3% vs 89.6% (p=0.577); OS 84.7% vs 84.4%. No marginal recurrence was confined to the 66 Gy subvolume.",
], read=[ab(42628876)], tags=[ABS, "Prospective cohort"])

TLTECH = E("Technique and temporal lobe injury", "retrospective comparisons", [
    l(41507960) + ": helical tomotherapy vs conventional IMRT, 286 matched pairs; 5-year injury 18.1% vs 31.7% (p=0.011).",
    l(42945740) + ": 79 proton vs 177 photon patients; 5-year brain necrosis 9.7% vs 5.2% (p=0.2342), grade 2 or higher 4.7% vs 2.5%. T4 disease raised the hazard (HR 8.48, 95% CI 1.83-39.30).",
    l(21300460) + ": natural history of 174 patients with temporal lobe necrosis, 1990-2008. 5-year survival free of grade 4 complications 54.1%, OS 35.4%; pulsed IV steroids gave a better clinical response than oral steroids but no longer complication-free survival.",
], read=[ab(41507960), ab(42945740), ab(21300460)], tags=[ABS, RETRO])

TL = S(SET, "Temporal lobe injury and brain necrosis", [BEV, BEVLOW, EDAR, THAL, TLNTP, TLMA, TLSER, TLT4, TLTECH],
       intro="Bevacizumab gave more responses than corticosteroids in a randomised trial; the risk of injury follows the dose to small hot volumes (D0.5cc to D2cc) of the temporal lobe.")

# ================================================================== nerves, cognition

HYPO = E("Hypoglossal nerve palsy (Hong Kong)", "dose-response after definitive IMRT for NPC", [
    "Retrospective, 797 patients treated 2003-2011, median follow-up 8.1 years; 330 nerves contoured.",
    "Chow JCH, Cheung KM, Au KH, et al. Radiation-induced hypoglossal nerve palsy after definitive radiotherapy for nasopharyngeal carcinoma: clinical predictors and dose-toxicity relationship. Radiother Oncol 2019;138:93-98." + sp(PL("Radiation-induced hypoglossal nerve palsy after definitive radiotherapy for nasopharyngeal carcinoma: Clinical predictors and dose-toxicity relationship", "Chow", 2019, pmid=31252300)) + ".",
    "Palsy in 69 patients (8.7%). D1cc was the best predictor (AUC 0.826); risk 2.4% below vs 20.8% at or above 74 Gy in 2 Gy equivalents (p less than 0.001).",
    "Higher dose, diabetes, advanced T stage and involvement of the nerve canal were independent factors. The authors propose D1cc below 74 Gy as a planning limit.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/31252300/"), ("BVS record", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-31252300")], tags=[ABS, RETRO])

OPTIC = E("Relaxed optic constraints in T4 disease (China)", "near-maximum dose (D2%) to optic structures above vs up to 55 Gy", [
    "Retrospective, 256 T4 patients treated with IMRT 2009-2013; median follow-up 87 vs 83 months.",
    c(33692949),
    "5-year local recurrence-free survival 92.0% vs 84.0% (p=0.043); OS 81.6% vs 79.4% (p=0.586). No grade 3-5 optic neuropathy and no difference in its incidence (p=0.958); maximum dose cut-off 70.77 Gy.",
], read=[ab(33692949)], tags=[ABS, RETRO])

PREG = E("Pregabalin for neuropathic pain after radiotherapy (China; NCT01869569)", "pregabalin vs placebo, head and neck cancer", [
    "Randomised, 128 patients. Not limited to NPC; the source does not give the share of NPC.",
    "Effect of pregabalin on radiotherapy-related neuropathic pain in patients with head and neck cancer: a randomized controlled trial. J Clin Oncol." + sp(PL("Effect of Pregabalin on Radiotherapy-Related Neuropathic Pain in Patients With Head and Neck Cancer: A Randomized Controlled Trial", "Jiang", 2019, pmid=30457920)) + ".",
    "Mean fall in pain score at 16 weeks 2.44 vs 1.58; adjusted difference 0.87 (95% CI 0.30-1.44), p=0.003.",
    "At least 30% relief 59.4% vs 32.8% (p=0.006); at least 50% relief 29.7% vs 7.8% (p=0.003). Adverse events 54.7% vs 45.3% (p=0.29).",
], read=[("Institut national du cancer (France), abstract", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-391/effect-of-pregabalin-on-radiotherapy-related-neuropathic-pain-in-patients-with-head-and-neck-cancer-a-randomized-controlled-trial")], tags=[ABS])

COG = E("Cognition and motor function", "small trials and cohorts; one line each", [
    l(32294652) + ": randomised, 60 patients with radiation brain injury; vinpocetine plus dexamethasone vs dexamethasone for 14 days gave a higher Mini-Mental State score (no figures in the abstract).",
    l(37619657) + ": systematic review, 20 studies, 1,308 head and neck patients, none randomised. Most found worse cognition than controls from 12 months on, mainly memory and language; the deficit appeared related to dose to hippocampus, temporal lobe and cerebellum.",
    l(42503714) + ": single arm, 37 patients, hippocampal D40 below 15 Gy; anxiety 0% at the end of radiotherapy vs 30.8% in historical controls (p=0.001), no significant fall in Mini-Mental State score at 6 months.",
    l(43038651) + ": 190 survivors, median 7.0 years after IMRT; 22.1% scored 2 or more standard deviations below the norm with the dominant hand. Linked to T category, dose to the precentral gyrus and cumulative cisplatin.",
], read=[ab(32294652), ab(37619657), ab(42503714), ab(43038651)], tags=[ABS])

VISTCM = E("Other small or predictive studies of nerves and eyes", "one line each", [
    l(14571612) + ": randomised, 35 patients; a Chinese herbal recipe during radiotherapy prevented the longer latency of visual evoked potentials seen after radiotherapy alone.",
    l(43175101) + ": meta-analysis, 10 studies of retinal imaging after radiotherapy; lower macular capillary density, but no pooled outcome stayed significant after small-sample adjustment (very low certainty).",
    l(35117184) + ": planning study, 50 patients; modelled lower cranial nerve complications 59.98% with RTOG vs 51.62% with reduced target volumes.",
    l(37858458) + ": planning study, 20 patients; with contouring and a constraint, dose to the hypoglossal nerve could be brought below 70 Gy.",
], read=[ab(14571612), ab(43175101), ab(35117184), ab(37858458)], tags=[ABS])

NERVE = S(SET, "Cranial nerves, neuropathic pain and cognition", [HYPO, OPTIC, PREG, COG, VISTCM],
          intro="No randomised trial has tested nerve or hippocampal sparing in NPC; the hypoglossal nerve has the clearest dose-response.")

# ================================================================== hearing

HEARG = G(SET, "Guideline: Hearing loss after radiotherapy, Delphi consensus, China 2026", [
    ("Contouring:", "outline the tympanic cavity and the cochlea as organs at risk", "Level I"),
    ("Contouring:", "outline the internal auditory canal", "Level II"),
    ("Dose:", "mean dose to the tympanic cavity 34 Gy or less", "Level II"),
    ("Dose:", "mean dose to the cochlea 35 Gy or less; only 46.7% of the panel voted for it and the text says that there was no consensus on the best threshold", "Level II"),
    ("Dose:", "mean dose to the internal auditory canal 45 Gy or less", "Level III"),
    ("Assessment:", "otoscopy, pure-tone audiometry and tympanometry before radiotherapy and at each review", "Level I"),
    ("Follow-up:", "every 3 months in the first 1-2 years, every 6 months in years 3-5, then yearly", "Level II"),
    ("Conductive loss, first step:", "nasal irrigation, Eustachian tube insufflation and the Valsalva manoeuvre", "Level I"),
    ("Otitis media with effusion:", "if conservative care fails, a stepwise choice of tympanocentesis, myringotomy or ventilation tube", "Level I"),
    ("Myringotomy:", "for effusion lasting 3 months or more, or recurring after 3 or more punctures or medical treatment", "Level II"),
    ("Sensorineural loss:", "corticosteroids or hyperbaric oxygen may be considered for mild to moderate loss", "Level III"),
    ("Bilateral severe to profound loss:", "early cochlear implantation when hearing aids help little", "Level I"),
], "19 Chinese experts, two-round Delphi survey (August-October 2025) combined with GRADE; 15 completed the second round. Level I = at least 75% agreement with grade A-B literature; Level II = at least 75% with grade C-D, or less than 75% with A-B; Level III = less than 75% with C-D. "
   + c(42972536) + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13726270/", "PMC full text") + ".")

TUBES = E("Ventilation tubes: randomised trials", "adds to the Hong Kong 2002 trial below", [
    l(3281542) + ": Hong Kong, randomised, 115 patients. Hearing improved with tubes (smaller air-bone gap, p less than 0.01), while controls developed a larger conductive loss and a slight sensorineural loss (p less than 0.01); tinnitus improved with tubes.",
    l(12512893) + ": the 2002 trial below; its abstract adds that both groups had a smaller air-bone gap after radiotherapy and that tubes had no harmful effect on hearing up to 4 years. The number of patients is not in the abstract.",
    l(12838861) + ": China, randomised, 58 patients with effusion before radiotherapy (51 evaluated at 6 months). Nasal cleansing plus tympanic puncture vs myringotomy or tube: effective in 82.1% vs 57.1% (p less than 0.05); complications 3.6% vs 28.6% (p less than 0.05).",
    l(23937016) + ": China, tympanostomy tube to prevent effusion after radiotherapy; no abstract, results not read.",
    x(28540514, "Charusripan, Eur Arch Otorhinolaryngol 2017", "The effectiveness of myringotomy and ventilation tube insertion versus observation in post-radiation otitis media with effusion", "Charusripan", 2017) + ": Thailand, randomised, 43 patients with effusion that persisted after radiotherapy, tube vs observation. Mean air conduction threshold 38.15 vs 52.04 dB (p=0.01), air-bone gap 9.30 vs 27.30 dB (p less than 0.001); complications in 10%; effusion returned in all 6 patients whose tube fell out.",
    x(18818551, "Xu, Laryngoscope 2008", "The treatment for postirradiation otitis media with effusion: a study of three methods", "Xu", 2008) + ": quasi-randomised, 96 patients (135 ears). Cured at 2 years: puncture and aspiration 37.8%, fenestration 46.7%, grommet 51.1%; chronic suppurative otitis media 4.4%, 6.7% and 11.1%.",
], read=[ab(3281542), ab(12512893), ab(12838861)], tags=[ABS])

OMEMA = E("Otitis media with effusion after radiotherapy: meta-analysis", "observational studies in NPC", [
    "8 studies, 10 cohorts, search to 23 April 2025; random effects.",
    c(41923272),
    "Overall risk difference after radiotherapy 0.08 (95% CI 0.01-0.15). In ears free of effusion before treatment, new effusion 0.18 (-0.06 to 0.42).",
    "By technique: 2D 0.18 (95% CI -0.24 to 0.60), 3D conformal 0.18 (-0.13 to 0.49), IMRT 0.19 (0.01-0.27). Chemotherapy and stage showed no significant association.",
], read=[ab(41923272)], tags=[META])

HEARRCT = E("Other randomised studies on hearing", "one line each", [
    l(23937010) + ": 60 patients, standardised myrtol 0.3 g three times daily for 3 months vs nothing; effusion after radiotherapy 23.33% vs 56.67% (p less than 0.01).",
    l(26112091) + ": 36 patients; TPF induction then carboplatin chemoradiotherapy vs conventional concurrent chemoradiotherapy. Sensorineural loss at speech frequencies 10% vs 50% (p=0.0027).",
    l(26309227) + ": not randomised, 53 patients; IV methylprednisolone for 14 days during radiotherapy went with better hearing thresholds at 1 year.",
    x(16622266, "Low, J Clin Oncol 2006", "Sensorineural hearing loss after radiotherapy and chemoradiotherapy: a single, blinded, randomized study", "Low", 2006) + ": Singapore, blinded, randomised, 115 evaluated; concurrent and adjuvant cisplatin with RT vs RT alone. Hearing was worse with cisplatin at 0.5-2 kHz at 1 year (p=0.001) and 2 years (p=0.03), and at 4 kHz at every visit; the authors ask for separate inner ear limits when chemotherapy is given.",
], read=[ab(23937010), ab(26112091), ab(26309227)], tags=[ABS])

HEARDOSE = E("Dose-response series for hearing", "one line each", [
    l(37926330) + ": 588 adolescents and young adults, IMRT, median 103.4 months; hearing impairment 39.5%, severe 29.7%. Suggested limits: inner ear V45 below 50% and/or internal auditory canal V50 below 40%; for severe loss, canal minimum dose below 44 Gy and/or V60 below 40%. Corrigenda were published in 2025 and 2026.",
    l(30870056) + ": 70 patients, 117 ears, 5 years after IMRT; high-frequency sensorineural loss 35.9%, conductive loss 18.80%. Thresholds are in the table above.",
    l(34772581) + ": 81 patients; each extra 10 Gy mean dose to inner ear or cochlea raised the 4 kHz threshold by 5-6 dB. Cisplatin raised late high-frequency loss (OR 3.74, 95% CI 1.1-12.3). No severe late loss after radiotherapy alone.",
    l(40620689) + ": 229 patients; cochlea dose above 43 Gy, age over 50 and advanced T stage raised sensorineural loss; cochlea dose above 44 Gy raised middle ear effusion.",
    l(21333025) + ": 68 patients, 134 ears; internal auditory canal mean dose above 50 Gy, RR 2.02 (95% CI 1.01-4.03) for 4 kHz loss.",
    l(12413668) + ": systematic review 2002 (NPC and parotid irradiation); loss of 10 dB or more at 4 kHz in 42% (+/- 3%).",
    l(42811759) + ": systematic review of cochlear implants after NPC radiotherapy, 12 studies, 69 ears; audiometric improvement in 91.3% (95% CI 73.1-98.8), no postoperative complication in 96.5%.",
], read=[ab(37926330), ab(30870056), ab(34772581), ab(40620689), ab(21333025), ab(12413668), ab(42811759)], tags=[ABS, RETRO])

HEAR = S(SET, "Hearing loss and otitis media", [TUBES, OMEMA, HEARRCT, HEARDOSE],
         intro="Trials of ventilation tubes disagree; dose to cochlea, middle ear and internal auditory canal, and cisplatin, drive hearing loss.")

# ================================================================== xerostomia

ACU3 = E("True vs sham acupuncture, phase III (USA and China; NCT01266044)", "acupuncture during radiotherapy vs sham vs standard care, mainly oropharyngeal or nasopharyngeal carcinoma", [
    "Randomised, 2 centres (MD Anderson; Fudan University, Shanghai); 399 randomised, 339 analysed (112, 115, 112). The share of NPC is not stated in the source as read. Xerostomia Questionnaire at 12 months (lower is better).",
    "Garcia MK, Meng Z, Rosenthal DI, et al. Effect of true and sham acupuncture on radiation-induced xerostomia among patients with head and neck cancer: a randomized clinical trial. JAMA Netw Open 2019;2(12):e1916910." + sp(PL("Effect of True and Sham Acupuncture on Radiation-Induced Xerostomia Among Patients With Head and Neck Cancer: A Randomized Clinical Trial", "Garcia", 2019, pmid=31808921, doi="10.1001/jamanetworkopen.2019.16910")) + ".",
    "Score at 12 months: true 26.6, sham 31.3, standard care 34.8; true vs standard p=0.001, true vs sham p=0.06.",
    "Clinically significant xerostomia (score above 30): 34.6% vs 47.8% vs 55.1% (p=0.009).",
    "Shanghai patients alone: 22.7% vs 46.4% vs 48.7% (p=0.003); true acupuncture differed from sham only there.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6902763/")])

ACU2 = E("Earlier acupuncture trials in NPC (Shanghai)", "acupuncture 3 times a week during radiotherapy", [
    l(22072272) + ": randomised, 86 patients (40 acupuncture, 46 standard care); clinically significant xerostomia at 6 months RR 0.38 (95% CI 0.19-0.76), more saliva flow.",
    l(22285177) + ": sham-controlled feasibility trial, 23 patients; lower xerostomia scores from week 3 (RR 0.28 at week 6, 95% CI 0.10-0.79), no difference in saliva flow.",
], read=[ab(22072272), ft(22072272), ab(22285177), ft(22285177)])

SPLS = E("Superficial parotid lobe-sparing IMRT (China; NCT05020067)", "vs conventional IMRT", [
    "Randomised phase II, 90 enrolled, 82 analysed (42 vs 40). Primary endpoint: xerostomia at 12 months.",
    c(35817320),
    "Xerostomia at 12 months 83.4% vs 95.0% (p=0.007), grade 3 0% vs 12.5% (p less than 0.001). Unstimulated flow 0.67 vs 0.35 of baseline, stimulated 0.66 vs 0.32. Change in questionnaire score similar (p=0.194).",
    "3-year locoregional relapse-free survival 92.5% vs 90.9%; OS 88.9% vs 88.2%.",
], read=[ab(35817320)], tags=[ABS, RP2])

PWH15 = E("Prince of Wales Hospital, 15-year follow-up", "IMRT vs 2D radiotherapy, early-stage NPC", [
    "Update of the Prince of Wales trial below. 21 surviving patients assessed (10 IMRT, 11 2D), median follow-up 15.5 years.",
    c(33576030),
    "Grade 2 or higher xerostomia 20% vs 90% (p=0.001); better EORTC dry mouth score (p=0.02) but no difference in the xerostomia questionnaire.",
    "15-year OS 81.5% vs 53.8% (p=0.06); symptomatic late complications more frequent after 2D.",
], read=[ab(33576030)], tags=[ABS])

GLAND = E("Submandibular gland transfer (China)", "transfer to the submental area and shielding before conventional 2D radiotherapy vs no transfer", [
    "Randomised, 65 patients (32 vs 33); nasopharynx 65-75 Gy in 2 Gy fractions.",
    c(24555575) + " Same trial in Chinese: " + l(23700804) + ".",
    "At 60 months moderate or severe xerostomia 15.4% vs 76.9% (p less than 0.001); 5-year survival 81.3% vs 78.8% (p=0.806).",
    "A non-randomised series of 70 patients had the same direction at 5 years: " + l(20629074) + ".",
], read=[ab(24555575), ft(24555575), ab(20629074)])

XOTH = E("Other randomised trials in xerostomia and dental care", "one line each", [
    l(33175253) + ": Malaysia (NCT04491435), 94 survivors; immunologically active saliva substitute vs placebo mouthwash improved xerostomia score and saliva flow at 4 weeks (both p less than 0.0001).",
    l(25261399) + ": Singapore, 24 patients; casein phosphopeptide cream added to stannous fluoride did not significantly lower caries progression at 3 months (OR 0.51, 95% CI 0.17-1.59).",
    l(42462348) + ": China, pilot, 12 patients with periodontitis; full periodontal treatment before radiotherapy vs scaling alone gave better pocket depth and attachment at the end of radiotherapy.",
    l(19386439) + ": Netherlands, 19 patients (3 nasopharynx); early hyperbaric oxygen after radiotherapy vs none, better dry mouth (p=0.009) and swallowing scores (p=0.011).",
], read=[ab(33175253), ab(25261399), ab(42462348), ab(19386439)], tags=[ABS])

XDOSE = E("Salivary gland dose series", "IMRT for NPC; one line each", [
    l(31265972) + ": Singapore, prospective, 172 patients; moderate to severe dry mouth at 2 years 26% by physicians, 36% by patients. Average mean parotid dose 41.5 Gy; no dose parameter predicted xerostomia.",
    l(33505916) + ": 195 patients; parotid V30 predicted grade 2-3 xerostomia at 12 months, submandibular doses did not.",
    l(38802747) + ": 415 patients, retrospective; a smaller level IIb target lowered mean dose to parotid (left 31.20 vs 36.19 Gy) and submandibular glands (left 41.42 vs 51.08 Gy) and gave less late xerostomia and dysphagia. Parotid and sublingual mean doses were risk factors for both, middle pharyngeal constrictor dose for dysphagia.",
    l(29664218) + ": 21 patients; delivered mean parotid dose was 9.5% above plan.",
    l(42125696) + ": prospective, 266 patients, gland-sparing tomotherapy, median 70.5 months; late xerostomia grade 1-2 in 9.8% and grade 3 in 0.4%; 5-year locoregional recurrence-free survival 92.1%.",
    l(41016666) + ": 648 patients; mean dose and V20 of the parotid stem cell region predicted recovery from xerostomia.",
    l(37955647) + ": 97 patients; sparing the submandibular glands went with better saliva flow and questionnaire scores to 12 months.",
], read=[ab(31265972), ab(33505916), ab(38802747), ft(38802747), ab(29664218), ab(42125696), ab(41016666), ab(37955647)], tags=["Cohort studies"])

XERO = S(SET, "Xerostomia and dental care", [ACU3, ACU2, SPLS, PWH15, GLAND, XOTH, XDOSE],
         intro="Newer evidence than the two IMRT trials below: the parotid benefit of IMRT lasts to 15 years, and acupuncture lowered xerostomia compared with standard care in a phase III trial.")

# ================================================================== thyroid, pituitary

THYR = E("Thyroid V40 constraint (Fujian, China)", "thyroid V40 up to 85% vs no thyroid constraint, IMRT for NPC", [
    "Single-centre randomised trial, March 2018 - September 2022; 92 patients (46 with the constraint), median follow-up 34 months. Primary outcome: subclinical hypothyroidism. The abstract describes the randomisation as between chemotherapy sequences; the full text compares the thyroid arms.",
    c(37626342),
    "Subclinical hypothyroidism 19.6% (9 of 46) vs 41.3% (19); HR 0.408 (95% CI 0.184-0.904), adjusted HR 0.361 (0.155-0.841). Clinical hypothyroidism did not differ significantly (p=0.226).",
    "Conclusion: V40 up to 85% is a usable constraint in IMRT planning.",
], read=[ab(37626342), ft(37626342)])

THYV40 = E("Thyroid V40, post hoc analysis of a randomised trial (Singapore)", "102 patients, IMRT with chemotherapy", [
    "Patients of a trial of induction chemotherapy; median follow-up 48.8 months.",
    c(28581397),
    "Hypothyroidism at 2 years 44.5%. Younger age, early T stage and V40 were independent factors; more hypothyroidism with V40 above 85% (p=0.007).",
], read=[ab(28581397)], tags=[ABS])

THYCH = E("Validation in a phase III trial (Chulalongkorn, Thailand)", "178 patients of the sequential vs simultaneous boost IMRT trial", [
    "Median follow-up 42.5 months; median mean thyroid dose 53.5 Gy.",
    c(29750261),
    "Free of hypothyroidism at 1, 2 and 3 years: 78.4%, 56.4%, 43.4%. Independent predictors: TSH before treatment 1.55 microU/ml or higher, and less than 10 cm3 of thyroid spared from 60 Gy.",
], read=[ab(29750261)], tags=[ABS])

THYSER = E("Thyroid: other series", "IMRT for NPC; one line each", [
    l(31560840) + ": 345 patients, hypothyroidism 44.1%. Aim for V25 up to 60%, V35 up to 55% and V45 up to 45% (2-year rate 13.2%); V25 above 95%, V35 above 90% and V45 above 75% gave 36.0%.",
    l(33102218) + ": 545 patients, 25.3% at 2 years; with a thyroid of 20 cm3 or less, 19.9% if the volume receiving 30-60 Gy was 80% or less vs 36.8% above.",
    l(28438291) + ": prospective, 135 patients, 43.9% at 3 years; mean dose of 45 Gy or more raised the risk 4.9 times. Aim for V45 below 0.5 and V50 below 0.35 of the gland.",
    l(37996086) + ": 200 patients, 25 for external validation; hypothyroidism 2% with mean dose up to 45 Gy vs 61% above.",
    l(27235379) + ": 149 patients; VS60 of 10 cm3 or more and VS45 of 5 cm3 or more gave longer freedom from hypothyroidism.",
    l(32293496) + ": 206 patients; hypothyroidism 54.55% with V50 above 24% vs 34.15% below.",
    l(29776390) + ": 174 patients; model of sex, chemotherapy, V50 and maximum pituitary dose.",
    l(34504792) + ": 69 patients, 34.8% at 12 months; mean dose and thyroid volume predicted it.",
    l(34174518) + ": 244 patients, 69.4% at 5 years; sex, age, thyroid volume and V35 in 2 Gy equivalents predicted it.",
    l(40409363) + ": 621 patients, 4 centres; individual dose limits from the ratio of TSH to thyroid volume.",
    l(28532605) + ": Taiwan registry, 14,893 patients; hypothyroidism needing thyroxine, adjusted HR 14.35 (95% CI 11.85-17.37) vs matched people without NPC.",
    l(39053589) + ": thyroxine for subclinical hypothyroidism after radiotherapy, before-after study; no significant gain in symptoms, quality of life or lipids.",
], read=[("PubMed abstracts (linked above)", "https://pubmed.ncbi.nlm.nih.gov/31560840/")], tags=[ABS, RETRO])

THYNECK = E("Smaller lower-neck target and the thyroid", "retrospective and planning studies", [
    l(39800271) + ": 374 patients without level III-IV nodes; medial edge of levels III and IVa moved from the medial to the lateral edge of the common carotid. 3-year hypothyroidism 23.5% vs 40.0% (p=0.005); 3-year locoregional recurrence-free survival 97.2% vs 97.3%.",
    l(42824063) + ": 30 replanned patients; the 2024/2025 consensus border of level IVa vs the 2018 one lowered mean thyroid dose from 48.5 to 44.8 Gy, mean larynx dose from 25.9 to 21.7 Gy and modelled hypothyroidism from 43.9% to 34.9%.",
    l(40575166) + ": 60 planning CTs; thyroid-sparing VMAT lowered thyroid dose without loss of target coverage.",
], read=[ab(39800271), ab(42824063), ab(40575166)], tags=["Retrospective / planning"])

PITU = E("Pituitary and hypothalamus shielding (Hong Kong)", "shielding of pituitary, hypothalamus and lower temporal lobes vs whole sphenoid sinus in the field, no skull base erosion", [
    "Randomised, 152 patients, 2D radiotherapy; median follow-up 31.5 months.",
    c(8040015),
    "Symptomatic neuroendocrine complications 0 vs 8 of 71 patients (p=0.0061), five of them temporal lobe necrosis. Tumour control similar (p=0.3928).",
], read=[ab(8040015)], tags=[ABS])

THY = S(SET, "Hypothyroidism and pituitary function", [THYR, THYV40, THYCH, THYSER, THYNECK, PITU],
        intro="Hypothyroidism is common after neck IMRT; keeping V40 at or below 85% halved the subclinical form in one small randomised trial.")

# ================================================================== mucositis

MUP = E("Mupirocin nasal ointment (China; NCT05893810)", "bacterial decolonisation vs standard care during chemoradiotherapy", [
    "Single-centre, open-label phase III with blinded assessors, July 2023 - February 2024; 176 patients (88 per arm). Ointment twice daily for 5 days starting 3 days before radiotherapy, then 1 week off, repeated. Primary endpoint: grade 3 or higher mucositis.",
    c(40773220) + " Comment in German: " + l(41051489) + ".",
    "Grade 3+ mucositis 22.7% vs 47.7%; RR 0.48 (95% CI 0.31-0.74), p less than 0.001. Lower pain and swallowing scores.",
    "S. aureus at the end of radiotherapy: nose 9.4% vs 22.9%, mouth 5.9% vs 20.5%.",
], read=[ab(40773220)], tags=[ABS, "Phase III"])

ULI = E("Ulinastatin (China; NCT03387774)", "IV ulinastatin vs control during concurrent chemoradiotherapy", [
    "Phase III, 179 patients (89 vs 90); IMRT 68-72 Gy to the primary in 30-32 fractions with cisplatin 100 mg/m2 every 3 weeks. Ulinastatin 100,000 units three times each radiation day. Primary endpoint: grade 3 or higher mucositis.",
    c(40122906),
    "Grade 3 mucositis 25.8% vs 41.1% (p=0.030); severe pain 22.5% vs 36.7% (p=0.038). Onset and duration of grade 3 mucositis did not differ.",
    "Median follow-up 49.6 months: 3-year OS 96.6% vs 94.4%, PFS 89.8% vs 84.4% (HR 0.64, 95% CI 0.30-1.37). No drug-related adverse events.",
], read=[ab(40122906), ft(40122906)], tags=["Phase III"])

THD = E("Thalidomide (China; ChiCTR-IPR-17011696)", "thalidomide from the start of chemoradiotherapy vs control", [
    "Multicentre, open-label randomised trial, 160 patients, IMRT with cisplatin. Primary endpoints: latency and incidence of mucositis.",
    c(34910297),
    "Latency 30 vs 14 days (HR 0.32, 95% CI 0.23-0.35). Any mucositis 87.5% vs 97.5% (p=0.016), grade 3 or higher 27.5% vs 46.3% (p=0.014).",
    "Less nausea, vomiting, insomnia and weight loss; more dizziness and constipation. Response at 3 months similar.",
], read=[ab(34910297)], tags=[ABS])

SHB = E("Shuanghua Baihe tablets (China)", "vs placebo during chemoradiotherapy", [
    "Double-blind randomised trial, 11 hospitals, January 2014 - September 2015, 240 patients; 4 tablets 3 times daily for 7 weeks.",
    c(29353657),
    "Mucositis 85.0% (95% CI 78.6-91.4) vs 96.6% (93.4-99.9), p=0.0028; latency 28 vs 14 days (HR 0.17, 95% CI 0.12-0.23). Mild or moderate gut effects 3.3%.",
], read=[ab(29353657)], tags=[ABS])

KFX = E("Kangfuxin solution (China)", "vs compound borax gargle during chemoradiotherapy", [
    "Multicentre randomised phase III, 240 patients, 215 analysed; IMRT 66-74 Gy.",
    c(27375766),
    "Grade 3 mucositis 40.19% vs 53.70%; lower incidence and grade overall (p=0.0084). Less gut mucositis (p less than 0.0001) and less severe pain (p=0.0003).",
], read=[ab(27375766), ft(27375766)], tags=["Phase III"])

ACTO = E("Actovegin (China)", "IV for prevention vs for treatment from grade 2 vs control", [
    "Multicentre randomised trial, February 2006 - May 2007; 156 evaluable patients (53, 51, 52); 30 ml daily, 5 days a week.",
    c(20826029),
    "Prevention vs control: grade 3 mucositis 26.4% vs 55.8% (p=0.002). Treatment vs control: progression from grade 2 to 3 39.2% vs 60.4% (p=0.035).",
], read=[ab(20826029)], tags=[ABS])

PROB = E("Probiotics", "vs placebo during chemoradiotherapy", [
    l(30521105) + ": double-blind, randomised 2:1, 99 patients; grade 3 mucositis 15.52% vs 45.71%.",
    l(33841399) + ": randomised phase II (NCT03112837), 77 patients, 70 Gy in 32 fractions with cisplatin; grade 3 22.2% vs 32.4%, grade 4 2.8% vs 14.7%.",
    l(41853273) + ": not randomised, 69 patients (ChiCTR2600118357); Streptococcus salivarius M18 delayed onset (p=0.014) and shortened severe mucositis (p=0.019).",
], read=[ab(30521105), ab(33841399), ft(33841399), ab(41853273)])

CBTM = E("Cognitive behavioural therapy (China)", "vs usual care during chemoradiotherapy", [
    "Randomised phase II, July 2020 - January 2022, 282 patients.",
    c(37350940),
    "Mucositis 84.8% vs 98.6% (p less than 0.001); latency 26 vs 15 days (HR 0.16, 95% CI 0.12-0.22). Grade 3 or higher 22.5% vs 71.9%.",
], read=[ab(37350940)], tags=[ABS, RP2])

TIME = E("Time of day of radiotherapy (China)", "11:30-15:30 vs 19:00-23:00", [
    "Randomised, 82 patients; IMRT 68-72 Gy in 30-32 fractions, mean oral cavity dose limit 40 Gy.",
    c(37537945),
    "Day vs night: grade 3 mucositis 22.0% vs 65.9% (p less than 0.001); grade 2 63.4% vs 87.8% (p=0.010). Tumour regression similar.",
], read=[ab(37537945), ft(37537945)])

MASS = E("Maxillofacial and oral massage (China)", "vs routine oral care, IMRT", [
    "Randomised phase II, 158 patients, 155 completed.",
    c(34343545),
    "Severe mucositis 26.3% vs 46.8% (p=0.008); median onset of severe mucositis 28.5 vs 19 days (p=0.002).",
], read=[ab(34343545)], tags=[ABS, RP2])

MUCOTH = E("Other randomised mucositis trials", "small or single-centre; one line each", [
    l(41878529) + ": randomised phase II, 63 patients (60 analysed), yeast beta-glucan vs routine care, 70 Gy in 33 fractions with cisplatin; grade 3 6.67% vs 26.67%, grade 0-1 70% vs 36.7% (p=0.004).",
    l(34989325) + ": 90 patients with grade 1 mucositis, RADoralex vs sodium bicarbonate rinse; less grade 2 and 3 mucositis, weight loss 8.66% vs 12.53% (p less than 0.001).",
    l(39811879) + ": 60 patients, Dendrobium tea plus vitamin B12 rinse vs the rinse alone; better mucositis score and saliva flow (p less than 0.05).",
    l(35902936) + ": Malaysia, 17 patients completed, propolis vs saline mouthwash; mean score at 6 weeks 1.20 vs 2.86 (p less than 0.001).",
    l(20574929) + ": Taiwan, double-blind zinc trial, subgroup of 40 NPC patients; no benefit in NPC, unlike oral cancer.",
    l(14558957) + ": 101 patients, Chinese herbal medicine vs Dobell's solution with weekly cisplatin; grade 3 9.62% vs 44.89%, grade 4 0% vs 16.33%.",
    l(17355792) + ": 43 patients, individual dental stent vs none; grade 3-4 26.32% vs 37.50% (p=0.470), taste loss 21.05% vs 79.17% (p less than 0.001).",
    l(9192551) + ": Taiwan, 30 patients, oral care teaching 1 week before radiotherapy vs 1 day before vs none; later onset of stomatitis with the early teaching.",
    l(26163437) + ": 44 patients, cetuximab vs cisplatin with IMRT after induction; closed early for excess grade 3-4 mucositis with cetuximab.",
    l(41973719) + ": Thailand, double-blind, IV vitamin C 2 g vs placebo before chemotherapy; no difference in mucositis, nausea or dysphagia, smaller fall in platelets.",
    l(17650803) + ": 195 patients, Chinese medicine by syndrome with radiotherapy vs radiotherapy alone; lower total acute reaction score (p less than 0.05).",
    l(41158262) + ": Taiwan (NCT03578575), double-blind, 24 patients, Danggui Buxue Tang vs placebo; trend to less grade 2 or higher neutropenia only.",
    x(37731218, "Li, Oral Dis 2024", "Randomised controlled trial of Jiandu granule in preventing chemoradiotherapy-induced oral mucositis", "Li", 2024) + ": 138 patients, open label, Chinese herbal Jiandu granule vs standard care; grade 3-4 mucositis 20.3% vs 44.9% (p=0.002).",
    x(30046225, "Chang, Chin J Cancer Res 2018", "Effectiveness and safety of different amifostine regimens: Preliminary results of a phase II multicenter randomized controlled trial", "Chang", 2018) + ": randomised phase II, 187 patients with IMRT, no amifostine vs daily vs every other day; mucositis 96.8% without vs 79.1% with daily amifostine (p=0.002), more hypocalcaemia with the drug; survival unchanged.",
], read=[("PubMed abstracts (linked above)", "https://pubmed.ncbi.nlm.nih.gov/41878529/")], tags=[ABS])

PIRF = E("Pirfenidone (China; ChiCTR2400081900)", "single arm, locally advanced NPC", [
    "Phase II, 87 patients, 200 rising to 600 mg three times daily; benchmark 40% grade 3 or higher mucositis.",
    c(43115718),
    "Grade 3+ mucositis 12.6% (95% CI 6.5-21.5%), p less than 0.001 against the benchmark; 28.8% in 66 retrospective controls. Nausea 87.4%. The authors ask for a randomised phase III trial.",
], read=[ab(43115718)], tags=[SA2])

MUCMA = E("Meta-analyses and risk factors", "one line each", [
    l(35529930) + ": nourishing-Yin and heat-clearing Chinese medicine added to Western care, 30 RCTs, 2,562 patients; grade 3-4 mucositis RR 0.25 (p less than 0.001), onset 10.80 days later.",
    l(37094771) + ": 22 studies; pooled incidence of any mucositis 99.0%, severe 52.0%. Risk factors included poor oral hygiene, smoking, alcohol, oral pH below 7.0 and chemotherapy.",
    l(40651471) + ": PD-1 inhibitors and severe mucositis, 215 matched pairs, checked in 197 patients of the CONTINUUM trial; 42.8% vs 43.3% overall, but a higher risk under age 45, after docetaxel-cisplatin based induction or with a neutrophil-lymphocyte ratio of 2.5 or more.",
    l(28738294) + ": dose-response, 92 patients; oral cavity V30 (cut-off 73.155%) and mucosal surface V50 (14.32%) predicted grade 3 or higher mucositis.",
], read=[ab(35529930), ab(37094771), ab(40651471), ab(28738294)], tags=[ABS, META])

TCMMA = E("Traditional Chinese medicine added to (chemo)radiotherapy: aggregate-data meta-analyses", "toxicity results; the authors rate the trials as small and of limited quality", [
    l(37560248) + ": 15 publications, 1,324 patients; fewer falls in white cell count RR 0.67 (95% CI 0.52-0.86), better quality of life RR 1.35 (1.13-1.62).",
    l(34177576) + ": network, 37 RCTs, 2,581 patients, herbal injections; Shenmai ranked first for grade 3 or higher mucositis, Kangai for leukopenia.",
    l(40950668) + ": network, 11 articles, 983 patients; immune cell counts only.",
    l(25698710) + ": 22 RCTs, 2,298 patients; survival and response, no toxicity result in the abstract.",
    l(24965419) + ": 13 RCTs; better performance status, OR 4.81 (95% CI 3.06-7.56), milder mucosal and skin reactions.",
    l(19212827) + ": 18 controlled trials, 1,732 patients; fewer adverse effects in 5 studies (439 patients).",
], read=[ab(37560248), ab(34177576), ab(40950668), ab(25698710), ab(24965419), ab(19212827)], tags=[ABS, META])

MUC = S(SET, "Oral mucositis", [MUP, ULI, THD, SHB, KFX, ACTO, PROB, CBTM, TIME, MASS, MUCOTH, PIRF, MUCMA, TCMMA],
        intro="Most trials reported less severe mucositis, but nearly all come from China, many are open-label or small, and each drug rests on one or two trials.")

# ================================================================== dermatitis

DERM = S(SET, "Radiation dermatitis", [E("Randomised trials of dermatitis", "one line each", [
    l(35037118) + ": China (ChiCTR2000038231), 168 patients, 152 analysed, IMRT; no washing vs water vs water and soap. Grade 2-3 dermatitis 51% vs 23.5% vs 18% (p=0.001), moist desquamation 25.5% vs 5.9% vs 6% (p=0.003).",
    l(39612268) + ": China, 124 patients; Tuhuanglian wet compress vs routine care gave lower RTOG grades from the 20th fraction on (p less than 0.05).",
    l(24186620) + ": China, 88 patients with dermatitis; Mepilex Lite vs usual care, median healing 16 vs 23 days (p=0.009), better sleep (p=0.005).",
    l(16330964) + ": Hong Kong, 146 patients with wounds; gentian violet vs non-adherent absorbent dressing, no significant difference in healing time.",
], read=[ab(35037118), ab(39612268), ab(24186620), ab(16330964)], tags=[ABS]),
    E("Risk factors", "retrospective series", [
        l(42577173) + ": 287 patients; grade 3 or higher in 30.0%. Older age, smoking, higher dose, larger irradiated area, higher C-reactive protein and lower albumin were independent factors.",
    ], read=[ab(42577173)], tags=[ABS, RETRO])],
    intro="Gentle washing of the irradiated skin lowered the severity of dermatitis.")

# ================================================================== nutrition

ONS = E("Early vs routine oral supplements (China; NCT04823468)", "supplements from the start of chemoradiotherapy vs only after nutritional decline, stage II-IVA", [
    "Open-label randomised trial, 6 hospitals, July 2021 - May 2025; 236 randomised, 216 in the modified intention-to-treat analysis (107 vs 109). Primary endpoint: weight loss above 5% by the end of treatment.",
    c(43018988),
    "Weight loss above 5%: 65.4% vs 80.7%; RR 0.81 (95% CI 0.68-0.96), p=0.01.",
    "Grade 3 or higher mucositis (secondary) 14.0% vs 26.6%; RR 0.53 (95% CI 0.30-0.93).",
    "Conclusion: early supplements reduced weight loss; the mucositis and cost results are exploratory.",
], read=[ab(43018988)], tags=[ABS])

NIS = E("Individualised nutrition by weekly screening (China)", "personalised support guided by weekly PG-SGA vs routine dietary care", [
    "Open-label, single-centre randomised phase III; 268 randomised, 249 analysed; IMRT 69.96 Gy in 33 fractions. Primary endpoint: global health status at the end of radiotherapy.",
    c(41325872),
    "Global health status 21.0 points higher (95% CI 17.4-24.7, p less than 0.001). Weight loss of 5% or more 50% vs 68%.",
], read=[ab(41325872)], tags=[ABS, "Phase III"])

NUTO = E("Other randomised nutrition trials", "one line each", [
    l(33032180) + ": 114 patients; prophylactic supplements did not change weight loss or quality of life, but fewer interruptions of radiotherapy (0% vs 7.14%, p=0.04) and concurrent chemotherapy (10.34% vs 28.57%, p=0.01).",
    l(30633580) + ": 100 patients; supplements from the start, body weight at the end 59.11 vs 58.14 kg (p=0.036), no difference in quality of life.",
    l(33565516) + ": phase II, 52 randomised, 42 analysed; counselling with vs without supplements, better fat-free mass only with intake above two thirds of plan (p=0.028).",
    l(40811043) + ": 103 patients, whole-course immunonutrition vs routine care; less grade 3-4 mucositis (p=0.0238), nausea and vomiting. The abstract does not make clear that allocation was random.",
    l(40814729) + ": Indonesia, 43 patients on chemotherapy, synbiotic vs placebo for 42 days; no benefit.",
    l(37036536) + ": 100 patients, plan-do-check-act nutrition management vs routine; better weight and less malnutrition (p less than 0.05).",
    l(35756497) + ": 100 patients with diabetes, standardised nutrition vs routine care; better glucose control and nutrition markers (p less than 0.001).",
    l(34275745) + ": pilot, 40 patients, education programme for nutrition symptoms; feasible, no significant difference.",
    l(32102557) + ": phase III, 212 patients; planning on the tumour volume before vs after induction chemotherapy. Per the abstract nutritional parameters fell significantly with the post-chemotherapy plan compared with the other arm, yet it concludes that a smaller volume improves nutrition; the two statements do not fit.",
    l(39367230) + ": NCT06301763, 82 survivors with late dysphagia, intermittent oro-oesophageal vs nasogastric tube feeding for 2 weeks; better nutrition markers and swallowing quality of life (p less than 0.001) with intermittent feeding.",
], read=[("PubMed abstracts (linked above)", "https://pubmed.ncbi.nlm.nih.gov/33032180/")], tags=[ABS])

NUTM = E("Nutritional support: meta-analysis", "during radiotherapy for NPC", [
    "10 RCTs, 879 patients, published January 2010 - August 2022.",
    c(37832079),
    "No significant difference in BMI, albumin or total protein; higher pre-albumin (SMD 0.256, 95% CI 0.022-0.491) and haemoglobin (SMD 0.436, 0.26-0.612).",
], read=[ab(37832079)], tags=[ABS, META])

NUT = S(SET, "Nutrition", [ONS, NIS, NUTO, NUTM],
        intro="Two larger trials published in 2026 favour starting nutritional support with radiotherapy and not after weight loss.")

# ================================================================== dysphagia, trismus

EXMA = E("Exercise for trismus and dysphagia: meta-analysis", "randomised trials in NPC", [
    "17 RCTs, 1,569 patients.",
    c(42265930),
    "Incidence of trismus RR 0.54 (95% CI 0.44-0.68; 595 patients) and severity RR 0.47 (0.31-0.70; 833 patients), both moderate certainty. Better swallowing function (mean difference -0.94, -1.19 to -0.69; low certainty) and less aspiration pneumonia.",
], read=[ab(42265930)], tags=[ABS, META])

ACUD = E("Acupuncture for dysphagia: meta-analysis", "after (chemo)radiotherapy for NPC", [
    "12 RCTs, 863 patients, search to March 2026.",
    c(42851298),
    "Water swallowing test mean difference -0.78 (95% CI -1.04 to -0.51); clinical effective rate RR 1.17 (1.08-1.27). Trials were small with methodological limits and poor safety reporting.",
], read=[ab(42851298)], tags=[META])

SWAL = E("Trials of swallowing, trismus and voice rehabilitation", "one line each", [
    l(22762238) + ": randomised, 60 patients; electrical stimulation plus balloon dilatation added to routine rehabilitation for 4 months, effective in 90.1% vs 76.3% (p=0.036).",
    l(41805548) + ": randomised (ChiCTR2400090305), 109 patients; mouth-opening exercises guided by an app vs video instruction, better maximum mouth opening (p=0.04).",
    l(27859286) + ": Hong Kong, randomised, 140 patients, 57 completed; electrical stimulation vs swallowing exercise, voice worse at 6 months with exercise only and equal at 12 months.",
    l(29798149) + ": randomised, 50 patients; contouring and sparing swallowing structures in IMRT vs routine contouring, earlier recovery of dysphagia and better quality of life at 24 weeks (p less than 0.05).",
    l(30966802) + ": 20 patients, 3D conformal vs IMRT; no difference in endoscopic swallowing tests.",
    l(40773044) + ": cohort, 15 patients, botulinum toxin into the cricopharyngeus; better oral intake scale (p=0.0002), overall effect on swallowing uncertain.",
    x(21136031, "Tang, Strahlenther Onkol 2011", "A randomized prospective study of rehabilitation therapy in the treatment of radiation-induced dysphagia and trismus", "Tang", 2011) + ": randomised, 43 patients, 3 months of rehabilitation vs routine care; swallowing improved in 77% vs 43% (p=0.02), trismus treatment effective in 64% vs 28% (p=0.02).",
], read=[ab(22762238), ab(41805548), ab(27859286), ab(29798149), ab(30966802), ab(40773044)], tags=[ABS])

SWLT = E("Late swallowing function and pneumonia", "series", [
    "Gill G, Lane C, Myers C, et al. Longitudinal functional outcomes and late effects of radiation following treatment of nasopharyngeal carcinoma: secondary analysis of a prospective cohort study. 2022." + sp(PL("Longitudinal functional outcomes and late effects of radiation following treatment of nasopharyngeal carcinoma: secondary analysis of a prospective cohort study", "Gill", 2022, doi="10.1186/s40463-022-00593-7")) + ". Canada, 42 patients, median 74 months: function was lowest at 3 months, recovered, then fell again years later (dysphagia, trismus, hypoglossal palsy); 11% depended on tube feeding at 5 years or more. A larger 70 Gy volume went with worse diet and speech scores.",
    l(28487142) + ": Taiwan, 113 patients admitted with pneumonia, 30-day mortality 51%; older age, smoking, weight loss and lower cranial nerve palsy predicted repeated pneumonia.",
    l(36039334) + ": 453 patients with dysphagia, model for aspiration pneumonia (water test grade, maximum nodal dose, neutrophils, ESR); C-index 0.722 on external validation.",
], read=[("PMC full text (Gill)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9641961/"), ab(28487142), ab(36039334)], tags=[RETRO])

DYS = S(SET, "Dysphagia, trismus and swallowing rehabilitation", [EXMA, ACUD, SWAL, SWLT],
        intro="Exercise programmes about halved the incidence of trismus in pooled randomised trials.")

# ================================================================== sinusitis

SIN = S(SET, "Rhinosinusitis and nasopharyngeal care", [E("Randomised trials", "one line each", [
    l(18588757) + ": Taiwan, 107 patients after IMRT (44 daily nasal irrigation for 6 months, 63 none); lower endoscopic (p=0.001) and questionnaire scores (p=0.0001), mostly at 2-3 months.",
    l(24814695) + ": China, 1,134 patients, irrigator vs home-made irrigation set vs nasal spray, median 69 months; sinusitis was most frequent with the spray, no difference in 5-year OS or PFS. The authors advise irrigation for 2 years.",
    l(26740194) + ": China, chronic rhinosinusitis after radiotherapy; fluticasone 200 microg plus irrigation vs irrigation alone for 6 months, fewer symptoms and better endoscopic findings (n not in the abstract).",
    l(22931614) + ": China, 255 patients; clarithromycin plus tanshinone did better than either drug alone (p less than 0.05).",
    l(41838570) + ": China, 184 patients with nasopharyngeal ulcer; position-guided irrigation device vs manual irrigation, better mucosal healing and pain at 2 months (p less than 0.05).",
], read=[ab(18588757), ab(24814695), ab(26740194), ab(22931614), ab(41838570)], tags=[ABS]),
    E("Meta-analyses and cohort", "one line each", [
        l(40406956) + ": 9 studies, 1,478 patients; incidence and severity of chronic rhinosinusitis rose after IMRT (no pooled figure in the abstract).",
        l(37707613) + ": network meta-analysis, 15 RCTs, 1,310 patients (656 and 654); oral plus nasal herbal medicine ranked best, saline alone lowest for total effect.",
        l(41354303) + ": retrospective, 195 patients, VMAT; irrigation lowered rhinosinusitis (adjusted HR 0.26, p less than 0.001). More maxillary sinusitis with a higher V70 of the sinus (HR 1.10, p=0.007).",
    ], read=[ab(40406956), ab(37707613), ft(37707613), ab(41354303)], tags=[ABS, META])],
    intro="Nasal irrigation after radiotherapy reduced sinusitis in randomised and cohort studies.")

# ================================================================== necrosis, carotid

ORNMA = E("Skull base osteoradionecrosis: systematic review and meta-analysis", "NPC", [
    "31 papers, 359 patients, search August 2024.",
    c(40445072),
    "Clivus and posterior nasopharyngeal wall were the most common sites. Epistaxis was strongly associated with exposure of the internal carotid. CSF leak 18.2%, infection after treatment 43.8%; carotid blowout was the most common cause of death (45.9%).",
], read=[ab(40445072)], tags=[ABS, META])

ORNS = E("Incidence and outcome of necrosis", "one line each", [
    l(40301785) + ": 5,798 patients, IMRT; nasopharyngeal necrosis 0.89%. Risk factors: age over 55, diabetes, LDH above 170 U/L, tumour above 60.5 cm3, D0.5cc above 80.20 Gy in 2 Gy equivalents.",
    l(29960057) + ": 1,348 patients, one course; skull base osteoradionecrosis 1.04%, on average 45.57 months after radiotherapy; linked to T stage, dose and anaemia.",
    l(42594765) + ": 315 patients with diabetes; necrosis 19.0% with HbA1c of 7% or more vs 7.8% below after matching (OR 2.86, 95% CI 1.21-6.76).",
    l(42108516) + ": 872 patients, necrosis in 3.4%, half after re-irradiation; mucosa healed in 33.3%.",
    l(42966810) + ": 325 patients, osteoradionecrosis in 4.0%, median follow-up 105 months.",
    l(42988578) + ": 28 patients with skull base osteoradionecrosis; carotid blowout 20.0% after debridement with vascularised flap vs 72.2% with conservative care (p=0.008), not randomised.",
    l(16213108) + ": maxillary osteoradionecrosis in 2.7% of 1,758 patients; tooth extraction, dose and stage made it more severe. Proposes a staging by exposed bone, infection and bleeding.",
    l(28862391) + ": 231 patients, IMRT; tooth extraction before or after radiotherapy did not correlate with osteoradionecrosis.",
    l(37995006) + ": 363 re-irradiated patients, ulcer in 29; summed D80 cut-off 137.035 Gy in 2 Gy equivalents.",
], read=[("PubMed abstracts (linked above)", "https://pubmed.ncbi.nlm.nih.gov/40301785/")], tags=[ABS, RETRO])

CARMA = E("Carotid stenosis: meta-analyses", "irradiated NPC patients vs controls", [
    l(36127266) + ": 16 studies; any stenosis RR 3.53 (95% CI 2.32-5.37), significant stenosis RR 7.06 (3.61-13.79). Common carotid RR 6.87 (4.08-11.58), internal carotid RR 3.43 (1.35-8.73). Age, smoking and time since radiotherapy predicted significant stenosis.",
    l(30935575) + ": 12 studies, 1,928 patients (837 irradiated); any stenosis RR 4.17 (95% CI 2.44-7.10), stenosis of 50% or more RR 8.72 (3.53-21.55). The authors advise screening after treatment.",
], read=[ab(36127266), ab(30935575)], tags=[ABS, META])

BLOW = E("Carotid blowout: risk factors", "case-control and cohort studies", [
    l(42103101) + ": single course of radiotherapy, 31 cases and 62 matched controls; carotid encasement, hypertension and carotid D0.5cc were independent predictors (AUC 0.83).",
    l(39373897) + ": 660 patients, 17 blowouts; low BMI, encasement, local recurrence and skull base osteoradionecrosis.",
    l(24604752) + ": 31 cases; re-irradiation HR 3.599 (95% CI 1.465-8.839), and skull base osteoradionecrosis.",
    l(38869645) + ": 49 cases and 49 controls; osteonecrosis and exposed artery.",
    l(34558142) + ": 17 internal carotid blowouts; headache, exposed clivus at endoscopy and skull base erosion on CT were warning signs.",
], read=[ab(42103101), ab(39373897), ab(24604752), ab(38869645), ab(34558142)], tags=[ABS, RETRO])

ORN = S(SET, "Skull base and mucosal necrosis, carotid stenosis and blowout", [ORNMA, ORNS, CARMA, BLOW],
        intro="Necrosis is rare after one course of IMRT but can end in carotid blowout; no randomised data on prevention or treatment.")

# ================================================================== supportive

EXER = E("Exercise", "randomised trials; one line each", [
    l(29122618) + ": Tai Chi 5 times a week during chemoradiotherapy, 114 recruited, 83 completed; less fatigue (p less than 0.01).",
    l(33159422) + ": 146 patients; resistance exercise vs relaxation during chemoradiotherapy, fewer complications, less fatigue and better quality of life (per protocol, no figures in the abstract).",
    l(36562869) + ": 88 patients after chemoradiotherapy; Baduanjin for 12 weeks vs usual care, FACT-H&amp;N higher by 2.09 to 11.47 points (95% CI).",
    l(38981883) + ": ChiCTR2200064519, 121 patients, 106 completed; modified Baduanjin during radiotherapy, better PG-SGA score, less mucositis and pain (p less than 0.05).",
], read=[ab(29122618), ab(33159422), ab(36562869), ab(38981883)], tags=[ABS])

PSY = E("Nursing, digital and psychosocial programmes", "randomised unless stated; one line each", [
    l(40154230) + ": 104 patients, bundle of oral, skin, nutrition, exercise and psychological care during radiotherapy vs standard care; better quality of life (p=0.014), less anxiety and depression (p less than 0.001).",
    l(35915490) + ": pilot, ChiCTR2100042027, 116 patients; mobile-health nursing vs routine discharge care, less toxicity and fatigue at 6 and 12 months.",
    l(29871226) + ": 65 patients; smartphone education after discharge, less mucositis, dry mouth and trismus at 6 months (p less than 0.05).",
    l(26514499) + ": 180 patients; home nursing vs routine care, better quality of life and less anxiety and depression at 3 months (p less than 0.05).",
    l(19945106) + ": 90 patients; Chinese calligraphy or relaxation training vs control, both improved mood.",
    l(33784875) + ": not randomised, 269 patients; cognitive behavioural therapy during chemoradiotherapy, less depression and anxiety (p less than 0.05).",
], read=[ab(40154230), ab(35915490), ab(29871226), ab(26514499), ab(19945106), ab(33784875)], tags=[ABS])

HAEM = E("Blood counts and venous access", "randomised trials; one line each", [
    l(39813291) + ": 88 patients; PEG-rhG-CSF after each chemotherapy cycle during chemoradiotherapy vs standard care. Grade 3 neutropenia 0% vs 13.6% (p=0.026), chemotherapy delay 2.3% vs 29.5%, radiotherapy interruption 2.3% vs 27.3%; bone pain 34.1%.",
    l(40994374) + ": ChiCTR2400081992, 42 patients with thrombocytopenia; thrombopoietin plus avatrombopag vs avatrombopag, response 95.24% vs 71.43% (p=0.098).",
    l(41267197) + ": 126 patients; arm port vs PICC, complications 21.3% vs 54.8% (p less than 0.001).",
    l(43106517) + ": cohort, 107 patients; grade 3-4 lymphopenia in 87.9% during 70 Gy chemoradiotherapy, no significant link with survival.",
], read=[ab(39813291), ft(39813291), ab(40994374), ab(41267197), ab(43106517)])

EMET = E("Antiemetics during concurrent chemoradiotherapy", "fosaprepitant trials", [
    x(37498596, "Yang, JAMA Netw Open 2023", "Fosaprepitant Weekly vs Every 3 Weeks for the Prevention of Concurrent Chemoradiotherapy-Induced Nausea and Vomiting: A Pilot Randomized Clinical Trial", "Yang", 2023) + " (NCT04636632): 100 NPC patients, weekly vs every 3 weeks. Emesis or rescue treatment: subhazard ratio 0.66 (95% CI 0.43-1.02), p=0.06 (primary endpoint not met); no emesis at all in 38% vs 14% (p=0.003). The effect was seen with a mean brainstem dose of 36 Gy or more (HR 0.32, 95% CI 0.15-0.69) and not below it (0.95, 0.55-1.63).",
    x(37851143, "Xie, Support Care Cancer 2023", "Efficacy of fosaprepitant combined with tropisetron plus dexamethasone in preventing nausea and emesis during fractionated radiotherapy with weekly cisplatin chemotherapy: interim analysis of a randomized, prospective, clinical trial using competing risk analysis", "Xie", 2023) + " (NCT05564286): 103 patients with NPC or cervical cancer, weekly cisplatin, interim analysis; fosaprepitant added to tropisetron and dexamethasone lowered emesis over 5 weeks, 25% vs 59%, HR 0.35 (95% CI 0.19-0.64).",
], read=[("PubMed abstract (Yang 2023)", "https://pubmed.ncbi.nlm.nih.gov/37498596/"), ("PubMed abstract (Xie 2023)", "https://pubmed.ncbi.nlm.nih.gov/37851143/")], tags=[ABS])

SUPP = S(SET, "Exercise, psychosocial, haematological and antiemetic support", [EXER, PSY, HAEM, EMET],
         intro="Small open-label trials, mostly single-centre, with patient-reported endpoints.")

# ================================================================== late toxicity, QoL, second cancers

LATEMA = E("Chemoradiotherapy vs radiotherapy alone: meta-analyses of toxicity", "randomised trials in NPC", [
    l(25889937) + ": 5 RCTs, 1,102 patients. Severe late toxicity 30.7% vs 21.7%, RR 1.349 (95% CI 1.108-1.643), p=0.005; deafness or otitis RR 1.567 (1.192-2.052), clearest with 3-weekly high-dose cisplatin (RR 1.672, 1.174-2.382).",
    l(31272262) + ": 11 RCTs, 2,801 patients. Grade 3 or higher acute mucositis 39.9% vs 30.5%, RR 1.30 (95% CI 1.16-1.46). Late severe hearing loss RR 1.52 (1.03-2.25) in the text; the abstract prints other figures that contain misprints.",
], read=[ab(25889937), ab(31272262), ft(31272262)], tags=[META])

LATES = E("Late toxicity in large or long series", "one line each", [
    l(18723296) + ": Hong Kong, 422 patients, 70 Gy in 2 Gy fractions, conformal technique. 5-year late toxicity 37% with concurrent cisplatin vs 27% without (p=0.009), HR 1.99 (95% CI 1.32-2.99). An extra boost of 5 Gy in 2 fractions raised temporal lobe necrosis (4.8% vs 0%, p=0.015). Deafness HR 1.03 per Gy of mean cochlea dose.",
    l(26485757) + ": China, 869 patients, IMRT, median 54.3 months; 5-year OS 84.0%. Concurrent chemotherapy increased xerostomia and trismus; a higher total cisplatin dose increased xerostomia and ear toxicity.",
    l(36741709) + ": China, 190 patients, helical tomotherapy 70-74 Gy in 33 fractions, median 145 months; 10-year OS 77.8%, local relapse-free survival 94%. In 139 evaluable patients no grade 3 or higher trismus, temporal lobe necrosis or cranial nerve palsy; massive bleeding in 5.8%.",
    l(23576020) + ": randomised, 316 patients, chemoradiotherapy plus adjuvant chemotherapy vs radiotherapy alone, median 70 months; late toxicity 33% vs 26% (p=0.089), with more cranial neuropathy (p=0.042), peripheral neuropathy (p=0.041) and ear damage (p=0.048).",
], read=[ab(18723296), ab(26485757), ab(36741709), ft(36741709), ab(23576020)])

QOL = E("Quality of life: meta-analyses", "after radiotherapy for NPC", [
    l(41134501) + ": 17 longitudinal studies, 2,979 patients. Most domains fell after treatment and partly recovered by 4-6 months; at 7-24 months global, emotional and social scores were better than at baseline, but dry mouth and sticky saliva stayed much worse.",
    l(39236704) + ": 9 studies, 1,659 patients; most scales recovered over 1 year or more, while swallowing worsened again after the first year in the IMRT subgroup.",
], read=[ab(41134501), ab(39236704)], tags=[ABS, META])

QOLT = E("Quality of life: trials and cohorts", "one line each", [
    l(34425533) + ": long-term report of a phase III trial, 228 patients; induction chemotherapy plus chemoradiotherapy vs chemoradiotherapy alone, better role, cognitive and social function, fatigue, pain and sticky saliva at last follow-up, worse senses.",
    l(27259317) + ": 130 patients, IMRT vs conventional radiotherapy (72 Gy in 36 fractions); less dysphagia and xerostomia with IMRT at 6 months (p less than 0.05). The abstract says that patients were randomly enrolled, not clearly randomly allocated.",
    l(28515352) + ": cross-sectional, 106 stage II survivors; IMRT better than 2D.",
    l(28152511) + ": cross-sectional, 106 stage II survivors; radiotherapy alone better than chemoradiotherapy for global quality of life, fatigue and insomnia.",
    l(24758521) + ": randomised, 83 patients, external radiofrequency at 41-43 C with chemoradiotherapy vs chemoradiotherapy; better swallowing, mouth opening and dry mouth scores.",
], read=[ab(34425533), ab(27259317), ab(28515352), ab(28152511), ab(24758521)], tags=[ABS])

SPC = E("Second cancers", "after radiotherapy for NPC", [
    l(42732821) + ": China, 8,032 IMRT and 39,118 2D patients. After IMRT the cumulative incidence of radiation-related second cancers was 1.15%, 3.09% and 6.66% at 5, 10 and 15 years, median latency 7.3 years. Oral cavity and sinonasal region were common sites; male sex, age 50 or less and smoking raised the risk; 5-year OS after diagnosis 38.6%. The crude rate was higher than after 2D (3.49% vs 0.63%), a comparison across eras.",
    l(37495725) + ": systematic review, 21 articles, 89,168 patients; second cancers in 6.6% on average (endemic areas 4.9%, non-endemic 8.7%).",
    l(17237987) + ": 13 registries, 8,947 patients; more tongue cancer (SIR 11.1 in Singapore, 5.29 in Australia, Canada and Europe), and more lymphoma, brain cancer and myeloid leukaemia outside Singapore.",
    l(32308488) + ": planning study, 5 patients; modelled second cancer risk was lower with a simultaneous integrated boost than with a sequential boost for most organs, with no difference between IMRT and VMAT.",
], read=[ab(42732821), ab(37495725), ab(17237987), ab(32308488)], tags=[ABS])

LATE = S(SET, "Overall late toxicity, quality of life and second cancers", [LATEMA, LATES, QOL, QOLT, SPC],
         intro="Concurrent chemotherapy adds late toxicity, above all to hearing; second cancers rise steadily to 15 years after IMRT.")

BOXES = [(EARLY, x) for x in (DOSES, TL, NERVE, HEARG, HEAR, XERO, THY, MUC, DERM, NUT, DYS, SIN, ORN, SUPP, LATE)]

NAMES = {EARLY: ["bevacizumab vs steroids for brain necrosis", "Delphi consensus on hearing loss 2026", "mupirocin (NCT05893810)", "ulinastatin (NCT03387774)",
                 "early oral nutritional supplements (NCT04823468)", "acupuncture phase III (NCT01266044)", "thyroid V40 trial",
                 "Prince of Wales 15-year follow-up", "dose constraint table for organs at risk"]}

UNREADABLE = [
    "Thalidomide for radiation brain injury (Sci Transl Med 2023): science.org page not reachable; numbers from the Sun Yat-sen University news page, which does not give the share of NPC.",
    "Nerve growth factor for cerebral radiation necrosis, randomised phase II (Wang, Radiother Oncol 2016): only cited in another paper; sample size, results and share of NPC not read, so no entry.",
    "Tympanostomy tubes after radiotherapy (Xian 2013, PMID 23937016): record without abstract.",
    "Pregabalin trial: only an abstract page of the French cancer institute was read; share of NPC, authors, volume and pages not shown there.",
    "Acupuncture phase III (JAMA Netw Open 2019): number of nasopharyngeal carcinomas not found in the text as read.",
    "ClinicalTrials.gov records of NCT01869569 and NCT04152681 (apatinib for radiation brain injury) did not load.",
]
NO_RESULTS = [
    "Apatinib for radiation-induced brain injury (NCT04152681): status not readable, no published result found.",
    "Crisugabalin for radiotherapy-related neuropathic pain (NCT06766916): listed at ClinicalTrials.gov, no result found.",
    "Hippocampus avoidance in T4 NPC (NCT03411954): listed at ClinicalTrials.gov, no result found.",
    "OxyContin for mucositis pain in NPC (protocol, PMID 33285695): no result found.",
    "Multimodal programme for sarcopenia in NPC (pilot protocol, PMID 41787377): no result found.",
]
ERRORS = []
EXCLUDED = {
    "42516229": "retraction notice: the 2025 Front Nutr trial of nutritional support plans (doi 10.3389/fnut.2025.1503294) is retracted",
    "36456460": "IMRT vs VMAT dosimetric meta-analysis: belongs to npc_d_rt",
    "36683266": "toxicity of particle therapy meta-analysis: belongs to npc_d_rt",
    "31291379": "IMRT vs 2D meta-analysis: npc_d_rt", "26296274": "IMRT vs 2D/3D meta-analysis: npc_d_rt", "25546181": "IMRT vs 2D meta-analysis: npc_d_rt",
    "41653927": "immune-related adverse events meta-analysis: npc_c_io_metastatic",
    "11121628": "altered fractionation trial with excess neurological complications: npc_d_rt",
    "11567807": "1.6 Gy twice daily and temporal lobe necrosis: npc_d_rt (altered fractionation)",
    "36456461": "",
    "37859745": "machine learning models for temporal lobe injury, meta-analysis: diagnostic modelling, no treatment information",
    "37934054": "diffusion tensor imaging meta-analysis: diagnostic", "26953103": "MR spectroscopy meta-analysis: diagnostic",
    "35643546": "osteoradionecrosis of the jaw in cancers other than NPC",
    "33029749": "prognostic nutritional index meta-analysis: prognosis (npc_f_overview)", "32924631": "prognostic nutritional index meta-analysis: prognosis",
    "32919361": "prognostic nutritional index meta-analysis: prognosis", "34520494": "prognostic nutritional index, all head and neck",
    "28388349": "ophthalmic involvement in NPC: presentation, not toxicity",
}
EXCLUDED.pop("36456461")
