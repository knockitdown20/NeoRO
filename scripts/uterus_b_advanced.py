"""Uterus update (December 2026), part B: locally advanced (stage III-IVA), advanced and recurrent endometrial
cancer -- chemoradiotherapy, chemotherapy, immunotherapy, targeted and hormonal therapy.

Every number was read at the sources listed in each entry's "Read at" line (25 December 2026); the reading notes
are in /mnt/project-files/neoro-notes/uterus/uterus_b_advanced.md. Merged by gen_uterus.py.
"""
from neoro_lib import E, HTML, a, wiki
from uterus_common import PL, sp

LA = "Endometrium/Locally_Advanced_Stage"
CC = "Endometrium/Clear_Cell"
REC = "Endometrium/Recurrence"
UPSC = "Endometrium/UPSC"

# ================================================================== LA: chemotherapy vs chemoradiotherapy

GOG258 = E("NRG/GOG-0258 (USA; NCT00942357) - full details", "cisplatin plus volume-directed radiotherapy then 4 cycles carboplatin/paclitaxel vs 6 cycles carboplatin/paclitaxel, stage III-IVA endometrial cancer", [
    "Update of the trial above: details from the 2019 full text and the 2025 survival paper. Randomised phase III; 813 patients randomised (chemoradiotherapy 407, chemotherapy 406), 736 eligible (370 and 366), accrual 29 June 2009 - 28 July 2014. FIGO 2009 stage III or IVA of any histology (residual disease 2 cm or less), or stage I-II serous or clear cell carcinoma with positive washings; carcinosarcoma excluded. Primary endpoint: relapse-free survival (RFS).",
    "Chemoradiotherapy: pelvic with or without para-aortic RT 45 Gy in 25 fractions with cisplatin 50 mg/m2 on days 1 and 29, then carboplatin AUC 5-6 plus paclitaxel 175 mg/m2 every 21 days for 4 cycles with G-CSF. Chemotherapy: carboplatin AUC 6 plus paclitaxel 175 mg/m2 every 21 days for 6 cycles. All planned treatment was completed by 75% vs 85%.",
    "Matei D, Filiaci V, Randall ME, et al. Adjuvant chemotherapy plus radiation for locally advanced endometrial cancer. N Engl J Med 2019;380(24):2317-2326. "
    + PL("Adjuvant Chemotherapy plus Radiation for Locally Advanced Endometrial Cancer", "Matei", 2019, pmid=31189035, doi="10.1056/NEJMoa1813181")
    + ". Matei DE, Enserro DM, Randall ME, et al. Long-term follow-up and overall survival in NRG258, a randomized phase III trial of chemoradiation versus chemotherapy for locally advanced endometrial carcinoma. J Clin Oncol 2025;43(9):1055-1060. "
    + PL("Long-Term Follow-Up and Overall Survival in NRG258", "Matei", 2025, pmid=39700442, doi="10.1200/JCO.24.01121") + ".",
    ("Outcomes (chemoradiotherapy vs chemotherapy):", [
        "5-year RFS 59% (95% CI 53-65) vs 58% (53-64); HR 0.90 (90% CI 0.74-1.10), one-sided p=0.20; median follow-up 47 months.",
        "5-year cumulative incidence: vaginal recurrence 2% vs 7%, HR 0.36 (95% CI 0.16-0.82); pelvic or para-aortic nodal recurrence 11% vs 20%, HR 0.43 (0.28-0.66); distant recurrence 27% vs 21%, HR 1.36 (1.00-1.86).",
        "OS, median follow-up 112 months: HR 1.05 (95% CI 0.82-1.34), p=0.72; deaths 134 vs 125; median not reached in either arm. No subgroup (stage, age, race, residual disease, histology, LVSI, BMI) had an OS benefit from chemoradiotherapy.",
    ]),
    "Toxicity (chemoradiotherapy vs chemotherapy): acute grade 3-5 58% vs 63%; grade 4 or higher 14% vs 30%; haematological grade 3-5 40% vs 52%; gastrointestinal grade 3-5 13% vs 4%; neurological grade 3-5 7% vs 5%. Two treatment-related deaths, both with chemotherapy alone. Late grade 4 or higher events 15 vs 11 patients.",
    "Conclusion: chemoradiotherapy lowered vaginal and nodal recurrence but did not lengthen RFS or OS compared with chemotherapy alone; distant recurrence was more frequent. The authors stress that completing chemotherapy matters for preventing distant relapse.",
], read=[("PMC full text (2019)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6948006"),
         ("Washington University abstract page (2025)", "https://profiles.wustl.edu/en/publications/long-term-follow-up-and-overall-survival-in-nrg258-a-randomized-p/"),
         ("The ASCO Post, January 2025", "https://ascopost.com/news/january-2025/long-term-follow-up-of-nrg258-trial-adjuvant-chemoradiation-vs-chemotherapy-in-locally-advanced-endometrial-carcinoma")])

GOG258QOL = E("NRG/GOG-0258 patient-reported outcomes", "chemoradiotherapy then chemotherapy vs chemotherapy alone", [
    "Quality-of-life report of the trial above; 681 of 736 eligible patients evaluable (332 vs 349); compliance 90% at 6 weeks, 87% at 18 weeks, 78% at 70 weeks.",
    "Matulonis UA, Huang HQ, Filiaci VL, et al. Patient reported outcomes for cisplatin and radiation followed by carboplatin/paclitaxel versus carboplatin/paclitaxel for locally advanced endometrial carcinoma: an NRG Oncology study. Gynecol Oncol 2022;164(2):428-436. "
    + PL("Patient reported outcomes for cisplatin and radiation followed by carboplatin/paclitaxel versus carboplatin/paclitaxel for locally advanced endometrial carcinoma: An NRG oncology study", "Matulonis", 2022, doi="10.1016/j.ygyno.2021.11.021") + ".",
    ("Outcomes (chemoradiotherapy compared with chemotherapy):", [
        "FACT-En Trial Outcome Index (0-120, minimally important difference 6): 5.2 points lower at 18 weeks (97.5% CI 2.7-7.8, p less than 0.001) and 3.4 points lower at 1 year (0.7-6.2, p=0.022).",
        "Neurotoxicity score (0-16, clinically important difference 1.2): 2.0 points worse with chemotherapy alone at 6 weeks (97.5% CI 1.4-2.6, p less than 0.001); no difference at 18 and 70 weeks. About 30% of patients still had marked tingling or numbness at 1 year.",
        "Gastrointestinal symptoms were worse with chemoradiotherapy (treatment-by-time p=0.023).",
    ]),
    "Conclusion: chemoradiotherapy gave statistically significant but modest losses in quality of life (below the minimally important difference) and more bowel symptoms; chemotherapy alone gave more early neuropathy.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9019849"),
         ("University of Kentucky record (citation)", "https://scholars.uky.edu/en/publications/patient-reported-outcomes-for-cisplatin-and-radiation-followed-by/")])

# ================================================================== LA: sequencing

GOG184 = E("GOG-0184 (USA)", "cisplatin/doxorubicin vs cisplatin/doxorubicin/paclitaxel, both after surgery and volume-directed radiotherapy, stage III-IV", [
    "Randomised phase III, mentioned in the Overview above without results. 659 patients registered, 552 eligible (CD 270, CDP 282); residual disease 2 cm or less; stage IV patients no longer entered after June 2003. Primary endpoint: recurrence-free survival.",
    "RT first in both arms: pelvis 50.4 Gy in 1.8 Gy fractions, extended-field para-aortic RT 43.5 Gy in 1.5-1.8 Gy fractions when para-aortic nodes were positive or insufficiently sampled, optional vaginal boost. Then 6 cycles every 21 days: doxorubicin 45 mg/m2 plus cisplatin 50 mg/m2, with or without paclitaxel 160 mg/m2.",
    "Homesley HD, Filiaci V, Gibbons SK, et al. A randomized phase III trial in advanced endometrial carcinoma of surgery and volume directed radiation followed by cisplatin and doxorubicin with or without paclitaxel: a Gynecologic Oncology Group study. Gynecol Oncol 2009;112(3):543-552. "
    + PL("A randomized phase III trial in advanced endometrial carcinoma of surgery and volume directed radiation followed by cisplatin and doxorubicin with or without paclitaxel: A Gynecologic Oncology Group study", "Homesley", 2009, pmid=19108877)
    + ". Long-term report: Spirtos NM, Enserro D, Homesley HD, et al. Gynecol Oncol 2019;154(1):13-21. "
    + PL("The addition of paclitaxel to doxorubicin and cisplatin and volume-directed radiation does not improve overall survival (OS) or long-term recurrence-free survival (RFS) in advanced endometrial cancer (EC)", "Spirtos", 2019, pmid=31053405, doi="10.1016/j.ygyno.2019.03.240") + ".",
    ("Outcomes (with vs without paclitaxel):", [
        "3-year RFS 64% vs 62%; HR 0.90 (95% CI 0.69-1.17), one-tailed p=0.21; median follow-up 47 months.",
        "Gross residual disease subgroup: HR 0.50 (95% CI 0.26-0.92), test for heterogeneity p=0.076.",
        "Long-term report: OS HR 0.87 (95% CI 0.68-1.12), one-tailed p=0.14; RFS HR 0.88 (0.69-1.12), p=0.14.",
        "Exploratory, by extended-field RT: OS HR 1.15 (0.81-1.63) with and 0.65 (0.45-0.93) without extended-field RT, homogeneity p=0.027.",
    ]),
    "Toxicity (with vs without paclitaxel): grade 3-4 neutropenia 190/278 vs 122/261 patients; febrile neutropenia 14 vs 0; grade 3-4 sensory neuropathy 24 vs 5; late grade 3-5 bowel toxicity 26 vs 21. Three deaths from radiation-related small bowel obstruction.",
    "Conclusion: adding paclitaxel to cisplatin and doxorubicin after RT did not improve RFS or OS and increased toxicity, above all neurotoxicity.",
], read=[("PMC full text (2009)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4459781"), ("PMC full text (2019)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6852648")])

LUNCHBOX = E("Lunchbox trial (USA and Canada, 8 sites)", "chemoradiotherapy then chemotherapy (GOG-0258 regimen) vs sandwich chemotherapy-RT-chemotherapy, stage III-IVA or stage I-II serous/clear cell with positive cytology", [
    "Randomised phase III, stopped early for low accrual; 48 enrolled, 42 randomised patients analysed (22 vs 20). Primary endpoint: recurrence-free survival.",
    "Arm 1: RT with cisplatin 50 mg/m2 days 1 and 29, then carboplatin AUC 5-6 plus paclitaxel 175 mg/m2 every 21 days for 4 cycles. Arm 2: carboplatin AUC 6 plus paclitaxel 175 mg/m2 for 3 cycles, RT, then 3 more cycles. RT dose not given in the abstract.",
    "Barlin JN, Mahar B, Ata A, et al. Lunchbox trial: a randomized phase III trial of cisplatin and irradiation followed by carboplatin and paclitaxel versus sandwich therapy of carboplatin and paclitaxel followed by irradiation then carboplatin and paclitaxel for advanced endometrial carcinoma. Gynecol Oncol 2024;180:63-69. "
    + PL("Lunchbox trial: A randomized phase III trial of cisplatin and irradiation followed by carboplatin and paclitaxel versus sandwich therapy of carboplatin and paclitaxel followed by irradiation then carboplatin and paclitaxel for advanced endometrial carcinoma", "Barlin", 2024, doi="10.1016/j.ygyno.2023.11.012") + ".",
    ("Outcomes (chemoradiotherapy first vs sandwich), median follow-up 30.9 months:", [
        "3-year RFS 85.7% (95% CI 62-95) vs 73.4% (43-89), p=0.58.",
        "3-year OS 88.4% (95% CI 61-97) vs 80.9% (51-93), p=0.55.",
    ]),
    "Toxicity: tolerability and pattern of recurrence similar (figures not in the abstract).",
    "Conclusion: no difference between the two sequences, but the trial was underpowered.",
], read=[("ScienceDirect abstract", "https://www.sciencedirect.com/science/article/abs/pii/S0090825823015573")],
   tags=["Stopped early", "Abstract only"])

GALAAL = E("Galaal, Cochrane review 2014", "adjuvant chemotherapy vs radiotherapy, and two vs three drugs, after surgery for stage III-IV endometrial cancer", [
    "Systematic review of randomised trials: GOG-0122 and the stage III patients of the Italian trial above (Maggi) compared chemotherapy with RT (620 patients, 83% stage III); GOG-0184 (552 patients) compared cisplatin/doxorubicin with and without paclitaxel after RT.",
    "Galaal K, Al Moundhri M, Bryant A, Lopes AD. Adjuvant chemotherapy for advanced endometrial cancer. Cochrane Database Syst Rev 2014;(5):CD010681. "
    + PL("Adjuvant chemotherapy for advanced endometrial cancer", "Galaal", 2014, doi="10.1002/14651858.CD010681.pub2") + ".",
    ("Outcomes (chemotherapy vs RT):", [
        "OS HR 0.75 (95% CI 0.57-0.99), I2 22%; stage III 0.76 (0.57-1.02); stage IV (one trial) 0.68 (0.44-1.04).",
        "PFS HR 0.74 (95% CI 0.59-0.92), I2 0%; stage III 0.81 (0.63-1.05); stage IV 0.57 (0.38-0.86).",
        "Stopping because of toxicity: RR 5.73 (95% CI 2.45-13.36); treatment-related death RR 1.67 (0.55-5.00).",
    ]),
    "Conclusion: moderate-certainty evidence that chemotherapy lengthens survival by about 25% relative to RT alone in stage III-IV, with more adverse effects. Whether RT added to chemotherapy helps was left open (GOG-0258 has since addressed this).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6457820/")], tags=["Meta-analysis"])

# ================================================================== REC: first-line chemo-immunotherapy

GY018 = E("NRG-GY018 / KEYNOTE-868 (NCT03914612)", "carboplatin/paclitaxel plus pembrolizumab vs plus placebo, then maintenance, measurable stage III-IVA, stage IVB or recurrent endometrial cancer", [
    "Randomised, double-blind phase III with separate mismatch repair deficient (dMMR) and proficient (pMMR) cohorts; accrual July 2019 - December 2022; 816 patients in the 2023 paper (dMMR 225, pMMR 591), 810 in the 2025 paper. Primary endpoint: investigator-assessed PFS in each cohort. About 40% had had prior RT (dMMR cohort 42.7%, pMMR cohort 39.6%).",
    "Paclitaxel 175 mg/m2 plus carboplatin AUC 5 every 3 weeks for 6 cycles with pembrolizumab 200 mg or placebo, then pembrolizumab 400 mg or placebo every 6 weeks for up to 14 cycles.",
    "Eskander RN, Sill MW, Beffa L, et al. Pembrolizumab plus chemotherapy in advanced endometrial cancer. N Engl J Med 2023;388(23):2159-2170. "
    + PL("Pembrolizumab plus Chemotherapy in Advanced Endometrial Cancer", "Eskander", 2023, pmid=36972022, doi="10.1056/NEJMoa2302312")
    + ". Eskander RN, Sill MW, Beffa L, et al. Pembrolizumab plus chemotherapy in advanced or recurrent endometrial cancer: overall survival and exploratory analyses of the NRG GY018 phase 3 randomized trial. Nat Med 2025. "
    + PL("Pembrolizumab plus chemotherapy in advanced or recurrent endometrial cancer: overall survival and exploratory analyses of the NRG GY018 phase 3 randomized trial", "Eskander", 2025, pmid=40044930, doi="10.1038/s41591-025-03566-1")
    + ". Updated OS: Eskander RN, et al. ASCO 2026, abstract 5502. " + a("https://doi.org/10.1200/JCO.2026.44.16_suppl.5502", "doi:10.1200/JCO.2026.44.16_suppl.5502") + ".",
    ("PFS (pembrolizumab vs placebo):", [
        "dMMR, median follow-up 12 months: 12-month PFS 74% vs 38%; HR 0.30 (95% CI 0.19-0.48), p less than 0.001. Central review HR 0.45 (0.27-0.73).",
        "pMMR, median follow-up 7.9 months: median 13.1 vs 8.7 months; HR 0.54 (95% CI 0.41-0.71), p less than 0.001. Central review HR 0.64 (0.49-0.85).",
        "The benefit was also seen in patients with prior adjuvant chemotherapy or RT (hazard ratios are in the supplement, not read).",
    ]),
    ("OS (pembrolizumab vs placebo), ASCO 2026 update, data cut-off 14 April 2026:", [
        "dMMR, median follow-up about 49 months: 4-year OS 78.6% (95% CI 69.6-85.2) vs 60.4% (50.0-69.2); HR 0.56 (95% CI 0.34-0.92), nominal p=0.0124. At least 93% of control patients who had further treatment received a checkpoint inhibitor.",
        "pMMR, median follow-up 40.1 months: HR 0.86 (95% CI 0.69-1.08), not significant; median 44.4 (NRG Oncology news) or 46.9 months (OncoDaily) vs 35.1 months. The two reports also differ on later checkpoint inhibitor use in the control arm (at least 81% vs at least 57%).",
        "Earlier, immature analysis (Nat Med 2025): HR 0.55 (0.25-1.19) dMMR, 0.79 (0.53-1.17) pMMR.",
    ]),
    "Toxicity: grade 3 or higher adverse events 63.3% vs 47.2% (dMMR), 55.1% vs 45.3% (pMMR).",
    "Conclusion: pembrolizumab with chemotherapy lengthened PFS regardless of MMR status; with longer follow-up OS favours pembrolizumab in dMMR disease, and the difference in pMMR disease is not significant.",
], read=[("PMC full text (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10351614"),
         ("Providence Digital Commons abstract (2025)", "https://digitalcommons.providence.org/publications/10125"),
         ("NRG Oncology news (ASCO 2026)", "https://www.nrgoncology.org/Home/News/Post/addition-of-immunotherapy-continues-to-show-survival-benefit-in-prolonged-follow-up-in-nrg-oncology-trial-for-primary-advanced-stage-or-recurrent-endometrial-cancer/"),
         ("OncoDaily (ASCO 2026)", "https://oncodaily.com/trial-updates/nrg-gy018-trial-asco-2026")])

RUBY1 = E("RUBY part 1 (ENGOT-EN6-NSGO/GOG-3031; NCT03981796)", "carboplatin/paclitaxel plus dostarlimab then dostarlimab vs plus placebo then placebo, primary stage III-IV or first recurrent endometrial cancer", [
    "Randomised, double-blind phase III; 494 patients (dostarlimab 245, placebo 249); dMMR/MSI-H 118 (53 and 65). Dual primary endpoints: investigator-assessed PFS and OS.",
    "Dostarlimab 500 mg or placebo with carboplatin and paclitaxel every 3 weeks for 6 cycles, then dostarlimab 1000 mg or placebo every 6 weeks for up to 3 years.",
    "Mirza MR, Chase DM, Slomovitz BM, et al. Dostarlimab for primary advanced or recurrent endometrial cancer. N Engl J Med 2023;388(23):2145-2158. "
    + PL("Dostarlimab for Primary Advanced or Recurrent Endometrial Cancer", "Mirza", 2023, pmid=36972026, doi="10.1056/NEJMoa2216334")
    + ". Powell MA, Bjorge L, Willmott L, et al. Overall survival in patients with endometrial cancer treated with dostarlimab plus carboplatin-paclitaxel in the randomized ENGOT-EN6/GOG-3031/RUBY trial. Ann Oncol 2024;35(8):728-738. "
    + PL("Overall survival in patients with endometrial cancer treated with dostarlimab plus carboplatin-paclitaxel in the randomized ENGOT-EN6/GOG-3031/RUBY trial", "Powell", 2024, pmid=38866180, doi="10.1016/j.annonc.2024.05.546")
    + ". Powell MA, Roed H, Willmott LJ, et al. Four-year survival outcomes with dostarlimab plus chemotherapy in mismatch repair deficient/microsatellite instability-high primary advanced or recurrent endometrial cancer in the RUBY trial. Gynecol Oncol 2026 (online 29 May). "
    + PL("Four-year survival outcomes with dostarlimab plus chemotherapy in mismatch repair deficient/microsatellite instability-high primary advanced or recurrent endometrial cancer in the RUBY trial", "Powell", 2026, pmid=42215378, doi="10.1016/j.ygyno.2026.05.008") + ".",
    ("Outcomes (dostarlimab vs placebo):", [
        "PFS (2023): 2-year 61.4% vs 15.7% in dMMR/MSI-H, HR 0.28 (95% CI 0.16-0.50); 36.1% vs 18.1% in all patients, HR 0.64 (0.51-0.80); both p less than 0.001.",
        "OS, all patients (second interim analysis, 51% maturity): HR 0.69 (95% CI 0.54-0.89), p=0.0020.",
        "OS, pMMR/MSS: HR 0.79 (95% CI 0.60-1.04), nominal p=0.0493.",
        "dMMR/MSI-H, median follow-up 55.6 months: 4-year PFS 57.9% vs 15.7%, HR 0.30; 4-year OS 72.8% vs 40.3%, HR 0.34; median OS not reached vs 32.8 months. About 71% of placebo patients who had later anticancer treatment received immunotherapy.",
        "Mixture cure model (dMMR/MSI-H): estimated 4-year cure rate 54% (95% CI 35-72) with dostarlimab.",
    ]),
    "Toxicity: no new safety signals at 4 years; immune-related events mostly hypothyroidism, arthralgia and rash (rates not in the sources read).",
    "Conclusion: adding dostarlimab lengthened OS in the whole population; in dMMR/MSI-H disease PFS and OS curves flattened, which the authors read as a potential for cure.",
], read=[("Washington University record (2023)", "https://profiles.wustl.edu/en/publications/dostarlimab-for-primary-advanced-or-recurrent-endometrial-cancer/"),
         ("PubMed abstract (2024)", "https://pubmed.ncbi.nlm.nih.gov/38866180/"),
         ("University of Turin record (2026)", "https://iris.unito.it/handle/2318/2146130"),
         ("The ASCO Post, June 2026", "https://ascopost.com/issues/june-10-2026/four-year-ruby-data-support-curative-intent-with-dostarlimab-in-dmmrmsi-h-endometrial-cancer/")])

RUBY2 = E("RUBY part 2 (NCT03981796)", "chemotherapy plus dostarlimab then dostarlimab plus niraparib vs chemotherapy plus placebo then placebo", [
    "Randomised (2:1), placebo-controlled phase III; 291 patients (192 vs 99), the second part of the trial. Primary endpoint: PFS. There was no dostarlimab-only arm, so the effect of niraparib alone cannot be separated.",
    "Powell MA, Ghamande S, Hanker LC, et al. Poly(adenosine diphosphate-ribose) polymerase inhibitor maintenance therapy with niraparib in patients with primary advanced or recurrent endometrial cancer receiving dostarlimab plus chemotherapy. Int J Gynecol Cancer 2026;36(8):104774. "
    + PL("Poly(adenosine diphosphate-ribose) polymerase inhibitor maintenance therapy with niraparib in patients with primary advanced or recurrent endometrial cancer receiving dostarlimab plus chemotherapy", "Powell", 2026, pmid=42391799, doi="10.1016/j.ijgc.2026.104774") + ".",
    ("Outcomes (niraparib-dostarlimab vs control):", [
        "PFS, all patients, follow-up about 22 months: HR 0.60 (95% CI 0.43-0.82), p less than 0.001.",
        "PFS, pMMR/MSS: HR 0.63 (95% CI 0.44-0.91), p=0.006.",
        "OS, follow-up 36.2 months: HR 1.2 (95% CI 0.81-1.78), no benefit.",
    ]),
    "Toxicity: grade 3 or higher treatment-related 70.7% vs 37.5%; serious treatment-related 24.6% vs 9.4%; stopped for adverse events 38.7% vs 11.5%.",
    "Conclusion: PFS was longer, OS was not, and toxicity was clearly higher.",
], read=[("Duke University record", "https://scholars.duke.edu/publication/1908998"), ("University of Turin record", "https://iris.unito.it/handle/2318/2151990")], tags=["Abstract only"])

DUOE = E("DUO-E (GOG-3041/ENGOT-EN10; NCT04269200)", "carboplatin/paclitaxel vs plus durvalumab vs plus durvalumab then durvalumab and olaparib, newly diagnosed advanced or recurrent endometrial cancer", [
    "Randomised (1:1:1), placebo-controlled phase III; 718 patients: control 241, durvalumab 238, durvalumab plus olaparib 239. Primary endpoints: investigator-assessed PFS of each durvalumab arm against control.",
    "Carboplatin AUC 5 or 6 plus paclitaxel 175 mg/m2 every 3 weeks for 6 cycles with durvalumab 1120 mg or placebo; maintenance durvalumab 1500 mg or placebo every 4 weeks with olaparib 300 mg twice daily or placebo.",
    "Westin SN, Moore K, Chon HS, et al. Durvalumab plus carboplatin/paclitaxel followed by maintenance durvalumab with or without olaparib as first-line treatment for advanced endometrial cancer: the phase III DUO-E trial. J Clin Oncol 2024;42(3):283-299. "
    + PL("Durvalumab Plus Carboplatin/Paclitaxel Followed by Maintenance Durvalumab With or Without Olaparib as First-Line Treatment for Advanced Endometrial Cancer: The Phase III DUO-E Trial", "Westin", 2024, pmid=37864337, doi="10.1200/JCO.23.02132")
    + ". OS update: Westin SN, et al. ESMO Congress 2026, abstract LBA37.",
    ("PFS (2023):", [
        "Durvalumab vs control: median 10.2 vs 9.6 months, HR 0.71 (95% CI 0.57-0.89), p=0.003; dMMR HR 0.42 (0.22-0.80), pMMR HR 0.77 (0.60-0.97).",
        "Durvalumab plus olaparib vs control: median 15.1 vs 9.6 months, HR 0.55 (95% CI 0.43-0.69), p less than 0.0001; dMMR HR 0.41 (0.21-0.75), pMMR HR 0.57 (0.44-0.73).",
    ]),
    ("OS (ESMO 2026, interim analysis, 52% maturity, follow-up about 52 months in censored patients):", [
        "Median 51.1 (durvalumab plus olaparib), 40.7 (durvalumab) and 39.6 months (control); 3-year OS 63.4%, 55.5%, 52.0%.",
        "HR against control 0.77 (95% CI 0.60-0.98), p=0.037, with olaparib and 0.87 (0.68-1.11), p=0.259, with durvalumab alone. Neither met the preset significance limit (0.0165 and 0.0184); a final analysis is planned.",
        "dMMR: HR 0.43 (0.21-0.83) with and 0.57 (0.30-1.05) without olaparib. pMMR: HR 0.85 (0.65-1.11) and 0.95 (0.73-1.24).",
    ]),
    "Toxicity (durvalumab plus olaparib, durvalumab, control): grade 3 or higher 69.7%, 58.3%, 57.2%; grade 3 or higher anaemia 24.8%, 16.2%, 14.4%.",
    "Conclusion: both durvalumab arms lengthened PFS; the longer OS with olaparib maintenance is not yet formally significant.",
], read=[("PMC full text (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10824389"),
         ("OncLive, October 2026", "https://www.onclive.com/view/durvalumab-plus-olaparib-improves-os-in-advanced-endometrial-cancer"),
         ("OncoDaily, ESMO 2026", "https://oncodaily.com/oncolibrary/duo-e")])

ATTEND = E("AtTEnd (ENGOT-EN7; NCT03603184)", "carboplatin/paclitaxel plus atezolizumab vs plus placebo, advanced or recurrent endometrial cancer", [
    "Randomised (2:1), double-blind phase III; 551 patients (362 vs 189; 549 analysed), 89 hospitals in 11 countries, October 2018 - January 2022; 23% dMMR in each arm. Primary endpoints: PFS in dMMR, PFS and OS in all patients.",
    "Carboplatin AUC 5 or 6 plus paclitaxel 175 mg/m2 every 21 days for 6-8 cycles with atezolizumab or placebo, then atezolizumab or placebo until progression.",
    "Colombo N, Biagioli E, Harano K, et al. Atezolizumab and chemotherapy for advanced or recurrent endometrial cancer (AtTEnd): a randomised, double-blind, placebo-controlled, phase 3 trial. Lancet Oncol 2024;25(9):1135-1146. "
    + PL("Atezolizumab and chemotherapy for advanced or recurrent endometrial cancer (AtTEnd): a randomised, double-blind, placebo-controlled, phase 3 trial", "Colombo", 2024, pmid=39102832, doi="10.1016/S1470-2045(24)00334-6")
    + ". Final OS: ESMO Congress 2025, abstract LBA39.",
    ("Outcomes (atezolizumab vs placebo), final analysis, median follow-up 48.9 months:", [
        "OS, all patients: median 36.0 vs 30.5 months; HR 0.87 (95% CI 0.69-1.10), p=0.0824, not significant.",
        "OS, dMMR: median not reached vs 31.8 months; HR 0.49 (0.28-0.83). OS, non-dMMR: 30.0 vs 30.2 months; HR 1.02 (0.78-1.34).",
        "PFS, all patients: median 9.9 vs 8.9 months; HR 0.70 (0.58-0.86). dMMR HR 0.35 (0.22-0.55); non-dMMR HR 0.86 (0.69-1.08).",
    ]),
    "Toxicity (2024 paper): grade 3-4 neutropenia 27% vs 28%; treatment-related serious adverse events 13% vs 6 of 185 patients (3%); one treatment-related death per arm.",
    "Conclusion: atezolizumab lengthened PFS, driven by a large effect in dMMR tumours; the final OS difference in all patients was not significant.",
], read=[("BVS/MEDLINE abstract (2024)", "https://pesquisa.bvsalud.org/portal/resource/en/mdl-39102832"),
         ("OncLive (ESMO 2025)", "https://www.onclive.com/view/atezolizumab-plus-chemotherapy-demonstrates-noninferior-survival-vs-chemotherapy-alone-in-advanced-recurrent-endometrial-cancer")])

# ================================================================== REC: first-line without chemotherapy

KNC93 = E("KEYNOTE-C93 (GOG-3064/ENGOT-en15; NCT05173987)", "pembrolizumab alone vs carboplatin/paclitaxel, first-line, dMMR advanced or recurrent endometrial cancer", [
    "Randomised (1:1), open-label phase III; 299 patients (149 vs 150), 122 sites in 24 countries; data cut-off 24 April 2026. Recurrent disease in 55.7% vs 53.3%. Dual primary endpoints: PFS by blinded central review and OS.",
    "Pembrolizumab 400 mg every 6 weeks for up to 18 cycles, or carboplatin AUC 5 or 6 plus paclitaxel 175 mg/m2 every 3 weeks for 6 cycles.",
    "Slomovitz BM, et al. ESMO Congress 2026, abstract LBA12; published in The Lancet online 26 October 2026 (paper itself not read).",
    ("Outcomes (pembrolizumab vs chemotherapy), median follow-up 36.7 months:", [
        "Median PFS 38.2 (95% CI 17.9-not reached) vs 8.4 months (6.8-10.4); HR 0.57 (95% CI 0.42-0.79), p=0.0002; 3-year PFS 52.8% vs 30.0%. The curves crossed at about 6 months.",
        "PFS by setting: recurrent HR 0.45 (0.29-0.70); newly diagnosed advanced HR 0.77 (0.49-1.21).",
        "3-year OS 70.7% vs 62.0%; HR 0.77 (95% CI 0.52-1.15), p=0.10, not significant; 85.2% of chemotherapy patients with progression went on to immunotherapy (pembrolizumab on study or another agent).",
        "Response rate 64.1% vs 62.1%.",
    ]),
    "Toxicity: grade 3 or higher treatment-related 18.1% vs 50.7%; treatment-related deaths 2 vs 1.",
    "Conclusion: pembrolizumab alone lengthened PFS compared with chemotherapy alone with less severe toxicity; the control arm did not contain immunotherapy, now used with chemotherapy in this group.",
], read=[("OncLive, October 2026", "https://www.onclive.com/view/keynote-c93-shows-pfs-benefit-with-first-line-pembrolizumab-in-dmmr-endometrial-cancer")], tags=["Congress report only"])

LEAP001 = E("LEAP-001 (ENGOT-en9; NCT03884101)", "lenvatinib plus pembrolizumab vs carboplatin/paclitaxel, first-line, stage III-IV or recurrent endometrial cancer", [
    "Randomised (1:1), open-label phase III; 842 patients (420 vs 422; pMMR 320 vs 322). Primary endpoints: PFS and OS in pMMR and in all patients, with an OS non-inferiority test (null HR 1.1).",
    "Lenvatinib 20 mg daily plus pembrolizumab 200 mg every 3 weeks, or paclitaxel 175 mg/m2 plus carboplatin AUC 6 every 3 weeks.",
    "Marth C, Moore RG, Bidzinski M, et al. First-line lenvatinib plus pembrolizumab versus chemotherapy for advanced endometrial cancer: a randomized, open-label, phase III trial. J Clin Oncol 2025;43(9):1083-1100. "
    + PL("First-line lenvatinib plus pembrolizumab versus chemotherapy for advanced endometrial cancer: A randomized, open-label, phase III trial", "Marth", 2025, pmid=39591551, doi="10.1200/JCO-24-01326")
    + ". One-year update: Marth C, et al. Int J Gynecol Cancer 2025. "
    + PL("First-line lenvatinib plus pembrolizumab versus chemotherapy for advanced endometrial cancer: 1-Year follow-up after final analysis of the ENGOT-en9/LEAP-001 phase 3 trial", "Marth", 2025, doi="10.1016/j.ijgc.2025.102795") + ".",
    ("Outcomes (lenvatinib-pembrolizumab vs chemotherapy), median follow-up 54.5 months:", [
        "pMMR: median OS 30.9 vs 29.4 months, HR 0.99 (95% CI 0.82-1.21); median PFS 9.6 vs 10.2 months, HR 1.01 (0.83-1.22).",
        "All patients: median OS 37.9 vs 32.3 months, HR 0.91 (0.77-1.09); PFS HR 0.92 (0.77-1.10).",
        "dMMR: OS HR 0.60 (0.39-0.93); PFS 31.8 vs 9.0 months, HR 0.62 (0.41-0.93).",
        "Formal test at the final analysis: OS non-inferiority in pMMR not shown (HR 1.02, 95% CI 0.83-1.26, p=0.246).",
    ]),
    "Toxicity: grade 3 or higher treatment-related 79% vs 67%.",
    "Conclusion: the trial did not meet its PFS or OS criteria; chemotherapy stayed the reference in pMMR disease.",
], read=[("Memorial Sloan Kettering record (2025)", "https://synapse.mskcc.org/synapse/works/224112"), ("OCRA Research Exchange abstract (update)", "https://researchexchange.ocrahope.org/papers/j-ijgc-2025-102795")])

# ================================================================== REC: previously treated

KN775 = E("Study 309/KEYNOTE-775 (NCT03517449)", "lenvatinib plus pembrolizumab vs doxorubicin or weekly paclitaxel after one platinum regimen", [
    "Randomised (1:1), open-label phase III; 827 patients (411 vs 416). PFS and OS were tested in pMMR and in all patients.",
    "Lenvatinib 20 mg daily plus pembrolizumab 200 mg every 3 weeks for up to 35 cycles, or physician's choice of doxorubicin or paclitaxel.",
    "Makker V, Colombo N, Casado Herraez A, et al. J Clin Oncol 2023;41(16):2904-2910. "
    + PL("Lenvatinib Plus Pembrolizumab in Previously Treated Advanced Endometrial Cancer: Updated Efficacy and Safety From the Randomized Phase III Study 309/KEYNOTE-775", "Makker", 2023, doi="10.1200/JCO.22.02152")
    + ". Makker V, Colombo N, Casado A, et al. Lenvatinib plus pembrolizumab in previously treated advanced endometrial cancer: 5-year outcomes from the randomized, phase 3 Study 309/KEYNOTE-775. J Immunother Cancer 2026;14(2):e013713. "
    + PL("Lenvatinib plus pembrolizumab in previously treated advanced endometrial cancer: 5-year outcomes from the randomized, phase 3 Study 309/KEYNOTE-775", "Makker", 2026, pmid=41714113, doi="10.1136/jitc-2025-013713") + ".",
    ("Outcomes (lenvatinib-pembrolizumab vs chemotherapy):", [
        "Final preset analysis (2023), pMMR: median OS 18.0 vs 12.2 months, HR 0.70 (95% CI 0.58-0.83); median PFS 6.7 vs 3.8 months, HR 0.60 (0.50-0.72); response 32.4% vs 15.1%.",
        "All patients: median OS 18.7 vs 11.9 months, HR 0.65 (0.55-0.77); PFS HR 0.56 (0.48-0.66).",
        "5-year OS (median follow-up 68.8 months): pMMR 16.7% vs 7.3%; dMMR 36.5% vs 9.8%; all 19.9% vs 7.7%.",
        "5-year PFS: pMMR 6.3% vs 2.1%; dMMR 26.4% vs 10.8%; all 9.8% vs 3.2%.",
    ]),
    "Toxicity: grade 3 or higher adverse events 90.1% vs 73.7%; stopped for treatment-related events 32.3% vs 5.9%.",
    "Conclusion: the survival gain of lenvatinib plus pembrolizumab over single-agent chemotherapy lasted to 5 years.",
], read=[("PMC full text (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10414727/"), ("PubMed abstract (2026)", "https://pubmed.ncbi.nlm.nih.gov/41714113/")])

TROFUSE = E("TroFuse-005 (ENGOT-en23/GOG-3095; NCT06132958)", "sacituzumab tirumotecan (TROP2 antibody-drug conjugate) vs doxorubicin or weekly paclitaxel after platinum and immunotherapy", [
    "Randomised, open-label phase III; 776 patients with advanced or recurrent endometrial carcinoma, randomised 386 vs 390, up to 3 earlier systemic lines including platinum and anti-PD-(L)1; about 84% pMMR. Primary endpoints: PFS by central review and OS.",
    "Sacituzumab tirumotecan 4 mg/kg every 2 weeks, or doxorubicin 60 mg/m2 every 3 weeks or paclitaxel 80 mg/m2 on days 1, 8 and 15 of 28.",
    "Lorusso D, Martin-Babau J, Backes F, et al. Sacituzumab tirumotecan in previously treated advanced or recurrent endometrial cancer: results from the phase 3 TroFuse-005/ENGOT-en23/GOG-3095 study. ESMO Congress 2026, abstract LBA11.",
    ("Outcomes (sacituzumab tirumotecan vs chemotherapy), median follow-up 14.0 months:", [
        "Median OS 19.0 vs 12.1 months; HR 0.68 (95% CI 0.55-0.84), p=0.0001; 1-year OS 63.4% vs 50.8%.",
        "Median PFS 7.2 vs 3.9 months; HR 0.59 (95% CI 0.50-0.70), p less than 0.0001. Response rate 35.1% vs 17.3%.",
        "OS hazard ratio did not favour the drug in some subgroups: dMMR 0.99, low TROP2 1.07, carcinosarcoma 2.27.",
    ]),
    "Toxicity: grade 3 or higher treatment-related 54.4% vs 41.4%; stomatitis 54.9% vs 14.4%; interstitial lung disease 1.8%; 3 treatment-related deaths in each arm.",
    "Conclusion: longer OS and PFS than single-agent chemotherapy in patients already treated with platinum and immunotherapy; the investigators call it a new standard after both.",
], read=[("OncoDaily, ESMO 2026", "https://oncodaily.com/oncolibrary/trofuse-005"), ("The ASCO Post, December 2026", "https://ascopost.com/articles/2026/12-december/trofuse-005-sacituzumab-tirumotecan-improves-overall-survival-in-previously-treated-endometrial-cancer/")], tags=["Congress report only"])

# ================================================================== REC: chemotherapy trials

GOG209 = E("NRG/GOG-0209 (NCT00063999)", "carboplatin/paclitaxel (TC) vs doxorubicin/cisplatin/paclitaxel with G-CSF (TAP), stage III-IV or recurrent endometrial cancer", [
    "Randomised phase III non-inferiority trial (margin HR 1.2); 1381 patients enrolled; prior chemotherapy, radiosensitising included, was not allowed. About 77% had no prior pelvic RT.",
    "TC: paclitaxel 175 mg/m2 plus carboplatin AUC 6; TAP: doxorubicin 45 mg/m2, cisplatin 50 mg/m2, paclitaxel 160 mg/m2; every 21 days, up to 7 cycles. From February 2008 patients with prior pelvic RT started TC at 135 mg/m2 and AUC 5 because of febrile neutropenia; hospital admission fell from 35% to 17%.",
    "Miller DS, Filiaci VL, Mannel RS, et al. Carboplatin and paclitaxel for advanced endometrial cancer: final overall survival and adverse event analysis of a phase III trial (NRG Oncology/GOG0209). J Clin Oncol 2020;38(33):3841-3850. "
    + PL("Carboplatin and Paclitaxel for Advanced Endometrial Cancer: Final Overall Survival and Adverse Event Analysis of a Phase III Trial (NRG Oncology/GOG0209)", "Miller", 2020, pmid=33078978, doi="10.1200/JCO.20.01076") + ".",
    ("Outcomes (TC vs TAP), median follow-up 124 months:", [
        "Median OS 37 vs 41 months; HR 1.002 (90% CI 0.9-1.12): non-inferior.",
        "Median PFS 13 vs 14 months; HR 1.03 (90% CI 0.93-1.15).",
    ]),
    "Toxicity (TC vs TAP): grade 2 or higher sensory neuropathy 20% vs 26%; grade 3-5 neutropenia 80% vs 52%, neutropenic fever 6% vs 7%; grade 3-5 thrombocytopenia 12% vs 23%; stopped for toxicity 12% vs 18%.",
    "Conclusion: carboplatin/paclitaxel is not inferior to the triplet and better tolerated; it became the backbone of later trials.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7676887")])

OLDCHEMO = E("GOG-177, GOG-163, GOG-107, EORTC 55872 and Cochrane review", "phase III comparisons in advanced or recurrent endometrial cancer, before carboplatin/paclitaxel", [
    "GOG-177: doxorubicin 60 mg/m2 plus cisplatin 50 mg/m2 (AP) vs doxorubicin 45 mg/m2, cisplatin 50 mg/m2 and paclitaxel 160 mg/m2 with filgrastim (TAP); 273 women registered. TAP vs AP: response 57% vs 34%, median PFS 8.3 vs 5.3 months (p less than 0.01), median OS 15.3 vs 12.3 months (p=0.037); grade 3 neuropathy 12% vs 1%. Fleming GF, Brunetto VL, Cella D, et al. J Clin Oncol 2004;22(11):2159-2166. "
    + PL("Phase III trial of doxorubicin plus cisplatin with or without paclitaxel plus filgrastim in advanced endometrial carcinoma: a Gynecologic Oncology Group Study", "Fleming", 2004, pmid=15169803) + ".",
    "GOG-163: AP (n=157) vs doxorubicin 50 mg/m2 plus paclitaxel 150 mg/m2 over 24 hours with filgrastim (n=160). Response 40% vs 43%, median PFS 7.2 vs 6 months, median OS 12.6 vs 13.6 months: no difference. Fleming GF, Filiaci VL, Bentley RC, et al. Ann Oncol 2004;15(8):1173-1178. "
    + PL("Phase III randomized trial of doxorubicin + cisplatin versus doxorubicin + 24-h paclitaxel + filgrastim in endometrial carcinoma: a Gynecologic Oncology Group study", "Fleming", 2004, pmid=15277255, doi="10.1093/annonc/mdh316") + ".",
    "GOG-107: doxorubicin 60 mg/m2 with or without cisplatin 50 mg/m2; 281 eligible. Combination vs doxorubicin: response 42% vs 25% (p=0.004), PFS 5.7 vs 3.8 months, HR 0.74 (95% CI 0.58-0.94), OS 9.0 vs 9.2 months, HR 0.93 (0.73-1.19). Thigpen JT, Brady MF, Homesley HD, et al. J Clin Oncol 2004;22(19):3902-3908. "
    + PL("Phase III trial of doxorubicin with or without cisplatin in advanced endometrial carcinoma: a gynecologic oncology group study", "Thigpen", 2004, pmid=15459211, doi="10.1200/JCO.2004.02.088") + ".",
    "EORTC 55872: the same comparison in 177 patients. Combination vs doxorubicin: response 43% vs 17% (p less than 0.001), median OS 9 vs 7 months (p=0.107; adjusted for performance status HR 1.46, 95% CI 1.05-2.03, in favour of the combination, p=0.024). Aapro MS, van Wijk FH, Bolis G, et al. Ann Oncol 2003;14:441-448. "
    + PL("Doxorubicin versus doxorubicin and cisplatin in endometrial carcinoma: definitive results of a randomised study (55872) by the EORTC Gynaecological Cancer Group", "Aapro", 2003, doi="10.1093/annonc/mdg112") + ".",
    "Cochrane review of 2012 (14 trials found; 8 compared more with less chemotherapy, 1519 patients): more intensive chemotherapy gave longer OS, HR 0.86 (95% CI 0.77-0.96), and PFS, HR 0.82 (0.74-0.90), with more serious acute toxicity. Vale CL, Tierney J, Bull SJ, Symonds PR. Cochrane Database Syst Rev 2012;(8):CD003915. "
    + PL("Chemotherapy for advanced, recurrent or metastatic endometrial carcinoma", "Vale", 2012, doi="10.1002/14651858.CD003915.pub4") + ".",
    "In both GOG paclitaxel trials doses were lowered for prior pelvic RT and for age over 65 years.",
    "Reading them together with GOG-0209 above: the triplet beat the doublet AP, and carboplatin/paclitaxel was then shown to be not inferior to the triplet.",
], read=[("theMednet abstract (GOG-177)", "https://www.themednet.org/publications/phase-iii-trial-of-doxorubicin-plus-cisplatin-with-or-without-paclitaxel-plus-filgrastim-in-advanced-endometrial-carcinoma-a-gynecologic-oncology-group-study"),
         ("Penn State record (GOG-163)", "https://pure.psu.edu/en/publications/phase-iii-randomized-trial-of-doxorubicin-cisplatin-versus-doxoru/"),
         ("Scilit abstract (GOG-107)", "https://www.scilit.com/publications/80b5cc46e45675bc5da92cca0c864033"),
         ("RERO full text (EORTC 55872)", "https://doc.rero.ch/record/297177/files/mdg112.pdf"),
         ("Cochrane summary", "https://www.cochrane.org/evidence/CD003915_more-chemotherapy-helps-women-advanced-endometrial-cancer-however-best-combination-chemotherapy")], tags=["Abstract only"])

# ================================================================== LA: GOG-122

GOG122 = E("GOG-122: abstract figures, toxicity by arm and quality of life", "whole-abdominal irradiation vs doxorubicin/cisplatin", [
    "Additional details of the trial above. 422 patients entered, 396 assessable: whole-abdominal irradiation 202, doxorubicin/cisplatin 194.",
    "Randall ME, Filiaci VL, Muss H, et al. J Clin Oncol 2006;24(1):36-44. "
    + PL("Randomized phase III trial of whole-abdominal irradiation versus doxorubicin and cisplatin chemotherapy in advanced endometrial carcinoma: a Gynecologic Oncology Group Study", "Randall", 2006, pmid=16330675, doi="10.1200/JCO.2004.00.7617")
    + ". Quality of life: Bruner DW, Barsevick A, Tian C, et al. Qual Life Res 2007;16(1):89-100. "
    + PL("Randomized trial results of quality of life comparing whole abdominal irradiation and combination chemotherapy in advanced endometrial carcinoma: a gynecologic oncology group study", "Bruner", 2007, pmid=17033909, doi="10.1007/s11136-006-9003-5") + ".",
    ("Outcomes, adjusted for stage (chemotherapy vs irradiation):", [
        "Progression: HR 0.71 (95% CI 0.55-0.91), p less than 0.01; alive and disease-free at 5 years 50% vs 38%.",
        "Death: HR 0.68 (95% CI 0.52-0.89), p less than 0.01; 5-year OS 55% vs 42%.",
    ]),
    ("Grade 3-4 toxicity (chemotherapy vs irradiation):", [
        "Haematological 88% vs 14%; gastrointestinal 20% vs 13%; hepatic 1% vs 3%.",
        "Cardiac 15% vs 0%; neurological 7% vs less than 1%: both belong to the chemotherapy arm.",
        "Treatment probably contributed to death in 8 patients (4%) vs 5 (2%).",
    ]),
    "Quality of life (317 of 396 with a baseline form): at the end of treatment fatigue and the endometrial/bowel function score were worse after irradiation (p less than 0.001), the latter still at 3 months (p=0.004); neuropathy was worse after chemotherapy up to 6 months (p less than 0.001); overall FACT-G scores did not differ.",
], read=[("Europe PMC abstract", "https://europepmc.org/article/MED/16330675"),
         ("PMC table of GOG-122 toxicity by arm", "https://pmc.ncbi.nlm.nih.gov/articles/mid/EMS57246/table/T7"),
         ("Penn State record (quality of life)", "https://pure.psu.edu/en/publications/randomized-trial-results-of-quality-of-life-comparing-whole-abdom/")])

CAO = E("Cao 2023 meta-analysis, stage III", "adjuvant chemoradiotherapy vs chemotherapy alone after surgery for stage III endometrial cancer", [
    "Systematic review of 16 studies, 18,375 patients: 15 retrospective cohorts and one randomised trial (GOG-0258).",
    "Cao SY, Fan Y, Zhang YF, et al. Recurrence and survival of patients with stage III endometrial cancer after radical surgery followed by adjuvant chemo- or chemoradiotherapy: a systematic review and meta-analysis. BMC Cancer 2023;23:31. "
    + PL("Recurrence and survival of patients with stage III endometrial cancer after radical surgery followed by adjuvant chemo- or chemoradiotherapy: a systematic review and meta-analysis", "Cao", 2023, pmid=36624407, doi="10.1186/s12885-022-10482-x") + ".",
    ("Outcomes (chemoradiotherapy vs chemotherapy):", [
        "OS HR 0.66 (95% CI 0.57-0.76), I2 67%, 15 studies. Stage IIIC HR 0.55 (0.39-0.76), I2 79%; stage IIIA HR 0.96 (0.79-1.17).",
        "Recurrence 27.6% vs 34.9%, OR 0.72 (0.58-0.89); local 7.2% vs 16.5%, OR 0.43 (0.32-0.59); distant 18.5% vs 16.5%, OR 1.23 (0.95-1.59).",
    ]),
    "Conclusion: fewer local recurrences, in line with GOG-0258. The OS gain rests on retrospective cohorts with selection bias and high heterogeneity, and was not seen in the randomised trial (OS HR 1.05).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9827697")], tags=["Meta-analysis", "Mostly retrospective studies"])

# ================================================================== REC: immunotherapy phase II and meta-analysis

MITOEND3 = E("MITO END-3 (NCT03503786)", "carboplatin/paclitaxel plus avelumab vs carboplatin/paclitaxel, first-line", [
    "Randomised, open-label phase II (Italy); 125 patients (63 vs 62), April 2018 - May 2021. Avelumab 10 mg/kg with chemotherapy, then every 2 weeks until progression. Primary endpoint: PFS.",
    "Pignata S, Scambia G, Schettino C, et al. Lancet Oncol 2023;24(3):286-296. "
    + PL("Carboplatin and paclitaxel plus avelumab compared with carboplatin and paclitaxel in advanced or recurrent endometrial cancer (MITO END-3): a multicentre, open-label, randomised, controlled, phase 2 trial", "Pignata", 2023, pmid=37052965, doi="10.1016/S1470-2045(23)00016-5") + ".",
    "Median follow-up 23.3 months: median PFS 9.6 vs 9.9 months, HR 0.78 (60% CI 0.65-0.93), one-sided p=0.085. dMMR HR 0.41 (95% CI 0.14-1.18); pMMR HR 1.17 (0.65-2.10). Serious adverse events 24 vs 7.",
    "Conclusion: the preset phase II signal was met and pointed to a benefit confined to dMMR tumours, later confirmed by the phase III trials above.",
], read=[("The ASCO Post, March 2023", "https://ascopost.com/articles/2023/03-march/addition-of-avelumab-to-carboplatinpaclitaxel-in-first-line-treatment-of-advanced-or-recurrent-endometrial-cancer/")], tags=["Randomised phase II"])

GOUVEIA = E("Carvalho Gouveia 2025 meta-analysis", "PD-1 or PD-L1 inhibitor added to first-line chemotherapy; patient data reconstructed from survival curves", [
    "Five randomised trials (NRG-GY018, RUBY, MITO END-3, AtTEnd, DUO-E); PFS 2436 patients (621 dMMR, 1815 pMMR), OS 2317 patients.",
    "Carvalho Gouveia M, Colombo Bonadio R, Lazar Neto F, et al. PD-1 or PD-L1 inhibitors in addition to first-line chemotherapy for endometrial cancer: an extracted individual patient data meta-analysis. Ecancermedicalscience 2025;19:1884. "
    + PL("PD-1 or PD-L1 inhibitors in addition to first-line chemotherapy for endometrial cancer: an extracted individual patient data meta-analysis", "Carvalho Gouveia", 2025, pmid=40496311, doi="10.3332/ecancer.2025.1884") + ".",
    ("Outcomes (with vs without checkpoint inhibitor):", [
        "dMMR: PFS HR 0.36 (95% CI 0.28-0.45); OS HR 0.41 (0.30-0.48 as printed).",
        "pMMR: PFS HR 0.78 (0.69-0.88); OS HR 0.87 (0.74-1.01), not significant.",
        "pMMR by drug class: PD-1 PFS HR 0.66 (0.55-0.79), OS HR 0.78 (0.62-0.96); PD-L1 PFS HR 0.87 (0.75-1.03), OS HR 0.93 (0.75-1.16).",
    ]),
    "Conclusion: large and consistent gain in dMMR tumours; in pMMR tumours the gain is small and seen with PD-1 inhibitors only (indirect comparison, before the 2026 OS updates).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12149239")], tags=["Meta-analysis"])

# ================================================================== REC: maintenance, hormonal, targeted

FANDANGO = E("NSGO-FANDANGO (ENGOT-EN1)", "carboplatin/paclitaxel plus nintedanib vs plus placebo, first-line", [
    "Randomised, double-blind phase II; 146 patients (72 vs 74), November 2016 - January 2019; nintedanib 200 mg twice daily on days 2-21.",
    "Lindemann K, Berton D, Sehouli J, et al. NSGO-FANDANGO/ENGOT-EN1: a randomized phase II study of first-line combination chemotherapy with nintedanib/placebo in advanced/recurrent endometrial cancer. Gynecol Oncol 2025;199:79-87. " + PL("NSGO-FANDANGO/ENGOT-EN1: A randomized phase II study of first-line combination chemotherapy with nintedanib/placebo in advanced/recurrent endometrial cancer", "Lindemann", 2025, pmid=40592025, doi="10.1016/j.ygyno.2025.06.008") + ".",
    "Median follow-up 43.9 months: median PFS 8.2 vs 7.1 months, HR 0.99 (95% CI 0.69-1.43); OS HR 0.82 (0.54-1.25; printed as a 96% CI). No benefit.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/40592025/")], tags=["Randomised phase II", "Abstract only"])

UTOLA = E("UTOLA (GINECO; NCT03745950)", "olaparib maintenance vs placebo after first-line platinum chemotherapy", [
    "Randomised (2:1), double-blind phase IIb; 145 analysed (96 vs 49). Olaparib 300 mg twice daily. Primary endpoint: PFS.",
    "Joly F, Leary A, Ray-Coquard I, et al. Maintenance olaparib after platinum-based chemotherapy for advanced/metastatic endometrial cancer: GINECO randomized phase IIb UTOLA trial. Nat Commun 2025;16:7950. "
    + PL("Maintenance olaparib after platinum-based chemotherapy for advanced/metastatic endometrial cancer: GINECO randomized phase IIb UTOLA trial", "Joly", 2025, pmid=40858558, doi="10.1038/s41467-025-62678-x") + ".",
    "Median PFS 5.6 vs 4.0 months, HR 0.94 (95% CI 0.65-1.35), p=0.74; median OS 22.2 vs 23.8 months, HR 1.25 (0.80-1.94). High genomic instability (n=71, exploratory): PFS HR 0.59 (0.35-1.00); p53-abnormal HR 0.78 (0.47-1.28).",
    "Toxicity: grade 3-4 36% vs 10%. Conclusion: no benefit in unselected patients.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12381027")], tags=["Randomised phase II"])

PALEO = E("PALEO (NSGO/ENGOT-EN3; NCT02730429)", "letrozole plus palbociclib vs letrozole plus placebo, oestrogen receptor-positive endometrial cancer after at least one systemic treatment", [
    "Randomised, double-blind phase II; 77 randomised, 73 treated (36 vs 37), February 2017 - December 2018. Letrozole 2.5 mg daily, palbociclib 125 mg on days 1-21 of 28.",
    "Mirza MR, Bjorge L, Marme F, et al. Palbociclib plus letrozole in estrogen receptor-positive advanced/recurrent endometrial cancer: double-blind placebo-controlled randomized phase II ENGOT-EN3/PALEO trial. Gynecol Oncol 2025;192:128-136. "
    + PL("Palbociclib plus letrozole in estrogen receptor-positive advanced/recurrent endometrial cancer: Double-blind placebo-controlled randomized phase II ENGOT-EN3/PALEO trial", "Mirza", 2025, doi="10.1016/j.ygyno.2024.12.003") + ".",
    "Median follow-up 21.9 months: median PFS 8.3 vs 3.1 months, HR 0.57 (95% CI 0.32-0.99), p=0.044. Grade 3 or higher events 67% vs 30%, neutropenia 44% vs 0%.",
    "Conclusion: longer PFS with the combination; a phase III trial is called for.",
], read=[("University of Barcelona repository", "https://diposit.ub.edu/dspace/handle/2445/219582")], tags=["Randomised phase II"])

# ================================================================== UPSC: HER2

FADER = E("Trastuzumab in HER2-positive uterine serous carcinoma (Fader/Santin; NCT01367002)", "carboplatin/paclitaxel plus trastuzumab vs carboplatin/paclitaxel, stage III-IV or recurrent, HER2/neu-positive", [
    "Randomised phase II; 61 randomised, 58 evaluable (30 vs 28): 41 with stage III-IV at primary treatment, 17 recurrent. 22 of the 41 with stage III-IV (54%) also had RT.",
    "Carboplatin AUC 5 plus paclitaxel 175 mg/m2 every 21 days, with or without trastuzumab 8 mg/kg then 6 mg/kg.",
    "Fader AN, Roque DM, Siegel E, et al. Randomized phase II trial of carboplatin-paclitaxel compared with carboplatin-paclitaxel-trastuzumab in advanced (stage III-IV) or recurrent uterine serous carcinomas that overexpress Her2/Neu (NCT01367002): updated overall survival analysis. Clin Cancer Res 2020;26(15):3928-3935. "
    + PL("Randomized Phase II Trial of Carboplatin-Paclitaxel Compared with Carboplatin-Paclitaxel-Trastuzumab in Advanced (Stage III-IV) or Recurrent Uterine Serous Carcinomas that Overexpress Her2/Neu (NCT01367002): Updated Overall Survival Analysis", "Fader", 2020, pmid=32601075, doi="10.1158/1078-0432.CCR-20-0953") + ".",
    ("Outcomes (with vs without trastuzumab):", [
        "PFS: median 12.9 vs 8.0 months, HR 0.46 (90% CI 0.28-0.76), p=0.005; stage III-IV 17.7 vs 9.3 months, HR 0.44 (0.23-0.83).",
        "OS: median 29.6 vs 24.4 months, HR 0.58 (90% CI 0.34-0.99), p=0.046; stage III-IV HR 0.49 (0.25-0.97), p=0.041; recurrent HR 0.86 (0.36-2.10).",
    ]),
    "Toxicity: no significant difference between arms (p=0.49); nobody stopped trastuzumab for toxicity.",
    "Conclusion: trastuzumab added to chemotherapy lengthened PFS and OS, mostly in primary stage III-IV disease. NRG-GY026 tests this in a phase II/III design (no results yet).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8792803")], tags=["Randomised phase II"])

WINARTO = E("Winarto 2022 meta-analysis", "adjuvant chemoradiotherapy vs chemotherapy or vs RT alone, advanced endometrial cancer", [
    "17 articles: two randomised trials (PORTEC-3, GOG-0258) and 15 retrospective studies.",
    "Winarto H, Ibrahim NAA, Putri YM, et al. Adjuvant chemoradiotherapy versus chemotherapy or radiotherapy in advanced endometrial cancer: a systematic review and meta-analysis. PeerJ 2022;10:e14420. "
    + PL("Adjuvant chemoradiotherapy versus chemotherapy or radiotherapy in advanced endometrial cancer: a systematic review and meta-analysis", "Winarto", 2022, doi="10.7717/peerj.14420") + ".",
    ("Outcomes:", [
        "Chemoradiotherapy vs RT: OS HR 0.66 (95% CI 0.59-0.75), 14 studies; DFS HR 0.71 (0.46-1.09).",
        "Chemoradiotherapy vs chemotherapy: OS HR 0.70 (0.64-0.78); DFS HR 0.79 (0.64-0.97), 4 studies.",
    ]),
    "Conclusion: the pooled OS gain over either treatment alone comes almost entirely from retrospective data; against chemotherapy it is not confirmed by the long-term OS of GOG-0258.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9695495/")], tags=["Meta-analysis", "Mostly retrospective studies"])

FIELDSEQ = E("Field extent and sequencing: best non-randomised data", "pelvic vs extended-field RT in stage IIIC1; sandwich vs sequential chemoradiotherapy in stage III", [
    "No randomised trial of extended-field against pelvic RT in endometrial cancer was found.",
    "Stage IIIC1, chemotherapy plus RT, 378 patients, median follow-up 45.8 months: pelvic RT alone (286) vs pelvic plus prophylactic para-aortic RT (92): 5-year OS 77% vs 87% (p=0.47), RFS 67% vs 70% (p=0.78); after matching, OS HR 1.50 (95% CI 0.71-3.19) and RFS HR 1.24 (0.64-2.42) for para-aortic RT. Yoon J, et al. Pract Radiat Oncol 2022;12(2):e123-e134. "
    + PL("Does Prophylactic Paraortic Lymph Node Irradiation Improve Outcomes in Women With Stage IIIC1 Endometrial Carcinoma?", "Yoon", 2022, pmid=34822999, doi="10.1016/j.prro.2021.10.002") + ".",
    "Stage III, Taiwan, 2015-2025, 119 patients: sandwich (77) vs chemotherapy then RT (42): OS p=0.73 and PFS p=0.93, no difference; exploratory advantage of sandwich in pMMR tumours (PFS p=0.026). Lee KY, Tseng TH, Chang WC, et al. Gynecol Oncol 2026. "
    + PL("Survival outcomes and time toxicity of Sandwich versus Sequential chemoradiation in Stage III endometrial cancer: A real-world study stratified by molecular classification", "Lee", 2026, pmid=41734477, doi="10.1016/j.ygyno.2026.02.007") + ".",
], read=[("OCRA Research Exchange abstract (Yoon)", "https://researchexchange.ocrahope.org/papers/j-prro-2021-10-002"),
         ("National Taiwan University record (Lee)", "https://scholars.lib.ntu.edu.tw/signposting/describedby/57341d7c-48a3-488f-8447-47fcba3dd33c")], tags=["Retrospective"])

ELYASHIV = E("Elyashiv 2026 meta-analysis", "adjuvant treatment containing RT vs chemotherapy alone, stage III-IV clear cell endometrial carcinoma", [
    "Six retrieved studies, seven cohorts: chemotherapy alone 1266 patients, chemoradiotherapy or RT only 531 patients. Random-effects model.",
    "Elyashiv O, Eminowicz G, et al. Optimizing adjuvant treatment strategy in advanced clear cell endometrial cancer: systematic review and meta-analysis. Int J Gynecol Cancer 2026. "
    + PL("Optimizing adjuvant treatment strategy in advanced clear cell endometrial cancer: systematic review and meta-analysis", "Elyashiv", 2026, doi="10.1016/j.ijgc.2026.104554") + ".",
    "OS HR 0.63 (95% CI 0.53-0.74) in favour of treatment containing RT; no heterogeneity (p=0.89).",
    "Conclusion: longer survival with RT in the pooled data; the abstract does not say how the included studies were designed, and no randomised trial in clear cell carcinoma alone was found.",
], read=[("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/10-1016-j-ijgc-2026-104554")], tags=["Meta-analysis", "Abstract only"])

SIENDO = E("SIENDO (ENGOT-EN5/GOG-3055; NCT03555422) and XPORT-EC-042 (NCT05611931)", "selinexor maintenance vs placebo after chemotherapy", [
    "SIENDO: randomised (2:1) phase III, 263 patients (174 vs 89) after at least 12 weeks of first-line chemotherapy, selinexor 80 mg weekly. XPORT-EC-042: randomised (1:1) phase III confined to TP53 wild-type tumours, 257 enrolled, 236 in the modified intention-to-treat analysis, 60 mg weekly.",
    "Vergote I, Perez-Fidalgo JA, Hamilton EP, et al. Oral selinexor as maintenance therapy after first-line chemotherapy for advanced or recurrent endometrial cancer. J Clin Oncol 2023;41(35):5400-5410. "
    + PL("Oral Selinexor as Maintenance Therapy After First-Line Chemotherapy for Advanced or Recurrent Endometrial Cancer", "Vergote", 2023, pmid=37669480, doi="10.1200/JCO.22.02906")
    + ". TP53 wild-type subgroup: Makker V, Perez-Fidalgo JA, Valabrega G, et al. Gynecol Oncol 2024;185:202-211. "
    + PL("Long-term follow-up of efficacy and safety of selinexor maintenance treatment in patients with TP53wt advanced or recurrent endometrial cancer: A subgroup analysis of the ENGOT-EN5/GOG-3055/SIENDO study", "Makker", 2024, pmid=38834399) + ".",
    ("PFS (selinexor vs placebo):", [
        "SIENDO, all patients: median 5.7 vs 3.8 months; HR 0.76 (95% CI 0.54-1.08), p=0.126; 0.71 (0.50-0.996), p=0.049, after correcting stratification errors in 7 patients.",
        "SIENDO, TP53 wild-type subgroup (n=113, exploratory): 28.4 vs 5.2 months; HR 0.44 (0.27-0.73).",
        "XPORT-EC-042 (company report, July 2026): 12.75 vs 7.43 months; HR 0.76 (0.51-1.12), one-sided p=0.079: primary endpoint missed.",
    ]),
    "Toxicity (SIENDO): grade 3 nausea 9%, neutropenia 9%, thrombocytopenia 7%.",
    "Conclusion: the promising TP53 wild-type subgroup finding was not confirmed when tested prospectively.",
], read=[("Memorial Sloan Kettering record (SIENDO)", "https://synapse.mskcc.org/synapse/works/213436"),
         ("OncLive, July 2026 (XPORT-EC-042)", "https://www.onclive.com/view/selinexor-maintenance-misses-pfs-end-point-in-tp53-wild-type-endometrial-cancer")])

GOG3007 = E("GOG-3007 (NCT02228681)", "everolimus plus letrozole; medroxyprogesterone acetate/tamoxifen", [
    "Randomised, open-label, non-comparative phase II; 73 patients (37 and 36).",
    "Slomovitz BM, Filiaci VL, Coleman RL, et al. SGO 2018; Gynecol Oncol 2018;149:2 (abstract). " + a("https://doi.org/10.1016/j.ygyno.2018.04.012", "doi:10.1016/j.ygyno.2018.04.012") + ".",
    "Median PFS 6.3 months with everolimus-letrozole and 3.8 months with hormonal therapy; without prior chemotherapy 21.6 and 6.6 months, after chemotherapy 3.3 and 3.2 months. Grade 3 or higher anaemia 24% and 6%; thromboembolism 0% and 8%.",
    "The trial was not designed to compare the arms. A later full paper exists but was not read.",
], read=[("Cancer Network, SGO 2018", "https://www.cancernetwork.com/view/everolimus-plus-letrozole-effective-endometrial-carcinoma"), ("University of Miami record (citation)", "https://scholarship.miami.edu/esploro/outputs/journalArticle/GOG-3007-a-randomized-phase-II/991031598298802976")], tags=["Randomised phase II", "Congress report only"])

KOKKA = E("Cochrane review of hormonal therapy, 2010 (Kokka)", "hormonal therapy, any type or dose, alone or combined, in advanced or recurrent endometrial cancer", [
    "Six randomised trials, 542 participants; too different to pool.",
    "Kokka F, Brockbank E, Oram D, et al. Hormonal therapy in advanced or recurrent endometrial cancer. Cochrane Database Syst Rev 2010;(12):CD007926. "
    + PL("Hormonal therapy in advanced or recurrent endometrial cancer", "Kokka", 2010, doi="10.1002/14651858.CD007926.pub2") + ".",
    "No trial showed longer OS from adding or choosing hormonal therapy. In one comparison low-dose did better than high-dose treatment: OS HR 1.31 (95% CI 1.04-1.66), PFS HR 1.35 (1.07-1.71). No trial reported quality of life.",
    "Conclusion: insufficient evidence of a survival gain; the authors advise individual decisions aimed at palliation.",
], read=[("Cochrane summary", "https://www.cochrane.org/CD007926")], tags=["Systematic review of RCTs"])

MITOEND2 = E("MITO END-2", "carboplatin/paclitaxel plus bevacizumab vs carboplatin/paclitaxel, stage III-IV or recurrent", [
    "Randomised phase II; 108 patients; 6-8 cycles, bevacizumab 15 mg/kg.",
    "Lorusso D, Ferrandina G, Colombo N, et al. Carboplatin-paclitaxel compared to carboplatin-paclitaxel-bevacizumab in advanced or recurrent endometrial cancer: MITO END-2 - a randomized phase II trial. Gynecol Oncol 2019 (online 31 October). "
    + PL("Carboplatin-paclitaxel compared to Carboplatin-Paclitaxel-Bevacizumab in advanced or recurrent endometrial cancer: MITO END-2 - A randomized phase II trial", "Lorusso", 2019, pmid=31677820) + ".",
    "With vs without bevacizumab: median PFS 13.7 vs 10.5 months, HR 0.84, p=0.43; median OS 40.0 vs 29.7 months, HR 0.71, p=0.24; response 74.4% vs 53.1%. Grade 2 or higher new hypertension 21% vs 0%, thromboembolism 11% vs 2%. PFS not significantly improved.",
], read=[("theMednet abstract", "https://themednet.org/publications/carboplatin-paclitaxel-compared-to-carboplatin-paclitaxel-bevacizumab-in-advanced-or-recurrent-endometrial-cancer-mito-end-2-a-randomized-phase-ii-trial")], tags=["Randomised phase II", "Abstract only"])

# ================================================================== REC: radiotherapy

MITORT2 = E("MITO-RT2/RAD (Italy)", "SBRT for oligometastatic uterine cancer", [
    "Retrospective, 14 centres; 157 patients, 272 lesions (nodal 50.4%), treated March 2006 - October 2021. No randomised trial of SBRT confined to uterine or gynaecological cancer was found.",
    "Median 35 Gy (range 10-75.2) in a median of 5 fractions (1-10).",
    "Macchia G, Pezzulla D, Campitelli M, et al. Efficacy and safety of stereotactic body radiation therapy in oligometastatic uterine cancer (MITO-RT2/RAD): a large, real-world study. Int J Radiat Oncol Biol Phys 2023. "
    + PL("Efficacy and Safety of Stereotactic Body Radiation Therapy in Oligometastatic Uterine Cancer (MITO-RT2/RAD Study): A Large, Real-World Study in Collaboration With Italian Association of Radiation Oncology, Multicenter Italian Trials in Ovarian Cancer, and Mario Negri Gynecologic Oncology Group Groups", "Macchia", 2023, doi="10.1016/j.ijrobp.2023.04.025") + ".",
    ("Outcomes, median follow-up 14.5 months:", [
        "Complete response 64.0% of lesions, partial 19.9%.",
        "2-year local control 75% (92.4% after complete response, 33.5% otherwise, p less than 0.001); 2-year PFS 35.4%, OS 73.3%.",
        "Complete response was more likely in nodal lesions, with a target volume of 13.7 cc or less and BED10 above 59.5 Gy.",
    ]),
    "Toxicity: severe acute about 2%, severe late about 4%; one death from gastric perforation.",
    "Conclusion: SBRT gave high response and local control, above all in small nodal lesions, but most patients progressed elsewhere. A single-centre series (Pittsburgh, 23 patients, median 42 Gy in 5 fractions, 2026) had 2-year local control of 77% without grade 3 toxicity.",
], read=[("Full text (AIRO site)", "https://www.radioterapiaitalia.it/wp-content/uploads/2023/05/SBRT-in-Oligometastatic-Uterine-Cancer-Macchia-et-al-IJROBP-2023.pdf"),
         ("OCRA Research Exchange abstract", "https://researchexchange.ocrahope.org/papers/j-ijrobp-2023-04-025"),
         ("OCRA Research Exchange abstract (single-centre series)", "https://researchexchange.ocrahope.org/papers/07357907-2026-2613300")], tags=["Retrospective"])

PRIMMO = E("PRIMMO, endometrial cohort (NCT03192059)", "SBRT plus pembrolizumab and a five-drug immunomodulatory cocktail, pretreated persistent, recurrent or metastatic disease", [
    "Non-randomised phase II; 25 patients with endometrial cancer (a separate cervical cohort). SBRT 24 Gy in 3 fractions over five days during the first pembrolizumab cycle.",
    "De Jaeghere EA, Tuyaerts S, Van Nuffel AMT, et al. Cancer Immunol Immunother 2022. "
    + PL("Pembrolizumab, radiotherapy, and an immunomodulatory five-drug cocktail in pretreated patients with persistent, recurrent, or metastatic cervical or endometrial carcinoma: Results of the phase II PRIMMO study", "De Jaeghere", 2022, doi="10.1007/s00262-022-03253-x") + ".",
    "Response rate at week 26 12.0% (3 of 25; 90% CI 3.4-28.2); median immune PFS 3.6 weeks, median OS 37.4 weeks; grade 3 or higher treatment-related events 36%.",
    "Conclusion: the efficacy aim was not met. No randomised trial of RT plus immunotherapy in recurrent or metastatic endometrial cancer was found; the adjuvant trials KEYNOTE-B21 and NRG-GY020 are on the " + wiki("Endometrium/Early_Stage", "Early Stage page") + ".",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9870976/")], tags=["Phase II, single arm"])

# ================================================================== LISTS

BOXES = [
    (LA, "after:Chemotherapy_vs_ChemoRT", "Chemoradiotherapy vs chemotherapy in stage III-IVA: GOG-0258 in detail and meta-analyses",
     "In the randomised trial pelvic RT lowered vaginal and nodal recurrence without changing survival.", [GOG258, GOG258QOL, CAO, WINARTO]),
    (LA, "after:Sequential_chemotherapy_with_radiation_therapy", "Sequence of chemotherapy and RT, chemotherapy after RT, and field extent", "", [LUNCHBOX, GOG184, FIELDSEQ]),
    (LA, "after:Whole_abdominal_RT_vs._Adjuvant_chemotherapy", "GOG-122: toxicity by arm and quality of life; Cochrane review", "", [GOG122, GALAAL]),
    (REC, "top", "Systemic therapy for advanced or recurrent disease: phase III trials of immunotherapy with first-line chemotherapy",
     "Five randomised trials added a PD-1 or PD-L1 inhibitor to carboplatin/paclitaxel; RT for vaginal and nodal recurrence follows further down this page.", [RUBY1, RUBY2, GY018, DUOE, ATTEND, MITOEND3, GOUVEIA]),
    (REC, "top", "First-line treatment without chemotherapy", "", [KNC93, LEAP001]),
    (REC, "top", "Previously treated disease: phase III trials", "", [KN775, TROFUSE]),
    (REC, "top", "First-line chemotherapy: the randomised trials behind carboplatin/paclitaxel", "", [GOG209, OLDCHEMO, MITOEND2, FANDANGO]),
    (REC, "top", "Maintenance and hormonal treatment", "", [SIENDO, UTOLA, PALEO, GOG3007, KOKKA]),
    (REC, "top", "SBRT for oligometastatic uterine cancer, and RT with immunotherapy", "", [MITORT2, PRIMMO]),
    (UPSC, "after:General", "HER2-directed treatment of serous carcinoma", "", [FADER]),
    (CC, "after:Retrospective_results", "Adjuvant treatment of stage III-IV clear cell carcinoma: meta-analysis", "", [ELYASHIV]),
]
NAMES = {
    LA: ["NRG/GOG-0258 (full details, quality of life)", "GOG-0184", "Lunchbox trial", "GOG-122 (toxicity by arm, quality of life)", "Galaal Cochrane review", "Cao and Winarto meta-analyses", "field extent and sequencing data"],
    REC: ["RUBY parts 1 and 2", "NRG-GY018", "DUO-E", "AtTEnd", "MITO END-3", "Carvalho Gouveia meta-analysis", "KEYNOTE-C93", "LEAP-001", "KEYNOTE-775 (5 years)", "TroFuse-005",
          "NRG/GOG-0209", "GOG-177", "GOG-163", "GOG-107", "EORTC 55872", "Vale and Kokka Cochrane reviews", "MITO END-2", "FANDANGO", "SIENDO", "XPORT-EC-042", "UTOLA", "PALEO", "GOG-3007", "MITO-RT2/RAD", "PRIMMO"],
    UPSC: ["trastuzumab in HER2-positive serous carcinoma (Fader)"],
    CC: ["Elyashiv meta-analysis"],
}
UNREADABLE = [
    "KEYNOTE-C93: the Lancet paper (October 2026) was not read; figures come from OncLive's report of ESMO 2026.",
    "TroFuse-005 and the 2026 overall survival update of DUO-E: congress reports only, no full paper found.",
    "RUBY part 1: confidence intervals of the 4-year dMMR/MSI-H hazard ratios and median OS of the whole population were not in the sources read.",
    "GOG-3007: the full paper was not found in a readable form; SGO 2018 report used.",
    "GOG-122: the full text at the journal did not open; grade 3-4 toxicity by arm was read in the table of a Cochrane review on PMC.",
    "A 2026 J Clin Oncol paper (doi 10.1200/JCO-25-02856) that came up in searches for SBRT in oligometastatic gynaecological cancer could not be opened; its content is unknown.",
]
NO_RESULTS = [
    "NRG-GY026 (NCT05256225), phase II/III, carboplatin/paclitaxel alone vs plus trastuzumab vs plus trastuzumab-pertuzumab in HER2-positive serous carcinoma or carcinosarcoma, target 360: closed to accrual 29 September 2026, no results found (NRG Oncology protocol page).",
    "DOMENICA (GINECO, ENGOT-en13; NCT05201547), phase III, dostarlimab vs carboplatin/paclitaxel first-line in dMMR disease, about 260 patients: active, not recruiting, no results found (Veeva trial page).",
    "ASCENT-GYN-01 (GOG-3104/ENGOT-en26; NCT06486441), phase III, sacituzumab govitecan vs doxorubicin or paclitaxel after platinum and immunotherapy, 640 patients: active, not recruiting, no results found (Veeva trial page).",
    "DESTINY-Endometrial01 (NCT06989112), phase III, trastuzumab deruxtecan plus rilvegostomig or pembrolizumab vs chemotherapy plus pembrolizumab, first-line HER2-expressing pMMR disease, 600 patients: recruiting (Veeva trial page).",
    "TroFuse-033 (GOG-3119; NCT06952504), phase III, sacituzumab tirumotecan plus pembrolizumab vs pembrolizumab as first-line maintenance in pMMR disease: recruiting (UF Health trial page).",
    "NCT04453904 (Peking University), randomised, sandwich vs concurrent chemoradiotherapy then chemotherapy in stage III endometrial cancer, 654 patients planned: recruiting (Veeva trial page).",
]
ORIGINAL_ERRORS = [
    "Endometrium/Randomized, GOG 122 (line with grade 3-4 toxicity): the page gives RT vs chemotherapy as 'cardiac 15% vs. 0%, neurologic 7% vs. 1%'. The arms are swapped for these two items: grade 3-4 cardiac toxicity was 15% with doxorubicin/cisplatin and 0% with whole-abdominal irradiation, neurological 7% and less than 1% (https://pmc.ncbi.nlm.nih.gov/articles/mid/EMS57246/table/T7). The Locally Advanced page (0% vs 15%, 1% vs 7%) is correct.",
    "Endometrium/Locally_Advanced_Stage, GOG 122: the page gives stage-adjusted 5-year OS as 42% vs 52%; the abstract gives 42% vs 55%. It also lists 388 patients; the abstract gives 422 entered and 396 assessable (https://europepmc.org/article/MED/16330675).",
    "Endometrium/Locally_Advanced_Stage, Italian trial (Maggi): the accrual dates are printed as '1990-1007', a typing error; enrolment ran from January 1990 to December 1997 (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2360651/).",
]
