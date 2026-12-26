"""Head and neck sites, module A (December 2026): larynx preservation and advanced larynx and hypopharynx cancer, treatment evidence.

Covers the pages Head_&_Neck/Larynx/Overview and Head_&_Neck/Hypopharynx: larynx-preservation trials, surgery vs (chemo)radiotherapy,
radiotherapy trials limited to larynx and hypopharynx, induction chemo-immunotherapy, neck and salvage surgery, registry data on T4a.
Guidelines, staging and early glottic cancer are in other modules. All sources read 26 Dec 2026 (PubMed abstracts, PMC full text,
ClinicalTrials.gov, congress pages). Mixed larynx/hypopharynx preservation trials are in full on the larynx page.
"""
from neoro_lib import E, S, HTML, a, wiki
from hn_sites_common import PL, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

L = "Head_&_Neck/Larynx/Overview"
H = "Head_&_Neck/Hypopharynx"

# citation text, title, first author, year, doi (copied by script from the PubMed records)
R = {
    26681800: ('Janoray G, Pointreau Y, Garaud P, Chapet S, et al. Long-term Results of a Multicenter Randomized Phase III Trial of Induction Chemotherapy With Cisplatin, 5-fluorouracil, ± Docetaxel for Larynx Preservation. J Natl Cancer Inst 2016;108(4):djv368.', 'Long-term Results of a Multicenter Randomized Phase III Trial of Induction Chemotherapy With Cisplatin, 5-fluorouracil, ± Docetaxel for Larynx Preservation', 'Janoray', 2016, '10.1093/jnci/djv368'),
    19318632: ('Pointreau Y, Garaud P, Chapet S, Sire C, et al. Randomized trial of induction chemotherapy with cisplatin and 5-fluorouracil with or without docetaxel for larynx preservation. J Natl Cancer Inst 2009;101(7):498-506.', 'Randomized trial of induction chemotherapy with cisplatin and 5-fluorouracil with or without docetaxel for larynx preservation', 'Pointreau', 2009, '10.1093/jnci/djp007'),
    23341517: ('Lefebvre JL, Pointreau Y, Rolland F, Alfonsi M, et al. Induction chemotherapy followed by either chemoradiotherapy or bioradiotherapy for larynx preservation: the TREMPLIN randomized phase II study. J Clin Oncol 2013;31(7):853-9.', 'Induction chemotherapy followed by either chemoradiotherapy or bioradiotherapy for larynx preservation: the TREMPLIN randomized phase II study', 'Lefebvre', 2013, '10.1200/JCO.2012.42.3988'),
    32454417: ('Janoray G, Pointreau Y, Alfonsi M, Sire C, et al. Induction chemotherapy followed by cisplatin or cetuximab concomitant to radiotherapy for laryngeal/hypopharyngeal cancer: Long-term results of the TREMPLIN randomised GORTEC trial. Eur J Cancer 2020;133:86-93.', 'Induction chemotherapy followed by cisplatin or cetuximab concomitant to radiotherapy for laryngeal/hypopharyngeal cancer: Long-term results of the TREMPLIN randomised GORTEC trial', 'Janoray', 2020, '10.1016/j.ejca.2020.04.009'),
    30412221: ('Dietz A, Wichmann G, Kuhnt T, Pfreundner L, et al. Induction chemotherapy (IC) followed by radiotherapy (RT) versus cetuximab plus IC and RT in advanced laryngeal/hypopharyngeal cancer resectable only by total laryngectomy-final results of the larynx organ preservation trial DeLOS-II. Ann Oncol 2018;29(10):2105-2114.', 'Induction chemotherapy (IC) followed by radiotherapy (RT) versus cetuximab plus IC and RT in advanced laryngeal/hypopharyngeal cancer resectable only by total laryngectomy-final results of the larynx organ preservation trial DeLOS-II', 'Dietz', 2018, '10.1093/annonc/mdy332'),
    39777347: ("Wichmann G, Wald T, Zebralla V, Stoehr M, et al. Superior 125-month outcome through cetuximab in the larynx organ preservation trial DeLOS-II: a single study center's experience. Front Oncol 2024;14:1506840.", "Superior 125-month outcome through cetuximab in the larynx organ preservation trial DeLOS-II: a single study center's experience", 'Wichmann', 2024, '10.3389/fonc.2024.1506840'),
    19179556: ('Posner MR, Norris CM, Wirth LJ, Shin DM, et al. Sequential therapy for the locally advanced larynx and hypopharynx cancer subgroup in TAX 324: survival, surgery, and organ preservation. Ann Oncol 2009;20(5):921-7.', 'Sequential therapy for the locally advanced larynx and hypopharynx cancer subgroup in TAX 324: survival, surgery, and organ preservation', 'Posner', 2009, '10.1093/annonc/mdn752'),
    19283793: ('Lefebvre JL, Ang KK, Larynx Preservation Consensus Panel. Larynx preservation clinical trial design: key issues and recommendations--a consensus panel summary. Head Neck 2009;31(4):429-41.', 'Larynx preservation clinical trial design: key issues and recommendations--a consensus panel summary', 'Lefebvre', 2009, '10.1002/hed.21081'),
    40318658: ('Ferrari M, Mularoni F, Smussi D, Gaudioso P, et al. International consensus on laryngeal preservation strategies in laryngeal and hypopharyngeal cancer. Lancet Oncol 2025;26(5):e264-e281.', 'International consensus on laryngeal preservation strategies in laryngeal and hypopharyngeal cancer', 'Ferrari', 2025, '10.1016/S1470-2045(25)00020-8'),
    10768432: ('Pignon JP, Bourhis J, Domenge C, Designé L. Chemotherapy added to locoregional treatment for head and neck squamous-cell carcinoma: three meta-analyses of updated individual data. MACH-NC Collaborative Group. Meta-Analysis of Chemotherapy on Head and Neck Cancer. Lancet 2000;355(9208):949-55.', 'Chemotherapy added to locoregional treatment for head and neck squamous-cell carcinoma: three meta-analyses of updated individual data. MACH-NC Collaborative Group. Meta-Analysis of Chemotherapy on Head and Neck Cancer', 'Pignon', 2000, None),
    21684027: ('Blanchard P, Baujat B, Holostenco V, Bourredjem A, et al. Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): a comprehensive analysis by tumour site. Radiother Oncol 2011;100(1):33-40.', 'Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): a comprehensive analysis by tumour site', 'Blanchard', 2011, '10.1016/j.radonc.2011.05.036'),
    42528018: ('Capriotti V, Cin ED, De Stefani A, Nardone M, et al. Treatment of Locally Advanced Layngohypopharyngeal Cancers: A Network Meta-Analysis. Laryngoscope 2026;136(12):5186-5198.', 'Treatment of Locally Advanced Layngohypopharyngeal Cancers: A Network Meta-Analysis', 'Capriotti', 2026, '10.1002/lary.70780'),
    38461656: ('Pfuetzenreiter EG, Ferreron GF, Sadka JZ, Souza ABP, et al. Total laryngectomy vs. non-surgical organ preservation in advanced laryngeal cancer: a metanalysis. Braz J Otorhinolaryngol 2024;90(3):101404.', 'Total laryngectomy vs. non-surgical organ preservation in advanced laryngeal cancer: a metanalysis', 'Pfuetzenreiter', 2024, '10.1016/j.bjorl.2024.101404'),
    41329200: ('Merdad M, Mogharbel A, Alghamdi AS, Almansouri OS, et al. Comparative effectiveness of total laryngectomy versus organ preservation in T3 laryngeal cancer: a systematic review and meta-analysis. Eur Arch Otorhinolaryngol 2026;283(5):2689-2728.', 'Comparative effectiveness of total laryngectomy versus organ preservation in T3 laryngeal cancer: a systematic review and meta-analysis', 'Merdad', 2026, '10.1007/s00405-025-09869-w'),
    29794737: ('Tang ZX, Gong JL, Wang YH, Li ZH, et al. Efficacy comparison between primary total laryngectomy and nonsurgical organ-preservation strategies in treatment of advanced stage laryngeal cancer: A meta-analysis. Medicine (Baltimore) 2018;97(21):e10625.', 'Efficacy comparison between primary total laryngectomy and nonsurgical organ-preservation strategies in treatment of advanced stage laryngeal cancer: A meta-analysis', 'Tang', 2018, '10.1097/MD.0000000000010625'),
    9738804: ('Terrell JE, Fisher SG, Wolf GT. Long-term quality of life after treatment of laryngeal cancer. The Veterans Affairs Laryngeal Cancer Study Group. Arch Otolaryngol Head Neck Surg 1998;124(9):964-71.', 'Long-term quality of life after treatment of laryngeal cancer. The Veterans Affairs Laryngeal Cancer Study Group', 'Terrell', 1998, '10.1001/archotol.124.9.964'),
    9597955: ('Hillman RE, Walsh MJ, Wolf GT, Fisher SG, et al. Functional outcomes following treatment for advanced laryngeal cancer. Part I--Voice preservation in advanced laryngeal cancer. Part II--Laryngectomy rehabilitation: the state of the art in the VA System. Research Speech-Language Pathologists. Department of Veterans Affairs Laryngeal Cancer Study Group. Ann Otol Rhinol Laryngol Suppl 1998;172:1-27.', 'Functional outcomes following treatment for advanced laryngeal cancer. Part I--Voice preservation in advanced laryngeal cancer. Part II--Laryngectomy rehabilitation: the state of the art in the VA System. Research Speech-Language Pathologists. Department of Veterans Affairs Laryngeal Cancer Study Group', 'Hillman', 1998, None),
    16012523: ('Soo KC, Tan EH, Wee J, Lim D, et al. Surgery and adjuvant radiotherapy vs concurrent chemoradiotherapy in stage III/IV nonmetastatic squamous cell head and neck cancer: a randomised comparison. Br J Cancer 2005;93(3):279-86.', 'Surgery and adjuvant radiotherapy vs concurrent chemoradiotherapy in stage III/IV nonmetastatic squamous cell head and neck cancer: a randomised comparison', 'Soo', 2005, '10.1038/sj.bjc.6602696'),
    26068492: ('Grover S, Swisher-McClure S, Mitra N, Li J, et al. Total Laryngectomy Versus Larynx Preservation for T4a Larynx Cancer: Patterns of Care and Survival Outcomes. Int J Radiat Oncol Biol Phys 2015;92(3):594-601.', 'Total Laryngectomy Versus Larynx Preservation for T4a Larynx Cancer: Patterns of Care and Survival Outcomes', 'Grover', 2015, '10.1016/j.ijrobp.2015.03.004'),
    27727461: ('Stokes WA, Jones BL, Bhatia S, Oweida AJ, et al. A comparison of overall survival for patients with T4 larynx cancer treated with surgical versus organ-preservation approaches: A National Cancer Data Base analysis. Cancer 2017;123(4):600-608.', 'A comparison of overall survival for patients with T4 larynx cancer treated with surgical versus organ-preservation approaches: A National Cancer Data Base analysis', 'Stokes', 2017, '10.1002/cncr.30382'),
    41403196: ('Fu BJ, Potter AL, Pipkorn P, Kraimer KL, et al. Differences in Survival Following Surgery Versus Chemoradiotherapy for Clinical Stage T4a Laryngeal Squamous Cell Carcinoma: A Propensity Score-Matched Analysis. Head Neck 2026;48(5):1319-1331.', 'Differences in Survival Following Surgery Versus Chemoradiotherapy for Clinical Stage T4a Laryngeal Squamous Cell Carcinoma: A Propensity Score-Matched Analysis', 'Fu', 2026, '10.1002/hed.70114'),
    41074679: ('Orr AJ, Topf MC, Zitsch RP, Tassone PT. Trend in Initial Management of T4 Laryngeal Squamous Cell Carcinoma. Head Neck 2026;48(3):696-707.', 'Trend in Initial Management of T4 Laryngeal Squamous Cell Carcinoma', 'Orr', 2026, '10.1002/hed.70067'),
    31136370: ('Bates JE, Amdur RJ, Morris CM, Hitchcock KE, et al. Curative-dose Chemoradiotherapy Versus Total Laryngectomy For Stage T3-T4 Squamous Cell Carcinoma of the Larynx: An "Apples-to-Apples" Analysis of the National Cancer Database. Am J Clin Oncol 2019;42(6):527-533.', 'Curative-dose Chemoradiotherapy Versus Total Laryngectomy For Stage T3-T4 Squamous Cell Carcinoma of the Larynx: An "Apples-to-Apples" Analysis of the National Cancer Database', 'Bates', 2019, '10.1097/COC.0000000000000550'),
    36196859: ('Schlafstein AJ, Goyal S, Amini A, Karam SD, et al. The impact of operability status on outcomes in patients with T4 larynx cancer undergoing larynx preservation. Head Neck 2022;44(12):2854-2864.', 'The impact of operability status on outcomes in patients with T4 larynx cancer undergoing larynx preservation', 'Schlafstein', 2022, '10.1002/hed.27204'),
    34609937: ('Voora RS, Panuganti BA, Flagg M, Nelson T, et al. Patterns of Failure After Definitive Treatment of T4a Larynx Cancer. Otolaryngol Head Neck Surg 2022;167(2):274-285.', 'Patterns of Failure After Definitive Treatment of T4a Larynx Cancer', 'Voora', 2022, '10.1177/01945998211049211'),
    37480246: ('Ideker HC, Walker RJ, Mazul A, Massa ST. Determining the Efficacy of Surgical Versus Non-Surgical Management in T3M0 Laryngeal Cancer With Cord Fixation. Ann Otol Rhinol Laryngol 2024;133(1):78-86.', 'Determining the Efficacy of Surgical Versus Non-Surgical Management in T3M0 Laryngeal Cancer With Cord Fixation', 'Ideker', 2024, '10.1177/00034894231187478'),
    23182993: ('Forastiere AA, Zhang Q, Weber RS, Maor MH, et al. Long-term results of RTOG 91-11: a comparison of three nonsurgical treatment strategies to preserve the larynx in patients with locally advanced larynx cancer. J Clin Oncol 2013;31(7):845-52.', 'Long-term results of RTOG 91-11: a comparison of three nonsurgical treatment strategies to preserve the larynx in patients with locally advanced larynx cancer', 'Forastiere', 2013, '10.1200/JCO.2012.43.6097'),
    27494036: ('Henriques De Figueiredo B, Fortpied C, Menis J, Lefebvre JL, et al. Long-term update of the 24954 EORTC phase III trial on larynx preservation. Eur J Cancer 2016;65:109-12.', 'Long-term update of the 24954 EORTC phase III trial on larynx preservation', 'Henriques De Figueiredo', 2016, '10.1016/j.ejca.2016.06.024'),
    24452673: ('Bottomley A, Tridello G, Coens C, Rolland F, et al. An international phase 3 trial in head and neck cancer: quality of life and symptom results: EORTC 24954 on behalf of the EORTC Head and Neck and the EORTC Radiation Oncology Group. Cancer 2014;120(3):390-8.', 'An international phase 3 trial in head and neck cancer: quality of life and symptom results: EORTC 24954 on behalf of the EORTC Head and Neck and the EORTC Radiation Oncology Group', 'Bottomley', 2014, '10.1002/cncr.28392'),
    19176454: ('Lefebvre JL, Rolland F, Tesselaar M, Bardet E, et al. Phase 3 randomized trial on larynx preservation comparing sequential vs alternating chemotherapy and radiotherapy. J Natl Cancer Inst 2009;101(3):142-52.', 'Phase 3 randomized trial on larynx preservation comparing sequential vs alternating chemotherapy and radiotherapy', 'Lefebvre', 2009, '10.1093/jnci/djn460'),
    34256319: ('Nutting CM, Griffin CL, Sanghera P, Foran B, et al. Dose-escalated intensity-modulated radiotherapy in patients with locally advanced laryngeal and hypopharyngeal cancers: ART DECO, a phase III randomised controlled trial. Eur J Cancer 2021;153:242-256.', 'Dose-escalated intensity-modulated radiotherapy in patients with locally advanced laryngeal and hypopharyngeal cancers: ART DECO, a phase III randomised controlled trial', 'Nutting', 2021, '10.1016/j.ejca.2021.05.021'),
    22508814: ('Janssens GO, Rademakers SE, Terhaard CH, Doornaert PA, et al. Accelerated radiotherapy with carbogen and nicotinamide for laryngeal cancer: results of a phase III randomized trial. J Clin Oncol 2012;30(15):1777-83.', 'Accelerated radiotherapy with carbogen and nicotinamide for laryngeal cancer: results of a phase III randomized trial', 'Janssens', 2012, '10.1200/JCO.2011.35.9315'),
    24452791: ('Janssens GO, Rademakers SE, Terhaard CH, Doornaert PA, et al. Improved recurrence-free survival with ARCON for anemic patients with laryngeal cancer. Clin Cancer Res 2014;20(5):1345-54.', 'Improved recurrence-free survival with ARCON for anemic patients with laryngeal cancer', 'Janssens', 2014, '10.1158/1078-0432.CCR-13-1730'),
    24424106: ('Janssens GO, van Bockel LW, Doornaert PA, Bijl HP, et al. Computed tomography-based tumour volume as a predictor of outcome in laryngeal cancer: results of the phase 3 ARCON trial. Eur J Cancer 2014;50(6):1112-9.', 'Computed tomography-based tumour volume as a predictor of outcome in laryngeal cancer: results of the phase 3 ARCON trial', 'Janssens', 2014, '10.1016/j.ejca.2013.12.012'),
    27389475: ('Bonner J, Giralt J, Harari P, Spencer S, et al. Cetuximab and Radiotherapy in Laryngeal Preservation for Cancers of the Larynx and Hypopharynx: A Secondary Analysis of a Randomized Clinical Trial. JAMA Otolaryngol Head Neck Surg 2016;142(9):842-9.', 'Cetuximab and Radiotherapy in Laryngeal Preservation for Cancers of the Larynx and Hypopharynx: A Secondary Analysis of a Randomized Clinical Trial', 'Bonner', 2016, '10.1001/jamaoto.2016.1228'),
    2185865: ('Wiernik G, Bates TD, Bleehen NM, Brindle JM, et al. Final report of the general clinical results of the British Institute of Radiology fractionation study of 3F/wk versus 5F/wk in radiotherapy of carcinoma of the laryngo-pharynx. Br J Radiol 1990;63(747):169-80.', 'Final report of the general clinical results of the British Institute of Radiology fractionation study of 3F/wk versus 5F/wk in radiotherapy of carcinoma of the laryngo-pharynx', 'Wiernik', 1990, '10.1259/0007-1285-63-747-169'),
    2021797: ('Wiernik G, Alcock CJ, Bates TD, Brindle JM, et al. Final report on the second British Institute of Radiology fractionation study: short versus long overall treatment times for radiotherapy of carcinoma of the laryngo-pharynx. Br J Radiol 1991;64(759):232-41.', 'Final report on the second British Institute of Radiology fractionation study: short versus long overall treatment times for radiotherapy of carcinoma of the laryngo-pharynx', 'Wiernik', 1991, '10.1259/0007-1285-64-759-232'),
    30734627: ('Li M, Zhang T, Tan B, Yu M, et al. Role of postoperative adjuvant radiotherapy for locally advanced laryngeal cancer: a meta-analysis. Acta Otolaryngol 2019;139(2):172-177.', 'Role of postoperative adjuvant radiotherapy for locally advanced laryngeal cancer: a meta-analysis', 'Li', 2019, '10.1080/00016489.2018.1542159'),
    10562681: ('Brazilian Head and Neck Cancer Study Group. End results of a prospective trial on elective lateral neck dissection vs type III modified radical neck dissection in the management of supraglottic and transglottic carcinomas. Head Neck 1999;21(8):694-702.', 'End results of a prospective trial on elective lateral neck dissection vs type III modified radical neck dissection in the management of supraglottic and transglottic carcinomas', 'Brazilian Head and Neck Cancer Study Group', 1999, '10.1002/(sici)1097-0347(199912)21:8<694::aid-hed3>3.0.co;2-b'),
    31422220: ('Lin C, Puram SV, Bulbul MG, Sethi RK, et al. Elective neck dissection for salvage laryngectomy: A systematic review and meta-analysis. Oral Oncol 2019;96:97-104.', 'Elective neck dissection for salvage laryngectomy: A systematic review and meta-analysis', 'Lin', 2019, '10.1016/j.oraloncology.2019.07.008'),
    27265037: ('Hasan Z, Dwivedi RC, Gunaratne DA, Virk SA, et al. Systematic review and meta-analysis of the complications of salvage total laryngectomy. Eur J Surg Oncol 2017;43(1):42-51.', 'Systematic review and meta-analysis of the complications of salvage total laryngectomy', 'Hasan', 2017, '10.1016/j.ejso.2016.05.017'),
    16380415: ('Urba S, Wolf G, Eisbruch A, Worden F, et al. Single-cycle induction chemotherapy selects patients with advanced laryngeal cancer for combined chemoradiation: a new treatment paradigm. J Clin Oncol 2006;24(4):593-8.', 'Single-cycle induction chemotherapy selects patients with advanced laryngeal cancer for combined chemoradiation: a new treatment paradigm', 'Urba', 2006, '10.1200/JCO.2005.01.2047'),
    35416374: ('Swiecicki PL, Bellile E, Casper K, Chinn SB, et al. Randomized trial of laryngeal organ preservation evaluating two cycles of induction chemotherapy with platinum, docetaxel, and a novel Bcl-xL inhibitor. Head Neck 2022;44(7):1509-1519.', 'Randomized trial of laryngeal organ preservation evaluating two cycles of induction chemotherapy with platinum, docetaxel, and a novel Bcl-xL inhibitor', 'Swiecicki', 2022, '10.1002/hed.27043'),
    37955629: ('Ou X, Zhai R, Wei W, Chen J, et al. Induction Toripalimab and Chemotherapy for Organ Preservation in Locally Advanced Laryngeal and Hypopharyngeal Cancer: A Single-Arm Phase II Clinical Trial. Clin Cancer Res 2024;30(2):344-355.', 'Induction Toripalimab and Chemotherapy for Organ Preservation in Locally Advanced Laryngeal and Hypopharyngeal Cancer: A Single-Arm Phase II Clinical Trial', 'Ou', 2024, '10.1158/1078-0432.CCR-23-2398'),
    41250807: ('Trinconi Cunha M, Sewastjanow-Silva M, Holsinger FC, Garden AS, et al. Chemotherapy alone for stage II-IVa laryngeal squamous cell carcinoma: A 20-year follow-up. Cancer 2025;131(23):e70177.', 'Chemotherapy alone for stage II-IVa laryngeal squamous cell carcinoma: A 20-year follow-up', 'Trinconi Cunha', 2025, '10.1002/cncr.70177'),
    38898018: ('Gong H, Tian S, Ding H, Tao L, et al. Camrelizumab-based induction chemoimmunotherapy in locally advanced stage hypopharyngeal carcinoma: phase II clinical trial. Nat Commun 2024;15(1):5251.', 'Camrelizumab-based induction chemoimmunotherapy in locally advanced stage hypopharyngeal carcinoma: phase II clinical trial', 'Gong', 2024, '10.1038/s41467-024-49121-3'),
    40714514: ('Gui L, Xie Z, Zhang W, Chen X, et al. Tislelizumab plus nab-paclitaxel and cisplatin as induction immunochemotherapy for organ preservation of locally advanced hypopharyngeal squamous cell carcinoma: a single-arm phase II trial. ESMO Open 2025;10(8):105505.', 'Tislelizumab plus nab-paclitaxel and cisplatin as induction immunochemotherapy for organ preservation of locally advanced hypopharyngeal squamous cell carcinoma: a single-arm phase II trial', 'Gui', 2025, '10.1016/j.esmoop.2025.105505'),
    42765138: ('Zhao D, Wan M, Xu X, Huang Z, et al. Toripalimab Plus TPF as Induction Chemoimmunotherapy for the Treatment of Locally Advanced Hypopharyngeal Carcinoma: A Prospective Phase II Study. Head Neck 2026, online ahead of print.', 'Toripalimab Plus TPF as Induction Chemoimmunotherapy for the Treatment of Locally Advanced Hypopharyngeal Carcinoma: A Prospective Phase II Study', 'Zhao', 2026, '10.1002/hed.70417'),
    42498484: ('Geng Z, Chen N, Wei J, Liu K, et al. Induction toripalimab plus chemotherapy sequential concurrent chemoradiotherapy with nimotuzumab followed by toripalimab maintenance in stage IVB hypopharyngeal squamous cell carcinoma: a single-arm phase 2 study. J Immunother Cancer 2026;14(7):e015325.', 'Induction toripalimab plus chemotherapy sequential concurrent chemoradiotherapy with nimotuzumab followed by toripalimab maintenance in stage IVB hypopharyngeal squamous cell carcinoma: a single-arm phase 2 study', 'Geng', 2026, '10.1136/jitc-2026-015325'),
    322836: ('Vandenbrouck C, Sancho H, Le Fur R, Richard JM, et al. Results of a randomized clinical trial of preoperative irradiation versus postoperative in treatment of tumors of the hypopharynx. Cancer 1977;39(4):1445-9.', 'Results of a randomized clinical trial of preoperative irradiation versus postoperative in treatment of tumors of the hypopharynx', 'Vandenbrouck', 1977, '10.1002/1097-0142(197704)39:4<1445::aid-cncr2820390415>3.0.co;2-6'),
    360853: ('Strong MS, Vaughan CW, Kayne HL, Aral IM, et al. A randomized trial of preoperative radiotherapy in cancer of the oropharynx and hypopharynx. Am J Surg 1978;136(4):494-500.', 'A randomized trial of preoperative radiotherapy in cancer of the oropharynx and hypopharynx', 'Strong', 1978, '10.1016/0002-9610(78)90268-4'),
    28179586: ('Yi J, Huang X, Xu Z, Liu S, et al. Phase III randomized trial of preoperative concurrent chemoradiotherapy versus preoperative radiotherapy for patients with locally advanced head and neck squamous cell carcinoma. Oncotarget 2017;8(27):44842-44850.', 'Phase III randomized trial of preoperative concurrent chemoradiotherapy versus preoperative radiotherapy for patients with locally advanced head and neck squamous cell carcinoma', 'Yi', 2017, '10.18632/oncotarget.15107'),
    1695801: ('Jortay A, Demard F, Dalesio O, Blanchet C, et al. A randomized EORTC study on the effect of preoperative polychemotherapy in pyriform sinus carcinoma treated by pharyngolaryngectomy and irradiation. Results from 5 to 10 years. Acta Chir Belg 1990;90(3):115-22.', 'A randomized EORTC study on the effect of preoperative polychemotherapy in pyriform sinus carcinoma treated by pharyngolaryngectomy and irradiation. Results from 5 to 10 years', 'Jortay', 1990, None),
    8688215: ('Gedouin D, Desprez P, Perron JJ, Fleury F, et al. [Cancers of the base of the tongue and hypopharynx: results of a multicenter randomized trial of chemotherapy prior to locoregional treatment]. Bull Cancer Radiother 1996;83(2):104-7.', '[Cancers of the base of the tongue and hypopharynx: results of a multicenter randomized trial of chemotherapy prior to locoregional treatment]', 'Gedouin', 1996, None),
    22492697: ('Lefebvre JL, Andry G, Chevalier D, Luboinski B, et al. Laryngeal preservation with induction chemotherapy for hypopharyngeal squamous cell carcinoma: 10-year results of EORTC trial 24891. Ann Oncol 2012;23(10):2708-2714.', 'Laryngeal preservation with induction chemotherapy for hypopharyngeal squamous cell carcinoma: 10-year results of EORTC trial 24891', 'Lefebvre', 2012, '10.1093/annonc/mds065'),
    9149168: ('Beauvillain C, Mahé M, Bourdin S, Peuvrel P, et al. Final results of a randomized trial comparing chemotherapy plus radiotherapy with chemotherapy plus surgery plus radiotherapy in locally advanced resectable hypopharyngeal carcinomas. Laryngoscope 1997;107(5):648-53.', 'Final results of a randomized trial comparing chemotherapy plus radiotherapy with chemotherapy plus surgery plus radiotherapy in locally advanced resectable hypopharyngeal carcinomas', 'Beauvillain', 1997, '10.1097/00005537-199705000-00017'),
    36445884: ('Panda S, Sakthivel P, Gurusamy KS, Sharma A, et al. Treatment options for resectable hypopharyngeal squamous cell carcinoma: A systematic review and meta-analysis of randomized controlled trials. PLoS One 2022;17(11):e0277460.', 'Treatment options for resectable hypopharyngeal squamous cell carcinoma: A systematic review and meta-analysis of randomized controlled trials', 'Panda', 2022, '10.1371/journal.pone.0277460'),
    32422386: ('Cui J, Wang L, Piao J, Huang H, et al. Initial surgical versus non-surgical treatments for advanced hypopharyngeal cancer: A meta-analysis with trial sequential analysis. Int J Surg 2020;82:249-259.', 'Initial surgical versus non-surgical treatments for advanced hypopharyngeal cancer: A meta-analysis with trial sequential analysis', 'Cui', 2020, '10.1016/j.ijsu.2020.04.059'),
    29891019: ('Habib A. Management of advanced hypopharyngeal carcinoma: systematic review of survival following surgical and non-surgical treatments. J Laryngol Otol 2018;132(5):385-400.', 'Management of advanced hypopharyngeal carcinoma: systematic review of survival following surgical and non-surgical treatments', 'Habib', 2018, '10.1017/S0022215118000555'),
    32074753: ('Fan JM, Wen SX, Wang BQ, Huangfu H, et al. [Meta-analysis of comparison for efficacies between surgical plus radio(chemo)therapy and non-surgery chemoradiotherapy treatment strategies for advanced hypopharyngeal cancer]. Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi 2020;55(2):144-149.', '[Meta-analysis of comparison for efficacies between surgical plus radio(chemo)therapy and non-surgery chemoradiotherapy treatment strategies for advanced hypopharyngeal cancer]', 'Fan', 2020, '10.3760/cma.j.issn.1673-0860.2020.02.011'),
    34418696: ('Hochfelder CG, Mehta V, Kabarriti R, McGinn AP, et al. Survival analysis of patients with advanced hypopharyngeal cancer comparing patients who received primary surgery to those who received chemoradiation: An analysis of the NCDB. Oral Oncol 2021;121:105470.', 'Survival analysis of patients with advanced hypopharyngeal cancer comparing patients who received primary surgery to those who received chemoradiation: An analysis of the NCDB', 'Hochfelder', 2021, '10.1016/j.oraloncology.2021.105470'),
    39133449: ('Omura G, Eguchi K, Yoshimoto S, Honma Y, et al. Survival Outcome Superiority of Total Pharyngolaryngectomy Compared with Chemoradiotherapy for T4aM0 Hypopharyngeal Squamous Cell Carcinoma: A Nationwide Database Study of Japan. Ann Surg Oncol 2024;31(12):8206-8213.', 'Survival Outcome Superiority of Total Pharyngolaryngectomy Compared with Chemoradiotherapy for T4aM0 Hypopharyngeal Squamous Cell Carcinoma: A Nationwide Database Study of Japan', 'Omura', 2024, '10.1245/s10434-024-15994-3'),
    31345382: ('Petersen JF, Arends CR, van der Noort V, Al-Mamgani A, et al. Laryngo-esophageal dysfunction free survival and propensity score matched analysis comparing organ preservation and total laryngectomy in hypopharynx cancer. Oral Oncol 2019;95:143-149.', 'Laryngo-esophageal dysfunction free survival and propensity score matched analysis comparing organ preservation and total laryngectomy in hypopharynx cancer', 'Petersen', 2019, '10.1016/j.oraloncology.2019.06.018'),
    42507334: ('Zhao DW, Li SR, Yang F, Guo XF, et al. Comparison of induction chemotherapy followed by concurrent chemoradiotherapy versus neoadjuvant chemotherapy followed by surgery and (chemo)radiotherapy in locoregionally advanced hypopharyngeal carcinoma: a prospective cohort study. Clin Transl Oncol 2026, online ahead of print.', 'Comparison of induction chemotherapy followed by concurrent chemoradiotherapy versus neoadjuvant chemotherapy followed by surgery and (chemo)radiotherapy in locoregionally advanced hypopharyngeal carcinoma: a prospective cohort study', 'Zhao', 2026, '10.1007/s12094-026-04492-5'),
    36447152: ('Luo X, Huang X, Luo J, Xiao J, et al. Induction TPF followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in locally advanced hypopharyngeal cancer: a preliminary analysis of a randomized phase 2 trial. BMC Cancer 2022;22(1):1235.', 'Induction TPF followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in locally advanced hypopharyngeal cancer: a preliminary analysis of a randomized phase 2 trial', 'Luo', 2022, '10.1186/s12885-022-10306-y'),
    19449227: ('Prades JM, Lallemant B, Garrel R, Reyt E, et al. Randomized phase III trial comparing induction chemotherapy followed by radiotherapy to concomitant chemoradiotherapy for laryngeal preservation in T3M0 pyriform sinus carcinoma. Acta Otolaryngol 2010;130(1):150-5.', 'Randomized phase III trial comparing induction chemotherapy followed by radiotherapy to concomitant chemoradiotherapy for laryngeal preservation in T3M0 pyriform sinus carcinoma', 'Prades', 2010, '10.3109/00016480902914080'),
    38945011: ('Benjamin WJ, Feng AL, Heft Neal M, Bellile E, et al. Utility of bioselection with neoadjuvant chemotherapy for organ preservation in patients with T4 laryngeal cancer. Oral Oncol 2024;156:106917.', 'Utility of bioselection with neoadjuvant chemotherapy for organ preservation in patients with T4 laryngeal cancer', 'Benjamin', 2024, '10.1016/j.oraloncology.2024.106917'),
    40356754: ('Crosetti E, Lorenzi A, Prizio C, Sprio AE, et al. Opportunities and limits of open partial horizontal laryngectomies for naïve T3-T4a laryngeal cancer: a systematic review and meta-analysis. Front Oncol 2025;15:1550079.', 'Opportunities and limits of open partial horizontal laryngectomies for naïve T3-T4a laryngeal cancer: a systematic review and meta-analysis', 'Crosetti', 2025, '10.3389/fonc.2025.1550079'),
    39239277: ('Wichmann G, Wald T, Pirlich M, Napp J, et al. The European Larynx Organ Preservation Study [MK-3475-C44]. Front Oncol 2024;14:1433238.', 'The European Larynx Organ Preservation Study [MK-3475-C44]', 'Wichmann', 2024, '10.3389/fonc.2024.1433238'),
    28757375: ('Lacas B, Bourhis J, Overgaard J, Zhang Q, et al. Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis. Lancet Oncol 2017;18(9):1221-1237.', 'Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis', 'Lacas', 2017, '10.1016/S1470-2045(17)30458-8'),
    1993628: ('Tupchong L, Scott CB, Blitzer PH, Marcial VA, et al. Randomized study of preoperative versus postoperative radiation therapy in advanced head and neck carcinoma: long-term follow-up of RTOG study 73-03. Int J Radiat Oncol Biol Phys 1991;20(1):21-8.', 'Randomized study of preoperative versus postoperative radiation therapy in advanced head and neck carcinoma: long-term follow-up of RTOG study 73-03', 'Tupchong', 1991, '10.1016/0360-3016(91)90133-o'),
}


def c(pmid):
    """Citation with its links."""
    t, title, first, year, doi = R[pmid]
    return t + sp(PL(title, first, year, pmid=pmid, doi=doi))


def ab(pmid, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def pmc(i, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/")


def nct(i):
    return (f"ClinicalTrials.gov {i}", f"https://clinicaltrials.gov/study/{i}")


RCT = "Phase III RCT"
RCTX = "Randomised trial"
SEC = "Secondary analysis of an RCT"

LARYNX = "/wiki/Radiation_Oncology/Head_%26_Neck/Larynx/Overview"

# =====================================================================================================================
#                                                       LARYNX PAGE
# =====================================================================================================================

# ---------------------------------------------------------------- surgery / post-op RT / neck

PORT = E("Meta-analysis, postoperative RT", "locally advanced larynx cancer, surgery with vs without RT", [
    "7 published studies, 2007 patients. The abstract does not state the study designs; no randomised trial limited to this question was found in our search.",
    c(30734627),
    "RT vs no RT: OS HR 0.67 (95% CI 0.56-0.79); DFS HR 0.72 (0.53-0.99); local control HR 0.29 (0.09-0.99).",
    "Conclusion: postoperative RT could improve survival after surgery for locally advanced larynx cancer. Selection bias cannot be excluded.",
], read=[ab(30734627)], tags=[META, ABS])

BRNECK = E("Brazilian Head and Neck Cancer Study Group", "elective lateral vs type III modified radical neck dissection, T2-T4 N0 supraglottic or transglottic cancer", [
    "Randomised, 1990 to December 1993, 132 patients: 71 modified radical (13 bilateral), 61 lateral (18 bilateral).",
    c(10562681),
    "Occult nodes in 26%, mostly in levels II and III. Ipsilateral neck recurrence 4 (modified radical) vs 2 (lateral).",
    "5-year OS 72.3% (modified radical) vs 62.4% (lateral), log-rank p=0.312. Complications and hospital stay similar.",
    "Conclusion: supports lateral neck dissection as elective neck treatment.",
], read=[ab(10562681)], tags=[RCTX, ABS])

SALVND = E("Meta-analysis, elective neck dissection at salvage laryngectomy", "recurrent larynx cancer, clinically N0 neck", [
    "19 studies, random effects.",
    c(31422220),
    "Occult nodes 14% overall (95% CI 11-17): supraglottic 24%, transglottic 17%, glottic 9%; recurrent T3-T4 21% vs T1-T2 9% (RR 2.17, 1.23-3.63, p=0.003).",
    "Complications with vs without neck dissection: RR 1.72 (0.96-3.10), p=0.07.",
], read=[ab(31422220)], tags=[META, ABS])

SALVTL = E("Meta-analysis, complications of salvage total laryngectomy", "after (chemo)RT", [
    "50 studies, 3292 patients, published 2000-2015.",
    c(27265037),
    "Pharyngocutaneous fistula 28.9% (95% CI 25.5-32.5); overall complication rate 67.5%.",
], read=[ab(27265037)], tags=[META, ABS])

# ---------------------------------------------------------------- larynx preservation

ENDP = E("Larynx Preservation Consensus Panel 2009: the endpoint", "design of phase III trials", [
    c(19283793),
    "New endpoint, laryngo-oesophageal dysfunction-free survival (LEDFS). Events: death, local relapse, total or partial laryngectomy, tracheotomy at 2 years or later, feeding tube at 2 years or later.",
    "Suggested trial population: T2-T3 larynx or hypopharynx cancer not suitable for partial laryngectomy; exclude patients with laryngeal dysfunction or older than 70 years.",
    "Why it matters when trials are compared: 'larynx preservation' (larynx in place), laryngectomy-free survival (larynx in place and alive) and LEDFS (also working) give very different figures in the same patients.",
], read=[ab(19283793)], tags=["Consensus", ABS])

G2000 = E("GORTEC 2000-01 (France)", "induction TPF vs PF, then RT in responders; stage III-IV larynx or hypopharynx cancer needing total laryngectomy", [
    "Randomised phase III, 213 patients (TPF 110, PF 103). Three cycles; responders had RT with or without further chemotherapy, non-responders total laryngectomy and RT. Primary endpoint: 3-year larynx preservation.",
    c(19318632),
    c(26681800),
    ("Outcomes (TPF vs PF):", [
        "Response 80.0% vs 59.2%, p=0.002; 3-year larynx preservation 70.3% vs 57.5%, p=0.03 (median follow-up 36 months).",
        "Long-term, median follow-up 105 months: larynx preservation at 5 years 74.0% vs 58.1%, at 10 years 70.3% vs 46.5%, p=0.01.",
        "Larynx dysfunction-free survival at 5 years 67.2% vs 46.5%, at 10 years 63.7% vs 37.2%, p=0.001.",
        "OS, DFS and locoregional control: not significantly different.",
    ]),
    "Toxicity: more grade 4 and febrile neutropenia with TPF; more grade 3-4 stomatitis and thrombocytopenia and grade 4 creatinine rise with PF. Late grade 3-4 laryngeal toxicity 9.3% vs 17.1%, p=0.038.",
    "Conclusion: if induction chemotherapy is used for larynx preservation, TPF is preferred to PF. The trial had no concurrent chemo-RT arm.",
], read=[ab(19318632, "PubMed abstract 2009"), ab(26681800, "PubMed abstract 2016")], tags=[RCT, ABS])

TAX = E("TAX 324, larynx and hypopharynx subgroup", "induction TPF vs PF, then chemo-RT with weekly carboplatin", [
    "Subgroup of a phase III trial: 166 of 501 patients (TPF 90, PF 76); 123 were operable. Whole trial: see " + hn("Neoadjuvant_Chemo", "neoadjuvant chemotherapy") + ".",
    c(19179556),
    "TPF vs PF: median OS 59 vs 24 months, HR 0.62 (95% CI 0.41-0.94), p=0.024; median PFS 21 vs 11 months, HR 0.66 (0.45-0.97), p=0.032.",
    "Operable patients: laryngectomy-free survival HR 0.59 (0.37-0.95), p=0.030; 3-year rate 52% vs 32%; surgery in 22% vs 42%, p=0.030.",
], read=[ab(19179556)], tags=["Subgroup of an RCT", ABS])

TREM = E("TREMPLIN (GORTEC, France)", "after induction TPF: RT + cisplatin vs RT + cetuximab, stage III-IV larynx or hypopharynx cancer", [
    "Randomised phase II. 153 enrolled for three TPF cycles; 116 responders (50% or more) randomised to RT 70 Gy with cisplatin 100 mg/m2 x3 (60) or weekly cetuximab (56). Primary endpoint: larynx preservation 3 months after treatment.",
    c(23341517),
    c(32454417),
    ("Outcomes (cisplatin vs cetuximab):", [
        "Larynx preservation at 3 months 95% vs 93%; larynx function preservation at 18 months 87% vs 82%; OS at 18 months 92% vs 89%; none significant.",
        "Long-term, median follow-up 77.5 months: 5-year OS 66.6% vs 66.9%, p=0.9; locoregional control 79.8% vs 67.8%, p=0.18; LEDFS 62.2% (95% CI 49.7-74.8) vs 56.2% (43.0-69.4), p=0.38.",
    ]),
    "Late grade 3-4 toxicity: salivary 10.3% vs 9.8%, laryngeal 6.8% vs 11.8%. Acute toxicity after TPF was substantial in both arms.",
    "Conclusion: no evidence that either partner is superior, or that either improves on TPF followed by RT alone in GORTEC 2000-01 (cross-trial comparison).",
], read=[ab(23341517, "PubMed abstract 2013"), ab(32454417, "PubMed abstract 2020")], tags=[RP2, ABS])

DELOS = E("DeLOS-II (Germany; NCT00508664)", "induction TPF or TP and RT, with vs without cetuximab; stage III-IV larynx or hypopharynx cancer resectable only by total laryngectomy", [
    "Randomised phase II, July 2007 - September 2012; 180 randomised, 173 eligible (85 vs 88). RT 69.6 Gy; cetuximab for 16 weeks through induction and RT. Patients with less than 30% shrinkage after cycle 1 were advised early laryngectomy. Primary endpoint: 24-month laryngectomy-free survival above 35% in the cetuximab arm.",
    c(30412221),
    "4 treatment-related deaths among the first 64 patients led to 5-FU being dropped (TPF 61, TP 112 patients).",
    "Without vs with cetuximab: laryngectomy-free survival at 24 months 47.1% vs 46.6%; OS at 24 months 68.2% vs 69.3%. More adverse events with cetuximab.",
    "Conclusion: cetuximab was feasible but not superior.",
    "Later single-centre report (52 of the 173 patients, 125 months): OS better with cetuximab, p=0.023, but disease-specific survival was not different. Exploratory. " + c(39777347),
], read=[ab(30412221), ab(39777347, "PubMed abstract, single-centre follow-up")], tags=[RP2, ABS])

BIO = E("Response selection after one cycle (University of Michigan)", "one cycle of cisplatin and 5-FU, then chemo-RT if response is more than 50%, laryngectomy if not", [
    "Single-arm phase II, 97 eligible patients with stage III-IV larynx cancer; median follow-up 41.9 months.",
    c(16380415),
    "75% went on to chemo-RT; larynx preserved in 70%; 3-year OS 85%.",
    "Randomised phase II of two cycles of docetaxel-platinum with or without AT-101 (NCT01633541; 54 patients, larynx or hypopharynx): response after cycle 1 56% with AT-101 vs 50% without, p=0.7; larynx preserved in 59% overall, laryngectomy-free survival 46%; 2 deaths during induction. " + c(35416374),
    "T4 cohort (retrospective): 89 T4 patients selected this way vs 25 with upfront laryngectomy, HR for death 0.9, p=0.86; 71.9% of T4 patients responded. " + c(38945011),
    "The method has not been tested against concurrent chemo-RT in a randomised trial.",
], read=[ab(16380415), pmc("PMC10681682", "PMC full text (AT-101 trial)"), ab(38945011, "PubMed abstract (T4)")], tags=[SA2])

SMART = E("SMART-KEY / LACOG 0720 (Brazil; NCT04943445), ESMO 2026", "induction carboplatin, paclitaxel and pembrolizumab, then RT 70 Gy + pembrolizumab, then pembrolizumab; locally advanced larynx cancer", [
    "Single-arm phase II, 43 patients. Primary endpoint: 2-year laryngectomy-free survival, powered to show a rise from 59% (induction arm of RTOG 91-11) to 75%.",
    "Reported at ESMO 2026 (abstract 1537RO). Median follow-up 25.2 months.",
    "2-year laryngectomy-free survival 65.1% (80% CI 54.9-73.5), p=0.46 against the benchmark: <b>primary endpoint not met</b>.",
    "2-year OS 74.4% (80% CI 64.7-81.8); larynx preservation 84.3% (68.1-92.7).",
    "Grade 3 or higher treatment-related events 42%, with one treatment-related death (pneumonitis).",
], read=[("CancerNetwork, 27 Oct 2026", "https://www.cancernetwork.com/view/cisplatin-free-pembrolizumab-regimen-misses-primary-end-point-in-smart-key"),
         ("OncoDaily", "https://oncodaily.com/oncolibrary/smart-key"), nct("NCT04943445")], tags=[SA2, CONG])

INSIGHT = E("INSIGHT (Fudan University, China)", "induction toripalimab, paclitaxel and cisplatin, then chemo-RT in responders or surgery; resectable larynx or hypopharynx cancer", [
    "Single-arm phase II, 27 patients (81.5% stage IV, 37.0% T4). Primary endpoint: larynx preservation 3 months after RT.",
    c(37955629),
    "Response 85.2%; larynx preservation at 3 months 88.9%.",
    "3-year update (ASTRO 2026, abstract 175; median follow-up 50.0 months): OS 70.2%, PFS 63.0%, larynx preservation 84.3%; larynx preservation 92.9% in T2-T3 vs 70.0% in T4, p=0.081.",
    "Similar single-arm trials limited to hypopharynx cancer are on the " + hn("Hypopharynx", "hypopharynx page") + ".",
], read=[ab(37955629), ("ASTRO 2026 abstract", "https://amportal.astro.org/sessions/ss-15-22897/induction-toripalimab-and-chemotherapy-for-organ-preservation-in-locally-advanced-laryngeal-a-112364")], tags=[SA2, ABS])

CTALONE = E("Chemotherapy alone in complete responders", "paclitaxel, ifosfamide and platinum, stage II-IVa larynx cancer", [
    "Single-arm, single-institution, 31 patients; median follow-up 21 years. Primary endpoint: 2-year larynx preservation.",
    c(41250807),
    "11 patients (35%) had a biopsy-proven complete response and no local treatment: one recurred and was salvaged with RT, none lost the larynx. 20-year larynx preservation for all patients 72%; median OS 13.5 years.",
    "Investigational; not compared with RT.",
], read=[ab(41250807)], tags=["Single-arm trial", ABS])

MACHLP = E("MACH-NC: larynx-preservation trials and results by site", "individual patient data", [
    "Larynx preservation, 3 trials, 602 patients, surgery + RT vs induction PF then RT in responders: HR for death with the chemotherapy strategy 1.19 (95% CI 0.97-1.46), not significant. The authors called the approach investigational at that time.",
    c(10768432),
    "By site, 87 trials, 16,192 patients, median follow-up 5.6 years: HR with chemotherapy 0.87-0.88 at every site (interaction p=0.99). 5-year absolute benefit of concurrent chemotherapy: larynx 5.4%, hypopharynx 4%.",
    "Concurrent timing was better than other timings for larynx tumours (interaction p=0.05), but this was not shown for hypopharynx tumours (p=0.30), perhaps for lack of power.",
    c(21684027),
    "Later updates of MACH-NC across all sites: see " + hn("Concurrent_Chemo-RT", "concurrent chemo-RT") + ".",
], read=[ab(10768432, "PubMed abstract 2000"), ab(21684027, "PubMed abstract 2011")], tags=[META, ABS])

NMA = E("Network meta-analysis 2026", "non-surgical strategies, locally advanced larynx or hypopharynx cancer", [
    "15 randomised trials, 4395 patients, 13 strategies, search to 30 June 2025.",
    c(42528018),
    "Larynx preservation ranked best with concurrent cisplatin-RT (SUCRA 0.73) and induction TPF then RT (0.72). For OS, induction PF then RT ranked first (0.68), but the credible intervals overlapped.",
    "SUCRA is a ranking, not an effect size; the two leading strategies have not been compared directly in any published trial we found (SALTORL is testing this).",
], read=[ab(42528018)], tags=["Network meta-analysis", ABS])

ONGO = E("Randomised trials without results", "larynx preservation, status read 26 December 2026", [
    "<b>SALTORL (GORTEC 2014-03, France; NCT03340896)</b>: phase III, 256 patients, induction TPF then RT vs RT + concurrent high-dose cisplatin; primary endpoint LEDFS at 2 years. Closed to accrual; registry primary completion October 2028. No results found.",
    "<b>ELOS (Europe; NCT06137378)</b>: randomised phase II, 140 patients, CPS 1 or more, docetaxel-cisplatin induction then RT, with vs without pembrolizumab (17 cycles); primary endpoint laryngectomy-free survival. Recruiting. " + c(39239277),
    "<b>NCT06957938 (China)</b>: phase III, 168 patients, induction chemotherapy with vs without tislelizumab; primary endpoint 2-year laryngectomy-free survival. Listed as not yet recruiting.",
], read=[nct("NCT03340896"), ("GORTEC trial list", "https://www.gortec.net/v/index.php/en/clinical-trials/ongoing-clinical-trials"), nct("NCT06137378"), nct("NCT06957938")], tags=["No results yet"])

# ---------------------------------------------------------------- prognostic factors

VOL = E("ARCON trial: tumour volume (Netherlands)", "CT volume in a randomised trial of accelerated RT for cT2-T4 larynx cancer", [
    "270 of 345 patients had a CT suitable for contouring by one experienced radiation oncologist.",
    c(24424106),
    "No correlation between primary tumour volume and local control, regional control or metastasis-free survival in either arm; total nodal volume was not associated with regional control either.",
    "This prospective data set does not confirm the volume threshold of the retrospective Florida series below.",
], read=[ab(24424106)], tags=[SEC, ABS])

HB = E("ARCON trial: haemoglobin", "accelerated RT with vs without carbogen and nicotinamide", [
    c(24452791),
    "Low haemoglobin before RT (16% of patients): 5-year locoregional control 79% with ARCON vs 53% without, p=0.03; DFS 68% vs 45%, p=0.04. Normal haemoglobin: no significant difference (locoregional control 79% vs 75%, p=0.44).",
], read=[ab(24452791)], tags=[SEC, ABS])

# ---------------------------------------------------------------- radiation alone (RT trials)

ARTDECO = E("ART DECO (UK; ISRCTN01483375)", "dose-escalated vs standard-dose IMRT, stage III-IVB larynx or hypopharynx cancer", [
    "Randomised phase III, February 2011 - October 2015, 276 patients (138 per arm): 67.2 Gy in 28 fractions with 56 Gy to nodes at risk, vs 65 Gy in 30 fractions with 54 Gy. Two cycles of concurrent cisplatin and up to three induction cycles in suitable patients. Primary endpoint: time to locoregional failure.",
    c(34256319),
    "Closed early for futility. Median follow-up 47.9 months.",
    "Locoregional failure 30.4% (escalated) vs 27.5% (standard), adjusted subhazard ratio 1.16 (95% CI 0.74-1.83), p=0.519.",
    "Acute grade 2 pharyngeal mucositis 42% (escalated) vs 32%; no difference in acute or late toxicity of grade 3 or higher.",
    "Conclusion: dose escalation did not improve locoregional control.",
], read=[ab(34256319)], tags=[RCT, ABS])

ARCON = E("ARCON (Netherlands; NCT00147732)", "accelerated RT 68 Gy in 36-38 days vs the same with carbogen and nicotinamide, cT2-T4 larynx cancer", [
    "Randomised phase III, April 2001 - February 2008, 345 patients; median follow-up 44 months. ARCON patients had 64 Gy to the laryngeal cartilage. Primary endpoint: local control.",
    c(22508814),
    "ARCON vs accelerated RT: 5-year local control 79% vs 78%, p=0.80; larynx preservation 87% vs 84%, p=0.48; regional control 93% vs 86%, p=0.04. Similar toxicity.",
    "The primary endpoint was not improved. Other hypoxia trials: " + hn("Hypoxia", "hypoxia page") + ".",
], read=[ab(22508814)], tags=[RCT, ABS])

BONNER = E("Bonner trial, larynx and hypopharynx subgroup (NCT00004227)", "RT + cetuximab vs RT alone", [
    "Retrospective subgroup analysis, 168 of 424 patients (90 vs 78); randomisation was not stratified by site and the trial was not powered for larynx preservation.",
    c(27389475),
    "RT + cetuximab vs RT: larynx preservation at 2 years 87.9% vs 85.7%, HR 0.57 (95% CI 0.23-1.42), p=0.22; laryngectomy-free survival HR 0.78 (0.54-1.11), p=0.17; locoregional control at 2 years 36.9% vs 25.7%, HR 0.80 (0.56-1.13); OS HR 0.87 (0.60-1.27).",
    "Conclusion: no significant benefit shown in this subgroup.",
], read=[pmc("PMC5025385")], tags=["Subgroup of an RCT"])

BIR = E("British Institute of Radiology fractionation studies 1 and 2 (UK)", "larynx and hypopharynx cancer, RT alone", [
    "Study 1 (1966-1975, 734 patients, 10-year follow-up): 3 vs 5 fractions a week, total dose 11-13% lower with 3 fractions. No significant difference in any main group analysis.",
    c(2185865),
    "Study 2 (1976-1985, 611 patients): overall time 4 weeks or less vs more than 4 weeks, total dose 18-22% lower in the short arm. Relative risk short/long: death 1.23 (95% CI 0.96-1.59), local recurrence or persistence 1.10 (0.84-1.44), laryngectomy 1.01 (0.70-1.45).",
    c(2021797),
    "Modern fractionation trials: " + hn("Altered_Fractionation", "altered fractionation") + ". In the 2017 MARCH update, the effect of altered fractionation on OS did not differ between trials limited to larynx cancer and the others (interaction p=0.70). " + c(28757375),
], read=[ab(2185865, "PubMed abstract 1990"), ab(2021797, "PubMed abstract 1991"), pmc("PMC5737765", "MARCH, PMC full text")], tags=[RCTX, ABS])

# ---------------------------------------------------------------- laryngectomy vs chemo-RT

VAQOL = E("VA Larynx Trial: quality of life and function", "laryngectomy + RT vs induction chemotherapy + RT", [
    "Survey of 46 long-term survivors (25 vs 21), 71% of those who could be contacted.",
    c(9738804),
    "Induction + RT vs surgery + RT: mental health score 76.0 vs 63.0 and pain score 81.3 vs 64.3 (higher is better, both p&lt;0.05); depression 15% vs 28%. The authors attributed the difference to less pain and better emotional well-being rather than to speech.",
    "Function in the trial: speech was better without laryngectomy, with few differences in other measures. After laryngectomy 55% used an electrolarynx, 31% tracheo-oesophageal speech, 6% oesophageal speech; 8% did not speak. " + c(9597955),
], read=[ab(9738804), ab(9597955, "PubMed abstract (function)")], tags=[SEC, ABS])

SOO = E("Singapore trial, larynx and hypopharynx patients", "surgery + RT vs concurrent chemo-RT", [
    "Details the summary below lacks: 60 patients surgery + RT, 59 chemo-RT, randomised 19 August 1996 - 21 February 2002. Randomisation was stratified by site group and nodal status.",
    c(16012523),
    "Surgery to the primary was avoided in 45% of the chemo-RT arm in the abstract (larynx/hypopharynx 68%, other sites 30%). The full text gives 42% (95% CI 30-56) and 62% (41-79).",
    "Median OS 2.7 years (surgery) vs 2.2 years (chemo-RT), not significant. No deaths from chemo-RT toxicity.",
], read=[pmc("PMC2361563")], tags=[RCTX])

T3T4META = E("Meta-analyses: total laryngectomy vs organ preservation", "T3 and T4 larynx cancer", [
    "<b>2026, T3 only</b>: 37 articles, search to February 2025. Total laryngectomy vs organ preservation: 5-year OS 54% vs 49%, p&lt;0.0001; DSS 66% vs 61%, p=0.0094; DFS 60% vs 53%, p=0.0087. The authors call the absolute differences modest. " + c(41329200),
    "<b>2024</b>: 31 studies, all retrospective. T4: lower risk of death with laryngectomy. T3: no difference in mortality, but more recurrence and dysphagia without surgery. " + c(38461656),
    "<b>2018, T3-T4</b>: 15 studies, 6288 patients. OS HR 0.71 (95% CI 0.57-0.89) in favour of laryngectomy; T3 only, HR 0.96 (0.45-2.03), p=0.91. " + c(29794737),
    "These compare mostly non-randomised groups, and fitness for surgery and nodal stage differ between them.",
], read=[ab(41329200, "PubMed abstract 2026"), pmc("PMC10940891", "PMC full text 2024"), ab(29794737, "PubMed abstract 2018")], tags=[META])

PARTIAL = E("Meta-analysis: open partial horizontal laryngectomy", "untreated, selected T3-T4a larynx cancer", [
    "16 studies, 1473 patients, no comparison with RT.",
    c(40356754),
    "Pooled 5-year rates: T3 OS 82%, laryngectomy-free survival 86%; T4a OS 77%, laryngectomy-free survival 78%. Highly selected patients.",
], read=[ab(40356754)], tags=[META, ABS])

# ---------------------------------------------------------------- chemo-RT vs RT

R9111 = E("RTOG 91-11 (NCT00002496), figures by arm", "induction PF then RT vs concurrent cisplatin-RT vs RT alone, 520 patients analysed (174, 174, 172)", [
    "The trial is described below. These are the figures that text leaves out, from the final report (median follow-up of survivors 10.8 years) and the first report.",
    c(23182993),
    ("At 5 and 10 years (induction / concurrent / RT alone):", [
        "Laryngectomy-free survival 44.1, 47.0, 34.0% and 28.9, 23.5, 17.2%.",
        "Larynx preservation 70.8, 83.6, 65.8% and 67.5, 81.7, 63.8%.",
        "Locoregional control 54.8, 67.7, 51.2% and 48.9, 65.3, 47.2%.",
        "OS 58.1, 55.1, 53.8% and 38.8, 27.5, 31.5%.",
    ]),
    "Hazard ratios: laryngectomy-free survival vs RT alone, induction 0.75 (95% CI 0.59-0.95), concurrent 0.78 (0.61-0.98; the abstract misprints the lower limit as 0.78). Larynx preservation, concurrent vs induction 0.58 (0.37-0.89). OS, concurrent vs induction 1.25 (0.98-1.61), p=0.08.",
    "Late grade 3-5 toxicity at 10 years 30.6, 33.3 and 38%, no significant difference. Swallowing limited to soft foods or worse in years 2-5: 13-14%, 17-24% and 10-17%.",
    "Two years, first report: larynx preserved in 75, 88 and 70% (concurrent better than induction, p=0.005, and than RT alone, p&lt;0.001).",
], read=[pmc("PMC3577950"), ab(14645636, "PubMed abstract 2003")], tags=[RCT])

E24954 = E("EORTC 24954: 10-year update and quality of life", "sequential vs alternating PF and RT; larynx and hypopharynx cancer", [
    "450 patients (hypopharynx 51%, epilarynx 27%, endolarynx 21%). Median follow-up 10.2 years. RT was 70 Gy in the sequential arm and 60 Gy in the alternating arm (three 20 Gy courses between four chemotherapy cycles).",
    c(27494036),
    "Sequential vs alternating: 10-year survival with functional larynx (primary endpoint) 18.7% vs 18.3%; OS 33.6% vs 31.6%. Late toxicity similar; trend to higher larynx preservation and better laryngeal function in the alternating arm.",
    "First report: survival with functional larynx at 3 years 39.5% vs 45.4%, at 5 years 30.5% vs 36.2%, HR 0.85 (95% CI 0.68-1.06). " + c(19176454),
    "Quality of life: no difference in fatigue (primary) or dyspnoea; swallowing and speech scores were worse in the alternating arm at 42 days, and most scores returned to baseline after treatment. " + c(24452673),
], read=[ab(27494036, "PubMed abstract 2016"), pmc("PMC2724854", "PMC full text 2009"), ab(24452673, "PubMed abstract, quality of life")], tags=[RCT])

# ---------------------------------------------------------------- re-examination: registry data

NCDB = E("Registry comparisons for T4 larynx cancer (USA)", "laryngectomy (with adjuvant treatment) vs chemo-RT", [
    "We found no randomised trial limited to T4a disease; all the data below are retrospective.",
    "NCDB 2003-2006, 969 patients, T4a: median OS 61 (surgery) vs 39 months; HR with chemo-RT 1.31 (95% CI 1.10-1.57). " + c(26068492),
    "NCDB 2004-2012, T4: vs surgery + RT, concurrent chemo-RT had worse OS, HR 1.55 (1.41-1.70); surgery + RT did not differ significantly from induction chemotherapy then RT, HR 0.87 (0.73-1.03). " + c(27727461),
    "NCDB 2010-2021, cT4a, 452 matched per arm: median OS 52.8 (surgery) vs 37.6 months, HR with chemo-RT 1.26 (1.02-1.57). " + c(41403196),
    "NCDB 2004-2015, by operability: vs laryngectomy, chemo-RT in inoperable patients HR 1.28 (1.17-1.40); in 164 operable patients HR 1.12 (0.91-1.39), p=0.28. " + c(36196859),
    "Veterans Affairs 2000-2017, 1043 patients, T4a: surgery vs chemo-RT, locoregional recurrence HR 0.49 (0.39-0.62), overall mortality HR 0.75 (0.64-0.87). " + c(34609937),
    "Use of initial surgery for cT4a rose from 41.0% in 2004 to 65.3% in 2022 (12,142 patients). " + c(41074679),
], read=[ab(26068492), ab(27727461), ab(41403196), ab(36196859), ab(34609937), ab(41074679)], tags=[REG, ABS])

NCDB3 = E("Registry comparisons for T3 larynx cancer (USA)", "laryngectomy vs chemo-RT or RT", [
    "NCDB 2004-2015, 11,237 T3-T4 patients who had full-dose treatment: no OS difference in T3 (N0 HR 0.94, p=0.38; node-positive HR 0.92, p=0.19); OS better with laryngectomy in T4 (chemo-RT HR 1.39 for N0 and 1.22 for node-positive). " + c(31136370),
    "NCDB 2004-2015, T3 with fixed cords: surgery HR 0.843 (95% CI 0.738-0.962). " + c(37480246),
], read=[ab(31136370), ab(37480246)], tags=[REG, ABS])

# =====================================================================================================================
#                                                       HYPOPHARYNX PAGE
# =====================================================================================================================

def lar(label):
    return hn("Larynx/Overview", label)


POINT = E("Mixed larynx and hypopharynx trials", "in full on the " + lar("larynx page"), [
    "<b>GORTEC 2000-01</b>: induction TPF vs PF, 10-year larynx preservation 70.3% vs 46.5%, no OS difference.",
    "<b>TREMPLIN</b>: after TPF, RT + cisplatin vs RT + cetuximab, no significant difference.",
    "<b>DeLOS-II</b>: cetuximab added to induction and RT, not superior.",
    "<b>TAX 324 subgroup</b>: TPF vs PF before chemo-RT, better OS and laryngectomy-free survival with TPF.",
    "<b>ART DECO</b>: IMRT dose escalation to 67.2 Gy in 28 fractions, no gain in locoregional control.",
    "<b>MACH-NC by site</b>: 5-year absolute benefit of concurrent chemotherapy 4% in hypopharynx and 5.4% in larynx cancer.",
    "<b>SALTORL</b> (NCT03340896): induction TPF then RT vs concurrent cisplatin-RT, no results yet.",
], tags=["Pointer"])

PD1 = E("Induction chemotherapy + PD-1 inhibitor", "locally advanced hypopharynx cancer; single-arm phase II trials from China", [
    "No randomised trial of this approach has reported on larynx preservation. The definitions of larynx preservation differ, follow-up is short, and local treatment varied.",
    "<b>Camrelizumab + docetaxel, cisplatin, capecitabine</b> (NCT04156698; 51 patients, cT3-T4a N0-N2): response 82.4% (primary endpoint met). RT with camrelizumab in responders. 2-year OS 83.0%, PFS 77.1%, larynx preservation 70.0%; median follow-up 23.7 months. " + c(38898018),
    "<b>Tislelizumab + nab-paclitaxel, cisplatin</b> (ChiCTR2200060094; 45 patients): larynx preservation at 3 months 86.7% (39/45); response 62.2%; 28 patients had surgery, with 6 pathological complete responses; 12-month OS 77.4%. " + c(40714514),
    "<b>Toripalimab + TPF</b> (29 patients, 62.1% N3b): complete response 3 months after local treatment 86.2% (primary endpoint); 3-year OS 76.3%, PFS 64.0%, larynx-preservation survival 68.8%; median follow-up 38.3 months. " + c(42765138),
    "<b>Toripalimab + nab-paclitaxel, platinum, then nab-paclitaxel-RT with nimotuzumab</b> (NCT05860335; 31 patients who completed induction, stage IVB): 2-year PFS 67.7%, OS 86.4%, larynx preservation 93.3%. " + c(42498484),
], read=[pmc("PMC11187213"), ab(40714514), ab(42765138), ab(42498484)], tags=[SA2, ABS])

PRECRT = E("Yi 2017 (China)", "preoperative RT + weekly cisplatin 30 mg/m2 vs preoperative RT alone, stage III-IVB head and neck cancer", [
    "Randomised phase III, 222 patients, 128 with larynx or hypopharynx cancer (60 vs 68). RT 50 Gy in 25 fractions, then surgery for non-responders (less than 80% regression) or continuation to 70 Gy for responders. Median follow-up 59 months.",
    c(28179586),
    "All patients, 5-year chemo-RT vs RT: OS 53.8% vs 39.0%, HR 0.74 (95% CI 0.50-1.10), p=0.13; distant metastasis-free survival 80.4% vs 68.1%, HR 0.53 (0.28-0.98), p=0.04.",
    "Larynx-hypopharynx subgroup: OS 62.7% vs 38.8%, HR 0.59 (0.35-1.02), p=0.054; PFS 63.1% vs 39.9%, HR 0.52 (0.30-0.89), p=0.03; laryngectomy-free survival 75.5% vs 64.5%, HR 0.64 (0.30-1.36), p=0.23.",
    "Conclusion: no OS gain overall; the site result is a subgroup finding.",
], read=[pmc("PMC5546524")], tags=[RCT])

VDB = E("Vandenbrouck 1977", "preoperative vs postoperative RT, hypopharynx cancer", [
    "Randomised trial, published 1977. A later systematic review counted 47 patients (24 preoperative, 23 postoperative).",
    c(322836),
    "5-year survival 20% (preoperative) vs 56% (postoperative), p&lt;0.01; complications and quality of survival also favoured postoperative RT. In that review, HR for death with preoperative RT 2.44 (95% CI 1.18-5.03).",
    "Conclusion: postoperative RT was better. Very small trial.",
], read=[ab(322836), pmc("PMC9707785", "review, PMC full text")], tags=[RCTX, ABS])

STRONG = E("Strong 1978", "surgery alone vs preoperative RT 20 Gy in 5 days + surgery, stage II-III oropharynx or hypopharynx cancer", [
    "Randomised, 100 patients, 86 evaluable at 3 years.",
    c(360853),
    "No difference in outcome between the groups.",
], read=[ab(360853)], tags=[RCTX, ABS])

JORTAY = E("EORTC pyriform sinus trial of preoperative chemotherapy", "vincristine, bleomycin, methotrexate for 3 days then pharyngolaryngectomy vs surgery alone; RT after surgery according to margins and nodes", [
    "Randomised, 226 patients entered, 187 evaluable (89 vs 98); 171 were T3. Follow-up 5 to 10 years.",
    c(1695801),
    "Survival identical: 45% at 3 years and 35% at 5 years in both groups. No tumour regression seen in the specimens.",
    "Capsular rupture in 25% of N0 and up to 70% of N3 patients, with lower survival and more distant metastases.",
], read=[ab(1695801)], tags=[RCTX, ABS])

GEDOUIN = E("French multicentre trial (Gedouin 1996)", "cisplatin and 5-FU before locoregional treatment vs locoregional treatment alone, hypopharynx and base of tongue cancer", [
    "Randomised, 133 patients, 121 analysed.",
    c(8688215),
    "Response of the primary to chemotherapy 85% (24% complete), but OS was not significantly better with chemotherapy.",
], read=[ab(8688215)], tags=[RCTX, ABS])

E24891 = E("EORTC 24891: published 10-year results", "total laryngectomy with partial pharyngectomy + RT vs induction PF then RT in complete responders", [
    "202 randomised, 194 eligible (94 surgery, 100 chemotherapy); median follow-up 10.5 years. Non-inferiority design, limit HR 1.428. This is the full paper of the 2004 ASCO report below.",
    c(22492697),
    ("Outcomes (surgery vs chemotherapy arm):", [
        "OS at 5 years 32.6% (95% CI 23.0-42.1) vs 38.0% (28.4-47.6), at 10 years 13.8% vs 13.1%; median 2.1 vs 3.7 years; HR 0.88 (0.65-1.19), non-inferiority p=0.002.",
        "PFS at 10 years 8.5% vs 10.8%; HR 0.81 (0.60-1.09).",
        "Survival with a functional larynx, chemotherapy arm: 21.9% (13.7-30.0) at 5 years, 8.7% at 10 years.",
        "Larynx working normally in 22 of 37 patients alive at 5 years and 5 of 8 alive at 10 years.",
    ]),
    "Second primary cancers caused 21 and 15 deaths.",
    "Conclusion: larynx preservation did not compromise disease control or survival, which remained poor.",
], read=[pmc("PMC3457747"), ab(22492697)], tags=[RCT])

BEAUV = E("Beauvillain 1997", "induction PF then total laryngopharyngectomy + RT vs induction PF then RT, resectable T3-T4 hypopharynx cancer", [
    "Randomised before chemotherapy, 1985-1989, 92 patients (47 surgery + RT, 45 RT). Three cycles of cisplatin 100 mg/m2 and 5-FU; surgery or RT whatever the response. Mean follow-up 92 months.",
    c(9149168),
    "Surgery + RT vs RT: 5-year OS 37% vs 19%, median 40 vs 20 months, p=0.04; local control 63% vs 39%, p&lt;0.01.",
    "Conclusion: better survival and local control with surgery. Unlike EORTC 24891, patients who did not respond to chemotherapy were not switched to surgery, and RT was given without concurrent chemotherapy.",
], read=[ab(9149168)], tags=[RCTX, ABS])

HMETA = E("Meta-analyses: surgery vs organ preservation", "resectable or advanced hypopharynx cancer", [
    "<b>Randomised trials only, 2022</b>: 5 trials. Surgery (n=140) vs organ preservation (n=144), two trials: no significant difference in any primary outcome. Risk of bias unclear or high. " + c(36445884),
    "<b>2018</b>: two randomised trials, OS HR 0.89 in favour of surgery, p=0.44. " + c(29891019),
    "<b>2020, mixed designs</b>: 17 studies, 2539 patients. OS RR 1.04 (95% CI 0.94-1.15); DFS better with surgery, RR 1.20 (1.05-1.37); certainty low or very low. " + c(32422386),
    "<b>2020, case-control studies</b>: 13 studies, 1994 patients. 5-year OS 46.4% with surgery + RT vs 37.9%, OR 1.42 (1.10-1.84); laryngeal function preserved in 19.8% vs 80.6%. " + c(32074753),
], read=[pmc("PMC9707785", "PMC full text 2022"), ab(29891019), ab(32422386), ab(32074753)], tags=[META, ABS])

HREG = E("Registry and cohort data", "surgery-based vs chemo-RT-based treatment", [
    "NCDB (USA) 2004-2015, stage III-IV, 6055 patients: surgery + adjuvant treatment vs chemo-RT, HR 0.72 (95% CI 0.64-0.80). " + c(34418696),
    "Japan registry 2011-2015, T4a M0, 1143 patients: total pharyngolaryngectomy vs chemo-RT, OS p=0.02 and disease-specific survival p=0.002 in favour of surgery after weighting. " + c(39133449),
    "Prospective non-randomised cohort (China, 199 patients): induction then surgery and RT vs induction then chemo-RT, matched 5-year OS 58.3% vs 46.2%, HR 0.60 (0.38-0.95), but survival with a functional larynx was worse, HR 2.18 (1.45-3.27). " + c(42507334),
    "Netherlands Cancer Institute 1990-2013, 343 patients, function: laryngo-oesophageal dysfunction-free survival at 2 and 5 years 44% and 32% after chemo-RT, 39% and 30% after RT. " + c(31345382),
    "Fitness, nodal stage and patient choice differ between the groups; none of this replaces a randomised comparison.",
], read=[ab(34418696), ab(39133449), ab(42507334), ab(31345382)], tags=[REG, ABS])

LUO = E("Induction TPF + chemo-RT vs chemo-RT (China; NCT03558035)", "stage III-IV hypopharynx cancer", [
    "Randomised phase II, single centre, November 2014 - October 2019. 142 randomised, only 113 analysed (53 vs 60, per protocol). Two cycles of paclitaxel, cisplatin and 5-FU; RT 70 Gy with cisplatin x3 (80 mg/m2 after induction, 100 mg/m2 without). Surgery was advised if response was poor at 50 Gy. Primary endpoint: OS.",
    c(36447152),
    "Median follow-up 45.6 months. Induction vs none, 3-year: OS 53.1% vs 54.8%, HR 1.004 (95% CI 0.573-1.761), p=0.988; PFS 40.4% vs 49.5%, p=0.571; larynx preservation 86.7% vs 86.0%, p=0.746; laryngectomy-free survival 48.2% vs 46.2%, p=0.660.",
    "Grade 3-4 haematological toxicity 54.7% vs 10%, p&lt;0.001.",
    "Conclusion: induction before chemo-RT added toxicity without a gain. A phase III trial of the same question (NCT04502641, 160 patients) has posted no results.",
], read=[pmc("PMC9706919"), nct("NCT04502641")], tags=[RP2])

PRADES = E("Prades (France): figures checked", "concurrent chemo-RT vs induction PF then RT, T3 pyriform sinus cancer", [
    "71 patients analysed (37 concurrent, 34 induction). All had a neck dissection before treatment.",
    c(19449227),
    "Larynx preservation at 2 years 92% (concurrent) vs 68% (induction), p=0.016. Event-free survival at 2 years 41% (concurrent) vs 36% (induction); the summary below gives these two in the reverse order.",
    "In a later re-analysis, laryngectomy-free survival was better with concurrent treatment, HR 0.28 (95% CI 0.13-0.57), with no significant difference in OS or DFS.",
], read=[ab(19449227), pmc("PMC9707785", "review, PMC full text")], tags=[RCT, ABS])

P24954 = E("EORTC 24954: 10-year update", "sequential vs alternating chemo-RT, larynx and hypopharynx cancer", [
    "Survival with functional larynx at 10 years 18.7% vs 18.3%, OS 33.6% vs 31.6%. Details on the " + lar("larynx page") + ". " + c(27494036),
], read=[ab(27494036)], tags=[RCT, ABS])

# =====================================================================================================================
BOXES = [
    (L, S("after:Surgery,_or_post-op_RT", "Postoperative RT, the neck and salvage laryngectomy", [PORT, BRNECK, SALVND, SALVTL])),
    (L, S("after:Larynx_preservation", "Larynx preservation: induction chemotherapy trials", [ENDP, G2000, TAX, TREM, DELOS, BIO],
          intro="Trials that included both larynx and hypopharynx cancer are reported here, with a pointer on the " + hn("Hypopharynx", "hypopharynx page") + ".")),
    (L, S("after:Larynx_preservation", "Larynx preservation: meta-analyses", [MACHLP, NMA])),
    (L, S("after:Larynx_preservation", "Larynx preservation: immunotherapy and trials in progress", [SMART, INSIGHT, CTALONE, ONGO])),
    (L, S("after:Prognostic_factors", "Tumour volume and haemoglobin in a randomised trial", [VOL, HB])),
    (L, S("after:Radiation_alone", "Randomised RT trials limited to larynx and hypopharynx cancer", [ARTDECO, ARCON, BONNER, BIR])),
    (L, S("after:Laryngectomy_+_postop_RT_vs._Chemo-RT", "Surgery vs organ preservation", [VAQOL, SOO, T3T4META, PARTIAL])),
    (L, S("after:Chemo-RT_vs._RT_Alone", "RTOG 91-11 and EORTC 24954: long-term figures", [R9111, E24954])),
    (L, S("after:Re-Examination_of_Larynx_Preservation", "Laryngectomy vs larynx preservation in registries", [NCDB, NCDB3])),
    (H, S("after:Treatment", "Larynx preservation trials and immunotherapy", [POINT, PD1])),
    (H, S("after:Pre-op_RT_vs._Post-op_RT", "Preoperative RT: hypopharynx trials", [VDB, STRONG, PRECRT])),
    (H, S("after:Induction_Chemo-RT_vs._Primary_RT_alone", "Chemotherapy before locoregional treatment", [JORTAY, GEDOUIN])),
    (H, S("after:Laryngectomy_+_RT_vs._Chemo-RT", "Surgery vs larynx preservation", [E24891, BEAUV, HMETA, HREG])),
    (H, S("after:Primary_Chemo-RT_Timing_Strategies", "Sequence of chemotherapy and RT", [LUO, PRADES, P24954])),
]

NAMES = {
    L: ["GORTEC 2000-01 long-term", "TREMPLIN long-term", "DeLOS-II", "TAX 324 larynx/hypopharynx subgroup", "RTOG 91-11 figures by arm", "EORTC 24954 10-year update",
        "ART DECO", "ARCON", "Bonner larynx/hypopharynx subgroup", "BIR fractionation studies", "MACH-NC larynx preservation and by site", "network meta-analysis 2026",
        "SMART-KEY (ESMO 2026)", "INSIGHT 3-year (ASTRO 2026)", "SALTORL and ELOS status", "T3 and T4 surgery vs preservation meta-analyses", "NCDB T4a comparisons",
        "elective neck dissection trials and meta-analysis"],
    H: ["EORTC 24891 10-year paper", "Beauvillain randomised trial", "Luo induction TPF trial", "Vandenbrouck and Strong preoperative RT trials", "preoperative chemo-RT trial (Yi 2017)",
        "EORTC preoperative chemotherapy trial", "induction PD-1 trials (camrelizumab, tislelizumab, toripalimab)", "surgery vs organ preservation meta-analyses", "NCDB and Japanese registry comparisons"],
}

UNREADABLE = [
    "Multicentre study of neoadjuvant chemo-immunotherapy in hypopharynx cancer (iScience 2026, S2589-0042(26)03564-9): the publisher's page did not open; not used.",
    "Induction chemotherapy then chemo-RT in hypopharynx cancer (Advances in Radiation Oncology 2026, S2452-1094(26)00136-3): the publisher's page did not open; design not known, not used.",
    "Full texts not open: GORTEC 2000-01, TREMPLIN, DeLOS-II, TAX 324 subgroup, ART DECO, ARCON, Beauvillain, Prades, BIR studies; the figures come from their abstracts.",
    "SMART-KEY: only news reports of the ESMO 2026 presentation were read; OncoDaily gives larynx preservation as 86%, CancerNetwork as 84.3% (used).",
]

NO_RESULTS = [
    "SALTORL / GORTEC 2014-03 (NCT03340896): active, not recruiting, 256 patients, primary completion October 2028 (ClinicalTrials.gov, GORTEC website)",
    "ELOS (NCT06137378): recruiting, 140 patients, primary completion December 2028 (ClinicalTrials.gov)",
    "NCT06957938 (tislelizumab + induction chemotherapy vs chemotherapy, phase III): not yet recruiting, 168 patients (ClinicalTrials.gov)",
    "NCT04502641 (induction + chemo-RT vs chemo-RT, hypopharynx, phase III): status unknown, 160 patients, planned primary completion August 2023, no results posted (ClinicalTrials.gov)",
    "NCT06039631 (chemo-immunotherapy then RT or organ-preserving surgery, larynx/hypopharynx): recruiting, 82 patients (ClinicalTrials.gov)",
    "WOLF (NCT07423078, toripalimab window trial, larynx): recruiting, 87 patients, not randomised (ClinicalTrials.gov)",
]

ERRORS = [
    "Head_&_Neck/Hypopharynx: RTOG 73-03 is listed with hypopharynx 43% and supraglottic larynx 26%; the abstract gives 118 supraglottic patients of 277 (60 + 58), which is 43%, so the two site figures appear to be swapped. The same entry says '10-years; 1999', but the paper is from 1991; https://pubmed.ncbi.nlm.nih.gov/1993628/",
    "Head_&_Neck/Hypopharynx: Prades trial, '2-year EFS 36% vs. 41%' follows the order concurrent vs induction used in that line, but the abstract gives 36% for induction and 41% for concurrent chemo-RT; it reports 71 patients enrolled, not 75; https://pubmed.ncbi.nlm.nih.gov/19449227/",
    "Head_&_Neck/Hypopharynx and Head_&_Neck/Larynx/Overview: EORTC 24954, the alternating arm is described with three chemotherapy cycles and two 20 Gy courses (40 Gy); the paper gives four cycles (weeks 1, 4, 7, 10) and three 20 Gy courses, 60 Gy in total; https://pubmed.ncbi.nlm.nih.gov/19176454/",
    "Head_&_Neck/Hypopharynx and Head_&_Neck/Larynx/Overview: EORTC 24954, '5-year larynx preservation 30% vs 36%' is survival with a functional larynx (30.5% vs 36.2%), not larynx preservation; https://pmc.ncbi.nlm.nih.gov/articles/PMC2724854/",
    "Head_&_Neck/Larynx/Overview: the Singapore trial is dated 1996-2000; the paper gives 19 August 1996 to 21 February 2002. The number randomised (119) is right; https://pmc.ncbi.nlm.nih.gov/articles/PMC2361563/",
]
