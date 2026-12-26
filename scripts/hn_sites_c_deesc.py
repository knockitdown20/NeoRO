"""Oropharynx update (December 2026): HPV-related disease, non-surgical treatment and de-escalation, and the oropharynx-only
radiotherapy / chemoradiotherapy / induction trials of the pre-HPV era. Read at the sources in each entry, 26 Dec 2026.
Surgery, protons, biomarkers and neck volumes are in hn_sites_d_oropharynx, guidelines in hn_sites_h_guidelines."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_sites_common import PL, GR, refs, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

O = "Head_&_Neck/Oropharynx"

# PubMed ID: (citation, title, first author, year, doi), taken from the PubMed records
CIT = {'22565003': ('Gillison ML, Zhang Q, Jordan R, et al. Tobacco smoking and increased risk of death and progression for patients with p16-positive and p16-negative oropharyngeal cancer. J Clin Oncol '
              '2012;30(17):2102-11.',
              'Tobacco smoking and increased risk of death and progression for patients with p16-positive and p16-negative oropharyngeal cancer',
              'Gillison',
              2012,
              '10.1200/JCO.2011.38.4099'),
 '29100700': ('Lassen P, Lacas B, Pignon JP, et al. Prognostic impact of HPV-associated p16-expression and smoking status on outcomes following radiotherapy for oropharyngeal cancer: The MARCH-HPV '
              'project. Radiother Oncol 2018;126(1):107-115.',
              'Prognostic impact of HPV-associated p16-expression and smoking status on outcomes following radiotherapy for oropharyngeal cancer: The MARCH-HPV project',
              'Lassen',
              2018,
              '10.1016/j.radonc.2017.10.018'),
 '20530316': ('Ang KK, Harris J, Wheeler R, et al. Human papillomavirus and survival of patients with oropharyngeal cancer. N Engl J Med 2010;363(1):24-35.',
              'Human papillomavirus and survival of patients with oropharyngeal cancer',
              'Ang',
              2010,
              '10.1056/NEJMoa0912217'),
 '25366680': ('Nguyen-Tan PF, Zhang Q, Ang KK, et al. Randomized phase III trial to test accelerated versus standard fractionation in combination with concurrent cisplatin for head and neck '
              'carcinomas in the Radiation Therapy Oncology Group 0129 trial: long-term report of efficacy and toxicity. J Clin Oncol 2014;32(34):3858-66.',
              'Randomized phase III trial to test accelerated versus standard fractionation in combination with concurrent cisplatin for head and neck carcinomas in the Radiation Therapy Oncology '
              'Group 0129 trial: long-term report of efficacy and toxicity',
              'Nguyen-Tan',
              2014,
              '10.1200/JCO.2014.55.3925'),
 '30913305': ('Fakhry C, Zhang Q, Gillison ML, et al. Validation of NRG oncology/RTOG-0129 risk groups for HPV-positive and HPV-negative oropharyngeal squamous cell cancer: Implications for '
              'risk-based therapeutic intensity trials. Cancer 2019;125(12):2027-2038.',
              'Validation of NRG oncology/RTOG-0129 risk groups for HPV-positive and HPV-negative oropharyngeal squamous cell cancer: Implications for risk-based therapeutic intensity trials',
              'Fakhry',
              2019,
              '10.1002/cncr.32025'),
 '25154822': ('Ang KK, Zhang Q, Rosenthal DI, et al. Randomized phase III trial of concurrent accelerated radiation plus cisplatin with or without cetuximab for stage III to IV head and neck '
              'carcinoma: RTOG 0522. J Clin Oncol 2014;32(27):2940-50.',
              'Randomized phase III trial of concurrent accelerated radiation plus cisplatin with or without cetuximab for stage III to IV head and neck carcinoma: RTOG 0522',
              'Ang',
              2014,
              '10.1200/JCO.2013.53.5633'),
 '20697079': ('Rischin D, Young RJ, Fisher R, et al. Prognostic significance of p16INK4A and human papillomavirus in patients with oropharyngeal cancer treated on TROG 02.02 phase III trial. J Clin '
              'Oncol 2010;28(27):4142-8.',
              'Prognostic significance of p16INK4A and human papillomavirus in patients with oropharyngeal cancer treated on TROG 02.02 phase III trial',
              'Rischin',
              2010,
              '10.1200/JCO.2010.29.2904'),
 '27209505': ('Ringash J, Fisher R, Peters L, et al. Effect of p16 Status on the Quality-of-Life Experience During Chemoradiation for Locally Advanced Oropharyngeal Cancer: A Substudy of Randomized '
              'Trial Trans-Tasman Radiation Oncology Group (TROG) 02.02 (HeadSTART). Int J Radiat Oncol Biol Phys 2017;97(4):678-686.',
              'Effect of p16 Status on the Quality-of-Life Experience During Chemoradiation for Locally Advanced Oropharyngeal Cancer: A Substudy of Randomized Trial Trans-Tasman Radiation Oncology '
              'Group (TROG) 02.02 (HeadSTART)',
              'Ringash',
              2017,
              '10.1016/j.ijrobp.2016.03.017'),
 '21317223': ('Posner MR, Lorch JH, Goloubeva O, et al. Survival and human papillomavirus in oropharynx cancer in TAX 324: a subset analysis from an international phase III trial. Ann Oncol '
              '2011;22(5):1071-1077.',
              'Survival and human papillomavirus in oropharynx cancer in TAX 324: a subset analysis from an international phase III trial',
              'Posner',
              2011,
              '10.1093/annonc/mdr006'),
 '25544647': ('Lassen P, Primdahl H, Johansen J, et al. Impact of HPV-associated p16-expression on radiotherapy outcome in advanced oropharynx and non-oropharynx cancer. Radiother Oncol '
              '2014;113(3):310-6.',
              'Impact of HPV-associated p16-expression on radiotherapy outcome in advanced oropharynx and non-oropharynx cancer',
              'Lassen',
              2014,
              '10.1016/j.radonc.2014.11.032'),
 '37837201': ('Lilja-Fischer JK, Kristensen MH, Lassen P, et al. HPV testing versus p16 immunohistochemistry in oropharyngeal squamous cell carcinoma: results from the DAHANCA 19 study. Acta Oncol '
              '2023;62(11):1384-1388.',
              'HPV testing versus p16 immunohistochemistry in oropharyngeal squamous cell carcinoma: results from the DAHANCA 19 study',
              'Lilja-Fischer',
              2023,
              '10.1080/0284186X.2023.2266127'),
 '23606404': ('Petrelli F, Sarti E, Barni S. Predictive value of human papillomavirus in oropharyngeal carcinoma treated with radiotherapy: An updated systematic review and meta-analysis of 30 '
              'trials. Head Neck 2014;36(5):750-9.',
              'Predictive value of human papillomavirus in oropharyngeal carcinoma treated with radiotherapy: An updated systematic review and meta-analysis of 30 trials',
              'Petrelli',
              2014,
              '10.1002/hed.23351'),
 '25091798': ('Masterson L, Moualed D, Liu ZW, et al. De-escalation treatment protocols for human papillomavirus-associated oropharyngeal squamous cell carcinoma: a systematic review and '
              'meta-analysis of current clinical trials. Eur J Cancer 2014;50(15):2636-48.',
              'De-escalation treatment protocols for human papillomavirus-associated oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis of current clinical trials',
              'Masterson',
              2014,
              '10.1016/j.ejca.2014.07.001'),
 '24958820': ('Fakhry C, Zhang Q, Nguyen-Tan PF, et al. Human papillomavirus and overall survival after progression of oropharyngeal squamous cell carcinoma. J Clin Oncol 2014;32(30):3365-73.',
              'Human papillomavirus and overall survival after progression of oropharyngeal squamous cell carcinoma',
              'Fakhry',
              2014,
              '10.1200/JCO.2014.55.1937'),
 '36401615': ('Quan DL, Grauer JS, Sunkara PR, et al. Surgical salvage of human papillomavirus-positive oropharyngeal cancer: Secondary analysis of a randomized controlled trial. Cancer '
              '2023;129(3):376-384.',
              'Surgical salvage of human papillomavirus-positive oropharyngeal cancer: Secondary analysis of a randomized controlled trial',
              'Quan',
              2023,
              '10.1002/cncr.34562'),
 '38423050': ('Gharzai LA, Morris E, Suresh K, et al. Surrogate endpoints in clinical trials of p16-positive squamous cell carcinoma of the oropharynx: an individual patient data meta-analysis. '
              'Lancet Oncol 2024;25(3):366-375.',
              'Surrogate endpoints in clinical trials of p16-positive squamous cell carcinoma of the oropharynx: an individual patient data meta-analysis',
              'Gharzai',
              2024,
              '10.1016/S1470-2045(24)00016-0'),
 '26712222': ('Rosenthal DI, Harari PM, Giralt J, et al. Association of Human Papillomavirus and p16 Status With Outcomes in the IMCL-9815 Phase III Registration Trial for Patients With '
              'Locoregionally Advanced Oropharyngeal Squamous Cell Carcinoma of the Head and Neck Treated With Radiotherapy With or Without Cetuximab. J Clin Oncol 2016;34(12):1300-8.',
              'Association of Human Papillomavirus and p16 Status With Outcomes in the IMCL-9815 Phase III Registration Trial for Patients With Locoregionally Advanced Oropharyngeal Squamous Cell '
              'Carcinoma of the Head and Neck Treated With Radiotherapy With or Without Cetuximab',
              'Rosenthal',
              2016,
              '10.1200/JCO.2015.62.5970'),
 '42291799': ('Adrian G, Nilsson P, Friesland S, et al. Radiotherapy with or without concurrent cetuximab in HPV-positive oropharyngeal squamous cell carcinoma - A pooled analysis from two ARTSCAN '
              'trials. Clin Transl Radiat Oncol 2026;59:101202.',
              'Radiotherapy with or without concurrent cetuximab in HPV-positive oropharyngeal squamous cell carcinoma - A pooled analysis from two ARTSCAN trials',
              'Adrian',
              2026,
              '10.1016/j.ctro.2026.101202'),
 '24060179': ('Lassen P, Overgaard J, Eriksen JG. Expression of EGFR and HPV-associated p16 in oropharyngeal carcinoma: correlation and influence on prognosis after radiotherapy in the randomized '
              'DAHANCA 5 and 7 trials. Radiother Oncol 2013;108(3):489-94.',
              'Expression of EGFR and HPV-associated p16 in oropharyngeal carcinoma: correlation and influence on prognosis after radiotherapy in the randomized DAHANCA 5 and 7 trials',
              'Lassen',
              2013,
              '10.1016/j.radonc.2013.08.036'),
 '35525376': ('Rischin D, Mehanna H, Young RJ, et al. Prognostic stratification of HPV-associated oropharyngeal cancer based on CD103+ immune cell abundance in patients treated on TROG 12.01 and '
              'De-ESCALaTE randomized trials. Ann Oncol 2022;33(8):804-813.',
              'Prognostic stratification of HPV-associated oropharyngeal cancer based on CD103+ immune cell abundance in patients treated on TROG 12.01 and De-ESCALaTE randomized trials',
              'Rischin',
              2022,
              '10.1016/j.annonc.2022.04.074'),
 '41790036': ('Weidhaas JB, Harris J, Gillison ML, et al. The KRAS-Variant and Cetuximab in HPV-Positive Oropharyngeal Cancer: Results from the NRG/RTOG 1016 Trial. Cancer Res Commun '
              '2026;6(3):706-713.',
              'The KRAS-Variant and Cetuximab in HPV-Positive Oropharyngeal Cancer: Results from the NRG/RTOG 1016 Trial',
              'Weidhaas',
              2026,
              '10.1158/2767-9764.CRC-25-0551'),
 '37660737': ('Budrukkar A, Murthy V, Kashid S, et al. Intensity-Modulated Radiation Therapy Alone Versus Intensity-Modulated Radiation Therapy and Brachytherapy for Early-Stage Oropharyngeal '
              'Cancers: Results From a Randomized Controlled Trial. Int J Radiat Oncol Biol Phys 2024;118(5):1541-1551.',
              'Intensity-Modulated Radiation Therapy Alone Versus Intensity-Modulated Radiation Therapy and Brachytherapy for Early-Stage Oropharyngeal Cancers: Results From a Randomized Controlled '
              'Trial',
              'Budrukkar',
              2024,
              '10.1016/j.ijrobp.2023.08.056'),
 '29199652': ('Poddar J, Sharma AD, Kunikullaya SU, et al. Comparison of conventional fractionation (five fractions per week) and altered fractionation (six fractions per week) in stage I and II '
              'squamous cell carcinoma of oropharynx: An institutional study. Indian J Cancer 2017;54(1):6-10.',
              'Comparison of conventional fractionation (five fractions per week) and altered fractionation (six fractions per week) in stage I and II squamous cell carcinoma of oropharynx: An '
              'institutional study',
              'Poddar',
              2017,
              '10.4103/ijc.IJC_144_17'),
 '42365922': ('Nakamura S, Kodaira T, Machida R, et al. Definitive IMRT alone with reduced prophylactic nodal irradiation for Early-Stage Oropharyngeal Cancer: JCOG1208. Radiother Oncol '
              '2026;222:111677.',
              'Definitive IMRT alone with reduced prophylactic nodal irradiation for Early-Stage Oropharyngeal Cancer: JCOG1208',
              'Nakamura',
              2026,
              '10.1016/j.radonc.2026.111677'),
 '35605559': ('Shiao JC, Holt D, Ladbury C, et al. The role of concomitant chemoradiotherapy versus radiation alone in T1-3N0 HPV-positive and HPV-negative oropharyngeal squamous cell carcinoma. '
              'Oral Oncol 2022;130:105907.',
              'The role of concomitant chemoradiotherapy versus radiation alone in T1-3N0 HPV-positive and HPV-negative oropharyngeal squamous cell carcinoma',
              'Shiao',
              2022,
              '10.1016/j.oraloncology.2022.105907'),
 '11189100': ("Domenge C, Hill C, Lefebvre JL, et al. Randomized trial of neoadjuvant chemotherapy in oropharyngeal carcinoma. French Groupe d'Etude des Tumeurs de la Tête et du Cou (GETTEC). Br J "
              'Cancer 2000;83(12):1594-8.',
              "Randomized trial of neoadjuvant chemotherapy in oropharyngeal carcinoma. French Groupe d'Etude des Tumeurs de la Tête et du Cou (GETTEC)",
              'Domenge',
              2000,
              '10.1054/bjoc.2000.1512'),
 '19276670': ('Gupta D, Shukla P, Bisht SS, et al. A prospective comparision of sequential chemoradiation vs concurrent chemoradiation in locally advanced oropharyngeal carcinomas. Cancer Biol Ther '
              '2009;8(3):213-7.',
              'A prospective comparision of sequential chemoradiation vs concurrent chemoradiation in locally advanced oropharyngeal carcinomas',
              'Gupta',
              2009,
              '10.4161/cbt.8.3.7484'),
 '1376306': ('Mazeron JJ, Martin M, Brun B, et al. Induction chemotherapy in head and neck cancer: results of a phase III trial. Head Neck 1992;14(2):85-91.',
             'Induction chemotherapy in head and neck cancer: results of a phase III trial',
             'Mazeron',
             1992,
             '10.1002/hed.2880140202'),
 '8688215': ('Gedouin D, Desprez P, Perron JJ, et al. Cancers of the base of the tongue and hypopharynx: results of a multicenter randomized trial of chemotherapy prior to locoregional treatment. '
             'Bull Cancer Radiother 1996;83(2):104-7.',
             'Cancers of the base of the tongue and hypopharynx: results of a multicenter randomized trial of chemotherapy prior to locoregional treatment',
             'Gedouin',
             1996,
             None),
 '1718348': ('Richard JM, Kramar A, Molinari R, et al. Randomised EORTC head and neck cooperative group trial of preoperative intra-arterial chemotherapy in oral cavity and oropharynx carcinoma. Eur '
             'J Cancer 1991;27(7):821-7.',
             'Randomised EORTC head and neck cooperative group trial of preoperative intra-arterial chemotherapy in oral cavity and oropharynx carcinoma',
             'Richard',
             1991,
             '10.1016/0277-5379(91)90125-w'),
 '10550374': ('Volling P, Schröder M, Eckel H, et al. Results of a prospective randomized trial with induction chemotherapy for cancer of the oral cavity and tonsils. HNO 1999;47(10):899-906.',
              'Results of a prospective randomized trial with induction chemotherapy for cancer of the oral cavity and tonsils',
              'Volling',
              1999,
              '10.1007/s001060050531'),
 '21684027': ('Blanchard P, Baujat B, Holostenco V, et al. Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): a comprehensive analysis by tumour site. Radiother Oncol '
              '2011;100(1):33-40.',
              'Meta-analysis of chemotherapy in head and neck cancer (MACH-NC): a comprehensive analysis by tumour site',
              'Blanchard',
              2011,
              '10.1016/j.radonc.2011.05.036'),
 '34929047': ('Parmar A, Macluskey M, Mc Goldrick N, et al. Interventions for the treatment of oral cavity and oropharyngeal cancer: chemotherapy. Cochrane Database Syst Rev 2021;12(12):CD006386.',
              'Interventions for the treatment of oral cavity and oropharyngeal cancer: chemotherapy',
              'Parmar',
              2021,
              '10.1002/14651858.CD006386.pub4'),
 '1480768': ("Horiot JC, Le Fur R, N'Guyen T, et al. Hyperfractionation versus conventional fractionation in oropharyngeal carcinoma: final analysis of a randomized trial of the EORTC cooperative "
             'group of radiotherapy. Radiother Oncol 1992;25(4):231-41.',
             'Hyperfractionation versus conventional fractionation in oropharyngeal carcinoma: final analysis of a randomized trial of the EORTC cooperative group of radiotherapy',
             'Horiot',
             1992,
             '10.1016/0167-8140(92)90242-m'),
 '1869454': ('Pinto LH, Canary PC, Araújo CM, et al. Prospective randomized trial comparing hyperfractionated versus conventional radiotherapy in stages III and IV oropharyngeal carcinoma. Int J '
             'Radiat Oncol Biol Phys 1991;21(3):557-62.',
             'Prospective randomized trial comparing hyperfractionated versus conventional radiotherapy in stages III and IV oropharyngeal carcinoma',
             'Pinto',
             1991,
             '10.1016/0360-3016(91)90670-y'),
 '23746674': ('Rishi A, Ghoshal S, Verma R, et al. Comparison of concomitant boost radiotherapy against concurrent chemoradiation in locally advanced oropharyngeal cancers: a phase III randomised '
              'trial. Radiother Oncol 2013;107(3):317-24.',
              'Comparison of concomitant boost radiotherapy against concurrent chemoradiation in locally advanced oropharyngeal cancers: a phase III randomised trial',
              'Rishi',
              2013,
              '10.1016/j.radonc.2013.05.016'),
 '28757375': ('Lacas B, Bourhis J, Overgaard J, et al. Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis. Lancet Oncol 2017;18(9):1221-1237.',
              'Role of radiotherapy fractionation in head and neck cancers (MARCH): an updated meta-analysis',
              'Lacas',
              2017,
              '10.1016/S1470-2045(17)30458-8'),
 '21429609': ('Lassen P, Eriksen JG, Krogdahl A, et al. The influence of HPV-associated p16-expression on accelerated fractionated radiotherapy in head and neck cancer: evaluation of the randomised '
              'DAHANCA 6&7 trial. Radiother Oncol 2011;100(1):49-55.',
              'The influence of HPV-associated p16-expression on accelerated fractionated radiotherapy in head and neck cancer: evaluation of the randomised DAHANCA 6&7 trial',
              'Lassen',
              2011,
              '10.1016/j.radonc.2011.02.010'),
 '26427805': ('Zackrisson B, Kjellén E, Söderström K, et al. Mature results from a Swedish comparison study of conventional versus accelerated radiotherapy in head and neck squamous cell carcinoma - '
              'The ARTSCAN trial. Radiother Oncol 2015;117(1):99-105.',
              'Mature results from a Swedish comparison study of conventional versus accelerated radiotherapy in head and neck squamous cell carcinoma - The ARTSCAN trial',
              'Zackrisson',
              2015,
              '10.1016/j.radonc.2015.09.024'),
 '21154367': ('Glenny AM, Furness S, Worthington HV, et al. Interventions for the treatment of oral cavity and oropharyngeal cancer: radiotherapy. Cochrane Database Syst Rev 2010;2010(12):CD006387.',
              'Interventions for the treatment of oral cavity and oropharyngeal cancer: radiotherapy',
              'Glenny',
              2010,
              '10.1002/14651858.CD006387.pub2'),
 '38221636': ('Mehanna H, Gaunt P, Kong A, et al. CompARE: study protocol for a phase III randomised controlled platform trial comparing alternative regimens for escalating treatment of intermediate '
              'and high-risk oropharyngeal cancer. Trials 2024;25(1):50.',
              'CompARE: study protocol for a phase III randomised controlled platform trial comparing alternative regimens for escalating treatment of intermediate and high-risk oropharyngeal cancer',
              'Mehanna',
              2024,
              '10.1186/s13063-023-07881-1'),
 '42435815': ('Chatterjee S, Maulik S, Sharma J, et al. Results of intensifying radiation treatment in advanced laryngeal, hypopharyngeal (LH) and oropharyngeal cancers (OPC) using metabolic dose '
              'escalation strategies: (INTELHOPE). Radiother Oncol 2026;222:111698.',
              'Results of intensifying radiation treatment in advanced laryngeal, hypopharyngeal (LH) and oropharyngeal cancers (OPC) using metabolic dose escalation strategies: (INTELHOPE)',
              'Chatterjee',
              2026,
              '10.1016/j.radonc.2026.111698'),
 '30449625': ('Gillison ML, Trotti AM, Harris J, et al. Radiotherapy plus cetuximab or cisplatin in human papillomavirus-positive oropharyngeal cancer (NRG Oncology RTOG 1016): a randomised, '
              'multicentre, non-inferiority trial. Lancet 2019;393(10166):40-50.',
              'Radiotherapy plus cetuximab or cisplatin in human papillomavirus-positive oropharyngeal cancer (NRG Oncology RTOG 1016): a randomised, multicentre, non-inferiority trial',
              'Gillison',
              2019,
              '10.1016/S0140-6736(18)32779-X'),
 '41825810': ('Ringash J, Torres-Saavedra PA, Gillison ML, et al. Quality of Life in Patients With p16+ Oropharyngeal Cancer Receiving Accelerated Radiation Therapy With Either Cisplatin or '
              'Cetuximab in the NRG/RTOG 1016 Randomized Controlled Trial. Int J Radiat Oncol Biol Phys 2026;126(1):118-133.',
              'Quality of Life in Patients With p16+ Oropharyngeal Cancer Receiving Accelerated Radiation Therapy With Either Cisplatin or Cetuximab in the NRG/RTOG 1016 Randomized Controlled Trial',
              'Ringash',
              2026,
              '10.1016/j.ijrobp.2026.02.242'),
 '40829719': ('Runge CL, Lyness JA, Gillison ML, et al. Self-Perceived Hearing Outcomes With Radiation and Cisplatin or Radiation and Cetuximab for Patients With Human Papilloma Virus (HPV)-Positive '
              'Oropharyngeal Cancer-Results From NRG Oncology RTOG 1016. Int J Radiat Oncol Biol Phys 2026;124(1):61-69.',
              'Self-Perceived Hearing Outcomes With Radiation and Cisplatin or Radiation and Cetuximab for Patients With Human Papilloma Virus (HPV)-Positive Oropharyngeal Cancer-Results From NRG '
              'Oncology RTOG 1016',
              'Runge',
              2026,
              '10.1016/j.ijrobp.2025.08.021'),
 '31794928': ('Jones DA, Mistry P, Dalby M, et al. Concurrent cisplatin or cetuximab with radiotherapy for HPV-positive oropharyngeal cancer: Medical resource use, costs, and quality-adjusted '
              'survival from the De-ESCALaTE HPV trial. Eur J Cancer 2020;124:178-185.',
              'Concurrent cisplatin or cetuximab with radiotherapy for HPV-positive oropharyngeal cancer: Medical resource use, costs, and quality-adjusted survival from the De-ESCALaTE HPV trial',
              'Jones',
              2020,
              '10.1016/j.ejca.2019.10.025'),
 '30449623': ('Mehanna H, Robinson M, Hartley A, et al. Radiotherapy plus cisplatin or cetuximab in low-risk human papillomavirus-positive oropharyngeal cancer (De-ESCALaTE HPV): an open-label '
              'randomised controlled phase 3 trial. Lancet 2019;393(10166):51-60.',
              'Radiotherapy plus cisplatin or cetuximab in low-risk human papillomavirus-positive oropharyngeal cancer (De-ESCALaTE HPV): an open-label randomised controlled phase 3 trial',
              'Mehanna',
              2019,
              '10.1016/S0140-6736(18)32752-1'),
 '34098030': ('Rischin D, King M, Kenny L, et al. Randomized Trial of Radiation Therapy With Weekly Cisplatin or Cetuximab in Low-Risk HPV-Associated Oropharyngeal Cancer (TROG 12.01) - A '
              'Trans-Tasman Radiation Oncology Group Study. Int J Radiat Oncol Biol Phys 2021;111(4):876-886.',
              'Randomized Trial of Radiation Therapy With Weekly Cisplatin or Cetuximab in Low-Risk HPV-Associated Oropharyngeal Cancer (TROG 12.01) - A Trans-Tasman Radiation Oncology Group Study',
              'Rischin',
              2021,
              '10.1016/j.ijrobp.2021.04.015'),
 '40662470': ('Hughes R, Corry J, Rischin D, et al. Swallowing and Communication Outcomes Post Chemoradiotherapy for Low-Risk Human Papillomavirus (HPV)-Associated Oropharyngeal Squamous Cell '
              'Carcinoma: A Substudy of TROG 12.01. Head Neck 2025;47(12):3310-3320.',
              'Swallowing and Communication Outcomes Post Chemoradiotherapy for Low-Risk Human Papillomavirus (HPV)-Associated Oropharyngeal Squamous Cell Carcinoma: A Substudy of TROG 12.01',
              'Hughes',
              2025,
              '10.1002/hed.28245'),
 '42034301': ("Wishart LR, O'Shea J, Rischin D, et al. Sensorineural hearing outcomes in HPV-positive oropharyngeal cancer: a secondary analysis of the TROG 12.01 randomized trial (SHOUT). Radiother "
              'Oncol 2026;220:111550.',
              'Sensorineural hearing outcomes in HPV-positive oropharyngeal cancer: a secondary analysis of the TROG 12.01 randomized trial (SHOUT)',
              'Wishart',
              2026,
              '10.1016/j.radonc.2026.111550'),
 '33052757': ('Gebre-Medhin M, Brun E, Engström P, et al. ARTSCAN III: A Randomized Phase III Study Comparing Chemoradiotherapy With Cisplatin Versus Cetuximab in Patients With Locoregionally '
              'Advanced Head and Neck Squamous Cell Cancer. J Clin Oncol 2021;39(1):38-47.',
              'ARTSCAN III: A Randomized Phase III Study Comparing Chemoradiotherapy With Cisplatin Versus Cetuximab in Patients With Locoregionally Advanced Head and Neck Squamous Cell Cancer',
              'Gebre-Medhin',
              2021,
              '10.1200/JCO.20.02072'),
 '40543675': ('Gebre-Medhin M, Adrian G, Engström P, et al. Chemoradiation therapy With Cisplatin Versus Cetuximab in Patients With Locoregionally Advanced Head and Neck Squamous Cell Cancer-Mature '
              'Results of the ARTSCAN III Trial. Int J Radiat Oncol Biol Phys 2025;123(3):681-690.',
              'Chemoradiation therapy With Cisplatin Versus Cetuximab in Patients With Locoregionally Advanced Head and Neck Squamous Cell Cancer-Mature Results of the ARTSCAN III Trial',
              'Gebre-Medhin',
              2025,
              '10.1016/j.ijrobp.2025.05.086'),
 '35387752': ('Swain M, Kannan S, Srinivasan S, et al. Concurrent Cetuximab-based bioradiotherapy versus Cisplatin-based Chemoradiotherapy in the Definitive Management of Favourable Biology Human '
              'Papillomavirus-associated Oropharyngeal Squamous Cell Carcinoma: Systematic Review and Meta-analysis. Clin Oncol (R Coll Radiol) 2022;34(12):786-795.',
              'Concurrent Cetuximab-based bioradiotherapy versus Cisplatin-based Chemoradiotherapy in the Definitive Management of Favourable Biology Human Papillomavirus-associated Oropharyngeal '
              'Squamous Cell Carcinoma: Systematic Review and Meta-analysis',
              'Swain',
              2022,
              '10.1016/j.clon.2022.03.009'),
 '38784388': ('Hu Q, Li F, Yang K. Systematic evaluation and meta-analysis of the prognosis of down-staging human papillomavirus (HPV) positive oropharyngeal squamous cell carcinoma using cetuximab '
              'combined with radiotherapy instead of cisplatin combined with radiotherapy. PeerJ 2024;12:e17391.',
              'Systematic evaluation and meta-analysis of the prognosis of down-staging human papillomavirus (HPV) positive oropharyngeal squamous cell carcinoma using cetuximab combined with '
              'radiotherapy instead of cisplatin combined with radiotherapy',
              'Hu',
              2024,
              '10.7717/peerj.17391'),
 '30887169': ('Suton P, Skelin M, Rakusic Z, et al. Cisplatin-based chemoradiotherapy vs. cetuximab-based bioradiotherapy for p16-positive oropharyngeal cancer: an updated meta-analysis including '
              'trials RTOG 1016 and De-ESCALaTE. Eur Arch Otorhinolaryngol 2019;276(5):1275-1281.',
              'Cisplatin-based chemoradiotherapy vs. cetuximab-based bioradiotherapy for p16-positive oropharyngeal cancer: an updated meta-analysis including trials RTOG 1016 and De-ESCALaTE',
              'Suton',
              2019,
              '10.1007/s00405-019-05387-8'),
 '36261656': ('Petrelli F, Nardone M, Trevisan F, et al. Comparison of different treatments for HPV+ oropharyngeal carcinoma: a network meta-analysis. Eur Arch Otorhinolaryngol 2023;280(3):963-971.',
              'Comparison of different treatments for HPV+ oropharyngeal carcinoma: a network meta-analysis',
              'Petrelli',
              2023,
              '10.1007/s00405-022-07710-2'),
 '33507809': ('Yom SS, Torres-Saavedra P, Caudell JJ, et al. Reduced-Dose Radiation Therapy for HPV-Associated Oropharyngeal Carcinoma (NRG Oncology HN002). J Clin Oncol 2021;39(9):956-965.',
              'Reduced-Dose Radiation Therapy for HPV-Associated Oropharyngeal Carcinoma (NRG Oncology HN002)',
              'Yom',
              2021,
              '10.1200/JCO.20.03128'),
 '36215572': ('Subramaniam RM, DeMora L, Yao M, et al. 18F-FDG PET/CT Prediction of Treatment Outcomes in Human Papillomavirus-Positive, Locally Advanced Oropharyngeal Cancer Patients Receiving '
              'Deintensified Therapy: Results from NRG-HN002. J Nucl Med 2023;64(3):362-367.',
              '18F-FDG PET/CT Prediction of Treatment Outcomes in Human Papillomavirus-Positive, Locally Advanced Oropharyngeal Cancer Patients Receiving Deintensified Therapy: Results from '
              'NRG-HN002',
              'Subramaniam',
              2023,
              '10.2967/jnumed.122.264424'),
 '32044419': ('Fietkau R, Hecht M, Hofner B, et al. Randomized phase-III-trial of concurrent chemoradiation for locally advanced head and neck cancer comparing dose reduced radiotherapy with '
              'paclitaxel/cisplatin to standard radiotherapy with fluorouracil/cisplatin: The PacCis-trial. Radiother Oncol 2020;144:209-217.',
              'Randomized phase-III-trial of concurrent chemoradiation for locally advanced head and neck cancer comparing dose reduced radiotherapy with paclitaxel/cisplatin to standard '
              'radiotherapy with fluorouracil/cisplatin: The PacCis-trial',
              'Fietkau',
              2020,
              '10.1016/j.radonc.2020.01.016'),
 '42769207': ('Shin AJ, Shin ED, Lee V, et al. Do not try this at home: patterns and outcomes of radiation dose de-escalation in p16-positive oropharyngeal carcinoma. Front Oncol 2026;16:1929183.',
              'Do not try this at home: patterns and outcomes of radiation dose de-escalation in p16-positive oropharyngeal carcinoma',
              'Shin',
              2026,
              '10.3389/fonc.2026.1929183'),
 '31005228': ('Gabani P, Lin AJ, Barnes J, et al. Radiation therapy dose de-escalation compared to standard dose radiation therapy in definitive treatment of HPV-positive oropharyngeal squamous cell '
              'carcinoma. Radiother Oncol 2019;134:81-88.',
              'Radiation therapy dose de-escalation compared to standard dose radiation therapy in definitive treatment of HPV-positive oropharyngeal squamous cell carcinoma',
              'Gabani',
              2019,
              '10.1016/j.radonc.2019.01.016'),
 '31120601': ('White R, Abel S, Hasan S, et al. Practice patterns and outcomes following radiation dose de-escalation for oropharyngeal cancer. Laryngoscope 2020;130(4):E171-E176.',
              'Practice patterns and outcomes following radiation dose de-escalation for oropharyngeal cancer',
              'White',
              2020,
              '10.1002/lary.28083'),
 '35238114': ('Petrelli F, Luciani A, Ghidini A, et al. Treatment de-escalation for HPV+ oropharyngeal cancer: A systematic review and meta-analysis. Head Neck 2022;44(5):1255-1266.',
              'Treatment de-escalation for HPV+ oropharyngeal cancer: A systematic review and meta-analysis',
              'Petrelli',
              2022,
              '10.1002/hed.27019'),
 '42230323': ('Petrelli F, Trevisan F, De Stefani A, et al. De-Escalation Treatment Strategies in HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An Umbrella Review of Systematic Reviews and '
              'Meta-Analyses. Head Neck 2026;48(8):2281-2289.',
              'De-Escalation Treatment Strategies in HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An Umbrella Review of Systematic Reviews and Meta-Analyses',
              'Petrelli',
              2026,
              '10.1002/hed.70340'),
 '24532092': ('Masterson L, Moualed D, Masood A, et al. De-escalation treatment protocols for human papillomavirus-associated oropharyngeal squamous cell carcinoma. Cochrane Database Syst Rev '
              '2014;2014(2):CD010271.',
              'De-escalation treatment protocols for human papillomavirus-associated oropharyngeal squamous cell carcinoma',
              'Masterson',
              2014,
              '10.1002/14651858.CD010271.pub2'),
 '26581135': ('Chera BS, Amdur RJ, Tepper J, et al. Phase 2 Trial of De-intensified Chemoradiation Therapy for Favorable-Risk Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma. '
              'Int J Radiat Oncol Biol Phys 2015;93(5):976-85.',
              'Phase 2 Trial of De-intensified Chemoradiation Therapy for Favorable-Risk Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma',
              'Chera',
              2015,
              '10.1016/j.ijrobp.2015.08.033'),
 '29579339': ('Chera BS, Amdur RJ, Tepper JE, et al. Mature results of a prospective study of deintensified chemoradiotherapy for low-risk human papillomavirus-associated oropharyngeal squamous cell '
              'carcinoma. Cancer 2018;124(11):2347-2354.',
              'Mature results of a prospective study of deintensified chemoradiotherapy for low-risk human papillomavirus-associated oropharyngeal squamous cell carcinoma',
              'Chera',
              2018,
              '10.1002/cncr.31338'),
 '31411949': ('Chera BS, Amdur RJ, Green R, et al. Phase II Trial of De-Intensified Chemoradiotherapy for Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma. J Clin Oncol '
              '2019;37(29):2661-2669.',
              'Phase II Trial of De-Intensified Chemoradiotherapy for Human Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma',
              'Chera',
              2019,
              '10.1200/JCO.19.01007'),
 '42024417': ('Morse RT, Cao Y, Xu V, et al. Sustained Locoregional Control With Deintensified Chemoradiotherapy for HPV Oropharyngeal Carcinoma. JAMA Otolaryngol Head Neck Surg 2026;152(6):595-603.',
              'Sustained Locoregional Control With Deintensified Chemoradiotherapy for HPV Oropharyngeal Carcinoma',
              'Morse',
              2026,
              '10.1001/jamaoto.2026.0617'),
 '38241600': ('Lee NY, Sherman EJ, Schöder H, et al. Hypoxia-Directed Treatment of Human Papillomavirus-Related Oropharyngeal Carcinoma. J Clin Oncol 2024;42(8):940-950.',
              'Hypoxia-Directed Treatment of Human Papillomavirus-Related Oropharyngeal Carcinoma',
              'Lee',
              2024,
              '10.1200/JCO.23.01308'),
 '41385605': ('Mierzwa M, Rosen B, Suresh K, et al. FDG-PET-Based Selective Deescalation of Chemoradiation in Human Papillomavirus-Related Oropharyngeal Squamous Cell Carcinoma: A Multicenter Phase '
              'II Trial. Clin Cancer Res 2026;32(4):684-693.',
              'FDG-PET-Based Selective Deescalation of Chemoradiation in Human Papillomavirus-Related Oropharyngeal Squamous Cell Carcinoma: A Multicenter Phase II Trial',
              'Mierzwa',
              2026,
              '10.1158/1078-0432.CCR-25-2820'),
 '41101558': ('Kim JK, Tam M, Kim SG, et al. A Phase 2 Exploratory Trial Evaluating Computed Tomography-Based Midtreatment Nodal Response to Select for De-escalated Chemoradiation Therapy in the '
              'Definitive Management of p16+ Oropharyngeal Cancer. Int J Radiat Oncol Biol Phys 2026;124(3):662-675.',
              'A Phase 2 Exploratory Trial Evaluating Computed Tomography-Based Midtreatment Nodal Response to Select for De-escalated Chemoradiation Therapy in the Definitive Management of p16+ '
              'Oropharyngeal Cancer',
              'Kim',
              2026,
              '10.1016/j.ijrobp.2025.09.054'),
 '42098120': ('Hanna GJ, Gupta TR, Trippa L, et al. Risk-adapted therapy guided by human papillomavirus (HPV) circulating tumor DNA in HPV-positive oropharyngeal cancer (ReACT 1.0): an exploratory '
              'phase II trial. Nat Commun 2026;17(1):6142.',
              'Risk-adapted therapy guided by human papillomavirus (HPV) circulating tumor DNA in HPV-positive oropharyngeal cancer (ReACT 1.0): an exploratory phase II trial',
              'Hanna',
              2026,
              '10.1038/s41467-026-72984-7'),
 '33373656': ('Takemoto N, Seo Y, Nakahara S, et al. Radiation Therapy Alone for Human Papillomavirus-Related Squamous Cell Carcinoma of the Oropharynx: A Single-Arm, Phase 2 Study. Int J Radiat '
              'Oncol Biol Phys 2021;110(2):403-411.',
              'Radiation Therapy Alone for Human Papillomavirus-Related Squamous Cell Carcinoma of the Oropharynx: A Single-Arm, Phase 2 Study',
              'Takemoto',
              2021,
              '10.1016/j.ijrobp.2020.12.025'),
 '40383163': ('Moon DH, Avkshtol V, Hughes RS, et al. HYHOPE: A Phase 1 Study of Deintensified Hypofractionated Radiation Therapy for Human Papillomavirus-Associated Oropharynx Cancer. Int J Radiat '
              'Oncol Biol Phys 2025;123(3):694-702.',
              'HYHOPE: A Phase 1 Study of Deintensified Hypofractionated Radiation Therapy for Human Papillomavirus-Associated Oropharynx Cancer',
              'Moon',
              2025,
              '10.1016/j.ijrobp.2025.05.009'),
 '34792199': ('Lassen P, Huang SH, Su J, et al. Treatment outcomes and survival following definitive (chemo)radiotherapy in HPV-positive oropharynx cancer: Large-scale comparison of DAHANCA vs PMH '
              'cohorts. Int J Cancer 2022;150(8):1329-1340.',
              'Treatment outcomes and survival following definitive (chemo)radiotherapy in HPV-positive oropharynx cancer: Large-scale comparison of DAHANCA vs PMH cohorts',
              'Lassen',
              2022,
              '10.1002/ijc.33876'),
 '23295795': ("O'Sullivan B, Huang SH, Siu LL, et al. Deintensification candidate subgroups in human papillomavirus-related oropharyngeal cancer according to minimal risk of distant metastasis. J "
              'Clin Oncol 2013;31(5):543-50.',
              'Deintensification candidate subgroups in human papillomavirus-related oropharyngeal cancer according to minimal risk of distant metastasis',
              "O'Sullivan",
              2013,
              '10.1200/JCO.2012.44.0164'),
 '22410204': ("O'Sullivan B, Huang SH, Perez-Ordonez B, et al. Outcomes of HPV-related oropharyngeal cancer patients treated by radiotherapy alone using altered fractionation. Radiother Oncol "
              '2012;103(1):49-56.',
              'Outcomes of HPV-related oropharyngeal cancer patients treated by radiotherapy alone using altered fractionation',
              "O'Sullivan",
              2012,
              '10.1016/j.radonc.2012.02.009'),
 '30719797': ("Hall SF, Griffiths RJ, O'Sullivan B, et al. The addition of chemotherapy to radiotherapy did not reduce the rate of distant metastases in low-risk HPV-related oropharyngeal cancer in "
              'a real-world setting. Head Neck 2019;41(7):2271-2276.',
              'The addition of chemotherapy to radiotherapy did not reduce the rate of distant metastases in low-risk HPV-related oropharyngeal cancer in a real-world setting',
              'Hall',
              2019,
              '10.1002/hed.25679'),
 '27669504': ('Spreafico A, Huang SH, Xu W, et al. Impact of cisplatin dose intensity on human papillomavirus-related and -unrelated locally advanced head and neck squamous cell carcinoma. Eur J '
              'Cancer 2016;67:174-182.',
              'Impact of cisplatin dose intensity on human papillomavirus-related and -unrelated locally advanced head and neck squamous cell carcinoma',
              'Spreafico',
              2016,
              '10.1016/j.ejca.2016.08.013'),
 '31330486': ('Oliva M, Huang SH, Xu W, et al. Impact of cisplatin dose and smoking pack-years in human papillomavirus-positive oropharyngeal squamous cell carcinoma treated with chemoradiotherapy. '
              'Eur J Cancer 2019;118:112-120.',
              'Impact of cisplatin dose and smoking pack-years in human papillomavirus-positive oropharyngeal squamous cell carcinoma treated with chemoradiotherapy',
              'Oliva',
              2019,
              '10.1016/j.ejca.2019.06.019'),
 '31489293': ('Nanda R, Katke A, Suneetha N, et al. A prospective randomized study comparing concurrent chemoradiation with weekly and 3 weekly cisplatin in locally advanced oropharyngeal carcinoma. '
              'South Asian J Cancer 2019;8(3):178-182.',
              'A prospective randomized study comparing concurrent chemoradiation with weekly and 3 weekly cisplatin in locally advanced oropharyngeal carcinoma',
              'Nanda',
              2019,
              '10.4103/sajc.sajc_270_18'),
 '42961470': ('Sharma SJ, Suchan MC, Galow NJ, et al. Latest developments in human papillomavirus in head and neck oncology-highlights from the 2026 ASCO Annual Meeting. HNO 2026;74(12):829-837.',
              'Latest developments in human papillomavirus in head and neck oncology-highlights from the 2026 ASCO Annual Meeting',
              'Sharma',
              2026,
              '10.1007/s00106-026-01820-7'),
 '42955318': ('Schnellhardt S, Tribius S, Linxweiler M, et al. Radiotherapy of head and neck cancer : Highlights from the 2026 ASCO Annual Meeting. HNO 2026;74(12):814-820.',
              'Radiotherapy of head and neck cancer : Highlights from the 2026 ASCO Annual Meeting',
              'Schnellhardt',
              2026,
              '10.1007/s00106-026-01817-2'),
 '41570275': ('Mirghani H, Aupérin A, Even C, et al. Induction Nivolumab Before Chemoradiation in High-Risk Human Papillomavirus-Driven Oropharynx Cancers: IMMUNEBOOST-HPV, a Multicenter Randomized '
              'Phase II Trial. J Clin Oncol 2026;44(9):787-800.',
              'Induction Nivolumab Before Chemoradiation in High-Risk Human Papillomavirus-Driven Oropharynx Cancers: IMMUNEBOOST-HPV, a Multicenter Randomized Phase II Trial',
              'Mirghani',
              2026,
              '10.1200/JCO-25-00835'),
 '38561010': ('Machiels JP, Tao Y, Licitra L, et al. Pembrolizumab plus concurrent chemoradiotherapy versus placebo plus concurrent chemoradiotherapy in patients with locally advanced squamous cell '
              'carcinoma of the head and neck (KEYNOTE-412): a randomised, double-blind, phase 3 trial. Lancet Oncol 2024;25(5):572-587.',
              'Pembrolizumab plus concurrent chemoradiotherapy versus placebo plus concurrent chemoradiotherapy in patients with locally advanced squamous cell carcinoma of the head and neck '
              '(KEYNOTE-412): a randomised, double-blind, phase 3 trial',
              'Machiels',
              2024,
              '10.1016/S1470-2045(24)00100-1'),
 '33794205': ('Lee NY, Ferris RL, Psyrri A, et al. Avelumab plus standard-of-care chemoradiotherapy versus chemoradiotherapy alone in patients with locally advanced squamous cell carcinoma of the '
              'head and neck: a randomised, double-blind, placebo-controlled, multicentre, phase 3 trial. Lancet Oncol 2021;22(4):450-462.',
              'Avelumab plus standard-of-care chemoradiotherapy versus chemoradiotherapy alone in patients with locally advanced squamous cell carcinoma of the head and neck: a randomised, '
              'double-blind, placebo-controlled, multicentre, phase 3 trial',
              'Lee',
              2021,
              '10.1016/S1470-2045(20)30737-3'),
 '10601378': ('Calais G, Alfonsi M, Bardet E, et al. Randomized trial of radiation therapy versus concomitant chemotherapy and radiation therapy for advanced-stage oropharynx carcinoma. J Natl '
              'Cancer Inst 1999;91(24):2081-6.',
              'Randomized trial of radiation therapy versus concomitant chemotherapy and radiation therapy for advanced-stage oropharynx carcinoma',
              'Calais',
              1999,
              '10.1093/jnci/91.24.2081'),
 '14657228': ('Denis F, Garaud P, Bardet E, et al. Final results of the 94-01 French Head and Neck Oncology and Radiotherapy Group randomized trial comparing radiotherapy alone with concomitant '
              'radiochemotherapy in advanced-stage oropharynx carcinoma. J Clin Oncol 2004;22(1):69-76.',
              'Final results of the 94-01 French Head and Neck Oncology and Radiotherapy Group randomized trial comparing radiotherapy alone with concomitant radiochemotherapy in advanced-stage '
              'oropharynx carcinoma',
              'Denis',
              2004,
              '10.1200/JCO.2004.08.021'),
 '12504040': ('Denis F, Garaud P, Bardet E, et al. Late toxicity results of the GORTEC 94-01 randomized trial comparing radiotherapy with concomitant radiochemotherapy for advanced-stage oropharynx '
              'carcinoma: comparison of LENT/SOMA, RTOG/EORTC, and NCI-CTC scoring systems. Int J Radiat Oncol Biol Phys 2003;55(1):93-8.',
              'Late toxicity results of the GORTEC 94-01 randomized trial comparing radiotherapy with concomitant radiochemotherapy for advanced-stage oropharynx carcinoma: comparison of LENT/SOMA, '
              'RTOG/EORTC, and NCI-CTC scoring systems',
              'Denis',
              2003,
              '10.1016/s0360-3016(02)03819-1'),
 '12504039': ('Olmi P, Crispino S, Fallai C, et al. Locoregionally advanced carcinoma of the oropharynx: conventional radiotherapy vs. accelerated hyperfractionated radiotherapy vs. concomitant '
              'radiotherapy and chemotherapy--a multicenter randomized trial. Int J Radiat Oncol Biol Phys 2003;55(1):78-92.',
              'Locoregionally advanced carcinoma of the oropharynx: conventional radiotherapy vs. accelerated hyperfractionated radiotherapy vs. concomitant radiotherapy and chemotherapy--a '
              'multicenter randomized trial',
              'Olmi',
              2003,
              '10.1016/s0360-3016(02)03792-6'),
 '16683383': ('Fallai C, Bolner A, Signor M, et al. Long-term results of conventional radiotherapy versus accelerated hyperfractionated radiotherapy versus concomitant radiotherapy and chemotherapy '
              'in locoregionally advanced carcinoma of the oropharynx. Tumori 2006;92(1):41-54.',
              'Long-term results of conventional radiotherapy versus accelerated hyperfractionated radiotherapy versus concomitant radiotherapy and chemotherapy in locoregionally advanced carcinoma '
              'of the oropharynx',
              'Fallai',
              2006,
              '10.1177/030089160609200108'),
 '20427350': ('Sharma A, Mohanti BK, Thakar A, et al. Concomitant chemoradiation versus radical radiotherapy in advanced squamous cell carcinoma of oropharynx and nasopharynx using weekly cisplatin: '
              'a phase II randomized trial. Ann Oncol 2010;21(11):2272-2277.',
              'Concomitant chemoradiation versus radical radiotherapy in advanced squamous cell carcinoma of oropharynx and nasopharynx using weekly cisplatin: a phase II randomized trial',
              'Sharma',
              2010,
              '10.1093/annonc/mdq219'),
 '11483325': ('Staar S, Rudat V, Stuetzer H, et al. Intensified hyperfractionated accelerated radiotherapy limits the additional benefit of simultaneous chemotherapy--results of a multicentric '
              'randomized German trial in advanced head-and-neck cancer. Int J Radiat Oncol Biol Phys 2001;50(5):1161-71.',
              'Intensified hyperfractionated accelerated radiotherapy limits the additional benefit of simultaneous chemotherapy--results of a multicentric randomized German trial in advanced '
              'head-and-neck cancer',
              'Staar',
              2001,
              '10.1016/s0360-3016(01)01544-9'),
 '16464538': ('Semrau R, Mueller RP, Stuetzer H, et al. Efficacy of intensified hyperfractionated and accelerated radiotherapy and concurrent chemotherapy with carboplatin and 5-fluorouracil: '
              'updated results of a randomized multicentric trial in advanced head-and-neck cancer. Int J Radiat Oncol Biol Phys 2006;64(5):1308-16.',
              'Efficacy of intensified hyperfractionated and accelerated radiotherapy and concurrent chemotherapy with carboplatin and 5-fluorouracil: updated results of a randomized multicentric '
              'trial in advanced head-and-neck cancer',
              'Semrau',
              2006,
              '10.1016/j.ijrobp.2005.10.039'),
 '25670541': ('Budach V, Stromberger C, Poettgen C, et al. Hyperfractionated accelerated radiation therapy (HART) of 70.6 Gy with concurrent 5-FU/Mitomycin C is superior to HART of 77.6 Gy alone in '
              'locally advanced head and neck cancer: long-term results of the ARO 95-06 randomized phase III trial. Int J Radiat Oncol Biol Phys 2015;91(5):916-24.',
              'Hyperfractionated accelerated radiation therapy (HART) of 70.6 Gy with concurrent 5-FU/Mitomycin C is superior to HART of 77.6 Gy alone in locally advanced head and neck cancer: '
              'long-term results of the ARO 95-06 randomized phase III trial',
              'Budach',
              2015,
              '10.1016/j.ijrobp.2014.12.034'),
 '2451135': ('Eschwege F, Sancho-Garnier H, Gerard JP, et al. Ten-year results of randomized trial comparing radiotherapy and concomitant bleomycin to radiotherapy alone in epidermoid carcinomas of '
             'the oropharynx: experience of the European Organization for Research and Treatment of Cancer. NCI Monogr 1988;(6):275-8.',
             'Ten-year results of randomized trial comparing radiotherapy and concomitant bleomycin to radiotherapy alone in epidermoid carcinomas of the oropharynx: experience of the European '
             'Organization for Research and Treatment of Cancer',
             'Eschwege',
             1988,
             None),
 '9719123': ('Zakotnik B, Smid L, Budihna M, et al. Concomitant radiotherapy with mitomycin C and bleomycin compared with radiotherapy alone in inoperable head and neck cancer: final report. Int J '
             'Radiat Oncol Biol Phys 1998;41(5):1121-7.',
             'Concomitant radiotherapy with mitomycin C and bleomycin compared with radiotherapy alone in inoperable head and neck cancer: final report',
             'Zakotnik',
             1998,
             '10.1016/s0360-3016(98)00157-6'),
 '32064043': ('Noronha V, Patil VM, Joshi A, et al. Nimotuzumab-cisplatin-radiation versus cisplatin-radiation in HPV negative oropharyngeal cancer. Oncotarget 2020;11(4):399-408.',
              'Nimotuzumab-cisplatin-radiation versus cisplatin-radiation in HPV negative oropharyngeal cancer',
              'Noronha',
              2020,
              '10.18632/oncotarget.27443'),
 '23041591': ('Mesía R, Rueda A, Vera R, et al. Adjuvant therapy with cetuximab for locally advanced squamous cell carcinoma of the oropharynx: results from a randomized, phase II prospective trial. '
              'Ann Oncol 2013;24(2):448-453.',
              'Adjuvant therapy with cetuximab for locally advanced squamous cell carcinoma of the oropharynx: results from a randomized, phase II prospective trial',
              'Mesía',
              2013,
              '10.1093/annonc/mds291'),
 '17192685': ('Ullal SD, Shenoy KK, Pai MR, et al. Safety and radiosensitizing efficacy of sanazole (AK 2123) in oropharyngeal cancers: randomized controlled double blind clinical trial. Indian J '
              'Cancer 2006;43(4):151-5.',
              'Safety and radiosensitizing efficacy of sanazole (AK 2123) in oropharyngeal cancers: randomized controlled double blind clinical trial',
              'Ullal',
              2006,
              '10.4103/0019-509x.29419'),
 '175693': ('Lo TC, Wiley AL, Ansfield FJ, et al. Combined radiation therapy and 5-fluorouracil for advanced squamous cell carcinoma of the oral cavity and oropharynx: a randomized study. AJR Am J '
            'Roentgenol 1976;126(2):229-35.',
            'Combined radiation therapy and 5-fluorouracil for advanced squamous cell carcinoma of the oral cavity and oropharynx: a randomized study',
            'Lo',
            1976,
            '10.2214/ajr.126.2.229'),
 '6343309': ('Marcial VA, Hanley JA, Hendrickson F, et al. Split-course radiation therapy of carcinoma of the base of the tongue: results of a prospective national collaborative clinical trial '
             'conducted by the Radiation Therapy Oncology Group. Int J Radiat Oncol Biol Phys 1983;9(4):437-43.',
             'Split-course radiation therapy of carcinoma of the base of the tongue: results of a prospective national collaborative clinical trial conducted by the Radiation Therapy Oncology Group',
             'Marcial',
             1983,
             '10.1016/0360-3016(83)90059-7'),
 '27019396': ('Garden AS, Fuller CD, Rosenthal DI, et al. Radiation therapy (with or without neck surgery) for phenotypic human papillomavirus-associated oropharyngeal cancer. Cancer '
              '2016;122(11):1702-7.',
              'Radiation therapy (with or without neck surgery) for phenotypic human papillomavirus-associated oropharyngeal cancer',
              'Garden',
              2016,
              '10.1002/cncr.29965'),
 '31345387': ('Misiukiewicz K, Gupta V, Miles BA, et al. Standard of care vs reduced-dose chemoradiation after induction chemotherapy in HPV+ oropharyngeal carcinoma patients: The Quarterback trial. '
              'Oral Oncol 2019;95:170-177.',
              'Standard of care vs reduced-dose chemoradiation after induction chemotherapy in HPV+ oropharyngeal carcinoma patients: The Quarterback trial',
              'Misiukiewicz',
              2019,
              '10.1016/j.oraloncology.2019.06.021'),
 '41564691': ('Lovett JT, Wotman MT, Westra WH, et al. Long-Term outcomes of induction chemotherapy-guided reduced-dose chemoradiotherapy in poor-risk HPV-Positive oropharyngeal Cancer: Results from '
              'the sequential quarterback trials. Oral Oncol 2026;174:107858.',
              'Long-Term outcomes of induction chemotherapy-guided reduced-dose chemoradiotherapy in poor-risk HPV-Positive oropharyngeal Cancer: Results from the sequential quarterback trials',
              'Lovett',
              2026,
              '10.1016/j.oraloncology.2026.107858'),
 '28029303': ('Marur S, Li S, Cmelak AJ, et al. E1308: Phase II Trial of Induction Chemotherapy Followed by Reduced-Dose Radiation and Weekly Cetuximab in Patients With HPV-Associated Resectable '
              'Squamous Cell Carcinoma of the Oropharynx- ECOG-ACRIN Cancer Research Group. J Clin Oncol 2017;35(5):490-497.',
              'E1308: Phase II Trial of Induction Chemotherapy Followed by Reduced-Dose Radiation and Weekly Cetuximab in Patients With HPV-Associated Resectable Squamous Cell Carcinoma of the '
              'Oropharynx- ECOG-ACRIN Cancer Research Group',
              'Marur',
              2017,
              '10.1200/JCO.2016.68.3300'),
 '42820118': ('Cmelak AJ, Flamand Y, Marur S, et al. Patient Reported Toxicity with Radiation Deintensification in HPV-Associated Oropharynx Cancer: ECOG-ACRIN E2399 and E1308. JCO Oncol Adv '
              '2026;3(3):e2500134.',
              'Patient Reported Toxicity with Radiation Deintensification in HPV-Associated Oropharynx Cancer: ECOG-ACRIN E2399 and E1308',
              'Cmelak',
              2026,
              '10.1200/oa-25-00134'),
 '30481287': ('Seiwert TY, Foster CC, Blair EA, et al. OPTIMA: a phase II dose and volume de-escalation trial for human papillomavirus-positive oropharyngeal cancer. Ann Oncol 2019;30(2):297-302.',
              'OPTIMA: a phase II dose and volume de-escalation trial for human papillomavirus-positive oropharyngeal cancer',
              'Seiwert',
              2019,
              '10.1093/annonc/mdy522'),
 '34662771': ('Rosenberg AJ, Agrawal N, Pearson A, et al. Risk and response adapted de-intensified treatment for HPV-associated oropharyngeal cancer: Optima paradigm expanded experience. Oral Oncol '
              '2021;122:105566.',
              'Risk and response adapted de-intensified treatment for HPV-associated oropharyngeal cancer: Optima paradigm expanded experience',
              'Rosenberg',
              2021,
              '10.1016/j.oraloncology.2021.105566'),
 '38842838': ('Rosenberg AJ, Agrawal N, Juloori A, et al. Neoadjuvant Nivolumab Plus Chemotherapy Followed By Response-Adaptive Therapy for HPV+ Oropharyngeal Cancer: OPTIMA II Phase 2 Open-Label '
              'Nonrandomized Controlled Trial. JAMA Oncol 2024;10(7):923-931.',
              'Neoadjuvant Nivolumab Plus Chemotherapy Followed By Response-Adaptive Therapy for HPV+ Oropharyngeal Cancer: OPTIMA II Phase 2 Open-Label Nonrandomized Controlled Trial',
              'Rosenberg',
              2024,
              '10.1001/jamaoncol.2024.1530'),
 '28434660': ('Chen AM, Felix C, Wang PC, et al. Reduced-dose radiotherapy for human papillomavirus-associated squamous-cell carcinoma of the oropharynx: a single-arm, phase 2 study. Lancet Oncol '
              '2017;18(6):803-811.',
              'Reduced-dose radiotherapy for human papillomavirus-associated squamous-cell carcinoma of the oropharynx: a single-arm, phase 2 study',
              'Chen',
              2017,
              '10.1016/S1470-2045(17)30246-2'),
 '37574169': ('Xu T, Shen C, Zhou X, et al. Selective Treatment Deintensification by Reducing Radiation Dose and Omitting Concurrent Chemotherapy Based on Response to Induction Chemotherapy in Human '
              'Papillomavirus-Associated Oropharyngeal Squamous Cell Carcinoma: A Single-Arm, Phase 2 Trial (IChoice-01). Int J Radiat Oncol Biol Phys 2024;118(1):169-178.',
              'Selective Treatment Deintensification by Reducing Radiation Dose and Omitting Concurrent Chemotherapy Based on Response to Induction Chemotherapy in Human Papillomavirus-Associated '
              'Oropharyngeal Squamous Cell Carcinoma: A Single-Arm, Phase 2 Trial (IChoice-01)',
              'Xu',
              2024,
              '10.1016/j.ijrobp.2023.07.037'),
 '42701122': ('Yokota T, Tsuzuki T, Onitsuka T, et al. Neoadjuvant triplet chemotherapy enables radiotherapy avoidance in human papillomavirus-associated oropharyngeal cancer: a multicentre Phase II '
              'trial. Br J Cancer 2026;135(11):1800-1807.',
              'Neoadjuvant triplet chemotherapy enables radiotherapy avoidance in human papillomavirus-associated oropharyngeal cancer: a multicentre Phase II trial',
              'Yokota',
              2026,
              '10.1038/s41416-026-03610-y')}


def C(pmid):
    """Citation of a PubMed record with its links."""
    cit, title, first, year, doi = CIT[pmid]
    return cit + sp(PL(title, first, year, pmid=pmid, doi=doi))


def R(pmid, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def PMC(i, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{i}/")


def CT(n):
    return (f"ClinicalTrials.gov {n}", f"https://clinicaltrials.gov/study/{n}")


# ============================================================== prognosis: tobacco and HPV

SMOKE = E("RTOG 9003 and RTOG 0129 (USA): tobacco dose", "tobacco exposure by p16 status in two phase III trials", [
    "Oropharynx cancers from a radiotherapy trial (1991-1997) and a chemoradiotherapy trial (2002-2005). p16 positive 39.5% in RTOG 9003 and 68.0% in RTOG 0129; median pack-years p16+ vs p16-: 29 vs 45.9 and 10 vs 40.",
    C("22565003"),
    "Adjusted risk of progression or death rose by 1% per pack-year (HR 1.01, 95% CI 1.00-1.01, p=0.002) or 2% per year of smoking (HR 1.02, 1.01-1.03, p&lt;0.001), independent of p16 status and treatment.",
    "Smoking during radiotherapy doubled the risk of death (RTOG 9003: HR 2.19, 1.46-3.28). Second primary tumours rose by 1.5% per pack-year (HR 1.015, 1.005-1.026).",
], read=[R("22565003")], tags=[ABS])

MARCHHPV = E("MARCH-HPV project (individual patient data)", "p16 and smoking as prognostic factors after radiotherapy for oropharyngeal cancer", [
    "815 patients from RTOG 9003, DAHANCA 6&amp;7, RTOG 0129 and ARTSCAN; 465 (57%) p16 positive.",
    C("29100700"),
    "p16+ vs p16-: PFS HR 0.42 (95% CI 0.34-0.51), 28.9% absolute difference at 10 years; OS HR 0.40 (0.32-0.49), 32.1% at 10 years.",
    "Within p16+ disease, never smokers vs former/current smokers: PFS HR 0.49 (0.33-0.75), 24.2% difference at 10 years.",
    "Fractionation: see Altered Fractionation below.",
], read=[R("29100700")], tags=[META, ABS])

RT0129 = E("RTOG 0129, 2010 (USA; NCT00047008): outcome and risk groups missing from the entry below", "HPV status and survival, stage III-IV oropharyngeal cancer, accelerated vs standard fractionation with cisplatin", [
    "Retrospective analysis inside a phase III trial. HPV status known in 323 of 433 oropharynx cancers; 206 (63.8%) HPV positive. Median follow-up 4.8 years.",
    C("20530316"),
    ("Outcome, HPV+ vs HPV-:", [
        "3-year OS 82.4% (95% CI 77.2-87.6) vs 57.1% (48.1-66.1), p&lt;0.001; adjusted HR for death 0.42 (0.27-0.66).",
        "3-year PFS 73.7% (67.7-79.8) vs 43.4% (34.4-52.4); adjusted HR 0.49 (0.33-0.74).",
        "Each pack-year raised the risk of death by 1%, similarly in HPV+ and HPV- disease.",
    ]),
    ("Risk stratification (recursive partitioning, 266 patients), 3-year OS:", [
        "Low risk 93.0% (88.3-97.7): HPV+ with 10 pack-years or fewer, or more than 10 pack-years with N0-N2a.",
        "Intermediate risk 70.8% (60.7-80.8), HR vs low 3.54 (1.91-6.57): HPV+ with more than 10 pack-years and N2b-N3, or HPV- with 10 pack-years or fewer and T2-T3.",
        "High risk 46.2% (34.7-57.7), HR vs low 7.16 (3.97-12.93): the other HPV- patients (more than 10 pack-years, or T4).",
    ]),
    "Accelerated vs standard fractionation: no OS difference in HPV+ (HR 0.89, 0.51-1.55) or HPV- disease (HR 0.91, 0.69-1.19).",
], read=[PMC("PMC2943767")])

RT0129L = E("RTOG 0129 and RTOG 0522: long-term results and validation of the risk groups", "low / intermediate / high risk, chemoradiotherapy", [
    "RTOG 0129 final report: 721 analysable patients with head and neck cancer, median follow-up 7.9 years. In oropharynx cancer 8-year OS was 70.9% p16+ vs 30.2% p16- (HR 0.30, 95% CI 0.21-0.42, p&lt;0.001).",
    C("25366680"),
    "Validation: 260 oropharynx patients from RTOG 0129 (median follow-up 7.9 years) and 287 from RTOG 0522 (4.7 years).",
    C("30913305"),
    ("Results (low / intermediate / high risk):", [
        "RTOG 0129: 5-year OS 87.6% / 61.3% / 33.4%; 5-year PFS 80.3% / 50.4% / 24.7%.",
        "RTOG 0522: 5-year OS 88.1% / 69.9% / 45.1%; 5-year PFS 72.9% / 56.1% / 42.2%.",
        "Patients who would have been eligible for NRG-HN002: 5-year PFS 80.1% (RTOG 0129, n=61) and 82.2% (RTOG 0522, n=65) after full-dose chemoradiotherapy.",
    ]),
    "Conclusion: the risk groups held at 5 years and were reproducible, but the authors advised a stricter definition of low risk for de-intensification trials.",
], read=[R("25366680"), PMC("PMC6594017")])

RT0522 = E("RTOG 0522 (USA; phase III): HPV-related result", "accelerated RT plus cisplatin, with vs without cetuximab", [
    "891 analysed patients with stage III-IV head and neck cancer; median follow-up 3.8 years. Adding cetuximab did not improve outcome (see " + hn("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ").",
    C("25154822"),
    "p16+ vs p16- oropharynx: 3-year PFS 72.8% vs 49.2% and OS 85.6% vs 60.1%, both p&lt;0.001. EGFR expression did not separate outcomes.",
], read=[R("25154822")], tags=[ABS])

TROG0202 = E("TROG 02.02 HeadSTART (international; phase III): p16 substudy", "cisplatin-RT with or without tirapazamine, oropharynx", [
    "185 eligible oropharynx patients with p16 results; 106 (57%) p16 positive.",
    C("20697079"),
    "p16+ vs p16-: 2-year OS 91% vs 74%, HR 0.36 (95% CI 0.17-0.74), p=0.004; failure-free survival 87% vs 72%, HR 0.39 (0.20-0.74), p=0.003.",
    "Tirapazamine: a non-significant trend to better locoregional control in p16- disease only (HR 0.33, 0.09-1.24, p=0.13).",
    "Quality of life (n=200): p16+ patients started higher but fell more during chemoradiotherapy, and were again better by 12 months. " + C("27209505"),
], read=[R("20697079"), R("27209505", "PubMed abstract (quality of life)")], tags=[ABS])

TAX324 = E("TAX 324 (phase III): HPV subset", "induction chemotherapy followed by chemoradiotherapy, oropharynx", [
    "111 of 264 oropharynx patients had an evaluable biopsy; 56 HPV+ and 55 HPV-.",
    C("21317223"),
    "HPV+ vs HPV-: 5-year OS 82% vs 35%, p&lt;0.0001 (HR 0.20); locoregional failure 13% vs 42%, p=0.0006.",
], read=[R("21317223")], tags=[ABS])

DAH = E("DAHANCA trials (Denmark)", "p16 after radiotherapy, with the oropharynx separated from other sites", [
    "1294 patients with stage III-IV pharynx and larynx cancer treated in DAHANCA trials 1992-2012; p16+ in 425 of 815 oropharynx and 65 of 479 other cancers.",
    C("25544647"),
    "Oropharynx, p16+ vs p16-: locoregional failure HR 0.43 (95% CI 0.32-0.57), event-free survival HR 0.44 (0.35-0.56), OS HR 0.38 (0.29-0.49). No effect of p16 outside the oropharynx (OS HR 0.82, 0.59-1.16).",
    "DAHANCA 19 (phase III), 271 oropharynx cancers: p16 staining and HPV DNA sequencing agreed in 98%; HPV DNA testing or genotype (HPV16 in 87% of HPV-positive cases) added no prognostic information to p16. " + C("37837201"),
], read=[R("25544647"), R("37837201", "PubMed abstract (DAHANCA 19)")], tags=[ABS])

HPVMETA = E("Meta-analyses of HPV status after radiotherapy", "HPV+ vs HPV- oropharyngeal cancer", [
    "30 studies of radiotherapy-based treatment: OS HR 0.33, disease-specific survival HR 0.24, disease-free survival HR 0.31, all p&lt;0.00001.",
    C("23606404"),
    "Five randomised trials with post hoc HPV status (1130 patients): OS HR 0.49 (95% CI 0.35-0.69), locoregional failure HR 0.43 (0.17-1.11), disease-specific survival HR 0.41 (0.30-0.56).",
    C("25091798"),
], read=[R("23606404"), R("25091798")], tags=[META, ABS])

PROGR = E("Survival after progression (RTOG 0129 and RTOG 0522)", "p16+ vs p16- oropharyngeal cancer that progressed after platinum chemoradiotherapy", [
    "181 patients (105 p16+, 76 p16-); median follow-up after progression 4.0 years. Median time to progression was similar (8.2 vs 7.3 months).",
    C("24958820"),
    "2-year OS after progression 54.6% vs 27.6%, median 2.6 vs 0.8 years, p&lt;0.001. Adjusted HR for death: p16+ 0.48 (95% CI 0.31-0.74), salvage surgery 0.48 (0.27-0.84), distant vs locoregional progression 1.99 (1.28-3.09).",
    "RTOG 1016: 61 of 805 patients (7.6%) had salvage surgery. After locoregional failure, 5-year OS was 45% with vs 17% without salvage surgery (HR 0.41, 0.23-0.74). " + C("36401615"),
], read=[R("24958820"), R("36401615", "PubMed abstract (RTOG 1016 salvage)")], tags=[ABS])

SURR = E("Surrogate endpoints (individual patient data; RTOG 9003, 0129, 0234, 0522, 1016)", "p16+ oropharyngeal cancer", [
    "1373 patients, median follow-up 4.2 years.",
    C("38423050"),
    "Trial-level correlation of treatment effects with OS (r2): locoregional PFS 0.88, distant metastasis-free survival 0.96, PFS 0.92. Locoregional or distant control alone correlated less strongly.",
    "Why it matters here: de-escalation trials report PFS years before OS differences can appear.",
], read=[R("38423050")], tags=[META, ABS])

# ============================================================== HPV and EGFR

IMCL = E("IMCL-9815 (Bonner; phase III): p16 analysis", "RT with vs without cetuximab, oropharynx", [
    "Retrospective p16 testing in 182 oropharynx patients; 41% p16 positive.",
    C("26712222"),
    "p16+ vs p16-: OS HR 0.40 (95% CI 0.21-0.74) after RT alone and 0.16 (0.07-0.36) after RT plus cetuximab.",
    "Cetuximab improved locoregional control, OS and PFS in both p16 groups; interaction tests were not significant (p=0.087, 0.085 and 0.253).",
], read=[R("26712222")], tags=[ABS])

ARTPOOL = E("ARTSCAN and ARTSCAN III (Sweden): pooled p16+ patients", "RT alone vs RT plus cetuximab, HPV-positive oropharynx", [
    "Non-randomised comparison across two randomised trials: 74 patients had RT alone and 89 RT plus cetuximab, same schedule (68 Gy in 34 fractions). Median follow-up 5.3 years.",
    C("42291799"),
    "5-year locoregional control 84% (95% CI 76-93) with RT alone vs 82% (75-91) with cetuximab; adjusted HR 1.18 (0.54-2.6), p=0.70.",
    "Conclusion: no support for a radiosensitising effect of cetuximab in HPV-positive disease. The authors note that no randomised trial has tested this question in HPV-positive disease alone.",
], read=[R("42291799")], tags=[ABS])

EGFRDK = E("DAHANCA (Denmark): EGFR and p16 combined", "336 oropharyngeal cancers, primary RT 66-68 Gy", [
    C("24060179"),
    "Low EGFR expression was commoner in p16+ tumours (p&lt;0.0001). For local control p16 was strongly prognostic (HR 0.22, 95% CI 0.13-0.38) and EGFR weakly (HR 0.53, 0.29-0.94); only p16 remained in the multivariable analysis.",
], read=[R("24060179")], tags=[RETRO, ABS])

CD103 = E("TROG 12.01 and De-ESCALaTE: CD103+ immune cells", "who does well with cetuximab-RT?", [
    "Tumour samples from 159 and 145 trial patients; CD103+ intratumoral immune cells high (30% or more) in 27%. Median follow-up 3.2 years.",
    C("35525376"),
    "Cetuximab-RT, high vs low CD103: 3-year failure-free survival 93% vs 74%, adjusted HR 0.22 (95% CI 0.12-0.41), p&lt;0.001; 3-year OS 100% vs 86%. No significant difference in failure-free survival after cisplatin-RT.",
    "RTOG 1016: the germline KRAS variant (16% of 562 tested) was not associated with outcome, and its interactions with treatment for toxicity were not significant. " + C("41790036"),
], read=[R("35525376"), R("41790036", "PubMed abstract (KRAS variant)")], tags=[ABS])

# ============================================================== early stage

TMHBT = E("Tata Memorial (India; phase III): IMRT vs IMRT plus brachytherapy", "T1-T2 N0 oropharynx, 50 Gy IMRT then randomisation", [
    "Randomised, Nov 2010 - Feb 2020, n=90: IMRT 20 Gy in 10 fractions (n=46) vs high-dose-rate brachytherapy 21 Gy in 7 fractions, two a day (n=44). Primary endpoint: xerostomia at 6 months on salivary scintigraphy. Median follow-up 42.5 months.",
    C("37660737"),
    "Xerostomia at 6 months 44% (14/32) with IMRT vs 14% (5/35) with brachytherapy, p=0.008; physician-rated grade 2 or higher 30% vs 6.7%, p=0.02.",
    "3-year local control 56.4% vs 66.2%, p=0.24.",
    "Other brachytherapy evidence: " + hn("Brachytherapy", "Brachytherapy") + ".",
], read=[R("37660737")], tags=[ABS])

PODDAR = E("Poddar (India): six vs five fractions a week", "stage I-II oropharynx, 66 Gy in 33 fractions, no chemotherapy", [
    "Randomised, n=60. Complete response at 1 year 76% with six fractions vs 64% with five; recurrence at 1 year 12% vs 20% (no p values in the abstract). More acute grade 2-3 toxicity with six fractions; no significant difference in late toxicity.",
    C("29199652"),
], read=[R("29199652")], tags=[RP2, ABS])

JCOG1208 = E("JCOG1208 (Japan)", "IMRT alone with reduced elective nodal volumes, T1-2 N0-1 oropharynx", [
    "Prospective single-arm multicentre study, n=57; 70 Gy in 35 fractions, no concurrent chemotherapy. Primary endpoint 3-year OS (threshold 80%). Median follow-up 6.8 years.",
    C("42365922"),
    "3-year OS 93.0% (95% CI 82.4-97.3), 5-year OS 87.6% (75.8-93.9); 5-year PFS 77.0% and locoregional PFS 78.8%. No recurrence was confined to an omitted nodal region; one patient had a grade 3 or higher late event.",
    "Most patients who progressed had p16-negative or unknown disease and/or a smoking history.",
], read=[R("42365922")], tags=["Single-arm trial", ABS])

NCDBN0 = E("NCDB 2010-2017 (USA)", "definitive RT alone vs concurrent chemoradiotherapy, T1-3 N0 oropharynx", [
    "2830 patients, multivariable and propensity-matched analyses.",
    C("35605559"),
    "After matching, T1-2 N0: no OS difference in HPV- (HR 1.10, 95% CI 0.85-1.43) or HPV+ disease (HR 1.15, 0.79-1.68).",
    "T3 N0: better OS with chemoradiotherapy in HPV- (HR 0.43, 0.31-0.59) and HPV+ disease (HR 0.39, 0.25-0.61).",
], read=[R("35605559")], tags=[REG, ABS])

# ============================================================== induction before RT, pre-HPV era

GETTEC = E("GETTEC (France; Domenge)", "neoadjuvant cisplatin-fluorouracil then local treatment vs the same local treatment, oropharynx", [
    "Randomised, 1986-1992, n=318; three cycles of cisplatin 100 mg/m2 and fluorouracil 1000 mg/m2/day for 5 days, then surgery plus RT or RT alone.",
    C("11189100"),
    "OS better with neoadjuvant chemotherapy (p=0.03): median 5.1 vs 3.3 years. Event-free survival p=0.11.",
    "The effect did not differ between surgery plus RT and RT alone. The control arm had no concurrent chemotherapy, so the trial does not compare induction with chemoradiotherapy.",
], read=[R("11189100")], tags=[ABS])

GUPTA = E("Gupta (India)", "induction cisplatin-fluorouracil then weekly cisplatin-RT vs weekly cisplatin-RT, oropharynx", [
    "Randomised, n=105 (48 vs 57); RT 66-70 Gy in 6.5-7 weeks. Primary endpoints: response and acute toxicity.",
    C("19276670"),
    "Response rate and acute toxicity similar (p&gt;0.05); disease-free and overall survival, secondary endpoints, better with induction (p&lt;0.05). The abstract gives no survival figures.",
    "Induction before chemoradiotherapy across head and neck sites: " + hn("Neoadjuvant_Chemo", "Neoadjuvant Chemo") + ".",
], read=[R("19276670")], tags=[ABS])

OLDIND = E("Other randomised induction trials with an oropharynx stratum or majority", "chemotherapy before local treatment vs local treatment alone", [
    "Creteil (France; Mazeron), stage II-IV oropharynx or oral cavity, n=131: bleomycin, methotrexate, fluorouracil and cisplatin. Median survival 22 months with vs 29 months without chemotherapy; no difference in survival. " + C("1376306"),
    "France (Gedouin), base of tongue and hypopharynx, n=133: cisplatin-fluorouracil; 85% primary response but no significant OS gain. " + C("8688215"),
    "EORTC intra-arterial vincristine-bleomycin before surgery, n=222: median survival 3 years in both arms in the posterior oral cavity / oropharynx stratum. " + C("1718348"),
    "Germany (Volling), T2-3 N0-2 oral cavity and tonsil, n=144: carboplatin-fluorouracil before surgery and RT. OS 58% vs 45% (not significant); disease-free survival 61% vs 43%, p=0.03. " + C("10550374"),
], read=[R("1376306", "PubMed (Mazeron)"), R("8688215", "PubMed (Gedouin)"), R("1718348", "PubMed (EORTC)"), R("10550374", "PubMed (Volling)")], tags=[ABS])

CHEMOMETA = E("MACH-NC by tumour site, and the Cochrane review", "chemotherapy added to locoregional treatment", [
    "MACH-NC by site: individual data from 87 trials (1965-2000), 16 192 patients, median follow-up 5.6 years. Benefit was similar in every site (HR 0.87-0.88, interaction p=0.99). In the oropharynx the effect depended on timing (interaction p&lt;0.0001), in favour of concomitant chemotherapy, with an 8.1% absolute OS gain at 5 years.",
    C("21684027"),
    "Cochrane review 2021 (100 trials, 18 813 patients, over half with oral cavity or oropharynx cancer; search to September 2021): primary chemoradiotherapy vs RT alone, death HR 0.74 (95% CI 0.67-0.83; 24 trials). No clear survival benefit from induction before RT (platinum-fluorouracil, HR 0.85, 0.70-1.04) or before cisplatin-RT (HR 0.71, 0.37-1.35; with added docetaxel HR 1.08, 0.80-1.44).",
    C("34929047"),
    "All-site updates: " + hn("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ".",
], read=[R("21684027"), R("34929047")], tags=[META, ABS])

# ============================================================== fractionation

EORTC22791 = E("EORTC 22791 (Horiot): figures", "hyperfractionated vs conventional RT, T2-T3 N0-1 (nodes under 3 cm) oropharynx, base of tongue excluded", [
    "Phase III, 1980-1987, n=356: 80.5 Gy in 70 fractions of 1.15 Gy twice a day over 7 weeks vs 70 Gy in 35-40 fractions over 7-8 weeks.",
    C("1480768"),
    "5-year local control 59% vs 40%, p=0.02; the gain was seen in T3 N0-1, not in T2. Trend to better survival (p=0.08). No difference in late normal tissue damage.",
], read=[R("1480768")], tags=[ABS])

PINTO = E("Pinto (Brazil)", "hyperfractionated vs conventional RT, stage III-IV oropharynx", [
    "Randomised, single institution, 1986-1989, n=112 (98 analysed): 70.4 Gy in 64 fractions of 1.1 Gy twice a day vs 66 Gy in 33 fractions, both in 6.5 weeks. Median follow-up 25 months.",
    C("1869454"),
    "Control in the oropharynx 84% vs 64%, p=0.02; nodal control 55% vs 57%. OS at 42 months 27% vs 8%, p=0.03. Acute toxicity similar.",
], read=[R("1869454")], tags=[ABS])

RISHI = E("Chandigarh (India; Rishi)", "concomitant-boost RT alone vs concurrent cisplatin-RT, stage III-IVA oropharynx", [
    "Phase III, 2006-2010, n=216: 67.5 Gy in 40 fractions over 5 weeks vs 66 Gy in 33 fractions over 6.5 weeks with cisplatin 100 mg/m2 on days 1, 22 and 43.",
    C("23746674"),
    "2-year disease-free survival 61% vs 56% (HR 0.81, 95% CI 0.53-1.2, p=0.2). Chemoradiotherapy did better when nodes exceeded 2 cm (p=0.05).",
    "Boost arm vs chemoradiotherapy: grade 3-4 mucositis 55% vs 39% (p=0.02); late grade 3 xerostomia 18% vs 33% (p&lt;0.0001); quality of life better at every visit.",
    "Pooled individual data point the other way: in MARCH, OS was worse with altered fractionation alone than with chemoradiotherapy (HR 1.22, 1.05-1.42; all sites). " + C("28757375"),
], read=[R("23746674"), R("28757375", "PubMed abstract (MARCH)")], tags=[ABS])

DAHP16 = E("DAHANCA 6&amp;7 (Denmark; phase III): p16 analysis", "six vs five fractions a week, RT without chemotherapy", [
    "p16 known in 794 patients with head and neck cancer.",
    C("21429609"),
    "Six fractions improved locoregional control in p16+ (HR 0.56, 95% CI 0.33-0.96) and p16- tumours (HR 0.77, 0.60-0.99), and disease-specific survival in p16+ tumours (adjusted HR 0.43, 0.22-0.82).",
    "Conclusion: the benefit of moderate acceleration did not depend on p16.",
], read=[R("21429609")], tags=[ABS])

ARTSCAN = E("ARTSCAN (Sweden; phase III) and MARCH-HPV: fractionation by p16", "altered vs conventional fractionation", [
    "ARTSCAN, 68 Gy in 4.5 vs 7 weeks: 5-year locoregional control 65.5% vs 64.9% (p=0.75), OS similar. In 206 oropharynx cancers (74% p16+) p16 did not predict response to acceleration.",
    C("26427805"),
    "MARCH-HPV (815 oropharynx patients, four trials): no interaction between p16 status and fractionation schedule. " + C("29100700"),
    "All-site fractionation evidence: " + hn("Altered_Fractionation", "Altered Fractionation") + ".",
], read=[R("26427805"), R("29100700", "PubMed abstract (MARCH-HPV)")], tags=[ABS])

COCHRT = E("Cochrane review 2010: radiotherapy regimens", "trials with over half the patients having oral cavity or oropharynx cancer", [
    "30 trials, 6535 patients; 17 compared altered with conventional fractionation.",
    C("21154367"),
    "Altered fractionation: death HR 0.86 (95% CI 0.76-0.98), locoregional failure HR 0.79 (0.70-0.89). No significant difference for neutrons, preoperative RT or other comparisons.",
], read=[R("21154367")], tags=[META, ABS])

ESCAL = E("Dose escalation in higher-risk oropharyngeal cancer", "CompARE arm 3 (UK) and INTELHOPE (India)", [
    "CompARE arm 3 vs arm 1, intermediate- or high-risk oropharynx, n=257 (85 vs 172), closed to recruitment in 2019: 64 Gy in 25 fractions vs 70 Gy in 35 fractions, both with cisplatin. Median follow-up 38.1 months. 3-year OS 76% vs 82% (adjusted HR 1.17, 95% CI 0.66-2.08) and event-free survival 70% vs 73% (HR 1.02, 0.63-1.66). Grade 3 or higher mucositis (CTCAE v4) 69% vs 48%, p=0.001. Read in 2026 slides of a UK radiotherapy network; no full paper found.",
    "Protocol: " + C("38221636"),
    "INTELHOPE, randomised phase II, p16-negative oropharynx (n=60) and larynx-hypopharynx (n=42): FDG-PET-guided 73.5 Gy vs 66 Gy in 30 fractions with weekly cisplatin. 2-year locoregional control 82.2% vs 88.6%, p=0.57; no difference in disease-free or overall survival. " + C("42435815"),
], read=[("West Midlands Radiotherapy Network slides, Feb 2026", "https://westmidlandsradiotherapynetwork.nhs.uk/wp-content/uploads/2026/02/HN-ComPARE-Feb-2026.pdf"), R("42435815", "PubMed abstract (INTELHOPE)"), PMC("PMC10788973", "PMC (CompARE protocol)")], tags=[CONG])

# ============================================================== HPV+: cisplatin vs cetuximab

R1016 = E("RTOG 1016 (USA/Canada; NCT01302834): confidence intervals and later reports", "RT plus cetuximab vs RT plus cisplatin, HPV+ oropharynx", [
    "Main result (n=849 randomised, 805 eligible; median follow-up 4.5 years; primary endpoint OS, non-inferiority margin 1.45): OS HR 1.45 (one-sided 95% upper limit 1.94), non-inferiority not met. PFS HR 1.72 (95% CI 1.29-2.29), locoregional failure HR 2.05 (1.35-3.10). Moderate to severe toxicity, cetuximab vs cisplatin: acute 77.4% vs 81.7%, late 16.5% vs 20.4%; neither difference significant.",
    C("30449625"),
    "Quality of life (375 patients): no difference between arms in the change from baseline to 6 months in any domain. " + C("41825810"),
    "Hearing: mild to severe self-reported handicap at the end of treatment 32% with cisplatin vs 20% with cetuximab; adjusted odds ratio 3.73 (2.10-6.62), consistent to 1 year. " + C("40829719"),
    "No longer-term survival update was found up to December 2026.",
], read=[R("30449625"), R("41825810", "PubMed abstract (quality of life)"), R("40829719", "PubMed abstract (hearing)")], tags=[ABS])

DEESC = E("De-ESCALaTE HPV (UK, Ireland, Netherlands; ISRCTN33522080): complete 2-year data", "RT plus cetuximab vs RT plus cisplatin, low-risk HPV+ oropharynx", [
    "334 randomised (166 cisplatin, 168 cetuximab).",
    C("31794928"),
    "Cisplatin vs cetuximab: 2-year OS 97.5% vs 90.0%, HR 3.27 (95% CI 1.45-7.36), p=0.025; recurrence 6.4% vs 16.0%, HR 2.67 (1.38-5.15), p=0.0024.",
    "No difference in EQ-5D utility at any time; 0.107 more quality-adjusted life years with cisplatin at 24 months (p=0.007) and lower cost.",
    "Correction to the entry below: 6% vs 16% is recurrence of any type at 2 years, not local recurrence, and the report gives 2-year, not 5-year, results.",
], read=[R("31794928"), R("30449623", "PubMed abstract (2019)")], tags=[ABS])

TROG1201 = E("TROG 12.01 (Australia/New Zealand; NCT01855451)", "RT plus weekly cisplatin vs RT plus cetuximab, low-risk HPV+ oropharynx", [
    "Randomised, 15 sites, 2013-2018; 189 enrolled, 182 analysed (92 vs 90). RT 70 Gy in 35 fractions; cisplatin 40 mg/m2 weekly x7 or cetuximab. Primary endpoint: symptom severity (MDASI-HN) to 13 weeks after RT.",
    C("34098030"),
    "No difference in symptom severity (difference 0.05, 95% CI -0.19 to 0.30, p=0.66) or in mean number of grade 3 or higher acute events (4.35 vs 3.82, p=0.108).",
    "3-year failure-free survival 93% (86-97) vs 80% (70-87); HR 3.0 for cetuximab (1.2-7.7), p=0.015.",
    "Substudies: no difference in swallowing on videofluoroscopy (126 patients); hearing loss at 12 months in 45.5% with cisplatin and 34.8% with cetuximab, worst at 8000 Hz (101 patients). " + C("40662470") + " " + C("42034301"),
], read=[R("34098030"), R("40662470", "PubMed abstract (swallowing)"), R("42034301", "PubMed abstract (hearing)")], tags=[ABS])

ART3 = E("ARTSCAN III (Sweden; phase III): p16+ oropharynx", "RT plus weekly cisplatin vs RT plus cetuximab", [
    "Closed early after an unplanned interim analysis; 291 analysed, 76% with p16+ oropharyngeal cancer.",
    "p16+ oropharynx, post hoc: death HR 5.70 for cetuximab vs cisplatin (95% CI 1.67-19.5), interaction p=0.03; p16- oropharynx HR 1.03 (0.36-3.00); other sites HR 1.02 (0.41-2.58).",
    C("33052757"),
    "Mature result, all patients, median follow-up 7.5 years for OS: 5-year OS 82% vs 71%, adjusted HR 1.66 (1.08-2.56), p=0.021; locoregional failure HR 2.24 (1.25-4.02). " + C("40543675"),
    "More: " + hn("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ".",
], read=[PMC("PMC7771720"), R("40543675", "PubMed abstract (mature results)")])

CETMETA = E("Meta-analyses: cetuximab-RT vs cisplatin-RT in HPV+ oropharynx", "randomised trials", [
    "Swain 2022, five randomised trials, 1560 patients: death HR 2.83 (95% CI 1.22-6.57), locoregional relapse HR 2.78 (1.77-4.39) with cetuximab; late grade 3 or higher toxicity RR 0.63 (0.36-1.10), p=0.10.",
    C("35387752"),
    "Hu 2024, five trials, 1617 patients: OS HR 2.10 (1.39-3.15), PFS HR 1.79 (1.40-2.29), locoregional failure HR 2.22 (1.58-3.11), distant metastasis HR 1.66 (1.07-2.58); no difference in overall grade 3-4 toxicity (OR 0.86, 0.65-1.13).",
    C("38784388"),
    "Suton 2019, eight studies including non-randomised ones, 1665 patients: 2-year OS OR 0.45 and locoregional recurrence OR 0.35 in favour of cisplatin, both p&lt;0.0001. " + C("30887169"),
    "Network meta-analysis of 11 randomised trials: RT with 3-weekly cisplatin ranked highest for OS and PFS, with wide credible intervals. " + C("36261656"),
    "Conclusion of all four: cisplatin-based chemoradiotherapy remains the standard for patients who can have it.",
], read=[R("35387752"), R("38784388"), R("30887169"), R("36261656")], tags=[META, ABS])

# ============================================================== HPV+: dose reduction, randomised

HN005 = E("NRG-HN005 (USA/Canada; NCT03952585)", "60 Gy plus cisplatin, or 60 Gy plus nivolumab, vs 70 Gy plus cisplatin; p16+ oropharynx, 10 pack-years or fewer, T1-2 N1 or T3 N0-1 (8th edition)", [
    "Randomised phase II/III, non-inferiority; 384 randomised (136 / 116 / 132). Arm 1: 70 Gy in 6 weeks with cisplatin 100 mg/m2 x2. Arm 2: 60 Gy in 6 weeks with cisplatin x2. Arm 3: 60 Gy in 5 weeks with nivolumab 240 mg x6. Phase II endpoint PFS; an arm passed only if the upper confidence limit of the HR was below 2.4. Median follow-up 2.2 years.",
    "Yom SS, et al. Interim futility results of NRG-HN005, a randomized, phase II/III non-inferiority trial for non-smoking p16+ oropharyngeal cancer patients. ASTRO Annual Meeting 2024. Full publication not found up to December 2026.",
    ("Outcomes, 70 Gy + cisplatin / 60 Gy + cisplatin / 60 Gy + nivolumab:", [
        "2-year PFS 98.1% (95% CI 95.4-100) / 88.6% (82.4-94.7) / 90.3% (84.5-96.1).",
        "PFS HR vs 70 Gy: 7.42 (one-sided 90% upper limit 19.46) for 60 Gy + cisplatin and 5.55 (14.85) for 60 Gy + nivolumab. Non-inferiority not met; stopped for futility.",
        "2-year locoregional failure 0% / 6.5% (2.8-12.2) / 5.0% (1.8-10.6).",
        "2-year distant failure 1.9% / 4.1% / 2.9%.",
        "2-year OS 99.0% / 98.0% / 96.1%; HR vs 70 Gy 5.58 (95% CI 0.67-46.41) and 4.87 (0.57-41.74), few events.",
    ]),
    "Toxicity: worst grade 3 in 68 of 123 / 66 of 112 / 72 of 123 patients and worst grade 4 in 15 / 15 / 8. Quality-of-life and swallowing results are not posted.",
    "Status: the phase III part did not and will not open (registry). Investigators' conclusion: neither de-intensified regimen is suitable for routine use.",
], read=[CT("NCT03952585"), ("ASTRO 2024 briefing slides", "https://www.astro.org/getmedia/912b88e9-5aa8-44c1-bad1-1cf4e6811f44/ASTRO24-Monday-Briefing-Slides.pdf"), ("ASCO Post, April 2025", "https://ascopost.com/issues/april-25-2025/study-finds-standard-chemoradiation-therapy-superior-to-deintensification-approaches-for-hpv-related-oropharyngeal-cancer/")], tags=[RP2, "Registry results, no full paper"])

HN002 = E("NRG-HN002 (USA/Canada; NCT02254278)", "60 Gy in 6 weeks plus weekly cisplatin vs 60 Gy in 5 weeks alone; p16+ oropharynx, 10 pack-years or fewer, T1-2 N1-2b or T3 N0-2b (7th edition)", [
    "Randomised phase II, 306 eligible (157 vs 149). Each arm was tested against a historical 2-year PFS of 85%, plus a 1-year swallowing score (MDADI) of at least 60; there was no 70 Gy arm. Median follow-up 2.6 years.",
    C("33507809"),
    ("Outcomes (60 Gy + cisplatin vs 60 Gy alone):", [
        "2-year PFS 90.5% (p=0.04 vs 85%, passed) vs 87.6% (p=0.23, failed); between arms HR 0.67 (95% CI 0.36-1.24), p=0.20.",
        "2-year locoregional failure 3.3% (1.2-7.1) vs 9.5% (5.5-15.0), HR 0.39 (0.17-0.90), p=0.02.",
        "2-year OS 96.7% vs 97.3%.",
        "Grade 3-4 acute toxicity 79.6% vs 52.4%, p&lt;0.001; late 21.3% vs 18.1%, p=0.56. 1-year MDADI 85.3 vs 81.8.",
    ]),
    "12-14-week PET/CT: negative predictive value for 2-year locoregional control 94.5% (90% lower bound 90.6%). " + C("36215572"),
    "The cisplatin arm went on to phase II/III as NRG-HN005, where it did not match 70 Gy (above). No long-term HN002 report was found.",
], read=[PMC("PMC8078254"), CT("NCT02254278"), R("36215572", "PubMed abstract (PET)")], tags=[RP2])

PACCIS = E("PacCis (Germany; phase III; NCT01126216): p16+ oropharynx", "63.6 Gy with paclitaxel-cisplatin vs 70.6 Gy with fluorouracil-cisplatin, stage III-IVB head and neck", [
    "n=221, 2010-2015, median follow-up 3.7 years. All patients: 3-year disease-free survival 48.4% vs 58.2%, p=0.52; the reduced-dose arm was not superior.",
    C("32044419"),
    "p16+ oropharynx: 3-year disease-free survival 84.6% vs 83.9% (p=0.653) and OS 92.3% vs 83.5% (p=0.76). A small subgroup; the drugs also differed.",
], read=[R("32044419")], tags=[ABS])

DDRT = E("National Cancer Database (USA): reduced dose outside trials", "50-65.9 Gy vs 66 Gy or more, definitive RT, p16+ oropharynx", [
    "2018-2022, patients meeting the NRG-HN005 criteria, n=14 869; 1119 (7.5%) had a reduced dose. 3-year OS 82.1% vs 88.9%, p&lt;0.001; with chemotherapy 82.5% vs 89.8%, p&lt;0.001.",
    C("42769207"),
    "Two older and smaller analyses of the same database found no OS difference: 3-year OS 82.2% vs 79.3% (n=759, 2010-2014), and 5-year OS 80% vs 78% (617 HPV+ patients). In the second, a reduced dose in HPV- disease went with worse 5-year OS (23% vs 51%, p=0.001).",
    C("31005228"),
    C("31120601"),
], read=[R("42769207"), R("31005228"), R("31120601")], tags=[REG, ABS])

DEMETA = E("Meta-analyses of de-escalation as a whole", "de-intensified vs standard treatment, HPV+ oropharynx", [
    "Petrelli 2022, 55 prospective or retrospective studies, 38 929 patients: worse OS (HR 1.33, 95% CI 1.17-1.52), PFS (HR 2.11, 1.65-2.69), locoregional control (HR 2.51, 1.75-3.59) and distant control (HR 1.90, 1.25-2.90). In the definitive setting OS was worse with RT alone than with chemoradiotherapy (HR 1.42, 1.16-1.75). Adjuvant de-escalation after surgery: OS similar.",
    C("35238114"),
    "Umbrella review 2026 (search to December 2025): cetuximab substitution compromised outcome without a reliable cut in severe late toxicity; for reduced-dose RT it found no completed meta-analysis, only a registered protocol. " + C("42230323"),
    "Cochrane review 2014: no completed randomised trial to include at that time. " + C("24532092"),
], read=[R("35238114"), R("42230323"), R("24532092")], tags=[META, ABS])

# ============================================================== HPV+: reduced dose, single-arm / selected

UNC = E("University of North Carolina: 60 Gy with weekly cisplatin", "p16+ oropharynx, T0-3 N0-2c (7th edition), minimal smoking", [
    "First phase II trial (n=44; NCT01530997): 60 Gy and cisplatin 30 mg/m2 weekly, with planned biopsy and neck surgery. Pathological complete response 86%; 3-year local and regional control 100%, OS 95%. " + C("26581135") + " " + C("29579339"),
    "Second phase II trial (n=114): same regimen, no planned surgery, no chemotherapy for T0-2 N0-1. Median follow-up 31.8 months; 2-year PFS 86%, locoregional control 95%, OS 95%. No grade 3 or higher late event. " + C("31411949"),
    ("Long-term cohort 2014-2022, n=240 (207 treated on protocol), median follow-up 6.5 years:", [
        "5-year locoregional recurrence 3.4% (95% CI 1.1-5.8), distant recurrence 7.3% (3.9-10.7), PFS 86.5% (82.1-91.0), OS 92.4% (89.0-96.0).",
        "12 of 26 recurrences came after 2 years.",
        "RT alone in 33 patients with T0-2 N0-1: no locoregional recurrence, 5-year PFS 93.8%.",
    ]),
    C("42024417"),
], read=[R("26581135"), R("29579339"), R("31411949"), R("42024417")], tags=[SA2, ABS])

ROC30 = E("30 ROC (MSKCC, USA; NCT03323463): hypoxia-guided 30 Gy", "HPV+ oropharynx, T0-2 N1-2c; FMISO-PET before and 1-2 weeks into treatment", [
    "Phase II, 152 eligible. The primary tumour was resected first, the neck disease was not. No hypoxia: 30 Gy in 3 weeks with chemotherapy (n=128); persistent hypoxia: 70 Gy (n=24). Primary endpoint: 2-year locoregional control 95% with a 7% margin. Median follow-up 38.3 months.",
    C("38241600"),
    "2-year locoregional control 94.7% (95% CI 89.8-97.7), endpoint met. 30 Gy vs 70 Gy: 2-year PFS 94% vs 96%, OS 100% vs 96%, acute grade 3-4 toxicity 32% vs 58.3% (p=0.02). Late grade 3-4 events only after 70 Gy.",
    ("Pooled analysis of three consecutive prospective trials (Lee N, et al., ASTRO 2026), n=430: 323 had 30 Gy, 107 had 70 Gy; median follow-up 4.05 years:", [
        "5-year OS 97% in both groups; PFS 91% vs 89%, p=0.5; local failure 2.2% vs 1.9%, regional failure 6.2% vs 3.9%, p=0.4.",
        "Distant failure 7.5% with persistent hypoxia vs 1.3% without, p=0.004.",
        "Late dysphagia of any grade 7.8% vs 39.2%, late grade 2 xerostomia 2.2% vs 10.8%.",
    ]),
    "Not a randomised comparison. The phase III trial (NCT06563479: FMISO-guided dose vs 70 Gy for all; primary endpoint 2-year OS; 291 planned) was recruiting in December 2026.",
], read=[R("38241600"), ("ASTRO 2026 abstract (pooled analysis)", "https://amportal.astro.org/sessions/ss-03-22898/pooled-analysis-of-prospective-trials-of-fmiso-pet-guided-30gy-de-escalation-in-hpv-positive-112369"), CT("NCT06563479")], tags=[SA2, "Pooled data: congress report only"])

RESP = E("Dose chosen by response during chemoradiotherapy", "p16+ oropharynx, prospective non-randomised phase II trials", [
    "FDG-PET at fraction 10 (Michigan, multicentre; stage I-II, n=84; carboplatin-paclitaxel): 43% had a metabolic volume fall of at least 50% and stopped at 54 Gy, the others had 70 Gy. Median follow-up 37.8 months; 2-year locoregional recurrence 7.8% (90% CI 2.6-12.6) overall, primary endpoint met.",
    C("41385605"),
    "CT at week 4 (New York University; T1-3 N1, under 10 pack-years, n=39; weekly cisplatin): 26 with nodal shrinkage of 40% or more had 60 Gy, 13 had 70 Gy. Median follow-up 47.4 months; 2-year PFS 92.1% vs 92.3%; no death or distant failure. " + C("41101558"),
    "HPV ctDNA (ReACT, Boston; n=102): 89 had de-intensified treatment, including 29 intermediate-risk patients whose ctDNA cleared by more than 95% mid-treatment. 2-year PFS 93% (95% CI 87-99). " + C("42098120"),
], read=[R("41385605"), R("41101558"), R("42098120")], tags=[SA2, ABS])

RTALONE = E("Radiotherapy alone or shorter in HPV+ disease: prospective data", "no concurrent chemotherapy, or hypofractionation", [
    "Osaka (Japan), phase II, stage III-IV (7th edition; T4, N3 and T1N1 excluded), positive for p16 and HPV DNA, n=39; IMRT 70 Gy alone; 59% had smoked more than 10 pack-years. Median follow-up 51 months; 2-year PFS 94% (95% CI 81-99), OS 100%; no grade 3-4 late event.",
    C("33373656"),
    "HYHOPE (USA), phase I, T1-3 N0-2, n=24: 46.5 Gy in 15 fractions with weekly cisplatin and a limited elective neck. No dose-limiting toxicity, but 2-year locoregional recurrence 13.8% (95% CI 3.2-32) at 26.6 months. " + C("40383163"),
    "Elective neck volume reduction, EVADER (CCTG HN.10; NCT03822897), single-arm phase II, 70 Gy to gross disease, n=99: 2-year event-free survival 91.8% (95% CI 86.6-97.4), OS 94.7%, locoregional control 94.8%, out-of-field regional control 99% (registry results).",
    "The only randomised test of omitting chemotherapy in HPV+ disease that was found, at 60 Gy, is NRG-HN002 (above): more locoregional failure without cisplatin.",
], read=[R("33373656"), R("40383163"), CT("NCT03822897")], tags=[SA2, ABS])

RTCRT = E("Radiotherapy alone vs chemoradiotherapy in HPV+ disease: cohorts", "definitive treatment at full dose; no randomised trial in HPV+ disease alone", [
    "DAHANCA (n=1174) and Princess Margaret (n=701), 2007-2015, median follow-up 4.8 years: chemoradiotherapy vs RT alone, locoregional failure HR 0.56 (95% CI 0.39-0.82), distant metastasis HR 0.70 (0.50-1.00), death HR 0.39 (0.29-0.52).",
    C("34792199"),
    "Princess Margaret 2001-2009: distant control after RT alone matched chemoradiotherapy in N0-2a, and in N2b with under 10 pack-years, but was lower in N2c (73% vs 92%, p=0.02). " + C("23295795"),
    "Princess Margaret 2001-2008, stage IV with 10 pack-years or fewer: OS 86% after RT alone vs 88%, p=0.45. " + C("22410204"),
    "Ontario, population based (n=525): chemotherapy lowered distant metastases only in HPV+ patients with T4 and/or N3 disease. " + C("30719797"),
], read=[R("34792199"), R("23295795"), R("22410204"), R("30719797")], tags=[RETRO, ABS])

CISDOSE = E("Cisplatin dose and schedule in HPV+ oropharynx", "cumulative dose; weekly vs 3-weekly", [
    "Toronto and Milan, 404 HPV+ patients, median follow-up 4.3 years: 3-year OS 91% / 90% / 91% for under 200 / 200 / over 200 mg/m2 (p=0.30). A dose effect was seen in HPV- disease (52% / 60% / 72%, p=0.001).",
    C("27669504"),
    "Princess Margaret, 482 HPV+ patients, median follow-up 5.1 years: dose not related to survival overall; in stage III (8th edition), 200 vs under 200 mg/m2 cause-specific death HR 0.08 (95% CI 0.01-0.67), p=0.02. Pack-years lowered OS, not cause-specific survival. " + C("31330486"),
    "Weekly vs 3-weekly, Indian randomised trial in oropharynx cancer (n=60, HPV status not given): no difference in response or acute toxicity; OS at 2 and 5 years 55% and 41.6% vs 58% and 32.3%. " + C("31489293"),
    "NRG-HN009 (NCT05050162), weekly vs 3-weekly cisplatin, all sites: in the p16+ cohort weekly cisplatin did not lower toxicity in phase II, early disease control was similar, and phase III was not opened for p16+ patients (secondary reports; figures not read). See " + hn("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ".",
], read=[R("27669504"), R("31330486"), R("31489293"), PMC("PMC13295983", "BMJ Oncology review 2026 (NRG-HN009)"), ("ASTRO head and neck symposium 2026 news (NRG-HN009)", "https://www.astro.org/meetings-and-education/micro-sites/2026/head-and-neck-symposium/daily-news")], tags=[RETRO, ABS])

# ============================================================== immunotherapy

COMPARE5 = E("CompARE arm 5 (UK; NCT04116047; ISRCTN41478539; phase III)", "durvalumab before and after chemoradiotherapy vs chemoradiotherapy, intermediate- and high-risk oropharynx", [
    "Randomised, open-label, 34 centres, n=594 (288 vs 306). Durvalumab 1500 mg once, then 70 Gy in 35 fractions with cisplatin, then every 4 weeks for 6 months. Intermediate risk: HPV+ with T4, N3, or N2b-N3 and 10 pack-years or more; high risk: HPV-. Primary endpoint OS; median follow-up 37 months.",
    "Mehanna HM, et al. CompARE: a phase III randomised evaluation of neoadjuvant and adjuvant durvalumab combined with chemoradiotherapy in oropharyngeal cancer. ESMO Congress 2025. Protocol: " + C("38221636"),
    ("Outcomes (durvalumab vs control):", [
        "3-year OS 82% (95% CI 76-86) vs 84% (79-88), HR 0.97 (0.65-1.46), p=0.99.",
        "Intermediate risk: 84% vs 90%, HR 1.24 (0.75-2.03). High risk: 65% vs 52%, HR 0.60 (0.30-1.24), p=0.17.",
        "Event-free survival HR 1.00 (0.73-1.37), p=0.881; high-risk subgroup HR 0.52 (0.28-0.99). Subgroup findings are exploratory.",
    ]),
    "Grade 3 or higher dysphagia 56% vs 54%; toxicity otherwise similar.",
    "Other arms: induction chemotherapy (arm 2) closed in January 2017 and surgery (arm 4) in February 2019, no results found; dose escalation (arm 3), see Altered Fractionation above.",
], read=[("EMJ report of ESMO 2025", "https://www.emjreviews.com/oncology/abstract/esmo-2025-abstract-highlights-j130125/"), ("OncoDaily", "https://oncodaily.com/oncolibrary/compare-phase-iii-trial"), ("West Midlands Radiotherapy Network slides, Feb 2026 (event-free survival)", "https://westmidlandsradiotherapynetwork.nhs.uk/wp-content/uploads/2026/02/HN-ComPARE-Feb-2026.pdf"), PMC("PMC10788973", "PMC (protocol)")], tags=[CONG])

KEYCHAIN = E("KEYCHAIN (USA; NCT03383094)", "RT plus pembrolizumab vs RT plus cisplatin, unfavourable-risk p16+ head and neck cancer, mostly oropharynx", [
    "Randomised phase II, six centres, n=102 (50 vs 52), RT 70 Gy; pembrolizumab from 2 weeks before RT, up to 20 cycles; cisplatin 100 mg/m2 3-weekly. Primary endpoint PFS, one-sided alpha 0.15. Median follow-up 26.5 months.",
    "Phase II randomized trial of radiotherapy with pembrolizumab vs. cisplatin for unfavorable-risk p16+ head and neck squamous cell carcinoma (KEYCHAIN). ASCO Annual Meeting 2026, abstract 6016. J Clin Oncol 2026;44(16 suppl).",
    "2-year PFS 84% vs 70%, HR 0.57 (95% CI 0.25-1.31), one-sided p=0.09: positive only at the trial's liberal alpha. 2-year OS 98% vs 85%, HR 0.33 (0.09-1.28).",
    "Grade 3 or higher treatment-related events 36% vs 46%.",
    "The figures come from a secondary report of the abstract; two German reviews of ASCO 2026 confirm a positive primary endpoint. " + C("42961470"),
], read=[("Sagely Health summary of the ASCO 2026 abstract", "https://www.sagelyhealth.com/cancer-trials/pembrolizumab-pd-1-definitive-rt-improves-2-year-pfs"), R("42961470", "PubMed abstract (HNO review)"), CT("NCT03383094")], tags=[RP2, CONG])

HN9 = E("CCTG HN.9 (Canada; EORTC 1740; NCT03410615)", "RT plus durvalumab then adjuvant durvalumab vs RT plus cisplatin, intermediate-risk HPV+ oropharynx", [
    "Randomised phase II, 129 enrolled, 70 Gy in 35 fractions; primary endpoint 3-year event-free survival. The durvalumab-tremelimumab arm was closed by an amendment.",
    "Final analysis at the ASCO Annual Meeting 2026, abstract 6017. J Clin Oncol 2026;44(16 suppl).",
    "The durvalumab regimen did not improve event-free survival; quality of life, including swallowing, was similar and there was no new safety signal. The figures could not be read.",
], read=[("CCTG news", "https://www.ctg.queensu.ca/cctg_news/hn9-final-analysis-shows-new-immunotherapy-treatment-did-not-improve-event-free-survival"), R("42955318", "PubMed abstract (HNO review)"), CT("NCT03410615")], tags=[RP2, CONG])

IBOOST = E("IMMUNEBOOST-HPV (France)", "two infusions of nivolumab then chemoradiotherapy vs chemoradiotherapy, high-risk HPV+ oropharynx", [
    "Randomised phase II (2:1), 2019-2021, 61 analysed (41 vs 20); T4 and/or N2-3, or more than 10 pack-years; 70 Gy with cisplatin. Primary endpoint: full treatment in due time. Median follow-up 37.5 months.",
    C("41570275"),
    "Feasibility endpoint not met: 4 of 41 patients received less than 200 mg/m2 cisplatin after nivolumab. Grade 4-5 acute events only in the nivolumab arm (7 patients).",
    "2-year relapse 7.3% (95% CI 1.9-18.0) vs 15.0% (3.6-34.0), exploratory.",
], read=[R("41570275")], tags=[RP2, ABS])

IOPHASE3 = E("Phase III trials of immunotherapy with chemoradiotherapy, all sites", "HPV+ oropharynx included as a stratum", [
    "KEYNOTE-412 (pembrolizumab, n=804, stratified by site and p16) and JAVELIN Head and Neck 100 (avelumab, n=697, stratified by HPV): neither met its primary endpoint (event-free survival HR 0.83, 95% CI 0.68-1.03; PFS HR 1.21, 0.93-1.57). The HPV+ subgroup figures were not read.",
    C("38561010"),
    C("33794205"),
    "Details: " + hn("Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ".",
], read=[R("38561010"), R("33794205")], tags=[ABS])

# ============================================================== chemoRT in the pre-HPV era

GORTEC94 = E("GORTEC 94-01 (France; Calais, Denis)", "RT alone vs RT plus carboplatin-fluorouracil, stage III-IV oropharynx", [
    "Phase III, n=226; 70 Gy in 35 fractions in both arms; carboplatin 70 mg/m2/day and fluorouracil 600 mg/m2/day for 4 days, three cycles.",
    C("10601378"),
    ("Outcomes (chemoradiotherapy vs RT alone):", [
        "3-year OS 51% vs 31% (p=0.02), disease-free survival 42% vs 20% (p=0.04), locoregional control 66% vs 42%.",
        "5-year OS 22% vs 16% (log-rank p=0.05), specific disease-free survival 27% vs 15% (p=0.01), locoregional control 48% vs 25% (p=0.002).",
    ]),
    "Grade 3-4 mucositis 71% vs 39%. At 5 years one or more grade 3-4 late complications in 56% vs 30% (not significant); with three scales combined 82% vs 47% (p=0.02), a difference confined to the teeth.",
    C("14657228") + " " + C("12504040"),
], read=[R("10601378"), R("14657228"), R("12504040")], tags=[ABS])

ORO93 = E("ORO 93-01 (Italy; Olmi, Fallai)", "conventional RT vs split-course accelerated hyperfractionation vs conventional RT plus carboplatin-fluorouracil, stage III-IV oropharynx", [
    "Phase III, 1993-1998, n=192. A: 66-70 Gy in 33-35 fractions; B: 64-67.2 Gy, 1.6 Gy twice a day with a 2-week gap; C: arm A plus three cycles of chemotherapy.",
    C("12504039"),
    ("Outcomes (A / B / C):", [
        "2-year OS 40% / 37% / 51% (p=0.129); 2-year disease-free survival 23% / 20% / 42% (p=0.022).",
        "5-year OS 21% / 21% / 40% (p=0.39); relapse-free survival 15% / 17% / 36%; locoregional control 21% / 18% / 48% (p=0.07; C vs A+B p=0.02).",
        "Grade 3 or higher acute mucositis 14.7% / 40.3% / 44%.",
    ]),
    "Conclusion: chemoradiotherapy improved disease-free survival at 2 years; the OS difference did not reach significance.",
    C("16683383"),
], read=[R("12504039"), R("16683383")], tags=[ABS])

SHARMA = E("AIIMS (India; Sharma)", "RT alone vs RT plus weekly cisplatin, stage II-IV oropharynx and nasopharynx", [
    "Randomised phase II, 2003-2005, n=153; 70 Gy in 35 fractions with or without cisplatin 40 mg/m2 x7.",
    C("20427350"),
    "3-year OS 62% with vs 42% without cisplatin, p=0.02; complete response 80.5% vs 67.1%, p=0.04; grade 3-4 toxicity 40% vs 16%, p=0.01; treatment interruptions 28.9% vs 9.3%.",
], read=[R("20427350")], tags=[RP2, ABS])

GERMAN = E("German trials of accelerated RT with or without chemotherapy: oropharynx", "benefit confined to, or clearest in, the oropharynx", [
    "Cologne multicentre trial (oropharynx 178, hypopharynx 62 of 240 analysed): 69.9 Gy in 38 days with or without carboplatin-fluorouracil. Oropharynx, 1-year survival with local control 60% vs 40%, p=0.01; none in the hypopharynx. Median follow-up 57 months: OS median 23 vs 16 months, p=0.016, again not in the hypopharynx.",
    C("11483325") + " " + C("16464538"),
    "ARO 95-06 (n=384, 59.4% oropharynx): 70.6 Gy plus fluorouracil-mitomycin vs 77.6 Gy alone. 10-year locoregional control 38% vs 26%, p=0.002; OS 10% vs 9%, p=0.049. The locoregional gain appeared limited to the oropharynx (p=0.003; other sites p=0.264).",
    C("25670541"),
], read=[R("11483325"), R("16464538"), R("25670541")], tags=[ABS])

OLDCRT = E("Other randomised oropharynx data on drugs with RT", "pre-HPV era and HPV-negative disease", [
    "EORTC, bleomycin (1973 onward; oropharynx T2-4, n=199): 6-year survival 24% vs 22%; mucositis and epidermitis 72% vs 21%. " + C("2451135"),
    "Ljubljana (Slovenia), mitomycin-bleomycin, inoperable disease; 41 of 64 patients had oropharynx cancer: disease-free survival 48% vs 10% (p=0.001), OS 38% vs 10% (p=0.019); closed early for benefit. " + C("9719123"),
    "Tata Memorial (India), nimotuzumab added to weekly cisplatin-RT, HPV-negative oropharynx subgroup of a phase III trial (n=187): 2-year OS 57.6% vs 39.0%, HR 0.63 (95% CI 0.43-0.92), p=0.018; 2-year PFS 57.2% vs 31.5%. " + C("32064043"),
    "Spain, 12 weeks of maintenance cetuximab after cetuximab-RT, randomised phase II, oropharynx (n=91): 1-year locoregional control 59% vs 47%, no longer different after 2 years. " + C("23041591"),
    "Mangalore (India), sanazole as hypoxic sensitiser, randomised double-blind phase II, oropharynx (n=46): complete response 15 vs 5 of 23. " + C("17192685"),
    "University of Wisconsin (from 1961), fluorouracil with RT, 136 oral cavity and oropharynx patients: the survival gain was significant only in the oral cavity. " + C("175693"),
], read=[R("2451135", "PubMed (EORTC)"), R("9719123", "PubMed (Ljubljana)"), R("32064043", "PubMed (nimotuzumab)"), R("23041591", "PubMed (cetuximab)"), R("17192685", "PubMed (sanazole)"), R("175693", "PubMed (Wisconsin)")], tags=[ABS])

# ============================================================== base of tongue headings

RTOGBOT = E("RTOG base of tongue trial (USA; Marcial)", "split-course vs continuous RT", [
    "Randomised, n=141: 30 Gy in 10 fractions, 3-week rest, 30 Gy in 10 fractions vs 66 Gy in 30-33 fractions over 7-8 weeks. Primary control, nodal control and OS were comparable (no figures in the abstract).",
    C("6343309"),
    "The companion tonsil trial, RTOG 71-01, is under Altered Fractionation above.",
], read=[R("6343309")], tags=[ABS])

GARDEN16 = E("MD Anderson 1985-2012 (Garden 2016)", "RT with or without systemic therapy; stage III-IVA limited to T1-3 N1-2b or T3 N0 (7th edition), 10 pack-years or fewer", [
    "Retrospective, n=857 oropharynx cancers, 51% with systemic therapy; median survival 80 months.",
    C("27019396"),
    "RT without systemic therapy (n=324): PFS 90% at 2 years and 85% at 5 years; 5-year PFS 90% for T1, 83% for T2 and 70% for T3 (77% for T3 with systemic therapy, p=0.07).",
    "This updates the group's 2004 series below for patients with the HPV-type presentation.",
], read=[R("27019396")], tags=[RETRO, ABS])

# ============================================================== induction-based de-escalation

QB = E("Quarterback trials (Mount Sinai, USA; NCT01706939)", "56 Gy vs 70 Gy with weekly carboplatin after induction TPF, HPV+ oropharynx, 20 pack-years or fewer", [
    "Quarterback 1: phase III design, stopped small; 20 responders to three cycles of TPF randomised 2:1 (12 to 56 Gy, 8 to 70 Gy). 14 had T4, N2c or N3 disease. Median follow-up 56 months. 3-year PFS 83.3% vs 87.5%, log-rank p=0.85; far too small to show equivalence.",
    C("31345387"),
    "Quarterback 1 and 2 combined (47 patients given 56 Gy), median follow-up 88.5 months: 5-year PFS 84.6%, locoregional relapse-free survival 86.6%, OS 89.1%. 7 of 8 failures were in patients with extracapsular extension. A corrigendum was published in September 2026 (content not read).",
    C("41564691"),
], read=[R("31345387"), R("41564691")], tags=["Very small phase III", ABS])

E1308 = E("ECOG 1308 (USA)", "54 Gy plus cetuximab after complete response to induction cisplatin-paclitaxel-cetuximab, HPV+ stage III-IV", [
    "Phase II, 80 evaluable; 56 (70%) had a primary-site complete response and 51 received 54 Gy (others 69.3 Gy). Median follow-up 35.4 months.",
    C("28029303"),
    "54 Gy group: 2-year PFS 80%, OS 94%. In those with under T4, under N2c and 10 pack-years or fewer (n=27): 96% and 96%.",
    "At 12 months, with 54 Gy or less vs more: difficulty swallowing solids 40% vs 89% (p=0.011), impaired nutrition 10% vs 44% (p=0.025). A 2026 report found fewer late symptoms with 54 Gy for solids, liquids, voice, dry mouth and neck-shoulder movement. " + C("42820118"),
], read=[R("28029303"), R("42820118", "PubMed abstract (2026)")], tags=[SA2, ABS])

OPTIMA = E("OPTIMA and OPTIMA II (University of Chicago, USA; NCT02258659, NCT03107182)", "RT dose, volume and chemotherapy chosen by risk and response to induction", [
    "OPTIMA, phase II, n=62: carboplatin and nab-paclitaxel x3, then 50 Gy alone, 45 Gy with chemotherapy, or 75 Gy with chemotherapy. Median follow-up 29 months; 2-year PFS 95% in low-risk and 94% in high-risk patients. Grade 3 or higher mucositis 30% / 63% / 91%. " + C("30481287"),
    "Expanded cohort (n=90; 83% de-escalated), median follow-up 4.2 years: 5-year OS 90%, PFS 90%, locoregional control 96%. " + C("34662771"),
    "OPTIMA II, phase II, n=73: nivolumab added to induction. Deep response in 70.8% (95% CI 59-81), then RT or robotic surgery alone (n=28), 45-50 Gy with chemotherapy (n=34) or 70-75 Gy (n=10). 2-year PFS 90.0% (80-95), OS 91.4% (82-96). " + C("38842838"),
], read=[R("30481287"), R("34662771"), R("38842838")], tags=[SA2, ABS])

CHEN = E("University of California (Chen; NCT02048020, NCT01716195)", "54 or 60 Gy with weekly paclitaxel after induction carboplatin-paclitaxel, HPV+ stage III-IV", [
    "Phase II, two hospitals, 2012-2015, n=44: 24 responders had 54 Gy, 20 others 60 Gy. Median follow-up 30 months; 2-year PFS 92% (95% CI 77-97); three locoregional and one distant recurrence. No feeding tube after 6 months.",
    C("28434660"),
], read=[R("28434660")], tags=[SA2, ABS])

ICHOICE = E("IChoice-01 (Shanghai, China)", "60 Gy alone after a major response to induction docetaxel-cisplatin, p16+", [
    "Phase II, 2019-2021, n=48: two cycles, then 60 Gy without chemotherapy after at least 50% shrinkage of primary and nodes (n=26), otherwise 70 Gy with cisplatin to the sites without a major response (n=22). Median follow-up 29.7 months.",
    C("37574169"),
    "2-year PFS 85.4% and OS 93.6% overall; 100% and 100% in the 60 Gy group. Grade 3-4 mucositis 23.1% vs 61.9%, p=0.022.",
], read=[R("37574169")], tags=[SA2, ABS])

NACS = E("Induction instead of radiotherapy: TPF then transoral surgery (Japan)", "resectable HPV+ oropharynx", [
    "Phase II, multicentre, n=32: three cycles of TPF, then surgery (transoral in 30). Pathological complete response 65.6%; the authors report that the primary endpoint was not met. 91% had no postoperative RT; no survival figures in the abstract.",
    C("42701122"),
    "Induction before surgery and other surgical de-escalation are covered in the surgery sections of this page.",
], read=[R("42701122")], tags=[SA2, ABS])

BOXES = [
    (O, S("after:Risk_Factors", "Tobacco dose and p16 (updated December 2026)", [SMOKE, MARCHHPV])),
    (O, S("after:HPV_infection_as_a_risk_factor", "HPV status and outcome after (chemo)radiotherapy", [RT0129, RT0129L, RT0522, TROG0202, TAX324, DAH, HPVMETA, PROGR, SURR],
          intro="HPV status is a strong prognostic factor in every trial below; none shows that it predicts which radiotherapy schedule is best.")),
    (O, S("after:HPV_and_EGFR_Interaction", "EGFR inhibition and HPV", [IMCL, ARTPOOL, EGFRDK, CD103],
          intro="Randomised comparisons of cetuximab with cisplatin are under Radiation + Concurrent Chemo Options below.")),
    (O, S("after:Early_Stage", "Early-stage disease: radiotherapy", [TMHBT, PODDAR, JCOG1208, NCDBN0])),
    (O, S("after:Induction_Chemo-RT_vs._Primary_RT_alone", "Induction chemotherapy before local treatment: randomised trials with oropharynx data", [GETTEC, GUPTA, OLDIND, CHEMOMETA])),
    (O, S("after:Altered_Fractionation", "Fractionation and dose in oropharyngeal cancer", [EORTC22791, PINTO, RISHI, DAHP16, ARTSCAN, COCHRT, ESCAL])),
    (O, S("after:Radiation_+_Concurrent_Chemo_Options", "HPV-positive disease: cetuximab instead of cisplatin", [R1016, DEESC, TROG1201, ART3, CETMETA],
          intro="Four randomised trials (RTOG 1016, De-ESCALaTE, TROG 12.01, ARTSCAN III) agree: tumour control is worse with cetuximab, without a clear gain in overall severe toxicity.")),
    (O, S("after:Radiation_+_Concurrent_Chemo_Options", "HPV-positive disease: lower radiotherapy dose or no chemotherapy, randomised and pooled data", [HN005, HN002, PACCIS, DDRT, DEMETA],
          intro="No completed randomised trial has shown that a reduced definitive dose is as good as 70 Gy with cisplatin. The one direct comparison, NRG-HN005, stopped for futility.")),
    (O, S("after:Radiation_+_Concurrent_Chemo_Options", "HPV-positive disease: reduced treatment in single-arm trials and cohorts", [UNC, ROC30, RESP, RTALONE, RTCRT, CISDOSE],
          intro="Good results in selected patients, without a randomised control arm. NRG-HN002 also looked good against a historical control before NRG-HN005 compared the same dose with 70 Gy.")),
    (O, S("after:Radiation_+_Concurrent_Chemo_Options", "Immunotherapy with radiotherapy in oropharyngeal cancer", [COMPARE5, KEYCHAIN, HN9, IBOOST, IOPHASE3])),
    (O, S("after:Radiation_+_Concurrent_Chemo_Options", "Chemoradiotherapy vs radiotherapy: oropharynx trials of the pre-HPV era", [GORTEC94, ORO93, SHARMA, GERMAN, OLDCRT],
          intro="HPV status was not known in most of these trials.")),
    (O, S("after:Definitive_RT", "Base of tongue: randomised fractionation trial", [RTOGBOT])),
    (O, S("after:Concurrent_Chemotherapy", "Small primaries with nodal disease: later series", [GARDEN16])),
    (O, S("after:Neoadjuvant_Chemo", "HPV-positive disease: induction chemotherapy to select a lower dose", [QB, E1308, OPTIMA, CHEN, ICHOICE, NACS],
          intro="Apart from the 20 patients randomised in Quarterback 1, these are single-arm trials. Neoadjuvant immunotherapy with surgery: " + hn("Neoadjuvant_Chemo", "Neoadjuvant Chemo") + ".")),
]

NAMES = {O: ["RTOG 0129 (risk groups)", "RTOG 9003/0129 tobacco", "MARCH-HPV", "RTOG 0522", "TROG 02.02", "TAX 324", "IMCL-9815 p16", "ARTSCAN pooled", "RTOG 1016", "De-ESCALaTE", "TROG 12.01",
             "ARTSCAN III", "NRG-HN005", "NRG-HN002", "PacCis", "30 ROC", "UNC 60 Gy", "ReACT", "EVADER", "CompARE", "KEYCHAIN", "CCTG HN.9", "IMMUNEBOOST-HPV", "Quarterback", "ECOG 1308",
             "OPTIMA I/II", "IChoice-01", "GORTEC 94-01", "ORO 93-01", "EORTC 22791", "GETTEC", "Tata brachytherapy boost", "JCOG1208"]}

UNREADABLE = [
    "CCTG HN.9 final analysis (ASCO 2026, abstract 6017): ascopubs.org did not open; CCTG news and a German review give the direction only, so no figures are reported.",
    "KEYCHAIN (ASCO 2026, abstract 6016): ascopubs.org did not open; figures taken from a secondary summary (Sagely Health), direction confirmed in two HNO reviews.",
    "30 ROC long-term (ASCO 2026, abstract 103): ascopubs.org did not open; the ASTRO 2026 pooled abstract was used instead.",
    "NRG-HN005 abstract in the Red Journal (2024;120): page refused; the posted registry results and ASTRO slides were used. No full paper exists in PubMed.",
    "NRG-HN009 p16+ cohort (head and neck symposium 2026): abstract book refused; only secondary statements read.",
    "HPV-positive subgroup figures of KEYNOTE-412 and JAVELIN Head and Neck 100: not in the abstracts; full texts not open.",
    "GORTEC 99-02: no separate oropharynx result in the abstract; full text not open, so it is not listed as oropharynx evidence.",
    "DAHANCA 19 (zalutumumab, phase III): only substudies found, no main efficacy publication.",
    "Quarterback erratum (Oral Oncol 2026;180:108053): content not read.",
]

NO_RESULTS = [
    "NCT06563479 (MSKCC phase III, FMISO-guided 30 Gy vs 70 Gy): recruiting, 291 planned, primary completion August 2027; ClinicalTrials.gov, Dec 2026",
    "NCT03215719 (NYU, adaptive de-escalation): recruiting, n=120; primary completion December 2028",
    "NCT05268614 (risk-adapted de-intensification): recruiting, n=250; primary completion June 2029",
    "NCT05541016 (DART 2.0, ctHPV-DNA-informed adjuvant and definitive RT): recruiting, n=455; primary completion September 2029",
    "NCT05600842 (de-escalated RT for HPV+ oropharynx): recruiting, n=62; primary completion November 2028",
    "NCT03952585 (NRG-HN005): phase III part did not open; quality-of-life and swallowing results not posted; no full publication",
    "NCT04116047 (CompARE): arms 2 (induction) and 4 (surgery) closed in 2017 and 2019, no results found",
    "NCT04867330 (toripalimab-based induction then de-escalation, China): status unknown, n=46",
]

ERRORS = [
    "Head_&_Neck/Oropharynx, HPV infection as a risk factor, RTOG 0129 2010 entry: gives 317 of 433 with HPV status, HPV positive 83% and median follow-up 4.4 years. The paper reports 323 of 433, 63.8% HPV positive (206 patients) and 4.8 years; 82.4% is the 3-year OS of HPV-positive patients. https://pmc.ncbi.nlm.nih.gov/articles/PMC2943767/",
    "Head_&_Neck/Oropharynx, De-ESCALaTE entry: headed '5 years' and gives 'LR 16% vs 6%'. The paper reports 2-year results, and these figures are recurrence of any type. https://pubmed.ncbi.nlm.nih.gov/30449623/",
    "Head_&_Neck/Oropharynx, RTOG 73-03 entry: headed '10-years; 1999' but the cited paper (PMID 1993628) is from 1991, as its own citation says.",
]
