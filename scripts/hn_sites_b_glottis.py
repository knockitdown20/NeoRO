"""Larynx sites, part b: early glottic cancer (surgery vs RT, fractionation, field size, vocal-cord-only and stereotactic RT, T2-T3,
carcinoma in situ, special situations), supraglottic and subglottic cancer: treatment evidence.
Read in PubMed, PMC, ClinicalTrials.gov and the ASTRO 2026 abstract site on 26 December 2026.
Guidelines, staging and larynx preservation in advanced disease are in other modules."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_sites_common import PL, GR, refs, sp, hn, META, ABS, CONG, RP2, SA2, RETRO, REG

# pmid: (authors, title, journal string, first author, year, doi), copied from the PubMed records
CIT = {
    113626: ('Hintz B, Charyulu K, Chandler JR, Sudarsanam A, et al', 'Randomized study of local control and survival following radical surgery or radiation therapy in oral and laryngeal carcinomas', 'J Surg Oncol 1979;12(1):61-74', 'Hintz', 1979, '10.1002/jso.2930120109'),
    2200195: ("Ogol'tsova ES, Paches AI, Matiakin EG, Dvoírin VV, et al", 'Comparative evaluation of the effectiveness of radiotherapy, surgery and combined treatment of stage I-II laryngeal cancer (T1-2NoMo) based on the data of a cooperative randomized study', 'Vestn Otorinolaringol 1990;(3):3-7', "Ogol'tsova", 1990, ''),
    2710950: ('Mendenhall WM, Parsons JT, Brant TA, Stringer SP, et al', 'Is elective neck treatment indicated for T2N0 squamous cell carcinoma of the glottic larynx?', 'Radiother Oncol 1989;14(3):199-202', 'Mendenhall', 1989, '10.1016/0167-8140(89)90167-9'),
    3403317: ('Harrison D, Crennan E, Cruickshank D, Hughes P, et al', 'Hypofractionation reduces the therapeutic ratio in early glottic carcinoma', 'Int J Radiat Oncol Biol Phys 1988;15(2):365-72', 'Harrison', 1988, '10.1016/s0360-3016(98)90017-7'),
    7020194: ('Skolyszewski J', 'An evaluation of elective irradiation of neck nodes in patients with cancer of the supraglottic larynx', 'Tumori 1981;67(2):129-33', 'Skolyszewski', 1981, '10.1177/030089168106700209'),
    9124190: ('Fein DA, Hanlon AL, Lee WR, Ridge JA, et al', 'Neck failure in T2N0 squamous cell carcinoma of the true vocal cords: the Fox Chase experience and review of the literature', 'Am J Clin Oncol 1997;20(2):154-7', 'Fein', 1997, '10.1097/00000421-199704000-00010'),
    9288840: ('Dische S, Saunders M, Barrett A, Harvey A, et al', 'A randomised multicentre trial of CHART versus conventional radiotherapy in head and neck cancer', 'Radiother Oncol 1997;44(2):123-36', 'Dische', 1997, '10.1016/s0167-8140(97)00094-7'),
    9510041: ('Overgaard J, Hansen HS, Overgaard M, Bastholt L, et al', 'A randomized double-blind phase III study of nimorazole as a hypoxic radiosensitizer of primary radiotherapy in supraglottic larynx and pharynx carcinoma. Results of the Danish Head and Neck Cancer Study (DAHANCA) Protocol 5-85', 'Radiother Oncol 1998;46(2):135-46', 'Overgaard', 1998, '10.1016/s0167-8140(97)00220-x'),
    9663664: ('Nakfoor BM, Spiro IJ, Wang CC, Martins P, et al', 'Results of accelerated radiotherapy for supraglottic carcinoma: a Massachusetts General Hospital and Massachusetts Eye and Ear Infirmary experience', 'Head Neck 1998;20(5):379-84', 'Nakfoor', 1998, '10.1002/(sici)1097-0347(199808)20:5<379::aid-hed4>3.0.co;2-v'),
    10562681: ('Brazilian Head and Neck Cancer Study Group', 'End results of a prospective trial on elective lateral neck dissection vs type III modified radical neck dissection in the management of supraglottic and transglottic carcinomas', 'Head Neck 1999;21(8):694-702', 'Brazilian Head and Neck Cancer Study Group', 1999, '10.1002/(sici)1097-0347(199912)21:8<694::aid-hed3>3.0.co;2-b'),
    10862023: ('Gallo O, Fini-Storchi I, Napolitano L', 'Treatment of the contralateral negative neck in supraglottic cancer patients with unilateral node metastases (N1-3)', 'Head Neck 2000;22(4):386-92', 'Gallo', 2000, '10.1002/1097-0347(200007)22:4<386::aid-hed12>3.0.co;2-5'),
    11830307: ('Hliniak A, Gwiazdowska B, Szutkowski Z, Kraszewska E, et al', 'A multicentre randomized/controlled trial of a conventional versus modestly accelerated radiotherapy in the laryngeal cancer: influence of a 1 week shortening overall time', 'Radiother Oncol 2002;62(1):1-10', 'Hliniak', 2002, '10.1016/s0167-8140(01)00494-7'),
    12095562: ('Johansen LV, Grau C, Overgaard J', 'Supraglottic carcinoma: patterns of failure and salvage treatment after curatively intended radiotherapy in 410 consecutive patients', 'Int J Radiat Oncol Biol Phys 2002;53(4):948-58', 'Johansen', 2002, '10.1016/s0360-3016(02)02840-7'),
    12560441: ("Groome PA, O'Sullivan B, Irish JC, Rothwell DM, et al", 'Management and outcome differences in supraglottic cancer between Ontario, Canada, and the Surveillance, Epidemiology, and End Results areas of the United States', 'J Clin Oncol 2003;21(3):496-505', 'Groome', 2003, '10.1200/JCO.2003.10.106'),
    12972304: ('Gowda RV, Henk JM, Mais KL, Sykes AJ, et al', 'Three weeks radiotherapy for T1 glottic cancer: the Christie and Royal Marsden Hospital Experience', 'Radiother Oncol 2003;68(2):105-11', 'Gowda', 2003, '10.1016/s0167-8140(03)00059-8'),
    14602495: ('Bhalavat RL, Fakih AR, Mistry RC, Mahantshetty U', 'Radical radiation vs surgery plus post-operative radiation in advanced (resectable) supraglottic larynx and pyriform sinus cancers: a prospective randomized study', 'Eur J Surg Oncol 2003;29(9):750-6', 'Bhalavat', 2003, '10.1016/s0748-7983(03)00072-6'),
    15701263: ('Alpert TE, Morbidini-Gaffney S, Chung CT, Bogart JA, et al', 'Radiotherapy for the clinically negative neck in supraglottic laryngeal cancer', 'Cancer J 2004;10(6):335-8', 'Alpert', 2004, '10.1097/00130404-200411000-00001'),
    16323175: ('van Gogh CD, Verdonck-de Leeuw IM, Boon-Kamma BA, Rinkel RN, et al', 'The efficacy of voice therapy in patients after treatment for early glottic carcinoma', 'Cancer 2006;106(1):95-105', 'van Gogh', 2006, '10.1002/cncr.21578'),
    17938330: ('Agrawal A, Moon J, Davis RK, Sakr WA, et al', 'Transoral carbon dioxide laser supraglottic laryngectomy and irradiation in stage I, II, and III squamous cell carcinoma of the supraglottic larynx: report of Southwest Oncology Group Phase 2 Trial S9709', 'Arch Otolaryngol Head Neck Surg 2007;133(10):1044-50', 'Agrawal', 2007, '10.1001/archotol.133.10.1044'),
    18849154: ('Smee RI, Williams JR, Bridger GP', 'The management dilemmas of invasive subglottic carcinoma', 'Clin Oncol (R Coll Radiol) 2008;20(10):751-6', 'Smee', 2008, '10.1016/j.clon.2008.08.007'),
    19128595: ('Charbonneau N, Gélinas M, del Vecchio P, Guertin L, et al', 'Treatment results of carcinoma in situ of the glottic larynx: 61 patients treated with radiotherapy', 'J Otolaryngol Head Neck Surg 2008;37(4):572-6', 'Charbonneau', 2008, ''),
    19380362: ('Ansarin M, Santoro L, Cattaneo A, Massaro MA, et al', 'Laser surgery for early glottic cancer: impact of margin status on local control and organ preservation', 'Arch Otolaryngol Head Neck Surg 2009;135(4):385-90', 'Ansarin', 2009, '10.1001/archoto.2009.10'),
    19451470: ('McCoul ED, Har-El G', 'Meta-analysis of impaired vocal cord mobility as a prognostic factor in T2 glottic carcinoma', 'Arch Otolaryngol Head Neck Surg 2009;135(5):479-86', 'McCoul', 2009, '10.1001/archoto.2009.47'),
    20153124: ('Chera BS, Amdur RJ, Morris CG, Kirwan JM, et al', 'T1N0 to T2N0 squamous cell carcinoma of the glottic larynx treated with definitive radiotherapy', 'Int J Radiat Oncol Biol Phys 2010;78(2):461-6', 'Chera', 2010, '10.1016/j.ijrobp.2009.08.066'),
    20495190: ('Nakayama M, Hayakawa K, Okamoto M, Niibe Y, et al', 'Phase I/II trial of concurrent use of S-1 and radiation therapy for T2 glottic cancer', 'Jpn J Clin Oncol 2010;40(10):921-6', 'Nakayama', 2010, '10.1093/jjco/hyq077'),
    22853797: ('Hirasawa N, Itoh Y, Naganawa S, Ishihara S, et al', 'Multi-institutional analysis of early glottic cancer from 2000 to 2005', 'Radiat Oncol 2012;7:122', 'Hirasawa', 2012, '10.1186/1748-717X-7-122'),
    23161117: ('Hata M, Taguchi T, Koike I, Nishimura G, et al', 'Efficacy and toxicity of (chemo)radiotherapy for primary subglottic cancer', 'Strahlenther Onkol 2013;189(1):26-32', 'Hata', 2013, '10.1007/s00066-012-0178-0'),
    23334205: ('Hamilton DW, de Salis I, Donovan JL, Birchall M', 'The recruitment of patients to trials in head and neck cancer: a qualitative study of the EaStER trial of treatments for early laryngeal cancer', 'Eur Arch Otorhinolaryngol 2013;270(8):2333-7', 'Hamilton', 2013, '10.1007/s00405-013-2349-8'),
    23595858: ('Swisher-McClure S, Mitra N, Lin A, Ahn P, et al', 'Risk of fatal cerebrovascular accidents after external beam radiation therapy for early-stage glottic laryngeal cancer', 'Head Neck 2014;36(5):611-6', 'Swisher-McClure', 2014, '10.1002/hed.23342'),
    23731781: ('Al-Mamgani A, van Rooij PH, Woutersen DP, Mehilal R, et al', 'Radiotherapy for T1-2N0 glottic cancer: a multivariate analysis of predictive factors for the long-term outcome in 1050 patients and a prospective assessment of quality of life and voice handicap index in a subset of 233 patients', 'Clin Otolaryngol 2013;38(4):306-12', 'Al-Mamgani', 2013, '10.1111/coa.12139'),
    23797970: ('Al-Mamgani A, van Rooij PH, Mehilal R, Verduijn GM, et al', 'Radiotherapy for T1a glottic cancer: the influence of smoking cessation and fractionation schedule of radiotherapy', 'Eur Arch Otorhinolaryngol 2014;271(1):125-32', 'Al-Mamgani', 2014, '10.1007/s00405-013-2608-8'),
    24161568: ('Moon SH, Cho KH, Chung EJ, Lee CG, et al', 'A prospective randomized trial comparing hypofractionation with conventional fractionation radiotherapy for T1-2 glottic squamous cell carcinomas: results of a Korean Radiation Oncology Group (KROG-0201) study', 'Radiother Oncol 2014;110(1):98-103', 'Moon', 2014, '10.1016/j.radonc.2013.09.016'),
    24255085: ('Arshad H, Jayaprakash V, Gupta V, Cohan DM, et al', 'Survival differences between organ preservation surgery and definitive radiotherapy in early supraglottic squamous cell carcinoma', 'Otolaryngol Head Neck Surg 2014;150(2):237-44', 'Arshad', 2014, '10.1177/0194599813512783'),
    24309002: ('Lévy A, Blanchard P, Janot F, Temam S, et al', 'Results of definitive radiotherapy for squamous cell carcinomas of the larynx patients with subglottic extension', 'Cancer Radiother 2014;18(1):1-6', 'Lévy', 2014, '10.1016/j.canrad.2013.06.047'),
    24589921: ('Levy A, Blanchard P, Temam S, Maison MM, et al', 'Squamous cell carcinoma of the larynx with subglottic extension: is larynx preservation possible?', 'Strahlenther Onkol 2014;190(7):654-60', 'Levy', 2014, '10.1007/s00066-014-0647-8'),
    25035199: ('Trotti A, Zhang Q, Bentzen SM, Emami B, et al', 'Randomized trial of hyperfractionation versus conventional fractionation in T2 squamous cell carcinoma of the vocal cord (RTOG 9512)', 'Int J Radiat Oncol Biol Phys 2014;89(5):958-963', 'Trotti', 2014, '10.1016/j.ijrobp.2014.04.041'),
    25035200: ('Tuomi L, Andréll P, Finizia C', 'Effects of voice rehabilitation after radiation therapy for laryngeal cancer: a randomized controlled study', 'Int J Radiat Oncol Biol Phys 2014;89(5):964-972', 'Tuomi', 2014, '10.1016/j.ijrobp.2014.04.030'),
    25304787: ('Aaltonen LM, Rautiainen N, Sellman J, Saarilahti K, et al', 'Voice quality after treatment of early vocal cord cancer: a randomized trial comparing laser surgery with radiation therapy', 'Int J Radiat Oncol Biol Phys 2014;90(2):255-60', 'Aaltonen', 2014, '10.1016/j.ijrobp.2014.06.032'),
    25503538: ('Warner L, Chudasama J, Kelly CG, Loughran S, et al', 'Radiotherapy versus open surgery versus endolaryngeal surgery (with or without laser) for early laryngeal squamous cell cancer', 'Cochrane Database Syst Rev 2014;2014(12):CD002027', 'Warner', 2014, '10.1002/14651858.CD002027.pub2'),
    25837666: ('Greulich MT, Parker NP, Lee P, Merati AL, et al', 'Voice outcomes following radiation versus laser microsurgery for T1 glottic carcinoma: systematic review and meta-analysis', 'Otolaryngol Head Neck Surg 2015;152(5):811-9', 'Greulich', 2015, '10.1177/0194599815577103'),
    25862904: ('Kimura K, Itoh Y, Okada T, Nakahara R, et al', 'Critical evaluation of a prospective study of concurrent chemoradiotherapy with S-1 for early glottic carcinoma', 'Anticancer Res 2015;35(4):2385-90', 'Kimura', 2015, ''),
    25958831: ('Zumsteg ZS, Riaz N, Jaffery S, Hu M, et al', 'Carotid sparing intensity-modulated radiation therapy achieves comparable locoregional control to conventional radiotherapy in T1-2N0 laryngeal carcinoma', 'Oral Oncol 2015;51(7):716-23', 'Zumsteg', 2015, '10.1016/j.oraloncology.2015.02.003'),
    26231252: ('Costa L, Pedretti S, Foscarini F, Maddalo M, et al', 'Clinical outcomes and toxicity after exclusive versus postoperative radiotherapy in supraglottic cancer: new solutions for old problems? The case of stage III and IV disease', 'Radiol Med 2016;121(1):70-9', 'Costa', 2016, '10.1007/s11547-015-0565-6'),
    26255764: ('Lyhne NM, Primdahl H, Kristensen CA, Andersen E, et al', 'The DAHANCA 6 randomized trial: Effect of 6 vs 5 weekly fractions of radiotherapy in patients with glottic squamous cell carcinoma', 'Radiother Oncol 2015;117(1):91-8', 'Lyhne', 2015, '10.1016/j.radonc.2015.07.004'),
    26264629: ('Al-Mamgani A, Kwa SL, Tans L, Moring M, et al', 'Single Vocal Cord Irradiation: Image Guided Intensity Modulated Hypofractionated Radiation Therapy for T1a Glottic Cancer: Early Clinical Results', 'Int J Radiat Oncol Biol Phys 2015;93(2):337-43', 'Al-Mamgani', 2015, '10.1016/j.ijrobp.2015.06.016'),
    26395876: ('Ermiş E, Teo M, Dyker KE, Fosker C, et al', 'Definitive hypofractionated radiotherapy for early glottic carcinoma: experience of 55Gy in 20 fractions', 'Radiat Oncol 2015;10:203', 'Ermiş', 2015, '10.1186/s13014-015-0505-6'),
    26481178: ('Khaja SF, Hoffman HT, Pagedar NA', 'Treatment and Survival Trends in Glottic Carcinoma in Situ and Stage I Cancer From 1988 to 2012', 'Ann Otol Rhinol Laryngol 2016;125(4):311-6', 'Khaja', 2016, '10.1177/0003489415611908'),
    26491205: ('Kanayama N, Nishiyama K, Kawaguchi Y, Konishi K, et al', 'Selective neck irradiation for supraglottic cancer: focus on Sublevel IIb omission', 'Jpn J Clin Oncol 2016;46(1):51-6', 'Kanayama', 2016, '10.1093/jjco/hyv156'),
    27299502: ('Bhateja P, Ward MC, Hunter GH, Greskovich JF, et al', 'Impaired vocal cord mobility in T2N0 glottic carcinoma: Suboptimal local control with Radiation alone', 'Head Neck 2016;38(12):1832-1836', 'Bhateja', 2016, '10.1002/hed.24520'),
    27389641: ('Al-Gilani M, Skillington SA, Kallogjeri D, Haughey B, et al', 'Surgical vs Nonsurgical Treatment Modalities for T3 Glottic Squamous Cell Carcinoma', 'JAMA Otolaryngol Head Neck Surg 2016;142(10):940-946', 'Al-Gilani', 2016, '10.1001/jamaoto.2016.1609'),
    27863075: ('Warner L, Lee K, Homer JJ', 'Transoral laser microsurgery versus radiotherapy for T2 glottic squamous cell carcinoma: a systematic review of local control outcomes', 'Clin Otolaryngol 2017;42(3):629-636', 'Warner', 2017, '10.1111/coa.12790'),
    27865377: ('Eskiizmir G, Baskın Y, Yalçın F, Ellidokuz H, et al', 'Risk factors for radiation failure in early-stage glottic carcinoma: A systematic review and meta-analysis', 'Oral Oncol 2016;62:90-100', 'Eskiizmir', 2016, '10.1016/j.oraloncology.2016.10.013'),
    27966051: ('Mo HL, Li J, Yang X, Zhang F, et al', 'Transoral laser microsurgery versus radiotherapy for T1 glottic carcinoma: a systematic review and meta-analysis', 'Lasers Med Sci 2017;32(2):461-467', 'Mo', 2017, '10.1007/s10103-016-2103-8'),
    28253270: ('Schwartz DL, Sosa A, Chun SG, Ding C, et al', 'SBRT for early-stage glottic larynx cancer-Initial clinical outcomes from a phase I clinical trial', 'PLoS One 2017;12(3):e0172055', 'Schwartz', 2017, '10.1371/journal.pone.0172055'),
    28496338: ('Huang G, Luo M, Zhang J, Liu H', 'The voice quality after laser surgery versus radiotherapy of T1a glottic carcinoma: systematic review and meta-analysis', 'Onco Targets Ther 2017;10:2403-2410', 'Huang', 2017, '10.2147/OTT.S137210'),
    28521361: ('Bledsoe TJ, Park HS, Stahl JM, Yarbrough WG, et al', 'Hypofractionated Radiotherapy for Patients with Early-Stage Glottic Cancer: Patterns of Care and Survival', 'J Natl Cancer Inst 2017;109(10):10.1093/jnci/djx042', 'Bledsoe', 2017, '10.1093/jnci/djx042'),
    28654571: ('Rao AR, Jones DA, Mendenhall CM, Rizvi SN, et al', 'Radiotherapy Alone or With Chemotherapy in the Management of Carcinoma of the Supraglottic Larynx: A 25-Year Community Hospital Experience', 'Am J Clin Oncol 2018;41(9):894-897', 'Rao', 2018, '10.1097/COC.0000000000000398'),
    28721883: ('Stokes WA, Abbott D, Phan A, Raben D, et al', 'Patterns of Care for Patients With Early-Stage Glottic Cancer Undergoing Definitive Radiation Therapy: A National Cancer Database Analysis', 'Int J Radiat Oncol Biol Phys 2017;98(5):1014-1021', 'Stokes', 2017, '10.1016/j.ijrobp.2017.03.050'),
    28737100: ('Huang G, Luo M, Zhang J, Liu H', 'Laser surgery versus radiotherapy for T1a glottic carcinoma: a meta-analysis of oncologic outcomes', 'Acta Otolaryngol 2017;137(11):1204-1209', 'Huang', 2017, '10.1080/00016489.2017.1353706'),
    28797446: ('Stokes WA, Stumpf PK, Jones BL, Blatchford PJ, et al', 'Patterns of fractionation for patients with T2N0M0 glottic larynx cancer undergoing definitive radiotherapy in the United States', 'Oral Oncol 2017;72:110-116', 'Stokes', 2017, '10.1016/j.oraloncology.2017.07.013'),
    28929221: ('Gioacchini FM, Tulli M, Kaleci S, Bondi S, et al', 'Therapeutic modalities and oncologic outcomes in the treatment of T1b glottic squamous cell carcinoma: a systematic review', 'Eur Arch Otorhinolaryngol 2017;274(12):4091-4102', 'Gioacchini', 2017, '10.1007/s00405-017-4736-z'),
    29049434: ('Ko HC, Harari PM, Chen S, Wieland AM, et al', 'Survival Outcomes for Patients With T3N0M0 Squamous Cell Carcinoma of the Glottic Larynx', 'JAMA Otolaryngol Head Neck Surg 2017;143(11):1126-1133', 'Ko', 2017, '10.1001/jamaoto.2017.1756'),
    29108356: ('Toya R, Murakami R, Murakami D, Saito T, et al', 'Radiotherapy for T3N0 glottic carcinoma without cord fixation: elective nodal irradiation or not?', 'Oncotarget 2017;8(45):79761-79766', 'Toya', 2017, '10.18632/oncotarget.19337'),
    29401241: ('Kodaira T, Kagami Y, Shibata T, Shikama N, et al', 'Results of a multi-institutional, randomized, non-inferiority, phase III trial of accelerated fractionation versus standard fractionation in radiation therapy for T1-2N0M0 glottic cancer: Japan Clinical Oncology Group Study (JCOG0701)', 'Ann Oncol 2018;29(4):992-997', 'Kodaira', 2018, '10.1093/annonc/mdy036'),
    29486540: ('Kim BH, Park SJ, Jeong WJ, Ahn SH', 'Comparison of Treatment Outcomes for T3 Glottic Squamous Cell Carcinoma: A Meta-Analysis', 'Clin Exp Otorhinolaryngol 2018;11(1):1-8', 'Kim', 2018, '10.21053/ceo.2017.00717'),
    29506564: ('Patel KB, Nichols AC, Fung K, Yoo J, et al', 'Treatment of early stage Supraglottic squamous cell carcinoma: meta-analysis comparing primary surgery versus primary radiotherapy', 'J Otolaryngol Head Neck Surg 2018;47(1):19', 'Patel', 2018, '10.1186/s40463-018-0262-2'),
    29730062: ('Rock K, Huang SH, Tiong A, Lu L, et al', 'Partial Laryngeal IMRT for T2N0 Glottic Cancer: Impact of Image Guidance and Radiation Therapy Intensification', 'Int J Radiat Oncol Biol Phys 2018;102(4):941-949', 'Rock', 2018, '10.1016/j.ijrobp.2018.03.034'),
    29756264: ('Yu T, Wee CW, Choi N, Wu HG, et al', 'Study design and early result of a phase I study of SABR for early-stage glottic cancer', 'Laryngoscope 2018;128(11):2560-2565', 'Yu', 2018, '10.1002/lary.27226'),
    29947111: ('Coskun H, Mendenhall WM, Rinaldo A, Rodrigo JP, et al', 'Prognosis of subglottic carcinoma: Is it really worse?', 'Head Neck 2019;41(2):511-521', 'Coskun', 2019, '10.1002/hed.25172'),
    30093659: ('Guimarães AV, Dedivitis RA, Matos LL, Aires FT, et al', 'Comparison between transoral laser surgery and radiotherapy in the treatment of early glottic cancer: A systematic review and meta-analysis', 'Sci Rep 2018;8(1):11900', 'Guimarães', 2018, '10.1038/s41598-018-30218-x'),
    30519577: ('Zhang Y, Wang B, Sun G, Zhang G, et al', 'Carbon Dioxide Laser Microsurgery versus Low-Temperature Plasma Radiofrequency Ablation for T1a Glottic Cancer: A Single-Blind Randomized Clinical Trial', 'Biomed Res Int 2018;2018:4295960', 'Zhang', 2018, '10.1155/2018/4295960'),
    30523564: ('Ding Y, Wang B', 'Efficacy of laser surgery versus radiotherapy for treatment of glottic carcinoma: a systematic review and meta-analysis', 'Lasers Med Sci 2019;34(5):847-854', 'Ding', 2019, '10.1007/s10103-018-2695-2'),
    30563567: ('van der Woerd B, Patel KB, Nichols AC, Fung K, et al', 'Functional outcomes in early (T1/T2) supraglottic cancer: a systematic review', 'J Otolaryngol Head Neck Surg 2018;47(1):76', 'van der Woerd', 2018, '10.1186/s40463-018-0321-8'),
    30607125: ('MacNeil SD, Patel K, Liu K, Shariff S, et al', 'Survival of patients with subglottic squamous cell carcinoma', 'Curr Oncol 2018;25(6):e569-e575', 'MacNeil', 2018, '10.3747/co.25.3864'),
    30702173: ('Strieth S, Ernst BP, Both I, Hirth D, et al', 'Randomized controlled single-blinded clinical trial of functional voice outcome after vascular targeting KTP laser microsurgery of early laryngeal cancer', 'Head Neck 2019;41(4):899-907', 'Strieth', 2019, '10.1002/hed.25474'),
    30756394: ('Mohamed ASR, Smith BD, Smith JB, Sevak P, et al', 'Outcomes of carotid-sparing IMRT for T1 glottic cancer: Comparison with conventional radiation', 'Laryngoscope 2020;130(1):146-153', 'Mohamed', 2020, '10.1002/lary.27873'),
    30848984: ('Yu H, Tao L, Zhou L, Zhang M, et al', 'Results of surgical treatment alone for primary subglottic carcinoma', 'Acta Otolaryngol 2019;139(5):432-438', 'Yu', 2019, '10.1080/00016489.2019.1575519'),
    30880269: ('Sher DJ, Timmerman RD, Nedzi L, Ding C, et al', 'Phase 1 Fractional Dose-Escalation Study of Equipotent Stereotactic Radiation Therapy Regimens for Early-Stage Glottic Larynx Cancer', 'Int J Radiat Oncol Biol Phys 2019;105(1):110-118', 'Sher', 2019, '10.1016/j.ijrobp.2019.03.010'),
    30880271: ('Kang BH, Yu T, Kim JH, Park JM, et al', 'Early Closure of a Phase 1 Clinical Trial for SABR in Early-Stage Glottic Cancer', 'Int J Radiat Oncol Biol Phys 2019;105(1):104-109', 'Kang', 2019, '10.1016/j.ijrobp.2019.03.011'),
    30959580: ('Lee SH, Hong KH, Kim JS, Hong YT', 'Perceptual and Acoustic Outcomes of Early-Stage Glottic Cancer After Laser Surgery or Radiotherapy: A Meta-Analysis', 'Clin Exp Otorhinolaryngol 2019;12(3):241-248', 'Lee', 2019, '10.21053/ceo.2018.00990'),
    31055641: ('Taito M, Taito S, Banno M, Fujiwara T, et al', 'Voice rehabilitation for laryngeal cancer after radiotherapy: a systematic review and meta-analysis', 'Eur Arch Otorhinolaryngol 2019;276(6):1573-1583', 'Taito', 2019, '10.1007/s00405-019-05452-2'),
    31109700: ('Sapienza LG, Ning MS, Taguchi S, Calsavara VF, et al', 'Altered-fractionation radiotherapy improves local control in early-stage glottic carcinoma: A systematic review and meta-analysis of 1762 patients', 'Oral Oncol 2019;93:8-14', 'Sapienza', 2019, '10.1016/j.oraloncology.2019.04.007'),
    31476984: ('Hanna J, Brauer PR, Morse E, Mehra S', 'Margins in Laryngeal Squamous Cell Carcinoma Treated with Transoral Laser Microsurgery: A National Database Study', 'Otolaryngol Head Neck Surg 2019;161(6):986-992', 'Hanna', 2019, '10.1177/0194599819874315'),
    31481120: ('Vaculik MF, MacKay CA, Taylor SM, Trites JRB, et al', 'Systematic review and meta-analysis of T1 glottic cancer outcomes comparing CO2 transoral laser microsurgery and radiotherapy', 'J Otolaryngol Head Neck Surg 2019;48(1):44', 'Vaculik', 2019, '10.1186/s40463-019-0367-2'),
    31500162: ('Hendriksma M, Ruler MAPV, Verbist BM, Jong MA, et al', 'Survival and Prognostic Factors for Outcome after Radiotherapy for T2 Glottic Carcinoma', 'Cancers (Basel) 2019;11(9):1319', 'Hendriksma', 2019, '10.3390/cancers11091319'),
    31704170: ('Chatterjee S, Mallick I, Chakraborty S, Prasath S, et al', 'Helical Radiotherapy in Early Laryngeal Cancers Could Lead to Excess Local Recurrence: Lessons From a Phase II Prospective Study', 'Clin Oncol (R Coll Radiol) 2020;32(2):e67-e75', 'Chatterjee', 2020, '10.1016/j.clon.2019.09.048'),
    31721216: ('Tulli M, Re M, Bondi S, Ferrante L, et al', 'The prognostic value of anterior commissure involvement in T1 glottic cancer: A systematic review and meta-analysis', 'Laryngoscope 2020;130(8):1932-1940', 'Tulli', 2020, '10.1002/lary.28395'),
    31828820: ('Lahav Y, Cohen O, Shapira-Galitz Y, Halperin D, et al', 'CO2 Laser Cordectomy Versus KTP Laser Tumor Ablation for Early Glottic Cancer: A Randomized Controlled Trial', 'Lasers Surg Med 2020;52(7):612-620', 'Lahav', 2020, '10.1002/lsm.23202'),
    31842271: ('Korpics MC, Turchan WT, Rooney MK, Koshy M, et al', 'Patterns of Care and Outcomes of Intensity-Modulated Radiotherapy and 3D Conformal Radiotherapy for Early Stage Glottic Cancer: A National Cancer Database Analysis', 'Cancers (Basel) 2019;11(12):1996', 'Korpics', 2019, '10.3390/cancers11121996'),
    31854475: ('Chung SY, Lee CG', 'Feasibility of single vocal cord irradiation as a treatment strategy for T1a glottic cancer', 'Head Neck 2020;42(5):854-859', 'Chung', 2020, '10.1002/hed.26052'),
    32344717: ('Sanabria A, Shah JP, Medina JE, Olsen KD, et al', 'Incidence of Occult Lymph Node Metastasis in Primary Larynx Squamous Cell Carcinoma, by Subsite, T Classification and Neck Level: A Systematic Review', 'Cancers (Basel) 2020;12(4):1059', 'Sanabria', 2020, '10.3390/cancers12041059'),
    32377855: ('Benson R, Prashanth G, Mallick S', 'Moderate hypofractionation for early laryngeal cancer improves local control: a systematic review and meta-analysis', 'Eur Arch Otorhinolaryngol 2020;277(11):3149-3154', 'Benson', 2020, '10.1007/s00405-020-06012-9'),
    32445024: ('Hamauchi S, Yokota T, Onozawa Y, Ogawa H, et al', 'Chemoradiotherapy for high-risk stage II laryngeal cancer', 'Int J Clin Oncol 2020;25(9):1596-1603', 'Hamauchi', 2020, '10.1007/s10147-020-01705-x'),
    32484591: ('Al Feghali KA, Youssef BY, Mohamed ASR, Hilal L, et al', 'Outcomes after radiation therapy for T2N0/stage II glottic squamous cell carcinoma', 'Head Neck 2020;42(10):2791-2800', 'Al Feghali', 2020, '10.1002/hed.26308'),
    32511005: ('Campo F, Zocchi J, Ralli M, De Seta D, et al', 'Laser Microsurgery Versus Radiotherapy Versus Open Partial Laryngectomy for T2 Laryngeal Carcinoma: A Systematic Review of Oncological Outcomes', 'Ear Nose Throat J 2021;100(1_suppl):51S-58S', 'Campo', 2021, '10.1177/0145561320928198'),
    32596486: ('Jayakrishnan TT, White RJ, Greenberg L, Colonias A, et al', 'Predictors of chemotherapy and its effects in early stage squamous cell carcinoma of the larynx', 'Laryngoscope Investig Otolaryngol 2020;5(3):445-452', 'Jayakrishnan', 2020, '10.1002/lio2.327'),
    32608245: ('Sharbel DD, Abkemeier M, Groves MW, Albergotti WG, et al', 'Occult Metastasis in Laryngeal Squamous Cell Carcinoma: A Systematic Review and Meta-Analysis', 'Ann Otol Rhinol Laryngol 2021;130(1):67-77', 'Sharbel', 2021, '10.1177/0003489420937744'),
    32631147: ('Silverman DA, Zhan KY, Puram SV, Eskander A, et al', 'Predictors of Postoperative Radiation Following Laser Resection in Early-Stage Glottic Cancer', 'Otolaryngol Head Neck Surg 2020;163(6):1218-1225', 'Silverman', 2020, '10.1177/0194599820933183'),
    32808375: ('Mendenhall WM, Morris CG, Amdur RJ, Hitchcock KE, et al', 'Curative-intent radiotherapy for glottic carcinoma in situ', 'Head Neck 2020;42(12):3515-3517', 'Mendenhall', 2020, '10.1002/hed.26411'),
    32846040: ('Jumaily M, Gallogly JA, Gropler MC, Faraji F, et al', 'Does Subglottic Squamous Cell Carcinoma Warrant a Different Strategy Than Other Laryngeal Subsites?', 'Laryngoscope 2021;131(4):E1117-E1124', 'Jumaily', 2021, '10.1002/lary.28946'),
    33316724: ('Zhou J, Wen Q, Wang H, Li B, et al', 'Prognostic comparison of transoral laser microsurgery for early glottic cancer with or without anterior commissure involvement: A meta-analysis', 'Am J Otolaryngol 2021;42(2):102787', 'Zhou', 2021, '10.1016/j.amjoto.2020.102787'),
    33406970: ('Tatekawa S, Shimamoto S, Miyata Y, Yoshino Y, et al', 'Monitoring expiratory carbon monoxide to study the effect of complete smoking cessation on definitive radiation therapy for early stage glottic carcinoma', 'Acta Oncol 2021;60(5):582-588', 'Tatekawa', 2021, '10.1080/0284186X.2020.1865563'),
    33646344: ('Shi LL, McMullen C, Vorwald K, Nichols AC, et al', 'Survival outcomes of patients with subglottic squamous cell carcinoma : a study of the National Cancer Database', 'Eur Arch Otorhinolaryngol 2021;278(12):4923-4932', 'Shi', 2021, '10.1007/s00405-021-06712-w'),
    33647869: ('Li R, Wang Q, Yan L, Zhu Y, et al', 'Radiotherapy versus partial laryngectomy in the management of early glottic cancer with anterior commissure involvement: A propensity score matched study with 256 patients', 'Oral Oncol 2021;116:105230', 'Li', 2021, '10.1016/j.oraloncology.2021.105230'),
    33777795: ('Cai B, Meng L, Mo J, Xu S, et al', 'Induction Chemotherapy Plus Simultaneous Modulated Accelerated Radiation Therapy in Non-operative Hypopharyngeal and Supraglottic Laryngeal Squamous Cell Carcinoma: Long-Term Outcome of a Prospective Phase 2 Study', 'Front Oncol 2021;11:637978', 'Cai', 2021, '10.3389/fonc.2021.637978'),
    33888069: ('Bahig H, Rosenthal DI, Nguyen-Tan FP, Fuller DC, et al', 'Vocal-cord Only vs. Complete Laryngeal radiation (VOCAL): a randomized multicentric Bayesian phase II trial', 'BMC Cancer 2021;21(1):446', 'Bahig', 2021, '10.1186/s12885-021-08195-8'),
    33933118: ('Stelmes JJ, Vu E, Grégoire V, Simon C, et al', 'Quality assurance of radiotherapy in the ongoing EORTC 1420 "Best of" trial for early stage oropharyngeal, supraglottic and hypopharyngeal carcinoma: results of the benchmark case procedure', 'Radiat Oncol 2021;16(1):81', 'Stelmes', 2021, '10.1186/s13014-021-01809-2'),
    34239173: ('Takase Y, Itoh Y, Ohtakara K, Kawamura M, et al', 'Early glottic cancer treatment with concurrent chemoradiotherapy with once-daily orally administered S-1', 'Nagoya J Med Sci 2021;83(2):251-258', 'Takase', 2021, '10.18999/nagjms.83.2.251'),
    34382714: ('Amini A, Morgan R, Meyer E, Fakhoury K, et al', 'Outcomes between intensity-modulated radiation therapy versus 3D-conformal in early stage glottic cancer', 'Head Neck 2021;43(11):3393-3403', 'Amini', 2021, '10.1002/hed.26841'),
    34716102: ('Yang F, He L, Rao Y, Feng Y, et al', 'Survival analysis of patients with subglottic squamous cell carcinoma based on the SEER database', 'Braz J Otorhinolaryngol 2022;88 Suppl 4(Suppl 4):S70-S80', 'Yang', 2022, '10.1016/j.bjorl.2021.09.001'),
    34806530: ('Karlsson T, Tuomi L, Finizia C', 'Effect of voice rehabilitation following radiotherapy for laryngeal cancer - a 3-year follow-up of a randomised controlled trial', 'Acta Oncol 2022;61(3):349-356', 'Karlsson', 2022, '10.1080/0284186X.2021.1995891'),
    34916384: ('Kachhwaha A, Jakhar SL, Syiem T, Sharma N, et al', 'Hypofractionated radiotherapy versus conventional radiotherapy in early glottic cancer T1-2N0M0: A randomized study', 'J Cancer Res Ther 2021;17(6):1499-1502', 'Kachhwaha', 2021, '10.4103/jcrt.JCRT_867_19'),
    34964526: ('Al-Qurayshi Z, Ngouajio AL, Buchakjian MR', 'Presentation and outcomes of patients with clinically T1-2, N0 supraglottic squamous cell carcinoma: The role of definitive radiotherapy compared to primary partial laryngectomy', 'Head Neck 2022;44(3):735-744', 'Al-Qurayshi', 2022, '10.1002/hed.26966'),
    35100668: ('Wang C, Kishan AU, Raldow A, Beron P, et al', 'Addition of Chemotherapy Is Associated With Decreased Survival in Early-Stage (T1-2N0M0) Glottic Squamous Cell Carcinoma Treated With Definitive Radiotherapy', 'JCO Precis Oncol 2019;3:1-14', 'Wang', 2019, '10.1200/PO.18.00099'),
    35164976: ('Pakkanen P, Irjala H, Ilmarinen T, Halme E, et al', 'Survival and Larynx Preservation in Early Glottic Cancer: A Randomized Trial Comparing Laser Surgery and Radiation Therapy', 'Int J Radiat Oncol Biol Phys 2022;113(1):96-100', 'Pakkanen', 2022, '10.1016/j.ijrobp.2022.01.010'),
    35276637: ('Tans L, Al-Mamgani A, Kwa SLS, Elbers JBW, et al', 'Single vocal cord irradiation for early-stage glottic cancer: Excellent local control and favorable toxicity profile', 'Oral Oncol 2022;127:105782', 'Tans', 2022, '10.1016/j.oraloncology.2022.105782'),
    35317850: ('Al Afif A, Rigby MH, MacKay C, Brown TF, et al', 'Injection laryngoplasty during transoral laser microsurgery for early glottic cancer: a randomized controlled trial', 'J Otolaryngol Head Neck Surg 2022;51(1):12', 'Al Afif', 2022, '10.1186/s40463-022-00564-y'),
    35562187: ('Panuganti BA, Voora R, Coffey C, Orosco R, et al', 'Transoral Laser Microsurgery With Neck Dissection Versus Radiotherapy for T2N0 Supraglottic Cancer', 'Laryngoscope 2023;133(3):601-606', 'Panuganti', 2023, '10.1002/lary.30171'),
    35596585: ('Bicakci BC, Mustafayev TZ, Cetinayak O, Igdem S, et al', 'Outcomes of carotid sparing intensity-modulated radiotherapy for early stage glottic cancer in 201 patients: Multicenter study of Turkish Radiation Oncology Society/TROD-01-007', 'Head Neck 2022;44(8):1825-1832', 'Bicakci', 2022, '10.1002/hed.27101'),
    35768699: ('Huang GJ, Luo MS, Liu HB', 'A comparison of the survival between laser surgery and radiation in T1aN0M0 glottic cancer: a population-based analysis and meta-analysis', 'Eur Arch Otorhinolaryngol 2022;279(11):5299-5310', 'Huang', 2022, '10.1007/s00405-022-07450-3'),
    35950338: ('de Leo AN, Dagan R, Morris CG, Holtzman AL, et al', 'Early-stage vocal cord cancer treated with hypofractionated radiotherapy to the larynx with or without concurrent chemotherapy', 'Head Neck 2022;44(11):2513-2521', 'de Leo', 2022, '10.1002/hed.27165'),
    36303192: ('Reinhardt P, Giger R, Seifert E, Shelan M, et al', 'VoiceS: voice quality after transoral CO2 laser surgery versus single vocal cord irradiation for unilateral stage 0 and I glottic larynx cancer-a randomized phase III trial', 'Trials 2022;23(1):906', 'Reinhardt', 2022, '10.1186/s13063-022-06841-5'),
    36433726: ('Rock CB, Hutten RJ, Weil CR, Lloyd S, et al', 'Survival outcomes for patients with T3N0M0 squamous cell carcinoma of the glottis treated with definitive radiation alone versus chemoradiation', 'Head Neck 2023;45(2):431-438', 'Rock', 2023, '10.1002/hed.27255'),
    36480193: ('Malik NH, Fu R, Hainc N, Noel CW, et al', 'Association of Primary Tumor Volume With Survival in Patients With T3 Glottic Cancer Treated With Radiotherapy: A Study of the Canadian Head &amp; Neck Collaborative Research Initiative', 'JAMA Otolaryngol Head Neck Surg 2023;149(2):103-109', 'Malik', 2023, '10.1001/jamaoto.2022.3996'),
    36714891: ('Kovarik J, Kelly C, Cunnell M, Jamil F, et al', 'Hypofractionated (2.75 Gy per fraction) versus Conventionally Fractionated Primary Radiotherapy for T2N0M0 Carcinoma of the Glottis', 'Int Arch Otorhinolaryngol 2023;27(1):e16-e23', 'Kovarik', 2023, '10.1055/s-0042-1745855'),
    36821814: ('Zwakenberg MA, Westra JM, Halmos GB, Wedman J, et al', 'Narrow-Band Imaging in Transoral Laser Surgery for Early Glottic Cancer: A Randomized Controlled Trial', 'Otolaryngol Head Neck Surg 2023;169(3):606-614', 'Zwakenberg', 2023, '10.1002/ohn.307'),
    36881167: ('de Ridder M, Rijken JA, Smits HJG, Smid EJ, et al', 'Oncological outcome of vocal cord-only radiotherapy for cT1-T2 glottic laryngeal squamous cell carcinoma', 'Eur Arch Otorhinolaryngol 2023;280(7):3345-3352', 'de Ridder', 2023, '10.1007/s00405-023-07904-2'),
    37150263: ("Razavian NB, D'Agostino RB, Shenker RF, Hughes RT", 'Intensity-Modulated Radiation Therapy for Early-Stage Squamous Cell Carcinoma of the Glottic Larynx: A Systematic Review and Meta-Analysis', 'Int J Radiat Oncol Biol Phys 2023;117(3):652-663', 'Razavian', 2023, '10.1016/j.ijrobp.2023.04.035'),
    37414261: ('Kodaira T, Kagami Y, Machida R, Shikama N, et al', 'Long-Term Follow-up of a Randomized Controlled Trial on Accelerated Radiation Therapy Versus Standard Fractionated Radiation Therapy for Early Glottic Cancer (JCOG0701A3)', 'Int J Radiat Oncol Biol Phys 2023;117(5):1118-1124', 'Kodaira', 2023, '10.1016/j.ijrobp.2023.06.251'),
    37740744: ('Reale M, Bardon ML, Ciavarro G, Pedrazzi G, et al', 'Value and role of surgical margins in transoral laser microsurgery of the larynx, literature review and clinical considerations', 'Eur Arch Otorhinolaryngol 2024;281(1):23-30', 'Reale', 2024, '10.1007/s00405-023-08238-9'),
    37758965: ('Yang Y, Wang YL, Wei LZ, Wang JX, et al', 'Is CO2 laser microsurgery better than radiotherapy in early glottic cancer: a meta-analysis', 'Lasers Med Sci 2023;38(1):223', 'Yang', 2023, '10.1007/s10103-023-03890-3'),
    38116716: ('Malik NH, Fu R, Hainc N, Noel CW, et al', 'Tumor volumes in T3 supraglottic cancers treated with radiotherapy in the modern era: A study of the Canadian Head &amp; Neck Collaborative Research Initiative', 'Head Neck 2024;46(3):561-570', 'Malik', 2024, '10.1002/hed.27608'),
    38579506: ('Franz L, Pessot N, Gallo C, Tundo I, et al', 'Spectro-acoustic voice parameters in transoral laser microsurgery vs exclusive radiotherapy for early-stage glottic carcinoma: A systematic review and meta-analysis', 'Am J Otolaryngol 2024;45(4):104272', 'Franz', 2024, '10.1016/j.amjoto.2024.104272'),
    38791929: ('Seno S, Iwashita K, Kajiwara A, Sasaki R, et al', 'Targeting Anterior Commissure Involvement with Hyperfractionated Radiotherapy for T1-T2 Squamous Cell Carcinoma of the Glottic Larynx', 'Cancers (Basel) 2024;16(10):1850', 'Seno', 2024, '10.3390/cancers16101850'),
    39038521: ('Sher DJ, Avkshtol V, Moon D, Vo D, et al', 'Stereotactic Ablative Radiotherapy for T1 to T2 Glottic Larynx Cancer: Mature Results From the Phase 2 GLoTtic Larynx-SABR Trial', 'Int J Radiat Oncol Biol Phys 2025;121(1):137-144', 'Sher', 2025, '10.1016/j.ijrobp.2024.07.2147'),
    39101350: ('Barry E, Schmidt KL, Topf MC, Tassone P', 'Addressing the Neck: An NCDB Study of Clinically Node-Negative Supraglottic Squamous Cell Carcinoma', 'Otolaryngol Head Neck Surg 2024;171(5):1451-1461', 'Barry', 2024, '10.1002/ohn.932'),
    39323321: ('I Ghanem A, Gilbert M, Lin CH, Keller CE, et al', 'Treatment Outcomes in Patients with Carcinoma In Situ of the Larynx', 'Laryngoscope 2025;135(2):779-786', 'I Ghanem', 2025, '10.1002/lary.31786'),
    39362311: ("Sanguineti G, D'Urso P, Bottero M, Farneti A, et al", 'Stereotactic Radiation Therapy in 3 Fractions for T1 Glottic Cancer', 'Int J Radiat Oncol Biol Phys 2025;121(1):145-152', 'Sanguineti', 2025, '10.1016/j.ijrobp.2024.09.051'),
    39372873: ('Ambrosch P, Meuret S, Dietz A, Fazel A, et al', 'Transoral laser microsurgery for supraglottic carcinomas: results of a prospective multicenter trial (SUPRATOL)', 'Front Oncol 2024;14:1440024', 'Ambrosch', 2024, '10.3389/fonc.2024.1440024'),
    39403814: ('Qasem M, Qasem N, Kinshuck A, Milinis K', 'Long-Term Laryngeal Function and Quality of Life Following Treatment of Early Glottic Cancer: A Meta-Analysis', 'Otolaryngol Head Neck Surg 2025;172(2):375-385', 'Qasem', 2025, '10.1002/ohn.1011'),
    39656603: ('Guan L, Torres-Saavedra PA, Zhao X, Major MB, et al', 'Association between Locoregional Failure and NFE2L2/KEAP1/CUL3 Mutations in NRG/RTOG 9512: A Randomized Trial of Radiation Fractionation in T2N0 Glottic Cancer', 'Clin Cancer Res 2025;31(9):1615-1624', 'Guan', 2025, '10.1158/1078-0432.CCR-24-2334'),
    39797764: ('Vasudevan SS, Bryan E, Ericksen E, Alla A, et al', 'Transoral Laser Microsurgery Versus Radiotherapy for T1-T2 Glottic Cancer with Anterior Commissure Involvement: A Systematic Review and Meta-Analysis', 'Laryngoscope 2025;135(6):1861-1871', 'Vasudevan', 2025, '10.1002/lary.32005'),
    39941296: ('Sahafi P, Sadeghi R, Askari E, Sahebkari A, et al', 'Sentinel Node Biopsy in Laryngeal Cancer: A Systematic Review and Meta-Analysis', 'Diagnostics (Basel) 2025;15(3):366', 'Sahafi', 2025, '10.3390/diagnostics15030366'),
    40170367: ('Gundog M, Kiraz E', 'Ultra-Hypofractionated Radiotherapy for Early-Stage Glottic Cancer: Real-World Data From a Single Center', 'Head Neck 2025;47(9):2383-2391', 'Gundog', 2025, '10.1002/hed.28139'),
    40219709: ('Wen J, Liu C, Pan M, Li Y, et al', 'Bilateral Neck Dissection in cN0 Supraglottic Squamous Cell Carcinoma: Essential or Not?', 'Head Neck 2025;47(9):2431-2438', 'Wen', 2025, '10.1002/hed.28140'),
    40511531: ('Kahvecioglu A, Yazici G, Mohammadipour S, Yilmaz MT, et al', 'Does Anterior Commissure Involvement Matter for Early-Stage Glottic Cancer in the Intensity-Modulated Radiotherapy Era?', 'Head Neck 2025;47(11):2965-2972', 'Kahvecioglu', 2025, '10.1002/hed.28216'),
    40622110: ('Lyhne NM, Kjærgaard T, Tvedskov JF, Godballe C, et al', 'The DAHANCA 27 Phase II Study: Transoral Laser Microsurgery for T1aN0M0 Glottic Squamous Cell Carcinoma, a Comparison to Accelerated Radiotherapy', 'Head Neck 2025;47(12):3228-3236', 'Lyhne', 2025, '10.1002/hed.28225'),
    41037280: ('Treechairusame T, Dee EC, Cao C, Wu Y, et al', 'Partial vs Whole Laryngeal Radiotherapy for Clinical Stage T1-2N0M0/Tis Laryngeal Carcinoma', 'JAMA Otolaryngol Head Neck Surg 2025;151(11):1071-1079', 'Treechairusame', 2025, '10.1001/jamaoto.2025.3214'),
    41138858: ('Linden SML, Philippens MEP, Sher DJ, Sanders ME, et al', 'Risk of dysfunctional larynx after radiotherapy for early-stage glottic laryngeal cancer: A systematic review and meta-analysis', 'Radiother Oncol 2026;214:111226', 'Linden', 2026, '10.1016/j.radonc.2025.111226'),
    41520731: ('Elsharief MM, Hassouna AH, Shouman T, Mosallam A, et al', 'Single vocal cord irradiation (SVCI) vs whole laryngeal radiotherapy in the treatment of T1aN0 glottic cancer A prospective randomized trial', 'Radiother Oncol 2026;216:111376', 'Elsharief', 2026, '10.1016/j.radonc.2026.111376'),
    41772914: ('De Felice F, Passalacqua L, Sanguineti G', 'Prognostic Impact of Anterior Commissure Involvement on Treatment Failure in Early-Stage Glottic Carcinoma Treated With Definitive Radiotherapy: A Univariate and Multivariate Meta-Analysis', 'Head Neck 2026;48(5):1383-1390', 'De Felice', 2026, '10.1002/hed.70219'),
    41862714: ('Katano A, Ueno H, Minamitani M, Ito Y, et al', 'Definitive radiotherapy for early stage glottic cancer: a quarter-century of single-institution experience with long-term outcomes and late events', 'Eur Arch Otorhinolaryngol 2026;283(6):4021-4027', 'Katano', 2026, '10.1007/s00405-026-10176-1'),
    42167037: ('Ohkoshi A, Katagiri K, Kano S, Yagi K, et al', 'Treatment and prognosis of subglottic cancers: a 10-year, multicenter, retrospective study in northern Japan', 'Oral Oncol 2026;179:108021', 'Ohkoshi', 2026, '10.1016/j.oraloncology.2026.108021'),
    42245696: ('Mohamad I, Alotain I, Abu Taha S, Mukahal M, et al', 'Precise radiation, better airway preservation: vocal cord-only image-guided intensity-modulated radiation therapy for early-stage glottic cancer', 'Front Oncol 2026;16:1847970', 'Mohamad', 2026, '10.3389/fonc.2026.1847970'),
    42319407: ('Baidun AS, Gorissen YMHF, Hendriksma M, Gahrmann R, et al', 'Radiological risk factors for T2-T3 glottic carcinoma treated with (chemo)radiotherapy-a multicenter analysis', 'Eur Radiol 2026;36(11):8112-8122', 'Baidun', 2026, '10.1007/s00330-026-12704-3'),
    42321527: ('Hassid S, Van der Vorst S, Lawson G, Turner M, et al', 'TLM, TORS and RT in early supraglottic SCC: a meta-analysis of oncological and functional outcomes', 'J Robot Surg 2026;20(1):622', 'Hassid', 2026, '10.1007/s11701-026-03585-1'),
    42335575: ('Rodrigo JP, López F, Kowalski LP, Guntinas-Lichius O, et al', 'Elective neck dissection in clinically early stage (cT1-T2N0) supraglottic squamous cell carcinomas: a systematic review', 'Surg Oncol 2026;67:102484', 'Rodrigo', 2026, '10.1016/j.suronc.2026.102484'),
    42648578: ('Leeman JE, Droznin AD, Dwyer CD, Shin KY, et al', 'MRI-Guided Reduced-Volume Radiation Therapy for Early-Stage Glottic Cancer:A Prospective Phase 1 Trial With Quantification of Laryngeal Motion', 'Int J Radiat Oncol Biol Phys 2026:S0360-3016(26)04229-X', 'Leeman', 2026, '10.1016/j.ijrobp.2026.08.048'),
    42835259: ('Linden SML, Philippens MEP, Rijken JA, Brand E, et al', 'MR-guided ultra-hypofractionated radiotherapy for early-stage glottic cancer: A phase I feasibility study', 'Clin Transl Radiat Oncol 2027;62:101297', 'Linden', 2027, '10.1016/j.ctro.2026.101297'),
    42880162: ('Lechien JR, Vaira LA, Baudouin R, Guarino P, et al', 'Transoral robotic versus laser surgery for cT1-T3 supraglottic laryngeal cancers: a systematic review and meta-analysis of comparative and non-comparative studies', 'Oral Oncol 2026;182:108172', 'Lechien', 2026, '10.1016/j.oraloncology.2026.108172'),
}

L = "Head_&_Neck/Larynx/Glottis"
SG = "Head_&_Neck/Larynx/Supraglottis"
SB = "Head_&_Neck/Larynx/Subglottis"


def C(pmid):
    """Citation of a paper read in PubMed, with its links."""
    au, title, src, first, year, doi = CIT[pmid]
    return f"{au}. {title}{'' if title.endswith('?') else '.'} {src}." + sp(PL(title, first, year, pmid=pmid, doi=doi or None))


def P(*pmids, pmc=()):
    out = [(f"PubMed abstract {i}" if len(pmids) > 1 else "PubMed abstract", f"https://pubmed.ncbi.nlm.nih.gov/{i}/") for i in pmids]
    return out + [(f"PMC full text {x}", f"https://pmc.ncbi.nlm.nih.gov/articles/{x}/") for x in pmc]


# ====================================================================== GLOTTIS: surgery vs RT
FINN = E("Finnish trial (Aaltonen, Pakkanen)", "CO2 laser surgery vs whole-larynx RT 66 Gy in 2-Gy fractions, men with T1a glottic cancer", [
    "Randomised, multicentre; 60 patients in the voice report (32 laser, 28 RT), 56 in the survival report (31 laser, 25 RT). Main outcome: voice quality (GRBAS expert rating, videostroboscopy, self-rating) at 6 and 24 months.",
    C(25304787), C(35164976),
    "Voice: overall quality rated similar; more breathiness and a wider glottal gap after laser; less hoarseness-related inconvenience in daily life 2 years after RT. Three local recurrences in each group within 2 years.",
    ("5-year results, laser vs RT:", [
        "OS 87% vs 92%, disease-specific survival 97% vs 100%, recurrence-free survival 81% vs 88%; none associated with treatment in the log-rank test.",
        "Larynx preserved 97% vs 92%, p=0.575.",
    ]),
    "Conclusion: oncological results were similar; the authors suggest RT where demands on the voice are high. The trial is small and was not powered for control or survival.",
], read=P(25304787, 35164976), tags=[ABS])

COCH = E("Cochrane review 2014 (Warner)", "RT vs open surgery vs endolaryngeal surgery, early glottic cancer", [
    "Systematic review, last search 18 September 2014. One eligible randomised trial: open surgery vs RT, 234 patients, high risk of bias. No later update was found up to December 2026.",
    C(25503538),
    ("Outcomes of that trial, RT vs surgery:", [
        "5-year survival T1 91.7% vs 100%, T2 88.8% vs 97.4%; no significant difference.",
        "5-year disease-free survival T1 71.1% vs 100%; T2 60.1% vs 78.7%, p=0.036 (one-sided; not significant with a two-sided test according to the review).",
    ]),
    "No data on side effects, voice, quality of life or cost. Several laser vs RT trials had closed early for poor recruitment.",
    "Trial: " + C(2200195) + " Its English abstract reports 269 patients with stage I-II laryngeal cancer (1979-1987): surgery 76, RT 129, RT plus prospidine 64; relapse 11.8%, 21.4% and 23.4%.",
    "Conclusion: interpretation is limited by doubts about the adequacy of the treatments and the reporting.",
], read=P(25503538, 2200195) + [("Cochrane summary page", "https://www.cochrane.org/evidence/CD002027_radiotherapy-versus-open-surgery-versus-endolaryngeal-surgery-or-without-laser-early-larynx-cancer")], tags=["Systematic review", ABS])

HINTZ = E("Randomised trial 1971-1975 (Hintz)", "primary RT vs primary surgery; oral cavity, glottic and supraglottic cancer", [
    "Randomised 1971-1975, 100 patients over all sites.",
    C(113626),
    "T1-T2 glottic lesions: local control 76% with RT vs 100% with surgery (p=0.32), and 82% vs 100% after salvage (p=0.52). Supraglottic lesions: local control and survival similar.",
    "Function: successful RT gave better swallowing than, and voice equivalent to, conservation laryngectomy for early glottic lesions.",
], read=P(113626), tags=[ABS])

EASTER = E("EaStER and VoiceS (Switzerland; NCT04057209)", "laser or endoscopic excision vs RT, early glottic cancer", [
    "EaStER was a feasibility study that did not recruit well. A qualitative study at three centres found lack of equipoise, disagreement on the primary outcome, unexplored patient preferences and logistics as the reasons.",
    C(23334205),
    "VoiceS: randomised phase III, unilateral Tis-T1a, laser cordectomy vs single-vocal-cord RT; 34 patients planned; primary endpoint Voice Handicap Index at 6-24 months.",
    C(36303192),
    "Status of VoiceS on ClinicalTrials.gov: recruiting, primary completion November 2030, no results.",
], read=P(23334205, 36303192) + [("ClinicalTrials.gov NCT04057209", "https://clinicaltrials.gov/study/NCT04057209")], tags=["No results yet"])

DAH27 = E("DAHANCA 27 (Denmark)", "laser surgery for selected T1a glottic cancer vs a national cohort treated with accelerated RT (66 Gy, 6 fractions a week)", [
    "Prospective phase II of laser surgery 2012-2016 (n=94) compared with 534 patients given RT in 2003-2012; not randomised.",
    C(40622110),
    "Failure in 10/94 vs 36/534, leading to 1 and 23 laryngectomies. 5-year laryngectomy-free disease-specific survival 97.9% vs 94.6%, HR 0.37 (95% CI 0.09-1.54).",
    "Of 119 patients having laser surgery, 25 (21%) had both laser and RT and are not in the laser cohort. Tumours were on average larger in the RT cohort.",
    "Conclusion: disease control comparable to accelerated RT in selected patients.",
], read=P(40622110, pmc=["PMC12617492"]), tags=["Phase II vs historical cohort"])

ONCMA = E("Laser surgery vs RT: meta-analyses of tumour outcome", "almost entirely retrospective, non-randomised comparisons; selection by tumour size and surgical access is likely", [
    ("T1a or T1 disease:", [
        C(31481120) + " 16 studies, T1. Odds ratios favour laser for OS 1.52 (95% CI 1.07-2.14), disease-specific survival 2.70 (1.32-5.54) and larynx preservation 6.31 (3.77-10.56); local control no difference, 1.19 (0.79-1.81).",
        C(30093659) + " Tis-T1a. Local recurrence 10.6% after laser vs 12.9% after RT, p=0.65; total laryngectomy 1.8% vs 11.8%, p&lt;0.001; OS and disease-specific survival better with laser (p=0.05 and p=0.04).",
        C(27966051) + " 11 studies, T1. OS (p=0.04) and larynx preservation better with laser; local control no difference (p=0.91).",
        C(28737100) + " 9 studies, T1a. Larynx preservation OR 3.86 (1.47-10.13) for laser; local control, OS and disease-specific survival no difference.",
        C(35768699) + " SEER, 2101 patients with T1a: laser alone vs RT alone, OS HR 0.77 (0.61-0.98) and cancer-specific survival HR 0.26 (0.12-0.59); pooled with nine studies, OS OR 1.84 (1.36-2.50).",
    ]),
    ("Early glottic cancer, mixed T1-T2:", [
        C(30523564) + " 18 studies, 2480 patients. Larynx preservation OR 3.852 (1.922-7.721) and OS OR 1.388 (1.063-1.811) for laser; local control OR 1.186 (0.759-1.854).",
        C(37758965) + " 11 studies, 1053 patients. Points the other way: local control worse after laser (OR 3.14, 1.52-6.48), but fewer second primary tumours (OR 0.30, 0.15-0.61).",
    ]),
    "Reading: local control is mostly equal; the larynx is kept more often when laser comes first, because RT stays available as salvage. The survival differences are open to selection bias; no adequately sized randomised trial exists.",
], read=P(31481120, 27966051, 28737100, 35768699, 30523564, 37758965, 30093659, pmc=["PMC6085327"]), tags=[META])

T1BT2 = E("T1b and T2: systematic reviews by treatment", "RT vs laser vs open partial laryngectomy; case series, no direct comparison", [
    C(28929221) + " T1b, 52 studies, 2360 patients: disease-free survival RT 87% (95% CI 85-89), open surgery 83% (78-89), laser 77% (69-83); no significant survival difference.",
    C(27863075) + " T2, 59 studies: weighted 5-year local control RT 75.81% (3191 patients) vs laser 77.26% (1156 patients); T2b worse than T2a with either treatment.",
    C(32511005) + " T2: 5-year local control RT 75.6%, laser 75.4%, open surgery 94.4%; larynx preservation 82.4%, 86.9% and 95.8%.",
], read=P(28929221, 27863075, 32511005), tags=["Systematic review", ABS])

VOICEMA = E("Laser surgery vs RT: meta-analyses of voice", "early glottic cancer; mostly retrospective studies", [
    C(25837666) + " T1, 8 cohorts, 362 patients: Voice Handicap Index no different, mean difference -5.52 (95% CI -11.40 to 0.36).",
    C(28496338) + " T1a, 14 studies including the Finnish trial: longer maximum phonation time and lower fundamental frequency after RT; Voice Handicap Index, jitter and shimmer no different.",
    C(30959580) + " 15 studies, 744 patients: grade, asthenia, jitter, shimmer and noise-to-harmonic ratio better after RT; roughness, breathiness and strain no different.",
    C(38579506) + " 12 studies: no difference in acoustic measures except shimmer, which favoured RT.",
    C(39403814) + " T1-T2, search to April 2024: GRBAS, Voice Handicap Index-30 and fundamental frequency no different; jitter and shimmer better after laser; serious risk of bias.",
    "Reading: patient-reported voice is comparable; acoustic measures conflict between reviews.",
], read=P(25837666, 28496338, 30959580, 38579506, 39403814), tags=[META, ABS])

SURGRCT = E("Randomised trials of endoscopic technique", "patients having transoral surgery for early glottic cancer; no RT arm", [
    "Narrow-band imaging: " + C(36821814) + " 113 patients; positive margins 31/56 with white light vs 16/57 with narrow-band imaging, p=0.002; recurrence-free survival at 18 months 84% vs 96%, p=0.02, and at the end of the study 71% vs 83%, p=0.08.",
    "Plasma ablation: " + C(30519577) + " 131 patients, T1a; 3-year OS plasma ablation 94% vs CO2 laser 96%, p=0.58; voice recovery better after plasma ablation.",
    "KTP vs CO2 laser: " + C(31828820) + " 24 patients; all disease-free after 4 years; voice scores improved equally. " + C(30702173) + " 20 patients; lower Voice Handicap Index with KTP from week 9.",
    "Hyaluronic acid injection during laser surgery: " + C(35317850) + " 20 patients; no voice benefit.",
], read=P(36821814, 30519577, 31828820, 30702173, 35317850), tags=[ABS])

# ====================================================================== outcomes
SERIES = E("Large radiotherapy series", "definitive RT, T1-T2N0 glottic cancer", [
    "585 patients 1964-2006, median follow-up of survivors 12 years: " + C(20153124) + " 5-year local control T1a 94%, T1b 93%, T2a 80%, T2b 70%; worse with overall time above 41 days (p=0.001) and poor differentiation (p=0.016). Neck failure 4%, isolated in 1%. Severe or fatal complications 1.7%.",
    "1050 patients, median follow-up 90 months: " + C(23731781) + " Local control 85% at 5 and 82% at 10 years, regional control 99% and 98%, OS 81% and 61%. T2 disease, smoking after RT and conventional fractionation went with worse local control. Voice Handicap Index improved from 37 to 18 at 48 months.",
    "Christie and Royal Marsden, 200 patients with T1, 50-52.5 Gy in 16 fractions over 3 weeks: " + C(12972304) + " 5-year local control 93%, 96% with salvage; one severe late complication.",
    "257 patients over 25 years: " + C(41862714) + " 5-year local control stage I 89.6%, stage II 82.0%; grade 3 or worse late events 1.9% at 5 and 4.6% at 10 years, mostly vascular.",
], read=P(20153124, 23731781, 12972304, 41862714), tags=[RETRO, ABS])

DYSF = E("Laryngeal function and stroke after RT", "late harm of definitive RT, early glottic cancer", [
    "Meta-analysis of dysfunctional larynx (tracheostomy or laryngectomy without recurrence): " + C(41138858) + " 49 studies, 7033 patients, search to September 2025: pooled incidence 0.3%; below 1% also with moderate and ultra-hypofractionation.",
    "SEER, fatal stroke: " + C(23595858) + " 15-year cumulative incidence 2.8% (95% CI 2.3-3.4) after RT vs 1.5% (0.8-2.3) after surgery, p=0.024; adjusted HR 1.75 (1.04-2.96).",
    "Not all series are this favourable: in a two-centre cohort (247 patients) tracheostomy for oedema without recurrence was needed in 14.2% after whole-larynx RT and 0% after vocal-cord-only RT (p&lt;0.001). 3-year local failure 11.6% vs 7.6%, p=0.18. " + C(42245696),
], read=P(41138858, 23595858, 42245696), tags=[META, REG, RETRO, ABS])

# ====================================================================== carcinoma in situ
CISB = [
    E("Mendenhall 2020 (update of the U Florida series on this page)", "once-daily RT, glottic carcinoma in situ", [
        "50 patients, 28 with recurrent or persistent disease after resection; median 63.0 Gy at 2.25 Gy per fraction; median follow-up 9.6 years.",
        C(32808375),
        "5-year local control 91%, ultimate local control 100%, ultimate local control with the larynx preserved 93%, OS 81%. Five local recurrences. No severe complication.",
    ], read=P(32808375), tags=[RETRO, ABS]),
    E("Ghanem 2025", "first-line RT vs other treatment, laryngeal carcinoma in situ", [
        "85 patients 2001-2021 (42 RT, 43 other); median follow-up 4.8 years.",
        C(39323321),
        "5-year recurrence-free survival 90.6% (95% CI 80.9-100) with RT vs 27.5% (16.4-48.2), p&lt;0.001. OS and invasion-free survival similar.",
        "5-year laryngectomy-free survival was worse with first-line RT, 82% (68-99) vs 98% (93-100), p=0.013. All 35 recurrences were cured by second-line treatment, 12 of them with RT.",
    ], read=P(39323321), tags=[RETRO, ABS]),
    E("SEER 1988-2012 (Khaja) and Notre-Dame Hospital (Charbonneau)", "carcinoma in situ, population data and an RT series", [
        C(26481178) + " Of 3738 patients with glottic carcinoma in situ, 5.4% went on to invasive glottic cancer, more often after surgery alone than after RT or both. Survival did not change over the period.",
        C(19128595) + " 61 patients, RT only; local control 96% at 2 and 94% at 5 years; no severe complication.",
    ], read=P(26481178, 19128595), tags=[REG, RETRO, ABS]),
]

# ====================================================================== fractionation meta-analyses
FXMA = [
    E("Sapienza 2019", "altered (hypo- or hyperfractionated) vs conventional RT, Tis-T2 glottic cancer", [
        "Meta-analysis of 11 studies, 1762 patients: 4 randomised trials and 7 retrospective comparisons.",
        C(31109700),
        ("Local failure:", [
            "Randomised trials: HR 0.62 (95% CI 0.46-0.82), p=0.0009. Retrospective studies: HR 0.40 (0.24-0.66), p=0.0003.",
            "Hypofractionation HR 0.55 (0.33-0.91), p=0.02; hyperfractionation HR 0.65 (0.43-0.97), p=0.03.",
            "Studies with mostly T2 disease: HR 0.60 (0.30-1.20), p=0.15.",
        ]),
        "Conclusion: both forms of altered fractionation improve local control, also with anterior commissure involvement; the benefit is not proven for T2.",
    ], read=P(31109700), tags=[META, ABS]),
    E("Benson 2020", "moderate hypofractionation vs conventional fractionation, early laryngeal cancer", [
        "Meta-analysis of five prospective trials, 1153 patients.",
        C(32377855),
        "Local control better with hypofractionation: OR 0.55 (95% CI 0.13-0.85, as printed). OS no different: HR 1.09 (0.69-1.71).",
        "Acute mucositis grade 2 or higher more frequent: OR 1.54 (1.12-2.11); late toxicity and acute skin toxicity not increased.",
        "Conclusion: the authors regard moderate hypofractionation as the new standard.",
    ], read=P(32377855), tags=[META, ABS]),
]

# ====================================================================== fractionation RCTs
JCOG = E("JCOG0701 (Japan; UMIN000000819), with long-term report", "2.4 Gy vs 2 Gy per fraction, T1-T2N0 glottic cancer", [
    "Randomised phase III non-inferiority trial, 32 institutions, 2007-2013, 370 patients: standard 66-70 Gy in 33-35 fractions (n=184) vs accelerated 60-64.8 Gy in 25-27 fractions (n=186). Primary endpoint: 3-year PFS, margin 5%.",
    C(29401241), C(37414261),
    ("Outcomes, standard vs accelerated:", [
        "3-year PFS 79.9% (95% CI 73.4-85.4) vs 81.7% (75.4-87.0); difference 1.8% (91% CI -5.1 to 8.8), one-sided p=0.047 against a limit of 0.045, so non-inferiority was narrowly missed.",
        "3-year local failure 15.9% vs 10.3%.",
        "Median follow-up 7.1 years: PFS 76.2% vs 78.2% at 5 years and 72.7% vs 74.8% at 7 years, p=0.44. OS 92.7% vs 89.6% and 90.8% vs 86.5%, p=0.92.",
    ]),
    "Toxicity: grade 3-4 acute 12.4% vs 11.5%, late 1.1% vs 0.5%. Late events at 8 years 11.9% vs 7.4%, HR 0.53 (0.28-1.01), p=0.06; brain ischaemia grade 2 or higher 4.1% vs 1.1%, p=0.098.",
    "Conclusion: efficacy and toxicity are similar and the shorter course is an option.",
], read=P(29401241, 37414261), tags=[ABS])

KROG = E("KROG-0201 (Korea)", "2.25 Gy vs 2 Gy per fraction, T1-T2 glottic cancer", [
    "Randomised, closed early for poor accrual (156 of 282 planned): 66 Gy in 33 (T1) or 70 Gy in 35 fractions (T2), n=82, vs 63 Gy in 28 (T1) or 67.5 Gy in 30 fractions (T2), n=74. Primary endpoint: local PFS. Median follow-up 67 months.",
    C(24161568),
    "5-year local PFS 77.8% with 2 Gy vs 88.5% with 2.25 Gy (HR 1.55 as printed, p=0.213). T1a, exploratory: 76.7% vs 93.0% (HR 3.65, p=0.056). Toxicity no different.",
    "Conclusion: hypofractionation is at least not inferior and can be offered; the trial was underpowered.",
], read=P(24161568), tags=[ABS])

RT9512 = E("RTOG 9512 (USA; NCT00002727), final report", "hyperfractionation vs standard fractionation, T2N0 glottic cancer", [
    "Randomised phase III, April 1996 - July 2003, 250 patients, 239 analysed (120 hyperfractionated, 119 standard): 79.2 Gy in 66 fractions of 1.2 Gy twice daily vs 70 Gy in 35 fractions. Primary endpoint: 5-year local control. Median follow-up of survivors 7.9 years. These figures replace the 2006 congress abstract described on this page.",
    C(25035199),
    ("5-year outcomes, hyperfractionated vs standard:", [
        "Local control 78% vs 70%, HR 0.70, p=0.14.",
        "Locoregional control 73% vs 67%, HR 0.77, p=0.26.",
        "Disease-free survival 49% vs 40%, HR 0.79, p=0.13. OS 72% vs 63%, HR 0.82, p=0.29.",
        "Impaired mobility (T2b) vs T2a, both arms: locoregional control 63.3% vs 74.1% (HR 1.65, 95% CI 1.05-2.59); OS 50.0% vs 77.5% (HR 2.06, 1.43-2.97).",
    ]),
    "Toxicity: acute grade 3 or higher 33.3% vs 22.7%, p=0.084; late grade 3-4 at 5 years 8.5% in both arms.",
    "Conclusion: a modest, non-significant gain in local control; T2b carries a worse prognosis.",
    "Biomarker study: " + C(39656603) + " 119 patients sequenced; NFE2L2/KEAP1/CUL3 mutation in 16.0%; local failure HR 3.50 (95% CI 1.56-7.89), locoregional failure HR 3.80 (1.80-8.03).",
], read=P(25035199, 39656603, pmc=["PMC4709016"]))

DAH6 = E("DAHANCA 6, glottic cancer (Denmark)", "six vs five fractions a week to the same total dose, all stages of glottic cancer", [
    "Randomised phase III, 694 patients; median treatment time 38 vs 46 days. Primary endpoint: locoregional failure. Median follow-up 14.5 years.",
    C(26255764),
    ("Outcomes, six vs five fractions a week:", [
        "Locoregional failure 21.6% vs 29.3%, HR 0.72 (95% CI 0.53-0.97), p=0.04.",
        "T1-T2: HR 0.60 (0.41-0.89). Well differentiated tumours: HR 0.42 (0.23-0.75).",
        "Laryngectomy: HR 0.72 (0.50-1.04). Disease-specific death, event-free survival and OS no different.",
    ]),
    "Toxicity: more severe acute mucositis; late morbidity comparable. New primary tumours in 22.5%.",
    "Conclusion: moderate acceleration improves locoregional control in glottic cancer. The combined DAHANCA 6 and 7 trial is covered under " + hn("Altered_Fractionation", "altered fractionation") + ".",
], read=P(26255764), tags=[ABS])

POL = E("Multicentre trial by Hliniak", "66 Gy in 38 vs 45 days, T1-T3N0 glottic and supraglottic cancer", [
    "Randomised phase III, May 1995 - December 1998, 395 patients; 33 fractions in both arms, with two fractions every Thursday in the accelerated arm.",
    C(11830307),
    "Locoregional control no different (p=0.37); the gain was estimated at 3-5% and was not significant.",
    "Toxicity: worse acute reactions with acceleration, more pain on swallowing at 8 weeks (p=0.027); at 4 months only skin telangiectasia differed (p=0.001).",
], read=P(11830307), tags=[ABS])

IND = E("Kachhwaha 2021", "55 Gy in 20 fractions vs 66 Gy in 33 fractions, T1-T2N0 glottic cancer", [
    "Randomised, 50 patients.",
    C(34916384),
    "3-year disease-free survival 88% vs 80%, 3-year OS 88% vs 80% (not significant); complete response 100% vs 96%.",
    "Conclusion: the authors favour the short schedule; the trial is too small to compare control.",
], read=P(34916384), tags=[ABS])

CHART = E("CHART, laryngeal subgroup", "54 Gy in 36 fractions over 12 days vs 66 Gy in 33 fractions over 6.5 weeks; early T1N0 tumours generally excluded", [
    "Randomised 3:2, 918 patients with head and neck cancer.",
    C(9288840),
    "In the larynx, the benefit of CHART tended to rise with T stage (p=0.002); overall tumour control was the same. More on the page " + hn("Altered_Fractionation", "altered fractionation") + ".",
], read=P(9288840), tags=[ABS])

# ====================================================================== retrospective fractionation
NCDBFX = E("US National Cancer Database: fraction size", "hypofractionated vs conventionally fractionated RT; not randomised", [
    C(28521361) + " T1-T2N0, 2004-2013, 10,212 patients: 5-year OS 77.1% (95% CI 75.2-78.8) with 2.25 Gy vs 73.5% (72.1-74.8) with 2 Gy; adjusted HR 0.89 (0.81-0.98), p=0.02. Use of 2.25 Gy rose from 22.1% to 58.0%.",
    C(28721883) + " Tis-T2N0, 10,539 patients: adjusted HR for death 0.90 (0.83-0.97), p=0.008; T1 0.90 (0.81-0.99), T2 0.88 (0.76-1.02).",
    C(28797446) + " T2N0, 3333 patients: HR for death 0.84 (0.73-0.97) with hypofractionation and 0.74 (0.56-0.99) with hyperfractionation, vs conventional.",
    "The registry holds no data on local control or cause of death.",
], read=P(28521361, 28721883, 28797446), tags=[REG, ABS])

UK20 = E("55 Gy in 20 fractions (Ermis 2015) and T2 comparison (Kovarik 2023)", "moderate hypofractionation at 2.75 Gy", [
    C(26395876) + " 132 patients, median follow-up 72 months: 5-year local control T1a 91.8%, T1b 81.6%, T2 80.9%; regional control 95.4%; one tracheostomy for a non-functioning larynx.",
    C(36714891) + " T2N0, 19 patients at 55 Gy in 20 vs 58 at 63-65 Gy in 30 fractions: no significant difference in disease-free survival (p=0.874), local control (p=0.274) or OS (p=0.532).",
], read=P(26395876, 36714891), tags=[RETRO, ABS])

WEEKLY = E("Very large fractions once a week (Harrison 1988)", "5.5-6.6 Gy weekly vs 2 Gy daily, both over about 6 weeks, Tis-T2", [
    "Retrospective, 197 patients (66 weekly, 131 daily).",
    C(3403317),
    "Serious complications more frequent with weekly treatment (p&lt;0.001); in Tis-T1 more failures (p=0.06) and worse laryngectomy- or tracheostomy-free survival (p=0.008).",
], read=P(3403317), tags=[RETRO, ABS])

# ====================================================================== field size
SVCIRCT = E("National Cancer Institute, Egypt (Elsharief; NCT05679856)", "single-vocal-cord RT vs whole-larynx RT, T1aN0", [
    "Randomised phase II, 57 patients: vocal cord 58.08 Gy in 16 fractions (n=29) vs whole larynx 63 Gy in 28 fractions (n=28). Primary endpoint: Voice Handicap Index.",
    C(41520731),
    ("Outcomes, vocal cord vs whole larynx:", [
        "Median Voice Handicap Index 4 vs 22 at 2 months and 0 vs 21 at 1 year (lower is better), reported as significant.",
        "2-year local control 100% vs 96%, no significant difference.",
        "No grade 3-4 toxicity in either arm; lower doses to organs at risk with vocal-cord RT.",
    ]),
    "Conclusion: better voice with comparable control. The trial is too small to prove equal control, and ClinicalTrials.gov lists local control as the primary endpoint.",
], read=P(41520731) + [("ClinicalTrials.gov NCT05679856", "https://clinicaltrials.gov/study/NCT05679856")], tags=[RP2, ABS])

VOCAL = E("VOCAL (Canada, USA; NCT03759431)", "vocal-cord-only vs complete-larynx RT, T1a-bN0", [
    "Randomised (3:1) Bayesian phase II, 155 patients. Primary endpoint: 2-year local control, tested for non-inferiority.",
    C(33888069),
    "Status on ClinicalTrials.gov: active, not recruiting; primary completion December 2026. No results were found up to December 2026.",
], read=P(33888069) + [("ClinicalTrials.gov NCT03759431", "https://clinicaltrials.gov/study/NCT03759431")], tags=["No results yet"])

SVCISER = E("Vocal-cord-only RT: series", "partial-larynx or single-cord targets, image-guided", [
    "Single vocal cord: " + C(35276637) + " 111 patients, 58.08 Gy in 16 fractions, median follow-up 41 months: 5-year local control 97.1%, laryngectomy-free survival 98.1%; late grade 3 toxicity 6.5%, including radionecrosis in 4.5%. First report, with better voice than a whole-larynx control group: " + C(26264629),
    "Utrecht: " + C(36881167) + " 93 patients T1a-T2: local control T1a 100%, T1b 97%, T2 77%; smoking during RT was a risk factor for local recurrence (HR 9.2, 95% CI 2.2-38.3).",
    "T1a: " + C(31854475) + " 34 patients: 5-year local control 96.8%.",
    "Partial vs whole larynx: " + C(41037280) + " 57 partial- vs 176 whole-larynx RT: 3-year locoregional control 85.4% vs 90.8% (difference -5.4%, 95% CI -13.5 to 6.9), and 66.7% vs 85.1% in T2; less acute dysphagia with partial RT, 73.7% vs 92.6%. No failure in the opposite cord.",
    "Reading: results are strong in T1a; T2 is less certain.",
], read=P(35276637, 26264629, 31854475, 41037280, 36881167, pmc=["PMC10220095"]), tags=[RETRO])

SBRT = [
    E("Phase I and phase II LT-SABR (Sher; NCT01984502, NCT03548285)", "5-16 fractions to the tumour with a small margin, Tis-T2", [
        "Phase I: " + C(30880269) + " 29 patients: 50 Gy in 15, 45 Gy in 10, then 42.5 Gy in 5 fractions. Two dose-limiting toxicities, both in active smokers (one with laryngeal necrosis); five local recurrences, none at 42.5 Gy in 5 fractions. Early report: " + C(28253270),
        "Phase II: " + C(39038521) + " 25 patients: 42.5 Gy in 5 fractions twice weekly (n=21; no active smokers, target below 10 cc) or 58.08 Gy in 16 fractions (n=4). Median follow-up 3.7 years.",
        "Phase II result: 2-year local failure 8% (90% CI 3-24), within the wide non-inferiority limit of 25%. No grade 3 or higher toxicity in disease-free patients. Median Voice Handicap Index 57 at baseline, 4 at 6 months and 5 at 24 months.",
    ], read=P(30880269, 28253270, 39038521, pmc=["PMC12147862"]), tags=[SA2]),
    E("Phase I-II by Sanguineti", "36 Gy in 3 fractions to the involved third of the cord, T1", [
        "Prospective, 33 of 75 planned patients; accrual was stopped for late toxicity. Median follow-up 51.5 months.",
        C(39362311),
        "4-year local control 100%. Soft tissue (n=4) or cartilage (n=2) necrosis in 18.2%, five of the six in patients who kept smoking and/or had recent COVID; all soft tissue events healed.",
        "Conclusion: a lower dose and better patient selection are needed.",
    ], read=P(39362311), tags=[SA2, ABS]),
    E("Phase I by Yu and Kang", "59.5 Gy in 17, then 55 Gy in 11 fractions with a simultaneous integrated boost, T1-T2", [
        "13 patients; closed early.",
        C(30880271), C(29756264),
        "Grade 3 laryngeal inflammation in 2 patients (33.3%) at 55 Gy in 11 fractions, one needing supraglottic laryngectomy for arytenoid necrosis; none at 59.5 Gy in 17.",
        "Conclusion: this approach, which also gave 40.7 Gy to the rest of the larynx, was judged not feasible.",
    ], read=P(30880271, 29756264), tags=["Phase I", ABS]),
    E("Two-institution pooled analysis (UTSW and IRE), ASTRO 2026", "SABR in 3 or 5 fractions, Tis-T2N0", [
        "Patient-level pooling of 87 patients (83% from prospective trials), median follow-up 5.0 years: 42.5 Gy in 5 or 36/30 or 30/27 Gy in 3 fractions.",
        "Young S, Moon DH, Liao CY, et al. Abstract 1239, ASTRO Annual Meeting, September 2026. " + a("https://amportal.astro.org/sessions/qp-40-22901/stereotactic-ablative-radiotherapy-sabr-for-early-stage-glottic-cancer-a-multi-institutional-112397", "ASTRO abstract"),
        "5-year local recurrence 2.6%, OS 92%, larynx preservation 100%. Late necrosis in 11.5%: 33% in patients who smoked after treatment vs 6.9% in others, p=0.012; 90% resolved.",
        "Conclusion: excellent control, but caution in active smokers.",
    ], read=[("ASTRO 2026 abstract", "https://amportal.astro.org/sessions/qp-40-22901/stereotactic-ablative-radiotherapy-sabr-for-early-stage-glottic-cancer-a-multi-institutional-112397")], tags=[CONG]),
    E("Other ultra-hypofractionated and MR-guided data", "small target volumes", [
        "Single-cord RT: " + C(40170367) + " 22 unfit patients, 35-42.5 Gy in 5 fractions: 5-year local control 94.7%; chondronecrosis and soft tissue necrosis in one patient each, with more events needing surgery when the PTV D98 was above 41.08 Gy.",
        "Phase I, 0.35-T MR-guided and gated: " + C(42648578) + " 42.5 Gy in 5 or 58.08 Gy in 16 fractions; no grade 3 toxicity; two locoregional failures, both after 42.5 Gy, at a median of 10.9 months on study.",
        "Utrecht phase I, 5 x 8.5 Gy on a 1.5-T MR linac: " + C(42835259) + " Protocol only, 20 patients planned, active smokers excluded.",
    ], read=P(40170367, 42648578, 42835259), tags=["Phase I", RETRO, ABS]),
]

IMRT = [
    E("IMRT vs conventional technique: meta-analysis (Razavian 2023)", "early glottic cancer", [
        "15 studies (14 retrospective), 2083 patients, 873 treated with IMRT.",
        C(37150263),
        "After IMRT, local failure 6.3% at 3 years (95% CI 2.2-10.3) and 9.0% at 5 years (4.4-13.5); regional failure 1.5% (0.5-2.5). Where both techniques were reported, no significant difference in local (p=0.12) or regional failure (p=0.58).",
        "Conclusion: control looks similar, but prospective studies are needed.",
    ], read=P(37150263), tags=[META, ABS]),
    E("Phase II by Chatterjee: a warning on carotid-sparing IMRT", "helical tomotherapy, 55 Gy in 20 fractions, early glottic cancer", [
        "18 patients compared with 41 consecutive patients treated without carotid sparing.",
        C(31704170),
        "5-year local recurrence-free survival 75.1% (95% CI 56.6-99.7) vs 97.1% (91.8-100), p=0.01; all four recurrences were centred in the anterior larynx. No difference in carotid wall thickness vs a control group up to 36 months.",
        "Conclusion: safety was not shown; interplay between rotational delivery and laryngeal motion is a suspected cause.",
    ], read=P(31704170), tags=[SA2, ABS]),
    E("IMRT series and registries", "carotid-sparing or partial-larynx IMRT", [
        "Turkey, 201 patients: " + C(35596585) + " 3-year local control 94.7%, median follow-up 31 months; late grade 3-4 laryngeal oedema in 3 patients.",
        "330 patients: " + C(25958831) + " 3-year local control 88% with carotid sparing vs 89% conventional, p=0.938.",
        "T1, 215 patients: " + C(30756394) + " 3-year locoregional control 97% with IMRT vs 94%, p=0.4; stroke 0 vs 4 patients.",
        "T2N0, partial-larynx IMRT, 139 patients: " + C(29730062) + " matching on the larynx rather than bone (HR for local failure 0.40, p=0.019) and 66-70 Gy in 33-35 rather than 60 Gy in 25 fractions (HR 0.34, p=0.012) were associated with better local control.",
        "Registries disagree: NCDB, " + C(31842271) + " OS no different (HR 1.08, 95% CI 0.93-1.26); SEER-Medicare, " + C(34382714) + " cancer-specific survival better with 3D conformal RT (HR 0.38, 0.22-0.65), OS no different.",
    ], read=P(35596585, 25958831, 30756394, 29730062, 31842271, 34382714), tags=[RETRO, REG, ABS]),
]

# ====================================================================== specific situations
AC = E("Anterior commissure involvement", "meta-analyses and recent series", [
    "T1, any treatment: " + C(31721216) + " 5-year local control 12% lower with involvement (95% CI 8-16), p&lt;0.0001.",
    "RT, Tis-T2: " + C(41772914) + " 9 studies, 2527 patients: local recurrence OR 1.61 (1.15-2.26), p=0.006 in univariate analysis; no longer significant after adjustment (OR 1.05-1.43), when only T substage remained significant.",
    "Laser, Tis-T2: " + C(33316724) + " 20 studies: local recurrence RR 2.39 (1.99-2.86); larynx preservation slightly lower, RR 0.97 (0.94-1.00); 5-year OS no different.",
    "Laser vs RT with involvement, T1-T2: " + C(39797764) + " 40 studies, 2666 patients: 5-year local control 77.2% with laser vs 71.6% with RT, but 76.8% vs 78.4% in studies from 2013-2024; larynx preservation 93% (90.6-94.8) vs 87.6% (82.8-91.2). Indirect comparison.",
    "IMRT era: " + C(40511531) + " 154 patients: involvement lowered 5-year local recurrence-free survival with 2D or 3D RT (71% vs 90%, p=0.03) but not with IMRT (81% vs 77%, p=0.13). Hyperfractionation, 74.4 Gy in 62 fractions: " + C(38791929) + " 10-year local control T1b 88%, T2 81%.",
], read=P(31721216, 41772914, 33316724, 39797764, 40511531, 38791929), tags=[META, RETRO, ABS])

RISK = E("Risk factors for failure after RT, smoking and haemoglobin", "early glottic cancer", [
    "Meta-analysis: " + C(27865377) + " 27 studies. Higher risk of local failure in men and with low haemoglobin, T2 stage, anterior commissure involvement, bulky or larger tumours and tobacco use during or after RT (all p&lt;0.001).",
    "549 patients with T1a: " + C(23797970) + " Continued smoking was the only independent factor for worse local control (p=0.001); also more second primary tumours and worse OS and voice.",
    "103 patients, smoking checked by exhaled carbon monoxide: " + C(33406970) + " 2-year local recurrence 5.3% with complete cessation, 13.7% with incomplete and 21.2% with no cessation; adjusted HR 16.5 for no vs complete cessation (p&lt;0.05). The groups came from successive periods.",
], read=P(27865377, 23797970, 33406970), tags=[META, RETRO, ABS])

MOB = E("T2 with impaired cord mobility (T2b)", "RT alone, meta-analysis", [
    C(19451470),
    "21 retrospective studies: 5-year local control better in T2a than T2b, OR 1.83 (95% CI 1.52-2.20); control after salvage OR 1.90 (1.23-2.92).",
    "Randomised data agree on prognosis: see RTOG 9512 above (OS HR 2.06 for T2b vs T2a).",
], read=P(19451470), tags=[META, ABS])

T2CRT = E("T2N0: does chemotherapy help?", "chemoradiotherapy vs RT alone; no randomised trial was found", [
    ("Series in favour, high-risk T2:", [
        C(27299502) + " 3-year local control T2a RT 95.1%, T2b RT 73.2%, T2b-T3 chemoradiotherapy 91.5%, p=0.01.",
        "Stage II, 65 patients: " + C(32445024) + " 5-year locoregional control and survival 44.2% with RT and 85.7% with chemoradiotherapy in high-risk disease; 88.3% with RT in low-risk disease.",
        "T2 and selected T3, 71 patients: " + C(35950338) + " With impaired mobility, 2-year local control 88% vs 61%, p=0.12.",
        "Tokai, 10 centres: " + C(22853797) + " T2, 5-year local control 80.7% with vs 64.4% without chemotherapy, not significant.",
    ]),
    ("Prospective, single arm, oral S-1 with 60 Gy in 30 fractions:", [
        C(20495190) + " Phase I-II, T2, 26 patients: 3-year local control 94.7%, OS 85.4%.",
        C(25862904) + " T1b-T2, 13 patients: 3-year local control 100%. Later series of 21 patients, 4-year local control 100%: " + C(34239173),
    ]),
    ("Registries against routine use:", [
        "SEER: " + C(35100668) + " Chemoradiotherapy associated with more disease-specific death than RT: T1 HR 4.222, T2 HR 2.260 (both p&lt;0.001); T2 with impaired mobility HR 2.084, p=0.046.",
        "NCDB, T2N0 larynx, 7181 patients: " + C(32596486) + " Median OS 65 vs 70 months with and without chemotherapy, p&lt;0.37 as printed; no benefit after matching.",
    ]),
    "Reading: patients given chemotherapy had worse tumours in several of these studies, and neither type of study settles the question.",
], read=P(27299502, 32445024, 35950338, 22853797, 20495190, 25862904, 34239173, 35100668, 32596486), tags=[SA2, RETRO, REG, ABS])

T2SER = E("T2N0: recent RT series", "definitive RT", [
    "113 patients, median follow-up 91 months: " + C(32484591) + " 5-year local control 83% with 3D and 81% with IMRT (p=0.76); 5-year OS 78% and 81%.",
    "94 patients: " + C(31500162) + " Local control 70.5% at 5 and 65.8% at 10 years; larynx preservation 74.7% at 5 years. Vertical involvement of the anterior commissure on imaging predicted local failure.",
    "Three academic centres, T2-T3, 180 patients: " + C(42319407) + " Vertical anterior commissure involvement lowered locoregional control and disease-specific survival; only a trend in multivariable analysis.",
], read=P(32484591, 31500162, 42319407), tags=[RETRO, ABS])

NECK = E("Elective neck RT in T2N0", "larynx alone vs larynx and neck; no randomised trial", [
    "Fox Chase review, 413 patients: " + C(9124190) + " With the primary controlled, nodal failure 2.6% without and 3.7% with elective neck RT, p=0.88.",
    "98 patients without neck RT: " + C(2710950) + " Neck controlled in 97% when the primary was controlled and in 78% when it recurred; the authors advise neck dissection with salvage surgery.",
    "T3N0 without cord fixation, 64 patients, larynx fields only: " + C(29108356) + " No regional failure.",
    "Early glottic cancer with anterior commissure involvement: 5-year regional relapse-free survival 100% after RT that included the neck vs 87.1% after partial laryngectomy without neck dissection, p=0.014 (matched comparison). " + C(33647869),
], read=P(9124190, 2710950, 29108356, 33647869), tags=[RETRO, ABS])

MARG = E("Positive margins after laser surgery and postoperative RT", "early glottic cancer; no randomised trial", [
    "Meta-analysis: " + C(37740744) + " 16 studies, 2808 patients. Positive margins in 748 (26.6%): 416 observed, 89 given RT, 242 had second-look surgery. No tumour was found in 58 of 104 (56%) assessed for a false-positive margin. Recurrence was more frequent with positive margins (p=0.003). The authors prefer second-look surgery.",
    "Prospective, 274 patients: " + C(19380362) + " Re-excision for close or one positive margin, RT for more than one positive margin: 8-year relapse-free survival 88.2%, larynx preserved in 97.1%. Close or positive margins left untreated: HR for recurrence 2.53 (95% CI 0.97-6.59), p=0.06.",
    "NCDB: " + C(31476984) + " Positive margins in 22.3% of 1959 laser resections; OR 2.74 for T2 vs T1. " + C(32631147) + " Postoperative RT in 30.0% of 1338 patients: 11.2% in the highest-volume quartile of hospitals vs 37.4% in the lowest.",
], read=P(37740744, 19380362, 31476984, 32631147), tags=[META, REG, ABS])

T3 = E("T3 glottic cancer: RT-based series and registries", "larynx-preservation trials are covered on the page " + hn("Larynx/Overview", "larynx overview"), [
    "Meta-analysis of 25 case series: " + C(29486540) + " OS after larynx-preserving treatment not different from total laryngectomy; local control lower with RT alone than with total or partial laryngectomy; larynx preservation higher with chemoradiotherapy or laser than with RT alone.",
    "NCDB, T3N0, 3785 patients: " + C(36433726) + " 5-year OS 33.8% (95% CI 30.3-37.2) with RT alone vs 58.0% (55.8-60.0) with chemoradiotherapy; 51.0% vs 66.7% below age 70 without comorbidity.",
    "NCDB, T3N0, 2622 patients: " + C(29049434) + " 5-year OS 53% (48-57) with primary surgery vs 54% (52-57) with primary RT.",
    "SEER-Medicare, 487 patients: " + C(27389641) + " Surgery alone vs non-surgical treatment, HR for death 0.68 (0.49-0.94); surgery plus adjuvant treatment 0.75 (0.57-0.98).",
    "Canada, 7 centres, 319 patients treated with IMRT: " + C(36480193) + " Local failure in 29%. Each 1 cm3 of tumour volume raised the hazard of death (HR 1.07, 1.03-1.11). Concurrent systemic therapy improved laryngectomy-free survival (subdistribution HR 0.63, 0.53-0.76).",
    "T3N0 without cord fixation, 64 patients: " + C(29108356) + " 5-year local control RT 51.7%, low-dose chemoradiotherapy 61.6%, TPF-based chemoradiotherapy 93.8%, p=0.027.",
], read=P(29486540, 36433726, 29049434, 27389641, 36480193, 29108356), tags=[META, REG, RETRO, ABS])

VREHAB = E("Voice rehabilitation after RT", "structured voice therapy vs none", [
    "Meta-analysis of three randomised trials, 122 patients: " + C(31055641) + " No significant improvement in quality of life, acoustic measures or Voice Handicap Index; low certainty.",
    "Swedish randomised trial: " + C(25035200) + " 69 men; better self-rated voice after 10 sessions, and better acoustic results in supraglottic tumours. 3-year follow-up, 74 patients: " + C(34806530) + " Roughness worsened in 7% vs 50% of controls.",
    "Randomised trial, 23 patients with voice complaints after early glottic cancer: " + C(16323175) + " Voice Handicap Index and acoustic measures improved with therapy.",
], read=P(31055641, 25035200, 34806530, 16323175), tags=[META, ABS])

# ====================================================================== SUPRAGLOTTIS
NODES = E("Occult nodal disease in the clinically negative neck", "supraglottic cancer; surgical series", [
    C(32608245) + " Meta-analysis, 21 studies, 5630 patients: occult metastasis 23% in supraglottic vs 12.2% in glottic cancer; T3-T4 vs T1-T2, OR 2.61 (95% CI 1.92-3.55).",
    C(32344717) + " Systematic review, 36 studies, 3803 patients: 19.9% (16.4-23.4) supraglottic vs 8.0% (2.7-13.3) glottic. By level, all larynx: I 2.4%, IV 2.0%, V 0.4%, IIB 0.5%.",
    C(40219709) + " Opposite neck, meta-analysis, 15 studies, 1609 patients: occult isolated contralateral or bilateral metastasis 7.49% (5.65-9.87); T1-T2 5.18%, T3-T4 8.73%; 20.97% (16.09-26.85) when the ipsilateral neck was pathologically positive.",
    C(39941296) + " Sentinel node biopsy, meta-analysis, 19 studies, 366 patients with laryngeal cancer: supraglottic tumours, detection 93.7%, sensitivity 96%.",
], read=P(32608245, 32344717, 40219709, 39941296), tags=[META, ABS])

SGNECKRT = E("Elective neck RT: randomised trial (Skolyszewski 1981)", "larynx fields only vs larynx and all neck nodes, N0 supraglottic cancer limited to the larynx", [
    "Randomised 1964-1973, 152 patients; 250-kV orthovoltage RT, 5130 rad over 5 weeks to the larynx vs the same dose over 6-7 weeks to larynx and neck.",
    C(7020194),
    "5-year cancer-free survival with the larynx preserved 66.2% with larynx fields vs 45.3% with neck irradiation. Seven patients in the larynx-only arm had neck metastases, four of them cured by neck dissection.",
    "Limits: the larynx received a lower biological dose in the neck arm (longer overall time), so the trial does not isolate the effect of neck RT. It is the only randomised trial of elective neck RT found for this site.",
], read=P(7020194), tags=[ABS])

BRAZIL = E("Brazilian Head and Neck Cancer Study Group", "lateral vs type III modified radical neck dissection, T2-T4N0 supraglottic and transglottic cancer", [
    "Randomised, 1990 - December 1993, 132 patients (61 lateral, 71 modified radical).",
    C(10562681),
    "Occult nodal disease in 26%, mostly in levels II-III. 5-year OS 62.4% after lateral vs 72.3% after modified radical dissection, p=0.312; ipsilateral neck recurrence 2 vs 4 patients; complications similar.",
    "Conclusion: lateral neck dissection is adequate elective treatment.",
], read=P(10562681), tags=[ABS])

SGNECKSER = E("Extent of elective neck treatment: series", "N0 neck", [
    "RT to the clinically negative neck, 150 patients, median 50 Gy: " + C(15701263) + " The negative neck was the first site of failure in 3.3%; no contralateral failure.",
    "Bilateral neck RT, 47 patients: " + C(26491205) + " No recurrence in the omitted posterior part of level IIB.",
    "N1-N3 with a negative opposite neck, 127 patients: " + C(10862023) + " Contralateral disease in 37.5% at elective dissection and 38.8% during observation; higher risk with midline tumours.",
    "Review of early disease (T1-T2N0): " + C(42335575) + " 16 studies: occult metastasis in 13-37.5%; dissection of levels II-III improved regional control, with no consistent survival gain.",
    "NCDB, partial laryngectomy, 1352 patients: " + C(39101350) + " Occult nodes in 22%; neck dissection not associated with OS in multivariable analysis.",
], read=P(15701263, 26491205, 10862023, 42335575, 39101350), tags=[RETRO, REG, ABS])

SGSURG = E("Early disease: surgery vs RT", "T1-T2 supraglottic cancer; no modern randomised trial with results", [
    "Meta-analysis (Patel 2018): " + C(29506564) + " 5 studies, 2864 patients: 5-year disease-specific mortality OR 0.43 (95% CI 0.31-0.60) and overall mortality OR 0.40 (0.29-0.55), in favour of surgery.",
    "Meta-analysis (Hassid 2026): " + C(42321527) + " 59 studies, T1-T2N0-N1: 5-year OS robotic surgery 78%, laser 72%, RT 55%; tracheostomy, gastrostomy and laryngectomy rates similar. The RT series were 2D or 3D. A correction to this paper was published in September 2026 (" + a("https://doi.org/10.1007/s11701-026-03824-5", "notice") + "); its content could not be read.",
    "SEER 1988-2008, 2631 patients: " + C(24255085) + " 5-year disease-specific survival T1 81% (surgery and neck dissection) vs 68% (RT), HR 0.61, p=0.03; T2 86% vs 60%, HR 0.31, p&lt;0.001.",
    "NCDB, T2N0: " + C(35562187) + " 76 laser with neck dissection vs 991 RT: HR 0.574 (0.383-0.860) for death. NCDB 2010-2016, 3301 patients: " + C(34964526) + " HR 0.56 (0.43-0.72) in favour of surgery; the 5-year survival figures in that abstract (61.89% surgery, 77.46% RT) point the other way and look transposed.",
    "Ontario vs SEER: " + C(12560441) + " Stage I-II, with RT as the usual first treatment in Ontario: 5-year survival 74% vs 56%, and laryngectomy by 3 years 3% vs 35%.",
    "Reading: the surgical groups had pathological neck staging and may have been fitter. The registry advantage of surgery may reflect selection, and the Ontario data do not support it.",
], read=P(29506564, 42321527, 24255085, 35562187, 34964526, 12560441), tags=[META, REG, ABS])

SGFUNC = E("Transoral laser and robotic surgery", "cT1-T3 supraglottic cancer", [
    "Meta-analysis, robotic vs laser: " + C(42880162) + " 50 studies, 2644 patients: positive margins 7.3% vs 12.7%, p=0.08; permanent gastrostomy 7.4% vs 4.8%, p=0.33; permanent tracheostomy 1.6% vs 1.3%.",
    "SUPRATOL, prospective, 26 German hospitals, 102 patients: " + C(39372873) + " Laser surgery with or without adjuvant RT (47.0%). At 12 months 95.5-98.8% swallowed without aspiration; at 24 months 5.3% still had a tracheostomy and 8.0% a gastrostomy tube. 2-year local control 88%, laryngectomy-free survival 92%, OS 93%.",
    "SWOG S9709, single-arm phase II, 34 patients: " + C(17938330) + " Laser resection and planned postoperative RT: 3-year PFS 79%, OS 88%; one local recurrence; 9% dependent on a feeding tube.",
    "Function after surgery vs RT: " + C(30563567) + " Systematic review, 10 studies, 640 patients: outcome measures too different to compare.",
], read=P(42880162, 39372873, 17938330, 30563567), tags=[META, SA2, ABS])

BESTOF = E("Trials under way", "transoral surgery vs IMRT", [
    "EORTC 1420 Best Of (NCT02984410): randomised phase III, T1-T2N0-N1 oropharyngeal and supraglottic and T1N0 hypopharyngeal cancer; primary endpoint change in MDADI swallowing score. 112 patients enrolled; active, not recruiting; no results found. Quality assurance paper: " + C(33933118),
    "SUPRA-QoL (NCT05611515): prospective comparison of robotic surgery, laser and IMRT in early supraglottic cancer, 108 patients, not randomised; recruiting.",
], read=P(33933118) + [("ClinicalTrials.gov NCT02984410", "https://clinicaltrials.gov/study/NCT02984410"), ("ClinicalTrials.gov NCT05611515", "https://clinicaltrials.gov/study/NCT05611515")], tags=["No results yet"])

BHAL = E("Bhalavat 2003", "surgery and postoperative RT vs radical RT with salvage surgery, resectable advanced supraglottic and pyriform sinus cancer", [
    "Randomised, August 1991 - December 1995, 72 patients, 64 evaluable (35 surgery, 29 RT); 86% T3, 14% T4. Mean follow-up 24 months.",
    C(14602495),
    "5-year disease-free survival 70% vs 50%, p=0.04; 5-year OS 73% vs 77%, p=0.79. Larynx kept in 18 of 29 (62%) after RT.",
    "Conclusion: RT with salvage surgery is feasible in low-volume, favourable stage III-IV disease without loss of OS. The trial used RT without chemotherapy.",
], read=P(14602495), tags=[ABS])

SGRT = [
    E("DAHANCA 5-85 (Denmark)", "nimorazole vs placebo with RT 62-68 Gy, supraglottic larynx and pharynx cancer", [
        "Randomised, double-blind phase III, 414 eligible patients.",
        C(9510041),
        "5-year locoregional control 49% vs 33%, p=0.002; 10-year OS 26% vs 16%, p=0.32. No separate supraglottic result in the abstract. Details on the page " + hn("Hypoxia", "hypoxia") + ".",
    ], read=P(9510041), tags=[ABS]),
    E("RT series", "definitive RT, supraglottic cancer", [
        "410 patients 1963-1991: " + C(12095562) + " 5-year locoregional control 43%, disease-specific survival 61%, OS 47%. Tumour control in the end in 60%, without laryngectomy in 44%.",
        "Community hospital series, 46 patients: " + C(28654571) + " 5-year locoregional control 70%, larynx preservation 65%, OS 53%.",
        "Canada, T3 treated with IMRT, 239 patients: " + C(38116716) + " 2-year OS 72.7% (95% CI 66.9-78.9), disease-free survival 53.6% (47.4-60.6); larger tumour volume worse for both (HR 1.01 per cm3).",
        "532 patients: " + C(26231252) + " Control and organ preservation after RT comparable to partial surgery where that was possible; more local and nodal recurrences than after total laryngectomy in tumours not suited to partial surgery.",
    ], read=P(12095562, 28654571, 38116716, 26231252), tags=[RETRO, ABS]),
]

NAKF = E("MGH and MEEI 1998 (Nakfoor), larger series", "accelerated hyperfractionated RT, 67.2-72 Gy at 1.6 Gy twice daily in 6 weeks", [
    "190 patients 1981-1992, 164 evaluable for local control; median follow-up 56 months.",
    C(9663664),
    "5-year local control T1 96%, T2 86%, T3 76%, T4 43%; with salvage 96%, 93%, 88%, 51%. Voice preserved in 79%.",
], read=P(9663664), tags=[RETRO, ABS])
HYPNOTE = E("Randomised data that include supraglottic cancer", "acceleration without dose reduction", [
    "Hliniak trial, T1-T3N0 glottic and supraglottic cancer, 66 Gy in 38 vs 45 days, 395 patients: no difference in locoregional control (p=0.37). " + C(11830307) + " No separate supraglottic result in the abstract.",
    "Other fractionation trials across sites are on the page " + hn("Altered_Fractionation", "altered fractionation") + ".",
], read=P(11830307), tags=[ABS])

CAI = E("Phase II by Cai 2021", "docetaxel-cisplatin induction, then accelerated IMRT 69 Gy in 30 fractions with cisplatin, stage III-IVB hypopharyngeal and supraglottic cancer", [
    "Prospective, single arm, 55 patients who refused surgery, 2013-2015; median follow-up 48 months.",
    C(33777795),
    "5-year functional larynx-preservation survival 51.5%, locoregional control 51.5%, OS 54.1%.",
    "Randomised larynx-preservation trials of induction and concurrent chemotherapy are on the page " + hn("Larynx/Overview", "larynx overview") + ".",
], read=P(33777795), tags=[SA2, ABS])

SALV = E("Johansen 2002", "salvage after curative RT, supraglottic cancer", [
    "410 patients; recurrence in 225, curative salvage possible in 158.",
    C(12095562),
    "Surgery in 154 patients, 74 of them cured (48%, calculated). RT as salvage in 4, none cured.",
], read=P(12095562), tags=[RETRO, ABS])

# ====================================================================== SUBGLOTTIS
SUBREG = [
    E("US National Cancer Database (Shi 2021; Jumaily 2021)", "primary surgery vs RT or chemoradiotherapy", [
        C(33646344) + " 2004-2015, 403 patients; 67.2% had primary (chemo)RT. 5-year OS stage I-II 58.6%, III 49.1%, IV 36.3%. Adjusted OS (chemo)RT vs surgery 40.6% vs 58.4%, HR 1.83 (95% CI 1.29-2.61); stage IV 26.0% vs 45.2%, HR 1.79 (1.17-2.73).",
        C(32846040) + " 2004-2014, 549 patients; 5-year OS 48.2%. Stage IV, vs surgery: RT HR 5.944 (2.76-12.8), chemoradiotherapy 2.321 (1.36-3.97). Stage III: RT 1.134 (0.38-3.37), chemoradiotherapy 1.784 (0.78-4.08), not significant.",
        "The two analyses overlap in patients. Selection of fitter patients for surgery cannot be excluded.",
    ], read=P(33646344, 32846040), tags=[REG, ABS]),
    E("SEER 1996-2016 (Yang 2022)", "842 patients", [
        C(34716102),
        "Advanced stage and high grade went with worse survival. Surgery plus RT gave the best 5-year survival; surgery plus adjuvant therapy did better than surgery alone. Survival did not improve over the years.",
    ], read=P(34716102), tags=[REG, ABS]),
    E("Ontario 1995-2009 (MacNeil 2018)", "89 patients, 1.8% of laryngeal cancers", [
        C(30607125),
        "5-year OS 47.2%, laryngectomy-free survival 31.5%. Primary laryngectomy (13 patients) did not improve OS compared with primary RT.",
    ], read=P(30607125), tags=[REG, ABS]),
    E("Northern Japan (Ohkoshi 2026)", "66 subglottic among 1763 laryngeal cancers, 13 hospitals", [
        C(42167037),
        "Worse disease-free, overall and disease-specific survival than other subsites. (Chemo)RT was effective in T1-T2; T3-T4 had a high local recurrence rate after (chemo)RT. After total laryngectomy local control was good, but nodal and distant failure were frequent.",
    ], read=P(42167037), tags=[RETRO, ABS]),
    E("International review (Coskun 2019)", "prognosis of subglottic cancer", [
        C(29947111),
        "Stage for stage, prognosis is probably similar to glottic and supraglottic cancer. Early disease can be treated with RT or chemoradiotherapy; surgery followed by RT or chemoradiotherapy in advanced stages.",
    ], read=P(29947111), tags=["Narrative review", ABS]),
]
SUBRT = [
    E("Hata 2013", "RT with or without chemotherapy, primary subglottic cancer", [
        "19 patients: 15 definitive RT 70-70.2 Gy in 35-39 fractions, 4 preoperative RT and laryngectomy; 14 had chemotherapy. Median follow-up 5 years.",
        C(23161117),
        "5-year local control 74%, OS 80%, disease-free survival 63%. No late toxicity of grade 3 or higher.",
    ], read=P(23161117), tags=[RETRO, ABS]),
    E("Levy 2014, two reports from one centre", "laryngeal cancer with subglottic extension, including primary subglottic cancer", [
        C(24589921) + " 197 patients, 76% stage III-IV; surgery 62%, RT 18%, induction chemotherapy 20%. 5-year OS 59% (95% CI 51-68), locoregional control 83% (77-89), no difference by first treatment. In T3, locoregional control was worse with larynx preservation than with surgery (HR 14.1, 2.5-136.7), but ultimate control was not.",
        C(24309002) + " 56 patients with definitive RT or chemoradiotherapy, 37% after induction: 5-year OS 64%, locoregional control 69% (56-83), larynx preservation 88% (78-98), 58% in T3.",
    ], read=P(24589921, 24309002), tags=[RETRO, ABS]),
    E("Smee 2008 and Yu 2019", "small series", [
        C(18849154) + " 10 patients (six T2, four T3, all N0): definitive RT in 4, surgery in 6, four of them with postoperative RT; local control in 9 of 10.",
        C(30848984) + " 21 patients treated with surgery alone: 5-year OS 73.9% (95% CI 54.1-93.7) in squamous cell carcinoma; early disease 80% after partial and 71.4% after total laryngectomy.",
    ], read=P(18849154, 30848984), tags=[RETRO, ABS]),
]

BOXES = [
    (L, S("after:Overview", "Surgery or radiotherapy for early disease", [FINN, COCH, HINTZ, EASTER, DAH27, ONCMA, T1BT2, VOICEMA, SURGRCT],
          intro="The original text says that no randomised trial has compared surgery with RT. Three small or old ones have; none is large enough to settle the choice.")),
    (L, S("after:Outcomes", "Long-term results of radiotherapy", [SERIES, DYSF])),
    (L, S("after:Carcinoma_in_situ", "Carcinoma in situ", CISB, intro="No randomised trial and no dedicated meta-analysis was found.")),
    (L, S("after:Fractionation", "Fractionation: meta-analyses", FXMA)),
    (L, S("after:Randomized", "Fractionation: randomised trials", [JCOG, KROG, RT9512, DAH6, POL, IND, CHART])),
    (L, S("after:Retrospective", "Fractionation: registries and series", [NCDBFX, UK20, WEEKLY])),
    (L, S("after:Field_Size", "Vocal-cord-only radiotherapy", [SVCIRCT, VOCAL, SVCISER])),
    (L, S("after:Field_Size", "Stereotactic and ultra-hypofractionated radiotherapy", SBRT, intro="Phase I-II evidence only; no randomised trial was found.")),
    (L, S("after:Field_Size", "IMRT, carotid sparing and image guidance", IMRT)),
    (L, S("after:Specific_Situations", "Risk factors", [AC, RISK, MOB])),
    (L, S("after:Specific_Situations", "T2 and T3 disease, and the neck", [T2CRT, T2SER, NECK, T3])),
    (L, S("after:Specific_Situations", "After laser surgery, and voice rehabilitation", [MARG, VREHAB])),
    (SG, S("after:Anatomy", "Lymph node spread", [NODES])),
    (SG, S("after:Treatment", "Surgery or radiotherapy for early disease", [SGSURG, SGFUNC, BESTOF],
           intro="An old randomised trial (Hintz 1979, see " + hn("Larynx/Glottis", "glottis") + ") found similar local control and survival with RT and surgery in its supraglottic patients.")),
    (SG, S("after:Treatment", "The clinically negative neck", [SGNECKRT, BRAZIL, SGNECKSER])),
    (SG, S("after:Pre-op_RT_vs._Post-op_RT", "Surgery and postoperative RT vs radical RT", [BHAL])),
    (SG, S("after:Definitive_RT", "Definitive radiotherapy", SGRT)),
    (SG, S("after:Hyperfractionation", "Hyperfractionated and accelerated radiotherapy", [NAKF, HYPNOTE])),
    (SG, S("after:Induction_Chemo-RT_vs._Primary_RT_alone", "Induction chemotherapy", [CAI])),
    (SG, S("after:Salvage_Surgery", "Salvage surgery", [SALV])),
    (SB, S("after:Overview", "Registries and reviews", SUBREG, intro="No randomised trial exists for subglottic cancer; the evidence is registry data and small series.")),
    (SB, S("after:Radiation", "Radiotherapy and surgery series", SUBRT)),
]
NAMES = {
    L: ["Finnish laser vs RT trial", "Cochrane 2014", "VoiceS (no results)", "DAHANCA 27", "JCOG0701 long-term", "KROG-0201", "RTOG 9512 final", "DAHANCA 6 glottic", "Single vs whole larynx trial, NCI Egypt", "VOCAL (no results)", "LT-SABR", "ASTRO 2026 SABR pooled analysis", "De Felice 2026 anterior commissure meta-analysis"],
    SG: ["Patel 2018", "Hassid 2026", "SUPRATOL", "SWOG S9709", "EORTC 1420 (no results)", "Skolyszewski neck RT trial", "Brazilian neck dissection trial", "Bhalavat trial", "DAHANCA 5-85"],
    SB: ["NCDB 2021 (Shi, Jumaily)", "SEER 2022", "Ontario 2018", "Northern Japan 2026"],
}
UNREADABLE = [
    "Hassid 2026 (supraglottic meta-analysis): the published correction (PMID 42678570) could not be opened; its content is unknown.",
    "2026 Multidisciplinary Head and Neck Cancers Symposium abstract book (ASTRO website): the file could not be fetched.",
    "Elsharief 2026 (single-vocal-cord trial): full text behind a paywall; the abstract gives no p values for the voice scores.",
    "Most trials here were read as PubMed abstracts (tagged); full text read for RTOG 9512, LT-SABR phase II, DAHANCA 27, Guimaraes 2018 and the Utrecht series.",
]
NO_RESULTS = [
    "VOCAL (NCT03759431): active, not recruiting, primary completion December 2026; ClinicalTrials.gov, 26 December 2026.",
    "VoiceS (NCT04057209): recruiting, primary completion November 2030; ClinicalTrials.gov.",
    "EORTC 1420 Best Of (NCT02984410): active, not recruiting, 112 patients, no posted results; ClinicalTrials.gov.",
    "SUPRA-QoL (NCT05611515): recruiting, 108 patients, not randomised; ClinicalTrials.gov.",
    "Utrecht MR-linac phase I (5 x 8.5 Gy): protocol paper only (PMID 42835259).",
]
ERRORS = [
    "Glottis, Overview: 'No randomized trials comparing surgery to RT to laser resection'. Randomised trials exist: Ogoltsova 1990 and Hintz 1979 (surgery vs RT), Aaltonen 2014 (laser vs RT). https://pubmed.ncbi.nlm.nih.gov/25304787/ https://pubmed.ncbi.nlm.nih.gov/2200195/ https://pubmed.ncbi.nlm.nih.gov/113626/",
    "Glottis, Randomized: the trial is headed 'RTOG 95-12 / EORTC 22992'. The final paper and the registration (NCT00002727) name RTOG only; no EORTC number was found. https://pmc.ncbi.nlm.nih.gov/articles/PMC4709016/",
    "Glottis, Randomized: RTOG 95-12 is given only as a 2006 abstract (local control 79% vs 70%, DFS 51% vs 37%, OS 73% vs 62%). Final figures: 78% vs 70%, 49% vs 40%, 72% vs 63%. https://pubmed.ncbi.nlm.nih.gov/25035199/",
    "Glottis, Retrospective, MD Anderson 2003: 'treated 1997-1998'; the abstract says 1970-1998. https://pubmed.ncbi.nlm.nih.gov/12527044/",
    "Glottis, Retrospective, Amsterdam 1998: 383 patients treated, but 352 were analysed; the authors' preferred schedule (25 x 2.4 Gy) is not mentioned. https://pubmed.ncbi.nlm.nih.gov/9788401/",
    "Supraglottis, RTOG 73-03: the report is labelled '10-years; 1999', but the paper is from 1991 (IJROBP 20:21-28; 10-year median follow-up). https://pubmed.ncbi.nlm.nih.gov/1993628/",
    "Subglottis, '2006 Ocshner Clinic' (Garas): the series is from Wake Forest University. https://pubmed.ncbi.nlm.nih.gov/16360814/",
    "Subglottis, Florence 2000: 47% / 0% / 83% are given as 5-year OS; the abstract calls them disease-free 5-year survival (OS for all patients 56.1%). https://pubmed.ncbi.nlm.nih.gov/11195034/",
    "Subglottis, MSKCC 1982: '5-year OS 70%' is a determinate cure rate (10 of 14 patients); '25% T1-T2, 75% T3-T4' does not match the abstract (stage I-II 3 of 16, stage III-IV 13 of 16). https://pubmed.ncbi.nlm.nih.gov/7125077/",
    "Subglottis, Toronto 2002: local control with salvage is given as 82%; the abstract says 81.4% (35 of 43). https://pubmed.ncbi.nlm.nih.gov/11955735/",
]
