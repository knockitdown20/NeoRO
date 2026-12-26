"""General head and neck evidence (Head_&_Neck/General) and second primary tumours / chemoprevention (Head_&_Neck/Second_Primary)."""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

P = "Head_&_Neck/General"
Q = "Head_&_Neck/Second_Primary"
H = " (added December 2026)"
ESMO20 = "https://air.unimi.it/bitstream/2434/798749/2/PIIS092375342039949X.pdf"
ASCO_NECK = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7098829/"
ASCO_SURV = "https://old-prod.asco.org/sites/new-www.asco.org/files/content-files/practice-and-guidelines/documents/2017-HNC-survivorship-slides.pdf"
UK6 = "https://www.cambridge.org/core/journals/journal-of-laryngology-and-otology/article/head-and-neck-cancer-united-kingdom-national-multidisciplinary-guidelines-sixth-edition/81BBBF470F5F55A75935F78A88B15422"
HETECO = "https://unire.unige.it/handle/123456789/14823?show=full"
ACR = "https://pubmed.ncbi.nlm.nih.gov/38040469/"


def ab(*p):
    return [ABSTRACT(i) for i in p]


BOXES = [
    # ------------------------------------------------------------------ HPV
    (P, S("after:HPV_Status", "HPV and p16: prognosis, prediction and discordant results" + H, [
        E("RTOG 0129 (USA/Canada; NCT00047008)", "retrospective analysis by tumour HPV status within a phase III trial of accelerated vs standard fractionation, both with cisplatin", [
            "323 patients with oropharyngeal cancer and known HPV status; 206 (63.8%) HPV positive; median follow-up 4.8 years",
            CIT("20530316"),
            "3-year OS HPV positive 82.4% vs HPV negative 57.1% (p&lt;0.001); adjusted HR for death 0.42 (95% CI 0.27-0.66)",
            "Risk of death rose with each pack-year of smoking. Recursive partitioning gave low, intermediate and high risk groups from four factors: HPV status, pack-years, T stage and N stage",
            ("Validation of the risk groups in RTOG 0522 (287 patients, median follow-up 4.7 years):", [
                CIT("30913305"),
                "5-year OS low / intermediate / high risk 88.1% / 69.9% / 45.1%; 5-year PFS 72.9% / 56.1% / 42.2% (p for trend &lt;0.001 for OS)"]),
            "Conclusion: tumour HPV status is a strong, independent prognostic factor in oropharyngeal cancer",
        ], read=ab("20530316", "30913305"), tags=["Secondary analysis of a randomised trial"]),
        E("MARCH-HPV", "p16 and smoking in oropharyngeal cancer, altered vs conventional fractionation", [
            "815 patients from four randomised trials (RTOG 9003, DAHANCA 6 and 7, RTOG 0129, ARTSCAN); 57% p16 positive; endpoint PFS",
            CIT("29100700"),
            "p16 positive vs negative: PFS HR 0.42 (95% CI 0.34-0.51), absolute gain 28.9% at 10 years; OS HR 0.40 (0.32-0.49), absolute gain 32.1% at 10 years",
            "p16-positive never smokers vs former or current smokers: PFS HR 0.49 (0.33-0.75)",
            "No interaction between p16 status and fractionation schedule",
            "Conclusion: p16 is strongly prognostic but does not predict the effect of altered fractionation",
        ], read=ab("29100700"), tags=[META, IPD]),
        E("HNCIG-EPIC-OPC", "discordant p16 and HPV results in oropharyngeal cancer", [
            "Individual patient data, multicentre and multinational; 3,805 p16-positive patients",
            CIT("36796393"),
            "415 of the p16-positive patients (10.9%) were HPV negative; the share was highest where few cancers are caused by HPV, and in subsites other than tonsil and base of tongue (29.7% vs 9.0%, p&lt;0.0001)",
            "5-year OS: p16+/HPV+ 81.1%; p16+/HPV- 54.7%; p16-/HPV+ 53.2%; p16-/HPV- 40.4%",
            "5-year DFS: 84.3%, 67.9%, 71.1% and 60.8% in the same order",
            "Conclusion: discordant tumours have an intermediate prognosis. The authors want HPV testing besides p16 in all trials, and in practice where the result may influence care",
        ], read=ab("36796393"), tags=[IPD]),
        E("p16 outside the oropharynx", "larynx, hypopharynx and oral cavity: conflicting results", [
            ("RTOG 0129, 0234 and 0522: p16 positive in 14.1%, 24.2% and 19.0% of non-oropharyngeal cancers; p16 positive vs negative PFS HR 0.63 (95% CI 0.42-0.95), OS HR 0.56 (0.35-0.89):", [CIT("25267748")]),
            ("DAHANCA trials (1,294 patients; 479 non-oropharyngeal): no prognostic effect outside the oropharynx, OS HR 0.82 (0.59-1.16), LRC HR 1.13 (0.75-1.70); in the oropharynx OS HR 0.38 (0.29-0.49):", [CIT("25544647")]),
            ("US Veterans cohort (1,448 patients, 387 non-oropharyngeal): p16 positive OS HR 0.41 (0.25-0.69) outside and 0.53 (0.40-0.71) inside the oropharynx:", [CIT("29878161")]),
            ("Meta-analysis in hypopharyngeal cancer (18 studies): p16 positive OS HR 0.66 (0.49-0.89); HPV DNA positive OS HR 0.61 (0.54-0.69):", [CIT("35705893")]),
        ], read=ab("25267748", "25544647", "29878161", "35705893"), tags=["Trial cohorts", RETRO, META]),
        E("Surrogate endpoints in p16-positive oropharyngeal cancer (NRG and partners)", "which early endpoints can stand in for OS", [
            CIT("38423050"),
            "Correlation of treatment effects with those on OS (trial level r<sup>2</sup>): distant metastasis-free survival 0.96, PFS 0.92, locoregional progression-free survival 0.88",
            "Conclusion: these three composite endpoints are valid surrogates for OS with radiotherapy or chemotherapy; the other endpoints correlated less strongly",
        ], read=ab("38423050"), tags=[META, IPD]),
    ], intro="HPV or p16 positivity more than halves the risk of death in irradiated oropharyngeal cancer, in single trials and in pooled patient data. "
             "It has not been shown to predict which fractionation works better. About one p16-positive tumour in ten is HPV negative, and such discordant tumours do clearly worse than double-positive ones. "
             "Outside the oropharynx the results conflict. Trials of reduced treatment are on the " + wiki("Head_&_Neck/Oropharynx", "Oropharynx") + " page.")),

    (P, S("after:HPV_Status", "Smoking during and after treatment" + H, [
        E("Smith", "continued smoking vs not, patients mostly treated with radiotherapy", [
            "24 studies, 6,332 patients (search to August 2018)",
            CIT("31015170"),
            "Continued smoking: mortality RR 1.85 (95% CI 1.55-2.21); locoregional failure RR 2.24 (1.42-3.52); more late but not more acute toxicity in the qualitative synthesis",
            "Conclusion: continued smoking goes with worse survival and control and more late toxicity",
        ], read=ab("31015170"), tags=[META]),
        E("Caini", "stopping smoking at or around diagnosis vs continuing", [
            "16 studies, over 2,300 patients",
            CIT("35999273"),
            "OS better in quitters: summary HR 0.80 (95% CI 0.70-0.91; 10 studies); other endpoints rest on fewer studies with publication bias",
        ], read=ab("35999273"), tags=[META]),
        E("RTOG 9003 and 0129", "tobacco exposure in oropharyngeal cancer by p16 status", [
            CIT("22565003"),
            "Risk of progression or death rose by 1% per pack-year (HR 1.01, 95% CI 1.00-1.01), whatever the p16 status",
            "RTOG 9003: smoking during radiotherapy doubled the risk of death (HR 2.19, 1.46-3.28); second primary tumours rose by 1.5% per pack-year (HR 1.015, 1.005-1.026)",
        ], read=ab("22565003"), tags=["Secondary analysis of randomised trials"]),
        E("Ference", "smoking in HPV-related oropharyngeal cancer", [
            "15 articles",
            CIT("32452741"),
            "OS: ever smokers HR 2.4 (95% CI 1.4-4.0); current smokers HR 3.2 (2.2-4.6). Ever smoking had a larger effect than the 10 pack-year threshold",
        ], read=ab("32452741"), tags=[META]),
        E("Small randomised trials of help to stop", "tobacco cessation programmes in head and neck cancer", [
            ("During radiotherapy (19 vs 10 patients): intensive counselling, drugs, text messages and financial incentives; abstinent at 8 weeks 74% vs 30% (p=0.05):", [CIT("29542262")]),
            ("Brief perioperative advice plus nicotine patches (56 patients): no effect; abstinent at 12 months 33.3% with usual care vs 20.8% (p=0.318):", [CIT("33221636")]),
            ("India, smokeless tobacco, brief intervention for patient and relative (27 vs 25 pairs): patients without it were 4.99 times as likely to continue at 1 month and 12.04 times at 3 months:", [CIT("37645365")]),
        ], read=ab("29542262", "33221636", "37645365"), tags=["Small randomised trials"]),
    ])),
]

BOXES += [
    # ------------------------------------------------------------------ nodes
    (P, S("after:Lymphatic_Risk", "Retropharyngeal nodes in oropharyngeal cancer" + H, [
        E("Ali", "how often retropharyngeal nodes are involved in oropharyngeal cancer", [
            "14 studies, 8,887 patients (search to June 2026), radiological or pathological assessment",
            CIT("42531843"),
            "Pooled prevalence 95% CI 11-16%, about one patient in eight; 21% in HPV-negative vs 11% in HPV-positive tumours; 2% in T1 rising to 18% in T4; 16% node positive vs 1% node negative; tonsil 14% vs base of tongue 8%",
            "Pooled distant metastasis rate with retropharyngeal nodes 16%",
        ], read=ab("42531843"), tags=[META, ABS]),
    ], intro="Elective nodal volumes and doses are on the " + wiki("Head_&_Neck/RT_Technique", "RT Technique") + " page.")),

    # ------------------------------------------------------------------ time factors
    (P, S("after:Effect_of_surgery_to_radiotherapy_interval_(SRI)", "Interval from surgery to radiotherapy and package time" + H, [
        E("NDURE (USA; NCT04030130)", "enhanced navigation vs usual navigation to start postoperative radiotherapy in time", [
            "Randomised, 176 patients assigned, 145 evaluable (operated, with an indication for radiotherapy); primary endpoint start within 6 weeks of surgery",
            CIT("39761486"),
            "Start within 6 weeks 74% vs 39%: risk difference 35% (90% CI 23-48)",
            "Time to radiotherapy HR 1.82 (90% CI 1.32-2.50) and completion of the treatment package HR 1.67 (1.22-2.29), both in favour of enhanced navigation",
            "Conclusion: a navigation programme makes timely radiotherapy more likely; survival was not an endpoint of this report",
        ], read=ab("39761486"), tags=["Randomised trial"]),
        E("Villemure-Poliquin", "postoperative radiotherapy within 42 days vs later", [
            "52 studies included",
            CIT("39744810"),
            "Later start: adjusted HR for death 1.04 (95% CI 1.03-1.06; 254,189 patients, 16 studies); without overlapping National Cancer Database studies HR 1.10 (1.01-1.20; 52,003 patients, 5 studies)",
            "Conclusion: starting within 42 days goes with lower mortality; the effect of other cut-offs is unclear",
        ], read=ab("39744810"), tags=[META]),
        E("Sanchez-Canteli", "treatment package time (surgery to end of radiotherapy) and surgery-to-radiotherapy interval", [
            "22 cohort studies, 322,569 patients; mean thresholds 95.21 days for the package and 6.9 weeks for the interval",
            CIT("40542897"),
            "Longer package time HR 1.25 and longer interval HR 1.03 (both p&lt;0.0001) for worse survival, with substantial heterogeneity",
        ], read=ab("40542897"), tags=[META, ABS]),
        E("Other data on the interval", "size of the problem, and studies with a different result", [
            ("Meta-analysis of US series: 48.6% (95% CI 41.4-55.9) of patients started more than 6 weeks after surgery; median 45.8 days:", [CIT("37731255")]),
            ("National Cancer Database, 15,064 patients: mortality rose with each day between day 40 and day 70 after surgery (HR 1.14, 1.01-1.28) and with longer radiotherapy up to 55 days (HR 1.25, 1.11-1.41); time from diagnosis to treatment lost its effect once these were included:", [CIT("29742280")]),
            ("One series, 386 patients, interval analysed as a continuous variable: no association with OS (HR 1.00, 0.99-1.02):", [CIT("39708715")]),
        ], read=ab("37731255", "29742280", "39708715"), tags=[META, RETRO]),
    ], intro="Observational data on hundreds of thousands of patients link a start later than 6 weeks after surgery with slightly higher mortality; the total package time has a larger effect. "
             "About half of US patients start later than that, and one randomised trial shows that organised navigation can change this. None of it proves cause and effect.")),

    (P, S("after:Effect_of_surgery_to_radiotherapy_interval_(SRI)", "Treatment interruptions, overall time and time to treatment start" + H, [
        E("RTOG 0129, 0522 and 1016 (NRG; NCT00047008, NCT00265941, NCT01302834)", "interruption of radiotherapy vs none", [
            "1,549 patients: 1,048 p16-positive oropharynx, 501 other locally advanced cancers; 439 (28.3%) had an interruption",
            CIT("41343184"),
            "Any interruption: locoregional failure HR 1.04 (95% CI 0.90-1.36); OS HR 1.22 (0.99-1.50)",
            "Each 7 days of interruption: locoregional failure HR 1.45 (1.12-1.89); OS HR 1.41 (1.07-1.86); no effect modification by p16",
            "Modelled loss of 3-year locoregional control for 7 days: 4.1% in p16-positive oropharynx and 9.1% in the other cancers; up to 11.2% for T4N3 p16-negative disease",
            "Conclusion: interruptions should be avoided everywhere, most of all in higher-stage and p16-negative disease",
        ], read=ab("41343184"), tags=["Secondary analysis of randomised trials"]),
        E("National Cancer Database (USA)", "longer vs planned radiotherapy time", [
            ("36,367 patients, definitive 66-70 Gy: hazard of death +2% per extra day; 4-year OS 4% lower with 4-8 days and 12% lower with more than 8 days of prolongation; 1-3 days not significant. Fewer long prolongations in high-volume centres:", [CIT("33383061")]),
            ("19,531 patients: prolonged time HR 1.25 (95% CI 1.14-1.37), and 1.29 (1.11-1.50) with definitive chemoradiotherapy, vs standard time:", [CIT("27869097")]),
        ], read=ab("33383061", "27869097"), tags=[RETRO]),
        E("Time from diagnosis to treatment", "registry studies and a systematic review", [
            ("Systematic review, 18 studies: longer time to treatment meant worse OS in 9 of 13 studies; proposed limits ranged from 20 to 120 days:", [CIT("30383146")]),
            ("USA, 51,655 patients: 61-90 days vs less than 30 days HR 1.13 (95% CI 1.08-1.19); thresholds at 46-52 and 62-67 days:", [CIT("26628469")]),
            ("Netherlands, 10,486 patients: HR 1.003 (1.001-1.005) per day; steepest for oral cavity, almost flat for hypopharynx:", [CIT("38262531")]),
            ("USA, 211,406 patients: excess mortality began after 30 days for early tongue, floor of mouth and glottic and for advanced tonsil and base of tongue cancers, and at 120 days or later for salivary, lip and most advanced cancers:", [CIT("42843070")]),
        ], read=ab("30383146", "26628469", "38262531", "42843070"), tags=[RETRO]),
    ], intro="Each week of interruption went with a risk of locoregional failure and death about 40% higher in three RTOG trials, and prolongation by more than a week has a clear survival cost in registry data. "
             "Delay before treatment has a smaller, site-dependent association. Accelerated schedules are on the " + wiki("Head_&_Neck/Altered_Fractionation", "Altered Fractionation") + " page.")),

    (P, S("after:Effect_of_surgery_to_radiotherapy_interval_(SRI)", "Radiotherapy quality and centre volume" + H, [
        E("TROG 02.02 (HeadSTART)", "protocol-compliant vs deficient radiotherapy plans in a phase III trial of cisplatin-radiotherapy with or without tirapazamine", [
            "Central review of all plans; secondary review of the predicted effect on tumour control",
            CIT("20479390"),
            "25.4% of patients had non-compliant plans; 12% overall had deficiencies with a predicted major effect on control",
            "Major deficiencies (87 patients) vs compliant from the start (502), at least 60 Gy given: 2-year OS 50% vs 70% (HR 1.99, p&lt;0.001); 2-year freedom from locoregional failure 54% vs 78% (HR 2.37, p&lt;0.001)",
            "Major deficiencies in 29.8% at centres with fewer than 5 patients vs 5.4% at centres with 20 or more (p&lt;0.001)",
            "Conclusion: radiotherapy quality is critical, and centres treating few patients are the main source of problems",
        ], read=ab("20479390"), tags=["Secondary analysis of a randomised trial"]),
        E("RTOG 0129 (NCT00047008)", "centres with low vs high earlier accrual to RTOG head and neck trials", [
            "471 patients with known HPV and smoking status",
            CIT("25488965"),
            "Low vs high accruing centres: protocol deviations 18% vs 6% (p&lt;0.001); 5-year OS 51.0% vs 69.1% (p=0.002); adjusted HR for death 1.91 (95% CI 1.37-2.65), and 1.72 (1.23-2.40) after correction for radiotherapy compliance",
        ], read=ab("25488965"), tags=["Secondary analysis of a randomised trial"]),
        E("Ohri", "radiotherapy protocol deviations and outcome in cooperative group trials (all cancers)", [
            "8 studies (4 paediatric, 4 adult); median frequency of deviations 32%",
            CIT("23468460"),
            "Deviations: HR for death 1.74 (95% CI 1.28-2.35); treatment failure HR 1.79 (1.15-2.78)",
        ], read=ab("23468460"), tags=[META]),
        E("Eskander", "high vs low volume in head and neck cancer treatment", [
            "17 studies",
            CIT("24123512"),
            "Long-term survival: high-volume hospitals HR 0.886 (95% CI 0.820-0.956; 5 studies); high-volume surgeons HR 0.767 (0.641-0.919; 2 studies)",
        ], read=ab("24123512"), tags=[META]),
        E("Other trial and registry data", "volume and quality", [
            ("Six Italian randomised trials pooled, 903 irradiated patients, median follow-up 76 months: centres with more recruited patients (third vs first quartile) PFS HR 0.59 and OS HR 0.70 (p&lt;0.0001):", [CIT("30447127")]),
            ("US Medicare, 6,212 patients: with IMRT, all-cause mortality fell by 21% for each additional 5 patients per radiation oncologist and year (HR 0.79, 95% CI 0.67-0.94); no relation with conventional radiotherapy:", [CIT("26729432")]),
            ("Belgium, 9,245 patients: median survival 5.1 vs 4.0 years in centres treating more vs up to 20 patients a year; no further gain above 20:", [CIT("32179449")]),
            ("DAHANCA 19 (608 patients): major deviations in 2.5%, no effect on locoregional control or disease-specific survival:", [CIT("40825443")]),
            ("TROG 12.01 (182 patients): major violations in 4 of the 9 locoregional failures reviewed; the authors conclude that only review before treatment can help patients:", [CIT("38375205")]),
        ], read=ab("30447127", "26729432", "32179449", "40825443", "38375205"), tags=["Trial cohorts", RETRO]),
    ], intro="In TROG 02.02 patients with major plan deficiencies had a 2-year survival 20 percentage points lower. "
             "Low trial accrual or patient volume goes with worse survival in trials, registries and a meta-analysis. Where national guidelines were followed closely (DAHANCA 19) major deviations were rare.")),

    # ------------------------------------------------------------------ staging
    (P, S("after:Recursive_Partitioning_Analysis", "TNM: 8th and 9th editions" + H, [
        E("AJCC/UICC 8th edition (2017)", "main head and neck changes from the 7th edition", [
            CIT("28128848"),
            "Separate staging of oropharyngeal cancer caused by high-risk HPV; three separate pharynx chapters; new T categories for oral cavity, skin and nasopharynx; extranodal extension added to the N category except in virus-related cancers and mucosal melanoma",
            ("The HPV-positive clinical stages come from ICON-S (1,907 patients, 7 centres): N1 ipsilateral nodes, N2 bilateral or contralateral, N3 larger than 6 cm; stage I T1-2 N0-1, stage II T1-2 N2 or T3 N0-2, stage III T4 or N3, stage IV M1:", [CIT("26936027")]),
        ], read=ab("28128848", "26936027")),
        E("UICC 9th edition / AJCC Version 9", "published July 2025, for use from January 2026", [
            CIT("42261202"),
            ("Date and overview:", [CIT("41543592"), CIT("41432020")]),
            "HPV-associated oropharynx, clinical N: unequivocal extranodal extension on imaging raises the N category by one step (N1 becomes N2). T categories and clinical stage groups unchanged",
            "HPV-independent oropharynx, larynx, hypopharynx and oral cavity: categories and stages unchanged, with clarified definitions of extranodal extension (and of depth of invasion and T4a in the oral cavity)",
            "Nasopharynx: advanced extranodal extension on imaging or clinically is N3; M1a up to 3 and M1b more than 3 lesions; new stage groups (see the " + wiki("Head_&_Neck/Nasopharynx/Staging", "staging page") + ")",
            "Salivary glands: number of nodes and extranodal extension now define N; minor salivary gland cancers are staged with the major glands",
        ], read=[FULL("42261202"), FULL("41432020"), ABSTRACT("41543592")]),
        E("ICON-N", "basis of the new clinical N category in HPV-associated oropharyngeal cancer", [
            "2,053 patients from 4 institutions, 37.4% of the node-positive with extranodal extension on imaging; median follow-up 5.1 years; validation in 451 patients",
            CIT("40338536"),
            "Extranodal extension on imaging was the strongest nodal factor: adjusted HR 2.43 (95% CI 1.96-3.03), and 2.04 (1.28-3.23) in the validation set",
        ], read=ab("40338536"), tags=[RETRO]),
        E("AJCC Version 9 pathological stage, HPV-positive oropharynx", "National Cancer Database, operated patients", [
            "14,447 patients in derivation and validation cohorts; median follow-up 52.4 months",
            CIT("40645195"),
            "Each further positive node HR 1.20 (95% CI 1.11-1.29) up to about 4; pathological extranodal extension HR 1.47 (1.30-1.65), whether minor or major",
            "pN1a 1 node without extension; pN1b 2-4 without; pN2 more than 4 without, or 1-4 with; pN3 more than 4 with. Stage I T0-2 N0-1; II T0-2 N2-3 or T3 N0-2; III T3 N3 or T4; IV M1",
        ], read=ab("40645195"), tags=[RETRO]),
    ], intro="The 8th edition (2017) gave HPV-associated oropharyngeal cancer its own, much more favourable stage groups. The 9th edition (July 2025, in use from January 2026) adds extranodal extension to that system, both on imaging and in the specimen. "
             "Trials reported so far were staged with older editions.")),
]

BOXES += [
    # ------------------------------------------------------------------ surgery vs CRT
    (P, HTML("after:Surgery_+_RT_vs._Chemo-RT", "<h4>Where the newer trials are" + H + "</h4><p>"
             "Final results of the Singapore trial (Iyer 2015): " + wiki("Head_&_Neck/Post-op", "Post-op") + ". "
             "Transoral surgery vs radiotherapy (ORATOR, ORATOR2): " + wiki("Head_&_Neck/Oropharynx", "Oropharynx") + ". "
             "Larynx preservation: " + wiki("Head_&_Neck/Larynx", "Larynx") + " and " + wiki("Head_&_Neck/Hypopharynx", "Hypopharynx") + ". "
             "Oral cavity: " + wiki("Head_&_Neck/Oral_cavity", "Oral cavity") + ". "
             "Chemoradiotherapy meta-analyses: " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent Chemo-RT") + ".</p>")),

    # ------------------------------------------------------------------ prediction
    (P, S("after:Prediction_of_Response", "Imaging during and after radiotherapy as a predictor" + H, [
        E("Poulsen", "tumour response measured during radiotherapy", [
            "98 studies, of which 19.4% could be pooled",
            CIT("42623777"),
            "Little tumour shrinkage on CT: locoregional control HR 4.6; high SUVmax during treatment: OS HR 1.97, locoregional control HR 1.72; change in ADC on MRI: HR 0.97, not significant",
        ], read=ab("42623777"), tags=[META, ABS]),
        E("Trada", "quantitative mid-treatment imaging for locoregional control after definitive radiotherapy", [
            "41 studies, 1,654 patients; 17 studies (612 patients) pooled",
            CIT("42250069"),
            "Pooled AUC: relative change during treatment 0.796 (95% CI 0.762-0.831), absolute mid-treatment values 0.686 (0.628-0.745), baseline values 0.736 (0.688-0.785)",
        ], read=ab("42250069"), tags=[META]),
        E("Sheikhbahaei 2015 (prognosis)", "positive vs negative FDG-PET during or after treatment", [
            "26 studies in the risk-ratio analyses",
            CIT("26496559"),
            "Death within 2 years: RR 6.19 (95% CI 3.04-12.62); after treatment 8.31 (3.83-18.01), during treatment 3.99 (1.43-11.10)",
        ], read=ab("26496559"), tags=[META, ABS]),
        E("Dai", "grade 3-4 lymphopenia caused by radiotherapy", [
            "8 studies, 2,733 patients, any head and neck site",
            CIT("35017020"),
            "Incidence of grade 3-4 lymphopenia 73-88%; OS HR 2.94 (95% CI 1.83-4.74), distant metastasis-free survival HR 3.79 (2.06-6.97)",
        ], read=ab("35017020"), tags=[META, ABS]),
    ])),

    (P, S("after:Prediction_of_Response", "Haemoglobin: erythropoietin and transfusion during radiotherapy" + H, [
        E("Cochrane review (Lambin)", "(chemo)radiotherapy with vs without erythropoietin", [
            "5 randomised trials, 1,397 patients",
            CIT("19588382"),
            "OS worse with erythropoietin: Peto odds ratio 0.73 (95% CI 0.58-0.91; p=0.005; ratio as printed, in favour of radiotherapy alone); locoregional progression-free survival odds ratio 0.63 (0.49-0.80), also worse with the drug",
            "Conclusion: erythropoietin should not be added to radiotherapy outside trials; the haemoglobin targets were above those recommended in 4 of the 5 trials",
        ], read=ab("19588382"), tags=[META]),
        E("DAHANCA 10 (Denmark)", "accelerated radiotherapy and nimorazole with or without darbepoetin alfa, haemoglobin below 14.0 g/dl", [
            "Randomised, open label; stopped at a planned interim analysis for inferiority after 522 of 600 patients; 513 analysed",
            CIT("29523409"),
            "5-year locoregional failure 47% with darbepoetin vs 34% (HR 1.53, 95% CI 1.16-2.02); disease-specific death HR 1.43 (1.08-1.90); OS HR 1.30 (1.02-1.64)",
            "No excess of cardiovascular events; no difference in acute or late radiation morbidity",
            "Conclusion: raising haemoglobin with darbepoetin made tumour control and survival significantly worse",
        ], read=ab("29523409"), tags=["Phase III", EARLY]),
        E("Other randomised trials of erythropoietin", "all with radiotherapy", [
            ("Henke, epoetin beta vs placebo, 351 anaemic patients: locoregional progression-free survival worse, relative risk 1.62 (95% CI 1.22-2.14); death 1.39 (1.05-1.84):", [CIT("14575968")]),
            ("Hoskin, epoetin alfa vs none, 301 patients: local DFS HR 1.04 (0.77-1.41); no difference in OS, anaemia or fatigue:", [CIT("19884550")]),
            ("RTOG 99-03, epoetin weekly vs none, 148 patients: 3-year locoregional failure 44% vs 36% (p=0.56); OS 56% vs 57%:", [CIT("17716826")]),
        ], read=ab("14575968", "19884550", "17716826"), tags=["Randomised trials"]),
        E("DAHANCA 5 and 7: transfusion", "transfusion before and during radiotherapy vs none in patients with low haemoglobin (women &lt;13, men &lt;14.5 g/dl)", [
            ("Both trials: 1,166 patients, 465 with low haemoglobin, 235 of them randomised to transfusion:", [CIT("21790306")]),
            ("DAHANCA 5 alone: 82 transfused vs 89 not:", [CIT("20970213")]),
            "Low haemoglobin was prognostic, but transfusion did not improve locoregional control, disease-specific survival or OS",
            "Conclusion: transfusion does not help and may have a negative effect on survival",
        ], read=ab("21790306", "20970213"), tags=["Randomised trials"]),
    ], intro="Low haemoglobin is a bad prognostic sign, but correcting it does not help: erythropoietin worsened control and survival in two of four randomised trials (neutral in the other two) and in the Cochrane review, and transfusion had no benefit. "
             "Drugs against hypoxia are on the " + wiki("Head_&_Neck/Hypoxia", "Hypoxia") + " page.")),

    # ------------------------------------------------------------------ older patients
    (P, S("after:Prediction_of_Response", "Older and frail patients" + H, [
        E("ELAN-RT (GORTEC, France/Monaco; NCT01864850)", "hypofractionated split-course vs standard radiotherapy, frail patients aged 70 or older, stage II-IV, curative intent", [
            "Randomised, non-inferiority (margin 16%), 202 patients, 2013-2018, median age 82; primary endpoint alive with complete locoregional response at 6 months; median follow-up 56.6 months",
            "Arms: 55 Gy in 20 fractions (two courses of 2 weeks with a 2-week gap) vs 70 Gy in 35 fractions over 7 weeks",
            CIT("41713468"),
            "Primary endpoint 35% vs 33%: difference +2% (95% CI -11 to 15), non-inferior",
            "Median OS 13.0 vs 18.9 months (HR 1.32, 95% CI 0.97-1.81)",
            "Acute grade 3-5 events 36% vs 47% (p=0.13); deaths up to 30 days after radiotherapy 5% vs 3%",
            "Conclusion: split-course treatment is an option only for patients judged unfit for standard fractionation after geriatric assessment",
        ], read=ab("41713468"), tags=["Randomised trial", ABS]),
        E("EGeSOR (France; NCT02025062)", "geriatric assessment with tailored interventions and follow-up vs usual care, age 65 or older", [
            "Randomised, 475 patients, 2013-2018, median age 75.3",
            CIT("38335935"), CIT("40684734"),
            "Quality of life over 24 months: no significant difference; 74% of the intervention group did not get the whole programme",
            "2-year OS: HR 0.82 (95% CI 0.60-1.12; p=0.208). Low autonomy, poor mobility, malnutrition and cognitive impairment predicted death; the G8 score did not",
        ], read=ab("38335935", "40684734"), tags=["Randomised trial", ABS]),
        E("Geriatric co-management pilot (Zakeri)", "geriatrician co-management vs assessment-guided supportive care by the radiation oncology team during chemoradiotherapy, age 65 or older", [
            "Randomised pilot, 28 patients treated; primary endpoint hospital admission",
            CIT("40812346"),
            "Admitted: 64.3% (9/14) vs 21.4% (3/14); number of deficits and earlier falls predicted admission",
        ], read=ab("40812346"), tags=["Small randomised trial", ABS]),
        E("Age in the large trials", "effect of age on benefit and outcome", [
            ("MACH-NC (107 randomised trials, individual data): the OS gain from concomitant chemotherapy falls with age (p for trend 0.03); full entry on the " + wiki("Head_&_Neck/Concurrent_Chemo-RT", "Concurrent Chemo-RT") + " page:", [CIT("33515668")]),
            ("RTOG 9003, 0129 and 0522 (2,688 patients, 309 aged 70 or older): OS HR 1.55 (95% CI 1.35-1.77) for age 70 or older; more haematological and renal toxicity with combined treatment:", [CIT("33814339")]),
            ("SEER-Medicare, 10,599 patients, median age 74, not randomised: chemoradiotherapy vs radiotherapy HR for death 1.13 (1.07-1.20):", [CIT("24725687")]),
        ], read=ab("33515668", "33814339", "24725687"), tags=[IPD, RETRO]),
        E("Recurrent or metastatic disease: ELAN-FIT and ELAN-UNFIT (France; NCT01864772, NCT01884623)", "first-line systemic treatment by geriatric evaluation, age 70 or older", [
            ("ELAN-FIT, single-arm phase II, fit patients, carboplatin, fluorouracil and cetuximab (78 per protocol): response at week 12 40% (95% CI 30-51), morbidity endpoint 31%:", [CIT("38759667")]),
            ("ELAN-UNFIT, phase III, frail patients, cetuximab vs methotrexate, stopped for futility after 82 patients: median failure-free survival 1.4 vs 1.9 months (adjusted HR 1.03, 0.66-1.61):", [CIT("38432247")]),
        ], read=ab("38759667", "38432247"), tags=[SA2, "Phase III", EARLY]),
    ], intro="Older patients are few in the trials (11.5% aged 70 or older in three RTOG trials) and gain less from concomitant chemotherapy. In frail patients a split course gave the same response at 6 months as 7 weeks of treatment, with a trend to shorter survival. "
             "Randomised geriatric programmes have not improved quality of life or survival so far.")),

    (P, S("after:Prediction_of_Response", "Competing causes of death" + H, [
        E("Population data", "deaths from causes other than the head and neck cancer", [
            ("SEER, 1994-2003: 5-year cumulative HNC-specific mortality 23.8%, competing mortality 27.6%; 20.0%, 27.7% and 33.7% in low, medium and high risk groups:", [CIT("21844503")]),
            ("SEER, 35,958 patients alive at 3 years: death from any cause 15.4% at 5 and 41.0% at 10 years; second cancers were the main cause besides the head and neck cancer, led by lung (53%) and oesophagus (10%):", [CIT("24863390")]),
            ("South Korea, 40,890 patients: death from other causes 5.6% at 5 and 11.9% at 10 years; suicide risk 3.1 times that of the population (95% CI 2.7-3.5):", [CIT("35698446")]),
            ("Single centre, 5,122 patients: the index tumour was the main cause of death for 3.5 years, then second cancers (2.3% per year) and non-cancer causes (1.6% per year):", [CIT("34905065")]),
        ], read=ab("21844503", "24863390", "35698446", "34905065"), tags=[RETRO]),
        E("Mell", "predictors in patients with stage III-IV disease treated in prospective trials", [
            CIT("19933920"),
            "5-year competing mortality 19.6% (95% CI 15.8-23.4), from 8.9% with no risk factor to 39.3% with three or more (female sex, age, comorbidity, low body mass index, short distance to the centre)",
        ], read=ab("19933920"), tags=["Trial cohorts"]),
        E("Gurizzan", "deaths caused by chemoradiotherapy (start to one month after the end), studies of 100 patients or more, 2000-2020", [
            "65 studies, 235 deaths",
            CIT("39801611"),
            "Treatment-related death 1.4%; T stage and severe neutropenia went with a higher risk",
        ], read=ab("39801611"), tags=[META]),
    ])),

    # ------------------------------------------------------------------ patterns of failure
    (P, S("after:Patterns_of_failure", "Where and how often recurrences occur" + H, [
        E("Kristensen", "imaging-based site of locoregional failure after primary radiotherapy", [
            "56 studies, 1,161 patients and 658 failure sites, 2000-2023",
            CIT("40089161"),
            "In-field 84% of patients (95% CI 77-90) by volume; 84% (69-95) of failures covered by 95% of the CTV1 dose. A trend to more failures outside the high-dose volume in recent patients",
            "Conclusion: most failures arise in the high-dose volume, which argues for biomarkers of radiosensitivity",
        ], read=ab("40089161"), tags=[META, ABS]),
        E("Fang", "recurrence rate worldwide", [
            "1,060 studies, 336,615 patients",
            CIT("42503870"),
            "6.57 recurrences per 100 person-years (95% CI 6.28-6.87); hypopharynx 14.11; pooled case fatality of recurrence 55.8% (51.2-60.3)",
        ], read=ab("42503870"), tags=[META, ABS]),
        E("Netherlands Cancer Registry", "events after treatment by year, patients diagnosed in 2015", [
            CIT("36964057"),
            "2-year cumulative incidence of local or regional recurrence or second head and neck primary: oral cavity 13%, oropharynx 11%, larynx 13%, hypopharynx 19%",
            "Conclusion: 1 year of follow-up (oral cavity) or 1.5 years (other sites) would suffice if the only aim were to detect disease",
        ], read=ab("36964057"), tags=[RETRO, ABS]),
    ])),

    (P, S("after:Patterns_of_failure", "Follow-up after treatment: intensity, imaging and blood tests" + H, [
        E("HETeCo (Italy; NCT02262221)", "scheduled radiology vs imaging only for symptoms or signs, after curative treatment", [
            "Randomised, 160 patients enrolled 2014-2019 (registry target 330), stopped early for low accrual; median follow-up 61 months",
            "Source: Gili R. HETECO: a prospective randomized trial to assess the best follow-up strategy. Doctoral thesis, University of Genoa, 11 February 2026. " + a(HETECO, "UniRe repository") + ".",
            "5-year OS: imaging only when needed 71.7% (95% CI 61.6-83.5) vs scheduled imaging 70.5% (60.3-82.3); HR 0.84 (0.47-1.52), p=0.58",
            "5-year cancer-specific mortality 24% vs 27%; HR 0.96 (0.51-1.81)",
            "Conclusion: radiology may be unnecessary in patients without symptoms; the trial is underpowered",
            ("Earlier model from the same group: scheduled imaging would cost EUR 19,951 per QALY gained:", [CIT("29477796")]),
        ], read=[("Thesis record (University of Genoa 2026)", HETECO), ("Trial registry copy", "https://ctv.veeva.com/study/health-and-economic-outcomes-of-two-different-follow-up-strategies-in-effectively-cured-advanced-hea"), ABSTRACT("29477796")], tags=["Randomised trial", EARLY, "Thesis abstract only"]),
        E("Tata Memorial N0 neck trial, second question (India; NCT00193765)", "neck ultrasound plus physical examination vs physical examination in follow-up of T1-2 N0 oral cancer", [
            "Randomised, 2 x 2 design with elective vs therapeutic neck dissection; 596 patients, 2004-2014; primary endpoint OS; median follow-up 77.47 months",
            CIT("38705028"),
            "5-year OS 70.8% vs 67.3% (HR 0.92, 95% CI 0.71-1.20, p=0.54)",
            "Nodal relapses found after a median of 4.85 vs 7.62 months, without a gain in survival",
        ], read=ab("38705028"), tags=["Randomised trial", ABS]),
        E("Narrow-band imaging trial (Groningen, Netherlands)", "white light plus narrow-band imaging vs white light at flexible laryngoscopy after (chemo)radiotherapy of pharynx or larynx cancer", [
            "Randomised, 257 patients without residual disease, 24 months of follow-up",
            CIT("39952630"),
            "Local recurrences found 11.7% vs 10.0%; OS 87.6% vs 88.3% (both not significant)",
            "Conclusion: narrow-band imaging did not improve detection of local recurrence or survival",
        ], read=ab("39952630"), tags=["Randomised trial"]),
        E("RELAPS (Netherlands)", "FDG-PET first vs direct laryngoscopy at once, suspected recurrence of larynx cancer after (chemo)radiotherapy", [
            "Randomised, 150 patients, T2-4; primary endpoint unnecessary laryngoscopies",
            CIT("26477395"),
            "Unnecessary laryngoscopies 29% (95% CI 19-40) vs 72% (60-81), p&lt;0.0001; no difference in salvage laryngectomies, margins or disease-specific survival",
            "Conclusion: starting with PET halves the need for laryngoscopy under anaesthesia without loss of quality",
        ], read=ab("26477395"), tags=["Randomised trial", ABS]),
        E("Annual FDG-PET/CT (Brest and partners, France)", "yearly PET/CT added to usual follow-up vs usual follow-up, complete response at 3-6 months", [
            ("782 patients: 3-year OS 72.5% vs 64.3% (p=0.002); adjusted risk 0.71 (95% CI 0.57-0.88); no difference in stage I-II:", [CIT("37526935")]),
            ("Second series, 697 patients: 3-year OS 83.5% vs 73.4% (p=0.008); adjusted 0.56 (0.397-0.795):", [CIT("40000460")]),
            "PET was chosen by the surgeon, not by lot, so selection may explain the difference",
        ], read=ab("37526935", "40000460"), tags=[RETRO]),
        E("Reviews of routine follow-up", "does looking for recurrence without symptoms help?", [
            ("48 studies: on average 77% of recurrences came within 2 years and 72% had symptoms; no survival difference between recurrences with and without symptoms, or found at routine vs extra visits:", [CIT("41237473")]),
            ("Imaging beyond 6 months: no randomised trials in the search to 2024, two retrospective comparisons with opposite results:", [CIT("38914430")]),
            ("Ontario, 5,310 patients: survival did not depend on how often the oncologist saw patients:", [CIT("31708648")]),
        ], read=ab("41237473", "38914430", "31708648"), tags=["Systematic reviews", RETRO]),
        E("PET and structured reporting", "accuracy for recurrence after treatment", [
            ("PET/CT at least 4 months after treatment, 23 studies: sensitivity 0.92 (95% CI 0.90-0.94), specificity 0.87 (0.82-0.91):", [CIT("26295652")]),
            ("NI-RADS on PET/CT, category 3 or more: sensitivity 0.68 (0.63-0.73), specificity 0.90 (0.88-0.92):", [CIT("40137977")]),
        ], read=ab("26295652", "40137977"), tags=[META]),
        E("Circulating tumour HPV DNA", "surveillance after treatment of HPV-positive oropharyngeal cancer", [
            ("Aouf 2026, 10 studies, 596 patients, residual or recurrent disease: sensitivity 0.86 (95% CI 0.68-0.95), specificity 0.96 (0.88-0.99); PET-CT 0.89 (0.81-0.94) and 0.83 (0.30-0.98):", [CIT("42050131")]),
            ("Campo 2024, 12 studies, 1,311 patients: 86% (78-91) and 96% (91-99):", [CIT("39095868")]),
            ("Sturek 2026, 20 studies, 3,505 tests: 80.3% (70.9-87.2) and 95.5% (90.9-97.8); positive predictive value 66.0% and negative 97.7% at a recurrence rate of 9.7%:", [CIT("42726930")]),
            "No trial has yet shown that acting on the test improves survival or quality of life",
        ], read=ab("42050131", "39095868", "42726930"), tags=[META]),
    ], intro="No randomised trial shows that more intensive follow-up lengthens life: scheduled radiology (HETeCo), neck ultrasound and narrow-band imaging all failed to improve survival, though HETeCo closed early. "
             "The survival gain seen with yearly PET/CT comes from non-randomised series. PET is useful to rule out a suspected recurrence. Circulating HPV DNA is specific and has a high negative predictive value, but its effect on outcome is unknown. "
             "The British PETNECK2 trial of patient-initiated follow-up has no results yet (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11234619/", "protocol") + ").")),
    (P, G("after:Patterns_of_failure", "Follow-up and surveillance", [
        ("EHNS-ESMO-ESTRO 2020:", "Examination with flexible endoscopy every 2-3 months for 2 years, every 6 months in years 3-5, then yearly; imaging for symptoms or abnormal findings. Yearly TSH after radiotherapy is advised in the text.", "III, A"),
        ("SEOM-TTCC 2025 (Spain):", "At least 5 years of follow-up at the same intervals; imaging for symptoms or findings, more frequent CT individualised. Circulating HPV DNA has no established role yet.", "III, A"),
        ("ACS 2016, endorsed by ASCO 2017:", "Visits every 1-3 months in year 1, 2-6 months in year 2, 4-8 months in years 3-5, then yearly. ASCO adds that imaging without signs or symptoms is not recommended. TSH every 6-12 months, after neck irradiation or thyroid surgery.", "TSH: III"),
        ("ACS/ASCO, tobacco:", "Advise all survivors to avoid tobacco and offer help to stop.", "I"),
        ("United Kingdom 2016:", "At least 5 years, no less often than every 2 months in years 1-2 and every 3-6 months later; MRI and PET-CT when recurrence is suspected; help with tobacco and alcohol cessation.", "G (interval, duration); R (imaging, cessation)"),
        ("American Radium Society 2024:", "Surveillance imaging without symptoms should follow the individual risk (stage, HPV status, tobacco use), as no large randomised trials exist.", "expert consensus"),
        ("European Laryngological Society 2025:", "Risk-adapted schedule for T1-2 N0 glottic cancer, separate after surgery and after radiotherapy.", "consensus"),
        ("California consortium 2026:", "Circulating HPV DNA is suitable for diagnosis and surveillance, not for screening or for changing treatment; trials are needed.", "strong consensus (33 experts)"),
        ("EHNS 2022:", "Recommendations for long-term support of survivors (physical, psychological, social and financial needs) in Europe.", "")],
        "Read at: " + "; ".join([a(ESMO20, "EHNS-ESMO-ESTRO 2020 (full text, University of Milan)"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "SEOM-TTCC 2025"), a(ASCO_SURV, "ACS/ASCO survivorship guideline (ASCO slides 2017)"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4873918/", "UK follow-up 2016")])
        + ". Citations: " + " ".join([CIT("33239190"), CIT("41843267"), CIT("27002678"), CIT("28240970"), CIT("27841136"), CIT("38168554"), CIT("40759787"), CIT("41343754"), CIT("35932637")]))),

    # ------------------------------------------------------------------ neck
    (P, S("after:Planned_Neck_Dissection", "Neck after chemoradiotherapy: PET-CT or planned dissection" + H, [
        E("PET-NECK (UK; ISRCTN13735240)", "PET-CT 12 weeks after chemoradiotherapy with neck dissection only for incomplete or equivocal response vs planned neck dissection, N2-3", [
            "Randomised phase III, non-inferiority (HR margin 1.50), 564 patients, 37 centres, 2007-2012; 84% oropharynx, 75% p16 positive, 61% N2b; primary endpoint OS; median follow-up 36 months",
            CIT("27007578"), CIT("28409743"),
            "2-year OS 84.9% (95% CI 80.7-89.1) vs 81.5% (76.9-86.3); HR 0.92 (0.65-1.32), non-inferior (p=0.004), whatever the p16 status",
            "Neck dissections 54 vs 221; patients with surgical complications 22 vs 85 (42% and 38% of those operated); quality of life similar or slightly better with PET-CT",
            ("Cost: GBP 1,492 saved per patient in the trial; over a lifetime GBP 1,485 saved and 0.13 QALYs gained:", [CIT("28881249")]),
            "Conclusion: PET-CT-guided surveillance gives the same survival with far fewer operations and at lower cost",
        ], read=ab("27007578", "28409743", "28881249"), tags=["Phase III", ABS]),
        E("Helsen", "FDG-PET/CT for nodal disease within 6 months of (chemo)radiotherapy", [
            "20 studies, 1,293 patients",
            CIT("29478080"),
            "Sensitivity 85% (95% CI 76-91), specificity 93% (89-96); at a prevalence of 10%, positive predictive value 58%, negative 98%",
            "HPV-positive tumours: lower sensitivity (75% vs 89%) and specificity (87% vs 95%)",
        ], read=ab("29478080"), tags=[META, ABS]),
        E("Gupta", "FDG-PET with or without CT after treatment, primary site and neck", [
            "51 studies, 2,335 patients",
            CIT("21853309"),
            "Neck: sensitivity 72.7%, specificity 87.6%, positive predictive value 52.1%, negative 94.5% (95% CI 93.1-95.7). Primary site: 79.9%, 87.5%, 58.6% and 95.1%",
            "Scans at 12 weeks or later were moderately more accurate",
        ], read=ab("21853309"), tags=[META, ABS]),
        E("Chiaravalloti", "meaning of the first PET/CT by HPV or p16 status, oropharynx", [
            "33 reports; 3 cohorts in the main comparison (search to July 2026)",
            CIT("42966347"),
            "After a negative scan, less later disease in HPV-positive tumours: RR 0.23 (95% CI 0.07-0.74); after a positive scan no clear difference: RR 0.53 (0.08-3.38)",
            "30.7-70.7% of incomplete responses became complete on a second PET/CT in selected cohorts",
            "Conclusion: positive or equivocal scans need cautious reading; fixed rules by HPV status are not supported",
        ], read=ab("42966347"), tags=[META, ABS]),
        E("RTOG 0129, neck analysis", "nodal response by p16 status, node-positive oropharyngeal cancer after chemoradiotherapy", [
            "292 patients; 99 had a neck dissection a median of 70 days after treatment",
            CIT("27478170"),
            "Pathological complete response 78% p16 positive vs 53% p16 negative (p=0.02)",
            "Patients observed with a clinical complete nodal response did as well as those with a pathological complete response at dissection",
        ], read=ab("27478170"), tags=["Secondary analysis of a randomised trial"]),
    ], intro="One large phase III trial answers the question left open above: PET-CT about 12 weeks after chemoradiotherapy, with neck dissection only when needed, gives the same survival as planned dissection and spares three neck dissections in four. "
             "A negative scan is reliable (negative predictive value 94-98%); a positive one is right in only about half of the patients, and in selected oropharyngeal cohorts 31-71% of incomplete responses became complete on a second scan.")),
    (P, G("after:Planned_Neck_Dissection", "Neck after chemoradiotherapy", [
        ("ASCO 2019, negative PET/CT:", "PET/CT 12 weeks or later after (chemo)radiotherapy without nodal uptake and without enlarged nodes: no neck dissection. The same holds when CT or MRI shows that the nodes have resolved.", "evidence high (PET/CT) or intermediate (CT/MRI), strength strong"),
        ("ASCO 2019, positive PET/CT:", "Intense uptake in any node at 12 weeks or later: neck dissection if feasible.", "evidence high, strength strong"),
        ("ASCO 2019, in between:", "Mild uptake in a node of 1 cm or less, or an enlarged node without uptake: close observation, dissection only if progression is suspected.", "evidence intermediate, strength moderate"),
        ("EHNS-ESMO-ESTRO 2020:", "FDG-PET/CT 3 months after chemoradiotherapy in node-positive disease; no dissection if PET is negative and the nodes are of normal size at 12 weeks.", "I, A"),
        ("SEOM-TTCC 2025 (Spain):", "Consider salvage dissection when the primary is in complete response but nodal disease persists on PET-CT at 12 weeks.", "I, A"),
        ("United Kingdom 2024 (6th edition):", "PET/CT for the assessment of nodal disease after treatment, typically at 10-12 weeks; primary tumours are followed with the modality used for staging.", "R; G for the primary tumour")],
        "Read at: " + "; ".join([a(ASCO_NECK, "ASCO 2019 (PMC full text)"), a(ESMO20, "EHNS-ESMO-ESTRO 2020"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "SEOM-TTCC 2025"), a(UK6, "UK 6th edition 2024 (Cambridge)")])
        + ". Citations: " + " ".join([CIT("30811281"), CIT("33239190"), CIT("41843267"), CIT("38482835")]))),

    # ------------------------------------------------------------------ general guidelines
    (P, G("top", "Head and neck cancer in general", [
        ("EHNS-ESMO-ESTRO 2020:", "Treatment is decided in a multidisciplinary team.", "III, A"),
        ("EHNS-ESMO-ESTRO 2020:", "Treatment takes place in high-volume facilities.", "II, A"),
        ("EHNS-ESMO-ESTRO 2020:", "p16 immunohistochemistry in every oropharyngeal cancer.", "I, A"),
        ("Pan-Asian adaptation (ESMO/KSMO) 2021:", "Keeps the ESMO 2020 follow-up and PET recommendations; IMRT or VMAT for all patients treated with radiotherapy; HPV-positive cancers are treated like HPV-negative ones.", "I, A (IMRT/VMAT; HPV)"),
        ("SEOM-TTCC 2025 (Spain):", "PET-CT for stage III-IV before curative treatment, for an unknown primary and 10-12 weeks after (chemo)radiotherapy. A p16-positive result should be confirmed with an HPV-specific test.", "PET-CT for unknown primary II, A; HPV test IIA"),
        ("College of American Pathologists 2025:", "Updated guideline on testing head and neck carcinomas for high-risk HPV.", ""),
        ("ACR 2023:", "Appropriateness criteria for imaging at staging and after treatment: CT or MRI for the anatomy of the primary, PET/CT for metabolic and whole-body information.", ""),
        ("Japan Society for Head and Neck Cancer 2025:", "Guideline updated to 63 clinical questions, with new advice on treatments directed at genomic alterations.", ""),
        ("Other guidelines, by link only:", a("https://pubmed.ncbi.nlm.nih.gov/39938471/", "NCCN Guidelines Insights: Head and Neck Cancers, Version 2.2025") + ".", "")],
        "Read at: " + "; ".join([a(ESMO20, "EHNS-ESMO-ESTRO 2020 (full text, University of Milan)"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8710460/", "Pan-Asian adaptation 2021"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "SEOM-TTCC 2025"), a(ACR, "ACR 2023 (abstract)")])
        + ". Citations: " + " ".join([CIT("33239190"), CIT("34844180"), CIT("41843267"), CIT("40126379"), CIT("38040469"), CIT("41124841")]))),

    # ------------------------------------------------------------------ histology
    (P, S("after:Other_histologic_types", "Rare variants of squamous cell carcinoma" + H, [
        E("Spindle cell (sarcomatoid) carcinoma", "registry data and a systematic review", [
            ("National Cancer Database, 1,572 spindle cell vs 242,697 conventional carcinomas: HR for death 1.33 in the oral cavity (p&lt;0.001) and 1.47 in the oropharynx (p=0.028); not worse at every site:", [CIT("36584171")]),
            ("Systematic review, 39 studies, 2,250 cases: larynx is the commonest site and has the better survival, oral cavity the worst:", [CIT("41453574")]),
        ], read=ab("36584171", "41453574"), tags=[RETRO, ABS]),
        E("Oral verrucous carcinoma", "19 articles, 1,458 patients", [
            CIT("39529216"),
            "Pooled rate of pathological neck node metastases 0% (95% CI 0-2.3; 277 patients) and of distant metastases 0% (712 patients)",
            "Conclusion: pure verrucous carcinoma does not metastasise, and algorithms for squamous cell carcinoma can lead to overtreatment",
        ], read=ab("39529216"), tags=[META, ABS]),
        E("Lymphoepithelial carcinoma outside the nasopharynx", "surgery vs radiotherapy, SEER, weighted comparison", [
            "248 patients",
            CIT("40299808"),
            "Cancer-specific survival: no significant difference before weighting (p=0.065), better with surgery after it (p=0.015); not randomised",
        ], read=ab("40299808"), tags=[RETRO]),
    ])),
]

AACR26 = "https://www.aacr.org/about-the-aacr/newsroom/news-releases/intralesional-nivolumab-may-be-effective-against-precancerous-oral-lesions/"
MDA26 = "https://www.mdanderson.org/newsroom/research-newsroom/2026/04/aacr-novel-approach-prevents-cancer-progression-spares-surgery-for-majority-of-patients-with-precancerous-oral-lesions.html"

BOXES += [
    # ================================================================== SECOND PRIMARY
    (Q, S("after:Overview", "How often second primaries occur, and who gets them" + H, [
        E("Lu", "incidence of second primary cancer after head and neck squamous cell carcinoma", [
            "60 studies",
            CIT("37540282"),
            "Per 1,000 person-years: all 29.1, synchronous 7.0, metachronous 26.0; commonest in the head and neck, then lung (7.5) and upper digestive tract (2.7)",
            "Higher risk with smoking, alcohol, betel quid, T1-2 and N0 disease; lower with HPV infection (OR 0.47, 95% CI 0.30-0.72)",
        ], read=ab("37540282"), tags=[META, ABS]),
        E("Pooled analysis of 13 cancer registries (1943-2000)", "99,257 patients, 489,855 person-years", [
            CIT("18729183"), CIT("20824702"),
            "Any second cancer: standardised incidence ratio 1.86 (95% CI 1.83-1.90); 20-year cumulative risk 36%, lung 13%",
            "The yearly rate of second head and neck cancers stays constant with age (about 200-300 per 100,000)",
        ], read=ab("18729183", "20824702"), tags=["Pooled registries"]),
        E("SEER (USA) and HPV", "lower risk after HPV-related cancer", [
            ("109,512 patients: ratio 1.98 after potentially HPV-related vs 2.28 after other cancers (114 vs 188 excess cases per 10,000 person-years); all 2.18 (95% CI 2.14-2.22):", [CIT("30027284")]),
            ("75,087 patients: highest after hypopharynx (3.5); since 1991 the excess risk after oropharyngeal cancer fell by 4.6% a year, to the lowest of all sites:", [CIT("21189382")]),
            ("p16-positive oropharyngeal cancer, meta-analysis of 15 studies, 2,470 patients: second oropharyngeal cancer in 1.3% (95% CI 0.7-2.3); the authors see no basis for routine elective tonsillectomy:", [CIT("32928026")]),
        ], read=ab("30027284", "21189382", "32928026"), tags=[RETRO, META]),
        E("Gilbert", "second HPV-related cancers after a first one at any site (cervix, anus, vulva, vagina, penis, oropharynx)", [
            "60 studies, 32 pooled",
            CIT("30482913"),
            "Raised in 95 of 98 comparisons; pooled standardised incidence ratios from 1.75 (95% CI 0.66-4.67) for cervix after anus to 13.69 (8.56-21.89) for anus after vulva or vagina",
        ], read=ab("30482913"), tags=[META]),
        E("Smoking and alcohol", "risk factors that can be changed", [
            ("Smoking and smoking-related second cancers after any first cancer (6 studies pooled): former vs never smokers RR 1.42 (95% CI 1.20-1.67), current 2.76 (2.29-3.33):", [CIT("35430427")]),
            ("Alcohol after upper aerodigestive cancer, highest vs lowest intake (19 studies): second upper aerodigestive cancer RR 2.97 (1.96-4.50); 1.09 (1.04-1.14) for each extra 10 g a day:", [CIT("24307268")]),
        ], read=ab("35430427", "24307268"), tags=[META, ABS]),
        E("Other reviews", "second cancers of any site", [
            ("Haughey 1992, 40,287 patients: overall prevalence 14.2%; half of the aerodigestive second cancers within 2 years; more found by prospective panendoscopy:", [CIT("1531402")]),
            ("Hoxhaj 2020, 26 studies: raised risk of metachronous cancer, highest for oropharynx, oesophagus and lung:", [CIT("32400912")]),
        ], read=ab("1531402", "32400912"), tags=[META, ABS]),
    ], intro="About 3 in 100 patients develop a second primary each year, at a constant rate for decades, mostly in the head and neck, the lung and the oesophagus. "
             "The risk is roughly halved in HPV-related disease and rises steeply with continued smoking and with alcohol.")),

    (Q, S("after:Overview", "Second primaries after radiotherapy and systemic treatment" + H, [
        E("Rennemo", "irradiated vs not irradiated T1-2 N0 oral cancer", [
            "346 patients, 247 irradiated",
            CIT("19747745"),
            "Median time to a second upper aerodigestive cancer 8.6 vs 3.9 years (p=0.007); relative risk 0.12 in the first 5 years, then rising in irradiated patients",
            "Conclusion: radiotherapy may delay the malignant change of early lesions in the field",
        ], read=ab("19747745"), tags=[RETRO, ABS]),
        E("Ng", "definitive radiotherapy 2000-2010, 86% oropharynx", [
            "1,512 patients",
            CIT("31583278"),
            "Second primary at 5, 10 and 15 years 4%, 10% and 25%; never smokers 2%, 4% and 14%; current smokers 6%, 18% and 32%; 78% had treatment with curative intent, 5-year OS 44% from the second cancer",
        ], read=ab("31583278"), tags=[RETRO]),
        E("Quarterback trial, long-term follow-up", "56 vs 70 Gy with chemotherapy after induction, HPV-positive oropharyngeal cancer, less than 20 pack-years", [
            "60 patients; molecular typing of every relapse",
            CIT("40934671"),
            "4 in-field cancers that were HPV negative and p53 mutated, a median of 66 months after treatment (7 HPV-positive locoregional failures at a median of 8 months)",
            "Conclusion: such cancers are not rare in non-smokers, and a late in-field cancer needs molecular testing. The numbers are very small",
        ], read=ab("40934671"), tags=["Long-term report of a small trial"]),
    ])),

    (Q, S("after:Overview", "Screening for second primaries: lung, oesophagus, PET" + H, [
        E("Low-dose CT vs chest radiography (Canada; ISRCTN10954990)", "patients with new head and neck cancer who did not meet the usual criteria for lung screening", [
            "Randomised, 137 patients, 2015-2022; primary endpoint sensitivity and specificity",
            CIT("40048159"),
            "9 patients (6.5%) had a second lung cancer (6) or lung metastases (3); sensitivity 100% with CT vs 66.7% with radiography, specificity 100% for both",
            "Survival: HR 1.2 (95% CI 0.4-3.9), no important difference",
        ], read=ab("40048159"), tags=["Randomised trial"]),
        E("National Lung Screening Trial, head and neck survivors", "low-dose CT vs chest radiography, age 55-74, at least 30 pack-years", [
            "171 survivors among 53,452 participants (82 vs 89)",
            CIT("34709369"),
            "Lung cancer 2.1% vs 0.6% per year in people with vs without earlier head and neck cancer (adjusted rate ratio 2.54, 95% CI 1.63-3.95)",
            "Survivors, CT vs radiography: lung cancers found 1.55 times as often (0.59-3.63); OS 7.07 vs 6.66 years (p=0.48)",
        ], read=ab("34709369"), tags=["Subgroup of a randomised trial"]),
        E("Endoscopic screening of the oesophagus", "yield after head and neck cancer", [
            ("Lugol chromoendoscopy, 15 studies, 3,386 patients: second oesophageal cancer or high-grade dysplasia in 15%; hypopharynx 28%, oropharynx 14%:", [CIT("30593712")]),
            ("Countries outside Asia, 26 studies, 8,071 patients: oesophagus 5.3% (95% CI 3.7-7.7), head and neck 4.6% (1.0-18.1), lung 4.0% (2.6-6.2); 60.0% of second tumours with an index hypopharynx cancer:", [CIT("41646277")]),
            ("Risk factors, 22 studies: male sex OR 4.73 (2.15-10.40), hypopharynx 4.31 (2.13-8.75), oropharynx 2.40 (1.80-3.20), alcohol 5.45 (2.29-13.38), stage IV 1.90 (1.16-3.12):", [CIT("42582861")]),
            ("Taiwan registry, 522 patients with oral cancer and a second oesophageal cancer: screened vs not, death from any cause HR 0.80 (0.66-0.98); not randomised, open to lead-time bias:", [CIT("37062150")]),
        ], read=ab("30593712", "41646277", "42582861", "37062150"), tags=[META, RETRO]),
        E("PET/CT and panendoscopy at diagnosis", "synchronous second cancers", [
            ("PET/CT, 17 studies, 4,624 patients: sensitivity 0.73 (95% CI 0.49-0.88), specificity 0.99; lung 0.92, head and neck 0.86, oesophagus only 0.47:", [CIT("38943453")]),
            ("PET/CT for distant metastases and second cancers together, 12 studies: sensitivity 0.888 (0.827-0.928), specificity 0.951 (0.936-0.963):", [CIT("21621450")]),
            ("Panendoscopy, 51 studies, 19,914 patients: synchronous cancer in 6.4%, but treatment changed in only 1.1% after CT and in none after PET; major complications 0.7%:", [CIT("39957633")]),
        ], read=ab("38943453", "21621450", "39957633"), tags=[META, "Systematic review"]),
    ], intro="Low-dose CT finds more lung cancers than chest radiography, but neither randomised comparison showed longer survival; both were small. "
             "Lugol endoscopy finds oesophageal neoplasia in about 15% of mostly Asian patients and 5% elsewhere, above all after hypopharyngeal cancer; PET/CT misses half of these lesions. "
             "Reirradiation, including stereotactic treatment of second primaries, is on the " + wiki("Head_&_Neck/Recurrent", "Recurrent") + " page.")),

    (Q, G("after:Overview", "Second primary cancers", [
        ("ACS 2016, endorsed by ASCO 2017:", "Screen survivors like the general population; yearly low-dose CT of the lung for those at high risk by smoking history, following ASCO or NCCN criteria.", "LDCT: 2A"),
        ("ACS/ASCO, tobacco:", "Counsel against all tobacco use and refer to cessation services.", "I"),
        ("EHNS-ESMO-ESTRO 2020:", "Second primaries arise in 2-4% of patients a year; screening for cancers with the same risk factors follows the guidelines for those cancers.", ""),
        ("SEOM-TTCC 2025 (Spain):", "Chest CT at diagnosis for metastases and second lung cancers; no routine oesophagoscopy or bronchoscopy without symptoms or findings; longer follow-up in selected patients because of the risk of second primaries.", "endoscopy IV, C"),
        ("United Kingdom 2016:", "Second primaries are part of the reason for follow-up, and suitable screening should be in place.", "G")],
        "Read at: " + "; ".join([a(ASCO_SURV, "ACS/ASCO survivorship guideline (ASCO slides 2017)"), a(ESMO20, "EHNS-ESMO-ESTRO 2020"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "SEOM-TTCC 2025"), a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4873918/", "UK follow-up 2016")])
        + ". Citations: " + " ".join([CIT("27002678"), CIT("28240970"), CIT("33239190"), CIT("41843267"), CIT("27841136")]))),

    (Q, S("after:Prevention_Trials", "Prevention of second primaries: trials not listed above and newer reports" + H, [
        E("EUROSCAN (EORTC)", "retinyl palmitate, N-acetylcysteine, both, or no treatment for 2 years after head and neck or lung cancer", [
            "Randomised, 2 x 2, 2,592 patients (60% head and neck, 40% lung), 1988-1994; retinyl palmitate 300,000 IU daily for 1 year, then 150,000 IU; N-acetylcysteine 600 mg daily; median follow-up 49 months",
            CIT("10861309"),
            "No difference in OS, event-free survival or second primaries with either drug; fewest second primaries in the untreated arm (not significant)",
            "93.5% had smoked, 25% went on smoking after diagnosis",
            "Conclusion: no benefit from two years of either supplement",
        ], read=ab("10861309"), tags=["Randomised trial", ABS]),
        E("ECOG-ACRIN C0590", "low-dose 13-cis retinoic acid (7.5 or 10 mg a day) vs placebo for 2 years after stage I-II cancer", [
            "Randomised phase III, double blind, 189 patients enrolled 1989-1999 of a planned 275, 176 analysed; closed for slow accrual; median follow-up 16 years",
            CIT("28786105"),
            "Second primaries: HR 0.86 (95% CI 0.48-1.54; p=0.61); 15-year cumulative incidence 21% vs 28%",
            "OS: HR 0.75 (p=0.14); grade 3 or higher toxicity 18% vs 13% (p=0.42)",
            "Conclusion: no fewer second primaries; hints of longer survival in women and in never or former smokers come from subgroups",
        ], read=[ABSTRACT("28786105"), FULL("28786105")], tags=["Phase III", EARLY]),
        E("Quebec antioxidant trial, later reports", "alpha-tocopherol 400 IU a day (with beta-carotene 30 mg in the first 156 patients) vs placebo during and for 3 years after radiotherapy", [
            "Randomised, double blind, 540 patients, stage I-II (first report above)",
            ("Mortality, median follow-up 6.5 years, 179 deaths: all-cause HR 1.38 (95% CI 1.03-1.85) with the supplements:", [CIT("16841333")]),
            ("During radiotherapy: fewer severe acute effects overall not significant (OR 0.72, 0.52-1.02), significant with both vitamins (OR 0.38, 0.20-0.74); local recurrence HR 1.37 (0.93-2.02); no gain in quality of life:", [CIT("16027437")]),
            "Conclusion: high-dose vitamin E may be harmful and may weaken radiotherapy",
        ], read=ab("16841333", "16027437"), tags=["Randomised trial", ABS]),
        E("Kerala, vitamin A (India)", "retinyl palmitate 200,000 IU a week vs placebo for 1 year after complete response", [
            "Randomised, 106 patients, 3 years of observation",
            CIT("9039219"),
            "Locoregional recurrence 11/56 with vitamin A vs 5/50; second primaries 0 vs 2",
        ], read=ab("9039219"), tags=["Small randomised trial", ABS]),
        E("Interferon-alpha, 13-cis retinoic acid and alpha-tocopherol", "12 months after treatment of stage III-IV disease", [
            "Single-arm phase II, 45 patients (44 for recurrence); median follow-up 24, later 49.4 months",
            CIT("11408495"), CIT("15837897"),
            "5-year PFS 80% (95% CI 65.1-89.1), OS 81.3% (63.7-90.9); no second aerodigestive cancer",
            "The phase III trial of this combination (NCT00054561) has no published result",
        ], read=ab("11408495", "15837897"), tags=[SA2, ABS]),
        E("Erlotinib plus celecoxib (NCT00400374)", "6 months after stage I-II cancer", [
            "Pilot, 10 patients; median follow-up 9 years",
            CIT("40296503"),
            "Second-primary-free survival 78.8% at 15 years; no new mucosal squamous cell carcinoma, 2 local recurrences",
        ], read=ab("40296503"), tags=["Single-arm pilot"]),
        E("Chen", "retinoids vs control in cancer prevention and treatment, all cancers", [
            "39 randomised trials, 15,627 patients (2000-2021)",
            CIT("36437918"),
            "All cancers: recurrence RR 0.85 (95% CI 0.74-0.96). Head and neck cancer: no significant effect on any outcome",
        ], read=ab("36437918"), tags=[META]),
    ], intro="Apart from one early trial of high-dose isotretinoin, no drug has prevented second primaries. Low-dose retinoids, retinyl palmitate and N-acetylcysteine had no effect in large randomised trials, and vitamin E raised mortality in irradiated patients.")),

    (Q, S("after:Prevention_Trials", "Oral premalignant lesions: drugs, surgery or observation" + H, [
        E("Cochrane review (Lodi 2016)", "treatments of leukoplakia to prevent oral cancer", [
            "14 randomised trials, 909 participants; evidence of low or very low quality",
            CIT("27471845"),
            "Oral cancer, vs placebo: vitamin A RR 0.11 (95% CI 0.01-2.05), beta-carotene RR 0.71 (0.24-2.09), topical bleomycin RR 3.00 (0.32-27.83)",
            "Vitamin A and beta-carotene may heal lesions, but relapse and side effects are common. No trial at that time compared surgery with no treatment",
            "Conclusion: no treatment is proven to prevent oral cancer",
        ], read=ab("27471845"), tags=[META]),
        E("Surgery or observation", "two randomised trials, both Italian", [
            ("Leukoplakia with or without dysplasia, excision vs wait and see, first 161 of a planned 310 patients, mean follow-up 19 months: oral cancer in 1 vs 7 patients, 6 of 8 on the tongue; 20% recurrence after excision. Preliminary, no test of significance quoted here:", [CIT("38938085")]),
            ("Leukoplakia without dysplasia, excision plus standard care vs standard care, 260 patients: one oral cancer in each arm; treated areas were less likely to stay healed after surgery. The authors accept follow-up alone as standard:", [CIT("32958584")]),
        ], read=ab("38938085", "32958584"), tags=["Randomised trials"]),
        E("EPOC (USA; NCT00402779)", "erlotinib 150 mg a day vs placebo for 12 months, lesions with loss of heterozygosity (LOH)", [
            "Randomised, double blind, 150 patients out of 395 with an LOH profile, 2006-2012; primary endpoint oral cancer-free survival; median follow-up 35 months",
            CIT("26540028"),
            "3-year oral cancer-free survival 70% vs 74% (HR 1.27, 95% CI 0.68-2.38, p=0.45)",
            "LOH positive vs negative 74% vs 87% (HR 2.19, 1.25-3.83)",
            "Conclusion: erlotinib does not prevent oral cancer; LOH is a valid marker of risk",
        ], read=[ABSTRACT("26540028"), FULL("26540028")], tags=["Randomised trial"]),
        E("Papadimitrakopoulou", "13-cis retinoic acid vs retinyl palmitate with or without beta-carotene, 3 years", [
            "Randomised, 162 patients; beta-carotene dropped during the trial; primary endpoint response at 3 months (equivalence)",
            CIT("19075276"),
            "Response 48.1% vs 32.5%, equivalence not shown; same oral cancer-free survival in all arms; response did not predict later cancer; more toxicity with 13-cis retinoic acid",
            "Conclusion: none of these can be recommended, and short-term response is no surrogate for cancer",
        ], read=ab("19075276"), tags=["Randomised trial"]),
        E("Curcumin", "3.6 g a day vs placebo for 6 months, leukoplakia", [
            "Randomised phase IIb, double blind, 223 patients; primary endpoint clinical response",
            CIT("27267893"),
            "Clinical response 67.5% vs 55.3% (p=0.03); histological response not different (p=0.71)",
        ], read=ab("27267893"), tags=[RP2, ABS]),
        E("Green tea extract", "500, 750 or 1,000 mg/m<sup>2</sup> three times a day vs placebo for 12 weeks, high-risk lesions", [
            "Randomised phase II, 28 vs 11 evaluable patients; median follow-up 27.5 months",
            CIT("19892663"),
            "Clinical response 50% vs 18.2% (p=0.09); 58.8% at the two higher doses; median time to oral cancer 46.4 months in the whole group",
        ], read=ab("19892663"), tags=[RP2]),
        E("Immunotherapy", "PD-1 blockade, no control group", [
            ("Nivolumab IV, 4 doses, 33 patients with proliferative verrucous leukoplakia (NCT03692325): response 36% (95% CI 20.4-54.8); 9 cancers, 2-year cancer-free survival 73% (53-86); grade 3-4 immune-related events 21%:", [CIT("37971722")]),
            "Nivolumab injected into the lesion (NCT05327270), 4 doses of 10 or 20 mg (3 weeks apart in the AACR text, weekly in the hospital text), phase I, 29 patients with mild to severe dysplasia, median follow-up 14.5 months: over 50% shrinkage in 65%, lower grade in 41%; 6 lesions progressed to cancer, 82.13% of lesions free of cancer at 12 months; no dose-limiting toxicity. Source: Amit M, AACR Annual Meeting 2026, abstract CT188 (" + a(AACR26, "AACR news release") + ", " + a(MDA26, "MD Anderson news release, April 2026") + ")",
        ], read=[ABSTRACT("37971722"), ("AACR 2026", AACR26), ("MD Anderson 2026", MDA26)], tags=[SA2, "Phase I", CONG]),
        E("Metformin (NCT02581137)", "12 weeks, up to 2,000 mg a day, single arm", [
            "Phase IIa, 23 evaluable patients without diabetes",
            CIT("34255745"),
            "Clinical response 17%; histological response 60%",
        ], read=ab("34255745"), tags=[SA2]),
        E("Smaller randomised trials", "mostly with lesion size as the endpoint", [
            ("13-cis retinoic acid 1-2 mg/kg for 3 months, 44 patients: response 67% vs 10% (p=0.0002), relapse in 9 of 16 within 2-3 months:", [CIT("3537787")]),
            ("Vitamin A or beta-carotene for 12 months, 160 people in Kerala: complete regression 52%, 33% and 10% with placebo; half to two thirds relapsed:", [CIT("9307711")]),
            ("Fenretinide 200 mg a day for 1 year after excision, 170 patients: fewer relapses during and shortly after treatment; stopped early, no power for cancer:", [CIT("15700313")]),
            ("Beta-carotene 10 mg plus vitamin C 500 mg for 1 year, 46 patients: remission 17.4% vs 4.3% (p=0.346); cancer RR 0.77 (95% CI 0.28-1.89):", [CIT("25156040")]),
            ("Beta-carotene maintenance after a response, 23 patients: relapse 18% vs 17%:", [CIT("10604407")]),
            ("Bowman-Birk inhibitor for 6 months, 132 patients: response 28% vs 30%:", [CIT("23639862")]),
            ("Celecoxib 100 or 200 mg twice a day, 50 patients: response 41.2% and 20.0% vs 33.3%:", [CIT("18381950")]),
            ("Ketorolac mouth rinse, 57 patients: response 30% vs 32%:", [CIT("15014005")]),
            ("Black raspberry gel, 40 patients: smaller lesions, lower grade and less LOH than with placebo:", [CIT("24486592")]),
            ("Lycopene 8 or 4 mg vs placebo for 3 months, 58 patients: mean response 80%, 66.25% and 12.5%:", [CIT("15063387")]),
        ], read=ab("3537787", "9307711", "15700313", "25156040", "10604407", "23639862", "18381950", "15014005", "24486592", "15063387"), tags=["Small randomised trials"]),
        E("Risk of cancer and recurrence", "meta-analyses in leukoplakia", [
            ("55 studies, 41,231 patients: malignant change in 6.64% (95% CI 5.21-8.21); more with non-homogeneous lesions (RR 4.23), dysplasia (2.75), lateral tongue (2.09), large size (2.08) and smoking (1.64):", [CIT("39314164")]),
            ("Proliferative verrucous leukoplakia, 17 studies: 43.87% (31.93-56.13):", [CIT("34009718")]),
            ("Recurrence after surgery, 80 studies, 7,614 samples: 22%, less after laser; recurrent lesions had 7.39 times the risk of malignant change:", [CIT("39290142")]),
            ("Network meta-analysis of 11 randomised trials of excision, lasers and photodynamic therapy, 917 patients: least recurrence with Er,Cr:YSGG laser (vs CO2 laser OR 0.04, 0.01-0.18):", [CIT("38632580")]),
            ("Laser vs conventional treatment, 36 articles: fewer recurrences, no effect on malignant change:", [CIT("32540612")]),
        ], read=ab("39314164", "34009718", "39290142", "38632580", "32540612"), tags=[META]),
    ], intro="Several drugs shrink leukoplakia, but none has been shown to prevent cancer, and lesions often return when treatment stops. Erlotinib failed in a placebo-controlled trial with oral cancer-free survival as its endpoint. "
             "Whether excision prevents cancer is under study: early data favour it in the trial that included dysplasia, while a trial in lesions without dysplasia found no difference. PD-1 blockade has activity but no controlled data.")),
]

NAMES = {
    P: ["HPV/p16 (RTOG 0129, MARCH-HPV, HNCIG-EPIC-OPC)", "smoking", "surgery-to-radiotherapy interval (NDURE)", "treatment interruptions (NRG/RTOG)", "radiotherapy quality (TROG 02.02)", "centre volume",
        "TNM 8th and 9th editions", "erythropoietin (Cochrane, DAHANCA 10)", "ELAN-RT", "EGeSOR", "competing mortality", "HETeCo", "neck ultrasound in follow-up (Tata)", "RELAPS", "PET-NECK", "circulating HPV DNA", "guidelines"],
    Q: ["second primary risk", "lung and oesophageal screening", "EUROSCAN", "ECOG C0590", "antioxidant mortality (Quebec)", "EPOC", "leukoplakia (Cochrane, surgery trials, nivolumab)", "guidelines"],
}
UNREADABLE = [
    "ACR Appropriateness Criteria 2023 (staging and post-therapy): only the abstract; the ACR narrative page shows no text, so the ratings by scenario are not given",
    "UK guidelines, 6th edition 2024: the chapter on follow-up could not be reached on the Cambridge page (only the imaging part was read); follow-up is taken from the 2016 edition",
    "ESMO guideline page for head and neck squamous cell carcinoma: did not load, so it is not confirmed that 2020 is still the current version",
    "EHNS survivorship 2022 and AHNS survivorship consensus: abstract only",
    "HETeCo: only the repository abstract of a doctoral thesis (2026); no journal paper found",
]
NO_RESULTS = [
    "PETNECK2 (ISRCTN13709798; UK): phase III, PET-CT-guided patient-initiated vs scheduled follow-up from 1 year after treatment, 698 patients planned; protocol 2024 read (PMC11234619), no results found",
    "DeintensiF: randomised pilot of individualised, less intensive follow-up; protocol 2025 only (PubMed 40380278)",
    "JCOG2405 (Japan; jRCTs031250688): weekly cisplatin with radiotherapy vs radiotherapy, age 70 or older, 250 patients planned; protocol 2026 only (PubMed 42341154)",
    "Metformin and curcumin, 2 x 2 placebo-controlled phase IIb/III (India; CTRI/2018/03/012274), 1,500 patients, second primaries: design paper 2024 only (PubMed 38918654)",
    "Metformin in leukoplakia or erythroplakia (NCT05237960), randomised phase IIb: no results found",
    "Interferon-alpha, isotretinoin and vitamin E, phase III (NCT00054561): no published result found",
]
ERRORS = [
    "General, Surgery + RT vs. Chemo-RT (Singapore, Soo 2005): the page says 199 patients; the abstract says 119 were randomised; https://pubmed.ncbi.nlm.nih.gov/16012523/",
    "General, HPV Status (DAHANCA 5, HPV and hypoxia, Lassen 2010): the page says 'p16- improved LRC overall (HR 0.4, SS)'; the abstract says positive p16 improved outcome (HR 0.41); https://pubmed.ncbi.nlm.nih.gov/19910068/",
    "General, Planned Neck Dissection: the trial is headed 'RTOG 98.02'; it is TROG 98.02 (Trans Tasman), as the text below the heading says; https://pubmed.ncbi.nlm.nih.gov/18286488/",
    "Second Primary, Overview and INT/RTOG 91-15 (Khuri 2006): the page gives HR 1.3 (second primaries) and 1.6 (death) as former smokers vs non-smokers; in the abstract these are current vs former smokers (1.32 and 1.60), and 1.64 and 2.51 are current vs never smokers; https://pubmed.ncbi.nlm.nih.gov/16595780/",
    "Second Primary, SAKK 10/94 (Taussky 2005): the page presents 521 patients as the SAKK trial; the abstract says 224 came from SAKK 10/94 and 297 from Geneva (concomitant boost); https://pubmed.ncbi.nlm.nih.gov/15936546/",
]
