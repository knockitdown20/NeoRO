"""Oral mucositis, candidiasis, radiation dermatitis and pain in head and neck radiotherapy.

Pages: Supportive_care/Oral_mucositis (prevention and treatment trials), Toxicity/Mucositis (risk, dose-response),
HN-supportive_care (Candidiasis, Radiation_dermatitis). Sources read 26 December 2026; audit notes in
/home/claude/work/notes/hn_tech_mucositis.md. The CIT dictionary is copied from the PubMed records.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF

OM = "Supportive_care/Oral_mucositis"
TM = "Toxicity/Mucositis"
SC = "HN-supportive_care"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
P3 = "Randomised phase III"
RCT = "Randomised trial"
SYST = "Systematic review"
NEG = "Negative trial"
PROSP = "Prospective cohort"
PILOT = "Small randomised trial"

CIT = {  # PubMed ID: citation, title, first author, year, DOI (copied from the PubMed records)
    7718260: ('Franzén L, Henriksson R, Littbrand B, et al. Acta Oncol 1995;34(2):219-23', 'Effects of sucralfate on mucositis during and following radiotherapy of malignancies in the head and neck region. A double-blind placebo-controlled study.', 'Franzén', 1995, '10.3109/02841869509093959'),
    7989938: ('Foote RL, Loprinzi CL, Frank AR, et al. J Clin Oncol 1994;12(12):2630-3', 'Randomized trial of a chlorhexidine mouthwash for alleviation of radiation-induced mucositis.', 'Foote', 1994, '10.1200/JCO.1994.12.12.2630'),
    8083112: ('Makkonen TA, Boström P, Vilja P, et al. Int J Radiat Oncol Biol Phys 1994;30(1):177-82', 'Sucralfate mouth washing in the prevention of radiation-induced mucositis: a placebo-controlled double-blind randomized study.', 'Makkonen', 1994, '10.1016/0360-3016(94)90533-9'),
    8113113: ('Epstein JB, Wong FL. Int J Radiat Oncol Biol Phys 1994;28(3):693-8', 'The efficacy of sucralfate suspension in the prevention of oral mucositis due to radiation therapy.', 'Epstein', 1994, '10.1016/0360-3016(94)90195-3'),
    8688343: ('Symonds RP, McIlroy P, Khorrami J, et al. Br J Cancer 1996;74(2):312-7', 'The reduction of radiation mucositis by selective decontamination antibiotic pastilles: a placebo-controlled double-blind trial.', 'Symonds', 1996, '10.1038/bjc.1996.359'),
    9179067: ('Okuno SH, Foote RL, Loprinzi CL, et al. Cancer 1997;79(11):2193-9', 'A randomized trial of a nonabsorbable antibiotic lozenge given to alleviate radiation-induced mucositis.', 'Okuno', 1997, '10.1002/(sici)1097-0142(19970601)79:11<2193::aid-cncr18>3.0.co;2-r'),
    9683362: ('Lievens Y, Haustermans K, Van den Weyngaert D, et al. Radiother Oncol 1998;47(2):149-53', 'Does sucralfate reduce the acute side-effects in head and neck cancer treated with radiotherapy? A double-blind randomized trial.', 'Lievens', 1998, '10.1016/s0167-8140(97)00231-4'),
    9916467: ('Mücke R, Kaben U, Libera T, et al. Mycoses 1998;41(9-10):421-3', 'Fluconazole prophylaxis in patients with head and neck tumours undergoing radiation and radiochemotherapy.', 'Mücke', 1998, '10.1111/j.1439-0507.1998.tb00364.x'),
    9916664: ('Cengiz M, Ozyar E, Oztürk D, et al. J Clin Gastroenterol 1999;28(1):40-3', 'Sucralfate in the prevention of radiation-induced oral mucositis.', 'Cengiz', 1999, '10.1097/00004836-199901000-00009'),
    10562690: ('Carter DL, Hebert ME, Smink K, et al. Head Neck 1999;21(8):760-6', 'Double blind randomized trial of sucralfate vs placebo during radical radiotherapy for head and neck cancers.', 'Carter', 1999, '10.1002/(sici)1097-0347(199912)21:8<760::aid-hed12>3.0.co;2-#'),
    10701730: ('Makkonen TA, Minn H, Jekunen A, et al. Int J Radiat Oncol Biol Phys 2000;46(3):525-34', 'Granulocyte macrophage-colony stimulating factor (GM-CSF) and sucralfate in prevention of radiation-induced mucositis: a prospective randomized study.', 'Makkonen', 2000, '10.1016/s0360-3016(99)00452-6'),
    10889930: ('Etiz D, Erkal HS, Serin M, et al. Oral Oncol 2000;36(1):116-20', 'Clinical and histopathological evaluation of sucralfate in prevention of oral mucositis induced by radiation therapy in patients with head and neck malignancies.', 'Etiz', 2000, '10.1016/s1368-8375(99)00075-5'),
    11380220: ('Wijers OB, Levendag PC, Harms ER, et al. Int J Radiat Oncol Biol Phys 2001;50(2):343-52', 'Mucositis reduction by selective elimination of oral flora in irradiated cancers of the head and neck: a placebo-controlled double-blind randomized study.', 'Wijers', 2001, '10.1016/s0360-3016(01)01444-4'),
    11550161: ('Epstein JB, Silverman S, Paggiarino DA, et al. Cancer 2001;92(4):875-85', 'Benzydamine HCl for prophylaxis of radiation-induced oral mucositis: results from a multicenter, randomized, double-blind, placebo-controlled clinical trial.', 'Epstein', 2001, '10.1002/1097-0142(20010815)92:4<875::aid-cncr1396>3.0.co;2-1'),
    11597377: ('Sprinzl GM, Galvan O, de Vries A, et al. Eur J Cancer 2001;37(16):2003-9', 'Local application of granulocyte-macrophage colony stimulating factor (GM-CSF) for the treatment of oral mucositis.', 'Sprinzl', 2001, '10.1016/s0959-8049(01)00170-8'),
    11765070: ('Ehrnrooth E, Grau C, Zachariae R, et al. Acta Oncol 2001;40(6):745-50', 'Randomized trial of opioids versus tricyclic antidepressants for radiation-induced mucositis pain in head and neck cancer.', 'Ehrnrooth', 2001, '10.1080/02841860152619179'),
    12076696: ('Lefebvre JL, Domenge C, Study Group of Mucositis. Oral Oncol 2002;38(4):337-42', 'A comparative study of the efficacy and safety of fluconazole oral suspension and amphotericin B oral suspension in cancer patients with mucositis.', 'Lefebvre', 2002, '10.1016/s1368-8375(01)00063-x'),
    12243825: ('Saarilahti K, Kajanti M, Joensuu T, et al. Int J Radiat Oncol Biol Phys 2002;54(2):479-85', 'Comparison of granulocyte-macrophage colony-stimulating factor and sucralfate mouthwashes in the prevention of radiation-induced mucositis: a double-blind prospective randomized phase III study.', 'Saarilahti', 2002, '10.1016/s0360-3016(02)02935-8'),
    12351592: ('El-Sayed S, Nabid A, Shelley W, et al. J Clin Oncol 2002;20(19):3956-63', 'Prophylaxis of radiation-associated mucositis in conventionally treated patients with head and neck cancer: a double-blind, phase III, randomized, controlled trial evaluating the clinical efficacy of an antimicrobial lozenge using a validated mucositis scoring system.', 'El-Sayed', 2002, '10.1200/JCO.2002.05.046'),
    12412178: ('Cerchietti LC, Navigante AH, Bonomi MR, et al. Cancer 2002;95(10):2230-6', 'Effect of topical morphine for mucositis-associated pain following concomitant chemoradiotherapy for head and neck carcinoma.', 'Cerchietti', 2002, '10.1002/cncr.10938'),
    12629054: ('Koc M, Aktas E. Jpn J Clin Oncol 2003;33(2):57-60', 'Prophylactic treatment of mycotic mucositis in radiotherapy of patients with head and neck cancers.', 'Koc', 2003, '10.1093/jjco/hyg017'),
    12671696: ('Stokman MA, Spijkervet FK, Burlage FR, et al. Br J Cancer 2003;88(7):1012-6', 'Oral mucositis and selective elimination of oral flora in head and neck cancer patients receiving radiotherapy: a double-blind randomised clinical trial.', 'Stokman', 2003, '10.1038/sj.bjc.6600824'),
    12742264: ('Trotti A, Bellm LA, Epstein JB, et al. Radiother Oncol 2003;66(3):253-62', 'Mucositis incidence, severity and associated outcomes in patients with head and neck cancer receiving radiotherapy with or without chemotherapy: a systematic literature review.', 'Trotti', 2003, '10.1016/s0167-8140(02)00404-8'),
    14967419: ('Trotti A, Garden A, Warde P, et al. Int J Radiat Oncol Biol Phys 2004;58(3):674-81', 'A multinational, randomized phase III trial of iseganan HCl oral solution for reducing the severity of oral mucositis in patients receiving radiotherapy for head-and-neck malignancy.', 'Trotti', 2004, '10.1016/S0360-3016(03)01627-4'),
    15054734: ('Ferreira PR, Fleck JF, Diehl A, et al. Head Neck 2004;26(4):313-21', 'Protective effect of alpha-tocopherol in head and neck cancer radiation-induced mucositis: a double-blind randomized trial.', 'Ferreira', 2004, '10.1002/hed.10382'),
    15337553: ('Su CK, Mehta V, Ravikumar L, et al. Int J Radiat Oncol Biol Phys 2004;60(1):171-7', 'Phase II double-blind randomized study comparing oral aloe vera versus placebo to prevent radiation-related mucositis in patients with head-and-neck neoplasms.', 'Su', 2004, '10.1016/j.ijrobp.2004.02.012'),
    15947956: ('Nicolatou-Galitis O, Velegraki A, Sotiropoulou-Lontou A, et al. Support Care Cancer 2006;14(1):44-51', 'Effect of fluconazole antifungal prophylaxis on oral mucositis in head and neck cancer patients receiving radiotherapy.', 'Nicolatou-Galitis', 2006, '10.1007/s00520-005-0835-2'),
    16110136: ('Masucci G, Broman P, Kelly C, et al. Med Oncol 2005;22(3):247-56', 'Therapeutic efficacy by recombinant human granulocyte/monocyte-colony stimulating factor on mucositis occurring in patients with oral and oropharynx tumors treated with curative radiotherapy: a multicenter open randomized phase III study.', 'Masucci', 2005, '10.1385/MO:22:3:247'),
    16243440: ('Buentzel J, Micke O, Adamietz IA, et al. Int J Radiat Oncol Biol Phys 2006;64(3):684-91', 'Intravenous amifostine during chemoradiotherapy for head-and-neck cancer: a randomized placebo-controlled phase III study.', 'Buentzel', 2006, '10.1016/j.ijrobp.2005.08.005'),
    16648511: ('Elliott EA, Wright JR, Swann RS, et al. J Clin Oncol 2006;24(13):2092-7', 'Phase III Trial of an emulsion containing trolamine for the prevention of radiation dermatitis in patients with advanced squamous cell carcinoma of the head and neck: results of Radiation Therapy Oncology Group Trial 99-13.', 'Elliott', 2006, '10.1200/JCO.2005.04.9148'),
    16751063: ('Lin LC, Que J, Lin LK, et al. Int J Radiat Oncol Biol Phys 2006;65(3):745-50', 'Zinc supplementation to improve mucositis and dermatitis in patients after radiotherapy for head-and-neck cancers: a double-blind, randomized study.', 'Lin', 2006, '10.1016/j.ijrobp.2006.01.015'),
    16803675: ('Su YB, Vickers AJ, Zelefsky MJ, et al. Cancer J 2006;12(3):182-8', 'Double-blind, placebo-controlled, randomized trial of granulocyte-colony stimulating factor during postoperative radiotherapy for squamous head and neck cancer.', 'Su', 2006, '10.1097/00130404-200605000-00005'),
    16823067: ("McAleese JJ, Bishop KM, A'Hern R, et al. Br J Radiol 2006;79(943):608-13", 'Randomized phase II study of GM-CSF to reduce mucositis caused by accelerated radiotherapy of laryngeal cancer.', 'McAleese', 2006, '10.1259/bjr/55190439'),
    16981945: ('Veness MJ, Foroudi F, Gebski V, et al. Australas Radiol 2006;50(5):468-74', 'Use of topical misoprostol to reduce radiation-induced mucositis: results of a randomized, double-blind, placebo-controlled trial.', 'Veness', 2006, '10.1111/j.1440-1673.2006.01628.x'),
    17011465: ('Sanguineti G, Endres EJ, Gunn BG, et al. Int J Radiat Oncol Biol Phys 2006;66(3):931-8', 'Is there a "mucosa-sparing" benefit of IMRT for head-and-neck cancer?', 'Sanguineti', 2006, '10.1016/j.ijrobp.2006.05.060'),
    17253497: ('Clarkson JE, Worthington HV, Eden OB. Cochrane Database Syst Rev 2007;2007(1):CD003807', 'Interventions for preventing oral candidiasis for patients with cancer receiving treatment.', 'Clarkson', 2007, '10.1002/14651858.CD003807.pub3'),
    17293228: ('Ryu JK, Swann S, LeVeque F, et al. Int J Radiat Oncol Biol Phys 2007;67(3):643-50', 'The impact of concurrent granulocyte macrophage-colony stimulating factor on radiation-induced mucositis in head and neck cancer patients: a double-blind placebo-controlled prospective phase III study by Radiation Therapy Oncology Group 9901.', 'Ryu', 2007, '10.1016/j.ijrobp.2006.09.043'),
    17363185: ('Macmillan MS, Wells M, MacBride S, et al. Int J Radiat Oncol Biol Phys 2007;68(3):864-72', 'Randomized comparison of dry dressings versus hydrogel in management of radiation-induced moist desquamation.', 'Macmillan', 2007, '10.1016/j.ijrobp.2006.12.049'),
    18044772: ('Bensadoun RJ, Daoud J, El Gueddari B, et al. Cancer 2008;112(1):204-11', 'Comparison of the efficacy and safety of miconazole 50-mg mucoadhesive buccal tablets with miconazole 500-mg gel in the treatment of oropharyngeal candidiasis: a prospective, randomized, single-blind, multicenter, comparative, phase III trial in patients treated with radiotherapy for head and neck cancer.', 'Bensadoun', 2008, '10.1002/cncr.23152'),
    18417299: ('Narayan S, Lehmann J, Coleman MA, et al. Int J Radiat Oncol Biol Phys 2008;72(3):756-62', 'Prospective evaluation to establish a dose response for clinical oral mucositis in patients undergoing head-and-neck conformal radiotherapy.', 'Narayan', 2008, '10.1016/j.ijrobp.2008.01.060'),
    18419630: ('Corvò R, Amichetti M, Ascarelli A, et al. Eur J Cancer Care (Engl) 2008;17(3):270-7', 'Effects of fluconazole in the prophylaxis of oropharyngeal candidiasis in patients undergoing radiotherapy for head and neck tumour: results from a double-blind placebo-controlled trial.', 'Corvò', 2008, '10.1111/j.1365-2354.2007.00855.x'),
    18455324: ('Rosenthal DI, Chambers MS, Fuller CD, et al. Int J Radiat Oncol Biol Phys 2008;72(3):747-55', 'Beam path toxicities to non-target structures during intensity-modulated radiation therapy for head and neck cancer.', 'Rosenthal', 2008, '10.1016/j.ijrobp.2008.01.012'),
    18485252: ('Rashad UM, Al-Gezawy SM, El-Gezawy E, et al. J Laryngol Otol 2009;123(2):223-8', 'Honey as topical prophylaxis against radiochemotherapy-induced mucositis in head and neck cancer.', 'Rashad', 2009, '10.1017/S0022215108002478'),
    18666721: ('Gollins S, Gaffney C, Slade S, et al. J Wound Care 2008;17(6):268-70, 272, 274-5', 'RCT on gentian violet versus a hydrogel dressing for radiotherapy-induced moist skin desquamation.', 'Gollins', 2008, '10.12968/jowc.2008.17.6.29589'),
    18701763: ('Russo G, Haddad R, Posner M, et al. Oncologist 2008;13(8):886-98', 'Radiation treatment breaks and ulcerative mucositis in head and neck cancer.', 'Russo', 2008, '10.1634/theoncologist.2008-0024'),
    18805649: ('Bjarnason GA, Mackenzie RG, Nabid A, et al. Int J Radiat Oncol Biol Phys 2009;73(1):166-72', 'Comparison of toxicity associated with early morning versus late afternoon radiotherapy in patients with head-and-neck cancer: a prospective randomized trial of the National Cancer Institute of Canada Clinical Trials Group (HN3).', 'Bjarnason', 2009, '10.1016/j.ijrobp.2008.07.009'),
    18973181: ('Elting LS, Keefe DM, Sonis ST, et al. Cancer 2008;113(10):2704-13', 'Patient-reported measurements of oral mucositis in head and neck cancer patients treated with radiotherapy with or without chemotherapy: demonstration of increased frequency, severity, resistance to palliation, and impact on quality of life.', 'Elting', 2008, '10.1002/cncr.23898'),
    19267733: ('Kazemian A, Kamian S, Aghili M, et al. Eur J Cancer Care (Engl) 2009;18(2):174-8', 'Benzydamine for prophylaxis of radiation-induced oral mucositis in head and neck cancers: a double-blind placebo-controlled randomized clinical trial.', 'Kazemian', 2009, '10.1111/j.1365-2354.2008.00943.x'),
    19412843: ('Goyal M, Shukla P, Gupta D, et al. Int J Radiat Biol 2009;85(6):504-9', 'Oral mucositis in morning vs. evening irradiated patients: a randomised prospective study.', 'Goyal', 2009, '10.1080/09553000902883802'),
    19514089: ('Wu HG, Song SY, Kim YS, et al. Cancer 2009;115(16):3699-708', 'Therapeutic effect of recombinant human epidermal growth factor (RhEGF) on mucositis in patients undergoing radiotherapy, with or without chemotherapy, for head and neck cancer: a double-blind placebo-controlled prospective phase 2 multi-institutional clinical trial.', 'Wu', 2009, '10.1002/cncr.24414'),
    19827964: ('Vayne-Bossert P, Escher M, de Vautibault CG, et al. J Palliat Med 2010;13(2):125-8', 'Effect of topical morphine (mouthwash) on oral pain due to chemotherapy- and/or radiotherapy-induced mucositis: a randomized double-blinded study.', 'Vayne-Bossert', 2010, '10.1089/jpm.2009.0195'),
    20032609: ('Jham BC, Chen H, Carvalho AL, et al. J Oral Sci 2009;51(4):565-72', 'A randomized phase III prospective trial of bethanechol to prevent mucositis, candidiasis, and taste loss in patients with head and neck cancer undergoing radiotherapy: a secondary analysis.', 'Jham', 2009, '10.2334/josnusd.51.565'),
    20382075: ('Overgaard J, Mohanti BK, Begum N, et al. Lancet Oncol 2010;11(6):553-60', 'Five versus six fractions of radiotherapy per week for squamous-cell carcinoma of the head and neck (IAEA-ACC study): a randomised, multicentre trial.', 'Overgaard', 2010, '10.1016/S1470-2045(10)70072-3'),
    20449755: ('Lalla RV, Latortue MC, Hong CH, et al. Support Care Cancer 2010;18(8):985-92', 'A systematic review of oral fungal infections in patients receiving cancer therapy.', 'Lalla', 2010, '10.1007/s00520-010-0892-z'),
    20574929: ('Lin YS, Lin LC, Lin SW, et al. Nutr Cancer 2010;62(5):682-91', 'Discrepancy of the effects of zinc supplementation on the prevention of radiotherapy-induced mucositis between patients with nasopharyngeal carcinoma and those with oral cancers: subgroup analysis of a double-blind, randomized study.', 'Lin', 2010, '10.1080/01635581003605532'),
    20594986: ('Gligorov J, Bastit L, Gervais H, et al. Int J Radiat Oncol Biol Phys 2011;80(2):532-9', 'Prevalence and treatment management of oropharyngeal candidiasis in cancer patients: results of the French CANDIDOSCOPE study.', 'Gligorov', 2011, '10.1016/j.ijrobp.2010.02.006'),
    20614427: ('Worthington HV, Clarkson JE, Khalid T, et al. Cochrane Database Syst Rev 2010;2010(7):CD001972', 'Interventions for treating oral candidiasis for patients with cancer receiving treatment.', 'Worthington', 2010, '10.1002/14651858.CD001972.pub4'),
    20687070: ('Clarkson JE, Worthington HV, Furness S, et al. Cochrane Database Syst Rev 2010;2010(8):CD001973', 'Interventions for treating oral mucositis for patients with cancer receiving treatment.', 'Clarkson', 2010, '10.1002/14651858.CD001973.pub4'),
    20732757: ('Studer G, Brown M, Salgueiro EB, et al. Int J Radiat Oncol Biol Phys 2011;81(1):110-7', 'Grade 3/4 dermatitis in head and neck cancer patients treated with concurrent cetuximab and IMRT.', 'Studer', 2011, '10.1016/j.ijrobp.2010.05.018'),
    20826029: ('Wu SX, Cui TT, Zhao C, et al. Radiother Oncol 2010;97(1):113-8', 'A prospective, randomized, multi-center trial to investigate Actovegin in prevention and treatment of acute oral mucositis caused by chemoradiotherapy for nasopharyngeal carcinoma.', 'Wu', 2010, '10.1016/j.radonc.2010.08.003'),
    21163585: ('Gouvêa de Lima A, Villar RC, de Castro G, et al. Int J Radiat Oncol Biol Phys 2012;82(1):270-5', 'Oral mucositis prevention by low-level laser therapy in head-and-neck cancer patients undergoing concurrent chemoradiotherapy: a phase III randomized study.', 'Gouvêa de Lima', 2012, '10.1016/j.ijrobp.2010.10.012'),
    21479787: ('Bensadoun RJ, Patton LL, Lalla RV, et al. Support Care Cancer 2011;19(6):737-44', 'Oropharyngeal candidiasis in head and neck cancer patients treated with radiation: update 2011.', 'Bensadoun', 2011, '10.1007/s00520-011-1154-4'),
    21491378: ('Worthington HV, Clarkson JE, Bryan G, et al. Cochrane Database Syst Rev 2011;2011(4):CD000978', 'Interventions for preventing oral mucositis for patients with cancer receiving treatment.', 'Worthington', 2011, '10.1002/14651858.CD000978.pub5'),
    21606209: ('Bernier J, Russi EG, Homey B, et al. Ann Oncol 2011;22(10):2191-200', 'Management of radiation dermatitis in patients receiving cetuximab and radiotherapy for locally advanced squamous cell carcinoma of the head and neck: proposals for a revised grading system and consensus management guidelines.', 'Bernier', 2011, '10.1093/annonc/mdr139'),
    21636188: ('Bardy J, Molassiotis A, Ryder WD, et al. Br J Oral Maxillofac Surg 2012;50(3):221-6', 'A double-blind, placebo-controlled, randomised trial of active manuka honey and standard oral care for radiation-induced oral mucositis.', 'Bardy', 2012, '10.1016/j.bjoms.2011.03.005'),
    21670447: ('Henke M, Alfonsi M, Foa P, et al. J Clin Oncol 2011;29(20):2815-20', 'Palifermin decreases severe oral mucositis of patients undergoing postoperative radiochemotherapy for head and neck cancer: a randomized, placebo-controlled trial.', 'Henke', 2011, '10.1200/JCO.2010.32.4103'),
    21670453: ('Le QT, Kim HE, Schneider CJ, et al. J Clin Oncol 2011;29(20):2808-14', 'Palifermin reduces severe mucositis in definitive chemoradiotherapy of locally advanced head and neck cancer: a randomized, placebo-controlled study.', 'Le', 2011, '10.1200/JCO.2010.32.4095'),
    21741230: ('Sharma A, Rath GK, Chaudhary SP, et al. Eur J Cancer 2012;48(6):875-81', 'Lactobacillus brevis CD2 lozenges reduce radiation- and chemotherapy-induced mucositis in patients with head and neck cancer: a randomized double-blind placebo-controlled study.', 'Sharma', 2012, '10.1016/j.ejca.2011.06.010'),
    21878428: ('Langendijk JA, Oosting SF. Ann Oncol 2011;22(10):2157-9', 'Grading system and management guidelines for dermatitis induced by head and neck radiotherapy plus cetuximab: clinical validation required.', 'Langendijk', 2011, '10.1093/annonc/mdr410'),
    21911312: ('Carvalho PA, Jaguar GC, Pellizzon AC, et al. Oral Oncol 2011;47(12):1176-81', 'Evaluation of low-level laser therapy in the prevention and treatment of radiation-induced mucositis: a double-blind randomized study in head and neck cancer patients.', 'Carvalho', 2011, '10.1016/j.oraloncology.2011.08.021'),
    22398313: ('Mortensen HR, Overgaard J, Specht L, et al. Radiother Oncol 2012;103(1):69-75', 'Prevalence and peak incidence of acute and late normal tissue morbidity in the DAHANCA 6&7 randomised trial with accelerated radiotherapy for head and neck cancer.', 'Mortensen', 2012, '10.1016/j.radonc.2012.01.002'),
    22884841: ('Gautam AP, Fernandes DJ, Vidyasagar MS, et al. Radiother Oncol 2012;104(3):349-54', 'Low level laser therapy for concurrent chemoradiotherapy induced oral mucositis in head and neck cancer patients - a triple blinded randomized controlled trial.', 'Gautam', 2012, '10.1016/j.radonc.2012.06.011'),
    23686379: ('Lambrecht M, Mercier C, Geussens Y, et al. Support Care Cancer 2013;21(10):2663-70', 'The effect of a supersaturated calcium phosphate mouth rinse on the development of oral mucositis in head and neck cancer patients treated with (chemo)radiation: a single-center, randomized, prospective study of a calcium phosphate mouth rinse + standard of care versus standard of care.', 'Lambrecht', 2013, '10.1007/s00520-013-1829-0'),
    23720981: ('Sangthawan D, Phungrassami T, Sinkitjarurnchai W. J Med Assoc Thai 2013;96(1):69-76', 'A randomized double-blind, placebo-controlled trial of zinc sulfate supplementation for alleviation of radiation-induced oral mucositis and pharyngitis in head and neck cancer patients.', 'Sangthawan', 2013, ''),
    24044799: ('Antunes HS, Herchenhorn D, Small IA, et al. Radiother Oncol 2013;109(2):297-302', 'Phase III trial of low-level laser therapy to prevent oral mucositis in head and neck cancer patients treated with concurrent chemoradiation.', 'Antunes', 2013, '10.1016/j.radonc.2013.08.010'),
    24164228: ('Oton-Leite AF, Elias LS, Morais MO, et al. Spec Care Dentist 2013;33(6):294-300', 'Effect of low level laser therapy in the reduction of oral complications in patients with cancer of the head and neck submitted to radiotherapy.', 'Oton-Leite', 2013, '10.1111/j.1754-4505.2012.00303.x'),
    24221577: ('Hawley P, Hovan A, McGahan CE, et al. Support Care Cancer 2014;22(3):751-61', 'A randomized placebo-controlled trial of manuka honey for radiation-induced oral mucositis.', 'Hawley', 2014, '10.1007/s00520-013-2031-0'),
    24442926: ('Hadjieva T, Cavallin-Ståhl E, Linden M, et al. Support Care Cancer 2014;22(6):1557-62', 'Treatment of oral mucositis pain following radiation therapy for head-and-neck cancer using a bioadhesive barrier-forming lipid solution.', 'Hadjieva', 2014, '10.1007/s00520-014-2117-3'),
    24492945: ('Hoffman KE, Pugh SL, James JL, et al. Qual Life Res 2014;23(6):1841-58', 'The impact of concurrent granulocyte-macrophage colony-stimulating factor on quality of life in head and neck cancer patients: results of the randomized, placebo-controlled Radiation Therapy Oncology Group 9901 trial.', 'Hoffman', 2014, '10.1007/s11136-014-0628-5'),
    24521675: ('Macann A, Fua T, Milross CG, et al. Int J Radiat Oncol Biol Phys 2014;88(3):572-9', 'Phase 3 trial of domiciliary humidification to mitigate acute mucosal toxicity during radiation therapy for head-and-neck cancer: first report of Trans Tasman Radiation Oncology Group (TROG) 07.03 RadioHUM study.', 'Macann', 2014, '10.1016/j.ijrobp.2013.11.226'),
    24733799: ('Leenstra JL, Miller RC, Qin R, et al. J Clin Oncol 2014;32(15):1571-7', 'Doxepin rinse versus placebo in the treatment of acute oral mucositis pain in patients receiving head and neck radiotherapy with or without chemotherapy: a phase III, randomized, double-blind trial (NCCTG-N09C6 [Alliance]).', 'Leenstra', 2014, '10.1200/JCO.2013.53.2630'),
    24788761: ('Gu J, Zhu S, Li X, et al. PLoS One 2014;9(5):e95968', 'Effect of amifostine in head and neck cancer patients treated with radiotherapy: a systematic review and meta-analysis based on randomized controlled trials.', 'Gu', 2014, '10.1371/journal.pone.0095968'),
    24877167: ('Allison RR, Ambrad AA, Arshoun Y, et al. Cancer 2014;120(9):1433-40', 'Multi-institutional, randomized, double-blind, placebo-controlled trial to assess the efficacy of a mucoadhesive hydrogel (MuGard) in mitigating oral mucositis symptoms in patients being treated with chemoradiation therapy for cancers of the head and neck.', 'Allison', 2014, '10.1002/cncr.28553'),
    24954065: ('Rao NG, Trotti A, Kim J, et al. Oral Oncol 2014;50(8):765-9', 'Phase II multicenter trial of Caphosol for the reduction of mucositis in patients receiving radiation therapy for head and neck cancer.', 'Rao', 2014, '10.1016/j.oraloncology.2014.06.001'),
    25151488: ('Lalla RV, Choquette LE, Curley KF, et al. Oral Oncol 2014;50(11):1098-103', 'Randomized double-blind placebo-controlled trial of celecoxib for oral mucositis in patients receiving radiation therapy for head and neck cancer.', 'Lalla', 2014, '10.1016/j.oraloncology.2014.08.001'),
    25351453: ('Tsujimoto T, Yamamoto Y, Wasa M, et al. Oncol Rep 2015;33(1):33-9', 'L-glutamine decreases the severity of mucositis induced by chemoradiotherapy in patients with locally advanced head and neck cancer: a double-blind, randomized, placebo-controlled trial.', 'Tsujimoto', 2015, '10.3892/or.2014.3564'),
    25471468: ('Sheibani KM, Mafi AR, Moghaddam S, et al. Asia Pac J Clin Oncol 2015;11(1):22-7', 'Efficacy of benzydamine oral rinse in prevention and management of radiation-induced oral mucositis: A double-blind placebo-controlled randomized clinical trial.', 'Sheibani', 2015, '10.1111/ajco.12288'),
    25704314: ('Gautam AP, Fernandes DJ, Vidyasagar MS, et al. J Photochem Photobiol B 2015;144:51-6', 'Low level laser therapy against radiation induced oral mucositis in elderly head and neck cancer patients-a randomized placebo controlled trial.', 'Gautam', 2015, '10.1016/j.jphotobiol.2015.01.011'),
    25779721: ('Dean JA, Welsh LC, Gulliford SL, et al. Radiother Oncol 2015;115(1):63-6', 'A novel method for delineation of oral mucosa for radiotherapy dose-response studies.', 'Dean', 2015, '10.1016/j.radonc.2015.02.020'),
    25920015: ('Mazzola R, Ricchetti F, Fersino S, et al. Head Neck 2016;38 Suppl 1:E815-9', 'Predictors of mucositis in oropharyngeal and oral cavity cancer in patients treated with volumetric modulated radiation treatment: A dose-volume analysis.', 'Mazzola', 2016, '10.1002/hed.24106'),
    26142468: ('Peterson DE, Boers-Doets CB, Bensadoun RJ, et al. Ann Oncol 2015;26 Suppl 5:v139-51', 'Management of oral and gastrointestinal mucosal injury: ESMO Clinical Practice Guidelines for diagnosis, treatment, and follow-up.', 'Peterson', 2015, '10.1093/annonc/mdv202'),
    26970676: ('Dean JA, Welsh LC, McQuaid D, et al. Radiother Oncol 2016;119(1):166-71', 'Assessment of fully-automated atlas-based segmentation of novel oral mucosal surface organ-at-risk.', 'Dean', 2016, '10.1016/j.radonc.2016.02.022'),
    26992271: ('Kataoka T, Kiyota N, Shimada T, et al. Auris Nasus Larynx 2016;43(6):677-84', 'Randomized trial of standard pain control with or without gabapentin for pain related to radiation-induced mucositis in head and neck cancer.', 'Kataoka', 2016, '10.1016/j.anl.2016.02.012'),
    27240717: ('Dean JA, Wong KH, Welsh LC, et al. Radiother Oncol 2016;120(1):21-7', 'Normal tissue complication probability (NTCP) modelling using spatial dose metrics and machine learning methods for severe acute oral mucositis resulting from head and neck radiotherapy.', 'Dean', 2016, '10.1016/j.radonc.2016.05.015'),
    27323346: ('Bonner JA, Giralt J, Harari PM, et al. Eur J Cancer 2016;64:1-11', 'Association of human papillomavirus and p16 status with mucositis and dysphagia for head and neck cancer patients treated with radiotherapy with or without cetuximab: Assessment from a phase 3 registration trial.', 'Bonner', 2016, '10.1016/j.ejca.2016.05.008'),
    27375766: ('Luo Y, Feng M, Fan Z, et al. Evid Based Complement Alternat Med 2016;2016:8692343', 'Effect of Kangfuxin Solution on Chemo/Radiotherapy-Induced Mucositis in Nasopharyngeal Carcinoma Patients: A Multicenter, Prospective Randomized Phase III Clinical Study.', 'Luo', 2016, '10.1155/2016/8692343'),
    27393218: ('Wong KH, Kuciejewska A, Sharabiani MTA, et al. Radiother Oncol 2017;122(2):207-211', 'A randomised controlled trial of Caphosol mouthwash in management of radiation-induced mucositis in head and neck cancer.', 'Wong', 2017, '10.1016/j.radonc.2016.06.015'),
    27593973: ('Yahya S, Benghiat H, Nightingale P, et al. Clin Oncol (R Coll Radiol) 2016;28(12):e216-e219', 'Does Dose to an Oral Mucosa Organ at Risk Predict the Duration of Grade 3 Mucositis after Intensity-modulated Radiotherapy for Oropharyngeal Cancer?', 'Yahya', 2016, '10.1016/j.clon.2016.08.009'),
    27987094: ('Rastogi M, Khurana R, Revannasiddaiah S, et al. Support Care Cancer 2017;25(5):1439-1443', 'Role of benzydamine hydrochloride in the prevention of oral mucositis in head and neck cancer patients treated with radiotherapy (>50 Gy) with or without chemotherapy.', 'Rastogi', 2017, '10.1007/s00520-016-3548-9'),
    28075506: ('Cardona A, Balouch A, Abdul MM, et al. J Oral Pathol Med 2017;46(9):680-688', 'Efficacy of chlorhexidine for the prevention and treatment of oral mucositis in cancer patients: a systematic review with meta-analyses.', 'Cardona', 2017, '10.1111/jop.12549'),
    28476132: ('Yokota T, Ogawa T, Takahashi S, et al. BMC Cancer 2017;17(1):314', 'Efficacy and safety of rebamipide liquid for chemoradiotherapy-induced oral mucositis in patients with head and neck cancer: a multicenter, randomized, double-blind, placebo-controlled, parallel-group phase II study.', 'Yokota', 2017, '10.1186/s12885-017-3295-4'),
    28560780: ('Marucci L, Farneti A, Di Ridolfi P, et al. Head Neck 2017;39(9):1761-1769', 'Double-blind randomized phase III study comparing a mixture of natural agents versus placebo in the prevention of acute mucositis during chemoradiotherapy for head and neck cancer.', 'Marucci', 2017, '10.1002/hed.24832'),
    28657801: ('Onseng K, Johns NP, Khuayjarernpanishk T, et al. J Altern Complement Med 2017;23(12):957-963', 'Beneficial Effects of Adjuvant Melatonin in Minimizing Oral Mucositis Complications in Head and Neck Cancer Patients Receiving Concurrent Chemoradiation.', 'Onseng', 2017, '10.1089/acm.2017.0081'),
    28688677: ('Antunes HS, Herchenhorn D, Small IA, et al. Oral Oncol 2017;71:11-15', 'Long-term survival of a randomized phase III trial of head and neck cancer patients receiving concurrent chemoradiation therapy with or without low-level laser therapy (LLLT) to prevent oral mucositis.', 'Antunes', 2017, '10.1016/j.oraloncology.2017.05.018'),
    28691202: ('Haumann J, van Kuijk SMJ, Geurts JW, et al. Pain Pract 2018;18(3):331-340', 'Methadone versus Fentanyl in Patients with Radiation-Induced Nociceptive Pain with Head and Neck Cancer: A Randomized Controlled Noninferiority Trial.', 'Haumann', 2018, '10.1111/papr.12609'),
    28738294: ('Li K, Yang L, Hu QY, et al. Transl Oncol 2017;10(5):752-759', 'Oral Mucosa Dose Parameters Predicting Grade ≥3 Acute Toxicity in Locally Advanced Nasopharyngeal Carcinoma Patients Treated With Concurrent Intensity-Modulated Radiation Therapy and Chemotherapy: An Independent Validation Study Comparing Oral Cavity versus Mucosal Surface Contouring Techniques.', 'Li', 2017, '10.1016/j.tranon.2017.06.011'),
    28942587: ('Chitapanarux I, Tungkasamit T, Petsuksiri J, et al. Support Care Cancer 2018;26(3):879-886', 'Randomized control trial of benzydamine HCl versus sodium bicarbonate for prophylaxis of concurrent chemoradiation-induced oral mucositis.', 'Chitapanarux', 2018, '10.1007/s00520-017-3904-4'),
    29072852: ('Wooding H, Yan J, Yuan L, et al. Br J Radiol 2018;91(1081):20170298', 'The effect of Mepitel Film on acute radiation-induced skin reactions in head and neck cancer patients: a feasibility study.', 'Wooding', 2018, '10.1259/bjr.20170298'),
    29181845: ('Riley P, Glenny AM, Worthington HV, et al. Cochrane Database Syst Rev 2017;11(11):CD011990', 'Interventions for preventing oral mucositis in patients with cancer receiving treatment: cytokines and growth factors.', 'Riley', 2017, '10.1002/14651858.CD011990.pub2'),
    29198343: ('Bonomo P, Loi M, Desideri I, et al. Crit Rev Oncol Hematol 2017;120:98-110', 'Incidence of skin toxicity in squamous cell carcinoma of the head and neck treated with radiotherapy and cetuximab: A systematic review.', 'Bonomo', 2017, '10.1016/j.critrevonc.2017.10.011'),
    29224827: ('Macann A, Fauzi F, Simpson J, et al. Oral Oncol 2017;75:75-80', 'Humidification mitigates acute mucosal toxicity during radiotherapy when factoring volumetric parameters. Trans Tasman Radiation Oncology Group (TROG) RadioHUM 07.03 substudy.', 'Macann', 2017, '10.1016/j.oraloncology.2017.10.021'),
    29224830: ('Peng H, Chen BB, Chen L, et al. Oral Oncol 2017;75:89-94', 'A network meta-analysis in comparing prophylactic treatments of radiotherapy-induced oral mucositis for patients with head and neck cancers receiving radiotherapy.', 'Peng', 2017, '10.1016/j.oraloncology.2017.11.001'),
    29280453: ('Tao Y, Auperin A, Sire C, et al. Int J Radiat Oncol Biol Phys 2017;99(3):590-595', 'Multicenter Randomized Double-Blind, Placebo-Controlled Trial GORTEC (Groupe Oncologie Radiotherapie Tete et Cou) 2009-01 Evaluating the Effect of the Regenerating Agent on Radiodermatitis of Head and Neck Cancer Patients.', 'Tao', 2017, '10.1016/j.ijrobp.2017.07.019'),
    29353657: ('Zheng B, Zhu X, Liu M, et al. Int J Radiat Oncol Biol Phys 2018;100(2):418-426', 'Randomized, Double-Blind, Placebo-Controlled Trial of Shuanghua Baihe Tablets to Prevent Oral Mucositis in Patients With Nasopharyngeal Cancer Undergoing Chemoradiation Therapy.', 'Zheng', 2018, '10.1016/j.ijrobp.2017.10.013'),
    29423682: ('Brandão TB, Morais-Faria K, Ribeiro ACP, et al. Support Care Cancer 2018;26(7):2417-2423', 'Locally advanced oral squamous cell carcinoma patients treated with photobiomodulation for prevention of oral mucositis: retrospective outcomes and safety analyses.', 'Brandão', 2018, '10.1007/s00520-018-4046-z'),
    29473247: ('Hamstra DA, Lee KC, Eisbruch A, et al. Head Neck 2018;40(7):1375-1388', 'Double-blind placebo-controlled multicenter phase II trial to evaluate D-methionine in preventing/reducing oral mucositis induced by radiation and chemotherapy for head and neck cancer.', 'Hamstra', 2018, '10.1002/hed.25115'),
    30022350: ('Kuo CC, Wang RH, Wang HH, et al. Support Care Cancer 2018;26(12):4001-4009', 'Meta-analysis of randomized controlled trials of the efficacy of propolis mouthwash in cancer therapy-induced oral mucositis.', 'Kuo', 2018, '10.1007/s00520-018-4344-5'),
    30457920: ('Jiang J, Li Y, Shen Q, et al. J Clin Oncol 2019;37(2):135-143', 'Effect of Pregabalin on Radiotherapy-Related Neuropathic Pain in Patients With Head and Neck Cancer: A Randomized Controlled Trial.', 'Jiang', 2019, '10.1200/JCO.18.00896'),
    30521105: ('Jiang C, Wang H, Xia C, et al. Cancer 2019;125(7):1081-1090', 'A randomized, double-blind, placebo-controlled trial of probiotics to reduce the severity of oral mucositis induced by chemoradiotherapy for patients with nasopharyngeal carcinoma.', 'Jiang', 2019, '10.1002/cncr.31907'),
    30569265: ('Bonomo P, Desideri I, Loi M, et al. Support Care Cancer 2019;27(8):2957-2967', 'Management of severe bio-radiation dermatitis induced by radiotherapy and cetuximab in patients with head and neck cancer: emphasizing the role of calcium alginate dressings.', 'Bonomo', 2019, '10.1007/s00520-018-4606-2'),
    30611598: ('Kawashita Y, Koyama Y, Kurita H, et al. Int J Oral Maxillofac Surg 2019;48(7):857-864', 'Effectiveness of a comprehensive oral management protocol for the prevention of severe oral mucositis in patients receiving radiotherapy with or without chemotherapy for oral cancer: a multicentre, phase II, randomized controlled trial.', 'Kawashita', 2019, '10.1016/j.ijom.2018.10.010'),
    30665451: ('Kawamura M, Yoshimura M, Asada H, et al. Radiat Oncol 2019;14(1):14', 'A scoring system predicting acute radiation dermatitis in patients with head and neck cancer treated with intensity-modulated radiotherapy.', 'Kawamura', 2019, '10.1186/s13014-019-1215-2'),
    30753262: ('Huang CJ, Huang MY, Fang PT, et al. Am J Clin Nutr 2019;109(3):606-614', 'Randomized double-blind, placebo-controlled trial evaluating oral glutamine on radiation-induced oral mucositis and dermatitis in head and neck cancer patients.', 'Huang', 2019, '10.1093/ajcn/nqy329'),
    30919153: ('Liu TM, Luo YW, Tam KW, et al. Support Care Cancer 2019;27(7):2361-2370', 'Prophylactic and therapeutic effects of honey on radiochemotherapy-induced mucositis: a meta-analysis of randomized controlled trials.', 'Liu', 2019, '10.1007/s00520-019-04722-3'),
    30952736: ('DE Sanctis V, Belgioia L, Cante D, et al. Anticancer Res 2019;39(4):1935-1942', 'Lactobacillus brevis CD2 for Prevention of Oral Mucositis in Patients With Head and Neck Tumors: A Multicentric Randomized Study.', 'DE Sanctis', 2019, '10.21873/anticanres.13303'),
    30965213: ('Ham JC, Driessen CM, Hendriks MP, et al. Eur J Cancer 2019;113:32-40', 'Prophylactic antibiotics reduce hospitalisations and cost in locally advanced head and neck cancer patients treated with chemoradiotherapy: A randomised phase 2 study.', 'Ham', 2019, '10.1016/j.ejca.2019.02.013'),
    30990550: ('Sio TT, Le-Rademacher JG, Leenstra JL, et al. JAMA 2019;321(15):1481-1490', 'Effect of Doxepin Mouthwash or Diphenhydramine-Lidocaine-Antacid Mouthwash vs Placebo on Radiotherapy-Related Oral Mucositis Pain: The Alliance A221304 Randomized Clinical Trial.', 'Sio', 2019, '10.1001/jama.2019.3504'),
    31112879: ('De Sanctis V, Merlotti A, De Felice F, et al. Crit Rev Oncol Hematol 2019;139:24-30', 'Intensity modulated radiation therapy and oral mucosa sparing in Head and neck cancer patients: A systematic review on behalf of Italian Association of Radiation Oncology - Head and neck working group.', 'De Sanctis', 2019, '10.1016/j.critrevonc.2019.04.022'),
    31118057: ('Legouté F, Bensadoun RJ, Seegers V, et al. Radiat Oncol 2019;14(1):83', 'Low-level laser therapy in treatment of chemoradiotherapy-induced mucositis in head and neck cancer: results of a randomised, triple blind, multicentre phase III trial.', 'Legouté', 2019, '10.1186/s13014-019-1292-2'),
    31146741: ('Chou HL, Shueng PW, Liao LJ, et al. Radiat Oncol 2019;14(1):90', 'Prophylactic NS-21 maintains the skin moisture but does not reduce the severity of radiation dermatitis in patients with head and neck cancer: a randomized control trial.', 'Chou', 2019, '10.1186/s13014-019-1302-4'),
    31431372: ('Rades D, Narvaez CA, Splettstößer L, et al. Radiother Oncol 2019;139:79-82', 'A randomized trial (RAREST-01) comparing Mepitel® Film and standard care for prevention of radiation dermatitis in patients irradiated for locally advanced squamous cell carcinoma of the head-and-neck (SCCHN).', 'Rades', 2019, '10.1016/j.radonc.2019.07.023'),
    31445838: ('Chan RJ, Blades R, Jones L, et al. Radiother Oncol 2019;139:72-78', 'A single-blind, randomised controlled trial of StrataXRT® - A silicone-based film-forming gel dressing for prophylaxis and management of radiation dermatitis in patients with head and neck cancer.', 'Chan', 2019, '10.1016/j.radonc.2019.07.014'),
    31502227: ('Genot-Klastersky MT, Paesmans M, Ameye L, et al. Support Care Cancer 2020;28(7):3015-3022', 'Retrospective evaluation of the safety of low-level laser therapy/photobiomodulation in patients with head/neck cancer.', 'Genot-Klastersky', 2020, '10.1007/s00520-019-05041-3'),
    31618127: ('Anderson CM, Lee CM, Saunders DP, et al. J Clin Oncol 2019;37(34):3256-3265', 'Phase IIb, Randomized, Double-Blind Trial of GC4419 Versus Placebo to Reduce Severe Oral Mucositis Due to Concurrent Radiotherapy and Cisplatin For Head and Neck Cancer.', 'Anderson', 2019, '10.1200/JCO.19.01507'),
    31669562: ('Giralt J, Tao Y, Kortmann RD, et al. Int J Radiat Oncol Biol Phys 2020;106(2):320-328', 'Randomized Phase 2 Trial of a Novel Clonidine Mucoadhesive Buccal Tablet for the Amelioration of Oral Mucositis in Patients Treated With Concomitant Chemoradiation Therapy for Head and Neck Cancer.', 'Giralt', 2020, '10.1016/j.ijrobp.2019.10.023'),
    31682308: ('Bonomo P, Talamonti C, Desideri I, et al. Head Neck 2020;42(2):244-253', 'Analysis of skin dose distribution for the prediction of severe radiation dermatitis in head and neck squamous cell carcinoma patients treated with concurrent chemo-radiotherapy.', 'Bonomo', 2020, '10.1002/hed.25997'),
    31748905: ('Sayed R, El Wakeel L, Saad AS, et al. Med Oncol 2019;37(1):8', 'Pentoxifylline and vitamin E reduce the severity of radiotherapy-induced oral mucositis and dysphagia in head and neck cancer patients: a randomized, controlled study.', 'Sayed', 2019, '10.1007/s12032-019-1334-5'),
    31869451: ('Hermann GM, Iovoli AJ, Platek AJ, et al. Cancer 2020;126(7):1480-1491', 'A single-institution, randomized, pilot study evaluating the efficacy of gabapentin and methadone for patients undergoing chemoradiation for head and neck squamous cell cancer.', 'Hermann', 2020, '10.1002/cncr.32676'),
    31876704: ('Liao Y, Feng G, Dai T, et al. Medicine 2019;98(52):e18230', 'Randomized, self-controlled, prospective assessment of the efficacy of mometasone furoate local application in reducing acute radiation dermatitis in patients with head and neck squamous cell carcinomas.', 'Liao', 2019, '10.1097/MD.0000000000018230'),
    32363198: ('Shuai T, Tian X, Xu LL, et al. Front Nutr 2020;7:49', 'Oral Glutamine May Have No Clinical Benefits to Prevent Radiation-Induced Oral Mucositis in Adult Patients With Head and Neck Cancer: A Meta-Analysis of Randomized Controlled Trials.', 'Shuai', 2020, '10.3389/fnut.2020.00049'),
    32388411: ('Zhang X, Sun D, Qin N, et al. Oral Oncol 2020;107:104751', 'Comparative prevention potential of 10 mouthwashes on intolerable oral mucositis in cancer patients: A Bayesian network analysis.', 'Zhang', 2020, '10.1016/j.oraloncology.2020.104751'),
    32515617: ('Zhang L, Tang G, Wei Z. Nutr Cancer 2021;73(5):740-749', 'Prophylactic and Therapeutic Effects of Curcumin on Treatment-Induced Oral Mucositis in Patients with Head and Neck Cancer: A Meta-Analysis of Randomized Controlled Trials.', 'Zhang', 2021, '10.1080/01635581.2020.1776884'),
    32583188: ('Fischlechner R, Kofler B, Schartinger VH, et al. Lasers Med Sci 2021;36(3):599-604', 'Does low-level laser therapy affect the survival of patients with head and neck cancer?', 'Fischlechner', 2021, '10.1007/s10103-020-03073-4'),
    32692203: ('Tian X, Xu L, Liu X, et al. Ann Palliat Med 2020;9(4):1431-1441', 'Impact of honey on radiotherapy-induced oral mucositis in patients with head and neck cancer: a systematic review and meta-analysis.', 'Tian', 2020, '10.21037/apm-20-44'),
    32719253: ('Doppalapudi R, Vundavalli S, Prabhat MP. J Cancer Res Ther 2020;16(3):470-477', 'Effect of probiotic bacteria on oral Candida in head- and neck-radiotherapy patients: A randomized clinical trial.', 'Doppalapudi', 2020, '10.4103/jcrt.JCRT_334_18'),
    32770612: ('Smith DK, Cmelak A, Niermann K, et al. Head Neck 2020;42(12):3497-3505', 'Preventive use of gabapentin to decrease pain and systemic symptoms in patients with head and neck cancer undergoing chemoradiation.', 'Smith', 2020, '10.1002/hed.26407'),
    32786044: ('Elad S, Cheng KKF, Lalla RV, et al. Cancer 2020;126(19):4423-4431', 'MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy.', 'Elad', 2020, '10.1002/cncr.33100'),
    32791985: ('Ingargiola R, De Santis MC, Iacovelli NA, et al. Radiat Oncol 2020;15(1):193', 'A monocentric, open-label randomized standard-of-care controlled study of XONRID®, a medical device for the prevention and treatment of radiation-induced dermatitis in breast and head and neck cancer patients.', 'Ingargiola', 2020, '10.1186/s13014-020-01633-0'),
    32853709: ('Menon A, Prem SS, Kumari R. Int J Radiat Oncol Biol Phys 2021;109(1):151-160', 'Topical Betamethasone Valerate As a Prophylactic Agent to Prevent Acute Radiation Dermatitis in Head and Neck Malignancies: A Randomized, Open-Label, Phase 3 Trial.', 'Menon', 2021, '10.1016/j.ijrobp.2020.08.040'),
    32936874: ('Boisselier P, Kaminsky MC, Thézenas S, et al. Am J Clin Nutr 2020;112(6):1523-1531', 'A double-blind phase III trial of immunomodulating nutritional formula during adjuvant chemoradiotherapy in head and neck cancer patients: IMPATOX.', 'Boisselier', 2020, '10.1093/ajcn/nqaa227'),
    32970162: ('Ebert N, Kensche A, Löck S, et al. Strahlenther Onkol 2021;197(1):63-73', 'Results of a randomized controlled phase III trial: efficacy of polyphenol-containing cystus® tea mouthwash solution for the reduction of mucositis in head and neck cancer patients undergoing external beam radiotherapy.', 'Ebert', 2021, '10.1007/s00066-020-01684-y'),
    33063779: ('Gosselin T, Ginex PK, Backler C, et al. Oncol Nurs Forum 2020;47(6):654-670', 'ONS Guidelines™ for Cancer Treatment-Related Radiodermatitis.', 'Gosselin', 2020, '10.1188/20.ONF.654-670'),
    33107198: ('Bensadoun RJ, Epstein JB, Nair RG, et al. Cancer Med 2020;9(22):8279-8300', 'Safety and efficacy of photobiomodulation therapy in oncology: A systematic review.', 'Bensadoun', 2020, '10.1002/cam4.3582'),
    33516927: ('Nagaoka H, Momo K, Hamano J, et al. J Pain Symptom Manage 2021;62(3):537-544', 'Effects of an Indomethacin Oral Spray on Pain Due to Oral Mucositis in Cancer Patients Treated With Radiotherapy and Chemotherapy: A Double-Blind, Randomized, Placebo-Controlled Trial (JORTC-PAL04).', 'Nagaoka', 2021, '10.1016/j.jpainsymman.2021.01.123'),
    33711412: ('Robijns J, Lodewijckx J, Claes S, et al. Radiother Oncol 2021;158:268-275', 'Photobiomodulation therapy for the prevention of acute radiation dermatitis in head and neck cancer patients (DERMISHEAD trial).', 'Robijns', 2021, '10.1016/j.radonc.2021.03.002'),
    33738704: ('Lozano A, Marruecos J, Rubió J, et al. Clin Transl Oncol 2021;23(9):1801-1810', 'Randomized placebo-controlled phase II trial of high-dose melatonin mucoadhesive oral gel for the prevention and treatment of oral mucositis in patients with head and neck cancer undergoing radiation therapy concurrent with systemic treatment.', 'Lozano', 2021, '10.1007/s12094-021-02586-w'),
    33841399: ('Xia C, Jiang C, Li W, et al. Front Immunol 2021;12:618150', 'A Phase II Randomized Clinical Trial and Mechanistic Studies Using Improved Probiotics to Prevent Oral Mucositis Induced by Concurrent Radiotherapy and Chemotherapy in Nasopharyngeal Carcinoma.', 'Xia', 2021, '10.3389/fimmu.2021.618150'),
    33872641: ('Sharabiani M, Clementel E, Andratschke N, et al. Radiother Oncol 2021;161:35-39', 'Independent external validation using the EORTC HNCG-ROG 1219 DAHANCA trial data of NTCP models for acute oral mucositis.', 'Sharabiani', 2021, '10.1016/j.radonc.2021.04.006'),
    33879318: ('Brandão TB, da Graça Pinto H, Vechiato Filho AJ, et al. J Prosthet Dent 2022;128(6):1380-1386', 'Are intraoral stents effective in reducing oral toxicities caused by radiotherapy? A systematic review and meta-analysis.', 'Brandão', 2022, '10.1016/j.prosdent.2021.03.009'),
    33900311: ('An W, Li S, Qin L. Food Funct 2021;12(8):3352-3365', 'Role of honey in preventing radiation-induced oral mucositis: a meta-analysis of randomized controlled trials.', 'An', 2021, '10.1039/d0fo02808h'),
    34102298: ('Yokota T, Zenda S, Ota I, et al. Int J Radiat Oncol Biol Phys 2021;111(3):794-803', 'Phase 3 Randomized Trial of Topical Steroid Versus Placebo for Prevention of Radiation Dermatitis in Patients With Head and Neck Cancer Receiving Chemoradiation.', 'Yokota', 2021, '10.1016/j.ijrobp.2021.05.133'),
    34240498: ('Alsubaie HM, Alsini AY, Alsubaie KM, et al. Head Neck 2021;43(10):3199-3213', 'Glutamine for prevention and alleviation of radiation-induced oral mucositis in patients with head and neck squamous cell cancer: Systematic review and meta-analysis of controlled trials.', 'Alsubaie', 2021, '10.1002/hed.26798'),
    34708311: ('Kauark-Fontes E, Migliorati CA, Epstein JB, et al. Support Care Cancer 2022;30(3):2225-2236', 'Extraoral photobiomodulation for prevention of oral and oropharyngeal mucositis in head and neck cancer patients: interim analysis of a randomized, double-blind, clinical trial.', 'Kauark-Fontes', 2022, '10.1007/s00520-021-06625-8'),
    34910297: ('Liang L, Liu Z, Zhu H, et al. Cancer 2022;128(7):1467-1474', 'Efficacy and safety of thalidomide in preventing oral mucositis in patients with nasopharyngeal carcinoma undergoing concurrent chemoradiotherapy: A multicenter, open-label, randomized controlled trial.', 'Liang', 2022, '10.1002/cncr.34074'),
    35039301: ('Soutome S, Otsuru M, Murata M, et al. BMJ Open 2022;12(1):e056781', 'Preventive effects of betamethasone valerate ointment for radiation-induced severe oral mucositis in patients with oral or oropharyngeal cancer: protocol for a multicentre, phase II, randomised controlled trial (Bet-ROM study).', 'Soutome', 2022, '10.1136/bmjopen-2021-056781'),
    35039627: ('Schack LMH, Naderi E, Fachal L, et al. Br J Cancer 2022;126(7):1082-1090', 'A genome-wide association study of radiotherapy induced toxicity in head and neck cancer patients identifies a susceptibility locus associated with mucositis.', 'Schack', 2022, '10.1038/s41416-021-01670-w'),
    35101586: ('Coutsouvelis J, Corallo C, Spencer A, et al. Crit Rev Oncol Hematol 2022;172:103606', 'A meta-analysis of palifermin efficacy for the management of oral mucositis in patients with solid tumours and haematological malignancy.', 'Coutsouvelis', 2022, '10.1016/j.critrevonc.2022.103606'),
    35478163: ('Kao YS, Ma KS, Wu MY, et al. In Vivo 2022;36(3):1453-1460', 'Topical Prevention of Radiation Dermatitis in Head and Neck Cancer Patients: A Network Meta-analysis.', 'Kao', 2022, '10.21873/invivo.12851'),
    35715518: ('Soutome S, Otsuru M, Kawashita Y, et al. Sci Rep 2022;12(1):10188', 'A preliminary study of suppression of candida infection by miconazole mucoadhesive tablets in oral or oropharyngeal cancer patients undergoing radiotherapy.', 'Soutome', 2022, '10.1038/s41598-022-14269-9'),
    35724774: ('Anderson CM, Lee CM, Saunders D, et al. Int J Radiat Oncol Biol Phys 2022;114(3):416-421', 'Two-Year Tumor Outcomes of a Phase 2B, Randomized, Double-Blind Trial of Avasopasem Manganese (GC4419) Versus Placebo to Reduce Severe Oral Mucositis Owing to Concurrent Radiation Therapy and Cisplatin for Head and Neck Cancer.', 'Anderson', 2022, '10.1016/j.ijrobp.2022.06.063'),
    35767935: ('Tungkasamit T, Chakrabandhu S, Samakgarn V, et al. Eur J Oncol Nurs 2022;59:102164', 'Reduction in severity of radiation-induced dermatitis in head and neck cancer patients treated with topical aloe vera gel: A randomized multicenter double-blind placebo-controlled trial.', 'Tungkasamit', 2022, '10.1016/j.ejon.2022.102164'),
    36110957: ('Robijns J, Nair RG, Lodewijckx J, et al. Front Oncol 2022;12:927685', 'Photobiomodulation therapy in management of cancer therapy-induced side effects: WALT position paper 2022.', 'Robijns', 2022, '10.3389/fonc.2022.927685'),
    36546704: ('Bansal A, Bedi N, Kaur R, et al. Jpn J Clin Oncol 2023;53(4):313-320', 'Correlation of oral mucosa dose and volume parameters with Grade 3 mucositis, in patients treated with volumetric modulated arc radiotherapy for oropharyngeal cancer?', 'Bansal', 2023, '10.1093/jjco/hyac194'),
    36646388: ('Bonomi M, Blakaj DM, Kabarriti R, et al. Int J Radiat Oncol Biol Phys 2023;116(3):551-559', 'PREVLAR: Phase 2a Randomized Trial to Assess the Safety and Efficacy of RRx-001 in the Attenuation of Oral Mucositis in Patients Receiving Head and Neck Chemoradiotherapy.', 'Bonomi', 2023, '10.1016/j.ijrobp.2022.12.031'),
    36736633: ('Ma SJ, Iovoli AJ, Wang K, et al. Int J Radiat Oncol Biol Phys 2023;116(4):797-806', 'Efficacy of Prophylactic High-Dose Gabapentin and Venlafaxine on Reducing Oral Mucositis Pain Among Patients Treated With Chemoradiation for Head and Neck Cancer: A Single-Institution, Phase 2, Randomized Clinical Trial.', 'Ma', 2023, '10.1016/j.ijrobp.2023.01.047'),
    36890527: ('de Vasconcellos Ferreira PM, Gomes MCMF, Almeida ACSM, et al. Head Face Med 2023;19(1):7', 'Evaluation of oral mucositis, candidiasis, and quality of life in patients with head and neck cancer treated with a hypofractionated or conventional radiotherapy protocol: a longitudinal, prospective, observational study.', 'de Vasconcellos Ferreira', 2023, '10.1186/s13005-023-00356-3'),
    36947237: ('Ameri A, Heydarirad G, Choopani R, et al. J Cancer Res Clin Oncol 2023;149(10):7427-7439', 'Sumac-rose water mouthwash versus benzydamine to prevent radiation-induced oral mucositis in head and neck cancers: a phase II randomized trial.', 'Ameri', 2023, '10.1007/s00432-023-04687-1'),
    36990615: ('Behroozian T, Bonomo P, Patel P, et al. Lancet Oncol 2023;24(4):e172-e185', 'Multinational Association of Supportive Care in Cancer (MASCC) clinical practice guidelines for the prevention and management of acute radiation dermatitis: international Delphi consensus-based recommendations.', 'Behroozian', 2023, '10.1016/S1470-2045(23)00067-0'),
    37140904: ('Kost Y, Deutsch A, Mieczkowska K, et al. JAMA Oncol 2023;9(7):940-945', 'Bacterial Decolonization for Prevention of Radiation Dermatitis: A Randomized Clinical Trial.', 'Kost', 2023, '10.1001/jamaoncol.2023.0444'),
    37181415: ('Behroozian T, Goldshtein D, Ryan Wolf J, et al. EClinicalMedicine 2023;58:101886', 'MASCC clinical practice guidelines for the prevention and management of acute radiation dermatitis: part 1) systematic review.', 'Behroozian', 2023, '10.1016/j.eclinm.2023.101886'),
    37199283: ('Ramírez-Carmona W, Fernandes GLP, Díaz-Fabregat B, et al. APMIS 2023;131(11):668-684', 'Effectiveness of fluconazole as antifungal prophylaxis in cancer patients undergoing chemotherapy, radiotherapy, or immunotherapy: systematic review and meta-analysis.', 'Ramírez-Carmona', 2023, '10.1111/apm.13324'),
    37280403: ('Tam S, Zhou G, Trombetta M, et al. Support Care Cancer 2023;31(7):382', 'Topical corticosteroids for the prevention of severe radiation dermatitis: a systematic review and meta-analysis.', 'Tam', 2023, '10.1007/s00520-023-07820-5'),
    37458879: ('Jayapriya T, Keluskar V, Lagali-Jirge V, et al. Support Care Cancer 2023;31(8):470', 'Efficacy of bioadhesives in the management of oral mucositis in patients undergoing radio-chemotherapy for treatment of head and neck cancer-a systematic review and meta-analysis.', 'Jayapriya', 2023, '10.1007/s00520-023-07920-2'),
    37537945: ('Lv J, Liao S, Li B, et al. Cancer Med 2023;12(15):16032-16040', 'Scheduling radiotherapy for patients with nasopharyngeal carcinoma in the corresponding time window can reduce radiation-induced oral mucositis: A randomized, prospective study.', 'Lv', 2023, '10.1002/cam4.6252'),
    37594538: ('Lee SF, Wong HCY, Chan AW, et al. Support Care Cancer 2023;31(9):527', 'Mepitel Film for the prevention of acute radiation dermatitis in head and neck cancer: a systematic review and meta-analysis of randomized controlled trials.', 'Lee', 2023, '10.1007/s00520-023-07988-w'),
    37731218: ('Li H, Ke J, Wang X, et al. Oral Dis 2024;30(5):3117-3125', 'Randomised controlled trial of Jiandu granule in preventing chemoradiotherapy-induced oral mucositis.', 'Li', 2024, '10.1111/odi.14745'),
    37819659: ('Iovoli AJ, Turecki L, Qiu ML, et al. JAMA Netw Open 2023;6(10):e2337265', 'Severe Oral Mucositis After Intensity-Modulated Radiation Therapy for Head and Neck Cancer.', 'Iovoli', 2023, '10.1001/jamanetworkopen.2023.37265'),
    37836400: ('Tsujimoto T, Wasa M, Inohara H, et al. Nutrients 2023;15(19):4117', 'L-Glutamine and Survival of Patients with Locally Advanced Head and Neck Cancer Receiving Chemoradiotherapy.', 'Tsujimoto', 2023, '10.3390/nu15194117'),
    38265122: ('Shen B, Zhou Y, Wu D, et al. Head Neck 2024;46(4):936-950', 'Efficacy of photobiomodulation therapy in the management of oral mucositis in patients with head and neck cancer: A systematic review and meta-analysis of randomized controlled trials.', 'Shen', 2024, '10.1002/hed.27655'),
    38678547: ('Liang L, Sonis ST. Drug Dev Res 2024;85(3):e22188', 'Comparisons of successful and failed Phase III trials of drugs and biologicals tested for mitigation of oral mucositis in patients being treated with radiotherapy with or without concomitant chemotherapy for cancers of the head and neck.', 'Liang', 2024, '10.1002/ddr.22188'),
    38729039: ('Invernizzi C, Da Silva Ribeiro Mota A, Barbe C, et al. Oral Oncol 2024;153:106833', 'Prospective comparison of acute severe toxicities between smokers and non-smokers during radiotherapy for head and neck cancers.', 'Invernizzi', 2024, '10.1016/j.oraloncology.2024.106833'),
    38824583: ('Elsaadany B, Anayb SM, Mashhour K, et al. BMC Oral Health 2024;24(1):645', 'Rebamipide gargle and benzydamine gargle in prevention and management of chemo-radiotherapy and radiotherapy-induced oral mucositis in head and neck cancer patients (randomized clinical trial).', 'Elsaadany', 2024, '10.1186/s12903-024-04379-3'),
    38933098: ('Abdalla-Aslan R, Bonomo P, Keefe D, et al. EClinicalMedicine 2024;73:102675', 'Guidance on mucositis assessment from the MASCC Mucositis Study Group and ISOO: an international Delphi study.', 'Abdalla-Aslan', 2024, '10.1016/j.eclinm.2024.102675'),
    38971507: ('Lin P, Zhuang J, Lai J, et al. Microb Pathog 2024;193:106785', 'Efficacy of probiotics in the treatment of oral mucositis in head and neck cancer patients: A systematic review and meta-analysis.', 'Lin', 2024, '10.1016/j.micpath.2024.106785'),
    39032836: ('Menêses AG, Ferreira EB, Vieira LAC, et al. Radiother Oncol 2024;199:110440', 'Comparison of liposomal gel with and without addition of chamomile for prevention of radiation dermatitis in head and neck cancer patients: A randomized controlled trial.', 'Menêses', 2024, '10.1016/j.radonc.2024.110440'),
    39277564: ('Li E, Zeng J, Hong F, et al. Clin Transl Oncol 2025;27(4):1767-1778', 'The prevalence of oral mucositis after radiotherapy in patients with Head and Neck Cancer and its associated factors: a meta-analysis.', 'Li', 2025, '10.1007/s12094-024-03706-y'),
    39343876: ('Yang B, Li W, Shi J. BMC Oral Health 2024;24(1):1159', 'Preventive effect of probiotics on oral mucositis induced by anticancer therapy: a systematic review and meta-analysis of randomized controlled trials.', 'Yang', 2024, '10.1186/s12903-024-04955-7'),
    39426526: ('Lin YT, Tung KM, Chiou JF, et al. Radiother Oncol 2025;202:110589', 'Effects of photobiomodulation therapy for acute radiation dermatitis in patients with cancer: A systematic review and meta-analysis of real-world evidence.', 'Lin', 2025, '10.1016/j.radonc.2024.110589'),
    39651788: ('Ueangphairot W, Muangwong P, Suwannaphong P, et al. Head Neck 2025;47(4):1168-1175', 'Fluconazole for Preventing Radiation-Induced Oral Mucositis: A Randomized Controlled Trial.', 'Ueangphairot', 2025, '10.1002/hed.28020'),
    39678920: ('Anderson C, Salvaggio S, De Backer M, et al. Adv Radiat Oncol 2025;10(1):101674', 'Benefit of Avasopasem Manganese on Severe Oral Mucositis in Head and Neck Cancer in the ROMAN Trial: Unplanned Secondary Analysis.', 'Anderson', 2025, '10.1016/j.adro.2024.101674'),
    39909775: ('Cássia-Santos D, Santos CKC, Fernandes LT, et al. Int J Oral Maxillofac Surg 2025;54(7):590-597', 'Effectiveness of Aloe vera in the treatment of oral mucositis: a systematic review and meta-analysis of randomized controlled trials.', 'Cássia-Santos', 2025, '10.1016/j.ijom.2025.01.015'),
    39938471: ('Colevas AD, Cmelak AJ, Pfister DG, et al. J Natl Compr Canc Netw 2025;23(2):2-11', 'NCCN Guidelines® Insights: Head and Neck Cancers, Version 2.2025.', 'Colevas', 2025, '10.6004/jnccn.2025.0007'),
    40019561: ('Baig V, Hashmi SF, Altuhafy M, et al. Support Care Cancer 2025;33(3):236', 'Efficacy of prophylactic gabapentin in managing oral mucositis pain in patients undergoing non-surgical management of head and neck tumors.', 'Baig', 2025, '10.1007/s00520-025-09298-9'),
    40054624: ('Zayed S, Lang P, Read N, et al. Radiother Oncol 2025;206:110831', 'Opioid therapy vs. Multimodal analgesia in head and neck cancer (OPTIMAL-HN): Results of a randomized clinical trial.', 'Zayed', 2025, '10.1016/j.radonc.2025.110831'),
    40122906: ('Wang X, Wu H, Lei F, et al. Nat Commun 2025;16(1):2848', 'Ulinastatin in the treatment of radiotherapy-induced oral mucositis in locoregionally advanced nasopharyngeal carcinoma: a phase 3 randomized clinical trial.', 'Wang', 2025, '10.1038/s41467-025-57884-6'),
    40184883: ('Vianna Camolesi GC, Prado-Pena IB, Gómez-Caamaño A, et al. Oral Oncol 2025;164:107266', 'Photobiomodulation for the prevention of oral side effects secondary to head and neck cancer therapy: results of a randomised, single-blind clinical trial.', 'Vianna Camolesi', 2025, '10.1016/j.oraloncology.2025.107266'),
    40337200: ('Fan M, Feng M, Yuan S. Precis Radiat Oncol 2023;7(3):160-172', 'Chinese clinical practice guidelines for the prevention and treatment of radiation-induced dermatitis.', 'Fan', 2023, '10.1002/pro6.1208'),
    40611101: ('Zhang Z, Song J, Li L, et al. BMC Complement Med Ther 2025;25(1):227', 'The effect of different mouthwashes to prevent oral mucositis in patients with radiotherapy and chemotherapy: a network meta-analysis.', 'Zhang', 2025, '10.1186/s12906-025-04930-x'),
    40639401: ('Swarm RA, Youngwerth JM, Agne JL, et al. J Natl Compr Canc Netw 2025;23(7):e250032', 'Adult Cancer Pain, Version 2.2025, NCCN Clinical Practice Guidelines In Oncology.', 'Swarm', 2025, '10.6004/jnccn.2025.0032'),
    40651471: ('Zou SQ, Huang CL, Zhang JJ, et al. Med 2025;6(10):100770', 'Association of anti-PD-1 therapy with severe radiation-induced oral mucositis: A retrospective cohort study and validation in the CONTINUUM trial.', 'Zou', 2025, '10.1016/j.medj.2025.100770'),
    40664676: ('Xia J, Tao X, Hu Q, et al. Int J Oral Sci 2025;17(1):54', 'Expert consensus on the prevention and treatment of radiochemotherapy-induced oral mucositis.', 'Xia', 2025, '10.1038/s41368-025-00382-8'),
    40697962: ('Zuo X, Xu Y, Li S, et al. EClinicalMedicine 2025;86:103345', 'Efficacy and safety of transcutaneous auricular vagus nerve stimulation plus pregabalin for radiotherapy-related neuropathic pain in patients with head and neck cancer (RELAX): a phase 2 randomised trial.', 'Zuo', 2025, '10.1016/j.eclinm.2025.103345'),
    40773220: ('Liao Z, Xiong X, Zhao L, et al. JAMA Oncol 2025;11(10):1141-1149', 'Bacterial Decolonization With Mupirocin Ointment for Acute Radiation Oral Mucositis Prevention: A Phase 3 Randomized Clinical Trial.', 'Liao', 2025, '10.1001/jamaoncol.2025.2361'),
    40840174: ('Schröter P, Christ LV, Dvornikovich K, et al. Oral Oncol 2025;169:107604', 'Randomized controlled trial of semi-individualized 3D-printed tissue retraction devices vs. standard shielding splints in head and neck cancer treated with intensity-modulated and particle radiotherapy (GUARD).', 'Schröter', 2025, '10.1016/j.oraloncology.2025.107604'),
    40887814: ('Goh CE, Williams R, Gupta N, et al. Oral Dis 2026;32(2):480-491', 'Effect of Limosilactobacillus reuteri Probiotic on Oral Mucositis in Patients Undergoing Head and Neck Radiation: A Randomised Trial.', 'Goh', 2026, '10.1111/odi.70083'),
    40928526: ('Klein IP, Pinto MBR, Só BB, et al. Support Care Cancer 2025;33(10):842', 'Intraoral vs. extraoral photobiomodulation therapy for oral mucositis in head and neck cancer patients: a multicenter, randomized, single-blind clinical trial.', 'Klein', 2025, '10.1007/s00520-025-09877-w'),
    40987848: ('Ji L, Han L, Sharma A. Support Care Cancer 2025;33(10):873', 'Efficacy of acupuncture in managing radiotherapy/chemotherapy-induced oral mucositis: a systematic review and meta-analysis.', 'Ji', 2025, '10.1007/s00520-025-09931-7'),
    41057084: ('van den Bosch S, Cox MC, Doornaert PAH, et al. Radiother Oncol 2025;213:111196', 'Dose de-escalation of elective neck irradiation in head and neck cancer: A secondary analysis of acute toxicity findings from the randomized controlled UPGRADE-RT trial.', 'van den Bosch', 2025, '10.1016/j.radonc.2025.111196'),
    41127563: ('Anderson C, Lee CM, Kelley JR, et al. EClinicalMedicine 2025;89:103539', 'Avasopasem manganese treatment for severe oral mucositis from chemoradiotherapy for locally advanced head and neck cancer: phase 3 randomized controlled trial (ROMAN).', 'Anderson', 2025, '10.1016/j.eclinm.2025.103539'),
    41286948: ('Zhang S, Liu H, Wei J, et al. BMC Oral Health 2025;26(1):110', 'Prediction models of severe radiation-induced oral mucositis: a systematic review and meta-analysis.', 'Zhang', 2025, '10.1186/s12903-025-07369-1'),
    41331135: ('Lee SF, Aquilano M, Wong HCY, et al. Support Care Cancer 2025;33(12):1163', 'MASCC oncodermatology clinical practice statement: prevention and management of acute radiation dermatitis with Mepitel Film and Hydrofilm.', 'Lee', 2025, '10.1007/s00520-025-10218-0'),
    41333216: ('Lozano-Borbalas A, Jordi-Ollero O, Marruecos J, et al. Front Oncol 2025;15:1679589', 'Impact of clinical and dosimetric factors on severe oral mucositis in head and neck cancer: insights from a phase II clinical trial.', 'Lozano-Borbalas', 2025, '10.3389/fonc.2025.1679589'),
    41419646: ('Costa GAJ, Ribeiro RS, de Araújo CL, et al. Support Care Cancer 2025;34(1):49', 'Cetuximab increases the risk of oral mucositis in radiotherapy-treated head and neck cancer compared to cisplatin: a systematic review of randomized controlled clinical trials.', 'Costa', 2025, '10.1007/s00520-025-10236-y'),
    41497518: ('Wei J, Zhao Q, Chang S, et al. EClinicalMedicine 2025;90:103631', 'A barrier-forming gel for oral mucositis in head and neck cancers patients undergoing radiotherapy: randomized, controlled, multicenter trial.', 'Wei', 2025, '10.1016/j.eclinm.2025.103631'),
    41731134: ('Alicea DS, Hans M, Islam Z, et al. Support Care Cancer 2026;34(3):234', 'Systematic review of prophylactic antibacterial agents for radiation-induced oral mucositis in head and neck cancer.', 'Alicea', 2026, '10.1007/s00520-026-10439-x'),
    41804854: ('Rizkalla BA, Kelany MR, Sabri NA, et al. Br J Clin Pharmacol 2026;92(7):2294-2304', 'Alpha-lipoic acid as a preventive measure in radiation-induced oral mucositis in head and neck cancer patients: A randomized controlled study.', 'Rizkalla', 2026, '10.1002/bcp.70497'),
    41804916: ('Berkovitz S, Collaço N, Dolakova K, et al. J Integr Complement Med 2026;32(8):636-646', 'A Systematic Review of Turmeric/Curcumin for Prevention and Treatment of Oral Mucositis Due to Radiotherapy and/or Chemotherapy for Head and Neck Cancer.', 'Berkovitz', 2026, '10.1177/27683605261426992'),
    41812712: ('Upalananda K, Prasartseree T, Promsen R, et al. J Pain Symptom Manage 2026;72(1):42-51', '2% Lidocaine Spray vs. 2% Lidocaine Viscous for Head and Neck Cancer with Chemoradiation Mucositis.', 'Upalananda', 2026, '10.1016/j.jpainsymman.2026.03.003'),
    41841486: ('Giraud N, Delhiat AC, Lafitte A, et al. Photobiomodul Photomed Laser Surg 2026;44(5):336-343', 'Reduced Morphine Consumption with Photobiomodulation in Head and Neck Cancer: A Matched Cohort of 280 Cases.', 'Giraud', 2026, '10.1177/25785478261432857'),
    41861269: ('Liu Z, Liu X, Li Z, et al. J Clin Oncol 2026;44(13):1206-1215', 'Fullerene for Reducing Acute Radiation Dermatitis in Patients Undergoing Radiotherapy for Head and Neck Cancer: A Phase II, Double-Blind, Randomized Controlled Trial.', 'Liu', 2026, '10.1200/JCO-25-02264'),
    41864516: ('Ameri A, Lesan M, Vafaei V, et al. Radiother Oncol 2026;219:111495', 'Therapeutic effect of Photobiomodulation therapy on radiation-induced oral mucositis in head and neck Cancer: A prospective double-blind, self-controlled clinical trial.', 'Ameri', 2026, '10.1016/j.radonc.2026.111495'),
    41872524: ('Wang J, Hu J, Luo Y, et al. Support Care Cancer 2026;34(4):358', 'Time-dependent efficacy of zinc supplements in preventing oral mucositis after chemoradiotherapy: a meta-analysis.', 'Wang', 2026, '10.1007/s00520-026-10572-7'),
    41880047: ('Pedroso MNM, Rech A, Casagrande N, et al. Support Care Cancer 2026;34(4):364', 'Effects of photobiomodulation on oral mucositis, oral pain, xerostomia, salivary flow rate, and quality of life in patients with head and neck cancer: a systematic review and meta-analysis.', 'Pedroso', 2026, '10.1007/s00520-026-10575-4'),
    41910280: ('Rondelli E, Romiti E, Gavlasova D, et al. J Cancer Res Ther 2026;22(1):13-19', 'Methylene blue in chemoradiotherapy-induced oral mucositis: Systematic review and meta-analysis.', 'Rondelli', 2026, '10.4103/jcrt.jcrt_2347_25'),
    41910295: ('Sojitra S, Soni TP, Patni N, et al. J Cancer Res Ther 2026;22(1):115-119', 'A randomized controlled trial of probiotics to reduce the severity of oral mucositis in patients with oropharyngeal carcinoma undergoing concurrent chemoradiotherapy.', 'Sojitra', 2026, '10.4103/jcrt.jcrt_1070_25'),
    41925779: ('Ahmadlo N, Dindar N, Mohammadianpanah M, et al. Support Care Cancer 2026;34(4):401', 'Preventive effects of dexamethasone oral solution on radiation-induced mucositis in patients with head and neck cancer: a randomized, triple-blind, parallel-group trial.', 'Ahmadlo', 2026, '10.1007/s00520-026-10603-3'),
    41946421: ('Cartechini G, Schnelzauer L, Cordoni FG, et al. Radiother Oncol 2026;219:111522', 'Proton-specific dose and radiation quality constraints to reduce acute oral mucositis in head and neck cancer patients.', 'Cartechini', 2026, '10.1016/j.radonc.2026.111522'),
    41966279: ('Ye W, Zhang M, Gong M, et al. Radiother Oncol 2026;219:111527', 'Effects of rhuGM-CSF on prevention and treatment of oral mucositis in patients receiving radiotherapy for head and neck cancer: A randomized controlled trial.', 'Ye', 2026, '10.1016/j.radonc.2026.111527'),
    42072482: ('Głuszak P, Woźna J, Bałoniak A, et al. Biomedicines 2026;14(4):942', 'Topical Glucocorticosteroids for Proactive Therapy of Acute Radiation-Induced Skin Injury in Head and Neck Cancer: A Systematic Review and Meta-Analysis with Trial Sequential Analysis.', 'Głuszak', 2026, '10.3390/biomedicines14040942'),
    42235619: ('Maham M, Amini K, Goodarzi AM, et al. J Pain Symptom Manage 2026;72(3):304-312', 'Efficacy of Esomeprazole Cream in Preventing Radiation-Induced Dermatitis in Cancer Patients.', 'Maham', 2026, '10.1016/j.jpainsymman.2026.05.015'),
    42346271: ('Tsao CS, Wang KY, Liao CY. Curr Oncol 2026;33(6):371', 'The Route of Administration Determines the Efficacy of Zinc in Preventing Radiation-Induced Oral Mucositis: A Systematic Review and Meta-Analysis.', 'Tsao', 2026, '10.3390/curroncol33060371'),
    42347702: ('Hassanein FEA, Ahmed DE, Elkot S, et al. J Oral Rehabil 2026;53(10):1901-1912', 'Nutritional Amino Acid Supplementation Reduces Severity and Enhances Recovery of Radiation-Induced Oral Mucositis: A Triple-Blind Randomized Clinical Trial.', 'Hassanein', 2026, '10.1111/joor.70246'),
    42360517: ('Hu K, Shah P, Nguyen MC, et al. Support Care Cancer 2026;34(7):696', 'Randomized, double-blind, sham-controlled trial of an intraoral photobiomodulation device for oral mucositis and associated complications due to radiotherapy for head and neck cancer.', 'Hu', 2026, '10.1007/s00520-026-10904-7'),
    42445442: ('Lou S, Li X, Shi L. Transl Cancer Res 2026;15(6):462', 'Effects of different drugs on radiation-induced oral mucositis in patients with head and neck tumors: a systematic review and a network meta-analysis.', 'Lou', 2026, '10.21037/tcr-2026-0538'),
    42531970: ('Tang J, Xu R, Ji W, et al. Int Dent J 2026;76(5):109788', 'Risk Factors for Radiation-Induced Oral Mucositis in Patients With Head and Neck Cancer Undergoing Intensity-Modulated Radiotherapy.', 'Tang', 2026, '10.1016/j.identj.2026.109788'),
    42546465: ('Alnaeem MM, Darwish SK, Abu Sabra MA. J Craniomaxillofac Surg 2026;54(10):109838', 'A systematic review and meta-analysis of radiation-induced oral complications in head and neck cancer: Prevalence and clinical outcomes.', 'Alnaeem', 2026, '10.1016/j.jcms.2026.109838'),
    42628808: ('Li Z, Pei Y, Zhang Z, et al. Int J Radiat Oncol Biol Phys 2026:S0360-3016(26)04212-4', 'Effect of Lithium Mouthwash on Oral Mucositis and Taste Dysfunction in Head and Neck Radiation Therapy: The Phase 1/2 Clinical Trial.', 'Li', 2026, '10.1016/j.ijrobp.2026.08.030'),
    42690689: ('Dee EC, Kalman NS, Ma DJ, et al. J Natl Cancer Inst 2026:djag257', 'A phase II randomized study of proton therapy vs intensity-modulated radiation therapy in patients with unilateral head and neck cancer.', 'Dee', 2026, '10.1093/jnci/djag257'),
    42821288: ('Desai O, Kotler A, Virk J, et al. JAMA Otolaryngol Head Neck Surg 2026;152(11):1056-1064', 'Long-Term Opioid Use Following Radiation or Chemoradiation for Head and Neck Cancer.', 'Desai', 2026, '10.1001/jamaoto.2026.2536'),
    42831962: ('Tse SSW, Kagan S, Zhang B, et al. Support Care Cancer 2026;34(10):1057', 'MASCC oncodermatology clinical practice statement: prevention of acute radiation dermatitis using barrier-forming topical agents.', 'Tse', 2026, '10.1007/s00520-026-11244-2'),
    42899266: ('Saha D, Mubin N, Adhikary T, et al. Cureus 2026;18(9):e116545', 'Povidone-Iodine Versus Homemade Salt/Soda Mouthwash for the Prophylaxis of Radiation-Induced Oral Mucositis in Head and Neck Cancer: A Quasi-experimental Study.', 'Saha', 2026, '10.7759/cureus.116545'),
    42957718: ('Gao K, Li YT, Pei YY, et al. Nat Commun 2026;17(1):11226', 'Limosilactobacillus reuteri for oral mucositis in patients undergoing radiotherapy for malignant head and neck tumors: a randomized controlled trial.', 'Gao', 2026, '10.1038/s41467-026-78088-6'),
    43018988: ('Su L, Bai ZG, Liu RQ, et al. JAMA Oncol 2026:e264535', 'Early vs Routine Oral Nutritional Supplementation During Concurrent Chemoradiotherapy for Nasopharyngeal Carcinoma: A Randomized Clinical Trial.', 'Su', 2026, '10.1001/jamaoncol.2026.4535'),
    43044774: ('Salans M, Yom SS, Dufault SM, et al. Int J Radiat Oncol Biol Phys 2026:S0360-3016(26)04453-6', 'A Phase I/II Trial of the Metalloporphyrin Radioprotectant BMX-001 in Patients With Newly Diagnosed Head and Neck Cancer Receiving Concurrent Radiation Therapy and Cisplatin.', 'Salans', 2026, '10.1016/j.ijrobp.2026.11.001'),
    43123539: ('Min Y, Ye M, Gao K, et al. Int J Radiat Oncol Biol Phys 2026:S0360-3016(26)04402-0', 'Dentist-Led Systematic Oral Education Programs for Preventing Oral Mucositis in Patients With Head and Neck Cancer Receiving Radiation Therapy: A Randomized Clinical Trial.', 'Min', 2026, '10.1016/j.ijrobp.2026.10.033'),
    43126060: ('Prayongrat A, Koosrivinij S, Vacharaksa A, et al. Oral Oncol 2027;184:108258', 'Fully digital customized intraoral stent for head and neck cancer radiotherapy: dosimetric and clinical outcomes of a randomized phase II trial.', 'Prayongrat', 2027, '10.1016/j.oraloncology.2026.108258'),
    43135564: ('Chen Y, Zhao H, Li Z, et al. Front Oncol 2026;16:2006315', 'Comparison of oral therapies of different Chinese patent medicines for post-radiotherapy stomatitis in cancer patients: systematic review and meta-analysis.', 'Chen', 2026, '10.3389/fonc.2026.2006315'),
}


def c(p):
    """Citation of one PubMed record with its links."""
    cit, title, first, year, d = CIT[p]
    d = None if "<" in (d or "") else d  # old Wiley DOIs hold angle brackets; the PubMed link stays
    return cit + sp(PL(title, first, year, pmid=p, doi=d)) + "."


def gr(p, label):
    cit, title, first, year, d = CIT[p]
    return GR(label, title, first, year, pmid=p, doi=d)


def T(name, comp, design, p, out, tags=(), full=None, more=()):
    """One entry read in PubMed abstracts. p: PubMed ID (or list, main report first); full: [(label, url)] read in full."""
    ps = p if isinstance(p, (list, tuple)) else [p]
    read = [("PubMed abstract" if len(ps) == 1 else f"PubMed abstract {CIT[x][3]}", f"https://pubmed.ncbi.nlm.nih.gov/{x}/") for x in ps]
    tags = list(tags)
    if full:
        read += list(full)
    else:
        tags.append(ABS)
    return E(name, comp, [design] + [c(x) for x in ps] + list(out), read=read, tags=tags)


BOXES = []


def box(page, *args, **kw):
    BOXES.append((page, S(*args, **kw)))


# ===================================================================== Supportive_care/Oral_mucositis: top
box(OM, "top", "Photobiomodulation (low-level laser): randomised evidence", [
    T("Pedroso 2026 (Brazil)", "photobiomodulation vs control in head and neck cancer",
      "Systematic review and three-level meta-analysis to April 2025; 30 randomised trials, 1748 patients.", 41880047, [
          "Severe oral mucositis RR 0.46 (95% CI 0.29-0.71; P &lt; 0.001); severe oral pain RR 0.35 (0.23-0.53; P &lt; 0.001).",
          "Salivary flow better (SMD 0.75, 0.03-1.46); no significant effect on xerostomia or quality of life. Benefit consistent across protocols.",
          "Certainty very low to low; most trials at high risk of bias."], [META]),
    T("Shen 2024 (China)", "photobiomodulation vs control during (chemo)radiotherapy",
      "Meta-analysis of 14 randomised trials, 869 patients (January 2000 to October 2023).", 38265122, [
          "Severe mucositis lower from week 3 (RR 0.51, 95% CI 0.29-0.90) to the end of treatment (RR 0.45, 0.24-0.85).",
          "Pain lower (weighted mean difference -1.09; P &lt; 0.00001).",
          "Best results with He-Ne or InGaAlP lasers at 10-25 mW."], [META]),
    T("Hu 2026 (USA, 12 sites)", "daily intraoral LED device vs sham before each fraction of high-dose IMRT, with or without chemotherapy",
      "Randomised, double-blind, sham-controlled; 85 patients (42 vs 43); 10 minutes daily for 6-8 weeks.", 42360517, [
          "Severe mucositis (WHO grade 3 or higher) over six weeks: 36.8% vs 57.1% (p = 0.046); two weeks after RT 10.8% vs 36.4% (p = 0.042), intention to treat.",
          "Per protocol: better taste (p = 0.034), less mouth and throat soreness (p = 0.029); feeding tubes not significantly fewer (p = 0.073).",
          "No device-related adverse events; 99.5% of started sessions completed. NCT03972527."], [RCT]),
    T("Antunes 2013 and 2017 (Brazil)", "660 nm laser vs placebo, RT with 3-weekly cisplatin",
      "Phase III, double-blind; 94 patients, June 2007 to December 2010; 100 mW, 1 J, 4 J/cm2.", [24044799, 28688677], [
          "Grade 3-4 mucositis 6.4% vs 40.5% (RR 0.158, 95% CI 0.050-0.498); better pain, swallowing and social eating scores.",
          "Median follow-up 41.3 months: complete response 89.1% vs 67.4% (p = 0.013); progression-free survival 61.7% vs 40.4% (p = 0.030); overall survival 57.4% vs 40.4%, not significant (HR as printed 1.64, 0.92-2.91).",
          "No sign of tumour protection; the authors call the survival finding hypothesis-generating (larger sample needed)."], [P3]),
    T("Gautam 2012 (India)", "He-Ne laser 632.8 nm vs sham before each fraction, RT 66 Gy with 3-weekly cisplatin",
      "Triple-blind randomised trial; 221 patients (111 vs 110).", 22884841, [
          "Severe mucositis, its pain, dysphagia (all p &lt; 0.0001) and opioid use (p &lt; 0.0001) lower with laser. Rates are not in the abstract."], [RCT]),
    T("Gouvea de Lima 2012 (Brazil)", "GaAlAs laser 2.5 J/cm2 vs placebo before each fraction, RT 60-70 Gy with cisplatin",
      "Phase III, double-blind; 75 patients, powered to cut grade 3-4 mucositis from 80% to 50%.", 21163585, [
          "Grade 3-4 mucositis: 4 vs 5 patients at week 2, 4 vs 12 at week 4 (p = .08), 8 vs 9 at week 6 (p = 1.0). Primary endpoint not met.",
          "RT interruptions for mucositis 0 vs 6 (p = .02); severe pain no different."], [P3, NEG]),
    T("Legoute 2019, Laser Mucite ORL (France)", "treatment of established grade 2 or higher lesions: 4 J/cm2 laser vs placebo during chemoradiotherapy",
      "Phase III, triple-blind, multicentre; 97 randomised, 83 assessable; 32 had no laser because lesions could not be reached.", 31118057, [
          "Grade 3 or higher mucositis 54.8% with active laser vs 43.9% with placebo (p = 0.32); median time to grade 3 8 vs 9 weeks.",
          "Underpowered. Good tolerance in 95%. NCT01772706."], [P3, NEG]),
    T("Other randomised trials", "small or single-question laser trials",
      "Five reports:", [25704314, 21911312, 24164228, 40184883, 41864516], [
          "Gautam 2015 (46 elderly patients, RT alone 66 Gy): less severe mucositis (p = 0.016) and severe pain (p = 0.023).",
          "Carvalho 2011 (70 patients, 15 mW and 3.8 J/cm2 vs 5 mW and 1.3 J/cm2): time to grade 2 mucositis 13.5 vs 9.8 days (p = 0.005), in favour of the higher dose.",
          "Oton-Leite 2013 (60 patients, sham-controlled): lower mucositis grade and pain, higher salivary flow (p &lt; .05).",
          "Vianna Camolesi 2025 (53 patients, vs standard care): slower mucositis progression, less pain and dysgeusia; no difference in xerostomia, trismus, analgesic use or candidiasis.",
          "Ameri 2026 (53 patients, each with one treated and one sham-treated lesion; allocation method not given in the abstract): complete healing 52.4% vs 11.9% of lesions (P &lt; 0.001)."], [PILOT]),
], intro="Most trials are small. Preventive use has the larger body of evidence; the one phase III trial of treating established lesions was negative.")

box(OM, "top", "Photobiomodulation: extraoral delivery and tumour safety", [
    T("Klein 2025 (Brazil)", "extraoral (810/980 nm) vs intraoral (660 nm) laser five times a week, oral or oropharyngeal cancer",
      "Randomised, single-blind, multicentre; 58 patients.", 40928526, [
          "No difference in mucositis grade (WHO p = 0.69) or time to ulceration (p = 0.63). All patients had some mucositis.",
          "Less difficulty swallowing at weeks 4 and 6 and less taste loss at week 5 with extraoral light. NCT05242991."], [RCT]),
    T("Kauark-Fontes 2022 (Brazil)", "preventive extraoral light vs placebo, oral and oropharyngeal cancer",
      "Interim analysis of a double-blind randomised trial; 55 patients.", 34708311, [
          "Severe mucositis no different (p &gt; 0.05); onset later (week 2 vs week 1); pain at week 7 2.1 vs 4.5 (p = 0.009); fewer analgesics.",
          "One-year overall survival no different (p = 0.889)."], [RCT]),
    T("Giraud 2026 (France)", "preventive intra- plus extraoral light three times a week vs matched historical controls",
      "280 patients, matched 1:1; oral cavity or oropharynx, opioid-naive at the start.", 41841486, [
          "Morphine at the end of RT 22.9 vs 37.4 mg/day (p = 0.002); 1 month later 10.3 vs 27.2 mg/day (p = 0.0001). No morphine needed in 60% vs 47%.",
          "Grade 3-4 mucositis identical (63% in both groups)."], [RETRO]),
    T("Tumour safety series (Belgium, Austria, Brazil)", "survival and recurrence with vs without light therapy",
      "No randomised trial has tumour control as its primary endpoint. Three retrospective series:", [31502227, 32583188, 29423682], [
          "Genot-Klastersky 2020: 361 patients (222 with laser); no difference in overall survival, progression-free survival or local recurrence, also after adjustment.",
          "Fischlechner 2021: 126 patients whose laser field covered the tumour region vs 126 matched controls; survival no different (p = 0.18).",
          "Brandao 2018: 152 advanced oral cavity cancers, preventive laser; local-regional recurrence 29.6%, overall survival 46.7% (mean follow-up 40.84 months), similar to published series."], [RETRO]),
    T("Bensadoun 2020", "safety of photobiomodulation in oncology",
      "Systematic review: 67 studies (43 in vitro, 15 in vivo, 9 clinical).", 33107198, [
          "In vitro results conflict; animal and clinical studies showed no harm on tumour growth or outcome with recommended parameters, head and neck cancer included."], [SYST]),
])

box(OM, "top", "Avasopasem manganese (GC4419)", [
    T("ROMAN (USA and Canada)", "avasopasem 90 mg vs placebo IV before each fraction; IMRT 60-72 Gy with cisplatin, more than 50 Gy to at least 2 oral sites",
      "Phase III, double-blind, 3:2; 455 randomised, 407 in the primary analysis (241 vs 166), October 2018 to 2021.", [41127563, 39678920], [
          "Severe mucositis to the end of IMRT 54% vs 64% (relative risk 0.84, 95% CI 0.71-1.00; p = 0.045); median duration 8 vs 18 days (p = 0.002); onset 49 vs 38 days.",
          "Grade 4 mucositis 27% lower, not significant (p = 0.052). Chronic kidney disease at one year 14% vs 28% (nominal p = 0.009).",
          "One-year progression-free survival 88% (85-93) vs 93% (89-97), locoregional control 94% vs 98%; two-year overall survival 89% (84-93) vs 93% (88-96). Not statistically different, but there were 9 excess deaths in the avasopasem arm (5 at one site) and numerically more thromboembolic events.",
          "In August 2023 the FDA did not approve the drug (smaller effect than predicted from phase IIb, missing follow-up data, unfavourable benefit-risk balance) and asked for a confirmatory phase III trial.",
          "An unplanned pairwise analysis (2025) gave a net benefit of 18.9% (P = .0012)."], [P3],
      full=[("full text of the trial (PMC)", PMC + "PMC12538942")]),
    T("Phase IIb (Anderson 2019, 2022)", "GC4419 30 mg vs 90 mg vs placebo, same population",
      "Randomised, double-blind; 223 patients at 44 institutions (73, 76, 74). Primary endpoint: duration of severe mucositis.", [31618127, 35724774], [
          "90 mg vs placebo: median duration 1.5 vs 19 days (P = .024); incidence 43% vs 65% (P = .009); grade 4 16% vs 30% (P = .045). Intermediate results with 30 mg.",
          "Median follow-up 25.5 months: 1- and 2-year overall and progression-free survival, locoregional control and distant metastasis not different."], [RP2]),
])

box(OM, "top", "Microbiome and bacterial decolonisation", [
    T("Mupirocin decolonisation (Liao 2025, China)", "nasal mupirocin ointment before and in cycles during RT vs routine care, nasopharyngeal cancer",
      "Phase III, single centre, open label with blinded assessors; 176 patients (88 vs 88), definitive chemoradiotherapy.", 40773220, [
          "Severe mucositis 22.7% vs 47.7% (RR 0.48, 95% CI 0.31-0.74; P &lt; .001).",
          "Median pain score 25.0 vs 50.0; oral S aureus at the end of RT 5.9% vs 20.5%.",
          "Nasopharynx only; no trial yet in oral cavity or oropharyngeal cancer. NCT05893810."], [P3]),
    T("Probiotics, head and neck (Lin 2024)", "probiotics vs control",
      "Meta-analysis of 8 randomised trials, 691 patients (to April 2024).", 38971507, [
          "Severe mucositis RR 0.60 (95% CI 0.46-0.78; P = 0.0002); any mucositis RR 0.88 (0.76-1.02; P = 0.08).",
          "Multi-strain products RR 0.35, single-strain RR 0.69."], [META]),
    T("Probiotics, all anticancer treatment (Yang 2024)", "probiotics vs control",
      "Meta-analysis of 12 randomised trials, 1376 patients (to January 2024).", 39343876, [
          "Severe mucositis RR 0.61 (95% CI 0.53-0.72; P &lt; 0.001); any grade RR 0.90 (0.82-0.98). No difference in treatment completion or tumour response."], [META]),
    T("Gao 2026 (China)", "Limosilactobacillus reuteri lozenges vs placebo twice daily during RT",
      "Randomised phase II, double-blind; 160 patients, one centre, March 2024 to January 2025.", 42957718, [
          "Severe mucositis (WHO grade 3 or higher) 37.5% vs 61.3% (RR 0.61, 95% CI 0.44-0.85; P = 0.004). NCT06285591."], [RP2]),
    T("Goh 2026", "Limosilactobacillus reuteri vs placebo, RT at least 60 Gy with or without chemotherapy",
      "Randomised, double-blind, placebo-controlled.", 40887814, [
          "No significant difference in mucositis incidence or grade 3 or higher mucositis overall.",
          "Subgroup with RT alone: lower mean score (-0.42, 95% CI -0.75 to -0.09). Contradicts the larger Chinese trial above. NCT03552458."], [RCT, NEG]),
    T("Lactobacillus brevis CD2 lozenges (India 2012, Italy 2019)", "lozenges vs placebo (India) or vs bicarbonate mouthwash (Italy)",
      "Two randomised trials with opposite results.", [21741230, 30952736], [
          "India: 200 patients, 70 Gy with weekly cisplatin, double-blind; grade 3-4 mucositis 52% vs 77% (P &lt; 0.001); treatment completed in 92% vs 70% (P = 0.001).",
          "Italy: 75 patients, multicentre phase III; grade 3-4 mucositis 40.6% vs 41.6% (p = 0.974)."], [RCT]),
    T("Probiotics in nasopharyngeal and oropharyngeal cancer", "three smaller randomised trials with chemoradiotherapy",
      "Jiang 2019 (99 patients, 2:1, placebo), Xia 2021 (77 patients, placebo), Sojitra 2026 (70 patients, open label).", [30521105, 33841399, 41910295], [
          "Jiang: grade 3 mucositis 15.52% vs 45.71%. Xia: grade 3 22.2% vs 32.4% and grade 4 2.8% vs 14.7%.",
          "Sojitra: fermented milk (Lactobacillus casei Shirota) once daily; grade 3 mucositis 11.43% vs 34.29%."], [PILOT]),
    T("Alicea 2026", "prophylactic antibacterial agents",
      "Systematic review: 9 studies (antibiotic lozenges, povidone iodine, SAMITAL, Nigella sativa).", 41731134, [
          "Evidence limited and inconsistent; no agent established."], [SYST]),
], intro="The placebo-controlled trial of Streptococcus salivarius K12 (Peng 2024) is described on the " + wiki("Toxicity/Mucositis", "mucositis toxicity page") + ".")

box(OM, "top", "Glutamine, zinc, nutrition and antioxidants", [
    T("Glutamine: meta-analyses with different answers", "glutamine vs control in head and neck radiotherapy",
      "Two meta-analyses of randomised trials.", [34240498, 32363198], [
          "Alsubaie 2021: 11 trials, 922 patients; incidence unchanged, but less severe mucositis, opioid use, tube feeding and treatment interruption.",
          "Shuai 2020 (oral glutamine only): 6 trials, 441 patients; any mucositis RR 0.98 (95% CI 0.94-1.02), severe mucositis RR 0.45 (0.13-1.52), opioid use RR 0.84 (0.71-0.99). Conclusion: may have no clinical benefit."], [META]),
    T("Huang 2019 (Taiwan)", "oral glutamine 5 g three times daily vs maltodextrin, from 7 days before to 14 days after RT",
      "Phase III, double-blind; 71 randomised, 64 analysed.", 30753262, [
          "No significant effect on mucositis (OR 0.3, 95% CI 0.05-1.67; P = 0.169) or neck dermatitis. Loss of body mass index was the factor linked with severity. NCT03015077."], [P3, NEG]),
    T("Tsujimoto 2015 and 2023 (Japan)", "oral glutamine 10 g three times daily vs placebo, 66-70 Gy with weekly cisplatin and docetaxel",
      "Randomised, double-blind; 40 patients.", [25351453, 37836400], [
          "Grade 4 mucositis 0 vs 25%; mean maximum grade 2.9 vs 3.3 (p = 0.005).",
          "Five-year survival 80% vs 72%, no significant difference: no sign of tumour protection, but the trial is small."], [PILOT]),
    T("Hassanein 2026 (Egypt)", "L-arginine vs L-glutamine vs maltodextrin from week 2 of RT",
      "Randomised, triple-blind; 84 patients.", 42347702, [
          "Severe mucositis at week 5: 17.9% (arginine), 3.6% (glutamine), 92.9% (control) (p &lt; 0.001).",
          "The effect is far larger than in the other glutamine trials and needs confirmation. NCT07020754."], [RCT]),
    T("Zinc: meta-analyses 2026", "zinc vs placebo or usual care",
      "Two meta-analyses that disagree about the route.", [42346271, 41872524], [
          "Tsao (5 trials, 332 patients, head and neck RT): severe mucositis RR 0.35 (95% CI 0.17-0.73); mouthwash RR 0.16 (0.05-0.49), systemic zinc RR 0.52 (0.27-1.01).",
          "Wang (16 trials, about 1076 patients, chemotherapy or RT): severe mucositis lower at weeks 5-6 (RR 0.26), with oral doses of 150 mg/day or more better than topical zinc."], [META]),
    T("Zinc: main randomised trials", "zinc vs placebo during RT",
      "Three double-blind trials.", [23720981, 16751063, 20574929], [
          "Sangthawan 2013 (Thailand, 144 patients, RT alone, zinc sulphate 50 mg three times daily): grade 3 mucositis 17% vs 23%, not significant.",
          "Lin 2006 (Taiwan, 100 patients): grade 2-3 mucositis and dermatitis later and milder with zinc; little benefit with chemotherapy. Subgroup analysis 2010: benefit in oral cancer, not in nasopharyngeal cancer."], [RCT]),
    T("Early oral nutritional supplements (2026, China)", "early vs routine supplements during chemoradiotherapy, nasopharyngeal cancer",
      "Randomised trial; 236 randomised, 216 in the modified intention-to-treat analysis.", 43018988, [
          "Weight loss over 5% in 65.4% vs 80.7% (RR 0.81, 95% CI 0.68-0.96; P = .01).",
          "Exploratory: grade 3 or higher mucositis 14.0% vs 26.6% (RR 0.53, 0.30-0.93). NCT04823468."], [RCT]),
    T("IMPATOX (France)", "immunonutrition (arginine, omega-3, RNA) vs control formula, postoperative chemoradiotherapy",
      "Phase III, double-blind; 180 patients, 2009-2013.", 32936874, [
          "Grade 3-4 mucositis not different. Three-year survival not different by intention to treat; better only in the subgroup with at least 75% compliance (81% vs 61%; P = 0.034). NCT01149642."], [P3, NEG]),
    T("Alpha-lipoic acid (Rizkalla 2026, Egypt)", "600 mg twice daily vs placebo during definitive RT",
      "Randomised, placebo-controlled; 70 patients.", 41804854, [
          "Severe mucositis 16.7% vs 41.3% (p = 0.036), later onset and faster healing."], [RCT]),
    T("Pentoxifylline with vitamin E (Sayed 2019, Egypt)", "added to RT vs RT alone",
      "Randomised, no placebo; 60 patients.", 31748905, [
          "Incidence and onset unchanged; less severe mucositis (p = 0.01), duration 5 weeks shorter (p = 0.002), fewer breaks and admissions. NCT02397486."], [PILOT]),
    T("Vitamin E rinse (Ferreira 2004, Brazil)", "alpha-tocopherol vs placebo oil rinse",
      "Randomised, double-blind; 54 patients.", 15054734, [
          "Symptomatic mucositis in 21.6% vs 33.5% of patient-weeks (p = .038); survival not different."], [PILOT]),
    T("Melatonin (Spain 2021, Thailand 2017)", "3% oral gel vs placebo gel (Spain); gargle plus capsules vs placebo (Thailand)",
      "Two double-blind randomised trials, 84 and 39 patients.", [33738704, 28657801], [
          "Spain (phase II, RT with cisplatin or cetuximab): severe mucositis (RTOG) 53% vs 64% (P = 0.36), primary endpoint not met on this scale; cisplatin subgroup on a composite scale 44% vs 78% (P = 0.02).",
          "Thailand: grade 3 mucositis 42% vs 55%, not significant; later onset with melatonin (p = 0.0318)."], [RP2, NEG]),
], intro="MASCC/ISOO 2020 suggests oral glutamine with chemoradiotherapy (with a caution) and withdrew its earlier suggestion for zinc; see the guideline box below.")

box(OM, "top", "Amifostine and other systemic protectors", [
    T("Gu 2014", "RT with vs without amifostine, head and neck cancer",
      "Meta-analysis of 17 randomised trials, 1167 patients.", 24788761, [
          "Grade 3-4 mucositis RR 0.72 (95% CI 0.54-0.95) overall, but RR 0.97 (0.74-1.26) with concomitant chemotherapy.",
          "Complete response not different (RR 1.02, 0.89-1.17). Grade 3-4 nausea 5%, vomiting 6%, hypotension 4%, allergy 4%."], [META]),
    T("Buentzel 2006 (Europe and USA)", "IV amifostine vs placebo with carboplatin and RT",
      "Phase III; 132 patients (67 vs 65).", 16243440, [
          "Grade 3 or higher mucositis 39% vs 22% (p = 0.055), numerically worse with amifostine; grade 3 or higher adverse events 42% vs 20% (p = 0.008)."], [P3, NEG]),
    E("DOM-INNATE, dusquetide / SGX942 (USA and Europe)", "IV dusquetide twice weekly vs placebo, from the start of chemoradiotherapy to 2 weeks after it", [
        "Phase III, 1:1; 266 patients enrolled, December 2017 to 2020. Primary endpoint: duration of severe oral mucositis.",
        "Registry results, " + a("https://clinicaltrials.gov/study/NCT03237325", "NCT03237325") + "; the full trial has not been published as a paper found in PubMed.",
        "Median duration of severe mucositis 12.5 days (95% CI 4.0-22.0; 118 patients) vs 20.0 days (12.0-29.0; 130 patients); log-rank p = 0.18. Primary endpoint not met.",
        "A 2024 review of phase III mucositis drug trials also lists dusquetide, iseganan and clonidine as failed: " + c(38678547),
    ], read=[("ClinicalTrials.gov results", "https://clinicaltrials.gov/study/NCT03237325"), ("PubMed abstract (review)", "https://pubmed.ncbi.nlm.nih.gov/38678547/")], tags=[P3, NEG, "Registry results only"]),
    T("Clonidine buccal tablet (Giralt 2020)", "50 or 100 microgram daily vs placebo, postoperative chemoradiotherapy",
      "Randomised phase II; 183 patients (56, 65, 62).", 31669562, [
          "Severe mucositis 45% vs 60% (P = .06), primary endpoint not met. Hypotension 6.7% vs 1.6%.",
          "The later placebo-controlled trial in oropharyngeal cancer (" + a("https://clinicaltrials.gov/study/NCT04648020", "NCT04648020") + ", 190 patients) was stopped at interim analysis because the 15% difference set in advance was not reached."], [RP2, NEG],
      full=[("ClinicalTrials.gov NCT04648020", "https://clinicaltrials.gov/study/NCT04648020")]),
    T("RRx-001, PREVLAR (USA)", "RRx-001 at three schedules vs control, cisplatin chemoradiotherapy",
      "Randomised phase IIa; 53 patients, 45 evaluable for efficacy.", 36646388, [
          "Median duration of severe mucositis among those who had it 8.5 days in the best arm vs 24 days in controls. No severe adverse event attributed to the drug.",
          "Placebo-controlled phase IIb KEVLARx (" + a("https://clinicaltrials.gov/study/NCT05966194", "NCT05966194") + ", 216 patients) has closed to accrual; no results yet."], [RP2]),
    T("BMX-001 (Salans 2026, USA)", "subcutaneous metalloporphyrin with cisplatin chemoradiotherapy",
      "Phase I/II, no control arm; 29 patients.", 43044774, [
          "Grade 3 mucositis 41.4%; 96.6% alive without progression at a median 24 months.",
          "A placebo-controlled trial is recruiting (" + a("https://clinicaltrials.gov/study/NCT06532279", "NCT06532279") + ")."], [SA2]),
    T("D-methionine (Hamstra 2018)", "100 mg/kg twice daily vs placebo with chemoradiotherapy",
      "Randomised phase II, double-blind; 60 patients.", 29473247, [
          "Grade 3-4 mucositis on the composite scale 24% vs 48% (P = .058), primary endpoint not met; more body odour."], [RP2, NEG]),
    T("Prophylactic amoxicillin-clavulanate (Ham 2019, Netherlands)", "from day 29 of chemoradiotherapy to 14 days after it vs no prophylaxis",
      "Randomised phase II, multicentre; 95 randomised.", 30965213, [
          "Pneumonia unchanged (46.8% vs 45.8%), but fewer patients admitted (19.1% vs 39.6%; p = 0.03) and fewer fever episodes (10.2% vs 29.2%)."], [RP2]),
])

box(OM, "top", "Oral care, topical steroids and other mouthwashes", [
    T("Dentist-led oral education (Min 2026, China)", "structured dentist-led programme vs routine education",
      "Randomised, blinded assessment; 150 patients, November 2024 to June 2025.", 43123539, [
          "Any mucositis 70.7% vs 88.0% (RR 0.80, 95% CI 0.68-0.95; p = .016); median duration 39 vs 58 days (HR 0.41, 0.28-0.61).",
          "Severe mucositis 20.0% vs 30.7%, not significant (RR 0.65, 0.37-1.15). NCT06690346."], [RCT]),
    T("Kawashita 2019 (Japan)", "dental spacers, pilocarpine and dexamethasone ointment added to oral care, oral cancer",
      "Randomised phase II, 5 centres; 124 patients (37 RT alone, 87 chemoradiotherapy).", 30611598, [
          "Severe mucositis lower with RT alone (P = 0.046), not with chemoradiotherapy (P = 0.815)."], [RP2]),
    E("Betamethasone ointment (Soutome, Japan, ASCO 2026)", "betamethasone ointment three times daily from grade 1 mucositis plus oral care vs oral care alone, cisplatin chemoradiotherapy", [
        "Randomised phase II, six institutions; 68 patients analysed (35 vs 33).",
        "Cumulative incidence of grade 3 mucositis 14.3% vs 48.5% (hazard ratio 0.246). Oral candidiasis not increased.",
        "Congress abstract read in a news report only; no full paper found. Earlier protocol of the same group (betamethasone valerate, five times a day): " + c(35039301),
    ], read=[("OncoDaily report", "https://oncodaily.com/oncolibrary/radiotherapy/betamethasone")], tags=[RP2, CONG]),
    T("Dexamethasone solution (Ahmadlo 2026, Iran)", "dexamethasone vs placebo mouthwash four times daily, RT at least 60 Gy",
      "Randomised, triple-blind; 54 patients.", 41925779, [
          "Severity lower at all time points (WHO and CTCAE, all p &lt; 0.01); worst grade at week 5 vs week 3; median pain weeks 4-7 0-3 vs 4-6 (p &lt; 0.01).",
          "No grade 4 mucositis vs 2 events with placebo; no more oral infections."], [PILOT]),
    T("Lithium mouthwash (Li 2026, China)", "0.15 mol/L lithium vs placebo mouthwash three times daily",
      "Phase I/II, placebo-controlled; 160 patients in phase II.", 42628808, [
          "Severe mucositis 34.2% vs 52.1% (P = .0304); less taste loss; no severe lithium-related event."], [RP2]),
    T("Mixture of natural agents (Marucci 2017, Italy)", "natural agents vs placebo with chemotherapy and IMRT",
      "Phase III, double-blind; 107 randomised, 104 assessable.", 28560780, [
          "Grade 3 mucositis not different (P = .65). Mucosal volume receiving at least 9.5 Gy per week predicted grade 3 mucositis (P = .007)."], [P3, NEG]),
    T("Chlorhexidine", "chlorhexidine vs placebo",
      "Meta-analysis (Cardona 2017, 12 placebo-controlled trials, chemotherapy or RT) and the main head and neck RT trial (Foote 1994, 52 patients).", [28075506, 7989938], [
          "Pooled: no significant effect on incidence (P = 0.129) or severity (P = 0.127).",
          "Foote: a trend to more mucositis, with more discomfort, taste change and tooth staining, on chlorhexidine."], [META, NEG]),
    T("Povidone iodine vs salt and soda (Saha 2026, Bangladesh)", "1% povidone iodine vs home-made salt and soda mouthwash, 2D RT 60-66 Gy",
      "Quasi-experimental (allocated by odd or even number); 110 patients.", 42899266, [
          "Grade 3 or higher mucositis at week 5: 36.4% with povidone iodine vs 18.2% with salt and soda (p = 0.032)."], ["Not randomised"]),
    T("Curcumin", "turmeric or curcumin vs placebo or usual care",
      "Meta-analysis (Zhang 2021, 6 trials, 266 patients) and systematic review (Berkovitz 2026, 9 trials, 503 patients).", [32515617, 41804916], [
          "Zhang: incidence unchanged (RR 0.99), severe mucositis lower (RR 0.44). Berkovitz: all nine trials favoured curcumin; certainty low for key outcomes."], [META]),
    T("Propolis and aloe vera", "mouthwash or gel vs control",
      "Three reports, mostly small trials with mixed cancer treatments.", [30022350, 39909775, 15337553], [
          "Propolis (Kuo 2018, 5 trials, 209 patients): severe mucositis OR 0.35 (95% CI 0.18-0.70).",
          "Aloe vera (2025, 7 trials, 355 patients): grade 3-4 mucositis OR 0.32 (0.15-0.70), but no difference from bicarbonate or benzydamine. The placebo-controlled Stanford trial in head and neck RT (Su 2004, 58 patients) was negative."], [META]),
    T("Acupuncture (Ji 2025)", "acupuncture vs control, chemotherapy or RT",
      "Meta-analysis of 11 randomised trials, 865 patients.", 40987848, [
          "Moderate to severe mucositis RR 0.58 (95% CI 0.45-0.76). Heterogeneous studies."], [META]),
    T("Drugs tested and found ineffective", "placebo-controlled or active-controlled trials during head and neck RT",
      "Four trials.", [25151488, 16981945, 32970162, 20032609], [
          "Celecoxib 200 mg daily (Lalla 2014, 40 patients): no effect on mucositis score, pain or opioid use.",
          "Misoprostol mouthwash (Veness 2006, 83 patients): grade 3 mucositis no different; slightly more soreness (7.6 vs 6.9; P = 0.04).",
          "Cystus tea vs sage tea (Ebert 2021, phase III, 60 patients): grade 3 mucositis in 12 vs 11 patients.",
          "Bethanechol (Jham 2009, secondary analysis, 36 patients): no effect on mucositis, candidiasis or taste."], [NEG]),
])

box(OM, "top", "Rebamipide, thalidomide and Chinese trials (mainly nasopharyngeal cancer)", [
    T("Rebamipide liquid (Yokota 2017, Japan)", "2% vs 4% vs placebo mouthwash with chemoradiotherapy",
      "Randomised phase II, double-blind, central review; 97 patients.", 28476132, [
          "Grade 3 or higher mucositis 29% (2%), 25% (4%) and 39% (placebo). NCT02085460."], [RP2]),
    T("Rebamipide vs benzydamine (Elsaadany 2024, Egypt)", "gargles during RT",
      "Phase III; 100 patients.", 38824583, [
          "No difference in WHO grade 3 mucositis, onset or duration; no grade 4 in either arm. NCT04685395."], [P3]),
    T("Thalidomide (Liang 2022)", "thalidomide from the start of cisplatin-IMRT vs control",
      "Randomised, open label, multicentre; 160 patients.", 34910297, [
          "Severe mucositis 27.5% vs 46.3% (P = .014); median time to mucositis 30 vs 14 days. More dizziness and constipation; response at 3 months similar."], [RCT]),
    T("Ulinastatin (Wang 2025)", "ulinastatin vs control with chemoradiotherapy",
      "Phase III; 179 patients.", 40122906, [
          "Grade 3 or higher mucositis 25.8% vs 41.1% (P = 0.030); three-year survival endpoints similar. NCT03387774."], [P3]),
    T("Actovegin (Wu 2010)", "IV Actovegin preventive vs from grade 2 vs none",
      "Randomised, multicentre; 156 evaluable.", 20826029, [
          "Grade 3 mucositis 26.4% (preventive) vs 55.8% (control) (P = 0.002)."], [RCT]),
    T("Herbal medicines", "herbal product vs placebo, gargle or usual care, with chemoradiotherapy",
      "Three randomised trials.", [29353657, 27375766, 37731218], [
          "Shuanghua Baihe tablets (2018, 11 hospitals, placebo-controlled, 240 patients): any mucositis 85.0% vs 96.6% (P = .0028).",
          "Kangfuxin solution vs borax gargle (2016, phase III, 240 randomised, 215 analysed): lower incidence and severity (P = 0.01).",
          "Jiandu granule (2024, open label, 138 patients): severe mucositis 20.3% vs 44.9% (p = 0.002)."], [RCT]),
    T("Chinese patent medicines (Chen 2026)", "11 interventions after or during RT",
      "Network meta-analysis of 9 randomised trials, 919 patients.", 43135564, [
          "All ranked above control for severe mucositis; the authors ask for larger, better trials."], [META]),
], intro="Technique and drug trials for nasopharyngeal cancer itself are on the " + wiki("Head_%26_Neck/Nasopharynx/Advanced_Stage", "advanced nasopharynx page") + ".")

box(OM, "top", "Network meta-analyses and Cochrane reviews", [
    T("Peng 2017", "all preventive treatments in head and neck RT",
      "Network meta-analysis; 57 trials, 5261 patients.", 29224830, [
          "Low-level laser added to oral care ranked best for avoiding severe mucositis (SUCRA 95.8%); oral care alone ranked worst (0.4%)."], [META]),
    T("Lou 2026", "drug treatments in head and neck RT",
      "Network meta-analysis; 29 trials, 2276 patients (to August 2025, English only).", 42445442, [
          "Glutamine less mucositis than amifostine (OR 0.13, 95% CI 0.03-0.51) and cytokines (OR 0.31, 0.10-0.99). Duration, analgesic use and weight loss not different."], [META]),
    T("Mouthwash networks (Zhang 2020; Zhang 2025)", "mouthwashes to prevent mucositis, all cancer treatments",
      "36 trials with 2594 patients (2020); 36 trials (2025).", [32388411, 40611101], [
          "2020, vs placebo: honey OR 0.17 (95% CI 0.09-0.30), chamomile 0.09 (0.01-0.52), curcumin 0.23 (0.08-0.67), benzydamine 0.26 (0.12-0.54).",
          "2025: aloe vera ranked first and chlorhexidine last. The rankings disagree between networks."], [META]),
    T("Cochrane review, prevention (Worthington 2011)", "any preventive agent, all cancer treatments",
      "131 trials, 10,514 patients; only 8% at low risk of bias.", 21491378, [
          "Some benefit for ten interventions: aloe vera, amifostine, cryotherapy, G-CSF, IV glutamine, honey, palifermin (keratinocyte growth factor), laser, PTA antibiotics and sucralfate."], [META]),
    T("Cochrane review, treatment (Clarkson 2010)", "treatment of established mucositis",
      "32 trials, 1505 patients.", 20687070, [
          "Weak evidence that low-level laser reduces severe mucositis. Benzydamine and sucralfate: no effect shown."], [META]),
])

# ===================================================================== Supportive_care/Oral_mucositis: under the headings
box(OM, "after:Honey", "Honey: meta-analyses and placebo-controlled trials", [
    T("An 2021", "honey vs control during RT",
      "Meta-analysis of 11 randomised trials, 715 patients (to July 2020).", 33900311, [
          "Grade 3 mucositis OR 0.24 (95% CI 0.16-0.35); grade 4 OR 0.17 (0.08-0.36). No significant effect on weight loss or pain score."], [META]),
    T("Tian 2020", "honey vs control, head and neck cancer",
      "Meta-analysis of 7 randomised trials, 412 patients (to October 2019).", 32692203, [
          "Any mucositis RR 0.69 (95% CI 0.40-1.18; P = 0.18); severity RR 0.22 (0.13-0.38); treatment interruption RR 0.13 (0.02-0.97)."], [META]),
    T("Liu 2019", "honey, preventive and therapeutic use",
      "Meta-analysis of 19 randomised trials, 1276 patients.", 30919153, [
          "Intolerable mucositis with preventive honey RR 0.18 (95% CI 0.09-0.41); less pain at one month."], [META]),
    T("Bardy 2012 (UK)", "manuka honey 20 ml four times daily for 6 weeks vs golden syrup",
      "Randomised, double-blind; 131 patients, RT to the oral cavity or oropharynx.", 21636188, [
          "No difference in mucositis. Compliance was poor once mucositis began."], [RCT, NEG]),
    T("Hawley 2014 (Canada)", "manuka honey 5 ml four times daily vs placebo gel",
      "Randomised, double-blind; 106 patients, 81 analysed; 62% had chemotherapy.", 24221577, [
          "No significant difference in any outcome. Drop-out 57% vs 52%, mostly for nausea."], [RCT, NEG]),
], intro="Several positive trials, such as Rashad 2008 above, had an untreated control group. The two blinded, placebo-controlled manuka honey trials were negative.")

box(OM, "after:GelClair", "Mucoadhesive barrier agents (Episil, MuGard and others)", [
    T("Episil (Wei 2025, China)", "barrier-forming lipid spray plus gargle vs gargle alone, from the onset of mucositis",
      "Randomised, open label, 7 centres, mucositis scored unblinded; 200 patients, February 2022 to June 2024.", 41497518, [
          "Grade 3-4 mucositis 4% vs 14% (P = 0.024); better pain relief at 2 and 4 hours (P &lt; 0.0001); less weight loss at week 4 (P = 0.036). ChiCTR2100055088."], [RCT]),
    T("MuGard (Allison 2014, USA)", "mucoadhesive hydrogel vs sham rinse with chemoradiotherapy",
      "Randomised, double-blind, multicentre; 120 enrolled, 78 in the efficacy analysis.", 24877167, [
          "Less patient-reported soreness over time (P = .034) and lower WHO score on the last day of RT (P = .038). Analysis limited to compliant patients."], [RCT]),
    T("CAM2028 (Hadjieva 2014)", "lipid barrier spray with vs without benzydamine",
      "Randomised crossover, single doses; 38 patients in weeks 3-4 of RT, WHO grade 2 or higher.", 24442926, [
          "Pain fell by a mean 40% at 6 hours with both; adding benzydamine gave no extra relief."], [PILOT]),
    T("Jayapriya 2023", "bioadhesives in chemoradiotherapy",
      "Meta-analysis; 15 studies.", 37458879, [
          "Severe mucositis less frequent (p = 0.04); pooled effect on mucositis reduction and pain not significant (p = 0.36)."], [META]),
])

box(OM, "after:OraMagic", "GM-CSF, G-CSF and EGF", [
    T("RTOG 99-01: quality of life", "subcutaneous GM-CSF vs placebo three times a week during RT",
      "Phase III, double-blind; 130 accrued, 121 analysed for mucositis, 114 for quality of life.", [24492945, 17293228], [
          "Mean mucositis score not different (p = 0.4006); no difference in patient-reported symptoms at 13 weeks."], [P3, NEG]),
    T("GM-CSF mouthwash (Ye 2026, China)", "from the start of RT vs from the onset of grade 1 mucositis",
      "Randomised; 100 patients (50 vs 50).", 41966279, [
          "Severe mucositis 33.3% vs 66.7% (HR 0.31, 95% CI 0.17-0.57); median duration 0 vs 14 days (per protocol). No arm without GM-CSF."], [RCT]),
    T("Older GM-CSF trials", "subcutaneous or mouthwash GM-CSF in head and neck RT",
      "Five randomised trials.", [12243825, 11597377, 10701730, 16110136, 16823067], [
          "Saarilahti 2002 (mouthwash vs sucralfate, 40 patients): less severe mucositis, not significant (p = 0.072); fewer RT interruptions (0 vs 21%; p = 0.042).",
          "Sprinzl 2001 (mouthwash, 35 patients): no benefit; closed early. Makkonen 2000 (subcutaneous plus sucralfate, 40 patients): no benefit.",
          "Masucci 2005 (subcutaneous for established mucositis, 92 patients, 61 analysed): reduction of more than one grade in 45% vs 9%. McAleese 2006 (larynx, 29 patients): milder mucositis (p &lt; 0.05)."], [RCT]),
    T("G-CSF injection (Su 2006, USA)", "daily G-CSF vs placebo during postoperative RT 63 Gy",
      "Randomised, double-blind; 41 of 132 planned patients.", 16803675, [
          "Feeding tube 0% vs 14% (P = 0.2); mucositis trend (P = 0.13); RT 48.4 vs 51.6 days (P = 0.005). Closed for slow accrual."], [PILOT, NEG]),
    T("Recombinant EGF spray (Wu 2009, Korea)", "10, 50 or 100 microgram/ml vs placebo",
      "Randomised phase II, double-blind, 6 centres; 113 patients.", 19514089, [
          "Response (no severe mucositis at week 4-5) 64% with 50 microgram/ml vs 37% with placebo (P = .0246)."], [RP2]),
], intro="Placed here because RTOG 99-01 is listed under this heading in the original page.")

box(OM, "after:Palifermin", "Palifermin: pooled evidence", [
    T("Cochrane review (Riley 2017)", "cytokines and growth factors vs placebo or no treatment, all cancers",
      "35 randomised trials, 3102 participants; head and neck RT with cisplatin or fluorouracil: 3 palifermin trials, 471 participants.", 29181845, [
          "Head and neck: severe mucositis RR 0.79 (95% CI 0.69-0.90), high-quality evidence, number needed to treat 7 (5-15); moderate to severe mucositis RR 0.91 (0.83-1.00).",
          "No compelling evidence for any other cytokine or growth factor."], [META]),
    T("Coutsouvelis 2022", "palifermin vs placebo or none",
      "Meta-analysis of 10 randomised trials.", 35101586, [
          "Severe mucositis RR 0.76 (95% CI 0.63-0.92) in solid tumours, 0.69 (0.59-0.81) overall."], [META]),
    T("Tumour outcome in the two pivotal head and neck trials", "palifermin vs placebo with cisplatin chemoradiotherapy",
      "Le 2011 (188 patients, definitive) and Henke 2011 (186 patients, postoperative).", [21670453, 21670447], [
          "Le: median follow-up 25.8 months; overall and progression-free survival similar.",
          "Henke: median follow-up 32.8 months; deaths 25% in both arms; recurrence 27% vs 24%.",
          "In both trials patient-reported soreness did not improve."], [P3]),
], intro="MASCC/ISOO 2020 recommends palifermin only for autologous stem cell transplantation with total body irradiation, not for head and neck radiotherapy.")

box(OM, "after:Benzydamine", "Benzydamine trials in head and neck radiotherapy", [
    T("Epstein 2001 (North America)", "0.15% benzydamine rinse vs placebo, 4-8 times daily",
      "Randomised, double-blind, multicentre; 69 vs 76 patients with conventional RT, evaluated to 50 Gy.", 11550161, [
          "Erythema and ulceration about 30% lower (P = 0.006); ulcer-free more than 33% vs 18% (P = 0.037); systemic analgesics later (P &lt; 0.05).",
          "Not effective in 20 patients with accelerated RT (2.2 Gy per day or more)."], [RCT]),
    T("Rastogi 2017 (India)", "benzydamine plus saline vs saline, planned dose at least 60 Gy, with or without chemotherapy",
      "Randomised, four groups; 120 patients.", 27987094, [
          "RT alone: WHO grade 3 mucositis 36.4% vs 62.1% (p = 0.038).",
          "Chemoradiotherapy: 43.3% vs 64.3% (p = 0.091), not significant."], [RCT]),
    T("Kazemian 2009 (Iran)", "benzydamine vs placebo",
      "Randomised, double-blind; 100 patients, 19 excluded for non-use.", 19267733, [
          "Grade 3 or higher mucositis 43.6% vs 78.6% (P = 0.001)."], [RCT]),
    T("Other trials", "benzydamine vs placebo or an active rinse",
      "Three randomised trials.", [25471468, 28942587, 36947237], [
          "Sheibani 2015 (51 patients, placebo): lower mean score from week 4 (1.27 vs 1.81; P = 0.001).",
          "Chitapanarux 2018 (60 patients, platinum chemoradiotherapy, vs bicarbonate): lower total score (p &lt; 0.001); pain no different.",
          "Ameri 2023 (phase II): high-grade mucositis 63% with benzydamine vs 33% with a sumac and rose water rinse (OR 0.28, 95% CI 0.08-0.93)."], [PILOT]),
])

box(OM, "after:Tetracaine_(oral_gel)", "Lidocaine spray", [
    T("Upalananda 2026 (Thailand)", "2% lidocaine spray vs 2% viscous lidocaine during chemoradiotherapy",
      "Randomised, open label; 60 patients.", 41812712, [
          "Immediate pain relief no different; better symptom scores and preference with the spray."], [PILOT]),
])

box(OM, "after:Caphosol_(calcium_phosphate_mouth_rinse)", "Caphosol in head and neck radiotherapy", [
    T("Wong 2017 (UK)", "Caphosol plus oral care vs oral care alone, 7 weeks",
      "Phase III, 1:1; 215 patients, 210 analysed.", 27393218, [
          "Grade 3 or higher mucositis 64.1% vs 65.4% (p = 0.839); no benefit in dysphagia, pain or quality of life. Compliance was low."], [P3, NEG]),
    T("Lambrecht 2013 (Belgium)", "calcium phosphate rinse plus oral care vs oral care",
      "Randomised; 58 patients.", 23686379, [
          "Grade 3 mucositis 59% vs 71% (p = 0.25); severe pain 56% vs 52%. No benefit."], [RCT, NEG]),
    T("Rao 2014 (USA)", "Caphosol 4-10 times daily",
      "Single-arm phase II, 5 centres; 98 patients, 59 evaluable.", 24954065, [
          "All evaluable patients had WHO grade 2 or higher mucositis."], [SA2, NEG]),
], intro="The benefit in stem cell transplantation (above) was not reproduced in head and neck radiotherapy.")

box(OM, "after:Iseganan", "Other antimicrobials and sucralfate", [
    T("Antibiotic lozenges, pastilles or paste (polymyxin, tobramycin, amphotericin and similar)", "vs placebo during RT",
      "Five double-blind randomised trials, 77-275 patients.", [12351592, 8688343, 9179067, 12671696, 11380220], [
          "El-Sayed 2002 (NCIC phase III, 137 patients, bacitracin-clotrimazole-gentamicin): median time to severe mucositis 3.61 vs 3.96 weeks (P = .61).",
          "Symonds 1996 (275 patients): thick pseudomembranes 36% vs 48% (P = 0.118), primary endpoint not met; worst grade slightly better (P = 0.009).",
          "Okuno 1997 (112 patients): no difference on clinician scoring; patient-reported scores slightly better (P = 0.02).",
          "Stokman 2003 (65 patients) and Wijers 2001 (77 patients): no reduction in mucositis (Wijers p = 0.33)."], [RCT, NEG]),
    T("Sucralfate", "oral or mouthwash sucralfate vs placebo during RT",
      "Double-blind randomised trials.", [10562690, 9683362, 8113113, 8083112, 7718260, 9916664, 10889930], [
          "No benefit: Carter 1999 (102 patients), Lievens 1998 (83 analysed), Epstein 1994, Makkonen 1994 (40).",
          "Benefit in three small trials: Franzen 1995 (50 patients), Cengiz 1999 (28 patients) and Etiz 2000 (44 patients)."], [RCT, NEG]),
    E("Brilacidin rinse (phase II, USA)", "brilacidin 3 mg/ml vs water rinse three times daily with chemoradiotherapy", [
        "Randomised phase II; 61 patients, 46 analysed. " + a("https://clinicaltrials.gov/study/NCT02324335", "NCT02324335") + ", registry results.",
        "Severe mucositis in 9 of 21 vs 15 of 25 patients; no p value posted. No phase III trial found.",
    ], read=[("ClinicalTrials.gov results", "https://clinicaltrials.gov/study/NCT02324335")], tags=[RP2, "Registry results only"]),
])

box(OM, "after:Topical_Morphine", "Mucositis pain and neuropathic pain: systemic and topical analgesia", [
    T("OPTIMAL-HN (Zayed 2025, Canada)", "pregabalin, paracetamol and naproxen (opioid if needed) vs opioid alone for mucositis pain of 4/10 or more",
      "Randomised, open label, non-inferiority; 49 patients on curative RT or chemoradiotherapy.", 40054624, [
          "Mean pain in the last week of RT 4.9 vs 5.1 (non-inferiority p = 0.039; superiority p = 0.72). From enrolment to 6 weeks after RT better with the combination (p &lt; 0.001).",
          "One acute kidney injury in the combination arm, possibly drug-related. NCT04221165."], [RCT, NONINF]),
    T("Pregabalin for neuropathic pain after RT (Jiang 2019, China)", "flexible-dose pregabalin vs placebo for 16 weeks",
      "Randomised, double-blind, 4 centres; 128 patients with pain 4/10 or more.", 30457920, [
          "Pain reduction 2.44 vs 1.58 (adjusted difference 0.87, 95% CI 0.30-1.44; P = .003); at least 50% relief 29.7% vs 7.8% (P = .003)."], [RCT]),
    T("RELAX (Zuo 2025, China)", "ear vagus nerve stimulation vs sham for 7 days, both with pregabalin, neuropathic pain after RT",
      "Randomised phase II, sham-controlled; 116 patients.", 40697962, [
          "Pain reduction at day 7 2.43 vs 1.12 (difference 1.31, 95% CI 0.60-2.02; P = 0.00042). NCT05543239."], [RP2]),
    T("Preventive gabapentin", "gabapentin during chemoradiotherapy",
      "Four randomised trials and a systematic review (5 trials) with mixed results.", [40019561, 36736633, 32770612, 31869451, 26992271], [
          "Ma 2023 (phase II, 62 patients): adding venlafaxine 150 mg to gabapentin 3600 mg daily gave no benefit (pain 43 vs 45; P = .65).",
          "Smith 2020 (79 patients, vs usual care): less pain (P = .004). Kataoka 2016 (22 patients, 900 mg/day): no benefit.",
          "Hermann 2020 (60 patients): no opioid needed in 42% with 2700 mg/day vs 7% with 900 mg/day plus methadone (P = .002); quality of life better with methadone; pain no different.",
          "Only one of the five trials in the review showed a significant pain reduction."], [RCT]),
    T("Methadone vs fentanyl (Haumann 2018, Netherlands)", "first strong opioid for pain of 4/10 or more from RT",
      "Randomised, non-inferiority; 82 patients.", 28691202, [
          "Methadone non-inferior for pain at 1 and 3 weeks; for clinical success at 1 week only. Opioid escalation index lower with methadone at 5 weeks (1.50 vs 2.32; P = 0.013)."], [RCT, NONINF]),
    T("Morphine vs tricyclic antidepressant (Ehrnrooth 2001, Denmark)", "for mucositis pain not controlled by weak analgesics",
      "Randomised; 43 patients.", 11765070, [
          "Pain lower with morphine at one week (p = 0.01); 11 patients in the tricyclic arm needed added morphine, 8 managed without."], [PILOT]),
    T("Morphine mouthwash (Cerchietti 2002, Argentina)", "morphine vs lidocaine-diphenhydramine-antacid mouthwash during chemoradiotherapy",
      "Randomised; 26 patients.", 12412178, [
          "Severe pain 3.5 days shorter (P = 0.032) and less intense (P = 0.038) with morphine."], [PILOT]),
    T("Indomethacin spray (JORTC-PAL04, Japan)", "single dose vs placebo spray, mucositis pain from chemotherapy or RT",
      "Randomised, double-blind; 60 patients.", 33516927, [
          "Pain change at 30 minutes -1.85 vs -0.59 (difference -1.26, 95% CI -1.94 to -0.57); effect lasted 180 minutes."], [PILOT]),
    T("Methylene blue rinse (Rondelli 2026)", "for mucositis pain",
      "Meta-analysis of 6 studies, 432 patients; pooled change from baseline.", 41910280, [
          "Mean pain reduction 4.81 points of 10 (95% CI 4.05-5.57)."], [META]),
    T("Long-term opioid use (Desai 2026, USA)", "after definitive RT or chemoradiotherapy",
      "Single-institution cohort; 789 patients, October 2011 to December 2023.", 42821288, [
          "Still taking opioids at 3 months 70.0% and at 6 months 47.3%. Risk higher with opioid use before RT (adjusted OR 2.57) and in former smokers (1.55)."], [RETRO]),
])

box(OM, "after:Doxepin", "Doxepin: confirmatory phase III", [
    T("Alliance A221304 (USA)", "doxepin mouthwash 25 mg vs diphenhydramine-lidocaine-antacid vs placebo, single dose",
      "Phase III, 30 institutions; 275 patients on definitive RT with mucositis pain of 4/10 or more, November 2014 to May 2016. Primary endpoint: total pain reduction over 4 hours.", 30990550, [
          "Pain reduction 11.6 vs 11.7 vs 8.7 points: doxepin vs placebo 2.9 (95% CI 0.2-6.0; P = .02), lidocaine mixture vs placebo 3.0 (0.1-5.9; P = .004).",
          "Both differences are below the 3.5-point minimal clinically important difference set in the trial.",
          "Doxepin caused more drowsiness, bad taste and stinging."], [P3]),
], intro="In the first trial (N09C6, above) 155 patients were randomised.")

BOXES.append((OM, G("after:Guidelines", "MASCC/ISOO 2020 (current): oral mucositis in head and neck radiotherapy", [
    ("Oral care:", "protocols that combine several oral care measures are suggested for prevention. Bland rinses (saline, bicarbonate): no guideline possible, but considered harmless and useful for comfort. Dental assessment before treatment: expert opinion in favour.", "LoE III, suggestion"),
    ("Photobiomodulation, RT alone:", "intraoral low-level laser recommended for prevention, following one of the published protocols exactly; note on safety in oral cancer." + refs(gr(25704314, "Gautam 2015"), gr(21911312, "Carvalho 2011"), gr(24164228, "Oton-Leite 2013")), "LoE II, recommendation"),
    ("Photobiomodulation, chemoradiotherapy:", "intraoral low-level laser recommended for prevention, same conditions." + refs(gr(24044799, "Antunes 2013"), gr(21163585, "Gouvea de Lima 2012"), gr(22884841, "Gautam 2012")), "LoE I, recommendation"),
    ("Benzydamine, RT under 50 Gy:", "mouthwash recommended for prevention." + refs(gr(11550161, "Epstein 2001")), "LoE I, recommendation"),
    ("Benzydamine, chemoradiotherapy:", "mouthwash suggested for prevention." + refs(gr(27987094, "Rastogi 2017"), gr(28942587, "Chitapanarux 2018")), "LoE II, suggestion"),
    ("Oral glutamine, chemoradiotherapy:", "suggested for prevention, with caution because of higher mortality with parenteral glutamine in stem cell transplantation." + refs(gr(25351453, "Tsujimoto 2015")), "LoE II, suggestion"),
    ("Honey, RT or chemoradiotherapy:", "suggested for prevention." + refs(gr(18485252, "Rashad 2008"), gr(21636188, "Bardy 2012, negative"), gr(24221577, "Hawley 2014, negative")), "LoE II, suggestion"),
    ("Topical morphine 0.2%, chemoradiotherapy:", "suggested for mucositis pain." + refs(gr(12412178, "Cerchietti 2002"), gr(19827964, "Vayne-Bossert 2010")), "LoE III, suggestion"),
    ("Against:", "chlorhexidine for prevention during RT (LoE III, suggestion against); sucralfate for prevention or treatment of mucositis pain during RT (LoE II). Kept unchanged from 2014: recommendations against iseganan, PTA paste and lozenges, and BCoG lozenges." + refs(gr(7989938, "Foote 1994"), gr(14967419, "Trotti 2004"), gr(12671696, "Stokman 2003"), gr(12351592, "El-Sayed 2002")), "LoE II-III"),
    ("No guideline possible:", "zinc (2014 suggestion withdrawn), misoprostol (2014 suggestion against withdrawn), celecoxib, rebamipide; professional oral care.", ""),
], "Elad S, et al. MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy: " + c(32786044) + " Erratum: Cancer 2021;127(19):3700. LoE = level of evidence. The supporting papers are the main trials on this page; the guideline's own reference lists are in its section reviews. Read at: " + a(PMC + "PMC7540329", "full text (PMC)") + ". No later full MASCC/ISOO update was found up to December 2026.")))

BOXES.append((OM, G("after:Guidelines", "WALT 2022: photobiomodulation settings for oral mucositis", [
    ("Prevention, intraoral device:", "630-680 nm, 10-50 mW/cm2, 5.7 J/cm2 (as photon fluence at 650 nm) per field, 30 to 120 minutes before treatment.", "Expert consensus"),
    ("Treatment, intraoral device:", "same device settings, 11.4 J/cm2, 3-4 times a week for at least 15-20 sessions or until healing.", "Expert consensus"),
    ("Prevention, through the skin:", "800-1100 nm, 30-150 mW/cm2, 4.5 J/cm2 (as photon fluence at 810 nm) per field, 30 to 120 minutes before treatment.", "Expert consensus"),
    ("Treatment, through the skin:", "same device settings, 9 J/cm2, 3-4 times a week for at least 15-20 sessions or until healing.", "Expert consensus"),
], "World Association for Photobiomodulation Therapy position paper: " + c(36110957) + " Doses are given in the paper as photon fluence (p.J/cm2). Read at: " + a(PMC + "PMC9468822", "full text (PMC)") + ".")))

BOXES.append((OM, HTML("after:Guidelines", "<h4>Other guidance</h4><ul>"
    "<li><b>MASCC/ISOO mucositis assessment (2024)</b> -- international Delphi study, consensus on 91 of 100 statements. Example: WHO scale for clinician scoring of oral mucositis during chemotherapy (89.5% agreement), OMD/WQ questionnaire for patient reports in trials (93.3%). " + c(38933098) + "</li>"
    "<li><b>ESMO 2015</b> -- guideline on oral and gastrointestinal mucosal injury; text not open to us, so no recommendations are quoted. " + c(26142468) + "</li>"
    "<li><b>Chinese expert consensus (2025)</b> -- prevention and treatment of mucositis from radiotherapy and chemotherapy. " + c(40664676) + "</li>"
    "<li><b>NCCN</b> -- Head and Neck Cancers (Insights, version 2.2025) and Adult Cancer Pain (version 2.2025): " + c(39938471) + " " + c(40639401) + " Current versions: " + a("https://www.nccn.org/guidelines/category_1", "nccn.org") + "</li></ul>")))

# ===================================================================== Toxicity/Mucositis
box(TM, "top", "Incidence, burden and risk factors", [
    T("Trotti 2003", "incidence of mucositis in randomised trials of head and neck RT",
      "Systematic review: 33 randomised trials, 6181 patients (published 1996-1999).", 12742264, [
          "Any mucositis 80%; grade 3-4 34% with conventional RT vs 56% with altered fractionation.",
          "Admission for mucositis 16% overall, 32% with altered fractionation (three studies); RT interrupted or changed in 11% (five studies)."], [SYST]),
    T("Pooled prevalence, modern series", "mucositis after head and neck RT",
      "Two meta-analyses: Li 2025 (30 studies, 2005-2024) and Alnaeem 2026 (51 studies, 2019-2025).", [39277564, 42546465], [
          "Any mucositis 94% (95% CI 89-98) and 88.3% (73.9-95.3); severe mucositis 37% (29-45) and 39.5% (23.1-58.8).",
          "Risk factors (Li): chemotherapy, smoking, diabetes, oral pH 7.0 or lower, alcohol."], [META]),
    T("Roswell Park IMRT cohort (Iovoli 2023, USA)", "patient-reported mucositis during definitive or adjuvant IMRT",
      "Consecutive cohort, 2015-2022; 576 eligible patients, 80.6% with chemotherapy.", 37819659, [
          "Severe mucositis (patient-reported soreness score) 62.5%, any 98.6%; no difference between disease sites.",
          "With the highest score: feeding tube 21.6%, admission 28.4%, opioids 64.8%, median weight loss 7.7 kg."], [RETRO]),
    T("Elting 2008", "patient-reported mucositis, daily questionnaire",
      "Prospective cohort: 126 oral cavity or oropharynx and 65 larynx or hypopharynx patients.", 18973181, [
          "Grade 3-4 soreness 85% vs 77%: larynx and hypopharynx patients fared little better.",
          "Quality of life fell from 85.1 to 69.0 at week 6; analgesic use rose from 34% to 80% without adequate relief."], [PROSP]),
    T("Cetuximab vs cisplatin (Costa 2025)", "mucositis with RT plus cetuximab vs RT plus cisplatin",
      "Meta-analysis of 10 randomised trials, 4329 patients.", 41419646, [
          "Mucositis RR 1.15 (95% CI 1.03-1.29; p = 0.010) with cetuximab; moderate certainty.",
          "In the phase III trial of RT with or without cetuximab, cetuximab did not change grade 3-4 mucositis compared with RT alone, whatever the p16 status: " + c(27323346)], [META]),
    T("Anti-PD-1 treatment (Zou 2025, China)", "nasopharyngeal cancer, chemoradiotherapy with vs without anti-PD-1",
      "Multicentre retrospective cohort, 215 matched pairs; checked in 197 trial patients (CONTINUUM).", 40651471, [
          "Severe mucositis 42.8% vs 43.3%, no difference overall; higher risk under 45 years, after taxane-based induction or with a neutrophil-lymphocyte ratio of 2.5 or more."], [RETRO]),
    T("Smoking during RT (Invernizzi 2024, France)", "active smokers vs others",
      "Prospective cohort; 102 patients.", 38729039, [
          "Grade 3 or higher acute toxicity 64.3% vs 51.3% (p = 0.24). Predictors: chemotherapy (OR 5.04, 95% CI 1.64-15.52) and 2.12 Gy vs 2 Gy per fraction (OR 2.53, 1.09-5.90)."], [PROSP]),
    T("Genetic risk (Schack 2022)", "genome-wide association study, RT for larynx or pharynx cancer",
      "1183 Danish patients, replicated in 597 Dutch patients.", 35039627, [
          "One locus on chromosome 5 (rs1131769*C): pooled OR for mucositis 1.95 (95% CI 1.48-2.41)."], [REG]),
    T("Prediction models (Zhang 2025)", "models for severe mucositis",
      "Systematic review: 10 studies, 2881 patients, 14 models.", 41286948, [
          "AUC 0.657-0.942, but nine of ten studies at high risk of bias and only two externally validated."], [SYST]),
])

box(TM, "top", "Dose-volume relationship: oral cavity and oral mucosa", [
    T("Dean 2016 (UK)", "severe acute mucositis after head and neck RT, oral cavity contour",
      "NTCP modelling, 351 patients from six trials; penalised logistic regression, support vector and random forest models.", 27240717, [
          "Best model: AUC 0.71, internal validation only. Volumes of oral cavity receiving intermediate and high doses were associated with severe mucositis.",
          "The authors advise minimising those volumes rather than only the mean dose. They note that RTOG 0912, 0920 and 1216 set mean oral cavity limits between 30 and 50 Gy."], ["NTCP model"],
      full=[("full text (PMC)", PMC + "PMC5021201")]),
    T("EORTC 1219 validation (Sharabiani 2021)", "two published NTCP models tested in trial patients",
      "External validation; 169 patients, accelerated chemo-IMRT.", 33872641, [
          "Grade 3 mucositis 35.5%; AUC 0.67; good calibration between 20% and 40% risk."], ["NTCP model"]),
    T("Li 2017 (China)", "grade 3 or higher mucositis, nasopharyngeal cancer, chemo-IMRT",
      "Prospective contouring, 92 patients; oral cavity contour vs mucosal surface contour.", 28738294, [
          "Grade 3 or higher in 20.7%. Best predictors: V30Gy of the oral cavity contour (AUC 0.753; cut-off 73.155%) and V50Gy of the mucosal surface (AUC 0.714; cut-off 14.32%).",
          "The simpler oral cavity contour predicted as well as the mucosal surface."], [PROSP]),
    T("Bansal 2023 (India)", "grade 3 or higher mucositis, oropharyngeal cancer, VMAT",
      "Prospective; 52 patients.", 36546704, [
          "Grade 3 or higher in 57.6%. Oral mucosa V30Gy was the independent dosimetric factor (over 53.35%; P = 0.005); ROC cut-off 46.23% (AUC 0.770)."], [PROSP]),
    T("Mazzola 2016 (Italy)", "grade 2 or higher mucositis, oral cavity and oropharynx, VMAT",
      "50 patients.", 25920015, [
          "Linked with whole oral mucosa mean dose of 50 Gy or more and maximum 65 Gy or more; for mucosa outside the PTV V45Gy over 40%, V50Gy over 30%, V55Gy over 20%."], [RETRO]),
    T("Lozano-Borbalas 2025 (Spain)", "grade 3 mucositis in a melatonin gel trial",
      "Subgroup analysis; 54 patients, IMRT 66-69.96 Gy with cisplatin or cetuximab.", 41333216, [
          "Associated with oral mucosa V35Gy over 70% (p = 0.007), median dose 56.6 Gy (p = 0.02), oropharyngeal site (p = 0.03) and cetuximab (p = 0.01)."], [RETRO]),
    T("Tang 2026 (China)", "any mucositis during IMRT",
      "Prospective cohort; 134 patients, mucositis in 79.9%.", 42531970, [
          "Mean cumulative oral dose was the only independent factor: OR 1.105 per Gy (95% CI 1.016-1.203)."], [PROSP]),
    T("Yahya 2016 (UK)", "duration of grade 3 mucositis, oropharyngeal IMRT",
      "66 patients; four ways of contouring the oral mucosa.", 27593973, [
          "No dose parameter (mean dose, V30 to V55) correlated with duration of grade 3 mucositis or of strong opioid use."], [PROSP, NEG]),
    T("UPGRADE-RT, mucosa analysis (Netherlands)", "elective neck 43 Gy vs 50 Gy, accelerated RT alone",
      "Secondary analysis of a phase III trial; 295 evaluable patients.", 41057084, [
          "Mean dose of 45 Gy or more to the pharyngeal mucosa: grade 3 or higher mucositis RR 1.41 (95% CI 1.17-1.70), tube feeding RR 3.61 (1.72-7.57).",
          "Tube feeding less with 43 Gy (RR 0.56, 0.32-0.98)."], [P3]),
], intro="We found no randomised trial of an oral mucosa dose limit against standard planning with mucositis as the endpoint. The thresholds below come from small series and differ between studies.")

box(TM, "top", "Contouring the oral mucosa and mucosa-sparing planning", [
    T("Oral mucosa contouring (Dean 2015 and 2016, UK)", "mucosal surface contour vs solid oral cavity contour",
      "Method paper (11 patients) and atlas-based automation (46-patient atlas, 10 test patients).", [25779721, 26970676], [
          "No standard method existed. Automatic mucosal contours differed from manual ones by at most 8% in volume at any dose level, but from the solid oral cavity contour by about 28%."], ["Method"]),
    T("AIRO review (De Sanctis 2019, Italy)", "mucosa-sparing IMRT",
      "Systematic review.", 31112879, [
          "Dose to the oral mucosa should be as low as possible without losing target coverage, but mucosa sparing cannot be called a standard, mainly because contours vary so much."], [SYST]),
    T("Sanguineti 2006 (USA)", "IMRT with vs without a 30 Gy dose objective on mucosa outside the PTV",
      "Planning study; 5 early oropharyngeal cancers.", 17011465, [
          "The objective cut the mucosal volume above the 30 Gy-equivalent level by about 20% and above the 70 Gy-equivalent level by about 12%. Without it, IMRT exposed more mucosa than three-field RT."], ["Planning study"]),
    T("Intraoral stents and retraction devices", "effect on mucositis",
      "Two randomised phase II trials and one meta-analysis.", [43126060, 40840174, 33879318], [
          "Prayongrat 2027 (Thailand, 66 patients, digital stent vs none): mean oral cavity dose 48.3 vs 55.3 Gy (p = 0.049), but grade 2 or higher mucositis 67.7% vs 57.6% (p = 0.447).",
          "GUARD (Germany, 34 randomised, 29 evaluable, 3D-printed retraction device vs standard splint): grade 3 mucositis in displaced tissue 0 of 13 vs 9 of 16 (p &lt; 0.001). NCT04454697.",
          "Meta-analysis 2022 (9 studies, 251 patients): stents reduced mucositis (P &lt; .001); the authors point to flaws in the studies."], [RP2]),
], intro="")

box(TM, "top", "Radiotherapy technique, fractionation and timing", [
    T("Protons vs IMRT, one-sided postoperative RT (Dee 2026, USA)", "60 Gy in 30 fractions with protons or IMRT",
      "Randomised phase II, multicentre; 98 analysable (54 vs 44). Primary endpoint: acute grade 2 or higher oral mucositis.", 42690689, [
          "Grade 2 or higher mucositis 7.4% vs 22.7% (P = 0.03); dysgeusia 9.3% vs 31.8% (P = 0.005); dermatitis and dysphagia similar.",
          "Median follow-up 27.2 months; tumour control no different. NCT02923570."], [RP2]),
    T("Proton dose limits (Cartechini 2026, USA)", "mucositis with IMPT (79 patients) vs VMAT (94 patients)",
      "Retrospective, with microdosimetry.", 41946421, [
          "Any mucositis 56% vs 84%; grade 2-3 33% vs 68%. Oral cavity dose limits for protons came out lower than for photons."], [RETRO]),
    T("Six vs five fractions a week", "accelerated vs conventional RT alone",
      "DAHANCA 6 and 7 (1476 patients, 66-68 Gy) and IAEA-ACC (908 randomised, 66-70 Gy).", [22398313, 20382075], [
          "DAHANCA: peak incidence of mucositis 53% vs 33% with six fractions; all acute reactions healed within three months; late effects not increased.",
          "IAEA-ACC: confluent mucositis in 45 vs 22 patients (risk estimate 2.15, 95% CI 1.27-3.35)."], [P3]),
    T("Hypofractionation (de Vasconcellos Ferreira 2023, Brazil)", "55 Gy in 4 weeks vs 66-70 Gy in 6-7 weeks",
      "Prospective observational study, not randomised; 66 patients.", 36890527, [
          "More frequent (p &lt; 0.01) and more severe (p &lt; 0.05) mucositis at the end of the short schedule; candidiasis and quality of life no different."], [PROSP]),
    T("Time of day", "morning vs afternoon or evening RT",
      "Three randomised trials.", [18805649, 19412843, 37537945], [
          "NCIC HN3 (Canada, 216 patients, RT alone): grade 3 or higher mucositis 52.9% (morning) vs 62.4% (afternoon), p = 0.17; less weight loss at 5 months with morning RT.",
          "Goyal 2009 (India, 212 patients): grade 3-4 26% vs 38% (p = 0.08).",
          "Lv 2023 (China, 82 nasopharyngeal cancers, noon vs night): grade 3 22.0% vs 65.9% (p &lt; 0.001)."], [RCT]),
    T("Humidification, TROG 07.03 RadioHUM (Australia and New Zealand)", "home humidifier vs standard care during RT",
      "Phase III; 210 patients, 2007-2011.", [24521675, 29224827], [
          "Primary endpoint (area under the curve for clinical mucositis grade 2 or higher) not different; fewer days in hospital (P = .017).",
          "Only 42% met the compliance benchmark; in them less functional mucositis (P = .009) and fewer feeding tubes (P = .04). A 39-patient dosimetric subset analysis (2017) pointed the same way."], [P3]),
    T("Treatment breaks (Russo 2008)", "why mucositis matters for tumour control",
      "Narrative review.", 18701763, [
          "Ulcerative mucositis is a main cause of unplanned breaks, and longer overall treatment time lowers local control and survival."], ["Review"]),
])

# ===================================================================== HN-supportive_care: Candidiasis
box(SC, "after:Candidiasis", "Antifungal prophylaxis and treatment during radiotherapy", [
    T("Ramirez-Carmona 2023", "fluconazole prophylaxis during chemotherapy, RT or immunotherapy",
      "Systematic review and meta-analysis; 24 studies.", 37199283, [
          "Oral fungal disease RR 0.30 (95% CI 0.16-0.55) vs placebo in randomised trials; RR 0.19 (0.09-0.43) vs amphotericin B or nystatin.",
          "No effect on treatment discontinuation or fungal deaths; certainty low to very low."], [META]),
    T("Cochrane review, prevention (Clarkson 2007)", "antifungal prophylaxis, all cancer treatments",
      "28 trials, 4226 patients.", 17253497, [
          "Absorbed drugs (such as fluconazole) RR 0.47 (95% CI 0.29-0.78) for oral candidiasis; no significant benefit from drugs that are not absorbed."], [META]),
    T("Ueangphairot 2025 (Thailand)", "fluconazole 100 mg daily vs placebo during chemoradiotherapy",
      "Randomised, double-blind; 78 patients. Primary endpoint: grade 2 or higher mucositis.", 39651788, [
          "Less grade 2 or higher mucositis at week 7 (p = 0.039) and fewer positive Candida cultures at weeks 4 (p = 0.024) and 7 (p = 0.029).",
          "An erratum was published (Head Neck 2026;48(11):3227); its content could not be read."], [RCT]),
    T("Koc 2003 (Turkey)", "fluconazole 100 mg daily from fraction 6 vs fluconazole only when candidiasis appears",
      "Randomised, double-blind; 80 patients, 74 evaluated, over 60 Gy.", 12629054, [
          "Clinical candidiasis 8.1% vs 37.8% (P = 0.005); median dose at onset 42 Gy vs 28 Gy. RT was interrupted in every patient with candidiasis."], [RCT]),
    T("Non-randomised prophylaxis studies", "fluconazole 100 mg daily or miconazole buccal tablets",
      "Two fluconazole studies and one miconazole phase II study with control groups that were not randomised.", [9916467, 15947956, 35715518], [
          "Mucke 1998 (50 vs 50 historical controls): Candida stomatitis 0 vs 40%; treatment interruption 0 vs 14%.",
          "Nicolatou-Galitis 2006 (34 vs 29): candidiasis 0 vs 34.5% (p = 0.001); severe mucositis 14.7% vs 44.8% (p = 0.018).",
          "Miconazole mucoadhesive tablets 2022 (18 vs 144 historical controls): candidiasis 5.6% vs 29.9%."], ["Not randomised"]),
    T("Treatment: fluconazole vs amphotericin B (2002)", "fluconazole suspension 50 mg once daily vs amphotericin B 0.5 g three times daily, 7-14 days",
      "Randomised, multicentre; 243 evaluable head and neck cancer patients with candidiasis.", 12076696, [
          "Clinical cure and improvement equivalent; mycological cure 48% vs 35%."], [RCT]),
    T("Cochrane review, treatment (Worthington 2010)", "antifungals for established oral candidiasis in cancer patients",
      "10 trials, 940 patients.", 20614427, [
          "Absorbed drugs eradicated candidiasis more often than non-absorbed drugs (RR 1.29, 95% CI 1.09-1.52), but the evidence was judged insufficient for any single agent."], [META]),
    T("Probiotics (Doppalapudi 2020, India)", "probiotic vs topical antifungal vs both, just after head and neck RT",
      "Randomised; 86 patients analysed.", 32719253, [
          "Salivary Candida counts fell in all three groups; laboratory endpoint only."], [PILOT]),
], intro="The original entry on Loramyc (Bensadoun 2007) is a trial of <b>treatment</b>: miconazole buccal tablet vs miconazole gel for 14 days in patients who had candidiasis. It had no placebo arm and did not test prophylaxis.")

box(SC, "after:Candidiasis", "How often candidiasis occurs", [
    T("Lalla 2010", "clinical oral fungal infection in cancer treatment",
      "Systematic review.", 20449755, [
          "7.5% before, 39.1% during and 32.6% after treatment. Head and neck RT and chemotherapy were independent risk factors."], [SYST]),
    T("CANDIDOSCOPE (France)", "oropharyngeal candidiasis in treated cancer patients",
      "Prevalence study; 2042 patients.", 20594986, [
          "9.6% overall (95% CI 8.4-11.0), 22.0% with chemoradiotherapy. Compliance 88.2% with once-daily miconazole tablets vs 40% with amphotericin B and 18.8% with nystatin rinses."], [PROSP]),
    T("Expert review (Bensadoun 2011)", "candidiasis in head and neck RT",
      "Narrative review by an international group.", 21479787, [
          "Local treatment first for mild disease; systemic treatment for severe infection or high-risk immunosuppression."], ["Review"]),
])

# ===================================================================== HN-supportive_care: Radiation dermatitis
box(SC, "after:Radiation_dermatitis", "Topical steroids", [
    T("J-SUPPORT 1602 TOPICS (Yokota 2021, Japan)", "topical steroid vs placebo from grade 1 dermatitis or 30 Gy, on top of gentle washing and moisturising",
      "Phase III, double-blind; 211 enrolled, 203 in the intention-to-treat analysis; bilateral neck RT 66 Gy or more with cisplatin. Blinded central photo review.", 34102298, [
          "Grade 2 or higher dermatitis 73.3% vs 80.4% (P = .23): primary endpoint not met.",
          "Grade 3 or higher 13.9% vs 25.5% (P = .034). Local infection and treatment compliance no different."], [P3]),
    T("Menon 2021 (India)", "0.1% betamethasone valerate cream once daily vs best supportive care",
      "Phase III, open label; 150 patients.", 32853709, [
          "Grade 2 or higher 33.3% vs 50.7% (P = .032); grade 3 20% vs 24% (P = .554)."], [P3]),
    T("Gluszak 2026", "topical steroids in head and neck RT",
      "Meta-analysis of 3 randomised trials, 459 patients, with trial sequential analysis.", 42072482, [
          "Grade 2 or higher RR 0.87 (95% CI 0.60-1.27); grade 3 or higher RR 0.81 (0.22-3.06): not significant."], [META]),
    T("Tam 2023", "topical steroids, all sites (mostly not head and neck)",
      "Meta-analysis of 10 randomised trials, 1041 patients.", 37280403, [
          "Moist desquamation OR 0.34 (95% CI 0.25-0.47); betamethasone OR 0.29, mometasone OR 0.39."], [META]),
    T("Liao 2019 (China)", "mometasone on one side of the neck, nothing on the other",
      "Randomised, self-controlled; 41 patients, bilateral neck RT.", 31876704, [
          "Lower dermatitis score below 60 Gy (P = .01), no difference at 60 Gy or more (P = .699); less itch and pain."], [PILOT]),
], intro="The RTOG 99-13 trolamine trial (547 patients, no benefit) and trials in breast cancer belong to the " + wiki("Skin_care", "Skin care page") + ".")

box(SC, "after:Radiation_dermatitis", "Film dressings and film-forming gels", [
    T("StrataXRT (Chan 2019, Australia)", "silicone film-forming gel vs sorbolene",
      "Randomised, single-blind, superiority; 197 patients.", 31445838, [
          "End of RT: grade 2 80% vs 91%, grade 3 28% vs 45%; adjusted for cetuximab, risk ratio 0.876 (95% CI 0.778-0.987) for grade 2 and 0.648 (0.442-0.947) for grade 3.",
          "Patient-reported outcomes no different."], [RCT]),
    T("Mepitel Film: meta-analysis (Lee 2023)", "vs sorbolene, trolamine (Biafine) or mometasone in head and neck RT",
      "Meta-analysis; 3 randomised trials (2018-2020).", 37594538, [
          "Per protocol (two trials): grade 2-3 dermatitis OR 0.24 (95% CI 0.09-0.65); moist desquamation OR 0.21 (0.10-0.46).",
          "No advantage over mometasone. Itch and poor adherence were problems."], [META]),
    T("RAREST-01 (Germany)", "Mepitel Film vs standard care, chemoradiotherapy or RT",
      "Randomised, multicentre; stopped early because 13 of 28 patients did not tolerate the film.", 31431372, [
          "Grade 2 or higher dermatitis 34.8% vs 35.7% at 50 Gy and 65.2% vs 59.3% at 60 Gy. NCT03047174."], [RCT, NEG]),
    T("Wooding 2018 (New Zealand and China)", "Mepitel Film vs cream on two halves of the neck",
      "Within-patient randomisation; 36 recruited, 33 evaluable.", 29072852, [
          "Overall skin reaction score 27-29% lower and moist desquamation 28-37% lower under the film; poor adhesion over beard stubble."], [PILOT]),
])

box(SC, "after:Radiation_dermatitis", "Other topical agents, photobiomodulation and nursing care", [
    T("Fullerene cream (Liu 2026, China)", "fullerene vs trolamine cream three times daily",
      "Randomised phase II, double-blind; 132 patients.", 41861269, [
          "Grade 2 or higher dermatitis 34.8% (95% CI 24.5-46.9) vs 83.3% (72.6-90.4). Single centre."], [RP2]),
    T("DERMISHEAD (Robijns 2021, Belgium)", "photobiomodulation twice weekly vs placebo",
      "Randomised, placebo-controlled; 46 patients.", 33711412, [
          "Grade 2-3 dermatitis reduced by 49% at the end of RT. Several letters to the editor about the trial followed (2021-2022)."], [RCT]),
    T("Photobiomodulation: meta-analysis (Lin 2025)", "breast and head and neck cancer",
      "8 studies, 5 randomised.", 39426526, [
          "Grade 2-3 dermatitis risk difference -0.36 (95% CI -0.53 to -0.19); heterogeneity high (I2 85%)."], [META]),
    T("Topical prevention: network meta-analysis (Kao 2022)", "head and neck RT",
      "Randomised trials, 1304 patients.", 35478163, [
          "Only olive oil was better than usual care (OR 0.18, 95% CI 0.03-0.95)."], [META]),
    T("Aloe vera (Tungkasamit 2022, Thailand)", "aloe vera gel vs placebo gel, chemoradiotherapy",
      "Randomised, double-blind, multicentre; 120 patients.", 35767935, [
          "Median skin score no different; moderate to severe erythema at week 6 24.1% vs 42.6% (p = 0.038). No preventive effect."], [RCT]),
    T("Agents without proven benefit in head and neck RT", "vs placebo or usual care",
      "Four randomised trials.", [29280453, 39032836, 31146741, 32791985], [
          "RGTA OTD70DERM (GORTEC 2009-01, 76 patients, RT with cetuximab, placebo-controlled): grade 2 or higher 81% vs 80% (P = .9).",
          "Chamomile liposomal gel (2024, 60 patients): dry desquamation 76.9% vs 88.9% (p = 0.43). NS-21 cream (2019, 30 patients) and Xonrid (2020, 40 head and neck patients): no significant effect."], [RCT, NEG]),
    T("Esomeprazole cream (Maham 2026, Iran)", "2% cream vs placebo",
      "Randomised; 36 patients.", 42235619, [
          "Less severe and later dermatitis; quality of life unchanged."], [PILOT]),
    T("Bacterial decolonisation (Kost 2023, USA)", "nasal mupirocin and chlorhexidine wash vs usual care",
      "Randomised phase II/III; 77 patients completed RT, but only 2 had head and neck cancer.", 37140904, [
          "Moist desquamation or worse 0 vs 23.7% (P = .001). A breast cancer result: no conclusion for the neck."], [RCT]),
    T("Moist desquamation: dressings", "hydrogel vs dry dressing or gentian violet, mixed sites",
      "Two randomised trials with opposite results.", [17363185, 18666721], [
          "Macmillan 2007 (357 randomised, 100 with moist desquamation): slower healing with hydrogel than with dry dressings (HR 0.64, 95% CI 0.42-0.99).",
          "Gollins 2008 (30 patients): faster healing with hydrogel than with gentian violet (HR 7.95, 2.20-28.68)."], [RCT]),
])

box(SC, "after:Radiation_dermatitis", "Cetuximab and dose to the skin", [
    T("Bonomo 2017", "severe skin toxicity with RT plus cetuximab",
      "Systematic review: 48 studies, 2152 patients.", 29198343, [
          "Mean grade 3-4 radiation dermatitis 32.5% (95% CI 28.5-36.5); acneiform rash 13.4% (11.2-15.6)."], [SYST]),
    T("Studer 2011 (Switzerland)", "IMRT with cetuximab vs with cisplatin",
      "Prospectively scored cohorts, 99 vs 99 patients.", 20732757, [
          "Grade 3-4 dermatitis 34% vs 3% (p &lt; 0.01); more severe with a larger skin area at high dose."], [RETRO]),
    T("Skin dose predictors", "grade 3 or higher dermatitis with IMRT",
      "Two cohorts: Bonomo 2020 (90 patients, Italy) and Kawamura 2019 (101 patients, Japan).", [31682308, 30665451], [
          "Bonomo: best cut-offs 19.9 cc at 50 Gy and 5.8 cc at 60 Gy in a ring 2 mm below the skin, but weak (AUC 0.61).",
          "Kawamura: V60Gy at 5 mm depth, with chemotherapy, age and body mass index, separated groups with 0, 20.5% and 58.6% grade 3 dermatitis."], [RETRO]),
    T("Wound care team and alginate dressings (Bonomo 2019, Italy)", "RT with cetuximab, before vs after a standard protocol",
      "Retrospective; 51 patients.", 30569265, [
          "Mean RT interruption 8.42 vs 0.86 days (p &lt; 0.0001)."], [RETRO]),
], intro="The only randomised trial found that was dedicated to radiotherapy with cetuximab (GORTEC 2009-01, above) was negative.")

BOXES.append((SC, G("after:Radiation_dermatitis", "MASCC 2023: acute radiation dermatitis", [
    ("Prevention, recommended (consensus):", "mometasone (94.12%), betamethasone (96.97%), Hydrofilm (93.94%), olive oil (78.79%)." + refs(gr(34102298, "Yokota 2021"), gr(32853709, "Menon 2021"), gr(31876704, "Liao 2019")), "at least 75% agreement"),
    ("Prevention, recommended in breast cancer only:", "Mepitel Film (76.47%) and photobiomodulation (79.41%).", "at least 75% agreement"),
    ("Mepitel Film in head and neck cancer:", "no recommendation; agreement 73.53%, just under the threshold." + refs(gr(31431372, "RAREST-01"), gr(29072852, "Wooding 2018")), "near-consensus"),
    ("Photobiomodulation in head and neck cancer:", "no recommendation (26.47% in favour)." + refs(gr(33711412, "Robijns 2021")), "no consensus in favour"),
    ("StrataXRT:", "no recommendation for prevention (33.33% in favour)." + refs(gr(31445838, "Chan 2019")), "no consensus"),
    ("Silver sulfadiazine:", "no recommendation for prevention (72.73%).", "near-consensus"),
    ("Trolamine (Biafine):", "not recommended for prevention (97.06%) or treatment (96.97%)." + refs(gr(16648511, "RTOG 99-13")), "consensus against"),
    ("Treatment, recommended:", "Mepilex Lite dressings (84.85%).", "at least 75% agreement"),
], "Behroozian T, et al. Four-round Delphi consensus of 42 experts on the evidence to January 2023: " + c(36990615) + " Systematic review behind it: " + c(37181415) + " Read at: "
   + a("https://documentserver.uhasselt.be/handle/1942/39872", "accepted manuscript (Hasselt University repository)") + "; " + a("https://pubmed.ncbi.nlm.nih.gov/36990615/", "PubMed abstract") + ".")))

BOXES.append((SC, G("after:Radiation_dermatitis", "MASCC oncodermatology practice statements 2025 and 2026", [
    ("Film dressings (2025):", "Mepitel Film and Hydrofilm recommended for prevention in breast cancer and in selected patients with head and neck cancer; choice depends on anatomy, tolerance and resources." + refs(gr(37594538, "Lee 2023")), "Expert consensus"),
    ("Film-forming gels (2026):", "recommended for patients at considerable risk of high-grade dermatitis, above all where the skin contour is irregular, as in head and neck cancer. StrataXRT has the strongest evidence." + refs(gr(31445838, "Chan 2019")), "Expert consensus"),
], c(41331135) + " " + c(42831962) + " These statements go further than the 2023 Delphi consensus. Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/41331135/", "PubMed abstract 2025") + "; " + a("https://pubmed.ncbi.nlm.nih.gov/42831962/", "PubMed abstract 2026") + " (abstracts only).")))

BOXES.append((SC, HTML("after:Radiation_dermatitis", "<h4>Other guidance</h4><ul>"
    "<li><b>ONS 2020</b> -- eight recommendations by GRADE; aloe vera and oral curcumin only within trials; suggestions against emu oil, calendula and non-steroidal interventions (abstract only). " + c(33063779) + "</li>"
    "<li><b>Chinese guideline 2023</b> -- prevention and treatment of radiation dermatitis. " + c(40337200) + "</li>"
    "<li><b>Radiotherapy with cetuximab</b> -- expert proposals for grading and management from 2011; no newer dedicated guideline found. " + c(21606209) + " " + c(21878428) + "</li></ul>")))

PM = "https://pubmed.ncbi.nlm.nih.gov/"

NAMES = {
    OM: ["Pedroso 2026 and Shen 2024 (photobiomodulation meta-analyses)", "Hu 2026 (LED device)", "Antunes 2013/2017", "Legoute 2019", "ROMAN (avasopasem)", "mupirocin decolonisation (Liao 2025)",
         "probiotics (Gao 2026, Sharma 2012)", "Huang 2019 (glutamine)", "zinc meta-analyses 2026", "DOM-INNATE (dusquetide)", "Min 2026 (dentist-led education)", "Wei 2025 (Episil)",
         "Wong 2017 (Caphosol)", "Cochrane 2017 (palifermin)", "Epstein 2001 and Rastogi 2017 (benzydamine)", "Bardy 2012 and Hawley 2014 (manuka honey)", "OPTIMAL-HN", "Alliance A221304", "MASCC/ISOO 2020", "WALT 2022"],
    TM: ["Trotti 2003", "Iovoli 2023", "Dean 2016 NTCP", "UPGRADE-RT mucosa analysis", "Dee 2026 (protons vs IMRT)", "DAHANCA 6 and 7", "NCIC HN3 (time of day)", "TROG 07.03 RadioHUM", "GUARD (retraction device)"],
    SC: ["Ramirez-Carmona 2023 (fluconazole)", "Koc 2003", "J-SUPPORT 1602 TOPICS", "Menon 2021 (betamethasone)", "StrataXRT (Chan 2019)", "RAREST-01", "Liu 2026 (fullerene)", "DERMISHEAD", "GORTEC 2009-01", "MASCC 2023, 2025 and 2026"],
}

UNREADABLE = [
    "ESMO 2015 mucosal injury guideline (PMID 26142468): no abstract in PubMed and no open text found, so no recommendations are quoted.",
    "MASCC/ISOO 2020 Supporting Table 1 (guidelines carried over unchanged from 2014): not part of the PMC text; the carried-over items named in the main text are used.",
    "Betamethasone ointment trial (Soutome, ASCO 2026): the ASCO page did not load; figures from a news report (OncoDaily), tagged as congress report.",
    "Erratum of the fluconazole trial (Head Neck 2026;48(11):3227, PMID 42683661): PubMed gives no text.",
    "MASCC 2025 and 2026 dermatitis practice statements, ONS 2020: abstracts only.",
    "CeHNeck: no trial record or paper with this name was found in PubMed.",
]

NO_RESULTS = [
    "KEVLARx, RRx-001 phase IIb (NCT05966194): active, not recruiting, 216 patients, primary completion July 2027; read at ClinicalTrials.gov.",
    "BMX-001 placebo-controlled trial (NCT06532279): recruiting, 98 patients planned; read at ClinicalTrials.gov.",
    "Clonidine buccal tablet phase IIb/III (NCT04648020): terminated after interim analysis (15% difference not reached); no results posted.",
    "DOM-INNATE, dusquetide phase III (NCT03237325): completed 2020, results only in the registry, no paper found.",
    "Brilacidin phase II (NCT02324335): completed, results only in the registry; no phase III found.",
]

ERRORS = [
    "HN-supportive_care, Candidiasis, Loramyc: the heading says 'placebo vs. prophylactic miconazole'. The paper cited (Bensadoun, Cancer 2008;112:204-11) is a treatment trial in patients with candidiasis: miconazole 50 mg buccal tablet vs miconazole gel for 14 days, no placebo, no prophylaxis. " + PM + "18044772/",
    "HN-supportive_care, Candidiasis, Genoa (Corvo 2008): the original gives mean RT duration fluconazole 39.9 vs placebo 43.5 days. The abstract gives 43.5 and 39.9 days 'respectively in the two groups', in the order fluconazole, placebo (P = 0.027), so the figures are swapped. " + PM + "18419630/",
    "Supportive_care/Oral_mucositis, Iseganan (Trotti 2004): the original says 'Some benefit for nausea'. The abstract reports nausea as the only adverse event that was more frequent with iseganan (51% vs 42% placebo vs 46% standard care). " + PM + "14967419/",
    "Supportive_care/Oral_mucositis, N09C6: the original says 140 eligible patients; the paper reports 155 randomised (a difference in definition, not necessarily an error). " + PM + "24733799/",
]

CONSTRAINTS = [
    ("Oral cavity (point dose)", "Duration of mucositis", "Under 32 Gy: grade 1 or less for up to 1 week; over 39.1 Gy: mucositis for 3 weeks or more (12 patients)", a(PM + "18417299/", "Narayan 2008")),
    ("Oral cavity (mean dose)", "Severe mucositis; limit used in trial protocols", "Mean dose limits between 30 and 50 Gy in RTOG 0912, 0920 and 1216; volumes at intermediate and high dose predicted severe mucositis (NTCP model AUC 0.71)", a(PMC + "PMC5021201", "Dean 2016")),
    ("Oral cavity contour", "Grade 3 or higher mucositis, nasopharynx, chemo-IMRT", "V30Gy cut-off 73.155% (AUC 0.753)", a(PM + "28738294/", "Li 2017")),
    ("Oral mucosal surface", "Grade 3 or higher mucositis, nasopharynx, chemo-IMRT", "V50Gy cut-off 14.32% (AUC 0.714)", a(PM + "28738294/", "Li 2017")),
    ("Oral mucosa", "Grade 3 or higher mucositis, oropharynx, VMAT", "Risk factor V30Gy over 53.35%; ROC cut-off 46.23% (AUC 0.770)", a(PM + "36546704/", "Bansal 2023")),
    ("Oral mucosa (whole)", "Grade 2 or higher mucositis, VMAT", "Mean dose 50 Gy or more; maximum dose 65 Gy or more", a(PM + "25920015/", "Mazzola 2016")),
    ("Oral mucosa outside the PTV", "Grade 2 or higher mucositis, VMAT", "V45Gy over 40%, V50Gy over 30%, V55Gy over 20%", a(PM + "25920015/", "Mazzola 2016")),
    ("Oral mucosa", "Grade 3 mucositis, IMRT with cisplatin or cetuximab", "V35Gy over 70%; median dose 56.6 Gy", a(PM + "41333216/", "Lozano-Borbalas 2025")),
    ("Oral cavity (mean dose)", "Any mucositis, IMRT", "Odds ratio 1.105 per Gy (95% CI 1.016-1.203)", a(PM + "42531970/", "Tang 2026")),
    ("Pharyngeal mucosa (mean dose)", "Grade 3 or higher mucositis; tube feeding", "45 Gy or more: RR 1.41 (95% CI 1.17-1.70) and 3.61 (1.72-7.57)", a(PM + "41057084/", "UPGRADE-RT 2025")),
    ("Anterior mandible", "Anterior oral mucositis, IMRT", "Dose over 34 Gy", a(PM + "18455324/", "Rosenthal 2008")),
    ("Skin ring 2 mm below the surface", "Grade 3-4 dermatitis", "19.9 cc at 50 Gy; 5.8 cc at 60 Gy (AUC 0.61)", a(PM + "31682308/", "Bonomo 2020")),
]

