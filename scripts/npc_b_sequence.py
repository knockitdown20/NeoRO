"""NPC update (26 December 2026), part B: sequencing of chemotherapy with radiotherapy in advanced nasopharyngeal carcinoma:
induction chemotherapy (trials, regimens, cycles), leaving out concurrent chemotherapy after induction, induction vs
adjuvant, adjuvant and metronomic chemotherapy, treatment guided by plasma EBV DNA, and the meta-analyses.

Numbers were read on 26 December 2026 in the PubMed records, PMC full texts and web pages named in each "Read at" line.
Merged by gen_hn_npc.py.
"""
from neoro_lib import E, S, a
from npc_common import ABS, ADV, META, PL, RETRO, RP2, SA2, sp

ASTRO = "https://amportal.astro.org/sessions/qp-10-22899/a-multicenter-randomized-controlled-phase-iii-trial-of-tpf-induction-chemotherapy-vs-pf-adjuv-112378"
EPREC = "https://ctv.veeva.com/study/epstein-barr-virus-dna-response-to-systemic-therapy-for-treatment-adaptation-in-high-risk-npc-ep-st"
NSFC = "https://www.nsfc.gov.cn/english/site_1/news/A2/2026/07-31/567.html"

CITES = {   # pmid: (authors, title, journal reference, first author, year, doi) from the PubMed records
    '17697552': ('Xie FY, Qi SN, Hu WH, et al', 'Comparison of efficacy of docetaxel combined cisplatin (TP regimen) and cisplatin combined 5-fluorouracil (PF regimen) on locally advanced nasopharyngeal carcinoma',
        'Ai Zheng 2007;26(8):880-4', 'Xie', 2007, None),
    '19619443': ('Xie FY, Zou GR, Hu WH, et al', 'Induction chemotherapy with docetaxel plus cisplatin (TP regimen) followed by concurrent chemoradiotherapy with TP regimen versus cisplatin in treating locally advanced nasopharyngeal carcinoma',
        'Ai Zheng 2009;28(3):279-85', 'Xie', 2009, None),
    '19799810': ('Huang PY, Mai HQ, Luo DH, et al', 'Induction-concurrent chemoradiotherapy versus induction chemotherapy and radiotherapy for locoregionally advanced nasopharyngeal carcinoma',
        'Ai Zheng 2009;28(10):1033-42', 'Huang', 2009, '10.5732/cjc.009.10114'),
    '20109340': ('Lu X, Guo X, Hong MH, et al', 'Comparison of the short-term efficacy of two inductive chemotherapy regimens for locally advanced nasopharyngeal caricinoma: docetaxal plus carboplatin versus 5-fluorouracil plus carboplatin',
        'Chin J Cancer 2010;29(2):140-4', 'Lu', 2010, '10.5732/cjc.009.10433'),
    '21279704': ('Xu T, Hu C, Zhu G, et al', 'Preliminary results of a phase III randomized study comparing chemotherapy neoadjuvantly or concurrently with radiotherapy for locoregionally advanced nasopharyngeal carcinoma',
        'Med Oncol 2012;29(1):272-8', 'Xu', 2012, '10.1007/s12032-010-9803-x'),
    '21525406': ('Fountzilas G, Ciuleanu E, Bobos M, et al', 'Induction chemotherapy followed by concomitant radiotherapy and weekly cisplatin versus the same concomitant chemoradiotherapy in patients with nasopharyngeal carcinoma: a randomized phase II study conducted by the Hellenic Cooperative Oncology Group (HeCOG) with biomarker evaluation',
        'Ann Oncol 2012;23(2):427-35', 'Fountzilas', 2012, '10.1093/annonc/mdr116'),
    '21575465': ('Cao KJ, Zhang AL, Ma WJ, et al', 'Nedaplatin or cisplatin combined with 5-fluorouracil for treatment of stage III-IVa nasopharyngeal carcinoma: a randomized controlled study',
        'Zhonghua Zhong Liu Za Zhi 2011;33(1):50-2', 'Cao', 2011, None),
    '22154591': ('Chen L, Hu CS, Chen XZ, et al', 'Concurrent chemoradiotherapy plus adjuvant chemotherapy versus concurrent chemoradiotherapy alone in patients with locoregionally advanced nasopharyngeal carcinoma: a phase 3 multicentre randomised controlled trial',
        'Lancet Oncol 2012;13(2):163-71', 'Chen', 2012, '10.1016/S1470-2045(11)70320-5'),
    '22591726': ('Huang PY, Cao KJ, Guo X, et al', 'A randomized trial of induction chemotherapy plus concurrent chemoradiotherapy versus induction chemotherapy plus radiotherapy for locoregionally advanced nasopharyngeal carcinoma',
        'Oral Oncol 2012;48(10):1038-1044', 'Huang', 2012, '10.1016/j.oraloncology.2012.04.006'),
    '23317250': ('Liang ZG, Zhu XD, Zhou ZR, et al', 'Comparison of concurrent chemoradiotherapy followed by adjuvant chemotherapy versus concurrent chemoradiotherapy alone in locoregionally advanced nasopharyngeal carcinoma: a meta-analysis of 793 patients from 5 randomized controlled trials',
        'Asian Pac J Cancer Prev 2012;13(11):5747-52', 'Liang', 2012, '10.7314/apjcp.2012.13.11.5747'),
    '23534786': ('Liang ZG, Zhu XD, Tan AH, et al', 'Induction chemotherapy followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy with or without adjuvant chemotherapy for locoregionally advanced nasopharyngeal carcinoma: meta-analysis of 1,096 patients from 11 randomized controlled trials',
        'Asian Pac J Cancer Prev 2013;14(1):515-21', 'Liang', 2013, '10.7314/apjcp.2013.14.1.515'),
    '23613477': ('OuYang PY, Xie C, Mao YP, et al', 'Significant efficacies of neoadjuvant and adjuvant chemotherapy for nasopharyngeal carcinoma by meta-analysis of published literature-based randomized, controlled trials',
        'Ann Oncol 2013;24(8):2136-46', 'OuYang', 2013, '10.1093/annonc/mdt146'),
    '23816561': ('Lin HX, Hua YJ, Chen QY, et al', 'Randomized study of sinusoidal chronomodulated versus flat intermittent induction chemotherapy with cisplatin and 5-fluorouracil followed by traditional radiotherapy for locoregionally advanced nasopharyngeal carcinoma',
        'Chin J Cancer 2013;32(9):502-11', 'Lin', 2013, '10.5732/cjc.013.10004'),
    '24314223': ('Han SH, Yu L, Zhang Z, et al', 'Evaluation of induction chemotherapy with vinorelbine plus cisplatin (NP) or docetaxel plus cisplatin (TP) combined with concurrent chemoradiotherapy for patients with locally advanced nasopharyngeal carcinoma',
        'Zhonghua Zhong Liu Za Zhi 2013;35(8):623-6', 'Han', 2013, None),
    '24315404': ('Xu T, Zhu G, He X, et al', 'A phase III randomized study comparing neoadjuvant chemotherapy with concurrent chemotherapy combined with radiotherapy for locoregionally advanced nasopharyngeal carcinoma: updated long-term survival outcomes',
        'Oral Oncol 2014;50(2):71-6', 'Xu', 2014, '10.1016/j.oraloncology.2013.11.002'),
    '25355717': ('Chen YP, Wang ZX, Chen L, et al', 'A Bayesian network meta-analysis comparing concurrent chemoradiotherapy followed by adjuvant chemotherapy, concurrent chemoradiotherapy alone and radiotherapy alone in patients with locoregionally advanced nasopharyngeal carcinoma',
        'Ann Oncol 2015;26(1):205-211', 'Chen', 2015, '10.1093/annonc/mdu507'),
    '25529384': ('Lee AW, Ngan RK, Tung SY, et al', 'Preliminary results of trial NPC-0501 evaluating the therapeutic gain by changing from concurrent-adjuvant to induction-concurrent chemoradiotherapy, changing from fluorouracil to capecitabine, and changing from conventional to accelerated radiotherapy fractionation in patients with locoregionally advanced nasopharyngeal carcinoma',
        'Cancer 2015;121(8):1328-38', 'Lee', 2015, '10.1002/cncr.29208'),
    '25832687': ('Tan T, Lim WT, Fong KW, et al', 'Concurrent chemo-radiation with or without induction gemcitabine, Carboplatin, and Paclitaxel: a randomized, phase 2/3 trial in locally advanced nasopharyngeal carcinoma',
        'Int J Radiat Oncol Biol Phys 2015;91(5):952-60', 'Tan', 2015, '10.1016/j.ijrobp.2015.01.002'),
    '26044925': ('Yan M, Kumachev A, Siu LL, et al', 'Chemoradiotherapy regimens for locoregionally advanced nasopharyngeal carcinoma: A Bayesian network meta-analysis',
        'Eur J Cancer 2015;51(12):1570-9', 'Yan', 2015, '10.1016/j.ejca.2015.04.027'),
    '26050095': ('Song Y, Wang W, Tao G, et al', 'Survival benefit of induction chemotherapy in treatment for locally advanced nasopharyngeal carcinoma--A time-to-event meta-analysis',
        'Oral Oncol 2015;51(8):764-9', 'Song', 2015, '10.1016/j.oraloncology.2015.05.006'),
    '26284140': ('Chen YP, Guo R, Liu N, et al', 'Efficacy of the Additional Neoadjuvant Chemotherapy to Concurrent Chemoradiotherapy for Patients with Locoregionally Advanced Nasopharyngeal Carcinoma: a Bayesian Network Meta-analysis of Randomized Controlled Trials',
        'J Cancer 2015;6(9):883-92', 'Chen', 2015, '10.7150/jca.11814'),
    '26506877': ('He X, Xu K, Guo J, et al', 'A meta-analysis of neoadjuvant chemotherapy plus radiation in the treatment of locally advanced nasopharyngeal carcinoma',
        'J Cancer Res Ther 2015;11 Suppl 2:C205-8', 'He', 2015, '10.4103/0973-1482.168186'),
    '26604792': ('Tian R, Ye HX, Zhang BG, et al', 'Use of taxane-containing induction chemotherapy in combination with concurrent chemoradiotherapy in Chinese patients with locally advanced nasopharyngeal carcinoma: a meta-analysis',
        'Onco Targets Ther 2015;8:3255-63', 'Tian', 2015, '10.2147/OTT.S92109'),
    '26666649': ('Casanova M, Özyar E, Patte C, et al', 'International randomized phase 2 study on the addition of docetaxel to the combination of cisplatin and 5-fluorouracil in the induction treatment for nasopharyngeal carcinoma in children and adolescents',
        'Cancer Chemother Pharmacol 2016;77(2):289-98', 'Casanova', 2016, '10.1007/s00280-015-2933-2'),
    '26793000': ('Yu H, Gu D, He X, et al', 'The role of induction and adjuvant chemotherapy in combination with concurrent chemoradiotherapy for nasopharyngeal cancer: a Bayesian network meta-analysis of published randomized controlled trials',
        'Onco Targets Ther 2016;9:159-70', 'Yu', 2016, '10.2147/OTT.S96983'),
    '26813432': ('Bi T, Jin F, Wu W, et al', 'Phase II clinical trial of two different modes of administration of the induction chemotherapy for locally advanced nasopharyngeal carcinoma',
        'Zhonghua Zhong Liu Za Zhi 2015;37(9):676-81', 'Bi', 2015, None),
    '27356743': ('Wang M, Tian H, Li G, et al', 'Significant benefits of adding neoadjuvant chemotherapy before concurrent chemoradiotherapy for locoregionally advanced nasopharyngeal carcinoma: a meta-analysis of randomized controlled trials',
        'Oncotarget 2016;7(30):48375-48390', 'Wang', 2016, '10.18632/oncotarget.10237'),
    '27686945': ('Sun Y, Li WF, Chen NY, et al', 'Induction chemotherapy plus concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in locoregionally advanced nasopharyngeal carcinoma: a phase 3, multicentre, randomised controlled trial',
        'Lancet Oncol 2016;17(11):1509-1520', 'Sun', 2016, '10.1016/S1470-2045(16)30410-7'),
    '28001301': ('Peng H, Chen L, Li WF, et al', 'Tumor response to neoadjuvant chemotherapy predicts long-term survival outcomes in patients with locoregionally advanced nasopharyngeal carcinoma: A secondary analysis of a randomized phase 3 clinical trial',
        'Cancer 2017;123(9):1643-1652', 'Peng', 2017, '10.1002/cncr.30520'),
    '28214653': ('Cao SM, Yang Q, Guo L, et al', 'Neoadjuvant chemotherapy followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in locoregionally advanced nasopharyngeal carcinoma: A phase III multicentre randomised controlled trial',
        'Eur J Cancer 2017;75:14-23', 'Cao', 2017, '10.1016/j.ejca.2016.12.039'),
    '28235726': ('Chen L, Hu CS, Chen XZ, et al', 'Adjuvant chemotherapy in patients with locoregionally advanced nasopharyngeal carcinoma: Long-term results of a phase 3 multicentre randomised controlled trial',
        'Eur J Cancer 2017;75:150-158', 'Chen', 2017, '10.1016/j.ejca.2017.01.002'),
    '28418901': ('He J, Wu P, Tang Y, et al', 'Chemoradiotherapy enhanced the efficacy of radiotherapy in nasopharyngeal carcinoma patients: a network meta-analysis',
        'Oncotarget 2017;8(24):39782-39794', 'He', 2017, '10.18632/oncotarget.16349'),
    '28570869': ('Jin YN, Yao JJ, Wang SY, et al', 'The Effect of Adding Neoadjuvant Chemotherapy to Concurrent Chemoradiotherapy in Patients with Locoregionally Advanced Nasopharyngeal Carcinoma and Undetectable Pretreatment Epstein-Barr Virus DNA',
        'Transl Oncol 2017;10(4):527-534', 'Jin', 2017, '10.1016/j.tranon.2017.03.007'),
    '29187906': ('You R, Cao YS, Huang PY, et al', 'The Changing Therapeutic Role of Chemo-radiotherapy for Loco-regionally Advanced Nasopharyngeal Carcinoma from Two/Three-Dimensional Radiotherapy to Intensity-Modulated Radiotherapy: A Network Meta-Analysis',
        'Theranostics 2017;7(19):4825-4835', 'You', 2017, '10.7150/thno.21815'),
    '29236943': ('Frikha M, Auperin A, Tao Y, et al', 'A randomized trial of induction docetaxel-cisplatin-5FU followed by concomitant cisplatin-RT versus concomitant cisplatin-RT in nasopharyngeal carcinoma (GORTEC 2006-02)',
        'Ann Oncol 2018;29(3):731-736', 'Frikha', 2018, '10.1093/annonc/mdx770'),
    '29431618': ('Chen YP, Tang LL, Yang Q, et al', 'Induction Chemotherapy plus Concurrent Chemoradiotherapy in Endemic Nasopharyngeal Carcinoma: Individual Patient Data Pooled Analysis of Four Randomized Trials',
        'Clin Cancer Res 2018;24(8):1824-1833', 'Chen', 2018, '10.1158/1078-0432.CCR-17-2656'),
    '29555182': ('Tan TH, Soon YY, Cheo T, et al', 'Induction chemotherapy for locally advanced nasopharyngeal carcinoma treated with concurrent chemoradiation: A systematic review and meta-analysis',
        'Radiother Oncol 2018;129(1):10-17', 'Tan', 2018, '10.1016/j.radonc.2018.02.027'),
    '29989858': ('Chan ATC, Hui EP, Ngan RKC, et al', 'Analysis of Plasma Epstein-Barr Virus DNA in Nasopharyngeal Cancer After Chemoradiation to Identify High-Risk Patients for Adjuvant Chemotherapy: A Randomized Controlled Trial',
        'J Clin Oncol 2018:JCO2018777847', 'Chan', 2018, '10.1200/JCO.2018.77.7847'),
    '30016391': ('Hong RL, Hsiao CF, Ting LL, et al', 'Final results of a randomized phase III trial of induction chemotherapy followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in patients with stage IVA and IVB nasopharyngeal carcinoma-Taiwan Cooperative Oncology Group (TCOG) 1303 Study',
        'Ann Oncol 2018;29(9):1972-1979', 'Hong', 2018, '10.1093/annonc/mdy249'),
    '30142830': ('Yuan C, Xu XH, Luo SW, et al', 'Which neoadjuvant chemotherapy regimen should be recommended for patients with advanced nasopharyngeal carcinoma?: A network meta-analysis',
        'Medicine (Baltimore) 2018;97(34):e11978', 'Yuan', 2018, '10.1097/MD.0000000000011978'),
    '30589048': ('Gou XX, Jin F, Wu WL, et al', 'Induction chronomodulated chemotherapy plus radiotherapy for nasopharyngeal carcinoma: A Phase II prospective randomized study',
        'J Cancer Res Ther 2018;14(7):1613-1619', 'Gou', 2018, '10.4103/jcrt.JCRT_883_17'),
    '30613964': ('Li WF, Chen NY, Zhang N, et al', 'Concurrent chemoradiotherapy with/without induction chemotherapy in locoregionally advanced nasopharyngeal carcinoma: Long-term results of phase 3 randomized controlled trial',
        'Int J Cancer 2019;145(1):295-305', 'Li', 2019, '10.1002/ijc.32099'),
    '30619740': ('Liu M, You W, Song YB, et al', 'The Changing Role of Chemotherapy in Locoregionally Advanced Nasopharyngeal Carcinoma: A Updated Systemic Review and Network Meta-Analysis',
        'Front Oncol 2018;8:597', 'Liu', 2018, '10.3389/fonc.2018.00597'),
    '30655701': ('Li L, Liang W, Zhu JX, et al', 'Evolutionary role of chemotherapy in advanced nasopharyngeal carcinoma: a literature-based network meta-analysis',
        'Cancer Manag Res 2019;11:501-512', 'Li', 2019, '10.2147/CMAR.S185932'),
    '30782977': ('OuYang PY, Zhang XM, Qiu XS, et al', 'A Pairwise Meta-Analysis of Induction Chemotherapy in Nasopharyngeal Carcinoma',
        'Oncologist 2019;24(4):505-512', 'OuYang', 2019, '10.1634/theoncologist.2018-0522'),
    '31150573': ('Zhang Y, Chen L, Hu GQ, et al', 'Gemcitabine and Cisplatin Induction Chemotherapy in Nasopharyngeal Carcinoma',
        'N Engl J Med 2019;381(12):1124-1135', 'Zhang', 2019, '10.1056/NEJMoa1905287'),
    '31165410': ('Zhou R, Zhu J, Chen X, et al', 'The efficacy and safety of docetaxel, cisplatin and fluorouracil (TPF)-based induction chemotherapy followed by concurrent chemoradiotherapy for locoregionally advanced nasopharyngeal carcinoma: a meta-analysis',
        'Clin Transl Oncol 2020;22(3):429-439', 'Zhou', 2020, '10.1007/s12094-019-02142-7'),
    '31425966': ('Yang Q, Cao SM, Guo L, et al', 'Induction chemotherapy followed by concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in locoregionally advanced nasopharyngeal carcinoma: long-term results of a phase III multicentre randomised controlled trial',
        'Eur J Cancer 2019;119:87-96', 'Yang', 2019, '10.1016/j.ejca.2019.07.007'),
    '31435974': ('Chen JH, Huang WY, Ho CL, et al', 'Evaluation of oral tegafur-uracil as metronomic therapy following concurrent chemoradiotherapy in patients with non-distant metastatic TNM stage IV nasopharyngeal carcinoma',
        'Head Neck 2019;41(11):3775-3782', 'Chen', 2019, '10.1002/hed.25904'),
    '31626318': ('Zhang B, Li MM, Chen WH, et al', 'Association of Chemoradiotherapy Regimens and Survival Among Patients With Nasopharyngeal Carcinoma: A Systematic Review and Meta-analysis',
        'JAMA Netw Open 2019;2(10):e1913619', 'Zhang', 2019, '10.1001/jamanetworkopen.2019.13619'),
    '32135648': ('Liu KQ, Jin F, Jiang H, et al', 'Analysis of follow-up results of chrono-chemotherapy or conventional chemotherapy combined with intensity modulated radiotherapy in locally advanced nasopharyngeal carcinoma',
        'Zhonghua Zhong Liu Za Zhi 2020;42(2):133-138', 'Liu', 2020, '10.3760/cma.j.issn.0253-3766.2020.02.009'),
    '32150078': ('Wang P, Zhang M, Ke C, et al', 'The efficacy and toxicity of induction chemotherapy plus concurrent chemoradiotherapy in locoregionally advanced nasopharyngeal carcinoma: A meta-analysis of randomized controlled trials',
        'Medicine (Baltimore) 2020;99(10):e19360', 'Wang', 2020, '10.1097/MD.0000000000019360'),
    '32217076': ('Hui EP, Li WF, Ma BB, et al', 'Integrating postradiotherapy plasma Epstein-Barr virus DNA and TNM stage for risk stratification of nasopharyngeal carcinoma to adjuvant therapy',
        'Ann Oncol 2020;31(6):769-779', 'Hui', 2020, '10.1016/j.annonc.2020.03.289'),
    '32375701': ('Wang BC, Xiao BY, Lin GH, et al', 'The efficacy and safety of induction chemotherapy combined with concurrent chemoradiotherapy versus concurrent chemoradiotherapy alone in nasopharyngeal carcinoma patients: a systematic review and meta-analysis',
        'BMC Cancer 2020;20(1):393', 'Wang', 2020, '10.1186/s12885-020-06912-3'),
    '32497261': ('Lee AWM, Ngan RKC, Ng WT, et al', 'NPC-0501 trial on the value of changing chemoradiotherapy sequence, replacing 5-fluorouracil with capecitabine, and altering fractionation for patients with advanced nasopharyngeal carcinoma',
        'Cancer 2020;126(16):3674-3688', 'Lee', 2020, '10.1002/cncr.32972'),
    '32504593': ('Al-Rajhi NM, Khalil EM, Ahmad S, et al', 'Low-dose fractionated radiation with induction docetaxel and cisplatin followed by concurrent cisplatin and radiation therapy in locally advanced nasopharyngeal cancer: A randomized phase II-III trial',
        'Hematol Oncol Stem Cell Ther 2021;14(3):199-205', 'Al-Rajhi', 2021, '10.1016/j.hemonc.2020.05.005'),
    '32700235': ('Tang M, Jia Z, Zhang J', 'The evaluation of adding induction chemotherapy to concurrent chemoradiotherapy for locally advanced nasopharyngeal carcinoma: a meta-analysis',
        'Eur Arch Otorhinolaryngol 2021;278(5):1545-1558', 'Tang', 2021, '10.1007/s00405-020-06218-x'),
    '32713518': ('Chitapanarux I, Kittichest R, Tungkasamit T, et al', 'Two-year outcome of concurrent chemoradiation with carboplatin with or without adjuvant carboplatin/fluorouracil in nasopharyngeal cancer: A multicenter randomized trial',
        'Curr Probl Cancer 2021;45(1):100620', 'Chitapanarux', 2021, '10.1016/j.currproblcancer.2020.100620'),
    '32721816': ('Wang Q, Xu G, Xia Y, et al', 'Comparison of induction chemotherapy plus concurrent chemoradiotherapy and induction chemotherapy plus radiotherapy in locally advanced nasopharyngeal carcinoma',
        'Oral Oncol 2020;111:104925', 'Wang', 2020, '10.1016/j.oraloncology.2020.104925'),
    '32924198': ('Mané M, Benkhaled S, Dragan T, et al', 'Meta-Analysis on Induction Chemotherapy in Locally Advanced Nasopharyngeal Carcinoma',
        'Oncologist 2021;26(1):e130-e141', 'Mané', 2021, '10.1002/ONCO.13520'),
    '33489889': ('Yang SS, Guo JG, Liu JN, et al', 'Effect of Induction Chemotherapy in Nasopharyngeal Carcinoma: An Updated Meta-Analysis',
        'Front Oncol 2020;10:591205', 'Yang', 2020, '10.3389/fonc.2020.591205'),
    '33508707': ('Chan SK, Chan SY, Tong CC, et al', 'Comparison of efficacy and safety of three induction chemotherapy regimens with gemcitabine plus cisplatin (GP), cisplatin plus fluorouracil (PF) and cisplatin plus capecitabine (PX) for locoregionally advanced previously untreated nasopharyngeal carcinoma: A pooled analysis of two prospective studies',
        'Oral Oncol 2021;114:105158', 'Chan', 2021, '10.1016/j.oraloncology.2020.105158'),
    '33511908': ('Xu G, Wang Q, Wu X, et al', 'Comparison of Induction Chemotherapy Plus Concurrent Chemoradiotherapy and Concurrent Chemoradiotherapy Alone in Locally Advanced Nasopharyngeal Carcinoma',
        'Technol Cancer Res Treat 2021;20:1533033821990017', 'Xu', 2021, '10.1177/1533033821990017'),
    '33517538': ('Li T, Yang F, Ma K, et al', 'A network meta-analysis for efficacies and toxicities of different therapeutic regimens in the treatment of advanced nasopharyngeal carcinoma',
        'Eur Arch Otorhinolaryngol 2021;278(9):3333-3344', 'Li', 2021, '10.1007/s00405-020-06593-5'),
    '33582249': ('Bongiovanni A, Vagheggini A, Fausti V, et al', 'Induction chemotherapy plus concomitant chemoradiotherapy in nasopharyngeal carcinoma: An updated network meta-analysis',
        'Crit Rev Oncol Hematol 2021;160:103244', 'Bongiovanni', 2021, '10.1016/j.critrevonc.2021.103244'),
    '33598731': ('Fang L, Shi L, Wang W, et al', 'Which treatment is better than concurrent chemoradiotherapy about survival for stage III or IV locally advanced nasopharyngeal carcinoma? An updated Bayesian network meta-analysis of randomized controlled trials',
        'Eur Arch Otorhinolaryngol 2021;278(10):3633-3642', 'Fang', 2021, '10.1007/s00405-021-06614-x'),
    '33644916': ('Li M, Zhang B, Chen Q, et al', 'Concurrent chemoradiotherapy with additional chemotherapy for nasopharyngeal carcinoma: A pooled analysis of propensity score-matching studies',
        'Head Neck 2021;43(6):1912-1927', 'Li', 2021, '10.1002/hed.26664'),
    '33665166': ('Lai L, Chen X, Zhang C, et al', 'Pretreatment Plasma EBV-DNA Load Guides Induction Chemotherapy Followed by Concurrent Chemoradiotherapy in Locoregionally Advanced Nasopharyngeal Cancer: A Meta-Analysis',
        'Front Oncol 2020;10:610787', 'Lai', 2020, '10.3389/fonc.2020.610787'),
    '33692028': ('Hui EP, Ma BBY, Lam WKJ, et al', 'Dynamic Changes of Post-Radiotherapy Plasma Epstein-Barr Virus DNA in a Randomized Trial of Adjuvant Chemotherapy Versus Observation in Nasopharyngeal Cancer',
        'Clin Cancer Res 2021;27(10):2827-2836', 'Hui', 2021, '10.1158/1078-0432.CCR-20-3519'),
    '33718193': ('Choi HC, Chan SK, Lam KO, et al', 'The Most Efficacious Induction Chemotherapy Regimen for Locoregionally Advanced Nasopharyngeal Carcinoma: A Network Meta-Analysis',
        'Front Oncol 2021;11:626145', 'Choi', 2021, '10.3389/fonc.2021.626145'),
    '33792110': ('Guan H, He Y, Su Y, et al', 'Assessment of different induction chemotherapy regimens in locally advanced nasopharyngeal carcinoma: Meta-analysis',
        'Head Neck 2021;43(8):2332-2341', 'Guan', 2021, '10.1002/hed.26699'),
    '33812206': ('Hu T, Fang L, Shi L, et al', 'Survival benefit of induction chemotherapy in treatment for stage III or IV locally advanced nasopharyngeal carcinoma - An updated meta-analysis and systematic review',
        'Am J Otolaryngol 2021;42(5):102973', 'Hu', 2021, '10.1016/j.amjoto.2021.102973'),
    '33832134': ('Fei Q, Chen HB, Zhang CM, et al', 'The efficacy and safety of gemcitabine-based induction chemotherapy for locally advanced nasopharyngeal carcinoma treated with concurrent chemoradiation: A meta-analysis',
        'Medicine (Baltimore) 2021;100(14):e25398', 'Fei', 2021, '10.1097/MD.0000000000025398'),
    '33857411': ('Lv X, Cao X, Xia WX, et al', 'Induction chemotherapy with lobaplatin and fluorouracil versus cisplatin and fluorouracil followed by chemoradiotherapy in patients with stage III-IVB nasopharyngeal carcinoma: an open-label, non-inferiority, randomised, controlled, phase 3 trial',
        'Lancet Oncol 2021;22(5):716-726', 'Lv', 2021, '10.1016/S1470-2045(21)00075-9'),
    '33859690': ('Zhang X, Tian X, Wei Y, et al', 'Activity and Safety of Tegafur, Gimeracil, and Oteracil Potassium for Nasopharyngeal Carcinoma: A Systematic Review and Meta-Analysis',
        'J Oncol 2021;2021:6690275', 'Zhang', 2021, '10.1155/2021/6690275'),
    '33955190': ('Yang Z, Cai Z, Cai Q, et al', 'Sequential induction chemotherapy plus intensity-modulated radiotherapy versus concurrent chemoradiotherapy in locoregionally advanced nasopharyngeal carcinoma: the three-year report of a phase II, single center, randomized, non-inferiority trial',
        'Cancer Med 2021;10(12):3886-3895', 'Yang', 2021, '10.1002/cam4.3936'),
    '34111416': ('Chen YP, Liu X, Zhou Q, et al', 'Metronomic capecitabine as adjuvant therapy in locoregionally advanced nasopharyngeal carcinoma: a multicentre, open-label, parallel-group, randomised, controlled, phase 3 trial',
        'Lancet 2021;398(10297):303-313', 'Chen', 2021, '10.1016/S0140-6736(21)01123-5'),
    '34259896': ('Tang M, Jia Z, Zhang J', 'The safety and efficacy of gemcitabine and cisplatin (GP)-based induction chemotherapy plus concurrent chemoradiotherapy in locoregionally advanced nasopharyngeal carcinoma: a meta-analysis',
        'Eur Arch Otorhinolaryngol 2022;279(3):1561-1572', 'Tang', 2022, '10.1007/s00405-021-06940-0'),
    '34410469': ('Xiao L, Kang W, Liao J, et al', 'A meta-analysis comparing the efficacy and safety of gemcitabine plus cisplatin induction chemotherapy in patients with locoregionally advanced NPC',
        'Eur Arch Otorhinolaryngol 2022;279(5):2441-2450', 'Xiao', 2022, '10.1007/s00405-021-07033-8'),
    '34425533': ('Yang Q, Xia L, Lin M, et al', 'The impact of induction chemotherapy on long-term quality of life in patients with locoregionally advanced nasopharyngeal carcinoma: Outcomes from a randomised phase 3 trial',
        'Oral Oncol 2021;121:105494', 'Yang', 2021, '10.1016/j.oraloncology.2021.105494'),
    '34678878': ('Chen R, Lu Y, Zhang Y, et al', 'Comparison of therapeutic efficacy and toxicity of docetaxel, cisplatin, and fluorouracil (TPF)-based induction chemotherapy plus concurrent chemoradiotherapy and chemoradiotherapy alone in locally advanced nasopharyngeal carcinoma',
        'Medicine (Baltimore) 2021;100(42):e27475', 'Chen', 2021, '10.1097/MD.0000000000027475'),
    '34862812': ('Liu T, Dai S, Zhang H, et al', 'The best choice of induction chemotherapy for patients with locally advanced nasopharyngeal carcinoma: Bayesian network meta-analysis',
        'Head Neck 2022;44(2):518-529', 'Liu', 2022, '10.1002/hed.26932'),
    '34926289': ('Yang J, Liang ZG, Jiang YT, et al', 'Efficacy and Safety of Concurrent Chemoradiotherapy Combined With Induction Chemotherapy or Adjuvant Chemotherapy in Patients With Stage II-IVA Nasopharyngeal Carcinoma: A Propensity Score Matching Analysis and Meta-Analysis',
        'Front Oncol 2021;11:778836', 'Yang', 2021, '10.3389/fonc.2021.778836'),
    '34990291': ('Li XY, Luo DH, Guo L, et al', 'Deintensified Chemoradiotherapy for Pretreatment Epstein-Barr Virus DNA-Selected Low-Risk Locoregionally Advanced Nasopharyngeal Carcinoma: A Phase II Randomized Noninferiority Trial',
        'J Clin Oncol 2022;40(11):1163-1173', 'Li', 2022, '10.1200/JCO.21.01467'),
    '35063882': ('Liu X, Li WF, Ding C, et al', 'Differential benefit of induction chemotherapy according to body mass index in nasopharyngeal carcinoma - Pooled analysis of two randomized trials',
        'Oral Oncol 2022;125:105718', 'Liu', 2022, '10.1016/j.oraloncology.2022.105718'),
    '35303014': ('Zhang ZJ, Shi LL, Hong XH, et al', 'A Bayesian network meta-analysis of the primary definitive therapies for locoregionally advanced nasopharyngeal carcinoma: IC+CCRT, CCRT+AC, and CCRT alone',
        'PLoS One 2022;17(3):e0265551', 'Zhang', 2022, '10.1371/journal.pone.0265551'),
    '35323856': ('Li WZ, Lv X, Hu D, et al', 'Effect of Induction Chemotherapy With Paclitaxel, Cisplatin, and Capecitabine vs Cisplatin and Fluorouracil on Failure-Free Survival for Patients With Stage IVA to IVB Nasopharyngeal Carcinoma: A Multicenter Phase 3 Randomized Clinical Trial',
        'JAMA Oncol 2022;8(5):706-714', 'Li', 2022, '10.1001/jamaoncol.2022.0122'),
    '35706809': ('Liu Y, Yang L, Zhang S, et al', 'The efficacy and safety of concurrent chemoradiotherapy with induction chemotherapy vs. concurrent chemoradiotherapy alone for locally advanced nasopharyngeal carcinoma: a systematic-review and meta-analysis',
        'Transl Cancer Res 2022;11(5):1207-1218', 'Liu', 2022, '10.21037/tcr-22-604'),
    '35709465': ('Zhang Y, Chen L, Hu GQ, et al', 'Final Overall Survival Analysis of Gemcitabine and Cisplatin Induction Chemotherapy in Nasopharyngeal Carcinoma: A Multicenter, Randomized Phase III Trial',
        'J Clin Oncol 2022;40(22):2420-2425', 'Zhang', 2022, '10.1200/JCO.22.00327'),
    '35767064': ('Wu Q, Li S, Liu J, et al', 'Optimal induction chemotherapy regimen for locoregionally advanced nasopharyngeal carcinoma: an update Bayesian network meta-analysis',
        'Eur Arch Otorhinolaryngol 2022;279(11):5057-5069', 'Wu', 2022, '10.1007/s00405-022-07435-2'),
    '35965543': ('Wang BC, Kuang BH, Liu XX, et al', 'Induction chemotherapy in locoregionally advanced nasopharyngeal carcinoma: A systematic review and meta-analysis',
        'Front Oncol 2022;12:927510', 'Wang', 2022, '10.3389/fonc.2022.927510'),
    '36060517': ('Wang Y, Wang C, He S, et al', 'Induction chemotherapy regimen of docetaxel plus cisplatin versus docetaxel, cisplatin plus fluorouracil followed by concurrent chemoradiotherapy in locoregionally advanced nasopharyngeal carcinoma: Preliminary results of an open-label, noninferiority, multicentre, randomised, controlled phase 3 trial',
        'EClinicalMedicine 2022;53:101625', 'Wang', 2022, '10.1016/j.eclinm.2022.101625'),
    '36176397': ('Huang TC, Chen CJ, Ding YF, et al', 'Impact of induction chemotherapy with concurrent chemoradiotherapy on nasopharyngeal carcinoma: A meta-analysis of randomized controlled trials',
        'Front Oncol 2022;12:965719', 'Huang', 2022, '10.3389/fonc.2022.965719'),
    '36227615': ('Miao J, Wang L, Tan SH, et al', 'Adjuvant Capecitabine Following Concurrent Chemoradiotherapy in Locoregionally Advanced Nasopharyngeal Carcinoma: A Randomized Clinical Trial',
        'JAMA Oncol 2022;8(12):1776-85', 'Miao', 2022, '10.1001/jamaoncol.2022.4656'),
    '36381335': ('Xu L, Li D, Ji J, et al', 'Recombinant human endostatin injection (Endostar) combined with PF chemotherapy and sequential intensity-modulated radiotherapy is tolerable and improves prognosis of locally advanced nasopharyngeal carcinoma: a randomized, open, multicenter phase II clinical study',
        'Am J Cancer Res 2022;12(10):4622-4636', 'Xu', 2022, None),
    '36980576': ('Kong F, Pan G, Du C, et al', 'Radiotherapy Alone Versus Concurrent or Adjuvant Chemoradiotherapy for Nasopharyngeal Carcinoma Patients with Negative Epstein-Barr Virus DNA after Induction Chemotherapy',
        'Cancers (Basel) 2023;15(6)', 'Kong', 2023, '10.3390/cancers15061689'),
    '37169301': ('Zong JF, Lin PJ, Tsou HH, et al', 'Comparison the acute toxicity of two different induction chemotherapy schedules with cisplatin and fluorouracil in nasopharyngeal carcinoma patients',
        'Radiother Oncol 2023;184:109699', 'Zong', 2023, '10.1016/j.radonc.2023.109699'),
    '37290468': ('Liu LT, Liu H, Huang Y, et al', 'Concurrent chemoradiotherapy followed by adjuvant cisplatin-gemcitabine versus cisplatin-fluorouracil chemotherapy for N2-3 nasopharyngeal carcinoma: a multicentre, open-label, randomised, controlled, phase 3 trial',
        'Lancet Oncol 2023;24(7):798-810', 'Liu', 2023, '10.1016/S1470-2045(23)00232-2'),
    '37540921': ('Liang YJ, Chen QY, Xu JX, et al', 'A phase II randomised controlled trial of adjuvant tumour-infiltrating lymphocytes for pretreatment Epstein-Barr virus DNA-selected high-risk nasopharyngeal carcinoma patients',
        'Eur J Cancer 2023;191:112965', 'Liang', 2023, '10.1016/j.ejca.2023.112965'),
    '37899875': ('Meng Y, Huang C, Huang W', 'Survival after induction chemotherapy in locoregional advanced nasopharyngeal carcinoma: An updated systematic review and meta-analysis',
        'Laryngoscope Investig Otolaryngol 2023;8(5):1217-1225', 'Meng', 2023, '10.1002/lio2.1133'),
    '38329737': ('Dai J, Zhang B, Su Y, et al', 'Induction Chemotherapy Followed by Radiotherapy vs Chemoradiotherapy in Nasopharyngeal Carcinoma: A Randomized Clinical Trial',
        'JAMA Oncol 2024;10(4):456-463', 'Dai', 2024, '10.1001/jamaoncol.2023.6552'),
    '38374697': ('Yu YF, Wu P, Zhuo R, et al', 'Metronomic S-1 Adjuvant Chemotherapy Improves Survival in Patients with Locoregionally Advanced Nasopharyngeal Carcinoma',
        'Cancer Res Treat 2024;56(4):1058-1067', 'Yu', 2024, '10.4143/crt.2023.1343'),
    '38767105': ('Rehman A, Haider G, Ramchand A, et al', 'Comparison of efficacy of neoadjuvant chemotherapy with gemcitabine plus cisplatin versus docetaxil, cisplatin, plus fluorouracil in locally advanced nasopharyngeal carcinoma',
        'Pak J Pharm Sci 2024;37(2):377-383', 'Rehman', 2024, None),
    '38823173': ('Xu W, Qiu L, Li F, et al', 'Induction chemotherapy regimes in first-line treatment for locoregionally advanced nasopharyngeal carcinoma: A network meta-analysis and cost-effectiveness analysis',
        'Oral Oncol 2024;154:106865', 'Xu', 2024, '10.1016/j.oraloncology.2024.106865'),
    '39424840': ('Weng Y, Cai S, Li C, et al', 'Selection of induction chemotherapy cycles for stage N3 nasopharyngeal carcinoma based on pre-treatment plasma EBV DNA',
        'Sci Rep 2024;14(1):24484', 'Weng', 2024, '10.1038/s41598-024-75396-z'),
    '39833074': ('Li H, Wu Q, Luo H, et al', 'Comparison of TPF and PF induction chemotherapy combined with cisplatin concurrent chemoradiotherapy for locoregionally advanced nasopharyngeal carcinoma: A systematic review and meta-analysis',
        'Medicine (Baltimore) 2025;104(3):e41278', 'Li', 2025, '10.1097/MD.0000000000041278'),
    '40233976': ('Xie WH, Xiao WW, Chang H, et al', 'Four cycles of docetaxel plus cisplatin as neoadjuvant chemotherapy followed by concurrent chemoradiotherapy in stage N2-3 nasopharyngeal carcinoma: phase 3 multicentre randomised controlled trial',
        'BMJ 2025;389:e081557', 'Xie', 2025, '10.1136/bmj-2024-081557'),
    '40261119': ('Huang PY, Chen XY, Ding X, et al', 'Induction versus Concurrent Chemotherapy for Advanced Nasopharyngeal Carcinoma',
        'NEJM Evid 2025;4(5):EVIDoa2400214', 'Huang', 2025, '10.1056/EVIDoa2400214'),
    '40468367': ('Cai S, Huang Z, Chen Z, et al', 'A nomogram integrating clinical stage and pre-EBV DNA to identify the cycles of induction chemotherapy for locoregionally advanced nasopharyngeal carcinoma',
        'Radiat Oncol 2025;20(1):93', 'Cai', 2025, '10.1186/s13014-025-02672-1'),
    '40531520': ('Guo SS, Li XY, Liu LT, et al', 'Induction vs Adjuvant Chemoradiotherapy in Patients With High-Risk N2 to N3 Nasopharyngeal Carcinoma: A Phase 3 Randomized Clinical Trial',
        'JAMA Oncol 2025;11(8):864-873', 'Guo', 2025, '10.1001/jamaoncol.2025.1597'),
    '40578185': ('Song Z, Chen L, Zhang Q, et al', 'Optimal combination treatment for Locally Advanced Nasopharyngeal Carcinoma: A systematic review and Bayesian Network Meta-Analysis',
        'Am J Otolaryngol 2025;46(5):104692', 'Song', 2025, '10.1016/j.amjoto.2025.104692'),
    '40705321': ('Xue F, Ou D, Xie C, et al', 'Sequential vs Induction Plus Concurrent Chemoradiotherapy in Nasopharyngeal Carcinoma: A Randomized Clinical Trial',
        'JAMA Oncol 2025;11(9):1011-20', 'Xue', 2025, '10.1001/jamaoncol.2025.2191'),
    '40876971': ('Yang TL, Chen PH, Lee HL, et al', 'Tegafur-uracil as a Maintenance Therapy for Non-metastatic Nasopharyngeal Carcinoma: Insights from the Literature',
        'Anticancer Res 2025;45(9):3617-3628', 'Yang', 2025, '10.21873/anticanres.17726'),
    '40904055': ('Ben Kridis W, Khanfir A', 'Efficacy and Safety of Adjuvant Capecitabine in Locoregionally Advanced Nasopharyngeal Carcinoma: A Meta-Analysis of Phase III Randomized Trials With Subgroup Analysis by Neoadjuvant Chemotherapy',
        'Head Neck 2025;47(11):3193-3200', 'Ben Kridis', 2025, '10.1002/hed.70034'),
    '40993812': ('Guo LF, Gong LY, Lin Q, et al', 'Metronomic chemotherapy in locoregionally advanced nasopharyngeal carcinoma with residual EBV-DNA after induction chemotherapy',
        'Infect Agent Cancer 2025;20(1):64', 'Guo', 2025, '10.1186/s13027-025-00694-8'),
    '41245547': ('Li YC, Li XY, Lan KQ, et al', 'Epstein-Barr virus DNA-guided chemoradiotherapy for patients with low-risk locoregionally advanced nasopharyngeal carcinoma: a secondary 5-year follow-up analysis of an open-label, randomised controlled, phase 2 non-inferiority trial',
        'EClinicalMedicine 2025;90:103615', 'Li', 2025, '10.1016/j.eclinm.2025.103615'),
    '41426147': ('Kurniawan A, Cahyanur R, Giselvania A, et al', 'Low-Compared with High-Dose Regimen of Induction Chemotherapy in Locally Advanced Nasopharyngeal Cancer: A Systematic Review and Meta-analysis',
        'South Asian J Cancer 2025;14(2):378-385', 'Kurniawan', 2025, '10.1055/s-0044-1789273'),
    '41667463': ('Cao X, Zhou JY, Huang HY, et al', 'Final survival analysis of induction chemotherapy with lobaplatin and fluorouracil versus cisplatin and fluorouracil followed by concurrent chemoradiotherapy in nasopharyngeal carcinoma: a multicenter, randomized, phase 3 trial',
        'Nat Commun 2026;17(1)', 'Cao', 2026, '10.1038/s41467-026-69315-1'),
    '41702154': ('Fan M, Yin Q, Li L, et al', 'Low-dose fractionated radiotherapy combined with induction chemotherapy in high-risk nasopharyngeal carcinoma: An open-label, randomized phase 2 trial',
        'Oral Oncol 2026;175:107888', 'Fan', 2026, '10.1016/j.oraloncology.2026.107888'),
    '41813900': ('Lv J, Zheng DX, Liang JH, et al', 'Risk-adaptive therapy guided by dynamic ctDNA in nasopharyngeal carcinoma',
        'Nature 2026;652(8110):731-739', 'Lv', 2026, '10.1038/s41586-026-10244-w'),
    '41831793': ('Ji P, Shen J, He D, et al', 'Combined Real-time Liquid Biopsy With TNM Stage to Guide Induction Chemotherapy Cycles in Nasopharyngeal Carcinoma: A Development and Validation Study',
        'Int J Radiat Oncol Biol Phys 2026;126(1):134-141', 'Ji', 2026, '10.1016/j.ijrobp.2026.03.008'),
    '41917212': ('Guo WP, Yu X, Lu ZJ, et al', 'Incorporating early cfEBV DNA clearance into clinical risk stratification to tailor induction chemotherapy cycles for locoregionally advanced nasopharyngeal carcinoma',
        'Br J Cancer 2026;134(11):1557-1567', 'Guo', 2026, '10.1038/s41416-026-03401-5'),
    '42260486': ('Lin X, Huang L, Zheng J, et al', 'Efficacy and safety of schedule-modified oral capecitabine/S-1 as maintenance therapy for stage N3 nasopharyngeal carcinoma after definitive chemoradiotherapy: a multicentre, single-arm phase II clinical trial',
        'BMC Oral Health 2026;26(1)', 'Lin', 2026, '10.1186/s12903-026-08865-8'),
    '42380630': ('Tao YL, Wu DH, Zhou Q, et al', 'Long-term outcomes of adjuvant metronomic capecitabine in locoregionally advanced nasopharyngeal carcinoma: a randomized, controlled, multicenter, phase 3 study',
        'Nat Cancer 2026;7(7):1149-1157', 'Tao', 2026, '10.1038/s43018-026-01193-4'),
    '42436536': ('Jin T, Jiang F, Jin QF, et al', 'Randomized, multicenter phase 3 study evaluating radiotherapy versus concurrent chemoradiotherapy in nasopharyngeal carcinoma patients achieving CR/PR after induction chemotherapy',
        'BMC Med 2026;24(1)', 'Jin', 2026, '10.1186/s12916-026-05064-8'),
    '42551128': ('Huang C, Huang J, Mo Y, et al', 'Adjuvant apatinib therapy following concurrent chemoradiotherapy in patients with high-risk nasopharyngeal carcinoma: A multicenter, prospective phase 2 study',
        'Transl Oncol 2026;72:102963', 'Huang', 2026, '10.1016/j.tranon.2026.102963'),
    '42604670': ('He Q, Li Y, Long J, et al', 'Induction TPF versus adjuvant PF after CCRT in locally advanced nasopharyngeal carcinoma: A multicenter, randomized controlled phase III clinical trial',
        'Radiother Oncol 2026;223:111746', 'He', 2026, '10.1016/j.radonc.2026.111746'),
    '42640170': ('Li WZ, Lv SH, He SQ, et al', 'Induction Paclitaxel-Cisplatin-Capecitabine for Nasopharyngeal Carcinoma',
        'NEJM Evid 2026;5(9):EVIDoa2500278', 'Li', 2026, '10.1056/EVIDoa2500278'),
    '42958105': ('Xie R, Lin X, Li Q, et al', 'Comparative efficacy and toxicity of two versus three induction chemotherapy cycles in locally advanced nasopharyngeal carcinoma: a propensity score matching analysis',
        'BMC Cancer 2026;26(1)', 'Xie', 2026, '10.1186/s12885-026-16655-2'),
    '43072315': ('Zeng J, Qiu L, Zhou Y, et al', 'Network meta-analysis of induction chemotherapy combined with concurrent chemoradiotherapy and immunotherapy in advanced nasopharyngeal carcinoma',
        'Am J Otolaryngol 2026;48(1):104995', 'Zeng', 2026, '10.1016/j.amjoto.2026.104995'),
}
JOUR = {
    '17697552': 'Ai Zheng',
    '19619443': 'Ai Zheng',
    '19799810': 'Ai Zheng',
    '20109340': 'Chin J Cancer',
    '21279704': 'Med Oncol',
    '21525406': 'Ann Oncol',
    '21575465': 'Zhonghua Zhong Liu Za Zhi',
    '22154591': 'Lancet Oncol',
    '22591726': 'Oral Oncol',
    '23317250': 'Asian Pac J Cancer Prev',
    '23534786': 'Asian Pac J Cancer Prev',
    '23613477': 'Ann Oncol',
    '23816561': 'Chin J Cancer',
    '24314223': 'Zhonghua Zhong Liu Za Zhi',
    '24315404': 'Oral Oncol',
    '25355717': 'Ann Oncol',
    '25529384': 'Cancer',
    '25832687': 'Int J Radiat Oncol Biol Phys',
    '26044925': 'Eur J Cancer',
    '26050095': 'Oral Oncol',
    '26284140': 'J Cancer',
    '26506877': 'J Cancer Res Ther',
    '26604792': 'Onco Targets Ther',
    '26666649': 'Cancer Chemother Pharmacol',
    '26793000': 'Onco Targets Ther',
    '26813432': 'Zhonghua Zhong Liu Za Zhi',
    '27356743': 'Oncotarget',
    '27686945': 'Lancet Oncol',
    '28001301': 'Cancer',
    '28214653': 'Eur J Cancer',
    '28235726': 'Eur J Cancer',
    '28418901': 'Oncotarget',
    '28570869': 'Transl Oncol',
    '29187906': 'Theranostics',
    '29236943': 'Ann Oncol',
    '29431618': 'Clin Cancer Res',
    '29555182': 'Radiother Oncol',
    '29989858': 'J Clin Oncol',
    '30016391': 'Ann Oncol',
    '30142830': 'Medicine (Baltimore)',
    '30589048': 'J Cancer Res Ther',
    '30613964': 'Int J Cancer',
    '30619740': 'Front Oncol',
    '30655701': 'Cancer Manag Res',
    '30782977': 'Oncologist',
    '31150573': 'N Engl J Med',
    '31165410': 'Clin Transl Oncol',
    '31425966': 'Eur J Cancer',
    '31435974': 'Head Neck',
    '31626318': 'JAMA Netw Open',
    '32135648': 'Zhonghua Zhong Liu Za Zhi',
    '32150078': 'Medicine (Baltimore)',
    '32217076': 'Ann Oncol',
    '32375701': 'BMC Cancer',
    '32497261': 'Cancer',
    '32504593': 'Hematol Oncol Stem Cell Ther',
    '32700235': 'Eur Arch Otorhinolaryngol',
    '32713518': 'Curr Probl Cancer',
    '32721816': 'Oral Oncol',
    '32924198': 'Oncologist',
    '33489889': 'Front Oncol',
    '33508707': 'Oral Oncol',
    '33511908': 'Technol Cancer Res Treat',
    '33517538': 'Eur Arch Otorhinolaryngol',
    '33582249': 'Crit Rev Oncol Hematol',
    '33598731': 'Eur Arch Otorhinolaryngol',
    '33644916': 'Head Neck',
    '33665166': 'Front Oncol',
    '33692028': 'Clin Cancer Res',
    '33718193': 'Front Oncol',
    '33792110': 'Head Neck',
    '33812206': 'Am J Otolaryngol',
    '33832134': 'Medicine (Baltimore)',
    '33857411': 'Lancet Oncol',
    '33859690': 'J Oncol',
    '33955190': 'Cancer Med',
    '34111416': 'Lancet',
    '34259896': 'Eur Arch Otorhinolaryngol',
    '34410469': 'Eur Arch Otorhinolaryngol',
    '34425533': 'Oral Oncol',
    '34678878': 'Medicine (Baltimore)',
    '34862812': 'Head Neck',
    '34926289': 'Front Oncol',
    '34990291': 'J Clin Oncol',
    '35063882': 'Oral Oncol',
    '35303014': 'PLoS One',
    '35323856': 'JAMA Oncol',
    '35706809': 'Transl Cancer Res',
    '35709465': 'J Clin Oncol',
    '35767064': 'Eur Arch Otorhinolaryngol',
    '35965543': 'Front Oncol',
    '36060517': 'EClinicalMedicine',
    '36176397': 'Front Oncol',
    '36227615': 'JAMA Oncol',
    '36381335': 'Am J Cancer Res',
    '36980576': 'Cancers (Basel)',
    '37169301': 'Radiother Oncol',
    '37290468': 'Lancet Oncol',
    '37540921': 'Eur J Cancer',
    '37899875': 'Laryngoscope Investig Otolaryngol',
    '38329737': 'JAMA Oncol',
    '38374697': 'Cancer Res Treat',
    '38767105': 'Pak J Pharm Sci',
    '38823173': 'Oral Oncol',
    '39424840': 'Sci Rep',
    '39833074': 'Medicine (Baltimore)',
    '40233976': 'BMJ',
    '40261119': 'NEJM Evid',
    '40468367': 'Radiat Oncol',
    '40531520': 'JAMA Oncol',
    '40578185': 'Am J Otolaryngol',
    '40705321': 'JAMA Oncol',
    '40876971': 'Anticancer Res',
    '40904055': 'Head Neck',
    '40993812': 'Infect Agent Cancer',
    '41245547': 'EClinicalMedicine',
    '41426147': 'South Asian J Cancer',
    '41667463': 'Nat Commun',
    '41702154': 'Oral Oncol',
    '41813900': 'Nature',
    '41831793': 'Int J Radiat Oncol Biol Phys',
    '41917212': 'Br J Cancer',
    '42260486': 'BMC Oral Health',
    '42380630': 'Nat Cancer',
    '42436536': 'BMC Med',
    '42551128': 'Transl Oncol',
    '42604670': 'Radiother Oncol',
    '42640170': 'NEJM Evid',
    '42958105': 'BMC Cancer',
    '43072315': 'Am J Otolaryngol',
}

SEQ = "after:Sequential_Chemo_and_RT_vs._RT_alone"
IND = "after:Induction_chemo_plus_chemo-RT_vs_primary_chemo-RT"
ADJ = "after:Adjuvant_chemo_after_RT"


def C(p):
    """Full citation with links."""
    au, title, ref, first, year, doi = CITES[p]
    return f"{au}. {title}{'' if title[-1] in '.?!' else '.'} {ref}." + sp(PL(title, first, year, pmid=p, doi=doi)) + "."


def L(p):
    """Short citation for the compact lists: 'First author, Journal Year (PubMed)'."""
    au, title, ref, first, year, doi = CITES[p]
    j = JOUR[p]
    return f'{first}, {j} {year} (<a href="https://pubmed.ncbi.nlm.nih.gov/{p}/">PubMed</a>)'


def PA(p, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{p}/")


def FT(pmc, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/")


# ====================================================== chemotherapy then RT, without concurrent chemotherapy

SEQ_META = E("Meta-analyses of induction or adjuvant chemotherapy added to RT", "aggregate data, mostly trials from before concurrent chemoradiotherapy", [
    f"{L('23613477')}. Six induction trials (n=1,418) and five adjuvant trials (n=1,187). Induction: death HR 0.82 (95% CI 0.69-0.98), p=0.03, absolute gain 5.13% at 3 years; distant metastasis RR 0.69 (0.56-0.84); locoregional recurrence RR 0.90 (0.66-1.22), p=0.49. Adjuvant: fewer locoregional recurrences, RR 0.71 (0.53-0.96), p=0.03, but no gain in OS or distant metastasis.",
    f"{L('26506877')}. Five trials (n=1,277) of induction chemotherapy then RT vs RT: recurrence OR 0.65 and metastasis OR 0.61 (both p less than 0.05), without a significant difference in 5-year OS or DFS.",
    "The individual-patient-data analyses (MAC-NPC) covering these timings are described under Chemotherapy with radiation, above.",
], read=[PA("23613477", "PubMed abstract (OuYang)"), PA("26506877", "PubMed abstract (He)")], tags=[META, ABS])

SEQ_SMALL = E("Small randomised trials of how to give induction chemotherapy before RT alone", "scheduling and added drugs; one line per trial", [
    f"Weekly vs 3-weekly cisplatin/5-FU: {L('37169301')}. n=110, stage III-IV, 2015-2016; 10 weekly doses vs 3 three-weekly cycles, then the same IMRT. Primary endpoint acute toxicity of induction: grade 3-4 neutropenia 12.7% vs 40.0% (p=0.0012), mucositis 0% vs 14.6%, hyponatraemia 0% vs 16.4%. Complete response 83.6% vs 61.8% (p=0.0152); relapse 16.4% vs 33.3% (p=0.0402) after a median 67 months; PFS p=0.0709.",
    f"Chronomodulated vs flat cisplatin/5-FU: {L('23816561')}. n=125, stage III-IV; 2 cycles then conventional RT. Stomatitis during RT 38.1% vs 59.0% (p=0.020); 5-year OS 74.8% vs 82.1%, 5-year PFS 85.2% vs 86.9%; response not improved.",
    f"Chronomodulated vs routine cisplatin/5-FU/leucovorin: {L('30589048')}. n=60, phase II; RT 70 Gy. Response 96.7% vs 73.3% (p=0.011); 10-year OS 43.3% vs 33.3% (p=0.346); less leukopenia, thrombocytopenia and vomiting.",
    f"Endostar plus cisplatin/5-FU vs cisplatin/5-FU: {L('36381335')}. n=83, stage III-IVA, phase II; 1 induction cycle, IMRT, 3 adjuvant cycles. PFS HR 0.64 (95% CI 0.41-0.99), p=0.045; OS not different (p=0.374); median follow-up 69.7 months; grade 3-4 mucositis 29.3% vs 54.8% (p=0.019).",
], read=[PA("37169301", "PubMed (Zong)"), FT("PMC3845560", "PMC full text (Lin)"), PA("30589048", "PubMed (Gou)"), PA("36381335", "PubMed (Xu)")], tags=["Small randomised trials"])

# ====================================================== induction + CRT vs CRT

SUN = E("Sun Yat-sen TPF trial (China; NCT01245959) - long-term results", "TPF induction then chemoradiotherapy vs chemoradiotherapy alone, stage III-IVB except T3-4N0", [
    "Updates the 'China; 2016' entry below. Randomised phase III, 10 centres, March 2011 - August 2013; 480 patients aged 18-59 (241 vs 239). TPF: docetaxel 60 mg/m2 day 1, cisplatin 60 mg/m2 day 1, 5-FU 600 mg/m2/day days 1-5, every 3 weeks for 3 cycles. Both arms: IMRT with cisplatin 100 mg/m2 every 3 weeks x3. Primary endpoint: failure-free survival (FFS).",
    C("27686945") + " Long-term: " + C("30613964"),
    ("Outcomes (TPF vs none):", [
        "Median follow-up 45 months: 3-year FFS 80% (95% CI 75-85) vs 72% (66-78), HR 0.68 (0.48-0.97), p=0.034.",
        "Median follow-up 71.5 months: 5-year FFS 77.4% vs 66.4% (p=0.019), OS 85.6% vs 77.7% (p=0.042), distant FFS 88% vs 79.8% (p=0.030), locoregional FFS 90.7% vs 83.8% (p=0.044).",
        "Post hoc, the FFS benefit was seen mainly in N1, stage IVA, LDH 170 U/l or more, or EBV DNA 6,000 copies/mL or more.",
    ]),
    "Toxicity: grade 3-4 neutropenia 42% vs 7%, leukopenia 41% vs 17%, stomatitis 41% vs 35%; late grade 3-4 toxicity 8.8% vs 9.2%.",
    "Conclusion: TPF before chemoradiotherapy improved FFS, distant and locoregional control and OS without a marked rise in late toxicity.",
], read=[PA("27686945", "PubMed abstract (2016)"), PA("30613964", "PubMed abstract (2019)")], tags=[ABS])

ZHANG = E("Gemcitabine-cisplatin trial (China; NCT01872962) - primary and final OS results", "GP induction then chemoradiotherapy vs chemoradiotherapy alone", [
    "Randomised phase III, multicentre; 480 patients (242 vs 238). GP: gemcitabine 1 g/m2 days 1 and 8 plus cisplatin 80 mg/m2 day 1, every 3 weeks for 3 cycles. Both arms: IMRT with cisplatin 100 mg/m2 every 3 weeks x3. Primary endpoint: recurrence-free survival (RFS).",
    C("31150573") + " Final OS: " + C("35709465"),
    ("Outcomes (GP vs none):", [
        "Median follow-up 42.7 months: 3-year RFS 85.3% vs 76.5%, HR 0.51 (95% CI 0.34-0.77), p=0.001; 3-year OS 94.6% vs 90.3%, HR 0.43 (0.24-0.77).",
        "Median follow-up 69.8 months: 5-year OS 87.9% vs 78.8%, HR 0.51 (0.34-0.78), p=0.001.",
        "5-year OS by response to induction: complete 100%, partial 88.4%, stable or progressive disease 61.5% (p=0.005).",
        "With pretreatment EBV DNA below 4,000 copies/mL there was no visible benefit: 5-year OS 90.6% vs 91.4%, p=0.77.",
    ]),
    "Toxicity: 96.7% completed 3 induction cycles; acute grade 3-4 events 75.7% vs 55.7% (more neutropenia, thrombocytopenia, anaemia, nausea and vomiting); late toxicity of grade 3 or higher 11.3% vs 11.4%.",
    "Conclusion: GP induction improved RFS and OS without more late toxicity; response to induction and EBV DNA may help select patients.",
], read=[PA("31150573", "PubMed abstract (2019)"), PA("35709465", "PubMed abstract (2022)")], tags=[ABS])

CAO = E("Cisplatin-5-FU (PF) trial (China)", "PF induction then chemoradiotherapy vs chemoradiotherapy alone, stage III-IVB except T3N0-1", [
    "Randomised phase III, multicentre; 476 patients (238 vs 238). PF: cisplatin 80 mg/m2 day 1 plus 5-FU 800 mg/m2/day days 1-5, every 3 weeks for only 2 cycles. Both arms: RT with cisplatin 80 mg/m2 every 3 weeks. Primary endpoints: DFS and distant metastasis-free survival (DMFS).",
    C("28214653") + " Long-term: " + C("31425966") + " Quality of life: " + C("34425533"),
    ("Outcomes (PF vs none):", [
        "3 years: DFS 82.0% vs 74.1% (p=0.028), DMFS 86.0% vs 82.0% (p=0.056), OS 88.2% vs 88.5% (p=0.815).",
        "Median follow-up 82.6 months: 5-year DFS 73.4% (95% CI 67.7-79.1) vs 63.1% (56.8-69.4), p=0.007; DMFS 82.8% vs 73.1%, p=0.014; OS 80.8% vs 76.8%, p=0.040.",
        "Quality of life (228 patients): better role, cognitive and social function, fatigue, pain, sticky saliva and weight loss after induction; worse for 'senses problems'.",
    ]),
    "Toxicity: grade 3-4 neutropenia 16.0% during induction; more grade 3-4 toxicity during chemoradiotherapy (p less than 0.001). Late eye damage 9.7% vs 16.4% (p=0.029).",
    "Conclusion: 2 cycles of PF gave long-term DFS, DMFS and OS benefits.",
], read=[PA("28214653", "PubMed (2017)"), PA("31425966", "PubMed (2019)"), PA("34425533", "PubMed (QoL 2021)")], tags=[ABS])

XIE = E("Four cycles of docetaxel-cisplatin in N2-3 disease (China; NCT02512315)", "TP x4 then chemoradiotherapy vs chemoradiotherapy alone, T1-4 N2-3 M0", [
    "Randomised phase III, 6 centres, February 2016 - February 2019; 186 patients aged up to 70 (93 vs 93); N3 in 26% vs 24%. TP: docetaxel 75 mg/m2 day 1 plus cisplatin 37.5 mg/m2 days 2-3, every 3 weeks; cycles 3 and 4 only after partial or complete response. Both arms: weekly cisplatin 40 mg/m2 with IMRT, primary 66-72 Gy, nodes 60-66 Gy, high-risk volume 60 Gy and low-risk volume 50-54 Gy in 30-33 fractions. Co-primary endpoints: 5-year DMFS and OS.",
    C("40233976"),
    ("Outcomes (TP vs none), median follow-up 76.9 months:", [
        "5-year DMFS 91.3% (95% CI 85.4-97.2) vs 78.2% (69.8-86.6), HR 0.41 (0.19-0.87), p=0.02.",
        "5-year OS 90.3% (84.2-96.4) vs 82.6% (75.0-90.2), HR 0.38 (0.18-0.82), p=0.01.",
        "5-year locoregional relapse-free survival 91.1% vs 76.7%, HR 0.41 (0.19-0.90); DFS 81.7% vs 63.4%, HR 0.46 (0.26-0.80), p=0.005.",
    ]),
    "Compliance: 84% completed 4 cycles. Median concurrent cisplatin fell to 160 vs 240 mg/m2 (p less than 0.001); median RT dose was the same (70.1 vs 70.4 Gy).",
    "Toxicity: grade 3-4 acute toxicity 65% vs 51% (p=0.05), mainly neutropenia 47% vs 11%; grade 3 late toxicity 4% vs 9% (p=0.19).",
    "Conclusion: four cycles of TP lowered distant metastasis and improved survival in N2-3 disease. The control arm had no induction, so the trial does not show that 4 cycles are better than 3.",
], read=[FT("PMC11997745")])

HONG = E("TCOG 1303 (Taiwan; NCT00201396)", "MEPFL induction then chemoradiotherapy vs chemoradiotherapy alone, stage IVA-IVB", [
    "Randomised phase III, 11 centres; 479 patients (239 vs 240). MEPFL: mitomycin C, epirubicin, cisplatin and 5-FU/leucovorin, 3 cycles. Both arms: weekly cisplatin 30 mg/m2 with RT 1.8-2.2 Gy per fraction to 70 Gy or more to the primary and 66-70 Gy to involved neck. Primary endpoint: DFS.",
    C("30016391"),
    "Outcomes, median follow-up 72.0 months: 5-year DFS 61% vs 50%, HR 0.739 (95% CI 0.565-0.965), p=0.0264; OS not improved.",
    "Toxicity of induction: leukopenia grade 3 47% and grade 4 12%; thrombocytopenia grade 3 24% and grade 4 3%. Weekly cisplatin was stopped more often after induction.",
    "Conclusion: MEPFL improved DFS but not OS in stage IVA-IVB disease.",
], read=[PA("30016391")], tags=[ABS])

GORTEC = E("GORTEC 2006-02", "TPF induction then chemoradiotherapy vs chemoradiotherapy alone, WHO type 2-3", [
    "Randomised phase III; 83 patients. TPF: docetaxel 75 mg/m2 day 1, cisplatin 75 mg/m2 day 1, 5-FU 750 mg/m2/day days 1-5, 3 cycles. Both arms: RT 70 Gy in 7 weeks with weekly cisplatin 40 mg/m2.",
    C("29236943"),
    "Outcomes (TPF vs none), median follow-up 43.1 months: 3-year PFS 73.9% vs 57.2%, HR 0.44 (95% CI 0.20-0.97), p=0.042; 3-year OS 86.3% vs 68.9%, HR 0.40 (0.15-1.04), p=0.05.",
    "Toxicity: 95% received 3 cycles; grade 3-4 toxicity and compliance during cisplatin-RT did not differ.",
    "Conclusion: TPF improved PFS and was well tolerated; the authors ask for confirmation, as the trial is small.",
], read=[PA("29236943")], tags=[ABS])

NEG = E("Trials without a benefit from induction", "taxane-containing triplets then chemoradiotherapy vs chemoradiotherapy alone", [
    ("NCC0901 (Singapore), randomised phase II/III, 2004-2012; 172 analysed (86 vs 86):", [
        C("25832687"),
        "Gemcitabine 1,000 mg/m2, carboplatin AUC 2.5 and paclitaxel 70 mg/m2 days 1 and 8 every 21 days x3, then RT 69.96 Gy with weekly cisplatin 40 mg/m2. 3-year OS 94.3% vs 92.3%, HR 1.05 (one-sided p=0.494); DFS HR 0.77 (95% CI 0.44-1.35); distant metastasis-free survival HR 0.80 (0.38-1.67).",
        "Grade 3-4 leukopenia 52% vs 37%, neutropenia 24% vs 12%; concurrent cisplatin dose intensity significantly lower after induction; global quality of life similar.",
    ]),
    ("Hellenic Cooperative Oncology Group, randomised phase II; 141 eligible patients (72 vs 69):", [
        C("21525406"),
        "Cisplatin 75 mg/m2, epirubicin 75 mg/m2 and paclitaxel 175 mg/m2 every 3 weeks x3, then RT 70 Gy with weekly cisplatin 40 mg/m2. 86% received 3 cycles. Complete response, 3-year PFS and 3-year OS were very similar in the two arms (figures not in the abstract).",
    ]),
], read=[PA("25832687", "PubMed (NCC0901)"), PA("21525406", "PubMed (HeCOG)")], tags=[ABS])

# ------------------------------------------------------ meta-analyses

IPD = E("Pooled individual patient data of four endemic-area trials", "induction plus chemoradiotherapy vs chemoradiotherapy alone", [
    "Four randomised trials, 1,193 patients, median follow-up 5.0 years. Primary endpoint: PFS.",
    C("29431618"),
    "PFS HR 0.70 (95% CI 0.56-0.86), p=0.0009, absolute gain 9.3% at 5 years; OS HR 0.75 (0.57-0.99), p=0.04; distant failure HR 0.68 (0.51-0.90), p=0.008; locoregional control HR 0.70 (0.48-1.01), p=0.06. No heterogeneity between trials and no interaction with patient characteristics.",
    "Conclusion: induction improves PFS and OS, mostly through better distant control. No significant difference between regimens in a supplementary network analysis. The larger MAC-NPC individual-patient-data network is under Chemotherapy with radiation.",
], read=[PA("29431618")], tags=[META, "Individual patient data", ABS])

JNO = E("Zhang et al. 2019", "induction or adjuvant chemotherapy added to chemoradiotherapy, with trial sequential analysis", [
    "28 randomised trials, 8,036 patients, search to June 2019.",
    C("31626318"),
    ("Outcomes:", [
        "Adding induction: OS HR 0.84 (95% CI 0.74-0.95), PFS 0.73 (0.64-0.84), distant metastasis-free survival 0.67 (0.59-0.78), locoregional recurrence-free survival 0.74 (0.64-0.85).",
        "Adding adjuvant: OS HR 0.98 (0.78-1.23), PFS 0.86 (0.70-1.07), distant metastasis-free survival 0.84 (0.64-1.10), locoregional recurrence-free survival 0.80 (0.59-1.09).",
    ]),
    "Conclusion: the evidence was judged conclusive for induction and not for adjuvant chemotherapy (before the capecitabine and gemcitabine-cisplatin adjuvant trials below).",
], read=[PA("31626318")], tags=[META, ABS])

MANE = E("Mané et al. 2021", "induction plus chemoradiotherapy vs chemoradiotherapy, with compliance and toxicity", [
    "8 randomised trials, 2,384 patients, 69% with N2-N3 disease.",
    C("32924198"),
    "OS HR 0.680 (95% CI 0.511-0.905), PFS HR 0.657 (0.568-0.760). A median of 92% received all induction cycles and RT completion was the same (96% vs 95%), but all planned concurrent chemotherapy was given to only 28% after induction vs 61% without (p=0.003).",
    "Conclusion: a survival benefit despite more acute toxicity and less concurrent chemotherapy.",
], read=[PA("32924198")], tags=[META, ABS])

OTHER_IC = E("Other aggregate-data meta-analyses", "induction plus chemoradiotherapy vs chemoradiotherapy (mostly the same trials)", [
    f"{L('37899875')}: 12 studies, 3,711 patients; significant benefit in OS, PFS, distant and locoregional control (no pooled figures in the abstract).",
    f"{L('36176397')}: 11 trials, 3,345 patients; at 3 years PFS HR 0.66, OS HR 0.64, metastasis-free survival HR 0.58, local recurrence-free survival HR 0.69 (all p less than 0.05); 5-year OS HR 0.84 (p more than 0.05).",
    f"{L('35767064')}: 8 studies, 2,382 patients; PFS HR 0.68 (95% CI 0.59-0.79), OS HR 0.72 (0.61-0.86).",
    f"{L('35706809')}: 13 studies (only 2 randomised), 7,197 patients; OS HR 0.82 (0.73-0.92), PFS HR 0.87 (0.78-0.96).",
    f"{L('33812206')}: 7 trials, 2,628 patients; OS HR 0.75 (0.63-0.89), distant metastasis-free survival HR 0.65 (0.54-0.78).",
    f"{L('33511908')}: 7 trials, 2,319 patients; OS HR 0.75 (0.63-0.89), PFS HR 0.69 (0.60-0.80); with weekly cisplatin only PFS and locoregional control improved.",
    f"{L('32700235')}: 7 trials, 2,233 patients; OS HR 0.61 (0.45-0.83), PFS HR 0.65 (0.55-0.75).",
    f"{L('32375701')}: 7 trials, 2,311 patients; 5-year death HR 0.77 (0.62-0.94), progression HR 0.70 (0.58-0.83).",
    f"{L('33489889')}: 12 trials; PFS HR 0.68 (0.60-0.76), OS HR 0.67 (0.54-0.80); absolute 5-year OS gain 8.95%.",
    f"{L('32150078')}: 10 trials, 2,280 patients; OS HR 0.70 (0.56-0.87), PFS HR 0.75 (0.65-0.87).",
    f"{L('30782977')}: 10 trials (with or without concurrent chemotherapy), 2,627 patients; OS HR 0.68 (0.56-0.80), PFS HR 0.70 (0.61-0.79); absolute 5-year OS gain 8.47%.",
    f"{L('29555182')}: 6 trials and 5 observational studies, 2,802 patients; in the trials OS HR 0.77 (0.60-0.98), PFS HR 0.69 (0.57-0.84).",
    f"{L('27356743')}: 9 trials, 2,215 patients; PFS HR 0.68 (0.56-0.81), OS HR 0.64 (0.49-0.84).",
    f"{L('26050095')}: 4 trials, 798 patients; PFS HR 0.66 (0.49-0.90), OS HR 0.52 (0.21-1.29).",
    f"{L('23534786')}: 11 trials, 1,096 patients; 3-year OS RR 0.99 (0.72-1.36), 3-year PFS RR 0.37 (0.20-0.69).",
    f"{L('33644916')}: 14 propensity-matched studies, 4,086 patients; induction OS HR 0.76 (0.64-0.91); adjuvant chemotherapy no gain.",
], tags=[META, ABS])

NMA_SEQ = E("Network meta-analyses of the sequence", "induction plus chemoradiotherapy (IC-CRT), chemoradiotherapy plus adjuvant (CRT-AC), chemoradiotherapy (CRT), RT", [
    f"{L('40578185')}: 46 studies, 15,667 patients, including anti-EGFR arms; IC-CRT plus anti-EGFR vs CRT-AC OS HR 0.52 (0.33-0.83); induction then RT alone had the fewest grade 3-4 adverse effects.",
    f"{L('35303014')}: IC-CRT vs CRT, 5-year FFS OR 1.63 (95% CrI 1.16-2.29), OS OR 1.35 (0.92-2.00).",
    f"{L('33598731')}: 15 trials, 6,182 patients; IC-CRT vs CRT OS HR 0.75 (0.63-0.89); CRT-AC not better than CRT; no significant difference between IC-CRT and induction then RT.",
    f"{L('33517538')}: 8 trials; induction then RT ranked similar to CRT for survival and less toxic.",
    f"{L('30655701')}: 15 trials, 4,067 patients; IC-CRT vs CRT distant failure-free survival HR 0.67 (0.53-0.86); CRT-AC vs CRT OS HR 0.82 (0.67-1.00); no difference between IC-CRT and CRT-AC.",
    f"{L('30619740')}: 12 trials, 3,248 patients; IC-CRT vs CRT OS HR 0.69 (0.51-0.92); IC-CRT vs CRT-AC not different.",
    f"{L('29187906')}: 27 trials, 7,940 patients; in the IMRT era IC-CRT vs CRT OS HR 0.65 (0.47-0.91), vs CRT-AC 0.61 (0.45-0.82).",
    f"{L('28418901')}: 52 studies, 10,081 patients; CRT, CRT-AC and IC-CRT ranked together as best.",
    f"{L('26793000')}: 11 trials, 2,626 patients; IC-CRT vs CRT OS HR 0.67 (95% CrI 0.32-1.18); CRT-AC vs CRT 0.99 (0.64-1.43).",
    f"{L('26284140')}: 9 trials, 1,988 patients; IC-CRT vs CRT distant metastasis RR 0.54 (0.27-0.94), OS HR 0.73 (0.40-1.23).",
    f"{L('26044925')}: 25 trials, 5,576 patients; CRT-AC vs CRT OS HR 0.98 (0.71-1.34); IC-CRT vs CRT 1.03 (0.69-1.47).",
    f"{L('34926289')}: IC-CRT vs CRT-AC directly, 6 studies including a matched cohort, 1,935 patients; OS HR 0.90 (0.63-1.29), PFS HR 1.07 (0.87-1.33).",
], tags=[META, ABS])

# ------------------------------------------------------ regimen

TPC = E("TPC vs PF (China; NCT02940925)", "paclitaxel-cisplatin-capecitabine vs cisplatin-5-FU induction, T4N0-2 or any T N3 (stage IVA-IVB)", [
    "Randomised phase III, 4 hospitals, October 2016 - August 2019; 238 patients (118 vs 120), 2 cycles in both arms, then chemoradiotherapy. TPC: paclitaxel 150 mg/m2 and cisplatin 60 mg/m2 day 1, capecitabine 1,000 mg/m2 twice daily days 1-14. PF: cisplatin 100 mg/m2 day 1, 5-FU 800 mg/m2/day days 1-5. Primary endpoint: FFS.",
    C("35323856") + " 5-year results: " + C("42640170"),
    ("Outcomes (TPC vs PF):", [
        "Median follow-up 48.4 months: 3-year FFS 83.5% vs 68.9%, HR 0.47 (95% CI 0.28-0.79), p=0.004.",
        "Median follow-up 89.1 months: 5-year FFS 77.6% vs 62.9%, HR 0.52 (0.34-0.82); distant metastasis-free survival 87.8% vs 78.8%, HR 0.51 (0.28-0.95); locoregional relapse-free survival 92.0% vs 82.1%, HR 0.43 (0.21-0.88); OS 89.6% vs 82.2%, HR 0.51 (0.27-0.95).",
    ]),
    "Toxicity: acute grade 3-4 events 57.6% vs 65.8%; late 13.6% vs 17.9%; one treatment-related death with PF.",
    "Conclusion: two cycles of TPC gave better FFS than PF in high-risk disease, with an OS advantage at longer follow-up.",
], read=[PA("35323856", "PubMed abstract (2022)"), PA("42640170", "PubMed abstract (2026)")], tags=[ABS])

TPTPF = E("TP vs TPF (China; ChiCTR1800016337)", "docetaxel-cisplatin vs docetaxel-cisplatin-5-FU induction, stage III-IVA except T3-4N0", [
    "Randomised phase III non-inferiority trial (margin 10%), 6 centres, June 2018 - October 2021; 361 patients (181 vs 180); stopped early at an interim analysis with 43 of 142 planned events. TP: docetaxel 75 and cisplatin 75 mg/m2 day 1. TPF: docetaxel 60, cisplatin 60 mg/m2 day 1, 5-FU 600 mg/m2/day days 1-5. Both x3, then IMRT with cisplatin 80-100 mg/m2 every 3 weeks x2-3. Primary endpoint: FFS.",
    C("36060517"),
    "Outcomes (TP vs TPF), median follow-up 25.1 months: 2-year FFS 91.3% vs 82.4%, HR 0.504 (95% CI 0.269-0.943), p=0.029; 2-year OS 99.2% vs 96.3%, HR 0.309 (0.084-1.141).",
    "Toxicity during induction: grade 3-4 neutropenia 14.0% vs 24.3% (p=0.014); febrile neutropenia 1.1% vs 4.5% (p=0.053).",
    "Conclusion: TP was not inferior to TPF and less toxic. Caution: short follow-up, few events, more stage IVA (51.1% vs 39.2%) in the TPF arm, and some printed confidence limits in the paper do not contain their estimate.",
], read=[FT("PMC9433608")])

JIN19 = E("TPF vs PF (China; NCT01536223)", "docetaxel-cisplatin-5-FU vs cisplatin-5-FU induction, stage III-IV M0", [
    "Randomised trial, Zhejiang; 276 patients in the results (138 vs 138; the abstract gives 278). TPF: docetaxel 75 and cisplatin 75 mg/m2, 5-FU 600 mg/m2/day x4 days. PF: cisplatin 100 mg/m2, 5-FU 800 mg/m2/day x5 days. Both x3, then IMRT 69-70.4 Gy in 30-32 fractions with cisplatin 80 mg/m2 every 3 weeks.",
    "Jin T, Qin WF, Jiang F, et al. Cisplatin and fluorouracil induction chemotherapy with or without docetaxel in locoregionally advanced nasopharyngeal carcinoma. Transl Oncol 2019;12(4):633-639."
    + sp(PL("Cisplatin and Fluorouracil Induction Chemotherapy With or Without Docetaxel in Locoregionally Advanced Nasopharyngeal Carcinoma", "Jin", 2019, pmid="30797141", doi="10.1016/j.tranon.2019.01.002")),
    "Outcomes (TPF vs PF), median follow-up 36 months: 3-year PFS 84.5% vs 77.9%, p=0.380; 3-year OS 91.1% in both arms, p=0.821.",
    "Toxicity during induction: grade 3-4 neutropenia 63.8% vs 28.3%, febrile neutropenia 10.1% vs 2.9%, treatment delays 33.3% vs 18.1%.",
    "Conclusion: no PFS or OS gain from adding docetaxel, with more toxicity; the planned sample size was not reached.",
], read=[FT("PMC6383173")])

LOBA = E("Lobaplatin vs cisplatin (China; ChiCTR-TRC-13003285) - final 10-year results", "lobaplatin-based vs cisplatin-based induction and concurrent chemotherapy, stage III-IVB", [
    "Randomised phase III non-inferiority trial (margin 10%), 5 hospitals, June 2013 - June 2015; 502 patients (252 vs 250). Induction 2 cycles: lobaplatin 30 mg/m2 or cisplatin 100 mg/m2, each with 5-FU 800 mg/m2/day x5 days; then 2 concurrent cycles of the same platinum. IMRT 68-70 Gy to the primary, 62-68 Gy to nodes, 60 Gy and 54 Gy to high- and low-risk volumes in 30-32 fractions. Primary endpoint: 5-year PFS.",
    C("33857411") + " Final analysis: " + C("41667463"),
    ("Outcomes (lobaplatin vs cisplatin):", [
        "Median follow-up 75.3 months: 5-year PFS 75.0% vs 75.5%, HR 0.98 (95% CI 0.69-1.39), difference 0.5% (-7.1 to 8.1), non-inferiority p=0.0070.",
        "Median follow-up 10.6 years: 10-year PFS 70.7% vs 71.9%, HR 1.02 (0.72-1.43), difference 1.2% (-6.7 to 9.1), non-inferiority p=0.015; OS, locoregional and distant control not different.",
    ]),
    "Toxicity: acute grade 3-4 leukopenia 16% vs 23%, neutropenia 10% vs 24%, mucositis 41% vs 40%. Late (any grade): deafness or otitis 41.3% vs 55.4%, peripheral neuropathy 6.7% vs 11.6%, nephrotoxicity 2.8% vs 12.8%.",
    "Conclusion: lobaplatin is an alternative to cisplatin with similar 10-year control and less ear, nerve and kidney toxicity.",
], read=[PA("33857411", "PubMed abstract (2021)"), FT("PMC13002903", "PMC full text (2026)")])

REG_SMALL = E("Smaller randomised trials of induction regimens", "one line per trial", [
    f"GP vs TPF: {L('38767105')}. Pakistan, n=68 (32 vs 36), RT 70 Gy with cisplatin; complete response 23/32 vs 16/36 at 8 weeks; no survival data. The only randomised GP vs TPF comparison found in non-metastatic disease.",
    f"TPF vs PF in children and adolescents: {L('26666649')}. International phase II, n=75 (50 vs 25), under 21 years; complete response 1 patient vs none, partial response 76.0% vs 80.0%; 3-year OS 85.7% vs 78.0%; no difference in efficacy.",
    f"Vinorelbine-cisplatin vs TP: {L('24314223')}. n=146, 2 cycles; 3-year OS 84.2% vs 82.9%, DFS 71.1% vs 74.3%; more leukopenia, anaemia and mucositis with TP.",
    f"Docetaxel-carboplatin vs 5-FU-carboplatin: {L('20109340')}. n=58; similar response and 1-year survival; grade 3-4 neutropenia 72.4% vs 37.9%.",
    f"TP vs PF: {L('17697552')}. 20 vs 20 (PF controls picked at random from an earlier group, so not a true randomised trial); similar response.",
    f"TP induction, then TP vs cisplatin with RT: {L('19619443')}. n=57, T3-4N2-3; similar complete response, more grade 3-4 leukopenia with concurrent TP.",
    f"Nedaplatin-5-FU vs cisplatin-5-FU: {L('21575465')}. n=100, 2 cycles; response 86.0% vs 84.0%; nausea and vomiting 56.0% vs 88.0%.",
    f"Chronomodulated vs conventional TPF: {L('32135648')}. n=160, 2 cycles then cisplatin-IMRT; 3-year OS 80.3% vs 81.2%, PFS 71.2% vs 73.9%; less hearing loss (22.72% vs 39.13%), dysphagia and neck fibrosis.",
    f"Chronomodulated vs conventional TPF: {L('26813432')}. n=70, phase II; partial response after induction 80.6% vs 50.0% (p=0.009); fewer side effects.",
    f"Low-dose RT added to TP: {L('32504593')}. Saudi Arabia, phase II-III, n=108; 0.5 Gy twice daily for 2 days with each of 2 cycles; 3-year OS 94% vs 93%, locoregional control 84.8% vs 87.5%, distant metastasis-free survival 84.1% vs 91.6%; no benefit.",
    f"Low-dose RT to bulky nodes added to induction: {L('41702154')}. Phase II, n=82, high-risk N2-3; 0.5 Gy twice daily for 2 days per cycle x3; response 100% vs 85.4% (p=0.03); 2-year PFS 87.6% vs 71.9% (p=0.17).",
], tags=["Small randomised trials", ABS])

REG_META = E("Meta-analyses comparing induction regimens", "mostly indirect comparisons, so rankings are weak evidence", [
    f"{L('43072315')}: network of 15 trials, 5,160 patients, 14 regimens including PD-1 inhibitors (search to July 2026). Chemotherapy arms: TP best for OS vs chemoradiotherapy, HR 0.21 (95% CI 0.09-0.50), ranking uncertain in sensitivity analysis; TPC best for locoregional control, HR 0.30 (0.11-0.76).",
    f"{L('38823173')}: network of 10 trials plus cost model; TPC and TP ranked highest; TP judged most cost-effective.",
    f"{L('35767064')}: network of 8 studies, 2,382 patients; GP favoured for PFS, OS and distant control, with the best compliance.",
    f"{L('34862812')}: network; GP most favourable for OS, TPF second for OS with the most grade 3 or higher toxicity.",
    f"{L('33718193')}: network of 9 trials, 2,705 patients. OS HR vs chemoradiotherapy: TP 0.24 (0.08-0.73), GP 0.43 (0.24-0.77), cisplatin-capecitabine 0.54 (0.27-1.09).",
    f"{L('33582249')}: network of 8 trials, 2,362 patients; OS benefit from platinum doublets with docetaxel or gemcitabine.",
    f"{L('33792110')}: network; no significant survival difference among four regimens; concurrent chemotherapy completed less often after GP.",
    f"{L('30142830')}: network of 31 trials, 4,062 patients; no single best regimen across endpoints.",
    f"{L('34259896')}: GP vs other regimens, 7 studies; OS HR 0.64 (p=0.08), PFS HR 0.71 (p=0.09); more thrombocytopenia with GP.",
    f"{L('34410469')}: GP-containing treatment, 5 studies, 1,286 patients; OS HR 0.57 (0.45-0.73), DFS HR 0.56 (0.47-0.66).",
    f"{L('33832134')}: gemcitabine-based induction, 2 trials and 5 observational studies, 1,680 patients; vs chemoradiotherapy alone (trials) OS HR 0.47 (0.28-0.80); vs taxane-based (observational) OS HR 0.52 (0.31-0.88).",
    f"{L('39833074')}: TPF vs PF, 3 studies, 2,482 patients; PFS HR 0.84 (0.73-0.96), OS HR 0.83 (0.71-0.97); grade 3-4 neutropenia RR 2.08 (1.84-2.36).",
    f"{L('31165410')}: TPF, 5 studies, 4,223 patients; vs chemoradiotherapy alone OS HR 0.54 (0.35-0.84); vs doublets OS HR 0.74 (0.62-0.87).",
    f"{L('34678878')}: TPF vs none, 5 studies, 759 patients; OS HR 0.53 (0.35-0.81), PFS HR 0.63 (0.46-0.86).",
    f"{L('41426147')}: low- vs high-dose TPF, 6 studies, 509 patients; OS HR 0.50 (0.33-0.76), PFS HR 0.45 (0.16-1.25).",
    f"{L('26604792')}: taxane- vs non-taxane-containing, 12 Chinese trials, 835 patients; better response at the primary (OR 4.57, 1.14-18.30), no difference in 1-year survival.",
    f"{L('33508707')}: pooled data of two prospective Hong Kong studies, 278 patients (GP 84, PF 94, PX 100), median follow-up 80 months; no difference in survival; fewer severe toxicities with GP.",
    f"{L('35965543')}: 36 prospective trials, single- and multi-arm, 5,389 patients; pooled 5-year OS 81% and FFS 73%; grade 3 or higher neutropenia 27% during induction.",
], tags=[META, ABS])

CYCLES = E("How many cycles: 2, 3 or 4?", "no randomised comparison of cycle numbers was found; retrospective series, mostly propensity-matched, with conflicting results", [
    f"2 vs 3 cycles: {L('42958105')}. 81 matched pairs; 5-year OS 88.1% vs 80.4% (p=0.21), PFS 73.4% vs 79.7% (p=0.4); more grade 3-4 toxicity with 3 cycles, during chemoradiotherapy.",
    f"2 vs 3 cycles by EBV DNA after cycle 2: {L('41831793')}. 794 patients plus 448 for validation. Undetectable: FFS 87.3% vs 83.8% (p=0.647). Detectable and stage IVA: 5-year FFS 56.8% vs 74.0% (p=0.013) in favour of 3 cycles; no difference in stage III.",
    f"2 vs 3 cycles by EBV DNA clearance after cycle 1: {L('41917212')}. 1,590 patients. Low risk: 5-year PFS 76.0% vs 85.2% (p=0.024) in favour of 3 cycles; high risk: 61.0% vs 63.2% (p=0.960).",
    f"2-3 vs 4 cycles: {L('40468367')}. 446 matched patients; 4 cycles better only in stage IVA with EBV DNA 4,000 copies/mL or more (5-year OS 70.4% with 4 vs 54.7% with 2-3 cycles, p=0.036); more grade 3-4 neutropenia with 4 (24.6% vs 15.5%).",
    f"3 vs 4 cycles in N3 disease: {L('39424840')}. 99 matched pairs; better survival with 4 cycles when EBV DNA was 7,800 copies/mL or more, no difference below it.",
], read=[PA("42958105", "PubMed (Xie)"), PA("41831793", "PubMed (Ji)"), PA("41917212", "PubMed (Guo)"), PA("40468367", "PubMed (Cai)"), PA("39424840", "PubMed (Weng)")], tags=[RETRO, ABS])

# ------------------------------------------------------ omission of concurrent chemotherapy

DAI = E("TPF then RT vs TPF then chemoradiotherapy (China; NCT02434614)", "omitting concurrent cisplatin after induction, stage III-IVB", [
    "Randomised phase III non-inferiority trial (margin 10% in 3-year PFS), 5 hospitals, April 2015 - March 2018; 383 patients (193 vs 190). Both arms: docetaxel 60 and cisplatin 60 mg/m2 day 1, 5-FU 600 mg/m2/day days 1-5, x3; then RT alone or RT with weekly cisplatin 30 mg/m2.",
    C("38329737") + " A correction was published in the same journal (2024;10(4):541).",
    "Outcomes (RT vs chemoradiotherapy), median follow-up 76 months: 3-year PFS 76.2% vs 76.8%, difference 0.6% (95% CI -7.9 to 9.1), non-inferiority p=0.01; HR 0.92 (0.65-1.32). 3-year OS 86.0% vs 86.8%; distant metastasis-free survival 83.7% vs 85.1%; locoregional FFS 91.3% vs 88.5%.",
    "Toxicity: grade 3-4 acute 54% vs 73%; mucositis 11% vs 18%, leukopenia 21% vs 36%, vomiting 11% vs 19%; no difference in late toxicity.",
    "Conclusion: RT alone after TPF was not inferior to chemoradiotherapy and less toxic.",
], read=[PA("38329737"), FT("PMC10853870")])

XUE = E("Sequential GP-RT-GP vs GP then chemoradiotherapy (China; NCT03366415)", "replacing concurrent cisplatin by adjuvant GP, stage III-IVA", [
    "Randomised phase III non-inferiority trial (margin 10%, HR below 1.6), 6 centres, January 2018 - September 2021; 420 patients (210 vs 210). GP: gemcitabine 1,000 mg/m2 days 1 and 8, cisplatin 25 mg/m2 days 1-3, every 3 weeks. Experimental: GP x2, RT alone, GP x2. Control: GP x2, RT with weekly cisplatin 30 mg/m2. Co-primary endpoints: 3-year FFS and grade 3 or higher mucositis during RT.",
    C("40705321") + " A correction was published in the same journal (2025;11(9):1099).",
    "Outcomes (sequential vs concurrent), median follow-up 50 months: 3-year FFS 83.7% (95% CI 78.6-88.8) vs 79.5% (74.0-85.0), HR 0.77 (0.50-1.19), p=0.24.",
    "Toxicity: grade 3 or higher mucositis 29.0% vs 41.9% (p less than 0.001), nausea 9.5% vs 18.1%, vomiting 3.8% vs 9.5%; late toxicity not different.",
    "Conclusion: sequential treatment was not inferior in FFS and caused less severe acute non-haematological toxicity.",
], read=[PA("40705321")], tags=[ABS])

HUANG25 = E("GP then IMRT vs chemoradiotherapy without induction (China; NCT02460887)", "T1-4N2-3 or T3-4N0-1", [
    "Randomised phase III non-inferiority trial (HR margin 2.12, absolute margin 10 percentage points); 249 patients (124 vs 125). Gemcitabine 1,000 mg/m2 and cisplatin 80 mg/m2 for 2 cycles then IMRT alone, vs IMRT with weekly cisplatin 40 mg/m2 up to 7 cycles. Primary endpoint: 2-year FFS.",
    C("40261119"),
    "Outcomes, median follow-up 60 months: 2-year FFS 90.2% vs 86.3%, HR 0.636 (95% CI 0.267-1.514), difference 3.9 points (-5.2 to 13.0).",
    "Toxicity: grade 3 or higher adverse events 47.5% vs 61.5% (p=0.029); better quality of life with induction (global health, fatigue, nausea, pain, appetite, social and cognitive function).",
    "Conclusion: GP then IMRT alone was not inferior to chemoradiotherapy at 2 years. The comparator had no induction, which is now standard.",
], read=[PA("40261119"), ("HemOnc.org (NCT number)", "https://hemonc.org/wiki/Nasopharyngeal_carcinoma")], tags=[ABS])

JIN26 = E("RT vs chemoradiotherapy in responders to induction (China; NCT03015727)", "complete or partial response after 3 cycles, T3-4 and/or N2-3", [
    "Randomised phase III non-inferiority trial (margin 10%), 7 hospitals, December 2016 - May 2023; closed early for slow accrual at 220 of 440 planned (109 vs 111). IMRT 69.96 Gy in 2.12 Gy fractions, alone or with 2 cycles of cisplatin 100 mg/m2. Primary endpoint: PFS.",
    C("42436536"),
    "Outcomes (RT vs chemoradiotherapy), median follow-up 57 months: 5-year PFS 87.0% vs 80.7%, p=0.21, difference 6.3 points (95% CI -3.4 to 16.0); 5-year OS 93.7% vs 88.1%; distant metastasis-free survival 97.2% vs 91.8%.",
    "Toxicity during RT, grade 3-4: stomatitis 14.7% vs 29.7%, leukopenia 7.3% vs 25.2%, nausea 1.8% vs 21.6%; grade 1-2 deafness or otitis 50.5% vs 65.8%.",
    "Conclusion: similar outcome and less toxicity, but the authors make no formal non-inferiority claim because the trial was underpowered; the RT arm also had more women and more stage III.",
], read=[FT("PMC13644246")])

OLD_OMIT = E("Earlier randomised trials", "with and without concurrent chemotherapy", [
    f"Induction then chemoradiotherapy vs induction then RT: {L('22591726')}; first report {L('19799810')}. Guangzhou, 2002-2005, 408 randomised, 400 analysed; floxuridine-carboplatin x2 in both arms, concurrent carboplatin AUC 6 x3 in one. 5-year OS 70.3% vs 71.7% (p=0.734); no difference in failure-free survival; grade 3-4 toxicity 28.4% vs 13.1%.",
    f"Induction then RT vs chemoradiotherapy, both followed by 4 adjuvant PF cycles: {L('24315404')}; first report {L('21279704')}. Shanghai, phase III, 338 patients (170 vs 168), conventional RT 70 Gy. 5-year OS 79.4% (induction) vs 75.5% (concurrent), HR 0.84 (95% CI 0.53-1.33); metastasis-free survival 79.0% vs 86.9%, HR 0.59 (0.35-1.00), p=0.05, in favour of concurrent treatment; grade 3-4 mucositis 35.9% vs 52.4%.",
    f"Induction then IMRT vs chemoradiotherapy: {L('33955190')}. Randomised phase II non-inferiority, 204 patients (102 vs 102), 70 Gy in 30-33 fractions. Median follow-up 45 months: 3-year PFS 72.2% vs 82.6%, OS 87.8% vs 92.8%, no significant difference; less leukopenia and anaemia without concurrent chemotherapy.",
], read=[PA("22591726", "PubMed (Huang)"), PA("24315404", "PubMed (Xu 2014)"), PA("21279704", "PubMed (Xu 2012)"), FT("PMC8209609", "PMC full text (Yang)")])

OMIT_META = E("Meta-analysis: induction then RT vs induction then chemoradiotherapy", "before the trials above", [
    "8 studies, 2,605 patients, search to March 2020.",
    C("32721816"),
    "No significant difference: DFS HR 1.09 (95% CI 0.85-1.39), OS HR 0.92 (0.78-1.09), local recurrence-free survival HR 1.26 (0.95-1.67), distant metastasis-free survival HR 1.03 (0.84-1.26). More grade 3-4 haematological toxicity with concurrent chemotherapy.",
], read=[PA("32721816")], tags=[META, ABS])

# ------------------------------------------------------ induction vs adjuvant

GUO = E("Induction vs adjuvant in high-risk N2-3 (China; NCT03306121)", "TPF then chemoradiotherapy vs chemoradiotherapy then PF; T1-4N2-3 with EBV DNA 1,500 copies/mL or more", [
    "Randomised phase III, Sun Yat-sen University, November 2017 - March 2021; 324 patients (162 vs 162). Induction x3: paclitaxel liposome 135 mg/m2 day 1, cisplatin 25 mg/m2 days 1-3, 5-FU 3.75 g/m2 over 120 hours, every 3 weeks. Adjuvant x3: cisplatin 80 mg/m2 and 5-FU 4 g/m2 over 96 hours, every 4 weeks. Both: IMRT with cisplatin 100 mg/m2 x3. Primary endpoint: 3-year PFS.",
    C("40531520"),
    ("Outcomes (induction vs adjuvant), median follow-up 60.4 months:", [
        "3-year PFS 73.5% (95% CI 65.9-79.6) vs 70.4% (62.7-76.8), HR 0.86 (0.58-1.27), p=0.45; 3-year OS 92.0% vs 85.2%, HR 0.76 (0.45-1.28), p=0.30.",
        "3-year distant metastasis-free survival 82.0% vs 71.5%, HR 0.64 (0.42-0.99), p=0.04; locoregional relapse-free survival 83.3% vs 82.7%, HR 1.05 (0.66-1.67).",
        "Post hoc, counting relapses only: distant failure-free 86.0% vs 73.7%, HR 0.50 (0.31-0.81); locoregional failure-free 89.7% vs 97.9%, HR 4.34 (1.47-12.82).",
    ]),
    "All 3 cycles completed: 95.6% of induction vs 76.1% of adjuvant patients. Grade 3 or higher neutropenia 32.5% vs 22.5%, mucositis 29.4% vs 29.6%, late hearing loss 6.3% vs 8.5%; two treatment-related deaths, both with induction.",
    "Conclusion: no difference in PFS; induction gave better distant control and, post hoc, more locoregional failures.",
], read=[PA("40531520"), FT("PMC12177731")])

HE = E("Induction TPF vs adjuvant PF (Guizhou, China; NCT03574324)", "locally advanced disease", [
    "Randomised phase III, 4 centres, May 2018 - July 2021; 266 patients (133 vs 133). TPF x3 then chemoradiotherapy vs chemoradiotherapy then PF. Primary endpoint: PFS.",
    C("42604670") + " Five-year update: Jin F, et al. ASTRO Annual Meeting, 28 September 2026, abstract 1055 (" + a(ASTRO, "ASTRO abstract") + ").",
    "Outcomes: 3-year PFS 79% vs 74.5% (p=0.454), median follow-up 39 months; no difference in OS, locoregional or distant control. At a median 58 months (congress abstract) 5-year PFS, OS, locoregional and distant control and late toxicity were still similar.",
    "Toxicity (induction vs adjuvant): grade 3-4 leukopenia 44.27% vs 21.88%, neutropenia 59.54% vs 18.75%; less nausea or vomiting, swallowing trouble and dry mouth during chemoradiotherapy with induction (77.10% vs 89.06%, 30.53% vs 43.75%, 44.27% vs 67.19%).",
    "Conclusion: similar survival with either sequence.",
], read=[PA("42604670"), ("ASTRO 2026 abstract", ASTRO)], tags=[ABS])

N0501 = E("NPC-0501", "six arms: concurrent-adjuvant PF vs induction-concurrent PF or PX (cisplatin-capecitabine), each with conventional or accelerated RT; stage III-IVB", [
    "Randomised, 2006-2012; 803 patients. From 2009 centres could leave out the fractionation question (three-arm chemotherapy cohort). Primary endpoint: PFS.",
    C("32497261") + " First report: " + C("25529384"),
    ("Outcomes (2020 report):", [
        "Overall, neither changing the sequence to induction nor accelerating RT improved outcome.",
        "Conventional fractionation, induction vs adjuvant: 5-year PFS 78% vs 62% (p=0.015), OS 84% vs 72% (p=0.042, marginal after adjusting for multiple comparisons).",
        "Induction PX vs adjuvant PF: PFS 78% vs 62% (p=0.027), without more late toxicity. No effect in the accelerated group or the three-arm cohort.",
        "2015 report, adjusted: induction PX vs adjuvant PF progression HR 0.54 (95% CI 0.36-0.80), death HR 0.42 (0.25-0.70); PX caused less neutropenia and electrolyte disturbance than PF.",
    ]),
    "Accelerated RT caused more acute mucositis and dehydration without benefit.",
    "Conclusion: induction, particularly PX, may be better with conventional fractionation, but these are secondary and adjusted analyses that need validation.",
], read=[PA("32497261", "PubMed abstract (2020)"), PA("25529384", "PubMed abstract (2015)")], tags=[ABS])

# ====================================================== adjuvant

CHEN = E("Adjuvant PF after chemoradiotherapy (China; NCT00677118)", "chemoradiotherapy with vs without adjuvant cisplatin-5-FU, stage III-IVB except T3-4N0", [
    "Randomised phase III, 7 centres; 508 patients (251 vs 257). Both arms: weekly cisplatin 40 mg/m2 up to 7 weeks, RT 66 Gy or more to the primary and 60-66 Gy to involved neck, 2.0-2.27 Gy per fraction. Adjuvant: cisplatin 80 mg/m2 and 5-FU 800 mg/m2/day for 120 hours every 4 weeks x3. Primary endpoint: FFS.",
    C("22154591") + " Long-term: " + C("28235726"),
    "Outcomes: 2-year FFS 86% vs 84%, HR 0.74 (95% CI 0.49-1.10), p=0.13, median follow-up 37.8 months; 5-year FFS 75% vs 71%, HR 0.88 (0.64-1.22), p=0.45, median follow-up 68.4 months.",
    "Toxicity: grade 3-4 stomatitis in 21% during adjuvant chemotherapy; only 205 of 251 started it. Late grade 3-4 toxicity 27% vs 21% (p=0.14).",
    "Conclusion: adjuvant PF did not improve survival after chemoradiotherapy.",
], read=[PA("22154591", "PubMed abstract (2012)"), PA("28235726", "PubMed abstract (2017)")], tags=[ABS])

LIU = E("Adjuvant GP vs PF (China; NCT03321539)", "after chemoradiotherapy, T1-4N2-3", [
    "Randomised phase III, 4 centres, October 2017 - July 2020; 240 patients (120 vs 120). Both arms: IMRT with cisplatin 100 mg/m2 days 1, 22 and 43. GP: gemcitabine 1 g/m2 days 1 and 8, cisplatin 80 mg/m2 day 1 every 3 weeks x3. PF: 5-FU 4 g/m2 over 96 hours, cisplatin 80 mg/m2 every 4 weeks x3. Primary endpoint: 3-year PFS.",
    C("37290468"),
    "Outcomes (GP vs PF), median follow-up 40 months: 3-year PFS 83.9% (95% CI 75.9-89.4) vs 71.5% (62.5-78.7), HR 0.54 (0.32-0.93), p=0.023.",
    "Toxicity, grade 3 or higher: leukopenia 52% vs 29%, neutropenia 32% vs 16%, mucositis 23% vs 28%; late hearing loss 5% vs 9%. One treatment-related death (neutropenic sepsis) with GP.",
    "Conclusion: adjuvant GP gave better PFS than PF in N2-3 disease. There was no arm without adjuvant treatment or with induction.",
], read=[PA("37290468")], tags=[ABS])

METRO = E("Metronomic adjuvant capecitabine (China; NCT02958111) - primary and long-term results", "capecitabine for 1 year vs observation after chemoradiotherapy with or without induction; stage III-IVA except T3-4N0 and T3N1", [
    "Randomised phase III, 14 hospitals, January 2017 - October 2018; 406 patients (204 vs 202) without disease 12-16 weeks after RT, stratified by induction chemotherapy. Capecitabine 650 mg/m2 twice daily continuously. Primary endpoint: FFS.",
    C("34111416") + " Long-term: " + C("42380630"),
    ("Outcomes (capecitabine vs observation):", [
        "Median follow-up 38 months: 3-year FFS 85.3% (95% CI 80.4-90.6) vs 75.7% (69.9-81.9), HR 0.50 (0.32-0.79), p=0.0023.",
        "Median follow-up 71.3 months: OS HR 0.53 (0.31-0.91), p=0.019.",
        "Post hoc: completing the year was linked to better OS, dose reductions were not; more benefit with a high neutrophil-to-lymphocyte ratio after RT.",
    ]),
    "Toxicity: grade 3 events 17% vs 6%, mainly hand-foot syndrome (grade 3 in 9%); one grade 4 neutropenia; no treatment-related death.",
    "Conclusion: one year of low-dose capecitabine improved FFS and, at longer follow-up, OS.",
], read=[PA("34111416", "PubMed abstract (2021)"), PA("42380630", "PubMed abstract (2026)")], tags=[ABS])

MIAO = E("Full-dose adjuvant capecitabine (China; NCT02143388)", "capecitabine for 8 cycles vs observation after chemoradiotherapy; stage III-IVB with a high-risk factor", [
    "Randomised phase III, 3 centres, March 2014 - July 2018; 180 patients (90 vs 90), no induction. Risk factors: T3-4N2 or N3, EBV DNA above 20,000 copies/mL, primary volume above 30 cm3, SUVmax above 10, or multiple nodes with one above 4 cm. Capecitabine 1,000 mg/m2 twice daily days 1-14 every 3 weeks. IMRT 68-72 Gy to the primary in 30-32 fractions with cisplatin 100 mg/m2 x2-3. Primary endpoint: FFS.",
    C("36227615"),
    "Outcomes, median follow-up 58.0 months: FFS 83.3% vs 72.2% at 3 years and 78.5% vs 65.9% at 5 years, HR 0.53 (95% CI 0.30-0.94), p=0.03; 3-year OS 93.3% vs 87.8%, HR 0.62 (0.29-1.32); locoregional relapse-free survival HR 0.28 (0.10-0.76); distant metastasis-free survival HR 0.69 (0.35-1.35).",
    "Toxicity: grade 3 events 60.0% vs 51.1%; 78.9% completed 8 cycles; late grade 3 toxicity 10.8% vs 8.6%.",
    "Conclusion: full-dose capecitabine improved FFS; most patients had only 2 concurrent cisplatin cycles.",
], read=[FT("PMC9562101")])

ADJ_SMALL = E("Other adjuvant trials: carboplatin-5-FU and apatinib", "randomised phase II", [
    ("Adjuvant carboplatin-5-FU (Thailand), 175 patients (82 vs 93), T2N0-T4N2:", [
        C("32713518"),
        "RT 69.96-70 Gy with weekly carboplatin 100 mg/m2 x6, with or without carboplatin AUC 5 and 5-FU 1,000 mg/m2/day for 96 hours every 3 weeks x3. Median follow-up 24.4 months: 2-year DFS 86.8% vs 74.6% (p=0.042), OS 89.6% vs 81.8% (p=0.167).",
    ]),
    ("Adjuvant apatinib (China), 88 patients (44 vs 44), T4 or N2-3 or node above 3 cm:", [
        C("42551128"),
        "IMRT 66-70 Gy with cisplatin 80 mg/m2 x3, then apatinib 250 mg daily for up to six 28-day cycles or nothing. Median follow-up 56 months: 3-year PFS 78.6% vs 54.5%, HR 0.47 (95% CI 0.23-0.94), p=0.027; OS 88.1% vs 75.0%, HR 0.38 (0.18-0.94), p=0.029; distant metastasis-free survival 85.4% vs 59.1%, HR 0.33 (0.14-0.79).",
        "Two patients in the apatinib arm were left out of the analysis. Grade 3-4 hypertension 14.3%, hand-foot syndrome 9.5%, raised transaminases 7.1%, headache 7.1%.",
    ]),
], read=[PA("32713518", "PubMed abstract (carboplatin)"), FT("PMC13470110", "PMC full text (apatinib)")], tags=[RP2])

ORAL = E("S-1 and tegafur-uracil after chemoradiotherapy", "no randomised trial with results found; best available series", [
    f"Capecitabine or S-1 maintenance in N3 disease (NCT04220528): {L('42260486')}. Single-arm phase II, 115 patients, 12 cycles of 28 days after gemcitabine-nedaplatin and nedaplatin-RT; median follow-up 46.2 months; 2-year PFS 92.0% (95% CI 87.1-97.2), OS 98.3%; grade 3 events 7.0%; 78.3% completed.",
    f"Metronomic S-1: {L('38374697')}. Retrospective, 474 patients (64 with S-1); 3-year DFS 98.4% vs 77.5%, OS 98.0% vs 87.7% (p=0.008); only grade 1-2 events.",
    f"Metronomic S-1 for 1 year with residual EBV DNA after induction: {L('40993812')}. Retrospective, 103 patients (20 with S-1); PFS HR 0.310 (95% CI 0.120-0.802).",
    f"Tegafur-uracil: {L('40876971')}. Meta-analysis of 3 retrospective cohorts, 558 patients; PFS HR 0.53 (0.35-0.81), OS HR 0.37 (0.21-0.65); not conclusive by trial sequential analysis. One of the series: {L('31435974')}, 70 patients in stage IV, 5-year OS 91.89% vs 57.58% (p=0.004).",
    f"S-1 at any time during treatment: {L('33859690')}. 25 trials, 1,858 patients; complete response OR 2.42 (1.88-3.10); no survival data in the abstract.",
], read=[PA("42260486", "PubMed (Lin)"), PA("38374697", "PubMed (Yu)"), PA("40993812", "PubMed (Guo)"), PA("40876971", "PubMed (Yang)"), PA("33859690", "PubMed (Zhang)")], tags=[RETRO, SA2, ABS])

ADJ_META = E("Meta-analyses of adjuvant chemotherapy after chemoradiotherapy", "aggregate data", [
    f"Capecitabine: {L('40904055')}. The two trials above, 586 patients; FFS HR 0.51 (95% CI 0.34-0.75), OS HR 0.50 (0.31-0.82), p=0.005; benefit with and without induction in the metronomic trial.",
    f"Cisplatin-based: {L('25355717')}. Network of 8 trials, 2,144 patients; adjuvant vs none OS HR 0.86 (95% CrI 0.60-1.16), locoregional HR 0.72 (0.43-1.15), distant HR 0.86 (0.62-1.16); no significant gain.",
    f"Cisplatin-based: {L('23317250')}. 5 trials, 793 patients; 3-year OS RR 1.02 (0.89-1.15), 5-year FFS RR 0.93 (0.72-1.21); more toxicity.",
    "Zhang et al. 2019 (28 trials), in the section on induction chemotherapy, also found no gain from cisplatin-based adjuvant chemotherapy.",
], read=[PA("40904055", "PubMed (Ben Kridis)"), PA("25355717", "PubMed (Chen)"), PA("23317250", "PubMed (Liang)")], tags=[META, ABS])

# ====================================================== EBV DNA

N0502 = E("NPC-0502 (Hong Kong)", "adjuvant GP vs observation in patients with detectable plasma EBV DNA after RT", [
    "Randomised trial; 789 patients with stage IIB-IVB screened 6-8 weeks after RT. EBV DNA undetectable in 573 (72.6%), detectable in 216 (27.4%), of whom 104 were randomised (52 vs 52) to 6 cycles of cisplatin-gemcitabine or observation. Primary endpoint: relapse-free survival (RFS).",
    C("29989858") + " EBV DNA kinetics: " + C("33692028"),
    ("Outcomes, median follow-up 6.6 years:", [
        "5-year RFS 49.3% vs 54.7%, HR 1.09 (95% CI 0.63-1.89), p=0.75.",
        "A second test 6 months after randomisation was a better marker (sensitivity 0.81, specificity 0.75) than the first (0.48, 0.81). Patients who cleared EBV DNA (51%) had a 5-year PFS of 85.5% vs 23.3% without clearance, HR 9.6, whichever arm they were in.",
    ]),
    f"Risk groups from this cohort: {L('32217076')}. Post-RT EBV DNA combined with stage gave 5-year OS of 89.4%, 78.5% and 37.2% in low-, intermediate- and high-risk groups.",
    "Conclusion: EBV DNA after RT is strongly prognostic, but adjuvant GP did not help patients selected by it.",
], read=[PA("29989858", "PubMed abstract (2018)"), PA("33692028", "PubMed abstract (2021)"), PA("32217076", "PubMed abstract (risk model)")], tags=[ABS])

EPSTAR = E("EP-STAR (China; NCT04072107)", "treatment adapted to EBV DNA clearance during GP induction vs an external cohort without adaptation", [
    "Phase II, multicentre, not randomised; 110 patients had adapted treatment. All started GP x3. Slow clearance (intermediate risk): chemoradiotherapy plus adjuvant metronomic capecitabine 650 mg/m2 twice daily. EBV DNA persistent or rising (high risk): sintilimab 200 mg every 3 weeks with chemoradiotherapy and as adjuvant. Rapid clearance: standard treatment. Primary endpoint: FFS in the adapted group.",
    C("41813900"),
    "Outcomes, median follow-up 47.3 months: 3-year FFS 89.1% (95% CI 83.2-95.0); compared with patients from a prospective registry (NCT03855020) who had no adaptation, HR 0.41 (0.23-0.75), p=0.004. No treatment-related death.",
    "Conclusion: a promising strategy; because the comparison was not randomised it does not prove that adapting treatment helps.",
], read=[PA("41813900"), ("Trial record (doses)", EPREC), ("NSFC news (risk groups)", NSFC)], tags=["Non-randomised phase II", ABS])

EGCG = E("EGCG after treatment (Taiwan, TCOG T2312; NCT01744587)", "green tea extract epigallocatechin gallate vs placebo for 3 years in patients in remission with negative plasma EBV DNA", [
    "Randomised, multicentre, 353 patients, 327 evaluable (161 vs 166). Primary endpoint: EBV reactivation.",
    "Tsai HJ, Cheng SH, Yang SN, et al. A randomized trial to evaluate the effect of epigallocatechin gallate (EGCG) on EBV reactivation in patients with nasopharyngeal carcinoma in remission - the TCOG T2312 study. Eur J Cancer 2026;248:117445." + sp(PL("A randomized trial to evaluate the effect of epigallocatechin gallate (EGCG) on EBV reactivation in patients with nasopharyngeal carcinoma in remission", "Tsai", 2026, pmid=42833136, doi="10.1016/j.ejca.2026.117445")),
    "No difference in EBV DNA reactivation or recurrence. Plasma EBV DNA turning positive during follow-up went with a high recurrence rate and shorter survival; the authors suggest it for surveillance.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/42833136/")], tags=[ABS])

TWO = E("Two vs three cycles of concurrent cisplatin in EBV DNA-selected low-risk disease (China; NCT02871518)", "stage III-IVB with EBV DNA below 4,000 copies/mL, no induction", [
    "Randomised phase II non-inferiority trial (margin 10%), September 2016 - October 2018; 332 patients (166 vs 166). IMRT with cisplatin 100 mg/m2 every 3 weeks x2 or x3. Primary endpoint: PFS.",
    C("34990291") + " 5-year results: " + C("41245547"),
    "Outcomes (2 vs 3 cycles): 3-year PFS 88.0% vs 90.4%, difference 2.4% (95% CI -4.3 to 9.1). Median follow-up 79.7 months: 5-year PFS 85.0% vs 87.3%, difference 2.4% (-5.0 to 9.8), non-inferiority p=0.016; OS 95.2% vs 97.6%, HR 2.02 (0.61-6.72), p=0.240.",
    "Toxicity: grade 3-4 mucositis 15.1% vs 24.8%. Late: trismus 12.7% vs 22.4%, xerostomia 72.9% vs 83.0%, hearing impairment or otitis 44.0% vs 55.8%.",
    "Conclusion: two cycles are an alternative to three in this low-risk group, with less late toxicity; single-centre data.",
], read=[PA("34990291", "PubMed abstract (2022)"), FT("PMC12615317", "PMC full text (2025)")], tags=[RP2])

TIL = E("Adjuvant tumour-infiltrating lymphocytes (China; NCT02421640)", "chemoradiotherapy with vs without TIL infusion, stage III-IVB with EBV DNA 4,000 copies/mL or more", [
    "Randomised phase II; 156 patients (78 vs 78); one infusion within 1 week after chemoradiotherapy. Primary endpoint: 3-year PFS.",
    C("37540921"),
    "Outcomes, median follow-up 62.3 months: 3-year PFS 75.6% vs 74.4%, HR 1.08 (95% CI 0.62-1.89). No grade 3-4 event from TIL.",
    "Conclusion: TIL did not prolong PFS.",
], read=[PA("37540921")], tags=[RP2, ABS])

WHO_BEN = E("Who benefits from induction? EBV DNA, response and body weight", "meta-analysis and secondary analyses of the trials above", [
    f"EBV DNA before treatment: {L('33665166')}. 7 studies (mostly retrospective), 5,289 patients. At 4,000 copies/mL or more, induction improved OS, HR 0.70 (95% CI 0.58-0.83), and PFS, HR 0.83 (0.70-0.99); below 4,000 there was no gain in OS (HR 0.88, 0.55-1.26) or PFS (0.98, 0.74-1.31), though distant metastasis-free survival improved (0.57, 0.39-0.85).",
    f"Undetectable EBV DNA before treatment: {L('28570869')}. Retrospective, 639 patients; 5-year OS 90.8% with vs 92.7% without induction, HR 1.24 (p=0.486); PFS HR 1.21 (0.75-1.95).",
    f"EBV DNA undetectable after induction, RT alone vs further chemotherapy: {L('36980576')}. Retrospective, 547 patients; 3-year PFS after matching 84.7% vs 85.6% (p=0.96). A phase III trial of this question is running (NCT05674305).",
    f"Response to TPF: {L('28001301')}. 231 patients of the TPF trial; 3-year FFS 88.5% after complete, 81.2% after partial response and 61.9% with stable disease.",
    f"Body mass index: {L('35063882')}. 957 patients of the TPF and GP trials; FFS gain in patients with BMI 18.5 or more (83.8% vs 72.9%, p less than 0.001) but not in the 82 underweight patients (p=0.24); interaction p less than 0.001.",
], read=[PA("33665166", "PubMed (Lai)"), PA("28570869", "PubMed (Jin)"), PA("36980576", "PubMed (Kong)"), PA("28001301", "PubMed (Peng)"), PA("35063882", "PubMed (Liu)")], tags=["Secondary analyses", ABS])

BOXES = [
    (ADV, S(SEQ, "Chemotherapy and RT in sequence: later evidence", [SEQ_META, SEQ_SMALL],
            intro="Induction chemotherapy before RT alone lowers relapse and distant metastasis; the gain in OS is small. Whether concurrent chemotherapy can be left out after modern induction is covered in the next section.")),
    (ADV, S(IND, "Induction then chemoradiotherapy vs chemoradiotherapy: trials", [ZHANG, SUN, CAO, XIE, HONG, GORTEC, NEG],
            intro="Four phase III trials (GP, TPF, PF, and TP in N2-3 disease) now show an OS benefit from induction chemotherapy before chemoradiotherapy; the statement at the top of the page that induction is not indicated predates them.")),
    (ADV, S(IND, "Induction then chemoradiotherapy: meta-analyses", [IPD, JNO, MANE, OTHER_IC, NMA_SEQ],
            intro="Pooled OS hazard ratios are mostly 0.6-0.85 in favour of induction, mainly through fewer distant metastases.")),
    (ADV, S(IND, "Which induction regimen, and how many cycles", [TPC, TPTPF, JIN19, LOBA, REG_SMALL, REG_META, CYCLES],
            intro="Direct comparisons: TPC beat PF, TP was not inferior to TPF, TPF did not beat PF, and lobaplatin was not inferior to cisplatin. No phase III comparison of GP with TPF was found.")),
    (ADV, S(IND, "Leaving out concurrent chemotherapy after induction", [DAI, XUE, HUANG25, JIN26, OLD_OMIT, OMIT_META],
            intro="Three completed non-inferiority trials found similar control and less acute toxicity with RT alone after induction; a fourth closed early. Follow-up for OS is still limited.")),
    (ADV, S(IND, "Induction vs adjuvant chemotherapy, both with chemoradiotherapy", [GUO, HE, N0501],
            intro="No randomised trial met its primary endpoint for one sequence over the other; induction is completed more often and, in N2-3 disease, gave better distant control.")),
    (ADV, S(ADJ, "Adjuvant chemotherapy after chemoradiotherapy: later trials", [METRO, MIAO, LIU, CHEN, ADJ_SMALL, ORAL, ADJ_META],
            intro="Adjuvant cisplatin-5-FU does not improve outcome after chemoradiotherapy; capecitabine does (FFS in two trials, OS in the metronomic trial).")),
    (ADV, S(ADJ, "Treatment guided by plasma EBV DNA", [N0502, EPSTAR, TIL, EGCG, WHO_BEN],
            intro="Plasma EBV DNA is strongly prognostic; no randomised trial has yet shown that treatment changed because of it improves survival, but it can select patients for less cisplatin.")),
]

NAMES = {ADV: ["Sun (TPF) long-term", "Zhang (GP) final OS", "Cao/Yang (PF)", "Xie (TP x4, N2-3)", "TCOG 1303", "GORTEC 2006-02", "NCC0901", "HeCOG",
               "TPC vs PF 5-year", "TP vs TPF", "TPF vs PF", "lobaplatin 10-year", "Dai, Xue, Huang and Jin (omitting concurrent chemotherapy)",
               "Guo and He (induction vs adjuvant)", "NPC-0501", "Chen (adjuvant PF)", "Liu (adjuvant GP vs PF)", "metronomic capecitabine long-term",
               "Miao (full-dose capecitabine)", "adjuvant apatinib", "NPC-0502", "EP-STAR", "two vs three cycles of cisplatin", "TIL",
               "induction and adjuvant meta-analyses"]}

UNREADABLE = [
    "Xue 2025 (JAMA Oncol, PMC12290906): full text not reached (fetch limit, tried twice); OS, RT dose and haematological toxicity are therefore missing.",
    "clinicaltrials.gov: shows a browser check, so records NCT02135042 and NCT02363400 were not read.",
    "Fountzilas 2012 and Meng 2023: survival figures / pooled HRs are not in the abstract; the Meng full text on disk gives them only in figures.",
    "JAMA Oncol 2024 erratum (Dai; author contributions, Methods, Table 2, Figures 1-2) and 2025 erratum (Xue): the notices themselves were not read; figures used are those of the corrected article (Dai) and the PubMed abstract (Xue).",
    "The HR point estimate of the TPF vs PF trial (Jin 2019) is not printed in the paper's table as read (only the 95% CI 0.455-1.350 for PFS), so only p values are given.",
]
NO_RESULTS = [
    "NRG-HN001 (NCT02135042): adjuvant treatment by post-RT EBV DNA (detectable: gemcitabine-paclitaxel vs PF, randomised phase II; undetectable: observation vs PF, phase III). Closed to accrual 21 July 2023 (target 758), no results; read on nrgoncology.org (copy of 13 December 2026).",
    "NCT05674305 (Fudan): RT alone vs chemoradiotherapy when EBV DNA is undetectable after one GP cycle; phase III, 366 planned, enrolling; read on ctv.veeva.com.",
    "NCT07248670 (Chongqing): chemoradiotherapy with or without metronomic capecitabine in high-risk T1-2N1; phase III, 252 planned, active, not recruiting; read on ctv.veeva.com.",
    "NCT02363400 (Taiwan): phase III in patients with detectable EBV DNA after RT; only the registry title was seen in search results, no results found.",
    "NCT05517135 (RIBBON-Umbrella) and NCT07762976 (EBV DNA- and MRI-guided omission of concurrent chemotherapy): only the registry titles were seen; no results found.",
]
ERRORS = [
    (ADV, "Pooled AOCOA/Guangzhou data (Chua 2005): the original gives '5-year DFS induction chemo 63% vs RT 58% (SS)'. In the abstract these are disease-specific survival (63.5% vs 58.1%, p=0.029); 5-year relapse-free survival was 50.9% vs 42.7% (p=0.014). The original's conclusion 'modest decrease in DFS' should read a decrease in relapse.", "https://pubmed.ncbi.nlm.nih.gov/15657403/"),
    (ADV, "Taiwan COG adjuvant trial (Chi 2002): the original gives 5-year OS RT alone 60% vs adjuvant 50% and RFS 54% vs 54%. The abstract says OS 60.5% vs 54.5% (p=0.5) and RFS 49.5% vs 54.4% (p=0.38).", "https://pubmed.ncbi.nlm.nih.gov/11955734/"),
    (ADV, "AOCOA (Chua 1998): the original gives 286 randomised patients. 334 were randomised; 286 were evaluable. The quoted 3-year RFS 48% vs 42% and OS 78% vs 71% are the intention-to-treat results of all 334.", "https://pubmed.ncbi.nlm.nih.gov/9840526/"),
    (ADV, "Queen Mary Hospital trial (Kwong 2004), listed twice: arm 4 is described as 'concurrent chemo-RT + adjuvant RT'; it was concurrent chemoradiotherapy plus adjuvant chemotherapy.", "https://pubmed.ncbi.nlm.nih.gov/15226332/"),
    (ADV, "Guangzhou (Ma 2001): 'LRC 82% vs 74% (p=0.05)' is freedom from local recurrence, p=0.04 (p=0.05 belongs to relapse-free survival).", "https://pubmed.ncbi.nlm.nih.gov/11230478/"),
    (ADV, "'China; 2016' (Sun, Lancet Oncol) has no PubMed link in the original (PMID 27686945); its 3-year OS (92% vs 86%) is not in the abstract and could not be checked. Not an error, but the introduction ('induction chemotherapy is currently not indicated'; adjuvant chemotherapy 'no benefit') is out of date.", "https://pubmed.ncbi.nlm.nih.gov/27686945/"),
]
EXCLUDED = {
    "42465577": "network meta-analysis 2026 with impossible figures (negative hazard and odds ratios)",
    "35724627": "narrative systematic review of phase III trials, no pooled data, no abstract",
    "30987679": "methods paper on MAC-NPC data (npc_a_concurrent)",
    "28730169": "S-1 with RT vs RT alone (concurrent use; npc_a_concurrent)",
    "22981609": "treatment-related mortality of cisplatin-based chemotherapy, all timings (npc_a_concurrent)",
    "41916997": "nimotuzumab after poor response to induction (anti-EGFR; npc_a_concurrent)",
    "43231476": "adjuvant sintilimab plus capecitabine (PD-1; npc_c_io_metastatic)",
    "40913058": "induction immunotherapy meta-analysis (npc_c_io_metastatic)",
    "31888551": "nimotuzumab plus PF induction, retrospective (npc_a_concurrent)",
    "40554669": "indirect comparison of TPF and GP: no abstract",
    "34032710": "protocol only (two adjuvant regimens)",
    "35600395": "radiomics meta-analysis of response (not treatment)",
    "41323390": "radiomics meta-analysis of response (not treatment)",
    "28192641": "two single-arm phase II trials of TPF, superseded by phase III data",
}
