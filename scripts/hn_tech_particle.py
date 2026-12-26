"""Head and neck cancer - protons and carbon ions, neutrons (fast neutrons and BNCT), brachytherapy: December 2026 update boxes.

Read 26 December 2026: PubMed abstracts, open full texts (PMC), ClinicalTrials.gov and a few web pages (named under each entry).
Verbatim quotes for figures that are not in an abstract: /home/claude/work/notes/hn_tech_particle.md.
_R holds the PubMed record of every paper cited (citation, title, first author, year, doi).
"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_tech_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG, NONINF, PLAN

_R = {
    '41391462': ('Frank SJ, Busse PM, Lee JJ, et al. Lancet 2026;407(10524):174-184', 'Proton versus photon radiotherapy for patients with oropharyngeal cancer in the USA: a multicentre, randomised, open-label, non-inferiority phase 3 trial', 'Frank', '2026', '10.1016/S0140-6736(25)01962-2'),
    '41875914': ('Thomson DJ, Price JM, Tyler M, et al. Lancet 2026;407(10535):1259-1275', 'Proton beam therapy for oropharyngeal cancer (TORPEdO): a phase 3, randomised controlled trial', 'Thomson', '2026', '10.1016/S0140-6736(26)00314-4'),
    '42690689': ('Dee EC, Kalman NS, Ma DJ, et al. J Natl Cancer Inst 2026 (online ahead of print):djag257', 'A phase II randomized study of proton therapy vs intensity-modulated radiation therapy in patients with unilateral head and neck cancer', 'Dee', '2026', '10.1093/jnci/djag257'),
    '42901049': ('You J, You J, Xu B, et al. ESMO Open 2026;11(11):108602', 'Comparison of intensity-modulated proton therapy (IMPT) and intensity-modulated radiotherapy (IMRT) for oropharyngeal cancer: efficacy and toxicity differ by outcome measure', 'You', '2026', '10.1016/j.esmoop.2026.108602'),
    '41519583': ('Jensen K, Grau C. Lancet 2026;407(10524):112-113', 'Is proton therapy a new standard of care for oropharyngeal cancer?', 'Jensen', '2026', '10.1016/S0140-6736(25)02639-X'),
    '42134353': ('McBride SM, Riaz N, Sherman EJ, et al. Lancet 2026;407(10542):1917', 'Proton versus photon therapy for oropharyngeal cancer', 'McBride', '2026', '10.1016/S0140-6736(26)00503-9'),
    '42134350': ('Sher DJ. Lancet 2026;407(10542):1916-1917', 'Proton versus photon therapy for oropharyngeal cancer', 'Sher', '2026', '10.1016/S0140-6736(26)00504-0'),
    '42134352': ('Frank SJ, Busse PM, Lee JJ, et al. Lancet 2026;407(10542):1917-1918', "Proton versus photon therapy for oropharyngeal cancer - Authors' reply", 'Frank', '2026', '10.1016/S0140-6736(26)00793-2'),
    '41875915': ('Vargas CE. Lancet 2026;407(10535):1213-1215', 'Proton therapy for oropharyngeal cancer: survival, toxicity, and functional outcomes', 'Vargas', '2026', '10.1016/S0140-6736(26)00518-0'),
    '42532059': ('De Luca P, Bussu F, Camaioni A. Lancet 2026;408(10553):412-413', 'Perspective on proton beam therapy for oropharyngeal cancer', 'De Luca', '2026', '10.1016/S0140-6736(26)01070-6'),
    '42532061': ('Thomson DJ, Price JM, Tyler M, et al. Lancet 2026;408(10553):413-414', "Perspective on proton beam therapy for oropharyngeal cancer - Authors' reply", 'Thomson', '2026', '10.1016/S0140-6736(26)01182-7'),
    '42706355': ('Reichl S, Adeberg S, Böke S, et al. Strahlenther Onkol 2026;202(10):1011-1015', 'Recommendation of the DEGRO Head and Neck Cancer Working Group: proton versus photon radiotherapy for oropharyngeal cancer in the context of contradictory phase III evidence', 'Reichl', '2026', '10.1007/s00066-026-02588-z'),
    '42874015': ('Ramanan S, Ashji G, Nguyen K, et al. J Clin Oncol 2026 (online ahead of print):JCO2601434', 'Radiation Oncology at a Crossroads: Interpreting the Evidence on Proton Versus Photon Radiotherapy for Oropharyngeal Cancer', 'Ramanan', '2026', '10.1200/JCO-26-01434'),
    '42874648': ('Natarajan JM, Bates JE. Int J Radiat Oncol Biol Phys 2026;126(4):908', 'In Oropharynx Cancer, Protons or Photons Will Do the Job', 'Natarajan', '2026', '10.1016/j.ijrobp.2026.08.015'),
    '42874650': ('Frank SJ. Int J Radiat Oncol Biol Phys 2026;126(4):909', 'Intensity Modulated Proton Therapy for Oropharyngeal Cancer', 'Frank', '2026', '10.1016/j.ijrobp.2026.08.016'),
    '42874647': ('Bahig H, Roberge D. Int J Radiat Oncol Biol Phys 2026;126(4):907', 'Protons Without a Proton Centre: A Canadian Perspective on Oropharyngeal Cancer Treated With Photons', 'Bahig', '2026', '10.1016/j.ijrobp.2026.08.014'),
    '42874649': ('Riaz N, Lee NY. Int J Radiat Oncol Biol Phys 2026;126(4):908-909', 'Morbidity Depends More on Volume and Dose Than on Particle', 'Riaz', '2026', '10.1016/j.ijrobp.2026.08.013'),
    '34285958': ('Smith GL, Fu S, Ning MS, et al. Int J Part Ther 2021;8(1):319-327', 'Work Outcomes after Intensity-Modulated Proton Therapy (IMPT) versus Intensity-Modulated Photon Therapy (IMRT) for Oropharyngeal Cancer', 'Smith', '2021', '10.14338/IJPT-20-00067.1'),
    '37190180': ('Yahya N, Manan HA. Cancers (Basel) 2023;15(8):2252', 'Quality of Life and Patient-Reported Outcomes Following Proton Therapy for Oropharyngeal Carcinoma: A Systematic Review', 'Yahya', '2023', '10.3390/cancers15082252'),
    '33839202': ('Cao J, Zhang X, Jiang B, et al. Radiother Oncol 2021;160:32-39', 'Intensity-modulated proton therapy for oropharyngeal cancer reduces rates of late xerostomia', 'Cao', '2021', '10.1016/j.radonc.2021.03.036'),
    '32361662': ('Grant SR, Hutcheson KA, Ye R, et al. Radiother Oncol 2020;148:133-139', 'Prospective longitudinal patient-reported outcomes of swallowing following intensity modulated proton therapy for oropharyngeal cancer', 'Grant', '2020', '10.1016/j.radonc.2020.04.021'),
    '41296362': ('Yang F, Dee EC, Singh A, et al. JAMA Otolaryngol Head Neck Surg 2026;152(2):135-143', 'Osteoradionecrosis After Intensity-Modulated Radiation Therapy or Proton Therapy in Oropharyngeal Carcinoma', 'Yang', '2026', '10.1001/jamaoto.2025.4179'),
    '41854597': ('Lai SY, Fuller CD, Frank SJ. JAMA Otolaryngol Head Neck Surg 2026;152(5):542-543', 'Analyzing the Risk of Osteoradionecrosis For Intensity-Modulated Photon vs Proton Therapy in Oropharyngeal Carcinoma', 'Lai', '2026', '10.1001/jamaoto.2026.0132'),
    '40782527': ('Treechairusame T, Singh A, Dee EC, et al. Oral Oncol 2025;168:107581', 'Osteoradionecrosis as a complication following post-operative intensity-modulated radiation therapy or proton therapy for oral cavity cancer', 'Treechairusame', '2025', '10.1016/j.oraloncology.2025.107581'),
    '38035508': ('Chiu KW, Yu TP, Kao YS. Oral Oncol 2024;148:106649', 'A systematic review and meta-analysis of osteoradionecrosis following proton therapy in patients with head and neck cancer', 'Chiu', '2024', '10.1016/j.oraloncology.2023.106649'),
    '35311159': ('Yang Y, Muller OM, Shiraishi S, et al. Front Oncol 2022;12:843175', 'Empirical Relative Biological Effectiveness (RBE) for Mandible Osteoradionecrosis (ORN) in Head and Neck Cancer Patients Treated With Pencil-Beam-Scanning Proton Therapy (PBSPT): A Retrospective, Case-Matched Cohort Study', 'Yang', '2022', '10.3389/fonc.2022.843175'),
    '42624220': ('Chen J, Liu Z, Yang Y, et al. Int J Radiat Oncol Biol Phys 2026;126(5):1570-1582', 'Causal Machine Learning Analysis of Empirical Relative Biological Effectiveness for Mandible Osteoradionecrosis in Head and Neck Cancer Radiation Therapy', 'Chen', '2026', '10.1016/j.ijrobp.2026.08.018'),
    '42945740': ('Cheng HS, Dee EC, Terry A, et al. Eur J Cancer 2026;249:117792', 'Radiation-induced brain necrosis among patients with nasopharyngeal cancer treated with proton vs photon radiotherapy', 'Cheng', '2026', '10.1016/j.ejca.2026.117792'),
    '32582816': ('Kitpanit S, Lee A, Pitter KL, et al. Int J Part Ther 2020;6(4):17-28', 'Temporal Lobe Necrosis in Head and Neck Cancer Patients after Proton Therapy to the Skull Base', 'Kitpanit', '2020', '10.14338/IJPT-20-00014.1'),
    '37735389': ('Liu CH, Lin CY, Huang BS, et al. Radiat Oncol 2023;18(1):155', 'Risk of temporal lobe necrosis between proton beam and volumetric modulated arc therapies in patients with different head and neck cancers', 'Liu', '2023', '10.1186/s13014-023-02344-y'),
    '37922991': ('Mumaw DA, Hazy AJ, Vayntraub A, et al. Radiother Oncol 2024;190:109977', 'Low contralateral failure rate with unilateral proton beam radiotherapy for oropharyngeal squamous cell carcinoma: A multi-institutional prospective study from the proton collaborative group', 'Mumaw', '2024', '10.1016/j.radonc.2023.109977'),
    '26867969': ('Romesser PB, Cahlon O, Scher E, et al. Radiother Oncol 2016;118(2):286-92', 'Proton beam radiation therapy results in significantly reduced toxicity compared with intensity-modulated radiation therapy for head and neck tumors that require ipsilateral radiation', 'Romesser', '2016', '10.1016/j.radonc.2015.12.008'),
    '34859516': ('Jeans EB, Shiraishi S, Manzar G, et al. Head Neck 2022;44(2):359-371', 'An comparison of acute toxicities and patient-reported outcomes between intensity-modulated proton therapy and volumetric-modulated arc therapy after ipsilateral radiation for head and neck cancers', 'Jeans', '2022', '10.1002/hed.26937'),
    '39198306': ('Kubeš J, Al-Hamami S, Sláviková S, et al. Eur Arch Otorhinolaryngol 2024;281(10):5447-5454', 'Proton pencil beam scanning radiotherapy in the postoperative treatment of p16 positive squamous cell tonsillar cancer - evaluation of toxicity and effectivity', 'Kubeš', '2024', '10.1007/s00405-024-08747-1'),
    '41414803': ('Ioakeim-Ioannidou M, Yeap BY, Soetan ZO, et al. Neuro Oncol 2026;28(4):968-977', 'Prospective, randomized dose-escalation trial with proton-based radiation for skull base and cervical spine chondrosarcomas: 30-year outcomes from PROG 85-26', 'Ioakeim-Ioannidou', '2026', '10.1093/neuonc/noaf289'),
    '39586359': ('Wu CN, Wang JD, Chen WC, et al. Radiother Oncol 2025;202:110648', 'Intensity-modulated proton therapy versus volumetric-modulated ARC therapy in patients with nasopharyngeal carcinoma: A long-term, multicenter cohort study', 'Wu', '2025', '10.1016/j.radonc.2024.110648'),
    '39853705': ('Vasudevan SS, Candelo E, Sharifi A, et al. Head Neck 2025;47(4):1291-1305', 'Survival, Tumor Control, and Safety Outcomes of Proton Therapy in Sinonasal Cancer Population: A Systematic Review and Meta-Analysis', 'Vasudevan', '2025', '10.1002/hed.28082'),
    '40957490': ('Vischioni B, Bonora M, Fontana G, et al. Radiother Oncol 2025;213:111143', 'Prognostic factors and clinical outcomes in a large cohort of head and neck adenoid cystic carcinoma patients treated with proton beam therapy: Insights from an Italian referral center', 'Vischioni', '2025', '10.1016/j.radonc.2025.111143'),
    '42205853': ('McGee LA, Rohit A, Buras M, et al. Int J Part Ther 2026;20:101320', 'Proton Therapy for Head and Neck Adenoid Cystic Carcinoma: A Multi-institutional Review', 'McGee', '2026', '10.1016/j.ijpt.2026.101320'),
    '42963935': ('Dee EC, Barker CA, Kalman NS, et al. Cancer 2026;132(21):e70643', 'A multicenter, prospective, phase 2 trial on proton re-irradiation for patients with previously treated head and neck cancer', 'Dee', '2026', '10.1002/cncr.70643'),
    '34285961': ('Langendijk JA, Hoebers FJP, de Jong MA, et al. Int J Part Ther 2021;8(1):354-365', 'National Protocol for Model-Based Selection for Proton Therapy in Head and Neck Cancer', 'Langendijk', '2021', '10.14338/IJPT-20-00089.1'),
    '32768508': ('Tambas M, Steenbakkers RJHM, van der Laan HP, et al. Radiother Oncol 2020;151:206-213', 'First experience with model-based selection of head and neck cancer patients for proton therapy', 'Tambas', '2020', '10.1016/j.radonc.2020.07.056'),
    '39069084': ('Rojo-Santiago J, Habraken SJM, Unipan M, et al. Radiother Oncol 2024;199:110441', 'A probabilistic evaluation of the Dutch robustness and model-based selection protocols for Head-and-Neck IMPT: A multi-institutional study', 'Rojo-Santiago', '2024', '10.1016/j.radonc.2024.110441'),
    '37479061': ('Hansen CR, Jensen K, Smulders B, et al. Radiother Oncol 2024;190:109812', 'Evaluation of decentralised model-based selection of head and neck cancer patients for a proton treatment study. DAHANCA 35', 'Hansen', '2024', '10.1016/j.radonc.2023.109812'),
    '39189000': ('Nowicka-Matus K, Friborg J, Hansen CR, et al. Clin Transl Radiat Oncol 2024;48:100835', 'Acute toxicities in proton therapy for head and neck cancer - A matched analysis of the DAHANCA 35 feasibility study', 'Nowicka-Matus', '2024', '10.1016/j.ctro.2024.100835'),
    '37871751': ('Friborg J, Jensen K, Eriksen JG, et al. Radiother Oncol 2024;190:109958', 'Considerations for study design in the DAHANCA 35 trial of protons versus photons for head and neck cancer', 'Friborg', '2024', '10.1016/j.radonc.2023.109958'),
    '43234051': ('Elicin O, Heimgartner SJ, Bachtiary B, et al. Radiother Oncol 2026;227:111924', 'The Road Not Taken: Willingness to Accept Proton Therapy and the Toxicity Reduction Demanded by Head and Neck Cancer Patients - a prospective study', 'Elicin', '2026', '10.1016/j.radonc.2026.111924'),
    '34285938': ('Lin A, Chang JHC, Grover RS, et al. Int J Part Ther 2021;8(1):84-94', 'PTCOG Head and Neck Subcommittee Consensus Guidelines on Particle Therapy for the Management of Head and Neck Tumors', 'Lin', '2021', '10.14338/IJPT-20-00071.1'),
    '27342249': ('Blanchard P, Garden AS, Gunn GB, et al. Radiother Oncol 2016;120(1):48-55', 'Intensity-modulated proton beam therapy (IMPT) versus intensity-modulated photon therapy (IMRT) for patients with oropharynx cancer - A case matched analysis', 'Blanchard', '2016', '10.1016/j.radonc.2016.05.022'),
    '42225998': ('Conde-Moreno AJ, Calvo Manuel FÁ, Diezhandino García P, et al. Clin Transl Oncol 2026;28(11):5532-5547', 'Proton therapy in Spain: SEOR-SPROMP multidisciplinary recommendations developed through a RAND/UCLA consensus process', 'Conde-Moreno', '2026', '10.1007/s12094-026-04321-9'),
    '39007360': ('Vasudevan SS, Deeb H, Katta A, et al. Head Neck 2024;46(10):2616-2631', 'Efficacy and safety of proton therapy versus intensity-modulated radiation therapy in the treatment of head and neck tumors: A systematic review and meta-analysis', 'Vasudevan', '2024', '10.1002/hed.27877'),
    '40084320': ('Razavian NB, Shenker RF, Smith S, et al. Cureus 2025;17(2):e78849', 'Toxicity and Oncologic Outcomes of Proton Radiotherapy for Oropharyngeal Cancer: A Systematic Review and Meta-Analysis', 'Razavian', '2025', '10.7759/cureus.78849'),
    '41831626': ('Ma Z, Yuan Q, Liu M, et al. Crit Rev Oncol Hematol 2026;222:105276', 'Proton beam therapy versus photon therapy for multiple malignancies: An umbrella systematic review and meta-analysis', 'Ma', '2026', '10.1016/j.critrevonc.2026.105276'),
    '38019221': ('Bharathi R P, Ms A, Kamath A. Asian Pac J Cancer Prev 2023;24(11):3643-3653', 'A Systematic Review of the Economic Burden of Proton Therapy in Head and Neck Cancer', 'Bharathi R', '2023', '10.31557/APJCP.2023.24.11.3643'),
    '35822438': ('Kim KN, Harton J, Mitra N, et al. Head Neck 2022;44(11):2386-2394', 'Acute toxicity in patients treated with concurrent chemoradiotherapy with proton versus intensity-modulated radiation therapy for nonmetastatic head and neck cancers', 'Kim', '2022', '10.1002/hed.27146'),
    '32234612': ('Manzar GS, Lester SC, Routman DM, et al. Radiother Oncol 2020;147:64-74', 'Comparative analysis of acute toxicities and patient reported outcomes between intensity-modulated proton therapy (IMPT) and volumetric modulated arc therapy (VMAT) for the treatment of oropharyngeal cancer', 'Manzar', '2020', '10.1016/j.radonc.2020.03.010'),
    '36367724': ('Youssef I, Yoon J, Mohamed N, et al. JAMA Netw Open 2022;5(11):e2241538', 'Toxicity Profiles and Survival Outcomes Among Patients With Nonmetastatic Oropharyngeal Carcinoma Treated With Intensity-Modulated Proton Therapy vs Intensity-Modulated Radiation Therapy', 'Youssef', '2022', '10.1001/jamanetworkopen.2022.41538'),
    '35606739': ('Balosso J, Febvey-Combes O, Iung A, et al. BMC Cancer 2022;22(1):575', 'A randomized controlled phase III study comparing hadrontherapy with carbon ions versus conventional radiotherapy - including photon and proton therapy - for the treatment of radioresistant tumors: the ETOILE trial', 'Balosso', '2022', '10.1186/s12885-022-09564-7'),
    '21054824': ('Nikoghosyan AV, Karapanagiotou-Schenkel I, Münter MW, et al. BMC Cancer 2010;10:607', 'Randomised trial of proton vs. carbon ion radiation therapy in patients with chordoma of the skull base, clinical phase III study HIT-1-Study', 'Nikoghosyan', '2010', '10.1186/1471-2407-10-607'),
    '21050498': ('Nikoghosyan AV, Rauch G, Münter MW, et al. BMC Cancer 2010;10:606', 'Randomised trial of proton vs. carbon ion radiation therapy in patients with low and intermediate grade chondrosarcoma of the skull base, clinical phase III study', 'Nikoghosyan', '2010', '10.1186/1471-2407-10-606'),
    '34266402': ('Lang K, Adeberg S, Harrabi S, et al. BMC Cancer 2021;21(1):812', 'Adenoid cystic Carcinoma and Carbon ion Only irradiation (ACCO): Study protocol for a prospective, open, randomized, two-armed, phase II study', 'Lang', '2021', '10.1186/s12885-021-08473-5'),
    '32758267': ('Held T, Lang K, Regnery S, et al. Radiat Oncol 2020;15(1):190', 'Carbon ion reirradiation compared to intensity-modulated re-radiotherapy for recurrent head and neck cancer (CARE): a randomized controlled trial', 'Held', '2020', '10.1186/s13014-020-01625-0'),
    '42893060': ('Holtzman AL, Giap H, Ishikawa H, et al. Int J Part Ther 2026;22:101968', 'Global Landscape of Clinical Studies Open to Enrollment in Carbon Ion Radiotherapy: A PTCOG Review', 'Holtzman', '2026', '10.1016/j.ijpt.2026.101968'),
    '26279022': ('Jensen AD, Nikoghosyan AV, Lossner K, et al. Int J Radiat Oncol Biol Phys 2015;93(1):37-46', 'COSMIC: A Regimen of Intensity Modulated Radiation Therapy Plus Dose-Escalated, Raster-Scanned Carbon Ion Boost for Malignant Salivary Gland Tumors: Results of the Prospective Phase 2 Trial', 'Jensen', '2015', '10.1016/j.ijrobp.2015.05.013'),
    '31586664': ('Adeberg S, Akbaba S, Lang K, et al. Int J Radiat Oncol Biol Phys 2020;106(1):167-173', 'The Phase 1/2 ACCEPT Trial: Concurrent Cetuximab and Intensity Modulated Radiation Therapy with Carbon Ion Boost for Adenoid Cystic Carcinoma of the Head and Neck', 'Adeberg', '2020', '10.1016/j.ijrobp.2019.09.036'),
    '37866761': ('Weusthof K, Held T, Lang K, et al. Int J Radiat Oncol Biol Phys 2024;118(5):1563-1574', 'Combined Photon and Carbon Ion Radiation Therapy for Sinonasal Malignancies: Results of the HIT-SNT Prospective Phase 2 Trial', 'Weusthof', '2024', '10.1016/j.ijrobp.2023.09.037'),
    '30370340': ('Hauswald H, Jensen AD, Krauss J, et al. Clin Transl Radiat Oncol 2018;13:64-73', 'Phase II study of induction chemotherapy with docetaxel, cisplatin, 5-fluorouracil followed by radioimmunotherapy with cetuximab and intensity-modulated radiotherapy in combination with a carbon ion boost for locally advanced tumors of the oro-, hypopharynx and larynx', 'Hauswald', '2018', '10.1016/j.ctro.2018.09.005'),
    '21595970': ('Jensen AD, Krauss J, Potthoff K, et al. BMC Cancer 2011;11:182', 'Phase II study of induction chemotherapy with TPF followed by radioimmunotherapy with Cetuximab and intensity-modulated radiotherapy (IMRT) in combination with a carbon ion boost for locally advanced tumours of the oro-, hypopharynx and larynx--TPF-C-HIT', 'Jensen', '2011', '10.1186/1471-2407-11-182'),
    '29413278': ('Sulaiman NS, Demizu Y, Koto M, et al. Int J Radiat Oncol Biol Phys 2018;100(3):639-646', 'Multicenter Study of Carbon-Ion Radiation Therapy for Adenoid Cystic Carcinoma of the Head and Neck: Subanalysis of the Japan Carbon-Ion Radiation Oncology Study Group (J-CROS) Study (1402 HN)', 'Sulaiman', '2018', '10.1016/j.ijrobp.2017.11.010'),
    '28332989': ('Koto M, Demizu Y, Saitoh JI, et al. Int J Radiat Oncol Biol Phys 2017;97(5):1054-1060', 'Multicenter Study of Carbon-Ion Radiation Therapy for Mucosal Melanoma of the Head and Neck: Subanalysis of the Japan Carbon-Ion Radiation Oncology Study Group (J-CROS) Study (1402 HN)', 'Koto', '2017', '10.1016/j.ijrobp.2016.12.028'),
    '28871995': ('Saitoh JI, Koto M, Demizu Y, et al. Int J Radiat Oncol Biol Phys 2017;99(2):442-449', 'A Multicenter Study of Carbon-Ion Radiation Therapy for Head and Neck Adenocarcinoma', 'Saitoh', '2017', '10.1016/j.ijrobp.2017.04.032'),
    '26164774': ('Jensen AD, Poulakis M, Nikoghosyan AV, et al. Radiother Oncol 2016;118(2):272-80', "High-LET radiotherapy for adenoid cystic carcinoma of the head and neck: 15 years' experience with raster-scanned carbon ion therapy", 'Jensen', '2016', '10.1016/j.radonc.2015.05.010'),
    '26043145': ('Jensen AD, Nikoghosyan AV, Poulakis M, et al. Cancer 2015;121(17):3001-9', 'Combined intensity-modulated radiotherapy plus raster-scanned carbon ion boost for advanced adenoid cystic carcinoma of the head and neck results in superior locoregional control and overall survival', 'Jensen', '2015', '10.1002/cncr.29443'),
    '28730646': ('Shirai K, Saitoh JI, Musha A, et al. Cancer Sci 2017;108(10):2039-2044', 'Prospective observational study of carbon-ion radiotherapy for non-squamous cell carcinoma of the head and neck', 'Shirai', '2017', '10.1111/cas.13325'),
    '39813173': ('Storaas E, Switlyk MD, Dahl S, et al. Acta Oncol 2025;64:63-68', 'Distinct patterns of osteoradionecrosis after photon-based radiotherapy and carbon ion radiotherapy for unresectable adenoid cystic carcinoma of the head and neck: case series from two institutions', 'Storaas', '2025', '10.2340/1651-226X.2025.42209'),
    '38396380': ('Jang JY, Kim K, Chen MF, et al. Cancer Med 2024;13(3):e7023', 'A meta-analysis comparing efficacy and safety between proton beam therapy versus carbon ion radiotherapy', 'Jang', '2024', '10.1002/cam4.7023'),
    '32936975': ('Zhang W, Hu W, Hu J, et al. Cancer Sci 2020;111(12):4465-4479', 'Carbon ion radiation therapy for sinonasal malignancies: Promising results from 2282 cases from the real world', 'Zhang', '2020', '10.1111/cas.14650'),
    '38773763': ('Tan M, Chen Y, Du T, et al. Technol Cancer Res Treat 2024;23:15330338241246653', 'Assessing the Impact of Charged Particle Radiation Therapy for Head and Neck Adenoid Cystic Carcinoma: A Systematic Review and Meta-Analysis', 'Tan', '2024', '10.1177/15330338241246653'),
    '40876761': ('Rohit A, Bates JE, Frank SJ, et al. Radiother Oncol 2025;212:111115', 'A systematic review of particle-based treatment modalities for adenoid cystic carcinomas of the head and neck', 'Rohit', '2025', '10.1016/j.radonc.2025.111115'),
    '39644344': ('Rodrigues ACLF, Tos SM, Shaaban A, et al. Neurosurg Rev 2024;47(1):893', 'Proton beam and carbon ion radiotherapy in skull base chordoma: a systematic review, meta-analysis and meta-regression with trial sequential analysis', 'Rodrigues', '2024', '10.1007/s10143-024-03117-1'),
    '39061207': ('Saito T, Mizumoto M, Oshiro Y, et al. Cancers (Basel) 2024;16(14):2569', 'Systematic Review and Meta-Analysis of Particle Beam Therapy versus Photon Radiotherapy for Skull Base Chordoma: TRP-Chordoma 2024', 'Saito', '2024', '10.3390/cancers16142569'),
    '38567162': ('Nakamura M, Mizumoto M, Saito T, et al. Front Oncol 2024;14:1380716', 'A systematic review and meta-analysis of radiotherapy and particle beam therapy for skull base chondrosarcoma: TRP-chondrosarcoma 2024', 'Nakamura', '2024', '10.3389/fonc.2024.1380716'),
    '42799736': ('McDonald MW, Zhou J, Holtzman AL, et al. Int J Radiat Oncol Biol Phys 2026;126(4):961-976', 'International Consensus Guidelines for Radiation Target Volume Delineation for Skull Base Chordoma-A Particle Therapy Co-operative Group Initiative', 'McDonald', '2026', '10.1016/j.ijrobp.2026.06.3078'),
    '1095114': ('Catterall M, Sutherland I, Bewley DK. Br Med J 1975;2(5972):653-6', 'First results of a randomized clinical trial of fast neutrons compared with X or gamma rays in treatment of advanced tumours of the head and neck. Report to the Medical Research Council', 'Catterall', '1975', '10.1136/bmj.2.5972.653'),
    '871702': ('Catterall M, Bewley DK, Sutherland I. Br Med J 1977;1(6077):1642', 'Second report on results of a randomised clinical trial of fast neutrons compared with chi or gamma rays in treatment of advanced tumours of head and neck', 'Catterall', '1977', '10.1136/bmj.1.6077.1642'),
    '2125513': ('MacDougall RH, Orr JA, Kerr GR, et al. BMJ 1990;301(6763):1241-2', 'Fast neutron treatment for squamous cell carcinoma of the head and neck: final report of Edinburgh randomised trial', 'MacDougall', '1990', '10.1136/bmj.301.6763.1241'),
    '3102414': ('Duncan W, Orr JA, Arnott SJ, et al. Int J Radiat Oncol Biol Phys 1987;13(2):171-8', 'Fast neutron therapy for squamous cell carcinoma in the head and neck region: results of a randomized trial', 'Duncan', '1987', '10.1016/0360-3016(87)90124-6'),
    '6441194': ('Duncan W, Arnott SJ, Battermann JJ, et al. Radiother Oncol 1984;2(4):293-300', 'Fast neutrons in the treatment of head and neck cancers: the results of a multi-centre randomly controlled trial', 'Duncan', '1984', '10.1016/s0167-8140(84)80071-7'),
    '3793545': ('Battermann JJ, Mijnheer BJ. Int J Radiat Oncol Biol Phys 1986;12(12):2093-9', 'The Amsterdam fast neutron therapy project: a final report', 'Battermann', '1986', '10.1016/0360-3016(86)90007-6'),
    '6439700': ('Griffin TW, Davis R, Hendrickson FR, et al. Int J Radiat Oncol Biol Phys 1984;10(12):2217-21', 'Fast neutron radiation therapy for unresectable squamous cell carcinomas of the head and neck: the results of a randomized RTOG study', 'Griffin', '1984', '10.1016/0360-3016(84)90226-8'),
    '6350242': ('Maor MH, Hussey DH, Barkley HT, et al. Int J Radiat Oncol Biol Phys 1983;9(9):1261-5', 'Neutron therapy for head and neck cancer: II. Further follow-up on the M. D. Anderson TAMVEC randomized clinical trial', 'Maor', '1983', '10.1016/0360-3016(83)90255-9'),
    '3082179': ('Maor MH, Schoenfeld DA, Hendrickson FR, et al. Am J Clin Oncol 1986;9(1):61-6', 'Evaluation of a neutron boost in head and neck cancer. Results of the randomized RTOG trial 78-08', 'Maor', '1986', '10.1097/00000421-198602000-00015'),
    '6350243': ('Griffin TW, Davis R, Laramore GE, et al. Int J Radiat Oncol Biol Phys 1983;9(9):1267-70', 'Fast neutron irradiation of metastatic cervical adenopathy: the results of a randomized RTOG study', 'Griffin', '1983', '10.1016/0360-3016(83)90256-0'),
    '3679915': ('Duncan W, Orr JA, Arnott SJ, et al. Int J Radiat Oncol Biol Phys 1987;13(12):1793-6', 'An evaluation of fast neutron irradiation in the treatment of squamous cell carcinoma in cervical lymph nodes', 'Duncan', '1987', '10.1016/0360-3016(87)90343-9'),
    '8018359': ('Duncan W. Acta Oncol 1994;33(3):299-306', 'An evaluation of the results of neutron therapy trials', 'Duncan', '1994', '10.3109/02841869409098421'),
    '8018358': ('Koh WJ, Griffin TW, Laramore GE, et al. Acta Oncol 1994;33(3):293-8', 'Fast neutron radiation therapy. Results of phase III randomized trials in head and neck, lung, and prostate cancers', 'Koh', '1994', '10.3109/02841869409098420'),
    '17011455': ('MacDougall RH, Kerr GR, Duncan W. Int J Radiat Oncol Biol Phys 2006;66(3):842-4', 'Incidence of sarcoma in patients treated with fast neutrons', 'MacDougall', '2006', '10.1016/j.ijrobp.2006.05.062'),
    '8407397': ('Laramore GE, Krall JM, Griffin TW, et al. Int J Radiat Oncol Biol Phys 1993;27(2):235-40', 'Neutron versus photon irradiation for unresectable salivary gland tumors: final report of an RTOG-MRC randomized clinical trial. Radiation Therapy Oncology Group. Medical Research Council', 'Laramore', '1993', '10.1016/0360-3016(93)90233-l'),
    '8018355': ('Stelzer KJ, Laramore GE, Griffin TW, et al. Acta Oncol 1994;33(3):275-80', 'Fast neutron radiotherapy. The University of Washington experience', 'Stelzer', '1994', '10.3109/02841869409098417'),
    '24044797': ('Stannard C, Vernimmen F, Carrara H, et al. Radiother Oncol 2013;109(2):262-8', 'Malignant salivary gland tumours: can fast neutron therapy results point the way to carbon ion therapy?', 'Stannard', '2013', '10.1016/j.radonc.2013.08.013'),
    '26611376': ('Davis C, Sikes J, Namaranian P, et al. J Oral Maxillofac Surg 2016;74(4):830-5', 'Neutron Beam Radiation Therapy: An Overview of Treatment and Oral Complications When Treating Salivary Gland Malignancies', 'Davis', '2016', '10.1016/j.joms.2015.10.014'),
    '34722811': ('Viscariello N, Greer MD, Parvathaneni U, et al. Int J Part Ther 2021;8(2):51-61', 'Comparisons of 3-Dimensional Conformal and Intensity-Modulated Neutron Therapy for Head and Neck Cancers', 'Viscariello', '2021', '10.14338/IJPT-20-00059.1'),
    '23852725': ('Liao JJ, Parvathaneni U, Laramore GE, et al. Head Neck 2014;36(8):1162-7', 'Fast neutron radiotherapy for primary mucosal melanomas of the head and neck', 'Liao', '2014', '10.1002/hed.23428'),
    '33186684': ('Hirose K, Konno A, Hiratsuka J, et al. Radiother Oncol 2021;155:182-187', 'Boron neutron capture therapy using cyclotron-based epithermal neutron source and borofalan (10B) for recurrent or locally advanced head and neck cancer (JHN002): An open-label phase II trial', 'Hirose', '2021', '10.1016/j.radonc.2020.11.001'),
    '33928712': ('Kanno H, Nagata H, Ishiguro A, et al. Oncologist 2021;26(7):e1250-e1255', 'Designation Products: Boron Neutron Capture Therapy for Head and Neck Carcinoma', 'Kanno', '2021', '10.1002/onco.13805'),
    '38826090': ('Takeno S, Yoshino Y, Aihara T, et al. Cancer Med 2024;13(11):e7250', 'Preliminary outcomes of boron neutron capture therapy for head and neck cancers as a treatment covered by public health insurance system in Japan: Real-world experiences over a 2-year period', 'Takeno', '2024', '10.1002/cam4.7250'),
    '38473231': ('Sato M, Hirose K, Takeno S, et al. Cancers (Basel) 2024;16(5):869', 'Safety of Boron Neutron Capture Therapy with Borofalan(10B) and Its Efficacy on Recurrent Head and Neck Cancer: Real-World Outcomes from Nationwide Post-Marketing Surveillance', 'Sato', '2024', '10.3390/cancers16050869'),
    '38580084': ('Hirose K, Sato M. Int J Radiat Oncol Biol Phys 2024;120(3):796-804', 'Clinical Results and Prognostic Factors in Boron Neutron Capture Therapy for Recurrent Squamous Cell Carcinoma of the Head and Neck Under the Japan National Health Insurance System: A Retrospective Study of the Initial 47 Patients', 'Hirose', '2024', '10.1016/j.ijrobp.2024.03.041'),
    '41455578': ('Sun X, Liu Y, Xue Z, et al. Crit Rev Oncol Hematol 2026;218:105101', 'Efficacy and safety of boron neutron capture therapy for locally recurrent head and neck cancer', 'Sun', '2026', '10.1016/j.critrevonc.2025.105101'),
    '21300462': ('Kankaanranta L, Seppälä T, Koivunoro H, et al. Int J Radiat Oncol Biol Phys 2012;82(1):e67-75', 'Boron neutron capture therapy in the treatment of locally recurred head-and-neck cancer: final analysis of a phase I/II trial', 'Kankaanranta', '2012', '10.1016/j.ijrobp.2010.09.057'),
    '40988319': ('Mälkiä T, Koivunoro H, Seppälä T, et al. Acta Oncol 2025;64:1307-1311', 'Predictive factors of oral mucositis in patients with locally recurrent inoperable head and neck cancer treated with boron neutron capture therapy', 'Mälkiä', '2025', '10.2340/1651-226X.2025.44039'),
    '27084657': ('Wang LW, Chen YW, Ho CY, et al. Int J Radiat Oncol Biol Phys 2016;95(1):396-403', 'Fractionated Boron Neutron Capture Therapy in Locally Recurrent Head and Neck Cancer: A Prospective Phase I/II Trial', 'Wang', '2016', '10.1016/j.ijrobp.2016.02.028'),
    '37345099': ('Wang LW, Liu YH, Chu PY, et al. Cancers (Basel) 2023;15(10):2762', 'Boron Neutron Capture Therapy Followed by Image-Guided Intensity-Modulated Radiotherapy for Locally Recurrent Head and Neck Cancer: A Prospective Phase I/II Trial', 'Wang', '2023', '10.3390/cancers15102762'),
    '42490531': ('Takagawa Y, Takai Y, Ono T, et al. J Radiat Res 2026;67(5):787-795', 'The feasibility and toxicity of the second course of boron neutron capture therapy in recurrent head and neck cancer patients', 'Takagawa', '2026', '10.1093/jrr/rrag053'),
    '39284416': ('Guinot JL, Bacorro W, Budrukkar A, et al. Radiother Oncol 2024;201:110533', 'GEC-ESTRO recommendations for head & neck cancer brachytherapy (interventional radiotherapy): 2nd update with focus on HDR and PDR', 'Guinot', '2024', '10.1016/j.radonc.2024.110533'),
    '27889184': ('Kovács G, Martinez-Monge R, Budrukkar A, et al. Radiother Oncol 2017;122(2):248-254', 'GEC-ESTRO ACROP recommendations for head & neck brachytherapy in squamous cell carcinomas: 1st update - Improvement by cross sectional imaging based treatment planning and stepping source technology', 'Kovács', '2017', '10.1016/j.radonc.2016.10.008'),
    '27592129': ('Takácsi-Nagy Z, Martínez-Mongue R, Mazeron JJ, et al. Brachytherapy 2017;16(1):44-58', 'American Brachytherapy Society Task Group Report: Combined external beam irradiation and interstitial brachytherapy for base of tongue tumors and other head and neck sites in the era of new technologies', 'Takácsi-Nagy', '2017', '10.1016/j.brachy.2016.07.005'),
    '11483328': ('Nag S, Cano ER, Demanes DJ, et al. Int J Radiat Oncol Biol Phys 2001;50(5):1190-8', 'The American Brachytherapy Society recommendations for high-dose-rate brachytherapy for head-and-neck carcinoma', 'Nag', '2001', '10.1016/s0360-3016(01)01567-x'),
    '28173994': ('Lloyd S, Alektiar KM, Nag S, et al. Brachytherapy 2017;16(3):446-465', 'Intraoperative high-dose-rate brachytherapy: An American Brachytherapy Society consensus report', 'Lloyd', '2017', '10.1016/j.brachy.2017.01.001'),
    '31084904': ('Tom MC, Joshi N, Vicini F, et al. Brachytherapy 2019;18(3):242-257', 'The American Brachytherapy Society consensus statement on intraoperative radiation therapy', 'Tom', '2019', '10.1016/j.brachy.2019.01.015'),
    '38420717': ('Bussu F, Tagliaferri L, Corbisiero MF, et al. Acta Otorhinolaryngol Ital 2024;44(1):13-20', 'Management of nasal vestibule carcinomas: recommendations by the Oncological Committee of the Italian Society of Otorhinolaryngology - Head and Neck Surgery', 'Bussu', '2024', '10.14639/0392-100X-N2786'),
    '43039669': ('de Ridder M, Breimer G, Bossi P, et al. Head Neck 2026 (online ahead of print):10.1002/hed.70552', 'EUSICA/INSICA Position Paper on Squamous Cell Carcinoma of the Nasal Vestibule: A Distinct Clinical Entity Requiring Dedicated Classification, Treatment Strategies and Outcome Measures', 'de Ridder', '2026', '10.1002/hed.70552'),
    '37660737': ('Budrukkar A, Murthy V, Kashid S, et al. Int J Radiat Oncol Biol Phys 2024;118(5):1541-1551', 'Intensity-Modulated Radiation Therapy Alone Versus Intensity-Modulated Radiation Therapy and Brachytherapy for Early-Stage Oropharyngeal Cancers: Results From a Randomized Controlled Trial', 'Budrukkar', '2024', '10.1016/j.ijrobp.2023.08.056'),
    '11516867': ('Inoue T, Inoue T, Yoshida K, et al. Int J Radiat Oncol Biol Phys 2001;51(1):171-5', 'Phase III trial of high- vs. low-dose-rate interstitial radiotherapy for early mobile tongue cancer', 'Inoue', '2001', '10.1016/s0360-3016(01)01561-9'),
    '8985043': ('Inoue T, Inoue T, Teshima T, et al. Int J Radiat Oncol Biol Phys 1996;36(5):1201-4', 'Phase III trial of high and low dose rate interstitial radiotherapy for early oral tongue cancer', 'Inoue', '1996', '10.1016/s0360-3016(96)00420-8'),
    '8600093': ('Emami B, Scott C, Perez CA, et al. Int J Radiat Oncol Biol Phys 1996;34(5):1097-104', 'Phase III study of interstitial thermoradiotherapy compared with interstitial radiotherapy alone in the treatment of recurrent or persistent human tumors. A prospectively controlled randomized study by the Radiation Therapy Group', 'Emami', '1996', '10.1016/0360-3016(95)02137-x'),
    '25172603': ('Rudžianskas V, Inčiūra A, Vaitkus S, et al. Medicina (Kaunas) 2014;50(2):92-9', 'Reirradiation for patients with recurrence head and neck squamous cell carcinoma: a single-institution comparative study', 'Rudžianskas', '2014', '10.1016/j.medici.2014.06.006'),
    '24581393': ('Rosenblatt E, Abdel-Wahab M, El-Gantiry M, et al. Radiat Oncol 2014;9:67', 'Brachytherapy boost in loco-regionally advanced nasopharyngeal carcinoma: a prospective randomized trial of the International Atomic Energy Agency', 'Rosenblatt', '2014', '10.1186/1748-717X-9-67'),
    '17298754': ('Cao XP, Lu TX, Ye WJ, et al. Ai Zheng 2007;26(2):204-7', '[Prospective study on long-term efficacy of external plus intracavitary radiotherapy on stage I-II nasopharyngeal carcinoma]', 'Cao', '2007', ''),
    '23483648': ('Al-Mamgani A, Levendag PC, van Rooij P, et al. Head Neck 2013;35(12):1689-97', 'Intensity-modulated radiotherapy followed by a brachytherapy boost for oropharyngeal cancer', 'Al-Mamgani', '2013', '10.1002/hed.23244'),
    '23932144': ('Al-Mamgani A, Van Rooij P, Sewnaik A, et al. Oral Oncol 2013;49(10):1018-24', 'Brachytherapy or stereotactic body radiotherapy boost for early-stage oropharyngeal cancer: comparable outcomes of two different approaches', 'Al-Mamgani', '2013', '10.1016/j.oraloncology.2013.07.007'),
    '37029424': ('Embring A, Onjukka E, Mercke C, et al. Radiat Oncol 2023;18(1):65', 'Dose escalation in oropharyngeal cancer: a comparison of simultaneous integrated boost and brachytherapy boost', 'Embring', '2023', '10.1186/s13014-023-02256-x'),
    '15655574': ('Takácsi Nagy Z, Oberna F, Somogyi A, et al. Magy Onkol 2004;48(4):297-301', '[Teletherapy versus teletherapy and "boost" brachytherapy in the treatment of base of tongue tumors: 5-year results]', 'Takácsi Nagy', '2004', ''),
    '23988507': ('Takácsi-Nagy Z, Oberna F, Koltai P, et al. Brachytherapy 2013;12(6):535-41', 'Long-term outcomes with high-dose-rate brachytherapy for the management of base of tongue cancer', 'Takácsi-Nagy', '2013', '10.1016/j.brachy.2013.07.001'),
    '28943128': ('Lee A, Givi B, Wu SP, et al. Brachytherapy 2017;16(6):1205-1212', 'Patterns of care and impact of brachytherapy boost utilization for squamous cell carcinoma of the base of tongue in a large, national cohort', 'Lee', '2017', '10.1016/j.brachy.2017.08.012'),
    '30788877': ('Silva SR, Martin B, Choi M, et al. Head Neck 2019;41(5):1184-1192', 'National Cancer Database Analysis of the effect of brachytherapy on overall survival in patients with base of tongue cancer', 'Silva', '2019', '10.1002/hed.25497'),
    '15183475': ('Levendag P, Nijdam W, Noever I, et al. Int J Radiat Oncol Biol Phys 2004;59(3):713-24', 'Brachytherapy versus surgery in carcinoma of tonsillar fossa and/or soft palate: late adverse sequelae and performance status: can we be more selective and obtain better tissue sparing?', 'Levendag', '2004', '10.1016/j.ijrobp.2003.11.032'),
    '23762369': ('Liu Z, Huang S, Zhang D. PLoS One 2013;8(6):e65423', 'High dose rate versus low dose rate brachytherapy for oral cancer--a meta-analysis of clinical trials', 'Liu', '2013', '10.1371/journal.pone.0065423'),
    '40378623': ('Abdulkadir MK, Appalanaido GK, Musa MY, et al. Cancer Radiother 2025;29(3):104626', 'Sole high dose-rate interstitial brachytherapy for early-stage tongue cancer: A systematic review', 'Abdulkadir', '2025', '10.1016/j.canrad.2025.104626'),
    '38108835': ('Draghini L, Lancellotta V, Fionda B, et al. Strahlenther Onkol 2024;200(5):367-376', 'Can interventional radiotherapy (brachytherapy) be an alternative to surgery in early-stage oral cavity cancer? A systematic review', 'Draghini', '2024', '10.1007/s00066-023-02184-5'),
    '40943796': ('Esperouz F, Lorusso M, De Lillo A, et al. J Clin Med 2025;14(17):6033', 'The Role of Brachytherapy in the Management of Oral Squamous Cell Carcinoma: A Systematic Review', 'Esperouz', '2025', '10.3390/jcm14176033'),
    '15921890': ('Umeda M, Komatsubara H, Ojima Y, et al. Int J Oral Maxillofac Surg 2005;34(7):739-44', 'A comparison of brachytherapy and surgery for the treatment of stage I-II squamous cell carcinoma of the tongue', 'Umeda', '2005', '10.1016/j.ijom.2005.02.015'),
    '8969757': ('Pernot M, Hoffstetter S, Peiffert D, et al. Otolaryngol Head Neck Surg 1996;115(6):519-26', 'Role of interstitial brachytherapy in oral and oropharyngeal carcinoma: reflection of a series of 1344 patients treated at the time of initial presentation', 'Pernot', '1996', '10.1016/S0194-59989670006-2'),
    '39911765': ('Schweizer C, Strnad V, Lotter M, et al. Clin Transl Radiat Oncol 2025;51:100922', 'Postoperative brachytherapy alone for 217 patients with early-stage oral cavity squamous cell carcinoma', 'Schweizer', '2025', '10.1016/j.ctro.2025.100922'),
    '41242926': ('Aghili M, Jafari F, Kolahdouzan K, et al. Brachytherapy 2026;25(1):163-172', 'Long-term oncologic outcomes of high-dose-rate interstitial brachytherapy (interventional radiotherapy) in oral tongue squamous cell carcinoma; 15 years of experience from a tertiary cancer center', 'Aghili', '2026', '10.1016/j.brachy.2025.09.009'),
    '40062517': ('García-Consuegra A, Gimeno-Morales M, Cambeiro M, et al. Head Neck 2025;47(8):2166-2173', 'Prospective Registry Trial of Adjuvant High-Dose Rate Brachytherapy in Unirradiated Head and Neck Cancer: 20-Year Data', 'García-Consuegra', '2025', '10.1002/hed.28131'),
    '9652836': ('Miura M, Takeda M, Sasaki T, et al. Int J Radiat Oncol Biol Phys 1998;41(4):763-70', 'Factors affecting mandibular complications in low dose rate brachytherapy for oral tongue carcinoma with special reference to spacer', 'Miura', '1998', '10.1016/s0360-3016(98)00118-7'),
    '41187793': ('Al-Mamgani A, Verduijn GM, Zwijnenburg E, et al. Radiother Oncol 2026;214:111243', 'Brachytherapy (Interventional Radiotherapy) for lip carcinoma: excellent local control, low toxicity profile, and high patient satisfaction - The Dutch experience from four brachytherapy-dedicated head and neck cancer centers', 'Al-Mamgani', '2026', '10.1016/j.radonc.2025.111243'),
    '42795862': ('Ciobănescu O, Crișan AE, Bălan RM, et al. J Clin Med 2026;15(18):7090', 'Radiotherapy in Squamous Cell Carcinoma of the Lip: A Systematic Review of Reported Practices, Clinical Outcomes, and Gaps in Consensus', 'Ciobănescu', '2026', '10.3390/jcm15187090'),
    '24478179': ('Guinot JL, Arribas L, Vendrell JB, et al. Head Neck 2014;36(12):1737-42', 'Prognostic factors in squamous cell lip carcinoma treated with high-dose-rate brachytherapy', 'Guinot', '2014', '10.1002/hed.23529'),
    '22099044': ('Ghadjar P, Bojaxhiu B, Simcock M, et al. Int J Radiat Oncol Biol Phys 2012;83(4):1205-12', 'High dose-rate versus low dose-rate brachytherapy for lip cancer', 'Ghadjar', '2012', '10.1016/j.ijrobp.2011.09.038'),
    '34487765': ('Czerwinski MD, Jansen PP, Zwijnenburg EM, et al. Radiother Oncol 2021;164:20-26', 'Radiotherapy as nose preservation treatment strategy for cancer of the nasal vestibule: The Dutch experience', 'Czerwinski', '2021', '10.1016/j.radonc.2021.08.018'),
    '30458233': ('Czerwinski MD, van Leeuwen RGH, Kaanders JHAM, et al. Int J Radiat Oncol Biol Phys 2019;103(4):913-921', 'Image Guided Brachytherapy for Cancer of the Nasal Vestibule: Local Control and Cosmesis', 'Czerwinski', '2019', '10.1016/j.ijrobp.2018.11.018'),
    '31486400': ('Tagliaferri L, Fionda B, Bussu F, et al. Eur J Dermatol 2019;29(4):417-421', 'Interventional radiotherapy (brachytherapy) for squamous cell carcinoma of the nasal vestibule: a multidisciplinary systematic review', 'Tagliaferri', '2019', '10.1684/ejd.2019.3599'),
    '40147284': ('Canali L, Russo E, Pangallo S, et al. Oral Oncol 2025;164:107270', 'Regional disease control in nasal vestibule squamous cell carcinoma: Systematic review and meta-analysis', 'Canali', '2025', '10.1016/j.oraloncology.2025.107270'),
    '41827816': ('Soror T, Justenhoven PA, Bacorro W, et al. Cancers (Basel) 2026;18(5):883', 'OSIRIS-Nose: Organ Sparing Using Interventional Radiotherapy (Brachytherapy) for Invasive Squamous Cell Cancer of the Nasal Vestibule', 'Soror', '2026', '10.3390/cancers18050883'),
    '41783372': ('Bussu F, Tagliaferri L, Fionda B, et al. Clin Transl Radiat Oncol 2026;58:101136', 'Oncological outcomes involving interventional radiotherapy (brachytherapy) on the primary lesion and surgery on the neck for squamous cell carcinomas of the nasal vestibule', 'Bussu', '2026', '10.1016/j.ctro.2026.101136'),
    '36539317': ('Scheurleer WFJ, Dehnad H, Braunius WW, et al. Brachytherapy 2023;22(2):221-230', 'Long-term oncological follow-up after mold-based pulsed dose rate brachytherapy for early stage squamous cell carcinoma of the nasal vestibule: A single center experience of 68 patients over a 17-year period', 'Scheurleer', '2023', '10.1016/j.brachy.2022.11.009'),
    '40647423': ('Pincet L, Fanchette A, Elmers J, et al. Cancers (Basel) 2025;17(13):2124', 'Systematic Review of Intraoperative Radiotherapy (IORT) in Head and Neck Oncology: Past, Present, and Future Perspectives', 'Pincet', '2025', '10.3390/cancers17132124'),
    '36819819': ('Villafuerte CVL, Ylananb AMD, Wong HVT, et al. Ecancermedicalscience 2022;16:1488', 'Systematic review of intraoperative radiation therapy for head and neck cancer', 'Villafuerte', '2022', '10.3332/ecancer.2022.1488'),
    '42308858': ('Li Z, Yi S, Zhong Y, et al. Oral Oncol 2026;180:108057', 'Long-term outcomes, prognostic factors, and patterns of failure of postoperative adjuvant iodine-125 seed brachytherapy for parotid carcinoma: a large single-institution cohort', 'Li', '2026', '10.1016/j.oraloncology.2026.108057'),
    '33061447': ('Wu C, Li B, Sun G, et al. Onco Targets Ther 2020;13:9657-9666', 'Efficacy and Safety of Iodine-125 Brachytherapy in the Treatment of Recurrent or Metastatic Head and Neck Squamous Cell Carcinoma', 'Wu', '2020', '10.2147/OTT.S269626'),
    '37138362': ('Li Y, Jiang Y, Wang J. Radiat Oncol 2023;18(1):73', 'Safety and efficacy of CT-guided radioactive iodine-125 seed implantation as a salvage treatment for recurrent head and neck cancer after two or more courses of radiotherapy', 'Li', '2023', '10.1186/s13014-023-02254-z'),
    '39928184': ('Li M, Li X, Qiu B, et al. Clin Exp Med 2025;25(1):52', 'Experts consensus on 3D-printing template-assisted CT-guided radioactive iodine-125 seed implantation for recurrent soft tissue carcinoma in China', 'Li', '2025', '10.1007/s10238-025-01575-5'),
    '40472997': ('Hannoun-Levi JM, Strnad V, Eminowicz G, et al. Radiother Oncol 2025;209:110979', 'Salvage brachytherapy for local recurrence of cancer after definitive irradiation: a GEC-ESTRO narrative review', 'Hannoun-Levi', '2025', '10.1016/j.radonc.2025.110979'),
}


def W(page, label):
    """wiki() with a plain "&" in the address, as the page paths have it."""
    return wiki(page, label).replace("&amp;", "&")


PRO = "Head_&_Neck/Protons"
NEU = "Head_&_Neck/Neutrons"
BRA = "Head_&_Neck/Brachytherapy"
OPX = W("Head_&_Neck/Oropharynx", "Oropharynx")
SAL = W("Head_&_Neck/Salivary_gland", "Salivary gland")
REC = W("Head_&_Neck/Recurrent", "Recurrent")
SNA = W("Head_&_Neck/Sinonasal/Overview", "Sinonasal overview")
NPA = W("Head_&_Neck/Nasopharynx/Advanced_Stage", "Nasopharynx, advanced stage")
NPE = W("Head_&_Neck/Nasopharynx/Early_Stage", "Nasopharynx, early stage")
ORC = W("Head_&_Neck/Oral_cavity", "Oral cavity")
SR = "Systematic review"
PROSP = "Prospective cohort"
POOL = "Pooled analysis"


def C(i, note=""):
    """Citation of a PubMed record with its doi and PubMed links."""
    c, title, first, year, doi = _R[i]
    return c + note + sp(PL(title, first, year, pmid=i, doi=doi or None)) + "."


def L(i, label):
    """Short link to a PubMed record (for one-line mentions)."""
    c, title, first, year, doi = _R[i]
    return GR(label, title, first, year, pmid=i)


def A(i, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{i}/")


def F(pmc, label="full text (PMC)"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/")


def N(n, label=None):
    return a(f"https://clinicaltrials.gov/study/{n}", label or n)


BOXES = []


def add(page, *secs):
    BOXES.extend((page, s) for s in secs)


# =================================================================== PROTONS
add(PRO, S("after:General", "Protons vs IMRT: randomised trials", [
    E("MD Anderson-led trial, NCT01893307 (USA, 21 centres)", "IMPT vs IMRT, both with concurrent systemic therapy, stage III-IV (AJCC 7) oropharyngeal cancer", [
        "Randomised phase III, non-inferiority, open label, 2013-2022; 440 patients (221 IMPT, 219 IMRT; 95% p16-positive), bilateral neck; 70 Gy in 33 fractions in both arms. Primary endpoint: progression-free survival (PFS), margin 9 percentage points at 3 years. Stopped at the planned interim analysis when non-inferiority was met.",
        C("41391462"),
        "Median follow-up 3.2 years. PFS (intention to treat) 82.5% vs 83.0% at 3 years and 81.3% vs 76.2% at 5 years: HR 0.88 (0.57-1.35), p=0.005 for non-inferiority.",
        "Overall survival (OS) at 5 years 90.9% vs 81.0%: HR 0.58 (0.34-0.99), p=0.045; per protocol HR 0.55 (0.30-1.03), p=0.057. Disease control did not differ: 5-year local recurrence 2.9% vs 5.6%, regional 3.4% vs 3.2%, distant 9.1% vs 8.9%. Deaths called treatment-related 3 vs 6, from disease progression 9 vs 18.",
        "Toxicity (per protocol, 160 IMPT and 136 IMRT, not adjusted for multiplicity): gastrostomy dependence 60 days after the start of treatment 26.8% vs 40.2% (p=0.018), at 1 year 0 vs 4 patients; grade 3 dysphagia 34% vs 49% (text and table; the abstract prints 31%), grade 3 xerostomia 33% vs 45%, grade 3-4 lymphopenia 76% vs 89%. Grade 3 oral mucositis 41% vs 44% and dermatitis 24% vs 18%. New grade 3 or worse toxicity after 90 days was uncommon in both arms.",
        "Crossover before treatment, mostly for insurance reasons: 35 of 195 patients assigned to IMPT had IMRT (18%) and 66 of 202 assigned to IMRT had IMPT (33%); 43 withdrew before treatment.",
        "Authors' conclusion: IMPT is non-inferior for PFS, with better OS and less high-grade toxicity, and is a new standard-of-care option.",
    ], read=[A("41391462"), F("PMC12812248")], tags=[NONINF]),
    E("TORPEdO, CRUK/18/010 (UK, 20 hospitals)", "IMPT vs IMRT, both with cisplatin 100 mg/m2 x 2, locally advanced oropharyngeal cancer", [
        "Randomised phase III, superiority, 2:1, 2020-2023; 205 patients (136 IMPT, 69 IMRT; 48% T3-4); 70 Gy in 33 fractions. Co-primary endpoints at 12 months: gastrostomy dependence or weight loss of 20% or more; University of Washington quality-of-life (UW-QoL) physical composite score.",
        C("41875914"),
        "Gastrostomy dependence at 12 months 2% (2/119) vs 2% (1/59); severe weight loss 18% (20/110) vs 6% (3/53); combined odds ratio 2.80 (97.5% CI 0.75-10.4), p=0.079.",
        "UW-QoL physical composite at 12 months 78.3 vs 77.1: difference 1.3 (97.5% CI -3.7 to 6.2), p=0.56.",
        "Median follow-up 28.3 months: 24-month freedom from locoregional recurrence 94% vs 97%, HR 2.6 (95% CI 0.5-12.4), p=0.24; OS 95% vs 95%, HR 1.6 (0.4-5.9), p=0.47. No treatment-related deaths.",
        "Grade 3 radiotherapy-related events 50% vs 72% (p=.0035): acute mucositis or pain 37% vs 54%, acute dysphagia 12% vs 24%. Late grade 3 events 25% vs 14% (p=.081); 18% vs 6% when hearing loss and weight loss are left out (p=.029). Feeding tube at any time 45% vs 58%. (Figures of this paragraph from news reports of the paper.)",
        "Quality of life over 24 months (ESTRO 2026, abstract 696): no clinically significant differences in mean scores at 3, 12 and 24 months.",
        "Authors' conclusion: late quality of life, tube dependence, control and survival were similar; where IMPT is not in routine use for this disease, IMRT remains the standard of care.",
    ], read=[A("41875914"), ("ASCO Post report of the paper", "https://ascopost.com/articles/2026/04-april/impt-vs-imrt-in-oropharyngeal-cancer/"),
             ("CancerNetwork report", "https://www.cancernetwork.com/view/intensity-modulated-radiation-proton-therapy-show-similar-opscc-outcomes"),
             ("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/701322381/554/")]),
    E("Memorial Sloan Kettering-led trial, NCT02923570 (USA)", "protons vs IMRT, resected lateralised cancers needing unilateral RT", [
        "Randomised phase II, 98 analysable patients (54 vs 44); 60 Gy in 30 fractions, elective regions 54 Gy. Primary endpoint: clinician-graded acute mucositis of grade 2 or more.",
        C("42690689"),
        "Median follow-up 27.2 months. Acute grade 2 or worse mucositis 7.4% vs 22.7% (P=0.03), dysgeusia 9.3% vs 31.8% (P=0.005); grade 3 dermatitis and grade 2 dysphagia similar; no grade 3 late events.",
        "Patient-reported outcomes went the same way with wide confidence intervals, not significant. Three-year local control, PFS and OS did not differ.",
    ], read=[A("42690689")], tags=[RP2, ABS]),
], intro="Two phase III trials of the same question reached different conclusions. In the American trial PFS was non-inferior, OS (a secondary endpoint) favoured protons and the toxicity gain was acute; in TORPEdO acute grade 3 toxicity was also lower with protons, but the late co-primary endpoints were not improved."))

add(PRO, S("after:General", "Reading the two phase III trials together", [
    E("You 2026 (China)", "pooled published data: the two phase III trials plus one matched cohort, 342 IMPT and 303 IMRT patients as treated", [
        C("42901049"),
        "Acute grade 3 dysphagia 24% vs 40.9%: risk ratio 0.65 (0.51-0.84), I2=0%. Grade 3 xerostomia or oral dryness 19.9% vs 32.5%: 0.72 (0.54-0.95).",
        "No clear difference in locoregional recurrence (HR 1.37, 0.56-3.36), PFS (0.90, 0.61-1.33) or OS (0.79, 0.32-1.98; I2=47%); 12-month gastrostomy dependence RR 0.32 (0.08-1.28); weight loss of 20% or more RR 1.05 (0.12-9.38; I2=85.7%).",
        "The authors note that crossover driven by insurance could have inflated the survival benefit in the American trial (not directly tested there), and that TORPEdO may be too small and too short to exclude late differences. Their conclusion: the main gain of IMPT is less acute toxicity, not better control.",
    ], read=[A("42901049"), F("PMC13717858")], tags=[META]),
    E("Comment and correspondence, 2026", "titles only; these texts could not be read, so their arguments are not summarised", [
        "On the American trial: Lancet comment " + L("41519583", "Jensen and Grau") + "; letters " + L("42134353", "McBride") + ", " + L("42134350", "Sher") + "; " + L("42134352", "authors' reply") + ".",
        "On TORPEdO: Lancet comment " + L("41875915", "Vargas") + "; letter " + L("42532059", "De Luca") + "; " + L("42532061", "authors' reply") + ".",
        "On both: " + L("42706355", "DEGRO Head and Neck Cancer Working Group recommendation") + " (Germany), " + L("42874015", "J Clin Oncol") + ", and a Red Journal series: " + L("42874648", "protons or photons will do the job") + ", " + L("42874650", "Frank") + ", " + L("42874647", "Bahig") + ", " + L("42874649", "Riaz") + ".",
    ]),
]))

add(PRO, S("after:General", "Patient-reported outcomes", [
    E("Work outcomes in the American trial (Smith 2021)", "IMPT vs IMRT, 147 randomised patients (69 vs 78) with questionnaires", [
        C("34285958"),
        "Working before treatment 60% vs 57%; at 1 year 71% vs 54%; at 2 years 78% (18/23) vs 52% (13/25), between-arm P=0.06. Pre-specified secondary aim; small numbers at 2 years.",
    ], read=[A("34285958")], tags=[ABS]),
    E("Yahya 2023", "systematic review of quality of life after protons for oropharyngeal cancer", [
        C("37190180"),
        "Seven reports, five comparing with photons, none randomised. Most significant differences favoured protons (xerostomia, cough, dysgeusia, appetite); fatigue, pain, sleep and mouth sores did not differ. Scores improved after treatment but did not appear to return to baseline.",
    ], read=[A("37190180")], tags=[SR, ABS]),
    E("Cao 2021 (MD Anderson)", "self-reported xerostomia, IMPT (103) vs IMRT (429) for oropharyngeal cancer", [
        C("33839202"),
        "Median follow-up 36.2 months. Moderate to severe xerostomia similar up to 18 months, then less with IMPT: 6% vs 20% at 18-24 months (p=0.025) and at 24-36 months (p=0.01). Late xerostomia went with oral cavity dose, not with salivary gland dose.",
    ], read=[A("33839202")], tags=[RETRO, ABS]),
    E("Grant 2020 (MD Anderson)", "swallowing (MDADI) after definitive IMPT for oropharyngeal cancer", [
        C("32361662"),
        "71 patients, single arm. Mean composite score 88.2 at baseline, 59.6 in week 6, 80.5 at 12 months, 80.1 at 24 months; described by the authors as comparable with photon series.",
    ], read=[A("32361662")], tags=[PROSP, ABS]),
]))

add(PRO, S("after:General", "Osteoradionecrosis and brain necrosis: no advantage shown for protons", [
    E("Yang 2026 (Memorial Sloan Kettering)", "osteoradionecrosis (ORN) after protons (175) vs IMRT (1,389), oropharyngeal cancer 2013-2023", [
        C("41296362"),
        "Any-grade ORN at 3 years 6.36% vs 2.69%: HR 2.62 (1.39-4.93); definitive RT 7.47% vs 2.38%: HR 3.62 (1.85-7.09). Multivariable: protons HR 2.92 (1.55-5.50), concurrent chemotherapy 3.29 (1.03-10.50), smoking 2.33 (1.38-3.92). Grade 3 or worse in 0.67%, without an apparent difference by modality.",
        "Retrospective; the proton group includes older uniform scanning. The authors call the finding exploratory. " + L("41854597", "Correspondence from MD Anderson") + " (text not read). In the randomised American trial grade 3 ORN was 1 patient vs 2.",
    ], read=[A("41296362")], tags=[RETRO, ABS]),
    E("Treechairusame 2025 (Memorial Sloan Kettering)", "ORN after postoperative protons (53) vs IMRT (426), oral cavity cancer", [
        C("40782527"),
        "Median follow-up 35 months. ORN 11.3% vs 11%; 3-year cumulative incidence 11.4% vs 9.6% (P=0.550). The extent of mandibular surgery was the significant risk factor (P&lt;0.001).",
    ], read=[A("40782527")], tags=[RETRO, ABS]),
    E("Chiu 2024 (Taiwan)", "ORN after proton therapy for head and neck cancer", [
        C("38035508"),
        "17 studies pooled: ORN of grade 3 or more 0.01 (95% CI 0.01-0.03); no difference between IMPT and passive or 3D protons (p=0.15).",
    ], read=[A("38035508")], tags=[META, ABS]),
    E("Yang 2022 (Mayo Clinic)", "effective RBE of protons for mandibular ORN", [
        C("35311159"),
        "335 patients treated with scanned protons matched to 335 with VMAT (9 and 26 ORN events in the parent cohort of 1,266). Estimated RBE 1.58 (1.34-1.64) at 40 Gy, 1.34 (1.23-1.40) at 50 Gy and 1.24 (1.15-1.26) at 60 Gy(RBE 1.1), so above the clinical 1.1. A " + L("42624220", "2026 re-analysis of the same patients") + " with causal machine learning gave 1.61, 1.30 and 1.13.",
        "Hypothesis-generating: few events, one institution, residual imbalance after matching.",
    ], read=[A("35311159"), A("42624220", "2026 abstract")], tags=[RETRO, ABS]),
    E("Cheng 2026 (Memorial Sloan Kettering)", "brain necrosis after protons (79) vs IMRT (177) for nasopharyngeal cancer", [
        C("42945740"),
        "Median follow-up 43 and 87 months. Five-year cumulative incidence 9.7% vs 5.2% (P=.2342); HR 1.85 (0.60-5.68). T4 disease was the associated factor (HR 8.48, 1.83-39.30).",
        "Temporal lobe necrosis after protons to the skull base: 5.6% of 234 patients, 4.6% estimated at 2 years (" + L("32582816", "Kitpanit 2020") + "). Similar after protons and VMAT in 483 Taiwanese patients, 4.7% vs 6.3% (p=0.76) (" + L("37735389", "Liu 2023") + ").",
    ], read=[A("42945740"), A("32582816", "Kitpanit abstract"), A("37735389", "Liu abstract")], tags=[RETRO, ABS]),
]))

add(PRO, S("after:Specific_Sites", "Unilateral neck, postoperative and skull base", [
    E("Proton Collaborative Group registry (Mumaw 2024, USA)", "unilateral protons for oropharyngeal cancer", [
        C("37922991"),
        "41 patients at 12 institutions (37% treated for recurrence); median 69.96 Gy(RBE); mean follow-up only 14.7 months. One contralateral neck failure (2.4%); 1-year locoregional control 88.9%. Grade 3 dysphagia or oesophagitis in 20%.",
    ], read=[A("37922991")], tags=[PROSP, ABS]),
    E("Romesser 2016 (USA)", "ipsilateral RT for salivary gland or skin cancer: protons (18) vs IMRT (23)", [
        C("26867969"),
        "Mean oral cavity dose 0.94 vs 20.6 Gy. Acute grade 2 or worse dysgeusia 5.6% vs 65.2%, mucositis 16.7% vs 52.2%, nausea 11.1% vs 56.5%. A Mayo Clinic series of 40 patients also reported less patient-reported acute deterioration with IMPT than with VMAT (" + L("34859516", "Jeans 2022") + "). The randomised phase II trial above has since confirmed less acute mucositis and dysgeusia, with smaller differences.",
    ], read=[A("26867969"), A("34859516", "Jeans abstract")], tags=[RETRO, ABS]),
    E("Kubes 2024 (Czech Republic)", "postoperative IMPT for p16-positive tonsil cancer", [
        C("39198306"),
        "47 patients, median 66 Gy in 33 fractions, median follow-up 4.2 years: 5-year OS 95.7%, local control 100%; late grade 2 xerostomia 10.6%; one patient became PEG-dependent.",
    ], read=[A("39198306")], tags=[RETRO, ABS]),
    E("PROG 85-26 (USA)", "70 vs 76 Gy(RBE) proton-based RT, chondrosarcoma of the skull base or cervical spine", [
        "Randomised dose-escalation trial, 1987-2007; 105 patients (46 vs 59). Primary endpoint: local failure.",
        C("41414803"),
        "Median follow-up 29.2 years. Local failure at 5, 10 and 20 years 7%, 9% and 11% (70 Gy) vs 10%, 15% and 19% (76 Gy), P=.16; no OS benefit (P=.28). Late grade 3 or worse injury 11% vs 24% (P=.13).",
        "Conclusion: protons are effective, dose escalation brought no apparent benefit.",
    ], read=[A("41414803")], tags=[ABS]),
    E("Other sites", "main results are on the site pages", [
        "Nasopharynx: no randomised result of protons vs IMRT could be found; three phase III trials are registered (" + N("NCT07340515") + ", " + N("NCT07000643") + ", " + N("NCT07578727") + "). Largest matched cohort: 276 IMPT vs 276 VMAT in Taiwan, all-cause mortality HR 0.31 (0.15-0.62) and tube feeding HR 0.31 (0.18-0.55), with a risk of selection (" + L("39586359", "Wu 2025") + "). See " + NPA + ".",
        "Sinonasal: pooled proton data in 756 patients, late grade 3 or worse events 35.3% (" + L("39853705", "Vasudevan 2025") + "). See " + SNA + ".",
        "Adenoid cystic carcinoma: 129 patients in Italy, 5-year local control 84% (" + L("40957490", "Vischioni 2025") + "); 79 patients in an American registry, 3-year locoregional control 98% (" + L("42205853", "McGee 2026") + "). See " + SAL + ".",
        "Reirradiation: multicentre phase II trial of 85 patients (" + L("42963935", "Dee 2026") + "); see " + REC + ".",
    ], read=[A("39586359", "Wu abstract"), A("39853705", "Vasudevan abstract"), A("40957490", "Vischioni abstract"), A("42205853", "McGee abstract")]),
]))

add(PRO, G("after:Treatment_Planning", "Netherlands: national indication protocol for protons in head and neck cancer (NIPP-HNC, approved 2017, published 2021)", [
    ("Who:", "primary tumour of the pharynx, larynx or oral cavity, no distant metastases, curative intent, definitive RT with or without chemotherapy or cetuximab. " + refs(
        L("34285961", "Langendijk 2021 (protocol and models)"), L("32768508", "Tambas 2020 (first experience)")), "no grade given"),
    ("How:", "an optimised photon plan is compared with a robust proton plan by NTCP models for three endpoints at 6 months: patient-rated moderate to severe xerostomia, dysphagia of grade 2 or more, and tube feeding (grade 3). The comparison is made only if zero proton dose to the organs at risk could reach a threshold.", "no grade given"),
    ("Thresholds:", "protons if the NTCP gain is at least 10 percentage points for a grade 2 endpoint, 5 for grade 3 or 2 for grade 4; or if two endpoints of the same grade add up to 15, 7.5 or 3 points. The summation limits were chosen by agreement.", "no grade given"),
    ("Consequence:", "patients who qualify are fully reimbursed. A later check in 100 patients of the three Dutch centres found the selection robust against treatment errors (" + L("39069084", "Rojo-Santiago 2024") + ").", "")],
    "Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8270079/", "full text (PMC)") + "."))

add(PRO, S("after:Treatment_Planning", "Selecting patients by plan comparison", [
    E("Tambas 2020 (Netherlands)", "first use of the Dutch protocol", [
        C("32768508"),
        "227 patients in 2018-2019: 141 (62%) qualified for a plan comparison and 80 (35%) for protons, mostly for dysphagia-related endpoints; more often with advanced disease, pharyngeal tumours or baseline complaints.",
    ], read=[A("32768508")], tags=[ABS]),
    E("DAHANCA 35, selection (Denmark, Hansen 2024)", "local plan comparison vs the plan finally made at the proton centre", [
        C("37479061"),
        "63 patients chosen for an NTCP gain above 5 points in 6-month grade 2 dysphagia or xerostomia. The mean gain fell from 6.9 to 5.3 points for dysphagia (p=0.01) and from 7.3 to 4.9 for xerostomia (p=0.03) in the clinical plan; 38 of 63 still had at least 5 points.",
    ], read=[A("37479061")], tags=[ABS]),
    E("DAHANCA 35, pilot (Denmark, Nowicka-Matus 2024)", "protons (62) vs matched photon patients (124)", [
        C("39189000"),
        "Weight loss at the end of treatment 3% vs 5% (p&lt;0.001). More grade 3 skin reaction (risk ratio 1.9, 1.01-3.5) and grade 3 mucositis (1.5, 1.3-1.7) with protons, resolved at 2 months. No difference in opioids, feeding tubes or admissions.",
        "The randomised trial (" + N("NCT04607694") + ", 600 patients planned) had no published result in December 2026; its design is described by " + L("37871751", "Friborg 2024") + ".",
    ], read=[A("39189000"), ("ClinicalTrials.gov", "https://clinicaltrials.gov/study/NCT04607694")], tags=["Matched cohort", ABS]),
    E("Elicin 2026 (Switzerland)", "what patients ask for before they accept referral for protons", [
        C("43234051"),
        "97 patients; 56.7% would accept referral in principle. At the NTCP thresholds now used for selection only 20-34% considered the benefit sufficient.",
    ], read=[A("43234051")], tags=[PROSP, ABS]),
]))

add(PRO, G("after:Treatment_Planning", "Consensus and policy statements on protons in head and neck cancer, 2019-2026", [
    ("PTCOG 2021, oropharynx, postoperative, nasopharynx, sinonasal:", "consider protons whenever feasible, with trial entry encouraged; for nasopharyngeal and sinonasal tumours use the most advanced planning, imaging and adaptation to limit neurotoxicity. " + refs(
        L("34285938", "Lin 2021 (guideline)"), L("27342249", "Blanchard 2016"), L("26867969", "Romesser 2016")), "expert opinion; no grades"),
    ("PTCOG 2021, reirradiation:", "weigh risks and benefits patient by patient; enter a trial whenever possible.", "expert opinion; no grades"),
    ("DAHANCA 2025 radiotherapy guidelines (Denmark):", "candidates are identified at the local department, often with a comparative photon-proton plan and NTCP models; CTV coverage is secured by robust (worst-case) evaluation, not by a PTV. No list of indications and no NTCP cut-off is given.", "no grade given"),
    ("NHS England 2019 (URN 1873):", "protons for head and neck cancer in adults not routinely commissioned, outside the existing skull base policy, for lack of evidence.", "commissioning policy"),
    ("SEOR-SPROMP 2026 (Spain):", "RAND/UCLA consensus over 13 domains: of 61 statements kept, 53 rated protons appropriate, 6 uncertain and 2 inappropriate; selected head and neck cancers and reirradiation are among the appropriate indications. " + refs(L("42225998", "Conde-Moreno 2026")), "appropriateness rating"),
    ("ASTRO:", "model policy on proton beam therapy: " + a("https://www.astro.org/ASTRO/media/ASTRO/Daily%20Practice/PDFs/ASTROPBTModelPolicy.pdf", "link") + ".", "")],
    "Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8270078/", "PTCOG full text (PMC)") + "; "
    + a("https://www.sundhed.dk/assets-cms/media/e2pkmgwm/dahanca-radiotherapy-guidline-v20_admgodk_121225.pdf", "DAHANCA guideline (PDF)") + "; "
    + a("https://www.england.nhs.uk/wp-content/uploads/2019/07/1873-cc-policy-statement-proton-beam-therapy-for-head-and-neck-cancer-in-adults.pdf", "NHS England policy (PDF)") + "; "
    + a("https://pubmed.ncbi.nlm.nih.gov/42225998/", "SEOR-SPROMP abstract") + ". The PTCOG, NHS England and Dutch texts are older than the two phase III trials."))

add(PRO, S("after:Review", "Meta-analyses, protons vs photons", [
    E("Vasudevan 2024 (USA)", "protons (606) vs IMRT (2,481), 11 comparative studies in head and neck cancer", [
        C("39007360"),
        "Less grade 2 toxicity with protons: mucositis OR 0.44, dysgeusia 0.35, dysphagia 0.36, pain 0.34, weight loss 0.54; grade 3 dysphagia OR 0.44 (p&lt;0.0001).",
        "OS also favoured protons (5-year HR 0.78, p=0.004), as did disease-free survival (5-year HR 0.81, p=0.03). Published before both phase III trials: selection of patients for protons is a possible explanation.",
    ], read=[A("39007360")], tags=[META, ABS]),
    E("Razavian 2025 (USA)", "protons for oropharyngeal cancer, 18 studies (16 retrospective), 956 patients", [
        C("40084320"),
        "Pooled acute grade 3 or worse: mucositis 32%, dermatitis 19%, dysphagia 13%, xerostomia 1.3%. Late grade 3 or worse: xerostomia 1.1%, dysphagia 1.6%.",
        "Compared with IMRT: acute feeding tube 21% vs 31% (P=0.0012), long-term tube 1.4% vs 2.7% (P=0.24). OS at 3 years 96%, PFS 86%.",
    ], read=[A("40084320")], tags=[META, ABS]),
    E("Ma 2026 (China)", "umbrella review of 17 meta-analyses of protons vs photons in 11 cancers", [
        C("41831626"),
        "Better outcome and less toxicity were reported for protons in some head and neck sites, but of 65 outcomes from two-arm studies only 2 had moderate certainty of evidence; the other 63 were low or very low.",
    ], read=[A("41831626")], tags=[META, ABS]),
    E("Cost-effectiveness", "systematic review of ten studies (Bharathi 2023)", [
        "Cost per QALY gained ranged from 4,436 to 695,000 US dollars, depending mainly on patient selection. " + L("38019221", "Bharathi 2023") + ".",
    ], read=[A("38019221")], tags=[SR, ABS]),
]))

add(PRO, S("after:Review", "Largest comparative cohorts, protons vs photons", [
    E("Kim 2022 (Pennsylvania)", "protons (95) vs IMRT (485), concurrent chemoradiotherapy for head and neck cancer", [
        C("35822438"),
        "Adjusted: acute grade 3 or worse toxicity RR 0.60 (0.41-0.88), printed p=0.06; grade 2 dysgeusia RR 0.67 (0.53-0.84), p=0.004.",
    ], read=[A("35822438")], tags=[RETRO, ABS]),
    E("Manzar 2020 (Mayo Clinic)", "IMPT (46) vs VMAT (259), oropharyngeal cancer", [
        C("32234612"),
        "PEG placement OR 0.27 (0.12-0.59), admission within 60 days OR 0.21 (0.07-0.6), both in favour of IMPT; less pain and mucositis, but more mucosal infection. Fewer heavy smokers in the IMPT group.",
    ], read=[A("32234612")], tags=[RETRO, ABS]),
    E("Youssef 2022 (Memorial Sloan Kettering)", "IMPT (58) vs IMRT (234), oropharyngeal cancer, 93% p16-positive", [
        C("36367724", " (erratum 2022;5(12):e2250485)"),
        "Median follow-up 26 months. Three-year OS 97% vs 91% (P=.18), PFS 82% vs 85% (P=.62), locoregional recurrence 5% vs 4% (P=.59). Less acute grade 2 oral pain (72% vs 93%) and dysgeusia (28% vs 57%) with IMPT; no difference in chronic grade 3 toxicity.",
    ], read=[A("36367724")], tags=[RETRO, ABS]),
    E("Blanchard 2016 (MD Anderson)", "IMPT (50) vs IMRT (100), matched, oropharyngeal cancer", [
        C("27342249"),
        "Median follow-up 32 months. Grade 3 weight loss or gastrostomy at 1 year OR 0.23 (0.07-0.73), p=0.01. OS HR 0.55 (0.12-2.50) and PFS HR 1.02 (0.41-2.54), no difference. TORPEdO later tested a similar endpoint and did not confirm it.",
    ], read=[A("27342249")], tags=["Matched cohort", ABS]),
]))

add(PRO, S("after:Charged_Particles", "Carbon ions: randomised trials are registered, none has reported in head and neck cancer", [
    E("Randomised trials without results (December 2026)", "status on ClinicalTrials.gov", [
        "ETOILE (France, Italy), " + N("NCT02838602") + ": phase III, carbon ions vs photons or protons, inoperable or incompletely resected (R2) sarcoma and adenoid cystic carcinoma, any site, 250 patients planned, primary endpoint PFS; recruiting (" + L("35606739", "protocol") + ").",
        "HIT-1 (Heidelberg), " + N("NCT01182779") + ": phase III, carbon ions vs protons for skull base chordoma, 319 planned (" + L("21054824", "protocol") + "); parallel trial in low- and intermediate-grade chondrosarcoma, " + N("NCT01182753") + ", 154 planned (" + L("21050498", "protocol") + "). Status of both: unknown.",
        "ACCO (Heidelberg), " + N("NCT04214366") + ": randomised phase II, carbon ions alone vs IMRT plus carbon boost for adenoid cystic carcinoma, 314 planned; recruiting (" + L("34266402", "protocol") + ").",
        "CARE (Heidelberg), " + N("NCT04185974") + ": randomised phase II, carbon vs photon reirradiation, 72 planned; recruiting (" + L("32758267", "protocol") + "); see " + REC + ".",
        "Nasopharynx: " + N("NCT06846450") + " (phase III, IMRT vs IMRT or IMPT plus carbon ions, 470 planned, recruiting) and " + N("NCT04528394") + " (photon vs proton base plan, both with a carbon boost, 136 patients, completed, no publication found). See " + NPA + ".",
        "PTCOG count of open carbon-ion studies, early 2026: 36 studies, 5 of them phase III; 5 in head and neck cancer (" + L("42893060", "Holtzman 2026") + ").",
    ], read=[("ClinicalTrials.gov, ETOILE", "https://clinicaltrials.gov/study/NCT02838602"), A("35606739", "ETOILE abstract"), A("42893060", "PTCOG abstract")]),
]))

add(PRO, S("after:Charged_Particles", "Carbon ions: prospective trials and largest series", [
    E("COSMIC (Heidelberg, Jensen 2015)", "24 Gy(RBE) carbon ions then 50 Gy IMRT, salivary gland tumours", [
        "Phase II, 53 evaluable patients (89% adenoid cystic, 57% T4). Primary endpoint: grade 3 mucositis.",
        C("26279022"),
        "Median follow-up 42 months. Grade 3 mucositis 26%; 3-year locoregional control 81.9%, PFS 57.9%, OS 78.4%. One grade 4 carotid haemorrhage; grade 1 brain necrosis in 6%.",
    ], read=[A("26279022")], tags=[SA2, ABS]),
    E("ACCEPT (Heidelberg, Adeberg 2020)", "cetuximab with IMRT 54 Gy and a 24 Gy(RBE) carbon boost, adenoid cystic carcinoma", [
        C("31586664"),
        "Phase I/II, 23 patients, median follow-up 38.5 months: 3-year disease-free survival 67%; in-field relapse 22%, distant metastases 26%; grade 3 dermatitis 22%, rash 17%. The pre-set feasibility criterion was not met.",
    ], read=[A("31586664")], tags=[SA2, ABS]),
    E("HIT-SNT (Heidelberg, Weusthof 2024)", "IMRT 50 Gy plus 24 Gy(RBE) carbon boost, unresectable or incompletely resected sinonasal carcinoma", [
        C("37866761"),
        "35 patients: grade 3 mucositis 12%; 2-year OS 79.4%, local PFS 61.8%. See " + SNA + ".",
    ], read=[A("37866761")], tags=[SA2, ABS]),
    E("TPF-C-HIT (Heidelberg, Hauswald 2018)", "TPF induction, then cetuximab with IMRT and a carbon boost, squamous cancer of the oropharynx, hypopharynx and larynx", [
        C("30370340"),
        "Closed early for slow accrual with 8 of 50 planned patients; no conclusion on efficacy is possible.",
    ], read=[A("30370340"), A("21595970", "protocol abstract")], tags=[SA2, ABS]),
    E("J-CROS 1402 HN (Japan, 4 centres, 2003-2014)", "carbon ions alone, usually 16 fractions, non-squamous tumours", [
        "Adenoid cystic carcinoma, 289 patients (69% T4), median 64 Gy(RBE), follow-up 30 months: 5-year OS 74%, PFS 44%, local control 68%; late grade 3 or worse toxicity 15%, two fatal bleeds. " + C("29413278"),
        "Mucosal melanoma, 260 patients, median 57.6 Gy(RBE), follow-up 22 months: 2-year OS 69.4%, local control 83.9%; late grade 3 in 27 and grade 4 in 7 patients (5 with blindness in one eye). " + C("28332989"),
        "Adenocarcinoma, 47 patients, follow-up 51 months: 5-year OS 60.4%, local control 79.3%; grade 4 visual loss in 4. " + C("28871995"),
    ], read=[A("29413278", "adenoid cystic, abstract"), A("28332989", "melanoma, abstract"), A("28871995", "adenocarcinoma, abstract")], tags=[RETRO, ABS]),
    E("Heidelberg adenoid cystic series (Jensen 2015-2016)", "IMRT plus carbon boost", [
        "309 patients (60% T4), median follow-up 33.9 months: 5-year locoregional control 58.5%, PFS 56.1%, OS 74.6%. " + C("26164774"),
        "Carbon boost (58) vs photons only (37), allocated by availability: 5-year locoregional control 59.6% vs 39.9%, OS 76.5% vs 58.7%; not randomised. " + C("26043145"),
    ], read=[A("26164774", "309 patients, abstract"), A("26043145", "comparison, abstract")], tags=[RETRO, ABS]),
    E("Shirai 2017 (Gunma, Japan)", "carbon ions, mostly 64 Gy(RBE) in 16 fractions, non-squamous cancers", [
        C("28730646"),
        "35 patients (60% adenoid cystic), median follow-up 39 months: 3-year local control 93%, OS 88%; late mucositis grade 2 in 11 patients and grade 3 in one.",
    ], read=[A("28730646")], tags=[PROSP, ABS]),
    E("Osteoradionecrosis after carbon ions", "two small Norwegian cohorts with adenoid cystic carcinoma (Storaas 2025)", [
        "Grade 3 ORN in 3 of 6 patients after carbon ions vs 1 of 18 after photons (p=0.05). " + L("39813173", "Storaas 2025") + ".",
    ], read=[A("39813173")], tags=[RETRO, ABS]),
], intro="No randomised comparison exists, so these results cannot separate the effect of the beam from selection."))

add(PRO, S("after:Charged_Particles", "Carbon ions: meta-analyses of observational data", [
    E("Jang 2024 (Korea, Japan, Taiwan)", "protons (947) vs carbon ions (910), 18 comparative studies, all sites", [
        C("38396380"),
        "Local control HR 0.690 (0.493-0.967, p=0.031) with carbon ions as reference; OS HR 1.183 (0.872-1.607); adverse events OR 1.097 (0.744-1.616). No significant difference in the head and neck or in the chordoma and chondrosarcoma subgroups.",
    ], read=[A("38396380")], tags=[META, ABS]),
    E("Zhang 2020 (Shanghai)", "sinonasal cancer, 2,282 patients in 44 single-modality studies", [
        C("32936975"),
        "Three-year OS 75.1% with carbon ions, 66.2% with protons, 63.8% with IMRT; local control 80.2%, 72.9% and 67.8%. Unadjusted comparison across studies.",
    ], read=[A("32936975")], tags=[META, ABS]),
    E("Adenoid cystic carcinoma", "particle therapy, two reviews", [
        "Tan 2024: 14 studies, 1,297 patients: 5-year OS 77% (73-82), local control 73% (61-85), late grade 3 or worse toxicity 8%. " + C("38773763"),
        "Rohit 2025: 44 studies. Median 5-year local control 57-61% after fast neutrons, 76% after protons, 68.6% after carbon ions; the reviewers prefer protons or carbon ions. " + C("40876761"),
    ], read=[A("38773763", "Tan abstract"), A("40876761", "Rohit abstract")], tags=[META, ABS]),
    E("Skull base chordoma and chondrosarcoma", "three reviews of observational series", [
        "Chordoma, protons (671) vs carbon ions (474): no difference in 5-year local control or OS. " + C("39644344"),
        "Chordoma, particles vs photon-based RT, 30 articles: 5-year PFS 67.8% vs 40.2% (p=0.0004), OS not different; brain necrosis 8-50% vs 0-4%. " + C("39061207"),
        "Chondrosarcoma, particles, 21 articles: 5-year OS 93.9%, local control 90.1%; temporal lobe necrosis 1-18%. " + C("38567162"),
        "Target volumes for skull base chordoma: PTCOG consensus, " + L("42799736", "McDonald 2026") + ".",
    ], read=[A("39644344", "Rodrigues abstract"), A("39061207", "Saito abstract"), A("38567162", "Nakamura abstract")], tags=[META, ABS]),
]))

# =================================================================== NEUTRONS
add(NEU, S("top", "Fast neutrons in squamous cancer: the other randomised trials", [
    E("MRC Hammersmith trial (UK, Catterall 1975)", "fast neutrons vs photons, advanced head and neck tumours", [
        C("1095114"),
        "102 patients (52 vs 50). Complete local regression 37/52 vs 16/50; later local recurrence in none of the 37 vs 9 of the 16. No significant difference in mortality or complications. A " + L("871702", "second report") + " followed in 1977 (no abstract).",
        "This is the positive trial behind the later programmes; none of the larger trials below reproduced its lasting local control.",
    ], read=[A("1095114")], tags=[ABS]),
    E("Edinburgh trial (UK, MacDougall 1990)", "neutrons vs photons, cancer of the oral cavity, oropharynx, larynx or hypopharynx", [
        "Randomised, 1977-1984; 165 patients (85 vs 80), minimum follow-up 5 years.",
        C("2125513"),
        "Local control 44% vs 45%. Five-year survival 24% vs 34%, actuarial 10-year survival 14% vs 30%. Necrosis was more common after neutrons, and seven such patients died vs none after photons.",
        "Earlier report (" + L("3102414", "Duncan 1987") + "): 2-year local disease-free rate 29.4% vs 41.3%; acute mucosal reactions worse with photons.",
    ], read=[A("2125513"), A("3102414", "1987 abstract")], tags=[ABS]),
    E("European multicentre trial (Edinburgh, Amsterdam and others, Duncan 1984)", "neutrons vs photons, locally advanced squamous cancer", [
        C("6441194"),
        "No significant difference in local control, salvage surgery or late morbidity; larynx cancer patients survived longer after photons. The abstract prints no figures. The " + L("3793545", "Amsterdam final report") + " draws the same conclusion.",
    ], read=[A("6441194"), A("3793545", "Amsterdam abstract")], tags=[ABS]),
    E("RTOG neutron-only trial (USA, Griffin 1984)", "neutrons (26) vs photons (14), unresectable cancer", [
        C("6439700"),
        "Complete response 52% vs 17% (p=.04); 2-year survival 25% vs 0%; major complications 18% vs 33% (not significant). Forty patients only.",
    ], read=[A("6439700")], tags=[ABS]),
    E("MD Anderson TAMVEC trial (USA, Maor 1983)", "two neutron plus three photon fractions a week vs photons, inoperable cancer", [
        C("6350242"),
        "95 patients, 1977-1980. Complete regression 80% vs 68%; local control 44% vs 41%; survival 20% vs 17%; four complications in each arm.",
    ], read=[A("6350242")], tags=[ABS]),
    E("RTOG 78-08 (USA, Maor 1986)", "neutron boost vs photon boost after 45-50 Gy photons", [
        C("3082179"),
        "115 evaluable patients (57 vs 58). Complete response 60% vs 64%; 2-year local disease-free rate 20% vs 31%; 2-year survival 32% vs 41%; severe complications 16% vs 7%. No difference was significant, and there was no evidence of benefit.",
    ], read=[A("3082179")], tags=[ABS]),
    E("RTOG mixed-beam trial, neck nodes (USA, Griffin 1983)", "neutrons plus photons (111) vs photons (88), measurable cervical nodes", [
        C("6350243"),
        "Subset of the trial on this page (final report 1989). Nodes still clear at 2 years: N1 78% vs 55%, N2 39% vs 39%, N3 24% vs 13%. The Edinburgh group found no such gain in nodes (" + L("3679915", "Duncan 1987") + ").",
    ], read=[A("6350243"), A("3679915", "Duncan abstract")], tags=[ABS, "Subgroup"]),
], intro="Together with the two trials described on this page, randomised trials of neutron-only, mixed-beam and boost schedules showed no lasting gain in local control or survival after the first Hammersmith result, and several showed more severe late damage. No pooled meta-analysis of these trials was found in PubMed."))

add(NEU, S("top", "Fast neutrons: overviews and late risk", [
    E("Duncan 1994 (UK)", "review of 25 completed randomised neutron trials, all sites", [
        C("8018359"),
        "Apart from one mixed-beam trial in prostate cancer, no trial showed an advantage. Conclusion: no convincing evidence that neutrons are as safe or as effective as photons. American review of the same year: no convincing advantage in squamous head and neck cancer (" + L("8018358", "Koh 1994") + ").",
    ], read=[A("8018359"), A("8018358", "Koh abstract")], tags=["Review", ABS]),
    E("Second cancers after neutrons (Edinburgh, MacDougall 2006)", "long-term follow-up of 620 patients", [
        C("17011455"),
        "Three sarcomas inside the treated volume: 111 times the expected incidence in the population and 15 times that of a comparable photon group.",
    ], read=[A("17011455")], tags=[ABS]),
]))

add(NEU, S("top", "Where fast neutrons are still used: salivary gland tumours", [
    E("RTOG-MRC trial (Laramore 1993)", "neutrons vs photons, inoperable salivary gland tumours", [
        "Stopped early with 32 patients, 25 analysable: 10-year locoregional control 56% vs 25% (p=0.009), OS 15% vs 25% (not significant). " + L("8407397", "Laramore 1993") + "; percentages for control from " + L("8018355", "Stelzer 1994") + ". Full entry: " + SAL + ".",
    ], read=[A("8407397"), A("8018355", "Stelzer abstract")], tags=[ABS]),
    E("iThemba LABS (South Africa, Stannard 2013)", "neutrons, median 20.4 Gy in 12-15 fractions, 335 patients", [
        C("24044797"),
        "Locoregional control 60.6% at 5 years and 39.1% at 10 years; disease-specific survival 66.8% and 53.7%.",
    ], read=[A("24044797")], tags=[RETRO, ABS]),
    E("University of Washington (USA)", "clinical neutron therapy centre", [
        "Salivary gland tumours, 140 patients treated in 1997-2006: 6-year locoregional control 72%, survival 58%; trismus 56%, osteoradionecrosis 5.7%. " + C("26611376"),
        "Intensity-modulated neutrons: planning study in 7 patients, maximum cord dose 20.5% lower and mean larynx dose 80% lower than with 3D neutrons. " + C("34722811") + " No clinical outcome data for intensity-modulated neutrons in head and neck cancer were found.",
        "Mucosal melanoma, 14 patients: 5-year local control 66%, OS 21%. " + C("23852725"),
    ], read=[A("26611376", "salivary, abstract"), A("34722811", "planning, abstract"), A("23852725", "melanoma, abstract")], tags=[RETRO, ABS]),
]))

add(NEU, S("top", "Boron neutron capture therapy (BNCT)", [
    E("JHN002 (Japan, Hirose 2021)", "cyclotron-based BNCT with borofalan(10B), recurrent squamous or recurrent/locally advanced non-squamous cancer", [
        "Phase II, 21 patients (8 squamous, 13 non-squamous); single session, mucosal maximum 12 Gy-Eq. Primary endpoint: response.",
        C("33186684"),
        "Response 71% (squamous: complete 50%, partial 25%; non-squamous: 8% and 62%). Two-year OS 58% and 100%. Common events: alopecia 95%, hyperamylasaemia 86%, nausea 81%.",
        "Basis of the Japanese approval of the drug and device in March 2020 (" + L("33928712", "Kanno 2021") + "); covered by public insurance since June 2020.",
    ], read=[A("33186684"), A("33928712", "approval report, abstract"), A("38826090", "insurance: Takeno abstract")], tags=[SA2, ABS]),
    E("Japanese post-marketing surveillance (Sato 2024)", "BNCT with borofalan(10B), all treated patients from May 2020", [
        C("38473231", " (correction 2024;16(19):3297)"),
        "162 patients, 144 with squamous cancer. Hyperamylasaemia 84.0%, stomatitis 51.2%, sialoadenitis 50.6%; late dysphagia 4.5%. OS in recurrent squamous cancer 78.8% at 1 year and 60.7% at 2 years.",
        "Single-centre insured practice: 69 patients, response 80.5%, 1-year locoregional control 57.1% (" + L("38826090", "Takeno 2024") + "); 47 patients with recurrent squamous cancer, complete response 51%, 2-year disease-free survival 26.6% (" + L("38580084", "Hirose 2024") + ").",
    ], read=[A("38473231"), A("38826090", "Takeno abstract"), A("38580084", "Hirose abstract")], tags=[PROSP, ABS]),
    E("Sun 2026 (China)", "BNCT for locally recurrent head and neck cancer, 7 studies, 361 patients", [
        C("41455578", " (corrigendum 2026;219:105125)"),
        "Response 70% (65-75), 2-year OS 45% (39-50). Acute grade 3 events 31.2% and grade 4 5.7%; carotid haemorrhage 4.8%. Higher minimum tumour dose (about 20 Gy) went with better response and survival.",
    ], read=[A("41455578")], tags=[META, ABS]),
    E("Helsinki phase I/II (Finland, Kankaanranta 2012)", "reactor-based BNCT, planned twice, inoperable local recurrence after RT", [
        C("21300462"),
        "30 patients: response in 22 of 29 (76%); median PFS 7.5 months; 2-year PFS 20%, OS 30%. Grade 3 mucositis 54%, osteoradionecrosis in 3 patients. In 92 patients of the same programme grade 3 mucositis was 42% after the first session (" + L("40988319", "Malkia 2025") + ").",
    ], read=[A("21300462"), A("40988319", "2025 abstract")], tags=[SA2, ABS]),
    E("Taiwan phase I/II trials (Wang 2016, 2023)", "reactor-based BNCT for local recurrence after RT", [
        "Two sessions 28 days apart, 17 patients: 6 complete and 6 partial responses; 2-year OS 47%, locoregional control 28%; one grade 4 carotid haemorrhage. " + C("27084657"),
        "BNCT followed by IMRT, 14 enrolled, 12 completed: response 64%, 1-year OS 56%, local PFS 21%. " + C("37345099"),
    ], read=[A("27084657", "2016 abstract"), A("37345099", "2023 abstract")], tags=[SA2, ABS]),
    E("Second course of BNCT (Japan, Takagawa 2026)", "33 patients treated twice, median interval 4.1 months", [
        C("42490531"),
        "Two-year local control 22.3%, OS 57.1%; late grade 3 or worse toxicity 60.6%, one fatal pneumonia. The authors advise it only in carefully selected patients.",
    ], read=[A("42490531")], tags=[RETRO, ABS]),
], intro="No randomised trial of BNCT in head and neck cancer was found; evidence is single-arm, almost all in recurrence after RT. For other reirradiation see " + REC + ". A small accelerator-based dose-escalation study is recruiting (" + N("NCT07058116") + ", 10 patients)."))

# =================================================================== BRACHYTHERAPY
add(BRA, G("top", "Brachytherapy guidelines after 2009: GEC-ESTRO 2017 and 2024, ABS", [
    ("GEC-ESTRO, 2nd update (2024):", "indications, results and doses by tumour site for HDR and PDR, which have replaced LDR with modern afterloading; presented as an organ- and function-preserving part of multidisciplinary treatment, mainly for squamous cancer. Site doses could not be read (full text closed). " + refs(
        L("39284416", "Guinot 2024 (the guideline; its reference list could not be read)")), "abstract gives no grades"),
    ("GEC-ESTRO ACROP, 1st update (2017):", "dose and fractionation, choice between brachytherapy alone and combination with external beam, quality assurance; lip, oral cavity, oropharynx, nasopharynx and superficial cancers; adjuvant and salvage use. " + refs(L("27889184", "Kovacs 2017 (guideline)")), "expert committee opinion"),
    ("American Brachytherapy Society (ABS), task group (2017):", "external beam plus brachytherapy for the base of tongue and other sites: PDR and HDR appear equivalent to LDR in control and complications; alone only when the nodal risk is low, otherwise with external beam. " + refs(L("27592129", "Takacsi-Nagy 2017"), L("11483328", "Nag 2001, ABS HDR recommendations")), "no grades"),
    ("ABS, intraoperative HDR (2017) and IORT (2019):", "intraoperative HDR for selected head and neck cancers with close or positive margins or recurrence; IORT in the head and neck to be decided case by case. " + refs(L("28173994", "Lloyd 2017"), L("31084904", "Tom 2019")), "consensus")],
    "Read at: PubMed abstracts only (linked above); the full texts are not open."))

add(BRA, G("top", "Nasal vestibule: Italian recommendations 2024 and EUSICA/INSICA position paper 2026", [
    ("Italian ENT society (SIO) 2024:", "brachytherapy as standard of care for the primary tumour, a refined anatomical definition and a new T classification, and referral to centres experienced in this implant. " + refs(
        L("38420717", "Bussu 2024 (the recommendations)")), "consensus; no grades"),
    ("EUSICA/INSICA 2026:", "treat the nasal vestibule as a distinct subsite, adopt the New Rome T classification (validated in 609 patients from 21 centres) and use standardised organ-preserving treatment, in particular brachytherapy. " + refs(
        L("43039669", "de Ridder 2026 (the position paper)")), "position paper")],
    "Read at: PubMed abstracts (linked above)."))

add(BRA, S("top", "Randomised trials of brachytherapy in head and neck cancer", [
    E("Tata Memorial trial (India, Budrukkar 2024)", "IMRT alone vs IMRT plus HDR brachytherapy boost, T1-2 N0 oropharyngeal cancer", [
        "Randomised, one centre, 2010-2020; 90 patients (46 vs 44). All had 50 Gy in 25 fractions, then 20 Gy in 10 fractions IMRT or 21 Gy in 7 fractions, two a day, HDR. Primary endpoint: xerostomia at 6 months on salivary scintigraphy.",
        C("37660737"),
        "Xerostomia at 6 months 44% (14/32) with IMRT alone vs 14% (5/35) with the brachytherapy boost (P=.008); physician-rated grade 2 or worse 30% vs 6.7% (P=.02).",
        "Median follow-up 42.5 months: 3-year local control 56.4% vs 66.2% (P=.24).",
        "Conclusion: the brachytherapy boost reduces xerostomia. Not powered for control; 20 of 90 patients were not evaluable for the primary endpoint.",
    ], read=[A("37660737")], tags=[ABS]),
    E("Osaka trial (Japan, Inoue 2001)", "HDR vs LDR interstitial brachytherapy alone, early mobile tongue cancer", [
        "Phase III, 1992-1996; 59 registered, 51 eligible (25 HDR, 26 LDR). HDR 60 Gy in 10 fractions over 1 week vs LDR 70 Gy in 4-9 days.",
        C("11516867"),
        "Five-year local control 87% (HDR) vs 84% (LDR); nodal control 76% vs 77%. Conclusion: hyperfractionated HDR is an alternative to LDR. The trial is far too small to prove equivalence. First report: " + L("8985043", "Inoue 1996") + ".",
    ], read=[A("11516867")], tags=[ABS]),
    E("RTOG interstitial hyperthermia trial (USA, Emami 1996)", "interstitial RT vs interstitial RT plus hyperthermia, recurrent or persistent tumours", [
        C("8600093"),
        "173 analysed; 40-46% head and neck; 84% previously irradiated. Complete response 53% vs 55%, 2-year survival 34% vs 35%; no benefit, but only one patient had adequate heating.",
    ], read=[A("8600093")], tags=[ABS]),
    E("Recurrence and nasopharynx", "one line each, details on the site pages", [
        "Reirradiation, Lithuania: 64 patients, HDR brachytherapy 30 Gy in 12 fractions vs 3D conformal RT 50 Gy in 25; 2-year local control 63% vs 25% (P&lt;0.001), severe late toxicity 3.1% vs 35.5% (" + L("25172603", "Rudzianskas 2014") + "). See " + REC + ".",
        "Nasopharynx, IAEA: 274 patients, brachytherapy boost after chemoradiotherapy; 3-year local recurrence-free survival 54.4% with vs 60.5% without boost (p=0.647) (" + L("24581393", "Rosenblatt 2014") + "). See " + NPA + ".",
        "Nasopharynx stage I-II, Guangzhou: 321 patients, external beam 66-74 Gy vs 58-62 Gy plus 15-20 Gy intracavitary; nasopharyngeal relapse in 16 of 223 vs 1 of 98 (" + L("17298754", "Cao 2007") + "). See " + NPE + ".",
    ], read=[A("25172603", "Rudzianskas abstract"), A("24581393", "IAEA abstract"), A("17298754", "Cao abstract")], tags=[ABS]),
], intro="These are the randomised trials found. There is no randomised trial of brachytherapy vs surgery or vs external beam RT for oral cavity, lip or nasal vestibule cancer, and none of intraoperative RT or permanent seeds in head and neck cancer."))

add(BRA, S("top", "Oropharynx: brachytherapy boost, non-randomised data", [
    E("Rotterdam series (Al-Mamgani 2013)", "46 Gy IMRT plus 22 Gy brachytherapy boost, T1-3 N0-3", [
        C("23483648"),
        "167 patients: 5-year local control 94%, regional control 97%, disease-free survival 84%, OS 72%. Late grade 2 or worse xerostomia 11%, dysphagia 8%; feeding tube 26%.",
        "Against a stereotactic boost in 250 patients with T1-2 tumours: 3-year local control 94% (brachytherapy) vs 97% (p=0.33), late grade 2 dysphagia 8% vs 11%, xerostomia 12% vs 16%, no significant difference. " + C("23932144"),
    ], read=[A("23483648"), A("23932144", "comparison, abstract")], tags=[RETRO, ABS]),
    E("Embring 2023 (Sweden)", "68 Gy plus PDR brachytherapy boost (134) vs simultaneous integrated boost to 74.8 Gy (111)", [
        C("37029424"),
        "Mostly T3-4, 84% p16-positive, median follow-up 6.1 years. No significant difference in OS, PFS or grade 3 or worse toxicity, also after propensity matching. Five-year OS of all patients 72.4%.",
    ], read=[A("37029424")], tags=[RETRO, ABS]),
    E("Budapest series (Hungary, Takacsi-Nagy)", "base of tongue, external beam with or without HDR boost", [
        "External beam plus HDR boost (30) vs external beam alone (40), not randomised: 5-year local control 60% vs 36% (p=0.0188), OS 46% vs 26% (p=0.0545), grade 4 toxicity 13% vs 5%. Total doses differed (mean 61 Gy, with or without 18 Gy). " + C("15655574"),
        "Prospective single-arm series, 60 patients, mean 62 Gy plus 17 Gy HDR: 5-year local control 57%, OS 47%; soft-tissue ulcer 12%. " + C("23988507"),
    ], read=[A("15655574", "2004 abstract"), A("23988507", "2013 abstract")], tags=[ABS]),
    E("National Cancer Database (USA)", "base of tongue, external beam with or without brachytherapy boost", [
        "2004-2012, chemoradiotherapy: 137 of 15,934 patients had a boost, falling from 2.1% to 0.2% a year. Five-year OS 78.3% vs 69.0% (p=0.03). " + C("28943128"),
        "Later analysis, 209 with a boost vs 27,954 without: adjusted HR for death 0.75 (0.58-0.98). " + C("30788877"),
        "Very small selected groups; no information on local control.",
    ], read=[A("28943128", "Lee abstract"), A("30788877", "Silva abstract")], tags=[REG, ABS]),
    E("Levendag 2004 (Rotterdam)", "external beam plus brachytherapy (104) vs surgery plus RT (86), tonsil and soft palate T1-3", [
        C("15183475"),
        "Five-year local control 88% vs 88%, OS 67% vs 57%. Ulcer 39% vs 7%, trismus 1% vs 21%. Patients had surgery when an implant was not feasible.",
    ], read=[A("15183475")], tags=[RETRO, ABS]),
]))

add(BRA, S("top", "Oral cavity: brachytherapy alone, after surgery, and compared with surgery", [
    E("Liu 2013 (China)", "HDR (160) vs LDR (447), early oral cancer; one randomised and five controlled trials", [
        C("23762369"),
        "No significant difference in local recurrence (OR 1.12, 0.62-2.01), mortality (OR 1.01, 0.61-1.66) or grade 3-4 complications (OR 0.86, 0.52-1.42).",
    ], read=[A("23762369")], tags=[META, ABS]),
    E("Systematic reviews, 2024-2025", "brachytherapy for early oral cancer; no randomised comparison with surgery", [
        "HDR alone for tongue cancer, 11 articles, 305 patients: 3-year local control 71-94.7%, 5-year 65-100%; soft tissue or bone necrosis 12%; most often 60 Gy in 10 fractions. " + C("40378623"),
        "Brachytherapy alone, node-negative, 7 studies, 304 brachytherapy patients: 5-year local control 60-100%, OS 50-84%. " + C("38108835"),
        "Primary or adjuvant brachytherapy, 26 studies, 2,286 patients: local control 72-95%, HDR similar to LDR. " + C("40943796"),
    ], read=[A("40378623", "Abdulkadir abstract"), A("38108835", "Draghini abstract"), A("40943796", "Esperouz abstract")], tags=[SR, ABS]),
    E("Umeda 2005 (Japan)", "LDR (78), HDR (26) or surgery (71), stage I-II tongue cancer", [
        C("15921890"),
        "Local recurrence 17%, 35% and 6%. Five-year OS in stage I 84.0%, 72.9% and 95.4%; in stage II 72.2%, 51.5% and 93.8%. Not randomised; the authors prefer surgery. No pooled comparison of brachytherapy with surgery was found.",
    ], read=[A("15921890")], tags=[RETRO, ABS]),
    E("Pernot 1996 (Nancy, France)", "iridium-192 LDR, alone or combined, 1,344 oral and oropharyngeal cancers", [
        C("8969757"),
        "Mobile tongue (565): 5-year local control T1 92%, T2 62%, T3 50%. Floor of mouth (207): 97%, 72%, 51%. Major complications 4%, fatal 0.2%.",
    ], read=[A("8969757")], tags=[RETRO, ABS]),
    E("Erlangen series (Germany, Schweizer 2025)", "brachytherapy alone after surgery, 217 patients with early oral cancer", [
        C("39911765"),
        "Median follow-up 110 months: local recurrence 12.6% at 5 years, OS 77.9%. Regional recurrence 8.3% at 2 years, more without neck dissection. Soft-tissue necrosis 17%, osteoradionecrosis 7%, both more frequent with target volumes above 15 cm3.",
        "The authors ask for randomised comparison with no postoperative RT and with external beam RT.",
    ], read=[A("39911765")], tags=[RETRO, ABS]),
    E("Aghili 2026 (Iran)", "HDR after surgery, early tongue cancer, 239 patients", [
        C("41242926"),
        "Five-year OS 78.4% with brachytherapy alone (142), 56.0% as a boost to external beam (73), 53.5% as salvage (24).",
    ], read=[A("41242926")], tags=[RETRO, ABS]),
    E("Pamplona perioperative programme (Spain, Garcia-Consuegra 2025)", "resection plus HDR through catheters placed at surgery, 152 unirradiated patients, 2000-2018", [
        "Brachytherapy alone 32-40 Gy in 8-10 fractions (32 patients) or 16-24 Gy in 4-6 fractions plus 45 Gy external beam (120).",
        C("40062517"),
        "Median follow-up 8.1 years: 5-year local control 85.5%, locoregional control 74.9%, OS 62.2%. Grade 3 or worse events 26.3% (soft-tissue necrosis 11.2%, osteoradionecrosis 6.6%). Lower toxicity was seen with a high-risk CTV of 15 cm3 or less and a mandible D2cm3 below 61 Gy (EQD2).",
    ], read=[A("40062517")], tags=["Prospective registry", ABS]),
    E("Mandible spacer (Osaka, Miura 1998)", "LDR for T1-2 tongue cancer, with (48) or without (55) a 7-10 mm acrylic spacer", [
        C("9652836"),
        "Osteoradionecrosis 2.1% vs 40.0% (p=0.0004); the spacer halved the dose at the lingual gingiva.",
    ], read=[A("9652836")], tags=[RETRO, ABS]),
], intro="See also " + ORC + "."))

add(BRA, S("top", "Lip", [
    E("Dutch series (Al-Mamgani 2026)", "HDR or PDR, primary (83%) or adjuvant (17%), 272 patients, 2009-2023", [
        C("41187793"),
        "Median follow-up 36 months: 5-year local control 97%; HDR 98% vs PDR 94%, not significant; regional failure 8.1%. Late grade 2 toxicity 2.2%.",
    ], read=[A("41187793")], tags=[RETRO, ABS]),
    E("Ciobanescu 2026 (Romania)", "systematic review, RT for squamous cancer of the lip, 9 studies, about 3,904 patients", [
        C("42795862"),
        "Local control about 93-97% in modern brachytherapy series; eight of nine studies at serious risk of bias; no conclusion possible for IMRT.",
    ], read=[A("42795862")], tags=[SR, ABS]),
    E("Guinot 2014 (Spain)", "HDR, usually 9 x 5 Gy over 5 days, 102 patients", [
        C("24478179"),
        "Ten-year local control 94.6%, nodal control 88.6%; skin involvement was the only independent adverse factor.",
    ], read=[A("24478179")], tags=[RETRO, ABS]),
    E("Ghadjar 2012 (Switzerland)", "HDR (33) vs LDR (70)", [
        C("22099044"),
        "Five-year local recurrence-free survival 93% overall, without a difference by dose rate in control or toxicity; no late grade 3 toxicity.",
    ], read=[A("22099044")], tags=[RETRO, ABS]),
]))

add(BRA, S("top", "Nasal vestibule", [
    E("Dutch multicentre series (Czerwinski 2021)", "brachytherapy (153) vs external beam RT (65), T1-2 squamous cancer, 6 centres", [
        C("34487765"),
        "Median follow-up 46 months. Three-year local control 95% vs 71% (p&lt;0.01) and survival with preserved nose 82% vs 61% (p&lt;0.01), confirmed by propensity matching; no difference in OS. Grade 2 or worse toxicity 20% vs 3% (p=0.03), mostly ulcers, half of the late toxicity transient.",
        "Conclusion: brachytherapy can be recommended first for T1-2 tumours.",
    ], read=[A("34487765")], tags=[RETRO, ABS]),
    E("Nijmegen (Czerwinski 2019)", "image-guided brachytherapy alone, 102 patients, Wang T1-2", [
        C("30458233"),
        "Five-year local control 95%, regional 91%, OS 74%. Regional control at 3 years 62% for tumours of 2.3 cm3 or more vs 96% below; ultimate regional control 96%, so the authors do not advise elective neck treatment.",
    ], read=[A("30458233")], tags=[RETRO, ABS]),
    E("Tagliaferri 2019 (Italy)", "systematic review, 10 studies", [
        C("31486400"),
        "Five-year local control 69-97%; no randomised or prospective study.",
    ], read=[A("31486400")], tags=[SR, ABS]),
    E("Canali 2025 (Italy)", "regional recurrence after treatment of the primary, 37 studies, 1,861 patients (all modalities)", [
        C("40147284"),
        "Regional recurrence 10.7% (8.4-13.5); 13.7% in cN0 necks left untreated; T1-2 10.4% vs T3-4 25.5%. Elective neck treatment does not seem justified in early tumours, but should be considered in advanced ones.",
    ], read=[A("40147284")], tags=[META, ABS]),
    E("Recent series", "brachytherapy combined with limited surgery or neck dissection", [
        "Lubeck, 51 patients, organ-preserving resection plus HDR, median 40 Gy: 5-year local control 84%, nose preserved in 90%. " + C("41827816"),
        "Three Italian centres, 81 patients, brachytherapy to the primary and neck dissection if cN+: 2-year local relapse-free survival 86%, OS 87%. " + C("41783372"),
        "Utrecht, 68 patients, mould-based PDR: 5-year locoregional recurrence-free survival 91.1%. " + C("36539317"),
    ], read=[A("41827816", "Soror abstract"), A("41783372", "Bussu abstract"), A("36539317", "Scheurleer abstract")], tags=[RETRO, ABS]),
]))

add(BRA, S("top", "Intraoperative radiotherapy and permanent iodine-125 seeds", [
    E("Pincet 2025 (Switzerland)", "systematic review of intraoperative RT, 47 studies, 2,330 patients", [
        C("40647423"),
        "Mostly stage III-IV or recurrent disease, mean dose 14.7 Gy. Five-year local control 47-82%; wound necrosis 22.3%, fistula 17.8%, carotid blow-out 14.5%. Benefit remains uncertain. An earlier review of 52 studies likewise found no randomised trial (" + L("36819819", "Villafuerte 2022") + ").",
    ], read=[A("40647423"), A("36819819", "Villafuerte abstract")], tags=[SR, ABS]),
    E("Parotid cancer, postoperative iodine-125 seeds (China, Li 2026)", "828 patients, 2002-2020", [
        C("42308858"),
        "Median follow-up 104.7 months: 5-year OS 87.0%, locoregional recurrence-free survival 84.7%; late toxicity 18.4%. Implant later than 6 weeks after surgery went with worse locoregional control. See " + SAL + ".",
    ], read=[A("42308858")], tags=[RETRO, ABS]),
    E("Recurrent disease, iodine-125 seeds (China)", "after previous external beam RT", [
        "Seeds plus chemotherapy (43) vs chemotherapy (44), matched: PFS 10 vs 6 months, response 58.14% vs 34.10%. " + C("33061447"),
        "After two or more courses of RT, 33 patients: 1-year local control 47.8%, OS 41.3%. " + C("37138362"),
        "No Chinese guideline specific to head and neck seeds was found in PubMed; a consensus on template-guided seeds covers recurrent soft-tissue tumours (" + L("39928184", "Li 2025") + ").",
    ], read=[A("33061447", "Wu abstract"), A("37138362", "Li abstract")], tags=[RETRO, ABS]),
    E("Salvage brachytherapy", "one line", [
        "GEC-ESTRO narrative review of salvage brachytherapy after RT: " + L("40472997", "Hannoun-Levi 2025") + ". Results in recurrent head and neck cancer: " + REC + ".",
    ]),
], intro="No randomised trial exists for either technique in head and neck cancer."))

NAMES = {
    PRO: ["MD Anderson-led IMPT vs IMRT phase III", "TORPEdO", "MSK unilateral proton RCT", "You 2026 pooled analysis", "NIPP-HNC", "DAHANCA 35 pilot", "PTCOG 2021",
          "DAHANCA guidelines 2025", "NHS England 2019", "SEOR-SPROMP 2026", "PROG 85-26", "Vasudevan 2024", "Razavian 2025", "ETOILE", "HIT-1", "ACCO", "COSMIC", "ACCEPT", "HIT-SNT", "J-CROS 1402 HN"],
    NEU: ["MRC Hammersmith", "Edinburgh neutron trial", "European multicentre neutron trial", "RTOG neutron-only trial", "TAMVEC", "RTOG 78-08", "RTOG-MRC salivary (line)", "JHN002",
          "Japanese BNCT surveillance", "Sun 2026 (BNCT meta-analysis)", "Helsinki BNCT", "Taiwan BNCT"],
    BRA: ["GEC-ESTRO 2024", "GEC-ESTRO ACROP 2017", "ABS 2017 and 2019", "SIO 2024 and EUSICA/INSICA 2026 (nasal vestibule)", "Tata Memorial brachytherapy boost RCT", "Osaka HDR vs LDR", "RTOG interstitial hyperthermia",
          "Liu 2013", "Dutch lip series 2026", "Czerwinski 2021", "Pincet 2025 (IORT)"],
}
UNREADABLE = [
    "TORPEdO (Lancet 2026): full text closed; abstract plus three news reports (ASCO Post, CancerNetwork, OncLive) and the ESTRO 2026 abstract page were used. The severity of late grade 3 events is therefore second-hand.",
    "Lancet, JCO and Red Journal comments and letters on both phase III trials, and the DEGRO 2026 recommendation: no abstract; publisher pages refused or closed. Listed by title only.",
    "GEC-ESTRO 2017 and 2024 and all ABS documents: abstract only, so the recommended doses per site are not given.",
    "Smith 2021, Yang 2026 (ORN) and most cohorts: abstract only.",
    "European neutron trial (Duncan 1984): the abstract has no figures; Hammersmith second report 1977 has no abstract.",
    "Groningen prospective cohort of protons for nasopharyngeal cancer (ESTRO 2026 abstract, 181 patients): figures not visible, left out.",
    "ASTRO model policy: linked only (rule of the brief); no publication date on the document.",
]
NO_RESULTS = [
    "DAHANCA 35 (NCT04607694, protons vs photons, 600 planned): status unknown on ClinicalTrials.gov (primary completion was given as March 2025), no result found",
    "ARTSCAN V (NCT03829033, phase II, protons vs photons for tonsil cancer, 100 planned): recruiting, primary completion January 2028",
    "NCT07580300 (protons vs photons, head and neck squamous cancer, 400 planned, patient-reported endpoint): recruiting since April 2026",
    "NCT07340515 (IMPT vs IMRT, locally advanced nasopharyngeal cancer, phase III, 300 planned): recruiting",
    "NCT07000643 (IMPT vs IMRT, nasopharyngeal cancer, phase III non-inferiority, 386 planned): recruiting",
    "NCT07578727 (IMPT vs IMRT, nasopharyngeal cancer, phase III, 504 planned): not yet recruiting",
    "NCT06846450 (IMRT or IMPT plus carbon ions for nasopharyngeal cancer, phase III, 470 planned): recruiting",
    "ETOILE (NCT02838602, carbon ions vs photons or protons, 250 planned): recruiting, primary completion given as December 2026",
    "HIT-1 chordoma (NCT01182779, 319 planned) and HIT chondrosarcoma (NCT01182753, 154 planned): status unknown, no result found",
]
ERRORS = [
    "Head_&_Neck/Protons, MAASTRO 2010 (Ramaekers): the page says 5-year local control in paranasal/sinonasal tumours was higher for carbon ions than for IMRT (88% vs 66%); the abstract gives this result for protons vs IMRT (88% vs 66%, P 0.035). https://pubmed.ncbi.nlm.nih.gov/20817407/",
    "Head_&_Neck/Protons, Lawrence Berkeley 1994 (Castro): the page says 233 patients; the abstract says 223. https://pubmed.ncbi.nlm.nih.gov/8040010/",
]
CONSTRAINTS = []
