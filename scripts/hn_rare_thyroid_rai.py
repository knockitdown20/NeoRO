"""Thyroid pages, December 2026: radioiodine for differentiated thyroid cancer (omission, activity, preparation, timing, dosimetry, salivary
protection, second cancers), TSH suppression, risk stratification, nodule workup, staging and the Guidelines index page.
Read 26 December 2026 (PubMed abstracts through the project's helper; full text and guideline pages as named in each entry).
External beam RT, SBRT, surgery, kinase inhibitors and redifferentiation are in other hn_rare modules."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_rare_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG

# PubMed ID: (citation, title, first author, year, DOI), copied from the PubMed records
_R = {
    '35263518': ('Leboulleux S, Bournaud C, Chougnet CN, et al. Thyroidectomy without Radioiodine in Patients with Low-Risk Thyroid Cancer. N Engl J Med 2022;386(10):923-932.', 'Thyroidectomy without Radioiodine in Patients with Low-Risk Thyroid Cancer', 'Leboulleux', '2022', '10.1056/NEJMoa2111953'),
    '39586309': ('Leboulleux S, Bournaud C, Chougnet CN, et al. Thyroidectomy without radioiodine in patients with low-risk thyroid cancer: 5 years of follow-up of the prospective randomised ESTIMABL2 trial. Lancet Diabetes Endocrinol 2025;13(1):38-46.', 'Thyroidectomy without radioiodine in patients with low-risk thyroid cancer: 5 years of follow-up of the prospective randomised ESTIMABL2 trial', 'Leboulleux', '2025', '10.1016/S2213-8587(24)00276-6'),
    '40543520': ('Mallick U, Newbold K, Beasley M, et al. Thyroidectomy with or without postoperative radioiodine for patients with low-risk differentiated thyroid cancer in the UK (IoN): a randomised, multicentre, non-inferiority trial. Lancet 2025;406(10498):52-62.', 'Thyroidectomy with or without postoperative radioiodine for patients with low-risk differentiated thyroid cancer in the UK (IoN): a randomised, multicentre, non-inferiority trial', 'Mallick', '2025', '10.1016/S0140-6736(25)00629-4'),
    '41229489': ('Yang C, Luo D, Xie J, et al. Is radioiodine necessary for patients with low-risk differentiated thyroid cancer after thyroidectomy: a pooled analysis of ESTIMABL2 and IoN trials. Front Oncol 2025;15:1670978.', 'Is radioiodine necessary for patients with low-risk differentiated thyroid cancer after thyroidectomy: a pooled analysis of ESTIMABL2 and IoN trials', 'Yang', '2025', '10.3389/fonc.2025.1670978'),
    '15292285': ('Sawka AM, Thephamongkhol K, Brouwers M, et al. Clinical review 170: A systematic review and metaanalysis of the effectiveness of radioactive iodine remnant ablation for well-differentiated thyroid cancer. J Clin Endocrinol Metab 2004;89(8):3668-76.', 'Clinical review 170: A systematic review and metaanalysis of the effectiveness of radioactive iodine remnant ablation for well-differentiated thyroid cancer', 'Sawka', '2004', '10.1210/jc.2003-031167'),
    '26578322': ('Hu G, Zhu W, Yang W, et al. The Effectiveness of Radioactive Iodine Remnant Ablation for Papillary Thyroid Microcarcinoma: A Systematic Review and Meta-analysis. World J Surg 2016;40(1):100-9.', 'The Effectiveness of Radioactive Iodine Remnant Ablation for Papillary Thyroid Microcarcinoma: A Systematic Review and Meta-analysis', 'Hu', '2016', '10.1007/s00268-015-3346-4'),
    '31095043': ('Yang T, Zheng SY, Jiao J, et al. Radioiodine remnant ablation in papillary thyroid microcarcinoma: a meta-analysis. Nucl Med Commun 2019;40(7):711-719.', 'Radioiodine remnant ablation in papillary thyroid microcarcinoma: a meta-analysis', 'Yang', '2019', '10.1097/MNM.0000000000001018'),
    '36110571': ('Zhao M, Shi X, Zhang J, et al. Radioactive Iodine Ablation Can Reduce the Structural Recurrence Rate of Intermediate-Risk Papillary Thyroid Microcarcinoma: A Meta-Analysis. Comput Math Methods Med 2022;2022:8028846.', 'Radioactive Iodine Ablation Can Reduce the Structural Recurrence Rate of Intermediate-Risk Papillary Thyroid Microcarcinoma: A Meta-Analysis', 'Zhao', '2022', '10.1155/2022/8028846'),
    '36988853': ('Ilera V, Califano I, Cavallo A, et al. Is radioiodine ablation with 1.1 GBq (30 mCi) 131I necessary in low-risk thyroid cancer patients? Results from a long-term follow-up prospective study. Endocrine 2023;80(3):606-611.', 'Is radioiodine ablation with 1.1 GBq (30 mCi) 131I necessary in low-risk thyroid cancer patients? Results from a long-term follow-up prospective study', 'Ilera', '2023', '10.1007/s12020-023-03306-w'),
    '35192411': ('Ho AL, Dedecjus M, Wirth LJ, et al. Selumetinib Plus Adjuvant Radioactive Iodine in Patients With High-Risk Differentiated Thyroid Cancer: A Phase III, Randomized, Placebo-Controlled Trial (ASTRA). J Clin Oncol 2022;40(17):1870-1878.', 'Selumetinib Plus Adjuvant Radioactive Iodine in Patients With High-Risk Differentiated Thyroid Cancer: A Phase III, Randomized, Placebo-Controlled Trial (ASTRA)', 'Ho', '2022', '10.1200/JCO.21.00714'),
    '25642591': ('Ruel E, Thomas S, Dinan M, et al. Adjuvant radioactive iodine therapy is associated with improved survival for patients with intermediate-risk papillary thyroid cancer. J Clin Endocrinol Metab 2015;100(4):1529-36.', 'Adjuvant radioactive iodine therapy is associated with improved survival for patients with intermediate-risk papillary thyroid cancer', 'Ruel', '2015', '10.1210/jc.2014-4332'),
    '32542018': ('Wang X, Zhu J, Li Z, et al. The benefits of radioactive iodine ablation for patients with intermediate-risk papillary thyroid cancer. PLoS One 2020;15(6):e0234843.', 'The benefits of radioactive iodine ablation for patients with intermediate-risk papillary thyroid cancer', 'Wang', '2020', '10.1371/journal.pone.0234843'),
    '30527231': ('Sun Y, Gong J, Guo B, et al. Association of adjuvant radioactive iodine therapy with survival in node-positive papillary thyroid cancer. Oral Oncol 2018;87:152-157.', 'Association of adjuvant radioactive iodine therapy with survival in node-positive papillary thyroid cancer', 'Sun', '2018', '10.1016/j.oraloncology.2018.10.041'),
    '26917553': ('Kim SK, Woo JW, Lee JH, et al. Radioactive iodine ablation may not decrease the risk of recurrence in intermediate-risk papillary thyroid carcinoma. Endocr Relat Cancer 2016;23(5):367-76.', 'Radioactive iodine ablation may not decrease the risk of recurrence in intermediate-risk papillary thyroid carcinoma', 'Kim', '2016', '10.1530/ERC-15-0572'),
    '36715264': ('Tian T, Qi Z, Huang S, et al. Radioactive Iodine Therapy Decreases the Recurrence of Intermediate-Risk PTC With Low Thyroglobulin Levels. J Clin Endocrinol Metab 2023;108(8):2033-2041.', 'Radioactive Iodine Therapy Decreases the Recurrence of Intermediate-Risk PTC With Low Thyroglobulin Levels', 'Tian', '2023', '10.1210/clinem/dgad045'),
    '40081954': ('Weis H, Weindler J, Schmidt K, et al. Impact of Radioactive Iodine Treatment on Long-Term Relative Survival in Patients with Papillary and Follicular Thyroid Cancer: A SEER-Based Study Covering Histologic Subtypes and Recurrence Risk Categories. J Nucl Med 2025;66(4):525-30.', 'Impact of Radioactive Iodine Treatment on Long-Term Relative Survival in Patients with Papillary and Follicular Thyroid Cancer: A SEER-Based Study Covering Histologic Subtypes and Recurrence Risk Categories', 'Weis', '2025', '10.2967/jnumed.124.269091'),
    '42071107': ('Weis H, Schmidt K, Heilinger J, et al. Long-term relative survival with and without radioiodine in patients with low-risk thyroid cancer: a SEER based analysis of histologic subtypes and risk factors. Eur J Nucl Med Mol Imaging 2026;53(9):5510-5519.', 'Long-term relative survival with and without radioiodine in patients with low-risk thyroid cancer: a SEER based analysis of histologic subtypes and risk factors', 'Weis', '2026', '10.1007/s00259-026-07888-1'),
    '39541671': ('Staibano P, Gupta MK, Alresaini F, et al. Adjuvant Radioactive Iodine Ablation in Tall Cell Subtype Papillary Thyroid Cancer: A Systematic Review and Meta-Analysis. J Surg Res 2024;304:136-146.', 'Adjuvant Radioactive Iodine Ablation in Tall Cell Subtype Papillary Thyroid Cancer: A Systematic Review and Meta-Analysis', 'Staibano', '2024', '10.1016/j.jss.2024.10.010'),
    '39154543': ('Toraih E, Webster A, Pineda E, et al. Radioactive iodine ablation therapy reduces the risk of recurrent disease in pediatric differentiated thyroid carcinoma. Surg Oncol 2024;56:102120.', 'Radioactive iodine ablation therapy reduces the risk of recurrent disease in pediatric differentiated thyroid carcinoma', 'Toraih', '2024', '10.1016/j.suronc.2024.102120'),
    '36635455': ('Raghupathy J, Tan BKJ, Song HJJMD, et al. The efficacy of adjuvant radioactive iodine after reoperation in patients with persistent or recurrent differentiated thyroid cancer: a systematic review. Langenbecks Arch Surg 2023;408(1):21.', 'The efficacy of adjuvant radioactive iodine after reoperation in patients with persistent or recurrent differentiated thyroid cancer: a systematic review', 'Raghupathy', '2023', '10.1007/s00423-022-02747-7'),
    '22551128': ('Mallick U, Harmer C, Yap B, et al. Ablation with low-dose radioiodine and thyrotropin alfa in thyroid cancer. N Engl J Med 2012;366(18):1674-85.', 'Ablation with low-dose radioiodine and thyrotropin alfa in thyroid cancer', 'Mallick', '2012', '10.1056/NEJMoa1109589'),
    '30501974': ('Dehbi HM, Mallick U, Wadsley J, et al. Recurrence after low-dose radioiodine ablation and recombinant human thyroid-stimulating hormone for differentiated thyroid cancer (HiLo): long-term results of an open-label, non-inferiority randomised controlled trial. Lancet Diabetes Endocrinol 2019;7(1):44-51.', 'Recurrence after low-dose radioiodine ablation and recombinant human thyroid-stimulating hormone for differentiated thyroid cancer (HiLo): long-term results of an open-label, non-inferiority randomised controlled trial', 'Dehbi', '2019', '10.1016/S2213-8587(18)30306-1'),
    '22551127': ('Schlumberger M, Catargi B, Borget I, et al. Strategies of radioiodine ablation in patients with low-risk thyroid cancer. N Engl J Med 2012;366(18):1663-73.', 'Strategies of radioiodine ablation in patients with low-risk thyroid cancer', 'Schlumberger', '2012', '10.1056/NEJMoa1108586'),
    '29807824': ('Schlumberger M, Leboulleux S, Catargi B, et al. Outcome after ablation in patients with low-risk thyroid cancer (ESTIMABL1): 5-year follow-up results of a randomised, phase 3, equivalence trial. Lancet Diabetes Endocrinol 2018;6(8):618-626.', 'Outcome after ablation in patients with low-risk thyroid cancer (ESTIMABL1): 5-year follow-up results of a randomised, phase 3, equivalence trial', 'Schlumberger', '2018', '10.1016/S2213-8587(18)30113-X'),
    '26240230': ('Borget I, Bonastre J, Catargi B, et al. Quality of Life and Cost-Effectiveness Assessment of Radioiodine Ablation Strategies in Patients With Thyroid Cancer: Results From the Randomized Phase III ESTIMABL Trial. J Clin Oncol 2015;33(26):2885-92.', 'Quality of Life and Cost-Effectiveness Assessment of Radioiodine Ablation Strategies in Patients With Thyroid Cancer: Results From the Randomized Phase III ESTIMABL Trial', 'Borget', '2015', '10.1200/JCO.2015.61.6722'),
    '18382668': ('Mäenpää HO, Heikkonen J, Vaalavirta L, et al. Low vs. high radioiodine activity to ablate the thyroid after thyroidectomy for cancer: a randomized study. PLoS One 2008;3(4):e1885.', 'Low vs. high radioiodine activity to ablate the thyroid after thyroidectomy for cancer: a randomized study', 'Mäenpää', '2008', '10.1371/journal.pone.0001885'),
    '32603613': ('Ahtiainen V, Vaalavirta L, Tenhunen M, et al. Randomised comparison of 1.1 GBq and 3.7 GBq radioiodine to ablate the thyroid in the treatment of low-risk thyroid cancer: a 13-year follow-up. Acta Oncol 2020;59(9):1064-1071.', 'Randomised comparison of 1.1 GBq and 3.7 GBq radioiodine to ablate the thyroid in the treatment of low-risk thyroid cancer: a 13-year follow-up', 'Ahtiainen', '2020', '10.1080/0284186X.2020.1785003'),
    '15070929': ('Bal CS, Kumar A, Pant GS. Radioiodine dose for remnant ablation in differentiated thyroid carcinoma: a randomized clinical trial in 509 patients. J Clin Endocrinol Metab 2004;89(4):1666-73.', 'Radioiodine dose for remnant ablation in differentiated thyroid carcinoma: a randomized clinical trial in 509 patients', 'Bal', '2004', '10.1210/jc.2003-031152'),
    '22760303': ('Bal C, Chandra P, Kumar A, et al. A randomized equivalence trial to determine the optimum dose of iodine-131 for remnant ablation in differentiated thyroid cancer. Nucl Med Commun 2012;33(10):1039-47.', 'A randomized equivalence trial to determine the optimum dose of iodine-131 for remnant ablation in differentiated thyroid cancer', 'Bal', '2012', '10.1097/MNM.0b013e32835674af'),
    '8640708': ('Bal C, Padhy AK, Jana S, et al. Prospective randomized clinical trial to evaluate the optimal dose of 131 I for remnant ablation in patients with differentiated thyroid carcinoma. Cancer 1996;77(12):2574-80.', 'Prospective randomized clinical trial to evaluate the optimal dose of 131 I for remnant ablation in patients with differentiated thyroid carcinoma', 'Bal', '1996', '10.1002/(SICI)1097-0142(19960615)77:12<2574::AID-CNCR22>3.0.CO;2-O'),
    '22124360': ('Fallahi B, Beiki D, Takavar A, et al. Low versus high radioiodine dose in postoperative ablation of residual thyroid tissue in patients with differentiated thyroid carcinoma: a large randomized clinical trial. Nucl Med Commun 2012;33(3):275-82.', 'Low versus high radioiodine dose in postoperative ablation of residual thyroid tissue in patients with differentiated thyroid carcinoma: a large randomized clinical trial', 'Fallahi', '2012', '10.1097/MNM.0b013e32834e306a'),
    '33470031': ('Dong P, Wang L, Qu Y, et al. Low- and high-dose radioiodine ablation for low-/intermediate-risk differentiated thyroid cancer in China: Large randomized clinical trial. Head Neck 2021;43(4):1311-1320.', 'Low- and high-dose radioiodine ablation for low-/intermediate-risk differentiated thyroid cancer in China: Large randomized clinical trial', 'Dong', '2021', '10.1002/hed.26594'),
    '34368999': ('Dong P, Qu Y, Yang L, et al. Outcomes after radioiodine ablation in patients with thyroid cancer: Long-term follow-up of a Chinese randomized clinicaltrial. Clin Endocrinol (Oxf) 2021;95(5):782-789.', 'Outcomes after radioiodine ablation in patients with thyroid cancer: Long-term follow-up of a Chinese randomized clinicaltrial', 'Dong', '2021', '10.1111/cen.14563'),
    '27757803': ('Qu Y, Huang R, Li L. Low- and high-dose radioiodine therapy for low-/intermediate-risk differentiated thyroid cancer: a preliminary clinical trial. Ann Nucl Med 2017;31(1):71-83.', 'Low- and high-dose radioiodine therapy for low-/intermediate-risk differentiated thyroid cancer: a preliminary clinical trial', 'Qu', '2017', '10.1007/s12149-016-1133-4'),
    '28401794': ('Ma C, Feng F, Wang S, et al. Chinese Data of Efficacy of Low- and High-Dose Iodine-131 for the Ablation of Thyroid Remnant. Thyroid 2017;27(6):832-837.', 'Chinese Data of Efficacy of Low- and High-Dose Iodine-131 for the Ablation of Thyroid Remnant', 'Ma', '2017', '10.1089/thy.2015.0658'),
    '39233456': ('Liu S, Wu S, Ma C, et al. Long-Term Outcome of Low- and High-Dose Radioiodine for Thyroid Remnant Ablation. Clin Endocrinol (Oxf) 2024;101(6):682-689.', 'Long-Term Outcome of Low- and High-Dose Radioiodine for Thyroid Remnant Ablation', 'Liu', '2024', '10.1111/cen.15134'),
    '25793928': ('Zhang Y, Liang J, Yang X, et al. Low-dose radioiodine ablation in differentiated thyroid cancer with macroscopic extrathyroidal extension and low level of preablative-stimulated thyroglobulin. Nucl Med Commun 2015;36(6):553-9.', 'Low-dose radioiodine ablation in differentiated thyroid cancer with macroscopic extrathyroidal extension and low level of preablative-stimulated thyroglobulin', 'Zhang', '2015', '10.1097/MNM.0000000000000296'),
    '21040579': ('Kukulska A, Krajewska J, Gawkowska-Suwińska M, et al. Radioiodine thyroid remnant ablation in patients with differentiated thyroid carcinoma (DTC): prospective comparison of long-term outcomes of treatment with 30, 60 and 100 mCi. Thyroid Res 2010;3(1):9.', 'Radioiodine thyroid remnant ablation in patients with differentiated thyroid carcinoma (DTC): prospective comparison of long-term outcomes of treatment with 30, 60 and 100 mCi', 'Kukulska', '2010', '10.1186/1756-6614-3-9'),
    '36160333': ('Kukulska A, Krajewska J, Gawkowska M, et al. Thyroid remnant ablation with radioiodine activity of 30, 60, and 100 mCi in patients with differentiated thyroid cancer - a prospective comparison of long-term outcomes. Arch Med Sci 2022;18(5):1241-1247.', 'Thyroid remnant ablation with radioiodine activity of 30, 60, and 100 mCi in patients with differentiated thyroid cancer - a prospective comparison of long-term outcomes', 'Kukulska', '2022', '10.5114/aoms.2020.97803'),
    '42272564': ('Jay M, Lega IC, Villemure-Poliquin N, et al. Moderate- versus high-activity radioactive iodine in intermediate-risk papillary thyroid cancer: a Canadian cohort study. J Endocr Soc 2026;10(7):bvag066.', 'Moderate- versus high-activity radioactive iodine in intermediate-risk papillary thyroid cancer: a Canadian cohort study', 'Jay', '2026', '10.1210/jendso/bvag066'),
    '22205241': ('Caglar M, Bozkurt FM, Akca CK, et al. Comparison of 800 and 3700 MBq iodine-131 for the postoperative ablation of thyroid remnant in patients with low-risk differentiated thyroid cancer. Nucl Med Commun 2012;33(3):268-74.', 'Comparison of 800 and 3700 MBq iodine-131 for the postoperative ablation of thyroid remnant in patients with low-risk differentiated thyroid cancer', 'Caglar', '2012', '10.1097/MNM.0b013e32834ec5d6'),
    '16967785': ('Zaman Mu, Toor R, Kamal S, et al. A randomized clinical trial comparing 50mCi and 100mCi of iodine-131 for ablation of differentiated thyroid cancers. J Pak Med Assoc 2006;56(8):353-6.', 'A randomized clinical trial comparing 50mCi and 100mCi of iodine-131 for ablation of differentiated thyroid cancers', 'Zaman', '2006', None),
    '23652210': ('Giovanella L, Piccardo A, Paone G, et al. Thyroid lobe ablation with iodine- ¹³¹I in patients with differentiated thyroid carcinoma: a randomized comparison between 1.1 and 3.7 GBq activities. Nucl Med Commun 2013;34(8):767-70.', 'Thyroid lobe ablation with iodine- ¹³¹I in patients with differentiated thyroid carcinoma: a randomized comparison between 1.1 and 3.7 GBq activities', 'Giovanella', '2013', '10.1097/MNM.0b013e3283622f3d'),
    '32332146': ('Piccardo A, Trimboli P, Bottoni G, et al. Radioiodine Ablation of Remaining Thyroid Lobe in Patients with Differentiated Thyroid Cancer Treated by Lobectomy: A Systematic Review and Metaanalysis. J Nucl Med 2020;61(12):1730-1735.', 'Radioiodine Ablation of Remaining Thyroid Lobe in Patients with Differentiated Thyroid Cancer Treated by Lobectomy: A Systematic Review and Metaanalysis', 'Piccardo', '2020', '10.2967/jnumed.120.244384'),
    '32539683': ('Vardarli I, Weidemann F, Aboukoura M, et al. Longer-term recurrence rate after low versus high dose radioiodine ablation for differentiated thyroid Cancer in low and intermediate risk patients: a meta-analysis. BMC Cancer 2020;20(1):550.', 'Longer-term recurrence rate after low versus high dose radioiodine ablation for differentiated thyroid Cancer in low and intermediate risk patients: a meta-analysis', 'Vardarli', '2020', '10.1186/s12885-020-07029-3'),
    '33792650': ('James DL, Ryan ÉJ, Davey MG, et al. Radioiodine Remnant Ablation for Differentiated Thyroid Cancer: A Systematic Review and Meta-analysis. JAMA Otolaryngol Head Neck Surg 2021;147(6):544-552.', 'Radioiodine Remnant Ablation for Differentiated Thyroid Cancer: A Systematic Review and Meta-analysis', 'James', '2021', '10.1001/jamaoto.2021.0288'),
    '23193961': ('Valachis A, Nearchou A. High versus low radioiodine activity in patients with differentiated thyroid cancer: a meta-analysis. Acta Oncol 2013;52(6):1055-61.', 'High versus low radioiodine activity in patients with differentiated thyroid cancer: a meta-analysis', 'Valachis', '2013', '10.3109/0284186X.2012.742959'),
    '23436920': ('Cheng W, Ma C, Fu H, et al. Low- or high-dose radioiodine remnant ablation for differentiated thyroid carcinoma: a meta-analysis. J Clin Endocrinol Metab 2013;98(4):1353-60.', 'Low- or high-dose radioiodine remnant ablation for differentiated thyroid carcinoma: a meta-analysis', 'Cheng', '2013', '10.1210/jc.2012-3682'),
    '26204220': ('Song X, Meng Z, Jia Q, et al. Different Radioiodine Dose for Remnant Thyroid Ablation in Patients With Differentiated Thyroid Cancer: A Meta-analysis. Clin Nucl Med 2015;40(10):774-9.', 'Different Radioiodine Dose for Remnant Thyroid Ablation in Patients With Differentiated Thyroid Cancer: A Meta-analysis', 'Song', '2015', '10.1097/RLU.0000000000000914'),
    '24997645': ('Du P, Jiao X, Zhou Y, et al. Low versus high radioiodine activity to ablate the thyroid after thyroidectomy for cancer: a meta-analysis of randomized controlled trials. Endocrine 2015;48(1):96-105.', 'Low versus high radioiodine activity to ablate the thyroid after thyroidectomy for cancer: a meta-analysis of randomized controlled trials', 'Du', '2015', '10.1007/s12020-014-0333-8'),
    '27406262': ('Shengguang Y, Ji-Eun C, Lijuan HL. I-131 for Remnant Ablation in Differentiated Thyroid Cancer After Thyroidectomy: A Meta-Analysis of Randomized Controlled Evidence. Med Sci Monit 2016;22:2439-50.', 'I-131 for Remnant Ablation in Differentiated Thyroid Cancer After Thyroidectomy: A Meta-Analysis of Randomized Controlled Evidence', 'Shengguang', '2016', '10.12659/msm.896535'),
    '23723055': ('Fang Y, Ding Y, Guo Q, et al. Radioiodine therapy for patients with differentiated thyroid cancer after thyroidectomy: direct comparison and network meta-analyses. J Endocrinol Invest 2013;36(10):896-902.', 'Radioiodine therapy for patients with differentiated thyroid cancer after thyroidectomy: direct comparison and network meta-analyses', 'Fang', '2013', '10.3275/8998'),
    '24025918': ('Ma C, Tang L, Fu H, et al. rhTSH-aided low-activity versus high-activity regimens of radioiodine in residual ablation for differentiated thyroid cancer: a meta-analysis. Nucl Med Commun 2013;34(12):1150-6.', 'rhTSH-aided low-activity versus high-activity regimens of radioiodine in residual ablation for differentiated thyroid cancer: a meta-analysis', 'Ma', '2013', '10.1097/MNM.0b013e328365ac05'),
    '17032718': ('Hackshaw A, Harmer C, Mallick U, et al. 131I activity for remnant ablation in patients with differentiated thyroid cancer: A systematic review. J Clin Endocrinol Metab 2007;92(1):28-38.', '131I activity for remnant ablation in patients with differentiated thyroid cancer: A systematic review', 'Hackshaw', '2007', '10.1210/jc.2006-1345'),
    '33643743': ('Mirghani H, Altidlawi MI, Altedlawi Albalawi IA. The Optimal Activity of Radioactive Iodine for Remnant Ablation in Low/Intermediate Risk Differentiated Thyroid Carcinoma: A Continuous Controversy and Meta-Analysis. Cureus 2021;13(1):e12937.', 'The Optimal Activity of Radioactive Iodine for Remnant Ablation in Low/Intermediate Risk Differentiated Thyroid Carcinoma: A Continuous Controversy and Meta-Analysis', 'Mirghani', '2021', '10.7759/cureus.12937'),
    '16384850': ('Pacini F, Ladenson PW, Schlumberger M, et al. Radioiodine ablation of thyroid remnants after preparation with recombinant human thyrotropin in differentiated thyroid carcinoma: results of an international, randomized, controlled study. J Clin Endocrinol Metab 2006;91(3):926-32.', 'Radioiodine ablation of thyroid remnants after preparation with recombinant human thyrotropin in differentiated thyroid carcinoma: results of an international, randomized, controlled study', 'Pacini', '2006', '10.1210/jc.2005-1651'),
    '18803678': ('Taïeb D, Sebag F, Cherenko M, et al. Quality of life changes and clinical outcomes in thyroid cancer patients undergoing radioiodine remnant ablation (RRA) with recombinant human TSH (rhTSH): a randomized controlled study. Clin Endocrinol (Oxf) 2009;71(1):115-23.', 'Quality of life changes and clinical outcomes in thyroid cancer patients undergoing radioiodine remnant ablation (RRA) with recombinant human TSH (rhTSH): a randomized controlled study', 'Taïeb', '2009', '10.1111/j.1365-2265.2008.03424.x'),
    '20151824': ('Lee J, Yun MJ, Nam KH, et al. Quality of life and effectiveness comparisons of thyroxine withdrawal, triiodothyronine withdrawal, and recombinant thyroid-stimulating hormone administration for low-dose radioiodine remnant ablation of differentiated thyroid carcinoma. Thyroid 2010;20(2):173-9.', 'Quality of life and effectiveness comparisons of thyroxine withdrawal, triiodothyronine withdrawal, and recombinant thyroid-stimulating hormone administration for low-dose radioiodine remnant ablation of differentiated thyroid carcinoma', 'Lee', '2010', '10.1089/thy.2009.0187'),
    '24847453': ('Nygaard B, Bastholt L, Bennedbæk FN, et al. A placebo-controlled, blinded and randomised study on the effects of recombinant human thyrotropin on quality of life in the treatment of thyroid cancer. Eur Thyroid J 2013;2(3):195-202.', 'A placebo-controlled, blinded and randomised study on the effects of recombinant human thyrotropin on quality of life in the treatment of thyroid cancer', 'Nygaard', '2013', '10.1159/000354803'),
    '39509132': ('Tan H, Gu Y, Xiu Y, et al. Recombinant Human Thyrotropin Plus Radioactive Iodine Among Patients With Thyroid Cancer: A Noninferiority Randomized Clinical Trial. JAMA Netw Open 2024;7(11):e2443407.', 'Recombinant Human Thyrotropin Plus Radioactive Iodine Among Patients With Thyroid Cancer: A Noninferiority Randomized Clinical Trial', 'Tan', '2024', '10.1001/jamanetworkopen.2024.43407'),
    '21069705': ('Ma C, Xie J, Liu W, et al. Recombinant human thyrotropin (rhTSH) aided radioiodine treatment for residual or metastatic differentiated thyroid cancer. Cochrane Database Syst Rev 2010;2010(11):CD008302.', 'Recombinant human thyrotropin (rhTSH) aided radioiodine treatment for residual or metastatic differentiated thyroid cancer', 'Ma', '2010', '10.1002/14651858.CD008302.pub2'),
    '24485353': ('Tu J, Wang S, Huo Z, et al. Recombinant human thyrotropin-aided versus thyroid hormone withdrawal-aided radioiodine treatment for differentiated thyroid cancer after total thyroidectomy: a meta-analysis. Radiother Oncol 2014;110(1):25-30.', 'Recombinant human thyrotropin-aided versus thyroid hormone withdrawal-aided radioiodine treatment for differentiated thyroid cancer after total thyroidectomy: a meta-analysis', 'Tu', '2014', '10.1016/j.radonc.2013.12.018'),
    '24932083': ('Pak K, Cheon GJ, Kang KW, et al. The effectiveness of recombinant human thyroid-stimulating hormone versus thyroid hormone withdrawal prior to radioiodine remnant ablation in thyroid cancer: a meta-analysis of randomized controlled trials. J Korean Med Sci 2014;29(6):811-7.', 'The effectiveness of recombinant human thyroid-stimulating hormone versus thyroid hormone withdrawal prior to radioiodine remnant ablation in thyroid cancer: a meta-analysis of randomized controlled trials', 'Pak', '2014', '10.3346/jkms.2014.29.6.811'),
    '24844252': ('Fu H, Ma C, Tang L, et al. Recombinant human thyrotropin versus thyroid hormone withdrawal in radioiodine remnant ablation for differentiated thyroid cancer: a meta-analysis. Q J Nucl Med Mol Imaging 2015;59(1):121-8.', 'Recombinant human thyrotropin versus thyroid hormone withdrawal in radioiodine remnant ablation for differentiated thyroid cancer: a meta-analysis', 'Fu', '2015', None),
    '39741877': ('Yao Q, Song L, Xu J, et al. Medium- and long-term recurrence after radioiodine therapy for differentiated thyroid carcinoma with recombinant human thyrotropin: a meta-analysis. Front Endocrinol (Lausanne) 2024;15:1474121.', 'Medium- and long-term recurrence after radioiodine therapy for differentiated thyroid carcinoma with recombinant human thyrotropin: a meta-analysis', 'Yao', '2024', '10.3389/fendo.2024.1474121'),
    '36525783': ('Sunavala-Dossabhoy G, Petti S. Effect of recombinant human thyroid stimulating hormone on long-term salivary gland dysfunction in thyroid cancer patients treated with radioactive iodine. A systematic review. Oral Oncol 2023;136:106280.', 'Effect of recombinant human thyroid stimulating hormone on long-term salivary gland dysfunction in thyroid cancer patients treated with radioactive iodine. A systematic review', 'Sunavala-Dossabhoy', '2023', '10.1016/j.oraloncology.2022.106280'),
    '35484696': ('Herbert G, England C, Perry R, et al. Impact of low iodine diets on ablation success in differentiated thyroid cancer: A mixed-methods systematic review and meta-analysis. Clin Endocrinol (Oxf) 2022;97(6):702-729.', 'Impact of low iodine diets on ablation success in differentiated thyroid cancer: A mixed-methods systematic review and meta-analysis', 'Herbert', '2022', '10.1111/cen.14751'),
    '36514927': ('Genc M, Yildirim A, Yildirim N. Is a strict restricted-iodine diet necessary for preparation of radioactive iodine therapy? Nucl Med Commun 2023;44(1):44-48.', 'Is a strict restricted-iodine diet necessary for preparation of radioactive iodine therapy?', 'Genc', '2023', '10.1097/MNM.0000000000001632'),
    '21162685': ('Morsch EP, Vanacor R, Furlanetto TW, et al. Two weeks of a low-iodine diet are equivalent to 3 weeks for lowering urinary iodine and increasing thyroid radioactive iodine uptake. Thyroid 2011;21(1):61-7.', 'Two weeks of a low-iodine diet are equivalent to 3 weeks for lowering urinary iodine and increasing thyroid radioactive iodine uptake', 'Morsch', '2011', '10.1089/thy.2010.0232'),
    '30560716': ('Jin Y, Ruan M, Cheng L, et al. Radioiodine Uptake and Thyroglobulin-Guided Radioiodine Remnant Ablation in Patients with Differentiated Thyroid Cancer: A Prospective, Randomized, Open-Label, Controlled Trial. Thyroid 2019;29(1):101-110.', 'Radioiodine Uptake and Thyroglobulin-Guided Radioiodine Remnant Ablation in Patients with Differentiated Thyroid Cancer: A Prospective, Randomized, Open-Label, Controlled Trial', 'Jin', '2019', '10.1089/thy.2018.0028'),
    '27738010': ('Deandreis D, Rubino C, Tala H, et al. Comparison of Empiric Versus Whole-Body/-Blood Clearance Dosimetry-Based Approach to Radioactive Iodine Treatment in Patients with Metastases from Differentiated Thyroid Cancer. J Nucl Med 2017;58(5):717-722.', 'Comparison of Empiric Versus Whole-Body/-Blood Clearance Dosimetry-Based Approach to Radioactive Iodine Treatment in Patients with Metastases from Differentiated Thyroid Cancer', 'Deandreis', '2017', '10.2967/jnumed.116.179606'),
    '21849530': ('Klubo-Gwiezdzinska J, Van Nostrand D, Atkins F, et al. Efficacy of dosimetric versus empiric prescribed activity of 131I for therapy of differentiated thyroid cancer. J Clin Endocrinol Metab 2011;96(10):3217-25.', 'Efficacy of dosimetric versus empiric prescribed activity of 131I for therapy of differentiated thyroid cancer', 'Klubo-Gwiezdzinska', '2011', '10.1210/jc.2011-0494'),
    '22953991': ('Yamazaki CA, Padovani RP, Biscolla RP, et al. Lithium as an adjuvant in the postoperative ablation of remnant tissue in low-risk thyroid carcinoma. Thyroid 2012;22(10):1002-6.', 'Lithium as an adjuvant in the postoperative ablation of remnant tissue in low-risk thyroid carcinoma', 'Yamazaki', '2012', '10.1089/thy.2011.0372'),
    '29972703': ('Luo H, Tobey A, Auh S, et al. The effect of lithium on the progression-free and overall survival in patients with metastatic differentiated thyroid cancer undergoing radioactive iodine therapy. Clin Endocrinol (Oxf) 2018;89(4):481-488.', 'The effect of lithium on the progression-free and overall survival in patients with metastatic differentiated thyroid cancer undergoing radioactive iodine therapy', 'Luo', '2018', '10.1111/cen.13806'),
    '27670568': ('Suman P, Wang CH, Moo-Young TA, et al. Timing of Adjuvant Radioactive Iodine Therapy Does Not Affect Overall Survival in Low- and Intermediate-Risk Papillary Thyroid Carcinoma. Am Surg 2016;82(9):807-14.', 'Timing of Adjuvant Radioactive Iodine Therapy Does Not Affect Overall Survival in Low- and Intermediate-Risk Papillary Thyroid Carcinoma', 'Suman', '2016', None),
    '27018620': ('Suman P, Wang CH, Abadin SS, et al. TIMING OF RADIOACTIVE IODINE THERAPY DOES NOT IMPACT OVERALL SURVIVAL IN HIGH-RISK PAPILLARY THYROID CARCINOMA. Endocr Pract 2016;22(7):822-31.', 'TIMING OF RADIOACTIVE IODINE THERAPY DOES NOT IMPACT OVERALL SURVIVAL IN HIGH-RISK PAPILLARY THYROID CARCINOMA', 'Suman', '2016', '10.4158/EP151088.OR'),
    '27549175': ('Scheffel RS, Zanella AB, Dora JM, et al. Timing of Radioactive Iodine Administration Does Not Influence Outcomes in Patients with Differentiated Thyroid Carcinoma. Thyroid 2016;26(11):1623-1629.', 'Timing of Radioactive Iodine Administration Does Not Influence Outcomes in Patients with Differentiated Thyroid Carcinoma', 'Scheffel', '2016', '10.1089/thy.2016.0038'),
    '29338092': ('Li H, Zhang YQ, Wang C, et al. Delayed initial radioiodine therapy related to incomplete response in low- to intermediate-risk differentiated thyroid cancer. Clin Endocrinol (Oxf) 2018;88(4):601-606.', 'Delayed initial radioiodine therapy related to incomplete response in low- to intermediate-risk differentiated thyroid cancer', 'Li', '2018', '10.1111/cen.13551'),
    '34858329': ('Yu F, Li X, Ji Y, et al. Delayed Initial Radioiodine Adjuvant Therapy Does Affect Biochemical Response in Intermediate- to High-Risk Differentiated Thyroid Cancer. Front Endocrinol (Lausanne) 2021;12:743310.', 'Delayed Initial Radioiodine Adjuvant Therapy Does Affect Biochemical Response in Intermediate- to High-Risk Differentiated Thyroid Cancer', 'Yu', '2021', '10.3389/fendo.2021.743310'),
    '31723361': ('Krajewska J, Jarzab M, Kukulska A, et al. Postoperative Radioiodine Treatment within 9 Months from Diagnosis Significantly Reduces the Risk of Relapse in Low-Risk Differentiated Thyroid Carcinoma. Nucl Med Mol Imaging 2019;53(5):320-327.', 'Postoperative Radioiodine Treatment within 9 Months from Diagnosis Significantly Reduces the Risk of Relapse in Low-Risk Differentiated Thyroid Carcinoma', 'Krajewska', '2019', '10.1007/s13139-019-00608-8'),
    '15695785': ('Nakada K, Ishibashi T, Takei T, et al. Does lemon candy decrease salivary gland damage after radioiodine therapy for thyroid cancer? J Nucl Med 2005;46(2):261-6.', 'Does lemon candy decrease salivary gland damage after radioiodine therapy for thyroid cancer?', 'Nakada', '2005', None),
    '42545543': ('Frankowski Dagostin A, Rehandhika NY, Potiguara de Souza AL, et al. Early versus delayed oral sialagogues for the prevention of salivary gland dysfunction after radioiodine therapy in differentiated thyroid cancer: a systematic review. Endocrine 2026;91(1).', 'Early versus delayed oral sialagogues for the prevention of salivary gland dysfunction after radioiodine therapy in differentiated thyroid cancer: a systematic review', 'Frankowski Dagostin', '2026', '10.1007/s12020-026-04727-z'),
    '20625723': ('Jentzen W, Balschuweit D, Schmitz J, et al. The influence of saliva flow stimulation on the absorbed radiation dose to the salivary glands during radioiodine therapy of thyroid cancer using 124I PET(/CT) imaging. Eur J Nucl Med Mol Imaging 2010;37(12):2298-306.', 'The influence of saliva flow stimulation on the absorbed radiation dose to the salivary glands during radioiodine therapy of thyroid cancer using 124I PET(/CT) imaging', 'Jentzen', '2010', '10.1007/s00259-010-1532-z'),
    '24177041': ('Kulkarni K, Van Nostrand D, Atkins F, et al. Does lemon juice increase radioiodine reaccumulation within the parotid glands more than if lemon juice is not administered? Nucl Med Commun 2014;35(2):210-6.', 'Does lemon juice increase radioiodine reaccumulation within the parotid glands more than if lemon juice is not administered?', 'Kulkarni', '2014', '10.1097/MNM.0000000000000034'),
    '26501458': ('Jentzen W, Richter M, Nagarajah J, et al. Chewing-gum stimulation did not reduce the absorbed dose to salivary glands during radioiodine treatment of thyroid cancer as inferred from pre-therapy (124)I PET/CT imaging. EJNMMI Phys 2014;1(1):100.', 'Chewing-gum stimulation did not reduce the absorbed dose to salivary glands during radioiodine treatment of thyroid cancer as inferred from pre-therapy (124)I PET/CT imaging', 'Jentzen', '2014', '10.1186/s40658-014-0100-1'),
    '29696945': ('Haghighatafshar M, Nowshad R, Etemadi Z, et al. The effect of chewing-gum on dose rate of salivary gland in differentiated thyroid carcinoma patients treated with radioiodine. Q J Nucl Med Mol Imaging 2020;64(3):321-325.', 'The effect of chewing-gum on dose rate of salivary gland in differentiated thyroid carcinoma patients treated with radioiodine', 'Haghighatafshar', '2020', '10.23736/S1824-4785.18.03078-9'),
    '19821441': ('Ma C, Xie J, Chen Q, et al. Amifostine for salivary glands in high-dose radioactive iodine treated differentiated thyroid cancer. Cochrane Database Syst Rev 2009;2009(4):CD007956.', 'Amifostine for salivary glands in high-dose radioactive iodine treated differentiated thyroid cancer', 'Ma', '2009', '10.1002/14651858.CD007956.pub2'),
    '9817273': ('Bohuslavizki KH, Klutmann S, Brenner W, et al. Salivary gland protection by amifostine in high-dose radioiodine treatment: results of a double-blind placebo-controlled study. J Clin Oncol 1998;16(11):3542-9.', 'Salivary gland protection by amifostine in high-dose radioiodine treatment: results of a double-blind placebo-controlled study', 'Bohuslavizki', '1998', '10.1200/JCO.1998.16.11.3542'),
    '18341378': ('Kim SJ, Choi HY, Kim IJ, et al. Limited cytoprotective effects of amifostine in high-dose radioactive iodine 131-treated well-differentiated thyroid cancer patients: analysis of quantitative salivary scan. Thyroid 2008;18(3):325-31.', 'Limited cytoprotective effects of amifostine in high-dose radioactive iodine 131-treated well-differentiated thyroid cancer patients: analysis of quantitative salivary scan', 'Kim', '2008', '10.1089/thy.2007.0191'),
    '23708871': ('Fallahi B, Beiki D, Abedi SM, et al. Does vitamin E protect salivary glands from I-131 radiation damage in patients with thyroid cancer? Nucl Med Commun 2013;34(8):777-86.', 'Does vitamin E protect salivary glands from I-131 radiation damage in patients with thyroid cancer?', 'Fallahi', '2013', '10.1097/MNM.0b013e328362b1f2'),
    '28806348': ('Upadhyaya A, Zhou P, Meng Z, et al. Radioprotective effect of vitamin E on salivary glands after radioiodine therapy for differentiated thyroid cancer: a randomized-controlled trial. Nucl Med Commun 2017;38(11):891-903.', 'Radioprotective effect of vitamin E on salivary glands after radioiodine therapy for differentiated thyroid cancer: a randomized-controlled trial', 'Upadhyaya', '2017', '10.1097/MNM.0000000000000727'),
    '35950355': ('Cheng Y, Tong H, Li X, et al. Effect of vitamin E and supragingival scaling on salivary gland function in patients with differentiated thyroid cancer treated with 131I. Nucl Med Commun 2022;43(9):995-1003.', 'Effect of vitamin E and supragingival scaling on salivary gland function in patients with differentiated thyroid cancer treated with 131I', 'Cheng', '2022', '10.1097/MNM.0000000000001605'),
    '38312062': ('Tong H, Yue R, Fang J, et al. Effects of postoperative antioxidants on the salivary glands in patients with thyroid cancer undergoing radioactive iodine-131 treatment. Nucl Med Commun 2024;45(4):312-320.', 'Effects of postoperative antioxidants on the salivary glands in patients with thyroid cancer undergoing radioactive iodine-131 treatment', 'Tong', '2024', '10.1097/MNM.0000000000001817'),
    '28315910': ('Son H, Lee SM, Yoon RG, et al. Effect of selenium supplementation for protection of salivary glands from iodine-131 radiation damage in patients with differentiated thyroid cancer. Hell J Nucl Med 2017;20(1):62-70.', 'Effect of selenium supplementation for protection of salivary glands from iodine-131 radiation damage in patients with differentiated thyroid cancer', 'Son', '2017', '10.1967/s002449910508'),
    '31274608': ('Son SH, Lee CH, Jung JH, et al. The Preventive Effect of Parotid Gland Massage on Salivary Gland Dysfunction During High-Dose Radioactive Iodine Therapy for Differentiated Thyroid Cancer: A Randomized Clinical Trial. Clin Nucl Med 2019;44(8):625-633.', 'The Preventive Effect of Parotid Gland Massage on Salivary Gland Dysfunction During High-Dose Radioactive Iodine Therapy for Differentiated Thyroid Cancer: A Randomized Clinical Trial', 'Son', '2019', '10.1097/RLU.0000000000002602'),
    '25121980': ('Hong CM, Son SH, Kim CY, et al. Emptying effect of massage on parotid gland radioiodine content. Nucl Med Commun 2014;35(11):1127-31.', 'Emptying effect of massage on parotid gland radioiodine content', 'Hong', '2014', '10.1097/MNM.0000000000000176'),
    '22524471': ('Kim HW, Ahn BC, Lee SW, et al. Effect of parotid gland massage on parotid gland Tc-99m pertechnetate uptake. Thyroid 2012;22(6):611-6.', 'Effect of parotid gland massage on parotid gland Tc-99m pertechnetate uptake', 'Kim', '2012', '10.1089/thy.2011.0188'),
    '18344428': ('Silberstein EB. Reducing the incidence of 131I-induced sialadenitis: the role of pilocarpine. J Nucl Med 2008;49(4):546-9.', 'Reducing the incidence of 131I-induced sialadenitis: the role of pilocarpine', 'Silberstein', '2008', '10.2967/jnumed.107.049411'),
    '29517578': ('Haghighatafshar M, Ghaedian M, Etemadi Z, et al. Pilocarpine effect on dose rate of salivary gland in differentiated thyroid carcinoma patients treated with radioiodine. Nucl Med Commun 2018;39(5):430-434.', 'Pilocarpine effect on dose rate of salivary gland in differentiated thyroid carcinoma patients treated with radioiodine', 'Haghighatafshar', '2018', '10.1097/MNM.0000000000000820'),
    '34954424': ('Campanhã D, PereiraLIMA EN, Alves FA, et al. Bethanechol used to prevent salivary gland dysfunction in patients submitted to radioactive iodine therapy: A double blind, placebo-controlled, randomized study. J Stomatol Oral Maxillofac Surg 2022;123(5):e626-e630.', 'Bethanechol used to prevent salivary gland dysfunction in patients submitted to radioactive iodine therapy: A double blind, placebo-controlled, randomized study', 'Campanhã', '2022', '10.1016/j.jormas.2021.12.014'),
    '28042578': ('Nakayama M, Okizaki A, Takahashi K. A Randomized Controlled Trial for the Effectiveness of Aromatherapy in Decreasing Salivary Gland Damage following Radioactive Iodine Therapy for Differentiated Thyroid Cancer. Biomed Res Int 2016;2016:9509810.', 'A Randomized Controlled Trial for the Effectiveness of Aromatherapy in Decreasing Salivary Gland Damage following Radioactive Iodine Therapy for Differentiated Thyroid Cancer', 'Nakayama', '2016', '10.1155/2016/9509810'),
    '37829808': ('Nomura K, Nakayama M, Okizaki A. Benefits of basil tea for patients with differentiated thyroid cancer during radioiodine therapy: A randomized controlled trial. Heliyon 2023;9(10):e20691.', 'Benefits of basil tea for patients with differentiated thyroid cancer during radioiodine therapy: A randomized controlled trial', 'Nomura', '2023', '10.1016/j.heliyon.2023.e20691'),
    '36765697': ('Mortazavi SMJ, Nowroozi S, Haghani M, et al. Probiotic Bacteria Cannot Mitigate the Adverse Effects of Radioactive Iodine-131 Treatment. Cancers (Basel) 2023;15(3).', 'Probiotic Bacteria Cannot Mitigate the Adverse Effects of Radioactive Iodine-131 Treatment', 'Mortazavi', '2023', '10.3390/cancers15030740'),
    '42018484': ('Bondet de La Bernardie S, Bernier MO, Buffet C, et al. Salivary and lacrimal disorders in patients treated with radioiodine for differentiated thyroid cancer. Eur Thyroid J 2026;15(3).', 'Salivary and lacrimal disorders in patients treated with radioiodine for differentiated thyroid cancer', 'Bondet de La Bernardie', '2026', '10.1530/ETJ-25-0402'),
    '36105397': ('Auttara-Atthakorn A, Sungmala J, Anothaisintawee T, et al. Prevention of salivary gland dysfunction in patients treated with radioiodine for differentiated thyroid cancer: A systematic review of randomized controlled trials. Front Endocrinol (Lausanne) 2022;13:960265.', 'Prevention of salivary gland dysfunction in patients treated with radioiodine for differentiated thyroid cancer: A systematic review of randomized controlled trials', 'Auttara-Atthakorn', '2022', '10.3389/fendo.2022.960265'),
    '39792256': ('Mercadante V, Smith DK, Abdalla-Aslan R, et al. A systematic review of salivary gland hypofunction and/or xerostomia induced by non-surgical cancer therapies: prevention strategies. Support Care Cancer 2025;33(2):87.', 'A systematic review of salivary gland hypofunction and/or xerostomia induced by non-surgical cancer therapies: prevention strategies', 'Mercadante', '2025', '10.1007/s00520-024-09113-x'),
    '19281429': ('Sawka AM, Thabane L, Parlea L, et al. Second primary malignancy risk after radioactive iodine treatment for thyroid cancer: a systematic review and meta-analysis. Thyroid 2009;19(5):451-7.', 'Second primary malignancy risk after radioactive iodine treatment for thyroid cancer: a systematic review and meta-analysis', 'Sawka', '2009', '10.1089/thy.2008.0392'),
    '30370820': ('Yu CY, Saeed O, Goldberg AS, et al. A Systematic Review and Meta-Analysis of Subsequent Malignant Neoplasm Risk After Radioactive Iodine Treatment of Thyroid Cancer. Thyroid 2018;28(12):1662-1673.', 'A Systematic Review and Meta-Analysis of Subsequent Malignant Neoplasm Risk After Radioactive Iodine Treatment of Thyroid Cancer', 'Yu', '2018', '10.1089/thy.2018.0244'),
    '40552857': ('Su H, Yang F, Wang Z, et al. Meta-analysis of secondary hematologic malignancy risks following radioactive iodine therapy for differentiated thyroid cancer. Int J Surg 2025;111(10):7312-7321.', 'Meta-analysis of secondary hematologic malignancy risks following radioactive iodine therapy for differentiated thyroid cancer', 'Su', '2025', '10.1097/JS9.0000000000002813'),
    '26513055': ('Zhang Y, Liang J, Li H, et al. Risk of second primary breast cancer after radioactive iodine treatment in thyroid cancer: a systematic review and meta-analysis. Nucl Med Commun 2016;37(2):110-5.', 'Risk of second primary breast cancer after radioactive iodine treatment in thyroid cancer: a systematic review and meta-analysis', 'Zhang', '2016', '10.1097/MNM.0000000000000419'),
    '36821433': ('Kim KJ, Kim KJ, Choi J, et al. Linear association between radioactive iodine dose and second primary malignancy risk in thyroid cancer. J Natl Cancer Inst 2023;115(6):695-702.', 'Linear association between radioactive iodine dose and second primary malignancy risk in thyroid cancer', 'Kim', '2023', '10.1093/jnci/djad040'),
    '37982105': ('Hong CM, Son J, Hyun MK, et al. Second Primary Malignancy After Radioiodine Therapy in Thyroid Cancer Patient: A Nationwide Study. Nucl Med Mol Imaging 2023;57(6):275-286.', 'Second Primary Malignancy After Radioiodine Therapy in Thyroid Cancer Patient: A Nationwide Study', 'Hong', '2023', '10.1007/s13139-023-00818-1'),
    '42811622': ('Lin SF, Lu YL, Wu CL, et al. Second primary malignancy risk following radioactive iodine therapy for thyroid cancer: a population-based matched cohort study in Taiwan. Eur J Endocrinol 2026;195(4):600-610.', 'Second primary malignancy risk following radioactive iodine therapy for thyroid cancer: a population-based matched cohort study in Taiwan', 'Lin', '2026', '10.1093/ejendo/lvag187'),
    '29252123': ('Molenaar RJ, Sidana S, Radivoyevitch T, et al. Risk of Hematologic Malignancies After Radioiodine Treatment of Well-Differentiated Thyroid Cancer. J Clin Oncol 2018;36(18):1831-1839.', 'Risk of Hematologic Malignancies After Radioiodine Treatment of Well-Differentiated Thyroid Cancer', 'Molenaar', '2018', '10.1200/JCO.2017.75.0232'),
    '35044839': ('Pasqual E, Schonfeld S, Morton LM, et al. Association Between Radioactive Iodine Treatment for Pediatric and Young Adulthood Differentiated Thyroid Cancer and Risk of Second Primary Malignancies. J Clin Oncol 2022;40(13):1439-1449.', 'Association Between Radioactive Iodine Treatment for Pediatric and Young Adulthood Differentiated Thyroid Cancer and Risk of Second Primary Malignancies', 'Pasqual', '2022', '10.1200/JCO.21.01841'),
    '40839358': ('An JJ, Choi MS, Yang C, et al. Age-Specific Risk of Second Primary Malignant Neoplasm After Radioactive Iodine Treatment for Differentiated Thyroid Cancer. JAMA Otolaryngol Head Neck Surg 2025;151(10):947-956.', 'Age-Specific Risk of Second Primary Malignant Neoplasm After Radioactive Iodine Treatment for Differentiated Thyroid Cancer', 'An', '2025', '10.1001/jamaoto.2025.2626'),
    '42605188': ('Bello R, Yackobovitch-Gavan M, Lazar L, et al. Second Primary Malignancies Among Pediatric and Young Adult Survivors of Differentiated Thyroid Cancer: Real-World Evidence. Thyroid 2026;36(10):1094-1105.', 'Second Primary Malignancies Among Pediatric and Young Adult Survivors of Differentiated Thyroid Cancer: Real-World Evidence', 'Bello', '2026', '10.1177/10507256261475827'),
    '35362796': ('Kim S, Bang JI, Boo D, et al. Second primary malignancy risk in thyroid cancer and matched patients with and without radioiodine therapy analysis from the observational health data sciences and informatics. Eur J Nucl Med Mol Imaging 2022;49(10):3547-3556.', 'Second primary malignancy risk in thyroid cancer and matched patients with and without radioiodine therapy analysis from the observational health data sciences and informatics', 'Kim', '2022', '10.1007/s00259-022-05779-9'),
    '33012254': ('Piek MW, Postma EL, van Leeuwaarde R, et al. The Effect of Radioactive Iodine Therapy on Ovarian Function and Fertility in Female Thyroid Cancer Patients: A Systematic Review and Meta-Analysis. Thyroid 2021;31(4):658-668.', 'The Effect of Radioactive Iodine Therapy on Ovarian Function and Fertility in Female Thyroid Cancer Patients: A Systematic Review and Meta-Analysis', 'Piek', '2021', '10.1089/thy.2020.0356'),
    '34009542': ('Zhang L, Huang Y, Zheng Y, et al. The effect of I-131 therapy on pregnancy outcomes after thyroidectomy in patients with differentiated thyroid carcinoma: a meta-analysis. Endocrine 2021;73(2):301-307.', 'The effect of I-131 therapy on pregnancy outcomes after thyroidectomy in patients with differentiated thyroid carcinoma: a meta-analysis', 'Zhang', '2021', '10.1007/s12020-021-02657-6'),
    '37855387': ('Cai Y, Yang Y, Pang X, et al. The effect of radioactive iodine treatment for differentiated thyroid cancer on male gonadal function: a meta-analysis. Endocr Connect 2023;12(12).', 'The effect of radioactive iodine treatment for differentiated thyroid cancer on male gonadal function: a meta-analysis', 'Cai', '2023', '10.1530/EC-23-0299'),
    '20660039': ('Sugitani I, Fujimoto Y. Does postoperative thyrotropin suppression therapy truly decrease recurrence in papillary thyroid carcinoma? A randomized controlled trial. J Clin Endocrinol Metab 2010;95(10):4576-83.', 'Does postoperative thyrotropin suppression therapy truly decrease recurrence in papillary thyroid carcinoma? A randomized controlled trial', 'Sugitani', '2010', '10.1210/jc.2010-0161'),
    '22136848': ('Sugitani I, Fujimoto Y. Effect of postoperative thyrotropin suppressive therapy on bone mineral density in patients with papillary thyroid carcinoma: a prospective controlled study. Surgery 2011;150(6):1250-7.', 'Effect of postoperative thyrotropin suppressive therapy on bone mineral density in patients with papillary thyroid carcinoma: a prospective controlled study', 'Sugitani', '2011', '10.1016/j.surg.2011.09.013'),
    '34034365': ('Lee EK, Kang YE, Park YJ, et al. A Multicenter, Randomized, Controlled Trial for Assessing the Usefulness of Suppressing Thyroid Stimulating Hormone Target Levels after Thyroid Lobectomy in Low to Intermediate Risk Thyroid Cancer Patients (MASTER): A Study Protocol. Endocrinol Metab (Seoul) 2021;36(3):574-581.', 'A Multicenter, Randomized, Controlled Trial for Assessing the Usefulness of Suppressing Thyroid Stimulating Hormone Target Levels after Thyroid Lobectomy in Low to Intermediate Risk Thyroid Cancer Patients (MASTER): A Study Protocol', 'Lee', '2021', '10.3803/EnM.2020.943'),
    '38205091': ('Lee JK, Ku EJ, Kim SJ, et al. Effect of thyroid-stimulating hormone suppression on quality of life in thyroid lobectomy patients: interim analysis of a multicenter, randomized controlled trial in low- to intermediate-risk thyroid cancer patients (MASTER study). Ann Surg Treat Res 2024;106(1):19-30.', 'Effect of thyroid-stimulating hormone suppression on quality of life in thyroid lobectomy patients: interim analysis of a multicenter, randomized controlled trial in low- to intermediate-risk thyroid cancer patients (MASTER study)', 'Lee', '2024', '10.4174/astr.2024.106.1.19'),
    '38717947': ('Gubbi S, Al-Jundi M, Foerster P, et al. The Effect of Thyrotropin Suppression on Survival Outcomes in Patients with Differentiated Thyroid Cancer: A Systematic Review and Meta-Analysis. Thyroid 2024;34(6):674-686.', 'The Effect of Thyrotropin Suppression on Survival Outcomes in Patients with Differentiated Thyroid Cancer: A Systematic Review and Meta-Analysis', 'Gubbi', '2024', '10.1089/thy.2023.0711'),
    '40811629': ('Cho YY, Ahn SH, Kim M, et al. TSH Cutoffs and Recurrence Risk in Differentiated Thyroid Carcinomas: A Systematic Review and Meta-Analysis. J Clin Endocrinol Metab 2025;110(12):3588-3598.', 'TSH Cutoffs and Recurrence Risk in Differentiated Thyroid Carcinomas: A Systematic Review and Meta-Analysis', 'Cho', '2025', '10.1210/clinem/dgaf463'),
    '30707227': ('Klubo-Gwiezdzinska J, Auh S, Gershengorn M, et al. Association of Thyrotropin Suppression With Survival Outcomes in Patients With Intermediate- and High-Risk Differentiated Thyroid Cancer. JAMA Netw Open 2019;2(2):e187754.', 'Association of Thyrotropin Suppression With Survival Outcomes in Patients With Intermediate- and High-Risk Differentiated Thyroid Cancer', 'Klubo-Gwiezdzinska', '2019', '10.1001/jamanetworkopen.2018.7754'),
    '33794503': ('Kostopoulos G, Doundoulakis I, Antza C, et al. Incident atrial fibrillation in patients with differentiated thyroid cancer: a meta-analysis. Endocr Relat Cancer 2021;28(5):325-335.', 'Incident atrial fibrillation in patients with differentiated thyroid cancer: a meta-analysis', 'Kostopoulos', '2021', '10.1530/ERC-20-0496'),
    '34302730': ('Ku EJ, Yoo WS, Lee EK, et al. Effect of TSH Suppression Therapy on Bone Mineral Density in Differentiated Thyroid Cancer: A Systematic Review and Meta-analysis. J Clin Endocrinol Metab 2021;106(12):3655-3667.', 'Effect of TSH Suppression Therapy on Bone Mineral Density in Differentiated Thyroid Cancer: A Systematic Review and Meta-analysis', 'Ku', '2021', '10.1210/clinem/dgab539'),
    '21034228': ('Tuttle RM, Tala H, Shah J, et al. Estimating risk of recurrence in differentiated thyroid cancer after total thyroidectomy and radioactive iodine remnant ablation: using response to therapy variables to modify the initial risk estimates predicted by the new American Thyroid Association staging system. Thyroid 2010;20(12):1341-9.', 'Estimating risk of recurrence in differentiated thyroid cancer after total thyroidectomy and radioactive iodine remnant ablation: using response to therapy variables to modify the initial risk estimates predicted by the new American Thyroid Association staging system', 'Tuttle', '2010', '10.1089/thy.2010.0178'),
    '38149602': ('Tran TV, Schonfeld SJ, Pasqual E, et al. All-Cause and Cause-Specific Mortality Among Low-Risk Differentiated Thyroid Cancer Survivors in the United States. Thyroid 2024;34(2):215-224.', 'All-Cause and Cause-Specific Mortality Among Low-Risk Differentiated Thyroid Cancer Survivors in the United States', 'Tran', '2024', '10.1089/thy.2023.0449'),
    '16684830': ('Durante C, Haddy N, Baudin E, et al. Long-term outcome of 444 patients with distant metastases from papillary and follicular thyroid carcinoma: benefits and limits of radioiodine therapy. J Clin Endocrinol Metab 2006;91(8):2892-9.', 'Long-term outcome of 444 patients with distant metastases from papillary and follicular thyroid carcinoma: benefits and limits of radioiodine therapy', 'Durante', '2006', '10.1210/jc.2005-2838'),
    '33300952': ('Livhits MJ, Zhu CY, Kuo EJ, et al. Effectiveness of Molecular Testing Techniques for Diagnosis of Indeterminate Thyroid Nodules: A Randomized Clinical Trial. JAMA Oncol 2021;7(1):70-77.', 'Effectiveness of Molecular Testing Techniques for Diagnosis of Indeterminate Thyroid Nodules: A Randomized Clinical Trial', 'Livhits', '2021', '10.1001/jamaoncol.2020.5935'),
    '36995878': ('Kim NE, Raghunathan RS, Hughes EG, et al. Bethesda III and IV Thyroid Nodules Managed Nonoperatively After Molecular Testing With Afirma GSC or Thyroseq v3. J Clin Endocrinol Metab 2023;108(9):e698-e703.', 'Bethesda III and IV Thyroid Nodules Managed Nonoperatively After Molecular Testing With Afirma GSC or Thyroseq v3', 'Kim', '2023', '10.1210/clinem/dgad181'),
    '34981165': ('de Koster EJ, de Geus-Oei LF, Brouwers AH, et al. [18F]FDG-PET/CT to prevent futile surgery in indeterminate thyroid nodules: a blinded, randomised controlled multicentre trial. Eur J Nucl Med Mol Imaging 2022;49(6):1970-1984.', '[18F]FDG-PET/CT to prevent futile surgery in indeterminate thyroid nodules: a blinded, randomised controlled multicentre trial', 'de Koster', '2022', '10.1007/s00259-021-05627-2'),
    '39252469': ('Mehanna H, Deeks JJ, Boelaert K, et al. Real-time ultrasound elastography in the diagnosis of newly identified thyroid nodules in adults: the ElaTION RCT. Health Technol Assess 2024;28(46):1-51.', 'Real-time ultrasound elastography in the diagnosis of newly identified thyroid nodules in adults: the ElaTION RCT', 'Mehanna', '2024', '10.3310/PLEQ4874'),
    '33057762': ('Kim PH, Suh CH, Baek JH, et al. Unnecessary thyroid nodule biopsy rates under four ultrasound risk stratification systems: a systematic review and meta-analysis. Eur Radiol 2021;31(5):2877-2885.', 'Unnecessary thyroid nodule biopsy rates under four ultrasound risk stratification systems: a systematic review and meta-analysis', 'Kim', '2021', '10.1007/s00330-020-07384-6'),
    '32303153': ('Kim PH, Suh CH, Baek JH, et al. Diagnostic Performance of Four Ultrasound Risk Stratification Systems: A Systematic Review and Meta-Analysis. Thyroid 2020;30(8):1159-1168.', 'Diagnostic Performance of Four Ultrasound Risk Stratification Systems: A Systematic Review and Meta-Analysis', 'Kim', '2020', '10.1089/thy.2019.0812'),
    '31690937': ('Castellana M, Castellana C, Treglia G, et al. Performance of Five Ultrasound Risk Stratification Systems in Selecting Thyroid Nodules for FNA. J Clin Endocrinol Metab 2020;105(5).', 'Performance of Five Ultrasound Risk Stratification Systems in Selecting Thyroid Nodules for FNA', 'Castellana', '2020', '10.1210/clinem/dgz170'),
    '32544875': ('Castellana M, Grani G, Radzina M, et al. Performance of EU-TIRADS in malignancy risk stratification of thyroid nodules: a meta-analysis. Eur J Endocrinol 2020;183(3):255-264.', 'Performance of EU-TIRADS in malignancy risk stratification of thyroid nodules: a meta-analysis', 'Castellana', '2020', '10.1530/EJE-20-0204'),
    '41324437': ('Dowell N, Begum S, Muzaffar J, et al. Comparing the diagnostic accuracy of Afirma GSC to ThyroSeq V3 in cytologically indeterminate thyroid nodules. Eur Thyroid J 2025;14(6).', 'Comparing the diagnostic accuracy of Afirma GSC to ThyroSeq V3 in cytologically indeterminate thyroid nodules', 'Dowell', '2025', '10.1530/ETJ-25-0296'),
    '35999710': ('DiGennaro C, Vahdatzad V, Jalali MS, et al. Assessing Bias and Limitations of Clinical Validation Studies of Molecular Diagnostic Tests for Indeterminate Thyroid Nodules: Systematic Review and Meta-Analysis. Thyroid 2022;32(10):1144-1157.', 'Assessing Bias and Limitations of Clinical Validation Studies of Molecular Diagnostic Tests for Indeterminate Thyroid Nodules: Systematic Review and Meta-Analysis', 'DiGennaro', '2022', '10.1089/thy.2022.0269'),
    '42118459': ('Nguyen TP, Bychkov A, Jung CK, et al. Impact of Molecular Testing on Surgical Decision-Making in Indeterminate Thyroid Nodules: A Global Meta-Analysis Across Test Generations. Endocr Pathol 2026;37(1).', 'Impact of Molecular Testing on Surgical Decision-Making in Indeterminate Thyroid Nodules: A Global Meta-Analysis Across Test Generations', 'Nguyen', '2026', '10.1007/s12022-026-09917-z'),
    '39283819': ('Song Z, Wu C, Kasmirski J, et al. Incidental Thyroid Nodules on Computed Tomography: A Systematic Review and Meta-Analysis Examining Prevalence, Follow-Up, and Risk of Malignancy. Thyroid 2024;34(11):1389-1400.', 'Incidental Thyroid Nodules on Computed Tomography: A Systematic Review and Meta-Analysis Examining Prevalence, Follow-Up, and Risk of Malignancy', 'Song', '2024', '10.1089/thy.2024.0313'),
    '34744999': ('de Leijer JF, Metman MJH, van der Hoorn A, et al. Focal Thyroid Incidentalomas on 18F-FDG PET/CT: A Systematic Review and Meta-Analysis on Prevalence, Risk of Malignancy and Inconclusive Fine Needle Aspiration. Front Endocrinol (Lausanne) 2021;12:723394.', 'Focal Thyroid Incidentalomas on 18F-FDG PET/CT: A Systematic Review and Meta-Analysis on Prevalence, Risk of Malignancy and Inconclusive Fine Needle Aspiration', 'de Leijer', '2021', '10.3389/fendo.2021.723394'),
    '37358008': ('Durante C, Hegedüs L, Czarniecka A, et al. 2023 European Thyroid Association Clinical Practice Guidelines for thyroid nodule management. Eur Thyroid J 2023;12(5).', '2023 European Thyroid Association Clinical Practice Guidelines for thyroid nodule management', 'Durante', '2023', '10.1530/ETJ-23-0067'),
    '29167761': ('Russ G, Bonnema SJ, Erdogan MF, et al. European Thyroid Association Guidelines for Ultrasound Malignancy Risk Stratification of Thyroid Nodules in Adults: The EU-TIRADS. Eur Thyroid J 2017;6(5):225-237.', 'European Thyroid Association Guidelines for Ultrasound Malignancy Risk Stratification of Thyroid Nodules in Adults: The EU-TIRADS', 'Russ', '2017', '10.1159/000478927'),
    '28372962': ('Tessler FN, Middleton WD, Grant EG, et al. ACR Thyroid Imaging, Reporting and Data System (TI-RADS): White Paper of the ACR TI-RADS Committee. J Am Coll Radiol 2017;14(5):587-595.', 'ACR Thyroid Imaging, Reporting and Data System (TI-RADS): White Paper of the ACR TI-RADS Committee', 'Tessler', '2017', '10.1016/j.jacr.2017.01.046'),
    '37427847': ('Ali SZ, Baloch ZW, Cochand-Priollet B, et al. The 2023 Bethesda System for Reporting Thyroid Cytopathology. Thyroid 2023;33(9):1039-1044.', 'The 2023 Bethesda System for Reporting Thyroid Cytopathology', 'Ali', '2023', '10.1089/thy.2023.0141'),
    '41784119': ('Moorthy R, Balasubramanian SP, Farnell K, et al. Evaluation and Management of Thyroid Nodules: A Joint Consensus Statement From the British Thyroid Association (BTA), British Association of Endocrine and Thyroid Surgeons (BAETS) and Collaborating Bodies. Clin Endocrinol (Oxf) 2026;104(6):682-692.', 'Evaluation and Management of Thyroid Nodules: A Joint Consensus Statement From the British Thyroid Association (BTA), British Association of Endocrine and Thyroid Surgeons (BAETS) and Collaborating Bodies', 'Moorthy', '2026', '10.1111/cen.70116'),
    '26462967': ('Haugen BR, Alexander EK, Bible KC, et al. 2015 American Thyroid Association Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer: The American Thyroid Association Guidelines Task Force on Thyroid Nodules and Differentiated Thyroid Cancer. Thyroid 2016;26(1):1-133.', '2015 American Thyroid Association Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer: The American Thyroid Association Guidelines Task Force on Thyroid Nodules and Differentiated Thyroid Cancer', 'Haugen', '2016', '10.1089/thy.2015.0020'),
    '41330556': ('Cantisani V, Radzina M, Dietrich CF, et al. EFSUMB Guidelines on Multiparametric Ultrasound Thyroid Nodule Evaluation: PART I. Ultraschall Med 2026;47(3):253-262.', 'EFSUMB Guidelines on Multiparametric Ultrasound Thyroid Nodule Evaluation: PART I', 'Cantisani', '2026', '10.1055/a-2761-1191'),
    '32903999': ('Papini E, Monpeyssen H, Frasoldati A, et al. 2020 European Thyroid Association Clinical Practice Guideline for the Use of Image-Guided Ablation in Benign Thyroid Nodules. Eur Thyroid J 2020;9(4):172-185.', '2020 European Thyroid Association Clinical Practice Guideline for the Use of Image-Guided Ablation in Benign Thyroid Nodules', 'Papini', '2020', '10.1159/000508484'),
    '41661947': ('Cao SL, Wang SR, Kim JH, et al. International expert consensus on thermal ablation for benign thyroid nodules (2025 Edition). Int J Surg 2026.', 'International expert consensus on thermal ablation for benign thyroid nodules (2025 Edition)', 'Cao', '2026', '10.1097/JS9.0000000000004824'),
    '28463585': ('Tuttle RM, Haugen B, Perrier ND. Updated American Joint Committee on Cancer/Tumor-Node-Metastasis Staging System for Differentiated and Anaplastic Thyroid Cancer (Eighth Edition): What Changed and Why? Thyroid 2017;27(6):751-756.', 'Updated American Joint Committee on Cancer/Tumor-Node-Metastasis Staging System for Differentiated and Anaplastic Thyroid Cancer (Eighth Edition): What Changed and Why?', 'Tuttle', '2017', '10.1089/thy.2017.0102'),
    '29092098': ('Perrier ND, Brierley JD, Tuttle RM. Differentiated and anaplastic thyroid carcinoma: Major changes in the American Joint Committee on Cancer eighth edition cancer staging manual. CA Cancer J Clin 2018;68(1):55-63.', 'Differentiated and anaplastic thyroid carcinoma: Major changes in the American Joint Committee on Cancer eighth edition cancer staging manual', 'Perrier', '2018', '10.3322/caac.21439'),
    '30141373': ('Tam S, Boonsripitayanon M, Amit M, et al. Survival in Differentiated Thyroid Cancer: Comparing the AJCC Cancer Staging Seventh and Eighth Editions. Thyroid 2018;28(10):1301-1310.', 'Survival in Differentiated Thyroid Cancer: Comparing the AJCC Cancer Staging Seventh and Eighth Editions', 'Tam', '2018', '10.1089/thy.2017.0572'),
    '42994809': ('Shi X, Liu Q, Scholfield D, et al. Global Proposal for the TNM Staging System for Poorly Differentiated Thyroid Cancer. JAMA Oncol 2026.', 'Global Proposal for the TNM Staging System for Poorly Differentiated Thyroid Cancer', 'Shi', '2026', '10.1001/jamaoncol.2026.4705'),
    '35288841': ('Baloch ZW, Asa SL, Barletta JA, et al. Overview of the 2022 WHO Classification of Thyroid Neoplasms. Endocr Pathol 2022;33(1):27-63.', 'Overview of the 2022 WHO Classification of Thyroid Neoplasms', 'Baloch', '2022', '10.1007/s12022-022-09707-3'),
    '36193717': ('Jung CK, Bychkov A, Kakudo K. Update from the 2022 World Health Organization Classification of Thyroid Tumors: A Standardized Diagnostic Approach. Endocrinol Metab (Seoul) 2022;37(5):703-718.', 'Update from the 2022 World Health Organization Classification of Thyroid Tumors: A Standardized Diagnostic Approach', 'Jung', '2022', '10.3803/EnM.2022.1553'),
    '36445235': ('Juhlin CC, Mete O, Baloch ZW. The 2022 WHO classification of thyroid tumors: novel concepts in nomenclature and grading. Endocr Relat Cancer 2023;30(2).', 'The 2022 WHO classification of thyroid tumors: novel concepts in nomenclature and grading', 'Juhlin', '2023', '10.1530/ERC-22-0293'),
    '38115626': ('Poma AM, Macerola E, Ghossein RA, et al. Prevalence of Differentiated High-Grade Thyroid Carcinoma Among Well-Differentiated Tumors: A Systematic Review and Meta-Analysis. Thyroid 2024;34(3):314-323.', 'Prevalence of Differentiated High-Grade Thyroid Carcinoma Among Well-Differentiated Tumors: A Systematic Review and Meta-Analysis', 'Poma', '2024', '10.1089/thy.2023.0350'),
    '39166490': ('Stegenga MT, Oudijk L, van Velsen EFS, et al. Impact of Reclassification of Oncocytic and Follicular Thyroid Carcinoma by the 2022 WHO Classification. J Clin Endocrinol Metab 2025;110(5):e1343-e1350.', 'Impact of Reclassification of Oncocytic and Follicular Thyroid Carcinoma by the 2022 WHO Classification', 'Stegenga', '2025', '10.1210/clinem/dgae581'),
    '40844370': ('Ringel MD, Sosa JA, Baloch Z, et al. 2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer. Thyroid 2025;35(8):841-985.', '2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer', 'Ringel', '2025', '10.1177/10507256251363120'),
    '34981741': ('Pacini F, Fuhrer D, Elisei R, et al. 2022 ETA Consensus Statement: What are the indications for post-surgical radioiodine therapy in differentiated thyroid cancer? Eur Thyroid J 2022;11(1).', '2022 ETA Consensus Statement: What are the indications for post-surgical radioiodine therapy in differentiated thyroid cancer?', 'Pacini', '2022', '10.1530/ETJ-21-0046'),
    '35649660': ('Avram AM, Giovanella L, Greenspan B, et al. SNMMI Procedure Standard/EANM Practice Guideline for Nuclear Medicine Evaluation and Therapy of Differentiated Thyroid Cancer: Abbreviated Version. J Nucl Med 2022;63(6):15N-35N.', 'SNMMI Procedure Standard/EANM Practice Guideline for Nuclear Medicine Evaluation and Therapy of Differentiated Thyroid Cancer: Abbreviated Version', 'Avram', '2022', None),
    '31549998': ('Filetti S, Durante C, Hartl D, et al. Thyroid cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up†. Ann Oncol 2019;30(12):1856-1883.', 'Thyroid cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up†', 'Filetti', '2019', '10.1093/annonc/mdz400'),
    '30900516': ('Tuttle RM, Ahuja S, Avram AM, et al. Controversies, Consensus, and Collaboration in the Use of 131I Therapy in Differentiated Thyroid Cancer: A Joint Statement from the American Thyroid Association, the European Association of Nuclear Medicine, the Society of Nuclear Medicine and Molecular Imaging, and the European Thyroid Association. Thyroid 2019;29(4):461-470.', 'Controversies, Consensus, and Collaboration in the Use of 131I Therapy in Differentiated Thyroid Cancer: A Joint Statement from the American Thyroid Association, the European Association of Nuclear Medicine, the Society of Nuclear Medicine and Molecular Imaging, and the European Thyroid Association', 'Tuttle', '2019', '10.1089/thy.2018.0597'),
    '41197301': ('Newbold K, Armstrong N, Beasley M, et al. Iodine or Not for Low-risk Differentiated Thyroid Cancer: How Should We Implement the Findings into UK Practice? An Expert Consensus Opinion. Clin Oncol (R Coll Radiol) 2025;48:103954.', 'Iodine or Not for Low-risk Differentiated Thyroid Cancer: How Should We Implement the Findings into UK Practice? An Expert Consensus Opinion', 'Newbold', '2025', '10.1016/j.clon.2025.103954'),
    '35491008': ('Filetti S, Durante C, Hartl DM, et al. ESMO Clinical Practice Guideline update on the use of systemic therapy in advanced thyroid cancer. Ann Oncol 2022;33(7):674-684.', 'ESMO Clinical Practice Guideline update on the use of systemic therapy in advanced thyroid cancer', 'Filetti', '2022', '10.1016/j.annonc.2022.04.009'),
    '41921121': ('Saba NF, Ismaila N, Adkins D, et al. Systemic Treatment of Thyroid Cancer: ASCO Guideline. J Clin Oncol 2026;44(14):1349-1372.', 'Systemic Treatment of Thyroid Cancer: ASCO Guideline', 'Saba', '2026', '10.1200/JCO-26-00235'),
    '39881975': ('Oh SW, Park S, Chong A, et al. Radioactive Iodine Therapy in Differentiated Thyroid Cancer: Summary of the Korean Thyroid Association Guidelines 2024 from Nuclear Medicine Perspective, Part-II. Nucl Med Mol Imaging 2025;59(1):8-26.', 'Radioactive Iodine Therapy in Differentiated Thyroid Cancer: Summary of the Korean Thyroid Association Guidelines 2024 from Nuclear Medicine Perspective, Part-II', 'Oh', '2025', '10.1007/s13139-024-00886-x'),
    '25900731': ('Francis GL, Waguespack SG, Bauer AJ, et al. Management Guidelines for Children with Thyroid Nodules and Differentiated Thyroid Cancer. Thyroid 2015;25(7):716-59.', 'Management Guidelines for Children with Thyroid Nodules and Differentiated Thyroid Cancer', 'Francis', '2015', '10.1089/thy.2014.0460'),
    '36228315': ('Lebbink CA, Links TP, Czarniecka A, et al. 2022 European Thyroid Association Guidelines for the management of pediatric thyroid nodules and differentiated thyroid carcinoma. Eur Thyroid J 2022;11(6).', '2022 European Thyroid Association Guidelines for the management of pediatric thyroid nodules and differentiated thyroid carcinoma', 'Lebbink', '2022', '10.1530/ETJ-22-0146'),
    '42489130': ('Clement SC, Kroondijk TB, Bocca G, et al. Updated Dutch 2026 pediatric differentiated thyroid carcinoma guideline: aligning with Europe. Eur J Endocrinol 2026;195(2):R49-R55.', 'Updated Dutch 2026 pediatric differentiated thyroid carcinoma guideline: aligning with Europe', 'Clement', '2026', '10.1093/ejendo/lvag124'),
    '31768334': ('Fugazzola L, Elisei R, Fuhrer D, et al. 2019 European Thyroid Association Guidelines for the Treatment and Follow-Up of Advanced Radioiodine-Refractory Thyroid Cancer. Eur Thyroid J 2019;8(5):227-245.', '2019 European Thyroid Association Guidelines for the Treatment and Follow-Up of Advanced Radioiodine-Refractory Thyroid Cancer', 'Fugazzola', '2019', '10.1159/000502229'),
    '40128355': ('Lin YS, Wang RF, Huang R, et al. Chinese management guidelines for radioactive iodine-refractory differentiated thyroid cancer (2025 edition). Eur J Nucl Med Mol Imaging 2025;52(10):3859-3876.', 'Chinese management guidelines for radioactive iodine-refractory differentiated thyroid cancer (2025 edition)', 'Lin', '2025', '10.1007/s00259-025-07222-1'),
    '32269182': ('Ito Y, Onoda N, Okamoto T. The revised clinical practice guidelines on the management of thyroid tumors by the Japan Associations of Endocrine Surgeons: Core questions and recommendations for treatments of thyroid cancer. Endocr J 2020;67(7):669-717.', 'The revised clinical practice guidelines on the management of thyroid tumors by the Japan Associations of Endocrine Surgeons: Core questions and recommendations for treatments of thyroid cancer', 'Ito', '2020', '10.1507/endocrj.EJ20-0025'),
    '42949009': ('Jarząb B, Handkiewicz-Junak D, Dedecjus M, et al. Diagnosis and management of thyroid cancer in adult patients. Recommendations of Polish Scientific Societies and the National Oncology Strategy, 2026 update. Endokrynol Pol 2026;77(5):401-472.', 'Diagnosis and management of thyroid cancer in adult patients. Recommendations of Polish Scientific Societies and the National Oncology Strategy, 2026 update', 'Jarząb', '2026', '10.5603/ep.114300'),
    '40639400': ('Haddad RI, Bischoff L, Applewhite M, et al. NCCN Guidelines® Insights: Thyroid Carcinoma, Version 1.2025. J Natl Compr Canc Netw 2025;23(7).', 'NCCN Guidelines® Insights: Thyroid Carcinoma, Version 1.2025', 'Haddad', '2025', '10.6004/jnccn.2025.0033'),
    '7977430': ('Mazzaferri EL, Jhiang SM. Long-term impact of initial surgical and medical therapy on papillary and follicular thyroid cancer. Am J Med 1994;97(5):418-28.', 'Long-term impact of initial surgical and medical therapy on papillary and follicular thyroid cancer', 'Mazzaferri', '1994', '10.1016/0002-9343(94)90321-2'),
    '9133698': ('Mazzaferri EL. Thyroid remnant 131I ablation for papillary and follicular thyroid carcinoma. Thyroid 1997;7(2):265-71.', 'Thyroid remnant 131I ablation for papillary and follicular thyroid carcinoma', 'Mazzaferri', '1997', '10.1089/thy.1997.7.265'),
    '1455318': ('Pasieka JL, Zedenius J, Auer G, et al. Addition of nuclear DNA content to the AMES risk-group classification for papillary thyroid cancer. Surgery 1992;112(6):1154-9; discussion 1159-60.', 'Addition of nuclear DNA content to the AMES risk-group classification for papillary thyroid cancer', 'Pasieka', '1992', None),
}


def cite(p):
    """Full citation with DOI and PubMed links."""
    c, t, f, y, d = _R[p]
    return c + sp(PL(t, f, y, pmid=p, doi=d))


def gr(label, p):
    """A supporting paper inside a guideline box."""
    c, t, f, y, d = _R[p]
    return GR(label, t, f, y, pmid=p, doi=d)


def pmu(p, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{p}/")


PF = "Thyroid/Papillary_and_follicular"
WU = "Thyroid/Workup"
ST = "Thyroid/Staging"
GL = "Thyroid/Guidelines"

# ============================================================== radioiodine or not after thyroidectomy

ESTIMABL2 = E("ESTIMABL2 (France; NCT01837745)", "no radioiodine vs radioiodine 1.1 GBq (30 mCi) after rhTSH, after total thyroidectomy for low-risk cancer", [
    "Randomised phase III, non-inferiority; 776 patients enrolled; pT1a multifocal or pT1b, N0 or Nx, no suspicious finding on postoperative neck ultrasound. Primary endpoint: absence of functional, structural and biological events at 3 years (margin 5 percentage points).",
    "3-year report: " + cite("35263518"),
    "5-year report: " + cite("39586309"),
    ("Outcomes (no radioiodine vs radioiodine):", [
        "Without an event at 3 years (730 evaluable): 95.6% (95% CI 93.0-97.5) vs 95.9% (93.3-97.7); difference -0.3 percentage points (90% CI -2.7 to 2.2): non-inferior.",
        "Without an event at 5 years (698 evaluable): 93.2% vs 94.8%; difference -1.6% (90% CI -4.5 to 1.4): non-inferior.",
        "Events at 5 years: 11 structural or functional, 31 biological.",
        "Events were more frequent with a postoperative thyroglobulin above 1 ng/mL on thyroid hormone; molecular alterations did not differ between patients with and without events.",
    ]),
    "Toxicity: no treatment-related adverse events reported (3-year report).",
    "Conclusion: follow-up without radioiodine is non-inferior; no loss of opportunity at 5 years.",
], read=[pmu("35263518", "PubMed, 3 years"), pmu("39586309", "PubMed, 5 years")], tags=[ABS])

ION = E("IoN (UK; NCT01398085)", "no ablation vs ablation with 1.1 GBq after total thyroidectomy, low-risk cancer including pT2, pT3/pT3a and N1a", [
    "Randomised phase III, non-inferiority; 33 centres, 504 patients June 2012 - March 2020 (251 no ablation, 253 ablation). R0 resection, pT1-pT2, pT3 (TNM7) or pT3a (TNM8), N0, Nx or N1a. Primary endpoint: 5-year recurrence-free survival (margin 5 percentage points).",
    cite("40543520"),
    ("Outcomes (no ablation vs ablation), median follow-up 6.8 vs 6.6 years:", [
        "5-year recurrence-free rate 97.9% (95% CI 96.1-99.7) vs 96.3% (93.9-98.7), intention to treat; 97.9% vs 96.9% per protocol.",
        "Absolute risk difference 0.5 percentage points (95% CI -2.2 to 3.2), p for non-inferiority 0.033.",
        "17 recurrences: 8 vs 9.",
        "Recurrence by stage, both arms together: pT3/pT3a 4 of 46 (9%) vs pT1-2 13 of 458 (3%); N1a 6 of 47 (13%) vs N0/Nx 11 of 457 (2%); the rates were similar in patients who had no ablation.",
    ]),
    "Adverse events were similar: fatigue 25% vs 28%, lethargy 14% vs 14%, dry mouth 10% vs 9%; no treatment-related death.",
    "Conclusion: ablation can be avoided in pT1-pT2, N0 or Nx tumours with no adverse features. Follow-up continues.",
], read=[pmu("40543520")], tags=[ABS])

POOL_OMIT = E("Pooled analysis of ESTIMABL2 and IoN (Yang 2025)", "radioiodine vs none, low-risk disease", [
    "Meta-analysis of the two phase III trials, 1280 patients.",
    cite("41229489"),
    "Outcomes (radioiodine vs none): recurrence RR 0.78 (95% CI 0.36-1.70), p=0.53; recurrence-free survival HR 0.96 (0.80-1.15), p=0.68; second primary cancers RR 1.26 (0.58-2.73), p=0.55; adverse events RR 0.97 (0.79-1.20).",
    "Conclusion: no significant benefit of radioiodine in low-risk disease after thyroidectomy.",
], read=[pmu("41229489")], tags=[META, ABS])

OBS_OMIT = E("Earlier meta-analyses of observational studies", "radioiodine vs none; no randomised data at the time", [
    "All well-differentiated cancers: 13 adjusted and 18 unadjusted cohorts; unadjusted 10-year locoregional recurrence RR 0.31 (95% CI 0.2-0.49), distant metastases absolute reduction 3% (1-4%); effect on cancer mortality inconsistent; benefit in low-risk patients unclear. " + cite("15292285"),
    "Papillary microcarcinoma, 19 studies: any recurrence at 10 years RR 0.96 (0.63-1.48), p=0.87; cancer mortality RR 0.76 (0.22-2.63), p=0.66. " + cite("26578322"),
    "Papillary microcarcinoma, 22 studies, 8724 patients: locoregional recurrence 1.92% vs 7.36%, RR 0.45 (0.18-1.11), p=0.08; distant metastases RR 0.64 (0.28-1.48). None is statistically significant, although the abstract's conclusion speaks of improved outcomes. " + cite("31095043"),
    "Low- and intermediate-risk microcarcinoma, 8 studies, 2847 patients: recurrence RR 0.56 (0.19-1.70), p=0.31 overall; RR 0.23 (0.11-0.49) in the intermediate-risk subgroup. " + cite("36110571"),
], read=[pmu("15292285", "Sawka 2004"), pmu("26578322", "Hu 2016"), pmu("31095043", "Yang 2019"), pmu("36110571", "Zhao 2022")], tags=[META, ABS])

SA_LOW = E("Argentine multicentre study (Ilera)", "thyroidectomy alone vs thyroidectomy with 1.11 GBq, low-risk cancer", [
    "Prospective, not randomised; 174 patients (87 in each group), final status in 139 at a median 60 months.",
    cite("36988853"),
    "Outcomes: no evidence of disease 90% without and 82.8% with ablation (p=0.29 across response groups); no structural disease in either group at the end of follow-up.",
], read=[pmu("36988853")], tags=["Prospective, non-randomised", ABS])

# ------------------------------------------------ intermediate and high risk

INTERMED = E("INTERMEDIATE-01 (France; NCT04290663)", "systematic radioiodine 3.7 GBq after rhTSH vs radioiodine only if indicated by postoperative thyroglobulin and diagnostic scan, intermediate-risk cancer", [
    "Randomised phase III, 368 patients planned, started March 2020; estimated completion February 2033.",
    "Status: recruiting (registry copy updated June 2026). No results. It is the only randomised trial of omission in intermediate-risk disease found in this search.",
], read=[("Institut Curie trial page", "https://institut-curie.org/clinical-trial/intermediate-01"),
         ("CenterWatch copy of the registry entry", "https://www.centerwatch.com/clinical-trials/listings/NCT04290663/systematic-radioiodine-administration-versus-decision-of-radioiodine-treatment-guided-by-a-post-operative-work-up")],
   tags=["No results yet"])

ASTRA = E("ASTRA (international; NCT01843062)", "selumetinib vs placebo added to adjuvant radioiodine 3.7 GBq, high risk of primary treatment failure", [
    "Randomised (2:1) double-blind phase III, 233 patients (155 vs 78): tumour above 4 cm, T4, or N1 with a node of 1 cm or more or at least 5 nodes. Selumetinib 75 mg twice daily for about 5 weeks, rhTSH-stimulated radioiodine 3.7 GBq (100 mCi) on day 29-31.",
    cite("35192411"),
    "Outcomes: complete remission at 18 months 40% vs 38%, OR 1.07 (95% CI 0.61-1.87), p=0.82.",
    "Toxicity: treatment-related grade 3 or higher 16% vs none.",
    "Conclusion: selumetinib did not improve complete remission; the placebo arm shows what adjuvant 3.7 GBq achieves in this group. Redifferentiation in refractory disease is covered in another box.",
], read=[pmu("35192411")], tags=[ABS])

OBS_INT = E("Intermediate-risk papillary cancer, largest comparative cohorts", "radioiodine vs none after total thyroidectomy; all retrospective", [
    "NCDB 1998-2006, 21,870 patients: death adjusted HR 0.71 (95% CI 0.62-0.82), p&lt;0.001; under 45 years HR 0.64 (0.45-0.92). " + cite("25642591"),
    "SEER, 23,107 patients: disease-specific survival adjusted HR 0.65, p=0.017; the effect was limited to men, age 45 or more and tumours above 20 mm. " + cite("32542018"),
    "SEER 2004-2013, pN1, 15,953 patients: overall survival HR 0.54, p&lt;0.001; age 55 or more HR 0.33, younger patients HR 1.06 (p=0.72). " + cite("30527231"),
    "Samsung Medical Center, 8297 patients, 90.2% treated: locoregional recurrence adjusted HR 0.852, p=0.413; no benefit in subgroups with adverse features, nor with more than 100 mCi. " + cite("26917553"),
    "Chengdu, thyroglobulin 1 ng/mL or less (unstimulated) or 10 or less (stimulated), 1487 patients, propensity matched 1:4: structural recurrence 5 of 138 without vs 5 of 552 with radioiodine, p=0.046. " + cite("36715264"),
    "The registries show better survival and the large single-centre series no difference in recurrence; selection for treatment cannot be excluded in any of them.",
], read=[pmu("25642591", "Ruel 2015"), pmu("32542018", "Wang 2020"), pmu("30527231", "Sun 2018"), pmu("26917553", "Kim 2016"), pmu("36715264", "Tian 2023")], tags=[RETRO, ABS])

WEIS = E("SEER relative survival by histology and risk (Weis 2025, 2026)", "radioiodine vs none, papillary and follicular cancer", [
    "101,087 patients 2000-2020: 10-year relative survival 1.3-2.0% higher with radioiodine in classical papillary cancer with larger tumours or involved nodes (p=0.045); minimally invasive follicular cancer +2.0% (p=0.055); up to 30.9% higher in high-risk disease. " + cite("40081954"),
    "18,645 patients who met the ESTIMABL2 criteria: no difference in node-negative papillary cancer; follicular cancer +0.3% at 5 years (p=0.029) and +2.3% at 10 years (p=0.055); node-positive pT1b papillary cancer +2.6% at 10 years (p=0.023). " + cite("42071107"),
    "Registry comparisons without randomisation.",
], read=[pmu("40081954", "2025 abstract"), pmu("42071107", "2026 abstract")], tags=[REG, ABS])

SUBTYPE_MA = E("Special groups: meta-analyses of retrospective studies", "tall cell subtype, children, after reoperation", [
    "Tall cell papillary cancer, 7 studies, 9611 patients: overall survival HR 0.60 (95% CI 0.42-0.85) with radioiodine; 0.74 (0.46-1.19) once overlapping data were removed; low certainty. " + cite("39541671"),
    "Patients under 22 years, 34 studies, 2913 patients: recurrence RR 0.47 (0.27-0.82), p=0.007 with radioiodine; persistent disease was more frequent in treated patients (31.5% vs 4.5%). " + cite("39154543"),
    "After reoperation for persistent or recurrent disease, 6 studies, 437 patients: no association of adjuvant radioiodine with progression-free or overall survival, or with response. " + cite("36635455"),
], read=[pmu("39541671", "Tall cell"), pmu("39154543", "Paediatric"), pmu("36635455", "Reoperation")], tags=[META, ABS])

# ============================================================== activity

HILO = E("HiLo (UK; NCT00415233)", "1.1 vs 3.7 GBq, and rhTSH vs thyroid hormone withdrawal (2x2)", [
    "Randomised non-inferiority trial, 29 centres, 438 patients 2007-2010; T1-T3, nodes allowed, no distant metastases. Primary endpoint: ablation success at 6-9 months.",
    "First report: " + cite("22551128"),
    "Long-term report: " + cite("30501974"),
    ("Outcomes:", [
        "Ablation success 1.1 vs 3.7 GBq: 85.0% vs 88.9%; rhTSH vs withdrawal: 87.1% vs 86.7%; all within the 10-point margin.",
        "Recurrence at a median 6.5 years, 1.1 vs 3.7 GBq: 11 vs 10 patients; 5 years 2.1% vs 2.7%; 7 years 5.9% vs 7.3%; HR 1.10 (95% CI 0.47-2.59), p=0.83. No material difference for T3 or N1.",
        "Recurrence, rhTSH vs withdrawal: 7 years 8.3% vs 5.0%; HR 1.62 (0.67-3.91), p=0.28.",
    ]),
    "Toxicity, 1.1 vs 3.7 GBq: adverse events 21% vs 33%, p=0.007; hospital stay of 3 days or more 13.0% vs 36.3%.",
    "Conclusion: 1.1 GBq with rhTSH is as effective as 3.7 GBq with fewer adverse events.",
], read=[pmu("22551128", "PubMed, 2012"), pmu("30501974", "PubMed, 2019")], tags=[ABS])

ESTIMABL1 = E("ESTIMABL1 (France; NCT00435851)", "1.1 vs 3.7 GBq, and rhTSH vs thyroid hormone withdrawal (2x2), low-risk cancer", [
    "Randomised phase III equivalence trial, 24 centres, 752 patients 2007-2010; pT1 (1 cm or less with N1 or Nx, or 1-2 cm any N) or pT2N0. Primary endpoint: complete ablation at about 8 months.",
    "First report: " + cite("22551127"),
    "5-year report: " + cite("29807824"),
    "Quality of life and cost: " + cite("26240230"),
    ("Outcomes:", [
        "Complete ablation 631 of 684 (92%); equivalent between activities and between stimulation methods.",
        "No evidence of disease at a median 5.4 years: 715 of 726 (98%). Of the 11 others, 6 had received 1.1 GBq and 5 had received 3.7 GBq; 4 had structural disease.",
        "Quality of life fell at the time of radioiodine with withdrawal and stayed stable with rhTSH; no difference 3 months later. 1.1 GBq saved EUR 955 per patient.",
    ]),
    "Conclusion: recurrence was not related to the ablation strategy; supports 1.1 GBq after rhTSH in low-risk disease.",
], read=[pmu("22551127", "PubMed, 2012"), pmu("29807824", "PubMed, 2018"), pmu("26240230", "PubMed, quality of life")], tags=[ABS])

HELSINKI = E("Helsinki trial, 13-year follow-up (NCT00115895)", "1.1 vs 3.7 GBq after hormone withdrawal", [
    "Randomised phase III, single centre, 160 patients, stratified by nodal status.",
    "First report: " + cite("18382668"),
    "Long-term report: " + cite("32603613"),
    ("Outcomes (1.1 vs 3.7 GBq):", [
        "Success after one administration 52% vs 56% (p=0.61) in 2008; 56% vs 57% in the update.",
        "Relapse at a median 13 years: 9 of 81 vs 11 of 79 patients (sums of the subgroups in the abstract), p=0.591.",
        "Relapse was more common after failed first ablation: 14% vs 8.9% in the 1.1 GBq arm, 26.5% vs 4.4% in the 3.7 GBq arm.",
    ]),
    "Toxicity: more nausea and taste disturbance and a longer isolation with 3.7 GBq.",
    "Conclusion: 3.7 GBq is not superior to 1.1 GBq.",
], read=[pmu("18382668", "PubMed, 2008"), pmu("32603613", "PubMed, 2020")], tags=[ABS])

INDIA = E("New Delhi trials (Bal)", "activity-finding trials of remnant ablation, 0.55-3.7 GBq", [
    "Second trial, 1995-2002: 509 analysed patients in eight groups from 15 to 50 mCi. Ablation 61.8% below 25 mCi vs 81.6% with 25 mCi or more, p=0.006; no difference between 25 and 50 mCi. " + cite("15070929"),
    "Third trial, 2001-2006: 422 patients, 2:2:1 to 0.93, 1.85 and 3.7 GBq. Ablation 81.5%, 84.9% and 88.5%: equivalent within a 15-point margin. " + cite("22760303"),
    "First trial, 149 patients: ablation 63% with about 30 mCi, 77.8% with 50, 73.7% with 90 and 76.7% with 155 mCi. By dosimetry about 30,000 cGy (300 Gy) to the remnant is the target; higher doses did not ablate more. " + cite("8640708"),
    "Lower success with subtotal surgery, neck uptake above 10% or tumours above 5 cm (1995-2002 trial).",
], read=[pmu("8640708", "PubMed, 1996"), pmu("15070929", "PubMed, 2004"), pmu("22760303", "PubMed, 2012")], tags=[ABS])

FALLAHI = E("Tehran trial (Fallahi): the trial that favoured the higher activity", "1.1 vs 3.7 GBq", [
    "Randomised double-blind trial, 341 patients (171 vs 170); success defined by thyroglobulin below 2 ng/mL, antibodies and absent remnant off levothyroxine.",
    cite("22124360"),
    "Outcomes (1.1 vs 3.7 GBq): success 39.2% vs 64.1% initially and 41.5% vs 68.8% at 12 months; failure RR 1.695 (95% CI 1.34-2.14). Median cumulative activity 4810 vs 3700 MBq because of repeat treatment.",
    "Conclusion: 3.7 GBq ablated more often.",
], read=[pmu("22124360")], tags=[ABS])

ASIA = E("Chinese trials of activity", "low vs high activity, low- and intermediate-risk cancer", [
    "Chengdu 2014-, 1.1 vs 3.7 GBq: ablation 84% vs 80% after hormone withdrawal and 89% vs 90% without (474 patients). " + cite("33470031"),
    "Chengdu long term, 506 patients (251 vs 255), median 4.5 years: excellent response 98.6%; 2 vs 5 patients without it. " + cite("34368999"),
    "Chengdu pilot, 132 patients: adverse reactions 18% vs 39%, p=0.007. " + cite("27757803"),
    "Shanghai, 1.85 vs 3.7 GBq, 278 patients: ablation 82.6% vs 86.2%, p=0.509. " + cite("28401794"),
    "Shanghai long term, 228 patients, 6-10 years: recurrence 9 (8.7%) vs 8 (8.2%). " + cite("39233456"),
    "Beijing, macroscopic extrathyroidal extension with stimulated thyroglobulin 5 ng/mL or less, 102 patients, 1.1 vs 3.7 GBq: ablation 84.3% vs 86.3%, p=0.78; mean follow-up only 6.8 months. " + cite("25793928"),
], read=[pmu("33470031", "Dong, H&amp;N 2021"), pmu("34368999", "Dong, Clin Endocrinol 2021"), pmu("27757803", "Qu 2017"), pmu("28401794", "Ma 2017"), pmu("39233456", "Liu 2024"), pmu("25793928", "Zhang 2015")], tags=[ABS])

OTHERS_ACT = E("Other comparisons of activity", "smaller randomised trials unless stated, one line each", [
    "Gliwice (Poland), 30 vs 60 vs 100 mCi, 309 low-risk patients: second treatment needed in 22%, 13.3% and 11.2%; local relapse 2.4%, 3% and 3%. " + cite("21040579"),
    "Gliwice update, mean 11 years: excellent response 88%, 89% and 90% in low risk; 85% in intermediate risk after 60 or 100 mCi. " + cite("36160333"),
    "Intermediate-risk papillary cancer, retrospective (Canada, 181 patients), 30-90 vs above 90 mCi: weighted HR for recurrence 2.73 (0.74-10.01); persistent or recurrent disease HR 0.97 (0.53-1.76): no gain from the higher activity. " + cite("42272564"),
    "Ankara, 0.8 vs 3.7 GBq, 108 patients: ablation 60% vs 64% (strict) and 81% vs 76% (lax criteria), not significant. " + cite("22205241"),
    "Pakistan, 50 vs 100 mCi, 40 patients: 40% vs 60%. " + cite("16967785"),
    "After lobectomy only, 1.1 vs 3.7 GBq to the remaining lobe, 136 patients: ablation 54% vs 75%, p&lt;0.01. " + cite("23652210"),
    "Remaining lobe, meta-analysis: pooled ablation 69%, better with about 3.7 GBq; structural incomplete response 14 of 695 (2%). " + cite("32332146"),
], read=[pmu("21040579", "Kukulska 2010"), pmu("36160333", "Kukulska 2022"), pmu("42272564", "Jay 2026"), pmu("22205241", "Caglar 2012"), pmu("16967785", "Zaman 2006"), pmu("23652210", "Giovanella 2013"), pmu("32332146", "Piccardo 2020")], tags=[ABS])

MA_ACT = E("Meta-analyses: low vs high activity", "one line each; success ratios below 1 favour the higher activity", [
    "Recurrence, 4 randomised trials, 1501 patients, mean follow-up 4.25-10 years: OR 0.93 (95% CI 0.53-1.63), p=0.79. " + cite("32539683"),
    "Recurrence, 6 randomised and 4 observational studies, 3821 patients: RR 0.88 (0.62-1.27), p=0.50; ablation RR 0.95 (0.87-1.03). " + cite("33792650"),
    "Ablation, 7 trials, 1772 patients, 1.1 vs 3.7 GBq: RR 0.94 (0.85-1.04); with rhTSH 1.00 (0.93-1.07), with withdrawal 0.87 (0.72-1.06); more salivary dysfunction, nausea and neck pain with the high activity. " + cite("23193961"),
    "Ablation, 9 trials, 2569 patients: RR 0.91 (0.79-1.04); adverse effects RR 0.65 (0.55-0.77) with 1.1 GBq. " + cite("23436920"),
    "Ablation, 17 trials, 3737 patients: RR 0.89 (0.81-0.97), p=0.008, favours the high activity. " + cite("26204220"),
    "Ablation, 15 trials, 3046 patients: RR 0.90 (0.83-0.98); 0.96 (0.92-1.00) where all had total thyroidectomy. " + cite("24997645"),
    "Ablation, 14 trials: 5% lower with 30 mCi (95% CI 1-9%); clearest after less than total thyroidectomy, RR 0.80 (0.65-0.99). " + cite("27406262"),
    "Network meta-analysis, 13 trials, 3352 patients: no difference except 100 vs 15 mCi; no difference in recurrence. " + cite("23723055"),
    "rhTSH-aided treatment only, 3 trials, 637 patients: OR 0.85 (0.49-1.47), p=0.56. " + cite("24025918"),
    "Before the large trials (systematic review to 2006): equivocal, 8% lower with 30 mCi (29% lower to 20% greater). " + cite("17032718"),
    "9 trials, 3137 patients: OR 0.73 (0.50-1.07), p=0.10; the abstract nevertheless concludes that the high dose is better. " + cite("33643743"),
    "Summary: the higher activity ablates slightly more often, mainly after incomplete surgery, but recurrence does not differ.",
], read=[pmu("32539683", "Vardarli 2020"), pmu("33792650", "James 2021"), pmu("23193961", "Valachis 2013"), pmu("23436920", "Cheng 2013"), pmu("26204220", "Song 2015"), pmu("24997645", "Du 2015"), pmu("27406262", "Shengguang 2016"), pmu("23723055", "Fang 2013"), pmu("24025918", "Ma 2013"), pmu("17032718", "Hackshaw 2007"), pmu("33643743", "Mirghani 2021")], tags=[META, ABS])

# ============================================================== preparation

RHTSH_RCT = E("rhTSH vs thyroid hormone withdrawal: randomised trials besides HiLo and ESTIMABL1", "one line each", [
    "International trial, 3.7 GBq: no visible uptake or below 0.1% in 100% of both groups; stimulated thyroglobulin below 2 ng/mL in 23 of 24 vs 18 of 21; blood dose one third lower and better quality of life with rhTSH. " + cite("16384850"),
    "Marseille, 74 patients, 3.7 GBq: ablation 91.7% vs 97.1% by thyroglobulin; quality of life preserved with rhTSH. " + cite("18803678"),
    "Seoul, 291 patients, 30 mCi: ablation 91.3% (rhTSH), 91.0% (T4 withdrawal), 91.7% (T4 withdrawal with T3 bridging). " + cite("20151824"),
    "Denmark, double-blind crossover against 10 days without liothyronine, 56 patients: quality of life better in 2 of 4 SF-36 domains, by 7.2% and 6.6%, a smaller effect than in unblinded studies. " + cite("24847453"),
    "China, phase III, mostly intermediate risk, 307 patients, 3.7 GBq (rhTSH product SNA001): success 43.8% vs 47.1%, difference -3.3 points (95% CI -14.8 to 8.3), non-inferior; adverse events 29.9% vs 58.8%, p&lt;0.001. " + cite("39509132"),
], read=[pmu("16384850", "Pacini 2006"), pmu("18803678", "Taieb 2009"), pmu("20151824", "Lee 2010"), pmu("24847453", "Nygaard 2013"), pmu("39509132", "Tan 2024")], tags=[ABS])

RHTSH_MA = E("rhTSH vs withdrawal: Cochrane review and meta-analyses", "remnant ablation", [
    "Cochrane 2010, 4 trials, 223 patients, high risk of bias: no significant difference in ablation; lower exposure of blood and marrow; no usable data for metastatic disease. " + cite("21069705"),
    "7 trials, 1535 patients: ablation RR 0.97 (95% CI 0.94-1.01), p=0.1; better quality of life on the day of ablation, no difference at 3 months. " + cite("24485353"),
    "6 trials, 1660 patients: ablation RR 0.99 (0.96-1.03) with a thyroglobulin cut-off of 1 ng/mL. " + cite("24932083"),
    "7 trials, 1325 patients: ablation OR 0.87 (0.56-1.37); adverse events OR 0.57 (0.44-0.73). " + cite("24844252"),
    "Recurrence beyond 2 years, 6 randomised and 4 retrospective studies, 2833 patients: no significant difference; structural incomplete response slightly more frequent with rhTSH overall but not in the randomised trials. " + cite("39741877"),
    "Salivary dysfunction at 1 year or more, 5 studies, 953 patients: RR with rhTSH 0.65 (0.49-0.86) fixed-effect, 0.62 (0.38-1.02) random-effects. " + cite("36525783"),
], read=[pmu("21069705", "Cochrane 2010"), pmu("24485353", "Tu 2014"), pmu("24932083", "Pak 2014"), pmu("24844252", "Fu 2015"), pmu("39741877", "Yao 2024"), pmu("36525783", "Sunavala-Dossabhoy 2023")], tags=[META, ABS])

LID = E("Low-iodine diet", "systematic reviews and randomised trials", [
    "Mixed-methods review, 56 quantitative studies: ablation success higher with urinary iodine below 50 than with 250 mcg/L or more, OR 2.63 (95% CI 1.18-5.86), very low certainty; stricter vs less strict diet OR 0.67 (0.26-1.73); 1-2 weeks lower iodine status, but an effect on treatment success is not shown. " + cite("35484696"),
    "Randomised, 144 patients, strict vs flexible diet for 2 weeks: 24-hour urinary iodine 43.06 vs 52.89 mcg/day, p=0.147. " + cite("36514927"),
    "Randomised, 46 outpatients, 2 vs 3 weeks: urinary iodine fell by 63.2% vs 60.9%, p=0.955. " + cite("21162685"),
    "No randomised trial of diet vs no diet with ablation or recurrence as endpoint was found.",
], read=[pmu("35484696", "Herbert 2022"), pmu("36514927", "Genc 2023"), pmu("21162685", "Morsch 2011")], tags=[ABS])

DOSIM = E("Individualised activity and dosimetry", "one randomised trial; retrospective comparisons in metastatic disease", [
    "Shanghai, randomised 4:1, 277 patients: activity set by uptake and thyroglobulin (1.1-5.55 GBq, mean 3.26) vs fixed 3.7 GBq: ablation 94.2% vs 70.7%, p&lt;0.0001; fewer intermediate-term effects, mainly dry mouth. " + cite("30560716"),
    "Iodine-avid metastases, 352 patients: fixed 3.7 GBq per course (Gustave Roussy) vs whole-body and blood dosimetry, 2.7-18.6 GBq (Memorial Sloan Kettering): 5-year survival 86.8% vs 78.8%, no difference after adjustment (p=0.16). " + cite("27738010"),
    "Washington, 87 patients with metastases or locally advanced disease: dosimetric activity gave more complete responses, OR 8.2 (95% CI 1.2-53.5), and a trend to less progression, OR 0.29 (0.087-1.02). " + cite("21849530"),
    "No randomised trial of dosimetry in metastatic disease was found.",
], read=[pmu("30560716", "Jin 2019"), pmu("27738010", "Deandreis 2017"), pmu("21849530", "Klubo-Gwiezdzinska 2011")], tags=[ABS])

LITHIUM = E("Lithium with radioiodine", "one small randomised trial and a cohort", [
    "Sao Paulo, randomised, 61 low-risk patients, 30 mCi with or without lithium 900 mg/day for 7 days: negative scan at 1 year 93.1% vs 68.75%, p=0.017. " + cite("22953991"),
    "NIH cohort in metastatic disease, 135 patients prepared by withdrawal, withdrawal with lithium, or rhTSH: no difference in progression-free survival (p=0.47); preparation did not affect survival in multivariable analysis. " + cite("29972703"),
], read=[pmu("22953991", "Yamazaki 2012"), pmu("29972703", "Luo 2018")], tags=[ABS])

TIMING = E("Interval from surgery to radioiodine", "retrospective only", [
    "NCDB, 23,915 low- and intermediate-risk patients, up to 3 vs 3-12 months: overall survival HR 0.98 (95% CI 0.71-1.34). " + cite("27670568"),
    "NCDB, 9706 high-risk patients: propensity-matched HR 1.09 (0.75-1.58), p=0.662. " + cite("27018620"),
    "Porto Alegre, 545 patients, up to 6 vs more than 6 months: disease-free 59.3% vs 65.6% at 1 year, p=0.15. " + cite("27549175"),
    "Two Chinese cohorts found more incomplete responses with an interval of 3 months or more: 18.8% vs 4.3% (235 low- to intermediate-risk patients) and 39.7% vs 14.9% at the first assessment (206 intermediate- to high-risk patients, no difference in structural response). " + cite("29338092") + " " + cite("34858329"),
    "Gliwice, 701 patients: in low-risk disease relapse 0% when given within 9 months of diagnosis vs 5.5% (9-24 months) and 7.1% (later). " + cite("31723361"),
], read=[pmu("27670568", "Suman, low/intermediate"), pmu("27018620", "Suman, high"), pmu("27549175", "Scheffel"), pmu("29338092", "Li"), pmu("34858329", "Yu"), pmu("31723361", "Krajewska")], tags=[RETRO, ABS])

# ============================================================== salivary glands

NAKADA = E("Lemon candy, early vs delayed (Japan, Nakada)", "sucking lemon candy from 1 hour vs from 24 hours after radioiodine", [
    "Prospective comparison of two consecutive cohorts, not randomised; 116 and 139 patients, 105 and 125 analysed; mean activity 3.96 vs 3.87 GBq.",
    cite("15695785"),
    "Outcomes (early vs delayed): sialadenitis 63.8% vs 36.8% (p&lt;0.001), taste loss 39.0% vs 25.6% (p&lt;0.01), dry mouth 23.8% vs 11.2% (p&lt;0.005), permanent xerostomia 14.3% vs 5.6% (p&lt;0.05).",
    "Conclusion: lemon candy should not be given in the first 24 hours.",
    "2026 systematic review of early vs delayed sialagogues (3 observational studies, 818 patients): two studies favoured delay, the latest propensity-matched study favoured early stimulation (4.78% vs 15.22% acute damage); no randomised trial with clinical endpoints. " + cite("42545543"),
], read=[pmu("15695785", "Nakada 2005"), pmu("42545543", "2026 review")], tags=["Prospective, non-randomised", ABS])

SIALO_DOSE = E("Absorbed dose with lemon juice or chewing gum", "small dosimetry studies with conflicting results", [
    "124I PET, 10 patients without stimulation compared with a stimulated control group: dose per activity 28% lower without lemon juice (p=0.01). " + cite("20625723"),
    "123I scans, 9 patients scanned with and without lemon juice over 120 minutes: dose 34.2% lower with lemon juice, no rebound. " + cite("24177041"),
    "Chewing gum: no change in absorbed dose, 0.22 vs 0.24 Gy/GBq in the submandibular glands (124I PET, 10 patients), and no effect on parotid counts or symptoms in a randomised trial of 22 patients. " + cite("26501458") + " " + cite("29696945"),
], read=[pmu("20625723", "Jentzen 2010"), pmu("24177041", "Kulkarni 2014"), pmu("26501458", "Jentzen 2014"), pmu("29696945", "Haghighatafshar 2020")], tags=[ABS])

AMIFOSTINE = E("Amifostine: Cochrane review and the two trials", "before high-activity radioiodine", [
    "Cochrane 2009, 2 trials, 130 patients: no significant difference in xerostomia or in gland uptake at 12 months; 2 patients collapsed during the infusion. " + cite("19821441"),
    "Hamburg, double-blind, 50 patients, 3 or 6 GBq, 500 mg/m2: parotid function -40.2% at 3 months with placebo and unchanged with amifostine; xerostomia 11 of 25 vs 0 of 25. " + cite("9817273"),
    "Korea, 80 patients, 300 mg/m2: no protection (p=0.2461); the activity given determined the damage. " + cite("18341378"),
], read=[pmu("19821441", "Cochrane 2009"), pmu("9817273", "Bohuslavizki 1998"), pmu("18341378", "Kim 2008")], tags=[ABS])

ANTIOX = E("Vitamin E, selenium and other antioxidants", "small randomised trials with scintigraphy as endpoint", [
    "Vitamin E 800 IU/day vs placebo, 36 patients: function kept with vitamin E, falls in several indices with placebo at 6 months. " + cite("23708871"),
    "Vitamin E 100, 200 or 300 mg/day vs control, 82 patients: better uptake or excretion in some glands at 6 months. " + cite("28806348"),
    "Vitamin E vs vitamin C vs scaling with vitamin C, 89 patients, 1 month: some indices better with vitamin E and after scaling, no change with vitamin C alone. " + cite("35950355"),
    "Vitamin E with C vs selenium vs selenium with C, 69 patients, 1 month: improvements in all groups; no untreated control. " + cite("38312062"),
    "Selenium vs placebo, 16 patients: fewer indices fell with selenium at 6 months. " + cite("28315910"),
], read=[pmu("23708871", "Fallahi 2013"), pmu("28806348", "Upadhyaya 2017"), pmu("35950355", "Cheng 2022"), pmu("38312062", "Tong 2024"), pmu("28315910", "Son 2017")], tags=[ABS])

MASSAGE = E("Parotid gland massage", "randomised trials", [
    "Daegu, 100 patients, high activity: abnormal parotid scan at 8 months less frequent with massage, OR 0.37, p=0.0195; smaller rise in amylase (p=0.0052). " + cite("31274608"),
    "Short scan studies: 1 or 2 minutes of massage stops the rise in parotid uptake, 44 patients (123I) and 60 patients (99mTc). " + cite("25121980") + " " + cite("22524471"),
], read=[pmu("31274608", "Son 2019"), pmu("25121980", "Hong 2014"), pmu("22524471", "Kim 2012")], tags=[ABS])

CHOLIN = E("Cholinergic drugs and other measures", "randomised trials", [
    "Pilocarpine 5 mg three times daily for 1 week, 60 patients: no reduction in sialadenitis or xerostomia over 6 months; both arms had gum, fluids and dexamethasone. " + cite("18344428"),
    "Pilocarpine vs placebo, scan study: no effect on parotid activity in the first 48 hours, nor on symptoms at 6 months. " + cite("29517578"),
    "Bethanechol 25 mg twice daily for 1 month vs placebo, 50 patients: less dry mouth at 10 days (p=0.047) and 30 days (p=0.003); no difference in saliva flow. " + cite("34954424"),
    "Inhaled lemon and ginger oil, 71 patients, and basil tea, 44 patients: better scan indices than with distilled water. " + cite("28042578") + " " + cite("37829808"),
    "Probiotics, double-blind, 56 patients: some benefit on dry mouth and taste when started before treatment, none on pain or swelling. " + cite("36765697"),
], read=[pmu("18344428", "Silberstein 2008"), pmu("29517578", "Haghighatafshar 2018"), pmu("34954424", "Campanha 2022"), pmu("28042578", "Nakayama 2016"), pmu("37829808", "Nomura 2023"), pmu("36765697", "Mortazavi 2023")], tags=[ABS])

SALIV_MA = E("Systematic reviews: frequency and prevention", "xerostomia after radioiodine", [
    "Frequency (38 studies, 16 pooled): xerostomia 60% (95% CI 28-85) within 2 months and 17% (10-28) beyond 1 year; more frequent with higher activity. " + cite("42018484"),
    "Prevention, 12 randomised trials, 667 patients: possible benefit of massage, aromatherapy, vitamin E, selenium, amifostine (inconsistent) and bethanechol; none for vitamin C. " + cite("36105397"),
    "MASCC/ISOO review of 51 publications on all non-surgical cancer treatments: evidence insufficient for vitamin E, amifostine and photobiomodulation; a possible effect of bethanechol. " + cite("39792256"),
    "No randomised trial of photobiomodulation after radioiodine was found.",
], read=[pmu("42018484", "Bondet de La Bernardie 2026"), pmu("36105397", "Auttara-Atthakorn 2022"), pmu("39792256", "Mercadante 2025")], tags=["Systematic review", ABS])

# ============================================================== second cancers and fertility

SPM_MA = E("Second cancers after radioiodine: meta-analyses", "radioiodine vs no radioiodine in thyroid cancer", [
    "2009, 2 multicentre studies, 16,502 patients: any second cancer RR 1.19 (95% CI 1.04-1.36), leukaemia RR 2.5 (1.13-5.53). " + cite("19281429"),
    "2018 update: any second cancer adjusted RR 1.16 (0.97-1.39), 6 studies; crude RR 0.98 (0.76-1.27), 10 studies, 65,539 patients; leukaemia increased, myeloma reduced; high heterogeneity. " + cite("30370820"),
    "2025, haematological cancers, 17 studies, 586,260 patients: RR 1.25 (1.13-1.38); leukaemia 1.52 (1.05-2.21); no excess below 3.7 GBq, RR 0.39 (0.22-0.72). " + cite("40552857"),
    "Breast cancer, 6 cohorts, 17,914 patients: RR 0.61 (0.47-0.79), no increase. " + cite("26513055"),
], read=[pmu("19281429", "Sawka 2009"), pmu("30370820", "Yu 2018"), pmu("40552857", "Su 2025"), pmu("26513055", "Zhang 2016")], tags=[META, ABS])

SPM_REG = E("Second cancers: largest registries", "radioiodine vs none", [
    "Korea, 217,777 patients, median 7.7 years: adjusted HR 1.08 (95% CI 1.04-1.13); linear rise with cumulative activity, significant from 3.7 GBq. " + cite("36821433"),
    "Korea, 363,155 patients: HR 1.013 (0.979-1.049) up to 100 mCi, 1.214 (1.167-1.264) at 101-200, 1.422 (1.258-1.607) at 201-300 and 1.693 (1.545-1.854) above 300 mCi. " + cite("37982105"),
    "Taiwan, 16,967 matched pairs: salivary gland cancer HR 2.87 (1.14-7.23), leukaemia HR 2.76 (1.23-6.20). " + cite("42811622"),
    "USA (SEER), 148,215 patients: acute myeloid leukaemia HR 1.79 (1.13-2.82), chronic myeloid leukaemia HR 3.44 (1.87-6.36). " + cite("29252123"),
    "USA, diagnosed before 45, 27,050 five-year survivors, median 15 years: solid cancers RR 1.23 (1.11-1.37), rising to 1.47 (1.24-1.74) after 20 years; breast 1.46 (1.10-1.95) after 20 years; 6% of solid and 14% of haematological cancers attributed to radioiodine. " + cite("35044839"),
    "USA by age, 72,412 patients: solid cancers RR 0.94 (0.76-1.16) at 45-64 and 1.88 (1.59-2.21) at 65 or more. " + cite("40839358"),
    "Israel, diagnosed before 40, 5267 survivors: HR 1.91 (1.52-2.40) after one and 2.73 (2.13-3.50) after two or more treatments, compared with untreated survivors. " + cite("42605188"),
    "Not confirmed in 5374 matched pairs from 4 Korean hospitals: no significant difference overall or above 3.7 GBq. " + cite("35362796"),
], read=[pmu("36821433", "Kim 2023"), pmu("37982105", "Hong 2023"), pmu("42811622", "Lin 2026"), pmu("29252123", "Molenaar 2018"), pmu("35044839", "Pasqual 2022"), pmu("40839358", "An 2025"), pmu("42605188", "Bello 2026"), pmu("35362796", "Kim 2022")], tags=[REG, ABS])

FERTIL = E("Fertility and pregnancy after radioiodine: meta-analyses", "women and men treated for thyroid cancer", [
    "Women, 22 studies: irregular cycles in 12-31% and amenorrhoea in 8-16% in the first year; anti-Mullerian hormone lower at 1 year; menopause at 49.5 vs 51 years; pregnancy rate not reduced. " + cite("33012254"),
    "Pregnancy outcome, 7 studies, 13,811 pregnancies: no effect on miscarriage, premature birth, stillbirth or malformation; fewer abortions when pregnancy followed after more than 1 year, OR 0.60. " + cite("34009542"),
    "Men, 6 studies: raised FSH and lower inhibin B up to 6 months; recovery is likely afterwards, though inhibin B was still lower at 12 months. " + cite("37855387"),
], read=[pmu("33012254", "Piek 2021"), pmu("34009542", "Zhang 2021"), pmu("37855387", "Cai 2023")], tags=[META, ABS])

# ============================================================== follow-up, TSH

SUGITANI = E("Tokyo trial of TSH suppression (Sugitani)", "TSH below 0.01 vs normal TSH after surgery for papillary cancer", [
    "Randomised, open-label, single centre, non-inferiority; 433 patients 1996-2005 (218 vs 215), stratified by AMES risk.",
    "Recurrence: " + cite("20660039"),
    "Bone density: " + cite("22136848"),
    "Outcomes: disease-free survival did not differ; the 95% CI of the HR for recurrence was 0.85-1.27, within the non-inferiority margin of 2.12.",
    "Toxicity: bone density (T-score) fell from the first year in women given suppression (144 vs 127 women), significantly in those aged 50 or more.",
    "Conclusion: disease-free survival without suppression was not inferior; surgery without suppression should be considered in low-risk disease.",
], read=[pmu("20660039", "PubMed, 2010"), pmu("22136848", "PubMed, 2011")], tags=[ABS])

MASTER = E("MASTER (Korea)", "TSH 0.3-1.99 vs 2.0-7.99 mU/L after lobectomy, low- to intermediate-risk papillary cancer", [
    "Randomised, 2986 patients planned; primary endpoint recurrence-free survival, 5 years of follow-up.",
    "Protocol: " + cite("34034365"),
    "Interim quality of life: " + cite("38205091"),
    "Interim (669 patients): total quality-of-life change similar; physical domain better at 3 months with the higher TSH target (p=0.046). Recurrence results are not published.",
], read=[pmu("34034365", "Protocol"), pmu("38205091", "Interim report")], tags=["No results yet", ABS])

TSH_MA = E("TSH suppression: meta-analyses and the largest cohort", "benefit and harm", [
    "Intermediate and high risk, 7 studies, 3591 patients: progression-, disease- or relapse-free survival HR 0.75 (95% CI 0.48-1.17); disease-specific or overall survival (4 studies) HR 0.69 (0.31-1.52); cardiac or skeletal events HR 1.82 (1.30-2.55). " + cite("38717947"),
    "By TSH cut-off, 2 randomised and 7 observational studies, 5320 patients: no significant effect overall; with distant metastases recurrence HR 3.3 (1.53-7.10) when TSH was 0.1 mU/L or more. " + cite("40811629"),
    "Multicentre cohort, 867 intermediate- and high-risk patients: suppression not associated with better progression-free survival at 1.5, 3 or 5 years. " + cite("30707227"),
    "Atrial fibrillation: incidence rate ratio 1.54 (1.44-1.65) vs healthy controls, 6 studies, 187,754 patients. " + cite("33794503"),
    "Bone density: lower at the lumbar spine in postmenopausal women (17 studies); no loss in premenopausal women or men. " + cite("34302730"),
], read=[pmu("38717947", "Gubbi 2024"), pmu("40811629", "Cho 2025"), pmu("30707227", "Klubo-Gwiezdzinska 2019"), pmu("33794503", "Kostopoulos 2021"), pmu("34302730", "Ku 2021")], tags=[META, ABS])

DYNRISK = E("Response to treatment changes the risk estimate (Tuttle 2010)", "dynamic risk stratification after thyroidectomy and radioiodine", [
    "Retrospective validation, 588 patients, Memorial Sloan Kettering, median 7 years.",
    cite("21034228"),
    "Outcomes: persistent structural disease or recurrence in 3%, 21% and 68% of ATA low-, intermediate- and high-risk patients; after an excellent response 2%, 2% and 14%; after an incomplete response 13%, 41% and 79%.",
], read=[pmu("21034228")], tags=[RETRO, ABS])

LOWMORT = E("Mortality in low-risk cancer (SEER 1992-2019, Tran)", "51,854 patients with localised cancer of 4 cm or less", [
    cite("38149602"),
    "Outcomes: 20-year cumulative mortality 0.6% from thyroid cancer, 4.6% from other cancers and 3.9% from cardiovascular disease; all-cause mortality (thyroid cancer excluded) below that of the population, SMR 0.69 (0.67-0.71).",
    "Radioiodine was not associated with any cause of death; few events.",
], read=[pmu("38149602")], tags=[REG, ABS])

DURANTE = E("Gustave Roussy: distant metastases (Durante 2006)", "radioiodine 3.7 GBq per course after withdrawal", [
    "Retrospective, 444 patients treated 1953-1994; 223 lung only, 115 bone only, 82 both, 24 other sites.",
    cite("16684830"),
    "Outcomes: uptake in 295 patients; negative imaging reached in 43% of these, 96% of them after 3.7-22 GBq cumulative. 10-year survival 92% with negative imaging vs 19% without.",
    "Conclusion: treat until uptake disappears or to 22 GBq (600 mCi); other treatment once progression is documented. The original text above gives a maximum of 800-1000 mCi.",
], read=[pmu("16684830")], tags=[RETRO, ABS])


# ============================================================== nodule workup

LIVHITS = E("UCLA trial: Afirma GSC vs ThyroSeq v3 (USA; NCT02681328)", "molecular testing of cytologically indeterminate nodules (Bethesda III-IV)", [
    "Randomised by month, 346 patients 2017-2020; malignancy in 20% of indeterminate nodules.",
    cite("33300952"),
    "Follow-up of nodules left in place: " + cite("36995878"),
    "Outcomes (Afirma vs ThyroSeq): benign call rate 53% vs 61%; specificity 80% vs 85% (p=0.33); positive predictive value 53% vs 63% (p=0.33); surgery avoided in 51% vs 49%.",
    "Follow-up at a median 34 months of 162 nodules managed without surgery: one cancer among 15 later resected, false-negative rate 0.6%.",
], read=[pmu("33300952", "PubMed, 2021"), pmu("36995878", "PubMed, 2023")], tags=[ABS])

DEKOSTER = E("FDG-PET/CT in indeterminate nodules (Netherlands; NCT02208544)", "PET-driven management vs diagnostic surgery, Bethesda III-IV", [
    "Randomised, double-blind, multicentre; 132 patients (91 vs 41).",
    cite("34981165"),
    "Outcomes: unbeneficial management in 42% vs 83%, p&lt;0.001; PET avoided 40% of operations for benign nodules (48% in non-oncocytic, 13% in oncocytic nodules); sensitivity 94.1%, negative predictive value 95.1%; no cancer among patients under surveillance.",
], read=[pmu("34981165")], tags=[ABS])

ELATION = E("ElaTION (UK; ISRCTN18261857)", "elastography-guided vs ultrasound-guided fine-needle aspiration", [
    "Randomised, 18 centres in England, 982 patients.",
    cite("39252469"),
    "Outcomes: non-diagnostic first sample 19% vs 16%, p=0.11; operations 37% vs 40%, p=0.15; time to diagnosis HR 0.94 (95% CI 0.81-1.10).",
    "Conclusion: elastography adds nothing to ultrasound-guided aspiration.",
], read=[pmu("39252469")], tags=[ABS])

NOD_MA = E("Meta-analyses: ultrasound scores and molecular tests", "one line each", [
    "Unnecessary biopsies, 8 studies, 13,092 nodules: ACR TI-RADS 25%, EU-TIRADS 38%, ATA 51%, K-TIRADS 55%. " + cite("33057762"),
    "Four scores, 29 studies, 33,748 nodules, sensitivity / specificity of category 5: ACR 66% / 91%, ATA 74% / 88%, K-TIRADS 55% / 95%, EU-TIRADS 82% / 90%. " + cite("32303153"),
    "Five scores, 12 studies, 18,750 nodules: ACR TI-RADS selected nodules for aspiration best. " + cite("31690937"),
    "EU-TIRADS, 7 studies, 5672 nodules: malignant in 0.5%, 5.9%, 21.4% and 76.1% of classes 2, 3, 4 and 5. " + cite("32544875"),
    "Afirma GSC vs ThyroSeq v3, 26 studies, resected nodules: sensitivity 94% vs 96%, specificity 42% vs 40%, negative predictive value 96% vs 93%. " + cite("41324437"),
    "Validation studies of molecular tests, 49 studies: only 14% had blinded histology review and 8% blinded the decision to operate. " + cite("35999710"),
    "Molecular testing vs conventional management, 132 studies: more surgery without testing, OR 2.258 (95% CI 1.548-3.293). " + cite("42118459"),
], read=[pmu("33057762", "Kim 2021"), pmu("32303153", "Kim 2020"), pmu("31690937", "Castellana 2020"), pmu("32544875", "Castellana, EU-TIRADS"), pmu("41324437", "Dowell 2025"), pmu("35999710", "DiGennaro 2022"), pmu("42118459", "Nguyen 2026")], tags=[META, ABS])

INCID = E("Incidental nodules on CT and PET: meta-analyses", "prevalence and risk of cancer", [
    "CT, 38 studies, 195,959 patients: prevalence 8.3% (neck CT 16.5%, chest CT 6.6%); malignant in 3.9% (25 studies): 11.7% if 1 cm or more, 0.1% if smaller. " + cite("39283819"),
    "Focal uptake on FDG-PET/CT, 50 studies, 640,616 patients: prevalence 2.22%; malignant in 30.8% (95% CI 28.1-33.4), mostly papillary cancer; inconclusive cytology in 20.8%. " + cite("34744999"),
], read=[pmu("39283819", "Song 2024"), pmu("34744999", "de Leijer 2021")], tags=[META, ABS])

ETA_NOD = G("after:Thyroid_nodules", "Nodules: ETA 2023", [
    ("Aspiration by size:", "EU-TIRADS 5 above 10 mm, EU-TIRADS 4 above 15 mm, EU-TIRADS 3 above 20 mm.", "strength 2, very low quality"),
    ("Not aspirated:", "repeat ultrasound every 6-12 months for class 5 below 10 mm (2, moderate), at 1 year for class 4 (2, low), after 3-5 years for class 3 of 10-20 mm (2, very low).", ""),
    ("Indeterminate cytology:", "molecular testing may be considered if available.", "strength 1, moderate"),
    ("Calcitonin:", "no recommendation for or against routine measurement at first evaluation.", ""),
    ("Thermal ablation:", "to be considered for solid benign nodules that cause local symptoms, as an alternative to surgery.", "strength 1, low"),
    ("Surgery:", "recommended for Bethesda V-VI (1, moderate); offered for Bethesda IV (2, low).", ""),
], cite("37358008") + " Strength 1 strong, 2 weak. Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10448590/", "PMC") + ". EU-TIRADS classes and risks of cancer (2: 0%; 3: 2-4%; 4: 6-17%; 5: 26-87%): " + cite("29167761") + " Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5652895/", "PMC") + ".")

ACR_NOD = G("after:Thyroid_nodules", "Nodules: ACR TI-RADS 2017", [
    ("TR1-TR2 (0-2 points):", "no aspiration; malignant in 0.3% and 1.5%.", ""),
    ("TR3 (3 points, 4.8%):", "aspirate at 2.5 cm or more; follow from 1.5 cm at 1, 3 and 5 years.", ""),
    ("TR4 (4-6 points, 9.1%):", "aspirate at 1.5 cm or more; follow from 1.0 cm at 1, 2, 3 and 5 years.", ""),
    ("TR5 (7 points or more, 35%):", "aspirate at 1.0 cm or more; follow from 0.5 cm every year for up to 5 years.", ""),
], cite("28372962") + " Thresholds and risks read at " + a("https://radiopaedia.org/articles/acr-thyroid-imaging-reporting-and-data-system-acr-ti-rads?lang=gb", "Radiopaedia") + "; the white paper itself was read as an abstract.")

BETHESDA = G("after:Thyroid_nodules", "Cytology: Bethesda System 2023 (3rd edition)", [
    ("I Nondiagnostic:", "risk of malignancy 13% (range 5-20); repeat ultrasound-guided aspiration.", ""),
    ("II Benign:", "4% (2-7); clinical and ultrasound follow-up.", ""),
    ("III Atypia of undetermined significance:", "22% (13-30); repeat aspiration, molecular testing, lobectomy or surveillance.", ""),
    ("IV Follicular neoplasm:", "30% (23-34); molecular testing, diagnostic lobectomy.", ""),
    ("V Suspicious for malignancy:", "74% (67-83); molecular testing, lobectomy or near-total thyroidectomy.", ""),
    ("VI Malignant:", "97% (97-100); lobectomy or near-total thyroidectomy.", ""),
    ("What changed:", "one name for each category, two subgroups of atypia, paediatric risks, WHO 2022 terms.", ""),
], cite("37427847") + " Adult risks read in a table based on the 2023 system at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10600596/table/T3", "PMC") + ". The original text above gives 82% for suspicious and 15-20% for follicular lesions.")

UK_NOD = G("after:Thyroid_nodules", "Nodules: NICE NG230 2022 and BTA/BAETS 2026", [
    ("NICE:", "offer greyscale ultrasound with an established grading system (1.2.7) and offer aspiration cytology above its threshold (1.2.9); below it, consider aspiration or active surveillance (1.2.10).", "offer / consider"),
    ("BTA/BAETS 2026, ultrasound:", "every report should state a recognised score (BTA U, ACR TI-RADS or EU-TIRADS), and one system should be used by all operators.", "consensus"),
    ("Aspiration:", "nodules below 1 cm not routinely; U3 of 1-2 cm aspiration or follow-up; U3 above 2 cm and U4-U5 above 1 cm considered for aspiration; U4-U5 of 5-10 mm by local policy.", "consensus"),
    ("U2 without compressive symptoms:", "may be discharged.", "consensus"),
    ("Incidental nodules:", "FDG-avid, invasive or with suspicious nodes: ultrasound at any size; otherwise from 1.0 cm under 35 years and from 1.5 cm at 35 or older.", "consensus"),
], "NICE guideline NG230, December 2022, read at " + a("https://www.nice.org.uk/guidance/ng230/chapter/Recommendations", "nice.org.uk") + ". " + cite("41784119") + " Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13124684/", "PMC") + ".")

WU_NOTE = HTML("after:Guidelines", "<h4>Current guidance (December 2026)</h4><p>The guidelines listed on this page date from 2001 to 2009. The 2015 ATA guideline covered nodules and cancer together (" + cite("26462967") + "). The 2025 ATA guideline covers differentiated cancer only, and no newer ATA nodule guideline was found in PubMed. "
               "Current nodule guidance: ETA 2023, ACR TI-RADS 2017, NICE 2022 and BTA/BAETS 2026, in the boxes above. EFSUMB published guidance on multiparametric ultrasound in 2026: " + cite("41330556") + " Image-guided ablation of benign nodules: ETA 2020, " + cite("32903999") + " and an international consensus, " + cite("41661947") + " Cancer treatment: " + wiki("Thyroid/Guidelines", "Thyroid guidelines page") + ".</p>")

# ============================================================== staging

AJCC8 = HTML("after:AJCC_Staging", "<h4>AJCC 8th edition: the current system (differentiated and anaplastic cancer)</h4>"
    "<p>The text above shows the 7th edition (2009). The 8th edition is still in force: the AJCC list of current systems for 2026 has no Version 9 for thyroid.</p>"
    "<ul><li><b>What changed:</b> age cut-off raised from 45 to 55 years; microscopic extrathyroidal extension no longer counts for T; T3 split into T3a (above 4 cm, confined to the thyroid) and T3b (gross extension into strap muscles only); level VII nodes moved from N1b to N1a; nodal disease no longer leads to stage III or IV; distant metastases at 55 or older are IVB instead of IVC; anaplastic cancer uses the same T categories (previously always T4).</li>"
    "<li><b>Under 55 years:</b> stage I any T, any N, M0; stage II M1.</li>"
    "<li><b>55 years or older:</b> stage I T1-T2 N0/NX; stage II T1-T2 N1, or T3a-T3b any N; stage III T4a (subcutaneous tissue, larynx, trachea, oesophagus, recurrent laryngeal nerve); IVA T4b (prevertebral fascia, encasement of major vessels); IVB M1.</li>"
    "<li><b>Expected 10-year disease-specific survival:</b> 55 or older: I 98-100%, II 85-95%, III 60-70%, IV below 50%; under 55: I 98-100%, II 85-95%.</li>"
    "<li><b>Anaplastic:</b> IVA confined to the thyroid; IVB gross extrathyroidal extension or cervical nodes; IVC distant metastases.</li></ul>"
    '<p class="src">' + cite("28463585") + " Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5467103/", "PMC") + ". " + cite("29092098") + " (abstract). Status in 2026: " + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging systems") + ". Medullary cancer: see " + wiki("Thyroid/Medullary", "Medullary thyroid cancer") + ".</p>")

TAM = E("7th vs 8th edition at MD Anderson (Tam)", "2579 patients operated 2000-2015", [
    cite("30141373"),
    "Stage I rose from 62% to 83% and stage II from 5% to 12%; stage III fell from 20% to 2% and stage IV from 14% to 3%.",
    "10-year disease-specific survival, stages I to IV: 100%, 97.5%, 98.3% and 82.6% (7th) vs 99.8%, 88.3%, 72.4% and 71.9% (8th).",
    "Patients under 55 with metastases (stage II) did worse than older stage II patients.",
], read=[pmu("30141373")], tags=[RETRO, ABS])

PDTC = E("Proposed staging for poorly differentiated cancer (2026)", "international cohort of 1010 patients, validated in 170 SEER patients", [
    cite("42994809"),
    "Level VII nodes become N1c (5-year survival 45.2% vs 73.2% for level VI); C statistic 0.74 vs 0.71 with TNM-8; stage IV rises from 18.5% to 32.4%.",
    "A proposal, not adopted by AJCC.",
], read=[pmu("42994809")], tags=[RETRO, ABS])

WHO22 = HTML("after:Other_Staging_Systems", "<h4>WHO classification 2022 (5th edition): terms that affect treatment</h4>"
    "<ul><li>Three families of follicular-cell tumours: benign, low-risk (NIFTP, tumours of uncertain malignant potential, hyalinising trabecular tumour) and malignant.</li>"
    "<li>High-grade follicular-cell carcinoma now includes poorly differentiated carcinoma and the new differentiated high-grade carcinoma (necrosis or at least 5 mitoses per 2 mm2). Pooled prevalence of the latter 7.2% of well-differentiated tumours (95% CI 4.5-11.3%), 28.7% in cohorts with poor prognosis.</li>"
    "<li>Oncocytic carcinoma (more than 75% oncocytic cells) is an entity of its own; the term Hurthle cell is discouraged. See " + wiki("Thyroid/Hurthle_cell", "Hurthle cell carcinoma") + ".</li>"
    "<li>Papillary microcarcinoma is no longer a subtype: tumours of 1 cm or less are subtyped like larger ones. Invasive encapsulated follicular variant is a separate RAS-like tumour; cribriform-morular carcinoma is no longer papillary; 'subtype' replaces 'variant'.</li>"
    "<li>Squamous cell carcinoma of the thyroid is now a pattern of anaplastic carcinoma.</li>"
    "<li>Follicular and oncocytic carcinoma are minimally invasive, encapsulated angioinvasive or widely invasive; 10-year disease-specific survival in 52 oncocytic cancers was 100%, 92.9% and 56.5%.</li></ul>"
    '<p class="src">' + cite("35288841") + " " + cite("36193717") + " " + cite("36445235") + " " + cite("38115626") + " " + cite("39166490") + " All read as PubMed abstracts.</p>")


ATA25 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC13090833/"
_ATASRC = " Read at: " + a(ATA25, "PMC full text") + "."


def ata_risk(place):
    return G(place, "Risk of recurrence: ATA 2025 categories", [
        ("Low (below 10%):", "T1-T2, up to 4 cm, unifocal, N0 or clinically N0 with pN1a of 5 nodes or fewer, all 2 mm or less; margins negative or only microscopically positive anteriorly.", ""),
        ("Low-intermediate (10-15%):", "T3a; or T1-T2 with unilateral multifocality, microscopic extrathyroidal extension, N1a above 2 mm or more than 5 nodes, or a microscopically positive posterior margin.", ""),
        ("Intermediate-high (16-30%):", "T1-T3a with bilateral multifocality above 1 cm, clinically evident lateral nodes below 3 cm, aggressive histology, vascular invasion, or two or more low-intermediate factors.", ""),
        ("High (above 30%):", "T3a with microscopic extrathyroidal extension, T3b or T4; or any T with poorly differentiated or high-grade histology, gross incomplete resection, clinical nodes of 3 cm or more, extranodal extension or distant metastases.", ""),
        ("Follicular, encapsulated follicular variant and oncocytic cancer:", "low if capsular invasion only; low-intermediate if fewer than 4 vessels are invaded; high if 4 or more vessels are invaded or the tumour is widely invasive. T, node and metastasis criteria are largely the same, but nodal disease is uncommon.", ""),
        ("Use (rec. 28):", "the system is recommended together with AJCC stage, postoperative imaging and thyroglobulin (28A). Molecular profiling after surgery is not routine (28B).", "28A: strong, moderate certainty; 28B: conditional, low certainty"),
        ("What changed from 2015:", "four categories instead of three. No clear node cut-off separates the two middle categories.", ""),
    ], cite("40844370") + _ATASRC + " Categories shortened from Figure 2, which is drawn for papillary cancer in the first four rows.")


# ============================================================== guidelines on radioiodine



def ata_rai(place):
    return G(place, "Radioiodine: ATA 2025 (adults)", [
        ("Low risk:", "routine remnant ablation after total thyroidectomy is not recommended (rec. 32A). If given at all: 1.1-1.85 GBq (30-50 mCi)."
         + refs(gr("ESTIMABL2 2022", "35263518"), gr("ESTIMABL2 5-year", "39586309"), gr("IoN 2025", "40543520")), "strong, high certainty"),
        ("Low-intermediate and intermediate-high risk:", "adjuvant radioiodine may be considered after total thyroidectomy (rec. 32B); 1.1-3.7 GBq (30-100 mCi)."
         + refs(gr("Ruel 2015", "25642591"), gr("Kim SK 2016", "26917553")), "conditional, low certainty"),
        ("High risk:", "adjuvant radioiodine is routinely recommended after total thyroidectomy (rec. 32C); 3.7-5.55 GBq (100-150 mCi).", "strong, moderate certainty"),
        ("Distant metastases at diagnosis:", "radioiodine is routinely recommended after total thyroidectomy (rec. 32D); 3.7-7.4 GBq (100-200 mCi), or consider dosimetry." + refs(gr("Durante 2006", "16684830")), "strong, moderate certainty"),
        ("Oncocytic carcinoma:", "no definite recommendation; if radioiodine is not given empirically, a diagnostic scan to test avidity may be considered (rec. 33).", "conditional, very low certainty"),
        ("Preparation:", "rhTSH preferred to withdrawal for ablation or adjuvant treatment (rec. 34A)."
         + refs(gr("HiLo", "22551128"), gr("ESTIMABL1", "22551127"), gr("Pacini 2006", "16384850")), "strong, high certainty"),
        ("Preparation with distant metastases:", "withdrawal or rhTSH (rec. 34E, 55C).", "conditional, low certainty"),
        ("TSH goal and diet:", "TSH above 30 mU/L; low-iodine diet for about 1-2 weeks (rec. 34D, 35).", "good practice statements"),
        ("Diagnostic scan before treatment:", "may be considered, with iodine-123 or low-activity iodine-131, to help planning (rec. 36).", "conditional, low certainty"),
        ("Post-treatment scan:", "should be performed after radioiodine treatment (rec. 37); SPECT/CT may be added (rec. 38).", "strong, moderate / conditional, low"),
        ("Salivary glands and second cancers:", "counsel on salivary damage, lacrimal duct stenosis and second cancers; hydration and general measures; no extra cancer screening (rec. 40-41).", "good practice statements"),
        ("Pregnancy and fertility:", "negative pregnancy screening before treatment, no pregnancy for at least 6 months, no treatment while breastfeeding, and at least 3 months after stopping; no effect on later female fertility shown; tell men about infertility risk above a cumulative 14.8 GBq (400 mCi) (rec. 43).", "good practice statements"),
    ], cite("40844370") + _ATASRC + " The activities are those of Table 10, which carries no grade; the guideline asks for a multidisciplinary decision on the activity. Supporting papers were chosen by NeoRO; the 5-year ESTIMABL2 report and IoN appeared after the guideline's search date (1 July 2024).")


ATA_MET = G("after:Recurrent_disease", "Radioiodine for recurrent and metastatic disease: ATA 2025", [
    ("Isolated cervical nodes:", "further radioiodine may be considered after local treatment, or if that is not feasible (rec. 53).", "conditional, low certainty"),
    ("Activity limit:", "avoid empirical activities above 5.5 GBq (150 mCi) in patients over 70 or with renal failure; dosimetry first if more is planned (rec. 55A).", "strong, moderate certainty"),
    ("Dosimetry:", "lesional or maximum tolerated activity may be considered when more than 5.5 GBq (150 mCi) is planned (rec. 55B)." + refs(gr("Deandreis 2017", "27738010"), gr("Klubo-Gwiezdzinska 2011", "21849530")), "conditional, moderate certainty"),
    ("Lung micrometastases:", "can be treated, repeated while the disease takes up iodine and responds (rec. 56A); empirical 3.7-7.4 GBq (100-200 mCi), up to 5.55 GBq (150 mCi) over age 70, or dosimetry with whole-body retention up to 2.96 GBq (80 mCi) at 48 hours and 200 cGy to the marrow (rec. 56B).", "conditional, low / good practice statement"),
    ("Iodine-avid macronodular lung metastases:", "can be treated, repeated if there is objective benefit; same activities (rec. 56C).", "conditional, low certainty"),
    ("Iodine-avid bone metastases:", "radioiodine should be used (rec. 57A), 3.7-7.4 GBq (100-200 mCi) or by dosimetry (rec. 57B).", "strong, low / conditional, very low"),
    ("Brain metastases that take up iodine:", "radioiodine can be considered; stereotactic RT and glucocorticoids first, because of the risk of swelling (rec. 79B).", "good practice statement"),
    ("Raised thyroglobulin, negative scan:", "no structural disease and stimulated thyroglobulin below 10 ng/mL after withdrawal or below 5 with rhTSH: thyroid hormone alone (rec. 58A). Higher or rapidly rising values with imaging that shows no target: 3.7-7.4 GBq or a dosimetry-based activity may be considered (rec. 58B).", "conditional, low certainty"),
    ("Refractory disease:", "cannot be diagnosed before an ablative or treatment activity has been given (rec. 59A); no further empirical radioiodine once established (rec. 59B).", "good practice statements"),
], cite("40844370") + _ATASRC + " Radiotherapy and drugs for refractory disease: see the other boxes on this page.")

ATA_FU = G("after:Follow-up", "Follow-up and TSH: ATA 2025 and NICE 2022", [
    ("ATA, TSH suppression:", "decide individually whether to lower TSH below the reference range; high-risk disease may gain more (rec. 45). By response: reference range after an excellent or indeterminate response, below it after an incomplete one (Table 9, which calls the evidence inconclusive and gives no numeric target).", "conditional, low certainty"),
    ("ATA, duration:", "long-term suppression is not suggested in low- or intermediate-risk disease without evidence of recurrence (rec. 46A); review goals over time (rec. 46B)."
     + refs(gr("Sugitani 2010", "20660039"), gr("Gubbi 2024", "38717947")), "conditional, low / good practice statement"),
    ("ATA, thyroglobulin:", "measure on thyroid hormone after total thyroidectomy, with or without radioiodine (rec. 47B); every 6-12 months at first (rec. 47C); not routinely after lobectomy (rec. 47D).", "strong, moderate / good practice / conditional, very low"),
    ("ATA, stopping:", "low risk after total thyroidectomy, with or without radioiodine: with an excellent response lasting 5-8 years ultrasound can stop, blood markers every 1-2 years; after 10-15 years no routine monitoring, complete remission (rec. 48).", "conditional, low / good practice statement"),
    ("ATA, scans:", "no surveillance radioiodine scan without previous radioiodine treatment (rec. 49A), nor routinely in low or low-intermediate risk with an excellent response (rec. 49B).", "good practice / conditional, low"),
    ("NICE, after total thyroidectomy and radioiodine:", "TSH below 0.1 mU/L until review at 9-12 months (1.4.2); then 0.3-2.0 after an excellent response, 0.1-0.5 after an indeterminate one (1.4.3); below 0.1 with persistent disease (1.4.4); review after 10 years of suppression (1.4.5).", "offer"),
    ("NICE, length of follow-up after radioiodine:", "2-5 years in low, 5-10 in medium and 10 in high risk; lifelong with evidence of disease. None after a resected solitary T1a (1.6.1, 1.6.3).", "consider"),
], cite("40844370") + _ATASRC + " NICE NG230, December 2022: " + a("https://www.nice.org.uk/guidance/ng230/chapter/Recommendations", "nice.org.uk") + ".")

NICE_RAI_ROWS = [
    ("NICE, T1a-T1b, also multifocal:", "do not offer radioiodine unless there are adverse features, involved nodes or metastases (1.3.15).", "do not offer"),
    ("NICE, T2:", "consider radioiodine after total or completion thyroidectomy (1.3.16). This predates IoN.", "consider"),
    ("NICE, activity:", "consider 3.7 GBq for high-risk features such as T4, N1b, M1 or aggressive subtypes, or where repeat ablation should be avoided (1.3.17); offer 1.1 GBq to the others (1.3.18).", "consider / offer"),
    ("NICE, preparation:", "offer thyrotropin alfa (1.3.12), with caution in brain or spinal metastases (1.3.13).", "offer"),
]
NICE_SRC = "NICE guideline NG230, Thyroid cancer: assessment and management, December 2022, read at " + a("https://www.nice.org.uk/guidance/ng230/chapter/Recommendations", "nice.org.uk")
ETA_ROWS = [
    ("ETA 2022, high risk or structural disease:", "radioiodine indicated, with 3.7 GBq or more.", "no grades printed"),
    ("ETA 2022, intermediate risk:", "may be indicated, tailored to the individual case.", ""),
    ("ETA 2022, low risk:", "benefit debated; decide on individual risk modifiers.", ""),
    ("ETA 2022, technique:", "rhTSH preferred; 1.1 GBq is as effective as higher activities for a presumably benign remnant; diagnostic scan not routine; low-iodine diet optional, its value not shown.", ""),
]
ETA_SRC = cite("34981741") + " Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9142814/", "PMC")
SNM_ROWS = [
    ("SNMMI/EANM 2022, remnant ablation:", "1.1-1.85 GBq (30-50 mCi); 3.7 GBq for a remaining lobe in highly selected cases.", "procedure standard"),
    ("SNMMI/EANM 2022, adjuvant treatment:", "1.85-3.7 GBq (50-100 mCi), up to 5.6 GBq (150 mCi) in some centres.", ""),
    ("SNMMI/EANM 2022, known disease:", "3.7-5.6 GBq for small-volume locoregional disease; 5.6-7.4 GBq for advanced locoregional or small-volume distant disease; 7.4 GBq or more, guided by dosimetry, for diffuse avid metastases.", ""),
    ("SNMMI/EANM 2022, preparation:", "TSH 30 mU/L or more; low-iodine diet for 1-2 weeks.", ""),
]
SNM_SRC = cite("35649660") + " Read at " + a("https://jnm.snmjournals.org/content/63/6/15N", "J Nucl Med")

OTHER_RAI = G("after:Indications_for_Postoperative_I-131", "Radioiodine: NICE 2022, ETA 2022, SNMMI/EANM 2022", NICE_RAI_ROWS + ETA_ROWS + SNM_ROWS,
              NICE_SRC + ". " + ETA_SRC + ". " + SNM_SRC + ".")

# ============================================================== Guidelines page (index)

GL_INTRO = HTML("top", "<h4>Where to find what (December 2026)</h4>"
    "<p>The lists below end in 2015. The boxes here give the current documents, radioiodine and radiotherapy first. Details and trials are on these pages:</p><ul>"
    "<li>Radioiodine, TSH suppression, external beam radiotherapy, drugs for refractory disease: " + wiki("Thyroid/Papillary_and_follicular", "Papillary and follicular") + "</li>"
    "<li>Oncocytic carcinoma: " + wiki("Thyroid/Hurthle_cell", "Hurthle cell") + "</li>"
    "<li>Anaplastic cancer (ATA 2021): " + wiki("Thyroid/Anaplastic", "Anaplastic") + "</li>"
    "<li>Medullary cancer: " + wiki("Thyroid/Medullary", "Medullary") + "</li>"
    "<li>Nodules (ETA 2023, ACR TI-RADS, Bethesda 2023, NICE, BTA/BAETS 2026): " + wiki("Thyroid/Workup", "Workup") + "</li>"
    "<li>AJCC 8th edition and WHO 2022: " + wiki("Thyroid/Staging", "Staging") + "</li></ul>")

GL_ATA_EBRT = G("top", "Radiotherapy: ATA 2025, NICE 2022, ESMO 2019", [
    ("ATA, adjuvant external beam RT:", "may be considered in selected patients with high-risk features (aggressive histology, gross extrathyroidal extension, positive margins, visceral or soft tissue invasion), especially if progression could not be salvaged by surgery; it may improve locoregional relapse-free survival, evidence for overall survival is lacking (rec. 44A).", "conditional, low certainty"),
    ("ATA, gross residual or unresectable disease:", "external beam RT with or without concurrent chemotherapy may be considered in selected patients; it may improve locoregional control at the cost of acute and late toxicity (rec. 44B).", "conditional, low certainty"),
    ("ATA, recurrent neck disease:", "IMRT or stereotactic radiation may be considered if not resectable, or with extranodal extension or soft tissue involvement (rec. 54).", "conditional, low certainty"),
    ("ATA, one to five metastases, refractory to radioiodine:", "focal ablative treatment may be considered, including stereotactic RT (rec. 76).", "conditional, low certainty"),
    ("ATA, symptomatic sites, refractory to radioiodine:", "local treatment is suggested: surgery, radiotherapy or thermal ablation (rec. 77).", "conditional, moderate certainty"),
    ("ATA, brain metastases:", "resection and/or stereotactic RT are the mainstay (rec. 79A); before radioiodine, stereotactic RT and glucocorticoids (rec. 79B).", "conditional, low certainty / good practice statement"),
    ("NICE:", "consider external beam RT for macroscopic disease after surgery or local disease unlikely to be controlled with radioiodine (1.3.19), and for symptom control (1.3.20).", "consider"),
    ("ESMO 2019, bone metastases:", "bone resorption inhibitors, with external beam RT or other local treatment, to reduce skeletal events (V, B); for cord compression a longer schedule such as 30 Gy in 10 fractions when life expectancy exceeds 6 months (II, B).", "V, B / II, B"),
    ("ESMO 2019, progression at a single site on a kinase inhibitor:", "local treatment, for example external beam RT, without stopping the drug.", "V, C"),
], cite("40844370") + _ATASRC + " " + NICE_SRC + ". ESMO: " + cite("31549998") + " Read in a copy of the journal PDF. Supporting series: " + wiki("Thyroid/Papillary_and_follicular", "Papillary and follicular") + ".")

GL_MARTINIQUE = G("top", "Radioiodine: Martinique principles 2019 (ATA, EANM, SNMMI, ETA) and UK consensus 2025", [
    ("Goals of treatment:", "name the aim: remnant ablation, adjuvant treatment, or treatment of known disease.", "consensus"),
    ("Decision:", "use the postoperative disease status and other factors besides clinicopathological stage.", "consensus"),
    ("Adjuvant activity:", "the best activity cannot be determined from the published literature.", "consensus"),
    ("Refractory disease:", "present definitions are not absolute criteria for withholding radioiodine.", "consensus"),
    ("UK consensus after IoN (2025):", "level 1 evidence now supports sparing many low-risk patients radioiodine; detailed statements not read.", "consensus"),
], cite("30900516") + " " + cite("41197301") + " Both read as abstracts.")

GL_ESMO = G("top", "Differentiated cancer: ESMO 2019", [
    ("Radioiodine, intrathyroidal cancer of 1 cm or less without nodes:", "not recommended.", "II, E"),
    ("Other low-risk cancer:", "if given, 1.1 GBq (30 mCi) after rhTSH.", "I, A"),
    ("Intermediate risk:", "may be considered.", "IV, B"),
    ("High risk:", "3.7 GBq (100 mCi) recommended.", "IV, A"),
    ("TSH:", "below 0.1 mU/L with persistent structural disease (III, B); 0.1-0.5 may be considered in intermediate risk (IV, B).", ""),
    ("Surgery:", "lobectomy may be proposed for selected T1a-T2 N0 tumours (IV, B); active surveillance can be proposed for unifocal papillary microcarcinoma (III, B).", ""),
    ("2022 update:", "covers systemic treatment of advanced disease only; its recommendations are on the Papillary and follicular page.", ""),
], cite("31549998") + " Read in a copy of the journal PDF. Update: " + cite("35491008") + " ESMO page: " + a("https://www.esmo.org/guidelines/esmo-clinical-practice-guideline-thyroid-cancer", "esmo.org") + ".")

GL_SURG = G("top", "Surgery and surveillance: ATA 2025 and NICE 2022", [
    ("ATA, active surveillance:", "may be offered to some patients with cT1aN0M0 papillary cancer (rec. 11A).", "conditional, low certainty"),
    ("ATA, ultrasound-guided ablation:", "may be considered for selected small papillary cancers instead of surveillance or resection (rec. 11B).", "conditional, low certainty"),
    ("ATA, extent of thyroidectomy:", "lobectomy up to 2 cm without extrathyroidal extension or metastases (rec. 15A); lobectomy may be preferred at 2-4 cm, cN0 (rec. 15B); total thyroidectomy above 4 cm or with gross extrathyroidal extension, cN1 or cM1 (rec. 15C).", "15A, 15C: strong, moderate certainty; 15B: conditional, low-moderate certainty"),
    ("ATA, prophylactic central neck dissection:", "should not be performed for most cT1-T2 cN0 papillary and most follicular cancers (rec. 19A); may be considered in T3-T4 (rec. 19B).", "19A: strong, moderate certainty; 19B: conditional, low certainty"),
    ("ATA, before surgery:", "routine thyroglobulin (rec. 9) and routine genomic testing (rec. 10) not recommended.", "conditional, low certainty"),
    ("NICE, T1a solitary:", "consider hemithyroidectomy or active surveillance (1.3.5).", "consider"),
    ("NICE, above 1 cm:", "offer hemithyroidectomy or total thyroidectomy (1.3.2).", "offer"),
    ("NICE, T3-T4, N1, M1 or adverse pathology:", "offer total thyroidectomy (1.3.3).", "offer"),
], "ATA: " + cite("40844370") + _ATASRC + " " + NICE_SRC + ".")

GL_ASCO = G("top", "Systemic treatment: ASCO 2026", [
    ("Refractory differentiated cancer, no target:", "lenvatinib or sorafenib first line, lenvatinib preferred; cabozantinib after progression.", "grades not read"),
    ("Targetable alteration:", "RET fusion selpercatinib; NTRK fusion larotrectinib or entrectinib; BRAF V600E dabrafenib with trametinib (weaker evidence than in anaplastic cancer).", ""),
    ("Anaplastic:", "dabrafenib with trametinib for BRAF V600E; otherwise lenvatinib with or without pembrolizumab is suggested.", ""),
    ("Medullary:", "RET-altered: selpercatinib; RET wild type: cabozantinib or vandetanib.", ""),
    ("Immunotherapy:", "not first line in differentiated cancer outside a trial.", ""),
], cite("41921121") + " Abstract read; recommendations as reported by " + a("https://www.cancernetwork.com/view/navigating-the-2026-asco-guideline-update-on-managing-thyroid-cancer", "CancerNetwork") + " and " + a("https://www.guidelinecentral.com/insights/may-2026-differentiatedthyroidcancer-guideline-sidebyside/", "Guideline Central") + ". Trials: see the pages linked above.")

GL_OTHER = G("top", "Other current guidelines", [
    ("Korea (KTA 2024):", "low risk: ablation not routine (level 2); intermediate: can be given (level 2); high: should be given (level 1). Activity: ablation 30-50 mCi (level 1), adjuvant 30-100 mCi (level 2), known disease 100 mCi or more (level 2). rhTSH preferred for ablation and adjuvant treatment (level 1)." + refs(gr("KTA 2024 summary", "39881975")), ""),
    ("Children (ATA 2015, ETA 2022, Dutch 2026):", "separate paediatric guidelines; ETA found the evidence insufficient to set an activity or to define radioiodine for small tumours. The Dutch update allows less extensive surgery and selective omission of radioiodine in low-risk children." + refs(gr("ATA paediatric 2015", "25900731"), gr("ETA paediatric 2022", "36228315"), gr("Dutch 2026", "42489130")), ""),
    ("Radioiodine-refractory disease:", "ETA 2019 (39 recommendations) and China 2025 (35 recommendations)." + refs(gr("ETA 2019", "31768334"), gr("China 2025", "40128355")), "contents not read"),
    ("Japan (JAES 2018, English 2020):", "35 clinical questions on treatment; 10 of 51 recommendations rest on good evidence." + refs(gr("Ito 2020", "32269182")), "contents not read"),
    ("Poland 2026 and NCCN 2025:", "Poland follows the ATA 2025 risk categories; the NCCN insights cover systemic treatment." + refs(gr("Poland 2026", "42949009"), gr("NCCN Insights 2025", "40639400")), "abstracts only"),
    ("UK:", "NICE NG230 (2022) covers assessment and treatment; the 2007 British Thyroid Association guideline listed below is outdated.", ""),
], "KTA summary read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11772646/", "PMC") + "; ETA paediatric guideline read in part at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9716393/", "PMC") + "; the others as PubMed abstracts.")

# ============================================================== checks of the original text

CHK_OHIO = HTML("after:Series_showing_I-131_Efficacy", "<h4>Check: Ohio State series</h4><p>The 1994 entry says that radioiodine lowers recurrence 'by 33%'. The abstract says that recurrence after remnant ablation was <b>less than one third</b> of the rate with thyroid hormone alone (p&lt;0.001), a reduction of more than two thirds. "
                "For 1997 the abstract gives a recurrence rate about threefold lower (p&lt;0.001), not '75%'; 151 of the 1004 patients had ablation. " + cite("7977430") + " " + cite("9133698") + "</p>")
CHK_DOSE = HTML("after:Iodine-131", "<h4>Check: absorbed dose to the remnant</h4><p>The text above gives 'Dose required for total ablation is 300 (Unit ??)'. The unit is Gy: the New Delhi dosimetry advises about 30,000 cGy (300 Gy) to the remnant. " + cite("8640708") + "</p>")
CHK_DAMES = HTML("after:Prognostic_indices", "<h4>Check: DAMES intermediate risk</h4><p>The text defines intermediate risk as low-risk AMES with an aneuploid tumour. In the source it is <b>high-risk AMES with a euploid tumour</b>; 12 of 22 such patients (55%) had residual, recurrent or metastatic disease. " + cite("1455318") + "</p>")

BOXES = [
    (PF, CHK_DAMES),
    (PF, ata_risk("after:Prognostic_indices")),
    (PF, S("after:Prognosis", "Mortality in low-risk disease", [LOWMORT])),
    (PF, CHK_DOSE),
    (PF, S("after:Iodine-131", "Activity for remnant ablation: 1.1 vs 3.7 GBq",
           [HILO, ESTIMABL1, HELSINKI, INDIA, FALLAHI, ASIA, OTHERS_ACT, MA_ACT],
           intro="In low-risk disease the first question is now whether to give radioiodine at all; see the box under Indications below.")),
    (PF, S("after:Iodine-131", "Preparation, dosimetry and timing", [RHTSH_RCT, RHTSH_MA, LID, DOSIM, LITHIUM, TIMING])),
    (PF, ata_rai("after:Indications_for_Postoperative_I-131")),
    (PF, OTHER_RAI),
    (PF, S("after:Indications_for_Postoperative_I-131", "Radioiodine or no radioiodine in low-risk disease (randomised evidence to December 2026)",
           [ESTIMABL2, ION, POOL_OMIT, OBS_OMIT, SA_LOW],
           intro="Two phase III trials show that radioiodine can be left out after total thyroidectomy in low-risk disease. The list of indications above predates them.")),
    (PF, CHK_OHIO),
    (PF, S("after:Series_showing_I-131_Efficacy", "Intermediate- and high-risk disease: evidence for adjuvant radioiodine",
           [INTERMED, ASTRA, OBS_INT, WEIS, SUBTYPE_MA],
           intro="No completed randomised trial of radioiodine vs none was found in intermediate- or high-risk disease; the evidence is observational.")),
    (PF, S("after:Salivary_Gland_Protection", "Salivary gland protection: trials and reviews", [SALIV_MA, NAKADA, SIALO_DOSE, AMIFOSTINE, ANTIOX, MASSAGE, CHOLIN],
           intro="Most trials are small and use scintigraphy rather than symptoms as endpoint.")),
    (PF, S("after:Salivary_Gland_Protection", "Late effects of radioiodine: second cancers and fertility", [SPM_MA, SPM_REG, FERTIL])),
    (PF, ATA_FU),
    (PF, S("after:Follow-up", "TSH suppression and dynamic risk stratification", [SUGITANI, MASTER, TSH_MA, DYNRISK])),
    (PF, ATA_MET),
    (PF, S("after:Recurrent_disease", "Radioiodine for distant metastases", [DURANTE],
           intro="No randomised trial of activity or schedule in metastatic disease was found. Dosimetry comparisons are in the box under Iodine-131.")),
    (WU, ETA_NOD), (WU, ACR_NOD), (WU, BETHESDA), (WU, UK_NOD),
    (WU, S("after:Thyroid_nodules", "Nodule workup: randomised trials and meta-analyses", [LIVHITS, DEKOSTER, ELATION, NOD_MA])),
    (WU, S("after:Thyroid_incidentalomas", "Incidental nodules", [INCID])),
    (WU, WU_NOTE),
    (ST, AJCC8),
    (ST, S("after:AJCC_Staging", "Performance of the 8th edition", [TAM, PDTC])),
    (ST, ata_risk("after:Other_Staging_Systems")),
    (ST, WHO22),
    (GL, GL_INTRO), (GL, ata_rai("top")),
    (GL, G("top", "Radioiodine: NICE 2022, ETA 2022, SNMMI/EANM 2022", NICE_RAI_ROWS + ETA_ROWS + SNM_ROWS, NICE_SRC + ". " + ETA_SRC + ". " + SNM_SRC + ".")),
    (GL, GL_MARTINIQUE), (GL, GL_ATA_EBRT), (GL, GL_ESMO), (GL, GL_SURG), (GL, GL_ASCO), (GL, GL_OTHER),
]

NAMES = {
    PF: ["ESTIMABL2 (3 and 5 years)", "IoN", "HiLo and ESTIMABL1 (long term)", "Helsinki 13-year results", "ASTRA", "rhTSH trials and Cochrane review", "salivary protection trials",
         "second-cancer registries", "TSH suppression trials", "ATA 2025, NICE 2022, ETA 2022, SNMMI/EANM 2022 on radioiodine"],
    WU: ["ETA 2023 nodules", "ACR TI-RADS", "Bethesda 2023", "BTA/BAETS 2026", "NICE NG230", "UCLA molecular testing trial", "FDG-PET/CT trial (de Koster)", "ElaTION"],
    ST: ["AJCC 8th edition", "ATA 2025 risk categories", "WHO 2022"],
    GL: ["ATA 2025", "ETA 2022", "SNMMI/EANM 2022", "Martinique 2019", "ESMO 2019", "NICE NG230", "ASCO 2026", "KTA 2024"],
}
NEWS = {
    PF: [
        "<b>Low-risk disease, no radioiodine:</b> two phase III trials are non-inferior: ESTIMABL2 at 5 years (93.2% vs 94.8% without an event) and IoN (5-year recurrence-free rate 97.9% vs 96.3%).",
        "<b>ATA 2025:</b> routine ablation in low-risk disease not recommended (strong, high certainty); may be considered in intermediate risk; recommended in high risk. Activities: 30-50, 30-100 and 100-150 mCi.",
        "<b>Activity:</b> 1.1 GBq gives the same recurrence rate as 3.7 GBq in HiLo (7 years 5.9% vs 7.3%), ESTIMABL1 and the Helsinki trial at 13 years.",
        "<b>Intermediate risk:</b> only observational data so far; the French INTERMEDIATE-01 trial is recruiting.",
        "<b>Second cancers:</b> risk rises with cumulative activity; in a Korean registry HR 1.01 up to 100 mCi and 1.69 above 300 mCi.",
        "<b>Lemon candy:</b> started within 1 hour it doubled dry mouth compared with a start at 24 hours (23.8% vs 11.2%) in a non-randomised study; later data conflict.",
    ],
    WU: [
        "<b>Aspiration thresholds:</b> ETA 2023 uses EU-TIRADS 5 above 10 mm, 4 above 15 mm and 3 above 20 mm; ACR TI-RADS 1.0, 1.5 and 2.5 cm.",
        "<b>Bethesda 2023:</b> six categories with new average cancer risks, from 4% (benign) to 97% (malignant).",
        "<b>Indeterminate cytology:</b> molecular tests avoided surgery in about half of patients in a randomised trial; FDG-PET/CT avoided 40% of operations for benign nodules in another.",
        "<b>ATA:</b> the 2025 guideline no longer covers nodules.",
    ],
    ST: [
        "<b>AJCC 8th edition is current;</b> the 7th edition is shown below. No Version 9 for thyroid in the 2026 AJCC list.",
        "<b>Main changes:</b> age cut-off 55 years, microscopic extrathyroidal extension dropped, nodes no longer lead to stage III-IV.",
        "<b>ATA 2025:</b> four categories of recurrence risk (below 10%, 10-15%, 16-30%, above 30%).",
        "<b>WHO 2022:</b> new differentiated high-grade carcinoma; oncocytic carcinoma replaces Hurthle cell carcinoma.",
    ],
    GL: [
        "<b>ATA 2025</b> replaces the 2015 guideline for differentiated cancer: no routine radioiodine in low risk, external beam RT may be considered with high-risk features or gross residual disease, stereotactic RT for up to five metastases and for brain metastases.",
        "<b>ASCO 2026:</b> new guideline on systemic treatment: lenvatinib preferred for refractory differentiated cancer without a target, cabozantinib after progression.",
        "<b>NICE NG230 (2022)</b> is the current UK guideline; a UK consensus after IoN followed in 2025.",
        "<b>Radioiodine activity:</b> SNMMI/EANM 2022 gives 1.1-1.85 GBq for ablation, 1.85-3.7 for adjuvant treatment, 3.7 or more for known disease.",
    ],
}
UNREADABLE = [
    "ASCO 2026 thyroid guideline: abstract read, full text behind a bot check; recommendations from CancerNetwork and Guideline Central, grades not read.",
    "ESMO 2019 guideline: the journal page shows a bot check; read in a copy of the journal PDF, not checked against the journal.",
    "ETA 2019 refractory guideline (read for the external beam RT module), Japanese 2020 and Chinese 2025 guidelines: PubMed record or abstract only.",
    "UK consensus after IoN (Newbold 2025): abstract only; the UCL repository copy is restricted.",
    "ATA 2015 and ETA 2022 paediatric guidelines: PMC text cut off before the radioiodine recommendations.",
    "SNMMI/EANM 2022: sections on salivary protection, marrow and lung limits not in the readable part.",
    "NICE NG230 recommendation 1.4.1: the bullet list of who should not have TSH suppression did not load.",
    "All randomised trials of radioiodine were read as PubMed abstracts.",
]
NO_RESULTS = [
    "INTERMEDIATE-01 (NCT04290663): recruiting, registry copy at CenterWatch updated June 2026; estimated completion February 2033.",
    "MASTER (Korea, TSH after lobectomy): protocol 2021 and interim quality-of-life report 2024; no recurrence results.",
    "IoN (NCT01398085): primary result published 2025; follow-up continues.",
]
ERRORS = [
    "Thyroid/Papillary_and_follicular: Ohio State 1994, 'decreases recurrence rate by 33%'; the abstract says recurrence was less than one third of the rate with thyroid hormone alone. https://pubmed.ncbi.nlm.nih.gov/7977430/",
    "Thyroid/Papillary_and_follicular: Ohio State 1997, 'decrease in recurrences by 75%'; the abstract says about threefold lower. https://pubmed.ncbi.nlm.nih.gov/9133698/",
    "Thyroid/Papillary_and_follicular: 'Dose required for total ablation is 300 (Unit ??)'; the unit is Gy (30,000 cGy). https://pubmed.ncbi.nlm.nih.gov/8640708/",
    "Thyroid/Papillary_and_follicular: DAMES intermediate risk given as low-risk AMES with aneuploidy; the source defines it as high-risk AMES with a euploid tumour. https://pubmed.ncbi.nlm.nih.gov/1455318/",
    "Thyroid/Papillary_and_follicular: the indications list (bulky nodes, MACIS, Stage II-III follicular) and the statement on activity predate ESTIMABL2, IoN and the ATA 2025 guideline: outdated.",
    "Thyroid/Staging: shows the AJCC 7th edition (2009); the 8th edition is current. https://pmc.ncbi.nlm.nih.gov/articles/PMC5467103/",
    "Thyroid/Workup and Thyroid/Guidelines: guideline lists end in 2009 and 2015; the British Thyroid Association (2007), ETA (2006) and EANM (2008) documents are superseded.",
]
