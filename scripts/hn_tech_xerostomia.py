"""Xerostomia and salivary gland protection in head and neck radiotherapy (December 2026 update boxes).

Pages: Toxicity/Parotid (dose-response, NTCP, salivary-sparing radiotherapy, gland transfer) and HN-supportive_care, section Xerostomia
(guideline, drugs, acupuncture, electrostimulation, photobiomodulation, topical products, stem cells, gene therapy, radiation caries).
Sources read 26 December 2026 through PubMed, PMC, ClinicalTrials.gov and the web; quotes for figures that are not in the abstracts are in
/home/claude/work/notes/hn_tech_xerostomia.md. CIT holds the citations as PubMed prints them.
"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF


def W(page, label):
    """wiki() with a plain "&" in the address, as the page paths have it."""
    return wiki(page, label).replace("&amp;", "&")


PAR = "Toxicity/Parotid"
SUP = "HN-supportive_care"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
P3 = "Randomised phase III"
RCT = "Randomised"
SRCT = "Small randomised trial"
PROSP = "Prospective cohort"
SYST = "Systematic review"
P1 = "Phase I"
MODEL = "NTCP model"
TECH = W("Head_&_Neck/RT_Technique", "RT technique")
PROT = W("Head_&_Neck/Protons", "Protons")
NPC = W("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage")
PARP = wiki("Toxicity/Parotid", "Parotid toxicity")

# pmid: (title, authors, first author, journal, year, volume(issue):pages, doi)
CIT = {
    "7852133": ("Oral pilocarpine for radiation-induced xerostomia: integrated efficacy and safety results from two prospective randomized clinical trials", "Rieke JW, Hafermann MD, Johnson JT, et al", "Rieke", "Int J Radiat Oncol Biol Phys", 1995, ";31(3):661-9", "10.1016/0360-3016(94)00361-N"),
    "8001064": ("Caries incidence, salivary flow rate and efficacy of fluoride gel treatment in irradiated patients", "Spak CJ, Johnson G, Ekstrand J", "Spak", "Caries Res", 1994, ";28(5):388-93", "10.1159/000262007"),
    "8326972": ("Oral pilocarpine for post-irradiation xerostomia in patients with head and neck cancer", "Johnson JT, Ferretti GA, Nethery WJ, et al", "Johnson", "N Engl J Med", 1993, ";329(6):390-5", "10.1056/NEJM199308053290603"),
    "8501499": ("A multicenter, randomized, double-blind, placebo-controlled, dose-titration study of oral pilocarpine for treatment of radiation-induced xerostomia in head and neck cancer patients", "LeVeque FG, Montgomery M, Potter D, et al", "LeVeque", "J Clin Oncol", 1993, ";11(6):1124-31", "10.1200/JCO.1993.11.6.1124"),
    "11013273": ("Phase III randomized trial of amifostine as a radioprotector in head and neck cancer", "Brizel DM, Wasserman TH, Henke M, et al", "Brizel", "J Clin Oncol", 2000, ";18(19):3339-45", "10.1200/JCO.2000.18.19.3339"),
    "11404610": ("Hyperthermic, supersaturated humidification in the treatment of xerostomia", "Criswell MA, Sinha CK", "Criswell", "Laryngoscope", 2001, ";111(6):992-6", "10.1097/00005537-200106000-00012"),
    "11925535": ("A clinical trial of the anticaries efficacy of casein derivatives complexed with calcium phosphate in patients with salivary gland dysfunction", "Hay KD, Thomson WM", "Hay", "Oral Surg Oral Med Oral Pathol Oral Radiol Endod", 2002, ";93(3):271-5", "10.1067/moe.2002.120521"),
    "12182969": ("A Phase III placebo-controlled trial of oral pilocarpine in patients undergoing radiotherapy for head-and-neck cancer", "Warde P, O'Sullivan B, Aslanidis J, et al", "Warde", "Int J Radiat Oncol Biol Phys", 2002, ";54(1):9-13", "10.1016/s0360-3016(02)02890-0"),
    "12788192": ("Phase III quality-of-life study results: impact on patients' quality of life to reducing xerostomia after radiotherapy for head-and-neck cancer--RTOG 97-09", "Fisher J, Scott C, Scarantino CW, et al", "Fisher", "Int J Radiat Oncol Biol Phys", 2003, ";56(3):832-6", "10.1016/s0360-3016(03)00121-4"),
    "12789464": ("Randomized phase III trial of postoperative radiochemotherapy +/- amifostine in head and neck cancer. Is there evidence for radioprotection?", "Vacha P, Fehlauer F, Mahlmann B, et al", "Vacha", "Strahlenther Onkol", 2003, ";179(6):385-9", "10.1007/s00066-003-1016-1"),
    "16198504": ("Amifostine reduces side effects and improves complete response rate during radiotherapy: results of a meta-analysis", "Sasse AD, Clark LG, Sasse EC, et al", "Sasse", "Int J Radiat Oncol Biol Phys", 2006, ";64(3):784-91", "10.1016/j.ijrobp.2005.06.023"),
    "16243440": ("Intravenous amifostine during chemoradiotherapy for head-and-neck cancer: a randomized placebo-controlled phase III study", "Buentzel J, Micke O, Adamietz IA, et al", "Buentzel", "Int J Radiat Oncol Biol Phys", 2006, ";64(3):684-91", "10.1016/j.ijrobp.2005.08.005"),
    "16253773": ("Influence of intravenous amifostine on xerostomia, tumor control, and survival after radiotherapy for head-and- neck cancer: 2-year follow-up of a prospective, randomized, phase III trial", "Wasserman TH, Brizel DM, Henke M, et al", "Wasserman", "Int J Radiat Oncol Biol Phys", 2005, ";63(4):985-90", "10.1016/j.ijrobp.2005.07.966"),
    "16564589": ("Sparing of the submandibular glands by intensity modulated radiotherapy in the treatment of head and neck cancer", "Saarilahti K, Kouri M, Collan J, et al", "Saarilahti", "Radiother Oncol", 2006, ";78(3):270-5", "10.1016/j.radonc.2006.02.017"),
    "16724649": ("Effect of pilocarpine during radiation therapy: results of RTOG 97-09, a phase III randomized study in head and neck cancer patients", "Scarantino C, LeVeque F, Swann RS, et al", "Scarantino", "J Support Oncol", 2006, ";4(5):252-8", ""),
    "16798061": ("A randomized phase III prospective trial of bethanechol to prevent radiotherapy-induced salivary gland damage in patients with head and neck cancer", "Jham BC, Teixeira IV, Aboud CG, et al", "Jham", "Oral Oncol", 2007, ";43(2):137-42", "10.1016/j.oraloncology.2006.01.013"),
    "16965864": ("Intensity-modulated radiotherapy significantly reduces xerostomia compared with conventional radiotherapy", "Braam PM, Terhaard CH, Roesink JM, et al", "Braam", "Int J Radiat Oncol Biol Phys", 2006, ";66(4):975-80", "10.1016/j.ijrobp.2006.06.045"),
    "17145528": ("Xerostomia and quality of life after intensity-modulated radiotherapy vs. conventional radiotherapy for early-stage nasopharyngeal carcinoma: initial report on a randomized controlled clinical trial", "Pow EH, Kwong DL, McMillan AS, et al", "Pow", "Int J Radiat Oncol Biol Phys", 2006, ";66(4):981-91", "10.1016/j.ijrobp.2006.06.013"),
    "17214057": ("Effect of Amifostine to prevent radiotherapy-induced acute and late toxicity in head and neck cancer patients who had normal or mild impaired salivary gland function", "Veerasarn V, Phromratanapongse P, Suntornpong N, et al", "Veerasarn", "J Med Assoc Thai", 2006, ";89(12):2056-67", ""),
    "17379432": ("Cevimeline for the treatment of postirradiation xerostomia in patients with head and neck cancer", "Chambers MS, Posner M, Jones CU, et al", "Chambers", "Int J Radiat Oncol Biol Phys", 2007, ";68(4):1102-9", "10.1016/j.ijrobp.2007.01.019"),
    "17855005": ("Open-label, long-term safety study of cevimeline in the treatment of postirradiation xerostomia", "Chambers MS, Jones CU, Biel MA, et al", "Chambers", "Int J Radiat Oncol Biol Phys", 2007, ";69(5):1369-76", "10.1016/j.ijrobp.2007.05.024"),
    "17869018": ("Protection of salivary function by concomitant pilocarpine during radiotherapy: a double-blind, randomized, placebo-controlled study", "Burlage FR, Roesink JM, Kampinga HH, et al", "Burlage", "Int J Radiat Oncol Biol Phys", 2008, ";70(1):14-22", "10.1016/j.ijrobp.2007.06.016"),
    "17971582": ("Prospective randomized study of intensity-modulated radiotherapy on salivary gland function in early-stage nasopharyngeal carcinoma patients", "Kam MK, Leung SF, Zee B, et al", "Kam", "J Clin Oncol", 2007, ";25(31):4873-9", "10.1200/JCO.2007.11.5501"),
    "18337023": ("Dose-effect relationships for the submandibular salivary glands and implications for their sparing by intensity modulated radiotherapy", "Murdoch-Kinch CA, Kim HM, Vineberg KA, et al", "Murdoch-Kinch", "Int J Radiat Oncol Biol Phys", 2008, ";72(2):373-82", "10.1016/j.ijrobp.2007.12.033"),
    "18472355": ("Large cohort dose-volume response analysis of parotid gland function after radiotherapy: intensity-modulated versus conventional radiotherapy", "Dijkema T, Terhaard CH, Roesink JM, et al", "Dijkema", "Int J Radiat Oncol Biol Phys", 2008, ";72(4):1101-9", "10.1016/j.ijrobp.2008.02.059"),
    "18485139": ("Caries clinical trial of a remineralising toothpaste in radiation patients", "Papas A, Russell D, Singh M, et al", "Papas", "Gerodontology", 2008, ";25(2):76-88", "10.1111/j.1741-2358.2007.00199.x"),
    "19107948": ("Phase III randomized study: oral pilocarpine versus submandibular salivary gland transfer protocol for the management of radiation-induced xerostomia", "Jha N, Seikaly H, Harris J, et al", "Jha", "Head Neck", 2009, ";31(2):234-43", "10.1002/hed.20961"),
    "19111400": ("Intensity-modulated radiotherapy reduces radiation-induced morbidity and improves health-related quality of life: results of a nonrandomized prospective study using a standardized follow-up program", "Vergeer MR, Doornaert PA, Rietveld DH, et al", "Vergeer", "Int J Radiat Oncol Biol Phys", 2009, ";74(1):1-8", "10.1016/j.ijrobp.2008.07.059"),
    "19386439": ("Early hyperbaric oxygen therapy for reducing radiotherapy side effects: early results of a randomized trial in oropharyngeal and nasopharyngeal cancer", "Teguh DN, Levendag PC, Noever I, et al", "Teguh", "Int J Radiat Oncol Biol Phys", 2009, ";75(3):711-6", "10.1016/j.ijrobp.2008.11.056"),
    "19634161": ("Randomized phase 2 study of concomitant chemoradiotherapy using weekly carboplatin/paclitaxel with or without daily subcutaneous amifostine in patients with locally advanced head and neck cancer", "Haddad R, Sonis S, Posner M, et al", "Haddad", "Cancer", 2009, ";115(19):4514-23", "10.1002/cncr.24525"),
    "19821441": ("Amifostine for salivary glands in high-dose radioactive iodine treated differentiated thyroid cancer", "Ma C, Xie J, Chen Q, et al", "Ma", "Cochrane Database Syst Rev", 2009, ";2009(4):CD007956", "10.1002/14651858.CD007956.pub2"),
    "20005639": ("A comparison of dose-response models for the parotid gland in a large group of head-and-neck cancer patients", "Houweling AC, Philippens ME, Dijkema T, et al", "Houweling", "Int J Radiat Oncol Biol Phys", 2010, ";76(4):1259-65", "10.1016/j.ijrobp.2009.07.1685"),
    "20056347": ("Parotid gland function after radiotherapy: the combined michigan and utrecht experience", "Dijkema T, Raaijmakers CP, Ten Haken RK, et al", "Dijkema", "Int J Radiat Oncol Biol Phys", 2010, ";78(2):449-53", "10.1016/j.ijrobp.2009.07.1708"),
    "20171519": ("Radiotherapy dose-volume effects on salivary gland function", "Deasy JO, Moiseenko V, Marks L, et al", "Deasy", "Int J Radiat Oncol Biol Phys", 2010, ";76(3 Suppl):S58-63", "10.1016/j.ijrobp.2009.06.090"),
    "20934262": ("Impact of salivary gland dosimetry on post-IMRT recovery of saliva output and xerostomia grade for head-and-neck cancer patients treated with or without contralateral submandibular gland sparing: a longitudinal study", "Wang ZH, Yan C, Zhang ZY, et al", "Wang", "Int J Radiat Oncol Biol Phys", 2011, ";81(5):1479-87", "10.1016/j.ijrobp.2010.07.1990"),
    "21115863": ("Subcutaneous compared with intravenous administration of amifostine in patients with head and neck cancer receiving radiotherapy: final results of the GORTEC2000-02 phase III randomized trial", "Bardet E, Martin L, Calais G, et al", "Bardet", "J Clin Oncol", 2011, ";29(2):127-33", "10.1200/JCO.2009.25.5638"),
    "21236730": ("Parotid-sparing intensity modulated versus conventional radiotherapy in head and neck cancer (PARSPORT): a phase 3 multicentre randomised controlled trial", "Nutting CM, Morden JP, Harrington KJ, et al", "Nutting", "Lancet Oncol", 2011, ";12(2):127-36", "10.1016/S1470-2045(10)70290-4"),
    "21416547": ("Functional outcomes related to the prevention of radiation-induced xerostomia: oral pilocarpine versus submandibular salivary gland transfer", "Rieger JM, Jha N, Lam Tang JA, et al", "Rieger", "Head Neck", 2012, ";34(2):168-74", "10.1002/hed.21682"),
    "21576630": ("Effect of amifostine on survival among patients treated with radiotherapy: a meta-analysis of individual patient data", "Bourhis J, Blanchard P, Maillard E, et al", "Bourhis", "J Clin Oncol", 2011, ";29(18):2590-7", "10.1200/JCO.2010.33.1454"),
    "21632133": ("Development of NTCP models for head and neck cancer patients treated with three-dimensional conformal radiotherapy for xerostomia and sticky saliva: the role of dosimetric and clinical factors", "Beetz I, Schilstra C, Burlage FR, et al", "Beetz", "Radiother Oncol", 2012, ";105(1):86-93", "10.1016/j.radonc.2011.05.010"),
    "21640505": ("Treatment planning constraints to avoid xerostomia in head-and-neck radiotherapy: an independent test of QUANTEC criteria using a prospectively collected dataset", "Moiseenko V, Wu J, Hovan A, et al", "Moiseenko", "Int J Radiat Oncol Biol Phys", 2012, ";82(3):1108-14", "10.1016/j.ijrobp.2011.04.020"),
    "22056067": ("Reducing xerostomia after chemo-IMRT for head-and-neck cancer: beyond sparing the parotid glands", "Little M, Schipper M, Feng FY, et al", "Little", "Int J Radiat Oncol Biol Phys", 2012, ";83(3):1007-14", "10.1016/j.ijrobp.2011.09.004"),
    "22072272": ("Randomized controlled trial of acupuncture for prevention of radiation-induced xerostomia among patients with nasopharyngeal carcinoma", "Meng Z, Garcia MK, Hu C, et al", "Meng", "Cancer", 2012, ";118(13):3337-44", "10.1002/cncr.26550"),
    "22150115": ("Submandibular gland-sparing intensity modulated radiotherapy in the treatment of head and neck cancer: sites of locoregional relapse and survival", "Collan J, Kapanen M, Mäkitie A, et al", "Collan", "Acta Oncol", 2012, ";51(6):735-42", "10.3109/0284186X.2011.640348"),
    "22161442": ("Interventions for the management of dry mouth: topical therapies", "Furness S, Worthington HV, Bryan G, et al", "Furness", "Cochrane Database Syst Rev", 2011, ";2011(12):CD008934", "10.1002/14651858.CD008934.pub2"),
    "22231734": ("Effectiveness of cevimeline to improve oral health in patients with postradiation xerostomia", "Witsell DL, Stinnett S, Chambers MS", "Witsell", "Head Neck", 2012, ";34(8):1136-42", "10.1002/hed.21894"),
    "22444242": ("Novel approaches to improve the therapeutic index of head and neck radiotherapy: an analysis of data from the PARSPORT randomised phase III trial", "Buettner F, Miah AB, Gulliford SL, et al", "Buettner", "Radiother Oncol", 2012, ";103(1):82-7", "10.1016/j.radonc.2012.02.006"),
    "22516776": ("NTCP models for patient-rated xerostomia and sticky saliva after treatment with intensity modulated radiotherapy for head and neck cancer: the role of dosimetric and clinical factors", "Beetz I, Schilstra C, van der Schaaf A, et al", "Beetz", "Radiother Oncol", 2012, ";105(1):101-6", "10.1016/j.radonc.2012.03.004"),
    "22541957": ("A phase II study of submandibular gland transfer prior to radiation for prevention of radiation-induced xerostomia in head-and-neck cancer (RTOG 0244)", "Jha N, Harris J, Seikaly H, et al", "Jha", "Int J Radiat Oncol Biol Phys", 2012, ";84(2):437-42", "10.1016/j.ijrobp.2012.02.034"),
    "22809589": ("Xerostomia: a day and night difference", "Dijkema T, Raaijmakers CP, Braam PM, et al", "Dijkema", "Radiother Oncol", 2012, ";104(2):219-23", "10.1016/j.radonc.2012.06.004"),
    "22853852": ("Three-dimensional conformal radiotherapy (3D-CRT) versus intensity modulated radiation therapy (IMRT) in squamous cell carcinoma of the head and neck: a randomized controlled trial", "Gupta T, Agarwal J, Jain S, et al", "Gupta", "Radiother Oncol", 2012, ";104(3):343-8", "10.1016/j.radonc.2012.07.001"),
    "22995588": ("A prospective, randomized study comparing outcomes and toxicities of intensity-modulated radiotherapy vs. conventional two-dimensional radiotherapy for the treatment of nasopharyngeal carcinoma", "Peng G, Wang T, Yang KY, et al", "Peng", "Radiother Oncol", 2012, ";104(3):286-93", "10.1016/j.radonc.2012.08.013"),
    "23104718": ("ARIX: a randomised trial of acupuncture v oral care sessions in patients with chronic xerostomia following treatment of head and neck cancer", "Simcock R, Fallowfield L, Monson K, et al", "Simcock", "Ann Oncol", 2013, ";24(3):776-83", "10.1093/annonc/mds515"),
    "23129637": ("Early responses to adenoviral-mediated transfer of the aquaporin-1 cDNA for radiation-induced salivary hypofunction", "Baum BJ, Alevizos I, Zheng C, et al", "Baum", "Proc Natl Acad Sci U S A", 2012, ";109(47):19403-7", "10.1073/pnas.1210662109"),
    "23319256": ("Intensity-modulated radiotherapy vs. parotid-sparing 3D conformal radiotherapy. Effect on outcome and toxicity in locally advanced head and neck cancer", "Lambrecht M, Nevens D, Nuyts S", "Lambrecht", "Strahlenther Onkol", 2013, ";189(3):223-9", "10.1007/s00066-012-0289-7"),
    "23333019": ("Quantitative analysis of normal tissue effects in the clinic (QUANTEC) guideline validation using quality of life questionnaire datasets for parotid gland constraints to avoid causing xerostomia during head-and-neck radiotherapy", "Lee TF, Fang FM", "Lee", "Radiother Oncol", 2013, ";106(3):352-8", "10.1016/j.radonc.2012.11.013"),
    "23562564": ("Quality-of-life (QOL) outcomes in patients with head and neck squamous cell carcinoma (HNSCC) treated with intensity-modulated radiation therapy (IMRT) compared to three-dimensional conformal radiotherapy (3D-CRT): evidence from a prospective randomized study", "Rathod S, Gupta T, Ghosh-Laskar S, et al", "Rathod", "Oral Oncol", 2013, ";49(6):634-42", "10.1016/j.oraloncology.2013.02.013"),
    "23566529": ("Dose-response analysis of parotid gland function: what is the best measure of xerostomia?", "Miah AB, Gulliford SL, Clark CH, et al", "Miah", "Radiother Oncol", 2013, ";106(3):341-5", "10.1016/j.radonc.2013.03.009"),
    "23998646": ("The QUANTEC criteria for parotid gland dose and their efficacy to prevent moderate to severe patient-rated xerostomia", "Beetz I, Steenbakkers RJ, Chouvalova O, et al", "Beetz", "Acta Oncol", 2014, ";53(5):597-604", "10.3109/0284186X.2013.831186"),
    "24006231": ("Interventions for the management of dry mouth: non-pharmacological interventions", "Furness S, Bryan G, McMillan R, et al", "Furness", "Cochrane Database Syst Rev", 2013, ";2013(9):CD009603", "10.1002/14651858.CD009603.pub3"),
    "24189058": ("Salivary gland transfer to prevent radiation-induced xerostomia: a systematic review and meta-analysis", "Sood AJ, Fox NF, O'Connell BP, et al", "Sood", "Oral Oncol", 2014, ";50(2):77-83", "10.1016/j.oraloncology.2013.10.010"),
    "24332675": ("Intensity-modulated radiation therapy for head and neck cancer: systematic review and meta-analysis", "Marta GN, Silva V, de Andrade Carvalho H, et al", "Marta", "Radiother Oncol", 2014, ";110(1):9-15", "10.1016/j.radonc.2013.11.010"),
    "24521675": ("Phase 3 trial of domiciliary humidification to mitigate acute mucosal toxicity during radiation therapy for head-and-neck cancer: first report of Trans Tasman Radiation Oncology Group (TROG) 07.03 RadioHUM study", "Macann A, Fua T, Milross CG, et al", "Macann", "Int J Radiat Oncol Biol Phys", 2014, ";88(3):572-9", "10.1016/j.ijrobp.2013.11.226"),
    "24555575": ("Clinical observation of submandibular gland transfer for the prevention of xerostomia after radiotherapy for nasopharyngeal carcinoma: a prospective randomized controlled study of 32 cases", "Zhang X, Liu F, Lan X, et al", "Zhang", "Radiat Oncol", 2014, ";9:62", "10.1186/1748-717X-9-62"),
    "24788761": ("Effect of amifostine in head and neck cancer patients treated with radiotherapy: a systematic review and meta-analysis based on randomized controlled trials", "Gu J, Zhu S, Li X, et al", "Gu", "PLoS One", 2014, ";9(5):e95968", "10.1371/journal.pone.0095968"),
    "25424729": ("Submandibular gland-sparing radiation therapy for locally advanced oropharyngeal squamous cell carcinoma: patterns of failure and xerostomia outcomes", "Gensheimer MF, Liao JJ, Garden AS, et al", "Gensheimer", "Radiat Oncol", 2014, ";9:255", "10.1186/s13014-014-0255-x"),
    "25474250": ("A phase II trial of induction chemotherapy and chemo-IMRT for head and neck squamous cell cancers at risk of bilateral nodal spread: the application of a bilateral superficial lobe parotid-sparing IMRT technique and treatment outcomes", "Miah AB, Schick U, Bhide SA, et al", "Miah", "Br J Cancer", 2015, ";112(1):32-8", "10.1038/bjc.2014.553"),
    "25482748": ("Safety of contralateral submandibular gland sparing in locally advanced oropharyngeal cancers: A multicenter review", "Robin TP, Gan GN, Tam M, et al", "Robin", "Head Neck", 2016, ";38(4):506-11", "10.1002/hed.23928"),
    "25823449": ("Submandibular gland transfer for the prevention of postradiation xerostomia in patients with head and neck cancer: a systematic review and meta-analysis", "Wu F, Weng S, Li C, et al", "Wu", "ORL J Otorhinolaryngol Relat Spec", 2015, ";77(2):70-86", "10.1159/000371854"),
    "25841622": ("Acupuncture-Like Transcutaneous Electrical Nerve Stimulation Versus Pilocarpine in Treating Radiation-Induced Xerostomia: Results of RTOG 0537 Phase 3 Study", "Wong RK, Deshmukh S, Wyatt G, et al", "Wong", "Int J Radiat Oncol Biol Phys", 2015, ";92(2):220-7", "10.1016/j.ijrobp.2015.01.050"),
    "25890572": ("Double blind randomized prospective trial of bethanechol in the prevention of radiation-induced salivary gland dysfunction in head and neck cancer patients", "Jaguar GC, Lima EN, Kowalski LP, et al", "Jaguar", "Radiother Oncol", 2015, ";115(2):253-6", "10.1016/j.radonc.2015.03.017"),
    "26093680": ("Hyperbaric oxygen therapy for the treatment of radiation-induced xerostomia: a systematic review", "Fox NF, Xiao C, Sood AJ, et al", "Fox", "Oral Surg Oral Med Oral Pathol Oral Radiol", 2015, ";120(1):22-8", "10.1016/j.oooo.2015.03.007"),
    "26208401": ("Sparing bilateral neck level IB in oropharyngeal carcinoma and xerostomia outcomes", "Tam M, Riaz N, Kannarunimit D, et al", "Tam", "Am J Clin Oncol", 2015, ";38(4):343-7", "10.1097/COC.0000000000000064"),
    "26378247": ("Sparing the region of the salivary gland containing stem cells preserves saliva production after radiotherapy for head and neck cancer", "van Luijk P, Pringle S, Deasy JO, et al", "van Luijk", "Sci Transl Med", 2015, ";7(305):305ra147", "10.1126/scitranslmed.aac4441"),
    "26561342": ("Prospective randomized controlled trial to compare 3-dimensional conformal radiotherapy to intensity-modulated radiotherapy in head and neck squamous cell carcinoma: Long-term results", "Ghosh-Laskar S, Yathiraj PH, Dutta D, et al", "Ghosh-Laskar", "Head Neck", 2016, ";38 Suppl 1:E1481-7", "10.1002/hed.24263"),
    "26563850": ("Efficacy and safety of pilocarpine for radiation-induced xerostomia in patients with head and neck cancer: A systematic review and meta-analysis", "Cheng CQ, Xu H, Liu L, et al", "Cheng", "J Am Dent Assoc", 2016, ";147(4):236-43", "10.1016/j.adaj.2015.09.014"),
    "26867879": ("Is Pilocarpine Effective in Preventing Radiation-Induced Xerostomia? A Systematic Review and Meta-analysis", "Yang WF, Liao GQ, Hakim SG, et al", "Yang", "Int J Radiat Oncol Biol Phys", 2016, ";94(3):503-11", "10.1016/j.ijrobp.2015.11.012"),
    "26914104": ("Xerostomia health-related quality of life: NRG oncology RTOG 0537", "Wyatt G, Pugh SL, Wong RK, et al", "Wyatt", "Qual Life Res", 2016, ";25(9):2323-33", "10.1007/s11136-016-1255-0"),
    "26991494": ("Safety and Efficacy of Botulinum Toxin to Preserve Gland Function after Radiotherapy in Patients with Head and Neck Cancer: A Prospective, Randomized, Placebo-Controlled, Double-Blinded Phase I Clinical Trial", "Teymoortash A, Pfestroff A, Wittig A, et al", "Teymoortash", "PLoS One", 2016, ";11(3):e0151316", "10.1371/journal.pone.0151316"),
    "26994893": ("Recovery of Salivary Function: Contralateral Parotid-sparing Intensity-modulated Radiotherapy versus Bilateral Superficial Lobe Parotid-sparing Intensity-modulated Radiotherapy", "Miah AB, Gulliford SL, Morden J, et al", "Miah", "Clin Oncol (R Coll Radiol)", 2016, ";28(9):e69-e76", "10.1016/j.clon.2016.02.009"),
    "27048670": ("Randomized Trial of Vitamin C/E Complex for Prevention of Radiation-Induced Xerostomia in Patients with Head and Neck Cancer", "Chung MK, Kim do H, Ahn YC, et al", "Chung", "Otolaryngol Head Neck Surg", 2016, ";155(3):423-30", "10.1177/0194599816642418"),
    "27996967": ("Late responses to adenoviral-mediated transfer of the aquaporin-1 gene for radiation-induced salivary hypofunction", "Alevizos I, Zheng C, Cotrim AP, et al", "Alevizos", "Gene Ther", 2017, ";24(3):176-186", "10.1038/gt.2016.87"),
    "28249650": ("Interventions for the management of radiotherapy-induced xerostomia and hyposalivation: A systematic review and meta-analysis", "Mercadante V, Al Hamad A, Lodi G, et al", "Mercadante", "Oral Oncol", 2017, ";66:64-74", "10.1016/j.oraloncology.2016.12.031"),
    "28279391": ("The effectiveness of thyme honey for the management of treatment-induced xerostomia in head and neck cancer patients: A feasibility randomized control trial", "Charalambous A, Lambrinou E, Katodritis N, et al", "Charalambous", "Eur J Oncol Nurs", 2017, ";27:1-8", "10.1016/j.ejon.2017.01.001"),
    "28759701": ("Pharmacological interventions for preventing dry mouth and salivary gland dysfunction following radiotherapy", "Riley P, Glenny AM, Hua F, et al", "Riley", "Cochrane Database Syst Rev", 2017, ";7(7):CD012744", "10.1002/14651858.CD012744"),
    "28972794": ("Can sparing of the superficial contralateral parotid lobe reduce xerostomia following radiotherapy for head and neck cancer?", "Nevens D, Nuyts S", "Nevens", "Br J Radiol", 2017, ";90(1080):20170596", "10.1259/bjr.20170596"),
    "28985953": ("Effects of biodegradable hydrogel spacer injection on contralateral submandibular gland sparing in radiotherapy for head and neck cancers", "Rao AD, Coquia S, De Jong R, et al", "Rao", "Radiother Oncol", 2018, ";126(1):96-99", "10.1016/j.radonc.2017.09.017"),
    "29678523": ("Safety and Efficacy of Mesenchymal Stem Cells for Radiation-Induced Xerostomia: A Randomized, Placebo-Controlled Phase 1/2 Trial (MESRIX)", "Grønhøj C, Jensen DH, Vester-Glowinski P, et al", "Grønhøj", "Int J Radiat Oncol Biol Phys", 2018, ";101(3):581-592", "10.1016/j.ijrobp.2018.02.034"),
    "29724411": ("Submandibular function recovery after IMRT in head and neck cancer: A prospective dose modelling study", "Murthy V, Lewis S, Kannan S, et al", "Murthy", "Radiother Oncol", 2018, ";129(1):38-43", "10.1016/j.radonc.2018.02.021"),
    "29979726": ("Systematic review and meta-analyses of intensity-modulated radiation therapy versus conventional two-dimensional and/or or three-dimensional radiotherapy in curative-intent management of head and neck squamous cell carcinoma", "Gupta T, Kannan S, Ghosh-Laskar S, et al", "Gupta", "PLoS One", 2018, ";13(7):e0200137", "10.1371/journal.pone.0200137"),
    "30175876": ("Combination of submandibular salivary gland transfer and intensity-modulated radiotherapy to reduce dryness of mouth (xerostomia) in patients with head and neck cancer", "Scrimger RA, Seikaly H, Vos LJ, et al", "Scrimger", "Head Neck", 2018, ";40(11):2353-2361", "10.1002/hed.25339"),
    "30341773": ("Anticariogenic efficacy of a saliva biomimetic in head-and-neck cancer patients undergoing radiotherapy", "Sim C, Walker GD, Manton DJ, et al", "Sim", "Aust Dent J", 2019, ";64(1):47-54", "10.1111/adj.12658"),
    "30461207": ("Randomized double-blind trial of amifostine versus placebo for radiation-induced xerostomia in patients with head and neck cancer", "Lee MG, Freeman AR, Roos DE, et al", "Lee", "J Med Imaging Radiat Oncol", 2019, ";63(1):142-150", "10.1111/1754-9485.12833"),
    "31380414": ("Reducing Xerostomia by Comprehensive Protection of Salivary Glands in Intensity-Modulated Radiation Therapy with Helical Tomotherapy Technique for Head-and-Neck Cancer Patients: A Prospective Observational Study", "Teng F, Fan W, Luo Y, et al", "Teng", "Biomed Res Int", 2019, ";2019:2401743", "10.1155/2019/2401743"),
    "31606226": ("A randomized phase III trial for alleviating radiation-induced xerostomia with chewing gum", "Kaae JK, Stenfeldt L, Hyrup B, et al", "Kaae", "Radiother Oncol", 2020, ";142:72-78", "10.1016/j.radonc.2019.09.013"),
    "31672256": ("Radiotherapy-induced xerostomia: a randomised, double-blind, controlled trial of Visco-ease™ oral spray compared with placebo in patients with cancer of the head and neck", "Paterson C, Thomson MC, Caldwell B, et al", "Paterson", "Br J Oral Maxillofac Surg", 2019, ";57(10):1119-1125", "10.1016/j.bjoms.2019.10.300"),
    "31732852": ("Alleviation of dry mouth by saliva substitutes improved swallowing ability and clinical nutritional status of post-radiotherapy head and neck cancer patients: a randomized controlled trial", "Nuchit S, Lam-Ubol A, Paemuang W, et al", "Nuchit", "Support Care Cancer", 2020, ";28(6):2817-2828", "10.1007/s00520-019-05132-1"),
    "31808921": ("Effect of True and Sham Acupuncture on Radiation-Induced Xerostomia Among Patients With Head and Neck Cancer: A Randomized Clinical Trial", "Garcia MK, Meng Z, Rosenthal DI, et al", "Garcia", "JAMA Netw Open", 2019, ";2(12):e1916910", "10.1001/jamanetworkopen.2019.16910"),
    "32111762": ("Xerostomia and Clinical Outcomes in Definitive Intensity Modulated Radiotherapy (IMRT) Versus Three-dimensional Conformal Radiotherapy (3D-CRT) for Head and Neck Squamous Cell Carcinoma: A Meta-analysis", "DE Felice F, Pranno N, Papi P, et al", "DE Felice", "In Vivo", 2020, ";34(2):623-629", "10.21873/invivo.11816"),
    "32570059": ("Effect of photobiomodulation on salivary flow and composition, xerostomia and quality of life of patients during head and neck radiotherapy in short term follow-up: A randomized controlled clinical trial", "Louzeiro GC, Cherubini K, de Figueiredo MAZ, et al", "Louzeiro", "J Photochem Photobiol B", 2020, ";209:111933", "10.1016/j.jphotobiol.2020.111933"),
    "32938468": ("Intensity-modulated radiation therapy versus three-dimensional conformal radiotherapy in head and neck squamous cell carcinoma: long-term and mature outcomes of a prospective randomized trial", "Gupta T, Sinha S, Ghosh-Laskar S, et al", "Gupta", "Radiat Oncol", 2020, ";15(1):218", "10.1186/s13014-020-01666-5"),
    "32976871": ("The tubarial salivary glands: A potential new organ at risk for radiotherapy", "Valstar MH, de Bakker BS, Steenbakkers RJHM, et al", "Valstar", "Radiother Oncol", 2021, ";154:292-298", "10.1016/j.radonc.2020.09.034"),
    "33039721": ("Does laser photobiomodulation prevent hyposalivation in patients undergoing head and neck radiotherapy? A systematic review and meta-analysis of controlled trials", "Louzeiro GC, Teixeira DDS, Cherubini K, et al", "Louzeiro", "Crit Rev Oncol Hematol", 2020, ";156:103115", "10.1016/j.critrevonc.2020.103115"),
    "33175253": ("Saliva substitute mouthwash in nasopharyngeal cancer survivors with xerostomia: a randomized controlled trial", "Marimuthu D, Han KM, Mohamad MSF, et al", "Marimuthu", "Clin Oral Investig", 2021, ";25(5):3105-3115", "10.1007/s00784-020-03634-5"),
    "33307864": ("Acupuncture for Radiation-Induced Xerostomia in Cancer Patients: A Systematic Review and Meta-Analysis", "Ni X, Tian T, Chen D, et al", "Ni", "Integr Cancer Ther", 2020, ";19:1534735420980825", "10.1177/1534735420980825"),
    "33576030": ("Durability of the parotid-sparing effect of intensity-modulated radiotherapy (IMRT) in early stage nasopharyngeal carcinoma: A 15-year follow-up of a randomized prospective study of IMRT versus two-dimensional radiotherapy", "Poon DMC, Kam MKM, Johnson D, et al", "Poon", "Head Neck", 2021, ";43(6):1711-1720", "10.1002/hed.26634"),
    "34283635": ("Salivary Gland Hypofunction and/or Xerostomia Induced by Nonsurgical Cancer Therapies: ISOO/MASCC/ASCO Guideline", "Mercadante V, Jensen SB, Smith DK, et al", "Mercadante", "J Clin Oncol", 2021, ";39(25):2825-2843", "10.1200/JCO.21.01208"),
    "34563635": ("Parotid Gland Stem Cell Sparing Radiation Therapy for Patients With Head and Neck Cancer: A Double-Blind Randomized Controlled Trial", "Steenbakkers RJHM, van Rijn-Dekker MI, Stokman MA, et al", "Steenbakkers", "Int J Radiat Oncol Biol Phys", 2022, ";112(2):306-316", "10.1016/j.ijrobp.2021.09.023"),
    "35243719": ("Submandibular gland transfer for the prevention of radiation-induced xerostomia in oropharyngeal cancer: Dosimetric impact in the intensity modulated radiotherapy era", "Kutuk T, McAllister NC, Rzepczynski AE, et al", "Kutuk", "Head Neck", 2022, ";44(5):1213-1222", "10.1002/hed.27021"),
    "35435231": ("Intraglandular Off-the-Shelf Allogeneic Mesenchymal Stem Cell Treatment in Patients with Radiation-Induced Xerostomia: A Safety Study (MESRIX-II)", "Lynggaard CD, Grønhøj C, Christensen R, et al", "Lynggaard", "Stem Cells Transl Med", 2022, ";11(5):478-489", "10.1093/stcltm/szac011"),
    "35483157": ("Effectiveness of topical fluorides in prevention of radiation caries in adults: A systematic review and meta- analysis", "Agarwal D, Purohit B, Ravi P, et al", "Agarwal", "Oral Oncol", 2022, ";129:105869", "10.1016/j.oraloncology.2022.105869"),
    "35486613": ("Long-term Safety of Treatment with Autologous Mesenchymal Stem Cells in Patients with Radiation-Induced Xerostomia: Primary Results of the MESRIX Phase I/II Randomized Trial", "Lynggaard CD, Grønhøj C, Jensen SB, et al", "Lynggaard", "Clin Cancer Res", 2022, ";28(13):2890-2897", "10.1158/1078-0432.CCR-21-4520"),
    "35537605": ("Prospective assessment of sparing the parotid ducts via MRI sialography for reducing patient reported xerostomia", "Fried DV, Zhu T, Das SK, et al", "Fried", "Radiother Oncol", 2022, ";172:42-49", "10.1016/j.radonc.2022.05.001"),
    "35606811": ("Effects of an integrated supportive program on xerostomia and saliva characteristics in patients with head and neck cancer radiated with a low dose to the major salivary glands: a randomized controlled trial", "Jiang N, Zhao Y, Stensson M, et al", "Jiang", "BMC Oral Health", 2022, ";22(1):199", "10.1186/s12903-022-02225-y"),
    "35817320": ("Impact on xerostomia for nasopharyngeal carcinoma patients treated with superficial parotid lobe-sparing intensity-modulated radiation therapy (SPLS-IMRT): A prospective phase II randomized controlled study", "Huang H, Miao J, Xiao X, et al", "Huang", "Radiother Oncol", 2022, ";175:1-9", "10.1016/j.radonc.2022.07.006"),
    "36105397": ("Prevention of salivary gland dysfunction in patients treated with radioiodine for differentiated thyroid cancer: A systematic review of randomized controlled trials", "Auttara-Atthakorn A, Sungmala J, Anothaisintawee T, et al", "Auttara-Atthakorn", "Front Endocrinol (Lausanne)", 2022, ";13:960265", "10.3389/fendo.2022.960265"),
    "36933846": ("Salivary Electrostimulation in the Treatment of Radiation Therapy-Induced Xerostomia (LEONIDAS-2): A Multicenter, Randomized, Double-Masked, Sham-Controlled, Phase 3 Trial", "Mercadante V, Hamad AA, McCaul J, et al", "Mercadante", "Int J Radiat Oncol Biol Phys", 2024, ";118(1):142-153", "10.1016/j.ijrobp.2023.03.047"),
    "37150262": ("Prediction of Radiation-Induced Parotid Gland-Related Xerostomia in Patients With Head and Neck Cancer: Regeneration-Weighted Dose", "van Rijn-Dekker MI, van Luijk P, Schuit E, et al", "van Rijn-Dekker", "Int J Radiat Oncol Biol Phys", 2023, ";117(3):750-762", "10.1016/j.ijrobp.2023.04.034"),
    "37179287": ("Trehalose versus carboxymethylcellulose oral spray for relieving radiation-induced xerostomia in head and neck cancer patients: a randomized controlled trial", "Piboonratanakit P, Ferreira JN, Pravinvongvuthi K, et al", "Piboonratanakit", "BMC Oral Health", 2023, ";23(1):288", "10.1186/s12903-023-02966-4"),
    "37207874": ("Efficacy of bethanechol chloride in the treatment of radiation-induced xerostomia in patients with head and neck cancer: A systematic review and meta-analysis", "Moral Nakamura D, da Graça Pinto H, Baena Elchin C, et al", "Moral", "Radiother Oncol", 2023, ";186:109715", "10.1016/j.radonc.2023.109715"),
    "37261806": ("Weekly Adaptive Radiotherapy vs Standard Intensity-Modulated Radiotherapy for Improving Salivary Function in Patients With Head and Neck Cancer: A Phase 3 Randomized Clinical Trial", "Castelli J, Thariat J, Benezery K, et al", "Castelli", "JAMA Oncol", 2023, ";9(8):1056-1064", "10.1001/jamaoncol.2023.1352"),
    "37403447": ("Botox for the prevention of radiation-induced Sialadenitis and xerostomia in head and neck cancer patients: A pilot study", "Nieri CA, Benaim EH, Zhang YH, et al", "Nieri", "Head Neck", 2023, ";45(9):2198-2206", "10.1002/hed.27449"),
    "38441659": ("Mesenchymal Stem/Stromal Cell Therapy for Radiation-Induced Xerostomia in Previous Head and Neck Cancer Patients: A Phase II Randomized, Placebo-Controlled Trial", "Jakobsen KK, Carlander AF, Todsen T, et al", "Jakobsen", "Clin Cancer Res", 2024, ";30(10):2078-2084", "10.1158/1078-0432.CCR-23-3675"),
    "38578768": ("Long-Term Outcome Following Treatment With Allogeneic Mesenchymal Stem/Stromal Cells for Radiation-Induced Hyposalivation and Xerostomia", "Jakobsen KK, Lynggaard CD, Paaske N, et al", "Jakobsen", "Stem Cells Transl Med", 2024, ";13(6):515-521", "10.1093/stcltm/szae017"),
    "38631537": ("Radiation-induced Xerostomia is Related to Stem Cell Dose-dependent Reduction of Saliva Production", "van Rijn-Dekker MI, la Bastide-van Gemert S, Stokman MA, et al", "van Rijn-Dekker", "Int J Radiat Oncol Biol Phys", 2024, ";120(3):772-782", "10.1016/j.ijrobp.2024.04.012"),
    "38646264": ("A Prospective Evaluation of Tubarial Gland Doses With Acute Dysphagia and Treatment Tolerance in Head and Neck Cancer Patients", "Aral İP, Altinisik Inan G, Dadak B, et al", "Aral", "Cureus", 2024, ";16(3):e56566", "10.7759/cureus.56566"),
    "38739392": ("Acupuncture for Chronic Radiation-Induced Xerostomia in Head and Neck Cancer: A Multicenter Randomized Clinical Trial", "Cohen L, Danhauer SC, Garcia MK, et al", "Cohen", "JAMA Netw Open", 2024, ";7(5):e2410421", "10.1001/jamanetworkopen.2024.10421"),
    "38747190": ("Tubarial gland sparing with intensity modulated radiation therapy for oropharyngeal cancers: A pilot study of dosimetric feasibility", "Yarlagadda S, McAllister N, Rzepczynski AE, et al", "Yarlagadda", "Head Neck", 2024, ";46(7):1582-1588", "10.1002/hed.27791"),
    "38813852": ("As-Needed Pilocarpine for Radiation-Induced Xerostomia in Head and Neck Cancers", "Watanapokasin N, Rawangban W, Tangjaturonrasme N", "Watanapokasin", "Laryngoscope", 2024, ";134(11):4542-4548", "10.1002/lary.31544"),
    "39147208": ("Three-Dimensional Deep Learning Normal Tissue Complication Probability Model to Predict Late Xerostomia in Patients With Head and Neck Cancer", "Chu H, de Vette SPM, Neh H, et al", "Chu", "Int J Radiat Oncol Biol Phys", 2025, ";121(1):269-280", "10.1016/j.ijrobp.2024.07.2334"),
    "39288256": ("Identifying dose constraints for the parotid ducts to minimize patient-reported xerostomia: Is conventional mean dose sparing of the parotid glands sufficient?", "Ahmidouch M, Das SK, Zhu T, et al", "Ahmidouch", "J Appl Clin Med Phys", 2024, ";25(12):e14515", "10.1002/acm2.14515"),
    "39600262": ("Is Acupuncture an Effective Treatment for Radiation-Induced Xerostomia of Patients with Head and Neck Cancer? A Systematic Review and Meta-Analysis", "Gu W, Dong H, Yuan Y, et al", "Gu", "J Integr Complement Med", 2025, ";31(5):431-444", "10.1089/jicm.2023.0781"),
    "39751638": ("Long-term Effectiveness and Safety of Mesenchymal Stromal Cell Therapy for Radiation-Induced Hyposalivation in Head and Neck Cancer Survivors: A Randomized Phase II Trial", "Fenger Carlander AL, Jakobsen KK, Todsen T, et al", "Fenger", "Clin Cancer Res", 2025, ";31(5):824-831", "10.1158/1078-0432.CCR-24-2663"),
    "39766181": ("Clinical Introduction of Stem Cell Sparing Radiotherapy to Reduce the Risk of Xerostomia in Patients with Head and Neck Cancer", "van Rijn-Dekker MI, van der Schaaf A, Nienhuis SW, et al", "van Rijn-Dekker", "Cancers (Basel)", 2024, ";16(24):4283", "10.3390/cancers16244283"),
    "39792256": ("A systematic review of salivary gland hypofunction and/or xerostomia induced by non-surgical cancer therapies: prevention strategies", "Mercadante V, Smith DK, Abdalla-Aslan R, et al", "Mercadante", "Support Care Cancer", 2025, ";33(2):87", "10.1007/s00520-024-09113-x"),
    "40184883": ("Photobiomodulation for the prevention of oral side effects secondary to head and neck cancer therapy: results of a randomised, single-blind clinical trial", "Vianna Camolesi GC, Prado-Pena IB, Gómez-Caamaño A, et al", "Vianna", "Oral Oncol", 2025, ";164:107266", "10.1016/j.oraloncology.2025.107266"),
    "40233286": ("Clinical Benefit and Safety of Reduced Elective Dose in Definitive Radiotherapy for Head and Neck Squamous Cell Carcinoma: The UPGRADE-RT Multicenter Randomized Controlled Trial", "van den Bosch S, Doornaert PAH, Hoebers FJP, et al", "van den", "J Clin Oncol", 2025, ";43(23):2583-2594", "10.1200/JCO-24-02194"),
    "40520905": ("Efficacy of Acupuncture in Managing Radiation-Induced Xerostomia: An Updated Meta-Analysis", "Tsai RY, Lin SY, Chen CC, et al", "Tsai", "Int J Med Sci", 2025, ";22(11):2802-2815", "10.7150/ijms.110366"),
    "40809028": ("Comparative efficacy and safety of non-pharmacological interventions on treatment-induced xerostomia in head and neck cancer patients: a systematic review and network meta-analysis", "Tai J, Guo A, Chen J, et al", "Tai", "Front Oncol", 2025, ";15:1644178", "10.3389/fonc.2025.1644178"),
    "40823804": ("Validated prediction of xerostomia in a real-world population: a step toward model-guided radiotherapy", "Dalqvist E, Rancati T, Embring A, et al", "Dalqvist", "Acta Oncol", 2025, ";64:1087-1094", "10.2340/1651-226X.2025.43462"),
    "40833933": ("Impact of daily adaptive head and neck radiotherapy on toxicity and quality of life: results of the DARTBOARD phase II randomized trial", "Sher DJ, Avkshtol V, Lin MH, et al", "Sher", "J Natl Cancer Inst", 2025, ";117(12):2488-2494", "10.1093/jnci/djaf232"),
    "40927975": ("Prognostic models for radiation-induced complications after radiotherapy in head and neck cancer patients", "Takada T, Tambas M, Clementel E, et al", "Takada", "Cochrane Database Syst Rev", 2025, ";9(9):CD014745", "10.1002/14651858.CD014745.pub2"),
    "41013422": ("Photobiomodulation for restoring salivary flow after radiotherapy in head and neck cancer: a randomised placebo-controlled trial", "Lopez-Garzon M, Plata-Peregrina MDC, Perez-Sanchez EI, et al", "Lopez-Garzon", "BMC Oral Health", 2025, ";25(1):1468", "10.1186/s12903-025-06735-3"),
    "41161645": ("Parotid-Sparing Versus Conventional Whole Brain Radiation Therapy: A Multi-Institutional Randomized Clinical Trial", "Wang K, Deal AM, Shen CJ, et al", "Wang", "Int J Radiat Oncol Biol Phys", 2026, ";124(4):1024-1032", "10.1016/j.ijrobp.2025.10.022"),
    "41253620": ("Treatment options for radiation-induced xerostomia in patients with head and neck cancer: a systematic review and meta-analysis", "Shrateh ON, Habib A, Ur Rehman Shamsi H, et al", "Shrateh", "Br J Oral Maxillofac Surg", 2026, ";64(1):24-32", "10.1016/j.bjoms.2025.10.003"),
    "41261839": ("Non-Pharmacological Interventions for Improving Xerostomia Among Patients With Head and Neck Cancer: A Systematic Review and Network Meta-Analysis", "Cheng X, Wang L, Ho MH, et al", "Cheng", "Head Neck", 2026, ";48(1):302-316", "10.1002/hed.70100"),
    "41281628": ("Evaluation of submandibular gland function using quantitative 99mTc-pertechnetate scintigraphy in submandibular gland sparing radiotherapy for head-neck cancers, a prospective longitudinal study", "Garg P, Shyama Prem S, Ponnusamy M, et al", "Garg", "Clin Transl Radiat Oncol", 2026, ";56:101066", "10.1016/j.ctro.2025.101066"),
    "41390814": ("Mesenchymal stem cell therapy for radiation-induced xerostomia: a systematic review and network meta-analysis", "Li SS, Tian XD, Song JK, et al", "Li", "Stem Cell Res Ther", 2025, ";17(1):35", "10.1186/s13287-025-04824-2"),
    "41391462": ("Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial", "Frank SJ, Busse PM, Lee JJ, et al", "Frank", "Lancet", 2026, ";407(10524):174-184", "10.1016/S0140-6736(25)01962-2"),
    "41618210": ("Effect of alpha-lipoic acid on salivary secretion in patients undergoing head and neck radiotherapy: a randomized clinical trial", "Anbari F, Heydari SM, Bakhtiari S, et al", "Anbari", "BMC Cancer", 2026, ";26(1):318", "10.1186/s12885-026-15571-9"),
    "41707993": ("Voxel-based Analysis Identifies New Functional Subregions Predictive of Xerostomia After Head and Neck Cancer Radiation Therapy", "Cubero L, Acosta O, Pascau J, et al", "Cubero", "Int J Radiat Oncol Biol Phys", 2026, ";126(1):208-219", "10.1016/j.ijrobp.2026.01.040"),
    "41761023": ("Efficacy of adhesive discs for nocturnal xerostomia after head and neck radiotherapy: a randomized crossover trial", "Schoppmeier CM, Zimmer S, Meyer-Hofmann AM, et al", "Schoppmeier", "Clin Oral Investig", 2026, ";30(3):101", "10.1007/s00784-026-06798-8"),
    "41857438": ("Treatment of Xerostomia with Mesenchymal Stem Cells - A Systematic Review and Meta-Analysis of Clinical Trials", "Hansen J, Carlander AF, Jakobsen KK, et al", "Hansen", "Stem Cell Rev Rep", 2026, ";22(4):1933-1945", "10.1007/s12015-026-11105-9"),
    "41916649": ("Medial retropharyngeal nodal region sparing radiotherapy in nasopharyngeal carcinoma: five year analysis of open label, non-inferiority, multicentre, randomised phase 3 trial", "Wang SX, Tao YL, Gao TS, et al", "Wang", "BMJ", 2026, ";392:e086050", "10.1136/bmj-2025-086050"),
    "42018484": ("Salivary and lacrimal disorders in patients treated with radioiodine for differentiated thyroid cancer", "Bondet de La Bernardie S, Bernier MO, Buffet C, et al", "Bondet", "Eur Thyroid J", 2026, ";15(3):ETJ250402", "10.1530/ETJ-25-0402"),
    "42125696": ("Radiation-induced xerostomia and oncologic outcomes in nasopharyngeal carcinoma treated with comprehensive salivary gland-sparing helical tomotherapy: a prospective study of 266 patients", "Teng F, Liu Q, Meng L, et al", "Teng", "Front Oncol", 2026, ";16:1798736", "10.3389/fonc.2026.1798736"),
    "42153372": ("Botulinum Toxin (Dysport) to Prevent Radiation-Induced Dysfunction of Salivary Glands in Head and Neck Cancer", "Farhan F, Eyvaz-Zadeh I, Forghani S, et al", "Farhan", "Cancer Rep (Hoboken)", 2026, ";9(5):e70576", "10.1002/cnr2.70576"),
    "42216935": ("Results of a Phase 1 Open-Label, Dose-Escalation Study of Gene Therapy With AAV2-hAQP1 for Grade 2 and 3 Radiation-Induced Late Xerostomia and Parotid Gland Hypofunction", "Brennan MT, Passineau MJ, Saunders D, et al", "Brennan", "Int J Radiat Oncol Biol Phys", 2026, ";126(2):330-339", "10.1016/j.ijrobp.2026.04.002"),
    "42319482": ("A randomized controlled trial comparing the effect of salivary substitute and fluoride varnish on radiation caries in irradiated head and neck cancer patients", "Bhandari S, Wadhwa B, Ghoshal S", "Bhandari", "Support Care Cancer", 2026, ";34(7):674", "10.1007/s00520-026-10909-2"),
    "42460130": ("Oral Spermidine Supplementation Preserves Submandibular Gland Function After Radiotherapy: Mechanistic Insights and Use in a Phase II Randomized Clinical Trial", "Min Y, Gao K, Liu Y, et al", "Min", "MedComm (2020)", 2026, ";7(8):e70862", "10.1002/mco2.70862"),
    "42545543": ("Early versus delayed oral sialagogues for the prevention of salivary gland dysfunction after radioiodine therapy in differentiated thyroid cancer: a systematic review", "Frankowski Dagostin A, Rehandhika NY, Potiguara de Souza AL, et al", "Frankowski", "Endocrine", 2026, ";91(1):253", "10.1007/s12020-026-04727-z"),
    "42676913": ("Integrating submandibular gland transfer with proton therapy to preserve salivary function", "Yarlagadda S, Young GD, Rohe RM, et al", "Yarlagadda", "Clin Transl Radiat Oncol", 2026, ";61:101269", "10.1016/j.ctro.2026.101269"),
    "42751136": ("Dose-volume predictors of post-radiation xerostomia in head and neck cancer: A systematic review", "Zhou J, Hou X, Liang W, et al", "Zhou", "Clin Transl Radiat Oncol", 2027, ";62:101282", "10.1016/j.ctro.2026.101282"),
    "42782929": ("Effectiveness of Photobiomodulation as a Treatment for Xerostomia in Patients with Head and Neck Cancer Undergoing Radiotherapy: A Systematic Review and Meta-Analysis", "De La Hoz TQ, Peña YS, Ramírez FQ, et al", "De La", "Dent J (Basel)", 2026, ";14(9):542", "10.3390/dj14090542"),
    "42901049": ("Comparison of intensity-modulated proton therapy (IMPT) and intensity-modulated radiotherapy (IMRT) for oropharyngeal cancer: efficacy and toxicity differ by outcome measure", "You J, You J, Xu B, et al", "You", "ESMO Open", 2026, ";11(11):108602", "10.1016/j.esmoop.2026.108602"),
    "43044774": ("A Phase I/II Trial of the Metalloporphyrin Radioprotectant BMX-001 in Patients With Newly Diagnosed Head and Neck Cancer Receiving Concurrent Radiation Therapy and Cisplatin", "Salans M, Yom SS, Dufault SM, et al", "Salans", "Int J Radiat Oncol Biol Phys", 2026, " (online ahead of print)", "10.1016/j.ijrobp.2026.11.001"),
    "43067442": ("Allogeneic umbilical cord-mesenchymal stem/stromal cells for chronic radiation-induced xerostomia: a phase I study with multimodal functional and imaging assessment", "Švajger U, Mitrovič G, Hartman K, et al", "Švajger", "Int J Radiat Oncol Biol Phys", 2026, " (online ahead of print)", "10.1016/j.ijrobp.2026.10.058"),
}


def cit(pmid):
    t, au, first, j, y, vp, d = CIT[pmid]
    return f"{au}. {j} {y}{vp}" + sp(PL(t, first, y, pmid=pmid, doi=d or None)) + "."


def T(name, comp, items, pmids, tags=(), read=()):
    """Entry: items[0] is the design; citations go second. pmids: main paper first. Abstract is always read; read = further sources."""
    pmids = [pmids] if isinstance(pmids, str) else list(pmids)
    r = [("PubMed abstract" + (f" ({CIT[p][2]} {CIT[p][4]})" if len(pmids) > 1 else ""), f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in pmids]
    tg = list(tags) + ([] if read else [ABS])
    return E(name, comp, [items[0]] + [cit(p) for p in pmids] + list(items[1:]), read=r + list(read), tags=tg)


def R(label, pmid):
    return GR(label, CIT[pmid][0], CIT[pmid][2], CIT[pmid][4], pmid=pmid)


# ================================================================== Toxicity/Parotid
# ------------------------------------------------------------------ dose-response
DOSE = S("after:Normal_Tissue_Tolerance", "Parotid dose-response and planning limits: QUANTEC and later evidence", [
    T("Zhou 2027", "dose-volume predictors of xerostomia, studies published 2013 to August 2025", [
        "Systematic review: 51 studies, 10,789 patients, most treated with IMRT.",
        "Contralateral parotid mean dose was the most consistently validated predictor (moderate-certainty evidence). Several studies found more moderate-to-severe xerostomia when it exceeded 24-26 Gy, and better salivary preservation below 20 Gy.",
        "Support for any specific numerical planning threshold remained limited. Submandibular and oral cavity doses were independently associated with xerostomia; parotid ducts and stem-cell-rich regions are emerging predictors.",
    ], "42751136", [SYST]),
    T("Cochrane 2025 (Takada)", "prognostic (NTCP) models for complications of head and neck radiotherapy", [
        "Systematic review to January 2024: 592 models from 143 articles (140,767 patients). Only 49 models (8%) had low risk of bias and low applicability concerns; 480 (81%) had no external validation.",
        "275 models were for xerostomia; only two were externally validated at least twice. The Groningen model for patient-rated xerostomia at 6 months after IMRT (called Beetz 2012b there) had C-statistics of 0.70 to 0.74 in two validation studies.",
    ], "40927975", [SYST, "Cochrane review"]),
    T("QUANTEC (Deasy 2010)", "dose-volume effects on salivary gland function", [
        "Pooled review; severe xerostomia defined as long-term salivary function under 25% of baseline.",
        "Usually avoided if at least one parotid gland is spared to a mean dose under about 20 Gy, or both glands to under about 25 Gy.",
        "Little loss of function at mean doses under 10-15 Gy; gradual loss at 20-40 Gy; strong reduction (usually over 75%) above 40 Gy. Each parotid mean dose should be kept as low as target coverage allows, even when 20 or 25 Gy cannot be reached.",
        "Submandibular sparing to modest mean doses (under 35 Gy) might reduce symptoms where oncologically safe. The available models were judged imprecise.",
    ], "20171519", ["Pooled review"], read=[("full text (PMC)", PMC + "PMC4041494")]),
    T("Michigan and Utrecht combined (Dijkema 2010)", "single-gland NTCP 1 year after RT", [
        "Prospective data of 222 patients; 384 parotid glands. Complication: stimulated flow under 25% of the pretreatment value.",
        "Lyman-Kutcher-Burman fit on mean dose: TD50 39.9 Gy, m 0.40. Mean doses of 25-30 Gy went with a 17-26% NTCP.",
        "No threshold dose was seen. (The 1999 Michigan model on the original page below gave a TD50 of 28.4 Gy.)",
    ], "20056347", ["Pooled analysis", MODEL]),
    T("Utrecht (Houweling 2010)", "six dose-response models for the parotid gland", [
        "347 patients, prospective; stimulated flow at 1 year, complication under 25% of the pretreatment value.",
        "The mean dose model ranked best; TD50 about 39 Gy.",
    ], "20005639", [MODEL]),
    T("Utrecht (Dijkema 2008)", "parotid dose-response after IMRT vs conventional RT", [
        "221 prospectively evaluated patients (64 IMRT, 157 conventional RT).",
        "At 1 year the curves were similar: TD50 38 Gy with IMRT and 40 Gy with conventional RT.",
        "At equal mean dose the early complication risk was higher after IMRT: relative risk 1.42 (95% CI 1.21-1.67) at 6 weeks, 1.41 (1.12-1.77) at 6 months, 1.21 (0.87-1.68) at 1 year. Mean-dose models describe the first 6 months poorly.",
    ], "18472355", [MODEL]),
    T("Tests of the QUANTEC limits (British Columbia, Washington University, Taiwan, Groningen)", "external validation of the parotid criteria", [
        "Three validation studies.",
        "Moiseenko (66 patients, stimulated whole-mouth flow, compared with a published data set): under 20% severe xerostomia when the less irradiated parotid was kept below 20 Gy; D50 32.4 Gy at 12 months; negative predictive value of the QUANTEC guideline 94% and 90% in the two data sets.",
        "Lee and Fang (95 nasopharynx and 142 squamous cell carcinoma patients, moderate-to-severe patient-rated xerostomia): at 12 months about 13% and 19% with a spared parotid at 20 Gy or less and 25 Gy or less; TD50 43.9 Gy (95% CI 33.2-52.8).",
        "Beetz (307 patients): the criteria could be met in 32% of patients treated with IMRT. Low-risk patients had less xerostomia, but the predicted risk stayed above 20% in elderly patients and in those with minor xerostomia at baseline, even when the criteria were met.",
    ], ["21640505", "23333019", "23998646"], ["Validation studies"]),
    T("PARSPORT dose-response analysis (UK)", "which measure of xerostomia follows parotid dose best", [
        "63 patients of the randomised PARSPORT trial.",
        "Parotid flow gave the strongest association with mean dose: D50 23.4 Gy (20.6-26.2), TD50 26.3 Gy (95% CI 24.0-30.1). LENT SOMA subjective xerostomia: D50 33.3 Gy (26.7-39.8).",
        "In a companion spatial analysis (63 patients, two validation cohorts of 19 and 29), models using the dose distribution predicted better than the mean dose (p=0.001); dose to the lateral and cranial parotid mattered most, and removal of a submandibular gland raised the risk.",
    ], ["23566529", "22444242"], [MODEL]),
], intro="No randomised trial comparing parotid dose limits was found. Mean dose limits come from prospective cohorts; the randomised trials of parotid sparing are under Xerostomia below.")

GLANDS = S("after:Normal_Tissue_Tolerance", "Submandibular glands, oral cavity and parotid subregions: dose-response", [
    T("Michigan (Murdoch-Kinch 2008)", "submandibular gland dose-response", [
        "148 patients; selective submandibular flow before and up to 24 months after RT.",
        "Stimulated flow fell by 1.2% per Gy up to a mean dose of 39 Gy and then stayed near zero. Glands given 39 Gy or less recovered at 2.2% per month; glands above 39 Gy did not. Unstimulated flow fell by 3% per Gy.",
        "Replanning brought the contralateral gland to 39 Gy or less in 5 of 8 patients, at the cost of 2-3 Gy more mean dose to the parotids and swallowing structures.",
    ], "18337023", [PROSP]),
    T("Tata Memorial (Murthy 2018, India)", "submandibular recovery after IMRT with chemotherapy, scintigraphy", [
        "90 patients (180 glands) of a prospective trial.",
        "Excretion fraction fell to 15% of baseline at 12 months and recovered to 38% at 24 months. TD50 36 Gy at 1 year and 44 Gy at 2 years.",
        "Each 1 Gy less mean dose below 54 Gy lowered the probability of severe xerostomia by 2-2.5%.",
    ], "29724411", [PROSP]),
    T("Michigan (Little 2012)", "beyond the parotids: oral cavity and submandibular dose after chemo-IMRT", [
        "Prospective; 78 patients with stage III-IV oropharynx or nasopharynx cancer, followed for 24 months.",
        "After adjustment for parotid and submandibular dose, oral cavity mean dose predicted patient-reported xerostomia (p&lt;.0001) and observer-graded xerostomia.",
        "No threshold was seen, but an oral cavity mean dose under 40 Gy and a contralateral submandibular mean dose under 50 Gy went with little xerostomia at almost all time points.",
    ], "22056067", [PROSP], read=[("full text (PMC)", PMC + "PMC3288420")]),
    T("Beetz 2012 models (Netherlands)", "patient-rated moderate-to-severe xerostomia and sticky saliva at 6 months (EORTC QLQ-H&amp;N35)", [
        "Prospective multicentre cohorts: 178 patients with IMRT and 167 with 3D conformal RT.",
        "IMRT: xerostomia in 51.6%, best predicted by contralateral parotid mean dose and baseline xerostomia (AUC 0.68, 95% CI 0.60-0.76). Sticky saliva in 35.6%, predicted by contralateral submandibular, sublingual and soft palate dose (AUC 0.70, 0.61-0.78).",
        "3D conformal RT: xerostomia predicted by parotid mean dose, age and baseline xerostomia (AUC 0.82).",
    ], ["22516776", "21632133"], [MODEL]),
    T("Utrecht (Dijkema 2012)", "daytime vs night-time xerostomia", [
        "138 patients, submandibular glands not spared; parotid and submandibular flow with questionnaires up to 1 year.",
        "Severe complaints (grade 4-5) at 1 year: 36% in the daytime, 56% at night. Night-time xerostomia followed submandibular function; parotid function influenced daytime xerostomia.",
    ], "22809589", [PROSP]),
    T("Groningen, regeneration-weighted dose (van Rijn-Dekker 2023, 2024)", "dose to the stem-cell-rich region around the main parotid ducts vs the rest of the gland", [
        "2023: NTCP models from 663 patients, validated in 350. The stem-cell-rich region contributed more to xerostomia risk than its share of the mean parotid dose. Pretreatment xerostomia and oral cavity mean dose were the other frequent predictors.",
        "2024: 570 patients with serial flow measurements. 10 Gy more to the stem-cell-rich region lowered parotid flow by 25%; 10 Gy more to the remaining parotid did not (4%). 10 Gy more to the submandibular glands lowered submandibular and sublingual flow by 26%.",
        "Oral cavity dose worsened daytime and submandibular dose night-time xerostomia independently of measured flow.",
    ], ["37150262", "38631537"], [MODEL]),
    T("Swedish validation (Dalqvist 2025)", "published model for grade 2 or higher xerostomia at 6 months, tested in routine care", [
        "674 patients (204 events) treated 2012-2024. Predictors: parotid and submandibular mean doses and baseline xerostomia (baseline score not available in this cohort).",
        "The model overestimated risk slightly and was recalibrated; discrimination was limited (AUC 0.62).",
    ], "40823804", [MODEL]),
    T("Deep learning model (Chu 2025)", "3D dose, CT and contours vs a conventional xerostomia model", [
        "1208 patients from 2 institutes; moderate-to-severe xerostomia at 12 months.",
        "Better in the internal test set (AUC 0.78-0.79 vs 0.74) but not in the external one (0.63 vs 0.66) until retrained on local data (0.66 vs 0.64). Attention maps pointed to the stem-cell-rich parotid region.",
    ], "39147208", [MODEL]),
])

TUB = S("after:Normal_Tissue_Tolerance", "Tubarial glands and PSMA PET", [
    T("Netherlands Cancer Institute and Groningen (Valstar 2021)", "PSMA-positive glandular tissue near the torus tubarius", [
        "PSMA PET/CT of 100 men with prostate or urethral gland cancer, 2 cadavers, and 723 head and neck patients with prospective toxicity data.",
        "All 100 scans showed a bilateral PSMA-positive area, on average 4 cm long; histology showed mainly mucous glands.",
        "Mean dose to the area was associated with grade 2 or higher xerostomia (0.019 per Gy, 95% CI 0.005-0.033, p=.007) and dysphagia (0.016 per Gy, 0.001-0.031, p=.036) at 12 months.",
    ], "32976871", [RETRO]),
    T("Voxel-based analysis of ARTIX patients (Cubero 2026, France)", "which subregions separate patients with and without xerostomia at 12 months", [
        "60 patients with oropharyngeal cancer randomised to standard or weekly adaptive RT; maps compared with a PSMA PET atlas from 13 men with prostate cancer.",
        "Dose was over 11.5 Gy higher in patients with xerostomia in two subregions: contralateral parotid (6.8 cc) and tubarial gland (12.7 cc); AUC 0.88 for each.",
    ], "41707993", ["Secondary analysis"]),
    T("Aral 2024 (Turkey)", "tubarial gland dose and early toxicity", [
        "Prospective single-centre cohort, size not given in the abstract.",
        "No relation between tubarial dose and xerostomia at 3 or 6 months; grade 2 or higher acute dysphagia was related to tubarial mean dose (p=0.020).",
    ], "38646264", [PROSP]),
    T("Yarlagadda 2024 (USA)", "can the tubarial glands be spared", [
        "Replanning of 17 oropharyngeal cancer patients with IMRT.",
        "Mean dose fell by 4.9 Gy (ipsilateral) and 7.0 Gy (contralateral); 39 Gy or less was reached on the contralateral side in 100% vs 70% of plans. No validated dose limit exists.",
    ], "38747190", ["Planning study"]),
], intro="No trial testing whether tubarial gland sparing reduces xerostomia was found.")

# ------------------------------------------------------------------ IMRT
IMRT = S("after:Xerostomia", "Parotid-sparing IMRT vs conventional radiotherapy: randomised trials", [
    T("Gupta 2018", "IMRT vs 2D or 3D RT, curative intent, all head and neck sites", [
        "7 randomised trials, 1155 patients.",
        "Grade 2 or higher acute xerostomia RR 0.64 (95% CI 0.49-0.84), p=0.001; late xerostomia RR 0.44 (0.34-0.57), p=0.00001, at all time points.",
        "Loco-regional relapse HR 0.76 (0.57-1.01), p=0.06; death HR 0.70 (0.57-0.88), p=0.002. The control and survival benefit was confined to nasopharyngeal cancer.",
    ], "29979726", [META]),
    T("De Felice 2020", "IMRT vs 3D conformal RT in squamous cell carcinoma", [
        "3 randomised trials, 213 patients.",
        "Grade 2 or higher xerostomia: acute RR 0.71 (95% CI 0.59-0.86), at 1 year 0.45 (0.31-0.65), at 2 years 0.26 (0.15-0.46). No significant difference in survival or loco-regional control.",
    ], "32111762", [META]),
    T("Marta 2014", "IMRT vs 2D or 3D RT", [
        "5 phase III trials, 871 patients (82% nasopharynx).",
        "Grade 2-4 xerostomia HR 0.76 (95% CI 0.66-0.87), p&lt;0.0001; similar loco-regional control and survival.",
    ], "24332675", [META]),
    T("PARSPORT (UK)", "parotid-sparing IMRT vs conventional RT, pharyngeal cancer (T1-4 N0-3)", [
        "Randomised phase III, 2003-2007, 6 centres, 94 patients (47 vs 47); 60 or 65 Gy in 30 fractions, no concomitant chemotherapy. Primary endpoint: grade 2 or higher xerostomia (LENT SOMA) at 12 months.",
        "Median follow-up 44.0 months. At 12 months 38% (15/39) with IMRT vs 74% (25/34), p=0.0027; at 24 months 29% (9/31) vs 83% (20/24), p&lt;0.0001. Saliva recovery and dry-mouth quality of life were also better.",
        "Acute fatigue of grade 2 or higher was more frequent with IMRT (74% vs 41%, p=0.0015). No difference in other late toxicity, loco-regional control or survival at 24 months.",
        "The submandibular and minor glands within the target volume were not spared.",
    ], "21236730", [P3], read=[("full text (PMC)", PMC + "PMC3033533")]),
    T("Tata Memorial (Gupta 2012, 2020, India)", "IMRT vs 3D conformal RT, T1-3 N0-2b cancer of the oropharynx, larynx or hypopharynx", [
        "Randomised, 2005-2008, 60 patients (32 vs 28); 66 Gy in 30 fractions (IMRT) vs 70 Gy in 35 (3D). Primary endpoint: grade 2 or higher acute salivary toxicity (RTOG).",
        "Acute salivary toxicity 59% (95% CI 42-75) vs 89% (72-97), p=0.009. Late xerostomia and subcutaneous fibrosis were also reduced.",
        "At a median follow-up of 140 months less late xerostomia persisted: at about 10 years 2 of 16 vs 5 of 12 evaluable patients (p=0.082). 10-year loco-regional control 68.7% vs 79.2% (p=0.39) and survival 55.0% vs 44.9% (p=0.49).",
        "Quality of life (58 patients): dry mouth, sticky saliva, mouth opening and several general domains were better with IMRT; none was worse.",
    ], ["22853852", "32938468", "23562564"], [RCT], read=[("full text of the 2020 report (PMC)", PMC + "PMC7493335")]),
    T("Tata Memorial (Ghosh-Laskar 2016, NCT00652613, India)", "IMRT vs 3D conformal RT, T1-3 N0-2b", [
        "Randomised, 2005-2007, 59 patients; median follow-up 70 months.",
        "Grade 2 or higher xerostomia 8 weeks after RT 24% vs 53% (p=.024), and less at later visits. Long-term weight loss 21% vs 50% (p=.038). Similar disease control.",
    ], "26561342", [RCT]),
    T("Hong Kong, Prince of Wales (Kam 2007, Poon 2021)", "IMRT vs 2D RT, T1-2b N0-1 nasopharyngeal carcinoma", [
        "Randomised, 2001-2003, 60 patients. Primary endpoint: observer-rated severe xerostomia at 1 year.",
        "At 1 year 39.3% vs 82.1% (p=.001); fractional stimulated parotid flow 0.90 vs 0.05 (p&lt;.0001). Patient-reported xerostomia did not differ significantly, which the authors link to the other salivary glands.",
        "At a median 15.5 years (21 patients assessed): grade 2 or higher xerostomia 20% vs 90% (p=0.001); 15-year survival 81.5% vs 53.8% (p=0.06).",
    ], ["17971582", "33576030"], [RCT]),
    T("Hong Kong, Queen Mary (Pow 2006)", "IMRT vs conventional RT, T2 N0-1 nasopharyngeal carcinoma", [
        "Randomised, 51 patients.",
        "At 12 months, recovery to at least 25% of the baseline stimulated flow: parotid 83.3% vs 9.5%, whole saliva 50.0% vs 4.8%. Xerostomia symptoms and physical function scores were better with IMRT.",
    ], "17145528", [RCT]),
    T("Peng 2012 (China)", "IMRT vs 2D RT, 616 patients with nasopharyngeal carcinoma", [
        "Randomised, 2003-2008; 5-year survival 79.6% vs 67.1% (p=0.001) with less late toxicity after IMRT. Details: " + NPC + ".",
    ], "22995588", [RCT]),
    T("Non-randomised comparisons (Netherlands, Belgium)", "IMRT vs 3D conformal or conventional RT", [
        "Prospective or retrospective cohorts from the introduction of IMRT.",
        "Braam (56 oropharynx patients): mean parotid dose 33.7 vs 48.1 Gy; flow complications at 6 months 56% vs 81% (p=0.04).",
        "Vergeer (241 patients): mean parotid dose 27 vs 43 Gy; less patient-rated and grade 2 or higher xerostomia at 6 months.",
        "Lambrecht (245 patients, comparison with parotid-sparing 3D RT): late grade 2 or higher xerostomia 23% vs 68% (p&lt;0.001).",
    ], ["16965864", "19111400", "23319256"], ["Non-randomised"]),
])

SUBPAR = S("after:Xerostomia", "Sparing parts of the parotid: stem-cell region, superficial lobe and ducts", [
    T("Groningen stem-cell-sparing trial (Steenbakkers 2022, NCT01955239, Netherlands)", "parotid stem-cell-sparing RT vs standard parotid-sparing RT", [
        "Double-blind randomised trial, 102 patients (48 vs 54), definitive RT. Primary endpoint: over 75% loss of parotid saliva at 12 months.",
        "Mean dose to the stem-cell-rich regions, sparing vs standard: contralateral 11 vs 16 Gy (P=.004), ipsilateral 16 vs 26 Gy (P=.001).",
        "Negative for the primary endpoint: 1 patient (2.8%) vs 2 (4.9%), P=1.00. Pretreatment daytime xerostomia was unbalanced (13% vs 35%, P=.01).",
        "In multivariable analysis the contralateral stem-cell-region dose was the strongest dosimetric predictor of patient-rated daytime and physician-rated grade 2 or higher xerostomia.",
    ], "34563635", [RCT]),
    T("Basis and implementation (van Luijk 2015; van Rijn-Dekker 2024)", "stem cells around the major parotid ducts", [
        "2015: stem and progenitor cells lay around the major ducts in mice, rats and humans; in patients, dose to that region predicted parotid function at 1 year.",
        "2024 planning study (30 patients, 8 institutions): stem-cell-rich region dose fell by a median 4.1 Gy ipsilateral and 3.5 Gy contralateral with photons, lowering the calculated xerostomia risk; with protons (2.2 and 1.9 Gy) the calculated risk did not fall further. Oral cavity dose rose in some patients.",
    ], ["26378247", "39766181"], ["Translational and planning study"]),
    T("SPLS-IMRT trial (Huang 2022, NCT05020067, China)", "superficial-parotid-lobe-sparing vs conventional IMRT, nasopharyngeal carcinoma", [
        "Randomised phase II, 90 patients, 82 analysed for xerostomia (42 vs 40). Primary endpoint: xerostomia at 12 months.",
        "Any xerostomia 83.4% vs 95.0% (P=0.007 as printed); grade 3 0% vs 12.5% (P&lt;0.001). Questionnaire scores did not differ (P=0.194). Fractional unstimulated flow 0.67 vs 0.35 (P=0.024).",
        "3-year loco-regional relapse-free survival 92.5% vs 90.9% and survival 88.9% vs 88.2% (not significant).",
    ], "35817320", [RP2]),
    T("Miah 2015 and 2016 (UK)", "bilateral superficial-lobe sparing (PARSPORT II) vs contralateral parotid sparing (PARSPORT)", [
        "Single-arm phase II of induction chemotherapy and chemo-IMRT (120 patients with midline tumours): 21% had grade 2 or higher subjective xerostomia at 12 months. The 2016 paper compared 71 patients treated with bilateral superficial-lobe sparing with 35 from PARSPORT, not randomised.",
        "Grade 2 or higher subjective xerostomia OR 0.50 (95% CI 0.29-0.86), P=0.012, in favour of bilateral superficial-lobe sparing; recovery of parotid flow at 1 year 67.1% vs 52.8% (P=0.12).",
        "D50 of the superficial lobe 23.5 and 24.0 Gy in the two groups; of the whole gland 28.9 and 25.6 Gy.",
    ], ["26994893", "25474250"], ["Phase II, non-randomised comparison"]),
    T("Nevens 2017 (Belgium)", "what if only the superficial lobe can be spared", [
        "Secondary analysis of 88 patients from two randomised studies, grouped by the dose reached.",
        "Sparing only the contralateral superficial lobe gave more xerostomia than sparing a whole parotid, but less than sparing neither. Sparing both parotids was not significantly better than sparing the contralateral gland alone at 6 or 12 months.",
    ], "28972794", ["Secondary analysis"]),
    T("MR sialography study (Fried 2022, Ahmidouch 2024, USA)", "MR sialography-guided sparing of the parotid ducts, oropharyngeal cancer", [
        "Prospective, 38 patients, compared with a historical cohort.",
        "Moderate or worse patient-reported xerostomia at 6 months 46% (12/26) vs 70% (43/61), p=0.03; at 12 months 36% (8/22) vs 50% (34/68), p=0.08.",
        "Mean dose under 12 Gy to all ducts and under 14 Gy to the intraglandular ducts went with less xerostomia (p&lt;0.01); only 6% and 20% of conventional plans were estimated to meet these values.",
    ], ["35537605", "39288256"], [SA2]),
])

SMG = S("after:Xerostomia", "Submandibular gland sparing", [
    T("Wang 2011 (China)", "IMRT with vs without contralateral submandibular sparing", [
        "Prospective comparison, not randomised: 26 patients at low risk near the gland (spared) vs 26 at high risk (not spared); 47 of 52 were postoperative.",
        "Contralateral submandibular mean dose 20.4 vs 57.4 Gy. Lower xerostomia grade at 2 and 6 months, not at 12 and 18 months. Better unstimulated flow at every time point.",
    ], "20934262", [PROSP]),
    T("Saarilahti 2006 and Collan 2012 (Finland)", "IMRT with vs without contralateral submandibular sparing; later safety series", [
        "2006: 36 patients, 18 spared because of a low risk near the gland. Unstimulated flow at 12 months 60% vs 25% of baseline (P=0.006); grade 2-3 xerostomia in 4 vs 11 patients (P=0.018).",
        "2012: 80 patients, planning aim 28-30 Gy to the spared gland, median follow-up 51 months. No recurrence near spared glands and none in the contralateral neck; 5-year local control 88%.",
    ], ["16564589", "22150115"], [PROSP]),
    T("Garg 2026 (India)", "scintigraphy after submandibular-sparing VMAT", [
        "Prospective, 113 patients, scintigraphy available for 27 with spared and 53 with unspared glands.",
        "Retained function at 12 months 87.0% vs 14.0% (p&lt;0.01). No recurrence near the spared glands during the study.",
    ], "41281628", [PROSP]),
    T("Gensheimer 2014 (USA)", "contralateral submandibular sparing in stage III-IV oropharyngeal cancer, bilateral neck RT", [
        "114 patients, 76 (67%) with the gland spared; median follow-up 30 months.",
        "Mean dose to spared glands 30.7 Gy. Late grade 2 or higher xerostomia 6% vs 41% at 12 months and 3% vs 36% at 24 months (p&lt;0.0007). No marginal recurrence near a spared gland.",
    ], "25424729", [RETRO]),
    T("Multicentre review (Robin 2016, USA)", "contralateral submandibular mean dose under 39 Gy, locally advanced oropharynx", [
        "71 patients, about 80% N2b or higher; mean dose 33 Gy; median follow-up 27.3 months.",
        "No failure in contralateral level IB.",
    ], "25482748", [RETRO]),
    T("Memorial Sloan Kettering (Tam 2015, USA)", "omitting bilateral level IB in node-positive oropharyngeal cancer", [
        "125 patients with chemoradiation, spared vs treated level IB; median follow-up 23.2 months.",
        "2-year loco-regional control 97.5% vs 93.8%, no failure outside the fields. Better patient-reported (P=0.021) and observer-rated (P=0.006) xerostomia. Mean dose to the contralateral submandibular gland 45.0 vs 56.2 Gy and to the oral cavity 35.9 vs 45.2 Gy.",
    ], "26208401", [RETRO], read=[("full text (PMC)", PMC + "PMC5508539")]),
    T("Teng 2019 and 2026 (China)", "helical tomotherapy limiting dose to parotids, contralateral submandibular gland and oral cavity", [
        "2019: prospective, 175 patients. Xerostomia was lower with mean doses under 29.12 Gy (parotids), 29.29 Gy (contralateral submandibular gland) and 31.44 Gy (oral cavity).",
        "2026: 266 patients with nasopharyngeal carcinoma, median follow-up 70.5 months, no control group. Late grade 1-2 xerostomia 9.8%, grade 3 0.4%; 5-year loco-regional recurrence-free survival 92.1%.",
    ], ["31380414", "42125696"], [PROSP]),
], intro="No randomised trial of submandibular gland sparing by radiotherapy planning was found. A hydrogel spacer that displaces the gland has only been tested in cadavers " + "(" + PL(*["Effects of biodegradable hydrogel spacer injection on contralateral submandibular gland sparing in radiotherapy for head and neck cancers", "Rao", 2018], pmid="28985953") + ").")

SGT = S("after:Xerostomia", "Surgical transfer of a submandibular gland before radiotherapy", [
    T("Canadian-led phase III (Jha 2009, Rieger 2012, NCT00168181)", "submandibular gland transfer to the submental space vs oral pilocarpine during RT and for 3 months after", [
        "Randomised, multicentre; closed early after an interim analysis of 120 patients at 6 months.",
        "Median baseline flow 0.04 vs 0.01 mL/minute (p=.001), stimulated flow 0.18 vs 0.05 mL/minute (p=.003). Better scores for amount (p=.017) and consistency of saliva (p=.005).",
        "Functional substudy (69 patients, 36 vs 33): better swallowing outcomes and quality of life with transfer; no difference in speech.",
    ], ["19107948", "21416547"], [P3]),
    T("Zhang 2014 (China)", "submandibular gland transfer vs no transfer, nasopharyngeal carcinoma, conventional RT", [
        "Randomised, 65 patients (32 vs 33); submental lead block.",
        "At 60 months moderate or severe xerostomia 15.4% vs 76.9% (P&lt;0.001). 5-year survival 81.3% vs 78.8% (P=0.806).",
    ], "24555575", [RCT]),
    T("Sood 2014", "salivary gland transfer", [
        "7 articles, 177 patients, mean follow-up 22.7 months.",
        "Xerostomia prevented in 82.7% (95% CI 76.6-87.7). At 12 months unstimulated flow was 75% vs 11% and stimulated flow 86% vs 8% of baseline compared with controls.",
    ], "24189058", [META]),
    T("Wu 2015", "submandibular gland transfer", [
        "7 trials, 369 participants; an erratum was published.",
        "Highly effective without serious adverse events according to the authors, who ask for more randomised trials; the abstract gives no pooled figures.",
    ], "25823449", [META]),
    T("RTOG 0244 (USA and Canada)", "gland transfer with neck dissection, then postoperative RT without IMRT", [
        "Single-arm phase II, 44 analysable patients. Transfer done per protocol or with acceptable variation in 77.3%.",
        "Grade 2 acute xerostomia 20.9%; counting two patients who started amifostine or pilocarpine, 25.6% failed. 2-year survival 76.4%.",
    ], "22541957", [SA2]),
    T("Scrimger 2018 (Canada)", "gland transfer plus postoperative tomotherapy (60 Gy in 30 fractions)", [
        "Single-arm phase II, 40 patients.",
        "No or mild xerostomia in 89% at 12 months; flow about 75% of the pre-RT level.",
    ], "30175876", [SA2]),
    T("Planning studies (Kutuk 2022, Yarlagadda 2026, USA)", "does transfer still lower the dose with modern techniques", [
        "Plans on the transferred and original gland position in oropharyngeal cancer.",
        "IMRT (18 patients): no significant difference, submandibular mean dose 27.53 vs 29.61 Gy. Intensity-modulated protons (17 patients): contralateral submandibular mean dose 20.22 vs 32.92 Gy (p&lt;0.001).",
    ], ["35243719", "42676913"], ["Planning study"]),
], intro="The randomised trials date from before routine IMRT with submandibular sparing.")

TECHN = S("after:Xerostomia", "Smaller volumes, lower elective dose, adaptive radiotherapy and protons: effect on xerostomia", [
    T("ARTIX (France)", "weekly adaptive vs standard IMRT with chemotherapy, stage III-IVB oropharynx", [
        "Randomised phase III, 132 patients; no difference in stimulated salivary flow at 12 months (630 vs 584 mg/min, P=.64), although parotid excretion on scintigraphy was better (48% vs 41%, P=.02). Full entry: " + TECH + ".",
    ], "37261806", [P3]),
    T("DARTBOARD (NCT04883281, USA)", "daily online adaptive RT with 1 mm margins vs image-guided RT with 5 mm margins; involved-nodal RT in both arms", [
        "Randomised phase II, 50 patients (24 vs 26). Primary endpoint: patient-reported xerostomia at 1 year.",
        "Lower mean dose to the ipsilateral parotid and both submandibular glands, but no difference in the xerostomia score at 1 year: adjusted difference 10.0 (95% CI -4.7 to 24.7), P=.58. Less acute dermatitis (P=.01). See " + TECH + ".",
    ], "40833933", [RP2], read=[("full text (PMC)", PMC + "PMC13338754")]),
    T("UPGRADE-RT (Netherlands)", "elective neck dose 43 vs 50 Gy, definitive RT without chemotherapy", [
        "Randomised, 300 patients (2:1); the primary endpoint, normalcy of diet at 1 year, did not differ (91.6 vs 92.6).",
        "Moderate-to-severe dry mouth at 3 months 46% vs 60% (RR 0.76, 95% CI 0.60-0.97, P=.025), an exploratory finding. 2-year recurrence in electively irradiated nodes 4.9% vs 4.3%. See " + TECH + ".",
    ], "40233286", [RCT], read=[("full text (PMC)", PMC + "PMC12316137")]),
    T("Medial retropharyngeal node sparing (China)", "sparing vs standard elective volume, nasopharyngeal carcinoma, 568 patients", [
        "Randomised phase III; at 5 years less grade 2 or higher dry mouth (16% vs 25%, P=0.02) with similar local control. Full entry: " + NPC + ".",
    ], "41916649", [P3, NONINF]),
    T("MD Anderson-led phase III (NCT01893307, USA) and pooled analysis", "intensity-modulated protons vs IMRT, oropharyngeal cancer", [
        "Phase III, 440 patients: grade 3 xerostomia 33% vs 45%. Pooled analysis of two phase III trials and one matched cohort: grade 3 xerostomia or oral dryness 19.9% vs 32.5%, RR 0.72 (95% CI 0.54-0.95). Full entries: " + PROT + ".",
    ], ["41391462", "42901049"], [P3, META], read=[("full text of the trial (PMC)", PMC + "PMC12812248")]),
    T("Parotid-sparing whole-brain RT (Wang 2026, USA)", "3D whole-brain fields sparing the parotids (V20 Gy up to 25%, no C1-C2 coverage) vs conventional fields", [
        "Randomised, 3 centres, 2018-2021, 56 patients, 48 analysed; 30-35 Gy in 10-15 fractions. Mean parotid dose 10 vs 17 Gy.",
        "Primary endpoint not met: 15-point or greater worsening of the xerostomia score at 1 month 16% vs 12% (P=.56). At the end of RT 22% vs 52% (P=.05). No marginal relapse in either arm.",
    ], "41161645", [RCT]),
])

RAI = S("after:After_I-131_Administration", "Salivary damage after radioiodine: frequency and prevention", [
    T("Bondet de La Bernardie 2026", "salivary and lacrimal damage after radioiodine for differentiated thyroid cancer", [
        "38 studies (2000-2024), 16 in the meta-analyses.",
        "Pooled prevalence of xerostomia 60% (95% CI 28-85) within 2 months and 17% (10-28) after more than 1 year; more frequent with higher activity.",
    ], "42018484", [META]),
    T("Auttara-Atthakorn 2022", "prevention of salivary damage from radioiodine", [
        "12 randomised trials, 667 participants.",
        "Possible benefit from parotid massage, aromatherapy, vitamin E, selenium and bethanechol; amifostine inconsistent; pilocarpine and vitamin C without effect. All trials were small.",
    ], "36105397", [SYST]),
    T("Cochrane 2009 (Ma)", "amifostine vs placebo before high-dose radioiodine", [
        "2 randomised trials, 130 patients.",
        "No significant difference in xerostomia.",
    ], "19821441", ["Cochrane review"]),
    T("Dagostin 2026", "sialagogues started within 24 hours vs later", [
        "3 observational studies, 818 adults.",
        "Conflicting: two studies found more acute sialadenitis with early stimulation (54.7-63.8% vs 34.4-36.8%), the newest found less salivary damage (4.78% vs 15.22%).",
    ], "42545543", [SYST]),
])

# ================================================================== HN-supportive_care
GUIDE = G("after:Xerostomia", "Salivary gland hypofunction and xerostomia: ISOO/MASCC/ASCO 2021", [
    ("Prevention, IMRT:", "Use IMRT to spare the major and minor salivary glands from higher doses in head and neck cancer." + refs(R("PARSPORT", "21236730"), R("Kam 2007", "17971582"), R("Pow 2006", "17145528"), R("Gupta 2012", "22853852")),
     "Evidence-based; evidence quality high; strength strong"),
    ("Prevention, other techniques:", "Other radiation modalities that limit the dose to, and the irradiated volume of, the salivary glands as well as or better than IMRT may be offered.", "Informal consensus; low; strong"),
    ("Prevention, acupuncture:", "May be offered during head and neck RT." + refs(R("Garcia 2019", "31808921"), R("Meng 2012", "22072272")), "Evidence-based; intermediate; moderate"),
    ("Prevention, bethanechol:", "May be offered during head and neck RT." + refs(R("Jaguar 2015", "25890572"), R("Jham 2007", "16798061")), "Evidence-based; low; weak"),
    ("Prevention, vitamin E and other antioxidants:", "Should not be used, partly because of a possible adverse effect on cancer outcomes.", "Informal consensus; low; weak"),
    ("Prevention, no recommendation for or against (insufficient evidence):",
     "Submandibular gland transfer (evidence with contemporary RT lacking); oral pilocarpine, amifostine with contemporary RT, and low-level laser therapy during RT; also N-acetylcysteine rinse, Chinese herbal mouthwash, local clonidine, concurrent nedaplatin, boost RT, hyper- or hypofractionated RT, intra-arterial chemoradiation, minocycline, melatonin, nimotuzumab, zinc sulfate, propolis, viscosity-reducing spray, transcutaneous nerve stimulation, parotid massage, thyme honey and human epidermal growth factor.", ""),
    ("Treatment, topical:", "Mucosal lubricants or saliva substitutes may be offered.", "Evidence-based; intermediate; strong"),
    ("Treatment, salivary reflex stimulation:", "Sugar-free lozenges, acidic candies (special preparations in dentate patients) or sugar-free, non-acidic chewing gum may be offered.", "Evidence-based; intermediate; moderate"),
    ("Treatment, pilocarpine and cevimeline:", "Oral pilocarpine, and cevimeline where available, may be offered after RT for head and neck cancer; the effect on gland function may be limited." + refs(R("Johnson 1993", "8326972"), R("LeVeque 1993", "8501499"), R("Chambers 2007", "17379432")), "Evidence-based; high; strong"),
    ("Treatment, acupuncture:", "May be offered after RT." + refs(R("ARIX", "23104718")), "Evidence-based; low; weak"),
    ("Treatment, electrostimulation:", "Transcutaneous or acupuncture-like transcutaneous electrostimulation of the glands may be offered after RT." + refs(R("RTOG 0537", "25841622")), "Evidence-based; low; weak"),
    ("Treatment, no recommendation for or against:", "Ginger extract and mesenchymal stem cells (insufficient evidence).", ""),
], cit("34283635") + " Trials published to June 2020; the acupuncture trial WF-97115, LEONIDAS-2 and the randomised stem cell trial below are later. The supporting papers were selected for this page, not copied from the guideline. No newer version was found in December 2026; the same group updated its review of prevention in 2025 (below). Read at: "
   + a("https://discovery.ucl.ac.uk/10132425/1/jco.21.01208.pdf", "full guideline (UCL Discovery)") + "; " + a("https://pubmed.ncbi.nlm.nih.gov/34283635/", "PubMed abstract") + ".")

SECR = S("after:Xerostomia", "Established xerostomia: pilocarpine and cevimeline", [
    T("Mercadante 2017", "treatments for established radiation-induced xerostomia", [
        "20 randomised trials, 1732 patients; 6 in the meta-analysis.",
        "Pilocarpine and cevimeline reduced symptoms and raised flow compared with placebo; size, duration and clinical meaning of the effect were unclear. No or very weak evidence for the other treatments.",
    ], "28249650", [META]),
    T("Cheng 2016", "pilocarpine vs placebo, established xerostomia", [
        "6 studies, 752 patients; 3 pooled.",
        "Symptom score better by 12 points on a visual analogue scale (mean difference 12.00, 95% CI 1.93-22.08, P=.02). Sweating OR 3.71 (2.34-5.86); no difference in rhinitis or nausea.",
    ], "26563850", [META]),
    T("Fixed-dose trial (Johnson 1993, USA)", "pilocarpine 5 mg or 10 mg three times daily vs placebo for 12 weeks", [
        "Double-blind randomised trial, 207 patients who had received at least 40 Gy.",
        "Oral dryness improved in 44% with 5 mg vs 25% with placebo (P=0.027); overall improvement 54% vs 25% (P=0.003). Speaking 33% vs 18% (P=0.037). Results with 10 mg were comparable.",
        "Saliva production rose but did not correlate with symptom relief. Withdrawal for adverse effects 6% (5 mg) and 29% (10 mg), mainly sweating.",
    ], "8326972", [RCT]),
    T("Dose-titration trial (LeVeque 1993, USA)", "pilocarpine 2.5, then 5, then 10 mg three times daily (4 weeks each) vs placebo", [
        "Double-blind randomised trial, 162 patients.",
        "Better global assessment (P=.035) and less use of comfort agents (P=.020); improvement in dryness of borderline significance (P=.057). Best results after 8-12 weeks of treatment at over 2.5 mg three times daily.",
        "The integrated report of both trials (369 patients) confirms the global benefit; adverse events rose with dose.",
    ], ["8501499", "7852133"], [RCT]),
    T("As-needed pilocarpine (Watanapokasin 2024, Thailand)", "pilocarpine as needed vs placebo, 2 weeks each", [
        "Double-blind crossover trial, 20 patients completed.",
        "Lower Xerostomia Inventory scores with pilocarpine (p&lt;0.001); one withdrawal for side effects. The confidence interval printed in the abstract does not contain the printed mean difference, so no effect size is given here.",
    ], "38813852", [SRCT]),
    T("Cevimeline studies 003 and 004 (Chambers 2007, USA)", "correction to the entry on the original page below", [
        "Two double-blind randomised trials, 570 patients; cevimeline 30 mg three times daily (45 mg allowed from week 6) vs placebo for 12 weeks.",
        "Dry mouth improved in 47.4% vs 33.3% (p=0.0162) in study 003; no difference in study 004, where the placebo response was 47.6%.",
        "It was the <b>unstimulated</b> flow that rose more with cevimeline in both studies (p=0.0093 and p=0.0215); stimulated flow did not differ.",
    ], "17379432", [RCT]),
    T("Cevimeline: long-term safety and a second placebo-controlled trial", "cevimeline 45 mg three times daily for 52 weeks (open label); 30 mg vs placebo for 6 weeks (Witsell 2012)", [
        "Open-label study in 255 patients; double-blind multicentre randomised trial (number of patients not in the abstract).",
        "Open label: treatment-related adverse events 68.6%, sweating 47.5%, grade 3 5.9%; 17.6% stopped because of adverse events; dry mouth improved in 59.2%.",
        "Witsell: no significant difference in oral-health impact or quality of life.",
    ], ["17855005", "22231734"], ["Open-label study", RCT]),
])

AMI = S("after:Xerostomia", "Amifostine during radiotherapy", [
    T("Cochrane 2017 (Riley)", "all drugs given to prevent radiation-induced dry mouth", [
        "39 randomised trials, 3520 participants, 14 comparisons (search to September 2016). Radiation techniques excluded.",
        "Amifostine, grade 2 or higher xerostomia: end of RT RR 0.35 (95% CI 0.19-0.67); up to 3 months RR 0.66 (0.48-0.92); up to 12 months RR 0.70 (0.40-1.23), not significant (low-quality evidence).",
        "Harms of amifostine: vomiting RR 4.90 (2.87-8.38), hypotension 9.20 (2.84-29.83), nausea 2.60 (1.81-3.74), allergic response 7.51 (1.40-40.39).",
        "Insufficient evidence for pilocarpine (more sweating, RR 2.98, 1.43-6.22), palifermin, bethanechol, Chinese medicines, selenium, polaprezinc and others.",
    ], "28759701", ["Cochrane review", META]),
    T("Individual patient data meta-analysis (Bourhis 2011)", "amifostine vs none with RT or chemoradiotherapy: survival", [
        "12 trials, 1119 patients (65% head and neck, 33% lung); median follow-up 5.2 years.",
        "Death HR 0.98 (95% CI 0.84-1.14), P=.78; progression, relapse or death HR 1.05 (0.90-1.22), P=.53. No evidence of tumour protection.",
    ], "21576630", [META]),
    T("Gu 2014", "amifostine vs placebo or observation, head and neck RT", [
        "17 randomised trials, 1167 patients.",
        "Late xerostomia RR 0.60 (95% CI 0.49-0.74), acute grade 2-4 xerostomia RR 0.70 (0.52-0.96). With concomitant chemoradiotherapy neither was significant: late RR 0.40 (0.13-1.24), acute RR 0.35 (0.02-5.44).",
    ], "24788761", [META]),
    T("Sasse 2006", "amifostine with RT, all tumour sites", [
        "14 randomised trials, 1451 patients.",
        "Acute xerostomia OR 0.24 (95% CI 0.15-0.36), late xerostomia OR 0.33 (0.21-0.51); complete response OR 1.81 (1.10-2.96) in favour of amifostine.",
    ], "16198504", [META]),
    T("WR-38 (Brizel 2000, Wasserman 2005; international)", "daily intravenous amifostine 200 mg/m2 before each fraction vs RT alone", [
        "Randomised phase III, open label, 303 patients (150 vs 153); 50-70 Gy at 1.8-2.0 Gy, no chemotherapy.",
        "Grade 2 or higher xerostomia: acute 51% vs 78% (P&lt;.0001), chronic 34% vs 57% (P=.002). No effect on mucositis. Nausea or vomiting at least once in 53%.",
        "2-year results: less grade 2 or higher xerostomia over 2 years (p=0.002) and more patients with meaningful unstimulated flow at 24 months (p=0.011).",
        "Loco-regional control 58% vs 63%, disease-free survival 53% vs 57% and survival 71% vs 66% at 2 years; not significantly different. An erratum to the 2000 paper was published.",
    ], ["11013273", "16253773"], [P3]),
    T("Buentzel 2006 (Europe and USA)", "intravenous amifostine vs placebo with carboplatin chemoradiotherapy", [
        "Double-blind randomised phase III, 132 patients (67 vs 65).",
        "Negative: grade 2 or higher acute xerostomia 39% vs 34% (p=0.715), late 37% vs 24% (p=0.235). More grade 3 or higher treatment-related adverse events: 42% vs 20% (p=0.008). No difference in tumour outcome at 1 year.",
    ], "16243440", [P3]),
    T("GORTEC 2000-02 (Bardet 2011, France)", "amifostine intravenous (200 mg/m2) vs subcutaneous (500 mg), RT without chemotherapy", [
        "Randomised phase III, 291 patients (143 vs 148). Primary endpoint: late xerostomia at 1 year.",
        "Compliance 69% vs 71%. Grade 2 or higher xerostomia at 1 year 37% (intravenous) vs 62% (subcutaneous), P=.005; at 2 years 36% vs 51% (P=.19), at 3 years 32% vs 41% (P=.63).",
        "Subcutaneous: less hypotension (8% vs 19%), more skin rash (21% vs 9%). Subcutaneous use was not superior.",
    ], "21115863", [P3]),
    T("Royal Adelaide trial (Lee 2019, Australia)", "intravenous amifostine vs placebo, at least 75% of the parotids given 40 Gy or more", [
        "Double-blind randomised trial, 2001-2004, closed early with 44 of 200 planned patients.",
        "Grade 2 or higher salivary toxicity: acute 80% vs 76% (P=1.00), late at 12 months 66% vs 82% (P=0.22). More fatigue (85% vs 33%). The authors do not support its use.",
    ], "30461207", [RCT]),
    T("Haddad 2009 (USA)", "daily subcutaneous amifostine vs none with concomitant-boost RT (72 Gy) and carboplatin-paclitaxel", [
        "Randomised phase II, 58 patients (29 vs 29).",
        "Negative: grade 2 xerostomia 41% in both arms, no difference in saliva production. Grade 3 skin toxicity in 11 patients limited amifostine.",
    ], "19634161", [RP2]),
    T("Smaller positive trials (Vacha 2003, Germany; Veerasarn 2006, Thailand)", "amifostine vs none", [
        "Randomised; 56 patients with postoperative carboplatin chemoradiotherapy (250 mg daily) and 67 patients with RT.",
        "Vacha: less acute xerostomia, a trend for less mucositis. Veerasarn: acute xerostomia 39% vs 82%; salivary function returned to normal in 36.3% vs 9.1%.",
    ], ["12789464", "17214057"], [SRCT]),
], intro="The 2021 guideline found the evidence insufficient for amifostine with contemporary radiotherapy. The Dutch three-arm trial (Jellema 2006) is on the original page below; besides the 6-month RTOG result given there, patient-rated xerostomia worsened less with amifostine over the 2 years (P=.01), with no difference between 3 and 5 doses per week.")

PILO = S("after:Xerostomia", "Pilocarpine, bethanechol and other drugs given during radiotherapy", [
    T("Yang 2016", "pilocarpine vs placebo or none during RT", [
        "6 randomised trials (8 articles), 736 patients (369 vs 367).",
        "Higher unstimulated flow at 3-6 months and lower clinician-rated grade. Patient-reported xerostomia not better in the first 3 months, better at 6 months. No effect on stimulated flow. The Cochrane review (above) judged the evidence insufficient.",
    ], "26867879", [META]),
    T("RTOG 97-09 (Scarantino 2006, Fisher 2003, USA)", "pilocarpine 5 mg four times daily vs placebo during RT (named without results on the original page)", [
        "Placebo-controlled randomised phase III, 1998-2000, 249 patients randomised, 245 evaluable; at least 50% of the major salivary gland volume given 50 Gy or more.",
        "Unstimulated flow after RT was higher with pilocarpine; stimulated flow did not differ. No effect on mucositis.",
        "No difference in patient-reported xerostomia or quality of life (214 patients analysed; questionnaire compliance 65% at 3 months and 50% at 6 months).",
    ], ["16724649", "12788192"], [P3]),
    T("Warde 2002 (Canada)", "pilocarpine 5 mg three times daily during RT and for 1 month after vs placebo", [
        "Double-blind randomised phase III, 130 patients, at least 50% of both parotids in the fields. Primary endpoint: patient-rated xerostomia at 3 months.",
        "Negative: no difference in xerostomia up to 6 months (p=0.92), grade 3-4 mucositis (56.3% vs 50.8%) or quality of life.",
    ], "12182969", [P3]),
    T("Burlage 2008 (Netherlands)", "pilocarpine vs placebo during RT", [
        "Double-blind randomised trial, 170 patients. Primary endpoint: parotid flow complication up to 12 months.",
        "No difference in the primary endpoint or in xerostomia scores. In patients with a mean parotid dose above 40 Gy, less loss of parotid flow at 1 year (p=0.03).",
    ], "17869018", [RCT]),
    T("Bethanechol (Moral Nakamura 2023)", "bethanechol during RT vs placebo or artificial saliva", [
        "3 studies, 170 patients.",
        "Resting flow after RT better (standardised mean difference 0.45, 95% CI 0.04-0.86, P=0.03), stimulated flow after RT better (0.66, 0.28-1.03, P&lt;0.001).",
        "The trials: Jham (43 patients, vs artificial saliva, higher resting flow just after RT, p=0.03) and Jaguar (97 patients, double-blind, better salivary parameters).",
    ], ["37207874", "25890572", "16798061"], [META]),
    T("Antioxidants: vitamins C and E (Chung 2016), alpha-lipoic acid (Anbari 2026)", "supplement vs placebo during RT", [
        "Double-blind randomised trials with 45 and 20 patients.",
        "Vitamins C and E: xerostomia improved between 1 and 6 months in the supplement group only; scintigraphy did not differ. The 2021 guideline advises against antioxidants.",
        "Alpha-lipoic acid 1200 mg daily: no difference in unstimulated flow or symptoms.",
    ], ["27048670", "41618210"], [SRCT]),
    T("Spermidine (Min 2026, NCT07035626, China)", "oral spermidine 1 mg daily vs placebo, from 1 week before to 1 week after RT", [
        "Double-blind single-centre randomised phase II, 58 patients (29 vs 29). Primary endpoint: mean xerostomia questionnaire score.",
        "Clinical xerostomia at 3 months 48.28% vs 79.31% (p=0.0391); no difference during RT or at its end. No grade 3-4 adverse events. Follow-up only 3 months.",
    ], "42460130", [RP2], read=[("full text (PMC)", PMC + "PMC13370102")]),
    T("Botulinum toxin into the submandibular glands before RT", "toxin vs saline: Teymoortash 2016 (Germany), Nieri 2023 (USA), Farhan 2026 (Iran)", [
        "Three pilot randomised trials with 12, 20 and 16 patients.",
        "Teymoortash: no difference in scintigraphic function between treated and saline-injected glands. Nieri: no further fall in flow at 6 weeks with toxin. Farhan: basal saliva volume at 6 months 5.0 vs 2.0 cc (p&lt;0.001). No safety signal.",
    ], ["26991494", "37403447", "42153372"], [SRCT]),
    T("BMX-001 (Salans 2026, NCT02990468, USA)", "manganese porphyrin radioprotector with cisplatin chemoradiotherapy", [
        "Single-arm phase I/II, 29 patients; median follow-up 24 months.",
        "Grade 2 or higher xerostomia acute 17.9%, chronic 9.1%; grade 3 mucositis 41.4%. No control group.",
    ], "43044774", [SA2]),
])

ACU = S("after:Xerostomia", "Acupuncture and electrostimulation", [
    T("Gu 2025", "acupuncture vs sham or standard care, prevention and treatment", [
        "8 randomised trials, 1273 participants; 6 pooled (search to July 2024).",
        "Better patient-reported xerostomia than standard care: SMD -0.20 (95% CI -0.38 to -0.02); not better than sham: -0.06 (-0.29 to 0.16). No difference in salivary flow.",
    ], "39600262", [META]),
    T("Tsai 2025 and Ni 2020", "acupuncture for radiation-induced xerostomia", [
        "11 randomised trials with 1271 participants, and 8 with 725 (3 pooled).",
        "Tsai: moderate increase in flow and fewer symptoms than control interventions; traditional acupuncture better than transcutaneous stimulation. Ni: better symptoms than sham (mean difference -3.05, 95% CI -5.58 to -0.52), no difference in flow; all trials at high risk of bias.",
    ], ["40520905", "33307864"], [META]),
    T("Wake Forest NCORP trial WF-97115 (Cohen 2024, NCT02589938, USA)", "true acupuncture vs sham acupuncture vs oral hygiene alone, chronic grade 2-3 xerostomia at least 12 months after bilateral RT", [
        "Randomised, blinded for true vs sham, 33 sites, 2013-2021, 258 patients (86 per arm); twice weekly for 4 weeks, 4 more weeks for minor responders. Primary endpoint: xerostomia questionnaire at week 4.",
        "Score 50.6 vs 55.0 (sham) vs 57.3 (oral hygiene). True vs oral hygiene -6.67 (95% CI -11.08 to -2.27), P=.003. True vs sham -4.41 (-8.62 to -0.19), P=.04, not significant after adjustment for multiple comparisons. Sham vs oral hygiene not different.",
        "Quality of life was better with true acupuncture than with oral hygiene at week 4 and than with both controls at week 12.",
    ], "38739392", [RCT]),
    T("MD Anderson and Fudan (Garcia 2019, NCT01266044, USA and China)", "true vs sham acupuncture vs standard care three times weekly during RT, oropharynx and nasopharynx", [
        "Randomised phase III, 2011-2015, 399 patients, 339 analysed. Primary endpoint: xerostomia questionnaire 1 year after RT.",
        "Score 26.6 (true) vs 31.3 (sham) vs 34.8 (standard care): true vs standard P=.001; true vs sham P=.06. Clinically significant xerostomia 34.6% vs 47.8% vs 55.1% (P=.009).",
        "The sites differed: true was better than sham only in Shanghai; in Houston sham was as good as true acupuncture and better than standard care.",
    ], "31808921", [P3]),
    T("Fudan (Meng 2012, China)", "acupuncture three times weekly during RT vs standard care, nasopharyngeal carcinoma", [
        "Randomised, 86 patients (40 vs 46), no sham arm.",
        "Clinically significant difference in the xerostomia questionnaire at 6 months, RR 0.38 (95% CI 0.19-0.76) in favour of acupuncture; scores lower from week 3 on.",
    ], "22072272", [RCT]),
    T("ARIX (Simcock 2013, UK)", "8 weekly group acupuncture sessions vs 2 oral care education sessions, chronic xerostomia over 18 months after RT", [
        "Randomised crossover, 7 centres, 145 patients.",
        "Fewer reports of severe dry mouth (OR 2.01, P=0.031), sticky saliva (OR 1.67, P=0.048) and waking to drink (OR 1.71, P=0.013). No change in measured saliva.",
    ], "23104718", [RCT]),
    T("RTOG 0537 (Wong 2015, Wyatt 2016, USA and Canada)", "acupuncture-like transcutaneous nerve stimulation (24 sessions) vs pilocarpine 5 mg three times daily for 12 weeks", [
        "Randomised phase III, 148 patients, 96 evaluable at 9 months. Primary endpoint: change in the xerostomia quality of life scale at 9 months.",
        "No significant difference: median change -0.53 vs -0.27 (P=.45). Responders at 9 months 81% vs 72% (P=.34), at 15 months 83% vs 63% (P=.04). Grade 3 or lower adverse events 20.8% vs 61.6%.",
        "No difference on the RTOG-modified head and neck symptom score.",
    ], ["25841622", "26914104"], [P3]),
    T("LEONIDAS-2 (Mercadante 2024, UK)", "intraoral neuro-electrostimulating device vs sham device for 12 months", [
        "Double-masked randomised phase III, 86 patients. Primary endpoint: 30% improvement on the xerostomia visual analogue scale at 12 months.",
        "Negative for the primary and all secondary clinical and quality of life endpoints; an exploratory analysis of the EORTC dry mouth score favoured the device.",
    ], "36933846", [P3]),
], intro="The Korean pilot trial on the original page had 12 patients.")

PBM = S("after:Xerostomia", "Photobiomodulation, hyperbaric oxygen and humidification", [
    T("De La Hoz 2026", "photobiomodulation vs control, head and neck RT", [
        "7 randomised trials (search to October 2025).",
        "Less oral pain (mean difference -0.76, 95% CI -1.33 to -0.20). Pooled effects on stimulated and unstimulated flow favoured treatment but were not significant (I2 over 90%; low to very low certainty).",
    ], "42782929", [META]),
    T("Louzeiro 2020", "photobiomodulation to prevent hyposalivation", [
        "6 controlled trials, 5 pooled.",
        "Unstimulated flow higher by 0.20 mL/min (95% CI 0.10-0.30), stimulated by 0.27 mL/min (0.08-0.46), with extreme heterogeneity (I2 96% and 95%). The same group's sham-controlled trial (21 patients) found no difference in flow or xerostomia.",
    ], ["33039721", "32570059"], [META]),
    T("Recent randomised trials (Camolesi 2025, Lopez-Garzon 2025; Spain)", "photobiomodulation during RT vs standard care; for chronic xerostomia vs sham", [
        "Single-blind, 53 patients; double-blind, 31 patients.",
        "During RT: better salivary function and less mucositis progression, no difference in xerostomia. Chronic xerostomia: unstimulated flow 0.22 vs 0.05 mL/min after treatment (p=0.051), patient-reported outcomes less definite.",
    ], ["40184883", "41013422"], [SRCT]),
    T("Hyperbaric oxygen (Teguh 2009, Netherlands; Fox 2015)", "30 sessions soon after RT vs none; systematic review", [
        "Randomised trial with 19 patients; review of 7 studies (246 patients), of which 2 controlled.",
        "Teguh: better dry mouth (p=0.009) and sticky saliva (p=0.01) scores. Fox: possible long-term symptom benefit, limited by the lack of randomised trials.",
    ], ["19386439", "26093680"], [SRCT, SYST]),
    T("TROG 07.03 RadioHUM (Macann 2014, Australia and New Zealand)", "home humidification from day 1 of RT vs none", [
        "Randomised phase III, 210 patients. Primary endpoint: clinical mucositis of grade 2 or higher (area under the curve); xerostomia is not reported in the abstract.",
        "No significant difference in the primary endpoint; fewer days in hospital (P=.017). Only 42% met the compliance benchmark.",
    ], "24521675", [P3]),
    T("Criswell 2001 (USA)", "heated supersaturated humidification by nasal cannula vs bedside humidifier", [
        "Randomised crossover pilot trial in established xerostomia.",
        "No significant difference.",
    ], "11404610", [SRCT]),
])

TOP = S("after:Xerostomia", "Saliva substitutes, chewing gum, herbal and self-care measures", [
    T("Network meta-analyses 2025-2026 (Cheng 2026; Tai 2025)", "non-pharmacological measures", [
        "46 randomised trials with 3802 patients, and 30 with 1595.",
        "Cheng: multimodal programmes (mostly herbal medicine with another treatment) ranked first for symptoms, incidence and unstimulated flow; acupuncture beat passive controls on all outcomes.",
        "Tai: vs standard care, mouthwash improved the xerostomia questionnaire most (SMD -0.70, 95% CI -1.38 to -0.01) and moisturising gel the visual analogue score (-1.55, -2.31 to -0.80).",
        "The rankings rest on small, varied trials and the two analyses disagree.",
    ], ["41261839", "40809028"], ["Network meta-analysis"]),
    T("Shrateh 2026", "all randomised treatments for radiation-induced xerostomia", [
        "31 randomised trials.",
        "No significant reduction in xerostomia severity at 3, 4 or 6 weeks or 6 months; unstimulated flow higher (mean difference 0.13, 95% CI 0.09-0.17). No single treatment was consistently effective.",
    ], "41253620", [META]),
    T("Cochrane 2011 and 2013 (Furness)", "topical and non-pharmacological treatments for dry mouth of any cause", [
        "36 randomised trials with 1597 participants (topical), and 9 with 366 (non-pharmacological).",
        "No strong evidence that any topical therapy relieves dry mouth. Oxygenated glycerol triester spray was better than an electrolyte spray (SMD 0.77, 95% CI 0.38-1.15). Chewing gum raised saliva but was neither better nor worse than substitutes.",
        "Acupuncture after RT: no difference in symptoms in the pooled trials (SMD -0.34, -0.81 to 0.14), low quality.",
    ], ["22161442", "24006231"], ["Cochrane review"]),
    T("Chewing gum (Kaae 2020, NCT03302676, Denmark)", "daily chewing gum for 1 month vs standard care, at least 6 months after RT", [
        "Randomised phase III (2:1), 91 patients analysed (55 vs 36). Primary endpoint: EORTC dry mouth score.",
        "Reduction of dry mouth greater with gum on categorised scores (p=0.05); no difference in flow or viscosity.",
    ], "31606226", [P3]),
    T("Saliva substitutes (Marimuthu 2021, Malaysia; Nuchit 2020, Thailand)", "immunologically active saliva-substitute mouthwash vs control mouthwash; edible moisturising jelly vs topical gel", [
        "Randomised trials with 94 and 62 patients.",
        "Marimuthu (nasopharyngeal cancer survivors, 4 weeks): better symptom scores and unstimulated flow than control (p&lt;0.0001).",
        "Nuchit (2 months): both products improved dryness, swallowing and nutrition scores; the jelly did better on most measures (p&lt;0.001). An erratum was published.",
    ], ["33175253", "31732852"], [RCT]),
    T("Sprays and discs", "Visco-ease spray vs placebo during RT (Paterson 2019, UK); trehalose vs carboxymethylcellulose spray (Piboonratanakit 2023, Thailand); xylitol adhesive discs vs water at night (Schoppmeier 2026, Germany)", [
        "Randomised trials with 43, 70 and 33 patients.",
        "Visco-ease: no better than placebo. Trehalose: quality of life equal to carboxymethylcellulose. Discs: more symptom relief (76% vs 24%, p&lt;0.001) and better sleep, no change in flow; single-blind crossover.",
    ], ["31672256", "37179287", "41761023"], [SRCT]),
    T("Integrated self-care programme (Jiang 2022, China)", "education, coaching, muscle exercise and gland massage vs usual care, low salivary gland dose", [
        "Randomised, 92 patients (47 vs 45), 79 completed.",
        "Less xerostomia at 12 months (score 18.5 vs 22.8, P&lt;0.001) and higher unstimulated flow (0.16 vs 0.12, P=0.035).",
    ], "35606811", [RCT]),
    T("Thyme honey (Charalambous 2017, Cyprus)", "thyme honey vs saline rinses", [
        "Randomised feasibility trial, 72 patients.",
        "Less xerostomia and better quality of life up to 6 months (p&lt;0.001). The 2021 guideline found the evidence insufficient.",
    ], "28279391", [SRCT]),
])

CELL = S("after:Xerostomia", "Stem cells and gene therapy for chronic radiation-induced xerostomia", [
    T("Danish randomised trial (Jakobsen 2024, Fenger Carlander 2025, NCT04776538, Denmark)", "allogeneic adipose-derived stromal cells vs placebo injected into both submandibular glands", [
        "Double-blind randomised phase II, 120 patients with hyposalivation. Primary endpoint: unstimulated whole saliva.",
        "At 4 months no significant difference between arms for any outcome: flow +0.04 mL/min (95% CI 0.02-0.06) vs +0.01 (-0.01 to 0.04).",
        "At 12 months (117 patients) flow +0.02 mL/min in both arms (P=0.56). Dry mouth score fell more with cells (-10.07 vs -4.15, P=0.01); sticky saliva, swallowing and the xerostomia questionnaire did not differ. No safety concern; a transient immune response.",
    ], ["38441659", "39751638"], [RP2]),
    T("MESRIX (Gronhoj 2018, Lynggaard 2022, Denmark)", "autologous adipose-derived cells vs placebo into the submandibular glands", [
        "Randomised phase I/II, 30 patients after RT for HPV-positive oropharyngeal cancer.",
        "Unstimulated flow rose by 50% from baseline at 4 months with cells (P=.003) and did not change with placebo.",
        "After at least 2 years: flow 0.20 vs 0.16 mL/min (difference 0.05, 95% CI 0.00-0.10, P=0.051); xerostomia questionnaire -10.1 (-18.1 to -2.2, P=0.013). No treatment-related serious adverse events.",
    ], ["29678523", "35486613"], ["Randomised phase I/II"]),
    T("MESRIX-II (Lynggaard 2022, Jakobsen 2024, Denmark)", "allogeneic cells into submandibular and parotid glands", [
        "Open-label phase Ib, 10 patients, all followed for 3 years.",
        "Stimulated flow 0.66 to 0.86 mL/min at 3 years (+0.20, 95% CI 0.08-0.30); no donor-specific antibodies and no treatment-related serious events.",
    ], ["35435231", "38578768"], [P1]),
    T("Umbilical cord cells (Svajger 2026)", "allogeneic cells into all four major glands", [
        "Single-arm phase I, 10 patients.",
        "Safe; questionnaire score 63.44 to 53.18 at 4 months (p=0.0066), flow unchanged.",
    ], "43067442", [P1]),
    T("Meta-analyses (Li 2025; Hansen 2026)", "mesenchymal stromal cells vs control", [
        "7 trials with 360 participants; 5 clinical trials with 230 participants (radiation and Sjogren disease).",
        "Li: unstimulated flow +0.02 mL/min (95% CI 0.00-0.03), called clinically negligible; no difference in stimulated flow or questionnaire score. Hansen: +0.03 mL/min (0.01-0.05) in the radiation subgroup.",
    ], ["41390814", "41857438"], [META]),
    T("AQUAx (Brennan 2026, NCT04043104)", "AAV2-hAQP1 (aquaporin-1 gene) infused into one or both parotid ducts, grade 2-3 late xerostomia", [
        "Open-label phase I dose escalation, 24 patients (12 one gland, 12 both glands), 12 months of follow-up.",
        "No dose-limiting toxicity and no treatment-related serious adverse events. Questionnaire score -39.5% at 12 months; 67% (16/24) improved by 8 points or more; unstimulated flow +112.5%. Greater improvement after treatment of both glands. No control group.",
        "The placebo-controlled phase II trial AQUAx2 (NCT05926765, 290 patients enrolled) is closed to accrual; its primary endpoint is the questionnaire score at 12 months and the sponsor expects results in mid-2027. The FDA gave the product breakthrough therapy designation in March 2026 (sponsor report).",
    ], "42216935", [P1], read=[("ClinicalTrials.gov NCT05926765", "https://clinicaltrials.gov/study/NCT05926765"), ("sponsor press release, third quarter 2026 (on Finviz)", "https://finviz.com/news/421643/meiragtx-reports-third-quarter-2026-financial-and-operational-results")]),
    T("NIH adenoviral aquaporin-1 trial (Baum 2012, Alevizos 2017, USA)", "AdhAQP1 to one parotid gland", [
        "Phase I dose escalation, 11 patients.",
        "Objective response in 6 patients, 5 of them with symptom relief. Five responders followed for 3-4 years kept parotid flow 71-500% above baseline.",
    ], ["23129637", "27996967"], [P1]),
])

CARIES = S("after:Xerostomia", "Radiation caries: fluoride and remineralising agents", [
    T("Agarwal 2022", "topical fluorides after head and neck RT", [
        "14 studies (randomised, quasi-randomised and uncontrolled), very heterogeneous.",
        "Fluoride reduced radiation caries, by up to 70% depending on product and compliance. No significant difference between sodium fluoride and other fluorides, and no significant gain from adding a remineralising agent. The best product, dose and frequency remain unknown.",
    ], "35483157", [META]),
    T("Bhandari 2026 (India)", "saliva substitute vs fluoride varnish (before RT, after RT, then every 3 months) vs both", [
        "Randomised, three arms, 482 patients; complete 12-month data for only 220 (67, 73 and 80).",
        "Decayed, missing and filled surfaces rose in all arms; no significant difference between arms.",
    ], "42319482", [RCT]),
    T("Papas 2008 (USA)", "calcium-phosphate remineralising toothpaste vs conventional toothpaste, both 1100 ppm fluoride, with a daily fluoride rinse", [
        "Double-blind randomised trial, 57 patients, 44 completed 10-12 months.",
        "Net new root caries per year 0.04 vs 1.65 (p=0.03); no difference on coronal surfaces.",
    ], "18485139", [SRCT]),
    T("Other small trials (Hay 2002, New Zealand; Spak 1994, Sweden; Sim 2019)", "casein derivatives and fluoride schedules", [
        "Randomised; 138 patients with dry mouth (82 after RT), 55 and 24 patients.",
        "Hay: casein calcium phosphate rinse vs 0.05% sodium fluoride rinse, coronal caries 27% vs 34.4%, not significant. Spak: daily 0.42% fluoride gel almost completely inhibited caries when unstimulated flow was above 0.1 ml/min; a 1.23% gel added for the first 4 weeks gave no gain.",
        "Sim: adding casein phosphopeptide-amorphous calcium phosphate cream to fluoride lowered coronal caries progression by 51% at 12 weeks after RT (P&lt;0.05).",
    ], ["11925535", "8001064", "30341773"], [SRCT]),
], intro="Reported here because loss of saliva drives radiation caries. For osteoradionecrosis see " + wiki("Toxicity/Osteoradionecrosis", "Osteoradionecrosis") + ".")

REVIEW = S("after:Xerostomia", "Prevention: update of the guideline evidence", [
    T("MASCC/ISOO review (Mercadante 2025)", "prevention of salivary hypofunction and xerostomia from non-surgical cancer therapy", [
        "Systematic review of randomised trials from 2010 to February 2024: 51 publications.",
        "8 trials of tissue-sparing RT: lower prevalence of xerostomia, unclear effect on measured hypofunction. 3 trials of acupuncture: less xerostomia, no effect on hypofunction. 2 trials of bethanechol suggested benefit. 2 trials of submandibular transfer: higher flow than pilocarpine, less xerostomia than no transfer.",
        "Insufficient evidence for vitamin E, amifostine and photobiomodulation. An erratum was published.",
    ], "39792256", [SYST]),
], intro="Dose limits, IMRT trials, submandibular sparing and gland transfer are on the page " + PARP + ".")

# ================================================================== module variables
BOXES = [
    (PAR, DOSE), (PAR, GLANDS), (PAR, TUB),
    (PAR, RAI),
    (PAR, IMRT), (PAR, SUBPAR), (PAR, SMG), (PAR, SGT), (PAR, TECHN),
    (SUP, GUIDE), (SUP, REVIEW), (SUP, SECR), (SUP, AMI), (SUP, PILO), (SUP, ACU), (SUP, PBM), (SUP, TOP), (SUP, CELL), (SUP, CARIES),
]

NAMES = {
    PAR: ["PARSPORT and the other IMRT trials with their meta-analyses", "Groningen stem-cell-sparing trial", "SPLS-IMRT", "submandibular gland sparing and transfer (Jha 2009, RTOG 0244)", "ARTIX and DARTBOARD", "QUANTEC and later NTCP models", "tubarial glands"],
    SUP: ["ISOO/MASCC/ASCO 2021 guideline", "pilocarpine trials (RTOG 97-09)", "amifostine trials and meta-analyses", "acupuncture (WF-97115, Garcia 2019, ARIX, RTOG 0537)", "LEONIDAS-2", "MESRIX and the 120-patient stem cell trial", "AQUAx gene therapy", "radiation caries"],
}


def _l(label, pmid):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


CONSTRAINTS = [
    ("Parotid glands", "Severe xerostomia (salivary function under 25% of baseline, long term)", "Mean dose under about 20 Gy to at least one gland, or under about 25 Gy to both; as low as possible in any case. Risk usually avoided (no percentage given)", _l("QUANTEC, Deasy 2010", "20171519")),
    ("Parotid gland (single)", "Stimulated flow under 25% of baseline at 1 year", "Mean dose 25-30 Gy: 17-26%; TD50 39.9 Gy; no threshold", _l("Dijkema 2010", "20056347")),
    ("Parotid gland (less irradiated side)", "Severe reduction of whole-mouth stimulated flow", "Mean dose under 20 Gy: under 20%; D50 32.4 Gy at 12 months", _l("Moiseenko 2012", "21640505")),
    ("Contralateral parotid gland", "Moderate-to-severe xerostomia", "Risk higher above a mean dose of 24-26 Gy, better preservation below 20 Gy (support for a fixed threshold limited)", _l("Zhou 2027, systematic review", "42751136")),
    ("Parotid ducts", "Moderate or worse patient-reported xerostomia at 6 and 12 months", "Mean dose under 12 Gy (all ducts) or 14 Gy (intraglandular ducts); exploratory, 38 patients", _l("Ahmidouch 2024", "39288256")),
    ("Submandibular gland", "Recovery of selective flow within 2 years", "Mean dose 39 Gy or less; no recovery above it", _l("Murdoch-Kinch 2008", "18337023")),
    ("Submandibular gland", "Xerostomia symptoms", "Mean dose under 35 Gy to see any effect, where oncologically safe", _l("QUANTEC, Deasy 2010", "20171519")),
    ("Submandibular gland", "Excretion fraction 45% of baseline or less", "TD50 36 Gy at 1 year, 44 Gy at 2 years", _l("Murthy 2018", "29724411")),
    ("Oral cavity (minor salivary glands)", "Patient-reported and observer-rated xerostomia", "Mean dose under 40 Gy went with low xerostomia (no threshold seen)", _l("Little 2012", "22056067")),
    ("Tubarial glands", "Grade 2 or higher xerostomia at 12 months", "No validated limit; risk rises with mean dose", _l("Valstar 2021", "32976871")),
]

UNREADABLE = [
    "ISOO/MASCC/ASCO 2021 guideline: read as the repository copy at UCL Discovery through the web reader; the supplement was not read.",
    "Emami 1991 (PMID 2032882): the PubMed abstract gives no organ values and no open copy of the table was found, so the parotid values on the original page (TD5/5 32 Gy, TD50/5 46 Gy) could not be checked.",
    "AQUAx three-year results: the sponsor's release of April 2026 gives no figures.",
    "Witsell 2012 and Wu 2015: abstracts without patient numbers or pooled figures; full texts not open.",
    "Two older papers cited on the parotid page could not be checked: Chen 1973 has no abstract in PubMed, Fein 1995 is not indexed there under the citation given.",
]

NO_RESULTS = [
    "AQUAx2 (NCT05926765), AAV2-hAQP1 vs placebo, randomised phase II, n=290: active, not recruiting, primary completion June 2027 (ClinicalTrials.gov, 26 December 2026).",
    "ReSTART (India), phase III, adaptive vs standard IMRT, scintigraphic salivary toxicity at 12 months, n=130 planned: only the protocol has been published (PMID 38575432); no results found.",
    "RTL-DART (ISRCTN60167386, Canada), randomised phase II, daily adaptive RT to spare the submandibular glands, n=50: recruiting since November 2025.",
    "Marrow stromal cell injection (NCT05820711, USA), single-arm phase I, n=23: active, not recruiting.",
]

ERRORS = [
    "HN-supportive_care, PRT 003 and 004 (Chambers 2007): the page says that both studies had 'significantly greater stimulated salivary flow'. The abstract says unstimulated flow was greater (p=0.0093 and p=0.0215) and stimulated flow did not differ. https://pubmed.ncbi.nlm.nih.gov/17379432/",
    "Toxicity/Parotid, Hofmann 1990: the page says 'dose-dependent amylase increase up to 80x'. The PubMed abstract says 'dose-independent' (possibly a translation slip in a German-language paper; the other papers on the page support dose dependence). https://pubmed.ncbi.nlm.nih.gov/1700482/",
    "Toxicity/Parotid, Li 2007: the page gives recovery of stimulated flow at a mean dose under 24 Gy; the abstract gives the example under 25 Gy (and under 31%, not 30%, unstimulated flow above 40 Gy). https://pubmed.ncbi.nlm.nih.gov/17141973/",
    "Toxicity/Parotid, Hyer 2007: the page gives 11% with onset after 3 months; the abstract gives 9 patients (12%), and 21% with chronic toxicity at 12 months. https://pubmed.ncbi.nlm.nih.gov/17305259/",
    "HN-supportive_care: RTOG 97-09 is named without a result (now added).",
]
