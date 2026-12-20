"""Breast topic H (second pass): RT technique trials (IMRT, prone position, breath hold), protons vs photons,
skin care for acute radiation dermatitis, and omission of RT after breast-conserving surgery (December 2026).

Numbers were read at the sources in each entry's "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/H_technique_omission.md). PRIME II 10-year, the EUROPA interim analysis, MC1635 and
the ABCSG 8A correction note are in gen_breast_a.py and are not repeated here.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401

TECH = "Breast/RT_technique"
RAND = "Breast/Randomized"
BCT = "Breast/Early_breast/BCT"
TOX = "Breast/RT_toxicity"
TOXB = "Toxicity/Breast"

L_TECH = wiki("Breast/RT_technique", "RT technique")
L_TOX = wiki("Breast/RT_toxicity", "RT toxicity")
L_RAND = wiki("Breast/Randomized", "Randomized trials")
L_BCT = wiki("Breast/Early_breast/BCT", "Breast conserving therapy")


def ra(*pairs):
    return "Read at: " + "; ".join(a(u, l) for l, u in pairs) + "."


# ===================================================================== RT technique: IMRT
PIGNOL10 = E("Canadian breast IMRT trial (Pignol; multicentre)", "breast IMRT vs standard wedged tangents: 10-year results", [
    "Randomised multicentre trial, 331 patients, 50 Gy in 25 fractions with or without a 16 Gy boost (design as in the book above, which has the 2008 report on acute dermatitis).",
    "2016 -- Pignol JP, Truong P, Rakovitch E, Sattler MG, Whelan TJ, Olivotto IA. Radiother Oncol 2016;121(3):414-419. " + doi("10.1016/j.radonc.2016.08.021") + ". Median follow-up 9.8 years; 241 patients assessed.",
    ("Outcomes:", [
        "Chronic breast pain (primary endpoint, assessed by blinded trained observers): no significant difference, OR 0.74 (range given as 0.432-1.271).",
        "No difference in cosmesis or quality of life (secondary endpoints).",
        "Chronic pain was associated with young age (p=0.013) and with pain during RT (p&lt;0.001). Acute moist desquamation was associated with late subcutaneous fibrosis (p=0.003) and telangiectasia (p=0.039). Pain during RT was associated with worse self-assessed cosmesis and quality of life (both p&lt;0.001).",
    ]),
    "Conclusion: breast IMRT cannot be recommended for all patients to reduce long-term side effects; because late toxicity tracks acute toxicity, which rises with poor dose distribution, IMRT may help selected patients.",
], read=[("McMaster Experts record (abstract)", "https://experts.mcmaster.ca/display/publication194993")],
   tags=["Numbers from the abstract"])

# ===================================================================== RT technique: prone vs supine
VESPRINI = E("Sunnybrook multicentre trial (Vesprini; Canada)", "supine vs prone breast IMRT, women with large breasts", [
    "Phase 3 multicentre single-blind randomised trial, 1:1 (NCT01815476). 378 randomised, 357 analysed (supine 182, prone 175). Bra band 40 inches or more and/or cup D or larger; invasive cancer or DCIS after breast-conserving surgery; breast-only RT. "
    "Breast IMRT 50 Gy in 25 fractions with or without a 10-16 Gy boost from April 2013 to June 2016 (n=167); after a June 2016 amendment mostly 42.5 Gy in 16 (177 of 190). Primary endpoint moist desquamation.",
    "2022 -- Vesprini D, Davidson M, Bosnic S, et al. JAMA Oncol 2022;8(7):994-1000. " + doi("10.1001/jamaoncol.2022.1479") + ", " + pm(35616948) + ".",
    ("Outcomes (supine vs prone):", [
        "Moist desquamation of any grade 39.6% vs 26.9%; OR 1.78 (95% CI 1.24-2.56), p=0.002. Multivariable OR for supine position 1.99 (1.48-2.66), p&lt;0.001.",
        "Grade 3 moist desquamation 15.4% vs 8.0%; OR 2.09 (1.62-2.69), p&lt;0.001.",
        "Grade 2 pain 7.7% vs 5.1% (p=0.44); grade 2 erythema 80.8% vs 77.1% (p=0.67); grade 1 oedema 46.3% vs 48.0% (p=0.75). No differences in quality of life.",
        "Other predictors of moist desquamation: boost (OR 2.71), conventional (extended) fractionation (OR 2.85) and bra size (OR 2.56).",
        "Unplanned subgroups: with conventional fractionation, moist desquamation 51.1% vs 35.2% and grade 3 23.9% vs 10.2%; with hypofractionation the differences were not significant (hypothesis-generating).",
    ]),
    "Conclusion: prone positioning significantly reduced moist desquamation in women with large breasts; the authors suggest that prone treatment be considered for women with large breast size.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9136674")])

GHENT = E("Ghent University Hospital (Mulliez, Veldeman, De Neve; Belgium)", "prone tangential IMRT vs supine multibeam IMRT, hypofractionated whole-breast RT, large breasts", [
    "Single-centre non-blinded randomised trial (NCT00887523), described as phase 2 in the 5-year paper; 100 women with large breasts, December 2010 to December 2012. Primary endpoint acute moist desquamation. Hypofractionated (schedule not shown in the abstract read).",
    ("2013 -- acute results: Mulliez T, Veldeman L, van Greveling A, Speleers B, Sadeghi S, Berwouts D, Decoster F, Vercauteren T, De Gersem W, Van den Broecke R, De Neve W. Radiother Oncol 2013 (volume and pages not read), " + pm(24044803) + ".", [
        "Prone vs supine: better target coverage (p&lt;0.001) and homogeneity (p&lt;0.001), less overdosage (p=0.001), lower ipsilateral lung dose (p&lt;0.001) and mean LAD dose (p=0.007); heart dose lower but not significantly.",
        "Less acute desquamation (p&lt;0.001); moist desquamation about 3-fold lower (p=0.04 by chi-square test, p=0.07 by Fisher's test); less dermatitis (p&lt;0.001) and oedema (p=0.005); pruritus and pain p=0.06; 2- to 4-fold fewer grade 2-3 events. Counts per arm are not shown in the abstract.",
        "Conclusion: the authors call this level I evidence for replacing supine by prone IMRT in women with large breasts and ask for multi-institutional confirmation.",
    ]),
    ("2021 -- 5-year results: Int J Radiat Oncol Biol Phys 2021;110(3):766-771. " + doi("10.1016/j.ijrobp.2021.01.026") + ", " + pm(33508375) + ". Authors not shown on the page read.", [
        "Over time, prone position was associated with less grade 2 late toxicity.",
        "At 5 years, grade 1 or worse, supine vs prone: retraction 56% vs 54%; fibrosis outside the tumour bed 33% vs 24%; tumour-bed fibrosis 49% vs 46%; oedema 11% vs 8%; telangiectasia 8% vs 3%; breast pain 6% vs 8%; pigmentation 19% vs 0% (significant).",
        "Good or excellent photographic cosmesis 92% (prone) vs 75% (supine). 5-year overall survival 96% in both arms.",
        "Conclusion: prone positioning reduces late toxicity.",
    ]),
], read=[("2013 abstract (QxMD)", "https://read.qxmd.com/read/24044803/hypofractionated-whole-breast-irradiation-for-patients-with-large-breasts-a-randomized-trial-comparing-prone-and-supine-positions"),
         ("2021 abstract (PubMed mirror)", "https://api-pubmed-ncbi.laibokeji.com/33508375")],
   tags=["Randomised phase II", "Abstract only"])

PAELINCK = E("Ghent and Liege (Paelinck; Belgium)", "simultaneous integrated boost vs sequential boost, prone hypofractionated whole-breast RT", [
    "Two-centre randomised trial (called phase III in the header and phase II in the methods); 168 randomised (84 per arm), all treated prone. Whole breast 40.05 Gy in 15 fractions. "
    "Sequential boost 10 Gy in 4 (negative margins) or 14.88 Gy in 6 (close or positive margins) vs integrated boost to 46.8 Gy (negative) or 49.95 Gy (positive) within the 15 fractions. Primary endpoint acute moist desquamation.",
    "2017 -- Paelinck L, Gulyban A, Lakosi F, et al. Radiother Oncol 2017;122(1):30-36. " + doi("10.1016/j.radonc.2016.12.023") + ".",
    ("Outcomes (sequential vs integrated boost):", [
        "Moist desquamation 6/83 vs 6/83 (7% each), not significant.",
        "Grade 2-3 dermatitis 38/83 vs 24/83, p=0.037; pruritus 61% vs 43%, p=0.015; oedema 68 vs 59, p=0.071.",
        "The integrated boost arm was younger (mean age 55.7 vs 59.5 years, p=0.028).",
    ]),
    "Conclusion: the integrated boost did not increase acute moist desquamation and appears safe in the acute phase; long-term data are needed.",
], read=[("full text (ORBi, Liege)", "https://orbi.uliege.be/bitstream/2268/234260/1/Does%20an%20integrated%20boost%20increase%20acute%20toxicity%20in%20prone%20hypofractionated%20breast%20irradiation%20A%20randomized%20controlled%20trial.pdf")],
   tags=["Early results only"])

# ===================================================================== RT technique: breath hold
HS1 = E("UK HeartSpare Stage I (Bartlett; Royal Marsden)", "voluntary deep-inspiration breath hold vs breath hold with an active breathing control (ABC) device, left-sided breast RT", [
    "Phase III randomised crossover trial: 23 left-sided patients, 40 Gy in 15 fractions; one technique for fractions 1-7 and the other for fractions 8-15.",
    "2013 -- Bartlett FR, Colgan RM, Carr K, Donovan EM, McNair HA, Locke I, Evans PM, Haviland JS, Yarnold JR, Kirby AM. Radiother Oncol 2013;108:242-247. " + doi("10.1016/j.radonc.2013.04.021") + ".",
    ("Outcomes (ABC vs voluntary breath hold):", [
        "Heart NTDmean 0.6 vs 0.6 Gy (p=0.41); LAD NTDmean 3.8 vs 3.5 Gy (p=0.18); LAD maximum 32.6 vs 30.6 Gy (p=0.18); ipsilateral lung NTDmean 4.2 vs 4.2 Gy (p=0.53).",
        "Reproducibility was similar; anterior-posterior displacement on cone-beam CT was lower with voluntary breath hold (p=0.03 and p=0.01).",
        "Patients preferred voluntary breath hold for comfort (12 vs 1, 9 with no preference; p=0.007), as did radiographers (9 vs 3; p=0.03). Planning CT took 24 vs 27 minutes (p=0.02) and set-up 9 vs 11 minutes (p=0.04), shorter with voluntary breath hold.",
    ]),
    "Conclusion: the two techniques were comparable for reproducibility and heart sparing; voluntary breath hold was preferred and is quicker and cheaper.",
], read=[("full text (Southampton ePrints)", "https://eprints.soton.ac.uk/365657/1/Bartlett_20et_20al_20R_26O_202013.pdf")])

HS2 = E("UK HeartSpare Stage II (Bartlett; Royal Marsden)", "supine voluntary deep-inspiration breath hold vs free-breathing prone RT, left breast, larger breasts", [
    "Randomised crossover trial: estimated breast volume over 750 cm3, left breast RT after breast-conserving surgery, 40 Gy in 15 fractions; order of techniques randomised (fractions 1-7 vs 8-15). 34 recruited, 28 with complete dosimetry.",
    "2015 -- Bartlett FR, Colgan RM, Donovan EM, McNair HA, Carr K, Evans PM, Griffin C, Locke I, Haviland JS, Yarnold JR, Kirby AM. Radiother Oncol 2015;114(1):66-72. " + doi("10.1016/j.radonc.2014.11.018") + ".",
    ("Outcomes (supine breath hold vs prone):", [
        "LAD NTDmean (primary endpoint) 2.9 vs 7.8 (p&lt;0.001); heart NTDmean 0.4 vs 0.7 (p&lt;0.001). Units not shown on the page read.",
        "Set-up errors on clip-based cone-beam CT were smaller with supine breath hold (3.0 vs 6.5 mm and 3.5 vs 5.4 mm; type of error not shown).",
    ]),
    "Conclusion: in larger-breasted women, supine voluntary breath hold gave better heart sparing and reproducibility than free-breathing prone RT.",
], read=[("Southampton ePrints record", "https://eprints.soton.ac.uk/378553/")])

# ===================================================================== RT technique: protons
RADCOMP = E("RADCOMP (RadComp Consortium, USA; PCORI-funded)", "proton vs photon RT including the internal mammary nodes", [
    "Phase III pragmatic, unblinded, randomised comparative-effectiveness trial (NCT02603341) at 32 US centres; insurance approval for protons was needed to enrol. 1,239 enrolled (proton 624, photon 615). "
    "Non-metastatic or locally recurrent invasive cancer after mastectomy or lumpectomy with axillary surgery; breast or chest wall plus regional nodes including the internal mammary nodes, 45-50.4 Gy in 1.8-2 Gy fractions with or without a boost. "
    "Median age 50; mastectomy 69.6%; left-sided or bilateral 61.8%; few cardiovascular risk factors 80.6%. "
    "Primary endpoint major cardiac events (hypothesis: 10-year incidence reduced from 6.3% to 3.8%); other aims non-inferiority for locoregional and any recurrence, and quality of life.",
    "2025 -- MacDonald SM, Pugh S, Paulus R, et al. ASTRO 2025 Annual Meeting, plenary, abstract LBA 01 (29 September 2025). No journal paper found. Quality of life through 6 months.",
    ("Outcomes (6 months; questionnaire completion 86.5%):", [
        "No clinically meaningful differences in PROMIS fatigue, cosmetic satisfaction, BREAST-Q or FACT-B.",
        "PRO-CTCAE shortness of breath (none vs any): OR 0.74 (95% CI 0.59-0.93) favouring protons, not significant after adjustment for multiple testing; no difference for severe shortness of breath or for chest pain.",
        "Treatment satisfaction favoured protons: would recommend the treatment OR 0.13 (0.08-0.22), would choose it again OR 0.11 (0.07-0.18), both p&lt;0.001 (unblinded trial).",
        "Cardiac events and recurrence: not yet reported; efficacy results are expected in several years.",
    ]),
    "Conclusion (presenter): quality of life was excellent and similar with protons and photons through 6 months; the satisfaction differences must be read in the context of an unblinded trial.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/11-november/proton-vs-photon-radiation-therapy-for-nonmetastatic-breast-cancer/"),
         ("ASTRO news release", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2025/first-randomized-study-comparing-proton-and-photon-radiation-therapy-for-breast-cancer-finds-both-pr")],
   tags=["Congress report only", "Early results only"])

HOLT = E("Holt 2023 meta-analysis (Oxford)", "clinical outcomes of proton beam therapy for early breast cancer", [
    "Systematic review and meta-analysis of non-randomised studies: 32 studies, 1,452 patients, median follow-up 2-59 months. No randomised trial had reported (6 ongoing, 3,298 patients).",
    "2023 -- Holt F, Probert J, Darby S, et al. Int J Radiat Oncol Biol Phys 2023;117(4):869-882. " + doi("10.1016/j.ijrobp.2023.02.023") + ", " + pm(36868521) + ".",
    "Severe dermatitis after scanning proton therapy to the whole breast or chest wall 5.7% (95% CI 4.2-7.6; 12 studies, 41/723); moderate dermatitis 59.3% (48.5-69.3); severe dermatitis after passive scattering 22% (15/69).",
    "Severe pneumonitis 1/257; no cardiac events after scanning proton therapy (0/220); no severe rib fracture; implant removal after proton therapy with reconstruction 19%. Recurrence was not pooled (19 locoregional recurrences in 867 patients).",
    "Conclusion: severe dermatitis (about 6%) was the commonest severe effect and other severe effects were 1% or less; longer-term safety compared with photons is unproven until randomised trials report.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7615202")], tags=["Meta-analysis", "Not randomised"])

PROTON_AWAITED = HTML("after:Clinical", (
    "<p><b>Awaited (no randomised outcome results in December 2026):</b> the <b>DBCG Proton Trial</b> (Denmark, NCT04291378), photons vs protons for "
    "patients whose photon plan gives a high mean heart dose or lung dose; a report on the first 43 proton-arm patients (Fuglsang Jensen M, et al. Acta Oncol "
    "2022;61(2):223-230, " + doi("10.1080/0284186X.2021.1986229") + ") gave a median mean heart dose of 1.5 Gy (50 Gy arm) and 1.1 Gy (40 Gy arm), and 28 patients "
    "needed one plan adaptation, 8 two and 1 five. <b>PARABLE</b> (UK, ICR-CTSU, ISRCTN14220944), protons vs photon arc therapy for patients with an estimated "
    "lifetime risk of radiation-related late heart toxicity of about 2% or more; co-primary outcomes mean heart dose and patient-reported breast symptoms at "
    "2 years; target 192; recruitment closed 31 October 2025, completion expected 31 December 2030. RADCOMP's cardiac and recurrence endpoints are also awaited. "
    + ra(("DBCG report (Acta Oncol)", "https://medicaljournalssweden.se/actaoncologica/article/view/21380"),
         ("PARABLE (ISRCTN)", "https://www.isrctn.com/pdf/ISRCTN14220944"),
         ("PARABLE (ICR)", "https://www.icr.ac.uk/research-and-discoveries/centres-and-strategic-collaborations/clinical-trials-and-statistics-unit-icr-ctsu/detail/parable"))
    + "</p>"))

add(TECH, "RT technique: Canadian IMRT 10-year; prone vs supine (Sunnybrook, Ghent), prone integrated boost (Ghent/Liege); "
          "HeartSpare I and II breath hold; RADCOMP protons vs photons (ASTRO 2025), Holt 2023 proton meta-analysis; DBCG Proton and PARABLE awaited",
    S("after:Whole_Breast_RT", "Prone vs supine position: randomised trials", [VESPRINI, GHENT, PAELINCK],
      intro="The book has no section on prone position. HeartSpare Stage II (supine breath hold vs prone) is in the box under Active Breath Hold below. "
            "A Ghent randomised trial of prone vs supine whole-breast and nodal RT in 15 or 5 fractions (NCT03280719) had no published results in December 2026, "
            "and the NYU prone breast and nodal RT reports are single-arm."),
    S("after:IMRT", "Newer long-term results", [PIGNOL10],
      intro="No 10-year report of the Cambridge breast IMRT trial was found in December 2026."),
    S("after:Active_Breath_Hold", "Randomised trials of breath hold technique", [HS1, HS2],
      intro="No randomised trial of breath hold vs free breathing with clinical endpoints was found in December 2026; the trials below are crossover dosimetry trials. "
            "A 2022 meta-analysis of breath hold vs free breathing (Lu Y, et al. Front Oncol 2022;12:845037, " + pm(35530354) + ") pooled 41 retrospective "
            "dosimetric studies of 3,599 left-sided patients and is not level-1 evidence."),
    S("after:Clinical", "Randomised trial of protons vs photons, and a meta-analysis", [RADCOMP, HOLT],
      intro="MC1635 (protons or photons chosen by the treating team, fractionation randomised) is in the box above."),
    PROTON_AWAITED,
    )

# ===================================================================== Breast/Randomized: technique pointers
RAND_TECH = HTML("after:Whole_Breast_2D/3D_vs._IMRT_(including_SIB)", (
    "<h4>Newer technique trials (full entries on " + L_TECH + ")</h4><ul>"
    "<li><b>Canada (Pignol) 10-year results</b> (Radiother Oncol 2016): no significant difference in chronic breast pain, cosmesis or quality of life between breast IMRT and wedged tangents.</li>"
    "<li><b>Prone vs supine, large breasts:</b> Sunnybrook multicentre trial (JAMA Oncol 2022), moist desquamation 26.9% prone vs 39.6% supine; Ghent randomised phase II (2013 acute results, 2021 5-year results), less acute and late toxicity with prone IMRT.</li>"
    "<li><b>Prone hypofractionated RT with integrated vs sequential boost</b> (Ghent and Liege, Radiother Oncol 2017): moist desquamation 7% in each arm, less grade 2-3 dermatitis with the integrated boost.</li>"
    "<li><b>Breath hold</b> (HeartSpare Stage I and II crossover trials) and <b>protons vs photons</b> (RADCOMP, 6-month quality of life only).</li></ul>"))

# ===================================================================== skin care: meta-analyses
BARRIER_MA = E("Barrier film meta-analysis (Dejonckheere 2023; Bonn)", "barrier films (Mepitel film, Hydrofilm) vs control to prevent acute radiation dermatitis", [
    "Systematic review and meta-analysis of 5 randomised trials, 663 patients (over 90% Caucasian): Mepitel film 3 trials, Hydrofilm 2. Film-forming gels and creams (StrataXRT, Cavilon) excluded. The Canadian Mepitel trial gave about 57% of patients.",
    "2023 -- Dejonckheere CS, Dejonckheere E, Layer JP, et al. Breast 2023 (online 5 July 2023; journal taken from the DOI, volume and pages not read). " + doi("10.1016/j.breast.2023.07.001") + ".",
    "Pooled (random effects): grade 2 or worse dermatitis 11% vs 42%, OR 0.16 (95% CI 0.08-0.34), p&lt;0.001; grade 3 dermatitis 1% vs 7%, OR 0.18 (0.08-0.39), p&lt;0.001; moist desquamation 2% vs 16%, OR 0.12 (0.03-0.54), p=0.006. No pooling by product.",
    "Conclusion: barrier films are an excellent tool for prevention in Caucasian patients having whole-breast or chest wall RT and should be routinely considered; trials were unblinded and mostly in Caucasian women.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10404536")], tags=["Meta-analysis"])

STEROID_MA = E("Topical corticosteroid meta-analysis (Liu 2024)", "topical corticosteroids vs control to prevent acute radiation dermatitis in breast cancer", [
    "Updated systematic review and meta-analysis (PROSPERO CRD42024507890; search to 1 February 2024): 13 randomised trials, 1,172 patients.",
    "2024 -- Liu W, Wang L, Meng D, Hong C, Zhang Q, Yang J. Asia Pac J Oncol Nurs 2024;11(9):100553. " + doi("10.1016/j.apjon.2024.100553") + ", " + pm(39185079) + ".",
    "Grade 2 or worse dermatitis (RTOG): 5 studies, 520 patients, OR 0.22 (95% CI 0.14-0.32), p&lt;0.01, I2 0%. Grade 2 or worse dermatitis (CTCAE): 5 studies, 495 patients, OR 0.56 (0.37-0.84), p&lt;0.01, I2 8%. Moist desquamation: 11 studies, 1,074 patients, OR 0.31 (0.22-0.44), p&lt;0.01, I2 0%. No publication bias (Egger p=0.254). No separate pooling by drug.",
    "Conclusion: topical corticosteroids effectively prevent acute radiation dermatitis in breast cancer; the trials were small and larger multicentre trials are needed.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11342102")], tags=["Meta-analysis"])

PBMT_MA = E("Photobiomodulation meta-analysis (Gobbo 2023; MASCC group)", "photobiomodulation therapy vs control to prevent acute radiation dermatitis", [
    "Systematic review and meta-analysis: 5 randomised trials (4 in breast cancer, 1 in head and neck cancer), 4 pooled.",
    "2023 -- Gobbo M, Rico V, Marta GN, et al. Support Care Cancer 2023;31(4):227. " + doi("10.1007/s00520-023-07673-y") + ", " + pm(36952036) + ".",
    "Grade 2-3 vs grade 0-1 dermatitis at the end of RT: OR 0.28 (95% CI 0.15-0.53), p&lt;0.0001. Grade 3 at the end of RT: OR 0.15 (0.03-0.93), p=0.04. RT interruptions: OR 0.81 (0.10-6.58), not significant.",
    "Conclusion: photobiomodulation may be effective in preventing grade 2-3 dermatitis; the trials were small, mostly from one group, and the protocols were not standardised.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10034256")], tags=["Meta-analysis"])

DEO_MA = E("Antiperspirant and deodorant meta-analysis (Salvestrini 2023; MASCC group)", "antiperspirant or deodorant use vs none during breast RT", [
    "Systematic review and meta-analysis of 5 randomised trials (search 1946 to September 2020; total patients not shown on the page read).",
    "2023 -- Salvestrini V, Marta GN, Caini S, et al. Support Care Cancer 2023;31:198. " + doi("10.1007/s00520-023-07657-y") + ", " + pm(36867303, "PubMed (ID from a search listing)") + ".",
    "Deodorant vs none: grade 1 or worse dermatitis OR 0.81 (95% CI 0.54-1.21), p=0.31; grade 2 or worse OR 0.90 (0.65-1.25), p=0.53; grade 3 OR 0.54 (0.26-1.12), p=0.10; pruritus OR 0.73 (0.29-1.81), p=0.50; pain OR 1.05 (0.43-2.52), p=0.92.",
    "Conclusion: antiperspirant or deodorant use did not significantly affect acute dermatitis, pruritus or pain; the evidence does not support advising against it during RT.",
], read=[("Springer abstract", "https://www.doi.org/10.1007/s00520-023-07657-y")], tags=["Meta-analysis", "Abstract only"])

# ===================================================================== skin care: randomised trials, barrier films
MEPITEL_CA = E("Canadian multicentre Mepitel film trial (Behroozian, Chow)", "Mepitel film vs usual care to prevent acute radiation dermatitis", [
    "Open-label multicentre randomised phase III, 2:1 (NCT04166799 according to the registry listing), January 2020 to May 2022. Modified intention-to-treat 376 (Mepitel 251, usual care 125). "
    "Women with large breasts after lumpectomy (bra size 36 inches or more, or cup C or larger) or after mastectomy; breast or chest wall RT with or without nodal RT, 50 Gy in 25 fractions or 40-42.6 Gy in 15-16. "
    "Film applied to the whole breast or chest wall on day 1 and replaced on the last day of RT (protection for about 2 weeks after RT). Primary endpoint grade 2-3 dermatitis.",
    "2023 -- Behroozian T, Milton L, Karam I, Zhang L, Ding K, Lou J, et al. J Clin Oncol 2023 (online 3 January 2023; volume and pages not read). " + doi("10.1200/JCO.22.01873") + ".",
    ("Outcomes (Mepitel film vs usual care):", [
        "Grade 2-3 dermatitis 15.5% (39/251) vs 45.6% (57/125); OR 0.20 (95% CI 0.12-0.34), p&lt;0.0001.",
        "Grade 3 dermatitis 2.8% (7) vs 13.6% (17); OR 0.19 (0.07-0.45), p&lt;0.0002.",
        "Moist desquamation 8.0% (20) vs 19.2% (24); OR 0.36 (0.19-0.68), p=0.002.",
        "Patient-reported RISRAS scores favoured film (tenderness, discomfort or pain p=0.001; burning p=0.004; total p=0.005), as did clinician RISRAS erythema, moist desquamation and total scores (all p&lt;0.0001).",
    ]),
    "Adverse events: 3 patients removed the film early (2 for rash, 1 for pruritus).",
    "Conclusion: Mepitel film significantly reduces radiation dermatitis in patients having breast RT.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/01-january/silicone-film-to-prevent-acute-radiation-dermatitis-in-patients-with-breast-cancer/"),
         ("citation: Dejonckheere commentary, Strahlenther Onkol 2024 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10965655")],
   tags=["Numbers from a news report of the paper"])

MEPITEL_CH = E("Swiss Mepitel film trial (Valcarenghi; two hospitals)", "Mepitel film vs urea cream (standard care), small breasts", [
    "Open-label multicentre randomised phase III, 1:1 (NCT02741258), January 2016 to December 2020. 161 randomised, 154 evaluable (control 79, Mepitel 75). Breast-conserving surgery and whole-breast RT, bra cup size 1 or 2; concurrent chemotherapy excluded. "
    "Film applied before the planning CT, changed about weekly and removed at the end of RT (or 2 weeks later if toxicity was above grade 1). Control: urea cream, plus antiseptic cream at moist desquamation. Primary endpoint moist desquamation (RTOG grade 2 or worse).",
    "2025 -- Valcarenghi D, Tolotti A, Vees H, Torri V, Liptrott SJ, Presta G, Puliatti A, Moser L, Sari D, Valli M. Clin Transl Radiat Oncol 2025;52:100936. " + doi("10.1016/j.ctro.2025.100936") + ", " + pm(40110362) + ".",
    ("Outcomes (Mepitel vs control):", [
        "Moist desquamation 9.5% vs 13.9%; RR 0.68 (95% CI 0.28-1.66), p=0.393 (primary endpoint not met).",
        "Any skin toxicity 90.5% vs 94.9%; RR 0.95 (0.87-1.04), p=0.294.",
        "Median time to first skin toxicity 26 vs 21 days; HR 0.71 (0.51-0.99), p=0.035 (adjusted HR 0.62, 0.49-0.96, p=0.028). Median time to recovery 17 vs 32 days, p=0.027 (adjusted HR 1.38, 0.99-1.93, p=0.059).",
        "Grade 4 toxicity 0 vs 1 (1.3%). Patient-reported erythema or dermatitis 27.3% vs 54.8%. No device intolerance.",
    ]),
    "Conclusion: the primary endpoint was not met; there was a trend to less toxicity, later onset and faster recovery, with good tolerance. The trial was partly funded by the film's maker.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11919610")])

NZ_STRATA = E("New Zealand intra-patient trial (Herst; three centres)", "Mepitel film vs StrataXRT gel after mastectomy", [
    "Phase III multicentre unblinded randomised trial (ACTRN12621000124831) with intra-patient control: the chest wall was split into medial and lateral halves and each half was randomised to film or StrataXRT, used from the start of RT to 4 weeks after. "
    "93 recruited, 80 analysed. Post-mastectomy chest wall RT, 3D-CRT (n=28) or IMRT/VMAT (n=52); 40.05 Gy in 15 fractions (n=70), 26 Gy in 5 (n=7) or 50 Gy in 25 (n=3); bolus under 5 mm in 30. Non-inferiority margin 7.5% for StrataXRT vs film.",
    "2025 -- Herst P, van Schalkwyk M, Baker N, et al. J Med Imaging Radiat Oncol 2025;69(4):440-446. " + doi("10.1111/1754-9485.13850") + ", " + pm(40223795) + " (correction published 8 September 2025).",
    ("Outcomes (StrataXRT vs film halves):", [
        "Moist desquamation (primary endpoint) 26% (21/80) vs 20% (16/80); difference 6% (95% CI -5 to 18), p=0.413; non-inferiority of StrataXRT was not shown.",
        "Researcher-scored RISRAS lower under film (p=0.022); patient-scored RISRAS p=0.815. RTOG grade higher under StrataXRT (p=0.011; difference 21%, 95% CI 5-36). Itch not different (p=0.267).",
        "7 patients withdrew because of film reactions and 3 were excluded after a reaction to a film test patch. Of 63 asked, 27 preferred StrataXRT, 20 film and 16 had no preference. Cost about NZ$75 (film) vs NZ$338 (StrataXRT) per patient.",
    ]),
    "Conclusion: StrataXRT was not non-inferior for moist desquamation; visible reactions were milder under film, which was cheaper, while StrataXRT was better tolerated; both are offered as options.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12175215/")])

HERST14 = E("New Zealand intra-patient trial (Herst 2014)", "Mepitel film vs aqueous cream, within the same patient", [
    "Intra-patient randomised controlled trial in 78 breast cancer patients (number from the title); unblinded.",
    "2014 -- Herst PM, Bennett NC, Sutherland AE, Peszynski RI, Paterson DB, Jasperse ML. Radiother Oncol 2014 (volume and pages not read). " + doi("10.1016/j.radonc.2014.01.005") + ".",
    "Result figures not read. The press release states that film applied from day 1 prevented moist desquamation; a thesis on the first 20 patients reported that film completely prevented moist desquamation and reduced reaction severity by more than 90%.",
    "This trial is one of the three Mepitel trials in the barrier film meta-analysis above.",
], read=[("ScienceDaily press release", "https://www.sciencedaily.com/releases/2014/02/140212112849.htm"),
         ("Sutherland thesis (Otago)", "https://ourarchive.otago.ac.nz/handle/10523/5458")],
   tags=["Numbers from a news report of the paper"])

HYDROFILM = E("Bonn intra-patient trials (Schmeel; Germany, two centres)", "Hydrofilm polyurethane film vs urea lotion on two halves of the breast", [
    "Trial 1 (conventional fractionation): Schmeel et al., Acta Oncol 2018 (" + doi("10.1080/0284186X.2018.1441542") + "), enrolled September 2016 to September 2017; figures not read.",
    "Trial 2 (hypofractionated): prospective intra-patient randomised trial (medial and lateral halves of the breast randomised to film or urea lotion), two centres, unblinded; 80 enrolled, 74 analysed; 40.05 Gy in 15 fractions with IMRT or VMAT (25 also had a sequential 16 Gy boost in 8 fractions; skin scored after 40.05 Gy).",
    ("2019 -- Schmeel LC, Koch D, Schmeel FC, et al. Polymers (Basel) 2019;11(12):2112 (volume taken from the DOI). " + doi("10.3390/polym11122112") + ".", [
        "Film vs control halves: mean CTCAE grade 0.54 vs 1.34 (p&lt;0.001); grade 2 or worse 9.5% (7) vs 36.5% (27), p&lt;0.001; dry desquamation 2.7% vs 33.8% (p&lt;0.001); moist desquamation 0 vs 6.8% (p=0.09, not significant).",
        "Erythema and pigmentation measured by spectrophotometry lower under film (p=0.0001, p=0.002); patient-reported itch, pain and burning all lower (p&lt;0.001). 77% preferred the film.",
        "Adverse effects of the film: maculopapular rash 5.2%, mild itch 8.1%, mild redness 10.8%. Dose build-up under the film under 0.1% (phantom).",
    ]),
    ("2023 -- long-term follow-up of both trials: Dejonckheere CS, Lindner K, Bachmann A, et al. J Clin Med 2023;12(22):7195. " + doi("10.3390/jcm12227195") + ". 62 of 130 eligible (47.7%) assessed at a median of 58 months (37-73).", [
        "No difference between film and control halves in spectrophotometry (L* 69.2 vs 69.1, p=0.911) or ultrasound thickness of cutis (3.7 vs 3.9 mm, p=0.525), subcutis (5.5 vs 5.5 mm, p=0.918) or oedema (3.8 vs 5.3 mm, p=0.521).",
        "Conclusion: Hydrofilm is safe for prevention, with no late benefit or harm.",
    ]),
], read=[("2019 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6960998"),
         ("2023 full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10672183/")])

# ===================================================================== skin care: other randomised trials
PBMT = E("Photobiomodulation trials (Robijns; Hasselt, Belgium)", "photobiomodulation (laser) vs sham, with standard skin care", [
    "TRANSDERMIS: randomised trial, 120 breast cancer patients (60 vs 60), MLS laser vs sham, both with topical care. Robijns J, Censabella S, et al. Lasers Surg Med 2018;50(7):763-771. " + doi("10.1002/lsm.22804") + ". "
    "RTOG grade 2 or worse at the end of RT 6.7% vs 30% (p=0.004); grade 3 0 vs 3.4%. Follow-up paper on biophysical measures (Support Care Cancer 2019;27(4):1245-1254, " + doi("10.1007/s00520-018-4487-4") + "): RTOG grade 2 at 66 Gy 6.7% vs 26.7%; erythema (p=0.016) and pigmentation (p=0.019) higher in controls.",
    "LABRA (hypofractionated breast RT, about 71 patients): no significant difference in grade 2 or worse dermatitis at the end of RT; the authors concluded that photobiomodulation was not effective in this setting.",
    "Figures for both trials are as tabulated in two reviews (Rocha 2022, Gobbo 2023); the primary papers were not opened. The pooled analysis is in the photobiomodulation meta-analysis above.",
], read=[("Gobbo 2023 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10034256"), ("Rocha 2022 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9841382")],
   tags=["Numbers from review tables"])

CURCUMIN = E("URCC NCORP trial (Wolf; USA)", "curcumin gel vs HPR Plus vs placebo gel", [
    "Multisite placebo-controlled, semi-blinded randomised phase 2 trial (NCT02536632) in five community practices; 191 randomised (curcumin 64, HPR Plus 65, placebo 62), 171 analysed; conventional fractionation, 44-66 Gy; gel three times daily from day 1 to 1 week after RT.",
    "2019 -- Wolf JR, Gewandter JS, Bautista J, et al. Support Care Cancer 2020;28(7):3303-3311 (online 2019). " + doi("10.1007/s00520-019-05166-5") + ", " + pm(31758326) + ".",
    "End of RT (curcumin / HPR Plus / placebo): radiation dermatitis severity score 2.68 / 2.64 / 2.63 (p=0.929); moist desquamation 25.42% / 20.34% / 22.64% (p=0.805); pain score 1.96 / 2.28 / 2.44 (p=0.840). Exploratory, breast separation 25 cm or more (n=22): severity score 2.70 / 3.57 / 2.95 (p=0.024).",
    "Conclusion: no difference in the primary analysis; a post hoc subgroup suggests curcumin may help women with large separations.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7242117")], tags=["Randomised phase II"])

FULLERENE = E("Single-centre Chinese trial (Wang 2025)", "fullerene cream vs trolamine cream", [
    "Open-label randomised trial, 88 randomised, 81 analysed. One author was employed by a company involved with the product.",
    "2025 -- Wang Q, Shi X, Guo J, Gu Z, Dong X, Qin Y. Front Med 2025;12:1604012. " + doi("10.3389/fmed.2025.1604012") + ".",
    "RTOG grade 2: 4.88% vs 30.00%; grade 0: 26.83% vs 7.50% (p=0.002). Median time to first dermatitis 29 vs 18 days (p&lt;0.001).",
    "Small, unblinded trial.",
], read=[("full text (Frontiers, PDF)", "https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1604012/pdf")])

# ===================================================================== MASCC 2023 guideline
MASCC = G("top", "MASCC 2023: prevention and management of acute radiation dermatitis", [
    ("Prevention, recommended", "Six interventions were recommended for prevention: photobiomodulation therapy and Mepitel film (both in people with breast cancer), "
     "Hydrofilm, mometasone furoate, betamethasone and olive oil. An intervention was recommended when it reached 75% or more agreement in a four-round "
     "Delphi of 42 international experts."
     + refs(GR("Herst 2014, Radiother Oncol (Mepitel film)", "Prophylactic use of Mepitel Film prevents radiation-induced moist desquamation in an intra-patient randomised controlled clinical trial of 78 breast cancer patients", "Herst", 2014, doi="10.1016/j.radonc.2014.01.005"),
            GR("Schmeel 2019, Polymers (Hydrofilm)", "Hydrofilm polyurethane films reduce radiation dermatitis severity in hypofractionated whole-breast irradiation: an objective, intra-patient randomized dual-center assessment", "Schmeel", 2019, doi="10.3390/polym11122112")),
     ""),
    ("Management, recommended", "Mepilex Lite dressings.", ""),
    ("Not recommended", "Most other interventions, because the evidence was insufficient or conflicting or no consensus was reached.", ""),
    ("Evidence review (part 1)", "No graded recommendations: \"Recommendations could not be made solely based on the published evidence due to limited high-quality evidence\". "
     "Mepitel film and photobiomodulation (mostly in breast cancer) were generally effective for prevention; mometasone furoate and betamethasone were generally effective "
     "for prevention, but topical steroids were not shown to help management; StrataXRT was inconsistent; Hydrofilm was promising but sometimes conflicting; Mepilex Lite was "
     "effective for management. Antiperspirant or deodorant should not be encouraged for prevention, while washing with soap and water and using deodorant do not appear to "
     "worsen dermatitis. Advanced RT techniques such as IMRT were outside the review.", ""),
], "From: Behroozian T, Bonomo P, Patel P, Kanee L, Finkelstein S, van den Hurk C, Chow E, Wolf JR. Multinational Association of Supportive Care in Cancer (MASCC) "
   "clinical practice guidelines for the prevention and management of acute radiation dermatitis: international Delphi consensus-based recommendations. "
   "Lancet Oncol 2023;24(4):e172-e185 (" + doi("10.1016/S1470-2045(23)00067-0") + ", " + pm(36990615) + "). <b>Abstract only</b>; strength grades and the population "
   "limits of each item (for example which cancers for Hydrofilm and olive oil) were not read. Part 1: Behroozian T, Goldshtein D, Wolf JR, et al. MASCC clinical practice "
   "guidelines for the prevention and management of acute radiation dermatitis: part 1) systematic review. eClinicalMedicine 2023;58:101886 ("
   + doi("10.1016/j.eclinm.2023.101886") + ", " + pm(37181415) + "; searches to January 2023). The supporting papers listed are trials of these agents read in this "
   "session that predate the guideline; the guideline's own reference list was not read. "
   + ra(("Part 2 abstract (QxMD)", "https://read.qxmd.com/read/36990615/multinational-association-of-supportive-care-in-cancer-mascc-clinical-practice-guidelines-for-the-prevention-and-management-of-acute-radiation-dermatitis-international-delphi-consensus-based-recommendations"),
        ("Part 2 citation (UHasselt)", "https://documentserver.uhasselt.be/handle/1942/39872?mode=full"),
        ("Part 1 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10166790")))

TOP_TOX = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>\n"
    "<p>Newer randomised evidence on preventing acute radiation dermatitis during breast RT:</p>\n<ul>\n"
    "<li><b>Barrier films:</b> in the largest trial (Canada, 376 women with large breasts or after mastectomy), Mepitel film lowered grade 2-3 dermatitis from 45.6% to 15.5%. "
    "A 2023 meta-analysis of 5 trials (663 patients) found OR 0.16 for grade 2 or worse dermatitis and OR 0.12 for moist desquamation. A Swiss trial in women with small breasts did not meet its primary endpoint. "
    "Hydrofilm lowered grade 2 or worse dermatitis (9.5% vs 36.5%) in an intra-patient trial, with no late effect at about 5 years.</li>\n"
    "<li><b>Topical corticosteroids:</b> a 2024 meta-analysis of 13 randomised trials (1,172 patients) found fewer grade 2 or worse reactions (OR 0.22 by RTOG, 0.56 by CTCAE) and less moist desquamation (OR 0.31).</li>\n"
    "<li><b>Photobiomodulation:</b> a 2023 meta-analysis of small trials, mostly from one group, found OR 0.28 for grade 2-3 dermatitis.</li>\n"
    "<li><b>Deodorant:</b> a 2023 meta-analysis of 5 randomised trials found no effect of antiperspirant or deodorant use on dermatitis, itch or pain.</li>\n"
    "<li><b>Guideline:</b> MASCC 2023 (Delphi consensus) recommends photobiomodulation and Mepitel film (in breast cancer), Hydrofilm, mometasone, betamethasone and olive oil for prevention, and Mepilex Lite for management.</li>\n"
    "<li><b>Technique:</b> in women with large breasts, prone IMRT lowered moist desquamation compared with supine IMRT (26.9% vs 39.6%) in a multicentre trial; see " + L_TECH + ".</li>\n"
    "</ul>\n"
    "<p>Details are in the boxes below. See also " + L_TECH + " (IMRT, prone position, protons) and " + L_RAND + ". Grey tags mark results seen only in news reports, abstracts or review tables.</p>"))

add(TOX, "RT toxicity: MASCC 2023 radiation dermatitis guideline; barrier film, topical steroid, photobiomodulation and deodorant meta-analyses; "
         "Mepitel film (Canada, Switzerland, New Zealand), Hydrofilm, photobiomodulation, curcumin and fullerene trials",
    TOP_TOX,
    MASCC,
    S("top", "Meta-analyses: preventing acute radiation dermatitis", [BARRIER_MA, STEROID_MA, PBMT_MA, DEO_MA]),
    S("top", "Randomised trials: barrier films", [MEPITEL_CA, MEPITEL_CH, NZ_STRATA, HERST14, HYDROFILM]),
    S("top", "Randomised trials: other skin care", [PBMT, CURCUMIN, FULLERENE]),
    )

# ===================================================================== pointers: Randomized [Acute_Dermatitis] and Toxicity/Breast
RAND_DERM = HTML("after:Acute_Dermatitis", (
    "<h4>Newer randomised trials and meta-analyses (full entries on " + L_TOX + ")</h4><ul>"
    "<li><b>Barrier films:</b> Canadian phase III Mepitel film trial (J Clin Oncol 2023), grade 2-3 dermatitis 15.5% vs 45.6% with usual care; Swiss phase III (2025), primary endpoint not met; "
    "New Zealand film vs StrataXRT (2025) and Herst 2014; Hydrofilm intra-patient trials (2018, 2019) with 5-year follow-up (2023); barrier film meta-analysis (2023), OR 0.16 for grade 2 or worse dermatitis.</li>"
    "<li><b>Other agents:</b> topical corticosteroid meta-analysis (2024); photobiomodulation trials and meta-analysis (2023); deodorant meta-analysis (2023), no harm; curcumin vs HPR Plus vs placebo (randomised phase II, negative); fullerene cream (small trial).</li>"
    "<li><b>Guideline:</b> MASCC 2023 recommendations.</li>"
    "<li><b>Position:</b> prone vs supine trials in women with large breasts are on " + L_TECH + ".</li></ul>"))

TOP_TOXB = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>\n<ul>\n"
    "<li><b>Acute radiation dermatitis:</b> barrier films lowered grade 2 or worse dermatitis in a 2023 meta-analysis of 5 trials (OR 0.16), and topical corticosteroids did so in a 2024 meta-analysis of 13 trials. "
    "Trials, meta-analyses and the MASCC 2023 recommendations are on " + L_TOX + ".</li>\n"
    "<li><b>Position and technique:</b> prone IMRT gave less moist desquamation than supine IMRT in women with large breasts (26.9% vs 39.6%), and better photographic cosmesis at 5 years in a smaller trial (92% vs 75%); "
    "at 10 years the Canadian breast IMRT trial found no difference in chronic pain or cosmesis. See " + L_TECH + ".</li>\n"
    "<li><b>Late breast effects of fractionation and boost</b> (induration, fibrosis, cosmesis) in the newer trials are in the boxes on " + L_BCT + ".</li>\n"
    "</ul>"))

add(RAND, "Randomized: pointers to technique trials (Canadian IMRT 10-year, prone vs supine, HeartSpare, RADCOMP) and skin care trials; ABCSG 8A 10-year, Canadian luminal A analysis",
    RAND_TECH,
    RAND_DERM,
    )
add(TOXB, "Toxicity/Breast: pointers to radiation dermatitis and technique evidence", TOP_TOXB)

# ===================================================================== omission
ABCSG10 = E("ABCSG 8A (Austrian Breast and Colorectal Cancer Study Group)", "endocrine therapy with or without whole-breast RT after breast-conserving surgery: 10-year results", [
    "Randomised trial in low-risk postmenopausal patients (design as in the book, which has the 2005 abstract and the 2007 5-year paper).",
    "2020 -- Fastner G, Sedlmayer F, Widder J, et al. Eur J Cancer 2020;127:12-20. " + pm(31962198, "PubMed (ID from a search listing)") + " (DOI not read). Median follow-up 9.9 years.",
    ("Outcomes (RT vs no RT):", [
        "10-year local recurrence-free survival 97.5% vs 92.5%; HR 0.27 (confidence interval not read), p&lt;0.001.",
        "Local recurrence 2.5% vs 7.6% at 10 years (p=0.0004 in a 2023 review table); 0.5% vs 5.1% at 5 years in this report.",
        "10-year DFS 94.5% vs 88.4%, p=0.02. Overall survival not significantly different (10-year 86.6% vs 87.6%, p=0.18, 831 patients analysed, from the 2023 review table).",
    ]),
    "Conclusion: whole-breast RT significantly improved local recurrence-free and disease-free survival in low-risk patients after breast-conserving surgery, without an overall survival gain; a commentary notes that the absolute benefit grew with longer follow-up.",
], read=[("Krug and Duma commentary, Strahlenther Onkol 2020 (PDF)", "https://link.springer.com/content/pdf/10.1007/s00066-020-01617-9.pdf"),
         ("Chadha 2023 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10721824")],
   tags=["Numbers from a summary of the paper"])

CANADA_LUMA = E("Canadian trial (Fyles; Princess Margaret)", "tamoxifen with or without whole-breast RT, age 50 or over: luminal A secondary analysis", [
    "Biomarker analysis of tumour specimens from the randomised trial (the book has the 2004 5-year NEJM report). Number of patients in the analysis not read.",
    "2015 -- Liu FF, Shi W, Done SJ, Miller N, Pintilie M, Voduc D, Nielsen TO, Nofech-Mozes S, Chang MC, Whelan TJ, Weir LM, Olivotto IA, McCready DR, Fyles AW. J Clin Oncol 2015 (volume and pages not read). " + doi("10.1200/JCO.2014.57.7999") + ".",
    "10-year local recurrence, all luminal A tumours: tamoxifen alone 8% vs tamoxifen plus RT 4.5%. Luminal A, age over 60: 4.3% vs 6% (no benefit from RT).",
    "Conclusion: patients over 60 with luminal A tumours did not appear to benefit from breast RT; this exploratory finding was then tested in the single-arm LUMINA study.",
], read=[("ScienceDaily press release", "https://www.sciencedaily.com/releases/2015/05/150511172530.htm")],
   tags=["Numbers from a news report of the paper"])

TOP1 = E("TOP-1 (BOOG 2016-01, Netherlands)", "omission of both RT and endocrine therapy after breast-conserving surgery, age 70 or over", [
    "Prospective multicentre single-arm observational study; 792 patients, January 2017 to September 2021. Age 70 or over, ER 50% or more and HER2-negative, T1 up to 1 cm grade 1-2 or up to 2 cm grade 1, negative margins and sentinel node; breast-conserving surgery without RT or endocrine therapy. Median age 73.6.",
    "2026 -- Bouwman L, Liefers GJ, et al. ESMO Congress 2026, abstract 545RO (Madrid). No journal paper. Median follow-up 5.1 years.",
    ("Outcomes:", [
        "5-year invasive local recurrence 14.8% (95% CI 12.3-17.4; competing-risk analysis); regional recurrence 1.8%; distant recurrence 0.9%; contralateral cancer 4.0%.",
        "5-year overall survival 89.6% (87.4-91.9); breast cancer-specific survival 99.7% (99.4-100); 81 deaths, 3 from breast cancer.",
        "Salvage of 123 local recurrences: 86 repeat breast-conserving surgery, 28 mastectomy, 8 no surgery.",
    ]),
    "Conclusion (investigators): RT remains the cornerstone, but omission may be an option for a subgroup of older patients through shared decision-making, since most recurrences were salvaged by repeat breast-conserving surgery and survival was excellent.",
], read=[("CancerNetwork", "https://www.cancernetwork.com/view/omitting-rt-after-lumpectomy-yields-14-8-5-year-local-recurrence-in-older-women")],
   tags=["Congress report only", "Not randomised"])

AWAITED = HTML("after:Prospective_RT_Omission", (
    "<p><b>Awaited (no results in December 2026):</b> <b>EXPERT</b> (ANZ 1601/BIG 16-02/TROG 16.04; whether a genomic tumour test identifies women who can safely avoid RT after breast-conserving surgery; target 1,170; in follow-up), "
    "<b>DEBRA</b> (NRG-BR007; stage I hormone receptor-positive HER2-negative cancer with Oncotype recurrence score 18 or less, endocrine therapy with or without RT; target 1,670; closed to accrual 8 April 2026), "
    "<b>NATURAL</b> (UK; no trial page found), <b>PRIMETIME</b> (UK cohort using the IHC4+C score, not randomised; 1,622 patients omitted RT; in follow-up) and the ipsilateral breast tumour recurrence endpoint of "
    "<b>EUROPA</b> (its quality-of-life results are in the box under Older Age below). "
    + ra(("EXPERT (TROG)", "https://trog.com.au/trials/trog-16-04-anz1601-big1602-expert/"), ("DEBRA (NRG Oncology)", "https://www.nrgoncology.org/?p=18955"),
         ("PRIMETIME (ICR)", "https://www.icr.ac.uk/primetime"))
    + "</p>"))

add(BCT, "BCT: TOP-1 (omission of RT and endocrine therapy, congress report), Canadian luminal A analysis, ABCSG 8A 10-year; EXPERT, DEBRA, NATURAL, PRIMETIME and EUROPA recurrence awaited",
    S("after:Prospective_RT_Omission", "Newer prospective study and background", [TOP1, CANADA_LUMA],
      intro="TOP-1, like IDEA and LUMINA above, is single-arm. The Canadian luminal A analysis is the randomised background to LUMINA."),
    AWAITED,
    S("after:Older_Age", "Newer long-term results: endocrine therapy with or without RT", [ABCSG10],
      intro="TOP-1 (age 70 or over, neither RT nor endocrine therapy, single-arm) is in the box under Prospective RT Omission above."),
    )

add(RAND, "",
    S("after:BCS_+_Tamoxifen_+/-_RT", "Newer reports of these trials", [ABCSG10, CANADA_LUMA]),
    )
