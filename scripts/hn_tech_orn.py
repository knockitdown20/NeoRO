"""Osteoradionecrosis of the jaw (Toxicity/Osteoradionecrosis) and carotid artery toxicity (Toxicity/Carotid_artery) after head and neck
radiotherapy: incidence, dose, dental care, hyperbaric oxygen, PENTOCLO, surgery; stroke, stenosis, blowout, carotid sparing, screening.
Read 26 December 2026. Audit notes: /home/claude/work/notes/hn_tech_orn.md. Citations in CIT are copied from the PubMed records."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF

ORN = "Toxicity/Osteoradionecrosis"
CAR = "Toxicity/Carotid_artery"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
SYST = "Systematic review"
PROSP = "Prospective cohort"
COH = "Retrospective cohort"
NTCP = "NTCP model"
GRP = "Head_&_Neck/Protons"

# pmid: (citation, first author, year, doi, title)
CIT = {
    3897335: ('Marx RE, Johnson RP, Kline SN. J Am Dent Assoc 1985;111(1):49-54', 'Marx', 1985, '10.14219/jada.archive.1985.0074', 'Prevention of osteoradionecrosis: a randomized prospective clinical trial of hyperbaric oxygen versus penicillin.'),
    11773180: ('Dorresteijn LD, Kappelle AC, Boogerd W, et al. J Clin Oncol 2002;20(1):282-8', 'Dorresteijn', 2002, '10.1200/JCO.2002.20.1.282', 'Increased risk of ischemic stroke after radiotherapy on the neck in patients younger than 60 years.'),
    12368635: ('Haynes JC, Machtay M, Weber RS, et al. Laryngoscope 2002;112(10):1883-7', 'Haynes', 2002, '10.1097/00005537-200210000-00034', 'Relative risk of stroke in head and neck carcinoma patients treated with external cervical irradiation.'),
    15520052: ('Annane D, Depondt J, Aubert P, et al. J Clin Oncol 2004;22(24):4893-900', 'Annane', 2004, '10.1200/JCO.2004.09.006', 'Hyperbaric oxygen therapy for radionecrosis of the jaw: a randomized, placebo-controlled, double-blind trial from the ORN96 study group.'),
    15641107: ('Delanian S, Depondt J, Lefaix JL. Head Neck 2005;27(2):114-23', 'Delanian', 2005, '10.1002/hed.20121', 'Major healing of refractory mandible osteoradionecrosis after treatment combining pentoxifylline and tocopherol: a phase II trial.'),
    16996783: ('Schoen PJ, Raghoebar GM, Bouma J, et al. Oral Oncol 2007;43(4):379-88', 'Schoen', 2007, '10.1016/j.oraloncology.2006.04.009', 'Rehabilitation of oral function in head and neck cancer patients after radiotherapy with implant-retained dentures: effects of hyperbaric oxygen therapy.'),
    18725647: ('Smith GL, Smith BD, Buchholz TA, et al. J Clin Oncol 2008;26(31):5119-25', 'Smith', 2008, '10.1200/JCO.2008.16.6546', 'Cerebrovascular disease risk in older head and neck cancer patients after radiotherapy.'),
    19171403: ('Scott AS, Parr LA, Johnstone PA. Radiother Oncol 2009;90(2):163-5', 'Scott', 2009, '10.1016/j.radonc.2008.12.019', 'Risk of cerebrovascular events after neck and supraclavicular radiotherapy: a systematic review.'),
    19942356: ('Chera BS, Amdur RJ, Morris CG, et al. Int J Radiat Oncol Biol Phys 2010;77(5):1380-5', 'Chera', 2010, '10.1016/j.ijrobp.2009.07.1687', 'Carotid-sparing intensity-modulated radiotherapy for early-stage squamous cell carcinoma of the true vocal cord.'),
    20638190: ('Delanian S, Chatel C, Porcher R, et al. Int J Radiat Oncol Biol Phys 2011;80(3):832-9', 'Delanian', 2011, '10.1016/j.ijrobp.2010.03.029', 'Complete restoration of refractory mandibular osteoradionecrosis by prolonged treatment with a pentoxifylline-tocopherol-clodronate combination (PENTOCLO): a phase II trial.'),
    21115324: ('Nabil S, Samman N. Int J Oral Maxillofac Surg 2011;40(3):229-43', 'Nabil', 2011, '10.1016/j.ijom.2010.10.005', 'Incidence and prevention of osteoradionecrosis after dental extraction in irradiated patients: a systematic review.'),
    21549520: ('McDonald MW, Moore MG, Johnstone PA. Int J Radiat Oncol Biol Phys 2012;82(3):1083-9', 'McDonald', 2012, '10.1016/j.ijrobp.2010.08.029', 'Risk of carotid blowout after reirradiation of the head and neck: a systematic review.'),
    21782389: ('Batstone MD, Cosson J, Marquart L, et al. Int J Oral Maxillofac Surg 2012;41(1):2-4', 'Batstone', 2012, '10.1016/j.ijom.2011.06.018', 'Platelet rich plasma for the prevention of osteoradionecrosis. A double blinded randomized cross over controlled trial.'),
    21915128: ('Chu CN, Chen SW, Bai LY, et al. Br J Cancer 2011;105(9):1419-23', 'Chu', 2011, '10.1038/bjc.2011.361', 'Increase in stroke risk in patients with head and neck cancer: a retrospective cohort study.'),
    22207504: ('Fokkema M, den Hartog AG, Bots ML, et al. Stroke 2012;43(3):793-801', 'Fokkema', 2012, '10.1161/STROKEAHA.111.633743', 'Stenting versus surgery in patients with carotid stenosis after previous cervical radiation therapy: systematic review and meta-analysis.'),
    22795804: ('Tsai CJ, Hofstede TM, Sturgis EM, et al. Int J Radiat Oncol Biol Phys 2013;85(2):415-20', 'Tsai', 2013, '10.1016/j.ijrobp.2012.05.032', 'Osteoradionecrosis and radiation dose to the mandible in patients with oropharyngeal cancer.'),
    22819749: ('Kasivisvanathan V, Thapar A, Davies KJ, et al. J Vasc Surg 2012;56(4):1143-52.e2', 'Kasivisvanathan', 2012, '10.1016/j.jvs.2012.04.044', 'Periprocedural outcomes after surgical revascularization and stenting for postradiotherapy carotid stenosis.'),
    23595858: ('Swisher-McClure S, Mitra N, Lin A, et al. Head Neck 2014;36(5):611-6', 'Swisher-McClure', 2014, '10.1002/hed.23342', 'Risk of fatal cerebrovascular accidents after external beam radiation therapy for early-stage glottic laryngeal cancer.'),
    23742098: ('Claudy MP, Miguens SA, Celeste RK, et al. Clin Implant Dent Relat Res 2015;17(2):402-11', 'Claudy', 2015, '10.1111/cid.12096', 'Time interval after radiotherapy and dental implant failure: systematic review of observational studies and meta-analysis.'),
    23751378: ('Yamazaki H, Ogita M, Kodani N, et al. Radiother Oncol 2013;107(3):305-9', 'Yamazaki', 2013, '10.1016/j.radonc.2013.05.005', 'Frequency, outcome and prognostic factors of carotid blowout syndrome after hypofractionated re-irradiation of head and neck cancer using CyberKnife: a multi-institutional study.'),
    23906930: ('Hong JC, Kruser TJ, Gondi V, et al. Int J Radiat Oncol Biol Phys 2013;87(2):290-6', 'Hong', 2013, '10.1016/j.ijrobp.2013.06.009', 'Risk of cerebrovascular events in elderly patients after radiation therapy versus surgery for early-stage glottic cancer.'),
    24044796: ('Gujral DM, Chahal N, Senior R, et al. Radiother Oncol 2014;110(1):31-8', 'Gujral', 2014, '10.1016/j.radonc.2013.08.009', 'Radiation-induced carotid artery atherosclerosis.'),
    24085641: ('Esposito M, Worthington HV. Cochrane Database Syst Rev 2013;2013(9):CD003603', 'Esposito', 2013, '10.1002/14651858.CD003603.pub3', 'Interventions for replacing missing teeth: hyperbaric oxygen therapy for irradiated patients who require dental implants.'),
    24139288: ('Yazici G, Sanlı TY, Cengiz M, et al. Radiat Oncol 2013;8:242', 'Yazici', 2013, '10.1186/1748-717X-8-242', 'A simple strategy to decrease fatal carotid blowout syndrome after stereotactic body reirradiaton for recurrent head and neck cancers.'),
    24604752: ('Chen KC, Yen TT, Hsieh YL, et al. Head Neck 2015;37(6):794-9', 'Chen', 2015, '10.1002/hed.23671', 'Postirradiated carotid blowout syndrome in patients with nasopharyngeal carcinoma: a case-control study.'),
    24628251: ('Garcez K, Lim CC, Whitehurst P, et al. Br J Radiol 2014;87(1038):20130754', 'Garcez', 2014, '10.1259/bjr.20130754', 'Carotid dosimetry for T1 glottic cancer radiotherapy.'),
    25329500: ('Bashar K, Healy D, Clarke-Moloney M, et al. PLoS One 2014;9(10):e110389', 'Bashar', 2014, '10.1371/journal.pone.0110389', 'Effects of neck radiation therapy on extra-cranial carotid arteries atherosclerosis disease prevalence: systematic review and a meta-analysis.'),
    25466374: ('Wilbers J, Dorresteijn LD, Haast R, et al. Radiother Oncol 2014;113(3):359-63', 'Wilbers', 2014, '10.1016/j.radonc.2014.10.012', 'Progression of carotid intima media thickness after radiotherapy: a long-term prospective cohort study.'),
    25827266: ('Yamazaki H, Ogita M, Himei K, et al. Radiother Oncol 2015;115(1):67-71', 'Yamazaki', 2015, '10.1016/j.radonc.2015.02.021', 'Carotid blowout syndrome in pharyngeal cancer patients treated by hypofractionated stereotactic re-irradiation using CyberKnife: A multi-institutional matched-cohort analysis.'),
    25958831: ('Zumsteg ZS, Riaz N, Jaffery S, et al. Oral Oncol 2015;51(7):716-23', 'Zumsteg', 2015, '10.1016/j.oraloncology.2015.02.003', 'Carotid sparing intensity-modulated radiation therapy achieves comparable locoregional control to conventional radiotherapy in T1-2N0 laryngeal carcinoma.'),
    27086489: ('Kuo TJ, Leung CM, Chang HS, et al. Oral Oncol 2016;56:71-7', 'Kuo', 2016, '10.1016/j.oraloncology.2016.03.005', 'Jaw osteoradionecrosis and dental extraction after head and neck radiotherapy: A nationwide population-based retrospective study in Taiwan.'),
    27123955: ('Bennett MH, Feldmeier J, Hampson NB, et al. Cochrane Database Syst Rev 2016;4(4):CD005005', 'Bennett', 2016, '10.1002/14651858.CD005005.pub4', 'Hyperbaric oxygen therapy for late radiation tissue injury.'),
    27240700: ('Maesschalck T, Dulguerov N, Caparrotti F, et al. Head Neck 2016;38(11):1695-1702', 'Maesschalck', 2016, '10.1002/hed.24505', 'Comparison of the incidence of osteoradionecrosis with conventional radiotherapy and intensity-modulated radiotherapy.'),
    27681754: ('Arthurs E, Hanna TP, Zaza K, et al. Int J Radiat Oncol Biol Phys 2016;96(3):589-96', 'Arthurs', 2016, '10.1016/j.ijrobp.2016.07.007', 'Stroke After Radiation Therapy for Head and Neck Cancer: What Is the Risk?'),
    28236928: ('Bond KM, Brinjikji W, Murad MH, et al. J Vasc Surg 2017;65(3):883-888', 'Bond', 2017, '10.1016/j.jvs.2016.11.024', 'Endovascular treatment of carotid blowout syndrome.'),
    28549794: ('Zhang W, Zhang X, Yang P, et al. Radiother Oncol 2017;123(3):401-405', 'Zhang', 2017, '10.1016/j.radonc.2017.05.006', 'Intensity-modulated proton therapy and osteoradionecrosis in oropharyngeal cancer.'),
    28608925: ('Caparrotti F, Huang SH, Lu L, et al. Cancer 2017;123(19):3691-3700', 'Caparrotti', 2017, '10.1002/cncr.30803', 'Osteoradionecrosis of the mandible in patients with oropharyngeal carcinoma treated with intensity-modulated radiotherapy.'),
    28733053: ('MD Anderson Head and Neck Cancer Symptom Working Group. Radiother Oncol 2017;124(2):232-239', 'MD Anderson', 2017, '10.1016/j.radonc.2017.06.026', 'Dose-volume correlates of mandibular osteoradionecrosis in Oropharynx cancer patients receiving intensity-modulated radiotherapy: Results from a case-matched comparison.'),
    28797468: ('Moon DH, Moon SH, Wang K, et al. Oral Oncol 2017;72:98-103', 'Moon', 2017, '10.1016/j.oraloncology.2017.07.014', 'Incidence of, and risk factors for, mandibular osteoradionecrosis in patients with oral cavity and oropharynx cancers.'),
    29114615: ('Dale JE, Molinelli S, Ciurlia E, et al. Adv Radiat Oncol 2017;2(3):465-474', 'Dale', 2017, '10.1016/j.adro.2017.05.007', 'Risk of carotid blowout after reirradiation with particle therapy.'),
    29155470: ('Wong DJY, Donaldson C, Lai LT, et al. Head Neck 2018;40(4):846-854', 'Wong', 2018, '10.1002/hed.25018', 'Safety and effectiveness of endovascular embolization or stent-graft reconstruction for treatment of acute carotid blowout syndrome in patients with head and neck cancer: Case series and systematic review of observational studies.'),
    29249017: ('Cha YH, Hong N, Rhee Y, et al. Osteoporos Int 2018;29(4):987-992', 'Cha', 2018, '10.1007/s00198-017-4343-2', 'Teriparatide therapy for severe, refractory osteoradionecrosis of the jaw.'),
    29398127: ('Gebhardt BJ, Vargo JA, Ling D, et al. Int J Radiat Oncol Biol Phys 2018;101(1):195-200', 'Gebhardt', 2018, '10.1016/j.ijrobp.2017.11.045', 'Carotid Dosimetry and the Risk of Carotid Blowout Syndrome After Reirradiation With Head and Neck Stereotactic Body Radiation Therapy.'),
    29422277: ('Giannopoulos S, Texakalidis P, Jonnalagadda AK, et al. Cardiovasc Revasc Med 2018;19(5 Pt B):638-644', 'Giannopoulos', 2018, '10.1016/j.carrev.2018.01.014', 'Revascularization of radiation-induced carotid artery stenosis with carotid endarterectomy vs. carotid artery stenting: A systematic review and meta-analysis.'),
    30205911: ('Kolokythas A, Rasmussen JT, Reardon J, et al. Int J Oral Maxillofac Surg 2019;48(2):173-180', 'Kolokythas', 2019, '10.1016/j.ijom.2018.08.007', 'Management of osteoradionecrosis of the jaws with pentoxifylline-tocopherol: a systematic review of the literature and meta-analysis.'),
    30224668: ('Liao W, Zhou H, Fan S, et al. Sci Rep 2018;8(1):13899', 'Liao', 2018, '10.1038/s41598-018-32398-y', 'Comparison of Significant Carotid Stenosis for Nasopharyngeal Carcinoma between Intensity-Modulated Radiotherapy and Conventional Two-Dimensional Radiotherapy.'),
    30756394: ('Mohamed ASR, Smith BD, Smith JB, et al. Laryngoscope 2020;130(1):146-153', 'Mohamed', 2020, '10.1002/lary.27873', 'Outcomes of carotid-sparing IMRT for T1 glottic cancer: Comparison with conventional radiation.'),
    30851351: ('Shaw RJ, Butterworth CJ, Silcocks P, et al. Int J Radiat Oncol Biol Phys 2019;104(3):530-539', 'Shaw', 2019, '10.1016/j.ijrobp.2019.02.044', 'HOPON (Hyperbaric Oxygen for the Prevention of Osteoradionecrosis): A Randomized Controlled Trial of Hyperbaric Oxygen to Prevent Osteoradionecrosis of the Irradiated Mandible After Dentoalveolar Surgery.'),
    30930843: ('Huang R, Zhou Y, Hu S, et al. Front Neurol 2019;10:233', 'Huang', 2019, '10.3389/fneur.2019.00233', 'Radiotherapy Exposure in Cancer Patients and Subsequent Risk of Stroke: A Systematic Review and Meta-Analysis.'),
    31213106: ('Boulet J, Peña J, Hulten EA, et al. J Am Heart Assoc 2019;8(13):e005996', 'Boulet', 2019, '10.1161/JAHA.117.005996', 'Statin Use and Risk of Vascular Events Among Cancer Patients After Radiotherapy to the Thorax, Head, and Neck.'),
    31364903: ('Aarup-Kristensen S, Hansen CR, Forner L, et al. Acta Oncol 2019;58(10):1373-1377', 'Aarup-Kristensen', 2019, '10.1080/0284186X.2019.1643037', 'Osteoradionecrosis of the mandible after radiotherapy for head and neck cancer: risk factors and dose-volume correlations.'),
    31536844: ("Dionisi F, Fiorica F, D'Angelo E, et al. Oral Oncol 2019;98:35-47", 'Dionisi', 2019, '10.1016/j.oraloncology.2019.08.017', "Organs at risk's tolerance and dose limits for head and neck cancer re-irradiation: A literature review."),
    31641545: ('Ling DC, Vargo JA, Gebhardt BJ, et al. J Radiosurg SBRT 2019;6(2):83-89', 'Ling', 2019, None, 'Dose-response modeling the risk of carotid bleeding events after stereotactic body radiation therapy for previously irradiated head and neck cancer.'),
    31704170: ('Chatterjee S, Mallick I, Chakraborty S, et al. Clin Oncol (R Coll Radiol) 2020;32(2):e67-e75', 'Chatterjee', 2020, '10.1016/j.clon.2019.09.048', 'Helical Radiotherapy in Early Laryngeal Cancers Could Lead to Excess Local Recurrence: Lessons From a Phase II Prospective Study.'),
    31745986: ('El-Rabbany M, Duchnay M, Raziee HR, et al. Cochrane Database Syst Rev 2019;2019(11):CD011559', 'El-Rabbany', 2019, '10.1002/14651858.CD011559.pub2', 'Interventions for preventing osteoradionecrosis of the jaws in adults receiving head and neck radiotherapy.'),
    31747060: ('Dissard A, P Dang N, Barthelemy I, et al. Laryngoscope 2020;130(11):E559-E566', 'Dissard', 2020, '10.1002/lary.28399', 'Efficacy of pentoxifylline-tocopherol-clodronate in mandibular osteoradionecrosis.'),
    31987975: ('Delanian SE, Lenglet T, Maisonobe T, et al. Int J Radiat Oncol Biol Phys 2020;107(1):154-162', 'Delanian', 2020, '10.1016/j.ijrobp.2020.01.002', 'Randomized, Placebo-Controlled Clinical Trial Combining Pentoxifylline-Tocopherol and Clodronate in the Treatment of Radiation-Induced Plexopathy.'),
    32048781: ('Texakalidis P, Giannopoulos S, Tsouknidas I, et al. Head Neck 2020;42(5):1077-1088', 'Texakalidis', 2020, '10.1002/hed.26102', 'Prevalence of carotid stenosis following radiotherapy for head and neck cancer: A systematic review and meta-analysis.'),
    32531873: ('Lajolo C, Gioco G, Rupe C, et al. Oral Dis 2021;27(7):1595-1605', 'Lajolo', 2021, '10.1111/odi.13485', 'Tooth extraction before radiotherapy is a risk factor for developing osteoradionecrosis of the jaws: A systematic review.'),
    32689624: ('Zhang X, Yu Y, Yang K, et al. J Stroke Cerebrovasc Dis 2020;29(8):104929', 'Zhang', 2020, '10.1016/j.jstrokecerebrovasdis.2020.104929', 'Clinical outcomes of radiation-induced carotid stenosis: A systematic review and meta-analysis.'),
    32701929: ('Palma LF, Marcucci M, Remondes CM, et al. Med Oral Patol Oral Cir Bucal 2020;25(6):e799-e804', 'Palma', 2020, '10.4317/medoral.23804', 'Leukocyte- and platelet-rich fibrin does not provide any additional benefit for tooth extraction in head and neck cancer patients post-radiotherapy: a randomized clinical trial.'),
    32738824: ('Liao PH, Chu CH, Tang PL, et al. Clin Otolaryngol 2020;45(6):896-903', 'Liao', 2020, '10.1111/coa.13624', 'Preradiation tooth extraction and jaw osteoradionecrosis: Nationwide population-based retrospective study in Taiwan.'),
    32941955: ('García-Consuegra A, Gimeno Morales M, Cambeiro M, et al. Radiother Oncol 2021;154:128-134', 'García-Consuegra', 2021, '10.1016/j.radonc.2020.09.015', 'Dose volume histogram constraints in patients with head and neck cancer treated with surgery and adjuvant HDR brachytherapy: A proposal of the head and neck and skin GEC ESTRO Working group.'),
    33385466: ('Patel S, Patel N, Sassoon I, et al. Radiother Oncol 2021;156:209-216', 'Patel', 2021, '10.1016/j.radonc.2020.12.027', 'The use of pentoxifylline, tocopherol and clodronate in the management of osteoradionecrosis of the jaws.'),
    33402192: ('Kubota H, Miyawaki D, Mukumoto N, et al. Radiat Oncol 2021;16(1):1', 'Kubota', 2021, '10.1186/s13014-020-01701-5', 'Risk factors for osteoradionecrosis of the jaw in patients with head and neck squamous cell carcinoma.'),
    33545259: ('van Aken ESM, van der Laan HP, Bijl HP, et al. Radiother Oncol 2021;157:182-187', 'van Aken', 2021, '10.1016/j.radonc.2021.01.026', 'Risk of ischaemic cerebrovascular events in head and neck cancer patients is associated with carotid artery radiation dose.'),
    33577590: ('Liu CH, Chang JT, Lee TH, et al. PLoS One 2021;16(2):e0246684', 'Liu', 2021, '10.1371/journal.pone.0246684', 'Total plaque score helps to determine follow-up strategy for carotid artery stenosis progression in head and neck cancer patients after radiation therapy.'),
    33583641: ('Grimm J, Vargo JA, Mavroidis P, et al. Int J Radiat Oncol Biol Phys 2021;110(1):147-159', 'Grimm', 2021, '10.1016/j.ijrobp.2020.12.037', 'Initial Data Pooling for Radiation Dose-Volume Tolerance for Carotid Artery Blowout and Other Bleeding Events in Hypofractionated Head and Neck Retreatments.'),
    33685773: ('Beaumont S, Bhatia N, McDowell L, et al. Br J Oral Maxillofac Surg 2021;59(5):511-523', 'Beaumont', 2021, '10.1016/j.bjoms.2020.10.006', 'Timing of dental extractions in patients undergoing radiotherapy and the incidence of osteoradionecrosis: a systematic review and meta-analysis.'),
    33885270: ('Tzoumas A, Xenos D, Giannopoulos S, et al. Kardiol Pol 2021;79(6):645-653', 'Tzoumas', 2021, '10.33963/KP.15956', 'Revascularization approaches in patients with radiation-induced carotid stenosis: an updated systematic review and meta-analysis.'),
    33965514: ('van Dijk LV, Abusaif AA, Rigert J, et al. Int J Radiat Oncol Biol Phys 2021;111(2):549-558', 'van Dijk', 2021, '10.1016/j.ijrobp.2021.04.042', 'Normal Tissue Complication Probability (NTCP) Prediction Model for Osteoradionecrosis of the Mandible in Patients With Head and Neck Cancer After Radiation Therapy: Large-Scale Observational Cohort.'),
    34153348: ('AbuRahma AF, Avgerinos ED, Chang RW, et al. J Vasc Surg 2022;75(1S):4S-22S', 'AbuRahma', 2022, '10.1016/j.jvs.2021.04.073', 'Society for Vascular Surgery clinical practice guidelines for management of extracranial cerebrovascular disease.'),
    34202135: ('Embring A, Onjukka E, Mercke C, et al. Cancers (Basel) 2021;13(13):3173', 'Embring', 2021, '10.3390/cancers13133173', 'Re-Irradiation for Head and Neck Cancer: Cumulative Dose to Organs at Risk and Late Side Effects.'),
    34401944: ('Toneatti DJ, Graf RR, Burkhard JP, et al. Clin Oral Investig 2021;25(10):5579-5593', 'Toneatti', 2021, '10.1007/s00784-021-04065-6', 'Survival of dental implants and occurrence of osteoradionecrosis in irradiated head and neck cancer patients: a systematic review and meta-analysis.'),
    34560219: ('Batarseh P, Parides M, Carnevale M, et al. J Vasc Surg 2022;75(3):915-920', 'Batarseh', 2022, '10.1016/j.jvs.2021.08.087', 'Perioperative outcomes of carotid endarterectomy and transfemoral and transcervical carotid artery stenting in radiation-induced carotid lesions.'),
    34604797: ('Mitchell JD, Cehic DA, Morgia M, et al. JACC CardioOncol 2021;3(3):360-380', 'Mitchell', 2021, '10.1016/j.jaccao.2021.06.003', 'Cardiovascular Manifestations From Therapeutic Radiation: A Multidisciplinary Expert Consensus Statement From the International Cardio-Oncology Society.'),
    34665873: ('Treister NS, Brennan MT, Sollecito TP, et al. Cancer 2022;128(3):487-496', 'Treister', 2022, '10.1002/cncr.33948', 'Exposed bone in patients with head and neck cancer treated with radiation therapy: An analysis of the Observational Study of Dental Outcomes in Head and Neck Cancer Patients (OraRad).'),
    34739766: ('Lamotte G, Coon EA, Suarez MD, et al. Hypertension 2022;79(1):50-56', 'Lamotte', 2022, '10.1161/HYPERTENSIONAHA.121.17805', 'Standardized Autonomic Testing in Patients With Probable Radiation-Induced Afferent Baroreflex Failure.'),
    34753695: ('Samani M, Beheshti S, Cheng H, et al. Oral Surg Oral Med Oral Pathol Oral Radiol 2022;133(3):e63-e71', 'Samani', 2022, '10.1016/j.oooo.2021.08.007', 'Prophylactic pentoxifylline and vitamin E use for dental extractions in irradiated patients with head and neck cancer.'),
    34775180: ('Watson E, Dorna Mojdami Z, Oladega A, et al. Oral Oncol 2021;123:105604', 'Watson', 2021, '10.1016/j.oraloncology.2021.105604', 'Clinical practice guidelines for dental management prior to radiation for head and neck cancer.'),
    34830954: ('Lajolo C, Rupe C, Gioco G, et al. Cancers (Basel) 2021;13(22):5798', 'Lajolo', 2021, '10.3390/cancers13225798', 'Osteoradionecrosis of the Jaws Due to Teeth Extractions during and after Radiotherapy: A Systematic Review.'),
    34843843: ('Forner LE, Dieleman FJ, Shaw RJ, et al. Radiother Oncol 2022;166:137-144', 'Forner', 2022, '10.1016/j.radonc.2021.11.021', 'Hyperbaric oxygen treatment of mandibular osteoradionecrosis: Combined data from the two randomized clinical trials DAHANCA-21 and NWHHT2009-1.'),
    34859629: ('Yin Y, Zeng W, Jing W, et al. Hua Xi Kou Qiang Yi Xue Za Zhi 2021;39(6):690-697', 'Yin', 2021, '10.7518/hxkq.2021.06.010', 'Evaluation of hyperbaric oxygen therapy for the osteoradionecrosis of the jaws: Meta-analysis.'),
    34879248: ('Brennan MT, Treister NS, Sollecito TP, et al. Int J Radiat Oncol Biol Phys 2022;113(2):320-330', 'Brennan', 2022, '10.1016/j.ijrobp.2021.11.021', 'Tooth Failure Post-Radiotherapy in Head and Neck Cancer: Primary Report of the Clinical Registry of Dental Outcomes in Head and Neck Cancer Patients (OraRad) Study.'),
    35029717: ('Balermpas P, van Timmeren JE, Knierim DJ, et al. Strahlenther Onkol 2022;198(3):219-228', 'Balermpas', 2022, '10.1007/s00066-021-01896-w', 'Dental extraction, intensity-modulated radiotherapy of head and neck cancer, and osteoradionecrosis : A systematic review and meta-analysis.'),
    35155786: ('Goyal N, Day A, Epstein J, et al. Laryngoscope Investig Otolaryngol 2022;7(1):70-92', 'Goyal', 2022, '10.1002/lio2.702', 'Head and neck cancer survivorship consensus statement from the American Head and Neck Society.'),
    35244679: ('Yeh TL, Hsieh CT, Hsu HY, et al. Cancer Epidemiol Biomarkers Prev 2022;31(5):1111-1118', 'Yeh', 2022, '10.1158/1055-9965.EPI-21-0753', 'The Risk of Ischemic Stroke in Head and Neck Cancer Patients and Those Who Were Treated with Radiotherapy: A Population-Based Cohort Study.'),
    35311159: ('Yang Y, Muller OM, Shiraishi S, et al. Front Oncol 2022;12:843175', 'Yang', 2022, '10.3389/fonc.2022.843175', 'Empirical Relative Biological Effectiveness (RBE) for Mandible Osteoradionecrosis (ORN) in Head and Neck Cancer Patients Treated With Pencil-Beam-Scanning Proton Therapy (PBSPT): A Retrospective, Case-Matched Cohort Study.'),
    35596585: ('Bicakci BC, Mustafayev TZ, Cetinayak O, et al. Head Neck 2022;44(8):1825-1832', 'Bicakci', 2022, '10.1002/hed.27101', 'Outcomes of carotid sparing intensity-modulated radiotherapy for early stage glottic cancer in 201 patients: Multicenter study of Turkish Radiation Oncology Society/TROD-01-007.'),
    35713725: ('Normando AGC, Pérez-de-Oliveira ME, Guerra ENS, et al. Support Care Cancer 2022;30(11):8745-8759', 'Normando', 2022, '10.1007/s00520-022-07215-y', 'To extract or not extract teeth prior to head and neck radiotherapy? A systematic review and meta-analysis.'),
    35719982: ('Lin PY, Cheng PC, Hsu WL, et al. Front Oncol 2022;12:820808', 'Lin', 2022, '10.3389/fonc.2022.820808', 'Risk of CVD Following Radiotherapy for Head and Neck Cancer: An Updated Systematic Review and Meta-Analysis.'),
    35933938: ('Möring MM, Mast H, Wolvius EB, et al. Oral Oncol 2022;133:106056', 'Möring', 2022, '10.1016/j.oraloncology.2022.106056', 'Osteoradionecrosis after postoperative radiotherapy for oral cavity cancer: A retrospective cohort study.'),
    35951468: ('Shih YJ, Huang JY, Lai YC, et al. Oral Dis 2024;30(2):575-585', 'Shih', 2024, '10.1111/odi.14349', 'Tooth extraction within 2 weeks before radiotherapy and osteoradionecrosis: A nationwide cohort study.'),
    35985883: ('Urquhart O, DeLong HR, Ziegler KM, et al. J Am Dent Assoc 2022;153(10):931-942.e32', 'Urquhart', 2022, '10.1016/j.adaj.2022.06.003', 'Effect of preradiation dental intervention on incidence of osteoradionecrosis in patients with head and neck cancer: A systematic review and meta-analysis.'),
    36017568: ('Lyon AR, López-Fernández T, Couch LS, et al. Eur Heart J 2022;43(41):4229-4361', 'Lyon', 2022, '10.1093/eurheartj/ehac244', '2022 ESC Guidelines on cardio-oncology developed in collaboration with the European Hematology Association (EHA), the European Society for Therapeutic Radiology and Oncology (ESTRO) and the International Cardio-Oncology Society (IC-OS).'),
    36252636: ('Lee CT, Litwin S, Yao CMKL, et al. Radiother Oncol 2022;176:215-221', 'Lee', 2022, '10.1016/j.radonc.2022.10.011', 'Osteoradionecrosis rate in oropharynx cancer treated with dose volume histogram based constraints.'),
    36716719: ('Yamamoto Y, Okawa M, Suzuki K, et al. Cerebrovasc Dis 2023;52(5):543-551', 'Yamamoto', 2023, '10.1159/000528622', 'Continuous and Early Progression of Carotid Intima-Media Thickness after Radiotherapy for Head and Neck Cancer: 5-Year Prospective Observational Study.'),
    36882364: ('Paiva GLA, de Campos WG, Rocha AC, et al. Oral Surg Oral Med Oral Pathol Oral Radiol 2023;136(1):33-41', 'Paiva', 2023, '10.1016/j.oooo.2023.01.005', 'Can the prophylactic use of pentoxifylline and tocopherol before dental extractions prevent osteoradionecrosis? A systematic review.'),
    37036797: ('Xu X, Gopinathan A, Ong YK, et al. Head Neck 2023;45(6):1604-1614', 'Xu', 2023, '10.1002/hed.27367', 'Deconstructive versus reconstructive approach to internal carotid artery blowout in radiated nasopharyngeal carcinoma: A tertiary center experience and systematic review.'),
    37150263: ("Razavian NB, D'Agostino RB, Shenker RF, et al. Int J Radiat Oncol Biol Phys 2023;117(3):652-663", 'Razavian', 2023, '10.1016/j.ijrobp.2023.04.035', 'Intensity-Modulated Radiation Therapy for Early-Stage Squamous Cell Carcinoma of the Glottic Larynx: A Systematic Review and Meta-Analysis.'),
    37236706: ('Lalla RV, Hodges JS, Treister NS, et al. J Am Dent Assoc 2023;154(6):519-528.e4', 'Lalla', 2023, '10.1016/j.adaj.2023.03.009', 'Tooth-level predictors of tooth loss and exposed bone after radiation therapy for head and neck cancer.'),
    37261824: ('Arianpour K, Meleca JB, Liu SW, et al. JAMA Otolaryngol Head Neck Surg 2023;149(7):621-627', 'Arianpour', 2023, '10.1001/jamaoto.2023.1089', 'Evaluation of Anterolateral Thigh Fascia Lata Rescue Flap for Mandibular Osteoradionecrosis.'),
    37585677: ('Lin ZC, Bennett MH, Hawkins GC, et al. Cochrane Database Syst Rev 2023;8(8):CD005005', 'Lin', 2023, '10.1002/14651858.CD005005.pub5', 'Hyperbaric oxygen therapy for late radiation tissue injury.'),
    37659662: ('Verduijn GM, Sijtsema ND, van Norden Y, et al. Radiother Oncol 2023;188:109889', 'Verduijn', 2023, '10.1016/j.radonc.2023.109889', 'Accounting for fractionation and heterogeneous dose distributions in the modelling of osteoradionecrosis in oropharyngeal carcinoma treatment.'),
    37851170: ('Camolesi GCV, Veronese HRM, Celestino MA, et al. Support Care Cancer 2023;31(12):641', 'Camolesi', 2023, '10.1007/s00520-023-08088-5', 'Survival of osseointegrated implants in head and neck cancer patients submitted to multimodal treatment: a systematic review and meta-analysis.'),
    37856115: ('Lee J, Hueniken K, Cuddy K, et al. JAMA Otolaryngol Head Neck Surg 2023;149(12):1130-1139', 'Lee', 2023, '10.1001/jamaoto.2023.3429', 'Dental Extractions Before Radiation Therapy and the Risk of Osteoradionecrosis in Patients With Head and Neck Cancer.'),
    37897711: ('Carpenter DJ, Patel P, Niedzwiecki D, et al. Cancer 2025;131(1):e35089', 'Carpenter', 2025, '10.1002/cncr.35089', 'Long-term risk of carotid stenosis and cerebrovascular disease after radiation therapy for head and neck cancer.'),
    38035508: ('Chiu KW, Yu TP, Kao YS. Oral Oncol 2024;148:106649', 'Chiu', 2024, '10.1016/j.oraloncology.2023.106649', 'A systematic review and meta-analysis of osteoradionecrosis following proton therapy in patients with head and neck cancer.'),
    38332351: ('Chen Y, Xu Y, Pan D, et al. J Neurol 2024;271(5):2573-2581', 'Chen', 2024, '10.1007/s00415-024-12197-4', 'Progression rate of radiation-induced carotid stenosis in head and neck cancer survivors after statin treatment: a retrospective cohort study.'),
    38396363: ('Quah B, Yong CW, Lai CWM, et al. Oral Dis 2024;30(6):3732-3744', 'Quah', 2024, '10.1111/odi.14902', 'Efficacy of adjunctive modalities during tooth extraction for the prevention of osteoradionecrosis: A systematic review and meta-analysis.'),
    38467343: ('Koutroumpakis E, Mohamed ASR, Chaftari P, et al. Radiother Oncol 2024;195:110220', 'Koutroumpakis', 2024, '10.1016/j.radonc.2024.110220', 'Longitudinal changes in the carotid arteries of head and neck cancer patients following radiation therapy: Results from a prospective serial imaging biomarker characterization study.'),
    38570175: ('Lee KB, Tanenbaum MT, Wang A, et al. J Vasc Surg 2024;80(2):422-430', 'Lee', 2024, '10.1016/j.jvs.2024.03.441', 'Impact of head and neck radiation on long-term outcomes after carotid revascularization.'),
    38591808: ('Rupe C, Gioco G, Massaccesi M, et al. Oral Dis 2024;30(8):5129-5139', 'Rupe', 2024, '10.1111/odi.14941', 'Osteoradionecrosis incidence in pre-radiation teeth extractions: A prospective study.'),
    38691821: ('Peterson DE, Koyfman SA, Yarom N, et al. J Clin Oncol 2024;42(16):1975-1996', 'Peterson', 2024, '10.1200/JCO.23.02750', 'Prevention and Management of Osteoradionecrosis in Patients With Head and Neck Cancer Treated With Radiation Therapy: ISOO-MASCC-ASCO Guideline.'),
    38691822: ('Watson EE, Hueniken K, Lee J, et al. J Clin Oncol 2024;42(16):1922-1933', 'Watson', 2024, '10.1200/JCO.23.01951', 'Development and Standardization of an Osteoradionecrosis Classification System in Head and Neck Cancer: Implementation of a Risk-Based Model.'),
    38750124: ('Kostares E, Kostares M, Kostare G, et al. Sci Rep 2024;14(1):11087', 'Kostares', 2024, '10.1038/s41598-024-61862-1', 'Prevalence of free flap failure in mandibular osteoradionecrosis reconstruction: a systematic review and meta-analysis.'),
    38772792: ('de Almeida-Silva LA, Lupp JDS, Sobral-Silva LA, et al. Oral Surg Oral Med Oral Pathol Oral Radiol 2024;138(1):66-78', 'de Almeida-Silva', 2024, '10.1016/j.oooo.2024.04.008', 'The incidence of osteoradionecrosis of the jaws in oral cavity cancer patients treated with intensity-modulated radiotherapy: a systematic review and meta-analysis.'),
    38918259: ('Kovarik PD, Cvek J, Patil R, et al. Strahlenther Onkol 2024;200(10):882-894', 'Kovarik', 2024, '10.1007/s00066-024-02251-5', 'Timing of development of osteoradionecrosis post head and neck radiotherapy: does a safe time interval exist for dental extraction?'),
    39197500: ('Zhu WY, Huang J, Lu ZQ, et al. Radiother Oncol 2024;200:110502', 'Zhu', 2024, '10.1016/j.radonc.2024.110502', 'Management of post-radiation carotid blowout syndrome in patients with head and neck cancer: A systematic review.'),
    39388304: ('Bryce Y, Whitton JA, Stratton KL, et al. Cancer 2025;131(1):e35591', 'Bryce', 2025, '10.1002/cncr.35591', 'Prevalence of carotid ultrasound screening in survivors of childhood cancer: A report from the Childhood Cancer Survivor Study.'),
    39404093: ('Shah SR, Wu A, Sindwani R, et al. Laryngoscope 2025;135(3):982-990', 'Shah', 2025, '10.1002/lary.31817', 'Presentation and Optimal Management of Anterior and Central Skull Base Osteoradionecrosis: Systematic Review and Meta-Analysis.'),
    39580338: ('Farsi S, Benafield A, Dorman J, et al. Am J Otolaryngol 2025;46(1):104508', 'Farsi', 2025, '10.1016/j.amjoto.2024.104508', 'Outcomes of free flap reconstruction for mandibular ORN: Systematic review and meta-analysis.'),
    39826846: ('Moreno AC, Watson EE, Humbert-Vidan L, et al. Int J Radiat Oncol Biol Phys 2025;122(2):341-354', 'Moreno', 2025, '10.1016/j.ijrobp.2024.12.017', 'International Expert-Based Consensus Definition, Classification Criteria, and Minimum Data Elements for Osteoradionecrosis of the Jaw: An Interdisciplinary Modified Delphi Study.'),
    39867727: ('Koutroumpakis E, Naser MA, Radwan Mohamed AS, et al. Clin Transl Radiat Oncol 2025;51:100912', 'Koutroumpakis', 2025, '10.1016/j.ctro.2025.100912', 'Detection of alteration in carotid artery volumetry using standard-of-care computed tomography surveillance scans following unilateral radiation therapy for early-stage tonsillar squamous cell carcinoma survivors: a cross-sectional internally-matched carotid isodose analysis.'),
    39883632: ('Taengsakul N, Nivatpumin P, Chotchutipan T, et al. PLoS One 2025;20(1):e0314861', 'Taengsakul', 2025, '10.1371/journal.pone.0314861', 'Carotid artery stenosis and ischemic cerebrovascular events after radiotherapy in patients with head and neck cancer.'),
    39934712: ('Jiang JL, Chang JT, Huang BS, et al. BMC Cancer 2025;25(1):235', 'Jiang', 2025, '10.1186/s12885-025-13647-6', 'Post-irradiation vertebral and carotid stenosis heightens stroke risk in head and neck cancer.'),
    39943713: ('Vasudevan SS, Ericksen E, Albornoz V, et al. Head Neck 2025;47(5):1520-1540', 'Vasudevan', 2025, '10.1002/hed.28109', 'Global Incidence, Mortality, and Risk Factors of Stroke in Multi-Modality Head and Neck Cancer Treatment-A Systematic Review and Meta-Analysis.'),
    40097107: ('Geçkil N. J Stomatol Oral Maxillofac Surg 2025;126(3S):102316', 'Geçkil', 2025, '10.1016/j.jormas.2025.102316', 'Treatment approaches in cases of mandibular osteoradionecrosis: A systematic meta-analysis.'),
    40192021: ('Liew E, Tan JX, Low CE, et al. Otolaryngol Head Neck Surg 2025;173(1):17-26', 'Liew', 2025, '10.1002/ohn.1249', 'Stroke Risk in Head and Neck Cancer: A Meta-analysis of Reconstructed Individual Patient Survival Data.'),
    40257593: ('Macedo DR, Rodrigues JF, de Paulo LFB, et al. Support Care Cancer 2025;33(5):397', 'Macedo', 2025, '10.1007/s00520-025-09428-3', 'Effectiveness of advanced platelet-rich fibrin on post-exodontia socket healing in patients who had undergone head and neck radiation.'),
    40320174: ('Kaffey Z, Mirbahaeddin S, Wahid K, et al. Radiother Oncol 2025;208:110917', 'Kaffey', 2025, '10.1016/j.radonc.2025.110917', 'Radiographic classification of mandibular osteoradionecrosis: A blinded prospective multi-disciplinary interobserver diagnostic performance study.'),
    40344473: ('Huppert Steed A, Kelbert J, Stevens SM, et al. Head Neck 2025;47(10):2716-2724', 'Huppert Steed', 2025, '10.1002/hed.28186', 'Features and Management of Osteoradionecrosis of the Skull Base A Systematic Review and Meta-Analysis.'),
    40418387: ('Leeder J, Modabber A, Hölzle F, et al. Clin Oral Investig 2025;29(6):313', 'Leeder', 2025, '10.1007/s00784-025-06385-3', 'Predictive modelling of mandibular osteoradionecrosis in head and neck cancer patients: clinical and dosimetric insights.'),
    40445072: ('Ding S, Liao CXY, Mak WHB, et al. Rhinology 2025;63(4):416-430', 'Ding', 2025, '10.4193/Rhin25.522', 'Clinical features and outcomes of skull base osteoradionecrosis in nasopharyngeal carcinoma patients: a systematic review and meta-analysis.'),
    40578450: ('Yilmaz MT, Cengiz M, Kahvecioglu A, et al. Int J Radiat Oncol Biol Phys 2025;123(3):623-634', 'Yilmaz', 2025, '10.1016/j.ijrobp.2025.06.3846', 'Fifteen Years of Experience With Stereotactic Body Radiation Therapy for Recurrent Head and Neck Cancers: A Detailed Analysis of Patients With Carotid Blowout Syndrome.'),
    40708048: ('Shaw R, Knight R, Basoglu A, et al. Trials 2025;26(1):254', 'Shaw', 2025, '10.1186/s13063-025-08966-9', 'RAPTOR: Randomised Controlled Trial of PENTOCLO (pentoxifylline-tocopherol-clodronate) in Mandibular Osteoradionecrosis-study protocol for an open-label phase II randomised controlled superiority trial.'),
    40782527: ('Treechairusame T, Singh A, Dee EC, et al. Oral Oncol 2025;168:107581', 'Treechairusame', 2025, '10.1016/j.oraloncology.2025.107581', 'Osteoradionecrosis as a complication following post-operative intensity-modulated radiation therapy or proton therapy for oral cavity cancer.'),
    41163198: ('Shokr H, Liao WC, Faivre-Finn C, et al. BMC Cancer 2025;25(1):1666', 'Shokr', 2025, '10.1186/s12885-025-15038-3', 'Impact of statin use on survival and adverse events in patients with cancer receiving radiotherapy: a systematic review and meta-analysis.'),
    41167736: ('LaBanc AJ, Grewal JS, Ma B, et al. Facial Plast Surg Aesthet Med 2026;28(2):148-151', 'LaBanc', 2026, '10.1177/26893614251392580', 'Hyperbaric Oxygen Effects on Surgical Outcomes in Mandibular Osteoradionecrosis Requiring Segmental Resection and Free Tissue Transfer.'),
    41296362: ('Yang F, Dee EC, Singh A, et al. JAMA Otolaryngol Head Neck Surg 2026;152(2):135-143', 'Yang', 2026, '10.1001/jamaoto.2025.4179', 'Osteoradionecrosis After Intensity-Modulated Radiation Therapy or Proton Therapy in Oropharyngeal Carcinoma.'),
    41378353: ('Van-Bergen PJ, Bandrey DS, Song J, et al. medRxiv 2025 (online ahead of print)', 'Van-Bergen', 2025, '10.1101/2025.09.08.25335364', 'Prevalence of Manifestations of Afferent Baroreflex Failure Among Long-Term Survivors of Oropharyngeal Cancer.'),
    41391200: ('Ayoo K, Koo E, Villemure-Poliquin N, et al. Oral Oncol 2026;172:107810', 'Ayoo', 2026, '10.1016/j.oraloncology.2025.107810', 'Cerebrovascular events after head and neck radiation therapy: A systematic review and Meta-Analysis.'),
    41391462: ('Frank SJ, Busse PM, Lee JJ, et al. Lancet 2026;407(10524):174-184', 'Frank', 2026, '10.1016/S0140-6736(25)01962-2', 'Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial.'),
    41508029: ('Pakeerathan V, Marwah R, Mohammed AR, et al. Cardiooncology 2026;12(1):22', 'Pakeerathan', 2026, '10.1186/s40959-025-00439-x', 'Cardioprotective medications and the incidence of cardiovascular events in patients treated with radiotherapy: a systematic review and meta-analysis.'),
    41541570: ('Bornedal S, Lee J, Melhus T, et al. Phys Imaging Radiat Oncol 2026;37:100897', 'Bornedal', 2026, '10.1016/j.phro.2025.100897', 'Accuracy of reirradiation dose constraints for the mandible and carotids.'),
    41620330: ('Kagan RY, Ramakrishnan A, Mayer A, et al. Int J Oral Maxillofac Surg 2026;55(7):782-788', 'Kagan', 2026, '10.1016/j.ijom.2026.01.010', 'Surgical management of mandibular osteoradionecrosis: risk factors, timeline and surgical outcomes.'),
    41642169: ('Humbert-Vidan L, Hansen CR, Petit S, et al. Int J Radiat Oncol Biol Phys 2026;125(3):892-905', 'Humbert-Vidan', 2026, '10.1016/j.ijrobp.2025.12.044', 'Multi-institutional Normal Tissue Complication Probability (NTCP) Prediction Model for Mandibular Osteoradionecrosis: Results from the PREDMORN Study.'),
    41685200: ('Gunsch PA, Kroesen M, Debets R, et al. Clin Transl Radiat Oncol 2026;58:101113', 'Gunsch', 2026, '10.1016/j.ctro.2026.101113', 'HYpofractionated, dose-redistributed RAdiotherapy (HYDRA) versus conventional radiotherapy for head and neck cancer: planned interim analysis and dosimetric comparison from the phase I HYDRA trial.'),
    41702133: ('Kovarik PD, Iqbal MS, Davidson Z, et al. Clin Oncol (R Coll Radiol) 2026;52:104064', 'Kovarik', 2026, '10.1016/j.clon.2026.104064', 'High Incidence of Mandibular Osteoradionecrosis After Radiotherapy for Oral Cavity: Time for Rebalancing Risks and Benefits.'),
    41791106: ('Singh R, Terry F, Mateti N, et al. J Neurosurg 2026;145(1):224-237', 'Singh', 2026, '10.3171/2025.10.JNS242473', 'Therapeutic management of intracranial internal carotid artery blowout syndrome: an institutional case series and individual participant data meta-analysis.'),
    41816918: ('Moharrami M, Watson E, Singhal S, et al. J Dent Res 2026;105(12):1564-1573', 'Moharrami', 2026, '10.1177/00220345261424748', 'Estimating the Individualized Effect of Tooth Extraction before Radiotherapy on Osteoradionecrosis Using Causal Machine Learning.'),
    42103101: ('Tan Q, Wang Q, Zhang Y, et al. Pract Radiat Oncol 2026;16(6):e491-e498', 'Tan', 2026, '10.1016/j.prro.2026.04.013', 'Clinical Heterogeneity and Risk Stratification of Carotid Blowout Syndrome After Definitive Radiation Therapy for Nasopharyngeal Carcinoma.'),
    42108397: ('Wu FY, Ko HH, Kao HF, et al. Head Neck 2026;48(10):2883-2892', 'Wu', 2026, '10.1002/hed.70314', 'Incidence and Site-Specific Risk Factors of Jaw Osteoradionecrosis for Head and Neck Patients in the IMRT/VMAT Era: Evidence From a Large, Hospital-Based Cohort.'),
    42283521: ('Khabaz-Saberi S, Wang K, Wan K, et al. J Craniofac Surg 2026;38(1):e152-6', 'Khabaz-Saberi', 2026, '10.1097/SCS.0000000000013004', 'Systematic Review: Are Vascularised Soft Tissue Flaps Superior to Conservative Management for Patients With Osteoradionecrosis (ORN) of the Mandible or Maxilla Without Clear Indications for Resection and Complex Reconstruction?'),
    42500079: ('Liu NZ, Liu YX, Li Z, et al. World J Otorhinolaryngol Head Neck Surg 2026;12(6):789-796', 'Liu', 2026, '10.1002/wjo2.70097', 'Timing for Radiotherapy Initiation After Dental Extraction and Risk of Osteoradionecrosis in Head and Neck Cancer Patients: A Systematic Review and Meta-Analysis.'),
    42607809: ('Carpentier G, Gorphe P, Auperin A, et al. J Stomatol Oral Maxillofac Surg 2026;127(5):102949', 'Carpentier', 2026, '10.1016/j.jormas.2026.102949', 'Impact of HPV status on the occurrence of osteoradionecrosis in patients with oropharyngeal carcinoma treated with definitive radiotherapy or chemoradiotherapy.'),
    42624220: ('Chen J, Liu Z, Yang Y, et al. Int J Radiat Oncol Biol Phys 2026;126(5):1570-1582', 'Chen', 2026, '10.1016/j.ijrobp.2026.08.018', 'Causal Machine Learning Analysis of Empirical Relative Biological Effectiveness for Mandible Osteoradionecrosis in Head and Neck Cancer Radiation Therapy.'),
    42631744: ('de Carli RLB, Marega NA, de Oliveira AB, et al. Clin Oral Investig 2026;30(9):404', 'de Carli', 2026, '10.1007/s00784-026-07077-2', 'Identifying risk factors for osteoradionecrosis of the jaws: a systematic review and meta-analysis.'),
    42637117: ('Inal E, Meschia JF, Jeevaratnam S, et al. Ann Vasc Surg 2026;133:657-671', 'Inal', 2026, '10.1016/j.avsg.2026.08.016', 'Outcomes After Intervention in Radiation-Induced Carotid Artery Stenosis: A Systematic Review and Meta-Analysis.'),
    42743784: ('Kutluturk G, Sahin NK, Tuncbilek N. Clin Imaging 2026;140:110937', 'Kutluturk', 2026, '10.1016/j.clinimag.2026.110937', 'Effects of supraclavicular radiotherapy on carotid arteries in breast cancer patients.'),
    42838483: ('Tam JS, Fung NY, Ling PZ, et al. Ann Vasc Surg 2027;134:380-391', 'Tam', 2027, '10.1016/j.avsg.2026.09.046', 'Restenosis after Carotid Artery Stenting in Radiation-Induced versus Atherosclerotic Carotid Stenosis: 25-Year Experience from a Tertiary Hospital.'),
    42844952: ('Huang SC, Lee YC, Tsai YC, et al. Head Neck 2026 (online ahead of print)', 'Huang', 2026, '10.1002/hed.70488', 'Prognostic Outcomes Following Endovascular Management for Carotid Blowout Syndrome: A Multi-Institutional Observational Cohort Study.'),
    42976940: ('Woliansky M, Chen C, Badlani J. J Oral Maxillofac Surg 2026 (online ahead of print)', 'Woliansky', 2026, '10.1016/j.joms.2026.10.005', 'Clinical Efficacy of Pentoxifylline, Tocopherol, and Clodronate Therapy for Osteoradionecrosis: A Systematic Review and Meta-Analysis.'),
    42999878: ('Fritz A, Gleim N, Kloss-Brandstätter A, et al. Clin Transl Radiat Oncol 2027;62:101342', 'Fritz', 2027, '10.1016/j.ctro.2026.101342', 'Osteoradionecrosis in patients with head and neck cancer after reirradiation - a systematic review and meta-analysis.'),
    43015994: ('Le Guevelou J, Larnaudie A, Biau J, et al. Head Neck 2026 (online ahead of print)', 'Le Guevelou', 2026, '10.1002/hed.70546', 'Risk Factors for Osteoradionecrosis After Head and Neck Radiotherapy: A Systematic Review.'),
    43020721: ('Dhaif YG, Saccomanno S, Olate S, et al. Int J Oral Maxillofac Surg 2026 (online ahead of print)', 'Dhaif', 2026, '10.1016/j.ijom.2026.11.006', 'Surgical management of osteoradionecrosis of the head and neck region using microvascular free flaps: a systematic review and meta-analysis.'),
    43020798: ('Patel J, Granger C, Besi E, et al. BDJ Open 2026;12(1):113', 'Patel', 2026, '10.1038/s41405-026-00491-4', 'Platelet-rich fibrin in dental extraction sockets of patients with planned or previous head and neck radiotherapy: a systematic review.'),
    43082411: ('Robbins CR, Shamsesfandabadi P, Wilson Westmark NL, et al. Curr Oncol 2026;33(11):647', 'Robbins', 2026, '10.3390/curroncol33110647', 'Beyond Prescription Dose: Implant-Site Radiation Dosimetry and Clinical Outcomes of Dental Implants Placed After Head and Neck Radiotherapy-A Systematic Review and Proposed Dosimetric Framework.'),
    43193718: ('Zadik Y, Shazar I, Shalit A, et al. Support Care Cancer 2026;35(1):55', 'Zadik', 2026, '10.1007/s00520-026-11606-w', 'Statin therapy for dyslipidemia is not associated with a reduced risk of developing osteoradionecrosis in irradiated jaws.'),
    43197222: ('Aguilar-Ayala FJ, Salvador-Marin M, Perez DAA, et al. Support Care Cancer 2026;35(1):58', 'Aguilar-Ayala', 2026, '10.1007/s00520-026-11564-3', 'Hyperbaric oxygen therapy for mandibular osteoradionecrosis in head and neck cancer: a 20-year single-center retrospective cohort.'),
    43234298: ('Yang MJ, Chen MS, Chang TY, et al. Ann Vasc Surg 2026 (online ahead of print)', 'Yang', 2026, '10.1016/j.avsg.2026.12.086', 'Ischemic Stroke Risk in Asymptomatic Radiation-Induced Carotid Stenosis: A Cohort Study.'),
}


def C(i, extra=""):
    """Citation with its links."""
    c, first, year, doi, title = CIT[i]
    return c + extra + sp(PL(title, first, year, pmid=i, doi=doi)) + "."


def R(*ids):
    return [("PubMed abstract" + (f" ({CIT[i][1]} {CIT[i][2]})" if len(ids) > 1 else ""), f"https://pubmed.ncbi.nlm.nih.gov/{i}/") for i in ids]


def P(i, label=None):
    """Supporting paper under a guideline recommendation."""
    c, first, year, doi, title = CIT[i]
    return GR(label or f"{first} {year}", title, first, year, pmid=i)


def T(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


def X(i, name, comparison, items, tags, more=(), only=True):
    """Entry whose second item is the citation of pmid i; more = further read links."""
    return E(name, comparison, [items[0], C(i)] + list(items[1:]), read=R(i) + list(more), tags=list(tags) + ([ABS] if only else []))


# ================================================================== OSTEORADIONECROSIS
ASCO_T = a("https://society.asco.org/sites/new-www.asco.org/files/content-files/practice-and-guidelines/documents/2024-ORN-Summary-Table.pdf", "ASCO summary table of recommendations")
ASCO_S = a("https://society.asco.org/sites/new-www.asco.org/files/content-files/practice-and-guidelines/documents/2024-ORN-Slides.pdf", "ASCO slide set")
ASCO_SRC = ("ISOO-MASCC-ASCO Guideline (80 publications, search to 1 December 2023). Evidence quality and strength are as printed; wording is ours. " + C(38691821)
            + " Read at: " + ASCO_T + "; " + ASCO_S + "; " + a("https://pubmed.ncbi.nlm.nih.gov/38691821/", "PubMed abstract") + ". The full article was not read.")

GL_RT = G("top", "Preventing osteoradionecrosis, radiotherapy and dental care: ISOO-MASCC-ASCO Guideline 2024", [
    ("Who is at risk (1.2):", "a jaw dose of 50 Gy or more puts the patient at risk, for life; poor oral hygiene, dentoalveolar surgery and tobacco add to it."
     + refs(P(22795804, "Tsai 2013"), P(28608925, "Caparrotti 2017"), P(33965514, "van Dijk 2021")), "evidence quality high; strong"),
    ("Tumour coverage (2.1):", "coverage of the target is not to be compromised to spare bone.", "evidence quality moderate; strong"),
    ("Technique (2.2):", "use IMRT, IMPT or other advanced planning to lower the dose to the jaw."
     + refs(P(27240700, "Maesschalck 2016"), P(28797468, "Moon 2017"), P(28549794, "Zhang 2017 (IMPT)")), "evidence quality moderate; strong"),
    ("Jaw dose (2.3):", "keep the mean jaw dose and the bone volume above 50 Gy as low as possible. No numerical limit is given."
     + refs(P(28733053, "MD Anderson 2017"), P(31364903, "Aarup-Kristensen 2019"), P(33402192, "Kubota 2021")), "evidence quality moderate; strong"),
    ("Dental assessment before RT (2.4.1, 2.5.1, 2.5.2):", "early dental assessment for every patient planned for therapeutic RT; teeth with a poor outlook inside the field are removed; the radiation oncologist arranges the visit and passes on the expected dose and start date.",
     "evidence quality moderate; strong"),
    ("Timing of extraction (2.4.2, 2.6):", "extract at least 2 weeks before RT, but defer the extraction rather than delay RT in a fast-growing tumour. An extraction that changes the bite is done before the mask is made."
     + refs(P(37856115, "Lee 2023"), P(35951468, "Shih 2024"), P(32738824, "Liao 2020")), "evidence quality moderate; strong"),
    ("Fluoride (2.7):", "daily prescription-strength topical fluoride for patients at risk of low salivary flow.", "evidence quality high; strong"),
    ("Modifiable risk factors (2.8):", "act on them before, during and after RT.", "evidence quality high; strong"),
], ASCO_SRC)

GL_MX = G("top", "Dental care after radiotherapy, diagnosis and treatment: ISOO-MASCC-ASCO Guideline 2024", [
    ("Definition (1.1):", "a lytic or mixed sclerotic bone lesion on imaging, and/or visibly exposed bone, and/or bone that can be probed through a pocket or fistula, at a site that had a therapeutic RT dose. No minimum duration is required.", "informal consensus; evidence quality low; strong"),
    ("Staging (1.3, 1.4):", "ClinRad system, recorded at every visit." + refs(P(38691822, "Watson 2024 (ClinRad)")), "evidence quality moderate; strong"),
    ("Reporting (1.5):", "standard terms and data elements when ORN cases are recorded.", "informal consensus; evidence quality low; strong"),
    ("Follow-up (1.6, 1.7):", "examination of the mouth and/or imaging at first assessment, then serial examination with imaging.", "evidence quality moderate; strong"),
    ("Dental work after RT (3.1, 3.2):", "look at the RT plan first; prefer alternatives to extraction and avoid implants in high-dose zones where possible.", "evidence quality moderate; strong"),
    ("Antibiotics and rinses (3.3, 3.4):", "oral antibiotics may be considered around invasive dental work in higher-risk patients; chlorhexidine or povidone-iodine rinses for slow healing.", "informal consensus; evidence quality low; weak"),
    ("Pentoxifylline + tocopherol around extractions (3.5):", "to be considered where the jaw had 50 Gy or more: pentoxifylline 400 mg twice daily and tocopherol 1000 IU once daily, from at least 1 week before to 4 weeks after the procedure."
     + refs(P(34753695, "Samani 2022"), P(36882364, "Paiva 2023")), "evidence quality low; weak"),
    ("Hyperbaric oxygen before extractions (3.6):", "not recommended as routine; may be offered where a substantial volume of the jaw had more than 50 Gy."
     + refs(P(30851351, "HOPON 2019")), "evidence quality low; weak"),
    ("Platelet-rich fibrin, photobiomodulation:", "no recommendation possible.", "insufficient evidence"),
    ("Pentoxifylline for established ORN (4.1):", "may be used in cancer-free patients with mild to severe ORN; most likely to help together with tocopherol, antibiotics and prednisolone."
     + refs(P(20638190, "Delanian 2011"), P(33385466, "Patel 2021"), P(31747060, "Dissard 2020")), "evidence quality moderate; weak"),
    ("Hyperbaric oxygen with surgery (4.2):", "may be used; benefit most likely in mild disease." + refs(P(34843843, "Forner 2022"), P(15520052, "Annane 2004")), "informal consensus; evidence quality low; weak"),
    ("Partial-thickness ORN, ClinRad I-II (5.1.1):", "surgery can start with a minor transoral procedure.", "evidence quality high; strong"),
    ("Defect size (5.1.2):", "defects under 2.5 cm may heal with local measures; larger ones are covered with vascularised tissue.", "evidence quality moderate; strong"),
    ("Full-thickness ORN, selected ClinRad II and all III, or failure of conservative treatment (5.2, 5.3):", "segmental resection with free flap reconstruction.", "evidence quality high; strong"),
    ("Reconstruction (5.4.1, 5.4.2):", "bone-containing free flap for a mandibular continuity defect (plate in selected cases); flap or obturator for a maxillary defect.", "evidence quality high; strong"),
    ("Flap type and margins (5.5, 5.6):", "free flap preferred to pedicled flap; resection margins planned on imaging and confirmed at operation.", "informal consensus; evidence quality low; strong"),
    ("Not fit for surgery (5.7.1, 5.7.2):", "symptom-directed care; removal of loose superficial sequestra can be added.", "informal consensus; evidence quality moderate; strong"),
    ("Complications of ORN (6.1, 6.2):", "assess at diagnosis and regularly until resolved.", "informal consensus; evidence quality low; strong"),
], ASCO_SRC)

DEFS = HTML("after:Overview",
    "<h4>Definition and staging now in use</h4>"
    "<p>The ORAL Consortium (69 experts, modified Delphi study) counted more than 9 published definitions and at least 16 classification systems; in its case review up to 76% of cases could not be classified with the existing systems. "
    "Its consensus definition (86% agreement) accepts clinical and/or radiographic signs of bone death after ionising radiation without active cancer at the site, and drops the minimum duration of exposed bone. " + C(39826846) + "</p>"
    "<p>ClinRad was built on 2732 consecutive patients treated with curative IMRT (45 Gy or more) in 2011-2017, of whom 219 (8%) had ORN. High-risk features: oral cavity or oropharynx primary, dose of 60 Gy or more, current or former smoking, stage III-IV periodontal disease; ORN rate 12.7% in the high-risk vs 3.1% in the low-risk group (P &lt; .001; AUC 0.71). " + C(38691822) + "</p>"
    + T("ClinRad stages", ["Stage", "Imaging", "Clinical signs"], [
        ["Minor bone spicules (not ORN)", "None, apart from superficial sequestra", "Loose superficial spicules"],
        ["0", "Necrosis confined to alveolar bone (lysis or sclerosis, widened periodontal ligament space, sockets that do not fill in)", "Intact mucosa"],
        ["1", "None, or as stage 0", "Exposed bone, or bone that can be probed"],
        ["2", "Necrosis reaching the basilar bone or the maxillary sinus", "Intact mucosa or exposed bone"],
        ["3", "Pathological fracture, orocutaneous fistula, or oro-antral or oro-nasal communication", "Any of the same"],
    ])
    + "<p>Agreement is still poor: 20 physicians staging 85 image sets from 30 patients reached AUC values of 0.79 to 0.98 for diagnosis, but median Fleiss kappa was only 0.22 (stage 0/1), 0.13 (stage 2) and 0.05 (stage 3). CT plus panoramic film was better than either alone. " + C(40320174) + "</p>"
    '<p class="src">Read at: ' + a(PMC + "PMC11500043", "Watson 2024, full text (PMC)") + "; " + a(PMC + "PMC12303726", "ORAL Consortium 2025, full text (PMC)") + "; "
    + a("https://pubmed.ncbi.nlm.nih.gov/40320174/", "Kaffey 2025, PubMed abstract") + "</p>")

INCID = S("after:Overview", "How often: incidence in the IMRT era", [
    X(38772792, "de Almeida-Silva 2024", "ORN after IMRT for oral cavity cancer", [
        "11 studies, 6 in the meta-analysis.",
        "Pooled ORN incidence 8% (95% CI 6-11). Certainty of evidence very low.",
        "Linked with ORN: postoperative RT, dose above 50 Gy, involvement of the mandible.",
        "Conclusion: IMRT alone is not enough to lower ORN rates in oral cavity cancer."], [META]),
    X(42631744, "de Carli 2026", "risk factors for ORN", [
        "27 observational studies, 10 pooled.",
        "Odds ratios: extraction after RT 8.38, oral cavity tumour 4.00, smoking 2.56, oropharyngeal tumour 2.35 (each p &lt; 0.0001), T4 1.98 and T2 1.78 (p = 0.0002). Good oral hygiene was protective (OR 0.40; p = 0.0057)."], [META]),
    X(43015994, "Le Guevelou 2026 (France)", "risk factors after photon RT", [
        "14 studies (1 prospective). ORN in 1.8% to 19.8%; median onset 8 to 40 months.",
        "Consistent risk factors: extraction before RT (particularly within 7 days of its start) and mandible V50 and V60. Resection of bone with its periosteum: HR 5.87. No study showed altered fractionation to be a risk factor. No data on immune checkpoint inhibitors."], [SYST]),
    X(42108397, "Wu 2026 (Taiwan)", "2D/3D RT vs IMRT/VMAT", [
        "6199 patients treated in 2006-2020.",
        "ORN in 278 (4.5%): 5.5% after 2D/3D RT vs 4.4% after IMRT/VMAT (no significant difference overall); in nasopharyngeal cancer 5.4% vs 1.6% (p = 0.006). Oral cavity 7.9%.",
        "Median latency 24 months (IQR 12-44). Adjusted HR for dental extraction 3.21, for advanced stage 1.66."], [COH]),
    X(41702133, "Kovarik 2026 (UK)", "oral cavity cancer only, radical or adjuvant RT", [
        "254 patients treated in 2010-2021.",
        "ORN in 57 (22.4%): floor of mouth 32.8%, lower gum 32.0%, buccal mucosa 30.0%, retromolar trigone 23.9%, tongue 12.8%.",
        "Independent risk factors: extraction after RT (P &lt; .001), rim resection (P = .027), ipsilateral neck irradiation (P = .045)."], [COH]),
    X(35933938, "Moring 2022 (Netherlands)", "postoperative IMRT for oral cavity cancer", [
        "227 patients treated in 2010-2018 and free of disease for more than 1 year; median follow-up 49 months.",
        "Mandibular ORN 15.9% at 3 years and 19.8% at 5 years.",
        "Independent predictors: smoking (HR 2.13, 95% CI 1.12-4.06) and mandible V60 (HR 1.02 per 1%, 95% CI 1.01-1.04). Active smokers with V60 of 40% or more: 1-year incidence 29% vs 6% in the others (p &lt; 0.01)."], [COH]),
    X(28608925, "Caparrotti 2017 (Canada)", "oropharyngeal cancer, definitive IMRT", [
        "1196 patients treated in 2005-2014, data collected prospectively.",
        "Actuarial ORN 3% at 1 year, 5% at 3 years, 7% at 5 years, with cases still appearing after 5 years.",
        "Independent predictors: smoking (HR 1.9, 95% CI 1.07-3.4) and T category (HR 1.78, 95% CI 1.02-3.1). Bisphosphonate use, cardiovascular disease and extraction before RT differed between cases and matched controls; mandible V50 and V60 (cm3) were associated with ORN."], [PROSP]),
    X(34665873, "OraRad (Treister 2022, USA)", "exposed bone in the first 2 years, NCT02057510", [
        "Prospective multicentre cohort; 572 patients examined before RT and every 6 months to 24 months.",
        "Exposed bone in 35 (6.1%), lasting more than 6 months in 7 of them; confirmed ORN in 18 (3.1%). Risk factors: extraction before RT (P = .008), higher dose (P = .039), tobacco (P = .048).",
        "Conclusion: exposed bone after RT is uncommon and mostly short-lived."], [PROSP]),
    X(42607809, "Gustave Roussy (Carpentier 2026, France)", "p16-positive vs p16-negative oropharyngeal cancer", [
        "990 patients, definitive RT or chemoradiotherapy, 2011-2023; median follow-up 51.5 months.",
        "ORN in 111. After adjustment p16-positive tumours carried a higher ORN risk (no difference in univariable analysis). Current smoking, alcohol, peripheral arterial disease and advanced T stage raised the risk; having no teeth before RT was protective."], [COH]),
], intro="Reported rates run from about 3% to more than 20%, depending on the primary site, surgery to the mandible, follow-up and definition.")

DOSE = S("after:Overview", "Dose to the mandible: NTCP models and constraints", [
    X(41642169, "PREDMORN consortium (Humbert-Vidan 2026)", "NTCP model for ORN of any grade, 8 institutions", [
        "Retrospective; 3928 patients, 622 with ORN. External validation in a matched cohort (58 patients) and a population-based cohort (2687 patients, 215 ORN).",
        "Predictors: D30% (dose to 30% of the mandible), V70Gy, extraction before RT and smoking. AUC 0.69 (matched) and 0.65 (population-based cohort), rising to 0.75 and 0.67 when limited to oropharyngeal and locally advanced laryngeal or hypopharyngeal cancer. Calibration was good.",
        "D30% for a risk under 5% in the population-based cohort: up to 26 Gy in smokers or after extraction, 43 Gy otherwise. Lower thresholds (under 10 Gy and under 20 Gy) came from the matched cohort, where cases are over-represented. V70Gy had a very small effect size.",
        ], [NTCP], more=[("full text (PMC)", PMC + "PMC12930408")], only=False),
    X(33965514, "van Dijk 2021 (MD Anderson, USA)", "NTCP model, ORN of any grade and grade IV", [
        "1259 patients treated in 2005-2015; ORN in 173 (13.7%), grade IV in 65 (5%).",
        "Best model: D30% plus extraction before RT; AUC 0.78 (validation 0.75) for any grade and 0.81 (validation 0.82) for grade IV.",
        "D30% for an ORN risk under 5%: below 42 Gy without and below 35 Gy with extractions before RT. For a risk of 1%: below 25 Gy and below 17 Gy. For grade IV: below 56 Gy and below 50 Gy.",
        "The model did poorly in oral cavity cancer (AUC 0.59)."], [NTCP], more=[("full text (PMC)", PMC + "PMC8906058")], only=False),
    X(28733053, "MD Anderson Symptom Working Group 2017 (USA)", "matched cases and controls, oropharyngeal cancer, IMRT", [
        "68 ORN cases and 131 controls; median follow-up 41 months, median time to ORN 16 months.",
        "Mean mandible dose 48.1 vs 43.6 Gy (p &lt; 0.0001); maximum dose not different. V35 to V73 all higher in cases.",
        "81% of ORN cases had both V44 of 42% or more and V58 of 25% or more. Proposed constraints: V44 below 42% and V58 below 25%, when tumour coverage allows."], ["Case-control study"]),
    X(36252636, "Lee 2022 (USA)", "historical constraint (D0.1cc &lt; 70 Gy) vs V44 &lt; 42%, V58 &lt; 25% and D0.5cc &lt; 70 Gy", [
        "174 patients with oropharyngeal cancer, VMAT, 2014-2020; 71 with the new constraints.",
        "V44 constraint met in 87% vs 62% (p &lt; 0.01) and V58 in 92% vs 73% (p &lt; 0.01), without higher mean doses to other organs.",
        "ORN: 7 cases with the old constraint (median follow-up 39 months) and 1 with the new ones (11 months); the difference was not significant."], [COH]),
    X(31364903, "Aarup-Kristensen 2019 (Denmark)", "66-68 Gy, mostly IMRT", [
        "1224 patients treated in 2007-2015; median follow-up 22 months.",
        "ORN in 56 (4.6%) after a median of 10.9 months; 90% within 37.4 months.",
        "Multivariable: mean mandible dose (HR 1.04 per Gy, 95% CI 1.01-1.07) and surgery or tooth extraction before RT (HR 2.09, 95% CI 1.1-3.98)."], [COH]),
    X(33402192, "Kubota 2021 (Japan)", "definitive or postoperative RT", [
        "616 patients treated in 2008-2018; median follow-up 40 months; ORN in 46 (7.5%), median onset 27 months.",
        "3-year ORN 2.5% with jaw V60 of 14% or less vs 8.6% above 14% (p &lt; 0.0001); V60 above 14% and oral or oropharyngeal primary were independent risk factors."], [COH]),
    X(22795804, "Tsai 2013 (USA)", "T1-2 oropharyngeal cancer, definitive RT", [
        "402 patients treated in 2000-2008; median follow-up 31 months. ORN in 30 (7.5%), 6 of them grade 4; median onset 8 months.",
        "Matched analysis (25 cases, 40 controls): V50 and V60 differed most, V50 most clearly (P = .02 adjusted)."], [COH]),
    X(40418387, "Leeder 2025 (Germany)", "RT or chemoradiotherapy", [
        "298 patients treated in 2012-2020; median follow-up 32.4 months; ORN in 20 (6.7%), 7.4% at 5 years.",
        "Independent predictors: mandible V50 (HR 1.05, p = 0.0015; best cut-off 25.4 cm3) and extraction after RT (HR 2.51, p &lt; 0.0001)."], [COH]),
    X(27240700, "Maesschalck 2016 (Switzerland)", "3D conformal RT vs IMRT, oropharyngeal cancer without surgery to the primary", [
        "145 vs 89 patients treated in 2002-2012.",
        "ORN 11% vs 10% (p = 1.0).",
        "Conclusion: no reduction with IMRT."], [COH]),
    X(28797468, "Moon 2017 (USA)", "oral cavity and oropharyngeal cancer", [
        "252 patients treated in 2009-2015. ORN in 14 (5.5%), median onset 8 months.",
        "3D conformal RT vs IMRT: HR 5.1 (p = 0.003); extraction before RT: HR 4.52 (p = 0.01); both remained significant in the multivariable analysis."], [COH]),
], intro="No randomised trial has tested a mandible constraint. The models agree that the volume receiving intermediate doses (35-60 Gy) matters, not just the hot spot. " + wiki("Head_&_Neck/RT_Technique", "RT technique in head and neck cancer") + ".")

PROT = S("after:Overview", "Protons, hypofractionation, brachytherapy and reirradiation", [
    X(41391462, "Proton vs photon phase III trial (Frank 2026, USA)", "IMPT vs IMRT, 70 Gy in 33 fractions with systemic therapy, stage III-IV oropharyngeal cancer", [
        "Randomised phase III, non-inferiority; 440 patients, median follow-up 3.2 years.",
        "Grade 3 osteoradionecrosis in 1 of 160 patients (1%) treated with IMPT vs 2 of 136 (1%) with IMRT (per-protocol population). Lower grades were not reported in the table.",
        "Survival and other toxicity: " + wiki(GRP, "Proton therapy in head and neck cancer") + "."], ["Randomised phase III"], more=[("full text (PMC), table 2", PMC + "PMC12812248")], only=False),
    X(38035508, "Chiu 2024", "ORN after proton therapy", [
        "22 articles, 17 studies pooled.",
        "Pooled rate of grade 3 or higher ORN 1% (95% CI 1-3). No difference between IMPT and 3D conformal protons (p = 0.15)."], [META]),
    X(41296362, "Yang 2026 (USA)", "protons vs IMRT, oropharyngeal cancer", [
        "1564 consecutive patients treated in 2013-2023 (175 protons, 1389 IMRT).",
        "ORN of any grade at 3 years 6.36% after protons vs 2.69% after IMRT (HR 2.62, 95% CI 1.39-4.93); adjusted HR 2.92 (95% CI 1.55-5.50). Grade 3 or higher in 0.67%, not different by modality.",
        "The authors call the result exploratory. In postoperative oral cavity cancer the same group found no difference: 3-year ORN 9.6% after IMRT vs 11.4% after protons (479 patients; P = 0.550). " + C(40782527)], [COH]),
    X(28549794, "MD Anderson (Zhang 2017, USA)", "IMPT vs IMRT, oropharyngeal cancer", [
        "584 patients treated in 2011-2014 (50 IMPT, 534 IMRT); median follow-up 33.8 months.",
        "Mean mandible dose 25.6 vs 41.2 Gy (P &lt; 0.001); ORN 2% vs 7.7%."], [COH]),
    X(42624220, "Chen 2026 (USA)", "biological effect of protons in the mandible", [
        "335 patients treated with scanned protons matched to 335 of 931 treated with VMAT.",
        "Empirical RBE for ORN 1.61 at 40, 1.30 at 50 and 1.13 at 60 Gy (RBE), that is above 1.1 at moderate doses. An earlier analysis of the same patients gave 1.58, 1.34 and 1.24. " + C(35311159),
        "The authors ask for prospective validation of the derived dose limits."], [COH]),
    X(37659662, "Verduijn 2023 (Netherlands)", "SBRT boost vs conventional IMRT, oropharyngeal cancer", [
        "334 patients. ORN of grade 2 or higher in 32 (9.6%).",
        "Equivalent uniform dose (alpha/beta 0.85 Gy, a = 8) predicted ORN across both schedules (AUC 0.71), with extraction before RT (SHR 2.34; p = 0.012) and mandible volume.",
        "Conclusion: DVH limits from conventional fractionation cannot be applied directly to hypofractionated treatment."], [NTCP]),
    X(41685200, "HYDRA (Gunsch 2026, Netherlands; NCT05364411)", "20-fraction schedule (59 Gy to the gross tumour, 40 Gy elective), oropharynx and hypopharynx", [
        "Phase I; planned safety analysis of the first 10 photon patients, median follow-up 10.6 months.",
        "One dose-limiting toxicity, which was an osteoradionecrosis; no other late toxicity of grade 3 or higher. The trial continued."], ["Phase I"]),
    X(32941955, "GEC-ESTRO head and neck group (Garcia-Consuegra 2021)", "surgery and adjuvant HDR brachytherapy", [
        "227 patients treated in 2000-2018. ORN in 13 (5.7%), after a mean of 26.2 months.",
        "In patients not irradiated before, a total physical dose above 61 Gy to 2 cm3 of mandible gave a 20-fold higher ORN risk; the group advises keeping D2cm3 to 61 Gy. More: " + wiki("Head_&_Neck/Brachytherapy", "Brachytherapy") + "."], [COH]),
    X(42999878, "Fritz 2026", "ORN after reirradiation", [
        "62 studies (14 prospective), 3278 patients; median follow-up 26 months.",
        "Pooled ORN incidence 3.6% (95% CI 2.8-4.6), 4.0% (95% CI 3.0-5.3) in patients evaluable for late effects. Higher in series with more adjuvant reirradiation (P = .01); dose, modality and interval were not predictive."], [META]),
    X(34202135, "Embring 2021 (Sweden)", "cumulative dose after reirradiation", [
        "54 patients reirradiated in 2011-2017.",
        "Near-maximum cumulative dose to bone predicted ORN (AUC 0.74, 95% CI 0.52-0.95), cut-off 119 Gy (sensitivity 1.00, specificity 0.52).",
        "A 2026 check of the image registrations found an uncertainty under 4 Gy (EQD2) in most cases, with large outliers. " + C(41541570)], [COH]),
])

EXTR = S("after:Overview", "Tooth extraction before radiotherapy", [
    X(33685773, "Beaumont 2021", "extraction before vs after RT", [
        "24 studies.",
        "Pooled ORN 5.5% (95% CI 2.1-10.1) with extraction before RT (21 studies) and 5.3% (95% CI 2.9-8.2) with extraction after RT (21 studies); p = 0.73. Heterogeneity was very high."], [META]),
    X(35713725, "Normando 2022", "extraction before vs during or after RT", [
        "28 observational studies, 27 pooled.",
        "Extraction after RT carried a higher ORN risk (OR 1.98, 95% CI 1.17-3.35; p = 0.01).",
        "Conclusion: extraction should be done before RT."], [META]),
    X(35985883, "Urquhart 2022", "dental procedures before RT vs none", [
        "22 observational studies.",
        "Extraction before RT vs no extraction: relative risk of ORN 1.55 (95% CI 0.85-2.86), hazard ratio 3.19 (95% CI 0.99-10.31), both unadjusted and of very low certainty."], [META]),
    X(35029717, "Balermpas 2022", "extraction and ORN in IMRT series", [
        "7 studies, 875 patients; ORN in 28 (3.2%).",
        "Risk ratio 0.18 (95% CI 0.04-0.74; p = 0.031) in favour of extraction before rather than after IMRT, but the prediction interval included 1.",
        "Conclusion: not proven; weigh extraction against a delay in starting treatment."], [META]),
    X(32531873, "Lajolo 2021", "ORN at sites extracted before RT", [
        "8 studies, 494 patients: 16 ORN, pooled incidence 2.2% (95% CI 0.6-3.9), all in the mandible.",
        "The companion review of extractions during or after RT found 5.8% (95% CI 2.3-9.4) in 462 patients. " + C(34830954)], [META]),
    X(42500079, "Liu 2026", "interval from extraction to RT", [
        "8 retrospective cohorts, 47,527 patients, 2863 ORN.",
        "No association between timing and ORN overall (OR 0.99, 95% CI 0.67-1.47; I2 = 92%). In Western cohorts the risk was higher with an interval under 7 days (OR 3.07, 95% CI 1.52-6.21) or under 14 days (OR 2.01, 95% CI 1.10-3.68)."], [META]),
    X(37856115, "Princess Margaret (Lee 2023, Canada)", "879 patients with extraction before curative RT", [
        "Treated in 2011-2018.",
        "847 (96.3%) healed; 16 (1.8%) had minor bone spicules and 16 (1.8%) ORN. Mean interval from extraction to RT 11.9 days in healed patients vs 7.1 days in those with ORN (difference 4.8 days, 95% CI 2.6-7.1).",
        "Conclusion: ORN was linked with extraction within 7 days of RT but is rare; RT should not be delayed when that might compromise tumour control."], [COH]),
    X(35951468, "Taiwan national cohort (Shih 2024)", "extraction less than 2 weeks before RT vs 2-8 weeks before vs others", [
        "24,353 patients treated in 2011-2017.",
        "Extraction within 2 weeks of RT did not raise the ORN risk. Dose of 60 Gy or more, chemotherapy, tumour excision, mandibulectomy, extraction after RT, hyperlipidaemia and oral cavity cancer did.",
        "An earlier national cohort of 5062 patients found no higher risk with extraction 1-7 days before RT than 8-21 days before (HR 0.734; P = .312). " + C(32738824)], [REG]),
    X(41816918, "Moharrami 2026 (Canada)", "estimated effect of extraction before RT (causal machine learning)", [
        "2466 patients, 810 with extraction before RT; ORN in 183.",
        "No average effect: difference in restricted mean time free of ORN -0.26 months (95% CI -0.68 to 0.17). The effect ranged from harm to benefit; patients with poor performance status or stage III-IV periodontal disease gained most."], [COH]),
    X(38591808, "Rupe 2024 (Italy; NCT04009161)", "extraction before RT, sockets contoured on the plan", [
        "Prospective; 156 patients, 610 extractions, mean follow-up 567 days.",
        "ORN in 4 patients (2.6%; 0.7% of extractions). Associated with osteotomy (OR 21.9, 95% CI 2.17-222.2) and dose at the socket (OR 1.1, 95% CI 1-1.15; p = 0.05)."], [PROSP]),
    X(37236706, "OraRad, tooth level (Lalla 2023, USA)", "which teeth fail or expose bone", [
        "572 patients, prospective multicentre cohort.",
        "Exposed bone was more likely where a hopeless tooth had been left in place (risk ratio 18.7; P = .0002) or the pocket was 6 mm or deeper (5.4; P = .003).",
        "Tooth failure at 2 years 17.8% (95% CI 14.3-21.3) in the whole cohort, higher with lower salivary flow and poor hygiene. " + C(34879248)], [PROSP]),
    X(34775180, "Canadian dental oncology consensus (Watson 2021)", "which teeth to extract before RT (modified Delphi)", [
        "32 dental oncologists, three rounds and a meeting.",
        "Dose at which they would extract teeth as prevention: 60 Gy in the mandible, 70 Gy in the maxilla. Teeth with periodontal disease and mandibular molars were most often advised for extraction; third molars only if symptomatic and with time to heal."], ["Expert consensus"]),
], intro="No randomised trial has compared extraction with keeping the teeth, or one interval with another. All pooled data are observational and confounded by the state of the teeth.")

POST = S("after:Overview", "Tooth extraction after radiotherapy: prevention other than hyperbaric oxygen", [
    X(38396363, "Quah 2024", "adjuncts at extraction in irradiated patients", [
        "29 studies, 1520 patients.",
        "Pooled ORN rate: hyperbaric oxygen 4.6%, pentoxifylline-tocopherol 3.4%, antibiotics 3.8%, no adjunct 17.6%. In direct comparisons hyperbaric oxygen was not significantly better than no adjunct (OR 0.27) or antibiotics (OR 0.57).",
        "Conclusion: antibiotics may be the most cost-effective choice."], [META]),
    X(31745986, "Cochrane review 2019 (El-Rabbany)", "any measure to prevent ORN", [
        "4 randomised trials, 342 patients, all at high risk of bias; certainty very low throughout.",
        "Platelet-rich plasma in sockets before RT: OR 3.32 (95% CI 0.58-19.09). Hyperbaric oxygen plus surgery vs antibiotics (Marx trial): RR 0.18. Hyperbaric oxygen before implants: RR 3.00 (95% CI 0.14-65.16). High-fluoride toothpaste vs fluoride gel: no ORN in either arm.",
        "HOPON was not included."], ["Cochrane review"]),
    X(32701929, "Palma 2020 (Brazil)", "leukocyte- and platelet-rich fibrin vs nothing in the socket, extraction after RT", [
        "Randomised; 23 patients (11 vs 12), all with antibiotics; followed for up to 180 days.",
        "No ORN in either arm; no difference in pain."], ["Randomised"]),
    X(40257593, "Macedo 2025 (Brazil)", "advanced platelet-rich fibrin vs clot, extraction after RT", [
        "Randomised by socket; 30 patients, 134 extractions (67 vs 67); followed for up to 120 days.",
        "No ORN in either arm; no difference in pain or healing.",
        "A 2026 systematic review found only these two trials, both underpowered, and none before RT. " + C(43020798)], ["Randomised"]),
    X(21782389, "Batstone 2012 (Australia)", "platelet-rich plasma vs nothing, extraction before RT", [
        "Randomised, double-blind, each patient as own control; 22 patients with bilateral RT, followed for 5 years.",
        "ORN in 3 patients (14%); no benefit of platelet-rich plasma for ORN, pain or healing."], ["Randomised"]),
    X(34753695, "Samani 2022 (UK)", "pentoxifylline + vitamin E around extractions", [
        "219 patients, 1079 extractions, 2009-2020.",
        "ORN in 12 patients (5.5%), 1.6% of teeth. Patients who took the drugs 3.4% vs 11.5% without (P &lt; .03)."], [RETRO]),
    X(36882364, "Paiva 2023", "pentoxifylline-tocopherol before extraction", [
        "4 studies, 387 patients, 1871 teeth. ORN in 12 patients (3.1%) and 0.9% of teeth.",
        "Conclusion: evidence is insufficient to promote it. No randomised trial exists."], [SYST]),
    X(27086489, "Taiwan national cohort (Kuo 2016)", "extraction after RT", [
        "1759 patients, mean follow-up 3.02 years.",
        "Moderate to severe ORN 5.17% with vs 0.97% without extraction after RT; 2.4% with up to 5 teeth removed vs 12.1% with more than 5 (p &lt; 0.0001)."], [REG]),
    X(38918259, "Kovarik 2024 (UK)", "is there a safe period for extraction?", [
        "1608 patients; ORN in 141 (8.8%), median 9 months after RT.",
        "No safer time for dental work after RT could be identified; after mandibulectomy the risk peaked at 12-18 months."], [COH]),
    X(21115324, "Nabil 2011", "extraction in irradiated patients", [
        "19 articles. ORN after extraction 7%; 4% with prophylactic hyperbaric oxygen, 6% with antibiotics.",
        "Highest risk: mandibular teeth inside a field given more than 60 Gy."], [SYST]),
])

HBO_RCT = S("after:Randomized", "Hyperbaric oxygen: later randomised data", [
    X(34843843, "DAHANCA-21 and NWHHT2009-1 (Forner 2022)", "surgical removal of necrotic bone with vs without hyperbaric oxygen (30 sessions before and 10 after, 243 kPa, 90 min), mandibular ORN", [
        "Two randomised multicentre trials analysed together; 97 patients enrolled (registered target of DAHANCA-21 alone: 114), 65 in the intention-to-treat analysis; 33% dropped out. Primary endpoint: healing at 1 year.",
        "Healed 70% (21/30) with vs 51% (18/35) without hyperbaric oxygen; not significant. Dry mouth, unstimulated saliva and dysphagia improved more with it, also without reaching significance.",
        "Conclusion: no significant improvement, but the study was underpowered (type II error possible)."], ["Randomised"], more=[("ClinicalTrials.gov NCT00760682 (planned size)", "https://clinicaltrials.gov/study/NCT00760682")]),
    X(16996783, "Schoen 2007 (Netherlands)", "dental implants in the irradiated mandible, antibiotics with vs without hyperbaric oxygen", [
        "Randomised; 26 patients (13 vs 13); 1 year after loading.",
        "Implant survival 85.2% with vs 93.9% without hyperbaric oxygen (8 vs 3 implants lost). ORN in one patient, in the hyperbaric arm. Oral function and quality of life improved equally.",
        "The Cochrane review of 2013 found this trial alone and rated the evidence very low. " + C(24085641)], ["Randomised"]),
    E("The trials above, checked against their abstracts", "HOPON, ORN96 and Marx 1985", [
        "HOPON: 144 randomised but only 100 analysed for the primary endpoint; odds ratio 1.13 (95% CI 0.14-8.92; P = 1); more patients dropped out of the hyperbaric arm. " + C(30851351),
        "ORN96: recovery at 1 year 6 of 31 (19%) with hyperbaric oxygen vs 12 of 37 (32%) with placebo; relative risk 0.60 (95% CI 0.25-1.41; P = .23). " + C(15520052),
        "Marx 1985: ORN 5.4% vs 29.9% (P = .005), all extractions in the irradiated mandible. The control rate is five times that of HOPON (5.7%). " + C(3897335),
    ], read=R(30851351, 15520052, 3897335), tags=["Randomised", ABS]),
])

HBO_REV = S("after:Review", "Hyperbaric oxygen: meta-analyses and recent cohorts", [
    X(37585677, "Cochrane review 2023 (Lin)", "hyperbaric oxygen for late radiation tissue injury, all sites", [
        "18 randomised trials, 1071 participants (search to January 2022).",
        "Resolution or clear improvement: RR 1.39 (95% CI 1.02-1.89; 5 trials, 468 patients; low certainty). Wound breakdown after head and neck soft tissue surgery: RR 0.24 (95% CI 0.06-0.94; 2 trials; low certainty). Pain in ORN at 12 months: mean difference -10.72 (95% CI -18.97 to -2.47; 2 trials; moderate certainty). Death at 1 year: RR 0.93 (95% CI 0.47-1.83).",
        "Harms: reduced visual acuity RR 4.03 (95% CI 1.65-9.84), usually temporary; ear barotrauma RR 9.08 (95% CI 2.21-37.26) when controls had no sham pressurisation.",
        "Conclusion: use in selected patients may be justified; the trials are small and flawed. The 2016 version had stated that it appeared to lower ORN after extraction; HOPON came later. " + C(27123955)], ["Cochrane review"]),
    X(34859629, "Yin 2021 (China)", "hyperbaric oxygen for established ORN of the jaws", [
        "4 randomised trials and 7 cohort studies.",
        "Added to surgery and antibiotics: RR 1.16 (95% CI 0.86-1.58). Against antibiotics: RR 0.83 (95% CI 0.63-1.09). Neither significant."], [META]),
    X(40097107, "Geckil 2025", "hyperbaric oxygen, surgery, or both (single-arm pooled rates)", [
        "Success 69% (95% CI 47-85) with both, 38% (95% CI 20-61) with hyperbaric oxygen alone, 36% (95% CI 19-58) with surgery alone; both vs surgery alone p = 0.008.",
        "These are indirect comparisons of separate series; the randomised data above did not reach significance."], [META]),
    X(41167736, "LaBanc 2026 (USA)", "free flap surgery for advanced mandibular ORN with vs without hyperbaric oxygen", [
        "311 patients (131 vs 180) at one centre.",
        "Complete flap failure 4 vs 2, non-union 10 vs 14, exposed plate 7 vs 8; no differences."], [COH]),
    X(43197222, "Castellon (Aguilar-Ayala 2026, Spain)", "20 years of hyperbaric oxygen, no comparison group", [
        "220 patients (120 treated for ORN, 100 as prevention).",
        "Favourable outcome at discharge in 80.6% (79/98) and 91.7% (88/96). The authors state that this is not evidence of effectiveness."], [RETRO]),
])

PENTO = S("after:Review", "Pentoxifylline, tocopherol and clodronate (PENTO, PENTOCLO)", [
    X(42976940, "Woliansky 2026", "PENTOCLO for established ORN", [
        "6 observational studies, 303 patients (192 on PENTOCLO); risk of bias serious to critical, no untreated controls.",
        "Median time to complete mucosal healing 9.0 months (IQR 6.0-28.0; 99 patients from 3 studies); unhealed 70.7% at 6 and 6.3% at 36 months. Complete healing from 35.2% to 100% across studies.",
        "Conclusion: healing trajectories only; randomised trials are needed."], [META]),
    X(30205911, "Kolokythas 2019", "pentoxifylline-tocopherol", [
        "7 studies, 211 patients: 126 recovered or improved enough to need nothing further, 60 unchanged, 15 progressed, 10 lost to follow-up.",
        "Another meta-analysis on this question (Oral Surg Oral Med Oral Pathol Oral Radiol 2020) has been retracted and is not used here."], [META]),
    X(40708048, "RAPTOR (Shaw 2025, UK; ISRCTN34217298)", "PENTOCLO for 12 months plus standard care vs standard care, mandibular ORN", [
        "Open-label randomised phase II; target 120 patients; primary endpoint time to healing without surgery. The first randomised trial of PENTOCLO in this setting.",
        "Recruitment ran from April 2023 to April 2026 and is closed; no results posted."], [RP2, "No results yet"], more=[("ISRCTN registry", "https://www.isrctn.com/ISRCTN34217298")]),
    E("Registry report NCT02368457 (Spain)", "pentoxifylline 800 mg and tocopherol 1000 IU daily vs no drug, mandibular ORN", [
        "Randomised, open label; 24 patients (12 vs 12). Results on ClinicalTrials.gov only; no publication found.",
        "Mean exposed bone at 9 months 10 mm2 (range 8-12) with the drugs vs 15 mm2 (10-20) without; no statistical test posted. The registered start and completion dates are the same month, so the record needs caution.",
    ], read=[("ClinicalTrials.gov results", "https://clinicaltrials.gov/study/NCT02368457")], tags=["Randomised", "Registry results only"]),
    X(20638190, "Delanian 2011 (France)", "PENTOCLO for refractory mandibular ORN", [
        "Phase II; 54 eligible patients, mostly after failed surgery and hyperbaric oxygen. Pentoxifylline 800 mg, vitamin E 1000 IU, clodronate 1600 mg 5 days a week, alternating with prednisone and ciprofloxacin 2 days a week.",
        "Exposed bone reduced by 42% at 2, 77% at 6 and 92% at 12 months; complete recovery in all, after a median of 9 months.",
        "The first phase II trial had complete recovery in 16 of 18 patients (89%). " + C(15641107)], [SA2]),
    X(31747060, "Pentoclauvergne (Dissard 2020, France)", "PENTOCLO", [
        "Prospective multicentre; 27 patients. Exposed bone reduced by 55% at 6 and 92% at 24 months; 76.5% of those who completed treatment were cured, at a mean of 9.6 months."], [PROSP]),
    X(33385466, "Patel 2021 (UK)", "PENTO or PENTOCLO without surgery or hyperbaric oxygen", [
        "169 patients. ORN healed in 54.4% after a mean of 12.9 months.",
        "PENTO did better than PENTOCLO (p = 0.0001; not randomised). Healing was less likely with more severe ORN (p &lt; 0.0001) and with infection."], [RETRO]),
    X(31987975, "Placebo-controlled trial in plexopathy (Delanian 2020, France)", "PENTOCLO vs triple placebo, radiation plexopathy (not ORN)", [
        "Randomised, double-blind; 59 patients. The only placebo-controlled trial of the triple combination read here.",
        "No benefit on the neurological score at 18 months (median 10 vs 9). An excess of arterial stenosis was seen in the active arm."], ["Randomised"]),
    X(29249017, "Teriparatide (Cha 2018, Korea)", "refractory ORN", [
        "Two patients with tongue cancer healed after 4-6 months of treatment. No larger study was found; the drug carries a theoretical osteosarcoma risk in irradiated bone."], ["Case reports"]),
    X(43193718, "Statins (Zadik 2026, Israel)", "ORN in patients on a statin for dyslipidaemia vs not", [
        "199 patients with 40 Gy or more to the jaws. ORN 15.0% (9/60) vs 10.8% (15/139); adjusted OR 1.09 (95% CI 0.43-2.78). Too few events to exclude a benefit."], [COH]),
], intro="No randomised trial of PENTO or PENTOCLO for osteoradionecrosis has been published in a journal so far; RAPTOR has finished recruiting.")

SURG = S("after:Review", "Surgery", [
    X(43020721, "Dhaif 2026", "free flap reconstruction for ORN of the head and neck", [
        "30 studies, 851 patients, 896 flaps; mean follow-up 35.8 months; evidence very low certainty.",
        "Pooled flap failure 10% (95% CI 8-13); ORN recurrence 6% (95% CI 4-9)."], [META]),
    X(39580338, "Farsi 2025", "free flap by donor site, mandibular ORN", [
        "19 studies, 397 patients, 424 flaps. Complications 22.5% (95% CI 16.5-28.4).",
        "Failure lowest with the fibula (3.3%) and highest with the iliac crest (11.9%)."], [META]),
    X(38750124, "Kostares 2024", "total flap failure, mandibular ORN", [
        "46 studies, 1292 patients, 1344 flaps. Total failure 3.1% (95% CI 1.3-5.4)."], [META]),
    X(42283521, "Khabaz-Saberi 2026", "vascularised soft tissue flap without segmental resection, Notani I-II", [
        "14 retrospective series, 207 patients; no comparative study.",
        "ORN resolved in 95.2% (95% CI 91.3-97.4); flap failure 3.4% (95% CI 1.6-6.8)."], [SYST]),
    X(37261824, "Arianpour 2023 (USA)", "anterolateral thigh fascia lata rescue flap", [
        "43 patients, 52 ORN sites (Notani I 24%, II 46%, III 30% of those staged).",
        "ORN arrested in 50 of 52 (96.2%); estimated 93.1% at 5 years. Major complication rate 1.9%."], [RETRO]),
    X(41620330, "Melbourne (Kagan 2026, Australia)", "debridement vs segmental mandibulectomy", [
        "36 patients, 81% Notani III; 46 debridements and 13 segmental resections.",
        "Lasting relief in 13% after debridement vs 62% after segmental resection (OR for healing 10.7; P &lt; 0.001)."], [RETRO]),
    X(39404093, "Shah 2025", "anterior and central skull base ORN", [
        "13 studies. Resolution with conservative treatment in 8 of 197 (4.1%), with surgery in 135 of 188 (71.8%), and in 91.2% when vascularised tissue was used.",
        "In a review of 359 patients with skull base ORN after nasopharyngeal cancer, carotid blowout was the commonest cause of death (45.9%). " + C(40445072)
        + " A third review (593 patients, all skull base sites) found fewer deaths with free flaps than with conservative treatment (p &lt; 0.01). " + C(40344473)], [META]),
], intro="No randomised trial has compared operations, or surgery with medical treatment.")

IMPL = S("after:Review", "Dental implants and bone-modifying drugs", [
    X(34401944, "Toneatti 2021", "implants in irradiated vs non-irradiated patients", [
        "660 patients, 425 irradiated; 2602 implants.",
        "Implant survival 91.9% in irradiated (mean 39.8 months) vs 97% in non-irradiated patients (37.7 months). ORN in 11 irradiated patients (3%)."], [META]),
    X(37851170, "Camolesi 2023", "5-year implant survival", [
        "19 studies; 3 in the 5-year meta-analysis.",
        "93.13% (95% CI 87.20-99.06) in irradiated vs 98.52% (95% CI 97.56-99.48) in non-irradiated bone."], [META]),
    X(43082411, "Robbins 2026", "dose at the implant site", [
        "48 studies; fewer than 15% reported the dose at the implant itself.",
        "Outcomes were worse above 50 Gy at the implant site and worse still above 60 Gy."], [SYST]),
    X(23742098, "Claudy 2015", "implants 6-12 months vs more than 12 months after RT", [
        "10 observational studies. Failure RR 1.34 (95% CI 1.01-1.79) with the earlier placement; 1.08 (95% CI 0.77-1.52) after leaving out one study."], [META]),
    E("Bisphosphonates and denosumab", "patients with head and neck RT", [
        "In the Caparrotti cohort (above) bisphosphonate use was more common in patients with ORN than in matched controls, and the authors list it as a modifiable risk factor. " + C(28608925),
        "No randomised data or meta-analysis on antiresorptive drugs and ORN was found; most ORN studies exclude patients who take them.",
    ], read=R(28608925), tags=[COH, ABS]),
])

# ================================================================== CAROTID ARTERY
SVS_URL = "https://www.angiolsurgery.org/society/organisations/esvs/guidelines/Society%20for%20Vascular%20Surgery%20clinical%20practice%20guidelines%20%20for%20management%20of%20extracranial%20cerebrovascular%20disease%20January%202022.pdf"
ACC_URL = "https://www.acc.org/Latest-in-Cardiology/Articles/2025/08/18/12/52/Radiation-Induced-Carotid-Artery-Stenosis-and-Afferent-Baroreflex-Failure"

SCREEN_GL = G("top", "Carotid screening after neck radiotherapy: what the guidelines say (they disagree)", [
    ("Society for Vascular Surgery 2022, for screening:", "in selected asymptomatic patients at higher risk of carotid stenosis, screening is suggested, particularly if they would accept a carotid operation or stent.", "grade 2B"),
    ("Society for Vascular Surgery 2022, neck RT:", "previous neck RT alone is not a reason to screen an asymptomatic patient who meets none of the guideline's other high-risk criteria. The text judges the evidence insufficient for routine screening after RT.", "remark under recommendation 4.2"),
    ("Society for Vascular Surgery 2022, no risk factors:", "no routine screening of people without cerebrovascular symptoms or significant risk factors.", "grade 1B"),
    ("International Cardio-Oncology Society 2021:", "after neck RT, listen for carotid bruits at each examination, screen for asymptomatic plaque with ultrasound and look for carotid calcification on existing CT scans. First ultrasound as early as 1 year after RT in higher-risk patients (dose and cardiovascular risk), then every 3 to 5 years."
     + refs(P(11773180, "Dorresteijn 2002"), P(27681754, "Arthurs 2016")), "expert consensus, \"is recommended\"; no levels of evidence given"),
    ("European Society of Cardiology 2022:", "carotid ultrasound for asymptomatic patients who had head and neck RT, starting 5 years after treatment and repeated every 5-10 years (as summarised in a companion article).", "class and level not read"),
    ("American Head and Neck Society 2022:", "consider carotid ultrasound every 2-5 years after RT (as quoted by the American College of Cardiology).", "consensus statement"),
    ("Children's Oncology Group:", "carotid ultrasound 10 years after neck RT of 40 Gy or more (as quoted by the Childhood Cancer Survivor Study).", "long-term follow-up guideline"),
], C(34153348) + " " + C(34604797) + " ESC: " + C(36017568) + " AHNS: " + C(35155786) + " Children: " + C(39388304)
    + " Read at: " + a(SVS_URL, "SVS guideline (PDF)") + "; " + a(PMC + "PMC8463721", "ICOS statement (PMC)") + "; " + a(PMC + "PMC10316349", "ESC guideline in focus (PMC)") + "; "
    + a(ACC_URL, "ACC expert analysis, 2025") + "; " + a("https://pubmed.ncbi.nlm.nih.gov/39388304/", "PubMed abstract (childhood cancer)")
    + ". No trial has shown that screening after neck RT lowers the stroke rate.")

STROKE_META = S("top", "Stroke after head and neck radiotherapy: meta-analyses", [
    X(41391200, "Ayoo 2026 (Canada)", "RT vs surgery, and RT vs the general population", [
        "50 studies.",
        "Ischaemic stroke 8.98 per 1000 person-years (95% CI 4.66-17.30) after RT. Risk vs patients treated with surgery HR 1.33 (95% CI 1.21-1.45); vs the general population HR 1.29 (95% CI 1.13-1.47).",
        "Carotid stenosis in 0% to 40% across studies.",
        "Conclusion: risk is raised; its size in the IMRT era is not known."], [META]),
    X(40192021, "Liew 2025 (Singapore)", "reconstructed individual patient data", [
        "15 studies, 2,295,447 people.",
        "Stroke in survivors: 10% at 10 years and 15% at 15 years, about 1% a year.",
        "Patients vs healthy controls HR 1.45 (95% CI 1.27-1.65). RT alone vs surgery alone HR 1.66 (95% CI 1.35-2.03; I2 0%). Any RT vs none HR 1.47 (95% CI 1.29-1.68). Definitive chemoradiotherapy vs definitive surgery HR 1.28 (95% CI 1.09-1.49)."], [META]),
    X(39943713, "Vasudevan 2025 (USA)", "all head and neck cancer treatments", [
        "69 studies, 258,850 patients.",
        "Cumulative stroke incidence 4.1% (95% CI 3.3-5.0); after RT 3.8% (median 36 months to the event), after chemoradiotherapy 4.9% (45 months). HR vs general population 1.69 (95% CI 1.24-2.31).",
        "Risk factors: age over 65 (HR 2.17), hypertension (1.75), diabetes (1.71). Stroke mortality 14.5% in reports from 2010-2024."], [META]),
    X(35719982, "Lin 2022 (Taiwan)", "cerebrovascular disease after neck RT", [
        "22 observational studies.",
        "Neck RT: HR 3.97 (95% CI 2.89-5.45). About 26% (95% CI 22-31) of irradiated patients had a carotid narrowing above 50%.",
        "The estimate is much higher than in the later meta-analyses above; the authors note marked heterogeneity between studies."], [META]),
    X(30930843, "Huang 2019", "RT vs no RT, all cancers", [
        "12 retrospective studies, 57,881 patients.",
        "Stroke RR 2.09 (95% CI 1.45-3.16) overall; head, neck, brain or nasopharyngeal cancer RR 2.16 (95% CI 1.16-3.16)."], [META]),
    X(19171403, "Scott 2009 (USA)", "neck RT vs none", [
        "5 reports. Crude rate of cerebrovascular events 2.6% (66 of 2567) vs 0.29% (12 of 4119); OR 9.0 (95% CI 4.9-16.7), unadjusted.",
        "Supraclavicular RT: a significant risk appeared unlikely."], ["Pooled analysis"]),
], intro="No randomised trial of radiotherapy vs surgery has reported stroke as an endpoint; all comparisons are observational. Pooled hazard ratios for RT vs surgery are 1.3 to 1.7, but a large recent national cohort (Taiwan, below) found no excess over surgery.")

STROKE_COH = S("top", "Stroke after head and neck radiotherapy: population studies, including radiotherapy vs surgery", [
    X(35244679, "Taiwan Cancer Registry (Yeh 2022)", "RT vs surgery alone", [
        "41,266 patients treated in 2007-2016; median follow-up 3.9 years; 1407 ischaemic strokes.",
        "Standardised incidence ratio vs the general population 1.37 (95% CI 1.30-1.44). RT vs surgery alone: adjusted HR 0.96 (95% CI 0.83-1.10).",
        "Conclusion: the excess is in all head and neck cancer patients, not only after RT."], [REG]),
    X(27681754, "Ontario (Arthurs 2016, Canada)", "surgery alone vs RT alone vs any RT", [
        "14,069 patients treated in 1990-2010.",
        "Ischaemic stroke in 5% after surgery, 8% after RT alone, 6% after any RT. Adjusted HR vs surgery 1.70 (95% CI 1.41-2.05) for RT alone, 1.46 (95% CI 1.23-1.73) for any RT."], [REG]),
    X(18725647, "SEER-Medicare (Smith 2008, USA)", "RT alone vs surgery + RT vs surgery, age over 65", [
        "6862 patients diagnosed in 1992-2002.",
        "10-year cerebrovascular events 34% vs 25% vs 26% (P &lt; .001). RT alone vs surgery HR 1.50 (95% CI 1.18-1.90); surgery + RT vs surgery not different (P = .60). Cardiac events, used as control, did not differ.",
        "Conclusion: excess after definitive but not after postoperative RT."], [REG]),
    X(23595858, "SEER (Swisher-McClure 2014, USA)", "early glottic cancer, RT vs surgery", [
        "Fatal stroke at 15 years 2.8% (95% CI 2.3-3.4) after RT vs 1.5% (95% CI 0.8-2.3) after surgery; adjusted HR 1.75 (95% CI 1.04-2.96; p = .037)."], [REG]),
    X(23906930, "SEER-Medicare (Hong 2013, USA)", "early glottic cancer, age 66 or over, RT vs surgery", [
        "1413 patients (1055 vs 358).",
        "10-year cerebrovascular disease 56.5% vs 48.7% (P = .27); adjusted HR 1.11 (95% CI 0.91-1.37). More on this disease: " + wiki("Head_&_Neck/Larynx/Glottis", "Glottic cancer") + "."], [REG]),
    X(21915128, "Taiwan insurance data (Chu 2011)", "head and neck cancer vs matched people without cancer", [
        "13,390 vs 53,517 people. Ischaemic stroke HR 1.54 (95% CI 1.40-1.68). Incidence ratio highest below age 40 (5.45, 95% CI 3.78-7.87). Within the cancer cohort risk was highest after RT with chemotherapy (HR 1.46, 95% CI 1.22-1.74)."], [REG]),
    X(11773180, "Dorresteijn 2002 (Netherlands)", "neck RT before age 60 vs population rates", [
        "367 patients (larynx and parotid tumours); median follow-up 7.7 years; 14 strokes.",
        "RR 5.6 (95% CI 3.1-9.4), rising to 10.1 (95% CI 4.4-20.0) after 10 years. 15-year cumulative risk 12.0% (95% CI 6.5-21.4). Five of six strokes after parotid RT were on the treated side."], [COH]),
    X(12368635, "Haynes 2002 (USA)", "neck RT vs population rates", [
        "413 patients treated in 1987-2000; 20 strokes. 5-year rate 12%, RR 2.09 (P = .0007). No link with dose."], [COH]),
])

DOSE_C = S("after:Carotid_Artery_Stenosis", "Dose-response: stroke and stenosis", [
    X(33545259, "van Aken 2021 (Netherlands)", "carotid dose and anterior circulation ischaemic events, definitive (chemo)RT", [
        "750 patients scored prospectively; median follow-up 3.4 years; 27 events, 4.6% at 5 years.",
        "Strongest predictor: absolute carotid volume receiving 10 Gy or more (HR 1.11 per cm3; AUC 0.68; p &lt; 0.001).",
        "Conclusion: first large prospective cohort to show an independent dose-effect relation."], [PROSP]),
    X(37897711, "Carpenter 2025 (USA)", "carotid imaging within 2 years of RT, then every 3 years", [
        "628 patients treated in 2000-2020; median follow-up 4.8 years.",
        "10-year asymptomatic stenosis of 50% or more 29.6% (95% CI 23.9-35.5); stroke or TIA 10.1% (95% CI 7.0-13.9).",
        "Asymptomatic stenosis rose with the carotid volume receiving 10 Gy or more (HR 1.09 per mL, 95% CI 1.02-1.16)."], [COH]),
    X(30224668, "Liao 2018 (China)", "2D RT vs IMRT, nasopharyngeal cancer", [
        "233 patients with ultrasound after RT. Significant stenosis 26.0% after 2D RT vs 14.6% after IMRT (p = 0.035); OR for IMRT 0.471 (95% CI 0.241-0.919).",
        "Disease pages: " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage") + "."], [COH]),
    X(39867727, "MD Anderson (Koutroumpakis 2025, USA)", "carotid volume on CT after unilateral RT for tonsil cancer", [
        "46 patients, scans at a median of 43 months. Irradiated carotid volume fell by 7.0% while the spared side rose by 3.5% (p &lt; 0.0001). No dose trend within the irradiated range (50 Gy and above)."], [COH]),
], intro="Both cohorts with carotid dosimetry point to a volume effect at doses as low as 10 Gy. No carotid dose limit has been validated.")

STEN = S("after:Carotid_Artery_Stenosis", "Incidence of stenosis and wall thickening", [
    X(32048781, "Texakalidis 2020", "carotid stenosis after head and neck RT", [
        "19 studies, 1479 patients.",
        "Prevalence of stenosis above 50%: 25% (95% CI 19-32); above 70%: 12% (95% CI 7-17); occlusion 4% (95% CI 2-8). Cumulative incidence above 50%: 4% at 12, 12% at 24 and 21% at 36 months.",
        "The authors propose yearly Doppler ultrasound from 1 year after RT."], [META]),
    X(25329500, "Bashar 2014", "neck RT vs no RT, neck malignancy", [
        "8 studies, 1070 patients (596 vs 474).",
        "Any stenosis RR 4.38 (95% CI 2.98-6.45); severe stenosis RR 7.51 (95% CI 2.78-20.32)."], [META]),
    X(24044796, "Gujral 2014 (UK)", "stroke, stenosis and intima-media thickness", [
        "34 articles. Stroke RR 1.12 (breast cancer) to 5.6 (head and neck cancer); stenosis 16-55% more frequent; intima-media thickness 18-40% greater.",
        "Most studies had poorly matched controls."], [SYST]),
    X(39934712, "Jiang 2025 (Taiwan; NCT06111430)", "stenosis as a predictor of stroke", [
        "1423 patients irradiated in 2010-2023. Carotid stenosis above 50% in 19%, vertebral artery stenosis above 50% in 6.8%, ischaemic stroke in 2.3%.",
        "Stroke: adjusted HR 3.21 (95% CI 1.53-6.71) with carotid and 2.89 (95% CI 1.28-6.53) with vertebral stenosis. Vertebral disease predicted posterior circulation strokes, so the vertebral arteries may need imaging too."], [COH]),
    X(39883632, "Taengsakul 2025 (Thailand)", "head and neck RT, 2011-2022", [
        "907 patients. New significant stenosis 1.3% at 12, 2.2% at 24 and 2.5% at 36 months; ischaemic events 1.65% over 5 years.",
        "Risk factors: age over 65 (HR 2.60), laryngeal cancer (HR 2.36), total plaque score (HR 1.38)."], [COH]),
    X(33577590, "Liu 2021 (Taiwan)", "total plaque score and progression", [
        "217 stroke-free patients with mild stenosis, yearly duplex ultrasound.",
        "A total plaque score of 7 or more marked those who progressed to 50% or more (adjusted HR 6.15, 95% CI 2.29-16.53)."], [COH]),
    X(43234298, "Yang 2026 (Taiwan)", "asymptomatic stenosis of 60% or more: medical treatment vs stenting", [
        "207 patients (165 medical treatment only, 42 stented).",
        "Stroke 1.98 per 100 person-years on medical treatment (8 events) vs none after stenting; not significant (p = 0.149). Higher plaque score predicted stroke."], [COH]),
    X(38467343, "MD Anderson (Koutroumpakis 2024, USA)", "unilateral neck RT, serial duplex to 5 years", [
        "Prospective; 38 patients. Intima-media thickness grew more on the irradiated side from 18 months (0.073 vs -0.003 mm; P = .014) to 4 years (0.177 vs 0.023 mm; P = .0002)."], [PROSP]),
    X(36716719, "Kyoto (Yamamoto 2023, Japan)", "RT vs no RT, yearly ultrasound for 5 years", [
        "Prospective; 56 vs 25 patients. Mean intima-media thickness grew by 0.060 vs 0.008 mm a year. Progression was faster if the wall was already 1.0 mm or thicker before RT."], [PROSP]),
    X(25466374, "Wilbers 2014 (Netherlands)", "before RT and a median of 7 years after", [
        "Prospective; 48 patients. Common carotid intima-media thickness 0.64 to 0.74 mm (p = 0.002). Stroke 8.9 vs 1.5 per 1000 person-years in the Dutch population."], [PROSP]),
])

SPARE = S("after:Carotid_Artery_Stenosis", "Carotid-sparing radiotherapy for early glottic cancer", [
    X(37150263, "Razavian 2023 (USA)", "IMRT for early glottic cancer", [
        "15 studies (14 retrospective), 2083 patients, 873 with IMRT.",
        "Local failure after IMRT 6.3% at 3 years (95% CI 2.2-10.3) and 9.0% at 5 years (95% CI 4.4-13.5); regional failure 1.5% (95% CI 0.5-2.5). No difference from conventional RT in local (P = .12) or regional failure (P = .58)."], [META]),
    X(31704170, "Chatterjee 2020 (India)", "carotid-sparing helical tomotherapy, 55 Gy in 20 fractions, vs earlier patients", [
        "Prospective phase II; 18 patients, compared with 41 consecutive patients treated without carotid sparing.",
        "5-year local recurrence-free survival 75.1% (95% CI 56.6-99.7) vs 97.1% (95% CI 91.8-100), P = .01; all recurrences were in the anterior larynx. No clear effect on carotid wall thickness to 36 months.",
        "Conclusion: safety not shown; motion during rotational delivery may be the cause."], [SA2]),
    X(35596585, "TROD-01-007 (Bicakci 2022, Turkey)", "carotid-sparing IMRT or VMAT", [
        "201 patients, 6 centres; median follow-up 31 months. 3-year local control 94.7%, locoregional control 93%. Longer follow-up is needed for stroke."], [RETRO]),
    X(30756394, "MD Anderson (Mohamed 2020, USA)", "T1 glottic cancer, opposed lateral fields vs IMRT", [
        "153 vs 62 patients; median follow-up 68 months.",
        "3-year locoregional control 94% vs 97% (P = .4). Cerebrovascular events in 4 patients (3%) vs none; not randomised, and IMRT patients had been treated more recently."], [COH]),
    X(25958831, "Zumsteg 2015 (USA)", "conventional RT vs carotid-sparing IMRT", [
        "282 vs 48 patients. 3-year local control 89% vs 88% (p = 0.938)."], [COH]),
    X(19942356, "Chera 2010 (USA)", "planning comparison, 63 Gy in 2.25 Gy fractions", [
        "5 patients, 30 plans. Median carotid dose for a bilateral target 10 Gy with IMRT, 25 Gy with 3D conformal RT, 38 Gy with opposed laterals; for a unilateral target 4, 19 and 39 Gy.",
        "An anterior oblique field pair also lowered the mean carotid dose, from 37 to 21 Gy (10 patients, 50 Gy in 16 fractions). " + C(24628251)], ["Planning study"]),
], intro="No randomised trial has compared carotid-sparing with conventional radiotherapy, and no study has shown fewer strokes. See also " + wiki("Head_&_Neck/Larynx/Glottis", "Glottic cancer") + ".")

PREV = S("after:Carotid_Artery_Stenosis", "Drug prevention", [
    X(41508029, "Pakeerathan 2026", "heart and vessel protecting drugs after head and neck or chest RT", [
        "10 retrospective studies.",
        "Statin users had fewer strokes or TIA (RR 0.74, 95% CI 0.60-0.90; 3 studies); no difference in major cardiac events (RR 0.99, 95% CI 0.67-1.46).",
        "59% (95% CI 35-80) of patients not on a statin had an indication for one."], [META]),
    X(41163198, "Shokr 2025 (UK)", "statins during RT, all cancers", [
        "21 studies (2 randomised). Fewer ischaemic strokes in statin users with nasopharyngeal cancer (OR 0.80, 95% CI 0.67-0.95). Confounding is likely."], [META]),
    X(38332351, "Guangzhou (Chen 2024, China)", "statin vs none in established radiation-induced stenosis", [
        "200 patients (108 vs 92); mean follow-up 1.5 years. Less progression with a statin (adjusted HR 0.49, 95% CI 0.30-0.80; P = .005)."], [COH]),
    X(31213106, "Quebec (Boulet 2019, Canada)", "statin vs none after RT to chest, head or neck, patients with heart disease", [
        "5718 patients. Stroke HR 0.68 (95% CI 0.48-0.98); all vascular events HR 0.85 (95% CI 0.69-1.04)."], [REG]),
], intro="No randomised trial has reported. An atorvastatin vs placebo trial in nasopharyngeal cancer (NCT02022293, planned 324 patients) is listed as suspended; a placebo-controlled phase II trial of colchicine (NCT07856719, planned 250 patients) had not started recruiting in December 2026.")

REVASC = S("after:Carotid_Artery_Stenosis", "Treating radiation-induced stenosis: endarterectomy or stent", [
    X(42637117, "Inal 2026 (USA)", "all revascularisation methods", [
        "32 publications, 6695 patients.",
        "Stroke within 30 days 1.93% (95% CI 1.36-2.74). Restenosis 10.51%, reintervention 6.53%.",
        "Stent vs endarterectomy: restenosis 12.0% vs 5.98% (P = .05), reintervention 8.06% vs 2.21% (P = .004). Compared with non-irradiated patients: similar early results, more restenosis (OR 3.13, 95% CI 1.24-7.89) and reintervention (OR 3.86, 95% CI 1.13-13.17)."], [META]),
    X(33885270, "Tzoumas 2021", "endarterectomy vs stent", [
        "7 studies, 201 patients. No difference in early stroke, infarction or death, late mortality or restenosis. More cranial nerve injury with endarterectomy (OR 7.40, 95% CI 1.58-34.59).",
        "It updates an analysis of 5 studies and 143 patients with similar early results. " + C(29422277)], [META]),
    X(32689624, "Zhang 2020", "endarterectomy (364) and stent (638)", [
        "26 studies, 1002 patients. Long-term stroke 2.68% (95% CI 1.19-4.57). Stroke more frequent after stenting, short term (incidence rate ratio 3.62, 95% CI 1.21-10.85) and long term (2.95, 95% CI 1.02-8.59); cranial nerve injury more frequent after endarterectomy (RR 6.03, 95% CI 1.63-22.22)."], [META]),
    X(22207504, "Fokkema 2012 (Netherlands)", "stent (361) vs endarterectomy (172)", [
        "27 articles, 533 patients. Early cerebrovascular events 3.9% vs 3.5% (P = .77). Cranial nerve injury none vs 9.2%. Late events (P = .014) and restenosis above 50% (P &lt; .003) favoured endarterectomy."], [META]),
    X(22819749, "Kasivisvanathan 2012 (UK)", "endarterectomy or bypass vs stent", [
        "21 studies. Stroke or death within 30 days, surgery vs stent: OR 0.54 (95% CI 0.17-1.70). Symptomatic patients 2.7% vs 5.1%, asymptomatic 1.1% vs 2.1%.",
        "Conclusion: neck RT is not a contraindication to surgery."], [META]),
    X(38570175, "Vascular Quality Initiative and Medicare (Lee 2024, USA)", "previous neck RT vs none, matched", [
        "1223 matched patients from 56,472 procedures. No difference in 30-day death or stroke.",
        "Previous RT: higher 3-year stroke risk after endarterectomy (HR 1.47, 95% CI 1.03-2.09) and higher mortality after endarterectomy (HR 1.77) and transfemoral stent (HR 1.56), not after transcarotid stenting.",
        "In an earlier registry analysis (1927 patients) stroke, infarction or death was lowest with transcarotid stenting: 3.2% vs 11.2% (transfemoral) and 11.1% (endarterectomy). " + C(34560219)], [REG]),
    X(42838483, "Hong Kong (Tam 2027)", "stent for radiation-induced vs atherosclerotic stenosis, matched", [
        "40 vs 40 procedures; median follow-up 72 months. Restenosis of 50% or more 40% vs 12.5% (P = .005); late neurological events and reintervention similar."], [COH]),
], intro="No randomised trial exists.")

BARO = S("after:Carotid_Artery_Stenosis", "Baroreflex failure", [
    X(34739766, "Mayo Clinic (Lamotte 2022, USA)", "autonomic testing in probable radiation-induced baroreflex failure", [
        "90 patients tested in 2000-2020. Orthostatic hypotension in 75.6%, adrenergic impairment in 94.4%, prolonged blood pressure recovery after Valsalva in 78.9%. Ambulatory monitoring showed hypertensive surges, postural falls and no night-time dip."], [RETRO]),
    X(41378353, "Van-Bergen 2025 (USA)", "oropharyngeal cancer survivors, RT in 2016-2019", [
        "393 patients; median follow-up 6.3 years. At least one sign attributed to baroreflex failure in 19.1% (new or worse hypertension 9.4%, hypotension 5.3%, syncope 3.8%, arrhythmia 3.3%). Carotid stenosis above 50% in 7.1%, TIA or stroke in 2.3%.",
        "Predictors: age, valve disease, T4 tumour, platinum-taxane chemotherapy."], [COH, "Preprint"]),
], intro="Late damage to the carotid baroreceptors causes unstable blood pressure (surges and falls), which can be mistaken for ordinary hypertension.")

BLOW_R = S("after:Carotid_Artery_Blowout_Syndrome", "Carotid blowout after reirradiation: rate, dose and risk index", [
    X(21549520, "McDonald 2012 (USA)", "reirradiation, pooled rate", [
        "27 articles, 1554 patients; 41 blowouts (2.6%), 76% fatal.",
        "1.3% with a continuous course of 1.8-2 Gy daily or 1.2 Gy twice daily vs 4.5% with 1.5 Gy twice daily in alternate weeks or delayed accelerated hyperfractionation (p = 0.002). Concurrent chemotherapy and salvage surgery made no significant difference."], ["Pooled analysis"]),
    X(31536844, "Dionisi 2019 (Italy)", "reirradiation, organs at risk", [
        "39 studies (3 randomised), 3766 patients. Carotid blowout in 156 (4.1%). Late toxicity of grade 3 or higher 29.3%."], [META]),
    X(34202135, "Embring 2021 (Sweden)", "cumulative carotid dose", [
        "54 patients reirradiated in 2011-2017. Maximum cumulative carotid dose predicted blowout (AUC 0.92, 95% CI 0.83-1.00), cut-off 119 Gy (sensitivity 1.00, specificity 0.89).",
        "Conclusion: supports the existing limit of 120 Gy (EQD2, cumulative)."], [COH]),
    X(33583641, "HyTEC (Grimm 2021)", "SBRT reirradiation, dose-volume data", [
        "238 major vessel maximum doses from 6 articles, modelled after about 70 Gy of earlier RT.",
        "Lower risk with treatment on non-consecutive days, less encasement of the vessel, and no surgery before or after SBRT. The authors call the models a guide only: data are too few for firm limits."], ["Pooled analysis"]),
    X(31641545, "Ling 2019 (USA)", "SBRT reirradiation, dose-response model", [
        "75 patients. Modelled risk of a carotid bleeding event 0.8% (95% CI 0.1-3.9) with an SBRT D0.1cc of 20 Gy and 5.0% with 50 Gy. No bleeding event below 39.4 Gy and no blowout below 47.6 Gy.",
        "Same patients, first report: 5 fractions on non-consecutive days (40-50 Gy), 4 bleeding events (5.3%), 2 of them fatal blowouts (2.7%). " + C(29398127)], [NTCP]),
    X(40578450, "Yilmaz 2025 (Turkey)", "SBRT reirradiation, 15 years", [
        "191 patients treated in 2007-2022; median survival 15.2 months.",
        "Blowout in 26 (13.6%). Predictors: age and encasement of the carotid by 180 degrees or more.",
        "Earlier series from the same group (75 patients): blowout in 7 of 43 treated on consecutive days (1 survivor) vs 4 of 32 treated every other day (2 alive at the time of the report); none when the maximum carotid dose stayed below 34 Gy. " + C(24139288)], [RETRO]),
    X(25827266, "Yamazaki 2015 (Japan)", "CBOS index, CyberKnife reirradiation of pharyngeal cancer", [
        "Matched analysis: 12 cases and 60 controls; median 30 Gy in 5 fractions after 60 Gy.",
        "Index = one point each for carotid invasion of more than 180 degrees, ulceration, and lymph node area in the field. Blowout in 12 of 50 patients (24%) with, and 0 of 22 without, invasion of more than 180 degrees.",
        "Before that, in 381 patients from 7 centres, blowout occurred in 32 (8.4%), at a median of 5 months. " + C(23751378)], ["Case-control study"]),
    X(29114615, "CNAO (Dale 2017, Italy)", "proton or carbon-ion reirradiation", [
        "96 patients (17 protons, 79 carbon ions). Actuarial blowout rate 2.7% if both patients with heavy bleeding are counted; none after carbon ions."], [RETRO]),
    X(42103101, "Tan 2026 (China)", "blowout after a single course for nasopharyngeal cancer", [
        "31 cases and 62 matched controls. Independent predictors: encasement of the internal carotid, hypertension and carotid D0.5cc (AUC 0.83). In another case-control study reirradiation raised the risk (HR 3.599, 95% CI 1.465-8.839) and skull base osteoradionecrosis was more common in cases. " + C(24604752)], ["Case-control study"]),
], intro="Reirradiation itself is covered on " + wiki("Head_&_Neck/Recurrent", "Recurrent head and neck cancer") + ".")

BLOW_T = S("after:Carotid_Artery_Blowout_Syndrome", "Managing carotid blowout", [
    X(39197500, "Zhu 2024 (China)", "blowout after RT", [
        "39 articles, 917 cases. Survival 85.2% at 30 days, 48.9% at 1 year, 37.0% at 2 years; median 11.3 months.",
        "Rebleeding highest after stenting (35.6%), lowest after bypass (1.4%). Neurological complications highest after ligation (32.0%), 10.8% after bypass."], [SYST]),
    X(28236928, "Bond 2017 (USA)", "coil embolisation or covered stent", [
        "25 non-comparative studies, 559 patients. Technical success 100% with both; perioperative mortality 11% (95% CI 5-17), stroke 3% (95% CI 1-6), rebleeding 27%. Median survival 3 months."], [META]),
    X(29155470, "Wong 2018 (Australia)", "embolisation vs stent graft", [
        "266 patients (own series and review). Internal or common carotid: procedural stroke 10.3% vs 2.5% (P &lt; .02), rebleeding 9.1% vs 31.9% (P &lt; .01)."], [SYST]),
    X(37036797, "Xu 2023 (Singapore)", "occlusion vs stent, internal carotid blowout after RT for nasopharyngeal cancer", [
        "86 vs 37 procedures. Rebleeding 4.6% vs 16.2% (p = 0.047), delayed stroke 0% vs 5.4% (p = 0.034), median survival 29.0 vs 7.1 months (p = 0.017).",
        "Conclusion: occlusion preferred when the collateral circulation is adequate."], [SYST]),
    X(42844952, "Huang 2026 (Taiwan)", "endovascular treatment in the emergency department", [
        "348 patients, 4 hospitals, 2011-2023; 93.4% embolised. Hospital mortality 16.4%, 1-year survival 51.7%.",
        "Predictors of death: vasopressor use (OR 6.54), failed haemostasis (OR 4.68), tracheostomy (OR 2.04), more than one vessel (OR 1.98)."], [COH]),
    X(41791106, "Singh 2026 (USA)", "blowout of the intracranial internal carotid", [
        "80 patients (31 reports and 8 own cases). Petrous segment in 43.8%. Bleeding controlled in 81.2%; mortality 27.5% overall, 60% with conservative treatment, 27.6% after endovascular treatment, 17.6% after surgery."], [META]),
], intro="No randomised trial exists; choices rest on case series, so differences between techniques also reflect patient selection.")

BREAST = S("after:Breast_Cancer", "Supraclavicular radiotherapy: newer data", [
    X(42743784, "Kutluturk 2026 (Turkey)", "irradiated vs non-irradiated side", [
        "50 women, ultrasound a mean of 6.1 years after supraclavicular RT. Intima-media thickness of the common and internal carotid was greater on the irradiated side (p = 0.001 for both); flow velocities did not differ."], [COH]),
])

BOXES = [
    (ORN, GL_RT), (ORN, GL_MX), (ORN, DEFS), (ORN, INCID), (ORN, DOSE), (ORN, PROT), (ORN, EXTR), (ORN, POST),
    (ORN, HBO_RCT), (ORN, HBO_REV), (ORN, PENTO), (ORN, SURG), (ORN, IMPL),
    (CAR, SCREEN_GL), (CAR, STROKE_META), (CAR, STROKE_COH), (CAR, BLOW_R), (CAR, BLOW_T),
    (CAR, DOSE_C), (CAR, STEN), (CAR, SPARE), (CAR, PREV), (CAR, REVASC), (CAR, BARO), (CAR, BREAST),
]

NAMES = {
    ORN: ["ISOO-MASCC-ASCO Guideline 2024", "ORAL Consortium definition 2025", "ClinRad staging", "PREDMORN NTCP model 2026", "DAHANCA-21 + NWHHT2009-1 (HBO)", "Cochrane HBO review 2023", "RAPTOR (PENTOCLO, no results yet)", "IMPT vs IMRT phase III (ORN)", "extraction timing meta-analysis 2026", "reirradiation ORN meta-analysis 2026", "free flap meta-analyses 2024-2026"],
    CAR: ["SVS 2022, ICOS 2021 and ESC 2022 screening guidance", "stroke meta-analyses 2025-2026", "van Aken 2021 and Carpenter 2025 (carotid dose-response)", "carotid-sparing IMRT meta-analysis 2023", "statins after neck RT 2024-2026", "revascularisation meta-analysis 2026", "HyTEC carotid blowout", "carotid blowout reviews 2024-2026", "baroreflex failure"],
}

UNREADABLE = [
    "ISOO-MASCC-ASCO 2024: full article not read; recommendations taken from ASCO's own summary table and slide set.",
    "2022 ESC Guidelines on cardio-oncology: the open copies were cut off before the survivorship chapter, so the class and level of the carotid ultrasound recommendation could not be read; the text comes from a companion article (PMC10316349).",
    "American Head and Neck Society 2022 consensus: carotid interval taken from the ACC expert analysis; not found in the part of the PMC text searched.",
    "ESVS 2023 carotid guideline (PMID 35598721): not read, no abstract.",
    "Murray 1980 (MD Anderson, both parts, on the original page): no abstract, figures could not be checked.",
    "DePaoli 2023 (regional recurrence after carotid-sparing IMRT) and Hajiyev 2026 (in-stent restenosis): letters or reports without abstract.",
]

NO_RESULTS = [
    "RAPTOR (ISRCTN34217298), randomised phase II, PENTOCLO vs standard care for mandibular osteoradionecrosis: no longer recruiting (final enrolment 26 April 2026), no results; read at ISRCTN.",
    "HBO vs PENTO(CLO) pilot (ACTRN12618001099213, Australia, planned 16 patients): protocol 2019 (PMID 30837258), no results found.",
    "NCT02022293, atorvastatin vs placebo against carotid stenosis in nasopharyngeal cancer, n=324: suspended, no results; read at ClinicalTrials.gov.",
    "NCT07856719, colchicine vs placebo after neck RT, phase II, n=250: not yet recruiting (start planned March 2027); read at ClinicalTrials.gov.",
    "NCT05490875, screening carotid ultrasound pilot, n=60: completed January 2025, no results posted or found.",
]

ERRORS = [
    "Toxicity/Carotid_artery: Lam 2001 'significant stenosis (>50%) only in post-RT group 51%' and '71 carotid arteries'. The abstract gives 71 patients, with stenosis above 50% in 21 of 71 (30%) for the common/internal carotid, 11 of 71 external carotid and 4 of 71 vertebral; 51% comes only from adding these overlapping groups. https://pubmed.ncbi.nlm.nih.gov/11745291/",
    "Toxicity/Carotid_artery: Steele 2004 is labelled 'Retrospective'; the abstract describes a prospective screening study. https://pubmed.ncbi.nlm.nih.gov/15135672/",
    "Toxicity/Carotid_artery: Roche 2000 'one temporary intracavernous carotid artery occlusion'; the abstract says an occlusion 'without permanent deficit' (the deficit, not the occlusion, was temporary). https://pubmed.ncbi.nlm.nih.gov/11143266/",
    "Toxicity/Carotid_artery: Pollock 2005, the page says the number treated is not given for the carotid cases; the abstract does report 1 of 49 meningioma patients (2%) with a stroke from occlusion of the cavernous internal carotid. https://pubmed.ncbi.nlm.nih.gov/16029803/",
    "Toxicity/Osteoradionecrosis: the Liverpool review (Shaw) was published as Br J Oral Maxillofac Surg 2011;49(1):2-8; the 2006 review's author is Wahl MJ, not MH. https://pubmed.ncbi.nlm.nih.gov/20347191/ https://pubmed.ncbi.nlm.nih.gov/16458773/",
]


def _l(i, label):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{i}/", label)


CONSTRAINTS = [
    ("Mandible", "Osteoradionecrosis, any grade", "V44 &lt; 42% and V58 &lt; 25% (81% of cases exceeded both; oropharynx, IMRT)", _l(28733053, "MD Anderson 2017")),
    ("Mandible", "Osteoradionecrosis, any grade", "D30% &lt; 42 Gy without, &lt; 35 Gy with extraction before RT: risk &lt; 5%", a(PMC + "PMC8906058", "van Dijk 2021")),
    ("Mandible", "Osteoradionecrosis needing major surgery (grade IV)", "D30% &lt; 56 Gy without, &lt; 50 Gy with extraction before RT: risk &lt; 5%", a(PMC + "PMC8906058", "van Dijk 2021")),
    ("Mandible", "Osteoradionecrosis, any grade", "D30% up to 43 Gy, or up to 26 Gy in smokers or after extraction: risk &lt; 5% (population-based cohort)", a(PMC + "PMC12930408", "PREDMORN 2026")),
    ("Jaw", "Osteoradionecrosis at 3 years", "V60 &le; 14%: 2.5%; above 14%: 8.6%", _l(33402192, "Kubota 2021")),
    ("Jaw", "Osteoradionecrosis", "Mean dose and volume above 50 Gy as low as possible (no figure given)", _l(38691821, "ISOO-MASCC-ASCO 2024")),
    ("Mandible, HDR brachytherapy after surgery", "Osteoradionecrosis", "D2cm3 total physical dose &le; 61 Gy (20-fold risk above)", _l(32941955, "GEC-ESTRO group 2021")),
    ("Bone, reirradiation", "Osteoradionecrosis", "Near-maximum cumulative dose cut-off 119 Gy", _l(34202135, "Embring 2021")),
    ("Carotid artery", "Stroke or stenosis", "Volume receiving 10 Gy or more as small as possible (HR 1.11 per cm3 for ischaemic events, 1.09 per mL for stenosis); no threshold", _l(33545259, "van Aken 2021") + ", " + _l(37897711, "Carpenter 2025")),
    ("Carotid artery, reirradiation", "Blowout", "Cumulative maximum &lt; 120 Gy (observed cut-off 119 Gy)", _l(34202135, "Embring 2021")),
    ("Carotid artery, SBRT reirradiation in 5 fractions", "Blowout or bleeding", "No blowout with D0.1cc &lt; 47.6 Gy; modelled bleeding risk 5.0% at 50 Gy", _l(31641545, "Ling 2019")),
    ("Carotid artery, SBRT reirradiation in 5 fractions", "Blowout", "None with a maximum dose &lt; 34 Gy", _l(24139288, "Yazici 2013")),
]
