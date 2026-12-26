"""Head and neck radiotherapy technique and contouring (pages Head_&_Neck/RT_Technique and Head_&_Neck/Anatomy).
IMRT, dysphagia-optimised IMRT, dose escalation and dose painting, boost schedules, elective dose and volume,
margins, image guidance, adaptive RT, masks, time of day, quality, and contouring guidelines and their evidence.
Sources read 26 December 2026; verbatim quotes for figures that are not in an abstract are in
/home/claude/work/notes/hn_tech_technique.md. Merged by gen_hn_tech.py."""
from neoro_lib import E, S, G, HTML, a, wiki as _wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF

T = "Head_&_Neck/RT_Technique"
A = "Head_&_Neck/Anatomy"
RCT = "Randomised"
P3 = "Phase III"
PRO = "Prospective cohort"
PLN = "Planning study"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
RCRC = ("https://www.rcr.ac.uk/media/1qnoixei/rcr-publications_head-and-neck-cancer-rcr-consensus-statements__february-2022.pdf")
RCRF = "https://www.rcr.ac.uk/media/2ahl12m4/07-head-neck-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf"
DAH = "https://dahanca.dk/uploads/TilFagfolk/Guideline/GUID_DAHANCA_Radiotherapy_guidelines_2025.pdf"
EST26 = "https://online.flippingbook.com/view/701322381/"


def wiki(page, label):
    """wiki() with a plain "&" in the address, as the page paths have it."""
    u = _wiki(page, "@@").replace("&amp;", "&")
    return u.replace("@@", label)


# Citations as printed in PubMed (first author surname, year, title, authors, reference, doi)
CITS = {
    "15093896": ('Eisbruch', '2004', 'Recurrences near base of skull after IMRT for head-and-neck cancer: implications for target delineation in high neck and for parotid gland sparing.', 'Eisbruch A, Marsh LH, Dawson LA, et al', 'Int J Radiat Oncol Biol Phys 2004;59(1):28-42', '10.1016/j.ijrobp.2003.10.032'),
    "15629618": ('Sharp', '2005', 'Randomized trial on two types of thermoplastic masks for patient immobilization during radiation therapy for head-and-neck cancer.', 'Sharp L, Lewin F, Johansson H, et al', 'Int J Radiat Oncol Biol Phys 2005;61(1):250-6', '10.1016/j.ijrobp.2004.04.047'),
    "15708257": ('Hong', '2005', 'The impact of daily setup variations on head-and-neck intensity-modulated radiation therapy.', 'Hong TS, Tomé WA, Chappell RJ, et al', 'Int J Radiat Oncol Biol Phys 2005;61(3):779-88', '10.1016/j.ijrobp.2004.07.696'),
    "16243444": ('Apisarnthanarax', '2006', 'Determining optimal clinical target volume margins in head-and-neck cancer based on microscopic extracapsular extension of metastatic neck nodes.', 'Apisarnthanarax S, Elliott DD, El-Naggar AK, et al', 'Int J Radiat Oncol Biol Phys 2006;64(3):678-83', '10.1016/j.ijrobp.2005.08.020'),
    "17145528": ('Pow', '2006', 'Xerostomia and quality of life after intensity-modulated radiotherapy vs. conventional radiotherapy for early-stage nasopharyngeal carcinoma: initial report on a randomized controlled clinical trial.', 'Pow EH, Kwong DL, McMillan AS, et al', 'Int J Radiat Oncol Biol Phys 2006;66(4):981-91', '10.1016/j.ijrobp.2006.06.013'),
    "17971582": ('Kam', '2007', 'Prospective randomized study of intensity-modulated radiotherapy on salivary gland function in early-stage nasopharyngeal carcinoma patients.', 'Kam MK, Leung SF, Zee B, et al', 'J Clin Oncol 2007;25(31):4873-9', '10.1200/JCO.2007.11.5501'),
    "19329209": ('Mazeron', '2009', 'GEC-ESTRO recommendations for brachytherapy for head and neck squamous cell carcinomas.', 'Mazeron JJ, Ardiet JM, Haie-Méder C, et al', 'Radiother Oncol 2009;91(2):150-6', '10.1016/j.radonc.2009.01.005'),
    "19412843": ('Goyal', '2009', 'Oral mucositis in morning vs. evening irradiated patients: a randomised prospective study.', 'Goyal M, Shukla P, Gupta D, et al', 'Int J Radiat Biol 2009;85(6):504-9', '10.1080/09553000902883802'),
    "19647955": ('Ghadjar', '2010', 'Quantitative analysis of extracapsular extension of metastatic lymph nodes and its significance in radiotherapy planning in head and neck squamous cell carcinoma.', 'Ghadjar P, Schreiber-Facklam H, Gräter R, et al', 'Int J Radiat Oncol Biol Phys 2010;76(4):1127-32', '10.1016/j.ijrobp.2009.03.065'),
    "20479390": ('Peters', '2010', 'Critical impact of radiotherapy protocol compliance and quality in the treatment of advanced head and neck cancer: results from TROG 02.02.', "Peters LJ, O'Sullivan B, Giralt J, et al", 'J Clin Oncol 2010;28(18):2996-3001', '10.1200/JCO.2009.27.4498'),
    "21236602": ('Miah', '2012', 'Dose-escalated intensity-modulated radiotherapy is feasible and may improve locoregional control and laryngeal preservation in laryngo-hypopharyngeal cancers.', 'Miah AB, Bhide SA, Guerrero-Urbano MT, et al', 'Int J Radiat Oncol Biol Phys 2012;82(2):539-47', '10.1016/j.ijrobp.2010.09.055'),
    "21236730": ('Nutting', '2011', 'Parotid-sparing intensity modulated versus conventional radiotherapy in head and neck cancer (PARSPORT): a phase 3 multicentre randomised controlled trial.', 'Nutting CM, Morden JP, Harrington KJ, et al', 'Lancet Oncol 2011;12(2):127-36', '10.1016/S1470-2045(10)70290-4'),
    "21536393": ('Yi', '2012', 'Validating the RTOG-endorsed brachial plexus contouring atlas: an evaluation of reproducibility among patients treated by intensity-modulated radiotherapy for head-and-neck cancer.', 'Yi SK, Hall WH, Mathai M, et al', 'Int J Radiat Oncol Biol Phys 2012;82(3):1060-4', '10.1016/j.ijrobp.2010.10.035'),
    "21664711": ('Christianen', '2011', 'Delineation of organs at risk involved in swallowing for radiotherapy treatment planning.', 'Christianen ME, Langendijk JA, Westerlaan HE, et al', 'Radiother Oncol 2011;101(3):394-402', '10.1016/j.radonc.2011.05.015'),
    "22234506": ('Hodapp', '2012', '[The ICRU Report 83: prescribing, recording and reporting photon-beam intensity-modulated radiation therapy (IMRT)].', 'Hodapp N', 'Strahlenther Onkol 2012;188(1):97-9', '10.1007/s00066-011-0015-x'),
    "22853852": ('Gupta', '2012', 'Three-dimensional conformal radiotherapy (3D-CRT) versus intensity modulated radiation therapy (IMRT) in squamous cell carcinoma of the head and neck: a randomized controlled trial.', 'Gupta T, Agarwal J, Jain S, et al', 'Radiother Oncol 2012;104(3):343-8', '10.1016/j.radonc.2012.07.001'),
    "22995588": ('Peng', '2012', 'A prospective, randomized study comparing outcomes and toxicities of intensity-modulated radiotherapy vs. conventional two-dimensional radiotherapy for the treatment of nasopharyngeal carcinoma.', 'Peng G, Wang T, Yang KY, et al', 'Radiother Oncol 2012;104(3):286-93', '10.1016/j.radonc.2012.08.013'),
    "23562564": ('Rathod', '2013', 'Quality-of-life (QOL) outcomes in patients with head and neck squamous cell carcinoma (HNSCC) treated with intensity-modulated radiation therapy (IMRT) compared to three-dimensional conformal radiotherapy (3D-CRT): evidence from a prospective randomized study.', 'Rathod S, Gupta T, Ghosh-Laskar S, et al', 'Oral Oncol 2013;49(6):634-42', '10.1016/j.oraloncology.2013.02.013'),
    "23623404": ('Mourad', '2013', 'Clinical validation and applications for CT-based atlas for contouring the lower cranial nerves for head and neck cancer radiation therapy.', 'Mourad WF, Young BM, Young R, et al', 'Oral Oncol 2013;49(9):956-963', '10.1016/j.oraloncology.2013.03.449'),
    "23953410": ('Nuyts', '2013', 'Reduction of the dose to the elective neck in head and neck squamous cell carcinoma, a randomized clinical trial using intensity modulated radiotherapy (IMRT). Dosimetrical analysis and effect on acute toxicity.', 'Nuyts S, Lambrecht M, Duprez F, et al', 'Radiother Oncol 2013;109(2):323-9', '10.1016/j.radonc.2013.06.044'),
    "23996654": ('Murthy', '2014', 'Hypothyroidism after 3-dimensional conformal radiotherapy and intensity-modulated radiotherapy for head and neck cancers: prospective data from 2 randomized controlled trials.', 'Murthy V, Narang K, Ghosh-Laskar S, et al', 'Head Neck 2014;36(11):1573-80', '10.1002/hed.23482'),
    "24174221": ('Chen', '2014', 'Long-term experience with reduced planning target volume margins and intensity-modulated radiotherapy with daily image-guidance for head and neck cancer.', 'Chen AM, Yu Y, Daly ME, et al', 'Head Neck 2014;36(12):1766-72', '10.1002/hed.23532'),
    "24183870": ('Grégoire', '2014', 'Delineation of the neck node levels for head and neck tumors: a 2013 update. DAHANCA, EORTC, HKNPCSG, NCIC CTG, NCRI, RTOG, TROG consensus guidelines.', 'Grégoire V, Ang K, Budach W, et al', 'Radiother Oncol 2014;110(1):172-81', '10.1016/j.radonc.2013.10.010'),
    "24332675": ('Marta', '2014', 'Intensity-modulated radiation therapy for head and neck cancer: systematic review and meta-analysis.', 'Marta GN, Silva V, de Andrade Carvalho H, et al', 'Radiother Oncol 2014;110(1):9-15', '10.1016/j.radonc.2013.11.010'),
    "24715246": ('Van de Velde', '2014', 'Reliability and accuracy assessment of Radiation Therapy Oncology Group-endorsed guidelines for brachial plexus contouring.', 'Van de Velde J, Vercauteren T, De Gersem W, et al', 'Strahlenther Onkol 2014;190(7):628-32, 634-5', '10.1007/s00066-014-0657-6'),
    "24981411": ('Fleury', '2014', '[Microscopic extensions of head and neck squamous cell carcinomas: impact for clinical target volume definition].', 'Fleury B, Thariat J, Barnoud R, et al', 'Cancer Radiother 2014;18(7):666-71', '10.1016/j.canrad.2014.04.006'),
    "25215891": ('Yu', '2015', 'Level IB nodal involvement in oropharyngeal carcinoma: implications for submandibular gland-sparing intensity-modulated radiotherapy.', 'Yu Y, Daly ME, Farwell DG, et al', 'Laryngoscope 2015;125(3):608-14', '10.1002/lary.24907'),
    "25216572": ('Walker', '2014', 'Prospective randomized double-blind study of atlas-based organ-at-risk autosegmentation-assisted radiation planning in head and neck cancer.', 'Walker GV, Awan M, Tao R, et al', 'Radiother Oncol 2014;112(3):321-5', '10.1016/j.radonc.2014.08.028'),
    "25445257": ('Mohindra', '2016', 'Selective omission of level V nodal coverage for patients with oropharyngeal cancer: Clinical validation of intensity-modulated radiotherapy experience and dosimetric significance.', 'Mohindra P, Urban E, Pagan JD, et al', 'Head Neck 2016;38(4):499-505', '10.1002/hed.23924'),
    "25482748": ('Robin', '2016', 'Safety of contralateral submandibular gland sparing in locally advanced oropharyngeal cancers: A multicenter review.', 'Robin TP, Gan GN, Tam M, et al', 'Head Neck 2016;38(4):506-11', '10.1002/hed.23928'),
    "25488965": ('Wuthrick', '2015', 'Institutional clinical trial accrual volume and survival of patients with head and neck cancer.', 'Wuthrick EJ, Zhang Q, Machtay M, et al', 'J Clin Oncol 2015;33(2):156-64', '10.1200/JCO.2014.56.5218'),
    "26277855": ('Brouwer', '2015', 'CT-based delineation of organs at risk in the head and neck region: DAHANCA, EORTC, GORTEC, HKNPCSG, NCIC CTG, NCRI, NRG Oncology and TROG consensus guidelines.', 'Brouwer CL, Steenbakkers RJ, Bourhis J, et al', 'Radiother Oncol 2015;117(1):83-90', '10.1016/j.radonc.2015.07.041'),
    "26561342": ('Ghosh-Laskar', '2016', 'Prospective randomized controlled trial to compare 3-dimensional conformal radiotherapy to intensity-modulated radiotherapy in head and neck squamous cell carcinoma: Long-term results.', 'Ghosh-Laskar S, Yathiraj PH, Dutta D, et al', 'Head Neck 2016;38 Suppl 1:E1481-7', '10.1002/hed.24263'),
    "26588425": ('Pan', '2016', 'Proposal for the 8th edition of the AJCC/UICC staging system for nasopharyngeal cancer in the era of intensity-modulated radiotherapy.', 'Pan JJ, Ng WT, Zong JF, et al', 'Cancer 2016;122(4):546-58', '10.1002/cncr.29795'),
    "26700602": ('Christianen', '2016', 'Swallowing sparing intensity modulated radiotherapy (SW-IMRT) in head and neck cancer: Clinical validation according to the model-based approach.', 'Christianen ME, van der Schaaf A, van der Laan HP, et al', 'Radiother Oncol 2016;118(2):298-303', '10.1016/j.radonc.2015.11.009'),
    "26972650": ('Kjems', '2016', 'Elective Nodal Irradiation and Patterns of Failure in Head and Neck Cancer After Primary Radiation Therapy.', 'Kjems J, Gothelf AB, Håkansson K, et al', 'Int J Radiat Oncol Biol Phys 2016;94(4):775-82', '10.1016/j.ijrobp.2015.12.380'),
    "27025164": ('Wiant', '2016', 'A prospective evaluation of open face masks for head and neck radiation therapy.', 'Wiant D, Squire S, Liu H, et al', 'Pract Radiat Oncol 2016;6(6):e259-e267', '10.1016/j.prro.2016.02.003'),
    "27311399": ('Gutiontov', '2016', 'Cervical nodal level V can safely be omitted in the treatment of locally advanced oropharyngeal squamous cell carcinoma with definitive IMRT.', 'Gutiontov S, Leeman J, Lok B, et al', 'Oral Oncol 2016;58:27-31', '10.1016/j.oraloncology.2016.04.011'),
    "27528118": ('Nevens', '2017', 'Reduction of the dose of radiotherapy to the elective neck in head and neck squamous cell carcinoma; a randomized clinical trial. Effect on late toxicity and tumor control.', 'Nevens D, Duprez F, Daisne JF, et al', 'Radiother Oncol 2017;122(2):171-177', '10.1016/j.radonc.2016.08.009'),
    "28258895": ('Huang', '2017', 'Re-evaluation of Ipsilateral Radiation for T1-T2N0-N2b Tonsil Carcinoma at the Princess Margaret Hospital in the Human Papillomavirus Era, 25 Years Later.', 'Huang SH, Waldron J, Bratman SV, et al', 'Int J Radiat Oncol Biol Phys 2017;98(1):159-169', '10.1016/j.ijrobp.2017.01.018'),
    "28259450": ('Ligtenberg', '2017', 'Modality-specific target definition for laryngeal and hypopharyngeal cancer on FDG-PET, CT and MRI.', 'Ligtenberg H, Jager EA, Caldas-Magalhaes J, et al', 'Radiother Oncol 2017;123(1):63-70', '10.1016/j.radonc.2017.02.005'),
    "28262474": ('Gillespie', '2017', 'Multi-institutional Randomized Trial Testing the Utility of an Interactive Three-dimensional Contouring Atlas Among Radiation Oncology Residents.', 'Gillespie EF, Panjwani N, Golden DW, et al', 'Int J Radiat Oncol Biol Phys 2017;98(3):547-554', '10.1016/j.ijrobp.2016.11.050'),
    "28342647": ('Nevens', '2017', 'Recurrence patterns after a decreased dose of 40Gy to the elective treated neck in head and neck cancer.', 'Nevens D, Duprez F, Daisne JF, et al', 'Radiother Oncol 2017;123(3):419-423', '10.1016/j.radonc.2017.03.003'),
    "28356201": ('Lee', '2017', 'The risk of level IB nodal involvement in oropharynx cancer: Guidance for submandibular gland sparing irradiation.', 'Lee NCJ, Kelly JR, Park HS, et al', 'Pract Radiat Oncol 2017;7(5):e317-e321', '10.1016/j.prro.2017.02.004'),
    "28428019": ('Sher', '2017', 'Radiation therapy for oropharyngeal squamous cell carcinoma: Executive summary of an ASTRO Evidence-Based Clinical Practice Guideline.', 'Sher DJ, Adelstein DJ, Bajaj GK, et al', 'Pract Radiat Oncol 2017;7(4):246-253', '10.1016/j.prro.2017.02.002'),
    "28779635": ('Al-Mamgani', '2017', 'Contralateral regional recurrence after elective unilateral neck irradiation in oropharyngeal carcinoma: A literature-based critical review.', 'Al-Mamgani A, van Werkhoven E, Navran A, et al', 'Cancer Treat Rev 2017;59:102-108', '10.1016/j.ctrv.2017.07.004'),
    "28885076": ('Olteanu', '2018', 'Late mucosal ulcers in dose-escalated adaptive dose-painting treatments for head-and-neck cancer.', 'Olteanu LAM, Duprez F, De Neve W, et al', 'Acta Oncol 2018;57(2):262-268', '10.1080/0284186X.2017.1364867'),
    "28987748": ('Hansen', '2018', 'Consequences of introducing geometric GTV to CTV margin expansion in DAHANCA contouring guidelines for head and neck radiotherapy.', 'Hansen CR, Johansen J, Samsøe E, et al', 'Radiother Oncol 2018;126(1):43-47', '10.1016/j.radonc.2017.09.019'),
    "29153464": ('Lee', '2018', 'International guideline for the delineation of the clinical target volumes (CTV) for nasopharyngeal carcinoma.', 'Lee AW, Ng WT, Pan JJ, et al', 'Radiother Oncol 2018;126(1):25-36', '10.1016/j.radonc.2017.10.032'),
    "29180076": ('Grégoire', '2018', 'Delineation of the primary tumour Clinical Target Volumes (CTV-P) in laryngeal, hypopharyngeal, oropharyngeal and oral cavity squamous cell carcinoma: AIRO, CACA, DAHANCA, EORTC, GEORCC, GORTEC, HKNPCSG, HNCIG, IAG-KHT, LPRHHT, NCIC CTG, NCRI, NRG Oncology, PHNS, SBRT, SOMERA, SRO, SSHNO, TROG consensus guidelines.', 'Grégoire V, Evans M, Le QT, et al', 'Radiother Oncol 2018;126(1):3-24', '10.1016/j.radonc.2017.10.016'),
    "29248171": ('Zukauskaite', '2018', 'Local recurrences after curative IMRT for HNSCC: Effect of different GTV to high-dose CTV margins.', 'Zukauskaite R, Hansen CR, Grau C, et al', 'Radiother Oncol 2018;126(1):48-55', '10.1016/j.radonc.2017.11.024'),
    "29302704": ('Lertbutsayanukul', '2018', 'A randomized phase III study between sequential versus simultaneous integrated boost intensity-modulated radiation therapy in nasopharyngeal carcinoma.', 'Lertbutsayanukul C, Prayongrat A, Kannarunimit D, et al', 'Strahlenther Onkol 2018;194(5):375-385', '10.1007/s00066-017-1251-5'),
    "29960876": ('Tandon', '2018', 'Randomized controlled study comparing simultaneous modulated accelerated radiotherapy versus simultaneous integrated boost intensity modulated radiotherapy in the treatment of locally advanced head and neck cancer.', 'Tandon S, Gairola M, Ahlawat P, et al', 'J Egypt Natl Canc Inst 2018;30(3):107-115', '10.1016/j.jnci.2018.06.001'),
    "29979726": ('Gupta', '2018', 'Systematic review and meta-analyses of intensity-modulated radiation therapy versus conventional two-dimensional and/or or three-dimensional radiotherapy in curative-intent management of head and neck squamous cell carcinoma.', 'Gupta T, Kannan S, Ghosh-Laskar S, et al', 'PLoS One 2018;13(7):e0200137', '10.1371/journal.pone.0200137'),
    "30005953": ('Navran', '2019', 'The impact of margin reduction on outcome and toxicity in head and neck cancer patients treated with image-guided volumetric modulated arc therapy (VMAT).', 'Navran A, Heemsbergen W, Janssen T, et al', 'Radiother Oncol 2019;130:25-31', '10.1016/j.radonc.2018.06.032'),
    "30206021": ('Biau', '2019', 'Practical clinical guidelines for contouring the trigeminal nerve (V) and its branches in head and neck cancers.', 'Biau J, Dunet V, Lapeyre M, et al', 'Radiother Oncol 2019;131:192-201', '10.1016/j.radonc.2018.08.020'),
    "30224202": ('Armstrong', '2018', 'Guidelines for Clinical Target Volume Definition for Perineural Spread of Major Salivary Gland Cancers.', 'Armstrong K, Ward J, Hughes NM, et al', 'Clin Oncol (R Coll Radiol) 2018;30(12):773-779', '10.1016/j.clon.2018.08.018'),
    "30286418": ('Nutting', '2018', 'Results of a multicentre randomised controlled trial of cochlear-sparing intensity-modulated radiotherapy versus conventional radiotherapy in patients with parotid cancer (COSTAR; CRUK/08/004).', 'Nutting CM, Morden JP, Beasley M, et al', 'Eur J Cancer 2018;103:249-258', '10.1016/j.ejca.2018.08.006'),
    "30551889": ('Gawryszuk', '2019', 'Functional Swallowing Units (FSUs) as organs-at-risk for radiotherapy. PART 2: Advanced delineation guidelines for FSUs.', 'Gawryszuk A, Bijl HP, Holwerda M, et al', 'Radiother Oncol 2019;130:68-74', '10.1016/j.radonc.2018.09.022'),
    "30649567": ('Wilke', '2019', 'ICRU report 91 on prescribing, recording, and reporting of stereotactic treatments with small photon beams : Statement from the DEGRO/DGMP working group stereotactic radiotherapy and radiosurgery.', 'Wilke L, Andratschke N, Blanck O, et al', 'Strahlenther Onkol 2019;195(3):193-198', '10.1007/s00066-018-1416-x'),
    "30732961": ('Ross', '2019', 'Five-year outcomes of sparing level IB in node-positive, human papillomavirus-associated oropharyngeal carcinoma: A safety and efficacy analysis.', 'Ross RB, Juloori A, Varra V, et al', 'Oral Oncol 2019;89:66-71', '10.1016/j.oraloncology.2018.12.020'),
    "31005201": ('Biau', '2019', 'Selection of lymph node target volumes for definitive head and neck radiation therapy: a 2019 Update.', 'Biau J, Lapeyre M, Troussier I, et al', 'Radiother Oncol 2019;134:1-9', '10.1016/j.radonc.2019.01.018'),
    "31048235": ('van der Veen', '2019', 'Interobserver variability in delineation of target volumes in head and neck cancer.', 'van der Veen J, Gulyban A, Nuyts S', 'Radiother Oncol 2019;137:9-15', '10.1016/j.radonc.2019.04.006'),
    "31246526": ('Contreras', '2019', 'Eliminating Postoperative Radiation to the Pathologically Node-Negative Neck: Long-Term Results of a Prospective Phase II Study.', 'Contreras JA, Spencer C, DeWees T, et al', 'J Clin Oncol 2019;37(28):2548-2555', '10.1200/JCO.19.00186'),
    "31306734": ('Verbakel', '2019', 'Targeted Intervention to Improve the Quality of Head and Neck Radiation Therapy Treatment Planning in the Netherlands: Short and Long-Term Impact.', 'Verbakel WFAR, Doornaert PAH, Raaijmakers CPJ, et al', 'Int J Radiat Oncol Biol Phys 2019;105(3):514-524', '10.1016/j.ijrobp.2019.07.005'),
    "31431388": ('Iyizoba-Ebozue', '2020', 'Incidence and patterns of retropharyngeal lymph node involvement in oropharyngeal carcinoma.', 'Iyizoba-Ebozue Z, Murray LJ, Arunsingh M, et al', 'Radiother Oncol 2020;142:92-99', '10.1016/j.radonc.2019.07.021'),
    "31439447": ('van den Bosch', '2020', '18F-FDG-PET/CT-based treatment planning for definitive (chemo)radiotherapy in patients with head and neck squamous cell carcinoma improves regional control and survival.', 'van den Bosch S, Doornaert PAH, Dijkema T, et al', 'Radiother Oncol 2020;142:107-114', '10.1016/j.radonc.2019.07.025'),
    "31441887": ('Jiang', '2019', 'A comparison of clinical outcomes between simultaneous integrated boost (SIB) versus sequential boost (SEQ) intensity modulated radiation therapy (IMRT) for head and neck cancer: A meta-analysis.', 'Jiang L, Zhang Y, Yang Z, et al', 'Medicine (Baltimore) 2019;98(34):e16942', '10.1097/MD.0000000000016942'),
    "32044165": ('Deschuymer', '2020', 'Randomized clinical trial on reduction of radiotherapy dose to the elective neck in head and neck squamous cell carcinoma; update of the long-term tumor outcome.', 'Deschuymer S, Nevens D, Duprez F, et al', 'Radiother Oncol 2020;143:24-29', '10.1016/j.radonc.2020.01.005'),
    "32111762": ('DE Felice', '2020', 'Xerostomia and Clinical Outcomes in Definitive Intensity Modulated Radiotherapy (IMRT) Versus Three-dimensional Conformal Radiotherapy (3D-CRT) for Head and Neck Squamous Cell Carcinoma: A Meta-analysis.', 'DE Felice F, Pranno N, Papi P, et al', 'In Vivo 2020;34(2):623-629', '10.21873/invivo.11816'),
    "32240908": ('de Veij Mestdagh', '2020', 'SPECT/CT-guided elective nodal irradiation for head and neck cancer is oncologically safe and less toxic: A potentially practice-changing approach.', 'de Veij Mestdagh PD, Walraven I, Vogel WV, et al', 'Radiother Oncol 2020;147:56-63', '10.1016/j.radonc.2020.03.012'),
    "32294522": ('Longton', '2020', 'Individualized Prophylactic Neck Irradiation in Patients with cN0 Head and Neck Cancer Based on Sentinel Lymph Node(s) Identification: Definitive Results of a Prospective Phase 1-2 Study.', 'Longton E, Lawson G, Bihin B, et al', 'Int J Radiat Oncol Biol Phys 2020;107(4):652-661', '10.1016/j.ijrobp.2020.03.021'),
    "32417348": ('Tao', '2020', 'Concurrent cisplatin and dose escalation with intensity-modulated radiotherapy (IMRT) versus conventional radiotherapy for locally advanced head and neck squamous cell carcinomas (HNSCC): GORTEC 2004-01 randomized phase III trial.', 'Tao Y, Auperin A, Blanchard P, et al', 'Radiother Oncol 2020;150:18-25', '10.1016/j.radonc.2020.05.021'),
    "32719274": ('Maheshwari', '2020', 'Clinical and dosimetric impact of adaptive intensity-modulated radiotherapy in locally advanced head-and-neck cancer.', 'Maheshwari G, Dhanawat A, Kumar HS, et al', 'J Cancer Res Ther 2020;16(3):600-604', '10.4103/jcrt.JCRT_928_19'),
    "32890610": ('Le Guevelou', '2020', 'Flap delineation guidelines in postoperative head and neck radiation therapy for head and neck cancers.', 'Le Guevelou J, Bastit V, Marcy PY, et al', 'Radiother Oncol 2020;151:256-265', '10.1016/j.radonc.2020.08.025'),
    "32920767": ('Deschuymer', '2021', 'Randomized Clinical Trial on Reduction of Radiotherapy Dose to the Elective Neck in Head and Neck Squamous Cell Carcinoma: Results on the Quality of Life.', 'Deschuymer S, Nevens D, Duprez F, et al', 'Qual Life Res 2021;30(1):117-127', '10.1007/s11136-020-02628-w'),
    "32938468": ('Gupta', '2020', 'Intensity-modulated radiation therapy versus three-dimensional conformal radiotherapy in head and neck squamous cell carcinoma: long-term and mature outcomes of a prospective randomized trial.', 'Gupta T, Sinha S, Ghosh-Laskar S, et al', 'Radiat Oncol 2020;15(1):218', '10.1186/s13014-020-01666-5'),
    "33068064": ('Tsai', '2021', 'Ipsilateral radiation for squamous cell carcinoma of the tonsil: American Radium Society appropriate use criteria executive summary.', 'Tsai CJ, Galloway TJ, Margalit DN, et al', 'Head Neck 2021;43(1):392-406', '10.1002/hed.26492'),
    "33127491": ('Sher', '2021', 'Prospective Phase 2 Study of Radiation Therapy Dose and Volume De-escalation for Elective Neck Treatment of Oropharyngeal and Laryngeal Cancer.', 'Sher DJ, Pham NL, Shah JL, et al', 'Int J Radiat Oncol Biol Phys 2021;109(4):932-940', '10.1016/j.ijrobp.2020.09.063'),
    "33161013": ('Michaelidou', '2021', '18F-FDG-PET in guided dose-painting with intensity modulated radiotherapy in oropharyngeal tumours: A phase I study (FiGaRO).', 'Michaelidou A, Adjogatse D, Suh Y, et al', 'Radiother Oncol 2021;155:261-268', '10.1016/j.radonc.2020.10.039'),
    "33308265": ('Vempati', '2020', 'Phase I trial of dose-escalated stereotactic radiosurgery (SRS) boost for unfavorable locally advanced oropharyngeal cancer.', 'Vempati P, Halthore AN, Teckie S, et al', 'Radiat Oncol 2020;15(1):278', '10.1186/s13014-020-01718-w'),
    "33383061": ('Xiang', '2021', 'Prolongation of definitive head and neck cancer radiotherapy: Survival impact and predisposing factors.', 'Xiang M, Gensheimer MF, Pollom EL, et al', 'Radiother Oncol 2021;156:201-208', '10.1016/j.radonc.2020.12.025'),
    "33545255": ('Bauwens', '2021', 'Prevalence and distribution of cervical lymph node metastases in HPV-positive and HPV-negative oropharyngeal squamous cell carcinoma.', 'Bauwens L, Baltres A, Fiani DJ, et al', 'Radiother Oncol 2021;157:122-129', '10.1016/j.radonc.2021.01.028'),
    "33667582": ('Brolese', '2021', 'The impact of delivery daytime and seasonality of radiotherapy for head and neck cancer on toxicity burden.', 'Brolese EK, Cihoric N, Bojaxhiu B, et al', 'Radiother Oncol 2021;158:162-166', '10.1016/j.radonc.2021.02.039'),
    "33794570": ('Grover', '2021', 'A randomized prospective study comparing acute toxicity, compliance and objective response rate between simultaneous integrated boost and sequential intensity-modulated radiotherapy for locally advanced head and neck cancer.', 'Grover A, Soni TP, Patni N, et al', 'Radiat Oncol J 2021;39(1):15-23', '10.3857/roj.2020.01018'),
    "33848563": ('Elicin', '2021', 'The prognostic impact of daytime and seasonality of radiotherapy on head and neck cancer.', 'Elicin O, Koller Brolese E, Bojaxhiu B, et al', 'Radiother Oncol 2021;158:293-299', '10.1016/j.radonc.2021.04.004'),
    "33984351": ('Carsuzaa', '2021', 'Recommendations for postoperative radiotherapy in head &amp; neck squamous cell carcinoma in the presence of flaps: A GORTEC internationally-reviewed HNCIG-endorsed consensus.', 'Carsuzaa F, Lapeyre M, Gregoire V, et al', 'Radiother Oncol 2021;160:140-147', '10.1016/j.radonc.2021.04.026'),
    "34015385": ('Eekers', '2021', 'Update of the EPTN atlas for CT- and MR-based contouring in Neuro-Oncology.', 'Eekers DBP, Di Perri D, Roelofs E, et al', 'Radiother Oncol 2021;160:259-265', '10.1016/j.radonc.2021.05.013'),
    "34256319": ('Nutting', '2021', 'Dose-escalated intensity-modulated radiotherapy in patients with locally advanced laryngeal and hypopharyngeal cancers: ART DECO, a phase III randomised controlled trial.', 'Nutting CM, Griffin CL, Sanghera P, et al', 'Eur J Cancer 2021;153:242-256', '10.1016/j.ejca.2021.05.021'),
    "34311003": ('Al-Mamgani', '2021', 'Reduction of GTV to high-risk CTV radiation margin in head and neck squamous cell carcinoma significantly reduced acute and late radiation-related toxicity with comparable outcomes.', 'Al-Mamgani A, Kessels R, Navran A, et al', 'Radiother Oncol 2021;162:170-177', '10.1016/j.radonc.2021.07.016'),
    "34761832": ('Witek', '2022', 'Defining high-risk elective contralateral neck radiation volumes for oropharynx cancer.', 'Witek ME, Woody NM, Musunuru HB, et al', 'Head Neck 2022;44(2):317-324', '10.1002/hed.26924'),
    "34918547": ('Chiu', '2022', 'The quantitative impact of joint peer review with a specialist radiologist in head and neck cancer radiotherapy planning.', 'Chiu K, Hoskin P, Gupta A, et al', 'Br J Radiol 2022;95(1130):20211219', '10.1259/bjr.20211219'),
    "34927313": ('Kim', '2022', 'Stereotactic radiotherapy as planned boost after definitive radiotherapy for head and neck cancers: Systematic review.', 'Kim MS, Malik NH, Chen H, et al', 'Head Neck 2022;44(3):770-782', '10.1002/hed.26948'),
    "35000532": ('Ashour', '2022', 'Swallowing sparing intensity modulated radiotherapy versus standard parotid sparing intensity-modulated radiotherapy for treatment of head and neck cancer: a randomized clinical trial.', 'Ashour MG, Shouman TH, Hassouna AH, et al', 'Acta Oncol 2022;61(2):134-140', '10.1080/0284186X.2021.2022198'),
    "35065998": ('Al-Mamgani', '2022', 'The dosimetric and clinical advantages of the GTV-CTV-PTV margins reduction by 6 mm in head and neck squamous cell carcinoma: Significant acute and late toxicity reduction.', 'Al-Mamgani A, Kessels R, Janssen T, et al', 'Radiother Oncol 2022;168:16-22', '10.1016/j.radonc.2022.01.013'),
    "35098812": ('Toya', '2022', 'Prevalence and risk factors of retro-styloid lymph node metastasis in oropharyngeal carcinoma.', 'Toya R, Saito T, Fukugawa Y, et al', 'Ann Med 2022;54(1):436-441', '10.1080/07853890.2022.2031270'),
    "35138006": ('Lee', '2022', 'Reducing target volume in definitive radiotherapy for human papillomavirus-associated tonsil cancer.', 'Lee HI, Kim JH, Lee JH, et al', 'Head Neck 2022;44(4):989-997', '10.1002/hed.26994'),
    "35395276": ('Welz', '2022', 'Dose escalation to hypoxic subvolumes in head and neck cancer: A randomized phase II study using dynamic [18F]FMISO PET/CT.', 'Welz S, Paulsen F, Pfannenberg C, et al', 'Radiother Oncol 2022;171:30-36', '10.1016/j.radonc.2022.03.021'),
    "36107219": ('Mierzwa', '2022', 'Randomized Phase II Study of Physiologic MRI-Directed Adaptive Radiation Boost in Poor Prognosis Head and Neck Cancer.', 'Mierzwa ML, Aryal M, Lee C, et al', 'Clin Cancer Res 2022;28(23):5049-5057', '10.1158/1078-0432.CCR-22-1522'),
    "36511003": ('Mani', '2022', 'A prospective randomized comparison of simultaneous integrated boost with sequential boost intensity-modulated radiotherapy in locally advanced head and neck cancer.', 'Mani N, Aggarwal SK, Kumar I, et al', 'J Cancer Res Ther 2022;18(Supplement):S455-S459', '10.4103/jcrt.jcrt_1358_22'),
    "36690303": ('Terzidis', '2023', 'Tumor volume definitions in head and neck squamous cell carcinoma - Comparing PET/MRI and histopathology.', 'Terzidis E, Friborg J, Vogelius IR, et al', 'Radiother Oncol 2023;180:109484', '10.1016/j.radonc.2023.109484'),
    "36753275": ('Razavian', '2023', 'Association of Unilateral Radiotherapy With Contralateral Lymph Node Failure Among Patients With Squamous Cell Carcinoma of the Tonsil: A Systematic Review and Meta-analysis.', "Razavian NB, D'Agostino RB, Steber CR, et al", 'JAMA Netw Open 2023;6(2):e2255209', '10.1001/jamanetworkopen.2022.55209'),
    "36840723": ('Pollock', '2023', 'Gross tumor volume margin and local control in p16-positive oropharynx cancer patients treated with intensity modulated proton therapy.', 'Pollock AE, Arons D, Alexander GS, et al', 'Head Neck 2023;45(5):1088-1096', '10.1002/hed.27308'),
    "37261806": ('Castelli', '2023', 'Weekly Adaptive Radiotherapy vs Standard Intensity-Modulated Radiotherapy for Improving Salivary Function in Patients With Head and Neck Cancer: A Phase 3 Randomized Clinical Trial.', 'Castelli J, Thariat J, Benezery K, et al', 'JAMA Oncol 2023;9(8):1056-1064', '10.1001/jamaoncol.2023.1352'),
    "37363993": ('Sher', '2023', 'Efficacy and Quality-of-Life Following Involved Nodal Radiotherapy for Head and Neck Squamous Cell Carcinoma: The INRT-AIR Phase II Clinical Trial.', 'Sher DJ, Moon DH, Vo D, et al', 'Clin Cancer Res 2023;29(17):3284-3291', '10.1158/1078-0432.CCR-23-0334'),
    "37423227": ('Nutting', '2023', 'Dysphagia-optimised intensity-modulated radiotherapy versus standard intensity-modulated radiotherapy in patients with head and neck cancer (DARS): a phase 3, multicentre, randomised, controlled trial.', 'Nutting C, Finneran L, Roe J, et al', 'Lancet Oncol 2023;24(8):868-880', '10.1016/S1470-2045(23)00265-6'),
    "37560990": ('Lindegaard', '2023', 'A systematic review on clinical adaptive radiotherapy for head and neck cancer.', 'Lindegaard AM, Håkansson K, Bernsdorf M, et al', 'Acta Oncol 2023;62(11):1360-1368', '10.1080/0284186X.2023.2245555'),
    "37568173": ('Toya', '2023', 'Prevalence and risk factors for retropharyngeal and retro-styloid lymph node metastasis in hypopharyngeal carcinoma.', 'Toya R, Matsuyama T, Saito T, et al', 'Radiat Oncol 2023;18(1):134', '10.1186/s13014-023-02322-4'),
    "37739317": ('Bollen', '2023', 'Impact of consensus guidelines on delineation of primary tumor clinical target volume (CTVp) for head and neck cancer: Results of a national review project.', 'Bollen H, Gulyban A, Nuyts S', 'Radiother Oncol 2023;189:109915', '10.1016/j.radonc.2023.109915'),
    "37915046": ('Liu', '2023', 'Deep learning algorithm performance in contouring head and neck organs at risk: a systematic review and single-arm meta-analysis.', 'Liu P, Sun Y, Zhao X, et al', 'Biomed Eng Online 2023;22(1):104', '10.1186/s12938-023-01159-y'),
    "38019227": ('Batham', '2023', 'Comparative Study of Dysphagia-optimized Intensity Modulated Radiotherapy (Do-IMRT) and Standard Intensity Modulated Radiotherapy (S-IMRT) and Its Clinical Correlation in Head and Neck Cancer Patients.', 'Batham S, Gupta S, Ghosh A, et al', 'Asian Pac J Cancer Prev 2023;24(11):3697-3704', '10.31557/APJCP.2023.24.11.3697'),
    "38221636": ('Mehanna', '2024', 'CompARE: study protocol for a phase III randomised controlled platform trial comparing alternative regimens for escalating treatment of intermediate and high-risk oropharyngeal cancer.', 'Mehanna H, Gaunt P, Kong A, et al', 'Trials 2024;25(1):50', '10.1186/s13063-023-07881-1'),
    "38237893": ('Gogineni', '2024', 'Systematic Implementation of Effective Quality Assurance Processes for the Assessment of Radiation Target Volumes in Head and Neck Cancer.', 'Gogineni E, Schaefer D, Ewing A, et al', 'Pract Radiat Oncol 2024;14(3):e205-e213', '10.1016/j.prro.2023.12.012'),
    "38387811": ('De Bruycker', '2024', 'Disease Control and Late Toxicity in Adaptive Dose Painting by Numbers Versus Nonadaptive Radiation Therapy for Head and Neck Cancer: A Randomized Controlled Phase 2 Trial.', 'De Bruycker A, De Neve W, Daisne JF, et al', 'Int J Radiat Oncol Biol Phys 2024;120(2):516-527', '10.1016/j.ijrobp.2024.01.012'),
    "38507662": ('Huang', '2024', 'Reduced-Volume Irradiation of Uninvolved Neck in Patients With Nasopharyngeal Cancer: Updated Results From an Open-Label, Noninferiority, Multicenter, Randomized Phase III Trial.', 'Huang CL, Zhang N, Jiang W, et al', 'J Clin Oncol 2024;42(17):2021-2025', '10.1200/JCO.23.02086'),
    "38590644": ('Riggenbach', '2024', 'Oncologic outcome with versus without target volume compartmentalization in postoperative radiotherapy for oral cavity squamous cell carcinoma.', 'Riggenbach E, Waser M, Mueller SA, et al', 'Front Oncol 2024;14:1362025', '10.3389/fonc.2024.1362025'),
    "38636708": ('de Leeuw', '2024', 'A multicentric randomized controlled phase III trial of adaptive and 18F-FDG-PET-guided dose-redistribution in locally advanced head and neck squamous cell carcinoma (ARTFORCE).', 'de Leeuw ALMP, Giralt J, Tao Y, et al', 'Radiother Oncol 2024;196:110281', '10.1016/j.radonc.2024.110281'),
    "38636711": ('Zukauskaite', '2024', 'Comparison of 3-year local control using DAHANCA radiotherapy guidelines before and after implementation of five millimetres geometrical GTV to high-dose CTV margin.', 'Zukauskaite R, Kristensen MH, Eriksen JG, et al', 'Radiother Oncol 2024;196:110284', '10.1016/j.radonc.2024.110284'),
    "39078350": ('Margalit', '2024', 'Radiation Therapy for HPV-Positive Oropharyngeal Squamous Cell Carcinoma: An ASTRO Clinical Practice Guideline.', 'Margalit DN, Anker CJ, Aristophanous M, et al', 'Pract Radiat Oncol 2024;14(5):398-425', '10.1016/j.prro.2024.05.007'),
    "39224800": ('Haderlein', '2024', 'De-intensification of postoperative radiotherapy in head and neck cancer irrespective of human papillomavirus status-results of a prospective multicenter phase II trial (DIREKHT Trial).', 'Haderlein M, von der Grün J, Balermpas P, et al', 'Front Oncol 2024;14:1447123', '10.3389/fonc.2024.1447123'),
    "39236283": ('Rasmussen', '2024', 'Potential of E-Learning Interventions and Artificial Intelligence-Assisted Contouring Skills in Radiotherapy: The ELAISA Study.', 'Rasmussen ME, Akbarov K, Titovich E, et al', 'JCO Glob Oncol 2024;10:e2400173', '10.1200/GO.24.00173'),
    "39388190": ('Pan', '2024', 'Ninth Version of the AJCC and UICC Nasopharyngeal Cancer TNM Staging Classification.', 'Pan JJ, Mai HQ, Ng WT, et al', 'JAMA Oncol 2024;10(12):1627-35', '10.1001/jamaoncol.2024.4354'),
    "39508699": ('Abusamak', '2025', 'Chronotherapy in head and neck cancer: A systematic review and meta-analysis.', 'Abusamak M, Abu-Samak AA, Cai W, et al', 'Int J Cancer 2025;156(5):1015-1032', '10.1002/ijc.35234'),
    "39522824": ('de Leeuw', '2025', 'Protocol compliance in a multicentric phase III trial investigating scheduled adaptive radiotherapy and dose painting in head and neck cancer.', 'de Leeuw ALMP, Giralt J, Tao Y, et al', 'Radiother Oncol 2025;202:110612', '10.1016/j.radonc.2024.110612'),
    "39581350": ('Ursino', '2025', 'Deglutition preservation after swallowing (SWOARs)-sparing IMRT in head and neck cancers: definitive results of a multicenter prospective study of the Italian Association of Radiotherapy and Clinical Oncology (AIRO).', 'Ursino S, Malfatti G, Felice F, et al', 'Radiother Oncol 2025;203:110651', '10.1016/j.radonc.2024.110651'),
    "39897022": ('Enocson', '2025', 'Adaptive radiotherapy in locally advanced head and neck cancer: The importance of reduced margins.', 'Enocson H, Haraldsson A, Engström P, et al', 'Phys Imaging Radiat Oncol 2025;33:100696', '10.1016/j.phro.2025.100696'),
    "39938471": ('Colevas', '2025', 'NCCN Guidelines® Insights: Head and Neck Cancers, Version 2.2025.', 'Colevas AD, Cmelak AJ, Pfister DG, et al', 'J Natl Compr Canc Netw 2025;23(2):2-11', '10.6004/jnccn.2025.0007'),
    "39970442": ('Tang', '2025', 'Reduced-volume radiotherapy versus conventional-volume radiotherapy after induction chemotherapy in nasopharyngeal carcinoma: An open-label, noninferiority, multicenter, randomized phase 3 trial.', 'Tang LL, Chen L, Xu GQ, et al', 'CA Cancer J Clin 2025;75(3):203-215', '10.3322/caac.21881'),
    "39986542": ('Carsuzaa', '2025', 'Consensus for a postoperative atlas of sinonasal substructures from a modified Delphi study to guide radiotherapy in sinonasal malignancies.', 'Carsuzaa F, Favier V, Seguin L, et al', 'Radiother Oncol 2025;206:110784', '10.1016/j.radonc.2025.110784'),
    "40069741": ('Yang', '2025', 'Effectiveness of personalized open-face mask combined with styrofoam fixation in radiotherapy treatment of head and neck cancers: a prospective randomized controlled trial.', 'Yang F, Li J, Li B, et al', 'Radiat Oncol 2025;20(1):34', '10.1186/s13014-025-02609-8'),
    "40233286": ('van den Bosch', '2025', 'Clinical Benefit and Safety of Reduced Elective Dose in Definitive Radiotherapy for Head and Neck Squamous Cell Carcinoma: The UPGRADE-RT Multicenter Randomized Controlled Trial.', 'van den Bosch S, Doornaert PAH, Hoebers FJP, et al', 'J Clin Oncol 2025;43(23):2583-2594', '10.1200/JCO-24-02194'),
    "40258417": ('Kreike', '2025', 'Postoperative radiotherapy for oral cavity cancer with or without elective neck radiotherapy of the pN0 en bloc dissected neck: oncologic outcomes and late toxicity.', 'Kreike B, Al-Mamgani A, van Werkhoven E, et al', 'Radiother Oncol 2025;208:110896', '10.1016/j.radonc.2025.110896'),
    "40409364": ('Malone', '2025', 'Intrafraction motion stability of open vs. closed facemasks in head and neck radiotherapy: Insights from the OPEN phase III trial.', 'Malone C, Ryan S, Nicholson J, et al', 'Radiother Oncol 2025;209:110941', '10.1016/j.radonc.2025.110941'),
    "40419028": ('Lin', '2025', 'International Consensus Guideline on Delineation of the Clinical Target Volumes at Different Dose Levels for Nasopharyngeal Carcinoma (2024 Version).', 'Lin SJ, Guo QJ, Liu Q, et al', 'Int J Radiat Oncol Biol Phys 2025;123(2):415-431', '10.1016/j.ijrobp.2025.05.019'),
    "40419731": ('Pang', '2025', 'Multicentre evaluation of deep learning CT autosegmentation of the head and neck region for radiotherapy.', 'Pang EPP, Tan HQ, Wang F, et al', 'NPJ Digit Med 2025;8(1):312', '10.1038/s41746-025-01624-z'),
    "40502853": ('Lapeyre', '2025', 'A GORTEC survey on low-risk CTV-P2 delineation in head and neck cancers.', 'Lapeyre M, Pointreau Y, Alfonsi M, et al', 'Clin Transl Radiat Oncol 2025;53:100980', '10.1016/j.ctro.2025.100980'),
    "40515499": ('Zakeri', '2025', 'Outcomes of Reduced Elective Nodal Radiation Dose and Volume for Laryngeal, Hypopharyngeal, and p16-Negative Oropharyngeal Cancers.', 'Zakeri K, Wren SD, Shang T, et al', 'Head Neck 2025;47(11):2973-2981', '10.1002/hed.28217'),
    "40617442": ('Jensen', '2025', 'Danish Head and Neck Cancer Group (DAHANCA) Radiotherapy Quality Assurance Guidelines 2025. Update and new chapters: Planning of complex targets, hypofractionation, planning of reirradiation, target definition after induction chemotherapy, and clarification of the guidelines for elective targets.', 'Jensen K, Holm AIS, Eriksen JG, et al', 'Radiother Oncol 2025;210:111028', '10.1016/j.radonc.2025.111028'),
    "40651596": ('de Leeuw', '2025', 'Comparing adaptive and dose redistributed radiotherapy to conventional radiotherapy in head and neck cancer - Quality of life results from the phase III ARTFORCE trial.', 'de Leeuw ALMP, Hoebers FJP, Giralt J, et al', 'Radiother Oncol 2025;210:111044', '10.1016/j.radonc.2025.111044'),
    "40694723": ('Kiyota', '2025', 'Caution Needed Before Adopting Reduced-Dose Elective Neck Irradiation in Head and Neck Cancer: A Response to UPGRADE-RT.', 'Kiyota N, Mizusawa J, Zenda S, et al', 'J Clin Oncol 2025;43(26):2952-2953', '10.1200/JCO-25-00928'),
    "40694752": ('van den Bosch', '2025', 'Reply to: Caution Needed Before Adopting Reduced-Dose Elective Neck Irradiation in Head and Neck Cancer: A Response to UPGRADE-RT.', 'van den Bosch S, Hannink G, Kaanders JHAM', 'J Clin Oncol 2025;43(26):2953-2954', '10.1200/JCO-25-01390'),
    "40825443": ('Hansen', '2025', 'Radiotherapy quality assurance of patients with squamous cell carcinoma of the head and neck included in the DAHANCA 19 randomised phase III trial.', 'Hansen CR, Samsøe E, Smulders B, et al', 'Radiother Oncol 2025;211:111096', '10.1016/j.radonc.2025.111096'),
    "40833933": ('Sher', '2025', 'Impact of daily adaptive head and neck radiotherapy on toxicity and quality of life: results of the DARTBOARD phase II randomized trial.', 'Sher DJ, Avkshtol V, Lin MH, et al', 'J Natl Cancer Inst 2025;117(12):2488-2494', '10.1093/jnci/djaf232'),
    "40840174": ('Schröter', '2025', 'Randomized controlled trial of semi-individualized 3D-printed tissue retraction devices vs. standard shielding splints in head and neck cancer treated with intensity-modulated and particle radiotherapy (GUARD).', 'Schröter P, Christ LV, Dvornikovich K, et al', 'Oral Oncol 2025;169:107604', '10.1016/j.oraloncology.2025.107604'),
    "40907526": ('Tang', '2025', 'Primary target volume delineation for radiotherapy in nasopharyngeal carcinoma: CSTRO, CACA, CSCO, HNCIG, ESTRO, and ASTRO guidelines and contouring atlas.', 'Tang LL, Huang CL, Lin SJ, et al', 'Lancet Oncol 2025;26(9):e477-e487', '10.1016/S1470-2045(25)00326-2'),
    "40907527": ('Tang', '2025', 'Target volume delineation of the neck for radiotherapy in nasopharyngeal carcinoma: CSTRO, CACA, CSCO, HNCIG, ESTRO, and ASTRO guidelines and contouring atlas.', 'Tang LL, Huang CL, Lin SJ, et al', 'Lancet Oncol 2025;26(9):e488-e498', '10.1016/S1470-2045(25)00327-4'),
    "40925473": ('Evans', '2025', 'Delineation of the post-operative primary tumour and nodal clinical target volumes in oral cavity squamous cell carcinoma: European Society for Radiotherapy and Oncology (ESTRO) clinical guidelines.', 'Evans M, Bonomo P, Chan PC, et al', 'Radiother Oncol 2025;212:111135', '10.1016/j.radonc.2025.111135'),
    "40965329": ('Wordenskjold Stougaard', '2025', 'Impact of GTV-CTV margin and other predictors on radiation-induced dysphagia in head and neck cancer patients from DAHANCA group.', 'Wordenskjold Stougaard S, Zukauskaite R, Röttger R, et al', 'Acta Oncol 2025;64:1253-1261', '10.2340/1651-226X.2025.44021'),
    "40987385": ('Alyamani', '2025', 'Radiotherapy quality assurance of the prospective randomised EORTC-1219/DAHANCA-29 trial: an individual case review analysis.', 'Alyamani N, Abrunhosa-Branquinho A, Corning C, et al', 'Radiother Oncol 2025;213:111141', '10.1016/j.radonc.2025.111141'),
    "41057084": ('van den Bosch', '2025', 'Dose de-escalation of elective neck irradiation in head and neck cancer: A secondary analysis of acute toxicity findings from the randomized controlled UPGRADE-RT trial.', 'van den Bosch S, Cox MC, Doornaert PAH, et al', 'Radiother Oncol 2025;213:111196', '10.1016/j.radonc.2025.111196'),
    "41240223": ('El-Atta', '2025', 'Prospective study comparing acute toxicity and objective response rate between simultaneous integrated boost and sequential boost Intensity-Modulated radiation therapy for locally advanced head and neck squamous cell carcinoma.', 'El-Atta SSA, Maria AM, Abd-Elaziz LM, et al', 'Med Oncol 2025;42(12):553', '10.1007/s12032-025-03110-8'),
    "41317999": ('Biau', '2026', 'International guidelines for the delineation of the postoperative clinical target volumes (CTV) for parotid and submandibular gland cancers.', 'Biau J, Nutting C, Langendijk JA, et al', 'Radiother Oncol 2026;214:111317', '10.1016/j.radonc.2025.111317'),
    "41343184": ('Gharzai', '2026', 'Treatment Interruption and Outcomes in Head and Neck Cancer: A Secondary Analysis of 3 Randomized Clinical Trials.', 'Gharzai LA, Morris E, Schipper MJ, et al', 'JAMA Otolaryngol Head Neck Surg 2026;152(2):144-153', '10.1001/jamaoto.2025.4203'),
    "41391462": ('Frank', '2026', 'Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial.', 'Frank SJ, Busse PM, Lee JJ, et al', 'Lancet 2026;407(10524):174-184', '10.1016/S0140-6736(25)01962-2'),
    "41850038": ('Koch', '2026', 'Elective neck irradiation does not improve regional control or survival in pT3-T4N0 oral cavity SCC after high-yield neck dissection: A retrospective multicenter analysis.', 'Koch N, Yosefof E, Gleber-Netto FO, et al', 'Oral Oncol 2026;176:107946', '10.1016/j.oraloncology.2026.107946'),
    "41875914": ('Thomson', '2026', 'Proton beam therapy for oropharyngeal cancer (TORPEdO): a phase 3, randomised controlled trial.', 'Thomson DJ, Price JM, Tyler M, et al', 'Lancet 2026;407(10535):1259-1275', '10.1016/S0140-6736(26)00314-4'),
    "41910297": ('Sikdar', '2026', 'A prospective randomized study of sequential boost versus simultaneous integrated boost intensity-modulated radiation therapy with concurrent chemotherapy in locally advanced head and neck cancer.', 'Sikdar D, Joseph DM, Sharma N, et al', 'J Cancer Res Ther 2026;22(1):128-135', '10.4103/jcrt.jcrt_2004_24'),
    "41916649": ('Wang', '2026', 'Medial retropharyngeal nodal region sparing radiotherapy in nasopharyngeal carcinoma: five year analysis of open label, non-inferiority, multicentre, randomised phase 3 trial.', 'Wang SX, Tao YL, Gao TS, et al', 'BMJ 2026;392:e086050', '10.1136/bmj-2025-086050'),
    "42119642": ('de Leeuw', '2026', 'Acute and long-term toxicity profiles and final oncologic outcomes in the phase III ARTFORCE trial.', 'de Leeuw ALMP, Giralt J, Tao Y, et al', 'Radiother Oncol 2026;221:111572', '10.1016/j.radonc.2026.111572'),
    "42162744": ('Hsu', '2026', 'Multicenter validation and randomized crossover reader evaluation of deep learning-assisted tri-sequence three-dimensional MRI segmentation for hypopharyngeal tumor.', 'Hsu C, Ku HL, Lin SM, et al', 'Radiother Oncol 2026;221:111606', '10.1016/j.radonc.2026.111606'),
    "42176868": ('Petit', '2027', 'Defining the Role of SABR in Head and Neck Cancer: Results From a Multi-institutional Delphi Consensus.', 'Petit C, Phan J, Ng SP, et al', 'Int J Radiat Oncol Biol Phys 2027;127(1):157-165', '10.1016/j.ijrobp.2026.05.019'),
    "42296774": ('Thariat', '2026', 'Postoperative radiotherapy delineation after mandibular bone flap reconstruction in oral cavity and oropharyngeal cancers.', 'Thariat J, Marcy PY, Preudhomme R, et al', 'Oral Oncol 2026;180:108054', '10.1016/j.oraloncology.2026.108054'),
    "42531843": ('Ali', '2026', 'Incidence of retropharyngeal lymph node involvement in oropharyngeal squamous cell carcinoma: a systematic review and meta-analysis.', 'Ali S, Mohammed MES, Yousif M, et al', 'Oral Oncol 2026;181:108090', '10.1016/j.oraloncology.2026.108090'),
    "42567077": ('Dietze', '2026', 'De-escalation of radiotherapy in HPV-negative non-nasopharyngeal head and neck squamous cell carcinoma: a systematic review.', 'Dietze A, Zabini A, Schanne DH, et al', 'Oral Oncol 2026;181:108095', '10.1016/j.oraloncology.2026.108095'),
    "42690689": ('Dee', '2026', 'A phase II randomized study of proton therapy vs intensity-modulated radiation therapy in patients with unilateral head and neck cancer.', 'Dee EC, Kalman NS, Ma DJ, et al', 'J Natl Cancer Inst 2026 (online ahead of print)', '10.1093/jnci/djag257'),
    "42731759": ('Nicholson', '2026', 'OPEN: optimising patient experience in head and neck radiotherapy, a phase 3 randomised control trial comparing open versus closed face masks.', 'Nicholson J, Ryan S, Malone C, et al', 'Radiother Oncol 2026;224:111779', '10.1016/j.radonc.2026.111779'),
    "42824063": ('Lui', '2026', 'Impact of Updated Level IVa Nodal Delineation on Thyroid Dose and Hypothyroidism Risk in Nasopharyngeal Carcinoma.', 'Lui JCF, Lee VHF, Lee FKH, et al', 'Adv Radiat Oncol 2026;11(12):102178', '10.1016/j.adro.2026.102178'),
    "42967540": ('Rasmussen', '2027', 'A prospective randomized evaluation of AI assisted GTV contouring in head-and-neck radiotherapy.', 'Rasmussen ME, Ren J, Nijkamp JA, et al', 'Radiother Oncol 2027;226:111854', '10.1016/j.radonc.2026.111854'),
    "43039069": ('Selek', '2026', 'Global Interobserver Variation among Head and Neck Cancer Experts in Target Delineation and Plan Quality Given a Standardized Gross Tumor Volume.', 'Selek U, Abbasi AN, Bilgen I, et al', 'Pract Radiat Oncol 2026 (online ahead of print)', '10.1016/j.prro.2026.11.009'),
    "43126060": ('Prayongrat', '2027', 'Fully digital customized intraoral stent for head and neck cancer radiotherapy: dosimetric and clinical outcomes of a randomized phase II trial.', 'Prayongrat A, Koosrivinij S, Vacharaksa A, et al', 'Oral Oncol 2027;184:108258', '10.1016/j.oraloncology.2026.108258'),
    "43227617": ('Frei', '2026', 'De-intensification of postoperative radiotherapy in HNSCC by omitting contralateral elective neck irradiation - final results of the prospective, multicentric DIREKHT trial.', 'Frei C, Balermpas P, von der Grün J, et al', 'Oral Oncol 2026;185:108289', '10.1016/j.oraloncology.2026.108289'),
    "43233889": ('Castelli', '2026', 'Radiotherapy-Durvalumab without prophylactic neck irradiation in squamous cell carcinoma of the head and neck: Results from the REWRITe-GORTEC 2018-02 study.', 'Castelli J, Sun XS, Neveu E, et al', 'Eur J Cancer 2026;252:118239', '10.1016/j.ejca.2026.118239'),
}


def C(pmid):
    """Citation line with links."""
    first, year, title, who, ref, doi = CITS[pmid]
    return f"{who}. {title} {ref}" + sp(PL(title, first, year, pmid=pmid, doi=doi or None)) + "."


def R(pmid, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def F(pmc, label="full text (PMC)"):
    return (label, PMC + pmc + "/")


def g(label, pmid):
    """Supporting paper of a guideline recommendation."""
    first, year, title, who, ref, doi = CITS[pmid]
    return GR(label, title, first, year, pmid=pmid)


def L(pmid, label):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


# ------------------------------------------------------------------ RT_Technique: contouring targets (volumes)
CONTOUR_NOTE = HTML("after:Contouring_targets",
    "<h4>Where to find contouring guidelines</h4><p>The current international contouring guidelines, the CTV margin evidence and node-level data are on the "
    + wiki("Head_&_Neck/Anatomy", "Anatomy and contouring") + " page. The boxes below cover the size of the elective neck volume.</p>")

ELVOL = S("after:Contouring_targets", "Elective neck volume: unilateral neck, mapped neck, no elective neck", [
    E("Razavian 2023 (17 studies)", "ipsilateral neck RT in tonsil cancer", [
        "Meta-analysis of 16 retrospective and 1 prospective study; 1487 patients.",
        C("36753275"),
        "Contralateral neck failure 1.9% (95% CI 1.2-2.6). By T category: T1 1.3%, T2 3.0%, T3 11.3%, T4 16.0%; T3-4 vs T1-2 11.5% vs 1.8%, p&lt;0.001. (TNM 7th edition.)",
        "N2b-N3 vs N0-N2a: 3.0% vs 1.7%, p=0.07.",
        "Ipsilateral RT had a higher contralateral failure risk than bilateral RT (log odds ratio 1.29, 95% CI 0.09-2.48; p=0.04).",
        "Grade 3 or worse xerostomia 0.9%; feeding tube 13.3%.",
    ], read=[R("36753275")], tags=[META]),
    E("Al-Mamgani 2017 (11 studies)", "ipsilateral neck RT in oropharyngeal cancer", [
        "Pooled review; 1116 patients.",
        C("28779635"),
        "Contralateral regional failure 2.42% (95% CI 1.6-3.5; range 0-5.9%). Midline involvement was the strongest factor (p=0.001); T1 0.77%.",
    ], read=[R("28779635")], tags=[META]),
    E("DIREKHT (Germany, Switzerland)", "reduced volume and/or dose in postoperative RT, any HPV status", [
        "Prospective multicentre phase II; 150 patients (oral cavity 53, oropharynx 94). Main endpoint locoregional recurrence below 10% at 2 years.",
        C("39224800"),
        "2-year locoregional recurrence 5.6% (95% CI 1.7-9.2) overall and 14.1% (3.8-23.2) in oral cavity cancer; 3.5% (0.4-6.5) in non-irradiated or dose-reduced regions.",
        "Final report on the 140 oral cavity and oropharynx patients eligible for omission of the contralateral neck (pT1-3, pN0-2b, at most three ipsilateral nodes): " + C("43227617"),
        "Median follow-up 62.5 months: 5-year locoregional recurrence 6.0% (1.9-9.9), 3.0% (0.1-5.8) in non-irradiated or dose-reduced regions; DFS 84.1%, OS 88.4%.",
        "Dysphagia grade 2 in 15.2% and no grade 3 after 53 months.",
        "The authors advise caution with de-intensification in oral cavity cancer (2024 report).",
    ], read=[R("43227617", "PubMed abstract (2026)"), R("39224800", "PubMed abstract (2024)")], tags=["Phase II"]),
    E("Washington University (Contreras 2019)", "no postoperative RT to the pN0 neck", [
        "Single-arm phase II; 72 evaluable patients after resection and neck dissection; 71% of tumours involved or crossed the midline. Primary endpoint: more than 90% control in the unirradiated neck.",
        C("31246526"),
        "Median follow-up 53 months. Unirradiated neck control 97% (95% CI 93.4-100); both neck failures came with local failure.",
        "5-year local control 84%, regional control 93%, PFS 60%, OS 64%. Quality of life not different from baseline at 12 and 24 months.",
    ], read=[R("31246526")], tags=[SA2]),
    E("Netherlands, 12 centres (Kreike 2025)", "oral cavity, pN0 neck: RT to tumour bed only vs tumour bed + neck", [
        "Pooled retrospective comparison; 118 vs 146 patients.",
        C("40258417"),
        "Median follow-up 60 months. 5-year regional control 96% in both groups; local control 92% vs 91%; OS 80% vs 78%.",
        "Irradiating the pN0 neck was associated with late grade 2-3 xerostomia (OR 4.93, p&lt;0.01) and dysphagia (OR 5.29, p&lt;0.01).",
        "A second retrospective series (156 patients, pT3-4 N0 oral cavity cancer, at least 18 nodes dissected) also found no gain from neck RT: regional recurrence 6.4% overall. " + C("41850038"),
    ], read=[R("40258417"), R("41850038")], tags=[RETRO]),
    E("NKI Amsterdam (de Veij Mestdagh 2020)", "SPECT/CT lymph drainage mapping to choose the elective neck", [
        "Prospective; 50 patients, lateralised T1-3 N0-2b; the contralateral neck was treated only where tracer drained. Compared with a 1:1 matched historical group with bilateral elective RT.",
        C("32240908"),
        "Median follow-up 33 months. Contralateral regional failure 1 patient (2%, 95% CI 0-6).",
        "Mapped vs bilateral: grade 2 or worse dysphagia 54% vs 82%, tube feeding 10% vs 50%, late grade 2 or worse xerostomia 9% vs 54% (all p&lt;0.001).",
        "Follow-on multicentre study with contralateral sentinel node procedure (90 patients, T1-4 N0-2b): 54% had no contralateral drainage and 9% had a positive contralateral sentinel node (Al-Mamgani A, ESTRO 2026, " + a(EST26 + "570/", "abstract book") + "). Failure rates were not on the page read.",
    ], read=[R("32240908"), ("ESTRO 2026 abstract book", EST26 + "570/")], tags=[PRO]),
    E("Belgium (Longton 2020)", "elective volume limited to the levels of up to four sentinel nodes, cN0", [
        "Phase I-II; 44 patients with definitive (chemo)radiotherapy.",
        C("32294522"),
        "16% had unpredicted drainage; 48% drained to one side. The nodal CTV was smaller by a factor of 2 than with guideline selection (p&lt;0.0001).",
        "Median follow-up 46 months: one regional relapse in a non-irradiated area.",
    ], read=[R("32294522")], tags=["Phase I-II"]),
    E("INRT-AIR (UT Southwestern)", "involved nodes only, no elective neck RT", [
        "Single-arm phase II; 67 patients (oropharynx 49, larynx/hypopharynx 18). 70 Gy/35 to gross disease, 66.5 Gy to suspicious nodes chosen by imaging criteria and an AI model. Primary endpoint: solitary elective volume recurrence.",
        C("37363993"),
        "Median follow-up 33.4 months. 2-year solitary elective nodal recurrence 0%. Gastrostomy 21%; no disease-free patient chronically dependent. MDADI 89.1 at 12 and 92.6 at 24 months.",
        "Long-term report pooling INRT-AIR and DARTBOARD (117 patients): solitary elective nodal recurrence 0% at 3 and 5 years; 3-year local and regional recurrence 9.5% and 4.3%; 3-year OS 89%, PFS 78% (Young S, ESTRO 2026, " + a(EST26 + "662/", "abstract 4291") + ").",
        "The authors ask for more prospective studies before use outside a trial. The randomised comparison (INVERT) is recruiting.",
    ], read=[R("37363993"), ("ESTRO 2026 abstract book, pages 662-663", EST26 + "663/")], tags=[SA2]),
    E("REWRITe-GORTEC 2018-02 (France)", "RT + durvalumab without prophylactic neck RT in frail patients", [
        "Single-arm phase II; 57 patients, T1-4 N0-2b, unfit for chemoradiotherapy. 69.96 Gy to tumour and nodes, 52.8 Gy to the adjacent nodal level only.",
        C("43233889"),
        "1-year nodal control in the unirradiated neck 96.5% (95% CI 89.0-99.4). Most failures were at the primary site (n=17). OS 70% at 1 year, 61% at 2 years.",
        "Three grade 5 immune-related events.",
    ], read=[R("43233889")], tags=[SA2]),
    E("EVADER (CCTG HN.10, Canada)", "volume-reduced elective neck RT in low-risk HPV-related oropharyngeal cancer", [
        "Single-arm phase II; 103 patients, T1-3 N0-1 (TNM 8th edition). Primary endpoint: 2-year event-free survival; the null hypothesis was 85%. Results as posted on ClinicalTrials.gov: event-free survival 91.8% (86.6-97.4), OS 94.7% (90.2-99.3), locoregional control 94.8% (90.5-99.3); the time point is not stated in the record read.",
        "Presented at ASTRO 2024 (Bratman SV, et al.); no PubMed report of the results found. HPV de-escalation trials are on the " + wiki("Head_&_Neck/Oropharynx", "Oropharynx") + " page.",
    ], read=[("ClinicalTrials.gov NCT03822897", "https://clinicaltrials.gov/study/NCT03822897"), ("CCTG bulletin", "https://ctg.queensu.ca/bulletin/radiotherapy-de-escalation-possible-low-risk-hpv-related-oropharyngeal-squamous-cell"), ("ASCO 2020 abstract TPS6592 (design)", "https://ace.asco.org/content/307695/abstract/191658")], tags=[SA2, "Registry results only"]),
    E("Nasopharynx", "volume trials, in one line each", [
        "Upper-neck vs whole-neck elective RT (n=446): 5-year regional relapse-free survival 95.0% vs 94.9%, with less late toxicity (" + L("38507662", "J Clin Oncol 2024") + ").",
        "Sparing the medial retropharyngeal nodes (n=568): 5-year local relapse-free survival 89.2% vs 90.6%, with less dysphagia (" + L("41916649", "BMJ 2026") + ").",
        "Post-induction vs pre-induction GTV (n=445): 3-year locoregional relapse-free survival 91.5% vs 91.2% (" + L("39970442", "Tang 2025") + ").",
        "Details: " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage") + ".",
    ], read=[R("38507662"), R("41916649"), R("39970442")], tags=[P3]),
], intro="No randomised trial with results was found on unilateral vs bilateral neck RT, mapped neck RT or omission of elective neck RT in squamous cell cancer outside the nasopharynx. "
         "Running: SELECT (SPECT-CT guided vs bilateral neck, phase III, 510 patients planned), PRESERVE (pN0 neck omission, randomised, accrual closed), INVERT (involved nodes vs elective neck, randomised phase II). "
         "A randomised unilateral-neck trial (NCT03622164) stopped after 22 patients.")

# ------------------------------------------------------------------ RT_Technique: dose
RCR_DOSE = G("after:Dose_regimens", "Royal College of Radiologists 2024 (UK): dose fractionation, 4th edition", [
    ("Definitive RT alone", "(oropharynx, hypopharynx, larynx other than T1-2 glottic): 70 Gy in 35 fractions over 7 weeks", "Grade A"),
    ("RT alone, accelerated", "70 Gy in 35 fractions, 6 fractions a week", "Grade B"),
    ("RT alone, 6 weeks", "65-66 Gy in 30 fractions", "Grade C"),
    ("With concurrent chemotherapy", "70 Gy in 35 fractions over 7 weeks", "Grade B"),
    ("With chemotherapy, alternatives", "70 Gy in 33 fractions (oropharynx), or 65-66 Gy in 30 fractions", "Grade C"),
    ("Elective nodes", "the standard is an EQD2 of 50 Gy: 54 Gy in 30 or 56-57 Gy in 35 fractions" + refs(g("Nevens 2017", "27528118"), g("van den Bosch 2025 (published later)", "40233286")), "Grade C"),
    ("Postoperative", "60 Gy in 30 fractions to operated areas; up to 66 Gy in 33 fractions to high-risk subvolumes (extracapsular spread, positive or close margins)", "Grade B"),
    ("Postoperative, elective levels", "54-60 Gy in 30 fractions to dissected, node-negative levels; 54-56 Gy in 30-33 fractions to undissected elective levels"
     , "Grade C"),
], "Source: " + a(RCRF, "RCR Radiotherapy dose fractionation, 4th edition, chapter 7 (PDF)") + ". Grades: Oxford Centre for Evidence-Based Medicine. The links are the main elective-dose trials, not the document's own list.")

ELDOSE = S("after:Dose_regimens", "Elective neck dose: 40-43 Gy vs 50 Gy", [
    E("UPGRADE-RT (Netherlands)", "elective neck 43 Gy vs 50 Gy, RT alone", [
        "Randomised 2:1, five centres, 2016-2022; 300 patients (295 analysed), cT2-4 N0-2 oropharynx, larynx or hypopharynx, no chemotherapy. 68 Gy/34 in 5.5 weeks to gross disease. Primary endpoint: normalcy of diet at 1 year.",
        C("40233286"),
        "Median follow-up 24.5 months. Normalcy of diet 91.6 vs 92.6 (difference -1.1, 95% CI -6.5 to 4.4): primary endpoint not met.",
        "2-year recurrence in electively irradiated nodes 4.9% (43 Gy; upper one-sided 95% limit 7.5%, below the 9% boundary) vs 4.3% (50 Gy).",
        "2-year local control 81.4% vs 84.5% (HR 1.28, 0.69-2.40); overall regional control 90.4% vs 91.5% (HR 1.10, 0.48-2.50); OS 83.3% vs 78.7% (HR 0.83, 0.49-1.40).",
        "Acute grade 3 or worse dysphagia (tube feeding) 10.7% vs 19.2% (RR 0.56, 0.32-0.98). " + C("41057084"),
        "Conclusion: 43 Gy is safe with definitive RT alone. The first 38 patients had 66 Gy/33 in 5 weeks; that schedule gave more grade 3 or worse late laryngeal toxicity in larynx and hypopharynx cancer (12.5% vs 2.1% at 2 years, p=0.007) and was dropped.",
        "A letter from the JCOG1912 group urges caution before adoption (" + L("40694723", "Kiyota 2025") + "; " + L("40694752", "reply") + ").",
    ], read=[F("PMC12316137"), R("41057084", "PubMed abstract (acute toxicity)")], tags=[RCT, P3]),
    E("Leuven/Ghent trial (Belgium; NCT01812486)", "elective neck EQD2 40 Gy vs 50 Gy, (chemo)radiotherapy", [
        "Randomised 1:1, multicentre; 200 patients, EQD2 70 Gy to gross disease. Primary endpoint: dysphagia.",
        "5-year report: " + C("32044165"),
        "5-year regional recurrence 14.0% (40 Gy) vs 7.5% (50 Gy), p=0.10. Nine of 13 regional recurrences in the 40 Gy arm lay in the high-dose volume; two per arm lay in the elective volume. 5-year OS 56.5% vs 49.6%, p=0.56.",
        "2-year report: " + C("27528118"),
        "Less dysphagia at 6 months was a trend only and was lost in longitudinal analysis; any salivary toxicity was lower at 6 months (p=0.01) and 18 months (p=0.03).",
        "Early report: grade 3 or worse dysphagia at 3 months 2% vs 11%, p=0.03. " + C("23953410"),
        "Quality of life: no clinically relevant gain from the lower elective dose alone. " + C("32920767"),
        "The authors state that the trial was too small to prove non-inferiority.",
    ], read=[R("32044165", "PubMed abstract (2020)"), R("27528118", "PubMed abstract (2017)"), R("23953410", "PubMed abstract (2013)"), R("32920767", "PubMed abstract (quality of life)")], tags=[RCT, P3]),
    E("Dietze 2026", "de-escalated RT in HPV-negative or mixed disease", [
        "Systematic review of 14 prospective studies (10 definitive, 4 postoperative).",
        C("42567077"),
        "Elective nodal failure 0-4.6%; most recurrences were in the high-dose volume.",
        "Randomised data on elective dose are mixed: two trials kept regional control with less acute toxicity; a third was stopped for futility (not named in the abstract).",
    ], read=[R("42567077")], tags=["Systematic review", ABS]),
    E("UT Southwestern (Sher 2021)", "40 Gy to a reduced elective volume", [
        "Single-arm phase II; 72 patients (oropharynx 51, larynx 21), 90% with chemoradiotherapy. Primary endpoint: solitary elective volume recurrence.",
        C("33127491"),
        "Median follow-up 24.7 months: no solitary elective recurrence; 7 nodal recurrences (5 in-field, 2 elective with in-field recurrence).",
    ], read=[R("33127491")], tags=[SA2]),
    E("Leuven/Ghent (Nevens 2017)", "where recurrences arise after 40 Gy", [
        C("28342647"),
        "233 patients, median follow-up 26 months: 2-year recurrence in electively irradiated nodes 3.9% (95% CI 1.8-6.0); no link with site, stage or HPV.",
    ], read=[R("28342647")], tags=[RETRO]),
    E("Memorial Sloan Kettering (Zakeri 2025)", "40 Gy elective dose in larynx, hypopharynx and p16-negative oropharynx, with chemotherapy", [
        C("40515499"),
        "73 patients, median follow-up 23.3 months: no solitary elective recurrence; all 8 locoregional recurrences involved the 70 Gy volume.",
        "30 Gy elective dose in HPV-related cancer is on the " + wiki("Head_&_Neck/Oropharynx", "Oropharynx") + " page.",
    ], read=[R("40515499"), F("PMC12947948")], tags=[RETRO]),
], intro="Two randomised trials (500 patients) have compared elective doses. Neither showed more recurrence in the elective neck; neither showed a lasting swallowing benefit. Overall regional recurrence was numerically higher with 40 Gy in the Belgian trial. "
         "A phase III non-inferiority trial with chemoradiotherapy (JCOG1912 NEW BRIDGE: 40 Gy two-step vs 56 Gy, 400 patients planned) has not reported.")

ESC = S("after:Dose_regimens", "Dose escalation to the whole tumour with IMRT", [
    E("ART DECO (UK)", "67.2 Gy/28 vs 65 Gy/30, larynx or hypopharynx", [
        "Randomised phase III; 276 patients, stage III-IVA/B, 2011-2015; two cycles of cisplatin where fit, induction chemotherapy allowed. Elective dose 56 Gy/28 vs 54 Gy/30. Primary endpoint: time to locoregional failure. Closed early for futility.",
        C("34256319"),
        "Median follow-up 47.9 months. Locoregional failure 30.4% vs 27.5%; adjusted subhazard ratio 1.16 (95% CI 0.74-1.83), p=0.519.",
        "Acute grade 2 pharyngeal mucositis 42% vs 32%; no difference in grade 3 or worse acute or late toxicity.",
        "Conclusion: no better locoregional control. (The earlier phase I-II cohort study had suggested a gain: " + L("21236602", "Miah 2012") + ".)",
    ], read=[R("34256319")], tags=[RCT, P3, ABS]),
    E("GORTEC 2004-01 (France)", "75 Gy/35 IMRT vs 70 Gy/35 3D-RT, both with cisplatin", [
        "Randomised phase III; 188 patients, 85% oropharynx, 73% stage IVA. Primary endpoint: locoregional progression.",
        C("32417348"),
        "Median follow-up 60.5 months. Locoregional progression adjusted HR 1.13 (95% CI 0.64-1.98), p=0.68; survival adjusted HR 1.19 (0.78-1.81), p=0.42. No interaction with p16.",
        "Grade 2 or worse xerostomia (IMRT vs 3D) 23% vs 63% at 1 year and 11% vs 45% at 3 years.",
        "Conclusion: 5 Gy more with IMRT did not improve control; IMRT reduced xerostomia.",
    ], read=[R("32417348")], tags=[RCT, P3, ABS]),
    E("CompARE, dose-escalation arm (UK)", "64 Gy/25 in 5 weeks vs 70 Gy/35, both with cisplatin; intermediate- and high-risk oropharynx", [
        "Randomised phase III platform trial; 172 control and 85 escalated patients, 27 centres. Recruitment to the escalated arm was suspended after a serious adverse event.",
        "Sanghera P, et al. ICHNO-ECHNO 2022, abstract OC-0014 (efficacy); Vreugdenhil M, et al. OC-0035 (harms). Protocol: " + L("38221636", "Trials 2024") + ".",
        "Median follow-up 36.7 months. 3-year event-free survival 68% (escalated) vs 72%; adjusted HR 1.00 (95% CI 0.62-1.62). 3-year OS 74% vs 79%; adjusted HR 1.17 (0.66-2.05).",
        "Acute grade 3 or worse mucositis 69% vs 48%, p=0.001; swallowing scores (MDADI) about 5 points worse on follow-up.",
        "No full paper for this arm found.",
    ], read=[("ESTRO abstract OC-0014", "https://estro.org/Congresses/ICHNO-%E2%80%93-ECHNO-2022/1280/newdatafromrandomisedtrials/9890/resultsfromcomparephaseiiirct-doseescalatedchemora"),
             ("ESTRO abstract OC-0035", "https://estro.org/Congresses/ICHNO-%E2%80%93-ECHNO-2022/1282/innovativehighlights3/9908/harmsandqualityofliferesultsofthedoseescalatedchem")], tags=[RCT, P3, CONG]),
], intro="Three phase III comparisons of a moderately higher tumour dose with IMRT were all negative. Altered fractionation is on its own page: " + wiki("Head_&_Neck/Altered_Fractionation", "Altered fractionation") + ".")

PAINT = S("after:Dose_regimens", "Image-guided dose painting and focal boost", [
    E("ARTFORCE (Netherlands, Spain, France)", "FDG-PET guided redistribution 64-84 Gy with adaptation at fraction 10 vs uniform 70 Gy, both with cisplatin", [
        "Randomised phase III; 221 eligible patients (109 vs 112), T3-4 N0-3, 2012-2019; closed early at 84% of accrual. Primary endpoints: 2-year locoregional control and toxicity.",
        C("38636708"),
        "2-year locoregional control 81% (95% CI 74-89) vs 74% (66-83); HR 0.75 (0.43-1.31), p=0.31.",
        "Grade 3 or worse pharyngolaryngeal stenosis 4% vs 0%, p=0.05; other toxicity similar.",
        "Post hoc gains in N0-1 disease (HR 0.21, 0.05-0.93) and oropharynx (HR 0.31, 0.10-0.95).",
        "5-year report: locoregional control HR 0.78 (0.45-1.36), p=0.39; late toxicity as before. " + C("42119642"),
        "Quality of life was overall comparable: " + L("40651596", "de Leeuw 2025") + ". 64% of the experimental arm had at least one protocol deviation in dose painting or adaptation: " + L("39522824", "quality assurance report") + ".",
    ], read=[R("38636708", "PubMed abstract (2-year)"), R("42119642", "PubMed abstract (5-year)"), R("40651596", "PubMed abstract (quality of life)"), R("39522824", "PubMed abstract (compliance)")], tags=[RCT, P3, ABS]),
    E("C-ART-2 (Ghent, Belgium)", "adaptive dose painting by numbers vs standard IMRT, with or without chemotherapy", [
        "Randomised phase II, two centres; 95 patients (47 vs 48). Primary endpoints: 1-year local and regional control.",
        C("38387811"),
        "Median follow-up 31 months. Local control 91% vs 78% at 1 year and 88% vs 75% at 2 years (HR 3.13 as printed, 95% CI 1.13-8.71; p=0.021). Regional control and OS similar.",
        "Grade 3 or worse late toxicity 36% vs 20%, p=0.1. Grade 4 or worse mucosal ulcers were seen in 29% of smokers vs 8% of non-smokers in the dose-painting arm; one arterial blowout after a grade 5 mucosal event.",
        "Dose limit added after 4 of the first 7 patients had grade 3 or worse ulcers: no more than 1.75 cm3 above 84 Gy. Basis: 9 grade 4 ulcers in 39 earlier patients (" + L("28885076", "Olteanu 2018") + ").",
    ], read=[R("38387811"), R("28885076")], tags=[RP2, ABS]),
    E("University of Michigan (Mierzwa 2022)", "80 Gy to MRI-defined resistant subvolumes vs 70 Gy, both with weekly platinum; poor-prognosis disease", [
        "Randomised phase II; 81 patients. Subvolumes from blood-volume and diffusion MRI at baseline and fraction 10. Primary endpoint: DFS (one-sided 0.1).",
        C("36107219"),
        "DFS HR 0.849, p=0.31; OS HR 1.19, p=0.66: primary endpoint not met.",
        "Locoregional failure HR 0.43, p=0.047; 2-year incidence 18% (90% CI 10-31) vs 40% (27-53). No significant difference in toxicity.",
    ], read=[R("36107219")], tags=[RP2, ABS]),
    E("Tuebingen (Welz 2022)", "77 Gy/35 to hypoxic subvolumes vs 70 Gy/35, FMISO PET", [
        "Randomised phase II, closed early for slow accrual; 53 enrolled, 39 with hypoxic tumours randomised.",
        C("35395276"),
        "5-year local control 100% in non-hypoxic vs 74% in hypoxic tumours (p=0.039). Escalated vs standard: 16/19 vs 10/17 controlled, p=0.150. No relevant toxicity difference.",
    ], read=[R("35395276")], tags=[RP2, ABS]),
    E("FiGaRO (UK)", "71.5 Gy/30 to FDG-avid residual tumour after one cycle of induction chemotherapy, oropharynx", [
        "Phase I; 29 included, 24 treated.",
        C("33161013"),
        "Grade 3 or worse mucosal toxicity at 12 months in 4 patients (19.1%), higher than the authors expected; no persistent ulcer at 12 months. 3-year OS 87.5%.",
    ], read=[R("33161013")], tags=["Phase I", ABS]),
], intro="The one phase III trial was negative. Two of three small randomised phase II trials found better local or locoregional control, none a survival gain; ulcers and stenosis were the main extra harm.")

SIB = S("after:Dose_regimens", "Simultaneous integrated boost vs sequential boost", [
    E("Jiang 2019 (7 studies)", "SIB-IMRT vs sequential-boost IMRT", [
        "Meta-analysis of randomised and other studies; 1049 patients.",
        C("31441887"),
        "OS HR 0.94 (95% CI 0.70-1.27); PFS HR 1.03 (0.82-1.30); locoregional recurrence-free survival HR 0.98 (0.65-1.47); distant metastasis-free survival HR 0.87 (0.50-1.53). Severe acute toxicity similar.",
    ], read=[R("31441887")], tags=[META]),
    E("Grover 2021 (India)", "SIB 66 Gy/30 vs sequential 70 Gy/35, weekly cisplatin", [
        "Randomised; 110 patients, oropharynx, hypopharynx, larynx.",
        C("33794570"),
        "Grade 3 dysphagia 72% (SIB) vs 41.2%, p=0.006; mucositis, dermatitis and tube use similar. Fewer treatment interruptions with SIB (p=0.028). Response at 3 months similar.",
    ], read=[R("33794570")], tags=[RCT, ABS]),
    E("Sikdar 2026 (India)", "SIB 66 Gy/30 vs sequential 70 Gy/35, weekly cisplatin", [
        "Randomised; 66 patients.",
        C("41910297"),
        "Grade 3 or worse dysphagia 45.5% (SIB) vs 24.2%, p=0.001 as printed. PFS (p=0.855) and OS (p=0.554) the same after 4 years.",
    ], read=[R("41910297")], tags=[RCT, ABS]),
    E("Smaller randomised trials", "same question", [
        C("41240223") + " 60 patients after induction chemotherapy; 2-year OS 71.2% (SIB) vs 53.2%, no test given in the abstract.",
        C("36511003") + " 34 patients; OS and DFS the same, acute toxicity numerically higher with SIB.",
        C("29960876") + " 60 patients; accelerated SIB 60 Gy vs SIB 70 Gy/35: 2-year OS 86.7% vs 60.0% (p=0.020), with imbalance of primary site.",
        "A phase III trial in nasopharyngeal cancer asked the same question (" + L("29302704", "Lertbutsayanukul 2018") + "); see " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage") + ".",
    ], read=[R("41240223"), R("36511003"), R("29960876")], tags=[RCT, ABS]),
], intro="No difference in tumour control has been shown. The randomised trials that changed the fraction size as well (2.2 Gy with SIB) found more severe acute dysphagia with SIB.")
# ------------------------------------------------------------------ RT_Technique: masks and intraoral devices
MASK = S("after:Thermoplastic_masks", "Randomised trials of masks", [
    E("OPEN (Ireland)", "closed 5-point mask vs open 3-point vs open 5-point mask with surface guidance", [
        "Randomised phase III, 1:1:1; 230 patients without claustrophobia, 2024-2025.",
        C("42731759"),
        "Set-up shifts differed only in the longitudinal axis, where the closed mask had larger shifts (p&lt;0.001). Tolerability, overall experience and distress at the end of treatment were better with both open masks (p&lt;0.01).",
        "Interim analysis of intrafraction motion (56 patients): margins of 1.8, 1.7 and 1.3 mm (vertical, lateral, longitudinal) for all mask types. " + C("40409364"),
    ], read=[R("42731759"), R("40409364", "PubMed abstract (interim analysis)")], tags=[RCT, P3, ABS]),
    E("Sharp 2005 (Sweden)", "head mask vs head-and-shoulder mask", [
        "Randomised; 260 patients (241 evaluated).",
        C("15629618"),
        "No difference in reproducibility on portal films. More claustrophobia with the head-and-shoulder mask (p=0.023), and more skin reactions at 60 Gy or more.",
    ], read=[R("15629618")], tags=[RCT, ABS]),
    E("Yang 2025 (China)", "open-face mask with styrofoam vs closed mask", [
        "Randomised; 106 patients, weekly cone-beam CT.",
        C("40069741"),
        "Calculated PTV margins (X/Y/Z) 2.20/3.12/2.57 mm vs 2.35/3.58/2.86 mm. Comfort better with the open mask (p&lt;0.001); anxiety not significantly different.",
    ], read=[R("40069741")], tags=[RCT, ABS]),
    E("Wiant 2016 (USA)", "open vs closed mask, surface imaging", [
        "Randomised; 50 patients.",
        C("27025164"),
        "Mean intrafraction shift with the open mask 0.9 mm. Posture change the same; anxiety and claustrophobia scores lower with the open mask but not significantly.",
    ], read=[R("27025164")], tags=[RCT, ABS]),
], intro="In four randomised trials, open or smaller masks kept set-up accuracy; the largest showed better patient experience.")

STENT = S("after:Thermoplastic_masks", "Intraoral devices that displace normal tissue", [
    E("Prayongrat 2027 (Thailand)", "customised 3D-printed intraoral stent vs none", [
        "Randomised phase II; 66 patients (64 analysed). Primary endpoint: grade 2 or worse oral mucositis.",
        C("43126060"),
        "Mean dose to the opposite jaw 29.0 vs 45.2 Gy (p=0.006), oral cavity 48.3 vs 55.3 Gy (p=0.049). Grade 2 or worse mucositis 67.7% vs 57.6%, p=0.447: not reduced.",
    ], read=[R("43126060")], tags=[RP2, ABS]),
    E("GUARD (Heidelberg, Germany)", "3D-printed tissue retraction device vs standard dental splint", [
        "Randomised; 34 patients (29 evaluable). Primary endpoint: grade 3 or worse mucositis in the region next to or opposite the CTV.",
        C("40840174"),
        "0/13 vs 9/16 patients, p&lt;0.001. Tongue mean dose 16.71 vs 29.26 Gy for tumours above the oral cavity (p=0.034).",
    ], read=[R("40840174")], tags=[RP2, ABS]),
])

# ------------------------------------------------------------------ RT_Technique: set-up, IGRT, margins
IGRT_G = G("after:Daily_setup_variations", "ESTRO ACROP 2017 and DAHANCA 2025: positioning and verification", [
    ("Mask:", "three or more fixation points; a 5-point mask if the low neck is treated", "ESTRO ACROP, no grade"),
    ("Matching:", "use bony structures close to the target as its surrogate; correct systematic error early in the course", "ESTRO ACROP, no grade"),
    ("CTV-PTV margin:", "each department should measure its own set-up errors and derive the margin from them; no fixed value is given", "ESTRO ACROP and DAHANCA, no grade"),
    ("Replanning:", "always when a critical normal tissue is at risk of overdose, or when target coverage is not sufficient" + refs(g("Hong 2005", "15708257"), g("Navran 2019", "30005953")), "DAHANCA, no grade"),
], "Sources: " + a(PMC + "PMC7033761/", "Leech 2017, ESTRO ACROP guideline (PMC)") + "; " + a(DAH, "DAHANCA radiotherapy guidelines 2025 (PDF)")
    + ". The linked papers are the main margin studies on this page, not the documents' own lists.")

MARGIN = S("after:Daily_setup_variations", "PTV margin with daily image guidance: 3 mm vs 5 mm", [
    E("NKI Amsterdam (Navran 2019)", "CTV-PTV margin 3 mm vs 5 mm, VMAT with daily cone-beam CT", [
        "Consecutive cohorts, 2013-2016; 208 vs 206 patients.",
        C("30005953"),
        "Acute grade 3 toxicity 53.8% vs 65%, p=0.032; grade 3 mucositis 30.8% vs 42.2%, p=0.008; feeding tube 22.1% vs 33.5%, p=0.026.",
        "Late grade 2 or worse xerostomia 15.8% vs 19.4% at 2 years, p=0.8.",
        "2-year locoregional control 79.9% vs 79.2%; OS 75.2% vs 75.1%.",
    ], read=[R("30005953")], tags=[RETRO, ABS]),
    E("UC Davis (Chen 2014)", "3 mm vs 5 mm, IMRT with daily image guidance", [
        "Consecutive cohorts; 264 vs 103 patients.",
        C("24174221"),
        "3-year locoregional control 80% vs 78%, p=0.75. Gastrostomy at 1 year 3% vs 10%, p=0.001; oesophageal stricture 7% vs 14%, p=0.01.",
    ], read=[R("24174221")], tags=[RETRO, ABS]),
], intro="No randomised trial of daily vs weekly image guidance or of PTV margin alone was found in head and neck cancer. Two randomised trials combine smaller margins with replanning (DARTBOARD below; ReSTART, 3 mm with two replans vs 5 mm, has not reported). "
         "The GTV-CTV margin is covered on the " + wiki("Head_&_Neck/Anatomy", "Anatomy and contouring") + " page.")

ART = S("after:Daily_setup_variations", "Adaptive radiotherapy", [
    E("ARTIX (GORTEC, France)", "weekly replanning vs one IMRT plan, stage III-IVB oropharynx with chemotherapy", [
        "Randomised phase III, 11 centres, 2013-2018; 132 patients (131 analysed). Primary endpoint: stimulated salivary flow at 12 months.",
        C("37261806"),
        "Median follow-up 26.4 months. Salivary flow 630 vs 584 mg/min, p=0.64: no difference. Parotid excretion on scintigraphy 48% vs 41%, p=0.02.",
        "2-year OS 76.9% in both arms; no other secondary endpoint differed.",
        "Conclusion: systematic weekly replanning in unselected patients did not reduce xerostomia.",
    ], read=[R("37261806")], tags=[RCT, P3, ABS]),
    E("DARTBOARD (UT Southwestern)", "daily online adaptation with 1 mm PTV margin (2 mm craniocaudal) vs daily image guidance with 5 mm", [
        "Randomised phase II; 50 patients (24 vs 26), 2022-2023; involved-node RT in both arms. Primary endpoint: Xerostomia Questionnaire at 1 year.",
        C("40833933"),
        "Score 22.8 (adaptive) vs 32.8, adjusted difference 10.0 (95% CI -4.7 to 24.7), p=0.58; the adaptive arm also had less xerostomia at baseline. No patient-reported outcome differed.",
        "Acute dermatitis grade 2: 8% vs 31% (p=0.01 across grades). Lower dose to the ipsilateral parotid and both submandibular glands.",
        "Median follow-up 29.2 months. 2-year locoregional recurrence 8% vs 15%; no marginal recurrence.",
    ], read=[R("40833933"), F("PMC13338754")], tags=[RP2]),
    E("Maheshwari 2020 (India)", "one replan after week 3 vs none, IMRT 70 Gy with weekly chemotherapy", [
        "Randomised; 60 patients.",
        C("32719274"),
        "Complete response 96.7% vs 90% at 6 months. Xerostomia at 6 months lower with replanning (p=0.01); other toxicity similar.",
    ], read=[R("32719274")], tags=[RCT, ABS]),
    E("MARTHA (Zurich)", "weekly MRI-guided adaptation (MRIdian), 3 mm PTV margin", [
        "Single-arm phase II; 49 recruited, 44 analysed; median 70 Gy/35.",
        "Looman EL, et al. ESTRO 2026, abstract 1770 (" + a(EST26 + "587/", "abstract book") + ").",
        "Grade 2 or worse xerostomia at 12 months 14%, against 38% in earlier IMRT reports. Stimulated salivary flow at 1 year 65% of baseline.",
    ], read=[("ESTRO 2026 abstract book, page 587", EST26 + "587/")], tags=[SA2, CONG]),
    E("Lindegaard 2023 (15 studies)", "prospective adaptive strategies", [
        C("37560990"),
        "Median 20 patients per study, 1-2 replans. Mean parotid dose lower by 0.4-7.1 Gy, maximum cord dose by 0.5-4.6 Gy. Effect on toxicity and control uncertain.",
    ], read=[R("37560990")], tags=["Systematic review"]),
    E("Lund (Enocson 2025)", "daily adaptation with 5 mm or 2 mm PTV margin", [
        "Planning study; 31 patients, 902 fractions.",
        C("39897022"),
        "Without adaptation, CTV D98% stayed above 95% in 890 of 902 fractions with a 5 mm and 825 with a 2 mm margin. With a 2 mm margin adaptation saved 4.1 Gy to the parotid and 3.8 Gy to the larynx.",
        "Conclusion: adaptation is likely to help patients only if the PTV margin is reduced as well.",
    ], read=[R("39897022")], tags=[PLN]),
], intro="Neither the phase III trial of weekly offline replanning nor the randomised phase II trial of daily online adaptation reached its xerostomia endpoint. Adaptation combined with dose painting is under Dose regimens (ARTFORCE, C-ART-2). "
         "Salivary results in detail: " + wiki("Toxicity/Parotid", "Parotid") + ".")

# ------------------------------------------------------------------ RT_Technique: treatment technique
IMRT = S("after:Treatment_technique", "IMRT vs conventional or 3D-conformal radiotherapy", [
    E("Gupta 2018 (7 randomised trials)", "IMRT vs 2D/3D-RT", [
        "Meta-analysis; 1155 patients. Primary endpoint: xerostomia.",
        C("29979726"),
        "Grade 2 or worse xerostomia: acute RR 0.64 (95% CI 0.49-0.84), late RR 0.44 (0.34-0.57).",
        "Locoregional relapse HR 0.76 (0.57-1.01), p=0.06; death HR 0.70 (0.57-0.88), p=0.002. The control and survival gain was confined to nasopharyngeal cancer; none was seen in laryngo-pharyngeal cancer.",
    ], read=[R("29979726")], tags=[META]),
    E("Marta 2014 (5 randomised trials)", "IMRT vs 2D/3D-RT", [
        "Meta-analysis; 871 patients, 82% nasopharynx.",
        C("24332675"),
        "Grade 2-4 xerostomia HR 0.76 (95% CI 0.66-0.87), p&lt;0.0001. Locoregional control and OS similar.",
    ], read=[R("24332675")], tags=[META]),
    E("De Felice 2020 (3 randomised trials)", "IMRT vs 3D-CRT, without nasopharynx-only trials", [
        "Meta-analysis; 213 patients.",
        C("32111762"),
        "Late grade 2 or worse xerostomia RR 0.45 (95% CI 0.31-0.65) at 1 year and 0.26 (0.15-0.46) at 2 years. OS OR 0.70 (0.39-1.24); locoregional control OR 1.50 (0.75-2.98).",
    ], read=[R("32111762")], tags=[META]),
    E("PARSPORT (UK)", "parotid-sparing IMRT vs conventional RT, oropharynx and hypopharynx", [
        "Randomised phase III, six centres, 2003-2007; 94 patients, 60 or 65 Gy in 30 fractions. Primary endpoint: grade 2 or worse xerostomia at 12 months (LENT SOMA).",
        C("21236730"),
        "Median follow-up 44.0 months. Xerostomia 38% (IMRT) vs 74% at 12 months, p=0.0027; 29% vs 83% at 24 months, p&lt;0.0001.",
        "Acute fatigue grade 2 or worse 74% (IMRT) vs 41%, p=0.0015. Locoregional control and OS not different at 24 months.",
    ], read=[R("21236730")], tags=[RCT, P3, ABS]),
    E("Tata Memorial (Gupta), 10-year results (India)", "IMRT 66 Gy/30 vs 3D-CRT 70 Gy/35, T1-3 N0-2b oropharynx, larynx, hypopharynx", [
        "Randomised, 2005-2008; 60 patients (32 vs 28). Primary endpoint: grade 2 or worse acute salivary toxicity.",
        "First report: 59% vs 89%, p=0.009. " + C("22853852"),
        "10-year report: " + C("32938468"),
        "Median follow-up 140 months. 10-year locoregional control 68.7% (IMRT) vs 79.2%, p=0.39; PFS 48.6% vs 41.3%, p=0.59; OS 55.0% vs 44.9%, p=0.49.",
        "Less grade 2 or worse late xerostomia and subcutaneous fibrosis with IMRT at all time points. Quality of life better in several domains, worse in none: " + L("23562564", "Rathod 2013") + ".",
    ], read=[R("32938468", "PubMed abstract (2020)"), R("22853852", "PubMed abstract (2012)"), R("23562564", "PubMed abstract (quality of life)")], tags=[RCT]),
    E("Tata Memorial (Ghosh-Laskar 2016, India)", "IMRT vs 3D-CRT, T1-3 N0-2b", [
        "Randomised, 2005-2007; 59 patients (NCT00652613). A second, identical trial run at the same time as the one above.",
        C("26561342"),
        "Grade 2 or worse xerostomia at 8 weeks 24% vs 53%, p=0.024; long-term weight loss 21% vs 50%, p=0.038. Disease outcomes similar at a median of 70 months.",
        "Both trials together (122 patients): more subclinical hypothyroidism with IMRT at 2.2 Gy per fraction, 51.1% vs 27.3%, p=0.021. " + C("23996654"),
    ], read=[R("26561342"), R("23996654")], tags=[RCT, ABS]),
    E("Nasopharynx trials", "IMRT vs 2D-RT, in one line each", [
        "Peng 2012 (n=616): 5-year local control 90.5% vs 84.7%; OS 79.6% vs 67.1%, p=0.001 (" + L("22995588", "PubMed") + ").",
        "Kam 2007 (n=60): severe xerostomia at 1 year 39.3% vs 82.1%, p=0.001 (" + L("17971582", "PubMed") + "). Pow 2006 (n=51): better salivary flow and quality of life (" + L("17145528", "PubMed") + ").",
        "Details: " + wiki("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage") + ", " + wiki("Head_&_Neck/Nasopharynx/Early_Stage", "early stage") + " and " + wiki("Toxicity/Parotid", "Parotid") + ".",
    ], read=[R("22995588"), R("17971582"), R("17145528")], tags=[RCT]),
    E("COSTAR (UK)", "cochlear-sparing IMRT vs 3D-CRT, parotid cancer", [
        "Randomised phase III; 110 patients. Cochlear dose 35.7 vs 56.2 Gy, but hearing loss of 10 dB or more at 12 months 36% vs 39%, p=0.81. " + C("30286418"),
    ], read=[R("30286418")], tags=[RCT, P3]),
], intro="GORTEC 2004-01 (75 Gy IMRT vs 70 Gy 3D-RT) is under Dose regimens.")

DOIMRT = S("after:Treatment_technique", "Dysphagia-optimised (swallowing-sparing) IMRT", [
    E("DARS (UK, Ireland)", "dysphagia-optimised IMRT vs standard IMRT, oropharynx or hypopharynx", [
        "Randomised 1:1, phase III, 22 centres, June 2016 to April 2018; patients and speech therapists masked; 112 patients (56 vs 56), T1-4 N0-3, no swallowing problem before treatment.",
        "65 Gy to tumour and nodes and 54 Gy to areas at risk, in 30 fractions. Experimental arm: mean dose limit 50 Gy to the part of the superior and middle (oropharynx) or inferior (hypopharynx) constrictor outside the high-dose volume. Primary endpoint: MDADI composite score at 12 months.",
        C("37423227") + " An erratum was published (Lancet Oncol 2023;24(8):e328).",
        "Median follow-up 39.5 months. MDADI at 12 months 77.7 vs 70.6: difference 7.2 (95% CI 0.4-13.9), p=0.037.",
        "At 24 months 79.6 vs 73.0: difference 6.6, p=0.070; adjusted difference 11.1 (4.5-17.6), p=0.0010.",
        "Mean constrictor dose: superior and middle 49.7 vs 57.2 Gy; inferior 28.4 vs 49.8 Gy (both p&lt;0.0001). Normalcy of diet score 90 or more at 12 months: 62% vs 45%. Feeding tube use not different at 12 months.",
        "Late grade 3-4: dysphagia 5% vs 15%, dry mouth 5% vs 15%, hearing 16% vs 13%.",
        "Four local and no regional recurrences (two local per arm); time to recurrence HR 0.94 (0.24-3.78); OS 91.1% vs 89.3%, HR 0.79 (0.24-2.59). Not powered for tumour control; most tumours were HPV-related.",
        "Conclusion: better patient-reported swallowing; the authors propose it as a new standard for pharyngeal cancer.",
    ], read=[R("37423227"), ("full text (University of Southampton repository)", "https://eprints.soton.ac.uk/488245/1/1-s2.0-S1470204523002656-main.pdf")], tags=[RCT, P3]),
    E("Ashour 2022 (Egypt)", "swallowing-sparing vs parotid-sparing IMRT, whole-neck RT", [
        "Randomised; 146 patients completed RT; 70/60/54 Gy in 33 fractions, or 60/54 Gy in 30 after surgery.",
        C("35000532"),
        "Less physician-rated and instrumentally assessed dysphagia up to 1 year; no difference in acute dysphagia (p=0.262), OS (p=0.811) or DFS (p=0.876). The abstract gives no rates.",
    ], read=[R("35000532")], tags=[RCT, ABS]),
    E("Batham 2023 (India)", "dysphagia-optimised vs standard IMRT with chemotherapy", [
        "Randomised; 50 patients.",
        C("38019227"),
        "Larger improvement from baseline to 12 months in MDADI, University of Washington quality of life and 100 mL water swallow test.",
    ], read=[R("38019227")], tags=[RCT, ABS]),
    E("Groningen (Christianen 2016)", "swallowing-sparing IMRT, model-based validation", [
        "Prospective; 186 patients.",
        C("26700602"),
        "Predicted grade 2-4 dysphagia at 6 months 22.6% with the sparing plan vs 27.5% with the standard plan; observed 22.6%.",
    ], read=[R("26700602")], tags=[PRO]),
    E("AIRO (Italy, Ursino 2025)", "swallowing-sparing IMRT with endoscopy and videofluoroscopy", [
        "Prospective multicentre cohort; 75 patients.",
        C("39581350"),
        "Pharyngeal residue scores rose slightly at 6 months and then stabilised; no correlation between patient-reported and instrumental measures.",
    ], read=[R("39581350")], tags=[PRO]),
], intro="All three randomised trials favour sparing the constrictors. Dose limits and swallowing toxicity: " + wiki("Toxicity/Dysphagia", "Dysphagia") + ".")

PROTON = HTML("after:Treatment_technique",
    "<h4>Protons vs IMRT</h4><p>Two phase III trials in oropharyngeal cancer (USA, " + L("41391462", "Frank 2026") + "; UK, " + L("41875914", "TORPEdO 2026") + ") "
    "and a randomised phase II trial in postoperative unilateral RT (" + L("42690689", "Dee 2026") + ") reported in 2026. Results: " + wiki("Head_&_Neck/Protons", "Protons") + ".</p>")

SBRT = S("after:Treatment_technique", "Stereotactic boost", [
    E("Kim 2022 (9 studies)", "planned SBRT boost after conventional RT", [
        "Systematic review; 454 patients.",
        C("34927313"),
        "3-year local control 92% and OS 80% (medians); seven treatment-related deaths (1.5%). The authors limit its use to trials.",
    ], read=[R("34927313")], tags=["Systematic review"]),
    E("Northwell (Vempati 2020)", "radiosurgery boost 8-10 Gy after 60-66 Gy with cisplatin, oropharynx", [
        "Phase I; 34 patients.",
        C("33308265"),
        "Four patients had tumour necrosis with grade 3 dysphagia, three of them grade 4 haemorrhage. Local control 85.3% at a median of 4.2 years.",
    ], read=[R("33308265")], tags=["Phase I"]),
    E("International Delphi consensus 2027", "17 experts", [
        C("42176868"),
        "Consensus for SBRT as reirradiation of small isolated recurrences, with 2-3 mm PTV margins and daily volumetric imaging, no CTV expansion and no elective nodes. No consensus on SBRT as a boost in first-course treatment.",
    ], read=[R("42176868")], tags=["Expert consensus"]),
], intro="No randomised trial of a stereotactic boost in squamous cell cancer was found.")

QA = S("after:Treatment_technique", "Radiotherapy quality, centre experience and treatment breaks", [
    E("TROG 02.02 HeadSTART (Peters 2010)", "protocol compliance and outcome", [
        "Central review of RT plans in a phase III chemoradiotherapy trial.",
        C("20479390"),
        "25.4% of plans were not compliant; 12% had deficiencies with a predicted major effect on tumour control (29.8% in centres with fewer than 5 patients vs 5.4% with 20 or more, p&lt;0.001).",
        "Major deficiency (n=87) vs compliant from the start (n=502), at least 60 Gy given: 2-year OS 50% vs 70% (HR 1.99); freedom from locoregional failure 54% vs 78% (HR 2.37); both p&lt;0.001.",
    ], read=[R("20479390")], tags=["Trial analysis"]),
    E("RTOG 0129 (Wuthrick 2015)", "centres with low vs high trial accrual", [
        "471 patients.",
        C("25488965"),
        "5-year OS 51.0% vs 69.1%, p=0.002; adjusted HR 1.91 (95% CI 1.37-2.65), and 1.72 (1.23-2.40) after adjustment for RT compliance. Protocol deviations 18% vs 6%.",
    ], read=[R("25488965")], tags=["Trial analysis"]),
    E("RTOG 0129, 0522 and NRG/RTOG 1016 (Gharzai 2026)", "treatment interruption", [
        "Secondary analysis; 1549 patients, 28.3% with an interruption.",
        C("41343184"),
        "Each 7 days of interruption: locoregional failure HR 1.45 (95% CI 1.12-1.89), death HR 1.41 (1.07-1.86).",
        "Predicted 3-year locoregional failure per 7 days: +4.1% in p16-positive oropharynx, +9.1% in other locally advanced disease.",
    ], read=[R("41343184")], tags=["Trial analysis"]),
    E("National Cancer Database (Xiang 2021)", "prolongation of definitive RT", [
        "36,367 patients, 2004-2015.",
        C("33383061"),
        "Hazard of death +2% per day. 4-year OS lower by 4% with 4-8 days and by 12% with more than 8 days; 1-3 days not significantly adverse. Long prolongation 55% less likely in the busiest quarter of centres.",
    ], read=[R("33383061")], tags=[REG]),
    E("EORTC-1219/DAHANCA-29", "prospective individual case review", [
        "194 patients, 19 centres.",
        C("40987385"),
        "Acceptable delineation 69% at first submission and 93% after review; prospective review 90% vs retrospective 73%.",
    ], read=[R("40987385")], tags=["Trial analysis"]),
    E("DAHANCA 19", "plan quality in 608 patients", [
        C("40825443"),
        "Major deviations in 2.5%, 12 of 15 in the experimental arm; no effect on locoregional or disease-specific outcome. These patients had worse overall survival, not attributed to RT.",
    ], read=[R("40825443")], tags=["Trial analysis"]),
    E("Dutch benchmarking (Verbakel 2019)", "one oropharynx case planned in all 15 centres, before and after feedback", [
        C("31306734"),
        "Mean dose before and after: contralateral parotid 22 to 18 Gy, contralateral submandibular gland 35 to 28 Gy, swallowing structures 37 to 29 Gy; the gain lasted 3 years.",
    ], read=[R("31306734")], tags=[PRO]),
], intro="Time to start of treatment: " + wiki("Treatment_time", "Time to treatment") + ".")

TIME = S("after:Treatment_technique", "Time of day", [
    E("Abusamak 2025 (22 studies; 9 on radiotherapy)", "morning vs evening RT", [
        "Meta-analysis of prospective and retrospective studies.",
        C("39508699") + " An erratum was published in 2025.",
        "Severe (grade 3 or worse) oral mucositis RR 0.69 (95% CI 0.53-0.90) with timed (morning) RT; efficacy maintained.",
    ], read=[R("39508699")], tags=[META]),
    E("Goyal 2009 (India)", "morning (08:00-11:00) vs evening (15:00-18:00)", [
        "Randomised; 212 patients.",
        C("19412843"),
        "Grade 3-4 mucositis 26% vs 38%, p=0.08.",
    ], read=[R("19412843")], tags=[RCT, ABS]),
    E("Bern (Elicin, Brolese 2021)", "time of day and season", [
        "Retrospective; 655 and 617 patients.",
        C("33848563") + " " + C("33667582"),
        "Time of day did not affect tumour control, survival or (in multivariable analysis) toxicity.",
    ], read=[R("33848563"), R("33667582")], tags=[RETRO]),
], intro="Both randomised trials (NCIC HN3 in the original text, and Goyal 2009) missed significance for severe mucositis in all patients.")

TECHG = HTML("after:Treatment_technique",
    "<h4>Technique guidelines and reports to consult</h4><ul>"
    "<li>DAHANCA radiotherapy guidelines 2025: " + a(DAH, "English PDF") + "; summary paper " + L("40617442", "Radiother Oncol 2025") + ".</li>"
    "<li>ICRU Report 83 (IMRT): summary " + L("22234506", "Strahlenther Onkol 2012") + ". ICRU Report 91 (small-field stereotactic treatment): " + L("30649567", "DEGRO/DGMP statement 2019") + ".</li>"
    "<li>GEC-ESTRO brachytherapy recommendations: " + L("19329209", "Radiother Oncol 2009") + "; see " + wiki("Head_&_Neck/Brachytherapy", "Brachytherapy") + ".</li>"
    "<li>American Radium Society appropriate use criteria, ipsilateral RT for tonsil cancer (2021; updates the 2012 ACR criteria): " + L("33068064", "Head Neck 2021") + ".</li>"
    "<li>ASTRO guidelines (title and link only): oropharyngeal cancer " + L("28428019", "2017") + "; HPV-positive oropharyngeal cancer " + L("39078350", "2024") + ".</li>"
    "<li>NCCN Guidelines, Head and Neck Cancers: " + a("https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1437", "nccn.org") + " (registration needed; the newest version found in PubMed is " + L("39938471", "Version 2.2025") + ").</li></ul>")
# ------------------------------------------------------------------ Anatomy page
def TB(caption, head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="wikitable"><caption>{caption}</caption>{h}{b}</table>'


ATLAS = HTML("top", "<h4>Current contouring guidelines and atlases (December 2026)</h4>" + TB(
    "International consensus guidelines unless stated", ["Structure", "Guideline", "What it gives"], [
    ["Neck node levels", L("24183870", "Gregoire 2014"), "10 node groups with boundaries; adds lower neck, scalp and face nodes, and the node-positive and postoperative neck. Still the reference outside the nasopharynx"],
    ["Which levels to treat", L("31005201", "Biau 2019"), "High- and low-risk levels by site and N stage (UICC 8th edition): oral cavity, oropharynx, hypopharynx, larynx, nasopharynx, sinonasal, unknown primary"],
    ["Primary tumour CTV", L("29180076", "Gregoire 2018"), "Larynx, hypopharynx, oropharynx, oral cavity, by T stage; two CTVs (CTV-P1, CTV-P2)"],
    ["Postoperative oral cavity", L("40925473", "Evans 2025 (ESTRO)"), "Tumour and nodal CTV around a reconstructed preoperative GTV"],
    ["Postoperative parotid and submandibular", L("41317999", "Biau 2026"), "Primary and low-risk nodal CTV, nerve pathways; see " + wiki("Head_&_Neck/Salivary_gland", "Salivary gland")],
    ["Postoperative sinonasal", L("39986542", "Carsuzaa 2025 (European Delphi)"), "Atlas of sinonasal substructures; see " + wiki("Head_&_Neck/Sinonasal", "Sinonasal")],
    ["Nasopharynx", L("40907526", "primary") + " and " + L("40907527", "neck") + " (Lancet Oncol 2025); " + L("40419028", "Lin 2025 (2024 version)"), "Replace the " + L("29153464", "2018 guideline") + "; see " + wiki("Head_&_Neck/Nasopharynx", "Nasopharynx")],
    ["Flaps", L("32890610", "Le Guevelou 2020 (atlas)") + "; " + L("33984351", "GORTEC/HNCIG 2021") + "; " + L("42296774", "mandibular bone flaps 2026"), "Outlining of flap, pedicle, osteotomies and hardware"],
    ["Perineural spread", L("30206021", "trigeminal nerve, Biau 2019 (GORTEC)") + "; " + L("30224202", "major salivary glands, Armstrong 2018"), "CT/MRI atlases of the nerve pathways"],
    ["Organs at risk", L("26277855", "Brouwer 2015"), "25 organs at risk, axial atlas"],
    ["Swallowing structures", L("21664711", "Christianen 2011") + "; " + L("30551889", "functional swallowing units, Gawryszuk 2019"), "CT-based borders; CT and MRI atlas (institutional guidelines)"],
    ["Brain, optic pathway, cochlea", L("34015385", "EPTN atlas 2021") , "25 neuro-oncology organs at risk on CT and MRI"],
    ["Lower cranial nerves (IX-XII)", L("23623404", "Mourad 2013"), "CT atlas, single centre"],
    ]) + '<p class="src">Read at: the PubMed abstracts linked in the table.</p>')

LEVELS = S("after:Lymph_Node_Surgical_Anatomy", "Changes to level boundaries since the original page", [
    E("Neck levels for RT planning", "2013 update (published 2014) of the 2003 consensus", [
        C("24183870"),
        "Ten node groups, some divided into levels, aligned with the surgical nomenclature and the TNM atlas.",
    ], read=[R("24183870")], tags=["Consensus guideline", ABS]),
    E("Nasopharyngeal cancer, neck volumes (2025)", "CSTRO, CACA, CSCO, HNCIG, ESTRO, ASTRO guideline", [
        "Includes changes to the anatomical boundaries of the lymphatic areas; for this tumour only.",
        C("40907527"),
        "Effect of the new level IVa anterior border (posterior edge of the infrahyoid muscles instead of the anterior edge of the sternocleidomastoid) in 30 patients: thyroid mean dose 44.8 vs 48.5 Gy, larynx 21.7 vs 25.9 Gy (p&lt;0.001). " + C("42824063"),
    ], read=[R("40907527"), R("42824063")], tags=["Consensus guideline", PLN]),
    E("Supraclavicular nodes and N3 in nasopharyngeal cancer", "TNM 8th and 9th versions", [
        "The original text calls any node in Ho's triangle N3. The 8th edition replaced the supraclavicular fossa by extension below the caudal border of the cricoid cartilage: " + C("26588425"),
        "The 9th version adds advanced radiological extranodal extension (muscle, skin, neurovascular bundle) to N3: " + C("39388190"),
    ], read=[R("26588425"), R("39388190")], tags=["Staging"]),
])

CTVP = G("after:Primary_targets", "Primary tumour CTV: international 2018, RCR 2022, DAHANCA 2025, GORTEC 2025", [
    ("High-dose CTV:", "GTV + 5 mm (\"5+5\" method)" + refs(g("Gregoire 2018", "29180076"), g("Hansen 2018", "28987748"), g("Zukauskaite 2018", "29248171")), "RCR: very strongly supported; DAHANCA: no grade"),
    ("Lower-dose CTV:", "GTV + 10 mm, edited for air, uninvolved bone and natural barriers", "RCR: very strongly supported; DAHANCA: no grade"),
    ("Hypopharynx:", "15 mm craniocaudally for the lower-dose CTV (RCR: posterior pharyngeal wall)" , "RCR: very strongly supported"),
    ("Uncertain GTV:", "consider 10-15 mm from the GTV", "RCR: unanimous support"),
    ("GORTEC 2025:", "a \"geo-anatomical\" lower-dose CTV: 10 mm in all directions (hypopharynx 15 mm craniocaudally), then adapted to barriers, spread routes and organs at risk. When GORTEC experts rated the 2018 lower-dose CTV proposals, agreement was only 41.5-69%, except for T1 (89%)" + refs(g("Lapeyre 2025", "40502853")), "Retained by 97.5% of 40 readers"),
], "Sources: " + L("29180076", "Gregoire 2018") + "; " + a(RCRC, "RCR head and neck consensus statements, February 2022 (PDF)") + "; " + a(DAH, "DAHANCA 2025 (PDF)") + "; " + a(PMC + "PMC12152911/", "GORTEC survey (PMC)") + ".")

MARG = S("after:Primary_targets", "Evidence for the GTV-CTV margin", [
    E("DAHANCA (Zukauskaite 2024)", "before vs after a fixed 5 mm GTV-CTV1 margin", [
        "1948 patients, pharynx and larynx, three centres, 2010-2012 vs 2013-2015.",
        C("38636711"),
        "Median margin 0.9 vs 0.47 cm. 3-year local control 0.84 vs 0.87, p=0.06. 69.9% of 146 analysable local recurrences lay inside CTV1.",
    ], read=[R("38636711")], tags=[RETRO, "National cohort"]),
    E("DAHANCA (Zukauskaite 2018)", "three centres with median margins of 0, 3.7 and 9.7 mm", [
        "1576 patients, 272 local failures, median follow-up 41 months.",
        C("29248171"),
        "51% of local recurrences inside the GTV. Margin size affected neither the position of recurrences nor, in multivariable analysis, local control (p=0.4).",
    ], read=[R("29248171")], tags=[RETRO]),
    E("NKI Amsterdam (Al-Mamgani 2021)", "GTV-CTV margin 6 mm vs 10 mm, PTV margin 3 mm in both", [
        "Consecutive cohorts of 155 patients each.",
        C("34311003"),
        "Acute grade 3 toxicity 48% vs 67% (p&lt;0.01); feeding tube at 6 months 6% vs 15% (p=0.01); late grade 2 xerostomia 32% vs 50% (p&lt;0.01).",
        "2-year locoregional control 78.7% vs 73.1% (not significant).",
        "Total GTV-PTV margin 9 mm vs 15 mm in the same programme: late grade 2 or worse dysphagia 15.4% vs 26.7%, p=0.04. " + C("35065998"),
    ], read=[R("34311003"), R("35065998")], tags=[RETRO]),
    E("DAHANCA (Stougaard 2025)", "GTV-CTV1 margin and dysphagia", [
        "1685 patients.",
        C("40965329"),
        "Margin size itself was not associated with dysphagia; dose to the lower constrictor (OR 1.30 per 5 Gy) and oral cavity (OR 1.32 per 5 Gy) was.",
    ], read=[R("40965329")], tags=[RETRO]),
    E("Smaller series without or with little CTV expansion", "p16-positive or HPV-related oropharynx", [
        C("36840723") + " 60 patients with protons, a third without expansion; one local failure at a median of 17 months.",
        C("35138006") + " 90 tonsil cancers, 5 mm: 5-year local control 92.8%.",
    ], read=[R("36840723"), R("35138006")], tags=[RETRO]),
    E("Copenhagen (Terzidis 2023)", "PET/MRI GTV vs pathology", [
        "13 analysable resected tumours.",
        C("36690303"),
        "The GTV drawn with all images and clinical findings covered the whole tumour in 1 of 13 patients; with 5 mm added, in 11 of 13. Mean mismatch 31.9% (PET), 54.5% (MRI), 27.9% (combined).",
    ], read=[R("36690303")], tags=["Pathology correlation"]),
    E("Utrecht (Ligtenberg 2017)", "margin needed per imaging method, T3-4 larynx and hypopharynx", [
        "25 laryngectomy specimens.",
        C("28259450"),
        "4.3 mm on CT, 6.1 mm on MRI, 5.2 mm on PET; CTV 45-52% smaller than with 10 mm on CT.",
    ], read=[R("28259450")], tags=["Pathology correlation"]),
    E("Fleury 2014 (France)", "microscopic extension beyond the visible tumour", [
        "21 surgical specimens.",
        C("24981411"),
        "Mean 2.9 mm, median 1.0 mm (0-15); 90th percentile 5 mm, 95th percentile 11 mm.",
    ], read=[R("24981411")], tags=["Pathology"]),
], intro="No randomised trial has compared GTV-CTV margins.")

PET = S("after:Lymph_node_target_volumes", "FDG-PET/CT for nodal volumes", [
    E("Nijmegen/Amsterdam (van den Bosch 2020)", "nodal volumes from FDG-PET/CT vs CT", [
        "633 patients with definitive (chemo)radiotherapy, 46% with PET/CT-based nodal volumes; median follow-up 31 months.",
        C("31439447"),
        "With PET/CT: recurrence in the elective neck HR 0.33 (p=0.026), regional failure HR 0.62 (p=0.027), death HR 0.71 (p=0.033).",
    ], read=[R("31439447")], tags=[RETRO]),
])

NODESEL = G("after:Lymph_node_target_volumes", "Nodal CTV: RCR 2022 consensus and DAHANCA 2025", [
    ("Involved node:", "GTV-N + 5 mm for the high-dose CTV", "RCR: very strongly supported"),
    ("Obvious extranodal extension:", "10 mm around the node; consider up to 20 mm along an invaded muscle"
     + refs(g("Apisarnthanarax 2006", "16243444"), g("Ghadjar 2010", "19647955")), "RCR: very strongly supported"),
    ("Rest of the involved level:", "in a lower-dose CTV, at least 10 mm above and below the node", "RCR: very strongly supported"),
    ("One side only:", "offer for lateralised T1-2 tonsil cancer with N0 or one ipsilateral node"
     + refs(g("Razavian 2023", "36753275"), g("Huang 2017", "28258895")), "RCR: very strongly supported"),
    ("One side only, more nodes:", "consider with more ipsilateral nodes unless the burden is significant (e.g. three or more nodes, over 3 cm, outside levels II-III), after discussing the risk of contralateral failure", "RCR: very strongly supported"),
    ("Lateralised means:", "more than 10 mm from the midline, no base of tongue or posterior wall involvement, less than 10 mm onto the soft palate", "RCR definition"),
    ("Contralateral high level II:", "consider leaving it out of an uninvolved contralateral neck (not in nasopharyngeal cancer); start where the posterior belly of the digastric crosses the jugular vein"
     + refs(g("Eisbruch 2004", "15093896")), "RCR: unanimous support"),
    ("Contralateral retropharyngeal nodes:", "omit in oropharyngeal cancer if the contralateral neck and ipsilateral retropharyngeal nodes are clear and the soft palate and posterior wall are not involved"
     + refs(g("Iyizoba-Ebozue 2020", "31431388")), "RCR: unanimous support"),
    ("Postoperative contralateral neck, oral tongue:", "offer with T3-4, tumour within 10 mm of the midline, two or more ipsilateral nodes or extranodal extension; consider with one node", "RCR: strongly supported"),
    ("DAHANCA:", "both sides for midline tumours, ipsilateral only for lateral tumours; level V only if the nasopharynx or level V itself is involved; retropharyngeal nodes for nasopharyngeal or posterior oropharyngeal wall involvement; level Ib mainly for oral cavity involvement"
     + refs(g("Kjems 2016", "26972650"), g("Gutiontov 2016", "27311399")), "no grade"),
], "Sources: " + a(RCRC, "RCR consensus statements, February 2022 (PDF)") + "; " + a(DAH, "DAHANCA radiotherapy guidelines 2025 (PDF)")
    + ". The linked papers are the main studies on each point, not the documents' own lists. International level selection by site: " + L("31005201", "Biau 2019") + ".")

SITES = S("after:Specific_sites", "Retropharyngeal and retrostyloid (VIIa, VIIb) nodes", [
    E("Ali 2026 (14 studies)", "retropharyngeal nodes in oropharyngeal cancer", [
        "Meta-analysis; 8887 patients.",
        C("42531843"),
        "Pooled prevalence 11-16% (95% CI; the abstract omits the point estimate and says about one in eight). HPV-negative 21% vs HPV-positive 11%; T1 2% to T4 18%; node-positive 16% vs node-negative 1%; tonsil 14% vs base of tongue 8%.",
    ], read=[R("42531843")], tags=[META, ABS]),
    E("Leeds (Iyizoba-Ebozue 2020)", "402 oropharyngeal cancers, PET-CT plus MRI or CT", [
        C("31431388"),
        "Abnormal retropharyngeal nodes 10%; linked to posterior wall or soft palate primaries (OR 10.13) and contralateral neck nodes (OR 2.26). Contralateral only 0.7%. In 12.5% of cases the node lay above the hard palate or C1.",
    ], read=[R("31431388")], tags=[RETRO]),
    E("Kumamoto (Toya 2022, 2023)", "retrostyloid (level VIIb) nodes", [
        "Oropharynx (137 patients): 13%, all ipsilateral; none with a negative neck or a single ipsilateral node. Main risk factor: node of 15 mm or more at the top of ipsilateral level II (p&lt;0.001). " + C("35098812"),
        "Hypopharynx (155 patients): retrostyloid 1%, retropharyngeal 13% (32% with posterior wall tumours). " + C("37568173"),
    ], read=[R("35098812"), R("37568173")], tags=[RETRO]),
])

FAIL = S("after:Clinical_Evidence_for_Contouring", "Patterns of failure and observer variation in the IMRT era", [
    E("Copenhagen (Kjems 2016)", "recurrence sites with restricted elective volumes", [
        "942 patients, 2005-2012. Retropharyngeal nodes treated only with posterior wall involvement, level Ib only with oral cavity involvement.",
        C("26972650"),
        "In 700 patients with plans available: 2 retropharyngeal and 7 level Ib recurrences; 1.1% recurred in a level left out of the plan.",
    ], read=[R("26972650")], tags=[RETRO]),
    E("Global expert exercise (Selek 2026)", "32 experts, identical GTV, two cases", [
        C("43039069"),
        "Dice similarity for the high-dose CTV 0.72 (oropharynx) and 0.73 (nasopharynx), 0.66-0.67 for the second CTV and 0.45 for the elective nasopharyngeal volume.",
    ], read=[R("43039069")], tags=["Delineation study"]),
    E("Belgium (van der Veen 2019, Bollen 2023)", "five cases contoured nationally before and after the 2018 guideline", [
        "Before: Dice 0.51-0.79 for the primary CTV; best agreement in levels II-IV, worst in Ib, V, VI, VIIa and VIIb. " + C("31048235"),
        "After: 88% of centres used the guideline, Dice 0.80-0.92 against the reference, and a smaller 70 Gy volume. " + C("37739317"),
    ], read=[R("31048235"), R("37739317")], tags=["Delineation study"]),
    E("Peer review of contours", "two prospective audits", [
        "Ohio State: changes requested in 10.3% of 360 contour sets, more often for less experienced physicians. " + C("38237893"),
        "UK: joint review with a radiologist changed 52% of 73 cases, 30 with a major change. " + C("34918547"),
    ], read=[R("38237893"), R("34918547")], tags=[PRO]),
    E("COMPORT concept (Bern, Riggenbach 2024)", "postoperative RT only to the compartment at risk, oral cavity", [
        "103 patients vs 98 historical controls.",
        C("38590644"),
        "3-year locoregional control 77% vs 78%, p=0.93. A phase II trial (COMPORT, NCT07058805) is under way.",
    ], read=[R("38590644")], tags=[RETRO]),
])

OPX = S("after:Oropharynx", "Nodal levels in oropharyngeal cancer: newer data", [
    E("Bauwens 2021", "p16-positive vs p16-negative", [
        "263 patients with neck dissection.",
        C("33545255"),
        "Pathologically positive neck 91.2% vs 61.9%, but no difference in ipsilateral level distribution. The authors see no reason for different neck volumes by p16 status.",
    ], read=[R("33545255")], tags=[RETRO]),
    E("Level V", "omission from the elective volume", [
        "408 patients, stage III-IV, median 63.6 months: no level V failure with or without its inclusion. " + C("27311399"),
        "112 patients, N0-2b: no level V failure. " + C("25445257"),
    ], read=[R("27311399"), R("25445257")], tags=[RETRO]),
    E("Level IB and the submandibular gland", "risk and sparing", [
        "Surgical series, 153 patients: involved in 18% of dissected necks; 2% if over 60 years with N0-2a, 57% if 60 or younger with T3-4 N2b-3. " + C("25215891"),
        "Imaging-negative ipsilateral level IB: 4.3% positive at surgery. " + C("28356201"),
        "HPV-related T1-2 N+, level IB spared in 79 of 172 instances: no level IB failure at a median of 59.3 months; late grade 2 or worse xerostomia 0% with bilateral sparing vs 53% without. " + C("30732961"),
        "Contralateral submandibular gland spared (mean 33 Gy) in 71 patients: no failure in contralateral level IB at 27.3 months. " + C("25482748"),
    ], read=[R("25215891"), R("28356201"), R("30732961"), R("25482748")], tags=[RETRO]),
    E("Contralateral neck (Witek 2022)", "where a single contralateral node appears", [
        "55 patients: 49 in level IIA, 4 in III, 1 in IIB, 1 retropharyngeal.",
        C("34761832"),
    ], read=[R("34761832")], tags=[RETRO]),
    E("SAVER (single arm, phase I-II)", "contralateral elective volume limited to levels II-III, p16-positive", [
        "52 patients, 73.1% with protons. No contralateral nodal failure at a median of 19 months; contralateral parotid 14.1 vs 18.5 Gy.",
        "Presented at the 2024 Multidisciplinary Head and Neck Cancers Symposium, abstract 17.",
    ], read=[("ASTRO daily news", "https://www.astro.org/Meetings-and-Education/Micro-Sites/2024/multidisciplinary-head-and-neck-cancers-symposium/Daily-News/Saturday/Abstract-17")], tags=["Phase I-II", CONG]),
])

BP = S("after:Brachial_Plexus", "How reliable is the RTOG brachial plexus atlas?", [
    E("Van de Velde 2014", "five observers, three cadaver CT datasets with anatomical truth", [
        C("24715246"),
        "Poor agreement (mean interobserver kappa 0.29, intraobserver 0.45). The contours contained 38% of the true plexus on average, 12.6-21.5% in the lateral regions.",
    ], read=[R("24715246")], tags=["Validation study"]),
    E("Yi 2012 (UC Davis)", "three observers, five IMRT patients", [
        C("21536393"),
        "Little variation except in the inferolateral part; the authors endorse the atlas. Maximum plexus dose 69.1-76.9 Gy with 70 Gy plans.",
    ], read=[R("21536393")], tags=["Validation study"]),
])

AI = S("after:Contouring_examples", "Teaching atlas and AI-assisted contouring: randomised and multicentre evidence", [
    E("Aarhus (Rasmussen 2027)", "AI-assisted vs manual GTV contouring in clinical practice", [
        "Randomised by patient, single centre, 2023-2025; 85 patients (83 analysed). Primary endpoint: editing needed at a blinded target conference (added path length).",
        C("42967540"),
        "Median difference -0.02 (-0.32 to 0.07) for the primary and 0.06 (-0.01 to 0.14) for nodes, i.e. a trend to more editing of nodal GTVs. No time saved.",
    ], read=[R("42967540")], tags=[RCT, ABS]),
    E("ELAISA (IAEA, Rasmussen 2024)", "AI-assisted vs manual organ-at-risk contouring, with or without teaching", [
        "97 radiation oncologists in low- and middle-income countries randomised; two cases.",
        C("39236283"),
        "AI help improved agreement with experts (Dice +0.10 oral cavity, +0.07 parotid, +0.05 optic nerve) and saved time for several organs.",
    ], read=[R("39236283")], tags=[RCT, ABS]),
    E("Hypopharynx MRI (Hsu 2026, Taiwan)", "AI-assisted vs manual tumour contouring", [
        "Model trained on 530 patients; randomised crossover test with six readers and 51 external cases.",
        C("42162744"),
        "Dice 0.73 to 0.86 in junior and 0.79 to 0.84 in senior readers; 55% less time.",
    ], read=[R("42162744")], tags=["Randomised crossover", ABS]),
    E("MD Anderson (Walker 2014)", "atlas-based autosegmentation vs manual contouring of 16 organs at risk", [
        "Randomised double-blind; 40 cases.",
        C("25216572"),
        "19.7 vs 28.5 min (30.9% less, p&lt;0.01); same agreement after physician correction, but uncorrected contours were not good enough.",
    ], read=[R("25216572")], tags=[RCT, ABS]),
    E("eContour (Gillespie 2017, USA)", "interactive web atlas vs usual resources", [
        "24 residents in 5 institutions randomised; one nasopharyngeal case.",
        C("28262474"),
        "Better agreement with the consensus high-risk CTV (0.63 vs 0.52, p=0.02) and higher knowledge score (89% vs 77%, p=0.03). Site: econtour.org.",
    ], read=[R("28262474")], tags=[RCT, ABS]),
    E("Commercial software in seven institutions (Pang 2025)", "11 node levels and 7 organs at risk", [
        C("40419731"),
        "Time saved 42% and 49% in two phases, but none for levels IA, IB, III, IVA and IVB; less variation between observers.",
    ], read=[R("40419731")], tags=["Multicentre evaluation"]),
    E("Liu 2023 (22 studies)", "deep learning for organs at risk", [
        C("37915046"),
        "Pooled Dice: mandible 0.92, brainstem 0.87, parotid 0.85, spinal cord 0.83, submandibular gland 0.82, optic nerves 0.71-0.74, chiasm 0.62.",
    ], read=[R("37915046")], tags=[META]),
], intro="AI contours of organs at risk save time but need review. The one trial in routine care found no gain for tumour contouring.")

BOXES = [
    (T, CONTOUR_NOTE), (T, ELVOL),
    (T, ELDOSE), (T, ESC), (T, PAINT), (T, SIB), (T, RCR_DOSE),
    (T, MASK), (T, STENT),
    (T, MARGIN), (T, ART), (T, IGRT_G),
    (T, IMRT), (T, DOIMRT), (T, PROTON), (T, SBRT), (T, QA), (T, TIME), (T, TECHG),
    (A, ATLAS), (A, LEVELS), (A, MARG), (A, CTVP), (A, PET), (A, NODESEL), (A, SITES), (A, FAIL), (A, OPX), (A, BP), (A, AI),
]
NAMES = {
    T: ["DARS", "UPGRADE-RT", "Leuven/Ghent elective 40 Gy trial", "ART DECO", "GORTEC 2004-01", "CompARE (dose escalation)", "ARTFORCE", "C-ART-2",
        "ARTIX", "DARTBOARD", "OPEN masks", "PARSPORT", "Tata IMRT 10-year results", "INRT-AIR", "DIREKHT", "TROG 02.02 quality", "RCR 2024", "DAHANCA 2025"],
    A: ["Gregoire 2014 and 2018", "Biau 2019", "ESTRO postoperative oral cavity 2025", "nasopharynx CTV 2025", "salivary gland CTV 2026",
        "RCR consensus 2022", "GORTEC CTV-P2 2025", "DAHANCA 5 mm margin", "AI contouring trials"],
}
UNREADABLE = [
    "CompARE dose-escalation arm: only the two ICHNO-ECHNO 2022 abstracts (ESTRO site) could be read; no full paper found.",
    "UPGRADE-RT response letter (JCO-25-00928) and the full texts of ART DECO, GORTEC 2004-01, ARTFORCE, C-ART-2, ARTIX: abstract only.",
    "Third randomised elective-dose trial 'stopped for futility' (Dietze 2026): not named in the abstract, full text not open.",
    "Gregoire 2014/2018, Biau 2019/2026, ESTRO 2025 postoperative oral cavity: full text not open; margins taken from the RCR, DAHANCA and GORTEC documents that restate them.",
    "ESTRO 2026 programme pages (estro.org) return 'Page not found'; the abstract book pages were read instead.",
    "Safavi 2026 (30 Gy elective, JAMA Oncol, PMID 42911605): no abstract and no open full text; left to the Oropharynx page.",
]
NO_RESULTS = [
    "SELECT (CCTG, NCT05451004): SPECT-CT guided vs bilateral elective neck, lateralised oropharynx, phase III, 510 planned; recruiting (ClinicalTrials.gov, 26 Dec 2026)",
    "PRESERVE (NCT03997643): omission of RT to the pN0 neck, oral cavity, randomised phase II, n=90; active, not recruiting; primary completion September 2027",
    "INVERT (NCT06477692): involved-node vs elective neck RT, randomised phase II, 80 planned; recruiting",
    "JCOG1912 NEW BRIDGE (jRCTs031210100): elective 40 Gy two-step vs 56 Gy SIB with cisplatin, phase III, 400 planned; protocol only (BMC Cancer 2023, PMID 37932681)",
    "ESCALOX (NCT01212354): dose escalation to the GTV by hypoxia status, 270 planned; status unknown, no results posted",
    "ReSTART (Tata Memorial): 3 mm margin with two replans vs 5 mm without, phase III, 130 planned; ongoing (PMID 38575432)",
    "NCT04901234: adaptive vs standard RT, oropharynx, 120 planned; recruiting, primary completion December 2026",
    "OPTIFLAP (NCT06798922): flap-sparing vs standard postoperative RT, oral cavity, phase III non-inferiority, 348 planned; recruiting",
    "NCT03622164: unilateral vs bilateral neck RT, randomised; terminated after 22 patients, no results posted",
]

ERRORS = [
    "Head_&_Neck/Anatomy, Lymph Node Surgical Anatomy: says enlarged nodes in Ho's triangle are N3 for nasopharyngeal carcinoma irrespective of size. Superseded: the 8th edition replaced the supraclavicular fossa by the lower neck (below the caudal border of the cricoid); https://pubmed.ncbi.nlm.nih.gov/26588425/",
    "Head_&_Neck/Anatomy, Parotid sparing, Washington University 2003: gives 165 patients. The abstract excluded 39 (palliative re-irradiation or IMRT boost) and analysed 126; https://pubmed.ncbi.nlm.nih.gov/12527043/",
    "Head_&_Neck/RT_Technique, LN response by size (Brisbane 2008): regional control figures are given for 117 patients; the abstract gives them for patients with a complete response at the primary site (108 of 117); https://pubmed.ncbi.nlm.nih.gov/19032396/",
]
CONSTRAINTS = [
    ("Superior and middle pharyngeal constrictor (part outside the high-dose volume)", "MDADI composite score at 12 months", "mandatory mean dose limit 50 Gy in the experimental arm: score 77.7 vs 70.6 with standard IMRT (p=0.037); inferior constrictor used instead in hypopharyngeal cancer", '<a href="https://pubmed.ncbi.nlm.nih.gov/37423227/">DARS, Nutting 2023</a>'),
    ("Pharyngeal mucosa", "acute grade 3 or worse dysphagia with tube feeding", "mean dose 45 Gy or more vs less: RR 3.61 (95% CI 1.72-7.57)", '<a href="https://pubmed.ncbi.nlm.nih.gov/41057084/">UPGRADE-RT acute toxicity, 2025</a>'),
    ("Gross tumour, late mucosal ulcer", "late grade 4 mucosal ulcer with dose painting", "peak dose to 1.75 cm3 above 84 Gy; 7 of 9 patients with ulcers were above the dose thresholds", '<a href="https://pubmed.ncbi.nlm.nih.gov/28885076/">Olteanu 2018</a>'),
]
