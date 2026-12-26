"""Head and neck: dysphagia, laryngeal toxicity, feeding tubes and nutrition, trismus, general late toxicity and survivorship.

Pages: Toxicity/Dysphagia, Toxicity/Larynx, Toxicity/General_H&N, HN-supportive_care. Sources read 26 December 2026;
audit notes in /home/claude/work/notes/hn_tech_dysphagia.md. Merged by gen_hn_tech.py.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF, PLAN

DY = "Toxicity/Dysphagia"
LA = "Toxicity/Larynx"
GE = "Toxicity/General_H&N"
SC = "HN-supportive_care"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
R3 = "Randomised phase III"
RCT = "Randomised"
PROS = "Prospective cohort"
SYST = "Systematic review"
COCH = "Cochrane review"

# >>>CITES (built from PubMed records)
_CIT = {
 "11474263": ("Chua DT, Lo C, Yuen J, et al", "Am J Clin Oncol 2001;24(4):366-9", "A pilot study of pentoxifylline in the treatment of radiation-induced trismus", "10.1097/00000421-200108000-00010"),
 "11955728": ("McQuellon RP, Moose DB, Russell GB, et al", "Int J Radiat Oncol Biol Phys 2002;52(5):1180-5", "Supportive use of megestrol acetate (Megace) with head/neck and lung cancer patients receiving radiation therapy", "10.1016/s0360-3016(01)02782-1"),
 "15054378": ("Aygenc E, Celikkanat S, Kaymakci M, et al", "Otolaryngol Head Neck Surg 2004;130(3):351-6", "Prophylactic effect of pentoxifylline on radiotherapy complications: a clinical study", "10.1016/j.otohns.2003.08.015"),
 "15226773": ("Isenring EA, Capra S, Bauer JD", "Br J Cancer 2004;91(3):447-52", "Nutrition intervention is beneficial in oncology outpatients receiving radiotherapy to the gastrointestinal or head and neck area", "10.1038/sj.bjc.6601962"),
 "15920748": ("Ravasco P, Monteiro-Grillo I, Marques Vidal P, et al", "Head Neck 2005;27(8):659-68", "Impact of nutrition on outcome: a prospective randomized controlled trial in patients with head and neck cancer undergoing radiotherapy", "10.1002/hed.20221"),
 "17398024": ("Sanguineti G, Adapala P, Endres EJ, et al", "Int J Radiat Oncol Biol Phys 2007;68(3):741-9", "Dosimetric predictors of laryngeal edema", "10.1016/j.ijrobp.2007.01.010"),
 "18457329": ("McNeely ML, Parliament MB, Seikaly H, et al", "Cancer 2008;113(1):214-22", "Effect of exercise on upper extremity pain and dysfunction in head and neck cancer survivors: a randomized controlled trial", "10.1002/cncr.23536"),
 "19524315": ("Salas S, Baumstarck-Barrau K, Alfonsi M, et al", "Radiother Oncol 2009;93(3):503-9", "Impact of the prophylactic gastrostomy for unresectable squamous cell head and neck carcinomas treated with radio-chemotherapy on quality of life: Prospective randomized trial", "10.1016/j.radonc.2009.05.016"),
 "19747783": ("Rancati T, Fiorino C, Sanguineti G", "Int J Radiat Oncol Biol Phys 2009;75(3):915-23", "NTCP modeling of subacute/late laryngeal edema scored by fiberoptic examination", "10.1016/j.ijrobp.2009.04.087"),
 "20623305": ("van der Molen L, van Rossum MA, Burkhead LM, et al", "Dysphagia 2011;26(2):155-70", "A randomized preventive rehabilitation trial in advanced head and neck cancer patients treated with chemoradiotherapy: feasibility, compliance, and short-term effects", "10.1007/s00455-010-9288-y"),
 "21136031": ("Tang Y, Shen Q, Wang Y, et al", "Strahlenther Onkol 2011;187(1):39-44", "A randomized prospective study of rehabilitation therapy in the treatment of radiation-induced dysphagia and trismus", "10.1007/s00066-010-2151-0"),
 "21374756": ("Silander E, Nyman J, Bove M, et al", "Head Neck 2012;34(1):1-9", "Impact of prophylactic percutaneous endoscopic gastrostomy on malnutrition and quality of life in patients with head and neck cancer: a randomized study", "10.1002/hed.21700"),
 "21592678": ("Eisbruch A, Kim HM, Feng FY, et al", "Int J Radiat Oncol Biol Phys 2011;81(3):e93-9", "Chemo-IMRT of oropharyngeal cancer aiming to reduce dysphagia: swallowing organs late complication probabilities and dosimetric correlates", "10.1016/j.ijrobp.2010.12.067"),
 "21724448": ("Nguyen NP, Abraham D, Desai A, et al", "Oral Oncol 2011;47(9):900-4", "Impact of image-guided radiotherapy to reduce laryngeal edema following treatment for non-laryngeal and non-hypopharyngeal head and neck cancers", "10.1016/j.oraloncology.2011.06.004"),
 "21907437": ("Christianen ME, Schilstra C, Beetz I, et al", "Radiother Oncol 2012;105(1):107-14", "Predictive modelling for swallowing dysfunction after primary (chemo)radiation: results of a prospective observational study", "10.1016/j.radonc.2011.08.009"),
 "22014959": ("Carnaby-Mann G, Crary MA, Schmalfuss I, et al", "Int J Radiat Oncol Biol Phys 2012;83(1):210-9", "\"Pharyngocise\": randomized controlled trial of preventative exercises to maintain muscle structure and swallowing function during head-and-neck chemoradiotherapy", "10.1016/j.ijrobp.2011.06.1954"),
 "22398313": ("Mortensen HR, Overgaard J, Specht L, et al", "Radiother Oncol 2012;103(1):69-75", "Prevalence and peak incidence of acute and late normal tissue morbidity in the DAHANCA 6&7 randomised trial with accelerated radiotherapy for head and neck cancer", "10.1016/j.radonc.2012.01.002"),
 "22508621": ("Kotz T, Federman AD, Kao J, et al", "Arch Otolaryngol Head Neck Surg 2012;138(4):376-82", "Prophylactic swallowing exercises in patients with head and neck cancer undergoing chemoradiation: a randomized trial", "10.1001/archoto.2012.187"),
 "22513964": ("Carvalho AP, Vital FM, Soares BG", "Cochrane Database Syst Rev 2012;2012(4):CD008693", "Exercise interventions for shoulder dysfunction in patients treated for head and neck cancer", "10.1002/14651858.CD008693.pub2"),
 "22652102": ("Deng J, Ridner SH, Dietrich MS, et al", "Int J Radiat Oncol Biol Phys 2012;84(3):e319-28", "Factors associated with external and internal lymphedema in patients with head-and-neck cancer", "10.1016/j.ijrobp.2012.04.013"),
 "22710506": ("Theunissen EA, Timmermans AJ, Zuur CL, et al", "Arch Otolaryngol Head Neck Surg 2012;138(6):548-55", "Total laryngectomy for a dysfunctional larynx after (chemo)radiotherapy", "10.1001/archoto.2012.862"),
 "22762238": ("Long YB, Wu XP", "Disabil Rehabil 2013;35(6):450-4", "A randomized controlled trail of combination therapy of neuromuscular electrical stimulation and balloon dilatation in the treatment of radiation-induced dysphagia in nasopharyngeal carcinoma patients", "10.3109/09638288.2012.697250"),
 "23173758": ("Mortensen HR, Jensen K, Grau C", "Acta Oncol 2013;52(2):270-6", "Aspiration pneumonia in patients treated with radiotherapy for head and neck cancer", "10.3109/0284186X.2012.742205"),
 "23182993": ("Forastiere AA, Zhang Q, Weber RS, et al", "J Clin Oncol 2013;31(7):845-52", "Long-term results of RTOG 91-11: a comparison of three nonsurgical treatment strategies to preserve the larynx in patients with locally advanced larynx cancer", "10.1200/JCO.2012.43.6097"),
 "23190359": ("Lonbro S, Dalgas U, Primdahl H, et al", "Acta Oncol 2013;52(2):310-8", "Feasibility and efficacy of progressive resistance training and dietary supplements in radiotherapy treated head and neck cancer patients--the DAHANCA 25A study", "10.3109/0284186X.2012.741325"),
 "23429740": ("van der Meulen IC, May AM, Ros WJ, et al", "Oncologist 2013;18(3):336-44", "One-year effect of a nurse-led psychosocial intervention on depressive symptoms in patients with head and neck cancer: a randomized controlled trial", "10.1634/theoncologist.2012-0299"),
 "23429941": ("Duprez F, Madani I, De Potter B, et al", "Dysphagia 2013;28(3):337-49", "Systematic review of dose--volume correlates for structures related to late swallowing disturbances after radiotherapy for head and neck cancer", "10.1007/s00455-013-9452-2"),
 "23440820": ("Nugent B, Lewis S, O'Sullivan JM", "Cochrane Database Syst Rev 2013;2013(1):CD007904", "Enteral feeding methods for nutritional management in patients with head and neck cancers being treated with radiotherapy and/or chemotherapy", "10.1002/14651858.CD007904.pub3"),
 "23773408": ("Sanguineti G, Rao N, Gunn B, et al", "Radiother Oncol 2013;107(3):300-4", "Predictors of PEG dependence after IMRTchemotherapy for oropharyngeal cancer", "10.1016/j.radonc.2013.05.021"),
 "23788218": ("Lydiatt WM, Bessette D, Schmid KK, et al", "JAMA Otolaryngol Head Neck Surg 2013;139(7):678-86", "Prevention of depression with escitalopram in patients undergoing treatment for head and neck cancer: randomized, double-blind, placebo-controlled clinical trial", "10.1001/jamaoto.2013.3371"),
 "23992739": ("Sanguineti G, Ricchetti F, McNutt T, et al", "Clin Oncol (R Coll Radiol) 2014;26(1):32-8", "Dosimetric predictors of dysphonia after intensity-modulated radiotherapy for oropharyngeal carcinoma", "10.1016/j.clon.2013.08.006"),
 "24047339": ("Mortensen HR, Overgaard J, Jensen K, et al", "Acta Oncol 2013;52(7):1535-42", "Factors associated with acute and late dysphagia in the DAHANCA 6 & 7 randomized trial with accelerated radiotherapy for head and neck cancer", "10.3109/0284186X.2013.824609"),
 "24280999": ("van der Meulen IC, May AM, de Leeuw JR, et al", "Br J Cancer 2014;110(3):593-601", "Long-term effect of a nurse-led psychosocial intervention on health-related quality of life in patients with head and neck cancer: a randomised controlled trial", "10.1038/bjc.2013.733"),
 "24332675": ("Marta GN, Silva V, de Andrade Carvalho H, et al", "Radiother Oncol 2014;110(1):9-15", "Intensity-modulated radiation therapy for head and neck cancer: systematic review and meta-analysis", "10.1016/j.radonc.2013.11.010"),
 "24613816": ("Beitler JJ, Zhang Q, Fu KK, et al", "Int J Radiat Oncol Biol Phys 2014;89(1):13-20", "Final results of local-regional control and late toxicity of RTOG 9003: a randomized trial of altered fractionation radiation for locally advanced head and neck cancer", "10.1016/j.ijrobp.2013.12.027"),
 "24635110": ("Loorents V, Rosell J, Karlsson C, et al", "Acta Oncol 2014;53(4):530-8", "Prophylactic training for the prevention of radiotherapy-induced trismus - a randomised study", "10.3109/0284186X.2014.892211"),
 "24669774": ("Lindblom U, Garskog O, Kjellen E, et al", "Acta Oncol 2014;53(5):620-7", "Radiation-induced trismus in the ARTSCAN head and neck trial", "10.3109/0284186X.2014.892209"),
 "24803039": ("Vainshtein JM, Griffith KA, Feng FY, et al", "Int J Radiat Oncol Biol Phys 2014;89(5):973-980", "Patient-reported voice and speech outcomes after whole-neck intensity modulated radiation therapy and chemotherapy for oropharyngeal cancer: prospective longitudinal study", "10.1016/j.ijrobp.2014.03.013"),
 "24863390": ("Baxi SS, Pinheiro LC, Patil SM, et al", "Cancer 2014;120(10):1507-13", "Causes of death in long-term survivors of head and neck cancer", "10.1002/cncr.28588"),
 "24906528": ("Awan MJ, Mohamed AS, Lewin JS, et al", "Oral Oncol 2014;50(8):746-52", "Late radiation-associated dysphagia (late-RAD) with lower cranial neuropathy after oropharyngeal radiotherapy: a preliminary dosimetric comparison", "10.1016/j.oraloncology.2014.05.003"),
 "24986051": ("Pauli N, Andrell P, Johansson M, et al", "Head Neck 2015;37(12):1738-44", "Treating trismus: A prospective study on effect and compliance to jaw exercise therapy in head and neck cancer", "10.1002/hed.23818"),
 "25035200": ("Tuomi L, Andrell P, Finizia C", "Int J Radiat Oncol Biol Phys 2014;89(5):964-972", "Effects of voice rehabilitation after radiation therapy for laryngeal cancer: a randomized controlled study", "10.1016/j.ijrobp.2014.04.030"),
 "25229260": ("Hogdal N, Juhl C, Aadahl M, et al", "Acta Oncol 2015;54(1):80-7", "Early preventive exercises versus usual care does not seem to reduce trismus in patients treated with radiotherapy for cancer in the oral cavity or oropharynx: a randomised clinical trial", "10.3109/0284186X.2014.954677"),
 "25286832": ("Setton J, Lee NY, Riaz N, et al", "Cancer 2015;121(2):294-301", "A multi-institution pooled analysis of gastrostomy tube dependence in patients with oropharyngeal cancer treated with definitive intensity-modulated radiotherapy", "10.1002/cncr.29022"),
 "25304787": ("Aaltonen LM, Rautiainen N, Sellman J, et al", "Int J Radiat Oncol Biol Phys 2014;90(2):255-60", "Voice quality after treatment of early vocal cord cancer: a randomized trial comparing laser surgery with radiation therapy", "10.1016/j.ijrobp.2014.06.032"),
 "25443500": ("Wopken K, Bijl HP, van der Schaaf A, et al", "Radiother Oncol 2014;113(1):95-101", "Development of a multivariable normal tissue complication probability (NTCP) model for tube feeding dependence after curative radiotherapy/chemo-radiotherapy in head and neck cancer", "10.1016/j.radonc.2014.09.013"),
 "25537836": ("Xu B, Boero IJ, Hwang L, et al", "Cancer 2015;121(8):1303-11", "Aspiration pneumonia after concurrent chemoradiotherapy for head and neck cancer", "10.1002/cncr.29207"),
 "25690840": ("Mortensen HR, Jensen K, Aksglaede K, et al", "Dysphagia 2015;30(3):304-14", "Prophylactic Swallowing Exercises in Head and Neck Cancer Radiotherapy", "10.1007/s00455-015-9600-y"),
 "25832685": ("Vainshtein JM, Moon DH, Feng FY, et al", "Int J Radiat Oncol Biol Phys 2015;91(5):925-33", "Long-term quality of life after swallowing and salivary-sparing chemo-intensity modulated radiation therapy in survivors of human papillomavirus-related oropharyngeal cancer", "10.1016/j.ijrobp.2014.12.045"),
 "25920361": ("Rao SD, Saleh ZH, Setton J, et al", "Acta Oncol 2016;55(1):99-104", "Dose-volume factors correlating with trismus following chemoradiation for head and neck cancer", "10.3109/0284186X.2015.1037864"),
 "26045168": ("Ward MC, Bhateja P, Nwizu T, et al", "Head Neck 2016;38 Suppl 1:E1054-60", "Impact of feeding tube choice on severe late dysphagia after definitive chemoradiotherapy for human papillomavirus-negative head and neck cancer", "10.1002/hed.24157"),
 "26469360": ("Langmore SE, McCulloch TM, Krisciunas GP, et al", "Head Neck 2016;38 Suppl 1(Suppl 1):E1221-31", "Efficacy of electrical stimulation and exercise for dysphagia in patients with head and neck cancer: A randomized clinical trial", "10.1002/hed.24197"),
 "26700602": ("Christianen ME, van der Schaaf A, van der Laan HP, et al", "Radiother Oncol 2016;118(2):298-303", "Swallowing sparing intensity modulated radiotherapy (SW-IMRT) in head and neck cancer: Clinical validation according to the model-based approach", "10.1016/j.radonc.2015.11.009"),
 "26874554": ("Kraaijenga SA, Oskam IM, van Son RJ, et al", "Oral Oncol 2016;55:24-30", "Assessment of voice, speech, and related quality of life in advanced head and neck cancer patients 10-years+ after chemoradiotherapy", "10.1016/j.oraloncology.2016.02.001"),
 "27208840": ("Ward MC, Adelstein DJ, Bhateja P, et al", "Oral Oncol 2016;57:21-6", "Severe late dysphagia and cause of death after concurrent chemoradiation for larynx cancer in patients eligible for RTOG 91-11", "10.1016/j.oraloncology.2016.03.014"),
 "27274283": ("Zhang Z, Zhu Y, Ling Y, et al", "Onco Targets Ther 2016;9:2897-909", "Comparative effects of different enteral feeding methods in head and neck cancer patients receiving radiotherapy or chemoradiotherapy: a network meta-analysis", "10.2147/OTT.S101983"),
 "27287209": ("Krebber AM, Jansen F, Witte BI, et al", "Ann Oncol 2016;27(9):1754-60", "Stepped care targeting psychological distress in head and neck cancer and lung cancer patients: a randomized, controlled trial", "10.1093/annonc/mdw230"),
 "27438230": ("Ward MC, Ross RB, Koyfman SA, et al", "JAMA Otolaryngol Head Neck Surg 2016;142(12):1164-1170", "Modern Image-Guided Intensity-Modulated Radiotherapy for Oropharynx Cancer and Severe Late Toxic Effects: Implications for Clinical Trial Design", "10.1001/jamaoto.2016.1876"),
 "27485284": ("Goepfert RP, Lewin JS, Barrow MP, et al", "Int J Radiat Oncol Biol Phys 2017;97(4):700-708", "Long-Term, Prospective Performance of the MD Anderson Dysphagia Inventory in \"Low-Intermediate Risk\" Oropharyngeal Carcinoma After Intensity Modulated Radiation Therapy", "10.1016/j.ijrobp.2016.06.010"),
 "27528118": ("Nevens D, Duprez F, Daisne JF, et al", "Radiother Oncol 2017;122(2):171-177", "Reduction of the dose of radiotherapy to the elective neck in head and neck squamous cell carcinoma; a randomized clinical trial. Effect on late toxicity and tumor control", "10.1016/j.radonc.2016.08.009"),
 "27562477": ("Perry A, Lee SH, Cotton S, et al", "Cochrane Database Syst Rev 2016;2016(8):CD011112", "Therapeutic exercises for affecting post-treatment swallowing in people treated for advanced-stage head and neck cancers", "10.1002/14651858.CD011112.pub2"),
 "27595312": ("Gebre-Medhin M, Haghanegi M, Robert L, et al", "Acta Oncol 2016;55(11):1313-1317", "Dose-volume analysis of radiation-induced trismus in head and neck cancer patients", "10.1080/0284186X.2016.1221129"),
 "27627138": ("van der Geer SJ, Kamstra JI, Roodenburg JL, et al", "Acta Oncol 2016;55(11):1318-1323", "Predictors for trismus in patients receiving radiotherapy", "10.1080/0284186X.2016.1223341"),
 "28152219": ("Axelsson L, Silander E, Nyman J, et al", "Head Neck 2017;39(5):908-915", "Effect of prophylactic percutaneous endoscopic gastrostomy tube on swallowing in advanced head and neck cancer: A randomized controlled study", "10.1002/hed.24707"),
 "28295829": ("Gessert TG, Britt CJ, Maas AMW, et al", "Head Neck 2017;39(6):1189-1194", "Chondroradionecrosis of the larynx: 24-year University of Wisconsin experience", "10.1002/hed.24749"),
 "28444488": ("Messing BP, Ward EC, Lazarus CL, et al", "Dysphagia 2017;32(4):487-500", "Prophylactic Swallow Therapy for Patients with Head and Neck Cancer Undergoing Chemoradiotherapy: A Randomized Trial", "10.1007/s00455-017-9790-6"),
 "28498643": ("Moss WJ, Pang J, Orosco RK, et al", "Laryngoscope 2018;128(1):111-117", "Esophageal dilation in head and neck cancer patients: A systematic review and meta-analysis", "10.1002/lary.26618"),
 "28535154": ("Brown TE, Banks MD, Hughes BGM, et al", "Br J Cancer 2017;117(1):15-24", "Randomised controlled trial of early prophylactic feeding vs standard care in patients with head and neck cancer", "10.1038/bjc.2017.138"),
 "28797454": ("Brown T, Banks M, Hughes BGM, et al", "Oral Oncol 2017;72:17-25", "Impact of early prophylactic feeding on long term tube dependency outcomes in patients with head and neck cancer", "10.1016/j.oraloncology.2017.06.025"),
 "28943045": ("Wopken K, Bijl HP, Langendijk JA", "Radiother Oncol 2018;126(1):56-67", "Prognostic factors for tube feeding dependence after curative (chemo-) radiation in head and neck cancer: A systematic review of literature", "10.1016/j.radonc.2017.08.022"),
 "29111172": ("Cereda E, Cappello S, Colombo S, et al", "Radiother Oncol 2018;126(1):81-88", "Nutritional counseling with or without systematic use of oral nutritional supplements in head and neck cancer patients undergoing radiotherapy", "10.1016/j.radonc.2017.10.015"),
 "29122618": ("Zhou W, Wan YH, Chen Q, et al", "J Pain Symptom Manage 2018;55(3):737-744", "Effects of Tai Chi Exercise on Cancer-Related Fatigue in Patients With Nasopharyngeal Carcinoma Undergoing Chemoradiotherapy: A Randomized Controlled Trial", "10.1016/j.jpainsymman.2017.10.021"),
 "29171183": ("Norregaard C, Gronhoj C, Jensen D, et al", "Cancer Med 2018;7(1):87-94", "Cause-specific mortality in HPV+ and HPV- oropharyngeal cancer patients: insights from a population-based cohort", "10.1002/cam4.1264"),
 "29526341": ("Lee R, Yeo ST, Rogers SN, et al", "Br J Oral Maxillofac Surg 2018;56(4):283-291", "Randomised feasibility study to compare the use of Therabite with wooden spatulas to relieve and prevent trismus in patients with cancer of the head and neck", "10.1016/j.bjoms.2018.02.012"),
 "29542262": ("Rettig EM, Fakhry C, Hales RK, et al", "Head Neck 2018;40(7):1534-1547", "Pilot randomized controlled trial of a comprehensive smoking cessation intervention for patients with upper aerodigestive cancer undergoing radiotherapy", "10.1002/hed.25148"),
 "29580298": ("Alamoudi U, Taylor B, MacKay C, et al", "J Otolaryngol Head Neck Surg 2018;47(1):22", "Submental liposuction for the management of lymphedema following head and neck cancer treatment: a randomized controlled trial", "10.1186/s40463-018-0263-1"),
 "29650060": ("Paleri V, Patterson J, Rousseau N, et al", "Health Technol Assess 2018;22(16):1-144", "Gastrostomy versus nasogastric tube feeding for chemoradiation patients with head and neck cancer: the TUBE pilot RCT", "10.3310/hta22160"),
 "29726363": ("Greco E, Simic T, Ringash J, et al", "Int J Radiat Oncol Biol Phys 2018;101(2):421-444", "Dysphagia Treatment for Patients With Head and Neck Cancer Undergoing Radiation Therapy: A Meta-analysis Review", "10.1016/j.ijrobp.2018.01.097"),
 "29756397": ("Landeen KC, Spanos WC, Gromer L", "Head Neck 2018;40(7):1400-1405", "Topical superoxide dismutase in posttreatment fibrosis in patients with head and neck cancer", "10.1002/hed.25119"),
 "29952235": ("Zatarain LA, Smith DK, Deng J, et al", "Integr Cancer Ther 2018;17(3):960-967", "A Randomized Feasibility Trial to Evaluate Use of the Jaw Dynasplint to Prevent Trismus in Patients With Head and Neck Cancer Receiving Primary or Adjuvant Radiation-Based Therapy", "10.1177/1534735418784363"),
 "29961581": ("Kamal M, Mohamed ASR, Volpe S, et al", "Radiother Oncol 2018;128(3):442-451", "Radiotherapy dose-volume parameters predict videofluoroscopy-detected dysphagia per DIGEST after IMRT for oropharyngeal cancer: Results of a prospective registry", "10.1016/j.radonc.2018.06.013"),
 "30296472": ("Britton B, Baker AL, Wolfenden L, et al", "Int J Radiat Oncol Biol Phys 2019;103(2):353-362", "Eating As Treatment (EAT): A Stepped-Wedge, Randomized Controlled Trial of a Health Behavior Change Intervention Provided by Dietitians to Improve Nutrition in Patients With Head and Neck Cancer Undergoing Radiation Therapy (TROG 12.03)", "10.1016/j.ijrobp.2018.09.027"),
 "30629306": ("Van Daele DJ, Langmore SE, Krisciunas GP, et al", "Head Neck 2019;41(3):606-614", "The impact of time after radiation treatment on dysphagia in patients with head and neck cancer enrolled in a swallowing therapy program", "10.1002/hed.25344"),
 "30657398": ("Tsai CJ, Jackson A, Setton J, et al", "JCO Clin Cancer Inform 2017;1:1-7", "Modeling Dose Response for Late Dysphagia in Patients With Head and Neck Cancer in the Modern Era of Definitive Chemoradiation", "10.1200/CCI.17.00070"),
 "30723986": ("Hutchison AR, Cartmill B, Wall LR, et al", "Head Neck 2019;41(6):2024-2033", "Dysphagia optimized radiotherapy to reduce swallowing dysfunction severity in patients undergoing treatment for head and neck cancer: A systematized scoping review", "10.1002/hed.25688"),
 "30776452": ("Bourgier C, Auperin A, Rivera S, et al", "Int J Radiat Oncol Biol Phys 2019;104(2):365-373", "Pravastatin Reverses Established Radiation-Induced Cutaneous and Subcutaneous Fibrosis in Patients With Head and Neck Cancer: Results of the Biology-Driven Phase 2 Clinical Trial Pravacur", "10.1016/j.ijrobp.2019.02.024"),
 "30919154": ("Samuel SR, Maiya AG, Fernandes DJ, et al", "Support Care Cancer 2019;27(10):3913-3920", "Effectiveness of exercise-based rehabilitation on functional capacity and quality of life in head and neck cancer patients receiving chemo-radiotherapy", "10.1007/s00520-019-04750-z"),
 "30928200": ("Li H, Yao Q, Huang X, et al", "Eur Ann Otorhinolaryngol Head Neck Dis 2019;136(4):251-255", "Therapeutic effect of pregabalin on radiotherapy-induced trismus in nasopharyngeal carcinoma patients", "10.1016/j.anorl.2018.10.018"),
 "30937304": ("Orell H, Schwab U, Saarilahti K, et al", "Front Nutr 2019;6:22", "Nutritional Counseling for Head and Neck Cancer Patients Undergoing (Chemo) Radiotherapy-A Prospective Randomized Trial", "10.3389/fnut.2019.00022"),
 "30965213": ("Ham JC, Driessen CM, Hendriks MP, et al", "Eur J Cancer 2019;113:32-40", "Prophylactic antibiotics reduce hospitalisations and cost in locally advanced head and neck cancer patients treated with chemoradiotherapy: A randomised phase 2 study", "10.1016/j.ejca.2019.02.013"),
 "31015170": ("Smith J, Nastasi D, Tso R, et al", "Radiother Oncol 2019;135:51-57", "The effects of continued smoking in head and neck cancer patients treated with radiotherapy: A systematic review and meta-analysis", "10.1016/j.radonc.2019.02.021"),
 "31055641": ("Taito M, Taito S, Banno M, et al", "Eur Arch Otorhinolaryngol 2019;276(6):1573-1583", "Voice rehabilitation for laryngeal cancer after radiotherapy: a systematic review and meta-analysis", "10.1007/s00405-019-05452-2"),
 "31184260": ("Aylward A, Abdelaziz S, Hunt JP, et al", "Otolaryngol Head Neck Surg 2019;161(4):643-651", "Rates of Dysphagia-Related Diagnoses in Long-Term Survivors of Head and Neck Cancers", "10.1177/0194599819850154"),
 "31215723": ("Watters AL, Cope S, Keller MN, et al", "Head Neck 2019;41(9):3408-3421", "Prevalence of trismus in patients with head and neck cancer: A systematic review with meta-analysis", "10.1002/hed.25836"),
 "31422201": ("Ham JC, van Herpen CML, Driessen CML, et al", "Oral Oncol 2019;96:105-112", "Health-related quality of life of patients treated with chemoradiotherapy plus or minus prophylactic antibiotics to reduce the number of pneumonias for locally advanced head and neck cancer, the PANTAP study", "10.1016/j.oraloncology.2019.07.014"),
 "31441572": ("Aggarwal P, Zaveri JS, Goepfert RP, et al", "Head Neck 2019;41(11):3880-3894", "Swallowing-related outcomes associated with late lower cranial neuropathy in long-term oropharyngeal cancer survivors: cross-sectional survey analysis", "10.1002/hed.25923"),
 "31685429": ("Bragante KC, Groisman S, Carboni C, et al", "Oral Surg Oral Med Oral Pathol Oral Radiol 2020;129(1):27-38", "Efficacy of exercise therapy during radiotherapy to prevent reduction in mouth opening in patients with head and neck cancer: A randomized controlled trial", "10.1016/j.oooo.2019.09.011"),
 "31701267": ("van der Geer SJ, Reintsema H, Kamstra JI, et al", "Support Care Cancer 2020;28(1):9-11", "The use of stretching devices for treatment of trismus in head and neck cancer patients: a randomized controlled trial", "10.1007/s00520-019-05075-7"),
 "31748905": ("Sayed R, El Wakeel L, Saad AS, et al", "Med Oncol 2019;37(1):8", "Pentoxifylline and vitamin E reduce the severity of radiotherapy-induced oral mucositis and dysphagia in head and neck cancer patients: a randomized, controlled study", "10.1007/s12032-019-1334-5"),
 "31810944": ("Morimoto M, Bijl HP, VAN DER Schaaf A, et al", "Anticancer Res 2019;39(12):6787-6798", "Development of Normal Tissue Complication Probability Model for Trismus in Head and Neck Cancer Patients Treated With Radiotherapy: The Role of Dosimetric and Clinical Factors", "10.21873/anticanres.13894"),
 "31903689": ("Wall LR, Ward EC, Cartmill B, et al", "Head Neck 2020;42(5):873-885", "Prophylactic swallowing therapy for patients with head and neck cancer: A three-arm randomized parallel-group trial", "10.1002/hed.26060"),
 "32112600": ("Karsten RT, van der Molen L, Hamming-Vrieze O, et al", "Head Neck 2020;42(8):1907-1918", "Long-term swallowing, trismus, and speech outcomes after combined chemoradiotherapy and preventive rehabilitation for head and neck cancer; 10-year plus update", "10.1002/hed.26120"),
 "32184121": ("Maddalo M, Borghetti P, Tomasini D, et al", "Int J Radiat Oncol Biol Phys 2020;107(3):469-477", "Cetuximab and Radiation Therapy Versus Cisplatin and Radiation Therapy for Locally Advanced Head and Neck Cancer: Long-Term Survival and Toxicity Outcomes of a Randomized Phase 2 Trial", "10.1016/j.ijrobp.2020.02.637"),
 "32488435": ("Ridner SH, Dietrich MS, Deng J, et al", "Support Care Cancer 2021;29(2):795-803", "Advanced pneumatic compression for treatment of lymphedema of the head and neck: a randomized wait-list controlled trial", "10.1007/s00520-020-05540-8"),
 "32531393": ("", "Int J Radiat Oncol Biol Phys 2020;107(3):606", "Erratum to: Britton B, Baker AL, Wolfenden L, Wratten C, Bauer J, Beck AK, McCarter K, Harrowfield J, Isenring E, Tang C, Oldmeadow C, and Carter G. Eating As Treatment (EAT): A Stepped-Wedge, Randomized Controlled Trial of a Health Behavior Change Intervention Provided by Dietitians to Improve Nutrition in Patients With Head and Neck Cancer Undergoing Radiation Therapy (TROG 12.03). Int J Radiat Oncol Biol Phys 2019", "10.1016/j.ijrobp.2020.03.010"),
 "32594952": ("Mello AT, Borges DS, de Lima LP, et al", "Br J Nutr 2021;125(5):530-547", "Effect of oral nutritional supplements with or without nutritional counselling on mortality, treatment tolerance and quality of life in head-and-neck cancer patients receiving (chemo)radiotherapy: a systematic review and meta-analysis", "10.1017/S0007114520002329"),
 "32660345": ("Reddy PD, Yan F, Nguyen SA, et al", "Otolaryngol Head Neck Surg 2021;164(2):234-243", "Factors Influencing the Development of Pneumonia in Patients With Head and Neck Cancer: A Meta-analysis", "10.1177/0194599820938011"),
 "32698963": ("Jensen KH, Vogelius I, Kristensen CA, et al", "Clin Oncol (R Coll Radiol) 2021;33(1):57-63", "Early Mortality after Radical Radiotherapy in Head and Neck Cancer - A Nationwide Analysis from the Danish Head and Neck Cancer Group (DAHANCA) Database", "10.1016/j.clon.2020.07.004"),
 "32805634": ("Gharzai LA, Li P, Schipper MJ, et al", "Oral Oncol 2020;111:104853", "Characterization of very late dysphagia after chemoradiation for oropharyngeal squamous cell carcinoma", "10.1016/j.oraloncology.2020.104853"),
 "32806995": ("Wu MP, Goldsmith T, Holman A, et al", "Otolaryngol Head Neck Surg 2021;164(3):608-615", "Risk Factors for Laryngectomy for Dysfunctional Larynx After Organ Preservation Protocols: A Case-Control Analysis", "10.1177/0194599820947702"),
 "32866561": ("Kanayama N, Otozai S, Yoshii T, et al", "Radiother Oncol 2020;151:266-272", "Death unrelated to cancer and death from aspiration pneumonia after definitive radiotherapy for head and neck cancer", "10.1016/j.radonc.2020.08.015"),
 "32890607": ("Shao CH, Chiang CC, Huang TW", "Radiother Oncol 2020;151:249-255", "Exercise therapy for cancer treatment-induced trismus in patients with head and neck cancer: A systematic review and meta-analysis of randomized controlled trials", "10.1016/j.radonc.2020.08.024"),
 "32936874": ("Boisselier P, Kaminsky MC, Thezenas S, et al", "Am J Clin Nutr 2020;112(6):1523-1531", "A double-blind phase III trial of immunomodulating nutritional formula during adjuvant chemoradiotherapy in head and neck cancer patients: IMPATOX", "10.1093/ajcn/nqaa227"),
 "32938468": ("Gupta T, Sinha S, Ghosh-Laskar S, et al", "Radiat Oncol 2020;15(1):218", "Intensity-modulated radiation therapy versus three-dimensional conformal radiotherapy in head and neck squamous cell carcinoma: long-term and mature outcomes of a prospective randomized trial", "10.1186/s13014-020-01666-5"),
 "33111977": ("Ozdemir K, Keser I, Duzlu M, et al", "Laryngoscope 2021;131(5):E1550-E1557", "The Effects of Clinical and Home-based Physiotherapy Programs in Secondary Head and Neck Lymphedema", "10.1002/lary.29205"),
 "33141060": ("Noel CW, Forner D, Wu V, et al", "Oral Oncol 2020;111:105039", "Predictors of surgical readmission, unplanned hospitalization and emergency department use in head and neck oncology: A systematic review", "10.1016/j.oraloncology.2020.105039"),
 "33159422": ("Hu Q, Zhao D", "Eur J Cancer Care (Engl) 2021;30(1):e13355", "Effects of resistance exercise on complications, cancer-related fatigue and quality of life in nasopharyngeal carcinoma patients undergoing chemoradiotherapy: A randomised controlled trial", "10.1111/ecc.13355"),
 "33352439": ("Banda KJ, Chu H, Kao CC, et al", "Int J Nurs Stud 2021;114:103827", "Swallowing exercises for head and neck cancer patients: A systematic review and meta-analysis of randomized control trials", "10.1016/j.ijnurstu.2020.103827"),
 "33487281": ("Lyra MMF, Meira JEC, Guedes GDS, et al", "Clin Nutr ESPEN 2021;41:30-41", "Immunonutrition in head and neck cancer: Systematic review and metanalysis of its clinical and nutritional effects", "10.1016/j.clnesp.2020.12.014"),
 "33538759": ("Aggarwal P, Goepfert RP, Garden AS, et al", "JAMA Otolaryngol Head Neck Surg 2021;147(5):469-478", "Risk and Clinical Risk Factors Associated With Late Lower Cranial Neuropathy in Long-term Oropharyngeal Squamous Cell Carcinoma Survivors", "10.1001/jamaoto.2020.5269"),
 "33545258": ("Van den Bosch L, van der Schaaf A, van der Laan HP, et al", "Radiother Oncol 2021;157:147-154", "Comprehensive toxicity risk profiling in radiation therapy for head and neck cancer: A new concept for individually optimised treatment", "10.1016/j.radonc.2021.01.024"),
 "33580567": ("Greco E, Ringash J, Tomlinson G, et al", "Head Neck 2021;43(5):1610-1620", "Presence and duration of feeding tube in a 5-year cohort of patients with head and neck cancer treated with curative intensity-modulated radiation therapy", "10.1002/hed.26638"),
 "33956062": ("Aggarwal P, Hutcheson KA, Garden AS, et al", "JAMA Otolaryngol Head Neck Surg 2021;147(7):615-623", "Association of Risk Factors With Patient-Reported Voice and Speech Symptoms Among Long-term Survivors of Oropharyngeal Cancer", "10.1001/jamaoto.2021.0698"),
 "34117531": ("Hajdu SF, Wessel I, Dalton SO, et al", "Dysphagia 2022;37(4):749-762", "Swallowing Exercise During Head and Neck Cancer Treatment: Results of a Randomized Trial", "10.1007/s00455-021-10320-5"),
 "34488836": ("Kim D, Nam J, Kim W, et al", "Radiat Oncol 2021;16(1):172", "Radiotherapy dose-volume parameters predict facial lymphedema after concurrent chemoradiation for nasopharyngeal carcinoma", "10.1186/s13014-021-01901-7"),
 "34544466": ("He QS, Wang ZP, Li ZJ, et al", "Radiat Oncol 2021;16(1):185", "Increased risk of cerebrovascular mortality in head and neck cancer survivors aged  65 years treated with definitive radiotherapy: a population-based cohort study", "10.1186/s13014-021-01913-3"),
 "34806530": ("Karlsson T, Tuomi L, Finizia C", "Acta Oncol 2022;61(3):349-356", "Effect of voice rehabilitation following radiotherapy for laryngeal cancer - a 3-year follow-up of a randomised controlled trial", "10.1080/0284186X.2021.1995891"),
 "34857252": ("Mellors K, Ye X, Van Den Brande J, et al", "Clin Nutr ESPEN 2021;46:87-98", "Comparison of prophylactic percutaneous endoscopic gastrostomy with reactive enteral nutrition in patients with head and neck cancer undergoing radiotherapy or chemoradiotherapy: A systematic review", "10.1016/j.clnesp.2021.09.724"),
 "35000532": ("Ashour MG, Shouman TH, Hassouna AH, et al", "Acta Oncol 2022;61(2):134-140", "Swallowing sparing intensity modulated radiotherapy versus standard parotid sparing intensity-modulated radiotherapy for treatment of head and neck cancer: a randomized clinical trial", "10.1080/0284186X.2021.2022198"),
 "35068016": ("Tuomi L, Dotevall H, Bergquist H, et al", "Head Neck 2022;44(4):862-875", "The effect of the Shaker head-lift exercise on swallowing function following treatment for head and neck cancer: Results from a randomized, controlled trial with videofluoroscopic evaluation", "10.1002/hed.26982"),
 "35244947": ("Bossola M, Antocicco M, Pepe G", "JPEN J Parenter Enteral Nutr 2022;46(6):1258-1269", "Tube feeding in patients with head and neck cancer undergoing chemoradiotherapy: A systematic review", "10.1002/jpen.2360"),
 "35297966": ("McMillan H, Barbon CEA, Cardoso R, et al", "JAMA Otolaryngol Head Neck Surg 2022;148(5):418-425", "Manual Therapy for Patients With Radiation-Associated Trismus After Head and Neck Cancer", "10.1001/jamaoto.2022.0082"),
 "35326920": ("Wang YH, Huang YA, Chen IH, et al", "Healthcare (Basel) 2022;10(3):442", "Exercise for Trismus Prevention in Patients with Head and Neck Cancer: A Network Meta-Analysis of Randomized Controlled Trials", "10.3390/healthcare10030442"),
 "35343369": ("Atar S, Atar Y, Uygan U, et al", "Physiother Theory Pract 2023;39(9):1832-1846", "The efficacy of Kinesio taping on lymphedema following head and neck cancer therapy: a randomized, double blind, sham-controlled trial", "10.1080/09593985.2022.2056862"),
 "35395275": ("Jensen KH, Vogelius IR, Bernsdorf M, et al", "Radiother Oncol 2022;171:1-6", "Early non-cancer mortality risk prediction after curative-intent radiotherapy or chemoradiotherapy for head and neck squamous cell carcinoma", "10.1016/j.radonc.2022.03.020"),
 "35698446": ("Jung YS, Lee D, Jung KW, et al", "Cancer Res Treat 2023;55(1):50-60", "Long-term Survivorship and Non-cancer Competing Mortality in Head and Neck Cancer: A Nationwide Population-Based Study in South Korea", "10.4143/crt.2021.1086"),
 "35805060": ("Paillaud E, Brugel L, Bertolus C, et al", "Cancers (Basel) 2022;14(13):3290", "Effectiveness of Geriatric Assessment-Driven Interventions on Survival and Functional and Nutritional Status in Older Patients with Head and Neck Cancer: A Randomized Controlled Trial (EGeSOR)", "10.3390/cancers14133290"),
 "36115962": ("Rades D, Zwaan I, Cacicedo J, et al", "BMC Cancer 2022;22(1):989", "Impact of a mobile application (reminder app) on acute toxicity during radiotherapy of head-and-neck cancer - results of a randomized phase III trial (RAREST-02)", "10.1186/s12885-022-10088-3"),
 "36121560": ("Baudelet M, Duprez F, Van den Steen L, et al", "Dysphagia 2023;38(3):886-895", "Increasing Adherence to Prophylactic Swallowing Exercises During Head and Neck Radiotherapy: The Multicenter, Randomized Controlled PRESTO-Trial", "10.1007/s00455-022-10513-6"),
 "36549347": ("Caudell JJ, Torres-Saavedra PA, Rosenthal DI, et al", "Int J Radiat Oncol Biol Phys 2023;116(3):533-543", "Long-Term Update of NRG/RTOG 0522: A Randomized Phase 3 Trial of Concurrent Radiation and Cisplatin With or Without Cetuximab in Locoregionally Advanced Head and Neck Cancer", "10.1016/j.ijrobp.2022.12.015"),
 "36912016": ("Ghosh Laskar S, Sinha S, Gupta M, et al", "Head Neck 2023;45(5):1226-1236", "Prophylactic versus reactive feeding approach in patients undergoing adjuvant radiation therapy for oral cavity squamous cell carcinoma: A propensity score matched-pair analysis", "10.1002/hed.27336"),
 "37154829": ("Fahy E, Brooker RC, Fleming JC, et al", "Support Care Cancer 2023;31(6):328", "A review of unplanned admissions in head and neck cancer patients undergoing oncological treatment", "10.1007/s00520-023-07770-y"),
 "37237097": ("Perez IMM, Perez SEM, Garcia RP, et al", "Sci Rep 2023;13(1):8523", "Exercise-based rehabilitation on functionality and quality of life in head and neck cancer survivors. A systematic review and meta-analysis", "10.1038/s41598-023-35503-y"),
 "37382963": ("Cheng JT, Leite VF, Tennison JM, et al", "JAMA Otolaryngol Head Neck Surg 2023;149(8):743-753", "Rehabilitation Interventions for Head and Neck Cancer-Associated Lymphedema: A Systematic Review", "10.1001/jamaoto.2023.1473"),
 "37423227": ("Nutting C, Finneran L, Roe J, et al", "Lancet Oncol 2023;24(8):868-880", "Dysphagia-optimised intensity-modulated radiotherapy versus standard intensity-modulated radiotherapy in patients with head and neck cancer (DARS): a phase 3, multicentre, randomised, controlled trial", "10.1016/S1470-2045(23)00265-6"),
 "37550571": ("Baudelet M, Van den Steen L, Duprez F, et al", "Dysphagia 2024;39(2):267-281", "Prophylactic Swallowing Therapy During Head-and-Neck Cancer Radiotherapy: Effect of Service-Delivery Mode and Overall Adherence Level on Swallowing Function and Muscle Strength-the PRESTO Trial", "10.1007/s00455-023-10609-7"),
 "37578414": ("", "Int J Radiat Oncol Biol Phys 2023;117(3):774-776", "Erratum to: Caudell JJ, Torres-Saavedra PA, Rosenthal DI, Axelrod RS, et al. Long-Term Update of NRG/RTOG 0522: A Randomized Phase 3 Trial of Concurrent Radiation and Cisplatin With or Without Cetuximab in Locoregionally Advanced Head and Neck Cancer. Int J Radiat Oncol Biol Phys 2023;116:533-543", "10.1016/j.ijrobp.2023.07.014"),
 "37584752": ("Petersson K, Finizia C, Pauli N, et al", "Eur Arch Otorhinolaryngol 2023;280(12):5445-5457", "A randomized controlled study evaluating the head-lift exercise in head and neck cancer patients with radiation-induced dysphagia: effect on swallowing function and health-related quality of life over 12 months", "10.1007/s00405-023-08183-7"),
 "37585677": ("Lin ZC, Bennett MH, Hawkins GC, et al", "Cochrane Database Syst Rev 2023;8(8):CD005005", "Hyperbaric oxygen therapy for late radiation tissue injury", "10.1002/14651858.CD005005.pub5"),
 "37856185": ("Sprave T, Pfaffenlehner M, Stoian R, et al", "J Med Internet Res 2023;25:e46189", "App-Controlled Treatment Monitoring and Support for Patients With Head and Neck Cancer Undergoing Radiotherapy: Results From a Prospective Randomized Controlled Trial", "10.2196/46189"),
 "38019227": ("Batham S, Gupta S, Ghosh A, et al", "Asian Pac J Cancer Prev 2023;24(11):3697-3704", "Comparative Study of Dysphagia-optimized Intensity Modulated Radiotherapy (Do-IMRT) and Standard Intensity Modulated Radiotherapy (S-IMRT) and Its Clinical Correlation in Head and Neck Cancer Patients", "10.31557/APJCP.2023.24.11.3697"),
 "38220581": ("Paetkau O, Weppler S, Kwok J, et al", "Clin Oncol (R Coll Radiol) 2024;36(3):173-182", "Pharyngeal Constrictor Dose-Volume Histogram Metrics and Patient-Reported Dysphagia in Head and Neck Radiotherapy", "10.1016/j.clon.2024.01.002"),
 "38320712": ("Britton B, Baker AL, Wolfenden L, et al", "Int J Radiat Oncol Biol Phys 2024;119(4):1166-1170", "Five-Year Mortality Outcomes for Eating As Treatment (EAT), a Health Behavior Change Intervention to Improve Nutrition in Patients With Head and Neck Cancer: A Stepped-Wedge, Randomized Controlled Trial", "10.1016/j.ijrobp.2024.01.205"),
 "38335935": ("Lafont C, Paillaud E, Bertolus C, et al", "J Natl Cancer Inst 2024;116(5):758-763", "Geriatric assessment and quality of life for 2 years in older patients with head and neck cancer", "10.1093/jnci/djae027"),
 "38618607": ("Paim ED, Sugueno LA, Martins VB, et al", "Int Arch Otorhinolaryngol 2024;28(2):e339-e349", "Electrical Stimulation for Treatment of Dysphagia Post Head Neck Cancer: A Systematic Review and Meta-Analysis", "10.1055/s-0043-1761175"),
 "38688777": ("Karlsson T, Tuomi L, Finizia C", "J Voice 2026;40(5):1412-1422", "Do Effects of Voice Rehabilitation in Patients Irradiated for Laryngeal Cancer Remain 5 Years Postradiotherapy?", "10.1016/j.jvoice.2024.03.002"),
 "38702757": ("Jimenez-Labaig P, Aymerich C, Brana I, et al", "JNCI Cancer Spectr 2024;8(3):pkae031", "A comprehensive examination of mental health in patients with head and neck cancer: systematic review and meta-analysis", "10.1093/jncics/pkae031"),
 "38725825": ("Borges MM, Malta CE, Ribeiro RS, et al", "J Clin Exp Dent 2024;16(4):e503-e515", "Chemotherapy increases the prevalence of radiotherapy-related trismus in head and neck cancer patients: A systematic review and meta-analysis", "10.4317/jced.61385"),
 "38740309": ("McDowell L, King MT, Hutcheson KA, et al", "Int J Radiat Oncol Biol Phys 2024;120(3):805-822", "A Hard Truth to Swallow: Critically Evaluating the MD Anderson Dysphagia Inventory (MDADI) as an Endpoint in Human Papillomavirus-associated Oropharyngeal Cancer Trials", "10.1016/j.ijrobp.2024.05.005"),
 "38833872": ("Wei J, Chen Y, Su J, et al", "Clin Nutr 2024;43(7):1717-1723", "Effects of early nutritional intervention on oral mucositis and basic conditions in patients receiving radiotherapy for head and neck cancer: Randomized controlled trial (ChiCTR2000031418)", "10.1016/j.clnu.2024.05.029"),
 "38840131": ("Jin X, Fan Y, Guo C, et al", "Int J Nurs Pract 2024;30(6):e13277", "Effect of nonpharmacological interventions on nutrition status, complications and quality of life in head and neck cancer patients undergoing radiotherapy: A systematic review and meta-analysis", "10.1111/ijn.13277"),
 "38847986": ("Koh JH, Lim CYJ, Tan LTP, et al", "Ann Surg Oncol 2024;31(9):6049-6064", "Prevalence and Association of Sarcopenia with Mortality in Patients with Head and Neck Cancer: A Systematic Review and Meta-Analysis", "10.1245/s10434-024-15510-7"),
 "38873861": ("Shinn EH, Garden AS, Chen M, et al", "Head Neck 2024;46(11):2878-2889", "Self-management intervention improves patient adherence to swallowing exercises during radiation for head and neck cancer", "10.1002/hed.27832"),
 "38951291": ("Dai YM, Virtanen H, Zhu Y, et al", "Support Care Cancer 2024;32(7):470", "Effectiveness of mHealth intervention for trismus exercise in patients with head and neck cancer undergoing proton and heavy ion therapy: a randomized control trial", "10.1007/s00520-024-08679-w"),
 "39018960": ("Bojesen M, Juhl CB, Norgaard B", "Eur J Oncol Nurs 2024;72:102668", "Prevention of weight loss in patients with head and neck cancer in ongoing radiation or chemoradiation therapy-A systematic review and meta-analysis", "10.1016/j.ejon.2024.102668"),
 "39091121": ("Petersson K, Finizia C, Pauli N, et al", "Head Neck 2025;47(1):159-174", "Preventing radiation-induced dysphagia and trismus in head and neck cancer-A randomized controlled trial", "10.1002/hed.27886"),
 "39095285": ("Pettersson N, Andersson E, Pauli N, et al", "Clin Oncol (R Coll Radiol) 2024;36(10):e388-e397", "Decreased Rates of Radiation-induced Trismus and Lowered Mastication Structure Doses in Patients Treated for Head and Neck Cancer During the Last Two Decades", "10.1016/j.clon.2024.07.003"),
 "39138648": ("Levin EG, Ritter A, Bachar G, et al", "Head Neck 2025;47(1):300-308", "Management of laryngeal chondroradionecrosis: A single-center experience", "10.1002/hed.27919"),
 "39366485": ("Yang L, Hao G, Yang W, et al", "J Stomatol Oral Maxillofac Surg 2025;126(3):102104", "The impact of different timing of mouth opening exercises on trismus in postoperative radiotherapy patients with oral cancer", "10.1016/j.jormas.2024.102104"),
 "39403814": ("Qasem M, Qasem N, Kinshuck A, et al", "Otolaryngol Head Neck Surg 2025;172(2):375-385", "Long-Term Laryngeal Function and Quality of Life Following Treatment of Early Glottic Cancer: A Meta-Analysis", "10.1002/ohn.1011"),
 "39572312": ("Nayak SG, Sharan K, Nagaraja R, et al", "Semin Oncol Nurs 2025;41(1):151755", "Effectiveness of Exercise-Based Interventions on Fatigue among Head and Neck Cancer Patients on Radiotherapy: Systematic Review with Meta-Analysis", "10.1016/j.soncn.2024.151755"),
 "39576571": ("Saghafi E, Kadhim K, Andas CA, et al", "J Cancer Surviv 2026;20(3):1145-1156", "Jaw exercise in head and neck cancer patients for prevention of temporomandibular disorders: a randomized controlled trial", "10.1007/s11764-024-01717-w"),
 "39586358": ("Jimenez-Labaig P, Aymerich C, Rullan A, et al", "Radiother Oncol 2025;202:110649", "Prevalence of depressive and anxiety symptoms in patients with head and neck cancer undergoing radiotherapy: A systematic review and meta-analysis of longitudinal studies", "10.1016/j.radonc.2024.110649"),
 "39783857": ("Li J, Gao Z, Li S, et al", "Cancer Med 2025;14(1):1-12", "The Effect of Expressive Writing on the Experiences of Head and Neck Cancer Patients Undergoing Radiotherapy: A Randomized Controlled Trial", "10.1002/cam4.70595"),
 "39903480": ("Jiang W, Zhang H, Dou S, et al", "J Am Nutr Assoc 2025;44(6):498-507", "Effectiveness of Early Oral Nutritional Supplementation in Preventing Weight Loss in Head and Neck Cancer Patients Undergoing Postoperative Radiotherapy or Chemoradiotherapy: A Prospective Randomized Controlled Trial", "10.1080/27697061.2025.2458277"),
 "39913160": ("McMillan H, Warneke CL, Buoy S, et al", "JAMA Otolaryngol Head Neck Surg 2025;151(4):319-327", "Manual Therapy for Fibrosis-Related Late Effect Dysphagia in Head and Neck Cancer Survivors: The MANTLE Nonrandomized Clinical Trial", "10.1001/jamaoto.2024.5157"),
 "40013496": ("Zhang Y, Zhu Y, Zhang L, et al", "J Oral Rehabil 2025;52(6):847-858", "Normalcy of Swallowing in Head and Neck Cancer Patients Undergoing Particle Therapy Supported by Combined Swallowing Training and Feeding Management: A Randomised Controlled Trial", "10.1111/joor.13939"),
 "40023984": ("de Vette SPM, van Rijn-Dekker MI, Van den Bosch L, et al", "Oral Oncol 2025;163:107224", "Evaluation of a comprehensive set of normal tissue complication probability models for patients with head and neck cancer in an international cohort", "10.1016/j.oraloncology.2025.107224"),
 "40063657": ("Zhao M, Yao J, Wang J, et al", "PLoS One 2025;20(3):e0318577", "Effectiveness of rehabilitation training on radiotherapy-related abnormalities of voice function in head and neck cancer patients: A systematic review and meta-analysis", "10.1371/journal.pone.0318577"),
 "40157543": ("Gawryszuk A, van der Laan HP, Vergeer MR, et al", "Radiother Oncol 2025;207:110871", "Improved NTCP model for late radiation-induced aspiration based on dose delivered to specific aspiration-related OARs", "10.1016/j.radonc.2025.110871"),
 "40179796": ("Guillen-Sola A, Bofill-Soler N, Pera-Cegarra O, et al", "Rehabilitacion (Madr) 2025;59(2):100904", "The ReDyor study: Effects of prophylactic swallowing exercises on dysphagia and quality of life in patients with head and neck cancer receiving chemoradiation therapy, a randomized clinical trial", "10.1016/j.rh.2025.100904"),
 "40187239": ("Lin JB, Liu SH, Leu YS, et al", "Oral Oncol 2025;164:107291", "Impact of radiation dose to the swallowing organs on death from aspiration pneumonia in oral cavity cancer", "10.1016/j.oraloncology.2025.107291"),
 "40233286": ("van den Bosch S, Doornaert PAH, Hoebers FJP, et al", "J Clin Oncol 2025;43(23):2583-2594", "Clinical Benefit and Safety of Reduced Elective Dose in Definitive Radiotherapy for Head and Neck Squamous Cell Carcinoma: The UPGRADE-RT Multicenter Randomized Controlled Trial", "10.1200/JCO-24-02194"),
 "40285885": ("de-la-Cruz-Fernandez L, Galiano-Castillo N, Galvan-Banqueri P, et al", "Support Care Cancer 2025;33(5):420", "Lymphedema management in patients with head and neck cancer: a systematic review of randomized controlled trials on physical therapy interventions", "10.1007/s00520-025-09438-1"),
 "40542130": ("Harpso M, Andreassen CN, Offersen BV", "Strahlenther Onkol 2025;201(10):1044-1048", "Pentoxifylline and vitamin E for treating radiation-induced fibrosis in breast and head and neck cancer patients", "10.1007/s00066-025-02423-x"),
 "40662454": ("Laskar SG, Sinha S, Jeeva M, et al", "Head Neck 2025;47(12):3301-3309", "Prophylactic Versus Reactive (PvR) Feeding in Patients Undergoing (Chemo)radiation in Head and Neck Cancers: Results of a Phase III Randomized Controlled Trial", "10.1002/hed.28244"),
 "40684734": ("Lafont C, Paillaud E, Jean C, et al", "Eur J Cancer 2025;227:115630", "Patient-related prognostic factors in older adults with head and neck cancer: The EGeSOR clinical trial", "10.1016/j.ejca.2025.115630"),
 "40773982": ("Deng J, Murphy BA, Andersen LP, et al", "Oral Oncol 2025;168:107556", "Feasibility and preliminary efficacy of a lymphedema and fibrosis self-management program for head and neck cancer survivors: a pilot randomized controlled trial", "10.1016/j.oraloncology.2025.107556"),
 "40849977": ("Zhang J, Fan Y, Pu M, et al", "Eur J Oncol Nurs 2025;78:102960", "Prevalence and risk factors for critical weight loss among patients with head and neck cancer undergoing radiotherapy: A systematic review and meta-analysis", "10.1016/j.ejon.2025.102960"),
 "40927975": ("Takada T, Tambas M, Clementel E, et al", "Cochrane Database Syst Rev 2025;9(9):CD014745", "Prognostic models for radiation-induced complications after radiotherapy in head and neck cancer patients", "10.1002/14651858.CD014745.pub2"),
 "40945311": ("Hagren A, Sjovall J, Brogardh C, et al", "Oral Oncol 2025;169:107671", "Head and neck lymphedema after radiotherapy - Prevalence, changes and associated factors - a prospective observational cohort study", "10.1016/j.oraloncology.2025.107671"),
 "41033356": ("de Vette SPM, Neh H, van der Hoek L, et al", "Radiother Oncol 2025;213:111169", "Deep learning NTCP model for late dysphagia after radiotherapy for head and neck cancer patients based on 3D dose, CT and segmentations", "10.1016/j.radonc.2025.111169"),
 "41044659": ("El Hadji S, Teguh DN, Ridderikhof ML", "Radiat Oncol 2025;20(1):149", "Hyperbaric oxygen therapy for late radiation tissue toxicity injury after head and neck cancer: a systematic review of the literature", "10.1186/s13014-025-02680-1"),
 "41057084": ("van den Bosch S, Cox MC, Doornaert PAH, et al", "Radiother Oncol 2025;213:111196", "Dose de-escalation of elective neck irradiation in head and neck cancer: A secondary analysis of acute toxicity findings from the randomized controlled UPGRADE-RT trial", "10.1016/j.radonc.2025.111196"),
 "41086689": ("Wu T, Han T, Feng Z, et al", "Eur J Oncol Nurs 2025;79:103000", "Effectiveness and determinants of a digital health application-delivered intervention to promote rehabilitation exercises in non-adherent head and neck cancer patients: A clinical trial", "10.1016/j.ejon.2025.103000"),
 "41118619": ("Salz T, Dressler EV, Kittel C, et al", "JCO Oncol Pract 2025;21(12):1786-1799", "Impact of an Electronic Patient-Reported Outcome-Informed Clinical Decision Support Tool on Clinical Discussions With Head and Neck Cancer Survivors: Findings From the HN-STAR Randomized Controlled Trial (WF-1805CD)", "10.1200/OP-25-00867"),
 "41138858": ("Linden SML, Philippens MEP, Sher DJ, et al", "Radiother Oncol 2026;214:111226", "Risk of dysfunctional larynx after radiotherapy for early-stage glottic laryngeal cancer: A systematic review and meta-analysis", "10.1016/j.radonc.2025.111226"),
 "41221895": ("Rosen R, Richter J, Cabrera CI, et al", "Otolaryngol Head Neck Surg 2026;174(1):1-16", "Long-Term Opioid Use After Treatment of Head and Neck Cancers: A Systematic Review and Meta-analysis", "10.1002/ohn.70024"),
 "41325872": ("Guan C, Lu T, Zhan C, et al", "Int J Radiat Oncol Biol Phys 2026;125(3):795-807", "Effects of Nutritional Interventions on Quality of Life in Patients with Nasopharyngeal Carcinoma Undergoing Radiation Therapy Based on Dynamic Nutritional Risk Screening and Assessment: An Open-Label Single-Center Randomized Phase 3 Trial", "10.1016/j.ijrobp.2025.11.052"),
 "41340588": ("Shah AH, Nguyen MT, Nguyen SA, et al", "Head Neck 2026;48(2):597-623", "Longitudinal Patterns of Radiation-Associated Dysphagia in Patients With Head and Neck Cancer: A Systematic Review", "10.1002/hed.70107"),
 "41391462": ("Frank SJ, Busse PM, Lee JJ, et al", "Lancet 2026;407(10524):174-184", "Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial", "10.1016/S0140-6736(25)01962-2"),
 "41396606": ("Pei Y, Wang J, Li J, et al", "JAMA Netw Open 2025;8(12):e2547590", "Multidisciplinary Team Support for Patients With Head and Neck Cancer Receiving Radiotherapy: A Randomized Clinical Trial", "10.1001/jamanetworkopen.2025.47590"),
 "41400716": ("Vinches M, Janiszewski C, Thezenas S, et al", "Support Care Cancer 2025;34(1):35", "Evaluation of physical rehabilitation in patients receiving curative treatment for head and neck cancer: The NUTRIMOUV randomized phase II trial", "10.1007/s00520-025-10265-7"),
 "41520731": ("Elsharief MM, Hassouna AH, Shouman T, et al", "Radiother Oncol 2026;216:111376", "Single vocal cord irradiation (SVCI) vs whole laryngeal radiotherapy in the treatment of T1aN0 glottic cancer A prospective randomized trial", "10.1016/j.radonc.2026.111376"),
 "41552947": ("Vannier AGL, Kondamuri NS, Wu MS, et al", "Head Neck 2026;48(6):1587-1594", "Obstructive Sleep Apnea Following Head and Neck Chemoradiation: A Scoping Review With Exploratory Meta-Analysis", "10.1002/hed.70163"),
 "41574713": ("Murphy BA, Smith DK, Kline-Quiroz CM, et al", "Head Neck 2026;48(4):1077-1087", "Short-Term Outcomes of Advanced Pneumatic Compression Device Versus Usual Care Therapy for Head and Neck Cancer-Related Lymphedema: A Multi-Site Randomized Clinical Trial", "10.1002/hed.70155"),
 "41740505": ("Ntoukas SM, Mohamad N, Boparai R, et al", "Oral Oncol 2026;175:107902", "Effects of exercise on health-related fitness and patient-reported outcomes in survivors of head and neck cancer: a systematic review and meta-analysis", "10.1016/j.oraloncology.2026.107902"),
 "41826477": ("Borges Franco MMF, Crispim AA, Costa GAJ, et al", "Lasers Med Sci 2026;41(1):56", "Effects of photobiomodulation on trismus in head and neck cancer patients after radiotherapy: a prospective, randomized, triple-blind, placebo-controlled clinical trial", "10.1007/s10103-026-04834-3"),
 "41875914": ("Thomson DJ, Price JM, Tyler M, et al", "Lancet 2026;407(10535):1259-1275", "Proton beam therapy for oropharyngeal cancer (TORPEdO): a phase 3, randomised controlled trial", "10.1016/S0140-6736(26)00314-4"),
 "41896954": ("Shi J, Long X, Zhang M, et al", "Radiat Oncol 2026;21(1):65", "The effect of quantitative goal exercise combined with whole process refined nutrition management on the nutritional status and quality of life of head and neck cancer patients undergoing radiotherapy: an open-label, randomized, controlled trial", "10.1186/s13014-026-02823-y"),
 "41915079": ("Pauli N, Tuomi L, Lindell E, et al", "Clin Oral Investig 2026;30(4):163", "Preventive exercise intervention for trismus in head and neck cancer - a randomized study : Preventive exercise intervention for trismus", "10.1007/s00784-026-06838-3"),
 "41932256": ("Rogers AC, Blake CL, Willims R, et al", "Clin Oncol (R Coll Radiol) 2026;53:104096", "Complications Post Gastrostomy Insertion in Patients with Head and Neck Cancer: A Systematic Review", "10.1016/j.clon.2026.104096"),
 "41964362": ("Manduchi B, Warneke CL, Barrow MP, et al", "Head Neck 2026;48(10):2638-2649", "Expiratory Muscle Strength Training in Head and Neck Cancer Survivors With Radiation-Associated Dysphagia: Results of a Pilot Prospective Trial", "10.1002/hed.70273"),
 "42001583": ("Yokota T, Kiyota N, Kodaira T, et al", "Oral Oncol 2026;177:107977", "Risk factors for aspiration pneumonia related to postoperative chemoradiotherapy for high-risk head and neck cancer: A supplementary analysis of a phase II/III JCOG1008 trial", "10.1016/j.oraloncology.2026.107977"),
 "42036465": ("Selvaraj JL, Venkatesh L, Wishart LR, et al", "Dysphagia 2026;41(5):1031-1043", "Adherence to Prophylactic Swallowing Exercises in Patients with Head and Neck Cancer Receiving (Chemo) Radiotherapy Across Two Service Delivery Modes in South India", "10.1007/s00455-026-10953-4"),
 "42071320": ("Deng J, Lukens JN, Murphy BA, et al", "Integr Cancer Ther 2026;25:15347354261439138", "Photobiomodulation in Treatment of Head and Neck Cancer-Related Chronic Lymphedema: A Pilot Randomized Controlled Trial", "10.1177/15347354261439138"),
 "42119642": ("de Leeuw ALMP, Giralt J, Tao Y, et al", "Radiother Oncol 2026;221:111572", "Acute and long-term toxicity profiles and final oncologic outcomes in the phase III ARTFORCE trial", "10.1016/j.radonc.2026.111572"),
 "42289529": ("Vander Poorten V, Van Rossum J, Roosens M, et al", "Cancer Metastasis Rev 2026;45(2):41", "Strategies and successes of smoking cessation methods in head and neck cancer patients: a systematic review", "10.1007/s10555-026-10348-9"),
 "42290022": ("Rodseth Smith S, Finizia C, Petersson K, et al", "Head Neck 2026;48(12):3263-3276", "Treatment With the Shaker Head-Lift Exercise in Head and Neck Cancer Patients With Radiation-Induced Dysphagia: 12-Month Results on Swallowing Function From a Randomized, Controlled Trial", "10.1002/hed.70352"),
 "42371549": ("Dsilva C, Shetty VJ, Fernandes D, et al", "PeerJ 2026;14:e21409", "Efficacy of an exercise oncology program on sleep quality and circadian rhythm in head and neck cancer patients undergoing chemo-radiation therapy: a randomized controlled trial", "10.7717/peerj.21409"),
 "42429167": ("Lonkvist CK, Lonbro S, Vinther A, et al", "Acta Oncol 2026;65:599-608", "The effect of progressive resistance training on lean soft tissue mass in head and neck cancer patients during concomitant chemoradiotherapy: the DAHANCA 31 randomized controlled trial", "10.2340/1651-226X.2026.45545"),
 "42446784": ("Alqutub A, Almuqati M, Khan MF, et al", "Support Care Cancer 2026;34(8):760", "Prophylactic vs. reactive percutaneous endoscopic gastrostomy (PEG) tubes in head and neck cancer: a meta-analysis of survival and supportive care outcomes", "10.1007/s00520-026-10964-9"),
 "42595810": ("Arifin H, Chu YH, Chen R, et al", "Dysphagia 2026", "Effect of Swallowing Rehabilitative Therapies on Functional Outcomes and Quality of Life in Head and Neck Cancer Patients: A Meta-analysis of Randomized Controlled Trials", "10.1007/s00455-026-10989-6"),
 "42673774": ("Garcia C, Leao I, Pinto D, et al", "Oral Oncol 2026;181:108119", "Exercise prehabilitation in head and neck cancer patients proposed for definitive chemoradiotherapy: The FIT4TREAT randomized controlled trial", "10.1016/j.oraloncology.2026.108119"),
 "42775738": ("Park JM, Yoon SY, Lee SC, et al", "Clin Rehabil 2026:2692155261487949", "Comparative effectiveness of dysphagia rehabilitation in head and neck cancer: A network meta-analysis", "10.1177/02692155261487949"),
 "42782239": ("Belal ZAS, Peterson CB, Barbon CE, et al", "Int J Radiat Oncol Biol Phys 2026:S0360-3016(26)04243-4", "STOP Lower Cranial Neuropathy: High-Dose Corticosteroid Therapy for Late Radiation-Associated Lower Cranial Neuropathy in Oropharyngeal Cancer Survivors: Interim Analysis of a Phase I Dose-Finding Trial", "10.1016/j.ijrobp.2026.08.056"),
 "42796255": ("Linero-Bocanegra M, Fernandez-Morales C, Torres-Lagares D, et al", "Medicina (Kaunas) 2026;62(9):1648", "Rehabilitation and Physiotherapy for Functional Sequelae in Adults with Head and Neck Cancer: A Systematic Review and Meta-Analysis", "10.3390/medicina62091648"),
 "42838729": ("Swisher AR, Patel E, Casaday I, et al", "Laryngoscope 2026", "Radiation-Associated Lymphedema in Head and Neck Cancer: A Systematic Review and Meta-Analysis", "10.1002/lary.70955"),
 "42901049": ("You J, You J, Xu B, et al", "ESMO Open 2026;11(11):108602", "Comparison of intensity-modulated proton therapy (IMPT) and intensity-modulated radiotherapy (IMRT) for oropharyngeal cancer: efficacy and toxicity differ by outcome measure", "10.1016/j.esmoop.2026.108602"),
 "42902836": ("Vergauwen A, Van den Steen L, Baudelet M, et al", "Head Neck 2026", "Cost Effectiveness Analysis of the Presto-Trial: A Three-Armed RCT Evaluating Prophylactic Swallowing Exercises in Head and Neck Cancer Patients During (Chemo)radio Treatment", "10.1002/hed.70515"),
 "42951256": ("Dragan T, Duprez F, Digonnet A, et al", "Radiother Oncol 2027;226:111835", "Patient reported swallowing outcomes after prophylactic versus reactive gastrostomy during chemoradiotherapy for head and neck cancer: Results from the SwallPEG randomized trial", "10.1016/j.radonc.2026.111835"),
 "43053594": ("Muangwong P, Samakgarn V, Malasri P, et al", "Head Neck 2026", "Megestrol Acetate for Prevention of Weight Loss During Modern Radiotherapy in Patients With Head and Neck Cancer: A Multicenter Randomized Controlled Trial", "10.1002/hed.70558"),
 "43091394": ("Sideris G, Nikolaou A, Lazarou I, et al", "Med Sci (Basel) 2026;14(7):755", "Hyperbaric Oxygen Treatment for Radiation-Induced Laryngeal Chondroradionecrosis: A Systematic Review", "10.3390/medsci14070755"),
 "43132031": ("", "J Natl Cancer Inst 2026:djag464", "Correction to: Geriatric assessment and quality of life for 2 years in older patients with head and neck cancer", "10.1093/jnci/djag464"),
 "9071903": ("Fietkau R, Riepl M, Kettner H, et al", "Eur J Cancer 1997;33(1):75-9", "Supportive use of megestrol acetate in patients with head and neck cancer during radio(chemo)therapy", "10.1016/s0959-8049(96)00309-7"),
 "9165140": ("Chen HC, Leung SW, Wang CJ, et al", "Radiother Oncol 1997;43(1):75-9", "Effect of megestrol acetate and prepulsid on nutritional improvement in patients with head and neck cancers undergoing radiotherapy", "10.1016/s0167-8140(97)01921-x"),
}
# <<<CITES


def cit(pmid):
    """Citation text with DOI and PubMed links."""
    n, j, t, d = _CIT[str(pmid)]
    return f"{n}. {j}." .replace("&", "&amp;") + sp(PL(t, n.split(" ")[0], 0, pmid=pmid, doi=d or None)) + "."


def T(pmid, name, comp, items, tags=(), full=None, also=(), pos=1):
    """Entry with its citation inserted at position pos; full = PMC id when the full text was read, otherwise ABS is added."""
    it = list(items)
    it.insert(pos, cit(pmid))
    for x in also:
        it.insert(pos + 1, cit(x))
    read = [("PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{x}/") for x in (pmid, *also)]
    if full:
        read.append(("full text (PMC)", PMC + full + "/"))
    return E(name, comp, it, read=read, tags=list(tags) + ([] if full else [ABS]))


def GP(label, pmid):
    n, j, t, d = _CIT[str(pmid)]
    return GR(label, t, n.split(" ")[0], 0, pmid=pmid, doi=d or None)


def TAB(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


def lk(pmid, label):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


BOXES = []
NAMES, UNREADABLE, NO_RESULTS, ERRORS, CONSTRAINTS = {}, [], [], [], []

# ============================================================= DYSPHAGIA: radiotherapy technique
BOXES.append((DY, S("top", "Sparing the swallowing structures: randomised trials", [
    T(37423227, "DARS (UK, Ireland)", "dysphagia-optimised IMRT vs standard IMRT; oropharyngeal or hypopharyngeal cancer, T1-4 N0-3", [
        "Randomised phase III, blinded patients and swallowing therapists, 2016-2018, 112 patients. 65 Gy (54 Gy to areas at risk of microscopic disease) in 30 fractions; in the test arm a mandatory mean dose of 50 Gy to the constrictor volume outside the high-dose target. Primary endpoint: MDADI composite score at 12 months.",
        "Median follow-up 39.5 months. MDADI at 12 months 77.7 vs 70.6 in favour of dysphagia-optimised IMRT: mean difference 7.2 (95% CI 0.4-13.9), p=0.037.",
        "Grade 3-4 late dysphagia 5% vs 15%; dry mouth 5% vs 15%; hearing impairment 16% vs 13%. No treatment-related death.",
        "Conclusion: better patient-reported swallowing; the authors call the technique a new standard of care for pharyngeal cancer. Full entry on the page " + wiki("Head_&_Neck/RT_Technique", "Head and neck radiotherapy technique") + ". An erratum was published in the same issue (e328).",
    ], [R3]),
    T(35000532, "Cairo (Ashour 2022, Egypt)", "swallowing-sparing IMRT vs parotid-sparing IMRT; whole-neck irradiation, definitive or postoperative", [
        "Randomised; 146 patients completed RT. 70, 60 and 54 Gy in 33 fractions (postoperative 60 and 54 Gy in 30 fractions). Clinical and instrumental swallowing assessment.",
        "Swallowing-sparing IMRT gave less dysphagia up to one year after treatment on the different assessment methods (figures not in the abstract).",
        "No difference in acute dysphagia (p=0.262), OS (p=0.811) or DFS (p=0.876).",
    ], [RCT]),
    T(38019227, "Batham 2023 (India)", "dysphagia-optimised vs standard IMRT with chemoradiotherapy, stage II-IV", [
        "Randomised, 50 patients (25 per arm).",
        "Change from baseline to 12 months larger with dysphagia-optimised IMRT: MDADI global score 19.2% and composite score 8.6% higher; 100 ml water-swallow volume, capacity and speed 7.4%, 18.6% and 22.0% higher.",
        "Small, single centre; randomisation details and disease control are not in the abstract.",
    ], [RCT]),
], intro="Late swallowing trouble is the main driver of quality of life after chemoradiotherapy for oropharyngeal cancer. One phase III trial (DARS) and two smaller randomised trials tested active sparing of the swallowing structures; all three favoured it.")))

BOXES.append((DY, S("top", "Other randomised radiotherapy trials that reported swallowing or tube feeding", [
    T(41875914, "TORPEdO (UK)", "proton therapy (IMPT) vs IMRT, both 70 Gy in 33 fractions with cisplatin; locally advanced oropharyngeal cancer", [
        "Randomised phase III (2:1), 205 patients, 20 hospitals. Co-primary endpoints at 12 months: tube dependence or severe weight loss, and the UW-QoL physical composite score.",
        "Tube dependence 2% vs 2%; weight loss of 20% or more 18% (97.5% CI 11-28) vs 6% (1-17) with protons vs IMRT; combined odds ratio 2.80 (97.5% CI 0.75-10.4), p=0.079. UW-QoL physical score 78.3 vs 77.1, p=0.56.",
        "Conclusion: similar late function; IMRT stays the standard where protons are not routine.",
    ], [R3]),
    T(41391462, "MD Anderson multicentre trial (USA)", "IMPT vs IMRT, oropharyngeal cancer", [
        "Randomised non-inferiority phase III, 440 patients; primary endpoint progression-free survival. Many did not receive the assigned treatment (72% of the proton and 62% of the IMRT group did).",
        "Per-protocol toxicity: dysphagia 31% vs 49% and gastrostomy dependence 26.8% vs 40.2% (p=0.018), both in favour of protons.",
        "Two phase III trials therefore disagree on tube dependence; the timing and definition of the endpoint differ. Survival results are on the technique page.",
    ], [R3, NONINF]),
    T(41057084, "UPGRADE-RT (Netherlands)", "reduced vs standard dose to the elective neck", [
        "Randomised (2:1), 295 evaluable patients. Secondary analysis of acute toxicity.",
        "Grade 3 or worse acute dysphagia (needing tube feeding) less often with the reduced dose: RR 0.56 (95% CI 0.32-0.98), p=0.046.",
        "A mean dose of 45 Gy or more to the pharyngeal mucosa went with more tube feeding: RR 3.61 (95% CI 1.72-7.57), p&lt;0.001.",
        "Normalcy of diet at 1 year (the trial's primary outcome) was the same: 91.6 vs 92.6, mean difference -1.1 (95% CI -6.5 to 4.4). " + cit(40233286),
    ], [RCT]),
    T(27528118, "Belgian elective-dose trial (Nevens 2017)", "40 Gy vs 50 Gy (2-Gy equivalent) to the elective neck with IMRT", [
        "Randomised, multicentre, 200 patients.",
        "A trend to less dysphagia at 6 months with 40 Gy was not confirmed in the longitudinal analysis; salivary toxicity was lower at 6 months (p=0.01) and 18 months (p=0.03).",
        "Estimated regional failure 13.0% (40 Gy) vs 5.5% (50 Gy), not significantly different.",
    ], [RCT]),
    T(42119642, "ARTFORCE (Europe)", "FDG-PET-guided adaptive dose redistribution (64-84 Gy) vs 70 Gy in 35 fractions, both with cisplatin, T3-4", [
        "Randomised phase III, 221 eligible patients; closed at 84% of planned accrual.",
        "At 5 years grade 3 or worse pharyngolaryngeal stenosis 4% with dose redistribution vs 0%, p=0.05; no other difference in toxicity. Fibrosis and hypothyroidism kept rising through 5 years.",
        "No gain in locoregional control: HR 0.78 (95% CI 0.45-1.36), p=0.39.",
    ], [R3]),
], intro="Short entries with the swallowing result only. Trials of HPV de-escalation and of surgery vs radiotherapy (ORATOR) are on the oropharynx pages.")))

CON_ROWS = [
    ("Pharyngeal constrictors, part outside the high-dose target", "Mean below 50 Gy", "Mandatory limit of the only positive phase III trial (DARS): MDADI better by 7.2 points at 12 months", lk(37423227, "DARS 2023")),
    ("Pharyngeal constrictors, whole", "Mean below 58 Gy", "Predicted late grade 2 or worse dysphagia below 5% (below 61 Gy for grade 3 or worse)", lk(30657398, "Tsai 2017, n=424")),
    ("Pharyngeal constrictors, whole", "Mean 56 Gy / 63 Gy", "25% / 50% risk of aspiration on videofluoroscopy", lk(21592678, "Eisbruch 2011, n=73")),
    ("Constrictors and larynx", "Minimise the volume at 60 Gy or more; reduce the volume at 50 Gy or more where possible", "Less dysphagia and aspiration", a(PMC + "PMC2833104/", "QUANTEC 2010")),
    ("Glottic and supraglottic larynx", "Mean 39 Gy / 56 Gy", "25% / 50% risk of aspiration on videofluoroscopy", lk(21592678, "Eisbruch 2011")),
    ("Supraglottic larynx; glottic larynx; cricopharyngeus; oesophageal inlet", "Mean 55; 44; 48; 44 Gy", "Risk of tube dependence at 6 months above 25%", lk(27688116, "Guo 2016, n=96")),
    ("Larynx", "V50 of 53% or less", "Above it: long-term tube dependence at 6 and 12 months", lk(36006437, "Löser 2022, n=61")),
    ("Geniohyoid and mylohyoid muscles", "V61 below 18.57%", "At or above it: moderate or severe dysphagia (DIGEST grade 2 or worse) at 3-6 months", lk(29961581, "Kamal 2018, n=97")),
    ("Cervical oesophagus", "Mean 27 Gy (no stricture) vs 48 Gy (stricture)", "Mean doses in the two groups, not a tested limit", lk(21592678, "Eisbruch 2011")),
]
BOXES.append((DY, HTML("top", "<h4>Dose limits for the swallowing structures: published values</h4>"
    "<p>All values come from observational dose-effect studies except the DARS limit. They are doses in about 2 Gy per fraction and most cohorts had concurrent chemotherapy.</p>"
    + TAB("Swallowing structures: dose and risk", ["Structure", "Dose", "Risk", "Source"], CON_ROWS))))

BOXES.append((DY, S("top", "Dose-effect studies and prediction models", [
    T(40927975, "Cochrane review of prediction models (Takada 2025)", "NTCP models for any radiation side effect in head and neck cancer", [
        "143 articles, 592 models, 140,767 patients; only 49 models (8%) had low risk of bias and low concern for applicability, and 81% had no external validation.",
        "Of 86 dysphagia models two were validated at least twice: Christianen 2012 (swallowing dysfunction at 6 months; c-statistic 0.66-0.75 in five studies) and Wopken 2014 (tube feeding at 6 months; 0.79-0.95 in three studies).",
        "Conclusion: discrimination acceptable; calibration and validation remain weak.",
    ], [COCH, META]),
    T(21907437, "Christianen 2012 (Netherlands)", "NTCP model for swallowing dysfunction after (chemo)radiotherapy", [
        "Prospective, multicentre, 354 patients. Endpoint: RTOG/EORTC grade 2 or worse swallowing dysfunction at 6 months.",
        "Best model: mean dose to the superior constrictor and mean dose to the supraglottic larynx. Choking was predicted by the V60 of the oesophageal inlet muscle and the supraglottic larynx dose.",
        "Clinical validation: 186 patients had swallowing-sparing IMRT; predicted risk fell from 27.5% (95% CI 24.9-29.9) to 22.6% (20.2-24.9) and the observed rate was 22.6%. " + cit(26700602),
    ], [PROS]),
    T(25443500, "Wopken 2014 (Netherlands)", "NTCP model for tube dependence at 6 months", [
        "Prospective, 355 patients; tube dependence at 6 months 10.7%.",
        "Predictors: advanced T stage, weight loss at baseline, accelerated RT, chemoradiotherapy, RT with cetuximab, and mean dose to the superior and inferior constrictors, contralateral parotid and cricopharyngeal muscle.",
        "A later systematic review by the same group (14 studies) found the same organs: larynx, superior and inferior constrictors and contralateral parotid. " + cit(28943045),
    ], [PROS]),
    T(33545258, "CITOR profile (van den Bosch 2021, Netherlands)", "NTCP models for 22 toxicities at ten time points", [
        "750 patients, external validation in 395. 14 organs mattered; the oral cavity was linked to 12 toxicities, followed by the salivary glands, buccal mucosa and swallowing muscles.",
        "Median AUC 0.71 at internal and 0.67 at external validation.",
        "Tested in 407 patients of a US registry: mean AUC 0.67 (0.55-0.80), best for dysphagia, xerostomia, sticky saliva and fatigue. " + cit(40023984),
    ], [PROS]),
    T(30657398, "Memorial Sloan Kettering (Tsai 2017, USA)", "constrictor dose and late dysphagia after chemo-IMRT", [
        "424 patients (295 oropharynx); median follow-up 33.3 months. Grade 2 or worse dysphagia 10%, grade 3 or worse 5%.",
        "Risk of grade 2 or worse rose about 3.4% per Gy at the steepest point. Mean constrictor dose below 58 Gy (grade 2) and 61 Gy (grade 3) kept the predicted rate under 5%. Site and age also mattered.",
    ], [RETRO]),
    T(21592678, "Michigan (Eisbruch 2011, USA)", "organ-sparing chemo-IMRT for stage III-IV oropharyngeal cancer", [
        "Prospective, 73 patients, videofluoroscopy up to 2 years; only four had grade 2 or worse dysphagia after 6 months.",
        "Aspiration risk of 25% and 50% at a mean dose of 56 and 63 Gy to the constrictors, and 39 and 56 Gy to the larynx. No threshold dose. Strictures went with the oesophageal mean dose (48 vs 27 Gy, p=0.004).",
        "At a median 6.5 years in 40 of these patients, 97.5% were free of tube dependence and 95% of stricture dilatation. " + cit(25832685),
    ], [PROS]),
    T(29961581, "MD Anderson registry (Kamal 2018, USA)", "dose to the floor-of-mouth muscles", [
        "Prospective registry, 97 patients with oropharyngeal cancer, videofluoroscopy before and 3-6 months after IMRT; 31% had moderate or severe dysphagia.",
        "The V61 of the geniohyoid and mylohyoid muscles (18.57% or more) predicted it best; superior constrictor and supraglottic dose also mattered.",
    ], [PROS]),
    T(40157543, "Gawryszuk 2025 (Netherlands)", "added swallowing organs in a model for late aspiration", [
        "189 patients, penetration-aspiration score at 6 months.",
        "Adding the floor of mouth and thyrohyoid muscles, the hyoglossus and styloglossus complex and the upper oesophageal sphincter raised the AUC from 0.75 to 0.79 over a model with baseline aspiration and supraglottic dose.",
    ], [PROS]),
    T(38220581, "Calgary (Paetkau 2024, Canada)", "constrictor dose and patient-reported dysphagia (MDADI below 60 at 12 months)", [
        "Retrospective: 64 patients for training, 24 for testing (oropharynx and nasopharynx).",
        "Two limits performed best: constrictor D63% below 55 Gy, and less than 100% of the superior-middle constrictors receiving 31 Gy. A mean constrictor dose below 57 Gy also held.",
    ], [RETRO]),
    T(41033356, "Deep-learning model (de Vette 2025)", "3D dose, CT and segmentations vs a conventional NTCP model", [
        "1484 patients, several institutions; grade 2 or worse dysphagia at 6 months.",
        "AUC 0.80-0.84 vs 0.76 in the test set, 0.73-0.74 vs 0.63 in the external set. Attention maps pointed to the oral cavity and superior constrictor.",
    ], [RETRO]),
    T(23429941, "Duprez 2013 and Hutchison 2019", "reviews of dose-volume data", [
        "Duprez: seven studies; mean constrictor dose was the best predictor, with fewer late problems at 52-55 Gy than at 61-64 Gy.",
        "Hutchison: nine prospective cohorts of active sparing; shorter tube feeding and less grade 3 dysphagia with the larynx below 50 Gy and the constrictors below 60 Gy, with no loss of target coverage or locoregional control. " + cit(30723986),
    ], [SYST]),
])))

# ============================================================= DYSPHAGIA: exercises during RT
BOXES.append((DY, S("top", "Swallowing exercises during radiotherapy: randomised trials", [
    E("PRO-ACTIVE (USA, Canada)", "proactive swallowing therapy (eat, or eat plus exercise, starting before RT) vs reactive therapy (only when dysphagia appears); RT of 60 Gy or more to both necks", [
        "Pragmatic randomised phase IV trial, 13 institutions, 952 patients randomised 1:2:2 (196 reactive, 377 eat, 379 eat plus exercise), 931 analysed; 69.5% oropharynx, 75.8% had chemotherapy. Primary endpoint: days of feeding-tube use from the end of RT to 1 year.",
        "Hutcheson KA, et al. J Clin Oncol 2025;43(17 suppl):LBA12000. " + a("https://doi.org/10.1200/JCO.2025.43.17_suppl.LBA12000", "doi:10.1200/JCO.2025.43.17_suppl.LBA12000") + ". Protocol: " + lk(34645411, "PubMed") + ".",
        "A tube was used by 39.1%, mean 34.4 days. Tube days did not differ by timing (difference 5.4 days, 95% CI -6.5 to 17.2, p=0.37) or by intensity (5.9 days, 95% CI -3.8 to 17.6, p=0.21).",
        "Swallowing quality of life, diet, weight and dysphagia symptoms were also similar in the three arms.",
        "By far the largest trial of swallowing therapy. No journal paper found by 26 December 2026.",
    ], read=[("meeting abstract (Henry Ford Health repository)", "https://scholarlycommons.henryford.com/otolaryngology_mtgabstracts/22"), ("ClinicalTrials.gov NCT03455608", "https://clinicaltrials.gov/study/NCT03455608")], tags=[RCT, CONG]),
    T(34117531, "Danish multicentre trial (Hajdu 2022)", "daily swallowing exercises plus supervised resistance training twice a week during RT vs usual care", [
        "Randomised, 240 patients (pharynx, larynx, oral cavity or unknown primary); 25% lost by 12 months. Primary endpoint: penetration-aspiration score.",
        "No effect on swallowing safety. At 12 months better mouth opening, quality of life, depression and anxiety when compared with non-active controls.",
    ], [RCT]),
    T(39091121, "Gothenburg prevention trial (Petersson 2025, Sweden)", "swallowing and jaw exercises during RT vs control", [
        "Randomised, 89 patients (45 vs 44). Primary endpoints: penetration-aspiration score and mouth opening about 1 month after RT.",
        "Both functions worsened in both arms with no significant benefit; a trend to better outcome in those who did over 75% of the exercises.",
    ], [RCT]),
    T(40179796, "ReDyor (Spain)", "respiratory muscle training plus swallowing exercises started 2 weeks before vs just after chemoradiotherapy", [
        "Randomised, single blind, 52 patients, 21-week programme.",
        "No significant difference between early and late start, apart from mouth opening at the end of RT.",
    ], [RCT]),
    T(28444488, "Messing 2017 (USA)", "prophylactic exercises twice daily vs control during chemoradiotherapy", [
        "Randomised, 60 patients, follow-up to 24 months. Oral intake at 3 months 10% better with exercise, p=0.49.",
        "Some measures (pharyngeal impairment, mouth opening) were better at 3-6 months, not later.",
    ], [RCT]),
    T(25690840, "Mortensen 2015 (Denmark)", "home swallowing exercises vs standard care", [
        "Randomised, 44 patients, primary RT. No difference in any dysphagia outcome in the first year; poor adherence and many dropouts, mainly from fatigue.",
    ], [RCT]),
    T(22508621, "Kotz 2012 (USA)", "five exercises during chemoradiotherapy vs treatment afterwards if needed", [
        "Randomised, 26 patients. Oral intake scale better at 3 months (median 7 vs 5, p=0.03) and 6 months (7 vs 6, p=0.009), not at 9 or 12 months.",
    ], [RCT]),
    T(22014959, "Pharyngocise (Carnaby-Mann 2012, USA)", "daily swallowing exercises vs sham exercises vs usual care during chemoradiotherapy", [
        "Randomised phase II, 58 patients. Primary endpoint: muscle size and composition on MRI.",
        "Less structural damage in the genioglossus, hyoglossus and mylohyoid and less loss of swallowing, mouth opening, taste and saliva with the active programme.",
    ], [RP2]),
    T(20623305, "van der Molen 2011 (Netherlands)", "two preventive exercise programmes during chemoradiotherapy", [
        "Randomised, 49 patients. Both were feasible, with similar results at 10 weeks. At 10 years or more, 14 of the 22 patients seen at 6 years could be assessed: no tube dependence, no pneumonia and no trismus. " + cit(32112600),
    ], [RCT]),
], intro="Small early trials suggested a benefit of prophylactic exercises for 3 to 6 months. The later and larger trials did not confirm it for tube use or swallowing safety.")))

BOXES.append((DY, S("top", "Swallowing therapy: meta-analyses, and how to deliver the exercises", [
    T(42595810, "Arifin 2026", "any swallowing rehabilitation in head and neck cancer", [
        "31 randomised trials, 2038 patients, searched to December 2024 (before PRO-ACTIVE).",
        "Hedges' g: swallowing function 0.69 (95% CI 0.30-1.08), aspiration or penetration -0.21 (-0.40 to -0.02), oral intake 0.39 (0.07-0.71), mouth opening 0.44 (0.30-0.58), quality of life 0.43 (0.15-0.72). Programmes over 8 weeks or 70 sessions did more for oral intake.",
    ], [META]),
    T(42775738, "Park 2026", "network meta-analysis of exercise, stimulation plus exercise, speech therapy plus exercise and telerehabilitation", [
        "21 trials, 18 (1139 patients) in the networks, searched to July 2026.",
        "Exercise vs usual care: clinician-rated swallowing SMD 0.98 (95% CI 0.28-1.69). No intervention was best across all outcomes; confidence moderate to very low.",
    ], [META]),
    T(33352439, "Banda 2021", "swallowing exercises vs control", [
        "19 randomised trials, 1100 patients. Swallowing function right after the programme 0.33 (95% CI 0.00-0.65), mouth opening 0.60 (0.21-0.99); at 6 months 0.46 (0.11-0.81).",
        "No significant effect on aspiration, performance status or quality of life.",
    ], [META]),
    T(29726363, "Greco 2018", "behavioural swallowing therapy with (chemo)radiotherapy", [
        "20 studies, 12 of them randomised. Physiological or functional benefit with both early and late start, no benefit in quality of life. All studies had a risk of bias.",
    ], [META]),
    T(27562477, "Cochrane review (Perry 2016)", "exercises before, during or just after treatment vs usual care, stage III-IV", [
        "Six small trials, 326 patients, not pooled. No evidence that exercises improved the safety or efficiency of swallowing; evidence of very low quality.",
    ], [COCH]),
    T(36121560, "PRESTO (Belgium)", "tongue and chin-tuck exercises supported by a therapist, an app or a paper diary, first 4 weeks of (chemo)radiotherapy", [
        "Randomised, multicentre, 148 patients with oropharyngeal cancer. Adherence fell in all arms; best with the therapist and worst with the app (p&lt;0.001).",
        "Swallowing function and strength did not differ between the delivery modes, but patients who did 75% or more of the exercises swallowed better at the end of RT. " + cit(37550571),
        "Daily therapist-led sessions cost about 124,062 euro per QALY gained vs the paper diary, so were not judged cost-effective. " + cit(42902836),
    ], [RCT]),
    T(31903689, "SwallowIT (Wall 2020, Australia)", "therapist-led vs telepractice vs self-directed exercises", [
        "Randomised, 79 patients with oropharyngeal cancer: no difference in swallowing, nutrition or function. Patients preferred the two supported options (p=0.002).",
    ], [RCT]),
    T(38873861, "MD Anderson adherence trial (Shinn 2024, USA)", "weekly counselling vs enhanced usual care, all taught preventive exercises", [
        "Randomised, 265 patients with pharyngeal or laryngeal cancer: better adherence with counselling (p&lt;0.0001).",
    ], [RCT]),
    T(42036465, "Selvaraj 2026 (India)", "clinician-directed vs self-directed exercises for 6 weeks", [
        "Randomised, 104 patients: adherence 87.7% vs 61.6%, p=0.004; it fell over time in both groups.",
    ], [RCT]),
    T(40013496, "Shanghai (Zhang 2025, China)", "swallowing training plus feeding management vs routine care during proton or carbon-ion therapy", [
        "Randomised, 96 patients, 3 months after RT: better EAT-10 score (p=0.002) and MDADI (p=0.001, over 10 points); no effect on BMI or nutritional risk.",
    ], [RCT]),
])))

# ============================================================= DYSPHAGIA: established
BOXES.append((DY, S("top", "Treating established radiation dysphagia", [
    T(26469360, "Electrical stimulation trial (Langmore 2016, USA)", "active vs sham neuromuscular electrical stimulation, both with swallowing exercises, for 12 weeks", [
        "Randomised phase III, double blind, 170 patients with dysphagia after treatment.",
        "Penetration-aspiration scores were significantly worse with active stimulation; diet and quality of life improved in both arms.",
        "Conclusion: stimulation adds nothing, and current therapy is of limited help for long-standing moderate or severe dysphagia. In a re-analysis (117 patients) starting within 1 year of RT gave more improvement in diet and quality of life. " + cit(30629306),
    ], [R3]),
    T(38618607, "Paim 2024", "electrical stimulation for dysphagia after head and neck cancer", [
        "Four randomised trials, 146 patients: no difference in transit time, hyoid elevation or aspiration; weak evidence of small short-term benefits.",
    ], [META]),
    T(37584752, "Shaker head-lift trial (Sweden)", "head-lift exercise vs standard care, 6-36 months after RT", [
        "Randomised, 61 patients (30 vs 31). No difference in MDADI or EORTC scores at 8 weeks or 12 months.",
        "Endoscopic results at 12 months: no difference in the penetration-aspiration score (primary endpoint). " + cit(42290022),
        "Videofluoroscopy at 8 weeks also showed no difference. " + cit(35068016),
    ], [RCT]),
    T(22762238, "Long 2013 (China)", "electrical stimulation plus balloon dilatation vs routine rehabilitation; nasopharyngeal cancer", [
        "Randomised, 60 patients, 4 months: response on the water swallow test 90.1% vs 76.3%, p=0.036, with better transit times on videofluoroscopy.",
    ], [RCT]),
    T(21136031, "Tang 2011 (China)", "3 months of rehabilitation vs routine treatment; dysphagia and trismus after RT for nasopharyngeal cancer", [
        "Randomised, 43 patients: swallowing response 77% vs 43% (p=0.02), trismus response 64% vs 28% (p=0.02).",
    ], [RCT]),
    T(41964362, "Expiratory muscle strength training (MD Anderson)", "8 weeks of device training in survivors with aspiration", [
        "Single arm, 30 patients. Expiratory pressure rose by 66% (p&lt;0.001) and aspiration scores improved in 38% (p&lt;0.05). No randomised trial in this setting was found.",
    ], ["Single-arm pilot"]),
    T(39913160, "MANTLE (USA)", "manual therapy for late dysphagia with neck fibrosis, 2 years or more after RT", [
        "Single arm, 24 patients, ten sessions in 6 weeks; 91.7% completed, one severe adverse event.",
        "Neck movement and mouth opening improved with large effect sizes; swallowing itself changed little.",
    ], ["Single-arm pilot"]),
    T(28498643, "Oesophageal dilatation (Moss 2018)", "stricture after head and neck cancer treatment", [
        "15 retrospective studies, 449 patients: success 72.9% (95% CI 65.7-80.1) per patient, complications 10.6% (4.1-17). Benefit is often short-lived.",
    ], [META]),
    T(31748905, "Pentoxifylline plus vitamin E during RT (Sayed 2019, Egypt)", "vs RT without the drugs; acute dysphagia and mucositis", [
        "Randomised, open, 60 patients. Overall incidence unchanged; less severe dysphagia (p=0.012), 4 weeks shorter (p=0.003), and fewer admissions (p=0.002). Small trial, not confirmed.",
    ], [RCT]),
], intro="No treatment has been shown in a phase III trial to reverse established radiation dysphagia.")))

# ============================================================= DYSPHAGIA: epidemiology
BOXES.append((DY, S("top", "How common, how long: late dysphagia and tube dependence", [
    T(41340588, "Shah 2026", "course of radiation dysphagia over time", [
        "99 studies, 15,578 patients. MDADI composite 71.2 at 3 months and 82.8 at 24 months.",
        "Aspiration 28.4% (95% CI 11.6-49.1) at 3 months and 8.8% (0.13-28.7) at 24 months; stricture 21.2% at 6 months and 9.1% at 24 months; feeding tube in 12.3% at 6 months and 4.14-9.17% between 1 and 10 years.",
    ], [META]),
    T(25286832, "Three-centre IMRT series (Setton 2015, USA and Canada)", "tube dependence after definitive IMRT for oropharyngeal cancer", [
        "2315 patients, median follow-up 43.7 months. Tube dependence 7% at 1 year and 3.7% at 2 years; 8.6% and 4.4% after concurrent chemotherapy for stage III-IV.",
        "Predictors at 1 year: age, pack-years, N category and chemotherapy (OR 2.26, p=0.02).",
    ], [RETRO]),
    T(33580567, "Toronto (Greco 2021, Canada)", "tube use after IMRT for stage III-IV cancer, 71.4% with a prophylactic tube", [
        "977 patients: 7.1% had a tube at 1 year and 4.8% at 5 years. Median tube time after RT 63 days, longest for hypopharynx (126) and nasopharynx (119).",
    ], [RETRO]),
    T(24047339, "DAHANCA 6 and 7 (Denmark)", "dysphagia with 6 vs 5 fractions a week, RT alone", [
        "Phase III trial, 1476 patients. Severe acute dysphagia 47% vs 38% (p=0.001). Chronic dysphagia of any grade 46%, 32%, 29%, 24% and 23% at 1 to 5 years, the same in both arms.",
        "Late dysphagia: non-glottic site, T3-4, node-positive and dysphagia at baseline.",
    ], [R3]),
    T(32805634, "Michigan late follow-up (Gharzai 2020, USA)", "videofluoroscopy more than 2.5 years after chemoradiotherapy, p16-positive oropharynx", [
        "93 patients, median follow-up 10.5 years: 15.1% had moderate or worse dysphagia (DIGEST grade 2 or more); 7.5% had late progressive dysphagia, linked to a higher dose to the hypoglossal nerve (D1cc 75 vs 72 Gy, p=0.037).",
    ], [RETRO]),
    T(31184260, "Utah population study (Aylward 2019, USA)", "new dysphagia-related diagnoses vs matched controls", [
        "1901 survivors and 7796 controls. New aspiration pneumonia 3.13% at 2-5 years and 6.75% beyond 5 years (HR 12.57, 95% CI 7.17-22.04). Any dysphagia-related diagnosis 14.9% and 26%.",
    ], [REG]),
    T(27485284, "MDADI benchmark (Goepfert 2017, USA)", "low to intermediate risk oropharyngeal cancer, larynx and oesophageal inlet spared by split-field IMRT", [
        "46 patients: mean composite score 90.1 at baseline, 74.6 at 6 months, 78.5 at 12 months and 83.1 at 24 months; 15% stayed 20 points or more below baseline.",
        "A 2024 review warns that the MDADI measures more than swallowing and that the 10-point meaningful difference is uncertain in high-functioning HPV-positive patients. " + cit(38740309),
    ], [RETRO]),
])))

BOXES.append((DY, S("top", "Aspiration pneumonia", [
    T(30965213, "PANTAP (Netherlands)", "prophylactic amoxicillin with clavulanic acid from day 29 until 14 days after chemoradiotherapy vs no prophylaxis", [
        "Randomised phase II, 95 patients. Primary endpoint: pneumonia.",
        "Pneumonia 46.8% vs 45.8% (p=0.54), so no reduction. Fewer admissions (19.1% vs 39.6%, p=0.03) and fever episodes (10.2% vs 29.2%, p=0.028); mean saving 1425 euro per patient.",
        "Quality of life better at the end of RT, no difference at 3.5 months. " + cit(31422201),
    ], [RP2]),
    T(25537836, "SEER-Medicare (Xu 2015, USA)", "chemoradiotherapy patients vs people without cancer", [
        "3513 patients. Cumulative incidence 15.8% at 1 year and 23.8% at 5 years vs 3.6% and 8.7%.",
        "84% were admitted; 30-day mortality after admission 32.5%. Pneumonia raised the risk of death (HR 1.42, p&lt;0.001).",
    ], [REG]),
    T(23173758, "Aarhus (Mortensen 2013, Denmark)", "unselected patients after curative RT", [
        "324 patients, median follow-up 4.3 years: 5.3% (95% CI 3.1-8.3) had aspiration pneumonia in the first year; 3 of 18 died of it.",
    ], [RETRO]),
    T(42001583, "JCOG1008 (Japan)", "postoperative chemoradiotherapy, patients with a larynx", [
        "151 patients of a phase II-III trial. Aspiration pneumonia by Japanese criteria 61.6% during and 56.3% after treatment.",
        "Risk factors afterwards: grade 3 or worse dysphagia during treatment (OR 4.691) and reconstructive surgery (OR 2.859). No link with survival.",
    ], ["Trial sub-study"]),
    T(40187239, "Taiwan (Lin 2025)", "dose to the swallowing organs and death from aspiration pneumonia after postoperative IMRT for oral cancer", [
        "1043 patients, median follow-up 5.4 years. Aspiration pneumonia caused 56 of 90 non-cancer deaths.",
        "Risk per unit of mean dose: superior constrictor HR 1.08 (95% CI 1.02-1.13), supraglottic larynx HR 1.10 (1.05-1.16). Higher risk above 55 Gy to the superior constrictor and from 50 Gy to the supraglottic larynx.",
    ], [RETRO]),
    T(32660345, "Reddy 2021", "risk factors for pneumonia after head and neck cancer treatment", [
        "15 studies, 30,962 patients: male sex, alcohol, poor oral hygiene, dysphagia before treatment, hypopharynx or nasopharynx, RT vs surgery alone, added chemotherapy, reirradiation, neck dissection, long tracheostomy and sedatives.",
    ], [META]),
])))

BOXES.append((DY, S("top", "Late lower cranial neuropathy", [
    T(33538759, "MD Anderson (Aggarwal 2021, USA)", "late palsy of cranial nerves IX, X or XII in oropharyngeal cancer survivors", [
        "2021 patients. Cumulative incidence 2.4% at 5 years, 6.1% at 10 years and 9.8% at 15 years; median time to onset 5.4 years.",
        "Risk factors: T4 vs T1 (HR 3.82, 95% CI 1.85-7.86) and accelerated fractionation (HR 2.15, 1.34-3.45).",
        "In a survey of 889 survivors those with neuropathy had a worse MDADI (68.0 vs 80.2) and far more feeding tubes (OR 20.5) and aspiration pneumonia (OR 23.5). " + cit(31441572),
    ], [RETRO]),
    T(24906528, "Awan 2014 (USA)", "dose comparison of late dysphagia cases and controls", [
        "12 cases and 26 controls; median latency 5.8 years, 10 of 12 cases had cranial neuropathy. Mean superior constrictor dose 70.5 vs 61.6 Gy (p=0.036).",
    ], [RETRO]),
    T(42782239, "STOP LCNP (USA, NCT04151082)", "short course of high-dose prednisone, 1 or 3 mg/kg for 5 days with a taper", [
        "Phase I, 8 patients, plus a registry of 6. Tolerable; 3 of 5 patients at 3 mg/kg had a meaningful symptom gain at 1-2 weeks, lost by 6-10 weeks. No objective improvement. The trial is still recruiting.",
    ], ["Phase I"]),
])))

ECS = "https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/2fd76922-d73e-ef11-8151-005056834e2b"
ACSG = "https://guidelinecentral.com/guideline/13997"
BOXES.append((DY, G("top", "Dysphagia: ASPEN 2026, AAO-HNS consensus 2023, ESPEN 2021, ACS 2016", [
    ("Before treatment (ASPEN):", "a speech pathologist should see patients before treatment that is likely to affect swallowing, or who already have dysphagia; how often afterwards depends on the plan and on severity.", "Certainty moderate; strength strong"),
    ("During RT (ASPEN):", "patients on tube feeding who can swallow safely may gain from keeping up some oral intake.", "Certainty very low/expert opinion; strength weak"),
    ("During RT (AAO-HNS):", "patients should keep eating and drinking with guidance from a dysphagia specialist; prophylactic swallowing exercises benefit patients having RT." + refs(GP("Kotz 2012", 22508621), GP("Carnaby-Mann 2012", 22014959), GP("Perry 2016", 27562477)) + " The consensus is older than the PRO-ACTIVE results.", "Expert consensus, not graded"),
    ("Assessment (AAO-HNS):", "instrumental evaluation when screening fails and after RT; aspiration does not always mean nil by mouth; lifelong monitoring for dysphagia.", "Expert consensus, not graded"),
    ("RT patients (ESPEN):", "screen for and manage dysphagia, and teach patients how to keep their swallowing function.", "Strong recommendation, low evidence, strong consensus"),
    ("Survivors (ACS):", "refer survivors with dysphagia, cough at meals, weight loss or pneumonia for instrumental evaluation of swallowing; use videofluoroscopy when a stricture is suspected.", "Level IIA"),
], "Sources: " + a(PMC + "PMC13047306/", "ASPEN 2026 (full text)") + " (" + lk(41773753, "PubMed") + "); " + a(ECS, "AAO-HNS consensus statements (ASHA evidence map)") + " (" + lk(36965195, "PubMed") + "); "
   + lk(33946039, "ESPEN practical guideline 2021") + "; "
   + a("https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/7743aa67-bd20-4f71-820f-e5172bc9290c", "ACS guideline 2016 (ASHA evidence map)") + " (" + lk(27002678, "PubMed") + ").")))

# ============================================================= LARYNX
LAR_ROWS = [
    ("Larynx, not involved by tumour", "Mean 44 Gy or less; V50 of 27% or less", "To limit laryngeal oedema", a(PMC + "PMC2833104/", "QUANTEC 2010")),
    ("Larynx, not involved by tumour", "Mean 40-45 Gy; maximum below 63-66 Gy if the tumour allows", "To limit voice change", a(PMC + "PMC2833104/", "QUANTEC 2010")),
    ("Larynx", "Mean 43.5 Gy or less", "To minimise grade 2 or worse oedema", lk(17398024, "Sanguineti 2007, n=66")),
    ("Larynx", "Equivalent uniform dose below 30-35 Gy", "Low risk of grade 2-3 oedema; 50% risk at about 47 Gy", lk(19747783, "Rancati 2009, n=48")),
    ("Larynx", "Mean 49.4 Gy or less", "Fewest patient-reported voice changes", lk(23992739, "Sanguineti 2014")),
    ("Glottic larynx", "Mean 20 Gy or less when not a target", "Worse voice at 12 months in 10%, vs 25-32% at 20-50 Gy and 63% above 50 Gy", lk(24803039, "Vainshtein 2014, n=91")),
    ("Supraglottic larynx (postoperative RT, oral cancer)", "Mean below 50 Gy", "More deaths from aspiration pneumonia at 50 Gy and above", lk(40187239, "Lin 2025, n=1043")),
]
BOXES.append((LA, HTML("top", "<h4>Dose limits for the larynx: published values</h4>"
    "<p>No randomised trial has tested a larynx dose limit for voice or oedema. In the DARS trial the constrictors, not the larynx, were the main target of sparing (see " + wiki("Toxicity/Dysphagia", "Dysphagia") + ").</p>"
    + TAB("Larynx: dose and risk", ["Structure", "Dose", "Endpoint", "Source"], LAR_ROWS))))

BOXES.append((LA, S("top", "Larynx dose, oedema and voice: observational studies", [
    T(33956062, "MD Anderson survivors (Aggarwal 2021, USA)", "patient-reported voice and speech after oropharyngeal cancer", [
        "881 survivors, median 6 years. Moderate or severe problems in 12.8%.",
        "Split-field IMRT was protective (OR 0.31, 95% CI 0.12-0.80); risks were total dose (OR 1.16), induction plus concurrent chemotherapy (OR 1.94), current smoking (OR 3.98) and late lower cranial neuropathy (OR 7.11).",
    ], [RETRO]),
    T(24803039, "Michigan (Vainshtein 2014, USA)", "voice after whole-neck IMRT with chemotherapy, oropharynx", [
        "91 patients from two prospective studies. Worse voice than baseline in 68% at 1 month; back to baseline on average by 12-18 months.",
        "Clinicians recorded larynx toxicity in only 5-7%. Mean glottic dose was the independent predictor (8.1% per Gy).",
    ], [PROS]),
    T(23992739, "Sanguineti 2014", "dysphonia after whole-field IMRT, oropharynx or unknown primary", [
        "Median follow-up 18 months. Grade 2 dysphonia 10.5%; 36.3% reported voice changes. Mean larynx dose predicted both (OR 1.10 and 1.11).",
    ], [RETRO]),
    T(17398024, "Sanguineti 2007", "oedema of an uninvolved larynx", [
        "66 patients, median follow-up 17.1 months. Grade 2 or worse oedema 58.9%. Independent predictors: mean larynx dose (HR 1.11 per Gy, 95% CI 1.06-1.15) and node-positive neck (HR 3.66, 1.40-9.58).",
        "The NTCP model from this cohort shows a clear volume effect (parallel organ). " + cit(19747783),
    ], [RETRO]),
    T(21724448, "Image guidance (Nguyen 2011, USA)", "daily image-guided RT for tumours outside the larynx and hypopharynx", [
        "44 patients, mean larynx dose 16.3 Gy, median follow-up 14 months: laryngeal oedema in three (7%).",
    ], [RETRO]),
    T(23773408, "Sanguineti 2013", "larynx dose and long tube dependence after IMRT, oropharynx", [
        "171 patients. Tube needed beyond 7 months: predicted by larynx V50 (OR 1.042, p=0.0005) and mean superior constrictor dose (OR 1.003, p=0.02).",
    ], [PROS]),
    T(26874554, "Netherlands Cancer Institute (Kraaijenga 2016)", "voice 10 years or more after chemoradiotherapy for stage IV disease", [
        "22 disease-free survivors: voice problems in daily life in 68% and speech problems in 77%; fewer after IMRT than after conventional RT.",
    ], [RETRO]),
])))

BOXES.append((LA, S("top", "Smaller fields for early glottic cancer: effect on voice", [
    T(41520731, "Cairo trial (Elsharief 2026, Egypt)", "single vocal cord RT (58.08 Gy in 16 fractions) vs whole-larynx RT (63 Gy in 28), T1a glottic", [
        "Randomised phase II, 57 patients (29 vs 28). Primary endpoint: Voice Handicap Index.",
        "Median score 4 vs 22 at 2 months and 0 vs 21 at 1 year, in favour of single-cord RT.",
        "2-year local control 100% vs 96%, no significant difference. No grade 3-4 toxicity.",
        "A second phase II trial (VOCAL, NCT03759431) is closed to recruitment without results.",
    ], [RP2]),
    T(25304787, "Finnish trial (Aaltonen 2014)", "laser surgery vs RT (66 Gy in 2 Gy fractions), T1a glottic, men", [
        "Randomised, 60 patients (32 vs 28). Overall voice quality similar; more breathy after laser, less hoarseness-related inconvenience at 2 years after RT. Three recurrences in each arm.",
        "A 2025 meta-analysis of comparative studies found similar patient-reported outcome and better acoustic measures after laser, with a serious risk of bias. " + cit(39403814),
    ], [RCT]),
], intro="Tumour control is covered under " + wiki("Head_&_Neck/Larynx/Glottis", "Glottic cancer") + ".")))

BOXES.append((LA, S("top", "Dysfunctional larynx, laryngectomy for toxicity and chondroradionecrosis", [
    T(41138858, "Linden 2026", "tracheostomy or laryngectomy without recurrence after RT for early glottic cancer", [
        "49 studies, 7033 patients: dysfunctional larynx in 0.3%; still below 1% with moderate or ultra-hypofractionation.",
    ], [META]),
    T(23182993, "RTOG 91-11 (10-year results)", "larynx preservation: induction chemotherapy vs concurrent cisplatin vs RT alone", [
        "520 patients analysed, median follow-up 10.8 years. No difference in recorded late effects, but deaths not attributed to larynx cancer or treatment were more frequent with concurrent cisplatin (30.8% vs 20.8% with induction and 16.9% with RT alone).",
        "Efficacy: " + wiki("Head_&_Neck/Larynx", "Larynx cancer") + ".",
    ], [R3]),
    T(27208840, "Cleveland Clinic (Ward 2016, USA)", "severe late dysphagia after chemoradiotherapy in patients who fitted RTOG 91-11", [
        "84 patients, median follow-up 43 months. Severe late dysphagia 26.5% at 5 years.",
        "Most dilatations fell within 5 years; 3 of 5 aspiration admissions and 5 of 8 late feeding tubes came later. No death was directly due to dysphagia.",
    ], [RETRO]),
    T(22710506, "Netherlands Cancer Institute (Theunissen 2012)", "total laryngectomy for a dysfunctional larynx, cancer in remission", [
        "25 of 217 laryngectomies. Indications: chronic aspiration 60%, dyspnoea 32%, bleeding 8%.",
        "Major complications in 56%. At 2 years tube feeding fell from 80% to 29% and recurrent pneumonia from 28% to 0%. 5-year survival 35%.",
    ], [RETRO]),
    T(32806995, "Boston case-control study (Wu 2021, USA)", "risk factors for laryngectomy because of dysfunction", [
        "26 cases, median 11.5 years after treatment. Linked to non-IMRT technique and lung disease. After surgery all could eat by mouth and 89% had a functional voice.",
    ], [RETRO]),
    T(39138648, "Chondroradionecrosis (Levin 2025, Israel)", "incidence and management", [
        "29 of 678 irradiated patients (4.3%); 59% had tracheostomy with steroids and antibiotics, 21% laryngectomy. Ten had hyperbaric oxygen, with a better Chandler grade afterwards (p=0.005).",
        "An American series found 7 of 294 (2.4%), linked to cartilage invasion and continued alcohol use. " + cit(28295829),
        "A 2026 systematic review (20 reports) found no randomised trial of hyperbaric oxygen and could not separate its effect from other treatment. " + cit(43091394),
    ], [RETRO]),
])))

BOXES.append((LA, S("top", "Voice rehabilitation after radiotherapy", [
    T(25035200, "Gothenburg voice trial (Tuomi 2014, Karlsson 2022 and 2026; Sweden)", "structured voice therapy, ten sessions, vs no therapy after RT for laryngeal cancer", [
        "Randomised, 69-77 patients depending on the report. At 6 months self-rated voice improved with therapy, most clearly in supraglottic cancer.",
        "At 3 years roughness had worsened in 7% with therapy and 50% of controls. " + cit(34806530),
        "At 5 years there was no longer a difference: controls had caught up. " + cit(38688777),
    ], [RCT]),
    T(40063657, "Zhao 2025", "voice training after RT for head and neck cancer", [
        "13 randomised trials, 710 patients: longer phonation time (+1.53 s, 95% CI 0.83-2.23) and better quality of life; certainty moderate.",
    ], [META]),
    T(31055641, "Taito 2019", "voice therapy after RT for laryngeal cancer", [
        "Three randomised trials, 122 patients: no significant benefit in quality of life or voice; certainty low.",
    ], [META]),
])))

# ============================================================= SUPPORTIVE CARE: feeding tubes
ENT = "after:Enteral_Feeding"
BOXES.append((SC, S(ENT, "Prophylactic or reactive feeding tube: randomised trials", [
    T(42951256, "SwallPEG (Belgium)", "prophylactic vs reactive gastrostomy during definitive cisplatin chemoradiotherapy", [
        "Randomised phase III, 57 patients analysed (28 vs 29). Closed early: futility boundary reached at the planned interim analysis, and slow accrual.",
        "Primary endpoint, MDADI composite at 6 months: 69.5 vs 74.7, p=0.595. Weight loss at 6 months 7.0% vs 9.0%, p=0.67.",
        "No difference in toxicity, tube complications, chemotherapy delivery or early cancer outcome.",
    ], [R3]),
    T(40662454, "PvR (Tata Memorial, India)", "prophylactic vs reactive nasogastric tube during (chemo)radiotherapy", [
        "Randomised phase III, closed early because many patients declined; 84 analysed (40 vs 44). Primary endpoint: significant weight loss at 6 months.",
        "No significant difference (p=0.44). The paper gives this result with two sets of percentages: 32.5% vs 15.9% in the abstract, 50% vs 28% in the table of assessable patients.",
        "Only 39% of the reactive arm needed a tube. Median tube time 56 vs 47 days, p=0.255.",
        "Conclusion: a reactive nasogastric tube is reasonable for most patients.",
        "A matched comparison from the same group in postoperative RT for oral cancer (268 per cohort) also favoured the reactive approach: median weight loss 5 vs 3 kg at 6 weeks, p=0.002. " + cit(36912016),
    ], [R3], full="PMC12617468"),
    T(28152219, "Swedish PEG trial (Silander 2012, Axelsson 2017)", "prophylactic gastrostomy vs usual nutritional support", [
        "Randomised, 134 patients with advanced cancer. At 6 months better quality of life and less weight loss with the prophylactic tube; about 10% fewer malnourished patients in the first year; no difference in hospital stay. " + cit(21374756),
        "Long-term report, up to 10 years: no difference in swallowing at 12 months, 24 months or 8 years, nor in tube dependence, oesophageal interventions, weight or survival.",
    ], [RCT]),
    T(19524315, "French trial (Salas 2009)", "systematic vs no systematic gastrostomy; unresectable cancer, chemoradiotherapy", [
        "Randomised, multicentre. Quality of life at 6 months, the primary endpoint, was better with the prophylactic tube (p=0.001).",
    ], [RCT]),
    T(28535154, "Brisbane trial (Brown 2017, Australia)", "early tube feeding straight after prophylactic gastrostomy vs feeding when needed", [
        "Randomised, 131 patients. Weight loss 3 months after treatment 10.8% vs 10.9%, p=0.930; poor adherence.",
        "No difference in tube removal over 12 months (p=0.181); 8% still had a tube at 12 months, 4% truly dependent. " + cit(28797454),
    ], [RCT]),
    T(29650060, "TUBE pilot (UK)", "pre-treatment gastrostomy vs nasogastric tube when needed", [
        "Only 17 of 75 patients approached agreed to be randomised, so a full trial was not feasible in this form.",
    ], ["Randomised pilot"]),
], intro="Two recent phase III trials were both closed early and underpowered. No trial shows better long-term swallowing with either strategy.")))

BOXES.append((SC, S(ENT, "Feeding tubes: meta-analyses, tube type and complications", [
    T(42446784, "Alqutub 2026", "prophylactic vs reactive gastrostomy", [
        "9 studies, 1279 patients. No difference in tube dependence at 6 months (OR 1.15, p=0.72) or 12 months (OR 0.95, p=0.92), or in survival. Fewer admissions with prophylactic tubes (not pooled).",
    ], [META]),
    T(34857252, "Mellors 2021", "prophylactic gastrostomy vs reactive enteral feeding, randomised trials only", [
        "Five papers from three trials, 298 patients: less short-term critical weight loss (over 10%) and better short-term quality of life with prophylactic tubes; no effect on other outcomes.",
    ], [SYST]),
    T(23440820, "Cochrane review (Nugent 2013)", "gastrostomy vs nasogastric tube", [
        "One randomised trial, 33 patients: more weight loss at 6 weeks with the nasogastric tube (p=0.001), no difference at 6 months. High risk of bias.",
    ], [COCH]),
    T(27274283, "Zhang 2016", "prophylactic gastrostomy, reactive gastrostomy and nasogastric tube", [
        "Network meta-analysis, 13 studies, 1631 patients. Prophylactic gastrostomy and nasogastric tubes were better than reactive gastrostomy for weight; prophylactic gastrostomy had the fewest interruptions and admissions.",
    ], [META]),
    T(35244947, "Bossola 2022", "gastrostomy vs nasogastric tube, and timing", [
        "26 studies: similar nutrition, interruptions, survival and quality of life. Swallowing seems better after a nasogastric tube, but these tubes dislodge more often.",
    ], [SYST]),
    T(26045168, "Cleveland Clinic (Ward 2016, USA)", "tube type and severe late dysphagia; HPV-negative cancer, chemoradiotherapy", [
        "78 patients, median follow-up 64 months. Severe late dysphagia at 5 years: 30.8% after a reactive nasogastric tube, 56.4% after a reactive and 60.9% after a prophylactic gastrostomy (p=0.016). Confounding is likely.",
    ], [RETRO]),
    T(41932256, "Rogers 2026", "complications of gastrostomy in head and neck cancer", [
        "25 studies, 4854 procedures. Procedure mortality below 1%; severe complications 1% for both endoscopic and radiological insertion.",
    ], [SYST]),
])))

BOXES.append((SC, S(ENT, "Nutrition support during radiotherapy: randomised trials", [
    T(30296472, "EAT (TROG 12.03, Australia)", "dietitians trained in motivational interviewing and cognitive behavioural therapy vs usual dietetic care", [
        "Stepped-wedge randomised trial, 307 patients (156 vs 151). Primary endpoint: nutritional status (PG-SGA) at the end of RT.",
        "Better with the intervention (difference -1.53, 95% CI -2.93 to -0.13, p=0.03), with less weight loss, fewer RT interruptions, less depression and better quality of life.",
        "5-year mortality 18% vs 24%; adjusted HR 0.39, 95% CI 0.16-0.96. This was a secondary analysis with 64 deaths. " + cit(38320712),
        "An erratum was published for the main paper. " + cit(32531393),
    ], [RCT]),
    T(41325872, "Fujian trial (Guan 2026, China)", "weekly assessment with individual nutritional support vs routine dietary care; nasopharyngeal cancer, 69.96 Gy", [
        "Randomised phase III, single centre, open label, 268 patients. Primary endpoint: global health score at the end of RT.",
        "Better by 21.0 points (95% CI 17.4-24.7, p&lt;0.001). Weight loss 1.5 kg less; loss of 5% or more in 50% vs 68%.",
    ], [R3]),
    T(29111172, "Pavia trial (Cereda 2018, Italy)", "nutritional counselling with vs without oral supplements", [
        "Randomised, 159 patients. Primary endpoint: weight change at the end of RT.",
        "1.6 kg less weight loss with supplements (95% CI 0.5-2.7, p=0.006), better quality of life, and fewer dose reductions or stops of treatment (HR 0.40, 95% CI 0.18-0.91).",
    ], [RCT]),
    T(38833872, "Wei 2024 (China)", "enteral nutrition from the start of RT vs when eating becomes difficult", [
        "Randomised, 100 patients. Primary endpoint, grade 3-4 mucositis: 2% vs 14%, p=0.059. Weight loss 1.08 kg less (p=0.035). No significant difference in survival.",
    ], [RCT]),
    T(39903480, "Jiang 2025 (China)", "supplements from 2 weeks before postoperative RT vs when intake falls", [
        "Randomised, 65 patients: less weight loss with the early start; no difference in quality of life or survival.",
    ], [RCT]),
    T(41896954, "Shi 2026 (China)", "home exercise plus intensive nutrition management vs routine care", [
        "Randomised, 111 patients, 6 weeks: smaller fall in BMI (p&lt;0.001) and better nutritional scores.",
    ], [RCT]),
    T(30937304, "Orell 2019 (Finland)", "intensive vs on-demand counselling by a dietitian", [
        "Randomised, 58 patients: equal weight loss and nutritional decline.",
    ], [RCT]),
    T(15920748, "Ravasco 2005 (Portugal)", "dietary counselling with normal food vs supplements vs usual intake", [
        "Randomised, 75 patients. Intake rose with counselling and with supplements, but only counselling kept its effect at 3 months, with more recovery from late grade 1-2 symptoms (90% vs 67% vs 51%, p&lt;0.0001).",
    ], [RCT]),
    T(15226773, "Isenring 2004 (Australia)", "intensive individual counselling vs usual advice; gastrointestinal or head and neck RT", [
        "Randomised, 60 patients, 12 weeks: less weight loss (p&lt;0.001) and better quality of life (p=0.009).",
    ], [RCT]),
])))

BOXES.append((SC, S(ENT, "Megestrol, immunonutrition and meta-analyses of nutrition support", [
    T(43053594, "Megestrol trial (Muangwong 2026, Thailand)", "megestrol acetate plus standard care vs standard care during RT", [
        "Randomised, multicentre, open label, 102 patients, nasopharynx excluded. Primary endpoint: weight change 6 weeks after RT.",
        "+2.07 kg vs -1.74 kg (p&lt;0.01). The gain was fat, with no difference in muscle mass or quality of life.",
    ], [RCT]),
    T(9165140, "Chen 1997 (Taiwan)", "megestrol vs cisapride vs placebo during RT", [
        "Randomised, 129 patients: less weight loss with megestrol at every time point (p=0.003 at week 8) and better appetite; no effect of cisapride.",
    ], [RCT]),
    T(9071903, "Fietkau 1997 (Germany)", "megestrol 160 mg daily vs placebo during (chemo)radiotherapy", [
        "Randomised, double blind, 64 patients. In patients who ate by mouth weight loss was 0.8 vs 4.1 kg (p=0.0004); no significant effect in tube-fed patients.",
    ], [RCT]),
    T(11955728, "McQuellon 2002 (USA)", "megestrol 800 mg daily vs placebo; lung or head and neck RT", [
        "Randomised phase III, double blind, 56 patients (23 head and neck). Mean weight loss 2.7 vs 10.6 pounds at 12 weeks (p=0.001 for interaction with time). Overall quality of life similar.",
    ], [R3]),
    T(32936874, "IMPATOX (France)", "oral supplement with arginine, omega-3 fatty acids and nucleotides vs isocaloric control; postoperative chemoradiotherapy", [
        "Randomised phase III, double blind, 180 patients. Primary endpoint: severe mucositis.",
        "No difference in grade 3-4 mucositis and no significant survival gain overall. 3-year survival was better in the subgroup with 75% or more compliance (81% vs 61%, p=0.034), which is hypothesis-generating.",
    ], [R3]),
    T(39018960, "Bojesen 2024", "nutrition interventions by health professionals", [
        "27 studies. Supplements reduced weight loss when combined with individual counselling, not alone; counselling had a significant effect in the randomised trials.",
    ], [META]),
    T(32594952, "Mello 2021", "oral supplements with or without counselling", [
        "15 trials (5 ongoing or unpublished). Supplements added to counselling probably raise body weight slightly; low or very low certainty for mortality, treatment tolerance and quality of life.",
    ], [META]),
    T(38840131, "Jin 2024", "non-drug interventions during RT", [
        "27 randomised trials, 2814 patients: 1.66 kg less weight loss (95% CI 0.80-2.51) and less malnutrition (RR 0.76, 0.67-0.86); no effect on quality of life.",
    ], [META]),
    T(33487281, "Lyra 2021", "glutamine, arginine or omega-3 supplements", [
        "19 randomised trials. Omega-3 had no significant effect on weight. For glutamine and mucositis see " + wiki("Toxicity/Mucositis", "Mucositis") + ".",
    ], [META]),
    T(40849977, "Zhang 2025", "critical weight loss during RT", [
        "25 studies: prevalence 57% (95% CI 52-63), 69% in oropharyngeal cancer. Higher with chemoradiotherapy (OR 2.52) and smoking (OR 2.02).",
        "Sarcopenia on CT was linked to worse survival (HR 2.11, 95% CI 1.81-2.45; 37 studies, 11,181 patients). " + cit(38847986),
    ], [META]),
])))

ASP = a(PMC + "PMC13047306/", "ASPEN 2026 (full text)") + " (" + lk(41773753, "PubMed") + ")"
BOXES.append((SC, G(ENT, "Nutrition and tube feeding: ASPEN 2026 and ESPEN 2021", [
    ("Tube feeding (ASPEN):", "start when intake stays inadequate despite other measures.", "Certainty moderate; strength strong"),
    ("Type of tube (ASPEN):", "a gastrostomy may suit better when feeding is expected to last more than about 4-6 weeks; otherwise consider a nasogastric tube.", "Quality moderate; strength weak"),
    ("Dietitian (ASPEN):", "weekly contact during RT, then every 2 weeks for up to 6 weeks." + refs(GP("Isenring 2004", 15226773), GP("Ravasco 2005", 15920748)), "Quality high; strength strong"),
    ("Energy (ASPEN):", "at least 30 kcal/kg per day.", "Certainty high; strength strong"),
    ("Protein (ASPEN):", "1.2-1.5 g/kg per day.", "Very low/expert opinion; strength strong"),
    ("Immunonutrition (ASPEN):", "arginine and omega-3: low certainty, weak; combined products: very low certainty, weak.", "As stated"),
    ("Counselling (ESPEN):", "make sure RT patients get adequate intake, first with counselling and/or oral supplements." + refs(GP("Ravasco 2005", 15920748), GP("Isenring 2004", 15226773)), "Strong recommendation, moderate evidence, strong consensus"),
    ("Tube feeding (ESPEN):", "use a nasogastric or percutaneous tube in severe mucositis or an obstructing head and neck or chest tumour.", "Strong recommendation, low evidence"),
    ("Parenteral nutrition (ESPEN):", "not as a general treatment in RT; only if oral and tube feeding are not enough or not possible.", "Strong recommendation, moderate evidence, consensus"),
    ("Glutamine (ESPEN):", "data insufficient to recommend it.", "No recommendation, low evidence"),
], "Sources: " + ASP + "; " + lk(33946039, "ESPEN practical guideline 2021") + ". ASPEN covers adults with head and neck cancer; ESPEN covers all cancers. Both predate the SwallPEG results.")))

# ============================================================= SUPPORTIVE CARE: trismus
TRI = "after:Trismus"
BOXES.append((SC, S(TRI, "Preventing trismus: randomised trials", [
    T(41915079, "Gothenburg (Pauli 2026, Sweden)", "daily jaw-opening exercises during RT vs control", [
        "Randomised, 89 patients (45 vs 44). No difference in mouth opening in the first year. Trismus 7% vs 19% at 6 months and 7% vs 3% at 12 months, not significant.",
        "The authors note a low rate of trismus with current RT technique in both arms.",
    ], [RCT]),
    T(25229260, "Copenhagen (Hogdal 2015, Denmark)", "supervised exercises five or six times for 45 minutes plus usual care vs usual care", [
        "Randomised, 100 patients with oral cavity or oropharyngeal cancer. Mouth opening at 12 months: difference 0.83 mm (95% CI -3.64 to 5.29), p=0.71; adjusted 5.92 mm (-0.48 to 12.33), p=0.07.",
    ], [RCT]),
    T(24635110, "Loorents 2014 (Sweden)", "TheraBite training during RT vs control", [
        "Randomised, 66 patients. No difference in mouth opening up to 12 months. The authors advise measuring mouth opening and training only those who lose it.",
    ], [RCT]),
    T(31685429, "Bragante 2020 (Brazil)", "two exercise programmes vs usual guidance during RT", [
        "Randomised, 90 patients, three arms. Change at 12 months +1.3, +0.5 and -1 mm; no significant difference.",
    ], [RCT]),
    T(39576571, "Saghafi 2026 (Sweden)", "daily training with a jaw mobiliser vs no training", [
        "Randomised, 58 patients. Less loss of mouth opening at 6 months (p=0.010) and 12 months (p=0.012), and fewer temporomandibular disorders at 6 months (p=0.010).",
    ], [RCT]),
    T(39366485, "Shanghai (Yang 2025, China)", "exercises from the second vs the fourth week after surgery for oral cancer, before postoperative RT", [
        "Randomised, 76 patients: better mouth opening and less pain with the earlier start (p&lt;0.001) up to 3 weeks after RT.",
    ], [RCT]),
    T(41826477, "Photobiomodulation (Borges Franco 2026, Brazil)", "infrared laser to the chewing muscles and joints vs placebo laser during RT", [
        "Randomised, triple blind, 46 patients. Less loss of mouth opening during RT (p=0.005) and less muscle pain; no difference at 6 months.",
    ], [RCT]),
    T(29952235, "Jaw Dynasplint (Zatarain 2018, USA)", "stretching with vs without a dynamic splint", [
        "Randomised feasibility trial, 40 patients. Only 25% used the splint as prescribed; trismus in 4 vs 2 patients.",
    ], ["Randomised pilot"]),
    T(32890607, "Shao 2020", "exercise with a jaw device, prevention and treatment", [
        "13 randomised trials, 733 patients. Prevention: no effect on trismus (RR 1.20, 95% CI 0.61-2.34).",
        "Treatment of established trismus: mouth opening improved by 4.48 mm (95% CI 0.20-8.75) to 14.20 mm (10.73-17.67).",
    ], [META]),
    T(42796255, "Linero-Bocanegra 2026", "rehabilitation after head and neck cancer", [
        "21 randomised trials, searched to June 2026. Preventive jaw exercises: +2.85 mm mouth opening (95% CI 0.38-5.32, not significant with a small-sample correction); trismus RR 0.87 (0.53-1.42).",
    ], [META]),
    T(35326920, "Wang 2022", "network meta-analysis of preventive exercise", [
        "11 randomised trials, 805 patients. Exercise with telephone follow-up reduced trismus vs usual care (RR 0.42, 95% CI 0.29-0.61).",
    ], [META]),
], intro="Most trials show no clear benefit from jaw exercises for everyone during RT. Exercises do help once mouth opening has been lost.")))

BOXES.append((SC, S(TRI, "Treating established trismus", [
    T(24986051, "Pauli 2015 (Sweden)", "TheraBite vs Engstrom jaw device, 10-week programme", [
        "Randomised, 50 patients. Mouth opening rose by 7.2 vs 5.5 mm, mostly in the first 4 weeks.",
    ], [RCT]),
    T(29526341, "Lee 2018 (UK)", "TheraBite vs wooden spatulas, stage III-IV oral or oropharyngeal cancer", [
        "Randomised feasibility trial, 71 patients. Mouth opening improved in both arms, no difference at 6 months (p=0.39).",
    ], [RCT]),
    T(31701267, "van der Geer 2020 (Netherlands)", "TheraBite vs Dynasplint for 3 months", [
        "Randomised, 27 patients: +3.0 vs +1.5 mm, not significant. More than half never started or stopped.",
    ], [RCT]),
    T(41086689, "App-guided rehabilitation (Wu 2025, China)", "app vs usual care in patients who did not adhere to exercises", [
        "Randomised, 108 patients, 3 months: better mouth opening and more training (both p&lt;0.001).",
        "In a smaller trial during proton or carbon-ion therapy (44 patients) an app gave 6.0 mm more mouth opening at 3 months (95% CI 2.4-9.5). " + cit(38951291),
    ], [RCT]),
    T(35297966, "Manual therapy (McMillan 2022, USA)", "intraoral massage of the chewing muscles, mean 6.6 years after RT", [
        "49 patients: +4.1 mm after one session and +6.4 mm after several. No control group.",
    ], [RETRO]),
    T(11474263, "Pentoxifylline (Chua 2001, Hong Kong)", "400 mg two or three times daily for 8 weeks after RT for nasopharyngeal cancer", [
        "Single arm, 16 assessable patients: mouth opening 12.5 to 16.5 mm (p=0.023). Never tested in a randomised trial for trismus.",
        "Pregabalin with exercises gave more improvement than exercises alone in one retrospective study. " + cit(30928200),
    ], ["Single-arm pilot"]),
], intro="For combined swallowing and jaw rehabilitation see the Tang 2011 trial under " + wiki("Toxicity/Dysphagia", "Dysphagia") + ".")))

BOXES.append((SC, G(TRI, "Trismus: ACS guideline 2016 (endorsed by ASCO 2017)", [
    ("Prevention and treatment:", "refer survivors to rehabilitation and dental care to prevent trismus, and treat it as soon as it is found." + refs(GP("Tang 2011", 21136031)), "Level 0"),
    ("Pain and spasm:", "nerve-stabilising drugs.", "Level IIA"),
], "Source: " + a("https://guidelinecentral.com/guideline/13997", "ACS guideline summary") + " (" + lk(27002678, "PubMed") + ").")))

TRI_ROWS = [
    ("Ipsilateral masseter, both pterygoids and temporalis below the orbital floor (one block)", "Mean 40 Gy or less", "All patients whose trismus worsened had more than 40 Gy", lk(29630433, "Hague 2018, n=20")),
    ("Ipsilateral masseter", "Mean 22 Gy", "Cut-off for mouth opening of 35 mm or less at 13 weeks", lk(30652390, "Kraaijenga 2019, n=83")),
    ("Ipsilateral medial pterygoid", "Mean 58 Gy", "Cut-off for the same endpoint", lk(30652390, "Kraaijenga 2019")),
    ("Ipsilateral lateral pterygoid", "Mean below 61 Gy; V27 below 98.6%", "Late patient-reported trismus, median 72 months", lk(32387489, "MD Anderson 2020, n=587")),
    ("Pterygoid muscles", "Each extra 10 Gy", "Probability of trismus up by 24%", lk(18213726, "Teguh 2008, n=81")),
]
BOXES.append((SC, HTML(TRI, "<h4>Dose to the chewing muscles and trismus</h4>"
    "<p>No randomised trial has tested sparing of the chewing muscles. All values are from observational studies; the usual definition of trismus is mouth opening of 35 mm or less.</p>"
    + TAB("Chewing muscles: dose and risk of trismus", ["Structure", "Dose", "Finding", "Source"], TRI_ROWS))))
BOXES.append((SC, S(TRI, "How common is trismus, and what predicts it", [
    T(31215723, "Watters 2019", "prevalence (mouth opening of 35 mm or less)", [
        "15 studies pooled, 2786 patients in all. 17.3% at baseline, 44.1% at 6 months, 32.1% at 12 months and 32.6% at 3-10 years.",
    ], [META]),
    T(39095285, "Gothenburg cohorts (Pettersson 2024, Sweden)", "3D conformal RT or IMRT in 2007-2012 vs VMAT in 2017-2020", [
        "Trismus within 12 months in 61% of 121 vs 9% of 124 patients. Mean dose to the masseter 35.2 vs 20.2 Gy and medial pterygoid 53.7 vs 40.2 Gy, without active sparing.",
    ], [PROS]),
    T(24669774, "ARTSCAN sub-study (Lindblom 2014, Sweden)", "accelerated vs conventional fractionation, 3D conformal RT", [
        "124 patients examined at a median of 66 months: no difference between the arms. Patient-reported trismus rose from 3% to 25%. Best dose relation: ipsilateral masseter.",
        "The same structure was the only independent predictor in a later cohort of 139 patients (24% trismus). " + cit(27595312),
    ], ["Trial sub-study"]),
    T(25920361, "Memorial Sloan Kettering (Rao 2016, USA)", "chemo-IMRT", [
        "421 patients, chronic trismus in 10.9%. Best predictors: V68 of the ipsilateral medial pterygoid and mean dose to the ipsilateral masseter.",
    ], [RETRO]),
    T(38725825, "Borges 2024", "chemoradiotherapy vs RT alone", [
        "8 studies, 2332 patients: more trismus with chemotherapy (OR 2.55, 95% CI 1.53-4.23).",
    ], [META]),
    T(27627138, "van der Geer 2016 (Netherlands)", "new trismus after RT", [
        "641 patients: 28.1% at 6 months, less later. Predictors: site (oral cavity, oropharynx, nasopharynx, salivary gland or ear), longer overall treatment time and small mouth opening before RT.",
    ], [RETRO]),
    T(31810944, "Groningen model (Morimoto 2019)", "NTCP model, trismus at 6 months", [
        "132 patients, 23% trismus. Predictors: mean dose to the contralateral jaw joint and baseline mouth opening.",
    ], [PROS]),
])))

# ============================================================= SUPPORTIVE CARE: top
BOXES.append((SC, S("top", "Supportive care programmes during and after radiotherapy: randomised trials", [
    T(41396606, "SHINE-MDT (West China, China)", "coordinated nutrition, psychology and rehabilitation support vs usual care during RT", [
        "Randomised, single centre, 233 patients. Primary endpoint: rate of RT interruption.",
        "Interruption 11.1% vs 25.0% (p=0.003). Better global health score (68.6 vs 64.1, p=0.009), mood and nutritional scores at the end of RT (all p&lt;0.001).",
    ], [RCT]),
    T(35805060, "EGeSOR (France)", "geriatric assessment with tailored interventions vs standard care, age 65 or over", [
        "Randomised, 13 centres, 475 patients, median age 75.3. Primary endpoint: death, functional decline or 10% weight loss at 6 months.",
        "No benefit: 41.0% vs 38.0%, p=0.53.",
        "Quality of life over 24 months was also similar; 74% did not receive the whole intervention. " + cit(38335935) + " A correction to that paper was published in December 2026. " + cit(43132031),
        "2-year survival HR 0.82 (95% CI 0.60-1.12), p=0.208. " + cit(40684734),
    ], [RCT]),
    T(41118619, "HN-STAR (WF-1805CD, USA)", "decision support built on patient-reported symptoms vs usual clinic visit, survivors within 2 years", [
        "Cluster randomised, 28 practices, 349 survivors. More burdensome problems were discussed at the visit (57% vs 44%, p=0.015).",
        "Most common problems: dry mouth 70%, taste change 53%, neck or shoulder stiffness 48%.",
    ], [RCT]),
    T(37856185, "APCOT (Freiburg, Germany)", "daily app-based symptom reports plus weekly visits vs weekly visits alone during RT", [
        "Randomised, 100 patients. Feasible: all patients answered at least 80% of questions. Global quality of life similar; better satisfaction with care.",
    ], [RCT]),
    T(36115962, "RAREST-02 (Germany, Spain)", "skin-care reminder app vs no app during RT", [
        "Randomised phase III, stopped early for slow accrual, 53 patients. Grade 2 or worse dermatitis up to 60 Gy 72% vs 82%, p=0.38.",
    ], [R3]),
])))

BOXES.append((SC, S("top", "Exercise during and after treatment", [
    T(41400716, "NUTRIMOUV (France)", "quadriceps electrostimulation during RT then home cycling for 12 weeks vs standard care; nutrition care in both arms", [
        "Randomised phase II, 70 patients. Primary endpoint, exercise endurance at 3 months: success 68% (95% CI 48-84) vs 27% (16-48). No difference in quality of life.",
    ], [RP2]),
    T(42429167, "DAHANCA 31 (Denmark)", "12 weeks of resistance training from the start of chemoradiotherapy vs no training", [
        "Randomised, 50 of the 72 planned patients. Primary endpoint: loss of lean mass, 3.4 kg in both arms.",
        "Strength fell equally; chair-rise and arm-curl tests were better with training (p&lt;0.05).",
    ], [RCT]),
    T(23190359, "DAHANCA 25A (Denmark)", "12 weeks of resistance training after RT, with creatine and protein vs placebo", [
        "Randomised, 30 patients. Muscle strength and function rose in both arms; no difference from the supplement.",
    ], [RCT]),
    T(30919154, "Samuel 2019 (India)", "11-week aerobic and resistance programme vs standard advice during chemoradiotherapy", [
        "Randomised, 148 patients: better walking distance, quality of life and fatigue (all p&lt;0.001).",
    ], [RCT]),
    T(33159422, "Hu 2021 (China)", "resistance vs relaxation exercise, nasopharyngeal cancer, chemoradiotherapy", [
        "Randomised, 146 patients: less fatigue and better quality of life with resistance exercise (per-protocol analysis).",
        "Tai Chi five times a week also reduced fatigue in the same setting (114 patients, 83 completed, p&lt;0.01). " + cit(29122618),
    ], [RCT]),
    T(42673774, "FIT4TREAT (Portugal)", "supervised exercise three times a week before chemoradiotherapy vs usual care", [
        "Randomised, 47 patients, 40 analysed. Primary endpoint, 6-minute walk before RT: +28.6 m (95% CI 4.1-53.1), p=0.023.",
    ], [RCT]),
    T(42371549, "Dsilva 2026 (India)", "aerobic and resistance training vs walking advice, 7 weeks of chemoradiotherapy", [
        "Randomised, 70 patients: sleep quality improved with exercise (PSQI 14.0 to 7.1) and worsened in controls (13.1 to 14.1).",
    ], [RCT]),
    T(41740505, "Ntoukas 2026", "exercise in head and neck cancer", [
        "8 studies pooled: 6-minute walk +97.9 m (95% CI 78.2-117.6), quality of life SMD 0.51 (0.39-0.64). Low-quality studies; no exercise-related harm reported.",
        "An earlier meta-analysis (18 studies, 1322 patients) found less fatigue but no gain in quality of life; an erratum was published for it. " + cit(37237097),
    ], [META]),
    T(39572312, "Nayak 2025", "exercise and fatigue during RT", [
        "Five randomised trials pooled: less general, physical and emotional fatigue (p&lt;0.001).",
    ], [META]),
    T(22513964, "Cochrane review, shoulder (Carvalho 2012)", "exercise for shoulder dysfunction after treatment", [
        "Three trials, 104 patients. Progressive resistance training reduced pain (-6.26 points of 100, 95% CI -12.20 to -0.31) and disability (-8.48, -15.07 to -1.88).",
        "The largest trial: 52 patients after surgery, pain and disability score -9.6 (95% CI -16.4 to -4.5). " + cit(18457329),
    ], [COCH]),
], intro="Exercise during RT improves physical function and fatigue in small trials. It has not been shown to prevent loss of lean mass.")))

BOXES.append((SC, S("top", "Smoking, mood, opioids and sleep", [
    T(31015170, "Smith 2019", "continued smoking during or after RT", [
        "24 studies, 6332 patients: higher risk of death (RR 1.85, 95% CI 1.55-2.21) and of locoregional failure (RR 2.24, 1.42-3.52). Late, but not acute, toxicity appeared higher.",
    ], [META]),
    T(29542262, "Johns Hopkins smoking trial (Rettig 2018, USA)", "intensive counselling, drugs, text messages and financial incentives vs brief counselling", [
        "Randomised pilot, 29 smokers having RT. Abstinent at 8 weeks 74% vs 30%, p=0.05.",
        "A 2026 systematic review (11 studies, 1593 patients) found quit rates of 23.9-74%, best with counselling plus drugs started soon after diagnosis. " + cit(42289529),
    ], ["Randomised pilot"]),
    T(23788218, "Escitalopram trial (Lydiatt 2013, USA)", "preventive escitalopram vs placebo in patients without depression", [
        "Randomised, double blind, 148 patients. Depression 10.0% vs 24.6% (p=0.04); HR 0.37, 95% CI 0.14-0.96. Patients who started with RT had more depression than those who started with surgery (HR 3.6).",
    ], [RCT]),
    T(23429740, "NUCAI (Netherlands)", "six nurse-led counselling sessions over a year vs usual care", [
        "Randomised, 205 patients. Fewer depressive symptoms at 1 year (primary endpoint).",
        "At 18 months better quality of life, pain, swallowing and mouth opening; at 24 months better emotional function and fatigue. " + cit(24280999),
    ], [RCT]),
    T(27287209, "Stepped care (Krebber 2016, Netherlands)", "watchful waiting, self-help, then therapy or drugs vs usual care; distressed patients, head and neck or lung cancer", [
        "Randomised, 156 patients. Recovery 55% vs 29% after treatment (p=0.002); 46% vs 37% at 12 months (p=0.35).",
    ], [RCT]),
    T(39783857, "Expressive writing (Li 2025, China)", "weekly writing for 4 weeks during RT vs none", [
        "Randomised, 147 patients, three arms: less anxiety and depression and better sleep; no effect on nutrition.",
    ], [RCT]),
    T(38702757, "Jimenez-Labaig 2024", "mental health in head and neck cancer", [
        "208 studies, 654,413 patients. Symptoms of depression 19.5%, anxiety 17.8%, insomnia 43.8%; suicide 161 per 100,000 per year (95% CI 82-239).",
        "During RT depressive symptoms rose from 18.1% to 26.1% within 3 months of the end and fell to 16.4% after 6 months. " + cit(39586358),
    ], [META]),
    T(41221895, "Rosen 2026", "long-term opioid use after treatment", [
        "12 studies, 2839 patients: 44% used opioids at 3 months and 27% at 6 months. Linked to earlier opioid use, T stage, tobacco, alcohol, chronic pain and gastrostomy.",
    ], [META]),
    T(41552947, "Vannier 2026", "sleep apnoea after (chemo)radiotherapy", [
        "13 studies, exploratory analysis: no significant increase after RT (p=0.15).",
    ], [META]),
])))

# ============================================================= GENERAL H&N
BOXES.append((GE, S("top", "Late toxicity in randomised radiotherapy trials", [
    T(36549347, "NRG/RTOG 0522 (10-year update)", "cisplatin chemoradiotherapy with vs without cetuximab", [
        "891 patients, median follow-up 10.1 years. Grade 3-4 late toxicity 57.4% without and 61.3% with cetuximab, p=0.26.",
        "No benefit in tumour control or survival. An erratum was published. " + cit(37578414),
    ], [R3]),
    T(42119642, "ARTFORCE (final results)", "PET-guided adaptive dose redistribution (64-84 Gy) vs 70 Gy, both with cisplatin", [
        "221 patients, 5-year results. Grade 3 or worse pharyngolaryngeal stenosis 4% vs 0%, p=0.05; other toxicity similar, tumour control unchanged.",
        "Most toxicities were stable after 2 years, but hypothyroidism and fibrosis kept rising up to 5 years.",
    ], [R3]),
    T(23182993, "RTOG 91-11 (10-year results)", "larynx preservation, three arms", [
        "520 patients. No difference in recorded late effects, yet deaths not attributed to larynx cancer or treatment were 30.8% with concurrent cisplatin, 20.8% with induction and 16.9% with RT alone. The reason is not known.",
    ], [R3]),
    T(24613816, "RTOG 9003 (final results)", "hyperfractionation or accelerated RT vs 70 Gy in 35 fractions", [
        "1076 patients. Grade 3-5 toxicity at 5 years and tube use at 1 year did not differ significantly between arms; 6-week schedules appeared more toxic than 7-week schedules (p=0.06).",
    ], [R3]),
    T(22398313, "DAHANCA 6 and 7", "6 vs 5 fractions a week, 66-68 Gy, RT alone", [
        "1476 patients. More acute mucositis (53% vs 33%) and dysphagia (45% vs 35%) with 6 fractions; all acute effects healed within 3 months.",
        "No difference in any late endpoint. All late effects became less common with time except fibrosis and atrophy.",
    ], [R3]),
    T(32938468, "Tata Memorial IMRT trial (Gupta 2020, India)", "IMRT 66 Gy in 30 fractions vs 3D conformal RT 70 Gy in 35", [
        "60 patients, median follow-up 140 months. Less grade 2 or worse late xerostomia and subcutaneous fibrosis with IMRT at all time points; 10-year tumour control and survival similar.",
        "Meta-analysis of five phase III trials (871 patients, 82% nasopharynx): grade 2-4 xerostomia HR 0.76, 95% CI 0.66-0.87. " + cit(24332675),
    ], [RCT]),
    T(32184121, "Brescia trial (Maddalo 2020, Italy)", "RT with weekly cisplatin vs cetuximab", [
        "Randomised phase II, 70 patients: no significant difference in late xerostomia, fibrosis, atrophy or weight loss.",
    ], [RP2]),
    T(42901049, "Protons vs IMRT, oropharynx (You 2026)", "two phase III trials and one matched cohort", [
        "Acute grade 3 dysphagia 24% vs 40.9% (RR 0.65, 95% CI 0.51-0.84). Gastrostomy dependence at 12 months RR 0.32 (0.08-1.28), not significant. Details: " + wiki("Head_&_Neck/Protons", "Protons") + ".",
    ], [META]),
    T(27438230, "Image-guided IMRT series (Ward 2016, USA)", "definitive RT for oropharyngeal cancer, 83% HPV-positive", [
        "156 patients, median follow-up 22 months. Severe late toxicity at 2 years 2.3% (95% CI 0-5.6), far below the rates in older trials; short follow-up.",
    ], [RETRO]),
], intro="Late toxicity rates depend on how and how long patients are scored: 2% to 60% for grade 3 or worse in these studies.")))

BOXES.append((GE, S("top", "Early and late death from causes other than the cancer", [
    T(32698963, "DAHANCA early mortality (Denmark)", "all patients having curative RT, 2000-2017", [
        "11,419 patients: 3.1% died within 90 days and 7.1% within 180 days. Risk rose with age, stage, performance status and hypopharyngeal cancer.",
        "In a later cohort of 2209 patients 180-day death without cancer was 4.4%, a third of it from pneumonia; a prediction model reached an AUC of 0.74. " + cit(35395275),
    ], [REG]),
    T(24863390, "SEER 3-year survivors (Baxi 2014, USA)", "cause of death", [
        "35,958 patients alive at 3 years: death from any cause 15.4% at 5 years and 41.0% at 10 years. A second cancer was the main cause other than head and neck cancer (53% of these in the lung).",
    ], [REG]),
    T(35698446, "Korean registry (Jung 2023)", "deaths not due to cancer", [
        "40,890 patients. Deaths from head and neck cancer levelled off after 5 years; other deaths kept rising (5.6% at 5 years, 11.9% at 10). Suicide 3.1 times the rate of the general population (95% CI 2.7-3.5).",
    ], [REG]),
    T(29171183, "Eastern Denmark (Norregaard 2018)", "cause of death after oropharyngeal cancer", [
        "1541 patients. Median time to death 1.0 year from the cancer, 2.4 years from a second cancer and 3.5 years from heart or lung disease. Fewer deaths of every cause if HPV-positive.",
    ], [REG]),
    T(32866561, "Osaka (Kanayama 2020, Japan)", "definitive RT for hypopharyngeal or supraglottic cancer", [
        "391 patients, median follow-up 8 years. Earlier oesophageal cancer surgery (HR 6.84) or simultaneous oesophageal RT (HR 16.37) raised the risk of death from aspiration pneumonia.",
    ], [RETRO]),
    T(34544466, "SEER, age 65 or over (He 2021, USA)", "death from cerebrovascular disease", [
        "16,923 patients. RT alone vs surgery alone HR 1.703 (95% CI 1.398-2.075); surgery plus RT HR 1.106 (0.923-1.325). Patient selection may explain part of this.",
    ], [REG]),
    T(37154829, "Unplanned admissions (Fahy 2023, UK)", "during non-surgical treatment", [
        "216 patients, 17% admitted, mostly on chemoradiotherapy, for vomiting, dehydration or poor intake.",
        "A systematic review (39 studies) found comorbidity and chemotherapy the most consistent predictors during RT. " + cit(33141060),
    ], [RETRO]),
])))

BOXES.append((GE, S("top", "Lymphoedema of the head and neck: treatment trials", [
    T(41574713, "Pneumatic compression trial (Murphy 2026, USA)", "advanced pneumatic compression device at home vs usual therapist-led care", [
        "Randomised, multicentre, 236 patients with untreated lymphoedema; 2-month results. Primary endpoint: symptom severity.",
        "Symptoms improved to a similar degree in both arms. External swelling on photographs improved more with the device; no difference on CT.",
        "An earlier wait-list trial (49 patients) showed less visible swelling with the device; most used it once and not twice a day. " + cit(32488435),
    ], [RCT]),
    T(35343369, "Taping (Atar 2023, Turkey)", "kinesio taping vs sham taping, both with manual drainage and exercises", [
        "Randomised, double blind, 66 patients: less external swelling (neck p=0.001, face p=0.032) and better quality of life; no effect on internal oedema.",
    ], [RCT]),
    T(40773982, "Self-management programme (Deng 2025, USA)", "usual care vs programme vs programme plus therapist follow-up", [
        "Randomised pilot, 59 patients, 12 months: less severe lymphoedema and fibrosis and fewer symptoms (p&lt;0.05).",
    ], ["Randomised pilot"]),
    T(42071320, "Photobiomodulation (Deng 2026, USA)", "12 sessions vs wait-list, chronic lymphoedema", [
        "Randomised pilot, 25 patients: less external lymphoedema and fibrosis at 8 weeks (p&lt;0.001).",
    ], ["Randomised pilot"]),
    T(33111977, "Decongestive therapy (Ozdemir 2021, Turkey)", "clinic programme vs home programme vs control", [
        "Randomised, 21 patients, 4 weeks: lymphoedema volume fell only with the clinic programme.",
    ], ["Randomised pilot"]),
    T(29580298, "Submental liposuction (Alamoudi 2018, Canada)", "surgery vs no surgery, disease-free for at least a year", [
        "Randomised, 20 patients: better patient-rated appearance at 6 months.",
    ], ["Randomised pilot"]),
    T(37382963, "Cheng 2023", "rehabilitation for head and neck lymphoedema", [
        "23 studies (6 randomised), 2147 patients. Low-quality evidence for decongestive therapy and for compression devices; better evidence for taping.",
        "A review of randomised trials only (4 trials, 167 patients) found no treatment that improved internal lymphoedema. " + cit(40285885),
    ], [SYST]),
])))

BOXES.append((GE, S("top", "Lymphoedema: how common, and dose", [
    T(42838729, "Swisher 2026", "after RT for mucosal cancer", [
        "26 studies, 3133 patients: any lymphoedema 49% (95% CI 36-62), external 37%, internal 45%, grade 2 or worse 32% (14-59). Certainty very low.",
    ], [META]),
    T(40945311, "Skane cohort (Hagren 2025, Sweden)", "oropharyngeal cancer, (chemo)radiotherapy", [
        "50 patients: external lymphoedema in 80% at 3 months and 69% at 9 months, mostly under the chin. Low physical activity raised the risk (p=0.011).",
    ], [PROS]),
    T(34488836, "Kim 2021 (Korea)", "neck dose and facial lymphoedema, nasopharyngeal cancer", [
        "87 patients: grade 2 or worse 29.9%. Cut-offs: mean dose 58.7 Gy to level IV and 58.6 Gy to levels I-VII.",
    ], [RETRO]),
    T(22652102, "Vanderbilt (Deng 2012, USA)", "factors linked to lymphoedema", [
        "81 patients: number of treatment modalities, total RT dose and postoperative RT.",
    ], ["Cross-sectional"]),
])))

BOXES.append((GE, S("top", "Soft-tissue fibrosis: prevention and treatment", [
    T(15054378, "Pentoxifylline (Aygenc 2004, Turkey)", "400 mg three times daily vs none, postoperative RT", [
        "Randomised, 78 patients: less late skin change, fibrosis and soft-tissue necrosis (p&lt;0.05); no effect on acute reactions. Not confirmed.",
        "As treatment with vitamin E in a retrospective series, only 7 of 30 patients with head and neck cancer (23%) felt better. " + cit(40542130),
    ], [RCT]),
    T(30776452, "PRAVACUR (France)", "pravastatin 40 mg daily for 12 months, established neck fibrosis of grade 2 or worse", [
        "Phase II, 60 patients. Fibrosis at least 30% thinner on ultrasound in 35.7% (95% CI 21.6-52.0) of assessable patients; 13% stopped early for side effects. No randomised trial was found.",
    ], [SA2]),
    T(29756397, "Topical superoxide dismutase (Landeen 2018, USA)", "gel vs placebo for 3 months", [
        "Randomised, blinded: both arms improved, no difference.",
    ], [RCT]),
    T(37585677, "Cochrane review, hyperbaric oxygen (Lin 2023)", "late radiation injury at any site", [
        "18 randomised trials, 1071 patients. Resolution or marked improvement RR 1.39 (95% CI 1.02-1.89), low certainty. For the jaw see " + wiki("Toxicity/Osteoradionecrosis", "Osteoradionecrosis") + ".",
        "Head and neck studies only (17 studies, 640 patients): mostly positive, but low quality with a high risk of bias. " + cit(41044659),
    ], [COCH]),
])))

BOXES.append((GE, G("top", "Survivorship: ACS guideline 2016 (endorsed by ASCO 2017) and AHNS consensus 2022", [
    ("Lymphoedema (ACS):", "check for it, and refer patients with symptoms for decongestive therapy.", "Level IIA"),
    ("Shoulder and neck (ACS):", "assess shoulder function after treatment (level IIA); refer pain, disability or accessory nerve palsy to rehabilitation (level IA).", "As stated"),
    ("Thyroid (ACS):", "TSH every 6-12 months after neck RT.", "Level III"),
    ("Mood (ACS):", "screen for distress, depression and anxiety.", "Level I"),
    ("Fatigue (ACS):", "assess and treat contributing causes (level 0); advise regular activity and offer cognitive behavioural therapy where suitable (level I).", "As stated"),
    ("Tobacco (ACS):", "advise and support stopping.", "Level I"),
    ("Physical activity (ACS):", "return to normal activity early (level III); strength training on at least 2 days a week (level IA).", "As stated"),
    ("Trismus (ACS):", "refer to rehabilitation and dental care, and treat as soon as it is found (level 0); nerve-stabilising drugs for pain and spasm (level IIA).", "As stated"),
    ("AHNS 2022:", "a multidisciplinary consensus on voice, swallowing, fatigue, pain, lymphoedema, mood, activity and return to work.", "Consensus with evidence review"),
], "Sources: " + a(ACSG, "ACS guideline summary") + " and " + a("https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/7743aa67-bd20-4f71-820f-e5172bc9290c", "ASHA evidence map") + " (" + lk(27002678, "PubMed") + "; ASCO endorsement " + lk(28240970, "PubMed") + "); "
   + a(PMC + "PMC8823162/", "AHNS consensus (full text)") + " (" + lk(35155786, "PubMed") + "). Swallowing recommendations: " + wiki("Toxicity/Dysphagia", "Dysphagia") + ".")))

# ============================================================= LISTS
NAMES = {
    DY: ["DARS", "TORPEdO", "MD Anderson proton trial", "UPGRADE-RT", "ARTFORCE", "PRO-ACTIVE", "PRESTO", "SwallowIT", "PANTAP", "MANTLE", "DAHANCA 6 and 7", "JCOG1008", "CITOR", "ASPEN 2026", "AAO-HNS 2023", "ESPEN 2021", "ACS 2016"],
    LA: ["QUANTEC", "RTOG 91-11", "Cairo single-cord trial", "Gothenburg voice trial"],
    GE: ["RTOG 0522", "ARTFORCE", "RTOG 91-11", "RTOG 9003", "DAHANCA 6 and 7", "PRAVACUR", "ACS 2016", "AHNS 2022"],
    SC: ["SwallPEG", "PvR", "Swedish PEG trial", "TUBE", "EAT (TROG 12.03)", "IMPATOX", "ASPEN 2026", "ESPEN 2021", "SHINE-MDT", "EGeSOR", "HN-STAR", "APCOT", "RAREST-02", "NUTRIMOUV", "DAHANCA 31", "DAHANCA 25A", "FIT4TREAT", "NUCAI"],
}
UNREADABLE = [
    "PRO-ACTIVE (LBA12000): meeting abstract only; no journal paper found",
    "AAO-HNS expert consensus statement on dysphagia 2023: journal text not open; statements read through the ASHA evidence map",
    "ACS guideline 2016: recommendations and levels read at guidelinecentral.com and the ASHA evidence map, not in the journal PDF",
    "UK National Multidisciplinary Guidelines 6th ed. 2024 (PMID 38482835): swallowing and nutrition chapters not reached; not used",
    "Silander 2012 (PMID 21374756): abstract only, so the weight-loss figures on the original page could not be checked",
    "Errata without readable text: PMID 32531393 (EAT), 37578414 (RTOG 0522), 43132031 (EGeSOR quality of life)",
]
NO_RESULTS = [
    "PRO-ACTIVE (NCT03455608): completed; presented at ASCO 2025, journal paper pending. ClinicalTrials.gov",
    "DAHANCA 35 (NCT04607694): protons vs photons, 600 planned, co-primary endpoint late dysphagia of grade 2 or worse; status unknown. ClinicalTrials.gov",
    "VOCAL (NCT03759431): phase II, vocal-cord-only vs whole-larynx RT; active, not recruiting; primary completion December 2026. ClinicalTrials.gov",
    "CSEP (NCT05256238): completed June 2025, 133 patients, no results posted. ClinicalTrials.gov",
    "STOP LCNP (NCT04151082): phase I steroid trial for lower cranial neuropathy; recruiting; interim report only. ClinicalTrials.gov",
]
ERRORS = [
    "Toxicity/Dysphagia: the Schwartz MD Anderson entry is labelled 2012; the citation in the same entry and the PubMed record both give 2010. https://pubmed.ncbi.nlm.nih.gov/20646872/",
    "HN-supportive_care, Silander 2012: original says weight loss at 6 months did not differ (8.8 vs 9.6 kg, p=NS); the abstract says weight loss was significantly less with the prophylactic tube. Full text not read, so this is a doubt, not a proven error. https://pubmed.ncbi.nlm.nih.gov/21374756/",
]
CONSTRAINTS = [
    ("Pharyngeal constrictors", "Late dysphagia (MDADI at 12 months)", "Mean below 50 Gy to the part outside the high-dose target; tested in the DARS phase III trial", lk(37423227, "DARS 2023")),
    ("Pharyngeal constrictors", "Late dysphagia of grade 2 or worse", "Mean below 58 Gy: predicted risk below 5% (grade 3 or worse: below 61 Gy)", lk(30657398, "Tsai 2017")),
    ("Pharyngeal constrictors", "Aspiration on videofluoroscopy", "Mean 56 Gy: 25%; 63 Gy: 50%", lk(21592678, "Eisbruch 2011")),
    ("Larynx", "Aspiration on videofluoroscopy", "Mean 39 Gy: 25%; 56 Gy: 50%", lk(21592678, "Eisbruch 2011")),
    ("Larynx", "Laryngeal oedema of grade 2 or worse", "Mean 44 Gy or less and V50 of 27% or less", a(PMC + "PMC2833104/", "QUANTEC 2010")),
    ("Larynx", "Voice change", "Mean 40-45 Gy; maximum below 63-66 Gy if the tumour allows", a(PMC + "PMC2833104/", "QUANTEC 2010")),
    ("Glottic larynx", "Patient-reported voice change at 12 months", "Mean 20 Gy or less: 10%; above 50 Gy: 63%", lk(24803039, "Vainshtein 2014")),
    ("Supraglottic larynx", "Death from aspiration pneumonia (postoperative RT, oral cancer)", "Higher risk at a mean of 50 Gy or more", lk(40187239, "Lin 2025")),
    ("Oesophageal inlet", "Tube dependence at 6 months", "Mean 44 Gy: risk above 25%", lk(27688116, "Guo 2016")),
    ("Upper oesophagus", "Stricture", "Mean below 65 Gy to the first 2 cm and below 60 Gy to the first 5 cm", a(PMC + "PMC2833104/", "QUANTEC 2010, citing Laurell")),
    ("Geniohyoid and mylohyoid muscles", "Dysphagia (DIGEST grade 2 or worse)", "V61 below 18.57%", lk(29961581, "Kamal 2018")),
    ("Chewing muscles, ipsilateral block", "Worsening trismus at 6 months", "Mean 40 Gy or less", lk(29630433, "Hague 2018, n=20")),
    ("Masseter, ipsilateral", "Trismus at 13 weeks", "Mean cut-off 22 Gy", lk(30652390, "Kraaijenga 2019")),
    ("Medial pterygoid, ipsilateral", "Trismus at 13 weeks", "Mean cut-off 58 Gy", lk(30652390, "Kraaijenga 2019")),
    ("Lateral pterygoid, ipsilateral", "Late patient-reported trismus", "Mean below 61 Gy; V27 below 98.6%", lk(32387489, "MD Anderson 2020")),
]
