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
    C("Coleman RL, Oza AM, Lorusso D, et al", "Rucaparib maintenance treatment for recurrent ovarian carcinoma after response to platinum therapy (ARIEL3): a randomised, double-blind, placebo-controlled, phase 3 trial", "Lancet 2017;390(10106):1949-1961", "Coleman", 2017, pmid=28916367, doi="10.1016/S0140-6736(17)32440-6"),
    "Final report: " + C("Coleman RL, et al", "Rucaparib for maintenance treatment of platinum-sensitive, recurrent ovarian carcinoma: Final results of the phase 3, randomized, placebo-controlled ARIEL3 trial", "Eur J Cancer 2025;225:115584", "Coleman", 2025, pmid=40580808, doi="10.1016/j.ejca.2025.115584"),
    ("Outcomes (rucaparib vs placebo):", [
        "PFS (2017): BRCA-mutated median 16.6 vs 5.4 months, HR 0.23 (95% CI 0.16-0.34); HRD 13.6 vs 5.4 months, HR 0.32 (0.24-0.42); all patients 10.8 vs 5.4 months, HR 0.36 (0.30-0.45); all p&lt;0.0001.",
        "Final OS, median follow-up 77.0 months: BRCA-mutated median 45.9 vs 47.8 months, HR 0.83 (95% CI 0.58-1.19); no OS benefit in the HRD and whole populations (HRs in the final paper not read; 2022 company figures 1.005 and 0.995). Second PFS, BRCA-mutated: 26.1 vs 18.4 months, HR 0.67 (0.48-0.94).",
        "Of 168 placebo patients with later treatment, 77 (46%) received a PARP inhibitor.",
    ]),
    "Toxicity: grade 3 or higher events 56% vs 15% (primary report), mainly anaemia 19% vs 1%; MDS/AML 4% vs 3% (final report).",
    "Conclusion: rucaparib prolonged PFS, and second PFS in BRCA-mutated disease, without an OS benefit.",
], read=[("MSK Synapse abstract (2017)", "https://synapse.mskcc.org/synapse/works/119723"), ("MSK Synapse abstract (2025)", "https://synapse.mskcc.org/synapse/works/227243"),
         ("UCL Discovery (2025)", "https://discovery.ucl.ac.uk/id/eprint/10210481"), ("OncLive (2022 company figures)", "https://onclive.com/view/physicians-lose-access-to-3-parp-inhibitors-for-heavily-pretreated-brca-mutated-advanced-ovarian-cancer")])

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

JAVELIN100 = E("JAVELIN Ovarian 100 (international; NCT02718417)", "avelumab maintenance after chemotherapy vs avelumab with and after chemotherapy vs chemotherapy alone, previously untreated stage III-IV epithelial ovarian cancer", [
    "Randomised open-label phase III, 1:1:1; 998 patients (332 / 331 / 335), May 2016 - Jan 2018. Carboplatin-paclitaxel with or without avelumab. Primary endpoint: PFS by blinded independent central review. Stopped for futility at the planned interim analysis (cut-off Sept 2018).",
    C("Monk BJ, Colombo N, Oza AM, et al", "Chemotherapy with or without avelumab followed by avelumab maintenance versus chemotherapy alone in patients with previously untreated epithelial ovarian cancer (JAVELIN Ovarian 100): an open-label, randomised, phase 3 trial", "Lancet Oncol 2021;22(9):1275-1289", "Monk", 2021, pmid=34363762, doi="10.1016/S1470-2045(21)00342-9"),
    ("Outcomes (avelumab maintenance / avelumab throughout / control), median PFS follow-up 10.8 months:", [
        "PFS median 16.8 / 18.1 months / not estimable; vs control HR 1.43 (95% CI 1.05-1.95), one-sided p=0.99, and HR 1.14 (0.83-1.56), one-sided p=0.79.",
    ]),
    "Toxicity: grade 3-4 anaemia 21% / 19% / 16%; serious events in 28% with avelumab maintenance.",
    "Conclusion: the results do not support avelumab in first-line treatment.",
], read=[("PubMed abstract", "https://www.pubmed.gov/34363762/"), ("UCL Discovery", "https://discovery-pp.ucl.ac.uk/id/eprint/10135493")], tags=["Abstract only"])

IMAGYN = E("IMagyn050 / GOG 3015 / ENGOT-OV39 (international; NCT03038100)", "atezolizumab vs placebo, each with carboplatin-paclitaxel and bevacizumab, newly diagnosed stage III-IV ovarian cancer", [
    "Randomised double-blind phase III, 1:1; 1301 patients (651 vs 650), 60% PD-L1 positive (immune cells 1% or more). Atezolizumab 1200 mg every 3 weeks, 22 cycles. Co-primary endpoints: PFS and OS, in PD-L1-positive and in all patients.",
    C("Moore KN, Bookman M, Sehouli J, et al", "Atezolizumab, Bevacizumab, and Chemotherapy for Newly Diagnosed Stage III or IV Ovarian Cancer: Placebo-Controlled Randomized Phase III Trial (IMagyn050/GOG 3015/ENGOT-OV39)", "J Clin Oncol 2021;39(17):1842-1855", "Moore", 2021, pmid=33891472, doi="10.1200/JCO.21.00306"),
    "OS report: " + C("Pignata S, Bookman M, Sehouli J, et al", "Overall survival and patient-reported outcome results from the placebo-controlled randomized phase III IMagyn050/GOG 3015/ENGOT-OV39 trial of atezolizumab for newly diagnosed stage III/IV ovarian cancer", "Gynecol Oncol 2023;177:20-31", "Pignata", 2023, pmid=37625235, doi="10.1016/j.ygyno.2023.06.018"),
    ("Outcomes (atezolizumab vs placebo):", [
        "PFS, all patients: median 19.5 vs 18.4 months, HR 0.92 (95% CI 0.79-1.07), p=0.28; PD-L1 positive 20.8 vs 18.5 months, HR 0.80 (0.65-0.99), p=0.038 (not significant under the trial's alpha split). Exploratory, PD-L1 5% or more (260 patients): HR 0.64 (0.43-0.96).",
        "OS, median follow-up 38 months: all patients 50.5 vs 46.6 months, HR 0.92 (0.78-1.09); PD-L1 positive not estimable vs 49.2 months, HR 0.83 (0.66-1.06), p=0.13.",
    ]),
    "Toxicity: grade 3-4 events 79% vs 73%; fatal events 1% in both arms.",
    "Conclusion: atezolizumab did not significantly improve PFS or OS.",
], read=[("PMC full text (2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8189598"), ("Washington University record (2023)", "https://profiles.wustl.edu/en/publications/overall-survival-and-patient-reported-outcome-results-from-the-pl/")])

FIRST = E("FIRST / ENGOT-ov44 (international)", "dostarlimab vs placebo, each with platinum chemotherapy then niraparib maintenance, with or without bevacizumab, newly diagnosed stage III-IV ovarian cancer", [
    "Randomised double-blind phase III, 2:1 for this comparison; 1138 patients. A third arm without a PARP inhibitor was closed when first-line PARP inhibitors were approved. Primary endpoint: investigator-assessed PFS.",
    "Hardy-Bessard AC, Pujade-Lauraine E, Moore RG, et al. Ann Oncol 2025 (volume and pages not read)." + sp(PL("Dostarlimab and niraparib in primary advanced ovarian cancer", "Hardy-Bessard", 2025, doi="10.1016/j.annonc.2025.05.009")),
    ("Outcomes (dostarlimab-niraparib vs niraparib), median follow-up 53.1 months:", [
        "PFS median 20.6 vs 19.2 months, HR 0.85 (95% CI 0.73-0.99), p=0.0351.",
        "OS median 44.4 vs 45.4 months, HR 1.01 (0.86-1.19), at about 57% of events.",
    ]),
    "Toxicity: as known for each drug.",
    "Conclusion: a statistically significant but clinically modest PFS gain, with no OS difference.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-annonc-2025-05-009")], tags=["Abstract only"])

DUOO = E("DUO-O / ENGOT-ov46 / GOG-3025 (international), final overall survival", "chemotherapy-bevacizumab with durvalumab, then bevacizumab-durvalumab-olaparib (arm 3) or bevacizumab-durvalumab (arm 2), vs chemotherapy-bevacizumab then bevacizumab (arm 1), newly diagnosed advanced ovarian cancer without a tumour BRCA mutation", [
    "Randomised placebo-controlled phase III, 1:1:1; 1130 patients (arm 1 378, arm 2 374, arm 3 378; HRD-positive 143 / 148 / 140). Primary endpoint: investigator-assessed PFS, arm 3 vs arm 1, in HRD-positive and in all patients. There was no arm with olaparib and bevacizumab without durvalumab, so the share of each drug cannot be separated.",
    "PFS report: Ann Oncol, online Dec 2025 (volume and pages not read)." + sp(a("https://doi.org/10.1016/j.annonc.2025.11.020", "doi:10.1016/j.annonc.2025.11.020")) + " Final OS: ESMO Congress 2025, abstract LBA44.",
    ("Outcomes at the final OS analysis, median follow-up about 56 months:", [
        "All patients, arm 3 vs arm 1: PFS 25.1 vs 19.3 months, HR 0.62 (95% CI 0.52-0.73); OS 50.5 vs 49.6 months, HR 0.92 (0.75-1.11), p=0.378.",
        "HRD-positive, arm 3 vs arm 1: PFS 45.1 vs 23.3 months, HR 0.49 (0.36-0.66); OS not reached vs 66.8 months, HR 0.80 (0.54-1.18), p=0.263; alive at 4 years 71% vs 68%.",
        "Arm 2 vs arm 1, all patients: PFS 20.6 vs 19.3 months, HR 0.84 (0.71-0.99) (primary analysis HR 0.87, p=0.13); OS 48.5 vs 49.6 months, HR 0.97 (0.80-1.18), p=0.785.",
    ]),
    "Toxicity (arms 1 / 2 / 3): grade 3 or higher 62.0% / 66.2% / 72.5%; stopped a drug for adverse events 21.3% / 27.1% / 34.9%.",
    "Conclusion: durvalumab plus olaparib prolonged PFS, but final OS did not differ significantly between the arms.",
], read=[("OCRA Research Exchange abstract (PFS)", "https://researchexchange.ocrahope.org/papers/j-annonc-2025-11-020"), ("OncLive (final OS)", "https://www.onclive.com/view/chemotherapy-plus-durvalumab-bevacizumab-and-olaparib-fails-to-offer-os-benefit-in-newly-diagnosed-non-tbrca-mutated-ovarian-cancer"), ("JNCCN 360 (final OS)", "https://jnccn360.org/ovarian/news/final-overall-survival-results-from-duo-o-in-non-tbrca-mutated-advanced-ovarian-cancer/")], tags=["Figures from a secondary report"])

KEYLYNK = E("KEYLYNK-001 / ENGOT-ov43 / GOG-3036 (international; NCT03740165)", "chemotherapy-pembrolizumab then pembrolizumab-olaparib, vs chemotherapy-pembrolizumab then pembrolizumab, vs chemotherapy alone, untreated stage III-IV epithelial ovarian cancer without a BRCA1/2 mutation; bevacizumab allowed", [
    "Randomised double-blind phase III; 1367 patients (455 / 458 / 454), about half with PD-L1 CPS 10 or more, about 45% given bevacizumab. Pembrolizumab every 3 weeks for up to 35 cycles; olaparib for up to 2 years. Primary endpoint: investigator-assessed PFS, CPS 10 or more, then all patients.",
    "Lancet Oncol 2026 (volume and pages not read)." + sp(PL("Chemotherapy with or without pembrolizumab followed by maintenance pembrolizumab with or without olaparib as first-line treatment of patients with advanced BRCA non-mutated epithelial ovarian cancer (ENGOT-OV43/GOG-3036/KEYLYNK-001)", "Vergote", 2026, doi="10.1016/S1470-2045(26)00223-8")),
    ("Pembrolizumab-olaparib vs control:", [
        "PFS, interim analysis, median follow-up 30.1 months: CPS 10 or more 23.7 vs 15.2 months, HR 0.63 (95% CI 0.49-0.80), p&lt;0.0001; all patients 22.1 vs 14.6 months, HR 0.68 (0.58-0.81), p&lt;0.0001.",
        "PFS, final analysis, 49.6 months: CPS 10 or more 23.9 vs 15.2 months, HR 0.66 (0.53-0.83); all patients 22.2 vs 14.6 months, HR 0.71.",
        "OS, final analysis: all patients 47.7 vs 47.1 months, HR 1.04; CPS 10 or more 50.2 vs 51.6 months, HR 0.98.",
    ]),
    "Pembrolizumab alone vs control: PFS, CPS 10 or more, 17.3 vs 15.2 months, HR 0.95 (0.77-1.19), p=0.33; OS, all patients, 44.2 vs 47.1 months.",
    "Toxicity (same order as the arms): grade 3 or higher treatment-related events 66% / 56% / 51%; serious events 24% / 21% / 9%; treatment-related deaths 4 / 1 / not read.",
    "Conclusion: pembrolizumab-olaparib prolonged PFS but neither regimen improved OS; the trial could not show how much pembrolizumab added to olaparib.",
], read=[("ASCO Post (2026)", "https://ascopost.com/articles/2026/10-october/pembrolizumabolaparib-strategy-in-brca-nonmutated-advanced-ovarian-cancer/"), ("ASCO Post (2025)", "https://ascopost.com/articles/2025/04-april/combination-therapy-for-newly-diagnosed-brca-nonmutated-advanced-epithelial-ovarian-cancer/"), ("OncLive (2025; patients per arm and one CI)", "https://www.onclive.com/view/pembrolizumab-plus-olaparib-improves-pfs-in-brca-wild-type-ovarian-cancer"), ("European Medical Journal", "https://www.emjreviews.com/oncology/news/pembrolizumab-olaparib-delays-ovarian-cancer-progression/")], tags=["Figures from a secondary report"])

KNB96 = E("KEYNOTE-B96 / ENGOT-ov65 (international), final overall survival", "pembrolizumab vs placebo, each with weekly paclitaxel, bevacizumab allowed, platinum-resistant recurrent ovarian cancer", [
    "Randomised double-blind phase III, 1:1; 643 patients (322 vs 321), 187 sites in 25 countries, Dec 2021 - July 2023; 72% PD-L1 CPS 1 or more. Primary endpoint: investigator-assessed PFS; OS the key secondary endpoint.",
    C("Colombo N, et al", "Pembrolizumab plus weekly paclitaxel in platinum-resistant recurrent ovarian cancer (ENGOT-ov65/KEYNOTE-B96): a multicentre, randomised, double-blind, phase 3 study", "Lancet 2026;407(10538):1525-1537", "Colombo", 2026, doi="10.1016/S0140-6736(26)00602-1"),
    ("Outcomes (pembrolizumab vs placebo):", [
        "PFS (first interim analysis): CPS 1 or more, median 8.3 vs 7.2 months, HR 0.72 (95% CI 0.58-0.89), p=0.0014; all patients 8.3 vs 6.4 months, HR 0.70 (0.58-0.84), p&lt;0.0001.",
        "OS: CPS 1 or more (second interim analysis) 18.2 vs 14.0 months, HR 0.76 (0.61-0.94), p=0.0053; all patients (final analysis) 17.7 vs 14.0 months, HR 0.82 (0.69-0.97), p=0.011.",
    ]),
    "Toxicity: grade 3 or higher treatment-related events 68% vs 55%; treatment-related deaths 4 (1%) vs 5 (2%).",
    "Conclusion: pembrolizumab with weekly paclitaxel improved PFS and OS; reported as the first phase III immunotherapy trial with an OS gain in this setting.",
], read=[("University of Turin repository", "https://iris.unito.it/handle/2318/2137590"), ("ASCO Post", "https://ascopost.com/articles/2025/12-december/pembrolizumab-plus-weekly-paclitaxel-improves-survival-outcomes-in-platinum-resistant-recurrent-ovarian-cancer/")], tags=["Abstract only"])

JAVELIN200 = E("JAVELIN Ovarian 200 (international; NCT02580058)", "avelumab plus pegylated liposomal doxorubicin (PLD) vs PLD vs avelumab, platinum-resistant or -refractory ovarian cancer", [
    "Randomised open-label phase III, 1:1:1; 566 patients (188 / 190 / 188), 149 sites in 24 countries. Co-primary endpoints: PFS by blinded independent central review and OS.",
    C("Pujade-Lauraine E, Fujiwara K, Ledermann JA, et al", "Avelumab alone or in combination with chemotherapy versus chemotherapy alone in platinum-resistant or platinum-refractory ovarian cancer (JAVELIN Ovarian 200): an open-label, three-arm, randomised, phase 3 study", "Lancet Oncol 2021;22(7):1034-1046", "Pujade-Lauraine", 2021, pmid=34143970, doi="10.1016/S1470-2045(21)00216-3"),
    ("Outcomes (combination / PLD / avelumab):", [
        "PFS median 3.7 / 3.5 / 1.9 months; vs PLD: combination HR 0.78 (repeated 93.1% CI 0.59-1.24), one-sided p=0.030; avelumab HR 1.68 (1.32-2.60), p&gt;0.99.",
        "OS median 15.7 / 13.1 / 11.8 months; combination HR 0.89 (repeated 88.85% CI 0.74-1.24), one-sided p=0.21; avelumab HR 1.14 (0.95-1.58), p=0.83.",
    ]),
    "Toxicity: serious treatment-related events 18% / 11% / 7%; grade 3 or higher hand-foot syndrome 10% / 5% / 0%.",
    "Conclusion: neither avelumab with PLD nor avelumab alone improved PFS or OS over PLD.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/s1470-2045-21-00216-3"), ("UCL Discovery (citation)", "https://discovery-pp.ucl.ac.uk/id/eprint/10130250")], tags=["Abstract only"])

AGO229 = E("AGO-OVAR 2.29 / ENGOT-ov34 (Europe; NCT03353831), final results", "atezolizumab vs placebo, each with bevacizumab and weekly paclitaxel or pegylated liposomal doxorubicin (PLD), first or second relapse within 6 months of platinum, or third relapse", [
    "Randomised double-blind phase III, 1:1; 574 patients (285 vs 289), Sept 2018 - July 2022; 72% had earlier bevacizumab, 26% PD-L1 positive, 54% received paclitaxel. Atezolizumab 840 mg every 2 weeks for up to 2 years. Co-primary endpoints: OS and PFS.",
    "Harter P, Hasenburg A, et al. J Clin Oncol, online Dec 2025 (volume and pages not read)." + sp(PL("Atezolizumab With Bevacizumab and Nonplatinum Chemotherapy for Recurrent Ovarian Cancer: Final Results From the Placebo-Controlled AGO-OVAR 2.29/ENGOT-ov34 Phase III Trial", "Harter", 2025, pmid=41337696, doi="10.1200/JCO-25-01210")),
    ("Outcomes (atezolizumab vs placebo), median follow-up 26.9 months:", [
        "OS median 14.2 vs 13.0 months, HR 0.83 (95% CI 0.68-1.01), p=0.06; 2-year OS 31% vs 23%; similar whatever the PD-L1 status; post hoc: with paclitaxel HR 0.75 (0.57-0.98), after earlier bevacizumab HR 0.74 (0.59-0.93).",
        "PFS median 6.4 vs 6.7 months, HR 0.87 (0.73-1.04), p=0.12. Response 39.6% vs 43.5%.",
    ]),
    "Toxicity: grade 3 or higher events 72% vs 69%.",
    "Conclusion: atezolizumab did not significantly improve OS or PFS.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/jco-25-01210"), ("ASCO Post", "https://ascopost.com/articles/2026/01-january/atezolizumab-vs-placebo-with-bevacizumab-and-nonplatinum-chemotherapy-for-recurrent-ovarian-cancer/"), ("OncLive (ASCO 2024)", "https://onclive.com/view/addition-of-atezolizumab-to-chemotherapy-and-bevacizumab-does-not-yield-benefit-in-ovarian-cancer")], tags=["Abstract only"])

NINJA = E("NINJA (Japan)", "nivolumab vs gemcitabine or pegylated liposomal doxorubicin, platinum-resistant ovarian cancer", [
    "Randomised open-label phase III, 1:1; 316 patients (157 vs 159), 35 centres, Oct 2015 - Dec 2017. Primary endpoint: OS.",
    C("Hamanishi J, et al", "Nivolumab Versus Gemcitabine or Pegylated Liposomal Doxorubicin for Patients With Platinum-Resistant Ovarian Cancer: Open-Label, Randomized Trial in Japan (NINJA)", "J Clin Oncol 2021;39(33):3671-3681", "Hamanishi", 2021, pmid=34473544, doi="10.1200/JCO.21.00334"),
    ("Outcomes (nivolumab vs chemotherapy):", [
        "OS median 10.1 vs 12.1 months, HR 1.0 (95% CI 0.8-1.3), p=0.808.",
        "PFS median 2.0 vs 3.8 months, HR 1.5 (1.2-1.9), p=0.002, favouring chemotherapy. Response 7.6% vs 13.2%.",
    ]),
    "Toxicity: grade 3-4 treatment-related events 10.9% vs 65.2%.",
    "Conclusion: nivolumab was well tolerated but did not improve OS, and PFS was worse.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8601279")])

ATALANTE = E("ATALANTE / ENGOT-ov29 (Europe and Israel; NCT02891824), final overall survival", "atezolizumab vs placebo, each with platinum chemotherapy and bevacizumab, relapse more than 6 months after platinum", [
    "Randomised double-blind phase III, 2:1; 614 patients (410 vs 204), Sept 2016 - Oct 2019; about 38% PD-L1 positive. Co-primary endpoints: PFS in all and in PD-L1-positive patients.",
    C("Kurtz JE, Pujade-Lauraine E, Oaknin A, et al", "Atezolizumab Combined With Bevacizumab and Platinum-Based Therapy for Platinum-Sensitive Ovarian Cancer: Placebo-Controlled Randomized Phase III ATALANTE/ENGOT-ov29 Trial", "J Clin Oncol 2023;41(30):4768-4778", "Kurtz", 2023, pmid=37643382, doi="10.1200/JCO.23.00529") + " Final OS: ESMO Congress 2024, abstract 712MO.",
    ("Outcomes (atezolizumab vs placebo):", [
        "PFS, all patients: median 13.5 vs 11.3 months, HR 0.83 (95% CI 0.69-0.99), p=0.041 (threshold 0.025, not met); PD-L1 positive 15.2 vs 13.1 months, HR 0.86 (0.63-1.16), p=0.30.",
        "Final OS, exploratory, median follow-up 60.1 months: 35.8 vs 30.6 months, HR 0.79 (0.65-0.96); 5-year OS 27% vs 17%. PD-L1 positive 43.0 vs 33.7 months, HR 0.84 (0.60-1.17).",
    ]),
    "Toxicity: grade 3 or higher events 88% vs 87%; grade 3 or higher immune-related events 13% vs 8%.",
    "Conclusion: the PFS objectives were not met; in the exploratory 5-year analysis median OS was over 5 months longer, and PD-L1 did not predict benefit.",
], read=[("PMC full text (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10602539"), ("ESMO 2024 abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/final-overall-survival-os-from-the-phase-iii-atalante-engot-ov29-trial-evaluating-atezolizumab-atz-versus-placebo-with-standard-chemotherapy-c")])

ANITA = E("ANITA / ENGOT-Ov41 / GEICO 69-O (international; NCT03598270)", "atezolizumab vs placebo, each with a carboplatin doublet then niraparib maintenance, relapse more than 6 months after platinum", [
    "Randomised double-blind phase III, 1:1; 417 patients (208 vs 209), Nov 2018 - Jan 2022; 15% BRCA-mutated, 36% PD-L1 positive, 53% with earlier bevacizumab. Primary endpoint: investigator-assessed PFS.",
    "Gonzalez-Martin A, et al. J Clin Oncol 2024 (volume and pages not read)." + sp(PL("Atezolizumab Combined With Platinum and Maintenance Niraparib for Recurrent Ovarian Cancer With a Platinum-Free Interval >6 Months: ENGOT-OV41/GEICO 69-O/ANITA Phase III Trial", "Gonzalez-Martin", 2024, pmid=39292975, doi="10.1200/JCO.24.00668")),
    ("Outcomes (atezolizumab vs placebo), median follow-up 28.6 months:", [
        "PFS median 11.2 vs 10.1 months, HR 0.89 (95% CI 0.71-1.10), p=0.28; from the start of maintenance 6.7 vs 5.3 months, HR 0.80 (0.62-1.03). Response 45% vs 43%. OS not read.",
    ]),
    "Toxicity: grade 3 or higher treatment-related events 65% vs 63%; serious events 37% vs 30%.",
    "Conclusion: atezolizumab did not significantly improve PFS or response.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/jco-24-00668"), ("ASCO Post", "https://ascopost.com/articles/2024/10-october/atezolizumab-plus-platinum-doublet-and-maintenance-niraparib-for-late-relapsing-recurrent-ovarian-cancer/")], tags=["Abstract only"])

JPARP = E("JAVELIN Ovarian PARP 100 (international; NCT03642132), stopped early, no efficacy results", "chemotherapy-avelumab then avelumab-talazoparib vs chemotherapy then talazoparib vs chemotherapy-bevacizumab then bevacizumab, untreated advanced ovarian cancer", [
    "Randomised phase III; 79 patients (32 / 13 / 34), about 11% of the plan. Accrual was stopped on 19 March 2019. No formal efficacy analysis was made and no PFS figures were reported.",
], read=[("EU Clinical Trials Register, results", "https://www.clinicaltrialsregister.eu/ctr-search/trial/2017-004456-30/results")])

MA_ICI = E("Meta-analysis, 10 RCTs, 7847 patients (Vida 2026)", "anti-PD-1 or PD-L1 treatment vs control, advanced ovarian cancer, all lines", [
    "Random-effects meta-analysis of randomised trials, searches to 1 July 2025 (before the KEYNOTE-B96 results).",
    "Vida R, Bartoletti M, Montico M, et al. Cancer Treat Rev 2026 (volume and pages not read)." + sp(PL("Immunotherapy with anti-PD-1 or PD-L1 in advanced ovarian cancer: A meta-analysis of randomized trials", "Vida", 2026, doi="10.1016/j.ctrv.2026.103094")),
    "Outcomes: PFS HR 0.98 (95% CI 0.85-1.12); pooled OS not read.",
    "Conclusion: adding an anti-PD-1 or PD-L1 antibody has not led to significant improvement.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-ctrv-2026-103094")], tags=["Abstract only"])

ARIEL4 = E("ARIEL4 (international), final overall survival", "rucaparib vs chemotherapy as treatment, relapsed ovarian cancer with a BRCA1/2 mutation", [
    "Randomised open-label phase III, 2:1; 349 patients (233 vs 116), 12 countries, March 2017 - Sept 2020. Rucaparib 600 mg twice daily; control weekly paclitaxel if platinum-resistant or partially sensitive, platinum-based chemotherapy if fully sensitive. Primary endpoint: investigator-assessed PFS. Cross-over to rucaparib allowed.",
    "Kristeleit R, Lisyanskaya A, Fedenko A, et al. Lancet Oncol 2022;23:465-478." + sp(PL("Rucaparib versus standard-of-care chemotherapy in patients with relapsed ovarian cancer and a deleterious BRCA1 or BRCA2 mutation (ARIEL4)", "Kristeleit", 2022)),
    "Final OS report: Oza AM, et al. Lancet Oncol 2025 (volume and pages not read)." + sp(PL("Rucaparib versus chemotherapy for treatment of relapsed ovarian cancer with deleterious BRCA1 or BRCA2 mutation (ARIEL4): final results of an international, open-label, randomised, phase 3 trial", "Oza", 2025, doi="10.1016/S1470-2045(24)00674-0")),
    ("Outcomes (rucaparib vs chemotherapy):", [
        "PFS, median follow-up 25.0 months: all patients 7.4 vs 5.7 months, HR 0.67 (95% CI 0.52-0.86), p=0.0017; with a BRCA reversion mutation (23 patients) 2.9 vs 5.5 months, HR 2.77 (0.99-7.76). Response 40% vs 32%, p=0.13.",
        "Final OS, median follow-up 41.2 months: 19.4 vs 25.4 months, HR 1.3 (1.0-1.7), p=0.047, that is, shorter with rucaparib. 80 of 116 control patients (69%) crossed over to rucaparib.",
    ]),
    "Toxicity (final): grade 3-4 anaemia 25% vs 6%; serious events 28% vs 12%.",
    "Conclusion: better PFS but shorter OS with rucaparib than with chemotherapy; high cross-over complicates the reading of OS.",
], read=[("ASCO Post (2022)", "https://ascopost.com/articles/2022/06-june/rucaparib-improves-progression-free-survival-vs-chemotherapy-in-relapsed-ovarian-cancer-with-brca12-mutations/"), ("ASCO Post (final OS, 2025)", "https://ascopost.com/articles/2025/02-february/ariel4-rucaparib-vs-chemotherapy-for-relapsed-ovarian-cancer-with-deleterious-brca1-or-brca2-mutations/")], tags=["Figures from a secondary report"])

AVANOVA2 = E("NSGO-AVANOVA2 / ENGOT-ov24 (Nordic-led; NCT02354131), final survival analysis", "niraparib plus bevacizumab vs niraparib as treatment without chemotherapy, platinum-sensitive recurrence", [
    "Randomised open-label phase II; 97 patients (49 vs 48). Primary endpoint: PFS; not powered for OS.",
    "Mirza MR, Nyvang GB, Lund B, et al. ASCO Annual Meeting 2020, abstract 6012.",
    ("Outcomes (combination vs niraparib), median follow-up 24.7 months:", [
        "PFS median 12.5 vs 5.5 months, adjusted HR 0.34 (95% CI 0.21-0.55), p&lt;0.0001; HRD-positive HR 0.41 (0.23-0.76), HRD-negative HR 0.40 (0.20-0.79).",
        "OS (52% maturity) 29.4 vs 27.8 months, HR 0.77 (0.42-1.41).",
    ]),
    "Toxicity: grade 3-4 hypertension 22.9% vs 0%.",
    "Conclusion: longer PFS with the combination whatever the HRD status; no significant OS difference.",
], read=[("ASCO Post", "https://ascopost.com/articles/2020/07-july/final-analysis-of-phase-ii-trial-in-recurrent-platinum-sensitive-ovarian-cancer/")], tags=["Randomised phase II", "Congress report only"])

BAROCCO = E("BAROCCO (Italy; NCT03314740)", "cediranib-olaparib, continuous or intermittent, vs weekly paclitaxel, platinum-resistant high-grade ovarian cancer", [
    "Randomised phase II; 123 patients in three arms. Olaparib 300 mg twice daily with cediranib 20 mg daily or 5 days a week; paclitaxel 80 mg/m2 weekly. Primary endpoint: PFS.",
    "Colombo N, Biagioli E, et al. Gynecol Oncol 2022 (volume and pages not read)." + sp(PL("Randomized phase II trial of weekly paclitaxel vs. cediranib-olaparib (continuous or intermittent schedule) in platinum-resistant high-grade epithelial ovarian cancer", "Colombo", 2022, pmid=35063281, doi="10.1016/j.ygyno.2022.01.015")),
    "Outcomes (continuous / intermittent / paclitaxel): PFS median 5.6 / 3.8 / 3.1 months; vs paclitaxel HR 0.76 (90% CI 0.50-1.14), p=0.265, and HR 1.03 (0.68-1.55), p=0.904.",
    "Toxicity: stopped for adverse events 20% / 5% / 15%; grade 3 or higher anaemia and diarrhoea only with cediranib-olaparib.",
    "Conclusion: neither schedule improved PFS over weekly paclitaxel.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-ygyno-2022-01-015")], tags=["Randomised phase II", "Abstract only"])

GY009 = E("NRG-GY009 (USA; NCT02839707), exploratory biomarker report", "pegylated liposomal doxorubicin (PLD) plus bevacizumab and atezolizumab, vs PLD-atezolizumab, vs PLD-bevacizumab, platinum-resistant ovarian cancer", [
    "Randomised phase II/III; 444 patients, tissue available from 131 / 105 / 134. The primary PFS and OS results could not be found or read.",
    "O'Cearbhaill R, Zamarin D, Sill M, et al. IGCS 2024; Int J Gynecol Cancer 2024;34(Suppl 3):A10." + sp(a("https://doi.org/10.1136/ijgc-2024-IGCS.10", "doi:10.1136/ijgc-2024-IGCS.10")),
    "Outcomes (triplet vs PLD-bevacizumab), exploratory subgroups: PD-L1 below 1%, PFS HR 0.55 (95% CI 0.39-0.78) and OS HR 0.66 (0.46-0.94); PD-L1 1% or more, no significant difference.",
    "Conclusion: PD-L1 was an unreliable marker for atezolizumab benefit in this setting; hypothesis-generating only.",
], read=[("University of Iowa record", "https://iro.uiowa.edu/esploro/outputs/abstract/LB0051605-Randomized-phase-IIIII-study-of/9984759889002771")], tags=["Congress report only"])

COCH_PARP = E("Cochrane review: PARP inhibitors (CD007929), 2022 version and November 2026 update", "PARP inhibitors vs placebo or chemotherapy, advanced epithelial ovarian cancer", [
    "2022: Tattersall A, Ryan N, Wiggans AJ, et al. Cochrane Database Syst Rev 2022;(2):CD007929; 15 trials, 6109 patients." + sp(PL("Poly(ADP-ribose) polymerase (PARP) inhibitors for the treatment of ovarian cancer", "Tattersall", 2022, doi="10.1002/14651858.CD007929.pub4")),
    "2026: El-Shakankery KH, Shawky M, Grainger T, et al. Cochrane Database Syst Rev 2026, Issue 11, CD007929; 24 trials, 8961 patients, searches to 2 Dec 2025." + sp(PL("Poly (ADP-ribose) polymerase inhibitors (PARPi) for treating advanced epithelial ovarian cancer", "El-Shakankery", 2026, doi="10.1002/14651858.CD007929.pub5")),
    ("2022 pooled figures:", [
        "First-line maintenance vs placebo: OS HR 0.81 (95% CI 0.59-1.13), PFS HR 0.42 (0.19-0.92), severe adverse events RR 2.87 (1.65-4.99).",
        "Maintenance in platinum-sensitive recurrence: OS HR 0.88 (0.65-1.20), PFS HR 0.34 (0.28-0.42), severe adverse events RR 2.62 (1.85-3.72).",
        "Instead of chemotherapy in platinum-sensitive recurrence: OS HR 0.95 (0.62-1.47), PFS HR 0.88 (0.56-1.38).",
    ]),
    ("2026 update, plain-language summary (PARP inhibitor vs placebo or chemotherapy; new pooled HRs not read):", [
        "First-line maintenance: may slightly increase survival, alive at 5 years 50% vs 42%; free of progression at 12 months 48% vs 24%.",
        "Maintenance in platinum-sensitive recurrence: probably slightly increases survival, alive at 48 months 44% vs 38%; free of progression at 12 months 37% vs 6%.",
        "Instead of chemotherapy: little or no survival difference in platinum-sensitive recurrence; shorter survival in platinum-resistant recurrence. More severe side effects with maintenance in both settings.",
    ]),
], read=[("PMC full text (2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8848772"), ("Cochrane summary (2026)", "https://www.cochrane.org/evidence/CD007929_do-women-ovarian-cancer-live-longer-if-poly-adp-ribose-polymerase-inhibitors-parpi-are-used-their")])

MA_PARP1L = E("Meta-analysis, first-line PARP inhibitor maintenance, 7 RCTs, 4013 patients (2025)", "PARP inhibitor maintenance vs control, by molecular subgroup", [
    "Petousis S, Zwimpfer TA, et al. JAMA Netw Open 2025 (volume, pages and DOI not read).",
    "Outcomes: PFS HR 0.57 (95% CI 0.46-0.70) overall; BRCA-mutated 0.40 (0.35-0.45); BRCA wild-type 0.62 (0.44-0.86); HRD 0.44 (0.39-0.50); no PFS benefit in homologous recombination proficient disease. OS: no significant benefit in any subgroup (HRs not read).",
    "Conclusion: PFS gain in most subgroups without an OS gain so far; the authors advise individual decisions.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/11-november/advanced-epithelial-ovarian-cancer-first-line-parp-inhibitor-maintenance-therapy-and-survival/")], tags=["Figures from a secondary report"])

MDSAML = E("MDS and AML after PARP inhibitors in routine care (England, 2025)", "chemotherapy with vs without PARP inhibitor maintenance", [
    "Retrospective national cohort; 11,531 patients (1529 with and 10,002 without a PARP inhibitor).",
    "Steventon L, Nicum S, Chambers P, et al. Eur J Cancer 2025;222 (article number not read)." + sp(PL("Risk of secondary myelodysplastic syndromes and acute myeloid leukaemia following poly(ADP-ribose) polymerase inhibitor treatment for advanced-stage recurrent ovarian cancer: A retrospective cohort study in England", "Steventon", 2025, doi="10.1016/j.ejca.2025.115472")),
    "Outcomes: MDS or AML in 5 (0.3%) vs 10 (0.1%); relative risk 2.97 (95% CI 1.02-8.68), p=0.046. The authors compare this with an incidence of 0.73% in a meta-analysis of trials.",
    "Conclusion: a higher relative but low absolute risk. Trial figures are given with each trial above.",
], read=[("University of Oxford record", "https://www.ctsu.ox.ac.uk/publications/2120589/modal")], tags=["Retrospective series", "Abstract only"])

REGUL = E("Regulatory restrictions in recurrent disease, 2022-2023", "why several indications no longer apply", [
    "FDA authors (J Clin Oncol, online May 2025): four randomised trials showed a potentially harmful effect on OS. In 2022-2023 the indications for olaparib, niraparib and rucaparib as treatment of heavily pretreated BRCA-mutated or HRD-positive disease were withdrawn, and maintenance indications in recurrent disease were narrowed to patients with a BRCA mutation." + sp(a("https://doi.org/10.1200/JCO-24-02834", "doi:10.1200/JCO-24-02834")),
    "Olaparib after three or more chemotherapy lines: withdrawn in the USA (company notice of 26 Aug 2022) after the SOLO3 subgroup analysis. Niraparib after three or more lines, HRD-positive: withdrawn (14 Sept 2022). Rucaparib as treatment after two or more lines: withdrawn in the USA (June 2022) and restricted by the European Medicines Agency (July 2022) after the ARIEL4 OS result.",
    "Current labels differ between countries and were not checked for this entry.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/jco-24-02834"), ("OncLive (2022)", "https://onclive.com/view/physicians-lose-access-to-3-parp-inhibitors-for-heavily-pretreated-brca-mutated-advanced-ovarian-cancer")])

ONGOING = E("Trials without results", "is bevacizumab needed with a first-line PARP inhibitor?", [
    "AGO-OVAR 28 / ENGOT-ov57 (NCT05009082), phase III, 970 patients planned: chemotherapy then niraparib, with or without bevacizumab. Enrolling in the registry copy read; no results found.",
    "NIRVANA-1 (NCT05183984), 390 patients planned, listed as phase II: the same question after complete surgery (niraparib for 2 years, with or without bevacizumab for 15 months). Enrolling in the registry copy read; no results found.",
    "MITO25 (NCT03462212), randomised, phase II by its ESMO 2022 title: carboplatin-paclitaxel-bevacizumab, with rucaparib and bevacizumab, or with rucaparib, chosen by HRD status. No results found; registry not readable.",
], read=[("Registry copy, AGO-OVAR 28", "https://ctv.veeva.com/study/niraparib-vs-niraparib-plus-bevacizumab-in-patients-with-platinum-taxane-based-chemotherapy-in-advan"), ("Registry copy, NIRVANA-1", "https://ctv.veeva.com/study/niraparib-with-bevacizumab-after-complete-cytoreduction-in-patients-with-ovarian-cancer"), ("ESMO Gynae 2022 title, MITO25", "https://oncologypro.esmo.org/meeting-resources/esmo-gynaecological-cancers-congress-2022/a-randomized-molecular-driven-phase-ii-trial-of-carboplatin-paclitaxel-bev-vs-carboplatin-paclitaxel-bev-rucaparib-vs-carboplatin-paclitaxel-rucap")], tags=["No results yet"])

# ============================================================== boxes

BOXES = [
    (P, "after:Chemotherapy", "PARP inhibitors, first line (added December 2026)", "",
     [SOLO1, PAOLA1, PRIMA, PRIME, ATHENA_MONO, VELIA, FLAMES, FZOCUS1, ATHENA_COMBO]),
    (P, "after:Chemotherapy", "PARP inhibitors, recurrent disease (added December 2026)", "",
     [SOLO2, STUDY19, NOVA, ARIEL3, NORA, FZOCUS2, OREO, SOLO3, ARIEL4, GY004, AVANOVA2, GY005, BAROCCO]),
    (P, "after:Chemotherapy", "Immunotherapy, first line (added December 2026)", "",
     [JAVELIN100, IMAGYN, FIRST, DUOO, KEYLYNK, JPARP]),  # IO1
    (P, "after:Chemotherapy", "Immunotherapy, recurrent disease (added December 2026)", "",
     [KNB96, JAVELIN200, AGO229, NINJA, ATALANTE, ANITA, MA_ICI, GY009]),  # IO2
    (P, "after:Chemotherapy", "PARP inhibitors: meta-analyses, safety, restrictions and ongoing trials (added December 2026)", "",
     [COCH_PARP, MA_PARP1L, MDSAML, REGUL, ONGOING]),  # PMA
]
NAMES = {P: ["SOLO1", "PAOLA-1", "PRIMA", "PRIME", "ATHENA-MONO", "VELIA", "FLAMES", "FZOCUS-1", "SOLO2", "Study 19", "NOVA", "ARIEL3", "NORA", "FZOCUS-2", "ATHENA-COMBO", "SOLO3", "OReO", "NRG-GY004", "NRG-GY005", "JAVELIN Ovarian 100", "IMagyn050", "FIRST/ENGOT-ov44", "DUO-O (final OS)", "KEYLYNK-001", "KEYNOTE-B96 (final OS)", "JAVELIN Ovarian 200", "AGO-OVAR 2.29", "NINJA", "ATALANTE (final OS)", "ANITA", "ARIEL4 (final OS)", "NSGO-AVANOVA2", "BAROCCO", "NRG-GY009 (exploratory)"]}
UNREADABLE = [
    "NRG-GY009: primary PFS and OS results not found; only an exploratory biomarker abstract (IGCS 2024) read",
    "KEYLYNK-001: Lancet Oncol 2026 paper not read, figures from ASCO Post and EMJ (the two name different lead authors, so none is given); no CIs for OS",
    "DUO-O: final OS only as a congress report (ESMO 2025, via OncLive); lead author of the Ann Oncol paper not read",
    "ANITA: no OS figures found; ATALANTE final OS as a congress abstract only; J Clin Oncol OA-26-00030 (turned up in ATALANTE searches) blocked, content unknown",
    "Cochrane CD007929.pub5 (Nov 2026): new pooled HRs not read, as the abstract on the summary page repeats the 2022 figures",
    "First-line PARP meta-analysis (JAMA Netw Open 2025): OS HRs not read",
    "PARP restrictions: from an FDA-authored abstract and OncLive, not from the labels or the EMA page",
]
NO_RESULTS = [
    "AGO-OVAR 28 / ENGOT-ov57 (NCT05009082): niraparib with or without bevacizumab, first line, phase III, 970 planned, enrolling (registry copy at ctv.veeva.com)",
    "NIRVANA-1 (NCT05183984): niraparib with or without bevacizumab after complete surgery, 390 planned, listed as phase II, enrolling (registry copy at ctv.veeva.com)",
    "MITO25 (NCT03462212): rucaparib and bevacizumab by HRD status, phase II by its ESMO 2022 title, registry not readable",
    "JAVELIN Ovarian PARP 100 (NCT03642132): stopped March 2019 after 79 patients, no efficacy analysis",
]
ERRORS = []
