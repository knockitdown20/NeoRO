"""Neuroblastoma update (December 2026): randomised trials and meta-analyses of high-risk treatment, radiotherapy
evidence (dose, boost, volumes, metastatic sites, protons, 131I-MIBG), low- and intermediate-risk trials, stage 4S,
risk classification, screening and guidelines. Read 25 December 2026; quotes in /home/claude/work/notes/ne_neuroblastoma.md.
"""
from neoro_lib import E, S, G, HTML, a, wiki  # noqa: F401
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG  # noqa: F401

P = "Neuroblastoma"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"
PM = "https://www.pubmed.gov/"

# ============================================================== high-risk: myeloablative consolidation
CCG3891 = E("CCG-3891, long-term report (USA; Children's Cancer Group)", "autologous purged bone marrow transplantation with total body irradiation (TBI) vs three cycles of intensive chemotherapy; then 13-cis-retinoic acid vs no further treatment; high-risk neuroblastoma", [
    "Final report of the randomised trial listed on this page. Two sequential randomisations. Matthay KK, Reynolds CP, Seeger RC, et al. J Clin Oncol 2009;27(7):1007-1013 (a correction appeared in J Clin Oncol 2014;32(17):1862; its content was not read)."
    + sp(PL("Long-term results for children with high-risk neuroblastoma treated on a randomized trial of myeloablative therapy followed by 13-cis-retinoic acid: a children's oncology group study", "Matthay", 2009, pmid=19171716, doi="10.1200/JCO.2007.13.8925")),
    "Median follow-up of patients alive without an event: 7.7 years (range 130 days to 12.8 years).",
    ("Outcomes at 5 years (± SE):", [
        "Transplantation vs chemotherapy: EFS 30% ± 4% vs 19% ± 3% (p=0.0434); OS 39% ± 4% vs 30% ± 4% (log-rank p=0.3917; p&lt;0.0001 by a log-minus-log test at 5 years, used because the curves cross).",
        "13-cis-retinoic acid vs none, from the second randomisation: EFS 42% ± 5% vs 31% ± 5% (p=0.1219); OS 50% ± 5% vs 39% ± 5% (log-rank p=0.1946; log-minus-log p=0.0006).",
        "OS from the second randomisation by combination: transplantation and retinoic acid 59% ± 8%; transplantation alone 41% ± 7%; chemotherapy and retinoic acid 38% ± 7%; chemotherapy alone 36% ± 7%.",
    ]),
    "Conclusion: myeloablative therapy improved 5-year EFS, and the authors report better OS for each randomisation with the log-minus-log test, but not with the log-rank test.",
], read=[("PMC full text", PMC + "PMC2738615")])

ENSG1 = E("ENSG-1 (Europe)", "high-dose melphalan with autologous marrow rescue vs no further treatment after a good response to induction and surgery, stage III-IV", [
    "Randomised; 167 children entered 1982-1985, 65 responders randomised. Pritchard J, Cotterill SJ, Germond SM, et al. Pediatr Blood Cancer 2005;44(4):348-357."
    + sp(PL("High dose melphalan in the treatment of advanced neuroblastoma: results of a randomised trial (ENSG-1) by the European Neuroblastoma Study Group", "Pritchard", 2005, pmid=15546135, doi="10.1002/pbc.20219")),
    "Median follow-up from randomisation 14.3 years. 5-year EFS 38% (95% CI 21-54) with melphalan vs 27% (12-42), p=0.08.",
    "Stage IV and older than 1 year (48 randomised): 5-year EFS 33% vs 17%, p=0.01.",
    "Conclusion: high-dose melphalan prolonged EFS in stage IV disease over 1 year of age.",
], read=[("Newcastle University repository abstract", "https://apps-eprint4-l.ncl.ac.uk/70579")], tags=[ABS])

NB97 = E("GPOH NB97, high-risk part (Germany)", "melphalan, etoposide and carboplatin with autologous stem-cell rescue vs oral maintenance cyclophosphamide", [
    "Randomised phase III; 295 patients (149 vs 146), April 1997 to October 2002; primary endpoint EFS. Berthold F, Boos J, Burdach S, et al. Lancet Oncol 2005;6(9):649-658."
    + sp(PL("Myeloablative megatherapy with autologous stem-cell rescue versus oral maintenance chemotherapy as consolidation treatment in patients with high-risk neuroblastoma: a randomised controlled trial", "Berthold", 2005, doi="10.1016/S1470-2045(05)70291-6")),
    "Long-term report: Berthold F, Ernst A, Hero B, et al. Br J Cancer 2018 (published 11 July 2018)."
    + sp(PL("Long-term outcomes of the GPOH NB97 trial for children with high-risk neuroblastoma comparing high-dose chemotherapy with autologous stem cell transplantation and oral chemotherapy as consolidation", "Berthold", 2018, doi="10.1038/s41416-018-0169-8")),
    ("Outcomes, intention to treat (HR above 1 favours transplantation):", [
        "3 years: EFS 47% (95% CI 38-55) vs 31% (23-39), HR 1.404 (1.048-1.881), p=0.0221; OS 62% (54-70) vs 53% (45-62), HR 1.329 (0.958-1.843), p=0.0875.",
        "10 years (median follow-up of survivors 13.1 years): EFS 36% vs 27%, HR 1.39 (1.05-1.85), p=0.022; OS 41% vs 35%, HR 1.28 (0.95-1.73), p=0.075.",
    ]),
    "Radiotherapy: 36-40 Gy to the primary only when it still took up contrast or MIBG after induction (12 patients in each arm).",
    "Toxicity: 5 acute deaths related to megatherapy vs none in the maintenance arm. Late: focal nodular hyperplasia of the liver 6% vs 1% (p=0.019); hearing loss 25% vs 20%, renal impairment 8% vs 10%; 5 second malignancies in all (3 vs 2).",
    "Conclusion: high-dose chemotherapy improved long-term EFS; the OS difference was a trend.",
], read=[("Abstract (EM-Consulte)", "https://em-consulte.com/article/471113/myeloablative-megatherapy-with-autologous-stem-cel"), ("PMC full text (2018)", PMC + "PMC6068129")])

BUMEL = E("HR-NBL1/SIOPEN, high-dose randomisation (18 countries; NCT01704716)", "busulfan and melphalan (BuMel) vs carboplatin, etoposide and melphalan (CEM) with stem-cell rescue", [
    "Randomised open-label phase III, 128 institutions; 1347 enrolled 24 June 2002 to 8 October 2010, 676 eligible, 598 randomised (296 vs 302); age 1-20 years; primary endpoint EFS. Ladenstein R, Poetschger U, Pearson ADJ, et al. Lancet Oncol 2017;18(4):500-514."
    + sp(PL("Busulfan and melphalan versus carboplatin, etoposide, and melphalan as high-dose chemotherapy for high-risk neuroblastoma (HR-NBL1/SIOPEN): an international, randomised, multi-arm, open-label, phase 3 trial", "Ladenstein", 2017, pmid=28259608)),
    "Median follow-up 7.2 years (IQR 5.3-9.2). 3-year EFS 50% (95% CI 45-56) vs 38% (32-43), p=0.0005 (146 of 296 vs 188 of 302 events).",
    "Toxicity: severe life-threatening toxicity 13 (4%) vs 29 (10%); grade 3-4 infection 19% vs 27%, stomatitis 49% vs 59%; veno-occlusive disease (Bearman grade 1-3) 22% vs 9%. Deaths without relapse by 5 years 9 vs 11.",
    "Conclusion: the authors consider BuMel standard high-dose chemotherapy after induction of the type used.",
], read=[("Serval repository abstract", "https://serval.unil.ch/notice/serval:BIB_A517BD230989")], tags=[ABS])

A3973 = E("COG A3973 (North America)", "immunomagnetically purged vs unpurged peripheral stem cells for autologous transplantation", [
    "Randomised phase III; 495 enrolled 16 March 2001 to 24 February 2006, 486 randomised (243 vs 243); primary endpoint EFS. Kreissman SG, Seeger RC, Matthay KK, et al. Lancet Oncol 2013;14(10):999-1008."
    + sp(PL("Purged versus non-purged peripheral blood stem-cell transplantation for high-risk neuroblastoma (COG A3973): a randomised phase 3 trial", "Kreissman", 2013, pmid=23890779, doi="10.1016/S1470-2045(13)70309-7")),
    "Median follow-up of patients without an event 6.2 years (IQR 5.2-7.8). 5-year EFS 40% (95% CI 33-46) vs 36% (30-42), p=0.77; OS 50% (43-56) vs 51% (44-57), p=0.81.",
    "Conclusion: purging did not improve outcome. This trial (single transplant, 21.6 Gy, no boost) is the historical control for the radiotherapy question of ANBL0532 below.",
], read=[("PMC full text", PMC + "PMC3963485")])


# ============================================================== radiotherapy evidence from randomised trials
ANBL0532 = E("COG ANBL0532 (North America, Australia, New Zealand; NCT00567567)", "tandem vs single autologous transplantation", [
    "Randomised phase III; 652 enrolled, 355 randomised (176 tandem vs 179 single); primary endpoint EFS from randomisation. Park JR, Kreissman SG, London WB, et al. JAMA 2019;322(8):746-755."
    + sp(PL("Effect of Tandem Autologous Stem Cell Transplant vs Single Transplant on Event-Free Survival in Patients With High-Risk Neuroblastoma: A Randomized Clinical Trial", "Park", 2019, pmid=31454045)),
    "3-year EFS 61.6% (95% CI 54.3-68.9) with tandem vs 48.4% (41.0-55.7) with single transplantation, one-sided p=0.006. 3-year OS 74.1% vs 69.1%, p=0.25.",
    "Patients who went on to dinutuximab-based immunotherapy: 3-year EFS 73.3% vs 54.7% (p=0.004); OS 84.0% vs 73.5% (p=0.04).",
    "Conclusion: tandem transplantation improved EFS; the authors warn that the low randomisation rate may limit how far the result applies.",
], read=[("PMC full text", PMC + "PMC6714031")])

LIU = E("COG ANBL0532, radiotherapy analysis (Liu 2020)", "21.6 Gy to the preoperative volume plus a 14.4 Gy boost to gross residual tumour (total 36 Gy) vs 21.6 Gy without a boost in A3973", [
    "Not randomised: the boost group is compared with the earlier trial COG A3973. Liu KX, Naranjo A, Zhang FF, et al. J Clin Oncol 2020;38(24):2741-2752."
    + sp(PL("Prospective Evaluation of Radiation Dose Escalation in Patients With High-Risk Neuroblastoma and Gross Residual Disease After Surgery: A Report From the Children's Oncology Group ANBL0532 Study", "Liu", 2020, pmid=32530765, doi="10.1200/JCO.19.03316")),
    "All irradiated patients, 5-year cumulative incidence of local progression (± SE): 11.2% ± 1.8% in ANBL0532 (n=323) vs 7.1% ± 1.4% in A3973 (n=328), p=0.0590.",
    "Incomplete resection: 16.3% ± 4.3% with the boost (n=74) vs 10.6% ± 4.6% without (n=47), p=0.4126; 5-year EFS 50.9% vs 48.9%; OS 68.1% vs 56.9%.",
    "Conclusion: boosting gross residual tumour did not improve local control.",
], read=[("PubMed abstract", PM + "32530765/")], tags=["Prospective, historical control", ABS])

HAAS = E("CCG-3891, radiotherapy analysis (Haas-Kogan 2003)", "locoregional control by radiotherapy and by randomised arm", [
    "539 eligible patients. Primary-site RT 10 Gy for gross residual disease after surgery; the transplantation arm also had 10 Gy TBI (3.33 Gy x3). RT was not randomised. Haas-Kogan DA, Swift PS, Selch M, et al. Int J Radiat Oncol Biol Phys 2003;56(1):28-39."
    + sp(PL("Impact of radiotherapy for high-risk neuroblastoma: a Children's Cancer Group study", "Haas-Kogan", 2003, pmid=12694821, doi="10.1016/s0360-3016(02)04506-6")),
    "5-year locoregional recurrence 51% ± 5% with chemotherapy vs 33% ± 7% with transplantation and TBI (p=0.004).",
    "Among patients given 10 Gy to the primary, adding 10 Gy TBI and transplantation: 22% ± 12% vs 52% ± 8% (p=0.022).",
    "Conclusion: the authors suggest a dose-response relationship for local RT.",
], read=[("PubMed abstract", PM + "12694821/")], tags=["Secondary analysis", ABS])

# ============================================================== induction, immunotherapy, maintenance
ENSG5 = E("ENSG-5 / CCLG (Europe)", "rapid induction (COJEC, a cycle every 10 days) vs standard induction (OPEC/OJEC, every 21 days), stage 4 over 1 year of age", [
    "Randomised; 262 patients in 29 centres, 1990-1999 (132 standard vs 130 rapid). Pearson ADJ, Pinkerton CR, Lewis IJ, et al. Lancet Oncol 2008;9(3):247-256."
    + sp(PL("High-dose rapid and standard induction chemotherapy for patients aged over 1 year with stage 4 neuroblastoma: a randomised trial", "Pearson", 2008, doi="10.1016/S1470-2045(08)70069-X")),
    "First report: 3-year EFS 24.2% with standard vs 31.0% with rapid induction.",
    "Long-term report (Pediatr Blood Cancer 2019;66(4):e27565): 10-year EFS 18.2% (95% CI 12.2-25.2) vs 26.8% (19.5-34.7), HR 0.85, p=0.28; 10-year OS 19.7% (13.4-26.8) vs 28.3% (20.8-36.2), HR 0.83, p=0.19.",
], read=[("University of Birmingham record (long-term report, abstract)", "https://research.birmingham.ac.uk/en/publications/long-term-analysis-of-children-with-metastatic-neuroblastoma-trea/")], tags=[ABS])

R3 = E("HR-NBL1.5/SIOPEN, induction randomisation R3 (Europe; NCT01704716)", "rapid COJEC vs modified N7 (N5-MSKCC) induction", [
    "Randomised; 630 patients (313 vs 317). Garaventa A, Poetschger U, Valteau-Couanet D, et al. J Clin Oncol 2021;39(23):2552-2563."
    + sp(PL("Randomized Trial of Two Induction Therapy Regimens for High-Risk Neuroblastoma: HR-NBL1.5 International Society of Pediatric Oncology European Neuroblastoma Group Study", "Garaventa", 2021, pmid=34152804)),
    "Metastatic complete response 32% (86/272) vs 35% (99/281), p=0.368.",
    "3-year EFS 44% ± 3% vs 47% ± 3%, p=0.527; OS 60% vs 65%, p=0.379.",
    "Conclusion: no difference in response or survival; rapid COJEC was less toxic.",
], read=[("PubMed abstract", PM + "34152804/")], tags=[ABS])

YU = E("COG ANBL0032 (North America; NCT00026312)", "dinutuximab (ch14.18), GM-CSF, IL-2 and isotretinoin vs isotretinoin alone after transplantation", [
    "Randomised phase III; 226 patients. Yu AL, Gilman AL, Ozkaynak MF, et al. N Engl J Med 2010;363(14):1324-1334."
    + sp(PL("Anti-GD2 antibody with GM-CSF, interleukin-2, and isotretinoin for neuroblastoma", "Yu", 2010, pmid=20879881)),
    "2-year EFS 66% ± 5% vs 46% ± 5% (p=0.01); 2-year OS 86% ± 4% vs 75% ± 5% (p=0.02).",
    "Final report (Yu AL, Gilman AL, Ozkaynak MF, et al. Clin Cancer Res 2021;27(8):2179-2189)" + sp(PL("Long-Term Follow-up of a Phase III Study of ch14.18 (Dinutuximab) + Cytokine Immunotherapy in Children with High-Risk Neuroblastoma: COG Study ANBL0032", "Yu", 2021, pmid=33504555)) + ": 5-year EFS 56.6% vs 46.1% (p=0.042); 5-year OS 73.2% vs 56.6% (p=0.045).",
], read=[("PubMed abstract (2010)", PM + "20879881/"), ("PubMed abstract (2021)", PM + "33504555/")], tags=[ABS])

IL2 = E("HR-NBL1/SIOPEN, immunotherapy randomisation R2 (Europe; NCT01704716)", "dinutuximab beta and isotretinoin with vs without subcutaneous IL-2", [
    "Randomised phase III; 406 patients (200 dinutuximab beta alone vs 206 with IL-2). Ladenstein R, Poetschger U, Valteau-Couanet D, et al. Lancet Oncol 2018;19(12):1617-1629."
    + sp(PL("Interleukin 2 with anti-GD2 antibody ch14.18/CHO (dinutuximab beta) in patients with high-risk neuroblastoma (HR-NBL1/SIOPEN): a multicentre, randomised, phase 3 trial", "Ladenstein", 2018, pmid=30442501)),
    "Median follow-up 4.7 years. 3-year EFS 56% (95% CI 49-63) without vs 60% (53-66) with IL-2, p=0.76.",
    "Conclusion: IL-2 added toxicity without improving EFS.",
], read=[("PubMed abstract", PM + "30442501/")], tags=[ABS])

NB2004 = E("GPOH NB2004-HR (Germany; NCT03042429)", "standard induction with vs without two extra cycles of topotecan, cyclophosphamide and etoposide", [
    "Randomised open-label phase III; 536 enrolled, 422 randomised (211 vs 211). Berthold F, Faldum A, Ernst A, et al. Ann Oncol 2020;31(3):422-429."
    + sp(PL("Extended induction chemotherapy does not improve the outcome for high-risk neuroblastoma patients: results of the randomized open-label GPOH trial NB2004-HR", "Berthold", 2020, doi="10.1016/j.annonc.2019.11.011")),
    "Median follow-up 3.32 years. 3-year EFS 34% (95% CI 28-40) with the extra cycles vs 32% (26-38), p=0.258; OS 54% (46-62) vs 48% (40-56), p=0.558.",
    "Conclusion: extending induction did not improve outcome; more non-fatal toxicities per patient with the extra cycles.",
], read=[("LMU Munich repository abstract", "https://epub.ub.uni-muenchen.de/85498")], tags=[ABS])

KOHLER = E("European Neuroblastoma Study Group isotretinoin trial (Kohler 2000)", "low-dose continuous 13-cis-retinoic acid vs placebo", [
    "Randomised, placebo-controlled; 175 children with stage 3-4 disease in good response; 0.75 mg/kg/day for up to 4 years. Kohler JA, Imeson J, Ellershaw C, Lie SO. Br J Cancer 2000;83(9):1124-1127."
    + sp(PL("A randomized trial of 13-Cis retinoic acid in children with advanced neuroblastoma after high-dose therapy", "Kohler", 2000, pmid=11027423)),
    "No EFS advantage at this dose and schedule, which was much lower than the pulsed dose used in CCG-3891.",
], read=[("PubMed abstract", PM + "11027423/")], tags=[ABS])

# ============================================================== Cochrane reviews
YALCIN = E("Cochrane review, high-dose chemotherapy (Yalcin 2015)", "myeloablative therapy with stem-cell rescue vs conventional chemotherapy or no further treatment", [
    "3 randomised trials, 739 children. Yalcin B, Kremer LCM, van Dalen EC. Cochrane Database Syst Rev 2015;(10):CD006301."
    + sp(PL("High-dose chemotherapy and autologous haematopoietic stem cell rescue for children with high-risk neuroblastoma", "Yalcin", 2015, pmid=26436598)),
    "EFS HR 0.78 (95% CI 0.67-0.90); with longer follow-up HR 0.79 (0.70-0.90).",
    "OS HR 0.74 (0.57-0.98; 2 trials, 360 children); with longer follow-up HR 0.86 (0.73-1.01), no longer significant.",
    "Second malignancy RR 1.48 (0.24-9.01).",
], read=[("PMC full text", PMC + "PMC8783746")], tags=[META])


GD2COCH = E("Cochrane review, anti-GD2 antibody (Peinemann 2019)", "dinutuximab-containing immunotherapy after transplantation vs standard treatment", [
    "1 randomised trial (ANBL0032), 226 patients. Peinemann F, van Dalen EC, Enk H, Tytgat GAM. Cochrane Database Syst Rev 2019;(4):CD012442."
    + sp(PL("Anti-GD2 antibody-containing immunotherapy postconsolidation therapy for people with high-risk neuroblastoma treated with autologous haematopoietic stem cell transplantation", "Peinemann", 2019, pmid=31016728)),
    "OS HR 0.50 (95% CI 0.31-0.80); EFS HR 0.61 (0.41-0.92).",
], read=[("PubMed abstract", PM + "31016728/")], tags=[META, ABS])

RACOCH = E("Cochrane review, retinoic acid (Peinemann 2017)", "retinoic acid after high-dose chemotherapy and stem-cell rescue vs no further treatment", [
    "1 randomised trial (CCG-3891), 98 patients of the transplantation arm. Peinemann F, van Dalen EC, Enk H, Berthold F. Cochrane Database Syst Rev 2017;(8):CD010685."
    + sp(PL("Retinoic acid postconsolidation therapy for high-risk neuroblastoma patients treated with autologous haematopoietic stem cell transplantation", "Peinemann", 2017, doi="10.1002/14651858.CD010685.pub3")),
    "OS HR 0.87 (95% CI 0.46-1.63); EFS HR 0.86 (0.50-1.49). No clear evidence of a difference.",
], read=[("Cochrane abstract", "https://doi.org/10.1002/14651858.CD010685.pub3")], tags=[META, ABS])

COJCOCH = E("Cochrane review, rapid COJEC (2015)", "rapid COJEC vs standard induction", [
    "1 randomised trial (ENSG-5), 262 patients." + sp(PL("Rapid COJEC versus standard induction therapies for high-risk neuroblastoma", "Peinemann", 2015, doi="10.1002/14651858.CD010774.pub2")),
    "OS HR 0.83 (95% CI 0.63-1.10); EFS HR 0.86 (0.65-1.13).",
], read=[("Cochrane abstract", "https://doi.org/10.1002/14651858.CD010774.pub2")], tags=[META, ABS])

MIBGCOCH = E("Cochrane review, 131I-MIBG in newly diagnosed high-risk disease (Kraal 2017)", "131I-MIBG therapy as part of first-line treatment", [
    "No randomised trial found. Two cohort studies, 60 children. Kraal KC, van Dalen EC, Tytgat GA, Van Eck-Smit BL. Cochrane Database Syst Rev 2017;(4):CD010349."
    + sp(PL("Iodine-131-meta-iodobenzylguanidine therapy for patients with newly diagnosed high-risk neuroblastoma", "Kraal", 2017, pmid=28429876)),
    "Objective response 73% and 56% in the two studies. No conclusion on benefit was possible.",
], read=[("PubMed abstract", PM + "28429876/")], tags=[META, ABS])

# ============================================================== relapse, maintenance
ANBL1221 = E("COG ANBL1221 (Mody 2017; NCT01767194)", "irinotecan and temozolomide with temsirolimus or with dinutuximab and GM-CSF, first relapse or refractory disease", [
    "Randomised selection phase II; 35 eligible patients. Mody R, Naranjo A, Van Ryn C, et al. Lancet Oncol 2017;18(7):946-957."
    + sp(PL("Irinotecan-temozolomide with temsirolimus or dinutuximab in children with refractory or relapsed neuroblastoma (COG ANBL1221): an open-label, randomised, phase 2 trial", "Mody", 2017, pmid=28549783)),
    "Objective response in 1 of 18 (6%) with temsirolimus vs 9 of 17 (53%; 95% CI 29.2-76.7) with dinutuximab.",
], read=[("PubMed abstract", PM + "28549783/")], tags=[RP2, ABS])

BEACON = E("BEACON-Neuroblastoma (Europe; ITCC/SIOPEN)", "bevacizumab added to temozolomide-based chemotherapy, and dinutuximab beta added to chemotherapy, relapsed or refractory disease", [
    ("Bevacizumab question: 160 patients. Moreno L, Weston R, Owens C, et al. J Clin Oncol 2024;42(10):1135-1145."
     + sp(PL("Bevacizumab, Irinotecan, or Topotecan Added to Temozolomide for Children With Relapsed and Refractory Neuroblastoma: Results of the ITCC-SIOPEN BEACON-Neuroblastoma Trial", "Moreno", 2024, doi="10.1200/JCO.23.00458")), [
        "Objective response 26% (95% CI 17-37) with vs 18% (10-28) without bevacizumab, risk ratio 1.52 (0.83-2.77), p=0.17.",
        "PFS HR 0.89 (0.63-1.27); OS HR 1.01 (0.70-1.45).",
    ]),
    ("Dinutuximab beta question: 65 patients (43 with vs 22 without). Gray JC, Weston R, Owens C, et al. J Clin Oncol 2026;44(3):176-187."
     + sp(PL("Dinutuximab Beta Added to Temozolomide-Based Chemotherapy for Children With Relapsed and Refractory Neuroblastoma: Results of the ITCC-SIOPEN BEACON Immuno Phase II Trial", "Gray", 2026, pmid=41385757, doi="10.1200/JCO-25-01868")), [
        "Objective response 30.2% vs 18.2%; adjusted risk ratio 1.42 (80% CI 0.74-2.72), one-sided p=0.23, which did not meet the trial's predefined threshold.",
        "Median PFS 11.1 months (95% CI 4.3-15.5) vs 3.8 (1.9-7.9), adjusted HR 0.80 (0.44-1.46), p=0.48. Median OS 25.7 vs 17.1 months, HR 1.01 (0.53-1.96), with 13 of 22 control patients crossing over.",
    ]),
], read=[("PMC full text (dinutuximab beta question; the bevacizumab question from the abstract)", PMC + "PMC12794700/")], tags=[RP2])

RIST = E("RIST-rNB-2011 (Germany, Austria; NCT01467986)", "irinotecan and temozolomide with vs without dasatinib and rapamycin, relapsed or refractory disease", [
    "Randomised phase II; 129 patients, 124 evaluable (61 vs 63). Corbacioglu S, Lode H, Ellinger S, et al. Lancet Oncol 2024;25(7):922-932."
    + sp(PL("Irinotecan and temozolomide in combination with dasatinib and rapamycin versus irinotecan and temozolomide for patients with relapsed or refractory neuroblastoma (RIST-rNB-2011): a multicentre, open-label, randomised, controlled, phase 2 trial", "Corbacioglu", 2024, doi="10.1016/S1470-2045(24)00202-X")),
    "Median PFS 11 months (95% CI 7-17) vs 5 (2-8), HR 0.62, one-sided p=0.019. OS 20 vs 16 months, HR 0.68 (0.45-1.04), p=0.073.",
    "MYCN-amplified tumours (n=48): PFS 6 vs 2 months, HR 0.45 (0.24-0.84); without amplification HR 0.84 (0.51-1.38).",
], read=[("ASCO Post", "https://ascopost.com/news/july-2024/relapsed-or-refractory-neuroblastoma-addition-of-dasatinibrapamycin-to-irinotecantemozolomide/")], tags=[RP2, ABS])

DFMO = E("Eflornithine (DFMO) maintenance (Oesterheld 2024)", "eflornithine after immunotherapy in Study 3b vs an external control from ANBL0032", [
    "Not randomised: 92 treated patients vs 852 controls. Oesterheld J, Ferguson W, Kraveka JM, et al. J Clin Oncol 2024;42(1):90-102."
    + sp(PL("Eflornithine as Postimmunotherapy Maintenance in High-Risk Neuroblastoma: Externally Controlled, Propensity Score-Matched Survival Outcome Comparisons", "Oesterheld", 2024, pmid=37883734)),
    "EFS HR 0.50 (95% CI 0.29-0.84); OS HR 0.38 (0.19-0.76). Matched (90 vs 270): EFS HR 0.48 (0.27-0.85); OS HR 0.32 (0.15-0.70); 4-year EFS 84% vs 73%.",
], read=[("PubMed abstract", PM + "37883734/")], tags=["External control", ABS])

# ============================================================== radiotherapy series
JACKSON = E("Memorial Sloan Kettering, reduced dose after gross total resection (Jackson 2025)", "15 Gy or 18 Gy to the primary site instead of 21 Gy", [
    "Prospective single-centre trial, 2014-2023; 78 patients with no tumour visible after surgery: 15 Gy in 53, 18 Gy in 25, given as 1.5 Gy twice daily. Jackson CB, Casey DL, Kushner BH, et al. Int J Radiat Oncol Biol Phys 2025;124(4):920-927."
    + sp(PL("Local Control With Reduced-Dose Radiation Therapy for High-Risk Neuroblastoma: Results From a Prospective Clinical Trial", "Jackson", 2025, pmid=41120026, doi="10.1016/j.ijrobp.2025.09.068")),
    "Median follow-up from RT 35 months. Three local failures, all after 15 Gy: cumulative incidence 2.6% (95% CI 0.5-8.1) at 12 months and 3.9% (1.0-10) at 24 months.",
    "EFS and OS did not differ between the doses (p=0.45 and p=0.95). Acute toxicity in 41%, grade 1-2; 64% after 18 Gy vs 30% after 15 Gy.",
    "Conclusion: about 96% local control with 15-18 Gy after gross total resection. Not randomised.",
], read=[("PMC full text", PMC + "PMC13527743/")], tags=["Prospective, not randomised"])

CASEYG = E("Memorial Sloan Kettering, gross residual disease (Casey 2018)", "primary-site dose after subtotal resection", [
    "19 of 331 irradiated patients (5.7%) had a subtotal resection; median dose 25 Gy (range 21-36). Pediatr Blood Cancer 2018;65(7)."
    + sp(PL("Dose-escalation is needed for gross disease in high-risk neuroblastoma", "Casey", 2018, pmid=29469198, doi="10.1002/pbc.27009")),
    "Median follow-up of survivors 6.0 years. 5-year local failure 17.2% overall; 30% with less than 30 Gy vs 0% with 30-36 Gy (p=0.12). 5-year EFS 44.9%, OS 68.7%.",
    "Small numbers; the prospective COG comparison (Liu 2020) did not confirm a benefit from 36 Gy.",
], read=[("Weill Cornell record (abstract)", "https://vivo.weill.cornell.edu/display/pubid29469198")], tags=[RETRO, ABS])

HILL = E("Proton therapy, high-risk disease (Hill-Kayser 2019)", "proton therapy to the primary site and persistent metastases", [
    "45 patients, September 2010 to September 2015; 21.6 Gy(RBE), 36 Gy(RBE) to gross residual disease. Int J Radiat Oncol Biol Phys 2019;104(2):401-408."
    + sp(PL("Proton Therapy for High-Risk Neuroblastoma", "Hill-Kayser", 2019, pmid=30738983, doi="10.1016/j.ijrobp.2019.01.095")),
    "Median follow-up 48.7 months from diagnosis. Freedom from primary-site recurrence 97% at 3, 4 and 5 years; OS 89%, 80% and 80%; DFS 77%, 70% and 70%.",
    "Acute toxicity mostly grade 1; no long-term renal or hepatic toxicity seen.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/30738983/")], tags=[RETRO, ABS])

NITTA = E("Protons vs photons (Nitta 2026)", "pooled series of proton and photon radiotherapy", [
    "18 studies: 6 proton (158 patients), 12 photon (3265 patients). No study compared the two directly. Nitta H, Mizumoto M, Maruo K, et al. Cancer Med 2026."
    + sp(PL("Proton Beam Therapy Versus Photon Radiotherapy for Pediatric Neuroblastoma: A Systematic Review and Meta-Analysis (TRP-2025 Neuroblastoma)", "Nitta", 2026, doi="10.1002/cam4.71701")),
    "3-year OS 86.3% (95% CI 72.4-93.5) with protons vs 76.0% (71.0-80.3) with photons, p=0.121; 3-year PFS 75.8% (49.3-89.7) vs 57.1% (51.3-62.5), p=0.093.",
    "2-year OS 92.0% vs 81.3% (p=0.010) and 2-year PFS 86.1% vs 64.5% (p=0.001). The authors point to confounding by treatment era. Local control could not be pooled for photons.",
    "Conclusion: survival with protons at least comparable to photons.",
], read=[("PMC full text", PMC + "PMC12971390/")], tags=[META])

KESH = E("SIOPEN Radiotherapy Committee, metastatic sites (Keshwani 2023)", "irradiation vs no irradiation of skeletal metastases after induction", [
    "Systematic review of 11 retrospective studies (11-159 patients each); no high-level evidence and no pooled estimate. Keshwani K, Boterberg T, Dieckmann K, et al. J Cancer Metastasis Treat 2023;9:1."
    + sp(PL("Radical skeletal metastatic site irradiation in high-risk neuroblastoma: systematic review and proposal for a randomised trial: a report from the SIOPEN Radiotherapy Committee", "Keshwani", 2023, doi="10.20517/2394-4722.2022.32")),
    ("Local control of irradiated sites in the main studies:", [
        "Casey (159 patients): 92% at sites that had cleared after induction vs 67% at persistent sites.",
        "Kushner (73): 3-year control 79% in good remission vs 52% in refractory disease.",
        "Kandula (37): 77% at irradiated sites, no difference in survival.",
        "Polishchuk (43): relapse in 15.8% of irradiated vs 25.3% of non-irradiated sites; Li (74): 58% vs 75% of patients; neither significant.",
    ]),
    "Conclusion: a randomised trial of RT to one to three residual MIBG-positive sites in good responders is proposed, with OS as the primary endpoint.",
], read=[("full text (OAE Publishing)", "https://www.oaepublish.com/articles/2394-4722.2022.32")], tags=["Systematic review"])

LUCAS = E("Metastatic-site failure (Lucas 2022)", "failure of metastatic sites with vs without focal RT", [
    "Clin Transl Radiat Oncol 2022;34:42-50."
    + sp(PL("Risk factors associated with metastatic site failure in patients with high-risk neuroblastoma", "Lucas", 2022, pmid=35345864, doi="10.1016/j.ctro.2022.02.009")),
    "Metastatic-site failure in 42 patients (55%). Original sites failed in 146 of 383 (38%) without RT and 18 of 30 (60%) with RT (p=0.018); persistent sites were the ones selected for RT.",
    "Conclusion: MIBG uptake that persists after induction and transplantation raises the risk of failure at that site.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/35345864/")], tags=[RETRO, ABS])

LIVER4S = E("Liver irradiation in stage 4S (Wawrzuta 2024)", "low-dose RT for life-threatening hepatomegaly", [
    "30-year single-centre series (16 treated children, as given in a 2026 review) with a systematic review. Clin Transl Radiat Oncol 2024;47:100791."
    + sp(PL("Revisiting the role of radiotherapy in the treatment of neuroblastoma 4S: 30 years of institutional experience and systematic review", "Wawrzuta", 2024, pmid=38745962, doi="10.1016/j.ctro.2024.100791")),
    "Median dose 4.5 Gy in 3 fractions; 81% responded. Systematic review: survival 80% at 1 year and 75% at 5 years.",
    "No serious toxicity at 4.5-6 Gy; one radiation-induced second malignancy reported.",
], read=[("PubMed abstract", PM + "38745962/"), ("2026 review (PMC)", PMC + "PMC13739846/")], tags=[RETRO, ABS])

# ============================================================== added in the third session
CASEY21 = E("Memorial Sloan Kettering, 21 Gy without gross residual disease (Casey 2016)", "21 Gy to the primary site after gross total resection", [
    "246 patients, 2000-2014; 21 Gy in 1.5 Gy fractions twice daily; IMRT in 35%, opposed AP/PA fields in the rest. CTV = tumour volume after induction and before surgery plus involved nodes; PTV 5 mm." + sp(PL("Local control with 21-Gy radiation therapy for high-risk neuroblastoma", "Casey", 2016, pmid=27473818)),
    "Median follow-up of survivors 6.4 years. 5-year local failure 9.8% (95% CI 6.5-14.5); isolated local recurrence 3.0% (1.4-6.1).",
    "5-year PFS 40.0% (33.4-46.6), OS 64.6% (58.2-71.0).",
    "Local failure 22.4% when more than one operation was needed for gross total resection vs 8.3% (p=0.01).",
], read=[("PMC full text", PMC + "PMC5476959")], tags=[RETRO])

SAMIM = E("Image-guided RT with reduced margins and a boost (Princess Maxima Center and UMC Utrecht, 2025)", "21.6 Gy, plus 14.4 Gy to residual lesions of 1 cm3 or more", [
    "77 patients, 2015-2022, 34 with residual lesions; 1.8 Gy fractions; CTV 0.5 cm, ITV from 4D-CT, PTV 0.3-0.5 cm. Radiother Oncol 2025;202:110604." + sp(PL("Locoregional control in high-risk neuroblastoma using highly-conformal image-guided radiotherapy, with reduced margins and a boost dose for residual lesions", "Samim", 2025, pmid=39481605)),
    "5-year locoregional failure 7.8% (95% CI 1.8-13.8): 6.4% with residual lesions under 1 cm3 vs 14.3% with 1 cm3 or more (p=0.27).",
    "All 6 locoregional failures (2 isolated) came within 1.5 years of RT.",
], read=[("Princess Maxima Center repository abstract", "https://pure.prinsesmaximacentrum.nl/en/publications/locoregional-control-in-high-risk-neuroblastoma-using-highly-conf/")], tags=[RETRO, ABS])

CASEYM = E("Memorial Sloan Kettering, metastatic sites (Casey 2018)", "consolidative RT to metastatic sites", [
    "159 patients, 244 irradiated metastases, over 85% to 21 Gy (range 10.5-36). Int J Radiat Oncol Biol Phys 2018;100(5)." + sp(PL("Radiation Therapy to Sites of Metastatic Disease as Part of Consolidation in High-Risk Neuroblastoma: Can Long-term Control Be Achieved?", "Casey", 2018, pmid=29439882, doi="10.1016/j.ijrobp.2018.01.008")),
    "5-year local control of treated sites 81%: 92% at sites that had cleared after induction vs 67% at persistent sites (p&lt;0.0001; HR for persistence 3.7).",
    "OS 71% with vs 50% without control of the irradiated sites (p&lt;0.0001). No non-irradiated comparison.",
], read=[("Weill Cornell record (abstract)", "https://vivo.weill.cornell.edu/display/pubid29439882")], tags=[RETRO, ABS])

HOLMES = E("HR-NBL1/SIOPEN, extent of surgery (Holmes 2020)", "complete vs incomplete macroscopic excision of the primary, stage 4", [
    "1531 patients of the trial; excision was not randomised. J Clin Oncol 2020." + sp(PL("Influence of Surgical Excision on the Survival of Patients With Stage 4 High-Risk Neuroblastoma: A Report From the HR-NBL1/SIOPEN Study", "Holmes", 2020, doi="10.1200/JCO.19.03117")),
    "5-year EFS 40% vs 33% (p&lt;0.001); OS 45% vs 37% (p=0.004); local progression 17% vs 30% (p&lt;0.001).",
    "Incomplete vs complete: EFS HR 1.3, before (p=0.030) and after (p=0.038) immunotherapy was introduced. With immunotherapy: 5-year EFS 47% vs 39%, local progression 14% vs 27%.",
    "Severe operative complications 9.7%, nephrectomy 8.8%, surgical mortality 0.46%.",
], read=[("PubMed abstract", PM + "32639845/"), ("ASCO Post", "https://ascopost.com/articles/2020/07-july/effect-of-complete-vs-incomplete-macroscopic-excision-on-survival-in-stage-iv-high-risk-neuroblastoma/")], tags=["Secondary analysis", ABS])

QI = E("Extent of surgery, meta-analysis (Qi 2021)", "gross total or complete resection vs subtotal resection or biopsy, high-risk disease", [
    "14 studies, 1915 patients. Qi Y, Zhan J. Front Pediatr 2021;9:706800." + sp(PL("Roles of Surgery in the Treatment of Patients With High-Risk Neuroblastoma in the Children Oncology Group Study: A Systematic Review and Meta-Analysis", "Qi", 2021, pmid=34722415, doi="10.3389/fped.2021.706800")),
    "5-year OS HR 0.56 (95% CI 0.43-0.72; I2 0%); 5-year EFS HR 0.80 (0.71-0.90; I2 31%). Local progression was not pooled.",
], read=[("PMC full text", PMC + "PMC8548868")], tags=[META])

TWIST = E("COG ANBL0531 (intermediate risk)", "2, 4 or 8 cycles of chemotherapy by biology and response, with surgery as indicated", [
    "Not randomised; 464 enrolled October 2007 to June 2011, 404 evaluable. Twist CJ, Schmidt ML, Naranjo A, et al. J Clin Oncol 2019;37(34):3243-3255." + sp(PL("Maintaining Outstanding Outcomes Using Response- and Biology-Based Therapy for Intermediate-Risk Neuroblastoma: A Report From the Children's Oncology Group Study ANBL0531", "Twist", 2019, pmid=31386611, doi="10.1200/JCO.19.00919")),
    ("3-year EFS and OS:", [
        "All: 83.2% (95% CI 79.4-87.0) and 94.9% (92.7-97.2).",
        "Group 2 (2 cycles, n=175): 87.2% (82.0-92.4) and 99.4% (98.3-100).",
        "Group 3 (4 cycles, n=141): 86.5% (80.8-92.2) and 94.3% (90.4-98.2).",
        "Group 4 (8 cycles, n=88): 69.5% (59.6-79.5) and 87.1% (79.8-94.4).",
    ]),
    "21 deaths, 5 of them from hepatomegaly complications in infants under 90 days.",
    "Conclusion: excellent survival with less treatment for subsets of patients.",
], read=[("PMC full text", PMC + "PMC6881103")], tags=["Prospective, not randomised"])

NUCHT = E("COG expectant observation study (2012)", "observation instead of immediate surgery, infants under 6 months with a small adrenal mass", [
    "Prospective; 87 eligible patients, 83 observed and 4 operated on at once. Ann Surg 2012;256(4):573-580." + sp(PL("A prospective study of expectant observation as primary therapy for neuroblastoma in young infants: a Children's Oncology Group study", "Nuchtern", 2012, pmid=22964741, doi="10.1097/SLA.0b013e31826cbbbd")),
    "3-year EFS for a neuroblastoma event 97.7% ± 2.2%; OS 100%. 16 of the observed patients later had surgery.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/22964741/")], tags=["Prospective, not randomised", ABS])

LNESG1 = E("LNESG1 (SIOP Europe)", "surgery alone for resectable stage 1 and 2 disease", [
    "Prospective; 427 eligible patients, January 1995 to October 1999, 411 without MYCN amplification. De Bernardi B, Mosseri V, Rubie H, et al. Br J Cancer 2008." + sp(PL("Treatment of localised resectable neuroblastoma. Results of the LNESG1 study by the SIOP Europe Neuroblastoma Group", "De Bernardi", 2008, doi="10.1038/sj.bjc.6604640")),
    "Stage 1 without amplification (n=288): 5-year relapse-free survival 94.3% (95% CI 91.6-97), OS 98.9% (97.7-100).",
    "Stage 2 without amplification (n=123): 82.8% (76.2-89.5) and 93.2% (88.7-97.8). More relapses with unfavourable histology and raised LDH.",
    "Conclusion: surgery alone gave excellent OS without MYCN amplification; amplified tumours carried a greater risk of relapse.",
], read=[("PMC full text", PMC + "PMC2567095")], tags=["Prospective, not randomised"])

IRWIN = E("COG revised risk classification, version 2 (Irwin 2021)", "classification based on the INRG stage, replacing the INSS-based version 1", [
    "4832 patients of ANBL00B1, 2007-2017. Irwin MS, Naranjo A, Zhang FF, et al. J Clin Oncol 2021;39(29):3229-3241." + sp(PL("Revised Neuroblastoma Risk Classification System: A Report From the Children's Oncology Group", "Irwin", 2021, pmid=34319759, doi="10.1200/JCO.21.00278")),
    "5-year EFS and OS (± SE): low risk 90.7% ± 1.1% and 97.9% ± 0.5%; intermediate 85.1% ± 1.4% and 95.8% ± 0.8%; high 51.2% ± 1.4% and 62.5% ± 1.3%.",
    ("Main rules:", [
        "L1: low risk, except incompletely resected MYCN-amplified tumours (high).",
        "L2: high risk if MYCN amplified, or from 18 months of age with unfavourable histology.",
        "M: high risk if MYCN amplified or from 18 months of age; at 12-18 months without amplification, high risk with any unfavourable feature (histology, diploidy or a segmental chromosome aberration); under 12 months without amplification, intermediate.",
        "Segmental aberrations looked for: loss of 1p, 11q, 3p or 4p; gain of 1q, 2p or 17q.",
        "Non-metastatic ganglioneuroma and intermixed ganglioneuroblastoma: low risk whatever the biomarkers.",
    ]),
    "85 of 2466 patients not at high risk under version 1 (3.4%) moved to high risk. 81% of INSS stage 1-2 tumours were L1 and 70% of stage 3 were L2.",
], read=[("PMC full text", PMC + "PMC8500606")])

INRG26 = E("INRG consortium report (Cohn 2026)", "state of the shared database behind the INRG classification", [
    "Data on more than 25 000 patients are now available, from 8800 at the start; no new risk classification is given in the abstract. Cohn SL, London WB, Schleiermacher G, et al. J Natl Cancer Inst 2026;118(4):579-588." + sp(PL("International neuroblastoma risk group consortium: a model of networking for rare cancers", "Cohn", 2026)),
], read=[("White Rose repository abstract", "https://eprints.whiterose.ac.uk/id/eprint/247236/")], tags=[ABS])

REVIEW = a(PMC + "PMC12413235", "protocol comparison by Sztuder et al., Rep Pract Oncol Radiother 2025;30(3):424-438")
SIOPE = G("after:Radiation_technique", "SIOPE / SIOPEN 2020: high-risk neuroblastoma, standard clinical practice recommendations", [
    ("Primary site, dose:", "21.6 Gy in 12 fractions of 1.8 Gy over not more than 17 days, for all patients, after high-dose chemotherapy and stem-cell rescue." + refs(GR("Haas-Kogan 2003", "Impact of radiotherapy for high-risk neuroblastoma: a Children's Cancer Group study", "Haas-Kogan", 2003, pmid=12694821), GR("Casey 2016", "Local control with 21-Gy radiation therapy for high-risk neuroblastoma", "Casey", 2016, pmid=27473818)), ""),
    ("Timing:", "more than 60 days after busulfan-melphalan and stem-cell rescue, ideally no more than 90 days, and before maintenance.", ""),
    ("Volumes:", "GTV from pre-operative imaging (tumour after chemotherapy plus nodes that stay enlarged), trimmed where normal organs have moved back; CTV normally 0.5 cm plus microscopic disease in the surgical and pathology reports; PTV 0.5-1.0 cm.", ""),
    ("Boost:", "only within the HR-NBL2 randomisation, for macroscopic residual disease.", ""),
    ("Metastatic sites:", "not irradiated systematically; RT to persistent metastatic sites is not recommended.", ""),
    ("Technique:", "3D-conformal photons, IMRT, arc therapy, electrons or protons, whichever gives the better dose distribution; 4D-CT allowed, not required.", ""),
    ("Organs at risk:", "whole liver up to 19 Gy (21.6 Gy to 50% accepted); kidney 15 Gy, one kidney to 21.6 Gy if the other works well; lungs V12 up to 50% and V15 up to 25%; cord 21.6 Gy to any length and not above 30 Gy (busulfan); whole vertebrae to about 21.6 Gy for symmetry.", ""),
    ("Other treatment:", "rapid COJEC (plus two TVD cycles if the metastatic response is incomplete), surgery after induction, busulfan-melphalan, then isotretinoin with dinutuximab beta.", ""),
], "Pasqualini C, Valteau-Couanet D, Ladenstein R. Version 1.0, 3 February 2020. Read at " + a("https://siope.eu/media/documents/escp-high-risk-neuroblastoma-standard-clinical-practice-recommendations.pdf", "SIOPE") + ". No grades are given in the parts read. The supporting papers were chosen for this page, not taken from the document.")

COGRT = G("after:Radiation_technique", "COG radiotherapy rules (ANBL1531 protocol, from a 2025 review) and NCCN 2024", [
    ("COG, primary site:", "21.6 Gy in 12 fractions, no routine boost; CTV = GTV + 1 cm; PTV 0.3-0.8 cm; start no sooner than 42 and no later than 80 days after transplantation." + refs(GR("Liu 2020", "Prospective Evaluation of Radiation Dose Escalation in Patients With High-Risk Neuroblastoma and Gross Residual Disease After Surgery: A Report From the Children's Oncology Group ANBL0532 Study", "Liu", 2020, pmid=32530765)), ""),
    ("COG, metastatic sites:", "RT to lesions that persist after induction (residual mass over 1 cm3 or MIBG/FDG activity), CTV = GTV + 1 cm. This differs from SIOPEN practice." + refs(GR("Casey 2018", "Radiation Therapy to Sites of Metastatic Disease as Part of Consolidation in High-Risk Neuroblastoma: Can Long-term Control Be Achieved?", "Casey", 2018, pmid=29439882)), ""),
    ("COG, organs at risk:", "contralateral kidney V18 under 25%; lungs V20 under 30%.", ""),
    ("COG, hepatomegaly:", "4.5 Gy in 3 fractions.", ""),
    ("SIOPEN LINES, intermediate risk:", "21 Gy in 14 fractions; CTV = GTV + 1 cm; PTV at least 0.5 cm; start 21-42 days after the previous treatment.", ""),
    ("NCCN (version 2.2024):", "the guideline text was not read. A guideline author's 2024 summary says that high-dose chemotherapy with stem-cell rescue remains standard, that RT to the primary tumour bed is very important, and that North American standard care adds RT to persistent metastatic sites, while much of Europe treats only the primary.", ""),
], "COG and LINES figures read in the " + REVIEW + ", not in the protocols. NCCN: Bagatell R. J Natl Compr Canc Netw 2024;22(Suppl), " + a("https://jnccn.org/view/journals/jnccn/22/Supplement/article-e245018.xml?print=", "Updates in the Management of Neuroblastoma") + "; the guideline itself is " + a("https://doi.org/10.6004/jnccn.2024.0040", "doi:10.6004/jnccn.2024.0040") + ".")

RT_INTRO = ("No completed randomised trial of radiotherapy (RT vs none, or one dose vs another) was found; the evidence is below, with trial analyses first. "
            "SIOPEN HR-NBL2 (NCT04221035) randomises patients with macroscopic residual disease between 21.6 Gy and 36 Gy (21.6 + 14.4 Gy), with 3-year EFS as the endpoint of that question; the trial is recruiting and has no results.")

# ============================================================== module interface
INES = E("INES protocols (SIOPEN; Savagner 2025)", "treatment by stage, symptoms and MYCN status, infants under 12 months", [
    "Prospective, not randomised; 750 infants, 1999-2004. Savagner J, Munzer C, Schleiermacher G, et al. Pediatr Blood Cancer 2025;e31982."
    + sp(PL("Neuroblastoma in Infants: Long-Term Survival From INES Protocols A SIOPEN Study", "Savagner", 2025, doi="10.1002/pbc.31982")),
    "10-year OS 91.1% ± 1.0% and EFS 82.4% ± 1.4%. OS by INRG stage: L1 98.9%, L2 95.2%, M 67.8%, MS 88.2%.",
    "MYCN amplification was the strongest prognostic factor: 10-year OS 48.4% in trial 99.4, for amplified tumours, in which all patients had radiotherapy to the primary site.",
], read=[("full text (University of Oxford repository)", "https://ora.ox.ac.uk/objects/uuid:6924bbb8-b777-43c6-8888-6527b345d1a4/files/r70795955w")], tags=["Prospective, not randomised"])

BOXES = [
    (P, S("after:Risk_groups", "Risk classification since 2009", [IRWIN, INRG26])),
    (P, S("after:Low-risk", "Low and intermediate risk: prospective studies", [TWIST, INES, NUCHT], intro="No randomised trial of low- or intermediate-risk treatment was found in this search.")),
    (P, S("after:Stage_1-2", "Surgery alone", [LNESG1])),
    (P, S("after:Stage_3-4", "High-risk disease: consolidation and transplantation", [CCG3891, ENSG1, NB97, BUMEL, A3973, ANBL0532, YALCIN])),
    (P, S("after:Stage_3-4", "High-risk disease: induction and extent of surgery", [ENSG5, R3, NB2004, COJCOCH, HOLMES, QI])),
    (P, S("after:Stage_3-4", "High-risk disease: immunotherapy, isotretinoin and maintenance", [YU, IL2, GD2COCH, KOHLER, RACOCH, DFMO])),
    (P, S("after:Stage_3-4", "Relapsed or refractory disease: randomised phase II trials", [ANBL1221, BEACON, RIST])),
    (P, S("after:Stage_4S", "Liver radiotherapy in stage 4S", [LIVER4S])),
    (P, SIOPE), (P, COGRT),
    (P, S("after:Radiation_technique", "Radiotherapy: primary site", [LIU, HAAS, CASEY21, JACKSON, CASEYG, SAMIM, HILL, NITTA], intro=RT_INTRO)),
    (P, S("after:Radiation_technique", "Radiotherapy: metastatic sites and 131I-MIBG", [KESH, CASEYM, LUCAS, MIBGCOCH])),
]
NAMES = {P: ["CCG-3891 (final)", "ENSG-1", "NB97", "HR-NBL1 (BuMel, IL-2, R3 induction, surgery)", "A3973", "ANBL0532 (transplantation and RT dose)", "ENSG-5", "NB2004-HR", "ANBL0032", "Kohler 2000", "ANBL1221", "BEACON", "RIST", "eflornithine", "5 Cochrane reviews", "surgery, proton and metastatic-site reviews", "RT series", "ANBL0531", "LNESG1", "infant observation study", "stage 4S liver RT", "COG risk classification v2", "SIOPE/SIOPEN 2020", "COG RT rules", "NCCN 2024 (summary only)"]}
UNREADABLE = [
    "NCCN Neuroblastoma v2.2024 (JNCCN): PubMed record came back empty, the Mayo Clinic record and the JNCCN article failed; only the author's summary was read, so no NCCN RT dose is given",
    "COG RT rules and LINES RT rules: read in a 2025 review, not in the protocols",
    "LINES: the 2026 genomic paper (doi 10.1016/j.ejcped.2025.100429) failed at the publisher; no clinical outcome read",
    "PDQ treatment sections: truncated, RT passages not reached",
    "Holmes 2020: ASCO Post report only; CIs for EFS and OS not given",
    "Not searched: ANBL0032 after 2021, GPOH guideline RT content, long-term RT toxicity series",
]
NO_RESULTS = [
    "HR-NBL2/SIOPEN (NCT04221035): recruiting, 394 patients, 'no results available from the study yet' (SIOPEN site)",
    "COG ANBL1531 (NCT03126916; 131I-MIBG or lorlatinib added to standard therapy): recruiting, planned 750, listing updated 25 August 2026 (Texas Children's)",
    "COG ANBL1232 (low and intermediate risk, observation or response-based therapy): no results found (COG 2023 blueprint, PMC10587593)",
    "COG ANBL2131 (dinutuximab during induction): planned opening autumn 2023 (COG 2023 blueprint); no results found",
]
ERRORS = [
    "Neuroblastoma: the 'Original; 1988' INSS heading carries the same PMID (8336186) as 'Revised; 1993', and its last line reads 'Stage 4B' where the text above refers to 4S. Internal inconsistency; the 1988 paper was not read",
]
