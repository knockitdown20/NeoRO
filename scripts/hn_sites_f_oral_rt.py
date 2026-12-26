"""Head and neck sites, module F (December 2026): lip and oral cavity cancer - radiotherapy, chemoradiotherapy, brachytherapy, curative systemic
treatment with or after RT, post-operative trials, patterns of failure, staging (corrected 8th edition, UICC TNM 9) and guidelines.

Neck dissection, sentinel node, surgery and induction drugs before surgery are in hn_sites_e_oral_surgery. Sources read 26 Dec 2026: PubMed abstracts,
PMC full texts, ClinicalTrials.gov, guideline documents, congress reports. Citations in R were copied by script from the PubMed records.
"""
from neoro_lib import E, G, HTML, S, a
from hn_sites_common import ABS, CONG, GR, META, PL, REG, RETRO, RP2, SA2, hn, refs, sp

O = "Head_&_Neck/Oral_cavity"

# pmid: (citation text, title, first author, year, doi)
R = {
    3288812: ('Kokal WA, Neifeld JP, Eisert D, Lipsett JA, et al. Postoperative radiation as adjuvant treatment for carcinoma of the oral cavity, larynx, and pharynx: preliminary report of a prospective randomized trial. J Surg Oncol 1988;38(2):71-6.', 'Postoperative radiation as adjuvant treatment for carcinoma of the oral cavity, larynx, and pharynx: preliminary report of a prospective randomized trial', 'Kokal', 1988, '10.1002/jso.2930380202'),
    8903493: ('Mishra RC, Singh DN, Mishra TK. Post-operative radiotherapy in carcinoma of buccal mucosa, a prospective randomized trial. Eur J Surg Oncol 1996;22(5):502-4.', 'Post-operative radiotherapy in carcinoma of buccal mucosa, a prospective randomized trial', 'Mishra', 1996, '10.1016/s0748-7983(96)92969-8'),
    9704176: ('Robertson AG, Soutar DS, Paul J, Webster M, et al. Early closure of a randomized trial: surgery and postoperative radiotherapy versus radiotherapy in the management of intra-oral tumours. Clin Oncol (R Coll Radiol) 1998;10(3):155-60.', 'Early closure of a randomized trial: surgery and postoperative radiotherapy versus radiotherapy in the management of intra-oral tumours', 'Robertson', 1998, '10.1016/s0936-6555(98)80055-1'),
    9754758: ('Dixit S, Vyas RK, Toparani RB, Baboo HA, et al. Surgery versus surgery and postoperative radiotherapy in squamous cell carcinoma of the buccal mucosa: a comparative study. Ann Surg Oncol 1998;5(6):502-10.', 'Surgery versus surgery and postoperative radiotherapy in squamous cell carcinoma of the buccal mucosa: a comparative study', 'Dixit', 1998, '10.1007/BF02303642'),
    11435175: ('Yorozu A, Sykes AJ, Slevin NJ. Carcinoma of the hard palate treated with radiotherapy: a retrospective review of 31 cases. Oral Oncol 2001;37(6):493-7.', 'Carcinoma of the hard palate treated with radiotherapy: a retrospective review of 31 cases', 'Yorozu', 2001, '10.1016/s1368-8375(00)00136-6'),
    11516867: ('Inoue T, Inoue T, Yoshida K, Yoshioka Y, et al. Phase III trial of high- vs. low-dose-rate interstitial radiotherapy for early mobile tongue cancer. Int J Radiat Oncol Biol Phys 2001;51(1):171-5.', 'Phase III trial of high- vs. low-dose-rate interstitial radiotherapy for early mobile tongue cancer', 'Inoue', 2001, '10.1016/s0360-3016(01)01561-9'),
    11735172: ('Lam P, Yuen AP, Ho CM, Ho WK, et al. Prospective randomized study of post-operative chemotherapy with levamisole and UFT for head and neck carcinoma. Eur J Surg Oncol 2001;27(8):750-3.', 'Prospective randomized study of post-operative chemotherapy with levamisole and UFT for head and neck carcinoma', 'Lam', 2001, '10.1053/ejso.2001.1171'),
    14999796: ('Lapeyre M, Bollet MA, Racadot S, Geoffrois L, et al. Postoperative brachytherapy alone and combined postoperative radiotherapy and brachytherapy boost for squamous cell carcinoma of the oral cavity, with positive or close margins. Head Neck 2004;26(3):216-23.', 'Postoperative brachytherapy alone and combined postoperative radiotherapy and brachytherapy boost for squamous cell carcinoma of the oral cavity, with positive or close margins', 'Lapeyre', 2004, '10.1002/hed.10377'),
    16027279: ('Ayad T, Gélinas M, Guertin L, Larochelle D, et al. Retromolar trigone carcinoma treated by primary radiation therapy: an alternative to the primary surgical approach. Arch Otolaryngol Head Neck Surg 2005;131(7):576-82.', 'Retromolar trigone carcinoma treated by primary radiation therapy: an alternative to the primary surgical approach', 'Ayad', 2005, '10.1001/archotol.131.7.576'),
    18283309: ('Fuwa N, Kodaira T, Furutani K, Tachibana H, et al. Intra-arterial chemoradiotherapy for locally advanced oral cavity cancer: analysis of therapeutic results in 134 cases. Br J Cancer 2008;98(6):1039-45.', 'Intra-arterial chemoradiotherapy for locally advanced oral cavity cancer: analysis of therapeutic results in 134 cases', 'Fuwa', 2008, '10.1038/sj.bjc.6604272'),
    19329209: ('Mazeron JJ, Ardiet JM, Haie-Méder C, Kovács G, et al. GEC-ESTRO recommendations for brachytherapy for head and neck squamous cell carcinomas. Radiother Oncol 2009;91(2):150-6.', 'GEC-ESTRO recommendations for brachytherapy for head and neck squamous cell carcinomas', 'Mazeron', 2009, '10.1016/j.radonc.2009.01.005'),
    19962868: ('Bayman NA, Sykes AJ, Bonington S, Blackburn T, et al. Primary radiotherapy for carcinoma of the retromolar trigone: a useful alternative to surgery. Clin Oncol (R Coll Radiol) 2010;22(2):119-24.', 'Primary radiotherapy for carcinoma of the retromolar trigone: a useful alternative to surgery', 'Bayman', 2010, '10.1016/j.clon.2009.10.017'),
    20434273: ('Lin CY, Wang HM, Kang CJ, Lee LY, et al. Primary tumor site as a predictor of treatment outcome for definitive radiotherapy of advanced-stage oral cavity cancers. Int J Radiat Oncol Biol Phys 2010;78(4):1011-9.', 'Primary tumor site as a predictor of treatment outcome for definitive radiotherapy of advanced-stage oral cavity cancers', 'Lin', 2010, '10.1016/j.ijrobp.2009.09.074'),
    21154367: ('Glenny AM, Furness S, Worthington HV, Conway DI, et al. Interventions for the treatment of oral cavity and oropharyngeal cancer: radiotherapy. Cochrane Database Syst Rev 2010;2010(12):CD006387.', 'Interventions for the treatment of oral cavity and oropharyngeal cancer: radiotherapy', 'Glenny', 2010, '10.1002/14651858.CD006387.pub2'),
    22099044: ('Ghadjar P, Bojaxhiu B, Simcock M, Terribilini D, et al. High dose-rate versus low dose-rate brachytherapy for lip cancer. Int J Radiat Oncol Biol Phys 2012;83(4):1205-12.', 'High dose-rate versus low dose-rate brachytherapy for lip cancer', 'Ghadjar', 2012, '10.1016/j.ijrobp.2011.09.038'),
    22253016: ('Wang ZH, Zhang SZ, Zhang ZY, Zhang CP, et al. Protecting the oral mucosa in patients with oral tongue squamous cell carcinoma treated postoperatively with intensity-modulated radiotherapy: a randomized study. Laryngoscope 2012;122(2):291-8.', 'Protecting the oral mucosa in patients with oral tongue squamous cell carcinoma treated postoperatively with intensity-modulated radiotherapy: a randomized study', 'Wang', 2012, '10.1002/lary.22434'),
    22495827: ('Rio E, Bardet E, Mervoyer A, Piot B, et al. Interstitial brachytherapy for lower lip carcinoma: global assessment in a retrospective study of 89 cases. Head Neck 2013;35(3):350-3.', 'Interstitial brachytherapy for lower lip carcinoma: global assessment in a retrospective study of 89 cases', 'Rio', 2013, '10.1002/hed.22981'),
    22843365: ('Akiyama H, Yoshida K, Shimizutani K, Yamazaki H, et al. Dose reduction trial from 60 Gy in 10 fractions to 54 Gy in 9 fractions schedule in high-dose-rate interstitial brachytherapy for early oral tongue cancer. J Radiat Res 2012;53(5):722-6.', 'Dose reduction trial from 60 Gy in 10 fractions to 54 Gy in 9 fractions schedule in high-dose-rate interstitial brachytherapy for early oral tongue cancer', 'Akiyama', 2012, '10.1093/jrr/rrs027'),
    23079695: ('Chan AK, Huang SH, Le LW, Yu E, et al. Postoperative intensity-modulated radiotherapy following surgery for oral cavity squamous cell carcinoma: patterns of failure. Oral Oncol 2013;49(3):255-60.', 'Postoperative intensity-modulated radiotherapy following surgery for oral cavity squamous cell carcinoma: patterns of failure', 'Chan', 2013, '10.1016/j.oraloncology.2012.09.006'),
    23088283: ('Geretschläger A, Bojaxhiu B, Crowe S, Arnold A, et al. Outcome and patterns of failure after postoperative intensity modulated radiotherapy for locally advanced or high-risk oral cavity squamous cell carcinoma. Radiat Oncol 2012;7:175.', 'Outcome and patterns of failure after postoperative intensity modulated radiotherapy for locally advanced or high-risk oral cavity squamous cell carcinoma', 'Geretschläger', 2012, '10.1186/1748-717X-7-175'),
    23722592: ('Liu S, Chen P, Hu M, Tao Y, et al. Randomized, controlled phase II study of post-surgery radiotherapy combined with recombinant adenoviral human p53 gene therapy in treatment of oral cancer. Cancer Gene Ther 2013;20(6):375-8.', 'Randomized, controlled phase II study of post-surgery radiotherapy combined with recombinant adenoviral human p53 gene therapy in treatment of oral cancer', 'Liu', 2013, '10.1038/cgt.2013.30'),
    23762369: ('Liu Z, Huang S, Zhang D. High dose rate versus low dose rate brachytherapy for oral cancer--a meta-analysis of clinical trials. PLoS One 2013;8(6):e65423.', 'High dose rate versus low dose rate brachytherapy for oral cancer--a meta-analysis of clinical trials', 'Liu', 2013, '10.1371/journal.pone.0065423'),
    23850275: ('Guinot JL, Arribas L, Tortajada MI, Crispín V, et al. From low-dose-rate to high-dose-rate brachytherapy in lip carcinoma: Equivalent results but fewer complications. Brachytherapy 2013;12(6):528-34.', 'From low-dose-rate to high-dose-rate brachytherapy in lip carcinoma: Equivalent results but fewer complications', 'Guinot', 2013, '10.1016/j.brachy.2013.05.007'),
    24478179: ('Guinot JL, Arribas L, Vendrell JB, Santos M, et al. Prognostic factors in squamous cell lip carcinoma treated with high-dose-rate brachytherapy. Head Neck 2014;36(12):1737-42.', 'Prognostic factors in squamous cell lip carcinoma treated with high-dose-rate brachytherapy', 'Guinot', 2014, '10.1002/hed.23529'),
    24586259: ('Fan KH, Lin CY, Kang CJ, Lee LY, et al. Postoperative concomitant chemoradiotherapy improved treatment outcomes of patients with oral cavity cancer with multiple-node metastases but no other major risk factors. PLoS One 2014;9(2):e86922.', 'Postoperative concomitant chemoradiotherapy improved treatment outcomes of patients with oral cavity cancer with multiple-node metastases but no other major risk factors', 'Fan', 2014, '10.1371/journal.pone.0086922'),
    24746571: ('Mitsudo K, Koizumi T, Iida M, Iwai T, et al. Retrograde superselective intra-arterial chemotherapy and daily concurrent radiotherapy for stage III and IV oral cancer: analysis of therapeutic results in 112 cases. Radiother Oncol 2014;111(2):306-10.', 'Retrograde superselective intra-arterial chemotherapy and daily concurrent radiotherapy for stage III and IV oral cancer: analysis of therapeutic results in 112 cases', 'Mitsudo', 2014, '10.1016/j.radonc.2014.03.005'),
    25332889: ('Vedasoundaram P, Prasanna AK, Ks R, Selvarajan G, et al. Role of high dose rate interstitial brachytherapy in early and locally advanced squamous cell carcinoma of buccal mucosa. Springerplus 2014;3:590.', 'Role of high dose rate interstitial brachytherapy in early and locally advanced squamous cell carcinoma of buccal mucosa', 'Vedasoundaram', 2014, '10.1186/2193-1801-3-590'),
    25454575: ('Goineau A, Piot B, Malard O, Ferron C, et al. Postoperative interstitial brachytherapy for resectable squamous cell carcinoma of the tongue. Brachytherapy 2015;14(1):71-6.', 'Postoperative interstitial brachytherapy for resectable squamous cell carcinoma of the tongue', 'Goineau', 2015, '10.1016/j.brachy.2014.09.011'),
    25456514: ('Hitchcock KE, Amdur RJ, Morris CG, Werning JW, et al. Retromolar trigone squamous cell carcinoma treated with radiotherapy alone or combined with surgery: a 10-year update. Am J Otolaryngol 2015;36(2):140-5.', 'Retromolar trigone squamous cell carcinoma treated with radiotherapy alone or combined with surgery: a 10-year update', 'Hitchcock', 2015, '10.1016/j.amjoto.2014.10.005'),
    25639864: ('Iyer NG, Tan DS, Tan VK, Wang W, et al. Randomized trial comparing surgery and adjuvant radiotherapy versus concurrent chemoradiotherapy in patients with advanced, nonmetastatic squamous cell carcinoma of the head and neck: 10-year update and subset analysis. Cancer 2015;121(10):1599-607.', 'Randomized trial comparing surgery and adjuvant radiotherapy versus concurrent chemoradiotherapy in patients with advanced, nonmetastatic squamous cell carcinoma of the head and neck: 10-year update and subset analysis', 'Iyer', 2015, '10.1002/cncr.29251'),
    25671770: ('Tsukahara K, Kubota A, Hasegawa Y, Takemura H, et al. Randomized phase III trial of adjuvant chemotherapy with S-1 after curative treatment in patients with squamous-cell carcinoma of the head and neck (ACTS-HNC). PLoS One 2015;10(2):e0116965.', 'Randomized phase III trial of adjuvant chemotherapy with S-1 after curative treatment in patients with squamous-cell carcinoma of the head and neck (ACTS-HNC)', 'Tsukahara', 2015, '10.1371/journal.pone.0116965'),
    25958830: ('Scher ED, Romesser PB, Chen C, Ho F, et al. Definitive chemoradiation for primary oral cavity carcinoma: A single institution experience. Oral Oncol 2015;51(7):709-15.', 'Definitive chemoradiation for primary oral cavity carcinoma: A single institution experience', 'Scher', 2015, '10.1016/j.oraloncology.2015.04.007'),
    27364872: ('Orton A, Boothe D, Gan M, Monroe MM, et al. The "decay" of brachytherapy use in tumors of the oral cavity: A population-based patterns of care and outcomes analysis from 1973 to 2012. Brachytherapy 2016;15(6):851-858.', 'The "decay" of brachytherapy use in tumors of the oral cavity: A population-based patterns of care and outcomes analysis from 1973 to 2012', 'Orton', 2016, '10.1016/j.brachy.2016.05.007'),
    27712917: ('Metcalfe E, Aspin L, Speight R, Ermiş E, et al. Postoperative (Chemo)Radiotherapy for Oral Cavity Squamous Cell Carcinomas: Outcomes and Patterns of Failure. Clin Oncol (R Coll Radiol) 2017;29(1):51-59.', 'Postoperative (Chemo)Radiotherapy for Oral Cavity Squamous Cell Carcinomas: Outcomes and Patterns of Failure', 'Metcalfe', 2017, '10.1016/j.clon.2016.09.008'),
    27832255: ('Chen MM, Harris JP, Hara W, Sirjani D, et al. Association of Postoperative Radiotherapy With Survival in Patients With N1 Oral Cavity and Oropharyngeal Squamous Cell Carcinoma. JAMA Otolaryngol Head Neck Surg 2016;142(12):1224-1230.', 'Association of Postoperative Radiotherapy With Survival in Patients With N1 Oral Cavity and Oropharyngeal Squamous Cell Carcinoma', 'Chen', 2016, '10.1001/jamaoto.2016.3519'),
    27889184: ('Kovács G, Martinez-Monge R, Budrukkar A, Guinot JL, et al. GEC-ESTRO ACROP recommendations for head &amp; neck brachytherapy in squamous cell carcinomas: 1st update - Improvement by cross sectional imaging based treatment planning and stepping source technology. Radiother Oncol 2017;122(2):248-254.', 'GEC-ESTRO ACROP recommendations for head & neck brachytherapy in squamous cell carcinomas: 1st update - Improvement by cross sectional imaging based treatment planning and stepping source technology', 'Kovács', 2017, '10.1016/j.radonc.2016.10.008'),
    28426848: ('Spiotto MT, Jefferson G, Wenig B, Markiewicz M, et al. Differences in Survival With Surgery and Postoperative Radiotherapy Compared With Definitive Chemoradiotherapy for Oral Cavity Cancer: A National Cancer Database Analysis. JAMA Otolaryngol Head Neck Surg 2017;143(7):691-699.', 'Differences in Survival With Surgery and Postoperative Radiotherapy Compared With Definitive Chemoradiotherapy for Oral Cavity Cancer: A National Cancer Database Analysis', 'Spiotto', 2017, '10.1001/jamaoto.2017.0012'),
    28806994: ('Mohamed ASR, Wong AJ, Fuller CD, Kamal M, et al. Patterns of locoregional failure following post-operative intensity-modulated radiotherapy to oral cavity cancer: quantitative spatial and dosimetric analysis using a deformable image registration workflow. Radiat Oncol 2017;12(1):129.', 'Patterns of locoregional failure following post-operative intensity-modulated radiotherapy to oral cavity cancer: quantitative spatial and dosimetric analysis using a deformable image registration workflow', 'Mohamed', 2017, '10.1186/s13014-017-0868-y'),
    29187469: ('Kotsuma T, Yamazaki H, Masui K, Yoshida K, et al. Brachytherapy for Buccal Cancer: From Conventional Low Dose Rate (LDR) or Mold Technique to High Dose Rate Interstitial Brachytherapy (HDR-ISBT). Anticancer Res 2017;37(12):6887-6892.', 'Brachytherapy for Buccal Cancer: From Conventional Low Dose Rate (LDR) or Mold Technique to High Dose Rate Interstitial Brachytherapy (HDR-ISBT)', 'Kotsuma', 2017, '10.21873/anticanres.12151'),
    29224815: ('Elbers JBW, Al-Mamgani A, Paping D, van den Brekel MWM, et al. Definitive (chemo)radiotherapy is a curative alternative for standard of care in advanced stage squamous cell carcinoma of the oral cavity. Oral Oncol 2017;75:163-168.', 'Definitive (chemo)radiotherapy is a curative alternative for standard of care in advanced stage squamous cell carcinoma of the oral cavity', 'Elbers', 2017, '10.1016/j.oraloncology.2017.11.006'),
    29256326: ('Ellis MA, Graboyes EM, Wahlquist AE, Neskey DM, et al. Primary Surgery vs Radiotherapy for Early Stage Oral Cavity Cancer. Otolaryngol Head Neck Surg 2018;158(4):649-659.', 'Primary Surgery vs Radiotherapy for Early Stage Oral Cavity Cancer', 'Ellis', 2018, '10.1177/0194599817746909'),
    29658104: ('Cramer JD, Reddy A, Ferris RL, Duvvuri U, et al. Comparison of the seventh and eighth edition american joint committee on cancer oral cavity staging systems. Laryngoscope 2018;128(10):2351-2360.', 'Comparison of the seventh and eighth edition american joint committee on cancer oral cavity staging systems', 'Cramer', 2018, '10.1002/lary.27205'),
    29706184: ('Foster CC, Melotek JM, Brisson RJ, Seiwert TY, et al. Definitive chemoradiation for locally-advanced oral cavity cancer: A 20-year experience. Oral Oncol 2018;80:16-22.', 'Definitive chemoradiation for locally-advanced oral cavity cancer: A 20-year experience', 'Foster', 2018, '10.1016/j.oraloncology.2018.03.008'),
    29721725: ('Hsieh MY, Chen G, Chang DC, Chien SY, et al. The Impact of Metronomic Adjuvant Chemotherapy in Patients with Advanced Oral Cancer. Ann Surg Oncol 2018;25(7):2091-2097.', 'The Impact of Metronomic Adjuvant Chemotherapy in Patients with Advanced Oral Cancer', 'Hsieh', 2018, '10.1245/s10434-018-6497-3'),
    29905028: ('Cheng YJ, Tsai MH, Chiang CJ, Tsai ST, et al. Adjuvant radiotherapy after curative surgery for oral cavity squamous cell carcinoma and treatment effect of timing and duration on outcome-A Taiwan Cancer Registry national database analysis. Cancer Med 2018;7(7):3073-3083.', 'Adjuvant radiotherapy after curative surgery for oral cavity squamous cell carcinoma and treatment effect of timing and duration on outcome-A Taiwan Cancer Registry national database analysis', 'Cheng', 2018, '10.1002/cam4.1611'),
    30811281: ("Koyfman SA, Ismaila N, Crook D, D'Cruz A, et al. Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO Clinical Practice Guideline. J Clin Oncol 2019;37(20):1753-1774.", 'Management of the Neck in Squamous Cell Carcinoma of the Oral Cavity and Oropharynx: ASCO Clinical Practice Guideline', 'Koyfman', 2019, '10.1200/JCO.18.01921'),
    31090934: ('Lee NCJ, Eskander A, Park HS, Mehra S, et al. Pathologic staging changes in oral cavity squamous cell carcinoma: Stage migration and implications for adjuvant treatment. Cancer 2019;125(17):2975-2983.', 'Pathologic staging changes in oral cavity squamous cell carcinoma: Stage migration and implications for adjuvant treatment', 'Lee', 2019, '10.1002/cncr.32161'),
    31246526: ('Contreras JA, Spencer C, DeWees T, Haughey B, et al. Eliminating Postoperative Radiation to the Pathologically Node-Negative Neck: Long-Term Results of a Prospective Phase II Study. J Clin Oncol 2019;37(28):2548-2555.', 'Eliminating Postoperative Radiation to the Pathologically Node-Negative Neck: Long-Term Results of a Prospective Phase II Study', 'Contreras', 2019, '10.1200/JCO.19.00186'),
    31264118: ('Liao CT, Lee LY, Hsueh C, Lin CY, et al. Tumor Depth of Invasion (Tumor &gt; 4 cm/Depth &gt; 10 mm and Depth &gt; 20 mm) and Through Cortex/Skin Invasion are Both Valid Criteria for Classifying Tumors as pT4a in AJCC 2018 Oral Cavity Cancer Staging System. Ann Surg Oncol 2019;26(11):3663-3672.', 'Tumor Depth of Invasion (Tumor > 4 cm/Depth > 10 mm and Depth > 20 mm) and Through Cortex/Skin Invasion are Both Valid Criteria for Classifying Tumors as pT4a in AJCC 2018 Oral Cavity Cancer Staging System', 'Liao', 2019, '10.1245/s10434-019-07576-5'),
    31589006: ('Suresh K, Cramer JD. Postoperative radiation therapy vs observation for pN1 oral cavity squamous cell carcinoma. Head Neck 2019;41(12):4136-4142.', 'Postoperative radiation therapy vs observation for pN1 oral cavity squamous cell carcinoma', 'Suresh', 2019, '10.1002/hed.25958'),
    31668378: ('Waldram R, Taylor AE, Whittam S, Iyizoba-Ebozue Z, et al. Evaluation of Locoregional Recurrence Patterns Following Adjuvant (Chemo)Radiotherapy for Oral Cavity Carcinoma. Clin Oncol (R Coll Radiol) 2020;32(4):228-237.', 'Evaluation of Locoregional Recurrence Patterns Following Adjuvant (Chemo)Radiotherapy for Oral Cavity Carcinoma', 'Waldram', 2020, '10.1016/j.clon.2019.10.002'),
    31888737: ('Best CAE, Quimby AE, Best BAB, Fergusson D, et al. Evaluating the effectiveness of adjuvant radiotherapy in addition to surgery versus surgery alone at improving oncologic outcomes for early stage buccal carcinoma: a systematic review. J Otolaryngol Head Neck Surg 2019;48(1):73.', 'Evaluating the effectiveness of adjuvant radiotherapy in addition to surgery versus surgery alone at improving oncologic outcomes for early stage buccal carcinoma: a systematic review', 'Best', 2019, '10.1186/s40463-019-0396-x'),
    32126267: ('Li R, Jiang W, Dou S, Zhong L, et al. A Phase 2 Trial of Chemoradiation Therapy Using Weekly Docetaxel for High-Risk Postoperative Oral Squamous Cell Carcinoma Patients. Int J Radiat Oncol Biol Phys 2020;107(3):462-468.', 'A Phase 2 Trial of Chemoradiation Therapy Using Weekly Docetaxel for High-Risk Postoperative Oral Squamous Cell Carcinoma Patients', 'Li', 2020, '10.1016/j.ijrobp.2020.02.464'),
    32167064: ('Chaturvedi P, Prabhash K, Babu G, Kuriakose M, et al. Indian clinical practice consensus guidelines for the management of oral cavity cancer. Indian J Cancer 2020;57(Supplement):S6-S8.', 'Indian clinical practice consensus guidelines for the management of oral cavity cancer', 'Chaturvedi', 2020, '10.4103/0019-509X.278975'),
    32599499: ('Forner D, Noel CW, Wu V, Parmar A, et al. Nonsurgical management of resectable oral cavity cancer in the wake of COVID-19: A rapid review and meta-analysis. Oral Oncol 2020;109:104849.', 'Nonsurgical management of resectable oral cavity cancer in the wake of COVID-19: A rapid review and meta-analysis', 'Forner', 2020, '10.1016/j.oraloncology.2020.104849'),
    32795322: ('Lang P, Contreras J, Kalman N, Paterson C, et al. Preservation of swallowing in resected oral cavity squamous cell carcinoma: examining radiation volume effects (PRESERVE): study protocol for a randomized phase II trial. Radiat Oncol 2020;15(1):196.', 'Preservation of swallowing in resected oral cavity squamous cell carcinoma: examining radiation volume effects (PRESERVE): study protocol for a randomized phase II trial', 'Lang', 2020, '10.1186/s13014-020-01636-x'),
    32861702: ('Hosni A, Chiu K, Huang SH, Xu W, et al. Non-operative management for oral cavity carcinoma: Definitive radiation therapy as a potential alternative treatment approach. Radiother Oncol 2021;154:70-75.', 'Non-operative management for oral cavity carcinoma: Definitive radiation therapy as a potential alternative treatment approach', 'Hosni', 2021, '10.1016/j.radonc.2020.08.013'),
    32960662: ('Wozniak G, Misiołek M, Idasiak A, Dębosz-Suwińska I, et al. Randomised clinical trial on 7-days-a-week postoperative radiotherapy vs. concurrent postoperative radio-chemotherapy in locally advanced cancer of the oral cavity/oropharynx. Br J Radiol 2020;93(1116):20200288.', 'Randomised clinical trial on 7-days-a-week postoperative radiotherapy vs. concurrent postoperative radio-chemotherapy in locally advanced cancer of the oral cavity/oropharynx', 'Wozniak', 2020, '10.1259/bjr.20200288'),
    33239190: ('Machiels JP, René Leemans C, Golusinski W, Grau C, et al. Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2020;31(11):1462-1475.', 'Squamous cell carcinoma of the oral cavity, larynx, oropharynx and hypopharynx: EHNS-ESMO-ESTRO Clinical Practice Guidelines for diagnosis, treatment and follow-up', 'Machiels', 2020, '10.1016/j.annonc.2020.07.011'),
    33243168: ('Mukai Y, Hayashi Y, Koike I, Koizumi T, et al. Impact of superselective intra-arterial and systemic chemoradiotherapy for gingival carcinoma; analysis of treatment outcomes and prognostic factors. BMC Cancer 2020;20(1):1154.', 'Impact of superselective intra-arterial and systemic chemoradiotherapy for gingival carcinoma; analysis of treatment outcomes and prognostic factors', 'Mukai', 2020, '10.1186/s12885-020-07638-y'),
    33250304: ('Ferenczi Ö, Major T, Akiyama H, Fröhlich G, et al. Results of postoperative interstitial brachytherapy of resectable floor of mouth tumors. Brachytherapy 2021;20(2):376-382.', 'Results of postoperative interstitial brachytherapy of resectable floor of mouth tumors', 'Ferenczi', 2021, '10.1016/j.brachy.2020.10.008'),
    33314548: ('Liu WC, Liu HE, Kao YW, Qin L, et al. Definitive intensity-modulated radiotherapy or surgery for early oral cavity squamous cell carcinoma: Propensity-score-matched, nationwide, population-based cohort study. Head Neck 2021;43(4):1142-1152.', 'Definitive intensity-modulated radiotherapy or surgery for early oral cavity squamous cell carcinoma: Propensity-score-matched, nationwide, population-based cohort study', 'Liu', 2021, '10.1002/hed.26575'),
    33352532: ('Subramaniam N, Clark JR, Goldstein D, de Almeida J, et al. Geographical heterogeneity in the American Joint committee on Cancer oral cancer staging and prognostic implications. Oral Oncol 2021;113:105122.', 'Geographical heterogeneity in the American Joint committee on Cancer oral cancer staging and prognostic implications', 'Subramaniam', 2021, '10.1016/j.oraloncology.2020.105122'),
    33417322: ('Xiang M, Holsinger FC, Gensheimer MF, Divi V, et al. Postoperative Observation Versus Radiotherapy for Pathologic N1 Oral Cavity Squamous Cell Carcinoma. Am J Clin Oncol 2021;44(3):99-104.', 'Postoperative Observation Versus Radiotherapy for Pathologic N1 Oral Cavity Squamous Cell Carcinoma', 'Xiang', 2021, '10.1097/COC.0000000000000792'),
    33476968: ('Kao YS, Hsu Y. Adjuvant contralateral neck irradiation for oral cavity cancer - A systematic review and meta-analysis. Am J Otolaryngol 2021;42(2):102885.', 'Adjuvant contralateral neck irradiation for oral cavity cancer - A systematic review and meta-analysis', 'Kao', 2021, '10.1016/j.amjoto.2020.102885'),
    33581503: ('Liu HY, Tam L, Woody NM, Caudell J, et al. Failure rate in the untreated contralateral node negative neck of small lateralized oral cavity cancers: A multi-institutional collaborative study. Oral Oncol 2021;115:105190.', 'Failure rate in the untreated contralateral node negative neck of small lateralized oral cavity cancers: A multi-institutional collaborative study', 'Liu', 2021, '10.1016/j.oraloncology.2021.105190'),
    33808535: ('El Ayachy R, Sun R, Ka K, Laville A, et al. Pulsed Dose Rate Brachytherapy of Lip Carcinoma: Clinical Outcome and Quality of Life Analysis. Cancers (Basel) 2021;13(6):1387.', 'Pulsed Dose Rate Brachytherapy of Lip Carcinoma: Clinical Outcome and Quality of Life Analysis', 'El Ayachy', 2021, '10.3390/cancers13061387'),
    34165221: ('Membreno PV, Luttrell JB, Mamidala MP, Schwartz DL, et al. Outcomes of primary radiotherapy with or without chemotherapy for advanced oral cavity squamous cell carcinoma: Systematic review. Head Neck 2021;43(10):3165-3176.', 'Outcomes of primary radiotherapy with or without chemotherapy for advanced oral cavity squamous cell carcinoma: Systematic review', 'Membreno', 2021, '10.1002/hed.26779'),
    34462387: ('Kim HW, Kim MY, Kim CH. A systematic review of therapeutic outcomes following treatment of squamous cell carcinoma of the retromolar trigone. J Korean Assoc Oral Maxillofac Surg 2021;47(4):291-314.', 'A systematic review of therapeutic outcomes following treatment of squamous cell carcinoma of the retromolar trigone', 'Kim', 2021, '10.5125/jkaoms.2021.47.4.291'),
    34793864: ('Wennerberg J, Gebre-Medhin M, Nilsson P, Brun E, et al. Results from a prospective, randomised study on (accelerated) preoperative versus (conventional) postoperative radiotherapy in treatment of patients with resectable squamous cell carcinoma of the oral cavity - The ARTSCAN 2 study. Radiother Oncol 2022;166:26-32.', 'Results from a prospective, randomised study on (accelerated) preoperative versus (conventional) postoperative radiotherapy in treatment of patients with resectable squamous cell carcinoma of the oral cavity - The ARTSCAN 2 study', 'Wennerberg', 2022, '10.1016/j.radonc.2021.11.008'),
    34876359: ('Bajwa HK, Singareddy R, Raju AK. Long term outcomes of Carcinoma Buccal Mucosa treated with High Dose Rate Interstitial Brachytherapy. Brachytherapy 2022;21(2):224-228.', 'Long term outcomes of Carcinoma Buccal Mucosa treated with High Dose Rate Interstitial Brachytherapy', 'Bajwa', 2022, '10.1016/j.brachy.2021.10.004'),
    34885107: ('Lin CH, Lin CY, Fan KH, Hung SP, et al. Efficacy of Postoperative Unilateral Neck Irradiation in Patients with Buccal Mucosa Squamous Carcinoma with Extranodal Extension: A Propensity Score Analysis. Cancers (Basel) 2021;13(23):5997.', 'Efficacy of Postoperative Unilateral Neck Irradiation in Patients with Buccal Mucosa Squamous Carcinoma with Extranodal Extension: A Propensity Score Analysis', 'Lin', 2021, '10.3390/cancers13235997'),
    34929047: ('Parmar A, Macluskey M, Mc Goldrick N, Conway DI, et al. Interventions for the treatment of oral cavity and oropharyngeal cancer: chemotherapy. Cochrane Database Syst Rev 2021;12(12):CD006386.', 'Interventions for the treatment of oral cavity and oropharyngeal cancer: chemotherapy', 'Parmar', 2021, '10.1002/14651858.CD006386.pub4'),
    35157100: ('Takácsi-Nagy Z, Ferenczi Ö, Major T, Akiyama H, et al. Results of sole postoperative interstitial, high-dose-rate brachytherapy of T1-2 tongue tumours. Strahlenther Onkol 2022;198(9):812-819.', 'Results of sole postoperative interstitial, high-dose-rate brachytherapy of T1-2 tongue tumours', 'Takácsi-Nagy', 2022, '10.1007/s00066-022-01901-w'),
    35367787: ('Patil V, Noronha V, Joshi A, Menon N, et al. RMAC study: A randomized study for evaluation of metronomic adjuvant chemotherapy in recurrent head and neck cancers post salvage surgical resection in those who are ineligible for re-irradiation. Oral Oncol 2022;128:105816.', 'RMAC study: A randomized study for evaluation of metronomic adjuvant chemotherapy in recurrent head and neck cancers post salvage surgical resection in those who are ineligible for re-irradiation', 'Patil', 2022, '10.1016/j.oraloncology.2022.105816'),
    36632292: ('Bandyopadhyay A, Ghosh AK, Chhatui B, Bagchi B, et al. Pattern of locoregional failure in postoperative cases of locally advanced carcinoma of buccal mucosa treated with unilateral versus bilateral neck radiation: lesson learned from a basic practice setup. Rep Pract Oncol Radiother 2022;27(6):990-1000.', 'Pattern of locoregional failure in postoperative cases of locally advanced carcinoma of buccal mucosa treated with unilateral versus bilateral neck radiation: lesson learned from a basic practice setup', 'Bandyopadhyay', 2022, '10.5603/RPOR.a2022.0117'),
    36669426: ('Laskar SG, Chaukar D, Deshpande M, Chatterjee A, et al. Oral cavity adjuvant therapy (OCAT) -a phase III, randomized controlled trial of surgery followed by conventional RT (5 fr/wk) versus concurrent CT-RT versus accelerated RT (6fr/wk) in locally advanced, resectable, squamous cell carcinoma of oral cavity. Eur J Cancer 2023;181:179-187.', 'Oral cavity adjuvant therapy (OCAT) -a phase III, randomized controlled trial of surgery followed by conventional RT (5 fr/wk) versus concurrent CT-RT versus accelerated RT (6fr/wk) in locally advanced, resectable, squamous cell carcinoma of oral cavity', 'Laskar', 2023, '10.1016/j.ejca.2022.12.016'),
    36980719: ('Kämmerer PW, Tribius S, Cohrs L, Engler G, et al. Adjuvant Radiotherapy in Patients with Squamous Cell Carcinoma of the Oral Cavity or Oropharynx and Solitary Ipsilateral Lymph Node Metastasis (pN1)-A Prospective Multicentric Cohort Study. Cancers (Basel) 2023;15(6):1833.', 'Adjuvant Radiotherapy in Patients with Squamous Cell Carcinoma of the Oral Cavity or Oropharynx and Solitary Ipsilateral Lymph Node Metastasis (pN1)-A Prospective Multicentric Cohort Study', 'Kämmerer', 2023, '10.3390/cancers15061833'),
    37246617: ("Razavian NB, Shenker RF, D'Agostino RB, Hughes RT. Association of ipsilateral radiation therapy with contralateral lymph node failure in patients with squamous cell carcinoma of the oral cavity: A systematic review and meta-analysis. Head Neck 2023;45(8):1967-1974.", 'Association of ipsilateral radiation therapy with contralateral lymph node failure in patients with squamous cell carcinoma of the oral cavity: A systematic review and meta-analysis', 'Razavian', 2023, '10.1002/hed.27421'),
    37380084: ('Moon DH, Avkshtol V, Vo D, Ahn C, et al. HYPORT: Phase 1 Study of 3-Week Hypofractionated Postoperative Radiation Therapy for Head and Neck Squamous Cell Carcinoma. Int J Radiat Oncol Biol Phys 2024;118(1):157-164.', 'HYPORT: Phase 1 Study of 3-Week Hypofractionated Postoperative Radiation Therapy for Head and Neck Squamous Cell Carcinoma', 'Moon', 2024, '10.1016/j.ijrobp.2023.06.010'),
    37384061: ('Patil V, Noronha V, Menon N, Mathrudev V, et al. Metronomic adjuvant chemotherapy evaluation in locally advanced head and neck cancers post radical chemoradiation - a randomised trial. Lancet Reg Health Southeast Asia 2023;12:100162.', 'Metronomic adjuvant chemotherapy evaluation in locally advanced head and neck cancers post radical chemoradiation - a randomised trial', 'Patil', 2023, '10.1016/j.lansea.2023.100162'),
    37698539: ('Gilja S, Barlow J, Kumar A, Berger MH, et al. Evaluating depth of invasion across oral cavity subsites as part of the AJCC 8th edition T staging criteria for oral cavity squamous cell carcinoma. Head Neck 2023;45(11):2780-2788.', 'Evaluating depth of invasion across oral cavity subsites as part of the AJCC 8th edition T staging criteria for oral cavity squamous cell carcinoma', 'Gilja', 2023, '10.1002/hed.27497'),
    37937735: ('Wang RS, Chow MS, Gordon AJ, Santacatterina M, et al. Adjuvant Radiotherapy in Moderately Advanced (T3) Oral Cavity Cancers. Laryngoscope 2024;134(5):2236-2242.', 'Adjuvant Radiotherapy in Moderately Advanced (T3) Oral Cavity Cancers', 'Wang', 2024, '10.1002/lary.31161'),
    37975480: ('Festa BM, Costantino A, Pace GM, Petruzzi G, et al. Impact of Adjuvant Radiotherapy in Squamous Cell Carcinoma of the Oral Cavity with Perineural Invasion. Laryngoscope 2024;134(5):2019-2027.', 'Impact of Adjuvant Radiotherapy in Squamous Cell Carcinoma of the Oral Cavity with Perineural Invasion', 'Festa', 2024, '10.1002/lary.31148'),
    38072744: ('Cuenin M, Salleron J, Peiffert D, Meknaci É, et al. Interstitial brachytherapy for lip carcinomas: Comparison between Ir-192 low-dose-rate and high-dose-rate treatment. Cancer Radiother 2024;28(2):145-151.', 'Interstitial brachytherapy for lip carcinomas: Comparison between Ir-192 low-dose-rate and high-dose-rate treatment', 'Cuenin', 2024, '10.1016/j.canrad.2023.06.031'),
    38108835: ('Draghini L, Lancellotta V, Fionda B, De Angeli M, et al. Can interventional radiotherapy (brachytherapy) be an alternative to surgery in early-stage oral cavity cancer? A systematic review. Strahlenther Onkol 2024;200(5):367-376.', 'Can interventional radiotherapy (brachytherapy) be an alternative to surgery in early-stage oral cavity cancer? A systematic review', 'Draghini', 2024, '10.1007/s00066-023-02184-5'),
    38300601: ('Harley RJ, Iheagwara UK, Faraji F, Sridharan S, et al. Postoperative Radiotherapy and Survival in Oral Cavity Squamous Cell Carcinoma With Mandibulectomy. JAMA Otolaryngol Head Neck Surg 2024;150(3):233-239.', 'Postoperative Radiotherapy and Survival in Oral Cavity Squamous Cell Carcinoma With Mandibulectomy', 'Harley', 2024, '10.1001/jamaoto.2023.4444'),
    38365518: ('Swain M, Budrukkar A, Murthy V, Pai P, et al. Contralateral Nodal Relapse in Well-lateralised Oral Cavity Cancers Treated Uniformly with Ipsilateral Surgery and Adjuvant Radiotherapy With or Without Concurrent Chemotherapy: a Retrospective Study. Clin Oncol (R Coll Radiol) 2024;36(5):278-286.', 'Contralateral Nodal Relapse in Well-lateralised Oral Cavity Cancers Treated Uniformly with Ipsilateral Surgery and Adjuvant Radiotherapy With or Without Concurrent Chemotherapy: a Retrospective Study', 'Swain', 2024, '10.1016/j.clon.2024.02.003'),
    38482835: ('Homer JJ, Winter SC, Abbey EC, Aga H, et al. Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition. J Laryngol Otol 2024;138(S1):S1-S224.', 'Head and Neck Cancer: United Kingdom National Multidisciplinary Guidelines, Sixth Edition', 'Homer', 2024, '10.1017/S0022215123001615'),
    38751691: ('Tsai TY, Chiang PC, Yap WK, Huang Y, et al. Postoperative radiotherapy versus surgery alone in pN1 oral cavity cancer patients: A meta-analysis. Laryngoscope Investig Otolaryngol 2024;9(3):e1260.', 'Postoperative radiotherapy versus surgery alone in pN1 oral cavity cancer patients: A meta-analysis', 'Tsai', 2024, '10.1002/lio2.1260'),
    38770540: ('Lin CY, Chen WC, Wen YW, Fan KH, et al. Comparing the clinical outcomes of initial surgery and primary definitive radiotherapy with a dosage of 6600 cGy or higher in cT1-2N0M0 oral cavity squamous cell carcinoma: A nationwide cohort study. Cancer Med 2024;13(10):e7127.', 'Comparing the clinical outcomes of initial surgery and primary definitive radiotherapy with a dosage of 6600 cGy or higher in cT1-2N0M0 oral cavity squamous cell carcinoma: A nationwide cohort study', 'Lin', 2024, '10.1002/cam4.7127'),
    38772792: ('de Almeida-Silva LA, Lupp JDS, Sobral-Silva LA, Dos Santos LAR, et al. The incidence of osteoradionecrosis of the jaws in oral cavity cancer patients treated with intensity-modulated radiotherapy: a systematic review and meta-analysis. Oral Surg Oral Med Oral Pathol Oral Radiol 2024;138(1):66-78.', 'The incidence of osteoradionecrosis of the jaws in oral cavity cancer patients treated with intensity-modulated radiotherapy: a systematic review and meta-analysis', 'de Almeida-Silva', 2024, '10.1016/j.oooo.2024.04.008'),
    39075531: ('Jiang W, Chen L, Li R, Li J, et al. Postoperative radiotherapy with docetaxel versus cisplatin for high-risk oral squamous cell carcinoma: a randomized phase II trial with exploratory analysis of ITGB1 as a potential predictive biomarker. BMC Med 2024;22(1):314.', 'Postoperative radiotherapy with docetaxel versus cisplatin for high-risk oral squamous cell carcinoma: a randomized phase II trial with exploratory analysis of ITGB1 as a potential predictive biomarker', 'Jiang', 2024, '10.1186/s12916-024-03541-6'),
    39284416: ('Guinot JL, Bacorro W, Budrukkar A, Bussu F, et al. GEC-ESTRO recommendations for head &amp; neck cancer brachytherapy (interventional radiotherapy): 2nd update with focus on HDR and PDR. Radiother Oncol 2024;201:110533.', 'GEC-ESTRO recommendations for head & neck cancer brachytherapy (interventional radiotherapy): 2nd update with focus on HDR and PDR', 'Guinot', 2024, '10.1016/j.radonc.2024.110533'),
    39456017: ('Tsai YT, Chen WC, Wen YW, Lin CY, et al. Prognostic significance of adjuvant therapy and specific radiation dosages in Taiwanese patients with oral cavity cancer and extra-nodal extension: a nationwide cohort study. BMC Cancer 2024;24(1):1320.', 'Prognostic significance of adjuvant therapy and specific radiation dosages in Taiwanese patients with oral cavity cancer and extra-nodal extension: a nationwide cohort study', 'Tsai', 2024, '10.1186/s12885-024-13048-1'),
    39672329: ('Yuan S, Chen J, Cheng G, Deng S, et al. The role of postoperative radiation therapy in early-stage tongue carcinoma: A systematic review and meta-analysis. J Stomatol Oral Maxillofac Surg 2025;126(3S):102192.', 'The role of postoperative radiation therapy in early-stage tongue carcinoma: A systematic review and meta-analysis', 'Yuan', 2025, '10.1016/j.jormas.2024.102192'),
    39721909: ('Kurita H, Uzawa N, Nakayama H, Abe T, et al. Japanese clinical practice guidelines for oral cancer, 2023. Int J Oral Maxillofac Surg 2025;54(5):461-476.', 'Japanese clinical practice guidelines for oral cancer, 2023', 'Kurita', 2025, '10.1016/j.ijom.2024.11.012'),
    39737575: ('Shenoy S, Mallick A, Pati S, Chatterjee S, et al. Outcomes of Radical Radiotherapy (RT) or Chemoradiotherapy (CRT) in Surgically Inoperable Advanced Oral Cavity Cancer: A Single Center Experience. Head Neck 2025;47(5):1447-1454.', 'Outcomes of Radical Radiotherapy (RT) or Chemoradiotherapy (CRT) in Surgically Inoperable Advanced Oral Cavity Cancer: A Single Center Experience', 'Shenoy', 2025, '10.1002/hed.28055'),
    39879895: ('Hua CH, Lin JC, Wen YW, Kang CJ, et al. Is postoperative adjuvant therapy necessary for pT3N0 oral cavity squamous cell carcinoma?. Oral Oncol 2025;162:107198.', 'Is postoperative adjuvant therapy necessary for pT3N0 oral cavity squamous cell carcinoma?', 'Hua', 2025, '10.1016/j.oraloncology.2025.107198'),
    39911765: ('Schweizer C, Strnad V, Lotter M, Kreppner S, et al. Postoperative brachytherapy alone for 217 patients with early-stage oral cavity squamous cell carcinoma. Clin Transl Radiat Oncol 2025;51:100922.', 'Postoperative brachytherapy alone for 217 patients with early-stage oral cavity squamous cell carcinoma', 'Schweizer', 2025, '10.1016/j.ctro.2025.100922'),
    39938471: ('Colevas AD, Cmelak AJ, Pfister DG, Spencer S, et al. NCCN Guidelines® Insights: Head and Neck Cancers, Version 2.2025. J Natl Compr Canc Netw 2025;23(2):2-11.', 'NCCN Guidelines® Insights: Head and Neck Cancers, Version 2.2025', 'Colevas', 2025, '10.6004/jnccn.2025.0007'),
    40062517: ('García-Consuegra A, Gimeno-Morales M, Cambeiro M, López-Picazo JM, et al. Prospective Registry Trial of Adjuvant High-Dose Rate Brachytherapy in Unirradiated Head and Neck Cancer: 20-Year Data. Head Neck 2025;47(8):2166-2173.', 'Prospective Registry Trial of Adjuvant High-Dose Rate Brachytherapy in Unirradiated Head and Neck Cancer: 20-Year Data', 'García-Consuegra', 2025, '10.1002/hed.28131'),
    40075709: ('Rao KN, Sreeram MP, de Bree R, Mendenhall WM, et al. The Oncological Outcome of Postoperative Radiotherapy in Patients with Node-Negative Early-Stage (T1/T2/N0) Oral Squamous Cell Carcinoma and Perineural Invasion: A Meta-Analysis. Cancers (Basel) 2025;17(5):862.', 'The Oncological Outcome of Postoperative Radiotherapy in Patients with Node-Negative Early-Stage (T1/T2/N0) Oral Squamous Cell Carcinoma and Perineural Invasion: A Meta-Analysis', 'Rao', 2025, '10.3390/cancers17050862'),
    40184884: ('Tsai YT, Wen YW, Tsai TY, Lin CY, et al. Pathological primary tumor status, rather than adjuvant therapy, predicts survival outcomes in pT1-3N1M0 oral cavity squamous cell carcinoma: A nationwide cohort study. Oral Oncol 2025;164:107289.', 'Pathological primary tumor status, rather than adjuvant therapy, predicts survival outcomes in pT1-3N1M0 oral cavity squamous cell carcinoma: A nationwide cohort study', 'Tsai', 2025, '10.1016/j.oraloncology.2025.107289'),
    40194704: ('Evans M, Bonomo P, Chan PC, Chua MLK, et al. Post-operative radiotherapy for oral cavity squamous cell carcinoma: Review of the data guiding the selection and the delineation of post-operative target volumes. Radiother Oncol 2025;207:110880.', 'Post-operative radiotherapy for oral cavity squamous cell carcinoma: Review of the data guiding the selection and the delineation of post-operative target volumes', 'Evans', 2025, '10.1016/j.radonc.2025.110880'),
    40258417: ('Kreike B, Al-Mamgani A, van Werkhoven E, Beugeling M, et al. Postoperative radiotherapy for oral cavity cancer with or without elective neck radiotherapy of the pN0 en bloc dissected neck: oncologic outcomes and late toxicity. Radiother Oncol 2025;208:110896.', 'Postoperative radiotherapy for oral cavity cancer with or without elective neck radiotherapy of the pN0 en bloc dissected neck: oncologic outcomes and late toxicity', 'Kreike', 2025, '10.1016/j.radonc.2025.110896'),
    40378623: ('Abdulkadir MK, Appalanaido GK, Musa MY, Jalil JB, et al. Sole high dose-rate interstitial brachytherapy for early-stage tongue cancer: A systematic review. Cancer Radiother 2025;29(3):104626.', 'Sole high dose-rate interstitial brachytherapy for early-stage tongue cancer: A systematic review', 'Abdulkadir', 2025, '10.1016/j.canrad.2025.104626'),
    40409369: ('Laskar SG, Sood S, Chatterjee A, Sinha S, et al. Presentation and outcomes of second primary malignancies (SPMs) in locally advanced oral cavity squamous carcinoma (LA-OSCC): Secondary analysis of a phase III randomised control trial (NCT00193843). Radiother Oncol 2025;209:110944.', 'Presentation and outcomes of second primary malignancies (SPMs) in locally advanced oral cavity squamous carcinoma (LA-OSCC): Secondary analysis of a phase III randomised control trial (NCT00193843)', 'Laskar', 2025, '10.1016/j.radonc.2025.110944'),
    40411928: ('Blache A, Lequesne J, Christy F, Preudhomme R, et al. Patterns of relapse after postoperative radiotherapy in patients with oral cavity cancer and a flap. Cancer Radiother 2025;29(3):104642.', 'Patterns of relapse after postoperative radiotherapy in patients with oral cavity cancer and a flap', 'Blache', 2025, '10.1016/j.canrad.2025.104642'),
    40460604: ('Doll C, Hofmann E, Trelinska-Finger A, Heiland M, et al. Benefit from adjuvant radiotherapy in early-stage oral cavity and oropharyngeal cancer with solitary ipsilateral lymph node metastasis - A population-based study on German cancer registry data. Oral Oncol 2025;167:107384.', 'Benefit from adjuvant radiotherapy in early-stage oral cavity and oropharyngeal cancer with solitary ipsilateral lymph node metastasis - A population-based study on German cancer registry data', 'Doll', 2025, '10.1016/j.oraloncology.2025.107384'),
    40515490: ('Carlwig K, Gebre-Medhin M, Greiff L, Hällman P, et al. Preoperative Radiotherapy Does Not Increase the Risk for Early Complications Following Surgery for Oral Cancer: A Study on Data From the Randomized ARTSCAN 2 Trial. J Otolaryngol Head Neck Surg 2025;54:19160216251345473.', 'Preoperative Radiotherapy Does Not Increase the Risk for Early Complications Following Surgery for Oral Cancer: A Study on Data From the Randomized ARTSCAN 2 Trial', 'Carlwig', 2025, '10.1177/19160216251345473'),
    40531540: ('Manojlovic-Kolarski M, Su S, Weinreb I, Calvisi R, et al. Adjuvant Chemoradiotherapy for Oral Cavity SCC With Minor and Major Extranodal Extension. JAMA Otolaryngol Head Neck Surg 2025;151(8):785-794.', 'Adjuvant Chemoradiotherapy for Oral Cavity SCC With Minor and Major Extranodal Extension', 'Manojlovic-Kolarski', 2025, '10.1001/jamaoto.2025.1721'),
    40539334: ('Li L, Ma Y, Guo X, Sun S, et al. Patterns of Regional Failure in Patients With Oral Cavity Squamous Cell Carcinoma After Radical Surgery: Insight for Neck Management Optimization. Head Neck 2025;47(11):3047-3057.', 'Patterns of Regional Failure in Patients With Oral Cavity Squamous Cell Carcinoma After Radical Surgery: Insight for Neck Management Optimization', 'Li', 2025, '10.1002/hed.28207'),
    40616538: ('Aishna, Gupta S, Singh AP, Agrawal V. A prospective comparative study of pre-op chemoradiotherapy followed by surgery versus upfront surgery followed by adjuvant chemoradiotherapy in locally advanced borderline resectable oral cavity cancer. J Cancer Res Ther 2025;21(3):567-575.', 'A prospective comparative study of pre-op chemoradiotherapy followed by surgery versus upfront surgery followed by adjuvant chemoradiotherapy in locally advanced borderline resectable oral cavity cancer', 'Aishna', 2025, '10.4103/jcrt.jcrt_1317_24'),
    40782527: ('Treechairusame T, Singh A, Dee EC, Oh JH, et al. Osteoradionecrosis as a complication following post-operative intensity-modulated radiation therapy or proton therapy for oral cavity cancer. Oral Oncol 2025;168:107581.', 'Osteoradionecrosis as a complication following post-operative intensity-modulated radiation therapy or proton therapy for oral cavity cancer', 'Treechairusame', 2025, '10.1016/j.oraloncology.2025.107581'),
    40792421: ('Ghosh Laskar S, Kumar A, Adhau A, Sinha S, et al. Rethinking Radiation Therapy for Perineural Invasion in Oral Cancer: Does More Coverage Improve Outcomes?. Cancer Med 2025;14(15):e71134.', 'Rethinking Radiation Therapy for Perineural Invasion in Oral Cancer: Does More Coverage Improve Outcomes?', 'Ghosh Laskar', 2025, '10.1002/cam4.71134'),
    40816130: ('Mrosk F, Vertic V, Richter M, Knödler L, et al. Clinical and oncological outcome in locoregional advanced oral squamous cell carcinoma treated by primary chemoradiation. Oral Oncol 2025;168:107601.', 'Clinical and oncological outcome in locoregional advanced oral squamous cell carcinoma treated by primary chemoradiation', 'Mrosk', 2025, '10.1016/j.oraloncology.2025.107601'),
    40925473: ('Evans M, Bonomo P, Chan PC, Chua MLK, et al. Delineation of the post-operative primary tumour and nodal clinical target volumes in oral cavity squamous cell carcinoma: European Society for Radiotherapy and Oncology (ESTRO) clinical guidelines. Radiother Oncol 2025;212:111135.', 'Delineation of the post-operative primary tumour and nodal clinical target volumes in oral cavity squamous cell carcinoma: European Society for Radiotherapy and Oncology (ESTRO) clinical guidelines', 'Evans', 2025, '10.1016/j.radonc.2025.111135'),
    40953868: ('Thariat J, Leconte A, Lequesne J, Vela A, et al. Flap sparing in postoperative radiotherapy versus standard flap-agnostic radiotherapy of oral cavity cancers (OPTIFLAP): protocol for a de-escalation, randomised, non-inferiority, phase III trial. BMJ Open 2025;15(9):e109094.', 'Flap sparing in postoperative radiotherapy versus standard flap-agnostic radiotherapy of oral cavity cancers (OPTIFLAP): protocol for a de-escalation, randomised, non-inferiority, phase III trial', 'Thariat', 2025, '10.1136/bmjopen-2025-109094'),
    40972905: ('Gau M, Su J, Huang SH, Alfaraj FA, et al. Nomogram for Risk-Adaptive Estimation of the Locoregional Control Benefit Following Postoperative Radiation Therapy for Pathologic N0 Oral Cavity Cancer: A Retrospective Analysis. Int J Radiat Oncol Biol Phys 2026;124(2):328-339.', 'Nomogram for Risk-Adaptive Estimation of the Locoregional Control Benefit Following Postoperative Radiation Therapy for Pathologic N0 Oral Cavity Cancer: A Retrospective Analysis', 'Gau', 2026, '10.1016/j.ijrobp.2025.09.011'),
    41223564: ('Okura M, Yamakawa N, Otsuru M, Hasegawa T, et al. T4a classification for oral cancer using mandibular canal invasion instead of bone marrow invasion in the TNM staging system. Oral Oncol 2025;171:107771.', 'T4a classification for oral cancer using mandibular canal invasion instead of bone marrow invasion in the TNM staging system', 'Okura', 2025, '10.1016/j.oraloncology.2025.107771'),
    41330330: ('El Houat Y, Lapeyre M, Renard S, Racadot S, et al. Radiotherapy for oral cavity cancers: 2025 update. Cancer Radiother 2025;29(7-8):104771.', 'Radiotherapy for oral cavity cancers: 2025 update', 'El Houat', 2025, '10.1016/j.canrad.2025.104771'),
    41371164: ('Sinha S, Ghosh Laskar S, Dhingra S, Kumar A, et al. Avoiding Adjuvant Prophylactic Neck Irradiation in Lateralized Oral Cavity Cancer (APRON). Clin Oncol (R Coll Radiol) 2026;49:103980.', 'Avoiding Adjuvant Prophylactic Neck Irradiation in Lateralized Oral Cavity Cancer (APRON)', 'Sinha', 2026, '10.1016/j.clon.2025.103980'),
    41585146: ('Hung KF, Wang YP, Sun YC, Lin ZQ, et al. Adjuvant metronomic tegafur-uracil is associated with poorer outcomes and unfavorable histopathologic progression in oral squamous cell carcinomas. J Dent Sci 2026;21(1):515-523.', 'Adjuvant metronomic tegafur-uracil is associated with poorer outcomes and unfavorable histopathologic progression in oral squamous cell carcinomas', 'Hung', 2026, '10.1016/j.jds.2025.10.023'),
    41632122: ('Biau J, Sun X, Liem X, Faivre JC, et al. Postoperative SBRT and Severe Late Toxic Effects in Early-Stage Oropharyngeal and Oral Cavity Cancers: The STEREOPOSTOP-GORTEC 2017-03 Nonrandomized Clinical Trial. JAMA Netw Open 2025;8(12):e2549975.', 'Postoperative SBRT and Severe Late Toxic Effects in Early-Stage Oropharyngeal and Oral Cavity Cancers: The STEREOPOSTOP-GORTEC 2017-03 Nonrandomized Clinical Trial', 'Biau', 2025, '10.1001/jamanetworkopen.2025.49975'),
    41681838: ('Teh BG, Kobayashi W, Kubota K, Kakehata S, et al. Should Super-Selective Intra-Arterial Chemoradiotherapy Be Prioritized over Surgical Resection for Locally Advanced Oral Cavity Cancer?. Cancers (Basel) 2026;18(3):365.', 'Should Super-Selective Intra-Arterial Chemoradiotherapy Be Prioritized over Surgical Resection for Locally Advanced Oral Cavity Cancer?', 'Teh', 2026, '10.3390/cancers18030365'),
    41697470: ('Huang TY, Liao LJ, Cheng YP, Hsu WL, et al. Refining Postoperative Radiotherapy in Early-Stage Oral Squamous Cell Carcinoma: Impact of Perineural and Lymphovascular Invasion. Ann Surg Oncol 2026;33(5):4779-4789.', 'Refining Postoperative Radiotherapy in Early-Stage Oral Squamous Cell Carcinoma: Impact of Perineural and Lymphovascular Invasion', 'Huang', 2026, '10.1245/s10434-026-19181-4'),
    41702133: ('Kovarik PD, Iqbal MS, Davidson Z, Patil R, et al. High Incidence of Mandibular Osteoradionecrosis After Radiotherapy for Oral Cavity: Time for Rebalancing Risks and Benefits. Clin Oncol (R Coll Radiol) 2026;52:104064.', 'High Incidence of Mandibular Osteoradionecrosis After Radiotherapy for Oral Cavity: Time for Rebalancing Risks and Benefits', 'Kovarik', 2026, '10.1016/j.clon.2026.104064'),
    41843267: ('Arrazubi V, Iglesias L, Oliva M, Pérez Segura P, et al. SEOM-TTCC clinical guidelines for the treatment of head and neck cancer (2025). Clin Transl Oncol 2026;28(6):2056-2067.', 'SEOM-TTCC clinical guidelines for the treatment of head and neck cancer (2025)', 'Arrazubi', 2026, '10.1007/s12094-026-04240-9'),
    42111429: ('Farley A, Petery T, Dick N, Sackett J, et al. Osteoradionecrosis After Modern Radiotherapy for Oral Cavity Cancer: Incidence and Risk Factors. Laryngoscope Investig Otolaryngol 2026;11(3):e70431.', 'Osteoradionecrosis After Modern Radiotherapy for Oral Cavity Cancer: Incidence and Risk Factors', 'Farley', 2026, '10.1002/lio2.70431'),
    42179829: ('Vadgaonkar RA, Chandwani M, Pusarla C, Kavutarapu SK, et al. Commencement of Hypofractionated Adjuvant Radiation Therapy in Intermediate-Risk Oral Cavity Cancer: A Phase 1 Study Protocol (CHARIOT-1). Adv Radiat Oncol 2026;11(7):102055.', 'Commencement of Hypofractionated Adjuvant Radiation Therapy in Intermediate-Risk Oral Cavity Cancer: A Phase 1 Study Protocol (CHARIOT-1)', 'Vadgaonkar', 2026, '10.1016/j.adro.2026.102055'),
    42298898: ('Mirallié M, Modesto A, Pajiep M, Vergez S, et al. Safe Omission of Postoperative Neck Irradiation in Selected pN0 Patients With Locally Advanced Oral Cavity Squamous Cell Carcinoma. Head Neck 2026;48(12):3277-3285.', 'Safe Omission of Postoperative Neck Irradiation in Selected pN0 Patients With Locally Advanced Oral Cavity Squamous Cell Carcinoma', 'Mirallié', 2026, '10.1002/hed.70325'),
    42431267: ('Carlwig K, Jarl J, Nilsson P, Rasmusson E, et al. Quality of life and cost-effectiveness of preoperative accelerated versus postoperative conventional radiotherapy for oral cavity cancer: Results from the randomised ARTSCAN 2 trial. Radiother Oncol 2026;222:111688.', 'Quality of life and cost-effectiveness of preoperative accelerated versus postoperative conventional radiotherapy for oral cavity cancer: Results from the randomised ARTSCAN 2 trial', 'Carlwig', 2026, '10.1016/j.radonc.2026.111688'),
    42522996: ('Lin KC, Chang CL, Chen WM, Shia BC, et al. Surgery Versus Radiotherapy in Older Adults with Oral Cavity Cancer: A Nationwide Comparative Effectiveness Study. J Otolaryngol Head Neck Surg 2026;55:19160216261468732.', 'Surgery Versus Radiotherapy in Older Adults with Oral Cavity Cancer: A Nationwide Comparative Effectiveness Study', 'Lin', 2026, '10.1177/19160216261468732'),
    42749629: ('Kim D, Kim D, Kim W, Nam J, et al. Relapse Patterns After Flap-Sparing Postoperative Radiotherapy in Oral Cavity Cancer. Head Neck 2026.', 'Relapse Patterns After Flap-Sparing Postoperative Radiotherapy in Oral Cavity Cancer', 'Kim', 2026, '10.1002/hed.70484'),
    42878801: ('Blaurock M, Schafhausen P, Zech HB. [Nonimmunological systemic therapies in head and neck cancer : Cytotoxic, targeted, EGFR-directed, and supportive approaches at ASCO 2026]. HNO 2026;74(12):838-845.', '[Nonimmunological systemic therapies in head and neck cancer : Cytotoxic, targeted, EGFR-directed, and supportive approaches at ASCO 2026]', 'Blaurock', 2026, '10.1007/s00106-026-01822-5'),
    42927708: ('Alkhateeb A, Hawas B, Brinks R, Hassfeld S, et al. Postoperative radiotherapy for early oral squamous cell carcinoma with a single ipsilateral lymph node metastasis - a retrospective cohort study. J Craniomaxillofac Surg 2026;54(12):109925.', 'Postoperative radiotherapy for early oral squamous cell carcinoma with a single ipsilateral lymph node metastasis - a retrospective cohort study', 'Alkhateeb', 2026, '10.1016/j.jcms.2026.109925'),
    43047546: ('Obialo N, Tagdiwala PA, Cassidy O, Schilling C, et al. A systematic review: is contralateral elective neck dissection or neck radiotherapy indicated in lateralised cT3/T4 N0 oral squamous cell carcinoma?. Front Oncol 2026;16:1944716.', 'A systematic review: is contralateral elective neck dissection or neck radiotherapy indicated in lateralised cT3/T4 N0 oral squamous cell carcinoma?', 'Obialo', 2026, '10.3389/fonc.2026.1944716'),
    43111123: ('Rühle A, Lofranco LB, Su J, Hosni A, et al. Risk-dependent impact of delayed postoperative radiotherapy in oral cavity squamous cell carcinoma. Oral Oncol 2027;184:108255.', 'Risk-dependent impact of delayed postoperative radiotherapy in oral cavity squamous cell carcinoma', 'Rühle', 2027, '10.1016/j.oraloncology.2026.108255'),
    43227617: ('Frei C, Balermpas P, von der Grün J, Rödel C, et al. De-intensification of postoperative radiotherapy in HNSCC by omitting contralateral elective neck irradiation - final results of the prospective, multicentric DIREKHT trial. Oral Oncol 2026;185:108289.', 'De-intensification of postoperative radiotherapy in HNSCC by omitting contralateral elective neck irradiation - final results of the prospective, multicentric DIREKHT trial', 'Frei', 2026, '10.1016/j.oraloncology.2026.108289'),
}


def c(p, cong=False):
    """Citation with doi and PubMed links."""
    t = R[p]
    return t[0] + sp(PL(t[1], t[2], t[3], pmid=p, doi=t[4]))


def ab(*ps):
    """'Read at' links to the PubMed abstracts."""
    return [("PubMed abstract" + (f", {R[p][2]} {R[p][3]}" if len(ps) > 1 else ""), f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for p in ps]


def line(p, text):
    """One study of a grouped entry: findings first, then the citation."""
    return (text, [c(p)])


# ============================================================== staging
STAGING = HTML("after:Staging", """<h4>Current T categories: the corrected 8th edition and UICC TNM 9 (added December 2026)</h4>
<p>The T4a line of the original text below lacks one criterion. A correction to the 8th edition by AJCC and UICC added <b>tumour more than 4 cm with depth of invasion (DOI) more than 10 mm</b> to T4a, and limited T3 for tumours above 4 cm to DOI 10 mm or less. The 9th edition of the UICC TNM (published 2025, for tumours diagnosed from 1 January 2026) prints this wording. The sources date the correction differently (2018 in Radiopaedia, October 2020 in Tagliabue 2022). DOI above 20 mm, an earlier pT4a criterion according to Liao 2019, is no longer in the definition.</p>
<table>
<tr><th>T</th><th>UICC TNM 9, oral cavity and mucosal lip (summary)</th></tr>
<tr><td>T1</td><td>2 cm or less and DOI 5 mm or less</td></tr>
<tr><td>T2</td><td>2 cm or less with DOI above 5 mm; or above 2 to 4 cm with DOI 10 mm or less</td></tr>
<tr><td>T3</td><td>above 2 to 4 cm with DOI above 10 mm; or above 4 cm with DOI 10 mm or less. In the 8th edition the first part reads "any tumour with DOI above 10 mm", so a tumour of 2 cm or less with DOI above 10 mm was T3 there, while the UICC 9 text places it in T2</td></tr>
<tr><td>T4a</td><td>above 4 cm with DOI above 10 mm; or invasion through the cortical bone of mandible or maxilla (with spongiosa involved), maxillary sinus, or skin of the face. Superficial erosion of bone or tooth socket by a gingival primary, and superficial invasion of the adjacent skin (dry vermilion, vermilion border) from the mucosal lip, are not enough</td></tr>
<tr><td>T4b</td><td>masticator space, pterygoid plates, skull base, or encasement of the internal carotid artery</td></tr>
</table>
<ul>
<li>Changes in version 9 for this site, according to the UICC TNM committee: no major changes; the vermilion border of the lip and the commissure move to the skin classification, and superficial skin invasion from the mucosal lip no longer makes T4a.</li>
<li>N category, details that the original list below shortens: cN3b needs <b>clinically overt</b> extranodal extension (ENE), and imaging evidence alone is not sufficient in the 8th edition. pN2a includes a single ipsilateral node of 3 cm or less with ENE. pN3b is a single ipsilateral node above 3 cm with ENE, any ENE when several, bilateral or contralateral nodes are involved, or a single contralateral node of any size with ENE.</li>
<li class="src">Read at: """ + "; ".join([
    a("https://www.rcpath.org/asset/16002F7A%2D2E17%2D4B6D%2D87A45A47C3947A04", "Royal College of Pathologists, TNM 9 appendix"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13432304/", "Brierley 2026 (UICC TNM committee), full text"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13615012/", "Sauter 2026, full text (German)"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9131996/", "Tagliabue 2022, full text (dates the correction to October 2020)"),
    a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8207747/", "Pathology review with the N tables"),
    a("https://radiopaedia.org/articles/oral-cavity-carcinoma-staging", "Radiopaedia, T staging"),
    a("https://radiopaedia.org/articles/cervical-lymph-node-staging", "Radiopaedia, N staging")]) + """</li>
</ul>""")

STAGE_VAL = E("Validation of the 8th edition in oral cavity cancer", "main series and registry analyses, 7th vs 8th edition", [
    line(29658104, "US National Cancer Database, 39,361 patients: 10.0% moved to a higher pathological stage; concordance index 0.699 with the 7th and 0.704 with the 8th edition (pathological), 0.714 and 0.715 (clinical). A slight improvement."),
    line(31090934, "National Cancer Database, 5580 patients with full pathological stage: 24.8% upstaged. Tumours moved from pT1 to pT3 by DOI had better 5-year OS than the other pT3 tumours (71.7% vs 43.7%). In upstaged pT3N0, post-operative RT was associated with a lower risk of death, HR 0.56 (95% CI 0.33-0.95), p=0.03."),
    line(33352532, "Eight centres in Australia, North America and Asia, 4710 patients: more complexity and no gain in prediction for overall stage; DOI and ENE differed by region, so stage migration did too."),
    line(37698539, "National Cancer Database 2010-2017, by subsite: the DOI cut-offs of 5 and 10 mm were prognostic for the oral tongue only (2 cm or less, DOI above 5 mm: HR 1.31, 95% CI 1.12-1.53; above 2 cm, DOI above 10 mm: HR 1.15, 1.01-1.30), not for other subsites."),
    line(31264118, "667 consecutive pT3-4 tumours of the buccal mucosa, gum, hard palate and retromolar area (Taiwan): 5-year disease-specific survival 65% vs 79% with vs without a tumour above 4 cm and DOI above 10 mm, 59% vs 78% with vs without DOI above 20 mm, and 69% vs 79% with vs without invasion through cortex or skin."),
    line(41223564, "Japan, 2143 patients: 53.7% of the T4a tumours were T4a only because of bone marrow invasion, and these had survival like T3; invasion of the mandibular canal was the adverse factor."),
], read=ab(29658104, 31090934, 33352532, 37698539, 31264118, 41223564), tags=[RETRO, ABS])

# ============================================================== post-operative RT, randomised
AREST = E("AREST (Tata Memorial Centre, India; NCT03853655, CTRI/2017/07/009114)", "adjuvant RT vs observation after adequate surgery, pT1-2 pN0 oral cavity cancer with at least one intermediate risk factor", [
    "Randomised phase III, India, started August 2018; 392 patients (191 RT, 201 observation). Squamous cancer of the oral tongue, buccal mucosa or floor of mouth, DOI 5 mm or more (registry entry), clear margins of at least 5 mm and an adequate neck dissection (16 or more nodes). RT 60 Gy in 30 fractions over 6 weeks to the tumour bed and the neck at risk. Primary endpoint: locoregional recurrence-free survival (LRFS).",
    "Adjuvant radiotherapy versus observation following curative surgery for early-stage oral squamous cell carcinoma (AREST; CTRI/2017/07/009114). J Clin Oncol 2026;44(16_suppl):6000 (ASCO 2026, oral). " + a("https://doi.org/10.1200/JCO.2026.44.16_suppl.6000", "doi:10.1200/JCO.2026.44.16_suppl.6000"),
    ("Outcomes (RT vs observation), median follow-up 47.2 months:", [
        "3-year LRFS 89.2% vs 80.9%, HR 0.52 (95% CI 0.30-0.91), p=0.02; per protocol 91.1% vs 80.9%, HR 0.43.",
        "Cumulative locoregional failure 10.6% (6.1-15.1%) vs 18.9% (13.3-24.6%).",
        "Disease-free and overall survival were not significantly different.",
        "The gain appeared larger in the oral tongue than in the buccal mucosa (news report).",
    ]),
    "Toxicity: not given in the sources read.",
    "Conclusion: adjuvant RT reduces locoregional recurrence in adequately resected early node-negative cancer with intermediate risk factors, without a survival benefit so far. This is the only randomised trial found of RT vs no RT in this group.",
], read=[("oncbrain, summary with abstract text", "https://oncbrain.oncologytoolkit.com/tags/asco-2026/"), ("OncoDaily", "https://oncodaily.com/oncolibrary/radiotherapy/adjuvant-radiotherapy-2026"),
         ("CenterWatch copy of the registry entry", "https://www.centerwatch.com/clinical-trials/listings/NCT03853655/adjuvant-radiotherapy-in-early-stage-oral-cancers"), ("ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT03853655")], tags=[CONG])

OCAT = E("OCAT (Tata Memorial Centre, India; NCT00193843)", "adjuvant RT vs chemoradiotherapy vs accelerated RT (6 fractions a week), resected advanced oral cavity cancer with adverse features", [
    "Randomised phase III, three arms 1:1:1, June 2005 to March 2013, 900 patients. Arm A: 60 Gy in 30 fractions over 6 weeks; arm B: the same with concurrent chemotherapy; arm C: 6 fractions a week. Most had T3-T4 tumours, N2-N3 nodes and ENE. Powered for a 10% absolute difference in 5-year locoregional control.",
    c(36669426),
    ("Outcomes (A vs B vs C), median follow-up 95.9 months, at 10 years:", [
        "Locoregional control 60.2% vs 61.4% vs 65.7%, p=0.57.",
        "DFS 37.4% vs 43.9% vs 39.6%, p=0.40; OS 39.7% vs 46.6% vs 40.4%, p=0.40.",
        "No benefit with any single adverse factor. In T3-T4 with N2-N3 and ENE together: DFS HR 0.53 (B vs A) and 0.63 (C vs A); OS HR 0.58 and 0.60 (subgroup finding).",
        "Second primaries in the trial: 83, cumulative incidence 11% at 5 years, mostly in the head and neck; 2-year OS after diagnosis 30.3% (95% CI 20.9-43.9%).",
    ]),
    c(40409369),
    "Conclusion: intensification did not help all resected patients with adverse features; only those with the combination of high-risk features are candidates for it.",
], read=ab(36669426, 40409369), tags=[ABS])

GLIWICE = E("Gliwice p-CAIR vs p-RTCT (Poland)", "post-operative RT 7 days a week vs post-operative chemoradiotherapy, high-risk oral cavity or oropharynx cancer", [
    "Randomised, September 2007 to October 2013, 111 patients, about 40% of the planned number; closed early for slow accrual. 63 Gy in 1.8 Gy fractions, 7 days a week (n=57) or 5 days a week with cisplatin 80-100 mg/m2 on days 1, 22 and 43.",
    c(32960662),
    "Outcomes (p-CAIR vs chemoradiotherapy): 5-year locoregional control 62% vs 81%, HR 0.56, p=0.18; no difference in OS, HR 1.03, p=0.90. Mucosal and late reactions similar; more haematological toxicity with chemotherapy.",
    "Conclusion: chemoradiotherapy tended to improve locoregional control but not survival; the trial was underpowered.",
], read=ab(32960662), tags=[ABS])

DOCE = E("Shanghai docetaxel-RT vs cisplatin-RT (China; NCT02923258)", "concurrent docetaxel vs cisplatin with post-operative RT, stage III-IV oral cancer with high-risk features", [
    "Randomised phase II, 224 patients; primary endpoint 2-year DFS.",
    c(39075531),
    "Outcomes (docetaxel vs cisplatin), median follow-up 28.8 months: 2-year DFS 63.7% vs 56.1%, p=0.55; OS, locoregional and distant control comparable; fewer grade 3-4 haematological events with docetaxel.",
    "The preceding single-arm phase II gave weekly docetaxel 20 mg/m2 with 60-66 Gy to 91 patients: 2-year DFS 75.3% (95% CI 65.7-84.2%), OS 82.4% (73.0-89.6%), grade 3 mucositis 7.7%.",
    c(32126267),
    "Conclusion: docetaxel may be an option in this setting; the abstract states no non-inferiority margin. Trials of docetaxel across sites are on the " + hn("Post-op", "post-operative page") + ".",
], read=ab(39075531, 32126267), tags=[RP2, ABS])

KOKAL = E("City of Hope trial (USA, Kokal)", "surgery alone vs surgery with post-operative RT, stage III-IV oral cavity, larynx and pharynx cancer", [
    "Randomised, 1981-1984, 51 patients (27 surgery, 24 with RT), five excluded afterwards; preliminary report.",
    c(3288812),
    "Outcomes: recurrence 55.6% with surgery alone vs 36.8% with RT, not significant; no difference in survival. Part of the difference came from relapse in the undissected contralateral neck.",
], read=ab(3288812), tags=[ABS])

P53 = E("Adenoviral p53 with post-operative RT (China)", "injection of rAd-p53 into the wound plus RT vs RT alone, resected tongue or gingival cancer", [
    "Randomised phase II, 107 patients; 60 Gy starting 3 weeks after surgery.",
    c(23722592),
    "Outcomes: recurrence 7% vs 32%; 3-year DFS 93% vs 68%, OS 100% vs 94%. More fever and flu-like symptoms with rAd-p53. No confirming phase III trial was found.",
], read=ab(23722592), tags=[RP2, ABS])

# ============================================================== who needs PORT
COCHRANE_CT = E("Cochrane review 2021: chemotherapy for oral cavity and oropharyngeal cancer", "randomised trials with more than half of the patients having oral cavity or oropharynx tumours", [
    "Systematic review with meta-analysis, search to 15 September 2021: 100 trials, 18,813 participants.",
    c(34929047),
    ("Hazard ratios for death:", [
        "Post-operative chemoradiotherapy vs RT: 0.84 (95% CI 0.72-0.98), p=0.03; 4 trials, 1097 participants.",
        "Primary chemoradiotherapy vs RT alone: 0.74 (0.67-0.83), p&lt;0.00001; 24 trials, 2852 participants.",
        "Induction cisplatin-fluorouracil before RT: 0.85 (0.70-1.04), p=0.11. Adjuvant chemotherapy after surgery vs observation: 0.95 (0.73-1.22), p=0.67.",
    ]),
    "Conclusion: chemotherapy helps when given together with RT, not as induction. Results for the oral cavity alone were not in the abstract. Post-operative trials across sites, including nivolumab, are on the " + hn("Post-op", "post-operative page") + ".",
], read=ab(34929047), tags=[META, ABS])

PN1 = E("Single positive node without ENE (pN1)", "post-operative RT vs surgery alone; no randomised trial exists", [
    line(36980719, "Prospective cohort in 27 centres, Germany (not described as randomised), 209 patients with pT1-2 pN1 oral cavity or oropharynx cancer, 137 observed and 72 irradiated, median follow-up 3.4 years: OS HR 0.98 (0.55-1.73), p=0.94; fewer neck metastases, HR 0.34 (0.15-0.77), and local recurrences, HR 0.41 (0.19-0.89). Pain, swallowing, speech and mouth opening were worse after RT, up to 3 years for several scales."),
    line(38751691, "Meta-analysis of 10 studies, 2888 patients, oral cavity: RT associated with better OS without ENE, adjusted HR 0.76 (95% CI 0.61-0.94); no significant difference in 5-year OS when positive margins, perineural and lymphovascular invasion were also absent, risk ratio 0.48 (0.07-3.41)."),
    line(31589006, "National Cancer Database, 1909 patients: adjusted HR 0.82 (0.72-0.94), with more benefit for deposits above 10 mm; the benefit was similar above and below 18 dissected nodes."),
    line(33417322, "National Cancer Database, pT1-2 N1 without other indications: adjusted HR 0.66 (0.46-0.97), p=0.03."),
    line(27832255, "National Cancer Database, 1467 patients with oral cavity cancer: HR 0.76 (0.63-0.92); seen in pT2, not in pT1 or at 70 years or older."),
    line(40460604, "German cancer registries, 526 patients (250 oral cavity, 276 p16-negative oropharynx): OS HR 0.49 (0.32-0.76), locoregional recurrence HR 0.39 (0.22-0.69)."),
    line(40184884, "Taiwan registry, 1324 patients with pT1-3 N1: no significant difference in disease-specific or overall survival with adjuvant therapy; pT3 was the adverse factor (OS HR 1.63)."),
    line(42927708, "Single-centre series, 85 patients: OS HR 0.94 (0.46-1.92), regional recurrence-free survival HR 0.81 (0.30-2.17)."),
], read=ab(36980719, 38751691, 31589006, 33417322, 27832255, 40460604, 40184884, 42927708), tags=[META, REG, ABS])

PNI = E("Early cancer (pT1-2 N0): perineural or lymphovascular invasion", "post-operative RT vs observation; see AREST above for the randomised result", [
    line(37975480, "Meta-analysis of 9 studies, 690 patients with perineural invasion (any stage): no significant difference in OS, HR 1.01 (95% CI 0.38-2.69), or locoregional control, HR 0.89 (0.53-1.50); DFS HR 0.86 (0.77-0.97)."),
    line(40075709, "Meta-analysis of 7 retrospective studies, 522 patients with pN0 early cancer and perineural invasion: 3-year OS 86.3% vs 71.1% and local control 89% vs 72.2%, both in favour of RT."),
    line(39672329, "Meta-analysis in early tongue cancer: better DFS, OR 0.53 (0.35-0.81), and locoregional control, OR 0.59 (0.38-0.93), with RT; OS not improved, HR 1.06 (0.42-2.64)."),
    line(41697470, "Taiwan registry 2018-2022, 6121 patients with pT1-2 N0: 13.5% had perineural or lymphovascular invasion. In these, RT improved locoregional control (p=0.005) but not OS or DFS. Without these features RT brought no benefit and was associated with worse outcome."),
    line(40972905, "Four centres, 1094 patients with pT1-4 N0, nomogram (C-index 0.66): with RT, 3-year locoregional failure was 19% vs 28% in the intermediate-risk and 22% vs 38% in the high-risk group; OS 78% vs 70% and 73% vs 45%."),
], read=ab(37975480, 40075709, 39672329, 41697470, 40972905), tags=[META, REG, ABS])

T3T4 = E("pT3 N0 and small T4a N0 tumours", "registry comparisons of post-operative RT vs none, negative margins", [
    line(37937735, "National Cancer Database, 571 patients with pT3 N0: 2-year OS 87.2% vs 77.7%, HR 0.62 (95% CI 0.43-0.90), p=0.01; only 30.8% had RT."),
    line(39879895, "Taiwan registry, pT3 N0 without adverse features, 131 surgery alone vs 90 with RT or chemoradiotherapy: 4-year disease-specific survival 84.2% vs 85.9%, p=0.88; no difference after matching."),
    line(38300601, "National Cancer Database, 3268 patients with pT4a N0 and mandibulectomy: adjusted HR 0.63 (0.48-0.82) above 4 cm, 0.76 (0.62-0.93) above 2 to 4 cm, 0.81 (0.57-1.15) for smaller tumours."),
], read=ab(37937735, 39879895, 38300601), tags=[REG, ABS])

ENE = E("Extranodal extension: chemotherapy and dose", "post-operative chemoradiotherapy vs RT in oral cavity cancer with ENE", [
    line(40531540, "Four centres, 755 node-positive patients, ENE re-measured: with major ENE (above 2 mm) chemotherapy was associated with better DFS, HR 0.58 (95% CI 0.41-0.81), and OS, HR 0.61 (0.38-0.98); with minor ENE (2 mm or less) no association, OS HR 0.97 (0.55-1.73)."),
    line(39456017, "Taiwan registry, 1577 patients: chemoradiotherapy vs RT after matching, 5-year OS 38% vs 21%, p=0.0019. With chemotherapy, 60-65 Gy and 66-70 Gy gave the same 5-year OS (46.3% vs 46.5%, p=0.76)."),
    line(24586259, "138 patients with several positive nodes but no ENE or positive margin (Taiwan, one centre): omission of concurrent chemotherapy was an independent adverse factor for survival and recurrence."),
], read=ab(40531540, 39456017, 24586259), tags=[REG, RETRO, ABS])

# ============================================================== volumes
PN0NECK = E("Omitting RT to a dissected pN0 neck", "RT to the tumour bed (or involved neck) only", [
    line(31246526, "Prospective phase II (Washington University), 72 evaluable patients, 14 with oral cavity cancer: control of the unirradiated pN0 neck 97% (95% CI 93.4-100%) at a median of 53 months; both failures came with local failure. 5-year regional control 93%, OS 64%."),
    line(40258417, "Netherlands, 12 centres, oral cavity only, tumour bed alone (n=118) vs tumour bed and pN0 neck (n=146): 5-year regional control 96% in both, OS 80% vs 78%. Neck RT was associated with late grade 2-3 xerostomia (OR 4.93) and dysphagia (OR 5.29)."),
    line(42298898, "Toulouse, 77 patients with pT3-4 pN0 and at least 18 nodes removed, RT to the tumour bed only: regional control 96% at a median of 51 months, no isolated neck failure."),
    line(43227617, "DIREKHT, prospective phase II, omission of contralateral neck RT, 140 patients (51 oral cavity): 5-year locoregional recurrence 6.0% (1.9-9.9%), 3.0% in regions left out or given a reduced dose; OS 88.4%."),
], read=ab(31246526, 40258417, 42298898, 43227617), tags=[SA2, RETRO, ABS])

CONTRA = E("Contralateral neck: unilateral or bilateral RT", "lateralised oral cavity cancer; no randomised trial found", [
    line(37246617, "Meta-analysis, 15 studies, 805 patients with ipsilateral neck RT: contralateral neck failure 5.7%; by nodal stage 1.2% (N0), 3.8% (N1), 17.4% (N2-N3). T4 tumours made up 56% of the failures."),
    line(33476968, "Meta-analysis: contralateral recurrence without contralateral RT 3.4% (95% CI 2.2-5.4%), 1.5% in N0-1 vs 14.4% in N2-3; isolated in 18 of 524 patients."),
    line(38365518, "Tata Memorial, 208 well-lateralised tumours with unilateral surgery and RT: isolated contralateral relapse 10%, 21.3% if node positive; two or more positive nodes was the independent risk factor."),
    line(34885107, "Buccal mucosa with ENE, matched comparison, unilateral (n=45) vs bilateral RT (n=78): 3-year contralateral control 85.6% vs 89.1%, OS 53.2% vs 57.4%, not significant."),
    line(33581503, "Small lateralised tumours (T1-T2, 7th edition) treated on one side, 176 patients: 5-year contralateral failure 4.3%; DOI above 10 mm was the risk factor, HR 6.7 (1.4-32.3)."),
    line(43047546, "Systematic review of lateralised cT3-4 N0 tumours: 13 studies, contralateral disease 16.1% with a very wide interval (1.2-51.7%); evidence judged insufficient for or against elective treatment."),
], read=ab(37246617, 33476968, 38365518, 34885107, 33581503, 43047546), tags=[META, RETRO, ABS])

ONGOING = E("Randomised trials of smaller neck volumes, no results yet", "post-operative RT with vs without the dissected node-negative neck, oral cavity cancer", [
    ("PRESERVE (international; NCT03997643), phase II, 90 patients, 1:2: standard volumes vs omission of RT to the pN0 hemi-neck, T1-4 N0-2 with at least one pN0 side. Primary endpoint: regional failure in the pN0 hemi-neck (hypothesis 20% or less at 2 years). Closed to recruitment, primary completion planned September 2027.", [c(32795322)]),
    "AIIMS (India; NCT07528495), phase II/III, 396 patients planned, pN0-N1: tumour bed and regional nodes vs tumour bed only. Primary endpoint: regional control. Recruiting since April 2024, primary completion planned December 2027.",
], read=[("PRESERVE protocol, PubMed", "https://pubmed.ncbi.nlm.nih.gov/32795322/"), ("ClinicalTrials.gov NCT03997643", "https://clinicaltrials.gov/study/NCT03997643"), ("ClinicalTrials.gov NCT07528495", "https://clinicaltrials.gov/study/NCT07528495")], tags=["No results yet"])

# ============================================================== schedule, timing
HEADLIGHT = E("HEADLIGHT trials, first report (ASTRO 2026, abstract 258)", "post-operative RT in 15 fractions, mostly oral cavity cancer", [
    "Prospective, 75 patients, oral cavity 75%, salivary gland 15%. 43.5 Gy in 15 fractions to the operative bed and involved nodal areas, 40.05 Gy in 15 to elective nodes, simultaneous boost to 45 Gy for positive margins; 17% had weekly chemotherapy. Compared with a historical control.",
    "Outcomes at 2 years: locoregional recurrence 12% (95% CI 5.6-21.6%), reported as non-inferior to the historical control; DFS 66%, OS 84%. Acute grade 3 or higher events 28%.",
    "Status: no randomised comparison yet; read in the ASTRO meeting news only.",
], read=[("ASTRO 2026 daily news", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/wednesday/abstract-258")], tags=[CONG])

SBRT = E("STEREO-POSTOP GORTEC 2017-03 (France; NCT03401840)", "stereotactic RT to the tumour bed for pT1-2 oral cavity or oropharynx cancer with positive or close margins (under 5 mm), no neck RT", [
    "Single-arm phase II, 18 centres, 90 patients, April 2018 to August 2021; 36 Gy in 6 fractions over 2 weeks. Primary endpoint: grade 3 or higher late toxicity at 2 years.",
    c(41632122),
    "Outcomes: grade 3 late toxicity present at 2 years in 2.2%, at any time in the 2 years in 14.6% (mainly soft-tissue necrosis and osteoradionecrosis, mostly transitory). 2-year local control 92.0% (95% CI 84.6-96.4%), DFS 73.3%, OS 88.8%. Grade 3 mucositis 28.9%.",
    "Conclusion: promising in selected patients; randomised trials are needed.",
], read=ab(41632122), tags=[SA2, ABS])

HYPO1 = E("Other short post-operative schedules", "phase I and protocols", [
    line(37380084, "HYPORT phase I (USA), 12 patients, intermediate risk, several sites: 46.5 Gy in 15 fractions and 44.4 Gy in 12 fractions both tolerated; 46.5 Gy in 15 chosen for the randomised phase II."),
    line(41371164, "APRON (India, CTRI/2025/03/082341), single-arm phase II, 106 planned: limited elective neck volume in lateralised pN0 oral cancer, with 50 Gy in 20 fractions. Protocol only."),
    line(42179829, "CHARIOT-1 (India), phase I, 42 planned: dose finding for hypofractionated adjuvant RT. Protocol only."),
], read=ab(37380084, 41371164, 42179829), tags=["No efficacy results yet"])

TIMING = E("Time from surgery to RT in oral cavity cancer", "RT within vs after 6 weeks", [
    line(43111123, "Toronto, 916 patients, 91% started after 6 weeks (median 8.1 weeks). With positive margin or ENE, delay was associated with lower 5-year DFS (41% vs 54%) and OS (45% vs 57%), borderline after adjustment, HR 1.56 (95% CI 0.96-2.53) for OS; little effect in intermediate risk. Seeing a radiation oncologist before surgery was associated with less delay."),
    line(29905028, "Taiwan registry, 8986 patients: interval above 7 weeks showed only a trend for locoregional relapse (p=0.06); total RT time above 8 weeks was adverse for OS and locoregional control (p&lt;0.001)."),
], read=ab(43111123, 29905028), tags=[RETRO, REG, ABS])

# ============================================================== adjuvant oral chemotherapy
METRO = E("Oral adjuvant chemotherapy after curative treatment", "randomised trials in head and neck cancer that included the oral cavity, and oral cavity cohorts", [
    ("MACE-postop (India), randomised, metronomic adjuvant chemotherapy after surgery, ASCO 2026: missed its primary endpoint, OS 79.2% vs 70.2%, HR 0.76, with a borderline positive signal for PFS. Known only from a review of the congress; no patient number, regimen, confidence interval or oral cavity share was read.", [c(42878801)]),
    line(25671770, "ACTS-HNC (Japan; NCT00336947), phase III, S-1 vs UFT for one year after curative therapy, stage III-IVB head and neck cancer, 526 enrolled: 3-year DFS 64.1% vs 60.0%, HR 0.87 (95% CI 0.66-1.16), p=0.34 (primary endpoint); OS 82.9% vs 75.8%, HR 0.64 (0.44-0.94), p=0.022."),
    line(35367787, "RMAC (India), randomised phase II, methotrexate-celecoxib vs observation after salvage surgery without reirradiation: 2-year DFS 37.6% vs 54.2%, HR 1.45 (0.87-2.47), p=0.15; OS HR 1.7 (0.94-3.08). No benefit."),
    line(37384061, "MACE-CTRT (India), phase III after chemoradiotherapy; oral cavity cancer was not included: OS HR 1.83 (1.0-3.36), worse with metronomic therapy; stopped at interim with 137 patients."),
    line(11735172, "Hong Kong, 65 randomised, levamisole and UFT after surgery: 5-year DFS 57% vs 39%, p=0.21."),
    line(41585146, "Tegafur-uracil in oral cavity cancer, Taiwan: 2048 patients in one centre, no DFS gain and worse DFS in stage I-III (HR 1.44-1.62)."),
    line(29721725, "Tegafur-uracil after chemoradiotherapy, 356 patients in another Taiwanese centre: better 5-year OS (p=0.0008). The cohorts contradict each other."),
], read=ab(42878801, 25671770, 35367787, 37384061, 11735172, 41585146, 29721725), tags=[ABS])

# ============================================================== pre-op vs post-op
ARTSCAN2 = E("ARTSCAN 2 (Sweden; ISRCTN00608410)", "accelerated RT before surgery vs surgery with conventional post-operative RT, resectable oral cavity cancer", [
    "Randomised, multicentre, 250 patients. Before surgery: 68 Gy in 43 fractions over 4.5 weeks with concomitant boost; after surgery: 60 or 66 Gy in 6-7 weeks, or 66 Gy with cisplatin for high-risk features.",
    c(34793864),
    ("Outcomes (pre-operative vs post-operative):", [
        "5-year locoregional control 73% (95% CI 65-82%) vs 78% (70-85%); no significant difference in locoregional control or OS. Median follow-up 5 years for locoregional control, 9 years for OS.",
        "Toxicity more pronounced with pre-operative accelerated RT. Early surgical complications were not increased: wound infection 11.7% vs 7.6%, p=0.31.",
        "Quality of life worse in a few head and neck scales up to 2 years, and pre-operative RT was less effective and more expensive in the cost-utility analysis (2026).",
    ]),
    c(40515490), c(42431267),
    "Conclusion: pre-operative accelerated RT does not improve outcome compared with conventional post-operative RT.",
], read=ab(34793864, 40515490, 42431267), tags=[ABS])

NACRT = E("Pre-operative chemoradiotherapy, randomised (India, 2025)", "chemoradiotherapy then surgery vs surgery then RT with or without chemotherapy, borderline resectable oral cavity cancer", [
    "Randomised, 57 patients; endpoints were response, margins and morbidity.",
    c(40616538),
    "Outcomes in the 26 patients with pre-operative treatment: complete pathological response at the primary 11.5%, negative margins 84.6%; morbidity comparable. No survival data.",
], read=ab(40616538), tags=[ABS])

# ============================================================== surgery vs RT
ROBERTSON = E("Robertson trial (Scotland), confidence interval", "the trial is described below in the original text", [
    "35 of 350 planned patients entered. At 23 months after closure, relative death rate 0.24 (95% CI 0.10-0.59), p=0.001, in favour of surgery with post-operative RT over radical RT.",
    c(9704176),
    "It is still the only randomised comparison of surgery plus RT with RT alone found for this site.",
], read=ab(9704176), tags=[ABS])

SURG_META = E("Meta-analyses: primary RT or chemoradiotherapy vs surgery", "non-randomised comparisons in oral cavity cancer", [
    line(34165221, "Membreno 2021, advanced stage, RT with or without chemotherapy vs surgery: OS worse with RT, OR 0.51 (95% CI 0.34-0.77) at 3 years and 0.42 (0.29-0.60) at 5 years; disease-specific survival at 5 years OR 0.55 (0.32-0.96); feeding-tube dependence OR 2.67 (1.27-5.64)."),
    line(32599499, "Forner 2020, 36 studies: hazard of death with definitive (chemo)radiotherapy vs surgery 2.39 (1.56-3.67) in early disease and 1.98 (0.85-4.64) in studies without early disease."),
    "Limit: patients given primary RT were often unfit or unresectable, so selection explains part of the difference.",
], read=ab(34165221, 32599499), tags=[META, ABS])

EARLY_REG = E("Early stage (T1-2 N0): registry comparisons", "primary surgery vs definitive RT", [
    line(29256326, "National Cancer Database 2004-2013, 20,779 patients, 4.6% with primary RT: adjusted HR for death with RT 1.97 (99% CI 1.74-2.22)."),
    line(38770540, "Taiwan 2011-2019, RT of at least 66 Gy (n=145) vs surgery (n=580, matched): 5-year disease-specific survival 58% vs 86%, OS 36% vs 73%."),
    line(33314548, "Taiwan, matched, surgery vs IMRT: adjusted HR for death 0.303 (95% CI 0.245-0.375)."),
    line(42522996, "Taiwan 2009-2022, 1275 patients aged 65 or older, surgery vs RT with or without chemotherapy (all non-metastatic stages): all-cause mortality HR 0.59 (0.51-0.69), cancer-specific HR 0.63 (0.51-0.78), also at 85 or older."),
], read=ab(29256326, 38770540, 33314548, 42522996), tags=[REG, ABS])

COCHRANE_RT = E("Cochrane review 2010: radiotherapy for oral cavity and oropharyngeal cancer", "30 randomised trials, 6535 participants", [
    "Trials with more than half of the patients having oral cavity or oropharynx tumours; search to July 2010.",
    c(21154367),
    "Altered fractionation vs conventional: mortality HR 0.86 (95% CI 0.76-0.98), locoregional control HR 0.79 (0.70-0.89). No significant difference for pre-operative RT or neutrons. Later fractionation data are on the " + hn("Altered_Fractionation", "altered fractionation page") + ".",
], read=ab(21154367), tags=[META, ABS])

SINGAPORE = E("Singapore trial, 10-year update", "surgery with adjuvant RT vs concurrent chemoradiotherapy, stage III-IV; oral cavity subset", [
    "Randomised, stopped early for slow accrual, 119 patients (60 vs 59); median follow-up of survivors 13 years.",
    c(25639864),
    ("Outcomes (surgery vs chemoradiotherapy) at 5 years:", [
        "All sites: OS 45% vs 35%, p=0.262; disease-specific survival 56% vs 46%, p=0.637.",
        "Oral cavity: disease-specific survival 68% vs 12%, p=0.038. Maxillary sinus: 71% vs 0%, p=0.05.",
    ]),
    "Conclusion: support for primary surgery in the oral cavity and maxillary sinus; in other subsites the two approaches were similar. Small subset analysis.",
], read=ab(25639864), tags=[ABS])

NCDB_CRT = E("National Cancer Database 2004-2012 (USA)", "surgery with post-operative RT vs definitive chemoradiotherapy, stage III-IVA", [
    "6900 patients (4809 vs 2091); propensity-matched cohort 2286.",
    c(28426848),
    "Outcomes: 3-year OS 53.9% vs 37.8%; matched 51.8% vs 39.3%, difference 11.9% (95% CI 7.8-16.0%). T3-T4a 49.7% vs 36.0%; T1-T2 59.1% vs 53.5%, not significant.",
], read=ab(28426848), tags=[REG, ABS])

DEF_CRT = E("Definitive chemoradiotherapy or RT: largest series", "advanced oral cavity cancer without surgery; results differ widely", [
    line(29706184, "Chicago, 140 patients on protocols 1994-2014, fluorouracil-hydroxyurea based chemoradiotherapy, 70-75 Gy: 5-year OS 63.2%, locoregional control 78.6%, osteoradionecrosis 20.7%, long-term feeding tube 10.0%."),
    line(32861702, "Toronto, 108 patients with IMRT (35% with chemotherapy): 5-year local control 78%, regional 92%, OS 50%; grade 3 or higher late toxicity 9%."),
    line(29224815, "Netherlands, 100 patients with (chemo)radiotherapy vs 109 with surgery: 5-year locoregional control 49% vs 77%, OS 22% vs 45%; adjusted HR for locoregional failure 2.88 (95% CI 1.35-6.16)."),
    line(40816130, "Berlin, 125 patients 2013-2023: 3-year OS 30.2%, local recurrence 42.4%, osteoradionecrosis 5.9%."),
    line(20434273, "Taiwan, 115 patients, median 72 Gy, 95% with cisplatin: 3-year OS 22%; 3-year progression-free survival 51% for buccal mucosa, floor of mouth and gum vs 6% for tongue and lip."),
    line(25958830, "Memorial Sloan Kettering, 73 patients: 5-year OS 15%, locoregional control 37%."),
    line(39737575, "Kolkata, 69 unresectable patients: median OS 16 months, 2-year locoregional control 60.4%."),
], read=ab(29706184, 32861702, 29224815, 40816130, 20434273, 25958830, 39737575), tags=[RETRO, ABS])

IACRT = E("Superselective intra-arterial chemoradiotherapy (Japan)", "advanced oral cavity cancer; no randomised trial in this site found", [
    line(24746571, "Yokohama, 112 patients, stage III-IV, docetaxel 60 mg/m2 and cisplatin 150 mg/m2 in total with 60 Gy: 5-year OS 71.3%, local control 79.3%; grade 3-4 mucositis 92.0%, grade 3 dysphagia 72.3%."),
    line(18283309, "Aichi, 134 patients: 3-year local control 68.6%, OS 53.9%."),
    line(33243168, "Gingival cancer, intra-arterial (n=66) vs systemic chemoradiotherapy (n=18): 3-year OS 78.8% vs 50.4%, p=0.039; local control 77.2% vs 42.0%, p=0.015."),
    line(41681838, "Hirosaki, compared with surgery with or without RT (149 patients, few matched pairs): 5-year disease-specific survival 71.3% vs 52.4%, not significant by log-rank test."),
], read=ab(24746571, 18283309, 33243168, 41681838), tags=[RETRO, ABS])

# ============================================================== brachytherapy
OSAKA = E("Osaka phase III, final report (Japan)", "high-dose-rate (HDR) vs low-dose-rate (LDR) interstitial brachytherapy, T1-2 N0 mobile tongue cancer", [
    "Randomised, April 1992 to October 1996, 59 registered, 51 eligible: LDR 70 Gy in 4-9 days (n=26) vs HDR 60 Gy in 10 fractions over 1 week, at least 6 hours apart (n=25).",
    c(11516867),
    "Outcomes (LDR vs HDR): 5-year <b>local</b> control 84% vs 87%; 5-year <b>nodal</b> control 77% vs 76%. The original text below gives the nodal figures as local control.",
    "Conclusion: HDR gives the same local control as LDR and is an alternative.",
], read=ab(11516867), tags=[ABS])

HDR_META = E("HDR vs LDR brachytherapy: meta-analysis", "early oral cancer", [
    "One randomised and five controlled trials, 607 patients (447 LDR, 160 HDR), search to June 2012.",
    c(23762369),
    "Odds ratios: local recurrence 1.12 (95% CI 0.62-2.01), overall mortality 1.01 (0.61-1.66), grade 3-4 complications 0.86 (0.52-1.42); no significant difference.",
], read=ab(23762369), tags=[META, ABS])

BT_ALONE = E("Brachytherapy alone, tongue and early oral cavity", "systematic reviews and dose studies", [
    line(40378623, "Systematic review 2025, HDR alone for early tongue cancer: 11 articles, 305 patients, most often 60 Gy in 10 fractions twice daily; 5-year local control 65-100%; soft-tissue or mandibular necrosis 12%."),
    line(38108835, "Systematic review 2024, early node-negative oral cavity cancer: 7 studies, 304 patients with brachytherapy alone; 5-year local control 60-100%, OS 50-84%."),
    line(22843365, "Dose reduction, matched pairs: 54 Gy in 9 fractions (n=17) vs 60 Gy in 10 (n=34), 2-year local control 88% in both."),
    line(27364872, "SEER 1973-2012, 5161 patients with RT and no surgery: brachytherapy boost used in 12% and falling; associated with a lower risk of death, HR 0.75, p&lt;0.001."),
], read=ab(40378623, 38108835, 22843365, 27364872), tags=[RETRO, ABS])

BT_POST = E("Post-operative brachytherapy", "tumour-bed implant for close or positive margins or other risk factors; no randomised trial", [
    line(39911765, "Erlangen, 217 patients with early oral cavity cancer, implant alone, median follow-up 110 months: 5-year local recurrence 12.6%, cancer-specific survival 92.9%, OS 77.9%; soft-tissue necrosis 17%, osteoradionecrosis 7%, both more frequent with a target above 15 cm3."),
    line(14999796, "Nancy, 82 patients with close or positive margins, LDR: T1-2 N0 with implant alone (mean 60 Gy) 5-year local control 88%; with 48 Gy external RT and a 24 Gy boost 92%."),
    line(25454575, "Nantes, tongue, 112 patients: 5-year local control 76%, OS 56%; grade 2 or higher necrosis 22%."),
    line(35157100, "Budapest, tongue, 45 patients, HDR mean 29 Gy: 10-year local control 85%, regional control 73%; grade 4 soft-tissue necrosis 7%."),
    line(40062517, "Pamplona prospective registry, 152 patients with head and neck cancer, HDR alone (32-40 Gy in 8-10 fractions) or 16-24 Gy with 45 Gy external RT: 5-year local control 85.5%, locoregional 74.9%, grade 3 or higher events 26.3%."),
], read=ab(39911765, 14999796, 25454575, 35157100, 40062517), tags=[RETRO, ABS])

LIP = E("Lip cancer: brachytherapy", "largest and comparative series; no randomised trial found", [
    line(23850275, "Valencia, LDR (n=99) vs HDR (n=104, mostly 9 fractions of 4.5-5 Gy, twice daily over 5 days): local control 94.9% vs 95.2%; T1 100% in both, T2 86.6% vs 94.1%, T4 89.3% vs 80%. Soft-tissue necrosis 15.1% vs 0%."),
    line(24478179, "Valencia HDR, 102 patients: 10-year local control 94.6%, regional control 88.6%, cause-specific survival 93.2%; skin involvement was the adverse factor. The authors advise elective neck treatment in T2-T4 or with skin or commissure involvement."),
    line(22099044, "Bern, 103 patients, HDR (n=33) vs LDR (n=70): 5-year local recurrence-free survival 93%, regional 90%, no difference between them; no grade 3 late toxicity."),
    line(38072744, "Nancy, 61 patients: 3-year local control 100% with HDR (39 Gy, twice daily) vs 96.3% with LDR or pulsed dose rate; more grade 2 or higher mucositis with HDR (40% vs 16.7%)."),
    line(22495827, "France, lower lip, 89 patients, LDR 58 Gy: 5-year local control 95%, good cosmesis in 77%."),
    line(33808535, "Villejuif, 38 patients, pulsed dose rate, median 70 Gy: local failure 7.2% at 4 years, but nodal progression in 19%."),
], read=ab(23850275, 24478179, 22099044, 38072744, 22495827, 33808535), tags=[RETRO, ABS])

# ============================================================== subsites
BUCCAL = E("Buccal mucosa: surgery with or without RT", "figures for the Mishra trial and later evidence", [
    line(8903493, "Mishra 1996 (India), randomised, stage III-IV: 3-year DFS 38% vs 68% with post-operative RT, p&lt;0.005. The abstract gives neither the number of patients nor the dose."),
    line(9754758, "Gujarat, 176 patients, not randomised: 3-year locoregional control 48% with RT vs 11% without in stage III-IV (p=0.001), 75% vs 71% in stage I-II."),
    line(31888737, "Systematic review, stage I-II, 5 retrospective studies, 733 patients: no significant difference in OS (p=0.70) or locoregional recurrence (p=0.72) with RT."),
    line(36632292, "Unilateral vs bilateral neck RT, 48 patients: no contralateral neck failure; 2-year DFS 68.2% vs 72.2%."),
], read=ab(8903493, 9754758, 31888737, 36632292), tags=[ABS])

BUCCAL_BT = E("Buccal mucosa: HDR brachytherapy", "small series", [
    line(29187469, "Osaka and Kyoto, 36 patients: 5-year local control 82% with HDR vs 72% with LDR or mould, p=0.44."),
    line(34876359, "Hyderabad, 24 patients with T1-2 N0, implant alone (35 Gy in 10 fractions) or 18-24 Gy boost after 50-54 Gy: local control 100% in stage I and 88% in stage II at a median of 7 years."),
    line(25332889, "India, 33 patients: local control 100%, 84.6% and 80% in stage I, II and III at a median of 26 months."),
], read=ab(29187469, 34876359, 25332889), tags=[RETRO, ABS])

FOM = E("Floor of mouth: post-operative HDR brachytherapy", "Budapest series", [
    "Retrospective, 1998-2017, 44 patients, T1-3 N0-1, HDR implant alone after excision, mean 22.7 Gy; median follow-up of survivors 122 months.",
    c(33250304),
    "Outcomes: local control 89% at 5 and 10 years, regional control 73% and 67%, OS 52% and 32%; soft-tissue necrosis in 9%.",
    "Osteoradionecrosis is more frequent in this subsite than in the tongue: see Patterns of failure below.",
], read=ab(33250304), tags=[RETRO, ABS])

RMT = E("Retromolar trigone: updates", "RT alone vs surgery with RT; retrospective only", [
    line(25456514, "Gainesville, 10-year update of the series below, 110 patients (36 RT alone, 74 with surgery): 5-year locoregional control 52% vs 89% in stage I-III and 46% vs 58% in stage IV; cause-specific survival 57% vs 82% and 45% vs 43%."),
    line(34462387, "Systematic review, 15 studies, 4838 patients, 92% with surgery: local recurrence 23.4%, 5-year OS 38.9%, osteonecrosis in 11.6% of 328 irradiated patients."),
    line(19962868, "Manchester, RT alone, 50 Gy in 16 fractions, 43 patients: 5-year locoregional control 46.5% (95% CI 29.7-61.7%), OS 30.9%."),
    line(16027279, "Montreal, RT alone, 46 patients: 5-year local control 49%, 67% after salvage surgery; cause-specific survival 78%."),
], read=ab(25456514, 34462387, 19962868, 16027279), tags=[RETRO, ABS])

PALATE = E("Hard palate: RT", "Christie Hospital series", [
    line(11435175, "31 patients 1990-1997, squamous and salivary cancers, 26 with RT alone: 5-year local control 53% (69% after salvage), 80% for T1-2 and 24% for T3-4."),
], read=ab(11435175), tags=[RETRO, ABS])

# ============================================================== patterns of failure and late bone toxicity
FAIL = E("Where relapse occurs after post-operative IMRT", "series with recurrences mapped to the plan", [
    line(28806994, "MD Anderson, 289 patients, 54 with recurrence: 55.5% central high-dose, 18.5% central in intermediate or low dose, 16.7% outside the volumes; median time to recurrence 4 months."),
    line(23079695, "Toronto, 180 patients: 38 locoregional failures, 26 in-field, 7 marginal, 5 out of field; marginal and outside failures in the contralateral neck of N2b, at high level II to skull base and near a spared parotid."),
    line(31668378, "Leeds, 101 patients: 5 of 21 (24%) oral tongue cancers with an untreated contralateral neck relapsed there, 2 of them pN0."),
    line(27712917, "Leeds, 106 patients: contralateral neck relapse in 7 of 21 with pN2a-b and unilateral treatment, in none of 30 with pN0-1."),
    line(23088283, "53 patients, one centre: 12 relapsed locoregionally, 10 of the recurrences marginal to or outside the high-risk volume; 5 of the 8 with a multifocal pattern had both a flap and ENE."),
    line(40792421, "Tata Memorial, 103 patients with perineural invasion: 70% of local failures in-field, none at the skull base although cranial nerve paths were not covered."),
    line(40539334, "Beijing, 147 patients: level IV accounted for 47.3% of the regional failures in dissected necks."),
], read=ab(28806994, 23079695, 31668378, 27712917, 23088283, 40792421, 40539334), tags=[RETRO, ABS])

FLAP = E("Reconstruction flap and target volume", "OPTIFLAP (France; NCT06798922) and relapse data", [
    line(40953868, "OPTIFLAP: randomised phase III, non-inferiority, flap-sparing vs standard post-operative RT, 348 patients planned, recruiting since July 2025; primary endpoint 2-year locoregional control. No results."),
    line(40411928, "French multicentre series, 247 patients with a flap: 2-year locoregional relapse 17.8%. In one centre 5 of 14 relapses lay at the junction of flap and native tissue, none inside the flap."),
    line(42749629, "Korea, flap-sparing RT with 10 mm around the junction, 34 patients: 3 local recurrences, none inside the flap."),
], read=ab(40953868, 40411928, 42749629), tags=[RETRO, ABS])

ORN = E("Osteoradionecrosis after RT for oral cavity cancer", "incidence with modern techniques", [
    line(38772792, "Meta-analysis, IMRT, 6 studies pooled: 8% (95% CI 6-11%), very low certainty."),
    line(41702133, "Newcastle 2026, 254 patients: 22.4%; floor of mouth 32.8%, lower gum 32.0%, retromolar trigone 23.9%, tongue 12.8%. Risk factors: dental extraction after RT, rim resection."),
    line(42111429, "Single US centre 2026, 172 patients with post-operative IMRT: 24% at 3 years; HR 1.93 after mandibulectomy or maxillectomy."),
    line(40782527, "Memorial Sloan Kettering 2025, 479 patients: 3-year incidence 9.6% with IMRT vs 11.4% with protons (n=53), p=0.55; extent of mandibular surgery was the risk factor."),
], read=ab(38772792, 41702133, 42111429, 40782527), tags=[META, RETRO, ABS])

ORSP = E("Sparing the oral mucosa outside the target (Shanghai)", "post-operative IMRT with vs without mucosal sparing, oral tongue cancer", [
    "Randomised, 48 patients (24 vs 24); cheeks and lips limited to below 32 Gy in the sparing arm.",
    c(22253016),
    "Outcomes: grade 2 mucositis of these sites 0% vs 45.8% and grade 3 25% vs 54.2%; mean dose 41.8 vs 58.8 Gy; fewer analgesics (p=0.043).",
], read=ab(22253016), tags=[ABS])

# ============================================================== guidelines
ESTRO_G = G("top", "Guideline: ESTRO 2025, post-operative radiotherapy of oral cavity cancer (indications and target volumes)", [
    ("Chemoradiotherapy:", "for a positive margin (below 1 mm) or ENE." + refs(
        GR("OCAT", R[36669426][1], "Laskar", 2023, pmid=36669426)), "high risk"),
    ("Post-operative RT:", "for a close margin (1-5 mm), pT3-4, pN2-3, or perineural or lymphovascular invasion alone or with other factors. A single node above 10 and up to 30 mm is intermediate risk." + refs(GR("Suresh 2019 (pN1)", R[31589006][1], "Suresh", 2019, pmid=31589006)), "intermediate risk"),
    ("No RT:", "pT1-2 without risk factors at the primary, or a single node of 10 mm or less after an adequate neck dissection. DOI alone should not trigger RT. Not for verrucous carcinoma.", "low risk"),
    ("Lateralised tumours:", "buccal mucosa, retromolar trigone and alveolar ridge with at least 10 mm clearance from the midline, and selected T1-2 tumours of the lateral tongue or lateral floor of mouth with the same clearance. Elective contralateral neck RT is not justified in most of these; it may be considered with several positive nodes, especially with ENE. Non-lateralised tumours: contralateral dissection or RT.", ""),
    ("pN0 neck:", "RT generally not needed after an adequate dissection (18 or more nodes)." + refs(
        GR("Contreras 2019", R[31246526][1], "Contreras", 2019, pmid=31246526)), ""),
    ("Primary volume:", "re-create the pre-operative tumour volume on the planning CT and add 10 mm; add 5 mm around the surgical defect or flap; combine the two and edit at anatomical barriers.", ""),
    ("Nodal volume:", "involved node before surgery plus 5 mm without ENE, plus 10 mm with ENE; if it cannot be located, the whole level.", ""),
    ("Dose (EQD2):", "60 Gy to the primary bed and involved level; 64-66 Gy to the nodal high-risk volume with ENE; 50 Gy to undissected levels at risk.", ""),
], "Expert consensus without formal grades of evidence. " + c(40925473) + " " + c(40194704) + " Read in full text (accepted versions): "
    + a("https://orca.cardiff.ac.uk/id/eprint/181398/1/PIIS0167814025046390.pdf", "delineation guideline") + "; " + a("https://orca.cardiff.ac.uk/177978/1/PIIS0167814025001756.pdf", "review of indications") + ".")

ESMO_G = G("top", "Guideline: EHNS-ESMO-ESTRO 2020, oral cavity", [
    ("Early disease:", "one modality where possible, surgery or RT; transoral surgery is usually recommended for the oral cavity.", "IV, A"),
    ("Brachytherapy:", "an option for selected stage I oral cavity tumours.", "IV, A"),
    ("Neck, cT1-2 treated by surgery:", "ipsilateral selective dissection (bilateral near the midline) or sentinel node biopsy.", "I, A"),
    ("T3-T4 oral cavity:", "primary surgery, then RT or chemoradiotherapy as indicated.", "III, A"),
    ("Post-operative RT:", "for pT3-4, residual tumour at the margin (R1 or R2), perineural or lymphatic infiltration, more than one involved node, or extracapsular infiltration.", "II, A"),
    ("Post-operative chemoradiotherapy:", "for R1 resection or extracapsular rupture.", "I, A"),
    ("Timing:", "start within 6-7 weeks of surgery; whole treatment within 11 weeks.", "II, A"),
    ("Not operable:", "definitive chemoradiotherapy.", "IV, B"),
], c(33239190) + " Read in full text: " + a("https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf", "University of Milan repository") + ".")

ASCO_G = G("top", "Guideline: ASCO 2019, radiotherapy of the neck in oral cavity cancer", [
    ("2.1a No adjuvant neck RT", "after a high-quality dissection (18 or more nodes) for pN0 or a single pN1 node without ENE, unless the primary has risk factors (perineural or lymphovascular invasion, T3-T4).", "evidence intermediate, strength moderate"),
    ("2.1b Adjuvant neck RT", "for pN1 when the dissection was not of high quality.", "evidence intermediate, strength moderate"),
    ("2.2 Adjuvant neck RT", "for pN2 or pN3.", "evidence intermediate, strength strong"),
    ("2.3a Chemoradiotherapy", "with cisplatin 100 mg/m2 every 3 weeks for ENE in any node.", "evidence high, strength strong"),
    ("2.3b Weekly cisplatin", "for patients not suitable for high-dose cisplatin, after discussion.", "evidence intermediate, strength moderate"),
    ("3.1 Elective neck RT", "(50-56 Gy in 25-30 fractions) is acceptable when surgery is not feasible; dissection is preferred.", "evidence intermediate, strength moderate"),
    ("3.2 Contralateral neck RT", "when only one side was dissected and the other is at substantial risk, such as T3-T4 or midline tongue or floor of mouth.", "evidence intermediate, strength moderate"),
], c(30811281) + " Read in full text: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7098829/", "PMC") + ".")

S3_G = G("top", "Guideline: German S3 guideline oral cavity cancer 2021 (version 3.0), radiotherapy", [
    ("8.35 Post-operative RT or chemoradiotherapy", "for T3-T4, close or positive margins, perineural or vascular invasion, or involved nodes.", "A, level 1++"),
    ("8.36 Dose:", "54-60 Gy in 27-30 fractions; 66 Gy in 33 fractions with increased risk; conventional fractionation.", "level 1++"),
    ("8.37 Timing:", "start early and finish within 11 weeks of surgery.", "level 2++"),
    ("8.38 Cisplatin", "with post-operative RT for a margin below 5 mm or extracapsular growth.", "level 2++"),
    ("8.34 pT1-2 pN1:", "adjuvant RT or chemoradiotherapy can be offered.", "expert consensus"),
    ("8.31 Inoperable disease:", "chemoradiotherapy rather than RT alone, above all up to 70 years.", "level 1++"),
    ("8.28 RT alone:", "altered fractionation is preferred.", "expert consensus"),
    ("8.27 Interruptions", "of RT must be avoided.", "A, level 2+"),
    ("8.39 Brachytherapy:", "possible in selected small accessible T1-T2 tumours.", "level 3"),
], "German Guideline Program in Oncology, S3 guideline oral cavity carcinoma, short version 3.0, March 2021, AWMF 007/100OL. The letter grade is given only where the text prints it. The document says that it was due for revision by 2024; no newer version was found up to December 2026. Read at: "
    + a("https://register.awmf.org/assets/guidelines/007-100OLk_S3-Diagnostik-Therapie-Mundhoehlenkarzinom_2021-03.pdf", "AWMF (German, PDF)") + ".")

ICMR_G = G("top", "Guideline: ICMR consensus on buccal mucosa cancer 2014 (India), radiotherapy", [
    ("Stage I-II:", "one modality, surgery or RT (brachytherapy, external RT or both).", ""),
    ("Post-operative:", "at least 60 Gy in 1.8-2 Gy fractions; concurrent chemotherapy for several positive nodes, positive margin or ENE.", ""),
    ("Brachytherapy alone:", "compliant patients, tumour preferably below 2 cm, well differentiated, away from bone, node negative on ultrasound: LDR 65-70 Gy over 6-7 days or HDR 48 Gy in 12 fractions of 4 Gy, twice a day.", ""),
    ("External RT alone:", "66-70 Gy with levels I and II; 45-50 Gy when a brachytherapy boost of 20-25 Gy follows.", ""),
], "No grades printed for these points. ICMR consensus document for the management of buccal mucosa cancer, Indian J Med Paediatr Oncol 2014;35(2):136-139, " + a("https://doi.org/10.4103/0971-5851.138953", "doi:10.4103/0971-5851.138953") + ". Read in full text: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4152629/", "PMC") + ".")

OTHER_G = G("top", "Other guidelines for the oral cavity (links)", [
    ("NICE NG36 (UK):", "surgical management of the neck for all with T1-2 N0 oral cavity cancer (1.3.4, 2016); sentinel node biopsy instead of elective dissection unless cervical access is needed anyway (1.3.5, 2016). For the upper aerodigestive tract in general: adjuvant RT, with chemotherapy if appropriate, after primary surgery (1.5.7, 2016). " + a("https://www.nice.org.uk/guidance/ng36/chapter/Recommendation", "Read at NICE") + ".", ""),
    ("SEOM-TTCC 2025 (Spain):", "surgery is generally preferred over RT in the oral cavity (IV, B). " + c(41843267), ""),
    ("GEC-ESTRO brachytherapy recommendations:", "2024 update for HDR and pulsed dose rate, 2017 update and the 2009 original give indications and doses for lip, oral mucosa, tongue and floor of mouth. Abstracts only were read; the doses are in the papers. " + c(39284416) + " " + c(27889184) + " " + c(19329209), ""),
    ("French Society for Radiation Oncology 2025 (RecoRad):", "external RT and brachytherapy of the oral cavity: indications, volumes, doses. Abstract only. " + c(41330330), ""),
    ("United Kingdom multidisciplinary guidelines, 6th edition 2024:", "chapter 17 covers oral cavity and lip cancer. The chapter was not readable here. " + c(38482835), ""),
    ("Japanese guideline for oral cancer 2023:", "60 clinical questions, 11 with GRADE reviews; corrected in 2026. Abstract only. " + c(39721909), ""),
    ("Indian consensus 2020:", "oral cavity cancer; no abstract, not read. " + c(32167064), ""),
    ("NCCN Head and Neck Cancers:", "covers treatment by site and stage, including the oral cavity and mucosal lip, with RT targets and doses; the full text is on the NCCN website. " + c(39938471) + ".", ""),
], "Links checked in PubMed or at the publisher in December 2026.")

BOXES = [
    (O, ESTRO_G), (O, ESMO_G), (O, ASCO_G), (O, S3_G), (O, ICMR_G), (O, OTHER_G),
    (O, STAGING),
    (O, S("after:Staging", "Does the 8th edition predict better? (added December 2026)", [STAGE_VAL])),
    (O, S("after:Postop_Recurrence_Nomogram", "Post-operative radiotherapy: randomised trials in oral cavity cancer (added December 2026)",
          [AREST, OCAT, GLIWICE, DOCE, KOKAL, P53, COCHRANE_CT],
          intro="The Mishra trial in buccal mucosa cancer is under Buccal Mucosa. Trials across all head and neck sites are on the " + hn("Post-op", "post-operative page") + ".")),
    (O, S("after:Postop_Recurrence_Nomogram", "Who benefits from post-operative radiotherapy: pN1, perineural invasion, pT3-T4a, ENE (added December 2026)", [PN1, PNI, T3T4, ENE])),
    (O, S("after:Postop_Recurrence_Nomogram", "Post-operative radiotherapy: neck volume (added December 2026)", [PN0NECK, ONGOING, CONTRA])),
    (O, S("after:Postop_Recurrence_Nomogram", "Post-operative radiotherapy: short schedules and timing (added December 2026)", [HEADLIGHT, SBRT, HYPO1, TIMING])),
    (O, S("after:Postop_Recurrence_Nomogram", "Oral adjuvant chemotherapy (added December 2026)", [METRO])),
    (O, S("after:Pre-op_RT_vs._Post-op_RT", "Pre-operative radiotherapy: later trials (added December 2026)", [ARTSCAN2, NACRT])),
    (O, S("after:Surgery_+_RT_vs_Primary_RT", "Surgery or radiotherapy as first treatment (added December 2026)", [ROBERTSON, SURG_META, EARLY_REG, COCHRANE_RT])),
    (O, S("after:Surgery_+_RT_vs._Chemo-RT", "Surgery or chemoradiotherapy (added December 2026)", [SINGAPORE, NCDB_CRT, DEF_CRT, IACRT])),
    (O, S("after:Oral_Tongue", "Brachytherapy of the tongue and oral cavity (added December 2026)", [OSAKA, HDR_META, BT_ALONE, BT_POST])),
    (O, S("after:Oral_Tongue", "Lip cancer (added December 2026)", [LIP], intro="The page has no section for the lip.")),
    (O, S("after:Buccal_Mucosa", "Buccal mucosa: update (added December 2026)", [BUCCAL, BUCCAL_BT])),
    (O, S("after:Floor_of_mouth", "Floor of mouth: update (added December 2026)", [FOM])),
    (O, S("after:Retromolar_Trigone", "Retromolar trigone and hard palate: update (added December 2026)", [RMT, PALATE])),
    (O, S("after:Patterns_of_failure", "Patterns of failure, flaps and osteoradionecrosis (added December 2026)", [FAIL, FLAP, ORN, ORSP])),
]
NAMES = {O: ["AREST", "OCAT", "Gliwice p-CAIR vs chemoradiotherapy", "Docetaxel vs cisplatin with post-operative RT (Shanghai)", "City of Hope post-operative RT trial 1988", "Adenoviral p53 with RT",
             "Cochrane chemotherapy 2021", "Cochrane radiotherapy 2010", "pN1 cohort and registries", "Perineural invasion meta-analyses", "pT3 N0 and pT4a N0 registries", "ENE extent and chemoradiotherapy",
             "pN0 neck omission (Contreras, Dutch cohort, DIREKHT)", "PRESERVE", "Contralateral neck meta-analyses", "HEADLIGHT", "STEREO-POSTOP GORTEC 2017-03", "HYPORT", "APRON", "CHARIOT-1", "Time to post-operative RT",
             "MACE-postop", "ACTS-HNC", "RMAC", "ARTSCAN 2", "Pre-operative chemoradiotherapy (India 2025)", "Robertson trial", "Surgery vs RT meta-analyses", "Singapore trial 10-year update",
             "National Cancer Database surgery vs chemoradiotherapy", "Definitive chemoradiotherapy series", "Intra-arterial chemoradiotherapy", "Osaka HDR vs LDR", "HDR vs LDR meta-analysis",
             "Post-operative brachytherapy series", "Lip brachytherapy series", "Buccal mucosa update", "Retromolar trigone update", "Failure patterns after IMRT", "OPTIFLAP", "Osteoradionecrosis incidence",
             "Corrected AJCC 8 and UICC TNM 9", "ESTRO 2025", "EHNS-ESMO-ESTRO 2020", "ASCO neck 2019", "German S3 2021", "ICMR buccal mucosa 2014", "GEC-ESTRO brachytherapy 2009-2024"]}
UNREADABLE = [
    "AREST (ASCO 2026, abstract 6000): the abstract page at ascopubs.org gave only its menu; figures from two sites that quote it, and they agree. No toxicity, no exact DFS and OS figures.",
    "MACE-postop (ASCO 2026): abstract not found; only the summary in a congress review abstract (PMID 42878801).",
    "OCAT, ARTSCAN 2, Osaka and most other trials: abstracts only (no open full text); chemotherapy dose in OCAT not stated in the abstract.",
    "United Kingdom guidelines 2024, chapter 17 (oral cavity and lip): the fetch tool stops before that chapter.",
    "GEC-ESTRO 2009, 2017 and 2024, Japanese guideline 2023, RecoRad 2025: abstracts only. Indian consensus 2020: no abstract, not read.",
    "2026 Multidisciplinary Head and Neck Cancers Symposium abstract book: could not be fetched. ACR appropriateness criteria for the oral cavity: none found.",
    "RTOG 68-01 (Fazekas 1980): PubMed has no abstract, so the page's figures could not be checked.",
]
NO_RESULTS = [
    "PRESERVE (NCT03997643): randomised phase II, omission of RT to the pN0 hemi-neck, 90 patients, active, not recruiting; primary completion planned September 2027 (ClinicalTrials.gov).",
    "AIIMS (NCT07528495): randomised phase II/III, omission of nodal RT in pN0-N1, 396 planned, recruiting; primary completion planned December 2027 (ClinicalTrials.gov).",
    "NCT06353685 (Sun Yat-sen University): single-arm phase II, reduced accelerated post-operative RT (45 Gy in 30 fractions, twice a day) after a complete or major pathological response, 103 planned, enrolling (Veeva trial listing).",
    "OPTIFLAP (NCT06798922): phase III, flap-sparing vs standard post-operative RT, 348 planned, recruiting since July 2025 (ClinicalTrials.gov and protocol paper).",
    "APRON (CTRI/2025/03/082341): single-arm phase II, limited neck volume and 50 Gy in 20 fractions, 106 planned; protocol 2026.",
    "CHARIOT-1: phase I dose finding, hypofractionated adjuvant RT, 42 planned; protocol 2026.",
    "HYPORT, randomised phase II (46.5 Gy in 15 fractions): announced in the phase I paper; no results found.",
]
ERRORS = [
    "Oral cavity, Oral Tongue, Osaka update (PMID 11516867): the page gives '5yr local control 77% (LDR) and 76% (HDR)'. The abstract gives these as nodal control; local control was 84% (LDR) and 87% (HDR). https://pubmed.ncbi.nlm.nih.gov/11516867/",
    "Oral cavity, Surgery + RT vs Chemo-RT, Singapore: '199 patients'; both reports give 119. https://pubmed.ncbi.nlm.nih.gov/16012523/ and https://pubmed.ncbi.nlm.nih.gov/25639864/",
    "Oral cavity, Induction chemo-RT + Surgery vs Surgery Alone, DOSAK (PMID 7930766): 'OS 72% vs 81%' is in the wrong order for 'induction vs surgery alone'. Deaths were 28% after surgery alone and 18.6% after combined treatment, so 81% belongs to the induction arm. https://pubmed.ncbi.nlm.nih.gov/7930766/",
    "Oral cavity, Staging, 8th edition: T4a lacks 'more than 4 cm with DOI more than 10 mm' and T3 lacks the matching limit (correction to the 8th edition). cN3b is described as 'clinically or radiographically +ECE'; clinically overt ENE is required and imaging alone is insufficient. The edition was published in 2017 (in use from 2018). Sources in the staging box.",
    "Oral cavity, Oral Tongue, SEER (PMID 18041071): 5-year OS for other subsites is 64.7%, printed as 64.9%.",
    "Oral cavity, Floor of mouth, Gustave-Roussy (PMID 11955737): 5-year survival 76%, printed as 75%. Roswell Park (PMID 9243267): '43 w/ stage I or II' is 43 percent of the 99 patients, not 43 patients.",
    "Oral cavity, Buccal Mucosa, Nancy (PMID 7673032): '36 T1' should read 36 T1-T3 (of 42 patients).",
]
