"""Epithelial ovarian cancer (December 2026): PARP inhibitors (first line and recurrent disease) and immunotherapy.
Phase III trials with latest or final overall survival, randomised phase II where it is the best evidence, meta-analyses.
Read at the sources in each entry, 25 Dec 2026.
"""
from neoro_lib import E, HTML, a, wiki
from vvo_common import PL, sp

P = "Ovary/Epithelial_ovarian"


def C(authors, title, journal, first, year, pmid=None, doi=None):
    """Citation line: authors, title, journal, links."""
    return f"{authors}. {title}. {journal}." + sp(PL(title, first, year, pmid=pmid, doi=doi))


# ============================================================== PARP inhibitors, first line

SOLO1 = E("SOLO1 / GOG-3004 (international)", "olaparib vs placebo maintenance, newly diagnosed advanced ovarian cancer with a BRCA1/2 mutation, in response after platinum chemotherapy", [
    "Randomised double-blind phase III, 2:1; 391 patients (260 vs 131), Sept 2013 - March 2015, 15 countries; high-grade serous or endometrioid, FIGO III-IV. Olaparib tablets 300 mg twice daily for up to 2 years. Primary endpoint: investigator-assessed PFS; OS secondary.",
    C("Moore K, et al", "Maintenance Olaparib in Patients with Newly Diagnosed Advanced Ovarian Cancer", "N Engl J Med 2018;379(26):2495-2505", "Moore", 2018, pmid=30345884, doi="10.1056/NEJMoa1810858"),
    "5-year PFS report: Banerjee S, et al. Lancet Oncol 2021 (volume and pages not read)." + sp(PL("Maintenance olaparib for patients with newly diagnosed advanced ovarian cancer and a BRCA mutation (SOLO1/GOG 3004): 5-year follow-up of a randomised, double-blind, placebo-controlled, phase 3 trial", "Banerjee", 2021, doi="10.1016/S1470-2045(21)00531-3")),
    "7-year OS report: " + C("DiSilvestro P, Banerjee S, Colombo N, et al", "Overall Survival With Maintenance Olaparib at a 7-Year Follow-Up in Patients With Newly Diagnosed Advanced Ovarian Cancer and a BRCA Mutation: The SOLO1/GOG 3004 Trial", "J Clin Oncol 2023;41(3):609-617", "DiSilvestro", 2023, pmid=36082969, doi="10.1200/JCO.22.01549"),
    ("Outcomes (olaparib vs placebo):", [
        "Primary analysis, median follow-up 41 months: PFS HR 0.30 (95% CI 0.23-0.41), p&lt;0.001; free of progression at 3 years 60% vs 27%.",
        "5-year analysis: median PFS 56.0 vs 13.8 months, HR 0.33 (0.25-0.43); 5-year PFS 48% vs 21%; second PFS HR 0.46 (0.33-0.65).",
        "7-year analysis: OS HR 0.55 (0.40-0.76), p=0.0004 (the prespecified threshold for significance was p&lt;0.0001); median OS not reached vs 75.2 months; alive at 7 years 67.0% vs 46.5%. A later PARP inhibitor was given to 44.3% of the placebo arm and 14.6% of the olaparib arm.",
        "Median time to first subsequent therapy 64.0 vs 15.1 months, HR 0.37 (0.28-0.48); alive without subsequent therapy at 7 years 45.3% vs 20.6%.",
    ]),
    "Toxicity (7-year report): MDS/AML 4 (1.5%) vs 1 (0.8%); new primary malignancies 14 (5.4%) vs 8 (6.2%).",
    "Conclusion: two years of olaparib gave a clinically meaningful, though by the prespecified criteria not statistically significant, OS gain, which the authors read as supporting olaparib maintenance for long-term remission.",
], read=[("PubMed (2018)", "https://pubmed.ncbi.nlm.nih.gov/30345884/"),
         ("ASCO Post (2021)", "https://ascopost.com/articles/2021/11-november/five-year-follow-up-of-olaparib-maintenance-for-newly-diagnosed-patients-with-advanced-brca-mutant-ovarian-cancer/"),
         ("PMC full text (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9870219")])

PAOLA1 = E("PAOLA-1 / ENGOT-ov25 (GINECO; international)", "olaparib plus bevacizumab vs placebo plus bevacizumab maintenance, newly diagnosed advanced high-grade ovarian cancer in response after platinum-taxane plus bevacizumab, irrespective of BRCA status", [
    "Randomised double-blind phase III, 2:1; 806 patients (537 vs 269), July 2015 - Sept 2017. Olaparib 300 mg twice daily for up to 24 months; bevacizumab 15 mg/kg every 3 weeks for 15 months in total. Primary endpoint: investigator-assessed PFS; OS a key secondary endpoint.",
    C("Ray-Coquard I, et al", "Olaparib plus Bevacizumab as First-Line Maintenance in Ovarian Cancer", "N Engl J Med 2019 (volume and pages not read)", "Ray-Coquard", 2019, pmid=31851799, doi="10.1056/NEJMoa1911361"),
    "Final OS report: " + C("Ray-Coquard I, Leary A, Pignata S, et al", "Olaparib plus bevacizumab first-line maintenance in ovarian cancer: final overall survival results from the PAOLA-1/ENGOT-ov25 trial", "Ann Oncol 2023;34(8):681-692", "Ray-Coquard", 2023, pmid=37211045, doi="10.1016/j.annonc.2023.05.005"),
    ("Primary analysis (olaparib vs placebo), median follow-up 22.9 months:", [
        "PFS median 22.1 vs 16.6 months, HR 0.59, p&lt;0.001. BRCA-mutated HR 0.31 (95% CI 0.20-0.47); HRD-positive including BRCA HR 0.33 (0.25-0.45); HRD-positive without BRCA mutation HR 0.43 (0.28-0.66); HRD-negative HR 1.00 (0.75-1.35).",
    ]),
    ("Final OS analysis (olaparib vs placebo), median follow-up 61.7 vs 61.9 months:", [
        "All patients: median OS 56.5 vs 51.6 months, HR 0.92 (0.76-1.12), p=0.4118; 5-year OS 47.3% vs 41.5%. A later PARP inhibitor was given to 19.6% vs 45.7%.",
        "HRD-positive: OS HR 0.62 (0.45-0.85), 5-year OS 65.5% vs 48.4%; PFS HR 0.41 (0.32-0.54), 5-year PFS 46.1% vs 19.2%.",
        "BRCA-mutated: OS HR 0.60 (0.39-0.93), 5-year OS 73.2% vs 53.8%. HRD-positive without BRCA mutation: OS HR 0.71 (0.45-1.13), 54.7% vs 44.2%. HRD-negative: OS HR 1.19 (0.88-1.63), 25.7% vs 32.3%.",
    ]),
    "Toxicity (final): MDS, AML or aplastic anaemia 9 (1.7%) vs 6 (2.2%); new primary malignancies 22 (4.1%) vs 8 (3.0%); pneumonitis-type events 7 (1.3%) vs 2 (0.7%).",
    "Post hoc by clinical risk (Int J Gynecol Cancer 2024;34(4):550-558): HRD-positive higher-risk OS HR 0.70 (0.50-1.00), lower-risk OS HR 0.31 (0.14-0.66); no benefit in HRD-negative disease in either risk group." + sp(PL("Olaparib plus bevacizumab as maintenance therapy: PAOLA-1 final overall survival by clinical risk and HRD status", "Lorusso", 2024, pmid=38129136, doi="10.1136/ijgc-2023-004995")),
    "Conclusion: no OS difference in the whole population; olaparib plus bevacizumab gave a clinically meaningful OS gain in HRD-positive disease.",
], read=[("ASCO Post (2020)", "https://ascopost.com/articles/2020/02-february/addition-of-olaparib-to-bevacizumab-maintenance-in-patients-with-advanced-ovarian-cancer-responding-to-first-line-therapy/"),
         ("Final OS paper, ICM/Unicancer PDF", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202023%20PAOLA-1.pdf"),
         ("Milano-Bicocca repository record", "https://boa.unimib.it/handle/10281/416636"),
         ("PMC full text (clinical risk)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10982633")])

PRIMA = E("PRIMA / ENGOT-OV26 / GOG-3012 (international; NCT02655016)", "niraparib vs placebo maintenance, newly diagnosed advanced high-grade serous or endometrioid ovarian cancer at high risk of recurrence, in response after platinum chemotherapy", [
    "Randomised double-blind phase III, 2:1; 733 patients (487 vs 246), July 2016 - June 2018; 373 (50.9%) HRD. Niraparib 300 mg daily, from Nov 2017 an individualised start (200 mg if below 77 kg or platelets below 150,000/&micro;L), for up to 3 years. Primary endpoint: PFS, tested first in HRD, then in all patients.",
    C("Gonzalez-Martin A, et al", "Niraparib in Patients with Newly Diagnosed Advanced Ovarian Cancer", "N Engl J Med 2019;381(25):2391-2402", "Gonzalez-Martin", 2019, pmid=31562799, doi="10.1056/NEJMoa1910962"),
    "Final OS report: " + C("Monk BJ, et al", "Niraparib first-line maintenance therapy in patients with newly diagnosed advanced ovarian cancer: final overall survival results from the PRIMA/ENGOT-OV26/GOG-3012 trial", "Ann Oncol 2024;35(11):981-992", "Monk", 2024, pmid=39284381, doi="10.1016/j.annonc.2024.08.2241"),
    ("Primary analysis (niraparib vs placebo):", [
        "PFS: HRD median 21.9 vs 10.4 months, HR 0.43 (95% CI 0.31-0.59), p&lt;0.001; all patients 13.8 vs 8.2 months, HR 0.62 (0.50-0.76), p&lt;0.001.",
    ]),
    ("Final analysis, median follow-up 73.9 vs 73.8 months:", [
        "OS, all patients: median 46.6 vs 48.8 months, HR 1.01 (0.84-1.23), p=0.8834; 5-year OS 42% vs 44%.",
        "OS, HRD: 71.9 vs 69.8 months, HR 0.95 (0.70-1.29); homologous recombination proficient: 36.6 vs 32.2 months, HR 0.93 (0.69-1.26).",
        "5-year PFS 22% vs 12%, HR 0.66 (0.55-0.78); HRD 35% vs 16%, HR 0.51 (0.40-0.66); proficient 8% vs 7%, HR 0.67 (0.50-0.89).",
        "A later PARP inhibitor was given to 11.7% vs 37.8% (HRD 15.8% vs 48.4%).",
    ]),
    "Toxicity: grade 3 or higher with niraparib (primary report) anaemia 31.0%, thrombocytopenia 28.7%, neutropenia 12.8%. MDS/AML at the final analysis 11 (2.3%) vs 4 (1.6%).",
    "Conclusion: PFS benefit was sustained, but there was no OS difference; the investigators note that later PARP inhibitor use in the placebo arm may have influenced OS.",
], read=[("MSK Synapse abstract (2019)", "https://synapse.mskcc.org/synapse/works/160412"),
         ("Final OS paper, ICM/Unicancer PDF", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202024%20PRIMA.pdf"),
         ("ASCO Post (2024)", "https://ascopost.com/articles/2024/12-december/overall-survival-not-improved-with-maintenance-niraparib-in-advanced-ovarian-cancer/")])

PRIME = E("PRIME (China)", "niraparib (individualised starting dose) vs placebo maintenance, newly diagnosed advanced ovarian cancer in response after first-line platinum, any residual disease and biomarker status", [
    "Randomised double-blind phase III, 2:1; 384 patients. Primary endpoint: PFS by blinded independent central review, all patients.",
    C("Li N, Zhu J, Yin R, et al", "Treatment With Niraparib Maintenance Therapy in Patients With Newly Diagnosed Advanced Ovarian Cancer: A Phase 3 Randomized Clinical Trial", "JAMA Oncol 2023;9(9):1230-1237", "Li", 2023, pmid=37440217, doi="10.1001/jamaoncol.2023.2283"),
    ("Outcomes (niraparib vs placebo):", [
        "PFS median 24.8 vs 8.3 months, HR 0.45. HRD (laboratory-developed test): not reached vs 11.0 months, HR 0.48 (95% CI 0.34-0.68); proficient: 16.6 vs 5.5 months, HR 0.41.",
        "OS immature (65 deaths, 16.9%): HR 0.63 (0.38-1.03); 24-month OS 87.3% vs 82.7%. No final OS report was found by December 2026.",
    ]),
    "Toxicity: stopped for adverse events 6.7% vs 5.4%; with niraparib one MDS and one (fatal) AML.",
    "Conclusion: niraparib prolonged PFS regardless of residual disease or biomarker status, with an individualised starting dose.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10346505")])

ATHENA_MONO = E("ATHENA-MONO / GOG-3020 / ENGOT-ov45 (international; NCT03522246)", "rucaparib vs placebo maintenance, newly diagnosed stage III-IV high-grade ovarian cancer in response after platinum chemotherapy", [
    "Randomised double-blind phase III, 4:1; 538 patients (427 vs 111; HRD 185 vs 49), Oct 2018 - Sept 2020, 24 countries. Rucaparib 600 mg twice daily for up to 24 months. Primary endpoint: investigator-assessed PFS, HRD first, then all patients.",
    C("Monk BJ, Parkinson C, Lim MC, et al", "A Randomized, Phase III Trial to Evaluate Rucaparib Monotherapy as Maintenance Treatment in Patients With Newly Diagnosed Ovarian Cancer (ATHENA-MONO/GOG-3020/ENGOT-ov45)", "J Clin Oncol 2022;40(34):3952-3964", "Monk", 2022, pmid=35658487, doi="10.1200/JCO.22.01003"),
    "5-year report: " + C("Kristeleit RS, et al", "Rucaparib maintenance for newly diagnosed advanced ovarian cancer: interim overall survival, progression-free survival, and safety at 5 years from the phase III ATHENA-MONO/GOG-3020/ENGOT-ov45 study", "Ann Oncol 2026;37(2):217-228", "Kristeleit", 2026, pmid=41115469, doi="10.1016/j.annonc.2025.10.007"),
    ("Primary analysis (rucaparib vs placebo), PFS:", [
        "HRD median 28.7 vs 11.3 months, HR 0.47 (95% CI 0.31-0.72), p=0.0004; all patients 20.2 vs 9.2 months, HR 0.52 (0.40-0.68), p&lt;0.0001; HRD-negative 12.1 vs 9.1 months, HR 0.65 (0.45-0.95).",
    ]),
    ("5-year report, PFS follow-up about 59 months:", [
        "PFS: HRD 31.4 vs 12.0 months, HR 0.52 (0.35-0.76); all patients 20.2 vs 9.2 months, HR 0.53 (0.42-0.69).",
        "Interim OS (35% maturity, cut-off March 2023): median not reached vs 46.2 months, HR 0.83 (0.58-1.17). Median second PFS 35.1 vs 26.9 months; time to first subsequent treatment 23.6 vs 12.1 months.",
    ]),
    "Toxicity (primary report): grade 3 or higher treatment-emergent events 60.5% vs 22.7%, mainly anaemia (28.7% vs 0%) and neutropenia (14.6% vs 0.9%); MDS/AML 2 patients vs none.",
    "Conclusion: rucaparib gave a durable PFS benefit irrespective of HRD status; OS is not yet mature and not different so far.",
], read=[("PMC full text (2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9746782"),
         ("University of Kentucky record (2026)", "https://scholars.uky.edu/en/publications/rucaparib-maintenance-for-newly-diagnosed-advanced-ovarian-cancer/"),
         ("OCRA Research Exchange abstract (2026)", "https://researchexchange.ocrahope.org/papers/j-annonc-2025-10-007")])

VELIA = E("VELIA / GOG-3005 (international)", "veliparib with carboplatin-paclitaxel and as maintenance (throughout) vs veliparib with chemotherapy only vs placebo throughout, previously untreated stage III-IV high-grade serous carcinoma", [
    "Randomised double-blind phase III, 1:1:1; 1140 patients (382 / 383 / 375). Veliparib 150 mg twice daily with six cycles of carboplatin AUC 6 and paclitaxel (175 mg/m2 every 3 weeks or 80 mg/m2 weekly), then 300 to 400 mg twice daily for 30 cycles. Patients were not selected by response. Primary endpoint: PFS, veliparib throughout vs control.",
    C("Coleman RL, Fleming GF, Brady MF, et al", "Veliparib with First-Line Chemotherapy and as Maintenance Therapy in Ovarian Cancer", "N Engl J Med 2019;381(25):2403-2415", "Coleman", 2019, pmid=31562800, doi="10.1056/NEJMoa1909707"),
    "Final OS report: " + C("Coleman RL, Fleming GF, Brady MF, et al", "Veliparib concomitant with first-line chemotherapy and as maintenance therapy in ovarian cancer: Final overall survival and disease-related symptoms results", "Eur J Cancer 2025;225:115587", "Coleman", 2025, pmid=40561681, doi="10.1016/j.ejca.2025.115587"),
    ("Outcomes (veliparib throughout vs control), median follow-up 28 months:", [
        "PFS: BRCA-mutated 34.7 vs 22.0 months, HR 0.44 (95% CI 0.28-0.68), p&lt;0.001; HRD 31.9 vs 20.5 months, HR 0.57 (0.43-0.76), p&lt;0.001; all patients 23.5 vs 17.3 months, HR 0.68 (0.56-0.83), p&lt;0.001. Veliparib with chemotherapy only vs control: HR 1.07 (0.90-1.29).",
        "Final OS, all patients: median 59.2 months (52.1-68.2) throughout, 58.0 (50.6-64.1) with chemotherapy only, 57.8 (52.3-63.8) control; no significant difference overall or in the BRCA and HRD groups (HRs not read).",
    ]),
    "Toxicity (throughout vs control), grade 3-4: anaemia 38% vs 26%, thrombocytopenia 28% vs 8%; nausea of any grade 80% vs 68%.",
    "Conclusion: veliparib with chemotherapy and as maintenance prolonged PFS but not OS.",
], read=[("PMC full text (2019)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6941439"),
         ("MSK Synapse abstract (2025)", "https://synapse.mskcc.org/synapse/works/226243")])

FLAMES = E("FLAMES (China; NCT04169997)", "senaparib vs placebo maintenance, newly diagnosed FIGO III-IV high-grade ovarian cancer in response after platinum chemotherapy", [
    "Randomised double-blind phase III, 2:1; 404 patients (271 vs 133). Senaparib 100 mg daily for up to 2 years. Primary endpoint: PFS by blinded independent central review; this is the preplanned interim analysis (cut-off 16 March 2023).",
    C("Wu X, et al", "Senaparib as first-line maintenance therapy in advanced ovarian cancer: a randomized phase 3 trial", "Nat Med 2024 (volume and pages not read)", "Wu", 2024, pmid=38750351, doi="10.1038/s41591-024-03003-9"),
    ("Outcomes (senaparib vs placebo), median follow-up 22.3 months:", [
        "PFS median not reached vs 13.6 months, HR 0.43 (95% CI 0.32-0.58), p&lt;0.0001; 24-month PFS 63.0% vs 31.3%.",
        "BRCA-mutated HR 0.43 (0.24-0.76), BRCA wild-type HR 0.43 (0.30-0.61). OS not reported in what was read.",
    ]),
    "Toxicity: grade 3 or higher 66% vs 20%; serious events 27.8% vs 3.8%; stopped for adverse events 4.4% vs 0%.",
    "Conclusion: senaparib improved PFS regardless of BRCA status.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/s41591-024-03003-9"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/senaparib-significantly-improves-pfs-vs-placebo-in-advanced-ovarian-cancer")],
   tags=["Abstract only"])

FZOCUS1 = E("FZOCUS-1 (China; NCT04229615)", "fuzuloparib plus apatinib (VEGFR2 inhibitor) vs fuzuloparib vs placebo maintenance, newly diagnosed advanced ovarian cancer in response after platinum chemotherapy", [
    "Randomised double-blind phase III, 2:2:1; 674 patients (269 / 269 / 136), 57 centres, Aug 2020 - April 2022. Fuzuloparib 100 mg twice daily plus apatinib 375 mg daily, or fuzuloparib 150 mg twice daily. Primary endpoint: PFS by blinded independent central review.",
    C("Wu L, Wang J, Li Q, et al", "Fuzuloparib with or without apatinib as maintenance therapy in newly diagnosed, advanced ovarian cancer (FZOCUS-1): A multicenter, randomized, double-blind, placebo-controlled phase 3 trial", "CA Cancer J Clin 2026;76(1):e70042 (online Nov 2025)", "Wu", 2025, pmid=41287969, doi="10.3322/caac.70042"),
    ("Outcomes (combination / fuzuloparib / placebo), median follow-up 40 months; one-sided p values:", [
        "PFS median 26.9 / 29.9 / 11.1 months; combination vs placebo HR 0.57 (95% CI 0.44-0.75), fuzuloparib vs placebo HR 0.58 (0.44-0.75), both p&lt;0.0001; combination vs fuzuloparib HR 1.04 (0.83-1.32).",
        "Fuzuloparib vs placebo: germline BRCA-mutated HR 0.51 (0.30-0.86), wild-type HR 0.60 (0.44-0.82); homologous recombination proficient 11.0 vs 5.5 months, HR 0.68 (0.40-1.15).",
        "OS immature: alive at 36 months 78.9% / 77.0% / 76.6%.",
    ]),
    "Toxicity: grade 3 or higher treatment-related events 48.7% / 45.7% / 7.4%; with fuzuloparib alone anaemia 23.8%, with the combination hypertension 10.4%; one treatment-related death (fuzuloparib). MDS/AML not read.",
    "Conclusion: fuzuloparib maintenance improved PFS; adding apatinib gave no further benefit.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12645347")])

ATHENA_COMBO = E("ATHENA-COMBO / GOG-3020 / ENGOT-ov45 (international; NCT03522246)", "rucaparib plus nivolumab vs rucaparib plus placebo maintenance, newly diagnosed stage III-IV high-grade ovarian cancer in response after platinum chemotherapy", [
    "Randomised double-blind phase III; 863 patients in this comparison (436 vs 427), Aug 2018 - Oct 2020. Rucaparib 600 mg twice daily, nivolumab 480 mg every 4 weeks. Primary endpoint: investigator-assessed PFS.",
    "ESMO Congress 2024, abstract LBA30. No full paper was found by December 2026.",
    ("Outcomes (rucaparib-nivolumab vs rucaparib), median follow-up 48 months:", [
        "PFS, all patients: median 15.0 vs 20.2 months, HR 1.3 (95% CI 1.1-1.5), that is, shorter with nivolumab.",
        "HRD 28.9 vs 31.4 months, HR 1.1 (0.9-1.5); PD-L1 1% or more 18.3 vs 25.8 months, HR 1.3 (1.0-1.7); PD-L1 5% or more 22.8 vs 52.2 months, HR 1.5 (0.9-2.4). OS not reported.",
    ]),
    "Toxicity, grade 3 or higher: anaemia 27.1% vs 28.6%, neutropenia 25.4% vs 15.4%, raised ALT/AST 21.2% vs 10.0%. Median time on oral drug 8.4 vs 14.7 months.",
    "Conclusion: nivolumab did not add to the PFS benefit of rucaparib seen in ATHENA-MONO.",
], read=[("ESMO 2024 abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/athena-combo-a-phase-iii-randomized-trial-comparing-rucaparib-ruca-nivolumab-nivo-combination-therapy-vs-ruca-monotherapy-as-maintenance-tr")], tags=["Congress report only"])

# ============================================================== PARP inhibitors, recurrent disease

SOLO2 = E("SOLO2 / ENGOT-Ov21 (international; NCT01874353)", "olaparib tablets vs placebo maintenance, platinum-sensitive relapse with a BRCA1/2 mutation, two or more platinum lines", [
    "Randomised double-blind phase III, 2:1; 295 patients (196 vs 99), Sept 2013 - Nov 2014, 16 countries. Olaparib 300 mg twice daily until progression. Primary endpoint: investigator-assessed PFS; OS secondary.",
    C("Pujade-Lauraine E, et al", "Olaparib tablets as maintenance therapy in patients with platinum-sensitive, relapsed ovarian cancer and a BRCA1/2 mutation (SOLO2/ENGOT-Ov21): a double-blind, randomised, placebo-controlled, phase 3 trial", "Lancet Oncol 2017;18(9):1274-1284", "Pujade-Lauraine", 2017, pmid=28754483, doi="10.1016/S1470-2045(17)30469-2"),
    "Final OS report: " + C("Poveda A, Floquet A, Ledermann JA, et al", "Olaparib tablets as maintenance therapy in patients with platinum-sensitive relapsed ovarian cancer and a BRCA1/2 mutation (SOLO2/ENGOT-Ov21): a final analysis of a double-blind, randomised, placebo-controlled, phase 3 trial", "Lancet Oncol 2021;22(5):620-631", "Poveda", 2021, pmid=33743851, doi="10.1016/S1470-2045(21)00073-5"),
    ("Outcomes (olaparib vs placebo):", [
        "PFS median 19.1 (95% CI 16.3-25.7) vs 5.5 months (5.2-5.8), HR 0.30 (0.22-0.41), p&lt;0.0001.",
        "Final OS, median follow-up 65.7 vs 64.5 months: median 51.7 vs 38.8 months, HR 0.74 (95% CI 0.54-1.00), p=0.054; 5-year OS 42% vs 33%. A later PARP inhibitor was given to 10% vs 38%; adjusted for this, HR 0.56 (0.35-0.97).",
    ]),
    "Toxicity: grade 3 or higher anaemia 21% vs 2%; treatment-related deaths 6 (3%) vs 0, three from MDS and three from AML.",
    "Conclusion: median OS was 12.9 months longer with olaparib; the difference did not reach statistical significance.",
], read=[("PubMed (2017)", "https://pubmed.ncbi.nlm.nih.gov/28754483/"),
         ("Milano-Bicocca repository record", "https://boa.unimib.it/handle/10281/327606"),
         ("ASCO Post (2021)", "https://ascopost.com/articles/2021/05-may/overall-survival-with-olaparib-vs-placebo-maintenance-in-patients-with-platinum-sensitive-relapsed-ovarian-cancer-and-brca12-mutation/")])

STUDY19 = E("Study 19 (international)", "olaparib capsules vs placebo maintenance, platinum-sensitive recurrent high-grade serous ovarian cancer, unselected for BRCA", [
    "Randomised double-blind phase II; 265 patients (136 vs 129). Olaparib 400 mg twice daily (capsules) until progression. Primary endpoint: PFS.",
    C("Friedlander M, Matulonis U, Gourley C, et al", "Long-term efficacy, tolerability and overall survival in patients with platinum-sensitive, recurrent high-grade serous ovarian cancer treated with maintenance olaparib capsules following response to chemotherapy", "Br J Cancer 2018;119:1075-1085", "Friedlander", 2018, doi="10.1038/s41416-018-0271-y"),
    ("Outcomes (olaparib vs placebo), median OS follow-up 78.0 months:", [
        "PFS HR 0.35 (95% CI 0.25-0.49), p&lt;0.0001; BRCA-mutated HR 0.18 (0.10-0.31), wild-type HR 0.54 (0.34-0.85).",
        "OS HR 0.73 (0.55-0.95), nominal p=0.021 (threshold for significance p&lt;0.0095 not met).",
        "Still on olaparib after 6 years: 15 of 136 (11%), of whom 8 BRCA-mutated and 7 wild-type.",
    ]),
    "Conclusion: a small group had lasting benefit from olaparib, with and without a BRCA mutation, and the drug was tolerated long term.",
], read=[("Springer full text", "https://link.springer.com/10.1038/s41416-018-0271-y")], tags=["Randomised phase II"])

NOVA = E("NOVA / ENGOT-OV16 (international; NCT01847274)", "niraparib vs placebo maintenance, platinum-sensitive recurrent ovarian cancer; separate cohorts with and without a germline BRCA mutation", [
    "Randomised double-blind phase III, 2:1; 553 patients (203 germline BRCA-mutated, 350 not). Niraparib 300 mg once daily until progression. Primary endpoint: PFS by independent review.",
    C("Mirza MR, et al", "Niraparib Maintenance Therapy in Platinum-Sensitive, Recurrent Ovarian Cancer", "N Engl J Med 2016;375(22):2154-2164", "Mirza", 2016, pmid=27717299),
    "Final survival report: " + C("Matulonis UA, Herrstedt J, Oza A, et al", "ENGOT-OV16/NOVA trial of niraparib in recurrent ovarian cancer: survival and long-term safety", "Gynecol Oncol 2025;195:192-199", "Matulonis", 2025, doi="10.1016/j.ygyno.2025.03.018"),
    ("Outcomes (niraparib vs placebo):", [
        "PFS (primary report): germline BRCA-mutated median 21.0 vs 5.5 months, HR 0.27 (95% CI 0.17-0.41); not mutated 9.3 vs 3.9 months, HR 0.45 (0.34-0.61); not mutated but HRD 12.9 vs 3.8 months, HR 0.38 (0.24-0.59); all p&lt;0.001.",
        "OS (survival status known in 97.6%, cut-off March 2021): germline BRCA-mutated median 40.9 vs 38.1 months, HR 0.85 (95% CI 0.61-1.20); not mutated 31.0 vs 34.8 months, HR 1.06 (0.81-1.37).",
    ]),
    "Toxicity: grade 3-4 with niraparib thrombocytopenia 33.8%, anaemia 25.3%, neutropenia 19.6%.",
    "Conclusion: no significant OS difference in either cohort; no new safety signals.",
], read=[("University of Plymouth record (2016)", "https://researchportal.plymouth.ac.uk/en/publications/niraparib-maintenance-therapy-in-platinum-sensitive-recurrent-ova/"),
         ("OCRA Research Exchange abstract (2025)", "https://researchexchange.ocrahope.org/papers/j-ygyno-2025-03-018"),
         ("Capital Region of Denmark record (2025)", "https://research.regionh.dk/en/publications/engot-ov16nova-trial-of-niraparib-in-recurrent-ovarian-cancer-sur/")])

ARIEL3 = E("ARIEL3 (international)", "rucaparib vs placebo maintenance, platinum-sensitive recurrent high-grade ovarian carcinoma, two or more platinum lines", [
    "Randomised double-blind phase III, 2:1; 564 patients (375 vs 189). Rucaparib 600 mg twice daily until progression. Primary endpoint: investigator-assessed PFS, tested in BRCA-mutated, then HRD, then all patients.",
    "@ARIEL3P@",
    "Final report: " + C("Coleman RL, et al", "Rucaparib for maintenance treatment of platinum-sensitive, recurrent ovarian carcinoma: Final results of the phase 3, randomized, placebo-controlled ARIEL3 trial", "Eur J Cancer 2025;225:115584", "Coleman", 2025, pmid=40580808, doi="10.1016/j.ejca.2025.115584"),
    ("Outcomes (rucaparib vs placebo):", [
        "@ARIEL3R@",
        "Final OS, median follow-up 77.0 months: BRCA-mutated median 45.9 vs 47.8 months, HR 0.83 (95% CI 0.58-1.19); no OS benefit in the HRD and whole populations (HRs not read). Second PFS, BRCA-mutated: 26.1 vs 18.4 months, HR 0.67 (0.48-0.94).",
        "Of 168 placebo patients with later treatment, 77 (46%) received a PARP inhibitor.",
    ]),
    "Toxicity (final): MDS/AML 4% vs 3%.",
    "Conclusion: rucaparib prolonged PFS, and second PFS in BRCA-mutated disease, without an OS benefit.",
], read=[("MSK Synapse abstract (2025)", "https://synapse.mskcc.org/synapse/works/227243"),
         ("UCL Discovery (2025)", "https://discovery.ucl.ac.uk/id/eprint/10210481")])

NORA = E("NORA (China; NCT03705156)", "niraparib (individualised starting dose) vs placebo maintenance, platinum-sensitive recurrent ovarian cancer", [
    "Randomised double-blind phase III, 2:1; 265 patients (177 vs 88), Sept 2017 - Feb 2019. Start 200 mg if below 77 kg or platelets below 150,000/&micro;L, otherwise 300 mg daily. Primary endpoint: PFS by blinded independent central review.",
    "Final OS report: " + C("Wu X, et al", "Niraparib maintenance therapy using an individualised starting dose in patients with platinum-sensitive recurrent ovarian cancer (NORA): final overall survival analysis of a phase 3 randomised, placebo-controlled trial", "EClinicalMedicine 2024:102629", "Wu", 2024, pmid=38745967, doi="10.1016/j.eclinm.2024.102629"),
    ("Outcomes (niraparib vs placebo), median OS follow-up 57.9 months:", [
        "PFS (primary analysis) median 18.3 vs 5.4 months, HR 0.32 (95% CI 0.23-0.45), p&lt;0.0001.",
        "OS median 51.5 vs 47.6 months, HR 0.86 (0.60-1.23); germline BRCA-mutated HR 0.86 (0.46-1.58), not mutated HR 0.87 (0.56-1.35). A later PARP inhibitor was given to 26.0% vs 46.6%.",
    ]),
    "Toxicity: MDS/AML 3 (1.7%) vs 0.",
    "Conclusion: OS favoured niraparib numerically in both BRCA groups; the trial was not powered for OS.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11090914/")])

FZOCUS2 = E("FZOCUS-2 (China; NCT03863860)", "fuzuloparib vs placebo maintenance, platinum-sensitive recurrent ovarian carcinoma in response after second- or later-line platinum", [
    "Randomised double-blind phase III, 2:1; 252 patients (167 vs 85), April 2019 - Jan 2020. Fuzuloparib 150 mg twice daily. Primary endpoint: PFS by blinded independent review; interim analysis.",
    C("Li N, Zhang Y, Wang J, et al", "Fuzuloparib Maintenance Therapy in Patients With Platinum-Sensitive, Recurrent Ovarian Carcinoma (FZOCUS-2): A Multicenter, Randomized, Double-Blind, Placebo-Controlled, Phase III Trial", "J Clin Oncol 2022;40:2436-2446", "Li", 2022, pmid=35404684, doi="10.1200/JCO.21.01511"),
    ("Outcomes (fuzuloparib vs placebo), median follow-up 8.5 months:", [
        "PFS median 12.9 vs 5.5 months, HR 0.25 (95% CI 0.17-0.36), one-sided p&lt;0.0001; germline BRCA-mutated HR 0.14 (0.07-0.28), not mutated HR 0.46 (0.29-0.74). OS not reported in what was read.",
    ]),
    "Toxicity: grade 3-4 events 47.9% vs 10.7%; anaemia 25.1%, low platelets 16.8%, low neutrophils 12.6%.",
    "Conclusion: fuzuloparib improved PFS with and without a germline BRCA mutation.",
], read=[("ASCO Post", "https://ascopost.com/articles/2022/04-april/fuzuloparib-maintenance-therapy-in-patients-with-platinum-sensitive-recurrent-ovarian-carcinoma/"),
         ("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/jco-21-01511")], tags=["Abstract only"])

SOLO3 = E("SOLO3 (international; NCT02282020), final overall survival", "olaparib tablets vs single-agent non-platinum chemotherapy as treatment, platinum-sensitive relapse with a germline BRCA1/2 mutation, two or more platinum lines", [
    "Randomised open-label phase III, 2:1; 266 patients (178 vs 88; pegylated liposomal doxorubicin 47, weekly paclitaxel 20, gemcitabine 13, topotecan 8), Feb 2015 - May 2018. Olaparib 300 mg twice daily. Primary endpoint: response rate by blinded independent review (changed from PFS in 2017 because of slow accrual).",
    C("Penson RT, Valencia RV, Cibula D, et al", "Olaparib Versus Nonplatinum Chemotherapy in Patients With Platinum-Sensitive Relapsed Ovarian Cancer and a Germline BRCA1/2 Mutation (SOLO3): A Randomized Phase III Trial", "J Clin Oncol 2020;38(11):1164-1174", "Penson", 2020, pmid=32073956, doi="10.1200/JCO.19.02745"),
    "Final OS report: Scambia G, et al. J Clin Oncol (online Dec 2024)." + sp(PL("Final Overall Survival Results From SOLO3: Phase III Trial Assessing Olaparib Monotherapy Versus Nonplatinum Chemotherapy in Heavily Pretreated Patients With Germline BRCA1/2-Mutated Platinum-Sensitive Relapsed Ovarian Cancer", "Scambia", 2024, doi="10.1200/JCO.24.00933")),
    ("Outcomes (olaparib vs chemotherapy):", [
        "Response 72.2% vs 51.4%, odds ratio 2.53 (95% CI 1.40-4.58), p=0.002; PFS median 13.4 vs 9.2 months, HR 0.62 (0.43-0.91), p=0.013.",
        "Final OS: median 34.9 vs 32.9 months, HR 1.07 (0.76-1.49), p=0.71; 4-year OS 34% vs 34%.",
        "OS by earlier lines: two lines 37.9 vs 28.8 months, HR 0.83 (0.51-1.38); three or more lines 29.9 vs 39.4 months, HR 1.33 (0.84-2.18).",
    ]),
    "Toxicity: serious events 23.6% vs 18.4%; MDS/AML 2.2% vs 3.9%.",
    "Conclusion: OS was similar overall; the less favourable result after three or more lines may be linked to BRCA reversion mutations, among other factors.",
], read=[("PMC full text (2020)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7145583"),
         ("ASCO Post (final OS)", "https://ascopost.com/articles/2025/01-january/final-overall-survival-results-from-solo3-trial-olaparib-vs-nonplatinum-chemotherapy-in-platinum-sensitive-brca-mutated-relapsed-ovarian-cancer/")])

OREO = E("OReO / ENGOT-ov38 (international; NCT03106987)", "olaparib rechallenge vs placebo maintenance, platinum-sensitive relapse after an earlier PARP inhibitor, in response to platinum", [
    "Randomised double-blind phase IIIb, 2:1; two cohorts: BRCA-mutated 112 patients (74 vs 38), not mutated 108 (72 vs 36); over 85% had three or more earlier lines. Olaparib 300 mg twice daily. A minimum time on the earlier PARP inhibitor was required (6 to 18 months, by cohort and line). Primary endpoint: PFS.",
    C("Pujade-Lauraine E, et al", "Maintenance olaparib rechallenge in patients with platinum-sensitive relapsed ovarian cancer previously treated with a PARP inhibitor (OReO/ENGOT-ov38): a phase IIIb trial", "Ann Oncol 2023", "Pujade-Lauraine", 2023, pmid=37797734, doi="10.1016/j.annonc.2023.09.3110"),
    ("Outcomes (olaparib vs placebo):", [
        "BRCA-mutated: PFS median 4.3 vs 2.8 months, HR 0.57 (95% CI 0.37-0.87), p=0.022; 1-year PFS 19% vs 0%.",
        "Not mutated: PFS median 5.3 vs 2.8 months, HR 0.43 (0.26-0.71), p=0.0023; 1-year PFS 14% vs 0%.",
    ]),
    "Conclusion: statistically significant but modest PFS gain; a small group stayed free of progression beyond a year.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-annonc-2023-09-3110")], tags=["Abstract only"])

GY004 = E("NRG-GY004 (USA, Canada; NCT02446600)", "olaparib plus cediranib vs olaparib vs platinum-based chemotherapy, platinum-sensitive relapse", [
    "Randomised open-label phase III, 1:1:1; 565 patients (189 / 189 / 187), Feb 2016 - Nov 2017; germline BRCA mutation in about 24% of each arm. Olaparib 200 mg twice daily plus cediranib 30 mg daily, or olaparib 300 mg twice daily, or a carboplatin doublet. Primary endpoint: PFS.",
    "Liu JF, et al. J Clin Oncol 2022." + sp(PL("Olaparib With or Without Cediranib Versus Platinum-Based Chemotherapy in Recurrent Platinum-Sensitive Ovarian Cancer (NRG-GY004): A Randomized, Open-Label, Phase III Trial", "Liu", 2022, doi="10.1200/JCO.21.02011")) + " OS: ESMO Congress 2023, Ann Oncol 2023;34(suppl 2):S1285.",
    ("Outcomes (combination / olaparib / chemotherapy):", [
        "PFS median 10.4 / 8.2 / 10.3 months; vs chemotherapy: combination HR 0.86 (95% CI 0.66-1.10), p=0.077; olaparib HR 1.20 (0.93-1.5).",
        "Germline BRCA-mutated: 18.0 / 12.7 / 10.5 months; HR 0.55 (0.32-0.94) and 0.63 (0.37-1.07). Not mutated: HR 0.97 (0.73-1.30) and 1.41 (1.07-1.86).",
        "OS median 33.5 / 31.0 / 32.7 months; HR 1.12 (0.87-1.43) and 1.27 (0.99-1.62), descriptive only.",
    ]),
    "Toxicity, combination, grade 3 or higher: hypertension 32%, fatigue 18%, diarrhoea 14%.",
    "Conclusion: the combination did not improve PFS over platinum chemotherapy, and patient-reported symptoms were worse.",
], read=[("ASCO Post (2022)", "https://ascopost.com/articles/2022/03-march/olaparib-with-or-without-cediranib-vs-platinum-based-chemotherapy-in-recurrent-platinum-sensitive-ovarian-cancer/"),
         ("OncLive (OS, 2023)", "https://www.onclive.com/view/olaparib-with-without-cediranib-does-not-improve-os-vs-chemo-in-recurrent-platinum-sensitive-ovarian-cancer")], tags=["Figures from a secondary report"])

GY005 = E("NRG-GY005 (NCT02502266)", "cediranib plus olaparib vs cediranib vs single-agent non-platinum chemotherapy, platinum-resistant or -refractory recurrence", [
    "Randomised open-label phase II/III, 1:1:1; 510 patients (167 / 170 / 167 analysed for PFS), 31.6% platinum-refractory. Cediranib 30 mg daily with or without olaparib 200 mg twice daily; weekly paclitaxel, pegylated liposomal doxorubicin or topotecan. Co-primary endpoints of the phase III part: PFS and OS.",
    "SGO Annual Meeting 2024. No full paper was found.",
    ("Outcomes (combination / cediranib / chemotherapy):", [
        "PFS median 5.2 / 4.0 / 3.4 months; vs chemotherapy: combination HR 0.80 (95% CI 0.60-1.06), p=0.145; cediranib HR 0.97 (0.73-1.30).",
        "OS median 12.8 / 10.5 / 13.6 months; HR 1.03 (0.77-1.37) and 1.06 (0.80-1.41). Response 31.4% / 22% / 13.4%.",
    ]),
    "Toxicity: grade 3 hypertension 27.0% with the combination and 34.6% with cediranib alone.",
    "Conclusion: higher response rate with the combination, but no significant gain in PFS or OS.",
], read=[("OncLive (SGO 2024)", "https://www.onclive.com/view/olaparib-plus-cediranib-falls-short-in-all-comers-with-platinum-resistant-or-refractory-ovarian-cancer")], tags=["Congress report only"])

# ============================================================== immunotherapy

# ============================================================== boxes

BOXES = [
    (P, "after:Chemotherapy", "PARP inhibitors, first line (added December 2026)", "",
     [SOLO1, PAOLA1, PRIMA, PRIME, ATHENA_MONO, VELIA, FLAMES, FZOCUS1, ATHENA_COMBO]),
    (P, "after:Chemotherapy", "PARP inhibitors, recurrent disease (added December 2026)", "",
     [SOLO2, STUDY19, NOVA, ARIEL3, NORA, FZOCUS2, SOLO3, OREO, GY004, GY005]),
]
NAMES = {P: ["SOLO1", "PAOLA-1", "PRIMA", "PRIME", "ATHENA-MONO", "VELIA", "FLAMES", "FZOCUS-1", "SOLO2", "Study 19", "NOVA", "ARIEL3", "NORA", "FZOCUS-2", "ATHENA-COMBO", "SOLO3", "OReO", "NRG-GY004", "NRG-GY005"]}
UNREADABLE = []
NO_RESULTS = []
ERRORS = []
